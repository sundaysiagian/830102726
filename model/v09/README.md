# MFC-25 v0.9 · integrated steady-state model

> Status 15 Dec: cross-check model. The re-check in `AGENTS.md` §6 (P1–P12) applies. In particular, the R1/R2/R3 "ratio control" below is a circulation-to-feed analysis, not the reviewed FF-1/FF-2/FF-3 make-up design (`AGENTS.md` §4).

Hammerfest LNG System 25 (Statoil–Linde mixed fluid cascade), from the feed-gas seawater cooler to high-pressure LNG at −155 °C and 62 bar a. Three refrigerant cycles: precooling (PR, ethane/propane), liquefaction (LR, ethane/methane/propane), subcooling (SR, methane/ethane/nitrogen). Scrub column, NRU, end flash, pretreatment and power generation lie outside the model boundary.

v0.9 sits on top of the v0.8 code (`../gpt-v0.8/code`): it imports the v0.8 thermodynamics (Peng–Robinson with fitted k_ij), the exchanger segmenting and the fixed-area problem, and never edits a v0.8 file. With v0.8 settings `core9.Fixed9` reproduces the v0.8 nominal optimum to 2 × 10⁻⁹ MW (`test9.py`).

## Problem

Minimise net shaft power J = W_PR + W_LR + W_SR − W_expander over 11 operating variables u = [PR flow to ANG, AMR, BNG, BMR; LR flow; SR flow; PR evaporation pressures A, B; LR and SR suction pressures; SR intermediate pressure], for fixed exchanger areas:

- 6 equalities: UA of each bundle (ANG, AMR, BNG, BMR, L, S) equals its installed value, UA = Σ ΔQₖ / ΔT_lm,k over 96 segments with a flash in every segment;
- 16 inequalities: motor power ≤ rating (65 / 32 / 65 MWe, B07 Table 1), SR intercooler approach, dry (superheated) return of each bundle, minimum approach ≥ 2 K in each bundle;
- specifications: NG outlet −21 °C (A), −53 °C (B), −80 °C (L), −155 °C (S); refrigerant cooler outlets at seawater + 6 K; PR, LR, SR discharge 26 / 20 / 44.01 bar a.

Solved by SLSQP on smooth property maps, polished on exact properties, and accepted only after an exact replay (stream ledger with mass, component and energy balances, a finer 192-segment pinch check and the seawater cooler capacity check).

## Basis: v0.9 against v0.8

| Item | v0.8 | v0.9 | Reason / source |
| --- | --- | --- | --- |
| Return superheat floor | 2 K in every bundle | A 2 K; B, L, S 10 K | J03 MP data (A); J06, B19, J03 LP (B, L, S). v0.8's 2 K was not sourced |
| Design point | B 3.3 bar, SR suction 2.6 bar, pinch 2 K | B 3.0 bar, SR suction 2.5 bar, design pinch 3 K, returns −7 / −30 / −56 / −83 °C | With 10 K floors the v0.8 areas have no feasible operation; areas re-sized at a 3 K design pinch (B19), operating floor 2 K |
| PR discharge pressure | fixed 26 bar | also treated as a degree of freedom, limited by PR condenser capacity | J06 reports the condenser at maximum cooling as an active constraint |
| Solver acceptance | SLSQP success flag | flag, or equalities and inequalities met to tolerance; the exact replay decides | SLSQP stops on its iteration limit at feasible points |
| Disturbance paths | direct solve | continuation in small parameter steps with step halving | Large disturbances fail from a cold start |
| EOS | PR only | PR base plus a GERG-2008 exchanger scenario | Audit F1: PR and GERG-2008 differ at liquefier conditions |
| Ratio valves R1, R2 | flow valves at the hot-side inlets LR.B, SR.L | the let-down valves into the LIQ and SUB shells | SR.L is only 0.26 bar above its bubble pressure (GERG-2008), a flashing risk for a valve or meter there |
| Make-up R3 | shut | into the PR LP suction drum, setpoint from the PR inventory controller | Supervisor's drawing; zero for a sealed loop |
| SOC candidates | flows, pressures | flows, pressures, return superheats, warm-end approaches, with measurement error | The ratio operating window is narrower than a ±1 % flow error |

## Results (all read from `results/`)

### Design point and areas (`study9.json` → `design`)

