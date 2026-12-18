#!/usr/bin/env python3
"""Twelve steps for one seawater cooler position; writes equipment/<folder>/results/steps.json and fig_step9.png.

    cd <repo> && OMP_NUM_THREADS=1 python3 -I equipment/tools/ws2c/steps.py <unit> [<unit> ...]
"""
import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
from scipy.optimize import brentq
import cooler as C
from cooler import CASES, UNITS, S, K0, CP_SW, C_PUMP, T_SO_MAX, NOISE_T, NOISE_F
import tuning
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = C.ROOT
TAU = {'pr-c1': 40.0, 'pr-c2': 90.0, 'lr-c': 40.0, 'sr-ic': 40.0, 'sr-ac': 40.0}   # s [ASUMSI] exchanger lag
THETA = 6.0       # s [ASUMSI]: valve stroke 3 s + transmitter / thermowell 3 s


def stream_row(sid):
    s = S[sid]
    return dict(id=sid, name=s['name'], frm=s['from_'], to=s['to'], T=s['T'], P=s['P'], F=s['F'], m=s['m'],
                phase=s['phase'], vf=s['vf'], H_kJmol=s['H'], z=s['z'], MW=s['MW'])


def grid_opt(U, c, n=None, hin=None):
    n = n or (600 if U.u != 'pr-c1' else 150)
    ms = np.linspace(U.m_lo, U.m_hi, n)
    R = [U.cost(c, m, hin) if U.u == 'pr-c2' else U.cost(c, m) for m in ms]
    F = [r for r in R if r['feasible']]
    if not F: return None, ms, R
    b = min(F, key=lambda r: r['J'])
    return b, ms, R


def m_at_Tso(U, c, Tso, hin=None):
    """Seawater flow at which the seawater outlet equals Tso (nan if outside the flow range)."""
    f = lambda m: U.rate(c, m, hin)['Tso'] - Tso
    try: return brentq(f, U.m_lo, U.m_hi, xtol=1e-6)
    except ValueError: return float('nan')


def active(U, r):
    a = []
    if abs(r['m'] - U.m_lo) < 1e-3 * U.m_d: a.append('m = m_min (tube velocity 1.5 m/s)')
    if abs(r['m'] - U.m_hi) < 1e-3 * U.m_d: a.append('m = m_max (tube velocity 4.9 m/s)')
    if r['Tso'] > T_SO_MAX - 1e-3: a.append('T_so = 15 C (SFT 2004)')
    if U.u == 'pr-c1' and r.get('Tso2', 0) > T_SO_MAX - 1e-3: a.append('pr-c2 T_so = 15 C')
    return a or ['none (pump work against the plant price)']


