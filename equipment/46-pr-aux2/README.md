# Equipment 46 · pr-aux2 · PR flash drum with side exchanger 2 (working reading: PR chiller for Systems 26/27, LP level)

Flash drum with a side exchanger on the PR liquid side of the redrawn P&ID. Its function is not public. Working reading [ASUMSI] (context/model-1812/WS6.md §2, reading R2): a PR chiller for users outside System 25 (Systems 26/27, the line drawn "refrigeran ke heat exchanger 26-/27-"): subcooled PR liquid is let down to the LP pressure, boils in the side exchanger as a thermosiphon and returns to the LP vapour header. Its flow is the PR that leaves the precoolers at the LP level in the Statoil data (Jensen 2003, Table E.5, through WS6). It is not in v10: the load is an offset on J outside the System 25 boundary (WS6: +3.96 MW shaft, +517 USD/h for both drums at the base).

Files: `code/run.py` (runs the steps for this drum), shared code in `equipment/tools/ws2e/` (`cases.py` plant states of the base and the disturbance cases on v10; `drum.py` drum model, holdup, feasibility and control; `readme.py` this page), `results/steps.json` (every number below). Basis: v10 mode I, corrected base (model/v10/results/mode_I_released.json, J* = 18,219.95 USD/h), re-evaluated with the site Peng–Robinson package (equipment/tools/ws2e/runs/cases.json); stream ids from `equipment/00-plant-map/stream_map.json`. Neighbours: PR liquid from the accumulator line; side exchanger (user outside System 25); vapour → LP header.

## 1. Inputs

| Stream | Name | From / to | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction (%) | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|
| — | PR liquid (subcooled) to the drum valve | PR liquid line | -52.33 | 22.479 | 375.5 | 12.7 | L | 0.00 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |
| — | PR after the drum valve | valve | -57.50 | 3.109 | 375.5 | 12.7 | 2P | 3.39 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |

The liquid arrives subcooled (-52.33 °C at 22.479 bar a, phase L); after the drum valve it is two-phase with vapour fraction 3.39 %. Flow 375.5 mol/s held at the Table E.5 value in every case.

## 2. Outputs

| Stream | Name | From / to | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction (%) | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|
| — | Vapour of the real drum (saturated, y = z) | vapour header | -39.59 | 3.109 | 375.5 | 12.7 | V | 100.00 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |
| — | Vapour leaving drum + channel in v10 (10 K superheat, header pressure) | vapour header | -31.22 | 2.909 | 375.5 | 12.7 | V | 100.00 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |

Drum liquid (circulates to the channel and back, does not leave at steady state): dew-point liquid of z at 3.109 bar a, x = 0.0000 / 0.0000 / 0.3140 / 0.6860, -39.59 °C, ρ_L = 591.7 kg/m³.

Closure (drum + channel as one control volume, the section duty booked to it; VERIFY.md item 2b): mass 0.0e+00 kg/s; components 0.0e+00 mol/s; energy F (h_out − h_in) − Q_section 0.0e+00 MW with Q_section = 5.954 MW (side duty, reading R2). Without the channel duty the drum alone does not close: its inlet is 95–97 % liquid and its outlet all vapour. Of the section duty, 5.781 MW brings the PR to saturated vapour and 0.172 MW is the 10 K superheat of the v10 outlet.

## 3. Model

- Drum + channel (v10): F (h_out − h_in) = Q_section; F_in = V_out at steady state (no liquid leaves).
- Real drum: one equilibrium stage between the drum liquid and the vapour leaving; at steady state everything that enters leaves as vapour, so y = z and T_drum = T_dew(z, P) (Peng–Robinson); the drum liquid is the dew-point liquid x(z, P), here richer in propane (x_C3 0.6860 vs z_C3 0.2686).
- Holdup: dV_L/dt = v_L (L_in − L_boil), L_in = (1 − β) F_valve, L_boil = net vaporisation set by the channel duty: an integrator in the level; the level valve upstream closes the balance.
- Phase checks: vapour out must be free of liquid (Souders–Brown velocity), liquid to the downcomer must not flash at the channel inlet: a static head of 2.0 m [ASUMSI] subcools it by 1.02 K (0.116 bar).
- Thermosiphon circulation rate (channel exit quality) is not modelled: it needs the core geometry, which is not public.

Holdup and vessel [ASUMSI]. Liquid volume of the level span V_N = t_hold × Q_L with t_hold = 5 min of liquid inflow (a common separator-design holdup of a few minutes; separator design guides such as Svrcek & Monnery 1993 tabulate holdup times by service, not checked at source here). Horizontal drum, L/D = 3, diameter the larger of the one that puts V_N below half height and the one that keeps the vapour at 80 % of the Souders–Brown velocity over the half cross-section at the base:

| Quantity | Value |
|---|---|
| Liquid inflow Q_L (m³/s) | 0.0243 |
| Liquid volume of the level span V_N (m³) | 7.3 |
| Diameter from the liquid / from the vapour (m) | 1.84 / 2.41 (sized by the vapour velocity) |
| Vessel D × L (m), volume (m³) | 2.41 × 7.22, 32.8 |
| Vapour velocity / Souders–Brown limit (K = 0.12 m/s, horizontal) | 0.966 / 1.207 m/s |
| Time for the full liquid flow to empty the span (s) | 300 |
| Self-regulating outflow time constant 2V/q (s): this volume / model/v10/results/dynamics.json (10 m³) | 600 / 822.0 |

A vapour-sized diameter above about 5 m means parallel drums in a real plant (one per core or core bank); the core arrangement is not public, so the size is given as one equivalent drum. The emulator (model/emulator, WS5) has no liquid holdup states: V_N is the value to use if drum levels are added there; dynamics.json used 10 m³, which gives the 34–96 s time constants stored there.

## 4. Disturbances

Disturbances: the load of the users outside System 25 (held at the Table E.5 flow here), the PR liquid temperature and the level pressure (set by the PR loop).

Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C, feed ±5 / ±10 %), every operating variable of the plant re-optimised (v10, valid = site flash agrees; J* equals the stored case results of model/v10/results/ws6/sens.json and equipment/tools/ws2b/runs/dist.json, see §11):

| Case | J* (USD/h) | P drum (bar a) | T drum (°C) | T liquid in (°C) | β in (%) | Side duty (MW) |
|---|---|---|---|---|---|---|
| nominal | 18,220.0 | 3.109 | -39.59 | -52.33 | 3.39 | 5.781 |
| Tsw9 | 17,640.8 | 3.142 | -39.32 | -52.08 | 3.35 | 5.779 |
| Tsw15 | 18,832.1 | 3.073 | -39.87 | -52.59 | 3.43 | 5.783 |
| feed-5 | 17,035.1 | 3.366 | -37.60 | -50.97 | 2.99 | 5.768 |
| feed+5 | 19,461.7 | 2.879 | -41.46 | -53.53 | 3.79 | 5.791 |
| feed-10 | 15,907.6 | 3.623 | -35.74 | -49.68 | 2.62 | 5.754 |
| feed+10 | 20,833.4 | 2.909 | -41.21 | -52.89 | 4.01 | 5.775 |

## 5. Manipulated variable

The drum valve on its PR liquid feed (not drawn as a separate position on the redrawn P&ID; [ASUMSI] as for td1–td4). In steady state its flow equals the side load, so it is used by the level loop only.

## 6. Controlled variables

Level of the drum (% of span) for the holdup; drum pressure and temperature as measurements for the loops around it (the PR level pressures are the CVs of the PR compressor, equipment 13–14).

## 7. Objective

J_unit = 0: the drum has no cost of its own. Its steady state is set by its neighbours, and the holdup does not enter J (v10 has no holdup variable; Jensen & Skogestad 2009: a level with no steady-state effect is not a steady-state DOF). Check: the level model integrated to steady state at two level setpoints (40 % and 60 %) gives outlet flows that differ by 1.5e-11 mol/s and ΔJ = 0. Steady-state DOF count: valve MVs 1 − holdups without steady-state effect 1 = 0.

One caveat for the composition layer: the drum liquid differs from the loop composition (x = 0.0000 / 0.0000 / 0.3140 / 0.6860 vs z = 0.0000 / 0.0000 / 0.7314 / 0.2686), so moving 1 % of the loop charge into this drum shifts the circulating composition by Δz = -0.0000 / -0.0000 / 0.0042 / -0.0042 (largest C3, -0.00422). This is the mechanism of Jensen & Skogestad (2007), Remark 3 (two tanks of different composition), and it is a slow composition handle, not a steady-state DOF of the plant at fixed composition. The loop charge itself is not public.

## 8. Constraints

| Constraint | Value at the base | Limit | Margin |
|---|---|---|---|
| Liquid residence time at normal level | 5.0 min | ≥ 3.0 min [ASUMSI] | 2.0 min |
| Vapour velocity / Souders–Brown limit | 0.800 | ≤ 1 | 0.200 |
| Subcooling of the liquid outlet by the static head | 1.02 K | > 0 | — |
| Level within the span (25–75 % of volume) | 50 % | 0–100 % of span | 50 % of span |

None of these enters the plant optimum: none is a constraint of v10, and none is active at any case of §9.

## 9. Contour: replaced by the feasibility check

The drum has no steady-state DOF (§7), so there is no cost surface to draw. In its place: the feasibility of the drum over the disturbance set (seawater 3 / 6 / 9 °C as Tsw 9 / 12 / 15 °C, feed ±10 %), with the vessel fixed at its base size. 5/5 cases pass.

| Case | P (bar a) | T in (°C) | Phase in | β in (%) | Q_L (m³/s) | Residence time (min) | u / u_max | Head subcooling (K) | Pass |
|---|---|---|---|---|---|---|---|---|---|
| nominal | 3.109 | -57.50 | 2P | 3.39 | 0.0243 | 5.00 | 0.800 | 1.02 | yes |
| Tsw9 | 3.142 | -57.22 | 2P | 3.35 | 0.0244 | 5.00 | 0.796 | 1.01 | yes |
| Tsw15 | 3.073 | -57.79 | 2P | 3.43 | 0.0243 | 5.01 | 0.804 | 1.03 | yes |
| feed-10 | 3.623 | -53.51 | 2P | 2.62 | 0.0247 | 4.92 | 0.749 | 0.90 | yes |
| feed+10 | 2.909 | -59.15 | 2P | 4.01 | 0.0241 | 5.05 | 0.823 | 1.08 | yes |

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

