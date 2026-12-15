# Engineering decisions • MFC-25 v0.2

## Historical v0.1 decisions

Items 1–16 record the original rationale and numerical checks. For changed results, items 17 onward and the current MODEL.md take precedence.

1. Use site-specific primary evidence for topology and driver limits. Use early design data for the warm end and explicit substitutes for missing inputs. A single measured material and energy balance was not available. Do not scale the small generic J06 optimum or its shaft work.
2. Keep both physical PR branches visible. J03 Fig. 3.2 has one NG path and a distinct LR/SR path at each level. Use a parallel composite with equal outlet temperature per stage only when the individual branch duties, flows and approaches can be recovered. A single shell for all streams is not established by the generic J06 drawing.
3. Use the external scrub boundary between A and B from J03 rather than infer a real column tray arrangement from the shorter OGJ account. The difference of NG mass rates is a net removal. A pure C3 proxy keeps all components balanced but cannot represent C4+, reflux or sales quality.
4. Treat the 2003 weight fractions as a declared early design. HAV gives no mass/mole qualifier and sums to 99%. Do not silently normalize or combine with another inventory. Follow HAV for the SR pressure comparison and topology. Keep an explicit distinction between relief/receiver and suction states.
5. Thermodynamics uses Peng–Robinson because mixed light hydrocarbons include dense liquid and gas, with analytical fugacity and residual energy from one potential. The reference calculation uses a different residual model. Zero binary interactions are a hypothesis. No equipment coefficient will be inferred from inconsistent data without reporting the residual.
6. Do not infer that “System 27” supplies an identified, continuous make-up stream. At steady state a single unmatched external addition accumulates material. When a nonzero alternative is tested, include a component-wise removal or a second balancing boundary and label its origin.


7. Early J03 pressure references and stated temperature targets cannot simply be imposed together. At the LR reference 4 bar the calculated dew point is −55.484°C. A proposed −56°C return is wet. A 3.4 bar trial gave a temperature cross in the liquefier. The 21 bar PR supply was partly vapour. The selected pressure scenario is explicitly Unconfirmed. Retain the original readings in the audits. No operating data were fitted.
8. For the selected cases split A and B duties between separate NG and refrigerant bundles. Subcool the PR continuing to B in the refrigerant bundle at A. Equal return temperatures and manifold pressures are simplifying assumptions. Merged profiles are only diagnostics. Use the individual bundle results for UA and gap checks.
9. Raising the phase iteration limit from 250 to 5000 resolved slow convergence in the 62 bar scrubbed-gas near-critical region. The equilibrium tolerance did not change. Retain direct forward property checks on the meshes.


10. Keep fixed HP production and minimize shaft work less expander work. Do not include downstream end flash credit, electricity pricing or hypothetical sales. Motor clipping would require revisiting feasibility or throughput.
11. The three starts on the cold A branch converged to the same local answer. An independent two-dimensional grid found lower power on the warm A boundary. Add a fourth start there, retain all four in optimum.json and use both branches for disturbances. This changes the selected active constraint.
12. Separate a five-coordinate thermal design search from the one-coordinate fixed-core search. In the latter hold return targets at their reference values, fix all other pressures except SR intermediate and verify the six conductances. This avoids treating a new area allocation as a free adjustment on installed hardware.
13. Maintain different interpretations of loss. Fixed-ratio comparisons allow the other variables to reoptimize and are optimistic. For pressure SOC enforce the disturbance-specific active bounds, then predict the one free pressure. A missing feasible fixed-ratio operating point receives a null loss, not an arbitrary financial penalty.

14. Restrict the sensitivity screen to the stated five operating coordinates at each new condition. Re-solve the reduced problem rather than substitute a new parameter into a frozen power formula. Reject two-phase PR supply and below-limit gaps. A solver or initialization failure does not prove physical infeasibility.
15. A 96-interval feasibility screen for the raised SR suction pressure missed a small interior pinch. Recheck that trial and the nominal design on 384 intervals and use this later check as the controlling verdict. Retain both outputs. Do not accept the apparent improvement at 2.75 bar.
16. Initial equipment and phase snapshots are historical. The latest archive supersedes preliminary checks, especially any early sensitivity file. All simultaneous core calculations use the same network and appear in C2 through C5. C6 through C11 share one network calculation. Their documentation is cumulative.


## v0.2 changes

