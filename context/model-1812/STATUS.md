# model-1812 status

One section per workstream, written by its agent with `bin/status.py`.

## WS1

_18 Dec 09:58 UTC_ Done (commit ec07c35+). Case A (FF-1/2/3 only): dJ 0 (every make-up direction raises J; FF-3 +10.3, FF-1 +0.93, FF-2 +1.29 USD/h per 0.1 %); with an SR light-end vent -33.7 USD/h. Case B hold (+C2/C3/N2 [ASUMSI]): 18,056.70, dJ -163.25 = equipment/06 joint; 6/7 multistarts identical, 29 grid points all >= +0.007. Case B steady (continuous make-up; N2/C3 traces from NG): 18,188.69, dJ -31.3. SOC at B hold: k 6 (5 composition + 1 fast), full H 0.87 USD/h, best single set [F.pr1, PR.Tmix, SR1.T2, lr.w.C2, lr.w.C3, sr.w.C2] 9.7; constant R nonlinear loss 10.8/5.0 (seawater 3/9 C), 9.6 (feed -3 %), >= 5 and possibly infeasible at feed +3 % (needs FF-1 to lighten LR). composition_states.json for WS5. Write-up context/model-1812/WS1.md.

## WS2a

_18 Dec 09:05 UTC_ Done. FF-1/FF-2/FF-3 12 steps in equipment/10-ff1, 11-ff2, 12-ff3 (README with closing table, code/run.py, results/steps.json, fig_steps.png); shared code and v10 points in equipment/tools/ws2a. dJ* per 0.1 % inventory replaced: 0.82 / 1.15 / 10.44 USD/h (equipment/06: 0.83 / 1.15 / 10.34; FF-3 also 4.50 USD/h per 0.001 R via the PR LP superheat). Seawater 3/9 degC: 0.63/1.04, 1.04/1.27, 11.07/9.91. R* = inventory bound (2.49e-6 at the emissions-based loss) in all 84 cases per unit; J_unit 1.04 / 1.45 / 13.3 USD/h (7-day cycle). Inventory-level CV with ratio inner loop feasible 84/84 (worst loss 0.15 / 0.14 / 1.66 USD/h), constant R/m/GC 28-35/84; no negative loss. Agrees with WS1 composition_states case A (FF weight ~0). Write-up context/model-1812/WS2a.md.

## WS2b

_18 Dec 09:53 UTC_ Done. Equipment 13-17 (PR1, PR2, LR, SR1, SR2 casings with motors) carry the 12 steps on v10 mode I (PR): casing model reproduces v10 W/T2 (<0.03 kW); heads vs SATE -1.4/-3.5/+8.7 %; motors 57.2/33.0/53.6 MWe, LR motor at its limit in all cases (32.7 USD/h per MWe). Unit optimum with the v10 inlet response matches the plant within 0.03 bar; fixed inlet goes to a bound (0.7-34 USD/h). SOC on 15 points per CV with rebuilt passes: best casing CVs SR1.T2 0.65, SR2.T2 0.60, PR1.T2 25.3, PR.Tmix 36.6, LR at motor limit (back-off 11.0 base, 36.2 worst); SR 60 bar back-off 7.6 base, 143 at feed+10; flow ratios beat absolute flows. Map, eta 0.82 and loop dynamics [ASUMSI]. Notes: context/model-1812/WS2b.md.

## WS2c

_18 Dec 18:33 UTC_ All five seawater coolers done (equipment 20-24, twelve steps each). pr-c1: optimum on the 15 C seawater outlet limit in all six cases (nominal 1,349.5 kg/s, PR out 25.08 C). pr-c2: interior optimum 5,362 kg/s, T_out 11.84 C, price 169.76 USD/h/K, of which 112.0 via pr.cond (218.3 USD/h/bar x 0.513 bar/K); best CV seawater flow (worst loss 97 USD/h). WS2c.md complete. Committing.

## WS2d

_18 Dec 18:38 UTC_ Wide sweep done (runs/wide.json): feasible ranges of the held unit flows around x*, e.g. F.sr -2..+20 %, F.lr -20..+2 %, F.NGPC-LP -10..+35 %. Expander under disturbances (phi 1, eta 0.80) vs bypass optimum: seawater 3 C 496.6, 9 C 527.0, feed +5 % 556.5 USD/h; feed -5 % lands on another local optimum (188.0, different active set) and is being re-solved by feed continuation. Step 12 SOC running for the six valves (two processes), then SOC with the expander in line.

## WS2e

_18 Dec 13:54 UTC_ 13 drum folders 40-52 with 12-step READMEs (J_unit=0, 0 steady-state DOF, feasibility 5/5 cases each, SIMC level/pressure loops); td1-td4 thermosiphon reading breaks v10 cold-end approach at R/F 0.54-0.90 (once-through reading = v10); SR receiver bubble point at 4.11 bar a -156.6 C vs Havtil -157 C. WS2e.md written. Re-running cases.py clean for reproducibility, then final commit.

