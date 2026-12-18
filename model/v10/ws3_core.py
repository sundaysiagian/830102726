"""Plant cost as a sum of subsystem costs on model v10 (WS3, 18 Dec 2026).

Pak Risvan's rule (4 Dec): the costs of two systems may be added only if, once the interface values are given,
the second system's variables do not enter the first; otherwise the merged subsystem gets its own cost function.
8 Dec: each ratio control belongs to the loop subsystem it feeds (FF-1 -> LR, FF-2 -> SR, FF-3 -> PR).

Method (everything on the v10 NLP solved at the case's own optimum, Peng-Robinson):
  1. Incidence graph of the v10 equations (variables x, constraints g, Jacobian sparsity). The interface set
     Y = {Tng2, Tng3, F.lr, F.sr, lr.Ph, sr.Ph} plus the state blocks fully set by Y (the LR / SR refrigerant
     and NG states at the section boundaries 2 and 3) is removed; the remaining graph falls into exactly three
     connected components, the PR, LR and SR loop subsystems. With Y given, no variable of one subsystem enters
     a constraint or the cost of another: the plant problem separates, and J = sum_k J_k holds exactly because
     J is linear in the shaft powers (plant.costs: J = c W, c = 130.59 USD/h per MW).
  2. Each subsystem k gets its own NLP: its component's variables, its own copy y_k of the interface variables it
     touches and its own copy of the boundary state blocks it uses, its constraints, cost J_k = c W_k.
  3. Coupled problem with copies: min sum_k J_k s.t. every subsystem's constraints and y_k = ybar (interface
     consistency). It is the v10 plant problem written with copies; its KKT multipliers on y_k = ybar are the
     interface prices (USD/h per unit). Separate problem: subsystem k alone with y_k = ybar held at a nominal ybar.
  4. Price coordination (ADMM, augmented Lagrangian decomposition): subsystems solve J_k + lam_k'(y_k - ybar)
     + rho/2 |(y_k - ybar)/s|^2 in turn (independent given ybar, lam), ybar = average of (y_k + lam_k s^2/rho),
     lam_k += rho (y_k - ybar)/s^2, until the copies agree.
"""
import sys, pathlib, json, time, functools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
import casadi as ca
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from basis import choose, ROOT
import plant
from control import Program, col
from study import ACCEPT, DVS
print = functools.partial(print, flush=True)

OUT = ROOT / 'results' / 'ws3'
OUT.mkdir(parents=True, exist_ok=True)

SUBS = ('PR', 'LR', 'SR')
FF = {'PR': 'FF-3', 'LR': 'FF-1', 'SR': 'FF-2'}            # ratio control of each loop (8 Dec)
Y = ['Tng2', 'Tng3', 'F.lr', 'F.sr', 'lr.Ph', 'sr.Ph']     # primary interface variables
DBLK = ['ng.b2', 'lr.b2', 'sr.b2', 'ng.b3', 'sr.b3']       # boundary state blocks set by Y
SEED = {'PR': ['PR1.T2', 'pr.Pm', 'F.pr1'], 'LR': ['LR.T2', 'lr.Pl'], 'SR': ['SR1.T2', 'sr.Pm', 'Tng4']}
WK = {'PR': ['PR1', 'PR2'], 'LR': ['LR'], 'SR': ['SR1', 'SR2']}
UNIT = {'Tng2': 'K', 'Tng3': 'K', 'F.lr': 'mol/s', 'F.sr': 'mol/s', 'lr.Ph': 'bar', 'sr.Ph': 'bar'}
# per-unit cost of shaft power (USD/h per MW): J is linear in W with no constant term
C_MW = plant.costs(1.0, 0.0, np.zeros(4))['I']

OPTS = {'ipopt.print_level': 0, 'print_time': False, 'ipopt.max_iter': 800, 'ipopt.tol': 1e-9, 'ipopt.sb': 'yes',
        'ipopt.bound_relax_factor': 1e-10, 'ipopt.mu_strategy': 'adaptive', 'ipopt.bound_push': 1e-8,
        'ipopt.bound_frac': 1e-8}


