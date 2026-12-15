"""Refrigerant composition as an operating variable (Phase 2c, 16 Dec 2026).

J*(x) = min over the fast operating DOF of v10 (Tng1-Tng4, cycle pressures; flows follow) of the cost J (mode I,
fixed UA), with the refrigerant compositions x given. Method used for every result (solve_at / solve_rel):
the v10 model is rebuilt at the operating point p with the compositions of x (phase kinds from the site flash at
p plus the stored regime), solved with IPOPT, and checked against the site flash; blocks that cross a phase
boundary are guarded (rules of regime.py) and a binding guard is tried released to two-phase. Points are
reached by continuation (start = optimum of the neighbouring composition). Valid = site flash agrees, PR liquid
at the condenser outlet, model power = site power within 1 kW.

Composition moves:
  make-up from source z_k with an outlet at the loop composition:  x = x0 + theta_k (z_k - x0)
  component swap:                                                   x = x0 + eps (e_i - e_j)
  optimum (optimise): trust-region stages in the components present in each loop (PR: C2, C3; LR: C1, C2, C3;
  SR: N2, C1, C2), every other DOF free, model rebuilt at every accepted stage.

Class Comp is a faster local evaluator (one model, compositions moved through bounds, fixed phase kinds). It
reproduces the base point but fails for LR composition moves (phase kinds change), so no result uses it.
Run: composition_run.py; results: results/composition_*.json.
"""
import os, sys, pathlib, json, time
for _k in ['MKL_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS']:
    os.environ[_k] = '1'
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from control import *  # noqa: F401,F403  (study, plant, basis, Program, load, ...)
import plant

choose('PR')   # Peng-Robinson for every model built in this module (SRK is the basis default)
ZFREE = set(FREE) | {'z_pr', 'z_lr', 'z_sr'}
LOOPS = ('pr', 'lr', 'sr')
COMP = ['N2', 'C1', 'C2', 'C3']


class Comp:
    """Operation problem with the refrigerant compositions as fixed-by-bounds parameters."""

    def __init__(self, allcomp=False, p=None):
        choose('PR')
        self.area = load('area')
        self.p = design() if p is None else p
        m = system(self.p, N=N, ua=self.area['limits'], free=ZFREE, allcomp=allcomp)
        n = m.nlp
        self.zid = {c: [n.xname.index(f'{c}.z{i}') if f'{c}.z{i}' in n.xname else None for i in range(4)] for c in LOOPS}
        self.z0 = {c: [float(n.x0[k]) if k is not None else 0.0 for k in self.zid[c]] for c in LOOPS}
        # first solve with the compositions held at the design (Jensen 2003) values
        for c in LOOPS:
            for k, v in zip(self.zid[c], self.z0[c]):
                if k is not None: n.lbx[k] = n.ubx[k] = v
        st = m.solve({'ipopt.max_iter': 1500, 'ipopt.tol': 1e-8, 'ipopt.bound_relax_factor': 1e-10, 'ipopt.sb': 'yes'})
        assert st in ACCEPT and m.max_violation() < 1e-6 and not m.phase_check(), (st, m.max_violation(), m.phase_check()[:3])
        self.m = m
        self.P = Program(m)
        self.x_nom = self.P.x0.copy()
        self.prlim = {}

    def bounds(self, z, d=(0, 0, 0, 0)):
        P = self.P
        l, h = P.bounds(d)
        for c in LOOPS:
            for k, v in zip(self.zid[c], z[c]):
                if k is not None: l[k] = h[k] = v
                elif abs(v) > 1e-12: raise ValueError(f'{c}: component absent in this model variant')
        key = (tuple(np.round(z['pr'], 10)), d[1])
        if key not in self.prlim:
            q = deepcopy(self.m.base['p'])
            q['pr'] = dict(q['pr'], z=list(z['pr']))
            q['Tsw'] = q['Tsw'] + d[1]
            self.prlim[key] = pr_limit(q)
        l[P.ic] = self.prlim[key]
        return l, h

    def solve(self, z, d=(0, 0, 0, 0), x0=None, check=True):
        P = self.P
        l, h = self.bounds(z, d)
        a = P.nn
        t = time.perf_counter()
        sol = P.solver(x0=self.x_nom if x0 is None else x0, lbx=l[:a], ubx=h[:a], lbg=l[a:], ubg=h[a:])
        x = np.asarray(sol['x']).ravel()
        st = P.solver.stats()['return_status']
        v = np.asarray(P.V(x)).ravel()
        vio = float(max(0., max(l - v), max(v - h)))
        act = [P.names[i] for i in np.where((h > l) & (np.minimum(h - v, v - l) < 1e-5))[0]]
        out = dict(status=st, J=float(P.J(x)), residual=vio, ok=st in ACCEPT and vio < 1e-6, active=act, t=time.perf_counter() - t)
        if check and out['ok']:
            au = P.audit(x)
            out.update(mismatch=au['mismatch'], minDT=au['minDT'], dW_kW=au['dW'] * 1000, prLiq=au['pr_phase'])
            out['valid'] = not au['mismatch'] and au['pr_phase'] == 'L' and abs(au['dW']) < 1e-3
        else:
            out['valid'] = False
        self.m.nlp.sol = x
        out['W_MW'] = float(self.m.val(self.m.Wtot))
        out['P'] = {c: {k: float(self.m.val(self.m.P[c][k])) for k in mfc.CYC[c]} for c in mfc.CYC}
        out['Tng'] = [float(self.m.val(t_)) - 273.15 for t_ in self.m.Tng[1:]]
        out['F'] = {k: float(self.m.val(f)) for k, f in self.m.F.items()}
        out['motors'] = [float(v_) for v_ in np.asarray(self.m.nlp.value(self.m.motor)).ravel()]
        return x, out


