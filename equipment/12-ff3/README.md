# Equipment 12 - FF-3 + rv-27: make-up "from System 27" into the PR loop (LP vapour header)

Files: `code/run.py` (selects the unit; the model is shared with the other two ratio controls in `equipment/tools/ws2a/ff.py` and `steps.py`), `results/steps.json` (every step), `results/fig_steps.png` (step 9 contour with the constraint lines, cost against R, leak test). Seawater points of v10: `equipment/tools/ws2a/results/v10_seawater*.json`. Reproduce: `python3 -I equipment/12-ff3/code/run.py` from the repository root.

This unit moves the 3 Oct goal directly: the PR composition is an operating variable, and FF-3 is the valve that moves it.

FF-3 is the ratio station on the make-up line "from System 27" into the PR loop. rv-27 is its single valve; the make-up enters the PR LP vapour header (S34 -> S31) before the LP suction drum pr-sd-lp and compressor pr-k1. The PR circulation (S11, prDis) is the wild flow.

## Results in one paragraph

Every 0.1 % of the PR inventory replaced by FF-3 make-up raises the plant cost by 10.44 USD/h (v10, every other DOF re-optimised; equipment/06: 10.34). The injected liquid also costs 4.50 USD/h per 0.001 of R through the PR LP superheat. The unit cost therefore rises with R everywhere, and the optimum make-up is the smallest one that keeps the loop inventory: IPOPT gives R* = 2.49e-06 (m* = 2.24 kg/h) at the emissions-based loss, with the inventory constraint active and J_unit = 13.26 USD/h averaged over a 7-day composition cycle; 478.9 USD/h at ten times that loss, and 210.3 USD/h when a 9,278 kg leak (Havtil 2024) is refilled through FF-3 within the cycle. The grid check agrees with IPOPT within 6.7e-12 USD/h. Self-optimising control: a constant ratio, a constant make-up flow and an analyser composition setpoint ignore the loss rate and are feasible in 32, 35 and 35 of 84 cases; the loop inventory (receiver or accumulator level) with the ratio station as the inner loop is feasible in 84 of 84 (worst loss 1.66 USD/h, no negative loss). It is the recommended CV. Control: ratio PI on the make-up flow (SIMC Kc = 0.0452 per mol/s of error, tauI = 3.0 s), its setpoint from the inventory controller (integrating, SIMC tauI = 2,472 s), with a rate limiter from the composition rate bound.

## Step 1. Inputs (v10 mode I through the stream map)

| Stream | From -> to | F (mol/s) | T (degC) | P (bar a) | Phase | z N2 / C1 / C2 / C3 |
|---|---|---|---|---|---|---|
| S31 | header uap LP -> pr-sd-lp | 5,447.0 | -31.22 | 2.909 | V | 0.0000 / 0.0000 / 0.7314 / 0.2686 |
| S11 | pr-k2 -> pr-c1 | 14,976.4 | 68.20 | 23.979 | V | 0.0000 / 0.0000 / 0.7314 / 0.2686 |
| S33 | System 27 (outside the model) -> rv-27 | 0 (base) | -155.00 [ASUMSI] | 10.0 [ASUMSI] | L | 0.0000 / 0.9636 / 0.0286 / 0.0078 |

Source: System 27 stream (S33): N2-free liquefied product, state [ASUMSI] -155 degC, 10 bar. Injection: PR LP vapour header (S31) before pr-sd-lp. The make-up flow is zero in v10 mode I (D7 of the stream map); S33 comes from outside the model and has no state on the stream map, so its state is [ASUMSI]; the loop stream is the outlet of the upstream unit. Checks: wild flow S11 = v10 mode I circulation: pass; loop stream S31 phase by PR flash = stream map: pass.

## Step 2. Outputs

After the valve (S34): -154.76 degC, 2.909 bar, phase L, isenthalpic (PH flash, PR). The mixed stream goes to pr-sd-lp -> pr-k1:

| R = m/F | m (mol/s) | T mixed (degC) | Phase | Subcooling / superheat (K) | Component closure (mol/s) |
|---|---|---|---|---|---|
| 0.000 | 0.000 | -31.217 | V | 10.00 | 0.000 |
| 1.00e-05 | 0.150 | -31.224 | V | 9.99 | 2.27e-13 |
| 1.00e-04 | 1.498 | -31.284 | V | 9.94 | 2.22e-16 |
| 0.001 | 14.976 | -31.878 | V | 9.41 | 2.27e-13 |
| 0.004 | 60.017 | -33.854 | V | 7.63 | 4.55e-13 |

The injected liquid evaporates in the header and takes superheat from the LP suction: 0.0396 K per mol/s. v10 holds the PR LP superheat at its 10 K bound (active, shadow price 7.59 USD/h per K), so the injection has a direct cost in J_unit. At the valve maximum the suction keeps 7.6 K superheat: no liquid reaches pr-k1 within the valve range.

## Step 3. Model

**Valve rv (IEC 60534-2-1 sizing equations).** Liquid service: Q = Kv sqrt(dP_eff / (rho/rho0)), dP_eff = min(dP, FL^2 (P1 - FF pv)), FF = 0.96 - 0.28 sqrt(pv/pc). Installed characteristic equal percentage, Kv(u) = Kv_max Rv^(u-1), Rv = 50.

Inlet 10.00 bar, -155.00 degC, rho 478.0 kg/m3, pv 1.62 bar; outlet 2.909 bar (loop pressure at the injection). Sizing: 1.0 kg/s fully open [ASUMSI] gives Kv_max = 1.981 m3/h (choked). R range: 8.01e-05 (Kv_max/Rv) to 0.004 (fully open). Check against `model/v10/results/ratios.json` (R = 0.001): Kv there - to 2.91 bar; here 0.494 to the stream-map injection pressure (the two differ by the outlet pressure only).

| Opening u | Kv (m3/h) | m (kg/s) | R | Choked |
|---|---|---|---|---|
| 0.1 | 0.0586 | 0.0296 | 1.19e-04 | True |
| 0.3 | 0.1281 | 0.0647 | 2.59e-04 | True |
| 0.5 | 0.2802 | 0.1414 | 5.67e-04 | True |
| 0.7 | 0.6127 | 0.3092 | 0.001 | True |
| 0.9 | 1.3399 | 0.6762 | 0.003 | True |
| 1.0 | 1.9814 | 1.0000 | 0.004 | True |

Fully open against dP: 0.71 bar -> 0.320 kg/s, 1.77 bar -> 0.507 kg/s, 3.55 bar -> 0.717 kg/s, 5.32 bar -> 0.878 kg/s, 7.09 bar -> 1.000 kg/s, 8.86 bar -> 1.000 kg/s.

**Mixing at the injection.** F_out = F_loop + m; F_out z_out = F_loop x + m z; F_out h_out = F_loop h_loop + m h_mk; (T, phase) from the PH flash at the line pressure (Step 2 table).

**Loop inventory and composition.** dM/dt = m - L - b, M dx/dt = m (z - x) with the loss L and any withdrawal b at the loop composition [ASUMSI]; at constant M, x(t) = z + (x0 - z) exp(-R F t / M) and theta(t) = 1 - exp(-R F t / M). M = 600 s of circulation [ASUMSI, ratios.py] = 8.986 Mmol = 304.0 t (MW 33.84 g/mol). Time constant M/(R F): R=1e-05 16,666.7 h, R=0.0001 1,666.7 h, R=0.001 166.7 h, R=0.01 16.7 h. Line transit 14.1 s (v10 dynamics.json). The System 27 stream is v10's feed without N2 (basis.S27). The second reading of "from System 27" (PR returning from System 26/27 users, PR composition; context/research/2026-12-16-hammerfest-assumptions.md A1) has no composition effect: J_unit would then be the superheat term only.

Make-up direction z (restricted to the loop support): 0.0000 / 0.9636 / 0.0286 / 0.0078; loop base x0: 0.0000 / 0.0000 / 0.7314 / 0.2686; largest |z - x0| = 0.9636.

## Step 4. Disturbances

