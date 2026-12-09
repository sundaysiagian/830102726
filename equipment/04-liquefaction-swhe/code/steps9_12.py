"""Liquefaction SWHE NG2 (equipment 4, LCHX): steps 9-12 on the full-plant cost.

MV: LR low pressure P_low. UA fixed at the design value (operation mode).
J = W_LR(P_low, d) + scale * [V_down(T_out) - V_down(-78.60)]     (W), see steps4_8.py
Constraints: C1 P_low >= 2 bar (J&S 2006); C2 superheat 10 K (held by the LR valve);
  C5' minimum temperature approach >= DT_MIN anywhere in NG2 [ASUMSI 1 K, as the precooler's C7];
  C6 W_LR <= 32 MW (liquefaction driver rating, Brighenti et al. 2007).
At a zero approach operate() can land on a spurious branch (see the precooler, HANDOFF section 7),
so every evaluation carries the approach constraint.

Step 9  map of J over (P_low, throughput) with every constraint line
Step 10 IPOPT on a spline of the nominal J(P_low) and pinch(P_low), approach and driver limits in the NLP
Step 11 rigorous check, bounded scan, sensitivity: DT_MIN, fit degree, linear price, efficiency note
Step 12 direct loss evaluation over 27 cases (throughput x inlet T x SR flow), CVs P_low, T_out, F_LR,
        W_LR, and c = H y from the nullspace method.
Run: python3 steps9_12.py [9|10|11|12 ...]  -> ../results/s9.json ... s12.json
"""
import json, os, sys
import numpy as np
_here = os.path.dirname(os.path.abspath(__file__))
for _p in (_here, os.path.join(_here, '..', '..', '01-seawater-cooler', 'code')):
    sys.path.insert(0, _p)
import lchx
from lchx import K, LCHX, operate, lr_power, T_IN

OUT = os.path.join(_here, '..', 'results')
T_REF = -78.60
DT_MIN = 1.0                 # K, minimum approach [ASUMSI], same value as the precooler's C7
W_MAX = 32e6                 # W, liquefaction driver rating (Brighenti et al. 2007, Table 1)
P_MIN = 2.0e5
# Downstream cost: the subcooling compressor from equipment 5's NG3 model (Jensen 2003 basis, LNG -155 C and
# SR superheat 10 K held), decided 9 Dec 2026. The optim/mfc fit (J&S basis) stays as a comparison case.
FIT = os.environ.get('LCHX_FIT', os.path.join(OUT, 'downstream_ng3model.json'))
W_SR_MAX = 65.0              # MW, subcooling driver rating (Brighenti et al. 2007): C7 couples NG2 to NG3
LIN_K = os.environ.get('LCHX_LINEAR_K')          # kW/K: use a linear price instead (sensitivity)


def _load_fit(path):
    v = json.load(open(path))
    return np.array(v['coef_MW']), v['T_ref_C'], v['range_C']


COEF, TREF_FIT, RANGE = _load_fit(FIT)
W_SR_REF = json.load(open(FIT)).get('W_ref_MW')        # MW at T_REF; None for the optim/mfc fit (no C7 then)


def v_down(T):
    """W, full-plant downstream cost at plant scale 1, zero at T_REF."""
    if LIN_K:
        return float(LIN_K) * 1e3 * (T - T_REF)
    f = lambda t: float(np.polyval(COEF, t - TREF_FIT)) * 1e6
    return f(T) - f(T_REF)


S = LCHX()
UA_D = S.design(S.close_on_compressor(), N=400)['UA']
S.P_low = lchx.P_LOW0
NOM = dict(scale=1.0, T_in=T_IN, sr=1.0)


def ev(P, d=NOM):
    """Rigorous evaluation at P_low (Pa) and disturbance d. None if NG2 cannot run."""
    S.fscale = {'SR': d['sr']} if d['sr'] != 1.0 else {}
    r = operate(S, P, UA_D, T_in=d['T_in'], scale=d['scale'])
    S.fscale = {}
    if r is None:
        return None
    W, info = lr_power(r, P)
    T = r['Tout'] - K
    W_SR = None if W_SR_REF is None else d['scale'] * (W_SR_REF + v_down(T) / 1e6)
    return dict(P_low=P / 1e5, Tout=T, W=W / 1e6, J=(W + d['scale'] * v_down(T)) / 1e6, W_SR=W_SR,
                F_LR=r['mc'] * 3.6, pinch=float(r['pinch']), Q=r['Q'] / 1e6, T_dis=info['T_dis'],
                dTw=d['T_in'] - (r['tco'] - K))           # warm-end approach: hot inlet minus LR vapour out


