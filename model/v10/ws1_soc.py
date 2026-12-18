"""Self-optimising control with the refrigerant composition free (WS1, 18 Dec 2026).

Exact local method (Alstad, Skogestad & Hori 2009, J. Process Control 19, 138-148; the machinery of control.Local):
at the case-B optimum of the composition-free plant (results/ws1/opt_<tag>.json), the NLP of ws1_core (compositions and
make-up weights as variables, the make-up balance as equations) is linearised on the active set. Free DOF k = number
of variables - number of active constraints (equalities, active inequalities and bounds, the disturbance variables
fixed by their bounds). Independent coordinates u: k variables chosen by pivoted QR on the null space of the active
Jacobian. With X = d(x)/d(u, d) from [A; E_u] X = [0, D; I, 0]:
    Juu = X_u' (Hessian of the Lagrangian) X_u,  Jud = X_u' (...) X_d,  Gy = dy/du,  F = dy/dd - Gy Juu^-1 Jud.
For a CV matrix H the loss with disturbances d = Wd d', noise n = Wn n' (|[d'; n']| <= 1 or unit normal):
    M = Juu^(1/2) (H Gy)^-1 H [F Wd, Wn],  L_avg = ||M||_F^2 / 2,  L_worst = sigma_max(M)^2 / 2    (USD/h)
(the same metrics as control.Local.designH). Disturbances and scales as control.Local: feed +-3 %, TswOut +-3 K (the
seawater range 3 / 6 / 9 C, PLAN 0), feed temperature +-2 K, feed N2 +-0.002. Noise at benchmark level
(Verheyleweghen & Jaeschke, as soc_region: 1 K temperature, 0.2 bar low side, 1 bar high side, 1 % flow); composition
analysers 0.002 mole fraction and make-up flow ratios 1 % of each make-up flow [ASUMSI].
Every CV set is evaluated on the same linear model; losses are >= 0 by construction (Juu positive definite checked).
    python3 -I ws1_soc.py Bhold|B         -> results/ws1/soc_<tag>.json
"""
import sys, pathlib, functools, itertools, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ws1_core import *
from scipy.linalg import qr, sqrtm
from scipy.sparse import csc_matrix, vstack as stack
from scipy.sparse.linalg import splu
from scipy.optimize import minimize
print = functools.partial(print, flush=True)
DS = np.array([.03 * FN, 3., 2., .002])
FAST = ['Tng1', 'Tng2', 'Tng3', 'pr.Pm', 'pr.Pl', 'lr.Ph', 'lr.Pl', 'sr.Ph', 'sr.Pm', 'sr.Pl', 'F.pr1', 'F.pr2', 'F.lr',
        'F.sr', 'PR.Tmix', 'LR.T2', 'SR1.T2']


def col(v): return np.asarray(v).ravel()


def measurements(m, y0vals=None):
    """Candidate measurements: name -> (expression, benchmark noise, group)."""
    n = m.nlp
    xv = lambda k: n.x[n.xname.index(k)]
    out = {}
    for k in FAST:
        v = float(n.sol[n.xname.index(k)])
        out[k] = (xv(k), 1. if 'T' in k else .01 * abs(v) if k.startswith('F.') else .2 if k.endswith('.Pl') else 1., 'fast')
    for sid, s in m.sec.items():   # warm-end temperature difference of each section (two temperatures: 1.41 K)
        out[f'{sid}.dTwarm'] = (s['Thi'] - m.cold[s['cold']]['Tout'], np.sqrt(2.), 'warm-end dT')
    for c in LOOPS:
        for i in range(4):
            k = f'{c}.z{i}'
            if k in n.xname and n.ubx[n.xname.index(k)] > n.lbx[n.xname.index(k)]:
                out[f'{c}.x{COMP[i]}'] = (xv(k), 0.002, 'analyser')
        for nm, v in getattr(m, 'wvar', {}).get(c, {}).items():
            k = n.xname.index(v.name())
            if n.ubx[k] > n.lbx[k] and n.sol[k] > 1e-6:
                out[f'{c}.w.{nm}'] = (v, max(0.01 * float(n.sol[k]), 1e-4), 'make-up ratio')
    return out


