"""WS1 runs (see ws1_core.py for the formulation). From model/v10:
    python3 -I ws1_run.py opt A|B|Bhold    composition-free plant optimum: A (P&ID sources, hold), B (steady), Bhold
    python3 -I ws1_run.py sectionsA        case A: J* along each make-up direction and each light-end vent direction
    python3 -I ws1_run.py multistart B     >= 5 starts from random feasible compositions
    python3 -I ws1_run.py grid Bhold       grid sections through the case-B optimum in the composition directions
    python3 -I ws1_run.py gridfine Bhold   the same with steps of 0.0025 and 0.005
    python3 -I ws1_run.py states           results/ws1/composition_states.json (inputs of the plant emulator)
    python3 -I ws1_run.py seawater Bhold   slow-layer loss of constant make-up ratios at seawater 3 / 9 C
Results: results/ws1/<task>.json, each with a 'method' field and the command."""
import sys, pathlib, functools
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ws1_core import *
from loops import plant_active
print = functools.partial(print, flush=True)
TAG = {'pr': 'FF-3', 'lr': 'FF-1', 'sr': 'FF-2'}
VENT = {'pr': 'pr1.valve', 'lr': 'lr.valve', 'sr': 'sr.valve'}     # two-phase states where a light-end vent can draw vapour


def active_set(m):
    n = m.nlp
    out = plant_active(m)
    for c, w in getattr(m, 'wvar', {}).items():
        for nm, v in w.items():
            k = n.xname.index(v.name())
            if n.ubx[k] > n.lbx[k] and m.val(v) < 1e-7: out.append(f'{c}.w.{nm}=0')
    for c in LOOPS:
        for i in range(4):
            nm = f'{c}.z{i}'
            if nm in n.xname:
                k = n.xname.index(nm); v = n.sol[k]
                if abs(v - (X0[c][i] + BOX)) < 1e-6: out.append(f'{c}.{COMP[i]}=x0+0.1')
                if X0[c][i] - BOX > 0 and abs(v - (X0[c][i] - BOX)) < 1e-6: out.append(f'{c}.{COMP[i]}=x0-0.1')
                if n.ubx[k] > n.lbx[k] and v < 10 * ZMIN: out.append(f'{c}.{COMP[i]}=0')
    return out


def rec(m, r):
    o = {k: r.get(k) for k in ('ok', 'valid', 'status', 'J', 'W_MW', 'z', 'P', 'Tng', 'F', 'motors', 'minDT', 'dW_kW',
                                'prLiq', 'mismatch', 'extra', 'w', 'released')}
    if r.get('ok'):
        o['active'] = active_set(m)
        o['x'] = {k: float(m.nlp.sol[m.nlp.xname.index(k)]) for k in
                  ['Tng1', 'Tng2', 'Tng3', 'Tng4', 'pr.Ph', 'pr.Pm', 'pr.Pl', 'lr.Ph', 'lr.Pl', 'sr.Ph', 'sr.Pm', 'sr.Pl',
                   'F.pr1', 'F.pr2', 'F.lr', 'F.sr', 'PR.Tmix', 'LR.T2', 'SR1.T2']}
    return o


def fixed_ref():
    """Composition fixed at the base with the same PR condenser guard (pr.b0 = L!, 0.001 K) as the free runs."""
    m, r = solve_rel1(P0, Spec('A', 'hold', loops=(), prguard=True), dict(BASE['extra']), dz=0.0)
    return rec(m, r)


def opt(tag):
    case = tag[0]
    mode = 'hold' if tag == 'A' or tag.endswith('hold') else 'steady'
    spec = Spec(case, mode)
    t0 = time.perf_counter()
    m, h = optimise(spec, log=print)
    ref = fixed_ref()
    out = dict(method=__doc__ + '\n' + optimise.__doc__ + '\n' + (sys.modules['ws1_core'].__doc__),
               command=f'cd model/v10 && python3 -I ws1_run.py opt {tag}', case=case, mode=mode,
               sources=sources(case), X0=X0, J_v10_fixed=BASE['r']['J'], fixed_with_guard=ref,
               hist=[{k: v for k, v in s.items() if k in ('it', 'J', 'W_MW', 'z', 'w', 'binding', 'box', 'extra', 'valid')} for s in h],
               optimum=rec(m, h[-1]) if h else None, seconds=time.perf_counter() - t0)
    if h:
        out['dJ_vs_v10'] = h[-1]['J'] - BASE['r']['J']
        out['dJ_vs_fixed_same_guard'] = h[-1]['J'] - ref['J']
    save1(f'opt_{tag}', out)
    print('OPT', tag, out.get('dJ_vs_v10'), out.get('dJ_vs_fixed_same_guard'))
    return out


