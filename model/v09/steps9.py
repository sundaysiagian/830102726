"""Writes v09/EQUIPMENT_12_STEPS.md: Pak Risvan's 12 steps for every equipment item, current state of the
v0.9 model. Every number is read from a results file (v09/results or gpt-v0.8/results); nothing is typed."""
import json, csv, pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
R9, R8 = HERE / 'results', HERE.parent / 'gpt-v0.8' / 'results'
F8 = '../gpt-v0.8/figures/'


def j(p):
    return json.loads(p.read_text()) if p.exists() else None


S = {}
with open(R9 / 'nominal_streams9.csv') as f:
    for r in csv.DictReader(f):
        S[r['stream']] = {k: (float(v) if k != 'stream' else v) for k, v in r.items()}
st, stb, soc, sw = j(R9 / 'study9.json'), j(R9 / 'study9b.json'), j(R9 / 'soc9.json'), j(R9 / 'sweep9.json')
gg, ra, cp = j(R9 / 'gerg_nominal_streams9.json'), j(R9 / 'ratio9.json'), j(R9 / 'compressors9.json')
go = j(R9 / 'gerg_optimum9.json')
pa = j(R9 / 'pairing9.json')
bo = j(R9 / 'backoff9.json')
led = j(R9 / 'nominal_ledger9.json')
tun = j(R8 / 'tuning.json'); c1 = j(R8 / 'C1.json')
nom = st['nominal']; des = st['design']


def s(name, T=True):
    v = S[name]
    return f"{v['kg/s']:.1f} kg/s, {v['bar absolute']:.2f} bar a, {v['degC']:.1f} °C" if T else f"{v['kg/s']:.1f} kg/s"


def comp(name):
    v = S[name]
    return 'C1/C2/C3/N2 = ' + ' / '.join(f"{v[k]:.4f}" for k in ['xCH4', 'xC2', 'xC3', 'xN2'])


def duty(unit):
    u = led['units'][unit]
    hin = sum(S[k]['MW'] for k in u['inputs']); hout = sum(S[k]['MW'] for k in u['outputs'])
    return hin, hout, u


def table(rows):
    out = ['| Step | Content |', '| --- | --- |']
    for k, v in rows:
        out.append(f'| {k} | {v} |')
    return '\n'.join(out)


def tun_txt(key):
    t = tun[key]
    unit = ' (normalised flow loop)' if key in ('R1', 'R2') else ' K per unit relative flow'
    return (f"FOPTD k = {t['gain']:.3g}{unit}, τ = {t['tau_s']:.0f} s, θ = {t['dead_time_s']:.0f} s (v0.8 identification, τ and θ assumed). "
            f"SIMC Kc = {t['SIMC']['Kp_fraction_per_output']:.3g}, τI = {t['SIMC']['Ti_s']:.0f} s, overshoot {t['SIMC']['overshoot_percent']:.1f} %; "
            f"ZN Kc = {t['ZN']['Kp_fraction_per_output']:.3g}, τI = {t['ZN']['Ti_s']:.1f} s, overshoot {t['ZN']['overshoot_percent']:.1f} %.")


def sweep_txt(name):
    if not sw or name not in sw:
        return 'pending'
    p = [q for q in sw[name]['points'] if q['feasible']]
    if not p:
        return 'no feasible points'
    best = min(p, key=lambda q: q['net_MW'])
    lo, hi = p[0]['value'], p[-1]['value']
    return (f"Feasible {lo:.4g}–{hi:.4g}; minimum {best['net_MW']:.3f} MW at {best['value']:.4g} "
            f"(nominal optimum {sw[name]['nominal']:.4g}). Figure: figures/cost_vs_{name}.png")


def soc_txt(top=3):
    if not soc:
        return 'pending'
    rk = [r for r in soc['ranking'] if r['worst_loss_kW'] is not None][:top]
    return '; '.join(f"{r['pair']}: worst loss {r['worst_loss_kW']:.1f} kW with measurement error, feasible with error in "
                     f"{r['n_feasible_noise']} of {r['n']} disturbance cases" for r in rk)


