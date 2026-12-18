# Equipment 10 - FF-1 + rv-1: NG make-up into the LR loop at the liquefaction SWHE

Files: `code/run.py` (selects the unit; the model is shared with the other two ratio controls in `equipment/tools/ws2a/ff.py` and `steps.py`), `results/steps.json` (every step), `results/fig_steps.png` (step 9 contour with the constraint lines, cost against R, leak test). Seawater points of v10: `equipment/tools/ws2a/results/v10_seawater*.json`. Reproduce: `python3 -I equipment/10-ff1/code/run.py` from the repository root.

This unit moves the 3 Oct goal directly: the LR composition is an operating variable, and FF-1 is the valve that moves it.

FF-1 is the ratio station on the make-up line from the precooled natural gas (take-off at the liquefaction SWHE inlet, S04 -> S05) into the LR loop. rv-1 is its single valve; the make-up enters the LR high-pressure liquid at the LCHX tube inlet (S06 -> S42). The LR circulation (S47, lrRet) is the wild flow.

## Results in one paragraph

Every 0.1 % of the LR inventory replaced by FF-1 make-up raises the plant cost by 0.82 USD/h (v10, every other DOF re-optimised; equipment/06: 0.83). The unit cost therefore rises with R everywhere, and the optimum make-up is the smallest one that keeps the loop inventory: IPOPT gives R* = 2.49e-06 (m* = 0.85 kg/h) at the emissions-based loss, with the inventory constraint active and J_unit = 1.04 USD/h averaged over a 7-day composition cycle; 34.6 USD/h at ten times that loss, and 49.8 USD/h when a 9,278 kg leak (Havtil 2024) is refilled through FF-1 within the cycle. The grid check agrees with IPOPT within 1.2e-12 USD/h. Self-optimising control: a constant ratio, a constant make-up flow and an analyser composition setpoint ignore the loss rate and are feasible in 32, 35 and 35 of 84 cases; the loop inventory (receiver or accumulator level) with the ratio station as the inner loop is feasible in 84 of 84 (worst loss 0.15 USD/h, no negative loss). It is the recommended CV. Control: ratio PI on the make-up flow (SIMC Kc = 0.0457 per mol/s of error, tauI = 3.0 s), its setpoint from the inventory controller (integrating, SIMC tauI = 2,445 s), with a rate limiter from the composition rate bound.

## Step 1. Inputs (v10 mode I through the stream map)

| Stream | From -> to | F (mol/s) | T (degC) | P (bar a) | Phase | z N2 / C1 / C2 / C3 |
|---|---|---|---|---|---|---|
| S04 | pc-ng (LP) -> lchx (tube NG) | 10,327.5 | -52.33 | 61.000 | V | 0.0181 / 0.9462 / 0.0280 / 0.0077 |
| S05 | S04 (take-off) -> rv-1 | 0.0 | -52.33 | 61.000 | V | 0.0181 / 0.9462 / 0.0280 / 0.0077 |
| S42 | pc-ref (LP) -> lchx (tube LR) | 5,605.2 | -52.33 | 18.939 | L | 0.0000 / 0.0912 / 0.8756 / 0.0332 |
| S47 | lchx (shell) -> lr-sd | 5,605.2 | -60.37 | 2.063 | V | 0.0000 / 0.0912 / 0.8756 / 0.0332 |

Source: precooled NG at the LCHX inlet (S04/S05, from pc-ng LP). Injection: LR liquid from pc-ref LP into the LCHX tube (S42). The make-up flow is zero in v10 mode I (D7 of the stream map); the inlet of the valve is the take-off stream itself, the loop stream is the outlet of the upstream unit. Checks: S05 (valve inlet) = S04 (take-off) in T, P, z: pass; wild flow S47 = v10 mode I circulation: pass; after-valve state recomputed (PH flash) = stream map S06: pass; loop stream S42 phase by PR flash = stream map: pass.

## Step 2. Outputs

After the valve (S06): -91.33 degC, 18.939 bar, phase 2P (vapour fraction 0.972), isenthalpic (PH flash, PR). The mixed stream goes to lchx (tube LR):

