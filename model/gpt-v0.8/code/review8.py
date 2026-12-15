"""Traceable report and grouped assumption sensitivities for the new integrated dynamics."""
from review7 import ROOT,np,read,csv,collections,dump,re
from basis import feed,coldfeed
import pictures8
def register(b,d):
    f=ROOT/'assumptions.csv'
    with f.open(encoding='utf8') as fp:
        reader=csv.reader(fp);header=next(reader);reg={r[0]:r for r in reader if r and not r[0].startswith('V8_')}
    def add(k,v,u,proof,effect,status='Unconfirmed'):
        k='V8_'+k
        reg[k]=[k,v,u,status,proof,effect]
    def sensitivity(key):
        q=[r for r in d['robust'] if r['name']=='joint+' and r['change']==key]
        assert [i['factor'] for i in q]==[.9,1.1]
        return 'No change in steady optimum. Joint positive step minimum K at −10% / +10% = '+' / '.join(f"{r['minimum_K']:.6f}" for r in q)
    for k,m in [('A',90000),('B',70000)]:
        add('stage_'+k,m,'kg','J03 Table E.4. Design mass used once as effective storage, split by branch UA.',sensitivity(k),'Partial')
    add('cp_fit','46.6467 -314.292 866.662 -1298.3 1162.27 -637.795 210.351 -38.3094 2.96344','log10 polynomial','NIST Al 3003F a through i. See sources.md. Valid over 4–300 K.',sensitivity('Al')+' Scale evaluated heat capacity as one physical property.','Confirmed')
    add('metal_proxy','Al 3003F at 268.65 / 236.15','K','Unverified alloy. Mean stage endpoints, lumped capacity follows outlet.',sensitivity('Al'))
    add('LS_time',120,'s','Effective storage from diagonal derivative. Unmeasured.',sensitivity('LS'))
    add('cooler_time',40,'s','C1 and C6 diagonal derivative. Unmeasured.',sensitivity('water'))
    add('actuator_lag','5 flow / 10 pressure','s','Unit-gain, first order, all loops. Pressure authority assumed.',sensitivity('lag'))
    add('actuator_delay','1 flow / 2 pressure','s','Transport delay on commands. Unmeasured.',sensitivity('delay'))
    add('sensor','15 cryogenic / 5 cooler','s','First order temperature signals. Other measurements ideal.',sensitivity('sensor'))
    add('outer_trim',.1,'K/K','Static setpoint correction on filtered temperature deviation.',sensitivity('trim'))
    add('SIMC_ratio','1 and 3','closed loop time / delay','SIMC formula S03. Comparison choice. Normalized PI values in tuning8.csv.','No change to optimum. Two discrete tunings tested, no isolated ±10% retuning.')
    add('trial_set','±0.5% / ±1% feed, ±0.25 K feed T, ±0.1 K sea, ±0.0001 ethane','prescribed deviations','Local test inputs, individual and combined at the 0.5% rate change.','No effect on nominal optimum. Step, ramp and sign tests in trials8.csv. No claim of a measured disturbance distribution.')
    add('ramp',180,'s','Test waveform. Only feed is potentially schedulable.','No change in endpoint. Duration sweep in ramp8.csv includes instantaneous changes.')
    w=read('water8')
    for name,base in [('C1',8),('C6',6)]:
        add('water_'+name,base,'K','Nominal water rise for dynamic dispatch. Keep process targets. Recompute UA, then hold it for a transient.',
            'Steady net shaft unchanged. Nominal header flow in m³/h at −10% / +10% = '+' / '.join(f"{w[name+str(a)]['summary']['water_m3h']:.3f}" for a in [.9,1.1]))
    add('UA_water',' / '.join(str(q) for q in b['linear']['U'][6:]),'MW/K','Calculated C1, PR, LR, SR inter and after conductance at selected service rates. No installed values verified.',
        'No isolated UA reoptimization here. Alternate sizing and flow fractions in water8.csv. Existing availability studies retained.')
    with f.open('w',encoding='utf8',newline='') as fp:
        a=csv.writer(fp);a.writerow(header);a.writerows(reg.values())
    return dict(collections.Counter(v[3] for v in reg.values()))
