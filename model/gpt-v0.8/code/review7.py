"""Generate the v0.7 report exclusively from the independent trial results."""
from basis import *
from validate5 import read,save_csv
import csv,re,collections,gsw
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ink='#18394d';green='#037765';blue='#315f90';clay='#b44822';g0='#dbe3e8'
def rows(s):
    with (ROOT/'results'/(s+'.csv')).open(encoding='utf8') as f:return list(csv.DictReader(f))
def plots(o,p,t,a,rr):
    plt.rcParams.update({'font.size':10,'axes.titleweight':'bold','axes.titlecolor':ink,'axes.labelcolor':ink,'axes.spines.top':False,'axes.spines.right':False})
    fig,(x,y)=plt.subplots(1,2,figsize=(11.5,4.9),layout='constrained')
    for ax in (x,y):ax.grid(axis='x',color=g0,lw=.65);ax.set_axisbelow(True)
    labels=['75%   J03','82%   Basis','85%   B19','ST02 design']
    data=np.array([o[str(k)+'_0.97']['best']['replay']['motor_MW'] for k in [.75,.82,.85]]+[[57.,32.,55.]])
    z=np.arange(4);offset=np.zeros(4)
    for j,col in enumerate([green,blue,'#82649e']):
        x.barh(z,data[:,j],left=offset,height=.57,color=col,label=['PR','LR','SR'][j])
        for i in z:x.text(offset[i]+data[i,j]/2,i,f'{data[i,j]:.1f}',color='white',ha='center',va='center',fontsize=9)
        offset+=data[:,j]
    x.set(yticks=z,yticklabels=labels,xlim=(0,166),ylim=(3.55,-.64),xlabel='Electrical input (MW)',title='Efficiency changes the load')
    for i in z:x.text(offset[i]+1,i,f'{offset[i]:.1f}',va='center',color=ink,fontweight='bold')
    x.legend(loc='upper left',bbox_to_anchor=(0,-.10),frameon=False,ncol=3)
    for j,(k,c,title) in enumerate([('relative_head_pct',blue,'Polytropic head'),('relative_V_pct',green,'Inlet volume flow')]):
        bar=y.barh(np.arange(3)+.32*j,[v[k] for v in p.values()],height=.29,color=c,label=title)
        y.bar_label(bar,fmt='%.1f%%',padding=4,color=ink,fontsize=9)
    y.set(xlim=(-32,0),ylim=(2.94,-.66),yticks=np.arange(3)+.16,yticklabels=list(p),title='Model compared with B07',xlabel='Difference from design point (%)')
    y.legend(loc='upper left',bbox_to_anchor=(0,-.10),frameon=False,ncol=2,fontsize=9)
    fig.supxlabel('Left  •  Literature assumptions at the same nominal feed.    Right  •  Section heads summed along the compression path at 82%.',fontsize=9)
    fig.savefig(ROOT/'figures/load7.png',dpi=170);plt.close(fig)
    fig,(x,y)=plt.subplots(1,2,figsize=(11.8,5),layout='constrained',gridspec_kw={'width_ratios':[1.,1.2]})
    for i,k in enumerate('AB'):
        v=a[k]
        for j,(suffix,col) in enumerate([('_PR',blue),('',green)]):
            yy=2*i+j
            vals=[v['liquid'+suffix]*100,v['vapour'+suffix]*100]
            x.plot(vals,[yy,yy],c=col,marker='o',lw=3)
            for w in vals:x.text(w,yy-.19,f'{w:.2f}',ha=('right' if 87<w<90 else 'center'),va='bottom',color=col,fontsize=9)
    x.axvline(90.,color=clay,ls='--',lw=1.4,zorder=0)
    x.set(xlim=(60,96),ylim=(3.56,-.85),yticks=range(4),yticklabels=['A   PR76','A   GERG','B   PR76','B   GERG'],xlabel='Ethane mass fraction (%)',title='Which loss grades can match?')
    x.text(89.6,3.41,'Assumed supply 90%',ha='right',fontsize=9,color=clay)
    for j,(mode,clr,title,mark) in enumerate([('nearest_0.01',clay,'Nearest 0.01 bar','x'),('nearest_0.001',blue,'Nearest 0.001 bar','o'),('below_0.001',green,'Lower 0.001 bar','^')]):
        data=[v[mode]['min_sh'] for v in rr.values()]
        y.scatter(np.arange(len(rr))+.16*(j-1),data,c=clr,label=title,marker=mark,s=34)
    y.axhline(2.,c=clay,lw=.9,ls='--');y.axhline(2.2,c=green,lw=.9,ls='--')
    y.set(xticks=range(len(rr)),xticklabels=['Base','F−','Sea−','Sea+*','C2−','F+','C2+','T−','T+','4°C'],ylim=(-.27,3.16),ylabel='Minimum superheat (K)',title='Sensitivity to pressure rounding')
    y.tick_params(axis='x',labelsize=8)
    y.legend(loc='upper center',ncol=2,frameon=False,fontsize=8)
    fig.supxlabel('Each line spans liquid to vapour grade. Dashed horizontal lines mark 2.0 and 2.2 K.   * Earlier summer feed restriction applies.',fontsize=9)
    fig.savefig(ROOT/'figures/grade_and_trim.png',dpi=170);plt.close(fig)
