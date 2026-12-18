#!/usr/bin/env python3
"""Seawater cooler positions of System 25 (equipment 20-24): the twelve steps on each unit's own DOF.

    cd <repo> && OMP_NUM_THREADS=1 python3 -I equipment/tools/ws2c/cooler.py [unit ...]
    (needs equipment/tools/ws2c/runs/price_nominal.json and price_cases.json from v10price.py)

Unit model (step 3): counter-current exchanger in N equal-duty segments. Refrigerant enthalpy h(T, P) from the
v10 site flash (Peng-Robinson, phases and condensation included), pressure linear in temperature between the inlet
and outlet of the stream map; seawater cp constant; UA calibrated at v10 mode I with the design seawater rise.
DOF: seawater flow m (valve), which moves the refrigerant outlet temperature T_out.
Unit cost (step 7): J_u = c_pump m + price_i(T_out), price_i from v10 with a per-cooler outlet (v10price.py).
pr-c1 has no plant interface of its own (its outlet is pr-c2's inlet): its cost is the pump work of both PR coolers
with pr-c2's outlet held where the plant puts it.
"""
import os, sys, json, pathlib, math
for _k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_k] = '1'
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'model' / 'v10'))
sys.path.insert(0, str(ROOT / 'equipment' / 'tools'))
import numpy as np
from scipy.optimize import brentq
import casadi as ca
from basis import site, choose
import plant
import tuning

choose('PR')
K0 = 273.15
HERE = pathlib.Path(__file__).resolve().parent
RUNS = HERE / 'runs'
MAP = json.loads((ROOT / 'equipment' / '00-plant-map' / 'stream_map.json').read_text())
S = {s['id']: s for s in MAP['streams']}

# ------------------------------------------------------------------------------------------- basis
CP_SW = 3995.0          # J/(kg K) seawater, CoolProp MITSW (Sharqawy et al. 2010), as equipment 01
T_SI0 = 6.0             # C nominal seawater; range 3 / 6 / 9 C (thinkstep 2017 p. 51; Jensen 2003 Table E.5 6 C)
DT_SW = 8.0             # K design seawater rise (OED Barentshavet SO p. 31: discharge about 8 C above intake)
T_SO_MAX = 15.0         # C seawater outlet limit, SFT (2004) permit condition 3.4, as equipment 01
G, HEAD, ETA_P = 9.81, 55.0, 0.75     # pump head (Coyle & Patel 2005: 50-60 m, page to confirm) and efficiency [ASUMSI] (cited flow/power give 0.49), equipment 01
CE = plant.costs(1.0, 0.0, [0, 1, 0, 0])['I']     # USD/h per MW shaft (fuel + CO2, motor 0.97, GT 0.42)
C_PUMP = G * HEAD / ETA_P / 1e6 * CE              # USD/h per kg/s of seawater
V_LO, V_D, V_HI = 1.5, 2.5, 4.9                   # m/s tube velocity: IOGP S-614 range, design 2.5 [ASUMSI]
N_SEG = 40
NOISE_T, NOISE_F = 1.0, 0.01                      # SOC measurement noise (CONTEXT section 5)

UNITS = {
    'pr-c1': dict(folder='20-pr-c1', ins='S11', outs='S12', cyc='pr', name='PR desuperheater (pr-c1)',
                  Tkey='PR2T2', Pkey='prPh', Fkey='Fpr', dPin=0.0, dPout=0.25, price=None),
    'pr-c2': dict(folder='21-pr-c2', ins='S12', outs='S13', cyc='pr', name='PR condenser (pr-c2)',
                  Tkey=None, Pkey='prPh', Fkey='Fpr', dPin=0.25, dPout=0.5, price='pr-c2'),
    'lr-c': dict(folder='22-lr-c', ins='S39', outs='S40', cyc='lr', name='LR seawater cooler (lr-c)',
                 Tkey='LRT2', Pkey='lrPh', Fkey='Flr', dPin=0.0, dPout=0.5, price='lr-c'),
    'sr-ic': dict(folder='23-sr-ic', ins='S49', outs='S50', cyc='sr', name='SR intercooler (sr-ic)',
                  Tkey='SR1T2', Pkey='srPm', Fkey='Fsr', dPin=0.0, dPout=0.5, price='sr-ic'),
    'sr-ac': dict(folder='24-sr-ac', ins='S51', outs='S52', cyc='sr', name='SR aftercooler (sr-ac)',
                  Tkey='SR2T2', Pkey='srPh', Fkey='Fsr', dPin=0.0, dPout=0.5, price='sr-ac'),
}
# disturbance cases: seawater inlet C, plant case of v10price (inlet states, price slope), UA factor
CASES = {'nominal': (6.0, 'nominal', 1.0), 'sw3': (3.0, 'sw3', 1.0), 'sw9': (9.0, 'sw9', 1.0),
         'feed-10': (6.0, 'feed-10', 1.0), 'feed+10': (6.0, 'feed+10', 1.0), 'foul': (6.0, 'nominal', 0.9)}


