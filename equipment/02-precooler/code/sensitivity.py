"""Precooler: where the optimum moves, against the boundary price and against the two active limits.

Along C1 (T1 held at its limit by P_MP) one DOF is left, P_LP, bounded above by C7. For each case
the cost J(P_LP) = W_PR + cost of T2 is scanned on a fine P_LP grid up to the C7 bound, and the best
point is taken (a scan, since J is not unimodal: steps9_12.py, step 11 check 4).

Cost of T2, two versions:
  linear   k (T2 - T2_REF)                        first-order check, k swept 0-2500 kW/K
  plant    s * [W_LR + W_SR](T2) from optim/mfc     full plant, interface held, rest re-optimised
           (optim/mfc/downstream.py --k 2), scaled by s = plant NG flow / 1 kmol/s
Limits swept: C1 T1_max -25 ... -17 C; C7 warm-end approach 0.5 ... 6 K.

Run: python3 sensitivity.py  -> ../results/sensitivity.json
"""
import importlib.util, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
_spec = importlib.util.spec_from_file_location('_p_steps9_12', os.path.join(HERE, 'steps9_12.py'))
S = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(S)
K = S.K
OUT = os.path.join(HERE, '..', 'results')
PLANT_JSON = os.path.join(OUT, 'downstream_Tng2_plant.json')   # written by fit_downstream.py


def scan(T1max=S.T1_MAX, dTmin=S.DT_WARM_MIN, d=S.NOM, n=41):
    """W, T2 along C1 on a P_LP grid up to the C7 bound for these limit values."""
    Pm = S.pmp_for_T1(d, target=T1max)
    a = S.stageA(Pm, d)
    T1 = a['Tout'] - K
    hi = S.plp_max(T1=T1, dTmin=dTmin)
    rows = []
    for pl in np.linspace(S.PLP_MIN, hi, n):
        r = S.full(a, Pm, pl, d)
        if r is not None:
            rows.append(dict(P_LP=pl / 1e5, W=r['W'], T2=r['T2']))
    return dict(P_MP=Pm / 1e5, T1=T1, plp_max=hi / 1e5, rows=rows)


def best(sc, cost):
    J = [r['W'] + cost(r['T2']) for r in sc['rows']]
    i = int(np.argmin(J))
    r = sc['rows'][i]
    on_c7 = abs(r['P_LP'] - sc['plp_max']) < 1e-6
    on_c2 = abs(r['P_LP'] - S.PLP_MIN / 1e5) < 1e-6
    return dict(P_LP=r['P_LP'], T2=r['T2'], W=r['W'], J=J[i],
                active='C1+C7' if on_c7 else ('C1+C2' if on_c2 else 'C1 only (P_LP interior)'))


def plant_cost():
    if not os.path.exists(PLANT_JSON):
        return None
    v = json.load(open(PLANT_JSON))
    c = np.array(v['coef_MW'])                     # polynomial in (T2 - T_ref), MW, plant scale
    lo, hi = v['range_C']
    return (lambda T2: float(np.polyval(c, T2 - v['T_ref_C']))), (lo, hi), v


def main():
    out = {}
    sc0 = scan()
    out['nominal_scan'] = sc0
    lin = lambda k: (lambda T2: k / 1e3 * (T2 - S.T2_REF))       # kW/K -> MW
    out['k_sweep'] = [dict(k=k, **best(sc0, lin(k))) for k in range(0, 2501, 50)]
    flips = [(a['k'], b['k'], a['active'], b['active']) for a, b in zip(out['k_sweep'], out['k_sweep'][1:])
             if a['active'] != b['active']]
    out['k_flips'] = flips
    print('k sweep (linear price): optimum along C1')
    for e in out['k_sweep'][::5]:
        print(f"  k {e['k']:5d} kW/K: P_LP {e['P_LP']:.3f} bar, T2 {e['T2']:7.2f} C, J {e['J']:.3f} MW, {e['active']}")
    print('  active set changes between k =', flips)

    pc = plant_cost()
    if pc:
        f, (lo, hi), meta = pc
        e = best(sc0, f)
        out['plant'] = dict(e, range_C=[lo, hi], note='T2 outside the fitted range is extrapolated' if not lo <= e['T2'] <= hi else '')
        print(f"plant cost: P_LP {e['P_LP']:.3f} bar, T2 {e['T2']:.2f} C, J {e['J']:.3f} MW, {e['active']}  "
              f"(fit range {lo:.1f} to {hi:.1f} C)")

    cost = lin(S.K_DOWN / 1e3) if pc is None else pc[0]
    out['T1max_sweep'] = []
    for t1 in (-25.0, -23.0, -21.0, -19.0, -17.0):
        sc = scan(T1max=t1)
        out['T1max_sweep'].append(dict(T1max=t1, P_MP=sc['P_MP'], plp_max=sc['plp_max'], **best(sc, cost)))
    out['dTmin_sweep'] = []
    for dt in (0.5, 1.0, 2.0, 3.0, 4.0, 6.0):
        sc = scan(dTmin=dt)
        out['dTmin_sweep'].append(dict(dTmin=dt, plp_max=sc['plp_max'], **best(sc, cost)))
    print('C1 limit sweep:')
    for e in out['T1max_sweep']:
        print(f"  T1max {e['T1max']:6.1f} C: P_MP {e['P_MP']:.3f}, P_LP* {e['P_LP']:.3f} (C7 at {e['plp_max']:.3f}), J {e['J']:.3f} MW, {e['active']}")
    print('C7 approach sweep:')
    for e in out['dTmin_sweep']:
        print(f"  dTmin {e['dTmin']:4.1f} K: P_LP* {e['P_LP']:.3f} (C7 at {e['plp_max']:.3f}), T2 {e['T2']:.2f}, J {e['J']:.3f} MW, {e['active']}")
    json.dump(out, open(os.path.join(OUT, 'sensitivity.json'), 'w'), indent=1, default=float)


if __name__ == '__main__':
    main()
