"""Dynamic plant emulator of Hammerfest LNG System 25 (PR / LR / SR mixed fluid cascade), numpy only.

Physics (one stream table with model v10: same topology, pressure drops, isentropic efficiency, seawater-cooler
convention, Peng-Robinson properties):
- six exchangers (NGPC-MP, RPC-MP, NGPC-LP, RPC-LP, LCHX, SCHX), each a counter-current two-stream exchanger
  (hot composite of the tube streams, as in v10; boiling refrigerant in the shell) in NCELL cells; each cell has
  a wall (metal) temperature state with the thermal mass of dynamics.json; the fluid is quasi-steady in each step:
  per cell Q = eps (H_in - H(T_wall)), eps = 1 - exp(-UA_side/C), C the secant heat-capacity rate of the stream
  between its inlet node and the wall (node temperatures of the previous step), so that every cell conserves
  energy exactly and never crosses the wall temperature;
- properties from Peng-Robinson tables (tables.py; site flash after choose('PR')), bilinear in (T, P), blended
  along each loop's make-up line by the composition state;
- gas buffers (suction, MP, HP volumes; 42.4 m3 each as in dynamics.json [ASUMSI]) with isothermal holdups;
- compressors at commanded shaft power: F = W / dh, dh = (h2s - h1)/eta, eta = 0.82 (v10); motor limits from the
  shaft ratings 65 / 32 / 65 MW (electric = shaft / 0.97);
- JT valves: F = Cv a sqrt(dP) (linear trim; mode I at 50 % opening [ASUMSI]) or ideal local flow control;
- HP pressures pc1-pc3 held by field PI loops on the plant board (inventory to / from storage);
- refrigerant cooler outlets at Tsw = Tsea + 6 K (PLAN 0) with a first-order lag [ASUMSI];
- FF-1/2/3 make-up into the suction volumes; composition state on the make-up line:
  M dx/dt = m (z_src - x) with an equal withdrawal at the loop composition through the pc loop;
- measurement transport delays from dynamics.json; optional sensor lags, noise; faults (bias, noise, freeze, cut,
  stuck actuator).
Robustness: inputs and states clipped to their ranges, NaN guard with restore of the last good state and halved
substeps, adaptive substeps on large changes, fallback model after repeated failures (fallback.py).
"""
import json, math, pathlib, copy
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / 'data'
R = 8.314462618
NCELL = 10
EX = ['NGPC-MP', 'RPC-MP', 'NGPC-LP', 'RPC-LP', 'LCHX', 'SCHX']
COMPS = ['PR1', 'PR2', 'LR', 'SR1', 'SR2']
VALVES = ['pr1', 'pr2', 'lr', 'sr']
LOOPS = ['pr', 'lr', 'sr']
FF = ['FF-1', 'FF-2', 'FF-3']           # make-up into lr, sr, pr
FF_LOOP = {'FF-1': 'lr', 'FF-2': 'sr', 'FF-3': 'pr'}
ETA = 0.82
MOTOR = 0.97
RATED = np.array([65.0, 32.0, 65.0])      # shaft MW, PR / LR / SR trains (IEC 60034-1 5.5.3; plant.py)
DPSW, DPHOT, DPCOLD = 0.5, 0.5, 0.2        # bar (v10 point)
KTOP = [0, 0, 1, 1, 2, 3]                  # v10 boundary index at the top (warm end) of each exchanger
WIN = 201                                  # exchanger temperature window, points of 0.5 K
EXWIN = {'NGPC-MP': 210.0, 'RPC-MP': 210.0, 'NGPC-LP': 185.0, 'RPC-LP': 185.0, 'LCHX': 150.0, 'SCHX': 100.0}
# exchanger thermal mass, MJ/K (dynamics.json: 90 t x 0.9, 70 t x 0.9, 180 t x 0.8, 450 t x 27/55 x 0.65 kJ/kgK)
CAP = {'MP': 81.0, 'LP': 63.0, 'LCHX': 144.0, 'SCHX': 450 * 27 / 55 * 0.65}


def costs(w_shaft_MW):
    """Mode I cost J (USD/h) of the compressor shaft power, as plant.costs in v10."""
    q = w_shaft_MW / MOTOR / 0.42 * 3.6 / 1.05505585262 * 1.109
    return q * 9.0 + q * 0.05306 * 86.69 * 1.10


