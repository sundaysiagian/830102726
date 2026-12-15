# Historical method record, v0.1 only

Archived from the previous verified package. All numerical results here are historical. See MODEL.md and results/ for v0.2. The original a-mixing and departure formulas in B apply only to the zero-interaction reference.

# MFC-25 v0.1 • Independent engineering study

TA2627.01.038 | ITB | Hammerfest LNG, System 25

## Result in brief

The network balances close on an assumed pressure and composition scenario. At fixed nominal feed, the reference needs **123.731 MW** net shaft work. Moving only SR intermediate pressure gives **122.354 MW** with the six cryogenic conductances unchanged. A separate five-coordinate thermal design gives **122.033 MW** with different conductances. None is a confirmed operating point. A material SR phase mismatch and missing equipment evidence prevent using these numbers for plant settings.

Read the F section for the three proposed ratios and the G section for rejected tests. The defensible System 27 result is zero without an identified outlet. A positive make-up design remains unresolved.

## Goal and declared boundary

Quantify the duty and net work to deliver high-pressure LNG at −155 °C with fixed treated feed. Use a joint cost because a change in downstream circulation changes upstream refrigeration. Treat pretreatment, scrub and fractionation, final expansion and nitrogen rejection, and generation as external. The HP LNG mass is not the annual sales rate. No claim of a reconstructed operating point.

## Basis frozen before equipment design

See sources.md and assumptions.csv. External pressures are bar absolute. Code takes K and bar, converts to Pa for EOS. Public temperatures are °C. Stream rates are kg/s and mol/s. Species order throughout is methane, ethane, propane, nitrogen. Use xᵢ = (wᵢ/Mᵢ)/Σ(wⱼ/Mⱼ), ṅ = ṁ/(x·M). For example PR uses (65/0.03006904)/(65/0.03006904+35/0.04409562) for ethane. Exact unrounded vectors and flows are in results/basis.json. Enthalpy and entropy vanish for each pure ideal gas at 298.15 K and 1 bar. Ideal mixing and real-fluid departures are retained.

|Stream|Basis|Role|
|---|---|---|
|Feed|627101 kg/h, assumed 30°C into seawater cooler, 62 bar, 12°C out. x = [0.888,0.057,0.0275,0.0275]|E.5 plus generic J06 composition|
|A to external scrub|−21°C initial target. Net propane equivalent removal (627101−613706)/3600 kg/s at design|external energy transfer reported separately|
|Scrub to B|613706 kg/h, −27°C at reference, B outlet −53°C target|net mass ratio fixed on turndown|
|Liquefier and subcooler|−80 and −155°C reference. Assume zero pressure drop throughout first thermal study|OGJ targets, 62 vs 60 bar mismatch retained|
|PR|65/35 wt% C2/C3. 21/8.7/3.3 bar early pressure test|parallel A/B cold returns to side inlet and low stage|
|LR|5/90/5 wt% C1/C2/C3. 20/4 bar early pressure test|single train|
|SR|50/40/10 wt% C1/C2/N2. HAV local HP/LP proxies 43+1.01325 and 3.1+1.01325 bar|two compression sections|
|Water|6°C nominal with 3–9°C disturbance. Flow or bypass is manipulable|never control inlet temperature|

The temperature and pressure references are tests, not required outcomes except product target. Circulation, intermediate temperatures and cycle pressures may be decision variables with explicitly identified bounds. Site design comparisons retain their original labels. This is a four-component surrogate. Heavier species, freezing and trace contaminants are outside its predictive range.

## Evidence review

The PR stage A, B and combined inflow-minus-outflow discrepancies are +23.928889, +12.704444 and +36.633333 kg/s respectively on a literal E.5 interpretation. Instrument locations, unlisted outlets or simplifications could matter. These are inconsistencies in the extracted model boundary, not a diagnosis of a plant leak. The design flows will be checked independently from the closed calculation. Main benchmarks are 65/32/65 MWe, approximately 150 MW compression, 4.3 Mt/y LNG and the 243 kWh/t vendor claim. These are different conditions and bases.

## Reproduction

Read PROGRESS.md first. All generated numbers live in results. Each phase checkpoint is cumulative. Status applies to the purpose stated in the register. No new model output is a Confirmed plant quantity.

## B | Property model and validation

