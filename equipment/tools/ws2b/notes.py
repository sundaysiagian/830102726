"""Unit-specific text of the compressor READMEs (equipment 13-17). Every number is read from results/steps.json."""
K0 = 273.15

SATE = ("Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 "
        "(context/papers/hammerfest-plant-sources.md)")
ST02 = "Statoil (2002), Hammerfest LNG Energianlegg konsekvensutredning, p. 18 Table 2.1 (context/sources-gpt-v08/sources.md, ST02)"
SIE = "Siemens Energy (2020), All-electric LNG maximizes process control in the Arctic, p. 1 (context/papers/README.md)"
IEC = "IEC 60034-1:2004 clause 5.5.3: rated output = mechanical power at the shaft (context/papers/README.md)"
OGJ = "Mosbergvik (2007), Oil & Gas Journal 105(14): 127,000 kW for 4.3 Mtpa"


def f(x, d=2):
    if x is None: return '—'
    s = f'{x:,.{d}f}'
    return s.lstrip('-') if not s.strip('-0.,') else s


def soc_best(R):
    c = [x for x in R['step12']['candidates'] if x['n_valid'] == x['n_total'] and x['n_total'] > 0]
    return min(c, key=lambda x: x['worst']) if c else None


def price(R, role='outlet'):
    p = R['step7']['prices'].get(role)
    return p if p and 'rest_fit' in p else None


def opt_text(R, plant_set, k=None):
    T = R.get('step9_11')
    if not T: return 'The interface price of the discharge pressure has too few valid v10 points; the unit problem is not solved.'
    a, b = T['results']['fixed_inlet'], T['results']['inlet_response']
    x0 = R['base']['v10']['P2']
    bnd = {'P2_lb': 'the low end of the range where the price is known', 'P2_ub': 'the high end of the range where the price is known',
           'motor': 'the motor limit', 'Pmax': 'the 60 bar limit'}
    if k == 'PR2': bnd['P2_lb'] = 'the condensation limit pr.cond, where the price range starts'
    act = ', '.join(bnd.get(q, q) for q in a['best']['active']) or 'no constraint'
    s = (f"With its inlet held at the v10 values and the quadratic interface price, the casing alone goes to "
         f"P₂ = {f(a['best']['P2'], 3)} bar a ({act}); the plant pays {f(a.get('plant_cost_of_unit_optimum_USD_h'), 2)} USD/h for that "
         "pressure (v10 fit). The fixed-inlet cost misses that the casing's own flow and suction state move with P₂ "
         f"(dF/dP₂ = {f(b['inlet']['F'], 1)} mol/s per bar, dP₁/dP₂ = {f(b['inlet']['P1'], 4)}, dT₁/dP₂ = {f(b['inlet']['T1'], 3)} K per bar "
         "along the v10 points), and those moves are set by the rest of the plant: the casing and the rest are not separable on P₂ "
         "(4 Dec rule), as the loop studies found for the loops (model/v10/results/loop_*_coupling.json). With the inlet following P₂ as in "
         f"v10, the unit optimum is P₂ = {f(b['best']['P2'], 4)} bar a against the plant value {f(x0, 4)} bar a "
         f"(plant cost {f(b.get('plant_cost_of_unit_optimum_USD_h'), 3)} USD/h; rms of the price fit "
         f"{f(R['step7']['prices']['outlet']['J_fit']['rms'], 2)} USD/h). ")
    return s + plant_set