class LocalW:
    def __init__(self, m, ymap):
        n = self.n = m.nlp
        self.m = m
        x = ca.vertcat(*n.x); g = ca.vertcat(*n.g)
        v = ca.vertcat(x, g)
        lo = np.r_[n.lbx, n.lbg]; hi = np.r_[n.ubx, n.ubg]
        x0 = np.asarray(n.sol, float)
        val = col(ca.Function('v', [x], [v])(x0))
        # active: equalities, fixed variables and every inequality or bound within 1e-5 of its limit, except the phase
        # compositions x_i, y_i of a trace component inside a two-phase block (near zero, set by the equalities)
        S = ca.nlpsol('sl', 'ipopt', {'x': x, 'f': n.f, 'g': g},
                      {'ipopt.print_level': 0, 'print_time': False, 'ipopt.tol': 1e-10, 'ipopt.sb': 'yes', 'ipopt.max_iter': 300,
                       'ipopt.bound_relax_factor': 1e-10, 'ipopt.mu_strategy': 'adaptive', 'ipopt.bound_push': 1e-9,
                       'ipopt.bound_frac': 1e-9, 'ipopt.warm_start_init_point': 'yes'})
        sol = S(x0=x0, lbx=n.lbx, ubx=n.ubx, lbg=n.lbg, ubg=n.ubg)
        self.resolve_status = S.stats()['return_status']
        lam = np.abs(np.r_[col(sol['lam_x']), col(sol['lam_g'])])
        self.names = n.xname + n.gname
        near = np.minimum(hi - val, val - lo) < 1e-5
        trace = np.array([bool(re.search(r'\.(x|y)\d$', nm)) for nm in self.names])
        idx = np.where((hi == lo) | (near & ~trace))[0]
        self.weak = list(np.where(near & trace & (hi > lo))[0])
        nn = len(n.x)
        # drop linearly dependent active rows (a weight at zero and the composition floor it implies, ...):
        # rank-revealing QR on the scaled Jacobian, equalities and fixed variables first
        e = v[idx.tolist()]
        A = ca.Function('a', [x], [ca.jacobian(e, x)])(x0).sparse().toarray()
        sc0 = np.maximum(abs(x0), 1.)
        As = A * sc0; As /= np.maximum(np.linalg.norm(As, axis=1), 1e-300)[:, None]
        order = np.argsort([0 if hi[i] == lo[i] else 1 for i in idx], kind='stable')
        keep = []
        Q = np.zeros((nn, 0))
        for j in order:
            r = As[j] - Q @ (Q.T @ As[j])
            nr = np.linalg.norm(r)
            if nr > 1e-8:
                keep.append(j); Q = np.c_[Q, r / nr]
        keep = sorted(keep)
        self.dropped = [self.names[idx[j]] for j in range(len(idx)) if j not in keep]
        self.weak = [self.names[i] for i in self.weak]
        idx = idx[keep]
        self.idx = idx
        self.active = [self.names[i] for i in idx if hi[i] > lo[i]]
        e = v[idx.tolist()]
        A = csc_matrix(A[keep])
        k = self.k = nn - len(idx)
        sc = np.maximum(abs(x0), 1.)
        C = A.toarray() * sc
        C /= np.linalg.norm(C, axis=1)[:, None]
        Q = qr(C.T, mode='full')[0]
        Z = Q[:, -k:] * sc[:, None]
        pos = qr(Z.T / sc[None, :], pivoting=True)[2][:k]     # independent variables (scaled)
        self.u = [n.xname[i] for i in pos]
        zr = [i for i, nm in enumerate(n.xname) if re.match(r'(pr|lr|sr)\.z\d$', nm)]
        sv = np.linalg.svd(Z[zr], compute_uv=False)
        self.ncomp = int((sv > 1e-6 * sv.max()).sum()) if len(sv) else 0     # free composition directions
        E = np.zeros((k, nn)); E[range(k), pos] = 1
        B = stack([A, csc_matrix(E)], format='csc')
        lu = splu(B)
        dids = [n.xname.index(d) for d in DVS]
        b = np.zeros((nn, k + 4)); b[-k:, :k] = np.eye(k)
        il = list(idx)
        for j, h in enumerate(dids): b[il.index(h), k + j] = DS[j]
        X = lu.solve(b)
        f = n.f * 1000
        grad = col(ca.Function('gr', [x], [ca.gradient(f, x)])(x0))
        lam = lu.solve(-grad, trans='T')
        self.stationarity = lam[-k:]
        Hx = ca.Function('h', [x], [ca.hessian(f + ca.dot(ca.DM(lam[:-k]), e), x)[0]])(x0)
        R = X.T @ (csc_matrix(Hx) @ X)
        Juu = R[:k, :k]; Juu = (Juu + Juu.T) / 2
        self.Juu, self.Jud = Juu, R[:k, k:]
        self.eig = np.linalg.eigvalsh(Juu)
        self.ynames = list(ymap)
        Y = ca.vertcat(*[ymap[i][0] for i in self.ynames])
        DY = ca.Function('dy', [x], [ca.jacobian(Y, x)])(x0).sparse()
        Gfull = DY @ X
        self.Gy = Gfull[:, :k]
        self.Gyd = Gfull[:, k:]
        self.F = self.Gyd - self.Gy @ np.linalg.solve(Juu, self.Jud)
        self.noise = np.array([ymap[i][1] for i in self.ynames])
        self.group = [ymap[i][2] for i in self.ynames]
        self.y0 = col(ca.Function('y', [x], [Y])(x0))
        self.Js = np.real(sqrtm(Juu))

    def loss(self, H):
        H = np.atleast_2d(H)
        G = H @ self.Gy
        if np.linalg.cond(G) > 1e10: return dict(avg=np.inf, worst=np.inf)
        Yt = np.hstack([self.F, np.diag(self.noise)])
        M = self.Js @ np.linalg.solve(G, H @ Yt)
        s = np.linalg.svd(M, compute_uv=False)
        return dict(avg=float((s ** 2).sum() / 2), worst=float(s[0] ** 2 / 2), avg_d=float(np.sum((self.Js @ np.linalg.solve(G, H @ self.F)) ** 2) / 2))

    def sel(self, names):
        S = np.zeros((len(names), len(self.ynames)))
        for r, nm in enumerate(names): S[r, self.ynames.index(nm)] = 1
        return S

    def optimal(self, cols=None):
        """Exact local H over the measurement subset cols (all if None)."""
        ids = list(range(len(self.ynames))) if cols is None else [self.ynames.index(c) for c in cols]
        Gy, F, Wn = self.Gy[ids], self.F[ids], np.diag(self.noise[ids])
        Yt = np.hstack([F, Wn])
        A = Yt @ Yt.T
        Hs = np.linalg.solve(A, Gy).T
        H = np.zeros((self.k, len(self.ynames))); H[:, ids] = Hs
        return H

    def structured(self, fixed, cols):
        """H = [selection of the measurements in fixed (slow layer); combination of the measurements cols for the
        remaining k - len(fixed) DOF (fast layer)], the fast rows by the exact local method on the reduced problem with
        the slow CVs closed: u = A delta + N v (delta = [d', n'] scaled), v* = K delta, the fast-layer measurements
        y_f = G_v v + G_delta delta, Y~ = G_v K + G_delta, H_f' = (Y~ Y~')^-1 G_v (Alstad et al. 2009 eq. for H)."""
        S = self.sel(fixed)
        nf = self.k - len(fixed)
        if nf == 0: return S
        nd = self.F.shape[1]; ny = len(self.ynames)
        Wn = np.diag(self.noise)
        SG = S @ self.Gy
        Pp = np.linalg.pinv(SG)
        N = np.linalg.svd(SG)[2][len(fixed):].T if len(fixed) else np.eye(self.k)
        Ad = -Pp @ np.hstack([S @ self.Gyd, S @ Wn])                     # u response to delta with the slow CVs closed
        Ud = np.hstack([-np.linalg.solve(self.Juu, self.Jud), np.zeros((self.k, ny))])
        K = -np.linalg.solve(N.T @ self.Juu @ N, N.T @ self.Juu @ (Ad - Ud))
        ids = [self.ynames.index(c) for c in cols]
        Gv = self.Gy[ids] @ N
        Gdel = self.Gy[ids] @ Ad + np.hstack([self.Gyd[ids], Wn[ids]])
        Yt = Gv @ K + Gdel
        Hf = np.linalg.solve(Yt @ Yt.T + 1e-12 * np.eye(len(ids)), Gv).T
        Hfull = np.zeros((nf, ny)); Hfull[:, ids] = Hf
        return np.vstack([S, Hfull])


