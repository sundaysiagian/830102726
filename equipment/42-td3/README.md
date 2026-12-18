# Equipment 42 · td3 · PR thermosiphon drum, MP level of the refrigerant precooler (pc-ref)

Thermosiphon drum of the PR at the MP level of the refrigerant precooler pc-ref. PR from the level valve lv3 enters the drum as a two-phase stream; drum liquid runs down to the MP boiling channel of the plate-fin core (v10 section RPC-MP), boils there and returns to the drum as a two-phase stream; vapour leaves the top to the MP vapour header. In v10 the drum and its channel are one cold side (stream map D3): the PR leaves 10 K superheated (Jensen & Skogestad 2006). A real flooded drum sends saturated vapour (Jensen & Skogestad 2007, Fig. 4), so both outlets are given below. The drum has no cost of its own; its level is held by lv3 (equipment 30).

Files: `code/run.py` (runs the steps for this drum), shared code in `equipment/tools/ws2e/` (`cases.py` plant states of the base and the disturbance cases on v10; `drum.py` drum model, holdup, feasibility and control; `readme.py` this page), `results/steps.json` (every number below). Basis: v10 mode I, corrected base (model/v10/results/mode_I_released.json, J* = 18,219.95 USD/h), re-evaluated with the site Peng–Robinson package (equipment/tools/ws2e/runs/cases.json); stream ids from `equipment/00-plant-map/stream_map.json`. Neighbours: lv3 (equipment 30) upstream; pc-ref MP channel; MP vapour header → pr-sd-mp.

## 1. Inputs

| Stream | Name | From / to | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction (%) | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|
| S24 | PR after the level valve lv3 | lv3 | -26.52 | 8.761 | 8,440.1 | 285.6 | 2P | 5.19 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |

Entry state: two-phase, vapour fraction 5.19 % (flash after the level valve). Liquid entering: 8,002.5 mol/s = 0.5760 m³/s.

## 2. Outputs

| Stream | Name | From / to | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction (%) | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|
| S27 | Vapour of the real drum (saturated, y = z) | vapour header | -10.60 | 8.761 | 8,440.1 | 285.6 | V | 100.00 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |
| S27 | Vapour leaving drum + channel in v10 (10 K superheat, header pressure) | vapour header | -1.33 | 8.561 | 8,440.1 | 285.6 | V | 100.00 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |

Drum liquid (circulates to the channel and back, does not leave at steady state): dew-point liquid of z at 8.761 bar a, x = 0.0000 / 0.0000 / 0.4019 / 0.5981, -10.60 °C, ρ_L = 534.3 kg/m³.

Closure (drum + channel as one control volume, the section duty booked to it; VERIFY.md item 2b): mass 0.0e+00 kg/s; components 0.0e+00 mol/s; energy F (h_out − h_in) − Q_section 0.0e+00 MW with Q_section = 119.094 MW (v10). Without the channel duty the drum alone does not close: its inlet is 95–97 % liquid and its outlet all vapour. Of the section duty, 114.268 MW brings the PR to saturated vapour and 4.826 MW is the 10 K superheat of the v10 outlet.

## 3. Model

- Drum + channel (v10): F (h_out − h_in) = Q_section; F_in = V_out at steady state (no liquid leaves).
- Real drum: one equilibrium stage between the drum liquid and the vapour leaving; at steady state everything that enters leaves as vapour, so y = z and T_drum = T_dew(z, P) (Peng–Robinson); the drum liquid is the dew-point liquid x(z, P), here richer in propane (x_C3 0.5981 vs z_C3 0.2686).
- Holdup: dV_L/dt = v_L (L_in − L_boil), L_in = (1 − β) F_valve, L_boil = net vaporisation set by the channel duty: an integrator in the level; the level valve upstream closes the balance.
- Phase checks: vapour out must be free of liquid (Souders–Brown velocity), liquid to the downcomer must not flash at the channel inlet: a static head of 2.0 m [ASUMSI] subcools it by 0.40 K (0.105 bar).
- Thermosiphon circulation rate (channel exit quality) is not modelled: it needs the core geometry, which is not public.