# ------------------------------------------------------------------------------------------------- tables
class Tables:
    """Peng-Robinson tables (data/tables.npz) stacked into one flat array for batched bilinear lookups."""
    def __init__(self, path=DATA / 'tables.npz'):
        z = np.load(path)
        self.z = {k: z[k] for k in z.files}
        self.T0, self.dT, self.nT = float(z['T0']), float(z['dT']), int(z['nT'])
        self.keys = ['hot.ng', 'hot.pr', 'hot.lr', 'hot.sr', 'cold.prMP', 'cold.prLP', 'cold.lr', 'cold.sr']
        self.fluid = {'hot.ng': 'ng', 'hot.pr': 'pr', 'hot.lr': 'lr', 'hot.sr': 'sr', 'cold.prMP': 'pr',
                      'cold.prLP': 'pr', 'cold.lr': 'lr', 'cold.sr': 'sr'}
        self.Pg = {k: tuple(self.z[k + '.P']) for k in self.keys}         # (P0, dP, nP)
        off, o = {}, 0
        for k in self.keys:
            off[k] = o; o += int(self.Pg[k][2]) * self.nT
        self.off, self.size = off, o
        self.flat = np.zeros(o)
        v = self.z['vap.T']; lp = self.z['vap.lnP']
        self.vT0, self.vdT, self.vnT = float(v[0]), float(v[1]), int(v[2])
        self.vlp0, self.vdlp, self.vnP = float(lp[0]), float(lp[1]), int(lp[2])
        self.vflat = np.zeros(6 * self.vnP * self.vnT)                     # h pr, lr, sr; s pr, lr, sr
        self.w = {'ng': None, 'pr': None, 'lr': None, 'sr': None}
        # PR leaves the accumulator as liquid and is only subcooled in the RPC tubes: every row of hot.pr is the
        # liquid branch (above the row's bubble point the liquid enthalpy is extrapolated linearly from the last
        # two liquid points), so that the bubble-point state at the condenser outlet is not smeared by the P grid
        self.z['hot.pr.h2p'] = self.z['hot.pr.h'].copy()                   # true PR enthalpy (two-phase above bubble)
        H = self.z['hot.pr.h'].copy(); B = self.z['hot.pr.bub']
        Tg = self.T0 + self.dT * np.arange(self.nT)
        for c in range(H.shape[0]):
            for i in range(H.shape[1]):
                jb = int(np.searchsorted(Tg, B[c, i])) - 1          # last grid point at or below the bubble point
                if 2 <= jb < self.nT - 1:
                    sl = (H[c, i, jb] - H[c, i, jb - 1]) / self.dT
                    H[c, i, jb + 1:] = H[c, i, jb] + sl * (Tg[jb + 1:] - Tg[jb])
        self.z['hot.pr.h'] = H
        self.dew = {}
        self.bub_pr = None
        th = self.z['theta']
        self.dtheta = float(th[1] - th[0])

    @staticmethod
    def blend(a, w):
        """Piecewise-linear blend along the composition axis (index 0..len-1), w in [0, len-1]."""
        m = a.shape[0] - 1
        w = min(max(w, 0.0), float(m))
        i = min(int(w), m - 1); f = w - i
        return (1 - f) * a[i] + f * a[i + 1]

    def set_comp(self, wd):
        """wd: blend index per fluid (ng: N2 shift, pr/lr/sr: make-up line). Refresh only what moved."""
        for f, w in wd.items():
            if self.w[f] is not None and abs(self.w[f] - w) < 2e-3:
                continue
            self.w[f] = w
            for k in self.keys:
                if self.fluid[k] == f:
                    a = self.blend(self.z[k + '.h'], w)
                    self.flat[self.off[k]:self.off[k] + a.size] = a.ravel()
                    if k.startswith('cold'):
                        self.dew[k] = self.blend(self.z[k + '.dew'], w)
                    if k == 'hot.pr':
                        self.bub_pr = self.blend(self.z['hot.pr.bub'], w)
                        self.h2p = self.blend(self.z['hot.pr.h2p'], w)
            if f != 'ng':
                j = LOOPS.index(f); n = self.vnP * self.vnT
                self.vflat[j * n:(j + 1) * n] = self.blend(self.z[f'vap.{f}.h'], w).ravel()
                self.vflat[(3 + j) * n:(4 + j) * n] = self.blend(self.z[f'vap.{f}.s'], w).ravel()

    def lookup_index(self, key, P):
        """Static part of a bilinear lookup: base flat index of the P row and P weight (P in bar)."""
        P0, dP, nP = self.Pg[key]
        fi = np.clip(np.nan_to_num((np.asarray(P, float) - P0) / dP, nan=0.0), 0.0, nP - 1.000001)
        i = fi.astype(int)
        return self.off[key] + i * self.nT, fi - i

    def ev(self, base, a, T, left=False):
        """Batched bilinear lookup on the stacked exchanger tables: h and dh/dT at temperature T (slope of the
        grid segment that contains T); with left=True also the slope of the segment to the left."""
        fj = np.fmin(np.fmax((T - self.T0) / self.dT, 0.0), self.nT - 1.000001)      # NaN -> 0
        j = fj.astype(int); b = fj - j
        idx = base + j
        t = self.flat
        v00 = t[idx]; v01 = t[idx + 1]; v10 = t[idx + self.nT]; v11 = t[idx + self.nT + 1]
        lo = v00 + b * (v01 - v00); hi = v10 + b * (v11 - v10)
        h = lo + a * (hi - lo)
        dh = ((v01 - v00) + a * ((v11 - v10) - (v01 - v00))) / self.dT
        if not left:
            return h, dh
        jm = np.maximum(idx - 1, base)
        dl = ((v00 - t[jm]) + a * ((v10 - t[jm + self.nT]) - (v00 - t[jm]))) / self.dT
        dl = np.where(j > 0, dl, dh)
        return h, dh, dl

    def vev(self, j, lnP, T, prop=0):
        """Vapour tables: prop 0 = h, 1 = s (scalar or array); j fluid index array (0 pr, 1 lr, 2 sr).
        Returns value and d/dT."""
        n = self.vnP * self.vnT
        fi = np.fmin(np.fmax((lnP - self.vlp0) / self.vdlp, 0.0), self.vnP - 1.000001); i = fi.astype(int); a = fi - i
        fj = np.fmin(np.fmax((T - self.vT0) / self.vdT, 0.0), self.vnT - 1.000001); jj = fj.astype(int); b = fj - jj
        idx = (j + 3 * prop) * n + i * self.vnT + jj
        t = self.vflat
        v00 = t[idx]; v01 = t[idx + 1]; v10 = t[idx + self.vnT]; v11 = t[idx + self.vnT + 1]
        lo = v00 + b * (v01 - v00); hi = v10 + b * (v11 - v10)
        return lo + a * (hi - lo), ((v01 - v00) + a * ((v11 - v10) - (v01 - v00))) / self.vdT

    def tdew(self, key, P):
        P0, dP, nP = self.Pg[key]
        fi = min(max((P - P0) / dP, 0.0), nP - 1.000001); i = int(fi); a = fi - i
        d = self.dew[key]
        return (1 - a) * d[i] + a * d[i + 1]

    def pr_excess(self, Tc, P):
        """Enthalpy (J/mol) of PR at (Tc, P) above saturated liquid at P, for a condenser outlet warmer than the bubble
        point (partial condensation). Rows are read at the same distance above their own bubble point, so the
        bubble-point kink is not smeared by the P grid."""
        P0, dP, nP = self.Pg['hot.pr']
        fi = min(max((P - P0) / dP, 0.0), nP - 1.000001); i = int(fi); a = fi - i
        b = self.bub_pr
        x = Tc - ((1 - a) * b[i] + a * b[i + 1])
        if x <= 0.0:
            return 0.0
        Tg0, dT, nT = self.T0, self.dT, self.nT
        out = 0.0
        for r, wgt in ((i, 1 - a), (i + 1, a)):
            row = self.h2p[r]
            hb = np.interp(b[r], Tg0 + dT * np.arange(nT), row)
            hx = np.interp(b[r] + x, Tg0 + dT * np.arange(nT), row)
            out += wgt * (hx - hb)
        return out

    def pbub_pr(self, T):
        """Bubble pressure (bar) of the PR at T (inverse of tbub_pr on the P grid of hot.pr)."""
        P0, dP, nP = self.Pg['hot.pr']
        return float(np.interp(T, self.bub_pr, P0 + dP * np.arange(int(nP))))

    def tbub_pr(self, P):
        P0, dP, nP = self.Pg['hot.pr']
        fi = min(max((P - P0) / dP, 0.0), nP - 1.000001); i = int(fi); a = fi - i
        d = self.bub_pr
        return (1 - a) * d[i] + a * d[i + 1]


