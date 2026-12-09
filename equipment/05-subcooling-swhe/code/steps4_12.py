"""Subcooling SWHE NG3 (equipment 5): steps 4-12.

MVs: SR low pressure P_low (compressor suction) and SR flow m_sr (turbine X1 / valve 25-PV-1282B).
UA fixed at the design value (schx.design_closure). Objective J = W_SR (subcooling compressor, 75 %):
nothing else crosses the boundary that the MVs change; the LNG leaves at its limit as product.
Constraints: C1 T_LNG <= -155 C (Mosbergvik 2007; J&S 2006); C2 superheat >= 10 K (J&S 2006);
C3 P_low >= 2 bar (J&S); C4 minimum approach >= 1 K [ASUMSI]; C5 W_SR <= 65 MW (driver, Brighenti 2007).
Disturbances: throughput (NG flow), NG3 inlet temperature (NG2 outlet: -78.6 design, -71.05 at equipment
4's optimum), intercooler / aftercooler outlet (sea water, 8-16 C).
Run: python3 steps4_12.py [4|9|10|11|12 ...]
"""
import json, os, sys, time
import numpy as np
_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _here)
import schx as S
from schx import K

OUT = os.path.join(_here, '..', 'results')
DT_MIN = 1.0
NOM = dict(scale=1.0, T_in=S.T_IN, T_ic=S.T_IC)
_D = json.load(open(os.path.join(OUT, 'schx_steps1_3.json')))
NOMKEY = [k for k in _D if k.startswith('NOMINAL')][0]
P0, M0 = _D[NOMKEY]['P_low'], _D[NOMKEY]['m_sr']
UA_D = _D[NOMKEY]['UA']


def power(d, T_ic):
    old = S.T_IC
    S.T_IC = T_ic
    try:
        return S.sr_power(d)
    finally:
        S.T_IC = old


def ev(P, m, d=NOM):
    """Operation mode at MVs (P Pa, m kg/s) and disturbance d. None if NG3 cannot run."""
    r = S.operate(P, m, UA_D, T_in=d['T_in'], scale=d['scale'])
    if r is None:
        return None
    W, info = power(r, d['T_ic'])
    return dict(P_low=P / 1e5, F_SR=m * 3.6, T_LNG=r['Tout'], SH=r['SH'], pinch=r['pinch'], tco=r['tco'],
                W=W / 1e6, Q=r['Q'] / 1e6, dTw=r['dTw'], Pm=info['Pm'] / 1e5, T_dis2=info['T_dis2'])


def active_point(d=NOM, T_lng=S.T_LNG, sh=S.SH_MIN, P_lo=1.6e5, P_hi=4.5e5):
    """Both C1 and C2 held: for each P_low the flow with superheat sh at T_out = T_lng, and the UA that
    needs; P_low where that UA equals the design UA. Returns the operating point (design-mode solve)."""
    def at(P):
        lo, hi = 20.0, 600.0
        for _ in range(45):
            mm = 0.5 * (lo + hi)
            r = S.evaluate(P, mm, T_lng, T_in=d['T_in'], scale=d['scale'])
            # None: the cold outlet lies beyond the property grid, i.e. far too much superheat -> more flow
            lo, hi = (mm, hi) if (r is None or r['SH'] > sh) else (lo, mm)
        return S.evaluate(P, 0.5 * (lo + hi), T_lng, T_in=d['T_in'], scale=d['scale'])
    for _ in range(20):
        P = 0.5 * (P_lo + P_hi)
        r = at(P)
        ok = r is not None and r['feasible'] and r['UA'] <= UA_D
        P_lo, P_hi = (P, P_hi) if ok else (P_lo, P)       # higher P_low needs more UA (smaller dT)
    r = at(P_lo)
    if r is None or not r['feasible'] or r['UA'] > UA_D * 1.001:
        return None
    W, info = power(r, d['T_ic'])
    return dict(P_low=P_lo / 1e5, F_SR=r['m_sr'] * 3.6, T_LNG=r['Tout'], SH=r['SH'], pinch=r['pinch'], tco=r['tco'],
                W=W / 1e6, Q=r['Q'] / 1e6, dTw=r['dTw'], UA_used=r['UA'] / 1e6, Pm=info['Pm'] / 1e5, T_dis2=info['T_dis2'])


