# Equipment 50 · lr-drum · LR separator after the JT valve (feeds the lchx shell distributors)

Separator of the LR loop after the JT valve lr-jt, upstream of the shell of the liquefaction SWHE lchx (25-HX-101). It splits the flashed refrigerant into vapour and liquid so that both can be spread evenly over the tube bundle through their own distributors (US 6,253,574 B1, as quoted in WS6.md: liquid and flash gas fed together for good distribution). In v10 the two-phase stream goes to the shell as one stream (stream map D6); the split below is the flash at the drum state. It is the only liquid holdup of its loop besides the shell itself, so its level floats with the loop inventory (Jensen & Skogestad 2007, Rule 2).

Files: `code/run.py` (runs the steps for this drum), shared code in `equipment/tools/ws2e/` (`cases.py` plant states of the base and the disturbance cases on v10; `drum.py` drum model, holdup, feasibility and control; `readme.py` this page), `results/steps.json` (every number below). Basis: v10 mode I, corrected base (model/v10/results/mode_I_released.json, J* = 18,219.95 USD/h), re-evaluated with the site Peng–Robinson package (equipment/tools/ws2e/runs/cases.json); stream ids from `equipment/00-plant-map/stream_map.json`. Neighbours: lr-jt (equipment 27) upstream; lchx shell vapour and liquid distributors downstream.

## 1. Inputs

| Stream | Name | From / to | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction (%) | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|
| S44 | Two-phase refrigerant after the let-down | lr-jt | -93.48 | 2.263 | 5,605.2 | 164.0 | 2P | 6.59 | 0.0000 / 0.0912 / 0.8756 / 0.0332 |

Entry state: two-phase, vapour fraction 6.59 % (isenthalpic let-down in v10).

## 2. Outputs

| Stream | Name | From / to | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction (%) | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|
| S45 | Vapour to the shell vapour distributor | shell | -93.48 | 2.263 | 369.1 | 7.6 | V | 100.00 | 0.0000 / 0.6693 / 0.3298 / 0.0009 |
| S46 | Liquid to the shell liquid distributor | shell | -93.48 | 2.263 | 5,236.1 | 156.3 | L | 0.00 | 0.0000 / 0.0504 / 0.9141 / 0.0354 |

Closure (each outlet phase re-evaluated on its own at the drum T, P): mass -3.8e-08 kg/s, components 2.5e-06 mol/s, energy F h_F − V h_V − L h_L = 0.0e+00 MW (adiabatic drum). Stream map check: F = V + L as on the unit card.

## 3. Model

- F = V + L; F z_i = V y_i + L x_i; y_i = K_i(T, P, x, y) x_i (Peng–Robinson fugacity equality); F h_F = V h_V + L h_L (adiabatic).
- Vapour y = 0.0000 / 0.6693 / 0.3298 / 0.0009; liquid x = 0.0000 / 0.0504 / 0.9141 / 0.0354 (N2/C1/C2/C3).
- Holdup: dV_L/dt = v_L (L_in − L_out); L_out goes to the shell liquid distributor without a valve of its own on the redrawn P&ID, so the level is set by the loop inventory (integrating, Rule 2 of Jensen & Skogestad 2007).
- Phase checks: vapour line free of liquid (Souders–Brown), liquid line not flashing: a 2.0 m head [ASUMSI] subcools the drum liquid by 1.40 K at the distributor inlet.

Holdup and vessel [ASUMSI]. Liquid volume of the level span V_N = t_hold × Q_L with t_hold = 5 min of liquid inflow (a common separator-design holdup of a few minutes; separator design guides such as Svrcek & Monnery 1993 tabulate holdup times by service, not checked at source here). Horizontal drum, L/D = 3, diameter the larger of the one that puts V_N below half height and the one that keeps the vapour at 80 % of the Souders–Brown velocity over the half cross-section at the base:

| Quantity | Value |
|---|---|
| Liquid inflow Q_L (m³/s) | 0.2632 |
| Liquid volume of the level span V_N (m³) | 79.0 |
| Diameter from the liquid / from the vapour (m) | 4.06 / 2.15 (sized by the liquid holdup) |
| Vessel D × L (m), volume (m³) | 4.06 × 12.19, 157.9 |
| Vapour velocity / Souders–Brown limit (K = 0.12 m/s, horizontal) | 0.362 / 1.617 m/s |
| Time for the full liquid flow to empty the span (s) | 300 |
| Self-regulating outflow time constant 2V/q (s): this volume / model/v10/results/dynamics.json (10 m³) | 600 / 76.0 |

A vapour-sized diameter above about 5 m means parallel drums in a real plant (one per core or core bank); the core arrangement is not public, so the size is given as one equivalent drum. The emulator (model/emulator, WS5) has no liquid holdup states: V_N is the value to use if drum levels are added there; dynamics.json used 10 m³, which gives the 34–96 s time constants stored there.

## 4. Disturbances

Disturbances: the loop flow and the let-down inlet state (set by the exchanger upstream), the drum pressure (set by the loop compressor) and the loop inventory.

Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C, feed ±5 / ±10 %), every operating variable of the plant re-optimised (v10, valid = site flash agrees; J* equals the stored case results of model/v10/results/ws6/sens.json and equipment/tools/ws2b/runs/dist.json, see §11):

| Case | J* (USD/h) | P (bar a) | T (°C) | F (mol/s) | β in (%) | y_N2 / y_C1 | Q_L (m³/s) |
|---|---|---|---|---|---|---|---|
| nominal | 18,220.0 | 2.263 | -93.48 | 5,605.2 | 6.59 | 0.000 / 0.669 | 0.2632 |
| Tsw9 | 17,640.8 | 2.251 | -93.69 | 5,667.4 | 6.54 | 0.000 / 0.671 | 0.2661 |
| Tsw15 | 18,832.1 | 2.276 | -93.27 | 5,540.3 | 6.63 | 0.000 / 0.667 | 0.2602 |
| feed-5 | 17,035.1 | 2.305 | -93.30 | 5,550.3 | 6.42 | 0.000 / 0.672 | 0.2612 |
| feed+5 | 19,461.7 | 2.227 | -93.61 | 5,659.7 | 6.75 | 0.000 / 0.666 | 0.2653 |
| feed-10 | 15,907.6 | 2.361 | -92.92 | 5,447.0 | 6.29 | 0.000 / 0.673 | 0.2568 |
| feed+10 | 20,833.4 | 2.368 | -91.45 | 5,813.7 | 7.18 | 0.000 / 0.645 | 0.2727 |

## 5. Manipulated variable

None of its own on the redrawn P&ID: the let-down valve upstream (lr-jt) is used for the loop (superheat or flow in Jensen & Skogestad 2006); the liquid leaves by gravity to the shell distributor. The level moves only with the loop inventory (make-up through FF-1/FF-2, outlets).

## 6. Controlled variables

Level of the drum (loop charge); vapour fraction and vapour composition as measurements (the vapour carries the light component first).

## 7. Objective

J_unit = 0: the drum has no cost of its own. Its steady state is set by its neighbours, and the holdup does not enter J (v10 has no holdup variable; Jensen & Skogestad 2009: a level with no steady-state effect is not a steady-state DOF). Check: the level model integrated to steady state at two level setpoints (40 % and 60 %) gives outlet flows that differ by 2.2e-10 mol/s and ΔJ = 0. Steady-state DOF count: valve MVs 0 − holdups without steady-state effect 0 = 0. Without a valve of its own the level is not even an independent variable: it follows the loop charge, which is fixed in a closed loop (Jensen & Skogestad 2007, Rules 1–2); the 40/60 % check stands for filling or draining this drum at constant active charge, which does not change operation (same paper, §2.2).

