#!/usr/bin/env python3
"""Plant states at the drums of System 25 (equipment 40-52) for the base and the disturbance set, from model v10.

    cd <repo> && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I equipment/tools/ws2e/cases.py
    result: equipment/tools/ws2e/runs/cases.json  (nothing is written to model/v10/results)

Every case is the v10 plant optimum (Peng-Robinson, choose('PR')), started from the corrected mode I optimum
(results/mode_I_released.json through loops.start()) and solved with loops.solve_free at the disturbed point
(composition.at_d). Seawater cases follow the warm-case start rule (model/v10/ws6_sens.py): the start's PR
discharge pressure is raised to plant.pr_limit + 0.02 bar when it lies below it. Feed +-10 % are reached by
continuation through +-5 %. Disturbances: seawater 3 / 9 C (v10 Tsw 9 / 15 C, PLAN.md section 0), feed -10/-5/+5/+10 %.

For each solved case the operating point is re-evaluated with the site property package (site.run, the same
Peng-Robinson code as equipment/00-plant-map/stream_map.py), and the states of the streams that enter and leave
the drums are stored with their flows: the level-valve inlets/outlets (prSub1, prSub2, prJT1, prJT2), the PR vapour
headers (prMPv, prLPv), the PR condenser outlet (prLiq), the LR and SR let-down outlets (lrJT, srJT) and the
LR / SR suction vapour (lrRet, srRet), with the core split of the PR levels.
J of every case is compared with the stored v10 case results (model/v10/results/ws6/sens.json,
equipment/tools/ws2b/runs/dist.json).
"""
import os, sys, json, time, pathlib
for _k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_k] = '1'
ROOT = pathlib.Path(__file__).resolve().parents[3]
V10 = ROOT / 'model' / 'v10'
sys.path.insert(0, str(V10))
from copy import deepcopy
from basis import choose
choose('PR')
import loops, plant                                   # noqa: E402
from loops import solve_free, good, at_d             # noqa: E402
from plant import reconstruction                      # noqa: E402
from optim.mfc import site                            # noqa: E402

OUT = pathlib.Path(__file__).resolve().parent / 'runs' / 'cases.json'
KEYS = ['prLiq', 'prSub1', 'prSub2', 'prJT1', 'prJT2', 'prMPv', 'prLPv', 'lr3', 'lrJT', 'lrRet', 'sr4', 'srJT', 'srRet']
CASES = [('nominal', (0., 0., 0., 0.), None), ('Tsw9', (0., -3., 0., 0.), None), ('Tsw15', (0., 3., 0., 0.), None),
         ('feed-5', (-0.05, 0., 0., 0.), None), ('feed+5', (0.05, 0., 0., 0.), None),
         ('feed-10', (-0.10, 0., 0., 0.), 'feed-5'), ('feed+10', (0.10, 0., 0., 0.), 'feed+5')]


def point_of(m):
    p = reconstruction(m)
    p['Tsw'] = m.val(m.cool) - 273.15
    p['ng']['T'] = m.val(m.feed_temp) - 273.15
    p['ng']['z'] = list(map(m.val, m.z['ng']))
    return p


def states(m, r):
    p = point_of(m)
    b = site.run(p)
    S = b['pts']
    st = {k: dict(T=S[k]['T'], P=S[k]['P']) for k in KEYS}
    return dict(point=dict(Tsw=p['Tsw'], Tng=p['Tng'], F_feed=p['ng']['F'],
                           P={c: {k: p[c][k] for k in ('Ph', 'Pm', 'Pl') if k in p[c]} for c in ('pr', 'lr', 'sr')},
                           z={c: p[c]['z'] for c in ('pr', 'lr', 'sr')}),
                F=r['F'], F_site=b['F'], split={x['id']: x['Fc'] for x in b['split']}, states=st)


def main():
    p0, m0, r0 = loops.start()
    ex0 = r0.get('extra', {})
    out = {}
    if OUT.exists():
        out = json.loads(OUT.read_text())
    sols = {'nominal': m0}
    only = sys.argv[1:]
    for name, d, via in CASES:
        if only and name not in only and name != 'nominal': continue
        t0 = time.time()
        if name == 'nominal':
            m, r = m0, r0
        else:
            tries = []
            starts = [(deepcopy(p0), d[0], ex0)]
            if via and via in sols:
                dv = CASES[[c[0] for c in CASES].index(via)][1][0]
                starts.append((reconstruction(sols[via]), (1 + d[0]) / (1 + dv) - 1, ex0))
            for base, d0, ex in starts:
                p = at_d(base, (d0, d[1], d[2], d[3]))
                lim = plant.pr_limit(p)
                if p['pr']['Ph'] < lim - 1e-3: p['pr'] = dict(p['pr'], Ph=lim + 0.02)
                m, r = solve_free(p, extra=ex, log=lambda *s: None)
                tries.append((m, r))
                if r.get('ok') and good(r): break
            okt = [t for t in tries if t[1].get('ok') and good(t[1])] or tries
            m, r = min(okt, key=lambda t: t[1].get('J') or 1e99)
        rec = dict(d=list(d), ok=bool(r.get('ok')), valid=bool(good(r)) if r.get('ok') else False,
                   J=r.get('J'), W_MW=r.get('W_MW'), prLiq=r.get('prLiq'), motors=r.get('motors'),
                   active=loops.plant_active(m) if r.get('ok') else None, seconds=None)
        if r.get('ok'):
            rec.update(states(m, r))
            sols[name] = m
        rec['seconds'] = time.time() - t0
        if not (only and name == 'nominal' and name in out): out[name] = rec
        print(name, rec['ok'], rec['valid'], rec['J'], round(rec['seconds'], 1), flush=True)
        OUT.write_text(json.dumps(out, indent=1) + '\n')
    # comparison with the stored case results
    ref = {}
    try:
        s6 = json.loads((V10 / 'results' / 'ws6' / 'sens.json').read_text())
        ref.update({'Tsw9': s6['tsw9']['J'], 'Tsw15': s6['tsw15']['J']})
    except Exception: pass
    try:
        db = json.loads((ROOT / 'equipment/tools/ws2b/runs/dist.json').read_text())
        for k in db:
            ref.setdefault(k, db[k].get('J'))
    except Exception: pass
    for k, v in out.items():
        if k in ref and v.get('J') is not None and ref[k] is not None:
            v['J_stored'] = ref[k]; v['dJ_vs_stored'] = v['J'] - ref[k]
    OUT.write_text(json.dumps(out, indent=1) + '\n')


if __name__ == '__main__':
    main()