17. The coefficient-free cubic implementation and independent CoolProp PR return essentially the same SR bubble temperature. A second liquid/vapour fugacity solver and a vapour tangent-plane search test implementation error separately from residual-model error.
18. Estimate three constant binary interactions by regressing pressure only on published binary measurements. Reserve temperatures for validation. Fit no plant stream, temperature or duty. Use all three estimates together in the entire flowsheet. Do not transplant the Snider–Herrington number in N74 Fig.2 into PR.
19. Keep the previous early design composition, zero drops, scrub proxy and pressure scenario fixed across the model comparison. Havtil percentages remain ambiguous and its simulation uses a different ethane entry. Mass and mole interpretations are stress tests, not a change to the plant input.
20. Rerun every connected unit and plant calculation. Extend the low-temperature bound of the PR side-mixing work interpolant only into the dry region to avoid evaluating a wet compressor when perturbing intermediate pressure. Nominal interval unchanged. The v0.1 design, economics and high-pressure sensitivity verdicts are historical.


21. Separate the redesigned ratios from the fixed-area ratios. Use the latter in the main diagram. Unlike sizing, operation cannot change the six cryogenic conductances. For unequal PR branch returns, conserve enthalpy in each manifold and verify each branch at its own temperature.
22. Check the nine disturbance cases at fixed evaporation pressure first. If a dry root is unavailable, search the stated pressure brackets and preserve cold targets. This is a restoration rule. It has no claim to optimality over pressure controls or hydraulic feasibility. Hold each mass ratio alone and both together. Report signed power changes. Count infeasible trials separately.
23. The initial C1 limit used end temperatures. Checking actual gas enthalpy at 384 intervals overturned that estimate near maximum duty. Retain the original 94.154858% calculation for audit only. Use the segmented limit of 93.683060% and recompute every affected water allocation and the derated plant. Three-start segmented IPOPT and scalar root checks are independent. The relaxed Sea+ point remains identified as a separate historical design sensitivity.
24. Test the SR pressure profile at fixed return and hot targets. The new 2.75 bar screen passes including the fine-grid replay, superseding item 15. This changes a conditional sensitivity verdict. There is still no direct evidence for the assumed suction pressures.
25. Reproduce all quantitative outputs from the input CSV records and code in a fresh directory. Preserve earlier archives separately and store hashes for the delivered snapshot. Partial phase checkpoints contain executable code for later stages. Only the results actually present count as computed.

## MFC-25 v0.3

26. Keep the v0.2 coefficients frozen for independent evaluation. Tests at lower temperatures are deliberately outside the fitted range. No fitted parameter was adjusted to improve the result. Density is tested at the specified liquid composition using the liquid root. Flag cases where a flash of that composition would split.
27. Use the new 4–9°C intake evidence for a 4°C check. Preserve the earlier 3°C disturbance as a separate stress case. Retain the trial 16°C outlet cap and vary it in the water duty study. Neither permit number establishes a temperature.
28. Retain the original six core conductances. Use six distinct branch flows, four shared evaporation pressures and an SR interstage pressure. Enforce each conductance simultaneously. Rebuild the complete thermodynamic network at candidate solutions before accepting them. Compare IPOPT and SLSQP paths and retain unsuccessful trials.
29. Preserve the original 6 K seawater warming schedule of C6 in the work objective. Assume 20% reserve on its nominal operating water rates and conductances, with controllable online fraction. These inequalities are checked in the direct replay. An optimum of the relaxed problem that passes them is locally feasible. Reassess them independently by minimizing water.
30. For System 27 explicitly test both a matched loss and a composition mismatch. Only the closed zero-loss case is part of the reference energy balance. A hypothetical matched replacement has the same inlet and outlet boundary state. Exact equality of component rates and enthalpy cancels the external streams. A failed balance is an inventory drift, never an accepted steady state.

