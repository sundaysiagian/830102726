"""Loop subsystems of System 25 on model v10: Pak Risvan's steps 4-12 per subsystem (16 Dec 2026).

A loop subsystem is one refrigerant cycle with every unit it contains (exchangers' sections on its cold side,
compressor casings, coolers, valves, drums) and its ratio control. Its own operating variables are the v10
variables it sets; the other loops see it only through interface variables (temperatures of the streams it
cools, flows of the streams it must cool).

    python3 loops.py <pr|sr|lr> <base|contour|sweep|coupling|multistart|soc|sens>

Results: results/loop_<loop>_<task>.json. Every optimum is v10 rebuilt at its start point (composition.solve_rel)
and checked against the site flash (valid = phases agree, PR liquid at the condenser, power within 1 kW).
"""
import sys, pathlib, functools, re, itertools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from composition import *          # noqa: F401,F403  choose('PR'), solve_at, solve_rel, reconstruction, design, at_d
from composition_run import DSET
import study
import casadi as ca
print = functools.partial(print, flush=True)
K0 = 273.15

LOOPDEF = {
    'pr': dict(name='PR', own=['Tng1', 'Tng2', 'pr.Ph', 'pr.Pm', 'pr.Pl', 'F.pr1', 'F.pr2'], W=['PR1', 'PR2'], motor=0,
               sections=['NGPC-MP', 'RPC-MP', 'NGPC-LP', 'RPC-LP'], axes=('Tng1', 'Tng2'), span=(3., 3.), n=7,
               main='Tng1', mainspan=4., couple={'Tng2': 1.0}, dyn=['sh1', 'sh2', 'pc1'],
               cvcand=['Tng1', 'Tng2', 'pr.Pm', 'pr.Pl', 'F.pr1', 'F.pr2', 'PR.Tmix']),
    'sr': dict(name='SR', own=['Tng4', 'sr.Ph', 'sr.Pm', 'sr.Pl', 'F.sr'], W=['SR1', 'SR2'], motor=2,
               sections=['SCHX'], axes=('sr.Pm', 'Tng3'), span=(4., 3.), n=7,
               main='sr.Pm', mainspan=5., couple={'F.sr': 0.01}, dyn=['sh4', 'tc1', 'pc3'],
               cvcand=['sr.Pm', 'sr.Pl', 'F.sr', 'SR1.T2', 'Tng3']),
    'lr': dict(name='LR', own=['Tng3', 'lr.Ph', 'lr.Pl', 'F.lr'], W=['LR'], motor=1,
               sections=['LCHX'], axes=('Tng2', 'Tng3'), span=(3., 3.), n=7,
               main='Tng3', mainspan=4., couple={'Tng3': 1.0, 'F.lr': 0.01}, dyn=['sh3', 'pc2'],
               cvcand=['Tng3', 'lr.Ph', 'lr.Pl', 'F.lr', 'LR.T2']),
}
OPV = ['Tng1', 'Tng2', 'Tng3', 'Tng4', 'pr.Ph', 'pr.Pm', 'pr.Pl', 'lr.Ph', 'lr.Pl', 'sr.Ph', 'sr.Pm', 'sr.Pl',
       'F.pr1', 'F.pr2', 'F.lr', 'F.sr']
_KEEP = re.compile(r'(superheat|\.UA|motor|\.cond|valid|^Tng4|^(pr|lr|sr)\.P[hml][+-]?$|>)')
_DROP = re.compile(r'(root|cubic|eqm|sum[xy]|bal|\.u[LV]|\.vV|\.x\d|\.y\d|Tbub|bub\.)')


def plant_active(m):
    return [a for a in study.active(m) if _KEEP.search(a) and not _DROP.search(a)]


def xval(m, name):
    return float(m.nlp.sol[m.nlp.xname.index(name)])


def ev(m, x):
    """Evaluate nested lists / dicts of model expressions to plain numbers."""
    if isinstance(x, dict): return {str(k): ev(m, v) for k, v in x.items()}
    if isinstance(x, (list, tuple)): return [ev(m, v) for v in x]
    if isinstance(x, (int, float, np.floating)): return float(x)
    if isinstance(x, str): return x
    try: return float(m.val(x))
    except Exception: return str(x)


def record(m, r, L):
    d = LOOPDEF[L]
    out = dict(J=r.get('J'), W_MW=r.get('W_MW'), valid=r.get('valid'), ok=r.get('ok'), mismatch=r.get('mismatch'),
               prLiq=r.get('prLiq'), dW_kW=r.get('dW_kW'))
    if r.get('ok'):
        out.update(W={k: float(m.val(m.W[k])) / 1e6 for k in m.W}, motors=r['motors'],   # MW
                   x={k: xval(m, k) for k in OPV}, active=plant_active(m), extra=r.get('extra'))
        out['W_loop'] = sum(out['W'][k] for k in d['W'])
    return out


def good(r):
    if not r.get('ok'): return False
    if r.get('valid'): return True
    return not r.get('mismatch') and abs(r.get('dW_kW', 9)) < 1 and r.get('prLiq') in ('L', '2P')