# ------------------------------------------------------------------------------- steps 4-8
def step4():
    out = {}
    base = ev(P0, M0)
    print(f"nominal MVs P_low {P0/1e5:.3f} bar, SR {M0*3.6:.0f} t/h: T_LNG {base['T_LNG']:.2f} C, SH {base['SH']:.2f} K, "
          f"W {base['W']:.2f} MW, pinch {base['pinch']:.2f} K, Q {base['Q']:.2f} MW")
    out['nominal'] = base
    print('MV 1, P_low (SR flow nominal):')
    out['mv_P'] = []
    for p in (2.6, 2.8, 3.0, 3.2, 3.4):
        r = ev(p * 1e5, M0); out['mv_P'].append(r)
        print(f"  {p:.1f} bar: " + ('infeasible' if r is None else f"T_LNG {r['T_LNG']:.2f} C, SH {r['SH']:.2f} K, W {r['W']:.2f} MW, pinch {r['pinch']:.2f}"))
    print('MV 2, SR flow (P_low nominal):')
    out['mv_m'] = []
    for f in (0.90, 0.95, 1.00, 1.05, 1.10):
        r = ev(P0, M0 * f); out['mv_m'].append(r)
        print(f"  {f:.2f} x: " + ('infeasible' if r is None else f"F {r['F_SR']:.0f} t/h, T_LNG {r['T_LNG']:.2f} C, SH {r['SH']:.2f} K, W {r['W']:.2f} MW, pinch {r['pinch']:.2f}"))
    print('Disturbances at the nominal MVs:')
    out['dist'] = {}
    for lab, kw in (('throughput 90 %', dict(scale=0.9)), ('throughput 110 %', dict(scale=1.1)),
                    ('inlet -75 C', dict(T_in=-75.0)), ('inlet -71.05 C (equipment 4 optimum)', dict(T_in=-71.05)),
                    ('sea water: coolers to 8 C', dict(T_ic=8.0)), ('sea water: coolers to 16 C', dict(T_ic=16.0))):
        d = dict(NOM, **kw); r = ev(P0, M0, d); out['dist'][lab] = r
        print(f"  {lab:38s}: " + ('infeasible' if r is None else f"T_LNG {r['T_LNG']:.2f} C, SH {r['SH']:.2f} K, W {r['W']:.2f} MW"))
    print('Holding C1 and C2 (LNG -155 C, superheat 10 K) under each disturbance:')
    out['held'] = {}
    for lab, kw in (('nominal', {}), ('throughput 90 %', dict(scale=0.9)), ('throughput 110 %', dict(scale=1.1)),
                    ('inlet -75 C', dict(T_in=-75.0)), ('inlet -71.05 C', dict(T_in=-71.05)),
                    ('sea water 8 C', dict(T_ic=8.0)), ('sea water 16 C', dict(T_ic=16.0))):
        r = active_point(dict(NOM, **kw)); out['held'][lab] = r
        print(f"  {lab:18s}: " + ('infeasible' if r is None else
              f"P_low {r['P_low']:.3f} bar, SR {r['F_SR']:.0f} t/h, W {r['W']:.2f} MW, pinch {r['pinch']:.2f} K"))
    json.dump(out, open(os.path.join(OUT, 's4.json'), 'w'), indent=1, default=float)


# ------------------------------------------------------------------------------- step 9
def step9():
    PL = np.round(np.arange(2.4, 3.801, 0.1), 3)
    FL = np.round(np.arange(540, 760.1, 10), 1)                  # t/h
    rows = []
    for p in PL:
        for f in FL:
            r = ev(p * 1e5, f / 3.6)
            rows.append(r if r else dict(P_low=float(p), F_SR=float(f)))
        print(f'  P_low {p:.1f} done', flush=True)
    json.dump(dict(PL=list(PL), FL=list(FL), rows=rows), open(os.path.join(OUT, 's9.json'), 'w'), indent=1, default=float)
    ok = [r for r in rows if 'W' in r and r['T_LNG'] <= S.T_LNG + 1e-6 and r['SH'] >= S.SH_MIN and r['pinch'] >= DT_MIN and r['W'] <= 65]
    b = min(ok, key=lambda r: r['W']) if ok else None
    print(f"step 9: {len(rows)} points, {sum('W' in r for r in rows)} run, {len(ok)} satisfy all limits; grid best " +
          ('none' if b is None else f"P_low {b['P_low']:.2f}, SR {b['F_SR']:.0f} t/h, W {b['W']:.3f} MW, T_LNG {b['T_LNG']:.2f}, SH {b['SH']:.2f}"))


