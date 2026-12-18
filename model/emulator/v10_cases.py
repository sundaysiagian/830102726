"""v10 reference states for the emulator (offline; needs CasADi + IPOPT, Node for the site flash).

    python3 -I model/emulator/v10_cases.py            (about 3-4 min; writes data/v10_cases.json)

1. Mode I base: v10 rebuilt at results/mode_I_released.json (loops.start route: solve_at with the stored regime),
   full profile recorded (W per casing, flows, pressures, Tng, cold-side valve and outlet temperatures, UA, duties,
   NGPC/RPC flow split, compressor outlet temperatures).
2. Case set "v10 as a simulator": the 12 MVs of v10 held at mode I (W of the 5 casings as equality rows, the 4
   valve flows and the 3 high pressures fixed) and the four limiting exchanger areas as equalities (UA = plant UA;
   fixed area), the operating limits released (superheat >= 0.5 K, T_LNG, motors, PR condenser), so that the plant
   state follows from the inputs alone: seawater 3 / 9 C (Tsw 9 / 15 C, PLAN 0), feed -10 / +10 %, the four
   combinations, feed temperature +-5 K, feed N2 +-0.005, and small steps for gains. The emulator is compared
   with these at the same inputs.
3. Case set "v10 re-optimised": the optimum at each disturbance with the valve flows and high pressures held
   (fix=), the casing powers re-optimised (composition.solve_at with fix=): the cost reference for J errors.
Nothing in model/v10/results is written; v10 code is used unchanged (system() is wrapped here only).
"""
import sys, json, time, pathlib, math
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
V10 = HERE.parent / 'v10'
sys.path.insert(0, str(V10))
import composition as C          # noqa: E402  (calls choose('PR'))
import plant                     # noqa: E402
from basis import choose          # noqa: E402
from optim.mfc import mfc         # noqa: E402
import study                      # noqa: E402
import re                         # noqa: E402
_KEEP = re.compile(r'(superheat|\.UA|motor|\.cond|valid|^Tng4|^(pr|lr|sr)\.P[hml][+-]?$|>)')
_DROP = re.compile(r'(root|cubic|eqm|sum[xy]|bal|\.u[LV]|\.vV|\.x\d|\.y\d|Tbub|bub\.)')

K0 = 273.15
OUT = HERE / 'data' / 'v10_cases.json'


def profile(m, r):
    v = m.val
    rep = m.report()
    out = dict(ok=bool(r.get('ok')), valid=bool(r.get('valid')), status=r.get('status'), J=r.get('J'),
               W_MW=rep['W_MW'], W=rep['W'], Tng_K=[float(v(t)) for t in m.Tng], P=rep['P'], F=rep['F'],
               UA=rep['UA'], Q=rep['Q'], dTmin=rep['dTmin'], superheat=rep['superheat'], Tout=rep['Tout'],
               motors=[float(x) for x in np.asarray(m.nlp.value(m.motor)).ravel()],
               mismatch=r.get('mismatch'), extra=r.get('extra'))
    out['cold'] = {k: dict(Tv=float(v(c['Tv'])), Pv_bar=float(v(c['Pv'])) / 1e5, Tdew=float(v(c['Tdew'])),
                           Tout=float(v(c['Tout'])), Pc_bar=float(v(c['Pc'])) / 1e5) for k, c in m.cold.items()}
    out['split'] = {sid: float(v(s['flow'])) for sid, s in m.sec.items()}
    out['nodes'] = {sid: [[float(v(a)), float(v(b))] for a, b in s['nodes']] for sid, s in m.sec.items()}
    names = m.nlp.xname
    out['T2'] = {k: float(m.nlp.sol[names.index(k + '.T2')]) for k in ('PR1', 'PR2', 'LR', 'SR1', 'SR2')}
    out['Tmix'] = float(m.nlp.sol[names.index('PR.Tmix')])
    out['guards'] = {k: float(v(g)) for k, (ph, g) in m.guards.items()}
    out['d'] = dict(feed=float(v(m.feed)), Tsw=float(v(m.cool)) - K0, Tin=float(v(m.feed_temp)) - K0,
                    N2shift=float(v(m.nshift)))
    out['z_ng'] = [float(v(x)) if not isinstance(x, float) else x for x in m.z['ng']]
    return out