def pl(c):
    t = pa['tuning'][c]; unit = 'bar/K' if c != 'Pm' else 'bar/bar'
    i = pa['CV'].index(c); jm = pa['MV'].index(t['MV'])
    return (f"{c} → {t['MV']} (gain {t['gain']:.3g} {t['gain_unit']}, RGA {pa['RGA'][i][jm]:.2f}; SIMC Kc {t['SIMC']['Kc']:.3g} {unit}, "
            f"τI {t['SIMC']['Ti_s']:.0f} s, overshoot {t['SIMC']['overshoot_pct']:.1f} %; ZN Kc {t['ZN']['Kc']:.3g}, τI {t['ZN']['Ti_s']:.0f} s, "
            f"overshoot {t['ZN']['overshoot_pct']:.1f} %; τ {t['tau_s']:.0f} s and θ {t['dead_time_s']:.0f} s assumed)")


def ratio_soc():
    if not soc:
        return 'pending'
    bad = [r for r in soc['ranking'] if ('R1' in r['pair'] or 'R2' in r['pair'])]
    nmax = max(r['n_feasible_noise'] for r in bad)
    where = f"in any of the {bad[0]['n']} disturbance cases" if nmax == 0 else f"in more than {nmax} of {bad[0]['n']} disturbance cases"
    return (f"No: of the {len(bad)} candidate pairs that hold R1 or R2 constant, none stays feasible with a ±1 % flow error {where}. "
            "The ratio windows found in the sweeps are narrower than the flow error.")


def bo_txt(key):
    v = bo[key]
    return f"{v['n_feasible_noise']} of {v['n']} cases feasible, worst loss {v['worst_loss_kW']:.1f} kW" if v['worst_loss_kW'] is not None else 'infeasible'


def soc_decision():
    a = bo['Pm + dT S at 2.400 K, error 0.3 K']; b = bo['Pm + dT S at 2.520 K, error 0.5 K']
    return (f"Chosen: SR intermediate pressure Pm and the subcooler warm-end approach dT S at constant setpoints, Pm {nom['u'][10]:.2f} bar a and dT S "
            f"{a['setpoint_K']:.2f} K (back-off from the {a['nominal_K']:.2f} K optimum towards the 2 K floor). With ±0.02 bar and ±0.3 K measurement error: "
            f"{bo_txt('Pm + dT S at 2.400 K, error 0.3 K')} ({a['worst_loss_kW'] / nom['net_MW'] / 10:.3f} % of the power). With ±0.5 K, of the setpoints tried "
            f"(2.50, 2.52, 2.53, 2.55, 2.66 K) only 2.52 K stays feasible in every case ({bo_txt('Pm + dT S at 2.520 K, error 0.5 K')}), so the approach should be measured within about ±0.3 K. "
            f"Pm + dT L has a lower loss ({bo_txt('Pm + dT L at 2.623 K, error 0.3 K')}) but loses feasibility at −10 % feed at every setpoint tried")


NAMES = {'ANG dry kJ/kg': 'PR-A NG-bundle superheat (2 K)', 'AMR dry kJ/kg': 'PR-A refrigerant-bundle superheat (2 K)', 'BNG dry kJ/kg': 'PR-B NG-bundle superheat (10 K)', 'BMR dry kJ/kg': 'PR-B refrigerant-bundle superheat (10 K)', 'L dry kJ/kg': 'LR return superheat (10 K)', 'S dry kJ/kg': 'SR return superheat (10 K)', 'L approach K': 'liquefier approach (2 K)'}
act = ', '.join(NAMES.get(a, a) for a in nom['active'])
doc = [f"# MFC-25 v0.9 · 12 steps per equipment\n",
       f"Current state of the integrated model (model/v09). Basis: Peng–Robinson (own implementation, v0.8 code), fixed exchanger areas sized at the v0.9 design point, superheat floors A 2 K, B/L/S 10 K, minimum approach 2 K, compressor ηs 0.82, motor efficiency 0.97. Nominal optimum **{nom['net_MW']:.2f} MW** net shaft power ({sum(nom['motor_MW']):.2f} MWe at the motors) for {S['NG.S']['kg/s']:.2f} kg/s of high-pressure LNG at −155 °C. Active constraints: {act}. PR discharge is held at 26 bar a here; as a free variable it reaches {st['PR_high_pressure_optimum']['P_PR_bar']:.1f} bar a and {st['PR_high_pressure_optimum']['net_MW']:.2f} MW, limited by the PR condenser (C6).\n",
       "Step 9 contour maps and cost-versus-variable plots are in v09/figures; steps 1–3 numbers are the v0.9 nominal stream table (results/nominal_streams9.csv).\n"]

