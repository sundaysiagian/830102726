"""Equipment 11: the three ratio controllers (one valve on one flow, set in ratio to a measured reference).
Steady-state ratio values (PR and GERG), movement with disturbances, valve location and sizing check
(IEC 60534 liquid sizing with flashing limit, GERG-2008 properties), and the R3 make-up balances."""
import sys, pathlib, csv, json
import numpy as np
import CoolProp.CoolProp as CP

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / 'results'
NAMES = ['Methane', 'Ethane', 'Propane', 'Nitrogen']


def streams(path):
    S = {}
    with open(path, encoding='utf-8-sig') as f:
        for r in csv.DictReader(f):
            S[r['stream']] = dict(m=float(r['kg/s']), P=float(r['bar absolute']), T=float(r['degC']),
                                  x=[float(r[k]) for k in ['xCH4', 'xC2', 'xC3', 'xN2']])
    return S


def gerg(x):
    nz = [i for i in range(4) if x[i] > 0]
    a = CP.AbstractState('GERG2008', '&'.join(NAMES[i] for i in nz))
    a.set_mole_fractions([x[i] for i in nz])
    return a


def liquid(s):
    a = gerg(s['x'])
    a.update(CP.PT_INPUTS, s['P'] * 1e5, s['T'] + 273.15)
    rho = a.rhomass()
    a.update(CP.QT_INPUTS, 0, s['T'] + 273.15)
    pv = a.p() / 1e5
    try:
        pc = a.p_critical() / 1e5
    except Exception:
        pc = float('nan')
    return rho, pv, pc


def kv_liquid(m, rho, p1, p2, pv, pc, FL=0.9):
    """IEC 60534-2-1 incompressible sizing; flow limited to the choked pressure drop when flashing."""
    FF = 0.96 - 0.28 * np.sqrt(pv / pc) if np.isfinite(pc) and pc > 0 else 0.96
    dp_choked = FL ** 2 * (p1 - FF * pv)
    dp = min(p1 - p2, dp_choked)
    Q = m / rho * 3600
    return dict(Q_m3_h=Q, dp_bar=p1 - p2, dp_sizing_bar=dp, choked=bool(p1 - p2 > dp_choked), flashing=bool(p2 < pv),
                Kv_m3_h=Q * np.sqrt(rho / 1000 / dp), FF=FF, FL=FL, pv_bar=pv, pc_bar=pc)


