# Equipment 15 · lr-k · LR compressor

Ethane-rich liquefaction-refrigerant (LR) compressor: takes the LR vapour from the LR suction drum (lr-sd, boiled in the shell of the liquefaction SWHE) from P_LR,l to P_LR,h and discharges to the LR seawater cooler lr-c. Driven by the LR motor lr-m, 32 MW (SATE 2007: 'a 32 MW inline compressor train', one casing, 6 impellers).

Files: `code/run.py` (runs the steps for this casing), shared code in `equipment/tools/ws2b/` (`comp.py` casing model, map and unit NLP; `v10runs.py` plant runs on model v10; `steps.py` the twelve steps; `readme.py` this page), `results/steps.json` (every number below), `results/fig_step9.png` (steps 9–11). Plant runs: `equipment/tools/ws2b/runs/*.json`. Basis: model v10 mode I, corrected base (`model/v10/results/mode_I_released.json`, J* = 18,219.95 USD/h, W = 139.519 MW), Peng–Robinson, stream map `equipment/00-plant-map/stream_map.json`.

## 1. Inputs

| Stream | Name | From | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Q (m³/s) | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|
| S48 | Uap LR ke kompresor | lr-sd | -60.37 | 2.063 | 5,605.2 | 164.0 | V | 46.08 | 0.0000 / 0.0912 / 0.8756 / 0.0332 |

Suction state: vapour, superheat 10.00 K above the dew point at 2.063 bar a (dew point -70.37 °C).

## 2. Outputs

| Stream | Name | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Q (m³/s) |
|---|---|---|---|---|---|---|---|---|
| S39 | Discharge kompresor LR | lr-c | 70.42 | 20.439 | 5,605.2 | 164.0 | V | 6.98 |

Closure on the stream map: mass 0.0e+00 kg/s; energy (F h out − Σ F h in − W) -0.019 kW. Shaft power 32.000 MW, motor electric power 32.990 MWe at η_motor 0.97 [ASUMSI].

## 3. Model

Isentropic compression with a constant isentropic efficiency, Peng–Robinson (same equations as v10, `optim/mfc/mfc.py` `comp`):

- s(T₂ₛ, P₂, z) = s(T₁, P₁, z); h₂ = h₁ + (h₂ₛ − h₁)/ηₛ; W = F (h₂ − h₁); P_e = W / 0.97 [ASUMSI];
- suction volume Q₁ = F Z₁ R T₁ / P₁; polytropic head (Schultz 1962, correction factor 1) n = ln(P₂/P₁)/ln(v₁/v₂), H_p = n/(n−1)(P₂v₂ − P₁v₁)/M;
- cost of electricity CE = 130.59 USD/h per MW shaft (plant.costs: fuel 9 USD/MMBtu [ASUMSI], CO₂ 86.69 EUR/t × 1.10, η_GT 0.42 NTNU TEP10 slides, η_motor 0.97 [ASUMSI]).

| Quantity | This casing | v10 / source |
|---|---|---|
| Shaft power W (MW) | 32.0000 | 32.0000 (v10); model − v10 = -0.007 kW |
| Discharge T₂ (°C) | 70.42 | 70.42 (v10) |
| Pressure ratio | 9.908 | — |
| Suction volume Q₁ (m³/s) | 46.08 | 42 m³/s (Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md)); model 9.7 % |
| Polytropic head H_p (kJ/kg) | 164.0 | 170 kJ/kg (Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md)); model -3.5 % |
| Polytropic efficiency (from ηₛ 0.82) | 0.840 | — |
| Mass flow (kg/s) | 164.0 | — |

Efficiency sensitivity at the base inlet and pressures (casing alone):

| ηₛ | W (MW) | P_e (MWe) | T₂ (°C) | Cost (USD/h) |
|---|---|---|---|---|
| 0.75 | 34.987 | 36.069 | 78.94 | 4,569.0 |
| 0.82 | 32.000 | 32.990 | 70.42 | 4,178.9 |
| 0.90 | 29.156 | 30.057 | 62.23 | 3,807.5 |

