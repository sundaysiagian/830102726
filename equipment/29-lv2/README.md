# Equipment 29 · lv2 · PR level valve, LP, NG precooler (drum td2)

Level-control valve of the thermosiphon drum td2 of the NG precooler core (pc-ng, section NGPC-LP). It lets the PR liquid down from the condenser pressure (after the liquid subcooling in pc-ref) to the LP evaporation pressure, so it is also a JT valve: part of the liquid flashes and the two-phase PR enters td2, whose liquid boils in the core and leaves as LP vapour to the PR compressor (pr-k1 via pr-sd-lp). v10 has one valve per PR level (valve `pr2`, flow F.pr2); the flow is split between the NG core and the refrigerant core by duty: the branch variable F.NGPC-LP = Q(NGPC-LP) / Δh_cold, and both cores have the same cold-side states (same valve outlet, same superheated exit), so the flow ratio equals the duty ratio. This unit carries F.NGPC-LP; its twin at the same pressure level is lv4.

Files: `code/run.py` (runs the steps for this unit), shared code in `equipment/tools/ws2d/` (`valves.py` valve and expander model, `v10runs.py` plant runs on model v10, `steps.py` the twelve steps, `notes.py` and `readme.py` this page), `results/steps.json` (every number below), `results/fig_step9.png` (steps 9–11). Plant runs: `equipment/tools/ws2d/runs/*.json`. Basis: model v10 mode I, corrected base (`model/v10/results/mode_I_released.json`, J* = 18,219.95 USD/h, W = 139.519 MW), Peng–Robinson, stream map `equipment/00-plant-map/stream_map.json`.

## Results in one paragraph

1,253.9 mol/s of PR liquid, subcooled by 62.4 K, let down from 22.479 to 3.109 bar a: -57.50 °C, vapour fraction 0.0339, choked (flashing) flow. Sized at 60 % opening (Kv 246 m³/h), the valve stays at 56.6–62.7 % over seawater 3–9 °C and feed ±10 %. Its own DOF (the flow) costs ΔJ ≈ 1.59e-03·ΔF² USD/h when held off the plant optimum (v10 re-optimised; +0.56 USD/h at +1.5 %); the unit optimum by IPOPT is 1,253.9 mol/s against x* = 1,253.9 mol/s, confirmed by a grid and four starts. Regulatory loop: opening → level of td2 (SIMC).

## 1. Inputs

| Stream | Name | From | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|---|
| S20 | PR cair ke katup lv2 | titik bagi LP | lv2 | -52.33 | 22.479 | 1,253.9 | 42.4 | L | 0.0000 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |

Inlet state at the valve (v10 mode I): -52.33 °C, 22.479 bar a. Phase check: L (site flash); bubble point at the inlet pressure 10.02 °C, so the liquid is subcooled by **62.35 K**; bubble pressure at the inlet temperature 3.811 bar a. No vapour enters the valve. Liquid density 571.4 kg/m³ (PR).

## 2. Outputs

| Stream | Name | From | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|---|
| S23 | PR setelah lv2 ke drum td2 | lv2 | td2 | -57.50 | 3.109 | 1,253.9 | 42.4 | 2P | 0.0339 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |

Isenthalpic flash at 3.109 bar a (unit model): -57.50 °C, vapour fraction 0.0339 (v10: -57.50 °C). Closure on the stream map: mass 0.0e+00 kg/s, energy -0.042 kW. Superheat of the vapour leaving the evaporator this valve feeds: 10.00 K (limit 10 K, active).

## 3. Model

Isenthalpic let-down, h(T₂, P₂, z) = h(T₁, P₁, z), the phase split at P₂ from the PR flash (as v10 `valve` row `pr2.valve`). Flow through the valve (unit model, `valves.py`): Q = Kv·f(x)·√(ΔP_eff/(ρ/ρ_w)), ΔP_eff = min(P₁ − P₂, FL²(P₁ − FF·Pv)), FF = 0.96 − 0.28·√(Pv/Pc); f(x) = R^(x−1). Drum: the thermosiphon drum holds the liquid that feeds the core; at steady state the valve liquid equals the boil-off (vapour fraction of the valve outlet goes straight to the vapour outlet).

