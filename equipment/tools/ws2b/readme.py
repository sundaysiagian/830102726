#!/usr/bin/env python3
"""README.md of each compressor casing (equipment 13-17) from its results/steps.json.

    python3 -I equipment/tools/ws2b/readme.py PR1 PR2 LR SR1 SR2
"""
import sys, json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from steps import UNIT, ROOT
from notes import notes, COMMON_ROWS

K0 = 273.15


def f(x, d=2):
    if x is None: return '—'
    if isinstance(x, str): return x
    s = f'{x:,.{d}f}'
    return s.lstrip('-') if not s.strip('-0.,') else s


def table(head, rows):
    s = '| ' + ' | '.join(head) + ' |\n|' + '|'.join('---' for _ in head) + '|\n'
    for r in rows: s += '| ' + ' | '.join(str(c) for c in r) + ' |\n'
    return s + '\n'


def zs(z):
    return ' / '.join(f'{v:.4f}' for v in z)


def write(k):
    U = UNIT[k]
    d = ROOT / 'equipment' / U['folder']
    R = json.loads((d / 'results' / 'steps.json').read_text())
    N = notes(k, R)
    b = R['base']; m = b['model']; v = b['v10']
    s = f"# Equipment {U['folder'][:2]} · {U['tag']} · {R['name']}\n\n"
    s += N['intro'] + '\n\n'
    s += ("Files: `code/run.py` (runs the steps for this casing), shared code in `equipment/tools/ws2b/` (`comp.py` casing model, "
          "map and unit NLP; `v10runs.py` plant runs on model v10; `steps.py` the twelve steps; `readme.py` this page), "
          "`results/steps.json` (every number below), `results/fig_step9.png` (steps 9–11). Plant runs: "
          "`equipment/tools/ws2b/runs/*.json`. Basis: model v10 mode I, corrected base (`model/v10/results/mode_I_released.json`, "
          "J* = 18,219.95 USD/h, W = 139.519 MW), Peng–Robinson, stream map `equipment/00-plant-map/stream_map.json`.\n\n")
    # step 1-2
    s += '## 1. Inputs\n\n'
    rows = [[x['id'], x['name'], x['from_'], f(x['T_C']), f(x['P_bar'], 3), f(x['F_mol_s'], 1), f(x['m_kg_s'], 1), x['phase'],
             f(x.get('Q_m3_s'), 2), zs(x['z'])] for x in R['step1_inputs']]
    s += table(['Stream', 'Name', 'From', 'T (°C)', 'P (bar a)', 'F (mol/s)', 'm (kg/s)', 'Phase', 'Q (m³/s)', 'z N2/C1/C2/C3'], rows)
    if R.get('step1_mix'):
        x = R['step1_mix']
        s += (f"Mixing point inside the casing (side inlet): {x['id']} {f(x['T_C'])} °C, {f(x['P_bar'], 3)} bar a, {f(x['F_mol_s'], 1)} mol/s, "
              f"{f(x['Q_m3_s'], 2)} m³/s, vapour. Energy balance F₃₈h₃₈ = F₃₇h₃₇ + F₃₆h₃₆ (v10 `PR.mixbal`).\n\n")
    sh = v.get('superheat')
    s += (f"Suction state: vapour, superheat {f(sh)} K above the dew point at {f(v['P1'], 3)} bar a "
          f"({'dew point ' + f(b['dew_point_C']) + ' °C' if b['dew_point_C'] is not None else 'after the intercooler at the seawater-cooled temperature'}).\n\n")
    s += '## 2. Outputs\n\n'
    rows = [[x['id'], x['name'], x['to'], f(x['T_C']), f(x['P_bar'], 3), f(x['F_mol_s'], 1), f(x['m_kg_s'], 1), x['phase'], f(x.get('Q_m3_s'), 2)]
            for x in R['step2_outputs']]
    s += table(['Stream', 'Name', 'To', 'T (°C)', 'P (bar a)', 'F (mol/s)', 'm (kg/s)', 'Phase', 'Q (m³/s)'], rows)
    c = b['closure']
    s += (f"Closure on the stream map: mass {c['mass_kg_s']:.1e} kg/s; energy (F h out − Σ F h in − W) {c['energy_MW'] * 1000:.3f} kW. "
          f"Shaft power {f(v['W'], 3)} MW, motor electric power {f(m['Pe_MWe'], 3)} MWe at η_motor 0.97 [ASUMSI].\n\n")
    # step 3
    S3 = R['step3']
    mp = S3['map']
    s += '## 3. Model\n\n'
    s += ("Isentropic compression with a constant isentropic efficiency, Peng–Robinson (same equations as v10, `optim/mfc/mfc.py` `comp`):\n\n"
          "- s(T₂ₛ, P₂, z) = s(T₁, P₁, z); h₂ = h₁ + (h₂ₛ − h₁)/ηₛ; W = F (h₂ − h₁); P_e = W / 0.97 [ASUMSI];\n"
          "- suction volume Q₁ = F Z₁ R T₁ / P₁; polytropic head (Schultz 1962, correction factor 1) n = ln(P₂/P₁)/ln(v₁/v₂), "
          "H_p = n/(n−1)(P₂v₂ − P₁v₁)/M;\n"
          "- cost of electricity CE = 130.59 USD/h per MW shaft (plant.costs: fuel 9 USD/MMBtu [ASUMSI], CO₂ 86.69 EUR/t × 1.10, η_GT 0.42 NTNU TEP10 slides, η_motor 0.97 [ASUMSI]).\n\n")
    s += table(['Quantity', 'This casing', 'v10 / source'], [
        ['Shaft power W (MW)', f(m['W_MW'], 4), f(v['W'], 4) + ' (v10); model − v10 = ' + f(S3['W_model_minus_v10_kW'], 3) + ' kW'],
        ['Discharge T₂ (°C)', f(m['T2'] - K0, 2), f(v['T2'] - K0, 2) + ' (v10)'],
        ['Pressure ratio', f(m['ratio'], 3), '—'],
        ['Suction volume Q₁ (m³/s)', f(m['Q1_m3_s'], 2), N['Q_ref']],
        ['Polytropic head H_p (kJ/kg)', f(m['Hp_kJ_kg'], 1), N['H_ref']],
        ['Polytropic efficiency (from ηₛ 0.82)', f(m['eta_p'], 3), '—'],
        ['Mass flow (kg/s)', f(m['m_kg_s'], 1), '—'],
    ])
    s += 'Efficiency sensitivity at the base inlet and pressures (casing alone):\n\n'
    s += table(['ηₛ', 'W (MW)', 'P_e (MWe)', 'T₂ (°C)', 'Cost (USD/h)'],
               [[e, f(x['W_MW'], 3), f(x['Pe_MWe'], 3), f(x['T2_C'], 2), f(x['cost_USD_h'], 1)] for e, x in S3['eta_unit'].items()])
    s += N['eta_plant'] + '\n\n'
    s += (f"Compressor map **[ASUMSI]** (no Snøhvit map is public): constant-speed curve H/(H_d n²) = 1 + 0.35(1 − q) − 0.55(1 − q)², "
          f"q = (Q₁/Q_d)/n, n = N/N_d; surge at q = 0.70, stonewall at q = 1.30, surge control line at 10 % margin, speed 3,300–3,800 rpm "
          f"(SATE 2007 normal operating speed). Anchors: Q_d = {f(mp['Qd_m3_s'], 2)} m³/s ({N['Qd_src']}); the v10 point at "
          f"3,600 rpm gives H_d = {f(mp['Hd_kJ_kg'], 1)} kJ/kg. On this map the v10 point sits at q = {f(m['q'], 3)}, surge margin "
          f"{f(100 * m['surge_margin'], 1)} %, stonewall margin {f(100 * m['choke_margin'], 1)} %. The map sets speed, surge and stonewall; "
          "ηₛ stays at the v10 value along it.\n\n")
    # step 4
    s += '## 4. Disturbances\n\n'
    s += ("Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C; feed flow ±5 / ±10 %), every operating variable of the plant "
          "re-optimised (v10, valid = site flash agrees):\n\n")
    D = R['step4']['plant']
    rows = []
    for tag in ('nominal', 'Tsw9', 'Tsw15', 'feed-5', 'feed+5', 'feed-10', 'feed+10'):
        x = D.get(tag)
        if not x: continue
        if not x.get('valid') and 'P1' not in x: rows.append([tag, 'no valid optimum'] + [''] * 9); continue
        rows.append([tag + ('' if x.get('valid') else ' (not valid)'), f(x['J'], 1), f(x['P1'], 3), f(x['P2'], 3), f(x['F'], 0), f(x['T1_C'], 2),
                     f(x['W_MW'], 3), f(x['N_rpm'], 0), f(100 * x['surge_margin'], 1), f(100 * x['motor_load'], 1),
                     ', '.join(a for a in (x.get('active') or []) if 'motor' in a or a.startswith('sr.Ph')) or '—'])
    s += table(['Case', 'J* (USD/h)', 'P₁ (bar)', 'P₂ (bar)', 'F (mol/s)', 'T₁ (°C)', 'W (MW)', 'N (rpm)', 'Surge margin (%)',
                'Motor load (% of limit)', 'Machine limits active'], rows)
    S = R['step4']['suction']
    s += 'Suction-condition disturbances on the casing alone (flow and discharge pressure held):\n\n'
    s += table(['Case', 'ΔW (kW)', 'T₂ (°C)', 'Q₁ (m³/s)', 'N (rpm)', 'Surge margin (%)'],
               [[t, f(x['dW_kW'], 1), f(x['T2_C'], 2), f(x['Q1'], 2), f(x['N_rpm'], 0), f(100 * x['surge_margin'], 1)] for t, x in S.items()])
    s += N['dist'] + '\n\n'
    # step 5-6
    S5 = R['step5']
    s += '## 5. Manipulated variable\n\n'
    s += (f"{S5['MV']}. At the base: {f(S5['N_rpm'], 0)} rpm; at fixed suction state and discharge pressure, +1 % speed passes "
          f"{f(S5['dF_dn_mol_s_per_pct'], 1)} mol/s more and takes {f(S5['dW_dn_MW_per_pct'], 3)} MW more shaft power (map). "
          + N['mv'] + '\n\n')
    S6 = R['step6']
    s += '## 6. Controlled variables\n\n'
    s += table(['Candidate CV', 'Value at the base'], [
        ['Suction pressure P₁ (bar a)', f(S6['suction_pressure_bar'], 3)], ['Discharge pressure P₂ (bar a)', f(S6['discharge_pressure_bar'], 3)],
        ['Flow F (mol/s)', f(S6['flow_mol_s'], 1)], ['Suction volume Q₁ (m³/s)', f(S6['Q1_m3_s'], 2)],
        ['Surge margin (%) [ASUMSI map]', f(100 * S6['surge_margin'], 1)], ['Speed (rpm) [ASUMSI map]', f(S6['speed_rpm'], 0)],
        ['Shaft power (MW)', f(S6['shaft_power_MW'], 3)], ['Discharge temperature (°C)', f(S6['discharge_T_C'], 2)]])
    s += N['cv'] + '\n\n'
    # step 7
    s += '## 7. Objective\n\n'
    s += ("J_unit(P₂) = CE · W(P₂; inlet) + price(P₂). The price of an interface variable x is read from v10: x is held at x* + kδ, "
          "every other operating variable of the plant is re-optimised (as `optim/mfc/lossmap.py`), and the cost of the rest of the plant "
          "J_rest = J* − CE · W_casing is fitted with a quadratic through the points with |k| ≤ 2 (at least 3 points). Slope = local price; "
          "curvature = how fast it changes.\n\n")
    rows = []
    for role, p in R['step7']['prices'].items():
        if 'rest_fit' not in p: rows.append([role, p['var'], 'too few valid points', '', '', '', '']); continue
        rows.append([role, p['var'], f(p['delta'], 4), f"{p['n_valid']}/{p['n_total']}" + (' (one side)' if p.get('one_sided') else ''),
                     f(p['J_fit']['slope'], 2) + ' / ' + f(p['J_fit']['curv'], 1), f(p['rest_fit']['slope'], 2) + ' / ' + f(p['rest_fit']['curv'], 1),
                     f(p['W_fit']['slope'], 4)])
    s += table(['Role', 'Variable', 'Step δ', 'Valid points', 'Plant J*: slope / curvature', 'Rest of plant: slope / curvature', 'dW_casing/dx (MW)'], rows)
    s += 'Units: USD/h per bar (per mol/s for flows) and per bar² (per (mol/s)²).\n\n' + N['obj'] + '\n\n'
    # step 8
    C8 = R['step8']
    s += '## 8. Constraints\n\n'
    rows = [['Motor ' + U['motor'] + ' (shaft rating, IEC 60034-1 §5.5.3)' + (f", shared with {C8['motor']['shared_with']}" if C8['motor']['shared_with'] else ''),
             f(C8['motor']['value_MW'], 3) + ' MW', f(C8['motor']['limit_MW'], 0) + ' MW', f(C8['motor']['margin_MW'], 3) + ' MW', N['motor_act']],
            ['Surge margin [ASUMSI]', f(100 * C8['surge']['value'], 1) + ' %', '≥ 10 %', f(100 * (C8['surge']['value'] - 0.1), 1) + ' points', 'no'],
            ['Stonewall q ≤ 1.30 [ASUMSI]', f(C8['choke']['q'], 3), '1.30', f(1.3 - C8['choke']['q'], 3), 'no'],
            ['Speed (rpm)', f(C8['speed']['value'], 0), '3,300–3,800', '—', 'no'],
            ['Discharge temperature [ASUMSI]', f(C8['discharge_T']['value_C'], 1) + ' °C', '≤ 150 °C', f(C8['discharge_T']['limit_C'] - C8['discharge_T']['value_C'], 1) + ' K', 'no'],
            ['Suction superheat', f(C8['superheat']['value_K'], 2) + ' K' if C8['superheat']['value_K'] is not None else 'seawater-cooled inlet',
             '≥ 10 K', '—', N['sh_act']]]
    if 'SR_discharge' in C8: rows.append(['SR discharge pressure', f(C8['SR_discharge']['value_bar'], 3) + ' bar a', '≤ 60 bar a', '0', N.get('p60_act', 'yes')])
    s += table(['Constraint', 'Value', 'Limit', 'Margin', 'Active in the plant (shadow price)'], rows)
    s += N['cons'] + '\n\n'
    # steps 9-11
    T = R.get('step9_11')
    s += '## 9. Contour and cost curve\n\n![steps 9-11](results/fig_step9.png)\n\n'
    if T:
        s += (f"Left: unit cost on the casing's own DOF (P₂, equivalently speed) over {f(T['range'][0], 3)}–{f(T['range'][1], 3)} bar a, "
              "the range of the v10 points behind the price; circles: plant J*(P₂) from v10; lines where a constraint crosses. "
              "Right: unit cost over P₂ and the loop flow (inlet following P₂ as in v10), with every constraint line that falls in the window "
              "(motor, surge control line, stonewall, speed limits, 150 °C) and the unit optimum for each flow.\n\n")
        s += '## 10. Optimum (IPOPT)\n\n'
        rows = []
        for nm, x in T['results'].items():
            bb = x['best']
            if not bb: rows.append([nm, 'failed'] + [''] * 6); continue
            rows.append([nm.replace('_', ' '), f(bb['P2'], 4), f(bb['W_MW'], 3), f(bb['N_rpm'], 0), f(100 * bb['surge_margin'], 1),
                         ', '.join(bb['active']) or 'none', f(x.get('plant_cost_of_unit_optimum_USD_h'), 2)])
        s += table(['Unit problem', 'P₂* (bar a)', 'W (MW)', 'N (rpm)', 'Surge margin (%)', 'Active', 'Plant cost of this P₂ (USD/h, v10 fit)'], rows)
        s += N['opt'] + '\n\n'
        s += '## 11. Verification\n\n'
        rows = []
        for nm, x in T['results'].items():
            g = x['grid_best']
            rows.append([nm.replace('_', ' '), f(g['P2'], 4) if g else '—', f(x['grid_step'], 4), f(x['agree_bar'], 4),
                         f"{sum(1 for r in x['starts'] if r.get('status') in ('Solve_Succeeded', 'Solved_To_Acceptable_Level'))}/{len(x['starts'])}",
                         f(max(r['P2'] for r in x['starts'] if 'P2' in r) - min(r['P2'] for r in x['starts'] if 'P2' in r), 5)])
        s += table(['Unit problem', 'Grid best P₂ (bar a)', 'Grid step (bar)', '|IPOPT − grid| (bar)', 'Starts converged', 'Spread of the optima (bar)'], rows)
        s += N['verify'] + '\n\n'
    # step 12
    S12 = R['step12']
    s += '## 12. Self-optimising control\n\n'
    s += ("Each candidate CV of the casing is held at its nominal value, shifted by its measurement error (benchmark noise: flow 1 %, "
          "temperature 1 K, low-side pressure 0.2 bar, high-side pressure 1 bar, shaft power 1 % [ASUMSI]), while every other operating "
          "variable of the plant is re-optimised, for the nominal case and four disturbances (seawater 3 and 9 °C, feed ±10 %); "
          "loss = J − J*(d). Every point is checked with the site flash; a point counts only if IPOPT converged to its full tolerance and "
          "the LNG is at −155 °C (a colder LNG is never optimal, so such a point is a poor local solution). Units of the CVs: temperatures "
          "in K, pressures bar a, flows mol/s, powers MW shaft; R:x = flow x divided by the feed flow.\n\n")
    rows = []
    for c_ in S12['candidates']:
        pcw = c_.get('per_case_worst', {})
        rows.append([c_['cv'], f(c_['c0'], 3), f(c_['sigma'], 3), f"{c_['n_valid']}/{c_['n_total']}", f(c_['worst_noise_free'], 2), f(c_['worst'], 2),
                     ' / '.join(f(pcw.get(t), 1) for t in ('nominal', 'Tsw9', 'Tsw15', 'feed-10', 'feed+10')), f(c_['mean'], 2),
                     ', '.join(c_['invalid'][:4]) + (' …' if len(c_['invalid']) > 4 else '') if c_['invalid'] else '—'])
    s += table(['CV', 'Setpoint', 'Noise', 'Valid points', 'Worst loss, no noise (USD/h)', 'Worst loss with noise (USD/h)',
                'Worst per case: nominal / sw 3 °C / sw 9 °C / feed −10 % / feed +10 %', 'Mean (USD/h)', 'Not valid'], rows)
    bos = [c_ for c_ in S12['candidates'] if c_.get('backoff')]
    if bos:
        s += ('CVs at a plant limit (one noise side infeasible in every case; the setpoint is backed off by one noise step, the loss '
              'with noise is extrapolated linearly to two steps from the limit):\n\n')
        s += table(['CV', 'Limit side', 'Worst loss at the backed-off setpoint (USD/h)', 'Worst with noise, extrapolated (USD/h)'],
                   [[c_['cv'], c_['backoff']['limit_side'], f(c_['backoff']['worst_at_backoff'], 2), f(c_['backoff']['worst_with_noise_extrapolated'], 2)] for c_ in bos])
    s += N['soc'] + '\n\n'
    L = S12['loops']
    sp = L['speed_suction_pressure']
    s += '**Control loops and tuning** (FOPTD models, SIMC τ_c = θ against Ziegler–Nichols; `equipment/tools/tuning.py`):\n\n'
    rows = []
    for nm, lab in (('speed_suction_pressure', 'Speed → suction pressure (bar per % speed)'), ('anti_surge', 'Anti-surge: recycle valve → suction flow'),
                    ('power_limiter', 'Motor power limiter: speed setpoint → shaft power (MW per % speed)')):
        x = L[nm]
        rows.append([lab, f(x['k'], 4), f(x['tau_s'], 2), f(x['theta_s'], 2), f(x['SIMC']['Kc'], 3) + ' / ' + f(x['SIMC']['tauI'], 2),
                     f(x['SIMC']['Ms'], 2), f(x['ZN']['Kc'], 3) + ' / ' + f(x['ZN']['tauI'], 2), f(x['ZN']['Ms'], 2)])
    s += table(['Loop', 'k', 'τ (s)', 'θ (s)', 'SIMC K_c / τ_I (s)', 'SIMC M_s', 'ZN K_c / τ_I (s)', 'ZN M_s'], rows)
    s += (f"Suction model: C dP₁/dt = F_in − F_c(N, P₁, P₂), C = V/(Z R T₁) = {f(sp['C_mol_per_bar'], 0)} mol/bar for V = {f(sp['V_s_m3'], 0)} m³ "
          f"[ASUMSI: suction drum, header and vapour space]; ∂F_c/∂P₁ = {f(sp['dFc_dP1'], 0)} mol/s per bar at fixed speed (map) gives "
          f"τ = {f(sp['tau_s'], 2)} s; F_in held (no evaporator self-regulation, the conservative case); delay 1.0 s drive speed loop + 0.5 s "
          "transmitter [ASUMSI]. Anti-surge: recycle valve gain 1, τ 1.0 s, θ 0.3 s [ASUMSI]. Power limiter: τ 2.0 s, θ 0.5 s [ASUMSI].\n\n")
    s += N['loops'] + '\n\n'
    # motor
    mi = U['mi']
    s += f"## Motor {U['motor']}\n\n"
    s += N['motor'] + '\n\n'
    rows = []
    for tag in ('nominal', 'Tsw9', 'Tsw15', 'feed-5', 'feed+5', 'feed-10', 'feed+10'):
        x = R['step4']['plant'].get(tag)
        if not x or 'motors_MWe' not in x or x.get('motors_MWe') is None: continue
        pe = x['motors_MWe'][mi]
        rows.append([tag, f(pe * 0.97, 3), f(pe, 3), f(100 * x['motor_load'], 1)])
    s += table(['Case', 'Shaft load (MW)', 'Electric (MWe)', '% of limit'], rows)
    # summary
    s += '## Summary of numbers and their status\n\n'
    s += 'Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).\n\n'
    rows = [[i + 1] + r for i, r in enumerate(N['rows'](R) + COMMON_ROWS(R, k))]
    s += table(['No', 'Quantity', 'Value', 'Status', 'Source'], rows)
    (d / 'README.md').write_text(s)
    print('wrote', d / 'README.md')


if __name__ == '__main__':
    for k in sys.argv[1:]:
        write(k)