Plant level (v10 re-optimised, every casing at the same ηₛ): ηₛ 0.82 gives 139.52 MW; ηₛ 0.90 gives 126.29 MW, this casing 32.000 MW, against Mosbergvik (2007), Oil & Gas Journal 105(14): 127,000 kW for 4.3 Mtpa; ηₛ 0.75 (Jensen 2003, pp. 17–18) gives 153.85 MW, this casing 32.000 MW. The 0.82 value [ASUMSI] stays the basis (v10); 0.90 matches the public 127 MW.

Compressor map **[ASUMSI]** (no Snøhvit map is public): constant-speed curve H/(H_d n²) = 1 + 0.35(1 − q) − 0.55(1 − q)², q = (Q₁/Q_d)/n, n = N/N_d; surge at q = 0.70, stonewall at q = 1.30, surge control line at 10 % margin, speed 3,300–3,800 rpm (SATE 2007 normal operating speed). Anchors: Q_d = 42.00 m³/s (SATE 2007 Table 1, liquefaction inlet volume flow); the v10 point at 3,600 rpm gives H_d = 170.7 kJ/kg. On this map the v10 point sits at q = 1.097, surge margin 36.2 %, stonewall margin 18.5 %. The map sets speed, surge and stonewall; ηₛ stays at the v10 value along it.

## 4. Disturbances

Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C; feed flow ±5 / ±10 %), every operating variable of the plant re-optimised (v10, valid = site flash agrees):

| Case | J* (USD/h) | P₁ (bar) | P₂ (bar) | F (mol/s) | T₁ (°C) | W (MW) | N (rpm) | Surge margin (%) | Motor load (% of limit) | Machine limits active |
|---|---|---|---|---|---|---|---|---|---|---|
| nominal | 18,220.0 | 2.063 | 20.439 | 5,605 | -60.37 | 32.000 | 3,600 | 36.2 | 100.0 | sr.Ph+, lr.motor+ |
| Tsw9 | 17,640.8 | 2.051 | 19.888 | 5,667 | -60.50 | 32.000 | 3,597 | 37.3 | 100.0 | sr.Ph+, lr.motor+ |
| Tsw15 | 18,832.1 | 2.076 | 21.036 | 5,540 | -60.25 | 32.000 | 3,604 | 35.0 | 100.0 | sr.Ph+, lr.motor+ |
| feed-5 | 17,035.1 | 2.105 | 21.238 | 5,550 | -59.96 | 32.000 | 3,594 | 34.5 | 100.0 | sr.Ph+, lr.motor+ |
| feed+5 | 19,461.7 | 2.027 | 19.725 | 5,660 | -60.74 | 32.000 | 3,607 | 37.7 | 100.0 | sr.Ph+, lr.motor+ |
| feed-10 | 15,907.4 | 2.161 | 22.594 | 5,448 | -59.41 | 32.000 | 3,594 | 31.6 | 100.0 | sr.Ph+, lr.motor+ |
| feed+10 | 20,833.4 | 2.168 | 19.937 | 5,814 | -59.34 | 32.000 | 3,541 | 36.6 | 100.0 | sr.Ph+, pr.motor+, lr.motor+ |

Suction-condition disturbances on the casing alone (flow and discharge pressure held):

| Case | ΔW (kW) | T₂ (°C) | Q₁ (m³/s) | N (rpm) | Surge margin (%) |
|---|---|---|---|---|---|
| T1+5K | 810.1 | 76.30 | 47.29 | 3,655 | 36.9 |
| T1-5K | -818.7 | 64.50 | 44.87 | 3,544 | 35.5 |
| P1+0.2bar | -1,702.0 | 65.23 | 41.83 | 3,457 | 32.5 |
| P1-0.2bar | 1,904.5 | 76.16 | 51.25 | 3,772 | 39.9 |