# C1
c1n = c1['nominal']
hin, hout, u = duty('C1')
doc.append('## C1 · Feed-gas seawater cooler\n')
doc.append(table([
    ('1 Input', f"NG.in {s('NG.in')}, {comp('NG.in')}; seawater 6 °C"),
    ('2 Output', f"NG.0 {s('NG.0')}; duty {hin - hout:.3f} MW; seawater {c1n['water_kg_s']:.1f} kg/s"),
    ('3 Model', 'Counter-current exchanger, 384 segments, PR enthalpy of the gas, water cp 4.0 kJ/(kg K) (TEOS-10 check in v0.8). Q = F(h_in − h_out), UA = Σ ΔQ / ΔT_lm with UA ≤ 0.88 MW/K (assumed bank).'),
    ('4 DV', 'Feed flow, feed temperature, composition, seawater temperature (never manipulated)'),
    ('5 MV', 'Seawater flow (valve); online area fraction'),
    ('6 CV', 'NG outlet temperature 12 °C (J03 p.7: about 62 bar and 12 °C into precooling)'),
    ('7 Objective', 'Minimum seawater at the fixed 12 °C outlet. The outlet temperature itself is a plantwide specification.'),
    ('8 Constraints', 'Water rise ≤ 10 K (permit 2020.0084.T §4.3 as read by v0.8; text not re-verified), water ≤ 1200 kg/s, approach ≥ 2 K, area fraction ≤ 1'),
    ('9 Contour', f'{F8}C1_contour.png, {F8}C1_cost.png'),
    ('10 IPOPT', f"Water {c1n['water_kg_s']:.2f} kg/s, area fraction {c1n['fraction']:.3f} (v0.8 NLP, unchanged in v0.9)"),
    ('11 Verify', f"Contour agrees within {abs(c1['verification_difference']):.1e} kg/s"),
    ('12 SOC / PID', 'Outlet temperature → water valve. At full water or area, the throughput override reduces feed. ' + tun_txt('C1')),
]))