def best_individual(L, cand, k, keep=()):
    """Best set of k individual measurements from cand (containing keep), by L_avg; exhaustive if small, else greedy
    plus one-swap refinement."""
    cand = [c for c in cand if c not in keep]
    need = k - len(keep)
    from math import comb
    if comb(len(cand), need) <= 20000:
        rows = []
        for s in itertools.combinations(cand, need):
            l_ = L.loss(L.sel(list(keep) + list(s)))
            if np.isfinite(l_['avg']): rows.append((l_['avg'], list(keep) + list(s), l_))
        rows.sort(key=lambda t: t[0])
        return rows[:10]
    cur = list(keep)
    while len(cur) < k:
        tr = []
        for c in cand:
            if c in cur: continue
            S = L.sel(cur + [c])
            # partial loss proxy: smallest singular value of the selected Gy rows scaled by noise
            G = (S @ L.Gy) / L.noise[[L.ynames.index(z) for z in cur + [c]]][:, None]
            tr.append((-np.linalg.svd(G, compute_uv=False)[-1], c))
        tr.sort(); cur.append(tr[0][1])
    best = (L.loss(L.sel(cur))['avg'], cur)
    improved = True
    while improved:
        improved = False
        for i in range(len(keep), k):
            for c in cand:
                if c in best[1]: continue
                t = list(best[1]); t[i] = c
                l_ = L.loss(L.sel(t))['avg']
                if l_ < best[0] - 1e-9: best = (l_, t); improved = True
    return [(best[0], best[1], L.loss(L.sel(best[1])))]


