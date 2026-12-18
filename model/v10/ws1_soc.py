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
import sys, pathlib, functools, itertools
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
        idx = np.where(np.minimum(hi - val, val - lo) < 1e-5)[0]
        self.idx = idx
        nn = len(n.x)
        self.names = n.xname + n.gname
        self.active = [self.names[i] for i in idx if hi[i] > lo[i]]
        e = v[idx.tolist()]
        A = ca.Function('a', [x], [ca.jacobian(e, x)])(x0).sparse()
        k = self.k = nn - len(idx)
        sc = np.maximum(abs(x0), 1.)
        C = A.toarray() * sc
        C /= np.linalg.norm(C, axis=1)[:, None]
        Q = qr(C.T, mode='full')[0]
        Z = Q[:, -k:] * sc[:, None]
        pos = qr(Z.T / sc[None, :], pivoting=True)[2][:k]     # independent variables (scaled)
        self.u = [n.xname[i] for i in pos]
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
        """H = [rows selecting the measurements in fixed; k - len(fixed) combinations of the measurements cols],
        the combinations found by minimising L_avg (BFGS from the unconstrained optimum)."""
        S = self.sel(fixed)
        nf = self.k - len(fixed)
        if nf == 0: return S
        ids = [self.ynames.index(c) for c in cols]
        H0 = self.optimal(cols)[:, ids]
        # start: rows of the full optimum, projected away from the fixed rows' contribution
        q = np.linalg.qr(H0.T)[0][:, :nf].T

        def build(v): Hf = np.zeros((nf, len(self.ynames))); Hf[:, ids] = v.reshape(nf, len(ids)); return np.vstack([S, Hf])

        def obj(v):
            L = self.loss(build(v))['avg']
            return L if np.isfinite(L) else 1e12
        best = None
        for st in (q, H0[:nf], np.random.default_rng(7).normal(size=(nf, len(ids)))):
            r = minimize(obj, st.ravel(), method='BFGS', options=dict(maxiter=4000, gtol=1e-10))
            if best is None or r.fun < best.fun: best = r
        return build(best.x)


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
    print('active', L.active)
    fast = [y for y, g in zip(L.ynames, L.group) if g in ('fast', 'warm-end dT')]
    ana = [y for y, g in zip(L.ynames, L.group) if g == 'analyser']
    wr = [y for y, g in zip(L.ynames, L.group) if g == 'make-up ratio']
    ncomp = L.k - 4 if L.k > 4 else 0
    rows = []

    def add(tag, H, note):
        l_ = L.loss(H)
        rows.append(dict(structure=tag, note=note, L_avg=l_['avg'], L_worst=l_['worst'], L_avg_d_only=l_['avg_d'],
                         H=H, nonzero=[L.ynames[j] for j in np.where(np.abs(H).sum(0) > 1e-12)[0]]))
        print(f'{tag:55s} avg {l_["avg"]:9.3f} worst {l_["worst"]:9.3f} d-only {l_["avg_d"]:9.3f}')
    add('H over all measurements', L.optimal(), 'exact local method, every candidate')
    add('H over fast + warm-end dT (no composition measurement)', L.optimal(fast), 'composition moved through fast measurements only')
    # slow layer: the make-up ratios held (constant R) -> loop composition held; fast layer: optimal combination
    keepw = best_individual(L, wr, min(ncomp, len(wr)))[0][1] if wr and ncomp else []
    if keepw: add('constant make-up ratios ' + ','.join(keepw) + ' + H(fast)', L.structured(keepw, fast), 'constant R_kj (composition held)')
    keepa = best_individual(L, ana, min(ncomp, len(ana)))[0][1] if ana and ncomp else []
    if keepa: add('analysers ' + ','.join(keepa) + ' + H(fast)', L.structured(keepa, fast), 'GC compositions held')
    sp = [y for y in ('pr.Pl', 'lr.Pl', 'sr.Pl', 'pr.Pm', 'sr.Pm') if y in L.ynames]
    for keep in itertools.combinations(sp, min(3, ncomp)):
        if len(keep) < 1: break
        rest = best_individual(L, ana, min(ncomp, len(ana) + len(keep)), keep=list(keep))[0][1] if ncomp > len(keep) else list(keep)
        add('suction/inter-stage pressures ' + ','.join(rest) + ' + H(fast)', L.structured(rest, fast), 'pressures as composition CVs')
    warm = [y for y in L.ynames if y.endswith('dTwarm')]
    rest = best_individual(L, warm + ana, ncomp)[0][1] if ncomp else []
    if rest: add('warm-end dT / analysers ' + ','.join(rest) + ' + H(fast)', L.structured(rest, fast), 'warm-end dT as composition CVs')
    bi = best_individual(L, L.ynames, L.k)
    for b in bi[:3]:
        add('best individual set ' + ','.join(b[1]), L.sel(b[1]), 'single measurements, best found')
    out = dict(method=__doc__, command=f'cd model/v10 && python3 -I ws1_soc.py {tag}', tag=tag, J=r['J'], k=L.k, u=L.u, active=L.active,
               eig_Juu=L.eig, stationarity_max=float(np.abs(L.stationarity).max()), measurements=L.ynames,
               noise=L.noise, groups=L.group, y0=L.y0, Gy=L.Gy, F=L.F, Juu=L.Juu, rows=rows)
    save1(f'soc_{tag}', out)
    return out


if __name__ == '__main__':
    run(sys.argv[1] if len(sys.argv) > 1 else 'Bhold')
