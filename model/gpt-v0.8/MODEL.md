# MFC-25 v0.8 | System 25, Hammerfest LNG

## Original basis retained through v0.3

Retain the complete v0.2 basis. The fixed-area study adds four free evaporation pressures within the original recovery brackets and uses the six previously sized individual conductances. Assumed C6 availability is 1.20 times the nominal v0.2 pressure-only operating requirements. All alternative cases are labelled. BASE_v02.md reproduces the earlier design and equations for traceability. The new operating results supersede its operating recommendations.



Keep the v0.1 nominal temperatures, pressure scenario, HP LNG product boundary, component order and inventory assumptions in METHOD_v01.md, section “Basis frozen before equipment design” and tables C2–C5. Use results/basis.json for unrounded conversions. Feed 627101 kg/h, reduced to 613706 kg/h at the B inlet by an external equivalent propane cut. PR pressures 26/8.7/3.3, LR 20/2.6, SR 44.01325/15/2.5 bar absolute. This is a research scenario. SR intermediate pressure is free for optimisation. Cooler outlet targets are 12°C for NG and sea inlet plus 6 K for the refrigerants. Sea inlet is a disturbance. The reference PR A, PR B, LR and SR return temperatures are −7/−32/−56/−83°C. The nominal hot targets are −21/−53/−80/−155°C. A 6 K external temperature change occurs at the scrub. Zero pressure losses remain an assumption. Net shaft power excludes end flash and generation.

Pressure is bar absolute in inputs and Pa in the cubic. Temperatures are K internally and °C in stream tables. Mass and molar rates are kg/s and mol/s, compositions mole fraction. Pure ideal gases have h=s=0 at 298.15 K and 1 bar. Keep ideal mixing entropy and thermodynamic departures. Convert weight percentages by dividing each by its molar mass and normalizing. Apply the following change to **all** fluid calculations.

## B | Thermodynamics revision

The validation question is whether the SR phase discrepancy comes from phase selection or the mixture model. With all interactions set to zero, compare this code to an independent PR implementation. Test a second implementation of vapour tangent-plane minimization using six simplex searches and a polynomial root solver at the suspect state. The results are in SR_diagnosis.json.

Retain PR76 and all ideal heat capacities. For square-root pure attractions fᵢ, define aᵢⱼ=(1−kᵢⱼ) fᵢ fⱼ, a=xᵀaᵢⱼx and b=Σxᵢbᵢ. k is symmetric, constant and zero on the diagonal. The chemical potential uses 2Σxⱼaᵢⱼ/a instead of the geometric special case. The derivative da/dT = 2ΣᵢΣⱼ xᵢxⱼ(1−kᵢⱼ) f′ᵢ fⱼ propagates into both H and S departures. The RR balance, stability trials, ideal reference corrections and phases follow thermo.py. Every compiled call receives the actual matrix, avoiding stale cached coefficients.

For each measured binary, solve log xᵢφᵢˡ = log yᵢφᵢᵛ simultaneously for log pressure and vapour log odds using the general cubic roots. Start from pure-component Wilson estimates. Reject a trivial or reversed root and require a maximum log residual below 1e−8. Fit one constant per pair on log(Pcalc/Pobs) by nonlinear least squares with bounds −0.1…0.2 and xtol/ftol 1e−11, gtol 1e−10. This balances fractional pressure errors and does not use the measured vapour composition as a target. No ternary HEOS result or plant observation enters the regression.

N74 at 110 and 115 K trains nitrogen/methane. Test it on 120 K and the eligible V07 methane/nitrogen cases. For nitrogen/ethane and methane/ethane train on eligible V07 temperatures above 160 K and test at the lower temperatures. See data/, sources.md, binary_regression.json for exact observations, predictions, residuals and leave-one-out trials. The ranges are sensitivity checks, not confidence intervals. The nitrogen/ethane pair has only one independent held-out observation here. Extrapolation to colder ternary mixtures remains uncertain.

The source pressure test uses 4.11325 bar absolute, obtained by adding 1.01325 to the approximate 3.1 barg. That test does not establish compressor suction or the plant's complete pressure profile. Historical tables in METHOD_v01.md must not be used as v0.2 calculations.

## Frozen v0.4 revision before equipment calculations

The plant basis, binary interaction fit, real-fluid flashes and reference states carry over unchanged. The new volume check uses an independent pure-fluid reference only as a diagnostic. All kg/s, mol/s, phase, duty and optimisation calculations retain the original PR76 state equations. No plant parameters are retuned. Separate checks may deliberately vary an assumption and always identify the change.

## Frozen v0.5 basis before equipment calculations

New primary evidence changes the cooling-water constraints. The Norwegian Environment Agency permit 2020.0084.T, amendment 9 of 7 September 2026, §4.3 on PDF page 6 limits total site cooling-water discharge to 51,000 m³/h and limits the temperature increase to 10°C. Adopt a maximum 10 K rise on each modelled service as a conservative sufficient condition for the rise of the combined cooling water. This is a modelling choice. It does not establish a separate legal limit for individual exchangers. Always check the combined discharge and remaining site capacity separately. External loads are unknown and the model does not establish compliance.

This revision supersedes the original 16°C absolute-temperature test. Keep 16°C solely for historical comparison or when it follows from 6°C intake plus 10 K. Preserve the 6 K primary C6 rise, the 12°C gas target and the 4.0 kJ/(kg K) heat-capacity approximation. Evaluate 9 K and 11 K limits only as sensitivity cases. An 11 K individual cap must never be read as the permitted discharge rise. Evaluate realistic seawater density and heat-capacity sensitivity independently. The other energy, equipment, inventory and control specifications are unchanged. All affected operating calculations are rerun from inputs.

## Frozen v0.6 control study

No change to the material, energy or optimisation basis. Retain the 10 K local rise screen and separately checked TEOS-10 sensitivity. This revision tests explicit controller equations with individual pressure and flow limits. Keep observed disturbances separate from manipulated flows. Simulated valve and inventory responses are hypotheses. No new site measurements or fitted binary interactions enter the plant.

## Frozen v0.7 diagnostic basis

Preserve the verified v0.6 plant, nominal closed PR circuit, fixed conductances and reference states. Alternate efficiency, cooling and external flow scenarios use separately tagged calculations. They cannot replace the base case without new site evidence.

<!-- operating3 -->

## v0.8 | Can the controls hold the reserve during a feed change?

**Finding.** At a sudden 1% feed increase, the simulated B-stage MR return superheat falls to **1.233 K** at 2.75 s. Our design screen requires 2 K. With the same throughput change spread over 180 seconds, the local model gives **2.184 K**, limited by the liquefaction approach. The final nonlinear balance alone gives 2.196 K. An acceptable endpoint can hide a transient failure.

**Engineering judgement.** Keep ordinary SIMC with planned throughput ramps as a candidate for further identification. It requires less actuator movement than Ziegler–Nichols for the median step and has a smaller median product error than the slower SIMC choice. Slower SIMC gives the highest worst step minimum here. All three coordinated choices fail some steps. Treat the ramp length as a test case. A measured actuator model and real disturbance histories are required to choose a rate limit. Seawater and composition changes remain external disturbances.

![Nonlinear returns and feed ramp tests](figures/transient8.png)

**Why the 2 K boundary is inconclusive.** For a sudden 0.5% reduction the local model gives 2.001428 K. Solving all exchanger transfers at that model's limiting instant gives 1.999222 K. Integrating the nonlinear balances at each 0.05 s step gives 1.999975 K and repeating at 0.025 s gives 2.003124 K. Neither numerical resolution nor the assumed dynamics justify declaring this case reliable. The raw counts below use the local screen and keep the borderline case visible.

### Test matrix

Twelve signed disturbances cover throughput ±0.5% and ±1%, feed temperature ±0.25 K, seawater ±0.10 K, ethane mole fraction ±0.0001 offset by methane, and all four variables together at ±0.5% throughput. Each starts at the same nominal point. The perturbations in each combined test have the same sign. These are assumed small-signal inputs. For the earlier ±10% steady throughput and wider thermal tests, see the dispatch results below. The first twelve seconds of two steps have independent nonlinear histories. The full 1,200 s comparisons use a local plant model with switching minima, clipping and delayed PI controllers.

|Control|Ramp time (s)|Passed|Lowest value (K)|Median product IAE (K s)|Median command movement (spans)|
|---|---:|---:|---:|---:|---:|
|Ratios alone|Step|5/12|-1.228|44.8658|0.020|
|SIMC|Step|8/12|1.230|0.2990|0.442|
|Slower SIMC|Step|8/12|1.664|0.6024|0.161|
|Ziegler–Nichols|Step|5/12|0.617|0.1209|1.165|
|Ratios alone|180|5/12|-1.224|40.9417|0.008|
|SIMC|180|12/12|2.175|0.2991|0.212|
|Slower SIMC|180|12/12|2.167|0.6029|0.207|
|Ziegler–Nichols|180|12/12|2.169|0.1210|0.221|

The raw screen requires all six return superheats and eleven minimum approaches ≥2 K, nonnegative PR liquid margin and motor headroom, water ≤51,000 m³/h and header rise ≤10 K. Applied actuator outputs are bounded. This screen omits surge maps, other facility water users, instrument errors and permissible transient product deviation. The assumed 0.2 K extra reserve is the initial condition. It is consumed even in many passing cases. The four negative local minima in the fixed comparison indicate an invalid dry-return approximation. Disregard the quantitative continuation of these four histories, including the affected aggregate performance metrics.

Integrated absolute error (IAE) is the time integral of the absolute difference from −155°C. Total command movement is the sum of absolute successive changes divided by each actuator span, summed over loops. The ratios-alone comparison holds the other 14 commands unchanged. Differences from this baseline include the contribution of coordinated pressure and water control. The economic value of each ratio is assessed separately below.

![Actuator usage and tracking of the two active ratios](figures/tracking8.png)

## F | Control implementation and physical basis

**Boundary and utility choice.** The guarded operating point from envelope.json is retained. Its net shaft demand is 123.552405 MW, distinct from the unguarded economic result. The feed and refrigerant cooler water rises are initially set to 8 and 6 K to allow valve travel in both directions. The previous minimum-water dispatch is still available. At the same process targets the resulting header requires 36,902.4 m³/h with a mixed rise of 6.0489 K. The five active cooler UA values are 0.808947, 13.598791, 0.771908, 0.729948, 0.709337 MW/K in C1, PR, LR, SR interstage and SR final order. They remain constant within each transient. Varying either initial rise by ±10% and recalculating UA keeps nominal gas-side shaft power unchanged. See water8.csv for the resulting capacity usage. All seawater properties use the earlier TEOS-10 basis.

**Thermal equations.** Eleven effective outlet temperatures represent ANG, AMR, BNG, BMR, L, S and the five services above. For each state C dT/dt = Qhot − Q, with C in MJ/K, heat rates in MW and time in seconds. Qhot follows the full hot-stream enthalpy differences. At an internal section the cold side has received Q multiplied by the cumulative fraction of hot release measured from the cold end. Each Q satisfies UA = Σ ΔQ / LMTD at fixed conductance. Hot streams in each branch share one outlet, with their own inlet states. Use 96 intervals and 384 in C1. PR76 properties on the hot paths and the inherited equilibrium lookup tables on the cold returns are common to both calculations. The compressor model and expander energy credit are algebraic. No transient residence time is assigned to the external scrub or to gas flowing between branches.

J03 Table E.4 supplies the stage mass proxies of 90,000 and 70,000 kg once for each stage. Allocate each mass in proportion to branch UA using Cᵢ = M cp UAᵢ / ΣUA. The NIST 3003F correlation gives 913.2106 and 881.5722 J/(kg K) at 268.65 and 236.14999999999998 K. The polynomial is log10(cp) = Σ aᵢ [log10(T)]ⁱ. The grade, effective mass assignment and one-to-one outlet response to metal temperature are assumptions. The remaining capacities equal minus the diagonal storage derivative times an assumed 120 s for L and S or 40 s for water services. The eleven capacities in order are 11.2650, 70.9239, 22.8185, 38.8915, 427.6829, 143.1312, 36.5792, 151.7196, 46.2990, 46.5125, 41.2916 MJ/K. No plant time constant was fitted.

**Local reduction.** If U denotes required conductance and Q the transfer vector, δQ = −(∂U/∂Q)⁻¹(∂U/∂z) δz. The vector z contains eleven temperatures, sixteen actuator outputs and four disturbances. Three additional local inputs handle tied warm ends. For ANG, AMR and L use the minimum of the respective hot inlet changes less their stream-count mean. The nonlinear replay takes the direct minimum. No zero-driving-force evaluation is used in this study. The model refuses a nonlinear replay below a 0.16 K sampled gap. See kernel8.json for dimensions, variable names, perturbations and nominal node indices. jacobian8.csv contains derivatives of transfer, storage and measurements.

**Control law.** The sixteen equations are eleven zero storage rates at the target temperatures, superheat on ANG and BMR and approach on L at 2.2 K, plus the R2 and SR intermediate pressure schedules from soc_operating.json. The first seven temperature targets are fixed and the four refrigerant coolers follow the seawater inlet plus 6 K. A first-order measurement filter uses 15 s for cryogenic temperatures and 5 s for water-cooled outlet temperatures. The virtual target is the specified temperature plus 0.1 times its error relative to the filtered value. Other measured disturbances are ideal and simultaneous. With B the actuator derivative of the sixteen equations, solve B δu = −D δz_external for the virtual target, disturbances and tie changes. Scaling columns by travel and rows by their norm gives condition number 60.68. gain8.csv provides every coefficient. These pressures are assumed independently achievable through subordinate loops. This is a proposed local controller without discrete pressure resolution, switching to a new active set or a separate dynamic selector. The earlier steady override study remains separate.

|Station|Measured reference|One flow valve|Guarded ratio kg/kg|Starting controlled kg/s|Assumed range kg/s|
|---|---|---|---:|---:|---:|
|R1|NG.B before L|FV-L on LR.B|0.905608197|154.382551|100–200|
|R2|NG.L before S|FV-S on total SR.L|0.779538206|132.890910|85–175|
|R3|PR.0 before addition|FV-27 on assumed make-up|0|0|Closed in sealed case|

Both NG references equal the throughput after the external cut. For either active valve, Rsp = R₀ + (δu − R₀ δFref) / Fref, limited by the admissible flow divided by Fref. Its mass flow target is Rsp Fref. This is implemented as the bounded total requested flow divided by measured reference and multiplied at the station. The scheduled δu already includes feedforward. A second multiplication by the relative feed change would count it twice. In the fixed comparison Rsp = R₀. R3 has no continuous motion when the PR circuit is sealed. Alternative loss routes and pressure trim are considered in v0.7.

### PI loops and mass balance

Use unit-gain first-order plus dead time. Assumed flow dynamics have τ = 5 s and θ = 1 s. Pressure loops use 10 s and 2 s. Each flow inventory deviation I satisfies dI/dt = command(t−θ) − δflow and δflow = I/τ. The opposite buffer inventory changes by −I. This is a balanced delivery lag with no inferred drum sizing or composition storage. Process circulation is algebraic at the delivered rate. Pressure has the analogous lag without a mass interpretation. PI commands are clipped and integration stops when the error would increase saturation.

|Rule|Flow Kp|Flow Ti (s)|Pressure Kp|Pressure Ti (s)|
|---|---:|---:|---:|---:|
|SIMC|2.50000|5.00000|2.50000|10.00000|
|Slower SIMC|1.25000|5.00000|1.25000|10.00000|
|Ziegler–Nichols|3.82609|3.10063|3.82609|6.20127|

SIMC uses Kp = τ/(τc+θ) and Ti = min(τ, 4(τc+θ)) with τc equal to θ or 3θ. The Ziegler–Nichols comparison solves arctan(τω) + θω = π for the assumed actuator response, then Ku = √(1+(τω)²), Pu = 2π/ω, Kp = 0.45 Ku and Ti = Pu/1.2. Gains are dimensionless in matched input and output units. The previous isolated loop tests are retained. No ultimate-gain test was run on equipment.