Holdup and vessel [ASUMSI]. Liquid volume of the level span V_N = t_hold × Q_L with t_hold = 5 min of liquid inflow (a common separator-design holdup of a few minutes; separator design guides such as Svrcek & Monnery 1993 tabulate holdup times by service, not checked at source here). Horizontal drum, L/D = 3, diameter the larger of the one that puts V_N below half height and the one that keeps the vapour at 80 % of the Souders–Brown velocity over the half cross-section at the base:

| Quantity | Value |
|---|---|
| Liquid inflow Q_L (m³/s) | 0.5760 |
| Liquid volume of the level span V_N (m³) | 172.8 |
| Diameter from the liquid / from the vapour (m) | 5.27 / 9.15 (sized by the vapour velocity) |
| Vessel D × L (m), volume (m³) | 9.15 × 27.45, 1,804.4 |
| Vapour velocity / Souders–Brown limit (K = 0.12 m/s, horizontal) | 0.550 / 0.688 m/s |
| Time for the full liquid flow to empty the span (s) | 300 |
| Self-regulating outflow time constant 2V/q (s): this volume / model/v10/results/dynamics.json (10 m³) | 600 / 34.7 |

A vapour-sized diameter above about 5 m means parallel drums in a real plant (one per core or core bank); the core arrangement is not public, so the size is given as one equivalent drum. The emulator (model/emulator, WS5) has no liquid holdup states: V_N is the value to use if drum levels are added there; dynamics.json used 10 m³, which gives the 34–96 s time constants stored there.

## 4. Disturbances

Disturbances of the drum: its inlet flow (set by the duty of its channel), the inlet vapour fraction (set by the subcooling of the PR liquid upstream) and the drum pressure (set by the PR compressor through the header).

Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C, feed ±5 / ±10 %), every operating variable of the plant re-optimised (v10, valid = site flash agrees; J* equals the stored case results of model/v10/results/ws6/sens.json and equipment/tools/ws2b/runs/dist.json, see §11):

| Case | J* (USD/h) | P drum (bar a) | T drum (°C) | F (mol/s) | β in (%) | Q_section (MW) | Q_L in (m³/s) |
|---|---|---|---|---|---|---|---|
| nominal | 18,220.0 | 8.761 | -10.60 | 8,440.1 | 5.19 | 119.094 | 0.5760 |
| Tsw9 | 17,640.8 | 8.510 | -11.52 | 7,936.5 | 5.23 | 112.401 | 0.5399 |
| Tsw15 | 18,832.1 | 9.032 | -9.64 | 8,984.4 | 5.14 | 126.273 | 0.6153 |
| feed-5 | 17,035.1 | 9.251 | -8.88 | 8,039.3 | 4.70 | 113.047 | 0.5545 |
| feed+5 | 19,461.7 | 8.302 | -12.29 | 8,846.0 | 5.69 | 125.173 | 0.5974 |
| feed-10 | 15,907.6 | 9.799 | -7.02 | 7,662.2 | 4.24 | 107.254 | 0.5343 |
| feed+10 | 20,833.4 | 8.285 | -12.36 | 9,193.8 | 6.11 | 129.622 | 0.6180 |

## 5. Manipulated variable

The level valve lv3 upstream (equipment 28–31, WS2d) is the only handle on the drum. In steady state its flow is fixed by the channel duty (all liquid that enters boils), so its opening is used by the level loop and is not a steady-state degree of freedom.

## 6. Controlled variables

Level of the drum (% of span) for the holdup; drum pressure and temperature as measurements for the loops around it (the PR level pressures are the CVs of the PR compressor, equipment 13–14).

## 7. Objective

J_unit = 0: the drum has no cost of its own. Its steady state is set by its neighbours, and the holdup does not enter J (v10 has no holdup variable; Jensen & Skogestad 2009: a level with no steady-state effect is not a steady-state DOF). Check: the level model integrated to steady state at two level setpoints (40 % and 60 %) gives outlet flows that differ by 3.3e-10 mol/s and ΔJ = 0. Steady-state DOF count: valve MVs 1 − holdups without steady-state effect 1 = 0.

