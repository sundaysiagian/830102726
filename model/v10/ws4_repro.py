"""WS4 step 1: reproduce soc_robust.py (region structure, exact local H, both errors) from a clean process.

    cd model/v10 && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I ws4_repro.py benchmark|instrument

soc_robust.main() is run unchanged with SOC_TIGHTEN=1 (evaluate only, as stored); its save() is redirected
to results/ws4/repro_soc_robust_<level>.json, and the summary is compared with results/soc_robust_<level>.json.
"""
import os, sys, json, pathlib
LEVEL = sys.argv[1] if len(sys.argv) > 1 else 'benchmark'
os.environ['SOC_LEVEL'] = LEVEL
os.environ['SOC_TIGHTEN'] = '1'
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ws4_common as W
import soc_robust as R

stored = json.loads((W.HERE / 'results' / f'soc_robust_{LEVEL}.json').read_text())
got = {}


def save(key, obj):
    got.update(obj)
    W.save('repro_' + key, obj)


R.save = save
R.main()
cmp = {}
for tag in ['noise', 'back-off', 'both']:
    a, b = stored['summary'][tag], got['summary'][tag]
    cmp[tag] = dict(stored=a, rerun=b, same_count=a['compared'] == b['compared'],
                    dmean=None if a['mean'] is None else b['mean'] - a['mean'])
print('COMPARE', json.dumps(cmp, default=W._scalar), flush=True)
W.save(f'repro_compare_{LEVEL}', dict(command=f'cd model/v10 && python3 -I ws4_repro.py {LEVEL}', compare=cmp))