def vent_y(m):
    """Vapour composition, temperature and pressure at each loop's light-end vent position at a solved model."""
    out = {}
    for name, z, T, Pp, kind, st in m.blocks:
        for c, b in VENT.items():
            if name == b:
                out[c] = dict(block=b, kind=kind, y=[float(m.val(v)) for v in st['y']] if kind in ('2P', 'any') else None,
                              vV=float(m.val(st['vV'])), T_C=float(m.val(T)) - 273.15, P_bar=float(m.val(Pp)) / 1e5)
    return out


def sectionsA():
    """Case A, one loop at a time: J* (every other DOF free, other loops at the base) along the make-up direction
    x = x0 + theta (z_FF - x0) (withdrawal at the loop composition) and along the light-end vent direction
    x = x0 + phi (z_FF - y_vent) (make-up against vapour drawn at the loop's two-phase valve outlet, linearised at the
    base). Also the composition-free case-A optimum with the vent column added."""
    ref = fixed_ref()
    m0, r0 = solve_rel1(P0, Spec('A', 'hold', loops=(), prguard=True), dict(BASE['extra']), dz=0.0)
    vy = vent_y(m0)
    S = sources('A')
    out = dict(method=sectionsA.__doc__, command='cd model/v10 && python3 -I ws1_run.py sectionsA', J_fixed=ref['J'],
               vent=vy, sources=S, rows=[])
    for c in LOOPS:
        zf = S[c][TAG[c]]
        vcol = (np.asarray(X0[c]) + np.asarray(zf) - np.asarray(vy[c]['y'])).tolist()
        out.setdefault('vent_direction', {})[c] = (np.asarray(zf) - np.asarray(vy[c]['y'])).tolist()
        for kind in ('makeup', 'vent'):
            p, ex, w0 = deepcopy(P0), dict(BASE['extra']), None
            for th in (0.0005, 0.001, 0.0025, 0.005, 0.01, 0.02, 0.04):
                fw = {c: {'inventory': 1 - th, TAG[c]: th}} if kind == 'makeup' else {c: {'inventory': 1 - th, TAG[c]: 0.0, 'vent': th}}
                spec = Spec('A', 'hold', loops=(c,), fixw=fw, prguard=True, cols={c: {'vent': vcol}} if kind == 'vent' else None)
                m, r = solve_rel1(p, spec, ex, dz=0.1, log=print)
                row = dict(loop=c, kind=kind, theta=th, **rec(m, r))
                row['dJ'] = r['J'] - ref['J'] if r.get('ok') else None
                out['rows'].append(row)
                print('SECA', c, kind, th, r.get('ok'), r.get('valid'), row['dJ'], r.get('z', {}).get(c))
                if r.get('ok') and r.get('valid'): p, ex = reconstruction(m), r['extra']
                save1('sectionsA', out)
    # case A optimum with the vent columns free as well (theta, phi >= 0)
    cols = {c: {'vent': (np.asarray(X0[c]) + np.asarray(S[c][TAG[c]]) - np.asarray(vy[c]['y'])).tolist()} for c in LOOPS}
    mv, h = optimise(Spec('A', 'hold', cols=cols), log=print)
    out['optimum_with_vent'] = rec(mv, h[-1]) if h else None
    save1('sectionsA', out)


def project(case, mode, z):
    """Closest composition of the balance set (nonnegative weights) to z, per loop, and its weights."""
    zp, w = {}, {}
    for c in LOOPS:
        names, V = columns(case, mode, c)
        ws = weights(case, mode, c, z[c])
        w[c] = ws
        zp[c] = (np.array([ws[n] for n in names]) @ V).tolist()
    return zp, w