One caveat for the composition layer: the drum liquid differs from the loop composition (x = 0.0000 / 0.0504 / 0.9141 / 0.0354 vs z = 0.0000 / 0.0912 / 0.8756 / 0.0332), so moving 1 % of the loop charge into this drum shifts the circulating composition by Δz = -0.0000 / 0.0004 / -0.0004 / -0.0000 (largest C1, +0.00041). This is the mechanism of Jensen & Skogestad (2007), Remark 3 (two tanks of different composition), and it is a slow composition handle, not a steady-state DOF of the plant at fixed composition. The loop charge itself is not public.

## 8. Constraints

| Constraint | Value at the base | Limit | Margin |
|---|---|---|---|
| Liquid residence time at normal level | 5.0 min | ≥ 3.0 min [ASUMSI] | 2.0 min |
| Vapour velocity / Souders–Brown limit | 0.224 | ≤ 1 | 0.776 |
| Subcooling of the liquid outlet by the static head | 1.40 K | > 0 | — |
| Level within the span (25–75 % of volume) | 50 % | 0–100 % of span | 50 % of span |

None of these enters the plant optimum: none is a constraint of v10, and none is active at any case of §9.

## 9. Contour: replaced by the feasibility check

The drum has no steady-state DOF (§7), so there is no cost surface to draw. In its place: the feasibility of the drum over the disturbance set (seawater 3 / 6 / 9 °C as Tsw 9 / 12 / 15 °C, feed ±10 %), with the vessel fixed at its base size. 5/5 cases pass.

| Case | P (bar a) | T in (°C) | Phase in | β in (%) | Q_L (m³/s) | Residence time (min) | u / u_max | Head subcooling (K) | Pass |
|---|---|---|---|---|---|---|---|---|---|
| nominal | 2.263 | -93.48 | 2P | 6.59 | 0.2632 | 5.00 | 0.224 | 1.40 | yes |
| Tsw9 | 2.251 | -93.69 | 2P | 6.54 | 0.2661 | 4.95 | 0.225 | 1.41 | yes |
| Tsw15 | 2.276 | -93.27 | 2P | 6.63 | 0.2602 | 5.06 | 0.223 | 1.39 | yes |
| feed-10 | 2.361 | -92.92 | 2P | 6.29 | 0.2568 | 5.12 | 0.204 | 1.35 | yes |
| feed+10 | 2.368 | -91.45 | 2P | 7.18 | 0.2727 | 4.83 | 0.252 | 1.34 | yes |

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

Inlet against the stream map (S44): T -93.483 vs -93.483 °C, P 2.2630 vs 2.2630 bar a, F 5,605.2 vs 5,605.2 mol/s, vapour fraction 6.585 vs 6.585 %.

## 12. Control loop

Level loop. Process seen by the controller: an integrator with delay, level' = k' (q_MV − q_load)(t − θ), k' = 100 v_L / V_span = 6.366e-05 % per s per mol/s of liquid, θ = 1.5 s [ASUMSI] (valve 1.0 s + transmitter 0.5 s). SIMC for an integrating process (Skogestad 2003): Kc = 1/(k'(τc + θ)), τI = 4(τc + θ). Tight: τc = θ. Averaging: the smallest gain that keeps the level within ±25 % of span for a step of 10 % of the liquid flow (Δu0 = 523.6 mol/s): Kc,min = |Δu0|/|Δymax| (Skogestad 2006), τc from it. Both were simulated for that step:

| Tuning | τc (s) | Kc (mol/s per %) | τI (s) | Peak level deviation (% of span) | Time to peak (s) | Peak MV move / Δu0 | Settling to 5 % (s) |
|---|---|---|---|---|---|---|---|
| Tight | 1.5 | 5,236.1 | 12.0 | 0.099 | 4.5 | 1.28 | 30 |
| Averaging | 748.5 | 20.94 | 3,000.0 | 18.41 | 1,498.2 | 1.14 | 8,612.5 |

