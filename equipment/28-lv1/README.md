# Equipment 28 · lv1 · PR level valve, MP, NG precooler (drum td1)

Level-control valve of the thermosiphon drum td1 of the NG precooler core (pc-ng, section NGPC-MP). It lets the PR liquid down from the condenser pressure (after the liquid subcooling in pc-ref) to the MP evaporation pressure, so it is also a JT valve: part of the liquid flashes and the two-phase PR enters td1, whose liquid boils in the core and leaves as MP vapour to the PR compressor (pr-k2 side inlet via pr-sd-mp). v10 has one valve per PR level (valve `pr1`, flow F.pr1); the flow is split between the NG core and the refrigerant core by duty: the branch variable F.NGPC-MP = Q(NGPC-MP) / Δh_cold, and both cores have the same cold-side states (same valve outlet, same superheated exit), so the flow ratio equals the duty ratio. This unit carries F.NGPC-MP; its twin at the same pressure level is lv3.

Files: `code/run.py` (runs the steps for this unit), shared code in `equipment/tools/ws2d/` (`valves.py` valve and expander model, `v10runs.py` plant runs on model v10, `steps.py` the twelve steps, `notes.py` and `readme.py` this page), `results/steps.json` (every number below), `results/fig_step9.png` (steps 9–11). Plant runs: `equipment/tools/ws2d/runs/*.json`. Basis: model v10 mode I, corrected base (`model/v10/results/mode_I_released.json`, J* = 18,219.95 USD/h, W = 139.519 MW), Peng–Robinson, stream map `equipment/00-plant-map/stream_map.json`.

## Results in one paragraph

1,089.3 mol/s of PR liquid, subcooled by 30.7 K, let down from 22.979 to 8.761 bar a: -26.52 °C, vapour fraction 0.0519, choked (flashing) flow. Sized at 60 % opening (Kv 263 m³/h), the valve stays at 56.0–62.8 % over seawater 3–9 °C and feed ±10 %. Its own DOF (the flow) costs ΔJ ≈ 4.87e-03·ΔF² USD/h when held off the plant optimum (v10 re-optimised; +1.30 USD/h at +1.5 %); the unit optimum by IPOPT is 1,089.3 mol/s against x* = 1,089.3 mol/s, confirmed by a grid and four starts. Best single CV of this valve: SH:pr1 (worst loss 23.01 USD/h with noise). Regulatory loop: opening → level of td1 (SIMC).

## 1. Inputs

| Stream | Name | From | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|---|
| S16 | PR cair ke katup lv1 | titik bagi MP | lv1 | -19.67 | 22.979 | 1,089.3 | 36.9 | L | 0.0000 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |

Inlet state at the valve (v10 mode I): -19.67 °C, 22.979 bar a. Phase check: L (site flash); bubble point at the inlet pressure 11.02 °C, so the liquid is subcooled by **30.69 K**; bubble pressure at the inlet temperature 10.778 bar a. No vapour enters the valve. Liquid density 512.2 kg/m³ (PR).

## 2. Outputs

| Stream | Name | From | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|---|
| S22 | PR setelah lv1 ke drum td1 | lv1 | td1 | -26.52 | 8.761 | 1,089.3 | 36.9 | 2P | 0.0519 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |

Isenthalpic flash at 8.761 bar a (unit model): -26.52 °C, vapour fraction 0.0519 (v10: -26.52 °C). Closure on the stream map: mass 0.0e+00 kg/s, energy -0.007 kW. Superheat of the vapour leaving the evaporator this valve feeds: 10.00 K (limit 10 K, active).

## 3. Model

Isenthalpic let-down, h(T₂, P₂, z) = h(T₁, P₁, z), the phase split at P₂ from the PR flash (as v10 `valve` row `pr1.valve`). Flow through the valve (unit model, `valves.py`): Q = Kv·f(x)·√(ΔP_eff/(ρ/ρ_w)), ΔP_eff = min(P₁ − P₂, FL²(P₁ − FF·Pv)), FF = 0.96 − 0.28·√(Pv/Pc); f(x) = R^(x−1). Drum: the thermosiphon drum holds the liquid that feeds the core; at steady state the valve liquid equals the boil-off (vapour fraction of the valve outlet goes straight to the vapour outlet).