Areas sized at PR 26 / 8.7 / 3.0 bar, LR 20 / 2.5 bar, SR 44.01 / 2.5 bar, SR intermediate 15 bar, returns −7 / −30 / −56 / −83 °C. UA (MW/K): ANG 1.634, AMR 10.266, BNG 2.478, BMR 4.447, L 11.795, S 8.359. Pinch 3 K in BNG, L and S. Design-mode power 127.29 MW.

### Nominal operating optimum (`study9.json` → `nominal`)

- Net shaft power **125.84 MW** (motors 54.83 / 28.08 / 47.45 MWe, expander recovers 0.61 MW), 205.0 kWh per tonne of HP LNG.
- R1 = LR/NG = 0.9068 kg/kg, R2 = SR/NG = 0.7805 kg/kg; pressures A 8.705, B 3.004, LR 2.498, SR 2.492, SR intermediate 25.33 bar a.
- Active: return superheat of ANG (2 K), BNG and BMR (10 K). Five operating degrees of freedom (11 variables − 6 area equations), three used by active constraints, **two unconstrained**.
- Not active: LR superheat 10.69 K, SR 12.95 K; approaches L 2.62 K, S 2.66 K.
- Closure: area equations 6 × 10⁻⁹, unit energy balances 4 × 10⁻⁹ MW, plant energy balance 8 × 10⁻¹¹ MW, mass exact.

### PR discharge pressure (C6)

Lowering the PR discharge from 26 to 24.6 bar a saves 2.06 MW (123.78 MW). At 24.6 bar the PR condenser uses 0.988 of its capacity; at 24.5 bar it would exceed it. The active constraint is maximum condenser duty. The capacity is an assumption (1.20 × the v0.8 requirement), so the saving is conditional on it.

### Compressor efficiency

ηs 0.85: 121.27 MW. ηs 0.75: no operation within the seawater-cooler capacity (the last attempt reached 137.96 MW). ηs 0.82 is the base.

### Disturbances, re-optimised at fixed areas

| Case | Net MW | Active constraints |
| --- | --- | --- |
| Nominal (6 °C sea, 174.19 kg/s, xC2 0.057) | 125.84 | ANG, BNG, BMR superheat |
| Feed −10 % | 110.28 | AMR, BNG superheat; liquefier approach |
| Feed +5 % | 134.04 | ANG, BMR superheat |
| Feed +9.7 % (largest accepted) | 141.95 | ANG, BMR superheat |
| Seawater 3 °C | 124.40 | ANG, BNG, BMR superheat |
| Seawater 8.5 °C, full feed (largest accepted) | 127.76 | ANG, BNG superheat |
| Seawater 9 °C at 163.19 kg/s feed | 117.99 | ANG, BNG superheat; liquefier approach |
| Ethane +0.005 (xC2 0.062) | 125.31 | ANG, BNG superheat |
| Ethane down to xC2 0.0531 (largest accepted) | 126.40 | ANG, BMR superheat; BNG, L, S approach |
| Feed temperature 27 or 33 °C | 125.84 | unchanged: the feed cooler holds 12 °C |

Capacity at 6 °C seawater: about +9.7 % feed. At full feed: seawater up to about 8.5 °C.

### NG intermediate temperatures (`ends_grid9.json`, `figures/contour_NG_intermediate.png`)

Grid of the precooler A and B NG outlets, 0.5 K steps, each point reached by continuation and re-optimised. The design targets −21 / −53 °C are the best grid point. Half a kelvin off costs 60–136 kW. B outlets warmer than −53 °C have no converged solution except at A −21.5 °C.

### Cost against each variable (`sweep9.json`, `figures/cost_vs_*.png`)

One variable held, all others re-optimised:

| Variable | Optimum | Window with a converged solution | At the edges |
| --- | --- | --- | --- |
| R1 (kg/kg) | 0.9068 | 0.9036 – 0.9138 (−0.35 % / +0.78 %) | low: liquefier approach 2 K; high: LR and PR-A refrigerant-bundle superheat floors |
| R2 (kg/kg) | 0.7805 | 0.7780 – 0.7906 (−0.32 % / +1.30 %) | low: no new constraint active at the last point; high: PR-A refrigerant-bundle superheat, liquefier approach |
| PR A pressure (bar a) | 8.705 | 8.364 – 8.705 | optimum on the edge: ANG superheat floor |
| PR B pressure (bar a) | 3.004 | 2.986 – 3.004 | optimum on the edge; a multistart check finds no solution from 2.985 down to 2.9 bar (`edge_pB9.json`) |
| LR pressure (bar a) | 2.498 | 2.489 – 2.503 | low: liquefier approach; high: LR superheat |
| SR pressure (bar a) | 2.492 | 2.474 – 2.541 | low: no new constraint active at the last point; high: PR-A refrigerant-bundle superheat, liquefier approach |
| SR intermediate (bar a) | 25.33 | 22.81 – 25.93 (upper end of the scan) | flat: +57 kW at 22.8 bar |

