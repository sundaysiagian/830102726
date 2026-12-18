# Equipment 16 · sr-k1 · SR compressor, casing 1

First casing of the nitrogen–methane–ethane subcooling-refrigerant (SR) compressor: takes the SR vapour from the SR suction drum (sr-sd, boiled in the shell of the subcooling SWHE) from P_SR,l to the intermediate pressure P_SR,m and discharges to the seawater intercooler sr-ic. Driven with sr-k2 by the SR motor sr-m (SATE 2007: 'a 65 MW tandem casings compressor train', 2 casings, 13 impellers; Havtil 2024: 'two-stage recompression').

Files: `code/run.py` (runs the steps for this casing), shared code in `equipment/tools/ws2b/` (`comp.py` casing model, map and unit NLP; `v10runs.py` plant runs on model v10; `steps.py` the twelve steps; `readme.py` this page), `results/steps.json` (every number below), `results/fig_step9.png` (steps 9–11). Plant runs: `equipment/tools/ws2b/runs/*.json`. Basis: model v10 mode I, corrected base (`model/v10/results/mode_I_released.json`, J* = 18,219.95 USD/h, W = 139.519 MW), Peng–Robinson, stream map `equipment/00-plant-map/stream_map.json`.

## 1. Inputs

| Stream | Name | From | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Q (m³/s) | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|
| S63 | Uap SR ke tingkat 1 | sr-sd | -88.21 | 2.126 | 6,110.3 | 127.2 | V | 42.97 | 0.0743 / 0.6488 / 0.2769 / 0.0000 |

Suction state: vapour, superheat 10.00 K above the dew point at 2.126 bar a (dew point -98.21 °C).

## 2. Outputs

| Stream | Name | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Q (m³/s) |
|---|---|---|---|---|---|---|---|---|
| S49 | Discharge SR tingkat 1 | sr-ic | 93.46 | 30.818 | 6,110.3 | 127.2 | V | 5.75 |

Closure on the stream map: mass 0.0e+00 kg/s; energy (F h out − Σ F h in − W) -0.018 kW. Shaft power 40.544 MW, motor electric power 41.797 MWe at η_motor 0.97 [ASUMSI].

## 3. Model

Isentropic compression with a constant isentropic efficiency, Peng–Robinson (same equations as v10, `optim/mfc/mfc.py` `comp`):

- s(T₂ₛ, P₂, z) = s(T₁, P₁, z); h₂ = h₁ + (h₂ₛ − h₁)/ηₛ; W = F (h₂ − h₁); P_e = W / 0.97 [ASUMSI];
- suction volume Q₁ = F Z₁ R T₁ / P₁; polytropic head (Schultz 1962, correction factor 1) n = ln(P₂/P₁)/ln(v₁/v₂), H_p = n/(n−1)(P₂v₂ − P₁v₁)/M;
- cost of electricity CE = 130.59 USD/h per MW shaft (plant.costs: fuel 9 USD/MMBtu [ASUMSI], CO₂ 86.69 EUR/t × 1.10, η_GT 0.42 NTNU TEP10 slides, η_motor 0.97 [ASUMSI]).

| Quantity | This casing | v10 / source |
|---|---|---|
| Shaft power W (MW) | 40.5435 | 40.5435 (v10); model − v10 = -0.006 kW |
| Discharge T₂ (°C) | 93.46 | 93.46 (v10) |
| Pressure ratio | 14.495 | — |
| Suction volume Q₁ (m³/s) | 42.97 | 42 m³/s (Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md)); model 2.3 % |
| Polytropic head H_p (kJ/kg) | 272.5 | 320 kJ/kg total for both SR casings (SATE 2007); this casing 272.5, see 17 for the sum |
| Polytropic efficiency (from ηₛ 0.82) | 0.855 | — |
| Mass flow (kg/s) | 127.2 | — |

Efficiency sensitivity at the base inlet and pressures (casing alone):

| ηₛ | W (MW) | P_e (MWe) | T₂ (°C) | Cost (USD/h) |
|---|---|---|---|---|
| 0.75 | 44.328 | 45.699 | 106.54 | 5,788.8 |
| 0.82 | 40.544 | 41.797 | 93.46 | 5,294.6 |
| 0.90 | 36.940 | 38.082 | 80.84 | 4,824.0 |