### Numerical evidence and limits

- The guarded equilibrium reproduces earlier shaft power within 8.45e-11 MW. The largest starting storage residual is 7.04e-10 MW. Halving the derivative perturbations changes the reduced matrices by at most 5.88e-07 in relative Frobenius norm.
- Forward Euler with 0.05 s step uses exact integer delay queues. The largest cumulative thermal balance error is 4.33e-07 MJ and the largest inventory integration residual is 8.55e-11 kg. These are internal consistency checks. They do not bound model error. At 0.0125 s versus 0.05 s the largest change in minimum over 36 coordinated step tests through 200 s is 0.04028 K. No local pass changed at those two step sizes.
- Nonlinear duty recalculation at 81 events (79 unique states) changes the limiting value by up to 0.0895 K, shaft demand by 0.01390 MW and individual storage rates by 0.2654 MW. Four event labels change thermal verdict, representing two distinct states. The 36 SIMC ramp probes have minimum 2.1427 K. Each replay solves transfer for maximum relative UA residual below 10⁻⁸. The largest nonlinear sampled energy residual is 6.52e-10 MW and the largest component residual is 1.82e-12 mol/s. No compressor map is implied.
- Separate 12 s histories recompute all eleven transfers by a chord iteration on every step. See march8.csv and refine8.csv. A separate SciPy hybrid root solve of each of the twelve stationary, coordinated cases uses xtol 10⁻⁹ with an independent 10⁻⁸ relative conductance check. Their worst thermal value is 2.19171 K and the largest controlled temperature offset is 0.06131 K. The local law leaves offsets in the nonlinear model.
- All 432 frozen, unsaturated transition matrices have spectral radius below one, worst 0.999549632 per 0.05 s. The 474 states include delay queues and integral states. This covers twelve possible plant minima times twelve possible controller minima times three tunings. No proof for arbitrary switching or saturation follows.
- A ±10% one-group-at-a-time study of response, delay, trim, sensing and storage plus a uniform cryogenic 120 s alternative gives 1.585 to 1.761 K for the upward combined SIMC step. The 180 s ±1% feed ramps have local minima of 2.176 and 2.184 K. Varying ramp duration does not verify a permissible plant rate.

**Files.** results/trials8.csv holds the complete comparisons. trace8.csv contains selected one-second histories with extrema. tuning8.csv, gain8.csv and jacobian8.csv define the controller and plant. robust8.csv contains parameter perturbations, robust8.json contains the pole, time-step and ramp studies. See poles8.csv, time8.csv, ramp8.csv, endpoint8.csv, replay8.csv and water8.csv. The register now has 150 entries, with 12 Confirmed, 29 Partial, 106 Unconfirmed and 3 FITTED. Earlier counts below refer to the registers for those releases.

**Unresolved.** Installed metal grade, thermal holdups, sensor and actuator dynamics, compressor maps, valve authority, water allocation, pressure resolution, transient composition and line losses, and both ends of a possible System 27 connection still require direct evidence. The fixed-branch reduction and short nonlinear runs do not establish a plant-wide nonlinear transient envelope. Grouped assumptions and equipment remain. An exhaustive independent optimum sensitivity for every parameter has not been achieved. No commissioning settings are certified.

## v0.7 | Power discrepancy and make-up decision

**Keep the existing research basis.** The 82% isentropic assumption gives 127.992 MW electrical input at nominal conditions. The original 144 MW early design total exceeds this by 16.008 MW. Lower compressor efficiency can account for part of this difference. Inlet volume and polytropic head also differ from the published design references. No matched site observations uniquely identify the cause.

**Keep the unverified make-up valve closed in the sealed model.** A different-grade supply can preserve the charge only when the matter leaving has the same overall composition. A calculated example below shows how that condition could be met. Neither its loss locations nor its composition are confirmed. No new make-up valve or controlled removal has been added.

Use the study below together with the v0.6 design, optimization and control sections. Pressures are bar absolute. Operating composition defaults to mole fraction. Quantities marked wt% or w are explicitly mass-based. Model outputs inherit uncertain inputs.

## C7 and E | Three independent power comparisons

The early electrical design entries are 57, 32 and 55 MWe in ST02. Vendor data B07 list motor ratings of 65, 32 and 65 MWe and include polytropic heads and inlet volumes. Net shaft work excludes motor losses and includes a refrigerant turbine credit. These numbers serve different purposes. The table compares modelled electrical input before that credit.

|Compressor ηs|PR MWe|LR MWe|SR MWe|Total MWe|vs 144 MW|Net shaft MW|Status|
|---|---:|---:|---:|---:|---:|---:|---|
|75%|58.299|30.003|51.936|140.238|-2.61%|135.425|J03 assumption, Partial|
|82%|53.052|27.444|47.496|127.992|-11.12%|123.546|Retained, Unconfirmed|
|85%|51.080|26.476|45.818|123.374|-14.32%|119.067|B19 assumption, Partial|

Jensen used an adiabatic compressor model with 75% efficiency. Brodal et al. used 85% isentropic efficiency in a different MFC configuration. Varying compressor efficiency alone keeps the inlet gas basis, end temperatures, conductances, expander efficiency and 97% drive assumption unchanged. Stage work is mass flow times isentropic specific enthalpy rise divided by ηs. Recompute the PR side mixing state from the new first-stage discharge before evaluating PR2.

**Reoptimization.** For each of 33 scenarios, evaluate the original controls and re-solve the fixed-area 11-variable problem. Use three initial guesses for each of six nominal scenarios and one for each of 27 additional scenarios. IPOPT via CasADi uses limited-memory Hessian approximation, tolerance 2×10⁻⁷, acceptable tolerance 10⁻⁶, maximum 120 iterations. Refine using SLSQP with direct properties, ftol 3×10⁻⁸, maximum 55 iterations. An unsuccessful IPOPT call can still be followed by SLSQP from the input guess. Check constraints, driver headroom, 384-interval profiles, original cooling schedule and TEOS-10 replay. Individual results, multipliers and rejected starts are retained in reopt7.json.

25 of 33 passed both the original operating checks and the added water test. The eight exceptions were diagnosed in capacity7.csv. Four passed at the same rate with variable branch water flows at up to 10 K rise instead of the assumed 6 K C6 schedule. Three 9°C cases required a further 0.10 percentage point feed reduction against the already restricted summer rate. In the 75% efficiency high-flow case, the original operating inputs would draw 33.561 MWe on LR against 32 MWe. The 110%, 109% and 108% attempts had no accepted optimum. The tested 107% point passed with variable cooling flows and LR at its rating. No maximum is established. The alternative at 73.8% efficiency draws 142.576 MWe with revised cooling. It fails the original water schedule.

![Load and head comparisons](figures/load7.png)

**Equivalent path head.** The PR mixture receives a side stream between sections. SR is intercooled. For all five sections separately, integrate dh/d ln p = ZRT/(M ηp) by fourth-order Runge–Kutta. Solve for a constant incremental ηp reproducing the calculated outlet enthalpy at its pressure. Use Brent's method in [0.60, 1] with xtol 10⁻¹². Check stability at every final path node. Compare the integrated head against both ∫v dp and Δh − ∫T ds by separate Simpson quadratures, following TE21. Across 50 section cases the largest discrepancy is 2.506e-09 kJ/kg. The 32, 64 and 128-step results are in head7.json. These effective efficiencies describe the simulations only.

|Train|Path head, kJ/kg|B07 head|First suction, m³/s|B07 inlet|Power at B07 head only, MWe|Power at B07 head and volume, MWe|
|---|---:|---:|---:|---:|---:|---:|
|PR|125.465|135.000|26.892|36.000|57.083|76.416|
|LR|146.640|170.000|35.063|42.000|31.815|38.110|
|SR|295.725|320.000|39.520|42.000|51.395|54.621|

The head sum follows a parcel traversing both sections. Electrical work always uses the separate section masses. The last columns are proportional diagnostics only. Multiply the model electrical demand by the ratio of B07 to calculated head, then also by the inlet-volume ratio, holding density, efficiency, section-head proportions and PR split fixed. The latter exercise exceeds PR and LR nameplates. Applying both design ratios at the simulated suction conditions is therefore inconsistent. This does not establish a fault in the plant or a new feasible operating point. The required missing records are synchronized gas analyses, section pressures, temperatures, side flow, speed, recycle status and electrical input.

## C11 and F | Can one make-up flow maintain a different grade?

**Question.** Suppose a conditioned 90 wt% ethane, 10 wt% propane stream enters the common PR header through FV-27 after PR cooling at 26 bara. Assume its post-valve temperature equals the cooler outlet before mixing. These two conditions and the route are hypotheses. The sole measured reference is returning PR before addition. The rate command is R3 times this reference. Existing circulation pressure controls remain separate.

For component mass fractions w, convert each charge to mole fractions as xᵢ = (wᵢ/Mᵢ) / Σ(wⱼ/Mⱼ). The 90 wt% supply is 92.95691 mol% ethane. At steady state MU = V + L and MU wMU = V wV + L wL. Thus the required vapour share of the total withdrawal is f = (wMU − wL)/(wV − wL). A feasible withdrawal needs 0 ≤ f ≤ 1, enough of each phase and a real removal route. A homogeneous 65 wt% loss cannot match this supply. No positive rate fixes that mismatch.

**State at the make-up connection.** At nominal 26 bara and 12°C, both PR76 and GERG-2008 predict a vapour supply entering liquid PR. The mixed outlet is liquid at 12.00775°C in PR76. At supply temperatures of 9 and 10°C both predict two phases. At 9°C the molar vapour fractions are 0.7081 and 0.6267, respectively. This affects meter selection and the assumed flow capacity. Use total mass flow in the calculation. No upstream supply pressure, valve coefficient or conditioned supply state is confirmed. See sourcephase7.csv.

**Independent phase check.** Use the upstream 26 bara PR state at −21°C for A and −53°C for B. Expand isenthalpically to each calculated low pressure at the guarded operating point with pressure trim. Each property package calculates its own upstream enthalpy. For the separate CoolProp GERG2008 backend, solve the outlet temperature by Brent iteration within ±4 K of the PR estimate, xtol 10⁻⁹ K. This avoids comparing absolute enthalpy references. Check the phase material balance and vapour fraction. The values below are calculated mass percentages. Required shares above 100% are infeasible.

|Level|EOS|Liquid C₂ wt%|Vapour C₂ wt%|Required vapour % of loss|
|---|---|---:|---:|---:|
|A|PR76|63.9834|89.2280|103.0579|
|A|GERG-2008|64.0329|89.1897|103.2210|
|B|PR76|64.4468|92.8882|89.8451|
|B|GERG-2008|64.4706|92.9559|89.6232|

At all ten examined points both equations reject a 90 wt% supply balanced only by A phases and allow it algebraically at B. For B, the PR76 flash has 1.945% vapour by mass in the process stream. The hypothetical loss would have to be 89.845% vapour by mass. This requires preferential removal. Using the PR76 nominal withdrawal split with GERG phase grades would give -0.112 kg/h ethane drift. These two models do not constitute independent plant measurements.

![Phase compatibility and pressure precision](figures/grade_and_trim.png)

**Coupled material and energy calculation.** Hypothesize losses immediately after BNG and BMR letdowns in proportion to their inlet rates, before the returning fluid absorbs exchanger duty. Withdraw equilibrium liquid and vapour at the same pressure and temperature. The remaining composition follows component subtraction. Reflash the depleted return, recompress it and mix it with the A return. Cool that new composition and mix with external supply by enthalpy. Set the composition after addition to the original PR charge. The only solution tested requires the passive phase split to equal the calculated value. This is an existence condition and gives the controller no authority to set that split.

Recompute the four PR conductance equations, PR section work and all five cooling services. Keep the original LR and SR states, specified process temperatures and conductances. The changed heat of the open boundary includes supply enthalpy and each outgoing loss enthalpy. Use SciPy's hybrid root solver, xtol 2×10⁻¹⁰ and at most 55 function evaluations. Require maximum scaled equation error below 10⁻⁶ and area errors below 10⁻⁷ MW/K. With pressure trim, add two equations fixing the limiting approach or dry margin at 2.20 K, subject to pressure ceilings. The plant baseline is still sealed.

For the 0.0001 kg/kg scenario the nominal PR meter reads 492.257526 kg/s and FV-27 supplies 0.0492258 kg/s. The required withdrawal comprises 0.0442269 kg/s vapour and 0.0049988 kg/s liquid. The assumed capacity is 0.15 kg/s. Predicted net shaft work differs by -2.237 kW from the sealed case. The external streams carry energy and require conditioning. Any economic comparison would also need the cost of the external streams.

**Fixed-ratio test.** With losses proportional to PR, a fixed R3 is exact by construction if the grade condition also holds. With constant absolute loss at the nominal value, measured PR changes require R3 from 0.00009267 to 0.00011205. A fixed 0.0001 ratio would then give up to 19.058 kg/h absolute stock drift evaluated at the balanced flows. This is a failed inventory constraint. A steady-state economic penalty cannot be assigned to an accumulating inventory. The actual sealed ratio is zero. No positive field setpoint can be recommended without the withdrawal path and assays.

**Pressure dependence.** At unchanged sealed-loop pressures, all ten trial cases cleared 2 K but 0 achieved the 2.20 K reserve. Including pressure trim, 20 of 20 cases across the two loss laws met the reserve. They use the previously accepted feed rates, including the summer derate. Re-solve the four circulation equations after rounding both absolute pressure commands for the proportional-loss case. Recalculate the required passive split each time.

|Rounding assumption|Grid, bar|Pass 2 K|Pass 2.2 K|Lowest superheat, K|
|---|---:|---:|---:|---:|
|Nearest|0.001|9/10|6/10|1.9592|
|Nearest|0.01|3/10|3/10|-0.1062|
|Next lower|0.001|10/10|10/10|2.2041|
|Next lower|0.01|10/10|10/10|2.2135|

The nearest 0.01 bar grid produced a negative branch superheat in one trial. Reject that point. Downward rounding passed these particular tests. No installed pressure resolution, actuator behaviour or transient robustness is established. The model therefore supports temperature feedback and monitoring. It cannot justify implementing the printed pressures directly.

In a separate nominal check, re-solve both sealed and open A/B models with 96, 192 and 384 intervals on unchanged hardware. The absolute B pressure for the open model shifts by +0.0002587 bar from 96 to 384 intervals, larger than the open versus sealed difference of -0.0000797 bar on the original grid. The corresponding open-minus-sealed shaft changes are -2.2372 and -2.2405 kW. Absolute pressure digits are sensitive to discretization even where the difference in shaft power is stable.

## D | Independent first and second law checks

For the 20 conditional trimmed cases, the 700 unit rows and 20 external rows in trim7_balances.csv include every make-up and withdrawal term. Worst unit residuals are 1.137e-13 kg/s, 3.638e-12 mol/s per component and 2.349e-08 MW. Worst boundary residuals are 2.842e-14 kg/s, 3.638e-12 mol/s and 4.047e-08 MW. These results include the external scrub proxy for consistency with the existing ledger.

For the entropy check, instead cut the process around the external scrub. The two gas inputs are NG.in and NG.scrub and the two outputs are NG.A and NG.S. Include the open R3 terms where applicable. Pair each cooler with its own water stream, add the mixing of the five returns and take the seawater inlet temperature in K as T₀. With all external heat now accounted for by streams, D = T₀ Σ(Sout − Sin). Independently check Wnet = Δ(H − T₀S)process + Δ(H − T₀S)water + ΣD. Species flow is conserved, so species reference offsets cancel. Ignore kinetic and potential energy and motor losses. This balance does not include the exergy cost of preparing external make-up or operating the scrub.

