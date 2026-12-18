#!/usr/bin/env python3
"""WS1 make-up closure: loop composition = sum of weights x source columns (inventory column = base composition),
weights >= 0, sum 1; composition inside +-0.1 of the base; for every stored optimum and multistart/seawater point.
    python3 -I context/model-1812/verify/ws1_closure.py      (< 1 s, reads model/v10/results/ws1, writes out/WS1/closure.json)"""
import json, pathlib, numpy as np
R = pathlib.Path(__file__).resolve().parents[3]; W1 = R / 'model/v10/results/ws1'
OUT = pathlib.Path(__file__).resolve().parent / 'out' / 'WS1' / 'closure.json'
base = json.loads((W1 / 'opt_A.json').read_text())['X0']
rows = []
def check(tag, o, sources, x0=base):
    if not o or 'z' not in o or 'w' not in o: return
    r = dict(tag=tag, J=o.get('J'), valid=o.get('valid'))
    for L in ('pr', 'lr', 'sr'):
        w = o['w'][L]; z = np.array(o['z'][L]); acc = np.zeros(4)
        for k, v in w.items():
            col = np.array(x0[L]) if k == 'inventory' else np.array(sources[L][k])
            acc += v * col
        r[L] = dict(sum_w=sum(w.values()), min_w=min(w.values()), comp_residual=float(np.abs(acc - z).max()),
                    box_excess=float(max(0.0, (np.abs(z - np.array(base[L])) - 0.1).max())), sum_z=float(z.sum()), min_z=float(z.min()))
    rows.append(r)
for f in ('opt_A', 'opt_Bhold', 'opt_B'):
    d = json.loads((W1 / f'{f}.json').read_text()); check(f, d['optimum'], d['sources'])
for f in ('multistart_Bhold', 'multistart_B'):
    d = json.loads((W1 / f'{f}.json').read_text()); src = json.loads((W1 / ('opt_Bhold.json' if 'hold' in f else 'opt_B.json')).read_text())['sources']
    for i, run in enumerate(d['runs']):
        check(f'{f}[{i}]', run.get('optimum', run), src)
worst = dict(comp_residual=max(r[L]['comp_residual'] for r in rows for L in ('pr', 'lr', 'sr')),
             box_excess=max(r[L]['box_excess'] for r in rows for L in ('pr', 'lr', 'sr')),
             min_w=min(r[L]['min_w'] for r in rows for L in ('pr', 'lr', 'sr')),
             sum_w_dev=max(abs(r[L]['sum_w'] - 1) for r in rows for L in ('pr', 'lr', 'sr')),
             min_z=min(r[L]['min_z'] for r in rows for L in ('pr', 'lr', 'sr')),
             sum_z_dev=max(abs(r[L]['sum_z'] - 1) for r in rows for L in ('pr', 'lr', 'sr')))
OUT.write_text(json.dumps(dict(method=__doc__, n=len(rows), worst=worst, rows=rows), indent=1, default=float))
print(len(rows), worst)