# ------------------------------------------------------------------------------------------------- emulator
class Emulator:
    """step(u, d, faults) -> y at a fixed dt. See interface.md for every signal (units, ranges, bench codes)."""

    def __init__(self, dt=0.1, h=0.05, calib=None, config=None, tables=None):
        self.tab = tables or Tables()
        self.cal = calib if calib is not None else json.loads((DATA / 'calibration.json').read_text())
        self.cfg = dict(valve_mode='opening', actuator_tau={'valve': 0.0, 'motor': 0.0, 'ff': 0.0},
                        valve_rate=None, motor_rate=None, sensor_tau={}, noise={}, seed=1, comp_speedup=1.0,
                        tau_cool=20.0, pc_tauc=2.0, pc_cv='Pl', split_tic=True, split_ki=2e-4, delays=True, fallback=True, max_halvings=3, fail_limit=5)
        self.cfg.update(config or {})
        self.dt = float(dt)
        self.nsub = max(1, int(round(self.dt / h)))
        self.h = self.dt / self.nsub
        self.rng = np.random.default_rng(self.cfg['seed'])
        self._setup()
        self.reset()

    # -------------------------------------------------------------- static structure
    def _setup(self):
        c, t = self.cal, self.tab
        n = self.n = int(c.get('ncell', NCELL))
        self.UA = np.array([c['UA'][e] for e in EX]) * 1e6            # W/K, overall per exchanger
        self.phi = dict(MP=c['split']['MP'], LP=c['split']['LP'])
        capMP = CAP['MP'] * 1e6; capLP = CAP['LP'] * 1e6
        uaMP = c['UA']['NGPC-MP'] + c['UA']['RPC-MP']; uaLP = c['UA']['NGPC-LP'] + c['UA']['RPC-LP']
        cap = [capMP * c['UA']['NGPC-MP'] / uaMP, capMP * c['UA']['RPC-MP'] / uaMP,
               capLP * c['UA']['NGPC-LP'] / uaLP, capLP * c['UA']['RPC-LP'] / uaLP, CAP['LCHX'] * 1e6, CAP['SCHX'] * 1e6]
        self.Cw = np.array(cap)[:, None] / n * np.ones((6, n))          # J/K per cell
        self.UAc = 2.0 * self.UA[:, None] / n * np.ones((6, n))         # per cell and side (two equal resistances)
        # hot streams: (exchanger, table, stream name, P offset of the cell centres from the exchanger top)
        self.hot = [(0, 'hot.ng', 'ng'), (1, 'hot.pr', 'pr'), (1, 'hot.lr', 'lr'), (1, 'hot.sr', 'sr'),
                    (2, 'hot.ng', 'ng'), (3, 'hot.pr', 'pr2'), (3, 'hot.lr', 'lr'), (3, 'hot.sr', 'sr'),
                    (4, 'hot.ng', 'ng4'), (4, 'hot.lr', 'lr'), (4, 'hot.sr', 'sr'), (5, 'hot.ng', 'ng5'), (5, 'hot.sr', 'sr')]
        self.coldk = ['cold.prMP', 'cold.prMP', 'cold.prLP', 'cold.prLP', 'cold.lr', 'cold.sr']
        self.ex_k = [0, 0, 1, 1, 2, 3]                                   # v10 boundary index at the exchanger top
        self.win0 = np.array([EXWIN[e] for e in EX])
        self.Tmin = self.win0 + 1.0; self.Tmax = np.minimum(self.win0 + 0.5 * (WIN - 1), t.T0 + t.dT * (t.nT - 1)) - 1.0
        # query layout for one batched lookup: hot (stream, node/wall), cold (exchanger, node/wall)
        # per side and exchanger: walls (n), inlet nodes 0..n-1 (n), last node (1) -> 2n + 1 positions
        self.npos = 2 * n + 1
        S = len(self.hot)
        self.hslot = np.repeat(np.array([e for e, _, _ in self.hot]), self.npos) * self.npos + np.tile(np.arange(self.npos), S)
        self._plan()
        # nominal vapour-buffer constants k = Z R T / V (Pa/mol) for the 8 gas volumes
        self.vol = c['volumes']
        self.kV = np.array([v['k'] for v in self.vol.values()])
        self.vnames = list(self.vol.keys())     # pr.L pr.M pr.H lr.L lr.H sr.L sr.M sr.H
        self.Cv = c['Cv']
        self.Fn = c['Fnom']                     # nominal valve flows, mol/s
        self.u0 = c['u0']; self.d0 = c['d0']
        self.ffmax = {k: 0.01 * self.Fn[{'lr': 'lr', 'sr': 'sr', 'pr': 'pr1'}[FF_LOOP[k]]] *
                      (1.0 if FF_LOOP[k] != 'pr' else (self.Fn['pr1'] + self.Fn['pr2']) / self.Fn['pr1']) for k in FF}
        self.M = c['inventory_mol']             # loop inventories for the composition balance (dynamics.json)
        self.th_src = c['theta_src']            # distance to the make-up source on the line (theta units)
        self.delay = c['delays_s']
        self.pc = c['pc_tuning']
        self.ranges = c['ranges']
        self._sig_names()
        self._cj1 = np.array([0, 0, 0, 1, 2, 2]); self._cp1 = np.array([0] * 6 + [1] * 6)
        self._cj = np.array([0, 0, 1, 2, 2]); self._cp2 = np.array([1] * 5 + [0] * 10)
        self._vlo = t.vT0 + 1; self._vhi = t.vT0 + t.vdT * (t.vnT - 2)
        self._Tlo = np.repeat(self.Tmin[:, None], n + 1, axis=1); self._Thi = np.repeat(self.Tmax[:, None], n + 1, axis=1)
        self._nmin = 0.5e5 / self.kV; self._nmax = 80e5 / self.kV

    def _plan(self):
        """Static index plan of the one batched table lookup per rates() call."""
        t, n, npos = self.tab, self.n, self.npos
        oTw, oTh = 0, 6 * n
        oTc = oTh + 6 * (n + 1); oX = oTc + 6 * (n + 1)
        self.oX = oX
        PSRC = {'ng': 0, 'pr': 1, 'pr2': 1, 'lr': 2, 'sr': 3, 'ng4': 0, 'ng5': 0}
        CSRC = [4, 4, 5, 5, 6, 7]
        qT, qS, qO, qK = [], [], [], []
        cc = (np.arange(n) + 0.5) / n
        for e, key, s in self.hot:                      # exchanger part, stream-major
            po = -DPHOT * (KTOP[e] + cc)
            qT += [oTw + e * n + i for i in range(n)] + [oTh + e * (n + 1) + i for i in range(n)] + [oTh + e * (n + 1) + n]
            qO += list(po) + list(po) + [po[-1]]
            qS += [PSRC[s]] * npos; qK += [key] * npos
        srcT = {(0, 'ng'): oX + 0, (1, 'pr'): oX + 1, (1, 'lr'): oX + 2, (1, 'sr'): oX + 2,
                (2, 'ng'): oTh + 0 * (n + 1) + n, (3, 'pr2'): oTh + 1 * (n + 1) + n, (3, 'lr'): oTh + 1 * (n + 1) + n,
                (3, 'sr'): oTh + 1 * (n + 1) + n, (4, 'ng4'): oTh + 2 * (n + 1) + n, (4, 'lr'): oTh + 3 * (n + 1) + n,
                (4, 'sr'): oTh + 3 * (n + 1) + n, (5, 'ng5'): oTh + 4 * (n + 1) + n, (5, 'sr'): oTh + 4 * (n + 1) + n}
        self.nq_ex = len(qT)
        for e, key, s in self.hot:                      # inlet of each hot stream (cell 0 pressure)
            qT.append(srcT[(e, s)]); qO.append(-DPHOT * (KTOP[e] + 0.5 / n)); qS.append(PSRC[s]); qK.append(key)
        self.in_e = np.array([e for e, _, _ in self.hot])
        self.nq_in = len(qT)
        for e, key, s in [(1, 'hot.pr', 'pr'), (3, 'hot.pr', 'pr2'), (4, 'hot.lr', 'lr'), (5, 'hot.sr', 'sr')]:
            qT.append(oTh + e * (n + 1) + n); qO.append(-DPHOT * (KTOP[e] + 1)); qS.append(PSRC[s]); qK.append(key)
        self.nq_out = len(qT)
        for e in range(6):                              # cold part
            po = DPCOLD * cc
            qT += [oTw + e * n + i for i in range(n)] + [oTc + e * (n + 1) + i + 1 for i in range(n)] + [oTc + e * (n + 1)]
            qO += list(po) + list(po) + [po[0]]
            qS += [CSRC[e]] * npos; qK += [self.coldk[e]] * npos
        self.qT = np.array(qT); self.qS = np.array(qS); self.qO = np.array(qO)
        self.qP0 = np.array([t.Pg[k][0] for k in qK]); self.qdP = np.array([t.Pg[k][1] for k in qK])
        self.qnP = np.array([t.Pg[k][2] for k in qK]) - 1.000001; self.qoff = np.array([t.off[k] for k in qK])
        self.qstream = np.repeat(np.arange(len(self.hot)), npos)
        self.hot_names = [s for _, _, s in self.hot]

    def _sig_names(self):
        self.ynames = ['T_LNG', 'sh1', 'sh2', 'sh3', 'sh4', 'Tng1', 'Tng2', 'Tng3', 'pr.Ph', 'pr.Pm', 'pr.Pl', 'lr.Ph',
                       'lr.Pl', 'sr.Ph', 'sr.Pm', 'sr.Pl', 'F.pr1', 'F.pr2', 'F.lr', 'F.sr', 'PR.Tmix', 'LR.T2', 'SR1.T2',
                       'PR1.T2', 'PR2.T2', 'SR2.T2', 'motor.pr', 'motor.lr', 'motor.sr', 'W_total', 'J',
                       'pr.cond_margin', 'SCHX.dTN', 'minDT', 'F.ng', 'T.sea', 'T.feed', 'Tsw',
                       'F.FF-1', 'F.FF-2', 'F.FF-3', 'x.pr.C1', 'x.lr.C1', 'x.sr.C1', 'x.sr.N2',
                       'Q.pr.cond', 'Q.lr.cool', 'Q.sr.ic', 'Q.sr.ac', 'Tv.pr1', 'Tv.pr2', 'Tv.lr', 'Tv.sr',
                       'F.PR1', 'F.PR2', 'F.LR', 'F.SR1', 'F.SR2', 'm_inv.pr', 'm_inv.lr', 'm_inv.sr',
                       'pc1.out', 'pc2.out', 'pc3.out']

    # -------------------------------------------------------------- state
    def reset(self, state=None, u=None, d=None):
        c = self.cal
        if state is None:
            state = copy.deepcopy(c['x0'])
        self.x = {k: (np.array(v, float) if isinstance(v, list) else v) for k, v in state.items()}
        self.u = dict(self.u0 if u is None else u)
        self.d = dict(self.d0 if d is None else d)
        if 'pcO' not in self.x:
            self.x['pcO'] = np.array([self.u['Ph.' + l] for l in LOOPS], float)
        if 'phi' not in self.x:
            self.x['phi'] = np.array([self.phi['MP'], self.phi['LP']], float)
        self.act = {k: float(v) for k, v in self.x.get('act', {}).items()} if 'act' in self.x else None
        if self.act is None:
            self.act = {k: float(self.u[k]) for k in self._act_keys()}
        self.x['act'] = dict(self.act)
        self.t = 0.0
        self.good = copy.deepcopy(self.x)
        self._good_info = None
        self.fail = 0
        self.flags = dict(nan_restores=0, halvings=0, input_clipped=0, state_clipped=0, fallback_steps=0,
                          window_clipped=0, adaptive_splits=0)
        self.use_fallback = False
        self.fb = None
        nb = {k: int(math.ceil(v / self.dt)) + 2 for k, v in self.delay.items()}
        self.buf = {k: [None] * n for k, n in nb.items()}
        self.bufi = {k: 0 for k in nb}
        self.hold = {}
        self.slag = {}
        self.stuck = {}
        self._set_tables()
        self.y_true = self.outputs(self.x, self.u, self.d)
        for k in self.buf:                       # delay lines start full with the initial value
            self.buf[k] = [self.y_true[k]] * len(self.buf[k])
        return self.y_true

    def _act_keys(self):
        return ['W.' + k for k in COMPS] + ['v.' + k for k in VALVES] + ['ff.' + k for k in FF]

    def get_state(self):
        return {k: (v.tolist() if isinstance(v, np.ndarray) else (dict(v) if isinstance(v, dict) else v)) for k, v in self.x.items()}

    def set_state(self, s):
        self.x = {k: (np.array(v, float) if isinstance(v, list) else (dict(v) if isinstance(v, dict) else v)) for k, v in s.items()}
        self.act = dict(self.x['act'])
        self.good = copy.deepcopy(self.x)

    def _set_tables(self, x=None):
        x = self.x if x is None else x
        th = x['theta']
        wd = {'ng': (self.d.get('N2shift', 0.0) + 0.01) / 0.01}
        for i, l in enumerate(LOOPS):
            wd[l] = th[i] / self.tab.dtheta
        self.tab.set_comp(wd)

    # -------------------------------------------------------------- inputs
    def _clip_inputs(self, u, d):
        r = self.ranges
        uu, dd = dict(self.u), dict(self.d)
        clipped = 0
        for k, v in (u or {}).items():
            if k not in r['u']:
                continue
            if v is None or not np.isfinite(v):
                clipped += 1; continue                       # hold the last valid command
            lo, hi = r['u'][k]
            vv = min(max(float(v), lo), hi); clipped += abs(vv - v) > 1e-9 * max(1.0, abs(v)); uu[k] = vv
        for k, v in (d or {}).items():
            if k not in r['d']:
                continue
            if v is None or not np.isfinite(v):
                clipped += 1; continue
            lo, hi = r['d'][k]
            vv = min(max(float(v), lo), hi); clipped += vv != v; dd[k] = vv
        # train limits on shaft power: scale the casings of a train down together
        for (a, b), lim in ((('W.PR1', 'W.PR2'), RATED[0]), (('W.SR1', 'W.SR2'), RATED[2])):
            s = uu[a] + uu[b]
            if s > lim * (1 + 1e-9):
                uu[a] *= lim / s; uu[b] *= lim / s; clipped += 1
        if uu['W.LR'] > RATED[1] * (1 + 1e-9):
            uu['W.LR'] = RATED[1]; clipped += 1
        self.flags['input_clipped'] += int(clipped > 0)
        return uu, dd

    # -------------------------------------------------------------- derivative of the state
    def rates(self, x, u, d, out=False):
        t, n, npos = self.tab, self.n, self.npos
        a = x['act']
        P = x['n'] * self.kV / 1e5                              # bar: pr.L pr.M pr.H lr.L lr.H sr.L sr.M sr.H
        prL, prM, prH, lrL, lrH, srL, srM, srH = P.tolist()
        Tcool = float(x['Tcool'])
        Fng = self.cal['Fng0'] * d['feed']
        Tfeed = d['Tfeed'] + 273.15
        ffm = self.ffmax
        m1 = a['ff.FF-1'] * 0.01 * ffm['FF-1']; m2 = a['ff.FF-2'] * 0.01 * ffm['FF-2']; m3 = a['ff.FF-3'] * 0.01 * ffm['FF-3']
        # valve flows
        if self.cfg['valve_mode'] == 'flow':
            f2 = 0.02 * 1.0
            Fpr1 = a['v.pr1'] * 0.02 * self.Fn['pr1']; Fpr2 = a['v.pr2'] * 0.02 * self.Fn['pr2']
            Flr = a['v.lr'] * 0.02 * self.Fn['lr']; Fsr = a['v.sr'] * 0.02 * self.Fn['sr']
        else:
            Cv = self.Cv
            Fpr1 = Cv['pr1'] * a['v.pr1'] * 0.01 * math.sqrt(max(prH - 1.0 - prM - DPCOLD, 0.0))
            Fpr2 = Cv['pr2'] * a['v.pr2'] * 0.01 * math.sqrt(max(prH - 1.5 - prL - DPCOLD, 0.0))
            Flr = Cv['lr'] * a['v.lr'] * 0.01 * math.sqrt(max(lrH - 2.0 - lrL - DPCOLD, 0.0))
            Fsr = Cv['sr'] * a['v.sr'] * 0.01 * math.sqrt(max(srH - 2.5 - srL - DPCOLD, 0.0))
        flows = np.array([Fng, Fpr1 + Fpr2, Flr, Fsr, Fng, Fpr2, Flr, Fsr, Fng - m1, Flr, Fsr, Fng - m1 - m2, Fsr])
        phM, phL = (float(x['phi'][0]), float(x['phi'][1])) if self.cfg['split_tic'] else (self.phi['MP'], self.phi['LP'])
        Fcold = np.array([phM * Fpr1, (1 - phM) * Fpr1, phL * Fpr2, (1 - phL) * Fpr2, Flr, Fsr])
        # ---------------- one batched lookup: exchanger walls and nodes, hot inlets, valve inlets, cold side
        Tw, Th, Tc = x['Tw'], x['Th'], x['Tc']
        Tpr = min(Tcool, t.tbub_pr(prH - DPSW))       # accumulator: liquid at <= bubble point (v10 pr.cond at Ph - 0.5 bar)
        src = np.concatenate([Tw.ravel(), Th.ravel(), Tc.ravel(), (Tfeed, Tpr, Tcool)])
        TT = src[self.qT]
        Psrc = np.array([62.0, prH - DPSW, lrH - DPSW, srH - DPSW, prM, prL, lrL, srL])
        Pq = Psrc[self.qS] + self.qO
        fi = np.fmin(np.fmax((Pq - self.qP0) / self.qdP, 0.0), self.qnP)
        ii = fi.astype(np.int64)
        hv, dhv, dlv = t.ev(self.qoff + ii * t.nT, fi - ii, TT, left=True)
        m, mi_, mo = self.nq_ex, self.nq_in, self.nq_out
        wq = flows[self.qstream]
        Hh = np.bincount(self.hslot, weights=wq * hv[:m], minlength=6 * npos).reshape(6, npos)
        Ch = np.bincount(self.hslot, weights=wq * dhv[:m], minlength=6 * npos).reshape(6, npos)
        Chl = np.bincount(self.hslot, weights=wq * dlv[:m], minlength=6 * npos).reshape(6, npos)
        Hin_h = np.bincount(self.in_e, weights=flows * hv[m:mi_], minlength=6)
        if Tcool > Tpr + 1e-6:                  # partial condensation: vapour carried with the PR liquid
            exh = t.pr_excess(Tcool, prH - DPSW)
            Hin_h[1] += (Fpr1 + Fpr2) * exh
        hval = hv[mi_:mo]                                                 # pr1, pr2, lr, sr valve inlet h (J/mol)
        hc = hv[mo:].reshape(6, npos); dhc = dhv[mo:].reshape(6, npos)
        Hc = hc * Fcold[:, None]; Cc = dhc * Fcold[:, None]; Ccl = dlv[mo:].reshape(6, npos) * Fcold[:, None]
        Hin_c = Fcold * hval[[0, 0, 1, 1, 2, 3]]
        # ---------------- hot sweep (cells 0..n-1, warm to cold)
        HwH = Hh[:, :n]; HnH = Hh[:, n:2 * n]
        dT = Th[:, :n] - Tw
        big = np.abs(dT) > 0.02
        C = np.where(big, (HnH - HwH) / np.where(big, dT, 1.0), Ch[:, :n])
        C = np.maximum(C, 1e-3 * np.maximum(Ch[:, :n], 1.0))
        HH = self._sweep(Hin_h, -np.expm1(-self.UAc / C), HwH)
        Qh = HH[:, :-1] - HH[:, 1:]
        # ---------------- cold sweep (cells n-1..0, cold to warm)
        HwC = Hc[:, :n]; HnC = Hc[:, n:2 * n]
        dTc = Tc[:, 1:] - Tw
        big = np.abs(dTc) > 0.02
        Cc_ = np.where(big, (HnC - HwC) / np.where(big, dTc, 1.0), Cc[:, :n])
        Cc_ = np.maximum(Cc_, 1e-3 * np.maximum(Cc[:, :n], 1.0))
        HC = self._sweep(Hin_c, (-np.expm1(-self.UAc / Cc_))[:, ::-1], HwC[:, ::-1])[:, ::-1]
        Qc = HC[:, :-1] - HC[:, 1:]
        dTw = (Qh - Qc) / self.Cw
        # ---------------- node temperatures: one safeguarded Newton step from the stored values per step (slope of
        # the table segment in the direction of the step, the step kept inside that segment), so that a node at a
        # phase kink converges instead of cycling between two segments
        Hnh = np.concatenate([HnH, Hh[:, 2 * n:]], axis=1); Hnc = np.concatenate([Hc[:, 2 * n:], HnC], axis=1)
        sh_ = np.concatenate([Ch[:, n:2 * n], Ch[:, 2 * n:]], axis=1); sc_ = np.concatenate([Cc[:, 2 * n:], Cc[:, n:2 * n]], axis=1)
        Th_new = self._newton(Th, HH, Hnh, sh_, np.concatenate([Chl[:, n:2 * n], Chl[:, 2 * n:]], axis=1))
        Tc_new = self._newton(Tc, HC, Hnc, sc_, np.concatenate([Ccl[:, 2 * n:], Ccl[:, n:2 * n]], axis=1))
        # ---------------- compressors
        hMPv = (HC[0, 0] + HC[1, 0]) / max(Fpr1, 1e-6); hLPv = (HC[2, 0] + HC[3, 0]) / max(Fpr2, 1e-6)
        hLR = HC[4, 0] / max(Flr, 1e-6); hSR = HC[5, 0] / max(Fsr, 1e-6)
        cs = self._compressors(x, a, (prL, prM, prH, lrL, lrH, srL, srM, srH), hMPv, hLPv, hLR, hSR, Fpr1, Tcool)
        Fc = cs['F']
        # ---------------- field pressure loops pc1-pc3 (PI on Ph through inventory to / from storage)
        mi = np.zeros(3); dI = np.zeros(3); dO = np.zeros(3); Phsp = np.zeros(3)
        rPl = self.ranges['u']
        for i, (l, Ph, Pl) in enumerate((('pr', prH, prL), ('lr', lrH, lrL), ('sr', srH, srL))):
            pc = self.pc[l]
            if self.cfg['pc_cv'] == 'Pl':
                # field loop pc1-pc3 (v10 pairing Pl <- Ph): PI on the suction pressure writes the Ph set point
                eo = u['sp.pc%d' % (i + 1)] - Pl
                lo, hi = rPl['Ph.' + l]
                rawo = pc['Kco'] * eo + x['pcO'][i]
                Phsp[i] = min(max(rawo, lo), hi)
                dO[i] = (pc['Kco'] / pc['Tio'] * eo) if (lo < rawo < hi or (rawo - Phsp[i]) * eo < 0) else 0.0
            else:
                Phsp[i] = u['Ph.' + l]
            if i == 0:
                # PR condenser: uncondensed vapour gathers in the accumulator and lifts the pressure, so the
                # discharge pressure does not fall below the bubble pressure at the cooler outlet (+ cooler dP)
                pfl = t.pbub_pr(Tcool) + DPSW
                if Phsp[0] < pfl:
                    Phsp[0] = pfl
                    if self.cfg['pc_cv'] == 'Pl' and dO[0] < 0:       # integrator held while clamped
                        dO[0] = 0.0
            e = Phsp[i] - Ph
            raw = pc['Kc'] * e + x['pcI'][i]
            mi[i] = min(max(raw, -pc['max']), pc['max'])
            dI[i] = (pc['Kc'] / pc['Ti'] * e) if (abs(raw) < pc['max'] or raw * e < 0) else 0.0
        dn = np.array([Fpr2 - Fc[0] + m3, Fpr1 + Fc[0] - Fc[1], Fc[1] - Fpr1 - Fpr2 + mi[0],
                       Flr - Fc[2] + m1, Fc[2] - Flr + mi[1], Fsr - Fc[3] + m2, Fc[3] - Fc[4], Fc[4] - Fsr + mi[2]])
        # composition on the make-up line: d theta/dt = m (theta_src - theta) / M
        th = x['theta']; ts = self.th_src; M = self.M
        dth = np.array([m3 * (ts['pr'] - th[0]) / M['pr'], m1 * (ts['lr'] - th[1]) / M['lr'],
                        m2 * (ts['sr'] - th[2]) / M['sr']]) * self.cfg['comp_speedup']
        dTcool = (d['Tsea'] + 6.0 + 273.15 - Tcool) / max(self.cfg['tau_cool'], 1e-6)
        # cold PR split between the NG and the refrigerant precoolers (MP, LP): a slow integral loop moves the split
        # until both hot outlets leave at one temperature, the common boundary temperature of v10 [ASUMSI]
        if self.cfg['split_tic']:
            ki = self.cfg['split_ki']
            dphi = np.array([ki * (Th[0, n] - Th[1, n]), ki * (Th[2, n] - Th[3, n])])
        else:
            dphi = np.zeros(2)
        der = dict(Tw=dTw, n=dn, pcI=dI, pcO=dO, theta=dth, Tcool=dTcool, phi=dphi)
        alg = dict(Th=Th_new, Tc=Tc_new, comp=cs['T'])
        if out:
            Fv = {'pr1': Fpr1, 'pr2': Fpr2, 'lr': Flr, 'sr': Fsr}
            info = dict(P=P, Fv=Fv, Fc=dict(zip(COMPS, Fc)), Qh=Qh, Qc=Qc, HH=HH, HC=HC, cs=cs,
                        mi=dict(zip(LOOPS, mi)), mff={'FF-1': m1, 'FF-2': m2, 'FF-3': m3}, Fng=Fng, hval=hval, Phsp=Phsp,
                        rTh=HH - Hnh, rTc=HC - Hnc, sTh=sh_, sTc=sc_)
            return der, alg, info
        return der, alg

    def _newton(self, T, Ht, H, sR, sL):
        t = self.tab
        fj = np.fmin(np.fmax((T - t.T0) / t.dT, 0.0), t.nT - 1.000001)
        j = np.floor(fj); at = (fj - j) < 1e-9
        r = Ht - H
        left = (r < 0) & at
        sl = np.maximum(np.where(left, sL, sR), 1.0)
        lo = t.T0 + t.dT * np.where(left, j - 1, j)
        return np.minimum(np.maximum(T + r / sl, lo), lo + t.dT)

    @staticmethod
    def _sweep(H0, eps, Hw):
        """Closed form of H[i+1] = (1 - eps_i) H[i] + eps_i Hw_i along axis 1."""
        g = np.maximum(1.0 - eps, 1e-8)           # keeps prod(g) above underflow (NTU per cell <= 18)
        eps = 1.0 - g
        c = np.concatenate([np.ones((g.shape[0], 1)), np.cumprod(g, axis=1)], axis=1)     # c_k = prod_{j<k} g_j
        acc = np.cumsum(eps * Hw / c[:, 1:], axis=1)
        return c * np.concatenate([H0[:, None], H0[:, None] + acc], axis=1)

    def _compressors(self, x, a, P, hMPv, hLPv, hLR, hSR, Fpr1, Tcool):
        """Suction and outlet temperatures by one warm-started Newton step on the vapour tables (two batched
        lookups), isentropic outlet, F = W / dh with dh = (h2s - h1) / eta."""
        t = self.tab
        prL, prM, prH, lrL, lrH, srL, srM, srH = P
        T = x['comp']          # [T1: PR1 (LP), MPv, PR2 (mix), LR, SR1;  T2s x5;  T2 x5]
        W = np.array([a['W.PR1'], a['W.PR2'], a['W.LR'], a['W.SR1'], a['W.SR2']]) * 1e6
        dh0 = x['dh']
        Fpr1c = W[0] / max(dh0[0], 500.0)
        hmix = (Fpr1 * hMPv + Fpr1c * (hLPv + dh0[0])) / max(Fpr1 + Fpr1c, 1e-6)
        h1 = np.array([hLPv, hMPv, hmix, hLR, hSR])
        lsr2 = math.log((srM - DPSW) * 1e5)
        lp1 = np.log(np.array([prL, prM, prM, lrL, srL, srM - DPSW]) * 1e5)
        # call 1: h at the stored suction temperatures (5), h at the SR2 inlet (Tcool), s at the same points
        j1 = self._cj1; T1q = np.concatenate([T[0:5], (Tcool,)])
        v, dv = t.vev(np.concatenate([j1, j1]), np.concatenate([lp1, lp1]), np.concatenate([T1q, T1q]), self._cp1)
        hh, dh = v[:6], dv[:6]; ss_, ds_ = v[6:], dv[6:]
        T1 = T[0:5] + (h1 - hh[:5]) / np.maximum(dh[:5], 1.0)
        T1 = np.fmin(np.fmax(T1, self._vlo), self._vhi)
        s1all = ss_[:5] + ds_[:5] * (T1 - T[0:5])
        s1 = np.array([s1all[0], s1all[2], s1all[3], s1all[4], ss_[5]])        # PR1, PR2, LR, SR1, SR2 inlets
        hin = np.array([h1[0], h1[2], h1[3], h1[4], hh[5]])
        lpo = np.log(np.array([prM, prH, lrH, srM, srH]) * 1e5)
        # call 2: s and h at the stored isentropic outlet T2s, h at the stored outlet T2
        j = self._cj
        T2s = T[5:10]; T2 = T[10:15]
        v, dv = t.vev(np.concatenate([j, j, j]), np.concatenate([lpo, lpo, lpo]), np.concatenate([T2s, T2s, T2]), self._cp2)
        T2sn = np.fmin(np.fmax(T2s + (s1 - v[:5]) / np.maximum(dv[:5], 1e-4), self._vlo), self._vhi)
        h2s = v[5:10] + dv[5:10] * (T2sn - T2s)
        dhs = np.maximum((h2s - hin) / ETA, 500.0)
        h2 = hin + dhs
        T2n = np.fmin(np.fmax(T2 + (h2 - v[10:15]) / np.maximum(dv[10:15], 1.0), self._vlo), self._vhi)
        return dict(F=W / dhs, T=np.concatenate([T1, T2sn, T2n]), dh=dhs, h2=h2, hin=hin, T1=T1, T2=T2n)

    # -------------------------------------------------------------- integration
    def _substep(self, x, u, d, h):
        der, alg, info = self.rates(x, u, d, out=True)
        y = {k: (v.copy() if isinstance(v, np.ndarray) else (dict(v) if isinstance(v, dict) else v)) for k, v in x.items()}
        y['Tw'] = x['Tw'] + h * der['Tw']
        y['n'] = x['n'] + h * der['n']
        y['pcI'] = x['pcI'] + h * der['pcI']
        y['pcO'] = x['pcO'] + h * der['pcO']
        y['phi'] = x['phi'] + h * der['phi']
        y['theta'] = x['theta'] + h * der['theta']
        y['Tcool'] = x['Tcool'] + h * der['Tcool']
        y['Th'] = alg['Th']; y['Tc'] = alg['Tc']; y['comp'] = alg['comp']; y['dh'] = info['cs']['dh']
        self._info = info
        return y, der, info

    def _actuators(self, u, h):
        """First-order actuators with optional rate limits; a stuck actuator holds its position."""
        tau = self.cfg['actuator_tau']
        for k in self._act_keys():
            grp = 'motor' if k.startswith('W.') else ('valve' if k.startswith('v.') else 'ff')
            if k in self.stuck:
                continue
            target = u[k]
            ta = tau.get(grp, 0.0)
            new = target if ta <= 0 else self.act[k] + (target - self.act[k]) * (1 - math.exp(-h / ta))
            rate = self.cfg['motor_rate'] if grp == 'motor' else (self.cfg['valve_rate'] if grp == 'valve' else None)
            if rate:
                new = self.act[k] + min(max(new - self.act[k], -rate * h), rate * h)
            self.act[k] = new

    def _clip_state(self, x):
        lo = self._Tlo; hi = self._Thi
        c = 0
        for k, l_, h_ in (('Tw', lo[:, :self.n], hi[:, :self.n]), ('Th', lo, hi), ('Tc', lo, hi)):
            v = x[k]
            if (v < l_).any() or (v > h_).any():
                x[k] = np.minimum(np.maximum(v, l_), h_); c += 1
        v = x['n']
        if (v < self._nmin).any() or (v > self._nmax).any():
            x['n'] = np.minimum(np.maximum(v, self._nmin), self._nmax); c += 1
        v = x['phi']
        if (v < 0.02).any() or (v > 0.6).any():
            x['phi'] = np.minimum(np.maximum(v, 0.02), 0.6); c += 1
        v = x['theta']
        if (v < 0).any() or (v > 0.10).any():
            x['theta'] = np.minimum(np.maximum(v, 0.0), 0.10); c += 1
        if c: self.flags['state_clipped'] += 1
        return x

    @staticmethod
    def _finite(x):
        s = float(x['Tw'].sum() + x['Th'].sum() + x['Tc'].sum() + x['n'].sum() + x['comp'].sum() + x['dh'].sum()
                  + x['pcI'].sum() + x['pcO'].sum() + x['phi'].sum() + x['theta'].sum()) + float(x['Tcool'])
        return math.isfinite(s)

    def _integrate(self, x, u, d, h, depth=0):
        """Explicit Euler substep with an adaptive split: a substep that moves a wall by > 2 K or a buffer by > 5 %
        is repeated as two half substeps (up to 3 levels)."""
        y, der, info = self._substep(x, u, d, h)
        big = (np.max(np.abs(h * der['Tw'])) > 2.0) or (np.max(np.abs(h * der['n']) / np.maximum(x['n'], 1.0)) > 0.05)
        if (big or not self._finite(y)) and depth < self.cfg['max_halvings']:
            self.flags['adaptive_splits'] += 1
            y1 = self._integrate(x, u, d, h / 2, depth + 1)
            return self._integrate(y1, u, d, h / 2, depth + 1)
        return self._clip_state(y)

    def step(self, u=None, d=None, faults=None):
        """Advance one fixed step dt. u, d: dicts (partial allowed; missing entries hold). faults: see interface.md.
        Returns the measured outputs y (dict); true values in self.y_true, flags in self.flags."""
        uu, dd = self._clip_inputs(u, d)
        self.u, self.d = uu, dd
        faults = faults or {}
        self.stuck = {k[6:]: True for k, f in faults.items() if k.startswith('stuck.') and f}
        if self.use_fallback:
            return self._fallback_step(uu, dd, faults)
        x = dict(self.x)
        ok = True
        try:
            for _ in range(self.nsub):
                self._actuators(uu, self.h)
                x['act'] = dict(self.act)
                self._set_tables(x)
                x = self._integrate(x, uu, dd, self.h)
            ok = self._finite(x)
        except (FloatingPointError, ValueError, ZeroDivisionError, OverflowError):
            ok = False
        if not ok:
            self.flags['nan_restores'] += 1
            self.fail += 1
            x = copy.deepcopy(self.good)
            self.act = dict(x['act'])
            if self.fail >= self.cfg['fail_limit'] and self.cfg['fallback']:
                self.use_fallback = True
        else:
            self.fail = 0
            self.good = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in x.items()}
            self._good_info = self._info
        self.x = x
        self.t += self.dt
        if ok:
            self.y_true = self.outputs(x, uu, dd, self._info)
        else:                                   # restored state: outputs of the last good step
            try:
                self.y_true = self.outputs(x, uu, dd, self._good_info)
            except (FloatingPointError, ValueError, ZeroDivisionError, OverflowError, AttributeError):
                pass
        return self.measure(self.y_true, faults)

    def _fallback_step(self, u, d, faults):
        from fallback import Fallback  # noqa: local import keeps the emulator numpy-only when not needed
        if self.fb is None:
            self.fb = Fallback(dt=self.dt, calib=self.cal)
            self.fb.reset_from(self.y_true, u, d, pc_cv=self.cfg['pc_cv'])
        self.flags['fallback_steps'] += 1
        self.t += self.dt
        self.y_true = self.fb.step(u, d)
        return self.measure(self.y_true, faults)

    # -------------------------------------------------------------- outputs
    def outputs(self, x, u, d, info=None):
        """True values of every signal. info: rates() of the last substep (flows, compressor results); the
        temperatures and pressures are those of the new state x."""
        if info is None:
            _, _, info = self.rates(x, u, d, out=True)
        t, n = self.tab, self.n
        P = x['n'] * self.kV / 1e5
        cs = info['cs']; Fv = info['Fv']; Fc = info['Fc']
        Th = x['Th']; Tc = x['Tc']
        T1 = x['comp'][0:5]; T2 = x['comp'][10:15]
        a = x['act']
        Wsh = np.array([a['W.' + k] for k in COMPS])
        y = {}
        y['T_LNG'] = Th[5, n] - 273.15
        y['Tng1'] = Th[0, n] - 273.15; y['Tng2'] = Th[2, n] - 273.15; y['Tng3'] = Th[4, n] - 273.15
        y['sh1'] = T1[1] - t.tdew('cold.prMP', P[1]); y['sh2'] = T1[0] - t.tdew('cold.prLP', P[0])
        y['sh3'] = T1[3] - t.tdew('cold.lr', P[3]); y['sh4'] = T1[4] - t.tdew('cold.sr', P[5])
        for k, v in zip(('pr.Pl', 'pr.Pm', 'pr.Ph', 'lr.Pl', 'lr.Ph', 'sr.Pl', 'sr.Pm', 'sr.Ph'), P):
            y[k] = v
        for k in VALVES:
            y['F.' + k] = Fv[k]
        for k in COMPS:
            y['F.' + k] = Fc[k]
        y['PR.Tmix'] = T1[2]; y['LR.T2'] = T2[2]; y['SR1.T2'] = T2[3]
        y['PR1.T2'] = T2[0]; y['PR2.T2'] = T2[1]; y['SR2.T2'] = T2[4]
        y['motor.pr'] = (Wsh[0] + Wsh[1]) / MOTOR; y['motor.lr'] = Wsh[2] / MOTOR; y['motor.sr'] = (Wsh[3] + Wsh[4]) / MOTOR
        y['W_total'] = Wsh.sum()
        y['J'] = costs(y['W_total'])
        y['pr.cond_margin'] = t.tbub_pr(P[2] - DPSW) - x['Tcool']
        y['SCHX.dTN'] = Th[5, 0] - Tc[5, 0]
        y['minDT'] = np.min(Th - Tc)
        y['F.ng'] = info['Fng']; y['T.sea'] = d['Tsea']; y['T.feed'] = d['Tfeed']; y['Tsw'] = x['Tcool'] - 273.15
        for k in FF:
            y['F.' + k] = info['mff'][k]
        th = x['theta']; x0c = self.cal['x0comp']; dr = self.cal['dir']
        y['x.pr.C1'] = x0c['pr'][1] + th[0] * dr['pr'][1]; y['x.lr.C1'] = x0c['lr'][1] + th[1] * dr['lr'][1]
        y['x.sr.C1'] = x0c['sr'][1] + th[2] * dr['sr'][1]; y['x.sr.N2'] = x0c['sr'][0] + th[2] * dr['sr'][0]
        # cooler duties (MW): compressor discharge enthalpy to the cooler outlet at Tcool
        h2 = cs['h2']
        b = []; w = []
        for key, p_ in (('hot.pr', P[2] - DPSW), ('hot.lr', P[4] - DPSW), ('hot.sr', P[7] - DPSW)):
            bb, ww = t.lookup_index(key, np.array([p_])); b.append(bb); w.append(ww)
        hq, _ = t.ev(np.concatenate(b), np.concatenate(w), np.full(3, x['Tcool']))
        y['Q.pr.cond'] = Fc['PR2'] * (h2[1] - hq[0]) / 1e6
        y['Q.lr.cool'] = Fc['LR'] * (h2[2] - hq[1]) / 1e6
        y['Q.sr.ic'] = Fc['SR1'] * (h2[3] - cs['hin'][4]) / 1e6
        y['Q.sr.ac'] = Fc['SR2'] * (h2[4] - hq[2]) / 1e6
        y['Tv.pr1'] = Tc[0, n] - 273.15; y['Tv.pr2'] = Tc[2, n] - 273.15; y['Tv.lr'] = Tc[4, n] - 273.15; y['Tv.sr'] = Tc[5, n] - 273.15
        for l in LOOPS:
            y['m_inv.' + l] = info['mi'][l]
        for i in range(3):
            y['pc%d.out' % (i + 1)] = info['Phsp'][i]
        return {k: float(v) for k, v in y.items()}

    def measure(self, y, faults):
        """Measured signals: transport delay, optional sensor lag and noise, then faults (only the signals that
        have one of these are touched; the others pass through)."""
        out = dict(y)
        keys = set(self.delay) if self.cfg['delays'] else set()
        keys |= set(self.cfg['sensor_tau']) | set(self.cfg['noise']) | set(faults) | set(self.hold)
        for k in keys:
            if k not in y:
                continue
            v = y[k]
            if self.cfg['delays'] and k in self.delay:
                v = self._delay(k, v)
            tau = self.cfg['sensor_tau'].get(k, 0.0)
            if tau > 0:
                p = self.slag.get(k, v); v = p + (v - p) * (1 - math.exp(-self.dt / tau)); self.slag[k] = v
            f = faults.get(k) or {}
            sg = math.hypot(self.cfg['noise'].get(k, 0.0), f.get('noise', 0.0))
            if sg > 0:
                v = v + sg * self.rng.standard_normal()
            v = v + f.get('bias', 0.0)
            if f.get('freeze'):
                v = self.hold.setdefault(k, v)
            else:
                self.hold.pop(k, None)
            if f.get('cut'):
                v = self.ranges['y'].get(k, [v, v])[0] if f.get('cut') is True else f['cut']
            out[k] = v
        return out

    def _delay(self, k, v):
        """Ring buffer with linear interpolation between samples (delay theta in s)."""
        b = self.buf[k]; i = self.bufi[k]
        b[i] = v
        self.bufi[k] = (i + 1) % len(b)
        th = self.delay[k] / self.dt
        m = int(th); f = th - m
        a = b[(i - m) % len(b)]; c = b[(i - m - 1) % len(b)]
        if a is None: a = v
        if c is None: c = a
        return (1 - f) * a + f * c