| Quantity | Value | Source |
|---|---|---|
| Volume flow at the inlet | 259.1 m³/h | v10 flow, PR density |
| ΔP across the valve | 14.218 bar | v10 mode I |
| Choked ΔP, FL²(P₁ − FF·Pv) | 11.402 bar (FF 0.826) | IEC 60534-2-1 form; FL 0.90 [ASUMSI] |
| Flow regime | choked (flashing) | ΔP > choked ΔP |
| Kv at 60 % opening [ASUMSI] | 262.7 m³/h (Cv 303.7 US gpm) | sized here |
| Characteristic | equal percentage, R = 50 [ASUMSI] | textbook default for JT/level service |
| Flow at 10 % / 90 % opening (same inlet) | 154.0 / 3,522.4 mol/s | f(x) = R^(x−1) |

## 4. Disturbances

Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C, warm-case start rule; feed ±5 / ±10 %), every operating variable of the plant re-optimised (v10, valid = site flash agrees):

| Case | J* (USD/h) | F (mol/s) | T₁ (°C) | P₁ (bar a) | P₂ (bar a) | Subcooling (K) | Opening (%) | T₂ (°C) | Vapour out | Superheat downstream (K) |
|---|---|---|---|---|---|---|---|---|---|---|
| nominal (sw 6 °C) | 18,220.0 | 1,089.3 | -19.67 | 22.979 | 8.761 | 30.7 | 60.0 | -26.52 | 0.0519 | 10.00 |
| seawater 3 °C | 17,640.8 | 1,117.9 | -20.56 | 21.474 | 8.510 | 28.5 | 61.9 | -27.51 | 0.0523 | 10.00 |
| seawater 9 °C | 18,832.1 | 1,058.9 | -18.74 | 24.551 | 9.032 | 32.8 | 58.1 | -25.48 | 0.0514 | 10.00 |
| feed −5 % | 17,035.1 | 999.2 | -18.56 | 22.979 | 9.251 | 29.6 | 58.1 | -24.69 | 0.0470 | 10.00 |
| feed +5 % | 19,461.7 | 1,180.3 | -20.70 | 22.979 | 8.302 | 31.7 | 61.8 | -28.30 | 0.0569 | 10.00 |
| feed −10 % | 15,907.4 | 908.3 | -17.27 | 22.979 | 9.794 | 28.3 | 56.0 | -22.74 | 0.0424 | 10.00 |
| feed +10 % | 20,833.4 | 1,219.5 | -20.17 | 22.979 | 8.285 | 31.2 | 62.8 | -28.33 | 0.0611 | 10.00 |

| Local disturbance (opening held at 60 %) | ΔF (%) | Vapour out | T₂ (°C) | Choked |
|---|---|---|---|---|
| P1+1bar | 3.53 | 0.0518 | -26.52 | yes |
| P1-1bar | -3.65 | 0.0519 | -26.52 | yes |
| T1+1K | -1.02 | 0.0591 | -26.46 | yes |
| T1-1K | 1.00 | 0.0447 | -26.58 | yes |
| P2+0.2bar | -0.00 | 0.0465 | -25.79 | yes |
| P2-0.2bar | -0.00 | 0.0572 | -27.26 | yes |

The branch flow moves from 1,118 mol/s (seawater 3 °C) to 1,059 mol/s (seawater 9 °C) and from 908 to 1,219 mol/s over feed ±10 %; the opening follows. The inlet stays subcooled by at least 28.3 K in every case, and the outlet is two-phase. At fixed opening a higher upstream pressure passes more flow (choked flow follows P₁ − FF·Pv); a warmer inlet passes less (Pv rises) and flashes more; the back pressure P₂ does not move the flow while the valve is choked.

## 5. Manipulated variable

Opening x of lv1 (equivalently its flow, through the characteristic). Equal-percentage gain: d ln F / dx = ln R = 3.91, so +1 % opening passes +3.9 % flow at fixed inlet state. In v10 the MV is the branch flow; the two valves of one pressure level (lv1 and lv3) together set F.pr1, and their split sets the NG precooler outlet temperature Tng1 (MP) or Tng2 (LP).

## 6. Controlled variables

