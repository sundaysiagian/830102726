# MFC-25 v0.9 · 12 steps per equipment

Current state of the integrated model (model/v09). Basis: Peng–Robinson (own implementation, v0.8 code), fixed exchanger areas sized at the v0.9 design point, superheat floors A 2 K, B/L/S 10 K, minimum approach 2 K, compressor ηs 0.82, motor efficiency 0.97. Nominal optimum **125.84 MW** net shaft power (130.36 MWe at the motors) for 170.47 kg/s of high-pressure LNG at −155 °C. Active constraints: PR-A NG-bundle superheat (2 K), PR-B NG-bundle superheat (10 K), PR-B refrigerant-bundle superheat (10 K). PR discharge is held at 26 bar a here; as a free variable it reaches 24.6 bar a and 123.78 MW, limited by the PR condenser (C6).

Step 9 contour maps and cost-versus-variable plots are in v09/figures; steps 1–3 numbers are the v0.9 nominal stream table (results/nominal_streams9.csv).

## C1 · Feed-gas seawater cooler

| Step | Content |
| --- | --- |
| 1 Input | NG.in 174.2 kg/s, 62.00 bar a, 30.0 °C, C1/C2/C3/N2 = 0.8880 / 0.0570 / 0.0275 / 0.0275; seawater 6 °C |
| 2 Output | NG.0 174.2 kg/s, 62.00 bar a, 12.0 °C; duty 8.209 MW; seawater 205.2 kg/s |
| 3 Model | Counter-current exchanger, 384 segments, PR enthalpy of the gas, water cp 4.0 kJ/(kg K) (TEOS-10 check in v0.8). Q = F(h_in − h_out), UA = Σ ΔQ / ΔT_lm with UA ≤ 0.88 MW/K (assumed bank). |
| 4 DV | Feed flow, feed temperature, composition, seawater temperature (never manipulated) |
| 5 MV | Seawater flow (valve); online area fraction |
| 6 CV | NG outlet temperature 12 °C (J03 p.7: about 62 bar and 12 °C into precooling) |
| 7 Objective | Minimum seawater at the fixed 12 °C outlet. The outlet temperature itself is a plantwide specification. |
| 8 Constraints | Water rise ≤ 10 K (permit 2020.0084.T §4.3 as read by v0.8; text not re-verified), water ≤ 1200 kg/s, approach ≥ 2 K, area fraction ≤ 1 |
| 9 Contour | ../gpt-v0.8/figures/C1_contour.png, ../gpt-v0.8/figures/C1_cost.png |
| 10 IPOPT | Water 205.22 kg/s, area fraction 0.988 (v0.8 NLP, unchanged in v0.9) |
| 11 Verify | Contour agrees within 1.8e-07 kg/s |
| 12 SOC / PID | Outlet temperature → water valve. At full water or area, the throughput override reduces feed. FOPTD k = -2.69 K per unit relative flow, τ = 40 s, θ = 5 s (v0.8 identification, τ and θ assumed). SIMC Kc = -1.49, τI = 40 s, overshoot 4.5 %; ZN Kc = -2.21, τI = 15.9 s, overshoot 54.1 %. |

## C2 + C3 · NG precooler and refrigerant precooler (plate-fin, stages A and B)

Merged because the NG bundle and the refrigerant bundle of each stage share one PR evaporation pressure, so their costs cannot be added separately (coupling: v0.8 interface price test).

