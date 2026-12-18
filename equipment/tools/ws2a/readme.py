"""README.md of a ratio-control unit (equipment 10, 11, 12) from its results/steps.json.
    python3 -I equipment/tools/ws2a/readme.py FF-1 [FF-2 FF-3]"""
import sys, json, pathlib
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ff
from ff import UNITS, AV, A

NAR = {
    'FF-1': dict(
        what='FF-1 is the ratio station on the make-up line from the precooled natural gas (take-off at the liquefaction SWHE inlet, S04 -> S05) into the LR loop. rv-1 is its single valve; the make-up enters the LR high-pressure liquid at the LCHX tube inlet (S06 -> S42). The LR circulation (S47, lrRet) is the wild flow.',
        src='precooled NG at the LCHX inlet (S04/S05, from pc-ng LP)', inj='LR liquid from pc-ref LP into the LCHX tube (S42)',
        phase='The throttled NG (two-phase, 97 % vapour at -91 degC) dissolves in the subcooled LR liquid: the mixed stream stays liquid up to the valve maximum (subcooling falls from 23.3 to {sub_end:.1f} K), so the phase line lies outside the valve range.',
        support='The LR support in v10 is C1/C2/C3; the 1.8 % N2 of the NG is dropped and the direction renormalised (as in equipment/06).'),
    'FF-2': dict(
        what='FF-2 is the ratio station on the make-up line from the liquefied NG (take-off at the subcooling SWHE inlet, S07 -> S08) into the SR loop. rv-2 is its single valve; the make-up enters the SR liquid at the SCHX tube inlet (S09 -> S55). The SR circulation (S62, srRet) is the wild flow.',
        src='liquefied NG at the SCHX inlet (S07/S08, from lchx)', inj='SR liquid from lchx into the SCHX tube (S55)',
        phase='Liquid NG at -85.7 degC joins SR liquid at -85.4 degC and 58 bar: the mixed stream stays liquid with about {sub_end:.1f} K subcooling at the valve maximum. The valve works on 2.5 bar only (60.5 -> 58.0 bar); it is not choked (choked limit {dpch:.1f} bar).',
        support='The SR support in v10 is N2/C1/C2; the 0.77 % C3 of the NG is dropped and the direction renormalised (as in equipment/06).'),
    'FF-3': dict(
        what='FF-3 is the ratio station on the make-up line "from System 27" into the PR loop. rv-27 is its single valve; the make-up enters the PR LP vapour header (S34 -> S31) before the LP suction drum pr-sd-lp and compressor pr-k1. The PR circulation (S11, prDis) is the wild flow.',
        src='System 27 stream (S33): N2-free liquefied product, state [ASUMSI] -155 degC, 10 bar', inj='PR LP vapour header (S31) before pr-sd-lp',
        phase='The injected liquid evaporates in the header and takes superheat from the LP suction: {dTdm:.4f} K per mol/s. v10 holds the PR LP superheat at its 10 K bound (active, shadow price {lam:.2f} USD/h per K), so the injection has a direct cost in J_unit. At the valve maximum the suction keeps {sh_end:.1f} K superheat: no liquid reaches pr-k1 within the valve range.',
        support='The System 27 stream is v10\'s feed without N2 (basis.S27). The second reading of "from System 27" (PR returning from System 26/27 users, PR composition; context/research/2026-12-16-hammerfest-assumptions.md A1) has no composition effect: J_unit would then be the superheat term only.'),
}


def f(v, n=3):
    if v is None: return '-'
    if isinstance(v, str): return v
    a = abs(v)
    if a != 0 and (a < 1e-3 or a >= 1e6): return f'{v:.{max(n - 1, 1)}e}'
    return f'{v:,.{n}f}'


def zs(z):
    return ' / '.join(f'{v:.4f}' for v in z)


