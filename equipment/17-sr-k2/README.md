# Equipment 17 · sr-k2 · SR compressor, casing 2

Second casing of the SR compressor: takes the intercooled SR vapour (sr-ic outlet, seawater-cooled) from P_SR,m − 0.5 bar to P_SR,h and discharges to the aftercooler sr-ac. Driven with sr-k1 by the SR motor sr-m (tandem casings, SATE 2007). P_SR,h is held at 60 bar, the SWHE design level (OGJ 2007: 'Subcooling to −155 °C, also at 60 bar').

Files: `code/run.py` (runs the steps for this casing), shared code in `equipment/tools/ws2b/` (`comp.py` casing model, map and unit NLP; `v10runs.py` plant runs on model v10; `steps.py` the twelve steps; `readme.py` this page), `results/steps.json` (every number below), `results/fig_step9.png` (steps 9–11). Plant runs: `equipment/tools/ws2b/runs/*.json`. Basis: model v10 mode I, corrected base (`model/v10/results/mode_I_released.json`, J* = 18,219.95 USD/h, W = 139.519 MW), Peng–Robinson, stream map `equipment/00-plant-map/stream_map.json`.

## 1. Inputs

| Stream | Name | From | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Q (m³/s) | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|
| S50 | SR setelah intercooler | sr-ic | 12.00 | 30.318 | 6,110.3 | 127.2 | V | 4.23 | 0.0743 / 0.6488 / 0.2769 / 0.0000 |

Suction state: vapour, superheat — K above the dew point at 30.318 bar a (after the intercooler at the seawater-cooled temperature).

## 2. Outputs

| Stream | Name | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Q (m³/s) |
|---|---|---|---|---|---|---|---|---|
| S51 | Discharge SR tingkat 2 | sr-ac | 67.38 | 60.000 | 6,110.3 | 127.2 | V | 2.55 |

Closure on the stream map: mass 0.0e+00 kg/s; energy (F h out − Σ F h in − W) 0.012 kW. Shaft power 11.487 MW, motor electric power 11.842 MWe at η_motor 0.97 [ASUMSI].

## 3. Model

Isentropic compression with a constant isentropic efficiency, Peng–Robinson (same equations as v10, `optim/mfc/mfc.py` `comp`):

- s(T₂ₛ, P₂, z) = s(T₁, P₁, z); h₂ = h₁ + (h₂ₛ − h₁)/ηₛ; W = F (h₂ − h₁); P_e = W / 0.97 [ASUMSI];
- suction volume Q₁ = F Z₁ R T₁ / P₁; polytropic head (Schultz 1962, correction factor 1) n = ln(P₂/P₁)/ln(v₁/v₂), H_p = n/(n−1)(P₂v₂ − P₁v₁)/M;
- cost of electricity CE = 130.59 USD/h per MW shaft (plant.costs: fuel 9 USD/MMBtu [ASUMSI], CO₂ 86.69 EUR/t × 1.10, η_GT 0.42 NTNU TEP10 slides, η_motor 0.97 [ASUMSI]).

| Quantity | This casing | v10 / source |
|---|---|---|
| Shaft power W (MW) | 11.4868 | 11.4868 (v10); model − v10 = 0.006 kW |
| Discharge T₂ (°C) | 67.38 | 67.38 (v10) |
| Pressure ratio | 1.979 | — |
| Suction volume Q₁ (m³/s) | 4.23 | 42 m³/s is the train inlet (SATE 2007); this casing's suction is 4.23 m³/s |
| Polytropic head H_p (kJ/kg) | 75.3 | 320 kJ/kg for both SR casings (SATE 2007); SR1 + SR2 = 347.7 kJ/kg (8.7 %) |
| Polytropic efficiency (from ηₛ 0.82) | 0.834 | — |
| Mass flow (kg/s) | 127.2 | — |

Efficiency sensitivity at the base inlet and pressures (casing alone):

| ηₛ | W (MW) | P_e (MWe) | T₂ (°C) | Cost (USD/h) |
|---|---|---|---|---|
| 0.75 | 12.559 | 12.947 | 70.90 | 1,640.1 |
| 0.82 | 11.487 | 11.842 | 67.38 | 1,500.1 |
| 0.90 | 10.466 | 10.789 | 64.02 | 1,366.7 |