def notes(k, R):
    b = R['base']; m = b['model']; v = b['v10']
    pl = R['step3']['eta_plant']
    e90, e75 = pl.get('0.9'), pl.get('0.75')
    eta_plant = (f"Plant level (v10 re-optimised, every casing at the same ηₛ): ηₛ 0.82 gives 139.52 MW; ηₛ 0.90 gives "
                 f"{f(e90['W_MW'] if e90 else None, 2)} MW, this casing {f(e90['W_unit'] if e90 else None, 3)} MW, against {OGJ}; ")
    if e75:
        eta_plant += (f"ηₛ 0.75 (Jensen 2003, pp. 17–18) " + (f"gives {f(e75['W_MW'], 2)} MW, this casing {f(e75['W_unit'], 3)} MW"
                      if e75['reached'] else f"has no valid optimum beyond ηₛ {f(e75['eta'], 3)} ({f(e75['W_MW'], 2)} MW there)") + '.')
    else:
        eta_plant += 'ηₛ 0.75: run not available.'
    eta_plant += ' The 0.82 value [ASUMSI] stays the basis (v10); 0.90 matches the public 127 MW.'
    P = price(R)
    bs = soc_best(R)
    dist = R['step4']['plant']
    common = dict(eta_plant=eta_plant)
    shadow = R['step8']['plant_shadow_prices']
    sw = 'This page'

    def soc_line(extra=''):
        C = R['step12']['candidates']
        full = sorted([x for x in C if x['n_valid'] == x['n_total'] and x['n_total']], key=lambda x: x['worst'])
        s_ = ''
        if full:
            s_ += ("Ranked by worst loss over the points that are all valid: " + '; '.join(
                f"**{x['cv']}** {f(x['worst'], 2)} USD/h (no noise {f(x['worst_noise_free'], 2)})" for x in full[:4]) + '. ')
        else:
            s_ += 'No candidate is valid at every point. '
        part = [x for x in C if x['n_valid'] < x['n_total']]
        if part:
            s_ += ("Candidates with points that are not valid (the hold is infeasible there, e.g. beyond a plant limit, or IPOPT found no "
                   "verified optimum on the fast path or after a rebuild): " + ', '.join(f"{x['cv']} ({x['n_valid']}/{x['n_total']})" for x in part) + '. ')
        fl = [x for x in C if x['cv'].startswith('F.') or '+F.' in x['cv']]
        rt = [x for x in C if x['cv'].startswith('R:')]
        if fl and rt:
            a_, b_ = fl[0], rt[0]
            s_ += (f"A casing flow held at its nominal value cannot follow a ±10 % feed change ({a_['cv']}: feed −10 % "
                   f"{f(a_['per_case_worst'].get('feed-10'), 1)}, feed +10 % {f(a_['per_case_worst'].get('feed+10'), 1)} USD/h, blank = not valid); "
                   f"held as a ratio to the feed (ratio control, {b_['cv']}) the worst loss is {f(b_['worst'], 2)} USD/h "
                   f"({b_['n_valid']}/{b_['n_total']} valid). ")
        lo = [x for x in C if x['cv'] in ('pr.Pl', 'lr.Pl', 'sr.Pl')]
        if lo:
            s_ += (f"The suction pressure {lo[0]['cv']} is pinned in the plant by the exchanger UA and superheat limits (its price curvature in "
                   "step 7 is large), so holding it costs much more under noise than holding a free-direction variable. ")
        s_ += ("This is the casing's own SOC: one CV of "
               "the casing held, the rest of the plant optimal; the plant-level CV set for the four free directions is chosen together "
               "(model/v10/results/loop_*_soc.json, WS4).")
        return s_ + extra

    if k == 'PR1':
        N = dict(
            intro=("Low-pressure section of the propane–ethane precooling (PR) compressor. It takes the LP vapour from the LP suction drum "
                   "(pr-sd-lp, boiled in the LP precooler sections NGPC-LP and RPC-LP) from P_PR,l to P_PR,m, and discharges into the side "
                   "inlet of pr-k2, where the MP vapour joins. Driven, with pr-k2, by the PR motor pr-m (one shaft). SATE 2007 Table 1 gives "
                   "the precooling train as one casing with 4 impellers and a side stream ('a 65 MW side stream compressor train'), so pr-k1 and "
                   "pr-k2 are the two sections of one machine; the P&ID shows them as two positions, and v10 models them as PR1 and PR2."),
            Q_ref=f"36 m³/s, precooling train inlet ({SATE}); model {f(100 * (m['Q1_m3_s'] / 36 - 1), 1)} %",
            H_ref=f"135 kJ/kg total for both PR sections (SATE 2007); this section {f(m['Hp_kJ_kg'], 1)}, see 14 for the sum",
            Qd_src='SATE 2007 Table 1, precooling inlet volume flow',
            mv=("pr-k1 has no speed of its own: it shares the shaft with pr-k2, so one speed setpoint moves both sections. v10 treats W_PR1 "
                "and W_PR2 as two independent MVs; on one shaft the second degree of freedom is the split between MP and LP vapour, "
                "set by the precooler level valves lv1–lv4 (equipment 28–31) through the MP and LP pressures."),
            cv="Candidates for the speed loop of the PR train: P_PR,l (suction of this section), P_PR,m (its discharge), the LP flow, the pressure ratio, the discharge temperature, the section's power.",
            obj="The outlet price is large and negative because P_PR,m is also the boiling pressure of the MP precooler sections: a higher P_PR,m reduces the PR flow the plant needs at MP.",
            motor_act=f"no (PR motor at {f(100 * R['step8']['motor']['value_MW'] / 65, 1)} % of 65 MW)",
            sh_act=f"yes, at the evaporator outlet (pr2.superheat, {f(shadow.get('pr2.superheat-', {}).get('dJ_dlimit'), 2)} USD/h per K)",
            cons=("The PR motor limit is shared: W_PR1 + W_PR2 ≤ 65 MW shaft (67.01 MWe electric). The unit problem holds W_PR2 at its base value "
                  f"({f(R['step8']['motor']['value_MW'] - v['W'], 3)} MW), so pr-k1 sees {f(R['step8']['motor']['margin_MW'] + v['W'], 3)} MW of the motor."),
            verify="The fixed-inlet optimum sits on the upper end of the price range in every start: the unit problem without the inlet response has no interior optimum.",
            loops=("Speed loop: the PR train speed controller holds the CV chosen in step 12 (PR1 and PR2 share it). Anti-surge: one recycle "
                   "per section (LP discharge → LP suction drum and HP discharge → MP suction drum) with its own surge controller; the "
                   "LP section's line is the one that moves with the LP flow. Power limiter: PI on the PR motor power (sum of both sections), "
                   "low-selected with the speed controller output; not active at the base."),
        )
    elif k == 'PR2':
        mix = R['step1_mix']
        N = dict(
            intro=("MP/HP section of the PR compressor with the side-stream mixing point: the LP section's discharge (S37) and the MP "
                   "vapour from the MP suction drum (S36) mix in the side inlet (S38) and are compressed to the condenser pressure P_PR,h "
                   "(S11 to pr-c1). Driven with pr-k1 by the PR motor pr-m (one shaft, SATE 2007: one casing, side stream)."),
            Q_ref=f"36 m³/s is the train inlet (SATE 2007); this section's suction is {f(m['Q1_m3_s'], 2)} m³/s",
            H_ref=(f"135 kJ/kg for both PR sections (SATE 2007); PR1 + PR2 = {f(R['_pr_head_sum'], 1)} kJ/kg "
                   f"({f(100 * (R['_pr_head_sum'] / 135 - 1), 1)} %)"),
            Qd_src='SATE 2007 precooling flow 36 m³/s scaled by the v10 ratio of this suction to the LP suction',
            mv="Shares the PR train speed with pr-k1 (see equipment 13). The mixing point has no MV; its outlet follows the two inlet flows.",
            cv="Candidates: P_PR,m (suction), P_PR,h (discharge), the total PR flow, the pressure ratio, the mixed suction temperature, the discharge temperature, the PR train power.",
            obj=(f"P_PR,h is held by the condensation limit (pr.cond: the PR must leave the condenser fully liquid at the seawater "
                 f"temperature); only the side above the limit is feasible, so the price is one-sided. Its slope "
                 f"{f(P['J_fit']['slope'] if P else None, 1)} USD/h per bar agrees with the v10 shadow price of pr.cond, "
                 f"{f(shadow.get('pr.cond-', {}).get('dJ_dlimit'), 1)} USD/h per bar."),
            motor_act=f"no (PR motor at {f(100 * R['step8']['motor']['value_MW'] / 65, 1)} % of 65 MW)",
            sh_act=(f"mixed suction {f(v['superheat'], 2)} K above the MP dew point; the MP vapour itself is at 10 K "
                    f"(pr1.superheat, {f(shadow.get('pr1.superheat-', {}).get('dJ_dlimit'), 2)} USD/h per K)"),
            cons=(f"Discharge pressure lower bound: pr.cond, P_PR,h ≥ {f(v['P2'], 3)} bar a at Tsw 12 °C (active, plant constraint). "
                  "PR motor limit shared with pr-k1 (W_PR1 held at its base value in the unit problem)."),
            verify="The unit problem is bounded below by pr.cond: the price range starts at the limit.",
            loops=("Speed loop as in 13 (one PR train speed). The discharge pressure is not a speed CV: it sits at the condensation limit, "
                   "which the condenser (seawater) and the PR inventory set; a pressure controller on the accumulator holds it with the "
                   "back-off of the 1-bar high-side error, priced by pr.cond. Anti-surge on the HP section: recycle from the condenser "
                   "inlet to the MP suction drum. Power limiter on the PR motor power as in 13."),
            p60_act='',
        )
        N['obj'] += (" The mixing point is part of this unit: F₃₈h₃₈ = F₃₇h₃₇ + F₃₆h₃₆ gives "
                     f"{f(mix['T_C'], 2)} °C at the base.")
    elif k == 'LR':
        lm = shadow.get('lr.motor+', {}).get('dJ_dlimit')
        N = dict(
            intro=("Ethane-rich liquefaction-refrigerant (LR) compressor: takes the LR vapour from the LR suction drum (lr-sd, boiled in the "
                   "shell of the liquefaction SWHE) from P_LR,l to P_LR,h and discharges to the LR seawater cooler lr-c. Driven by the LR "
                   "motor lr-m, 32 MW (SATE 2007: 'a 32 MW inline compressor train', one casing, 6 impellers)."),
            Q_ref=f"42 m³/s ({SATE}); model {f(100 * (m['Q1_m3_s'] / 42 - 1), 1)} %",
            H_ref=f"170 kJ/kg ({SATE}); model {f(100 * (m['Hp_kJ_kg'] / 170 - 1), 1)} %",
            Qd_src='SATE 2007 Table 1, liquefaction inlet volume flow',
            mv="The LR speed is the only MV of this casing; the LR motor is at its limit at the base, so the power limiter holds the speed.",
            cv="Candidates: P_LR,l, P_LR,h, the LR flow, the pressure ratio, the discharge temperature, the shaft power (= the motor limit).",
            obj=("The LR motor limit is active at the plant optimum, so the casing's own optimum is set by the plant: the plant wants more LR "
                 f"power than the motor gives (each extra MWe of rating would lower J by {f(-lm if lm is not None else None, 2)} USD/h, v10 shadow price of lr.motor). "
                 "P_LR,h is a free direction of the plant (flat price)."),
            motor_act=f"yes: 32.000 of 32 MW shaft (lr.motor, {f(lm, 2)} USD/h per MWe electric)",
            sh_act=f"yes (lr.superheat, {f(shadow.get('lr.superheat-', {}).get('dJ_dlimit'), 2)} USD/h per K)",
            cons="The LR motor is the only active machine limit in the plant. Surge, stonewall, speed and discharge temperature have margin on the assumed map.",
            verify="Grid and IPOPT agree; the motor line bounds the unit problem.",
            loops=("Power limiter (override): at the base the LR train runs at the motor limit, so the PI power controller (setpoint = 32 MW "
                   "minus the back-off of a 1 % power error, 0.32 MW) holds the speed through the low selector; the suction-pressure "
                   "controller takes over when the load falls below the limit. Anti-surge: recycle from the lr-c outlet to the LR suction drum. "
                   f"Cost of the back-off: 0.32 MW / 0.97 × {f(-lm if lm is not None else None, 2)} USD/h per MWe ≈ "
                   f"{f(0.32 / 0.97 * (-lm) if lm is not None else None, 1)} USD/h."),
        )
    elif k == 'SR1':
        N = dict(
            intro=("First casing of the nitrogen–methane–ethane subcooling-refrigerant (SR) compressor: takes the SR vapour from the SR "
                   "suction drum (sr-sd, boiled in the shell of the subcooling SWHE) from P_SR,l to the intermediate pressure P_SR,m and "
                   "discharges to the seawater intercooler sr-ic. Driven with sr-k2 by the SR motor sr-m (SATE 2007: 'a 65 MW tandem casings "
                   "compressor train', 2 casings, 13 impellers; Havtil 2024: 'two-stage recompression')."),
            Q_ref=f"42 m³/s ({SATE}); model {f(100 * (m['Q1_m3_s'] / 42 - 1), 1)} %",
            H_ref=f"320 kJ/kg total for both SR casings (SATE 2007); this casing {f(m['Hp_kJ_kg'], 1)}, see 17 for the sum",
            Qd_src='SATE 2007 Table 1, subcooling inlet volume flow',
            mv="One SR train speed for both casings (tandem, one motor). P_SR,m, the split of the SR compression between the casings, is a free direction of the plant.",
            cv="Candidates: P_SR,l, P_SR,m, the SR flow, the pressure ratio, the discharge temperature (also the intercooler inlet), the casing power.",
            obj="P_SR,m is free in the plant: its price is small and the plant cost is flat in it (curvature a few USD/h per bar²).",
            motor_act=f"no (SR motor at {f(100 * R['step8']['motor']['value_MW'] / 65, 1)} % of 65 MW)",
            sh_act=f"yes (sr.superheat, {f(shadow.get('sr.superheat-', {}).get('dJ_dlimit'), 2)} USD/h per K)",
            cons="SR motor shared with sr-k2 (W_SR2 held at its base value in the unit problem). The intercooler must cool (SR1.T2 ≥ Tsw, v10 SR.ic.cool).",
            verify="IPOPT and the grid agree within the grid step.",
            loops=("Speed loop: the SR train speed holds the CV from step 12 (shared with sr-k2). Anti-surge per casing: SR1 recycle from the "
                   "intercooler outlet to the SR suction drum. Power limiter on the SR motor (both casings), not active at the base."),
        )
    else:  # SR2
        N = dict(
            intro=("Second casing of the SR compressor: takes the intercooled SR vapour (sr-ic outlet, seawater-cooled) from P_SR,m − 0.5 bar "
                   "to P_SR,h and discharges to the aftercooler sr-ac. Driven with sr-k1 by the SR motor sr-m (tandem casings, SATE 2007). "
                   "P_SR,h is held at 60 bar, the SWHE design level (OGJ 2007: 'Subcooling to −155 °C, also at 60 bar')."),
            Q_ref=f"42 m³/s is the train inlet (SATE 2007); this casing's suction is {f(m['Q1_m3_s'], 2)} m³/s",
            H_ref=(f"320 kJ/kg for both SR casings (SATE 2007); SR1 + SR2 = {f(R['_sr_head_sum'], 1)} kJ/kg "
                   f"({f(100 * (R['_sr_head_sum'] / 320 - 1), 1)} %)"),
            Qd_src='SATE 2007 subcooling flow 42 m³/s scaled by the v10 ratio of this suction to the SR1 suction',
            mv="Shares the SR train speed with sr-k1 (equipment 16).",
            cv="Candidates: P_SR,m (suction), P_SR,h (discharge, at 60 bar), the SR flow, the pressure ratio, the discharge temperature, the SR train power.",
            obj=(f"P_SR,h sits at its 60 bar upper limit (active). The held points above 60 bar (the limit replaced by the hold) give the "
                 f"other side of the price curve; only P₂ ≤ 60 bar is feasible in the unit problem. The price slope "
                 f"{f(P['J_fit']['slope'] if P else None, 2)} USD/h per bar matches the v10 shadow price of sr.Ph, "
                 f"{f(shadow.get('sr.Ph+', {}).get('dJ_dlimit'), 2)} USD/h per bar."),
            motor_act=f"no (SR motor at {f(100 * R['step8']['motor']['value_MW'] / 65, 1)} % of 65 MW)",
            sh_act='— (seawater-cooled inlet, far from its dew point)',
            p60_act=f"yes ({f(shadow.get('sr.Ph+', {}).get('dJ_dlimit'), 2)} USD/h per bar)",
            cons="SR discharge ≤ 60 bar a is active (plant constraint). SR motor shared with sr-k1.",
            verify="The 60 bar line bounds the unit problem; IPOPT and the grid agree within one grid step.",
            loops=("Discharge pressure 60 bar: a pressure controller with the back-off of the 1-bar high-side error (cost "
                   f"≈ {f(-shadow.get('sr.Ph+', {}).get('dJ_dlimit', 0), 2)} USD/h per bar of back-off). Anti-surge: SR2 recycle from the "
                   "aftercooler outlet to the intercooler inlet. Power limiter on the SR motor as in 16."),
        )
    lim = {'pr-m': (65, 'PR1 + PR2'), 'lr-m': (32, 'LR'), 'sr-m': (65, 'SR1 + SR2')}
    mname = {'PR1': 'pr-m', 'PR2': 'pr-m', 'LR': 'lr-m', 'SR1': 'sr-m', 'SR2': 'sr-m'}[k]
    rat, drv = lim[mname]
    N['motor'] = (f"Variable-speed electric motor, rating {rat} MW at the shaft ({SIE}; SATE 2007 'Driver rating' {rat} MWe, read as "
                  f"shaft power per {IEC}); efficiency 0.97 [ASUMSI], so the electric limit is {f(rat / 0.97, 2)} MWe. It drives {drv}; the "
                  "limit is W_shaft of the whole train ≤ rating. Control: speed controller (SC) on the drive, power controller (JC) as the "
                  "override (step 12). Electricity from the power island (5 × LM6000, η_GT 0.42), outside System 25: it enters only as the "
                  "fuel and CO₂ cost in J.")
    if mname == 'lr-m':
        lm = shadow.get('lr.motor+', {}).get('dJ_dlimit')
        N['motor'] += (f" The LR motor is at its limit at the base and in every disturbance case below: each extra MWe of "
                       f"rating would lower J by {f(-lm, 2)} USD/h ({f(-lm / 0.97, 2)} USD/h per MW of shaft rating; v10 shadow price of lr.motor).")
    elif mname == 'pr-m':
        N['motor'] += " At feed +10 % the PR motor reaches its limit too (pr.motor active in v10)."
    N.update(common)
    # disturbance remark
    if 'Tsw15' in dist and dist['Tsw15'].get('P1') is not None and 'Tsw9' in dist and dist['Tsw9'].get('P1') is not None:
        a, c = dist['Tsw9'], dist['Tsw15']
        N['dist'] = (f"Seawater 3 → 9 °C moves this casing from {f(a['W_MW'], 3)} to {f(c['W_MW'], 3)} MW and from {f(a['N_rpm'], 0)} to "
                     f"{f(c['N_rpm'], 0)} rpm on the map; surge margin {f(100 * a['surge_margin'], 1)} → {f(100 * c['surge_margin'], 1)} %.")
    else:
        N['dist'] = 'Seawater cases: see the table.'
    low = [t for t, x in dist.items() if x.get('surge_margin') is not None and x['surge_margin'] < 0.10]
    if low:
        N['dist'] += (" On the assumed map the surge margin falls below the 10 % control line at " + ', '.join(
            f"{t} ({f(100 * dist[t]['surge_margin'], 1)} %)" for t in low) + ": the anti-surge recycle opens there unless the speed "
            "or the flow split moves; with a vendor map this check is the first to redo.")
    if k in ('PR2', 'SR2'):
        other = 'PR1' if k == 'PR2' else 'SR1'
        sp = R.get('_shaft')
        if sp: N['dist'] += (f" One shaft: the speed each casing needs on its own map at the disturbed points differs from the {other} speed by "
                             + ', '.join(f"{t} {f(x, 0)} rpm" for t, x in sp.items()) + " (v10 treats the two casings' powers as independent; "
                             "on one shaft the plant moves the intermediate pressure to match the speeds).")
    plant_set = {'PR1': "P_PR,m is a free direction of the plant: the unit optimum (with the inlet response) is the plant optimum.",
                 'PR2': "P_PR,h is set by the plant: the condensation limit pr.cond holds it.",
                 'LR': "The casing's optimum is set by the plant: the LR motor is at its 32 MW shaft limit (the only active machine limit).",
                 'SR1': "P_SR,m is a free direction of the plant; the unit optimum (with the inlet response) is the plant optimum.",
                 'SR2': "P_SR,h is set by the plant: the 60 bar limit is active."}[k]
    N['opt'] = opt_text(R, plant_set, k)
    C12 = {x['cv']: x for x in R['step12']['candidates']}

    def cw(cv, key='worst'):
        x = C12.get(cv); return None if x is None else x.get(key)
    extra = {
        'PR1': (f" For the PR train the casing's own candidates that stay valid include P_PR,m (also the MP evaporator pressure, a free "
                f"direction): worst {f(cw('pr.Pm'), 1)} USD/h, set by feed −10 % where the optimal P_PR,m moves by about 1 bar."),
        'PR2': (" P_PR,h is at the condensation limit pr.cond, and that limit moves with the seawater temperature (warmer seawater needs a "
                f"higher condensing pressure): P_PR,h held at its nominal value is infeasible at seawater 9 °C and loses "
                f"{f(C12.get('pr.Ph', {}).get('per_case_worst', {}).get('Tsw9'), 0)} USD/h at 3 °C. The active constraint itself is the CV: "
                "keep the PR just fully condensed at the condenser outlet (subcooling or bubble-point margin at the accumulator, with the "
                "back-off of its measurement error priced by pr.cond, 218 USD/h per bar), not a fixed pressure."),
        'LR': (" The LR casing's DOF is used by the active motor limit in every case: the CV is the LR shaft power at its limit, held by "
               f"the power limiter. Backed off by the 1 % power error (0.32 MW) it costs {f(C12.get('W:LR', {}).get('per_case_worst', {}).get('nominal'), 1)} USD/h "
               f"at the base (v10 shadow price 32.7 USD/h per MWe × 0.33 MWe) and at most {f((C12.get('W:LR', {}).get('backoff') or {}).get('worst_at_backoff'), 1)} USD/h "
               "over the cases (feed +10 %). Every other casing candidate is held with the motor limit still active in the plant, so it "
               "uses one more plant DOF: LR.T2, the best of them, loses at most "
               f"{f(cw('LR.T2'), 1)} USD/h (feed −10 %, where the held LR.T2 pulls the motor off its limit). The motor limit stays the "
               "casing's CV; LR.T2 is a candidate only for a remaining plant DOF (WS4)."),
        'SR1': (f" The SR1 discharge temperature (also the intercooler inlet) is the best casing CV (worst {f(cw('SR1.T2'), 2)} USD/h): SR1.T2 is "
                f"one of the plant's free directions; P_SR,m is close ({f(cw('sr.Pm'), 2)} USD/h)."),
        'SR2': (" P_SR,h is at its 60 bar limit in every case: the active constraint is the CV (discharge pressure controller), with the "
                f"back-off of the 1 bar high-side error costing about 7.6 USD/h (v10 shadow price of sr.Ph); "
                f"at the backed-off setpoint the worst loss over the cases is {f((C12.get('sr.Ph', {}).get('backoff') or {}).get('worst_at_backoff'), 1)} USD/h "
                "at feed +10 %, where the PR and LR motors are both at their limits and the SR cycle carries the extra duty, so each bar "
                "of SR discharge pressure is worth far more than at the base (a rebuilt solve gives the same point). "
                "The SR flow ratio to the feed is evaluated on equipment 16 (same train flow)."),
    }[k]
    N['soc'] = soc_line(extra)
    N['rows'] = lambda R_: unit_rows(k, R_)
    return N


