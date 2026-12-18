# Equipment 27 · lr-jt · LR JT valve

JT valve of the liquefaction refrigerant (LR). It lets the subcooled LR liquid from the tube side of the liquefaction SWHE (lchx) down to the shell pressure; the two-phase LR goes to the LR drum (lr-drum) and is distributed over the shell, where it boils and leaves superheated to the LR compressor (lr-k). v10: valve `lr`, flow F.lr (an operating variable). In v10's basis F.lr is not a free direction: at fixed values of the four free directions (SR1.T2, F.pr2, F.sr, LR.T2) the active constraints fix it, mainly lr.superheat ≥ 10 K together with the LR motor limit and LCHX.UA.

Files: `code/run.py` (runs the steps for this unit), shared code in `equipment/tools/ws2d/` (`valves.py` valve and expander model, `v10runs.py` plant runs on model v10, `steps.py` the twelve steps, `notes.py` and `readme.py` this page), `results/steps.json` (every number below), `results/fig_step9.png` (steps 9–11). Plant runs: `equipment/tools/ws2d/runs/*.json`. Basis: model v10 mode I, corrected base (`model/v10/results/mode_I_released.json`, J* = 18,219.95 USD/h, W = 139.519 MW), Peng–Robinson, stream map `equipment/00-plant-map/stream_map.json`.

## Results in one paragraph

5,605.2 mol/s of LR liquid, subcooled by 55.1 K, let down from 18.439 to 2.263 bar a: -93.48 °C, vapour fraction 0.0659, choked (flashing) flow. Sized at 60 % opening (Kv 1,085 m³/h), the valve stays at 57.5–61.8 % over seawater 3–9 °C and feed ±10 %. Its flow off the plant optimum costs ΔJ ≈ 3.50e-04·ΔF² USD/h (+2.45 USD/h at +1.5 %); IPOPT on the unit DOF returns 5,605.0 mol/s against x* = 5,605.2 mol/s (grid and four starts agree). Best single CV: SH:lr (worst loss 26.65 USD/h with noise). Loop: superheat of the LR return → lr-jt flow (SIMC).

## 1. Inputs

| Stream | Name | From | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|---|
| S43 | LR subcooled ke katup JT | lchx (tube LR) | lr-jt | -85.40 | 18.439 | 5,605.2 | 164.0 | L | 0.0000 | 0.0000 / 0.0912 / 0.8756 / 0.0332 |

Inlet state at the valve (v10 mode I): -85.40 °C, 18.439 bar a. Phase check: L (site flash); bubble point at the inlet pressure -30.31 °C, so the liquid is subcooled by **55.09 K**; bubble pressure at the inlet temperature 4.497 bar a. No vapour enters the valve. Liquid density 577.1 kg/m³ (PR).

## 2. Outputs

| Stream | Name | From | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|---|
| S44 | LR setelah katup JT | lr-jt | lr-drum | -93.48 | 2.263 | 5,605.2 | 164.0 | 2P | 0.0659 | 0.0000 / 0.0912 / 0.8756 / 0.0332 |

Isenthalpic flash at 2.263 bar a (unit model): -93.48 °C, vapour fraction 0.0659 (v10: -93.48 °C). Closure on the stream map: mass 0.0e+00 kg/s, energy -0.010 kW. Superheat of the vapour leaving the evaporator this valve feeds: 10.00 K (limit 10 K, active).

## 3. Model

Isenthalpic let-down, h(T₂, P₂, z) = h(T₁, P₁, z), phase split at P₂ from the PR flash (v10 row `lr.valve`). Flow through the valve (unit model, `valves.py`): Q = Kv·f(x)·√(ΔP_eff/(ρ/ρ_w)), ΔP_eff = min(P₁ − P₂, FL²(P₁ − FF·Pv)), FF = 0.96 − 0.28·√(Pv/Pc); f(x) = R^(x−1).

| Quantity | Value | Source |
|---|---|---|
| Volume flow at the inlet | 1,022.9 m³/h | v10 flow, PR density |
| ΔP across the valve | 16.176 bar | v10 mode I |
| Choked ΔP, FL²(P₁ − FF·Pv) | 11.750 bar (FF 0.875) | IEC 60534-2-1 form; FL 0.90 [ASUMSI] |
| Flow regime | choked (flashing) | ΔP > choked ΔP |
| Kv at 60 % opening [ASUMSI] | 1,084.6 m³/h (Cv 1,253.8 US gpm) | sized here |
| Characteristic | equal percentage, R = 50 [ASUMSI] | textbook default for JT/level service |
| Flow at 10 % / 90 % opening (same inlet) | 792.7 / 18,125.1 mol/s | f(x) = R^(x−1) |

