"""WS3 driver: plant cost as a sum of loop-subsystem costs (steps 1-4). Uses ws3_core.Decomp.

  python3 -I ws3_run.py cases            # steps 1-2: sum check, separate optima, groupings, all cases
  python3 -I ws3_run.py admm <case>      # step 3: price-coordinated (ADMM) decomposition at one case
  python3 -I ws3_run.py prices           # step 4: interface prices (multipliers and finite differences)

Cases: modeI, tsw9, tsw15 (cooler outlet Tsw 9 / 15 C = seawater 3 / 9 C), feed+5, feed-5.
Every case model is built from the mode I regime optimum (results/mode_I_released.json) at the disturbed point,
with the warm-case start rule (PR discharge raised to plant.pr_limit + 0.02 bar when below it, ws6_sens.case).
Output: results/ws3/<name>.json (never an existing v10 results file).
"""
import sys, pathlib, json, time, functools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from copy import deepcopy
import numpy as np
import casadi as ca
from basis import choose
choose('PR')
import plant
from composition import at_d
import loops
import ws3_core as W
from ws3_core import Decomp, SUBS, Y, UNIT, OPTS, save3, load3, structure
from control import col
from study import ACCEPT
print = functools.partial(print, flush=True)

CASES = {'modeI': (0, 0, 0, 0), 'tsw9': (0, -3.0, 0, 0), 'tsw15': (0, 3.0, 0, 0),
         'feed+5': (0.05, 0, 0, 0), 'feed-5': (-0.05, 0, 0, 0)}
FLOWS = ('F.lr', 'F.sr')
SC = {'Tng2': 1.0, 'Tng3': 1.0, 'F.lr': 50.0, 'F.sr': 50.0, 'lr.Ph': 0.5, 'sr.Ph': 0.5}   # scaling of copies
GROUPINGS = {   # exchanger-merged groupings: interface set and boundary blocks removed to split the plant
    'PR | LR+SR': (['Tng2', 'F.lr', 'F.sr', 'lr.Ph', 'sr.Ph'], ['ng.b2', 'lr.b2', 'sr.b2']),
    'PR+LR | SR': (['Tng3', 'F.sr', 'sr.Ph'], ['ng.b3', 'sr.b3']),
    'PR | LR | SR': (Y, W.DBLK),
}


def case_model(name):
    """Centralised optimum of the v10 plant at case `name` (Peng-Robinson, regime start, warm-case rule)."""
    B = loops.load('mode_I_released')
    p = at_d(B['p'], CASES[name])
    lim = plant.pr_limit(p)
    if p['pr']['Ph'] < lim - 1e-3: p['pr'] = dict(p['pr'], Ph=lim + 0.02)
    m, r = loops.solve_free(p, extra=B['extra'], log=print)
    assert r.get('ok'), (name, r.get('status'))
    return m, r, p


def ybar_of(D, z):
    return {y: float(z[i]) for y, i in zip(Y, D.iY)}


def nominal(y0, name):
    """Interfaces held at the mode I optimum; refrigerant flows kept at the mode I ratio to the feed
    (the ratio controls FF-1/2 hold F/F_ng), temperatures and pressures at their mode I values."""
    f = 1 + CASES[name][0]
    return {y: v * f if y in FLOWS else v for y, v in y0.items()}


def plant_solver(D):
    if not hasattr(D, '_ps'):
        n = D.P.n
        D._ps = ca.nlpsol('plant', 'ipopt', {'x': D.P.x, 'f': n.f, 'g': D.P.g}, OPTS)
    return D._ps


def plant_held(D, z0, ybar, which):
    """Plant problem with the interface variables `which` held at ybar (given those, the groups separate,
    so this equals the sum of the groups' separate optima)."""
    S = plant_solver(D)
    l, h = D.bounds()
    a = D.P.nn
    x0 = np.array(z0, float).copy()
    for y in which:
        i = D.xn.index(y); l[i] = h[i] = x0[i] = ybar[y]
    r = S(x0=x0, lbx=l[:a], ubx=h[:a], lbg=l[a:], ubg=h[a:])
    st = S.stats()['return_status']
    z = col(r['x'])
    return z, dict(status=st, ok=st in ACCEPT, J=float(r['f']) * 1000)


