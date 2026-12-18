# Equipment 44 · pr-acc · PR accumulator (receiver after the condensers)

Receiver of the PR loop after the seawater condensers pr-c1/pr-c2. It holds the condensed PR at its bubble point and feeds the PR liquid line to the precoolers. As a high-pressure tank without a valve before it, it makes the condenser outlet saturated liquid (Jensen & Skogestad 2007, §2.2.2 and Fig. 3), and it is the largest liquid holdup of the PR loop: its level floats with the loop inventory (Rule 2, same paper). It has no equations in v10 beyond the mass balance.

Files: `code/run.py` (runs the steps for this drum), shared code in `equipment/tools/ws2e/` (`cases.py` plant states of the base and the disturbance cases on v10; `drum.py` drum model, holdup, feasibility and control; `readme.py` this page), `results/steps.json` (every number below). Basis: v10 mode I, corrected base (model/v10/results/mode_I_released.json, J* = 18,219.95 USD/h), re-evaluated with the site Peng–Robinson package (equipment/tools/ws2e/runs/cases.json); stream ids from `equipment/00-plant-map/stream_map.json`. Neighbours: pr-c2 (equipment 21) upstream; PR liquid line → pc-ref MP (v10) / pr-aux1, pr-aux2 (P&ID).

## 1. Inputs

| Stream | Name | From / to | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction (%) | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|
| S13 | Condensed PR | pr-c2 | 12.00 | 23.479 | 14,976.5 | 506.7 | L | 0.00 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |

Entry state: liquid at 12.00 °C = the condenser outlet Tsw; bubble point at this pressure 12.00 °C, subcooling 0.000 K: saturated liquid (v10 pr.cond active). Liquid volume flow 1.1841 m³/s (ρ_L 428.0 kg/m³).

## 2. Outputs

| Stream | Name | From / to | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction (%) | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|
| S14 | PR liquid from the accumulator | PR liquid line | 12.00 | 23.479 | 14,976.5 | 506.7 | L | 0.00 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |

Closure: mass in = out (level constant at steady state, dM/dt = 0); the state does not change through the drum, so components and energy close identically. The liquid inventory itself is not a v10 variable.

## 3. Model

- dM_L/dt = F_cond − F_liq (no level valve before it: high-pressure receiver of Jensen & Skogestad 2007, Fig. 3).
- With a liquid level present, the condenser outlet is saturated liquid: P_cond = P_bub(z, Tsw). This is the state that v10's active constraint pr.cond holds (shadow price about 218 USD/h per bar, unit card); the receiver therefore keeps that constraint active by itself, without a controller.
- Liquid line: a static head of 2.0 m [ASUMSI] subcools the outlet liquid by 0.16 K before the subcooling in pc-ref (no vapour into the liquid line).
- Inventory: M_tot = M_active + M_acc is fixed in a closed loop; the accumulator level is the measure of the loop charge (Jensen & Skogestad 2007, Rule 1–2).

Holdup and vessel [ASUMSI]. Liquid volume of the level span V_N = t_hold × Q_L with t_hold = 5 min of liquid inflow (a common separator-design holdup of a few minutes; separator design guides such as Svrcek & Monnery 1993 tabulate holdup times by service, not checked at source here). Horizontal drum, L/D = 3, diameter the larger of the one that puts V_N below half height and the one that keeps the vapour at 80 % of the Souders–Brown velocity over the half cross-section at the base:

| Quantity | Value |
|---|---|
| Liquid inflow Q_L (m³/s) | 1.1841 |
| Liquid volume of the level span V_N (m³) | 355.2 |
| Diameter from the liquid / from the vapour (m) | 6.71 / 0.00 (sized by the liquid holdup) |
| Vessel D × L (m), volume (m³) | 6.71 × 20.12, 710.5 |
| Vapour velocity | no vapour outlet (vent only) |
| Time for the full liquid flow to empty the span (s) | 300 |
| Self-regulating outflow time constant 2V/q (s): this volume / model/v10/results/dynamics.json (10 m³) | 600 / 16.9 |

A vapour-sized diameter above about 5 m means parallel drums in a real plant (one per core or core bank); the core arrangement is not public, so the size is given as one equivalent drum. The emulator (model/emulator, WS5) has no liquid holdup states: V_N is the value to use if drum levels are added there; dynamics.json used 10 m³, which gives the 34–96 s time constants stored there.

## 4. Disturbances

Disturbances: the condensed flow (PR circulation), the condenser outlet temperature (seawater) and the PR inventory (make-up through FF-3, leaks, the PR sent to Systems 26/27).

Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C, feed ±5 / ±10 %), every operating variable of the plant re-optimised (v10, valid = site flash agrees; J* equals the stored case results of model/v10/results/ws6/sens.json and equipment/tools/ws2b/runs/dist.json, see §11):