def run(u):
    U = C.Unit(u)
    d = UNITS[u]
    out = dict(unit=u, name=d['name'], folder=d['folder'])
    s0 = U.side0
    # ---------------- steps 1-2
    out['inlet'] = stream_row(d['ins']); out['outlet'] = stream_row(d['outs'])
    Fm = S[d['ins']]['m']
    out['closure'] = dict(mass_kg_s=S[d['outs']]['m'] - S[d['ins']]['m'],
                          Q_ref_MW=U.Q0 / 1e6, Q_sw_MW=U.m_d * CP_SW * C.DT_SW / 1e6,
                          table_err_Jmol=U.table_err)
    out['seawater'] = dict(Tsi=C.T_SI0, Tso=C.T_SI0 + C.DT_SW, m_kg_s=U.m_d, m3_h=U.m_d * 3600 / 1025.0,
                           pump_MW=U.m_d * C.G * C.HEAD / C.ETA_P / 1e6, pump_USDh=C_PUMP * U.m_d,
                           dP_bar=0.5 if u != 'pr-c1' else 0.25)
    # ---------------- step 3
    hin, hout = U.hin0, U.hout0
    Q = U.Q0
    N = C.N_SEG
    hj = hin - np.arange(N + 1) / N * (hin - hout)
    Tr = s0.T_of(hj); Tw = C.T_SI0 + (N - np.arange(N + 1)) / N * Q / (U.m_d * CP_SW)
    dT = Tr - Tw
    j = int(np.argmin(dT))
    ua200 = C.ua_req(s0, hin, hout, C.T_SI0, U.m_d, N=200)
    vfin = [s0.vf(t) for t in Tr]
    out['model'] = dict(UA_kW_K=U.UA / 1e3, UA_N200_kW_K=ua200 / 1e3, UAc_kW_K=U.UAc / 1e3, N=N,
                        pinch_K=float(dT[j]), pinch_at_duty_frac=float(j / N), dT_hot=float(dT[0]), dT_cold=float(dT[-1]),
                        lmtd_K=Q / U.UA, m_lo=U.m_lo, m_d=U.m_d, m_hi=U.m_hi,
                        profile=dict(q_MW=(np.arange(N + 1) / N * Q / 1e6).tolist(), Tr=Tr.tolist(), Tw=Tw.tolist(),
                                     vf=vfin),
                        C_pump_USDh_per_kg_s=C_PUMP, CE_USDh_per_MW=C.CE)
    if u in ('pr-c1', 'pr-c2'):
        sd = s0
        Tb = C.site.bub([(sd.z, sd.Pout * 1e5)])[0] - K0
        Td = C.site.dew([(sd.z, sd.Pin * 1e5)])[0] - K0
        out['model'].update(Tbub_out=Tb, Tdew_in=Td)
    # ---------------- step 7: price
    if d['price']:
        out['price'] = C.PRICES[d['price']]
    # ---------------- steps 4, 10, 11 per case
    cases = {}
    c1opt = {}
    for c, (Tsi, pc, fu) in CASES.items():
        sd = U.side(c)
        rec = dict(Tsi=Tsi, plant_case=pc, UA_factor=fu, Tin=sd.Tin, Pin=sd.Pin, Pout=sd.Pout, F=sd.F,
                   Tref=sd.Tref, J_plant=C.JCASE.get(pc))
        hin2 = None
        if u == 'pr-c2':       # inlet = pr-c1 outlet at pr-c1's own optimum in this case
            U1 = C.Unit('pr-c1')
            o1 = C.ipopt_unit(U1, c, U1.m_d)
            hin2 = U1.rate(c, o1['m'])['hout']
            rec['inlet_from_pr_c1'] = dict(m1=o1['m'], Tout1=o1['Tout'], h12=hin2, vf=U1.side(c).vf(o1['Tout']))
        fixed = U.cost(c, U.m_d, hin2) if u == 'pr-c2' else U.cost(c, U.m_d)
        rec['fixed_valve'] = {k: fixed.get(k) for k in ('m', 'Tout', 'Tso', 'J', 'feasible', 'm2', 'Tso2')}
        starts = [U.m_lo * 1.02, U.m_d, 0.5 * (U.m_d + U.m_hi), U.m_hi * 0.98]
        sols = [C.ipopt_unit(U, c, m0, hin2) for m0 in starts]
        okk = [r for r in sols if r['status'] in ('Solve_Succeeded', 'Solved_To_Acceptable_Level')]
        best = min(okk, key=lambda r: r['J'])
        g, ms, R = grid_opt(U, c, hin=hin2)
        best['active'] = active(U, best)
        rec['ipopt'] = best
        rec['multistart'] = dict(n=len(starts), converged=len(okk), spread_m=float(np.ptp([r['m'] for r in okk])),
                                 spread_J=float(np.ptp([r['J'] for r in okk])))
        rec['grid'] = dict(m=g['m'], Tout=g['Tout'], J=g['J'], step=float(ms[1] - ms[0]),
                           dm=abs(g['m'] - best['m']), dJ=g['J'] - best['J'])
        r_opt = U.cost(c, best['m'], hin2) if u == 'pr-c2' else U.cost(c, best['m'])
        rec['opt_rated'] = {k: r_opt.get(k) for k in ('m', 'Tout', 'Tso', 'J', 'pump_USDh', 'm2', 'Tso2', 'Tout2', 'Q', 'vf')}
        rec['hin2'] = hin2
        cases[c] = rec
        print(u, c, 'opt m %.1f Tout %.3f Tso %.3f J %.3f' % (best['m'], best['Tout'], best['Tso'], best['J']),
              best['active'], 'grid dm %.2f' % rec['grid']['dm'], flush=True)
    out['cases'] = cases
    # ---------------- step 8: constraints at the nominal optimum
    n = cases['nominal']['ipopt']
    cons = [dict(name='Seawater outlet T_so <= 15 C (SFT 2004, condition 3.4)', value=n['Tso'], limit=T_SO_MAX,
                 margin=T_SO_MAX - n['Tso']),
            dict(name='Tube velocity 1.5-4.9 m/s (IOGP S-614) -> m_min..m_max', value=n['m'], limit=[U.m_lo, U.m_hi],
                 margin=min(n['m'] - U.m_lo, U.m_hi - n['m']))]
    if u == 'pr-c2':
        cons.append(dict(name='PR fully condensed at the outlet (v10 pr.cond: Ph >= bubble pressure at T_out + 0.5 bar)',
                         value='outlet at its bubble point; the PR discharge pressure follows T_out',
                         limit='vf = 0', margin=0.0, slope_bar_per_K=C.STATES['nominal']['s_cond']))
    if u == 'pr-c1':
        cons.append(dict(name='pr-c2 flow and outlet inside their limits (T_so,2 <= 15 C, 1.5-4.9 m/s)',
                         value=n['m2'], limit=[U.c2.m_lo, U.c2.m_hi], margin=min(n['m2'] - U.c2.m_lo, U.c2.m_hi - n['m2'])))
    if u == 'sr-ic':
        cons.append(dict(name='Intercooler cannot heat (v10 SR.ic.cool: SR1.T2 >= T_out)', value=s0.Tin - n['Tout'],
                         limit=0.0, margin=s0.Tin - n['Tout']))
    out['constraints'] = cons
    # ---------------- step 12: SOC
    out['soc'] = soc(U, cases)
    # ---------------- control loop: FOPTD + SIMC vs ZN
    mm = n['m']; dm = 0.01 * U.m_d
    hin2 = cases['nominal']['hin2']
    if u == 'pr-c1':
        a, b = U.rate('nominal', mm + dm), U.rate('nominal', mm - dm)
    else:
        a, b = U.rate('nominal', mm + dm, hin2), U.rate('nominal', mm - dm, hin2)
    loops = {}
    for cv, key in (('T_out', 'Tout'), ('T_so', 'Tso')):
        k = (a[key] - b[key]) / 2.0            # K per % of design flow
        r = tuning.compare(k, TAU[u], THETA)
        loops[cv] = dict(k_K_per_pct=k, tau=TAU[u], theta=THETA,
                         SIMC={x: float(r['SIMC'][x]) for x in ('Kc', 'tauI', 'Ms', 'GM', 'PM', 'IAE_sp', 'IAE_d', 'overshoot_pct')},
                         ZN={x: float(r['ZN'][x]) for x in ('Kc', 'tauI', 'Ms', 'GM', 'PM', 'IAE_sp', 'IAE_d', 'overshoot_pct')})
    out['loops'] = loops
    # ---------------- step 9 figure data
    out['fig'] = figure(U, cases)
    folder = ROOT / 'equipment' / d['folder'] / 'results'
    folder.mkdir(parents=True, exist_ok=True)
    (folder / 'steps.json').write_text(json.dumps(out, indent=1, default=float))
    return out


