# Equipment 25 · sr-exp · SR liquid expander with generator (25-CT-101)

Liquid (two-phase outlet) expander of the subcooling refrigerant, tag 25-CT-101, driving a generator, parallel to the JT bypass 25-PV-1282B (Havtil (2024), investigation report 2023/809, §4.1 p. 10 (context/papers/hammerfest-plant-sources.md): "to 3.1 barg, via either valve 25-PV-1282B or turbine 25-CT-101", the turbine drives a generator; Jensen (2003) §3.1 p. 10: "Trykkavspenningen ... skjer delvis i turbin og over en ventil"). It takes the subcooled SR liquid from the tube side of the subcooling SWHE (schx) down to the shell pressure while producing work, so the SR leaves colder and with less vapour than through the valve: more refrigeration per mole of SR. The integrated v10 basis lets the whole SR down through the bypass (stream S57 = 0 in the stream map, D5); this unit computes what routing the SR through the expander is worth to the plant, with v10 re-optimised.

Files: `code/run.py` (runs the steps for this unit), shared code in `equipment/tools/ws2d/` (`valves.py` valve and expander model, `v10runs.py` plant runs on model v10, `steps.py` the twelve steps, `notes.py` and `readme.py` this page), `results/steps.json` (every number below), `results/fig_step9.png` (steps 9–11). Plant runs: `equipment/tools/ws2d/runs/*.json`. Basis: model v10 mode I, corrected base (`model/v10/results/mode_I_released.json`, J* = 18,219.95 USD/h, W = 139.519 MW), Peng–Robinson, stream map `equipment/00-plant-map/stream_map.json`.

## Results in one paragraph

At the mode I inlet (−155.00 °C, 57.5 bar a, 6,110.3 mol/s) and η = 0.80 [ASUMSI], the expander takes 172.6 J/mol out of the SR: 1.055 MW at the mode I flow, outlet -160.57 °C with vapour fraction 0.0520 against -158.97 °C / 0.0654 through the valve. With the whole SR through the expander and v10 re-optimised, the compressors need 384.8 USD/h less (W 136.572 MW vs 139.519 MW) and the generator returns 1.001 MWe (126.8 USD/h): plant benefit **511.7 USD/h** (J_net 17,708.3 USD/h). The benefit is monotone in the expander share and positive in every disturbance case; the expander should take the whole flow, the bypass only trims and covers trips. Implied η of the sister LNG expander 25-CT-102 from its published duty: 0.90.

## 1. Inputs

| Stream | Name | From | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|---|
| S57 | SR subcooled ke expander | schx (tube SR) | sr-exp | -155.00 | 57.500 | 0.0 | 0.0 | L | 0.0000 | 0.0743 / 0.6488 / 0.2769 / 0.0000 |

Inlet state at the valve (v10 mode I): -155.00 °C, 57.500 bar a. Phase check: L (site flash); bubble point at the inlet pressure -64.86 °C, so the liquid is subcooled by **90.14 K**; bubble pressure at the inlet temperature 4.441 bar a. No vapour enters the expander. Liquid density 569.6 kg/m³ (PR).

## 2. Outputs

| Stream | Name | From | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|---|---|
| S59 | SR setelah expander | sr-exp | sr-drum | -158.97 | 2.326 | 0.0 | 0.0 | 2P | 0.0654 | 0.0743 / 0.6488 / 0.2769 / 0.0000 |

Isenthalpic flash at 2.326 bar a (unit model): -158.97 °C, vapour fraction 0.0654 (v10: -158.97 °C). Closure on the stream map: mass 0.0e+00 kg/s, energy -0.000 kW. Superheat of the vapour leaving the evaporator this valve feeds: 10.00 K (limit 10 K, active).

## 3. Model

Isentropic expansion with a constant isentropic efficiency, Peng–Robinson (site `Thermo.expand`): h₂ₛ = h(P₂, s₁), h₂ = h₁ − η(h₁ − h₂ₛ), W = F(h₁ − h₂); generator power P_gen = η_gen·W, η_gen = 0.95 [ASUMSI]. In v10 the SR let-down row `sr.valve`, (h_out − h_in)/10³ = 0, becomes (h_out − h_in)/10³ = −φ·w/10³ with φ the share of F.sr through the expander and w the specific work at the solved inlet state (T_ng4, P_SR,h − 2.5 bar) and outlet pressure (P_SR,l + 0.2 bar); w is updated from the solved state until it moves by less than 0.01 J/mol. The site check runs with the site model's expander at the effective efficiency φη (mixing the expander and bypass outlets at one pressure is linear in h). The generator power is credited at the electricity value of the power island, CE·η_motor = 126.67 USD/h per MWe (a MWe from the generator replaces a MWe the motors draw).

