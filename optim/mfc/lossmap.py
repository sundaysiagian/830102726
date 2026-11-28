"""Loss map of the operation problem over two operating degrees of freedom.

At each grid point the two chosen variables are held at the grid values and every other operating
variable is re-optimised (compositions fixed, as in operation; exchanger UA at the plant's values;
LNG at -155 C). Loss = W(grid point) - W*(operation optimum, same grid N).

Each grid point is reached by continuation from a solved neighbour (the operation optimum at the
centre): the held values move in small sub-steps, each solved from the one before, so every solve
starts from a working plant. Two workers split the grid (--part 0/2, 1/2: left and right halves).

Usage: PYTHONPATH=. python3 -m optim.mfc.lossmap [--x Tng1] [--y sr.Pm] [--dx 6] [--dy 3] [--n 5] [--part 0/2] [--N 16]"""
import json, os, sys, time
import numpy as np
from .mfc import solve_stage, point_from_site
from .run import OUT, load
from .operation import ua_base

OPFREE = {'Tng1', 'Tng2', 'Tng3', 'P_pr', 'P_lr', 'P_sr'}   # operation: compositions fixed, LNG at -155 C


def arg(argv, k, d): return type(d)(argv[argv.index(k) + 1]) if k in argv else d


def getvar(pt, name):
    if name.startswith('Tng'): return pt['Tng'][int(name[3:])]
    c, n = name.split('.'); return pt['P'][c][n]


def main(argv):
    xv, yv = arg(argv, '--x', 'Tng1'), arg(argv, '--y', 'Tng2')
    n, N = arg(argv, '--n', 5), arg(argv, '--N', 16)
    dx, dy = arg(argv, '--dx', 6.0), arg(argv, '--dy', 6.0)
    k, K = map(int, arg(argv, '--part', '0/1').split('/'))
    op = load('op')
    pt0, base = point_from_site()
    ua = ua_base(pt0, base, N)
    sub = lambda v: 1.0 if v.startswith('Tng') else 0.5        # largest sub-step (K or bar)
    x0, y0 = getvar(op['point'], xv), getvar(op['point'], yv)
    xs = x0 + np.linspace(-dx, dx, n); ys = y0 + np.linspace(-dy, dy, n)
    c = n // 2
    mine = [(i, j) for i in range(n) for j in range(n) if (K == 1 or (i <= c if k == 0 else i >= c))]
    path = os.path.join(OUT, f'loss_{xv}_{yv}_N{N}_n{n}_dx{dx:g}_p{k}.json')
    out = []; sol = {}

    def solve_at(start_pt, start_xy, target_xy):
        steps = int(max(np.ceil(abs(target_xy[0] - start_xy[0]) / sub(xv)), np.ceil(abs(target_xy[1] - start_xy[1]) / sub(yv)), 1))
        pt = start_pt; st = None; m = None
        for s in range(1, steps + 1):
            h = {xv: start_xy[0] + (target_xy[0] - start_xy[0]) * s / steps, yv: start_xy[1] + (target_xy[1] - start_xy[1]) * s / steps}
            m, st, _, hist = solve_stage(pt, base, set(OPFREE), N=N, dTmin=0.2, near=0.5, max_iter=25, ua=ua, hold=h,
                                         tolW=5e-4, box0={'T': 4.0, 'P': 1.0, 'z': 0.0}, log=lambda s: None, max_fail=3)
            if not hist: return None, st
            pt = m.solution_point()
        return m, st

    # centre: the operation optimum re-solved on this grid (N), nothing held
    m, st, _, _ = solve_stage(op['point'], base, set(OPFREE), N=N, dTmin=0.2, near=0.5, max_iter=25, ua=ua, log=lambda s: None)
    Wstar = m.val(m.Wtot); cpt = m.solution_point()
    sol[(c, c)] = (cpt, (getvar(cpt, xv), getvar(cpt, yv)))
    print(f'centre (optimum, N = {N}): W* = {Wstar:.4f} MW, {xv} {getvar(cpt, xv):.3f}, {yv} {getvar(cpt, yv):.3f}', flush=True)
    todo = [p for p in mine if p != (c, c)]
    while todo:
        # next: the pending point closest to a solved one
        best = min(((abs(i - a) + abs(j - b), (i, j), (a, b)) for (i, j) in todo for (a, b) in sol), key=lambda t: t[0])
        _, (i, j), (a, b) = best
        todo.remove((i, j))
        t = time.time()
        spt, sxy = sol[(a, b)]
        m, st = solve_at(spt, sxy, (xs[i], ys[j]))
        ok = m is not None
        W = m.val(m.Wtot) if ok else None
        if ok: sol[(i, j)] = (m.solution_point(), (xs[i], ys[j]))
        out.append({'i': i, 'j': j, 'x': float(xs[i]), 'y': float(ys[j]), 'W': W, 'loss': (W - Wstar) if ok else None, 'status': st, 'from': [a, b], 'seconds': time.time() - t})
        json.dump({'x': xv, 'y': yv, 'xs': xs.tolist(), 'ys': ys.tolist(), 'N': N, 'Wstar': Wstar, 'centre': [getvar(cpt, xv), getvar(cpt, yv)], 'cells': out}, open(path, 'w'), indent=1)
        print(f'({i},{j}) {xv} {xs[i]:.2f}, {yv} {ys[j]:.2f} from ({a},{b}): {st}, W = {W if W is None else round(W, 4)} MW, {time.time() - t:.0f} s', flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