31. Re-evaluate the nominal ratios at each disturbance using fixed area. For the cold seawater tests, the dual hold gives redundant branch equations. Remove the duplicate equalities and independently solve and replay both pressure roots. The corrected outcomes in reviewed.json take priority over preliminary solver returns in economic.json.
32. At fixed heat duty, minimise cooler water demand per service with the highest required lower bound as a selector. Also compare a fixed flow, fixed outlet and a local linear combination. A common header would invalidate separability when supply is scarce. No pumping cost is fitted.
33. Keep separate evidence for smooth parameter screens, accepted balance replays and unsuccessful searches. Evaluate signed Celsius perturbations for targets and physically normalised mixtures. The alternate pressure brackets require new property maps, so no sensitivity is claimed for moving the maps themselves.
34. Add a continuous local price experiment to the discrete profiles. Use the external-work gradient at the joint solution so the complete price vector reproduces first-order optimality before disturbing a price. Retain common feasibility rules. The experiment can detect a coupling problem even though it does not represent independent operation of an isolated skid.
35. Use partial-volume and lag experiments only for controller comparisons. For the dynamic L and S experiment retain the cross-effect from L and compare PI controllers with and without feedforward under the same load. Decline to infer actual valve response from this simulation.
36. Audit each stream source and destination as well as the balance equations. Count the independent economic coordinates again after a bound or a pinch changes activity. The warm-water case loses the pressure coordinate, and the richer-ethane case gains a ratio coordinate.
37. Use primary experimental records to test the frozen property fit. Do not use the new cold-liquid density mismatch to refit the phase model without rechecking all the previous equilibria. Keep the hydraulic and inventory limitation visible.

38. Verify the v0.3 archive manifest before resuming. Keep the plant energy, equilibrium, compression, conductance and control basis fixed for a traceable comparison. Recompute it from the source tables.
39. Separate density validation by dataset, phase and units. A low gas-density error does not compensate for a cold-liquid error. Preserve duplicate observations and original pressure joins. Reject mismatched keys. Do not reassign a composition to make a density agree.
40. Test a pure-component volume correction independent of measured mixture density. Keep it diagnostic because a temperature-dependent change in volume could require consistent corrections to the departure functions. Do not mix corrected volumes into the primary plant states or change any design duty.
41. Compare the two uncalibrated propane pairs with a second property model. Without independent binary measurements this is a discrepancy test, with no recalibration of the core fit.

42. Hold branch mass flows independently to test a single measurement against a local H row. Retain the joint constrained power objective and other degrees of freedom. Simultaneously holding all six flow targets would over-specify the local operating problem.
43. Use a constant fractional reading bias on one refrigerant meter at a time. Keep the reference meter exact so measurement effects can be attributed separately. A failed correction has no accepted economic cost and is kept in the trial log.
44. The piping scenarios preserve the thermal header states. Add one isenthalpic loss before and one after each compression section, then re-solve compression and water duty. Compare a constant water rise with a capacity-limited water allocation and a scalar pressure adjustment. Distributed exchanger pressure loss remains outside this sensitivity.
45. Keep all unusual V07 density rows with original units. A dimensional check suggested a possible conversion question. The source values take precedence and there is no basis for replacing their reported units.
46. Use a smaller ethane–propane perturbation after the larger changes failed numerical checks. Keep both rejected trials. A successful small variation does not establish the actual binary parameter.

47. The permit specifies rise rather than absolute outlet temperature. Replace the 16°C assumption in C1, C6, operating cases, price and control replays. Retain the reported raw source temperatures and the old controller as a comparison. Recalculate the affected plant studies.
48. Enforce the 10 K maximum locally for a conservative service design. Check the combined header and compute break-even external capacity separately. No facility-wide flow allocation has been assigned to System 25.

49. Retain constant water heat capacity for the base dispatch. Replay the five services with TEOS-10 and a local salinity proxy. Recompute the limiting summer flow separately.
50. Report discharge density at zero sea pressure and check 30 and 35 dbar as assumed alternatives. Keep mixed-header and individual restrictions separate with other site loads unknown.
51. Retain the supervisor's R3 tie-in hypothesis. Test the operator's System 26 identification and hypothetical System 27 alternatives without assuming an assay. No extra ratio valve is included.
52. Keep the three annual references distinct. Compute the availability and retained mass product needed to translate the high-pressure output. No production result is fitted.
53. After C1 screening, test six fixed conductances for all 16 requests. Maximise minimum gap for failed cases and search a coarser feed grid separately. A recovery cannot demonstrate feasibility at the original load.
54. Compare control policies by coverage before economic loss. Pressure scheduling leaves both ratios free. A solver failure has no assigned cost.

## v0.5 | Final audit decisions

55. Keep all interaction parameters unchanged. Use measured binary tests for N₂–C1, C1–C2 and C1–C3. Retain zero for ethane–propane per project direction and report nitrogen–propane as unverified. Older exploratory trials are retained as a numerical record. No inaccessible paper supports any value.
56. Independently reconstruct the two main flow commands from stream rates and the make-up demand from inventory balance. Rebuild every unit and the external balance from molar masses and stream enthalpies. Compare motor input with ratings before assigning any expander credit.
57. Use CoolProp's dedicated GERG2008 backend on nominal LR and SR states. Directly test PT onset at the FV-S location and check a separate bubble calculation. The total-mass measurement recommendation survives the uncertainty in the local split.

