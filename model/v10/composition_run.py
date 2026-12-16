"""Phase 2c/2d runs: J*(x) by rebuilt models (robust to phase changes), make-up directions, contour maps,
composition optimum per loop and for all loops, disturbances.
python3 composition_run.py grid | ff3 | contour lr|sr | curve | opt all|pr|lr|sr | dist"""
import sys, functools, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from composition import *
print = functools.partial(print, flush=True)

S27_SITE = [0.0, 0.9131, 0.0586, 0.0283]      # src/model.js zS27 (J&S feed without N2), superseded below


def base_point():
    """Start point of every study: the corrected mode I optimum (results/mode_I_released.json, made by loops.py rebase).
    The released phase regime (regime.derive rule 3) does not always converge from the design start."""
    f = ROOT / 'results' / 'mode_I_released.json'
    return json.loads(f.read_text())['p'] if f.exists() else design()


def s27(p):
    """System 27 stream = liquefaction product without nitrogen (Pak Risvan, 28 Nov). Inside the model
    boundary the product has the feed composition, so: v10 feed with N2 removed [ASUMSI: NRU removes
    N2 only]."""
    z = np.array(p['ng']['z'], float); z[0] = 0.0
    return (z / z.sum()).tolist()


def grid():
    p0 = base_point()
    m0, r0 = solve_at(p0, log=print)
    print('nominal', r0['ok'], r0['valid'], round(r0['J'], 3), round(r0['W_MW'], 5))
    rows = dict(nominal=r0, swaps=[], makeup=[])
    z0 = {c: list(p0[c]['z']) for c in LOOPS}
    eps = 0.005
    for c in LOOPS:
        pres = [i for i in range(4) if z0[c][i] > 0]
        ref = max(pres, key=lambda i: z0[c][i])
        for i in pres:
            if i == ref: continue
            r = dict(loop=c, up=COMP[i], down=COMP[ref], eps=eps, points={})
            for k in (-2, -1, 1, 2):
                z = dict(z0); z[c] = swap(z0[c], i, ref, k * eps)
                if z[c] is None: continue
                m, o = solve_at(with_z(p0, z), log=print)
                r['points'][k * eps] = o
                print(c, COMP[i], 'vs', COMP[ref], k * eps, o.get('ok'), o.get('valid'), round(o.get('J', float('nan')), 3))
            rows['swaps'].append(r)
            save('composition_grid', dict(method=__doc__, z0=z0, **rows))
    srcs = {'lr': ('FF-1', p0['ng']['z']), 'sr': ('FF-2', p0['ng']['z']), 'pr': ('FF-3', S27_SITE)}
    for c in LOOPS:
        tag, zs = srcs[c]
        zr = restrict(zs, z0[c]) if c != 'pr' else zs
        r = dict(loop=c, tag=tag, source=zs, direction=zr, points=[])
        for th in (0.0025, 0.005, 0.01, 0.02, 0.04):
            z = dict(z0); z[c] = mix(z0[c], zr, th)
            m, o = solve_at(with_z(p0, z), log=print)
            o['theta'] = th; r['points'].append(o)
            print(tag, c, th, o.get('ok'), o.get('valid'), round(o.get('J', float('nan')), 3), o.get('z', {}).get(c))
        rows['makeup'].append(r)
        save('composition_grid', dict(method=__doc__, z0=z0, **rows))


def makeup():
    """Make-up directions by continuation (each theta starts from the previous point) with guard release:
    FF-1 (NG, restricted to the LR support), FF-2 (NG, restricted to the SR support), FF-3 (System 27 =
    N2-free product, C1 enters the PR)."""
    p0 = base_point()
    z0 = {c: list(p0[c]['z']) for c in LOOPS}
    m0, r0 = solve_at(p0, log=print)
    out = dict(nominal=r0, directions=[])
    for c, tag, zs in (('pr', 'FF-3', s27(p0)), ('lr', 'FF-1', p0['ng']['z']), ('sr', 'FF-2', p0['ng']['z'])):
        zr = zs if c == 'pr' else restrict(zs, z0[c])
        r = dict(loop=c, tag=tag, source=zs, direction=zr, points=[])
        p, ex = deepcopy(p0), {}
        for th in (0.001, 0.0025, 0.005, 0.0075, 0.01, 0.015, 0.02, 0.03, 0.04):
            z = dict(z0); z[c] = mix(z0[c], zr, th)
            m, o = solve_rel(with_z(p, z), extra=ex, log=print)
            o['theta'] = th; r['points'].append(o)
            print(tag, c, th, o.get('ok'), o.get('valid'), round(o.get('J', float('nan')) - r0['J'], 3), [round(v, 5) for v in z[c]])
            if o.get('ok'): p, ex = reconstruction(m), o['extra']
        out['directions'].append(r)
        save('composition_makeup', dict(method=makeup.__doc__, z0=z0, **out))


