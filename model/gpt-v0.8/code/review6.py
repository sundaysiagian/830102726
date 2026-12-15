"""Compute the final review from saved trials and retain rejected attempts."""
from validate5 import read,save_csv
from basis import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import collections,csv,re
from collections import Counter
early=np.array([57.,32.,55.])
rated=np.array([65.,32.,65.])
def update_register(inv,stress):
    f=ROOT/'assumptions.csv'
    with f.open(encoding='utf-8-sig') as fp:
        r=csv.reader(fp);head=next(r);records={t[0]:t for t in r if not t[0].startswith('V6_')}
    def add(k,v,u,b,d,status='Unconfirmed'):
        key='V6_'+k;records[key]=[key,v,u,status,b,d]
    for j,name in enumerate(['PR','LR','SR']):
        m=read('reviewed')['nominal']['opt']['replay']['motor_MW'][j]
        add('ST02_'+name,early[j],'MWe','ST02 Table 2.1 early design only, comparison outside optimisation',
            'No change to optimum. Signed difference in MWe if comparator scaled 0.9 / 1.1 = '+' / '.join(f'{m-early[j]*a:+.4f}' for a in [.9,1.1]),'Confirmed')
    s=stress['nominal']
    add('selector_reserve',.02,'K for approach, kJ/kg for PR dry residual','Numerical operating policy. Superheat floor retained.',
        'At ±10% of reserve, nominal difference vs unguarded optimum kW = '+' / '.join(f"{s['margin_'+a]['delta_kW']:.6f}" for a in ['0.018','0.022']))
    add('thermal_reserve',.20,'K','Additional approach and dew superheat screen. No change to the economic optimum.',
        'Larger ±0.10 K sweep and tighter ±10% nominal policy results in reserve_check.csv.')
    add('common_error','-0.10 / 0 / +0.10','K','Common signal offset for the margin study, discrete tests only','Zero has no relative perturbation. See temperature_guard.csv for absolute cases.')
    add('controller_bias',.005,'relative','Four flow signals, signed patterns','Stress scenarios only. Optimum unaffected. See control_stress.csv and reserve_check.csv for ±10% changes to the SR bias magnitude.')
    add('feed_grid','0.01 / 0.001 / 0.0005 / 0.00025 / 0.0001','fraction of nominal','Discrete recovery search, final small steps conditional on failure','Numerical choices only. No maximum claimed. All trials in envelope.csv.')
    add('policy_inputs','eight static cases','F / water / Tin / xC2','Interior scenarios in policy6.fresh. H calculated from nominal sensitivities.','Inputs to an evaluation set only. Observed losses in control_trials.csv.')
    for key,nom,u,metric in [('inventory_time',60.,'s','C2_drift_kg'),('base',.0001,'kg/kg','IAE_kg_s'),('lag',5.,'s','IAE_kg_s'),('delay',1.,'s','IAE_kg_s'),('cap',.15,'kg/s','peak_mass_kg')]:
        add('MU_'+key,nom,u,'R3 isolated response only. No shaft feedback. Matched-loss ratio and cap repeat the R3 trial values.',
        'No effect on sealed optimum. '+metric+' low / high = '+' / '.join(f'{q[metric]:.6f}' for q in inv['sensitivity'][key]))
    add('MU_excitation','300 / 900 / 1000 / 1800','s','Reference 100 to 110 to 90%. Overload four times base between 300 and 900 s.','Test definition, independent of optimum. Half-step rerun for both PI designs in makeup_dynamics.json.')
    add('volume_proxy','36 / 42 / 42','m³/s','B07 design volumes used as hypothetical screens. No new machine limit.','0.9 / 1.0 / 1.1 screening counts in review6.json. No change to the motor-rating constrained optimum.','Partial')
    with f.open('w',encoding='utf8',newline='') as fp:
        w=csv.writer(fp);w.writerow(head);w.writerows(records.values())
    counts=dict(Counter(t[3] for t in records.values()))
    a=read('review_audit');a.update(counts=counts);dump('review_audit',a)
    return counts