# ------------------------------------------------------------------------------- step 10
def step10():
    import casadi as ca
    g = json.load(open(os.path.join(OUT, 's9.json')))
    PL, FL = np.array(g['PL']), np.array(g['FL'])
    grids = {k: np.full((len(PL), len(FL)), np.nan) for k in ('W', 'T_LNG', 'SH', 'pinch')}
    for r in g['rows']:
        if 'W' not in r:
            continue
        i = int(np.argmin(abs(PL - r['P_low']))); j = int(np.argmin(abs(FL - r['F_SR'])))
        for k in grids:
            grids[k][i, j] = r[k]
    if any(np.isnan(v).any() for v in grids.values()):
        print('step 10: grid has holes; the spline box must lie inside the region where NG3 runs')
    f = {k: ca.interpolant(k, 'bspline', [list(PL), list(FL)], v.ravel(order='F')) for k, v in grids.items()}
    u = ca.MX.sym('u', 2)
    nlp = dict(x=u, f=f['W'](u), g=ca.vertcat(f['T_LNG'](u), f['SH'](u), f['pinch'](u), f['W'](u)))
    sol = ca.nlpsol('s', 'ipopt', nlp, dict(ipopt=dict(print_level=0), print_time=0))
    res = []
    for u0 in ([2.6, 600], [3.4, 700], [3.0, 650], [3.6, 740], [2.5, 560]):
        r = sol(x0=u0, lbx=[PL[0], FL[0]], ubx=[PL[-1], FL[-1]],
                lbg=[-np.inf, S.SH_MIN, DT_MIN, -np.inf], ubg=[S.T_LNG, np.inf, np.inf, 65.0])
        x = np.array(r['x']).ravel(); lam = np.array(r['lam_g']).ravel()
        res.append(dict(u0=u0, P_low=float(x[0]), F_SR=float(x[1]), W_spline=float(r['f']), lam_TLNG=float(lam[0]),
                        lam_SH=float(lam[1]), lam_pinch=float(lam[2]), lam_W=float(lam[3]), status=sol.stats()['return_status']))
        print(f"step 10: start {u0} -> P_low {x[0]:.4f} bar, SR {x[1]:.1f} t/h, W {float(r['f']):.4f} MW; multipliers "
              f"T_LNG {lam[0]:.4f} MW/K, SH {lam[1]:.4f} MW/K, pinch {lam[2]:.4f}, W {lam[3]:.4f} [{sol.stats()['return_status']}]", flush=True)
    rig = ev(res[0]['P_low'] * 1e5, res[0]['F_SR'] / 3.6)
    act = active_point()
    print(f"step 10: rigorous at the IPOPT point: W {rig['W']:.4f} MW, T_LNG {rig['T_LNG']:.3f} C, SH {rig['SH']:.3f} K, pinch {rig['pinch']:.3f} K")
    print(f"         C1 and C2 solved together (design-mode solve): P_low {act['P_low']:.4f} bar, SR {act['F_SR']:.1f} t/h, W {act['W']:.4f} MW")
    json.dump(dict(ipopt=res, rigorous=rig, active=act), open(os.path.join(OUT, 's10.json'), 'w'), indent=1, default=float)