def p_max(d=NOM, dtmin=None):
    """Highest P_low with the approach >= DT_MIN (bisection on the rigorous model)."""
    dtmin = DT_MIN if dtmin is None else dtmin
    lo, hi = P_MIN, 3.2e5
    for _ in range(22):
        m = (lo + hi) / 2
        r = ev(m, d)
        ok = r is not None and r['pinch'] >= dtmin and (r['W_SR'] is None or r['W_SR'] <= W_SR_MAX)
        lo, hi = (m, hi) if ok else (lo, m)
    return lo


def upper_tag(r):
    return 'C7' if (r['W_SR'] is not None and r['W_SR'] >= W_SR_MAX - 0.05) else "C5'"


def p_min(d=NOM):
    """Lowest P_low with W_LR <= W_MAX (C6) and P_low >= 2 bar (C1)."""
    r = ev(P_MIN, d)
    if r is not None and r['W'] * 1e6 <= W_MAX:
        return P_MIN
    lo, hi = P_MIN, p_max(d)
    for _ in range(22):
        m = (lo + hi) / 2
        r = ev(m, d)
        lo, hi = (lo, m) if (r is not None and r['W'] * 1e6 <= W_MAX) else (m, hi)
    return hi


def optimum(d=NOM, dtmin=None):
    """Bounded golden search on the rigorous model between the active-limit bounds."""
    lo, hi = p_min(d), p_max(d, dtmin)
    a, b = lo, hi
    if b <= a:
        return None
    g = (np.sqrt(5) - 1) / 2
    c, e = b - g * (b - a), a + g * (b - a)
    fc, fe = ev(c, d)['J'], ev(e, d)['J']
    for _ in range(24):
        if fc < fe:
            b, e, fe = e, c, fc; c = b - g * (b - a); fc = ev(c, d)['J']
        else:
            a, c, fc = c, e, fe; e = a + g * (b - a); fe = ev(e, d)['J']
    x = (a + b) / 2
    cand = [(ev(x, d), 'interior')]
    rh = ev(hi, d)
    for r_, tag in ((ev(lo, d), 'C1/C6'), (rh, upper_tag(rh))):
        cand.append((r_, tag))
    best, tag = min(cand, key=lambda t: t[0]['J'])
    if tag == 'interior' and abs(x - hi) < 200:
        tag = upper_tag(rh)
    if tag == 'interior' and abs(x - lo) < 200:
        tag = 'C1/C6'
    return dict(best, active=tag, P_lo=lo / 1e5, P_hi=hi / 1e5)


# ---------------------------------------------------------------------------- step 9
def step9():
    PL = np.round(np.arange(2.0, 2.951, 0.05), 3)
    SC = np.round(np.arange(0.85, 1.151, 0.05), 3)
    rows = []
    for s in SC:
        d = dict(NOM, scale=float(s))
        for p in PL:
            r = ev(p * 1e5, d)
            rows.append(dict(scale=float(s), **(r if r else dict(P_low=float(p)))))
        print(f'  scale {s:.3f} done', flush=True)
    opt_line = []
    for s in SC:
        o = optimum(dict(NOM, scale=float(s)))
        opt_line.append(dict(scale=float(s), **o) if o else dict(scale=float(s)))
    json.dump(dict(PL=list(PL), SC=list(SC), rows=rows, opt_line=opt_line), open(os.path.join(OUT, 's9.json'), 'w'),
              indent=1, default=float)
    o = [r for r in opt_line if abs(r['scale'] - 1) < 1e-9][0]
    print(f"step 9: {len(rows)} points; nominal optimum P_low {o['P_low']:.3f} bar, J {o['J']:.3f} MW, active {o['active']}")