Candidates: level of td1 (regulatory, no steady-state cost of its own); the superheat of the MP vapour at the PR compressor suction (pr1.superheat, active at 10 K in mode I: shadow price 7.11 USD/h per K, base.json shadow); the branch flow; the branch flow as a ratio to the feed.

## 7. Objective

A valve does no work and has no cost of its own: J_unit(F) is the interface cost of its flow, read from v10 by holding the flow at x* + kδ (δ = 0.5 % of x*) and re-optimising every other operating variable of the plant (as `optim/mfc/lossmap.py`).

Price of the unit's flow `F.NGPC-MP` (x* = 1,089.3 mol/s, step δ = 5.45 mol/s, points k = −3 … 3, 7 valid): left branch ΔJ = 4.836e-03·e² + -1.556e-04·e, right branch 4.895e-03·e² + -1.627e-04·e (e = F − x*, USD/h, rms 0.0001 / 0.0001 USD/h).

| k | F (mol/s) | J (USD/h) | J − J* (USD/h) | Solve path |
|---|---|---|---|---|
| -3 | 1,073.0 | 18,221.246 | 1.294 | fast |
| -2 | 1,078.4 | 18,220.528 | 0.576 | fast |
| -1 | 1,083.9 | 18,220.096 | 0.144 | fast |
| 0 | 1,089.3 | 18,219.952 | 0.000 | base |
| 1 | 1,094.7 | 18,220.097 | 0.145 | fast |
| 2 | 1,100.2 | 18,220.531 | 0.579 | fast |
| 3 | 1,105.6 | 18,221.256 | 1.304 | fast |

Wide sweep (the flow held at x*(1 ± 2 … 35 %), outward from the optimum with warm starts): valid from -35 % to 20 %.

| Flow / x* − 1 | F (mol/s) | Valid | J − J* (USD/h) | Opening (%) | Limits that change |
|---|---|---|---|---|---|
| -35 % | 708.0 | yes | — | — | — |
| -20 % | 871.4 | yes | 1,438.01 | 56.0 | pr.motor+, −LCHX.UA+, −lr.motor+, −pr1.superheat-, −sr.superheat- |
| -10 % | 980.4 | yes | 56.29 | 58.2 | — |
| -5 % | 1,034.8 | yes | 14.24 | 59.1 | — |
| -2 % | 1,067.5 | yes | 2.30 | 59.7 | — |
| 0 % | 1,089.3 | yes | 0.00 | 60.0 | −LCHX.UA+, −NGPC-LP.UA+, −NGPC-MP.UA+, −SCHX.UA+, −Tng4+, −lr.motor+, −lr.superheat-, −pr.cond-, −pr1.superheat-, −pr2.superheat-, −sr.Ph+, −sr.superheat- |
| 2 % | 1,111.1 | yes | 2.32 | 60.3 | — |
| 5 % | 1,143.8 | yes | 14.64 | 60.8 | — |
| 10 % | 1,198.2 | yes | 59.48 | 61.6 | — |
| 20 % | 1,307.2 | yes | — | — | — |

## 8. Constraints

Opening 10–90 % [ASUMSI] (flow 154–3,522 mol/s at the mode I inlet state); liquid at the inlet (subcooling > 0, 30.7 K at mode I); two-phase outlet; superheat ≥ 10 K at the exit of the core it feeds (held in every v10 point); P₁ > P₂. The superheat limit is active in mode I and in every disturbance case; the opening limits are far from the operating range.

## 9. Contour and cost curve

![steps 9-11](results/fig_step9.png)

Left: plant cost of holding this valve's flow (v10 points, re-optimised, every limit held) with the piecewise-quadratic interface price and the IPOPT optimum; the valid v10 range bounds the unit problem. Right: the valve characteristic with the 10 / 90 % opening lines and the plant optima of the disturbance cases.

## 10. Optimum (IPOPT)

Unit problem: min over the unit's flow of the interface price (step 7), bounded by the valid v10 range [1,073.0, 1,105.6] mol/s and the opening limits 10–90 %. IPOPT: F* = **1,089.31 mol/s** (plant x* = 1,089.30), ΔJ = -1.35e-06 USD/h, opening 60.0 %.

## 11. Verification

