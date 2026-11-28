"""Collect the optimisation results into data/eo.json for the website.

Usage: PYTHONPATH=. python3 -m optim.mfc.summary"""
import json, os, glob
from .run import OUT, site_params
from .mfc import K0

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
NAMES = {'base': 'Base case', 'pr': '+ precooling free', 'lr': '+ liquefaction free', 'sr': '+ subcooling free (full problem)'}


def active_set(r, dTmin):
    a = []
    for k, v in r['superheat'].items():
        if v - 10 < 1e-3: a.append(f'superheat {k.upper()} = 10 K')
    for k, v in r['dTmin'].items():
        if dTmin is not None and v - dTmin < 1e-3: a.append(f'{k} min ΔT = {dTmin} K')
    for c, P in r['point']['P'].items():
        for n, v in P.items():
            if v <= 2 + 1e-4: a.append(f'{c.upper()} {n} = 2 bar')
            if v >= 60 - 1e-4: a.append(f'{c.upper()} {n} = 60 bar')
    if r['point']['Tng'][4] >= -155 + K0 - 1e-4: a.append('LNG = −155 °C')
    for k, lim in (r.get('UA_limit') or {}).items():
        if r['UA'][k] >= lim * (1 - 1e-5): a.append(f'{k} UA = plant value')
    return a


def ua_at(r):
    """UA of each section at a saved point (same grid), for results saved without it."""
    from .mfc import MFC, point_from_site
    _, base = point_from_site()
    m = MFC(r['point'], base, N=r['N'], dTmin=0.05, free=set(), sup_eq=True)
    m.solve()
    return m.report()['UA']


NAMES['op'] = 'Optimal operation, exchanger sizes of the plant'


def main():
    st = []
    for s in ('base', 'pr', 'lr', 'sr', 'op'):
        p = os.path.join(OUT, s + '.json')
        if not os.path.exists(p): continue
        r = json.load(open(p))
        r.setdefault('superheat', r.get('superheat'))
        if 'UA' not in r:
            r['UA'] = ua_at(r); json.dump(r, open(p, 'w'), indent=1)
        st.append({'UA': r['UA'], 'UA_limit': r.get('UA_limit'), 'key': s, 'name': NAMES[s], 'W': r['W_MW'], 'W_site': r['site']['W_MW'], 'Wc': r['W'], 'Wc_site': r['site']['W'],
                   'dTmin': r['dTmin'], 'dTmin_site': r['site']['dTmin'], 'superheat': r['superheat'], 'point': r['point'],
                   'steps': [h['W'] for h in r.get('history', [])], 'seconds': r['seconds'], 'N': r['N'], 'dTspec': r['dTmin_spec'],
                   'active': active_set(r, r['dTmin_spec']), 'params': site_params(r)})
    ms = []
    for p in sorted(glob.glob(os.path.join(OUT, 'multistart_N*.json'))):
        for x in json.load(open(p)):
            ms.append({'W0': x['W0'], 'W': x['W'], 'W_site': x['W_site'], 'status': x['status'], 'N': int(p.split('_N')[1].split('_')[0].split('.')[0]),
                       'Tng': [t - K0 for t in x['point']['Tng']], 'P': x['point']['P'], 'z': x['point']['z']})
    sweep = []
    for p in sorted(glob.glob(os.path.join(OUT, 'sr_dT*.json'))):
        r = json.load(open(p))
        sweep.append({'dTmin': r['dTmin_spec'], 'W': r['W_MW'], 'W_site': r['site']['W_MW'], 'active': active_set(r, r['dTmin_spec'])})
    sweep.sort(key=lambda x: x['dTmin'])
    maps = {}
    for p in sorted(glob.glob(os.path.join(OUT, 'loss_*_p*.json'))):
        r = json.load(open(p)); key = f"{r['x']}|{r['y']}|{r['N']}|{r['xs'][0]:.3f}|{len(r['xs'])}"
        m = maps.setdefault(key, {'x': r['x'], 'y': r['y'], 'xs': r['xs'], 'ys': r['ys'], 'N': r['N'], 'Wstar': r['Wstar'], 'centre': r['centre'], 'cells': {}})
        for c in r['cells']: m['cells'][f"{c['i']},{c['j']}"] = {'W': c['W'], 'loss': c['loss']}
        cc = len(r['xs']) // 2
        m['cells'].setdefault(f'{cc},{cc}', {'W': r['Wstar'], 'loss': 0.0})
    full = [m for m in maps.values() if len(m['cells']) == len(m['xs']) * len(m['ys'])]   # finished grids only
    best = {}
    for m in full:   # finest finished grid per pair of variables
        k = (m['x'], m['y'])
        if k not in best or len(m['xs']) > len(best[k]['xs']): best[k] = m
    full = list(best.values())
    out = {'stages': st, 'multistart': ms, 'sweep': sweep, 'lossmaps': full}
    os.makedirs(os.path.join(ROOT, 'data'), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, 'data', 'eo.json'), 'w'), indent=1)
    print('wrote data/eo.json:', [(s['key'], round(s['W'], 4)) for s in st], len(ms), 'multistart', len(sweep), 'sweep')


if __name__ == '__main__':
    main()
