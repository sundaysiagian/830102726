# Equipment 47 · pr-sd-mp · PR suction drum, MP (knock-out before the side inlet of pr-k2)

Knock-out drum before pr-k2 side inlet (equipment 14): it stops liquid droplets or slugs from reaching the compressor. At every v10 point the vapour is superheated (v10 holds 10 K at the evaporator outlets, Jensen & Skogestad 2006), so the drum carries no normal liquid. It has no equations in v10; its vapour volume is part of the suction volume whose pressure the compressor holds.

Files: `code/run.py` (runs the steps for this drum), shared code in `equipment/tools/ws2e/` (`cases.py` plant states of the base and the disturbance cases on v10; `drum.py` drum model, holdup, feasibility and control; `readme.py` this page), `results/steps.json` (every number below). Basis: v10 mode I, corrected base (model/v10/results/mode_I_released.json, J* = 18,219.95 USD/h), re-evaluated with the site Peng–Robinson package (equipment/tools/ws2e/runs/cases.json); stream ids from `equipment/00-plant-map/stream_map.json`. Neighbours: MP vapour header (td1 + td3) upstream; pr-k2 side inlet downstream.

## 1. Inputs

| Stream | Name | From / to | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction (%) | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|
| S28 | Vapour to the suction drum | MP vapour header (td1 + td3) | -1.33 | 8.561 | 9,529.4 | 322.4 | V | 100.00 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |

Entry state: vapour, dew point -11.33 °C, superheat 10.00 K; Z = 0.8772, ρ_V = 14.611 kg/m³, volume flow 22.07 m³/s.

## 2. Outputs

| Stream | Name | From / to | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction (%) | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|
| S36 | Dry vapour to the compressor | pr-k2 side inlet (equipment 14) | -1.33 | 8.561 | 9,529.4 | 322.4 | V | 100.00 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |

Liquid drain: 0 mol/s at every case (vapour superheated at the inlet).

Closure: in = out, no drain, no heat exchange: mass, components and energy close identically (state unchanged).

## 3. Model

- In = out; liquid drain L = 0 when the inlet is superheated (checked in every case).
- Pressure dynamics of the vapour volume of this level: dP/dt = Z R T / V_gas (F_in − F_out), V_gas = 42.4 m³ (the emulator's buffer per pressure level, WS5) [ASUMSI], gain 4.676e-04 bar/s per mol/s at the base; the compressor flow rises with P at a fixed speed, so the pressure is self-regulating (first order, §12).
- Carry-over: vapour velocity below the Souders–Brown limit u_max = K √((ρ_L − ρ_V)/ρ_V), ρ_L of the dew-point liquid (535.9 kg/m³).

Vessel [ASUMSI]: vertical knock-out drum sized so that the base vapour velocity is 80 % of the Souders–Brown limit (K = 0.07 m/s): D = 9.17 m, cross-section 65.97 m², u = 0.335 m/s vs u_max = 0.418 m/s, height 3D [ASUMSI]. The pressure dynamics use the emulator's 42.4 m³ for the level; §12 also gives them with this drum's vapour volume added.

## 4. Disturbances

Disturbances: the vapour flow and its superheat from the evaporator, liquid carry-over in an upset.

Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C, feed ±5 / ±10 %), every operating variable of the plant re-optimised (v10, valid = site flash agrees; J* equals the stored case results of model/v10/results/ws6/sens.json and equipment/tools/ws2b/runs/dist.json, see §11):

| Case | J* (USD/h) | P (bar a) | T (°C) | F (mol/s) | Superheat (K) | Q_V (m³/s) |
|---|---|---|---|---|---|---|
| nominal | 18,220.0 | 8.561 | -1.33 | 9,529.4 | 10.00 | 22.07 |
| Tsw9 | 17,640.8 | 8.310 | -2.26 | 9,054.4 | 10.00 | 21.59 |
| Tsw15 | 18,832.1 | 8.832 | -0.35 | 10,043.3 | 10.00 | 22.55 |
| feed-5 | 17,035.1 | 9.051 | 0.43 | 9,038.5 | 10.00 | 19.81 |
| feed+5 | 19,461.7 | 8.102 | -3.05 | 10,026.3 | 10.00 | 24.52 |
| feed-10 | 15,907.6 | 9.599 | 2.31 | 8,570.0 | 10.00 | 17.71 |
| feed+10 | 20,833.4 | 8.085 | -3.12 | 10,413.3 | 10.00 | 25.52 |