## WS3

_18 Dec 18:49 UTC_ Done. Sum J_k = J* to 1e-11 at 5 cases. Coupling cost with interfaces held at mode I (PR|LR|SR / PR|LR+SR / PR+LR|SR): Tsw 9 +2.38/+2.38/+0.55, Tsw 15 +2.81/+2.81/+0.60, feed +5 infeasible (LR motor)/-/+12.65, feed -5 +112.43/+93.21/+25.16 USD/h; none negative. ADMM reaches J*: mode I 120 it (6e-4), Tsw 9 1086 it (+2e-4), Tsw 15 1050 it (+3e-4) with rho <= 64; feed ADMM not finished. Prices: prices.json, multiplier = FD except sr.Ph at 60 bar bound (plant price -7.58 USD/h/bar). WS3.md written.

## WS4

_18 Dec 18:56 UTC_ All variants run at benchmark and instrument: margins 5/33 and 10/33, selectors 4/33 and 4/33, override 4/33 and 4/33 (all worse than base 7/33 and 26/33; margins on inactive limits change the active set and diverge, selectors give non-physical closed-loop points). Loss is the back-off (predicted 527/345 USD/h, Tng4 dominant). Design level (T_LNG 0.4 K) + one robust setpoint on RPC-MP.UA (cost 0.45 USD/h): 33/33 feasible, mean 138.5, worst 280.2 USD/h; 125/132 on fresh error patterns (crossings <= 0.07). Running: margins sized on 4 extra patterns. WS4.md written.

## WS5

_18 Dec 10:03 UTC_ Done. Emulator model/emulator (numpy only): vs 11 v10 optima with the same geometry T_LNG <= 0.18 K, superheats <= 0.65 K, J within 0.28 % (S01 TA all, Ideal 9/11). Gains within -3/+22 % of rga.json; responses 5-40x faster than dynamics.json lumped tau (explained; S03 reference needs a decision). 116x real time here at dt 0.1 s; Jetson Orin Nano Super expected 48-68x (GB6 ratio 1.7-2.1), Pi 3B 6-8x (fails 10x; 11-14x with 0.1 s substep). 12 tests pass (also Python 3.10 + numpy 1.21); 2 h soak without failure. Write-up context/model-1812/WS5.md.

## WS6

_18 Dec 08:46 UTC_ All six items written in context/model-1812/WS6.md with sources and v10 sensitivities from the regime optimum (J* 18,219.95). (1) SR flow: Statoil design 463.642 t/h (Jensen 2003 E.5); v10 457.9 t/h, and v10's SR suction 42.97 m3/s matches the compressor's 42 m3/s (Brighenti 2007 Table 1); fixing 463.6 t/h costs +1.67 USD/h, same active set; 632 t/h (equipment 5 stand-alone closure at 3.08 bar) not reachable within the SR motor (scan to 600 t/h: +699 USD/h, active set changes). (2) pr-aux1/2: working reading PR chillers for Systems 26/27 [ASUMSI]; E.5 imbalance 131.9 t/h at two levels = about +3.96 MW, +517 USD/h, PR motor would bind between Tsw 15 and 17 C. (3) LR has the 32 MW motor (three sources); shaft reading kept (IEC 60034-1 5.5.3, Siemens 'output'); electrical +34.70 USD/h, same active set. (4) 3/6/9 C confirmed (thinkstep 2017, OGJ, Rian 2006, E.5 6 C), 4/7/11 overturned; J* Tsw 9/12/15 = 17,640.8/18,219.95/18,832.1, active set unchanged to Tsw 17. (5) C2/C3 from System 26 (Bellona p.18, Havtil 2020 p.13), N2 from ASU; propane make-up lowers J* in PR and LR. (6) System 27 = N2-free product (supervisor), FF-3 +10.65 USD/h per 0.1 %. Five search prompts in SEARCH-PROMPTS.md. Next: final check, report.

## WS7

_18 Dec 18:49 UTC_ Round 3 committed (3e5d6da). WS1 PASS with notes (all reruns reproduce; 2 multistart points re-solved exactly; closure 2.8e-16; box ok; fixes: feed/S27 sources, Verheyleweghen year, one B-steady number). WS2e PASS with notes after fix: drum.py outputs stale vs code (3 steps.json dof fields, 7 READMEs) - rerun drum.py and commit; closure bounds; thinkstep 2017. WS5 PASS with notes: compare/steps/bench/pytest/soak reproduce, RTF 110 at load 6; add warm Tsw 15 reference cases, mark 4 v10_valid false refs.

## WS0

_18 Dec 08:21 UTC_ Plan written (PLAN.md). Round 1 starting: WS1, WS2a, WS2b, WS5, WS6, WS7.
