"""Probe a failed held-temperature solve: retry from the last good point in small steps with the
solver's own log on, so that a true infeasibility can be told from a stalled solve.

Usage: PYTHONPATH=. python3 -m optim.mfc.probe --k 2 --json <downstream json> --from -52 --to -50 --step 0.25"""
import json, sys
import numpy as np
from .mfc import solve_stage, point_from_site
from .operation import ua_base

K0 = 273.15
OPFREE = {'Tng1', 'Tng2', 'Tng3', 'P_pr', 'P_lr', 'P_sr'}


def arg(argv, k, d): return type(d)(argv[argv.index(k) + 1]) if k in argv else d


def main(argv):
    k = arg(argv, '--k', 2); src = arg(argv, '--json', ''); x0 = arg(argv, '--from', -52.0)
    x1 = arg(argv, '--to', -50.0); step = arg(argv, '--step', 0.25); N = arg(argv, '--N', 16)
    d = json.load(open(src))
    pts = [d['centre']] + d['points']
    start = min(pts, key=lambda p: abs((p['held_C'] if p['held_C'] is not None else p['Tng_C'][k]) - x0))['point']
    pt0, base = point_from_site()
    ua = ua_base(pt0, base, N)
    x = x0
    while (x1 - x) * np.sign(x1 - x0) > 1e-9:
        x = x + step * np.sign(x1 - x0)
        print(f'--- hold Tng{k} = {x:.2f} C', flush=True)
        m, st, _, hist = solve_stage(start, base, set(OPFREE), N=N, dTmin=0.2, near=0.5, max_iter=60, ua=ua,
                                     hold={f'Tng{k}': x + K0}, tolW=5e-4, box0={'T': 2.0, 'P': 0.5, 'z': 0.0},
                                     log=print, max_fail=8)
        if not hist:
            print(f'FAILED at {x:.2f}: {st}', flush=True); break
        r = m.report(); start = m.solution_point()
        print(f'OK {x:.2f}: W {r["W_MW"]:.4f}  LR {r["W"]["LR"]:.4f}  SR {r["W"]["SR1"] + r["W"]["SR2"]:.4f}  '
              f'P {start["P"]}  dTmin-binding? see log', flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