def solve_free(p, extra=None, fix=None, obj=None, log=print):
    """solve_rel, then release every guard that binds (gap < 1e-3 K), stored-regime guards included, to a
    two-phase block; the released solution is kept if it is valid and cheaper (16 Dec: the stored guard
    RPC-LP.sr5 = V! held the plant optimum at the SR dew point)."""
    m, r = solve_rel(p, extra=extra, fix=fix, obj=obj, log=log)
    if not r.get('ok'): return m, r
    bind = [k for k, (ph, gap) in m.guards.items() if m.val(gap) < 1e-3 and r['extra'].get(k) != '2P']
    if not bind: return m, r
    ex2 = dict(r['extra']); ex2.update({k: '2P' for k in bind})
    m2, r2 = solve_rel(p, extra=ex2, fix=fix, obj=obj, log=log)
    log(f'    release(stored) {bind}: ok {r2.get("ok")} valid {r2.get("valid")} J {r2.get("J", float("nan")):.3f} vs {r["J"]:.3f}')
    if r2.get('ok') and good(r2) and r2['J'] < r['J'] - 1e-3:
        r2['released'] = bind
        return m2, r2
    return m, r


def start(L=None):
    """Corrected mode I base (results/mode_I_released.json): stored regime with RPC-LP.sr5 = 2P."""
    B = load('mode_I_released')
    m0, r0 = solve_at(B['p'], extra=B['extra'], log=print)
    assert r0.get('ok') and abs(r0['J'] - B['r']['J']) < 0.05, (r0.get('J'), B['r']['J'])
    return B['p'], m0, r0


def with_fix(p, fix):
    """Start point with the fixed temperatures already set (Tng in K in fix, deg C in p)."""
    q = deepcopy(p)
    for k, v in fix.items():
        if k.startswith('Tng'): q['Tng'][int(k[3]) - 1] = v - K0
        elif re.match(r'(pr|lr|sr)\.P[hml]$', k): q[k[:2]] = dict(q[k[:2]], **{k[3:]: v})
    return q


# ------------------------------------------------------------------------------- fast path (fixed regime)
FAST_OPTS = {'ipopt.print_level': 0, 'print_time': False, 'ipopt.max_iter': 600, 'ipopt.tol': 1e-8, 'ipopt.sb': 'yes',
             'ipopt.bound_relax_factor': 1e-10, 'ipopt.mu_strategy': 'adaptive', 'ipopt.bound_push': 1e-8,
             'ipopt.bound_frac': 1e-8}


class Fast:
    """The plant NLP of the start point, built once (phase regime of that point fixed). Each point is
    solved warm-started and checked with the site flash (Program.audit); a point whose regime no longer
    matches is solved again by rebuilding v10 there (solve_rel)."""
    def __init__(self, L):
        self.L = L
        self.p0, self.m0, self.r0 = start(L)
        P = self.P = Program(self.m0)
        self.keys = list(self.m0.W)
        self.Wf = ca.Function('W', [P.x], [ca.vertcat(*[self.m0.W[k] for k in self.keys])])
        self.solvers = {None: ca.nlpsol('s', 'ipopt', {'x': P.x, 'f': P.n.f, 'g': P.g}, FAST_OPTS)}
        self.xi = {k: P.n.xname.index(k) for k in OPV}

    def solver(self, obj=None, tag=None):
        if tag not in self.solvers:
            self.solvers[tag] = ca.nlpsol('s' + re.sub(r'\W', '_', str(tag)), 'ipopt', {'x': self.P.x, 'f': obj, 'g': self.P.g}, FAST_OPTS)
        return self.solvers[tag]

    def shadow(self):
        """Shadow prices at the base optimum: dJ/d(limit) = -lambda (IPOPT sign), in USD/h per unit of the
        constraint (K, bar, MW, MW/K), for every active constraint kept by plant_active."""
        P = self.P
        l, h = P.bounds((0, 0, 0, 0)); a = P.nn
        S = self.solver()
        sol = S(x0=P.x0, lbx=l[:a], ubx=h[:a], lbg=l[a:], ubg=h[a:])
        lam = np.r_[col(sol['lam_x']), col(sol['lam_g'])]
        v = col(P.V(col(sol['x'])))
        out = {}
        for i in np.where((h > l) & (np.minimum(h - v, v - l) < 1e-5))[0]:
            nm = P.names[i]
            if _KEEP.search(nm) and not _DROP.search(nm):
                out[nm + ('+' if h[i] - v[i] < v[i] - l[i] else '-')] = dict(dJ_dlimit=float(-lam[i] * 1000),
                    limit=float(h[i] if h[i] - v[i] < v[i] - l[i] else l[i]), value=float(v[i]))
        return out

    def solve(self, fix, x0=None, obj=None, tag=None, fallback=True, start_p=None, extra=None, relax=()):
        P = self.P
        l, h = P.bounds((0, 0, 0, 0))
        for k, v in fix.items():
            i = P.n.xname.index(k); l[i] = h[i] = v
        for k in relax:
            i = P.names.index(k); l[i] = -np.inf; h[i] = np.inf
        a = P.nn
        S = self.solver(obj, tag)
        sol = S(x0=P.x0 if x0 is None else x0, lbx=l[:a], ubx=h[:a], lbg=l[a:], ubg=h[a:])
        z = col(sol['x']); st = S.stats()['return_status']
        v = col(P.V(z)); vio = float(max(0., max(l - v), max(v - h)))
        rec = dict(src='fast', status=st, ok=bool(st in ACCEPT and vio < 1e-6), violation=vio)
        if rec['ok']:
            au = P.audit(z)
            rec.update(J=float(P.J(z)), mismatch=[str(t) for t in au['mismatch']], minDT=float(au['minDT']),
                       dW_kW=float(au['dW']) * 1000, prLiq=au['pr_phase'])     # audit dW is in MW
            rec['valid'] = (not au['mismatch']) and abs(rec['dW_kW']) < 1 and au['pr_phase'] in ('L', '2P')
            Wv = col(self.Wf(z)) / 1e6
            rec.update(W=dict(zip(self.keys, Wv.tolist())), W_MW=float(Wv.sum()),
                       x={k: float(z[i]) for k, i in self.xi.items()},
                       active=[P.names[i] + ('+' if h[i] - v[i] < v[i] - l[i] else '-')
                               for i in np.where((h > l) & (np.minimum(h - v, v - l) < 1e-5))[0]
                               if _KEEP.search(P.names[i]) and not _DROP.search(P.names[i])])
            rec['W_loop'] = sum(rec['W'][k] for k in LOOPDEF[self.L]['W'])
            rec['z'] = z
        if fallback and not rec.get('valid'):
            p = with_fix(start_p or reconstruction(self.m0), fix)
            m, r = solve_free(p, extra=extra if extra is not None else self.r0.get('extra', {}), fix=fix,
                              log=print) if obj is None else (None, {})
            if m is not None:
                rr = record(m, r, self.L); rr['src'] = 'rebuild'; rr['fast'] = {k: rec.get(k) for k in ('status', 'valid', 'mismatch')}
                if rr.get('ok'):
                    rr['valid'] = good(rr)
                return None, rr
        return rec.pop('z', None), rec