def register(o,t,rr):
    f=ROOT/'assumptions.csv'
    with f.open(encoding='utf8') as fp:
        c=csv.reader(fp);h=next(c);d={v[0]:v for v in c if v and not v[0].startswith(('V7_','V8_'))}
    def add(k,v,u,basis,effect,status='Unconfirmed'):
        k='V7_'+k;d[k]=[k,v,u,status,basis,effect]
    def both(label,metric):return ' / '.join(f'{x[metric]:.6f}' for x in label)
    new=read('capacity7')['nominal@0.738_0.97'][0]
    high=o['0.902_0.97']['best']['replay']
    d['eta_compressor'][-1]=f"±10% from 0.82. Net MW {new['net_MW']:.6f} / {high['net_MW']:.6f}. Low case fails fixed 6 K water policy and passes variable TEOS water. See capacity7.csv."
    d['eta_motor'][-1]="Low 0.873 gives "+f"{sum(o['0.82_0.873']['best']['replay']['motor_MW']):.6f} MWe. At +10% above 0.97 the efficiency exceeds unity."
    for eta,ref in [(.75,'J03 §4.2'),(.85,'B19 Table 3')]:
        z=o[str(eta)+'_0.97']['best']['replay']
        add('efficiency_'+ref[:3],eta,'fraction',ref+' model input. Only compressor efficiency changed.',
            f"Alternative nominal electrical demand {sum(z['motor_MW']):.6f} MW. Baseline ±10% in eta_compressor.",'Partial')
    add('path_eta','constant by section','path definition','TE21 integration, each eta_p solved from the simulated discharge','No change to optimum. Equivalent path heads compared at 32, 64 and 128 log-pressure increments.')
    add('heads','135 / 170 / 320','kJ/kg','B07 Table 1 total polytropic heads. Used only as benchmarks.','No change to optimum. Head ratios against design divided by 0.9 or 1.1. See benchmark7.csv.','Confirmed')
    add('R3_B_route','both B letdowns','hypothesis','Loss sampled from equilibrium phases, same fraction removed from each branch. Pre-addition PR reference.','Discrete route. A fails at 90 wt% ethane. See grade7.csv.')
    add('R3_source_state','26 / sea+6','bara / °C','Conditioned at the HP header, after valve, same T as cooler outlet.','Boundary supply pressure fixed to header. Changed supply conditioning and valve pressure drop remain open. No upstream cost model.')
    add('R3_ratio',.0001,'kg/kg PR','Hypothetical proportional loss case only. Sealed optimum stays zero.',
        '±10% untrimmed PR shaft difference in kW vs sealed = '+both([t['rate_low'],t['rate_high']],'change_kW'))
    add('R3_grade',.9,'ethane mass fraction','Propane balances the binary makeup. System 27 assay unknown.',
        f"81 wt% gives {t['grade_low']['change_kW']:.5f} kW before pressure trim. 99 wt% is outside the coexisting B grades.")
    add('R3_flat_loss',read('trim7')['nominal']['scaled']['solution']['loss'],'kg/s','Nominal simulated loss imposed across ten labels as alternative disturbance.','At fixed PR reference the required ratio changes by ±10% for ±10% loss. See trim7.csv for re-solved rates.')
    add('pressure_steps','0.001 / 0.01','bar','Counterfactual pressure resolution. Nearest and downward quantization in absolute bar.',
        '±10% around 0.001 bar, nominal nearest-grid minimum superheat K = '+both([rr['nearest_0.0009'],rr['nearest_0.0011']],'min_sh'))
    add('exergy_T0','sea+273.15','K','Reference at the measured-variable inlet. External scrub excluded.','No change to optimum. At fixed flows and entropy generation, ±10% of T0 scales destroyed exergy ±10%.')
    with f.open('w',encoding='utf8',newline='') as fp:
        z=csv.writer(fp);z.writerow(h);z.writerows(d.values())
    return dict(collections.Counter(v[3] for v in d.values()))