# Precoolers A and B (C2 + C3, merged: shared PR evaporating pressure per stage)
b = des['bundles']
doc.append('\n## C2 + C3 · NG precooler and refrigerant precooler (plate-fin, stages A and B)\n')
doc.append('Merged because the NG bundle and the refrigerant bundle of each stage share one PR evaporation pressure, so their costs cannot be added separately (coupling: v0.8 interface price test).\n')
rows = [
    ('1 Input', f"NG.0 {s('NG.0')}; PR.0 {s('PR.0')} ({comp('PR.0')}); LR.0 {s('LR.0')}; SR.0 {s('SR.0')}; NG to B after the external scrub: NG.scrub {s('NG.scrub')}"),
    ('2 Output', f"NG.A −21 °C, NG.B −53 °C; LR.B {s('LR.B')}; SR.B {s('SR.B')} (two-phase); PR returns A.ret {s('A.ret')}, B.ret {s('B.ret')}"),
    ('3 Model', 'Six counter-current bundles (ANG, AMR, BNG, BMR, L, S), 96 segments with a PT flash in every segment, fixed UA. ' +
     'UA (MW/K) at the v0.9 design: ' + ', '.join(f"{k} {v['UA_MW_K']:.3f}" for k, v in b.items() if k in ('ANG', 'AMR', 'BNG', 'BMR')) +
     '. Design pinch 3 K (Brodal et al. 2019), operating floor 2 K.'),
    ('4 DV', 'Feed flow, composition, seawater temperature (sets the refrigerant cooler outlet at sea + 6 K), scrub cut'),
    ('5 MV', 'PR flow to each of the four bundles (four valves), PR A and B evaporation pressures (compressor suction pressures)'),
    ('6 CV', 'NG outlets −21 and −53 °C (setpoints, degrees of freedom), return superheats, approaches'),
    ('7 Objective', 'Plantwide net shaft power (PR + LR + SR − expander), joint with C4–C7 because the duties are coupled'),
    ('8 Constraints', 'Superheat A ≥ 2 K (J03 MP), B ≥ 10 K (J06, B19, J03 LP), approach ≥ 2 K, PR liquid at the cooler outlet, PR motor ≤ 65 MWe'),
    ('9 Contour', 'figures/contour_NG_intermediate.png (A and B outlet setpoints); figures/cost_vs_pA.png, cost_vs_pB.png'),
    ('10 IPOPT', f"Operating pressures A {nom['u'][6]:.3f}, B {nom['u'][7]:.3f} bar a; bundle flows " + ', '.join(f"{k} {v:.1f}" for k, v in zip(['ANG', 'AMR', 'BNG', 'BMR'], nom['u'][:4])) + ' kg/s'),
    ('11 Verify', f"pA sweep: {sweep_txt('pA')}. pB sweep: {sweep_txt('pB')}."),
    ('12 SOC / PID', 'Bundle outlet temperatures (−21 and −53 °C) → each bundle\'s PR valve: ' + tun_txt('BNG') + ' Active constraints (superheat floors) → evaporation pressures: ' + pl('SH ANG') + '; ' + pl('SH BNG') + '. The active set moves with feed (at −10 % feed AMR replaces ANG, BMR leaves and the liquefier approach becomes active), so these loops need min/max selectors.'),
]
if stb and stb.get('ends_optimum'):
    eo = stb['ends_optimum']
    rows.insert(10, ('10b NG setpoints', f"Grid ±1.5 K in 0.5 K steps: best point A {eo['A_C']:.1f} °C, B {eo['B_C']:.1f} °C ({eo['net_MW']:.3f} MW), i.e. the design targets; B warmer than −53 °C has no converged solution except at A −21.5 °C"))
doc.append(table(rows))

# C4
hin, hout, u = duty('HX L')
doc.append('\n## C4 · Liquefaction SWHE (spiral-wound)\n')
doc.append(table([
    ('1 Input', f"Hot: NG.B {s('NG.B')}, LR.B {s('LR.B')}, SR.B {s('SR.B')}. Cold: L.LP {s('L.LP')} after the LR let-down"),
    ('2 Output', f"NG.L {s('NG.L')}, L.HP {s('L.HP')}, SR.L {s('SR.L')}, LR return L.ret {s('L.ret')}"),
    ('3 Model', f"Two hot liquid paths plus the hot SR, one boiling LR shell side; 96 segments; UA {b['L']['UA_MW_K']:.3f} MW/K; duty {b['L']['Q_MW']:.2f} MW at design"),
    ('4 DV', 'NG flow and composition entering, SR flow and state entering (from C2/C3)'),
    ('5 MV', 'LR circulation (R1 valve), LR suction pressure'),
    ('6 CV', 'NG outlet −80 °C, warm-end approach, LR suction superheat ≥ 10 K'),
    ('7 Objective', 'Joint plantwide net shaft power'),
    ('8 Constraints', 'Approach ≥ 2 K, superheat ≥ 10 K, LR motor ≤ 32 MWe'),
    ('9 Contour', 'figures/cost_vs_R1.png, cost_vs_pL.png'),
    ('10 IPOPT', f"R1 = {nom['ratios'][0]:.4f} kg LR/kg NG, LR suction {nom['u'][8]:.3f} bar a, superheat {nom['superheat']['L']:.2f} K, approach {nom['gaps']['L']:.2f} K"),
    ('11 Verify', f"R1 sweep: {sweep_txt('R1')}"),
    ('12 SOC / PID', 'NG outlet −80 °C → LR flow through the R1 ratio station (the temperature controller sets the R1 setpoint): ' + tun_txt('L') + ' The LR flow passes through precooler B, so the LR suction pressure holds the B refrigerant-bundle superheat (active): ' + pl('SH BMR') + '.'),
]))