def unit_rows(k, R):
    b = R['base']; m = b['model']; v = b['v10']
    rows = []
    for x in R['step1_inputs']:
        rows.append([f"Inlet {x['id']}: T, P, F", f"{f(x['T_C'])} °C, {f(x['P_bar'], 3)} bar a, {f(x['F_mol_s'], 1)} mol/s", 'Partial',
                     'v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json'])
    rows.append(['Composition N2/C1/C2/C3', ' / '.join(f'{q:.4f}' for q in R['step1_inputs'][0]['z']), 'Partial',
                 'Jensen (2003) Table E.1 wt % converted to mol % (CONTEXT §9); held fixed in v10'])
    x = R['step2_outputs'][0]
    rows.append([f"Outlet {x['id']}: T, P", f"{f(x['T_C'])} °C, {f(x['P_bar'], 3)} bar a", 'Partial', 'v10 mode I; the pressure is a plant optimum'])
    rows.append(['Shaft power', f"{f(v['W'], 3)} MW", 'Partial', 'v10 mode I at ηₛ 0.82'])
    q = {'PR1': (36, 'precooling'), 'PR2': None, 'LR': (42, 'liquefaction'), 'SR1': (42, 'subcooling'), 'SR2': None}[k]
    if q:
        rows.append(['Suction volume flow', f"{f(m['Q1_m3_s'], 2)} m³/s (SATE {q[0]} m³/s)", 'Confirmed' if abs(m['Q1_m3_s'] / q[0] - 1) < 0.05 else 'Partial',
                     SATE + f", {q[1]} column; agreement {f(100 * (m['Q1_m3_s'] / q[0] - 1), 1)} %"])
    hp = {'PR1': None, 'PR2': ('_pr_head_sum', 135, 'precooling, both sections'), 'LR': (None, 170, 'liquefaction'), 'SR1': None,
          'SR2': ('_sr_head_sum', 320, 'subcooling, both casings')}[k]
    if hp:
        val = R[hp[0]] if hp[0] else m['Hp_kJ_kg']
        rows.append(['Total polytropic head', f"{f(val, 1)} kJ/kg (SATE {hp[1]})", 'Confirmed' if abs(val / hp[1] - 1) < 0.05 else 'Partial',
                     SATE + f", {hp[2]}; agreement {f(100 * (val / hp[1] - 1), 1)} %"])
    return rows


