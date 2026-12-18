# Equipment 26 · sr-byp · SR JT bypass valve (25-PV-1282B)

JT bypass valve of the subcooling refrigerant (SR), tag 25-PV-1282B, parallel to the liquid expander 25-CT-101 (Havtil (2024), investigation report 2023/809, §4.1 p. 10 (context/papers/hammerfest-plant-sources.md): the SR pressure is reduced "to 3.1 barg, via either valve 25-PV-1282B or turbine 25-CT-101"; Jensen (2003) §3.1 p. 10: "Trykkavspenningen ... skjer delvis i turbin og over en ventil"). It lets the subcooled SR liquid from the tube side of the subcooling SWHE (schx) down to the shell pressure; the two-phase SR goes to the SR drum and boils on the shell side. In the integrated v10 basis the whole SR flow passes this valve (valve `sr`, flow F.sr, a free direction of v10); the expander is unit 25. The tag letters PV (ISA-5.1: pressure, valve) read as a pressure-control valve [ASUMSI reading].

Files: `code/run.py` (runs the steps for this unit), shared code in `equipment/tools/ws2d/` (`valves.py` valve and expander model, `v10runs.py` plant runs on model v10, `steps.py` the twelve steps, `notes.py` and `readme.py` this page), `results/steps.json` (every number below), `results/fig_step9.png` (steps 9–11). Plant runs: `equipment/tools/ws2d/runs/*.json`. Basis: model v10 mode I, corrected base (`model/v10/results/mode_I_released.json`, J* = 18,219.95 USD/h, W = 139.519 MW), Peng–Robinson, stream map `equipment/00-plant-map/stream_map.json`.

## Results in one paragraph

6,110.3 mol/s of SR liquid, subcooled by 90.1 K, let down from 57.500 to 2.326 bar a: -158.97 °C, vapour fraction 0.0654, choked (flashing) flow. Sized at 60 % opening (Kv 440 m³/h), the valve stays at 57.3–64.7 % over seawater 3–9 °C and feed ±10 %. Its flow off the plant optimum costs ΔJ ≈ 2.89e-04·ΔF² USD/h (+2.38 USD/h at +1.5 %); IPOPT on the unit DOF returns 6,109.8 mol/s against x* = 6,110.3 mol/s (grid and four starts agree). Best single CV: SH:sr (worst loss 179.29 USD/h with noise). Loop: superheat of the SR return or the SR high pressure → valve (SIMC); see step 12.

## 1. Inputs

| Stream | Name | From | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|---|
| S56 | SR subcooled ke katup bypass | schx (tube SR) | sr-byp | -155.00 | 57.500 | 6,110.3 | 127.2 | L | 0.0000 | 0.0743 / 0.6488 / 0.2769 / 0.0000 |

Inlet state at the valve (v10 mode I): -155.00 °C, 57.500 bar a. Phase check: L (site flash); bubble point at the inlet pressure -64.86 °C, so the liquid is subcooled by **90.14 K**; bubble pressure at the inlet temperature 4.441 bar a. No vapour enters the valve. Liquid density 569.6 kg/m³ (PR).

## 2. Outputs

| Stream | Name | From | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|---|
| S58 | SR setelah bypass JT | sr-byp | sr-drum | -158.97 | 2.326 | 6,110.3 | 127.2 | 2P | 0.0654 | 0.0743 / 0.6488 / 0.2769 / 0.0000 |

Isenthalpic flash at 2.326 bar a (unit model): -158.97 °C, vapour fraction 0.0654 (v10: -158.97 °C). Closure on the stream map: mass 0.0e+00 kg/s, energy -0.006 kW. Superheat of the vapour leaving the evaporator this valve feeds: 10.00 K (limit 10 K, active).

## 3. Model

Isenthalpic let-down, h(T₂, P₂, z) = h(T₁, P₁, z), phase split at P₂ from the PR flash (v10 row `sr.valve`). Flow through the valve (unit model, `valves.py`): Q = Kv·f(x)·√(ΔP_eff/(ρ/ρ_w)), ΔP_eff = min(P₁ − P₂, FL²(P₁ − FF·Pv)), FF = 0.96 − 0.28·√(Pv/Pc); f(x) = R^(x−1).

| Quantity | Value | Source |
|---|---|---|
| Volume flow at the inlet | 803.9 m³/h | v10 flow, PR density |
| ΔP across the valve | 55.174 bar | v10 mode I |
| Choked ΔP, FL²(P₁ − FF·Pv) | 43.435 bar (FF 0.873) | IEC 60534-2-1 form; FL 0.90 [ASUMSI] |
| Flow regime | choked (flashing) | ΔP > choked ΔP |
| Kv at 60 % opening [ASUMSI] | 440.4 m³/h (Cv 509.1 US gpm) | sized here |
| Characteristic | equal percentage, R = 50 [ASUMSI] | textbook default for JT/level service |
| Flow at 10 % / 90 % opening (same inlet) | 864.1 / 19,758.6 mol/s | f(x) = R^(x−1) |