def draw(q,inv,p):
    ink='#16344b';green='#007964';blue='#3273a3';orange='#b25321'
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':ink,'axes.titlecolor':ink,'axes.titleweight':'bold'})
    fig,(a,b)=plt.subplots(1,2,figsize=(11.8,4.8),layout='constrained',gridspec_kw={'width_ratios':[1.38,1.]})
    for k,c,name,m in [('constant',orange,'Constant SR with trim','o'),('selector',green,'Scheduled SR with trim','D')]:
        ys=[r['modes'][k].get('delta_kW',np.nan) for r in q.values()]
        a.scatter(range(1,35),ys,color=c,label=name,s=27,marker=m)
    for i in [10.5,26.5]:a.axvline(i,ls='--',color='#acbec5')
    a.set(xlabel='Case number in control_trials.csv',ylabel='Excess shaft demand at matched feed (kW)',xticks=[1,5,10,15,20,25,30,34],title='Cost of each steady-state policy',ylim=(-4,83))
    for x,n in [(5.5,'Core'),(18.5,'Joint'),(30.5,'Interior')]:a.text(x,76,n,ha='center',color=ink)
    a.legend(loc='upper right',bbox_to_anchor=(1,.86),fontsize=8)
    x=np.arange(3)
    for j,(v,c,k) in enumerate([(p,green,'Calculated input'),(early,blue,'ST02 design'),(rated,'#a7b7bf','B07 rating')]):
        bars=b.bar(x+.24*(j-1),v,.23,label=k,color=c)
        b.bar_label(bars,fmt='%.1f' if j==0 else '%.0f',fontsize=8,padding=2)
    b.set(xticks=x,xticklabels=['PR','LR','SR'],title='Three compressor trains',ylim=(0,88),ylabel='Electrical power (MW)')
    b.legend(ncol=2,loc='upper center',fontsize=8)
    for ax in (a,b):ax.grid(axis='y',alpha=.16);ax.set_axisbelow(True)
    fig.supxlabel('Policy tests use base thermal margins. Power bars use the nominal economic solution and two published design references.',fontsize=9)
    fig.savefig(ROOT/'figures/policy_power.png',dpi=165);plt.close(fig)
    fig,axes=plt.subplots(2,2,figsize=(11.5,6.2),layout='constrained')
    for i,(case,title,metric) in enumerate([('constant_loss','Constant loss during circulation changes','mass_kg'),('loss_stops','Withdrawal stops at 5 min','mass_kg'),('overload','Withdrawal exceeds supply capacity','mass_kg'),('wrong_grade','Ethane-rich make-up','C2_w')]):
        ax=axes.ravel()[i]
        for k,col,style in [('ratio',blue,':'),('SIMC',green,'-'),('ZN',orange,'--')]:
            r=inv['cases'][case][k];t=r['trace'];y=np.array(t[metric])
            if i==3:y=(y-y[0])*100
            ax.plot(np.array(t['time'])/60,y,color=col,label=k,ls=style,lw=1.6)
        ax.set(title=title,xlim=(0,30),ylabel='Inventory error (kg)' if i<3 else 'C2 change (mass % points)',xlabel='Time (min)')
        ax.grid(alpha=.16)
    axes[0,0].legend(ncol=3,fontsize=8)
    fig.supxlabel('Illustrative stock model with one supply valve. In the grade test, the three responses nearly coincide.',fontsize=9)
    fig.savefig(ROOT/'figures/inventory_response.png',dpi=165);plt.close(fig)

