"""Every model number quoted in B200/B300, read from model/v10/results (no number is typed by hand here
except where a comment names the file it was read from). Formatting: Indonesian decimal comma."""
import json
import pathlib
import sys

import numpy as np

V10 = pathlib.Path(__file__).resolve().parents[3] / 'model' / 'v10'
R = V10 / 'results'
sys.path.insert(0, str(V10))
import tuning  # noqa: E402


def load(name):
    return json.loads((R / f'{name}.json').read_text())


def f(v, n=1):
    """Indonesian number: thousands '.', decimal ','."""
    s = f'{v:,.{n}f}'
    return s.replace(',', '_').replace('.', ',').replace('_', '.')


N = {}
m1 = load('mode_I')
J0 = m1['cost']['I']
N['cost'] = m1['cost']
W0 = m1['W_MW']
N['J0'], N['W0'] = J0, W0
N['J0s'], N['W0s'] = f(J0, 2), f(W0, 2)
N['pct'] = lambda v, n=2: f(100 * v / J0, n)
MOTOR = 0.97                                    # model/v10/plant.py MOTOR [asumsi]
N['motor_e'] = m1['motors']                     # electrical, MWe
N['motor_s'] = [x * MOTOR for x in m1['motors']]  # shaft, MW
N['Tng'] = [t - 273.15 for t in m1['Tng']]

# robust self-optimising control at the error levels (soc_robust_<level>.json)
for lev in ('benchmark', 'instrument', 'design', 'tlng0.6', 'tlng0.8', 'tlng1.28'):
    s = load(f'soc_robust_{lev}')['summary']
    N[lev] = {k: dict(n=v['compared'], fail=v['failed'], mean=v['mean'], max=v['maximum']) for k, v in s.items()}
rd = load('soc_robust_design')
N['cases_total'] = len(rd['cases'])
N['cases_valid'] = sum('policies' in c for c in rd['cases'])
N['regions'] = [dict(rep=g['representative'], n=len(g['cases']), free=g['free'], active=g['active'] if isinstance(g['active'], list) else eval(g['active']),
                     J=g['J_reference']) for g in rd['regions']]
sp = rd['regions'][0]['shadow_prices']
sp = eval(sp) if isinstance(sp, str) else sp
N['shadow'] = {s['name']: dict(price=s['price'], err=s['error'], cost=s['predicted']) for s in sp}
N['lin_sum'] = sum(v['cost'] for v in N['shadow'].values() if v['cost'])
rb = load('soc_robust_benchmark')
N['margins_E1'] = [{k: v['required_margin'] for k, v in g['margins_needed'].items()} for g in rb['regions']]
N['backoff_E1_infeasible'] = [c['case'] for c in rb['cases'] if 'policies' in c and c['policies']['back-off']['status'] != 'compared']

# local SOC losses: combination H against the best set of single measurements (soc.json; [0] = 1/2 ||M||_F^2)
s = load('soc')
N['soc_H_E1'], N['soc_single_E1'] = s['benchmark']['metrics'][0], s['benchmark']['individual_metrics'][0]
N['soc_H_E2'], N['soc_single_E2'] = s['spec_screen']['metrics'][0], s['spec_screen']['individual_metrics'][0]
N['soc_single_E1_cvs'] = s['benchmark']['shortlist'][0]['CVs']
N['soc_fixed_ok'] = sum(1 for c in s['cases'] if c.get('policies') and c['policies'].get('H', {}).get('status') == 'compared')

# RGA of the five product-set loops (rga.json G): superheat 1-4 <- valves, T_LNG <- SR1 compressor
g = load('rga')
G, u, y = np.array(g['G']), g['u'], g['y']
S = G[np.ix_([y.index(k) for k in ('sh1', 'sh2', 'sh3', 'sh4', 'tc1')], [u.index(k) for k in ('pr1', 'pr2', 'lr', 'sr', 'SR1')])]
N['rga5'] = list(np.diag(S * np.linalg.inv(S).T))

# first-order-plus-delay loop models (dynamics.json) and the SIMC / Ziegler-Nichols comparison on T_LNG
D = load('dynamics')['loops']
N['dyn'] = {k: dict(k=D[k]['k'], tau=D[k]['tau'], theta=D[k]['theta']) for k in ('sh1', 'sh2', 'sh3', 'sh4', 'tc1', 'pc1', 'pc2', 'pc3')}
N['ff_tau_days'] = D['FF-1']['tau'] / 86400
c = tuning.compare(D['tc1']['k'], D['tc1']['tau'], D['tc1']['theta'])
N['tune'] = {m: dict(Kc=v['Kc'], tauI=v['tauI'], Ms=v['Ms'], GM=v['GM'], PM=v['PM'], IAE_d=v['IAE_d'], over=v['overshoot_pct'],
                     umax=float(np.max(np.abs(v['u'])))) for m, v in c.items()}

# composition (composition_*.json)
mk = load('composition_makeup')
J00 = mk['nominal']['J']
N['makeup'] = {d['tag']: d['points'][0]['J'] - J00 for d in mk['directions']}          # per 0.1 % of inventory (theta = 0.001)
N['comp_all'] = load('composition_opt_all')['hist'][-1]['J'] - J00
N['comp_loop'] = {L: load(f'composition_opt_{L}')['hist'][-1]['J'] - J00 for L in ('pr', 'lr', 'sr')}
# disturbance study of the composition layer: from equipment/06 komposisi-refrigeran (Tabel t:dist), regenerated 16 Dec
N['comp_hold0'] = (2.0, 25.2)          # loss of holding x*(0) against x*(d), USD/h
N['comp_hold_base'] = (122.2, 190.0)   # loss of holding the base composition against x*(d), USD/h
N['comp_makeup_pos'] = (22, 5)         # make-up raises J in all converged points; points not converged

# feed capacity (borders.json): first feed at which an active constraint appears, per seawater temperature
N['borders'] = {}
for e in load('borders'):
    first = {}
    for p0, p1 in e['borders']:
        for a in set(p1['active']) - set(p0['active']):
            first.setdefault(a, p1['feed'])
    N['borders'][e['sw']] = first

# model audit (verification.json, STATUS.md)
v = load('verification')
N['audit'] = dict(thermal=v['mode_I']['thermal_residual_MW'] / v['mode_I']['sw_MW'], Wdiff_kW=1e3 * v['mode_I']['W_diff_MW'],
                  phase=v['mode_I']['phase_pass'], VH=v['VH_max_error'], starts=v['starts_spread_USD_h'])

if __name__ == '__main__':
    for k, v in N.items():
        if not callable(v):
            print(k, v if not isinstance(v, float) else round(v, 4))