## 4. Disturbances

Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C, warm-case start rule; feed ±5 / ±10 %), every operating variable of the plant re-optimised (v10, valid = site flash agrees):

| Case | J* (USD/h) | F (mol/s) | T₁ (°C) | P₁ (bar a) | P₂ (bar a) | Subcooling (K) | Opening (%) | T₂ (°C) | Vapour out | Superheat downstream (K) |
|---|---|---|---|---|---|---|---|---|---|---|
| nominal (sw 6 °C) | 18,220.0 | 6,110.3 | -155.00 | 57.500 | 2.326 | 90.1 | 60.0 | -158.97 | 0.0654 | 10.00 |
| seawater 3 °C | 17,640.8 | 6,066.6 | -155.00 | 57.500 | 2.311 | 90.1 | 59.8 | -159.02 | 0.0659 | 10.00 |
| seawater 9 °C | 18,832.1 | 6,155.7 | -155.00 | 57.500 | 2.342 | 90.1 | 60.2 | -158.91 | 0.0649 | 10.00 |
| feed −5 % | 17,035.1 | 5,781.4 | -155.00 | 57.500 | 2.375 | 90.1 | 58.6 | -158.80 | 0.0639 | 10.00 |
| feed +5 % | 19,461.7 | 6,451.3 | -155.00 | 57.500 | 2.278 | 90.1 | 61.4 | -159.13 | 0.0669 | 10.00 |
| feed −10 % | 15,907.4 | 5,490.2 | -155.00 | 57.500 | 2.439 | 90.1 | 57.3 | -158.59 | 0.0619 | 10.00 |
| feed +10 % | 20,833.4 | 7,351.6 | -155.00 | 57.500 | 2.342 | 90.1 | 64.7 | -158.91 | 0.0649 | 10.33 |

| Local disturbance (opening held at 60 %) | ΔF (%) | Vapour out | T₂ (°C) | Choked |
|---|---|---|---|---|
| P1+1bar | 0.94 | 0.0656 | -158.94 | yes |
| P1-1bar | -0.94 | 0.0652 | -158.99 | yes |
| T1+1K | -0.29 | 0.0699 | -158.47 | yes |
| T1-1K | 0.29 | 0.0610 | -159.47 | yes |
| P2+0.2bar | -0.00 | 0.0593 | -158.30 | yes |
| P2-0.2bar | -0.00 | 0.0719 | -159.69 | yes |

The inlet stays strongly subcooled in every case and the outlet two-phase; the opening follows the flow the plant needs. The SR high pressure sits at its 60 bar limit (sr.Ph active) in every case, so P₁ is fixed by the limit and the opening follows F.sr.

## 5. Manipulated variable

Opening of 25-PV-1282B (equivalently F.sr through the characteristic; d ln F / dx = ln R = 3.91).

## 6. Controlled variables

Candidates: the superheat of the SR vapour leaving the shell (sr.superheat, active at 10 K; shadow price 27.95 USD/h per K); the flow; the flow as a ratio to the feed; the SR high pressure (sr.Ph, active at 60 bar, shadow price 7.58 USD/h per bar).

## 7. Objective

A valve does no work: J_unit(F) is the interface cost of its flow from v10 (flow held at x* + kδ, δ = 0.5 % of x*, every other operating variable re-optimised, as `optim/mfc/lossmap.py`).

Price of the unit's flow `F.sr` (x* = 6,110.3 mol/s, step δ = 30.55 mol/s, points k = −3 … 3, 7 valid): left branch ΔJ = 2.989e-04·e² + 2.887e-04·e, right branch 2.799e-04·e² + 2.819e-04·e (e = F − x*, USD/h, rms 0.0014 / 0.0014 USD/h).

| k | F (mol/s) | J (USD/h) | J − J* (USD/h) | Solve path |
|---|---|---|---|---|
| -3 | 6,018.7 | 18,222.437 | 2.485 | fast |
| -2 | 6,049.2 | 18,221.048 | 1.096 | fast |
| -1 | 6,079.8 | 18,220.224 | 0.272 | fast |
| 0 | 6,110.3 | 18,219.952 | 0.000 | base |
| 1 | 6,140.9 | 18,220.220 | 0.268 | fast |
| 2 | 6,171.4 | 18,221.016 | 1.064 | fast |
| 3 | 6,202.0 | 18,222.329 | 2.377 | fast |

Wide sweep (the flow held at x*(1 ± 2 … 35 %), outward from the optimum with warm starts): valid from -5 % to 35 %.