def cv_value(U, c, m, cv, hin2):
    r = U.rate(c, m, hin2) if U.u == 'pr-c2' else U.rate(c, m)
    return dict(m=m, Tout=r['Tout'], Tso=r['Tso'])[cv]


def hold(U, c, cv, sp, hin2):
    """Seawater flow that holds cv at sp in case c (valve saturates at the flow limits)."""
    if cv == 'm': return float(np.clip(sp, U.m_lo, U.m_hi))
    f = lambda m: cv_value(U, c, m, cv, hin2) - sp
    a, b = f(U.m_lo), f(U.m_hi)
    if a * b > 0: return U.m_lo if abs(a) < abs(b) else U.m_hi
    return brentq(f, U.m_lo, U.m_hi, xtol=1e-6)


def soc(U, cases):
    """Loss of holding each candidate CV at its nominal optimal value (+- noise), every case; back-off where
    the seawater outlet limit would be crossed."""
    n = cases['nominal']['ipopt']
    cvs = {'Tout': (n['Tout'], NOISE_T, 'K'), 'Tso': (n['Tso'], NOISE_T, 'K'), 'm': (n['m'], NOISE_F * n['m'], 'kg/s')}
    res = {}
    for cv, (sp0, noise, unit) in cvs.items():
        rows = []
        backoffs = np.arange(0.0, 6.01, 0.25) if cv != 'm' else np.arange(0.0, 100.1, 2.0)   # K, or % of flow
        for bo in backoffs:
            bo = float(bo)
            # back-off moves the setpoint away from the seawater limit: T_so lower, flow higher, T_out lower
            sp = sp0 - bo if cv in ('Tout', 'Tso') else sp0 * (1 + bo / 100.0)
            worst, worst0, viol, per = 0.0, 0.0, 0.0, {}
            for c, rec in cases.items():
                Jopt = rec['ipopt']['J']; hin2 = rec['hin2']
                lc = []
                for e in (0.0, noise, -noise):
                    m = hold(U, c, cv, sp + e, hin2)
                    r = U.cost(c, m, hin2) if U.u == 'pr-c2' else U.cost(c, m)
                    L = r['J'] - Jopt
                    v = max(0.0, r['Tso'] - T_SO_MAX, r.get('Tso2', 0) - T_SO_MAX)
                    viol = max(viol, v)
                    if v > 1e-6: continue          # permit crossed: no loss is counted for this point
                    lc.append(L)
                    if e == 0.0: worst0 = max(worst0, L)
                per[c] = max(lc) if lc else None
                worst = max(worst, max(lc) if lc else 0.0)
            rows.append(dict(backoff=bo, setpoint=sp, worst_loss=worst, worst_loss_no_noise=worst0,
                             max_Tso_violation_K=viol, per_case=per,
                             mean=float(np.mean([v for v in per.values() if v is not None]))))
            if [v for v in per.values() if v is not None and v < -1e-3]:
                print('NEGATIVE LOSS', U.u, cv, bo, per)
            if viol <= 1e-6: break           # smallest back-off that keeps every case inside the permit
        feas = [r for r in rows if r['max_Tso_violation_K'] <= 1e-6]
        res[cv] = dict(unit=unit, noise=noise, nominal_sp=sp0, rows=rows,
                       chosen=(min(feas, key=lambda r: r['backoff']) if feas else None))
    ranked = sorted([k for k in res if res[k]['chosen']], key=lambda k: res[k]['chosen']['worst_loss'])
    return dict(cv=res, ranked=ranked)


