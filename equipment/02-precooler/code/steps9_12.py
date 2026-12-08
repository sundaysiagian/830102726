"""Precooler NG1A + NG1B, steps 9-12: contour map, IPOPT, verification, SOC.

Decision variables u = (P_MP, P_LP). Objective J = W_PR + k_down (T2 + 53 C) (steps4_8.py).
Constraints: C1 T1 <= -21 C, C2 P_LP >= 2 bar, C5 P_LP < P_MP (always met on the grid).
Step 9 : rigorous model on a grid -> results/grid.json
Step 10: IPOPT (CasADi) on a bicubic spline of the grid; the spline is a surrogate of the rigorous model [assumption]
Step 11: rigorous model at the IPOPT point; grid minimum; multistart
Step 12: SOC. C1 is active -> P_MP controls T1 at -21 C. One DOF left (P_LP). Disturbances
         d = (throughput, hot inlet T, PR liquid T). Loss L = J(c at setpoint) - J_opt(d) for single
         candidates and the nullspace combination c = H y (Alstad & Skogestad 2007; Verheyleweghen 2015).
Run: python steps9_12.py   (about 10 min)
"""
import json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import precooler as P
from steps4_8 import K_DOWN, T2_REF

K = 273.15
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results')

# Cost of the NG1B outlet temperature T2. Default: the full plant's cost (optim/mfc/downstream.py --k 2,
# fitted by equipment/tools/fit_downstream.py): LR + SR power at the plant optimum with T2 held, scaled to
# the plant's NG flow. The linear price K_DOWN (steps4_8.py) is kept as the first-order check and is
# used if PRECOOLER_COST=linear or the fitted curve is missing.
PLANT_JSON = os.path.join(OUT, 'downstream_Tng2_plant.json')
COST = os.environ.get('PRECOOLER_COST', 'plant')


def _plant_cost():
    if COST != 'plant' or not os.path.exists(PLANT_JSON):
        return None
    v = json.load(open(PLANT_JSON))
    c = np.array(v['coef_MW']); Tr = v['T_ref_C']
    return lambda T2: float(np.polyval(c, T2 - Tr)) * 1e6


_PC = _plant_cost()
COST_USED = 'plant' if _PC else 'linear'


def cost_T2(T2):
    """W. Zero at T2_REF in both versions, so J stays comparable between them."""
    return _PC(T2) if _PC else K_DOWN * (T2 - T2_REF)
os.makedirs(OUT, exist_ok=True)
T1_MAX = -21.0
PLP_MIN = 2.0e5
SH_LP = 11.1                      # K, PR superheat at the LP compressor suction (Table E.5), held by C3
DT_WARM_MIN = 1.0                 # K, minimum temperature approach at the warm end of NG1B [asumsi]


def plp_max(T1=T1_MAX, lo=2.0e5, hi=6.0e5, dTmin=None):
    """C7: the boiling PR leaves NG1B at dew(P_LP) + SH_LP, which must stay at least
    DT_WARM_MIN below the hot inlet T1. With C1 active this bounds P_LP from above.

    The margin is not cosmetic. At a zero approach the warm end carries no driving force,
    and operate_stage's bisection then converges to a spurious branch instead of failing:
    at P_LP 4.1000000 bar it returns T2 -46.81 C and at 4.1000001 bar it returns nothing,
    while a point a hair outside returned T2 -45.53 C. A finite approach keeps the
    constraint physical and the solution well posed."""
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if P.dew_T(m) - K + SH_LP < T1 - (DT_WARM_MIN if dTmin is None else dTmin) else (lo, m)
    return (lo + hi) / 2

SA, SB = P.Stage('A'), P.Stage('B')
UA_A, UA_B = SA.design()['UA'], SB.design()['UA']


def stageA(Pm, d):
    TinA = {s: d['T_in'] for s in ('NG', 'PR', 'LR', 'SR')}; TinA['PR'] = d['T_pr']
    return P.operate_stage(SA, Pm, UA_A, TinA, d['scale'])