The task is to recover phase changes and heat loads on one enthalpy scale. In thermo.py, use aᵢ = 0.45724(RTcᵢ)²/Pcᵢ [1+κᵢ(1−√(T/Tcᵢ))]² and bᵢ = 0.07780 RTcᵢ/Pcᵢ. κ = 0.37464 + 1.54226ω − 0.26992ω². With kᵢⱼ=0, a=(Σxᵢ√aᵢ)² and b=Σxᵢbᵢ. Solve P=RT/(v−b)−a/[v(v+b)+b(v−b)]. Cardano roots above b give candidate phases. Choose the minimum residual Gibbs energy for the feed. With A=aP/(RT)², B=bP/(RT), L=ln[(Z+(1+√2)B)/(Z+(1−√2)B)]/(2√2), equilibrium follows from

    ln φᵢ = bᵢ/b (Z−1) − ln(Z−B) − AL/B (2√(aᵢ/a)−bᵢ/b)
    Hʳ = RT(Z−1)+(T da/dT−a)L/b
    Sʳ = R ln(Z−B)+(da/dT)L/b

Two Wilson-seeded stationary tangent-plane trials test whether another phase lowers Gibbs energy. This is a local stability screen. For a negative stationary distance below −1e−10, update ln K = ln φˡ − ln φᵛ until the largest present-component change is below 2e−10. Conservation gives Σzᵢ(Kᵢ−1)/(1+β(Kᵢ−1))=0. A safeguarded Newton step solves for β. A single-root Z threshold of 0.45 is only an indicator in stored fields. A single supercritical phase has no defined quality. No solids, liquid-liquid splits or pure-fluid saturation inversion.

The ideal part integrates the stored dimensionless Helmholtz derivatives. Cp⁰/R = 1 + logtau + Σn u² exp(−u)/(1−exp(−u))² with u=θ/T, plus −Σn j(j+1)(T/Tc)^j for the nitrogen power terms j=1…3. Subtract pure reference values and add −RΣx ln(xP/P°) per phase. Different reference conventions in HEOS cancel in changes at fixed composition. The code uses the same ideal family as HEOS, so this comparison chiefly tests residual properties, flash and implementation. It is not independent experimental validation.

### Results against CoolProp 8.1.0 HEOS

24 unforced PT states, no reference call failures. Maximum absolute relative errors in percent, with unrounded individual states, absolute errors and HEOS quality in results/validation.json.

|Fluid|Cases|Δh|Δs|Molar density|
|---|---:|---:|---:|---:|
|Methane|6|7.0204|0.5357|12.5172|
|Feed|7|6.9712|1.3110|12.0111|
|PR|4|7.5750|4.4857|7.1124|
|LR|3|1.7049|1.1364|9.2120|
|SR|4|5.6730|0.7295|165.1806|

**Failed phase prediction** at 119 K (−154.15°C), 4.11325 bar SR. HEOS predicts 0.0258467 mol vapour fraction, PR a dense single phase. The resulting bulk density error rules out receiver sizing or phase-margin assurance from this model. The errors are retained. Do not treat this as a validated plant digital twin. Four inverse tests returned T within 3.4e−10 K (PH) and 4.9e−11 K (PS). Maximum |dh/dT−T ds/dT| was 1.54e−7 J/(mol K). The reference set's maximum phase reconstruction residual was 2.23e−16 mole fraction and ln fugacity residual below 9.82e−11.

### E.5 energy audit

For each table stream, sum m(hin−hout) with the declared scenario pressures and compositions. J03 supplies no complete thermodynamic state for this audit. The conditional heat residuals are +98.7720 MW for A, +10.7828 MW for B, −3.4026 MW for SW1, and −55.6164 MW for SW2 (assumed 4 kJ/kg/K water). At 21 bar and 12°C the model predicts partially condensed PR. Do not use E.5 for a UA fit. Compare results/E5_energy.json. These are stream duty differences, not enthalpy-flow balances of an open manifold with mismatched mass rates.


## C1 | Feed seawater cooler • partial 12-step review

1–3. At design gas goes from 30 to 12°C at 62 bar. Q = F Δh = 8.216835 MW. Water rises from 6 to 16°C. No phase change predicted for the gas here. Countercurrent Q = f UA ΔTlm, with f a hypothetical continuously selectable fraction of online area. Installed UA 0.88 MW/K is a scenario, not fitted. Use a terminal LMTD model for this single-phase cooler. At fixed f and water flow solve directly for outlet temperature by Brent iteration.

4–6. Disturbances are feed rate, inlet temperature and sea temperature. Manipulate water flow and online area. Control gas outlet with area and use a high water-outlet-temperature override to increase flow. The second actuator may not exist at site. A fixed-area implementation needs separate feasibility checks.

