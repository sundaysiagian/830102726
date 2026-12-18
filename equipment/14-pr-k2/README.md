# Equipment 14 · pr-k2 · PR compressor, MP/HP casing (section) with the side-stream mixing point

MP/HP section of the PR compressor with the side-stream mixing point: the LP section's discharge (S37) and the MP vapour from the MP suction drum (S36) mix in the side inlet (S38) and are compressed to the condenser pressure P_PR,h (S11 to pr-c1). Driven with pr-k1 by the PR motor pr-m (one shaft, SATE 2007: one casing, side stream).

Files: `code/run.py` (runs the steps for this casing), shared code in `equipment/tools/ws2b/` (`comp.py` casing model, map and unit NLP; `v10runs.py` plant runs on model v10; `steps.py` the twelve steps; `readme.py` this page), `results/steps.json` (every number below), `results/fig_step9.png` (steps 9–11). Plant runs: `equipment/tools/ws2b/runs/*.json`. Basis: model v10 mode I, corrected base (`model/v10/results/mode_I_released.json`, J* = 18,219.95 USD/h, W = 139.519 MW), Peng–Robinson, stream map `equipment/00-plant-map/stream_map.json`.

## 1. Inputs

| Stream | Name | From | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Q (m³/s) | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|
| S37 | Discharge casing LP | pr-k1 | 24.85 | 8.561 | 5,447.0 | 184.3 | V | 14.30 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |
| S36 | Uap PR MP ke side inlet casing HP | pr-sd-mp | -1.33 | 8.561 | 9,529.4 | 322.4 | V | 22.07 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |

Mixing point inside the casing (side inlet): S38 8.30 °C, 8.561 bar a, 14,976.4 mol/s, 36.42 m³/s, vapour. Energy balance F₃₈h₃₈ = F₃₇h₃₇ + F₃₆h₃₆ (v10 `PR.mixbal`).

Suction state: vapour, superheat 19.63 K above the dew point at 8.561 bar a (dew point -11.33 °C).

## 2. Outputs

| Stream | Name | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Q (m³/s) |
|---|---|---|---|---|---|---|---|---|
| S11 | Discharge kompresor PR | pr-c1 | 68.20 | 23.979 | 14,976.4 | 506.7 | V | 14.52 |

Closure on the stream map: mass 5.7e-14 kg/s; energy (F h out − Σ F h in − W) -0.090 kW. Shaft power 40.856 MW, motor electric power 42.120 MWe at η_motor 0.97 [ASUMSI].

## 3. Model

Isentropic compression with a constant isentropic efficiency, Peng–Robinson (same equations as v10, `optim/mfc/mfc.py` `comp`):

- s(T₂ₛ, P₂, z) = s(T₁, P₁, z); h₂ = h₁ + (h₂ₛ − h₁)/ηₛ; W = F (h₂ − h₁); P_e = W / 0.97 [ASUMSI];
- suction volume Q₁ = F Z₁ R T₁ / P₁; polytropic head (Schultz 1962, correction factor 1) n = ln(P₂/P₁)/ln(v₁/v₂), H_p = n/(n−1)(P₂v₂ − P₁v₁)/M;
- cost of electricity CE = 130.59 USD/h per MW shaft (plant.costs: fuel 9 USD/MMBtu [ASUMSI], CO₂ 86.69 EUR/t × 1.10, η_GT 0.42 NTNU TEP10 slides, η_motor 0.97 [ASUMSI]).

| Quantity | This casing | v10 / source |
|---|---|---|
| Shaft power W (MW) | 40.8559 | 40.8559 (v10); model − v10 = -0.025 kW |
| Discharge T₂ (°C) | 68.20 | 68.20 (v10) |
| Pressure ratio | 2.801 | — |
| Suction volume Q₁ (m³/s) | 36.42 | 36 m³/s is the train inlet (SATE 2007); this section's suction is 36.42 m³/s |
| Polytropic head H_p (kJ/kg) | 67.0 | 135 kJ/kg for both PR sections (SATE 2007); PR1 + PR2 = 133.1 kJ/kg (-1.4 %) |
| Polytropic efficiency (from ηₛ 0.82) | 0.831 | — |
| Mass flow (kg/s) | 506.7 | — |

