"""GERG-2008 check of a v0.9 operating point (CoolProp 8.1, GERG2008 backend).
Holds the model's flows, pressures and terminal hot temperatures; recomputes each bundle's hot release and
cold uptake with GERG enthalpies, the cold outlet that closes the balance, the minimum approach on composite
curves, and the superheat margin at that outlet. First-order check: the cold inlet temperature after the
let-down valve is taken from the PR model."""
import sys, pathlib, csv, json
import numpy as np
import CoolProp.CoolProp as CP

HERE = pathlib.Path(__file__).resolve().parent
NAMES = ['Methane', 'Ethane', 'Propane', 'Nitrogen']
BUNDLES = {
    'ANG': ([('NG.0', 'NG.A'), ('ANG.in', 'ANG.HP')], ('ANG.LP', 'ANG.ret'), 2.),
    'AMR': ([('LR.0', 'LR.A'), ('SR.0', 'SR.A'), ('A.B', 'PR.Bin'), ('AMR.in', 'AMR.HP')], ('AMR.LP', 'AMR.ret'), 2.),
    'BNG': ([('NG.scrub', 'NG.B'), ('BNG.in', 'BNG.HP')], ('BNG.LP', 'BNG.ret'), 10.),
    'BMR': ([('LR.A', 'LR.B'), ('SR.A', 'SR.B'), ('BMR.in', 'BMR.HP')], ('BMR.LP', 'BMR.ret'), 10.),
    'L': ([('NG.B', 'NG.L'), ('LR.B', 'L.HP'), ('SR.B', 'SR.L')], ('L.LP', 'L.ret'), 10.),
    'S': ([('NG.L', 'NG.S'), ('SR.L', 'S.HP')], ('S.LP', 'S.ret'), 10.),
}
_cache = {}


def state(x):
    key = tuple(np.round(x, 12))
    if key not in _cache:
        nz = [i for i in range(4) if x[i] > 0]
        a = CP.AbstractState('GERG2008', '&'.join(NAMES[i] for i in nz))
        a.set_mole_fractions([x[i] for i in nz])
        _cache[key] = a
    return _cache[key]


def h(x, p, t):
    a = state(x)
    a.update(CP.PT_INPUTS, p * 1e5, t + 273.15)
    return a.hmass() / 1000


def dew(x, p):
    a = state(x)
    a.update(CP.PQ_INPUTS, p * 1e5, 1)
    return a.T() - 273.15


def curve(x, p, lo, hi, n=500):
    ts = np.linspace(lo, hi, n)
    hs = []
    for t in ts:
        try:
            hs.append(h(x, p, t))
        except ValueError:
            hs.append(np.nan)
    hs = np.array(hs); ok = ~np.isnan(hs)
    return ts[ok], hs[ok]


def check(streams):
    S = streams
    out = {}
    for name, (hot, (ci, co), shmin) in BUNDLES.items():
        lo = min(S[b]['T'] for a, b in hot); hi = max(S[a]['T'] for a, b in hot)
        TT = np.linspace(lo, hi, 600); Hh = np.zeros_like(TT); Hh_pr = 0.
        for a, b in hot:
            ts, hs = curve(S[a]['x'], S[a]['P'], S[b]['T'], S[a]['T'])
            Hh += S[a]['m'] * (np.interp(TT, ts, hs) - hs[0]) / 1000 * (TT >= S[b]['T'] - 1e-9)
            Hh_pr += S[a]['m'] * (S[a]['h'] - S[b]['h']) / 1000
        Qh = Hh[-1]
        c = S[ci]
        ts, hs = curve(c['x'], c['P'], c['T'], S[co]['T'] + 25., 900)
        Hc = c['m'] * (hs - hs[0]) / 1000
        tclose = float(np.interp(Qh, Hc, ts))
        qc_model = float(np.interp(S[co]['T'], ts, Hc))
        Q = np.linspace(0, Qh, 2000)
        dT = np.interp(Q, Hh, TT) - np.interp(Q, Hc, ts)
        i = int(np.argmin(dT))
        td = dew(c['x'], c['P'])
        out[name] = dict(Q_hot_PR_MW=Hh_pr, Q_hot_GERG_MW=float(Qh), Q_cold_GERG_at_model_outlet_MW=qc_model,
                         imbalance_pct=100 * (Qh - qc_model) / qc_model, cold_out_model_C=S[co]['T'],
                         cold_out_closed_GERG_C=tclose, min_dT_GERG_K=float(dT[i]),
                         at_hot_T_C=float(np.interp(Q[i], Hh, TT)), dew_GERG_C=td,
                         superheat_GERG_closed_K=tclose - td, superheat_floor_K=shmin)
    return out


def read(path):
    S = {}
    with open(path, encoding='utf-8-sig') as f:
        for r in csv.DictReader(f):
            S[r['stream']] = dict(m=float(r['kg/s']), P=float(r['bar absolute']), T=float(r['degC']),
                                  x=[float(r[k]) for k in ['xCH4', 'xC2', 'xC3', 'xN2']], h=float(r['kJ/kg']))
    return S


def ratios(S):
    """GERG closure of L and S with terminal temperatures held: LR and SR circulation needed."""
    def dh(n1, n2):
        return h(S[n1]['x'], S[n1]['P'], S[n1]['T']) - h(S[n2]['x'], S[n2]['P'], S[n2]['T'])
    ng = S['NG.B']['m']
    q_ng_l = S['NG.B']['m'] * dh('NG.B', 'NG.L'); q_sr_l = S['SR.B']['m'] * dh('SR.B', 'SR.L')
    m_lr = (q_ng_l + q_sr_l) / (dh('L.ret', 'L.LP') - dh('LR.B', 'L.HP'))
    m_sr = S['NG.L']['m'] * dh('NG.L', 'NG.S') / (dh('S.ret', 'S.LP') - dh('SR.L', 'S.HP'))
    return dict(R1_PR=S['LR.B']['m'] / ng, R1_GERG=m_lr / ng, R2_PR=S['SR.L']['m'] / ng, R2_GERG=m_sr / ng,
                R1_change_pct=100 * (m_lr / S['LR.B']['m'] - 1), R2_change_pct=100 * (m_sr / S['SR.L']['m'] - 1),
                dh_NG_L_PR_minus_GERG=(S['NG.B']['h'] - S['NG.L']['h']) - dh('NG.B', 'NG.L'))


if __name__ == '__main__':
    path = sys.argv[1] if len(sys.argv) > 1 else str(HERE / 'results' / 'nominal_streams9.csv')
    S = read(path)
    res = dict(source=pathlib.Path(path).name, bundles=check(S), ratios=ratios(S))
    (HERE / 'results' / ('gerg_' + pathlib.Path(path).stem + '.json')).write_text(json.dumps(res, indent=1) + '\n')
    for k, v in res['bundles'].items():
        print(f"{k:4s} hot PR {v['Q_hot_PR_MW']:8.3f} GERG {v['Q_hot_GERG_MW']:8.3f} cold@model {v['Q_cold_GERG_at_model_outlet_MW']:8.3f} "
              f"imb {v['imbalance_pct']:6.2f}% out {v['cold_out_model_C']:7.2f}->{v['cold_out_closed_GERG_C']:7.2f} "
              f"minDT {v['min_dT_GERG_K']:6.2f} SH {v['superheat_GERG_closed_K']:6.2f} (floor {v['superheat_floor_K']})")
    print(res['ratios'])