7–8. Minimize kg/s seawater as a local utility proxy. Water 100–1200 kg/s, fraction 0.5–1, each approach ≥2 K, gas ≤12°C and water ≤16°C. The utility and approach limits are assumptions. The inlet sea temperature is always exogenous. At optimum select the least duty satisfying the gas limit. This permits algebraic elimination of gas temperature. The logarithm is restricted to the positive terminal interval. The reported online fraction trims excess capacity exactly.

9–11. C1_contour.png and C1_cost.png show operation and the full-bank slice. CasADi/IPOPT, three starts, tol 1e−9, cap 300 iterations. All converged. Nominal 205.420864 kg/s and f=0.988936. A scalar constraint intersection differs by under 2e−7 kg/s. The cold and hot gaps are 6 and 14 K. The computed water cap is exceeded by less than 1e−8 K from solver relaxation. Re-solving the duty with that conductance recovers 12°C. The full-bank contour need not pass through the exact trimmed point.

12. Both temperatures are active, leaving zero economic DOF locally. No nullspace selection applies there. C1.json gives six disturbance reoptimizations, ±10% water responses, fixed-input losses where feasible and null otherwise. At 9°C intake, installed UA cannot reach the specified outlet within the flow bound. Do not force the target at that condition. Detailed dynamic actuator tests remain open.


## C2–C5 | Segmented thermal designs • partial

1–3. Use the declared basis. The tested design pressures in bar absolute are PR 26/8.7/3.3, LR 20/2.6 and SR 44.01325/15/2.5. These are an alternative engineering scenario, especially the SR suction, not measured conditions. Adopt A/B/L/S returns of −7/−32/−56/−83°C. NG follows 12 → −21 → external −27 → −53 → −80 → −155°C. All HP refrigerants enter A at 12°C. LR and SR continue through B with the same intermediate targets as the other HP streams. SR continues through L and S. Return refrigerant boils while cooling the HP supply and the load. Never use a zero-gap conductance.

Solve the coldest duty first and work upstream. For each bundle, external load = Σ m(hin−hout) excluding that bundle's own HP pass. Refrigerant rate equals external load divided by (hreturn−hHP,in + specific expander work). This eliminates each circulation tear algebraically. The end letdown enthalpy is hHP,out minus recovered specific work. In each segment impose linear interpolation of hot temperatures in a common coordinate, flash each hot stream, sum incremental loads and solve the cold PH flash at the accumulated duty. The common coordinate is a design assumption on heat allocation, not a local film model. Size against the coolest hot path at each node using ΣΔQ/ΔTlm. Report distance as heat fraction from the cold end. The minimum over paths is conservative for unequal hot temperatures.

Use 96 intervals and check 24, 48 and 192. The design UA is calculated from the synthetic profile. It is not a manufacturer value or a regression. Hold circulation and that UA fixed, perturb the common hot outlet, calculate the cold outlet by energy balance and find the zero of UArequired−UAdesign. This is local self-consistency, not independent validation. S holds the design specific recovery for this isolated check.

4–8. Throughput, gas composition, inlet temperatures and seawater are disturbances. Candidate actuators are PR branch valves at A and B and LR and SR flow and pressure setpoints at L and S. Pair outlet and superheat limits with compressor speed and flow trim subject to selector review. A pressure shared by parallel branches is one degree of freedom. Duty alone is not an economic objective. Use joint net shaft work with ≥2 K gap and ≥2 K superheat, positive flow and the motor limits. Duplicating a local PR power charge across parallel bundles would double count.

9–12. Thermal profiles and fixed-UA root checks computed here. Local economic surfaces, joint optimization, loss comparisons and tuning are separate checks. The thermal results alone do not complete the twelve steps.

|Item and stage|Cold circulation kg/s|Duty MW|Min gap K|Design UA MW/K|Fixed UA outlet error K|
|---|---:|---:|---:|---:|---:|
|C2 A|52.87883|21.69459|5.82602|1.63735|1.02e-08|
|C2 B|47.44659|22.17821|3.02371|3.39546|7.38e-14|
|C3 A|275.57598|113.06053|5.82602|10.28015|4.65e-09|
|C3 B|113.14366|52.88735|3.02371|5.68299|-1.31e-08|
|C4 L|154.30127|77.47384|3.00000|13.10308|1.58e-13|
|C5 S|130.24473|78.53727|2.91226|9.15328|-7.87e-09|

## C6 | Four seawater services

PR condensation, LR aftercooling and both SR coolers are collapsed to one service per discharge. For each, compute mΔh and assign water flow using a 6 K rise. Each of 97 nodes flashes the refrigerant and uses water energy balance. See balances.json water entries for profiles, pinch and design UA. The controlling variable is coolant flow, with a 6 K refrigerant outlet approach scenario. Sea temperature is a disturbance. Cooling-water pump cost and off-design UA are unresolved.