|Nominal sealed case, 2.20 K reserve|MW|
|---|---:|
|Net shaft input|123.552405|
|Process flow exergy gain|56.019933|
|Mixed water exergy gain|4.445766|
|Exergy destroyed|63.086706|

Of 55 state checks and 1,820 individual entries, none had destruction below the −10⁻⁶ MW numerical rejection threshold. Maximum absolute exergy balance error is 4.047e-08 MW. The nominal largest contributions are the subcooler (10.902 MW) and PR seawater cooler (9.966 MW). This checks consistency. Accurate entropy and compressor performance still need independent validation. See second7.csv and second7_units.csv.

**Evidence still needed.** Obtain train-specific inlet states, speed and power, PR make-up and withdrawal assays, actual control authority and pressure resolution, installed cooler limits and operating records. Full dynamic proof and individual independent reoptimisation for every grouped assumption remain open. The earlier model and retained design studies follow.


## v0.6 | What the control tests establish

The nominal economic solution gives **123.546175 MW net shaft work rate**. The proposed temperature-trimmed policy at a 2.20 K target gives **123.552405 MW**, a 6.230 kW difference at equal feed. Both are model results. Pressure drops, installed conductances, valve authority, charge composition and the position of the real compressor operating points remain uncertain.

|Nominal quantity|Economic solution|2.20 K policy|
|---|---:|---:|
|High-pressure product, kg/s|170.473889|170.473889|
|High-pressure product, mol/s|9623.8777|9623.8777|
|Three electric motors, MW|127.991941|127.998363|
|R1, kg LR/kg NG|0.90495642|0.90560820|
|R2, kg SR/kg NG|0.77953821|0.77953821|
|R3, kg added/kg PR|0|0|

The product boundary excludes final expansion, end flash and nitrogen rejection. No saleable LNG rate follows without downstream yields and availability. Use the economic ratios in the flowsheet as reference values. The commanded values depend on the chosen margin.

![Ratio references and manipulated valves](figures/ratio_control_locations.png)

## F | Single-valve policy with temperature overrides

**Control objective.** Reproduce near-optimal operation without solving a new minimum-power problem at each disturbance. Mass flows refer to the entire stream. Each station multiplies the local upstream measured reference by the requested mass ratio, then sends one flow setpoint to one valve controller. The valve positions and pressure drops are unknown. All ranges below are assumed flow equivalents.

|Station|Reference meter|Single final element|Nominal guarded flow|Action|
|---|---|---|---:|---|
|R1 before L|NG.B|FV-L on LR.B, 100–200 kg/s|154.3826 kg/s|Trim until minimum L approach reaches target. LR must absorb both NG and SR duties.|
|R2 before S|NG.L|FV-S on SR.L, 85–175 kg/s|132.8909 kg/s|Use scheduled SR demand. Increase only when the S approach would be too small.|
|R3 ahead of PR split|PR.0 upstream of addition|FV-27 on hypothetical external line|0 kg/s|Match verified withdrawals by component. Zero for the closed loop.|

For R3 the supervisor's System 27 description and the published System 26 make-up function remain unresolved. The proposed connection is upstream of the PR split. If the source actually joins the opposite side of a separator, reference the replenished inventory and use that phase's withdrawal composition. A change to vapour-only losses requires recalculation of each component balance. A mixed withdrawal cannot continuously offset a source with different composition at constant charge composition. Separately measured selective losses or an additional composition degree of freedom would be needed. No such routing is presumed.

**Numerical definition.** Let d = [(F/F₀ − 1)/0.10, (Tfeed − 30)/3, (Tsea − 6)/3, (xC₂ − 0.057)/0.005]. Use temperature differences in K, F₀ = 174.19472222 kg/s. The water inlet is measured. Apply the nominal sensitivity matrix from soc_operating.json as [R2 demand, SR intermediate pressure] = baseline − H[:,2:] d. Rounded for reading,

    R2 demand = 0.77953821 − 0.00160200 d1 − 0.00019392 d3 − 0.00278090 d4
    pI = clip(25.23773349 − 0.88237275 d1 + 0.53107518 d3 + 0.31112425 d4, 12, 26) bara

The inlet gas temperature term is zero in this local map because the cooler targets 12°C. Hardware capacity can still restrict throughput. The assumed speed or pressure controls must be able to realize these pressures. A and B pressure demands each target the first binding dry-return margin among two branches or the upper pressure bound. In the expanded test an A or B minimum approach can also limit that level. Maintain product and intermediate temperature targets through the corresponding circulation pressure and branch flows. Use the actual selected input for tracking according to RL20. The static model assumes the inner loops reach their targets. It cannot certify a switching transient or valve travel.

Six fixed-area equations and five controller equations determine six flows and five pressures. For the S override solve min(actual SR minus requested SR, S approach minus target) = 0 after scaling. Both residuals must be nonnegative and one must vanish. The same minimum-slack logic applies to the pressure ceilings. R1 is the result of ideal approach trim, so a constant indicated-flow error is rejected when the trim has authority. In a flow hold, true manipulated demand equals ratio times true reference times (1 + reference bias)/(1 + manipulated bias). A direct solver sets the first six area errors and the five policy residuals to zero. SciPy least_squares TRF uses an interpolated start and direct property refinement, ftol = xtol = gtol = 3×10⁻¹¹, at most 95 evaluations per pass. Retain only direct solutions with maximum scaled equality residual ≤10⁻⁶ and satisfactory independent replay. Division by 60 for enthalpy slacks and pressure weights 5 and 10 condition the system. They are numerical scales, not tuning gains.

**Comparison at matched feed.** Each cell lists passes over attempted cases and the worst accepted shaft penalty in kW. The base policy has 0.02 K extra L/S approach and 0.02 kJ/kg extra PR dry enthalpy. Each policy uses the same pressure schedule. Fixed holds both circulation ratios. Constant SR retains R1 trim and the S override. The 34 labels include repeated physical conditions, previously reduced rates and eight additional interior challenges. No statistical probability of success is implied.

|Test set|Scheduled SR with trim|Constant SR with trim|Both fixed|
|---|---:|---:|---:|
|Core|10/10 · 15.62|10/10 · 24.50|7/10 · 24.54|
|Joint|16/16 · 47.53|16/16 · 65.46|8/16 · 68.67|
|Interior|8/8 · 14.39|8/8 · 25.03|5/8 · 28.75|
|All|34/34 · 47.53|34/34 · 65.46|20/34 · 68.67|

The eight interior controls were solved before local economic comparisons using three starts, IPOPT and SLSQP refinement. Retain every attempt in control_laws.json. These are best accepted local references. A lower loss among feasible cases cannot compensate for a failed constraint. No economic loss is assigned across different feed rates without a product valuation. The older tests below that retain optimization of other inputs answer a separate question.

The 45 additional tests include combined ±0.5% signal errors, small reserve changes and a hypothetical liquid-only measurement. Omitting 2.1693% of the SR mass raises nominal demand by 448.17 kW against the economic reference. This is an omitted-stream scenario based on PR76. GERG-2008 predicts a different phase state here. MM12 does not establish a meter bias. Verify total flow on a suitable unbranched section and quantify lag and flashing. See control_stress.csv and reserve_check.csv.

![Policy loss and independent design power comparison](figures/policy_power.png)

## F | Thermal reserve, cooling capacity and balances

**Screening rule.** Use a 2.20 K approach and superheat target. If a common reading is true value plus 0.10, zero or −0.10 K, enforcing the measured target corresponds to respective true targets of 2.10, 2.20 and 2.30 K. This is a deterministic common-offset test. It excludes independent drift, delays and spatially missed pinches. PR dry reserve uses h(p,Tdew + target) above the 2 K reference with a 31-point pressure spline. The direct flash and 384-interval profile check the realized temperatures. Hence the 0.20 row in control_stress.csv, which uses an enthalpy increment for PR, is different from the all-temperature case in reserve_check.csv.

At the starting rates, the original policy met **89/102** temperature tests. Additional A/B approach selectors raised this to **96/102**. A repeated 90% feed, 4°C seawater and lean-gas case had a minimum of 2.28526 K at the 2.30 K request before override. The original residuals remain in temperature_guard.json. Enforcing both TEOS-10 water capacity and all three thermal targets at one feed per case gave **27/34** starting passes. The starting points already include earlier rate restrictions.

|Case label|Starting feed, % of nominal|Tested passing feed, %|Original obstacle|
|---|---:|---:|---|
|Sea+ limited|93.68296|93.58296|C1 water or area|
|F90_W9_T33_C52|87.94243|87.93243|C1 water or area|
|F90_W9_T33_C62|87.90230|87.80230|C1 water or area|
|F110_W4_T27_C52|105.00000|102.00000|Controller residual|
|F110_W4_T33_C52|105.00000|102.00000|Controller residual|
|F110_W9_T33_C52|87.94243|87.93243|C1 water or area|
|F110_W9_T33_C62|87.90230|87.80230|C1 water or area|

The feed scan tried 71 rate and condition combinations including starting points. At each one, test all three offsets. Step down by one percentage point for thermal problems. For a C1-only failure, first try 0.10 percentage point and then the coarser grid. If all fail, probe 0.05, 0.025 and 0.01 percentage point reductions from the starting point. The final fine-grid cases at 9°C water, 33°C gas and xC₂ = 0.052 converge at 87.93243% feed. The two labels share a physical state after derating. Their C1 water demand reaches 1198.89 kg/s against 1,200 kg/s assumed. More reduction did not reliably solve the controller equations. These cases warrant redesign or additional operating freedom before use. A failed root solve is inconclusive about physical feasibility. No continuous range or maximum feed is certified.

**Independent balances.** At each of the final 102 points, rebuild unit totals from mass flow, mole fractions, molecular weights, specific enthalpies, heat rejected and work input. Sum inlet minus outlet plus work minus rejected heat. Recompute the outer boundary independently with feed, high-pressure product and the external scrub cut, retaining the proxy heat term. Compare unit rows against the original ledger. The following maxima cover 3,264 unit rows and 102 plant rows in envelope_balances.csv. The five water services are checked separately using the same duties and a revised seawater enthalpy curve. Reallocated water does not alter the fixed process outlet states.

|Maximum absolute residual|Single unit|Outer boundary|
|---|---:|---:|
|Mass, kg/s|2.359e-11|0.000e+00|
|Largest individual component, mol/s|5.111e-10|3.638e-12|
|Energy, MW|2.341e-08|9.844e-11|

Maximum mixed-water energy residual is 2.842e-13 MW. Peak return volume is 34,553.6 m³/h, leaving an arithmetic difference of 16,446.4 m³/h relative to P26. Other site demand and the actual mixing point remain unknown. Applying the 10 K rise to each service is an engineering choice. This calculation cannot determine site compliance. The largest 96-to-384 interval UA difference is 0.001889 MW/K. Small balance residuals demonstrate arithmetic consistency and give no guarantee of property accuracy.

## D | Comparison with the original electrical design

ST02 Table 2.1 identifies loads for the three refrigeration trains at 132 kV. Its reported design values have a clearer boundary than KU's approximate 150 MW. B07 gives later driver ratings, so use these for the upper bounds. Compare modeled motor inputs before the separate expander credit. A 97% motor efficiency remains assumed. Neither source gives synchronized operating loads.

|Train|Calculated MWe|ST02 MWe|Difference, %|B07 rating MWe|Spare MWe|
|---|---:|---:|---:|---:|---:|
|PR|53.052|57|-6.93|65|11.948|
|LR|27.444|32|-14.24|32|4.556|
|SR|47.496|55|-13.64|65|17.504|
|Total|127.992|144|-11.12|162|34.008|

Electrical input of 127.992 MW gives 124.152 MW shaft power. Subtract 0.606 MW of refrigerant expander work for the objective. The 16.008 MW difference to ST02 remains unexplained. Design allowance, efficiency, feed, pressure losses and operating conditions cannot be separated with these data. Keep this discrepancy visible. See power_design.csv for the ten benchmarks.

**Machine sensitivity.** Minimum electrical headroom over the final thermal trials is 1.358 MWe. Peak inlet volumes by train are 30.51, 39.57, 46.99 m³/s. Treating the B07 design inlets of 36, 42 and 42 m³/s as provisional ceilings would pass 29/34 labels at those feeds, or 17 and 33 at −10% and +10%. The assumed SR ceiling is exceeded in five cases. Repeating the three-margin water and thermal checks on a one-percentage-point grid gives the following first passing rates. These are sensitivity results pending speed, head, surge and choke maps.

|Case|Starting feed, %|Passing feed, %|Peak SR inlet at passing feed, m³/s|
|---|---:|---:|---:|
|Flow+|110.0|103.0|41.648|
|F110_W4_T27_C62|110.0|104.0|41.563|
|F110_W4_T33_C62|110.0|104.0|41.563|
|Test7|107.0|103.0|41.806|
|Test8|107.0|104.0|41.895|

## F | R3 inventory dynamics and tuning

A sealed steady loop has no make-up demand. The following tests are conditional on a homogeneous loss of 0.0001 kg/kg PR and a separate hypothesized supply line rated 0–0.15 kg/s. PR circulation is 492.02609 kg/s. Assume an inventory equivalent to 60 s of this flow. The PR charge is 65% C₂ by mass. Track total mass M and component mass Mi using dM/dt = actual make-up − loss and dMi/dt = make-up × supply mass fraction − loss × Mi/M. Match boundary states for the isolated balance. No heat effect or composition feedback into the plant is modeled here.

Feed forward the reference multiplied by the trial ratio. Add PI correction on target minus actual inventory, limit the demand and suspend integration when further action would increase saturation. For the admitted supply, assume a 5 s lag and 1 s delay. A valve demand in kg/s acts on inventory through exp(−θs)/[s(1+τs)]. Combining the full lag and delay for the SIMC approximation gives θeff = 6 s. With τc = θeff and unit integrating gain, Kc = 1/(2θeff) and Ti = 8θeff. For ZN solve atan(ωτ) + ωθ = π/2 on the original lag model. Ku = ω√(1+(ωτ)²) = 1.03192 s⁻¹, Pu = 14.5162 s. PI settings Kc in s⁻¹ and Ti in seconds are SIMC (0.08333, 48.000) and ZN (0.46436, 12.097).

The circulation steps from 100% to 110% at 300 s and to 90% at 1,000 s. Use forward Euler at 0.1 s through 1,800 s. Half-step checks for both PI methods change peak absolute inventory deviation by at most 0.005131 kg. The table reports integrated absolute inventory error, kg·s. Closed holds the supply shut. Ratio uses feedforward alone. The onset test assumes the loss is recognized when it starts.

|Scenario|Closed|Ratio|SIMC PI|ZN PI|
|---|---:|---:|---:|---:|
|sealed|0.000|0.000|0.000|0.000|
|proportional|82090.150|43.929|1.945|8.890|
|constant loss|79703.799|2432.582|8.502|5.335|
|loss onset|55349.245|2082.604|13.689|20.423|
|loss stops|24354.554|57738.398|973.338|535.973|
|wrong grade|82090.150|43.929|1.945|8.890|
|overload|184820.918|102727.966|13242.264|12980.445|

SIMC has lower error for a proportional loss and ZN for a constant loss. No single PI wins all tests. If losses cease at 300 s, the one-sided SIMC loop retains 0.6524 kg excess. At four times nominal withdrawal from 300 to 900 s it reaches 29.067 kg absolute deviation. Changing supply to 90 wt% C₂ at 300 s gives +18.305 kg of ethane drift even when total mass recovers. Do not commission an inventory-only correction without a component balance.

![R3 make-up stress tests](figures/inventory_response.png)

**Review limits.** The steady-state controller equations, separate inventory simulations and earlier low-order flow dynamics do not provide an integrated transient plant model. The two compressor references describe different quantities. Keep the model conditional until machine maps, measured loads, installed valve and exchanger data, process composition, water allocation and make-up routing are available. Parameter counts are grouped register entries. Some sensitivities remain local screens, ranges or algebraic effects rather than independent plant reoptimisations. No guarantee of global optimality is made. Earlier calculations follow for traceability. The applied operating and temperature checks above take precedence where their assumptions differ.