class Sim:
    """Wrap plant.system so that the built NLP is the plant at given inputs (square system)."""
    def __init__(self, W, ua, uafix=None, square=True):
        self.W, self.ua, self.uafix, self.square = W, ua, uafix or {}, square

    def __call__(self, p, **kw):
        m = plant.system(p, **kw)
        n = m.nlp
        for k, w in (self.W or {}).items():
            n.eq(m.W[k] / 1e6 - w, 'Wfix.' + k)
        lim = C.limits()
        for i, g in enumerate(n.gname):
            if g.endswith('.UA') and g.split('.')[0] in self.ua:
                n.lbg[i] = n.ubg[i] = 0.0
            if g.endswith('.UA') and g.split('.')[0] in self.uafix:      # fixed geometry below the plant limit
                sid = g.split('.')[0]
                n.lbg[i] = n.ubg[i] = self.uafix[sid] - lim[sid]
            if not self.square:
                continue
            if g.endswith('.superheat'):
                n.lbg[i] = 0.5
            if g in ('pr.motor', 'lr.motor', 'sr.motor', 'pr.cond'):
                n.lbg[i], n.ubg[i] = -1e20, 1e20
            if '.dT' in g and not g.startswith('Wfix'):
                n.lbg[i] = min(n.lbg[i], 0.05)
        if not self.square:
            return m
        i = n.xname.index('Tng4'); n.ubx[i] = 320.0
        # acceptance of a square solve: residual <= 1e-5 (model units; cubic and balance rows) instead of 1e-6;
        # the true residual is recorded with every case
        mv = m.max_violation
        m.max_violation = lambda: 0.1 * mv()
        m.true_violation = mv
        return m


def run_opt():
    """v10 operation optimum at each disturbance, every MV free (J*(d)); the emulator is then run at the same
    inputs. Continuation: each case starts from the optimum of the previous (smaller) disturbance."""
    t0 = time.time()
    OPT = HERE / 'data' / 'v10_opt.json'
    B = json.loads((V10 / 'results' / 'mode_I_released.json').read_text())
    p0, extra = B['p'], B['extra']
    res = dict(source='model/v10 (unchanged code), PR, solve_at at at_d(mode I, d), all MVs free', cases=[])
    plan = [('Tsw-1.5', (0, -1.5, 0, 0)), ('Tsw-3', (0, -3, 0, 0)), ('Tsw+1.5', (0, 1.5, 0, 0)), ('Tsw+3', (0, 3, 0, 0)),
            ('feed-5', (-0.05, 0, 0, 0)), ('feed-10', (-0.10, 0, 0, 0)), ('feed+5', (0.05, 0, 0, 0)), ('feed+10', (0.10, 0, 0, 0)),
            ('Tsw-3_feed-10', (-0.10, -3, 0, 0)), ('Tsw-3_feed+10', (0.10, -3, 0, 0)), ('Tsw+3_feed-10', (-0.10, 3, 0, 0)),
            ('Tsw+3_feed+5', (0.05, 3, 0, 0)), ('Tin-5', (0, 0, -5, 0)), ('Tin+5', (0, 0, 5, 0)),
            ('N2-0.005', (0, 0, 0, -0.005)), ('N2+0.005', (0, 0, 0, 0.005))]
    for tag, d in plan:
        t = time.time()
        q = C.at_d(p0, d)
        m, r = C.solve_at(q, extra=extra, log=print)
        row = dict(tag=tag, d=list(d), kind='reoptimised_all_free')
        if r.get('ok'):
            row.update(profile(m, r)); row['active'] = [a for a in study.active(m) if _KEEP.search(a) and not _DROP.search(a)]
        else:
            row.update(ok=False, status=r.get('status'))
        res['cases'].append(row)
        print('opt', tag, row.get('ok'), row.get('valid'), row.get('J'), round(time.time() - t, 1), flush=True)
        OPT.write_text(json.dumps(res, indent=1, default=float) + '\n')
    res['run_s'] = time.time() - t0
    OPT.write_text(json.dumps(res, indent=1, default=float) + '\n')


