# Equipment 31 · lv4 · PR level valve, LP, refrigerant precooler (drum td4)

Level-control valve of the thermosiphon drum td4 of the refrigerant precooler core (pc-ref, section RPC-LP). It lets the PR liquid down from the condenser pressure (after the liquid subcooling in pc-ref) to the LP evaporation pressure, so it is also a JT valve: part of the liquid flashes and the two-phase PR enters td4, whose liquid boils in the core and leaves as LP vapour to the PR compressor (pr-k1 via pr-sd-lp). v10 has one valve per PR level (valve `pr2`, flow F.pr2); the flow is split between the NG core and the refrigerant core by duty: the branch variable F.NGPC-LP = Q(NGPC-LP) / Δh_cold, and both cores have the same cold-side states (same valve outlet, same superheated exit), so the flow ratio equals the duty ratio. This unit carries F.pr2 − F.NGPC-LP; its twin at the same pressure level is lv2.

Files: `code/run.py` (runs the steps for this unit), shared code in `equipment/tools/ws2d/` (`valves.py` valve and expander model, `v10runs.py` plant runs on model v10, `steps.py` the twelve steps, `notes.py` and `readme.py` this page), `results/steps.json` (every number below), `results/fig_step9.png` (steps 9–11). Plant runs: `equipment/tools/ws2d/runs/*.json`. Basis: model v10 mode I, corrected base (`model/v10/results/mode_I_released.json`, J* = 18,219.95 USD/h, W = 139.519 MW), Peng–Robinson, stream map `equipment/00-plant-map/stream_map.json`.

## Results in one paragraph

4,193.2 mol/s of PR liquid, subcooled by 62.4 K, let down from 22.479 to 3.109 bar a: -57.50 °C, vapour fraction 0.0339, choked (flashing) flow. Sized at 60 % opening (Kv 821 m³/h), the valve stays at 56.4–63.5 % over seawater 3–9 °C and feed ±10 %. Its own DOF (the flow) costs ΔJ ≈ 1.54e-04·ΔF² USD/h when held off the plant optimum (v10 re-optimised; +0.60 USD/h at +1.5 %); the unit optimum by IPOPT is 4,193.0 mol/s against x* = 4,193.2 mol/s, confirmed by a grid and four starts. Best single CV of this valve: F.pr2 (worst loss 111.63 USD/h with noise). Regulatory loop: opening → level of td4 (SIMC).

## 1. Inputs

| Stream | Name | From | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|---|
| S21 | PR cair ke katup lv4 | titik bagi LP | lv4 | -52.33 | 22.479 | 4,193.2 | 141.9 | L | 0.0000 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |

Inlet state at the valve (v10 mode I): -52.33 °C, 22.479 bar a. Phase check: L (site flash); bubble point at the inlet pressure 10.02 °C, so the liquid is subcooled by **62.35 K**; bubble pressure at the inlet temperature 3.811 bar a. No vapour enters the valve. Liquid density 571.4 kg/m³ (PR).

## 2. Outputs

| Stream | Name | From | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|---|
| S25 | PR setelah lv4 ke drum td4 | lv4 | td4 | -57.50 | 3.109 | 4,193.2 | 141.9 | 2P | 0.0339 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |

Isenthalpic flash at 3.109 bar a (unit model): -57.50 °C, vapour fraction 0.0339 (v10: -57.50 °C). Closure on the stream map: mass 0.0e+00 kg/s, energy -0.141 kW. Superheat of the vapour leaving the evaporator this valve feeds: 10.00 K (limit 10 K, active).

## 3. Model

Isenthalpic let-down, h(T₂, P₂, z) = h(T₁, P₁, z), the phase split at P₂ from the PR flash (as v10 `valve` row `pr2.valve`). Flow through the valve (unit model, `valves.py`): Q = Kv·f(x)·√(ΔP_eff/(ρ/ρ_w)), ΔP_eff = min(P₁ − P₂, FL²(P₁ − FF·Pv)), FF = 0.96 − 0.28·√(Pv/Pc); f(x) = R^(x−1). Drum: the thermosiphon drum holds the liquid that feeds the core; at steady state the valve liquid equals the boil-off (vapour fraction of the valve outlet goes straight to the vapour outlet).