def separate(D, z0, ybar):
    """Each subsystem alone with its interfaces held at ybar. Returns parts, sum, prices, assembled check."""
    out, parts, dks = {}, {'base': z0}, {}
    for s in SUBS:
        t = time.time()
        z, yk, dk, o = D.solve_sub(s, 'fixed', z0, ybar)
        o['seconds'] = round(time.time() - t, 1)
        out[s] = o; parts[s] = z; dks[s] = dk
    ok = all(out[s]['ok'] for s in SUBS)
    Jsep = sum(out[s]['J'] for s in SUBS) if ok else None
    za = D.assemble(parts, ybar, {s: dks[s] for s in reversed(SUBS)})
    chk = D.plant_check(za)
    # boundary-block copies: the same state in every subsystem that uses it (Y determines the block)
    dsp = 0.0
    for b in W.DBLK:
        vals = []
        for s in SUBS:
            S = D.sym[s]
            if b in D.Dk[s]:
                vals.append(np.array([dks[s][S['dsrc'].index(i)] for i in D.dvars[b]]))
        if len(vals) > 1: dsp = max(dsp, float(np.max(np.ptp(np.array(vals), axis=0))))
    return dict(sub=out, ok=ok, J_sep=Jsep, assembled=dict(J=chk['J'], violation=chk['violation'], valid=chk.get('valid'),
                Jk=chk['Jk'], active=chk['active']), boundary_copy_spread=dsp), za


def cases():
    res = load3('cases') or {}
    y0 = None
    for name in CASES:
        if name in res and res[name].get('done'):
            if name == 'modeI': y0 = res[name]['ybar_opt']
            continue
        t0 = time.time()
        m, r, p = case_model(name)
        D = Decomp(m)
        z = D.P.n.sol.copy()
        chk = D.plant_check(z)
        yb = ybar_of(D, z)
        if name == 'modeI': y0 = yb
        rec = dict(d=CASES[name], Tsw_C=p['Tsw'], feed_mol_s=p['ng']['F'], J_central=r['J'], J_plant_check=chk['J'],
                   Jk=chk['Jk'], W_MW=chk['W'], sum_Jk=sum(chk['Jk'].values()), active=chk['active'],
                   valid=chk.get('valid'), ybar_opt=yb, Yk=D.Yk, Dk=D.Dk, groups=sorted(D.groups.values()),
                   sizes={D.groups[g]: v for g, v in structure(D.P)['sizes'].items()})
        rec['sum_minus_J'] = rec['sum_Jk'] - rec['J_central']
        print(name, 'J*', round(r['J'], 3), 'sum Jk', round(rec['sum_Jk'], 3), {s: round(v, 2) for s, v in chk['Jk'].items()})
        # (a) interfaces held at this case's own optimum: every separate optimum reproduces its part
        a, _ = separate(D, z, yb)
        rec['held_at_optimum'] = a
        if a['ok']: rec['held_at_optimum']['gap'] = a['J_sep'] - r['J']
        print('  held at own optimum: J_sep', a['J_sep'], {s: (a['sub'][s]['status'][:12], round(a['sub'][s]['J'], 3)) for s in SUBS})
        # (b) interfaces held at the mode I nominal (flows at the mode I ratio to the feed)
        if name != 'modeI':
            yn = nominal(y0, name)
            b, zb = separate(D, z, yn)
            rec['held_at_nominal'] = dict(b, ybar=yn)
            if b['ok']: rec['held_at_nominal']['gap'] = b['J_sep'] - r['J']
            zc, oc = plant_held(D, zb if b['ok'] else z, yn, Y)
            rec['held_at_nominal']['plant_with_Y_held'] = oc
            print('  held at nominal: J_sep', b['J_sep'], 'gap', rec['held_at_nominal'].get('gap'),
                  'plant(Y held)', round(oc['J'], 3), oc['status'][:14],
                  {s: (b['sub'][s]['status'][:12], round(b['sub'][s]['J'], 3)) for s in SUBS})
            # groupings: coupling cost with only the grouping's interface held at the nominal
            gr = {}
            for gname, (Ys, Ds) in GROUPINGS.items():
                st = structure(D.P, Ys, Ds)
                zg, og = plant_held(D, z, yn, Ys)
                gr[gname] = dict(components=sorted(st['groups'].values()), interface=Ys, J=og['J'], status=og['status'],
                                 gap=og['J'] - r['J'] if og['ok'] else None)
                print('   grouping', gname, gr[gname]['components'], round(og['J'], 3), og['status'][:14])
            rec['groupings_held_at_nominal'] = gr
        else:
            gr = {}
            for gname, (Ys, Ds) in GROUPINGS.items():
                st = structure(D.P, Ys, Ds)
                gr[gname] = dict(components=sorted(st['groups'].values()), sizes=list(st['sizes'].values()), interface=Ys)
            rec['groupings'] = gr
        rec['seconds'] = round(time.time() - t0, 1)
        rec['done'] = True
        res[name] = rec
        res['_method'] = __doc__
        res['_command'] = 'cd model/v10 && OMP_NUM_THREADS=1 python3 -I ws3_run.py cases'
        save3('cases', res)
    return res


FRACS = (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0)


