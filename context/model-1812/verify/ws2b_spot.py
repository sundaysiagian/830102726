#!/usr/bin/env python3
"""Spot check of three WS2b plant points (equipment/tools/ws2b/runs/*.json), re-solved here without v10runs.py.

    cd /home/user/830102726 && python3 -I context/model-1812/verify/ws2b_spot.py      (about 3-5 min)

Points: eta 0.90 (eta.json, continuation 0.86 -> 0.90, every step rebuilt with loops.solve_free), pr.Pm held at
mode I + 0.25 bar (prices.json k = +1, held through loops.with_fix + fix=), feed +10 % (dist.json). Each starts
from results/mode_I_released.json. Writes out/ws2b_spot.json only.
"""
import sys, json, pathlib
R = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(R / 'model' / 'v10'))
import composition as C
from basis import choose
choose('PR')
import loops
from loops import solve_free, good, reconstruction, at_d
OUT = pathlib.Path(__file__).resolve().parent / 'out' / 'ws2b_spot.json'
RUNS = R / 'equipment/tools/ws2b/runs'
q = lambda *a, **k: None
p0, m0, r0 = loops.start()
ex0 = r0.get('extra', {})
res = dict(method=__doc__, J0=r0['J'], rows=[])


def rec(tag, m, r, stored):
    row = dict(tag=tag, ok=bool(r.get('ok')), valid=bool(good(r)) if r.get('ok') else False, J=r.get('J'), W_MW=r.get('W_MW'),
               motors=r.get('motors'), active=sorted(loops.plant_active(m)) if r.get('ok') else None, stored=stored)
    if r.get('ok') and stored.get('J') is not None:
        row['dJ_vs_stored'] = r['J'] - stored['J']
        if stored.get('W_MW') is not None: row['dW_MW_vs_stored'] = r['W_MW'] - stored['W_MW']
    res['rows'].append(row); print(tag, {k: row.get(k) for k in ('ok', 'valid', 'J', 'W_MW', 'dJ_vs_stored')}, flush=True)
    OUT.write_text(json.dumps(res, indent=1, default=float) + '\n')


eta = json.loads((RUNS / 'eta.json').read_text())['0.9'][-1]
p, ex = reconstruction(m0), dict(ex0)
for e in (0.86, 0.90):
    qq = dict(p); qq['eta'] = e
    m, r = solve_free(qq, extra=ex, log=q)
    if not r.get('ok'): break
    p, ex = reconstruction(m), r.get('extra', {})
rec('eta0.90', m, r, dict(J=eta['J'], W_MW=eta['W_MW'], active=eta.get('active')))

pts = json.loads((RUNS / 'prices.json').read_text())['pr.Pm']['points']
pt = [x for x in pts if x['k'] == 1][0]
fix = {'pr.Pm': pt['v']}
m, r = solve_free(loops.with_fix(reconstruction(m0), fix), extra=ex0, fix=fix, log=q)
rec('pr.Pm+0.25', m, r, dict(J=pt['J'], W_MW=pt.get('W_MW'), src=pt.get('src')))

st = json.loads((RUNS / 'dist.json').read_text())['feed+10']
m, r = solve_free(at_d(reconstruction(m0), (0.10, 0, 0, 0)), extra=ex0, log=q)
rec('feed+10', m, r, dict(J=st['J'], W_MW=st['W_MW'], active=st.get('active'), src=st.get('src')))