Seawater 3 → 9 °C moves this casing from 32.000 to 32.000 MW and from 3,597 to 3,604 rpm on the map; surge margin 37.3 → 35.0 %.

## 5. Manipulated variable

speed setpoint of the variable-speed drive (motor lr-m). At the base: 3,600 rpm; at fixed suction state and discharge pressure, +1 % speed passes 272.2 mol/s more and takes 1.554 MW more shaft power (map). The LR speed is the only MV of this casing; the LR motor is at its limit at the base, so the power limiter holds the speed.

## 6. Controlled variables

| Candidate CV | Value at the base |
|---|---|
| Suction pressure P₁ (bar a) | 2.063 |
| Discharge pressure P₂ (bar a) | 20.439 |
| Flow F (mol/s) | 5,605.2 |
| Suction volume Q₁ (m³/s) | 46.08 |
| Surge margin (%) [ASUMSI map] | 36.2 |
| Speed (rpm) [ASUMSI map] | 3,600 |
| Shaft power (MW) | 32.000 |
| Discharge temperature (°C) | 70.42 |

Candidates: P_LR,l, P_LR,h, the LR flow, the pressure ratio, the discharge temperature, the shaft power (= the motor limit).

## 7. Objective

J_unit(P₂) = CE · W(P₂; inlet) + price(P₂). The price of an interface variable x is read from v10: x is held at x* + kδ, every other operating variable of the plant is re-optimised (as `optim/mfc/lossmap.py`), and the cost of the rest of the plant J_rest = J* − CE · W_casing is fitted with a quadratic through the points with |k| ≤ 2 (at least 3 points). Slope = local price; curvature = how fast it changes.

| Role | Variable | Step δ | Valid points | Plant J*: slope / curvature | Rest of plant: slope / curvature | dW_casing/dx (MW) |
|---|---|---|---|---|---|---|
| outlet | lr.Ph | 0.2500 | 7/7 | -0.13 / 15.2 | -0.13 / 15.2 | 0.0000 |
| inlet | lr.Pl | 0.1000 | 7/7 | 6.01 / 6,849.1 | 39.44 / 7,326.6 | -0.2560 |
| flow | F.lr | 28.0259 | 7/7 | 0.00 / 0.0 | 0.00 / 0.0 | 0.0000 |

Units: USD/h per bar (per mol/s for flows) and per bar² (per (mol/s)²).

The LR motor limit is active at the plant optimum, so the casing's own optimum is set by the plant: the plant wants more LR power than the motor gives (each extra MWe of rating would lower J by 32.68 USD/h, v10 shadow price of lr.motor). P_LR,h is a free direction of the plant (flat price).

## 8. Constraints

| Constraint | Value | Limit | Margin | Active in the plant (shadow price) |
|---|---|---|---|---|
| Motor lr-m (shaft rating, IEC 60034-1 §5.5.3) | 32.000 MW | 32 MW | 0.000 MW | yes: 32.000 of 32 MW shaft (lr.motor, -32.68 USD/h per MWe electric) |
| Surge margin [ASUMSI] | 36.2 % | ≥ 10 % | 26.2 points | no |
| Stonewall q ≤ 1.30 [ASUMSI] | 1.097 | 1.30 | 0.203 | no |
| Speed (rpm) | 3,600 | 3,300–3,800 | — | no |
| Discharge temperature [ASUMSI] | 70.4 °C | ≤ 150 °C | 79.6 K | no |
| Suction superheat | 10.00 K | ≥ 10 K | — | yes (lr.superheat, 5.61 USD/h per K) |

The LR motor is the only active machine limit in the plant. Surge, stonewall, speed and discharge temperature have margin on the assumed map.

## 9. Contour and cost curve

![steps 9-11](results/fig_step9.png)