## v0.5 | Operating decision

The nominal six-conductance case delivers 170.473889 kg/s at −155°C and 62 bar absolute using 123.546175 MW net shaft power. The solution depends on the assumed fluid compositions, fixed areas, compressor efficiency and negligible piping losses. Keep both circulating-refrigerant ratios adjustable. Start R3 closed. Treat the three flow commands as engineering proposals, with no claim that the assumed valves have the required installed capacity.

### C11 and F | Three flow ratios

Each controller forms a mass-flow demand from one measured reference times one setpoint. A flow controller acts on one valve. The ratio is feedforward, and the outer temperature and constraint controllers trim its setpoint. Both NG meters measure cold gas after the scrub cut. The equal values here follow from no further withdrawal between L and S.

|Point|Reference kg/s|Single flow valve|Flow kg/s|Mass ratio|Proposed bounds kg/s|
|---|---|---|---|---|---|
|Before L|NG.B 170.47389|FV-L on LR.B|154.27144|0.90495642|100 to 200|
|Before S|NG.L 170.47389|FV-S on SR.L|132.89091|0.77953821|85 to 175|
|Before PR split|PR.0 492.02609|FV-27 on make-up|0|0|0 until loss verified|

See the ratio locations in the v0.6 study.

**R1.** LR cools both NG and the incoming SR. The duty per kilogram of NG changes when the SR rate or inlet enthalpy moves. Trim the ratio to satisfy the L outlet and override at the 2 K L approach. Coordinate suction pressure with this override.

**R2.** SR completes NG subcooling. Trim for −155°C with a minimum-approach and dry-suction override. Use total circulating mass. A single-phase reading on a separated liquid branch would omit vapour. Where a reliable two-phase flow measurement is unavailable, a verified single-phase upstream meter on the same unbranched circuit could measure total SR. Keep the NG reference and controlled valve at the specified location. Confirm transport delay, local flashing and pressure drop before selecting the hardware.

**R3.** Use total PR upstream of the injection as the reference only if the loss scales with circulation. EQ20 Fig. 4-2 associates refrigerant make-up with System 26 and nitrogen removal with System 27. Retain the supervisor's proposed System 27 source as an unverified connection. FV-27 is a study label. If the source is 26, move the supply-side designation and retain the same reference, one valve and tie-in. A fixed flow loss instead requires an inventory trim or a ratio equal to measured loss divided by measured PR flow. Inhibit injection at low reference flow or on an unverified assay.

With one homogeneous withdrawal and a single supply, mass closure requires equal rates and component closure requires matching mass fractions. For the trial loss of 0.0001 kg per kg circulated, nominal make-up is 0.049203 kg/s. A 90 wt% ethane source replacing a homogeneous 65 wt% ethane loss adds 44.282 kg/h of ethane and loses the same propane mass. The trial 90 and 40 wt% grades can be blended externally with a rich-grade mass fraction of 0.500. The valve would receive a single matched grade. A methane or nitrogen end member adds 177.129 kg/h of foreign material, so any mixture of just those two components fails for a homogeneous PR bleed. These are illustrative end members. No actual System 27 assay is assigned. Different make-up and removal enthalpies would add ṁ(h_in−h_out) to the PR energy balance. Only a matched state is energy-neutral.

For the sealed design the zero hold has zero incremental cost by equality. Once a positive loss exists, zero replacement has no steady state. Never assign zero economic loss to a failed inventory balance. See results/makeup_routes.json, results/utility_tests.json and the matched-loss alternatives below. The separate results/ratio_actions.csv shows reference, valve, bounds, margin, individual holds and paired holds across ten dispatches.

|Case|R1|R2|Hold R1 kW|Hold R2 kW|Hold both kW|L gap holding both K|
|---|---|---|---|---|---|---|
|nominal|0.9049564|0.7795382|0.00000|0.00000|0.00000|2.00000|
|Flow-|0.9052799|0.7792889|Rejected|0.14899|Rejected|1.86449|
|Sea-|0.9049655|0.7795573|0.00133|0.00133|0.00133|2.00000|
|Sea+ limited|0.9055514|0.7802040|3.57368|0.93997|Rejected|1.91423|
|C2-|0.9083512|0.7846138|Rejected|Rejected|Rejected|1.69603|
|Flow+|0.9048100|0.7801683|0.06288|1.09641|1.47553|2.13639|
|C2+|0.9020901|0.7754716|4.48818|23.42995|23.77135|2.43408|
|FeedT-|0.9049564|0.7795382|0.00000|0.00000|0.00000|2.00000|
|FeedT+|0.9049564|0.7795382|0.00000|0.00000|0.00000|2.00000|
|Water4|0.9049593|0.7795444|0.00025|0.00025|0.00025|2.00000|

### Joint disturbances and controller coverage

Apply all combinations of 90% and 110% feed, 27 and 33°C inlet gas, 4 and 9°C seawater and 5.2 and 6.2 mol% ethane with methane compensating. The water range is sourced. The gas extremes are stress scenarios. 8 of 16 requests passed at the original rate. Of the remainder, 4 passed after C1 limiting alone and 4 needed a separate recovery search. Cases with different requested feeds may reach the same reduced rate. The counts describe requests, not independent samples or probabilities.

At full C1 area and water capacity solve the feed limit with a bracketed root, tolerance 10⁻¹⁰ in feed fraction. Apply a 0.99999 numerical factor to that cap only. Use the same fixed-UA IPOPT and SLSQP equations as in the operating study. Alternate start, EOS correction at SLSQP ftol 3×10⁻⁸ and a 384-interval check follow the thermal solve. For a failed dispatch, maximise a common approach slack with all six UA equalities and all dry and motor inequalities. SLSQP uses up to 90 iterations and ftol 10⁻⁸ per pass. Infeasible searches are recorded, including numerical trial iterates. Only positive checked gaps qualify for operation. If needed, decrease the feed by one percentage point of nominal per trial. The first accepted sample is a feasible fallback. This grid does not locate a global capacity maximum.

With both ratios fixed, 8 of 16 final points passed. Their worst loss was 68.504 kW. With the local pressure law and free ratio trims, all 16 passed with worst loss 0.822 kW. This last comparison allows the other coordinates to reoptimise and is an optimistic steady-state test of the pressure schedule. It does not establish closed-loop robustness. The joint R2 and pressure law was also checked at the 12 points that passed before the separate scan. It passed 7. See results/joint_cases.json and results/recovery_cases.json. Signed sub-watt differences in the tables reflect solver precision.

![Joint disturbances and accepted operation](figures/combined_controls.png)

|Request %|Sea °C|Gas °C|C2 mol%|Accepted %|Reason|Net MW|R1|R2|Both fixed kW|Pressure law kW|
|---|---|---|---|---|---|---|---|---|---|---|
|90|4|27|5.2|90.0000|Requested|108.067|0.908939|0.784918|Rejected|0.0289|
|90|4|27|6.2|90.0000|Requested|107.138|0.901542|0.774385|44.020|0.8225|
|90|4|33|5.2|90.0000|Requested|108.067|0.908939|0.784918|Rejected|0.0289|
|90|4|33|6.2|90.0000|Requested|107.138|0.901542|0.774385|44.020|0.8225|
|90|9|27|5.2|90.0000|Requested|110.943|0.908815|0.784656|Rejected|0.0000|
|90|9|27|6.2|90.0000|Requested|109.943|0.901250|0.773768|64.193|0.0000|
|90|9|33|5.2|87.9424|C1 limit|107.886|0.909344|0.785579|Rejected|0.0000|
|90|9|33|6.2|87.9023|C1 limit|106.814|0.901237|0.773550|68.504|0.0000|
|110|4|27|5.2|105.0000|Feed scan|131.209|0.907871|0.784071|Rejected|0.4718|
|110|4|27|6.2|110.0000|Requested|137.697|0.902309|0.775553|53.230|0.0063|
|110|4|33|5.2|105.0000|Feed scan|131.209|0.907871|0.784071|Rejected|0.4718|
|110|4|33|6.2|110.0000|Requested|137.697|0.902309|0.775553|53.230|0.0063|
|110|9|27|5.2|96.4196|Feed scan|120.914|0.908704|0.785021|Rejected|0.3730|
|110|9|27|6.2|98.3636|Feed scan|122.766|0.901325|0.774701|43.852|0.0000|
|110|9|33|5.2|87.9424|C1 limit|107.886|0.909344|0.785579|Rejected|0.0000|
|110|9|33|6.2|87.9023|C1 limit|106.814|0.901237|0.773550|68.504|0.0000|

In the two 110% feed, 4°C water, lean-gas cases the best gap found on the fixed-area screen was 1.629 K. Both passed at 105%. At 9°C with 27°C feed, C1 limiting alone left PR aftercooler area demands above the modelled availability. See recovery_cases.json for the independent adjustable-water check. Retain a throughput override when water or installed area binds.

## D | Independent closure and machine review

Read each stream's mass rate, mole fractions and specific enthalpy. Recompute component rates from ṁxᵢ/(x·M) in mol/s, energy flow from ṁh/1000 in MW and each residual as incoming minus outgoing plus shaft work received minus heat rejected. Independently rebuild the full boundary from NG.in, NG.S, NG.NGL, the net work and all external heat flows, including the equivalent scrub transfer. All equipment, boundary and mixer rows are listed individually in results/balance_recheck.csv. The internal records total 32 per case. The independent sum agreed with the external calculation within 10⁻⁸ in the displayed units. The maxima below span ten cases. See results/integrity.json for each loop.

|Recalculation|Mass kg/s|Largest component mol/s|Energy MW|
|---|---|---|---|
|Across 320 unit rows|1.921e-11|4.165e-10|2.356e-08|
|Across ten overall balances|0.000e+00|3.638e-12|9.493e-11|

The B07 driver ratings are electrical. Divide simulated shaft demand by the assumed motor efficiency 0.97 before the comparison. Use the initial PR low-stage suction for the volume comparison and keep the side stream separate. No compressor operating envelope was available.

|Train|Gross shaft MW|Motor MWe|Rating MWe|Nominal spare MWe|Inlet m³/s|B07 design m³/s|Maximum in ten cases m³/s|
|---|---|---|---|---|---|---|---|
|PR|51.460|53.052|65|11.948|26.892|36.0|30.554|
|LR|26.620|27.444|32|4.556|35.063|42.0|39.653|
|SR|46.072|47.496|65|17.504|39.520|42.0|46.620|

Gross shaft demand is 124.152 MW. Subtract 0.606 MW for the SR expander to get net shaft power. The motors draw 127.992 MWe in total. The KU estimate is approximately 150 MW for compressor drive. On the shaft and electrical interpretations the differences are -17.23% and -14.67% respectively. Neither the KU load nor the B07 ratings provide a metered value for this exact dispatch. The SR volume at 110% feed exceeds the published design point. Driver margin alone cannot establish surge, speed or choke margin. results/compressors.csv records all 30 comparisons.

Net shaft energy is 201.312 kWh/t at this boundary. Gross electrical energy is 208.556 kWh/t. LI reports a 243 kWh/t LNG benchmark on a different production basis. No power or efficiency has been adjusted to match it. At 8760 hours the high-pressure stream is 5.37606456 Mt. Let A be annual availability and Y the retained mass fraction after all downstream removals. The comparable exported mass is the calculated high-pressure rate times A×Y. The numbers below are equivalent fractions, with no assertion of realised uptime or yield.

|Published basis|Mt/y|Required A × Y or upper bound|Equivalent hours at Y=1|
|---|---|---|---|
|LI historical capacity|4.3|0.799842|7006.61|
|EQ20 design|4.6|0.855644|7495.45|
|P26 production and export scope|4.9|0.911447|7984.28|

## C1 and C6 | Water budget and summer limit

P26 limits cooling-water discharge from the facility to 51,000 m³/h and the rise to 10 K. Treat the five services as sharing an inlet temperature. For a local screen, constrain each rise to 10 K. For a mixed-header sensitivity, first find each minimum permitted by 2 K gaps, installed UA, available flow and area fraction. Enforce a common minimum total of 25 times total duty in MW, in kg/s. Allocate extra water to C6 before C1 within flow limits and recompute all area fractions. This reaches the mass-flow lower bound when the resulting allocation passes. Local outlet temperatures can be much higher, so do not implement the pooled allocation without verifying piping, mixing and service limits.

For this comparison water heat capacity remains 4 kJ/(kg K). Compute the mixed return by adding heat to the total flow. Convert to m³/h at that return temperature with GSW density. The remainder is the maximum external flow that can be accommodated by the volume test alone, assuming the same mixed density. Check external thermal loads independently. The old ceiling of 16°C permits 12 K rise at 4°C inlet and 13 K at 3°C in these schedules. Replace it with feedforward from estimated heat duty, trimmed by measured rise and the gap and UA selectors. Water temperature is a disturbance throughout.

![Cooling water](figures/site_water.png)

ST19 reports a historical annual volume equivalent to 42,675.0 m³/h averaged over all 8760 hours. This includes shared loads and a different period. Subtracting it from the current permit and allocating the remainder to System 25 would double count an unknown portion of demand.

|Case|Duty MW|Scheduled m³/h|Local m³/h|Local remainder m³/h|Pooled m³/h|Pooled highest local K|TEOS local m³/h|
|---|---|---|---|---|---|---|---|
|nominal|254.054|36662.3|22303.2|28696.8|22303.2|21.04|22333.1|
|Flow-|225.944|32600.6|19835.4|31164.6|19835.4|27.99|19862.0|
|Sea-|252.633|36435.8|22164.6|28835.4|22164.6|21.09|22202.6|
|Sea+ limited|238.306|37944.3|30115.6|20884.4|28080.8|25.44|Rejected|
|C2-|254.944|36792.5|22381.3|28618.7|22381.3|20.54|22411.3|
|Flow+|283.186|41110.4|25757.4|25242.6|25073.7|12.99|25799.0|
|C2+|253.375|36562.9|22243.6|28756.4|22243.6|21.45|22273.4|
|FeedT-|252.703|36543.7|22184.6|28815.4|22184.6|21.04|22214.3|
|FeedT+|255.401|36872.6|22513.5|28486.5|22421.4|21.04|22544.0|
|Water4|253.084|36507.6|22208.6|28791.4|22208.6|21.07|22244.0|

**Independent property check.** Approximate absolute salinity by reference salinity 34.421551 g/kg derived from ST19 local salinity 34.26. The reporting basis is zero dbar sea pressure, relative to standard atmospheric pressure. These choices are uncertain. For each water node solve h(T)−h(Tin)=10⁶Q/W using TEOS-10, with heat capacity as the Newton derivative. Require convergence within 2×10⁻⁶ J/kg. Recheck every temperature gap and all UA fractions. The GSW test cases are in results/site_water.json. Sensitivities vary salinity by 10% and pressure to 30 and 35 dbar independently. The detailed table is results/water_budget.csv.

Nominal mean heat capacity over the 10 K interval is 3994.653 J/(kg K). Reusing the simple minimum-water rates gives a rise of 10.01338 K. The recalculated local minimum is 22,333.1 m³/h. A control target exactly on the limit leaves no allowance for sensing or model error. Use the 9 K trial to evaluate a margin.

The original 9°C summer point at 93.682960% feed needs 0.88007365 MW/K at the water maximum under TEOS-10. It exceeds 0.88 MW/K. At the same 12°C gas target the recalculated C1 threshold is 93.675520%. The verified trial at 93.674584% uses 116.029107 MW and 30,137.3 m³/h. The hot-side operating replay and its replacement water allocations are in results/summer_water.json. This property check does not include external users or establish facility compliance.

## B | GERG-2008 test at the two ratio valves