def main():
    q=read('control_laws');g=read('temperature_guard');env=read('envelope')
    dyn=read('makeup_dynamics');stress=read('control_stress');vol=read('volume_screen')
    baseline=read('reviewed')['nominal']['opt']['replay']
    v=env['nominal'][-1]['tests']['0.2']
    assert len(q)==len(g)==len(env)==34
    modes=['selector','constant','fixed'];summary={}
    for tag,rows in [('Core',list(q.values())[:10]),('Joint',list(q.values())[10:26]),('Interior',list(q.values())[26:]),('All',list(q.values()))]:
        s={};summary[tag]=s
        for k in modes:
            t=[a['modes'][k] for a in rows if a['modes'][k]['accepted']]
            assert all(r['rank']==11 and r['residual']<=1.e-6 and r['delta_kW']>=-.005 for r in t)
            s[k]=dict(total=len(rows),passed=len(t),worst_kW=max(r['delta_kW'] for r in t),mean_kW=np.mean([r['delta_kW'] for r in t]))
    assert [summary['All'][k]['passed'] for k in modes]==[34,34,20]
    trials=[r for d in g.values() for r in d.values()]
    assert len(trials)==102
    nt=sum(t['initial']['margin_pass'] for t in trials);na=sum(t['passed'] for t in trials)
    assert all(z[-1]['passed'] for z in env.values())
    rec=[r for z in env.values() for r in z[-1]['tests'].values()]
    for r in rec:
        w=r['water'];a=r['audit'];candidate=r['candidate']
        assert r['pass_all'] and w['all_hardware'] and w['header_within_limits'] and abs(w['MW_residual'])<1.e-7
        assert abs(sum(r['motor_MW'])*.97-candidate['recovery']-r['net_MW'])<1.e-6
        assert min(a['min_gap'],a['min_sh'])>=2.+candidate['margin']-2.e-5
        for k,m in candidate['unit_residuals'].items():
            assert np.max(abs(np.array(m)-r['independent'][k]))<1.e-7
    units=np.array([x for r in rec for k,x in r['independent'].items() if not k.startswith('boundary')])
    whole=np.array([x for r in rec for k,x in r['independent'].items() if k.startswith('boundary')])
    assert units.shape==(3264,6) and whole.shape==(102,6)
    mc=np.max(abs(units),axis=0);mw=np.max(abs(whole),axis=0)
    assert max(max(mc),max(mw))<1.e-6
    num=sum(z[0]['passed'] for z in env.values())
    shifts={n:[z[0]['fraction'],z[-1]['fraction']] for n,z in env.items() if len(z)>1}
    vmax=max(r['water']['m3_h'] for r in rec)
    design=np.array([36.,42.,42.])
    counts={str(k):sum(all(np.all(np.array(t['inlet_m3_s'])<=k*design) for t in z[-1]['tests'].values()) for z in env.values()) for k in [.9,1.,1.1]}
    assert len(vol)==34-counts['1.0']
    assert all(z[-1]['volume_pass'] for z in vol.values())
    stress_count=sum(t['accepted'] for test in stress.values() for t in test.values())
    assert stress_count==45
    # Electronic input before expander credit. Design benchmarks are not calibration data.
    power=[];pr=[]
    for n,d in read('reviewed').items():
        v0=d['opt']['replay'];m=np.array(v0['motor_MW'])
        assert abs(.97*sum(m)-v0['recovered_MW']-v0['net_MW'])<1.e-6
        for name,a,b,c in zip(['PR','LR','SR','Total'],[*m,sum(m)],[*early,sum(early)],[*rated,sum(rated)]):
            power.append([n,name,a,b,a-b,100*(a/b-1),c,c-a,a/c])
    save_csv('power_design','case train model_MWe ST02_MWe diff_MWe diff_pct B07_rating_MWe rating_spare_MWe load_fraction',power)
    m=np.array(baseline['motor_MW'])
    draw(q,dyn,m)
    cnt=update_register(dyn,stress)
    z=v['candidate'];ld=stress['nominal']['liquid_only']
    results=dict(policy=summary,flow_tests_passed=stress_count,original_guard=nt,added_guard=na,attempts=sum(len(y) for y in env.values()),water_and_thermal_before=num,
        water_and_thermal_after=sum(y[-1]['passed'] for y in env.values()),adjustments=shifts,triple_count=len(env),
        unit_max=mc,global_max=mw,volume_counts=counts,max_header_m3_h=vmax,nominal_power=power[:4],counts=cnt,
        min_spare_MWe=min(r['audit']['min_motor_margin'] for r in rec),max_volume_m3_s=np.max([r['inlet_m3_s'] for r in rec],axis=0),
        max_UA_change_MW_K=max(r['audit']['max_UA_refinement'] for r in rec),max_water_residual_MW=max(abs(r['water']['MW_residual']) for r in rec),
        min_gap_K=min(r['audit']['min_gap'] for r in rec),min_superheat_K=min(r['audit']['min_sh'] for r in rec))
    dump('review6',results)
    def table(k):
        a=summary[k]
        return '|'+k+'|'+'|'.join(f"{a[x]['passed']}/{a[x]['total']} · {a[x]['worst_kW']:.2f}" for x in modes)+'|'
    s=[];append=s.append
    append(f"""## v0.6 | What the control tests establish

The nominal economic solution gives **{baseline['net_MW']:.6f} MW net shaft work rate**. The proposed temperature-trimmed policy at a 2.20 K target gives **{v['net_MW']:.6f} MW**, a {1000*(v['net_MW']-baseline['net_MW']):.3f} kW difference at equal feed. Both are model results. Pressure drops, installed conductances, valve authority, charge composition and the position of the real compressor operating points remain uncertain.

|Nominal quantity|Economic solution|2.20 K policy|
|---|---:|---:|
|High-pressure product, kg/s|{baseline['ledger']['streams']['NG.S']['kg_s']:.6f}|{v['product_kg_s']:.6f}|
|High-pressure product, mol/s|{baseline['ledger']['streams']['NG.S']['mol_s']:.4f}|{v['product_mol_s']:.4f}|
|Three electric motors, MW|{sum(m):.6f}|{sum(v['motor_MW']):.6f}|
|R1, kg LR/kg NG|{read('integrity')['nominal']['ratios'][0]:.8f}|{v['ratios'][0]:.8f}|
|R2, kg SR/kg NG|{read('integrity')['nominal']['ratios'][1]:.8f}|{v['ratios'][1]:.8f}|
|R3, kg added/kg PR|0|0|

The product boundary excludes final expansion, end flash and nitrogen rejection. No saleable LNG rate follows without downstream yields and availability. Use the economic ratios in the flowsheet as reference values. The commanded values depend on the chosen margin.

![Ratio references and manipulated valves](figures/ratio_control_locations.png)

## F | Single-valve policy with temperature overrides

**Control objective.** Reproduce near-optimal operation without solving a new minimum-power problem at each disturbance. Mass flows refer to the entire stream. Each station multiplies the local upstream measured reference by the requested mass ratio, then sends one flow setpoint to one valve controller. The valve positions and pressure drops are unknown. All ranges below are assumed flow equivalents.

|Station|Reference meter|Single final element|Nominal guarded flow|Action|
|---|---|---|---:|---|
|R1 before L|NG.B|FV-L on LR.B, 100–200 kg/s|{z['u'][4]:.4f} kg/s|Trim until minimum L approach reaches target. LR must absorb both NG and SR duties.|
|R2 before S|NG.L|FV-S on SR.L, 85–175 kg/s|{z['u'][5]:.4f} kg/s|Use scheduled SR demand. Increase only when the S approach would be too small.|
|R3 ahead of PR split|PR.0 upstream of addition|FV-27 on hypothetical external line|0 kg/s|Match verified withdrawals by component. Zero for the closed loop.|

For R3 the supervisor's System 27 description and the published System 26 make-up function remain unresolved. The proposed connection is upstream of the PR split. If the source actually joins the opposite side of a separator, reference the replenished inventory and use that phase's withdrawal composition. A change to vapour-only losses requires recalculation of each component balance. A mixed withdrawal cannot continuously offset a source with different composition at constant charge composition. Separately measured selective losses or an additional composition degree of freedom would be needed. No such routing is presumed.

**Numerical definition.** Let d = [(F/F₀ − 1)/0.10, (Tfeed − 30)/3, (Tsea − 6)/3, (xC₂ − 0.057)/0.005]. Use temperature differences in K, F₀ = {feed:.8f} kg/s. The water inlet is measured. Apply the nominal sensitivity matrix from soc_operating.json as [R2 demand, SR intermediate pressure] = baseline − H[:,2:] d. Rounded for reading,

    R2 demand = 0.77953821 − 0.00160200 d1 − 0.00019392 d3 − 0.00278090 d4
    pI = clip(25.23773349 − 0.88237275 d1 + 0.53107518 d3 + 0.31112425 d4, 12, 26) bara

The inlet gas temperature term is zero in this local map because the cooler targets 12°C. Hardware capacity can still restrict throughput. The assumed speed or pressure controls must be able to realize these pressures. A and B pressure demands each target the first binding dry-return margin among two branches or the upper pressure bound. In the expanded test an A or B minimum approach can also limit that level. Maintain product and intermediate temperature targets through the corresponding circulation pressure and branch flows. Use the actual selected input for tracking according to RL20. The static model assumes the inner loops reach their targets. It cannot certify a switching transient or valve travel.

Six fixed-area equations and five controller equations determine six flows and five pressures. For the S override solve min(actual SR minus requested SR, S approach minus target) = 0 after scaling. Both residuals must be nonnegative and one must vanish. The same minimum-slack logic applies to the pressure ceilings. R1 is the result of ideal approach trim, so a constant indicated-flow error is rejected when the trim has authority. In a flow hold, true manipulated demand equals ratio times true reference times (1 + reference bias)/(1 + manipulated bias). A direct solver sets the first six area errors and the five policy residuals to zero. SciPy least_squares TRF uses an interpolated start and direct property refinement, ftol = xtol = gtol = 3×10⁻¹¹, at most 95 evaluations per pass. Retain only direct solutions with maximum scaled equality residual ≤10⁻⁶ and satisfactory independent replay. Division by 60 for enthalpy slacks and pressure weights 5 and 10 condition the system. They are numerical scales, not tuning gains.

**Comparison at matched feed.** Each cell lists passes over attempted cases and the worst accepted shaft penalty in kW. The base policy has 0.02 K extra L/S approach and 0.02 kJ/kg extra PR dry enthalpy. Each policy uses the same pressure schedule. Fixed holds both circulation ratios. Constant SR retains R1 trim and the S override. The 34 labels include repeated physical conditions, previously reduced rates and eight additional interior challenges. No statistical probability of success is implied.

|Test set|Scheduled SR with trim|Constant SR with trim|Both fixed|
|---|---:|---:|---:|
"""+'\n'.join(table(k) for k in summary)+f"""

The eight interior controls were solved before local economic comparisons using three starts, IPOPT and SLSQP refinement. Retain every attempt in control_laws.json. These are best accepted local references. A lower loss among feasible cases cannot compensate for a failed constraint. No economic loss is assigned across different feed rates without a product valuation. The older tests below that retain optimization of other inputs answer a separate question.

The {stress_count} additional tests include combined ±0.5% signal errors, small reserve changes and a hypothetical liquid-only measurement. Omitting {abs(ld['bias'][3])*100:.4f}% of the SR mass raises nominal demand by {ld['delta_kW']:.2f} kW against the economic reference. This is an omitted-stream scenario based on PR76. GERG-2008 predicts a different phase state here. MM12 does not establish a meter bias. Verify total flow on a suitable unbranched section and quantify lag and flashing. See control_stress.csv and reserve_check.csv.

![Policy loss and independent design power comparison](figures/policy_power.png)
""")

    append(f"""## F | Thermal reserve, cooling capacity and balances

**Screening rule.** Use a 2.20 K approach and superheat target. If a common reading is true value plus 0.10, zero or −0.10 K, enforcing the measured target corresponds to respective true targets of 2.10, 2.20 and 2.30 K. This is a deterministic common-offset test. It excludes independent drift, delays and spatially missed pinches. PR dry reserve uses h(p,Tdew + target) above the 2 K reference with a 31-point pressure spline. The direct flash and 384-interval profile check the realized temperatures. Hence the 0.20 row in control_stress.csv, which uses an enthalpy increment for PR, is different from the all-temperature case in reserve_check.csv.

At the starting rates, the original policy met **{nt}/102** temperature tests. Additional A/B approach selectors raised this to **{na}/102**. A repeated 90% feed, 4°C seawater and lean-gas case had a minimum of 2.28526 K at the 2.30 K request before override. The original residuals remain in temperature_guard.json. Enforcing both TEOS-10 water capacity and all three thermal targets at one feed per case gave **{num}/34** starting passes. The starting points already include earlier rate restrictions.

|Case label|Starting feed, % of nominal|Tested passing feed, %|Original obstacle|
|---|---:|---:|---|""")
    for n,(a,b) in shifts.items():
        cause='C1 water or area' if env[n][0]['tests']['0.2'].get('reason')=='TEOS C1' else 'Controller residual'
        append(f'|{n}|{100*a:.5f}|{100*b:.5f}|{cause}|')
    append(f"""
The feed scan tried {results['attempts']} rate and condition combinations including starting points. At each one, test all three offsets. Step down by one percentage point for thermal problems. For a C1-only failure, first try 0.10 percentage point and then the coarser grid. If all fail, probe 0.05, 0.025 and 0.01 percentage point reductions from the starting point. The final fine-grid cases at 9°C water, 33°C gas and xC₂ = 0.052 converge at {100*shifts['F90_W9_T33_C52'][1]:.5f}% feed. The two labels share a physical state after derating. Their C1 water demand reaches {env['F90_W9_T33_C52'][-1]['tests']['0.2']['water']['services']['C1']['w']:.2f} kg/s against 1,200 kg/s assumed. More reduction did not reliably solve the controller equations. These cases warrant redesign or additional operating freedom before use. A failed root solve is inconclusive about physical feasibility. No continuous range or maximum feed is certified.

**Independent balances.** At each of the final 102 points, rebuild unit totals from mass flow, mole fractions, molecular weights, specific enthalpies, heat rejected and work input. Sum inlet minus outlet plus work minus rejected heat. Recompute the outer boundary independently with feed, high-pressure product and the external scrub cut, retaining the proxy heat term. Compare unit rows against the original ledger. The following maxima cover 3,264 unit rows and 102 plant rows in envelope_balances.csv. The five water services are checked separately using the same duties and a revised seawater enthalpy curve. Reallocated water does not alter the fixed process outlet states.

|Maximum absolute residual|Single unit|Outer boundary|
|---|---:|---:|
|Mass, kg/s|{mc[0]:.3e}|{mw[0]:.3e}|
|Largest individual component, mol/s|{max(mc[1:5]):.3e}|{max(mw[1:5]):.3e}|
|Energy, MW|{mc[5]:.3e}|{mw[5]:.3e}|

Maximum mixed-water energy residual is {results['max_water_residual_MW']:.3e} MW. Peak return volume is {vmax:,.1f} m³/h, leaving an arithmetic difference of {51000-vmax:,.1f} m³/h relative to P26. Other site demand and the actual mixing point remain unknown. Applying the 10 K rise to each service is an engineering choice. This calculation cannot determine site compliance. The largest 96-to-384 interval UA difference is {results['max_UA_change_MW_K']:.6f} MW/K. Small balance residuals demonstrate arithmetic consistency and give no guarantee of property accuracy.

## D | Comparison with the original electrical design

ST02 Table 2.1 identifies loads for the three refrigeration trains at 132 kV. Its reported design values have a clearer boundary than KU's approximate 150 MW. B07 gives later driver ratings, so use these for the upper bounds. Compare modeled motor inputs before the separate expander credit. A 97% motor efficiency remains assumed. Neither source gives synchronized operating loads.

|Train|Calculated MWe|ST02 MWe|Difference, %|B07 rating MWe|Spare MWe|
|---|---:|---:|---:|---:|---:|""")
    for n,k,a,b,d,pc,c,h,r in power[:4]:
        append(f'|{k}|{a:.3f}|{b:g}|{pc:+.2f}|{c:g}|{h:.3f}|')
    append(f"""
Electrical input of {sum(m):.3f} MW gives {sum(m)*.97:.3f} MW shaft power. Subtract {baseline['recovered_MW']:.3f} MW of refrigerant expander work for the objective. The {144-sum(m):.3f} MW difference to ST02 remains unexplained. Design allowance, efficiency, feed, pressure losses and operating conditions cannot be separated with these data. Keep this discrepancy visible. See power_design.csv for the ten benchmarks.

**Machine sensitivity.** Minimum electrical headroom over the final thermal trials is {results['min_spare_MWe']:.3f} MWe. Peak inlet volumes by train are {', '.join(f'{x:.2f}' for x in results['max_volume_m3_s'])} m³/s. Treating the B07 design inlets of 36, 42 and 42 m³/s as provisional ceilings would pass {counts['1.0']}/34 labels at those feeds, or {counts['0.9']} and {counts['1.1']} at −10% and +10%. The assumed SR ceiling is exceeded in five cases. Repeating the three-margin water and thermal checks on a one-percentage-point grid gives the following first passing rates. These are sensitivity results pending speed, head, surge and choke maps.

|Case|Starting feed, %|Passing feed, %|Peak SR inlet at passing feed, m³/s|
|---|---:|---:|---:|""")
    for n,seq in vol.items():
        append(f"|{n}|{100*seq[0]['record']['fraction']:.1f}|{100*seq[-1]['record']['fraction']:.1f}|{seq[-1]['max_m3_s'][2]:.3f}|")
    t=dyn['tuning'];dc=dyn['cases']
    append(f"""
## F | R3 inventory dynamics and tuning

A sealed steady loop has no make-up demand. The following tests are conditional on a homogeneous loss of 0.0001 kg/kg PR and a separate hypothesized supply line rated 0–0.15 kg/s. PR circulation is {dyn['ref']:.5f} kg/s. Assume an inventory equivalent to 60 s of this flow. The PR charge is 65% C₂ by mass. Track total mass M and component mass Mi using dM/dt = actual make-up − loss and dMi/dt = make-up × supply mass fraction − loss × Mi/M. Match boundary states for the isolated balance. No heat effect or composition feedback into the plant is modeled here.

Feed forward the reference multiplied by the trial ratio. Add PI correction on target minus actual inventory, limit the demand and suspend integration when further action would increase saturation. For the admitted supply, assume a 5 s lag and 1 s delay. A valve demand in kg/s acts on inventory through exp(−θs)/[s(1+τs)]. Combining the full lag and delay for the SIMC approximation gives θeff = 6 s. With τc = θeff and unit integrating gain, Kc = 1/(2θeff) and Ti = 8θeff. For ZN solve atan(ωτ) + ωθ = π/2 on the original lag model. Ku = ω√(1+(ωτ)²) = {t['Ku']:.5f} s⁻¹, Pu = {t['Pu']:.4f} s. PI settings Kc in s⁻¹ and Ti in seconds are SIMC ({t['SIMC'][0]:.5f}, {t['SIMC'][1]:.3f}) and ZN ({t['ZN'][0]:.5f}, {t['ZN'][1]:.3f}).

The circulation steps from 100% to 110% at 300 s and to 90% at 1,000 s. Use forward Euler at 0.1 s through 1,800 s. Half-step checks for both PI methods change peak absolute inventory deviation by at most {max(abs(v['peak_diff_kg']) for v in dyn['dt_checks'].values()):.6f} kg. The table reports integrated absolute inventory error, kg·s. Closed holds the supply shut. Ratio uses feedforward alone. The onset test assumes the loss is recognized when it starts.

|Scenario|Closed|Ratio|SIMC PI|ZN PI|
|---|---:|---:|---:|---:|""")
    for n,r in dc.items():append('|'+n.replace('_',' ')+'|'+'|'.join(f"{r[k]['IAE_kg_s']:.3f}" for k in ['closed','ratio','SIMC','ZN'])+'|')
    append(f"""
SIMC has lower error for a proportional loss and ZN for a constant loss. No single PI wins all tests. If losses cease at 300 s, the one-sided SIMC loop retains {dc['loss_stops']['SIMC']['end_mass_kg']:.4f} kg excess. At four times nominal withdrawal from 300 to 900 s it reaches {dc['overload']['SIMC']['peak_mass_kg']:.3f} kg absolute deviation. Changing supply to 90 wt% C₂ at 300 s gives {dc['wrong_grade']['SIMC']['C2_drift_kg']:+.3f} kg of ethane drift even when total mass recovers. Do not commission an inventory-only correction without a component balance.

![R3 make-up stress tests](figures/inventory_response.png)

**Review limits.** The steady-state controller equations, separate inventory simulations and earlier low-order flow dynamics do not provide an integrated transient plant model. The two compressor references describe different quantities. Keep the model conditional until machine maps, measured loads, installed valve and exchanger data, process composition, water allocation and make-up routing are available. Parameter counts are grouped register entries. Some sensitivities remain local screens, ranges or algebraic effects rather than independent plant reoptimisations. No guarantee of global optimality is made. Earlier calculations follow for traceability. The applied operating and temperature checks above take precedence where their assumptions differ.
""")
    f=ROOT/'MODEL.md';text=f.read_text(encoding='utf8')
    head=text.split('<!-- operating3 -->')[0].strip()
    tail='## v0.5 | Operating decision'+text.split('## v0.5 | Operating decision',1)[1]
    tail=re.sub(r'assumptions.csv contains \d+ Confirmed, \d+ Partial, \d+ Unconfirmed and \d+ FITTED',f"assumptions.csv contains {cnt['Confirmed']} Confirmed, {cnt['Partial']} Partial, {cnt['Unconfirmed']} Unconfirmed and {cnt['FITTED']} FITTED",tail)
    tail=tail.replace('![Ratio controllers](figures/ratio_control_locations.png)','See the ratio locations in the v0.6 study.').replace('![Valve locations](figures/ratio_control_locations.png)','See the ratio locations in the v0.6 study.')
    f.write_text(head+'\n\n<!-- operating3 -->\n\n'+'\n'.join(s)+'\n\n'+tail,encoding='utf8')
    print('Review 6',cnt,num,len(env),vmax)
if __name__=='__main__':main()
