# Equipment 11 - FF-2 + rv-2: liquefied NG make-up into the SR loop at the subcooling SWHE

Files: `code/run.py` (selects the unit; the model is shared with the other two ratio controls in `equipment/tools/ws2a/ff.py` and `steps.py`), `results/steps.json` (every step), `results/fig_steps.png` (step 9 contour with the constraint lines, cost against R, leak test). Seawater points of v10: `equipment/tools/ws2a/results/v10_seawater*.json`. Reproduce: `python3 -I equipment/11-ff2/code/run.py` from the repository root.

This unit moves the 3 Oct goal directly: the SR composition is an operating variable, and FF-2 is the valve that moves it.

FF-2 is the ratio station on the make-up line from the liquefied NG (take-off at the subcooling SWHE inlet, S07 -> S08) into the SR loop. rv-2 is its single valve; the make-up enters the SR liquid at the SCHX tube inlet (S09 -> S55). The SR circulation (S62, srRet) is the wild flow.

## Results in one paragraph

Every 0.1 % of the SR inventory replaced by FF-2 make-up raises the plant cost by 1.15 USD/h (v10, every other DOF re-optimised; equipment/06: 1.15). The unit cost therefore rises with R everywhere, and the optimum make-up is the smallest one that keeps the loop inventory: IPOPT gives R* = 2.49e-06 (m* = 0.93 kg/h) at the emissions-based loss, with the inventory constraint active and J_unit = 1.45 USD/h averaged over a 7-day composition cycle; 42.6 USD/h at ten times that loss, and 75.2 USD/h when a 9,278 kg leak (Havtil 2024) is refilled through FF-2 within the cycle. The grid check agrees with IPOPT within 7.2e-13 USD/h. Self-optimising control: a constant ratio, a constant make-up flow and an analyser composition setpoint ignore the loss rate and are feasible in 32, 35 and 28 of 84 cases; the loop inventory (receiver or accumulator level) with the ratio station as the inner loop is feasible in 84 of 84 (worst loss 0.14 USD/h, no negative loss). It is the recommended CV. Control: ratio PI on the make-up flow (SIMC Kc = 0.0457 per mol/s of error, tauI = 3.0 s), its setpoint from the inventory controller (integrating, SIMC tauI = 2,502 s), with a rate limiter from the composition rate bound.

## Step 1. Inputs (v10 mode I through the stream map)

| Stream | From -> to | F (mol/s) | T (degC) | P (bar a) | Phase | z N2 / C1 / C2 / C3 |
|---|---|---|---|---|---|---|
| S07 | lchx (tube NG) -> schx (tube NG) | 10,327.5 | -85.40 | 60.500 | L | 0.0181 / 0.9462 / 0.0280 / 0.0077 |
| S08 | S07 (take-off) -> rv-2 | 0.0 | -85.40 | 60.500 | L | 0.0181 / 0.9462 / 0.0280 / 0.0077 |
| S55 | lchx (tube SR) -> schx (tube SR) | 6,110.3 | -85.40 | 58.000 | L | 0.0743 / 0.6488 / 0.2769 / 0.0000 |
| S62 | schx (shell) -> sr-sd | 6,110.3 | -88.21 | 2.126 | V | 0.0743 / 0.6488 / 0.2769 / 0.0000 |

Source: liquefied NG at the SCHX inlet (S07/S08, from lchx). Injection: SR liquid from lchx into the SCHX tube (S55). The make-up flow is zero in v10 mode I (D7 of the stream map); the inlet of the valve is the take-off stream itself, the loop stream is the outlet of the upstream unit. Checks: S08 (valve inlet) = S07 (take-off) in T, P, z: pass; wild flow S62 = v10 mode I circulation: pass; after-valve state recomputed (PH flash) = stream map S09: pass; loop stream S55 phase by PR flash = stream map: pass.

## Step 2. Outputs

After the valve (S09): -85.71 degC, 58.000 bar, phase L, isenthalpic (PH flash, PR). The mixed stream goes to schx (tube SR):