Use the nominal LR and SR mole fractions in the calculated ledger. CoolProp's dedicated GERG2008 backend takes temperature and pressure at each stream. Check phase splitting, equilibrium composition closure, molar vapour fraction, density and enthalpy differences around each circuit. Compare enthalpy differences only, to remove arbitrary reference offsets. No GERG output is used to fit the plant. These are predictions from two models. The validity of each ternary mixture still needs independent measurements.

|Binary|Pressure tests|AARD %|How selected|
|---|---|---|---|
|Nitrogen-Methane|11|1.442|Held out from binary fit|
|Methane-Ethane|5|1.270|Held out from binary fit|
|Methane-Propane|23|1.006|M15 independent, zero interaction|

Sample sizes and temperatures differ. Retain the N74 and V07 fits without plant tuning. Ethane–propane is held at zero by assumption. Nitrogen–propane is unverified and absent as a pair in all refrigerants. The ±0.05 test changes shaft demand by -0.290 and +0.250 kW through the NG path.

The 18 completed temperature-pressure comparisons give a mean absolute relative density difference of 3.811%. Both models predict two phases at 4 states. They disagree on splitting at 1 state. A blank quality means no two-phase split. In a homogeneous state the PR root label is a density convention and does not define a vapour quality.

|Stream|°C|bar abs|PR β|GERG β|GERG state|PR density difference %|
|---|---|---|---|---|---|---|
|LR.0|12.000|20.00000|—|—|gas|1.473|
|LR.A|-21.000|20.00000|0.112486|0.119281|twophase|5.386|
|LR.B|-53.000|20.00000|—|—|liquid|7.471|
|L.HP|-80.000|20.00000|—|—|liquid|8.589|
|L.LP|-89.304|2.59461|0.075626|0.076770|twophase|2.289|
|L.ret|-55.000|2.59461|—|—|gas|-0.063|
|LR.H|62.509|20.00000|—|—|gas|1.429|
|SR.0|12.000|44.01325|—|—|gas|2.262|
|SR.A|-21.000|44.01325|—|—|gas|2.708|
|SR.B|-53.000|44.01325|0.661951|0.649703|twophase|2.157|
|SR.L|-80.000|44.01325|0.023163|—|liquid|-1.896|
|S.HP|-155.000|44.01325|—|—|liquid|11.129|
|S.exp|-155.182|10.00000|—|—|liquid|11.131|
|S.LP|-159.817|2.48537|0.052640|0.055585|twophase|6.380|
|S.ret|-82.425|2.48537|—|—|gas|0.168|
|SR.M|74.529|25.23773|—|—|gas|0.951|
|SR.I|12.000|25.23773|—|—|gas|1.443|
|SR.H|56.465|44.01325|—|—|gas|1.669|

At SR.L the PR split onset at fixed pressure is about -80.9175°C. GERG's direct bubble result is -79.6935°C, consistent within 0.001 K with the transition found by repeated PT flashes. The temperature used for FV-S is −80°C. Under PR, the missing vapour in a liquid-only meter would equal 2.8828 kg/s or 2.1693% of total SR. It would display 0.762628 instead of 0.779538. This hypothetical measurement error is conditional on the PR split. The GERG case has no such missing vapour there. Avoid using a phase-specific measurement for total mass.

![SR bubble](figures/valve_phase.png)

The displayed PT grid is diagnostic. Results and quality conventions are in results/gerg_compare.json, results/flash_comparison.csv and results/valve_phase.json. Small pressure losses can shift the local phase. Check the actual meter and valve pressure before applying a flow coefficient.

### What remains conditional

The shared-water flow, gas composition range, reference operating data, refrigerant inventories and losses, compressor maps, valve ranges, heat transfer, line losses and dynamics still require plant evidence. The results are a reproducible capstone study. They cannot establish plant-wide compliance, a global optimum or safe equipment settings. Later sections retain earlier calculations for comparison. The water property alternative and operating screens here take precedence where they differ.

## v0.4 | Results that change the engineering assessment

The frozen six-conductance problem still gives 123.546175 MW at the high-pressure outlet. A sensitivity with 1% pressure losses in each inlet and discharge line adds 2.2282 MW at unchanged flows. This exceeds the saving obtained by optimising the evaporation pressures. Treat the resulting work as conditional until section pressures are known.

The density check identifies two distinct limitations. The cubic predicts excessive cryogenic methane density even in the pure fluid. A pure-fluid volume correction reduces the mean absolute error of the 18 T18 ternary observations from 18.464% to 7.081%. The second reference model also differs materially from these observations. Retain the original power model and keep the correction separate for research. The unmodified stream CSV remains traceable to its original flash.

The six individual branch studies returned 52 accepted outcomes in 60 local measurement-combination tests and 37 in 60 fixed-rate tests. Neither policy can be applied unconditionally. The joint controller still needs constraint overrides. All tests, including rejections, are reported below.

### B | Independent property checks

Read data/densities.csv with sources.md. There are 436 rows including the original 18 T18 ternary rows. The other 418 are additional density observations, including repeated experiments. Count them separately from the binary pressure comparisons. Only the reported phase and its composition are tested. Pressure comes from the matching source row. Convert kPa to bar absolute by dividing by 100. Compute M = ΣxᵢMᵢ. For amount density use ρ = Mρₙ. Multiply the reported uncertainty by M on that basis.

The original PR76 calculation uses the dense root for the reported liquid and the upper root for the reported gas. k0 sets every interaction to zero for comparison. HEOS is the CoolProp multi-fluid reference calculation with the stated phase imposed. Accept only roots that reproduce pressure within max(0.1 Pa, 10⁻⁷ times pressure) and have positive isothermal pressure slope. The two T18-2 reference states failed this check. A selected root alone does not establish global phase stability.

The liquid correction is a test based on molar volume. At T and P choose pᵢ = max(P, pᵢ,sat(T)). For every component with positive mole fraction calculate the pure liquid residual vᵢ,HEOS(T,pᵢ) − vᵢ,PR(T,pᵢ). Add the mole-fraction-weighted sum to the mixture PR molar volume and obtain ρ = M/v. Use the test only when every component admits a subcritical anchor. No mixture data were fitted. Pure D16 results inherit the HEOS reference, which means that agreement of the two methods there is expected. This is an external volume estimate. A full change of thermodynamic potential would require consistent departure and phase equations.

Each entry gives mean absolute relative density error in percent, followed by the number evaluated. The last column gives the number of unmodified PR predictions inside the reported density uncertainty. These counts exclude input uncertainty. A dash means unavailable. Compare methods over the same rows using the common-subset record in density_review.json.

|Source set|Rows|PR76|k0|HEOS|Volume test|PR inside U95|
|---|---|---|---|---|---|---|
|T18-1|18|18.464% (18)|18.681% (18)|6.583% (18)|7.081% (18)|2|
|T18-2|2|6.947% (2)|6.968% (2)|—|0.762% (2)|0|
|T18-3|1|22.116% (1)|22.263% (1)|7.880% (1)|8.346% (1)|0|
|V07-3|19|25.825% (19)|22.868% (19)|27.926% (19)|—|0|
|V07-7|14|11.471% (14)|12.506% (14)|5.776% (14)|—|0|
|V07-11|15|5.187% (15)|5.536% (15)|0.877% (15)|1.481% (5)|5|
|D16-1|16|12.062% (16)|12.062% (16)|0.007% (16)|0.007% (16)|0|
|P16-2|13|0.523% (13)|0.523% (13)|0.643% (13)|—|5|
|P16-3|338|0.411% (338)|0.411% (338)|0.463% (338)|—|55|

![Density verification](figures/density_review.png)

Only 7 of the 18 corrected T18 ternary predictions fall within the compiler's reported density uncertainties. The largest corrected absolute discrepancy is 18.58%. Keep this error visible. T18 temperatures are colder than the nominal LNG and SR streams.

V07 sets 3 and 7 warrant a check of the original units. Divide each reported mass density by the HEOS molar density at the associated state. The resulting apparent molar masses average 27.604 and 28.157 g/mol. Nitrogen is 28.01348 g/mol. This pattern motivates inspecting the original conversion. It does not demonstrate a source error. The HEOS phase calculation itself can be inaccurate. The sensitivity in review4.json is a dimensional diagnostic only. No source value has been replaced.

### B | Propane interactions

Compare zero-interaction PR bubble pressure against HEOS at 20 selected liquid compositions and temperatures per pair. Ethane fractions use 0.1, 0.3, 0.5, the plant scenario PR ethane fraction and 0.9 at 220, 240, 260 and 285.15 K. Nitrogen uses 0.005, 0.01, 0.025, 0.05 and 0.10 at 180, 200, 220 and 250 K. Propane supplies the balance. Use equality of component fugacities and reject trivial roots. This compares models only.

|Pair|Solved|Mean absolute pressure error %|Maximum %|Mean absolute vapour mole-fraction difference|
|---|---|---|---|---|
|C2_C3|20|1.351|2.944|0.003430|
|N2_C3|20|35.265|48.219|0.027881|

### D | Consequence for nominal liquid volume

Hold composition, pressure, temperature and mass flow fixed. Each method gives V̇ = ṁ/ρ. Check the imposed liquid density against a separate unforced PT calculation. These agree within 10⁻⁵ relative at 80 out of 80 selected states across the ten operating cases. Agreement between two calls to one property package is a consistency check. No plant flow measurement was supplied.

|Stream|PR m³/s|HEOS m³/s|Volume test m³/s|PR vs HEOS %|Volume test vs HEOS %|
|---|---|---|---|---|---|
|NG.S|0.336212|0.376741|0.375804|-10.758|-0.249|
|S.HP|0.234016|0.260114|0.258388|-10.033|-0.663|
|S.exp|0.235201|0.261443|0.258560|-10.037|-1.103|
|PR.0|1.143281|1.155402|1.129710|-1.049|-2.224|
|LR.B|0.295328|0.317360|—|-6.942|—|
|L.HP|0.271102|0.294380|—|-7.907|—|
|ANG.HP|0.103339|0.109397|0.109231|-5.538|-0.152|
|BNG.HP|0.083207|0.089512|0.089652|-7.044|0.156|

![Volume comparison](figures/volumes.png)

The volume test improves the LNG and SR cold-end estimates relative to HEOS but worsens PR.0. No correction is used for LR.B or L.HP because a present species is supercritical at the requested temperature. Hydraulic and inventory calculations would require additional independent validation.

### E | Absolute interaction sensitivities

A percentage of zero gives no perturbation. Apply an absolute variation to one symmetric propane pair at a time. Rebuild property maps and dew-point caches. Start IPOPT and SLSQP at nominal, correct the best converged trial on the direct equations and check the complete stream ledger and refined thermal constraints. The original matrix and nominal calculation are checked again after the trials. A failed trial establishes no shift in the optimum. These are stress tests of assumed parameters.

|Pair and k change|Accepted|ΔMW|R1|R2|Rejection|
|---|---|---|---|---|---|
|Nitrogen-Propane -0.05|yes|-0.000290|0.904961|0.779462||
|Nitrogen-Propane 0.05|yes|0.000250|0.904942|0.779594||
|Ethane-Propane -0.05|no|—|—|—|ValueError PT equilibrium did not converge|
|Ethane-Propane -0.01|yes|0.286196|0.908150|0.782330||
|Ethane-Propane 0.01|yes|-0.253715|0.905984|0.779654||
|Ethane-Propane 0.05|no|—|—|—|Positive directional derivative for linesearch, Maximum_Iterations_Exceeded|
|Methane-Propane -0.05|yes|0.057417|0.907395|0.779501||
|Methane-Propane 0.05|yes|0.077651|0.904568|0.781935||

The nitrogen–propane binary discrepancy was large, but the selected small propane and nitrogen fractions coexist only in the gas circuit in this design. Perturbing that pair had little effect on calculated power. Ethane–propane affects the main PR circuit directly. Both ±0.05 searches failed. The narrower ±0.01 trials quantify the local sensitivity without justifying a new fit.

### E | Compressor line-loss sensitivity

At each of five compressor sections an isenthalpic suction line delivers (1−f) times the upstream absolute pressure. To leave the downstream header unchanged the compressor discharges at header pressure divided by (1−f). The discharge line returns to header pressure at constant enthalpy. Recalculate all section inlet states, the PR side-stream enthalpy mix, compressor work, temperatures, motor margins and four 96-interval cooling services. The heat increase must equal the increase in shaft work. This represents piping pressure loss at a fixed thermal operating point. It omits gas-path and distributed exchanger pressure losses.

The first water policy preserves the 6 K water rise. The second holds process outlet temperatures but chooses the lowest water flow that meets the 10 K individual rise criterion, available UA, water rate and 2 K gap. The last columns describe a separate bounded optimisation of SR interstage pressure alone, from 12 to 26 bar absolute, including both endpoints and the original pressure. The scalar tolerance is 10⁻⁷ bar. Each selected pressure is replayed with the direct compressor and water equations. The power saving is relative to the original interstage pressure at the same loss. A rejected reference case cannot be interpreted as an achievable saving.

|Case|f %|MW|ΔMW|6 K|Variable water|Best split bar(a)|ΔkW saved|Split 6 K|Split variable water|
|---|---|---|---|---|---|---|---|---|---|
|nominal|0.0|123.5462|0.0000|yes|yes|25.2378|0.000|yes|yes|
|nominal|0.5|124.6562|1.1100|yes|yes|25.2787|0.014|yes|yes|
|nominal|1.0|125.7744|2.2282|yes|yes|25.3200|0.056|yes|yes|
|nominal|2.0|128.0359|4.4897|yes|yes|25.4034|0.227|yes|yes|
|Flow-|0.0|108.4864|0.0000|yes|yes|25.9344|0.000|yes|yes|
|Flow-|0.5|109.4787|0.9923|yes|yes|25.9773|0.013|yes|yes|
|Flow-|1.0|110.4784|1.9919|yes|yes|26.0000|0.050|yes|yes|
|Flow-|2.0|112.5001|4.0136|yes|yes|26.0000|0.131|yes|yes|
|Flow+|0.0|139.6270|0.0000|yes|yes|24.5616|0.000|yes|yes|
|Flow+|0.5|140.8566|1.2296|yes|yes|24.6007|0.015|yes|yes|
|Flow+|1.0|142.0953|2.4683|no|yes|24.6401|0.059|yes|yes|
|Flow+|2.0|144.6004|4.9734|no|yes|24.7198|0.239|no|yes|
|Sea+ limited|0.0|116.0420|0.0000|yes|yes|26.0000|0.000|yes|yes|
|Sea+ limited|0.5|117.0965|1.0546|yes|yes|26.0000|0.000|yes|yes|
|Sea+ limited|1.0|118.1589|2.1170|yes|yes|26.0000|0.000|yes|yes|
|Sea+ limited|2.0|120.3073|4.2654|yes|yes|26.0000|0.000|yes|yes|

At 110% feed and 1% line loss, the fixed-rise SR high-stage cooler exceeds its assumed water capacity by 0.475 kg/s. With adjustable area, this service needs 401.884 kg/s at 16.00°C outlet and 99.904% of the available conductance. At 2% loss, optimising split pressure alone still leaves a fixed-rise violation. The variable water policy passes the assumed individual limits. External water demand at the common header can change that conclusion.

### F | One branch at a time

Test the six mass rates independently as candidate measurements. This exercise adds no ratio-control locations. For a fixed-rate test, hold one measured branch at its absolute nominal kg/s. For the second test, use the same four dimensionless disturbances d as the plantwide study. From eight symmetric optimisation probes obtain the six rows of D = ∂m*/∂d in kg/s per unit disturbance. For deviations y = [Δm, d] the measurement combination H = [I₆, −D] cancels F = [D above I₄]. Apply **one row at a time** and allow the other controls to reoptimise. These are best-case conditional losses with accurate measurements. The six rows cannot all be fixed independently at once.