# ------------------------------------------------------------------------------- step 11
def step11():
    out = {'T_lng': [], 'sh_curve': [], 'dtmin': []}
    for t in (-157.0, -156.0, -155.0, -154.0, -153.0):
        r = optimum(T_lng=t); out['T_lng'].append(dict(limit=t, **r))
        print(f"  T_LNG limit {t:6.1f} C: SH* {r['SH']:.2f} K, P_low {r['P_low']:.3f} bar, SR {r['F_SR']:.0f} t/h, W {r['W']:.3f} MW, {r['active']}", flush=True)
    for sh in (10.0, 11.0, 12.0, 13.0, 14.0):
        r = hold(NOM, 'SH', sh); out['sh_curve'].append(dict(SH_held=sh, **(r or {})))
        print(f"  superheat held {sh:4.1f} K: " + ('infeasible' if r is None else f"P_low {r['P_low']:.3f} bar, SR {r['F_SR']:.0f} t/h, W {r['W']:.4f} MW, pinch {r['pinch']:.2f} K"), flush=True)
    for dt in (0.5, 1.0, 1.5, 2.0, 3.0):
        r = optimum(dtmin=dt); out['dtmin'].append(dict(dtmin=dt, **r))
        print(f"  dTmin {dt:3.1f} K: SH* {r['SH']:.2f} K, W {r['W']:.4f} MW, pinch {r['pinch']:.2f} K, {r['active']}", flush=True)
    json.dump(out, open(os.path.join(OUT, 's11.json'), 'w'), indent=1, default=float)


# ------------------------------------------------------------------------------- rigorous optimum along C1
W_MAX = 65.0


def hold(d=NOM, cv='SH', sp=S.SH_MIN, T_lng=S.T_LNG, P_lo=1.8e5, P_hi=4.5e5):
    """C1 held (T_LNG = T_lng) and one more CV held at sp, UA at design. Design-mode solve: for each P_low the
    SR flow that puts the CV at sp, then P_low where that needs exactly the design UA.
    CVs: SH (K), tco (C, SR to the compressor), dTw (K, warm end), F_SR (t/h), ratio (SR / NG flow, -)."""
    m_ng = S.KGH['NG'] / 3600 * d['scale']

    def at(P):
        if cv == 'F_SR':
            m = sp / 3.6
        elif cv == 'ratio':
            m = sp * m_ng
        else:
            lo, hi = 20.0, 900.0
            for _ in range(42):
                mm = 0.5 * (lo + hi)
                r = S.evaluate(P, mm, T_lng, T_in=d['T_in'], scale=d['scale'])
                if r is None:
                    lo = mm; continue                          # outlet beyond the grid: far too little flow
                y = {'SH': r['SH'], 'tco': r['tco'], 'dTw': d['T_in'] - r['tco']}[cv]
                up = y > sp if cv in ('SH', 'tco') else y < sp     # SH and tco fall with flow, dTw rises
                lo, hi = (mm, hi) if up else (lo, mm)
            m = 0.5 * (lo + hi)
        return S.evaluate(P, m, T_lng, T_in=d['T_in'], scale=d['scale'])
    for _ in range(20):
        P = 0.5 * (P_lo + P_hi)
        r = at(P)
        ok = r is not None and r['feasible'] and r['UA'] <= UA_D
        P_lo, P_hi = (P, P_hi) if ok else (P_lo, P)
    r = at(P_lo)
    if r is None or not r['feasible'] or r['UA'] > UA_D * 1.002:
        return None
    W, info = power(r, d['T_ic'])
    return dict(P_low=P_lo / 1e5, F_SR=r['m_sr'] * 3.6, ratio=r['m_sr'] / m_ng, T_LNG=r['Tout'], SH=r['SH'],
                pinch=r['pinch'], tco=r['tco'], dTw=d['T_in'] - r['tco'], W=W / 1e6, Q=r['Q'] / 1e6,
                Pm=info['Pm'] / 1e5, T_dis2=info['T_dis2'])