The windows are narrow because each bundle's flow and pressure are tied by its area equation once its NG outlet temperature is fixed, and because the areas were sized at a 3 K pinch while the operating floor is 2 K, leaving 1 K of slack. R1 and R2 can move less than a ±1 % flow-meter error.

### Self-optimising control (`soc9.json`, `backoff9.json`, `pairing9.json`)

Brute-force loss for the two unconstrained degrees of freedom: 12 candidate variables (R1, R2, the five pressures, LR, SR and PR-A refrigerant-bundle return superheats, liquefier and subcooler warm-end approaches), 66 pairs, 8 disturbances (feed −10 % and +5 %, seawater 3, 4 and 7.5 °C, ethane 0.062 and 0.054, feed 33 °C). Each pair is held at its nominal optimal value and the plant re-optimised with the active constraints tracked. Measurement error [assumed]: flow ratio ±1 %, pressure ±0.02 bar, temperature difference ±0.5 K, worst of the four sign combinations.

- **The ratios are not self-optimising.** None of the 21 pairs with R1 or R2 stays feasible with a ±1 % flow error in any case, because the ratio windows are narrower than the error.
- Without measurement error five pairs are feasible in all 8 cases. Worst losses: Pm + liquefier approach 13.8 kW, LR superheat + subcooler approach 14.5 kW, Pm + LR superheat 15.3 kW, Pm + subcooler approach 19.0 kW, liquefier + subcooler approach 25.9 kW.
- With ±0.5 K error no pair is feasible in all 8 cases. The best three fail in one case each: −10 % feed for the liquefier pairs, xC2 0.054 for Pm + subcooler approach. In each failing case the PR bundle superheat floors cannot all be met.
- Back-off check: Pm + subcooler warm-end approach with the approach setpoint moved towards its 2 K floor:

| Approach setpoint | Error | Feasible cases | Worst loss |
| --- | --- | --- | --- |
| 2.66 K (optimum) | ±0.5 K | 7 / 8 | 49.0 kW |
| 2.52 K | ±0.5 K | 8 / 8 | 39.1 kW |
| 2.53 K, 2.55 K, 2.50 K | ±0.5 K | 7 / 8 | — |
| 2.66 K | ±0.3 K | 8 / 8 | 35.4 kW |
| **2.40 K** | **±0.3 K** | **8 / 8** | **20.9 kW** |

The liquefier-approach pair fails at −10 % feed at every setpoint tried (2.40–2.62 K, ±0.3 and ±0.5 K).

**Chosen:** SR intermediate pressure Pm at 25.33 bar a and subcooler warm-end approach at 2.40 K, constant setpoints. Worst loss 20.9 kW (0.017 % of the power), provided the approach (a difference of two temperatures) is measured within ±0.3 K. With ±0.5 K only a 2.52 K setpoint survives, which leaves no margin. The single-equipment study of the subcooler (equipment 5, 10 Dec) chose the same variable.

**Regulatory pairing.** With each bundle outlet temperature held by its refrigerant flow, the five remaining variables are the compressor pressures. The steady-state gain matrix from [pA, pB, pL, pS, Pm] to [ANG superheat, BNG superheat, BMR superheat, subcooler approach, Pm] is lower triangular, so the RGA is the identity:

- ANG superheat ← pA, −294 K/bar;
- BNG superheat ← pB, −111 K/bar;
- BMR superheat ← pL, −53.2 K/bar (the LR flow crosses precooler B);
- subcooler approach ← pS, +38.9 K/bar;
- Pm ← its own controller.

Tuning, with τ 120 s and θ 15 s assumed for the thermal loops: SIMC (τc = θ) overshoots 4.5 %, Ziegler–Nichols 54 %. SIMC is chosen.

**Plantwide structure:**