For each held mass, solve the original bounded equations using SLSQP, try IPOPT if necessary and correct and replay the candidate. The 384-interval check and water and motor limits still apply. Exact matches to an accepted operating case reuse its ledger. A failed search does not assign a cost or prove physical infeasibility. The thermal cases and local disturbance scales are defined in the operating study below.

|Branch|D feed|D feed T|D seawater|D ethane|Fixed passed / 10|Fixed worst kW|Hy passed / 10|Hy worst kW|
|---|---|---|---|---|---|---|---|---|
|ANG|5.506265|0.000000|1.862770|0.095439|5|792.025|9|23.860|
|AMR|16.339132|0.000000|27.545882|-2.708974|7|886.722|9|841.662|
|BNG|3.485518|0.000000|0.013921|2.135081|6|101.690|6|84.520|
|BMR|11.616279|0.000000|-0.021669|-0.378576|7|218.503|10|247.251|
|L|15.224009|0.000000|-0.015651|-0.423627|6|4.488|9|11.810|
|S|13.019786|0.000000|-0.033054|-0.474183|6|23.430|9|12.936|

![Conditional hold tests](figures/branch_holds.png)

Compare maxima only over accepted cases and inspect the per-case chart before comparing different accepted subsets. The linear law increases coverage, but a single BMR law covering every test still incurs substantial loss. Keep the active dry-return controls and thermal overrides. A fixed absolute flow is distinct from a fixed ratio under a feed disturbance.

### F | Flow measurement bias

Assume the reference meter is exact and only one refrigerant flow reading has a fractional bias e. The measured rate equals (1+e) times the actual flow. With its nominal setpoint held, the true rate is m₀/(1+e). Optimise all remaining variables at nominal conditions. These are engineering probes. They do not imply that any installed meter has the stated error.

|Meter|Bias %|Actual kg/s|Accepted|Loss kW|
|---|---|---|---|---|
|L|-0.5|155.04667|yes|18.5510|
|L|-0.1|154.42587|yes|1.5109|
|L|0.1|154.11732|no|—|
|L|0.5|153.50392|no|—|
|S|-0.5|133.55870|yes|30.5883|
|S|-0.1|133.02393|yes|1.4617|
|S|0.1|132.75815|yes|1.5291|
|S|0.5|132.22976|no|—|

The positive and negative biases have different consequences at an active approach. Retain the limiting temperature measurement as an independent override. The next verification needs simultaneous meter errors, realistic noise, valve authority and dynamic limit tests. The complete held-flow results are in results/branch_holds.json and the paired trial export is results/branch_holds.csv.

## Operating study and original design basis

The following study retains the reference zero-loss solution. The additional diagnostics above supersede earlier statements that the propane pairs, branch holds and nonzero line losses were completely untested. Absolute effects outside the stated trials and the physical plant limits remain open.

## Operating decision

At 170.473889 kg/s of high-pressure product, the best nominal solution found uses **123.546175 MW** net shaft power. The four evaporation pressures and SR split pressure now vary together while six individual cryogenic conductances remain fixed. Relative to the pressure-only reference of 123.667234 MW the reduction is 121.059 kW. The historical 123.335609 MW result permits exchanger redesign. The pressure-only reference, thermal redesign and original site estimates are different problems.

Use R1 = 0.9049564 and R2 = 0.7795382 kg/kg as feedforward starting values with thermal trims. A permanent fixed pair fails the low-ethane test. The nominal 2 K minimum has no disturbance reserve. The calculated third ratio is zero in a sealed loop. A nonzero alternative is assessed separately below. These results are conditional on the assumed hardware, pressures and inventory.

Read [the baseline design and equations](BASE_v02.md) together with this update. The compact audit tables are [streams](results/nominal_streams.csv), [unit balances](results/nominal_units.csv) and [operating cases](results/dispatch_table.csv). The final dispatch ledger is in reviewed.json. Blank losses mean no accepted result. Earlier JSON files preserve intermediate solvers for review.

## A–B | What the additional evidence changes

B19 is a generic design study. Its temperature and superheat limits are useful stress criteria. Applying the 3 K approach and 10 K suction-superheat screen to this nominal solution would fail both. Actual mixed PR low-stage suction has 2.2002 K of calculated superheat. Changing those constraints requires reoptimisation. The 4–9°C seawater evidence in TU15 motivates Water4. Sea− retains 3°C for the earlier SW comparison. AR18 and AR25 confirm permit identifiers only. The R11 author copy omits its LNG paper. E06 puts raw feed at 227.39 kg/s and final LNG at 151.17 kg/s. Both lie outside these battery limits. See [evidence register](sources.md).

No new experimental rows entered the fit. T18 supplies liquid composition, so use the dense Peng–Robinson root at that composition and compare its mass density, ρ = PM/(ZRT). Check Z by separately solving the cubic using polynomial roots. B12 and M15 pressure estimates use the liquid-phase equilibrium calculation in calibrate.py. Solve pure endpoints by equality of pure-component fugacities. All numbers below are average or maximum absolute relative errors in percent.

|Dataset|Quantity|Rows solved / total|Mean absolute %|Maximum %|
|---|---|---|---|---|
|B12|C₁/C₂ pressure including pure endpoints|68 / 68|1.9228|12.1788|
|M15|C₁/C₃ pressure|23 / 23|1.0057|2.3017|
|T18|C₁/C₂/N₂ liquid density|18 / 18|18.4639|31.7960|

B12 mixed rows alone give 2.1017%. The unmodified methane–propane pair is adequate for a preliminary pressure screen in the sampled range. This does not validate ethane–propane or nitrogen–propane. T18 is colder than normal SR operation. Two compositions give a split if treated as total feed. The maximum difference between two cubic root algorithms on the specified liquid is 2.46e-16 in Z or less. The observed density mismatch remains material for inventory and volumetric sizing. A compressed-liquid correction would need new validation. The published receiver pressure still cannot serve as a single evaporation pressure for the adopted thermal targets.

## C–D | Connected operation

The source-based plant description, external scrub proxy, cooler duty equation, phase methods, compressor, expander and drum equations remain as given in BASE_v02.md. Every internal state is keyed once. The export is taken upstream of product expansion, end flash and nitrogen rejection. JT valves conserve specific enthalpy. The turbine recovers 0.60601 MW. Plant work excludes seawater pumping, external equipment and generation. Per-tonne work here is 201.3117 kWh/t at the high-pressure boundary. Electrical demand of the PR, LR and SR trains is 53.0517 / 27.4437 / 47.4965 MWe compared with the B07 ratings of 65 / 32 / 65. Motor limits alone cannot qualify machine operation.

For a branch with external duty Q and mass rate m, the first law gives hᵣ = hHP,in − wexp + Q/m. Fixed high-side terminal temperatures define hot enthalpy profiles in advance. At each coordinate add the external heat accumulated from the cold end per kg to the high-pressure enthalpy at that node, less recovered work. Invert at evaporation pressure to get the local cold temperature. Shared PR pressures constrain both parallel bundles. Conserve enthalpy at their return mixers. Integrate dQ/ΔT on 96 intervals with a logarithmic mean per segment. Recheck the optimum on 384 intervals and held cases on 192. The six active UA equalities use the original design grid, so the finer-grid change is discretisation uncertainty.

|Bundle|kg/s|mol/s|Return °C|UA MW/K|Fine gap K|Heat fraction from cold end|Superheat K|
|---|---|---|---|---|---|---|---|
|ANG|53.33010|1576.12936|-8.80860|1.63389|5.80853|0.00000|2.00000|
|AMR|275.29688|8136.18323|-6.78256|10.28687|5.80853|0.00000|4.02604|
|BNG|47.68514|1409.29677|-35.33388|3.35439|2.94120|0.00000|2.68559|
|BMR|115.71397|3419.83569|-36.01946|5.71715|2.94120|0.00000|2.00000|
|L|154.27144|5273.25715|-55.00000|13.55942|2.00000|1.00000|10.48873|
|S|132.89091|6383.95419|-82.42470|8.35870|2.42470|1.00000|13.23235|

|Balance|Mass kg/s|Energy MW|
|---|---|---|
|PR|-5.684e-14|2.240e-08|
|LR|0.000e+00|-3.667e-11|
|SR|0.000e+00|1.510e-10|
|NG|0.000e+00|0.000e+00|
|Overall|0.000e+00|-9.147e-11|

The largest absolute unit component error is 7.094e-11 mol/s and largest unit energy error 1.632e-08 MW. The six recovered UA values differ from design by at most 2.324e-09 MW/K on the design mesh. The largest change upon refinement is 0.001517 MW/K. [Initial equipment responses, maps and 12-step rationale](BASE_v02.md) remain the underlying design record.

### C1 and C6 | Water allocation

C1 uses 384 enthalpy intervals at 12°C gas delivery. At full feed, 9°C seawater exceeds C1 capacity. At 0.93682960 times nominal feed the connected system passes the constant-cp water check only. The operating case uses a 6 K water rise in C6 and a fixed process outlet at sea temperature plus 6 K. Size four available UA and water-flow ceilings at 120% of the nominal pressure-only study's demands. Treat active area as continuously adjustable. Verify by changing process outlet temperature until UA closes at the computed water rate. Keep seawater inlet temperature exogenous. The following alternative minimises total water at fixed process duties. For each service, find the lowest flow that respects outlet cap, local 2 K approach and available conductance. This is a monotone scalar problem, independently separable only under the assumed absence of a binding common header. It has no effect on shaft work at these fixed process temperatures. A total-pumping objective would need pump curves.

|Nominal service|Scheduled water kg/s|UA used / available MW/K|Outlet closure K|Water at 9 / 10 / 11 K rise caps, kg/s|
|---|---|---|---|---|
|C6 PR.H|8265.974|13.593 / 16.262|-7.00e-13|5510.65 / 4959.58 / 4508.71|
|C6 LR.H|673.831|0.773 / 0.924|3.73e-14|449.22 / 404.30 / 367.54|
|C6 SR.M|739.131|0.730 / 0.876|4.97e-14|492.75 / 443.48 / 403.16|
|C6 SR.H|564.631|0.709 / 0.849|3.02e-14|376.42 / 338.78 / 307.98|

|Case|C1 kg/s at 9 / 10 / 11 K rise|C1+C6 minimum kg/s at those caps|C1+C6 scheduled kg/s|
|---|---|---|---|
|nominal|228.02 / 205.22 / 201.74|7057.1 / 6351.4 / 5789.1|10448.8|
|Flow-|205.22 / 184.69 / 167.90|6276.2 / 5648.6 / 5135.1|9291.2|
|Flow+|293.39 / 293.39 / 293.39|7908.8 / 7335.6 / 7227.6|11716.6|
|FeedT-|190.48 / 171.43 / 155.84|7019.5 / 6317.6 / 5743.2|10415.0|
|FeedT+|265.42 / 265.16 / 265.16|7094.5 / 6411.3 / 5852.6|10508.7|
|C2-|227.98 / 205.19 / 201.60|7081.8 / 6373.6 / 5809.3|10485.9|
|C2+|228.06 / 205.25 / 201.91|7038.2 / 6334.4 / 5773.8|10420.5|
|Sea-|228.02 / 205.22 / 186.56|7017.6 / 6315.8 / 5741.7|10389.6|
|Water4|228.02 / 205.22 / 186.56|7030.1 / 6327.1 / 5751.9|10408.3|
|Sea+ limited|1199.97 / 1199.97 / 1199.97|8691.9 / 8576.2 / 8481.6|10809.0|

### Water demand and control at fixed process loads

For each of four C6 coolers minimise water mass rate with online area available up to the assumed maximum. Outlet temperature, flow capacity and all node approaches must remain within limits. The second decision variable specifies available conductance. Only the required part needs to be online, so its availability is nonunique above the requirement. IPOPT used three starts with tolerance 1e−9 and up to 120 iterations. The largest difference from the independent scalar solution is 9.05e-07 kg/s. Each grid uses 101 flows and 71 area fractions. This secondary comparison holds shaft demand fixed. The main plant ledger retains the original six-kelvin water rise on C6.

|Service|NLP kg/s|Required fraction|First feasible grid kg/s|Grid spacing kg/s|
|---|---|---|---|---|
|C6 PR.H|4959.5841|0.9341|4961.9495|57.4079|
|C6 LR.H|404.2984|0.8835|406.3918|4.4813|
|C6 SR.M|443.4789|0.8709|447.4923|5.0382|
|C6 SR.H|338.7788|0.8886|341.3537|3.8137|

![C6 water use](figures/C6_contours.png)

![C6 limits](figures/C6_cost.png)

The secondary cost is water in kg/s. With Q in MW, W in kg/s, specific heat 4 kJ/(kg K) and a maximum rise of 10 K per service, the temperature constraint gives W ≥ 25Q. At nominal conditions this bound is active. For deviations in y = [W,Q,Tsea] use H = [1,−25,0]. This cancels the local slopes. The fixed outlet comparison holds the previous 16°C. The calculations retain a free online fraction to hold the process outlet. A low approach or full area may force more water, invalidating simple outlet control. The selector recomputes the highest of the minimum rates imposed by outlet, gap, installed area and flow floor, then checks the upper limit. It reproduces the scalar benchmark by construction.

The table counts feasible cases out of ten, with worst excess water among accepted cases in parentheses. A controller that fails any case cannot cover the whole tested range. See water_SOC.json for rejected cases and H matrices.

|Service|Fixed flow|Fixed outlet|Local Hy|Constraint selector|
|---|---|---|---|---|
|C1|6 (33.788)|5 (0.000)|7 (0.000)|10 (0.000)|
|C6 PR.H|6 (522.711)|7 (413.922)|8 (0.000)|10 (0.000)|
|C6 LR.H|6 (54.712)|8 (149.823)|10 (0.000)|10 (0.000)|
|C6 SR.M|6 (59.726)|8 (167.081)|10 (0.000)|10 (0.000)|
|C6 SR.H|6 (49.017)|8 (129.218)|10 (0.000)|10 (0.000)|

![Outlet sensitivity](figures/water_limits.png)

The site restriction is applied to individual services as a conservative screen. Check the total flow and temperature at the common discharge. The result does not demonstrate compliance. The T18 density test further cautions against using these hydraulic estimates for equipment selection.

## E | Fixed-area nonlinear program

The reduced formulation has 11 coordinates in this order, six cold mass flows (A gas, A refrigerants, B gas, B refrigerants, L, S), four evaporation pressures (A, B, L, S) and SR intermediate pressure. Six independent UA equalities remove six degrees of freedom. The flow splits remain explicit. Fixed pressure supplies, refrigerant inventories, product pressure, hot-end targets and cooler temperatures are specifications. Levels, knockout drains with zero liquid and the matched steady inlet and outlet of a receiver have no independent economic freedom. A physical count of actual speed and inventory actuators is still unavailable.

Minimise PR, LR and SR compressor shaft input less SR recovery. The thermal, dry-return, motor, intercooling, flow and search limits follow BASE_v02.md. PR branch screens use 0.60–1.55 of each recovered branch rate. These are wide numerical bounds. LR and SR mass windows stand in for unknown valves. C6 capacity is checked after the energy solve. Since selected points are within the assumed limits, this extra screen retains local feasibility. The only verified compressor bounds used as hard site data are the three ratings.

IPOPT through CasADi uses limited-memory curvature and a callback. Nominal and six other distinct loads have three starts on interpolated PH maps. Tolerance is 2e−7 with acceptable tolerance 1e−6 and at most 120 iterations. The primary SLSQP sweep uses three starts and ftol 1e−8, up to 120 iterations. The two feed-temperature points share identical downstream loads with nominal once C1 reaches 12°C. All additional attempts and failures are retained. The selected smooth solution is corrected with the original cubic using SLSQP, ftol 2e−8 or 3e−8, up to 55 iterations. The temperature map interpolates 31 pressures, 660 original temperatures per pressure, 1451 resampled enthalpies and a cubic inverse spline. Its slopes are retained during correction, while the temperature values receive Newton corrections. Energy gradients are centred mass and pressure perturbations. Trial temperatures with nonphysical gaps use a finite continuation for the search. Accepted designs require strictly positive individual gaps and direct flash checks. No singular logarithmic mean is formed at zero gap.