def blk(x):
    parts = x.split('.')
    return '.'.join(parts[:2]) if len(parts) > 2 else x


def save3(name, obj):
    def scalar(x):
        if isinstance(x, (np.ndarray, np.generic)): return x.tolist()
        raise TypeError(type(x))
    tmp = OUT / f'.{name}.json.tmp'
    tmp.write_text(json.dumps(obj, indent=1, default=scalar, allow_nan=False) + '\n')
    tmp.replace(OUT / f'{name}.json')


def load3(name):
    f = OUT / f'{name}.json'
    return json.loads(f.read_text()) if f.exists() else None


def structure(P, Yset=None, dblk=None):
    """Connected components of the v10 incidence graph with the interface (and the parameters) removed.
    Returns the component of every variable (-1 = removed) and a label per component."""
    n = P.n
    xn, gn = n.xname, n.gname
    Yset = Y if Yset is None else Yset
    dblk = DBLK if dblk is None else dblk
    S = ca.jacobian(P.g, P.x).sparsity()
    r, c = S.get_triplet()
    r, c = np.asarray(r), np.asarray(c)
    nx, ng = len(xn), len(gn)
    rem = np.array([(x in DVS) or (x in Yset) or (blk(x) in dblk) for x in xn])
    keep = ~rem[c]
    A = coo_matrix((np.ones(int(keep.sum())), (c[keep], r[keep] + nx)), shape=(nx + ng, nx + ng))
    k, lab = connected_components(A, directed=False)
    comp = np.where(rem, -1, lab[:nx])
    names = {}
    for s, seeds in SEED.items():
        for q in seeds:
            if q in xn and not rem[xn.index(q)]: names.setdefault(int(comp[xn.index(q)]), set()).add(s)
    sizes = {int(g): int((comp == g).sum()) for g in set(comp.tolist()) if g >= 0}
    groups = {g: '+'.join(sorted(names.get(g, {'none'}))) for g in sizes}
    return dict(comp=comp, groups=groups, sizes=sizes, rows=r, cols=c, removed=rem)