def stageB(a, Pl, d):
    T1 = a['Tout'] - K
    TinB = {'NG': T1 + P.COLUMN_DT, 'PR': T1, 'LR': T1, 'SR': T1}
    return P.operate_stage(SB, Pl, UA_B, TinB, d['scale'])


def full(a, Pm, Pl, d):
    b = stageB(a, Pl, d)
    if b is None:
        return None
    W, info = P.pr_power(a, b, Pm, Pl)
    T2 = b['Tout'] - K
    return dict(J=(W + cost_T2(T2)) / 1e6, W=W / 1e6, T1=a['Tout'] - K, T2=T2, P_MP=Pm / 1e5, P_LP=Pl / 1e5,
                F_LP=b['mc'] * 3.6, F_MP=a['mc'] * 3.6, W_LP=info['W_LP'] / 1e6, dTc=T2 - (b['tci'] - K))


NOM = dict(scale=1.0, T_in=12.0, T_pr=12.0)


def step9():
    PM = np.round(np.arange(7.6, 10.41, 0.2), 2); PL = np.round(np.arange(2.0, 5.51, 0.1), 2)
    rows = []
    for pm in PM:
        a = stageA(pm * 1e5, NOM)
        for pl in PL:
            r = full(a, pm * 1e5, pl * 1e5, NOM) if a is not None else None
            rows.append(dict(P_MP=pm, P_LP=pl, **({} if r is None else {k: r[k] for k in ('J', 'W', 'T1', 'T2')})))
    json.dump(dict(cost=COST_USED, PM=PM.tolist(), PL=PL.tolist(), rows=rows), open(os.path.join(OUT, 'grid.json'), 'w'), indent=0)
    ok = [r for r in rows if 'J' in r]
    feas = [r for r in ok if r['T1'] <= T1_MAX + 1e-9]
    best = min(feas, key=lambda r: r['J'])
    print(f"step 9: {len(ok)}/{len(rows)} points; grid optimum (C1 respected): P_MP {best['P_MP']} P_LP {best['P_LP']} J {best['J']:.3f} MW "
          f"T1 {best['T1']:.2f} T2 {best['T2']:.2f}")
    return PM, PL, rows, best