| Quantity | Value | Source |
|---|---|---|
| Volume flow at the inlet | 893.9 m³/h | v10 flow, PR density |
| ΔP across the valve | 19.370 bar | v10 mode I |
| Choked ΔP, FL²(P₁ − FF·Pv) | 15.491 bar (FF 0.880) | IEC 60534-2-1 form; FL 0.90 [ASUMSI] |
| Flow regime | choked (flashing) | ΔP > choked ΔP |
| Kv at 60 % opening [ASUMSI] | 821.4 m³/h (Cv 949.5 US gpm) | sized here |
| Characteristic | equal percentage, R = 50 [ASUMSI] | textbook default for JT/level service |
| Flow at 10 % / 90 % opening (same inlet) | 593.0 / 13,559.2 mol/s | f(x) = R^(x−1) |

## 4. Disturbances

Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C, warm-case start rule; feed ±5 / ±10 %), every operating variable of the plant re-optimised (v10, valid = site flash agrees):

| Case | J* (USD/h) | F (mol/s) | T₁ (°C) | P₁ (bar a) | P₂ (bar a) | Subcooling (K) | Opening (%) | T₂ (°C) | Vapour out | Superheat downstream (K) |
|---|---|---|---|---|---|---|---|---|---|---|
| nominal (sw 6 °C) | 18,220.0 | 4,193.2 | -52.33 | 22.479 | 3.109 | 62.4 | 60.0 | -57.50 | 0.0339 | 10.00 |
| seawater 3 °C | 17,640.8 | 4,097.0 | -52.08 | 20.974 | 3.142 | 59.0 | 60.5 | -57.22 | 0.0335 | 10.00 |
| seawater 9 °C | 18,832.1 | 4,298.0 | -52.59 | 24.051 | 3.073 | 65.7 | 59.6 | -57.79 | 0.0343 | 10.00 |
| feed −5 % | 17,035.1 | 3,922.8 | -50.97 | 22.479 | 3.366 | 61.0 | 58.5 | -55.44 | 0.0299 | 10.00 |
| feed +5 % | 19,461.7 | 4,463.6 | -53.53 | 22.479 | 2.879 | 63.6 | 61.5 | -59.43 | 0.0379 | 10.00 |
| feed −10 % | 15,907.4 | 3,591.3 | -49.67 | 22.479 | 3.624 | 59.7 | 56.4 | -53.50 | 0.0262 | 10.00 |
| feed +10 % | 20,833.4 | 4,823.5 | -52.89 | 22.479 | 2.909 | 62.9 | 63.5 | -59.15 | 0.0401 | 10.00 |

| Local disturbance (opening held at 60 %) | ΔF (%) | Vapour out | T₂ (°C) | Choked |
|---|---|---|---|---|
| P1+1bar | 2.60 | 0.0340 | -57.49 | yes |
| P1-1bar | -2.67 | 0.0337 | -57.50 | yes |
| T1+1K | -0.45 | 0.0396 | -57.45 | yes |
| T1-1K | 0.44 | 0.0282 | -57.54 | yes |
| P2+0.2bar | 0.00 | 0.0247 | -55.93 | yes |
| P2-0.2bar | 0.00 | 0.0433 | -59.13 | yes |

The branch flow moves from 4,097 mol/s (seawater 3 °C) to 4,298 mol/s (seawater 9 °C) and from 3,591 to 4,823 mol/s over feed ±10 %; the opening follows. The inlet stays subcooled by at least 59.0 K in every case, and the outlet is two-phase. At fixed opening a higher upstream pressure passes more flow (choked flow follows P₁ − FF·Pv); a warmer inlet passes less (Pv rises) and flashes more; the back pressure P₂ does not move the flow while the valve is choked.

## 5. Manipulated variable

Opening x of lv4 (equivalently its flow, through the characteristic). Equal-percentage gain: d ln F / dx = ln R = 3.91, so +1 % opening passes +3.9 % flow at fixed inlet state. In v10 the MV is the branch flow; the two valves of one pressure level (lv4 and lv2) together set F.pr2, and their split sets the NG precooler outlet temperature Tng1 (MP) or Tng2 (LP).