## 4. Disturbances

Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C, warm-case start rule; feed ±5 / ±10 %), every operating variable of the plant re-optimised (v10, valid = site flash agrees):

| Case | J* (USD/h) | F (mol/s) | T₁ (°C) | P₁ (bar a) | P₂ (bar a) | Subcooling (K) | Opening (%) | T₂ (°C) | Vapour out | Superheat downstream (K) |
|---|---|---|---|---|---|---|---|---|---|---|
| nominal (sw 6 °C) | 18,220.0 | 5,605.2 | -85.40 | 18.439 | 2.263 | 55.1 | 60.0 | -93.48 | 0.0659 | 10.00 |
| seawater 3 °C | 17,640.8 | 5,667.4 | -85.65 | 17.888 | 2.251 | 53.9 | 60.7 | -93.69 | 0.0654 | 10.00 |
| seawater 9 °C | 18,832.1 | 5,540.3 | -85.14 | 19.036 | 2.276 | 56.3 | 59.2 | -93.27 | 0.0663 | 10.00 |
| feed −5 % | 17,035.1 | 5,550.3 | -85.49 | 19.238 | 2.305 | 57.1 | 59.1 | -93.30 | 0.0642 | 10.00 |
| feed +5 % | 19,461.7 | 5,659.7 | -85.26 | 17.725 | 2.227 | 53.1 | 60.9 | -93.61 | 0.0675 | 10.00 |
| feed −10 % | 15,907.4 | 5,448.4 | -85.35 | 20.594 | 2.361 | 60.2 | 57.5 | -92.92 | 0.0629 | 10.00 |
| feed +10 % | 20,833.4 | 5,813.7 | -82.47 | 17.937 | 2.368 | 50.9 | 61.8 | -91.45 | 0.0718 | 10.00 |

| Local disturbance (opening held at 60 %) | ΔF (%) | Vapour out | T₂ (°C) | Choked |
|---|---|---|---|---|
| P1+1bar | 3.40 | 0.0660 | -93.46 | yes |
| P1-1bar | -3.52 | 0.0657 | -93.50 | yes |
| T1+1K | -0.53 | 0.0691 | -92.96 | yes |
| T1-1K | 0.52 | 0.0627 | -94.01 | yes |
| P2+0.2bar | -0.00 | 0.0591 | -92.50 | yes |
| P2-0.2bar | -0.00 | 0.0729 | -94.55 | yes |

The inlet stays strongly subcooled in every case and the outlet two-phase; the opening follows the flow the plant needs. The LR flow is pinned by the LR motor (lr.motor active): it moves little with seawater and follows the feed.

## 5. Manipulated variable

Opening of lr-jt (equivalently F.lr through the characteristic; d ln F / dx = ln R = 3.91).

## 6. Controlled variables

Candidates: the superheat of the LR vapour leaving the shell (lr.superheat, active at 10 K; shadow price 5.61 USD/h per K); the flow; the flow as a ratio to the feed.

## 7. Objective

A valve does no work: J_unit(F) is the interface cost of its flow from v10 (flow held at x* + kδ, δ = 0.5 % of x*, every other operating variable re-optimised, as `optim/mfc/lossmap.py`).

Price of the unit's flow `F.lr` (x* = 5,605.2 mol/s, step δ = 28.03 mol/s, points k = −3 … 3, 7 valid): left branch ΔJ = 3.546e-04·e² + 1.359e-04·e, right branch 3.445e-04·e² + 1.430e-04·e (e = F − x*, USD/h, rms 0.0006 / 0.0006 USD/h).

| k | F (mol/s) | J (USD/h) | J − J* (USD/h) | Solve path |
|---|---|---|---|---|
| -3 | 5,521.1 | 18,222.448 | 2.495 | rebuild |
| -2 | 5,549.1 | 18,221.058 | 1.106 | fast |
| -1 | 5,577.2 | 18,220.228 | 0.276 | fast |
| 0 | 5,605.2 | 18,219.952 | 0.000 | base |
| 1 | 5,633.2 | 18,220.226 | 0.274 | fast |
| 2 | 5,661.2 | 18,221.043 | 1.091 | fast |
| 3 | 5,689.3 | 18,222.399 | 2.447 | fast |