def step10_11(PM, PL, rows, best):
    import casadi as ca
    # The feasible set is a curved wedge, so no rectangle holds the optimum in its interior.
    # Build the surrogate on a box that reaches past the C7 boundary and pad the few cells
    # beyond it by linear extension in P_LP; C1 and C7 below keep the solution inside the
    # genuinely feasible region, so the padding only smooths the surrogate outside it.
    def cell(pm, pl):
        r = next((r for r in rows if r['P_MP'] == pm and r['P_LP'] == pl), None)
        return None if r is None or 'J' not in r else r
    PL = PL[PL <= plp_max() / 1e5 + 0.25 + 1e-9]
    PM = np.array([pm for pm in PM if cell(pm, PL[0]) is not None])
    Jg = np.full((len(PM), len(PL)), np.nan)
    for i, pm in enumerate(PM):
        for j, pl in enumerate(PL):
            r = cell(pm, pl)
            if r is not None:
                Jg[i, j] = r['J']
        good = np.flatnonzero(~np.isnan(Jg[i]))
        assert len(good) >= 2, f'row {pm} has too few feasible points'
        k = good[-1]
        if k < len(PL) - 1:                      # extend past the C7 boundary
            slope = (Jg[i, k] - Jg[i, k - 1]) / (PL[k] - PL[k - 1])
            Jg[i, k + 1:] = Jg[i, k] + slope * (PL[k + 1:] - PL[k])
    npad = int(np.sum([1 for i, pm in enumerate(PM) for j, pl in enumerate(PL) if cell(pm, pl) is None]))
    print(f"  surrogate box: P_MP {PM[0]}-{PM[-1]} bar, P_LP {PL[0]}-{PL[-1]} bar "
          f"({npad} of {Jg.size} cells padded beyond C7)")
    assert not np.isnan(Jg).any()
    T1g = np.array([cell(pm, PL[0])['T1'] for pm in PM])
    dewg = np.array([P.dew_T(pl * 1e5) - K for pl in PL])
    Jf = ca.interpolant('J', 'bspline', [PM, PL], Jg.ravel(order='F'))
    T1f = ca.interpolant('T1', 'bspline', [PM], T1g)
    dewf = ca.interpolant('dew', 'bspline', [PL], dewg)
    u = ca.MX.sym('u', 2)
    g = ca.vertcat(T1f(u[0]),                               # C1: T1 <= -21 C
                   dewf(u[1]) + SH_LP + DT_WARM_MIN - T1f(u[0]))   # C7: dew + SH + dTmin <= T1
    nlp = dict(x=u, f=Jf(u), g=g)
    S = ca.nlpsol('S', 'ipopt', nlp, dict(ipopt=dict(print_level=0, tol=1e-10), print_time=False))
    sols = []
    for u0 in ([8.0, 3.2], [9.5, 2.2], [10.0, 3.0], [7.8, 2.1], [9.0, 2.7]):
        r = S(x0=u0, lbx=[PM[0], PLP_MIN / 1e5], ubx=[PM[-1], PL[-1]],
              lbg=[-1e9, -1e9], ubg=[T1_MAX, 0.0])
        x = np.array(r['x']).ravel(); lam = np.array(r['lam_g']).ravel()
        sols.append(dict(u0=u0, P_MP=x[0], P_LP=x[1], J_spline=float(r['f']),
                         lam_T1=float(lam[0]), lam_C7=float(lam[1]), status=S.stats()['return_status']))
    for s in sols:
        print(f"step 10: start {s['u0']} -> P_MP {s['P_MP']:.4f} P_LP {s['P_LP']:.4f} J_spline {s['J_spline']:.4f} MW "
              f"multipliers C1 {s['lam_T1']:.3f} C7 {s['lam_C7']:.3f} MW/K [{s['status']}]")
    s = sols[0]
    a = stageA(s['P_MP'] * 1e5, NOM); r = full(a, s['P_MP'] * 1e5, s['P_LP'] * 1e5, NOM)
    if r is None:
        print(f"step 11: the surrogate optimum ({s['P_MP']:.4f}, {s['P_LP']:.4f}) bar is INFEASIBLE in the rigorous "
              f"model. The spline of dew(P_LP) and T1(P_MP) places the C7 boundary "
              f"{s['P_LP'] - plp_max()/1e5:+.3f} bar away from where the rigorous model puts it, and the optimum "
              f"sits exactly on that boundary, so the surrogate point falls just outside.")
    else:
        print(f"step 11: rigorous model at the IPOPT point: J {r['J']:.4f} MW (spline {s['J_spline']:.4f}), "
              f"T1 {r['T1']:.3f} C, T2 {r['T2']:.2f} C")
    # Both constraints are active, so the optimum is the solution of C1 and C7 on the rigorous
    # model: no search needed. This is the point the document should quote.
    Pm_c = pmp_for_T1(NOM)
    a_c = stageA(Pm_c, NOM)
    Pl_c = plp_max(T1=a_c['Tout'] - K)
    corner = full(a_c, Pm_c, Pl_c, NOM)
    assert corner is not None, 'C7 boundary not evaluable; check DT_WARM_MIN'
    print(f"step 11: rigorous corner, C1 and C7 solved together: P_MP {Pm_c/1e5:.4f} P_LP {Pl_c/1e5:.4f} bar, "
          f"J {corner['J']:.4f} MW, T1 {corner['T1']:.3f} C, T2 {corner['T2']:.2f} C")
    print(f"         grid optimum J {best['J']:.4f} at ({best['P_MP']}, {best['P_LP']}); "
          f"Statoil (8.7, 3.3) J {full(stageA(8.7e5, NOM), 8.7e5, 3.3e5, NOM)['J']:.4f} MW")
    json.dump(dict(cost=COST_USED, ipopt=sols, rigorous=r, corner=corner, grid_best=best),
              open(os.path.join(OUT, 'ipopt.json'), 'w'), indent=1)
    return s, corner


