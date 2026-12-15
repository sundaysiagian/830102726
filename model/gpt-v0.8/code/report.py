"""Refresh calculated tables in MODEL.md and selected sensitivity cells from results."""
from basis import ROOT
import json,csv
from collections import Counter
def read(n):return json.loads((ROOT/'results'/(n+'.json')).read_text(encoding='utf8'))
def join(vals,fmt='.4f'):return ' / '.join(format(v,fmt) for v in vals)
def update():
    path=ROOT/'assumptions.csv'
    with path.open(encoding='utf-8-sig') as f:
        reader=csv.reader(f);head=next(reader);rows={r[0]:r for r in reader if r and not r[0].startswith(('V6_','V7_','V8_'))}
    def add(key,value,unit,basis,impact='open',status='Unconfirmed'):
        rows[key]=[key,value,unit,status,basis,impact]
    for k,pair in read('sensitivity').items():
        def effect(r):
            if k=='C1_UA':return f"{r['minimum_water_kg_s']:.6f} kg/s C1 LMTD water" if r['feasible'] else 'no solution'
            if r['ok']:return f"{r['change_MW']:+.6f} MW"
            return 'rejected ('+r.get('reason','replay')+')'
        loss=' / '.join(effect(q) for q in pair.values())
        if k in rows: rows[k][-1]=loss
        elif k.startswith('P_'):
            index='P_PR_H P_PR_M P_PR_L P_LR_H P_LR_L P_SR_H P_SR_L'.split().index(k)
            add(k,read('integrated')['input']['P'][index],'bar abs','scenario_pressures component',loss)
        else:
            index='feed_xCH4 feed_xC2 feed_xC3 feed_xN2'.split().index(k)
            add(k,read('integrated')['input']['x'][index],'mol/mol','J06 nominal with proportional renormalisation of other species',loss,'Partial')
    rows['scenario_pressures'][-1]='see P_ rows. SR intermediate reoptimized'
    rows['feed_x'][-1]='see feed_x component rows'
    for k,pair in read('interaction_sensitivity').items():
        add('kij_'+k,read('binary_regression')['summary'][k]['kij'],'dimensionless','N74 and V07 as applicable. See binary_regression.json',' / '.join(f"{q['change_MW']:+.6f} MW" for q in pair.values()),'FITTED')
    add('recovery_bounds','7-9.1 2.7-3.41 2.1-2.7 2-3','bar abs','trial A B L S pressure brackets for target recovery')
    add('PR_band_clearance',.1,'fraction','avoid ends of common interval in pressure recovery')
    add('HP_outlet_P',62,'bar abs','zero pressure loss approximation')
    add('HAV_operating_pct','53 35 11','% basis unspecified','HAVno pp.9 and 14','separate hypotheses only in SR_diagnosis.json','Partial')
    add('HAV_model_pct','53 36 11','% basis unspecified','HAVno p.25','separate hypotheses only in SR_diagnosis.json','Partial')
    add('ambient_reference',1.01325,'bar abs','standard atmosphere used as convention for local gauge conversion','conversion only','Partial')
    add('C1_partial_load_offset',1e-6,'fraction feed','stay below segmented numerical upper bound','numerical guard')
    for n,suf in [(2,'NG'),(3,'MR'),(4,''),(5,'')]:
        for k,d in read('C'+str(n)).items():
            add('UA_'+k+suf,d['UA_MW_K'],'MW/K','sized from trial duties and approaches. No hardware data')
    with path.open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f);w.writerow(head);w.writerows(rows.values())
    new_rows={'zero_N2_C3','zero_C1_C3','zero_C2_C3','P26_deltaT','P26_volume','P26_LNG','EQ20_design','ST19_SP','water_pressure','R3_crossfeed','ST19_total','joint_derate','line_fraction','propane_k_trials','flow_sensor_probes','phase_test_grid','diagnostic_volume','water_check','C6_reserve','PR_flow_screen','R3_hypothesis','R3_assay','R3_hypothetical_capacity','coupled_load','coupled_step','ratio_trim_limit','slope_probes','R3_alternate_assay'}
    return Counter(r[3] for r in rows.values() if r[0] not in new_rows and not r[0].startswith('V6_'))
