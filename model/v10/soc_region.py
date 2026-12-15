"""Region-based self-optimising control (step 12, plantwide).

The fixed policy in validation.py holds the nominal active set in every case. The border map
(borders.json) shows that the nominal point lies within 0.1 % feed of the PR-motor border and 1.7 %
of the LR low-pressure border, so most test cases belong to another active-constraint region and the
fixed policy is infeasible there. Here each region is treated as in Jacobsen & Skogestad (2011):
- the active constraints of the region are controlled at their limits (what the min/max selectors
  do once they have switched); a measured active constraint carries a back-off equal to its
  measurement error, so that the true value stays feasible;
- the remaining degrees of freedom are controlled by the exact-local combination H (Alstad et al.
  2009) designed at a representative optimum of that region, with the benchmark noise of
  Verheyleweghen & Jaeschke (1 % flow, 1 K temperature, 0.2 bar low side, 1 bar high side).
The selector logic is assumed to identify the region correctly. The loss is measured against the
re-optimised plant of the same case (no back-off, no noise), i.e. it includes the back-off cost.
"""
import copy, os, sys, pathlib
for _k in ['MKL_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS']:
    os.environ[_k] = '1'
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from validation import *

SIGNS_SEED = 4801
# error levels: 'benchmark' = Verheyleweghen & Jaeschke; 'instrument' = vendor specifications in REPORT.md [26-29]
LEVEL = os.environ.get('SOC_LEVEL', 'benchmark')
_LEVELS = {'benchmark': dict(T=1.0, Pl=0.2, Ph=1.0, motor=0.01), 'instrument': dict(T=0.5, Pl=0.004, Ph=0.024, motor=0.005),
           # design: instrument level with the LNG temperature at the accuracy that keeps the worst loss <= 2% (sweep tlng0.4-0.8, B300 L4)
           'design': dict(T=0.5, Pl=0.004, Ph=0.024, motor=0.005, Tng4=0.4)}
# tlng<x>: instrument level with the LNG temperature error set to x K (error-budget sweep)
CERR = _LEVELS[LEVEL] if LEVEL in _LEVELS else dict(_LEVELS['instrument'], Tng4=float(LEVEL[4:]))
VENDOR = np.array([.25, .35, .35, .004, .004, .024, .004, .024, .024, .004, None, None, None, None, .35, .35, .35], dtype=object)


def measured(name):
    """Measurement error of a controlled constraint in its own units, or None if the constraint is
    physical (exchanger area, phase boundary) and not a controller setpoint. Superheat is a difference
    of two temperatures: 0.5 K is the root-sum-square of two 0.35 K elements (REPORT.md WP0d)."""
    if name.endswith('.superheat') or name == 'Tng4':
        # Tng4 near -155 C: only the class B element of [26] covers it (1.28 K at -196 C, conservative)
        return CERR['T'] if name.endswith('.superheat') else CERR.get('Tng4', CERR['T'] if LEVEL == 'benchmark' else 1.28)
    if name.endswith('.Pl'):
        return CERR['Pl']
    if name.endswith('.Ph') or name == 'pr.cond':   # high-side pressure (pr.cond is a bound on pr.Ph)
        return CERR['Ph']
    if name.endswith('.motor'):
        return 'motor'
    return None