| R = m/F | m (mol/s) | T mixed (degC) | Phase | Subcooling / superheat (K) | Component closure (mol/s) |
|---|---|---|---|---|---|
| 0.000 | 0.000 | -85.399 | L | 21.12 | 0.000 |
| 1.00e-05 | 0.061 | -85.399 | L | 21.12 | 2.27e-13 |
| 1.00e-04 | 0.611 | -85.399 | L | 21.12 | 0.000 |
| 0.001 | 6.110 | -85.396 | L | 21.12 | 2.27e-13 |
| 0.010 | 59.287 | -85.372 | L | 21.08 | 0.000 |

Liquid NG at -85.7 degC joins SR liquid at -85.4 degC and 58 bar: the mixed stream stays liquid with about 21.1 K subcooling at the valve maximum. The valve works on 2.5 bar only (60.5 -> 58.0 bar); it is not choked (choked limit 25.8 bar).

## Step 3. Model

**Valve rv (IEC 60534-2-1 sizing equations).** Liquid service: Q = Kv sqrt(dP_eff / (rho/rho0)), dP_eff = min(dP, FL^2 (P1 - FF pv)), FF = 0.96 - 0.28 sqrt(pv/pc). Installed characteristic equal percentage, Kv(u) = Kv_max Rv^(u-1), Rv = 50.

Inlet 60.50 bar, -85.40 degC, rho 300.0 kg/m3, pv 41.31 bar; outlet 58.000 bar (loop pressure at the injection). Sizing: 1.0 kg/s fully open [ASUMSI] gives Kv_max = 4.157 m3/h (not choked). R range: 1.94e-04 (Kv_max/Rv) to 0.010 (fully open). Check against `model/v10/results/ratios.json` (R = 0.001): Kv there 0.133 to 2.33 bar; here 0.428 to the stream-map injection pressure (the two differ by the outlet pressure only).

| Opening u | Kv (m3/h) | m (kg/s) | R | Choked |
|---|---|---|---|---|
| 0.1 | 0.1229 | 0.0296 | 2.87e-04 | False |
| 0.3 | 0.2688 | 0.0647 | 6.28e-04 | False |
| 0.5 | 0.5879 | 0.1414 | 0.001 | False |
| 0.7 | 1.2855 | 0.3092 | 0.003 | False |
| 0.9 | 2.8111 | 0.6762 | 0.007 | False |
| 1.0 | 4.1569 | 1.0000 | 0.010 | False |

Fully open against dP: 0.25 bar -> 0.316 kg/s, 0.62 bar -> 0.500 kg/s, 1.25 bar -> 0.707 kg/s, 1.87 bar -> 0.866 kg/s, 2.50 bar -> 1.000 kg/s, 3.12 bar -> 1.118 kg/s.

**Mixing at the injection.** F_out = F_loop + m; F_out z_out = F_loop x + m z; F_out h_out = F_loop h_loop + m h_mk; (T, phase) from the PH flash at the line pressure (Step 2 table).

**Loop inventory and composition.** dM/dt = m - L - b, M dx/dt = m (z - x) with the loss L and any withdrawal b at the loop composition [ASUMSI]; at constant M, x(t) = z + (x0 - z) exp(-R F t / M) and theta(t) = 1 - exp(-R F t / M). M = 600 s of circulation [ASUMSI, ratios.py] = 3.666 Mmol = 76.3 t (MW 20.82 g/mol). Time constant M/(R F): R=1e-05 16,666.7 h, R=0.0001 1,666.7 h, R=0.001 166.7 h, R=0.01 16.7 h. Line transit 21.4 s (v10 dynamics.json). The SR support in v10 is N2/C1/C2; the 0.77 % C3 of the NG is dropped and the direction renormalised (as in equipment/06).

Make-up direction z (restricted to the loop support): 0.0182 / 0.9535 / 0.0283 / 0.0000; loop base x0: 0.0743 / 0.6488 / 0.2769 / 0.0000; largest |z - x0| = 0.3048.

## Step 4. Disturbances