# ----------------------------------------------------------------------------------------------- tasks
def base(L):
    p0, m0, r0 = start(L)
    d = LOOPDEF[L]
    out = dict(loop=L, nominal=record(m0, r0, L))
    out['sections'] = {s: ev(m0, m0.sec[s]) for s in d['sections'] if s in m0.sec}
    out['cold_ends'] = {s: [float(m0.val(m0.cold[m0.sec[s]['cold']]['Tv'])), float(m0.val(m0.cold[m0.sec[s]['cold']]['Tout']))]
                        for s in d['sections'] if s in m0.sec}
    out['summary'] = {k: r0.get(k) for k in ('J', 'W_MW', 'z', 'P', 'Tng', 'F', 'motors', 'minDT', 'dW_kW', 'prLiq', 'extra')}
    out['feed'] = p0['ng']; out['Tsw'] = p0['Tsw']; out['eta'] = p0['eta']
    out['y'] = {k: xval(m0, k) for k in ('PR.Tmix', 'LR.T2', 'SR1.T2')}   # temperature measurements (K)
    F = Fast(L)
    out['shadow'] = F.shadow()
    out['site_sections'] = [list(s) for s in m0.sections]
    save(f'loop_{L}_base', out)
    print('base', L, out['nominal']['J'], out['nominal']['W_loop'], out['nominal']['active'])


def contour(L):
    d = LOOPDEF[L]
    F = Fast(L)
    a, b = d['axes']
    a0, b0 = xval(F.m0, a), xval(F.m0, b)
    n = d['n']
    A = list(np.linspace(a0 - d['span'][0], a0 + d['span'][0], n))
    B = list(np.linspace(b0 - d['span'][1], b0 + d['span'][1], n))
    ia = ib = n // 2
    z0 = F.P.x0
    pts = {(ia, ib): (z0, dict(record(F.m0, F.r0, L), src='base', valid=True))}

    def go(i, j, frm):
        if not pts[frm][1].get('valid') and frm != (ia, ib):     # walking outward past an invalid point
            pts[(i, j)] = (None, dict(src='skipped', ok=False, valid=False, after=list(frm)))
            print(L, 'contour', i, j, 'skipped'); return
        zf = pts[frm][0] if pts[frm][0] is not None else z0
        z, rec = F.solve({a: A[i], b: B[j]}, x0=zf)
        pts[(i, j)] = (z if z is not None else zf, rec)
        print(L, 'contour', i, j, round(A[i], 3), round(B[j], 3), rec.get('src'), rec.get('ok'), rec.get('valid'),
              round(rec.get('J') or float('nan'), 2))
    for step in (1, -1):
        prev = ia
        for i in range(ia + step, n if step > 0 else -1, step):
            go(i, ib, (prev, ib)); prev = i
    for i in range(n):
        for step in (1, -1):
            prev = ib
            for j in range(ib + step, n if step > 0 else -1, step):
                go(i, j, (i, prev)); prev = j
    rows = [dict(i=i, j=j, a=A[i], b=B[j], **rec) for (i, j), (_, rec) in pts.items()]
    save(f'loop_{L}_contour', dict(loop=L, axes=[a, b], A=A, B=B, J0=F.r0['J'], x0={a: a0, b: b0}, points=rows))