| Flow / x* − 1 | F (mol/s) | Valid | J − J* (USD/h) | Opening (%) | Limits that change |
|---|---|---|---|---|---|
| -5 % | 5,804.8 | yes | — | — | — |
| -2 % | 5,988.1 | yes | 4.45 | 59.5 | — |
| 0 % | 6,110.3 | yes | 0.00 | 60.0 | −LCHX.UA+, −NGPC-LP.UA+, −NGPC-MP.UA+, −SCHX.UA+, −Tng4+, −lr.motor+, −lr.superheat-, −pr.cond-, −pr1.superheat-, −pr2.superheat-, −sr.Ph+, −sr.superheat- |
| 2 % | 6,232.5 | yes | 4.19 | 60.5 | — |
| 5 % | 6,415.8 | yes | 25.08 | 61.2 | — |
| 10 % | 6,721.4 | yes | 94.82 | 62.4 | RPC-LP.lr6.valid- |
| 20 % | 7,332.4 | yes | 542.52 | 64.7 | LCHX.sr5.valid-, −lr.motor+ |
| 35 % | 8,248.9 | yes | — | — | — |

## 8. Constraints

Opening 10–90 % [ASUMSI] (flow 864–19,759 mol/s at the mode I inlet state); liquid at the inlet (90.1 K subcooled); two-phase outlet; superheat ≥ 10 K at the shell exit (active, held in every v10 point); SR high pressure ≤ 60 bar (active).

## 9. Contour and cost curve

![steps 9-11](results/fig_step9.png)

Left: plant cost of holding this valve's flow (v10 points, re-optimised, every limit held) with the interface price and the IPOPT optimum. Right: the valve characteristic with the 10 / 90 % opening lines and the plant optima of the disturbance cases.

## 10. Optimum (IPOPT)

Unit problem: min over the unit's flow of the interface price (step 7), bounded by the valid v10 range [6,018.7, 6,202.0] mol/s and the opening limits 10–90 %. IPOPT: F* = **6,109.84 mol/s** (plant x* = 6,110.33), ΔJ = -6.97e-05 USD/h, opening 60.0 %.

## 11. Verification

| Grid best F (mol/s) | Grid step | IPOPT − grid | Starts converged | Spread of the optima |
|---|---|---|---|---|
| 6,109.87 | 0.092 | 0.025 | 4/4 | 1.2e-08 |

## 12. Self-optimising control

Each candidate CV is held at its setpoint (an active limit with a back-off equal to its noise), shifted by its measurement error (benchmark noise as in Verheyleweghen & Jäschke: flow 1 %, temperature 1 K, low-side pressure 0.2 bar, high-side pressure 1 bar; a flow ratio carries √2 % (two flow transmitters); no candidate here is a low-side pressure), every other operating variable of the plant re-optimised, for the nominal case and four disturbances; loss = J − J*(d), every point checked with the site flash.

| CV | Setpoint | Noise | Valid points | Worst loss, no noise (USD/h) | Worst loss with noise (USD/h) | Worst per case: nominal / sw 3 °C / sw 9 °C / feed −10 % / feed +10 % | Mean (USD/h) | Not valid |
|---|---|---|---|---|---|---|---|---|
| SH:sr | 11.000 | 1.000 | 15/15 | 79.26 | 179.29 | 71.9 / 78.7 / 65.8 / 179.3 / 12.4 | 38.98 | — |
| R:F.sr | 0.592 | 0.008 | 12/15 | 0.60 | 33.58 | 2.2 / 4.8 / 5.2 / 33.6 / — | 4.58 | feed+10 +0, feed+10 +0.008367, feed+10 -0.008367 |
| F.sr | 6,110.327 | 61.103 | 12/15 | 213.61 | 213.61 | 1.1 / 3.1 / 3.4 / 213.6 / — | 46.01 | feed+10 +0, feed+10 +61.1, feed+10 -61.1 |

Candidates of this unit not yet run in the plant (SOC test open for them): sr.Ph.

Ranked by worst loss over candidates that are valid in every point: **SH:sr** 179.29 USD/h (no noise 79.26). Candidates with points that are not valid (the hold is infeasible there, or IPOPT found no verified optimum): F.sr (12/15), R:F.sr (12/15). Held as a flow the unit cannot follow a ±10 % feed change (feed −10 % 213.6, feed +10 % — USD/h); held as a ratio to the feed the worst loss is 33.58 USD/h.

**Control loops and tuning** (SIMC τ_c = θ against Ziegler–Nichols; `equipment/tools/tuning.py` for the FOPTD loops):