| Disturbance | F_wild (mol/s) | dJ* per 0.1 % theta (USD/h) | Basis |
|---|---|---|---|
| nominal (seawater 6 degC, Tsw 12) | 6,110.3 | 1.153 | make-up runs (equipment/06) and v10_extend.json |
| seawater 3 degC (Tsw 9) | 6,066.6 | 1.043 | v10_seawater.json (continuation in Tsw at the base composition, then theta); nominal curve scaled by 0.905 (ratios 0.904, 0.905) |
| seawater 9 degC (Tsw 15) | 6,155.7 | 1.271 | v10_seawater.json (continuation in Tsw at the base composition, then theta); nominal curve scaled by 1.103 (ratios 1.103, 1.102) |
| feed flow -5 % | 5,781.4 | 1.029 | composition_dist (equipment/06): slope at theta 0.25 %, curve scaled |
| feed flow +5 % | 6,451.3 | 1.291 | composition_dist (equipment/06): slope at theta 0.25 %, curve scaled |
| feed N2 -0.5 %-point | 6,110.9 | 1.156 | composition_dist (equipment/06): slope at theta 0.25 %, curve scaled |
| feed N2 +0.5 %-point | 6,109.9 | 1.151 | composition_dist (equipment/06): slope at theta 0.25 %, curve scaled |

Inventory loss L (mol/s, at the loop composition): zero; L0 = 0.0455 (3.41 kg/h, 15.9 % of the whole-plant cold vent + diffuse emissions of 21.4 kg/h, Equinor Årsrapport 2024, p. 7, split by inventory mass [ASUMSI]); 10 L0; and L0 plus the 9,278 kg leak of Havtil (2024, p. 27) refilled within the cycle (0.7825 mol/s on average). Seawater 3 / 6 / 9 degC enters v10 as Tsw 9 / 12 / 15 (PLAN 0).

## Step 5. Manipulated variable

valve opening u of rv-2 (0-1): m = W(Kv(u), dP)/MW;  R = m / F_wild. Controllable R range 1.94e-04 to 0.010; below it the valve works intermittently and the time-average R counts (the optimum R* lies below this range at the nominal loss).

## Step 6. Controlled variables (candidates)

R = m/F_wild (ratio station, FFIC); m (make-up flow, FIC); loop key composition x_C1 (process GC on the SR loop); loop inventory (receiver/accumulator level), with the ratio station as the inner loop. Monitored: phase and subcooling/superheat of the mixed stream; valve opening; composition rate dx/dt.

## Step 7. Objective

J_unit(R) = (1/T_c) int_0^T_c dJ*(theta(t)) dt, T_c = 168 h [ASUMSI]. dJ*(theta) is the v10 plant cost change (USD/h) with the SR composition at x0 + theta (z - x0) and every other operating DOF re-optimised (equipment/06 make-up runs to theta = 0.04, `equipment/tools/ws2a/results/v10_extend.json` beyond; rebuilt models, PR): fitted dJ* = 1,150.4 theta + 2,440.9 theta^2 + 186.7 theta^3 (largest relative residual 3.2e-06 % over 8 v10 points up to theta = 0.030; beyond the last point the curve is continued along its tangent).

| theta | dJ* v10 (USD/h) | fit (USD/h) |
|---|---|---|
| 0.0010 | 1.153 | 1.153 |
| 0.0025 | 2.891 | 2.891 |
| 0.0050 | 5.813 | 5.813 |
| 0.0075 | 8.766 | 8.766 |
| 0.0100 | 11.748 | 11.748 |
| 0.0150 | 17.806 | 17.806 |
| 0.0200 | 23.986 | 23.986 |
| 0.0300 | 36.714 | 36.714 |

Solved v10 points that fail the site-flash check and are not used (phase label of one block differs): theta 0.040: 49.9 USD/h (RPC-LP.sr5 model 2P, site V), theta 0.060: 77.9 USD/h (RPC-LP.sr5 model 2P, site V), theta 0.080: 108.0 USD/h (RPC-LP.sr5 model 2P, site V), theta 0.100: 141.8 USD/h (RPC-LP.sr5 model 2P, site V), theta 0.130: 200.8 USD/h (RPC-LP.sr5 model 2P, site V), theta 0.160: 271.0 USD/h (RPC-LP.sr5 model 2P, site V), theta 0.200: 699.3 USD/h (RPC-LP.sr5 model 2P, site V). Up to theta = 0.16 they lie within 24.2 % of the tangent continuation used in J_unit.