| Quantity | Value | Source |
|---|---|---|
| Volume flow at the inlet | 267.3 m³/h | v10 flow, PR density |
| ΔP across the valve | 19.370 bar | v10 mode I |
| Choked ΔP, FL²(P₁ − FF·Pv) | 15.491 bar (FF 0.880) | IEC 60534-2-1 form; FL 0.90 [ASUMSI] |
| Flow regime | choked (flashing) | ΔP > choked ΔP |
| Kv at 60 % opening [ASUMSI] | 245.6 m³/h (Cv 283.9 US gpm) | sized here |
| Characteristic | equal percentage, R = 50 [ASUMSI] | textbook default for JT/level service |
| Flow at 10 % / 90 % opening (same inlet) | 177.3 / 4,054.5 mol/s | f(x) = R^(x−1) |

## 4. Disturbances

Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C, warm-case start rule; feed ±5 / ±10 %), every operating variable of the plant re-optimised (v10, valid = site flash agrees):

| Case | J* (USD/h) | F (mol/s) | T₁ (°C) | P₁ (bar a) | P₂ (bar a) | Subcooling (K) | Opening (%) | T₂ (°C) | Vapour out | Superheat downstream (K) |
|---|---|---|---|---|---|---|---|---|---|---|
| nominal (sw 6 °C) | 18,220.0 | 1,253.9 | -52.33 | 22.479 | 3.109 | 62.4 | 60.0 | -57.50 | 0.0339 | 10.00 |
| seawater 3 °C | 17,640.8 | 1,212.6 | -52.08 | 20.974 | 3.142 | 59.0 | 60.2 | -57.22 | 0.0335 | 10.00 |
| seawater 9 °C | 18,832.1 | 1,297.3 | -52.59 | 24.051 | 3.073 | 65.7 | 59.8 | -57.79 | 0.0343 | 10.00 |
| feed −5 % | 17,035.1 | 1,163.9 | -50.97 | 22.479 | 3.366 | 61.0 | 58.3 | -55.44 | 0.0299 | 10.00 |
| feed +5 % | 19,461.7 | 1,344.8 | -53.53 | 22.479 | 2.879 | 63.6 | 61.7 | -59.43 | 0.0379 | 10.00 |
| feed −10 % | 15,907.4 | 1,086.1 | -49.67 | 22.479 | 3.624 | 59.7 | 56.6 | -53.50 | 0.0262 | 10.00 |
| feed +10 % | 20,833.4 | 1,394.6 | -52.89 | 22.479 | 2.909 | 62.9 | 62.7 | -59.15 | 0.0401 | 10.00 |

| Local disturbance (opening held at 60 %) | ΔF (%) | Vapour out | T₂ (°C) | Choked |
|---|---|---|---|---|
| P1+1bar | 2.60 | 0.0340 | -57.49 | yes |
| P1-1bar | -2.67 | 0.0337 | -57.50 | yes |
| T1+1K | -0.45 | 0.0396 | -57.45 | yes |
| T1-1K | 0.44 | 0.0282 | -57.54 | yes |
| P2+0.2bar | 0.00 | 0.0247 | -55.93 | yes |
| P2-0.2bar | 0.00 | 0.0433 | -59.13 | yes |

The branch flow moves from 1,213 mol/s (seawater 3 °C) to 1,297 mol/s (seawater 9 °C) and from 1,086 to 1,395 mol/s over feed ±10 %; the opening follows. The inlet stays subcooled by at least 59.0 K in every case, and the outlet is two-phase. At fixed opening a higher upstream pressure passes more flow (choked flow follows P₁ − FF·Pv); a warmer inlet passes less (Pv rises) and flashes more; the back pressure P₂ does not move the flow while the valve is choked.

## 5. Manipulated variable