def sweep(L):
    d = LOOPDEF[L]
    F = Fast(L)
    k = d['main']
    k0 = xval(F.m0, k)
    rows = [dict(v=k0, **dict(record(F.m0, F.r0, L), src='base', valid=True))]
    for sgn in (1, -1):
        zf = F.P.x0
        for t in np.linspace(d['mainspan'] / 8, d['mainspan'], 8):
            v = k0 + sgn * t
            z, rec = F.solve({k: v}, x0=zf)
            rows.append(dict(v=v, **rec))
            print(L, 'sweep', k, round(v, 3), rec.get('src'), rec.get('ok'), rec.get('valid'), round(rec.get('J') or float('nan'), 2), rec.get('active'))
            if not rec.get('ok'): break
            if z is not None: zf = z
    rows.sort(key=lambda t: t['v'])
    save(f'loop_{L}_sweep', dict(loop=L, var=k, v0=k0, J0=F.r0['J'], points=rows))


def coupling(L):
    """Pak Risvan's 4 Dec rule. (1) Price of each coupling variable c of this loop: the power of the other
    loops when c is fixed at c* +- delta and every other variable is re-optimised on the plant cost.
    (2) The loop alone: every operating variable of the other loops is fixed at the plant optimum; the loop
    minimises its own compressor power plus the priced coupling terms, for 0, 0.7, 1.0 and 1.3 times the
    price. If the optimum and its active set stay put between 0.7 and 1.3, the loop is separable with that
    price (its cost function is its own power plus a linear interface term); if they move, the loop is
    coupled and is optimised inside the plant model."""
    d = LOOPDEF[L]
    F = Fast(L)
    x0 = {k: xval(F.m0, k) for k in OPV}
    W0 = {k: float(F.m0.val(F.m0.W[k])) / 1e6 for k in F.m0.W}
    Wown0 = sum(W0[k] for k in d['W'])
    prices, fd = {}, {}
    for c, dl in d['couple'].items():
        delta = dl if c.startswith('Tng') else dl * x0[c]
        res = []
        for s_ in (-1, 1):
            z, rec = F.solve({c: x0[c] + s_ * delta})
            rec.pop('z', None); res.append(rec)
            print(L, 'price', c, s_, rec.get('src'), rec.get('valid'), rec.get('W_MW'), rec.get('W_loop'))
        if all(t.get('valid') for t in res):
            Wo = [t['W_MW'] - t['W_loop'] for t in res]
            prices[c] = (Wo[1] - Wo[0]) / (2 * delta)          # MW of the other loops per unit of c (K or mol/s)
            fd[c] = dict(delta=delta, minus=res[0], plus=res[1], dJdc_plant=(res[1]['J'] - res[0]['J']) / (2 * delta))
    others = [k for k in OPV if k not in d['own']]
    fix = {k: x0[k] for k in others}
    Wown = sum(F.m0.W[k] for k in d['W']) / 1e6
    own = {}
    for f in (0.0, 0.7, 1.0, 1.3):
        obj = Wown
        for c, v in prices.items():
            obj = obj + f * v * F.P.x[F.P.n.xname.index(c)]
        z, rec = F.solve(fix, obj=obj, tag=f'own{f}', fallback=False)
        if not rec.get('ok'):                                  # retry through the rebuild path
            z, rec = F.solve(fix, obj=obj, tag=f'own{f}', fallback=True)
        rec.pop('z', None); own[str(f)] = rec
        print(L, 'own', f, rec.get('ok'), rec.get('valid'), rec.get('J'), {k: round(rec.get('x', {}).get(k, float('nan')), 3) for k in d['own']}, rec.get('active'))
    # (3) the same with the operating limits of the other loops released (their equations and every
    # temperature-approach limit kept): the loop then sees only its own constraints and the price.
    OTHERS_LIM = {'pr': ['lr.superheat', 'sr.superheat', 'LCHX.UA', 'SCHX.UA', 'lr.motor', 'sr.motor'],
                  'lr': ['pr1.superheat', 'pr2.superheat', 'sr.superheat', 'NGPC-MP.UA', 'NGPC-LP.UA', 'SCHX.UA', 'pr.motor', 'sr.motor', 'pr.cond'],
                  'sr': ['pr1.superheat', 'pr2.superheat', 'lr.superheat', 'NGPC-MP.UA', 'NGPC-LP.UA', 'LCHX.UA', 'pr.motor', 'lr.motor', 'pr.cond']}[L]
    rel = [k for k in OTHERS_LIM if k in F.P.names]
    own_rel = {}
    for f in (0.0, 0.7, 1.0, 1.3):
        obj = Wown
        for c, v in prices.items():
            obj = obj + f * v * F.P.x[F.P.n.xname.index(c)]
        z, rec = F.solve(fix, obj=obj, tag=f'own{f}', fallback=False, relax=rel)
        rec.pop('z', None); own_rel[str(f)] = rec
        print(L, 'own-released', f, rec.get('status'), rec.get('valid'), rec.get('J'), {k: round(rec.get('x', {}).get(k, float('nan')), 3) for k in d['own']}, rec.get('active'))
    # (4) the loop's own power against each coupling variable with the other loops held (limits released)
    slope = {}
    for c in prices:
        dc = 0.5 if c.startswith('Tng') else 0.005 * x0[c]
        vals = {}
        for s_ in (-2, -1, 1):
            z, rec = F.solve(dict(fix, **{c: x0[c] + s_ * dc}), obj=Wown, tag='wown', fallback=False, relax=rel)
            if rec.get('ok'): vals[s_] = sum(rec['W'][k] for k in d['W'])
        if -1 in vals and -2 in vals:
            slope[c] = dict(step=dc, values={str(k): v for k, v in vals.items()}, dWown_dc=(vals[-1] - vals[-2]) / dc)
        print(L, 'own-slope', c, slope.get(c))
    save(f'loop_{L}_coupling', dict(loop=L, method=coupling.__doc__, x0=x0, W0=W0, Wown0=Wown0, prices=prices, fd=fd,
                                    own=own, own_released=own_rel, released=rel, others_fixed=others, own_slope=slope))