| R = m/F | m (mol/s) | T mixed (degC) | Phase | Subcooling / superheat (K) | Component closure (mol/s) |
|---|---|---|---|---|---|
| 0.000 | 0.000 | -52.330 | L | 23.26 | 0.000 |
| 1.00e-05 | 0.056 | -52.330 | L | 23.26 | 5.68e-14 |
| 1.00e-04 | 0.561 | -52.326 | L | 23.23 | 2.84e-14 |
| 0.001 | 5.605 | -52.294 | L | 23.01 | 2.84e-14 |
| 0.011 | 59.287 | -51.955 | L | 20.70 | 0.000 |

The throttled NG (two-phase, 97 % vapour at -91 degC) dissolves in the subcooled LR liquid: the mixed stream stays liquid up to the valve maximum (subcooling falls from 23.3 to 20.7 K), so the phase line lies outside the valve range.

## Step 3. Model

**Valve rv (IEC 60534-2-1 sizing equations).** Gas service: W = 27.3 Kv Y sqrt(x P1 rho1), Y = 1 - x/(3 Fg xT), x limited to Fg xT (choked). Installed characteristic equal percentage, Kv(u) = Kv_max Rv^(u-1), Rv = 50.

Inlet 61.00 bar, -52.33 degC, rho 94.1 kg/m3; outlet 18.939 bar (loop pressure at the injection). Sizing: 1.0 kg/s fully open [ASUMSI] gives Kv_max = 3.238 m3/h (choked). R range: 2.12e-04 (Kv_max/Rv) to 0.011 (fully open). Check against `model/v10/results/ratios.json` (R = 0.001): Kv there 0.264 to 2.26 bar; here 0.306 to the stream-map injection pressure (the two differ by the outlet pressure only).

| Opening u | Kv (m3/h) | m (kg/s) | R | Choked |
|---|---|---|---|---|
| 0.1 | 0.0958 | 0.0296 | 3.13e-04 | True |
| 0.3 | 0.2094 | 0.0647 | 6.84e-04 | True |
| 0.5 | 0.4580 | 0.1414 | 0.001 | True |
| 0.7 | 1.0015 | 0.3092 | 0.003 | True |
| 0.9 | 2.1900 | 0.6762 | 0.007 | True |
| 1.0 | 3.2384 | 1.0000 | 0.011 | True |

Fully open against dP: 4.21 bar -> 0.471 kg/s, 10.52 bar -> 0.704 kg/s, 21.03 bar -> 0.899 kg/s, 31.55 bar -> 0.983 kg/s, 42.06 bar -> 1.000 kg/s, 52.58 bar -> 1.000 kg/s.

**Mixing at the injection.** F_out = F_loop + m; F_out z_out = F_loop x + m z; F_out h_out = F_loop h_loop + m h_mk; (T, phase) from the PH flash at the line pressure (Step 2 table).

**Loop inventory and composition.** dM/dt = m - L - b, M dx/dt = m (z - x) with the loss L and any withdrawal b at the loop composition [ASUMSI]; at constant M, x(t) = z + (x0 - z) exp(-R F t / M) and theta(t) = 1 - exp(-R F t / M). M = 600 s of circulation [ASUMSI, ratios.py] = 3.363 Mmol = 98.4 t (MW 29.26 g/mol). Time constant M/(R F): R=1e-05 16,666.7 h, R=0.0001 1,666.7 h, R=0.001 166.7 h, R=0.01 16.7 h. Line transit 7.3 s (v10 dynamics.json). The LR support in v10 is C1/C2/C3; the 1.8 % N2 of the NG is dropped and the direction renormalised (as in equipment/06).

Make-up direction z (restricted to the loop support): 0.0000 / 0.9636 / 0.0286 / 0.0078; loop base x0: 0.0000 / 0.0912 / 0.8756 / 0.0332; largest |z - x0| = 0.8725.

## Step 4. Disturbances