def cont(c, a_i, b_i, ref, A, B):
    """J* on a 2-D composition plane of loop c: x = x0 + a (e_ai - e_ref) + b (e_bi - e_ref).
    Continuation: the b = 0 line outward from the nominal, then every a-line outward in b."""
    p0 = base_point()
    z0 = {k: list(p0[k]['z']) for k in LOOPS}
    m0, r0 = solve_at(p0, log=print)
    pts = {(0.0, 0.0): (reconstruction(m0), {}, r0)}

    def zab(a, b):
        z = np.asarray(z0[c], float).copy(); z[a_i] += a; z[b_i] += b; z[ref] -= a + b
        sup = np.asarray(z0[c]) > 0
        return None if z[sup].min() < 1e-4 else z.tolist()

    def go(a, b, frm):
        z = zab(a, b)
        if z is None or frm not in pts or not pts[frm][2].get('ok'):
            pts[(a, b)] = (None, {}, dict(ok=False, valid=False, status='skipped'))
            return
        p, ex, _ = pts[frm]
        m, o = solve_rel(with_z(p, {**z0, c: z}), extra=ex, log=print)
        pts[(a, b)] = (reconstruction(m) if o.get('ok') else None, o.get('extra', {}), o)
        print(c, 'a', a, 'b', b, o.get('ok'), o.get('valid'), round(o.get('J', float('nan')) - r0['J'], 3))
    A0 = sorted(A, key=abs); B0 = sorted(B, key=abs)
    for sgn in (1, -1):
        prev = 0.0
        for a in [x for x in A0 if x * sgn > 0]:
            go(a, 0.0, (prev, 0.0)); prev = a
    for a in A:
        for sgn in (1, -1):
            prev = 0.0
            for b in [x for x in B0 if x * sgn > 0]:
                go(a, b, (a, prev)); prev = b
    rows = [dict(a=a, b=b, **{k: v for k, v in o.items()}) for (a, b), (_, _, o) in pts.items()]
    save(f'composition_contour_{c}', dict(method=cont.__doc__, loop=c, axes=[COMP[a_i], COMP[b_i]], ref=COMP[ref],
                                          z0=z0[c], J0=r0['J'], points=rows))


def curve():
    """PR: J* along the C3 fraction (C2 the remainder)."""
    p0 = base_point()
    z0 = {k: list(p0[k]['z']) for k in LOOPS}
    m0, r0 = solve_at(p0, log=print)
    rows = [dict(a=0.0, **r0)]
    for sgn in (1, -1):
        p, ex = reconstruction(m0), {}
        for a in [x * sgn for x in (0.01, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.15, 0.18, 0.22, 0.26, 0.30)]:
            z = swap(z0['pr'], 3, 2, a)
            if z is None: break
            try:
                m, o = solve_rel(with_z(p, {**z0, 'pr': z}), extra=ex, log=print)
            except Exception as e:                  # the site flash finds no state for the start point: end of the branch
                rows.append(dict(a=a, ok=False, valid=False, err=str(e)[:120])); print('pr C3', a, 'failed', e); break
            rows.append(dict(a=a, **o))
            print('pr C3', a, o.get('ok'), o.get('valid'), round(o.get('J', float('nan')) - r0['J'], 3))
            if not o.get('ok'): break
            p, ex = reconstruction(m), o['extra']
    save('composition_curve_pr', dict(method=curve.__doc__, z0=z0['pr'], J0=r0['J'], points=rows))


def opt(which):
    p0 = base_point()
    loops = LOOPS if which == 'all' else (which,)
    start = 'base'
    if which == 'all' and all((ROOT / 'results' / f'composition_opt_{L}.json').exists() for L in LOOPS):
        # Start from the per-loop optima combined: from the base the joint continuation stopped at a worse point
        # (16 Dec 2026: -135.7 USD/h against -144.1 at the combined per-loop optima).
        zc = {L: json.loads((ROOT / 'results' / f'composition_opt_{L}.json').read_text())['hist'][-1]['z'][L] for L in LOOPS}
        p0 = with_z(p0, zc); start = 'per-loop optima combined'
    h = optimise(p0, loops=loops, log=print)
    save(f'composition_opt_{which}', dict(method=optimise.__doc__, loops=list(loops), start=start, hist=h))