| Layer | Loops |
| --- | --- |
| Inner flow loops | FFC R1, R2, R3 and the four PR bundle valves |
| Temperature loops | Bundle outlet temperatures (−21, −53, −80, −155 °C) set the flow setpoints: R1 from the liquefier NG outlet, R2 from the LNG temperature |
| Constraint and self-optimising layer | Superheat and approach controllers set the compressor suction-pressure setpoints; Pm at its setpoint |
| Selectors | The active set moves with feed: at −10 % feed AMR replaces ANG, BMR leaves and the liquefier approach becomes active |
| Condenser | With PR discharge free, the PR condenser runs at maximum duty |

### Ratio control (`ratio9.json`, `figures/ratio_control_v09.png`)

| Station | Reference (measured) | Controlled flow and valve | Value PR / GERG-2008 (re-optimised) | PR optimum over the 8 disturbances |
| --- | --- | --- | --- | --- |
| R1 before LIQ | NG mass flow at NG.B (62 bar, −53 °C) | LR flow, metered at LR.B (liquid, 8.7 bar above its bubble pressure); valve = LR let-down into the LIQ shell | 0.9068 / 0.9156 kg/kg | 0.9022 – 0.9071 |
| R2 before SUB | NG mass flow at NG.L (62 bar, −80 °C) | SR flow, metered warm at SR.0 (gas); valve = SR let-down into the SUB shell after the expander | 0.7805 / 0.7358 kg/kg | 0.7747 – 0.7824 |
| R3 from System 27 | PR LP return flow (159.7 kg/s) | make-up into the PR LP suction drum | 0 for a sealed loop; 3.1 × 10⁻⁴ for a loss of 10⁻⁴ kg per kg circulated | setpoint from the PR inventory controller |

- Each ratio station is one valve on one flow, set in ratio to a measured reference. R1 and R2 are closed circulations; the same mass returns to the compressors. R3 balances total mass only when make-up equals loss. Each species balances only if the make-up grade equals the grade lost (90 wt % ethane make-up drifts ethane by +45 kg/h at 0.05 kg/s).
- Valve check (IEC 60534, GERG-2008 properties):
  - LR let-down: Δp 17.5 bar, flashing and choked, rated Kv 315 m³/h, travel 0.45 / 0.70 / 0.90 at 100 / 154.6 / 200 kg/s.
  - SR let-down: Δp 7.5 bar, flashing and choked, rated Kv 461 m³/h, travel 0.44 / 0.68 / 0.90 at 85 / 133.0 / 175 kg/s.
- A valve at SR.L (the v0.8 location) would sit 0.26 bar above the bubble pressure, which is why R2 is metered warm and throttled at the let-down.
- Because the ratio windows are narrower than a flow-meter error, R1 and R2 act as feedforward. Their setpoints come from the temperature loops above.

### GERG-2008 scenario (`gerg_optimum9.json`, `gerg_nominal_streams9.json`)

- At the PR optimum's flows, GERG-2008 properties give a liquefier temperature cross of −5.9 K, an SR return superheat of 0.46 K (floor 10 K) and wet PR-A returns (−0.6 / −0.7 K). The PR optimum is not feasible on GERG-2008 properties.
- Re-optimised on GERG-2008 exchanger properties (areas re-sized at the same design point): 122.51 MW (−2.6 %), R1 0.9156 (+1.0 %), R2 0.7358 (−5.7 %). The LR superheat floor joins the active set.
- Consequence for control: ratio setpoints computed by either model cannot be applied open loop; they need feedback from measured temperatures.

### Compressors against B07 (`compressors9.json`)

| Train | Motor (MWe) | Rating | Isentropic head (kJ/kg) | B07 polytropic head | First suction (m³/s) | B07 inlet |
| --- | --- | --- | --- | --- | --- | --- |
| PR | 54.83 | 65 | 132.6 | 135 | 29.9 | 36 |
| LR | 28.08 | 32 | 144.5 | 170 | 36.4 | 42 |
| SR | 47.45 | 65 | 283.7 | 320 | 39.5 | 42 |

## Agreement with published data

Model at the J03 Table E.5 feed (627 101 kg/h, 174.19 kg/s), product 170.47 kg/s (613.7 t/h) of high-pressure LNG.

