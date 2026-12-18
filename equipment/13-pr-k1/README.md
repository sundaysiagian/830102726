# Equipment 13 · pr-k1 · PR compressor, LP casing (section)

Low-pressure section of the propane–ethane precooling (PR) compressor. It takes the LP vapour from the LP suction drum (pr-sd-lp, boiled in the LP precooler sections NGPC-LP and RPC-LP) from P_PR,l to P_PR,m, and discharges into the side inlet of pr-k2, where the MP vapour joins. Driven, with pr-k2, by the PR motor pr-m (one shaft). SATE 2007 Table 1 gives the precooling train as one casing with 4 impellers and a side stream ('a 65 MW side stream compressor train'), so pr-k1 and pr-k2 are the two sections of one machine; the P&ID shows them as two positions, and v10 models them as PR1 and PR2.

Files: `code/run.py` (runs the steps for this casing), shared code in `equipment/tools/ws2b/` (`comp.py` casing model, map and unit NLP; `v10runs.py` plant runs on model v10; `steps.py` the twelve steps; `readme.py` this page), `results/steps.json` (every number below), `results/fig_step9.png` (steps 9–11). Plant runs: `equipment/tools/ws2b/runs/*.json`. Basis: model v10 mode I, corrected base (`model/v10/results/mode_I_released.json`, J* = 18,219.95 USD/h, W = 139.519 MW), Peng–Robinson, stream map `equipment/00-plant-map/stream_map.json`.

## 1. Inputs

| Stream | Name | From | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Q (m³/s) | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|
| S35 | Uap PR LP ke casing LP | pr-sd-lp | -31.22 | 2.909 | 5,447.0 | 184.3 | V | 35.62 | 0.0000 / 0.0000 / 0.7314 / 0.2686 |

Suction state: vapour, superheat 10.00 K above the dew point at 2.909 bar a (dew point -41.22 °C).

## 2. Outputs

| Stream | Name | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Q (m³/s) |
|---|---|---|---|---|---|---|---|---|
| S37 | Discharge casing LP | pr-k2 (titik campur) | 24.85 | 8.561 | 5,447.0 | 184.3 | V | 14.30 |

Closure on the stream map: mass 0.0e+00 kg/s; energy (F h out − Σ F h in − W) -0.046 kW. Shaft power 14.632 MW, motor electric power 15.085 MWe at η_motor 0.97 [ASUMSI].

## 3. Model

Isentropic compression with a constant isentropic efficiency, Peng–Robinson (same equations as v10, `optim/mfc/mfc.py` `comp`):

- s(T₂ₛ, P₂, z) = s(T₁, P₁, z); h₂ = h₁ + (h₂ₛ − h₁)/ηₛ; W = F (h₂ − h₁); P_e = W / 0.97 [ASUMSI];
- suction volume Q₁ = F Z₁ R T₁ / P₁; polytropic head (Schultz 1962, correction factor 1) n = ln(P₂/P₁)/ln(v₁/v₂), H_p = n/(n−1)(P₂v₂ − P₁v₁)/M;
- cost of electricity CE = 130.59 USD/h per MW shaft (plant.costs: fuel 9 USD/MMBtu [ASUMSI], CO₂ 86.69 EUR/t × 1.10, η_GT 0.42 NTNU TEP10 slides, η_motor 0.97 [ASUMSI]).

| Quantity | This casing | v10 / source |
|---|---|---|
| Shaft power W (MW) | 14.6324 | 14.6324 (v10); model − v10 = -0.007 kW |
| Discharge T₂ (°C) | 24.85 | 24.85 (v10) |
| Pressure ratio | 2.943 | — |
| Suction volume Q₁ (m³/s) | 35.62 | 36 m³/s, precooling train inlet (Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md)); model -1.0 % |
| Polytropic head H_p (kJ/kg) | 66.1 | 135 kJ/kg total for both PR sections (SATE 2007); this section 66.1, see 14 for the sum |
| Polytropic efficiency (from ηₛ 0.82) | 0.832 | — |
| Mass flow (kg/s) | 184.3 | — |

Efficiency sensitivity at the base inlet and pressures (casing alone):