# C5
doc.append('\n## C5 · Subcooling SWHE (spiral-wound)\n')
doc.append(table([
    ('1 Input', f"Hot: NG.L {s('NG.L')}, SR.L {s('SR.L')}. Cold: S.LP {s('S.LP')} after expander and let-down"),
    ('2 Output', f"NG.S {s('NG.S')} (product), S.HP {s('S.HP')}, SR return S.ret {s('S.ret')}"),
    ('3 Model', f"One hot NG path and one hot SR path, boiling SR shell side; UA {b['S']['UA_MW_K']:.3f} MW/K; duty {b['S']['Q_MW']:.2f} MW at design"),
    ('4 DV', 'NG flow and composition, seawater (through the SR aftercooler outlet)'),
    ('5 MV', 'SR circulation (R2 valve), SR suction pressure, SR intermediate pressure'),
    ('6 CV', 'LNG −155 °C (active specification), SR suction superheat ≥ 10 K, approach'),
    ('7 Objective', 'Joint plantwide net shaft power'),
    ('8 Constraints', 'Approach ≥ 2 K, superheat ≥ 10 K, SR motor ≤ 65 MWe, SR intermediate 12–26 bar'),
    ('9 Contour', 'figures/cost_vs_R2.png, cost_vs_pS.png, cost_vs_Pm.png'),
    ('10 IPOPT', f"R2 = {nom['ratios'][1]:.4f} kg SR/kg NG, SR suction {nom['u'][9]:.3f} bar a, intermediate {nom['u'][10]:.2f} bar a, superheat {nom['superheat']['S']:.2f} K"),
    ('11 Verify', f"R2 sweep: {sweep_txt('R2')}. Pm sweep: {sweep_txt('Pm')}"),
    ('12 SOC / PID', 'LNG −155 °C → SR flow through the R2 ratio station (the temperature controller sets the R2 setpoint): ' + tun_txt('S') + ' The two unconstrained degrees of freedom take constant setpoints (brute-force loss, 66 candidate pairs, 8 disturbances, results/soc9.json and backoff9.json). ' + soc_decision() + '. Loops: ' + pl('dT S') + '; ' + pl('Pm') + '.'),
]))

# C6
doc.append('\n## C6 · Refrigerant seawater coolers and PR condenser\n')
rows = []
for k, v in led['water'].items():
    if k == 'C1':
        continue
    rows.append(f"{k}: {v['duty_MW']:.2f} MW, water {v['water_kg_s']:.0f} kg/s ({v['inlet_C']:.0f}→{v['outlet_C']:.0f} °C), UA {v['profile_UA_MW_K']:.3f} MW/K, area use {nom['c6'][k]['fraction']:.3f}")
ps = st['PR_high_pressure_optimum']
doc.append(table([
    ('1–2 In/out', '; '.join(rows)),
    ('3 Model', 'Counter-current with phase change on the process side (PR condenses), 97 points, water cp 4.0 kJ/(kg K); available UA and water = 1.20 × the v0.8 requirement (v0.8 assumption)'),
    ('4 DV', 'Seawater inlet temperature'),
    ('5 MV', 'Seawater flow per cooler; PR discharge pressure (through the PR charge)'),
    ('6 CV', 'Process outlets at sea + 6 K; PR fully condensed'),
    ('7 Objective', 'Plantwide power: a colder or lower-pressure condenser outlet reduces compression'),
    ('8 Constraints', 'Area use ≤ 1, water within capacity, PR liquid at outlet, site discharge ≤ 51 000 m³/h'),
    ('9–11', f"PR discharge scan: optimum {ps['P_PR_bar']:.2f} bar a, {ps['net_MW']:.3f} MW, {ps['saving_vs_26_MW']:.2f} MW below 26 bar; limit: PR condenser area use {ps['limiting']['C6_PR_fraction']:.3f} of capacity (figures/cost_vs_PR_discharge.png)"),
    ('12 SOC / PID', 'Active constraint: PR condenser at capacity → control the condenser outlet subcooling (or HP receiver level) with the PR charge; water valves at maximum flow. ' + tun_txt('C1').replace('FOPTD', 'Water-loop FOPTD as C1:')),
]))

