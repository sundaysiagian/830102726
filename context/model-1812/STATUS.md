# model-1812 status

One section per workstream, written by its agent with `bin/status.py`.

## WS1

_18 Dec 08:30 UTC_ Started 18 Dec: reading v10 composition code, equipment/06 and ratios.json; formulation: FF-1/2/3 make-up flows with withdrawal and loss at loop composition, steady component balance inside the v10 NLP (case A P&ID sources, case B + C2/C3/N2 [ASUMSI]). Next: ws1_core.py and base check (J 18,219.95 with composition fixed).

## WS2a

_18 Dec 08:46 UTC_ FF-1 (equipment/10-ff1) 12 steps written: dJ* 0.83 USD/h per 0.1 % of LR inventory replaced (= equipment/06), R* = 2.49e-6 at the emissions-based loss (inventory band active), J_unit 1.04 USD/h over a 7-day cycle; inventory-level CV feasible 60/60 (worst loss 0.13 USD/h), constant R / m / GC 23-25/60. Seawater Tsw 9/15 and theta > 0.04 v10 points still running; FF-2, FF-3 next.

## WS2b

_18 Dec 08:51 UTC_ Steps 1-11 done for pr-k1, pr-k2, lr-k, sr-k1, sr-k2 (equipment/13-17, README + results/steps.json + fig_step9.png). v10 casing model reproduces W/T2 to <0.01 kW; heads vs SATE 2007: PR 133.1/135, LR 164.0/170, SR 347.7/320 kJ/kg; suction 35.6/36, 46.1/42, 43.0/42 m3/s. Plant at eta 0.90: 126.29 MW (OGJ 127); 0.75: 153.85 MW. Interface prices from held v10 runs: pr.Pm, lr.Ph, sr.Pm free (unit optimum with inlet response = plant within 0.02 bar); pr.Ph at pr.cond (218 USD/h/bar), sr.Ph at 60 bar (7.6 USD/h/bar), LR motor active in all 7 cases. Fixed-inlet unit problems go to a bound: casing and rest not separable on P2. Next: step 12 SOC runs (two processes), then WS2b.md.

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

_18 Dec 08:35 UTC_ Started: emulator design (wall-cell exchangers on PR tables from the site flash, pressure buffers, compressor and valve maps, field pc loops, composition states). Next: property tables, skeleton step().

## WS6

_18 Dec 08:46 UTC_ All six items written in context/model-1812/WS6.md with sources and v10 sensitivities from the regime optimum (J* 18,219.95). (1) SR flow: Statoil design 463.642 t/h (Jensen 2003 E.5); v10 457.9 t/h, and v10's SR suction 42.97 m3/s matches the compressor's 42 m3/s (Brighenti 2007 Table 1); fixing 463.6 t/h costs +1.67 USD/h, same active set; 632 t/h (equipment 5 stand-alone closure at 3.08 bar) not reachable within the SR motor (scan to 600 t/h: +699 USD/h, active set changes). (2) pr-aux1/2: working reading PR chillers for Systems 26/27 [ASUMSI]; E.5 imbalance 131.9 t/h at two levels = about +3.96 MW, +517 USD/h, PR motor would bind between Tsw 15 and 17 C. (3) LR has the 32 MW motor (three sources); shaft reading kept (IEC 60034-1 5.5.3, Siemens 'output'); electrical +34.70 USD/h, same active set. (4) 3/6/9 C confirmed (thinkstep 2017, OGJ, Rian 2006, E.5 6 C), 4/7/11 overturned; J* Tsw 9/12/15 = 17,640.8/18,219.95/18,832.1, active set unchanged to Tsw 17. (5) C2/C3 from System 26 (Bellona p.18, Havtil 2020 p.13), N2 from ASU; propane make-up lowers J* in PR and LR. (6) System 27 = N2-free product (supervisor), FF-3 +10.65 USD/h per 0.1 %. Five search prompts in SEARCH-PROMPTS.md. Next: final check, report.

## WS7

_18 Dec 08:37 UTC_ Round 1 baseline done (context/model-1812/VERIFY.md, scripts in verify/). PASS: clean rerun of loops.start() (J* 18,219.952113 USD/h, W 139.518599 MW, valid, same 12 active constraints and 4 free directions SR1.T2, F.pr2, F.sr, LR.T2); closure per unit and plant-wide (residual 0.29 kW of 270.5 MW, = verification.json); all mode I limits; VH2015 COP 1.341870; J&S ledgers reproduce exactly; STATUS.md regenerates identically from the JSONs. FAIL: J&S 10.896 MW not held on the published point (strict replay 10.551 MW, -3.17 %, infeasible; 10.860 MW is a modified BASE point); fuel price, EUA, HHV/LHV and component HHVs cited only to repo files, no [ASUMSI]; equipment/01 rows unmarked or without page; seawater 3-9 C quote not in context/papers or context/research; STATUS.md §3 sentence on two *.valid guards is stale. check_ws.py <WS> [--rerun] ready for rounds 2-3 (fill verify/ws_commands.json).

## WS0

_18 Dec 08:21 UTC_ Plan written (PLAN.md). Round 1 starting: WS1, WS2a, WS2b, WS5, WS6, WS7.
