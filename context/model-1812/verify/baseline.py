"""Items 1, 2 (rerun part) and 4 of VERIFY.md: clean rerun of the mode I base, its active set, free
directions, constraint margins and plant-wide closure from the site replay.

    cd /home/user/830102726 && python3 -I context/model-1812/verify/baseline.py

Writes only context/model-1812/verify/out/baseline_modeI.json (and out/v10_*.json if a v10 helper saves).
About 20 s on one core.
"""
import sys, pathlib, time, json, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *   # noqa: F401,F403
v10_path()
t0 = time.time()
import numpy as np
import loops, study, control, plant, basis            # noqa: E402  (loops imports composition: choose('PR'))
from optim.mfc import srk, site                      # noqa: E402
redirect_save()

out = dict(source='model/v10/results/mode_I_released.json via loops.start()', eos=srk.__dict__.get('EOS', None))
p, m, r = loops.start()
n = m.nlp
stored = load(V10 / 'results' / 'mode_I_released.json')

# ---------------------------------------------------------------- item 1: J*, W, valid, active set, free directions
act = loops.plant_active(m)
out['rerun'] = dict(J=r['J'], W_MW=r['W_MW'], valid=r['valid'], ok=r['ok'], status=r['status'], prLiq=r['prLiq'],
                    dW_kW=r['dW_kW'], minDT=r['minDT'], mismatch=r['mismatch'], motors_MWe=r['motors'],
                    active=act, max_violation=float(m.max_violation()), seconds=round(time.time() - t0, 1))
out['stored'] = dict(J=stored['r']['J'], W_MW=stored['r']['W_MW'], active=stored['active'])
L = control.Local(control.Program(m))
out['free_directions'] = dict(count=int(L.free), independent=L.data['independent'],
                              Juu_eig=np.linalg.eigvalsh(L.Juu).tolist())
soc = load(V10 / 'results' / 'soc.json')
out['item1'] = dict(
    dJ=r['J'] - J_STAR, dW=r['W_MW'] - W_STAR,
    J_pass=abs(r['J'] - J_STAR) < 0.01, W_pass=abs(r['W_MW'] - W_STAR) < 1e-3, valid_pass=bool(r['valid']),
    active_pass=sorted(act) == sorted(ACTIVE_STAR) == sorted(stored['active']),
    free_pass=int(L.free) == 4 and sorted(L.data['independent']) == sorted(FREE_STAR),
    soc_json_independent=soc['independent'])

# ---------------------------------------------------------------- item 4: constraints at mode I
g = np.asarray(study.values(m)(n.sol)).ravel()
X = dict(zip(n.xname, zip(n.sol, n.lbx, n.ubx)))
G = dict(zip(n.gname, zip(g, n.lbg, n.ubg)))
K0 = 273.15
TOL = 1e-6    # absolute, model units (K, bar, MWe)
c = {}
for k in ('pr1', 'pr2', 'lr', 'sr'):
    v = G[f'{k}.superheat'][0]; c[f'{k}.superheat_K'] = dict(value=v, limit='>= 10', margin=v - 10, ok=v >= 10 - TOL)
v = X['Tng4'][0] - K0; c['T_LNG_C'] = dict(value=v, limit='<= -155', margin=-155 - v, ok=v <= -155 + TOL)
rated = plant.RATED; lim = plant.limit()
mot = np.asarray(n.value(m.motor)).ravel()
for i, k in enumerate(('pr', 'lr', 'sr')):
    shaft = mot[i] * plant.MOTOR
    c[f'{k}.motor_MWe'] = dict(value=float(mot[i]), limit=f'<= {lim[i]:.4f} (= {rated[i]:g} MW shaft / {plant.MOTOR})',
                              shaft_MW=float(shaft), margin=float(lim[i] - mot[i]), ok=bool(mot[i] <= lim[i] + TOL))
v = X['sr.Ph'][0]; c['sr.Ph_bar'] = dict(value=v, limit='<= 60', margin=60 - v, ok=v <= 60 + TOL)
v, lo, hi = G['pr.cond']
c['pr.cond_bar'] = dict(value=v, limit=f'>= {lo:.6f} (bubble pressure of PR at Tsw + 0.5 bar)', margin=v - lo,
                        ok=v >= lo - TOL, site_prLiq=r['prLiq'])
