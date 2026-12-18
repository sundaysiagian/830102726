# model-1812: plan (18–19 Dec 2026)

Goal: a defensible, near-ideal plant model of Hammerfest System 25 that runs as the plant emulator on the bench,
with the per-unit 12-step SOC work completed. Branch `model-1812` (from `work`). Outputs: Markdown, code, JSON.
No PDFs, no slides. Moves the 3 Oct goal: composition free through FF-1/2/3 (WS1), per-unit steps (WS2), the
plant cost as a sum (WS3), SOC that holds under noise and back-off (WS4), the plant the SOC controller is tested on (WS5).

"Defensible" = every number sourced or [ASUMSI]; closure checks pass; benchmarks hold (J&S 10.896 MW basis,
VH2015 COP 1.342); an independent check (WS7) has passed it.

## 0. Common basis for every workstream

- Base point: `model/v10/results/mode_I_released.json` (J* 18,219.95 USD/h, W 139.519 MW, 12 active constraints,
  4 free directions). Every build starts from it (`loops.start()`, `composition_run.base_point()`), LESSONS 13–15.
  One rebuild takes about 8 s on this machine.
- Peng-Robinson only (`choose('PR')` before every build; LESSONS 11). SRK only to replay J&S 2006.
- Never overwrite `model/v10/results/mode_I*.json`, and never run `run_all.py`, `regime.derive`, `loops.rebase`
  or any other writer of existing results. New results go to `model/v10/results/<ws>/` or the unit folder.
- Stream basis: `equipment/00-plant-map/stream_map.json` (S01–S63, from v10 mode I) and `cards.json`. One stream
  table: each unit's inlet is its neighbour's outlet.
