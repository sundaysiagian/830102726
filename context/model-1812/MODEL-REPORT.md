# model-1812: plant model and emulator, state of 19 Dec 2026

Branch `model-1812`, merged into `work`. Base point for everything: v10 mode I, Peng-Robinson, regime optimum
(`model/v10/results/mode_I_released.json`): **J* 18,219.95 USD/h**, W 139.519 MW, 12 active constraints.
Plan and inventory: `PLAN.md`. Checks: `VERIFY.md`. Decisions for GOY: `DECISIONS-PENDING.md`.

## Done, with the independent check (WS7) per workstream

| WS | Result | Key numbers | Paths | WS7 |
|---|---|---|---|---|
| Base | v10 mode I reruns from a clean process; closure; benchmarks | J* reproduced to 0.0 USD/h; plant energy residual 0.29 kW of 270.5 MW; VH2015 COP 1.341870 (1.342); J&S ledgers reproduce, but no feasible replay of the published J&S point within 1 % (10.551 MW strict, infeasible) | `verify/` | PASS except J&S point (FAIL, known) |
| WS1 | FF-1/2/3 as single-valve make-up with withdrawal; compositions decision variables within ±0.1 | P&ID sources only: ΔJ = 0 (every make-up raises J: FF-3 +10.3, FF-1 +0.93, FF-2 +1.29 USD/h per 0.1 %). With C2/C3/N2 make-up [ASUMSI]: **18,056.70 (−163.25)** held, equal to equipment/06; continuous make-up steady state −31.3. SOC with composition free: 6 DOF, exact-local loss 0.87, best 6 single CVs 9.7 USD/h | `WS1.md`, `model/v10/ws1_*.py`, `results/ws1/` | PASS with notes |
| WS2a | FF-1/2/3 units, 12 steps | Cost per 0.1 % inventory 0.82 / 1.15 / 10.44 USD/h; optimum = replace the loss only; inventory-level CV 84/84 feasible | `equipment/10–12` | PASS with notes |
| WS2b | Compressors PR1, PR2, LR, SR1, SR2 + motors | Casing model = v10 within 0.03 kW; motors 57.2 / 33.0 / 53.6 MWe (Statoil 2002: 57/32/55); LR motor active (32.7 USD/h per MWe); best casing CVs SR1.T2, SR2.T2 (≤ 0.65 USD/h) | `equipment/13–17` | PASS with notes |
| WS2c | Seawater coolers pr-c1, pr-c2, lr-c, sr-ic, sr-ac | Optimum on the 15 °C seawater-outlet limit except pr-c2 (interior, 5,362 kg/s); pr.cond 218.3 USD/h per bar = 112.0 USD/h per K of pr-c2 outlet | `equipment/20–24` | PASS with notes |
| WS2d | SR expander, SR bypass, LR JT, lv1–lv4 | Valve flow prices smooth, no negative loss; expander in line −511.7 USD/h (design change); best CVs: superheat for SR bypass, LR JT, lv1; lv2/lv3 no valid single CV; expander SOC open | `equipment/25–31` | not yet verified |
| WS2e | 13 drums, separators, accumulator | 0 steady-state DOF each (J_unit = 0), feasible 5/5 cases, level/pressure loops with SIMC; SR receiver bubble point −156.6 °C vs Havtil −157 °C | `equipment/40–52` | PASS with notes (fix applied) |
| WS3 | Plant cost as a sum | Σ J_k = J* to 1e-11 USD/h (5 cases); coupling cost of separate loop optima +2.4 / +2.8 USD/h (seawater 3 / 9 °C), +112 (feed −5 %), separately infeasible at feed +5 %; price coordination converges to J* within 6e-4 USD/h; PR–LR and LR–SR not separable, PR–SR one-way | `WS3.md`, `results/ws3/` | PASS with notes |
| WS4 | SOC under noise and back-off together | Base structure 7/33 (benchmark), 26/33 (instrument). Recommended: T_LNG ≤ 0.4 K + margins on RPC-MP.UA, SCHX.dTN, lr.Pl (0.76 USD/h): **33/33 feasible, mean 140.1, worst 283.5 USD/h (1.56 % of J*)**; loss is almost all back-off (T_LNG 242 USD/h per K) | `WS4.md`, `results/ws4/` | PASS with notes |
| WS5 | Plant emulator for the Jetson | see below | `model/emulator/`, `WS5.md` | PASS with notes |
| WS6 | Open data items | Seawater 3/6/9 °C confirmed (J* 17,640.8 / 18,219.95 / 18,832.1 at Tsw 9/12/15); SR flow 457.9 t/h (design 463.6); 32 MW motor on LR, ratings shaft; C2/C3 from System 26, N2 from the ASU; System 27 stream = N2-free product; 5 search prompts | `WS6.md`, `SEARCH-PROMPTS.md` | PASS with notes |

## J* with composition free

- With the P&ID make-up sources only (FF-1/2/3): **J* unchanged, 18,219.95 USD/h**; the ratio controls hold the
  minimum make-up that replaces the loss.
- With C2/C3/N2 make-up [ASUMSI, D5]: **18,056.70 USD/h (−163.25, −0.90 %)** when the composition is moved and
  held; 18,188.69 (−31.3) when FF-1/2/3 run continuously alongside.

## Emulator accuracy and speed (Jetson Orin Nano Super as plant board)

- Numpy-only dynamic model (lumped holdups, segmented exchanger walls, PR-fitted tables, static valve and compressor
  maps, motor limits, composition as a state), `step(u, d, faults) -> y` at dt 0.1 s.
- Steady state: mode I T_LNG and Tng1–3 within 0.001 K, superheats within 0.26 K, pressures within 0.006 bar;
  over 11 v10 optima with fixed geometry T_LNG ≤ 0.18 K, cost ≤ 0.28 % (S01 TA ≤ 1 % on all, Ideal ≤ 0.1 % on 9/11).
- Speed here: 101–116× real time at dt 0.1 s. Expected on the Jetson 48–68× (Geekbench 6 single-core ratio,
  arithmetic, not measured): passes 10× (TA) and 20× (Ideal). Pi 3B 6–8×: fails 10×. GOY measures the real margin
  with `model/emulator/bench_jetson.sh`.
- Never failed in a 2 h soak (clipping, NaN restore, adaptive substeps, fallback model).
- Responses are 5–40× faster than the lumped lags of `dynamics.json` (D9).

## Open

- Warm-seawater references (Tsw 12.5 and 15 °C) to add to the emulator case set; the four v10 references flagged
  not valid to be marked (WS7 fixes for WS5).
- WS2d not yet verified; the expander SOC and SOC candidates for lv2/lv3 are open.
- Minor source fixes listed per workstream in `VERIFY.md` (pages for Jensen 2003, IOGP S-614, Coyle & Patel 2005,
  Verheyleweghen & Jäschke; pump efficiency as [ASUMSI]).
- Plant data still [ASUMSI]: compressor maps and ηs 0.82, exchanger UA, holdups, loop outlets and loss rate,
  pr-aux1/2 function, the 0.4 K T_LNG sensor.
- J&S published point: no feasible replay within 1 % (known since 15 Dec).

## Decisions for GOY

D1 seawater 3/6/9 °C; D2 Jetson as plant board; D5 C2/C3/N2 make-up sources; D8 T_LNG 0.4 K requirement;
D9 emulator time constants as S03 reference; D10 dt 0.1 s; D13 expander in line in the base case. Full list with
consequences: `DECISIONS-PENDING.md`.
