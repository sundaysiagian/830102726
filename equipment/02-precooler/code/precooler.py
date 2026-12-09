"""Precooler NG1A + NG1B (equipment 2 + 3 merged): multistream plate-fin model, steps 1-3.

Basis (option B, 7 Dec 2026): Jensen (2003) NTNU MSc with Statoil.
  compositions  Table E.1 (wt%)                                   -> converted to mol%
  flows, temps  Table E.5 (hot streams 2-5, cold stream 1)
  pressures     section 3.1 text: PR about 21 bar, LR about 20 bar, SR about 38 bar; NG about 62 bar (p.7)
Assumptions (flagged in the PDF):
  [A1] PR hot side at 24 bar, not 21: liquid at 12 C needs at least 23.5 bar (bubble pressure of 65/35 wt% C2/C3)
       (the PR leaves the seawater condenser as liquid). At 21 bar Peng-Robinson gives 48 % vapour.
  [A2] Each hot stream at constant pressure = inlet - 0.25 bar (mean of the 0.5 bar drop, Jensen & Skogestad 2006);
       cold PR at constant 8.7 / 3.3 bar.
  [A3] All hot streams of a stage leave at the same temperature (as Table E.5 shows).
  [A4] One UA per stage on the composite curves (counter-current, N equal-duty segments).
  [A5] PR evaporating flow per stage is computed from the energy balance; the Table E.5 flows are a check.
Streams: 1 PR cold (evaporating), 2 NG, 3 PR liquid (hot), 4 LR (liquefaction refrigerant), 5 SR (subcooling refrigerant).
"""
import os, sys
import numpy as np
_here = os.path.dirname(os.path.abspath(__file__))
for _p in (_here, os.path.join(_here, '..', '..', '01-seawater-cooler', 'code'),
           os.path.join(_here, '..', '..', 'SeawaterCooler', 'code')):
    sys.path.insert(0, _p)
import eos
from eos import Cubic

K = 273.15
pr = Cubic('PR')
MW = eos.MW                                          # g/mol, order N2, C1, C2, C3


def wt2mol(w):
    n = np.array(w, float) / MW
    return n / n.sum()


Z = {'NG': wt2mol([3, 90, 5, 2]), 'PR': wt2mol([0, 0, 65, 35]),
     'LR': wt2mol([0, 5, 90, 5]), 'SR': wt2mol([10, 50, 40, 0])}
P_HOT = {'NG': 62e5, 'PR': 24.0e5, 'LR': 20e5, 'SR': 38e5}     # inlet pressures [A1]
DP_HOT = 0.5e5
P_COLD = {'A': 8.7e5, 'B': 3.3e5}
KGH = {'A': {'NG': 627101, 'PR': 1606918, 'LR': 434260, 'SR': 463642, 'PRc': 969466},
       'B': {'NG': 613706, 'PR': 551308, 'LR': 434260, 'SR': 463642, 'PRc': 505572}}
T_IN = {'A': {'NG': 12, 'PR': 12, 'LR': 12, 'SR': 12}, 'B': {'NG': -27, 'PR': -21, 'LR': -21, 'SR': -21}}
T_OUT = {'A': -21, 'B': -53}
T_COLD = {'A': (-24, -9), 'B': (-55, -27)}            # PR cold in -> out (Table E.5)
GRID = {'A': (232.0, 292.0), 'B': (205.0, 265.0)}


def wilson(T, P):
    return eos.Pc / P * np.exp(5.373 * (1 + eos.w) * (1 - eos.Tc / T))


def flash(z, T, P, K0=None, it=300, tol=1e-9):
    """PT flash, successive substitution, warm start from K0. Returns vapour fraction, h (J/mol), K."""
    z = np.asarray(z, float); nz = z > 0
    Kv = wilson(T, P) if K0 is None else K0.copy()
    for _ in range(it):
        Kv = np.where(nz, Kv, 1.0)
        if np.sum(z * (Kv - 1)) <= 0:
            return 0.0, pr.h(z, T, P, 'L'), Kv
        if np.sum(z * (Kv - 1) / Kv) >= 0:
            return 1.0, pr.h(z, T, P, 'V'), Kv
        lo, hi = 0.0, 1.0
        for _ in range(60):
            b = (lo + hi) / 2
            lo, hi = (b, hi) if np.sum(z * (Kv - 1) / (1 + b * (Kv - 1))) > 0 else (lo, b)
        x = z / (1 + b * (Kv - 1)); y = Kv * x; x /= x.sum(); y /= y.sum()
        Kn = np.where(nz, np.exp(pr.state(x, T, P, 'L')['lnphi'] - pr.state(y, T, P, 'V')['lnphi']), 1.0)
        done = np.max(np.abs(np.log(Kn[nz]) - np.log(Kv[nz]))) < tol
        Kv = Kn
        if done:
            break
    return b, b * pr.h(y, T, P, 'V') + (1 - b) * pr.h(x, T, P, 'L'), Kv


