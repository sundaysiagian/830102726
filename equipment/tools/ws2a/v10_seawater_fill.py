"""Second path for the seawater points that v10_seawater.py could not reach (a composition move at the
disturbed Tsw): start from the mode I optimum with the moved composition (Tsw 12), then continue in Tsw in 1 K
(half-K on failure) steps at fixed composition; the base at the same Tsw comes from v10_seawater.json, or is
recomputed on the same path when that one is missing. Peng-Robinson; composition.solve_rel at every step.
Run from the repository root:  python3 -I equipment/tools/ws2a/v10_seawater_fill.py
Output: equipment/tools/ws2a/results/v10_seawater_fill.json (written after every point)."""
import sys, json, pathlib, time
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'model' / 'v10'))
from composition import *          # noqa
from composition_run import base_point, s27
choose('PR')
HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / 'results' / 'v10_seawater.json'
OUT = HERE / 'results' / 'v10_seawater_fill.json'


def jsonable(o):
    if isinstance(o, dict): return {str(k): jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [jsonable(v) for v in o]
    if isinstance(o, np.generic): return o.item()
    if isinstance(o, np.ndarray): return o.tolist()
    return o


def slim(r):
    keep = ('ok', 'valid', 'status', 'J', 'W_MW', 'F', 'P', 'Tng', 'motors', 'minDT', 'dW_kW', 'prLiq', 'mismatch', 'extra', 'z', 'released')
    return {k: r[k] for k in keep if k in r}


def walk(p, ex, target):
    """Continuation in Tsw from p (Tsw 12) to target at the composition of p."""
    T, sgn = 12.0, (1 if target > 12 else -1)
    m = r = None
    while abs(T - target) > 1e-9:
        for step in (1.0, 0.5, 0.25):
            q = deepcopy(p); q['Tsw'] = T + sgn * step
            m1, r1 = solve_rel(q, extra=ex, log=print)
            if r1.get('ok'): break
        print(f'    Tsw {q["Tsw"]}: ok {r1.get("ok")} valid {r1.get("valid")} J {r1.get("J")}', flush=True)
        if not r1.get('ok'): return None, r1
        T = q['Tsw']; m, r = m1, r1
        p, ex = reconstruction(m1), dict(r1['extra']); p['Tsw'] = T
    return m, r


def main():
    t0 = time.perf_counter()
    S = json.loads(SRC.read_text())
    p0 = base_point(); z0 = {c: list(p0[c]['z']) for c in LOOPS}
    out = dict(method=__doc__, cases=[])
    for case in S['cases']:
        T = case['Tsw']
        need = [p for p in case.get('points', []) if not p.get('ok')]
        base = case['base']
        if not base.get('ok'):
            mb, rb = walk(deepcopy(p0), {}, T)
            base = slim(rb) if rb else dict(ok=False)
            need = [dict(tag=t, loop=S['directions'][t]['loop'], theta=th) for t in S['directions'] for th in (0.0025, 0.01)]
        if not need:
            continue
        mw_, rw_ = walk(deepcopy(p0), {}, T)                  # base on the same path (theta = 0) for the difference
        row = dict(Tsw=T, base=base, base_walk=slim(rw_) if rw_ else dict(ok=False), points=[])
        print(f'  base walk Tsw {T}: J {row["base_walk"].get("J")} vs stored base {base.get("J")}', flush=True)
        for p in need:
            c = p['loop']; zr = S['directions'][p['tag']]['z']
            z = dict(z0); z[c] = mix(z0[c], zr, p['theta'])
            ms, rs = solve_rel(with_z(p0, z), log=print)
            print(f'  start {p["tag"]} theta {p["theta"]} at Tsw 12: ok {rs.get("ok")} J {rs.get("J")}', flush=True)
            if not rs.get('ok'): row['points'].append(dict(tag=p['tag'], loop=c, theta=p['theta'], ok=False)); continue
            m1, r1 = walk(reconstruction(ms), dict(rs['extra']), T)
            r1 = r1 or dict(ok=False)
            print(f'  Tsw {T} {p["tag"]} theta {p["theta"]}: ok {r1.get("ok")} valid {r1.get("valid")} dJ {r1.get("J", float("nan")) - row["base_walk"].get("J", float("nan")):.3f}', flush=True)
            row['points'].append(dict(tag=p['tag'], loop=c, theta=p['theta'], **slim(r1)))
            OUT.write_text(json.dumps(jsonable(dict(out, cases=out['cases'] + [row])), indent=1))
        out['cases'].append(row)
        OUT.write_text(json.dumps(jsonable(out), indent=1))
    out['seconds'] = time.perf_counter() - t0
    OUT.write_text(json.dumps(jsonable(out), indent=1))
    print('done', round(out['seconds'], 1), 's', flush=True)


if __name__ == '__main__':
    main()
