"""v0.9 base case: design, nominal optimum, PR high-pressure scan, efficiency band, disturbances,
NG intermediate-temperature grid. Writes v09/results/*.json and the nominal stream table."""
import sys, pathlib, time, csv
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from core9 import *
from control import cases as cases8
from hardware import getfrac


def summary(d):
    if not d['success']:
        return dict(success=False, starts=[a['msg'] for a in d['starts']], checks=d['checks'])
    s, rp = d['sol'], d['replay']
    return dict(success=True, net_MW=s['net_MW'], u=s['u'], ratios=s['ratios'], active=s['active'],
                motor_MW=rp['motor_MW'], shaft_MW=rp['shaft_MW'], recovered_MW=rp['recovered_MW'],
                kWh_t=rp['specific_kWh_t'], returns_C=rp['returns_C'], P=rp['P'], flows=rp['flows'],
                audit=rp['audit'], c6={k: dict(fraction=v['fraction'], water=v['water'], max_water=v['max_water'])
                                         for k, v in rp['c6'].items()},
                superheat={k: v['superheat'] for k, v in rp['branches'].items()},
                gaps={k: v['fine_min_K'] for k, v in rp['branches'].items()})


def stream_table(ledger, path):
    with open(path, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['stream', 'kg/s', 'mol/s', 'bar absolute', 'degC', 'xCH4', 'xC2', 'xC3', 'xN2', 'kJ/kg', 'MW', 'vapour_indicator'])
        for k, v in ledger['streams'].items():
            w.writerow([k, v['kg_s'], v['mol_s'], v['p_bar'], v['T_C'], *v['x'], v['h_kJ_kg'], v['dotH_MW'], v['indicator']])


def main():
    t0 = time.time()
    out = {}
    ua, init, rdes, rows = design9()
    out['design'] = dict(DES=DES9, returns_C=RET9, UA_MW_K=ua, bundles=rows, net_MW=rdes['net_MW'],
                         motor_MW=rdes['motor_MW'], flows=rdes['flows'],
                         superheat={k: rdes[k]['superheat_K'] for k in 'ABLS'}, min_gap={k: v['min_K'] for k, v in rows.items()},
                         v08_UA_MW_K=design())
    m = Fixed9('nominal', ua=ua, init=init, sh=SH9, des=DES9)
    d = solve9(m, full=True)
    assert d['success'], 'nominal v0.9 failed'
    nom = d['sol']['u']
    out['nominal'] = summary(d)
    stream_table(d['replay']['ledger'], OUT / 'nominal_streams9.csv')
    save('nominal_ledger9', dict(units=d['replay']['ledger']['units'], water=d['replay']['ledger']['water'],
                                 cycles=d['replay']['ledger']['cycles']))
    print('nominal', out['nominal']['net_MW'], list(out['nominal']['active']), '%.0fs' % (time.time() - t0), flush=True)
    # PR high pressure is set by the PR charge: an operating degree of freedom. Lower bound: fully
    # condensed PR at the cooler outlet; upper capacity: C6 PR condenser (v0.8 rule 1.2 x requirement).
    scan = []
    for php in [26., 25.75, 25.5, 25.25, 25., 24.9, 24.8, 24.7, 24.6, 24.5]:
        des = list(DES9); des[0] = php
        mm = Fixed9('nominal', ua=ua, init=nom, sh=SH9, des=des)
        dd = solve9(mm, starts=[nom.copy()])
        row = dict(P_PR_bar=php, **summary(dd))
        if not dd['success'] and dd['checks']:
            # Report why: rerun replay without the C6 test to read the C6 fraction.
            res = mm.solve(nom.copy(), exact=True, ftol=2e-8)
            try:
                chk = replay9(mm, res)
                row['rejected_C6'] = {k: v['fraction'] for k, v in chk['c6'].items()}
                row['rejected_net_MW'] = res['net_MW']
            except Exception as ex:
                row['rejected_error'] = str(ex)[:120]
        scan.append(row)
        print('PR HP', php, row.get('net_MW'), row.get('success'), row.get('rejected_C6', ''), flush=True)
    out['PR_high_pressure_scan'] = scan
    ok = [r for r in scan if r['success']]
    best = min(ok, key=lambda r: r['net_MW'])
    out['PR_high_pressure_optimum'] = dict(P_PR_bar=best['P_PR_bar'], net_MW=best['net_MW'],
                                           saving_vs_26_MW=scan[0]['net_MW'] - best['net_MW'],
                                           limiting=dict(C6_PR_fraction=best['c6']['C6 PR.H']['fraction']))
    # Efficiency band at the nominal design.
    band = {}
    for eta in [.75, .82, .85]:
        mm = Fixed9('nominal', ua=ua, init=nom, sh=SH9, des=DES9, eta=eta)
        band[str(eta)] = summary(solve9(mm, starts=[nom.copy()]))
        print('eta', eta, band[str(eta)].get('net_MW'), band[str(eta)].get('motor_MW'), flush=True)
    out['efficiency_band'] = band
    # Disturbances, each re-optimised (v0.8 case definitions; 9 C at full feed fails C1 in v0.8).
    dist = {}
    for name, kw in list(cases8().items()) + [('Sea+ limited', getfrac('Sea+ limited'))]:
        if name == 'nominal' or name == 'Sea+':
            continue
        mm = Fixed9(name, kw=kw, ua=ua, init=nom, sh=SH9, des=DES9)
        dd = solve9(mm)
        dist[name] = dict(kw={k: (v.tolist() if hasattr(v, 'tolist') else v) for k, v in kw.items()}, **summary(dd))
        print('case', name, dist[name].get('net_MW'), dist[name].get('ratios'), list(dist[name].get('active', {})), flush=True)
    out['disturbances'] = dist
    save('study9', out)
    # The NG intermediate-temperature grid is in study9b.py (continuation in 0.125 K steps).
    print('done %.0fs' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    with threadpool_limits(limits=1):
        main()