def multistart(L='pr'):
    """Plant multistart at the corrected base, as control.Program.multistart (30 starts, the 12 temperatures
    and pressures moved by up to 0.8 K / 0.1-1 bar times 1, 2, 3), solved with the 600-iteration NLP and
    checked with the site flash. One run serves every loop document."""
    F = Fast(L)
    P = F.P
    lab = ['Tng1', 'Tng2', 'Tng3', 'Tng4', 'pr.Ph', 'pr.Pm', 'pr.Pl', 'lr.Ph', 'lr.Pl', 'sr.Ph', 'sr.Pm', 'sr.Pl']
    idx = [P.names.index(k) for k in lab]
    rng = np.random.default_rng(2627)
    runs = []
    for i in range(30):
        x = P.x0.copy()
        fac = (i // 10 + 1)
        x[idx] += rng.uniform(-1., 1., len(idx)) * fac * np.array([.8, .8, .8, .3, .6, .25, .12, .6, .10, 1., .8, .12])
        x = np.clip(x, P.lo[:P.nn], P.hi[:P.nn])
        z, rec = F.solve({}, x0=x, fallback=False)
        rec.update(n=i + 1, start=dict(zip(lab, x[idx].tolist())))
        runs.append(rec)
        print('multistart', i + 1, rec.get('status'), rec.get('valid'), round(rec.get('J') or float('nan'), 3))
    save('multistart_released', dict(labels=lab, J0=F.r0['J'], runs=runs))


CAND = {'pr': ['Tng1', 'Tng2', 'pr.Pm', 'pr.Pl', 'F.pr1', 'F.pr2', 'PR.Tmix', 'F.pr1/F.ng', 'F.pr2/F.ng'],
        'lr': ['Tng3', 'lr.Ph', 'lr.Pl', 'F.lr', 'LR.T2', 'F.lr/F.ng'],
        'sr': ['sr.Pm', 'sr.Pl', 'F.sr', 'SR1.T2', 'F.sr/F.ng']}
NFREE = {'pr': 2, 'lr': 1, 'sr': 1}


class Ext:
    """control.Local with the feed flow added to the measurements, so that a flow ratio F/F_ng (held by a
    ratio controller) is a candidate CV: c = F - r0*F_ng, linear in the states, nominal value 0."""
    def __init__(self, P):
        self.P = P
        self.Lc = Lc = Local(P)
        self.ifeed = P.ids[0]
        self.names = Lc.names + ['F.ng']
        self.sel = Lc.sel + [self.ifeed]
        self.S = np.eye(P.nn)[self.sel]
        self.y0 = np.r_[Lc.y0, P.x0[self.ifeed]]
        k = Lc.free
        self.Gy = np.r_[Lc.Gy, np.zeros((1, k))]
        self.F = np.r_[Lc.F, [[Lc.dscale[0], 0., 0., 0.]]]
        self.sigma = np.r_[Lc.sigma, .01 * self.y0[-1]]
        self.A = self.F @ self.F.T + np.diag(self.sigma ** 2)
        self.Juu = Lc.Juu
        self.R = np.linalg.cholesky(Lc.Juu)

    def row(self, c):
        e = np.zeros(len(self.names))
        if '/' in c:
            num = c.split('/')[0]
            e[self.names.index(num)] = 1.; e[-1] = -self.y0[self.names.index(num)] / self.y0[-1]
        else:
            e[self.names.index(c)] = 1.
        return e

    def metric(self, cvs):
        Hs = np.array([self.row(c) for c in cvs])
        G = Hs @ self.Gy
        if np.linalg.cond(G) > 1e7: return None
        h = np.linalg.solve(G, Hs)
        v = h @ self.A @ h.T
        return float(np.trace(v @ self.Juu) / 2), float(np.linalg.eigvalsh(self.R.T @ v @ self.R)[-1] / 2)

    def designH(self):
        H = np.linalg.solve(self.A, self.Gy).T
        H = np.linalg.solve(H @ self.Gy, H)
        v = H @ self.A @ H.T
        return H, (float(np.trace(v @ self.Juu) / 2), float(np.linalg.eigvalsh(self.R.T @ v @ self.R)[-1] / 2))

    def simulate(self, H, d):
        """As Local.simulate (active constraints at their limits, H y held at its nominal value, Newton)."""
        P, Lc = self.P, self.Lc
        l, h = P.bounds(d)
        z = P.x0.copy()
        t = Lc.t0.copy()
        for i in P.ids + [P.ic]: t[list(Lc.idx).index(i)] = l[i]
        target = H @ self.y0
        J = csc_matrix(H @ self.S)
        for _ in range(20):
            err = np.r_[col(Lc.E(z)) - t, H @ z[self.sel] - target]
            if max(abs(err)) < 1e-8: return z
            if not np.isfinite(err).all(): return None
            try: z -= splu(stack([Lc.a(z).sparse(), J], format='csc')).solve(err)
            except RuntimeError: return None
        return None


def soc(L):
    """Exact local method (Alstad, Skogestad & Hori 2009) at the corrected base: 12 active constraints held,
    4 unconstrained directions (PR 2, LR 1, SR 1). Candidates: the loop's measurements and the flow ratios
    F/F_ng. Every choice of 2 PR + 1 LR + 1 SR candidates is scored with the average and worst-case loss
    (disturbances scaled as control.Local; noise 1 K, 0.2 bar on low pressures, 1 % on flows). The best
    sets and the combination H of all measurements are then checked nonlinearly: CVs held at their nominal
    values against the re-optimised plant for the eight disturbances of DSET."""
    F = Fast(L)
    P = F.P
    X = Ext(P)
    rows = []
    for pr2 in itertools.combinations(CAND['pr'], NFREE['pr']):
        for lr1 in CAND['lr']:
            for sr1 in CAND['sr']:
                cv = list(pr2) + [lr1, sr1]
                mt = X.metric(cv)
                if mt: rows.append(dict(cv=cv, avg=mt[0], worst=mt[1]))
    rows.sort(key=lambda t: t['avg'])
    H, Hm = X.designH()
    FN = float(P.x0[X.ifeed])
    cases = [('nominal', (0, 0, 0, 0))] + DSET
    opt = {}
    for tag, dd in cases:
        dv = [dd[0] * FN, dd[1], dd[2], dd[3]]
        z, info = P.solve(dv)
        au = P.audit(z) if info['ok'] else {}
        opt[tag] = dict(J=info['J'], ok=info['ok'], d=dv, mismatch=[str(t) for t in au.get('mismatch', [])])
    checks = []
    for t in rows[:8] + [dict(cv='H', avg=Hm[0], worst=Hm[1])]:
        Hs = H if t['cv'] == 'H' else np.array([X.row(c) for c in t['cv']])
        loss = {}
        for tag, dd in cases:
            z = X.simulate(Hs, opt[tag]['d'])
            loss[tag] = None if z is None else float(P.J(z)) - opt[tag]['J']
        checks.append(dict(cv=t['cv'], avg=t['avg'], worst=t['worst'], loss=loss))
        print(L, 'soc', t['cv'], round(t['avg'], 2), {k: (round(v, 2) if v is not None else None) for k, v in loss.items()})
    best = rows[0]['cv']
    loopbest = {}
    for k, idx in (('pr', [0, 1]), ('lr', [2]), ('sr', [3])):
        loopbest[k] = [dict(cv=[r_['cv'][j] for j in idx], avg=r_['avg'], worst=r_['worst']) for r_ in rows
                       if all(r_['cv'][j] == best[j] for j in range(4) if j not in idx)]
    save(f'loop_{L}_soc', dict(loop=L, method=soc.__doc__, names=X.names, free=X.Lc.free, eig=np.linalg.eigvalsh(X.Juu).tolist(),
                               basis=X.Lc.data['independent'], noise=dict(zip(X.names, X.sigma.tolist())), ranking=rows[:60],
                               n_sets=len(rows), H=dict(metrics=list(Hm), H=H.tolist()), optimum=opt,
                               nonlinear=checks, per_loop=loopbest, active=X.Lc.data['active'],
                               single_best={k: sorted(v, key=lambda t: t['avg'])[:6] for k, v in loopbest.items()}))


def repair(L, which='contour'):
    """Second pass over a map or sweep: (1) a point held by a phase guard (a '.valid' constraint active) is
    solved again with the binding guards released (solve_free, LESSONS 13) and replaced if valid and cheaper;
    (2) an isolated outlier (more than 3 times its worst valid neighbour and 50 USD/h above it) is solved
    again from each valid neighbour's solution."""
    F = Fast(L)
    D = load(f'loop_{L}_{which}')
    pts = D['points']
    key = (lambda p: (p['i'], p['j'])) if which == 'contour' else (lambda p: round(p['v'], 6))
    J0 = D['J0']
    by = {key(p): p for p in pts}
    axes = D['axes'] if which == 'contour' else [D['var']]
    def fixof(p):
        return {axes[0]: p['a'], axes[1]: p['b']} if which == 'contour' else {axes[0]: p['v']}
    changed = 0
    for p in pts:
        if not p.get('valid') or p.get('src') == 'base': continue
        guards = [c for c in p.get('active', []) if 'valid' in c]
        if not guards: continue
        fx = fixof(p)
        m, r = solve_free(with_fix(reconstruction(F.m0), fx), extra=F.r0.get('extra', {}), fix=fx, log=print)
        rec = record(m, r, L)
        if rec.get('ok'): rec['valid'] = good(rec)
        print(L, 'repair-guard', key(p), guards, round(p['J'] - J0, 2), '->', rec.get('valid'), round((rec.get('J') or float('nan')) - J0, 2))
        if rec.get('valid') and rec['J'] < p['J'] - 1e-3:
            rec.update({k: p[k] for k in ('i', 'j', 'a', 'b', 'v') if k in p}); rec['src'] = 'repair-release'; rec['was'] = p['J']
            p.clear(); p.update(rec); changed += 1
    if which == 'contour':
        for p in pts:
            if not p.get('valid'): continue
            nb = [by.get((p['i'] + di, p['j'] + dj)) for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1))]
            nb = [q for q in nb if q and q.get('valid')]
            if not nb: continue
            worst = max(q['J'] - J0 for q in nb)
            dJ = p['J'] - J0
            if dJ > 3 * max(worst, 1.) and dJ > worst + 50:
                best = None
                for q in nb:
                    zq, rq = F.solve(fixof(q), fallback=False)
                    if zq is None or not rq.get('valid'): continue
                    z, rec = F.solve(fixof(p), x0=zq, fallback=False)
                    if rec.get('valid') and (best is None or rec['J'] < best['J']): rec.pop('z', None); best = rec
                print(L, 'repair-outlier', key(p), round(dJ, 2), '->', None if best is None else round(best['J'] - J0, 2))
                if best and best['J'] < p['J'] - 1e-3 and best['J'] - J0 <= 3 * max(worst, 1.) + 50:
                    best.update({k: p[k] for k in ('i', 'j', 'a', 'b')}); best['src'] = 'repair-neighbour'; best['was'] = p['J']
                    p.clear(); p.update(best); changed += 1
                else:
                    p['valid'] = False; p['src'] = 'outlier'; changed += 1
    else:
        v0 = D['v0']
        for side in (1, -1):
            seq = sorted([p for p in pts if (p['v'] - v0) * side > 1e-9], key=lambda p: abs(p['v'] - v0))
            prev, dead = 0.0, False
            for p in seq:
                if dead or not p.get('valid'):
                    dead = True
                    if p.get('valid'): p['valid'] = False; p['src'] = 'beyond'; changed += 1
                    continue
                dJ = p['J'] - J0
                if dJ > max(3 * max(prev, 1.), prev + 50):
                    p['valid'] = False; p['src'] = 'outlier'; dead = True; changed += 1
                    continue
                prev = dJ
    D['repaired'] = changed
    save(f'loop_{L}_{which}', D)
    print('repaired', changed)