| Step | Content |
| --- | --- |
| 1 Input | NG.0 174.2 kg/s, 62.00 bar a, 12.0 °C; PR.0 487.8 kg/s, 26.00 bar a, 12.0 °C (C1/C2/C3/N2 = 0.0000 / 0.7314 / 0.2686 / 0.0000); LR.0 154.6 kg/s, 20.00 bar a, 12.0 °C; SR.0 133.0 kg/s, 44.01 bar a, 12.0 °C; NG to B after the external scrub: NG.scrub 170.5 kg/s, 62.00 bar a, -27.0 °C |
| 2 Output | NG.A −21 °C, NG.B −53 °C; LR.B 154.6 kg/s, 20.00 bar a, -53.0 °C; SR.B 133.0 kg/s, 44.01 bar a, -53.0 °C (two-phase); PR returns A.ret 328.2 kg/s, 8.70 bar a, -7.3 °C, B.ret 159.7 kg/s, 3.00 bar a, -30.4 °C |
| 3 Model | Six counter-current bundles (ANG, AMR, BNG, BMR, L, S), 96 segments with a PT flash in every segment, fixed UA. UA (MW/K) at the v0.9 design: ANG 1.634, AMR 10.266, BNG 2.478, BMR 4.447. Design pinch 3 K (Brodal et al. 2019), operating floor 2 K. |
| 4 DV | Feed flow, composition, seawater temperature (sets the refrigerant cooler outlet at sea + 6 K), scrub cut |
| 5 MV | PR flow to each of the four bundles (four valves), PR A and B evaporation pressures (compressor suction pressures) |
| 6 CV | NG outlets −21 and −53 °C (setpoints, degrees of freedom), return superheats, approaches |
| 7 Objective | Plantwide net shaft power (PR + LR + SR − expander), joint with C4–C7 because the duties are coupled |
| 8 Constraints | Superheat A ≥ 2 K (J03 MP), B ≥ 10 K (J06, B19, J03 LP), approach ≥ 2 K, PR liquid at the cooler outlet, PR motor ≤ 65 MWe |
| 9 Contour | figures/contour_NG_intermediate.png (A and B outlet setpoints); figures/cost_vs_pA.png, cost_vs_pB.png |
| 10 IPOPT | Operating pressures A 8.705, B 3.004 bar a; bundle flows ANG 53.3, AMR 274.8, BNG 46.6, BMR 113.0 kg/s |
| 10b NG setpoints | Grid ±1.5 K in 0.5 K steps: best point A -21.0 °C, B -53.0 °C (125.839 MW), i.e. the design targets; B warmer than −53 °C has no converged solution except at A −21.5 °C |
| 11 Verify | pA sweep: Feasible 8.364–8.705; minimum 125.839 MW at 8.705 (nominal optimum 8.705). Figure: figures/cost_vs_pA.png. pB sweep: Feasible 2.986–3.004; minimum 125.839 MW at 3.004 (nominal optimum 3.004). Figure: figures/cost_vs_pB.png. |
| 12 SOC / PID | Bundle outlet temperatures (−21 and −53 °C) → each bundle's PR valve: FOPTD k = -5.11 K per unit relative flow, τ = 120 s, θ = 15 s (v0.8 identification, τ and θ assumed). SIMC Kc = -0.783, τI = 120 s, overshoot 4.5 %; ZN Kc = -1.16, τI = 47.7 s, overshoot 54.1 %. Active constraints (superheat floors) → evaporation pressures: SH ANG → pA (gain -294 K/bar, RGA 1.00; SIMC Kc -0.0136 bar/K, τI 120 s, overshoot 4.5 %; ZN Kc -0.0202, τI 48 s, overshoot 54.1 %; τ 120 s and θ 15 s assumed); SH BNG → pB (gain -111 K/bar, RGA 1.00; SIMC Kc -0.036 bar/K, τI 120 s, overshoot 4.5 %; ZN Kc -0.0536, τI 48 s, overshoot 54.1 %; τ 120 s and θ 15 s assumed). The active set moves with feed (at −10 % feed AMR replaces ANG, BMR leaves and the liquefier approach becomes active), so these loops need min/max selectors. |

## C4 · Liquefaction SWHE (spiral-wound)

