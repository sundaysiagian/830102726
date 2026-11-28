"""Optimal operation of the given plant: exchanger sizes fixed at those of the base case.

The approach-temperature problem (run.py) lets every exchanger run at dTmin along its whole length,
which needs far more area than the plant has: its optimum is a lower bound for a new design. Here the
size of each section is held at the base-case value, UA_e <= UA_e,base, with UA_e the sum over the N
intervals of dQ / LMTD (Chen's approximation), as in the distributed model of Jensen & Skogestad, where
area and U are fixed. A floor of 0.2 K on every node keeps the LMTD defined.

Usage: PYTHONPATH=. python3 -m optim.mfc.operation [--coarse 16] [--fine 32]"""
import sys, time
from .mfc import MFC, solve_stage, point_from_site
from .run import STAGES, check_with_site, save


def ua_base(pt, base, N):
    m = MFC(pt, base, N=N, dTmin=None, free=set(), sup_eq=True)
    m.solve()
    return m.report()['UA']


def main(argv):
    Nc = int(argv[argv.index('--coarse') + 1]) if '--coarse' in argv else 16
    Nf = int(argv[argv.index('--fine') + 1]) if '--fine' in argv else 32
    floor = 0.2
    pt0, base = point_from_site()
    pt = pt0; hist = []; t = time.time()
    for N in (Nc, Nf):
        ua = ua_base(pt0, base, N)
        print(f'N = {N}, UA limits (MW/K): {ua}', flush=True)
        m, st, _, h = solve_stage(pt, base, STAGES['sr'], N=N, dTmin=floor, near=0.5, max_iter=120, ua=ua)
        hist += [dict(x, N=N) for x in h]
        pt = m.solution_point()
        print(f'  {st}: W = {m.val(m.Wtot):.4f} MW, {len(h)} steps', flush=True)
    r = m.report(); r['stage'] = 'op'; r['N'] = Nf; r['dTmin_spec'] = floor; r['UA_limit'] = ua; r['history'] = hist
    r['phase_mismatch'] = []; r['point'] = pt; r['seconds'] = time.time() - t; r['site'] = check_with_site(r); r['status'] = st
    save('op', r)
    print(f'saved op: W = {r["W_MW"]:.4f} MW (site {r["site"]["W_MW"]:.4f}), UA {r["UA"]}', flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