def write(u):
    U = UNITS[u]
    D = pathlib.Path(ff.ROOT / 'equipment' / U['folder'])
    S = json.loads((D / 'results' / 'steps.json').read_text())
    s1, s2, s3 = S['step1'], S['step2'], S['step3']
    v = s3['valve']; inv = s3['inventory']; s7 = S['step7']; s8 = S['step8']; s4 = S['step4']
    nar = NAR[u]
    end = s8['mixed_at_valve_max']
    nom = {o['loss_case']: o for o in S['step10_11'] if o.get('tag') == 'nominal'}
    soc = S['step12']['soc']; ctrl = S['step12']['control']; leak = S['step12']['leak']
    L = []
    w = L.append
    loopname = U['loop'].upper()
    w(f'# Equipment {U["folder"][:2]} - {U["title"]}\n')
    w(f'Files: `code/run.py` (selects the unit; the model is shared with the other two ratio controls in '
      f'`equipment/tools/ws2a/ff.py` and `steps.py`), `results/steps.json` (every step), `results/fig_steps.png` '
      f'(step 9 contour with the constraint lines, cost against R, leak test). Seawater points of v10: '
      f'`equipment/tools/ws2a/results/v10_seawater*.json`. Reproduce: `python3 -I equipment/{U["folder"]}/code/run.py` from the repository root.\n')
    w(f'This unit moves the 3 Oct goal directly: the {loopname} composition is an operating variable, and {u} is the valve that moves it.\n')
    w(nar['what'] + '\n')
    # ---------------------------------------------------------------- results paragraph
    b0, bt, bl = nom['L0']['best'], nom['ten']['best'], nom['leak']['best']
    pol = soc['summary']
    inv_name = 'inventory (level) + ratio inner loop'
    w('## Results in one paragraph\n')
    per = s7['per_0p1pct_here']
    txt = (f'Every 0.1 % of the {loopname} inventory replaced by {u} make-up raises the plant cost by {f(per, 2)} USD/h '
           f'(v10, every other DOF re-optimised; equipment/06: {f(s7["per_0p1pct_equipment06"], 2)}). ')
    if s7.get('direct'):
        txt += (f'The injected liquid also costs {f(s7["direct"]["direct_USD_h_per_R"] * 1e-3, 2)} USD/h per 0.001 of R through the PR LP superheat. ')
    txt += (f'The unit cost therefore rises with R everywhere, and the optimum make-up is the smallest one that keeps the loop inventory: '
            f'IPOPT gives R* = {f(b0["R"])} (m* = {f(b0["m"] * v["props"]["MW"] * 3.6, 2)} kg/h) at the emissions-based loss, '
            f'with the inventory constraint active and J_unit = {f(b0["J"], 2)} USD/h averaged over a 7-day composition cycle; '
            f'{f(bt["J"], 1)} USD/h at ten times that loss, and {f(bl["J"], 1)} USD/h when a 9,278 kg leak (Havtil 2024) is refilled through {u} within the cycle. '
            f'The grid check agrees with IPOPT within {f(max(abs(o["grid"]["dJ_ipopt_fine"]) for o in S["step10_11"] if o.get("grid") and o["grid"].get("dJ_ipopt_fine") is not None), 1)} USD/h. '
            f'Self-optimising control: a constant ratio, a constant make-up flow and an analyser composition setpoint ignore the loss rate and are feasible in '
            f'{pol["constant R"]["feasible"]}, {pol["constant m"]["feasible"]} and {pol["analyser x_key"]["feasible"]} of {pol["constant R"]["cases"]} cases; '
            f'the loop inventory (receiver or accumulator level) with the ratio station as the inner loop is feasible in {pol[inv_name]["feasible"]} of {pol[inv_name]["cases"]} '
            f'(worst loss {f(pol[inv_name]["worst_loss"], 2)} USD/h, no negative loss). It is the recommended CV. '
            f'Control: ratio PI on the make-up flow (SIMC Kc = {f(ctrl["inner_flow"]["SIMC"]["Kc"], 4)} per mol/s of error, tauI = {f(ctrl["inner_flow"]["SIMC"]["tauI"], 1)} s), '
            f'its setpoint from the inventory controller (integrating, SIMC tauI = {f(ctrl["inventory"]["tauI_s"], 0)} s), with a rate limiter from the composition rate bound.\n')
    w(txt)
    # ---------------------------------------------------------------- step 1
    w('## Step 1. Inputs (v10 mode I through the stream map)\n')
    w('| Stream | From -> to | F (mol/s) | T (degC) | P (bar a) | Phase | z N2 / C1 / C2 / C3 |')
    w('|---|---|---|---|---|---|---|')
    rows = []
    if s1['takeoff_stream']: rows.append(s1['takeoff_stream'])
    if s1['source_stream'] and s1['source_stream']['T'] is not None: rows.append(s1['source_stream'])
    rows += [s1['loop_at_injection'], s1['wild']]
    for r in rows:
        w(f'| {r["id"]} | {r["from_"]} -> {r["to"]} | {f(r["F"], 1)} | {f(r["T"], 2)} | {f(r["P"], 3)} | {r["phase"]} | {zs(r["z"])} |')
    if u == 'FF-3':
        src = s1['source']
        w(f'| S33 | System 27 (outside the model) -> rv-27 | 0 (base) | {f(src["T"], 2)} [ASUMSI] | {f(src["P"], 1)} [ASUMSI] | L | {zs(src["z"])} |')
    w('')
    w(f'Source: {nar["src"]}. Injection: {nar["inj"]}. The make-up flow is zero in v10 mode I (D7 of the stream map); ' +
      ('the inlet of the valve is the take-off stream itself, ' if U['take'] else 'S33 comes from outside the model and has no state on the stream map, so its state is [ASUMSI]; ') +
      f'the loop stream is the outlet of the upstream unit. Checks: ' +
      '; '.join(f'{c["check"]}: {"pass" if c["ok"] else "FAIL"}' for c in S['checks']) + '.\n')
    # ---------------------------------------------------------------- step 2
    av = s2['after_valve']
    w('## Step 2. Outputs\n')
    w(f'After the valve ({U["after"]}): {f(av["T"], 2)} degC, {f(av["P"], 3)} bar, phase {av["phase"]}' + (f' (vapour fraction {f(av["beta"], 3)})' if av['phase'] == '2P' else '') +
      f', isenthalpic (PH flash, PR). The mixed stream goes to {U["nxt"]}:\n')
    w('| R = m/F | m (mol/s) | T mixed (degC) | Phase | Subcooling / superheat (K) | Component closure (mol/s) |')
    w('|---|---|---|---|---|---|')
    for m in s2['mixed']:
        sc = m.get('subcool', m.get('superheat'))
        w(f'| {f(m["R"])} | {f(m["m"], 3)} | {f(m["T"], 3)} | {m["phase"]} | {f(sc, 2)} | {f(m["component_closure_mol_s"])} |')
    w('')
    w(nar['phase'].format(sub_end=end.get('subcool') or 0, dpch=v['info_design'].get('dP_choked') or 0,
                          dTdm=(s7.get('direct') or {}).get('dT_per_mol_s', 0), lam=(s7.get('direct') or {}).get('shadow_USD_h_per_K', 0),
                          sh_end=end.get('superheat') or 0) + '\n')
    # ---------------------------------------------------------------- step 3
    vp = v['props']
    w('## Step 3. Model\n')
    w('**Valve rv (IEC 60534-2-1 sizing equations).** ' + ('Gas service: W = 27.3 Kv Y sqrt(x P1 rho1), Y = 1 - x/(3 Fg xT), x limited to Fg xT (choked).'
      if vp['phase'] != 'L' else 'Liquid service: Q = Kv sqrt(dP_eff / (rho/rho0)), dP_eff = min(dP, FL^2 (P1 - FF pv)), FF = 0.96 - 0.28 sqrt(pv/pc).') +
      f' Installed characteristic equal percentage, Kv(u) = Kv_max Rv^(u-1), Rv = {f(AV["Rv"], 0)}.\n')
    info = v['info_design']
    w(f'Inlet {f(vp["P1"], 2)} bar, {f(vp["T1"], 2)} degC, rho {f(vp["rho"], 1)} kg/m3' + (f', pv {f(vp["pv"], 2)} bar' if vp.get('pv') else '') +
      f'; outlet {f(vp["P2"], 3)} bar (loop pressure at the injection). Sizing: {f(AV["m_max_kg_s"], 1)} kg/s fully open [ASUMSI] gives '
      f'Kv_max = {f(v["Kv_max"], 3)} m3/h ({"choked" if info["choked"] else "not choked"}). R range: {f(v["R_min_controllable"])} (Kv_max/Rv) to {f(v["R_max"])} (fully open). '
      f'Check against `model/v10/results/ratios.json` (R = 0.001): Kv there {f(v["ratios_json_check"]["Kv_ratios_json"], 3)} to {f(v["ratios_json_check"]["P2_ratios_json"], 2)} bar; '
      f'here {f(v["ratios_json_check"]["Kv_here_at_injection_dP"], 3)} to the stream-map injection pressure (the two differ by the outlet pressure only).\n')
    w('| Opening u | Kv (m3/h) | m (kg/s) | R | Choked |')
    w('|---|---|---|---|---|')
    for r in v['flow_vs_opening'][::2] + [v['flow_vs_opening'][-1]]:
        w(f'| {f(r["u"], 1)} | {f(r["Kv"], 4)} | {f(r["kg_s"], 4)} | {f(r["R"])} | {r["choked"]} |')
    w('')
    w('Fully open against dP: ' + ', '.join(f'{f(r["dP"], 2)} bar -> {f(r["kg_s"], 3)} kg/s' for r in v['flow_vs_dP']) + '.\n')
    w('**Mixing at the injection.** F_out = F_loop + m; F_out z_out = F_loop x + m z; F_out h_out = F_loop h_loop + m h_mk; (T, phase) from the PH flash at the line pressure (Step 2 table).\n')
    w(f'**Loop inventory and composition.** dM/dt = m - L - b, M dx/dt = m (z - x) with the loss L and any withdrawal b at the loop composition '
      f'[ASUMSI]; at constant M, x(t) = z + (x0 - z) exp(-R F t / M) and theta(t) = 1 - exp(-R F t / M). '
      f'M = {f(AV["M_over_F_s"], 0)} s of circulation [ASUMSI, ratios.py] = {f(inv["M"] / 1e6, 3)} Mmol = {f(inv["mass_t"], 1)} t (MW {f(inv["MW"], 2)} g/mol). '
      f'Time constant M/(R F): ' + ', '.join(f'{k} {f(t_, 1)} h' for k, t_ in inv['tau_h'].items()) +
      f'. Line transit {f(inv["transit_s"], 1)} s (v10 dynamics.json). {nar["support"]}\n')
    zdir = ff.makeup_dir(u)['direction']
    w(f'Make-up direction z (restricted to the loop support): {zs(zdir)}; loop base x0: {zs(inv["x0"])}; largest |z - x0| = {f(s8["dz_max"], 4)}.\n')
    # ---------------------------------------------------------------- step 4
    w('## Step 4. Disturbances\n')
    w('| Disturbance | F_wild (mol/s) | dJ* per 0.1 % theta (USD/h) | Basis |')
    w('|---|---|---|---|')
    for d in s4['disturbances']:
        w(f'| {d["label"]} | {f(d["F"], 1)} | {f(ff.dJ(d["c"], 0.001), 3) if d["c"] else "not computed"} | {d["src"]} |')
    lr = s4['loss_basis']
    w('')
    w(f'Inventory loss L (mol/s, at the loop composition): zero; L0 = {f(s4["losses_mol_s"]["L0"], 4)} ({f(lr["kg_h"], 2)} kg/h, '
      f'{f(100 * lr["share"], 1)} % of the whole-plant cold vent + diffuse emissions of {f(AV["emis_kg_h"], 1)} kg/h, Equinor Årsrapport 2024, p. 7, split by inventory mass [ASUMSI]); '
      f'10 L0; and L0 plus the 9,278 kg leak of Havtil (2024, p. 27) refilled within the cycle ({f(s4["losses_mol_s"]["leak"], 4)} mol/s on average). '
      f'Seawater 3 / 6 / 9 degC enters v10 as Tsw 9 / 12 / 15 (PLAN 0).\n')
    # ---------------------------------------------------------------- steps 5-6
    w('## Step 5. Manipulated variable\n')
    w(f'{S["step5"]["MV"]}: {S["step5"]["maps_to"]}. Controllable R range {f(S["step5"]["R_range_controllable"][0])} to {f(S["step5"]["R_range_controllable"][1])}; '
      f'below it the valve works intermittently and the time-average R counts (the optimum R* lies below this range at the nominal loss).\n')
    w('## Step 6. Controlled variables (candidates)\n')
    w('; '.join(S['step6']['candidates']) + '. Monitored: ' + '; '.join(S['step6']['monitored']) + '.\n')
    # ---------------------------------------------------------------- step 7
    c = s7['fits']['nominal']['c']
    w('## Step 7. Objective\n')
    w(f'J_unit(R) = (1/T_c) int_0^T_c dJ*(theta(t)) dt' + (' + c_sh R' if s7.get('direct') else '') +
      f', T_c = {f(AV["T_c_h"], 0)} h [ASUMSI]. dJ*(theta) is the v10 plant cost change (USD/h) with the {loopname} composition at x0 + theta (z - x0) and every other '
      f'operating DOF re-optimised (equipment/06 make-up runs to theta = 0.04, `equipment/tools/ws2a/results/v10_extend.json` beyond; rebuilt models, PR): fitted dJ* = ' +
      ' '.join((('' if k == 0 else ('+ ' if ck >= 0 else '- ')) + f(abs(ck) if k else ck, 1) + ' theta' + (f'^{k + 1}' if k else '')) for k, ck in enumerate(c)) +
      f' (largest relative residual {f(100 * s7["fits"]["nominal"]["res"], 2)} % over {len(s7["nominal_points"]) - 1} v10 points up to theta = {f(max(p[0] for p in s7["nominal_points"]), 3)}; '
      f'beyond the last point the curve is continued along its tangent).\n')
    w('| theta | dJ* v10 (USD/h) | fit (USD/h) |')
    w('|---|---|---|')
    for th, y in s7['nominal_points'][1:]:
        w(f'| {f(th, 4)} | {f(y, 3)} | {f(ff.dJ(c, th), 3)} |')
    w('')
    rej = ff.extend_points(u, True)
    if rej:
        w(f'Solved v10 points that fail the site-flash check and are not used (phase label of one block differs): ' +
          ', '.join(f'theta {f(t_, 3)}: {f(y_, 1)} USD/h ({m_[0][0]} model {m_[0][1]}, site {m_[0][2]})' for t_, y_, m_ in rej) +
          f'. Up to theta = 0.16 they lie within ' + f(max(abs(y_ - ff.dJ(c, t_, max(p[0] for p in s7["nominal_points"]))) / y_ for t_, y_, m_ in rej if t_ <= 0.16) * 100, 1) +
          ' % of the tangent continuation used in J_unit.\n')
    if s7.get('direct'):
        dd = s7['direct']
        w(f'c_sh = shadow price of the PR LP superheat ({f(dd["shadow_USD_h_per_K"], 3)} USD/h per K, `loop_pr_base.json`) x superheat taken per unit R '
          f'({f(dd["dT_per_mol_s"], 5)} K per mol/s x F) = {f(dd["direct_USD_h_per_R"], 1)} USD/h per unit R.\n')
    w(f'Not in J_unit: {s7["excluded"]}.\n')
    # ---------------------------------------------------------------- step 8
    lim = s8['limits_R_nominal']
    w('## Step 8. Constraints (as bounds on R, nominal case, L = L0)\n')
    w('| Constraint | Bound on R | Basis |')
    w('|---|---|---|')
    names = dict(inv_low=('R >=', f'inventory at the end of the cycle >= -{100 * AV["dM_tol"]:.1f} % [ASUMSI band]'),
                 inv_high=('R <=', f'inventory at the end of the cycle <= +{100 * AV["dM_tol"]:.1f} % (no outlet known, CONTEXT 14.1)'),
                 valve=('R <=', 'valve fully open (u = 1)'), source=('R <=', f'source availability, {100 * AV["src_frac"]:.0f} % of the source stream [ASUMSI]'),
                 comp=('R <=', f'|x - x0| <= 0.1 at the end of the cycle: theta <= {f(s8["theta_max"], 4)}'),
                 rate=('R <=', f'|dx/dt| <= {AV["r_max_h"]} per hour [ASUMSI]'), phase=('R <=', 'phase of the mixed stream (line phase kept)'))
    for k, (op, bas) in names.items():
        w(f'| {k} | {op} {f(lim.get(k)) if lim.get(k) is not None else "none within the valve range"} | {bas} |')
    w('')
    # ---------------------------------------------------------------- step 9
    w('## Step 9. Contour and cost curve\n')
    w('`results/fig_steps.png`, left: J_unit over (R, L) on log axes with every constraint line; the feasible region lies right of the solid black line '
      '(inventory at its lower band limit) and left of every other line. J_unit depends on R only (a loss at the loop composition does not move x); '
      'L moves the inventory lines. Middle: J_unit against R at the nominal disturbance (monotone increasing). Right: leak test (Step 12).\n')
    # ---------------------------------------------------------------- steps 10-11
    w('## Step 10. IPOPT on the unit problem\n')
    w('min over R of J_unit(R) subject to the Step-8 bounds; R scaled by its valve maximum; five starts (0, 1, 10, 50, 100 % of R_max).\n')
    w('| Disturbance | Loss | R* | m* (mol/s) | J_unit* (USD/h) | Active |')
    w('|---|---|---|---|---|---|')
    for o in S['step10_11']:
        if not o.get('best'):
            w(f'| {o["tag"]} | {o.get("loss_case", "-")} | not computed | | | |'); continue
        bb = o['best']
        z0_ = bb['R'] < 1e-12
        w(f'| {o["tag"]} | {o["loss_case"]} | {"0" if z0_ else f(bb["R"])} | {"0" if z0_ else f(bb["m"], 4)} | {"0" if z0_ else f(bb["J"], 3)} | {", ".join(bb["active"]) or "R >= 0"} |')
    w('')
    gd = [o['grid'] for o in S['step10_11'] if o.get('grid') and o['grid'].get('dJ_ipopt_fine') is not None]
    ms = [max(s_['J'] for s_ in o['starts'] if s_['status'].startswith('Solve')) - min(s_['J'] for s_ in o['starts'] if s_['status'].startswith('Solve')) for o in S['step10_11'] if o.get('starts')]
    w('## Step 11. Verification against the grid\n')
    w(f'Each optimum is compared with a 4,001-point grid over the valve range and a 2,001-point grid next to the lower feasible bound: '
      f'largest |J_IPOPT - J_grid| = {f(max(abs(g["dJ_ipopt_fine"]) for g in gd))} USD/h, largest |R_IPOPT - R_grid| = {f(max(abs(g["dR_ipopt_fine"]) for g in gd))}; '
      f'J_unit monotone increasing in R on every grid: {"yes" if all(g["monotone"] for g in gd) else "no"}; the five starts agree within {f(max(ms))} USD/h.\n')
    # ---------------------------------------------------------------- step 12
    st = soc['setpoints']
    w('## Step 12. Self-optimising control\n')
    w(f'Candidates set the cycle-average make-up; each is tuned at the nominal point (R_sp = {f(st["R_sp"])}, m_sp = {f(st["m_sp"], 4)} mol/s, '
      f'analyser setpoint theta = {f(st["theta_sp"], 5)} on x_{st["key"]}). Every disturbance of Step 4 is combined with every loss case and with '
      f'measurement errors of -1, 0, +1 times: flow 1 % of reading (the ratio uses two flows; Verheyleweghen & Jäschke benchmark level), GC 0.001 mol/mol [ASUMSI], level 1 % of span [ASUMSI] '
      f'(span = twice the band); the inventory CV carries a back-off of one level error ({f(st["backoff_mol"], 0)} mol). '
      f'Loss = J_unit(policy) - J_unit(R*) for the cases that meet every constraint.\n')
    w('| CV | Feasible cases | Mean loss (USD/h) | Worst loss (USD/h) | Negative losses |')
    w('|---|---|---|---|---|')
    for k, r in pol.items():
        w(f'| {k} | {r["feasible"]} / {r["cases"]} | {f(r["mean_loss"], 3)} | {f(r["worst_loss"], 3)} | {r["negative_losses"]} |')
    w('')
    infeas = [r for r in soc['rows'] if r['policy'] == inv_name and r['violations']]
    w('Why: a loss at the loop composition does not change x, so neither the ratio, the flow nor the analyser sees it; only the inventory does. '
      + (f'The inventory CV fails in {len(infeas)} cases: ' + '; '.join(sorted({f"{r['d']}/{r['loss_case']}: {r['violations'][0]}" for r in infeas}))[:600] + '.' if infeas else
         'The inventory CV meets every constraint in every case.') + '\n')
    cin, cc, ci = ctrl['inner_flow'], ctrl['composition'], ctrl['inventory']
    w('**Control loops.** Inner: ratio station FFIC (m_sp = R_sp F_wild) on rv; outer: inventory (level) controller that sets R_sp; a rate limiter on m_sp from the composition rate bound. '
      'Tuning by SIMC (Skogestad 2003) against Ziegler-Nichols (closed loop), `equipment/tools/tuning.py`:\n')
    w('| Loop | Model | SIMC Kc | SIMC tauI (s) | Ms | ZN Kc | ZN tauI (s) | Ms |')
    w('|---|---|---|---|---|---|---|---|')
    w(f'| make-up flow (u -> m) | k {f(cin["k"], 3)} mol/s per unit opening, tau {f(cin["tau_s"], 1)} s, theta {f(cin["theta_s"], 1)} s [ASUMSI] | {f(cin["SIMC"]["Kc"], 4)} | {f(cin["SIMC"]["tauI"], 2)} | {f(cin["SIMC"]["Ms"], 2)} | {f(cin["ZN"]["Kc"], 4)} | {f(cin["ZN"]["tauI"], 2)} | {f(cin["ZN"]["Ms"], 2)} |')
    w(f'| composition x_{U["key"]} (m -> x) at R = 0.001 | k {f(cc["k"], 4)} per mol/s, tau = M/m {f(cc["tau_s"] / 3600, 1)} h, theta {f(cc["theta_s"], 0)} s (GC + transit + one circulation), tauc {f(cc["tauc_s"], 0)} s | {f(cc["SIMC"]["Kc"], 1)} | {f(cc["SIMC"]["tauI"], 0)} | {f(cc["SIMC"]["Ms"], 2)} | {f(cc["ZN"]["Kc"], 1)} | {f(cc["ZN"]["tauI"], 0)} | {f(cc["ZN"]["Ms"], 2)} |')
    w(f'| inventory (m -> M, integrating) | kprime 1, theta {f(ci["theta_s"], 1)} s, tauc {f(ci["tauc_s"], 0)} s | {f(ci["Kc_per_s"], 5)} 1/s | {f(ci["tauI_s"], 0)} | - | - | - | - |')
    w('')
    w(f'SIMC gives Ms {f(cin["SIMC"]["Ms"], 2)} and {f(cc["SIMC"]["Ms"], 2)} against ZN {f(cin["ZN"]["Ms"], 2)} and {f(cc["ZN"]["Ms"], 2)} (flow, composition loop): ZN is too aggressive; SIMC is kept. '
      f'The composition loop is slow because tau = M/m is days at realistic make-up rates; it is a monitoring loop, not the economic CV.\n')
    lc = leak['cases']
    k1, k2 = 'valve limit only', 'valve + composition rate limit'
    w(f'**Leak test** (Havtil 2024 leak rate 0.77 kg/s for {f(leak["leak_s"] / 3600, 2)} h, here on the {loopname} loop): with the inventory loop and the valve limit '
      f'({f(leak["valve_max_kg_s"], 2)} kg/s) the inventory dips by {f(-lc[k1]["min_inventory_pct"], 2)} % and theta reaches {f(100 * lc[k1]["theta_24h"], 2)} % in 24 h; '
      f'with the composition rate limit ({f(leak["rate_cap_kg_s"], 3)} kg/s) it dips by {f(-lc[k2]["min_inventory_pct"], 2)} % and recovers once the leak stops. '
      f'The rate limit and the inventory band conflict during a large leak: the selector must give the inventory priority, or the band must be wider.\n')
    w('**Sensitivity of the nominal optimum (L = L0) to the [ASUMSI] items**, one at a time:\n')
    w('| Changed | Value | R* | J_unit* (USD/h) | Note |')
    w('|---|---|---|---|---|')
    lab = dict(base='base (T_c 168 h, M = 600 s x F, band 0.5 %)', T_c_h='composition cycle T_c (h)', M_over_F_s='inventory M / F (s)', dM_tol='inventory band (fraction of M)')
    for r in S.get('sensitivity', []):
        w(f'| {lab[r["case"]]} | {f(r["value"], 3) if r["value"] is not None else "-"} | {f(r["R"]) if r["R"] > 0 else "0"} | {f(r["J"], 3) if r["J"] > 0 else "0"} | {r["note"]} |')
    w('')
    w('A cycle shorter than the time the band takes to fill (or a wider band) gives R* = 0: the loss is carried by the inventory until the next correction.\n')
    ws1f = ff.V10 / 'results' / 'ws1' / 'composition_states.json'
    if ws1f.exists():
        W1 = json.loads(ws1f.read_text()); LL = W1['loops'][U['loop']]; A_ = LL['cases']['A']; B_ = LL['cases'].get('B', {})
        wA = A_['w'].get(u, 0.0); wB = B_.get('w', {}).get(u)
        rB = B_.get('ratios', {}).get('rows', {}).get(u, {})
        w(f'**Cross-check with the plant-level composition states** (`model/v10/results/ws1/composition_states.json`, same inventory basis M = 600 s x F, '
          f'same entry point {W1["entry"][u]}): with the P&ID sources only (case A) the plant optimum puts a weight of {f(wA)} on {u}, i.e. no composition move, '
          f'which is this unit\'s result (make-up only for the inventory). The plant-level study assumes a loss of {100 * W1["loss_per_day"]:.0f} % of M per day '
          f'({f(A_["ratios"]["loss_mol_s"], 3)} mol/s), close to this unit\'s 10 L0 case ({f(s4["losses_mol_s"]["ten"], 3)} mol/s). '
          + (f'With C2/C3 (and N2) component sources (case B, steady) {u} carries a share {f(wB, 3)} of the blended make-up (R_hold = {f(rB.get("R_hold"))}); '
             f'that blend is outside this single-source unit and belongs to the loop subsystem.' if wB is not None else '') + '\n')
    # ---------------------------------------------------------------- interface
    w(f'## Interface to the {loopname} subsystem\n')
    w(f'The ratio controls belong to the subsystem of the loop they feed (8 Dec). {u} passes upward one number: the cost of the composition it moves, '
      f'{f(per, 2)} USD/h per 0.1 % of inventory replaced (nominal; Step 4 for the disturbed values)' + (f', plus {f(s7["direct"]["direct_USD_h_per_R"] * 1e-3, 2)} USD/h per 0.001 of R through the PR LP superheat' if s7.get('direct') else '') +
      f'. The number is a slope at the base; the full curve is the Step-7 fit (v10 points to theta = {f(max(p[0] for p in s7["nominal_points"]), 2)}). '
      f'Because every source on the P&ID is methane-rich, the unit never lowers the plant cost: its economic optimum is the inventory constraint, '
      f'and the composition optimum of equipment/06 (heavier refrigerants) is reached only through a C2/C3 source or a light-end outlet (CONTEXT 14.1).\n')
    w('## Open\n')
    w(f'- Beyond the last v10 point (theta = {f(max(p[0] for p in s7["nominal_points"]), 3)}) J_unit uses the tangent of the fit; the leak case of a small loop can reach there.')
    w(f'- Loop inventory (M = 600 s of circulation) and the loss split are [ASUMSI]; both scale R* and J_unit directly.\n'
      f'- The outlet of the loop (vent, bleed, drain) is unknown (CONTEXT 14.1); the upper inventory line assumes none.\n'
      + ('- The state of the System 27 stream (S33) is unknown; -155 degC and 10 bar are [ASUMSI] (WS6 item).\n' if u == 'FF-3' else '')
      + f'- Seawater points: ' + ', '.join(f'{d["label"]}: {"computed" if d["c"] else "not computed"}' for d in s4['disturbances'] if d['tag'].startswith('Tsw')) + '.\n')
    # ---------------------------------------------------------------- summary table
    w('## Summary of every number used and its status\n')
    w('| No | Quantity | Value | Status (Confirmed/Partial/Not yet) | Source |')
    w('|---|---|---|---|---|')
    rows = [
        ('Source composition N2/C1/C2/C3', zs(s1['source']['z']), 'Partial' if u != 'FF-3' else 'Not yet',
         'Jensen (2003), Statoil basis, feed of v10' if u != 'FF-3' else 'v10 feed without N2 (basis.S27; Pak Risvan 28 Nov: System 27 = N2 removal)'),
        ('Source state at the valve inlet', f'{f(vp["T1"], 2)} degC, {f(vp["P1"], 2)} bar', 'Partial' if u != 'FF-3' else 'Not yet',
         'stream map ' + (U['take'] or 'S33') + ' (v10 mode I, PR)' if u != 'FF-3' else A['S27_state'][2]),
        ('Loop stream at the injection', f'{f(s1["loop_at_injection"]["T"], 2)} degC, {f(s1["loop_at_injection"]["P"], 3)} bar, {s1["loop_at_injection"]["phase"]}', 'Partial', f'stream map {U["inj"]} (v10 mode I)'),
        ('Wild flow (loop circulation)', f'{f(inv["F"], 1)} mol/s', 'Partial', f'v10 mode I (mode_I_released.json), stream {U["wild"]}'),
        ('Loop base composition x0', zs(inv['x0']), 'Partial', 'Jensen (2003) Table E.1 / text, wt % -> mol % (CONTEXT 9)'),
        ('Equation of state', 'Peng-Robinson', 'Confirmed', 'Pak Risvan 28 Nov; v10 site flash'),
        ('Valve sizing equations', 'IEC 60534-2-1', 'Partial', 'IEC 60534-2-1 (standard equations; this valve is not a plant datum)'),
        ('Valve capacity', f'{AV["m_max_kg_s"]} kg/s, Kv_max {f(v["Kv_max"], 3)}', A['m_max_kg_s'][1], A['m_max_kg_s'][2]),
        ('Rangeability', f'{f(AV["Rv"], 0)}', A['Rv'][1], A['Rv'][2]),
        ('FL / xT / gamma', f'{AV["FL"]} / {AV["xT"]} / {AV["gamma"]}', 'Not yet', A['FL'][2]),
        ('Loop inventory M', f'{f(inv["M"] / 1e6, 3)} Mmol ({f(inv["mass_t"], 1)} t)', A['M_over_F_s'][1], A['M_over_F_s'][2]),
        ('Plant cold vent + diffuse emissions', f'{f(AV["emis_kg_h"], 2)} kg/h', A['emis_kg_h'][1], A['emis_kg_h'][2]),
        ('Loss L0 of this loop', f'{f(lr["kg_h"], 2)} kg/h = {f(s4["losses_mol_s"]["L0"], 4)} mol/s', A['loss_share'][1], A['loss_share'][2]),
        ('Leak mass / rate', f'{f(AV["leak_kg"], 0)} kg / 0.77-0.88 kg/s', 'Confirmed' if u == 'FF-2' else 'Partial',
         A['leak_kg'][2] + ('' if u == 'FF-2' else '; used here on another loop')),
        ('Composition cycle T_c', f'{f(AV["T_c_h"], 0)} h', A['T_c_h'][1], A['T_c_h'][2]),
        ('Inventory band', f'+-{100 * AV["dM_tol"]:.1f} %', A['dM_tol'][1], A['dM_tol'][2]),
        ('Composition bound', '+-0.1 mol/mol', A['dz_max'][1], A['dz_max'][2]),
        ('Composition rate limit', f'{AV["r_max_h"]} per h', A['r_max_h'][1], A['r_max_h'][2]),
        ('Source availability', f'{100 * AV["src_frac"]:.0f} % of the source stream', A['src_frac'][1], A['src_frac'][2]),
        ('dJ* per 0.1 % theta (nominal, Step-7 fit slope)', f'{f(per, 3)} USD/h (v10 point at theta = 0.001: {f(next(q[1] for q in s7["nominal_points"] if abs(q[0] - 1e-3) < 1e-12), 3)} USD/h)', 'Partial', 'v10 (equipment/06, composition_makeup.json), rebuilt models, PR; v10 costs (fuel 9 USD/MMBtu, eta_GT 0.42, CO2) carry their own status'),
        ('Seawater cases', 'Tsw 9 / 12 / 15 degC', 'Partial', 'thinkstep (2017) p. 51, 3-9 degC; 6 K approach [ASUMSI] (PLAN 0, D1)'),
        ('Flow / GC / level errors', '1 % / 0.001 / 1 % of span', 'Partial', A['noise_flow'][2] + '; GC and level [ASUMSI]'),
        ('GC dead time', f'{f(AV["gc_delay_s"], 0)} s', A['gc_delay_s'][1], A['gc_delay_s'][2]),
        ('Valve loop lag / dead time', f'{AV["tau_valve_s"]} s / {AV["theta_valve_s"]} s', 'Not yet', A['tau_valve_s'][2]),
        ('Optimum R*', f'{f(b0["R"])} (L0), {f(bt["R"])} (10 L0), {f(bl["R"])} (leak)', 'Partial', 'this unit, Step 10 (inherits M, L0 [ASUMSI])'),
        ('J_unit at R*', f'{f(b0["J"], 3)} / {f(bt["J"], 2)} / {f(bl["J"], 2)} USD/h', 'Partial', 'this unit, Step 10'),
    ]
    if s7.get('direct'):
        rows.append(('PR LP superheat shadow price', f'{f(s7["direct"]["shadow_USD_h_per_K"], 3)} USD/h per K', 'Partial', 'v10 loop_pr_base.json (mode I)'))
    for i, r in enumerate(rows, 1):
        w(f'| {i} | {r[0]} | {r[1]} | {r[2]} | {r[3]} |')
    w('')
    (D / 'README.md').write_text('\n'.join(L) + '\n')
    return D / 'README.md'


if __name__ == '__main__':
    for u in sys.argv[1:] or list(UNITS):
        print(write(u))
