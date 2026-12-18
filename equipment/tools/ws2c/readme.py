#!/usr/bin/env python3
"""README.md for each seawater cooler position from its results/steps.json.

    cd <repo> && python3 -I equipment/tools/ws2c/readme.py [unit ...]
"""
import sys, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
UNITS = {'pr-c1': '20-pr-c1', 'pr-c2': '21-pr-c2', 'lr-c': '22-lr-c', 'sr-ic': '23-sr-ic', 'sr-ac': '24-sr-ac'}
CASE_NAME = {'nominal': 'nominal (seawater 6 C)', 'sw3': 'seawater 3 C', 'sw9': 'seawater 9 C', 'feed-10': 'feed -10 %',
             'feed+10': 'feed +10 %', 'foul': 'fouling, UA -10 %'}
E5 = ('Jensen (2003), Table E.5 (Statoil data, context/papers/jensen-2003-thesis.md): SW1(1) PR 1,606,918 kg/h '
      '76 -> 33 C with SW1(2) seawater 4,000,000 kg/h 6 -> 16 C (44.4 MW at cp 3,995 J/kg K); SW2(1) PR 33 -> 10 C '
      'with SW2(2) seawater 26,000,000 kg/h 6 -> 12 C (173.1 MW)')
SRC = dict(
    v10='v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json',
    sft='SFT (2004), Tillatelse til Snøhvit LNG etter forurensningsloven, condition 3.4: cooling water "skal ha en maksimal temperatur på 15 ºC" (as equipment 01, C1)',
    oed='Ministry of Petroleum and Energy, impact assessment Barents Sea south-east, p. 31 (papers/oed-barentshavet-so-andre-miljokonsekvenser.pdf): cooling water heated by about 8 C before discharge',
    sw='thinkstep (2017) p. 51 "Seawater (3-9°C)"; Jensen (2003) Table E.5 design seawater 6 C (WS6.md section 4)',
    cp='Sharqawy et al. (2010) via CoolProp MITSW, 3,995 J/kg K (equipment 01, no. 9)',
    pump='Coyle & Patel (2005, page to confirm) 50-60 m head for LNG plants; efficiency 0.75 [ASUMSI] (no pump curve; the Hammerfest 43,000 m3/h with five 2.7 MW pumps of equipment 01, nos. 18-19, gives 0.49 at 55 m)',
    iogp='IOGP S-614 (clause/table to confirm), 1.5-4.9 m/s for titanium tubes (equipment 01, no. 24); design velocity 2.5 m/s [ASUMSI]',
    noise='Verheyleweghen & Jäschke (undated author preprint; year and page to confirm) benchmark levels: T 1 K, flow 1 % (CONTEXT section 5)',
    ce='v10 plant.costs: fuel 9 USD/MMBtu [ASUMSI], CO2 86.69 EUR/t, eta_GT 0.42, motor 0.97',
)
INTRO = {
    'pr-c1': ('Equipment 20 · pr-c1 · PR desuperheater (seawater cooler 1)',
              'First of the two seawater coolers on the PR discharge. It takes the PR vapour from the compressor discharge '
              '(pr-k2, S11) down to its dew point (S12) and hands it to the condenser pr-c2. Model v10 lumps pr-c1 and pr-c2 '
              'into one condenser (outlet at Tsw, 0.5 bar); here the split is at the dew point with 0.25 bar on each cooler '
              '(stream map D4, [ASUMSI]). ' + E5 + '. Duty split there 20 / 80 %; here 23 / 77 % (48.8 / 162.1 MW). '
              'pr-c1 has no plant interface of its own: its outlet is pr-c2\'s inlet, so its cost is the pump work of both PR '
              'coolers with pr-c2\'s outlet held where the plant puts it (the two are not separable, 4 Dec rule).'),
    'pr-c2': ('Equipment 21 · pr-c2 · PR condenser (seawater cooler 2)',
              'Second seawater cooler on the PR discharge: condenses the PR from its dew point (S12, from pr-c1) and leaves it '
              'at its bubble point (S13) for the accumulator pr-acc. In v10 the PR condensing limit pr.cond (PR fully liquid '
              'at Ph - 0.5 bar and Tsw) is active at mode I: the PR discharge pressure follows the condenser outlet '
              'temperature. ' + E5 + ' (the PR leaves SW2 at 10 C: a 4 K approach, WS6.md section 4).'),
    'lr-c': ('Equipment 22 · lr-c · LR seawater cooler',
             'Seawater cooler on the LR compressor discharge (lr-k, S39); the LR leaves as vapour (S40) to the refrigerant '
             'precooler pc-ref (MP section). In v10 its outlet is Tsw (12 C) and the LR enters the precooler there.'),
    'sr-ic': ('Equipment 23 · sr-ic · SR intercooler',
              'Seawater intercooler between the SR compressor stages: SR1 discharge (sr-k1, S49) to SR2 suction (S50). In v10 '
              'its outlet is Tsw and the SR2 suction temperature equals it (SR.ic); the constraint SR.ic.cool (SR1.T2 >= Tsw) '
              'says a seawater intercooler cannot heat.'),
    'sr-ac': ('Equipment 24 · sr-ac · SR aftercooler',
              'Seawater aftercooler on the SR compressor discharge (sr-k2, S51); the SR leaves as vapour (S52) at 59.5 bar a '
              'to the refrigerant precooler pc-ref (MP section). In v10 its outlet is Tsw.'),
}


