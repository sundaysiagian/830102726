"""Multi-start for the full MFC problem (13 DOF + pressures): local or global optimum?

Starting points: random perturbations of the base case (NG temperatures +-8 K, pressures +-12 %,
compositions +-0.05 then renormalised), kept only if the site model finds a working plant there with
every approach temperature >= dTmin. From each start the full problem is solved with the trust-region
continuation of mfc.solve_stage. N (exchanger intervals) is smaller than in run.py to keep the cost down;
the best point is re-solved with the finer grid.

Usage: PYTHONPATH=. python3 -m optim.mfc.multistart [--n 6] [--N 16] [--seed 1]"""
import json, os, sys, time
import numpy as np
from .mfc import solve_stage, point_from_site, K0
from .run import STAGES, check_with_site, OUT
from . import site


def perturbed_params(rng, base):
    p = base['p']
    Tng = [t + rng.uniform(-8, 8) for t in p['Tng'][:3]] + [-155]
    q = {}
    for c, names in (('pr', ('Ph', 'Pm', 'Pl')), ('lr', ('Ph', 'Pl')), ('sr', ('Ph', 'Pm', 'Pl'))):
        z = np.array(p[c]['z']); nz = z > 0
        z = np.where(nz, np.maximum(1e-3, z + rng.uniform(-0.05, 0.05, 4)), 0); z = z / z.sum()
        d = {'z': z.tolist()}
        for n in names:
            v = p[c][n]
            d[n] = v if n == 'Pl' else min(58.0, v * (1 + rng.uniform(-0.12, 0.12)))
        q[c] = d
    return {'Tng': Tng, **q, 'condensePR': False}


def main(argv):
    n = int(argv[argv.index('--n') + 1]) if '--n' in argv else 6
    N = int(argv[argv.index('--N') + 1]) if '--N' in argv else 16
    seed = int(argv[argv.index('--seed') + 1]) if '--seed' in argv else 1
    dTmin = 0.9
    rng = np.random.default_rng(seed)
    _, base = point_from_site()
    out = []
    path = os.path.join(OUT, f'multistart_N{N}_s{seed}.json')
    tries = 0
    skip = int(argv[argv.index('--skip') + 1]) if '--skip' in argv else 0   # starts already done with this seed
    while len(out) < n and tries < 400:
        tries += 1
        prm = perturbed_params(rng, base)
        s = site.run(prm)
        if not s['ok'] or min(h['dTmin'] for h in s['hx']) < dTmin or any(not (f > 0) for f in s['F'].values()):
            continue
        if skip: skip -= 1; out.append(None); continue
        pt, _ = point_from_site(prm)
        t = time.time()
        print(f'start {len(out)}: site W {s["Wcomp"] / 1e6:.4f} MW (after {tries} draws)', flush=True)
        m, st, _, hist = solve_stage(pt, base, STAGES['sr'], N=N, dTmin=dTmin, box0={'T': 6.0, 'P': 1.5, 'z': 0.03}, max_iter=80, near=0.5, log=lambda s: None)
        r = m.report(); r['point'] = m.solution_point(); r['site'] = check_with_site(r)
        rec = {'start': prm, 'W0': s['Wcomp'] / 1e6, 'W': r['W_MW'], 'W_site': r['site']['W_MW'], 'status': st,
               'point': r['point'], 'superheat': r['superheat'], 'dTmin': r['dTmin'], 'steps': len(hist), 'seconds': time.time() - t}
        out.append(rec)
        print(f'  -> {st}: W = {r["W_MW"]:.4f} MW (site {r["site"]["W_MW"]:.4f}), {len(hist)} steps, {time.time() - t:.0f} s', flush=True)
        os.makedirs(OUT, exist_ok=True)
        json.dump([x for x in out if x], open(path, 'w'), indent=1)


if __name__ == '__main__':
    main(sys.argv[1:])