def main():
    b=read('kernel8');d=read('dynamic8');r=read('robust8');e=read('endpoint8')
    t=d['tests'];a=b['linear'];m=d['model'];x=m['x'];y=m['y'];p=read('replay8');v=p['summary']
    ma=read('march8');fine=read('refine8');s=ma['feed1+']['nonlinear'];z=ma['feed-']['nonlinear'];f=fine['nonlinear']
    assert len(t)==96 and len(d['robust'])==38 and len(e)==12
    assert all(q['summary']['hybr_success'] and q['summary']['max_relative_UA']<1e-8 for q in e.values())
    assert len(r['poles'])==432 and max(q['rho'] for q in r['poles'])<1
    assert max(abs(y[25]-b['ref']['prior']),v['energy_error_MW'])<1e-6
    counts=register(b,d)
    audit=read('review_audit');audit['counts']=counts;dump('review_audit',audit)
    pictures8.main()
    methods={'fixed':'Ratios alone','SIMC':'SIMC','slow':'Slower SIMC','ZN':'Ziegler–Nichols'}
    lines=[];stats={}
    for ramp in [0,180]:
        for method,label in methods.items():
            subset=[q for q in t.values() if q['method']==method and q['ramp_s']==ramp]
            assert len(subset)==12
            passed=sum(q['screen'] for q in subset);floor=min(q['minimum_K'] for q in subset)
            iae=np.median([q['product_IAE_Ks'] for q in subset]);tv=np.median([q['command_TV_span'] for q in subset])
            stats[str(ramp)+'_'+method]=dict(passed=passed,floor_K=floor,median_IAE_Ks=iae,median_TV=tv)
            lines.append(f"|{label}|{ramp or 'Step'}|{passed}/12|{floor:.3f}|{iae:.4f}|{tv:.3f}|")
    def worst(key):return max(q[key] for q in t.values())
    low=min(q['summary']['minimum_K'] for q in e.values())
    end=max(q['summary']['max_target_error_K'] for q in e.values())
    rp=t['feed1+_180_SIMC'];rn=t['feed1-_180_SIMC']
    replays=[q['summary']['replayed_min_K'] for q in p['items'] if '_180_SIMC' in q['summary']['label']]
    summary=dict(counts=counts,stats=stats,minimum_endpoint_K=low,peak_target_error_K=end,
        worst_radius=max(q['rho'] for q in r['poles']),max_energy_error_MJ=worst('energy_error_MJ'),
        max_mass_error_kg=worst('mass_error_kg'),step_K=s['min_K'],ramp_K=rp['minimum_K'],replayed_ramp_min_K=min(replays),
        borderline_K=[z['min_K'],f['min_K']],reports=len(t))
    dump('review8',summary)
    h=ROOT/'MODEL.md';orig=h.read_text(encoding='utf8')
    head=orig.split('<!-- operating3 -->')[0].strip().replace('MFC-25 v0.7','MFC-25 v0.8')
    tail='## v0.7 | Power discrepancy and make-up decision'+orig.split('## v0.7 | Power discrepancy and make-up decision',1)[1]
    section=f"""## v0.8 | Can the controls hold the reserve during a feed change?

**Finding.** At a sudden 1% feed increase, the simulated B-stage MR return superheat falls to **{s['min_K']:.3f} K** at {s['t_min_s']:.2f} s. Our design screen requires 2 K. With the same throughput change spread over 180 seconds, the local model gives **{rp['minimum_K']:.3f} K**, limited by the liquefaction approach. The final nonlinear balance alone gives {e['feed1+']['summary']['minimum_K']:.3f} K. An acceptable endpoint can hide a transient failure.

**Engineering judgement.** Keep ordinary SIMC with planned throughput ramps as a candidate for further identification. It requires less actuator movement than Ziegler–Nichols for the median step and has a smaller median product error than the slower SIMC choice. Slower SIMC gives the highest worst step minimum here. All three coordinated choices fail some steps. Treat the ramp length as a test case. A measured actuator model and real disturbance histories are required to choose a rate limit. Seawater and composition changes remain external disturbances.

![Nonlinear returns and feed ramp tests](figures/transient8.png)

**Why the 2 K boundary is inconclusive.** For a sudden 0.5% reduction the local model gives {ma['feed-']['local']['min_K']:.6f} K. Solving all exchanger transfers at that model's limiting instant gives {next(q['summary']['replayed_min_K'] for q in p['items'] if q['summary']['label']=='feed-_0_SIMC' and q['summary']['event']=='limiting'):.6f} K. Integrating the nonlinear balances at each 0.05 s step gives {z['min_K']:.6f} K and repeating at 0.025 s gives {f['min_K']:.6f} K. Neither numerical resolution nor the assumed dynamics justify declaring this case reliable. The raw counts below use the local screen and keep the borderline case visible.

### Test matrix

Twelve signed disturbances cover throughput ±0.5% and ±1%, feed temperature ±0.25 K, seawater ±0.10 K, ethane mole fraction ±0.0001 offset by methane, and all four variables together at ±0.5% throughput. Each starts at the same nominal point. The perturbations in each combined test have the same sign. These are assumed small-signal inputs. For the earlier ±10% steady throughput and wider thermal tests, see the dispatch results below. The first twelve seconds of two steps have independent nonlinear histories. The full 1,200 s comparisons use a local plant model with switching minima, clipping and delayed PI controllers.

|Control|Ramp time (s)|Passed|Lowest value (K)|Median product IAE (K s)|Median command movement (spans)|
|---|---:|---:|---:|---:|---:|
{chr(10).join(lines)}

The raw screen requires all six return superheats and eleven minimum approaches ≥2 K, nonnegative PR liquid margin and motor headroom, water ≤51,000 m³/h and header rise ≤10 K. Applied actuator outputs are bounded. This screen omits surge maps, other facility water users, instrument errors and permissible transient product deviation. The assumed 0.2 K extra reserve is the initial condition. It is consumed even in many passing cases. The four negative local minima in the fixed comparison indicate an invalid dry-return approximation. Disregard the quantitative continuation of these four histories, including the affected aggregate performance metrics.

Integrated absolute error (IAE) is the time integral of the absolute difference from −155°C. Total command movement is the sum of absolute successive changes divided by each actuator span, summed over loops. The ratios-alone comparison holds the other 14 commands unchanged. Differences from this baseline include the contribution of coordinated pressure and water control. The economic value of each ratio is assessed separately below.

![Actuator usage and tracking of the two active ratios](figures/tracking8.png)

## F | Control implementation and physical basis

**Boundary and utility choice.** The guarded operating point from envelope.json is retained. Its net shaft demand is {y[25]:.6f} MW, distinct from the unguarded economic result. The feed and refrigerant cooler water rises are initially set to 8 and 6 K to allow valve travel in both directions. The previous minimum-water dispatch is still available. At the same process targets the resulting header requires {y[27]:,.1f} m³/h with a mixed rise of {y[28]:.4f} K. The five active cooler UA values are {', '.join(f'{u:.6f}' for u in a['U'][6:])} MW/K in C1, PR, LR, SR interstage and SR final order. They remain constant within each transient. Varying either initial rise by ±10% and recalculating UA keeps nominal gas-side shaft power unchanged. See water8.csv for the resulting capacity usage. All seawater properties use the earlier TEOS-10 basis.

**Thermal equations.** Eleven effective outlet temperatures represent ANG, AMR, BNG, BMR, L, S and the five services above. For each state C dT/dt = Qhot − Q, with C in MJ/K, heat rates in MW and time in seconds. Qhot follows the full hot-stream enthalpy differences. At an internal section the cold side has received Q multiplied by the cumulative fraction of hot release measured from the cold end. Each Q satisfies UA = Σ ΔQ / LMTD at fixed conductance. Hot streams in each branch share one outlet, with their own inlet states. Use 96 intervals and 384 in C1. PR76 properties on the hot paths and the inherited equilibrium lookup tables on the cold returns are common to both calculations. The compressor model and expander energy credit are algebraic. No transient residence time is assigned to the external scrub or to gas flowing between branches.

J03 Table E.4 supplies the stage mass proxies of 90,000 and 70,000 kg once for each stage. Allocate each mass in proportion to branch UA using Cᵢ = M cp UAᵢ / ΣUA. The NIST 3003F correlation gives {m['cp'][0]:.4f} and {m['cp'][1]:.4f} J/(kg K) at {m['meanK'][0]} and {m['meanK'][1]} K. The polynomial is log10(cp) = Σ aᵢ [log10(T)]ⁱ. The grade, effective mass assignment and one-to-one outlet response to metal temperature are assumptions. The remaining capacities equal minus the diagonal storage derivative times an assumed 120 s for L and S or 40 s for water services. The eleven capacities in order are {', '.join(f'{u:.4f}' for u in m['C'])} MJ/K. No plant time constant was fitted.

**Local reduction.** If U denotes required conductance and Q the transfer vector, δQ = −(∂U/∂Q)⁻¹(∂U/∂z) δz. The vector z contains eleven temperatures, sixteen actuator outputs and four disturbances. Three additional local inputs handle tied warm ends. For ANG, AMR and L use the minimum of the respective hot inlet changes less their stream-count mean. The nonlinear replay takes the direct minimum. No zero-driving-force evaluation is used in this study. The model refuses a nonlinear replay below a 0.16 K sampled gap. See kernel8.json for dimensions, variable names, perturbations and nominal node indices. jacobian8.csv contains derivatives of transfer, storage and measurements.

**Control law.** The sixteen equations are eleven zero storage rates at the target temperatures, superheat on ANG and BMR and approach on L at 2.2 K, plus the R2 and SR intermediate pressure schedules from soc_operating.json. The first seven temperature targets are fixed and the four refrigerant coolers follow the seawater inlet plus 6 K. A first-order measurement filter uses 15 s for cryogenic temperatures and 5 s for water-cooled outlet temperatures. The virtual target is the specified temperature plus 0.1 times its error relative to the filtered value. Other measured disturbances are ideal and simultaneous. With B the actuator derivative of the sixteen equations, solve B δu = −D δz_external for the virtual target, disturbances and tie changes. Scaling columns by travel and rows by their norm gives condition number {m['cond']:.2f}. gain8.csv provides every coefficient. These pressures are assumed independently achievable through subordinate loops. This is a proposed local controller without discrete pressure resolution, switching to a new active set or a separate dynamic selector. The earlier steady override study remains separate.

|Station|Measured reference|One flow valve|Guarded ratio kg/kg|Starting controlled kg/s|Assumed range kg/s|
|---|---|---|---:|---:|---:|
|R1|NG.B before L|FV-L on LR.B|{x[15]/coldfeed:.9f}|{x[15]:.6f}|100–200|
|R2|NG.L before S|FV-S on total SR.L|{x[16]/coldfeed:.9f}|{x[16]:.6f}|85–175|
|R3|PR.0 before addition|FV-27 on assumed make-up|0|0|Closed in sealed case|

Both NG references equal the throughput after the external cut. For either active valve, Rsp = R₀ + (δu − R₀ δFref) / Fref, limited by the admissible flow divided by Fref. Its mass flow target is Rsp Fref. This is implemented as the bounded total requested flow divided by measured reference and multiplied at the station. The scheduled δu already includes feedforward. A second multiplication by the relative feed change would count it twice. In the fixed comparison Rsp = R₀. R3 has no continuous motion when the PR circuit is sealed. Alternative loss routes and pressure trim are considered in v0.7.

### PI loops and mass balance

Use unit-gain first-order plus dead time. Assumed flow dynamics have τ = 5 s and θ = 1 s. Pressure loops use 10 s and 2 s. Each flow inventory deviation I satisfies dI/dt = command(t−θ) − δflow and δflow = I/τ. The opposite buffer inventory changes by −I. This is a balanced delivery lag with no inferred drum sizing or composition storage. Process circulation is algebraic at the delivered rate. Pressure has the analogous lag without a mass interpretation. PI commands are clipped and integration stops when the error would increase saturation.

|Rule|Flow Kp|Flow Ti (s)|Pressure Kp|Pressure Ti (s)|
|---|---:|---:|---:|---:|
{chr(10).join(f"|{methods[d['tuning'][i][0]]}|{d['tuning'][i][4]:.5f}|{d['tuning'][i][5]:.5f}|{d['tuning'][i+6][4]:.5f}|{d['tuning'][i+6][5]:.5f}|" for i in [16,32,48])}

SIMC uses Kp = τ/(τc+θ) and Ti = min(τ, 4(τc+θ)) with τc equal to θ or 3θ. The Ziegler–Nichols comparison solves arctan(τω) + θω = π for the assumed actuator response, then Ku = √(1+(τω)²), Pu = 2π/ω, Kp = 0.45 Ku and Ti = Pu/1.2. Gains are dimensionless in matched input and output units. The previous isolated loop tests are retained. No ultimate-gain test was run on equipment.

### Numerical evidence and limits

- The guarded equilibrium reproduces earlier shaft power within {abs(y[25]-b['ref']['prior']):.3g} MW. The largest starting storage residual is {max(abs(u) for u in a['storage0']):.3g} MW. Halving the derivative perturbations changes the reduced matrices by at most {max(b['derivative_change'].values()):.3g} in relative Frobenius norm.
- Forward Euler with 0.05 s step uses exact integer delay queues. The largest cumulative thermal balance error is {worst('energy_error_MJ'):.3g} MJ and the largest inventory integration residual is {worst('mass_error_kg'):.3g} kg. These are internal consistency checks. They do not bound model error. At 0.0125 s versus 0.05 s the largest change in minimum over 36 coordinated step tests through 200 s is {max(i['drift_K'] for i in r['step']):.5f} K. No local pass changed at those two step sizes.
- Nonlinear duty recalculation at {v['samples']} events ({v['unique']} unique states) changes the limiting value by up to {v['min_error_K']:.4f} K, shaft demand by {v['net_error_MW']:.5f} MW and individual storage rates by {v['peak_storage_error_MW']:.4f} MW. Four event labels change thermal verdict, representing two distinct states. The {len(replays)} SIMC ramp probes have minimum {min(replays):.4f} K. Each replay solves transfer for maximum relative UA residual below 10⁻⁸. The largest nonlinear sampled energy residual is {v['energy_error_MW']:.3g} MW and the largest component residual is {v['max_component_mol_s']:.3g} mol/s. No compressor map is implied.
- Separate 12 s histories recompute all eleven transfers by a chord iteration on every step. See march8.csv and refine8.csv. A separate SciPy hybrid root solve of each of the twelve stationary, coordinated cases uses xtol 10⁻⁹ with an independent 10⁻⁸ relative conductance check. Their worst thermal value is {low:.5f} K and the largest controlled temperature offset is {end:.5f} K. The local law leaves offsets in the nonlinear model.
- All 432 frozen, unsaturated transition matrices have spectral radius below one, worst {summary['worst_radius']:.9f} per 0.05 s. The 474 states include delay queues and integral states. This covers twelve possible plant minima times twelve possible controller minima times three tunings. No proof for arbitrary switching or saturation follows.
- A ±10% one-group-at-a-time study of response, delay, trim, sensing and storage plus a uniform cryogenic 120 s alternative gives {min(i['minimum_K'] for i in d['robust'] if i['name']=='joint+'):.3f} to {max(i['minimum_K'] for i in d['robust'] if i['name']=='joint+'):.3f} K for the upward combined SIMC step. The 180 s ±1% feed ramps have local minima of {rn['minimum_K']:.3f} and {rp['minimum_K']:.3f} K. Varying ramp duration does not verify a permissible plant rate.

**Files.** results/trials8.csv holds the complete comparisons. trace8.csv contains selected one-second histories with extrema. tuning8.csv, gain8.csv and jacobian8.csv define the controller and plant. robust8.csv contains parameter perturbations, robust8.json contains the pole, time-step and ramp studies. See poles8.csv, time8.csv, ramp8.csv, endpoint8.csv, replay8.csv and water8.csv. The register now has {sum(counts.values())} entries, with {counts['Confirmed']} Confirmed, {counts['Partial']} Partial, {counts['Unconfirmed']} Unconfirmed and {counts['FITTED']} FITTED. Earlier counts below refer to the registers for those releases.

**Unresolved.** Installed metal grade, thermal holdups, sensor and actuator dynamics, compressor maps, valve authority, water allocation, pressure resolution, transient composition and line losses, and both ends of a possible System 27 connection still require direct evidence. The fixed-branch reduction and short nonlinear runs do not establish a plant-wide nonlinear transient envelope. Grouped assumptions and equipment remain. An exhaustive independent optimum sensitivity for every parameter has not been achieved. No commissioning settings are certified."""
    h.write_text(head+'\n\n<!-- operating3 -->\n\n'+section+'\n\n'+tail,encoding='utf8')
    print('Dynamics report',summary)
if __name__=='__main__':main()