| Grid best F (mol/s) | Grid step | IPOPT − grid | Starts converged | Spread of the optima |
|---|---|---|---|---|
| 1,089.31 | 0.016 | 0.000 | 4/4 | 3.6e-12 |

## 12. Self-optimising control

Each candidate CV is held at its setpoint (a superheat at the limit + 1 K back-off), shifted by its measurement error (benchmark noise as in Verheyleweghen & Jäschke: flow 1 %, temperature 1 K, low-side pressure 0.2 bar, high-side pressure 1 bar; a flow ratio carries √2 % (two flow transmitters); no candidate here is a low-side pressure), while every other operating variable of the plant is re-optimised, for the nominal case and four disturbances (seawater 3 and 9 °C, feed ±10 %); loss = J − J*(d). Every point is checked with the site flash.

| CV | Setpoint | Noise | Valid points | Worst loss, no noise (USD/h) | Worst loss with noise (USD/h) | Worst per case: nominal / sw 3 °C / sw 9 °C / feed −10 % / feed +10 % | Mean (USD/h) | Not valid |
|---|---|---|---|---|---|---|---|---|
| SH:pr1 | 11.000 | 1.000 | 15/15 | 11.15 | 23.01 | 15.1 / 14.5 / 15.9 / 18.7 / 23.0 | 8.72 | — |
| R:F.NGPC-MP | 0.105 | 0.001 | 15/15 | 25.31 | 41.49 | 1.2 / 9.2 / 10.4 / 41.5 / 10.1 | 9.10 | — |
| F.NGPC-MP | 1,089.297 | 10.893 | 15/15 | 143.33 | 158.85 | 0.6 / 7.4 / 8.5 / 158.9 / 122.9 | 51.87 | — |

Ranked by worst loss over candidates that are valid in every point: **SH:pr1** 23.01 USD/h (no noise 11.15); **R:F.NGPC-MP** 41.49 USD/h (no noise 25.31); **F.NGPC-MP** 158.85 USD/h (no noise 143.33). Held as a flow the unit cannot follow a ±10 % feed change (feed −10 % 158.9, feed +10 % 122.9 USD/h); held as a ratio to the feed the worst loss is 41.49 USD/h. The superheat at the limit is the active constraint of this pressure level: held at 11 K (back-off for 1 K noise) it costs about 7.11 USD/h per K, the shadow price. The plant-level CV set for the four free directions is chosen together (WS4).

**Control loops and tuning** (SIMC τ_c = θ against Ziegler–Nichols; `equipment/tools/tuning.py` for the FOPTD loops):

| Loop | Model | SIMC K_c / τ_I (s) | SIMC M_s | ZN K_c / τ_I (s) | ZN M_s |
|---|---|---|---|---|---|
| Level td1: opening → level (integrating) | k′ = 3.282e-04 m/s per %, θ = 3.0 s | 507.8 %/m / 24.0 | 1.70 | 717.9 %/m / 10.0 | 2.83 |
| Level td1, averaging (SIMC τ_c = 120 s) | same | 24.8 %/m / 492.0 | 1.02 | — | — |
| Superheat prMPv (model/v10/results/dynamics.json, J&S superheat loop of the MP level) | k = -0.0146 K per (mol/s), τ = 19.1 s, θ = 0.58 s | -1,132.9 / 4.61 | 1.67 | -1,621.3 / 1.90 | 2.74 |

Level model: A dh/dt = q_in − q_out, A = 8.0 m² [ASUMSI: no public drum data], liquid inflow after the flash 0.0671 m³/s, equal-percentage gain ln R · q / 100 per % opening, delay 3 s [ASUMSI: actuator 2 s + transmitter 1 s]. SIMC for an integrating process (Skogestad 2003): K_c = 1/(k′(τ_c + θ)), τ_I = 4(τ_c + θ). Setpoint step 0.1 m: overshoot 28 % (SIMC tight) / 74 % (ZN); a 10 % inflow disturbance moves the level by 1.9 / 1.6 cm (averaging SIMC: 30.0 cm, valve move 11.4 % of opening).