Plant level (v10 re-optimised, every casing at the same ηₛ): ηₛ 0.82 gives 139.52 MW; ηₛ 0.90 gives 126.29 MW, this casing 36.545 MW, against Mosbergvik (2007), Oil & Gas Journal 105(14): 127,000 kW for 4.3 Mtpa; ηₛ 0.75 (Jensen 2003, pp. 17–18) gives 153.85 MW, this casing 44.818 MW. The 0.82 value [ASUMSI] stays the basis (v10); 0.90 matches the public 127 MW.

Compressor map **[ASUMSI]** (no Snøhvit map is public): constant-speed curve H/(H_d n²) = 1 + 0.35(1 − q) − 0.55(1 − q)², q = (Q₁/Q_d)/n, n = N/N_d; surge at q = 0.70, stonewall at q = 1.30, surge control line at 10 % margin, speed 3,300–3,800 rpm (SATE 2007 normal operating speed). Anchors: Q_d = 42.00 m³/s (SATE 2007 Table 1, subcooling inlet volume flow); the v10 point at 3,600 rpm gives H_d = 274.8 kJ/kg. On this map the v10 point sits at q = 1.023, surge margin 31.6 %, stonewall margin 27.1 %. The map sets speed, surge and stonewall; ηₛ stays at the v10 value along it.

## 4. Disturbances

Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C; feed flow ±5 / ±10 %), every operating variable of the plant re-optimised (v10, valid = site flash agrees):

| Case | J* (USD/h) | P₁ (bar) | P₂ (bar) | F (mol/s) | T₁ (°C) | W (MW) | N (rpm) | Surge margin (%) | Motor load (% of limit) | Machine limits active |
|---|---|---|---|---|---|---|---|---|---|---|
| nominal | 18,220.0 | 2.126 | 30.818 | 6,110 | -88.21 | 40.544 | 3,600 | 31.6 | 80.0 | sr.Ph+, lr.motor+ |
| Tsw9 | 17,640.8 | 2.111 | 30.143 | 6,067 | -88.33 | 39.947 | 3,588 | 31.8 | 79.4 | sr.Ph+, lr.motor+ |
| Tsw15 | 18,832.1 | 2.142 | 31.507 | 6,156 | -88.09 | 41.157 | 3,612 | 31.4 | 80.7 | sr.Ph+, lr.motor+ |
| feed-5 | 17,035.1 | 2.175 | 31.005 | 5,781 | -87.83 | 38.093 | 3,550 | 27.2 | 75.2 | sr.Ph+, lr.motor+ |
| feed+5 | 19,461.7 | 2.078 | 30.634 | 6,451 | -88.58 | 43.102 | 3,660 | 35.5 | 85.2 | sr.Ph+, lr.motor+ |
| feed-10 | 15,907.4 | 2.239 | 31.241 | 5,490 | -87.35 | 35.855 | 3,505 | 22.2 | 70.7 | sr.Ph+, lr.motor+ |
| feed+10 | 20,833.4 | 2.142 | 30.785 | 7,352 | -87.76 | 48.685 | 3,736 | 40.7 | 96.2 | sr.Ph+, pr.motor+, lr.motor+ |

Suction-condition disturbances on the casing alone (flow and discharge pressure held):

| Case | ΔW (kW) | T₂ (°C) | Q₁ (m³/s) | N (rpm) | Surge margin (%) |
|---|---|---|---|---|---|
| T1+5K | 1,127.8 | 101.20 | 44.22 | 3,657 | 32.4 |
| T1-5K | -1,139.7 | 85.63 | 41.72 | 3,542 | 30.7 |
| P1+0.2bar | -1,894.1 | 86.62 | 39.17 | 3,480 | 27.4 |
| P1-0.2bar | 2,119.0 | 101.03 | 47.56 | 3,744 | 35.7 |

Seawater 3 → 9 °C moves this casing from 39.947 to 41.157 MW and from 3,588 to 3,612 rpm on the map; surge margin 31.8 → 31.4 %.

## 5. Manipulated variable

speed setpoint of the variable-speed drive (motor sr-m). At the base: 3,600 rpm; at fixed suction state and discharge pressure, +1 % speed passes 381.2 mol/s more and takes 2.529 MW more shaft power (map). One SR train speed for both casings (tandem, one motor). P_SR,m, the split of the SR compression between the casings, is a free direction of the plant.