def multistart(tag, n_rand=3):
    """Composition-free optimum from several starts: the base, the equipment/06 joint and SR optima, the other mode's
    optimum, and random compositions within +-0.04 of the base, each projected onto the balance set; every start is
    reached by the same staged optimiser (v10 rebuilt at every stage from the regime optimum's operating point)."""
    case = tag[0]; mode = 'hold' if tag.endswith('hold') or tag == 'A' else 'steady'
    e06 = json.loads((ROOT.parent.parent / 'equipment' / '06-ratio-control-composition' / 'summary.json').read_text())['z_opt']
    starts = [('base', X0), ('e06 joint', e06['all']), ('e06 SR', e06['sr'])]
    other = OUT / ('opt_Bhold.json' if mode == 'steady' else 'opt_B.json')
    if other.exists() and json.loads(other.read_text()).get('optimum'):
        starts.append(('other mode optimum', json.loads(other.read_text())['optimum']['z']))
    rng = np.random.default_rng(1812)
    for i in range(n_rand):
        z = {}
        for c in LOOPS:
            v = np.asarray(X0[c]) + np.where(np.asarray(X0[c]) > 0, rng.uniform(-0.04, 0.04, 4), 0)
            v = np.clip(v, 0, None); z[c] = (v / v.sum()).tolist()
        starts.append((f'random {i + 1}', z))
    out = dict(method=multistart.__doc__, command=f'cd model/v10 && python3 -I ws1_run.py multistart {tag}', case=case, mode=mode, runs=[])
    for name, z in starts:
        zp, w0 = project(case, mode, z)
        t0 = time.perf_counter()
        try:
            m, h = optimise(Spec(case, mode), p0=with_z(P0, zp), w0=w0, log=print)
            r = rec(m, h[-1]) if h else dict(ok=False)
        except Exception as e:
            r = dict(ok=False, error=str(e)[:200])
        r.update(start=name, z_start=zp, seconds=time.perf_counter() - t0)
        out['runs'].append(r)
        print('MS', tag, name, r.get('ok'), r.get('valid'), r.get('J'))
        save1(f'multistart_{tag}', out)
    good = [r for r in out['runs'] if r.get('ok') and r.get('valid')]
    out['best'] = min(good, key=lambda r: r['J']) if good else None
    save1(f'multistart_{tag}', out)


def grid(tag, steps=(-0.02, -0.01, 0.01, 0.02), name=None):
    """Sections of J* through the stored optimum along composition directions inside the balance set: each loop's
    weights moved in pairs (one source up, the largest other source down), the other loops held at their optimum
    weights, every operating DOF free. A section point below the optimum
    would disprove it."""
    case = tag[0]; mode = 'hold' if tag.endswith('hold') or tag == 'A' else 'steady'
    o = json.loads((OUT / f'opt_{tag}.json').read_text())['optimum']
    p = deepcopy(P0)
    for c in LOOPS: p[c] = dict(p[c], z=o['z'][c], **o['P'][c])
    p['Tng'] = list(o['Tng'])
    out = dict(method=grid.__doc__, command=f'cd model/v10 && python3 -I ws1_run.py grid {tag}', J_opt=o['J'], rows=[])
    for c in LOOPS:
        w = o['w'][c]
        names = [k for k in w]
        ref = max(names, key=lambda k: w[k])
        for up in names:
            if up == ref: continue
            for s_ in sorted(steps, key=lambda v: (v < 0, abs(v))):
                if abs(s_) == min(abs(v) for v in steps): pp, ex = deepcopy(p), dict(o['extra'])   # each side outward from the optimum
                wn = dict(w); wn[up] += s_; wn[ref] -= s_
                if min(wn.values()) < 0: continue
                fw = {cc: dict(o['w'][cc]) for cc in LOOPS}; fw[c] = wn
                spec = Spec(case, mode, fixw=fw)
                try:
                    m, r = solve_rel1(pp, spec, ex, dz=0.1, w0=fw, log=print)
                except Exception as e:
                    r = dict(ok=False, error=str(e)[:200]); m = None
                row = dict(loop=c, up=up, down=ref, step=s_, ok=r.get('ok'), valid=r.get('valid'), J=r.get('J'), status=r.get('status'),
                           mismatch=r.get('mismatch'), active=active_set(m) if r.get('ok') else None,
                           dJ=(r['J'] - o['J']) if r.get('ok') else None, z=r.get('z', {}).get(c), extra=r.get('extra'))
                out['rows'].append(row)
                if r.get('ok') and r.get('valid'): pp, ex = reconstruction(m), r['extra']
                print('GRID', tag, c, up, ref, s_, row['ok'], row['valid'], row['dJ'])
                save1(name or f'grid_{tag}', out)
    out['min_dJ_valid'] = min([r['dJ'] for r in out['rows'] if r['ok'] and r['valid']], default=None)
    save1(name or f'grid_{tag}', out)


