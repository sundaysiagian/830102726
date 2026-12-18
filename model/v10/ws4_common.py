"""Shared helpers for the WS4 study (SOC under measurement noise and back-off together).

Every result is written under results/ws4/; nothing in results/ is overwritten. The v10 helpers that
call save() are given ws4_common.save in their namespace before they run.
"""
import os, sys, json, pathlib
for _k in ['MKL_NUM_THREADS', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS']:
    os.environ[_k] = '1'
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import numpy as np

OUT = HERE / 'results' / 'ws4'
OUT.mkdir(parents=True, exist_ok=True)


def _scalar(x):
    if isinstance(x, (np.ndarray, np.generic)):
        return x.tolist()
    if isinstance(x, tuple):
        return list(x)
    raise TypeError(type(x))


def save(key, obj):
    """Write results/ws4/<key>.json (never results/<key>.json)."""
    f = OUT / f'{key}.json'
    f.write_text(json.dumps(obj, indent=2, default=_scalar, allow_nan=False) + '\n', encoding='utf8')
    return f


def load4(key):
    return json.loads((OUT / f'{key}.json').read_text())