Left: unit cost on the casing's own DOF (P₂, equivalently speed) over 19.689–21.189 bar a, the range of the v10 points behind the price; circles: plant J*(P₂) from v10; lines where a constraint crosses. Right: unit cost over P₂ and the loop flow (inlet following P₂ as in v10), with every constraint line that falls in the window (motor, surge control line, stonewall, speed limits, 150 °C) and the unit optimum for each flow.

## 10. Optimum (IPOPT)

| Unit problem | P₂* (bar a) | W (MW) | N (rpm) | Surge margin (%) | Active | Plant cost of this P₂ (USD/h, v10 fit) |
|---|---|---|---|---|---|---|
| fixed inlet | 19.6894 | 31.396 | 3,573 | 36.7 | P2_lb | 4.37 |
| inlet response | 20.4654 | 32.000 | 3,600 | 36.2 | motor | 0.00 |

With its inlet held at the v10 values and the quadratic interface price, the casing alone goes to P₂ = 19.689 bar a (the low end of the range where the price is known); the plant pays 4.37 USD/h for that pressure (v10 fit). The fixed-inlet cost misses that the casing's own flow and suction state move with P₂ (dF/dP₂ = -125.4 mol/s per bar, dP₁/dP₂ = 0.0104, dT₁/dP₂ = 0.105 K per bar along the v10 points), and those moves are set by the rest of the plant: the casing and the rest are not separable on P₂ (4 Dec rule), as the loop studies found for the loops (model/v10/results/loop_*_coupling.json). With the inlet following P₂ as in v10, the unit optimum is P₂ = 20.4654 bar a against the plant value 20.4394 bar a (plant cost 0.002 USD/h; rms of the price fit 0.02 USD/h). The casing's optimum is set by the plant: the LR motor is at its 32 MW shaft limit (the only active machine limit).

## 11. Verification

| Unit problem | Grid best P₂ (bar a) | Grid step (bar) | |IPOPT − grid| (bar) | Starts converged | Spread of the optima (bar) |
|---|---|---|---|---|---|
| fixed inlet | 19.6894 | 0.0250 | 0.0000 | 4/4 | 0.00000 |
| inlet response | 20.4644 | 0.0250 | 0.0010 | 4/4 | 0.03326 |

Grid and IPOPT agree; the motor line bounds the unit problem.

## 12. Self-optimising control

Each candidate CV of the casing is held at its nominal value, shifted by its measurement error (benchmark noise: flow 1 %, temperature 1 K, low-side pressure 0.2 bar, high-side pressure 1 bar, shaft power 1 % [ASUMSI]), while every other operating variable of the plant is re-optimised, for the nominal case and four disturbances (seawater 3 and 9 °C, feed ±10 %); loss = J − J*(d). Every point is checked with the site flash; a point counts only if IPOPT converged to its full tolerance and the LNG is at −155 °C (a colder LNG is never optimal, so such a point is a poor local solution). Units of the CVs: temperatures in K, pressures bar a, flows mol/s, powers MW shaft; R:x = flow x divided by the feed flow.