| Step | Content |
| --- | --- |
| 1 Input | Hot: NG.B 170.5 kg/s, 62.00 bar a, -53.0 °C, LR.B 154.6 kg/s, 20.00 bar a, -53.0 °C, SR.B 133.0 kg/s, 44.01 bar a, -53.0 °C. Cold: L.LP 154.6 kg/s, 2.50 bar a, -89.8 °C after the LR let-down |
| 2 Output | NG.L 170.5 kg/s, 62.00 bar a, -80.0 °C, L.HP 154.6 kg/s, 20.00 bar a, -80.0 °C, SR.L 133.0 kg/s, 44.01 bar a, -80.0 °C, LR return L.ret 154.6 kg/s, 2.50 bar a, -55.6 °C |
| 3 Model | Two hot liquid paths plus the hot SR, one boiling LR shell side; 96 segments; UA 11.795 MW/K; duty 77.75 MW at design |
| 4 DV | NG flow and composition entering, SR flow and state entering (from C2/C3) |
| 5 MV | LR circulation (R1 valve), LR suction pressure |
| 6 CV | NG outlet −80 °C, warm-end approach, LR suction superheat ≥ 10 K |
| 7 Objective | Joint plantwide net shaft power |
| 8 Constraints | Approach ≥ 2 K, superheat ≥ 10 K, LR motor ≤ 32 MWe |
| 9 Contour | figures/cost_vs_R1.png, cost_vs_pL.png |
| 10 IPOPT | R1 = 0.9068 kg LR/kg NG, LR suction 2.498 bar a, superheat 10.69 K, approach 2.62 K |
| 11 Verify | R1 sweep: Feasible 0.9036–0.9138; minimum 125.839 MW at 0.9068 (nominal optimum 0.9068). Figure: figures/cost_vs_R1.png |
| 12 SOC / PID | NG outlet −80 °C → LR flow through the R1 ratio station (the temperature controller sets the R1 setpoint): FOPTD k = -11.4 K per unit relative flow, τ = 120 s, θ = 15 s (v0.8 identification, τ and θ assumed). SIMC Kc = -0.351, τI = 120 s, overshoot 4.5 %; ZN Kc = -0.521, τI = 47.7 s, overshoot 54.1 %. The LR flow passes through precooler B, so the LR suction pressure holds the B refrigerant-bundle superheat (active): SH BMR → pL (gain -53.2 K/bar, RGA 1.00; SIMC Kc -0.0752 bar/K, τI 120 s, overshoot 4.5 %; ZN Kc -0.112, τI 48 s, overshoot 54.1 %; τ 120 s and θ 15 s assumed). |

## C5 · Subcooling SWHE (spiral-wound)

| Step | Content |
| --- | --- |
| 1 Input | Hot: NG.L 170.5 kg/s, 62.00 bar a, -80.0 °C, SR.L 133.0 kg/s, 44.01 bar a, -80.0 °C. Cold: S.LP 133.0 kg/s, 2.49 bar a, -159.8 °C after expander and let-down |
| 2 Output | NG.S 170.5 kg/s, 62.00 bar a, -155.0 °C (product), S.HP 133.0 kg/s, 44.01 bar a, -155.0 °C, SR return S.ret 133.0 kg/s, 2.49 bar a, -82.7 °C |
| 3 Model | One hot NG path and one hot SR path, boiling SR shell side; UA 8.359 MW/K; duty 79.81 MW at design |
| 4 DV | NG flow and composition, seawater (through the SR aftercooler outlet) |
| 5 MV | SR circulation (R2 valve), SR suction pressure, SR intermediate pressure |
| 6 CV | LNG −155 °C (active specification), SR suction superheat ≥ 10 K, approach |
| 7 Objective | Joint plantwide net shaft power |
| 8 Constraints | Approach ≥ 2 K, superheat ≥ 10 K, SR motor ≤ 65 MWe, SR intermediate 12–26 bar |
| 9 Contour | figures/cost_vs_R2.png, cost_vs_pS.png, cost_vs_Pm.png |
| 10 IPOPT | R2 = 0.7805 kg SR/kg NG, SR suction 2.492 bar a, intermediate 25.33 bar a, superheat 12.95 K |
| 11 Verify | R2 sweep: Feasible 0.778–0.7906; minimum 125.839 MW at 0.7805 (nominal optimum 0.7805). Figure: figures/cost_vs_R2.png. Pm sweep: Feasible 22.81–25.93; minimum 125.839 MW at 25.33 (nominal optimum 25.33). Figure: figures/cost_vs_Pm.png |
| 12 SOC / PID | LNG −155 °C → SR flow through the R2 ratio station (the temperature controller sets the R2 setpoint): FOPTD k = -31 K per unit relative flow, τ = 120 s, θ = 15 s (v0.8 identification, τ and θ assumed). SIMC Kc = -0.129, τI = 120 s, overshoot 4.5 %; ZN Kc = -0.192, τI = 47.7 s, overshoot 54.1 %. The two unconstrained degrees of freedom take constant setpoints (brute-force loss, 66 candidate pairs, 8 disturbances, results/soc9.json and backoff9.json). Chosen: SR intermediate pressure Pm and the subcooler warm-end approach dT S at constant setpoints, Pm 25.33 bar a and dT S 2.40 K (back-off from the 2.66 K optimum towards the 2 K floor). With ±0.02 bar and ±0.3 K measurement error: 8 of 8 cases feasible, worst loss 20.9 kW (0.017 % of the power). With ±0.5 K, of the setpoints tried (2.50, 2.52, 2.53, 2.55, 2.66 K) only 2.52 K stays feasible in every case (8 of 8 cases feasible, worst loss 39.1 kW), so the approach should be measured within about ±0.3 K. Pm + dT L has a lower loss (7 of 8 cases feasible, worst loss 8.7 kW) but loses feasibility at −10 % feed at every setpoint tried. Loops: dT S → pS (gain 38.9 K/bar, RGA 1.00; SIMC Kc 0.103 bar/K, τI 120 s, overshoot 4.5 %; ZN Kc 0.153, τI 48 s, overshoot 54.1 %; τ 120 s and θ 15 s assumed); Pm → Pm (gain 1 bar/bar, RGA 1.00; SIMC Kc 5 bar/bar, τI 16 s, overshoot 8.5 %; ZN Kc 7.36, τI 6 s, overshoot 57.5 %; τ 20 s and θ 2 s assumed). |