## C7 | Compressor trains

W=m(h(Pout,sin)−hin)/ηs with ηs=0.82, motor efficiency 0.97, both assumed. The PR low-stage gas mixes by enthalpy with the A return. LR is an equivalent adiabatic stage. SR is intercooled. Suction drum dry checks and motor comparisons apply. Use speed for circulation or suction pressure with an override for driver load. Actual maps, surge line and speed-to-flow relations are absent. See integrated.json discharge temperatures, powers and pressure order in assumptions.csv.

## C8 | Expansion and level valves

Isenthalpic flash through each pressure reduction. The ledger C8 entries report h errors and the valves object reports pressure drops and molar qualities. An isolated valve has no economic DOF when flow and pressure boundary conditions are assigned. Flow controller openings require a hydraulic model. No level-valve Cv or pressure losses are known. A hot-line ratio valve is separate from a cold JT valve.

## C9 | SR liquid expansion

From HP liquid, recover 0.76 times the isentropic enthalpy drop to 10 bar then throttle to the LP header. Both efficiency and intermediate pressure are assumptions. The expansion reduces compression-equivalent work by 0.592815 MW on the base. No independent optimization with assigned pressures. End LNG expansion is outside the fixed boundary. No LR or PR expander inferred.

## C10 | Receivers and knockout drums

Equilibrium at specified T,P fixes phase flows. The S.LP receiver accounting in balances.json sends both phases back to the same modeled cold path. The equilibrium split is diagnostic. Actual receiver routing and holdup are not known. No liquid enters the modeled compressors. Suction vessels have zero steady drain in this state. Future level control would manipulate a drain or transfer valve. No unconstrained steady optimization assigned.

## C11 | Ratio locations, initial design

R1 measures NG leaving B, sets LR through one HP inlet valve before L. R2 measures NG leaving L, sets SR through one HP inlet valve before S. Use the measured refrigerant as the inner flow feedback. Both aim to anticipate a duty change. Each is a closed-loop circulation with its own return, not a fresh addition. J03 p.10 and HAV pp.9–10 support the flows, not the valve tags or ratio practice. The valves are ideal flow actuators with no modeled pressure penalty. R1 and R2 at this design are 0.905131 and 0.764016 kg/kg approximately, exact values in ratios.json. These are not tuned site setpoints.

R3 references combined PR return mass flow. One valve on the hypothetical System 27 line feeds the PR manifold. If z27 differs from zPR, simultaneous fresh flow and equal bulk purge would change inventory composition as dNi/dt = n27 zi,27 − npurge zi,PR. Without an independently verified balancing outlet only zero is sustainable. Lock shut at R3=0. For a verified selective loss, use replacement equal to component loss, with composition and level supervision. Otherwise more than one independent make-up or removal may be required. No line identity, flow capacity or measurement is asserted. A zero ratio is not evidence of SOC performance.

## D | Integrated reference scenario

The stream ledger is balances.json. Every internal ID has one producer and one consumer. The unit entries carry explicit mass, component and enthalpy residuals. An external scrub transfer closes the two external ports and is not counted as refrigeration duty. Water is booked as a positive utility heat export. Positive shaft work enters. Loops are eliminated in an exact triangular order for prescribed temperatures, with forward recompression and enthalpy mixing after reverse circulation solution.

|Quantity|Computed design result|
|---|---|
|Overall mass, energy residual|0 kg/s, −8.327e−11 MW|
|Largest absolute unit residual|5.69e−14 kg/s, 8.03e−10 MW|
|PR / LR / SR net energy residual MW|−1.622e−9 / +6.993e−10 / +9.475e−12|
|Motor demand MW vs rating|53.198 / 27.270 / 47.701 vs 65 / 32 / 65|
|Suction volumes m³/s vs vendor design|27.03 / 34.81 / 38.36 vs 36 / 42 / 42|
|Net shaft work|123.7311 MW including SR work credit|
|Thermal duty of external scrub boundary|4.03682 MW net enthalpy removal|
|HP production|170.47389 kg/s at −155°C, equivalent to 5.37606 Mt/y for 365 continuous days|
|Specific net shaft work|201.613 kWh per HP tonne|

The calculated gross motor total is below the approximate 150 MW estimate. The annualized stream exceeds 4.3 Mt/y. No availability or end-flash yield was fitted to reconcile them. A constant-pressure path and high-pressure tonne denominator reduce apparent energy relative to the vendor value. Only the three electrical ratings have been checked as maxima. No proof of feasibility inside compressor maps or of thermal performance on installed hardware. All results here are conditional simulations.