def optimum(d=NOM, sh_lo=S.SH_MIN, T_lng=S.T_LNG, dtmin=None):
    """Min W along C1 over the superheat, with C2 (SH >= 10 K) and C4 (approach >= 1 K) as bounds.
    status 'capacity' when even the cheapest point needs W > 65 MW."""
    dtmin = DT_MIN if dtmin is None else dtmin
    H = lambda x: hold(d, 'SH', x, T_lng=T_lng)
    lo, hi = sh_lo, 25.0
    for _ in range(16):                                  # largest SH with approach >= DT_MIN
        m = 0.5 * (lo + hi); r = H(m)
        lo, hi = (m, hi) if (r is not None and r['pinch'] >= dtmin) else (lo, m)
    sh_max = lo
    a, b = sh_lo, sh_max
    if b - a < 0.05:
        best, tag = H(a), 'C1, C2, C4'
    else:
        g = (np.sqrt(5) - 1) / 2
        c, e = b - g * (b - a), a + g * (b - a)
        fc, fe = H(c)['W'], H(e)['W']
        for _ in range(18):
            if fc < fe:
                b, e, fe = e, c, fc; c = b - g * (b - a); fc = H(c)['W']
            else:
                a, c, fc = c, e, fe; e = a + g * (b - a); fe = H(e)['W']
        x = 0.5 * (a + b)
        cand = [(H(x), 'C1'), (H(sh_lo), 'C1, C2'), (H(sh_max), 'C1, C4')]
        best, tag = min([c_ for c_ in cand if c_[0] is not None], key=lambda c_: c_[0]['W'])
        if tag == 'C1' and x - sh_lo < 0.05:
            tag = 'C1, C2'
        if tag == 'C1' and sh_max - x < 0.05:
            tag = 'C1, C4'
    status = 'capacity' if best['W'] > W_MAX + 1e-6 else 'ok'
    return dict(best, active=tag, sh_max=sh_max, status=status)


def step10b():
    o = optimum()
    print(f"step 10 (rigorous along C1): SH* {o['SH']:.2f} K, P_low {o['P_low']:.4f} bar, SR {o['F_SR']:.1f} t/h, "
          f"W {o['W']:.4f} MW, pinch {o['pinch']:.2f} K, active {o['active']}; SH bound from C4 {o['sh_max']:.2f} K")
    s10 = json.load(open(os.path.join(OUT, 's10.json')))
    s10['rigorous_C1'] = o
    json.dump(s10, open(os.path.join(OUT, 's10.json'), 'w'), indent=1, default=float)


# ------------------------------------------------------------------------------- step 12
CASES = [dict(scale=s, T_in=t, T_ic=c) for s in (0.90, 0.95, 1.00) for t in (-80.0, -79.3, -78.6) for c in (8.0, 12.0, 16.0)]
CVS = ('SH', 'tco', 'dTw', 'F_SR', 'ratio', 'SH10')


def case12(args):
    d, sps = args
    o = optimum(d)
    res = dict(d=d, opt=o, cv={})
    for k, sp in sps.items():
        r = hold(d, 'SH' if k == 'SH10' else k, sp)
        ok = r is not None and r['pinch'] >= DT_MIN - 0.02 and r['SH'] >= S.SH_MIN - 0.05 and r['W'] <= W_MAX + 0.01
        why = None if r is None else ','.join(w for w, bad in (('C4', r['pinch'] < DT_MIN - 0.02), ('C2', r['SH'] < S.SH_MIN - 0.05),
                                                              ('C5', r['W'] > W_MAX + 0.01)) if bad)
        res['cv'][k] = None if r is None else dict(r, feasible=bool(ok), why=why,
                                                   loss=(r['W'] - o['W']) if ok and o['status'] == 'ok' else None)
    return res