## C6 · Refrigerant seawater coolers and PR condenser

| Step | Content |
| --- | --- |
| 1–2 In/out | C6 PR.H: 200.30 MW, water 8346 kg/s (6→12 °C), UA 13.506 MW/K, area use 0.831; C6 LR.H: 16.67 MW, water 694 kg/s (6→12 °C), UA 0.782 MW/K, area use 0.846; C6 SR.M: 17.69 MW, water 737 kg/s (6→12 °C), UA 0.730 MW/K, area use 0.833; C6 SR.H: 13.48 MW, water 562 kg/s (6→12 °C), UA 0.709 MW/K, area use 0.834 |
| 3 Model | Counter-current with phase change on the process side (PR condenses), 97 points, water cp 4.0 kJ/(kg K); available UA and water = 1.20 × the v0.8 requirement (v0.8 assumption) |
| 4 DV | Seawater inlet temperature |
| 5 MV | Seawater flow per cooler; PR discharge pressure (through the PR charge) |
| 6 CV | Process outlets at sea + 6 K; PR fully condensed |
| 7 Objective | Plantwide power: a colder or lower-pressure condenser outlet reduces compression |
| 8 Constraints | Area use ≤ 1, water within capacity, PR liquid at outlet, site discharge ≤ 51 000 m³/h |
| 9–11 | PR discharge scan: optimum 24.60 bar a, 123.777 MW, 2.06 MW below 26 bar; limit: PR condenser area use 0.988 of capacity (figures/cost_vs_PR_discharge.png) |
| 12 SOC / PID | Active constraint: PR condenser at capacity → control the condenser outlet subcooling (or HP receiver level) with the PR charge; water valves at maximum flow. Water-loop FOPTD as C1: k = -2.69 K per unit relative flow, τ = 40 s, θ = 5 s (v0.8 identification, τ and θ assumed). SIMC Kc = -1.49, τI = 40 s, overshoot 4.5 %; ZN Kc = -2.21, τI = 15.9 s, overshoot 54.1 %. |

## C7 · Refrigerant compressor trains

