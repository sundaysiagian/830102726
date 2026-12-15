"""Create the audit report, CSV exports, diagnostics and a machine-checkable audit."""
from basis import *
import csv,collections
from feedcool import plt
def read(n):return json.loads((ROOT/'results'/f'{n}.json').read_text(encoding='utf8'))
def seq(x,nd=4):return ' / '.join(('—' if a is None else f'{a:.{nd}f}') for a in x)
def reg():
    f=ROOT/'assumptions.csv'
    with f.open(encoding='utf8') as fp:
        data=csv.reader(fp);head=next(data);rows={v[0]:v for v in data}
    def add(k,val,unit,src,imp,status='Unconfirmed'):
        rows[k]=[k,val,unit,status,src,imp]
    for k,tests in read('equipment_sensitivity').items():
        rows[k][-1]='Fixed-area smooth screen, ΔMW −10 / +10 = '+' / '.join(f"{v['change_MW']:+.6f}" if v['ok'] else v['reason'] for v in tests)
    rows['C1_water_cap'][-1]='Water kg/s '+seq([read('utility_tests')['nominal']['C1'][k]['water_kg_s'] for k in ['9.0','11.0']],6)+' at 12°C gas, shaft unchanged. See utility_tests'
    rows['R3_limit'][-1]='Zero unmatched flow. See balanced and failed scenarios.'
    add('water_check','4 to 9','°C','TU15 intake, SW 3°C retained as stress','Water4 and Sea+ results','Partial')
    add('C6_reserve',1.20,'ratio','Reference service rates and UA in restoration.json','See nominal margin and independent cap tests. Reserve perturbation open')
    add('PR_flow_screen','0.60 to 1.55','relative to recovery flow','Numerical search box per branch, no physical valve data','Check bound_indices in fixed NLP. Perturbation open')
    add('R3_hypothesis',.0001,'kg/kg','Matched composition withdrawal per PR circulated','Scales make-up linearly. No duty if boundary states match')
    add('R3_assay',.90,'mass fraction C2','illustrative alternate source, propane balance','See paired and mixed withdrawal in utility_tests')
    add('R3_hypothetical_capacity',.15,'kg/s','trial only','tenfold loss exceeds trial range')
    add('coupled_load',.01,'relative','step after 60 s','local response test only')
    add('coupled_step',.2,'s','explicit Euler response experiment','numerical step only')
    add('ratio_trim_limit',.1,'fraction nominal flow','illustrative outer demand range','dynamic comparison only')
    add('slope_probes','0.01 1 0.5 0.0005','relative K K mol/mol','feed, feed temperature, sea, ethane half intervals','local identification only')
    add('R3_alternate_assay',.40,'mass fraction C2','propane-rich stress case','reverses C2 inventory drift')
    for k,tests in read('input_screens').items():
        if k in rows:
            rows[k][-1]='Fixed-area screen, ΔMW −10 / +10 = '+' / '.join(f"{v['change_MW']:+.6f}" if v['ok'] else v['reason'] for v in tests)
    rows['HP_outlet_P'][-1]='Linked to feed_P throughout, zero pressure loss'
    rows['targets'][-1]='See input_screens.json. Feed and A, B, L, S varied individually in °C. Scrub uses A minus temperature drop.'
    tests=list(read('limit_tests').values())
    assert all(v['checked'] for v in tests)
    def change(key,fn,units):
        rows[key][-1]=units+' '+' / '.join(f"{fn(t):.6f}" for t in tests)
    change('driver_ratings',lambda t:min(t['driver_slack']),'Min nominal MWe spare, local optimum retained')
    change('C1_bank',lambda t:t['C1_bank']['water_kg_s'],'Change upper fraction, clip at 1. Water kg/s')
    change('water_cp',lambda t:t['C1_alt_cp']['water_kg_s'],'C1 water kg/s at 12°C')
    change('C1_water',lambda t:min(t['C1_window']),'Nominal minimum slack kg/s, unchanged')
    change('C6_intercool_min',lambda t:t['intercooler_K'],'Slack K, unchanged')
    change('SR_mid_bounds',lambda t:t['delta_MW'],'Change upper pressure only. ΔMW')
    change('PR_flow_screen',lambda t:min(t['branch_lower_slack']+t['branch_upper_slack']),'Smallest branch slack kg/s, unchanged')
    for i in range(2):
        change('R'+str(i+1)+'_limits',lambda t:min(t['R12_lower'][i],t['R12_upper'][i]),'Nominal slack kg/s, unchanged')
    change('R3_assay',lambda t:t['R3_graded_loss_kg_h'],'Mixed bleed C2 drift kg/h')
    services=[r['trials']['nominal'] for k,r in read('water_SOC').items() if k!='C1']
    for key,e in [('C6_SW_rise','rise'),('C6_reserve','reserve')]:
        rows[key][-1]='Accepted nominal water allocations out of 4, fixed shaft demand = '+' / '.join(str(sum(item[e][i]['ok'] for item in services)) for i in range(2))
    rows['PR_band_clearance'][-1]='Initialisation of historical pressure recovery only. No direct economic constraint.'
    rows['recovery_bounds'][-1]='Map domain also restricts optimisation. Moving brackets requires new property maps. Open.'
    rows['feed'][-1]='Fixed-area reoptimisation, ΔMW −10 / +10 = '+' / '.join(f"{read('reviewed')[k]['opt']['replay']['net_MW']-read('reviewed')['nominal']['opt']['replay']['net_MW']:+.6f}" for k in ['Flow-','Flow+'])
    with f.open('w',encoding='utf8',newline='') as fp:
        w=csv.writer(fp);w.writerow(head);w.writerows(rows.values())
    return dict(collections.Counter(v[3] for v in rows.values()))