class LocalR(Local):
    """Local analysis at a reference optimum x_ref of disturbance d_ref (Local is fixed to d = 0)."""

    def __init__(self, P, xref, dref):
        Pc = copy.copy(P)
        Pc.lo, Pc.hi = P.bounds(dref)
        Pc.x0 = xref
        Pc.bounds = P.bounds
        self.p = Pc
        self.d_ref = np.asarray(dref, float)
        x, v = Pc.x, Pc.v
        val = col(Pc.V(xref))
        self.idx = idx = np.where(np.minimum(Pc.hi - val, val - Pc.lo) < 1e-5)[0]
        il = list(idx)
        self.e = v[idx.tolist()]
        self.t0 = val[idx]
        self.a = ca.Function('der', [x], [ca.jacobian(self.e, x)])
        self.E = ca.Function('e', [x], [self.e])
        self.free = k = Pc.nn - len(idx)
        names = ['Tng1', 'Tng2', 'Tng3', 'pr.Pm', 'pr.Pl', 'lr.Ph', 'lr.Pl', 'sr.Ph', 'sr.Pm', 'sr.Pl', 'F.pr1', 'F.pr2', 'F.lr',
                 'F.sr', 'PR.Tmix', 'LR.T2', 'SR1.T2']
        self.names = names
        self.sel = sel = [Pc.names.index(i) for i in names]
        self.y0 = y0 = xref[sel]
        self.sigma = sig = np.array([1. if 'T' in i else .01 * abs(y) if 'F.' in i else .2 if '.Pl' in i else 1. for i, y in zip(names, y0)])
        self.S = np.eye(Pc.nn)[sel]
        A = self.a(xref).sparse()
        sc = np.maximum(abs(xref), 1.)
        C = A.toarray() * sc
        C /= np.linalg.norm(C, axis=1)[:, None]
        Z = qr(C.T, mode='full')[0][:, -k:] * sc[:, None]
        pos = qr((Z[sel] / sig[:, None]).T, pivoting=True)[2][:k]
        self.pos = pos
        B = stack([A, csc_matrix(self.S[pos])], format='csc')
        solver = splu(B)
        self.dscale = ds = np.array([.03 * FN, 3., 2., .002])
        b = np.zeros((Pc.nn, k + 4))
        b[-k:, :k] = np.eye(k)
        for j, h in enumerate(Pc.ids):
            b[il.index(h), k + j] = ds[j]
        if Pc.ic in il:
            plus = P.bounds(list(self.d_ref + [0, .001, 0, 0]))[0][Pc.ic]
            minus = P.bounds(list(self.d_ref + [0, -.001, 0, 0]))[0][Pc.ic]
            b[il.index(Pc.ic), k + 1] = (plus - minus) / .002 * ds[1]
        X = solver.solve(b)
        grad = col(ca.Function('grad', [x], [ca.gradient(Pc.n.f * 1000, x)])(xref))
        lam = solver.solve(-grad, trans='T')
        Hxx = ca.hessian(Pc.n.f * 1000 + ca.dot(lam[:-k], self.e), x)[0]
        R = X.T @ (csc_matrix(ca.Function('h', [x], [Hxx])(xref)) @ X)
        Juu = (R[:k, :k] + R[:k, :k].T) / 2
        Gy = X[sel, :k]
        self.Gy, self.Juu = Gy, Juu
        self.F = X[sel, k:] - Gy @ np.linalg.solve(Juu, R[:k, k:])
        self.active = [Pc.names[i] for i in idx if Pc.lo[i] < Pc.hi[i]]
        self.data = dict(independent=np.array(names)[pos].tolist(), eig=np.linalg.eigvalsh(Juu), free=k, active=self.active)

    def simulate_r(self, H, d, noise, cnoise=None, backoff=False):
        """Hold the region's active constraints (with back-off and measurement error if asked) and
        H y = H y_ref. Newton on the equations only; no economic optimisation."""
        P = self.p
        l, h = P.bounds(d)
        il = list(self.idx)
        t = self.t0.copy()
        for i in P.ids + [P.ic]:
            if i in il:
                t[il.index(i)] = l[i]
        rows = []
        for j, i in enumerate(self.idx):
            name = P.names[i]
            if P.lo[i] == P.hi[i]:
                continue
            e = measured(name)
            if e is None:
                continue
            at_low = abs(t[j] - l[i]) <= abs(t[j] - h[i])
            limit = l[i] if at_low else h[i]
            err = CERR['motor'] * abs(limit) if e == 'motor' else e
            sgn = 1. if at_low else -1.
            t[j] = limit + (sgn * err if backoff else 0.) - (cnoise[j] * err if cnoise is not None else 0.)
            rows.append(dict(name=name, limit=float(limit), setpoint=float(limit + (sgn * err if backoff else 0.)), error=float(err)))
        target = H @ self.y0 - H @ noise
        J = csc_matrix(H @ self.S)
        z = self.p.x0.copy()
        for _ in range(20):
            err = np.r_[col(self.E(z)) - t, H @ z[self.sel] - target]
            if max(abs(err)) < 1e-8:
                break
            if not np.isfinite(err).all():
                return None, rows
            try:
                z = z - splu(stack([self.a(z).sparse(), J], format='csc')).solve(err)
            except RuntimeError:
                return None, rows
        else:
            return None, rows
        return z, rows


