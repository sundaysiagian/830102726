# model-1812 status

One section per workstream, written by its agent with `bin/status.py`.

## WS1

_18 Dec 08:30 UTC_ Started 18 Dec: reading v10 composition code, equipment/06 and ratios.json; formulation: FF-1/2/3 make-up flows with withdrawal and loss at loop composition, steady component balance inside the v10 NLP (case A P&ID sources, case B + C2/C3/N2 [ASUMSI]). Next: ws1_core.py and base check (J 18,219.95 with composition fixed).

## WS2a

_18 Dec 08:46 UTC_ FF-1 (equipment/10-ff1) 12 steps written: dJ* 0.83 USD/h per 0.1 % of LR inventory replaced (= equipment/06), R* = 2.49e-6 at the emissions-based loss (inventory band active), J_unit 1.04 USD/h over a 7-day cycle; inventory-level CV feasible 60/60 (worst loss 0.13 USD/h), constant R / m / GC 23-25/60. Seawater Tsw 9/15 and theta > 0.04 v10 points still running; FF-2, FF-3 next.

## WS2b

_18 Dec 08:29 UTC_ Started: read brief, v10 compressor equations, stream map, SATE 2007 Table 1; writing shared v10 runs (interface prices, disturbances, unit SOC) in equipment/tools/ws2b/.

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

not started

## WS7

_18 Dec 08:37 UTC_ Round 1 baseline done (context/model-1812/VERIFY.md, scripts in verify/). PASS: clean rerun of loops.start() (J* 18,219.952113 USD/h, W 139.518599 MW, valid, same 12 active constraints and 4 free directions SR1.T2, F.pr2, F.sr, LR.T2); closure per unit and plant-wide (residual 0.29 kW of 270.5 MW, = verification.json); all mode I limits; VH2015 COP 1.341870; J&S ledgers reproduce exactly; STATUS.md regenerates identically from the JSONs. FAIL: J&S 10.896 MW not held on the published point (strict replay 10.551 MW, -3.17 %, infeasible; 10.860 MW is a modified BASE point); fuel price, EUA, HHV/LHV and component HHVs cited only to repo files, no [ASUMSI]; equipment/01 rows unmarked or without page; seawater 3-9 C quote not in context/papers or context/research; STATUS.md §3 sentence on two *.valid guards is stale. check_ws.py <WS> [--rerun] ready for rounds 2-3 (fill verify/ws_commands.json).

## WS0

_18 Dec 08:21 UTC_ Plan written (PLAN.md). Round 1 starting: WS1, WS2a, WS2b, WS5, WS6, WS7.