Wide sweep (the flow held at x*(1 ± 2 … 35 %), outward from the optimum with warm starts): valid from -35 % to 5 %.

| Flow / x* − 1 | F (mol/s) | Valid | J − J* (USD/h) | Opening (%) | Limits that change |
|---|---|---|---|---|---|
| -35 % | 3,643.4 | yes | — | — | — |
| -20 % | 4,484.1 | yes | 437.64 | 55.1 | pr.motor+, −lr.motor+, −sr.Ph+ |
| -10 % | 5,044.7 | yes | 137.62 | 57.0 | lr.Pl-, −lr.motor+, −lr.superheat- |
| -5 % | 5,324.9 | yes | 28.28 | 57.1 | — |
| -2 % | 5,493.1 | yes | 4.45 | 58.9 | — |
| 0 % | 5,605.2 | yes | 0.00 | 60.0 | −LCHX.UA+, −NGPC-LP.UA+, −NGPC-MP.UA+, −SCHX.UA+, −Tng4+, −lr.motor+, −lr.superheat-, −pr.cond-, −pr1.superheat-, −pr2.superheat-, −sr.Ph+, −sr.superheat- |
| 2 % | 5,717.3 | yes | 4.37 | 61.1 | — |
| 5 % | 5,885.4 | yes | — | — | — |

## 8. Constraints

Opening 10–90 % [ASUMSI] (flow 793–18,125 mol/s at the mode I inlet state); liquid at the inlet (55.1 K subcooled); two-phase outlet; superheat ≥ 10 K at the shell exit (active, held in every v10 point); LR motor 32 MW shaft (active in v10).

## 9. Contour and cost curve

![steps 9-11](results/fig_step9.png)

Left: plant cost of holding this valve's flow (v10 points, re-optimised, every limit held) with the interface price and the IPOPT optimum. Right: the valve characteristic with the 10 / 90 % opening lines and the plant optima of the disturbance cases.

## 10. Optimum (IPOPT)

Unit problem: min over the unit's flow of the interface price (step 7), bounded by the valid v10 range [5,521.1, 5,689.3] mol/s and the opening limits 10–90 %. IPOPT: F* = **5,604.99 mol/s** (plant x* = 5,605.18), ΔJ = -1.30e-05 USD/h, opening 60.0 %.

## 11. Verification

| Grid best F (mol/s) | Grid step | IPOPT − grid | Starts converged | Spread of the optima |
|---|---|---|---|---|
| 5,605.01 | 0.084 | 0.024 | 4/4 | 4.7e-10 |

## 12. Self-optimising control

Each candidate CV is held at its setpoint (an active limit with a back-off equal to its noise), shifted by its measurement error (benchmark noise as in Verheyleweghen & Jäschke: flow 1 %, temperature 1 K, low-side pressure 0.2 bar, high-side pressure 1 bar; a flow ratio carries √2 % (two flow transmitters); no candidate here is a low-side pressure), every other operating variable of the plant re-optimised, for the nominal case and four disturbances; loss = J − J*(d), every point checked with the site flash.

| CV | Setpoint | Noise | Valid points | Worst loss, no noise (USD/h) | Worst loss with noise (USD/h) | Worst per case: nominal / sw 3 °C / sw 9 °C / feed −10 % / feed +10 % | Mean (USD/h) | Not valid |
|---|---|---|---|---|---|---|---|---|
| SH:lr | 11.000 | 1.000 | 15/15 | 12.27 | 26.65 | 12.3 / 11.8 / 12.9 / 6.4 / 26.6 | 7.05 | — |
| F.lr | 5,605.179 | 56.052 | 15/15 | 135.02 | 135.02 | 1.1 / 4.7 / 5.9 / 135.0 / 59.8 | 27.24 | — |
| R:F.lr | 0.543 | 0.008 | 12/15 | 271.37 | 706.02 | 2.2 / 6.7 / 8.8 / 706.0 / — | 88.40 | feed+10 +0, feed+10 +0.007676, feed+10 -0.007676 |

