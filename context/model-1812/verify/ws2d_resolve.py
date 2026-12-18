"""WS7 round 5: re-solve WS2d price points of F.lr (held at x* + k*delta, every other DOF re-optimised from the
mode I optimum with loops.Fast, independent of ws2d/v10runs.py). Writes only verify/out/WS2d_r5/resolve.json."""
import os, sys, json, time
for k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[k] = '1'
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'model', 'v10'))
import loops
var = sys.argv[1] if len(sys.argv) > 1 else 'F.lr'
ref = json.load(open(os.path.join(ROOT, 'equipment/tools/ws2d/runs/prices.json')))[var]
t0 = time.time()
F = loops.Fast('pr'); J0 = F.r0['J']
x0 = float(F.P.x0[F.P.n.xname.index(var)])
out = dict(var=var, J0=J0, x0=x0, x0_stored=ref['x0'], points=[])
for k in (1, -1):
    v = x0 + k * ref['delta']
    z, r = F.solve({var: v}, fallback=False)
    st = [p for p in ref['points'] if p['k'] == k][0]
    out['points'].append(dict(k=k, hold=v, status=r['status'], valid=r.get('valid'), J=r.get('J'), J_stored=st['J'],
                              dJ=(r.get('J') or float('nan')) - st['J'], active=r.get('active'), active_stored=st.get('active')))
p, m = out['points']
out['curv_2nd_diff'] = (p['J'] + m['J'] - 2 * J0) / ref['delta'] ** 2 / 2
out['seconds'] = round(time.time() - t0, 1)
os.makedirs(os.path.join(ROOT, 'context/model-1812/verify/out/WS2d_r5'), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, 'context/model-1812/verify/out/WS2d_r5/resolve.json'), 'w'), indent=1, default=float)
print(json.dumps({k: v for k, v in out.items()}, indent=1, default=float))