Efficiency sensitivity at the base inlet and pressures (casing alone):

| ηₛ | W (MW) | P_e (MWe) | T₂ (°C) | Cost (USD/h) |
|---|---|---|---|---|
| 0.75 | 44.669 | 46.051 | 71.63 | 5,833.4 |
| 0.82 | 40.856 | 42.120 | 68.20 | 5,335.4 |
| 0.90 | 37.224 | 38.376 | 64.94 | 4,861.2 |

Plant level (v10 re-optimised, every casing at the same ηₛ): ηₛ 0.82 gives 139.52 MW; ηₛ 0.90 gives 126.29 MW, this casing 34.289 MW, against Mosbergvik (2007), Oil & Gas Journal 105(14): 127,000 kW for 4.3 Mtpa; ηₛ 0.75 (Jensen 2003, pp. 17–18) gives 153.85 MW, this casing 48.186 MW. The 0.82 value [ASUMSI] stays the basis (v10); 0.90 matches the public 127 MW.

Compressor map **[ASUMSI]** (no Snøhvit map is public): constant-speed curve H/(H_d n²) = 1 + 0.35(1 − q) − 0.55(1 − q)², q = (Q₁/Q_d)/n, n = N/N_d; surge at q = 0.70, stonewall at q = 1.30, surge control line at 10 % margin, speed 3,300–3,800 rpm (SATE 2007 normal operating speed). Anchors: Q_d = 36.81 m³/s (SATE 2007 precooling flow 36 m³/s scaled by the v10 ratio of this suction to the LP suction); the v10 point at 3,600 rpm gives H_d = 66.8 kJ/kg. On this map the v10 point sits at q = 0.990, surge margin 29.3 %, stonewall margin 31.4 %. The map sets speed, surge and stonewall; ηₛ stays at the v10 value along it.

## 4. Disturbances

Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C; feed flow ±5 / ±10 %), every operating variable of the plant re-optimised (v10, valid = site flash agrees):

| Case | J* (USD/h) | P₁ (bar) | P₂ (bar) | F (mol/s) | T₁ (°C) | W (MW) | N (rpm) | Surge margin (%) | Motor load (% of limit) | Machine limits active |
|---|---|---|---|---|---|---|---|---|---|---|
| nominal | 18,220.0 | 8.561 | 23.979 | 14,976 | 8.30 | 40.856 | 3,600 | 29.3 | 85.4 | sr.Ph+, lr.motor+ |
| Tsw9 | 17,640.8 | 8.310 | 22.474 | 14,364 | 7.16 | 37.781 | 3,537 | 29.6 | 79.2 | sr.Ph+, lr.motor+ |
| Tsw15 | 18,832.1 | 8.832 | 25.551 | 15,639 | 9.50 | 44.080 | 3,658 | 29.1 | 91.9 | sr.Ph+, lr.motor+ |
| feed-5 | 17,035.1 | 9.051 | 23.979 | 14,125 | 9.64 | 36.284 | 3,456 | 23.8 | 76.3 | sr.Ph+, lr.motor+ |
| feed+5 | 19,461.7 | 8.102 | 23.979 | 15,835 | 6.98 | 45.705 | 3,754 | 34.0 | 94.9 | sr.Ph+, lr.motor+ |
| feed-10 | 15,907.4 | 9.594 | 23.979 | 13,251 | 11.09 | 31.849 | 3,317 | 17.3 | 67.5 | sr.Ph+, lr.motor+ |
| feed+10 | 20,833.4 | 8.085 | 23.979 | 16,631 | 6.98 | 48.117 | 3,796 | 36.6 | 100.0 | sr.Ph+, pr.motor+, lr.motor+ |

Suction-condition disturbances on the casing alone (flow and discharge pressure held):