| Loop | Model | SIMC K_c / τ_I (s) | SIMC M_s | ZN K_c / τ_I (s) | ZN M_s |
|---|---|---|---|---|---|
| Superheat srRet (model/v10/results/dynamics.json, sh4) | k = -0.0141 K per (mol/s), τ = 133.9 s, θ = 0.30 s | -16,072.7 / 2.37 | 1.70 | -22,742.6 / 0.99 | 2.82 |

Two readings of the loop. (a) J&S structure: TC on the SR shell exit superheat → 25-PV-1282B (sh4 in model/v10/results/dynamics.json); the superheat is active (shadow price 27.95 USD/h per K, the largest of the four). (b) The tag reading: PC on the SR high pressure (sr.Ph active at 60 bar) → 25-PV-1282B, the superheat then held by the SR compressor speed. Both are active-constraint controls; step 12 gives the loss of each held alone. RGA of superheat SR ↔ jtSR −1.995 (model/v10/docs/08.md, older base): a negative RGA rules out closing the superheat loop on this valve while the other loops are closed in that structure, which supports reading (b). With the expander in line (unit 25) the valve becomes the split-range partner of the expander: the expander takes the base flow, the bypass trims.

## Open

Valve data are not public. Which variable the plant's PV-1282B controller holds (SR high pressure or the receiver pressure 25-VD-114 at about 3.1 barg, Havtil 2024 p. 9) is not stated in the public sources.

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Inlet S56: T, P, F | -155.00 °C, 57.500 bar a, 6,110.3 mol/s | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json |
| 2 | Composition N2/C1/C2/C3 | 0.0743 / 0.6488 / 0.2769 / 0.0000 | Partial | Jensen (2003) §3.1 p. 10, 50/40/10 wt % converted to mol % (CONTEXT §9); Havtil (2024) p. 9 gives 53/35/11 % without a basis |
| 3 | Outlet S58: T, P, vapour fraction | -158.97 °C, 2.326 bar a, 0.0654 | Partial | v10 mode I; outlet pressure = evaporator pressure + 0.2 bar |
| 4 | Subcooling at the inlet | 90.14 K | Partial | this unit, PR bubble point at the inlet pressure |
| 5 | Equation of state | Peng–Robinson | Confirmed | supervisor choice 28 Nov (CONTEXT §8); v10 choose("PR") |
| 6 | Cold-side pressure drop (valve outlet to evaporator) | 0.2 bar | Partial | Jensen & Skogestad (2006) p. 1570, J&S basis |
| 7 | Superheat limit downstream | ≥ 10 K | Partial | Jensen & Skogestad (2006), v10 dTsup; active in mode I |
| 8 | Seawater disturbance | 3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C) | Partial | thinkstep (2020) p. 51, PLAN §0; 6 K cooler approach [ASUMSI] |
| 9 | Feed disturbance | ±5 / ±10 % | Not yet | [ASUMSI] operating range |
| 10 | Electricity cost CE | 130.59 USD/h per MW shaft | Partial | plant.costs: fuel 9 USD/MMBtu, CO₂ 86.69 EUR/t, η_GT 0.42, η_motor 0.97 |
| 11 | Characteristic | equal percentage, R = 50 | Not yet | [ASUMSI] no vendor data public |
| 12 | Opening at the mode I flow | 60 % | Not yet | [ASUMSI] sizing choice |
| 13 | Kv (Cv) | 440.4 m³/h (509.1 US gpm) | Not yet | sized here from the two rows above |
| 14 | FL, FF | 0.90, 0.873 | Not yet | [ASUMSI] FL of a globe valve; FF from the IEC 60534-2-1 form with Kay pseudo-critical pressure |
| 15 | Choked ΔP / actual ΔP | 43.44 / 55.17 bar | Partial | this unit |
| 16 | Opening range over the disturbance cases | 57.3–64.7 % | Partial | this unit, step 4 |
| 17 | Opening limits | 10–90 % | Not yet | [ASUMSI] usual control range |
| 18 | Price curvature of the unit flow | 2.894e-04 USD/h per (mol/s)² | Partial | this unit, step 7 (v10 re-optimised) |
| 19 | Unit optimum F* (IPOPT) vs plant x* | 6,109.84 vs 6,110.33 mol/s | Partial | this unit, steps 10–11 |
| 20 | Best single CV of the unit (worst loss with noise) | SH:sr: 179.29 USD/h | Partial | this unit, step 12 (v10 re-optimised, 5 cases × 3 noise points) |
| 21 | Tag and function | 25-PV-1282B, let-down to 3.1 barg, parallel to 25-CT-101 | Confirmed | Havtil (2024), investigation report 2023/809, §4.1 p. 10 (context/papers/hammerfest-plant-sources.md) |
| 22 | SR high pressure | 60 bar a (limit, active) | Partial | v10 sr.Ph upper bound; Havtil (2024) p. 11: about 43 barg upstream of 25-CT-101 in a May 2023 snapshot |