| η | w (J/mol) | T₂ (°C) | Vapour out | W at mode I flow (MW) |
|---|---|---|---|---|
| 0.75 | 161.8 | -160.46 | 0.0528 | 0.989 |
| 0.80 | 172.6 | -160.57 | 0.0520 | 1.055 |
| 0.85 | 183.4 | -160.67 | 0.0512 | 1.121 |
| 1.00 | 215.8 | -160.99 | 0.0487 | 1.318 |
| valve (η = 0) | 0 | -158.97 | 0.0654 | 0 |

Efficiency anchor: the LNG expander 25-CT-102 at the same site (NTNU TEP10 slides, "Rotating equipment Snøhvit LNG Main Power Supply", slide 25: Ebara 10 TG153, 1.43 MW shaft, 54.5 bara / −160.4 °C / 531.2 t/h in, 1.2 bara out) gives, with the v10 feed composition for the LNG [ASUMSI] and PR, an isentropic duty of 1.593 MW and an implied η = 0.898. Liquid cryogenic expanders are usually quoted at 0.75–0.85 [ASUMSI, no published 25-CT-101 data]; 0.80 (v10 p['etaExp']) is the base, 0.75 / 0.85 the sensitivity, and the 25-CT-102 value shows the base is not optimistic.

## 4. Disturbances

Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C, warm-case start rule; feed ±5 / ±10 %), every operating variable of the plant re-optimised (v10, valid = site flash agrees):

Expander vs bypass in the plant (v10 re-optimised in every row; the active set is unchanged):

| Run | J (USD/h) | W comp (MW) | W exp (MW) | P_gen (MWe) | Credit (USD/h) | J_net (USD/h) | Benefit J* − J_net (USD/h) | F.sr (mol/s) | Valid |
|---|---|---|---|---|---|---|---|---|---|
| bypass (v10 basis) | 18,220.0 | 139.519 | 0 | 0 | 0 | 18,220.0 | 0 | 6,110.3 | yes |
| φ = 0.25, η 0.80 | 18,121.4 | 138.764 | 0.264 | 0.250 | 31.7 | 18,089.7 | 130.2 | 6,136.8 | yes |
| φ = 0.50, η 0.80 | 18,024.5 | 138.022 | 0.527 | 0.501 | 63.4 | 17,961.1 | 258.9 | 6,163.5 | yes |
| φ = 0.75, η 0.80 | 17,929.1 | 137.291 | 0.790 | 0.751 | 95.1 | 17,833.9 | 386.0 | 6,190.4 | yes |
| φ = 1.00, η 0.80 | 17,835.1 | 136.572 | 1.054 | 1.001 | 126.8 | 17,708.3 | 511.7 | 6,217.4 | yes |
| φ = 1, η 0.75 | 17,858.5 | 136.751 | 0.988 | 0.939 | 118.9 | 17,739.6 | 480.4 | 6,210.7 | yes |
| φ = 1, η 0.85 | 17,811.9 | 136.394 | 1.120 | 1.064 | 134.7 | 17,677.1 | 542.8 | 6,224.2 | yes |

Under the plant disturbances (φ = 1, η 0.80), against the bypass optimum of the same case:

| Case | J* bypass (USD/h) | J_net expander (USD/h) | Benefit (USD/h) | W exp (MW) | P_gen (MWe) | Valid |
|---|---|---|---|---|---|---|
| Tsw9 | 17,640.8 | 17,144.1 | 496.6 | 1.048 | 0.995 | yes |
| Tsw15 | 18,832.1 | 18,305.0 | 527.0 | 1.059 | 1.006 | yes |
| feed-5 | 17,035.1 | 16,847.2 | 188.0 | 0.991 | 0.942 | yes |
| feed+5 | 19,461.7 | 18,905.2 | 556.5 | 1.117 | 1.061 | yes |
| feed+10 | 20,833.4 | 20,158.5 | 674.9 | 1.192 | 1.132 | yes |

## 5. Manipulated variable

With the expander in line: the expander load (generator torque / speed set point) sets the flow through the expander; the bypass opening trims the rest (split range). As a plant DOF this is the share φ (0–1) of F.sr through the expander; F.sr itself stays the v10 free direction.

## 6. Controlled variables

Candidates as for the bypass (the SR let-down is one function): the SR shell exit superheat (sr.superheat, active), F.sr, F.sr / feed, the SR high pressure (sr.Ph, active at 60 bar). Expander-specific monitored variables: inlet subcooling (no flashing in the nozzles: inlet subcooled by 90.1 K), outlet vapour fraction, speed, generator power.

## 7. Objective