The algorithm uses the direct vapour branch for fast compressor evaluation, then replays actual suction phases, PH and PS inversions, enthalpy mixing, water paths, flows and component residuals with the full plant code. See fixed_dispatch.json, ipopt3.json, economic.json and reviewed.json. The −10% case required an IPOPT start after the initial SLSQP sweep failed. Hardware, wet-start and narrow feasible regions make this a local optimum. A global certificate is unavailable.

The nominal pressures in bar absolute are 8.704743 / 3.310814 / 2.594609 / 2.485367 / 25.237733. At the selected solution the combined equality and active constraint Jacobian has rank 9, leaving 2 local economic coordinates. The six UA multipliers for equations 10(UA/UA₀−1) = 0 are -1.032977 / 0.040150 / 0.119323 / -0.609148 / -0.416051 / -1.425611 MW under the SLSQP sign convention. Lower bounds are expressed as nonnegative slacks. Inequality multipliers below are positive magnitudes per stated slack unit. Values use the solver's interpolated derivatives.

|Active inequality|Slack|Multiplier|Proposed control action|
|---|---|---|---|
|ANG dry kJ/kg|-2.84e-14|0.0035901|A gas branch supply flow|
|BMR dry kJ/kg|-8.53e-14|0.0126391|B refrigerant branch supply flow|
|L approach K|-8.53e-14|0.0036204|LR flow via FV-L ratio trim|

The smooth 39 × 56 grid contains 2184 accepted nodes. Each SR flow column reoptimises the remaining thermal variables and then sweeps split pressure. This is valid here because the split affects compression but leaves the aftercooled SR supply state unchanged. Its best point uses 123.54620000 MW, +1.377e-08 MW relative to the smooth optimum. The difference between smooth and fully replayed work is +2.532e-05 MW. These two checks test different errors.

![Fixed-area survey](figures/fixed_contour.png)

![Feasibility margins](figures/fixed_cost.png)

### Coupling test

Allocate PR compression work to its actual branch masses. Each B branch also bears its share of first-stage work. L carries the LR train, and S the SR train less expander recovery. At each of six circulation interfaces step through 13 flow values, reoptimise the other coordinates and estimate the slope of external work using adjacent feasible points around nominal. Minimise the allocated local work plus 0.7, 1.0 and 1.3 times this slope multiplied by the interface flow over the sampled feasible profile. Results below compare with the joint smooth solution. A change in active set is a separate warning even if the cost change is small.

|Flow|Feasible samples|External price MW/(kg/s)|Flow change % at 70 / 100 / 130%|Cost change %|Active set changed at 70 / 100 / 130%|
|---|---|---|---|---|---|
|ANG|7|-0.075529|-0.150 / 0.000 / 0.000|0.00136 / 0.00000 / 0.00000|yes / no / no|
|AMR|13|-0.055039|-0.300 / 0.900 / 0.900|0.00443 / 0.00562 / 0.00562|yes / yes / yes|
|BNG|9|-0.151819|-0.500 / -0.500 / 0.200|0.01763 / 0.01763 / 0.00309|yes / yes / no|
|BMR|13|-0.125134|0.300 / 0.300 / 0.400|0.01143 / 0.01143 / 0.01916|yes / yes / yes|
|L|8|-0.068345|0.360 / 0.360 / 0.360|0.00797 / 0.00797 / 0.00797|yes / yes / yes|
|S|12|0.315601|0.228 / 0.000 / -0.190|0.00577 / 0.00000 / 0.00494|no / no / no|

A and B exhibit switches even though the sampled changes are below 1% in magnitude. Retain one cascade objective. This is a conditional discrete price test using feasible profiles, not a free-standing optimisation of every physical interface. The gas enthalpy cuts and water temperatures are fixed here. Shared water headers, valves with pressure loss and other unmeasured connections need an expanded joint model.

### Sensitivity audit

Signed changes to the smooth fixed-area optimum follow. These are two-solver screens with the documented property maps. They are separate from the full thermodynamic replays at the nominal equipment settings. A dash means that the perturbation has no accepted solution or would exceed a physical efficiency of one.

|Parameter|−10% ΔMW|+10% ΔMW|
|---|---|---|
|eta_compressor|14.1470|-11.5239|
|eta_motor|0.0000|—|
|UA_ANG|1.1450|-0.0349|
|UA_AMR|0.9577|-0.0275|
|UA_BNG|0.9521|—|
|UA_BMR|—|1.1203|
|UA_L|0.4717|-0.3710|
|UA_S|1.6239|-1.2677|

The following screens change one input at a time. Pressure changes apply to the entire NG path. Temperatures use signed °C, so a smaller magnitude at −155°C means a warmer outlet. A sets the scrub inlet and the external drop sets its outlet. Vary PR ethane against propane, LR ethane against equal methane and propane amounts, and SR methane with ethane and nitrogen in the mass ratio 4 to 1. The scrub mass variants violate the propane inventory before optimisation. A failed numerical search alone cannot prove infeasibility.

The two smooth solvers start from the same nominal solution. The best converged point must pass a 96-interval direct thermal replay within 0.1% conductance and 0.0001 K lower-limit tolerance. Work is calculated from the modified model. The screen omits a complete off-design utility and stream ledger. See input_screens.json for solver and rejection records.

|Input|−10% ΔMW|+10% ΔMW|
|---|---|---|
|scrub_out|ValueError net external cut outside feed propane inventory|ValueError net external cut outside feed propane inventory|
|feed_P|no converged feasible trial|no converged feasible trial|
|target_feed|-0.1797|0.4758|
|target_A|no converged feasible trial|0.9178|
|target_B|no converged feasible trial|no converged feasible trial|
|target_L|no converged feasible trial|no converged feasible trial|
|target_S|no converged feasible trial|no converged feasible trial|
|expander_out|-0.0723|0.0723|
|water_approach|-0.3011|0.4592|
|scrub_temperature_drop|0.1676|-0.1318|
|PR_wt|2.0604|no converged feasible trial|
|LR_wt|no converged feasible trial|no converged feasible trial|
|SR_wt|-1.1941|no converged feasible trial|

Reducing the upper SR intermediate pressure to 23.4 bar adds 29.068 kW. Increasing it to 28.6 bar changes demand by 0.000 kW. The nominal point still has 1.356 MWe spare on its most constrained motor with 10% derating. This check is specific to nominal load. Other nonbinding-window tests report slack at the same point in limit_tests.json.

The design sensitivities in the baseline report use different specifications and cannot be combined with this table. In particular, a 10% increase in the selected motor efficiency of 0.97 would be impossible. The compressor efficiency choice dominates the small optimisation savings.

## F | Operating economics and control

By convention Flow− and Flow+ are ±10% of the nominal feed, FeedT−/FeedT+ are 27/33°C, C2−/C2+ are 0.052/0.062 mole fraction ethane with methane compensating. The ethane excursions are scenarios with no verified site range. Sea− is 3°C, Water4 is 4°C, and Sea+ limited uses 9°C and the reduced flow. Full feed at 9°C fails C1. An independent check at 4°C fixes the feed to nominal.

|Case|MW|R1 / R2|A / B / L / S / mid bar(a)|Lowest driver margin MWe|Active constraints|
|---|---|---|---|---|---|
|nominal|123.54617|0.904956 / 0.779538|8.7047 / 3.3108 / 2.5946 / 2.4854 / 25.2377|4.5563|ANG dry kJ/kg, BMR dry kJ/kg, L approach K|
|Flow-|108.48644|0.905280 / 0.779289|9.0028 / 3.3873 / 2.6616 / 2.6593 / 25.9344|7.6940|AMR dry kJ/kg, BNG dry kJ/kg, L approach K|
|Flow+|139.62700|0.904810 / 0.780168|8.3902 / 3.2131 / 2.5268 / 2.3189 / 24.5616|1.3040|ANG dry kJ/kg, BMR dry kJ/kg, L approach K|
|FeedT-|123.54617|0.904956 / 0.779538|8.7047 / 3.3108 / 2.5946 / 2.4854 / 25.2377|4.5563|ANG dry kJ/kg, BMR dry kJ/kg, L approach K|
|FeedT+|123.54617|0.904956 / 0.779538|8.7047 / 3.3108 / 2.5946 / 2.4854 / 25.2377|4.5563|ANG dry kJ/kg, BMR dry kJ/kg, L approach K|
|C2-|124.27456|0.908351 / 0.784614|8.7081 / 3.3055 / 2.5798 / 2.4730 / 25.1357|4.3522|AMR dry kJ/kg, BMR dry kJ/kg, L approach K|
|C2+|123.02835|0.902090 / 0.775472|8.6977 / 3.2957 / 2.6097 / 2.5027 / 25.4171|4.7651|ANG dry kJ/kg, BNG dry kJ/kg|
|Sea-|122.12460|0.904965 / 0.779557|8.5573 / 3.3108 / 2.5946 / 2.4855 / 24.6946|4.5559|ANG dry kJ/kg, BMR dry kJ/kg, L approach K|
|Water4|122.57559|0.904959 / 0.779544|8.6094 / 3.3108 / 2.5946 / 2.4854 / 24.8740|4.5562|ANG dry kJ/kg, BMR dry kJ/kg, L approach K|
|Sea+ limited|116.04195|0.905551 / 0.780204|8.8061 / 3.3599 / 2.6367 / 2.6005 / 26.0000|6.5376|ANG dry kJ/kg, BNG dry kJ/kg, L approach K + SR mid upper|

### Three single-valve controls

See the ratio locations in the v0.6 study.

R1 measures NG.B before L and sets LR.B to R1 times measured flow using FV-L. R2 measures NG.L before S and sets SR.L via FV-S. The two local reference flows are equal because this boundary includes no intervening material removal. These valves use the assumed mass windows 100–200 and 85–175 kg/s and ideal flow tracking. A change in circulation recycles through compression. There is no net make-up in either ratio.

The outlet controllers at −80°C and −155°C trim these two targets. Low refrigerant superheat and low approach limit the request first. At nominal conditions the A gas return and B refrigerant return each need dry-margin control. Select the actually limiting branch as the load changes. The L approach overrides the LR request. In overload, clip pressure requests, track saturation in the outer integrators and reduce throughput when a driver or water limit prevents recovery. The abstract evaporation controls need confirmed speed or pressure authority to be implementable.

Hold each mass ratio at its own nominal value, retain all thermal specifications and reoptimise. Loss in kW means 1000 times the held minus the unconstrained optimum at that same disturbance. For the 3°C and 4°C dual holds, the fixed S and L flows determine the same S and L pressures as at nominal. Remove those redundant equality rows and solve the remaining constrained problem, then replay all equations. That correction overturns a preliminary failed solver status. Independently solve the S and L pressure roots for every dual hold and check 384 intervals. The final two columns include failed trials specifically to show why they fail. No penalty cost is assigned for an infeasible target.

|Case|R1 loss kW|R2 loss kW|Both kW|Both held L gap K|Both held S gap K|
|---|---|---|---|---|---|
|nominal|0.0000|0.0000|0.0000|2.0000|2.4247|
|Flow-|—|0.1490|—|1.8645|2.1771|
|Flow+|0.0629|1.0964|1.4755|2.1364|2.6657|
|FeedT-|0.0000|0.0000|0.0000|2.0000|2.4247|
|FeedT+|0.0000|0.0000|0.0000|2.0000|2.4247|
|C2-|—|—|—|1.6960|0.9549|
|C2+|4.4882|23.4299|23.7713|2.4341|3.8853|
|Sea-|0.0013|0.0013|0.0013|2.0000|2.4247|
|Water4|0.0003|0.0003|0.0003|2.0000|2.4247|
|Sea+ limited|3.5737|0.9400|—|1.9142|2.2689|

Water4 is an additional check at the reported lower intake temperature. The −10% feed and 9°C derated cases violate the L approach with both fixed. Lower ethane violates both L and S. Thus a single fixed pair is unsuitable across the tested envelope. Use feedforward plus feasible trims.
    
### R3 | If the proposed System 27 line supplies PR

The supervisor specifies a different-composition stream entering the precooling line. Assume its tie-in lies upstream of the PR distribution split and its ratio uses measured total PR circulation upstream of injection. FV-27 alone modulates make-up. The denominator can only predict losses if they scale with circulation. For a closed loop no material leaves and R3 is constrained to zero. The trial addition is a separate hypothesis with a co-located external withdrawal of equal enthalpy, mass and composition. It would represent loss of that exact grade at the tie-in. A bleed of mixed PR is a different case. No physical connection or bleed is claimed.

For species i, dMᵢ/dt = m₂₇ w₂₇,ᵢ − mₒ wₒ,ᵢ. When no other inputs exist, both total mass and every species must close. Nominal test additions are ethane/propane, with weight fractions converted by wᵢ/Mᵢ and normalization. The proposed 0–0.15 kg/s valve span is Unconfirmed and only used in this alternative. The sealed case uses a locked valve.

|Hypothesis|Ratio|kg/s|C₂ wt% in / out|C₂ drift kg/h|Mass and composition close|Within trial range|
|---|---|---|---|---|---|---|
|matched|0.0001|0.049203|90 / 90|+0.000|True|True|
|mixed_bleed|0.0001|0.049203|90 / 65|+44.282|False|True|
|propane_richer|0.0001|0.049203|40 / 65|-44.282|False|True|
|tenfold|0.001|0.492026|90 / 65|+442.823|False|False|
|half_leak|5e-05|0.024601|90 / 90|+0.000|True|True|
|same_grade|0.0001|0.049203|65 / 65|+0.000|True|True|

PR reference flow is 492.02609 kg/s. Opening to the matched example ratio without any withdrawal accumulates 177.129 kg/h. If the loss is fixed in kg/s, schedule R3 = measured loss / measured PR circulation. If the same fraction is lost at every load, a constant R3 reproduces that loss. If a 90 wt% ethane supply replaces 65 wt% mixed PR, even a total-mass-matched valve produces +44.28 kg/h ethane and the opposite propane drift. Changing only the ratio cannot make both species balances vanish. A verified grade change or a separate composition-balancing boundary would be required. Do not infer an existing fourth controller. In the matched same-state case the boundary enthalpy terms cancel by construction. Without a measured loss and a make-up price, a nonzero economic optimum and SOC loss cannot be identified.

### Self-optimising variables after active constraints

Two local degrees of freedom remain at nominal conditions. Use SR mass ratio R2 and intermediate pressure Pm as coordinates. Let d = [(F/F₀−1)/0.1, (Tin−30)/3, (Tsea−6)/3, (xC₂−0.057)/0.005] using °C. Estimate the two rows of optimal slopes D from symmetric probes of 1% flow, 1 K feed temperature, 0.5 K sea temperature and 0.0005 mole fraction. The probes use the smooth model. The larger test steps use corrected nonlinear solutions. One attempted exact composition-probe correction reached its iteration limit, so the same smooth identification method is used for every column. The free-coordinate representation gives F = [D above I] and H = [I, −D], so HF = 0 by construction. This check establishes local first-order cancellation, without guarantees at active-set switches.

For y = [R2, Pm, d₁, d₂, d₃, d₄], hold Hy at [0.77953821 / 25.23773349]. The two H rows are

    1.00000000 / 0.00000000 / 0.00160200 / -0.00000000 / 0.00019392 / 0.00278090
    0.00000000 / 1.00000000 / 0.88237275 / -0.00000000 / -0.53107518 / -0.31112425

Clip the pressure request to 12–26 bar. The fixed-coordinate and two-coordinate Hy trials reoptimise remaining variables to give an optimistic achievable loss. Pressure-only tests keep all other decisions at the disturbance optimum. These pressure tests therefore isolate the pressure contribution, assuming the rest of the supervisory system works. They are not a stand-alone complete feedforward controller. Pressure and flow measurements are treated as exact.