| Disturbance | F_wild (mol/s) | dJ* per 0.1 % theta (USD/h) | Basis |
|---|---|---|---|
| nominal (seawater 6 degC, Tsw 12) | 5,605.2 | 0.821 | make-up runs (equipment/06) and v10_extend.json |
| seawater 3 degC (Tsw 9) | 5,667.4 | 0.626 | v10_seawater_fill.json (theta at Tsw 12, then continuation in Tsw at fixed composition; difference to the base on the same path); nominal curve scaled by 0.762 (ratios 0.760, 0.765) |
| seawater 9 degC (Tsw 15) | 5,540.3 | 1.036 | v10_seawater.json (continuation in Tsw at the base composition, then theta); nominal curve scaled by 1.261 (ratios 1.269, 1.252) |
| feed flow -5 % | 5,550.3 | 0.633 | composition_dist (equipment/06): slope at theta 0.25 %, curve scaled |
| feed flow +5 % | 5,659.7 | 1.032 | composition_dist (equipment/06): slope at theta 0.25 %, curve scaled |
| feed N2 -0.5 %-point | 5,623.8 | 0.794 | composition_dist (equipment/06): slope at theta 0.25 %, curve scaled |
| feed N2 +0.5 %-point | 5,586.6 | 0.848 | composition_dist (equipment/06): slope at theta 0.25 %, curve scaled |

Inventory loss L (mol/s, at the loop composition): zero; L0 = 0.0418 (4.40 kg/h, 20.6 % of the whole-plant cold vent + diffuse emissions of 21.4 kg/h, Equinor Årsrapport 2024, p. 7, split by inventory mass [ASUMSI]); 10 L0; and L0 plus the 9,278 kg leak of Havtil (2024, p. 27) refilled within the cycle (0.5661 mol/s on average). Seawater 3 / 6 / 9 degC enters v10 as Tsw 9 / 12 / 15 (PLAN 0).

## Step 5. Manipulated variable

valve opening u of rv-1 (0-1): m = W(Kv(u), dP)/MW;  R = m / F_wild. Controllable R range 2.12e-04 to 0.011; below it the valve works intermittently and the time-average R counts (the optimum R* lies below this range at the nominal loss).

## Step 6. Controlled variables (candidates)

R = m/F_wild (ratio station, FFIC); m (make-up flow, FIC); loop key composition x_C1 (process GC on the LR loop); loop inventory (receiver/accumulator level), with the ratio station as the inner loop. Monitored: phase and subcooling/superheat of the mixed stream; valve opening; composition rate dx/dt.

## Step 7. Objective

J_unit(R) = (1/T_c) int_0^T_c dJ*(theta(t)) dt, T_c = 168 h [ASUMSI]. dJ*(theta) is the v10 plant cost change (USD/h) with the LR composition at x0 + theta (z - x0) and every other operating DOF re-optimised (equipment/06 make-up runs to theta = 0.04, `equipment/tools/ws2a/results/v10_extend.json` beyond; rebuilt models, PR): fitted dJ* = 814.3 theta + 7,175.7 theta^2 - 85,289.4 theta^3 + 533,928.9 theta^4 (largest relative residual 0.95 % over 13 v10 points up to theta = 0.120; beyond the last point the curve is continued along its tangent).

| theta | dJ* v10 (USD/h) | fit (USD/h) |
|---|---|---|
| 0.0010 | 0.825 | 0.821 |
| 0.0025 | 2.085 | 2.079 |
| 0.0050 | 4.240 | 4.241 |
| 0.0075 | 6.464 | 6.477 |
| 0.0100 | 8.752 | 8.781 |
| 0.0150 | 13.509 | 13.568 |
| 0.0200 | 18.488 | 18.559 |
| 0.0300 | 29.021 | 29.017 |
| 0.0400 | 40.179 | 39.961 |
| 0.0600 | 63.752 | 63.187 |
| 0.0800 | 88.429 | 89.270 |
| 0.1000 | 121.314 | 121.290 |
| 0.1200 | 164.662 | 164.381 |

Not in J_unit: value of the make-up gas and of any withdrawn refrigerant (outlet not known, CONTEXT 14.1).