Choice: **averaging / floating level**. On the redrawn P&ID the drum has no valve of its own; the let-down upstream serves the loop (superheat or flow), and this drum is the loop's largest free liquid holdup, so its level shows the loop charge (Jensen & Skogestad 2007, Rule 2). The inventory loop acts slowly on the make-up FF-1 (equipment 10) or a bleed. Tight control of this level with the let-down valve would take that valve from the loop and pass every level move into the loop flow. The vapour of this drum is the light end of the loop (y_N2 0.000, y_C1 0.669): a vapour bleed here removes the lightest component first, which is relevant for the composition layer (WS1).

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Inlet S44: T, P, F, vapour fraction | -93.48 °C, 2.263 bar a, 5,605.2 mol/s, 6.59 % | Partial | v10 mode I, corrected base (model/v10/results/mode_I_released.json, J* = 18,219.95 USD/h), re-evaluated with the site Peng–Robinson package (equipment/tools/ws2e/runs/cases.json) |
| 2 | Vapour / liquid flow | 369.1 / 5,236.1 mol/s | Partial | Peng–Robinson flash at the drum state |
| 3 | Vapour y, liquid x (N2/C1/C2/C3) | 0.0000 / 0.6693 / 0.3298 / 0.0009; 0.0000 / 0.0504 / 0.9141 / 0.0354 | Partial | Peng–Robinson flash |
| 4 | Function of the drum | separator feeding the shell distributors | Partial | US 6,253,574 B1 (Linde / Den norske stats oljeselskap, 2001), col. 4 l. 64 – col. 5 l. 12, as quoted in context/model-1812/WS6.md §2: separator/storage vessels downstream of the expansion valves, liquid and flash gas fed together to the exchangers, level control valves, vessels able to store the cycle charge at shutdown |
| 5 | Equation of state | Peng–Robinson | Confirmed | Pak Risvan 28 Nov (CONTEXT §8); v10 choose("PR") |
| 6 | Seawater range | 3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C) | Partial | thinkstep (2020) p. 51; 6 K cooler approach [ASUMSI] (PLAN §0) |
| 7 | Feed disturbance | ±5 / ±10 % | Not yet | [ASUMSI] disturbance set of the project (PLAN §0, equipment 13) |
| 8 | Steady-state DOF of the drum | 0 (J_unit = 0) | Partial | Jensen & Skogestad (2009), Steady-state operational degrees of freedom with application to refrigeration cycles, Ind. Eng. Chem. Res. 48, 6652–6659 (holdups with no steady-state effect are not steady-state DOF); check in §7 |
| 9 | Normal liquid holdup time | 5 min of liquid inflow | Not yet | [ASUMSI] separator-design practice (Svrcek & Monnery 1993, holdup by service; not checked at source) |
| 10 | Normal liquid volume, vessel D × L | 79.0 m³, 4.06 × 12.19 m | Not yet | [ASUMSI] computed from no. above, L/D 3 |
| 11 | Minimum residence time in any case | 3.0 min | Not yet | [ASUMSI] |
| 12 | Souders–Brown coefficient, horizontal drum | 0.12 m/s (vapour at ≤ 80 % of the limit at the base) | Not yet | [ASUMSI] typical value for horizontal drums with a mesh pad |
| 13 | Static head at the liquid outlet | 2.0 m | Not yet | [ASUMSI] |
| 14 | Level-loop delay θ | 1.5 s | Not yet | [ASUMSI] valve 1.0 s + transmitter 0.5 s |
| 15 | SIMC tight tuning | Kc 5,236.1 mol/s per %, τI 12.0 s | Partial | Skogestad (2003), Simple analytic rules for model reduction and PID controller tuning, J. Process Control 13, 291–309, §3, eqs. (19)–(23) |
| 16 | Averaging tuning (±25 % span for a 10 % step) | Kc 20.94 mol/s per %, τI 3,000.0 s | Partial | Skogestad (2006), Tuning for smooth PID control with acceptable disturbance rejection, Ind. Eng. Chem. Res. 45, 7817–7822 (minimum controller gain |Δu0|/|Δymax|; not opened here); ±25 % [ASUMSI] |
| 17 | Feasibility over the disturbance set | 5/5 cases pass | Partial | v10 cases (equipment/tools/ws2e/runs/cases.json) |