| CV | Setpoint | Noise | Valid points | Worst loss, no noise (USD/h) | Worst loss with noise (USD/h) | Worst per case: nominal / sw 3 °C / sw 9 °C / feed −10 % / feed +10 % | Mean (USD/h) | Not valid |
|---|---|---|---|---|---|---|---|---|
| LR.T2 | 343.572 | 1.000 | 15/15 | 25.48 | 35.20 | 0.8 / 4.9 / 6.2 / 35.2 / 22.5 | 10.16 | — |
| F.lr | 5,605.179 | 56.052 | 15/15 | 135.02 | 135.02 | 1.1 / 4.7 / 5.9 / 135.0 / 59.8 | 27.24 | — |
| R:F.lr | 0.543 | 0.008 | 8/15 | 1.55 | 8.82 | 2.2 / 6.7 / 8.8 / — / — | 2.59 | nominal -0.00768, feed-10 +0, feed-10 +0.00768, feed-10 -0.00768 … |
| W:LR | 32.000 | 0.320 | 10/15 | 0.00 | 36.19 | 11.0 / 9.0 / 13.2 / 3.2 / 36.2 | 7.26 | nominal +0.32, Tsw9 +0.32, Tsw15 +0.32, feed-10 +0.32 … |
| lr.Ph | 20.439 | 1.000 | 11/15 | 3.23 | 36.77 | 8.2 / 16.7 / 2.7 / — / 36.8 | 7.58 | Tsw15 -1, feed-10 +0, feed-10 +1, feed-10 -1 |
| lr.Pl | 2.063 | 0.200 | 9/15 | 77.42 | 159.30 | 131.7 / 159.3 / 132.5 / 82.1 / 115.2 | 77.65 | nominal -0.2, Tsw9 -0.2, Tsw15 -0.2, feed-10 -0.2 … |
| lr.Ph/lr.Pl | 9.908 | 1.076 | 7/15 | 36.29 | 203.45 | 0.0 / 84.8 / 38.6 / 203.4 / 36.3 | 52.25 | nominal +1.08, nominal -1.08, Tsw9 -1.08, Tsw15 -1.08 … |

CVs at a plant limit (one noise side infeasible in every case; the setpoint is backed off by one noise step, the loss with noise is extrapolated linearly to two steps from the limit):

| CV | Limit side | Worst loss at the backed-off setpoint (USD/h) | Worst with noise, extrapolated (USD/h) |
|---|---|---|---|
| W:LR | upper | 36.19 | 72.37 |

Ranked by worst loss over the points that are all valid: **LR.T2** 35.20 USD/h (no noise 25.48); **F.lr** 135.02 USD/h (no noise 135.02). Candidates with points that are not valid (the hold is infeasible there, e.g. beyond a plant limit, or IPOPT found no verified optimum on the fast path or after a rebuild): R:F.lr (8/15), W:LR (10/15), lr.Ph (11/15), lr.Pl (9/15), lr.Ph/lr.Pl (7/15). A casing flow held at its nominal value cannot follow a ±10 % feed change (F.lr: feed −10 % 135.0, feed +10 % 59.8 USD/h, blank = not valid); held as a ratio to the feed (ratio control, R:F.lr) the worst loss is 8.82 USD/h (8/15 valid). The suction pressure lr.Pl is pinned in the plant by the exchanger UA and superheat limits (its price curvature in step 7 is large), so holding it costs much more under noise than holding a free-direction variable. This is the casing's own SOC: one CV of the casing held, the rest of the plant optimal; the plant-level CV set for the four free directions is chosen together (model/v10/results/loop_*_soc.json, WS4). The LR casing's DOF is used by the active motor limit in every case: the CV is the LR shaft power at its limit, held by the power limiter. Backed off by the 1 % power error (0.32 MW) it costs 11.0 USD/h at the base (v10 shadow price 32.7 USD/h per MWe × 0.33 MWe) and at most 36.2 USD/h over the cases (feed +10 %). Every other casing candidate is held with the motor limit still active in the plant, so it uses one more plant DOF: LR.T2, the best of them, loses at most 35.2 USD/h (feed −10 %, where the held LR.T2 pulls the motor off its limit). The motor limit stays the casing's CV; LR.T2 is a candidate only for a remaining plant DOF (WS4).

**Control loops and tuning** (FOPTD models, SIMC τ_c = θ against Ziegler–Nichols; `equipment/tools/tuning.py`):

