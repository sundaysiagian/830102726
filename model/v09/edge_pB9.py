"""Check that the pB feasibility edge in sweep9 is not a solver artefact: with pB held at each value, three
starts (nominal optimum, v0.9 reference, design point), each solved on smooth maps and on exact properties."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from core9 import *


def main():
    ua, init, _, _ = design9()
    st = json.loads((OUT / 'study9.json').read_text()); u0 = np.array(st['nominal']['u'])
    m = Fixed9('nominal', ua=ua, init=u0, sh=SH9, des=DES9)
    out = {}
    for pb in [2.986, 2.985, 2.98, 2.95, 2.9]:
        best = None
        for s0 in [u0, m.ref, init]:
            for ex in (False, True):
                r = m.solve_cv(np.array(s0, float).copy(), hold={7: pb}, exact=ex, ftol=1e-9 if not ex else 2e-8, maxiter=300)
                if not ex and min(r['margins']) > -1e-3:
                    r = m.solve_cv(r['u'], hold={7: pb}, exact=True, maxiter=200)
                if accept(r) and (best is None or r['net_MW'] < best['net_MW']):
                    best = r
        out[f'{pb:.3f}'] = None if best is None else dict(net_MW=best['net_MW'], active=list(best['active']), replay=replay9(m, best)['accepted'])
        print(pb, out[f'{pb:.3f}'], flush=True)
    save('edge_pB9', out)


if __name__ == '__main__':
    with threadpool_limits(limits=1):
        main()