def table(z, P, Tg):
    """Mass enthalpy (J/kg) and vapour fraction on a T grid at fixed P."""
    hs = np.empty_like(Tg); bs = np.empty_like(Tg); K0 = None
    for i in range(len(Tg) - 1, -1, -1):
        b, h, Kv = flash(z, Tg[i], P, K0)
        hs[i], bs[i] = h / (z @ MW / 1000), b
        K0 = Kv if 0 < b < 1 else None
    return hs, bs


_COLD = {}
TG_COLD = np.arange(205.0, 295.0 + 1e-9, 0.05)
P_KEY = 10.0                                       # Pa: cold tables at the pressure itself, cached to 10 Pa


def _cold_raw(Pg):
    key = int(round(Pg / P_KEY))
    if key not in _COLD:
        _COLD[key] = table(Z['PR'], key * P_KEY, TG_COLD)
    return _COLD[key]


def cold_table(Pc):
    """PR mass enthalpy and vapour fraction on TG_COLD at Pc, computed at Pc itself.

    No interpolation between tables at neighbouring pressures: the interpolated vapour fraction only
    reaches 1 where both tables do, which turns the dew point into a step function of pressure."""
    return _cold_raw(Pc)


def _crossing(beta, level, TG):
    """Temperature where the vapour fraction crosses `level`, linear between grid points."""
    i = int(np.argmax(beta >= level))
    if i == 0:
        return TG[0]
    return float(np.interp(level, beta[i - 1:i + 1], TG[i - 1:i + 1]))


def T_at_beta(Pc, beta):
    """Temperature where the PR mixture has vapour fraction beta at Pc."""
    hb = cold_table(Pc)[1]
    i = int(np.argmax(hb > beta))                  # first grid point above beta
    return np.interp(beta, hb[i - 1:i + 1], TG_COLD[i - 1:i + 1])


_DEW = {}


def dew_T(Pc):
    """Dew temperature (K) of the PR mixture at Pc: bisection on T with the same flash the tables use,
    so it agrees with the cold tables; cached per pressure (10 Pa)."""
    key = int(round(Pc / P_KEY))
    if key not in _DEW:
        Pk, lo, hi = key * P_KEY, 150.0, 320.0
        for _ in range(48):
            m = 0.5 * (lo + hi)
            lo, hi = (lo, m) if flash(Z['PR'], m, Pk)[0] >= 1.0 - 1e-12 else (m, hi)
        _DEW[key] = 0.5 * (lo + hi)
    return _DEW[key]