## Step 8. Constraints (as bounds on R, nominal case, L = L0)

| Constraint | Bound on R | Basis |
|---|---|---|
| inv_low | R >= 2.49e-06 | inventory at the end of the cycle >= -0.5 % [ASUMSI band] |
| inv_high | R <= 1.24e-05 | inventory at the end of the cycle <= +0.5 % (no outlet known, CONTEXT 14.1) |
| valve | R <= 0.011 | valve fully open (u = 1) |
| source | R <= 0.018 | source availability, 1 % of the source stream [ASUMSI] |
| comp | R <= 1.21e-04 | |x - x0| <= 0.1 at the end of the cycle: theta <= 0.1146 |
| rate | R <= 9.55e-04 | |dx/dt| <= 0.005 per hour [ASUMSI] |
| phase | R <= none within the valve range | phase of the mixed stream (line phase kept) |

## Step 9. Contour and cost curve

`results/fig_steps.png`, left: J_unit over (R, L) on log axes with every constraint line; the feasible region lies right of the solid black line (inventory at its lower band limit) and left of every other line. J_unit depends on R only (a loss at the loop composition does not move x); L moves the inventory lines. Middle: J_unit against R at the nominal disturbance (monotone increasing). Right: leak test (Step 12).

## Step 10. IPOPT on the unit problem

min over R of J_unit(R) subject to the Step-8 bounds; R scaled by its valve maximum; five starts (0, 1, 10, 50, 100 % of R_max).

| Disturbance | Loss | R* | m* (mol/s) | J_unit* (USD/h) | Active |
|---|---|---|---|---|---|
| nominal | L0 | 2.49e-06 | 0.0140 | 1.037 | inv_low |
| nominal | zero | 0 | 0 | 0 | R >= 0 |
| nominal | ten | 6.96e-05 | 0.3900 | 34.599 | inv_low |
| nominal | leak | 9.60e-05 | 0.5383 | 49.788 | inv_low |
| Tsw9 | L0 | 2.47e-06 | 0.0140 | 0.791 | inv_low |
| Tsw9 | zero | 0 | 0 | 0 | R >= 0 |
| Tsw9 | ten | 6.88e-05 | 0.3900 | 26.382 | inv_low |
| Tsw9 | leak | 9.50e-05 | 0.5383 | 37.963 | inv_low |
| Tsw15 | L0 | 2.52e-06 | 0.0140 | 1.308 | inv_low |
| Tsw15 | zero | 0 | 0 | 0 | R >= 0 |
| Tsw15 | ten | 7.04e-05 | 0.3900 | 43.619 | inv_low |
| Tsw15 | leak | 9.72e-05 | 0.5383 | 62.767 | inv_low |
| feed-5 | L0 | 2.52e-06 | 0.0140 | 0.799 | inv_low |
| feed-5 | zero | 0 | 0 | 0 | R >= 0 |
| feed-5 | ten | 7.03e-05 | 0.3900 | 26.663 | inv_low |
| feed-5 | leak | 9.70e-05 | 0.5383 | 38.367 | inv_low |
| feed+5 | L0 | 2.47e-06 | 0.0140 | 1.303 | inv_low |
| feed+5 | zero | 0 | 0 | 0 | R >= 0 |
| feed+5 | ten | 6.89e-05 | 0.3900 | 43.452 | inv_low |
| feed+5 | leak | 9.51e-05 | 0.5383 | 62.527 | inv_low |
| N2-0.5 | L0 | 2.49e-06 | 0.0140 | 1.003 | inv_low |
| N2-0.5 | zero | 0 | 0 | 0 | R >= 0 |
| N2-0.5 | ten | 6.93e-05 | 0.3900 | 33.458 | inv_low |
| N2-0.5 | leak | 9.57e-05 | 0.5383 | 48.145 | inv_low |
| N2+0.5 | L0 | 2.50e-06 | 0.0140 | 1.070 | inv_low |
| N2+0.5 | zero | 0 | 0 | 0 | R >= 0 |
| N2+0.5 | ten | 6.98e-05 | 0.3900 | 35.703 | inv_low |
| N2+0.5 | leak | 9.64e-05 | 0.5383 | 51.376 | inv_low |