| ηₛ | W (MW) | P_e (MWe) | T₂ (°C) | Cost (USD/h) |
|---|---|---|---|---|
| 0.75 | 15.998 | 16.493 | 28.90 | 2,089.2 |
| 0.82 | 14.632 | 15.085 | 24.85 | 1,910.9 |
| 0.90 | 13.332 | 13.744 | 20.98 | 1,741.0 |

Plant level (v10 re-optimised, every casing at the same ηₛ): ηₛ 0.82 gives 139.52 MW; ηₛ 0.90 gives 126.29 MW, this casing 13.080 MW, against Mosbergvik (2007), Oil & Gas Journal 105(14): 127,000 kW for 4.3 Mtpa; ηₛ 0.75 (Jensen 2003, pp. 17–18) gives 153.85 MW, this casing 16.175 MW. The 0.82 value [ASUMSI] stays the basis (v10); 0.90 matches the public 127 MW.

Compressor map **[ASUMSI]** (no Snøhvit map is public): constant-speed curve H/(H_d n²) = 1 + 0.35(1 − q) − 0.55(1 − q)², q = (Q₁/Q_d)/n, n = N/N_d; surge at q = 0.70, stonewall at q = 1.30, surge control line at 10 % margin, speed 3,300–3,800 rpm (SATE 2007 normal operating speed). Anchors: Q_d = 36.00 m³/s (SATE 2007 Table 1, precooling inlet volume flow); the v10 point at 3,600 rpm gives H_d = 65.8 kJ/kg. On this map the v10 point sits at q = 0.990, surge margin 29.3 %, stonewall margin 31.4 %. The map sets speed, surge and stonewall; ηₛ stays at the v10 value along it.

## 4. Disturbances

Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C; feed flow ±5 / ±10 %), every operating variable of the plant re-optimised (v10, valid = site flash agrees):

| Case | J* (USD/h) | P₁ (bar) | P₂ (bar) | F (mol/s) | T₁ (°C) | W (MW) | N (rpm) | Surge margin (%) | Motor load (% of limit) | Machine limits active |
|---|---|---|---|---|---|---|---|---|---|---|
| nominal | 18,220.0 | 2.909 | 8.561 | 5,447 | -31.22 | 14.632 | 3,600 | 29.3 | 85.4 | sr.Ph+, lr.motor+ |
| Tsw9 | 17,640.8 | 2.942 | 8.310 | 5,310 | -30.94 | 13.691 | 3,519 | 28.3 | 79.2 | sr.Ph+, lr.motor+ |
| Tsw15 | 18,832.1 | 2.873 | 8.832 | 5,595 | -31.52 | 15.669 | 3,686 | 30.3 | 91.9 | sr.Ph+, lr.motor+ |
| feed-5 | 17,035.1 | 3.166 | 9.051 | 5,087 | -29.13 | 13.313 | 3,499 | 20.2 | 76.3 | sr.Ph+, lr.motor+ |
| feed+5 | 19,461.7 | 2.679 | 8.102 | 5,808 | -33.19 | 15.968 | 3,726 | 36.4 | 94.9 | sr.Ph+, lr.motor+ |
| feed-10 | 15,907.4 | 3.424 | 9.594 | 4,677 | -27.17 | 12.027 | 3,439 | 8.2 | 67.5 | sr.Ph+, lr.motor+ |
| feed+10 | 20,833.4 | 2.709 | 8.085 | 6,218 | -32.93 | 16.883 | 3,757 | 39.5 | 100.0 | sr.Ph+, pr.motor+, lr.motor+ |

Suction-condition disturbances on the casing alone (flow and discharge pressure held):

| Case | ΔW (kW) | T₂ (°C) | Q₁ (m³/s) | N (rpm) | Surge margin (%) |
|---|---|---|---|---|---|
| T1+5K | 347.0 | 30.14 | 36.48 | 3,648 | 30.0 |
| T1-5K | -349.7 | 19.55 | 34.77 | 3,551 | 28.5 |
| P1+0.2bar | -1,027.4 | 21.45 | 33.19 | 3,454 | 27.2 |
| P1-0.2bar | 1,115.8 | 28.49 | 38.41 | 3,758 | 31.5 |