## 12. Control loop

Level loop. Process seen by the controller: an integrator with delay, level' = k' (q_MV − q_load)(t − θ), k' = 100 v_L / V_span = 9.189e-04 % per s per mol/s of liquid, θ = 1.5 s [ASUMSI] (valve 1.0 s + transmitter 0.5 s). SIMC for an integrating process (Skogestad 2003): Kc = 1/(k'(τc + θ)), τI = 4(τc + θ). Tight: τc = θ. Averaging: the smallest gain that keeps the level within ±25 % of span for a step of 10 % of the liquid flow (Δu0 = 36.3 mol/s): Kc,min = |Δu0|/|Δymax| (Skogestad 2006), τc from it. Both were simulated for that step:

| Tuning | τc (s) | Kc (mol/s per %) | τI (s) | Peak level deviation (% of span) | Time to peak (s) | Peak MV move / Δu0 | Settling to 5 % (s) |
|---|---|---|---|---|---|---|---|
| Tight | 1.5 | 362.75 | 12.0 | 0.099 | 4.5 | 1.28 | 30 |
| Averaging | 748.5 | 1.45 | 3,000.0 | 18.41 | 1,498.2 | 1.14 | 8,612.5 |

Choice: **tight**, as for the thermosiphon drums td1–td4 (same equipment type under reading R2).

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Function | PR chiller for Systems 26/27 (reading R2) | Not yet | [ASUMSI] context/model-1812/WS6.md §2 and model/v10/results/ws6/praux.json |
| 2 | Flow | 375.5 mol/s | Partial | Jensen (2003), NTNU MSc thesis, Table E.5 (Statoil stream data) via context/model-1812/WS6.md §2 and model/v10/results/ws6/praux.json |
| 3 | Drum pressure, temperature | 3.109 bar a, -39.59 °C | Not yet | [ASUMSI] level pressure of v10 LP |
| 4 | Side duty (to saturated vapour) | 5.781 MW | Not yet | computed under R2 |
| 5 | Cost of the load (both drums) | +3.96 MW shaft, +517 USD/h (offset on J) | Partial | context/model-1812/WS6.md §2 and model/v10/results/ws6/praux.json |
| 6 | Equation of state | Peng–Robinson | Confirmed | Pak Risvan 28 Nov (CONTEXT §8); v10 choose("PR") |
| 7 | Seawater range | 3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C) | Partial | thinkstep (2020) p. 51; 6 K cooler approach [ASUMSI] (PLAN §0) |
| 8 | Feed disturbance | ±5 / ±10 % | Not yet | [ASUMSI] disturbance set of the project (PLAN §0, equipment 13) |
| 9 | Steady-state DOF of the drum | 0 (J_unit = 0) | Partial | Jensen & Skogestad (2009), Steady-state operational degrees of freedom with application to refrigeration cycles, Ind. Eng. Chem. Res. 48, 6652–6659 (holdups with no steady-state effect are not steady-state DOF); check in §7 |
| 10 | Normal liquid holdup time | 5 min of liquid inflow | Not yet | [ASUMSI] separator-design practice (Svrcek & Monnery 1993, holdup by service; not checked at source) |
| 11 | Normal liquid volume, vessel D × L | 7.3 m³, 2.41 × 7.22 m | Not yet | [ASUMSI] computed from no. above, L/D 3 |
| 12 | Minimum residence time in any case | 3.0 min | Not yet | [ASUMSI] |
| 13 | Souders–Brown coefficient, horizontal drum | 0.12 m/s (vapour at ≤ 80 % of the limit at the base) | Not yet | [ASUMSI] typical value for horizontal drums with a mesh pad |
| 14 | Static head at the liquid outlet | 2.0 m | Not yet | [ASUMSI] |
| 15 | Level-loop delay θ | 1.5 s | Not yet | [ASUMSI] valve 1.0 s + transmitter 0.5 s |
| 16 | SIMC tight tuning | Kc 362.75 mol/s per %, τI 12.0 s | Partial | Skogestad (2003), Simple analytic rules for model reduction and PID controller tuning, J. Process Control 13, 291–309, §3, eqs. (19)–(23) |
| 17 | Averaging tuning (±25 % span for a 10 % step) | Kc 1.45 mol/s per %, τI 3,000.0 s | Partial | Skogestad (2006), Tuning for smooth PID control with acceptable disturbance rejection, Ind. Eng. Chem. Res. 45, 7817–7822 (minimum controller gain |Δu0|/|Δymax|; not opened here); ±25 % [ASUMSI] |
| 18 | Feasibility over the disturbance set | 5/5 cases pass | Partial | v10 cases (equipment/tools/ws2e/runs/cases.json) |