class Stage:
    """One precooler stage: hot streams NG, PR, LR, SR; cold PR evaporating."""

    def __init__(self, st, dT=0.05):
        self.st = st
        self.Tg = np.arange(GRID[st][0], GRID[st][1] + 1e-9, dT)
        # mean hot-side pressure [A2]: stage A inlet - 0.25 bar; stage B inlet - 0.5 - 0.25 bar
        self.hot = {s: table(Z[s], P_HOT[s] - (0.5 if st == 'A' else 1.5) * DP_HOT, self.Tg) for s in Z}
        self.Pc = P_COLD[st]

    @property
    def cold(self):
        return cold_table(self.Pc)

    def m(self, s, scale=1.0):
        return KGH[self.st][s] / 3600 * scale        # kg/s

    def H_hot(self, T, Tin, scale=1.0, only=None):
        """Composite hot-side enthalpy flow (W, relative) at temperature T for given inlet
        temperatures. `only` restricts the sum to a subset of the hot streams, which k_down
        needs: not every hot stream continues downstream."""
        tot = 0.0
        for s in (('NG', 'PR', 'LR', 'SR') if only is None else only):
            Tc = min(T, Tin[s])                        # a stream contributes only below its inlet
            tot += self.m(s, scale) * np.interp(Tc, self.Tg, self.hot[s][0])
        return tot

    def design(self, Tout=None, N=400, Tc_in=None, Tc_out=None, scale=1.0, Tin=None):
        Tin = {s: (T_IN[self.st][s] if Tin is None else Tin[s]) + K for s in T_IN[self.st]}
        Tout = (T_OUT[self.st] if Tout is None else Tout) + K
        tci = (T_COLD[self.st][0] if Tc_in is None else Tc_in) + K
        tco = (T_COLD[self.st][1] if Tc_out is None else Tc_out) + K
        Thot_max = max(Tin.values())
        Hmax, Hmin = self.H_hot(Thot_max, Tin, scale), self.H_hot(Tout, Tin, scale)
        Q = Hmax - Hmin
        hc = self.cold[0]; hci, hco = np.interp(tci, TG_COLD, hc), np.interp(tco, TG_COLD, hc)
        mc = Q / (hco - hci)                            # kg/s PR evaporating [A5]
        # hot temperature profile at equal duty steps from the warm end
        Th_grid = np.linspace(Tout, Thot_max, 4001)
        Hh = sum(self.m(s, scale) * np.interp(np.minimum(Th_grid, Tin[s]), self.Tg, self.hot[s][0])
                 for s in ('NG', 'PR', 'LR', 'SR'))
        q = np.linspace(0, Q, N + 1)
        Th = np.interp(Hmax - q, Hh, Th_grid)
        Tc = np.interp(hco - q / mc, hc, TG_COLD)
        dT = Th - Tc
        out = dict(Q=Q, mc=mc, q=q, Th=Th, Tc=Tc, dT=dT, Tin=Tin, Tout=Tout, tci=tci, tco=tco)
        if np.any(dT <= 0):
            return dict(out, feasible=False)
        a, b = dT[:-1], dT[1:]
        lm = np.where(np.abs(a - b) < 1e-9, a, (a - b) / np.log(a / b))
        k = int(np.argmin(dT))
        return dict(out, feasible=True, UA=np.sum((Q / N) / lm), pinch=dT[k], pinch_at=q[k] / Q)

    def stream_duties(self, Tout=None):
        Tout = (T_OUT[self.st] if Tout is None else Tout) + K
        d = {}
        for s in ('NG', 'PR', 'LR', 'SR'):
            Ti = T_IN[self.st][s] + K
            hi, ho = np.interp(Ti, self.Tg, self.hot[s][0]), np.interp(Tout, self.Tg, self.hot[s][0])
            bi, bo = np.interp(Ti, self.Tg, self.hot[s][1]), np.interp(Tout, self.Tg, self.hot[s][1])
            d[s] = (self.m(s) * (hi - ho), bi, bo)
        return d


# --- operation (UA fixed) --------------------------------------------------------------
# PR side held as in the plant data: vapour fraction after the valve and superheat at the outlet
BETA_IN = {'A': 0.3151, 'B': 0.1472}               # -24 C at 8.7 bar, -55 C at 3.3 bar (Table E.5)
SH_OUT = {'A': 1.83, 'B': 11.10}                   # K above dew: -9 C at 8.7 bar, -27 C at 3.3 bar
COLUMN_DT = -6.0                                   # NG: -21 C out of NG1A, -27 C into NG1B (separation column)


def pr_states(Pc, st):
    return T_at_beta(Pc, BETA_IN[st]) - K, dew_T(Pc) + SH_OUT[st] - K


def operate_stage(S, Pc, UA, Tin, scale=1.0, N=200):
    """Common hot outlet temperature (C) for fixed UA. Returns the design dict at that outlet, or None."""
    S.Pc = Pc
    tci, tco = pr_states(Pc, S.st)
    if tco + K >= max(Tin.values()) + K - 1e-6:
        return None
    lo, hi = tci + 1e-3, min(Tin.values()) - 1e-3
    best = None
    for _ in range(50):
        m = (lo + hi) / 2
        d = S.design(Tout=m, Tc_in=tci, Tc_out=tco, scale=scale, Tin=Tin, N=N)
        if (not d['feasible']) or d['UA'] > UA:
            lo = m
        else:
            hi = m; best = d
    return best


def operate(SA, SB, P_MP, P_LP, UA_A, UA_B, scale=1.0, T_in=12.0, T_in_pr=None):
    """Both stages. Returns (dA, dB) or (None, None) when stage B cannot run."""
    TinA = {s: T_in for s in ('NG', 'PR', 'LR', 'SR')}
    if T_in_pr is not None:
        TinA['PR'] = T_in_pr
    dA = operate_stage(SA, P_MP, UA_A, TinA, scale)
    if dA is None:
        return None, None
    T1 = dA['Tout'] - K
    TinB = {'NG': T1 + COLUMN_DT, 'PR': T1, 'LR': T1, 'SR': T1}
    dB = operate_stage(SB, P_LP, UA_B, TinB, scale)
    return dA, dB


# --- precooling compressor (adiabatic, 75 %, Jensen 2003 sec. 4.1-4.2) ----------------
P_DIS = 25e5                                       # discharge: 24 bar after the condenser + 2 x 0.5 bar SW coolers [assumption]
ETA = 0.75                                         # Jensen 2003, p.18: "Det brukes en virkningsgrad paa 75 %" (adiabatic)
ETA_JS = 0.90                                      # J&S 2006 and optim/mfc: costs taken from that model scale by ETA_JS / ETA