## 6. Controlled variables

Candidates: level of td4 (regulatory, no steady-state cost of its own); the superheat of the LP vapour at the PR compressor suction (pr2.superheat, active at 10 K in mode I: shadow price 7.59 USD/h per K, base.json shadow); the branch flow; the branch flow as a ratio to the feed.

## 7. Objective

A valve does no work and has no cost of its own: J_unit(F) is the interface cost of its flow, read from v10 by holding the flow at x* + kδ (δ = 0.5 % of x*) and re-optimising every other operating variable of the plant (as `optim/mfc/lossmap.py`).

Price of the unit's flow `D:F.pr2|F.NGPC-LP` (x* = 4,193.2 mol/s, step δ = 20.97 mol/s, points k = −3 … 3, 7 valid): left branch ΔJ = 1.577e-04·e² + 7.118e-05·e, right branch 1.509e-04·e² + 6.988e-05·e (e = F − x*, USD/h, rms 0.0002 / 0.0002 USD/h).

| k | F (mol/s) | J (USD/h) | J − J* (USD/h) | Solve path |
|---|---|---|---|---|
| -3 | 4,130.3 | 18,220.572 | 0.619 | fast |
| -2 | 4,151.3 | 18,220.226 | 0.274 | fast |
| -1 | 4,172.2 | 18,220.020 | 0.068 | fast |
| 0 | 4,193.2 | 18,219.952 | 0.000 | base |
| 1 | 4,214.2 | 18,220.020 | 0.067 | fast |
| 2 | 4,235.1 | 18,220.221 | 0.269 | fast |
| 3 | 4,256.1 | 18,220.553 | 0.601 | fast |

Wide sweep (the flow held at x*(1 ± 2 … 35 %), outward from the optimum with warm starts): valid from -5 % to 5 %; -10 % (Solve_Succeeded), 10 % (Solve_Succeeded) not valid (end of the feasible range found).

| Flow / x* − 1 | F (mol/s) | Valid | J − J* (USD/h) | Opening (%) | Limits that change |
|---|---|---|---|---|---|
| -10 % | 3,773.9 | no | — | — | — |
| -5 % | 3,983.5 | yes | 7.13 | 58.7 | — |
| -2 % | 4,109.3 | yes | 1.11 | 59.5 | — |
| 0 % | 4,193.2 | yes | 0.00 | 60.0 | −LCHX.UA+, −NGPC-LP.UA+, −NGPC-MP.UA+, −SCHX.UA+, −Tng4+, −lr.motor+, −lr.superheat-, −pr.cond-, −pr1.superheat-, −pr2.superheat-, −sr.Ph+, −sr.superheat- |
| 2 % | 4,277.1 | yes | 1.06 | 60.5 | — |
| 5 % | 4,402.8 | yes | 8.69 | 61.2 | — |
| 10 % | 4,612.5 | no | — | — | — |

## 8. Constraints

Opening 10–90 % [ASUMSI] (flow 593–13,559 mol/s at the mode I inlet state); liquid at the inlet (subcooling > 0, 62.4 K at mode I); two-phase outlet; superheat ≥ 10 K at the exit of the core it feeds (held in every v10 point); P₁ > P₂. The superheat limit is active in mode I and in every disturbance case; the opening limits are far from the operating range.

## 9. Contour and cost curve

![steps 9-11](results/fig_step9.png)

Left: plant cost of holding this valve's flow (v10 points, re-optimised, every limit held) with the piecewise-quadratic interface price and the IPOPT optimum; the valid v10 range bounds the unit problem. Right: the valve characteristic with the 10 / 90 % opening lines and the plant optima of the disturbance cases.

## 10. Optimum (IPOPT)

Unit problem: min over the unit's flow of the interface price (step 7), bounded by the valid v10 range [4,130.3, 4,256.1] mol/s and the opening limits 10–90 %. IPOPT: F* = **4,192.96 mol/s** (plant x* = 4,193.19), ΔJ = -8.03e-06 USD/h, opening 60.0 %.

## 11. Verification