DSET = [('Tsw-3', (0, -3, 0, 0)), ('Tsw+3', (0, 3, 0, 0)), ('feed-5', (-0.05, 0, 0, 0)), ('feed+5', (0.05, 0, 0, 0)),
        ('Tin-5', (0, 0, -5, 0)), ('Tin+5', (0, 0, 5, 0)), ('N2+0.5', (0, 0, 0, 0.005)), ('N2-0.5', (0, 0, 0, -0.005))]


def dist(part=None):
    """Slow layer under disturbances: composition optimum z*(d) (all loops), cost with z held at z*(0)
    and at the base composition, and the sign of dJ*/dtheta of each make-up direction at the base."""
    p0 = base_point()
    o0 = load('composition_opt_all')['hist'][-1]
    zopt0 = o0['z']
    z0 = {k: list(p0[k]['z']) for k in LOOPS}
    rows = []
    cases = [('nominal', (0, 0, 0, 0))] + DSET
    if part is not None: cases = cases[0::2] if part == 0 else cases[1::2]
    for tag, d in cases:
        pd = at_d(p0, d)
        mb, rb = solve_rel(pd, log=print)                       # base composition
        mz, rz = solve_rel(with_z(pd, zopt0), log=print)        # z held at the nominal optimum
        h = optimise(reconstruction(mz) if rz.get('ok') else pd, loops=LOOPS, log=print)
        ro = h[-1] if h else dict(ok=False)
        th = {}
        for c, tag2, zs in (('pr', 'FF-3', s27(pd)), ('lr', 'FF-1', pd['ng']['z']), ('sr', 'FF-2', pd['ng']['z'])):
            zr = zs if c == 'pr' else restrict(zs, z0[c])
            m1, r1 = solve_rel(with_z(reconstruction(mb), {**z0, c: mix(z0[c], zr, 0.0025)}), extra=rb.get('extra'), log=print)
            th[tag2] = (r1['J'] - rb['J']) / 0.0025 * 0.001 if r1.get('ok') and rb.get('ok') else None   # USD/h per 0.1 % make-up
        row = dict(tag=tag, d=d, base=rb, zfix=rz, opt=ro, dJdtheta_per_0p1pct=th,
                   loss_zfix=(rz['J'] - ro['J']) if rz.get('ok') and ro.get('J') else None,
                   loss_base=(rb['J'] - ro['J']) if rb.get('ok') and ro.get('J') else None)
        rows.append(row)
        print('DIST', tag, 'base', round(rb.get('J', float('nan')), 2), 'zfix', round(rz.get('J', float('nan')), 2),
              'opt', round(ro.get('J', float('nan')), 2), 'loss_zfix', row['loss_zfix'], 'theta', th)
        save('composition_dist' + ('' if part is None else f'_{part}'), dict(method=dist.__doc__, zopt0=zopt0, rows=rows))


def zfix():
    """J* with the compositions held at the nominal optimum x*(0) under each disturbance, reached by
    continuation (4 steps) from the base-composition optimum at that disturbance."""
    p0 = base_point()
    zopt0 = load('composition_opt_all')['hist'][-1]['z']
    rows = []
    for tag, d in [('nominal', (0, 0, 0, 0))] + DSET:
        pd = at_d(p0, d)
        mb, rb = solve_rel(pd, log=print)
        out = path(reconstruction(mb), zopt0, 4, log=print) if rb.get('ok') else []
        last = out[-1] if out else dict(ok=False)
        rows.append(dict(tag=tag, d=d, ok=bool(last.get('ok') and (last.get('valid') or (not last.get('mismatch') and last.get('prLiq') == '2P'))),
                         J=last.get('J'), steps=out))
        print('ZFIX', tag, rows[-1]['ok'], last.get('J'))
        save('composition_zfix', dict(method=zfix.__doc__, zopt0=zopt0, rows=rows))


if __name__ == '__main__':
    t0 = time.perf_counter()
    a = sys.argv[1]
    if a == 'grid': grid()
    elif a == 'makeup': makeup()
    elif a == 'contour':
        if sys.argv[2] == 'lr': cont('lr', 1, 3, 2, [-0.04, -0.03, -0.02, -0.01, 0.0, 0.01], [-0.01, 0.0, 0.01, 0.02, 0.03, 0.04, 0.05])
        else: cont('sr', 0, 2, 1, [-0.04, -0.03, -0.02, -0.01, 0.0, 0.01], [-0.01, 0.0, 0.01, 0.02, 0.03, 0.04, 0.05])
    elif a == 'curve': curve()
    elif a == 'dist': dist(int(sys.argv[2]) if len(sys.argv) > 2 else None)
    elif a == 'zfix': zfix()
    else: opt(sys.argv[2] if len(sys.argv) > 2 else 'all')
    print('done', round(time.perf_counter() - t0, 1), 's')