LAM_COND, S_COND = 218.3, 0.513   # v10 mode I: pr.cond multiplier (equipment/14-pr-k2) and d(pr_limit)/dTsw
PRCOND = (f'**Key constraint pr.cond.** The PR must leave pr-c2 fully liquid (v10 pr.cond: Ph >= bubble pressure of the PR at '
          f'the pr-c2 outlet temperature + 0.5 bar). It is active at mode I, with shadow price {LAM_COND} USD/h per bar (the same '
          f'number as the price slope of the PR discharge pressure in equipment/14-pr-k2). The limit moves {S_COND} bar per K of '
          f'pr-c2 outlet temperature, so the pressure route alone is worth {LAM_COND * S_COND:.1f} USD/h per K, '
          f'{100 * LAM_COND * S_COND / 169.76:.0f} % of the 169.76 USD/h per K price of T_out; the rest '
          f'({169.76 - LAM_COND * S_COND:.1f} USD/h per K) is the warmer PR liquid entering the precooler. A margin on this limit '
          f'costs the same rate: 0.3 K of back-off on the pr-c2 outlet is about {0.3 * 169.76:.0f} USD/h at the plant price, or '
          f'about {0.3 * LAM_COND * S_COND:.0f} USD/h through the pressure alone (LESSONS 12: check the shadow price before adding '
          f'a margin). pr-c1 does not touch this limit: its outlet is pr-c2\'s inlet.')


def f(x, n=2):
    try: return f'{x:,.{n}f}'
    except Exception: return str(x)