def sens(L):
    """Sensitivity cases of the open assumptions (context/research/2026-12-16-hammerfest-assumptions.md), each by
    continuation in equal steps from the corrected base; every step is kept."""
    p0, m0, r0 = start(L)
    cases = {'pr': [('eta0.90', 'eta', 0.90, 1)],
             'sr': [('sr_as_operated', 'zsr', [0.111, 0.535, 0.354, 0.0], 4), ('srPl4.1', 'srPl', 4.1, 4)],
             'lr': [('lrmotor31', 'rated', 31.0, 2), ('lrmotor33', 'rated', 33.0, 2)]}[L]
    import plant as _pl
    rated0 = float(_pl.RATED[1])
    out = {}
    for tag, kind, val, steps in cases:
        p, ex = reconstruction(m0), dict(r0.get('extra', {}))
        z0 = np.asarray(p['sr']['z'], float); pl0 = xval(m0, 'sr.Pl')
        trail = []
        for k in range(1, steps + 1):
            q = deepcopy(p); fix = None
            if kind == 'eta': q['eta'] = val
            if kind == 'zsr': q['sr'] = dict(q['sr'], z=(z0 + (np.asarray(val) - z0) * k / steps).tolist())
            if kind == 'rated':
                _pl.RATED[1] = rated0 + (val - rated0) * k / steps
            if kind == 'srPl':
                fix = {'sr.Pl': pl0 + (val - pl0) * k / steps}; q = with_fix(q, fix)
            m, r = solve_free(q, extra=ex, fix=fix, log=print)
            ok = bool(r.get('ok')); v = good(r) if ok else False
            st = dict(step=k, ok=ok, valid=v, J=r.get('J'))
            if kind == 'zsr': st['z'] = q['sr']['z']
            if fix: st['fix'] = fix
            if kind == 'rated': st['rated'] = float(_pl.RATED[1])
            if ok: st.update(x={kk: xval(m, kk) for kk in OPV}, W_MW=r.get('W_MW'), active=plant_active(m))
            trail.append(st)
            print(L, 'sens', tag, k, ok, v, r.get('J'))
            if not ok: break
            p, ex = reconstruction(m), r.get('extra', {})
        out[tag] = dict(steps=trail, target=val)
        _pl.RATED[1] = rated0
    save(f'loop_{L}_sens', out)


