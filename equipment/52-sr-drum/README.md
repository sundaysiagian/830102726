# Equipment 52 · sr-drum · SR separator / receiver 25-VD-114 after the expander and its JT bypass

Receiver of the SR loop after the let-down (liquid expander 25-CT-101 or its JT bypass 25-PV-1282B): Havtil (2024) p. 9 names it "subcooling cycle refrigerant receiver (25-VD-114)" at "about 3.1 barg and a temperature of -157°C", from which the liquid flows to the shell of the subcooler 25-HX-102 (schx). It splits the flashed refrigerant into vapour and liquid so that both can be spread evenly over the tube bundle through their own distributors (US 6,253,574 B1, as quoted in WS6.md: liquid and flash gas fed together for good distribution). In v10 the two-phase stream goes to the shell as one stream (stream map D6); the split below is the flash at the drum state. It is the only liquid holdup of its loop besides the shell itself, so its level floats with the loop inventory (Jensen & Skogestad 2007, Rule 2).

Files: `code/run.py` (runs the steps for this drum), shared code in `equipment/tools/ws2e/` (`cases.py` plant states of the base and the disturbance cases on v10; `drum.py` drum model, holdup, feasibility and control; `readme.py` this page), `results/steps.json` (every number below). Basis: v10 mode I, corrected base (model/v10/results/mode_I_released.json, J* = 18,219.95 USD/h), re-evaluated with the site Peng–Robinson package (equipment/tools/ws2e/runs/cases.json); stream ids from `equipment/00-plant-map/stream_map.json`. Neighbours: sr-byp (equipment 26) and sr-exp (equipment 25) upstream; schx shell downstream.

## 1. Inputs

| Stream | Name | From / to | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction (%) | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|
| S58 (+ S59 = 0) | Two-phase refrigerant after the let-down | sr-byp / sr-exp | -158.97 | 2.326 | 6,110.3 | 127.2 | 2P | 6.54 | 0.0743 / 0.6488 / 0.2769 / 0.0000 |

Entry state: two-phase, vapour fraction 6.54 % (isenthalpic let-down in v10). Check against the plant: Havtil (2024) p. 9 gives the receiver at about 3.1 barg (≈ 4.11 bar a) and −157 °C. The v10 SR composition boils at -156.63 °C at 4.11 bar a, 0.4 K from the plant value for a receiver holding saturated liquid. The same isenthalpic let-down to 4.11 bar a gives -154.29 °C with vapour fraction 1.84 %. v10 lets down to 2.326 bar a because its SR suction pressure is at the 2 bar bound of Jensen & Skogestad (2006) (open item in WS6.md §1).

## 2. Outputs

| Stream | Name | From / to | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction (%) | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|
| S60 | Vapour to the shell vapour distributor | shell | -158.97 | 2.326 | 399.7 | 9.4 | V | 100.00 | 0.6142 / 0.3855 / 0.0003 / 0.0000 |
| S61 | Liquid to the shell liquid distributor | shell | -158.97 | 2.326 | 5,710.6 | 117.8 | L | 0.00 | 0.0365 / 0.6672 / 0.2963 / 0.0000 |

Closure (each outlet phase re-evaluated on its own at the drum T, P): mass -3.4e-08 kg/s, components 7.1e-06 mol/s, energy F h_F − V h_V − L h_L = -6.4e-08 MW (adiabatic drum). Stream map check: F = V + L as on the unit card.

## 3. Model

- F = V + L; F z_i = V y_i + L x_i; y_i = K_i(T, P, x, y) x_i (Peng–Robinson fugacity equality); F h_F = V h_V + L h_L (adiabatic).
- Vapour y = 0.6142 / 0.3855 / 0.0003 / 0.0000; liquid x = 0.0365 / 0.6672 / 0.2963 / 0.0000 (N2/C1/C2/C3).
- Holdup: dV_L/dt = v_L (L_in − L_out); L_out goes to the shell liquid distributor without a valve of its own on the redrawn P&ID, so the level is set by the loop inventory (integrating, Rule 2 of Jensen & Skogestad 2007).
- Phase checks: vapour line free of liquid (Souders–Brown), liquid line not flashing: a 2.0 m head [ASUMSI] subcools the drum liquid by 0.86 K at the distributor inlet.

Holdup and vessel [ASUMSI]. Liquid volume of the level span V_N = t_hold × Q_L with t_hold = 5 min of liquid inflow (a common separator-design holdup of a few minutes; separator design guides such as Svrcek & Monnery 1993 tabulate holdup times by service, not checked at source here). Horizontal drum, L/D = 3, diameter the larger of the one that puts V_N below half height and the one that keeps the vapour at 80 % of the Souders–Brown velocity over the half cross-section at the base:

| Quantity | Value |
|---|---|
| Liquid inflow Q_L (m³/s) | 0.2093 |
| Liquid volume of the level span V_N (m³) | 62.8 |
| Diameter from the liquid / from the vapour (m) | 3.76 / 2.07 (sized by the liquid holdup) |
| Vessel D × L (m), volume (m³) | 3.76 × 11.29, 125.6 |
| Vapour velocity / Souders–Brown limit (K = 0.12 m/s, horizontal) | 0.279 / 1.155 m/s |
| Time for the full liquid flow to empty the span (s) | 300 |
| Self-regulating outflow time constant 2V/q (s): this volume / model/v10/results/dynamics.json (10 m³) | 600 / 95.6 |

A vapour-sized diameter above about 5 m means parallel drums in a real plant (one per core or core bank); the core arrangement is not public, so the size is given as one equivalent drum. The emulator (model/emulator, WS5) has no liquid holdup states: V_N is the value to use if drum levels are added there; dynamics.json used 10 m³, which gives the 34–96 s time constants stored there.

## 4. Disturbances

Disturbances: the loop flow and the let-down inlet state (set by the exchanger upstream), the drum pressure (set by the loop compressor) and the loop inventory.

Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C, feed ±5 / ±10 %), every operating variable of the plant re-optimised (v10, valid = site flash agrees; J* equals the stored case results of model/v10/results/ws6/sens.json and equipment/tools/ws2b/runs/dist.json, see §11):

| Case | J* (USD/h) | P (bar a) | T (°C) | F (mol/s) | β in (%) | y_N2 / y_C1 | Q_L (m³/s) |
|---|---|---|---|---|---|---|---|
| nominal | 18,220.0 | 2.326 | -158.97 | 6,110.3 | 6.54 | 0.614 / 0.386 | 0.2093 |
| Tsw9 | 17,640.8 | 2.311 | -159.02 | 6,066.6 | 6.59 | 0.613 / 0.386 | 0.2077 |
| Tsw15 | 18,832.1 | 2.342 | -158.91 | 6,155.7 | 6.49 | 0.615 / 0.385 | 0.2110 |
| feed-5 | 17,035.1 | 2.375 | -158.80 | 5,781.4 | 6.39 | 0.617 / 0.383 | 0.1984 |
| feed+5 | 19,461.7 | 2.278 | -159.13 | 6,451.3 | 6.69 | 0.611 / 0.388 | 0.2205 |
| feed-10 | 15,907.6 | 2.439 | -158.59 | 5,490.2 | 6.19 | 0.621 / 0.379 | 0.1889 |
| feed+10 | 20,833.4 | 2.342 | -158.91 | 7,351.6 | 6.49 | 0.615 / 0.385 | 0.2520 |

## 5. Manipulated variable

None of its own on the redrawn P&ID: the let-down valve upstream (sr-byp / sr-exp) is used for the loop (superheat or flow in Jensen & Skogestad 2006); the liquid leaves by gravity to the shell distributor. The level moves only with the loop inventory (make-up through FF-1/FF-2, outlets).

## 6. Controlled variables

Level of the drum (loop charge); vapour fraction and vapour composition as measurements (the vapour carries the light component first).

## 7. Objective

J_unit = 0: the drum has no cost of its own. Its steady state is set by its neighbours, and the holdup does not enter J (v10 has no holdup variable; Jensen & Skogestad 2009: a level with no steady-state effect is not a steady-state DOF). Check: the level model integrated to steady state at two level setpoints (40 % and 60 %) gives outlet flows that differ by 2.4e-10 mol/s and ΔJ = 0. Steady-state DOF count: valve MVs 0 − holdups without steady-state effect 0 = 0. Without a valve of its own the level is not even an independent variable: it follows the loop charge, which is fixed in a closed loop (Jensen & Skogestad 2007, Rules 1–2); the 40/60 % check stands for filling or draining this drum at constant active charge, which does not change operation (same paper, §2.2).

One caveat for the composition layer: the drum liquid differs from the loop composition (x = 0.0365 / 0.6672 / 0.2963 / 0.0000 vs z = 0.0743 / 0.6488 / 0.2769 / 0.0000), so moving 1 % of the loop charge into this drum shifts the circulating composition by Δz = 0.0004 / -0.0002 / -0.0002 / -0.0000 (largest N2, +0.00038). This is the mechanism of Jensen & Skogestad (2007), Remark 3 (two tanks of different composition), and it is a slow composition handle, not a steady-state DOF of the plant at fixed composition. The loop charge itself is not public.