| Disturbance | F_wild (mol/s) | dJ* per 0.1 % theta (USD/h) | Basis |
|---|---|---|---|
| nominal (seawater 6 degC, Tsw 12) | 14,976.5 | 10.443 | make-up runs (equipment/06) and v10_extend.json |
| seawater 3 degC (Tsw 9) | 14,364.0 | 11.065 | v10_seawater.json (continuation in Tsw at the base composition, then theta); nominal curve scaled by 1.060 (ratios 1.062, 1.057) |
| seawater 9 degC (Tsw 15) | 15,638.6 | 9.911 | v10_seawater.json (continuation in Tsw at the base composition, then theta); nominal curve scaled by 0.949 (ratios 0.937, 0.962) |
| feed flow -5 % | 14,125.2 | 8.985 | composition_dist (equipment/06): slope at theta 0.25 %, curve scaled |
| feed flow +5 % | 15,834.8 | 12.024 | composition_dist (equipment/06): slope at theta 0.25 %, curve scaled |
| feed N2 -0.5 %-point | 14,994.0 | 10.568 | composition_dist (equipment/06): slope at theta 0.25 %, curve scaled |
| feed N2 +0.5 %-point | 14,959.0 | 10.317 | composition_dist (equipment/06): slope at theta 0.25 %, curve scaled |

Inventory loss L (mol/s, at the loop composition): zero; L0 = 0.1116 (13.60 kg/h, 63.5 % of the whole-plant cold vent + diffuse emissions of 21.4 kg/h, Equinor Årsrapport 2024, p. 7, split by inventory mass [ASUMSI]); 10 L0; and L0 plus the 9,278 kg leak of Havtil (2024, p. 27) refilled within the cycle (0.5650 mol/s on average). Seawater 3 / 6 / 9 degC enters v10 as Tsw 9 / 12 / 15 (PLAN 0).

## Step 5. Manipulated variable

valve opening u of rv-27 (0-1): m = W(Kv(u), dP)/MW;  R = m / F_wild. Controllable R range 8.01e-05 to 0.004; below it the valve works intermittently and the time-average R counts (the optimum R* lies below this range at the nominal loss).

## Step 6. Controlled variables (candidates)

R = m/F_wild (ratio station, FFIC); m (make-up flow, FIC); loop key composition x_C1 (process GC on the PR loop); loop inventory (receiver/accumulator level), with the ratio station as the inner loop. Monitored: phase and subcooling/superheat of the mixed stream; valve opening; composition rate dx/dt.

## Step 7. Objective

J_unit(R) = (1/T_c) int_0^T_c dJ*(theta(t)) dt + c_sh R, T_c = 168 h [ASUMSI]. dJ*(theta) is the v10 plant cost change (USD/h) with the PR composition at x0 + theta (z - x0) and every other operating DOF re-optimised (equipment/06 make-up runs to theta = 0.04, `equipment/tools/ws2a/results/v10_extend.json` beyond; rebuilt models, PR): fitted dJ* = 10,274.8 theta + 170,137.4 theta^2 - 2.4e+06 theta^3 + 1.2e+07 theta^4 (largest relative residual 0.96 % over 15 v10 points up to theta = 0.100; beyond the last point the curve is continued along its tangent).

| theta | dJ* v10 (USD/h) | fit (USD/h) |
|---|---|---|
| 0.0010 | 10.343 | 10.443 |
| 0.0025 | 26.631 | 26.714 |
| 0.0050 | 55.527 | 55.336 |
| 0.0075 | 86.214 | 85.661 |
| 0.0100 | 118.339 | 117.492 |
| 0.0150 | 185.889 | 184.943 |
| 0.0200 | 256.660 | 256.344 |
| 0.0300 | 404.317 | 406.509 |
| 0.0400 | 556.729 | 560.798 |
| 0.0500 | 711.610 | 714.879 |
| 0.0600 | 867.722 | 867.280 |
| 0.0700 | 1,024.500 | 1,019.387 |
| 0.0800 | 1,181.543 | 1,175.442 |
| 0.0900 | 1,341.665 | 1,342.548 |
| 0.1000 | 1,526.247 | 1,530.664 |

c_sh = shadow price of the PR LP superheat (7.593 USD/h per K, `loop_pr_base.json`) x superheat taken per unit R (0.03958 K per mol/s x F) = 4,500.9 USD/h per unit R.