Ranked by worst loss over candidates that are valid in every point: **SH:lr** 26.65 USD/h (no noise 12.27); **F.lr** 135.02 USD/h (no noise 135.02). Candidates with points that are not valid (the hold is infeasible there, or IPOPT found no verified optimum): R:F.lr (12/15). Held as a flow the unit cannot follow a ±10 % feed change (feed −10 % 135.0, feed +10 % 59.8 USD/h); held as a ratio to the feed the worst loss is 706.02 USD/h.

**Control loops and tuning** (SIMC τ_c = θ against Ziegler–Nichols; `equipment/tools/tuning.py` for the FOPTD loops):

| Loop | Model | SIMC K_c / τ_I (s) | SIMC M_s | ZN K_c / τ_I (s) | ZN M_s |
|---|---|---|---|---|---|
| Superheat lrRet (model/v10/results/dynamics.json, sh3) | k = -0.0260 K per (mol/s), τ = 56.9 s, θ = 0.28 s | -3,956.5 / 2.21 | 1.70 | -5,604.4 / 0.92 | 2.81 |

Loop: TC on the LR shell exit superheat → lr-jt (sh3 in model/v10/results/dynamics.json). The superheat is an active constraint: control it with a back-off equal to the measurement noise (1 K). RGA of the pairing superheat LR ↔ jtLR 0.764 (model/v10/docs/08.md, older base).

## Open

Valve data (Cv, characteristic, FL) are not public; the openings scale with them.

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Inlet S43: T, P, F | -85.40 °C, 18.439 bar a, 5,605.2 mol/s | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json |
| 2 | Composition N2/C1/C2/C3 | 0.0000 / 0.0912 / 0.8756 / 0.0332 | Partial | Jensen (2003) Table E.1 p. 54, 90/5/5 wt % converted to mol % (CONTEXT §9); held fixed in v10 |
| 3 | Outlet S44: T, P, vapour fraction | -93.48 °C, 2.263 bar a, 0.0659 | Partial | v10 mode I; outlet pressure = evaporator pressure + 0.2 bar |
| 4 | Subcooling at the inlet | 55.09 K | Partial | this unit, PR bubble point at the inlet pressure |
| 5 | Equation of state | Peng–Robinson | Confirmed | supervisor choice 28 Nov (CONTEXT §8); v10 choose("PR") |
| 6 | Cold-side pressure drop (valve outlet to evaporator) | 0.2 bar | Partial | Jensen & Skogestad (2006) p. 1570, J&S basis |
| 7 | Superheat limit downstream | ≥ 10 K | Partial | Jensen & Skogestad (2006), v10 dTsup; active in mode I |
| 8 | Seawater disturbance | 3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C) | Partial | thinkstep (2020) p. 51, PLAN §0; 6 K cooler approach [ASUMSI] |
| 9 | Feed disturbance | ±5 / ±10 % | Not yet | [ASUMSI] operating range |
| 10 | Electricity cost CE | 130.59 USD/h per MW shaft | Partial | plant.costs: fuel 9 USD/MMBtu, CO₂ 86.69 EUR/t, η_GT 0.42, η_motor 0.97 |
| 11 | Characteristic | equal percentage, R = 50 | Not yet | [ASUMSI] no vendor data public |
| 12 | Opening at the mode I flow | 60 % | Not yet | [ASUMSI] sizing choice |
| 13 | Kv (Cv) | 1,084.6 m³/h (1,253.8 US gpm) | Not yet | sized here from the two rows above |
| 14 | FL, FF | 0.90, 0.875 | Not yet | [ASUMSI] FL of a globe valve; FF from the IEC 60534-2-1 form with Kay pseudo-critical pressure |
| 15 | Choked ΔP / actual ΔP | 11.75 / 16.18 bar | Partial | this unit |
| 16 | Opening range over the disturbance cases | 57.5–61.8 % | Partial | this unit, step 4 |
| 17 | Opening limits | 10–90 % | Not yet | [ASUMSI] usual control range |
| 18 | Price curvature of the unit flow | 3.496e-04 USD/h per (mol/s)² | Partial | this unit, step 7 (v10 re-optimised) |
| 19 | Unit optimum F* (IPOPT) vs plant x* | 5,604.99 vs 5,605.18 mol/s | Partial | this unit, steps 10–11 |
| 20 | Best single CV of the unit (worst loss with noise) | SH:lr: 26.65 USD/h | Partial | this unit, step 12 (v10 re-optimised, 5 cases × 3 noise points) |