Seawater 3 → 9 °C moves this casing from 13.691 to 15.669 MW and from 3,519 to 3,686 rpm on the map; surge margin 28.3 → 30.3 %. On the assumed map the surge margin falls below the 10 % control line at feed-10 (8.2 %): the anti-surge recycle opens there unless the speed or the flow split moves; with a vendor map this check is the first to redo.

## 5. Manipulated variable

speed setpoint of the variable-speed drive (motor pr-m). At the base: 3,600 rpm; at fixed suction state and discharge pressure, +1 % speed passes 388.1 mol/s more and takes 1.042 MW more shaft power (map). pr-k1 has no speed of its own: it shares the shaft with pr-k2, so one speed setpoint moves both sections. v10 treats W_PR1 and W_PR2 as two independent MVs; on one shaft the second degree of freedom is the split between MP and LP vapour, set by the precooler level valves lv1–lv4 (equipment 28–31) through the MP and LP pressures.

## 6. Controlled variables

| Candidate CV | Value at the base |
|---|---|
| Suction pressure P₁ (bar a) | 2.909 |
| Discharge pressure P₂ (bar a) | 8.561 |
| Flow F (mol/s) | 5,447.0 |
| Suction volume Q₁ (m³/s) | 35.62 |
| Surge margin (%) [ASUMSI map] | 29.3 |
| Speed (rpm) [ASUMSI map] | 3,600 |
| Shaft power (MW) | 14.632 |
| Discharge temperature (°C) | 24.85 |

Candidates for the speed loop of the PR train: P_PR,l (suction of this section), P_PR,m (its discharge), the LP flow, the pressure ratio, the discharge temperature, the section's power.

## 7. Objective

J_unit(P₂) = CE · W(P₂; inlet) + price(P₂). The price of an interface variable x is read from v10: x is held at x* + kδ, every other operating variable of the plant is re-optimised (as `optim/mfc/lossmap.py`), and the cost of the rest of the plant J_rest = J* − CE · W_casing is fitted with a quadratic through the points with |k| ≤ 2 (at least 3 points). Slope = local price; curvature = how fast it changes.

| Role | Variable | Step δ | Valid points | Plant J*: slope / curvature | Rest of plant: slope / curvature | dW_casing/dx (MW) |
|---|---|---|---|---|---|---|
| outlet | pr.Pm | 0.2500 | 7/7 | -1.22 / 124.5 | -477.36 / 83.9 | 3.6461 |
| inlet | pr.Pl | 0.1000 | 6/7 | 4.55 / 839.7 | 941.47 / 2,618.0 | -7.1745 |
| flow | F.pr2 | 27.2352 | 7/7 | 0.00 / 0.0 | -0.63 / 0.0 | 0.0049 |

Units: USD/h per bar (per mol/s for flows) and per bar² (per (mol/s)²).

The outlet price is large and negative because P_PR,m is also the boiling pressure of the MP precooler sections: a higher P_PR,m reduces the PR flow the plant needs at MP.

## 8. Constraints

| Constraint | Value | Limit | Margin | Active in the plant (shadow price) |
|---|---|---|---|---|
| Motor pr-m (shaft rating, IEC 60034-1 §5.5.3), shared with PR2 | 55.488 MW | 65 MW | 9.512 MW | no (PR motor at 85.4 % of 65 MW) |
| Surge margin [ASUMSI] | 29.3 % | ≥ 10 % | 19.3 points | no |
| Stonewall q ≤ 1.30 [ASUMSI] | 0.990 | 1.30 | 0.310 | no |
| Speed (rpm) | 3,600 | 3,300–3,800 | — | no |
| Discharge temperature [ASUMSI] | 24.9 °C | ≤ 150 °C | 125.1 K | no |
| Suction superheat | 10.00 K | ≥ 10 K | — | yes, at the evaporator outlet (pr2.superheat, 7.59 USD/h per K) |

The PR motor limit is shared: W_PR1 + W_PR2 ≤ 65 MW shaft (67.01 MWe electric). The unit problem holds W_PR2 at its base value (40.856 MW), so pr-k1 sees 24.144 MW of the motor.

## 9. Contour and cost curve

![steps 9-11](results/fig_step9.png)