Not in J_unit: value of the make-up gas and of any withdrawn refrigerant (outlet not known, CONTEXT 14.1).

## Step 8. Constraints (as bounds on R, nominal case, L = L0)

| Constraint | Bound on R | Basis |
|---|---|---|
| inv_low | R >= 2.49e-06 | inventory at the end of the cycle >= -0.5 % [ASUMSI band] |
| inv_high | R <= 1.24e-05 | inventory at the end of the cycle <= +0.5 % (no outlet known, CONTEXT 14.1) |
| valve | R <= 0.004 | valve fully open (u = 1) |
| source | R <= 0.007 | source availability, 1 % of the source stream [ASUMSI] |
| comp | R <= 1.09e-04 | |x - x0| <= 0.1 at the end of the cycle: theta <= 0.1038 |
| rate | R <= 8.65e-04 | |dx/dt| <= 0.005 per hour [ASUMSI] |
| phase | R <= none within the valve range | phase of the mixed stream (line phase kept) |

## Step 9. Contour and cost curve

`results/fig_steps.png`, left: J_unit over (R, L) on log axes with every constraint line; the feasible region lies right of the solid black line (inventory at its lower band limit) and left of every other line. J_unit depends on R only (a loss at the loop composition does not move x); L moves the inventory lines. Middle: J_unit against R at the nominal disturbance (monotone increasing). Right: leak test (Step 12).

## Step 10. IPOPT on the unit problem

min over R of J_unit(R) subject to the Step-8 bounds; R scaled by its valve maximum; five starts (0, 1, 10, 50, 100 % of R_max).

| Disturbance | Loss | R* | m* (mol/s) | J_unit* (USD/h) | Active |
|---|---|---|---|---|---|
| nominal | L0 | 2.49e-06 | 0.0373 | 13.261 | inv_low |
| nominal | zero | 0 | 0 | 0 | R >= 0 |
| nominal | ten | 6.96e-05 | 1.0420 | 478.882 | inv_low |
| nominal | leak | 3.28e-05 | 0.4907 | 210.330 | inv_low |
| Tsw9 | L0 | 2.60e-06 | 0.0373 | 14.052 | inv_low |
| Tsw9 | zero | 0 | 0 | 0 | R >= 0 |
| Tsw9 | ten | 7.25e-05 | 1.0420 | 507.439 | inv_low |
| Tsw9 | leak | 3.42e-05 | 0.4907 | 222.872 | inv_low |
| Tsw15 | L0 | 2.39e-06 | 0.0373 | 12.586 | inv_low |
| Tsw15 | zero | 0 | 0 | 0 | R >= 0 |
| Tsw15 | ten | 6.66e-05 | 1.0420 | 454.525 | inv_low |
| Tsw15 | leak | 3.14e-05 | 0.4907 | 199.632 | inv_low |
| feed-5 | L0 | 2.64e-06 | 0.0373 | 11.412 | inv_low |
| feed-5 | zero | 0 | 0 | 0 | R >= 0 |
| feed-5 | ten | 7.38e-05 | 1.0420 | 412.083 | inv_low |
| feed-5 | leak | 3.47e-05 | 0.4907 | 180.993 | inv_low |
| feed+5 | L0 | 2.36e-06 | 0.0373 | 15.267 | inv_low |
| feed+5 | zero | 0 | 0 | 0 | R >= 0 |
| feed+5 | ten | 6.58e-05 | 1.0420 | 551.355 | inv_low |
| feed+5 | leak | 3.10e-05 | 0.4907 | 242.158 | inv_low |
| N2-0.5 | L0 | 2.49e-06 | 0.0373 | 13.420 | inv_low |
| N2-0.5 | zero | 0 | 0 | 0 | R >= 0 |
| N2-0.5 | ten | 6.95e-05 | 1.0420 | 484.625 | inv_low |
| N2-0.5 | leak | 3.27e-05 | 0.4907 | 212.852 | inv_low |
| N2+0.5 | L0 | 2.50e-06 | 0.0373 | 13.102 | inv_low |
| N2+0.5 | zero | 0 | 0 | 0 | R >= 0 |
| N2+0.5 | ten | 6.97e-05 | 1.0420 | 473.143 | inv_low |
| N2+0.5 | leak | 3.28e-05 | 0.4907 | 207.809 | inv_low |