def mix(z0, zs, theta):
    z = (1 - theta) * np.asarray(z0) + theta * np.asarray(zs)
    return (z / z.sum()).tolist()


def swap(z0, i, j, eps):
    z = np.asarray(z0, float).copy()
    z[i] += eps; z[j] -= eps
    if min(z[i], z[j]) < 1e-6: return None
    return z.tolist()


def restrict(zs, z0):
    """Make-up direction inside the support of the loop (components absent in the loop dropped)."""
    z = np.array([v if z0[i] > 0 else 0.0 for i, v in enumerate(zs)])
    return (z / z.sum()).tolist()


def gradient(C, eps=0.005):
    """Central differences of J* (USD/h) along every pair swap inside each loop's support and along the
    make-up directions restricted to the support."""
    base = {k: list(v) for k, v in C.z0.items()}
    x0, o0 = C.solve(base)
    rows = dict(nominal=o0, swaps=[], makeup=[])
    for c in LOOPS:
        pres = [i for i in range(4) if C.z0[c][i] > 0]
        ref = max(pres, key=lambda i: C.z0[c][i])          # swap every other component against the largest one
        for i in pres:
            if i == ref: continue
            r = dict(loop=c, up=COMP[i], down=COMP[ref], eps=eps)
            for sgn in (1, -1):
                z = {k: list(v) for k, v in base.items()}
                z[c] = swap(C.z0[c], i, ref, sgn * eps)
                x, o = C.solve(z, x0=x0)
                r['+' if sgn > 0 else '-'] = o
            if r['+']['valid'] and r['-']['valid']:
                r['dJ_per_0.01'] = (r['+']['J'] - r['-']['J']) / (2 * eps) * 0.01
            rows['swaps'].append(r)
            print(c, COMP[i], 'vs', COMP[ref], {s_: (round(r[s_]['J'], 3), r[s_]['valid']) for s_ in '+-'}, 'dJ/0.01 =', r.get('dJ_per_0.01'), flush=True)
    srcs = {'lr': ('FF-1', C.p['ng']['z']), 'sr': ('FF-2', C.p['ng']['z']), 'pr': ('FF-3', S27)}
    for c in LOOPS:
        tag, zs = srcs[c]
        zr = restrict(zs, C.z0[c])
        r = dict(loop=c, tag=tag, source=zs, restricted=zr, points=[])
        for th in (0.0025, 0.005, 0.01, 0.02):
            z = {k: list(v) for k, v in base.items()}
            z[c] = mix(C.z0[c], zr, th)
            x, o = C.solve(z, x0=x0)
            r['points'].append(dict(theta=th, z=z[c], **o))
            print(tag, c, th, round(o['J'], 3), o['valid'], o.get('mismatch'), flush=True)
        rows['makeup'].append(r)
    return rows


OPTS = {'ipopt.max_iter': 1500, 'ipopt.tol': 1e-8, 'ipopt.bound_relax_factor': 1e-10, 'ipopt.sb': 'yes'}
_AREA = {}


def limits():
    if not _AREA: _AREA.update(load('area'))
    return _AREA['limits']


def audit_m(m):
    """Site cross-check of a solved model (same test as control.Program.audit)."""
    p = reconstruction(m)
    p['Tsw'] = m.val(m.cool) - 273.15
    p['ng']['T'] = m.val(m.feed_temp) - 273.15
    p['ng']['z'] = list(map(m.val, m.z['ng']))
    b = site.run(p)
    bad = m.phase_check()
    return dict(mismatch=bad, minDT=min(gaps(b, True).values()), dW=trains(b).sum() - m.val(m.Wtot),
                pr_phase=b['pts']['prLiq']['phase'])