def load_prices():
    nom = json.loads((RUNS / 'price_nominal.json').read_text())
    cas = json.loads((RUNS / 'price_cases.json').read_text())
    pr = {}
    for u in ('pr-c2', 'lr-c', 'sr-ac', 'sr-ic'):
        d = [0.0] + [float(k) for k in nom['fd'][u]]
        J = [nom['base']['J']] + [nom['fd'][u][k]['J'] for k in nom['fd'][u]]
        ok = [True] + [nom['fd'][u][k]['valid'] for k in nom['fd'][u]]
        d, J = np.array(d)[ok], np.array(J)[ok]
        c = np.polyfit(d, J - nom['base']['J'], 2)
        rms = float(np.sqrt(np.mean((np.polyval(c, d) - (J - nom['base']['J'])) ** 2)))
        pr[u] = dict(slope_fd=float(c[1]), curv=float(2 * c[0]), slope_mult=nom['base']['price'][u], rms=rms,
                     points={f'{a:+.0f}': float(b - nom['base']['J']) for a, b in zip(d, J)},
                     case_slope={k: v['price'][u] for k, v in cas.items() if v.get('ok', True) and 'price' in v})
        pr[u]['case_slope']['nominal'] = nom['base']['price'][u]
    states = {k: v['state'] for k, v in cas.items() if 'state' in v}
    states['nominal'] = nom['state']
    J = {k: v['J'] for k, v in cas.items() if 'J' in v}; J['nominal'] = nom['base']['J']
    return pr, states, J, nom, cas


# ------------------------------------------------------------------------------------------- refrigerant side
class Side:
    """Refrigerant of one cooler in one case: enthalpy table h(T) (J/mol) along the cooler's pressure path."""
    def __init__(self, z, Tin, Pin, Pout, Tref, F, MW, Tlo=-5.0, Thi=None):
        self.z, self.Tin, self.Pin, self.Pout, self.Tref, self.F, self.MW = z, Tin, Pin, Pout, Tref, F, MW
        Thi = Thi or Tin + 8
        T = np.arange(Tlo, Thi + 1e-9, 0.1)
        extra = []                      # phase boundaries on the grid (no interpolation across a kink)
        for fn in (site.dew, site.bub):
            for P_ in (Pin, Pout):
                try:
                    t = fn([(z, P_ * 1e5)])[0] - K0
                    if Tlo < t < Thi: extra.append(t)
                except Exception:
                    pass
        T = np.unique(np.r_[T, extra, [x + d for x in extra for d in (-0.01, 0.01)]])
        self.T = T[np.r_[True, np.diff(T) > 1e-6]]
        P = self.P_of(self.T)
        r = site.flash([(z, t + K0, p * 1e5) for t, p in zip(self.T, P)])
        self.h = np.array([q['H'] for q in r])
        self.beta = np.array([q['beta'] if q['phase'] == '2P' else (1.0 if q['phase'] == 'V' else 0.0) for q in r])
        assert np.all(np.diff(self.h) > 0), 'enthalpy not monotone'
        self.hin = self.h_of(Tin)

    def P_of(self, T):
        f = np.clip((np.asarray(T) - self.Tref) / max(self.Tin - self.Tref, 1e-6), 0, 1)
        return self.Pout + (self.Pin - self.Pout) * f

    def h_of(self, T): return float(np.interp(T, self.T, self.h))
    def T_of(self, h): return np.interp(h, self.h, self.T)
    def vf(self, T): return float(np.interp(T, self.T, self.beta))