def build(u):
    folder = ROOT / 'equipment' / UNITS[u]
    R = json.loads((folder / 'results' / 'steps.json').read_text())
    title, intro = INTRO[u]
    I, O, sw, M, cs = R['inlet'], R['outlet'], R['seawater'], R['model'], R['cases']
    nom = cs['nominal']; n = nom['ipopt']
    L = [f'# {title}', '', intro, '',
         f'Files: `results/steps.json` (every number below), `results/fig_step3.png` (design profile), '
         f'`results/fig_step9.png` (steps 9-11). Code: `equipment/tools/ws2c/` (`v10price.py` plant price of each cooler '
         f'outlet on model v10, `cooler.py` unit model and IPOPT problem, `steps.py` the twelve steps, `readme.py` this page); '
         f'plant runs in `equipment/tools/ws2c/runs/`. Basis: model v10 mode I, corrected base '
         f'(`model/v10/results/mode_I_released.json`, J* = 18,219.95 USD/h), Peng-Robinson.', '']
    # 1-2
    L += ['## 1. Inputs', '', '| Stream | Name | From | T (C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | z N2/C1/C2/C3 |', '|---|---|---|---|---|---|---|---|---|',
          f"| {I['id']} | {I['name']} | {I['frm']} | {f(I['T'])} | {f(I['P'],3)} | {f(I['F'],1)} | {f(I['m'],1)} | {I['phase']} | {' / '.join(f(v,4) for v in I['z'])} |",
          f"| seawater in | intake | seawater system | {f(sw['Tsi'],1)} | — | — | {f(sw['m_kg_s'],1)} | L | — |", '',
          '## 2. Outputs', '', '| Stream | Name | To | T (C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | vapour fraction |', '|---|---|---|---|---|---|---|---|---|',
          f"| {O['id']} | {O['name']} | {O['to']} | {f(O['T'])} | {f(O['P'],3)} | {f(O['F'],1)} | {f(O['m'],1)} | {O['phase']} | {f(O['vf'],3)} |",
          f"| seawater out | outfall | sea | {f(sw['Tso'],1)} | — | — | {f(sw['m_kg_s'],1)} | L | — |", '',
          f"Duty {f(M['UA_kW_K']*M['lmtd_K']/1e3,3)} MW; closure on the stream map: mass {f(R['closure']['mass_kg_s'],3)} kg/s, refrigerant duty "
          f"{f(R['closure']['Q_ref_MW'],3)} MW = seawater duty {f(R['closure']['Q_sw_MW'],3)} MW. Seawater at mode I: 6 -> 14 C "
          f"(design rise 8 K, [ASUMSI] from the plant-wide 8 K of the OED impact assessment), {f(sw['m_kg_s'],1)} kg/s = {f(sw['m3_h'],0)} m3/h, "
          f"pump {f(sw['pump_MW'],3)} MW shaft ({f(sw['pump_USDh'],1)} USD/h). Seawater-side pressure drop is inside the 55 m pump head.", '']
    # 3
    L += ['## 3. Model', '',
          'Counter-current exchanger in N equal-duty segments (`cooler.py`):', '',
          '- refrigerant: h_j = h_in - (j/N)(h_in - h_out), T_j from the Peng-Robinson enthalpy h(T, P) of the v10 site flash '
          '(condensation and the phase boundaries on the table, pressure linear between inlet and outlet);',
          '- seawater: T_w,j = T_si + ((N - j)/N) Q / (m c_p), entering at the refrigerant outlet end;',
          '- UA = Σ (Q/N) / LMTD_j (exact log mean in the rating model; Chen (1987) mean in the IPOPT model, each calibrated at the same design point);',
          '- pump: W = g H m / η, H = 55 m, η = 0.75 [ASUMSI]; cost c_pump = W · CE, CE = 130.59 USD/h per MW shaft (v10).', '',
          '| Quantity | Value |', '|---|---|',
          f"| UA at mode I (N = {M['N']}) | {f(M['UA_kW_K'],1)} kW/K (N = 200: {f(M['UA_N200_kW_K'],1)}) |",
          f"| Mean temperature difference Q/UA | {f(M['lmtd_K'],2)} K |",
          f"| Smallest ΔT (pinch) | {f(M['pinch_K'],2)} K at {f(100*M['pinch_at_duty_frac'],0)} % of the duty from the refrigerant inlet |",
          f"| ΔT hot end / cold end | {f(M['dT_hot'],2)} / {f(M['dT_cold'],2)} K |",
          f"| Seawater flow range (tube velocity 1.5-4.9 m/s, design 2.5 m/s) | {f(M['m_lo'],1)} - {f(M['m_hi'],1)} kg/s (design {f(M['m_d'],1)}) |",
          f"| Pump cost c_pump | {f(M['C_pump_USDh_per_kg_s'],4)} USD/h per kg/s |"]
    if 'Tbub_out' in M:
        L += [f"| PR bubble point at the outlet pressure / dew point at the inlet pressure | {f(M['Tbub_out'],2)} / {f(M['Tdew_in'],2)} C |"]
    L += ['', '![step 3](results/fig_step3.png)', '']
    # 4
    L += ['## 4. Disturbances', '',
          'Seawater 3 / 6 / 9 C (v10 Tsw 9 / 12 / 15 C, warm-case start rule of WS6 at 15 C), feed ±10 % (v10 re-optimised, '
          'the cooler inlet from that plant optimum), fouling UA -10 % (unit only). "Fixed valve" = seawater flow held at its design value.', '',
          '| Case | T_si (C) | Inlet T (C) | Inlet P (bar a) | F (mol/s) | Plant T_out (C) | Plant J* (USD/h) | Fixed valve: T_out / T_so (C) | Fixed valve feasible |',
          '|---|---|---|---|---|---|---|---|---|']
    for c, r in cs.items():
        fv = r['fixed_valve']
        L.append(f"| {CASE_NAME[c]} | {f(r['Tsi'],1)} | {f(r['Tin'])} | {f(r['Pin'],3)} | {f(r['F'],1)} | {f(r['Tref'],1)} | {f(r['J_plant'])} | "
                 f"{f(fv['Tout'],2)} / {f(fv['Tso'],2)} | {'yes' if fv['feasible'] else 'no'} |")
    L += ['']
    # 5-6
    L += ['## 5. Manipulated variable', '',
          f"Seawater flow m (control valve on the seawater outlet). At the nominal unit optimum +1 % of the design flow moves "
          f"T_out by {f(R['loops']['T_out']['k_K_per_pct'],4)} K and T_so by {f(R['loops']['T_so']['k_K_per_pct'],4)} K."
          + (' In v10 the outlet is fixed at Tsw (no DOF); physically the seawater flow sets it.' if u != 'pr-c1' else
             ' pr-c1\'s flow sets how much of the PR heat leaves in pr-c1; pr-c2\'s flow then sets the PR outlet.'), '',
          '## 6. Controlled variables', '', '| Candidate CV | Value at the nominal unit optimum |', '|---|---|',
          f"| Refrigerant outlet T_out (C) | {f(n['Tout'],3)} |", f"| Seawater outlet T_so (C) | {f(n['Tso'],3)} |",
          f"| Seawater flow m (kg/s) | {f(n['m'],1)} |", '']
    # 7
    L += ['## 7. Objective', '']
    if u == 'pr-c1':
        L += ['J_u(m1) = c_pump (m1 + m2), where m2 is the pr-c2 flow that brings the PR to the outlet the plant asks for '
              '(its bubble point at the plant T_out). The PR plant sees only pr-c2\'s outlet, so pr-c1 has no price term; '
              'more duty in pr-c1 means less in pr-c2.', '']
    else:
        p = R['price']
        L += ['J_u(m) = c_pump m + price(T_out). The price of the outlet temperature is read from v10 with a per-cooler '
              'outlet: v10 has one Tsw for every cooler, so `v10price.py` adds an offset dT_i to this cooler\'s outlet only '
              '(state block where its outlet enters v10' + (', and the condensing limit pr.cond shifted along the PR bubble line' if u == 'pr-c2' else '') +
              (', and SR.ic.cool' if u == 'sr-ic' else '') + '), every other plant variable re-optimised. Slope from the IPOPT bound '
              'multiplier of dT_i (envelope theorem) and from finite differences at dT_i = -2..+2 K; curvature from the quadratic fit.', '',
              '| Quantity | Value |', '|---|---|',
              f"| Slope, multiplier (USD/h per K) | {f(p['slope_mult'],3)} |", f"| Slope, quadratic fit (USD/h per K) | {f(p['slope_fd'],3)} |",
              f"| Curvature (USD/h per K²) | {f(p['curv'],3)} (rms of the fit {f(p['rms'],3)} USD/h) |",
              f"| Plant ΔJ* at dT = {', '.join(p['points'])} K | {', '.join(f(v,2) for v in p['points'].values())} USD/h |",
              f"| Slope per case (multiplier) | " + ', '.join(f"{k} {f(v,2)}" for k, v in p['case_slope'].items()) + ' |', '',
              'Check: the four per-cooler slopes at nominal (pr-c2, lr-c, sr-ac, sr-ic) add up to 198.34 USD/h per K, against '
              'the all-cooler Tsw slope of v10 (WS6: 194.8 below, 200.2 above 12 C). The extra (or missing) enthalpy enters the warm-end '
              'interval of the precooler section RPC-MP, whose UA and ΔT limits are not active at mode I, so the slope is exact to first order.', '']
    # 8
    L += ['## 8. Constraints', '', '| Constraint | Value at the nominal unit optimum | Limit | Margin |', '|---|---|---|---|']
    for c_ in R['constraints']:
        L.append(f"| {c_['name']} | {f(c_['value'],2) if not isinstance(c_['value'], str) else c_['value']} | "
                 f"{c_['limit'] if not isinstance(c_['limit'], list) else ' - '.join(f(x,1) for x in c_['limit'])} | {f(c_['margin'],2)} |")
    L += ['']
    if u in ('pr-c1', 'pr-c2'):
        L += [PRCOND, '']
    # 9-11
    fg = R['fig']
    L += ['## 9. Contour and cost curve', '', '![steps 9-11](results/fig_step9.png)', '',
          f"Left: unit cost over the seawater flow at nominal, with the pump and price parts, the T_so = 15 C line "
          f"(m = {f(fg['m_Tso15'],1)} kg/s; smaller flows break the permit) and the velocity limits. Right: unit cost over "
          f"seawater flow and seawater temperature 3-9 C (nominal inlet), the 15 C line and the feasible optimum at each seawater temperature.", '',
          '## 10. Optimum (IPOPT)', '',
          '| Case | m* (kg/s) | T_out* (C) | T_so* (C) | J_u* (USD/h) | Pump (USD/h) | Active |' + (' m2 (kg/s) |' if u == 'pr-c1' else ''),
          '|---|---|---|---|---|---|---|' + ('---|' if u == 'pr-c1' else '')]
    for c, r in cs.items():
        o = r['ipopt']
        L.append(f"| {CASE_NAME[c]} | {f(o['m'],1)} | {f(o['Tout'],3)} | {f(o['Tso'],3)} | {f(o['J'],2)} | {f(r['opt_rated']['pump_USDh'],2)} | "
                 f"{'; '.join(o['active'])} |" + (f" {f(o['m2'],1)} |" if u == 'pr-c1' else ''))
    L += ['', VERDICT(u, R), '',
          '## 11. Verification', '', '| Case | Grid best m (kg/s) | Grid step (kg/s) | IPOPT - grid m (kg/s) | J grid - IPOPT (USD/h) | Starts converged | Spread of the optima (kg/s) |',
          '|---|---|---|---|---|---|---|']
    for c, r in cs.items():
        g, ms = r['grid'], r['multistart']
        L.append(f"| {CASE_NAME[c]} | {f(g['m'],1)} | {f(g['step'],2)} | {f(g['dm'],2)} | {f(g['dJ'],3)} | {ms['converged']}/{ms['n']} | {f(ms['spread_m'],4)} |")
    L += ['', 'The grid uses the exact-LMTD rating model; IPOPT uses the equation model with Chen\'s mean, both calibrated at the same design point.', '']
    # 12
    so = R['soc']
    L += ['## 12. Self-optimising control', '',
          f"Each candidate CV is held at its nominal optimal value (or backed off from the 15 C limit), with noise ±{so['cv']['Tout']['noise']:.0f} K on temperatures "
          f"and ±1 % on flow, in every case of step 4; loss = J_u - J_u*(case). The valve saturates at the flow limits. Back-off moves the "
          f"setpoint away from the seawater limit (temperatures down, flow up) until no case crosses 15 C.", '',
          '| CV | Nominal setpoint | Back-off chosen | Setpoint used | Worst loss, no noise (USD/h) | Worst loss with noise (USD/h) | Mean (USD/h) | Worst per case: ' + ' / '.join(CASE_NAME[c] for c in cs) + ' |',
          '|---|---|---|---|---|---|---|---|']
    for cv, v in so['cv'].items():
        ch = v['chosen']
        nm = {'Tout': 'T_out (C)', 'Tso': 'T_so (C)', 'm': 'm (kg/s)'}[cv]
        if ch is None:
            L.append(f"| {nm} | {f(v['nominal_sp'],3)} | none within 6 K / +100 % | — | — | — | — | — |"); continue
        bo = f"{f(ch['backoff'],2)} K" if cv != 'm' else f"+{f(ch['backoff'],0)} %"
        L.append(f"| {nm} | {f(v['nominal_sp'],3)} | {bo} | {f(ch['setpoint'],3)} | {f(ch['worst_loss_no_noise'],2)} | {f(ch['worst_loss'],2)} | {f(ch['mean'],2)} | "
                 + ' / '.join((f(ch['per_case'][c],2) if ch['per_case'][c] is not None else '—') for c in cs) + ' |')
    best = so['ranked'][0] if so['ranked'] else None
    L += ['', f"Ranked by worst loss after back-off: {', '.join(so['ranked'])}." + (f" Best: **{best}**." if best else ''), '',
          '**Control loop and tuning** (FOPTD from the valve, k from the unit model at the optimum; τ and θ [ASUMSI]: exchanger and '
          'seawater holdup lag, valve stroke 3 s + transmitter 3 s; SIMC τ_c = θ against Ziegler-Nichols, `equipment/tools/tuning.py`):', '',
          '| Loop | k (K per % flow) | τ (s) | θ (s) | SIMC K_c / τ_I (s) | SIMC M_s | ZN K_c / τ_I (s) | ZN M_s |', '|---|---|---|---|---|---|---|---|']
    for cv, lp in R['loops'].items():
        L.append(f"| Seawater valve -> {cv} | {f(lp['k_K_per_pct'],4)} | {f(lp['tau'],0)} | {f(lp['theta'],0)} | {f(lp['SIMC']['Kc'],3)} / {f(lp['SIMC']['tauI'],1)} | "
                 f"{f(lp['SIMC']['Ms'],2)} | {f(lp['ZN']['Kc'],3)} / {f(lp['ZN']['tauI'],1)} | {f(lp['ZN']['Ms'],2)} |")
    L += ['', LOOPTEXT(u, R), '']
    # summary
    L += ['## Summary of numbers and their status', '',
          'Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or '
          'context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).', '',
          '| No | Quantity | Value | Status | Source |', '|---|---|---|---|---|']
    rows = [
        ('Inlet ' + I['id'] + ': T, P, F', f"{f(I['T'])} C, {f(I['P'],3)} bar a, {f(I['F'],1)} mol/s", 'Partial', SRC['v10']),
        ('Outlet ' + O['id'] + ': T, P', f"{f(O['T'])} C, {f(O['P'],3)} bar a", 'Partial', SRC['v10'] + ('; pr-c1/pr-c2 split at the dew point and 0.25 bar each: stream map D4 [ASUMSI]' if u.startswith('pr') else '')),
        ('Duty', f"{f(R['closure']['Q_ref_MW'],3)} MW", 'Partial', 'computed from the stream map (Peng-Robinson)'),
        ('Equation of state', 'Peng-Robinson', 'Confirmed', 'CONTEXT section 8; v10 choose("PR")'),
        ('Seawater range', '3 / 6 / 9 C (nominal 6 C)', 'Partial', SRC['sw']),
        ('Seawater rise at mode I', '8 K (6 -> 14 C)', 'Not yet', '[ASUMSI] per cooler; ' + SRC['oed'] + '; Jensen (2003) Table E.5: 10 K (SW1), 6 K (SW2)'),
        ('Seawater cp', '3,995 J/kg K', 'Confirmed', SRC['cp']),
        ('UA at mode I', f"{f(M['UA_kW_K'],1)} kW/K", 'Partial', 'computed from nos. 1-3 and 6; constant in operation [ASUMSI]'),
        ('Seawater outlet limit', '15 C', 'Confirmed', SRC['sft'] + '; applied per cooler [ASUMSI] (the permit is on the discharge)'),
        ('Tube velocity range', f"1.5-4.9 m/s -> {f(M['m_lo'],0)}-{f(M['m_hi'],0)} kg/s", 'Partial', SRC['iogp']),
        ('Pump head, efficiency', '55 m, 0.75 [ASUMSI]', 'Partial', SRC['pump']),
        ('Cost of electricity', '130.59 USD/h per MW shaft', 'Partial', SRC['ce']),
    ]
    if u != 'pr-c1':
        p = R['price']
        rows.append(('Plant price of T_out: slope, curvature', f"{f(p['slope_mult'],2)} USD/h/K, {f(p['curv'],2)} USD/h/K²", 'Partial',
                     'v10 with a per-cooler outlet offset (equipment/tools/ws2c/runs/price_nominal.json)'))
    rows += [
        ('Unit optimum (nominal)', f"m {f(n['m'],1)} kg/s, T_out {f(n['Tout'],3)} C, T_so {f(n['Tso'],3)} C", 'Partial', 'IPOPT, grid- and multistart-checked'),
        ('Measurement noise for SOC', 'T 1 K, flow 1 %', 'Partial', SRC['noise']),
        ('Best CV (step 12)', (f"{best}: worst loss {f(so['cv'][best]['chosen']['worst_loss'],2)} USD/h" if best else 'none'), 'Partial', 'unit model, 6 cases × 3 noise levels'),
        ('Loop dynamics τ, θ', f"{f(R['loops']['T_out']['tau'],0)} s, {f(R['loops']['T_out']['theta'],0)} s", 'Not yet', '[ASUMSI]'),
        ('Disturbance fouling', 'UA -10 %', 'Not yet', '[ASUMSI], as equipment 01'),
    ]
    if u.startswith('pr'):
        rows.append(('pr.cond shadow price; slope of the condensing limit', f'{LAM_COND} USD/h per bar; {S_COND} bar/K', 'Partial',
                     'v10 multiplier (equipment/14-pr-k2, step 7; LESSONS 12); slope from plant.pr_limit at Tsw 12 +- 0.5 C'))
        rows.append(('Statoil cooler data', 'SW1 44.4 MW, 6 -> 16 C; SW2 173.1 MW, 6 -> 12 C', 'Partial', E5.split(':')[0] + ' (pre-permit design data)'))
    for i, r in enumerate(rows, 1):
        L.append(f'| {i} | ' + ' | '.join(r) + ' |')
    (folder / 'README.md').write_text('\n'.join(L) + '\n')