| Quantity | Published | Model v0.9 | Comment |
| --- | --- | --- | --- |
| Total compressor power | 127 MW for 4.3 Mt/yr (OGJ) | 125.84 MW net shaft (PR discharge 26 bar); 123.78 MW at 24.6 bar | Ratio 0.991 in absolute power. The bases differ: 4.3 Mt/yr over 8760 h is 490.9 t/h of LNG, while the J03 feed run 8760 h would give 5.4 Mt/yr. On a per-tonne basis OGJ implies 258.7 kWh/t; the model gives 205.0 kWh/t of HP LNG before NRU and end flash. Not reconcilable from the sources |
| Compressor power, early estimate | about 150 MW (KU p.40) | 130.36 MWe at the motors | Estimate, not a design value |
| Power per train | PR 57, LR 32, SR 55 MW (ST02 Table 2.1) | 54.83 / 28.08 / 47.45 MWe | 0.96 / 0.88 / 0.86 of ST02; total 0.905 |
| Motor ratings | 65 / 32 / 65 MWe (B07 Table 1) | spare 10.2 / 3.9 / 17.6 MWe | LR closest to its rating |
| Vendor benchmark | "as low as 243 kWh/tLNG" (LI p.12) | 205.0 kWh/t HP LNG | Different product boundary (before NRU and end flash) |
| PR circulation | 446.37 kg/s (J03 E.5, NG1A(3)) | 487.81 kg/s | +9.3 % |
| LR circulation | 120.63 kg/s (J03 E.5) | 154.58 kg/s | +28.1 %. Cause not isolated; J03 gives the LR low pressure as about 4 bar, the model optimum is 2.50 bar a |
| SR circulation | 128.79 kg/s (J03 E.5) | 133.05 kg/s | +3.3 % |
| Compressor head and suction volume | PR 135 kJ/kg, 36 m³/s; LR 170, 42; SR 320, 42 (B07, polytropic) | PR 132.6 kJ/kg, 29.9 m³/s; LR 144.5, 36.4; SR 283.7, 39.5 (isentropic) | Model heads 0.85–0.98 of B07, suction volumes 0.83–0.94 |

## Limitations

- Isentropic compressor efficiency 0.82 and expander 0.76 are assumed (J03 uses 0.75, B19 0.85). No compressor maps: surge and choke are not checked.
- Seawater cooler capacity (UA and water flow) is set at 1.20 × the v0.8 requirement, an assumption. The PR discharge optimum depends on it.
- The feed composition is the generic four-component J06 gas; the scrub column is an equivalent propane cut.
- Dynamics are first-order-plus-dead-time models from v0.8 with assumed time constants; they serve PID tuning only.
- The GERG-2008 scenario uses GERG-2008 in the exchangers and the PR vapour model in the compressors, and is solved on smooth maps without the exact replay.

## Files

| Script | Writes | Run time (2 cores) |
| --- | --- | --- |
| `test9.py` | regression against v0.8 | 1 min |
| `study9.py` | `study9.json`, `nominal_streams9.csv`, `nominal_ledger9.json`: design, nominal, PR discharge scan, efficiency band, disturbances | 2 min |
| `study9b.py` | `study9b.json`, `ends_grid9.json`: continuation cases, capacity, NG setpoint grid | 11 min |
| `sweep9.py` | `sweep9.json`: cost against each variable, others re-optimised | 5 min |
| `soc9.py` | `soc9.json`: self-optimising control loss study | 43 min |
| `backoff9.py` | `backoff9.json`: setpoint back-off for the best pairs (`DT_NOISE` sets the temperature error) | 2 min per setpoint list |
| `pairing9.py` | `pairing9.json`: gain matrix, RGA, SIMC and ZN for the pressure loops | < 1 min |
| `edge_pB9.py` | `edge_pB9.json`: multistart check of the PR B pressure edge | 3 min |
| `gerg9.py` | `gerg_<stem>.json`: GERG-2008 check of a stream table | 1 min |
| `gerg_run9.py` | `gerg_optimum9.json`: GERG-2008 re-optimisation | 1 min |
| `comp9.py` | `compressors9.json`: sections and trains against B07 | < 1 min |
| `ratio9.py` | `ratio9.json`: ratios, valve sizing, R3 | < 1 min |
| `fig9.py`, `fig_ratio9.py` | `figures/*.png` | < 1 min |
| `steps9.py` | `EQUIPMENT_12_STEPS.md` | < 1 min |

Run with the pinned environment of `../gpt-v0.8/requirements.txt` (numpy 2.4.6, scipy 1.17.1, CoolProp 8.1.0, numba 0.68.1): `python -I <script>`, in the order of the table.
