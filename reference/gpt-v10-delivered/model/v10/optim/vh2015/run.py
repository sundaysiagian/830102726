"""Step 1 (Risvan, 28 Nov): run Verheyleweghen's model as it is.
(a) steady state at the nominal inputs (MATLAB: fsolve from SS_init_x)
(b) steady-state optimisation of SS_opt.m: max COP = (Q1+Q2)/(PTH1+PTH2), same bounds, IPOPT."""
import casadi as ca, numpy as np, json, sys
from .model import NAMES, IDX, U0, X0, residuals

def steady(u, x0):
    x = ca.SX.sym('x', 38)
    g = ca.Function('g', [x], [residuals(ca.vertcat(ca.DM(u), x))])
    rf = ca.rootfinder('rf', 'newton', g, {'abstol': 1e-10, 'max_iter': 200})
    return np.array(rf(x0)).ravel()

def optimise(y0, cost='cop', alpha=125.0, beta=1.0):
    y = ca.SX.sym('y', 41)
    lb, ub = -np.inf * np.ones(41), np.inf * np.ones(41)
    lb[:] = 0; ub[:] = 1e8                                     # SS_opt.m: lb = 0, ub = 1e8 for all
    B = {'N': (0.9, 1.1), 'XV1': (0, 1), 'FCP3': (116, 348), 'XV2': (0, 1), 'XV3': (0, 1), 'P1': (0, 2), 'P2': (3, 6),
         'P3': (12, 18), 'TP1O': (200, 300), 'FG2': (0, 6.31), 'FL2': (0, 5.47), 'FL3': (0, 7.18)}
    for k, (a, b) in B.items(): lb[IDX[k]], ub[IDX[k]] = a, b
    i = IDX
    if cost == 'cop': J = -(y[i['Q1']] + y[i['Q2']]) / (y[i['PTH1']] + y[i['PTH2']])
    else: J = (y[i['PTH1']] + y[i['PTH2']]) + alpha * y[i['TP1O']] + beta * y[i['TP2O']]  # thesis eq. 3.41
    nlp = {'x': y, 'f': J, 'g': residuals(y)}
    S = ca.nlpsol('S', 'ipopt', nlp, {'ipopt.print_level': 0, 'print_time': 0, 'ipopt.tol': 1e-10})
    r = S(x0=y0, lbx=lb, ubx=ub, lbg=0, ubg=0)
    ys = np.array(r['x']).ravel()
    act = [n for k, n in enumerate(NAMES) if (abs(ys[k] - lb[k]) < 1e-6 * max(1, abs(lb[k])) and lb[k] > 0) or abs(ys[k] - ub[k]) < 1e-6 * max(1, abs(ub[k]))]
    return ys, float(r['f']), S.stats()['return_status'], act

if __name__ == '__main__':
    xs = steady(U0, X0)
    y0 = U0 + list(xs)
    out = {}
    cop = lambda d: (d['Q1'] + d['Q2']) / (d['PTH1'] + d['PTH2'])
    for case in ['economic', 'cop']:
        ys, J, status, act = optimise(y0, case)
        d = dict(zip(NAMES, ys)); out[case] = {'y': d, 'J': J, 'status': status, 'active': act, 'COP': cop(d)}
    thesis = {'economic': {'Q1': 1044.2, 'Q2': 74.5, 'PTH1': 288.5, 'PTH2': 545.2, 'COP': 1.342, 'N': 1.0, 'XV1': 0.5, 'active': 'FCP3 upper'},
              'cop': {'Q1': 524.8, 'Q2': 89.8, 'PTH1': 134.0, 'PTH2': 243.3, 'COP': 1.629, 'active': 'N lower, XV1 upper, FCP3 upper'}}
    for case in ['economic', 'cop']:
        o = out[case]; t = thesis[case]
        print(f"== {case}: IPOPT {o['status']}, active bounds {o['active']} (thesis: {t['active']})")
        for k in ['N', 'XV1', 'FCP3', 'Q1', 'Q2', 'PTH1', 'PTH2', 'COP', 'TP1O', 'TP2O']:
            v = o['COP'] if k == 'COP' else o['y'][k]
            print(f"  {k:5s} ours {v:10.4g}   thesis {t.get(k, ''):>8}")
    json.dump(out, open('result.json', 'w'), indent=1)
