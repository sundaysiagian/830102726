"""WS3: why a subsystem with its interfaces held at the mode I nominal is infeasible at a disturbed case.

For the subsystem that IPOPT reports infeasible, the constraints violated at its end point are listed, and the
subsystem is re-solved with the binding machine/exchanger limits released one at a time (motor, UA, superheat,
condenser), to find which limit makes the held interface values unreachable and by how much.
Run: cd model/v10 && OMP_NUM_THREADS=1 python3 -I ws3_diag.py feed+5 feed-5
"""
import sys, re, functools, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from basis import choose
choose("PR")
import numpy as np
from control import col
from ws3_core import Decomp, SUBS, save3, load3
from ws3_run import case_model, nominal, CASES
print = functools.partial(print, flush=True)

LIM = re.compile(r'(motor|\.UA|superheat|\.cond|Tng4)')


def sub_raw(D, s, z0, ybar, release=()):
    sol, ny, nr = D.sub_solver(s, 'fixed')
    S = D.sym[s]
    l, h = D.bounds()
    for nm in release:
        i = D.P.names.index(nm); l[i] = -1e20; h[i] = 1e20
    lx, hx, lg, hg = D.xbounds(s, l, h)
    yb = np.array([ybar[y] for y in D.Yk[s]])
    pv = np.r_[l[D.iP], yb, np.zeros(ny), 0.0, np.ones(ny)]
    x0 = D.x0of(s, z0); no = len(S['idx_own']); x0[no:no + ny] = yb
    r = sol(x0=x0, p=pv, lbx=lx, ubx=hx, lbg=np.r_[lg, np.zeros(ny)], ubg=np.r_[hg, np.zeros(ny)])
    st = sol.stats()['return_status']
    xs = col(r['x']); g = col(r['g'])[:nr]
    names = [D.gn[i] for i in S['rws']]
    vio = {names[j]: float(max(lg[j] - g[j], g[j] - hg[j])) for j in range(nr) if max(lg[j] - g[j], g[j] - hg[j]) > 1e-6}
    W = float(D.wfun(s)(xs, l[D.iP]))
    gv = dict(zip(names, g.tolist()))
    return st, W, vio, gv


def run(names):
    res = load3('diag') or {}
    y0 = load3('cases')['modeI']['ybar_opt']
    for name in names:
        m, r, p = case_model(name)
        D = Decomp(m)
        z = D.P.n.sol.copy()
        yn = nominal(y0, name)
        rec = {}
        for s in SUBS:
            st, Wk, vio, gv = sub_raw(D, s, z, yn)
            if st.startswith('Solve'): continue
            top = sorted(vio.items(), key=lambda kv: -kv[1])[:8]
            lims = [nm for nm in D.gn if LIM.search(nm) and D.gn.index(nm) in D.sym[s]['rws']]
            tries = {}
            for nm in lims:
                st2, W2, v2, g2 = sub_raw(D, s, z, yn, release=(nm,))
                if st2.startswith('Solve'):
                    i = D.P.names.index(nm); l, h = D.bounds()
                    tries[nm] = dict(status=st2, J=float(D.c * W2), value=g2[nm], bounds=[float(l[i]), float(h[i])],
                                     value_at_optimum=float(col(D.P.V(z))[i]))
                    print(f'  {name} {s}: released {nm}: {st2} J {D.c * W2:.2f} value {g2[nm]:.4f} bounds {l[i]:.4f} {h[i]:.4f}')
            rec[s] = dict(status=st, violated=top, feasible_when_released=tries)
            print(name, s, st, top[:4])
        res[name] = dict(nominal=yn, infeasible=rec)
        res['_method'] = __doc__
        save3('diag', res)




def dof(name='modeI'):
    """Degrees of freedom of each subsystem with its interfaces held, and its active inequalities there:
    DOF = own unknowns (incl. boundary-block copies) - rank of the equality Jacobian; if the active inequalities
    are at least as many as the DOF, the held interface values must lie on the set where those limits are met
    (a held value off that set is infeasible)."""
    import casadi as ca
    m, r, p = case_model(name)
    D = Decomp(m)
    z = D.P.n.sol.copy()
    l, h = D.bounds()
    a = D.P.nn
    out = {}
    for s in SUBS:
        S = D.sym[s]
        x = ca.vertcat(*S['own'], *S['dcp'])
        rws = S['rws']
        lg, hg = l[a:][rws], h[a:][rws]
        eq = np.where(np.abs(hg - lg) < 1e-12)[0]
        x0 = np.r_[z[S['idx_own']], z[S['dsrc']]]
        ycp = ca.vertcat(*S['ycp'])
        Jf = ca.Function('J', [x, ycp, ca.vertcat(*D.par)], [ca.jacobian(S['g'], x)])
        Jm = np.array(Jf(x0, z[S['iy']], l[D.iP]))
        rk = int(np.linalg.matrix_rank(Jm[eq], tol=1e-9 * max(1, np.abs(Jm[eq]).max())))
        gv = np.array(ca.Function('g', [x, ycp, ca.vertcat(*D.par)], [S['g']])(x0, z[S['iy']], l[D.iP])).ravel()
        ine = np.where(np.abs(hg - lg) >= 1e-12)[0]
        act = [D.gn[rws[j]] for j in ine if min(hg[j] - gv[j], gv[j] - lg[j]) < 1e-5]
        ix = S['idx_own'] + S['dsrc']
        actx = [D.xn[i] for i in ix if min(h[i] - z[i], z[i] - l[i]) < 1e-5 and h[i] > l[i]]
        out[s] = dict(unknowns=int(x.numel()), eq_rank=rk, dof=int(x.numel()) - rk, active_ineq=act, active_bounds=actx,
                      interfaces=D.Yk[s])
        print(s, out[s]['unknowns'], rk, out[s]['dof'], act, actx)
    res = load3('diag') or {}
    res['dof_' + name] = out
    save3('diag', res)
    return out


if __name__ == '__main__':
    if sys.argv[1:2] == ['dof']: dof(*(sys.argv[2:3] or ['modeI']))
    else: run(sys.argv[1:] or ['feed+5', 'feed-5'])