# ------------------------------------------------------------------------------------------------- steady state
def steady_state(em, u=None, d=None, x0=None, tol=1e-7, maxit=40, verbose=False):
    """Steady state of the emulator at inputs u, d: Newton on the fixed point of one substep (finite-difference
    Jacobian, damped). Needs only numpy. Returns (state, info)."""
    em.u, em.d = em._clip_inputs(u, d)
    for k in em._act_keys():
        em.act[k] = em.u[k]
    x = copy.deepcopy(x0 if x0 is not None else em.x)
    x['act'] = dict(em.act)
    em._set_tables(x)
    keys = ['Tw', 'n', 'pcI', 'pcO', 'phi', 'Tcool', 'Th', 'Tc', 'comp', 'dh']
    shapes = {k: np.shape(x[k]) for k in keys}
    sizes = {k: int(np.prod(shapes[k])) for k in keys}

    def pack(z):
        return np.concatenate([np.ravel(z[k]) for k in keys])

    def unpack(v):
        z = dict(x); o = 0
        for k in keys:
            s = sizes[k]
            z[k] = v[o:o + s].reshape(shapes[k]) if shapes[k] else float(v[o]); o += s
        return z
    # scaled residual: rates for dynamic states, (new - old) for algebraic memory
    scale = {'Tw': 1.0, 'n': 1e-2, 'pcI': 1e-2, 'pcO': 1.0, 'phi': 1e3, 'Tcool': 1.0, 'Th': 1.0, 'Tc': 1.0, 'comp': 1.0, 'dh': 1e-3}

    # node residual: enthalpy mismatch (W) over a slope frozen at the start, so the residual is continuous in T
    # across phase kinks of the tables (the dynamic node update is a safeguarded Newton step, see rates())
    _, _, info0 = em.rates(unpack(pack(x)), em.u, em.d, out=True)
    sfr = {'Th': np.maximum(info0['sTh'], 1e3), 'Tc': np.maximum(info0['sTc'], 1e3)}

    def resid(v):
        z = unpack(v)
        try:
            der, alg, info = em.rates(z, em.u, em.d, out=True)
        except (ValueError, IndexError, ZeroDivisionError, OverflowError):
            return np.full(len(v), np.inf)
        r = []
        for k in keys:
            if k in der:
                r.append(np.ravel(der[k]) * scale[k] * (50.0 if k == 'Tw' else 1.0))
            elif k == 'dh':
                r.append((np.ravel(info['cs']['dh']) - np.ravel(z['dh'])) * scale[k])
            elif k in sfr:
                r.append(np.ravel(info['r' + k] / sfr[k]) * scale[k])
            else:
                r.append((np.ravel(alg[k]) - np.ravel(z[k])) * scale[k])
        return np.concatenate(r)
    # pre-iterate the dynamics a little (pseudo-transient) to land near the fixed point
    v = pack(x)
    r = resid(v)
    hist = []
    for it in range(maxit):
        nr = float(np.max(np.abs(r)))
        hist.append(nr)
        if verbose: print('ss it', it, nr, flush=True)
        if nr < tol: break
        J = np.empty((len(r), len(v)))
        for i in range(len(v)):
            dv = 1e-6 * max(1.0, abs(v[i]))
            vv = v.copy(); vv[i] += dv
            J[:, i] = (resid(vv) - r) / dv
        try:
            step = np.linalg.lstsq(J, -r, rcond=None)[0]
        except np.linalg.LinAlgError:
            break
        lam = 1.0
        for _ in range(12):
            vn = v + lam * step
            rn = resid(vn)
            if np.all(np.isfinite(rn)) and np.max(np.abs(rn)) < nr * (1 - 1e-4 * lam):
                break
            lam *= 0.5
        v, r = vn, rn
    z = unpack(v)
    for k in ('Tw', 'Th', 'Tc', 'comp', 'n', 'pcI', 'pcO', 'phi', 'theta'):
        if isinstance(z[k], np.ndarray): z[k] = z[k].copy()
    return z, dict(residual=float(np.max(np.abs(r))), iterations=len(hist), history=hist)
