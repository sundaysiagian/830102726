"""Numeric calls into the site model (src/thermo.js, src/model.js) through node.
Used to initialise the equation-oriented model and to check its solution independently."""
import json, os, subprocess

BRIDGE = os.path.join(os.path.dirname(__file__), 'js', 'bridge.js')


_proc = None


def call(cmd, **kw):
    """One request to a persistent node process running the site model."""
    global _proc
    if _proc is None or _proc.poll() is not None:
        _proc = subprocess.Popen(['node', BRIDGE, '--server'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)
    _proc.stdin.write(json.dumps(dict(cmd=cmd, **kw)) + '\n'); _proc.stdin.flush()
    out = json.loads(_proc.stdout.readline())
    if isinstance(out, dict) and 'error' in out and len(out) == 1: raise RuntimeError(out['error'])
    return out


def run(params=None): return call('run', params=params or {})
def flash(pts): return call('flash', pts=[[list(map(float, z)), float(T), float(P)] for z, T, P in pts])
def ph(pts): return call('ph', pts=[[list(map(float, z)), float(P), float(H)] for z, P, H in pts])
def dew(pts): return call('dew', pts=[[list(map(float, z)), float(P)] for z, P in pts])
def compress(pts): return call('compress', pts=[[list(map(float, z)), float(a), float(b), float(c), float(e)] for z, a, b, c, e in pts])
def bub(pts): return call('bub', pts=[[list(map(float, z)), float(P)] for z, P in pts])
