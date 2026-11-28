"""Minimum approach temperature sweep: continuation from the full optimum at dTmin = 0.9 K to larger
dTmin (bigger margin in every exchanger section, less exchanger area needed), each from the previous.

Usage: PYTHONPATH=. python3 -m optim.mfc.sweep [--N 32] [1.2 1.5 2 2.5 3]"""
import sys, time
from .mfc import solve_stage, point_from_site
from .run import STAGES, check_with_site, save, load


def main(argv):
    N = int(argv[argv.index('--N') + 1]) if '--N' in argv else 32
    vals = [float(a) for a in argv if a.replace('.', '', 1).isdigit() and a != str(N)] or [1.2, 1.5, 2.0, 2.5, 3.0]
    _, base = point_from_site()
    pt = load('sr')['point']
    for d in vals:
        t = time.time()
        print(f'dTmin {d} K', flush=True)
        m, st, _, hist = solve_stage(pt, base, STAGES['sr'], N=N, dTmin=d, near=0.5)
        r = m.report(); r['stage'] = 'sr'; r['N'] = N; r['dTmin_spec'] = d; r['history'] = hist; r['phase_mismatch'] = []
        r['point'] = m.solution_point(); r['seconds'] = time.time() - t; r['site'] = check_with_site(r)
        save(f'sr_dT{d:g}', r)
        print(f'  {st}: W = {r["W_MW"]:.4f} MW (site {r["site"]["W_MW"]:.4f}), dTmin site {[round(v, 2) for v in r["site"]["dTmin"].values()]}, {r["seconds"]:.0f} s', flush=True)
        pt = r['point']


if __name__ == '__main__':
    main(sys.argv[1:])
