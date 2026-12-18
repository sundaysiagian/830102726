"""v10 points of the make-up directions beyond theta = 0.04 (equipment/06 stops there), up to the composition
bound |x - x0| <= 0.1 of each loop, at the nominal disturbance. Continuation in theta from the mode I optimum
(each point starts from the previous one), composition.solve_rel, Peng-Robinson.
Run from the repository root:  python3 -I equipment/tools/ws2a/v10_extend.py            (FF-1, FF-2, FF-3)
                               python3 -I equipment/tools/ws2a/v10_extend.py fine FF-3  (small steps; FF-3 does not
                               converge from theta 0 to 0.01 in one step)
Output: equipment/tools/ws2a/results/v10_extend.json, v10_extend_fine.json (written after every point)."""
import sys, json, pathlib, time
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'model' / 'v10'))
from composition import *          # noqa
from composition_run import base_point, s27
choose('PR')
OUT = pathlib.Path(__file__).resolve().parent / 'results' / 'v10_extend.json'
TH = {'FF-1': (0.01, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12), 'FF-3': (0.01, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12),
      'FF-2': (0.01, 0.02, 0.04, 0.06, 0.08, 0.10, 0.13, 0.16, 0.20)}


def jsonable(o):
    if isinstance(o, dict): return {str(k): jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [jsonable(v) for v in o]
    if isinstance(o, np.generic): return o.item()
    if isinstance(o, np.ndarray): return o.tolist()
    return o


FINE = (0.0025, 0.005, 0.0075, 0.01, 0.015, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.10)


def main():
    global OUT
    fine = len(sys.argv) > 1 and sys.argv[1] == 'fine'
    tags = sys.argv[2:] if fine else list(TH)
    if fine: OUT = OUT.with_name('v10_extend_fine.json')
    t0 = time.perf_counter()
    p0 = base_point(); z0 = {c: list(p0[c]['z']) for c in LOOPS}
    m0, r0 = solve_rel(p0, log=print)
    dirs = {'FF-1': ('lr', restrict(p0['ng']['z'], z0['lr'])), 'FF-2': ('sr', restrict(p0['ng']['z'], z0['sr'])), 'FF-3': ('pr', s27(p0))}
    out = dict(method=__doc__, nominal=dict(J=r0['J'], ok=r0['ok'], valid=r0['valid']), directions=[])
    for tag, (c, zr) in dirs.items():
        if tag not in tags: continue
        row = dict(tag=tag, loop=c, direction=zr, points=[])
        p, ex = reconstruction(m0), dict(r0.get('extra', {}))
        for th in (FINE if fine else TH[tag]):
            z = dict(z0); z[c] = mix(z0[c], zr, th)
            m, r = solve_rel(with_z(p, z), extra=ex, log=print)
            keep = {k: r[k] for k in ('ok', 'valid', 'status', 'J', 'W_MW', 'F', 'motors', 'minDT', 'dW_kW', 'prLiq', 'mismatch', 'extra', 'released') if k in r}
            row['points'].append(dict(theta=th, z=z[c], **keep))
            print(f'{tag} theta {th}: ok {r.get("ok")} valid {r.get("valid")} dJ {r.get("J", float("nan")) - r0["J"]:.3f}', flush=True)
            if r.get('ok'): p, ex = reconstruction(m), dict(r['extra'])
            OUT.write_text(json.dumps(jsonable(dict(out, directions=out['directions'] + [row])), indent=1))
        out['directions'].append(row)
    out['seconds'] = time.perf_counter() - t0
    OUT.write_text(json.dumps(jsonable(out), indent=1))
    print('done', round(out['seconds'], 1), 's', flush=True)


if __name__ == '__main__':
    main()