## E | Reduced joint optimization

### Problem and degrees of freedom

Feed, scrub split, four hot targets, closed-loop blends and all cycle pressures except the SR intermediate are fixed. The search uses four effective circulation coordinates and one interstage pressure. The four outlet balances replace independent circulations by dry return temperatures. Four common-return restrictions and pressure/temperature specifications are already imposed by construction. Inventory-only actions are absent. Equivalently start with four circulations, four returns and one pressure, subtract four energy balances and retain five. This is a count for the reduced thermal problem. Parallel split valves follow assigned duties. It is not a plant-wide actuator census. There is no cost for area in this design comparison.

The objective is total shaft demand minus recovered power. Limits are 2 K superheat and minimum approach, strictly positive flow, B07 ratings divided through motor efficiency as electrical limits, 12–26 bar SR interstage, at least 2 K intercooler sensible cooling, R1 100–200 and R2 85–175 kg/s. Ratings are sourced. Other limits are screening assumptions. Precheck cold end feasibility from the JT states. For each remaining internal point enforce h_cold ≤ h(P_cold,min T_hot−2 K). This works because stable enthalpy increases with temperature at fixed pressure. Tighter phase-margin requirements can materially change the results.

CasADi 3.8.2 with IPOPT, tol 1e−8, acceptable_tol 1e−7, 140 iterations, bound relaxation disabled. Four starts. Differentiate smooth Chebyshev interpolants of single-phase properties and work. Use 7–11 nodes per dimension generated from this EOS. The stored solution is re-evaluated with direct flash and compression, including 192 intervals per bundle versus 36 in the NLP. No interpolation of a published plant datum. Component, energy and connectivity tests are in optimum_balances.json.

### Results and checks

|Case|Net MW|Interpretation|
|---|---:|---|
|Reference|123.731075|Chosen design temperature scenario|
|Fixed six cryogenic UAs|122.353969|SR intermediate pressure 25.446331 bar. All six reconstructed UAs unchanged. Water coolers remain ideal outlet specifications|
|First three starts|122.076564|Local minimum on A superheat bound|
|Best of four, direct replay|122.033442|Redesigned heat-transfer allocation. 198.847 kWh/t HP. Interstage 25.199368 bar|

The selected design needs 1.79582 and 11.35982 MW/K for A NG and A MR instead of 1.63735 and 10.28015. L and S require 13.19834 and 9.28330. This is not a retrofit prediction. Motor inputs are 52.8903, 27.2610 and 46.2647 MW. Total balance error −9.28e−11 MW, maximum absolute unit error 7.78e−10 MW. Direct work is 2.54e−8 MW below the surrogate result. Replayed minimum gaps are 2 K in both A paths, L and S, and 3.02371 K in B. No claim of global optimality or full machine feasibility.

|Active bound|Return °C|Signed IPOPT multiplier MW/K|Proposed final element|
|---|---:|---:|---|
|A warm gap|10.0000|+0.00577646|PR intermediate branch flow valves with split trim|
|B dry return|−36.1014|−0.01033982|PR low branch flow valves with split trim|
|L warm gap|−55.0000|+0.04316485|LR inlet flow valve through R1 demand selector|
|S warm gap|−82.0000|+0.17740619|SR inlet flow valve through R2 demand selector|

Positive denotes an upper bound on the return temperature, negative a lower bound. The duplicate A terminal minima map to one common constraint. The C2_C3 and C4_C5 grids agree within 5e−9 MW. The S/pressure grid minimum is 0.000146 MW above the continuous minimum. See grid_checks.json. Figures are two-coordinate slices of the coupled objective in effective setpoints. Individual traces in the lower cost panels are scaled by each line's largest absolute value. Constant constraints and fixed coordinates are checked separately.

### Coupling screen

Price each change of circulating mass with a finite difference of the remaining blocks' net work per kg/s. Hold all other coordinates at the joint solution and minimize the block's direct shaft work plus the priced flow on its feasible return interval. B is charged its low-stage work, L its compressor, S its compression less recovery. Slopes use 0.001 K steps clipped to the bounds. Each row shows the selected return °C.

|Interface|Price MW/(kg/s)|70%|100%|130%|1% screen|
|---|---:|---:|---:|---:|---|
|B → A|0.00076485|−36.1014|−36.1014|−36.1014|unchanged|
|LR → precooling|0.15614147|−55|−55|−55|unchanged|
|SR → L and precooling|0.26889620|−82|−82|−82|unchanged|