def seawater(tag):
    """Slow-layer check at the seawater extremes (3 and 9 C = v10 Tsw 9 and 15 C, PLAN 0) and at feed -+3 %: J* with the composition
    re-optimised at d against J with the composition held at the nominal optimum x*(0) (constant make-up ratios),
    every operating DOF free in both. In mode hold the re-optimised composition is reachable from x*(0) (the
    inventory is x*(0); moves only toward the sources). loss_constant_R = J(x*(0), d) - J*(d) >= 0."""
    case = tag[0]; mode = 'hold' if tag.endswith('hold') or tag == 'A' else 'steady'
    o = json.loads((OUT / f'opt_{tag}.json').read_text())['optimum']
    p = deepcopy(P0)
    for c in LOOPS: p[c] = dict(p[c], z=o['z'][c], **o['P'][c])
    p['Tng'] = list(o['Tng'])
    out = dict(method=seawater.__doc__, command=f'cd model/v10 && python3 -I ws1_run.py seawater {tag}', J_opt=o['J'], rows=[])
    inv = {c: list(o['z'][c]) for c in LOOPS}        # the loop inventory is now x*(0): moves start from there
    for tagd, dv in (('Tsw-3', (0, -3.0, 0, 0)), ('Tsw+3', (0, 3.0, 0, 0)), ('feed-3', (-0.03, 0, 0, 0)), ('feed+3', (0.03, 0, 0, 0))):
        pd = at_d(p, dv)
        mh, rh = solve_rel1(pd, Spec(case, mode, fixw={c: dict(o['w'][c]) for c in LOOPS}, prguard=True), dict(o['extra']), dz=0.1, w0=o['w'], log=print)
        sp = Spec(case, mode, inv=inv if mode == 'hold' else None)
        w0 = {c: weights(case, mode, c, inv[c], None, sp.inv) for c in LOOPS}
        mf, hf = optimise(sp, p0=reconstruction(mh) if rh.get('ok') else pd, extra=rh.get('extra', o['extra']), w0=w0, log=print)
        rf = hf[-1] if hf else dict(ok=False)
        mb, rb = solve_rel1(at_d(P0, dv), Spec('A', 'hold', loops=(), prguard=True), dict(BASE['extra']), dz=0.0, log=print)
        row = dict(case=tagd, d=dv, hold=rec(mh, rh), free=rec(mf, rf) if hf else rf, base_composition=rec(mb, rb))
        if rh.get('ok') and rf.get('ok'): row['loss_constant_R'] = rh['J'] - rf['J']
        if rb.get('ok') and rf.get('ok'): row['loss_base_composition'] = rb['J'] - rf['J']
        out['rows'].append(row)
        print('SW', tagd, rh.get('J'), rf.get('J'), rb.get('J'), row.get('loss_constant_R'), row.get('loss_base_composition'))
        save1(f'seawater_{tag}', out)


def feed3(tag='Bhold'):
    """Feed +3 % with the composition held at x*(0): continuation in 4 equal composition steps from the composition
    re-optimised at feed +3 % (seawater_<tag>.json) to x*(0), every operating DOF free (composition.solve_rel, pr.cond
    for the fixed composition)."""
    o = json.loads((OUT / f'opt_{tag}.json').read_text())['optimum']
    sw = json.loads((OUT / f'seawater_{tag}.json').read_text())
    f = [r for r in sw['rows'] if r['case'] == 'feed+3'][0]['free']
    p = deepcopy(P0)
    for c in LOOPS: p[c] = dict(p[c], z=f['z'][c], **f['P'][c])
    p['Tng'] = list(f['Tng'])
    pd = at_d(p, (0.03, 0, 0, 0)); ex = dict(f['extra'])
    out = dict(method=feed3.__doc__, command=f'cd model/v10 && python3 -I ws1_run.py feed3 {tag}', J_free=f['J'], steps=[])
    for k in range(1, 5):
        zk = {c: (np.asarray(f['z'][c]) + (np.asarray(o['z'][c]) - np.asarray(f['z'][c])) * k / 4).tolist() for c in LOOPS}
        m, r = solve_rel(with_z(pd, zk), extra=ex, log=print)
        out['steps'].append(dict(fraction=k / 4, ok=r.get('ok'), valid=r.get('valid'), J=r.get('J'), status=r.get('status'),
                                 mismatch=r.get('mismatch'), loss=(r['J'] - f['J']) if r.get('ok') else None))
        print('F3', k, r.get('ok'), r.get('valid'), r.get('J'))
        save1(f'feed3_{tag}', out)
        if r.get('ok'): pd, ex = reconstruction(m), r['extra']