def ua_req(side, hin, hout, Tsi, m, shift=0.0, N=N_SEG):
    """UA (W/K) needed to take the refrigerant from hin to hout with seawater m kg/s entering at Tsi
    (counter-current); inf if any segment end has no positive driving force."""
    Q = side.F * (hin - hout)
    hj = hin - np.arange(N + 1) / N * (hin - hout)
    Tr = side.T_of(hj) + shift
    Tw = Tsi + (N - np.arange(N + 1)) / N * Q / (m * CP_SW)
    d = Tr - Tw
    if np.any(d <= 1e-6): return np.inf
    a, b = d[:-1], d[1:]
    lm = np.where(np.abs(a - b) < 1e-9, a, (a - b) / np.log(np.maximum(a, 1e-12) / np.maximum(b, 1e-12)))
    return float(np.sum(Q / N / lm))


def flow_for(side, hin, hout, Tsi, UA, shift=0.0):
    """Seawater flow that gives the outlet enthalpy hout at UA (inf if not reachable)."""
    Q = side.F * (hin - hout)
    if Q <= 0: return 0.0
    hj = hin - np.arange(N_SEG + 1) / N_SEG * (hin - hout)
    Tr = side.T_of(hj) + shift
    k = (N_SEG - np.arange(N_SEG + 1)) / N_SEG * Q / CP_SW
    dr = Tr - Tsi
    if np.any(dr[:-1] <= 0) or dr[-1] <= 0: return np.inf
    mlo = float(np.max(k / dr)) * (1 + 1e-9) + 1e-9
    if ua_req(side, hin, hout, Tsi, 1e9, shift) > UA: return np.inf
    f = lambda lm: ua_req(side, hin, hout, Tsi, math.exp(lm), shift) - UA
    lo, hi = math.log(mlo * 1.0000001), math.log(1e9)
    if f(lo) < 0: return math.exp(lo)
    return math.exp(brentq(f, lo, hi, xtol=1e-10))


def outlet_for(side, hin, Tsi, UA, m, shift=0.0):
    """Outlet temperature (unshifted frame + shift) for seawater flow m (direct rating problem)."""
    Tlo = max(Tsi - shift + 1e-4, side.T[0])
    hlo = side.h_of(Tlo)
    f = lambda h: ua_req(side, hin, h, Tsi, m, shift) - UA
    if f(hlo + 1e-6) < 0: return Tlo + shift, hlo
    h = brentq(f, hlo + 1e-6, hin - 1e-6, xtol=1e-8)
    return float(side.T_of(h)) + shift, h


# ------------------------------------------------------------------------------------------- unit + case setup
PRICES, STATES, JCASE, NOM, CAS = load_prices()


def mk_side(u, c):
    """Refrigerant side of unit u in disturbance case c (inlet from the v10 plant at that case)."""
    d = UNITS[u]; st = STATES[CASES[c][1]]
    s_in = S[d['ins']]
    z, MW = s_in['z'], s_in['MW']
    F = st[d['Fkey']]; P = st[d['Pkey']]; Tref = st['Tsw'] - K0
    Pin, Pout = P - d['dPin'], P - d['dPout']
    if u == 'pr-c1':
        Tdew = site.dew([(z, Pout * 1e5)])[0] - K0
        return Side(z, st['PR2T2'] - K0, Pin, Pout, Tdew, F, MW, Tlo=-2.0)
    if u == 'pr-c2':
        Tdew = site.dew([(z, Pin * 1e5)])[0] - K0
        sd = Side(z, Tdew, Pin, Pout, Tref, F, MW, Tlo=-12.0, Thi=Tdew + 12)
        sd.Tdew = Tdew
        return sd
    return Side(z, st[d['Tkey']] - K0, Pin, Pout, Tref, F, MW, Tlo=-2.0)


