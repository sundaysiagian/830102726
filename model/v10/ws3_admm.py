"""WS3 step 3: price-coordinated decomposition of the v10 plant optimum (consensus ADMM).

Each loop subsystem k (PR, LR, SR, ratio control included) has its own copy y_k of the interface variables it
touches. Iteration j:
  1. subsystem solves, independent of each other given (ybar, lam):
       min_k  J_k(x_k, y_k) + lam_k'(y_k - ybar)/s + rho/2 |(y_k - ybar)/s|^2    s.t. subsystem k's constraints
  2. coordinator: ybar = mean over the users of each interface of (y_k + s lam_k/rho), projected on its bounds
  3. price update: lam_k += rho (y_k - ybar)/s      (prices in kUSD/h per scaled unit; USD/h per unit = -1000 lam/s)
  4. every few iterations, primal recovery: subsystems solved with y_k = ybar held (a consistent plant point),
     J_fix(ybar) >= J* by construction; reported gap J_fix - J*.
rho adapts by residual balancing (Boyd et al. 2011, Sec. 3.4.1). Converged when the copies agree to
1e-4 (scaled units) and J_fix - J* < 0.01 USD/h.
Run: cd model/v10 && OMP_NUM_THREADS=1 python3 -I ws3_run.py admm <case>
"""
import time, functools
import numpy as np
from control import col
from study import ACCEPT
import ws3_core as W
from ws3_core import Decomp, SUBS, Y, save3, load3
from ws3_run import case_model, nominal, ybar_of, SC, separate
print = functools.partial(print, flush=True)

MAXIT = 120


def run(name, rho=0.5, lam0='modeI'):
    t0 = time.time()
    m, r, p = case_model(name)
    D = Decomp(m)
    z = D.P.n.sol.copy()
    ystar = ybar_of(D, z)
    zc, oc = D.central(z)          # centralised optimum with copies: target cost and KKT prices
    Jstar = r['J']
    print(name, 'J*', Jstar, 'central with copies', oc['J'], oc['status'])
    base = load3('admm_modeI') if name != 'modeI' else None
    cs = load3('cases') or {}
    y0 = cs.get('modeI', {}).get('ybar_opt', ystar)
    if name == 'modeI':
        ybar = dict(ystar)            # start at the optimum's interfaces, prices at zero (cold prices)
        lam = {s: np.zeros(len(D.Yk[s])) for s in SUBS}
        start = 'ybar = optimum interfaces, prices zero'
    else:
        ybar = nominal(y0, name)
        pr = base['central_prices'] if base else {}
        lam = {s: np.array([-pr.get(f'{s}:{y}', 0.0) * SC[y] / 1000 for y in D.Yk[s]]) for s in SUBS}
        start = 'ybar = mode I interfaces (flows at the mode I feed ratio), prices = mode I KKT prices'
    sc = {s: np.array([SC[y] for y in D.Yk[s]]) for s in SUBS}
    l, h = D.bounds()
    lo = {y: l[i] for y, i in zip(Y, D.iY)}; hi = {y: h[i] for y, i in zip(Y, D.iY)}
    xk = {s: D.x0of(s, z) for s in SUBS}
    hist = []
    rho_k = rho
    yk = {}
    for it in range(1, MAXIT + 1):
        Jk = {}
        for s in SUBS:
            sol, ny, nr = D.sub_solver(s, 'admm')
            lx, hx, lg, hg = D.xbounds(s, l, h)
            yb = np.array([ybar[y] for y in D.Yk[s]])
            pv = np.r_[l[D.iP], yb, lam[s], rho_k, sc[s]]
            rr = sol(x0=xk[s], p=pv, lbx=lx, ubx=hx, lbg=lg, ubg=hg)
            st = sol.stats()['return_status']
            if st not in ACCEPT: print('   ', s, st)
            xs = col(rr['x']); xk[s] = xs
            no = len(D.sym[s]['idx_own'])
            yk[s] = dict(zip(D.Yk[s], xs[no:no + ny]))
            Jk[s] = float(D.c * float(D.wfun(s)(xs, l[D.iP])))
        old = dict(ybar)
        for y in Y:
            us = D.used_by[y]
            v = np.mean([yk[s][y] + SC[y] * lam[s][D.Yk[s].index(y)] / rho_k for s in us])
            ybar[y] = float(min(max(v, lo[y]), hi[y]))
        rp, dp = 0.0, 0.0
        for s in SUBS:
            e = np.array([(yk[s][y] - ybar[y]) / SC[y] for y in D.Yk[s]])
            lam[s] = lam[s] + rho_k * e
            rp = max(rp, float(np.max(np.abs(e))))
        dp = rho_k * max(abs(ybar[y] - old[y]) / SC[y] for y in Y)
        rec = dict(it=it, rho=rho_k, primal_res=rp, dual_res=dp, J_sum_copies=sum(Jk.values()), Jk=Jk, ybar=dict(ybar),
                   prices={f'{s}:{y}': float(-1000 * lam[s][j] / SC[y]) for s in SUBS for j, y in enumerate(D.Yk[s])})
        if it % 3 == 0 or rp < 1e-4 or it == MAXIT:
            a, _ = separate(D, z, ybar)
            rec['J_fix'] = a['J_sep']; rec['fix_ok'] = a['ok']
            rec['gap_fix'] = a['J_sep'] - Jstar if a['ok'] else None
        hist.append(rec)
        print(f"{it:3d} rho {rho_k:.3g} r {rp:.2e} s {dp:.2e} Jsum {rec['J_sum_copies']:.3f} "
              f"Jfix {rec.get('J_fix') if rec.get('J_fix') is None else round(rec['J_fix'], 3)} "
              f"dY {max(abs(ybar[y] - ystar[y]) / SC[y] for y in Y):.2e}")
        if rp < 1e-4 and rec.get('gap_fix') is not None and abs(rec['gap_fix']) < 0.01: break
        if it % 2 == 0:
            if rp > 10 * dp: rho_k *= 2
            elif dp > 10 * rp: rho_k /= 2
        out = dict(case=name, method=__doc__, start=start, J_star=Jstar, J_central_copies=oc['J'],
                   central_status=oc['status'], central_prices=oc['prices'], ybar_star=ystar, history=hist,
                   command=f'cd model/v10 && OMP_NUM_THREADS=1 python3 -I ws3_run.py admm {name}')
        save3(f'admm_{name}', out)
    out.update(converged=bool(hist[-1]['primal_res'] < 1e-4 and abs(hist[-1].get('gap_fix') or 1) < 0.01),
               iterations=len(hist), seconds=round(time.time() - t0, 1), final=hist[-1])
    save3(f'admm_{name}', out)
    print('done', name, out['converged'], out['iterations'], out['seconds'])
    return out
