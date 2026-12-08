"""Downstream cost of an interface temperature, from the full plant model.

An equipment model that stops at a boundary needs a price for what it hands on. A linear price
k on the outlet temperature (k_down) is a first-order Taylor term and only holds if the parts are
decoupled. This script gives the cost itself: hold the NG temperature at one section boundary,
re-optimise every other operating variable of the whole MFC (compositions fixed, exchanger UA at
the plant's values, LNG at -155 C, as in operation.py and lossmap.py), and record the power of
each cycle. Marching the held temperature in small steps, each solve started from the one before,
keeps every solve on a working plant.

    --k 0   NG feed temperature into PCHX1 (seawater cooler outlet, equipment 1): a parameter of
            the model, not a variable, so it is set in the base data; downstream = all cycles
    --k 2   NG out of PCHX2 (precooler outlet, equipment 2+3): downstream = LR + SR
    --k 3   NG out of LCHX (liquefaction outlet, equipment 4):  downstream = SR

Usage: PYTHONPATH=. python3 -m optim.mfc.downstream --k 2 --lo -68 --hi -42 [--N 16] [--out DIR]
Output: <out>/downstream_Tng<k>_N<N>.json, rewritten after every point."""
import copy, json, os, sys, time
import numpy as np
from .mfc import solve_stage, point_from_site
from .run import OUT, load
from .operation import ua_base

K0 = 273.15
OPFREE = {'Tng1', 'Tng2', 'Tng3', 'P_pr', 'P_lr', 'P_sr'}
DOWN = {0: ('PR1', 'PR2', 'LR', 'SR1', 'SR2'), 2: ('LR', 'SR1', 'SR2'), 3: ('SR1', 'SR2')}


def arg(argv, k, d): return type(d)(argv[argv.index(k) + 1]) if k in argv else d


def record(m, held):
    r = m.report()
    pt = m.solution_point()
    return {'held_C': held, 'W_MW': r['W_MW'], 'W': r['W'], 'Q': r['Q'],
            'Tng_C': [t - K0 for t in pt['Tng']], 'P': pt['P'], 'F': pt['F'], 'point': pt}


def main(argv):
    k = arg(argv, '--k', 2); N = arg(argv, '--N', 16)
    lo, hi = arg(argv, '--lo', -68.0), arg(argv, '--hi', -42.0)
    out_dir = arg(argv, '--out', OUT); os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f'downstream_Tng{k}_N{N}.json')
    op = load('op')
    pt0, base = point_from_site()
    ua = ua_base(pt0, base, N)
    kw = dict(N=N, dTmin=0.2, near=0.5, max_iter=25, ua=ua, tolW=5e-4,
              box0={'T': 4.0, 'P': 1.0, 'z': 0.0}, log=lambda s: None, max_fail=3)

    t = time.time()
    m, st, _, _ = solve_stage(op['point'], base, set(OPFREE), **{k_: v for k_, v in kw.items() if k_ not in ('tolW', 'box0', 'max_fail')})
    c = record(m, None); c['status'] = st; c['seconds'] = time.time() - t
    x0 = c['Tng_C'][k]
    print(f'centre (operation optimum, N = {N}): W* = {c["W_MW"]:.4f} MW, Tng{k} = {x0:.2f} C, {c["seconds"]:.0f} s', flush=True)
    pts = [c]

    def dump():
        json.dump({'k': k, 'N': N, 'down': DOWN[k], 'centre': c, 'points': sorted(pts[1:], key=lambda p: p['held_C'])},
                  open(path, 'w'), indent=1, default=float)

    # march up and down from the centre; each solve starts from its neighbour. A failed solve is
    # retried with half the step (down to 1/8 K) and a tighter trust box before a direction is given up:
    # a stalled solve and a true infeasibility look the same to a single attempt.
    kw2 = dict(kw, max_iter=60, max_fail=8, box0={'T': 2.0, 'P': 0.5, 'z': 0.0})
    for direction, end in ((+1, hi), (-1, lo)):
        start = c['point']; x = x0
        step = 1.0
        while (x - end) * direction < -1e-9:
            # whole kelvins when the step is 1 K (the first step from the centre goes to the next one)
            xt = (np.floor(x + 1e-9) + 1 if direction > 0 else np.ceil(x - 1e-9) - 1) if step >= 1.0 else x + direction * step
            t = time.time()
            if k == 0:              # feed temperature: change the data, hold nothing
                b = copy.deepcopy(base); b['p']['ng']['T'] = float(xt)
                m, st, _, hist = solve_stage(start, b, set(OPFREE), **kw2)
            else:
                m, st, _, hist = solve_stage(start, base, set(OPFREE), hold={f'Tng{k}': xt + K0}, **kw2)
            if not hist:
                if step > 0.125 + 1e-9:
                    step /= 2
                    print(f'Tng{k} {xt:.3f} C: {st}, retry with step {step} K', flush=True)
                    continue
                print(f'Tng{k} {xt:.3f} C: {st} at the smallest step - stop this direction', flush=True)
                break
            x = xt
            p = record(m, float(x)); p['status'] = st; p['seconds'] = time.time() - t
            pts.append(p); start = p['point']; dump()
            wd = sum(p['W'][n] for n in DOWN[k])
            print(f'Tng{k} {x:7.3f} C: W {p["W_MW"]:.4f}  down {wd:.4f} MW  ({st}, {p["seconds"]:.0f} s)', flush=True)
            step = min(1.0, 2 * step) if abs(x - np.round(x)) < 1e-9 else step   # grow back on whole kelvins
    dump()
    print('wrote', path)


if __name__ == '__main__':
    main(sys.argv[1:])