- Seawater is a disturbance. **Range: 3 / 6 / 9 °C** (thinkstep 2020, Hammerfest, p. 51: "Seawater (3-9°C) is
  used for cooling of the process"; nominal 6 °C is consistent with OGJ's intake at about 5 °C from 80 m). v10's
  `Tsw` = 12 °C is the refrigerant outlet of every seawater cooler, so the disturbance enters v10 as Tsw = 9 / 12 /
  15 °C (6 K cooler approach [ASUMSI], to be checked by WS6). B100 Tabel A4 used 4 / 7 / 11 °C; it is not sourced
  as a seawater range (11 °C is the J&S cooler outlet). Recorded in DECISIONS-PENDING D1.
- Composition bounds ±0.1 mole fraction around the base (CONTEXT §14.5).
- Units: model files are mol/s, bar a, °C (point) and Pa, K (streams); costs USD/h.
- Commit: `bash context/model-1812/bin/commit.sh "WSx: msg" <own paths>` (locks, commits as
  sundaysiagian <sundaisy742753@gmail.com>, pushes model-1812). Status: `python3 context/model-1812/bin/status.py WSx "..."`.
  Never `git checkout/reset/stash/rebase/pull` in the shared tree.
- Files not to touch: `hardware/`, `submissions/`, `context/b200-b300/`, `src/`, `site/`, `data/`, `build.py`.

## 1. Inventory of the P&ID positions (CONTEXT §7) against v10

Representation: **E** explicit v10 element with its own equations; **O** own model outside v10 (other basis);
**I** implicit in v10, with the assumption; **C** card only (equipment/00-plant-map, steps 1–3); **N** not modelled.
12-step status is before this plan. "WS" is the workstream that closes the gap.

| # | P&ID id | Unit | v10 | 12-step status | Gap | WS |
|---|---|---|---|---|---|---|
| 1 | feed-sw | Feed-gas seawater cooler | O (upstream; feed enters v10 at 12 °C) | full, equipment/01 (J&S basis) + v10 price page | own basis (J&S feed); outside the v10 boundary | none (kept as is) |
| 2 | pc-ng | NG precooler MP/LP | E (NGPC-MP, NGPC-LP) | full in PR loop (equipment/02, 07) | done at loop level | — |
| 3 | pc-ref | Refrigerant precooler MP/LP | E (RPC-MP, RPC-LP) | full in PR loop (02, 07) | done at loop level | — |
| 4–7 | td1–td4 | PR thermosiphon drums | I (merged with exchanger channels, D3) | card | no holdup, no level loop | WS2e |
| 8–11 | lv1–lv4 | PR level valves (JT) | I (two valves pr1, pr2; NG/ref split by duty) | generic doc 08 | per-position split, level loop | WS2d |
| 12 | pr-acc | PR accumulator | I (mass balance only) | card | holdup, level | WS2e |
| 13–14 | pr-aux1/2 | PR flash drums with side exchanger | N | open | function unknown | WS6, WS2e |
| 15 | pr-c1 | PR desuperheater/condenser 1 | I (one condenser, outlet at Tsw; pr.cond) | generic doc 06 | split into two positions, seawater side | WS2c |
| 16 | pr-c2 | PR condenser 2 | I (as 15) | generic | as 15 | WS2c |
| 17–18 | pr-sd-mp/lp | PR suction drums | N (no equations) | card | phase check, holdup | WS2e |
| 19 | pr-k1 | PR compressor LP casing | E (PR1, ηs 0.82 [ASUMSI]) | generic doc 07 | unit-level steps, map | WS2b |
| 20 | pr-k2 | PR compressor MP/HP casing + mix | E (PR.mix, PR2) | generic | as 19 | WS2b |
| 21 | lr-k | LR compressor | E (LR) | generic | as 19; LR motor is active | WS2b |
| 22 | lr-c | LR seawater cooler | I (outlet at Tsw) | generic | seawater side, duty | WS2c |
| 23 | lr-sd | LR suction drum | N | card | as 17 | WS2e |
| 24 | lchx | Liquefaction SWHE | E (LCHX) | full, equipment/04 + LR loop 09 | — | — |
| 25 | lr-drum | LR separator after JT | I (D6) | card | holdup | WS2e |
| 26 | lr-jt | LR JT valve | E (valve lr) | generic doc 08 | unit steps | WS2d |
| 27–28 | sr-k1/k2 | SR compressor stages | E (SR1, SR2) | generic | unit steps | WS2b |
| 29–30 | sr-ic/ac | SR inter/aftercooler | I (outlet at Tsw; SR.ic.cool) | generic | seawater side | WS2c |
| 31 | sr-sd | SR suction drum | N | card | as 17 | WS2e |
| 32 | schx | Subcooling SWHE | E (SCHX) | full, equipment/05 + SR loop 08 | — | — |
| 33 | sr-drum | SR separator (25-VD-114) | I (D6) | card | holdup | WS2e |
| 34 | sr-exp | SR liquid expander | O (tested separately, doc 09; integrated basis uses the bypass) | generic | expander vs bypass split in the plant | WS2d |
| 35 | sr-byp | SR JT bypass valve | E (valve sr) | generic | unit steps | WS2d |
| M1–M3 | pr-m, lr-m, sr-m | Motors | E (bounds, shaft rating / 0.97) | in loops | rating basis (WS6), unit cards | WS2b, WS6 |
| R1 | ff-1 | FF-1 NG → LR | N in optimisation (balance only, ratios.json) | equipment/06 (composition study) | single valve at its position, composition as DV | WS1, WS2a |
| R2 | ff-2 | FF-2 LNG → SR | N (as R1) | equipment/06 | as R1 | WS1, WS2a |
| R3 | ff-3 | FF-3 System 27 → PR | N (as R1) | equipment/06 | source content (WS6) | WS1, WS2a |
| — | lng-out | Boundary −155 °C | E (Tng4 bound) | — | — | — |
| — | gtg | Power island | I (η_GT 0.42 in J) | — | — | — |

Plant-level gaps: composition fixed in the plant optimum (WS1); J as a sum of subsystem costs not shown (WS3);
SOC feasible only 5/23 under both errors at benchmark level (WS4); no dynamic plant for the bench (WS5);
open data items (WS6).

Equipment folder numbering for WS2: (a) `10-ff1`, `11-ff2`, `12-ff3`; (b) `13-pr-k1`, `14-pr-k2`, `15-lr-k`,
`16-sr-k1`, `17-sr-k2` (motors inside: PR motor in 13/14, SR motor in 16/17, LR motor in 15); (c) `20-pr-c1`,
`21-pr-c2`, `22-lr-c`, `23-sr-ic`, `24-sr-ac`; (d) `25-sr-exp`, `26-sr-byp`, `27-lr-jt`, `28-lv1`, `29-lv2`,
`30-lv3`, `31-lv4`; (e) `40-td1` … `43-td4`, `44-pr-acc`, `45-pr-aux1`, `46-pr-aux2`, `47-pr-sd-mp`, `48-pr-sd-lp`,
`49-lr-sd`, `50-lr-drum`, `51-sr-sd`, `52-sr-drum`. Shared code for a group goes in `equipment/tools/ws2<g>/`.

## 2. Workstreams

| WS | Owner agent | Owns (writes only these) | Definition of done |
|---|---|---|---|
| WS1 ratio controls + composition in the plant optimum | agent "ws1" | `model/v10/ws1_*.py`, `model/v10/results/ws1/`, `context/model-1812/WS1.md` | FF-1/2/3 as single-valve make-up flows at their P&ID positions with loop withdrawal; compositions DVs within ±0.1; two cases (P&ID sources only; plus C2/C3 [ASUMSI]); J* fixed vs free, active sets, what each ratio control holds, SOC with composition free (CVs, H); compared with equipment/06 (−163.25 USD/h); WS7 pass |
| WS2a FF-1/2/3 units | agent "ws2a" | `equipment/10-ff1/`, `11-ff2/`, `12-ff3/`, `equipment/tools/ws2a/`, `context/model-1812/WS2a.md` | 12 steps each, README with the No/Quantity/Value/Status/Source table, results JSON, inputs = v10 mode I neighbours; WS7 pass |
| WS2b compressors + motors | agent "ws2b" | `equipment/13…17-*/`, `equipment/tools/ws2b/`, `WS2b.md` | as WS2a |
| WS2c seawater coolers | agent "ws2c" | `equipment/20…24-*/`, `equipment/tools/ws2c/`, `WS2c.md` | as WS2a, seawater range 3/6/9 °C |
| WS2d expander, bypass, JT, level valves | agent "ws2d" | `equipment/25…31-*/`, `equipment/tools/ws2d/`, `WS2d.md` | as WS2a |
| WS2e drums, separators, accumulator | agent "ws2e" | `equipment/40…52-*/`, `equipment/tools/ws2e/`, `WS2e.md` | 12 steps; units without DOF say so, step 12 = level/pressure loop; phase checks |
| WS3 superposition of costs | agent "ws3" | `model/v10/ws3_*.py`, `model/v10/results/ws3/`, `WS3.md` | Σ J_k = J*; J_sep − J* per subsystem; price-decomposed optimisation converges to J*; interface price table with separability verdict; WS7 pass |
| WS4 SOC with noise + back-off | agent "ws4" | `model/v10/ws4_*.py`, `model/v10/results/ws4/`, `WS4.md` | margins for crossed constraints or a better H/region structure; feasibility and loss at benchmark and instrument levels; no loosened constraints, no negative loss; WS7 pass |
| WS5 plant emulator | agent "ws5" | `model/emulator/`, `WS5.md` | `step(u,d,faults)->y` at fixed dt; steady state = v10 mode I and the case set within stated tolerances; step responses vs dynamics.json; ≥ 10× real time here; board margin from a cited CPU ratio; never fails; requirements, bench script, interface.md matching `hardware/desain.md` §6; WS7 pass |
| WS6 open data items | agent "ws6" | `context/model-1812/WS6.md`, `SEARCH-PROMPTS.md`, `model/v10/ws6_*.py`, `model/v10/results/ws6/` | SR flow, pr-aux1/2, motor basis, seawater range, C2/C3 and N2 sources, System 27 stream: each settled with a source or [ASUMSI] + sensitivity |
| WS7 independent verifier | fresh agent each round | `context/model-1812/VERIFY.md`, `context/model-1812/verify/` | per item pass/fail: clean rerun, closure, benchmarks, no negative loss, J* unchanged where it should be, sources |

Orchestrator: PLAN.md, DECISIONS-PENDING.md, MODEL-REPORT.md, the merge, CONTEXT §15 line.

## 3. Order

- Round 1 (6 agents): WS1, WS2a, WS5 (composition fixed first, composition states as inputs), WS6, WS7 (baseline:
  v10 reproduction, benchmarks, closure of the stored base), WS2b.
- Round 2 (≤ 6): WS2c, WS2d, WS2e, WS3, WS4, WS7 (round-1 outputs).
- Round 3: WS7 on round-2 outputs, fixes, WS5 with WS1's composition states.
- Finish before 19 Dec 08:00 WIB (01:00 UTC): MODEL-REPORT.md, `python3 tools/verify.py`, merge into `work`,
  fast-forward `main` only on `errors: 0`, CONTEXT §15 line.