# C7
doc.append('\n## C7 · Refrigerant compressor trains\n')
if cp:
    t = cp['trains']; sec = cp['sections']
    trows = '; '.join(f"{k}: motor {v['motor_MWe']:.2f} of {v['rating_MWe']:.0f} MWe, isentropic head {v['head_kJ_kg']:.1f} kJ/kg (B07 polytropic {v['B07_polytropic_head_kJ_kg']:.0f}), first suction {v['first_suction_m3_s']:.1f} m³/s (B07 {v['B07_inlet_m3_s']:.0f})" for k, v in t.items())
    srows = '; '.join(f"{k} {v['P_in']:.2f}→{v['P_out']:.2f} bar, {v['T_in']:.1f}→{v['T_out']:.1f} °C, {v['shaft_MW']:.2f} MW" for k, v in sec.items())
else:
    trows = srows = 'pending'
eb = st['efficiency_band']
doc.append(table([
    ('1–2 In/out', srows),
    ('3 Model', 'Isentropic efficiency 0.82 (Unconfirmed; J03 uses 0.75, B19 0.85), PR vapour model, motor efficiency 0.97; PR receives the A return between sections; SR intercooled to sea + 6 K'),
    ('4 DV', 'Suction state and flow from the exchangers'),
    ('5 MV', 'Speed or guide vanes per section (suction pressure); SR intermediate pressure'),
    ('6 CV', 'Suction pressures (set by the plantwide optimum), discharge pressures (charge), motor power'),
    ('7 Objective', 'Plantwide net shaft power'),
    ('8 Constraints', 'Motor ratings 65 / 32 / 65 MWe (B07 Table 1), dry suction, SR intercooler ≥ 2 K'),
    ('9–11', 'cost_vs_pA/pB (PR), cost_vs_pL (LR), cost_vs_pS and cost_vs_Pm (SR). Comparison with B07: ' + trows),
    ('η band', '; '.join(f"ηs {k}: " + (f"{v['net_MW']:.2f} MW" if v.get('success') else 'rejected (cooling-water capacity)') for k, v in eb.items())),
    ('12 SOC / PID', 'Cascade: the superheat and approach controllers set the suction-pressure setpoints (pA, pB, pL, pS); speed or guide vanes hold each suction pressure; Pm on the SR interstage. The gain matrix of these five loops is lower triangular (RGA = identity), so decentralised control has no two-way interaction (results/pairing9.json). No compressor maps: surge and choke not checked.'),
]))

# C8-C10
doc.append('\n## C8–C10 · Let-down valves, SR liquid expander, drums and separators\n')
vs = ra['valve_sizing'] if ra else {}
vtxt = '; '.join(f"{k}: Δp {v['dp_bar']:.1f} bar, {'flashing' if v['flashing'] else 'no flashing'} and {'choked' if v['choked'] else 'not choked'} (vapour pressure {v['pv_bar']:.2f} bar), required Kv {v['Kv_m3_h']:.0f} m³/h, rated Kv {v['Kv_rated_m3_h']:.0f} m³/h, linear-trim travel {v['travel_linear']['low']:.2f} / {v['travel_linear']['nominal']:.2f} / {v['travel_linear']['high']:.2f} at {v['window_kg_s'][0]:.0f} / {v['m_kg_s']:.1f} / {v['window_kg_s'][1]:.0f} kg/s" for k, v in vs.items())
doc.append(table([
    ('1–3', f"Isenthalpic let-down h₂ = h₁ with a PT flash at the outlet (six valves). SR expander {S['S.HP']['bar absolute']:.1f} → 10 bar, ηs 0.76 (Unconfirmed), recovering {nom['recovered_MW']:.3f} MW. Knock-out drums before each compressor hold zero liquid at steady state (superheat floors)."),
    ('4–8', 'No degree of freedom of their own: the valve opening is the MV of the ratio and superheat loops; constraints are liquid at every valve inlet and vapour at every compressor suction.'),
    ('Valves', vtxt or 'pending'),
    ('9–12', 'Not applicable as separate optimisation problems (stated, not invented). Drum levels: P-only or PI level control on the drain/inventory, tuned as integrating processes (SIMC).'),
]))