## Step 11. Verification against the grid

Each optimum is compared with a 4,001-point grid over the valve range and a 2,001-point grid next to the lower feasible bound: largest |J_IPOPT - J_grid| = 6.68e-12 USD/h, largest |R_IPOPT - R_grid| = 1.18e-18; J_unit monotone increasing in R on every grid: yes; the five starts agree within 3.81e-11 USD/h.

## Step 12. Self-optimising control

Candidates set the cycle-average make-up; each is tuned at the nominal point (R_sp = 2.49e-06, m_sp = 0.0373 mol/s, analyser setpoint theta = 0.00251 on x_C1). Every disturbance of Step 4 is combined with every loss case and with measurement errors of -1, 0, +1 times: flow 1 % of reading (the ratio uses two flows; Verheyleweghen & Jäschke benchmark level), GC 0.001 mol/mol [ASUMSI], level 1 % of span [ASUMSI] (span = twice the band); the inventory CV carries a back-off of one level error (899 mol). Loss = J_unit(policy) - J_unit(R*) for the cases that meet every constraint.

| CV | Feasible cases | Mean loss (USD/h) | Worst loss (USD/h) | Negative losses |
|---|---|---|---|---|
| constant R | 32 / 84 | 8.913 | 16.498 | 0 |
| constant m | 35 / 84 | 8.007 | 15.424 | 0 |
| analyser x_key | 35 / 84 | 9.143 | 21.808 | 0 |
| inventory (level) + ratio inner loop | 84 / 84 | 0.495 | 1.663 | 0 |

Why: a loss at the loop composition does not change x, so neither the ratio, the flow nor the analyser sees it; only the inventory does. The inventory CV meets every constraint in every case.

**Control loops.** Inner: ratio station FFIC (m_sp = R_sp F_wild) on rv; outer: inventory (level) controller that sets R_sp; a rate limiter on m_sp from the composition rate bound. Tuning by SIMC (Skogestad 2003) against Ziegler-Nichols (closed loop), `equipment/tools/tuning.py`:

| Loop | Model | SIMC Kc | SIMC tauI (s) | Ms | ZN Kc | ZN tauI (s) | Ms |
|---|---|---|---|---|---|---|---|
| make-up flow (u -> m) | k 33.204 mol/s per unit opening, tau 3.0 s, theta 1.0 s [ASUMSI] | 0.0452 | 3.00 | 1.59 | 0.0728 | 2.98 | 2.30 |
| composition x_C1 (m -> x) at R = 0.001 | k 0.0643 per mol/s, tau = M/m 166.7 h, theta 1,214 s (GC + transit + one circulation), tauc 7,200 s | 1,108.2 | 33,656 | 1.15 | 5,433.4 | 4,044 | 2.82 |
| inventory (m -> M, integrating) | kprime 1, theta 18.1 s, tauc 600 s | 0.00162 1/s | 2,472 | - | - | - | - |

SIMC gives Ms 1.59 and 1.15 against ZN 2.30 and 2.82 (flow, composition loop): ZN is too aggressive; SIMC is kept. The composition loop is slow because tau = M/m is days at realistic make-up rates; it is a monitoring loop, not the economic CV.

**Leak test** (Havtil 2024 leak rate 0.77 kg/s for 3.35 h, here on the PR loop): with the inventory loop and the valve limit (1.00 kg/s) the inventory dips by 0.12 % and theta reaches 3.12 % in 24 h; with the composition rate limit (0.216 kg/s) it dips by 1.34 % and recovers once the leak stops. The rate limit and the inventory band conflict during a large leak: the selector must give the inventory priority, or the band must be wider.

**Sensitivity of the nominal optimum (L = L0) to the [ASUMSI] items**, one at a time:

| Changed | Value | R* | J_unit* (USD/h) | Note |
|---|---|---|---|---|
| base (T_c 168 h, M = 600 s x F, band 0.5 %) | - | 2.49e-06 | 13.261 |  |
| composition cycle T_c (h) | 24.000 | 0 | 0 |  |
| composition cycle T_c (h) | 720.000 | 6.30e-06 | 169.233 |  |
| inventory M / F (s) | 300.000 | 4.97e-06 | 56.450 | all three inventories scaled together; L0 unchanged |
| inventory M / F (s) | 1,200.000 | 0 | 0 | all three inventories scaled together; L0 unchanged |
| inventory band (fraction of M) | 0.002 | 5.47e-06 | 29.917 |  |
| inventory band (fraction of M) | 0.020 | 0 | 0 |  |

A cycle shorter than the time the band takes to fill (or a wider band) gives R* = 0: the loss is carried by the inventory until the next correction.

**Cross-check with the plant-level composition states** (`model/v10/results/ws1/composition_states.json`, same inventory basis M = 600 s x F, same entry point S31 (PR LP vapour header)): with the P&ID sources only (case A) the plant optimum puts a weight of 9.37e-10 on FF-3, i.e. no composition move, which is this unit's result (make-up only for the inventory). The plant-level study assumes a loss of 1 % of M per day (1.040 mol/s), close to this unit's 10 L0 case (1.116 mol/s). With C2/C3 (and N2) component sources (case B, steady) FF-3 carries a share 9.35e-10 of the blended make-up (R_hold = 6.49e-14); that blend is outside this single-source unit and belongs to the loop subsystem.

## Interface to the PR subsystem

The ratio controls belong to the subsystem of the loop they feed (8 Dec). FF-3 passes upward one number: the cost of the composition it moves, 10.44 USD/h per 0.1 % of inventory replaced (nominal; Step 4 for the disturbed values), plus 4.50 USD/h per 0.001 of R through the PR LP superheat. The number is a slope at the base; the full curve is the Step-7 fit (v10 points to theta = 0.10). Because every source on the P&ID is methane-rich, the unit never lowers the plant cost: its economic optimum is the inventory constraint, and the composition optimum of equipment/06 (heavier refrigerants) is reached only through a C2/C3 source or a light-end outlet (CONTEXT 14.1).

## Open

- Beyond the last v10 point (theta = 0.100) J_unit uses the tangent of the fit; the leak case of a small loop can reach there.
- Loop inventory (M = 600 s of circulation) and the loss split are [ASUMSI]; both scale R* and J_unit directly.
- The outlet of the loop (vent, bleed, drain) is unknown (CONTEXT 14.1); the upper inventory line assumes none.
- The state of the System 27 stream (S33) is unknown; -155 degC and 10 bar are [ASUMSI] (WS6 item).
- Seawater points: seawater 3 degC (Tsw 9): computed, seawater 9 degC (Tsw 15): computed.

## Summary of every number used and its status