def at_optimum(spec, opt_file):
    """Rebuild the composition-free model at the stored optimum (trust region wide, regime of the optimum)."""
    o = json.loads((OUT / opt_file).read_text())['optimum']
    p = deepcopy(P0)
    for c in LOOPS: p[c] = dict(p[c], z=o['z'][c], **o['P'][c])
    p['Tng'] = list(o['Tng'])
    m, r = solve_stage(p, spec, o['extra'], dz=0.1, w0=o['w'])
    assert r.get('ok') and r.get('valid'), r
    return m, r, o


def run(tag='Bhold'):
    spec = Spec(tag[0], 'hold' if tag.endswith('hold') or tag == 'A' else 'steady')
    m, r, o = at_optimum(spec, f'opt_{tag}.json')
    print('rebuilt optimum J', r['J'], 'stored', o['J'])
    ymap = measurements(m)
    L = LocalW(m, ymap)
    print('k', L.k, 'u', L.u, 'eig Juu', L.eig, 'stationarity', np.abs(L.stationarity).max())
    print('active', L.active, 'dropped as dependent', L.dropped, 'resolve', L.resolve_status, 'weakly active (no multiplier)', len(L.weak))
    fast = [y for y, g in zip(L.ynames, L.group) if g in ('fast', 'warm-end dT')]
    ana = [y for y, g in zip(L.ynames, L.group) if g == 'analyser']
    wr = [y for y, g in zip(L.ynames, L.group) if g == 'make-up ratio']
    nc = L.ncomp
    print('free composition directions', nc, 'fast', L.k - nc)
    rows = []

    def add(tag, H, note):
        l_ = L.loss(H)
        G = H @ L.Gy
        per = {d_: float(np.sum((L.Js @ np.linalg.solve(G, H @ L.F[:, [j]])) ** 2) / 2) for j, d_ in enumerate(DVS)}
        rows.append(dict(structure=tag, note=note, L_avg=l_['avg'], L_worst=l_['worst'], L_avg_d_only=l_['avg_d'], L_per_disturbance=per,
                         H=H, nonzero=[L.ynames[j] for j in np.where(np.abs(H).sum(0) > 1e-12)[0]]))
        print(f'{tag:70s} avg {l_["avg"]:10.3f} worst {l_["worst"]:10.3f} d-only {l_["avg_d"]:9.3f}', {k: round(v, 2) for k, v in per.items()})

    def best_slow(cands, tag, note, extra=()):
        """Slow layer: nc individual composition CVs from cands (exhaustive), fast layer: optimal combination of the
        fast measurements for the remaining DOF."""
        best = None
        for s_ in itertools.combinations(cands, nc - len(extra)):
            S = list(extra) + list(s_)
            G = L.sel(S) @ L.Gy
            if np.linalg.matrix_rank(G, tol=1e-9 * max(1, np.abs(G).max())) < len(S): continue
            H = L.structured(S, fast)
            l_ = L.loss(H)['avg']
            if best is None or l_ < best[0]: best = (l_, S, H)
        if best: add(tag + ' [' + ', '.join(best[1]) + '] + H(fast)', best[2], note)
    add('H over all measurements (exact local method)', L.optimal(), 'every candidate measurement combined')
    add('H over fast + warm-end dT only', L.optimal(fast), 'no composition measurement')
    if nc:
        best_slow(wr, 'constant make-up ratios', 'ratio setpoints R_kj held: loop composition held at x*(0)')
        best_slow(ana, 'analyser compositions', 'GC mole fractions held')
        prs = [y for y in ('pr.Pl', 'pr.Pm', 'lr.Ph', 'sr.Pm') if y in L.ynames]
        best_slow(prs + ana, 'pressures and analysers', 'pressures as composition CVs where they qualify')
        warm = [y for y in L.ynames if y.endswith('dTwarm')]
        best_slow(warm + ana, 'warm-end dT and analysers', 'warm-end dT as composition CVs where they qualify')
    # best set of k single measurements (exhaustive over candidates with a nonzero gain row)
    cand = [y for y in L.ynames if np.abs(L.Gy[L.ynames.index(y)]).max() > 1e-12]
    from math import comb
    print('individual sets', comb(len(cand), L.k))
    best = []
    Yt = np.hstack([L.F, np.diag(L.noise)])
    for s_ in itertools.combinations(range(len(L.ynames)), L.k):
        if any(L.ynames[j] not in cand for j in s_): continue
        G = L.Gy[list(s_)]
        try: M = L.Js @ np.linalg.solve(G, Yt[list(s_)])
        except np.linalg.LinAlgError: continue
        v = float((M ** 2).sum() / 2)
        if np.isfinite(v):
            best.append((v, s_)); best.sort(key=lambda t: t[0]); best = best[:5]
    for v, s_ in best[:3]:
        add('best individual set [' + ', '.join(L.ynames[j] for j in s_) + ']', L.sel([L.ynames[j] for j in s_]), 'single measurements')
    out = dict(method=__doc__, command=f'cd model/v10 && python3 -I ws1_soc.py {tag}', tag=tag, J=r['J'], k=L.k, u=L.u,
               free_composition_directions=nc, free_fast=L.k - nc, active=L.active,
               dependent_dropped=L.dropped, weakly_active_without_multiplier=L.weak,
               eig_Juu=L.eig, stationarity_max=float(np.abs(L.stationarity).max()), measurements=L.ynames,
               noise=L.noise, groups=L.group, y0=L.y0, Gy=L.Gy, F=L.F, Juu=L.Juu, rows=rows)
    save1(f'soc_{tag}', out)
    return out


if __name__ == '__main__':
    run(sys.argv[1] if len(sys.argv) > 1 else 'Bhold')
