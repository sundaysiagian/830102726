"""Item 3 of VERIFY.md: benchmarks rerun from a clean process, results written under verify/out/ only.

    cd /home/user/830102726 && python3 -I context/model-1812/verify/bench.py run       # v10 study.continuation(), save redirected
    cd /home/user/830102726 && python3 -I context/model-1812/verify/bench.py compare   # compare out/v10_*.json with results/*.json

`run` executes model/v10 study.continuation() (Verheyleweghen 2015 benchmark, Jensen & Skogestad 2006 strict replay,
site base, restoration, active-set test, continuation to Hammerfest) with every save() redirected to
out/v10_<key>.json, and the original optim/vh2015/run.py with its working directory in out/vh2015_orig/.
"""
import sys, pathlib, time, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *   # noqa: F401,F403
import common

KEYS = ['vh2015', 'continuation', 'site_base', 'js_restore', 'js_active_test']
JS_MW = 10.896          # Jensen & Skogestad 2006, published total compressor power


def run():
    t = time.time()
    v10_path()
    import study
    redirect_save()
    study.continuation()
    print('continuation seconds', round(time.time() - t, 1), flush=True)
    d = OUT / 'vh2015_orig'; d.mkdir(exist_ok=True)
    r = run_clean(f'python3 -E -s {REPO}/optim/vh2015/run.py', cwd=d, timeout=600, log=d / 'log.txt')
    print('optim/vh2015/run.py', r['rc'], r['seconds'], flush=True)
    dump('bench_timing.json', dict(continuation_s=round(time.time() - t, 1), vh2015_orig=r))


def compare():
    res = {}
    for k in KEYS:
        a, b = OUT / f'v10_{k}.json', V10 / 'results' / f'{k}.json'
        if not a.exists():
            res[k] = dict(ok=False, note='not rerun'); continue
        A, B = load(a), load(b)
        diff = compare_tree(A, B)
        res[k] = dict(ndiff=len(diff), first=diff[:15], ok=not diff)
    vh = load(OUT / 'v10_vh2015.json') if (OUT / 'v10_vh2015.json').exists() else None
    key = {}
    if vh:
        key['VH2015_COP_economic'] = dict(rerun=vh['economic']['solution']['COP'], thesis=1.342,
                                          stored=load(V10 / 'results' / 'vh2015.json')['economic']['solution']['COP'])
        key['VH2015_COP_cop'] = dict(rerun=vh['cop']['solution']['COP'], thesis=1.629)
        key['VH2015_max_abs_error'] = max(abs(r[2]) for v in vh.values() for r in v['difference'].values())
    o = OUT / 'vh2015_orig' / 'result.json'
    if o.exists():
        R = load(o)
        key['VH2015_orig_COP'] = {c: R[c]['COP'] for c in R}
        key['VH2015_orig_status'] = {c: R[c]['status'] for c in R}
        stored = load(REPO / 'optim' / 'vh2015' / 'result.json')
        key['VH2015_orig_vs_stored'] = compare_tree(R, stored)[:10]
    for k, lab in (('site_base', 'site BASE'), ('js_restore', 'restoration'), ('continuation', 'strict J&S')):
        f = OUT / f'v10_{k}.json'
        if f.exists():
            X = load(f); X = X[0] if isinstance(X, list) else X
            st = load(V10 / 'results' / f'{k}.json'); st = st[0] if isinstance(st, list) else st
            key[f'JS_{k}_W_MW'] = dict(rerun=X.get('W_MW'), stored=st.get('W_MW'),
                                       vs_JS_pct=100 * (X['W_MW'] / JS_MW - 1) if X.get('W_MW') else None)
    f = OUT / 'v10_js_active_test.json'
    if f.exists():
        X = load(f)
        key['JS_active_forced_W_MW'] = dict(rerun=X[0].get('W_MW'), stored=load(V10 / 'results' / 'js_active_test.json')[0].get('W_MW'))
    out = dict(files=res, key=key)
    dump('bench_compare.json', out)
    print(json.dumps(out, indent=1, default=str)[:6000])


def compare_tree(a, b):
    return common.compare(a, b, rtol=1e-6, atol=1e-8)


if __name__ == '__main__':
    {'run': run, 'compare': compare}[sys.argv[1]]()