| Case | J* (USD/h) | P (bar a) | T (°C) | F (mol/s) | Subcooling (K) | Q_L (m³/s) |
|---|---|---|---|---|---|---|
| nominal | 18,220.0 | 23.479 | 12.00 | 14,976.5 | 0.000 | 1.1841 |
| Tsw9 | 17,640.8 | 21.974 | 9.00 | 14,364.0 | -0.000 | 1.1128 |
| Tsw15 | 18,832.1 | 25.051 | 15.00 | 15,638.6 | 0.000 | 1.2636 |
| feed-5 | 17,035.1 | 23.479 | 12.00 | 14,125.2 | 0.000 | 1.1168 |
| feed+5 | 19,461.7 | 23.479 | 12.00 | 15,834.8 | 0.000 | 1.2520 |
| feed-10 | 15,907.6 | 23.479 | 12.00 | 13,250.7 | 0.000 | 1.0477 |
| feed+10 | 20,833.4 | 23.479 | 12.00 | 16,631.4 | 0.000 | 1.3150 |

## 5. Manipulated variable

None of its own: no valve between the condenser and the receiver, and the liquid leaves through the level valves of the thermosiphon drums. Inventory moves only through make-up (FF-3, equipment 12) and the PR outlets.

## 6. Controlled variables

Accumulator level: the measure of the PR loop charge (slow inventory loop). Condenser outlet subcooling as a check (zero with a level present).

## 7. Objective

J_unit = 0: the drum has no cost of its own. Its steady state is set by its neighbours, and the holdup does not enter J (v10 has no holdup variable; Jensen & Skogestad 2009: a level with no steady-state effect is not a steady-state DOF). Check: the level model integrated to steady state at two level setpoints (40 % and 60 %) gives outlet flows that differ by 6.3e-10 mol/s and ΔJ = 0. Steady-state DOF count: valve MVs 0 − holdups without steady-state effect 0 = 0. Without a valve of its own the level is not even an independent variable: it follows the loop charge, which is fixed in a closed loop (Jensen & Skogestad 2007, Rules 1–2); the 40/60 % check stands for filling or draining this drum at constant active charge, which does not change operation (same paper, §2.2).

One caveat for the composition layer: the drum liquid differs from the loop composition (x = 0.0000 / 0.0000 / 0.7314 / 0.2686 vs z = 0.0000 / 0.0000 / 0.7314 / 0.2686), so moving 1 % of the loop charge into this drum shifts the circulating composition by Δz = -0.0000 / -0.0000 / -0.0000 / -0.0000 (largest N2, -0.00000). This is the mechanism of Jensen & Skogestad (2007), Remark 3 (two tanks of different composition), and it is a slow composition handle, not a steady-state DOF of the plant at fixed composition. The loop charge itself is not public.

## 8. Constraints

| Constraint | Value at the base | Limit | Margin |
|---|---|---|---|
| Liquid residence time at normal level | 5.0 min | ≥ 3.0 min [ASUMSI] | 2.0 min |
| Subcooling of the liquid outlet by the static head | 0.16 K | > 0 | — |
| Level within the span (25–75 % of volume) | 50 % | 0–100 % of span | 50 % of span |

None of these enters the plant optimum: none is a constraint of v10, and none is active at any case of §9.

## 9. Contour: replaced by the feasibility check

The drum has no steady-state DOF (§7), so there is no cost surface to draw. In its place: the feasibility of the drum over the disturbance set (seawater 3 / 6 / 9 °C as Tsw 9 / 12 / 15 °C, feed ±10 %), with the vessel fixed at its base size. 5/5 cases pass.

| Case | P (bar a) | T in (°C) | Phase in | β in (%) | Q_L (m³/s) | Residence time (min) | u / u_max | Head subcooling (K) | Pass |
|---|---|---|---|---|---|---|---|---|---|
| nominal | 23.479 | 12.00 | L | 0.00 | 1.1841 | 5.00 | 0.000 | 0.16 | yes |
| Tsw9 | 21.974 | 9.00 | 2P | 0.00 | 1.1128 | 5.32 | 0.000 | 0.17 | yes |
| Tsw15 | 25.051 | 15.00 | L | 0.00 | 1.2636 | 4.69 | 0.000 | 0.15 | yes |
| feed-10 | 23.479 | 12.00 | L | 0.00 | 1.0477 | 5.65 | 0.000 | 0.16 | yes |
| feed+10 | 23.479 | 12.00 | L | 0.00 | 1.3150 | 4.50 | 0.000 | 0.16 | yes |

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

Inlet against the stream map (S13): T 12.000 vs 12.000 °C, P 23.4787 vs 23.4787 bar a, F 14,976.5 vs 14,976.4 mol/s, vapour fraction 0.000 vs 0.000 %.

## 12. Control loop

Level loop. Process seen by the controller: an integrator with delay, level' = k' (q_MV − q_load)(t − θ), k' = 100 v_L / V_span = 2.226e-05 % per s per mol/s of liquid, θ = 1.5 s [ASUMSI] (valve 1.0 s + transmitter 0.5 s). SIMC for an integrating process (Skogestad 2003): Kc = 1/(k'(τc + θ)), τI = 4(τc + θ). Tight: τc = θ. Averaging: the smallest gain that keeps the level within ±25 % of span for a step of 10 % of the liquid flow (Δu0 = 1,497.6 mol/s): Kc,min = |Δu0|/|Δymax| (Skogestad 2006), τc from it. Both were simulated for that step:

| Tuning | τc (s) | Kc (mol/s per %) | τI (s) | Peak level deviation (% of span) | Time to peak (s) | Peak MV move / Δu0 | Settling to 5 % (s) |
|---|---|---|---|---|---|---|---|
| Tight | 1.5 | 14,976.5 | 12.0 | 0.099 | 4.5 | 1.28 | 30 |
| Averaging | 748.5 | 59.91 | 3,000.0 | 18.41 | 1,498.2 | 1.14 | 8,612.5 |

Choice: **no fast level loop** (Jensen & Skogestad 2007, Rule 2: the largest liquid holdup of a closed cycle need not be controlled, the total mass is fixed). The level floats and shows the PR charge. A slow **averaging** inventory loop acts on the FF-3 make-up (equipment 12) or the PR outlet, with τc of hours rather than the averaging τc above, because make-up also changes composition (CONTEXT §5: composition is a slow layer above the SOC layer). The averaging row above is the fastest that the holdup volume needs; it is a bound, not the recommended speed.

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Inlet S13: T, P, F | 12.00 °C, 23.479 bar a, 14,976.5 mol/s | Partial | v10 mode I, corrected base (model/v10/results/mode_I_released.json, J* = 18,219.95 USD/h), re-evaluated with the site Peng–Robinson package (equipment/tools/ws2e/runs/cases.json) |
| 2 | Subcooling at the condenser outlet | 0.000 K (saturated) | Partial | Jensen & Skogestad (2007), Optimal operation of simple refrigeration cycles, Part I, Comput. Chem. Eng. 31, 712–721, pp. 714–716 (Rules 1–2, Remark 3, Figs. 2–4) §2.2.2; v10 pr.cond active |
| 3 | Liquid density | 428.0 kg/m³ | Partial | Peng–Robinson (site volume) |
| 4 | Level control | floating; slow inventory loop on FF-3 | Partial | Jensen & Skogestad (2007), Optimal operation of simple refrigeration cycles, Part I, Comput. Chem. Eng. 31, 712–721, pp. 714–716 (Rules 1–2, Remark 3, Figs. 2–4) Rule 2 |
| 5 | Equation of state | Peng–Robinson | Confirmed | Pak Risvan 28 Nov (CONTEXT §8); v10 choose("PR") |
| 6 | Seawater range | 3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C) | Partial | thinkstep (2020) p. 51; 6 K cooler approach [ASUMSI] (PLAN §0) |
| 7 | Feed disturbance | ±5 / ±10 % | Not yet | [ASUMSI] disturbance set of the project (PLAN §0, equipment 13) |
| 8 | Steady-state DOF of the drum | 0 (J_unit = 0) | Partial | Jensen & Skogestad (2009), Steady-state operational degrees of freedom with application to refrigeration cycles, Ind. Eng. Chem. Res. 48, 6652–6659 (holdups with no steady-state effect are not steady-state DOF); check in §7 |
| 9 | Normal liquid holdup time | 5 min of liquid inflow | Not yet | [ASUMSI] separator-design practice (Svrcek & Monnery 1993, holdup by service; not checked at source) |
| 10 | Normal liquid volume, vessel D × L | 355.2 m³, 6.71 × 20.12 m | Not yet | [ASUMSI] computed from no. above, L/D 3 |
| 11 | Minimum residence time in any case | 3.0 min | Not yet | [ASUMSI] |
| 12 | Souders–Brown coefficient, horizontal drum | 0.12 m/s (vapour at ≤ 80 % of the limit at the base) | Not yet | [ASUMSI] typical value for horizontal drums with a mesh pad |
| 13 | Static head at the liquid outlet | 2.0 m | Not yet | [ASUMSI] |
| 14 | Level-loop delay θ | 1.5 s | Not yet | [ASUMSI] valve 1.0 s + transmitter 0.5 s |
| 15 | SIMC tight tuning | Kc 14,976.5 mol/s per %, τI 12.0 s | Partial | Skogestad (2003), Simple analytic rules for model reduction and PID controller tuning, J. Process Control 13, 291–309, §3, eqs. (19)–(23) |
| 16 | Averaging tuning (±25 % span for a 10 % step) | Kc 59.91 mol/s per %, τI 3,000.0 s | Partial | Skogestad (2006), Tuning for smooth PID control with acceptable disturbance rejection, Ind. Eng. Chem. Res. 45, 7817–7822 (minimum controller gain |Δu0|/|Δymax|; not opened here); ±25 % [ASUMSI] |
| 17 | Feasibility over the disturbance set | 5/5 cases pass | Partial | v10 cases (equipment/tools/ws2e/runs/cases.json) |