| Loop | k | τ (s) | θ (s) | SIMC K_c / τ_I (s) | SIMC M_s | ZN K_c / τ_I (s) | ZN M_s |
|---|---|---|---|---|---|---|---|
| Speed → suction pressure (bar per % speed) | -0.0463 | 3.02 | 1.50 | -21.740 / 3.02 | 1.59 | -37.199 / 4.28 | 2.20 |
| Anti-surge: recycle valve → suction flow | 1.0000 | 1.00 | 0.30 | 1.667 / 1.00 | 1.59 | 2.651 / 0.90 | 2.33 |
| Motor power limiter: speed setpoint → shaft power (MW per % speed) | 1.5482 | 2.00 | 0.50 | 1.292 / 2.00 | 1.59 | 2.016 / 1.53 | 2.37 |

Suction model: C dP₁/dt = F_in − F_c(N, P₁, P₂), C = V/(Z R T₁) = 17,687 mol/bar for V = 300 m³ [ASUMSI: suction drum, header and vapour space]; ∂F_c/∂P₁ = 5,858 mol/s per bar at fixed speed (map) gives τ = 3.02 s; F_in held (no evaporator self-regulation, the conservative case); delay 1.0 s drive speed loop + 0.5 s transmitter [ASUMSI]. Anti-surge: recycle valve gain 1, τ 1.0 s, θ 0.3 s [ASUMSI]. Power limiter: τ 2.0 s, θ 0.5 s [ASUMSI].

Power limiter (override): at the base the LR train runs at the motor limit, so the PI power controller (setpoint = 32 MW minus the back-off of a 1 % power error, 0.32 MW) holds the speed through the low selector; the suction-pressure controller takes over when the load falls below the limit. Anti-surge: recycle from the lr-c outlet to the LR suction drum. Cost of the back-off: 0.32 MW / 0.97 × 32.68 USD/h per MWe ≈ 10.8 USD/h.

## Motor lr-m

Variable-speed electric motor, rating 32 MW at the shaft (Siemens Energy (2020), All-electric LNG maximizes process control in the Arctic, p. 1 (context/papers/README.md); SATE 2007 'Driver rating' 32 MWe, read as shaft power per IEC 60034-1:2004 clause 5.5.3: rated output = mechanical power at the shaft (context/papers/README.md)); efficiency 0.97 [ASUMSI], so the electric limit is 32.99 MWe. It drives LR; the limit is W_shaft of the whole train ≤ rating. Control: speed controller (SC) on the drive, power controller (JC) as the override (step 12). Electricity from the power island (5 × LM6000, η_GT 0.42), outside System 25: it enters only as the fuel and CO₂ cost in J. The LR motor is at its limit at the base and in every disturbance case below: each extra MWe of rating would lower J by 32.68 USD/h (33.69 USD/h per MW of shaft rating; v10 shadow price of lr.motor).