def main():
    reopt=read('reopt7');o=reopt['nominal'];p=read('head7')['nominal']['trains']
    grade=read('grade7')['cases'];trim=read('trim7');r3=read('routing7');rounding=read('round7')
    a=grade['nominal'];pr=a['B'];t=trim['nominal']['scaled'];ds=t['solution']
    counts=register(o,r3['nominal'],rounding['nominal'])
    audit=read('review_audit');audit['counts']=counts;dump('review_audit',audit)
    assert all(v['B']['possible'] and not v['A']['possible'] and 0<v['B']['share_PR']<1 and v['A']['share_PR']>1 for v in grade.values())
    ph=read('sourcephase7')
    assert ph['nominal']['MU']['GERG_phase']=='iphase_gas' and all(v['PR.add']['GERG_phase']=='iphase_liquid' for v in ph.values())
    ef=[.75,.82,.85]
    loads=[sum(o[str(i)+'_0.97']['best']['replay']['motor_MW']) for i in ef]
    assert abs(loads[1]-sum(v['model_MWe'] for v in p.values()))<1e-5
    assert all(len(q['runs'])==3 for q in o.values())
    ex=read('second7');ext=[v for n,x in ex.items() for v in x.values()]
    assert not any(b['violates'] for b in ext)
    es=ex['nominal']['guarded'];des=es['unit_destruction_MW']
    check=gsw.entropy_from_t(34.7118,28.7856,10.)
    assert abs(check-400.3894252787245)<1e-8
    tr=[v for n,w in trim.items() for v in w.values()]
    untrim=[v['proposed'] for v in r3.values()]
    cap=read('capacity7')
    assert all(v[-1]['alternative_pass'] for v in cap.values())
    assert all(v['passes_extra_0p2'] for v in tr)
    assert all(v['passed'] for v in untrim)
    out=[]
    for name,x in p.items():
        for ratio in [.9,1.,1.1]:
            out.append([name,ratio,x['sum_head_kJ_kg'],x['reference_kJ_kg']*ratio,x['sum_head_kJ_kg']/(x['reference_kJ_kg']*ratio)-1,x['V_actual_m3_s'],x['V_design_m3_s']*ratio,x['V_actual_m3_s']/(x['V_design_m3_s']*ratio)-1])
    save_csv('benchmark7','train scale head_kJ_kg reference_kJ_kg gap_fraction V_m3_s reference_m3_s volume_gap_fraction',out)
    plots(o,p,t,a,rounding)
    resolution={}
    for k in rounding['Flow-']:
        series=[q[k] for q in rounding.values()]
        resolution[k]=dict(roots=sum(v['solved'] for v in series),base=sum(v.get('passed',False) for v in series),extra=sum(v.get('passes_extra_0p2',False) for v in series),min_sh=min(v['min_sh'] for v in series if v['solved']))
    E=rows('reopt7');f=rows('trim7')
    mxunit=np.max([v['maxres'] for v in tr],axis=0);mxglob=np.max(abs(np.array([v['outer'] for v in tr])),axis=0)
    assert max(max(mxunit),max(mxglob))<1e-6
    recs=[k for w in read('head7').values() for k in w['sections'].values()]
    pmax=max(max(abs(v['gibbs_error']),abs(v['vdp_error'])) for v in recs)
    s=dict(counts=counts,low_MWe=loads[0],nominal_MWe=loads[1],high_MWe=loads[2],polytropic_error_kJ_kg=pmax,
      reoptimizations=len(E),initial_pass=sum(q['passes_TEOS']=='True' for q in E),followups=len(cap),
      exergy_states=len(ext),min_destroyed_MW=min(v['minimum_unit_MW'] for v in ext),max_exergy_error_MW=max(abs(v['residual_MW']) for v in ext),
      GSW_example=check,pressure_tests=resolution,max_unit=mxunit,max_boundary=mxglob,untrimmed_base=sum(v['passed'] for v in untrim),
      untrimmed_reserve=sum(v['passes_extra_0p2'] for v in untrim),trim_reserve=sum(t['passes_extra_0p2'] for t in tr),
      vapor_share_range=[fun(t['V_fraction'] for t in tr) for fun in (min,max)],fixed_ratio_drift=max(abs(float(v['stock_drift_fixed_R3_kg_h'])) for v in f))
    dump('review7',s)
    mesh=read('grid7');g1=mesh['96'];g2=mesh['384']
    delta=lambda x:x['with_loss']['change_kW']-x['sealed']['change_kW']
    txt=[];add=txt.append
    add(f"""## v0.7 | Power discrepancy and make-up decision

**Keep the existing research basis.** The 82% isentropic assumption gives {loads[1]:.3f} MW electrical input at nominal conditions. The original 144 MW early design total exceeds this by {144-loads[1]:.3f} MW. Lower compressor efficiency can account for part of this difference. Inlet volume and polytropic head also differ from the published design references. No matched site observations uniquely identify the cause.

**Keep the unverified make-up valve closed in the sealed model.** A different-grade supply can preserve the charge only when the matter leaving has the same overall composition. A calculated example below shows how that condition could be met. Neither its loss locations nor its composition are confirmed. No new make-up valve or controlled removal has been added.

Use the study below together with the v0.6 design, optimization and control sections. Pressures are bar absolute. Operating composition defaults to mole fraction. Quantities marked wt% or w are explicitly mass-based. Model outputs inherit uncertain inputs.

## C7 and E | Three independent power comparisons

The early electrical design entries are 57, 32 and 55 MWe in ST02. Vendor data B07 list motor ratings of 65, 32 and 65 MWe and include polytropic heads and inlet volumes. Net shaft work excludes motor losses and includes a refrigerant turbine credit. These numbers serve different purposes. The table compares modelled electrical input before that credit.

|Compressor ηs|PR MWe|LR MWe|SR MWe|Total MWe|vs 144 MW|Net shaft MW|Status|
|---|---:|---:|---:|---:|---:|---:|---|""")
    for eta,load,status in zip(ef,loads,['J03 assumption, Partial','Retained, Unconfirmed','B19 assumption, Partial']):
        r=o[str(eta)+'_0.97']['best']['replay']
        add(f"|{100*eta:.0f}%|"+'|'.join(f'{k:.3f}' for k in r['motor_MW'])+f"|{load:.3f}|{100*(load/144-1):+.2f}%|{r['net_MW']:.3f}|{status}|")
    add(f"""
Jensen used an adiabatic compressor model with 75% efficiency. Brodal et al. used 85% isentropic efficiency in a different MFC configuration. Varying compressor efficiency alone keeps the inlet gas basis, end temperatures, conductances, expander efficiency and 97% drive assumption unchanged. Stage work is mass flow times isentropic specific enthalpy rise divided by ηs. Recompute the PR side mixing state from the new first-stage discharge before evaluating PR2.

**Reoptimization.** For each of 33 scenarios, evaluate the original controls and re-solve the fixed-area 11-variable problem. Use three initial guesses for each of six nominal scenarios and one for each of 27 additional scenarios. IPOPT via CasADi uses limited-memory Hessian approximation, tolerance 2×10⁻⁷, acceptable tolerance 10⁻⁶, maximum 120 iterations. Refine using SLSQP with direct properties, ftol 3×10⁻⁸, maximum 55 iterations. An unsuccessful IPOPT call can still be followed by SLSQP from the input guess. Check constraints, driver headroom, 384-interval profiles, original cooling schedule and TEOS-10 replay. Individual results, multipliers and rejected starts are retained in reopt7.json.

{int(s['initial_pass'])} of 33 passed both the original operating checks and the added water test. The eight exceptions were diagnosed in capacity7.csv. Four passed at the same rate with variable branch water flows at up to 10 K rise instead of the assumed 6 K C6 schedule. Three 9°C cases required a further 0.10 percentage point feed reduction against the already restricted summer rate. In the 75% efficiency high-flow case, the original operating inputs would draw {cap['Flow+@0.75_0.97'][0]['motor_MW'][1]:.3f} MWe on LR against 32 MWe. The 110%, 109% and 108% attempts had no accepted optimum. The tested 107% point passed with variable cooling flows and LR at its rating. No maximum is established. The alternative at 73.8% efficiency draws {cap['nominal@0.738_0.97'][0]['power_MWe']:.3f} MWe with revised cooling. It fails the original water schedule.

![Load and head comparisons](figures/load7.png)

**Equivalent path head.** The PR mixture receives a side stream between sections. SR is intercooled. For all five sections separately, integrate dh/d ln p = ZRT/(M ηp) by fourth-order Runge–Kutta. Solve for a constant incremental ηp reproducing the calculated outlet enthalpy at its pressure. Use Brent's method in [0.60, 1] with xtol 10⁻¹². Check stability at every final path node. Compare the integrated head against both ∫v dp and Δh − ∫T ds by separate Simpson quadratures, following TE21. Across 50 section cases the largest discrepancy is {pmax:.3e} kJ/kg. The 32, 64 and 128-step results are in head7.json. These effective efficiencies describe the simulations only.

|Train|Path head, kJ/kg|B07 head|First suction, m³/s|B07 inlet|Power at B07 head only, MWe|Power at B07 head and volume, MWe|
|---|---:|---:|---:|---:|---:|---:|""")
    for k,v in p.items():add(f"|{k}|"+'|'.join(f'{v[j]:.3f}' for j in ['sum_head_kJ_kg','reference_kJ_kg','V_actual_m3_s','V_design_m3_s','head_only_MWe','both_MWe'])+'|')
    add(f"""
The head sum follows a parcel traversing both sections. Electrical work always uses the separate section masses. The last columns are proportional diagnostics only. Multiply the model electrical demand by the ratio of B07 to calculated head, then also by the inlet-volume ratio, holding density, efficiency, section-head proportions and PR split fixed. The latter exercise exceeds PR and LR nameplates. Applying both design ratios at the simulated suction conditions is therefore inconsistent. This does not establish a fault in the plant or a new feasible operating point. The required missing records are synchronized gas analyses, section pressures, temperatures, side flow, speed, recycle status and electrical input.

## C11 and F | Can one make-up flow maintain a different grade?

**Question.** Suppose a conditioned 90 wt% ethane, 10 wt% propane stream enters the common PR header through FV-27 after PR cooling at 26 bara. Assume its post-valve temperature equals the cooler outlet before mixing. These two conditions and the route are hypotheses. The sole measured reference is returning PR before addition. The rate command is R3 times this reference. Existing circulation pressure controls remain separate.

For component mass fractions w, convert each charge to mole fractions as xᵢ = (wᵢ/Mᵢ) / Σ(wⱼ/Mⱼ). The 90 wt% supply is {100*ds_mu(t):.5f} mol% ethane. At steady state MU = V + L and MU wMU = V wV + L wL. Thus the required vapour share of the total withdrawal is f = (wMU − wL)/(wV − wL). A feasible withdrawal needs 0 ≤ f ≤ 1, enough of each phase and a real removal route. A homogeneous 65 wt% loss cannot match this supply. No positive rate fixes that mismatch.

**State at the make-up connection.** At nominal 26 bara and 12°C, both PR76 and GERG-2008 predict a vapour supply entering liquid PR. The mixed outlet is liquid at {ds['mixT']-C:.5f}°C in PR76. At supply temperatures of 9 and 10°C both predict two phases. At 9°C the molar vapour fractions are {ph['Sea-']['MU']['PR_indicator']:.4f} and {ph['Sea-']['MU']['GERG_beta']:.4f}, respectively. This affects meter selection and the assumed flow capacity. Use total mass flow in the calculation. No upstream supply pressure, valve coefficient or conditioned supply state is confirmed. See sourcephase7.csv.

**Independent phase check.** Use the upstream 26 bara PR state at −21°C for A and −53°C for B. Expand isenthalpically to each calculated low pressure at the guarded operating point with pressure trim. Each property package calculates its own upstream enthalpy. For the separate CoolProp GERG2008 backend, solve the outlet temperature by Brent iteration within ±4 K of the PR estimate, xtol 10⁻⁹ K. This avoids comparing absolute enthalpy references. Check the phase material balance and vapour fraction. The values below are calculated mass percentages. Required shares above 100% are infeasible.

|Level|EOS|Liquid C₂ wt%|Vapour C₂ wt%|Required vapour % of loss|
|---|---|---:|---:|---:|""")
    for k in 'AB':
        for suff,name in [('_PR','PR76'),('','GERG-2008')]:
            add('|'+k+'|'+name+'|'+'|'.join(f'{100*a[k][q+suff]:.4f}' for q in ['liquid','vapour','share'])+'|')
    add(f"""
At all ten examined points both equations reject a 90 wt% supply balanced only by A phases and allow it algebraically at B. For B, the PR76 flash has {100*t['grade_B']['beta_mass']:.3f}% vapour by mass in the process stream. The hypothetical loss would have to be {100*t['V_fraction']:.3f}% vapour by mass. This requires preferential removal. Using the PR76 nominal withdrawal split with GERG phase grades would give {pr['C2_drift_kg_h']:+.3f} kg/h ethane drift. These two models do not constitute independent plant measurements.

![Phase compatibility and pressure precision](figures/grade_and_trim.png)

**Coupled material and energy calculation.** Hypothesize losses immediately after BNG and BMR letdowns in proportion to their inlet rates, before the returning fluid absorbs exchanger duty. Withdraw equilibrium liquid and vapour at the same pressure and temperature. The remaining composition follows component subtraction. Reflash the depleted return, recompress it and mix it with the A return. Cool that new composition and mix with external supply by enthalpy. Set the composition after addition to the original PR charge. The only solution tested requires the passive phase split to equal the calculated value. This is an existence condition and gives the controller no authority to set that split.

Recompute the four PR conductance equations, PR section work and all five cooling services. Keep the original LR and SR states, specified process temperatures and conductances. The changed heat of the open boundary includes supply enthalpy and each outgoing loss enthalpy. Use SciPy's hybrid root solver, xtol 2×10⁻¹⁰ and at most 55 function evaluations. Require maximum scaled equation error below 10⁻⁶ and area errors below 10⁻⁷ MW/K. With pressure trim, add two equations fixing the limiting approach or dry margin at 2.20 K, subject to pressure ceilings. The plant baseline is still sealed.

For the 0.0001 kg/kg scenario the nominal PR meter reads {ds['pre']:.6f} kg/s and FV-27 supplies {ds['loss']:.7f} kg/s. The required withdrawal comprises {ds['loss']*t['V_fraction']:.7f} kg/s vapour and {ds['loss']*(1-t['V_fraction']):.7f} kg/s liquid. The assumed capacity is 0.15 kg/s. Predicted net shaft work differs by {t['change_kW']:+.3f} kW from the sealed case. The external streams carry energy and require conditioning. Any economic comparison would also need the cost of the external streams.

**Fixed-ratio test.** With losses proportional to PR, a fixed R3 is exact by construction if the grade condition also holds. With constant absolute loss at the nominal value, measured PR changes require R3 from {min(v['constant']['ratio'] for v in trim.values()):.8f} to {max(v['constant']['ratio'] for v in trim.values()):.8f}. A fixed 0.0001 ratio would then give up to {s['fixed_ratio_drift']:.3f} kg/h absolute stock drift evaluated at the balanced flows. This is a failed inventory constraint. A steady-state economic penalty cannot be assigned to an accumulating inventory. The actual sealed ratio is zero. No positive field setpoint can be recommended without the withdrawal path and assays.

**Pressure dependence.** At unchanged sealed-loop pressures, all ten trial cases cleared 2 K but {s['untrimmed_reserve']} achieved the 2.20 K reserve. Including pressure trim, {s['trim_reserve']} of 20 cases across the two loss laws met the reserve. They use the previously accepted feed rates, including the summer derate. Re-solve the four circulation equations after rounding both absolute pressure commands for the proportional-loss case. Recalculate the required passive split each time.

|Rounding assumption|Grid, bar|Pass 2 K|Pass 2.2 K|Lowest superheat, K|
|---|---:|---:|---:|---:|""")
    for k,b in resolution.items():
        mode,step=k.split('_')
        add(f"|{'Nearest' if mode=='nearest' else 'Next lower'}|{step}|{b['base']}/10|{b['extra']}/10|{b['min_sh']:.4f}|")
    add(f"""
The nearest 0.01 bar grid produced a negative branch superheat in one trial. Reject that point. Downward rounding passed these particular tests. No installed pressure resolution, actuator behaviour or transient robustness is established. The model therefore supports temperature feedback and monitoring. It cannot justify implementing the printed pressures directly.

In a separate nominal check, re-solve both sealed and open A/B models with 96, 192 and 384 intervals on unchanged hardware. The absolute B pressure for the open model shifts by {g2['with_loss']['grade_B']['p']-g1['with_loss']['grade_B']['p']:+.7f} bar from 96 to 384 intervals, larger than the open versus sealed difference of {g1['with_loss']['grade_B']['p']-g1['sealed']['grade_B']['p']:+.7f} bar on the original grid. The corresponding open-minus-sealed shaft changes are {delta(g1):.4f} and {delta(g2):.4f} kW. Absolute pressure digits are sensitive to discretization even where the difference in shaft power is stable.

## D | Independent first and second law checks

For the 20 conditional trimmed cases, the 700 unit rows and 20 external rows in trim7_balances.csv include every make-up and withdrawal term. Worst unit residuals are {mxunit[0]:.3e} kg/s, {max(mxunit[1:5]):.3e} mol/s per component and {mxunit[5]:.3e} MW. Worst boundary residuals are {mxglob[0]:.3e} kg/s, {max(mxglob[1:5]):.3e} mol/s and {mxglob[5]:.3e} MW. These results include the external scrub proxy for consistency with the existing ledger.

For the entropy check, instead cut the process around the external scrub. The two gas inputs are NG.in and NG.scrub and the two outputs are NG.A and NG.S. Include the open R3 terms where applicable. Pair each cooler with its own water stream, add the mixing of the five returns and take the seawater inlet temperature in K as T₀. With all external heat now accounted for by streams, D = T₀ Σ(Sout − Sin). Independently check Wnet = Δ(H − T₀S)process + Δ(H − T₀S)water + ΣD. Species flow is conserved, so species reference offsets cancel. Ignore kinetic and potential energy and motor losses. This balance does not include the exergy cost of preparing external make-up or operating the scrub.

|Nominal sealed case, 2.20 K reserve|MW|
|---|---:|
|Net shaft input|{es['net_MW']:.6f}|
|Process flow exergy gain|{es['process_exergy_gain_MW']:.6f}|
|Mixed water exergy gain|{es['seawater_exergy_gain_MW']:.6f}|
|Exergy destroyed|{es['destroyed_MW']:.6f}|

Of {len(ext)} state checks and {sum(len(v['unit_destruction_MW']) for v in ext):,} individual entries, none had destruction below the −10⁻⁶ MW numerical rejection threshold. Maximum absolute exergy balance error is {s['max_exergy_error_MW']:.3e} MW. The nominal largest contributions are the subcooler ({des['HX S']:.3f} MW) and PR seawater cooler ({des['C6 PR.H']:.3f} MW). This checks consistency. Accurate entropy and compressor performance still need independent validation. See second7.csv and second7_units.csv.

**Evidence still needed.** Obtain train-specific inlet states, speed and power, PR make-up and withdrawal assays, actual control authority and pressure resolution, installed cooler limits and operating records. Full dynamic proof and individual independent reoptimisation for every grouped assumption remain open. The earlier model and retained design studies follow.
""")
    f=ROOT/'MODEL.md';orig=f.read_text(encoding='utf8')
    head=orig.split('<!-- operating3 -->')[0].strip().replace('MFC-25 v0.6','MFC-25 v0.7')
    tail='## v0.6 | What the control tests establish'+orig.split('## v0.6 | What the control tests establish',1)[1]
    tail=re.sub(r'assumptions.csv contains \d+ Confirmed, \d+ Partial, \d+ Unconfirmed and \d+ FITTED',f"assumptions.csv contains {counts['Confirmed']} Confirmed, {counts['Partial']} Partial, {counts['Unconfirmed']} Unconfirmed and {counts['FITTED']} FITTED",tail)
    f.write_text(head+'\n\n<!-- operating3 -->\n\n'+'\n'.join(txt)+'\n\n'+tail,encoding='utf8')
    print('Review7',s)
def ds_mu(t):return t['stage_replacements']['MU']['x'][1]
if __name__=='__main__':main()