def costs_of(m):
    """Plant cost J (USD/h) of a solved model (plant objective stored before any override)."""
    return m.val(getattr(m, 'J_expr', m.nlp.f)) * 1000


def summary(m, au):
    r = dict(J=float(costs_of(m)), W_MW=float(m.val(m.Wtot)),
             z={c: [float(m.val(x)) for x in m.z[c]] for c in LOOPS},
             P={c: {k: float(m.val(m.P[c][k])) for k in mfc.CYC[c]} for c in mfc.CYC},
             Tng=[float(m.val(t_)) - 273.15 for t_ in m.Tng[1:]],
             F={k: float(m.val(f)) for k, f in m.F.items()},
             motors=[float(v_) for v_ in np.asarray(m.nlp.value(m.motor)).ravel()],
             minDT=float(au['minDT']), dW_kW=float(au['dW']) * 1000, prLiq=au['pr_phase'],
             mismatch=[[str(b[0]), str(b[1]), str(b[2])] for b in au['mismatch']])
    r['valid'] = not au['mismatch'] and au['pr_phase'] == 'L' and abs(au['dW']) < 1e-3
    return r


def solve_at(p, free=FREE, box=None, extra=None, tries=6, log=print, relax=(), fix=None, obj=None):
    """Operation optimum at the operating point p (compositions inside p), model rebuilt at p: phase kinds
    from the site flash at p plus the stored regime, plus guards added here by the rules of regime.py
    (a two-phase block at vV = 0 or 1 becomes guarded single phase; a single-phase block that the site
    flash finds two-phase becomes guarded in its model phase) until the solution agrees with the site."""
    extra = dict(extra or {})
    for it in range(tries):
        saved = dict(plant.REGIME)
        plant.REGIME.update(extra)
        try:
            m = system(p, N=N, ua=limits(), free=free, box=box)
        finally:
            plant.REGIME.clear(); plant.REGIME.update(saved)
        for g in relax:     # constraints replaced by a composition-consistent guard (see optimise)
            i = m.nlp.gname.index(g); m.nlp.lbg[i] = -1e20; m.nlp.ubg[i] = 1e20
        for name, v in (fix or {}).items():   # operating variables held at given values (model units)
            i = m.nlp.xname.index(name); m.nlp.lbx[i] = m.nlp.ubx[i] = float(v); m.nlp.x0[i] = float(v)
        m.J_expr = m.nlp.f
        if obj is not None: m.nlp.f = obj(m)   # objective override (loop studies); summary() still reports plant J
        st = m.solve(OPTS)
        for _ in range(2):
            if st in ACCEPT or not np.all(np.isfinite(m.nlp.sol)) or m.max_violation() > 1e-6: break
            m.nlp.x0 = list(m.nlp.sol); st = m.solve(OPTS)
        if st not in ACCEPT or m.max_violation() > 1e-6:
            return m, dict(ok=False, valid=False, status=st, extra=extra, tries=it + 1)
        au = audit_m(m)
        new = {}
        for b in au['mismatch']:
            if b[1] in ('L', 'V') and b[2] == '2P': new[b[0]] = b[1] + '!'
        for name, zz, T, Pp, kind, s_ in m.blocks:
            if kind == '2P':
                vv = m.val(s_['vV'])
                if vv < 1e-6: new[name] = 'L!'
                elif vv > 1 - 1e-6: new[name] = 'V!'
        new = {k: v for k, v in new.items() if extra.get(k, plant.REGIME.get(k)) != v}
        r = summary(m, au)
        r.update(ok=True, status=st, extra=dict(extra), tries=it + 1)
        if not new or r['valid'] and not [k for k in new if k in [b[0] for b in au['mismatch']]] and it > 0:
            return m, r
        log(f'    guards {new}')
        extra.update(new)
    return m, r


def solve_rel(p, free=FREE, box=None, extra=None, log=print, relax=(), fix=None, obj=None):
    """solve_at, then one attempt to release every guard added here that binds (gap < 1e-3 K) to a
    two-phase block (rule of mfc.next_kinds); the released solution is kept if it is valid and cheaper."""
    m, r = solve_at(p, free=free, box=box, extra=extra, log=log, relax=relax, fix=fix, obj=obj)
    if not r.get('ok'): return m, r
    bind = [k for k, (ph, gap) in m.guards.items() if k in r['extra'] and k not in plant.REGIME and m.val(gap) < 1e-3]
    if not bind: return m, r
    ex2 = dict(r['extra']); ex2.update({k: '2P' for k in bind})
    m2, r2 = solve_at(p, free=free, box=box, extra=ex2, log=log, relax=relax, fix=fix, obj=obj)
    log(f'    release {bind}: ok {r2.get("ok")} valid {r2.get("valid")} J {r2.get("J", float("nan")):.3f} vs {r["J"]:.3f}')
    if r2.get('ok') and r2.get('valid') and r2['J'] < r['J'] - 1e-3:
        r2['released'] = bind
        return m2, r2
    return m, r


