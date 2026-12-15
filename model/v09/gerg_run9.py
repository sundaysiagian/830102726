"""EOS scenario (audit F1): re-optimise the v0.9 plant with GERG-2008 exchanger properties at the v0.9 design
point (areas re-sized with GERG), nominal and the main disturbances; compare with the PR results."""
import sys, pathlib, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gerg_model9 import *


def main():
    t0 = time.time()
    ua, init, r, rows = design9G()
    st = json.loads((OUT / 'study9.json').read_text())
    prn = st['nominal']
    out = dict(design=dict(UA_MW_K=ua, bundles={k: {q: v[q] for q in ('UA_MW_K', 'm_kg_s', 'min_K', 'Q_MW', 'ret_C')} for k, v in rows.items()}),
               PR_reference=dict(net_MW=prn['net_MW'], ratios=prn['ratios'], active=list(prn['active'])))
    m = Fixed9G('nominal', ua=ua, init=init)
    best = solveG(m, [init, np.array(prn['u'])])
    out['nominal'] = dict(net_MW=best['net_MW'], u=best['u'], ratios=best['ratios'], active=best['active'],
                          returns=streamsG(m, best))
    u0 = np.array(best['u'])
    print('GERG nominal', best['net_MW'], best['ratios'], list(best['active']), '%.0fs' % (time.time() - t0), flush=True)
    cases = {'Flow-10%': dict(F=.9 * feed), 'Flow+5%': dict(F=1.05 * feed), 'Sea 3C': dict(water=3.),
             'C2+ (0.062)': dict(X=z + np.array([-.005, .005, 0., 0.]))}
    out['cases'] = {}
    for name, kw in cases.items():
        mm = Fixed9G(name, kw=kw, ua=ua, init=u0)
        b = solveG(mm, [u0, init])
        out['cases'][name] = (dict(net_MW=b['net_MW'], ratios=b['ratios'], active=list(b['active'])) if b else dict(success=False))
        print(name, out['cases'][name], '%.0fs' % (time.time() - t0), flush=True)
    save('gerg_optimum9', out)


if __name__ == '__main__':
    with threadpool_limits(limits=1):
        main()
