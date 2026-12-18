"""Shared helpers for the model-1812 checks (context/model-1812/verify/).

Every check script imports this module. It never writes outside context/model-1812/verify/out/.
"""
import os, sys, json, math, pathlib, re, subprocess, time

for _k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_k] = '1'

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[2]
V10 = REPO / 'model' / 'v10'
OUT = HERE / 'out'
OUT.mkdir(exist_ok=True)

J_STAR = 18219.952113473624      # USD/h, model/v10/results/mode_I_released.json r.J
W_STAR = 139.5185989954868       # MW, same file r.W_MW
ACTIVE_STAR = ['Tng4+', 'sr.Ph+', 'pr1.superheat-', 'pr2.superheat-', 'lr.superheat-', 'sr.superheat-',
               'NGPC-MP.UA+', 'NGPC-LP.UA+', 'LCHX.UA+', 'SCHX.UA+', 'lr.motor+', 'pr.cond-']
FREE_STAR = ['SR1.T2', 'F.pr2', 'F.sr', 'LR.T2']


def v10_path():
    """Put model/v10 first on sys.path (the v10 modules import each other by bare name)."""
    p = str(V10)
    if p not in sys.path:
        sys.path.insert(0, p)


def redirect_save(outdir=OUT, prefix='v10_'):
    """Rebind every `save` that v10 modules imported from basis.py so it writes to outdir/<prefix><key>.json.
    Call after importing the v10 modules a check uses. Returns the list of modules patched."""
    import basis
    orig = basis.save
    outdir = pathlib.Path(outdir)

    def save(key, obj):
        def scalar(x):
            import numpy as np
            if isinstance(x, (np.ndarray, np.generic)): return x.tolist()
            raise TypeError(type(x))
        f = outdir / f'{prefix}{key}.json'
        f.write_text(json.dumps(obj, indent=2, default=scalar, allow_nan=False) + '\n', encoding='utf8')
        print(f'[verify] save({key!r}) redirected to {f.relative_to(REPO)}', flush=True)

    patched = []
    for name, mod in list(sys.modules.items()):
        if mod is not None and getattr(mod, 'save', None) is orig:
            setattr(mod, 'save', save); patched.append(name)
    return patched


def dump(name, obj):
    f = OUT / name
    f.write_text(json.dumps(obj, indent=1, default=_default, allow_nan=True) + '\n', encoding='utf8')
    return f


def _default(x):
    try:
        import numpy as np
        if isinstance(x, (np.ndarray, np.generic)): return x.tolist()
    except ImportError:
        pass
    return str(x)


def load(path):
    return json.loads(pathlib.Path(path).read_text())


def verdict(ok):
    return 'PASS' if ok else 'FAIL'


# ---------------------------------------------------------------------------------------------- comparison
IGNORE = re.compile(r'^(seconds|elapsed\w*|time_s|wall\w*|timestamp|tail|log|cpu_s)$', re.I)


def compare(a, b, rtol=1e-6, atol=1e-9, path='', out=None, max_items=200, ignore=IGNORE):
    """Recursive comparison of two JSON trees. Returns a list of [path, a, b] differences
    (numbers: |a-b| > atol + rtol*|b|; strings/bools: unequal; keys missing on either side).
    Keys matching `ignore` (run times, logs) are skipped."""
    out = [] if out is None else out
    if len(out) >= max_items: return out
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b), key=str):
            if ignore is not None and ignore.match(str(k)): continue
            if k not in a or k not in b:
                out.append([f'{path}/{k}', 'missing' if k not in a else '…', 'missing' if k not in b else '…'])
            else:
                compare(a[k], b[k], rtol, atol, f'{path}/{k}', out, max_items, ignore)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            out.append([f'{path}[len]', len(a), len(b)])
        for i, (x, y) in enumerate(zip(a, b)):
            compare(x, y, rtol, atol, f'{path}[{i}]', out, max_items, ignore)
    elif isinstance(a, bool) or isinstance(b, bool) or a is None or b is None:
        if a != b: out.append([path, a, b])
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if not (math.isfinite(a) and math.isfinite(b)):
            if not (a == b or (math.isnan(a) and math.isnan(b))): out.append([path, a, b])
        elif abs(a - b) > atol + rtol * abs(b):
            out.append([path, a, b])
    elif a != b:
        out.append([path, a, b])
    return out


def run_clean(cmd, cwd=REPO, timeout=600, log=None):
    """Run a shell command in a fresh process (no inherited Python state), single-threaded BLAS.
    Returns dict(rc, seconds, tail)."""
    env = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1',
               PYTHONDONTWRITEBYTECODE='1')
    t = time.time()
    try:
        p = subprocess.run(cmd, shell=True, cwd=cwd, env=env, capture_output=True, text=True, timeout=timeout)
        rc, text = p.returncode, p.stdout + p.stderr
    except subprocess.TimeoutExpired as e:
        rc, text = 'timeout', (e.stdout or b'').decode(errors='replace') if isinstance(e.stdout, bytes) else str(e.stdout)
    if log:
        pathlib.Path(log).write_text(text)
    return dict(cmd=cmd, rc=rc, seconds=round(time.time() - t, 1), tail=text[-3000:])