These three constrained slices do not establish additivity. For example, changing SR circulation changes the load in all upstream blocks. Keep the joint function. Interstage NG temperature prices, water and external scrub interfaces remain outside this limited screen. See coupling.json.

### Additional thermal tests

The original pressure screen in fixed_cores.json yields LR return β=0.980613 at −56°C and an SR cold-end approach of −0.082801 K for the assumed composition. The cross is a rejection test only. No conductance is assigned at a cross. This is a mismatch between combined assumptions, not evidence of a real temperature cross. The file also includes each isolated bundle's ±0.2% flow and external-load responses at fixed locally calculated UA with 24 intervals. For example a +0.2% flow change lowers L and S hot outlets by 0.02957 and 0.04561 K respectively.

## F | Proposed control structure and tests

### Ratios and active constraints

Use mass flow signals. The local NG reference for each of R1 and R2 is the 170.473889 kg/s flow downstream of the scrub in the nominal scenario. Command one HP valve per flow. The earlier C11 design ratios belong to fixed reference cores. The annotated figure shows the **redesigned** nominal solution. Real valves would consume pressure head and require sizing. No such head or Cv was inferred.

|Station|Measured reference|Flow manipulated and setpoint|Balance and action|
|---|---|---|---|
|R1 before L|B outlet NG|LR valve, 153.46139 kg/s, ratio 0.90020468|return through L to LR train. Load anticipates NG and SR duty|
|R2 before S|L outlet NG|SR valve, 129.63454 kg/s, ratio 0.76043633|return through S to SR train. Load anticipates final subcooling|
|R3 into PR|Combined PR return|Proposed System 27 valve, 0 kg/s, ratio 0|no continuous removal supported. The balance forces closure. No economic DOF|

Set flow demand to ratio × measured NG, with the inner PI manipulating the single valve. Where a small warm-end gap requires more refrigerant to lower return temperature, select the higher demand. Limit demand from above on low suction superheat. Rate-limit, track the selected signal and provide anti-windup. If selectors conflict or a driver saturates, reduce throughput rather than bypass a constraint. Product temperature trim would bias SR demand or train speed, subject to these same limits. The reduced computation imposes product temperature, so a separate temperature loop has not been demonstrated dynamically. Coordinate A branch splits with A warm approach. At the cold-water case A switches to its minimum superheat. B remains on superheat. Close the SR intermediate pressure loop on the modeled compression split, with hardware availability unresolved because two casings need not have independent speeds.

### Disturbance results

Flow ±10%, inlet 27/33°C, seawater 3/9°C, and ethane 0.052/0.062 with methane adjusted by the opposite increment. Only the seawater range has site-specific literature support. The composition bracket is an assumed experiment. Two IPOPT starts per disturbance. Loss means increased net shaft MW at the same condition. Ratios matching the optimum within 2e−9 are assigned zero. A fixed-ratio test reoptimizes other coordinates, so the loss is a lower bound for an implemented controller.

|Disturbance|Optimal MW|R1|R2|Both nominal ratios held|
|---|---:|---:|---:|---|
|Reference|122.03344|0.900205|0.760436|0 MW|
|90% / 110% feed|109.83010 / 134.23679|0.900205|0.760436|0 MW|
|27 / 33°C feed|122.03344 / 122.03344|0.900205|0.760436|0 MW|
|3 / 9°C sea|120.19469 / 124.03199|0.900205|0.760436|0 MW with warm-case relaxation|
|Lower ethane|122.55979|0.904181|0.766144|infeasible|
|Higher ethane|121.51024|0.895862|0.754902|+0.296448 MW|

The 9°C case cannot meet C1's 12°C limit. Only for the relaxed investigation pass the best C1 outlet, 12.374466°C, into A. This case is infeasible under the original specification. The gas cooler absorbs the inlet temperature disturbance in other cases. Water pumping is absent from net work. The favorable throughput result follows from allowing UA to be redesigned and fixed hot targets. It cannot demonstrate performance of fixed hardware.

At lower ethane, either fixed ratio on its own was infeasible, with respective best reported violations 0.003976 and 0.005707 kg/kg. Warmer returns would violate the minimum approach. At higher ethane, holding R1 alone costs 58.30 kW, R2 alone 273.78 kW. Prefer composition scheduling or feedback trim to two fixed ratios over the whole trial set. Zero R3 loss only follows from a closed inventory model. No result for a positive external loss is available.

### SOC after constraint selection