Opening x of lv2 (equivalently its flow, through the characteristic). Equal-percentage gain: d ln F / dx = ln R = 3.91, so +1 % opening passes +3.9 % flow at fixed inlet state. In v10 the MV is the branch flow; the two valves of one pressure level (lv2 and lv4) together set F.pr2, and their split sets the NG precooler outlet temperature Tng1 (MP) or Tng2 (LP).

## 6. Controlled variables

Candidates: level of td2 (regulatory, no steady-state cost of its own); the superheat of the LP vapour at the PR compressor suction (pr2.superheat, active at 10 K in mode I: shadow price 7.59 USD/h per K, base.json shadow); the branch flow; the branch flow as a ratio to the feed.

## 7. Objective

A valve does no work and has no cost of its own: J_unit(F) is the interface cost of its flow, read from v10 by holding the flow at x* + kδ (δ = 0.5 % of x*) and re-optimising every other operating variable of the plant (as `optim/mfc/lossmap.py`).

Price of the unit's flow `F.NGPC-LP` (x* = 1,253.9 mol/s, step δ = 6.27 mol/s, points k = −3 … 3, 7 valid): left branch ΔJ = 1.594e-03·e² + 1.389e-05·e, right branch 1.590e-03·e² + 1.129e-05·e (e = F − x*, USD/h, rms 0.0000 / 0.0000 USD/h).

| k | F (mol/s) | J (USD/h) | J − J* (USD/h) | Solve path |
|---|---|---|---|---|
| -3 | 1,235.1 | 18,220.516 | 0.564 | fast |
| -2 | 1,241.3 | 18,220.203 | 0.250 | fast |
| -1 | 1,247.6 | 18,220.015 | 0.063 | fast |
| 0 | 1,253.9 | 18,219.952 | 0.000 | base |
| 1 | 1,260.1 | 18,220.015 | 0.063 | fast |
| 2 | 1,266.4 | 18,220.202 | 0.250 | fast |
| 3 | 1,272.7 | 18,220.515 | 0.563 | fast |

Wide sweep (the flow held at x*(1 ± 2 … 35 %), outward from the optimum with warm starts): valid from -20 % to 35 %.

| Flow / x* − 1 | F (mol/s) | Valid | J − J* (USD/h) | Opening (%) | Limits that change |
|---|---|---|---|---|---|
| -20 % | 1,003.1 | yes | — | — | — |
| -10 % | 1,128.5 | yes | 25.26 | 57.5 | — |
| -5 % | 1,191.2 | yes | 6.28 | 58.8 | — |
| -2 % | 1,228.8 | yes | 1.00 | 59.5 | — |
| 0 % | 1,253.9 | yes | 0.00 | 60.0 | −LCHX.UA+, −NGPC-LP.UA+, −NGPC-MP.UA+, −SCHX.UA+, −Tng4+, −lr.motor+, −lr.superheat-, −pr.cond-, −pr1.superheat-, −pr2.superheat-, −sr.Ph+, −sr.superheat- |
| 2 % | 1,278.9 | yes | 1.00 | 60.5 | — |
| 5 % | 1,316.6 | yes | 6.24 | 61.2 | — |
| 10 % | 1,379.2 | yes | 24.93 | 62.3 | — |
| 20 % | 1,504.6 | yes | 99.81 | 64.3 | lr.Pl- |
| 35 % | 1,692.7 | yes | 496.93 | 67.1 | lr.Pl-, −lr.motor+, −sr.Ph+ |

## 8. Constraints

Opening 10–90 % [ASUMSI] (flow 177–4,055 mol/s at the mode I inlet state); liquid at the inlet (subcooling > 0, 62.4 K at mode I); two-phase outlet; superheat ≥ 10 K at the exit of the core it feeds (held in every v10 point); P₁ > P₂. The superheat limit is active in mode I and in every disturbance case; the opening limits are far from the operating range.

## 9. Contour and cost curve

![steps 9-11](results/fig_step9.png)

Left: plant cost of holding this valve's flow (v10 points, re-optimised, every limit held) with the piecewise-quadratic interface price and the IPOPT optimum; the valid v10 range bounds the unit problem. Right: the valve characteristic with the 10 / 90 % opening lines and the plant optima of the disturbance cases.