## 8. Constraints

| Constraint | Value at the base | Limit | Margin |
|---|---|---|---|
| Liquid residence time at normal level | 5.0 min | ≥ 3.0 min [ASUMSI] | 2.0 min |
| Vapour velocity / Souders–Brown limit | 0.242 | ≤ 1 | 0.758 |
| Subcooling of the liquid outlet by the static head | 0.86 K | > 0 | — |
| Level within the span (25–75 % of volume) | 50 % | 0–100 % of span | 50 % of span |

None of these enters the plant optimum: none is a constraint of v10, and none is active at any case of §9.

## 9. Contour: replaced by the feasibility check

The drum has no steady-state DOF (§7), so there is no cost surface to draw. In its place: the feasibility of the drum over the disturbance set (seawater 3 / 6 / 9 °C as Tsw 9 / 12 / 15 °C, feed ±10 %), with the vessel fixed at its base size. 5/5 cases pass.

| Case | P (bar a) | T in (°C) | Phase in | β in (%) | Q_L (m³/s) | Residence time (min) | u / u_max | Head subcooling (K) | Pass |
|---|---|---|---|---|---|---|---|---|---|
| nominal | 2.326 | -158.97 | 2P | 6.54 | 0.2093 | 5.00 | 0.242 | 0.86 | yes |
| Tsw9 | 2.311 | -159.02 | 2P | 6.59 | 0.2077 | 5.04 | 0.243 | 0.87 | yes |
| Tsw15 | 2.342 | -158.91 | 2P | 6.49 | 0.2110 | 4.96 | 0.241 | 0.86 | yes |
| feed-10 | 2.439 | -158.59 | 2P | 6.19 | 0.1889 | 5.54 | 0.202 | 0.83 | yes |
| feed+10 | 2.342 | -158.91 | 2P | 6.49 | 0.2520 | 4.15 | 0.288 | 0.86 | yes |

## 10. Optimum

No unit optimisation: with zero steady-state DOF the drum state at each case is the plant optimum of v10 (IPOPT on the whole plant, cases of §4). The drum adds no term to J and no active constraint.

## 11. Verification

The case states are re-solved v10 optima; J* agrees with the stored case results:

| Case | J* here (USD/h) | J* stored | Difference |
|---|---|---|---|
| nominal | 18,220.0 | 18,220.0 | +0.000 |
| Tsw9 | 17,640.8 | 17,640.8 | +0.000 |
| Tsw15 | 18,832.1 | 18,832.1 | +0.000 |
| feed-5 | 17,035.1 | 17,035.1 | -0.000 |
| feed+5 | 19,461.7 | 19,461.7 | +0.000 |
| feed-10 | 15,907.6 | 15,907.4 | +0.149 |
| feed+10 | 20,833.4 | 20,833.4 | +0.000 |

Inlet against the stream map (S58): T -158.967 vs -158.967 °C, P 2.3261 vs 2.3261 bar a, F 6,110.3 vs 6,110.3 mol/s, vapour fraction 6.541 vs 6.541 %.

## 12. Control loop

Level loop. Process seen by the controller: an integrator with delay, level' = k' (q_MV − q_load)(t − θ), k' = 100 v_L / V_span = 5.837e-05 % per s per mol/s of liquid, θ = 1.5 s [ASUMSI] (valve 1.0 s + transmitter 0.5 s). SIMC for an integrating process (Skogestad 2003): Kc = 1/(k'(τc + θ)), τI = 4(τc + θ). Tight: τc = θ. Averaging: the smallest gain that keeps the level within ±25 % of span for a step of 10 % of the liquid flow (Δu0 = 571.1 mol/s): Kc,min = |Δu0|/|Δymax| (Skogestad 2006), τc from it. Both were simulated for that step:

| Tuning | τc (s) | Kc (mol/s per %) | τI (s) | Peak level deviation (% of span) | Time to peak (s) | Peak MV move / Δu0 | Settling to 5 % (s) |
|---|---|---|---|---|---|---|---|
| Tight | 1.5 | 5,710.6 | 12.0 | 0.099 | 4.5 | 1.28 | 30 |
| Averaging | 748.5 | 22.84 | 3,000.0 | 18.41 | 1,498.2 | 1.14 | 8,612.5 |

