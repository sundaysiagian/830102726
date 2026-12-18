#!/usr/bin/env python3
"""Independent re-solve of two WS1 multistart points (case B hold): the 'e06 SR' start and the 'random 2' start
(seed 1812, same generator as ws1_run.multistart). Nothing in model/v10/results is written; out/WS1/ms2.json.
    python3 -I context/model-1812/verify/ws1_ms2.py      (about 5 min)"""
import sys, json, time, pathlib, numpy as np
V = pathlib.Path(__file__).resolve().parents[3] / 'model' / 'v10'
sys.path.insert(0, str(V))
import os; os.chdir(V)
import ws1_run as W
stored = {r['start']: r for r in json.loads((V / 'results/ws1/multistart_Bhold.json').read_text())['runs']}
e06 = json.loads((V.parent.parent / 'equipment/06-ratio-control-composition/summary.json').read_text())['z_opt']
rng = np.random.default_rng(1812); rnd = []
for i in range(3):
    z = {}
    for c in W.LOOPS:
        v = np.asarray(W.X0[c]) + np.where(np.asarray(W.X0[c]) > 0, rng.uniform(-0.04, 0.04, 4), 0)
        v = np.clip(v, 0, None); z[c] = (v / v.sum()).tolist()
    rnd.append(z)
out = []
for name, z in [('e06 SR', e06['sr']), ('random 2', rnd[1])]:
    zp, w0 = W.project('B', 'hold', z)
    t0 = time.perf_counter()
    m, h = W.optimise(W.Spec('B', 'hold'), p0=W.with_z(W.P0, zp), w0=w0, log=lambda *a, **k: None)
    r = W.rec(m, h[-1])
    s = stored[name]
    zdev = max(abs(a - b) for L in ('pr', 'lr', 'sr') for a, b in zip(r['z'][L], s['z'][L]))
    sdev = max(abs(a - b) for L in ('pr', 'lr', 'sr') for a, b in zip(zp[L], s['z_start'][L]))
    out.append(dict(start=name, valid=r['valid'], J=r['J'], J_stored=s['J'], dJ=r['J'] - s['J'], z_dev=zdev,
                    start_dev=sdev, dW_kW=r['dW_kW'], seconds=time.perf_counter() - t0))
    print(out[-1], flush=True)
(pathlib.Path(__file__).parent / 'out/WS1/ms2.json').write_text(json.dumps(out, indent=1, default=float))