One caveat for the composition layer: the drum liquid differs from the loop composition (x = 0.0000 / 0.0000 / 0.4019 / 0.5981 vs z = 0.0000 / 0.0000 / 0.7314 / 0.2686), so moving 1 % of the loop charge into this drum shifts the circulating composition by Δz = -0.0000 / -0.0000 / 0.0033 / -0.0033 (largest C2, +0.00333). This is the mechanism of Jensen & Skogestad (2007), Remark 3 (two tanks of different composition), and it is a slow composition handle, not a steady-state DOF of the plant at fixed composition. The loop charge itself is not public.

## 8. Constraints

| Constraint | Value at the base | Limit | Margin |
|---|---|---|---|
| Liquid residence time at normal level | 5.0 min | ≥ 3.0 min [ASUMSI] | 2.0 min |
| Vapour velocity / Souders–Brown limit | 0.800 | ≤ 1 | 0.200 |
| Subcooling of the liquid outlet by the static head | 0.40 K | > 0 | — |
| Level within the span (25–75 % of volume) | 50 % | 0–100 % of span | 50 % of span |

None of these enters the plant optimum: none is a constraint of v10, and none is active at any case of §9.

## 9. Contour: replaced by the feasibility check

The drum has no steady-state DOF (§7), so there is no cost surface to draw. In its place: the feasibility of the drum over the disturbance set (seawater 3 / 6 / 9 °C as Tsw 9 / 12 / 15 °C, feed ±10 %), with the vessel fixed at its base size. 5/5 cases pass.

| Case | P (bar a) | T in (°C) | Phase in | β in (%) | Q_L (m³/s) | Residence time (min) | u / u_max | Head subcooling (K) | Pass |
|---|---|---|---|---|---|---|---|---|---|
| nominal | 8.761 | -26.52 | 2P | 5.19 | 0.5760 | 5.00 | 0.800 | 0.40 | yes |
| Tsw9 | 8.510 | -27.51 | 2P | 5.23 | 0.5399 | 5.33 | 0.761 | 0.41 | yes |
| Tsw15 | 9.032 | -25.48 | 2P | 5.14 | 0.6153 | 4.68 | 0.841 | 0.39 | yes |
| feed-10 | 9.799 | -22.72 | 2P | 4.24 | 0.5343 | 5.39 | 0.693 | 0.36 | yes |
| feed+10 | 8.285 | -28.33 | 2P | 6.11 | 0.6180 | 4.66 | 0.892 | 0.42 | yes |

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

Inlet against the stream map (S24): T -26.520 vs -26.520 °C, P 8.7612 vs 8.7612 bar a, F 8,440.1 vs 8,440.1 mol/s, vapour fraction 5.185 vs 5.185 %.

## 12. Control loop

Level loop. Process seen by the controller: an integrator with delay, level' = k' (q_MV − q_load)(t − θ), k' = 100 v_L / V_span = 4.165e-05 % per s per mol/s of liquid, θ = 1.5 s [ASUMSI] (valve 1.0 s + transmitter 0.5 s). SIMC for an integrating process (Skogestad 2003): Kc = 1/(k'(τc + θ)), τI = 4(τc + θ). Tight: τc = θ. Averaging: the smallest gain that keeps the level within ±25 % of span for a step of 10 % of the liquid flow (Δu0 = 800.2 mol/s): Kc,min = |Δu0|/|Δymax| (Skogestad 2006), τc from it. Both were simulated for that step:

| Tuning | τc (s) | Kc (mol/s per %) | τI (s) | Peak level deviation (% of span) | Time to peak (s) | Peak MV move / Δu0 | Settling to 5 % (s) |
|---|---|---|---|---|---|---|---|
| Tight | 1.5 | 8,002.5 | 12.0 | 0.099 | 4.5 | 1.28 | 30 |
| Averaging | 748.5 | 32.01 | 3,000.0 | 18.41 | 1,498.2 | 1.14 | 8,612.5 |