|Case|Fixed Pm kW|Fixed R2 and Pm kW|Scheduled Pm kW|Two-coordinate Hy kW|
|---|---|---|---|---|
|nominal|0.0000|0.0000|0.0000|0.0000|
|Flow-|3.5443|3.9376|0.0306|7.1132|
|Flow+|4.2894|6.1949|0.4120|15.2889|
|FeedT-|0.0000|0.0000|0.0000|0.0000|
|FeedT+|0.0000|0.0000|0.0000|0.0000|
|C2-|0.0874|—|0.3715|—|
|C2+|0.2645|25.8651|0.1412|2.7412|
|Sea-|2.5034|2.5215|0.0013|0.0739|
|Water4|1.1155|1.1194|0.0008|0.0356|
|Sea+ limited|8.0841|8.2905|0.0000|0.0518|

![Ratio and pressure losses](figures/economic_losses.png)

The pressure-only schedule limits loss to under 0.5 kW in these cases when the other variables are already optimised. The two-coordinate Hy test improves the rich ethane case but incurs about 15.29 kW at +10% feed and has no accepted lean case. Use pressure scheduling with monitored approaches and a separate constrained R2 trim. Do not lock both ratios or rely on an unguarded linear schedule. Allow the active constraints to change, especially when the 26 bar upper bound is reached.

### Dynamics and tuning

The isolated-loop tuning calculations in BASE_v02.md give the assumed first-order time constants and tuning formulas. The additional local L/S model uses two cascaded valve-flow loops with 5 s holdup and 1 s delay, two temperature loops with 120 s lags and 15 s delays and the original flow constraints approximated by fractional saturation around nominal. Each inner inventory obeys dI/dt = commanded fractional valve flow after delay − delivered fractional flow and delivery = I/5. The outer temperature lags are driven by changes in feed and refrigerant flows plus the effect of L outlet temperature on both S inlets. Obtain gains by central perturbation of the segmented equations at constant conductance, ±0.0004 relative flow and ±0.001 K interstage temperature. The S expander work is recomputed with outlet temperature. These are local common terminal shifts. The 0.2 s Euler integration uses ±10% demand limits, ±25% command limits and conditional integration. At 60 s the feed rises 1%. A reference feedforward step of the same fraction is added to the flow commands with the ratio enabled. This idealised response does not simulate all safety selectors or prove transient constraint compliance.

|Method|L / S integrated absolute error K·s|L / S peak absolute error K|L / S maximum valve change, fraction|
|---|---|---|---|
|SIMC feedback only|6.5423 / 12.1342|0.04160 / 0.08905|0.01641 / 0.01491|
|SIMC with ratio|2.1602 / 2.8795|0.01390 / 0.02183|0.03000 / 0.03000|
|ZN feedback only|2.3781 / 3.3615|0.03511 / 0.07348|0.02588 / 0.02160|
|ZN with ratio|0.7109 / 0.8257|0.01095 / 0.01736|0.05060 / 0.05060|

![PI comparison](figures/coupled_PI.png)

Both tunings benefit from reference feedforward in this deterministic test. Ziegler–Nichols gives lower integrated error here and shows repeated sign changes. SIMC is the more conservative starting point for subsequent robustness tests. Neither set of gains is field-qualified.

## G | Audit and reproduction

The equipment table locates the 12-step work. Inputs, outputs and connections are the nominal CSVs. BASE_v02.md gives each unit's equations and rationale, disturbances, manipulated and controlled variables, individual and grouped objectives, full thermal profiles, PI parameters and the earlier design checks. The new results supersede its operating recommendations.

|Stage|Computed and checked|Evidence or engineering still required|
|---|---|---|
|A–B|Full source register, 109 additional external observations and 24 HEOS comparisons|Site feed range, receiver phase data, propane pairs and reconciliation of the cold liquid density error|
|C1|Water NLP, three starts, profile, constraint plots, segmented operation and cap sensitivity|Site allocation, pump curve and physical bank selection|
|C2–5|Six thermal equations and profile checks, separate branch loads, joint contour, pressure choices and local controls|As-built UA, flow distributions and pressure drops. Joint hold trials above retain shared constraints|
|C6|Four water services, area and flow limits, operation inversions, multistart water optima, contours and local Hy tests|Real available area, shared header and water valve characteristics|
|C7|Five compression sections, motor and suction checks, efficiency perturbations and pressure optimisation|Speed, surge, head maps and independent actuator count|
|C8–10|JT and liquid expansion, receiver split, work credit and inventory constraints without artificial local optima|Actual installed valves, holdups, drains and level dynamics|
|C11|Reference/valve diagram, economic holds, R3 species and loss alternatives|Confirm physical tie-in, loss routes, composition and Cv|
|D–E|Shared states, unit and cycle residuals, constrained multistart dispatch, local price and grid tests|Unfixed gas and utility cuts, global optimality and uncomputed sensitivity cells|
|F|Fixed-area economic losses, measurement combination, selector proposals and coupled L/S PI simulations|Measurement errors, plant tests, additional dynamic and actuator validation|
|G|Runnable technical checkpoint and audit trail|Independent field acceptance and supervisor sign-off|

assumptions.csv contains 11 Confirmed, 27 Partial, 93 Unconfirmed and 3 FITTED parameter rows. Counts include grouped rows and historical cases. Experimental and source-table cells live separately in the source register and data files. Open sensitivity entries mean the change has not been calculated. The limited small-scale efficiency and interaction screens must not be interpreted as plant measurements. The central conclusions are conditional research results.

From the extracted folder with 64-bit Python 3.11 and PowerShell 7 or cmd run

    python -m pip install -r requirements.txt && python code/run.py

Execution regenerates the calculation chain, JSON, audit CSVs, reports and figures. Keep the curated data, basis, source and decision records. The numerical run needs no downloads after installing dependencies. The result order in reviewed.json is not the process flow order. The annualisation and HP boundary caveats, the unreconciled published stream balances and the receiver pressure cross remain as documented in the baseline. The study supports control design review only.

<!-- appendix3 -->

## Engineering checks for the selected operating point

### Connection and control checks

In all ten accepted operating cases the connection check finds 50 internal stream IDs between 32 balance nodes. There is exactly one writer and one reader for each internal record. NG.in enters the process. NG.S and the external NG.NGL surrogate leave. Water exchanges are separate utility records. This structural check supplements the component, work and duty balances. The six profiles below use the final branch rates and pressures. Red marks the closest approach.

![Dispatch profiles](figures/dispatch_profiles.png)

Count the six UA rows, each binding thermal inequality and every active variable limit in the 11-column Jacobian. Rank gives the number of locally constrained directions. Append flow and pressure coordinates only if each increases the rank. With fixed feed, using a ratio instead of its refrigerant rate changes only the row units. For the condition number scale each column with the optimisation step in hardware.py then normalise each row to unit length. This tests static independence, with no inference of actual valve authority or dynamic stability.

|Case|Active rows after UA|Rank|Remaining|Independent coordinates|Condition number|
|---|---|---|---|---|---|
|nominal|ANG dry kJ/kg, BMR dry kJ/kg, L approach K|9|2|R2, Pm|9.35|
|Flow-|AMR dry kJ/kg, BNG dry kJ/kg, L approach K|9|2|R2, Pm|10.56|
|Sea-|ANG dry kJ/kg, BMR dry kJ/kg, L approach K|9|2|R2, Pm|5.93|
|Sea+ limited|ANG dry kJ/kg, BNG dry kJ/kg, L approach K, Pm upper|10|1|R2|7.33|
|C2-|AMR dry kJ/kg, BMR dry kJ/kg, L approach K|9|2|R2, Pm|17.24|
|Flow+|ANG dry kJ/kg, BMR dry kJ/kg, L approach K|9|2|R2, Pm|6.34|
|C2+|ANG dry kJ/kg, BNG dry kJ/kg|8|3|R2, Pm, R1|6.56|
|FeedT-|ANG dry kJ/kg, BMR dry kJ/kg, L approach K|9|2|R2, Pm|9.35|
|FeedT+|ANG dry kJ/kg, BMR dry kJ/kg, L approach K|9|2|R2, Pm|9.35|
|Water4|ANG dry kJ/kg, BMR dry kJ/kg, L approach K|9|2|R2, Pm|5.95|

### Control assignments when limits switch

The names below describe proposed actuators. A ratio valve has a single flow controller. Outer controllers and selectors change its setpoint, so a second loop never writes directly to that valve. Commands assume sufficient pressure and flow authority. Where a temperature specification and a binding constraint conflict, give the constraint priority and reduce feed if simultaneous recovery fails.

|Measurement or limit|Proposed final element or setpoint|Selection and fallback|
|---|---|---|
|12°C NG.0 and C1 water cap|C1 water-flow valve and available bank fraction|Use the water-flow floor from the outlet cap and approach. Bring area online to reach gas temperature. At both maxima limit feed.|
|ANG or AMR dry margin|Corresponding PR A branch feed valve|Select the limiting A branch. Trim its demand for 2 K superheat and coordinate A pressure with the gas target.|
|BNG or BMR dry margin|Corresponding PR B branch feed valve|Select the limiting B branch. Use B pressure for thermal recovery and constrain the selected flow.|
|L minimum approach|FV-L through LR flow demand|When the 2 K approach binds, its trim overrides R1. Coordinate LR suction pressure with the −80°C target. Release the R1 degree of freedom when the pinch clears.|
|S outlet, approach and suction margin|FV-S through SR flow demand|Trim R2 using −155°C, with feasible approach and dry-return limits on the demand. Recalculate SR pressure when these conflict.|
|SR intermediate pressure|Interstage pressure target through train loading|Clip to the assumed 12–26 bar range. Remove Pm from the economic choices at saturation.|
|C6 process and water outlets|Individual water valve and effective area fraction|Maintain the aftercooler target first. Increase water when outlet cap or area limits bind. Limit process duty on capacity exhaustion.|
|Motor rating or saturated refrigerant flow|Train load request and throughput supervisor|Restrict duty to available train capacity and reduce feed. The study has no vendor surge or head curves.|
|Receiver level|Liquid drain where installed|Zero average drain at dry suction. A persistent liquid rate requires a defined return or removal and a new material balance.|
|PR make-up|FV-27 alone|Sealed design has zero setpoint. A nonzero request requires component matching as discussed below.|

### Continuous interface price test

In addition to the discrete six-flow profiles, test all eleven independent optimisation inputs as possible interfaces. Let x denote the six rates and five pressures. For one branch, keep its allocated power Jᵢ(x) nonlinear and replace external work by the first-order term λᵀ(x−x₀), with λ = ∇(J−Jᵢ) at the joint optimum. Change only the indicated price to 70, 100 or 130 percent. Optimise the priced local objective subject to the common six UA equations, bounds and thermal and driver limits. SLSQP uses ftol 1e−8 and 120 iterations. A second solution uses direct property corrections, ftol 3e−8 and 55 iterations, followed by 384-interval, water-capacity and complete balance tests.

For A and B pressures, local work is summed over their two respective branch allocations. For L and S it is train work with SR recovery credited to S. For interstage pressure it is SR low-stage work. The price has units of MW per kg/s or MW per bar. Active switches and percentages describe the smooth test. The last column reports acceptance after correction. A failed correction has no usable plant loss. See interface_prices.json for the vectors and rejected trials.

|Cut|Price|Interface Δ%|Joint work Δ%|Active switch|Replayed|
|---|---|---|---|---|---|
|ANG|-0.073485|-0.1680 / +0.0000 / +0.0000|+0.0015 / -0.0000 / -0.0000|yes / no / no|fail / pass / pass|
|AMR|-0.036304|-0.2340 / +0.0002 / +1.5133|+0.0027 / -0.0000 / +0.0118|no / no / yes|pass / pass / pass|
|BNG|-0.138099|-0.0848 / -0.0002 / +0.1089|+0.0007 / -0.0000 / +0.0009|no / no / no|pass / pass / pass|
|BMR|-0.090911|-0.0575 / +0.0001 / +0.0753|+0.0007 / -0.0000 / +0.0011|no / no / yes|pass / pass / pass|
|L|0.164214|+0.4721 / +0.0001 / -0.0394|+0.0120 / -0.0000 / +0.0012|yes / no / no|pass / pass / pass|
|S|0.237530|+0.4119 / +0.0001 / -0.2097|+0.0173 / -0.0000 / +0.0061|no / no / yes|pass / pass / pass|
|pA|-0.112245|-0.0000 / -0.0000 / -0.0000|-0.0000 / -0.0000 / -0.0000|no / no / no|pass / pass / pass|
|pB|-0.664474|-0.0012 / -0.0000 / +0.0012|+0.0000 / -0.0000 / +0.0000|no / no / no|pass / pass / pass|
|pL|0.000000|-0.0000 / -0.0000 / -0.0000|-0.0000 / -0.0000 / -0.0000|no / no / no|pass / pass / pass|
|pS|0.000000|+0.0003 / +0.0003 / +0.0003|-0.0000 / -0.0000 / -0.0000|no / no / no|pass / pass / pass|
|pMid|-0.782446|-52.4522 / -0.0000 / +3.0203|+2.1665 / -0.0000 / +0.0037|yes / no / yes|fail / pass / pass|

Of 33 price trials, 31 passed the final checks. The exceptions are ANG 70%, pMid 70%. In the delivered run the first exceeded the correction iteration limit. The 70% interstage price pushed pressure to its lower bound, requiring 676.7 kg/s more water than the assumed SR high-stage service allows. Its required conductance is 1.095 times installed capacity.

A 30% price increase at AMR shifted its smooth flow by 1.513% and changed the active set. This exceeds the 1% screening threshold. Use the joint cascade cost. This experiment retains the shared feasible set and linearises external power. It does not independently free every gas and utility boundary. When a variable is fixed by specification its linear price is a constant in the local problem. Releasing temperatures, pressure losses, other inventories or a shared utility header requires an extended test.

### Proposed System 27 operating alternatives

For a matched-grade loss at the tie-in compare a constant absolute removal of 0.0492026 kg/s with a removal proportional to PR circulation. Both are hypothetical. A constant fraction of 0.0001 exactly replaces the proportional withdrawal. For the constant absolute withdrawal the required ratio moves with load. The last column is accumulation from holding 0.0001 against that fixed withdrawal. If inlet and outlet compositions differ, the species check in section F overrides either rule.

|Case|PR kg/s|Ratio for fixed removal|Supply at 0.0001 kg/kg, kg/s|Inventory drift kg/h|
|---|---|---|---|---|
|nominal|492.0261|0.00010000|0.049203|+0.0000|
|Flow-|439.1043|0.00011205|0.043910|-19.0519|
|Sea-|454.7401|0.00010820|0.045474|-13.4230|
|Sea+ limited|465.7866|0.00010563|0.046579|-9.4462|
|C2-|494.2350|0.00009955|0.049423|+0.7952|
|Flow+|532.3216|0.00009243|0.053232|+14.5064|
|C2+|481.4891|0.00010219|0.048149|-3.7933|
|FeedT-|492.0261|0.00010000|0.049203|+0.0000|
|FeedT+|492.0261|0.00010000|0.049203|+0.0000|
|Water4|463.6458|0.00010612|0.046365|-10.2169|

### Evidence boundaries

The nominal high-pressure product corresponds to 5.3761 Mt per 365 days without shutdown, upstream of end flash. The vendor's 4.3 Mt/y refers to saleable LNG nameplate. The different boundaries, operating hours and unmodelled downstream yield prevent a direct validation. No availability factor was fitted. The study establishes numerical consistency and conditional sensitivities. Outstanding items include the low-temperature density bias, independent measurements for the remaining propane pairs, sourcing of feed variability, actual pressure losses and compressor envelopes, full sensor and transient tests, and unmeasured interface conditions. See the parameter register and review record before drawing operating conclusions.