def price(u, c, Tout):
    """Plant price of the outlet temperature (USD/h), zero at the plant point of case c."""
    if UNITS[u]['price'] is None: return 0.0
    p = PRICES[UNITS[u]['price']]
    lam = p['case_slope'].get(CASES[c][1], p['slope_mult'])
    Tref = STATES[CASES[c][1]]['Tsw'] - K0
    return lam * (Tout - Tref) + 0.5 * p['curv'] * (Tout - Tref) ** 2


class Unit:
    """Design (mode I) and operation of one cooler position; pr-c1 carries pr-c2 behind it."""
    def __init__(self, u):
        self.u = u
        self.side0 = mk_side(u, 'nominal')
        s = self.side0
        # nominal inlet and outlet enthalpies from the stream map (inlet = the neighbour's outlet)
        self.hin0 = S[UNITS[u]['ins']]['H'] * 1e3
        self.hout0 = S[UNITS[u]['outs']]['H'] * 1e3
        self.table_err = dict(hin=s.hin - self.hin0, hout=s.h_of(S[UNITS[u]['outs']]['T']) - self.hout0)
        self.Q0 = s.F * (self.hin0 - self.hout0)
        self.m_d = self.Q0 / (CP_SW * DT_SW)
        self.UA = ua_req(s, self.hin0, self.hout0, T_SI0, self.m_d)
        self.m_lo, self.m_hi = self.m_d * V_LO / V_D, self.m_d * V_HI / V_D
        if u == 'pr-c1':
            self.c2 = Unit('pr-c2')
        self.sides = {'nominal': s}

    def side(self, c):
        if c not in self.sides: self.sides[c] = mk_side(self.u, c)
        return self.sides[c]

    # ---- rating: seawater flow -> outlet
    def rate(self, c, m, hin=None):
        """Outlet of this unit for seawater flow m in case c (pr-c2: inlet enthalpy hin, default its own)."""
        Tsi, _, fu = CASES[c]; sd = self.side(c); UA = self.UA * fu
        if self.u == 'pr-c2':
            hin = sd.hin if hin is None else hin
            hout = sd.h_of(sd.Tref)
            f = lambda sh: ua_req(sd, hin, hout, Tsi, m, sh) - UA
            lo = Tsi - float(sd.T_of(hout)) + 1e-4
            lo = max(lo, max(Tsi - float(sd.T_of(h)) + 1e-4 for h in np.linspace(hout, hin, 41)))
            sh = brentq(f, lo + 1e-6, 40.0, xtol=1e-9)
            Q = sd.F * (hin - hout)
            return dict(Tout=sd.Tref + sh, hout=hout, Q=Q, Tso=Tsi + Q / (m * CP_SW), m=m, shift=sh)
        T, h = outlet_for(sd, sd.hin, Tsi, UA, m)
        Q = sd.F * (sd.hin - h)
        return dict(Tout=T, hout=h, Q=Q, Tso=Tsi + Q / (m * CP_SW), m=m, vf=sd.vf(T))

    # ---- unit cost on the unit's own DOF
    def cost(self, c, m, hin=None):
        r = self.rate(c, m, hin)
        if self.u == 'pr-c1':
            # pr-c2 behind it re-optimised on its own flow (the two coolers are not separable)
            c2 = self.c2
            o2 = c2.best_m2(c, r['hout'])
            r.update(m2=o2['m'], Tso2=o2['Tso'], Q2=o2['Q'], Tout2=o2['Tout'], J2=o2['J'],
                     J=C_PUMP * m + o2['J'])
            r['feasible'] = bool(np.isfinite(o2['J']) and self.m_lo <= m <= self.m_hi and r['Tso'] <= T_SO_MAX + 1e-9)
        else:
            r['J'] = C_PUMP * m + price(self.u, c, r['Tout'])
            r['feasible'] = bool(self.m_lo <= m <= self.m_hi and r['Tso'] <= T_SO_MAX + 1e-9)
        r['pump_USDh'] = C_PUMP * m
        return r

    def best_m2(self, c, hin):
        """pr-c2 at its own optimum for inlet enthalpy hin (bounded scalar search on the feasible flows)."""
        from scipy.optimize import minimize_scalar
        g = lambda m: self.rate(c, m, hin)['Tso'] - T_SO_MAX
        lo = self.m_lo
        if g(self.m_hi) > 0: return dict(m=np.nan, Tso=np.inf, Q=np.nan, Tout=np.nan, J=np.inf)
        if g(lo) > 0: lo = brentq(g, lo, self.m_hi, xtol=1e-6)
        J = lambda m: self.cost(c, m, hin)['J']
        o = minimize_scalar(J, bounds=(lo, self.m_hi), method='bounded', options={'xatol': 0.05})
        mm = float(o.x) if J(o.x) <= J(lo) else lo
        r = self.cost(c, mm, hin)
        return dict(m=mm, Tso=r['Tso'], Q=r['Q'], Tout=r['Tout'], J=r['J'])