def opcheck(L='sr'):
    """Plant data check (Havtil 2023): SR liquid at the leak point upstream of turbine 25-CT-101, about 43 barg and
    -151 C (pp. 3, 11, 14); receiver 25-VD-114 about 3.1 barg and -157 C (p. 10). Expansion from the first state to
    4.1 bar absolute by valve (isenthalpic) and by expander (eta 0.81-0.89), Peng-Robinson flash of the site model,
    for the design and the as-operated SR composition. Also the SR temperature after the valve of model v10 (liquid at
    T_ng,4 and P_SR,h) at the model suction pressure and at the first step of the suction-pressure case."""
    from optim.mfc import site
    B = load(f'loop_{L}_base')
    x = B['nominal']['x']
    zd = B['summary']['z']['sr']
    zo = [0.11, 0.53, 0.35, 0.]; zo = [v / sum(zo) for v in zo]
    out = dict(method=opcheck.__doc__, P1_bar=43. + 1.013, T1_C=-151., P2_bar=3.1 + 1.013, reported_C=-157., cases={})
    for tag, z in (('design', zd), ('as_operated', zo)):
        T1, P1, P2 = K0 - 151., out['P1_bar'] * 1e5, out['P2_bar'] * 1e5
        c = site.compress([(z, T1, P1, P2, 0.85)])[0]; h1 = c['h1']; T2s = c['T2s']
        h2s = site.flash([(z, T2s, P2)])[0]['H']
        r = {'z': z, 'valve_C': site.ph([(z, P2, h1)])[0]['T'] - K0, 'isentropic_C': T2s - K0}
        for e in (0.81, 0.85, 0.89):
            r[f'expander_{e}_C'] = site.ph([(z, P2, h1 - e * (h1 - h2s))])[0]['T'] - K0
        out['cases'][tag] = r
    hl = site.flash([(zd, x['Tng4'], x['sr.Ph'] * 1e5)])[0]['H']
    pl0 = x['sr.Pl']; pl1 = pl0 + (4.1 - pl0) / 4
    out['valve_model'] = {f'{pl:.3f}': site.ph([(zd, pl * 1e5, hl)])[0]['T'] - K0 for pl in (pl0, pl1, 4.1)}
    save(f'loop_{L}_opcheck', out)
    print(json.dumps(out['cases'], indent=1), out['valve_model'])