Plant level (v10 re-optimised, every casing at the same ηₛ): ηₛ 0.82 gives 139.52 MW; ηₛ 0.90 gives 126.29 MW, this casing 10.379 MW, against Mosbergvik (2007), Oil & Gas Journal 105(14): 127,000 kW for 4.3 Mtpa; ηₛ 0.75 (Jensen 2003, pp. 17–18) gives 153.85 MW, this casing 12.669 MW. The 0.82 value [ASUMSI] stays the basis (v10); 0.90 matches the public 127 MW.

Compressor map **[ASUMSI]** (no Snøhvit map is public): constant-speed curve H/(H_d n²) = 1 + 0.35(1 − q) − 0.55(1 − q)², q = (Q₁/Q_d)/n, n = N/N_d; surge at q = 0.70, stonewall at q = 1.30, surge control line at 10 % margin, speed 3,300–3,800 rpm (SATE 2007 normal operating speed). Anchors: Q_d = 4.13 m³/s (SATE 2007 subcooling flow 42 m³/s scaled by the v10 ratio of this suction to the SR1 suction); the v10 point at 3,600 rpm gives H_d = 75.9 kJ/kg. On this map the v10 point sits at q = 1.023, surge margin 31.6 %, stonewall margin 27.1 %. The map sets speed, surge and stonewall; ηₛ stays at the v10 value along it.

## 4. Disturbances

Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C; feed flow ±5 / ±10 %), every operating variable of the plant re-optimised (v10, valid = site flash agrees):

| Case | J* (USD/h) | P₁ (bar) | P₂ (bar) | F (mol/s) | T₁ (°C) | W (MW) | N (rpm) | Surge margin (%) | Motor load (% of limit) | Machine limits active |
|---|---|---|---|---|---|---|---|---|---|---|
| nominal | 18,220.0 | 30.318 | 60.000 | 6,110 | 12.00 | 11.487 | 3,600 | 31.6 | 80.0 | sr.Ph+, lr.motor+ |
| Tsw9 | 17,640.8 | 29.643 | 60.000 | 6,067 | 9.00 | 11.666 | 3,637 | 31.1 | 79.4 | sr.Ph+, lr.motor+ |
| Tsw15 | 18,832.1 | 31.007 | 60.000 | 6,156 | 15.00 | 11.300 | 3,562 | 32.1 | 80.7 | sr.Ph+, lr.motor+ |
| feed-5 | 17,035.1 | 30.505 | 60.000 | 5,781 | 12.00 | 10.755 | 3,551 | 28.2 | 75.2 | sr.Ph+, lr.motor+ |
| feed+5 | 19,461.7 | 30.134 | 60.000 | 6,451 | 12.00 | 12.253 | 3,655 | 34.7 | 85.2 | sr.Ph+, lr.motor+ |
| feed-10 | 15,907.4 | 30.741 | 60.000 | 5,490 | 12.00 | 10.079 | 3,504 | 24.7 | 70.7 | sr.Ph+, lr.motor+ |
| feed+10 | 20,833.4 | 30.285 | 60.000 | 7,352 | 12.00 | 13.846 | 3,747 | 40.9 | 96.2 | sr.Ph+, pr.motor+, lr.motor+ |

Suction-condition disturbances on the casing alone (flow and discharge pressure held):

| Case | ΔW (kW) | T₂ (°C) | Q₁ (m³/s) | N (rpm) | Surge margin (%) |
|---|---|---|---|---|---|
| T1+5K | 283.7 | 72.83 | 4.33 | 3,651 | 32.3 |
| T1-5K | -287.6 | 61.91 | 4.12 | 3,548 | 30.8 |
| P1+0.2bar | -127.9 | 66.83 | 4.19 | 3,579 | 31.5 |
| P1-0.2bar | 129.0 | 67.92 | 4.26 | 3,621 | 31.7 |

