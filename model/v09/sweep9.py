"""Steps 9 and 11: cost against each main controlled/manipulated variable with every constraint on the same
plot, and the contour of the NG intermediate-temperature setpoints. Each point holds one variable and
re-optimises the rest (fixed areas, v0.9 PR base)."""
import sys, pathlib, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from core9 import *

SWEEPS = {  # u index, label, values relative to the nominal optimum (absolute offsets)
    'R1': (4, 'R1 = LR / NG (kg/kg)', 'ratio', np.linspace(-.02, .02, 21)),
    'R2': (5, 'R2 = SR / NG (kg/kg)', 'ratio', np.linspace(-.04, .04, 21)),
    'pB': (7, 'PR B evaporation pressure (bar a)', 'u', np.linspace(-.3, .35, 21)),
    'pA': (6, 'PR A evaporation pressure (bar a)', 'u', np.linspace(-.6, .4, 21)),
    'pL': (8, 'LR evaporation pressure (bar a)', 'u', np.linspace(-.35, .2, 21)),
    'pS': (9, 'SR evaporation pressure (bar a)', 'u', np.linspace(-.45, .5, 21)),
    'Pm': (10, 'SR intermediate pressure (bar a)', 'u', np.linspace(-6., .6, 23)),
}


def main(names=None):
    t0 = time.time()
    ua, init, _, _ = design9()
    st = json.loads((OUT / 'study9.json').read_text())
    u0 = np.array(st['nominal']['u'])
    m = Fixed9('nominal', ua=ua, init=u0, sh=SH9, des=DES9)
    out = {}
    for name in (names or SWEEPS):
        j, label, kind, offs = SWEEPS[name]
        pts = []
        base = u0[j] / m.f2 if kind == 'ratio' else u0[j]
        # walk outwards from nominal in both directions, warm-starting each point; on a failed step the
        # step is halved (up to 5 times) so the feasibility boundary is located to 1/32 of the grid step.
        step0 = (offs[-1] - offs[0]) / 40.
        pts.append(dict(value=base, feasible=True, net_MW=float(st['nominal']['net_MW']),
                        margins=dict(zip(m.labels, m.solve(u0.copy(), hold={j: base * m.f2 if kind == 'ratio' else base},
                                                           exact=True, ftol=2e-8)['margins'])), active=list(st['nominal']['active'])))
        for direction in (+1, -1):
            prev, off, step, halvings = u0.copy(), 0., step0, 0
            limit = offs[-1] if direction > 0 else offs[0]
            while abs(off) < abs(limit) - 1e-12:
                trial = off + direction * step
                if abs(trial) > abs(limit):
                    trial = limit
                v = base + trial
                hold = {j: v * m.f2 if kind == 'ratio' else v}
                r = m.robust(prev.copy(), hold)
                ok = accept(r)
                if ok:
                    try:
                        ok = replay9(m, r)['accepted']
                    except Exception:
                        ok = False
                if not ok:
                    if halvings < 5:
                        step /= 2; halvings += 1; continue
                    pts.append(dict(value=v, feasible=False, msg=r['msg'], min_margin=float(min(r['margins'])),
                                    max_eq=float(max(abs(np.asarray(r['eq']))))))
                    break
                prev, off = np.array(r['u']), trial
                pts.append(dict(value=v, feasible=True, net_MW=r['net_MW'], margins=dict(zip(m.labels, r['margins'])),
                                active=list(r['active']), u=list(r['u'])))
                step = min(step * 2, step0)
        pts.sort(key=lambda p: p['value'])
        out[name] = dict(label=label, nominal=base, points=pts)
        print(name, 'feasible', sum(p['feasible'] for p in pts), 'of', len(pts), '%.0fs' % (time.time() - t0), flush=True)
    save('sweep9', out)
    return out


if __name__ == '__main__':
    with threadpool_limits(limits=1):
        main(sys.argv[1:] or None)