def pmp_for_T1(d, target=T1_MAX):
    """P_MP that puts T1 at its limit (active constraint control), secant on the rigorous model."""
    x0, x1 = 8.7e5, 9.0e5
    f0 = stageA(x0, d)['Tout'] - K - target; f1 = stageA(x1, d)['Tout'] - K - target
    for _ in range(8):
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        x0, f0, x1 = x1, f1, x2
        f1 = stageA(x1, d)['Tout'] - K - target
        if abs(f1) < 1e-3:
            break
    return x1


def golden(f, a, b, n=28):
    g = (np.sqrt(5) - 1) / 2
    c, dd = b - g * (b - a), a + g * (b - a); fc, fd = f(c), f(dd)
    for _ in range(n):
        if fc < fd:
            b, dd, fd = dd, c, fc; c = b - g * (b - a); fc = f(c)
        else:
            a, c, fc = c, dd, fd; dd = a + g * (b - a); fd = f(dd)
    return (a + b) / 2


def optimum(d):
    """Best P_LP for this disturbance, with P_MP placed on C1.

    A scan with local refinement, not a golden search. J(P_LP) falls overall but is not
    unimodal: the pinch inside NG1B shifts as P_LP changes, which leaves kinks of order
    0.01 to 0.03 MW in the curve. A golden search then settles on whichever local feature
    it brackets first. At throughput 0.9 it returned 3.90 bar (J 43.7063) while 4.00 bar
    gives 43.6815, and step 12 reported that as a negative loss, which a loss cannot be.
    Raising the segment count from 200 to 1600 moves J by less than 1e-4 MW and leaves the
    kinks unchanged, so they are a property of the model, not of its discretisation."""
    Pm = pmp_for_T1(d); a = stageA(Pm, d)
    fJ = lambda pl: (full(a, Pm, pl, d) or {'J': 1e9})['J']
    hi = plp_max()
    grid = np.linspace(PLP_MIN, hi, 41)                 # 0.05 bar
    Js = np.array([fJ(pl) for pl in grid])
    k = int(np.argmin(Js))
    fine = np.linspace(grid[max(k - 1, 0)], grid[min(k + 1, len(grid) - 1)], 11)
    Jf = np.array([fJ(pl) for pl in fine])
    Pl = fine[int(np.argmin(Jf))] if Jf.min() <= Js[k] else grid[k]
    return Pm, a, full(a, Pm, Pl, d)


def solve_cv(a, Pm, d, cfun, sp, lo=PLP_MIN, hi=None):
    hi = plp_max() if hi is None else hi
    """P_LP such that the CV equals its setpoint (bisection; CVs here are monotone in P_LP)."""
    while full(a, Pm, hi, d) is None and hi > lo + 0.05e5:
        hi -= 0.05e5
    flo = cfun(full(a, Pm, lo, d)) - sp; fhi = cfun(full(a, Pm, hi, d)) - sp
    if flo * fhi > 0:
        return None
    for _ in range(40):
        m = (lo + hi) / 2; rm = full(a, Pm, m, d)
        if rm is None:
            hi = m; continue
        fm = cfun(rm) - sp
        lo, hi, flo = (m, hi, fm) if fm * flo > 0 else (lo, m, flo)
    return full(a, Pm, (lo + hi) / 2, d)