TAU_INV = 600.0       # inventory = 600 s of circulation (ratios.py, [ASUMSI], used only for time scales)
LOSS_PER_DAY = 0.01   # inventory loss 1 % of the loop inventory per day, at the loop composition [ASUMSI]
R_MOVE = 0.001        # total make-up ratio while the composition is moved (0.1 % of F, ratios.py diagnostic) [ASUMSI]
SRC_STATE = {'FF-1': dict(stream='S04/S05', T_C=-52.33, P_bar=61.0, phase='V', note='precooled NG at the LCHX inlet (stream_map)'),
             'FF-2': dict(stream='S07/S08', T_C=-85.40, P_bar=60.5, phase='L', note='liquefied NG at the SCHX inlet (stream_map)'),
             'FF-3': dict(stream='S33', T_C=None, P_bar=None, phase=None, note='System 27 stream, state unknown (stream_map D7)'),
             'C2': dict(stream=None, note='pure ethane make-up from fractionation (System 26) [ASUMSI]'),
             'C3': dict(stream=None, note='pure propane make-up from fractionation (System 26) [ASUMSI]'),
             'N2': dict(stream=None, note='pure nitrogen make-up [ASUMSI]')}
ENTRY = {'FF-1': 'S42 (LR liquid before the LCHX)', 'FF-2': 'S55 (SR before the SCHX)', 'FF-3': 'S31 (PR LP vapour header)'}


def move_plan(x0, xs, zsrc):
    """Fastest move from x0 to xs with the make-up sources: a constant mix x_mix in the hull of the sources on the ray
    from x0 through xs (as far out as the hull allows, linear programme), an equal withdrawal at the loop composition.
    Then x(s) = x_mix + (x0 - x_mix) e^-s, s = exchanged inventories, and xs is reached at s = -ln(1 - a),
    a = |xs - x0| / |x_mix - x0|."""
    from scipy.optimize import linprog
    names = [j for j in zsrc if j != 'inventory']
    V = np.array([zsrc[j] for j in names], float)
    d = np.asarray(xs, float) - np.asarray(x0, float)
    if np.abs(d).max() < 1e-6: return dict(a=0.0, s=0.0, mix={j: 0.0 for j in names})
    nv = len(names)
    c = np.r_[np.zeros(nv), -1.0]
    Aeq = np.vstack([np.c_[V.T, -d[:, None]], np.r_[np.ones(nv), 0.0]])
    beq = np.r_[np.asarray(x0, float), 1.0]
    r = linprog(c, A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * nv + [(1.0, None)], method='highs')
    if not r.success: return dict(error=r.message)
    t = r.x[-1]; a = 1.0 / t
    # a = 1: xs on the hull boundary along the ray, reached only asymptotically; plan to 99 % of the way
    return dict(a=a, s=float(-np.log(max(1 - a, 0.01))), asymptotic=bool(a > 0.99), mix=dict(zip(names, r.x[:nv].tolist())),
                x_mix=(V.T @ r.x[:nv]).tolist())


