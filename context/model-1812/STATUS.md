# model-1812 status

One section per workstream, written by its agent with `bin/status.py`.

## WS1

_18 Dec 09:53 UTC_ Milestone 2 (commit d08be00). Case B hold (C2/C3/N2 make-up [ASUMSI]): J* 18,056.70, dJ -163.25 USD/h vs v10 (= equipment/06 joint), 6/7 multistarts at 18,056.6989, 29 valid grid-section points all >= +0.007 USD/h. Case A (P&ID sources): dJ 0 (all FF directions raise J: FF-3 +10.3, FF-1 +0.93, FF-2 +1.29 USD/h per 0.1 %); with an SR light-end vent -33.7 USD/h (vent removes N2). Case B steady (continuous make-up; NG brings N2 into LR, C3 into SR): -30.7/-31.3. SOC with composition free at the B-hold optimum: k = 6 (5 composition, 1 fast; lr.Pl, sr.Pl, RPC-MP.UA newly active); full H 0.87 USD/h, best 6 single CVs [F.pr1, PR.Tmix, SR1.T2, lr.w.C2, lr.w.C3, sr.w.C2] 9.7; constant R nonlinear loss 10.8 / 5.0 (seawater 3 / 9 C), 9.6 (feed -3 %). composition_states.json updated. Next: feed +3 % check, B-steady multistart finish, write-up.

## WS2a

_18 Dec 09:05 UTC_ Done. FF-1/FF-2/FF-3 12 steps in equipment/10-ff1, 11-ff2, 12-ff3 (README with closing table, code/run.py, results/steps.json, fig_steps.png); shared code and v10 points in equipment/tools/ws2a. dJ* per 0.1 % inventory replaced: 0.82 / 1.15 / 10.44 USD/h (equipment/06: 0.83 / 1.15 / 10.34; FF-3 also 4.50 USD/h per 0.001 R via the PR LP superheat). Seawater 3/9 degC: 0.63/1.04, 1.04/1.27, 11.07/9.91. R* = inventory bound (2.49e-6 at the emissions-based loss) in all 84 cases per unit; J_unit 1.04 / 1.45 / 13.3 USD/h (7-day cycle). Inventory-level CV with ratio inner loop feasible 84/84 (worst loss 0.15 / 0.14 / 1.66 USD/h), constant R/m/GC 28-35/84; no negative loss. Agrees with WS1 composition_states case A (FF weight ~0). Write-up context/model-1812/WS2a.md.

## WS2b

_18 Dec 09:53 UTC_ Done. Equipment 13-17 (PR1, PR2, LR, SR1, SR2 casings with motors) carry the 12 steps on v10 mode I (PR): casing model reproduces v10 W/T2 (<0.03 kW); heads vs SATE -1.4/-3.5/+8.7 %; motors 57.2/33.0/53.6 MWe, LR motor at its limit in all cases (32.7 USD/h per MWe). Unit optimum with the v10 inlet response matches the plant within 0.03 bar; fixed inlet goes to a bound (0.7-34 USD/h). SOC on 15 points per CV with rebuilt passes: best casing CVs SR1.T2 0.65, SR2.T2 0.60, PR1.T2 25.3, PR.Tmix 36.6, LR at motor limit (back-off 11.0 base, 36.2 worst); SR 60 bar back-off 7.6 base, 143 at feed+10; flow ratios beat absolute flows. Map, eta 0.82 and loop dynamics [ASUMSI]. Notes: context/model-1812/WS2b.md.

## WS2c

not started

## WS2d

not started

## WS2e

not started

## WS3

not started

## WS4

not started

## WS5

_18 Dec 09:45 UTC_ Emulator calibrated and checked (model/emulator). Against 11 v10 optima with the same exchanger geometry: T_LNG <= 0.18 K, Tng <= 0.09 K, superheats <= 0.66 K, J at matched T_LNG within 0.28 % (45 USD/h; 9 of 11 within 0.1 %). Steady gains of the paired loops within -3/+22 % of rga.json (pc2 near zero in both). Responses much faster than the lumped dynamics.json tau (sh t63 1.5-10.5 s vs 19-134 s; tc1 25 s vs 134 s): distributed walls, explained in WS5.md. Speed 0.99 ms per 0.1 s step here under load 5 (RTF 101 median, 105 best). Writing WS5.md, Jetson/Pi margins next.

## WS6

_18 Dec 08:46 UTC_ All six items written in context/model-1812/WS6.md with sources and v10 sensitivities from the regime optimum (J* 18,219.95). (1) SR flow: Statoil design 463.642 t/h (Jensen 2003 E.5); v10 457.9 t/h, and v10's SR suction 42.97 m3/s matches the compressor's 42 m3/s (Brighenti 2007 Table 1); fixing 463.6 t/h costs +1.67 USD/h, same active set; 632 t/h (equipment 5 stand-alone closure at 3.08 bar) not reachable within the SR motor (scan to 600 t/h: +699 USD/h, active set changes). (2) pr-aux1/2: working reading PR chillers for Systems 26/27 [ASUMSI]; E.5 imbalance 131.9 t/h at two levels = about +3.96 MW, +517 USD/h, PR motor would bind between Tsw 15 and 17 C. (3) LR has the 32 MW motor (three sources); shaft reading kept (IEC 60034-1 5.5.3, Siemens 'output'); electrical +34.70 USD/h, same active set. (4) 3/6/9 C confirmed (thinkstep 2017, OGJ, Rian 2006, E.5 6 C), 4/7/11 overturned; J* Tsw 9/12/15 = 17,640.8/18,219.95/18,832.1, active set unchanged to Tsw 17. (5) C2/C3 from System 26 (Bellona p.18, Havtil 2020 p.13), N2 from ASU; propane make-up lowers J* in PR and LR. (6) System 27 = N2-free product (supervisor), FF-3 +10.65 USD/h per 0.1 %. Five search prompts in SEARCH-PROMPTS.md. Next: final check, report.

## WS7

_18 Dec 08:37 UTC_ Round 1 baseline done (context/model-1812/VERIFY.md, scripts in verify/). PASS: clean rerun of loops.start() (J* 18,219.952113 USD/h, W 139.518599 MW, valid, same 12 active constraints and 4 free directions SR1.T2, F.pr2, F.sr, LR.T2); closure per unit and plant-wide (residual 0.29 kW of 270.5 MW, = verification.json); all mode I limits; VH2015 COP 1.341870; J&S ledgers reproduce exactly; STATUS.md regenerates identically from the JSONs. FAIL: J&S 10.896 MW not held on the published point (strict replay 10.551 MW, -3.17 %, infeasible; 10.860 MW is a modified BASE point); fuel price, EUA, HHV/LHV and component HHVs cited only to repo files, no [ASUMSI]; equipment/01 rows unmarked or without page; seawater 3-9 C quote not in context/papers or context/research; STATUS.md §3 sentence on two *.valid guards is stale. check_ws.py <WS> [--rerun] ready for rounds 2-3 (fill verify/ws_commands.json).

## WS0

_18 Dec 08:21 UTC_ Plan written (PLAN.md). Round 1 starting: WS1, WS2a, WS2b, WS5, WS6, WS7.
