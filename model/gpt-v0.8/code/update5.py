"""Current engineering review and audit tables."""
from validate5 import *
import re
def line(x,d=3):return '—' if x is None else format(x,f'.{d}f')
def make_joint(j,b):
    records=[]
    for k,v in j.items():
        a=v['opt']['success'];c=v if a else b[k][-1]
        best=c['opt'] if a else c['candidate']
        assert best['success']
        base=v['request'];status='Requested' if a and v['C1_requested']['feasible'] else ('C1 limit' if a else 'Feed scan')
        r=dict(name=k,status=status,feed_pct=100*base['F']/feed,water=base['water'],temp=base['feedT'],x=base['X'][1],
            used_pct=100*(v['operated']['F']/feed if a else c['feed_fraction']),net_MW=best['net_MW'],
            R1=best['ratios'][0],R2=best['ratios'][1],gap=best['audit']['min_gap'],superheat=best['audit']['min_sh'],
            fixed_kW=c['fixed_R12'].get('delta_kW'),scheduled_kW=c['pressure_H'].get('delta_kW'))
        assert min(r['gap'],r['superheat'])>1.99998 and r['scheduled_kW']>=-.005
        if r['fixed_kW'] is not None:assert r['fixed_kW']>=-.005
        records.append(r)
    save_csv('combined_actions',' '.join(records[0]),[list(t.values()) for t in records])
    return records
def plots(s,rec):
    ink='#153850';blue='#27618a';green='#007c72';orange='#b3531b'
    fig,(a,b)=plt.subplots(1,2,figsize=(11.4,5.2),layout='constrained',gridspec_kw={'width_ratios':[1.45,1.]})
    ns=list(s);y=np.arange(len(ns));q=list(s.values())
    for key,txt,co,offset in [('scheduled','Scheduled',blue,-.16),('local','10 K per service',green,.16)]:
        a.barh(y+offset,[v[key]['m3_h']/1000 for v in q],height=.29,label=txt,color=co)
    a.axvline(51,color=orange,lw=1.5,ls='--');a.set(yticks=y,yticklabels=ns,xlim=(0,54),xlabel='Discharge  (thousand m³/h)',title='Five modelled cooling services')
    a.invert_yaxis();a.legend(loc='lower right',fontsize=8)
    for k,txt,co,mk in [('previous','Old 16°C ceiling',orange,'o'),('local','10 K per service',green,'D')]:
        b.scatter([v[k].get('rise_K',np.nan) for v in q],y,marker=mk,c=co,s=42,label=txt)
    b.axvline(10,ls='--',lw=1,color=ink);b.set(yticks=y,yticklabels=ns,xlim=(5.5,13.7),ylim=(len(ns)-.5,-.5),xlabel='Rise at combined return  (K)',title='Effect of the control rule')
    b.legend(loc='upper left',fontsize=8)
    for ax in (a,b):ax.grid(axis='x',alpha=.15);ax.set_axisbelow(True)
    fig.supxlabel('Constant water heat capacity. Dashed lines mark the site limits. Other site users are excluded.',fontsize=9)
    fig.savefig(ROOT/'figures/site_water.png',dpi=170);plt.close(fig)
    fig,(a,b)=plt.subplots(1,2,figsize=(11.5,6.65),layout='constrained',gridspec_kw={'width_ratios':[1.05,1.]})
    y=np.arange(len(rec));labels=[]
    for i,r in enumerate(rec):
        labels.append(f"{r['feed_pct']:.0f}%    {r['water']:.0f}°C    {r['temp']:.0f}°C    {100*r['x']:.1f}%")
        c=green if r['status']=='Requested' else orange
        a.plot([r['used_pct'],r['feed_pct']],[i,i],color=c,lw=2.)
        a.scatter(r['feed_pct'],i,facecolor='white',edgecolor=ink,s=50,zorder=3)
        a.scatter(r['used_pct'],i,c=c,s=28,zorder=4)
        if r['status']!='Requested':a.text(r['used_pct']-.55,i,f"{r['used_pct']:.1f}",ha='right',va='center',size=8,color=c)
        if r['fixed_kW'] is None:b.text(4,i-.11,'No accepted fixed pair',va='center',size=8,color=orange)
        else:b.scatter(max(0.,r['fixed_kW']),i-.13,s=32,c=blue,marker='D')
        b.scatter(max(0.,r['scheduled_kW']),i+.13,c=green,s=36)
    for ax in [a,b]:
        ax.set_yticks(y);ax.set_ylim(len(rec)-.5,-.85);ax.set_axisbelow(True);ax.grid(axis='x',alpha=.18)
        for l in [3.5,7.5,11.5]:ax.axhline(l,lw=.8,color='#c7d2d9')
    a.set(yticklabels=labels,xlim=(81,112),xlabel='Feed as a percentage of nominal',title='Requested  ○   and accepted  ●')
    b.set(yticklabels=[],xlim=(-3,74),xlabel='Excess net shaft demand  (kW)',title='◆  Fixed pair        ●  Scheduled pressure')
    fig.supxlabel('Rows list requested feed, sea temperature, feed temperature and ethane mole percent. Each comparison uses the accepted rate.',fontsize=9)
    fig.savefig(ROOT/'figures/combined_controls.png',dpi=170);plt.close(fig)