def main():
    P = Program(resume())
    soc = load('soc')
    rng = np.random.default_rng(SIGNS_SEED)
    regions, reps, out = {}, {}, []
    # region of each case = active set of its re-optimised reference
    for n, c in enumerate(soc['cases']):
        o = c['optimum']
        key = tuple(sorted(o['active']))
        c['_key'] = key
        if o['ok'] and key not in regions:
            regions[key] = n
    print('regions', len(regions), {v: len(k) for k, v in regions.items()}, flush=True)
    models = {}
    for key, n in regions.items():
        d = soc['cases'][n]['d']
        xref, o = P.solve(d)
        assert o['ok'], o
        L = LocalR(P, xref, d)
        sig = L.sigma if LEVEL == 'benchmark' else np.array([v if v is not None else .008 * abs(y) for v, y in zip(VENDOR, L.y0)], float)
        L.noise_used = sig
        A = L.F @ L.F.T + np.diag(sig ** 2)
        Hn = np.linalg.solve(A, L.Gy).T
        H = np.linalg.solve(Hn @ L.Gy, Hn)
        models[key] = (L, H)
        print('region rep', n, 'free', L.free, 'eig', np.round(L.data['eig'], 5), flush=True)
    for n, c in enumerate(soc['cases']):
        o = c['optimum']
        row = dict(case=n, d=c['d'], reference_ok=o['ok'], reference_J=o['J'], region=regions.get(c['_key']), policies={})
        if not o['ok'] or c['_key'] not in models:
            row['note'] = 'no valid reference optimum' if not o['ok'] else 'region without a valid representative'
            out.append(row)
            continue
        L, H = models[c['_key']]
        noise = np.asarray(c['noise_sign']) * L.noise_used
        cn = rng.choice([-1., 1.], len(L.idx))
        for key, args in [('region', dict(noise=np.zeros(len(L.sigma)))),
                          ('region, error + back-off', dict(noise=noise, cnoise=cn, backoff=True))]:
            z, rows = L.simulate_r(H, c['d'], **args)
            if z is None:
                row['policies'][key] = dict(status='Newton failed')
                continue
            lo, hi = P.bounds(c['d'])
            v = col(P.V(z))
            viol = [P.names[i] for i in np.where(np.maximum(lo - v, v - hi) > 1e-6)[0]]
            audit = None
            if not viol:
                audit = P.audit(z)
                if audit['mismatch'] or audit['minDT'] < FLOOR - .001 or abs(audit['dW']) > .001:
                    viol.append('phase/replay')
            J = float(P.J(z))
            row['policies'][key] = dict(status='compared' if not viol else 'rejected', J=J, loss=J - o['J'] if not viol else None,
                                        violations=viol, controlled=rows)
        out.append(row)
        print(n, row['region'], {k: (v['status'], None if v.get('loss') is None else round(v['loss'], 3)) for k, v in row['policies'].items()}, flush=True)
    summ = {}
    for key in ['region', 'region, error + back-off']:
        u = [r['policies'][key] for r in out if key in r['policies']]
        vals = [p['loss'] for p in u if p.get('loss') is not None]
        summ[key] = dict(tested=len(u), compared=len(vals), failed=len(u) - len(vals), mean=float(np.mean(vals)) if vals else None,
                         maximum=float(max(vals)) if vals else None)
    reg = [dict(representative=n, active=list(k), free=models[k][0].free, independent=models[k][0].data['independent'],
                H=models[k][1], eig=models[k][0].data['eig']) for k, n in regions.items()]
    save('soc_region_' + LEVEL, dict(method=__doc__, level=LEVEL, constraint_errors=CERR, regions=reg, summary=summ, cases=out,
                            note='cases without a valid re-optimised reference (phase replay or temperature check failed) are not tested'))
    print(summ, flush=True)


if __name__ == '__main__':
    main()
