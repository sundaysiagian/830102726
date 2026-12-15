"""v0.9 fixed-area model with GERG-2008 exchanger properties (CoolProp 8.1, GERG2008 backend).

Purpose: the EOS scenario required by audit finding F1. Every exchanger duty, cold-return map, dew point and
UA uses GERG-2008; compressor work keeps the PR vapour model of v0.8 (GERG differs by +0.65 % on the v0.8
sections). GERG enthalpies are shifted onto the PR reference by matching both at 300 K and 1 bar, per
composition, so that compressor suction states remain consistent. No parameter is fitted.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from core9 import *
from scipy.optimize import brentq
from scipy.interpolate import RectBivariateSpline, CubicSpline, PchipInterpolator
import CoolProp.CoolProp as CP

NAMES = ['Methane', 'Ethane', 'Propane', 'Nitrogen']
_AS, _OFF = {}, {}


def _state(x):
    key = tuple(np.round(np.asarray(x, float), 12))
    if key not in _AS:
        nz = [i for i in range(4) if x[i] > 0]
        a = CP.AbstractState('GERG2008', '&'.join(NAMES[i] for i in nz))
        a.set_mole_fractions([float(x[i]) for i in nz])
        a.update(CP.PT_INPUTS, 1e5, 300.)
        _AS[key] = a
        _OFF[key] = H(np.asarray(x, float), 1., 300.) - a.hmass() / 1000
    return _AS[key], _OFF[key]


def Hg(x, p, t):
    """kJ/kg on the PR reference; p bar, t K."""
    a, off = _state(x)
    a.update(CP.PT_INPUTS, float(p) * 1e5, float(t))
    return a.hmass() / 1000 + off


def dewg(p, x):
    a, _ = _state(x)
    a.update(CP.PQ_INPUTS, float(p) * 1e5, 1)
    return a.T()


def Thg(x, p, h, lo=90., hi=420.):
    return brentq(lambda t: Hg(x, p, t) - h, lo, hi, xtol=1e-9)


class MapG:
    """GERG version of the v0.8 cold-return map T(p, h) on the same pressure grid."""
    def __init__(self, i, nT=330, nH=900):
        self.x = x = fluids[i]
        ps = np.linspace(*bounds[i], 31)
        t0, te = [(235, 301), (201, 280), (165, 232), (100, 203)][i]
        T = np.linspace(t0, te, nT)
        h = np.array([[Hg(x, p, t) for t in T] for p in ps])
        assert np.min(np.diff(h, axis=1)) > 0
        grid = np.linspace(max(h[:, 0]), min(h[:, -1]), nH)
        temp = np.vstack([PchipInterpolator(a, T)(grid) for a in h])
        self.fun = RectBivariateSpline(ps, grid, temp)
        self.sat = CubicSpline(ps, [dewg(p, x) for p in ps])

    def evaluate(self, p, h, exact):
        return self.fun.ev(p, h), self.fun.ev(p, h, dy=1), self.fun.ev(p, h, dx=1)


_TAB = None


def tablesG():
    global _TAB
    if _TAB is None:
        _TAB = [MapG(i) for i in range(4)]
    return _TAB


def segmentG(block, n=96, part=None, m=None):
    """GERG version of cores.segment: refrigerant flow that closes the bundle, profile, UA."""
    hot, x, ph, p, ti, to, ret, w = block
    if part is not None:
        hot = hot[:1] if part == 'NG' else hot[1:]
    ext = sum(f * (Hg(y, h, t) - Hg(y, h, u)) for label, y, h, t, u, f in hot)
    hin = Hg(x, ph, ti)
    if m is None:
        m = ext / (Hg(x, p, ret) - hin + w)
    h0 = Hg(x, ph, to) - w
    lst = hot + [('Self', x, ph, ti, to, m)]
    fv = np.linspace(0, 1, n + 1)
    ts = []; q = np.zeros(n + 1)
    for name, y, pp, a, b, mh in lst:
        T = b + (a - b) * fv
        ts.append(T)
        hv = np.array([Hg(y, pp, t) for t in T])
        q += mh * (hv - hv[0]) / 1000
    hc = h0 + 1000 * q / m
    cold = np.array([Thg(x, p, u) for u in hc])
    dt = np.min(np.array(ts), axis=0) - cold
    UA = None
    if min(dt) > 1e-6:
        UA = 0.
        for dq, a, b0 in zip(np.diff(q), dt[:-1], dt[1:]):
            UA += dq * (log(b0 / a) / (b0 - a) if abs(b0 - a) > 1e-9 else 1 / a)
    return dict(UA_MW_K=UA, min_K=dt.min(), m_kg_s=m, Q_MW=q[-1], ret_C=ret - C,
                pinch_fraction_from_cold=q[dt.argmin()] / q[-1])


def design9G(des=DES9, ret=RET9, kw=None, N=96, ends=ENDS8):
    kw = proj({} if kw is None else kw)
    r = calc(list(des), returns=ret, ends=ends, swout=12., N=0, **kw)
    # Circulations follow from GERG duties: iterate S -> L -> B -> A until the hot-stream flows inside
    # the warmer bundles match the GERG refrigerant flows (v0.8 blocks() takes them from r['flows']).
    for it in range(4):
        bl = blocks(r)
        ua, flows, rows = {}, {}, {}
        for k in tags:
            row = segmentG(bl[k[0]], N, part=k[1:] or None)
            ua[k] = row['UA_MW_K']; flows[k] = row['m_kg_s']; rows[k] = row
        new = np.array([flows['ANG'] + flows['AMR'], flows['BNG'] + flows['BMR'], flows['L'], flows['S']])
        change = np.max(np.abs(new - np.array(r['flows'])))
        r['flows'] = new
        if change < 1e-6:
            break
    init = np.array([flows[k] for k in tags] + [des[1], des[2], des[4], des[6], des[7]])
    return ua, init, r, rows


class Fixed9G(Fixed9):
    """Fixed9 with GERG hot paths, cold maps and dry floors. Compressors: PR vapour (economics9)."""
    def __init__(self, name='nominal', kw=None, init=None, eta=.82, motor=.97, ua=None, N=96,
                 des=None, ends=ENDS8, approach=6., sh=SH9, rating=(65., 32., 65.), pmid=(12., 26.)):
        self.name = name
        self.kw = kw = proj({} if kw is None else kw)
        self.des = list(DES9 if des is None else des)
        self.ends = tuple(ends); self.approach = approach
        self.sh = np.array(sh, float); self.rating = np.array(rating, float)
        self.f2 = scrub(kw['F'], kw['X'])[0]
        self.ref = np.array(init, float).copy()
        self.areas = ua
        self.tables = tablesG()
        self.sub = []; self.N = N; self.exact = False; self.eta = eta; self.motor = motor
        self.kwp = dict(kw, water=kw['water'] + approach - 6.)
        self.tc = kw['water'] + approach + C
        r = calc(self.des, ends=self.ends, swout=12., N=0, **self.kwp)
        bl = blocks(r)
        mref = self.ref[:6]
        for i, tag in enumerate(tags):
            hot, x, ph, p, ti, to, tr, wx = bl[tag[0]]
            if tag.endswith('NG'):
                hot = hot[:1]
            elif tag.endswith('MR'):
                hot = hot[1:]
            grid = np.linspace(0, 1, N + 1)
            hmin = to + (ti - to) * grid

            def diff(xx, pp, tt):
                a = np.array([Hg(xx, pp, t) for t in tt]); return a - a[0]
            dh = diff(x, ph, hmin)
            offset = Hg(x, ph, to) - wx
            left = np.zeros(N + 1); q = np.zeros((N + 1, 6))
            for nm, y, pressure, high, low, mh in hot:
                t = low + (high - low) * grid
                hmin = np.minimum(hmin, t)
                v = diff(y, pressure, t)
                if nm == 'NG':
                    left += mh * v
                else:
                    for j in {'PR to B': [2, 3], 'LR': [4], 'SR': [5]}[nm]:
                        q[:, j] += v
            self.sub.append((hmin, left, q, dh, offset))
        self.wx = wx
        self.pars = (np.array([v[1][-1] for v in self.sub]), np.array([v[2][-1] for v in self.sub]),
                     np.array([v[3][-1] + v[4] for v in self.sub]), self.tc, wx, eta, motor, fitted(),
                     self.tables[0].x, self.tables[2].x, self.tables[3].x,
                     float(self.des[0]), float(self.des[3]), float(self.des[5]), self.rating)
        self.min = np.r_[mref[:4] * .6, 100., 85., [v[0] for v in bounds], pmid[0]]
        self.max = np.r_[mref[:4] * 1.55, 200., 175., [v[1] for v in bounds], pmid[1]]
        self.labels = ['motor PR MW', 'motor LR MW', 'motor SR MW', 'intercooler K'] + \
            [k + ' dry kJ/kg' for k in tags] + [k + ' approach K' for k in tags]
        self.minh = []
        for i in range(6):
            tab = self.tables[levels[i]]
            ps = np.linspace(*bounds[levels[i]], 31)
            self.minh.append(CubicSpline(ps, [Hg(tab.x, p, tab.sat(p) + self.sh[i]) for p in ps]))
        self.last = None


def solveG(m, starts):
    """Smooth-map SLSQP only (no PR replay). Returns best accepted attempt."""
    best = None
    for x0 in starts:
        try:
            r = m.solve(np.array(x0))
        except Exception as ex:
            continue
        if r['ok'] and (best is None or r['net_MW'] < best['net_MW']):
            best = r
    return best


def streamsG(m, sol):
    """Bundle return temperatures and states of a GERG solution, for gerg9.check()."""
    u = np.array(sol['u']); f = u[:6]; p = u[6:]
    left, B, hp = m.pars[:3]
    h = hp + (left + B @ f) / f
    out = {}
    for i, k in enumerate(tags):
        j = levels[i]
        t = Thg(fluids[j], p[j], h[i])
        out[k] = dict(m_kg_s=f[i], p_bar=p[j], ret_C=t - C, superheat_K=t - dewg(p[j], fluids[j]))
    return out