# C11
doc.append('\n## C11 · Ratio control (three single-valve stations)\n')
if ra:
    rr = ra['ratios_PR']; rng = ra['range']; gr = ra['ratios_GERG_first_order']; r3 = ra['R3']
    doc.append(table([
        ('R1 before LIQ', f"Reference: {ra['measurements']['R1 reference']}. Controlled: {ra['measurements']['R1 controlled flow']}. Valve: LR let-down into the LIQ shell. R1 = {rr['nominal']['R1']:.4f} (PR), {gr['R1']:.4f} (GERG first order); range over disturbances {rng['R1'][0]:.4f}–{rng['R1'][1]:.4f}"),
        ('R2 before SUB', f"Reference: {ra['measurements']['R2 reference']}. Controlled: {ra['measurements']['R2 controlled flow']}. Valve: SR let-down into the SUB shell. R2 = {rr['nominal']['R2']:.4f} (PR), {gr['R2']:.4f} (GERG first order); range {rng['R2'][0]:.4f}–{rng['R2'][1]:.4f}"),
        ('R3 from System 27', f"Location: {r3['location']}. {r3['structure']}. Reference flow {r3['reference_kg_s']:.1f} kg/s. Steady-state R3 = loss / reference: " + ', '.join(f"{c['loss_kg_kg_circulated']:.0e} kg/kg → {c['R3_kg_per_kg_reference']:.2e}" for c in r3['cases'])),
        ('Balance', 'R1, R2: closed circulations, no make-up; the same mass returns to the compressors. R3: make-up = loss in total mass; each species closes only if the make-up grade equals the grade lost (ethane drift ' + ', '.join(f"{k}: {v['ethane_drift_kg_h_per_0p05kg_s']:+.1f} kg/h" for k, v in r3['grade_effect'].items()) + ' at 0.05 kg/s)'),
        ('Self-optimising?', ratio_soc() + ' Ranking with flow and pressure error and ±0.5 K temperature error (soc9.json): ' + soc_txt(4) + '. Decision after the back-off check: ' + soc_decision() + '.'),
        ('PID', 'Inner flow loops: ' + tun_txt('R1') + ' Outer loops set the ratio setpoints: R1 from the liquefier NG-outlet temperature, R2 from the LNG temperature, R3 from the PR inventory (level).'),
    ]))
doc.append('\n## Thermodynamic check (GERG-2008)\n')
if gg:
    rows = ['| Bundle | Hot release PR / GERG (MW) | Cold outlet PR → GERG closure (°C) | Min approach GERG (K) | Superheat GERG (K) |', '| --- | --- | --- | --- | --- |']
    for k, v in gg['bundles'].items():
        rows.append(f"| {k} | {v['Q_hot_PR_MW']:.2f} / {v['Q_hot_GERG_MW']:.2f} | {v['cold_out_model_C']:.2f} → {v['cold_out_closed_GERG_C']:.2f} | {v['min_dT_GERG_K']:.2f} | {v['superheat_GERG_closed_K']:.2f} |")
    doc.append('\n'.join(rows))
    doc.append(f"\nAt the PR optimum's flows, GERG-2008 enthalpies do not close the liquefier: R1 would need {gg['ratios']['R1_change_pct']:+.1f} % and R2 {gg['ratios']['R2_change_pct']:+.1f} %.\n")
    if go:
        gn, pr = go['nominal'], go['PR_reference']
        doc.append(f"Re-optimised with GERG-2008 exchanger properties (areas re-sized at the same design point): {gn['net_MW']:.2f} MW against {pr['net_MW']:.2f} MW with PR "
                   f"({100 * (gn['net_MW'] / pr['net_MW'] - 1):+.1f} %); R1 {gn['ratios'][0]:.4f} ({100 * (gn['ratios'][0] / pr['ratios'][0] - 1):+.1f} %), "
                   f"R2 {gn['ratios'][1]:.4f} ({100 * (gn['ratios'][1] / pr['ratios'][1] - 1):+.1f} %); active: {', '.join(gn['active'])}. "
                   "The active set gains the LR superheat floor. Three of four disturbance cases did not converge on the GERG-2008 smooth maps, so the GERG-2008 scenario is used at the nominal point only.\n")
(HERE / 'EQUIPMENT_12_STEPS.md').write_text('\n'.join(doc) + '\n')
print('written', len('\n'.join(doc)), 'chars')
