"""Multi-start check (local vs global optimum): start IPOPT from steady states at random inputs."""
import numpy as np, json
from model import NAMES, IDX, U0, X0
from run import steady, optimise
rng = np.random.default_rng(0)
xs0 = steady(U0, X0)
rows = []
for k in range(30):
    u = [rng.uniform(0.9, 1.1), rng.uniform(0.1, 1.0), rng.uniform(116, 348)]
    try:
        xs = steady(u, xs0)
        if not np.all(np.isfinite(xs)): raise ValueError
    except Exception:
        rows.append({'start': u, 'ok': False}); continue
    for case in ['economic', 'cop']:
        ys, J, st, act = optimise(u + list(xs), case)
        d = dict(zip(NAMES, ys))
        rows.append({'start': u, 'case': case, 'ok': st == 'Solve_Succeeded', 'J': J, 'N': d['N'], 'XV1': d['XV1'], 'FCP3': d['FCP3'], 'active': act})
json.dump(rows, open('multistart.json', 'w'), indent=1)
for case in ['economic', 'cop']:
    r = [x for x in rows if x.get('case') == case and x['ok']]
    Js = np.array([x['J'] for x in r]); 
    print(case, 'converged', len(r), 'J min/max', Js.min().round(4), Js.max().round(4), 'distinct optima (rounded):', sorted({(round(x['N'], 3), round(x['XV1'], 3), round(x['FCP3'], 1)) for x in r}))
print('starts where the steady state could not be found:', sum(1 for x in rows if x.get('ok') is False and 'case' not in x))