| Grid best F (mol/s) | Grid step | IPOPT − grid | Starts converged | Spread of the optima |
|---|---|---|---|---|
| 4,192.94 | 0.063 | 0.026 | 4/4 | 2.8e-09 |

## 12. Self-optimising control

Each candidate CV is held at its setpoint (a superheat at the limit + 1 K back-off), shifted by its measurement error (benchmark noise as in Verheyleweghen & Jäschke: flow 1 %, temperature 1 K, low-side pressure 0.2 bar, high-side pressure 1 bar; a flow ratio carries √2 % (two flow transmitters); no candidate here is a low-side pressure), while every other operating variable of the plant is re-optimised, for the nominal case and four disturbances (seawater 3 and 9 °C, feed ±10 %); loss = J − J*(d). Every point is checked with the site flash.

| CV | Setpoint | Noise | Valid points | Worst loss, no noise (USD/h) | Worst loss with noise (USD/h) | Worst per case: nominal / sw 3 °C / sw 9 °C / feed −10 % / feed +10 % | Mean (USD/h) | Not valid |
|---|---|---|---|---|---|---|---|---|
| F.pr2 | 5,447.049 | 54.470 | 15/15 | 96.75 | 111.63 | 0.4 / 4.2 / 5.1 / 102.4 / 111.6 | 38.57 | — |
| R:F.pr2 | 0.527 | 0.007 | 12/15 | 7.84 | 14.94 | 0.7 / 5.2 / 6.3 / — / 14.9 | 3.73 | feed-10 +0, feed-10 +0.007459, feed-10 -0.007459 |
| D:F.pr2|F.NGPC-LP | 4,193.187 | 41.932 | 9/15 | 89.93 | 103.58 | 0.3 / — / 3.5 / — / 103.6 | 30.83 | Tsw9 +0, Tsw9 +41.93, Tsw9 -41.93, feed-10 +0 … |

Ranked by worst loss over candidates that are valid in every point: **F.pr2** 111.63 USD/h (no noise 96.75). Candidates with points that are not valid (the hold is infeasible there, or IPOPT found no verified optimum): D:F.pr2|F.NGPC-LP (9/15), R:F.pr2 (12/15). The superheat at the limit is the active constraint of this pressure level: held at 11 K (back-off for 1 K noise) it costs about 7.59 USD/h per K, the shadow price. The plant-level CV set for the four free directions is chosen together (WS4).

**Control loops and tuning** (SIMC τ_c = θ against Ziegler–Nichols; `equipment/tools/tuning.py` for the FOPTD loops):

| Loop | Model | SIMC K_c / τ_I (s) | SIMC M_s | ZN K_c / τ_I (s) | ZN M_s |
|---|---|---|---|---|---|
| Level td4: opening → level (integrating) | k′ = 1.166e-03 m/s per %, θ = 3.0 s | 142.9 %/m / 24.0 | 1.70 | 202.1 %/m / 10.0 | 2.83 |
| Level td4, averaging (SIMC τ_c = 120 s) | same | 7.0 %/m / 492.0 | 1.02 | — | — |
| Superheat prLPv (model/v10/results/dynamics.json, J&S superheat loop of the LP level) | k = -0.0327 K per (mol/s), τ = 23.8 s, θ = 0.36 s | -1,021.1 / 2.86 | 1.69 | -1,452.3 / 1.18 | 2.78 |

Level model: A dh/dt = q_in − q_out, A = 8.0 m² [ASUMSI: no public drum data], liquid inflow after the flash 0.2385 m³/s, equal-percentage gain ln R · q / 100 per % opening, delay 3 s [ASUMSI: actuator 2 s + transmitter 1 s]. SIMC for an integrating process (Skogestad 2003): K_c = 1/(k′(τ_c + θ)), τ_I = 4(τ_c + θ). Setpoint step 0.1 m: overshoot 28 % (SIMC tight) / 74 % (ZN); a 10 % inflow disturbance moves the level by 6.9 / 5.8 cm (averaging SIMC: 106.4 cm, valve move 11.4 % of opening).