class Decomp:
    """The three loop subsystems of a solved v10 model and the problems built on them."""

    def __init__(self, m, d=(0, 0, 0, 0)):
        self.m = m
        self.P = P = Program(m)
        self.d = d
        n = P.n
        self.xn, self.gn = xn, gn = n.xname, n.gname
        st = structure(P)
        comp, groups = st['comp'], st['groups']
        assert sorted(groups.values()) == sorted(SUBS), groups
        self.groups = groups
        owner = {g: s for g, s in groups.items()}
        self.var_of = {s: [i for i, x in enumerate(xn) if comp[i] >= 0 and owner[int(comp[i])] == s] for s in SUBS}
        rows, cols = st['rows'], st['cols']
        rowvars = {}
        for a, b in zip(rows, cols): rowvars.setdefault(int(a), set()).add(int(b))
        self.iY = [xn.index(y) for y in Y]
        self.iP = [xn.index(q) for q in DVS]
        dvars = {b: [i for i, x in enumerate(xn) if blk(x) == b] for b in DBLK}
        dof = {i: b for b, v in dvars.items() for i in v}
        sub_of_var = {i: s for s, v in self.var_of.items() for i in v}
        self.rows = {s: [] for s in SUBS}
        self.drows = {b: [] for b in DBLK}
        other = []
        for i in range(len(gn)):
            vs = rowvars.get(i, set())
            ss = {sub_of_var[j] for j in vs if j in sub_of_var}
            assert len(ss) <= 1, (gn[i], ss)
            if ss: self.rows[ss.pop()].append(i); continue
            bs = {dof[j] for j in vs if j in dof}
            assert len(bs) == 1, (gn[i], bs)
            self.drows[bs.pop()].append(i)
        self.dvars = dvars
        # square check: each boundary block is determined by Y (as many equations as unknowns)
        self.dsquare = {b: (len(dvars[b]), len(self.drows[b])) for b in DBLK}
        # which interface variables and which boundary blocks each subsystem touches
        self.Yk, self.Dk = {}, {}
        for s in SUBS:
            vs = set().union(*[rowvars.get(i, set()) for i in self.rows[s]])
            We = ca.vertcat(*[m.W[w] for w in WK[s]])
            vs |= {xn.index(v.name()) for v in ca.symvar(We)}
            Db = sorted({dof[j] for j in vs if j in dof})
            for b in Db: vs |= set().union(*[rowvars.get(i, set()) for i in self.drows[b]])
            self.Dk[s] = Db
            self.Yk[s] = [y for y, i in zip(Y, self.iY) if i in vs]
        self.used_by = {y: [s for s in SUBS if y in self.Yk[s]] for y in Y}
        self.c = C_MW
        self._build()

    # ------------------------------------------------------------------ expressions with copies
    def _build(self):
        P, m, xn = self.P, self.m, self.xn
        X = P.n.x
        g = P.g
        self.sym = {}
        for s in SUBS:
            ycp = [ca.SX.sym(f'{s}:{y}') for y in self.Yk[s]]
            dsrc = [i for b in self.Dk[s] for i in self.dvars[b]]
            dcp = [ca.SX.sym(f'{s}:{xn[i]}') for i in dsrc]
            old = [X[xn.index(y)] for y in self.Yk[s]] + [X[i] for i in dsrc]
            new = ycp + dcp
            rws = self.rows[s] + [i for b in self.Dk[s] for i in self.drows[b]]
            gk = ca.substitute(ca.vertcat(*[g[i] for i in rws]), ca.vertcat(*old), ca.vertcat(*new))
            Wk = ca.substitute(sum(m.W[w] for w in WK[s]) / 1e6, ca.vertcat(*old), ca.vertcat(*new))
            own = [X[i] for i in self.var_of[s]]
            idx_own = list(self.var_of[s])
            self.sym[s] = dict(ycp=ycp, dcp=dcp, dsrc=dsrc, rws=rws, g=gk, W=Wk, own=own, idx_own=idx_own,
                               iy=[xn.index(y) for y in self.Yk[s]])
        self.par = [X[i] for i in self.iP]

    def bounds(self, d=None):
        l, h = self.P.bounds(self.d if d is None else d)
        return l, h

    def xbounds(self, s, l, h):
        S = self.sym[s]; a = self.P.nn
        idx = S['idx_own'] + S['iy'] + S['dsrc']
        return l[idx], h[idx], l[a:][S['rws']], h[a:][S['rws']]

    def x0of(self, s, z):
        S = self.sym[s]
        return np.r_[z[S['idx_own']], z[S['iy']], z[S['dsrc']]]

    # ------------------------------------------------------------------ subsystem solvers
    def sub_solver(self, s, kind):
        key = (s, kind)
        if not hasattr(self, '_solv'): self._solv = {}
        if key in self._solv: return self._solv[key]
        S = self.sym[s]
        x = ca.vertcat(*S['own'], *S['ycp'], *S['dcp'])
        ny = len(S['ycp'])
        ybar = ca.SX.sym('ybar', ny); lam = ca.SX.sym('lam', ny); rho = ca.SX.sym('rho'); sc = ca.SX.sym('sc', ny)
        y = ca.vertcat(*S['ycp'])
        f = self.c * S['W'] / 1000                                     # kUSD/h
        p = ca.vertcat(*self.par, ybar, lam, rho, sc)
        if kind == 'fixed':   # interface held: y_k = ybar (consistency constraint, its multiplier = price)
            gg = ca.vertcat(S['g'], y - ybar)
        else:                 # ADMM subproblem
            e = (y - ybar) / sc
            f = f + ca.dot(lam, e) + rho / 2 * ca.dot(e, e)
            gg = S['g']
        sol = ca.nlpsol(f'{s}_{kind}', 'ipopt', {'x': x, 'p': p, 'f': f, 'g': gg}, OPTS)
        self._solv[key] = (sol, ny, len(S['rws']))
        return self._solv[key]

    def solve_sub(self, s, kind, z0, ybar, lam=None, rho=0.0, sc=None, d=None):
        """Subsystem s alone. z0: full-plant vector for the start (and its parameters); ybar: values of its
        interface variables (dict name -> value). Returns the full-plant vector with s's part replaced."""
        sol, ny, nr = self.sub_solver(s, kind)
        S = self.sym[s]
        l, h = self.bounds(d)
        lx, hx, lg, hg = self.xbounds(s, l, h)
        yb = np.array([ybar[y] for y in self.Yk[s]])
        lam = np.zeros(ny) if lam is None else np.asarray(lam)
        sc = np.ones(ny) if sc is None else np.asarray(sc)
        par = l[self.iP]
        pv = np.r_[par, yb, lam, rho, sc]
        x0 = self.x0of(s, z0)
        if kind == 'fixed':
            x0[len(S['idx_own']):len(S['idx_own']) + ny] = yb
            lg = np.r_[lg, np.zeros(ny)]; hg = np.r_[hg, np.zeros(ny)]
        r = sol(x0=x0, p=pv, lbx=lx, ubx=hx, lbg=lg, ubg=hg)
        stt = sol.stats()['return_status']
        xs = col(r['x'])
        gv = col(r['g'])
        vio = float(max(0, max(lg - gv), max(gv - hg), max(lx - xs), max(xs - hx)))
        z = np.array(z0, float).copy()
        no = len(S['idx_own'])
        z[S['idx_own']] = xs[:no]
        yk = xs[no:no + ny]
        dk = xs[no + ny:]
        out = dict(status=stt, ok=bool(stt in ACCEPT and vio < 1e-6), violation=vio, J=float(self.c * float(self.wfun(s)(xs, par))),
                   y=dict(zip(self.Yk[s], yk.tolist())), iters=sol.stats().get('iter_count'))
        if kind == 'fixed':
            lg_ = col(r['lam_g'])[-ny:]
            out['price'] = dict(zip(self.Yk[s], (-lg_ * 1000).tolist()))   # dJ_k/dybar, USD/h per unit
        return z, yk, dk, out

    def wfun(self, s):
        if not hasattr(self, '_wf'): self._wf = {}
        if s not in self._wf:
            S = self.sym[s]
            self._wf[s] = ca.Function('w', [ca.vertcat(*S['own'], *S['ycp'], *S['dcp']), ca.vertcat(*self.par)], [S['W']])
        return self._wf[s]

    # ------------------------------------------------------------------ plant-level helpers
    def assemble(self, parts, ybar, dk=None):
        """Full-plant vector from the subsystems' parts, the interface values and a boundary-block copy."""
        z = np.array(parts['base'], float).copy()
        for s in SUBS:
            if s in parts: z[self.sym[s]['idx_own']] = parts[s][self.sym[s]['idx_own']]
        for y, i in zip(Y, self.iY): z[i] = ybar[y]
        if dk:
            for s, v in dk.items():
                S = self.sym[s]
                for i, val in zip(S['dsrc'], v): z[i] = val
        return z

    def plant_check(self, z, d=None):
        """Plant cost, constraint violation and site-flash audit of a full vector."""
        P = self.P
        l, h = self.bounds(d)
        v = col(P.V(z))
        vio = float(max(0., max(l - v), max(v - h)))
        out = dict(J=float(P.J(z)), violation=vio, W={s: float(self.c * 0 + float(self.m.val(sum(self.m.W[w] for w in WK[s])))) for s in SUBS} if False else None)
        Wf = ca.Function('W', [P.x], [ca.vertcat(*[sum(self.m.W[w] for w in WK[s]) / 1e6 for s in SUBS])])
        Wv = col(Wf(z))
        out['W'] = dict(zip(SUBS, Wv.tolist()))
        out['Jk'] = {s: self.c * w for s, w in out['W'].items()}
        try:
            au = P.audit(z)
            out.update(mismatch=[str(t) for t in au['mismatch']], dW_kW=float(au['dW']) * 1000, prLiq=au['pr_phase'],
                       minDT=float(au['minDT']))
            out['valid'] = (not au['mismatch']) and abs(out['dW_kW']) < 1 and au['pr_phase'] in ('L', '2P')
        except Exception as e:      # site flash failed at this point
            out.update(valid=False, audit_error=str(e))
        act = [P.names[i] + ('+' if h[i] - v[i] < v[i] - l[i] else '-') for i in np.where((h > l) & (np.minimum(h - v, v - l) < 1e-5))[0]]
        out['active'] = [a for a in act if _keep(a)]
        return out

    def central(self, z0, d=None, offset=None):
        """Coupled problem written with copies: min sum_k J_k, all subsystem constraints, y_k = ybar for every
        copy (offset: dict (s, y) -> e to solve y_k - ybar = e, for the finite-difference check of the
        multipliers). Returns the full vector, the copies' multipliers (USD/h per unit) and the cost."""
        if not hasattr(self, '_central'):
            xs, gs, f = [], [], 0
            ybar = [self.P.n.x[i] for i in self.iY]
            cons = []
            for s in SUBS:
                S = self.sym[s]
                xs += S['own'] + S['ycp'] + S['dcp']
                gs.append(S['g'])
                f = f + self.c * S['W'] / 1000
            for s in SUBS:
                S = self.sym[s]
                for y, yc in zip(self.Yk[s], S['ycp']):
                    gs.append(yc - ybar[Y.index(y)]); cons.append((s, y))
            x = ca.vertcat(*xs, *ybar)
            self._central = (ca.nlpsol('central', 'ipopt', {'x': x, 'p': ca.vertcat(*self.par), 'f': f, 'g': ca.vertcat(*gs)}, OPTS), cons)
        sol, cons = self._central
        l, h = self.bounds(d)
        lx, hx, lg, hg, x0 = [], [], [], [], []
        for s in SUBS:
            a, b, c_, e = self.xbounds(s, l, h)
            lx.append(a); hx.append(b); lg.append(c_); hg.append(e); x0.append(self.x0of(s, z0))
        lx.append(l[self.iY]); hx.append(h[self.iY]); x0.append(z0[self.iY])
        off = np.array([(offset or {}).get(k, 0.0) for k in cons])
        lg = np.r_[np.concatenate(lg), off]; hg = np.r_[np.concatenate(hg), off]
        r = sol(x0=np.concatenate(x0), p=l[self.iP], lbx=np.concatenate(lx), ubx=np.concatenate(hx), lbg=lg, ubg=hg)
        stt = sol.stats()['return_status']
        xs = col(r['x'])
        lam = col(r['lam_g'])[-len(cons):]
        # back to the full-plant vector (boundary blocks from the first subsystem that uses each one)
        z = np.array(z0, float).copy(); k = 0; dk = {}
        for s in SUBS:
            S = self.sym[s]
            no, ny, nd = len(S['idx_own']), len(S['ycp']), len(S['dcp'])
            z[S['idx_own']] = xs[k:k + no]
            dk[s] = xs[k + no + ny:k + no + ny + nd]; k += no + ny + nd
        z[self.iY] = xs[k:k + len(Y)]
        for s in reversed(SUBS):
            for i, val in zip(self.sym[s]['dsrc'], dk[s]): z[i] = val
        prices = {f'{s}:{y}': float(-lv * 1000) for (s, y), lv in zip(cons, lam)}
        return z, dict(status=stt, ok=stt in ACCEPT, J=float(r['f']) * 1000, prices=prices, iters=sol.stats().get('iter_count'))


def _keep(a):
    import re
    return bool(re.search(r'(superheat|\.UA|motor|\.cond|valid|^Tng4|^(pr|lr|sr)\.P[hml][+-]?$|>|SR1\.work|SR\.ic)', a)) and \
        not re.search(r'(root|cubic|eqm|sum[xy]|bal|\.u[LV]|\.vV|\.x\d|\.y\d|Tbub|bub\.)', a)