def main():
    counts=update()
    path=ROOT/'BASE_v02.md'
    prefix=path.read_text(encoding='utf8').split('<!-- results -->')[0].strip()
    out=[]
    def p(s):out.append(s.strip()+'\n')
    def tab(head,rows):
        h=head.split('|')
        t=['|'+head+'|','|'+'---|'*len(h)]
        for row in rows:
            assert len(row)==len(h),row
            t.append('|'+'|'.join(str(v) for v in row)+'|')
        p('\n'.join(t))
    a=read('integrated');b=read('balances');o=read('optimum');fix=read('fixed_cores');sol=o['solution']
    op=read('operation');rest=read('restoration');held=read('fixed_holds');qa=read('operating_audit')
    v=read('validation');r=read('binary_regression');sc=read('soc'); diag=read('SR_diagnosis')
    p("""<!-- results -->

## Decision for the control study

Use the **fixed cryogenic exchanger** case for the first two mass-ratio references. The optimum changes when new heat-transfer areas are allowed. Keep the third valve shut in this model. A positive flow would require evidence for a component-balanced withdrawal. The remaining results are predictions under explicit assumptions. They have no status as field setpoints.

The plant boundary starts after pretreatment. Gas passes a seawater cooler and plate-fin precooling A, crosses an external scrub and fractionation boundary, then passes B, coil-wound liquefaction L and coil-wound subcooling S. Export is high-pressure cold product. Expansion of that product, nitrogen rejection, end flash, pretreatment and power generation are outside. J03 Fig. 3.2 supports separate gas and refrigerant paths in A and B. Use distinct bundles with common manifolds. The shorter OGJ account leaves column placement less clear. HAV establishes an SR receiver and expansion route. Its operating pressures are local observations. See sources.md for evidence and disagreements. The calculation does not establish the as-built valve routing.""")
    tab('Nominal problem|Net shaft MW|SR intermediate bar(a)|LR/NG|SR/NG',[
        [n,f'{mw:.6f}',f'{pm:.5f}',f'{rl:.7f}',f'{rs:.7f}'] for n,mw,pm,(rl,rs) in [
        ('Reference design',a['net_MW'],15,fix['ratios']),
        ('Six conductances and evaporation pressures fixed',rest['nominal']['net_MW'],rest['nominal']['mid_bar'],rest['nominal']['ratios']),
        ('Five-variable thermal redesign',o['replay']['net_MW'],sol['u'][4],sol['ratios'])]])
    p("""## A | Inputs and evidence

Order is methane, ethane, propane, nitrogen. The feed is a generic four-species composition applied to early design rates. The scrub removes only an equivalent net propane flow of 3.720833 kg/s. Its outlet is assigned a 6 K temperature drop. No C4+, column mass transfer or purity guarantee is represented. Component molar rates follow nᵢ = m xᵢ / ΣxⱼMⱼ. For SR, xCH₄ = (50/0.0160428)/(50/0.0160428 + 40/0.03006904 + 10/0.02801348). Other mixtures use the same normalization. See basis.json for the source-table flows before solving new circulation rates.""")
    tab('Stream ID|bar(a)|°C|kg/s|mol/s|Mole fractions',[[key,f"{u['p_bar']:.5g}",f"{u['T_C']:.3f}",f"{u['kg_s']:.4f}",f"{u['mol_s']:.3f}",join(u['x'],'.7f')] for key in ['NG.in','NG.0','NG.A','NG.scrub','NG.B','NG.L','NG.S','PR.0','LR.0','SR.0'] for u in [b['streams'][key]]])
    e=read('E5_energy')
    p(f"""The published E.5 split leaves +23.928889 kg/s at A and +12.704444 kg/s at B, or +36.633333 kg/s across PR. Replaying the rows at the documented proxy pressures yields A, B, SW1 and SW2 residuals of {join([q['residual_MW'] for q in e.values()],'+.4f')} MW in order, positive for excess listed hot duty. E5_energy.json contains the terms. SW2 leaves PR at 10°C while A lists 12°C. These inputs come from a model with uncertain pressure and inventory context. A residual here does not establish a measured leak. Solve each circulation by heat balance instead of copying these rates.

The approximate 43 barg line becomes 44.01325 bar(a) by adding the conventional 1.01325 bar. Retain the digits to reproduce the conversion. Measured accuracy is much lower. LR at 4 bar and −56°C has a calculated dew margin of {fix['source_pressure_screen']['L']['superheat_K']:.4f} K. The −155°C product at 62 bar is a trial specification. OGJ describes −155°C at 60 bar before expansion. The model has no pressure drop.
    
## B | Validation results

Use Peng–Robinson for a single fugacity and energy model covering hydrocarbon liquid and vapour. Pressure follows RT/(v−b) − a/[v(v+b)+b(v−b)]. For each composition the physical cubic root has Z>B, with B=bP/RT. Choose the lower Gibbs root for a homogeneous trial. Wilson-seeded tangent plane trials test stability. An unstable state starts a fugacity iteration with the Rachford–Rice sum Σzᵢ(Kᵢ−1)/(1+β(Kᵢ−1))=0 for phase material closure. A single-phase indicator is not a measured vapour quality. Two starting directions cannot guarantee global stability.

With L=ln[(Z+(1+√2)B)/(Z+(1−√2)B)]/(2√2), departures are Hᴿ=RT(Z−1)+(Ta′−a)L/b and Sᴿ=R ln(Z−B)+a′L/b. Ideal terms integrate the fluid-record ideal heat capacities and Cp/T, including −RΣxᵢ ln xᵢ and −R ln(P/P₀) in entropy. Use phase mole weights for mixture enthalpy, entropy and volume. Properties and original record keys are in properties.json. HEOS uses its own residual model. Compare changes relative to each model's same-composition state at 298.15 K and 1 bar to remove arbitrary reference offsets. The following maxima are absolute percent errors. Compare thermodynamic changes per mole. Density is molar.""")
    tab('Fluid|Checks|Δh %|Δs %|Density %',[[k,d['n'],*[f'{d[q]:.3f}' for q in ('dh_J_mol','ds_J_molK','rho_mol_m3')]] for k,d in v['max_abs_percent'].items()])
    tab('Binary|Train / test|FITTED k|Leave-one-out range|Test pressure AARD, zero → fitted %|Test y MAE',[
        [k,f"{u['fitted_train']['N']} / {u['fitted_test']['N']}",f"{u['kij']:.8f}",join([min(u['leave_one_out']),max(u['leave_one_out'])],'.6f'),f"{u['zero_test']['pressure_AARD_percent']:.3f} → {u['fitted_test']['pressure_AARD_percent']:.3f}",f"{u['fitted_test']['vapour_MAE']:.6f}"] for k,u in r['summary'].items()])
    p("""The independent CoolProp PR bubble temperature at 4.11325 bar was 121.299 K with zero interactions, against 121.297 K from the custom cubic. Both placed the 119 K SR check on the dense branch. Fitting binary pressures changed the bubble point to 115.973 K, versus 115.578 K from HEOS. At 119 K the predicted vapour mole fraction is 0.0234524 versus 0.0258467, an absolute difference of 0.2394 percentage points. Density error fell from about 165% to 10.617%. The HEOS value still falls outside the leave-one-out corner predictions. Agreement improved without fitting this ternary point. The result remains sensitive to the reference model and the nitrogen–ethane extrapolation.

HAV lists 53/35/11 with no mass or mole basis. Those numbers sum to 99. At its approximate −157°C receiver temperature, the current PR calculation gives vapour fractions of 0.00137 for the J03 basis, 0.00652 for a normalized mass interpretation and 0.06475 for a normalized mole interpretation. The separate 53/36/11 simulation entry cannot resolve the ambiguity. See SR_diagnosis.json for the five hypotheses and six-start checks.

![Bubble and split comparison](figures/SR_phase_check.png)

The following diagnostic keeps the SR return at −83°C. The 384-interval profile is refined at local minima by a scalar search. The measured receiver pressure used as a uniform evaporation pressure would give an internal temperature cross even though the outlet end has a positive gap. A nonpositive gap rejects the heat-transfer design before any logarithmic mean is formed.""")
    tab('SR bar(a)|Cold terminal K|Minimum K|2 K required',[[q['P_bar'],f"{q['cold_terminal_K']:.4f}",f"{q['min_K']:.4f}",'pass' if q['min_K']>=2 else 'fail'] for q in read('SR_pressure')])
    p('![SR temperature approach](figures/SR_pressure.png)')
    p("""## C | Equipment and decisions

The equipment tables group the supervisor's steps by purpose. The stream IDs in balances.json define steps 1 and 2. The equations and alternatives below cover step 3. The control table maps steps 4–6. Economics and constraints cover steps 7–8. Steps 9–11 use the C1 maps and the joint problem in E. Step 12 uses the disturbance results in F. A joint test does not close an outstanding equipment-specific test.

### C1 | Feed cooler

At 62 bar the hot duty is m(hin−hout). The water balance gives Tw,out = Tw,in + 250 Q / mw for Q in MW and cp = 4 kJ/kg/K. Minimize water consumption at 12°C gas, at most 10 K water rise, 2 K minimum approach, 100–1200 kg/s and 50–100% of 0.88 MW/K. For a first design use the end-temperature log mean. At the water optimum determine the needed bank fraction by equality. The NLP treats online area as available capacity, so a reported strictly positive capacity slack is permitted. For operation use the sum of segment duties divided by their local logarithmic mean temperature differences. Recompute the gas enthalpy at each node. The water cap directly gives a lower bound. If it leaves inadequate UA, solve for the larger water rate by scalar root finding. Water intake temperature is a disturbance throughout.""")
    c=read('C1');ct=c['nominal'];su=qa['segmented_C1']['nominal']
    cseg=read('segmented_C1')
    p(f"""Three IPOPT starts at tolerance 1e−9 gave {ct['water_kg_s']:.6f} kg/s for {ct['Q_target_MW']:.6f} MW. The scalar check differs by {c['verification_difference']:.3e} kg/s. Operating the end-mean solution reproduces {join(ct['operation_C'],'.6f')} °C gas and water. The segmented calculation needs {100*su['fraction']:.4f}% of available conductance in place of the end-mean {100*ct['fraction']:.4f}%. See C1.json, C1_contour.png and C1_cost.png for the initial design and held-water trials. Use operating_audit.json for the final water schedule. No pump power curve is assumed.

As a separate check, IPOPT also solved the segmented two-variable problem from three starts in each of nine cases. Use a 384-interval area sum, capacity inequality, 385 gap constraints, the water outlet cap and bank and valve limits. The decision variables are water divided by 300 kg/s and available fraction. The objective uses the scaled water flow. The largest difference from scalar sizing across feasible cases is {max(abs(t['error_kg_s']) for t in cseg.values() if 'error_kg_s' in t):.3e} kg/s. Re-solving outlet temperature with fixed water and the required online area gives maximum target error {max(abs(t['operating_C']-12) for t in cseg.values() if 'operating_C' in t):.3e} K. The gas target and either the water outlet limit or the installed conductance determine the operating point after minimum required area is selected. No spare C1 coordinate is assigned to an economic measurement combination in this reduced setting. See segmented_C1.json for multipliers and all attempts.

![Segmented feed cooler](figures/C1_segmented.png)

### C2–C5 | Shared cascade loads

Two separate plate-fin services at each pressure level represent the gas path (C2) and the other high-pressure refrigerants (C3). L removes heat from the scrubbed gas and SR. S takes the gas and its own SR supply to the cold end. Each bundle also cools its own high-pressure refrigerant. The pressure levels, inventory and hot exit targets fix the external demand. Eliminate the internal circulation analytically from m = Qexternal / (hreturn − hHP,in + wrecovered). This follows by moving the high-pressure self-cooling duty across the first law. Calculate S, L, B and A in that order to include all downstream flows. Solve each parallel PR branch separately and mix by enthalpy.

At each common fraction of hot temperature change, flash every stream. Sum hot enthalpy changes starting at the cold end. Flash the low-pressure refrigerant at hcold,in + Q/m. Pinch means the lowest hot temperature less the cold temperature over the profile. This coordinate assumes prescribed relative hot temperature progress. The resulting UA uses the minimum hot temperature as the composite driving temperature. It is a conservative equivalent conductance for this profile, with no individual film resistances. It cannot identify actual area allocation.

The design uses 96 intervals, checked at 24, 48 and 192. With the selected m and UA fixed, re-solve a common outlet temperature shift. Position is fraction of transferred heat from the cold end. UA values are derived sizes under Unconfirmed inputs. The six 96-interval values remain fixed in F.""")
    rows=[]
    for n in range(2,6):
        for k,d in read('C'+str(n)).items():
            rows.append([f'C{n} {k}',*[f"{d[key]:.5f}" for key in ['m_kg_s','m_mol_s','Q_MW','UA_MW_K','min_K','pinch_fraction_from_cold']],f"{d['fixed_UA_shift_K']:+.2e}"])
    tab('ID|Cold kg/s|Cold mol/s|Duty MW|UA MW/K|Pinch K|Position|Closure K',rows)
    tab('Bundle|Load −0.2% ΔK|Load +0.2% ΔK|Cold flow −0.2% ΔK|Cold flow +0.2% ΔK',[[k,*[f"{u[q]['outlet_change_K']:+.5f}" for q in ['load-1','load1','cold_flow-1','cold_flow1']]] for k,u in fix['local_responses'].items()])
    p("""These are local, isolated fixed-UA tests on a 24-interval mesh. See fixed_cores.json for the return temperatures and pinch. Full profiles are in figures/C2_profiles.png through C5_profiles.png. A common cold-end shift cannot represent independently varying product and refrigerant outlets. Separate C2 and C3 economic optima would count the same refrigeration capacity twice.

### C6–C10 | Cooling, compression and expansion

C6 balances each refrigerant cooler against a 6 K rise in water temperature and a process outlet 6 K above the incoming sea. The four services are PR aftercooling, LR aftercooling, SR intermediate cooling and SR final cooling. A phase flash determines condensation. Changing an evaporation pressure or flow changes the required cooling area. No four fixed conductances have been proved for these off-design cases.""")
    tab('Reference water duty|MW|Water kg/s|Minimum K|UA MW/K|Cold-end heat fraction at pinch',[[name,*[f"{d[key]:.5f}" for key in ['duty_MW','water_kg_s','min_gap_K','profile_UA_MW_K','pinch_fraction']]] for name,d in b['water'].items()])
    p(f"""C7 uses an isentropic reference discharge at the specified pressure and specific shaft input (h₂s−h₁)/0.82. The real discharge follows from PH inversion. PR admits the A return after its first compression section. LR has one equivalent section. SR uses two sections with intercooling. Electrical input equals shaft input divided by 0.97. Liquid suction is rejected. The reference dry inlet volumes B, L and S are {join([b['streams'][k+'.dry']['V_m3_s'] for k in 'BLS'],'.3f')} m³/s. B07 gives design values 36 / 42 / 42 m³/s. Stage equivalence and density errors limit this comparison. No speed, surge or head envelope was enforced.

C8 uses h₂=h₁ for every JT reduction. The pressure difference is prescribed by the cycle. Level-valve authority, stroke and Cv remain unknown. Each final expansion is distinct from the proposed upstream ratio valve. The latter is an ideal mass-flow actuator with negligible modelled loss. C9 recovers 0.76(h₁−h₂s) in the SR liquid leg down to 10 bar before the last JT valve. The reference credit is {a['recovery_MW']:.6f} MW. No downstream product-expander credit enters. C10 recombines the receiver phase flows into the cold duty boundary. Its split is {b['drums']['SR receiver']['liquid_kg_s']:.5f} kg/s liquid and {b['drums']['SR receiver']['vapour_kg_s']:.5f} kg/s vapour. The knockout liquid rates at dry returns are zero. Vessels impose component conservation, equilibrium and inventory constraints. Their levels have no independent steady-state economic degree of freedom here.""")
    tab('C8 path|Δp bar|Vapour mol fraction|Δh kJ/kg',[[k,f"{d['delta_p_bar']:.4f}",f"{d['molar_quality']:.7f}",f"{d['dh_kJ_kg']:.2e}"] for k,d in b['valves'].items()])
    p("""### C11 | Three proposed controllers

![Valve and reference locations](figures/ratio_control_locations.png)

A local NG mass flow transmitter drives a ratio station before each exchanger. Multiply by R, clamp to the candidate range and give that target to a refrigerant flow controller with its own flow measurement. Only one valve moves per ratio. Reference rates are both 170.473889 kg/s because this boundary has no net gas withdrawal between L and S. The references below apply to the fixed conductances. See ratio_control_redesign.png for the separate design case.""")
    tab('ID|Measured reference|Single valve and controlled flow|Ratio kg/kg|Flow kg/s|Assumed bounds kg/s',[
        ['R1','NG.B before L','FV-L on LR.B entering L',f"{fix['ratios'][0]:.7f}",f"{a['flows'][2]:.5f}",'100–200'],
        ['R2','NG.L before S','FV-S on SR.L entering S',f"{fix['ratios'][1]:.7f}",f"{a['flows'][3]:.5f}",'85–175'],
        ['R3','Total PR circulation','FV-27 on proposed external addition to PR','0 by balance','0','locked shut']])
    p("""R1 feeds forward gas load into the liquefier, which also carries SR cooling demand. R2 responds to product subcooling duty. Both flows circulate back through compression, so neither is a make-up flow. The reference alone cannot capture changing composition. Let the relevant outlet-temperature controller trim each ratio setpoint. A low approach or low superheat selector must take precedence over that trim. The actual stroke directions and achievable pressure differences need valve data.

For R3 the project names System 27. A source stream ID, assay, pressure and loss route are NOT FOUND. Total PR circulation is a proposed reference, measured where all PR returns have combined. It is a proxy for loss only if loss tracks throughput. Conservation requires m₂₇ = mremoved and m₂₇ w₂₇,ᵢ = Σ mremoved,j wj,ᵢ for each component. A same-rate bleed of ordinary PR fails when its composition differs. The closest feasible proposal is inventory trim on a measured matched loss with a composition check. Maintain zero inflow until a balancing path is identified. There is no meaningful nonzero R3 optimum, disturbance schedule or economic loss comparison.

## D | Integration and plausibility

Shared stream IDs carry rate, composition, temperature and pressure between units. Analytical elimination of the recycle balances is possible because terminal temperatures are specified. There is no unreported tear-stream correction. The external scrub duty includes its net export at the surrogate cut state. Positive W enters a unit and positive Q leaves. Each row tests inlet enthalpy flow + W − Q − outlet enthalpy flow. See balances.json for all units and optimum_balances.json for the redesign.""")
    tab('Envelope|Mass residual kg/s|Energy residual MW',[[k,f"{u['mass_kg_s']:+.3e}",f"{u['residual_MW']:+.3e}"] for k,u in b['cycles'].items()]+[['Overall',f"{b['global_mass_kg_s']:+.3e}",f"{b['global_residual_MW']:+.3e}"],['Largest absolute unit',f"{b['max_unit_mass_kg_s']:.3e}",f"{b['max_unit_residual_MW']:.3e}"]])
    au=read('audit')['balances']
    p(f"""{au['streams']} stream records serve {au['units']} balance nodes. The largest unit component residual is {au['max_abs_component_mol_s']:.3e} mol/s. The reference electrical loads are {join(a['motor_MW'])} MW against B07's 65 / 32 / 65 MWe ratings. Their sum is {sum(a['motor_MW']):.3f} MWe. Gross shaft work is {sum(a['shaft_MW']):.3f} MW versus the approximate early KU 150 MW compressor estimate. Net specific work is {a['kWh_t']:.3f} kWh/t at the HP boundary. LI's 243 kWh/t vendor claim has a different boundary and basis. Zero pressure drops, simplified losses and a high-pressure denominator may understate real specific energy.

Continuous operation implies {b['continuous_HP_Mt_y']:.4f} Mt/y of HP product against 4.3 Mt/y nameplate LNG. Neither availability nor downstream yield is known. No annual correction has been fitted. These checks support arithmetic closure and flag a scale discrepancy. They do not validate the model against a simultaneous operating point.""")
    p(f"""## E | Reduced plant optimisation

At fixed feed and a fixed high-pressure product target, minimize the sum of the three compressor shaft powers less SR expander recovery. Seawater pumping and external facilities are excluded. Terminal cooling duties determine the four circulating flows. Algebraically there are four aggregate rates, four return temperatures and one intermediate pressure. Four independent stage balances eliminate the rates, leaving five coordinates when exchanger sizing is free. PR branch splits follow their two bundle duties. The six UA values are outputs in that problem. The four active thermal bounds leave one economic coordinate locally. Inventory levels have no steady-state cost effect here. In the nominal fixed-core problem the four return specifications remove four of the five coordinates and the six individual UA equalities are checked afterwards. This count describes the reduced parameterisation. Speed, pressure, recycle, valve, inventory and header interactions still need a plant actuator count.

Use CasADi 3.8.2 and IPOPT, tolerance 1e−8, acceptable tolerance 1e−7, 140 iterations, zero bound relaxation, with a feasibility check below 2e−6 on constraint violations. Four nominal starts yielded {join([u['MW'] for u in sol['attempts']],'.7f')} MW. A warm A start improves the other three solutions. This is evidence of multiple basins. The interpolants in studies.py use Chebyshev nodes for smooth return enthalpy and compressor work. Flashes at the fixed hot targets provide the 36-interval interior gap inequalities in enthalpy form. The exact state replay changes the best objective by {o['delta_MW']:.3e} MW. The 384-interval check has minimum {min(u['min_K'] for u in read('audit')['nominal']['bundles_384'].values()):.8f} K.

Besides the 2 K minimum approach, require 2 K dry margin, PR liquid after cooling, at least 2 K of intercooling, R1 and R2 flow windows, the three B07 electrical limits and 12–26 bar SR intermediate pressure. Only the ratings have Confirmed plant design status. Equality multipliers for the eliminated state balances are unavailable. Signed variable-bound multipliers are in MW/K, positive for an upper bound. The associated constraint pairings are proposed supervisory actions.""")
    tab('Active return|°C|Bound|Multiplier|Thermal constraint and manipulated input',[[k,f"{sol['u'][i]:.6f}",d['side'],f"{d['lambda_signed']:+.7f}",['A warm approach → PR A supply flow','B superheat → PR B supply flow','L warm approach → FV-L via R1 trim','S warm approach → FV-S via R2 trim'][i]] for i,(k,d) in enumerate(sol['active'].items())])
    p(f"""The six fixed-core conductances at the independent nominal pressure check agree with their design values to {max(abs(m) for m in fix['design_UA_errors'].values()):.2e} MW/K. IPOPT gives {fix['solution']['u'][4]:.7f} bar, while direct scalar minimisation gives {rest['nominal']['mid_bar']:.7f} bar. The solution saves {a['net_MW']-rest['nominal']['net_MW']:.4f} MW relative to 15 bar. The redesign saves a further {rest['nominal']['net_MW']-o['replay']['net_MW']:.4f} MW but changes the thermal sizing.

The sensitivity rerun at 2.75 bar SR evaporation gives {read('audit')['high_SR_suction']['net_MW']:.5f} MW with changed sizing. Its 384-interval approach passes with the revised binary interactions. The prior version's rejection no longer applies. This lower cost demonstrates why the five-variable answer is conditional on the chosen evaporation pressures. Neither the design nor the pressure schedule establishes a global plant optimum.""")
    tab('42 × 43 slice|Grid best MW|Grid minus NLP MW',[[k,f"{u['grid_MW']:.7f}",f"{u['vs_NLP_MW']:+.3e}"] for k,u in read('grid_checks').items()])
    p("""The other coordinates remain at their selected optima. The contour maps and the cost and constraint margin plots use the same joint objective. Grey curves represent individual internal approach inequalities. The envelope takes the smallest normalized slack. These plots are conditional slices. A fully independent map in valve positions would require hydraulic data.

### Coupling screen

At each cut, estimate the marginal work of the other blocks per kg/s by a one-sided or centred 0.001 K step around the corresponding optimal return. Minimize direct local work plus that unit price times circulation. Re-evaluate the total objective and all inequalities along the cut. A change over 1% in flow or cost, or a switch of active bound, would reject separability.""")
    tab('Cut|Price MW per kg/s|Bound at 70 / 100 / 130% price|Max absolute flow change %|Max absolute cost change %',[
        [k,f"{d['marginal_MW_per_kg_s']:.7f}",' / '.join(t['active_bound'] for t in d['trials']),*[f"{max(abs(t[key]) for t in d['trials']):.3e}" for key in ['flow_change_percent','global_cost_change_percent']]] for k,d in read('coupling').items()])
    p("""All three cuts are pinned at the same active bound. Small changes here do not establish linearity because a downstream circulation alters several upstream duties. Retain the joint objective. The screen excludes individual bundle splits, NG enthalpy interfaces, water allocation and simultaneous movement of upstream variables. The full interface-by-interface acceptance test remains open.

## F | Plantwide control and disturbances

Keep mass-flow control inside the temperature loops. The table gives the proposed allocation. A saturation or override signal goes back to the supervising integrator for tracking. A minimum selector on admissible throughput handles cooling or driver limits when local trims are exhausted. Control moves are conceptual until a cause-and-effect and actuator review verifies the hardware.""")
    tab('Item|Primary disturbance|Proposed manipulated variable|Controlled variable and override',[
        ['C1','Feed rate, temperature, composition, sea','Water valve, online banks','Gas 12°C and water rise ≤10 K. Reduce feed if both resources saturate'],
        ['C2','NG load and scrub state','PR gas-bundle branch flow at A and B','Gas −21 and −53°C with gap and dry-return selectors'],
        ['C3','LR, SR and PR loads','PR refrigerant-bundle branch flow at A and B','Refrigerant outlet targets with A approach and B dry-return overrides'],
        ['C4','NG composition and SR demand','R1 trim on FV-L','Gas −80°C with L approach and dry-return limits'],
        ['C5','NG duty and SR composition','R2 trim on FV-S','Gas −155°C with S approach and dry-return limits'],
        ['C6','Sea and compressor discharge','Water valve per service','Track sea +6 K and liquid PR. Area ceiling unknown'],
        ['C7','Circulation and evaporating pressure','Capacity or speed demand by train, SR split if available','Suction pressures and SR interstage pressure. Motor limits override throughput'],
        ['C8','Upstream state','Separate JT or inventory valve if installed','Liquid level for inventory service. No additional economic DOF'],
        ['C9','SR inlet state','No free setting with fixed discharge pressure','Recovery subject to admissible liquid state'],
        ['C10','Return quality','Drain when liquid exists','Level and dry compressor inlet. Zero nominal drain'],
        ['C11','Measured feed and inventory loss','FV-L, FV-S and FV-27 respectively','Two flow ratios and a zero-addition constraint']])
    p("""The A/B gas and refrigerant loads do not require identical off-design returns. The supervisory solver permits independent branch returns and mixes their enthalpies. The assumption that the PR train can regulate both evaporation levels with available capacity or side flow is unverified. No independent fourth ratio controller is proposed.

### Installed-area operating test

The six dry-return equations use target UA values from C2–C5. At fixed evaporation pressures sample each admissible return interval, bracket sign changes and choose the root nearest the design. Where that fails, seek pressure changes first in S, then L, B and A. Preserve S and L reference returns unless a ratio is held. For A and B intersect the feasible pressure intervals of both branches and choose a pressure near nominal with a 10% interior buffer. Unconfirmed trial ranges in bar(a) are A 7–9.1, B 2.7–3.41, L 2.1–2.7, S 2–3. Scalar roots use absolute tolerances of 1e−8 or 2e−8. For the resulting return flows minimize net work over the intermediate pressure using SciPy bounded minimisation at 1e−7 bar and compare with both endpoints and 24 bar. Thermal roots use 96 intervals and pinch rechecks use 192. C1 uses 384 intervals for operating water allocation. Water in C6 can still vary to meet approach targets. The result is a feasible pressure policy in this model. The search is restricted and failure of a bracket is not a proof of global infeasibility.

Flow changes by ±10%. Feed temperature changes to 27 or 33°C. Sea changes to 3 or 9°C. Ethane changes to 0.052 or 0.062, offset by methane. The composition excursions are Unconfirmed. No measured site range was found. The following table flags the first failure at fixed pressures. For recovered cases it shows the new evaporation pressures, net shaft demand, mass ratios and smallest electrical headroom.""")
    rows=[]
    for n,d in list(rest.items())+[('Sea+ limited',held['summer_trial'])]:
        first=op.get(n,{}).get('status','derated')
        if d['status']!='closed':
            rows.append([n,first,'—','—','—','—','—'])
            continue
        rows.append([n,first,join([d['pressures'][i] for i in [1,2,4,6]],'.4f'),f"{d['net_MW']:.4f}",join(d['ratios'],'.6f'),f"{min(d['driver_margins_MW']):.4f}",f"{d['C1_water_kg_s']:.3f}"])
    tab('Case|Fixed pressures|A / B / L / S bar(a)|MW|R1 / R2|Margin MW|C1 water kg/s',rows)
    trial=held['summer_trial'];f=held['summer_trial_fraction']
    p(f"""Only three of nine original cases met the target at fixed evaporation pressures. Eight of nine did so under the recovery policy. The +10% case leaves 1.392 MW on LR. At 9°C full feed needs {qa['segmented_C1']['Sea+']['at_max']:.6f} MW/K of C1 conductance at 1200 kg/s, exceeding 0.88. The end-temperature approximation predicts {(100*held['end_LMTD_fraction']):.4f}% of nominal feed. The segmented 96, 192 and 384 interval estimates are {join([100*g for g in qa['segmented_summer_fraction'].values()],'.6f')}%. A trial 0.000001 below the final limiting fraction gives {a['input']['F']*f:.5f} kg/s feed, {b['streams']['NG.S']['kg_s']*f:.5f} kg/s HP product and {trial['net_MW']:.5f} MW. This is a cooler-limited feasibility result at the assumed water valve and UA. It is not an operating limit for Hammerfest.

![Operating policy checks](figures/operating_cases.png)

The {len(qa['checks'])} distinct accepted computations in operating_audit.json include recovery, held-ratio variations and the derated trial. Largest absolute unit energy, component and overall energy residuals are {max(u['max_unit_MW'] for u in qa['checks'].values()):.3e} MW, {max(u['max_component_mol_s'] for u in qa['checks'].values()):.3e} mol/s and {max(u['abs_global_MW'] for u in qa['checks'].values()):.3e} MW. The largest change in conductance on the finer mesh is {max(u['max_abs_mesh_UA_MW_K'] for u in qa['checks'].values()):.6f} MW/K. The 96-interval residuals are numerical closure checks within a particular discretisation.

### Economic loss and ratio robustness

The first three numerical columns below compare held ratios against reoptimisation of the five-variable design problem using IPOPT. They allow conductance changes. Columns four to six compare the six-fixed-UA operating policy to the same recovery rule with either or both ratios held. Signed differences in those last columns can be negative because the reference pressure policy is not a full economic optimum. A dash means the comparison was unavailable or failed. For Sea+ the first three columns refer only to a relaxed gas outlet from the C1 end-mean approximation, approximately 12.368°C. It violates the strict target.""")
    def disp(val):return '—' if val is None else f'{val:.3f}'
    rows=[]
    for n,d in sc['scenarios'].items():
        keys=['R1','R2','both']
        loss=[d['ratio_losses'][k]['MW'] for k in keys]
        dif=[held['tests'][n].get(k,{}).get('delta_kW') for k in keys]
        rows.append([n,*[disp(1000*x if x!=None else None) for x in loss],*[disp(x) for x in dif]])
    tab('kW|R1 loss|R2 loss|Both loss|R1 Δ|R2 Δ|Both Δ',rows)
    p(f"""At low ethane the fixed R1 trial gives only 1.8523 K in L. Fixed R2, alone or with R1, gives only 1.5145 K in S. The thermal minimum is 2 K. This rules out a universal fixed-ratio recommendation for these cases. At high ethane both fixed ratios cost 303.5 kW in the redesign search. With six fixed UA values they cost 69.8 kW relative to the tested pressure schedule. Use measured feedforward with temperature and feasibility trims.

### One remaining pressure choice

For the five-variable study only, track the four disturbance-specific active thermal bounds first. The remaining measurement vector is [SR intermediate pressure in bar, ΔF/(0.1F₀), ΔTin/3 K, ΔTsea/3 K, ΔxC₂/0.005]. Let F contain the centred optimum slopes and four identity rows. H is [1, negative slopes], giving HF = 0 by construction. Evaluate the clipped pressure and reflash, using the disturbance-specific return solutions. The fitted H row is [{join(sc['H'],'.9g')}], with c set to {sc['pressure_reference_bar']:.6f} bar. This is predominantly a correction of roughly +0.549 bar per 3 K sea warming. It uses the same perturbations for identification and scoring, including the relaxed Sea+ condition. It is an in-sample demonstration. Measurement noise, uncertainty, switching penalties and fixed-UA economic SOC remain open.""")
    tab('Case|Optimum R1 / R2|Optimum mid bar|Fixed pressure loss kW|Hy loss kW',[[n,join(d['solution']['ratios'],'.6f'),f"{d['solution']['u'][4]:.6f}",*[f"{(1000*d[k]['loss_MW'] if abs(d[k]['loss_MW'])>1.e-10 else 0.):.6f}" for k in ['fixed_mid_bar','Hy']]] for n,d in sc['scenarios'].items()])
    p("""### Illustrative PI tests

Each isolated process uses a normalized accumulation dI/dt = u(t−θ) − I/τ, y = gI/τ. The local temperature gains use central fixed-area flow perturbations. Ratio flow gain is unity by assumption. The delay and holdup values in assumptions.csv are hypotheses. SIMC uses τc=θ, Kc=τ/(2θg), Ti=min(τ,8θ). For Ziegler–Nichols solve atan(τω)+θω=π, then use Kc=0.45√(1+(τω)²)/g and Ti=2π/(1.2ω). Integrate with Δt=θ/40 over 14τ with conditional integration and ±0.25 fractional saturation. Thermal steps correspond to 0.0005 relative flow and ratio steps to 0.1. IAE is the time integral of absolute normalized error. C1 gain uses the end-mean approximation. R1 and R2 test the redesign reference rates.""")
    tab('Loop|Gain|τ / θ s|SIMC Kc / Ti s|ZN Kc / Ti s|IAE SIMC / ZN s|Overshoot SIMC / ZN %',[
        [k,f"{u['gain']:.5g}",join([u['tau_s'],u['dead_time_s']],'.0f'),*[join([u[t]['Kp_fraction_per_output'],u[t]['Ti_s']],'.5g') for t in ['SIMC','ZN']],*[join([u[t][q] for t in ['SIMC','ZN']],'.3f') for q in ['IAE_normalized_s','overshoot_percent']]] for k,u in read('tuning').items()])
    p("""The comparison is for assumed single loops, with no coupled dynamic validation. The gas outlet and ratio loops are not simulated as a combined cascade. C6–C10 auxiliary controls and a nonzero make-up loop lack an identified dynamic model. See tuning.json and PI_comparison.png.

## G | Evidence coverage and reproducibility""")
    tab('Input register grouping|Rows',[[k,counts[k]] for k in ['Confirmed','Partial','Unconfirmed','FITTED']])
    p("""These are historical v0.2 register rows, including grouped inputs, individual sensitivity rows and alternative hypotheses. Source-table and property-record cells are referenced separately. Confirmation applies to a specific source use. A calculated value inherits any underlying assumptions. All economic and feasibility findings are conditional on Unconfirmed scenarios. Fitted interactions describe binary laboratory measurements only.

The original sensitivity study used −10% then +10% changes to reoptimised redesign shaft demand where computed. C1 uses water in kg/s. Temperature tests use percentages of the displayed Celsius scenario values. Composition sensitivity rescales the remaining mole fractions proportionally, unlike the disturbance test that offsets methane. The 36-point screening runs use two starts and a 96-interval replay, with a denser optimisation and 384-interval replay for the raised SR suction. Interaction tests use 192-interval replay. Failed trials retain their reasons. “Open” means no numerical effect has been calculated. See sensitivity.json, interaction_sensitivity.json and audit.json.

### Supervisor review

|Scope|Computed|Open|
|---|---|---|
|A and B|Source records, published-row inconsistencies, fitted pair data, PT, PH and PS checks, 24 HEOS comparisons|No complete operating data set. Validate propane interactions, ternary VLE and density near the receiver. Complete remaining primary-source and sentence-level checks|
|C1|Water NLP, map, closure, disturbances, segmented allocation and PI tests|Establish the share of site capacity and add pump cost. Assess measurement errors and a physical bank model|
|C2–C5|Six conductance designs, reference closure, local load and flow trials, joint NLP, grid and operating tests|Independent geometry, film and pressure drop data, per-service controls and economic tests|
|C6 and C7|Water balances, phase checks, adiabatic sections, motor checks and SR split|Fixed cooler hardware and water header, compressor maps, speed and full joint pressure optimisation|
|C8–C10|JT flashes, SR work recovery, receiver bookkeeping and dry suction|Valve authority, inventory paths, loss rates, actual expansion mode and operating constraints|
|C11|Two circulation references, three single-valve locations, ratio holds, makeup balance|System 27 identity and matched withdrawal, valve limits and coupled response|
|D–F|Shared states, balances, reduced multistart search, three coupling cuts, local measurement combination, assumed PI trials|Physical actuator count, all interfaces, remaining sensitivities, independent fixed-area optimisation and SOC, noise, dynamic identification|
|G|Reproducible project and checkpoints|Engineering acceptance remains open|

### Rebuild

Use 64-bit Python 3.11. From the extracted project root in PowerShell 7 or cmd run

    python -m pip install -r requirements.txt && python code/run.py

The numerical calculation uses the archived transcriptions and installed property records. No online source lookup occurs on rerun. CasADi/IPOPT ran successfully. SciPy is used for scalar roots and independent bounded searches. First-time Numba compilation adds overhead. Use a writable folder for the output files. Source review and document retrieval are curated steps. The delivered checksum manifest covers the as-shipped files and is not rewritten by the scientific run. Minute solver and plot differences can change hashes after a rerun.

Use PROGRESS.md first. Read sources.md with search.md and opened_urls.md. Prior version material in METHOD_v01.md is retained for the rationale only. The current numerical references are the JSON files alongside this report. All figures are generated from those calculations or their associated numerical routines. This research model is unsuitable for setting live plant operating targets.""")
    path.write_text(prefix+'\n\n'+'\n'.join(out),encoding='utf8')
if __name__=='__main__':main()