## 5. Manipulated variable

None of its own. The suction pressure is moved by the compressor (speed, WS2b); the drain valve is closed in normal operation.

## 6. Controlled variables

Suction pressure (shared with the compressor loop), high liquid level as an alarm and trip, superheat at the inlet as a check.

## 7. Objective

J_unit = 0: the drum has no cost of its own. Its steady state is set by its neighbours, and the holdup does not enter J (v10 has no holdup variable; Jensen & Skogestad 2009: a level with no steady-state effect is not a steady-state DOF). Check: the level model integrated to steady state at two level setpoints (40 % and 60 %) gives outlet flows that differ by 0.0e+00 mol/s and ΔJ = 0. Steady-state DOF count: valve MVs 0 − holdups without steady-state effect 0 = 0.

The vapour has the loop composition, so the drum holdup does not shift the circulating composition either.

## 8. Constraints

| Constraint | Value at the base | Limit | Margin |
|---|---|---|---|
| Superheat at the inlet (no liquid into the compressor) | 10.00 K | > 0 K (v10: ≥ 10 K) | 10.00 K (0 K against the v10 bound) |
| Vapour velocity / Souders–Brown limit | 0.800 | ≤ 1 | 0.200 |
| Liquid level | 0 (dry) | below the high-level trip | — |

The 10 K superheat is a v10 constraint (Jensen & Skogestad 2006) and is active at the evaporator outlet upstream; the drum itself adds no constraint to the plant optimum.

## 9. Contour: replaced by the feasibility check

The drum has no steady-state DOF (§7), so there is no cost surface to draw. In its place: the feasibility of the drum over the disturbance set (seawater 3 / 6 / 9 °C as Tsw 9 / 12 / 15 °C, feed ±10 %), with the vessel fixed at its base size. 5/5 cases pass.

| Case | P (bar a) | T (°C) | Superheat (K) | u / u_max | Dry | Pass |
|---|---|---|---|---|---|---|
| nominal | 8.561 | -1.33 | 10.00 | 0.800 | yes | yes |
| Tsw9 | 8.310 | -2.26 | 10.00 | 0.770 | yes | yes |
| Tsw15 | 8.832 | -0.35 | 10.00 | 0.832 | yes | yes |
| feed-10 | 9.599 | 2.31 | 10.00 | 0.686 | yes | yes |
| feed+10 | 8.085 | -3.12 | 10.00 | 0.895 | yes | yes |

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

Inlet against the stream map (S28): T -1.332 vs -1.332 °C, P 8.5612 vs 8.5612 bar a, F 9,529.4 vs 9,529.4 mol/s, vapour fraction 100.000 vs 100.000 %.

## 12. Control loop

Pressure loop (shared with the compressor, WS2b). Process: P' = k' (F_in − F_comp(t − θ)), k' = Z R T / V_gas = 4.676e-04 bar/s per mol/s (V_gas 42.4 m³, the emulator's buffer of this level). At a fixed speed the compressor draws a fixed suction volume [ASUMSI], so its molar flow rises with P: the pressure is self-regulating, first order with τ = V_gas/Q_V = 1.92 s and gain K = P0/F0 = 8.984e-04 bar per mol/s; a 10 % flow step (952.9 mol/s) moves P by 0.856 bar without control. With the drum's own vapour volume added (vessel of §3) τ is 84.1 s. θ = 1.5 s [ASUMSI] (drive 1.0 s + transmitter 0.5 s). SIMC (Skogestad 2003): Kc = τ/(K(τc + θ)), τI = min(τ, 4(τc + θ)); tight τc = θ, smooth τc = 5θ [ASUMSI]. Simulated for the 10 % flow step:

| Tuning | τc (s) | Kc (mol/s per bar) | τI (s) | Peak pressure deviation (bar) | Time to peak (s) | Peak MV move / Δu0 |
|---|---|---|---|---|---|---|
| Tight | 1.5 | 712.9 | 1.92 | 0.5612 | 2.5 | 1.04 |
| Smooth | 7.5 | 237.6 | 1.92 | 0.6474 | 3.7 | 1.00 |
| Tight, drum volume added | 1.5 | 31,210.4 | 12.00 | 0.0291 | 4.5 | 1.24 |

With the emulator's volume alone the suction volume is small against the flow (τ of a few seconds): the drive delay limits the loop and a flow upset shows in the pressure within seconds, with peaks above the 0.2 bar low-side noise of the SOC study. A knock-out drum of the size in §3 adds most of the vapour volume of the level and cuts the peak by an order of magnitude; the emulator's 42.4 m³ is therefore a fast (conservative) reading of the suction dynamics. The setpoint of the suction pressure is chosen in the compressor work (equipment 13–17); this drum adds the vapour volume and the liquid trip. The level has no loop: a high level alarm and a high-high trip of the compressor, with a manual drain.

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Inlet: T, P, F | -1.33 °C, 8.561 bar a, 9,529.4 mol/s | Partial | v10 mode I, corrected base (model/v10/results/mode_I_released.json, J* = 18,219.95 USD/h), re-evaluated with the site Peng–Robinson package (equipment/tools/ws2e/runs/cases.json) |
| 2 | Superheat at the inlet | 10.00 K | Partial | Jensen & Skogestad (2006), ESCAPE-16, pp. 1569–1574 (superheat 10 K, cold-side pressure drop 0.2 bar) (v10 bound 10 K) |
| 3 | Composition N2/C1/C2/C3 | 0.0000 / 0.0000 / 0.7314 / 0.2686 | Partial | CONTEXT §9; fixed in v10 |
| 4 | Vessel diameter | 9.17 m (80 % of the Souders–Brown limit at the base) | Not yet | [ASUMSI] K = 0.07 m/s |
| 5 | Vapour volume of the level | 42.4 m³ | Not yet | context/model-1812/WS5.md: emulator vapour buffer 42.4 m³ per pressure level (3 m × 6 m) [ASUMSI]; liquid holdups are not emulator states |
| 6 | Pressure-loop delay θ | 1.5 s | Not yet | [ASUMSI] as equipment 13, no. 19 |
| 7 | Pressure dynamics | first order, τ 1.92 s, K 8.984e-04 bar per mol/s | Not yet | [ASUMSI] fixed suction volume flow at fixed speed; V_gas from WS5 |
| 8 | SIMC tight tuning | Kc 712.9 mol/s per bar, τI 1.92 s | Partial | Skogestad (2003), Simple analytic rules for model reduction and PID controller tuning, J. Process Control 13, 291–309, §3, eqs. (19)–(23) |
| 9 | Feasibility over the disturbance set | 5/5 cases dry with superheat ≥ 10 K | Partial | v10 cases |
| 10 | Equation of state | Peng–Robinson | Confirmed | Pak Risvan 28 Nov (CONTEXT §8); v10 choose("PR") |
| 11 | Seawater range | 3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C) | Partial | thinkstep (2020) p. 51; 6 K cooler approach [ASUMSI] (PLAN §0) |
| 12 | Feed disturbance | ±5 / ±10 % | Not yet | [ASUMSI] disturbance set of the project (PLAN §0, equipment 13) |
| 13 | Steady-state DOF of the drum | 0 (J_unit = 0) | Partial | Jensen & Skogestad (2009), Steady-state operational degrees of freedom with application to refrigeration cycles, Ind. Eng. Chem. Res. 48, 6652–6659 (holdups with no steady-state effect are not steady-state DOF); check in §7 |