Choice: **averaging / floating level**. On the redrawn P&ID the drum has no valve of its own; the let-down upstream serves the loop (superheat or flow), and this drum is the loop's largest free liquid holdup, so its level shows the loop charge (Jensen & Skogestad 2007, Rule 2). The inventory loop acts slowly on the make-up FF-2 (equipment 11) or a bleed. Tight control of this level with the let-down valve would take that valve from the loop and pass every level move into the loop flow. The vapour of this drum is the light end of the loop (y_N2 0.614, y_C1 0.386): a vapour bleed here removes the lightest component first, which is relevant for the composition layer (WS1).

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Inlet S58: T, P, F, vapour fraction | -158.97 °C, 2.326 bar a, 6,110.3 mol/s, 6.54 % | Partial | v10 mode I, corrected base (model/v10/results/mode_I_released.json, J* = 18,219.95 USD/h), re-evaluated with the site Peng–Robinson package (equipment/tools/ws2e/runs/cases.json) |
| 2 | Vapour / liquid flow | 399.7 / 5,710.6 mol/s | Partial | Peng–Robinson flash at the drum state |
| 3 | Vapour y, liquid x (N2/C1/C2/C3) | 0.6142 / 0.3855 / 0.0003 / 0.0000; 0.0365 / 0.6672 / 0.2963 / 0.0000 | Partial | Peng–Robinson flash |
| 4 | Function of the drum | separator feeding the shell distributors | Partial | US 6,253,574 B1 (Linde / Den norske stats oljeselskap, 2001), col. 4 l. 64 – col. 5 l. 12, as quoted in context/model-1812/WS6.md §2: separator/storage vessels downstream of the expansion valves, liquid and flash gas fed together to the exchangers, level control valves, vessels able to store the cycle charge at shutdown |
| 5 | Receiver 25-VD-114 operating point | plant: about 3.1 barg (4.1 bar a), −157 °C; v10: 2.326 bar a, -158.97 °C | Partial | Havtil (2024), investigation report 2023/809 (English), p. 9–10: "subcooling cycle refrigerant receiver (25-VD-114)", "about 3.1 barg and a temperature of -157°C"; let-down "via either valve 25-PV-1282B or turbine 25-CT-101"; v10 sits at the 2 bar suction bound of Jensen & Skogestad (2006) (WS6 open item) |
| 6 | Equation of state | Peng–Robinson | Confirmed | Pak Risvan 28 Nov (CONTEXT §8); v10 choose("PR") |
| 7 | Seawater range | 3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C) | Partial | thinkstep (2020) p. 51; 6 K cooler approach [ASUMSI] (PLAN §0) |
| 8 | Feed disturbance | ±5 / ±10 % | Not yet | [ASUMSI] disturbance set of the project (PLAN §0, equipment 13) |
| 9 | Steady-state DOF of the drum | 0 (J_unit = 0) | Partial | Jensen & Skogestad (2009), Steady-state operational degrees of freedom with application to refrigeration cycles, Ind. Eng. Chem. Res. 48, 6652–6659 (holdups with no steady-state effect are not steady-state DOF); check in §7 |
| 10 | Normal liquid holdup time | 5 min of liquid inflow | Not yet | [ASUMSI] separator-design practice (Svrcek & Monnery 1993, holdup by service; not checked at source) |
| 11 | Normal liquid volume, vessel D × L | 62.8 m³, 3.76 × 11.29 m | Not yet | [ASUMSI] computed from no. above, L/D 3 |
| 12 | Minimum residence time in any case | 3.0 min | Not yet | [ASUMSI] |
| 13 | Souders–Brown coefficient, horizontal drum | 0.12 m/s (vapour at ≤ 80 % of the limit at the base) | Not yet | [ASUMSI] typical value for horizontal drums with a mesh pad |
| 14 | Static head at the liquid outlet | 2.0 m | Not yet | [ASUMSI] |
| 15 | Level-loop delay θ | 1.5 s | Not yet | [ASUMSI] valve 1.0 s + transmitter 0.5 s |
| 16 | SIMC tight tuning | Kc 5,710.6 mol/s per %, τI 12.0 s | Partial | Skogestad (2003), Simple analytic rules for model reduction and PID controller tuning, J. Process Control 13, 291–309, §3, eqs. (19)–(23) |
| 17 | Averaging tuning (±25 % span for a 10 % step) | Kc 22.84 mol/s per %, τI 3,000.0 s | Partial | Skogestad (2006), Tuning for smooth PID control with acceptable disturbance rejection, Ind. Eng. Chem. Res. 45, 7817–7822 (minimum controller gain |Δu0|/|Δymax|; not opened here); ±25 % [ASUMSI] |
| 18 | Feasibility over the disturbance set | 5/5 cases pass | Partial | v10 cases (equipment/tools/ws2e/runs/cases.json) |