J_net = J(v10 with the expander row) − CE·η_motor·P_gen: the compressor cost of the re-optimised plant minus the value of the generator power. Unit DOF: φ. The benefit J* − J_net must be ≥ 0 at φ ≥ 0 (a work-producing let-down can always be run as a valve); every run below satisfies it.

Wide sweep (the flow held at x*(1 ± 2 … 35 %), outward from the optimum with warm starts): valid from -5 % to 35 %.

| Flow / x* − 1 | F (mol/s) | Valid | J − J* (USD/h) | Opening (%) | Limits that change |
|---|---|---|---|---|---|
| -5 % | 5,804.8 | yes | — | — | — |
| -2 % | 5,988.1 | yes | 4.45 | — | — |
| 0 % | 6,110.3 | yes | 0.00 | — | −LCHX.UA+, −NGPC-LP.UA+, −NGPC-MP.UA+, −SCHX.UA+, −Tng4+, −lr.motor+, −lr.superheat-, −pr.cond-, −pr1.superheat-, −pr2.superheat-, −sr.Ph+, −sr.superheat- |
| 2 % | 6,232.5 | yes | 4.19 | — | — |
| 5 % | 6,415.8 | yes | 25.08 | — | — |
| 10 % | 6,721.4 | yes | 94.82 | — | RPC-LP.lr6.valid- |
| 20 % | 7,332.4 | yes | 542.52 | — | LCHX.sr5.valid-, −lr.motor+ |
| 35 % | 8,248.9 | yes | — | — | — |

## 8. Constraints

Inlet liquid (subcooled), outlet two-phase allowed (the plant expander discharges to 3.1 barg, Havtil 2024), φ in 0–1, the superheat ≥ 10 K at the SR shell exit and every v10 limit (held in every run). Machine limits (speed, minimum flow, cavitation) are not public: the 10–90 % range of the bypass gives the trim range.

## 9. Contour and cost curve

![steps 9-11](results/fig_step9.png)

Left: plant cost of holding F.sr (as the bypass, unit 26). Right: J_net − J* and J − J* (compressors only) against the share φ of the SR through the expander, η 0.80; the difference between the two curves is the generator credit.

## 10. Optimum (IPOPT)

Unit problem: min over φ ∈ [0, 1] of J_net(φ) − J*, quadratic fit through the v10 points φ = 0.00, 0.25, 0.50, 0.75, 1.00 (12.16·φ² − 523.81·φ USD/h, rms 0.02). IPOPT: φ* = **1.000**, J_net − J* = -511.7 USD/h: the plant with the expander is a different design from the v10 basis, so this difference is the design benefit of the expander (511.7 USD/h), not a loss.

On its own DOF φ the plant cost falls monotonically from the bypass (φ = 0) to the full expander (φ = 1): the optimum is the upper bound φ = 1 (an active bound, no interior optimum), benefit 511.7 USD/h at η 0.80. F.sr at the optimum rises from 6,110.3 to 6,217.4 mol/s and the NG temperatures between the cycles rise (T_ng1 / T_ng2 / T_ng3 0.95 / 1.15 / 1.43 K) while F.pr1 / F.pr2 fall and the PR and LR suction pressures rise: the cheaper SR refrigeration takes duty from the warmer cycles. J_net lies below J* because the expander is a design change (a new machine with its own DOF φ and a generator credit), not an operating point of the v10 plant; it is not a loss, and every SOC loss with the expander is measured against J_net*(d) of the plant with the expander in line.

## 11. Verification

| Grid best φ | Grid step | IPOPT − grid | Starts converged | Spread of the optima |
|---|---|---|---|---|
| 1.00 | 0.001 | 0.000 | 4/4 | 0.0e+00 |

## 12. Self-optimising control

SOC with the expander in line (φ = 1, η 0.80): each candidate held at its setpoint ± noise (benchmark noise as in Verheyleweghen & Jäschke: flow 1 %, temperature 1 K, low-side pressure 0.2 bar, high-side pressure 1 bar; a flow ratio carries √2 % (two flow transmitters); no candidate here is a low-side pressure), every other operating variable re-optimised in the plant with the expander row; loss = J_net − J_net*(d).

**The SOC test of this unit is open.** No candidate has a complete set of plant runs (5 cases × 3 noise points); the partial log `equipment/tools/ws2d/runs/socexp.log` is not evaluated.

The ranking of CVs for this unit waits for the SOC test.

**Control loops and tuning** (SIMC τ_c = θ against Ziegler–Nichols; `equipment/tools/tuning.py` for the FOPTD loops):