Left: unit cost on the casing's own DOF (P₂, equivalently speed) over 7.811–9.311 bar a, the range of the v10 points behind the price; circles: plant J*(P₂) from v10; lines where a constraint crosses. Right: unit cost over P₂ and the loop flow (inlet following P₂ as in v10), with every constraint line that falls in the window (motor, surge control line, stonewall, speed limits, 150 °C) and the unit optimum for each flow.

## 10. Optimum (IPOPT)

| Unit problem | P₂* (bar a) | W (MW) | N (rpm) | Surge margin (%) | Active | Plant cost of this P₂ (USD/h, v10 fit) |
|---|---|---|---|---|---|---|
| fixed inlet | 9.3112 | 15.848 | 3,728 | 26.8 | P2_ub | 34.10 |
| inlet response | 8.5711 | 14.669 | 3,603 | 29.3 | none | -0.01 |

With its inlet held at the v10 values and the quadratic interface price, the casing alone goes to P₂ = 9.311 bar a (the high end of the range where the price is known); the plant pays 34.10 USD/h for that pressure (v10 fit). The fixed-inlet cost misses that the casing's own flow and suction state move with P₂ (dF/dP₂ = 592.5 mol/s per bar, dP₁/dP₂ = -0.0779, dT₁/dP₂ = -0.651 K per bar along the v10 points), and those moves are set by the rest of the plant: the casing and the rest are not separable on P₂ (4 Dec rule), as the loop studies found for the loops (model/v10/results/loop_*_coupling.json). With the inlet following P₂ as in v10, the unit optimum is P₂ = 8.5711 bar a against the plant value 8.5612 bar a (plant cost -0.006 USD/h; rms of the price fit 0.15 USD/h). P_PR,m is a free direction of the plant: the unit optimum (with the inlet response) is the plant optimum.

## 11. Verification

| Unit problem | Grid best P₂ (bar a) | Grid step (bar) | |IPOPT − grid| (bar) | Starts converged | Spread of the optima (bar) |
|---|---|---|---|---|---|
| fixed inlet | 9.3112 | 0.0250 | 0.0000 | 4/4 | 0.00000 |
| inlet response | 8.5612 | 0.0250 | 0.0099 | 4/4 | 0.00000 |

The fixed-inlet optimum sits on the upper end of the price range in every start: the unit problem without the inlet response has no interior optimum.

## 12. Self-optimising control

Each candidate CV of the casing is held at its nominal value, shifted by its measurement error (benchmark noise: flow 1 %, temperature 1 K, low-side pressure 0.2 bar, high-side pressure 1 bar, shaft power 1 % [ASUMSI]), while every other operating variable of the plant is re-optimised, for the nominal case and four disturbances (seawater 3 and 9 °C, feed ±10 %); loss = J − J*(d). Every point is checked with the site flash; a point counts only if IPOPT converged to its full tolerance and the LNG is at −155 °C (a colder LNG is never optimal, so such a point is a poor local solution). Units of the CVs: temperatures in K, pressures bar a, flows mol/s, powers MW shaft; R:x = flow x divided by the feed flow.

| CV | Setpoint | Noise | Valid points | Worst loss, no noise (USD/h) | Worst loss with noise (USD/h) | Worst per case: nominal / sw 3 °C / sw 9 °C / feed −10 % / feed +10 % | Mean (USD/h) | Not valid |
|---|---|---|---|---|---|---|---|---|
| PR1.T2 | 298.003 | 1.000 | 15/15 | 16.85 | 25.33 | 1.0 / 8.3 / 9.4 / 25.3 / 7.5 | 6.12 | — |
| pr.Pm | 8.561 | 0.200 | 15/15 | 55.64 | 75.13 | 2.5 / 12.4 / 14.1 / 75.1 / 45.3 | 21.06 | — |
| F.pr2 | 5,447.049 | 54.470 | 15/15 | 96.75 | 111.63 | 0.4 / 4.2 / 5.1 / 102.4 / 111.6 | 38.57 | — |
| R:F.pr2 | 0.527 | 0.007 | 12/15 | 7.84 | 14.94 | 0.7 / 5.2 / 6.3 / — / 14.9 | 3.73 | feed-10 +0, feed-10 +0.00746, feed-10 -0.00746 |
| pr.Pm/pr.Pl | 2.943 | 0.214 | 8/15 | 3.06 | 23.35 | 0.0 / 18.7 / 23.3 / — / 7.6 | 7.11 | nominal +0.214, nominal -0.214, Tsw9 -0.214, feed-10 +0 … |
| pr.Pl | 2.909 | 0.200 | 12/15 | 75.89 | 146.88 | 17.7 / 24.5 / 28.6 / 146.9 / 0.0 | 29.31 | Tsw9 +0.2, feed+10 +0, feed+10 +0.2 |