# ---------------------------------------------------------------------------- step 10
def step10():
    import casadi as ca
    hi = p_max()
    P = np.linspace(2.0e5, 3.0e5, 81)
    R = [ev(p) for p in P]
    ok = [i for i, r in enumerate(R) if r is not None]
    P, R = P[ok], [R[i] for i in ok]
    x = list(P / 1e5)
    J = ca.interpolant('J', 'bspline', [x], [r['J'] for r in R])
    pin = ca.interpolant('pin', 'bspline', [x], [r['pinch'] for r in R])
    WL = ca.interpolant('WL', 'bspline', [x], [r['W'] for r in R])
    has_sr = R[0]['W_SR'] is not None
    WS = ca.interpolant('WS', 'bspline', [x], [r['W_SR'] for r in R]) if has_sr else None
    u = ca.MX.sym('u')
    g = [pin(u), WL(u)] + ([WS(u)] if has_sr else [])
    nlp = dict(x=u, f=J(u), g=ca.vertcat(*g))
    sol = ca.nlpsol('s', 'ipopt', nlp, dict(ipopt=dict(print_level=0, bound_relax_factor=0.0), print_time=0))
    lbg = [DT_MIN, -np.inf] + ([-np.inf] if has_sr else [])
    ubg = [np.inf, W_MAX / 1e6] + ([W_SR_MAX] if has_sr else [])
    res = []
    for u0 in (2.01, 2.03, 2.4):
        r = sol(x0=u0, lbx=2.0, ubx=x[-1], lbg=lbg, ubg=ubg)
        lam = np.array(r['lam_g']).ravel()
        res.append(dict(u0=u0, P_low=float(r['x']), J_spline=float(r['f']), lam_pinch=float(lam[0]), lam_W=float(lam[1]),
                        lam_WSR=float(lam[2]) if has_sr else None, lam_Plow=float(r['lam_x']), status=sol.stats()['return_status']))
        print(f"step 10: start {u0} -> P_low {float(r['x']):.4f} bar, J_spline {float(r['f']):.4f} MW, multipliers approach "
              f"{lam[0]:.4f}, W_LR {lam[1]:.4f}, W_SR {(lam[2] if has_sr else float('nan')):.4f}, P_low {float(r['lam_x']):.4f} MW/bar "
              f"[{sol.stats()['return_status']}]", flush=True)
    rig = ev(res[0]['P_low'] * 1e5)
    print(f"step 10: rigorous at the IPOPT point: J {rig['J']:.4f} MW, T_out {rig['Tout']:.2f} C, pinch {rig['pinch']:.3f} K, "
          f"W_LR {rig['W']:.3f} MW, W_SR {rig['W_SR'] if rig['W_SR'] is None else round(rig['W_SR'], 3)} MW; upper bound at {hi/1e5:.4f} bar")
    json.dump(dict(ipopt=res, rigorous=rig, p_max=hi / 1e5,
                   scan=[dict(r) for r in R]), open(os.path.join(OUT, 's10.json'), 'w'), indent=1, default=float)


# ---------------------------------------------------------------------------- step 11
def step11():
    global COEF, TREF_FIT, RANGE, LIN_K
    out = {}
    o = optimum(); out['bounded'] = o
    print(f"step 11: bounded golden search: P_low {o['P_low']:.4f} bar, J {o['J']:.4f} MW, T_out {o['Tout']:.2f} C, "
          f"pinch {o['pinch']:.3f} K, active {o['active']}", flush=True)
    nom = ev(P_MIN); out['nominal_2bar'] = nom
    edge = ev(p_max(dtmin=0.05)); out['edge_0.05K'] = edge
    print(f"         P_low 2 bar (design): J {nom['J']:.4f} MW; near-zero approach edge {edge['P_low']:.3f} bar: J {edge['J']:.4f} MW")
    out['dtmin'] = []
    for dt in (0.25, 0.5, 1.0, 2.0, 3.0, 4.0):
        r = optimum(dtmin=dt)
        out['dtmin'].append(dict(dtmin=dt, **r))
        print(f"  dTmin {dt:4.2f} K: P_low* {r['P_low']:.3f} (bound {r['P_hi']:.3f}), T_out {r['Tout']:.2f}, J {r['J']:.4f} MW, {r['active']}", flush=True)
    out['fit'] = []
    global W_SR_REF
    for lab, fn in (('NG3 model (eq. 5), cubic', 'downstream_ng3model.json'), ('NG3 model, quadratic', 'downstream_ng3model_deg2.json'),
                    ('optim/mfc (J&S basis), cubic', 'downstream_Tng3_plant.json')):
        path = os.path.join(OUT, fn)
        COEF, TREF_FIT, RANGE = _load_fit(path); W_SR_REF = json.load(open(path)).get('W_ref_MW')
        r = optimum()
        out['fit'].append(dict(fit=lab, **r))
        print(f"  cost {lab:30s}: P_low* {r['P_low']:.3f}, T_out {r['Tout']:.2f}, J {r['J']:.4f} MW, {r['active']}", flush=True)
    COEF, TREF_FIT, RANGE = _load_fit(FIT); W_SR_REF = json.load(open(FIT)).get('W_ref_MW')
    out['linear'] = []
    for k in (0, 500, 1000, 1460, 1750, 2000, 2500, 3000):
        LIN_K = str(k)
        r = optimum()
        out['linear'].append(dict(k=k, **r))
        print(f"  linear {k:5d} kW/K: P_low* {r['P_low']:.3f}, T_out {r['Tout']:.2f}, J {r['J']:.4f} MW, {r['active']}", flush=True)
    LIN_K = None
    json.dump(out, open(os.path.join(OUT, 's11.json'), 'w'), indent=1, default=float)