Choice: **tight** level control through lv3. The level sets the static head that drives the thermosiphon circulation and the wetted height of the boiling channel, so a steady level keeps the channel duty steady. The flow swings are passed upstream to the PR liquid line, where the accumulator (equipment 44) absorbs them (Jensen & Skogestad 2007, Rule 2: the remaining levels must be controlled). Averaging control would let the head drift by up to ±25 % of span and move the duty with it.

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Inlet S24: T, P, F, vapour fraction | -26.52 °C, 8.761 bar a, 8,440.1 mol/s, 5.19 % | Partial | v10 mode I, corrected base (model/v10/results/mode_I_released.json, J* = 18,219.95 USD/h), re-evaluated with the site Peng–Robinson package (equipment/tools/ws2e/runs/cases.json) |
| 2 | Composition N2/C1/C2/C3 | 0.0000 / 0.0000 / 0.7314 / 0.2686 | Partial | Jensen (2003) Table E.1 converted (CONTEXT §9); fixed in v10 |
| 3 | Section duty booked to drum + channel | 119.094 MW | Partial | v10 mode I, corrected base (model/v10/results/mode_I_released.json, J* = 18,219.95 USD/h), re-evaluated with the site Peng–Robinson package (equipment/tools/ws2e/runs/cases.json); VERIFY.md 2b |
| 4 | Drum temperature (dew point of z) | -10.60 °C | Partial | Peng–Robinson; drum gives saturated vapour (Jensen & Skogestad (2007), Optimal operation of simple refrigeration cycles, Part I, Comput. Chem. Eng. 31, 712–721, pp. 714–716 (Rules 1–2, Remark 3, Figs. 2–4)) |
| 5 | v10 outlet superheat | 10.00 K (4.826 MW of the duty) | Partial | Jensen & Skogestad (2006), ESCAPE-16, pp. 1569–1574 (superheat 10 K, cold-side pressure drop 0.2 bar) |
| 6 | Drum liquid composition | 0.0000 / 0.0000 / 0.4019 / 0.5981 | Partial | Peng–Robinson dew-point liquid |
| 7 | Level loop MV | lv3 (P&ID: level control valve) | Confirmed | redrawn P&ID src/pid.js ("Katup level control PR") |
| 8 | Equation of state | Peng–Robinson | Confirmed | Pak Risvan 28 Nov (CONTEXT §8); v10 choose("PR") |
| 9 | Seawater range | 3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C) | Partial | thinkstep (2020) p. 51; 6 K cooler approach [ASUMSI] (PLAN §0) |
| 10 | Feed disturbance | ±5 / ±10 % | Not yet | [ASUMSI] disturbance set of the project (PLAN §0, equipment 13) |
| 11 | Steady-state DOF of the drum | 0 (J_unit = 0) | Partial | Jensen & Skogestad (2009), Steady-state operational degrees of freedom with application to refrigeration cycles, Ind. Eng. Chem. Res. 48, 6652–6659 (holdups with no steady-state effect are not steady-state DOF); check in §7 |
| 12 | Normal liquid holdup time | 5 min of liquid inflow | Not yet | [ASUMSI] separator-design practice (Svrcek & Monnery 1993, holdup by service; not checked at source) |
| 13 | Normal liquid volume, vessel D × L | 172.8 m³, 9.15 × 27.45 m | Not yet | [ASUMSI] computed from no. above, L/D 3 |
| 14 | Minimum residence time in any case | 3.0 min | Not yet | [ASUMSI] |
| 15 | Souders–Brown coefficient, horizontal drum | 0.12 m/s (vapour at ≤ 80 % of the limit at the base) | Not yet | [ASUMSI] typical value for horizontal drums with a mesh pad |
| 16 | Static head at the liquid outlet | 2.0 m | Not yet | [ASUMSI] |
| 17 | Level-loop delay θ | 1.5 s | Not yet | [ASUMSI] valve 1.0 s + transmitter 0.5 s |
| 18 | SIMC tight tuning | Kc 8,002.5 mol/s per %, τI 12.0 s | Partial | Skogestad (2003), Simple analytic rules for model reduction and PID controller tuning, J. Process Control 13, 291–309, §3, eqs. (19)–(23) |
| 19 | Averaging tuning (±25 % span for a 10 % step) | Kc 32.01 mol/s per %, τI 3,000.0 s | Partial | Skogestad (2006), Tuning for smooth PID control with acceptable disturbance rejection, Ind. Eng. Chem. Res. 45, 7817–7822 (minimum controller gain |Δu0|/|Δymax|; not opened here); ±25 % [ASUMSI] |
| 20 | Feasibility over the disturbance set | 5/5 cases pass | Partial | v10 cases (equipment/tools/ws2e/runs/cases.json) |