def main():
    inte=read('integrity');nom=inte['nominal'];rr=read('reviewed')
    j=read('joint_cases');b=read('recovery_cases');rec=make_joint(j,b)
    a=read('site_water');ws=a['cases'];w=ws['nominal'];sm=read('summer_water');r3=read('makeup_routes')['nominal']
    g=read('gerg_compare');tests=read('binary_regression')['summary'];m15=read('independent')['M15']
    plots(ws,rec)
    count=read('review_audit')['counts']
    accepted=sum(v['status']=='Requested' for v in rec)
    fixed=[v['fixed_kW'] for v in rec if v['fixed_kW'] is not None]
    worst=max(v['scheduled_kW'] for v in rec)
    unit=np.max([v['unit_max'] for v in inte.values()],axis=0);ext=np.max(np.abs([v['plant'] for v in inte.values()]),axis=0)
    aa=rr['nominal']['opt']['replay'];rat=nom['ratios']
    final=dict(requested=accepted,reduced=len(rec)-accepted,fixed_accepted=len(fixed),fixed_max_kW=max(fixed),pressure_max_kW=worst,
        direct_checks=len(rec),mass_unit=unit[0],component_unit=max(unit[1:5]),energy_unit=unit[5],plant_max=ext,
        combined=rec,case_counts=count)
    dump('audit5',final)
    lines=[]
    def p(v):lines.append(v.strip())
    def table(h,vals):
        z=['|'+h+'|','|'+'---|'*(h.count('|')+1)]
        for row in vals:
            assert len(row)==h.count('|')+1
            z.append('|'+'|'.join(str(v) for v in row)+'|')
        p('\n'.join(z))

    phase=read('valve_phase')
    p(f"""## v0.5 | Operating decision

The nominal six-conductance case delivers {w['annual']['hp_kg_s']:.6f} kg/s at −155°C and 62 bar absolute using {nom['net_shaft_MW']:.6f} MW net shaft power. The solution depends on the assumed fluid compositions, fixed areas, compressor efficiency and negligible piping losses. Keep both circulating-refrigerant ratios adjustable. Start R3 closed. Treat the three flow commands as engineering proposals, with no claim that the assumed valves have the required installed capacity.

### C11 and F | Three flow ratios

Each controller forms a mass-flow demand from one measured reference times one setpoint. A flow controller acts on one valve. The ratio is feedforward, and the outer temperature and constraint controllers trim its setpoint. Both NG meters measure cold gas after the scrub cut. The equal values here follow from no further withdrawal between L and S.""")
    table('Point|Reference kg/s|Single flow valve|Flow kg/s|Mass ratio|Proposed bounds kg/s',[
        ['Before L',f"NG.B {w['annual']['hp_kg_s']:.5f}",'FV-L on LR.B',line(aa['ledger']['streams']['LR.B']['kg_s'],5),line(rat[0],8),'100 to 200'],
        ['Before S',f"NG.L {w['annual']['hp_kg_s']:.5f}",'FV-S on SR.L',line(aa['ledger']['streams']['SR.L']['kg_s'],5),line(rat[1],8),'85 to 175'],
        ['Before PR split',f"PR.0 {r3['PR_kg_s']:.5f}",'FV-27 on make-up','0','0','0 until loss verified']])
    p("""![Ratio controllers](figures/ratio_control_locations.png)

**R1.** LR cools both NG and the incoming SR. The duty per kilogram of NG changes when the SR rate or inlet enthalpy moves. Trim the ratio to satisfy the L outlet and override at the 2 K L approach. Coordinate suction pressure with this override.

**R2.** SR completes NG subcooling. Trim for −155°C with a minimum-approach and dry-suction override. Use total circulating mass. A single-phase reading on a separated liquid branch would omit vapour. Where a reliable two-phase flow measurement is unavailable, a verified single-phase upstream meter on the same unbranched circuit could measure total SR. Keep the NG reference and controlled valve at the specified location. Confirm transport delay, local flashing and pressure drop before selecting the hardware.

**R3.** Use total PR upstream of the injection as the reference only if the loss scales with circulation. EQ20 Fig. 4-2 associates refrigerant make-up with System 26 and nitrogen removal with System 27. Retain the supervisor's proposed System 27 source as an unverified connection. FV-27 is a study label. If the source is 26, move the supply-side designation and retain the same reference, one valve and tie-in. A fixed flow loss instead requires an inventory trim or a ratio equal to measured loss divided by measured PR flow. Inhibit injection at low reference flow or on an unverified assay.""")
    p(f"""With one homogeneous withdrawal and a single supply, mass closure requires equal rates and component closure requires matching mass fractions. For the trial loss of 0.0001 kg per kg circulated, nominal make-up is {r3['trial_loss_kg_s']:.6f} kg/s. A 90 wt% ethane source replacing a homogeneous 65 wt% ethane loss adds {r3['scenarios']['rich_ethane']['unbalanced_kg_h'][1]:.3f} kg/h of ethane and loses the same propane mass. The trial 90 and 40 wt% grades can be blended externally with a rich-grade mass fraction of {r3['source_blend_fraction']:.3f}. The valve would receive a single matched grade. A methane or nitrogen end member adds {r3['scenarios']['methane_end']['sum_non_PR_ingress_kg_h']:.3f} kg/h of foreign material, so any mixture of just those two components fails for a homogeneous PR bleed. These are illustrative end members. No actual System 27 assay is assigned. Different make-up and removal enthalpies would add ṁ(h_in−h_out) to the PR energy balance. Only a matched state is energy-neutral.

For the sealed design the zero hold has zero incremental cost by equality. Once a positive loss exists, zero replacement has no steady state. Never assign zero economic loss to a failed inventory balance. See results/makeup_routes.json, results/utility_tests.json and the matched-loss alternatives below. The separate results/ratio_actions.csv shows reference, valve, bounds, margin, individual holds and paired holds across ten dispatches.""")
    table('Case|R1|R2|Hold R1 kW|Hold R2 kW|Hold both kW|L gap holding both K',
        [[n,*[line(t,7) for t in inte[n]['ratios']],*[line(v[k].get('loss_kW'),5) if v[k]['success'] else 'Rejected' for k in ('R1','R2','both')],line(read('ratio_recheck')[n]['L']['approach'],5)] for n,v in rr.items()])
    p(f"""### Joint disturbances and controller coverage

Apply all combinations of 90% and 110% feed, 27 and 33°C inlet gas, 4 and 9°C seawater and 5.2 and 6.2 mol% ethane with methane compensating. The water range is sourced. The gas extremes are stress scenarios. {accepted} of 16 requests passed at the original rate. Of the remainder, {sum(v['status']=='C1 limit' for v in rec)} passed after C1 limiting alone and {len(b)} needed a separate recovery search. Cases with different requested feeds may reach the same reduced rate. The counts describe requests, not independent samples or probabilities.

At full C1 area and water capacity solve the feed limit with a bracketed root, tolerance 10⁻¹⁰ in feed fraction. Apply a 0.99999 numerical factor to that cap only. Use the same fixed-UA IPOPT and SLSQP equations as in the operating study. Alternate start, EOS correction at SLSQP ftol 3×10⁻⁸ and a 384-interval check follow the thermal solve. For a failed dispatch, maximise a common approach slack with all six UA equalities and all dry and motor inequalities. SLSQP uses up to 90 iterations and ftol 10⁻⁸ per pass. Infeasible searches are recorded, including numerical trial iterates. Only positive checked gaps qualify for operation. If needed, decrease the feed by one percentage point of nominal per trial. The first accepted sample is a feasible fallback. This grid does not locate a global capacity maximum.

With both ratios fixed, {len(fixed)} of 16 final points passed. Their worst loss was {max(fixed):.3f} kW. With the local pressure law and free ratio trims, all 16 passed with worst loss {worst:.3f} kW. This last comparison allows the other coordinates to reoptimise and is an optimistic steady-state test of the pressure schedule. It does not establish closed-loop robustness. The joint R2 and pressure law was also checked at the {sum(v['opt']['success'] for v in j.values())} points that passed before the separate scan. It passed {sum(v.get('joint_H',{}).get('success',False) for v in j.values())}. See results/joint_cases.json and results/recovery_cases.json. Signed sub-watt differences in the tables reflect solver precision.""")
    p('![Joint disturbances and accepted operation](figures/combined_controls.png)')
    table('Request %|Sea °C|Gas °C|C2 mol%|Accepted %|Reason|Net MW|R1|R2|Both fixed kW|Pressure law kW',[
        [line(v['feed_pct'],0),line(v['water'],0),line(v['temp'],0),line(100*v['x'],1),line(v['used_pct'],4),v['status'],line(v['net_MW']),line(v['R1'],6),line(v['R2'],6),line(v['fixed_kW']) if v['fixed_kW'] is not None else 'Rejected',line(max(0.,v['scheduled_kW']),4)] for v in rec])
    p("""In the two 110% feed, 4°C water, lean-gas cases the best gap found on the fixed-area screen was 1.629 K. Both passed at 105%. At 9°C with 27°C feed, C1 limiting alone left PR aftercooler area demands above the modelled availability. See recovery_cases.json for the independent adjustable-water check. Retain a throughput override when water or installed area binds.""")
    p(f"""## D | Independent closure and machine review

Read each stream's mass rate, mole fractions and specific enthalpy. Recompute component rates from ṁxᵢ/(x·M) in mol/s, energy flow from ṁh/1000 in MW and each residual as incoming minus outgoing plus shaft work received minus heat rejected. Independently rebuild the full boundary from NG.in, NG.S, NG.NGL, the net work and all external heat flows, including the equivalent scrub transfer. All equipment, boundary and mixer rows are listed individually in results/balance_recheck.csv. The internal records total {nom['n_units']} per case. The independent sum agreed with the external calculation within 10⁻⁸ in the displayed units. The maxima below span ten cases. See results/integrity.json for each loop.""")
    table('Recalculation|Mass kg/s|Largest component mol/s|Energy MW',[
      ['Across 320 unit rows',f'{unit[0]:.3e}',f'{max(unit[1:5]):.3e}',f'{unit[5]:.3e}'],
      ['Across ten overall balances',f'{ext[0]:.3e}',f'{max(ext[1:5]):.3e}',f'{ext[5]:.3e}']])
    p("""The B07 driver ratings are electrical. Divide simulated shaft demand by the assumed motor efficiency 0.97 before the comparison. Use the initial PR low-stage suction for the volume comparison and keep the side stream separate. No compressor operating envelope was available.""")
    table('Train|Gross shaft MW|Motor MWe|Rating MWe|Nominal spare MWe|Inlet m³/s|B07 design m³/s|Maximum in ten cases m³/s',[
        [lab,line(aa['shaft_MW'][i]),line(aa['motor_MW'][i]),[65,32,65][i],line(nom['rating_margin_MW'][i]),line(w['design_comparison'][k]['m3_s']),w['design_comparison'][k]['reference_m3_s'],line(max(v['design_comparison'][k]['m3_s'] for v in ws.values()))] for i,(lab,k) in enumerate(zip(['PR','LR','SR'],['B.dry','L.dry','S.dry']))])
    p(f"""Gross shaft demand is {nom['gross_shaft_MW']:.3f} MW. Subtract {aa['recovered_MW']:.3f} MW for the SR expander to get net shaft power. The motors draw {nom['total_electric_MW']:.3f} MWe in total. The KU estimate is approximately 150 MW for compressor drive. On the shaft and electrical interpretations the differences are {nom['vs_150MW_pct'][0]:+.2f}% and {nom['vs_150MW_pct'][1]:+.2f}% respectively. Neither the KU load nor the B07 ratings provide a metered value for this exact dispatch. The SR volume at 110% feed exceeds the published design point. Driver margin alone cannot establish surge, speed or choke margin. results/compressors.csv records all 30 comparisons.

Net shaft energy is {aa['specific_kWh_t']:.3f} kWh/t at this boundary. Gross electrical energy is {nom['motor_kWh_t']:.3f} kWh/t. LI reports a 243 kWh/t LNG benchmark on a different production basis. No power or efficiency has been adjusted to match it. At 8760 hours the high-pressure stream is {w['annual']['hp_Mt_at_8760h']:.8f} Mt. Let A be annual availability and Y the retained mass fraction after all downstream removals. The comparable exported mass is the calculated high-pressure rate times A×Y. The numbers below are equivalent fractions, with no assertion of realised uptime or yield.""")
    table('Published basis|Mt/y|Required A × Y or upper bound|Equivalent hours at Y=1',[[lab,k,line(w['annual']['availability_times_mass_yield'][k],6),line(w['annual']['equivalent_hours'][k],2)] for k,lab in [('4.3','LI historical capacity'),('4.6','EQ20 design'),('4.9','P26 production and export scope')]])

    p(f"""## C1 and C6 | Water budget and summer limit

P26 limits cooling-water discharge from the facility to 51,000 m³/h and the rise to 10 K. Treat the five services as sharing an inlet temperature. For a local screen, constrain each rise to 10 K. For a mixed-header sensitivity, first find each minimum permitted by 2 K gaps, installed UA, available flow and area fraction. Enforce a common minimum total of 25 times total duty in MW, in kg/s. Allocate extra water to C6 before C1 within flow limits and recompute all area fractions. This reaches the mass-flow lower bound when the resulting allocation passes. Local outlet temperatures can be much higher, so do not implement the pooled allocation without verifying piping, mixing and service limits.

For this comparison water heat capacity remains 4 kJ/(kg K). Compute the mixed return by adding heat to the total flow. Convert to m³/h at that return temperature with GSW density. The remainder is the maximum external flow that can be accommodated by the volume test alone, assuming the same mixed density. Check external thermal loads independently. The old ceiling of 16°C permits 12 K rise at 4°C inlet and 13 K at 3°C in these schedules. Replace it with feedforward from estimated heat duty, trimmed by measured rise and the gap and UA selectors. Water temperature is a disturbance throughout.

![Cooling water](figures/site_water.png)

ST19 reports a historical annual volume equivalent to {a['ST19_mean_m3_h']:,.1f} m³/h averaged over all 8760 hours. This includes shared loads and a different period. Subtracting it from the current permit and allocating the remainder to System 25 would double count an unknown portion of demand.""")
    table('Case|Duty MW|Scheduled m³/h|Local m³/h|Local remainder m³/h|Pooled m³/h|Pooled highest local K|TEOS local m³/h',[
        [n,line(v['Q_MW']),line(v['scheduled']['m3_h'],1),line(v['local']['m3_h'],1),line(v['local']['unassigned_m3_h'],1),line(v['mixed']['m3_h'],1),line(v['mixed']['max_rise_K'],2),line(v['teos'].get('m3_h'),1) if v['teos']['available'] else 'Rejected'] for n,v in ws.items()])
    p(f"""**Independent property check.** Approximate absolute salinity by reference salinity {w['SA_proxy_g_kg']:.6f} g/kg derived from ST19 local salinity 34.26. The reporting basis is zero dbar sea pressure, relative to standard atmospheric pressure. These choices are uncertain. For each water node solve h(T)−h(Tin)=10⁶Q/W using TEOS-10, with heat capacity as the Newton derivative. Require convergence within 2×10⁻⁶ J/kg. Recheck every temperature gap and all UA fractions. The GSW test cases are in results/site_water.json. Sensitivities vary salinity by 10% and pressure to 30 and 35 dbar independently. The detailed table is results/water_budget.csv.

Nominal mean heat capacity over the 10 K interval is {w['mean_cp_J_kgK']:.3f} J/(kg K). Reusing the simple minimum-water rates gives a rise of {w['unchanged_TEOS']['rise_K']:.5f} K. The recalculated local minimum is {w['teos']['m3_h']:,.1f} m³/h. A control target exactly on the limit leaves no allowance for sensing or model error. Use the 9 K trial to evaluate a margin.

The original 9°C summer point at {100*sm['base_trial']:.6f}% feed needs {sm['required_at_base_UA_MW_K']:.8f} MW/K at the water maximum under TEOS-10. It exceeds 0.88 MW/K. At the same 12°C gas target the recalculated C1 threshold is {100*sm['limit']:.6f}%. The verified trial at {100*sm['operated']:.6f}% uses {sm['base_cp_replay']['replay']['net_MW']:.6f} MW and {sm['alternate_water']['m3_h']:,.1f} m³/h. The hot-side operating replay and its replacement water allocations are in results/summer_water.json. This property check does not include external users or establish facility compliance.""")
    p("""## B | GERG-2008 test at the two ratio valves

Use the nominal LR and SR mole fractions in the calculated ledger. CoolProp's dedicated GERG2008 backend takes temperature and pressure at each stream. Check phase splitting, equilibrium composition closure, molar vapour fraction, density and enthalpy differences around each circuit. Compare enthalpy differences only, to remove arbitrary reference offsets. No GERG output is used to fit the plant. These are predictions from two models. The validity of each ternary mixture still needs independent measurements.""")
    table('Binary|Pressure tests|AARD %|How selected',[[k,t['fitted_test']['N'],line(t['fitted_test']['pressure_AARD_percent']),'Held out from binary fit'] for k,t in tests.items() if k!='Nitrogen-Ethane']+[['Methane-Propane',m15['solved'],line(m15['AARD_pct']),'M15 independent, zero interaction']])
    p(f"""Sample sizes and temperatures differ. Retain the N74 and V07 fits without plant tuning. Ethane–propane is held at zero by assumption. Nitrogen–propane is unverified and absent as a pair in all refrigerants. The ±0.05 test changes shaft demand by {read('propane_stress')['Nitrogen-Propane -0.05']['change_MW']*1000:+.3f} and {read('propane_stress')['Nitrogen-Propane 0.05']['change_MW']*1000:+.3f} kW through the NG path.

The {g['summary']['N']} completed temperature-pressure comparisons give a mean absolute relative density difference of {g['summary']['density_AARD_pct']:.3f}%. Both models predict two phases at {g['summary']['both_split']} states. They disagree on splitting at {g['summary']['disagreement_count']} state. A blank quality means no two-phase split. In a homogeneous state the PR root label is a density convention and does not define a vapour quality.""")
    table('Stream|°C|bar abs|PR β|GERG β|GERG state|PR density difference %',[[k,line(u['T_C']),line(u['p_bar'],5),line(u['PR_q'],6),line(u.get('GERG_q'),6),u.get('GERG_phase','failed').replace('iphase_',''),line(u.get('delta_density_pct'))] for v in g['loops'].values() for k,u in v['states'].items()])
    p(f"""At SR.L the PR split onset at fixed pressure is about {np.mean(phase['pr_transition_C']):.4f}°C. GERG's direct bubble result is {phase['gerg_PQ_C']:.4f}°C, consistent within 0.001 K with the transition found by repeated PT flashes. The temperature used for FV-S is −80°C. Under PR, the missing vapour in a liquid-only meter would equal {phase['PR_vap_kg_s']:.4f} kg/s or {100*phase['underreading_relative']:.4f}% of total SR. It would display {phase['liquid_only_signal_ratio']:.6f} instead of {phase['required_physical_ratio']:.6f}. This hypothetical measurement error is conditional on the PR split. The GERG case has no such missing vapour there. Avoid using a phase-specific measurement for total mass.

![SR bubble](figures/valve_phase.png)

The displayed PT grid is diagnostic. Results and quality conventions are in results/gerg_compare.json, results/flash_comparison.csv and results/valve_phase.json. Small pressure losses can shift the local phase. Check the actual meter and valve pressure before applying a flow coefficient.

### What remains conditional

The shared-water flow, gas composition range, reference operating data, refrigerant inventories and losses, compressor maps, valve ranges, heat transfer, line losses and dynamics still require plant evidence. The results are a reproducible capstone study. They cannot establish plant-wide compliance, a global optimum or safe equipment settings. Later sections retain earlier calculations for comparison. The water property alternative and operating screens here take precedence where they differ.""")
    f=ROOT/'MODEL.md';doc=f.read_text(encoding='utf8')
    head=doc.split('<!-- operating3 -->')[0].strip()
    mark='## v0.4 | Results that change the engineering assessment'
    tail=mark+doc.split(mark,1)[1]
    tail=re.sub(r'assumptions.csv contains \d+ Confirmed, \d+ Partial, \d+ Unconfirmed and \d+ FITTED',f"assumptions.csv contains {count['Confirmed']} Confirmed, {count['Partial']} Partial, {count['Unconfirmed']} Unconfirmed and {count['FITTED']} FITTED",tail)
    tail=tail.replace('### R3 | What leaves when System 27 supplies PR','### R3 | If the proposed System 27 line supplies PR').replace('### System 27 operating alternatives','### Proposed System 27 operating alternatives')
    tail=tail.replace('At 0.93682960 times nominal feed the connected system is feasible.','At 0.93682960 times nominal feed the connected system passes the constant-cp water check only.')
    f.write_text(head+'\n\n<!-- operating3 -->\n\n'+'\n\n'.join(lines)+'\n\n'+tail,encoding='utf8')
    print('Controller and process review',accepted,len(fixed),worst)
if __name__=='__main__':main()