Ranked by worst loss over the points that are all valid: **PR1.T2** 25.33 USD/h (no noise 16.85); **pr.Pm** 75.13 USD/h (no noise 55.64); **F.pr2** 111.63 USD/h (no noise 96.75). Candidates with points that are not valid (the hold is infeasible there, e.g. beyond a plant limit, or IPOPT found no verified optimum on the fast path or after a rebuild): R:F.pr2 (12/15), pr.Pm/pr.Pl (8/15), pr.Pl (12/15). A casing flow held at its nominal value cannot follow a ±10 % feed change (F.pr2: feed −10 % 102.4, feed +10 % 111.6 USD/h, blank = not valid); held as a ratio to the feed (ratio control, R:F.pr2) the worst loss is 14.94 USD/h (12/15 valid). The suction pressure pr.Pl is pinned in the plant by the exchanger UA and superheat limits (its price curvature in step 7 is large), so holding it costs much more under noise than holding a free-direction variable. This is the casing's own SOC: one CV of the casing held, the rest of the plant optimal; the plant-level CV set for the four free directions is chosen together (model/v10/results/loop_*_soc.json, WS4). For the PR train the casing's own candidates that stay valid include P_PR,m (also the MP evaporator pressure, a free direction): worst 75.1 USD/h, set by feed −10 % where the optimal P_PR,m moves by about 1 bar.

**Control loops and tuning** (FOPTD models, SIMC τ_c = θ against Ziegler–Nichols; `equipment/tools/tuning.py`):

| Loop | k | τ (s) | θ (s) | SIMC K_c / τ_I (s) | SIMC M_s | ZN K_c / τ_I (s) | ZN M_s |
|---|---|---|---|---|---|---|---|
| Speed → suction pressure (bar per % speed) | -0.0477 | 0.98 | 1.50 | -6.871 / 0.98 | 1.59 | -16.467 / 3.60 | 1.98 |
| Anti-surge: recycle valve → suction flow | 1.0000 | 1.00 | 0.30 | 1.667 / 1.00 | 1.59 | 2.651 / 0.90 | 2.33 |
| Motor power limiter: speed setpoint → shaft power (MW per % speed) | 1.0277 | 2.00 | 0.50 | 1.946 / 2.00 | 1.59 | 3.037 / 1.53 | 2.37 |

Suction model: C dP₁/dt = F_in − F_c(N, P₁, P₂), C = V/(Z R T₁) = 7,886 mol/bar for V = 150 m³ [ASUMSI: suction drum, header and vapour space]; ∂F_c/∂P₁ = 8,027 mol/s per bar at fixed speed (map) gives τ = 0.98 s; F_in held (no evaporator self-regulation, the conservative case); delay 1.0 s drive speed loop + 0.5 s transmitter [ASUMSI]. Anti-surge: recycle valve gain 1, τ 1.0 s, θ 0.3 s [ASUMSI]. Power limiter: τ 2.0 s, θ 0.5 s [ASUMSI].