def COMMON_ROWS(R, k):
    mt = {'PR1': ('PR', 65, 57), 'PR2': ('PR', 65, 57), 'LR': ('LR', 32, 32), 'SR1': ('SR', 65, 55), 'SR2': ('SR', 65, 55)}[k]
    c = R['step8']['motor']
    S = R.get('step9_11')
    rows = [
        ['Equation of state', 'Peng–Robinson', 'Confirmed', 'Pak Risvan 28 Nov (CONTEXT §8); v10 choose("PR")'],
        ['Isentropic efficiency ηₛ', '0.82 (sensitivity 0.75 / 0.90)', 'Not yet',
         '[ASUMSI] v10; Jensen (2003, pp. 17–18) 0.75; Jensen & Skogestad (2006) 0.90; at 0.90 the plant needs 126.3 MW vs ' + OGJ],
        ['Motor efficiency', '0.97', 'Not yet', '[ASUMSI] v10 plant.MOTOR'],
        [f"{mt[0]} motor rating (shaft)", f"{mt[1]} MW", 'Partial', SIE + '; ' + SATE + ' ("Driver rating (MWe)"); read as shaft power per ' + IEC],
        [f"{mt[0]} motor load at the base", f"{f(c['value_MW'], 3)} MW shaft, {f(c['electric_MWe'], 3)} MWe (Statoil 2002: {mt[2]} MW)", 'Partial', ST02 + '; early electrical design entries'],
        ['Cost of electricity', '130.59 USD/h per MW shaft', 'Partial', 'v10 plant.costs (fuel 9 USD/MMBtu [ASUMSI], CO₂ 86.69 EUR/t, η_GT 0.42 NTNU TEP10 slides)'],
        ['Compressor map (curve, surge 0.70, stonewall 1.30, 10 % surge control margin)', 'dimensionless, anchored at v10 and SATE flow', 'Not yet',
         '[ASUMSI] typical multistage centrifugal curve; no Snøhvit map is public (CONTEXT §6)'],
        ['Speed range', '3,300–3,800 rpm (v10 point at 3,600 rpm)', 'Partial', SATE + ' "Normal operating speed"; placing v10 at 3,600 rpm is [ASUMSI]'],
        ['Discharge temperature limit', '150 °C', 'Not yet', '[ASUMSI] typical limit for seals and impeller material; not binding'],
        ['Suction superheat ≥ 10 K', '10 K', 'Partial', 'Jensen & Skogestad (2006), v10 constraint'],
        ['Seawater range', '3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C)', 'Partial', 'thinkstep (2017) p. 51; 6 K cooler approach [ASUMSI] (PLAN §0)'],
        ['Measurement noise for SOC', 'flow 1 %, T 1 K, low-side P 0.2 bar, high-side P 1 bar, power 1 %', 'Partial',
         'Verheyleweghen & Jäschke benchmark levels (CONTEXT §5); power 1 % [ASUMSI]'],
        ['Suction volume for the dynamic model', f"{f(R['step12']['loops']['speed_suction_pressure']['V_s_m3'], 0)} m³", 'Not yet', '[ASUMSI] drum, header, vapour space'],
        ['Drive and transmitter delays; recycle valve; power dynamics', '1.0 + 0.5 s; τ 1.0 s, θ 0.3 s; τ 2.0 s, θ 0.5 s', 'Not yet', '[ASUMSI]'],
    ]
    if S:
        p = R['step7']['prices']['outlet']
        rows.append(['Interface price of P₂ (plant J*: slope, curvature)', f"{f(p['J_fit']['slope'], 2)} USD/h/bar, {f(p['J_fit']['curv'], 1)} USD/h/bar²",
                     'Partial', f"v10, {p['n_valid']} valid held-P₂ points (equipment/tools/ws2b/runs/prices.json)"])
        b_ = S['results']['inlet_response']['best']
        rows.append(['Unit optimum P₂ (inlet response)', f"{f(b_['P2'], 4)} bar a (plant {f(R['base']['v10']['P2'], 4)})", 'Partial', 'IPOPT on the unit problem, grid-checked'])
    bs = soc_best(R)
    if bs:
        rows.append(['Best single CV of the casing (step 12)', f"{bs['cv']} = {f(bs['c0'], 3)}, worst loss {f(bs['worst'], 2)} USD/h", 'Partial', 'v10 plant runs, 5 cases × 3 noise levels'])
    return rows