# ------------------------------------------------------------------------------------------- IPOPT (step 10)
def chen(a, b):
    return (a * b * (a + b) / 2) ** (1.0 / 3.0)


def ua_chen(side, hin, hout, Tsi, m, shift=0.0, N=N_SEG):
    Q = side.F * (hin - hout)
    hj = hin - np.arange(N + 1) / N * (hin - hout)
    d = side.T_of(hj) + shift - (Tsi + (N - np.arange(N + 1)) / N * Q / (m * CP_SW))
    return float(np.sum(Q / N / chen(d[:-1], d[1:])))


def ex_block(opti, side, hin, hout, Tsi, m, UA, shift, N=N_SEG, x0=None):
    """Equation-oriented counter-current exchanger: node temperatures T_j with h(T_j - shift) on the
    equal-duty enthalpy ladder, seawater by energy balance, sum of dQ/LMTD (Chen) = UA."""
    hf = ca.interpolant('h' + str(id(side) % 997), 'bspline', [side.T.tolist()], side.h.tolist())
    T = opti.variable(N + 1)
    Q = side.F * (hin - hout)
    for j in range(N + 1):
        opti.subject_to((hf(T[j] - shift) - (hin - j / N * (hin - hout))) / 1e3 == 0)
    Tw = [Tsi + (N - j) / N * Q / (m * CP_SW) for j in range(N + 1)]
    d = [T[j] - Tw[j] for j in range(N + 1)]
    for j in range(N + 1): opti.subject_to(d[j] >= 1e-3)
    UAx = sum((Q / N) / chen(d[j], d[j + 1]) for j in range(N))
    opti.subject_to(UAx / UA == 1)
    if x0 is not None: opti.set_initial(T, x0)
    return dict(T=T, Q=Q, Tso=Tw[0], hf=hf)