def main():
    S = streams(OUT / 'nominal_streams9.csv')
    st = json.loads((OUT / 'study9.json').read_text())
    soc = json.loads((OUT / 'soc9.json').read_text()) if (OUT / 'soc9.json').exists() else None
    g = json.loads((OUT / 'gerg_nominal_streams9.json').read_text())
    ng = S['NG.B']['m']
    out = {}
    # Reference values and movement with disturbances (re-optimised, PR).
    rows = {'nominal': dict(R1=S['LR.B']['m'] / ng, R2=S['SR.L']['m'] / ng)}
    if soc:
        for k, c in soc['cases'].items():
            if c.get('R'):
                rows[k] = dict(R1=c['R'][0], R2=c['R'][1])
    out['ratios_PR'] = rows
    out['ratios_GERG_first_order'] = dict(R1=g['ratios']['R1_GERG'], R2=g['ratios']['R2_GERG'])
    r1 = [v['R1'] for v in rows.values()]; r2 = [v['R2'] for v in rows.values()]
    out['range'] = dict(R1=[min(r1), max(r1)], R2=[min(r2), max(r2)])
    # Valve check. Location A (v0.8): flow valves upstream of each SWHE tube inlet.
    chk = {}
    for tag, sname, p2 in [('FV-L at LR.B (v0.8 location)', 'LR.B', S['LR.B']['P'] - 1.),
                           ('FV-S at SR.L (v0.8 location)', 'SR.L', S['SR.L']['P'] - 1.)]:
        s = S[sname]; rho, pv, pc = liquid(s)
        chk[tag] = dict(stream=sname, T_C=s['T'], P_bar=s['P'], rho_kg_m3=rho, bubble_P_bar=pv,
                        subcooling_margin_bar=s['P'] - pv, assumed_dp_bar=1.)
    # Location B (v0.9 proposal): the let-down valve that feeds each SWHE shell side is the ratio valve.
    sizing = {}
    for tag, up, lp, mlo, mhi in [('FV-L = LR let-down into the LIQ shell (C8 L)', 'L.HP', 'L.LP', 100., 200.),
                                  ('FV-S = SR let-down into the SUB shell (C8 S, after the expander)', 'S.exp', 'S.LP', 85., 175.)]:
        s = S[up]; rho, pv, pc = liquid(s)
        k = kv_liquid(s['m'], rho, s['P'], S[lp]['P'], pv, pc)
        # Choked flashing flow: Kv needed scales with mass flow at fixed P1 and vapour pressure.
        kv = lambda mm: k['Kv_m3_h'] * mm / s['m']
        kv_rated = kv(mhi) / 0.9  # linear trim, upper window flow at 90 % travel
        k.update(stream=up, T_C=s['T'], P1_bar=s['P'], P2_bar=S[lp]['P'], m_kg_s=s['m'], rho_kg_m3=rho,
                 window_kg_s=[mlo, mhi], Kv_rated_m3_h=kv_rated,
                 travel_linear=dict(low=kv(mlo) / kv_rated, nominal=kv(s['m']) / kv_rated, high=kv(mhi) / kv_rated))
        sizing[tag] = k
    out['valve_location_check'] = chk
    out['valve_sizing'] = sizing
    # Measurement points (single-phase, total circulation).
    out['measurements'] = {
        'R1 reference': 'NG mass flow, NG.B (62 bar, -53 C, single phase), upstream of the liquefaction SWHE',
        'R1 controlled flow': 'LR mass flow on LR.B (20 bar, -53 C, liquid, %.1f bar subcooled by GERG)' % chk['FV-L at LR.B (v0.8 location)']['subcooling_margin_bar'],
        'R2 reference': 'NG mass flow, NG.L (62 bar, -80 C), upstream of the subcooling SWHE',
        'R2 controlled flow': 'SR mass flow on SR.0 (44 bar, 12 C, gas, after the aftercooler): SR.L is only %.2f bar above its bubble pressure, so a meter there may see flashing' % chk['FV-S at SR.L (v0.8 location)']['subcooling_margin_bar'],
        'R3 reference': 'PR return mass flow B.ret upstream of the LP suction drum',
        'R3 controlled flow': 'make-up mass flow from System 27 (Coriolis, 0-0.15 kg/s window)'}
    # R3: make-up into the PR LP suction drum (supervisor's drawing). Steady state: make-up = loss.
    mpr = S['B.ret']['m']; mtot = S['PR.0']['m']
    loss_fracs = [0., 1e-5, 1e-4, 3e-4]
    r3 = []
    for e in loss_fracs:
        loss = e * mtot
        r3.append(dict(loss_kg_kg_circulated=e, loss_kg_s=loss, makeup_kg_s=loss, R3_kg_per_kg_reference=loss / mpr,
                       R3_note='sealed loop' if e == 0 else 'make-up equals loss'))
    w_pr = 0.65  # PR ethane mass fraction (J03)
    grades = {}
    for wmu in [0.65, 0.90, 0.40]:
        # species balance with a homogeneous loss of PR composition: ethane drift = makeup*(w_mu - w_pr)
        grades[f'{int(wmu * 100)} wt% C2'] = dict(ethane_drift_kg_h_per_0p05kg_s=0.05 * (wmu - w_pr) * 3600)
    out['R3'] = dict(location='PR LP suction drum (upstream of the first PR compressor section), as drawn by the supervisor',
                     reference_kg_s=mpr, total_PR_kg_s=mtot, cases=r3, grade_effect=grades,
                     structure='FV-27 flow = R3 x measured PR LP return; R3 setpoint from the PR inventory controller '
                               '(HP receiver level or suction-drum pressure), so the ratio is feedforward and the level '
                               'trim removes the steady error; zero for a sealed loop')
    (OUT / 'ratio9.json').write_text(json.dumps(out, indent=1, default=float) + '\n')
    print(json.dumps(out, indent=1, default=float)[:4000])


if __name__ == '__main__':
    main()