def run_geo():
    """v10 with the emulator's geometry: the four limiting exchangers at the plant UA and RPC-MP, RPC-LP held at
    their mode-I UA (v10 lets them take any UA <= plant UA). Two sets: 'fixed MV' (W, F, Ph of mode I held, square)
    and 'optimum' (every MV free). Written to data/v10_geo.json."""
    t0 = time.time()
    GEO = HERE / 'data' / 'v10_geo.json'
    B = json.loads((V10 / 'results' / 'mode_I_released.json').read_text())
    p0, extra = B['p'], B['extra']
    base = json.loads(OUT.read_text())['base']
    uafix = {k: base['UA'][k] for k in ('RPC-MP', 'RPC-LP')}
    active_ua = ['NGPC-MP', 'NGPC-LP', 'LCHX', 'SCHX']
    fix = {'F.' + k: base['F'][k] for k in ('pr1', 'pr2', 'lr', 'sr')}
    fix.update({c + '.Ph': base['P'][c]['Ph'] for c in ('pr', 'lr', 'sr')})
    res = dict(source='model/v10 (unchanged code), PR, RPC-MP/RPC-LP UA held at mode I', uafix=uafix, cases=[])
    plan = [('Tsw-1.5', (0, -1.5, 0, 0)), ('Tsw-3', (0, -3, 0, 0)), ('Tsw+1.5', (0, 1.5, 0, 0)), ('Tsw+3', (0, 3, 0, 0)),
            ('feed-5', (-0.05, 0, 0, 0)), ('feed-10', (-0.10, 0, 0, 0)), ('feed+5', (0.05, 0, 0, 0)), ('feed+10', (0.10, 0, 0, 0)),
            ('Tsw-3_feed-10', (-0.10, -3, 0, 0)), ('Tsw-3_feed+10', (0.10, -3, 0, 0)), ('Tsw+3_feed-10', (-0.10, 3, 0, 0)),
            ('Tin-5', (0, 0, -5, 0)), ('Tin+5', (0, 0, 5, 0)), ('N2-0.005', (0, 0, 0, -0.005)), ('N2+0.005', (0, 0, 0, 0.005))]
    orig, acc = C.system, C.ACCEPT
    try:
        for kind in ('optimum', 'fixed MV'):
            if kind == 'fixed MV':
                C.system = Sim(base['W'], active_ua, uafix, square=True)
                C.ACCEPT = tuple(acc) + ('Feasible_Point_Found',)
            else:
                C.system = Sim(None, [], uafix, square=False)
                C.ACCEPT = acc
            for tag, d in plan:
                t = time.time()
                q = C.at_d(p0, d)
                if kind == 'fixed MV':
                    m, r = C.solve_at(q, extra=extra, fix=fix, obj=lambda mm: mm.Wtot * 0.0, log=print)
                else:
                    m, r = C.solve_at(q, extra=extra, log=print)
                row = dict(tag=tag, d=list(d), kind=kind)
                if r.get('ok'):
                    row.update(profile(m, r))
                    if kind == 'fixed MV':
                        row['residual'] = float(m.true_violation())
                else:
                    row.update(ok=False, status=r.get('status'))
                res['cases'].append(row)
                print(kind, tag, row.get('ok'), row.get('valid'), row.get('J'), row.get('Tng_K', [None] * 5)[4],
                      round(time.time() - t, 1), flush=True)
                GEO.write_text(json.dumps(res, indent=1, default=float) + '\n')
    finally:
        C.system, C.ACCEPT = orig, acc
    res['run_s'] = time.time() - t0
    GEO.write_text(json.dumps(res, indent=1, default=float) + '\n')


def run_hot():
    """Warm-seawater optima by continuation (dTsw +0.5 K per point, each point starting from the reconstruction of
    the previous optimum), with the emulator geometry (RPC-MP, RPC-LP at their mode-I UA); then the feed ramp at the
    warmest point reached. Written to data/v10_hot.json."""
    t0 = time.time()
    HOT = HERE / 'data' / 'v10_hot.json'
    B = json.loads((V10 / 'results' / 'mode_I_released.json').read_text())
    p0, extra0 = B['p'], B['extra']
    base = json.loads(OUT.read_text())['base']
    uafix = {k: base['UA'][k] for k in ('RPC-MP', 'RPC-LP')}
    res = dict(source='model/v10 (unchanged code), PR, continuation in Tsw, RPC UA held at mode I', uafix=uafix, cases=[])
    orig = C.system
    C.system = Sim(None, [], uafix, square=False)
    try:
        for seq in ([(0, 0.5 * k, 0, 0) for k in range(1, 7)], [(-0.05 * k, 3.0, 0, 0) for k in range(1, 3)]):
            p, extra = p0, dict(extra0)
            for d in seq:
                t = time.time()
                tag = 'Tsw%+.1f' % d[1] + ('_feed%+d' % round(100 * d[0]) if d[0] else '')
                q = C.at_d(p0, d)
                if p is not p0:                     # start from the previous optimum, at the new disturbance
                    q = C.at_d(p, (0, 0, 0, 0)); q['Tsw'] = p0['Tsw'] + d[1]
                    q['ng'] = dict(q['ng'], F=p0['ng']['F'] * (1 + d[0]))
                m, r = C.solve_at(q, extra=extra, log=print)
                row = dict(tag=tag, d=list(d), kind='optimum')
                if r.get('ok'):
                    row.update(profile(m, r))
                    extra = r['extra']; p = C.reconstruction(m)
                else:
                    row.update(ok=False, status=r.get('status'))
                res['cases'].append(row)
                print('hot', tag, row.get('ok'), row.get('valid'), row.get('J'), row.get('status'), round(time.time() - t, 1), flush=True)
                HOT.write_text(json.dumps(res, indent=1, default=float) + '\n')
                if not r.get('ok'):
                    break
    finally:
        C.system = orig
    res['run_s'] = time.time() - t0
    HOT.write_text(json.dumps(res, indent=1, default=float) + '\n')