Regulatory layer: LC on td4 → lv4 opening (the level is integrating, so the level loop is needed for stability and is the first loop to close). The steady-state flow then follows the boil-off of the core; the superheat at the LP compressor suction is held at its limit by the level setpoint of td4 and td2 (wetted area of the core), cascade on the level loops [ASUMSI structure; J&S 2006 control the superheat with the valve directly, model/v10/docs/08.md]. Two loops must not drive one valve: the superheat controller writes the level setpoint, not the opening.

## Open

Drum geometry (liquid surface, hold-up) and the valve data (Cv, characteristic, FL) are not public; the level tuning and the openings scale with them. Whether the plant controls the PR superheat by level setpoint or directly by the valve is not known from public sources.

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Inlet S21: T, P, F | -52.33 °C, 22.479 bar a, 4,193.2 mol/s | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json |
| 2 | Composition N2/C1/C2/C3 | 0.0000 / 0.0000 / 0.7314 / 0.2686 | Partial | Jensen (2003) Table E.1 p. 54, 65/35 wt % converted to mol % (CONTEXT §9); held fixed in v10 |
| 3 | Outlet S25: T, P, vapour fraction | -57.50 °C, 3.109 bar a, 0.0339 | Partial | v10 mode I; outlet pressure = evaporator pressure + 0.2 bar |
| 4 | Subcooling at the inlet | 62.35 K | Partial | this unit, PR bubble point at the inlet pressure |
| 5 | Equation of state | Peng–Robinson | Confirmed | supervisor choice 28 Nov (CONTEXT §8); v10 choose("PR") |
| 6 | Cold-side pressure drop (valve outlet to evaporator) | 0.2 bar | Partial | Jensen & Skogestad (2006) p. 1570, J&S basis |
| 7 | Superheat limit downstream | ≥ 10 K | Partial | Jensen & Skogestad (2006), v10 dTsup; active in mode I |
| 8 | Seawater disturbance | 3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C) | Partial | thinkstep (2020) p. 51, PLAN §0; 6 K cooler approach [ASUMSI] |
| 9 | Feed disturbance | ±5 / ±10 % | Not yet | [ASUMSI] operating range |
| 10 | Electricity cost CE | 130.59 USD/h per MW shaft | Partial | plant.costs: fuel 9 USD/MMBtu, CO₂ 86.69 EUR/t, η_GT 0.42, η_motor 0.97 |
| 11 | Characteristic | equal percentage, R = 50 | Not yet | [ASUMSI] no vendor data public |
| 12 | Opening at the mode I flow | 60 % | Not yet | [ASUMSI] sizing choice |
| 13 | Kv (Cv) | 821.4 m³/h (949.5 US gpm) | Not yet | sized here from the two rows above |
| 14 | FL, FF | 0.90, 0.880 | Not yet | [ASUMSI] FL of a globe valve; FF from the IEC 60534-2-1 form with Kay pseudo-critical pressure |
| 15 | Choked ΔP / actual ΔP | 15.49 / 19.37 bar | Partial | this unit |
| 16 | Opening range over the disturbance cases | 56.4–63.5 % | Partial | this unit, step 4 |
| 17 | Opening limits | 10–90 % | Not yet | [ASUMSI] usual control range |
| 18 | Price curvature of the unit flow | 1.543e-04 USD/h per (mol/s)² | Partial | this unit, step 7 (v10 re-optimised) |
| 19 | Unit optimum F* (IPOPT) vs plant x* | 4,192.96 vs 4,193.19 mol/s | Partial | this unit, steps 10–11 |
| 20 | Branch flow (split by duty) | 4,193.2 mol/s | Partial | v10 branch variable F.NGPC-MP / F.NGPC-LP = Q_core / Δh_cold |
| 21 | Drum liquid surface A | 8.0 m² | Not yet | [ASUMSI] no public drum data |
| 22 | Level loop delay | 3 s | Not yet | [ASUMSI] actuator 2 s + transmitter 1 s |
| 23 | Level loop SIMC K_c / τ_I | 142.9 %/m / 24.0 s | Partial | Skogestad (2003), J. Process Control 13, 291–309, with the two [ASUMSI] above |
| 24 | Best single CV of the unit (worst loss with noise) | F.pr2: 111.63 USD/h | Partial | this unit, step 12 (v10 re-optimised, 5 cases × 3 noise points) |
