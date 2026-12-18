#!/usr/bin/env python3
"""Warm-seawater adjudication (WS5 against WS6): v10 at Tsw above 12 C, started directly from mode I.

    cd /home/user/830102726 && python3 -I context/model-1812/verify/warm.py      (about 5-10 min)

For each case: start rule off (mode I seed, as model/emulator/v10_cases.py run_hot) or on (start PR discharge raised
to plant.pr_limit + 0.02 bar, as model/v10/ws6_sens.py); geometry free (plain v10: every UA <= plant UA) or fixed
(RPC-MP, RPC-LP held at their mode-I UA, the emulator geometry of v10_cases.Sim). Solver: composition.solve_at with
the stored regime (the call v10_cases.py makes). Nothing outside verify/out/ is written.
"""
import sys, json, time, pathlib
from copy import deepcopy
R = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(R / 'model' / 'v10')); sys.path.insert(0, str(R / 'model' / 'emulator'))
import composition as C                     # calls choose('PR')
from basis import choose
choose('PR')
import plant, loops
import v10_cases as V                       # Sim wrapper only; its run functions are not called
OUT = pathlib.Path(__file__).resolve().parent / 'out' / 'warm.json'

B = json.loads((R / 'model/v10/results/mode_I_released.json').read_text())
p0, extra = B['p'], B['extra']
base = json.loads((R / 'model/emulator/data/v10_cases.json').read_text())['base']
uafix = {k: base['UA'][k] for k in ('RPC-MP', 'RPC-LP')}
cases = [(0.0, 0.5), (0.0, 3.0), (-0.05, 3.0)]
res = dict(method=__doc__, uafix=uafix, rows=[])
orig = C.system
for feed, dT in cases:
    for geo in ('free', 'fixed'):
        if feed and geo == 'free': continue
        for rule in (False, True):
            q = C.at_d(p0, (feed, dT, 0, 0))
            lim = plant.pr_limit(q)
            Ph0 = q['pr']['Ph']
            if rule and Ph0 < lim - 1e-3: q['pr'] = dict(q['pr'], Ph=lim + 0.02)
            C.system = V.Sim(None, [], uafix, square=False) if geo == 'fixed' else orig
            t = time.time()
            try:
                m, r = C.solve_at(q, extra=extra, log=lambda *a, **k: None)
            finally:
                C.system = orig
            row = dict(feed=feed, dTsw=dT, Tsw=p0['Tsw'] + dT, geometry=geo, start_rule=rule, Ph_start=q['pr']['Ph'],
                       Ph_mode_I=Ph0, pr_limit=lim, ok=bool(r.get('ok')), status=r.get('status'), seconds=round(time.time() - t, 1))
            if r.get('ok'):
                row.update(J=r['J'], valid=bool(r.get('valid')), good=bool(loops.good(r)), prLiq=r.get('prLiq'),
                           dW_kW=r.get('dW_kW'), max_violation=float(m.max_violation()), W_MW=r['W_MW'],
                           Ph=r['P']['pr']['Ph'] if isinstance(r.get('P'), dict) else None,
                           motors=r.get('motors'), active=sorted(loops.plant_active(m)))
            res['rows'].append(row)
            print({k: row.get(k) for k in ('Tsw', 'feed', 'geometry', 'start_rule', 'ok', 'status', 'J', 'valid', 'good', 'seconds')}, flush=True)
            OUT.write_text(json.dumps(res, indent=1, default=float) + '\n')