## v0.6 | Operating policy and evidence

- Compare electric input with electrical design data. Preserve B07 as later driver ratings and use ST02 for an early per-train power comparison. Do not fit efficiencies to either.
- Replace the remaining optimisation in the controller trial with residual equations for six fixed conductances and five operating choices. Keep the pressure schedule identical across three policy variants. Benchmark only at matched throughput. Preserve negative findings.
- Control R1 with approach trim. R2 follows a local schedule and a minimum-flow override driven by the S approach. Test added A and B approach protection when a larger dry and approach reserve is requested. Retain the original missed cases. No second independent valve on the same flow.
- Use integrated mass, component and energy checks, then verify local cooling hardware and the modelled header with TEOS-10. A failed numerical solve gives no proof of physical impossibility. Include finer steps where the cooler and pressure restrictions leave a narrow window.
- Assume zero steady make-up by default. Test a homogeneous external loss and grade mismatch with a one-sided valve. The trial represents inventory only. A component imbalance cannot be corrected by a total mass loop alone. Confirm the routing, phases, assays and normal losses before assigning any positive setpoint.

## v0.7 | What the added checks change

1. Keep the original plant basis and 82% isentropic assumption. Test two independent literature inputs and ±10% of the assumption. Both previous definitions of cooling-water allocation remain explicit. A train rating, a design load and a path head answer different questions.
2. Integrate the real-gas polytropic path ending at each simulated discharge. Keep the PR side injection and SR intercooler between sections. Check with the Gibbs equation and a separate integral. No section is fitted to an external load.
3. Apply the R3 mass ratio to PR measured before addition. Test one passive loss from the equilibrium liquid and vapour after each B letdown in proportion to branch flow. This choice examines whether selective losses can match the assumed grade. Equal loss at A or a homogeneous bleed is a separate, generally incompatible case. Assume make-up is already available at the specified header state. No second controlled withdrawal is introduced.
4. Model the depleted composition before recompression and recompute the four fixed areas, heat rejection, motor power and component balances. Include the external enthalpy of both directions. Keep make-up preparation outside the boundary. The increment in shaft work has no economic value assigned to these external streams.
5. Treat all reported precision as numerical. Test grid sensitivity, pressure rounding and the independently evaluated GERG-2008 phase grades. A calculated pressure is not a field command.
6. For the entropy balance cut around the external scrub. Use actual model inlet and outlet streams on both sides of this cut, and keep the mixed cooling-water return in the balance. Include shaft work and exclude motor losses. No ambient-pressure or chemical reference correction is required in the net balance of the same conserved species.

## v0.8 | Integrated control and independent checks

- Retain all prior fluid data, economic results and fixed cryogenic conductances. Start from the 0.2 K guarded state so a reserve exists before a disturbance. The design-only 8 K and 6 K utility rises provide explicit water margins. Recalculate local cooler conductances and freeze them for the transient. Keep seawater inlet temperature exogenous.
- Use 11 effective thermal states with separate hot release and cold transfer. A common bulk outlet in each branch is a reduction. The stage metal estimates are used once, split by area conductance. Test a second common lag model. Do not identify actuator times from an imposed process disturbance.
- Keep minima of tied inlet temperatures in the local model. Linearising each minimum by a central difference alone could choose the wrong warm stream. The full nonlinear replay uses the minimum on every segment.
- Assess a candidate coordinated controller consisting of measured feedforward, proportional temperature correction and limited PI inner loops. Compare fixed ratios acting alone with 14 other actuators held. This comparator cannot isolate the merit of variable ratios by themselves. Retain the earlier constrained SOC study for economic losses. R3 stays closed.
- Report results below the assumed 2 K floor as failed screens. Negative local margins warn that a first-order prediction has left the intended operating region. Discard any physical interpretation of a continued wet-compressor prediction. Keep near-threshold disagreements between the tangent and nonlinear model. A finite test grid cannot prove plant stability.
- Compare actuator motion, temperature deviation, superheat and minimum approach together. Do not select a tuning from product error alone. Use paired feed ramps for planned throughput adjustments. Ambient and composition ramps only describe disturbance histories.