# ---------------------------------------------------------------------------- step 12
CASES = [dict(scale=s, T_in=t, sr=f) for s in (0.9, 1.0, 1.1) for t in (-56.0, -53.0, -50.0) for f in (0.9, 1.0, 1.1)]
CVS = ('P_low', 'Tout', 'F_LR', 'W', 'dTw')
CVH = ('P_low', 'Tout', 'F_LR', 'W')          # measurements combined in c = H y


def solve_cv(d, key, sp, lo, hi):
    """P_low that holds y[key] at sp (secant-bisection on the rigorous model), None if outside [lo, hi]."""
    f = lambda p: ev(p, d)[key] - sp
    flo, fhi = f(lo), f(hi)
    if flo * fhi > 0:
        return None
    for _ in range(22):
        m = (lo + hi) / 2; fm = f(m)
        lo, flo, hi, fhi = (m, fm, hi, fhi) if flo * fm > 0 else (lo, flo, m, fm)
    return ev((lo + hi) / 2, d)


TOL_DT, TOL_W = 0.02, 0.01e6     # K, W: a point that holds a CV a hair past a bisected bound is not a violation


def feasible(r, d):
    return (r is not None and r['pinch'] >= DT_MIN - TOL_DT and r['W'] * 1e6 <= W_MAX + TOL_W and r['P_low'] >= 2.0 - 1e-6
            and (r['W_SR'] is None or r['W_SR'] <= W_SR_MAX + 0.01))


def case_run(args):
    d, sps, H, c_sp = args
    o = optimum(d)
    if o is None:                                 # no P_low satisfies C1, C6 and C7 together: plant capacity
        return dict(d=d, opt=None, cv={k: None for k in list(sps) + ['cHy']})
    lo, hi = P_MIN, p_max(d, dtmin=0.05)          # the range where NG2 runs at all; limits checked after
    res = dict(d=d, opt=o, cv={})

    def keep(r):
        return dict(r, loss=r['J'] - o['J'], feasible=True) if feasible(r, d) else \
            (None if r is None else dict(r, loss=None, feasible=False))

    for key, sp in sps.items():
        r = ev(sp * 1e5, d) if key == 'P_low' else solve_cv(d, key, sp, lo, hi)
        res['cv'][key] = keep(r)
    g = lambda p: float(np.dot(H, [ev(p, d)[k] for k in CVH])) - c_sp
    a, b = lo, hi; fa, fb = g(a), g(b)
    if fa * fb > 0:
        res['cv']['cHy'] = None
    else:
        for _ in range(22):
            m = (a + b) / 2; fm = g(m)
            a, fa, b, fb = (m, fm, b, fb) if fa * fm > 0 else (a, fa, m, fm)
        res['cv']['cHy'] = keep(ev((a + b) / 2, d))
    return res