Four active constraints leave one free pressure. For y = [Pmid, dF, dTin, dSea, dxC2], normalize each measured disturbance around nominal by its trial amplitude (10% of feed, 3 K, 3 K, 0.005 mole fraction). Use centered optimal changes as columns of F. Solve HF=0 with pressure coefficient one. The row is approximately [1, 0, 0, −0.54830916, 0], exact entries and nullspace residual in soc.json. The equivalent pressure setpoint is 25.199368 + 0.54830916 dSea bar. The disturbance is measured, never manipulated.

Holding just 25.199368 bar loses at most 2.457 kW in the tested cases. The combination reduces that to about 0.000202 kW on the same fitting scenarios. Differences this small are below modeling uncertainty. The active branch is chosen separately at each condition, effects of measurement errors are absent, and there is no independent test set. A fixed pressure is the simpler candidate. These results do not authorize a plant control change.

### Dynamic illustrations

The thermal examples use the local fixed-UA sensitivities about the reference cores. R1 and R2 test only inner flow loops about the redesigned rates. Assume a delayed fractional inflow command u, nominal rate m₀ and inventory deviation ΔM. Integrate dΔM/dt = m₀ u(t−θ) − ΔM/τ and Δy = k ΔM/(τm₀). This single mixed inventory gives the first-order lag. An area or valve position response, process pressure dynamics and actual inventory data are not available. Illustrative (τ,θ) in seconds are (40,5) for C1, (120,15) for each cryogenic path and (5,1) for both inner loops. The step is the output equivalent of a 0.05% thermal flow movement or 10% ratio-loop flow change. Commands are limited to ±25% with conditional integration.

SIMC uses τc=θ. For ZN solve arctan(ωτ)+ωθ=π, use signed Ku=√(1+(ωτ)²)/k and Pu=2π/ω. Compare PI to PI with derivative zero. Euler integration uses θ/40 over 14τ. Time-integrated absolute error divided by the step magnitude, SIMC versus ZN, was 10.932 versus 15.464 s for C1, 32.795 versus 46.391 s for each isolated bundle, and 3.025 versus 2.441 s for each inner flow loop. Coincident values reflect identical normalized dynamics. See tuning.json for gains, overshoot, command and inventory traces. R3 is inactive. Coupled controller interactions and equipment-specific holdups remain unverified.

## G | Audit and remaining work

### Evidence coverage

assumptions.csv has 52 grouped rows, 2 Confirmed, 14 Partial, 36 Unconfirmed, no equipment parameter fitted to plant data. Each primary input group counts once per applicable item below, with the full list for recounting. The common EOS inputs, numerical settings, dynamic assumptions and inherited upstream streams are excluded from the item counts. A rating is confirmed for its intended electrical use. A reference pressure or composition transferred to the present period is at most Partial.

|Equipment|Confirmed|Partial|Unconfirmed|Direct input groups counted|
|---|---:|---:|---:|---|
|C1|0|4|7|feed, feed_x, feed_T, feed_P, water_T, water_cp, C1_UA, C1_bank, C1_water, C1_water_cap, gap_min|
|C2|0|6|4|feed, scrub_out, scrub_cut, feed_x, PR_wt, feed_P, scenario_pressures, targets, gap_min, superheat_min|
|C3|0|4|3|PR_wt, LR_wt, SR_wt, scenario_pressures, targets, gap_min, superheat_min|
|C4|0|5|4|feed_x, feed_P, targets, LR_wt, SR_wt, scenario_pressures, gap_min, superheat_min, R1_limits|
|C5|0|4|6|feed_x, feed_P, targets, SR_wt, scenario_pressures, gap_min, superheat_min, R2_limits, eta_expander, expander_out|
|C6|0|1|5|water_T, water_cp, water_approach, C6_SW_rise, C6_intercool_min, scenario_pressures|
|C7|1|3|5|PR_wt, LR_wt, SR_wt, driver_ratings, eta_compressor, eta_motor, scenario_pressures, superheat_min, SR_mid_bounds|
|C8|0|3|2|scenario_pressures, PR_wt, LR_wt, SR_wt, pressure_loss|
|C9|0|1|3|scenario_pressures, expander_out, eta_expander, SR_wt|
|C10|0|3|2|scenario_pressures, superheat_min, PR_wt, LR_wt, SR_wt|
|C11|0|2|3|R1_limits, R2_limits, R3_limit, feed, scrub_out|

### Selected parameter sensitivity

Changes are in MW relative to the 122.033442 MW reduced design, except the C1 UA row which reports the local minimum water rate. Each composition trial multiplies one selected feed fraction, then redistributes the remaining fractions proportionally. Percentage perturbations of water and inlet temperature use their displayed Celsius values as explicit test spans. For the gap and superheat rows the screening limit itself changes. Two starts per perturbation. Results are conditional on the trial solver and sampled thermal checks.