| Step | Content |
| --- | --- |
| 1–2 In/out | PR1 3.00→8.70 bar, -30.4→25.0 °C, 12.50 MW; PR2 8.70→26.00 bar, 3.4→67.4 °C, 40.69 MW; LR 2.50→20.00 bar, -55.6→63.9 °C, 27.24 MW; SR1 2.49→25.33 bar, -82.7→74.3 °C, 36.24 MW; SR2 25.33→44.01 bar, 12.0→56.2 °C, 9.79 MW |
| 3 Model | Isentropic efficiency 0.82 (Unconfirmed; J03 uses 0.75, B19 0.85), PR vapour model, motor efficiency 0.97; PR receives the A return between sections; SR intercooled to sea + 6 K |
| 4 DV | Suction state and flow from the exchangers |
| 5 MV | Speed or guide vanes per section (suction pressure); SR intermediate pressure |
| 6 CV | Suction pressures (set by the plantwide optimum), discharge pressures (charge), motor power |
| 7 Objective | Plantwide net shaft power |
| 8 Constraints | Motor ratings 65 / 32 / 65 MWe (B07 Table 1), dry suction, SR intercooler ≥ 2 K |
| 9–11 | cost_vs_pA/pB (PR), cost_vs_pL (LR), cost_vs_pS and cost_vs_Pm (SR). Comparison with B07: PR: motor 54.83 of 65 MWe, isentropic head 132.6 kJ/kg (B07 polytropic 135), first suction 29.9 m³/s (B07 36); LR: motor 28.08 of 32 MWe, isentropic head 144.5 kJ/kg (B07 polytropic 170), first suction 36.4 m³/s (B07 42); SR: motor 47.45 of 65 MWe, isentropic head 283.7 kJ/kg (B07 polytropic 320), first suction 39.5 m³/s (B07 42) |
| η band | ηs 0.75: rejected (cooling-water capacity); ηs 0.82: 125.84 MW; ηs 0.85: 121.27 MW |
| 12 SOC / PID | Cascade: the superheat and approach controllers set the suction-pressure setpoints (pA, pB, pL, pS); speed or guide vanes hold each suction pressure; Pm on the SR interstage. The gain matrix of these five loops is lower triangular (RGA = identity), so decentralised control has no two-way interaction (results/pairing9.json). No compressor maps: surge and choke not checked. |

## C8–C10 · Let-down valves, SR liquid expander, drums and separators

| Step | Content |
| --- | --- |
| 1–3 | Isenthalpic let-down h₂ = h₁ with a PT flash at the outlet (six valves). SR expander 44.0 → 10 bar, ηs 0.76 (Unconfirmed), recovering 0.607 MW. Knock-out drums before each compressor hold zero liquid at steady state (superheat floors). |
| 4–8 | No degree of freedom of their own: the valve opening is the MV of the ratio and superheat loops; constraints are liquid at every valve inlet and vapour at every compressor suction. |
| Valves | FV-L = LR let-down into the LIQ shell (C8 L): Δp 17.5 bar, flashing and choked (vapour pressure 5.53 bar), required Kv 219 m³/h, rated Kv 315 m³/h, linear-trim travel 0.45 / 0.70 / 0.90 at 100 / 154.6 / 200 kg/s; FV-S = SR let-down into the SUB shell (C8 S, after the expander): Δp 7.5 bar, flashing and choked (vapour pressure 4.59 bar), required Kv 315 m³/h, rated Kv 461 m³/h, linear-trim travel 0.44 / 0.68 / 0.90 at 85 / 133.0 / 175 kg/s |
| 9–12 | Not applicable as separate optimisation problems (stated, not invented). Drum levels: P-only or PI level control on the drain/inventory, tuned as integrating processes (SIMC). |

## C11 · Ratio control (three single-valve stations)