def step12():
    from multiprocessing import Pool
    o0 = optimum()
    sps = {k: o0[k] for k in CVS}
    print(f"step 12: nominal optimum P_low {o0['P_low']:.4f} ({o0['active']}), setpoints " + ', '.join(f'{k} {v:.4f}' for k, v in sps.items()), flush=True)
    # optimal sensitivity F = d y_opt / d d (central differences, others nominal)
    steps = dict(scale=0.05, T_in=1.5, sr=0.05)
    F = []
    for k, h in steps.items():
        yp = optimum(dict(NOM, **{k: NOM[k] + h})); ym = optimum(dict(NOM, **{k: NOM[k] - h}))
        if yp is None or ym is None:
            F.append([np.nan] * len(CVH)); continue
        F.append([(yp[c] - ym[c]) / (2 * h) for c in CVH])
    F = np.array(F).T                         # rows y, columns d
    if np.isnan(F).any():
        H = np.zeros(len(CVH)); H[0] = 1.0       # no free DOF / capacity at a perturbation: nullspace not defined
        print('  nullspace not computed: a perturbed case has no feasible operating point')
    else:
        U, sv, Vt = np.linalg.svd(F.T)            # H F = 0: H spans the null space of F^T (4 y, 3 d)
        H = Vt[-1]; H = H / H[0]
    c_sp = float(H @ np.array([o0[k] for k in CVH]))
    print('  F (rows P_low, T_out, F_LR, W; cols throughput, T_in, SR flow):\n', np.array2string(F, precision=4))
    print('  H =', np.array2string(H, precision=5), ' |H F| =', np.array2string(H @ F, precision=2), flush=True)
    with Pool(2) as pool:
        res = pool.map(case_run, [(d, sps, H.tolist(), c_sp) for d in CASES])
    summ = {}
    for key in CVS + ('cHy',):
        L = [r['cv'][key]['loss'] for r in res if r['opt'] is not None and r['cv'][key] is not None and r['cv'][key]['feasible']]
        n_inf = sum(1 for r in res if r['opt'] is not None and (r['cv'][key] is None or not r['cv'][key]['feasible']))
        summ[key] = dict(mean=float(np.mean(L)) if L else None, worst=float(np.max(L)) if L else None, infeasible=n_inf)
        f4 = lambda v: 'n/a' if v is None else f'{v:.4f}'
        print(f"  {key:6s}: mean {f4(summ[key]['mean'])}  worst {f4(summ[key]['worst'])}  infeasible {n_inf}")
    acts = {}
    for r in res:
        key = 'capacity' if r['opt'] is None else r['opt']['active']
        acts[key] = acts.get(key, 0) + 1
    print('  active sets at the optimum over the 27 cases:', acts)
    json.dump(dict(nominal=o0, setpoints=sps, F=F.tolist(), H=H.tolist(), c_sp=c_sp, summary=summ, active_sets=acts,
                   cases=res), open(os.path.join(OUT, 's12.json'), 'w'), indent=1, default=float)


def step12b():
    """Selector policies from the step 12 cases: hold a CV, but override to dTw = DT_MIN when the CV would
    push the approach below DT_MIN (min-selector on P_low). The override point is the dTw case itself."""
    s12 = json.load(open(os.path.join(OUT, 's12.json')))
    sel = {}
    for key in ('P_low', 'Tout', 'F_LR', 'W'):
        L, n_over = [], 0
        for r in s12['cases']:
            c, b = r['cv'][key], r['cv']['dTw']
            if c is not None and c['feasible'] and c['pinch'] >= DT_MIN - TOL_DT:
                L.append(c['loss'])
            else:
                L.append(b['loss']); n_over += 1
        sel[key] = dict(mean=float(np.mean(L)), worst=float(np.max(L)), overrides=n_over, losses=L)
        print(f"  {key:6s} with dTw override: mean {np.mean(L):.4f}  worst {np.max(L):.4f}  override active in {n_over} of 27")
    s12['selector'] = sel
    json.dump(s12, open(os.path.join(OUT, 's12.json'), 'w'), indent=1, default=float)


if __name__ == '__main__':
    todo = sys.argv[1:] or ['9', '10', '11', '12']
    import time
    for s in todo:
        t = time.time()
        {'9': step9, '10': step10, '11': step11, '12': step12, '12b': step12b}[s]()
        print(f'  (step {s}: {time.time()-t:.0f} s)', flush=True)