## 10. Optimum (IPOPT)

Unit problem: min over the unit's flow of the interface price (step 7), bounded by the valid v10 range [1,235.1, 1,272.7] mol/s and the opening limits 10–90 %. IPOPT: F* = **1,253.86 mol/s** (plant x* = 1,253.86), ΔJ = -2.92e-08 USD/h, opening 60.0 %.

## 11. Verification

| Grid best F (mol/s) | Grid step | IPOPT − grid | Starts converged | Spread of the optima |
|---|---|---|---|---|
| 1,253.86 | 0.019 | 0.004 | 4/4 | 4.2e-07 |

## 12. Self-optimising control

Each candidate CV is held at its setpoint (a superheat at the limit + 1 K back-off), shifted by its measurement error (benchmark noise as in Verheyleweghen & Jäschke: flow 1 %, temperature 1 K, low-side pressure 0.2 bar, high-side pressure 1 bar; a flow ratio carries √2 % (two flow transmitters); no candidate here is a low-side pressure), while every other operating variable of the plant is re-optimised, for the nominal case and four disturbances (seawater 3 and 9 °C, feed ±10 %); loss = J − J*(d). Every point is checked with the site flash.

| CV | Setpoint | Noise | Valid points | Worst loss, no noise (USD/h) | Worst loss with noise (USD/h) | Worst per case: nominal / sw 3 °C / sw 9 °C / feed −10 % / feed +10 % | Mean (USD/h) | Not valid |
|---|---|---|---|---|---|---|---|---|
| R:F.NGPC-LP | 0.121 | 0.002 | 12/15 | 3.11 | 6.17 | 0.5 / 5.4 / 6.2 / — / 2.6 | 1.95 | feed-10 +0, feed-10 +0.001717, feed-10 -0.001717 |

Candidates of this unit not yet run in the plant (SOC test open for them): F.NGPC-LP, SH:pr2.

Candidates with points that are not valid (the hold is infeasible there, or IPOPT found no verified optimum): R:F.NGPC-LP (12/15). The superheat at the limit is the active constraint of this pressure level: held at 11 K (back-off for 1 K noise) it costs about 7.59 USD/h per K, the shadow price. The plant-level CV set for the four free directions is chosen together (WS4).

**Control loops and tuning** (SIMC τ_c = θ against Ziegler–Nichols; `equipment/tools/tuning.py` for the FOPTD loops):

| Loop | Model | SIMC K_c / τ_I (s) | SIMC M_s | ZN K_c / τ_I (s) | ZN M_s |
|---|---|---|---|---|---|
| Level td2: opening → level (integrating) | k′ = 3.487e-04 m/s per %, θ = 3.0 s | 478.0 %/m / 24.0 | 1.70 | 675.7 %/m / 10.0 | 2.83 |
| Level td2, averaging (SIMC τ_c = 120 s) | same | 23.3 %/m / 492.0 | 1.02 | — | — |
| Superheat prLPv (model/v10/results/dynamics.json, J&S superheat loop of the LP level) | k = -0.0327 K per (mol/s), τ = 23.8 s, θ = 0.36 s | -1,021.1 / 2.86 | 1.69 | -1,452.3 / 1.18 | 2.78 |

Level model: A dh/dt = q_in − q_out, A = 8.0 m² [ASUMSI: no public drum data], liquid inflow after the flash 0.0713 m³/s, equal-percentage gain ln R · q / 100 per % opening, delay 3 s [ASUMSI: actuator 2 s + transmitter 1 s]. SIMC for an integrating process (Skogestad 2003): K_c = 1/(k′(τ_c + θ)), τ_I = 4(τ_c + θ). Setpoint step 0.1 m: overshoot 28 % (SIMC tight) / 74 % (ZN); a 10 % inflow disturbance moves the level by 2.1 / 1.7 cm (averaging SIMC: 31.8 cm, valve move 11.4 % of opening).