| Step | Content |
| --- | --- |
| R1 before LIQ | Reference: NG mass flow, NG.B (62 bar, -53 C, single phase), upstream of the liquefaction SWHE. Controlled: LR mass flow on LR.B (20 bar, -53 C, liquid, 8.7 bar subcooled by GERG). Valve: LR let-down into the LIQ shell. R1 = 0.9068 (PR), 0.9350 (GERG first order); range over disturbances 0.9022–0.9071 |
| R2 before SUB | Reference: NG mass flow, NG.L (62 bar, -80 C), upstream of the subcooling SWHE. Controlled: SR mass flow on SR.0 (44 bar, 12 C, gas, after the aftercooler): SR.L is only 0.26 bar above its bubble pressure, so a meter there may see flashing. Valve: SR let-down into the SUB shell. R2 = 0.7805 (PR), 0.7346 (GERG first order); range 0.7747–0.7824 |
| R3 from System 27 | Location: PR LP suction drum (upstream of the first PR compressor section), as drawn by the supervisor. FV-27 flow = R3 x measured PR LP return; R3 setpoint from the PR inventory controller (HP receiver level or suction-drum pressure), so the ratio is feedforward and the level trim removes the steady error; zero for a sealed loop. Reference flow 159.7 kg/s. Steady-state R3 = loss / reference: 0e+00 kg/kg → 0.00e+00, 1e-05 kg/kg → 3.06e-05, 1e-04 kg/kg → 3.06e-04, 3e-04 kg/kg → 9.17e-04 |
| Balance | R1, R2: closed circulations, no make-up; the same mass returns to the compressors. R3: make-up = loss in total mass; each species closes only if the make-up grade equals the grade lost (ethane drift 65 wt% C2: +0.0 kg/h, 90 wt% C2: +45.0 kg/h, 40 wt% C2: -45.0 kg/h at 0.05 kg/s) |
| Self-optimising? | No: of the 21 candidate pairs that hold R1 or R2 constant, none stays feasible with a ±1 % flow error in any of the 8 disturbance cases. The ratio windows found in the sweeps are narrower than the flow error. Ranking with flow and pressure error and ±0.5 K temperature error (soc9.json): Pm + dT L (liquefier warm-end approach): worst loss 14.2 kW with measurement error, feasible with error in 7 of 8 disturbance cases; Pm + SH L (LR return superheat): worst loss 17.5 kW with measurement error, feasible with error in 7 of 8 disturbance cases; Pm + dT S (subcooler warm-end approach): worst loss 49.0 kW with measurement error, feasible with error in 7 of 8 disturbance cases; dT L (liquefier warm-end approach) + dT S (subcooler warm-end approach): worst loss 35.3 kW with measurement error, feasible with error in 6 of 8 disturbance cases. Decision after the back-off check: Chosen: SR intermediate pressure Pm and the subcooler warm-end approach dT S at constant setpoints, Pm 25.33 bar a and dT S 2.40 K (back-off from the 2.66 K optimum towards the 2 K floor). With ±0.02 bar and ±0.3 K measurement error: 8 of 8 cases feasible, worst loss 20.9 kW (0.017 % of the power). With ±0.5 K, of the setpoints tried (2.50, 2.52, 2.53, 2.55, 2.66 K) only 2.52 K stays feasible in every case (8 of 8 cases feasible, worst loss 39.1 kW), so the approach should be measured within about ±0.3 K. Pm + dT L has a lower loss (7 of 8 cases feasible, worst loss 8.7 kW) but loses feasibility at −10 % feed at every setpoint tried. |
| PID | Inner flow loops: FOPTD k = 1 (normalised flow loop), τ = 5 s, θ = 1 s (v0.8 identification, τ and θ assumed). SIMC Kc = 2.5, τI = 5 s, overshoot 0.0 %; ZN Kc = 3.83, τI = 3.1 s, overshoot 1.0 %. Outer loops set the ratio setpoints: R1 from the liquefier NG-outlet temperature, R2 from the LNG temperature, R3 from the PR inventory (level). |

## Thermodynamic check (GERG-2008)

| Bundle | Hot release PR / GERG (MW) | Cold outlet PR → GERG closure (°C) | Min approach GERG (K) | Superheat GERG (K) |
| --- | --- | --- | --- | --- |
| ANG | 21.71 / 21.67 | -8.81 → -11.25 | 5.77 | -0.64 |
| AMR | 112.75 / 111.11 | -7.00 → -11.35 | 5.77 | -0.73 |
| BNG | 21.96 / 22.87 | -30.43 → -28.80 | 5.27 | 11.42 |
| BMR | 53.21 / 53.91 | -30.43 → -37.19 | 5.29 | 3.03 |
| L | 77.68 / 80.06 | -55.62 → -47.07 | -5.93 | 18.82 |
| S | 79.76 / 77.40 | -82.66 → -95.05 | 3.96 | 0.46 |

At the PR optimum's flows, GERG-2008 enthalpies do not close the liquefier: R1 would need +3.1 % and R2 -5.9 %.

Re-optimised with GERG-2008 exchanger properties (areas re-sized at the same design point): 122.51 MW against 125.84 MW with PR (-2.6 %); R1 0.9156 (+1.0 %), R2 0.7358 (-5.7 %); active: ANG dry kJ/kg, BNG dry kJ/kg, BMR dry kJ/kg, L dry kJ/kg. The active set gains the LR superheat floor. Three of four disturbance cases did not converge on the GERG-2008 smooth maps, so the GERG-2008 scenario is used at the nominal point only.

