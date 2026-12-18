"""v10 points for the ratio-control units FF-1/2/3 under the seawater disturbance (3 / 6 / 9 degC seawater =
v10 cooler outlet Tsw 9 / 12 / 15 degC, PLAN 0). For each Tsw: the operation optimum at the base composition,
then the loop composition moved along each make-up direction by theta (x = x0 + theta (z - x0)), every other
operating DOF re-optimised (composition.solve_rel), model rebuilt at each point, Peng-Robinson.
Tsw is reached by continuation in 1 K steps from the mode I optimum (a cold start at Tsw 15 does not converge).
Run from the repository root:  python3 -I equipment/tools/ws2a/v10_seawater.py
Output: equipment/tools/ws2a/results/v10_seawater.json (written after every point)."""
import sys, json, pathlib, time
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'model' / 'v10'))
from composition import *          # noqa  (choose('PR') is called on import)
from composition_run import base_point, s27
choose('PR')
OUT = pathlib.Path(__file__).resolve().parent / 'results' / 'v10_seawater.json'
THETAS = (0.0025, 0.01)


def jsonable(o):
    if isinstance(o, dict): return {str(k): jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [jsonable(v) for v in o]
    if isinstance(o, np.generic): return o.item()
    if isinstance(o, np.ndarray): return o.tolist()
    return o


def slim(r):
    keep = ('ok', 'valid', 'status', 'J', 'W_MW', 'F', 'P', 'Tng', 'motors', 'minDT', 'dW_kW', 'prLiq', 'mismatch', 'extra', 'z', 'released')
    return {k: r[k] for k in keep if k in r}


def main():
    t0 = time.perf_counter()
    p0 = base_point()
    z0 = {c: list(p0[c]['z']) for c in LOOPS}
    dirs = {'FF-3': ('pr', s27(p0)), 'FF-1': ('lr', restrict(p0['ng']['z'], z0['lr'])), 'FF-2': ('sr', restrict(p0['ng']['z'], z0['sr']))}
    out = dict(method=__doc__, z0=z0, directions={k: dict(loop=c, z=z) for k, (c, z) in dirs.items()}, cases=[])
    m0, r0 = solve_rel(p0, log=print)
    out['nominal'] = slim(r0)
    print('nominal', r0.get('ok'), r0.get('valid'), r0.get('J'), flush=True)
    for sgn in (-1, 1):
        p, ex = reconstruction(m0), dict(r0.get('extra', {}))
        last, reached = None, False
        for T in [12 + sgn * s_ for s_ in (1, 2, 3)]:
            q = deepcopy(p); q['Tsw'] = T
            m, r = solve_rel(q, extra=ex, log=print)
            print(f'Tsw {T}: ok {r.get("ok")} valid {r.get("valid")} J {r.get("J")}', flush=True)
            if not r.get('ok'):                      # half step, then retry
                q2 = deepcopy(p); q2['Tsw'] = T - 0.5 * sgn
                m2, r2 = solve_rel(q2, extra=ex, log=print)
                print(f'  half step Tsw {q2["Tsw"]}: ok {r2.get("ok")}', flush=True)
                if not r2.get('ok'): break
                p, ex = reconstruction(m2), dict(r2['extra'])
                q = deepcopy(p); q['Tsw'] = T
                m, r = solve_rel(q, extra=ex, log=print)
                print(f'  retry Tsw {T}: ok {r.get("ok")}', flush=True)
                if not r.get('ok'): break
            p, ex, last = reconstruction(m), dict(r['extra']), (m, r)
            reached = T == 12 + 3 * sgn
        if not reached:
            out['cases'].append(dict(Tsw=12 + 3 * sgn, base=dict(ok=False)))
            OUT.write_text(json.dumps(jsonable(out), indent=1)); continue
        mb, rb = last
        case = dict(Tsw=12 + 3 * sgn, base=slim(rb), points=[])
        pb = reconstruction(mb); pb['Tsw'] = 12 + 3 * sgn
        for tag, (c, zr) in dirs.items():
            pp, ee = deepcopy(pb), dict(rb['extra'])
            for th in THETAS:
                z = dict(z0); z[c] = mix(z0[c], zr, th)
                m1, r1 = solve_rel(with_z(pp, z), extra=ee, log=print)
                print(f'  Tsw {case["Tsw"]} {tag} theta {th}: ok {r1.get("ok")} valid {r1.get("valid")} dJ {r1.get("J", float("nan")) - rb["J"]:.3f}', flush=True)
                case['points'].append(dict(tag=tag, loop=c, theta=th, **slim(r1)))
                if r1.get('ok'):
                    pp, ee = reconstruction(m1), dict(r1['extra']); pp['Tsw'] = case['Tsw']
                OUT.write_text(json.dumps(jsonable(dict(out, cases=out['cases'] + [case])), indent=1))
        out['cases'].append(case)
        OUT.write_text(json.dumps(jsonable(out), indent=1))
    out['seconds'] = time.perf_counter() - t0
    OUT.write_text(json.dumps(jsonable(out), indent=1))
    print('done', round(out['seconds'], 1), 's', flush=True)


if __name__ == '__main__':
    main()
