# MFC-25 v0.2 | TA2627.01.038

This is an independent engineering scenario for Hammerfest LNG System 25. For the control decision see [Decision for the control study](#decision-for-the-control-study). The [operating tests](#installed-area-operating-test) keep the six cryogenic conductances fixed. [Supervisor review](#supervisor-review) lists the unfinished work. Calculations are conditional on the equipment assumptions in this archive.

## Frozen plant basis

Keep the v0.1 nominal temperatures, pressure scenario, HP LNG product boundary, component order and inventory assumptions in METHOD_v01.md, section “Basis frozen before equipment design” and tables C2–C5. Use results/basis.json for unrounded conversions. Feed 627101 kg/h, reduced to 613706 kg/h at the B inlet by an external equivalent propane cut. PR pressures 26/8.7/3.3, LR 20/2.6, SR 44.01325/15/2.5 bar absolute. This is a research scenario. SR intermediate pressure is free for optimisation. Cooler outlet targets are 12°C for NG and sea inlet plus 6 K for the refrigerants. Sea inlet is a disturbance. The reference PR A, PR B, LR and SR return temperatures are −7/−32/−56/−83°C. The nominal hot targets are −21/−53/−80/−155°C. A 6 K external temperature change occurs at the scrub. Zero pressure losses remain an assumption. Net shaft power excludes end flash and generation.

Pressure is bar absolute in inputs and Pa in the cubic. Temperatures are K internally and °C in stream tables. Mass and molar rates are kg/s and mol/s, compositions mole fraction. Pure ideal gases have h=s=0 at 298.15 K and 1 bar. Keep ideal mixing entropy and thermodynamic departures. Convert weight percentages by dividing each by its molar mass and normalizing. Apply the following change to **all** fluid calculations.

## B | Thermodynamics revision

The validation question is whether the SR phase discrepancy comes from phase selection or the mixture model. With all interactions set to zero, compare this code to an independent PR implementation. Test a second implementation of vapour tangent-plane minimization using six simplex searches and a polynomial root solver at the suspect state. The results are in SR_diagnosis.json.

Retain PR76 and all ideal heat capacities. For square-root pure attractions fᵢ, define aᵢⱼ=(1−kᵢⱼ) fᵢ fⱼ, a=xᵀaᵢⱼx and b=Σxᵢbᵢ. k is symmetric, constant and zero on the diagonal. The chemical potential uses 2Σxⱼaᵢⱼ/a instead of the geometric special case. The derivative da/dT = 2ΣᵢΣⱼ xᵢxⱼ(1−kᵢⱼ) f′ᵢ fⱼ propagates into both H and S departures. The RR balance, stability trials, ideal reference corrections and phases follow thermo.py. Every compiled call receives the actual matrix, avoiding stale cached coefficients.

For each measured binary, solve log xᵢφᵢˡ = log yᵢφᵢᵛ simultaneously for log pressure and vapour log odds using the general cubic roots. Start from pure-component Wilson estimates. Reject a trivial or reversed root and require a maximum log residual below 1e−8. Fit one constant per pair on log(Pcalc/Pobs) by nonlinear least squares with bounds −0.1…0.2 and xtol/ftol 1e−11, gtol 1e−10. This balances fractional pressure errors and does not use the measured vapour composition as a target. No ternary HEOS result or plant observation enters the regression.

N74 at 110 and 115 K trains nitrogen/methane. Test it on 120 K and the eligible V07 methane/nitrogen cases. For nitrogen/ethane and methane/ethane train on eligible V07 temperatures above 160 K and test at the lower temperatures. See data/, sources.md, binary_regression.json for exact observations, predictions, residuals and leave-one-out trials. The ranges are sensitivity checks, not confidence intervals. The nitrogen/ethane pair has only one independent held-out observation here. Extrapolation to colder ternary mixtures remains uncertain.

The source pressure test uses 4.11325 bar absolute, obtained by adding 1.01325 to the approximate 3.1 barg. That test does not establish compressor suction or the plant's complete pressure profile. Historical tables in METHOD_v01.md must not be used as v0.2 calculations.

<!-- results -->

## Decision for the control study

Use the **fixed cryogenic exchanger** case for the first two mass-ratio references. The optimum changes when new heat-transfer areas are allowed. Keep the third valve shut in this model. A positive flow would require evidence for a component-balanced withdrawal. The remaining results are predictions under explicit assumptions. They have no status as field setpoints.

The plant boundary starts after pretreatment. Gas passes a seawater cooler and plate-fin precooling A, crosses an external scrub and fractionation boundary, then passes B, coil-wound liquefaction L and coil-wound subcooling S. Export is high-pressure cold product. Expansion of that product, nitrogen rejection, end flash, pretreatment and power generation are outside. J03 Fig. 3.2 supports separate gas and refrigerant paths in A and B. Use distinct bundles with common manifolds. The shorter OGJ account leaves column placement less clear. HAV establishes an SR receiver and expansion route. Its operating pressures are local observations. See sources.md for evidence and disagreements. The calculation does not establish the as-built valve routing.

|Nominal problem|Net shaft MW|SR intermediate bar(a)|LR/NG|SR/NG|
|---|---|---|---|---|
|Reference design|125.074295|15.00000|0.9092780|0.7817708|
|Six conductances and evaporation pressures fixed|123.667234|25.44685|0.9092780|0.7817708|
|Five-variable thermal redesign|123.335609|25.19960|0.9042743|0.7780313|

## A | Inputs and evidence

Order is methane, ethane, propane, nitrogen. The feed is a generic four-species composition applied to early design rates. The scrub removes only an equivalent net propane flow of 3.720833 kg/s. Its outlet is assigned a 6 K temperature drop. No C4+, column mass transfer or purity guarantee is represented. Component molar rates follow nᵢ = m xᵢ / ΣxⱼMⱼ. For SR, xCH₄ = (50/0.0160428)/(50/0.0160428 + 40/0.03006904 + 10/0.02801348). Other mixtures use the same normalization. See basis.json for the source-table flows before solving new circulation rates.

|Stream ID|bar(a)|°C|kg/s|mol/s|Mole fractions|
|---|---|---|---|---|---|
|NG.in|62|30.000|174.1947|9708.259|0.8880000 / 0.0570000 / 0.0275000 / 0.0275000|
|NG.0|62|12.000|174.1947|9708.259|0.8880000 / 0.0570000 / 0.0275000 / 0.0275000|
|NG.A|62|-21.000|174.1947|9708.259|0.8880000 / 0.0570000 / 0.0275000 / 0.0275000|
|NG.scrub|62|-27.000|170.4739|9623.878|0.8957859 / 0.0574998 / 0.0189732 / 0.0277411|
|NG.B|62|-53.000|170.4739|9623.878|0.8957859 / 0.0574998 / 0.0189732 / 0.0277411|
|NG.L|62|-80.000|170.4739|9623.878|0.8957859 / 0.0574998 / 0.0189732 / 0.0277411|
|NG.S|62|-155.000|170.4739|9623.878|0.8957859 / 0.0574998 / 0.0189732 / 0.0277411|
|PR.0|26|12.000|490.0051|14481.715|0.0000000 / 0.7314327 / 0.2685673 / 0.0000000|
|LR.0|20|12.000|155.0082|5298.439|0.0911793 / 0.8756479 / 0.0331727 / 0.0000000|
|SR.0|44.013|12.000|133.2715|6402.238|0.6487769 / 0.2769147 / 0.0000000 / 0.0743085|

The published E.5 split leaves +23.928889 kg/s at A and +12.704444 kg/s at B, or +36.633333 kg/s across PR. Replaying the rows at the documented proxy pressures yields A, B, SW1 and SW2 residuals of +98.3610 / +10.3400 / -3.4026 / -55.6164 MW in order, positive for excess listed hot duty. E5_energy.json contains the terms. SW2 leaves PR at 10°C while A lists 12°C. These inputs come from a model with uncertain pressure and inventory context. A residual here does not establish a measured leak. Solve each circulation by heat balance instead of copying these rates.

The approximate 43 barg line becomes 44.01325 bar(a) by adding the conventional 1.01325 bar. Retain the digits to reproduce the conversion. Measured accuracy is much lower. LR at 4 bar and −56°C has a calculated dew margin of -0.5109 K. The −155°C product at 62 bar is a trial specification. OGJ describes −155°C at 60 bar before expansion. The model has no pressure drop.
    
## B | Validation results

Use Peng–Robinson for a single fugacity and energy model covering hydrocarbon liquid and vapour. Pressure follows RT/(v−b) − a/[v(v+b)+b(v−b)]. For each composition the physical cubic root has Z>B, with B=bP/RT. Choose the lower Gibbs root for a homogeneous trial. Wilson-seeded tangent plane trials test stability. An unstable state starts a fugacity iteration with the Rachford–Rice sum Σzᵢ(Kᵢ−1)/(1+β(Kᵢ−1))=0 for phase material closure. A single-phase indicator is not a measured vapour quality. Two starting directions cannot guarantee global stability.

With L=ln[(Z+(1+√2)B)/(Z+(1−√2)B)]/(2√2), departures are Hᴿ=RT(Z−1)+(Ta′−a)L/b and Sᴿ=R ln(Z−B)+a′L/b. Ideal terms integrate the fluid-record ideal heat capacities and Cp/T, including −RΣxᵢ ln xᵢ and −R ln(P/P₀) in entropy. Use phase mole weights for mixture enthalpy, entropy and volume. Properties and original record keys are in properties.json. HEOS uses its own residual model. Compare changes relative to each model's same-composition state at 298.15 K and 1 bar to remove arbitrary reference offsets. The following maxima are absolute percent errors. Compare thermodynamic changes per mole. Density is molar.

|Fluid|Checks|Δh %|Δs %|Density %|
|---|---|---|---|---|
|CH4|6|7.020|0.536|12.517|
|LR|3|1.712|1.140|3.016|
|NG|7|6.677|1.482|11.930|
|PR|4|7.575|4.486|7.112|
|SR|4|4.841|1.096|10.617|

|Binary|Train / test|FITTED k|Leave-one-out range|Test pressure AARD, zero → fitted %|Test y MAE|
|---|---|---|---|---|---|
|Nitrogen-Methane|17 / 11|0.03215903|0.031771 / 0.032330|8.431 → 1.442|0.002989|
|Nitrogen-Ethane|3 / 1|0.06539987|0.063366 / 0.067111|39.730 → 2.431|0.001282|
|Methane-Ethane|6 / 5|0.00844460|0.008297 / 0.008599|3.217 → 1.270|0.003509|

The independent CoolProp PR bubble temperature at 4.11325 bar was 121.299 K with zero interactions, against 121.297 K from the custom cubic. Both placed the 119 K SR check on the dense branch. Fitting binary pressures changed the bubble point to 115.973 K, versus 115.578 K from HEOS. At 119 K the predicted vapour mole fraction is 0.0234524 versus 0.0258467, an absolute difference of 0.2394 percentage points. Density error fell from about 165% to 10.617%. The HEOS value still falls outside the leave-one-out corner predictions. Agreement improved without fitting this ternary point. The result remains sensitive to the reference model and the nitrogen–ethane extrapolation.

HAV lists 53/35/11 with no mass or mole basis. Those numbers sum to 99. At its approximate −157°C receiver temperature, the current PR calculation gives vapour fractions of 0.00137 for the J03 basis, 0.00652 for a normalized mass interpretation and 0.06475 for a normalized mole interpretation. The separate 53/36/11 simulation entry cannot resolve the ambiguity. See SR_diagnosis.json for the five hypotheses and six-start checks.

![Bubble and split comparison](figures/SR_phase_check.png)

The following diagnostic keeps the SR return at −83°C. The 384-interval profile is refined at local minima by a scalar search. The measured receiver pressure used as a uniform evaporation pressure would give an internal temperature cross even though the outlet end has a positive gap. A nonpositive gap rejects the heat-transfer design before any logarithmic mean is formed.

|SR bar(a)|Cold terminal K|Minimum K|2 K required|
|---|---|---|---|
|2.5|4.7717|3.0000|pass|
|2.75|4.0394|3.0000|pass|
|3.0|3.3643|2.2692|pass|
|3.3|2.6153|1.3060|fail|
|3.5|2.1466|0.6987|fail|
|3.8|1.4821|-0.1666|fail|
|4.11325|0.8297|-1.0185|fail|

![SR temperature approach](figures/SR_pressure.png)

## C | Equipment and decisions

The equipment tables group the supervisor's steps by purpose. The stream IDs in balances.json define steps 1 and 2. The equations and alternatives below cover step 3. The control table maps steps 4–6. Economics and constraints cover steps 7–8. Steps 9–11 use the C1 maps and the joint problem in E. Step 12 uses the disturbance results in F. A joint test does not close an outstanding equipment-specific test.

### C1 | Feed cooler

At 62 bar the hot duty is m(hin−hout). The water balance gives Tw,out = Tw,in + 250 Q / mw for Q in MW and cp = 4 kJ/kg/K. Minimize water consumption at 12°C gas, at most 10 K water rise, 2 K minimum approach, 100–1200 kg/s and 50–100% of 0.88 MW/K. For a first design use the end-temperature log mean. At the water optimum determine the needed bank fraction by equality. The NLP treats online area as available capacity, so a reported strictly positive capacity slack is permitted. For operation use the sum of segment duties divided by their local logarithmic mean temperature differences. Recompute the gas enthalpy at each node. The water cap directly gives a lower bound. If it leaves inadequate UA, solve for the larger water rate by scalar root finding. Water intake temperature is a disturbance throughout.

Three IPOPT starts at tolerance 1e−9 gave 205.215882 kg/s for 8.208635 MW. The scalar check differs by -1.779e-07 kg/s. Operating the end-mean solution reproduces 12.000000 / 16.000000 °C gas and water. The segmented calculation needs 99.2947% of available conductance in place of the end-mean 98.7949%. See C1.json, C1_contour.png and C1_cost.png for the initial design and held-water trials. Use operating_audit.json for the final water schedule. No pump power curve is assumed.

As a separate check, IPOPT also solved the segmented two-variable problem from three starts in each of nine cases. Use a 384-interval area sum, capacity inequality, 385 gap constraints, the water outlet cap and bank and valve limits. The decision variables are water divided by 300 kg/s and available fraction. The objective uses the scaled water flow. The largest difference from scalar sizing across feasible cases is 5.454e-08 kg/s. Re-solving outlet temperature with fixed water and the required online area gives maximum target error 2.820e-11 K. The gas target and either the water outlet limit or the installed conductance determine the operating point after minimum required area is selected. No spare C1 coordinate is assigned to an economic measurement combination in this reduced setting. See segmented_C1.json for multipliers and all attempts.

![Segmented feed cooler](figures/C1_segmented.png)

### C2–C5 | Shared cascade loads

Two separate plate-fin services at each pressure level represent the gas path (C2) and the other high-pressure refrigerants (C3). L removes heat from the scrubbed gas and SR. S takes the gas and its own SR supply to the cold end. Each bundle also cools its own high-pressure refrigerant. The pressure levels, inventory and hot exit targets fix the external demand. Eliminate the internal circulation analytically from m = Qexternal / (hreturn − hHP,in + wrecovered). This follows by moving the high-pressure self-cooling duty across the first law. Calculate S, L, B and A in that order to include all downstream flows. Solve each parallel PR branch separately and mix by enthalpy.

At each common fraction of hot temperature change, flash every stream. Sum hot enthalpy changes starting at the cold end. Flash the low-pressure refrigerant at hcold,in + Q/m. Pinch means the lowest hot temperature less the cold temperature over the profile. This coordinate assumes prescribed relative hot temperature progress. The resulting UA uses the minimum hot temperature as the composite driving temperature. It is a conservative equivalent conductance for this profile, with no individual film resistances. It cannot identify actual area allocation.

The design uses 96 intervals, checked at 24, 48 and 192. With the selected m and UA fixed, re-solve a common outlet temperature shift. Position is fraction of transferred heat from the cold end. UA values are derived sizes under Unconfirmed inputs. The six 96-interval values remain fixed in F.

|ID|Cold kg/s|Cold mol/s|Duty MW|UA MW/K|Pinch K|Position|Closure K|
|---|---|---|---|---|---|---|---|
|C2 A|52.78062|1559.88967|21.65430|1.63389|5.82602|0.00000|+1.02e-08|
|C2 B|47.04124|1390.26688|21.98874|3.35439|3.02371|0.00000|+2.48e-14|
|C3 A|275.92672|8154.79754|113.20443|10.28687|5.82602|0.00000|-1.33e-08|
|C3 B|114.25650|3376.76129|53.40754|5.71715|3.02371|0.00000|-1.34e-08|
|C4 L|155.00816|5298.43935|77.75958|13.55942|3.00000|1.00000|-3.74e-14|
|C5 S|133.27152|6402.23819|79.81201|8.35870|3.00000|1.00000|-1.78e-08|

|Bundle|Load −0.2% ΔK|Load +0.2% ΔK|Cold flow −0.2% ΔK|Cold flow +0.2% ΔK|
|---|---|---|---|---|
|ANG|-0.02284|+0.02287|+0.00384|-0.00376|
|AMR|-0.03201|+0.03115|+0.00818|-0.00809|
|BNG|-0.01762|+0.01780|+0.01041|-0.01002|
|BMR|-0.02213|+0.02232|+0.00942|-0.00914|
|L|-0.03314|+0.03390|+0.02351|-0.02213|
|S|-0.08000|+0.08261|+0.06378|-0.06016|

These are local, isolated fixed-UA tests on a 24-interval mesh. See fixed_cores.json for the return temperatures and pinch. Full profiles are in figures/C2_profiles.png through C5_profiles.png. A common cold-end shift cannot represent independently varying product and refrigerant outlets. Separate C2 and C3 economic optima would count the same refrigeration capacity twice.

### C6–C10 | Cooling, compression and expansion

C6 balances each refrigerant cooler against a 6 K rise in water temperature and a process outlet 6 K above the incoming sea. The four services are PR aftercooling, LR aftercooling, SR intermediate cooling and SR final cooling. A phase flash determines condensation. Changing an evaporation pressure or flow changes the required cooling area. No four fixed conductances have been proved for these off-design cases.

|Reference water duty|MW|Water kg/s|Minimum K|UA MW/K|Cold-end heat fraction at pinch|
|---|---|---|---|---|---|
|C1|8.20864|205.21588|6.00000|0.87379|0.00000|
|C6 PR.H|199.12877|8297.03218|6.00000|13.55156|0.00000|
|C6 LR.H|15.83567|659.81946|6.00000|0.76969|0.00000|
|C6 SR.M|5.74771|239.48797|6.00000|0.47370|0.00000|
|C6 SR.H|26.66158|1110.89903|6.00000|0.88191|0.00000|

C7 uses an isentropic reference discharge at the specified pressure and specific shaft input (h₂s−h₁)/0.82. The real discharge follows from PH inversion. PR admits the A return after its first compression section. LR has one equivalent section. SR uses two sections with intercooling. Electrical input equals shaft input divided by 0.97. Liquid suction is rejected. The reference dry inlet volumes B, L and S are 27.151 / 34.969 / 39.265 m³/s. B07 gives design values 36 / 42 / 42 m³/s. Stage equivalence and density errors limit this comparison. No speed, surge or head envelope was enforced.

C8 uses h₂=h₁ for every JT reduction. The pressure difference is prescribed by the cycle. Level-valve authority, stroke and Cv remain unknown. Each final expansion is distinct from the proposed upstream ratio valve. The latter is an ideal mass-flow actuator with negligible modelled loss. C9 recovers 0.76(h₁−h₂s) in the SR liquid leg down to 10 bar before the last JT valve. The reference credit is 0.607743 MW. No downstream product-expander credit enters. C10 recombines the receiver phase flows into the cold duty boundary. Its split is 125.28227 kg/s liquid and 7.98925 kg/s vapour. The knockout liquid rates at dry returns are zero. Vessels impose component conservation, equilibrium and inventory constraints. Their levels have no independent steady-state economic degree of freedom here.

|C8 path|Δp bar|Vapour mol fraction|Δh kJ/kg|
|---|---|---|---|
|ANG|17.3000|0.0438733|-2.91e-09|
|AMR|17.3000|0.0438733|-2.91e-09|
|BNG|22.7000|0.0218493|-4.16e-09|
|BMR|22.7000|0.0218493|-4.16e-09|
|L|17.4000|0.0754567|2.50e-10|
|S|7.5000|0.0522063|2.21e-09|

### C11 | Three proposed controllers

![Valve and reference locations](figures/ratios_reference.png)

A local NG mass flow transmitter drives a ratio station before each exchanger. Multiply by R, clamp to the candidate range and give that target to a refrigerant flow controller with its own flow measurement. Only one valve moves per ratio. Reference rates are both 170.473889 kg/s because this boundary has no net gas withdrawal between L and S. The references below apply to the fixed conductances. See ratio_control_redesign.png for the separate design case.

|ID|Measured reference|Single valve and controlled flow|Ratio kg/kg|Flow kg/s|Assumed bounds kg/s|
|---|---|---|---|---|---|
|R1|NG.B before L|FV-L on LR.B entering L|0.9092780|155.00816|100–200|
|R2|NG.L before S|FV-S on SR.L entering S|0.7817708|133.27152|85–175|
|R3|Total PR circulation|FV-27 on proposed external addition to PR|0 by balance|0|locked shut|

R1 feeds forward gas load into the liquefier, which also carries SR cooling demand. R2 responds to product subcooling duty. Both flows circulate back through compression, so neither is a make-up flow. The reference alone cannot capture changing composition. Let the relevant outlet-temperature controller trim each ratio setpoint. A low approach or low superheat selector must take precedence over that trim. The actual stroke directions and achievable pressure differences need valve data.

For R3 the project names System 27. A source stream ID, assay, pressure and loss route are NOT FOUND. Total PR circulation is a proposed reference, measured where all PR returns have combined. It is a proxy for loss only if loss tracks throughput. Conservation requires m₂₇ = mremoved and m₂₇ w₂₇,ᵢ = Σ mremoved,j wj,ᵢ for each component. A same-rate bleed of ordinary PR fails when its composition differs. The closest feasible proposal is inventory trim on a measured matched loss with a composition check. Maintain zero inflow until a balancing path is identified. There is no meaningful nonzero R3 optimum, disturbance schedule or economic loss comparison.

## D | Integration and plausibility

Shared stream IDs carry rate, composition, temperature and pressure between units. Analytical elimination of the recycle balances is possible because terminal temperatures are specified. There is no unreported tear-stream correction. The external scrub duty includes its net export at the surrogate cut state. Positive W enters a unit and positive Q leaves. Each row tests inlet enthalpy flow + W − Q − outlet enthalpy flow. See balances.json for all units and optimum_balances.json for the redesign.

|Envelope|Mass residual kg/s|Energy residual MW|
|---|---|---|
|PR|-5.684e-14|-1.629e-09|
|LR|+0.000e+00|-4.339e-11|
|SR|+0.000e+00|+1.388e-10|
|NG|+0.000e+00|+0.000e+00|
|Overall|+0.000e+00|-7.578e-11|
|Largest absolute unit|1.137e-13|8.034e-10|

53 stream records serve 32 balance nodes. The largest unit component residual is 3.638e-12 mol/s. The reference electrical loads are 53.3356 / 27.3970 / 48.8365 MW against B07's 65 / 32 / 65 MWe ratings. Their sum is 129.569 MWe. Gross shaft work is 125.682 MW versus the approximate early KU 150 MW compressor estimate. Net specific work is 203.802 kWh/t at the HP boundary. LI's 243 kWh/t vendor claim has a different boundary and basis. Zero pressure drops, simplified losses and a high-pressure denominator may understate real specific energy.

Continuous operation implies 5.3761 Mt/y of HP product against 4.3 Mt/y nameplate LNG. Neither availability nor downstream yield is known. No annual correction has been fitted. These checks support arithmetic closure and flag a scale discrepancy. They do not validate the model against a simultaneous operating point.

## E | Reduced plant optimisation

At fixed feed and a fixed high-pressure product target, minimize the sum of the three compressor shaft powers less SR expander recovery. Seawater pumping and external facilities are excluded. Terminal cooling duties determine the four circulating flows. Algebraically there are four aggregate rates, four return temperatures and one intermediate pressure. Four independent stage balances eliminate the rates, leaving five coordinates when exchanger sizing is free. PR branch splits follow their two bundle duties. The six UA values are outputs in that problem. The four active thermal bounds leave one economic coordinate locally. Inventory levels have no steady-state cost effect here. In the nominal fixed-core problem the four return specifications remove four of the five coordinates and the six individual UA equalities are checked afterwards. This count describes the reduced parameterisation. Speed, pressure, recycle, valve, inventory and header interactions still need a plant actuator count.

Use CasADi 3.8.2 and IPOPT, tolerance 1e−8, acceptable tolerance 1e−7, 140 iterations, zero bound relaxation, with a feasibility check below 2e−6 on constraint violations. Four nominal starts yielded 123.3788966 / 123.3788966 / 123.3788966 / 123.3356087 MW. A warm A start improves the other three solutions. This is evidence of multiple basins. The interpolants in studies.py use Chebyshev nodes for smooth return enthalpy and compressor work. Flashes at the fixed hot targets provide the 36-interval interior gap inequalities in enthalpy form. The exact state replay changes the best objective by -2.584e-08 MW. The 384-interval check has minimum 2.00000001 K.

Besides the 2 K minimum approach, require 2 K dry margin, PR liquid after cooling, at least 2 K of intercooling, R1 and R2 flow windows, the three B07 electrical limits and 12–26 bar SR intermediate pressure. Only the ratings have Confirmed plant design status. Equality multipliers for the eliminated state balances are unavailable. Signed variable-bound multipliers are in MW/K, positive for an upper bound. The associated constraint pairings are proposed supervisory actions.

|Active return|°C|Bound|Multiplier|Thermal constraint and manipulated input|
|---|---|---|---|---|
|T_A|10.000000|upper|+0.0057826|A warm approach → PR A supply flow|
|T_B|-36.101413|lower|-0.0103834|B superheat → PR B supply flow|
|T_L|-55.000000|upper|+0.0437989|L warm approach → FV-L via R1 trim|
|T_S|-82.000000|upper|+0.1874574|S warm approach → FV-S via R2 trim|

The six fixed-core conductances at the independent nominal pressure check agree with their design values to 0.00e+00 MW/K. IPOPT gives 25.4468595 bar, while direct scalar minimisation gives 25.4468478 bar. The solution saves 1.4071 MW relative to 15 bar. The redesign saves a further 0.3316 MW but changes the thermal sizing.

The sensitivity rerun at 2.75 bar SR evaporation gives 121.51305 MW with changed sizing. Its 384-interval approach passes with the revised binary interactions. The prior version's rejection no longer applies. This lower cost demonstrates why the five-variable answer is conditional on the chosen evaporation pressures. Neither the design nor the pressure schedule establishes a global plant optimum.

|42 × 43 slice|Grid best MW|Grid minus NLP MW|
|---|---|---|
|C2_C3|123.3356087|-4.451e-09|
|C4_C5|123.3356087|-4.979e-09|
|plant|123.3357569|+1.482e-04|

The other coordinates remain at their selected optima. The contour maps and the cost and constraint margin plots use the same joint objective. Grey curves represent individual internal approach inequalities. The envelope takes the smallest normalized slack. These plots are conditional slices. A fully independent map in valve positions would require hydraulic data.

### Coupling screen

At each cut, estimate the marginal work of the other blocks per kg/s by a one-sided or centred 0.001 K step around the corresponding optimal return. Minimize direct local work plus that unit price times circulation. Re-evaluate the total objective and all inequalities along the cut. A change over 1% in flow or cost, or a switch of active bound, would reject separability.

|Cut|Price MW per kg/s|Bound at 70 / 100 / 130% price|Max absolute flow change %|Max absolute cost change %|
|---|---|---|---|---|
|B to A|0.0007665|low / low / low|1.089e-07|2.252e-09|
|LR to precooling|0.1565631|high / high / high|2.002e-08|2.005e-09|
|SR to liquefaction and precooling|0.2652983|high / high / high|6.396e-09|2.032e-09|

All three cuts are pinned at the same active bound. Small changes here do not establish linearity because a downstream circulation alters several upstream duties. Retain the joint objective. The screen excludes individual bundle splits, NG enthalpy interfaces, water allocation and simultaneous movement of upstream variables. The full interface-by-interface acceptance test remains open.

## F | Plantwide control and disturbances

Keep mass-flow control inside the temperature loops. The table gives the proposed allocation. A saturation or override signal goes back to the supervising integrator for tracking. A minimum selector on admissible throughput handles cooling or driver limits when local trims are exhausted. Control moves are conceptual until a cause-and-effect and actuator review verifies the hardware.

|Item|Primary disturbance|Proposed manipulated variable|Controlled variable and override|
|---|---|---|---|
|C1|Feed rate, temperature, composition, sea|Water valve, online banks|Gas 12°C and water rise ≤10 K. Reduce feed if both resources saturate|
|C2|NG load and scrub state|PR gas-bundle branch flow at A and B|Gas −21 and −53°C with gap and dry-return selectors|
|C3|LR, SR and PR loads|PR refrigerant-bundle branch flow at A and B|Refrigerant outlet targets with A approach and B dry-return overrides|
|C4|NG composition and SR demand|R1 trim on FV-L|Gas −80°C with L approach and dry-return limits|
|C5|NG duty and SR composition|R2 trim on FV-S|Gas −155°C with S approach and dry-return limits|
|C6|Sea and compressor discharge|Water valve per service|Track sea +6 K and liquid PR. Area ceiling unknown|
|C7|Circulation and evaporating pressure|Capacity or speed demand by train, SR split if available|Suction pressures and SR interstage pressure. Motor limits override throughput|
|C8|Upstream state|Separate JT or inventory valve if installed|Liquid level for inventory service. No additional economic DOF|
|C9|SR inlet state|No free setting with fixed discharge pressure|Recovery subject to admissible liquid state|
|C10|Return quality|Drain when liquid exists|Level and dry compressor inlet. Zero nominal drain|
|C11|Measured feed and inventory loss|FV-L, FV-S and FV-27 respectively|Two flow ratios and a zero-addition constraint|

The A/B gas and refrigerant loads do not require identical off-design returns. The supervisory solver permits independent branch returns and mixes their enthalpies. The assumption that the PR train can regulate both evaporation levels with available capacity or side flow is unverified. No independent fourth ratio controller is proposed.

### Installed-area operating test

The six dry-return equations use target UA values from C2–C5. At fixed evaporation pressures sample each admissible return interval, bracket sign changes and choose the root nearest the design. Where that fails, seek pressure changes first in S, then L, B and A. Preserve S and L reference returns unless a ratio is held. For A and B intersect the feasible pressure intervals of both branches and choose a pressure near nominal with a 10% interior buffer. Unconfirmed trial ranges in bar(a) are A 7–9.1, B 2.7–3.41, L 2.1–2.7, S 2–3. Scalar roots use absolute tolerances of 1e−8 or 2e−8. For the resulting return flows minimize net work over the intermediate pressure using SciPy bounded minimisation at 1e−7 bar and compare with both endpoints and 24 bar. Thermal roots use 96 intervals and pinch rechecks use 192. C1 uses 384 intervals for operating water allocation. Water in C6 can still vary to meet approach targets. The result is a feasible pressure policy in this model. The search is restricted and failure of a bracket is not a proof of global infeasibility.

Flow changes by ±10%. Feed temperature changes to 27 or 33°C. Sea changes to 3 or 9°C. Ethane changes to 0.052 or 0.062, offset by methane. The composition excursions are Unconfirmed. No measured site range was found. The following table flags the first failure at fixed pressures. For recovered cases it shows the new evaporation pressures, net shaft demand, mass ratios and smallest electrical headroom.

|Case|Fixed pressures|A / B / L / S bar(a)|MW|R1 / R2|Margin MW|C1 water kg/s|
|---|---|---|---|---|---|---|
|nominal|closed|8.7000 / 3.3000 / 2.6000 / 2.5000|123.6672|0.909278 / 0.781771|4.6030|205.216|
|Flow-|no accepted root at S|8.7695 / 3.3649 / 2.6659 / 2.6804|109.2274|0.910180 / 0.782734|7.7138|184.694|
|Flow+|no accepted root at S|8.3552 / 3.2098 / 2.5336 / 2.3234|139.7663|0.908386 / 0.780834|1.3919|293.385|
|FeedT-|closed|8.7000 / 3.3000 / 2.6000 / 2.5000|123.6672|0.909278 / 0.781771|4.6030|171.428|
|FeedT+|closed|8.7000 / 3.3000 / 2.6000 / 2.5000|123.6672|0.909278 / 0.781771|4.6030|265.157|
|Sea-|no accepted root at A|8.5449 / 3.3000 / 2.6000 / 2.5000|122.2635|0.909278 / 0.781771|4.6030|205.216|
|Sea+|C1 infeasible|—|—|—|—|—|
|C2-|no accepted root at B|8.6635 / 3.3000 / 2.5849 / 2.4932|124.4469|0.913039 / 0.787593|4.3867|205.185|
|C2+|no accepted root at L|8.6672 / 3.2925 / 2.6147 / 2.5067|123.1443|0.905177 / 0.776122|4.8252|205.253|
|Sea+ limited|derated|8.7000 / 3.3355 / 2.6417 / 2.6138|116.4583|0.909848 / 0.782377|6.5796|1199.975|

Only three of nine original cases met the target at fixed evaporation pressures. Eight of nine did so under the recovery policy. The +10% case leaves 1.392 MW on LR. At 9°C full feed needs 0.942757 MW/K of C1 conductance at 1200 kg/s, exceeding 0.88. The end-temperature approximation predicts 94.1549% of nominal feed. The segmented 96, 192 and 384 interval estimates are 93.683138 / 93.683075 / 93.683060%. A trial 0.000001 below the final limiting fraction gives 163.19077 kg/s feed, 159.70498 kg/s HP product and 116.45830 MW. This is a cooler-limited feasibility result at the assumed water valve and UA. It is not an operating limit for Hammerfest.

![Operating policy checks](figures/operating_cases.png)

The 18 distinct accepted computations in operating_audit.json include recovery, held-ratio variations and the derated trial. Largest absolute unit energy, component and overall energy residuals are 2.303e-08 MW, 6.182e-09 mol/s and 1.107e-10 MW. The largest change in conductance on the finer mesh is 0.001858 MW/K. The 96-interval residuals are numerical closure checks within a particular discretisation.

### Economic loss and ratio robustness

The first three numerical columns below compare held ratios against reoptimisation of the five-variable design problem using IPOPT. They allow conductance changes. Columns four to six compare the six-fixed-UA operating policy to the same recovery rule with either or both ratios held. Signed differences in those last columns can be negative because the reference pressure policy is not a full economic optimum. A dash means the comparison was unavailable or failed. For Sea+ the first three columns refer only to a relaxed gas outlet from the C1 end-mean approximation, approximately 12.368°C. It violates the strict target.

|kW|R1 loss|R2 loss|Both loss|R1 Δ|R2 Δ|Both Δ|
|---|---|---|---|---|---|---|
|nominal|0.000|0.000|0.000|0.000|0.000|0.000|
|Flow-|0.000|0.000|0.000|-3.888|-9.226|-11.205|
|Flow+|0.000|0.000|0.000|6.331|4.690|7.762|
|FeedT-|0.000|0.000|0.000|0.000|0.000|0.000|
|FeedT+|0.000|0.000|0.000|0.000|0.000|0.000|
|Sea-|0.000|0.000|0.000|0.000|0.000|0.000|
|Sea+|0.000|0.000|0.000|—|—|—|
|C2-|—|—|—|—|—|—|
|C2+|56.757|283.159|303.508|23.716|63.289|69.780|

At low ethane the fixed R1 trial gives only 1.8523 K in L. Fixed R2, alone or with R1, gives only 1.5145 K in S. The thermal minimum is 2 K. This rules out a universal fixed-ratio recommendation for these cases. At high ethane both fixed ratios cost 303.5 kW in the redesign search. With six fixed UA values they cost 69.8 kW relative to the tested pressure schedule. Use measured feedforward with temperature and feasibility trims.

### One remaining pressure choice

For the five-variable study only, track the four disturbance-specific active thermal bounds first. The remaining measurement vector is [SR intermediate pressure in bar, ΔF/(0.1F₀), ΔTin/3 K, ΔTsea/3 K, ΔxC₂/0.005]. Let F contain the centred optimum slopes and four identity rows. H is [1, negative slopes], giving HF = 0 by construction. Evaluate the clipped pressure and reflash, using the disturbance-specific return solutions. The fitted H row is [1 / 3.97056912e-08 / -0 / -0.549073025 / 1.54668633e-09], with c set to 25.199601 bar. This is predominantly a correction of roughly +0.549 bar per 3 K sea warming. It uses the same perturbations for identification and scoring, including the relaxed Sea+ condition. It is an in-sample demonstration. Measurement noise, uncertainty, switching penalties and fixed-UA economic SOC remain open.

|Case|Optimum R1 / R2|Optimum mid bar|Fixed pressure loss kW|Hy loss kW|
|---|---|---|---|---|
|nominal|0.904274 / 0.778031|25.199601|0.000000|0.000000|
|Flow-|0.904274 / 0.778031|25.199601|0.000000|0.000000|
|Flow+|0.904274 / 0.778031|25.199600|0.000000|0.000000|
|FeedT-|0.904274 / 0.778031|25.199601|0.000000|0.000000|
|FeedT+|0.904274 / 0.778031|25.199601|0.000000|0.000000|
|Sea-|0.904274 / 0.778031|24.655404|2.515250|0.000206|
|Sea+|0.904274 / 0.778031|25.753550|2.503532|0.000191|
|C2-|0.908127 / 0.783862|25.199601|0.000000|0.000000|
|C2+|0.900086 / 0.772375|25.199601|0.000000|0.000000|

### Illustrative PI tests

Each isolated process uses a normalized accumulation dI/dt = u(t−θ) − I/τ, y = gI/τ. The local temperature gains use central fixed-area flow perturbations. Ratio flow gain is unity by assumption. The delay and holdup values in assumptions.csv are hypotheses. SIMC uses τc=θ, Kc=τ/(2θg), Ti=min(τ,8θ). For Ziegler–Nichols solve atan(τω)+θω=π, then use Kc=0.45√(1+(τω)²)/g and Ti=2π/(1.2ω). Integrate with Δt=θ/40 over 14τ with conditional integration and ±0.25 fractional saturation. Thermal steps correspond to 0.0005 relative flow and ratio steps to 0.1. IAE is the time integral of absolute normalized error. C1 gain uses the end-mean approximation. R1 and R2 test the redesign reference rates.

|Loop|Gain|τ / θ s|SIMC Kc / Ti s|ZN Kc / Ti s|IAE SIMC / ZN s|Overshoot SIMC / ZN %|
|---|---|---|---|---|---|---|
|C1|-2.6907|40 / 5|-1.4866 / 40|-2.2093 / 15.9|10.932 / 15.464|4.457 / 54.065|
|ANG|-1.8998|120 / 15|-2.1055 / 120|-3.1292 / 47.699|32.795 / 46.391|4.457 / 54.065|
|AMR|-4.0668|120 / 15|-0.98358 / 120|-1.4618 / 47.699|32.795 / 46.391|4.457 / 54.065|
|BNG|-5.1082|120 / 15|-0.78305 / 120|-1.1638 / 47.699|32.795 / 46.391|4.457 / 54.065|
|BMR|-4.6388|120 / 15|-0.8623 / 120|-1.2815 / 47.699|32.795 / 46.391|4.457 / 54.065|
|L|-11.41|120 / 15|-0.35056 / 120|-0.521 / 47.699|32.795 / 46.391|4.457 / 54.065|
|S|-30.985|120 / 15|-0.1291 / 120|-0.19186 / 47.699|32.795 / 46.391|4.457 / 54.065|
|R1|1|5 / 1|2.5 / 5|3.8261 / 3.1006|3.025 / 2.441|0.000 / 1.030|
|R2|1|5 / 1|2.5 / 5|3.8261 / 3.1006|3.025 / 2.441|0.000 / 1.030|

The comparison is for assumed single loops, with no coupled dynamic validation. The gas outlet and ratio loops are not simulated as a combined cascade. C6–C10 auxiliary controls and a nonzero make-up loop lack an identified dynamic model. See tuning.json and PI_comparison.png.

## G | Evidence coverage and reproducibility

|Input register grouping|Rows|
|---|---|
|Confirmed|2|
|Partial|22|
|Unconfirmed|52|
|FITTED|3|

These are historical v0.2 register rows, including grouped inputs, individual sensitivity rows and alternative hypotheses. Source-table and property-record cells are referenced separately. Confirmation applies to a specific source use. A calculated value inherits any underlying assumptions. All economic and feasibility findings are conditional on Unconfirmed scenarios. Fitted interactions describe binary laboratory measurements only.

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

Use PROGRESS.md first. Read sources.md with search.md and opened_urls.md. Prior version material in METHOD_v01.md is retained for the rationale only. The current numerical references are the JSON files alongside this report. All figures are generated from those calculations or their associated numerical routines. This research model is unsuitable for setting live plant operating targets.