Regulatory layer: LC on td2 → lv2 opening (the level is integrating, so the level loop is needed for stability and is the first loop to close). The steady-state flow then follows the boil-off of the core; the superheat at the LP compressor suction is held at its limit by the level setpoint of td2 and td4 (wetted area of the core), cascade on the level loops [ASUMSI structure; J&S 2006 control the superheat with the valve directly, model/v10/docs/08.md]. Two loops must not drive one valve: the superheat controller writes the level setpoint, not the opening.

## Open

Drum geometry (liquid surface, hold-up) and the valve data (Cv, characteristic, FL) are not public; the level tuning and the openings scale with them. Whether the plant controls the PR superheat by level setpoint or directly by the valve is not known from public sources.

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Inlet S20: T, P, F | -52.33 °C, 22.479 bar a, 1,253.9 mol/s | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json |
| 2 | Composition N2/C1/C2/C3 | 0.0000 / 0.0000 / 0.7314 / 0.2686 | Partial | Jensen (2003) Table E.1 p. 54, 65/35 wt % converted to mol % (CONTEXT §9); held fixed in v10 |
| 3 | Outlet S23: T, P, vapour fraction | -57.50 °C, 3.109 bar a, 0.0339 | Partial | v10 mode I; outlet pressure = evaporator pressure + 0.2 bar |
| 4 | Subcooling at the inlet | 62.35 K | Partial | this unit, PR bubble point at the inlet pressure |
| 5 | Equation of state | Peng–Robinson | Confirmed | supervisor choice 28 Nov (CONTEXT §8); v10 choose("PR") |
| 6 | Cold-side pressure drop (valve outlet to evaporator) | 0.2 bar | Partial | Jensen & Skogestad (2006) p. 1570, J&S basis |
| 7 | Superheat limit downstream | ≥ 10 K | Partial | Jensen & Skogestad (2006), v10 dTsup; active in mode I |
| 8 | Seawater disturbance | 3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C) | Partial | thinkstep (2020) p. 51, PLAN §0; 6 K cooler approach [ASUMSI] |
| 9 | Feed disturbance | ±5 / ±10 % | Not yet | [ASUMSI] operating range |
| 10 | Electricity cost CE | 130.59 USD/h per MW shaft | Partial | plant.costs: fuel 9 USD/MMBtu, CO₂ 86.69 EUR/t, η_GT 0.42, η_motor 0.97 |
| 11 | Characteristic | equal percentage, R = 50 | Not yet | [ASUMSI] no vendor data public |
| 12 | Opening at the mode I flow | 60 % | Not yet | [ASUMSI] sizing choice |
| 13 | Kv (Cv) | 245.6 m³/h (283.9 US gpm) | Not yet | sized here from the two rows above |
| 14 | FL, FF | 0.90, 0.880 | Not yet | [ASUMSI] FL of a globe valve; FF from the IEC 60534-2-1 form with Kay pseudo-critical pressure |
| 15 | Choked ΔP / actual ΔP | 15.49 / 19.37 bar | Partial | this unit |
| 16 | Opening range over the disturbance cases | 56.6–62.7 % | Partial | this unit, step 4 |
| 17 | Opening limits | 10–90 % | Not yet | [ASUMSI] usual control range |
| 18 | Price curvature of the unit flow | 1.592e-03 USD/h per (mol/s)² | Partial | this unit, step 7 (v10 re-optimised) |
| 19 | Unit optimum F* (IPOPT) vs plant x* | 1,253.86 vs 1,253.86 mol/s | Partial | this unit, steps 10–11 |
| 20 | Branch flow (split by duty) | 1,253.9 mol/s | Partial | v10 branch variable F.NGPC-MP / F.NGPC-LP = Q_core / Δh_cold |
| 21 | Drum liquid surface A | 8.0 m² | Not yet | [ASUMSI] no public drum data |
| 22 | Level loop delay | 3 s | Not yet | [ASUMSI] actuator 2 s + transmitter 1 s |
| 23 | Level loop SIMC K_c / τ_I | 478.0 %/m / 24.0 s | Partial | Skogestad (2003), J. Process Control 13, 291–309, with the two [ASUMSI] above |