def s_mol(z, T, P):
    """Molar entropy (J/mol K) relative to a fixed reference (same composition throughout)."""
    st = pr.state(z, T, P, 'V')
    am, dam, bm, _ = pr.mix(z, T)
    B = bm * P / (eos.R * T)
    L = np.log((st['Z'] + pr.d1 * B) / (st['Z'] + pr.d2 * B)) / (pr.d1 - pr.d2)
    sdep = eos.R * np.log(st['Z'] - B) + dam / bm * L
    c = z @ eos.CP0
    sig = eos.R * (c[0] * np.log(T) + c[1] * T + c[2] * T**2 / 2 + c[3] * T**3 / 3 + c[4] * T**4 / 4) - eos.R * np.log(P / 1e5)
    return sig + sdep


def compress(z, T1, P1, P2, eta=ETA):
    """Isentropic-efficiency compression of vapour. Returns (w J/mol, T2 K)."""
    h1, s1 = pr.h(z, T1, P1, 'V'), s_mol(z, T1, P1)
    lo, hi = T1, T1 + 250
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if s_mol(z, m, P2) < s1 else (lo, m)
    w = (pr.h(z, (lo + hi) / 2, P2, 'V') - h1) / eta
    h2 = h1 + w
    lo, hi = T1, T1 + 300
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if pr.h(z, m, P2, 'V') < h2 else (lo, m)
    return w, (lo + hi) / 2


def pr_power(dA, dB, P_MP, P_LP, eta=None):
    """Precooling compressor power (W): LP vapour 3.3 -> P_MP, mixes with MP vapour, then -> P_DIS."""
    eta = ETA if eta is None else eta
    z = Z['PR']; M = z @ MW / 1000
    nA, nB = dA['mc'] / M, dB['mc'] / M                       # mol/s
    w1, T1o = compress(z, dB['tco'], P_LP, P_MP, eta)
    hmix = (nA * pr.h(z, dA['tco'], P_MP, 'V') + nB * pr.h(z, T1o, P_MP, 'V')) / (nA + nB)
    lo, hi = 200.0, 400.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if pr.h(z, m, P_MP, 'V') < hmix else (lo, m)
    w2, T2o = compress(z, (lo + hi) / 2, P_MP, P_DIS, eta)
    return nB * w1 + (nA + nB) * w2, dict(W_LP=nB * w1, W_HP=(nA + nB) * w2, T_mix=(lo + hi) / 2 - K, T_dis=T2o - K)


if __name__ == '__main__':
    for s, z in Z.items():
        print(f"{s}: mol% N2/C1/C2/C3 = {np.round(100*z, 2)}, M = {z @ MW:.2f} g/mol, P_in = {P_HOT[s]/1e5} bar")
    S = {st: Stage(st) for st in 'AB'}
    for st in 'AB':
        s = S[st]; d = s.stream_duties(); D = s.design()
        print(f"\nNG1{st} (PR cold {P_COLD[st]/1e5} bar, {T_COLD[st][0]} -> {T_COLD[st][1]} C):")
        for k, (q, bi, bo) in d.items():
            print(f"  {k}: {T_IN[st][k]:4d} -> {T_OUT[st]:4d} C, vapour {bi:.3f} -> {bo:.3f}, Q = {q/1e6:6.2f} MW")
        tab = KGH[st]['PRc'] / 3600
        print(f"  total Q = {D['Q']/1e6:.2f} MW; PR evaporating needed {D['mc']:.1f} kg/s = {D['mc']*3.6:.0f} t/h "
              f"(Table E.5: {tab*3.6:.0f} t/h, ratio {D['mc']/tab:.2f})")
        if D['feasible']:
            print(f"  UA = {D['UA']/1e6:.3f} MW/K, pinch {D['pinch']:.2f} K at {100*D['pinch_at']:.0f} % of duty; "
                  f"ends warm {D['dT'][0]:.2f} / cold {D['dT'][-1]:.2f} K")
        else:
            print(f"  infeasible: min gap {D['dT'].min():.2f} K at {np.argmin(D['dT'])/len(D['dT'])*100:.0f} %")
    tot = (S['A'].design()['mc'] + S['B'].design()['mc']) * 3.6
    print(f"\nPR evaporating, both stages: {tot:.0f} t/h needed vs {(969466+505572)/1000:.0f} t/h evaporating "
          f"and {1606918/1000:.0f} t/h circulating in Table E.5")