| Case | Shaft load (MW) | Electric (MWe) | % of limit |
|---|---|---|---|
| nominal | 32.000 | 32.990 | 100.0 |
| Tsw9 | 32.000 | 32.990 | 100.0 |
| Tsw15 | 32.000 | 32.990 | 100.0 |
| feed-5 | 32.000 | 32.990 | 100.0 |
| feed+5 | 32.000 | 32.990 | 100.0 |
| feed-10 | 32.000 | 32.990 | 100.0 |
| feed+10 | 32.000 | 32.990 | 100.0 |

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Inlet S48: T, P, F | -60.37 °C, 2.063 bar a, 5,605.2 mol/s | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json |
| 2 | Composition N2/C1/C2/C3 | 0.0000 / 0.0912 / 0.8756 / 0.0332 | Partial | Jensen (2003) Table E.1 wt % converted to mol % (CONTEXT §9); held fixed in v10 |
| 3 | Outlet S39: T, P | 70.42 °C, 20.439 bar a | Partial | v10 mode I; the pressure is a plant optimum |
| 4 | Shaft power | 32.000 MW | Partial | v10 mode I at ηₛ 0.82 |
| 5 | Suction volume flow | 46.08 m³/s (SATE 42 m³/s) | Partial | Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md), liquefaction column; agreement 9.7 % |
| 6 | Total polytropic head | 164.0 kJ/kg (SATE 170) | Confirmed | Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md), liquefaction; agreement -3.5 % |
| 7 | Equation of state | Peng–Robinson | Confirmed | Pak Risvan 28 Nov (CONTEXT §8); v10 choose("PR") |
| 8 | Isentropic efficiency ηₛ | 0.82 (sensitivity 0.75 / 0.90) | Not yet | [ASUMSI] v10; Jensen (2003, pp. 17–18) 0.75; Jensen & Skogestad (2006) 0.90; at 0.90 the plant needs 126.3 MW vs Mosbergvik (2007), Oil & Gas Journal 105(14): 127,000 kW for 4.3 Mtpa |
| 9 | Motor efficiency | 0.97 | Not yet | [ASUMSI] v10 plant.MOTOR |
| 10 | LR motor rating (shaft) | 32 MW | Partial | Siemens Energy (2020), All-electric LNG maximizes process control in the Arctic, p. 1 (context/papers/README.md); Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md) ("Driver rating (MWe)"); read as shaft power per IEC 60034-1:2004 clause 5.5.3: rated output = mechanical power at the shaft (context/papers/README.md) |
| 11 | LR motor load at the base | 32.000 MW shaft, 32.990 MWe (Statoil 2002: 32 MW) | Partial | Statoil (2002), Hammerfest LNG Energianlegg konsekvensutredning, p. 18 Table 2.1 (context/sources-gpt-v08/sources.md, ST02); early electrical design entries |
| 12 | Cost of electricity | 130.59 USD/h per MW shaft | Partial | v10 plant.costs (fuel 9 USD/MMBtu [ASUMSI], CO₂ 86.69 EUR/t, η_GT 0.42 NTNU TEP10 slides) |
| 13 | Compressor map (curve, surge 0.70, stonewall 1.30, 10 % surge control margin) | dimensionless, anchored at v10 and SATE flow | Not yet | [ASUMSI] typical multistage centrifugal curve; no Snøhvit map is public (CONTEXT §6) |
| 14 | Speed range | 3,300–3,800 rpm (v10 point at 3,600 rpm) | Partial | Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md) "Normal operating speed"; placing v10 at 3,600 rpm is [ASUMSI] |
| 15 | Discharge temperature limit | 150 °C | Not yet | [ASUMSI] typical limit for seals and impeller material; not binding |
| 16 | Suction superheat ≥ 10 K | 10 K | Partial | Jensen & Skogestad (2006), v10 constraint |
| 17 | Seawater range | 3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C) | Partial | thinkstep (2017) p. 51; 6 K cooler approach [ASUMSI] (PLAN §0) |
| 18 | Measurement noise for SOC | flow 1 %, T 1 K, low-side P 0.2 bar, high-side P 1 bar, power 1 % | Partial | Verheyleweghen & Jäschke benchmark levels (CONTEXT §5); power 1 % [ASUMSI] |
| 19 | Suction volume for the dynamic model | 300 m³ | Not yet | [ASUMSI] drum, header, vapour space |
| 20 | Drive and transmitter delays; recycle valve; power dynamics | 1.0 + 0.5 s; τ 1.0 s, θ 0.3 s; τ 2.0 s, θ 0.5 s | Not yet | [ASUMSI] |
| 21 | Interface price of P₂ (plant J*: slope, curvature) | -0.13 USD/h/bar, 15.2 USD/h/bar² | Partial | v10, 7 valid held-P₂ points (equipment/tools/ws2b/runs/prices.json) |
| 22 | Unit optimum P₂ (inlet response) | 20.4654 bar a (plant 20.4394) | Partial | IPOPT on the unit problem, grid-checked |
| 23 | Best single CV of the casing (step 12) | LR.T2 = 343.572, worst loss 35.20 USD/h | Partial | v10 plant runs, 5 cases × 3 noise levels |