Not in J_unit: value of the make-up gas and of any withdrawn refrigerant (outlet not known, CONTEXT 14.1).

## Step 8. Constraints (as bounds on R, nominal case, L = L0)

| Constraint | Bound on R | Basis |
|---|---|---|
| inv_low | R >= 2.49e-06 | inventory at the end of the cycle >= -0.5 % [ASUMSI band] |
| inv_high | R <= 1.24e-05 | inventory at the end of the cycle <= +0.5 % (no outlet known, CONTEXT 14.1) |
| valve | R <= 0.010 | valve fully open (u = 1) |
| source | R <= 0.017 | source availability, 1 % of the source stream [ASUMSI] |
| comp | R <= 3.95e-04 | |x - x0| <= 0.1 at the end of the cycle: theta <= 0.3281 |
| rate | R <= 0.003 | |dx/dt| <= 0.005 per hour [ASUMSI] |
| phase | R <= none within the valve range | phase of the mixed stream (line phase kept) |

## Step 9. Contour and cost curve

`results/fig_steps.png`, left: J_unit over (R, L) on log axes with every constraint line; the feasible region lies right of the solid black line (inventory at its lower band limit) and left of every other line. J_unit depends on R only (a loss at the loop composition does not move x); L moves the inventory lines. Middle: J_unit against R at the nominal disturbance (monotone increasing). Right: leak test (Step 12).

## Step 10. IPOPT on the unit problem

min over R of J_unit(R) subject to the Step-8 bounds; R scaled by its valve maximum; five starts (0, 1, 10, 50, 100 % of R_max).

| Disturbance | Loss | R* | m* (mol/s) | J_unit* (USD/h) | Active |
|---|---|---|---|---|---|
| nominal | L0 | 2.49e-06 | 0.0152 | 1.450 | inv_low |
| nominal | zero | 0 | 0 | 0 | R >= 0 |
| nominal | ten | 6.96e-05 | 0.4251 | 42.560 | inv_low |
| nominal | leak | 1.23e-04 | 0.7522 | 75.237 | inv_low |
| Tsw9 | L0 | 2.51e-06 | 0.0152 | 1.311 | inv_low |
| Tsw9 | zero | 0 | 0 | 0 | R >= 0 |
| Tsw9 | ten | 7.01e-05 | 0.4251 | 38.496 | inv_low |
| Tsw9 | leak | 1.24e-04 | 0.7522 | 68.053 | inv_low |
| Tsw15 | L0 | 2.48e-06 | 0.0152 | 1.599 | inv_low |
| Tsw15 | zero | 0 | 0 | 0 | R >= 0 |
| Tsw15 | ten | 6.91e-05 | 0.4251 | 46.938 | inv_low |
| Tsw15 | leak | 1.22e-04 | 0.7522 | 82.975 | inv_low |
| feed-5 | L0 | 2.64e-06 | 0.0152 | 1.294 | inv_low |
| feed-5 | zero | 0 | 0 | 0 | R >= 0 |
| feed-5 | ten | 7.35e-05 | 0.4251 | 37.991 | inv_low |
| feed-5 | leak | 1.30e-04 | 0.7522 | 67.159 | inv_low |
| feed+5 | L0 | 2.36e-06 | 0.0152 | 1.623 | inv_low |
| feed+5 | zero | 0 | 0 | 0 | R >= 0 |
| feed+5 | ten | 6.59e-05 | 0.4251 | 47.663 | inv_low |
| feed+5 | leak | 1.17e-04 | 0.7522 | 84.257 | inv_low |
| N2-0.5 | L0 | 2.49e-06 | 0.0152 | 1.453 | inv_low |
| N2-0.5 | zero | 0 | 0 | 0 | R >= 0 |
| N2-0.5 | ten | 6.96e-05 | 0.4251 | 42.673 | inv_low |
| N2-0.5 | leak | 1.23e-04 | 0.7522 | 75.437 | inv_low |
| N2+0.5 | L0 | 2.49e-06 | 0.0152 | 1.447 | inv_low |
| N2+0.5 | zero | 0 | 0 | 0 | R >= 0 |
| N2+0.5 | ten | 6.96e-05 | 0.4251 | 42.496 | inv_low |
| N2+0.5 | leak | 1.23e-04 | 0.7522 | 75.123 | inv_low |