| Case | ΔW (kW) | T₂ (°C) | Q₁ (m³/s) | N (rpm) | Surge margin (%) |
|---|---|---|---|---|---|
| T1+5K | 1,035.4 | 73.20 | 37.31 | 3,651 | 30.0 |
| T1-5K | -1,050.4 | 63.21 | 35.52 | 3,548 | 28.5 |
| P1+0.2bar | -1,104.5 | 66.96 | 35.48 | 3,545 | 28.5 |
| P1-0.2bar | 1,136.9 | 69.47 | 37.41 | 3,657 | 30.0 |

Seawater 3 → 9 °C moves this casing from 37.781 to 44.080 MW and from 3,537 to 3,658 rpm on the map; surge margin 29.6 → 29.1 %. One shaft: the speed each casing needs on its own map at the disturbed points differs from the PR1 speed by nominal 0 rpm, Tsw9 18 rpm, Tsw15 -27 rpm, feed-5 -43 rpm, feed+5 28 rpm, feed-10 -122 rpm, feed+10 39 rpm (v10 treats the two casings' powers as independent; on one shaft the plant moves the intermediate pressure to match the speeds).

## 5. Manipulated variable

speed setpoint of the variable-speed drive (motor pr-m). At the base: 3,600 rpm; at fixed suction state and discharge pressure, +1 % speed passes 1,067.0 mol/s more and takes 2.911 MW more shaft power (map). Shares the PR train speed with pr-k1 (see equipment 13). The mixing point has no MV; its outlet follows the two inlet flows.

## 6. Controlled variables

| Candidate CV | Value at the base |
|---|---|
| Suction pressure P₁ (bar a) | 8.561 |
| Discharge pressure P₂ (bar a) | 23.979 |
| Flow F (mol/s) | 14,976.5 |
| Suction volume Q₁ (m³/s) | 36.42 |
| Surge margin (%) [ASUMSI map] | 29.3 |
| Speed (rpm) [ASUMSI map] | 3,600 |
| Shaft power (MW) | 40.856 |
| Discharge temperature (°C) | 68.20 |

Candidates: P_PR,m (suction), P_PR,h (discharge), the total PR flow, the pressure ratio, the mixed suction temperature, the discharge temperature, the PR train power.

## 7. Objective

J_unit(P₂) = CE · W(P₂; inlet) + price(P₂). The price of an interface variable x is read from v10: x is held at x* + kδ, every other operating variable of the plant is re-optimised (as `optim/mfc/lossmap.py`), and the cost of the rest of the plant J_rest = J* − CE · W_casing is fitted with a quadratic through the points with |k| ≤ 2 (at least 3 points). Slope = local price; curvature = how fast it changes.

| Role | Variable | Step δ | Valid points | Plant J*: slope / curvature | Rest of plant: slope / curvature | dW_casing/dx (MW) |
|---|---|---|---|---|---|---|
| outlet | pr.Ph | 0.2500 | 5/5 (one side) | 218.26 / -9.0 | 5.51 / -0.3 | 1.6291 |
| inlet | pr.Pm | 0.2500 | 7/7 | -1.22 / 124.5 | 614.69 / 33.0 | -4.7163 |
| flow | F.pr1+F.pr2 | too few valid points |  |  |  |  |

Units: USD/h per bar (per mol/s for flows) and per bar² (per (mol/s)²).

P_PR,h is held by the condensation limit (pr.cond: the PR must leave the condenser fully liquid at the seawater temperature); only the side above the limit is feasible, so the price is one-sided. Its slope 218.3 USD/h per bar agrees with the v10 shadow price of pr.cond, 218.3 USD/h per bar. The mixing point is part of this unit: F₃₈h₃₈ = F₃₇h₃₇ + F₃₆h₃₆ gives 8.30 °C at the base.

## 8. Constraints

| Constraint | Value | Limit | Margin | Active in the plant (shadow price) |
|---|---|---|---|---|
| Motor pr-m (shaft rating, IEC 60034-1 §5.5.3), shared with PR1 | 55.488 MW | 65 MW | 9.512 MW | no (PR motor at 85.4 % of 65 MW) |
| Surge margin [ASUMSI] | 29.3 % | ≥ 10 % | 19.3 points | no |
| Stonewall q ≤ 1.30 [ASUMSI] | 0.990 | 1.30 | 0.310 | no |
| Speed (rpm) | 3,600 | 3,300–3,800 | — | no |
| Discharge temperature [ASUMSI] | 68.2 °C | ≤ 150 °C | 81.8 K | no |
| Suction superheat | 19.63 K | ≥ 10 K | — | mixed suction 19.63 K above the MP dew point; the MP vapour itself is at 10 K (pr1.superheat, 7.11 USD/h per K) |

Discharge pressure lower bound: pr.cond, P_PR,h ≥ 23.979 bar a at Tsw 12 °C (active, plant constraint). PR motor limit shared with pr-k1 (W_PR1 held at its base value in the unit problem).

## 9. Contour and cost curve

![steps 9-11](results/fig_step9.png)

Left: unit cost on the casing's own DOF (P₂, equivalently speed) over 23.979–24.979 bar a, the range of the v10 points behind the price; circles: plant J*(P₂) from v10; lines where a constraint crosses. Right: unit cost over P₂ and the loop flow (inlet following P₂ as in v10), with every constraint line that falls in the window (motor, surge control line, stonewall, speed limits, 150 °C) and the unit optimum for each flow.

## 10. Optimum (IPOPT)

| Unit problem | P₂* (bar a) | W (MW) | N (rpm) | Surge margin (%) | Active | Plant cost of this P₂ (USD/h, v10 fit) |
|---|---|---|---|---|---|---|
| fixed inlet | 23.9787 | 40.856 | 3,600 | 29.3 | P2_lb | 0.00 |
| inlet response | 23.9787 | 40.856 | 3,600 | 29.3 | P2_lb | 0.00 |

With its inlet held at the v10 values and the quadratic interface price, the casing alone goes to P₂ = 23.979 bar a (the condensation limit pr.cond, where the price range starts); the plant pays 0.00 USD/h for that pressure (v10 fit). The fixed-inlet cost misses that the casing's own flow and suction state move with P₂ (dF/dP₂ = -17.6 mol/s per bar, dP₁/dP₂ = 0.0068, dT₁/dP₂ = 0.035 K per bar along the v10 points), and those moves are set by the rest of the plant: the casing and the rest are not separable on P₂ (4 Dec rule), as the loop studies found for the loops (model/v10/results/loop_*_coupling.json). With the inlet following P₂ as in v10, the unit optimum is P₂ = 23.9787 bar a against the plant value 23.9787 bar a (plant cost 0.000 USD/h; rms of the price fit 0.00 USD/h). P_PR,h is set by the plant: the condensation limit pr.cond holds it.

## 11. Verification

| Unit problem | Grid best P₂ (bar a) | Grid step (bar) | |IPOPT − grid| (bar) | Starts converged | Spread of the optima (bar) |
|---|---|---|---|---|---|
| fixed inlet | 23.9787 | 0.0167 | 0.0000 | 4/4 | 0.00000 |
| inlet response | 23.9787 | 0.0167 | 0.0000 | 4/4 | 0.00000 |

The unit problem is bounded below by pr.cond: the price range starts at the limit.

## 12. Self-optimising control

Each candidate CV of the casing is held at its nominal value, shifted by its measurement error (benchmark noise: flow 1 %, temperature 1 K, low-side pressure 0.2 bar, high-side pressure 1 bar, shaft power 1 % [ASUMSI]), while every other operating variable of the plant is re-optimised, for the nominal case and four disturbances (seawater 3 and 9 °C, feed ±10 %); loss = J − J*(d). Every point is checked with the site flash; a point counts only if IPOPT converged to its full tolerance and the LNG is at −155 °C (a colder LNG is never optimal, so such a point is a poor local solution). Units of the CVs: temperatures in K, pressures bar a, flows mol/s, powers MW shaft; R:x = flow x divided by the feed flow.

| CV | Setpoint | Noise | Valid points | Worst loss, no noise (USD/h) | Worst loss with noise (USD/h) | Worst per case: nominal / sw 3 °C / sw 9 °C / feed −10 % / feed +10 % | Mean (USD/h) | Not valid |
|---|---|---|---|---|---|---|---|---|
| PR.Tmix | 281.449 | 1.000 | 15/15 | 24.29 | 36.57 | 1.6 / 7.0 / 8.3 / 36.6 / 12.2 | 7.69 | — |
| pr.Pm | 8.561 | 0.200 | 15/15 | 55.64 | 75.13 | 2.5 / 12.4 / 14.1 / 75.1 / 45.3 | 21.06 | — |
| PR2.T2 | 341.354 | 1.000 | 7/15 | 39.29 | 54.02 | 9.6 / 53.6 / — / 54.0 / — | 31.63 | nominal -1, Tsw15 +0, Tsw15 +1, Tsw15 -1 … |
| F.pr1+F.pr2 | 14,976.453 | 149.765 | 4/15 | 153.80 | 217.54 | 0.0 / — / 217.5 / — / — | 118.97 | nominal +150, nominal -150, Tsw9 +0, Tsw9 +150 … |
| R:F.pr1+F.pr2 | 1.450 | 0.021 | 7/15 | 153.80 | 250.72 | 0.0 / — / 250.7 / 0.9 / 85.4 | 86.20 | nominal +0.0205, nominal -0.0205, Tsw9 +0, Tsw9 +0.0205 … |
| pr.Ph/pr.Pm | 2.801 | 0.134 | 12/15 | 23.41 | 301.86 | 11.0 / 5.3 / 87.2 / 301.9 / 77.8 | 43.68 | Tsw9 +0.134, feed-10 +0, feed-10 -0.134 |
| W:PR1+PR2 | 55.488 | 0.555 | 8/15 | 523.07 | 523.07 | 2.9 / 124.7 / — / 523.1 / — | 164.78 | Tsw15 +0, Tsw15 +0.555, Tsw15 -0.555, feed-10 +0.555 … |
| pr.Ph | 23.979 | 1.000 | 8/15 | 326.68 | 532.69 | 213.8 / 532.7 / — / 186.8 / 0.0 | 171.48 | nominal -1, Tsw15 +0, Tsw15 +1, Tsw15 -1 … |

CVs at a plant limit (one noise side infeasible in every case; the setpoint is backed off by one noise step, the loss with noise is extrapolated linearly to two steps from the limit):

| CV | Limit side | Worst loss at the backed-off setpoint (USD/h) | Worst with noise, extrapolated (USD/h) |
|---|---|---|---|
| pr.Ph | lower | 532.69 | 738.69 |

Ranked by worst loss over the points that are all valid: **PR.Tmix** 36.57 USD/h (no noise 24.29); **pr.Pm** 75.13 USD/h (no noise 55.64). Candidates with points that are not valid (the hold is infeasible there, e.g. beyond a plant limit, or IPOPT found no verified optimum on the fast path or after a rebuild): PR2.T2 (7/15), F.pr1+F.pr2 (4/15), R:F.pr1+F.pr2 (7/15), pr.Ph/pr.Pm (12/15), W:PR1+PR2 (8/15), pr.Ph (8/15). A casing flow held at its nominal value cannot follow a ±10 % feed change (F.pr1+F.pr2: feed −10 % —, feed +10 % — USD/h, blank = not valid); held as a ratio to the feed (ratio control, R:F.pr1+F.pr2) the worst loss is 250.72 USD/h (7/15 valid). This is the casing's own SOC: one CV of the casing held, the rest of the plant optimal; the plant-level CV set for the four free directions is chosen together (model/v10/results/loop_*_soc.json, WS4). P_PR,h is at the condensation limit pr.cond, and that limit moves with the seawater temperature (warmer seawater needs a higher condensing pressure): P_PR,h held at its nominal value is infeasible at seawater 9 °C and loses 533 USD/h at 3 °C. The active constraint itself is the CV: keep the PR just fully condensed at the condenser outlet (subcooling or bubble-point margin at the accumulator, with the back-off of its measurement error priced by pr.cond, 218 USD/h per bar), not a fixed pressure.

**Control loops and tuning** (FOPTD models, SIMC τ_c = θ against Ziegler–Nichols; `equipment/tools/tuning.py`):

| Loop | k | τ (s) | θ (s) | SIMC K_c / τ_I (s) | SIMC M_s | ZN K_c / τ_I (s) | ZN M_s |
|---|---|---|---|---|---|---|---|
| Speed → suction pressure (bar per % speed) | -0.1281 | 0.88 | 1.50 | -2.283 / 0.88 | 1.59 | -5.767 / 3.53 | 1.96 |
| Anti-surge: recycle valve → suction flow | 1.0000 | 1.00 | 0.30 | 1.667 / 1.00 | 1.59 | 2.651 / 0.90 | 2.33 |
| Motor power limiter: speed setpoint → shaft power (MW per % speed) | 2.8694 | 2.00 | 0.50 | 0.697 / 2.00 | 1.59 | 1.088 / 1.53 | 2.37 |

Suction model: C dP₁/dt = F_in − F_c(N, P₁, P₂), C = V/(Z R T₁) = 7,205 mol/bar for V = 150 m³ [ASUMSI: suction drum, header and vapour space]; ∂F_c/∂P₁ = 8,212 mol/s per bar at fixed speed (map) gives τ = 0.88 s; F_in held (no evaporator self-regulation, the conservative case); delay 1.0 s drive speed loop + 0.5 s transmitter [ASUMSI]. Anti-surge: recycle valve gain 1, τ 1.0 s, θ 0.3 s [ASUMSI]. Power limiter: τ 2.0 s, θ 0.5 s [ASUMSI].

Speed loop as in 13 (one PR train speed). The discharge pressure is not a speed CV: it sits at the condensation limit, which the condenser (seawater) and the PR inventory set; a pressure controller on the accumulator holds it with the back-off of the 1-bar high-side error, priced by pr.cond. Anti-surge on the HP section: recycle from the condenser inlet to the MP suction drum. Power limiter on the PR motor power as in 13.

## Motor pr-m

Variable-speed electric motor, rating 65 MW at the shaft (Siemens Energy (2020), All-electric LNG maximizes process control in the Arctic, p. 1 (context/papers/README.md); SATE 2007 'Driver rating' 65 MWe, read as shaft power per IEC 60034-1:2004 clause 5.5.3: rated output = mechanical power at the shaft (context/papers/README.md)); efficiency 0.97 [ASUMSI], so the electric limit is 67.01 MWe. It drives PR1 + PR2; the limit is W_shaft of the whole train ≤ rating. Control: speed controller (SC) on the drive, power controller (JC) as the override (step 12). Electricity from the power island (5 × LM6000, η_GT 0.42), outside System 25: it enters only as the fuel and CO₂ cost in J. At feed +10 % the PR motor reaches its limit too (pr.motor active in v10).

| Case | Shaft load (MW) | Electric (MWe) | % of limit |
|---|---|---|---|
| nominal | 55.488 | 57.204 | 85.4 |
| Tsw9 | 51.471 | 53.063 | 79.2 |
| Tsw15 | 59.749 | 61.597 | 91.9 |
| feed-5 | 49.597 | 51.131 | 76.3 |
| feed+5 | 61.672 | 63.580 | 94.9 |
| feed-10 | 43.876 | 45.233 | 67.5 |
| feed+10 | 65.000 | 67.010 | 100.0 |

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Inlet S37: T, P, F | 24.85 °C, 8.561 bar a, 5,447.0 mol/s | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json |
| 2 | Inlet S36: T, P, F | -1.33 °C, 8.561 bar a, 9,529.4 mol/s | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json |
| 3 | Composition N2/C1/C2/C3 | 0.0000 / 0.0000 / 0.7314 / 0.2686 | Partial | Jensen (2003) Table E.1 wt % converted to mol % (CONTEXT §9); held fixed in v10 |
| 4 | Outlet S11: T, P | 68.20 °C, 23.979 bar a | Partial | v10 mode I; the pressure is a plant optimum |
| 5 | Shaft power | 40.856 MW | Partial | v10 mode I at ηₛ 0.82 |
| 6 | Total polytropic head | 133.1 kJ/kg (SATE 135) | Confirmed | Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md), precooling, both sections; agreement -1.4 % |
| 7 | Equation of state | Peng–Robinson | Confirmed | Pak Risvan 28 Nov (CONTEXT §8); v10 choose("PR") |
| 8 | Isentropic efficiency ηₛ | 0.82 (sensitivity 0.75 / 0.90) | Not yet | [ASUMSI] v10; Jensen (2003, pp. 17–18) 0.75; Jensen & Skogestad (2006) 0.90; at 0.90 the plant needs 126.3 MW vs Mosbergvik (2007), Oil & Gas Journal 105(14): 127,000 kW for 4.3 Mtpa |
| 9 | Motor efficiency | 0.97 | Not yet | [ASUMSI] v10 plant.MOTOR |
| 10 | PR motor rating (shaft) | 65 MW | Partial | Siemens Energy (2020), All-electric LNG maximizes process control in the Arctic, p. 1 (context/papers/README.md); Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md) ("Driver rating (MWe)"); read as shaft power per IEC 60034-1:2004 clause 5.5.3: rated output = mechanical power at the shaft (context/papers/README.md) |
| 11 | PR motor load at the base | 55.488 MW shaft, 57.204 MWe (Statoil 2002: 57 MW) | Partial | Statoil (2002), Hammerfest LNG Energianlegg konsekvensutredning, p. 18 Table 2.1 (context/sources-gpt-v08/sources.md, ST02); early electrical design entries |
| 12 | Cost of electricity | 130.59 USD/h per MW shaft | Partial | v10 plant.costs (fuel 9 USD/MMBtu [ASUMSI], CO₂ 86.69 EUR/t, η_GT 0.42 NTNU TEP10 slides) |
| 13 | Compressor map (curve, surge 0.70, stonewall 1.30, 10 % surge control margin) | dimensionless, anchored at v10 and SATE flow | Not yet | [ASUMSI] typical multistage centrifugal curve; no Snøhvit map is public (CONTEXT §6) |
| 14 | Speed range | 3,300–3,800 rpm (v10 point at 3,600 rpm) | Partial | Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md) "Normal operating speed"; placing v10 at 3,600 rpm is [ASUMSI] |
| 15 | Discharge temperature limit | 150 °C | Not yet | [ASUMSI] typical limit for seals and impeller material; not binding |
| 16 | Suction superheat ≥ 10 K | 10 K | Partial | Jensen & Skogestad (2006), v10 constraint |
| 17 | Seawater range | 3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C) | Partial | thinkstep (2017) p. 51; 6 K cooler approach [ASUMSI] (PLAN §0) |
| 18 | Measurement noise for SOC | flow 1 %, T 1 K, low-side P 0.2 bar, high-side P 1 bar, power 1 % | Partial | Verheyleweghen & Jäschke benchmark levels (CONTEXT §5); power 1 % [ASUMSI] |
| 19 | Suction volume for the dynamic model | 150 m³ | Not yet | [ASUMSI] drum, header, vapour space |
| 20 | Drive and transmitter delays; recycle valve; power dynamics | 1.0 + 0.5 s; τ 1.0 s, θ 0.3 s; τ 2.0 s, θ 0.5 s | Not yet | [ASUMSI] |
| 21 | Interface price of P₂ (plant J*: slope, curvature) | 218.26 USD/h/bar, -9.0 USD/h/bar² | Partial | v10, 5 valid held-P₂ points (equipment/tools/ws2b/runs/prices.json) |
| 22 | Unit optimum P₂ (inlet response) | 23.9787 bar a (plant 23.9787) | Partial | IPOPT on the unit problem, grid-checked |
| 23 | Best single CV of the casing (step 12) | PR.Tmix = 281.449, worst loss 36.57 USD/h | Partial | v10 plant runs, 5 cases × 3 noise levels |