| Loop | Model | SIMC K_c / τ_I (s) | SIMC M_s | ZN K_c / τ_I (s) | ZN M_s |
|---|---|---|---|---|---|
| Superheat srRet (model/v10/results/dynamics.json, sh4) | k = -0.0141 K per (mol/s), τ = 133.9 s, θ = 0.30 s | -16,072.7 / 2.37 | 1.70 | -22,742.6 / 0.99 | 2.82 |

Loops: the expander runs at maximum flow (φ = 1, the active bound of step 10): speed / generator load at its own limit; the bypass 25-PV-1282B takes the trim in split range with the same master (SR superheat or SR high pressure, see unit 26). The superheat loop model is that of the bypass (sh4); with the expander in the path the let-down gain is lower (the expander outlet temperature responds less to flow than the bypass), so the SIMC settings below are a starting point.

First-order check: the work removed from the SR, 1.054 MW, appears as extra refrigeration at the coldest level. The re-optimised plant saves 384.8 USD/h of compressor cost (2.947 MW, i.e. 2.80 MW of shaft per MW recovered) plus the generator credit.

## Open

No 25-CT-101 data are public (rating, efficiency curve, minimum flow); Havtil (2024) p. 11 gives an operating snapshot "about 43 barg and −151 °C" upstream of the turbine (May 2023), lower than the v10 inlet (57.5 bar a, −155 °C, set by the 60 bar SR limit and the LNG target). Whether the plant normally runs on the turbine or on the valve is not stated ("either").

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Inlet S57: T, P, F | -155.00 °C, 57.500 bar a, 0.0 mol/s | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json |
| 2 | Composition N2/C1/C2/C3 | 0.0743 / 0.6488 / 0.2769 / 0.0000 | Partial | Jensen (2003) §3.1 p. 10, 50/40/10 wt % converted to mol % (CONTEXT §9); Havtil (2024) p. 9 gives 53/35/11 % without a basis |
| 3 | Outlet S59: T, P, vapour fraction | -158.97 °C, 2.326 bar a, 0.0654 | Partial | v10 mode I; outlet pressure = evaporator pressure + 0.2 bar |
| 4 | Subcooling at the inlet | 90.14 K | Partial | this unit, PR bubble point at the inlet pressure |
| 5 | Equation of state | Peng–Robinson | Confirmed | supervisor choice 28 Nov (CONTEXT §8); v10 choose("PR") |
| 6 | Cold-side pressure drop (valve outlet to evaporator) | 0.2 bar | Partial | Jensen & Skogestad (2006) p. 1570, J&S basis |
| 7 | Superheat limit downstream | ≥ 10 K | Partial | Jensen & Skogestad (2006), v10 dTsup; active in mode I |
| 8 | Seawater disturbance | 3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C) | Partial | thinkstep (2020) p. 51, PLAN §0; 6 K cooler approach [ASUMSI] |
| 9 | Feed disturbance | ±5 / ±10 % | Not yet | [ASUMSI] operating range |
| 10 | Electricity cost CE | 130.59 USD/h per MW shaft | Partial | plant.costs: fuel 9 USD/MMBtu, CO₂ 86.69 EUR/t, η_GT 0.42, η_motor 0.97 |
| 11 | Tag and function | 25-CT-101, SR let-down to 3.1 barg, drives a generator | Confirmed | Havtil (2024), investigation report 2023/809, §4.1 p. 10 (context/papers/hammerfest-plant-sources.md) |
| 12 | Let-down partly in a turbine, partly over a valve | parallel arrangement | Confirmed | Jensen (2003) §3.1 p. 10: "Trykkavspenningen ... skjer delvis i turbin og over en ventil" |
| 13 | Isentropic efficiency | 0.80 (0.75 / 0.85 sensitivity) | Not yet | [ASUMSI] v10 p["etaExp"]; usual range for liquid expanders |
| 14 | Implied η of 25-CT-102 (LNG expander, same site) | 0.898 | Partial | NTNU TEP10 slide 25 duty; LNG composition = v10 feed [ASUMSI] |
| 15 | Generator efficiency | 0.95 | Not yet | [ASUMSI] |
| 16 | Specific work at mode I, η 0.80 | 172.6 J/mol | Partial | this unit, PR |
| 17 | Value of generator power | 126.67 USD/h per MWe | Partial | plant.costs × η_motor |
| 18 | Plant benefit, whole SR through the expander, η 0.80 | 511.7 USD/h | Partial | this unit, v10 re-optimised (expander row) |
| 19 | Generator power at φ = 1 | 1.001 MWe | Partial | this unit |
| 20 | Plant benefit at η 0.75 | 480.4 USD/h | Partial | this unit |
| 21 | Plant benefit at η 0.85 | 542.8 USD/h | Partial | this unit |