## Step 11. Verification against the grid

Each optimum is compared with a 4,001-point grid over the valve range and a 2,001-point grid next to the lower feasible bound: largest |J_IPOPT - J_grid| = 7.18e-13 USD/h, largest |R_IPOPT - R_grid| = 1.16e-18; J_unit monotone increasing in R on every grid: yes; the five starts agree within 8.16e-12 USD/h.

## Step 12. Self-optimising control

Candidates set the cycle-average make-up; each is tuned at the nominal point (R_sp = 2.49e-06, m_sp = 0.0152 mol/s, analyser setpoint theta = 0.00251 on x_C1). Every disturbance of Step 4 is combined with every loss case and with measurement errors of -1, 0, +1 times: flow 1 % of reading (the ratio uses two flows; Verheyleweghen & Jäschke benchmark level), GC 0.001 mol/mol [ASUMSI], level 1 % of span [ASUMSI] (span = twice the band); the inventory CV carries a back-off of one level error (367 mol). Loss = J_unit(policy) - J_unit(R*) for the cases that meet every constraint.

| CV | Feasible cases | Mean loss (USD/h) | Worst loss (USD/h) | Negative losses |
|---|---|---|---|---|
| constant R | 32 / 84 | 0.970 | 1.749 | 0 |
| constant m | 35 / 84 | 0.875 | 1.640 | 0 |
| analyser x_key | 28 / 84 | 0.843 | 2.142 | 0 |
| inventory (level) + ratio inner loop | 84 / 84 | 0.045 | 0.138 | 0 |

Why: a loss at the loop composition does not change x, so neither the ratio, the flow nor the analyser sees it; only the inventory does. The inventory CV meets every constraint in every case.

**Control loops.** Inner: ratio station FFIC (m_sp = R_sp F_wild) on rv; outer: inventory (level) controller that sets R_sp; a rate limiter on m_sp from the composition rate bound. Tuning by SIMC (Skogestad 2003) against Ziegler-Nichols (closed loop), `equipment/tools/tuning.py`:

| Loop | Model | SIMC Kc | SIMC tauI (s) | Ms | ZN Kc | ZN tauI (s) | Ms |
|---|---|---|---|---|---|---|---|
| make-up flow (u -> m) | k 32.800 mol/s per unit opening, tau 3.0 s, theta 1.0 s [ASUMSI] | 0.0457 | 3.00 | 1.59 | 0.0737 | 2.98 | 2.30 |
| composition x_C1 (m -> x) at R = 0.001 | k 0.0499 per mol/s, tau = M/m 166.7 h, theta 1,221 s (GC + transit + one circulation), tauc 7,200 s | 1,428.5 | 33,686 | 1.15 | 6,967.6 | 4,068 | 2.82 |
| inventory (m -> M, integrating) | kprime 1, theta 25.4 s, tauc 600 s | 0.00160 1/s | 2,502 | - | - | - | - |

SIMC gives Ms 1.59 and 1.15 against ZN 2.30 and 2.82 (flow, composition loop): ZN is too aggressive; SIMC is kept. The composition loop is slow because tau = M/m is days at realistic make-up rates; it is a monitoring loop, not the economic CV.

**Leak test** (Havtil 2024 leak rate 0.77 kg/s for 3.35 h, here on the SR loop): with the inventory loop and the valve limit (1.00 kg/s) the inventory dips by 0.46 % and theta reaches 11.87 % in 24 h; with the composition rate limit (0.282 kg/s) it dips by 6.72 % and recovers once the leak stops. The rate limit and the inventory band conflict during a large leak: the selector must give the inventory priority, or the band must be wider.

**Sensitivity of the nominal optimum (L = L0) to the [ASUMSI] items**, one at a time:

| Changed | Value | R* | J_unit* (USD/h) | Note |
|---|---|---|---|---|
| base (T_c 168 h, M = 600 s x F, band 0.5 %) | - | 2.49e-06 | 1.450 |  |
| composition cycle T_c (h) | 24.000 | 0 | 0 |  |
| composition cycle T_c (h) | 720.000 | 6.30e-06 | 16.096 |  |
| inventory M / F (s) | 300.000 | 4.97e-06 | 5.829 | all three inventories scaled together; L0 unchanged |
| inventory M / F (s) | 1,200.000 | 0 | 0 | all three inventories scaled together; L0 unchanged |
| inventory band (fraction of M) | 0.002 | 5.47e-06 | 3.190 |  |
| inventory band (fraction of M) | 0.020 | 0 | 0 |  |

A cycle shorter than the time the band takes to fill (or a wider band) gives R* = 0: the loss is carried by the inventory until the next correction.

**Cross-check with the plant-level composition states** (`model/v10/results/ws1/composition_states.json`, same inventory basis M = 600 s x F, same entry point S55 (SR before the SCHX)): with the P&ID sources only (case A) the plant optimum puts a weight of 1.18e-07 on FF-2, i.e. no composition move, which is this unit's result (make-up only for the inventory). The plant-level study assumes a loss of 1 % of M per day (0.424 mol/s), close to this unit's 10 L0 case (0.455 mol/s). With C2/C3 (and N2) component sources (case B, steady) FF-2 carries a share 0.648 of the blended make-up (R_hold = 4.50e-05); that blend is outside this single-source unit and belongs to the loop subsystem.

## Interface to the SR subsystem

The ratio controls belong to the subsystem of the loop they feed (8 Dec). FF-2 passes upward one number: the cost of the composition it moves, 1.15 USD/h per 0.1 % of inventory replaced (nominal; Step 4 for the disturbed values). The number is a slope at the base; the full curve is the Step-7 fit (v10 points to theta = 0.03). Because every source on the P&ID is methane-rich, the unit never lowers the plant cost: its economic optimum is the inventory constraint, and the composition optimum of equipment/06 (heavier refrigerants) is reached only through a C2/C3 source or a light-end outlet (CONTEXT 14.1).

## Open

- Beyond the last v10 point (theta = 0.030) J_unit uses the tangent of the fit; the leak case of a small loop can reach there.
- Loop inventory (M = 600 s of circulation) and the loss split are [ASUMSI]; both scale R* and J_unit directly.
- The outlet of the loop (vent, bleed, drain) is unknown (CONTEXT 14.1); the upper inventory line assumes none.
- Seawater points: seawater 3 degC (Tsw 9): computed, seawater 9 degC (Tsw 15): computed.

## Summary of every number used and its status