## 6. Controlled variables

| Candidate CV | Value at the base |
|---|---|
| Suction pressure P₁ (bar a) | 2.126 |
| Discharge pressure P₂ (bar a) | 30.818 |
| Flow F (mol/s) | 6,110.3 |
| Suction volume Q₁ (m³/s) | 42.97 |
| Surge margin (%) [ASUMSI map] | 31.6 |
| Speed (rpm) [ASUMSI map] | 3,600 |
| Shaft power (MW) | 40.544 |
| Discharge temperature (°C) | 93.46 |

Candidates: P_SR,l, P_SR,m, the SR flow, the pressure ratio, the discharge temperature (also the intercooler inlet), the casing power.

## 7. Objective

J_unit(P₂) = CE · W(P₂; inlet) + price(P₂). The price of an interface variable x is read from v10: x is held at x* + kδ, every other operating variable of the plant is re-optimised (as `optim/mfc/lossmap.py`), and the cost of the rest of the plant J_rest = J* − CE · W_casing is fitted with a quadratic through the points with |k| ≤ 2 (at least 3 points). Slope = local price; curvature = how fast it changes.

| Role | Variable | Step δ | Valid points | Plant J*: slope / curvature | Rest of plant: slope / curvature | dW_casing/dx (MW) |
|---|---|---|---|---|---|---|
| outlet | sr.Pm | 0.5000 | 7/7 | -0.02 / 1.5 | -85.62 / 3.9 | 0.6555 |
| inlet | sr.Pl | 0.1000 | 7/7 | 71.52 / 10,185.2 | -1,244.20 / -2,561.7 | 10.0751 |
| flow | F.sr | 30.5516 | 7/7 | 0.00 / 0.0 | -0.60 / 0.0 | 0.0046 |

Units: USD/h per bar (per mol/s for flows) and per bar² (per (mol/s)²).

P_SR,m is free in the plant: its price is small and the plant cost is flat in it (curvature a few USD/h per bar²).

## 8. Constraints

| Constraint | Value | Limit | Margin | Active in the plant (shadow price) |
|---|---|---|---|---|
| Motor sr-m (shaft rating, IEC 60034-1 §5.5.3), shared with SR2 | 52.030 MW | 65 MW | 12.970 MW | no (SR motor at 80.0 % of 65 MW) |
| Surge margin [ASUMSI] | 31.6 % | ≥ 10 % | 21.6 points | no |
| Stonewall q ≤ 1.30 [ASUMSI] | 1.023 | 1.30 | 0.277 | no |
| Speed (rpm) | 3,600 | 3,300–3,800 | — | no |
| Discharge temperature [ASUMSI] | 93.5 °C | ≤ 150 °C | 56.5 K | no |
| Suction superheat | 10.00 K | ≥ 10 K | — | yes (sr.superheat, 27.95 USD/h per K) |

SR motor shared with sr-k2 (W_SR2 held at its base value in the unit problem). The intercooler must cool (SR1.T2 ≥ Tsw, v10 SR.ic.cool).

## 9. Contour and cost curve

![steps 9-11](results/fig_step9.png)

Left: unit cost on the casing's own DOF (P₂, equivalently speed) over 29.318–32.318 bar a, the range of the v10 points behind the price; circles: plant J*(P₂) from v10; lines where a constraint crosses. Right: unit cost over P₂ and the loop flow (inlet following P₂ as in v10), with every constraint line that falls in the window (motor, surge control line, stonewall, speed limits, 150 °C) and the unit optimum for each flow.

## 10. Optimum (IPOPT)

| Unit problem | P₂* (bar a) | W (MW) | N (rpm) | Surge margin (%) | Active | Plant cost of this P₂ (USD/h, v10 fit) |
|---|---|---|---|---|---|---|
| fixed inlet | 31.8149 | 41.175 | 3,624 | 31.1 | none | 0.74 |
| inlet response | 30.8368 | 40.556 | 3,600 | 31.6 | none | 0.00 |