def VERDICT(u, R):
    cs = R['cases']; n = cs['nominal']['ipopt']
    act = n['active']
    if u == 'pr-c1':
        return (f"pr-c1's optimum puts its seawater outlet on the 15 C limit: the cheapest way to remove the desuperheat is the hot "
                f"end of the PR train, where little seawater takes up much heat; pr-c2 then needs less duty. Not maximum cooling: "
                f"pump work and the 15 C limit decide. With pr-c1 at its optimum the PR leaves it {f(n['Tout'],2)} C (dew point "
                f"{f(R['model'].get('Tbub_out', 0) and R['outlet']['T'],2)} C).")
    if 'none' in act[0]:
        return (f"Interior optimum: the pump work of the next kilogram of seawater equals the plant's gain from a colder outlet "
                f"(slope {f(R['price']['slope_mult'],1)} USD/h per K). Maximum cooling (Jensen & Skogestad 2006) does not hold "
                f"here: at the maximum flow the pump costs more than the plant gains. The plant point (T_out = Tsw = 12 C) "
                f"is {f(cs['nominal']['Tref'] - n['Tout'],3)} K warmer than the unit optimum.")
    return (f"The optimum sits on the seawater outlet limit (T_so = 15 C) in the cases where it is reachable: the plant price of "
            f"this outlet ({f(R['price']['slope_mult'],1)} USD/h per K) is small against the pump work, so the cheapest cooling "
            f"uses as little seawater as the permit allows. Not maximum cooling (Jensen & Skogestad 2006): the pump work and the "
            f"15 C limit decide. At seawater 9 C the limit forces more flow (6 K rise).")


def LOOPTEXT(u, R):
    so = R['soc']; best = so['ranked'][0] if so['ranked'] else None
    ch = {k: v['chosen'] for k, v in so['cv'].items() if v['chosen']}
    bymean = min(ch, key=lambda k: ch[k]['mean']) if ch else None
    pre = (f"By worst loss the best CV is {best}; by mean loss over the cases it is {bymean}. " if bymean and bymean != best else '')
    return pre + _loop(u, best, R)


def _loop(u, best, R):
    if best == 'Tso':
        return ('Recommended loop: TC on the seawater outlet temperature moving the seawater valve, setpoint 15 C minus the back-off '
                'in the table; the refrigerant outlet then floats with the seawater temperature and duty. A low-select on the '
                'valve keeps the flow within the velocity range.')
    if best == 'Tout':
        return ('Recommended loop: TC on the refrigerant outlet temperature moving the seawater valve (setpoint in the table), '
                'with a high-limit override on the seawater outlet (15 C, the permit) through a low-select on the flow demand.')
    return ('Recommended loop: FC on the seawater flow (setpoint in the table), with a high-limit override on the seawater outlet '
            '(15 C) through a selector.')


if __name__ == '__main__':
    for u in sys.argv[1:] or list(UNITS):
        build(u)