| No | Quantity | Value | Status (Confirmed/Partial/Not yet) | Source |
|---|---|---|---|---|
| 1 | Source composition N2/C1/C2/C3 | 0.0181 / 0.9462 / 0.0280 / 0.0077 | Partial | Jensen (2003), Statoil basis, feed of v10 |
| 2 | Source state at the valve inlet | -85.40 degC, 60.50 bar | Partial | stream map S07 (v10 mode I, PR) |
| 3 | Loop stream at the injection | -85.40 degC, 58.000 bar, L | Partial | stream map S55 (v10 mode I) |
| 4 | Wild flow (loop circulation) | 6,110.3 mol/s | Partial | v10 mode I (mode_I_released.json), stream S62 |
| 5 | Loop base composition x0 | 0.0743 / 0.6488 / 0.2769 / 0.0000 | Partial | Jensen (2003) Table E.1 / text, wt % -> mol % (CONTEXT 9) |
| 6 | Equation of state | Peng-Robinson | Confirmed | Pak Risvan 28 Nov; v10 site flash |
| 7 | Valve sizing equations | IEC 60534-2-1 | Partial | IEC 60534-2-1 (standard equations; this valve is not a plant datum) |
| 8 | Valve capacity | 1.0 kg/s, Kv_max 4.157 | Not yet | [ASUMSI] valve sized to pass 1 kg/s fully open: covers the largest sourced loss rate (0.88 kg/s, Havtil 2024 p. 27) |
| 9 | Rangeability | 50 | Not yet | [ASUMSI] inherent rangeability 50 of an equal-percentage globe valve (typical value, no plant source) |
| 10 | FL / xT / gamma | 0.9 / 0.7 / 1.3 | Not yet | [ASUMSI] liquid pressure-recovery factor (model/v10/ratios.py) |
| 11 | Loop inventory M | 3.666 Mmol (76.3 t) | Not yet | [ASUMSI] loop inventory = 600 s of circulation (model/v10/ratios.py); no public inventory for Hammerfest (context/research/2026-12-16-hammerfest-assumptions.md, notes) |
| 12 | Plant cold vent + diffuse emissions | 21.41 kg/h | Partial | Equinor, Årsrapport 2024 til Miljødirektoratet, Hammerfest LNG, ch. 7, p. 7 (papers/equinor-2024-arsrapport-hammerfest-lng.pdf): cold vent + diffuse 164.64 t/y CH4 and 22.92 t/y nmVOC for the whole plant; used as an upper bound of the refrigerant losses |
| 13 | Loss L0 of this loop | 3.41 kg/h = 0.0455 mol/s | Not yet | [ASUMSI] whole-plant cold vent and diffuse emissions split over the three loops in proportion to their inventory mass |
| 14 | Leak mass / rate | 9,278 kg / 0.77-0.88 kg/s | Confirmed | Havtil (2024), report 2023/809, p. 27: "Estimert total lekkasjemengde: 9278 kg" (SR circuit, 31 May 2023) |
| 15 | Composition cycle T_c | 168 h | Not yet | [ASUMSI] composition cycle: the loop composition is brought back by component make-up and vent/drain once a week (CONTEXT 9; context/research/2026-12-16-hammerfest-assumptions.md A4) |
| 16 | Inventory band | +-0.5 % | Not yet | [ASUMSI] inventory band at the end of a cycle: +-0.5 % of the loop inventory, read on the receiver/accumulator level |
| 17 | Composition bound | +-0.1 mol/mol | Partial | Composition bound +-0.1 mole fraction around the base (CONTEXT 14.5; PLAN 0) |
| 18 | Composition rate limit | 0.005 per h | Not yet | [ASUMSI] composition rate limit 0.005 mol/mol per hour: over the fast-layer settling time (about 10 min) the composition moves < 0.001; B100 rev 2 promises a rate limit without a value (course/notes/00_B100_digest.md) |
| 19 | Source availability | 1 % of the source stream | Not yet | [ASUMSI] source availability: make-up at most 1 % of the source stream flow |
| 20 | dJ* per 0.1 % theta (nominal, Step-7 fit slope) | 1.153 USD/h (v10 point at theta = 0.001: 1.153 USD/h) | Partial | v10 (equipment/06, composition_makeup.json), rebuilt models, PR; v10 costs (fuel 9 USD/MMBtu, eta_GT 0.42, CO2) carry their own status |
| 21 | Seawater cases | Tsw 9 / 12 / 15 degC | Partial | thinkstep (2017) p. 51, 3-9 degC; 6 K approach [ASUMSI] (PLAN 0, D1) |
| 22 | Flow / GC / level errors | 1 % / 0.001 / 1 % of span | Partial | Flow measurement error 1 % (Verheyleweghen & Jaeschke level, CONTEXT 5); GC and level [ASUMSI] |
| 23 | GC dead time | 600 s | Not yet | [ASUMSI] analyser dead time: 5 min GC cycle + 5 min sample line |
| 24 | Valve loop lag / dead time | 3.0 s / 1.0 s | Not yet | [ASUMSI] valve actuator + flow transmitter lag |
| 25 | Optimum R* | 2.49e-06 (L0), 6.96e-05 (10 L0), 1.23e-04 (leak) | Partial | this unit, Step 10 (inherits M, L0 [ASUMSI]) |
| 26 | J_unit at R* | 1.450 / 42.56 / 75.24 USD/h | Partial | this unit, Step 10 |