def ratio_table(F, w, zsrc, M, mode, x0, xs):
    """What the ratio controls hold. steady: make-up proportions w_j hold x = sum_j w_j z_j exactly against the loss
    L, m_j = w_j L, R_j = m_j / F. hold: x = x0 + sum_j theta_j (z_j - x0) is held with R_j = 0 after the move;
    replacing the loss with make-up lets x drift toward the hull of the sources with t63 = M / L. Move (both): see
    move_plan, flows m_j = mix_j R_move F during s M / (R_move F)."""
    Lm = LOSS_PER_DAY * M / 86400.0
    mv = move_plan(x0, xs, zsrc)
    rows = {}
    for j in [k for k in zsrc if k != 'inventory']:
        MWj = float(np.asarray(srk.MW) @ np.asarray(zsrc[j]))
        row = dict(MW=MWj)
        if mode == 'steady':
            wj = w.get(j, 0.0); mh = wj * Lm
            row.update(w=wj, m_hold_mol_s=mh, m_hold_kg_h=mh * MWj * 3.6, R_hold=mh / F)
        else:
            row.update(theta=w.get(j, 0.0), m_hold_mol_s=0.0, R_hold=0.0)
        if 'mix' in mv:
            mm = mv['mix'].get(j, 0.0) * R_MOVE * F
            row.update(mix_move=mv['mix'].get(j, 0.0), m_move_mol_s=mm, m_move_kg_h=mm * MWj * 3.6, R_move=mm / F)
        rows[j] = row
    out = dict(mode=mode, loss_mol_s=Lm, t63_drift_h=M / Lm / 3600, rows=rows, move=mv)
    if 's' in mv:
        out.update(move_exchanged_mol=mv['s'] * M, move_duration_h=mv['s'] * M / (R_MOVE * F) / 3600,
                   withdrawal_move_mol_s=R_MOVE * F)
    return out


def states():
    """Per loop: base and optimum compositions (cases A, B steady, B hold), inventory, circulation, ratios, sources."""
    S = sources('B')
    out = dict(method=states.__doc__ + ' Inventory M = %g s x F [ASUMSI, ratios.py]; loss %g of M per day at the loop '
               'composition [ASUMSI]; move at total R = %g [ASUMSI]; withdrawal at the loop composition (compressor discharge '
               'vapour to fuel gas) [ASUMSI]. Steady balance: x = sum_j w_j z_j, m_j = w_j L (hold), R_j = m_j / F; '
               'dynamics M dx/dt = sum_j m_j (z_j - x).' % (TAU_INV, LOSS_PER_DAY, R_MOVE),
               command='cd model/v10 && python3 -I ws1_run.py states', component_order=COMP,
               loss_per_day=LOSS_PER_DAY, tau_inventory_s=TAU_INV, R_move=R_MOVE, sources=S, source_state=SRC_STATE,
               entry=ENTRY, J_fixed=BASE['r']['J'], loops={})
    opts = {}
    for t in ('A', 'B', 'Bhold'):
        f = OUT / f'opt_{t}.json'
        if f.exists(): opts[t] = json.loads(f.read_text())
    Fb = BASE['r']['F']
    for c in LOOPS:
        F0 = Fb['pr1'] + Fb['pr2'] if c == 'pr' else Fb[c]
        M = TAU_INV * F0
        d = dict(base=dict(z=X0[c], F_mol_s=F0, M_mol=M, MW=float(np.asarray(srk.MW) @ np.asarray(X0[c]))),
                 sources={k: v for k, v in S[c].items()}, ratio_control=TAG[c], cases={})
        for t, o in opts.items():
            op = o.get('optimum') or {}
            if not op.get('ok'): continue
            Fo = op['F']['pr1'] + op['F']['pr2'] if c == 'pr' else op['F'][c]
            zs = dict(sources(t[0])[c]); zs['inventory'] = X0[c]
            d['cases'][t] = dict(J=op['J'], dJ_vs_v10=op['J'] - BASE['r']['J'], z=op['z'][c], w=op['w'].get(c), F_mol_s=Fo,
                                 M_mol=TAU_INV * Fo, mode=o['mode'],
                                 ratios=ratio_table(Fo, op['w'].get(c, {}), zs, TAU_INV * Fo, o['mode'], X0[c], op['z'][c]) if op.get('w') else None)
        out['loops'][c] = d
    save1('composition_states', out)
    print(json.dumps({c: {t: (round(v['J'], 2), [round(a, 4) for a in v['z']]) for t, v in d['cases'].items()} for c, d in out['loops'].items()}))


if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'opt': opt(sys.argv[2])
    elif a == 'ref': print(fixed_ref())
    elif a == 'sectionsA': sectionsA()
    elif a == 'states': states()
    elif a == 'multistart': multistart(sys.argv[2])
    elif a == 'grid': grid(sys.argv[2])
    elif a == 'gridfine': grid(sys.argv[2], steps=(-0.005, -0.0025, 0.0025, 0.005), name=f'gridfine_{sys.argv[2]}')
    elif a == 'seawater': seawater(sys.argv[2])
    elif a == 'feed3': feed3(sys.argv[2])