def figure(U, cases):
    u = U.u
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
    c = 'nominal'; hin2 = cases[c]['hin2']
    ms = np.linspace(U.m_lo, U.m_hi, 160 if u != 'pr-c1' else 60)
    R = [U.cost(c, m, hin2) if u == 'pr-c2' else U.cost(c, m) for m in ms]
    J = np.array([r['J'] for r in R]); P = np.array([r['pump_USDh'] for r in R])
    a = ax[0]
    a.plot(ms, J, 'k-', label='unit cost J_u')
    if u == 'pr-c1':
        a.plot(ms, C_PUMP * ms, 'b--', label='pump pr-c1')
        a.plot(ms, C_PUMP * np.array([r['m2'] for r in R]), 'g--', label='pump pr-c2')
    else:
        a.plot(ms, P, 'b--', label='pump')
        a.plot(ms, J - P, 'g--', label='plant price of T_out')
    mT = m_at_Tso(U, c, T_SO_MAX, hin2)
    if np.isfinite(mT): a.axvline(mT, color='r', ls=':', label='T_so = 15 C (infeasible left)')
    a.axvline(U.m_lo, color='gray', ls='-.', lw=0.8); a.axvline(U.m_hi, color='gray', ls='-.', lw=0.8, label='velocity 1.5 / 4.9 m/s')
    o = cases[c]['ipopt']; a.plot(o['m'], o['J'], 'r*', ms=12, label='IPOPT')
    g = cases[c]['grid']; a.plot(g['m'], g['J'], 'bo', mfc='none', ms=9, label='grid best')
    a.set_xlabel('seawater flow m (kg/s)'); a.set_ylabel('USD/h'); a.set_title(f'{u}: cost on its own DOF (seawater 6 C)')
    a.legend(fontsize=7); a.grid(alpha=.3)
    b = ax[1]
    Ts = np.linspace(3, 9, 25 if u != 'pr-c1' else 9)
    ms2 = np.linspace(U.m_lo, U.m_hi, 60 if u != 'pr-c1' else 24)
    Z = np.full((len(Ts), len(ms2)), np.nan); TSO = np.full_like(Z, np.nan)
    keep = dict(CASES)
    for i, t in enumerate(Ts):
        CASES['_t'] = (float(t), 'nominal', 1.0)
        U.sides.pop('_t', None)
        if u == 'pr-c1': U.c2.sides.pop('_t', None)
        for k, m in enumerate(ms2):
            try:
                r = U.cost('_t', m, hin2) if u == 'pr-c2' else U.cost('_t', m)
                Z[i, k] = r['J']; TSO[i, k] = max(r['Tso'], r.get('Tso2', -99))
            except Exception:
                pass
    CASES.clear(); CASES.update(keep)
    cs = b.contourf(ms2, Ts, Z, 20, cmap='viridis'); fig.colorbar(cs, ax=b, label='J_u (USD/h)')
    b.contour(ms2, Ts, TSO, [T_SO_MAX], colors='r', linestyles=':')
    b.axvline(U.m_lo, color='w', ls='-.', lw=0.8); b.axvline(U.m_hi, color='w', ls='-.', lw=0.8)
    Zm = np.where(TSO <= T_SO_MAX, Z, np.inf)
    path = [ms2[int(np.argmin(Zm[i]))] if np.isfinite(Zm[i]).any() else np.nan for i in range(len(Ts))]
    b.plot(path, Ts, 'w*-', ms=4, label='feasible optimum per seawater T')
    for cc, mk in (('sw3', 'o'), ('nominal', 's'), ('sw9', '^')):
        b.plot(cases[cc]['ipopt']['m'], cases[cc]['Tsi'], 'r' + mk, ms=7, mfc='none')
    b.set_xlabel('seawater flow m (kg/s)'); b.set_ylabel('seawater inlet T_si (C)')
    b.set_title('contour over seawater T; red dotted: T_so = 15 C'); b.legend(fontsize=7, loc='upper right')
    fig.tight_layout()
    p = ROOT / 'equipment' / UNITS[u]['folder'] / 'results'
    p.mkdir(parents=True, exist_ok=True)
    fig.savefig(p / 'fig_step9.png', dpi=110); plt.close(fig)
    prof = ROOT / 'equipment' / UNITS[u]['folder'] / 'results' / 'fig_step3.png'
    f2, a2 = plt.subplots(figsize=(5.5, 3.6))
    s0 = U.side0; N = C.N_SEG
    hj = U.hin0 - np.arange(N + 1) / N * (U.hin0 - U.hout0)
    q = np.arange(N + 1) / N * U.Q0 / 1e6
    a2.plot(q, s0.T_of(hj), 'r-', label='refrigerant (PR-EOS)')
    a2.plot(q, C.T_SI0 + (N - np.arange(N + 1)) / N * U.Q0 / (U.m_d * CP_SW), 'b-', label='seawater')
    a2.set_xlabel('duty from the refrigerant inlet (MW)'); a2.set_ylabel('T (C)'); a2.set_title(f'{u}: design profile, mode I')
    a2.legend(); a2.grid(alpha=.3); f2.tight_layout(); f2.savefig(prof, dpi=110); plt.close(f2)
    return dict(m_Tso15=mT, path=dict(Tsi=Ts.tolist(), m=[float(x) for x in path]))


if __name__ == '__main__':
    for u in sys.argv[1:] or list(UNITS):
        run(u)