## Step 11. Verification against the grid

Each optimum is compared with a 4,001-point grid over the valve range and a 2,001-point grid next to the lower feasible bound: largest |J_IPOPT - J_grid| = 1.20e-12 USD/h, largest |R_IPOPT - R_grid| = 2.85e-18; J_unit monotone increasing in R on every grid: yes; the five starts agree within 1.04e-11 USD/h.

## Step 12. Self-optimising control

Candidates set the cycle-average make-up; each is tuned at the nominal point (R_sp = 2.49e-06, m_sp = 0.0140 mol/s, analyser setpoint theta = 0.00251 on x_C1). Every disturbance of Step 4 is combined with every loss case and with measurement errors of -1, 0, +1 times: flow 1 % of reading (the ratio uses two flows; Verheyleweghen & Jäschke benchmark level), GC 0.001 mol/mol [ASUMSI], level 1 % of span [ASUMSI] (span = twice the band); the inventory CV carries a back-off of one level error (336 mol). Loss = J_unit(policy) - J_unit(R*) for the cases that meet every constraint.

| CV | Feasible cases | Mean loss (USD/h) | Worst loss (USD/h) | Negative losses |
|---|---|---|---|---|
| constant R | 32 / 84 | 0.691 | 1.342 | 0 |
| constant m | 35 / 84 | 0.629 | 1.321 | 0 |
| analyser x_key | 35 / 84 | 0.725 | 1.917 | 0 |
| inventory (level) + ratio inner loop | 84 / 84 | 0.039 | 0.152 | 0 |

Why: a loss at the loop composition does not change x, so neither the ratio, the flow nor the analyser sees it; only the inventory does. The inventory CV meets every constraint in every case.

**Control loops.** Inner: ratio station FFIC (m_sp = R_sp F_wild) on rv; outer: inventory (level) controller that sets R_sp; a rate limiter on m_sp from the composition rate bound. Tuning by SIMC (Skogestad 2003) against Ziegler-Nichols (closed loop), `equipment/tools/tuning.py`:

| Loop | Model | SIMC Kc | SIMC tauI (s) | Ms | ZN Kc | ZN tauI (s) | Ms |
|---|---|---|---|---|---|---|---|
| make-up flow (u -> m) | k 32.800 mol/s per unit opening, tau 3.0 s, theta 1.0 s [ASUMSI] | 0.0457 | 3.00 | 1.59 | 0.0737 | 2.98 | 2.30 |
| composition x_C1 (m -> x) at R = 0.001 | k 0.1557 per mol/s, tau = M/m 166.7 h, theta 1,207 s (GC + transit + one circulation), tauc 7,200 s | 458.5 | 33,629 | 1.15 | 2,258.7 | 4,021 | 2.82 |
| inventory (m -> M, integrating) | kprime 1, theta 11.3 s, tauc 600 s | 0.00164 1/s | 2,445 | - | - | - | - |

SIMC gives Ms 1.59 and 1.15 against ZN 2.30 and 2.82 (flow, composition loop): ZN is too aggressive; SIMC is kept. The composition loop is slow because tau = M/m is days at realistic make-up rates; it is a monitoring loop, not the economic CV.

**Leak test** (Havtil 2024 leak rate 0.77 kg/s for 3.35 h, here on the LR loop): with the inventory loop and the valve limit (1.00 kg/s) the inventory dips by 0.35 % and theta reaches 9.33 % in 24 h; with the composition rate limit (0.090 kg/s) it dips by 7.49 % and recovers once the leak stops. The rate limit and the inventory band conflict during a large leak: the selector must give the inventory priority, or the band must be wider.

**Sensitivity of the nominal optimum (L = L0) to the [ASUMSI] items**, one at a time:

| Changed | Value | R* | J_unit* (USD/h) | Note |
|---|---|---|---|---|
| base (T_c 168 h, M = 600 s x F, band 0.5 %) | - | 2.49e-06 | 1.037 |  |
| composition cycle T_c (h) | 24.000 | 0 | 0 |  |
| composition cycle T_c (h) | 720.000 | 6.30e-06 | 12.349 |  |
| inventory M / F (s) | 300.000 | 4.97e-06 | 4.287 | all three inventories scaled together; L0 unchanged |
| inventory M / F (s) | 1,200.000 | 0 | 0 | all three inventories scaled together; L0 unchanged |
| inventory band (fraction of M) | 0.002 | 5.47e-06 | 2.310 |  |
| inventory band (fraction of M) | 0.020 | 0 | 0 |  |

A cycle shorter than the time the band takes to fill (or a wider band) gives R* = 0: the loss is carried by the inventory until the next correction.

**Cross-check with the plant-level composition states** (`model/v10/results/ws1/composition_states.json`, same inventory basis M = 600 s x F, same entry point S42 (LR liquid before the LCHX)): with the P&ID sources only (case A) the plant optimum puts a weight of 4.98e-08 on FF-1, i.e. no composition move, which is this unit's result (make-up only for the inventory). The plant-level study assumes a loss of 1 % of M per day (0.389 mol/s), close to this unit's 10 L0 case (0.418 mol/s). With C2/C3 (and N2) component sources (case B, steady) FF-1 carries a share 0.061 of the blended make-up (R_hold = 4.22e-06); that blend is outside this single-source unit and belongs to the loop subsystem.

## Interface to the LR subsystem

The ratio controls belong to the subsystem of the loop they feed (8 Dec). FF-1 passes upward one number: the cost of the composition it moves, 0.82 USD/h per 0.1 % of inventory replaced (nominal; Step 4 for the disturbed values). The number is a slope at the base; the full curve is the Step-7 fit (v10 points to theta = 0.12). Because every source on the P&ID is methane-rich, the unit never lowers the plant cost: its economic optimum is the inventory constraint, and the composition optimum of equipment/06 (heavier refrigerants) is reached only through a C2/C3 source or a light-end outlet (CONTEXT 14.1).

## Open

- Beyond the last v10 point (theta = 0.120) J_unit uses the tangent of the fit; the leak case of a small loop can reach there.
- Loop inventory (M = 600 s of circulation) and the loss split are [ASUMSI]; both scale R* and J_unit directly.
- The outlet of the loop (vent, bleed, drain) is unknown (CONTEXT 14.1); the upper inventory line assumes none.
- Seawater points: seawater 3 degC (Tsw 9): computed, seawater 9 degC (Tsw 15): computed.

## Summary of every number used and its status