def rebase(L=None):
    """Corrected mode I base for the loop and composition studies, solved from the regime optimum (results/regime.json,
    guards released by regime.derive rule 3, motor ratings at the shaft) and saved as results/mode_I_released.json."""
    R = load('regime')
    m, r = solve_at(R['point'], log=print)
    assert r.get('ok') and good(r), r
    save('mode_I_released', dict(p=reconstruction(m), extra={}, r=r, active=plant_active(m)))
    print('rebase', r['J'], r['W_MW'], plant_active(m))


def feedT(L=None):
    """Downstream price of the gas temperature delivered by the feed seawater cooler (equipment 01): plant power and cost
    at the corrected mode I point with the gas inlet temperature moved, every operating variable re-optimised, by
    continuation from 12 C in both directions."""
    p0, m0, r0 = start(L)
    rows = [dict(dT=0., J=r0['J'], W_MW=r0['W_MW'], valid=True)]
    for sgn in (1, -1):
        p, ex = reconstruction(m0), dict(r0.get('extra', {}))
        for dT in (2., 5., 9., 14.) if sgn > 0 else (2., 5.):
            q = deepcopy(p); q['ng'] = dict(q['ng'], T=p0['ng']['T'] + sgn * dT)
            m, r = solve_free(q, extra=ex, log=print)
            ok = bool(r.get('ok')) and good(r)
            rows.append(dict(dT=sgn * dT, J=r.get('J'), W_MW=r.get('W_MW'), valid=ok, active=plant_active(m) if r.get('ok') else None))
            print('feedT', sgn * dT, ok, r.get('J'), r.get('W_MW'))
            if not ok: break
            p, ex = reconstruction(m), r.get('extra', {})
    rows.sort(key=lambda t: t['dT'])
    save('feed_temperature', dict(method=feedT.__doc__, T0_C=12.0, points=rows))


if __name__ == '__main__':
    t0 = time.perf_counter()
    L, task = sys.argv[1], sys.argv[2]
    if task.startswith('repair'):
        repair(L, task.split('-')[1] if '-' in task else 'contour'); print('done', L, task, round(time.perf_counter() - t0, 1), 's'); sys.exit()
    dict(base=base, contour=contour, sweep=sweep, coupling=coupling, multistart=multistart, soc=soc, sens=sens, opcheck=opcheck, rebase=rebase, feedT=feedT)[task](L)
    print('done', L, task, round(time.perf_counter() - t0, 1), 's')
