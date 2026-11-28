"""Stages of the MFC optimisation, one cycle at a time (continuation from the validated base case).

  base  : EO model at the site-model base case, everything fixed, superheat = 10 K (reproduction check)
  pr    : precooling cycle free (NG temperatures after PCHX1, PCHX2; PR pressures and composition)
  lr    : + liquefaction cycle (NG after LCHX; LR pressures and composition)
  sr    : + subcooling cycle (LNG temperature <= -155 C; SR pressures and composition) = full problem

Every optimum is re-evaluated by the site model (src/model.js) at the same decision variables:
its compressor power and minimum approach temperatures are the independent check.

Usage: PYTHONPATH=. python3 -m optim.mfc.run [stage ...] [--N 24] [--dTmin 0.9]"""
import json, os, sys, time
from .mfc import solve_stage, point_from_site, MFC, K0, COLD
from . import site

HERE = os.path.dirname(__file__)
OUT = os.path.join(HERE, 'results')
STAGES = {'pr': {'Tng1', 'Tng2', 'P_pr', 'z_pr'}}
STAGES['lr'] = STAGES['pr'] | {'Tng3', 'P_lr', 'z_lr'}
STAGES['sr'] = STAGES['lr'] | {'Tng4', 'P_sr', 'z_sr'}


def site_params(r):
    return {'Tng': [t - K0 for t in r['Tng'][1:]],
            'pr': {'z': r['z']['pr'], **r['P']['pr']}, 'lr': {'z': r['z']['lr'], **r['P']['lr']},
            'sr': {'z': r['z']['sr'], **r['P']['sr']}, 'dTsup': r['superheat'], 'condensePR': False}


def check_with_site(r):
    s = site.run(site_params(r))
    return {'W_MW': s['Wcomp'] / 1e6, 'dTmin': {h['id']: h['dTmin'] for h in s['hx']}, 'F': s['F'], 'ok': s['ok'], 'warn': s['warn'],
            'W': {k: c['W'] / 1e6 for k, c in s['comp'].items()}}


def save(name, r):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name + '.json'), 'w') as f: json.dump(r, f, indent=1)


def load(name):
    with open(os.path.join(OUT, name + '.json')) as f: return json.load(f)


def main(argv):
    N = int(argv[argv.index('--N') + 1]) if '--N' in argv else 24
    dTmin = float(argv[argv.index('--dTmin') + 1]) if '--dTmin' in argv else 0.9
    tag = argv[argv.index('--tag') + 1] if '--tag' in argv else ''
    stages = [a for a in argv if a in ('base', 'pr', 'lr', 'sr')] or ['base', 'pr', 'lr', 'sr']
    pt0, base = point_from_site()
    prev = {'base': None, 'pr': 'base', 'lr': 'pr', 'sr': 'lr'}
    for sname in stages:
        t = time.time()
        print(f'stage {sname} (N={N}, dTmin={dTmin} K)', flush=True)
        if sname == 'base':
            m = MFC(pt0, base, N=N, dTmin=None, free=set(), sup_eq=True)
            st = m.solve(); bad = m.phase_check()
        else:
            src = prev[sname] + (tag if prev[sname] != 'base' else '')
            if '--cont' in argv: src = sname + tag      # continue from this stage's own last point
            pt = load(src)['point'] if os.path.exists(os.path.join(OUT, src + '.json')) else pt0
            m, st, bad, hist = solve_stage(pt, base, STAGES[sname], N=N, dTmin=dTmin, near=0.5 if '--near' in argv else 0.0, max_iter=80)
            if '--cont' in argv: hist = load(src).get('history', []) + hist
        r = m.report(); r['stage'] = sname; r['N'] = N; r['dTmin_spec'] = dTmin if sname != 'base' else None
        r['phase_mismatch'] = bad; r['history'] = hist if sname != 'base' else []; r['point'] = m.solution_point(); r['seconds'] = time.time() - t
        r['site'] = check_with_site(r)
        save(sname + (tag if sname != 'base' else ''), r)
        print(f"  {st}: W = {r['W_MW']:.4f} MW (site model at the same point {r['site']['W_MW']:.4f}), "
              f"dTmin EO {[round(v, 2) for v in r['dTmin'].values()]} site {[round(v, 2) for v in r['site']['dTmin'].values()]}, "
              f"{r['seconds']:.0f} s", flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