def step12():
    from multiprocessing import Pool
    o0 = optimum()
    sps = {k: (S.SH_MIN if k == 'SH10' else o0[k]) for k in CVS}
    print(f"step 12: nominal optimum SH {o0['SH']:.2f} K, W {o0['W']:.4f} MW; setpoints " + ', '.join(f'{k} {v:.4f}' for k, v in sps.items()), flush=True)
    dP, dm = 0.02e5, 2.0
    y = lambda P, m: (lambda r: np.array([r['T_LNG'], r['SH']]))(ev(P, m))
    P, m = o0['P_low'] * 1e5, o0['F_SR'] / 3.6
    G = np.column_stack([(y(P + dP, m) - y(P - dP, m)) / (2 * dP / 1e5), (y(P, m + dm) - y(P, m - dm)) / (2 * dm * 3.6)])
    RGA = G * np.linalg.inv(G).T
    print('  G (rows T_LNG [K], SH [K]; cols P_low [bar], F_SR [t/h]):\n', np.array2string(G, precision=4))
    print('  RGA:\n', np.array2string(RGA, precision=3), flush=True)
    with Pool(2) as pool:
        res = pool.map(case12, [(d, sps) for d in CASES])
    cap = [r for r in res if r['opt']['status'] != 'ok']
    print(f"  {len(cap)} of 27 cases need more than 65 MW at their optimum (capacity)")
    summ = {}
    f4 = lambda v: 'n/a' if v is None else f'{v:.4f}'
    for k in CVS:
        L = [r['cv'][k]['loss'] for r in res if r['cv'][k] is not None and r['cv'][k]['loss'] is not None]
        n_inf = sum(1 for r in res if r['opt']['status'] == 'ok' and (r['cv'][k] is None or not r['cv'][k]['feasible']))
        summ[k] = dict(mean=float(np.mean(L)) if L else None, worst=float(np.max(L)) if L else None, infeasible=n_inf, n=len(L))
        whys = {}
        for r in res:
            c = r['cv'][k]
            if c is not None and not c['feasible']:
                whys[c['why']] = whys.get(c['why'], 0) + 1
        summ[k]['why'] = whys
        print(f"  {k:6s}: mean {f4(summ[k]['mean'])}  worst {f4(summ[k]['worst'])}  infeasible {n_inf}  (of {len(res)-len(cap)}) {whys}")
    acts = {}
    for r in res:
        acts[r['opt']['active']] = acts.get(r['opt']['active'], 0) + 1
    print('  active sets:', acts)
    json.dump(dict(nominal=o0, setpoints=sps, G=G.tolist(), RGA=RGA.tolist(), summary=summ, active_sets=acts,
                   n_capacity=len(cap), cases=res), open(os.path.join(OUT, 's12.json'), 'w'), indent=1, default=float)


def ng2_cost():
    """SR compressor power at NG3's optimum (C1 held, superheat free) against the NG3 inlet temperature:
    the downstream cost of equipment 4 on the Jensen 2003 basis."""
    from multiprocessing import Pool
    T = list(np.round(np.arange(-81.0, -73.99, 0.5), 2))
    with Pool(2) as pool:
        R = pool.map(_cost_at, T)
    rows = [dict(T_in=t, **r) for t, r in zip(T, R)]
    for r in rows:
        print(f"  T_in {r['T_in']:7.2f} C: W {r['W']:.3f} MW, SH {r['SH']:.2f} K, P_low {r['P_low']:.3f}, SR {r['F_SR']:.0f} t/h, {r['active']}")
    json.dump(dict(rows=rows, note='W_SR at the NG3 optimum: T_LNG -155 C held, superheat free (>= 10 K, approach >= 1 K), UA design, throughput 1, 75 %'),
              open(os.path.join(OUT, 'ng2_cost.json'), 'w'), indent=1, default=float)


def _cost_at(t):
    return optimum(dict(NOM, T_in=float(t)))


def shcurve():
    """J along C1 against the superheat (the free CV), with C2 and C4 as lines: Risvan's 'J against the main CV'."""
    out = []
    for sh in np.round(np.arange(8.0, 13.51, 0.25), 2):
        r = hold(NOM, 'SH', float(sh))
        out.append(dict(SH_held=float(sh), **(r or {})))
        print(f"  SH {sh:5.2f} K: " + ('none' if r is None else f"W {r['W']:.4f} MW, P_low {r['P_low']:.4f}, SR {r['F_SR']:.1f} t/h, pinch {r['pinch']:.2f}"), flush=True)
    json.dump(out, open(os.path.join(OUT, 'shcurve.json'), 'w'), indent=1, default=float)


if __name__ == '__main__':
    for s in sys.argv[1:] or ['4', '9', '10', '11', '12']:
        t = time.time()
        {'4': step4, '9': step9, '10': step10, '10b': step10b, '11': step11, '12': step12, 'cost': ng2_cost, 'sh': shcurve}[s]()
        print(f'  (step {s}: {time.time()-t:.0f} s)', flush=True)
