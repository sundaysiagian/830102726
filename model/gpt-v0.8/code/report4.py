"""Read-only diagnostics are kept separate from the fixed energy and phase model."""
from basis import *
from final3 import read,seq
import csv,collections,re
def main():
    d=read('density_review');v=read('volume_comparison');l=read('line_losses');s=read('pressure_split')
    ki=read('propane_stress');b=read('branch_holds');g=read('propane_comparison')
    reg=ROOT/'assumptions.csv'
    with reg.open(encoding='utf8') as f:
        rr=csv.reader(f);head=next(rr);a={q[0]:q for q in rr}
    def new(k,v,unit,basis,impact):
        a[k]=[k,v,unit,'Unconfirmed',basis,impact]
    a['pressure_loss'][-1]='Zero has no relative perturbation. Absolute fractional loss screens in line_losses.json.'
    a['kij_propane_pairs'][-1]='Zero has no relative perturbation. Independent absolute perturbations in propane_stress.json.'
    new('line_fraction','0 0.005 0.01 0.02','fraction per line','Diagnostic inlet and discharge throttles at each section','Fixed operating point effects in line_losses.json. No site pressure data.')
    new('propane_k_trials','-0.05 0.05 and -0.01 0.01 for ethane','dimensionless','Symmetric absolute probes on the three propane pairs','Each affects one pair. See propane_stress.json for optimum and rejections.')
    new('flow_sensor_probes','-0.005 -0.001 0.001 0.005','relative','Selected flow reading divided by true flow minus one','Simulation only. Conditional losses in branch_holds.json.')
    new('phase_test_grid','20 trials per pair','states','Temperature and composition grid in compare4.py','Model comparison only. No parameter tuning.')
    new('diagnostic_volume','weighted residual at max(P,Psat)','method','Apply only if all present species are subcritical and saturation calls succeed','No change to balance model. See volume_comparison.json.')
    with reg.open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f);w.writerow(head);w.writerows(a.values())
    counts=dict(collections.Counter(q[3] for q in a.values()))
    rev=read('review_audit');rev['counts']=counts
    dump('review_audit',rev)
    # Dimensional check only. No archived value is changed or treated as a molar density.
    units={}
    for label in ['V07-3','V07-7','T18-1']:
        subset=[q for q in d['rows'] if q['group']==label]
        masses=np.array([np.array(q['x'])@M*q['rho']/q['estimates']['HEOS'] for q in subset])
        units[label]=dict(n=len(masses),implied_g_mol=masses*1000,mean_g_mol=masses.mean()*1000,
            std_g_mol=masses.std()*1000,alternative_N2_mass_error_pct=100*np.mean(abs(M[3]/masses-1)))
    nf=sum(q['fixed']['count'] for q in b['summary'].values());nh=sum(q['Hy']['count'] for q in b['summary'].values())
    ua=sum(int(q.get('agrees_dense_root',False)) for r in v.values() for q in r.values())
    assert len(d['rows'])==436 and len(b['cases'])==10 and len(b['sensor'])==8
    assert len(v)==10 and ua==80 and max(abs(np.array(b['HF'])).ravel())<1e-8
    alltests=[q for vv in l.values() for q in vv]
    assert len(alltests)==16 and max(abs(q['energy_MW']) for q in alltests)<1.e-5
    assert len(ki)==8 and all(len(q['rows'])==20 for q in g.values())
    tested=sum(q['success'] for q in ki.values())
    dump('review4',dict(density_points=len(d['rows']),new_density_points=len(d['rows'])-18,consistent_liquid_branches=ua,
        price_independent_line_cases=len(alltests),water_pass=sum(bool(q['accepted_variable_water']) for q in alltests),
        line_energy_change_residual_MW=max(abs(q['energy_MW']) for q in alltests),
        binary_perturbations_accepted=tested,fixed_rates_pass=nf,local_combinations_pass=nh,unit_diagnostic=units,
        sensor_accepted=sum(int(q['ok']) for q in b['sensor'].values())))
    msg=[]
    def p(st):msg.append(st.strip())
    def table(names,rs):
        lines=['|'+names+'|','|'+'---|'*(1+names.count('|'))]
        for z in rs:
            assert names.count('|')+1==len(z)
            lines.append('|'+'|'.join(str(c) for c in z)+'|')
        p('\n'.join(lines))
    def f(x,n=3):return '—' if x is None else format(x,'.'+str(n)+'f')
    def ok(x):return 'yes' if x else 'no'
    a=d['summary']['T18-1'];nm=l['nominal'][2]
    p(f"""## v0.4 | Results that change the engineering assessment

The frozen six-conductance problem still gives {read('reviewed')['nominal']['opt']['replay']['net_MW']:.6f} MW at the high-pressure outlet. A sensitivity with 1% pressure losses in each inlet and discharge line adds {nm['change_MW']:.4f} MW at unchanged flows. This exceeds the saving obtained by optimising the evaporation pressures. Treat the resulting work as conditional until section pressures are known.

The density check identifies two distinct limitations. The cubic predicts excessive cryogenic methane density even in the pure fluid. A pure-fluid volume correction reduces the mean absolute error of the 18 T18 ternary observations from {f(a['PR']['AARD_pct'])}% to {f(a['shifted']['AARD_pct'])}%. The second reference model also differs materially from these observations. Retain the original power model and keep the correction separate for research. The unmodified stream CSV remains traceable to its original flash.

The six individual branch studies returned {nh} accepted outcomes in 60 local measurement-combination tests and {nf} in 60 fixed-rate tests. Neither policy can be applied unconditionally. The joint controller still needs constraint overrides. All tests, including rejections, are reported below.

### B | Independent property checks

Read data/densities.csv with sources.md. There are 436 rows including the original 18 T18 ternary rows. The other 418 are additional density observations, including repeated experiments. Count them separately from the binary pressure comparisons. Only the reported phase and its composition are tested. Pressure comes from the matching source row. Convert kPa to bar absolute by dividing by 100. Compute M = ΣxᵢMᵢ. For amount density use ρ = Mρₙ. Multiply the reported uncertainty by M on that basis.

The original PR76 calculation uses the dense root for the reported liquid and the upper root for the reported gas. k0 sets every interaction to zero for comparison. HEOS is the CoolProp multi-fluid reference calculation with the stated phase imposed. Accept only roots that reproduce pressure within max(0.1 Pa, 10⁻⁷ times pressure) and have positive isothermal pressure slope. The two T18-2 reference states failed this check. A selected root alone does not establish global phase stability.

The liquid correction is a test based on molar volume. At T and P choose pᵢ = max(P, pᵢ,sat(T)). For every component with positive mole fraction calculate the pure liquid residual vᵢ,HEOS(T,pᵢ) − vᵢ,PR(T,pᵢ). Add the mole-fraction-weighted sum to the mixture PR molar volume and obtain ρ = M/v. Use the test only when every component admits a subcritical anchor. No mixture data were fitted. Pure D16 results inherit the HEOS reference, which means that agreement of the two methods there is expected. This is an external volume estimate. A full change of thermodynamic potential would require consistent departure and phase equations.

Each entry gives mean absolute relative density error in percent, followed by the number evaluated. The last column gives the number of unmodified PR predictions inside the reported density uncertainty. These counts exclude input uncertainty. A dash means unavailable. Compare methods over the same rows using the common-subset record in density_review.json.""")
    def stat(q):return f"{q['AARD_pct']:.3f}% ({q['n']})" if q['n'] else '—'
    table('Source set|Rows|PR76|k0|HEOS|Volume test|PR inside U95',[[key,val['PR']['total'],*[stat(val[z]) for z in ['PR','k0','HEOS','shifted']],val['PR']['within_U95']] for key,val in d['summary'].items()])
    p(f"""![Density verification](figures/density_review.png)

Only {a['shifted']['within_U95']} of the 18 corrected T18 ternary predictions fall within the compiler's reported density uncertainties. The largest corrected absolute discrepancy is {a['shifted']['worst_pct']:.2f}%. Keep this error visible. T18 temperatures are colder than the nominal LNG and SR streams.

V07 sets 3 and 7 warrant a check of the original units. Divide each reported mass density by the HEOS molar density at the associated state. The resulting apparent molar masses average {units['V07-3']['mean_g_mol']:.3f} and {units['V07-7']['mean_g_mol']:.3f} g/mol. Nitrogen is {M[3]*1000:.5f} g/mol. This pattern motivates inspecting the original conversion. It does not demonstrate a source error. The HEOS phase calculation itself can be inaccurate. The sensitivity in review4.json is a dimensional diagnostic only. No source value has been replaced.

### B | Propane interactions

Compare zero-interaction PR bubble pressure against HEOS at 20 selected liquid compositions and temperatures per pair. Ethane fractions use 0.1, 0.3, 0.5, the plant scenario PR ethane fraction and 0.9 at 220, 240, 260 and 285.15 K. Nitrogen uses 0.005, 0.01, 0.025, 0.05 and 0.10 at 180, 200, 220 and 250 K. Propane supplies the balance. Use equality of component fugacities and reject trivial roots. This compares models only.""")
    table('Pair|Solved|Mean absolute pressure error %|Maximum %|Mean absolute vapour mole-fraction difference',[[k,z['success'],f(z['AARD_pct']),f(z['max_pct']),f(z['mean_abs_y'],6)] for k,z in g.items()])
    p("""### D | Consequence for nominal liquid volume

Hold composition, pressure, temperature and mass flow fixed. Each method gives V̇ = ṁ/ρ. Check the imposed liquid density against a separate unforced PT calculation. These agree within 10⁻⁵ relative at 80 out of 80 selected states across the ten operating cases. Agreement between two calls to one property package is a consistency check. No plant flow measurement was supplied.""")
    table('Stream|PR m³/s|HEOS m³/s|Volume test m³/s|PR vs HEOS %|Volume test vs HEOS %',[[k,*[f(t.get(i),6) for i in ['PR','HEOS','shifted']],f(100*(t['PR']/t['HEOS']-1)),f(100*(t['shifted']/t['HEOS']-1)) if 'shifted' in t else '—'] for k,h in v['nominal'].items() for t in [h['volume_m3_s']]])
    p("""![Volume comparison](figures/volumes.png)

The volume test improves the LNG and SR cold-end estimates relative to HEOS but worsens PR.0. No correction is used for LR.B or L.HP because a present species is supercritical at the requested temperature. Hydraulic and inventory calculations would require additional independent validation.

### E | Absolute interaction sensitivities

A percentage of zero gives no perturbation. Apply an absolute variation to one symmetric propane pair at a time. Rebuild property maps and dew-point caches. Start IPOPT and SLSQP at nominal, correct the best converged trial on the direct equations and check the complete stream ledger and refined thermal constraints. The original matrix and nominal calculation are checked again after the trials. A failed trial establishes no shift in the optimum. These are stress tests of assumed parameters.""")
    def reason(q):return q.get('status') or ', '.join(c['msg'] for c in q.get('starts',[]))
    table('Pair and k change|Accepted|ΔMW|R1|R2|Rejection',[[k,ok(q['success']),f(q.get('change_MW'),6),*[f(r,6) for r in q.get('ratios',[None,None])],'' if q['success'] else reason(q)] for k,q in ki.items()])
    p("""The nitrogen–propane binary discrepancy was large, but the selected small propane and nitrogen fractions coexist only in the gas circuit in this design. Perturbing that pair had little effect on calculated power. Ethane–propane affects the main PR circuit directly. Both ±0.05 searches failed. The narrower ±0.01 trials quantify the local sensitivity without justifying a new fit.

### E | Compressor line-loss sensitivity

At each of five compressor sections an isenthalpic suction line delivers (1−f) times the upstream absolute pressure. To leave the downstream header unchanged the compressor discharges at header pressure divided by (1−f). The discharge line returns to header pressure at constant enthalpy. Recalculate all section inlet states, the PR side-stream enthalpy mix, compressor work, temperatures, motor margins and four 96-interval cooling services. The heat increase must equal the increase in shaft work. This represents piping pressure loss at a fixed thermal operating point. It omits gas-path and distributed exchanger pressure losses.

The first water policy preserves the 6 K water rise. The second holds process outlet temperatures but chooses the lowest water flow that meets the 10 K individual rise criterion, available UA, water rate and 2 K gap. The last columns describe a separate bounded optimisation of SR interstage pressure alone, from 12 to 26 bar absolute, including both endpoints and the original pressure. The scalar tolerance is 10⁻⁷ bar. Each selected pressure is replayed with the direct compressor and water equations. The power saving is relative to the original interstage pressure at the same loss. A rejected reference case cannot be interpreted as an achievable saving.""")
    rows=[]
    for key,pts in l.items():
        for q,z in zip(pts,s[key],strict=True):
            rows.append([key,f(q['loss_fraction']*100,1),f(q['net_MW'],4),f(q['change_MW'],4),ok(q['accepted']),ok(q['accepted_variable_water']),f(z['minimum_pressure'],4),f(z['saved_kW'],3),ok(z['trial']['accepted']),ok(z['trial']['accepted_variable_water'])])
    table('Case|f %|MW|ΔMW|6 K|Variable water|Best split bar(a)|ΔkW saved|Split 6 K|Split variable water',rows)
    h=l['Flow+'][2];q=h['alternate']['SR.H']
    p(f"""At 110% feed and 1% line loss, the fixed-rise SR high-stage cooler exceeds its assumed water capacity by {-h['C6']['SR.H']['water_margin']:.3f} kg/s. With adjustable area, this service needs {q['water_kg_s']:.3f} kg/s at {q['out_C']:.2f}°C outlet and {100*q['online']:.3f}% of the available conductance. At 2% loss, optimising split pressure alone still leaves a fixed-rise violation. The variable water policy passes the assumed individual limits. External water demand at the common header can change that conclusion.

### F | One branch at a time

Test the six mass rates independently as candidate measurements. This exercise adds no ratio-control locations. For a fixed-rate test, hold one measured branch at its absolute nominal kg/s. For the second test, use the same four dimensionless disturbances d as the plantwide study. From eight symmetric optimisation probes obtain the six rows of D = ∂m*/∂d in kg/s per unit disturbance. For deviations y = [Δm, d] the measurement combination H = [I₆, −D] cancels F = [D above I₄]. Apply **one row at a time** and allow the other controls to reoptimise. These are best-case conditional losses with accurate measurements. The six rows cannot all be fixed independently at once.

For each held mass, solve the original bounded equations using SLSQP, try IPOPT if necessary and correct and replay the candidate. The 384-interval check and water and motor limits still apply. Exact matches to an accepted operating case reuse its ledger. A failed search does not assign a cost or prove physical infeasibility. The thermal cases and local disturbance scales are defined in the operating study below.""")
    table('Branch|D feed|D feed T|D seawater|D ethane|Fixed passed / 10|Fixed worst kW|Hy passed / 10|Hy worst kW',[[k,*[f(t,6) for t in b['D'][j]],q['fixed']['count'],f(q['fixed']['worst_kW']),q['Hy']['count'],f(q['Hy']['worst_kW'])] for j,(k,q) in enumerate(b['summary'].items())])
    p("""![Conditional hold tests](figures/branch_holds.png)

Compare maxima only over accepted cases and inspect the per-case chart before comparing different accepted subsets. The linear law increases coverage, but a single BMR law covering every test still incurs substantial loss. Keep the active dry-return controls and thermal overrides. A fixed absolute flow is distinct from a fixed ratio under a feed disturbance.

### F | Flow measurement bias

Assume the reference meter is exact and only one refrigerant flow reading has a fractional bias e. The measured rate equals (1+e) times the actual flow. With its nominal setpoint held, the true rate is m₀/(1+e). Optimise all remaining variables at nominal conditions. These are engineering probes. They do not imply that any installed meter has the stated error.""")
    table('Meter|Bias %|Actual kg/s|Accepted|Loss kW',[[q['branch'],f(100*q['relative_bias'],1),f(q['setpoint'],5),ok(q['ok']),f(q.get('loss_kW'),4)] for q in b['sensor'].values()])
    p("""The positive and negative biases have different consequences at an active approach. Retain the limiting temperature measurement as an independent override. The next verification needs simultaneous meter errors, realistic noise, valve authority and dynamic limit tests. The complete held-flow results are in results/branch_holds.json and the paired trial export is results/branch_holds.csv.

## Operating study and original design basis

The following study retains the reference zero-loss solution. The additional diagnostics above supersede earlier statements that the propane pairs, branch holds and nonzero line losses were completely untested. Absolute effects outside the stated trials and the physical plant limits remain open.""")
    fpath=ROOT/'MODEL.md';s0=fpath.read_text(encoding='utf8')
    before=s0.split('<!-- operating3 -->')[0].strip()
    after=s0.split('## Operating decision',1)[1]
    after=re.sub(r'assumptions.csv contains \d+ Confirmed, \d+ Partial, \d+ Unconfirmed and \d+ FITTED',f"assumptions.csv contains {counts['Confirmed']} Confirmed, {counts['Partial']} Partial, {counts['Unconfirmed']} Unconfirmed and {counts['FITTED']} FITTED",after)
    after=after.replace('No separate per-bundle Hy proof','Joint hold trials above retain shared constraints').replace('untested interaction pairs','independent measurements for the remaining propane pairs')
    fpath.write_text(before+'\n\n<!-- operating3 -->\n\n'+'\n\n'.join(msg)+'\n\n## Operating decision'+after,encoding='utf8')
    print('Report 4',nf,nh,counts)
if __name__=='__main__':main()