# independent check of the condenser outlet phase with the site flash (PR at Tsw, Ph - 0.5 bar)
fl = site.flash([(r['z']['pr'], p['Tsw'] + K0, (r['P']['pr']['Ph'] - 0.5) * 1e5)])[0]
c['pr.cond_site_flash'] = dict(phase=fl['phase'], T_C=p['Tsw'], P_bar=r['P']['pr']['Ph'] - 0.5, ok=fl['phase'] == 'L')
dts = {k: v[0] for k, v in G.items() if re.search(r'\.dT(\d+|N)$', k)}
c['min_approach_K'] = dict(value=min(dts.values()), at=min(dts, key=dts.get), limit='>= 2', ok=min(dts.values()) >= 2 - TOL)
ua = {k: v[0] for k, v in G.items() if k.endswith('.UA')}
c['UA_slack'] = dict(value=ua, limit='<= 0 (UA <= 1.08 x design)', ok=all(v <= TOL for v in ua.values()))
guards = {k: float(m.val(gp)) for k, (ph, gp) in m.guards.items()}
c['phase_guards'] = dict(value=guards, limit='>= 0', ok=all(v >= -TOL for v in guards.values()))
viol = []
for nm, (v, l, h) in list(X.items()) + list(G.items()):
    e = max(l - v, v - h, 0.)
    if e > 1e-7: viol.append([nm, v, l, h, e])
c['bounds_violated_gt_1e-7'] = dict(value=viol, ok=not viol)
c['max_violation'] = dict(value=float(m.max_violation()), limit='<= 1e-6', ok=m.max_violation() <= 1e-6)
out['item4'] = c
out['item4_pass'] = all(v['ok'] for v in c.values())

# ---------------------------------------------------------------- item 2 (rerun part): site replay closure
ev = plant.evaluate(m)
s = ev['streams']
F = ev['Fsite']
fs = {'feed': p['ng']['F'], **F}
JZng = p['ng']['z']
h = [site.flash([(JZng, s[t]['T'], s[t]['P'])])[0]['H'] for t in ('feed', 'ng4')]
sw = sum(ev['swDuty_W'].values()) * 1e-6
res = (h[0] - h[1]) * fs['feed'] * 1e-6 + ev['Wsite'] - sw
out['closure_rerun'] = dict(
    method='plant-wide energy, site replay of the rerun optimum (as model/v10/audit.py): '
           'F_feed (h_feed - h_LNG) + W_site - sum Q_seawater',
    Q_from_NG_MW=(h[0] - h[1]) * fs['feed'] * 1e-6, W_site_MW=ev['Wsite'], W_model_MW=ev['W_MW'],
    Q_sw_MW=sw, Q_sw_by_cooler_MW={k: v * 1e-6 for k, v in ev['swDuty_W'].items()},
    residual_MW=res, residual_rel=res / sw, W_model_minus_site_kW=(ev['W_MW'] - ev['Wsite']) * 1e3,
    model_flows=r['F'], site_flows=F,
    flow_diff_rel={k: (r['F'][k] - F[k]) / F[k] for k in r['F'] if k in F},
    tol='|residual| <= 1e-3 MW (1e-5 of the seawater duty); |W_model - W_site| <= 1 kW; model vs site flows 1e-5 relative',
    stored_verification=load(V10 / 'results' / 'verification.json')['mode_I'])
cr = out['closure_rerun']
cr['pass'] = (abs(res) <= 1e-3 and abs(cr['W_model_minus_site_kW']) <= 1.0
              and all(abs(v) <= 1e-5 for v in cr['flow_diff_rel'].values()))
# stream states of the rerun, for the per-unit closure of closure.py
out['streams_rerun'] = {k: dict(T=v.get('T'), P=v.get('P'), phase=v.get('phase')) for k, v in s.items()}
out['seconds'] = round(time.time() - t0, 1)
f = dump('baseline_modeI.json', out)
print(json.dumps(dict(item1=out['item1'], rerun={k: out['rerun'][k] for k in ('J', 'W_MW', 'valid', 'active', 'max_violation')},
                      free=out['free_directions'], item4_pass=out['item4_pass'],
                      item4={k: (v.get('value') if not isinstance(v.get('value'), (dict, list)) else '…', v['ok']) for k, v in c.items()},
                      closure={k: cr[k] for k in ('residual_MW', 'W_model_minus_site_kW', 'flow_diff_rel', 'pass')}),
                 indent=1, default=str))
print('written', f, out['seconds'], 's')