Speed loop: the PR train speed controller holds the CV chosen in step 12 (PR1 and PR2 share it). Anti-surge: one recycle per section (LP discharge → LP suction drum and HP discharge → MP suction drum) with its own surge controller; the LP section's line is the one that moves with the LP flow. Power limiter: PI on the PR motor power (sum of both sections), low-selected with the speed controller output; not active at the base.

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
| 1 | Inlet S35: T, P, F | -31.22 °C, 2.909 bar a, 5,447.0 mol/s | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json |
| 2 | Composition N2/C1/C2/C3 | 0.0000 / 0.0000 / 0.7314 / 0.2686 | Partial | Jensen (2003) Table E.1 wt % converted to mol % (CONTEXT §9); held fixed in v10 |
| 3 | Outlet S37: T, P | 24.85 °C, 8.561 bar a | Partial | v10 mode I; the pressure is a plant optimum |
| 4 | Shaft power | 14.632 MW | Partial | v10 mode I at ηₛ 0.82 |
| 5 | Suction volume flow | 35.62 m³/s (SATE 36 m³/s) | Confirmed | Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md), precooling column; agreement -1.0 % |
| 6 | Equation of state | Peng–Robinson | Confirmed | Pak Risvan 28 Nov (CONTEXT §8); v10 choose("PR") |
| 7 | Isentropic efficiency ηₛ | 0.82 (sensitivity 0.75 / 0.90) | Not yet | [ASUMSI] v10; Jensen (2003, pp. 17–18) 0.75; Jensen & Skogestad (2006) 0.90; at 0.90 the plant needs 126.3 MW vs Mosbergvik (2007), Oil & Gas Journal 105(14): 127,000 kW for 4.3 Mtpa |
| 8 | Motor efficiency | 0.97 | Not yet | [ASUMSI] v10 plant.MOTOR |
| 9 | PR motor rating (shaft) | 65 MW | Partial | Siemens Energy (2020), All-electric LNG maximizes process control in the Arctic, p. 1 (context/papers/README.md); Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md) ("Driver rating (MWe)"); read as shaft power per IEC 60034-1:2004 clause 5.5.3: rated output = mechanical power at the shaft (context/papers/README.md) |
| 10 | PR motor load at the base | 55.488 MW shaft, 57.204 MWe (Statoil 2002: 57 MW) | Partial | Statoil (2002), Hammerfest LNG Energianlegg konsekvensutredning, p. 18 Table 2.1 (context/sources-gpt-v08/sources.md, ST02); early electrical design entries |
| 11 | Cost of electricity | 130.59 USD/h per MW shaft | Partial | v10 plant.costs (fuel 9 USD/MMBtu [ASUMSI], CO₂ 86.69 EUR/t, η_GT 0.42 NTNU TEP10 slides) |
| 12 | Compressor map (curve, surge 0.70, stonewall 1.30, 10 % surge control margin) | dimensionless, anchored at v10 and SATE flow | Not yet | [ASUMSI] typical multistage centrifugal curve; no Snøhvit map is public (CONTEXT §6) |
| 13 | Speed range | 3,300–3,800 rpm (v10 point at 3,600 rpm) | Partial | Bernocchi et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1 (context/papers/hammerfest-plant-sources.md) "Normal operating speed"; placing v10 at 3,600 rpm is [ASUMSI] |
| 14 | Discharge temperature limit | 150 °C | Not yet | [ASUMSI] typical limit for seals and impeller material; not binding |
| 15 | Suction superheat ≥ 10 K | 10 K | Partial | Jensen & Skogestad (2006), v10 constraint |
| 16 | Seawater range | 3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C) | Partial | thinkstep (2017) p. 51; 6 K cooler approach [ASUMSI] (PLAN §0) |
| 17 | Measurement noise for SOC | flow 1 %, T 1 K, low-side P 0.2 bar, high-side P 1 bar, power 1 % | Partial | Verheyleweghen & Jäschke benchmark levels (CONTEXT §5); power 1 % [ASUMSI] |
| 18 | Suction volume for the dynamic model | 150 m³ | Not yet | [ASUMSI] drum, header, vapour space |
| 19 | Drive and transmitter delays; recycle valve; power dynamics | 1.0 + 0.5 s; τ 1.0 s, θ 0.3 s; τ 2.0 s, θ 0.5 s | Not yet | [ASUMSI] |
| 20 | Interface price of P₂ (plant J*: slope, curvature) | -1.22 USD/h/bar, 124.5 USD/h/bar² | Partial | v10, 7 valid held-P₂ points (equipment/tools/ws2b/runs/prices.json) |
| 21 | Unit optimum P₂ (inlet response) | 8.5711 bar a (plant 8.5612) | Partial | IPOPT on the unit problem, grid-checked |
| 22 | Best single CV of the casing (step 12) | PR1.T2 = 298.003, worst loss 25.33 USD/h | Partial | v10 plant runs, 5 cases × 3 noise levels |