Regulatory layer: LC on td1 → lv1 opening (the level is integrating, so the level loop is needed for stability and is the first loop to close). The steady-state flow then follows the boil-off of the core; the superheat at the MP compressor suction is held at its limit by the level setpoint of td1 and td3 (wetted area of the core), cascade on the level loops [ASUMSI structure; J&S 2006 control the superheat with the valve directly, model/v10/docs/08.md]. Two loops must not drive one valve: the superheat controller writes the level setpoint, not the opening.

## Open

Drum geometry (liquid surface, hold-up) and the valve data (Cv, characteristic, FL) are not public; the level tuning and the openings scale with them. Whether the plant controls the PR superheat by level setpoint or directly by the valve is not known from public sources.

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Inlet S16: T, P, F | -19.67 °C, 22.979 bar a, 1,089.3 mol/s | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json |
| 2 | Composition N2/C1/C2/C3 | 0.0000 / 0.0000 / 0.7314 / 0.2686 | Partial | Jensen (2003) Table E.1 p. 54, 65/35 wt % converted to mol % (CONTEXT §9); held fixed in v10 |
| 3 | Outlet S22: T, P, vapour fraction | -26.52 °C, 8.761 bar a, 0.0519 | Partial | v10 mode I; outlet pressure = evaporator pressure + 0.2 bar |
| 4 | Subcooling at the inlet | 30.69 K | Partial | this unit, PR bubble point at the inlet pressure |
| 5 | Equation of state | Peng–Robinson | Confirmed | supervisor choice 28 Nov (CONTEXT §8); v10 choose("PR") |
| 6 | Cold-side pressure drop (valve outlet to evaporator) | 0.2 bar | Partial | Jensen & Skogestad (2006) p. 1570, J&S basis |
| 7 | Superheat limit downstream | ≥ 10 K | Partial | Jensen & Skogestad (2006), v10 dTsup; active in mode I |
| 8 | Seawater disturbance | 3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C) | Partial | thinkstep (2020) p. 51, PLAN §0; 6 K cooler approach [ASUMSI] |
| 9 | Feed disturbance | ±5 / ±10 % | Not yet | [ASUMSI] operating range |
| 10 | Electricity cost CE | 130.59 USD/h per MW shaft | Partial | plant.costs: fuel 9 USD/MMBtu, CO₂ 86.69 EUR/t, η_GT 0.42, η_motor 0.97 |
| 11 | Characteristic | equal percentage, R = 50 | Not yet | [ASUMSI] no vendor data public |
| 12 | Opening at the mode I flow | 60 % | Not yet | [ASUMSI] sizing choice |
| 13 | Kv (Cv) | 262.7 m³/h (303.7 US gpm) | Not yet | sized here from the two rows above |
| 14 | FL, FF | 0.90, 0.826 | Not yet | [ASUMSI] FL of a globe valve; FF from the IEC 60534-2-1 form with Kay pseudo-critical pressure |
| 15 | Choked ΔP / actual ΔP | 11.40 / 14.22 bar | Partial | this unit |
| 16 | Opening range over the disturbance cases | 56.0–62.8 % | Partial | this unit, step 4 |
| 17 | Opening limits | 10–90 % | Not yet | [ASUMSI] usual control range |
| 18 | Price curvature of the unit flow | 4.866e-03 USD/h per (mol/s)² | Partial | this unit, step 7 (v10 re-optimised) |
| 19 | Unit optimum F* (IPOPT) vs plant x* | 1,089.31 vs 1,089.30 mol/s | Partial | this unit, steps 10–11 |
| 20 | Branch flow (split by duty) | 1,089.3 mol/s | Partial | v10 branch variable F.NGPC-MP / F.NGPC-LP = Q_core / Δh_cold |
| 21 | Drum liquid surface A | 8.0 m² | Not yet | [ASUMSI] no public drum data |
| 22 | Level loop delay | 3 s | Not yet | [ASUMSI] actuator 2 s + transmitter 1 s |
| 23 | Level loop SIMC K_c / τ_I | 507.8 %/m / 24.0 s | Partial | Skogestad (2003), J. Process Control 13, 291–309, with the two [ASUMSI] above |
| 24 | Best single CV of the unit (worst loss with noise) | SH:pr1: 23.01 USD/h | Partial | this unit, step 12 (v10 re-optimised, 5 cases × 3 noise points) |