With its inlet held at the v10 values and the quadratic interface price, the casing alone goes to P₂ = 31.815 bar a (no constraint); the plant pays 0.74 USD/h for that pressure (v10 fit). The fixed-inlet cost misses that the casing's own flow and suction state move with P₂ (dF/dP₂ = 3.5 mol/s per bar, dP₁/dP₂ = 0.0012, dT₁/dP₂ = 0.010 K per bar along the v10 points), and those moves are set by the rest of the plant: the casing and the rest are not separable on P₂ (4 Dec rule), as the loop studies found for the loops (model/v10/results/loop_*_coupling.json). With the inlet following P₂ as in v10, the unit optimum is P₂ = 30.8368 bar a against the plant value 30.8183 bar a (plant cost 0.000 USD/h; rms of the price fit 0.00 USD/h). P_SR,m is a free direction of the plant; the unit optimum (with the inlet response) is the plant optimum.

## 11. Verification

| Unit problem | Grid best P₂ (bar a) | Grid step (bar) | |IPOPT − grid| (bar) | Starts converged | Spread of the optima (bar) |
|---|---|---|---|---|---|
| fixed inlet | 31.8683 | 0.0500 | 0.0534 | 4/4 | 0.00000 |
| inlet response | 30.8183 | 0.0500 | 0.0185 | 4/4 | 0.00000 |

IPOPT and the grid agree within the grid step.

## 12. Self-optimising control

Each candidate CV of the casing is held at its nominal value, shifted by its measurement error (benchmark noise: flow 1 %, temperature 1 K, low-side pressure 0.2 bar, high-side pressure 1 bar, shaft power 1 % [ASUMSI]), while every other operating variable of the plant is re-optimised, for the nominal case and four disturbances (seawater 3 and 9 °C, feed ±10 %); loss = J − J*(d). Every point is checked with the site flash; a point counts only if IPOPT converged to its full tolerance and the LNG is at −155 °C (a colder LNG is never optimal, so such a point is a poor local solution). Units of the CVs: temperatures in K, pressures bar a, flows mol/s, powers MW shaft; R:x = flow x divided by the feed flow.

| CV | Setpoint | Noise | Valid points | Worst loss, no noise (USD/h) | Worst loss with noise (USD/h) | Worst per case: nominal / sw 3 °C / sw 9 °C / feed −10 % / feed +10 % | Mean (USD/h) | Not valid |
|---|---|---|---|---|---|---|---|---|
| SR1.T2 | 366.614 | 1.000 | 15/15 | 0.24 | 0.65 | 0.1 / 0.6 / 0.7 / 0.6 / 0.1 | 0.21 | — |
| sr.Pm | 30.818 | 1.000 | 15/15 | 0.36 | 2.21 | 0.8 / 2.1 / 2.2 / 1.4 / 0.9 | 0.68 | — |
| R:F.sr | 0.592 | 0.008 | 10/15 | 0.60 | 5.17 | 2.2 / 4.8 / 5.2 / 0.3 / — | 1.67 | feed-10 +0.00837, feed-10 -0.00837, feed+10 +0, feed+10 +0.00837 … |
| sr.Pm/sr.Pl | 14.495 | 1.442 | 12/15 | 0.16 | 10.15 | 7.7 / 8.4 / 10.1 / — / 9.5 | 5.06 | feed-10 +0, feed-10 +1.44, feed-10 -1.44 |
| F.sr | 6,110.327 | 61.103 | 12/15 | 213.61 | 213.61 | 1.1 / 3.1 / 3.4 / 213.6 / — | 46.01 | feed+10 +0, feed+10 +61.1, feed+10 -61.1 |
| sr.Pl | 2.126 | 0.200 | 9/15 | 62.32 | 246.79 | 218.9 / 246.8 / 227.3 / 62.3 / 1.1 | 89.37 | nominal -0.2, Tsw9 -0.2, Tsw15 -0.2, feed-10 -0.2 … |