|Input|−10%|+10%|
|---|---:|---:|
|feed|-12.203344|+12.203344|
|feed_T|+0.000000|+0.000000|
|water_T|-0.368978|+0.377983|
|gap_min|-0.045274|+0.045265|
|superheat_min|-0.002077|+0.002059|
|eta_expander|+0.155920|-0.155540|
|P_PR_H|PR high-pressure supply not fully condensed|+3.552270|
|P_PR_M|+2.866535|wet suction|
|P_PR_L|+1.670288|cold end below required approach|
|P_LR_H|+0.113631|+0.321754|
|P_LR_L|+1.702835|IPOPT no solution|
|P_SR_H|+1.446513|+0.205454|
|P_SR_L|+2.047589|reject 384-interval gap|
|feed_xCH4|-10.507922|input has insufficient propane for assumed scrub|
|feed_xC2|+0.554216|-0.550840|
|feed_xC3|+0.537269|-0.533896|
|feed_xN2|+0.166541|-0.166089|
|C1_UA|273.417670 kg/s|205.420864 kg/s|

Read audit.json after sensitivity.json. The 2.75 bar SR trial passed at 96 intervals within solver tolerance but fell to 1.997546 K at 384 intervals. Treat that trial as rejected. The nominal design still reaches 2.000000 K on the finer mesh. Wet suction, a rejected phase state or an optimizer failure is a failed trial, not an impossibility proof. Large feed composition changes are numerical stress tests.

### Supervisor review

|Question|Outcome|
|---|---|
|Can an engineer reproduce calculations?|Python dependencies pinned. Run from the extracted root with the command in PROGRESS.md. The numerical tables and figures are generated. The narrative and documentary record are curated separately|
|Does the reference network close?|53 stream IDs, 32 unit or boundary entries. All internal streams have one producer and one consumer. Unit, loop and overall residuals checked independently. These do not cure the source-table discrepancy|
|Are plant values traceable?|The source register identifies full text and explicit scope. Some data are table fragments rather than full quote pairs. Missing operating data and exact pressure convention are marked. No repository material outside the specified papers was used|
|Do constraints hold?|Positive design node gaps, dry compressor inlets and electrical power margins at reference and nominal candidate. The SR reference validation failure, missing maps and unknown actuator authority prevent plant qualification|
|Is seawater a disturbance?|Yes. A relaxed feed target is explicitly identified for hot intake|
|Are controls executable at site?|Conceptual pairings only. The SR interstage actuator, valve pressure drops, cold-end inventory control, parallel split actuation, commissioning data and System 27 line list need confirmation|
|Are all twelve steps complete for every item?|No. C1 and the coupled cold end have the most coverage. C6–C10 are chiefly balance models. C11 is a conditional design. Local economic surfaces do not establish stand-alone optima. Independent controls for pressure, all level dynamics, compressor maps and an installed-plant coupling analysis remain open|

### Files to inspect first

- results/validation.json and E5_energy.json record the largest model-data conflicts.
- results/balances.json and optimum_balances.json give each stream, connected unit and loop. integrated.json contains the equivalent merged diagnostics. Use C2 through C5 JSON files for individual branch profiles.
- results/optimum.json, fixed_cores.json, grid_checks.json and coupling.json distinguish area redesign, pressure operation and price tests.
- results/ratios.json is the unoptimized reference. The proposed design ratios are in optimum.json and figures/ratio_control_locations.png. Disturbances and hold tests are in soc.json.
- results/audit.json reports the final residual and mesh checks. Only nominal and the raised SR case underwent the extra 384-interval replay.

### Limitations and next evidence

Resolve the SR composition basis, receiver routing and phase mismatch first. Obtain a common-date stream sheet, post-treatment composition limits, compressor curves, exchanger area and branch allocations, pressure drops, cooling-water permit, actual valve capacities and System 27 transfer and return P&ID. Then replace the fixed targets with a hydraulic and thermal operating model and redo optimization and SOC. Missing ±10% reoptimizations remain marked open in the CSV. Process gains and lags need operating data for a commissioning design. Do not apply the proposed settings to a plant.

The network was initially unavailable to local Python. Access was granted for the turn. PyMuPDF, Numba and CoolProp were installed in the working environment. CasADi/IPOPT was available. All 13 specified PDFs opened, but some external literature and permit links were unavailable. The software dependency installer did not emit individual wheel URLs. No source PDFs, private background brief, installed binaries or external research cache are redistributed. The archive contains the complete model work folder, with source locators and hashes.