def csvout(name,header,rows):
    with (ROOT/'results'/f'{name}.csv').open('w',encoding='utf-8-sig',newline='') as fp:
        w=csv.writer(fp);w.writerow(header);w.writerows(rows)
def loss(r):return r.get('loss_kW') if r.get('success') else None
def disp(v):return '—' if v is None else f"{(v if abs(v)>.00005 else 0.):.4f}"
def main():
    import confirm3
    confirm3.main()
    data=read('reviewed');s=read('soc_operating');water=read('utility_tests');q=read('independent')
    order=['nominal','Flow-','Flow+','FeedT-','FeedT+','C2-','C2+','Sea-','Water4','Sea+ limited']
    nom=data['nominal']['opt'];opt=nom['sol'];r=nom['replay'];L=r['ledger']
    cases={k:(read('water4') if k=='Water4' else data[k]['opt']) for k in order}
    for n,v in cases.items():
        assert v['success'] and v['replay']['accepted']
        a=v['replay']['audit']
        assert max(a['max_component'],a['max_unit_energy'],a['max_unit_mass'],abs(a['global_MW']))<1e-6
        assert min(a['min_sh'],a['min_gap'])>1.99999 and a['min_motor_margin']>=0.
    assert all(d['n']==d['solved'] for d in q.values())
    assert max(abs(c) for row in s['HF'] for c in row)<1e-8
    for n,row in data.items():
        for key in ['R1','R2','both']:
            v=row[key]
            if v['success']:assert loss(v)>=-.005
    counts=reg()
    dump('review_audit',dict(verified_dispatches=len(cases),counts=counts,checked_measurements=sum(t['n'] for t in q.values()),
        worst_unit_MW=max(t['replay']['audit']['max_unit_energy'] for t in cases.values()),worst_component_mol_s=max(t['replay']['audit']['max_component'] for t in cases.values()),
        least_motor_margin=min(t['replay']['audit']['min_motor_margin'] for t in cases.values())))
    csvout('nominal_streams',['stream','kg/s','mol/s','bar absolute','degC','xCH4','xC2','xC3','xN2','kJ/kg','MW','m3/s'],
      [[k,v['kg_s'],v['mol_s'],v['p_bar'],v['T_C'],*v['x'],v['h_kJ_kg'],v['dotH_MW'],v['V_m3_s']] for k,v in L['streams'].items()])
    csvout('nominal_units',['unit','in','out','mass kg/s','CH4 mol/s','C2 mol/s','C3 mol/s','N2 mol/s','work in MW','heat out MW','residual MW'],
      [[k,', '.join(v['inputs']),', '.join(v['outputs']),v['mass_kg_s'],*v['components_mol_s'],v['W_in_MW'],v['Q_out_MW'],v['residual_MW']] for k,v in L['units'].items()])
    csvout('dispatch_table',['case','net MW','R1','R2','pA','pB','pL','pS','pMid','min gap K','min superheat K','margin MWe','hold R1 kW','hold R2 kW','hold R1 and R2 kW','pressure-only Hy kW','two-coordinate Hy kW'],
      [[n,v['replay']['net_MW'],*v['sol']['ratios'],*v['sol']['u'][6:],*[v['replay']['audit'][key] for key in ['min_gap','min_sh','min_motor_margin']],*[loss(data.get(n,{}).get(k,{})) for k in ['R1','R2','both']],*[loss(s['cases'][n][k]) for k in ['pressure_Hy','Hy']]] for n,v in cases.items()])
    fig,axs=plt.subplots(1,2,figsize=(11.5,5.5),layout='constrained')
    for j,(axis,keys,labs) in enumerate([(axs[0],['R1','R2','both'],['R1 fixed','R2 fixed','Both fixed']),(axs[1],['fixed_mid','pressure_Hy','Hy'],['Fixed pressure','Scheduled pressure','Two-coordinate Hy'])]):
        for i,n in enumerate(order):
            for k,field in enumerate(keys):
                val=loss((data.get(n,{}) if j==0 else s['cases'][n]).get(field,{}))
                y=i+.235*(k-1)
                if val is not None:
                    col=['#265a85','#cb632d','#1b7a68'][k]
                    axis.barh(y,val,height=.215,color=col,label=labs[k] if i==0 else None)
                    axis.scatter(val,y,c=col,s=8)
                else:axis.text(.2,y,'×' if n in data else '—',color='#ae2d21',ha='center',va='center',weight='bold')
        axis.set(yticks=range(len(order)),yticklabels=order,ylim=(9.7,-.8),xlabel='Extra net shaft demand (kW)',title=['Nominal circulation ratios','Fixed-area control alternatives'][j])
        axis.legend(loc='upper right',fontsize=8);axis.grid(axis='x',alpha=.15)
    fig.supxlabel('× No accepted solution     • Cost relative to constrained reoptimisation',fontsize=9)
    fig.savefig(ROOT/'figures/economic_losses.png',dpi=150);plt.close(fig)
    out=[]
    def p(txt):out.append(txt.strip()+'\n')
    def tab(cols,rows):
        h=cols.split('|');v=['|'+cols+'|','|'+'---|'*len(h)]
        for row in rows:
            assert len(h)==len(row)
            v.append('|'+'|'.join(str(a) for a in row)+'|')
        p('\n'.join(v))
    frozen=(ROOT/'MODEL.md').read_text(encoding='utf8').split('<!-- operating3 -->')[0].strip()
    p('<!-- operating3 -->')
    p(f"""## Operating decision

At 170.473889 kg/s of high-pressure product, the best nominal solution found uses **{r['net_MW']:.6f} MW** net shaft power. The four evaporation pressures and SR split pressure now vary together while six individual cryogenic conductances remain fixed. Relative to the pressure-only reference of 123.667234 MW the reduction is {1000*(read('fixed_cores')['exact_MW']-r['net_MW']):.3f} kW. The historical 123.335609 MW result permits exchanger redesign. The pressure-only reference, thermal redesign and original site estimates are different problems.

Use R1 = {opt['ratios'][0]:.7f} and R2 = {opt['ratios'][1]:.7f} kg/kg as feedforward starting values with thermal trims. A permanent fixed pair fails the low-ethane test. The nominal 2 K minimum has no disturbance reserve. The calculated third ratio is zero in a sealed loop. A nonzero alternative is assessed separately below. These results are conditional on the assumed hardware, pressures and inventory.

Read [the baseline design and equations](BASE_v02.md) together with this update. The compact audit tables are [streams](results/nominal_streams.csv), [unit balances](results/nominal_units.csv) and [operating cases](results/dispatch_table.csv). The final dispatch ledger is in reviewed.json. Blank losses mean no accepted result. Earlier JSON files preserve intermediate solvers for review.

## A–B | What the additional evidence changes

B19 is a generic design study. Its temperature and superheat limits are useful stress criteria. Applying the 3 K approach and 10 K suction-superheat screen to this nominal solution would fail both. Actual mixed PR low-stage suction has {water['nominal']['actual_suction_dew_margin']['B.dry']:.4f} K of calculated superheat. Changing those constraints requires reoptimisation. The 4–9°C seawater evidence in TU15 motivates Water4. Sea− retains 3°C for the earlier SW comparison. AR18 and AR25 confirm permit identifiers only. The R11 author copy omits its LNG paper. E06 puts raw feed at 227.39 kg/s and final LNG at 151.17 kg/s. Both lie outside these battery limits. See [evidence register](sources.md).

No new experimental rows entered the fit. T18 supplies liquid composition, so use the dense Peng–Robinson root at that composition and compare its mass density, ρ = PM/(ZRT). Check Z by separately solving the cubic using polynomial roots. B12 and M15 pressure estimates use the liquid-phase equilibrium calculation in calibrate.py. Solve pure endpoints by equality of pure-component fugacities. All numbers below are average or maximum absolute relative errors in percent.""")
    tab('Dataset|Quantity|Rows solved / total|Mean absolute %|Maximum %',[[k,unit,f"{q[k]['solved']} / {q[k]['n']}",f"{q[k]['AARD_pct']:.4f}",f"{q[k]['maximum_pct']:.4f}"] for k,unit in [('B12','C₁/C₂ pressure including pure endpoints'),('M15','C₁/C₃ pressure'),('T18','C₁/C₂/N₂ liquid density')]])
    p(f"""B12 mixed rows alone give {q['B12']['mixed_only_pct']:.4f}%. The unmodified methane–propane pair is adequate for a preliminary pressure screen in the sampled range. This does not validate ethane–propane or nitrogen–propane. T18 is colder than normal SR operation. Two compositions give a split if treated as total feed. The maximum difference between two cubic root algorithms on the specified liquid is {max(abs(a['root_error']) for a in q['T18']['rows']):.2e} in Z or less. The observed density mismatch remains material for inventory and volumetric sizing. A compressed-liquid correction would need new validation. The published receiver pressure still cannot serve as a single evaporation pressure for the adopted thermal targets.

## C–D | Connected operation

The source-based plant description, external scrub proxy, cooler duty equation, phase methods, compressor, expander and drum equations remain as given in BASE_v02.md. Every internal state is keyed once. The export is taken upstream of product expansion, end flash and nitrogen rejection. JT valves conserve specific enthalpy. The turbine recovers {r['recovered_MW']:.5f} MW. Plant work excludes seawater pumping, external equipment and generation. Per-tonne work here is {r['specific_kWh_t']:.4f} kWh/t at the high-pressure boundary. Electrical demand of the PR, LR and SR trains is {seq(r['motor_MW'])} MWe compared with the B07 ratings of 65 / 32 / 65. Motor limits alone cannot qualify machine operation.

For a branch with external duty Q and mass rate m, the first law gives hᵣ = hHP,in − wexp + Q/m. Fixed high-side terminal temperatures define hot enthalpy profiles in advance. At each coordinate add the external heat accumulated from the cold end per kg to the high-pressure enthalpy at that node, less recovered work. Invert at evaporation pressure to get the local cold temperature. Shared PR pressures constrain both parallel bundles. Conserve enthalpy at their return mixers. Integrate dQ/ΔT on 96 intervals with a logarithmic mean per segment. Recheck the optimum on 384 intervals and held cases on 192. The six active UA equalities use the original design grid, so the finer-grid change is discretisation uncertainty.""")
    tab('Bundle|kg/s|mol/s|Return °C|UA MW/K|Fine gap K|Heat fraction from cold end|Superheat K',[[k,*[f'{v[j]:.5f}' for j in ['m_kg_s','m_mol_s','ret_C','UA_MW_K','fine_min_K','fine_location','superheat']]] for k,v in r['branches'].items()])
    tab('Balance|Mass kg/s|Energy MW',[[k,f"{v['mass_kg_s']:.3e}",f"{v['residual_MW']:.3e}"] for k,v in L['cycles'].items()]+[['Overall',f"{L['global_mass_kg_s']:.3e}",f"{L['global_residual_MW']:.3e}"]])
    p(f"""The largest absolute unit component error is {r['audit']['max_component']:.3e} mol/s and largest unit energy error {r['audit']['max_unit_energy']:.3e} MW. The six recovered UA values differ from design by at most {r['audit']['max_UA_error']:.3e} MW/K on the design mesh. The largest change upon refinement is {r['audit']['max_UA_refinement']:.6f} MW/K. [Initial equipment responses, maps and 12-step rationale](BASE_v02.md) remain the underlying design record.""")
    p("""### C1 and C6 | Water allocation

C1 uses 384 enthalpy intervals at 12°C gas delivery. At full feed, 9°C seawater exceeds C1 capacity. At 0.93682960 times nominal feed the connected system is feasible. The operating case uses a 6 K water rise in C6 and a fixed process outlet at sea temperature plus 6 K. Size four available UA and water-flow ceilings at 120% of the nominal pressure-only study's demands. Treat active area as continuously adjustable. Verify by changing process outlet temperature until UA closes at the computed water rate. Keep seawater inlet temperature exogenous. The following alternative minimises total water at fixed process duties. For each service, find the lowest flow that respects outlet cap, local 2 K approach and available conductance. This is a monotone scalar problem, independently separable only under the assumed absence of a binding common header. It has no effect on shaft work at these fixed process temperatures. A total-pumping objective would need pump curves.""")
    tab('Nominal service|Scheduled water kg/s|UA used / available MW/K|Outlet closure K|Water at 9 / 10 / 11 K rise caps, kg/s',
        [[k,f"{v['water']:.3f}",seq([v['UA'],v['max_UA']],3),f"{water['nominal']['C6'][k]['closure_K']:.2e}",seq([t['water_kg_s'] for t in water['nominal']['C6'][k]['trials'].values()],2)] for k,v in r['c6'].items()])
    tab('Case|C1 kg/s at 9 / 10 / 11 K rise|C1+C6 minimum kg/s at those caps|C1+C6 scheduled kg/s',[[k,seq([u.get('water_kg_s') for u in water[k]['C1'].values()],2),seq(list(water[k]['water_min_kg_s'].values()),1),f"{water[k]['scheduled_kg_s']:.1f}"] for k in order])
    cool=read('C6_opt')
    p(f"""### Water demand and control at fixed process loads

For each of four C6 coolers minimise water mass rate with online area available up to the assumed maximum. Outlet temperature, flow capacity and all node approaches must remain within limits. The second decision variable specifies available conductance. Only the required part needs to be online, so its availability is nonunique above the requirement. IPOPT used three starts with tolerance 1e−9 and up to 120 iterations. The largest difference from the independent scalar solution is {max(abs(v['difference_kg_s']) for v in cool.values()):.2e} kg/s. Each grid uses 101 flows and 71 area fractions. This secondary comparison holds shaft demand fixed. The main plant ledger retains the original six-kelvin water rise on C6.""")
    tab('Service|NLP kg/s|Required fraction|First feasible grid kg/s|Grid spacing kg/s',[[k,disp(min(a['water_kg_s'] for a in z['attempts'] if a['ok'])),disp(z['scalar']['online']),disp(z['grid_kg_s']),disp(z['grid_step'])] for k,z in cool.items()])
    p("""![C6 water use](figures/C6_contours.png)

![C6 limits](figures/C6_cost.png)

The secondary cost is water in kg/s. With Q in MW, W in kg/s, specific heat 4 kJ/(kg K) and a maximum rise of 10 K per service, the temperature constraint gives W ≥ 25Q. At nominal conditions this bound is active. For deviations in y = [W,Q,Tsea] use H = [1,−25,0]. This cancels the local slopes. The fixed outlet comparison holds the previous 16°C. The calculations retain a free online fraction to hold the process outlet. A low approach or full area may force more water, invalidating simple outlet control. The selector recomputes the highest of the minimum rates imposed by outlet, gap, installed area and flow floor, then checks the upper limit. It reproduces the scalar benchmark by construction.

The table counts feasible cases out of ten, with worst excess water among accepted cases in parentheses. A controller that fails any case cannot cover the whole tested range. See water_SOC.json for rejected cases and H matrices.""")
    wt=read('water_SOC')
    tab('Service|Fixed flow|Fixed outlet|Local Hy|Constraint selector',[[k,*[f"{z['feasible']} ({z['worst']:.3f})" for z in row['summary'].values()]] for k,row in wt.items()])
    p("""![Outlet sensitivity](figures/water_limits.png)

The site restriction is applied to individual services as a conservative screen. Check the total flow and temperature at the common discharge. The result does not demonstrate compliance. The T18 density test further cautions against using these hydraulic estimates for equipment selection.

## E | Fixed-area nonlinear program

The reduced formulation has 11 coordinates in this order, six cold mass flows (A gas, A refrigerants, B gas, B refrigerants, L, S), four evaporation pressures (A, B, L, S) and SR intermediate pressure. Six independent UA equalities remove six degrees of freedom. The flow splits remain explicit. Fixed pressure supplies, refrigerant inventories, product pressure, hot-end targets and cooler temperatures are specifications. Levels, knockout drains with zero liquid and the matched steady inlet and outlet of a receiver have no independent economic freedom. A physical count of actual speed and inventory actuators is still unavailable.

Minimise PR, LR and SR compressor shaft input less SR recovery. The thermal, dry-return, motor, intercooling, flow and search limits follow BASE_v02.md. PR branch screens use 0.60–1.55 of each recovered branch rate. These are wide numerical bounds. LR and SR mass windows stand in for unknown valves. C6 capacity is checked after the energy solve. Since selected points are within the assumed limits, this extra screen retains local feasibility. The only verified compressor bounds used as hard site data are the three ratings.

IPOPT through CasADi uses limited-memory curvature and a callback. Nominal and six other distinct loads have three starts on interpolated PH maps. Tolerance is 2e−7 with acceptable tolerance 1e−6 and at most 120 iterations. The primary SLSQP sweep uses three starts and ftol 1e−8, up to 120 iterations. The two feed-temperature points share identical downstream loads with nominal once C1 reaches 12°C. All additional attempts and failures are retained. The selected smooth solution is corrected with the original cubic using SLSQP, ftol 2e−8 or 3e−8, up to 55 iterations. The temperature map interpolates 31 pressures, 660 original temperatures per pressure, 1451 resampled enthalpies and a cubic inverse spline. Its slopes are retained during correction, while the temperature values receive Newton corrections. Energy gradients are centred mass and pressure perturbations. Trial temperatures with nonphysical gaps use a finite continuation for the search. Accepted designs require strictly positive individual gaps and direct flash checks. No singular logarithmic mean is formed at zero gap.

The algorithm uses the direct vapour branch for fast compressor evaluation, then replays actual suction phases, PH and PS inversions, enthalpy mixing, water paths, flows and component residuals with the full plant code. See fixed_dispatch.json, ipopt3.json, economic.json and reviewed.json. The −10% case required an IPOPT start after the initial SLSQP sweep failed. Hardware, wet-start and narrow feasible regions make this a local optimum. A global certificate is unavailable.""")
    p(f"""The nominal pressures in bar absolute are {seq(opt['u'][6:],6)}. At the selected solution the combined equality and active constraint Jacobian has rank {s['nominal']['rank']}, leaving {s['nominal']['free']} local economic coordinates. The six UA multipliers for equations 10(UA/UA₀−1) = 0 are {seq(opt['eq_multipliers'],6)} MW under the SLSQP sign convention. Lower bounds are expressed as nonnegative slacks. Inequality multipliers below are positive magnitudes per stated slack unit. Values use the solver's interpolated derivatives.""")
    pairings={'ANG dry kJ/kg':'A gas branch supply flow','BMR dry kJ/kg':'B refrigerant branch supply flow','L approach K':'LR flow via FV-L ratio trim'}
    tab('Active inequality|Slack|Multiplier|Proposed control action',[[k,f"{v['slack']:.2e}",f"{v['multiplier']:.7f}",pairings.get(k,'supervisory pressure or flow selector')] for k,v in opt['active'].items()])
    grid=read('thermal_grid')
    p(f"""The smooth 39 × 56 grid contains {grid['feasible_nodes']} accepted nodes. Each SR flow column reoptimises the remaining thermal variables and then sweeps split pressure. This is valid here because the split affects compression but leaves the aftercooled SR supply state unchanged. Its best point uses {grid['best_grid_MW']:.8f} MW, {grid['best_grid_MW']-grid['NLP_MW']:+.3e} MW relative to the smooth optimum. The difference between smooth and fully replayed work is {grid['NLP_MW']-r['net_MW']:+.3e} MW. These two checks test different errors.

![Fixed-area survey](figures/fixed_contour.png)

![Feasibility margins](figures/fixed_cost.png)

### Coupling test

Allocate PR compression work to its actual branch masses. Each B branch also bears its share of first-stage work. L carries the LR train, and S the SR train less expander recovery. At each of six circulation interfaces step through 13 flow values, reoptimise the other coordinates and estimate the slope of external work using adjacent feasible points around nominal. Minimise the allocated local work plus 0.7, 1.0 and 1.3 times this slope multiplied by the interface flow over the sampled feasible profile. Results below compare with the joint smooth solution. A change in active set is a separate warning even if the cost change is small.""")
    tab('Flow|Feasible samples|External price MW/(kg/s)|Flow change % at 70 / 100 / 130%|Cost change %|Active set changed at 70 / 100 / 130%',[[k,len(v['rows']),f"{v['slope']:.6f}",seq([a['change_flow_pct'] for a in v['trials']],3),seq([a['change_MW_pct'] for a in v['trials']],5),' / '.join('yes' if a['switch'] else 'no' for a in v['trials'])] for k,v in read('price_profiles').items()])
    p("""A and B exhibit switches even though the sampled changes are below 1% in magnitude. Retain one cascade objective. This is a conditional discrete price test using feasible profiles, not a free-standing optimisation of every physical interface. The gas enthalpy cuts and water temperatures are fixed here. Shared water headers, valves with pressure loss and other unmeasured connections need an expanded joint model.

### Sensitivity audit

Signed changes to the smooth fixed-area optimum follow. These are two-solver screens with the documented property maps. They are separate from the full thermodynamic replays at the nominal equipment settings. A dash means that the perturbation has no accepted solution or would exceed a physical efficiency of one.""")
    tab('Parameter|−10% ΔMW|+10% ΔMW',[[k,*[disp(u.get('change_MW')) for u in pair]] for k,pair in read('equipment_sensitivity').items()])
    p("""The following screens change one input at a time. Pressure changes apply to the entire NG path. Temperatures use signed °C, so a smaller magnitude at −155°C means a warmer outlet. A sets the scrub inlet and the external drop sets its outlet. Vary PR ethane against propane, LR ethane against equal methane and propane amounts, and SR methane with ethane and nitrogen in the mass ratio 4 to 1. The scrub mass variants violate the propane inventory before optimisation. A failed numerical search alone cannot prove infeasibility.

The two smooth solvers start from the same nominal solution. The best converged point must pass a 96-interval direct thermal replay within 0.1% conductance and 0.0001 K lower-limit tolerance. Work is calculated from the modified model. The screen omits a complete off-design utility and stream ledger. See input_screens.json for solver and rejection records.""")
    tab('Input|−10% ΔMW|+10% ΔMW',[[k,*[disp(v['change_MW']) if v['ok'] else v['reason'] for v in vv]] for k,vv in read('input_screens').items()])
    lim=read('limit_tests')
    p(f"""Reducing the upper SR intermediate pressure to 23.4 bar adds {lim['0.9']['delta_MW']*1000:.3f} kW. Increasing it to 28.6 bar changes demand by {lim['1.1']['delta_MW']*1000:.3f} kW. The nominal point still has {min(lim['0.9']['driver_slack']):.3f} MWe spare on its most constrained motor with 10% derating. This check is specific to nominal load. Other nonbinding-window tests report slack at the same point in limit_tests.json.""")
    p("""The design sensitivities in the baseline report use different specifications and cannot be combined with this table. In particular, a 10% increase in the selected motor efficiency of 0.97 would be impossible. The compressor efficiency choice dominates the small optimisation savings.

## F | Operating economics and control

By convention Flow− and Flow+ are ±10% of the nominal feed, FeedT−/FeedT+ are 27/33°C, C2−/C2+ are 0.052/0.062 mole fraction ethane with methane compensating. The ethane excursions are scenarios with no verified site range. Sea− is 3°C, Water4 is 4°C, and Sea+ limited uses 9°C and the reduced flow. Full feed at 9°C fails C1. An independent check at 4°C fixes the feed to nominal.""")
    tab('Case|MW|R1 / R2|A / B / L / S / mid bar(a)|Lowest driver margin MWe|Active constraints', [[n,f"{b['replay']['net_MW']:.5f}",seq(b['sol']['ratios'],6),seq(b['sol']['u'][6:],4),f"{b['replay']['audit']['min_motor_margin']:.4f}",', '.join(b['sol']['active'])+(' + SR mid upper' if 10 in b['sol']['bound_indices'] else '')] for n,b in cases.items()])
    p("""### Three single-valve controls

![Valve locations](figures/ratio_control_locations.png)

R1 measures NG.B before L and sets LR.B to R1 times measured flow using FV-L. R2 measures NG.L before S and sets SR.L via FV-S. The two local reference flows are equal because this boundary includes no intervening material removal. These valves use the assumed mass windows 100–200 and 85–175 kg/s and ideal flow tracking. A change in circulation recycles through compression. There is no net make-up in either ratio.

The outlet controllers at −80°C and −155°C trim these two targets. Low refrigerant superheat and low approach limit the request first. At nominal conditions the A gas return and B refrigerant return each need dry-margin control. Select the actually limiting branch as the load changes. The L approach overrides the LR request. In overload, clip pressure requests, track saturation in the outer integrators and reduce throughput when a driver or water limit prevents recovery. The abstract evaporation controls need confirmed speed or pressure authority to be implementable.

Hold each mass ratio at its own nominal value, retain all thermal specifications and reoptimise. Loss in kW means 1000 times the held minus the unconstrained optimum at that same disturbance. For the 3°C and 4°C dual holds, the fixed S and L flows determine the same S and L pressures as at nominal. Remove those redundant equality rows and solve the remaining constrained problem, then replay all equations. That correction overturns a preliminary failed solver status. Independently solve the S and L pressure roots for every dual hold and check 384 intervals. The final two columns include failed trials specifically to show why they fail. No penalty cost is assigned for an infeasible target.""")
    rc=read('ratio_recheck')
    tab('Case|R1 loss kW|R2 loss kW|Both kW|Both held L gap K|Both held S gap K',[[n,*[disp(loss(data[n][k])) for k in ['R1','R2','both']],*[disp(rc[n][k].get('approach')) for k in ['L','S']]] for n in order if n in data])
    p("""Water4 is an additional check at the reported lower intake temperature. The −10% feed and 9°C derated cases violate the L approach with both fixed. Lower ethane violates both L and S. Thus a single fixed pair is unsuitable across the tested envelope. Use feedforward plus feasible trims.
    
### R3 | What leaves when System 27 supplies PR

The supervisor specifies a different-composition stream entering the precooling line. Assume its tie-in lies upstream of the PR distribution split and its ratio uses measured total PR circulation upstream of injection. FV-27 alone modulates make-up. The denominator can only predict losses if they scale with circulation. For a closed loop no material leaves and R3 is constrained to zero. The trial addition is a separate hypothesis with a co-located external withdrawal of equal enthalpy, mass and composition. It would represent loss of that exact grade at the tie-in. A bleed of mixed PR is a different case. No physical connection or bleed is claimed.

For species i, dMᵢ/dt = m₂₇ w₂₇,ᵢ − mₒ wₒ,ᵢ. When no other inputs exist, both total mass and every species must close. Nominal test additions are ethane/propane, with weight fractions converted by wᵢ/Mᵢ and normalization. The proposed 0–0.15 kg/s valve span is Unconfirmed and only used in this alternative. The sealed case uses a locked valve.""")
    rr=water['nominal']['R3']
    tab('Hypothesis|Ratio|kg/s|C₂ wt% in / out|C₂ drift kg/h|Mass and composition close|Within trial range',[[k,f"{d['ratio']:.6g}",f"{d['kg_s']:.6f}",seq([100*d['w_make'][1],100*d['w_out'][1]],0),f"{d['drift_kg_h'][1]:+.3f}",d['balanced'],d['within_trial_valve']] for k,d in rr['trials'].items() if 'w_make' in d])
    p(f"""PR reference flow is {rr['reference_kg_s']:.5f} kg/s. Opening to the matched example ratio without any withdrawal accumulates {rr['trials']['no_loss_open']['accumulation_kg_h']:.3f} kg/h. If the loss is fixed in kg/s, schedule R3 = measured loss / measured PR circulation. If the same fraction is lost at every load, a constant R3 reproduces that loss. If a 90 wt% ethane supply replaces 65 wt% mixed PR, even a total-mass-matched valve produces +44.28 kg/h ethane and the opposite propane drift. Changing only the ratio cannot make both species balances vanish. A verified grade change or a separate composition-balancing boundary would be required. Do not infer an existing fourth controller. In the matched same-state case the boundary enthalpy terms cancel by construction. Without a measured loss and a make-up price, a nonzero economic optimum and SOC loss cannot be identified.""")
    p(f"""### Self-optimising variables after active constraints

Two local degrees of freedom remain at nominal conditions. Use SR mass ratio R2 and intermediate pressure Pm as coordinates. Let d = [(F/F₀−1)/0.1, (Tin−30)/3, (Tsea−6)/3, (xC₂−0.057)/0.005] using °C. Estimate the two rows of optimal slopes D from symmetric probes of 1% flow, 1 K feed temperature, 0.5 K sea temperature and 0.0005 mole fraction. The probes use the smooth model. The larger test steps use corrected nonlinear solutions. One attempted exact composition-probe correction reached its iteration limit, so the same smooth identification method is used for every column. The free-coordinate representation gives F = [D above I] and H = [I, −D], so HF = 0 by construction. This check establishes local first-order cancellation, without guarantees at active-set switches.

For y = [R2, Pm, d₁, d₂, d₃, d₄], hold Hy at [{seq(s['baseline'],8)}]. The two H rows are

    {seq(s['H'][0],8)}
    {seq(s['H'][1],8)}

Clip the pressure request to 12–26 bar. The fixed-coordinate and two-coordinate Hy trials reoptimise remaining variables to give an optimistic achievable loss. Pressure-only tests keep all other decisions at the disturbance optimum. These pressure tests therefore isolate the pressure contribution, assuming the rest of the supervisory system works. They are not a stand-alone complete feedforward controller. Pressure and flow measurements are treated as exact.""")
    tab('Case|Fixed Pm kW|Fixed R2 and Pm kW|Scheduled Pm kW|Two-coordinate Hy kW',[[k,*[disp(loss(s['cases'][k][j])) for j in ['fixed_mid','both_coordinates','pressure_Hy','Hy']]] for k in order])
    p("""![Ratio and pressure losses](figures/economic_losses.png)

The pressure-only schedule limits loss to under 0.5 kW in these cases when the other variables are already optimised. The two-coordinate Hy test improves the rich ethane case but incurs about 15.29 kW at +10% feed and has no accepted lean case. Use pressure scheduling with monitored approaches and a separate constrained R2 trim. Do not lock both ratios or rely on an unguarded linear schedule. Allow the active constraints to change, especially when the 26 bar upper bound is reached.

### Dynamics and tuning

The isolated-loop tuning calculations in BASE_v02.md give the assumed first-order time constants and tuning formulas. The additional local L/S model uses two cascaded valve-flow loops with 5 s holdup and 1 s delay, two temperature loops with 120 s lags and 15 s delays and the original flow constraints approximated by fractional saturation around nominal. Each inner inventory obeys dI/dt = commanded fractional valve flow after delay − delivered fractional flow and delivery = I/5. The outer temperature lags are driven by changes in feed and refrigerant flows plus the effect of L outlet temperature on both S inlets. Obtain gains by central perturbation of the segmented equations at constant conductance, ±0.0004 relative flow and ±0.001 K interstage temperature. The S expander work is recomputed with outlet temperature. These are local common terminal shifts. The 0.2 s Euler integration uses ±10% demand limits, ±25% command limits and conditional integration. At 60 s the feed rises 1%. A reference feedforward step of the same fraction is added to the flow commands with the ratio enabled. This idealised response does not simulate all safety selectors or prove transient constraint compliance.""")
    dyn=read('coupled_PI')
    tab('Method|L / S integrated absolute error K·s|L / S peak absolute error K|L / S maximum valve change, fraction',[[k,seq(u['IAE_Ks']),seq(u['max_abs_K'],5),seq(u['max_abs_valve'],5)] for k,u in dyn['tests'].items()])
    p("""![PI comparison](figures/coupled_PI.png)

Both tunings benefit from reference feedforward in this deterministic test. Ziegler–Nichols gives lower integrated error here and shows repeated sign changes. SIMC is the more conservative starting point for subsequent robustness tests. Neither set of gains is field-qualified.

## G | Audit and reproduction

The equipment table locates the 12-step work. Inputs, outputs and connections are the nominal CSVs. BASE_v02.md gives each unit's equations and rationale, disturbances, manipulated and controlled variables, individual and grouped objectives, full thermal profiles, PI parameters and the earlier design checks. The new results supersede its operating recommendations.""")
    tab('Stage|Computed and checked|Evidence or engineering still required',[
        ['A–B','Full source register, 109 additional external observations and 24 HEOS comparisons','Site feed range, receiver phase data, propane pairs and reconciliation of the cold liquid density error'],
        ['C1','Water NLP, three starts, profile, constraint plots, segmented operation and cap sensitivity','Site allocation, pump curve and physical bank selection'],
        ['C2–5','Six thermal equations and profile checks, separate branch loads, joint contour, pressure choices and local controls','As-built UA, flow distributions and pressure drops. No separate per-bundle Hy proof'],
        ['C6','Four water services, area and flow limits, operation inversions, multistart water optima, contours and local Hy tests','Real available area, shared header and water valve characteristics'],
        ['C7','Five compression sections, motor and suction checks, efficiency perturbations and pressure optimisation','Speed, surge, head maps and independent actuator count'],
        ['C8–10','JT and liquid expansion, receiver split, work credit and inventory constraints without artificial local optima','Actual installed valves, holdups, drains and level dynamics'],
        ['C11','Reference/valve diagram, economic holds, R3 species and loss alternatives','Confirm physical tie-in, loss routes, composition and Cv'],
        ['D–E','Shared states, unit and cycle residuals, constrained multistart dispatch, local price and grid tests','Unfixed gas and utility cuts, global optimality and uncomputed sensitivity cells'],
        ['F','Fixed-area economic losses, measurement combination, selector proposals and coupled L/S PI simulations','Measurement errors, plant tests, additional dynamic and actuator validation'],
        ['G','Runnable technical checkpoint and audit trail','Independent field acceptance and supervisor sign-off']])
    p(f"""assumptions.csv contains {counts['Confirmed']} Confirmed, {counts['Partial']} Partial, {counts['Unconfirmed']} Unconfirmed and {counts['FITTED']} FITTED parameter rows. Counts include grouped rows and historical cases. Experimental and source-table cells live separately in the source register and data files. Open sensitivity entries mean the change has not been calculated. The limited small-scale efficiency and interaction screens must not be interpreted as plant measurements. The central conclusions are conditional research results.

From the extracted folder with 64-bit Python 3.11 and PowerShell 7 or cmd run

    python -m pip install -r requirements.txt && python code/run.py

Execution regenerates the calculation chain, JSON, audit CSVs, reports and figures. Keep the curated data, basis, source and decision records. The numerical run needs no downloads after installing dependencies. The result order in reviewed.json is not the process flow order. The annualisation and HP boundary caveats, the unreconciled published stream balances and the receiver pressure cross remain as documented in the baseline. The study supports control design review only.""")
    (ROOT/'MODEL.md').write_text(frozen+'\n\n'+'\n'.join(out),encoding='utf8')
    b=ROOT/'BASE_v02.md'
    b.write_text(b.read_text(encoding='utf8').replace('figures/ratio_control_locations.png','figures/ratios_reference.png'),encoding='utf8')
    print('New report and audit complete',flush=True)
if __name__=='__main__':main()