Seawater 3 → 9 °C moves this casing from 11.666 to 11.300 MW and from 3,637 to 3,562 rpm on the map; surge margin 31.1 → 32.1 %. One shaft: the speed each casing needs on its own map at the disturbed points differs from the SR1 speed by nominal 0 rpm, Tsw9 49 rpm, Tsw15 -50 rpm, feed-5 1 rpm, feed+5 -5 rpm, feed-10 -1 rpm, feed+10 12 rpm (v10 treats the two casings' powers as independent; on one shaft the plant moves the intermediate pressure to match the speeds).

## 5. Manipulated variable

speed setpoint of the variable-speed drive (motor sr-m). At the base: 3,600 rpm; at fixed suction state and discharge pressure, +1 % speed passes 381.2 mol/s more and takes 0.717 MW more shaft power (map). Shares the SR train speed with sr-k1 (equipment 16).

## 6. Controlled variables

| Candidate CV | Value at the base |
|---|---|
| Suction pressure P₁ (bar a) | 30.318 |
| Discharge pressure P₂ (bar a) | 60.000 |
| Flow F (mol/s) | 6,110.3 |
| Suction volume Q₁ (m³/s) | 4.23 |
| Surge margin (%) [ASUMSI map] | 31.6 |
| Speed (rpm) [ASUMSI map] | 3,600 |
| Shaft power (MW) | 11.487 |
| Discharge temperature (°C) | 67.38 |

Candidates: P_SR,m (suction), P_SR,h (discharge, at 60 bar), the SR flow, the pressure ratio, the discharge temperature, the SR train power.

## 7. Objective

J_unit(P₂) = CE · W(P₂; inlet) + price(P₂). The price of an interface variable x is read from v10: x is held at x* + kδ, every other operating variable of the plant is re-optimised (as `optim/mfc/lossmap.py`), and the cost of the rest of the plant J_rest = J* − CE · W_casing is fitted with a quadratic through the points with |k| ≤ 2 (at least 3 points). Slope = local price; curvature = how fast it changes.

| Role | Variable | Step δ | Valid points | Plant J*: slope / curvature | Rest of plant: slope / curvature | dW_casing/dx (MW) |
|---|---|---|---|---|---|---|
| outlet | sr.Ph | 0.5000 | 7/7 | -7.58 / 0.0 | -22.81 / 0.6 | 0.1166 |
| inlet | sr.Pm | 0.5000 | 7/7 | -0.02 / 1.5 | 83.00 / -2.0 | -0.6357 |
| flow | F.sr | 30.5516 | 7/7 | 0.00 / 0.0 | -0.13 / 0.0 | 0.0010 |

Units: USD/h per bar (per mol/s for flows) and per bar² (per (mol/s)²).

P_SR,h sits at its 60 bar upper limit (active). The held points above 60 bar (the limit replaced by the hold) give the other side of the price curve; only P₂ ≤ 60 bar is feasible in the unit problem. The price slope -7.58 USD/h per bar matches the v10 shadow price of sr.Ph, -7.58 USD/h per bar.

## 8. Constraints

| Constraint | Value | Limit | Margin | Active in the plant (shadow price) |
|---|---|---|---|---|
| Motor sr-m (shaft rating, IEC 60034-1 §5.5.3), shared with SR1 | 52.030 MW | 65 MW | 12.970 MW | no (SR motor at 80.0 % of 65 MW) |
| Surge margin [ASUMSI] | 31.6 % | ≥ 10 % | 21.6 points | no |
| Stonewall q ≤ 1.30 [ASUMSI] | 1.023 | 1.30 | 0.277 | no |
| Speed (rpm) | 3,600 | 3,300–3,800 | — | no |
| Discharge temperature [ASUMSI] | 67.4 °C | ≤ 150 °C | 82.6 K | no |
| Suction superheat | seawater-cooled inlet | ≥ 10 K | — | — (seawater-cooled inlet, far from its dew point) |
| SR discharge pressure | 60.000 bar a | ≤ 60 bar a | 0 | yes (-7.58 USD/h per bar) |

SR discharge ≤ 60 bar a is active (plant constraint). SR motor shared with sr-k1.

## 9. Contour and cost curve

![steps 9-11](results/fig_step9.png)

Left: unit cost on the casing's own DOF (P₂, equivalently speed) over 58.000–61.000 bar a, the range of the v10 points behind the price; circles: plant J*(P₂) from v10; lines where a constraint crosses. Right: unit cost over P₂ and the loop flow (inlet following P₂ as in v10), with every constraint line that falls in the window (motor, surge control line, stonewall, speed limits, 150 °C) and the unit optimum for each flow.

## 10. Optimum (IPOPT)

| Unit problem | P₂* (bar a) | W (MW) | N (rpm) | Surge margin (%) | Active | Plant cost of this P₂ (USD/h, v10 fit) |
|---|---|---|---|---|---|---|
| fixed inlet | 58.0000 | 10.875 | 3,518 | 33.1 | P2_lb | 15.17 |
| inlet response | 60.0000 | 11.487 | 3,600 | 31.6 | Pmax | 0.00 |

With its inlet held at the v10 values and the quadratic interface price, the casing alone goes to P₂ = 58.000 bar a (the low end of the range where the price is known); the plant pays 15.17 USD/h for that pressure (v10 fit). The fixed-inlet cost misses that the casing's own flow and suction state move with P₂ (dF/dP₂ = -9.7 mol/s per bar, dP₁/dP₂ = 0.2602, dT₁/dP₂ = 0.000 K per bar along the v10 points), and those moves are set by the rest of the plant: the casing and the rest are not separable on P₂ (4 Dec rule), as the loop studies found for the loops (model/v10/results/loop_*_coupling.json). With the inlet following P₂ as in v10, the unit optimum is P₂ = 60.0000 bar a against the plant value 60.0000 bar a (plant cost 0.000 USD/h; rms of the price fit 0.00 USD/h). P_SR,h is set by the plant: the 60 bar limit is active.

## 11. Verification

| Unit problem | Grid best P₂ (bar a) | Grid step (bar) | |IPOPT − grid| (bar) | Starts converged | Spread of the optima (bar) |
|---|---|---|---|---|---|
| fixed inlet | 58.0000 | 0.0500 | 0.0000 | 4/4 | 0.00000 |
| inlet response | 59.9500 | 0.0500 | 0.0500 | 4/4 | 0.00000 |

The 60 bar line bounds the unit problem; IPOPT and the grid agree within one grid step.

## 12. Self-optimising control

Each candidate CV of the casing is held at its nominal value, shifted by its measurement error (benchmark noise: flow 1 %, temperature 1 K, low-side pressure 0.2 bar, high-side pressure 1 bar, shaft power 1 % [ASUMSI]), while every other operating variable of the plant is re-optimised, for the nominal case and four disturbances (seawater 3 and 9 °C, feed ±10 %); loss = J − J*(d). Every point is checked with the site flash; a point counts only if IPOPT converged to its full tolerance and the LNG is at −155 °C (a colder LNG is never optimal, so such a point is a poor local solution). Units of the CVs: temperatures in K, pressures bar a, flows mol/s, powers MW shaft; R:x = flow x divided by the feed flow.

| CV | Setpoint | Noise | Valid points | Worst loss, no noise (USD/h) | Worst loss with noise (USD/h) | Worst per case: nominal / sw 3 °C / sw 9 °C / feed −10 % / feed +10 % | Mean (USD/h) | Not valid |
|---|---|---|---|---|---|---|---|---|
| SR2.T2 | 340.528 | 1.000 | 15/15 | 0.21 | 0.60 | 0.1 / 0.6 / 0.6 / 0.4 / 0.1 | 0.18 | — |
| sr.Pm | 30.818 | 1.000 | 15/15 | 0.36 | 2.21 | 0.8 / 2.1 / 2.2 / 1.4 / 0.9 | 0.68 | — |
| sr.Ph/sr.Pm | 1.947 | 0.071 | 15/15 | 0.36 | 2.55 | 1.0 / 2.5 / 2.4 / 1.6 / 1.2 | 0.82 | — |
| W:SR1+SR2 | 52.030 | 0.520 | 9/15 | 1.66 | 8.66 | 2.6 / 7.6 / 8.7 / — / — | 2.74 | feed-10 +0, feed-10 +0.52, feed-10 -0.52, feed+10 +0 … |
| sr.Ph | 60.000 | 1.000 | 10/15 | 0.00 | 143.01 | 7.6 / 5.8 / 9.6 / 0.8 / 143.0 | 16.68 | nominal +1, Tsw9 +1, Tsw15 +1, feed-10 +1 … |
| F.sr | 6,110.327 | 61.103 | 12/15 | 213.61 | 213.61 | 1.1 / 3.1 / 3.4 / 213.6 / — | 46.01 | feed+10 +0, feed+10 +61.1, feed+10 -61.1 |

CVs at a plant limit (one noise side infeasible in every case; the setpoint is backed off by one noise step, the loss with noise is extrapolated linearly to two steps from the limit):

| CV | Limit side | Worst loss at the backed-off setpoint (USD/h) | Worst with noise, extrapolated (USD/h) |
|---|---|---|---|
| sr.Ph | upper | 143.01 | 286.02 |

Ranked by worst loss over the points that are all valid: **SR2.T2** 0.60 USD/h (no noise 0.21); **sr.Pm** 2.21 USD/h (no noise 0.36); **sr.Ph/sr.Pm** 2.55 USD/h (no noise 0.36). Candidates with points that are not valid (the hold is infeasible there, e.g. beyond a plant limit, or IPOPT found no verified optimum on the fast path or after a rebuild): W:SR1+SR2 (9/15), sr.Ph (10/15), F.sr (12/15). This is the casing's own SOC: one CV of the casing held, the rest of the plant optimal; the plant-level CV set for the four free directions is chosen together (model/v10/results/loop_*_soc.json, WS4). P_SR,h is at its 60 bar limit in every case: the active constraint is the CV (discharge pressure controller), with the back-off of the 1 bar high-side error costing about 7.6 USD/h (v10 shadow price of sr.Ph); at the backed-off setpoint the worst loss over the cases is 143.0 USD/h at feed +10 %, where the PR and LR motors are both at their limits and the SR cycle carries the extra duty, so each bar of SR discharge pressure is worth far more than at the base (a rebuilt solve gives the same point). The SR flow ratio to the feed is evaluated on equipment 16 (same train flow).

**Control loops and tuning** (FOPTD models, SIMC τ_c = θ against Ziegler–Nichols; `equipment/tools/tuning.py`):

| Loop | k | τ (s) | θ (s) | SIMC K_c / τ_I (s) | SIMC M_s | ZN K_c / τ_I (s) | ZN M_s |
|---|---|---|---|---|---|---|---|
| Speed → suction pressure (bar per % speed) | -0.3349 | 2.11 | 1.50 | -2.104 / 2.11 | 1.59 | -3.883 / 4.08 | 2.12 |
| Anti-surge: recycle valve → suction flow | 1.0000 | 1.00 | 0.30 | 1.667 / 1.00 | 1.59 | 2.651 / 0.90 | 2.33 |
| Motor power limiter: speed setpoint → shaft power (MW per % speed) | 0.7102 | 2.00 | 0.50 | 2.816 / 2.00 | 1.59 | 4.394 / 1.53 | 2.37 |

Suction model: C dP₁/dt = F_in − F_c(N, P₁, P₂), C = V/(Z R T₁) = 2,385 mol/bar for V = 50 m³ [ASUMSI: suction drum, header and vapour space]; ∂F_c/∂P₁ = 1,128 mol/s per bar at fixed speed (map) gives τ = 2.11 s; F_in held (no evaporator self-regulation, the conservative case); delay 1.0 s drive speed loop + 0.5 s transmitter [ASUMSI]. Anti-surge: recycle valve gain 1, τ 1.0 s, θ 0.3 s [ASUMSI]. Power limiter: τ 2.0 s, θ 0.5 s [ASUMSI].

Discharge pressure 60 bar: a pressure controller with the back-off of the 1-bar high-side error (cost ≈ 7.58 USD/h per bar of back-off). Anti-surge: SR2 recycle from the aftercooler outlet to the intercooler inlet. Power limiter on the SR motor as in 16.

## Motor sr-m

Variable-speed electric motor, rating 65 MW at the shaft (Siemens Energy (2020), All-electric LNG maximizes process control in the Arctic, p. 1 (context/papers/README.md); SATE 2007 'Driver rating' 65 MWe, read as shaft power per IEC 60034-1:2004 clause 5.5.3: rated output = mechanical power at the shaft (context/papers/README.md)); efficiency 0.97 [ASUMSI], so the electric limit is 67.01 MWe. It drives SR1 + SR2; the limit is W_shaft of the whole train ≤ rating. Control: speed controller (SC) on the drive, power controller (JC) as the override (step 12). Electricity from the power island (5 × LM6000, η_GT 0.42), outside System 25: it enters only as the fuel and CO₂ cost in J.

| Case | Shaft load (MW) | Electric (MWe) | % of limit |
|---|---|---|---|
| nominal | 52.030 | 53.639 | 80.0 |
| Tsw9 | 51.612 | 53.209 | 79.4 |
| Tsw15 | 52.457 | 54.079 | 80.7 |
| feed-5 | 48.849 | 50.360 | 75.2 |
| feed+5 | 55.355 | 57.067 | 85.2 |
| feed-10 | 45.935 | 47.355 | 70.7 |
| feed+10 | 62.531 | 64.465 | 96.2 |

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Inlet S50: T, P, F | 12.00 °C, 30.318 bar a, 6,110.3 mol/s | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json |
| 2 | Composition N2/C1/C2/C3 | 0.0743 / 0.6488 / 0.2769 / 0.0000 | Partial | Jensen (2003) Table E.1 wt % converted to mol % (CONTEXT §9); held fixed in v10 |
| 3 | Outlet S51: T, P | 67.38 °C, 60.000 bar a | Partial | v10 mode I; the pressure is a plant optimum |
| 4 | Shaft power | 11.487 MW | Partial | v10 mode I at ηₛ 0.82 |
| 5 | Total polytropic head | 347.7 kJ/kg (SATE 320) | Partial | Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md), subcooling, both casings; agreement 8.7 % |
| 6 | Equation of state | Peng–Robinson | Confirmed | Pak Risvan 28 Nov (CONTEXT §8); v10 choose("PR") |
| 7 | Isentropic efficiency ηₛ | 0.82 (sensitivity 0.75 / 0.90) | Not yet | [ASUMSI] v10; Jensen (2003, pp. 17–18) 0.75; Jensen & Skogestad (2006) 0.90; at 0.90 the plant needs 126.3 MW vs Mosbergvik (2007), Oil & Gas Journal 105(14): 127,000 kW for 4.3 Mtpa |
| 8 | Motor efficiency | 0.97 | Not yet | [ASUMSI] v10 plant.MOTOR |
| 9 | SR motor rating (shaft) | 65 MW | Partial | Siemens Energy (2020), All-electric LNG maximizes process control in the Arctic, p. 1 (context/papers/README.md); Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md) ("Driver rating (MWe)"); read as shaft power per IEC 60034-1:2004 clause 5.5.3: rated output = mechanical power at the shaft (context/papers/README.md) |
| 10 | SR motor load at the base | 52.030 MW shaft, 53.639 MWe (Statoil 2002: 55 MW) | Partial | Statoil (2002), Hammerfest LNG Energianlegg konsekvensutredning, p. 18 Table 2.1 (context/sources-gpt-v08/sources.md, ST02); early electrical design entries |
| 11 | Cost of electricity | 130.59 USD/h per MW shaft | Partial | v10 plant.costs (fuel 9 USD/MMBtu [ASUMSI], CO₂ 86.69 EUR/t, η_GT 0.42 NTNU TEP10 slides) |
| 12 | Compressor map (curve, surge 0.70, stonewall 1.30, 10 % surge control margin) | dimensionless, anchored at v10 and SATE flow | Not yet | [ASUMSI] typical multistage centrifugal curve; no Snøhvit map is public (CONTEXT §6) |
| 13 | Speed range | 3,300–3,800 rpm (v10 point at 3,600 rpm) | Partial | Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md) "Normal operating speed"; placing v10 at 3,600 rpm is [ASUMSI] |
| 14 | Discharge temperature limit | 150 °C | Not yet | [ASUMSI] typical limit for seals and impeller material; not binding |
| 15 | Suction superheat ≥ 10 K | 10 K | Partial | Jensen & Skogestad (2006), v10 constraint |
| 16 | Seawater range | 3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C) | Partial | thinkstep (2017) p. 51; 6 K cooler approach [ASUMSI] (PLAN §0) |
| 17 | Measurement noise for SOC | flow 1 %, T 1 K, low-side P 0.2 bar, high-side P 1 bar, power 1 % | Partial | Verheyleweghen & Jäschke benchmark levels (CONTEXT §5); power 1 % [ASUMSI] |
| 18 | Suction volume for the dynamic model | 50 m³ | Not yet | [ASUMSI] drum, header, vapour space |
| 19 | Drive and transmitter delays; recycle valve; power dynamics | 1.0 + 0.5 s; τ 1.0 s, θ 0.3 s; τ 2.0 s, θ 0.5 s | Not yet | [ASUMSI] |
| 20 | Interface price of P₂ (plant J*: slope, curvature) | -7.58 USD/h/bar, 0.0 USD/h/bar² | Partial | v10, 7 valid held-P₂ points (equipment/tools/ws2b/runs/prices.json) |
| 21 | Unit optimum P₂ (inlet response) | 60.0000 bar a (plant 60.0000) | Partial | IPOPT on the unit problem, grid-checked |
| 22 | Best single CV of the casing (step 12) | SR2.T2 = 340.528, worst loss 0.60 USD/h | Partial | v10 plant runs, 5 cases × 3 noise levels |