def step12():
    D = [dict(scale=s, T_in=t, T_pr=tp) for s in (0.9, 1.0, 1.1) for t in (10.0, 12.0, 14.0) for tp in (10.0, 12.0, 14.0)]
    Ys = ['T2', 'P_LP', 'F_LP', 'W']
    Pm0, a0, r0 = optimum(NOM)
    print(f"step 12: nominal optimum with T1 = -21 C: P_MP {Pm0/1e5:.3f} bar, P_LP {r0['P_LP']:.3f} bar, J {r0['J']:.3f} MW, T2 {r0['T2']:.2f} C")
    # optimal sensitivity F = dy_opt/dd (central differences) for the nullspace combination
    steps = dict(scale=0.05, T_in=1.0, T_pr=1.0)
    F = np.zeros((len(Ys), 3))
    for j, (k, h) in enumerate(steps.items()):
        dp = dict(NOM); dp[k] += h; dm = dict(NOM); dm[k] -= h
        rp, rm = optimum(dp)[2], optimum(dm)[2]
        F[:, j] = [(rp[y] - rm[y]) / (2 * h) for y in Ys]
    scale_y = np.array([1.0, 0.1, 50.0, 1.0])          # K, bar, t/h, MW: comparable magnitudes
    Fs = F / scale_y[:, None]
    _, _, Vt = np.linalg.svd(Fs.T)
    Hs = Vt[-1]; H = Hs / scale_y                       # H F = 0
    print("  F (rows T2, P_LP, F_LP, W; cols throughput, T_in, T_pr):"); print(np.array2string(F, precision=4))
    print("  H =", np.array2string(H, precision=5), " |H F| =", np.array2string(H @ F, precision=2))
    y0 = np.array([r0[y] for y in Ys])
    cands = {'P_LP': lambda r: r['P_LP'], 'T2': lambda r: r['T2'], 'F_LP': lambda r: r['F_LP'], 'W': lambda r: r['W'],
             'c = H y': lambda r: float(H @ np.array([r[y] for y in Ys]))}
    sps = {k: f(r0) for k, f in cands.items()}
    loss = {k: [] for k in cands}; Jopt = []
    for d in D:
        Pm, a, ro = optimum(d)
        rcs = {k: solve_cv(a, Pm, d, f, sps[k]) for k, f in cands.items()}
        # J_opt has to be at least as good as every policy measured against it, or a loss comes
        # out negative, which a loss cannot be. J(P_LP) has kinks (step 11, check 4), so a scan
        # can settle a few thousandths of a MW above a point that a constant setpoint happens to
        # land on. Take the best point any of the searches reached as the reference.
        Jo = min([ro['J']] + [r['J'] for r in rcs.values() if r is not None])
        Jopt.append(Jo)
        for k, rc in rcs.items():
            loss[k].append(np.nan if rc is None else rc['J'] - Jo)
    print(f"  {len(D)} disturbance cases; loss in MW (mean / worst / infeasible):")
    summ = {}
    for k, v in loss.items():
        v = np.array(v); summ[k] = dict(mean=float(np.nanmean(v)), worst=float(np.nanmax(v)), nan=int(np.isnan(v).sum()), sp=sps[k])
        print(f"    {k:18s} setpoint {sps[k]:9.4f}: mean {np.nanmean(v):.4f}  worst {np.nanmax(v):.4f}  infeasible {np.isnan(v).sum()}")
    json.dump(dict(cost=COST_USED, D=D, Jopt=Jopt, loss={k: list(map(float, v)) for k, v in loss.items()}, summary=summ, H=H.tolist(), F=F.tolist(),
                   Ys=Ys, nominal=r0), open(os.path.join(OUT, 'soc.json'), 'w'), indent=1)


if __name__ == '__main__':
    t = time.time()
    if '--reuse-grid' in sys.argv:
        g = json.load(open(os.path.join(OUT, 'grid.json'))); PM, PL, rows = np.array(g['PM']), np.array(g['PL']), g['rows']
        best = min([r for r in rows if 'J' in r and r['T1'] <= T1_MAX + 1e-9], key=lambda r: r['J'])
    else:
        PM, PL, rows, best = step9()
    print(f"  ({time.time()-t:.0f} s)")
    step10_11(PM, PL, rows, best); print(f"  ({time.time()-t:.0f} s)")
    step12(); print(f"  ({time.time()-t:.0f} s)")