def separate_path(D, z, y_from, y_to):
    """Separate optima with the held interface moved in steps from y_from (the case's own optimum, where every
    part is feasible) to y_to, each step started from the previous one. Returns per subsystem the last fraction
    reached and its result; the parts at fraction 1 sum to J_sep."""
    out = {}
    for s in SUBS:
        S = D.sym[s]; zs = np.array(z, float).copy(); last = None
        for t in FRACS:
            yb = {y: y_from[y] + t * (y_to[y] - y_from[y]) for y in Y}
            zn, yk, dk, o = D.solve_sub(s, 'fixed', zs, yb)
            if not o['ok']:
                out[s] = dict(reached=last, failed_at=t, status=o['status'], result=prev if last else None); break
            zs = zn; zs[S['dsrc']] = dk; prev = o; last = t
        else:
            out[s] = dict(reached=1.0, result=prev)
    ok = all(out[s]['reached'] == 1.0 for s in SUBS)
    return dict(sub=out, ok=ok, J_sep=sum(out[s]['result']['J'] for s in SUBS) if ok else None)


def plant_held_path(D, z, y_from, y_to, which):
    zs = np.array(z, float).copy(); last = None; o = None
    for t in FRACS:
        yb = {y: y_from[y] + t * (y_to[y] - y_from[y]) for y in Y}
        zn, o = plant_held(D, zs, yb, which)
        if not o['ok']: return dict(o, reached=last, failed_at=t)
        zs = zn; last = t
    return dict(o, reached=1.0)


def nominal_path(names=None):
    """Held-at-nominal separate optima and groupings by continuation from the case's own optimum."""
    res = load3('cases')
    y0 = res['modeI']['ybar_opt']
    for name in names or [c for c in CASES if c != 'modeI']:
        m, r, p = case_model(name)
        D = Decomp(m)
        z = D.P.n.sol.copy()
        ys = ybar_of(D, z); yn = nominal(y0, name)
        a = separate_path(D, z, ys, yn)
        if a['ok']: a['gap'] = a['J_sep'] - r['J']
        print(name, 'path: J_sep', a['J_sep'], 'gap', a.get('gap'), {s: (a['sub'][s]['reached'], a['sub'][s].get('status')) for s in SUBS})
        gr = {}
        for gname, (Ys, Ds) in GROUPINGS.items():
            o = plant_held_path(D, z, ys, yn, Ys)
            gr[gname] = dict(J=o['J'], status=o['status'], reached=o['reached'], gap=o['J'] - r['J'] if o['reached'] == 1.0 else None)
            print('   grouping', gname, gr[gname])
        res = load3('cases')
        res[name]['held_at_nominal_path'] = a
        res[name]['groupings_held_at_nominal_path'] = gr
        save3('cases', res)


def held_rebuild(names=None):
    """Plant optimum with interface sets held at the mode I nominal, the model rebuilt at the held point with the
    phase regime updated (loops.solve_free with fix): given the held interfaces the groups separate, so this is the
    sum of the groups' separate optima, free of the fixed-regime limitation of the subsystem solves."""
    res = load3('cases')
    y0 = res['modeI']['ybar_opt']
    B = loops.load('mode_I_released')
    for name in names or [c for c in CASES if c != 'modeI']:
        yn = nominal(y0, name)
        out = {}
        for gname, (Ys, Ds) in GROUPINGS.items():
            p = at_d(B['p'], CASES[name])
            fix = {y: yn[y] for y in Ys}
            p = loops.with_fix(p, fix)
            lim = plant.pr_limit(p)
            if p['pr']['Ph'] < lim - 1e-3: p['pr'] = dict(p['pr'], Ph=lim + 0.02)
            try:
                m, r = loops.solve_free(p, extra=B['extra'], fix=fix, log=lambda *a: None)
                ok = bool(r.get('ok')); J = r.get('J') if ok else None
                out[gname] = dict(ok=ok, valid=r.get('valid'), status=r.get('status'), J=J,
                                  gap=J - res[name]['J_central'] if ok else None, active=r.get('active'))
            except Exception as e:
                out[gname] = dict(ok=False, error=str(e)[:200])
            print(name, gname, {k: out[gname].get(k) for k in ('ok', 'valid', 'status', 'J', 'gap')})
        res = load3('cases')
        res[name]['held_at_nominal_rebuilt'] = out
        save3('cases', res)


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'cases'
    if what == 'cases': cases()
    elif what == 'path': nominal_path(sys.argv[2:] or None)
    elif what == 'rebuilt': held_rebuild(sys.argv[2:] or None)
    elif what == 'admm':
        import ws3_admm; a = sys.argv[2:]
        ws3_admm.run(a[0] if a else 'modeI', **(dict(sched=a[1], rho_max=float(a[2]), maxit=int(a[3])) if len(a) > 3 else {}))
    elif what == 'prices':
        import ws3_prices; ws3_prices.run(sys.argv[2:] or None)