def ipopt_unit(U, c, m0, hin2=None):
    """Unit optimum on the unit's own DOF with IPOPT from start m0. Returns m*, T_out*, J*, status."""
    Tsi, _, fu = CASES[c]
    opti = ca.Opti()
    opti.solver('ipopt', {'print_time': False, 'ipopt.print_level': 0, 'ipopt.sb': 'yes', 'ipopt.tol': 1e-10,
                          'ipopt.max_iter': 500})
    sd = U.side(c)
    if U.u == 'pr-c1':
        c2 = U.c2; sd2 = c2.side(c)
        m1 = opti.variable(); m2 = opti.variable(); h12 = opti.variable()
        r0 = U.cost(c, m0)
        opti.set_initial(m1 / U.m_d, 0) if False else None
        opti.set_initial(m1, m0); opti.set_initial(m2, r0['m2'] if np.isfinite(r0['m2']) else c2.m_d)
        opti.set_initial(h12, r0['hout'])
        hout2 = sd2.h_of(sd2.Tref)
        UA1c = U.UAc * fu; UA2c = c2.UAc * fu
        b1 = ex_block(opti, sd, sd.hin, h12, Tsi, m1, UA1c, 0.0,
                      x0=sd.T_of(sd.hin - np.arange(N_SEG + 1) / N_SEG * (sd.hin - r0['hout'])))
        T2 = opti.variable(); opti.set_initial(T2, r0['Tout2'])
        b2 = ex_block(opti, sd2, h12, hout2, Tsi, m2, UA2c, T2 - sd2.Tref,
                      x0=sd2.T_of(r0['hout'] - np.arange(N_SEG + 1) / N_SEG * (r0['hout'] - hout2)) + r0['Tout2'] - sd2.Tref)
        opti.subject_to(T2 >= Tsi + 0.01)
        opti.subject_to(opti.bounded(U.m_lo, m1, U.m_hi)); opti.subject_to(opti.bounded(c2.m_lo, m2, c2.m_hi))
        opti.subject_to(b1['Tso'] <= T_SO_MAX); opti.subject_to(b2['Tso'] <= T_SO_MAX)
        opti.subject_to(h12 <= sd.hin); opti.subject_to(h12 >= hout2)
        p2 = PRICES['pr-c2']; lam2 = p2['case_slope'].get(CASES[c][1], p2['slope_mult'])
        opti.minimize((C_PUMP * (m1 + m2) + lam2 * (T2 - sd2.Tref) + 0.5 * p2['curv'] * (T2 - sd2.Tref) ** 2) / 100)
        try:
            sol = opti.solve(); st = sol.stats()['return_status']
        except RuntimeError:
            sol = opti.debug; st = opti.stats()['return_status']
        v = lambda e: float(sol.value(e))
        return dict(m=v(m1), m2=v(m2), Tout=float(sd.T_of(v(h12))), Tso=v(b1['Tso']), Tso2=v(b2['Tso']), Tout2=v(T2),
                    J=C_PUMP * (v(m1) + v(m2)) + price('pr-c2', c, v(T2)), status=st, start=m0)
    m = opti.variable(); Tout = opti.variable()
    r0 = U.rate(c, m0, hin2)
    opti.set_initial(m, m0); opti.set_initial(Tout, r0['Tout'])
    Tref = sd.Tref
    if U.u == 'pr-c2':
        hin = sd.hin if hin2 is None else hin2
        hout = sd.h_of(Tref); shift = Tout - Tref
        x0 = sd.T_of(hin - np.arange(N_SEG + 1) / N_SEG * (hin - hout)) + r0['Tout'] - Tref
    else:
        hin = sd.hin
        hf = ca.interpolant('hu', 'bspline', [sd.T.tolist()], sd.h.tolist())
        hout = hf(Tout); shift = 0.0
        x0 = sd.T_of(hin - np.arange(N_SEG + 1) / N_SEG * (hin - r0['hout']))
    b = ex_block(opti, sd, hin, hout, Tsi, m, U.UAc * fu, shift, x0=x0)
    opti.subject_to(opti.bounded(U.m_lo, m, U.m_hi)); opti.subject_to(b['Tso'] <= T_SO_MAX)
    opti.subject_to(Tout >= Tsi + 0.01)
    p = PRICES[UNITS[U.u]['price']]
    lam = p['case_slope'].get(CASES[c][1], p['slope_mult'])
    opti.minimize((C_PUMP * m + lam * (Tout - Tref) + 0.5 * p['curv'] * (Tout - Tref) ** 2) / 100)
    try:
        sol = opti.solve(); st = sol.stats()['return_status']
    except RuntimeError:
        sol = opti.debug; st = opti.stats()['return_status']
    v = lambda e: float(sol.value(e))
    lam_g = None
    return dict(m=v(m), Tout=v(Tout), Tso=v(b['Tso']), J=C_PUMP * v(m) + price(U.u, c, v(Tout)), status=st, start=m0)


def _uac(self):
    """UA for the Chen-LMTD equation model, calibrated at the same design point (removes the Chen bias)."""
    s = self.side0
    return ua_chen(s, s.hin if self.u != 'pr-c2' else s.hin, s.h_of(s.Tref) if self.u == 'pr-c2' else self.hout0
                   if self.u != 'pr-c1' else s.h_of(S['S12']['T']), T_SI0, self.m_d)


Unit.UAc = property(lambda self: self.__dict__.setdefault('_UAc', _uac(self)))