| No | Quantity | Value | Status (Confirmed/Partial/Not yet) | Source |
|---|---|---|---|---|
| 1 | Source composition N2/C1/C2/C3 | 0.0181 / 0.9462 / 0.0280 / 0.0077 | Partial | Jensen (2003), Statoil basis, feed of v10 |
| 2 | Source state at the valve inlet | -52.33 degC, 61.00 bar | Partial | stream map S04 (v10 mode I, PR) |
| 3 | Loop stream at the injection | -52.33 degC, 18.939 bar, L | Partial | stream map S42 (v10 mode I) |
| 4 | Wild flow (loop circulation) | 5,605.2 mol/s | Partial | v10 mode I (mode_I_released.json), stream S47 |
| 5 | Loop base composition x0 | 0.0000 / 0.0912 / 0.8756 / 0.0332 | Partial | Jensen (2003) Table E.1 / text, wt % -> mol % (CONTEXT 9) |
| 6 | Equation of state | Peng-Robinson | Confirmed | Pak Risvan 28 Nov; v10 site flash |
| 7 | Valve sizing equations | IEC 60534-2-1 | Partial | IEC 60534-2-1 (standard equations; this valve is not a plant datum) |
| 8 | Valve capacity | 1.0 kg/s, Kv_max 3.238 | Not yet | [ASUMSI] valve sized to pass 1 kg/s fully open: covers the largest sourced loss rate (0.88 kg/s, Havtil 2024 p. 27) |
| 9 | Rangeability | 50 | Not yet | [ASUMSI] inherent rangeability 50 of an equal-percentage globe valve (typical value, no plant source) |
| 10 | FL / xT / gamma | 0.9 / 0.7 / 1.3 | Not yet | [ASUMSI] liquid pressure-recovery factor (model/v10/ratios.py) |
| 11 | Loop inventory M | 3.363 Mmol (98.4 t) | Not yet | [ASUMSI] loop inventory = 600 s of circulation (model/v10/ratios.py); no public inventory for Hammerfest (context/research/2026-12-16-hammerfest-assumptions.md, notes) |
| 12 | Plant cold vent + diffuse emissions | 21.41 kg/h | Partial | Equinor, Årsrapport 2024 til Miljødirektoratet, Hammerfest LNG, ch. 7, p. 7 (papers/equinor-2024-arsrapport-hammerfest-lng.pdf): cold vent + diffuse 164.64 t/y CH4 and 22.92 t/y nmVOC for the whole plant; used as an upper bound of the refrigerant losses |
| 13 | Loss L0 of this loop | 4.40 kg/h = 0.0418 mol/s | Not yet | [ASUMSI] whole-plant cold vent and diffuse emissions split over the three loops in proportion to their inventory mass |
| 14 | Leak mass / rate | 9,278 kg / 0.77-0.88 kg/s | Partial | Havtil (2024), report 2023/809, p. 27: "Estimert total lekkasjemengde: 9278 kg" (SR circuit, 31 May 2023); used here on another loop |
| 15 | Composition cycle T_c | 168 h | Not yet | [ASUMSI] composition cycle: the loop composition is brought back by component make-up and vent/drain once a week (CONTEXT 9; context/research/2026-12-16-hammerfest-assumptions.md A4) |
| 16 | Inventory band | +-0.5 % | Not yet | [ASUMSI] inventory band at the end of a cycle: +-0.5 % of the loop inventory, read on the receiver/accumulator level |
| 17 | Composition bound | +-0.1 mol/mol | Partial | Composition bound +-0.1 mole fraction around the base (CONTEXT 14.5; PLAN 0) |
| 18 | Composition rate limit | 0.005 per h | Not yet | [ASUMSI] composition rate limit 0.005 mol/mol per hour: over the fast-layer settling time (about 10 min) the composition moves < 0.001; B100 rev 2 promises a rate limit without a value (course/notes/00_B100_digest.md) |
| 19 | Source availability | 1 % of the source stream | Not yet | [ASUMSI] source availability: make-up at most 1 % of the source stream flow |
| 20 | dJ* per 0.1 % theta (nominal, Step-7 fit slope) | 0.821 USD/h (v10 point at theta = 0.001: 0.825 USD/h) | Partial | v10 (equipment/06, composition_makeup.json), rebuilt models, PR; v10 costs (fuel 9 USD/MMBtu, eta_GT 0.42, CO2) carry their own status |
| 21 | Seawater cases | Tsw 9 / 12 / 15 degC | Partial | thinkstep (2017) p. 51, 3-9 degC; 6 K approach [ASUMSI] (PLAN 0, D1) |
| 22 | Flow / GC / level errors | 1 % / 0.001 / 1 % of span | Partial | Flow measurement error 1 % (Verheyleweghen & Jaeschke level, CONTEXT 5); GC and level [ASUMSI] |
| 23 | GC dead time | 600 s | Not yet | [ASUMSI] analyser dead time: 5 min GC cycle + 5 min sample line |
| 24 | Valve loop lag / dead time | 3.0 s / 1.0 s | Not yet | [ASUMSI] valve actuator + flow transmitter lag |
| 25 | Optimum R* | 2.49e-06 (L0), 6.96e-05 (10 L0), 9.60e-05 (leak) | Partial | this unit, Step 10 (inherits M, L0 [ASUMSI]) |
| 26 | J_unit at R* | 1.037 / 34.60 / 49.79 USD/h | Partial | this unit, Step 10 |

