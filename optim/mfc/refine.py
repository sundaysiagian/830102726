"""Continue the full problem from the last saved point: converge with a coarse exchanger grid
(fewer node crossings of dew and bubble points per step), then refine with the fine grid.

Usage: PYTHONPATH=. python3 -m optim.mfc.refine [--from sr] [--coarse 16] [--fine 32] [--dTmin 0.9] [--save sr]"""
import sys, time
from .mfc import solve_stage, point_from_site
from .run import STAGES, check_with_site, save, load


def arg(argv, k, d): return type(d)(argv[argv.index(k) + 1]) if k in argv else d


def main(argv):
    src, dst = arg(argv, '--from', 'sr'), arg(argv, '--save', 'sr')
    Nc, Nf, dT = arg(argv, '--coarse', 16), arg(argv, '--fine', 32), arg(argv, '--dTmin', 0.9)
    _, base = point_from_site()
    prev = load(src); pt = prev['point']; hist = prev.get('history', [])
    t = time.time()
    for N in (Nc, Nf):
        print(f'N = {N}', flush=True)
        m, st, _, h = solve_stage(pt, base, STAGES['sr'], N=N, dTmin=dT, near=0.5, max_iter=120,
                                  box0={'T': 6.0, 'P': 1.5, 'z': 0.03})
        hist = hist + [dict(x, N=N) for x in h]
        pt = m.solution_point()
        print(f'  {st}: W = {m.val(m.Wtot):.4f} MW, {len(h)} steps', flush=True)
    r = m.report(); r['stage'] = 'sr'; r['N'] = Nf; r['dTmin_spec'] = dT; r['history'] = hist; r['phase_mismatch'] = []
    r['point'] = pt; r['seconds'] = prev.get('seconds', 0) + time.time() - t; r['site'] = check_with_site(r); r['status'] = st
    save(dst, r)
    print(f'saved {dst}: W = {r["W_MW"]:.4f} MW (site {r["site"]["W_MW"]:.4f}), dTmin site {[round(v, 2) for v in r["site"]["dTmin"].values()]}', flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