def run():
    t0 = time.time()
    B = json.loads((V10 / 'results' / 'mode_I_released.json').read_text())
    p0, extra = B['p'], B['extra']
    res = dict(source='model/v10 (unchanged code), PR, base results/mode_I_released.json', cases=[], opt=[])
    m0, r0 = C.solve_at(p0, extra=extra, log=print)
    assert r0.get('ok') and abs(r0['J'] - B['r']['J']) < 0.05, r0.get('J')
    base = profile(m0, r0)
    res['base'] = base
    res['ua_limits'] = C.limits()
    print('base', base['J'], base['W_MW'], time.time() - t0, flush=True)
    OUT.write_text(json.dumps(res, indent=1, default=float) + '\n')
    fix = {'F.' + k: base['F'][k] for k in ('pr1', 'pr2', 'lr', 'sr')}
    fix.update({c + '.Ph': base['P'][c]['Ph'] for c in ('pr', 'lr', 'sr')})
    active_ua = [k for k, v in base['UA'].items() if abs(v - C.limits()[k]) < 1e-6 * max(1, v)]
    res['active_ua'] = active_ua
    cases = [('Tsw-3', (0, -3, 0, 0)), ('Tsw+3', (0, 3, 0, 0)), ('feed-10', (-0.10, 0, 0, 0)), ('feed+10', (0.10, 0, 0, 0)),
             ('Tsw-3_feed-10', (-0.10, -3, 0, 0)), ('Tsw-3_feed+10', (0.10, -3, 0, 0)), ('Tsw+3_feed-10', (-0.10, 3, 0, 0)),
             ('Tsw+3_feed+10', (0.10, 3, 0, 0)), ('Tin-5', (0, 0, -5, 0)), ('Tin+5', (0, 0, 5, 0)),
             ('N2-0.005', (0, 0, 0, -0.005)), ('N2+0.005', (0, 0, 0, 0.005)),
             ('Tsw+1', (0, 1, 0, 0)), ('feed+2', (0.02, 0, 0, 0))]
    wrap = Sim(base['W'], active_ua)
    orig, acc = C.system, C.ACCEPT
    C.system = wrap
    C.ACCEPT = tuple(acc) + ('Feasible_Point_Found',)   # IPOPT status of a square system
    try:
        for tag, d in cases:
            t = time.time()
            q = C.at_d(p0, d)
            m, r = C.solve_at(q, extra=extra, fix=fix, obj=lambda mm: mm.Wtot * 0.0, log=print)
            row = dict(tag=tag, d=list(d), kind='simulator')
            if r.get('ok'):
                row.update(profile(m, r)); row['residual'] = float(m.true_violation())
            else:
                row.update(ok=False, status=r.get('status'))
            res['cases'].append(row)
            print('sim', tag, row.get('ok'), row.get('valid'), row.get('Tng_K', [None] * 5)[4], round(time.time() - t, 1), flush=True)
            OUT.write_text(json.dumps(res, indent=1, default=float) + '\n')
    finally:
        C.system, C.ACCEPT = orig, acc
    for tag, d in cases[:8]:
        t = time.time()
        q = C.at_d(p0, d)
        m, r = C.solve_at(q, extra=extra, fix=fix, log=print)
        row = dict(tag=tag, d=list(d), kind='reoptimised_F_Ph_held')
        if r.get('ok'):
            row.update(profile(m, r)); row['active'] = [a for a in study.active(m) if _KEEP.search(a) and not _DROP.search(a)]
        else:
            row.update(ok=False, status=r.get('status'))
        res['opt'].append(row)
        print('opt', tag, row.get('ok'), row.get('valid'), row.get('J'), round(time.time() - t, 1), flush=True)
        OUT.write_text(json.dumps(res, indent=1, default=float) + '\n')
    res['run_s'] = time.time() - t0
    OUT.write_text(json.dumps(res, indent=1, default=float) + '\n')


if __name__ == '__main__':
    if 'opt' in sys.argv[1:]:
        run_opt()
    elif 'geo' in sys.argv[1:]:
        run_geo()
    elif 'hot' in sys.argv[1:]:
        run_hot()
    else:
        run()