Ranked by worst loss over the points that are all valid: **SR1.T2** 0.65 USD/h (no noise 0.24); **sr.Pm** 2.21 USD/h (no noise 0.36). Candidates with points that are not valid (the hold is infeasible there, e.g. beyond a plant limit, or IPOPT found no verified optimum on the fast path or after a rebuild): R:F.sr (10/15), sr.Pm/sr.Pl (12/15), F.sr (12/15), sr.Pl (9/15). A casing flow held at its nominal value cannot follow a ±10 % feed change (F.sr: feed −10 % 213.6, feed +10 % — USD/h, blank = not valid); held as a ratio to the feed (ratio control, R:F.sr) the worst loss is 5.17 USD/h (10/15 valid). The suction pressure sr.Pl is pinned in the plant by the exchanger UA and superheat limits (its price curvature in step 7 is large), so holding it costs much more under noise than holding a free-direction variable. This is the casing's own SOC: one CV of the casing held, the rest of the plant optimal; the plant-level CV set for the four free directions is chosen together (model/v10/results/loop_*_soc.json, WS4). The SR1 discharge temperature (also the intercooler inlet) is the best casing CV (worst 0.65 USD/h): SR1.T2 is one of the plant's free directions; P_SR,m is close (2.21 USD/h).

**Control loops and tuning** (FOPTD models, SIMC τ_c = θ against Ziegler–Nichols; `equipment/tools/tuning.py`):

| Loop | k | τ (s) | θ (s) | SIMC K_c / τ_I (s) | SIMC M_s | ZN K_c / τ_I (s) | ZN M_s |
|---|---|---|---|---|---|---|---|
| Speed → suction pressure (bar per % speed) | -0.0551 | 2.93 | 1.50 | -17.705 / 2.93 | 1.59 | -30.468 / 4.26 | 2.19 |
| Anti-surge: recycle valve → suction flow | 1.0000 | 1.00 | 0.30 | 1.667 / 1.00 | 1.59 | 2.651 / 0.90 | 2.33 |
| Motor power limiter: speed setpoint → shaft power (MW per % speed) | 2.5067 | 2.00 | 0.50 | 0.798 / 2.00 | 1.59 | 1.245 / 1.53 | 2.37 |

Suction model: C dP₁/dt = F_in − F_c(N, P₁, P₂), C = V/(Z R T₁) = 20,066 mol/bar for V = 300 m³ [ASUMSI: suction drum, header and vapour space]; ∂F_c/∂P₁ = 6,856 mol/s per bar at fixed speed (map) gives τ = 2.93 s; F_in held (no evaporator self-regulation, the conservative case); delay 1.0 s drive speed loop + 0.5 s transmitter [ASUMSI]. Anti-surge: recycle valve gain 1, τ 1.0 s, θ 0.3 s [ASUMSI]. Power limiter: τ 2.0 s, θ 0.5 s [ASUMSI].

Speed loop: the SR train speed holds the CV from step 12 (shared with sr-k2). Anti-surge per casing: SR1 recycle from the intercooler outlet to the SR suction drum. Power limiter on the SR motor (both casings), not active at the base.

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
| 1 | Inlet S63: T, P, F | -88.21 °C, 2.126 bar a, 6,110.3 mol/s | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json |
| 2 | Composition N2/C1/C2/C3 | 0.0743 / 0.6488 / 0.2769 / 0.0000 | Partial | Jensen (2003) Table E.1 wt % converted to mol % (CONTEXT §9); held fixed in v10 |
| 3 | Outlet S49: T, P | 93.46 °C, 30.818 bar a | Partial | v10 mode I; the pressure is a plant optimum |
| 4 | Shaft power | 40.544 MW | Partial | v10 mode I at ηₛ 0.82 |
| 5 | Suction volume flow | 42.97 m³/s (SATE 42 m³/s) | Confirmed | Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md), subcooling column; agreement 2.3 % |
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
| 18 | Suction volume for the dynamic model | 300 m³ | Not yet | [ASUMSI] drum, header, vapour space |
| 19 | Drive and transmitter delays; recycle valve; power dynamics | 1.0 + 0.5 s; τ 1.0 s, θ 0.3 s; τ 2.0 s, θ 0.5 s | Not yet | [ASUMSI] |
| 20 | Interface price of P₂ (plant J*: slope, curvature) | -0.02 USD/h/bar, 1.5 USD/h/bar² | Partial | v10, 7 valid held-P₂ points (equipment/tools/ws2b/runs/prices.json) |
| 21 | Unit optimum P₂ (inlet response) | 30.8368 bar a (plant 30.8183) | Partial | IPOPT on the unit problem, grid-checked |
| 22 | Best single CV of the casing (step 12) | SR1.T2 = 366.614, worst loss 0.65 USD/h | Partial | v10 plant runs, 5 cases × 3 noise levels |

