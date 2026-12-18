"""WS7 round 4: re-solve one WS3 case (default tsw9) in a fresh process, write only to verify/out/WS3/.
J*, sum J_k, separate optima at the case's own optimum and with the interfaces held at the mode I nominal."""
import os, sys, json, time
os.environ.setdefault('OMP_NUM_THREADS', '1')
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'model', 'v10'))
os.chdir(os.path.join(ROOT, 'model', 'v10'))
import ws3_run as R
from ws3_core import Decomp
name = sys.argv[1] if len(sys.argv) > 1 else 'tsw9'
ref = json.load(open('results/ws3/cases.json'))
t0 = time.time()
m, r, p = R.case_model(name)
D = Decomp(m); z = D.P.n.sol.copy(); chk = D.plant_check(z); yb = R.ybar_of(D, z)
a, _ = R.separate(D, z, yb)
out = dict(case=name, J_central=r['J'], sum_Jk=sum(chk['Jk'].values()), Jk=chk['Jk'], sep_own_ok=a['ok'], J_sep_own=a['J_sep'])
if name != 'modeI':
    yn = R.nominal(ref['modeI']['ybar_opt'], name)
    b, _ = R.separate(D, z, yn)
    out.update(sep_nominal_ok=b['ok'], J_sep_nominal=b['J_sep'], gap_nominal=(b['J_sep'] - r['J']) if b['ok'] else None)
s = ref[name]
out['stored'] = dict(J_central=s['J_central'], sum_Jk=s['sum_Jk'], J_sep_own=s['held_at_optimum'].get('J_sep'),
                     gap_nominal=(s.get('held_at_nominal') or {}).get('gap'))
out['seconds'] = round(time.time() - t0, 1)
os.makedirs(os.path.join(ROOT, 'context/model-1812/verify/out/WS3'), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, f'context/model-1812/verify/out/WS3/resolve_{name}.json'), 'w'), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