| No | Quantity | Value | Status (Confirmed/Partial/Not yet) | Source |
|---|---|---|---|---|
| 1 | Source composition N2/C1/C2/C3 | 0.0000 / 0.9636 / 0.0286 / 0.0078 | Not yet | v10 feed without N2 (basis.S27; Pak Risvan 28 Nov: System 27 = N2 removal) |
| 2 | Source state at the valve inlet | -155.00 degC, 10.00 bar | Not yet | [ASUMSI] System 27 source: liquid at -155 degC, 10 bar (model/v10/ratios.py: "Hypothetical source ONLY"); stream map S33 has no state |
| 3 | Loop stream at the injection | -31.22 degC, 2.909 bar, V | Partial | stream map S31 (v10 mode I) |
| 4 | Wild flow (loop circulation) | 14,976.5 mol/s | Partial | v10 mode I (mode_I_released.json), stream S11 |
| 5 | Loop base composition x0 | 0.0000 / 0.0000 / 0.7314 / 0.2686 | Partial | Jensen (2003) Table E.1 / text, wt % -> mol % (CONTEXT 9) |
| 6 | Equation of state | Peng-Robinson | Confirmed | Pak Risvan 28 Nov; v10 site flash |
| 7 | Valve sizing equations | IEC 60534-2-1 | Partial | IEC 60534-2-1 (standard equations; this valve is not a plant datum) |
| 8 | Valve capacity | 1.0 kg/s, Kv_max 1.981 | Not yet | [ASUMSI] valve sized to pass 1 kg/s fully open: covers the largest sourced loss rate (0.88 kg/s, Havtil 2024 p. 27) |
| 9 | Rangeability | 50 | Not yet | [ASUMSI] inherent rangeability 50 of an equal-percentage globe valve (typical value, no plant source) |
| 10 | FL / xT / gamma | 0.9 / 0.7 / 1.3 | Not yet | [ASUMSI] liquid pressure-recovery factor (model/v10/ratios.py) |
| 11 | Loop inventory M | 8.986 Mmol (304.0 t) | Not yet | [ASUMSI] loop inventory = 600 s of circulation (model/v10/ratios.py); no public inventory for Hammerfest (context/research/2026-12-16-hammerfest-assumptions.md, notes) |
| 12 | Plant cold vent + diffuse emissions | 21.41 kg/h | Partial | Equinor, Årsrapport 2024 til Miljødirektoratet, Hammerfest LNG, ch. 7, p. 7 (papers/equinor-2024-arsrapport-hammerfest-lng.pdf): cold vent + diffuse 164.64 t/y CH4 and 22.92 t/y nmVOC for the whole plant; used as an upper bound of the refrigerant losses |
| 13 | Loss L0 of this loop | 13.60 kg/h = 0.1116 mol/s | Not yet | [ASUMSI] whole-plant cold vent and diffuse emissions split over the three loops in proportion to their inventory mass |
| 14 | Leak mass / rate | 9,278 kg / 0.77-0.88 kg/s | Partial | Havtil (2024), report 2023/809, p. 27: "Estimert total lekkasjemengde: 9278 kg" (SR circuit, 31 May 2023); used here on another loop |
| 15 | Composition cycle T_c | 168 h | Not yet | [ASUMSI] composition cycle: the loop composition is brought back by component make-up and vent/drain once a week (CONTEXT 9; context/research/2026-12-16-hammerfest-assumptions.md A4) |
| 16 | Inventory band | +-0.5 % | Not yet | [ASUMSI] inventory band at the end of a cycle: +-0.5 % of the loop inventory, read on the receiver/accumulator level |
| 17 | Composition bound | +-0.1 mol/mol | Partial | Composition bound +-0.1 mole fraction around the base (CONTEXT 14.5; PLAN 0) |
| 18 | Composition rate limit | 0.005 per h | Not yet | [ASUMSI] composition rate limit 0.005 mol/mol per hour: over the fast-layer settling time (about 10 min) the composition moves < 0.001; B100 rev 2 promises a rate limit without a value (course/notes/00_B100_digest.md) |
| 19 | Source availability | 1 % of the source stream | Not yet | [ASUMSI] source availability: make-up at most 1 % of the source stream flow |
| 20 | dJ* per 0.1 % theta (nominal, Step-7 fit slope) | 10.443 USD/h (v10 point at theta = 0.001: 10.343 USD/h) | Partial | v10 (equipment/06, composition_makeup.json), rebuilt models, PR; v10 costs (fuel 9 USD/MMBtu, eta_GT 0.42, CO2) carry their own status |
| 21 | Seawater cases | Tsw 9 / 12 / 15 degC | Partial | thinkstep (2017) p. 51, 3-9 degC; 6 K approach [ASUMSI] (PLAN 0, D1) |
| 22 | Flow / GC / level errors | 1 % / 0.001 / 1 % of span | Partial | Flow measurement error 1 % (Verheyleweghen & Jaeschke level, CONTEXT 5); GC and level [ASUMSI] |
| 23 | GC dead time | 600 s | Not yet | [ASUMSI] analyser dead time: 5 min GC cycle + 5 min sample line |
| 24 | Valve loop lag / dead time | 3.0 s / 1.0 s | Not yet | [ASUMSI] valve actuator + flow transmitter lag |
| 25 | Optimum R* | 2.49e-06 (L0), 6.96e-05 (10 L0), 3.28e-05 (leak) | Partial | this unit, Step 10 (inherits M, L0 [ASUMSI]) |
| 26 | J_unit at R* | 13.261 / 478.88 / 210.33 USD/h | Partial | this unit, Step 10 |
| 27 | PR LP superheat shadow price | 7.593 USD/h per K | Partial | v10 loop_pr_base.json (mode I) |