def at_d(p, d):
    """Operating point p under disturbance d = (feed fraction, dTsw K, dTin K, N2 shift mol/mol)."""
    q = deepcopy(p)
    q['ng'] = dict(q['ng'], F=q['ng']['F'] * (1 + d[0]), T=q['ng']['T'] + d[2])
    q['Tsw'] = q['Tsw'] + d[1]
    if d[3]:
        z = list(q['ng']['z']); z[0] += d[3]; z[1] -= d[3]; q['ng']['z'] = z
    return q


def with_z(p, z):
    q = deepcopy(p)
    for c in LOOPS:
        if c in z: q[c] = dict(q[c], z=list(z[c]))
    return q


def path(p0, z_target, steps, log=print):
    """Continuation from the composition of p0 to z_target in `steps` equal moves; each point starts
    from the operating point of the previous one."""
    zs = {c: np.asarray(p0[c]['z'], float) for c in LOOPS}
    zt = {c: np.asarray(z_target.get(c, p0[c]['z']), float) for c in LOOPS}
    p = deepcopy(p0); out = []; extra = {}
    for k in range(1, steps + 1):
        z = {c: (zs[c] + (zt[c] - zs[c]) * k / steps).tolist() for c in LOOPS}
        m, r = solve_at(with_z(p, z), extra=extra, log=log)
        r['step'] = k; out.append(r)
        log(f'  step {k}/{steps}: ok {r.get("ok")} valid {r.get("valid")} J {r.get("J", float("nan")):.3f}')
        if not r.get('ok'): break
        extra = r['extra']; p = reconstruction(m)
    return out


def optimise(p0, dz=0.02, max_it=60, tol=0.05, loops=LOOPS, log=print, extra=None):
    """Composition optimum: trust-region continuation in the compositions of `loops` (support of each
    loop fixed), every other operating DOF free at every stage, model rebuilt at every accepted point.
    Stops when J changes by less than tol USD/h with no composition on the trust-region boundary."""
    free = set(FREE) | {f'z_{c}' for c in loops}
    p = deepcopy(p0); hist = []; extra = dict(extra or {}); Jc = None
    if 'pr' in loops:
        # The condensation limit pr.cond is a pressure computed for the composition at the start of a stage;
        # with the PR composition free inside the stage, the condenser outlet is also guarded as liquid
        # (T <= T_bubble(z, P)) and pr.cond is released. With dPsw = 0.5 bar the guard is the same condition
        # as pr.cond (PR at the seawater temperature liquid at Ph - 0.5 bar, plant.pr_limit) written for the
        # composition inside the stage. A margin of 0.001 K keeps the site flash on the liquid side; a 0.3 K
        # margin cost about 22 USD/h (shadow price of pr.cond 219 USD/h per bar), so it is not used.
        extra['pr.b0'] = 'L!'
        mfc.GUARD_MARGIN['pr.b0'] = 1e-3
    box = {'T': 200., 'P': 100., 'z': dz}
    for it in range(max_it):
        m, r = solve_at(p, free=free, box=box, extra=extra, log=log, relax=('pr.cond',) if 'pr' in loops else ())
        if not r.get('ok') or not r.get('valid'):
            log(f' it {it}: rejected ({r.get("status")}, valid {r.get("valid")}), box {box["z"]:.4f} -> {box["z"]/2:.4f}')
            box['z'] /= 2
            if box['z'] < 1e-3: break
            continue
        zprev = {c: np.asarray(p[c]['z']) for c in LOOPS}
        bind = [f'{c}.{COMP[i]}' for c in loops for i in range(4)
                if zprev[c][i] > 0 and abs(abs(r['z'][c][i] - zprev[c][i]) - box['z']) < 1e-4]
        r.update(it=it, box=box['z'], binding=bind); hist.append(r)
        log(f' it {it}: J {r["J"]:.3f} W {r["W_MW"]:.4f} z ' + ' '.join(f'{c}:' + '/'.join(f'{v:.4f}' for v in r['z'][c] if v > 0) for c in LOOPS) + f' binding {bind}')
        extra = r['extra']; p = reconstruction(m)
        if Jc is not None and abs(Jc - r['J']) < tol and not bind: break
        Jc = r['J']
        if bind: box['z'] = min(box['z'] * 1.5, 0.04)
    return hist


if __name__ == '__main__':
    t0 = time.perf_counter()
    C = Comp()
    print('build+nominal', round(time.perf_counter() - t0, 1), 's', flush=True)
    g = gradient(C)
    save('composition_gradient', dict(method=__doc__, z0=C.z0, **g))
    print('done', round(time.perf_counter() - t0, 1), 's')
