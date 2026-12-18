# model-1812: independent verification

Round 1 (18 Dec 2026): baseline of the v10 mode I base point, its benchmarks and its sources. Every later check
compares against the numbers in this file. Round 2 and 3 rows go under "Workstreams".

## How to rerun the checks

All commands from the repository root, one process at a time, `OMP_NUM_THREADS=1` (set by the scripts). They write
only under `context/model-1812/verify/out/`; no file in `model/v10/results/` or in a workstream's paths is changed
(`check_ws.py --rerun` copies a workstream's files first and puts the original bytes back).

| Script | Items | Time | Output |
|---|---|---|---|
| `python3 -I context/model-1812/verify/baseline.py` | 1, 2 (rerun part), 4 | 12 s | `out/baseline_modeI.json` |
| `python3 -I context/model-1812/verify/closure.py [stream_map.json]` | 2 | < 1 s | `out/closure_modeI.json` (needs `baseline_modeI.json` for the rerun comparison) |
| `python3 -I context/model-1812/verify/bench.py run` then `... bench.py compare` | 3 | 50 s | `out/v10_*.json`, `out/vh2015_orig/`, `out/bench_compare.json` |
| `python3 -I context/model-1812/verify/sources.py` | 5 | 1 s | `out/sources.json` |
| `python3 -I context/model-1812/verify/status_md.py` | 7 | 1 s | `out/status_md.json`, `out/status_regen/STATUS.md` |
| `python3 -I context/model-1812/verify/check_ws.py <WS> [--rerun] [--cmd "..." --out path ...]` | workstreams | per command | `out/<WS>/check.json` |
| `python3 -I context/model-1812/verify/ws3_resolve.py [case]` | WS3 re-solve (round 4) | 13 s | `out/WS3/resolve_<case>.json` |
| `python3 -I context/model-1812/verify/ws2d_resolve.py [var]` | WS2d price re-solve (round 5) | 13 s | `out/WS2d_r5/resolve.json` |

`check_ws.py <WS>` (WS1, WS2a … WS2e, WS3 … WS6, or `baseline`) runs on the paths PLAN.md §2 gives that workstream
(override with `--paths` and `--md`):

- (a) `--rerun`: each command listed for the workstream in `verify/ws_commands.json`
  (`{"WS1": [{"cmd": "...", "outputs": ["model/v10/results/ws1/x.json"], "timeout": 600, "rtol": 1e-6}]}`), or given
  with `--cmd`/`--out`, runs in a fresh shell; each output JSON is compared with its copy taken before the run
  (relative tolerance `--rtol` 1e-6, absolute `--atol` 1e-8; differences listed by JSON path; run-time keys
  `seconds`, `elapsed*`, `time_s`, `wall*`, `timestamp`, `tail`, `log`, `cpu_s` are skipped).
- (b) Markdown lines that hold a number and no source marker nearby ([ASUMSI], author-year, [n], p./hlm./Table,
  a `results/*.json` link). Heuristic, report only; never a FAIL by itself.
- (c) negative losses (key contains `loss`, value < −0.001 USD/h); base-optimum values (`J0`, `J_star`, `J_base`,
  `J_nominal`, `J_ref`, `J_fixed`) that differ from 18,219.95 USD/h by more than 0.01; every `J` below J* − 0.01,
  listed for review (legitimate only where the workstream adds degrees of freedom or moves a disturbance).
- (d) closure fields (`residual*`, `*_residual*`, `closure*`, `*imbalance*`, `violation`, `dW`, `dW_kW`,
  `W_diff_MW`, `mol_res*`, `energy_res*`) against energy 1e-3 MW, relative 1e-5, power 1 kW, violation 1e-6.
  Findings already explained in the repository are listed in `KNOWN` and reported, not failed.

Exit status 0 means no FAIL in (a), (c) or (d). `check_ws.py baseline` on `model/v10/results/*.json` passes
(64 files, 0 negative losses, 0 base-J mismatches, 1 known violation: `volume_case.json` mode I with hard suction-volume
limits at the iteration limit, stated in `model/v10/docs/plant.md`).

## Round 1: baseline

Tolerances: J 0.01 USD/h; W 1e-3 MW; bounds 1e-6 in model units (K, bar, MWe); molar and component closure 1e-6 of
the unit throughput; energy closure 1e-3 MW per unit and plant-wide (3.7e-6 of the 270.5 MW seawater duty); stream
states 1e-3 K and 1e-4 bar; flows 1e-5 relative; stored-ledger reruns 1e-6 relative.

| Item | Check | Result | Evidence |
|---|---|---|---|
| 1a | Clean rerun of `loops.start()` reproduces J*, W, valid | PASS | `baseline.py`: J = 18,219.952113 USD/h (ΔJ = 0.0), W = 139.518599 MW (ΔW = 3e-14), valid True, IPOPT `Solve_Succeeded` on the first try, max violation 3.0e-9, site power − model power 0.13 kW, PR at the condenser `L`, no phase mismatch; 7 s for the build and solve. A second fresh process (`check_ws.py baseline --cmd ... baseline.py`) writes an identical `baseline_modeI.json`. |
| 1b | Active set at the rerun = STATUS.md §3 = `mode_I_released.json` | PASS | 12 active, identical in all three: Tng4+, sr.Ph+, pr1.superheat−, pr2.superheat−, lr.superheat−, sr.superheat−, NGPC-MP.UA+, NGPC-LP.UA+, LCHX.UA+, SCHX.UA+, lr.motor+, pr.cond−. |
| 1c | Free directions at the rerun = STATUS.md §3 = `soc.json` | PASS | `control.Local` on the rerun: 4 free, independent set SR1.T2, F.pr2, F.sr, LR.T2. Reduced Hessian eigenvalues 2.4e-4, 5.8e-4, 0.224, 1.65 (USD/h in the scaled local coordinates): two directions are nearly flat, which makes the CV choice sensitive to noise there. |
| 2a | Molar and component closure per unit and junction, `stream_map.json` S01–S63 | PASS | `closure.py`: 36 units + 4 junctions + 2 zero-flow take-offs. Worst molar residual 1.3e-16, worst component residual 1.2e-9 (both relative to throughput, LR/SR separators). Make-up branches S05, S08 carry 0 mol/s; NG S02 → S10 closes exactly per component. pr-aux1/2 have no streams (not in v10, PLAN §1 rows 13–14). |
| 2b | Energy closure per unit | PASS | Worst residual 1.4e-4 MW (valve lv4, isenthalpic re-flash). Compressors: F·Δh − W ≤ 2.4e-5 MW (pr-k2). Thermosiphon drums td1–td4 close only when the exchanger section duty is booked to them (stream_map D3: drum and channel are one cold side). The plate-fin and wound exchangers (pc-ng, pc-ref, lchx, schx) close to 1e-13 MW by construction: the site replay sets the refrigerant flows from those balances, so they are not an independent test. |
| 2c | Plant-wide energy: ΣW + Q from NG = Q to seawater | PASS | Stored point: 139.5185 + 130.9467 − 270.4649 = +0.29 kW (1.1e-6 of Q_sw). Rerun (site replay of the rerun optimum, method of `audit.py`): residual 0.000291 MW, the same as `verification.json` mode_I `thermal_residual_MW` 0.000291. EO model W − site W = 0.13 kW; model vs site refrigerant flows within 2.7e-6 relative (F.pr2). Motor cards: shaft = ΣW exactly, MWe = shaft / 0.97 within 0.12 kW. The feed seawater cooler (12.74 MW) is upstream of the v10 boundary and outside this balance. |
| 2d | Stream table = clean rerun | PASS | 57 stream states of `stream_map.json` match the rerun's site replay (T within 1e-3 K, P within 1e-4 bar); loop flows equal to the last digit. `mode_I.json` (source of the stream table and of STATUS.md §3) and `mode_I_released.json` are the same point (J 18,219.952 in both). |
| 3a | Verheyleweghen (2015) COP 1.342, clean rerun | PASS | `bench.py`: economic case COP 1.341870 (thesis 1.342, Δ −1.3e-4), COP case 1.629043 (thesis 1.629); largest deviation of any reported quantity 0.050 (PTH2, COP case). The v10 copy (`model/v10/optim/vh2015`) and the original `optim/vh2015/run.py` give results identical to `results/vh2015.json` and `optim/vh2015/result.json`. The two copies differ only in the import line. |
| 3b | Jensen & Skogestad (2006) ledgers reproduce from a clean process | PASS | `study.continuation()` with every save redirected (50 s): `continuation`, `site_base`, `js_restore`, `js_active_test`, `vh2015` all equal to the stored files within 1e-6 (0 differences). |
| 3c | v10 holds the J&S 10.896 MW basis | FAIL | No replay of the published J&S point is both feasible and within 1 %. Strict replay of the published states (SRK, ηs 0.90): 10.551 MW (−3.17 %), LCHX temperature cross −2.23 K (site: SCHX −0.26 K too). Restoration with area limits: 10.796 MW (−0.92 %) but `accepted` False, site minimum approach −0.43 K. Published active set forced: 11.161 MW (+2.44 %), not accepted (second try 11.171 MW, phase check passes, > 1 %). The 10.860 MW (−0.33 %, minimum approach 0.93 K) is the site's own BASE point, which is not the published point: Tng3 −74.9 vs −77.05 °C, LR z (0.045/0.86/0.095 vs 0.0402/0.8296/0.1302), SR z (0.062/0.506/0.432 vs 0.0455/0.530/0.4245). STATUS.md §2 states these numbers correctly; PLAN's "benchmarks hold (J&S 10.896 MW basis)" holds only for the modified BASE point. |
| 4a | No bound violated at mode I | PASS | `m.max_violation()` 3.0e-9; no variable or constraint outside its bounds by more than 1e-7 (1,354 constraints, 787 variables). |
| 4b | Superheats ≥ 10 K | PASS | pr1 10.0000000004, pr2 10.0000000003, lr 10.0000000008, sr 9.99999999936 K (all active; sr 6.4e-10 K below, inside 1e-6). |
| 4c | T_LNG ≤ −155 °C | PASS | Tng4 = −154.99999999 °C (1.2e-8 K above the bound, inside IPOPT's bound relaxation 1e-10 × 118 K; inside 1e-6). |
| 4d | Motors within shaft rating / 0.97 | PASS | PR 57.204 ≤ 67.010 MWe (shaft 55.488 MW, margin 9.81 MWe); LR 32.98969072 vs 32.98969072 MWe (shaft 32.000000003 MW, active, 3e-9 over, inside 1e-6); SR 53.639 ≤ 67.010 MWe (margin 13.37 MWe). Ratings 65/32/65 MW at the shaft (`plant.RATING_AT_SHAFT`). |
| 4e | SR discharge ≤ 60 bar | PASS | sr.Ph = 60.0000000047 bar (active, 4.7e-9 over, inside 1e-6). |
| 4f | PR liquid at the condenser | PASS | pr.cond: Ph 23.978678 bar vs bubble limit 23.978678 bar (active, 2.4e-9 bar below, inside 1e-6); site flash of PR at 12 °C and Ph − 0.5 = 23.479 bar: phase L; replay `prLiq` = L. |
| 4g | Other plant limits | PASS | Smallest nodal approach 2.81 K (SCHX cold end) ≥ 2 K; UA slack ≤ 0 everywhere (RPC-MP −0.59, RPC-LP −1.03 MW/K free, the other four active); the six SR phase guards (sr.b3, LCHX.sr1–sr5) positive, smallest 1.19 K (LCHX.sr5). |
| 5a | v10 constants have a source or [ASUMSI] | FAIL | `sources.py`. The cost function that defines J* rests on four numbers whose only citation is another repository file and that carry no [ASUMSI]: fuel price 9 USD/MMBtu, EUA 86.69 EUR/t × 1.10 USD/EUR, HHV/LHV 1.109 (all `[35]` = `context/project.md`), and the component HHVs 890.6 / 1560.7 / 2219.2 kJ/mol (`[38]` = `src/thermo.js`, "inherited provenance is incomplete"). Their weight: +1 USD/MMBtu fuel = +1,296 USD/h; +1 EUR/t EUA = +75.6 USD/h; GT efficiency 0.40 (`context/project.md`) instead of 0.42 = +911 USD/h. Sourced: motor ratings (Siemens 2020, IEC 60034-1), CO2 factor 53.06 kg/MMBtu (EPA 2024 Table 1), GT 0.42 ([23], slide mirror), 2 K floor ([21] p.10), 10 K superheat and 0.5 bar drops (J&S 2006), feed and compositions (Jensen 2003 App. E). Marked [ASUMSI]: motor 0.97, ηs 0.82, UA ×1.08, product price 9, S27 = feed without N2, 6 K cooler approach. No constant in `plant.py` carries its citation in the code except the motor ratings; the citations live in `docs/plant.md` and `REPORT-handover.md`. Arithmetic: J* recomputed by hand from W with these constants = 18,219.9521 USD/h (matches). |
| 5b | `equipment/01` 12-step table: source or [ASUMSI] per row | FAIL | 26 rows. Seven rows are the team's own choices or have no source and are marked only "Belum", not [ASUMSI]: no. 5 (gas inlet 40 °C, "Tidak ada sumber"), 13, 14 (no heat loss, constant UA), 15 (8.6 K seawater rise), 17 (disturbance ranges), 25 (2.5 m/s), 26 (±0.5 K). Seven cite author-year without a page: no. 6 (Statoil 2001), 7 (OGJ 2007), 8 (Rian et al. 2006), 9 (Sharqawy et al. 2010), 18 (Coyle & Patel 2005), 22 (J&S 2006), 24 (IOGP S-614); no. 19 cites "Data Hammerfest" with no document. The unit's seawater basis (inlet 5 °C, cold case 4 °C, range 4–8 °C) differs from PLAN §0 (3 / 6 / 9 °C). |
| 6 | PLAN §0 seawater 3 / 6 / 9 °C: quoted source present in `context/papers/` or `context/research/` | FAIL | The quote "Seawater (3-9°C) is used for cooling of the process" (thinkstep, LNG study, p. 51) is in neither folder: no paper note, not in `context/papers/README.md`, no PDF in `papers/`. It appears only in secondary registers: `model/v10/REPORT-handover.md` [22] (URL to ceare.org, p. 51), `equipment/00-plant-map/cards.md` [TS20], `context/sources-gpt-v08/sources.md` (status "Partial"). The host is not reachable from this machine, so the quote was not checked against the document. `context/research/2026-12-16-hammerfest-assumptions.md` A9 gives intake 5 °C from 80 m (OGJ 2007) and no range; `equipment/01` uses 4–8 °C; B100 Tabel A4 uses 4 / 7 / 11 °C. The 6 K cooler approach that maps 3 / 6 / 9 °C to Tsw 9 / 12 / 15 °C is [ASUMSI] (`docs/plant.md`). |
| 7a | STATUS.md §1–§6 = the JSONs it is generated from | PASS | `status_md.py` reruns `status.py` main() with its output redirected: the regenerated page is identical to the committed `model/v10/STATUS.md` (0 differing lines). 36 numbers of §3–§5 and 8 structural items (active set, free directions, ledgers, negative losses) checked against the JSONs directly, including `mode_I_released.json` (J, W, eight pressures), which `status.py` does not read: all numbers match. No loss below −0.001 USD/h in `soc*.json` (three values of −3e-5 and −2e-5 USD/h at the nominal case, solver noise). |
| 7b | STATUS.md §3 sentences match the data | FAIL | §3 says "Two of them (`*.valid`) are node guards of the phase regime, not plant limits", but none of the 12 listed active constraints is a `*.valid` guard (rerun: all six guards slack, smallest 1.19 K). The sentence is fixed text in `status.py` l.66, written before the guard release (LESSONS 13) and not tied to the data. §2 also gives motor loads "against B07 ratings 65/32/65 MWe", while the bounds are 65/32/65 MW at the shaft (LESSONS 14). |

Summary: the base point itself is sound (items 1, 2, 4 and 7a pass with margins of 1e-6 or better). The failures
concern what the base is checked against and where its numbers come from: the J&S benchmark does not hold on the
published point (3c), the cost constants that set J* have no external source or [ASUMSI] mark (5a), the equipment/01
table and the seawater range are not sourced to the standard of LESSONS rule 6 (5b, 6), and two sentences of
STATUS.md do not describe the current data (7b).

## Workstreams

| WS | Scope (PLAN §2) | Result | Evidence |
|---|---|---|---|
| WS1 | ratio controls, composition in the plant optimum | PASS with notes (round 3) | below |
| WS2a | FF-1/2/3 units | PASS with notes (round 2) | below |
| WS2b | compressors and motors | PASS with notes (round 2) | below |
| WS2c | seawater coolers | not yet verified | |
| WS2d | expander, bypass, JT, level valves | not yet verified | |
| WS2e | drums, separators, accumulator | PASS with notes after one fix: stored drum outputs stale (round 3) | below |
| WS3 | superposition of costs | not yet verified | |
| WS4 | SOC with noise and back-off | not yet verified | |
| WS5 | plant emulator | PASS with notes; warm reference cases to add (round 3) | below |
| WS6 | open data items | PASS with notes (round 2) | below; warm-seawater conflict decided for WS6 |

For each row a later round runs `check_ws.py <WS> --rerun` with the commands from the workstream's final answer in
`verify/ws_commands.json`, compares its J* with 18,219.952113 USD/h wherever composition and disturbances are at the
base, and checks its write-up against items 5 and 6.

### Round 2 (18 Dec 2026)

Reruns through `check_ws.py <WS> --rerun` with `verify/ws_commands.json` (outputs compared with the bytes stored before
the run and put back afterwards); logs `verify/out/rerun_<WS>.txt`, `verify/out/<WS>/check.json`. Number sample (item 5):
at least 20 numbers per workstream read in context in the write-up and the unit READMEs; "computed" means the number is
a model result in a named results file.

#### WS2a · FF-1/2/3 units (`equipment/10-ff1`, `11-ff2`, `12-ff3`, `equipment/tools/ws2a/`)

| Item | Check | Result | Evidence |
|---|---|---|---|
| 1 | Three `code/run.py` from a clean process reproduce the stored results | PASS | 9.3 / 8.7 / 10.5 s; `steps.json`, `README.md` and `fig_steps.png` byte-identical for all three units (`out/rerun_WS2a.txt`). |
| 2 | Closure fields in the unit results | PASS | 47 closure fields in 7 JSON files, 0 outside tolerance (`out/WS2a/check.json`). WS2a writes no plant state of its own; its v10 points are `good` by the site-flash check. |
| 3 | Base unchanged | PASS | 0 base-J mismatches. The 9 J below J* are seawater 3 °C points (Tsw 9): `v10_seawater_fill.json` base 17,640.772219 USD/h = WS6 `sens.json` tsw9 17,640.772219 (ΔJ 5e-9). |
| 4 | No negative loss, no broken constraint | PASS | 0 negative losses. R* on the inventory bound (or 0) in all 84 cases per unit, grid agrees. The rate-limited leak test leaves the ±0.5 % band (dip 1.3–7.5 %); it is stated as a finding (selector priority), not hidden. |
| 5a | Claim: cost per 0.1 % 0.82 / 1.15 / 10.44 vs equipment/06 0.83 / 1.15 / 10.34 | PASS with note | The quoted 0.821 / 10.443 are the quadratic fit at θ = 0.001, not the v10 point: the v10 point at θ = 0.001 is 10.343 (= equipment/06 exactly; `12-ff3/README.md` Step 7 table, fit error +0.100 USD/h, +1 %). The WS2a.md table labels the fit value "dJ*". |
| 5b | Claim: optimum on the inventory bound | PASS | `steps.json` all three units; IPOPT 5 starts and 4,001 + 2,001-point grids agree within 1e-11 USD/h. |
| 5c | Numbers have a source or [ASUMSI] (22 sampled) | PASS with note | 20 of 22 sourced, [ASUMSI] or computed (Equinor Årsrapport 2024 p. 7 21.4 kg/h; Havtil 2024 p. 27 9,278 kg; IEC 60534-2-1; T_c 7 d, ±0.5 % band, 1 % availability, 0.005 /h, 1 kg/s valve, rangeability 50, FF-3 −155 °C / 10 bar all [ASUMSI]). Unsourced: measurement errors flow 1 %, GC 0.001 mol/mol, level 1 % of span (WS2a.md l. 33, README Step 12), no [ASUMSI]. |
| 6 | Decisions | PASS with note | All stated with the alternative. "Make-up direction restricted to the loop support" (N2 of FF-1, C3 of FF-2 dropped) lowers the cost per 0.1 % by 12 % against WS1 (0.82 / 1.15 vs 0.93 / 1.29 with the components entering); the qualitative result (R* = loss make-up) holds either way, but the J_unit values are optimistic and the WS1 figure is the physical one. The FF-2 tangent continuation beyond θ 0.03 (up to 24 % low) is disclosed. |

**WS2a verdict: PASS with notes.** Fix: (i) in WS2a.md and the three READMEs label 0.821 / 1.153 / 10.443 as the fit slope
and give the v10 value (10.343 for FF-3) next to it; (ii) mark the Step-12 measurement errors [ASUMSI] or source them;
(iii) state next to the J_unit table that WS1's full-component slopes (0.93 / 1.29) are 12 % higher.

#### WS2b · compressor casings and motors (`equipment/13-pr-k1` … `17-sr-k2`, `equipment/tools/ws2b/`)

| Item | Check | Result | Evidence |
|---|---|---|---|
| 1a | Five `code/run.py` and `summary.py` from a clean process | PASS | 4–6 s each; `steps.json`, `README.md`, `fig_step9.png` byte-identical for all five (`out/rerun_WS2b.txt`). |
| 1b | Three plant points re-solved without `v10runs.py` (`verify/ws2b_spot.py`, from `mode_I_released.json`) | PASS | ηₛ 0.90: J 16,492.853723, W 126.293408 MW, ΔJ vs `eta.json` 0.0; pr.Pm held at +0.25 bar: ΔJ 3.5e-9; feed +10 %: J 20,833.408297, ΔJ 2.9e-11; all valid (`out/ws2b_spot.json`). |
| 2 | Casing closure and casing model = v10 | PASS | Step 3 W(model) − W(v10): −0.007 / −0.025 / −0.007 / −0.006 / +0.006 kW, T₂ within 4.4e-5 K (claim < 0.03 kW holds); stream-map energy closure ≤ 0.05 kW per casing. The 20 `closure_fail` flags of `check.json` are `step4/suction/*/dW_kW`, the power response to suction T ± 5 K and P ± 0.2 bar (a sensitivity, not a residual): heuristic false positive. |
| 3 | Base unchanged | PASS | 0 base-J mismatches; motors at the base PR 15.085 + 42.120 = 57.20, LR 32.99, SR 41.797 + 11.842 = 53.64 MWe = round-1 item 4d. The 306 J below J* are seawater 3 °C, feed −10 %, ηₛ 0.90 points and the SOC rows listed next. |
| 4 | No negative loss, no broken constraint | PASS with note | 14 negative losses, all in `runs/soc_SR1_SR2.json` / `socfix_SR1_SR2.json`, SR2 `sr.Ph` held at 60 bar + 1 bar noise (−0.9 … −33.6 USD/h): held value above the 60 bar limit, i.e. a broken constraint. Decision 12 excludes them and the READMEs report the back-off instead (7.6 / 143.0 USD/h); none reaches `steps.json`. The raw rows still carry `valid: true`. |
| 5a | Claims: motors 57.2 / 33.0 / 53.6 MWe; ηₛ 153.9 / 139.5 / 126.3 MW | PASS | `steps.json` step 3 `eta_plant`: 153.848 / 139.519 / 126.293 MW, same 12-constraint active set; ηₛ 0.90 reproduced by re-solving (1b). |
| 5b | Numbers have a source or [ASUMSI] (23 sampled) | PASS with note | 21 of 23 sourced, [ASUMSI] or computed (Bernocchi et al. 2007 Table 1 heads, flows, ratings, speeds; Statoil 2002 Table 2.1; OGJ 2007 127 MW; Jensen 2003 ηₛ 0.75; map, T₂ ≤ 150 °C, noise, volumes, delays [ASUMSI]). Unsourced: η_motor 0.97 and CE 130.59 USD/h per MW (inherited from v10, round-1 item 5a), stated without a source or [ASUMSI] in WS2b.md and the READMEs. |
| 6 | Decisions | PASS with note | Decision 12 (drop points with Tng4 off its bound as poor local solutions) is a filter on results; justified for a plant where Tng4 is active at every optimum, but the count of dropped points per CV should be in the README so the worst-case loss can be judged. Decision 13's threshold (3× mirror + 5 USD/h) is arbitrary but only keeps the lower of two valid objectives. |

**WS2b verdict: PASS with notes.** Fix: (i) flag the SR2 `sr.Ph` rows held above 60 bar as outside bounds in the run files
(not `valid: true`); (ii) give η_motor 0.97 and the cost constants a source or [ASUMSI] (round-1 5a); (iii) list the
number of points dropped by Decision 12 per CV.

#### WS6 · open data items (`WS6.md`, `SEARCH-PROMPTS.md`, `model/v10/ws6_*.py`, `model/v10/results/ws6/`)

| Item | Check | Result | Evidence |
|---|---|---|---|
| 1 | `ws6_sens.py`, `ws6_srscan.py`, `ws6_praux.py` from a clean process | PASS | 166 / 178 / 8 s; `sens.json`, `srscan.json`, `praux.json` equal to the stored files within 1e-6 (0 differences; `out/rerun_WS6.txt`). |
| 2 | Plant closure of the warm point | PASS | Independent solve of Tsw 15 (`verify/warm.py`, below): valid, site power − model power +0.006 kW, max violation 3.0e-9, PR liquid at the condenser. |
| 3 | Base unchanged; claims J* at Tsw 9 / 12 / 15 | PASS | `sens.json`: 17,640.772 / 18,219.952 (base, ΔJ 0) / 18,832.059 USD/h, 12 active constraints each; Tsw 15 reproduced to 1e-9 by `warm.py`. Tsw 9 and 17 (and 10) are `valid: false`, `accepted: true`: PR condenser outlet exactly at its bubble point (site flash `2P`), accepted by `loops.good`; stated in WS6.md §4. |
| 4 | No negative loss, no broken constraint | PASS | 0 negative losses. J below J*: Tsw 9 / 10 (disturbance) and three make-up directions (PR C3 −1.09, LR C3 −0.80, LR C2 −0.19 USD/h): legitimate, composition moved. |
| 5a | Arithmetic spot checks | PASS | pr-aux: 707.2 × 2.728 + 375.5 × (2.686 + 2.728) = 3.96 MW, × 130.6 = 517 USD/h; 131.88 t/h / 1,082.7 mol/s = 33.8 g/mol = PR molar mass; PR motor 57.20 + 3.96/0.97 = 61.28 MWe; SR 6,110.3 mol/s × 20.82 g/mol = 457.9 t/h. |
| 5b | Numbers have a source or [ASUMSI] (25 sampled) | PASS with note | 25 of 25 sourced (Jensen 2003 Table E.5 and p. 7, p. 10; Bernocchi et al. 2007 Table 1; IEC 60034-1 cl. 5.5.3; Havtil 2020 p. 13, 2024 p. 9; Bellona 2020 p. 18; Rian et al. 2006 p. 4; OED p. 31; Linde brochure p. 12; Siemens 2020), [ASUMSI] (6 K approach, make-up tie-ins, System 27 state) or computed. The thinkstep 2017 p. 51 quote is still not checked against the document (round-1 item 6 stays FAIL; WS6 says so). |
| 6 | Decisions | PASS with note | All justified with the alternative stated. The System 27 state (about −160 °C liquid, [ASUMSI]) differs from WS2a's FF-3 state (−155 °C, 10 bar, [ASUMSI]); one value should be used by both. |
| 7 | `SEARCH-PROMPTS.md` meets the brief | PASS with note | Five prompts P1–P5, each self-contained: STEP 0 reads LESSONS.md, CONTEXT.md and the source notes first (summary given when the repository is not reachable); "independent … a contradiction or a NOT FOUND is as useful"; four search rounds with different techniques (English, Norwegian, data portals, academic/citation chasing); first line = model name, version, date, browsing; output one LaTeX file in one code block with fixed packages. Private content: none beyond the repository name and two paraphrased supervisor statements needed for P3 (System 27 = nitrogen removal; three make-up lines); no names, e-mails, feedback files or restricted drawings. Note: the header names GPT and Gemini, which conflicts with the brief's rule that documents mention no AI; keep the file out of supervisor-facing material. Save path `research/model-1812/` should read `context/research/model-1812/`. |

**WS6 verdict: PASS with notes.** Fix: (i) one System 27 stream state shared with WS2a; (ii) the save path in
SEARCH-PROMPTS.md; (iii) thinkstep quote still to be checked in the document (P1).

#### Conflict: warm seawater (WS5 "no feasible v10 point above 6 °C" against WS6 "Tsw 15 solves")

`python3 -I context/model-1812/verify/warm.py` (`out/warm.json`): v10 from mode I via `composition.solve_at` with the
stored regime (the call `model/emulator/v10_cases.py` makes), start rule off (mode I seed) or on (PR discharge raised to
`plant.pr_limit` + 0.02 bar, `ws6_sens.py`), geometry free (plain v10) or fixed (RPC-MP, RPC-LP at their mode-I UA, the
emulator geometry).

| Tsw (°C) | Feed | Geometry | Start rule off | Start rule on: J (USD/h), check |
|---|---|---|---|---|
| 12.5 | 0 | free | Maximum_Iterations_Exceeded | 18,319.583, valid, dW −0.02 kW, 12 active |
| 12.5 | 0 | fixed | Infeasible_Problem_Detected | 18,319.586, valid, dW +0.20 kW, 12 active |
| 15 | 0 | free | Infeasible_Problem_Detected | 18,832.059 (= WS6), valid, dW +0.006 kW, 12 active |
| 15 | 0 | fixed | Infeasible_Problem_Detected | 18,832.726, valid, dW −0.003 kW, 12 active |
| 15 | −5 % | fixed | Infeasible_Problem_Detected | 17,620.853, valid, dW −0.09 kW, 12 active |

Every start-rule solve: max violation ≤ 3.0e-9, PR liquid at the condenser, PR motor 61.4–61.6 MWe (limit 67.01), same
12-constraint active set as mode I. **WS6 is right.** The mode-I start lies below the warm case's PR condensing limit
(23.98 against 24.24 / 25.55 bar), and IPOPT reports infeasibility from there; the plant is feasible. WS5's reasoning
"12 active constraints for 12 MVs, so warmer water leaves no feasible point" does not hold: the vertex moves with the
disturbance. **WS5's reference set should add the warm cases** (Tsw 15 fixed geometry 18,832.73; Tsw 15 with feed −5 %
17,620.85; Tsw 12.5), solved with the start rule, and WS5.md §2.2 and §3 should drop the infeasibility statement.

### Round 3 (18 Dec 2026)

Reruns as in round 2. `verify/rerun_subset.py` reruns chosen entries of `verify/ws_commands.json` one at a time
through `check_ws.rerun` (stored bytes copied to `out/<WS>_<tag>/ref/` first and put back after each command);
`git status` of every rerun path is clean afterwards. `model/v10/results/ws1/multistart_Bhold.json` (overwritten by an
interrupted round-2 rerun and restored) is byte-identical to git HEAD (d08be00) and to the round-2 reference copy.

#### WS1 · ratio controls and composition in the plant optimum (`WS1.md`, `model/v10/ws1_*.py`, `results/ws1/`)

| Item | Check | Result | Evidence |
|---|---|---|---|
| 1a | `opt A`, `opt Bhold`, `opt B` from a clean process | PASS | round-2 logs `out/WS1/rerun_0..2.log`: ΔJ vs v10 +0.112108 / −163.253227 / −30.673127 USD/h = stored `dJ_vs_v10` within 1e-9; `opt B` ends at the from-base point 18,189.28 as WS1.md says. |
| 1b | `states`, `ws1_soc.py Bhold`, `seawater Bhold` | PASS | 2 / 67 / 427 s, 0 differences each in `composition_states.json`, `soc_Bhold.json`, `seawater_Bhold.json` (`out/WS1/rerun_subset_r3.json`). |
| 1c | Multistart (B hold) without the 20-min rerun: two starts re-solved independently (`verify/ws1_ms2.py`) | PASS | `e06 SR` and `random 2` (seed 1812 regenerated): valid, J 18,056.698887 both, ΔJ vs stored 0.0, composition identical, dW +0.011 kW (`out/WS1/ms2.json`). Grid files not rerun; stored `grid_Bhold` + `gridfine_Bhold`: 29 of 49 valid, smallest rise +0.007 USD/h = WS1.md. |
| 2 | Make-up component balance x_k = Σ w_kj z_j (`verify/ws1_closure.py`) | PASS | 15 optima (3 `opt_*`, 12 multistart): residual ≤ 2.8e-16, Σw − 1 ≤ 2.2e-16, min w 9.3e-10 ≥ 0, Σz − 1 ≤ 2.2e-16 (`out/WS1/closure.json`). |
| 3 | ±0.1 composition box | PASS | Box excess 0 in all 15 optima; seawater rows: hold 0.089, free 0.036 (Tsw 9) and 0.100 (Tsw 15, on the bound, as stated). |
| 4 | No negative loss; base unchanged | PASS | 0 negative losses. One base-J flag: `sectionsA.json` `J_fixed` 18,220.064 = the guarded fixed point (D5, +0.11 USD/h), explained. J below J*: composition free or disturbance, legitimate. All seawater/feed losses ≥ 0 (10.84, 5.00, 9.64; feed +3 % no valid held point, continuation 1.17 / 2.90 / 5.10). |
| 5 | Numbers have a source or [ASUMSI] (22 sampled) | PASS with note | 17 of 22 sourced, [ASUMSI] or computed (Alstad, Skogestad & Hori 2009 JPC 19(1) 138–148; M, loss, R_move, analyser and ratio noise, case-B sources [ASUMSI]; ΔJ, slopes, vent states computed). Unsourced: feed composition "Jensen 2003" without page/table; FF-3 composition cited only to `basis.S27`; "Verheyleweghen & Jäschke" without year/page; the SOC disturbance magnitudes (feed ±3 %, Tin ±2 K, N2 ±0.002) cited only to `control.Local`. |
| 6 | Decisions | PASS with note | D1–D9 each with the alternative. The B-steady figure appears as −31.26/−31.3 (best multistart, §2.1) and −30.7 (from-base point, §2.5, D3); one value with its start should be named in both places. |

**WS1 verdict: PASS with notes.** Fix: (i) Jensen 2003 table/page for the feed composition and a published source (or
[ASUMSI]) for the System 27 composition; (ii) year and page for Verheyleweghen & Jäschke and for the disturbance
magnitudes; (iii) one B-steady number (−31.26 best point; −30.67 from the base) used consistently in §2.1, §2.5 and D3.

#### WS2e · drums, separators, accumulator (`equipment/40-td1` … `52-sr-drum`, `equipment/tools/ws2e/`)

| Item | Check | Result | Evidence |
|---|---|---|---|
| 1a | `cases.py` from a clean process | PASS | 147 s; `runs/cases.json` equal within 1e-6 (`out/rerun_WS2e.txt`). |
| 1b | `drum.py` (13 folders) | FAIL (stale outputs) | 6 s; 10 of 13 `steps.json` equal, but `44-pr-acc`, `50-lr-drum`, `52-sr-drum` differ in `dof.mv` and `dof.holdup_without_ss_effect` (stored 1, code 0: the floating drums have no valve of their own), and 7 READMEs (44, 47–52) differ in text (suction-drum pressure gain sentence, vessel height, J_unit paragraph). The committed results predate the last change to `drum.py`/`readme.py` (f8c093a). `ss_dof` = 0 in both. |
| 2 | Closure of every case (mass, component, energy, incl. separator reading (a)) (`verify/ws2e_check.py`) | PASS with note | Max 9.8e-7 kg/s (td3), 7.0e-5 mol/s (td3, on 8,440 mol/s), 7.9e-8 MW (sr-drum). WS2e.md states "mass ≤ 4e-8 kg/s, energy ≤ 7e-8 MW": true for the nominal separators, not over all seven cases (`out/WS2e/ws2e_check.json`). |
| 3 | Phase and feasibility checks | PASS | 5/5 cases feasible in every unit; suction drums dry with superheat 10.000 K in every case; head subcooling ≥ 0.153 K (pr-acc, 2 m static head) > 0; lr-drum and sr-drum two-phase at entry. |
| 4 | J of the re-solved cases vs stored case results | PASS | ΔJ < 1e-6 USD/h except feed −10 % +0.149 USD/h (stated in WS2e.md); 0 negative losses, 0 base-J mismatches; J below J*: Tsw 9 and feed −5 % (disturbances). |
| 5 | Closing tables and sources (20 sampled) | PASS with note | 13–20 rows per README, statuses Confirmed / Partial / Not yet ([ASUMSI]). Sources checked in context: Havtil 2024 p. 9–10 (25-VD-114, 3.1 barg); US 6,253,574 B1 col. 4–5; Jensen & Skogestad 2009 IECR 48, 6652–6659; Skogestad 2003 JPC 13, 291–309; Skogestad 2006 IECR 45, 7817–7822. Seawater cited as "thinkstep (2020) p. 51": WS6 established the report year 2017. |
| 6 | Decisions | PASS | Each with the alternative (WS2e.md, Decisions). |

**WS2e verdict: PASS with notes, after one fix.** Fix: (i) rerun `python3 -I equipment/tools/ws2e/drum.py` and commit
the 13 `steps.json` and READMEs so that the stored files match the code; (ii) state the closure bounds over all cases
(9.8e-7 kg/s, 7.9e-8 MW) or say "nominal"; (iii) thinkstep 2017, not 2020, in the closing tables.

#### WS5 · plant emulator (`model/emulator/`, `WS5.md`)

Load during the reruns (1-min average, 4 vCPU shared with other jobs): 5.9–7.1 (`out/WS5/load_r3.log`, bench header
`load_before` 5.96).

| Item | Check | Result | Evidence |
|---|---|---|---|
| 1 | `compare.py`, `steps.py`, `bench_jetson.sh 5 60`, `pytest`, `soak.py` from a clean process | PASS | 287 / 37 / 31 / 21 / 63 s. `compare.json` and `steps.json`: every difference is a wall-clock field (`cases[i].s`, `run_s`); bench files differ only in timings and load. 12 tests pass. Soak: 2 h simulated in 62.9 s, 0 non-finite outputs, 0 NaN restores, 0 fallback steps (inputs clipped 30,000, states clipped 9,561 times: the open-loop excursions to the clip limits) (`out/rerun_WS5.txt`, `out/WS5/rerun_*.log`). |
| 2a | Claim: mode I within 0.001 K / 0.006 bar | PASS with note | `compare.json` mode I: T_LNG −0.0011 K (WS5.md prints +0.000), Tng1–3 ≤ 0.0007 K, pressures ≤ 0.0058 bar. The bound covers T_LNG, Tng and pressures only: superheats are within 0.26 K (sh2), PR1.T2 0.26 K, PR.Tmix 0.16 K, as §2.1 lists. |
| 2b | Claim: case-set cost error ≤ 0.28 % (fixed geometry) | PASS with note | 11 cases, max 45.4 USD/h = 0.280 % (feed −10 %), rms 20.6. 4 of the 11 v10 references (Tsw 10.5, Tsw 9, Tsw 9 with feed ±10 %) carry `v10_valid: false` (the PR-condenser flag known from WS6 Tsw 9); the table should say so. |
| 2c | Claim: 101–116× real time at dt 0.1 s | PASS | Rerun at load 6: dt 0.1 s, substep 0.05 s, step 0.91 ms, RTF median 110.3 (best 115.2); substep 0.1 s 192.9; dt 0.01 s 19.3 (20× fails, as stated). |
| 2d | Claim: Jetson 48–68× from Geekbench ratios | PASS with note | Arithmetic holds: (1,407–1,625)/(778–808) = 1.74–2.09; 101/2.09 = 48, 116/1.74 = 67. It is an estimate from cited single-core scores ([ASUMSI] stated), not a measurement; the Geekbench entries were not reopened here. `bench_jetson.sh` measures on the board. |
| 2e | Claim: S03 fails against `dynamics.json`, explained | PASS | `steps.json`: sh1 t63 2.7 s vs τ 19.1 s (tau_ratio 0.16), same pattern for sh2–sh4, tc1; §2.3 explains it (distributed walls vs one lumped lag) and names the decision needed (reference τ from the emulator). |
| 3 | `step(u, d, faults)` contract | PASS | `emu.py:640` `step(self, u=None, d=None, faults=None)` returns measured y; partial dicts hold; faults bias / noise / freeze / cut / stuck as `interface.md`; `test_signals_listed_in_interface_exist` and `test_faults` pass. |
| 4 | `interface.md` against `hardware/desain.md` §6 | PASS with note | AI1–AI4 (T_LNG, sh4, pr.Ph, motor.lr) and their ranges (−165…−145 °C, 0…30 K, 15…30 bar, 0…40 MW; `data/calibration.json`), AO1 W_SR1, AO2 FF-1 and the 27-float D1 match. Differences for the board owner: D2 13 floats + 1 free (desain 14); desain cites D1 as "17 + 14 = 31 signals" for 27 floats; desain §5 model step 10 ms against dt 0.1 s; F1 "putus RS-485" is an I/O-layer fault, not an emulator input. |
| 5 | Warm seawater | FAIL (round-2 adjudication) | §2.2 and §3 still say no feasible v10 point above 6 °C; `verify/warm.py` solves Tsw 15 (fixed geometry 18,832.73; feed −5 % 17,620.85) and Tsw 12.5 with the WS6 start rule. |
| 6 | Base, losses, sources, Decisions | PASS with note | 0 negative losses, 0 base-J mismatches, 37 closure fields within tolerance. Sources: Peng & Robinson 1976, Skogestad 2003, Geekbench entries with URL; buffer volume, split gain, cooler lag [ASUMSI]. Decisions each with the alternative. |

**WS5 verdict: PASS with notes.** Fix: (i) the reference set adds the warm cases solved with the WS6 start rule
(at least Tsw 15 °C = seawater 9 °C with fixed geometry, 18,832.73 USD/h; also Tsw 15 with feed −5 % and Tsw 12.5),
and §2.2 / §3 drop the infeasibility statement; (ii) mark the four `v10_valid: false` references in the case-set
table; (iii) state the mode-I bound per signal group (T_LNG/Tng ≤ 0.0011 K, pressures ≤ 0.006 bar, superheats ≤ 0.26 K).
The bench's speed claim and the step contract stand.

### Round 4 (18 Dec 2026)

Reruns one at a time from a clean process. WS2c: the five unit folders were copied first and
put back after the reruns (copy byte-identical to git HEAD, then deleted). WS3: `verify/ws3_resolve.py` re-solves one case and writes only `out/WS3/`. WS4: one
variant through `check_ws.py --rerun` (stored bytes put back). `git status` of `equipment/20-*` … `24-*` and
`model/v10/` is clean afterwards (the modified `equipment/25-*` … `31-*` and `tools/ws2d/` belong to WS2d, untouched).

#### WS2c · seawater coolers (`equipment/20-pr-c1` … `24-sr-ac`, `equipment/tools/ws2c/`, `WS2c.md`)

| Item | Check | Result | Evidence |
|---|---|---|---|
| 1a | `steps.py lr-c` from a clean process | PASS with note | 9 s; six cases give the stored m, T_out, T_so, J (lr-c nominal 548.2 kg/s, 12.168 °C, 53.298 USD/h). `steps.json` differs only by a new key `opt_rated.Tout2: null` in all six cases: the committed file predates the last `steps.py` (a68520d). Numbers equal within 1e-6 (`out/WS2c_r4/steps_lrc.log`). |
| 1b | `steps.py pr-c2 pr-c1 sr-ic sr-ac` | PASS with note | 41 s; pr-c1 and pr-c2 `steps.json` identical; sr-ic and sr-ac only the same `Tout2: null` key. Figures unchanged (`out/WS2c_r4/steps_rest.log`). |
| 1c | `readme.py` | PASS | 0.03 s; the five READMEs byte-identical. |
| 1d | Run logs | PASS with note | `runs/steps_pr.log` matches the rerun (pr-c1 nominal J 602.568). `runs/steps.log` is an older run that ends in a traceback at pr-c1 sw9 (`min() iterable argument is empty`) and prints pr-c1 nominal J 604.327: stale. |
| 2 | pr.cond price arithmetic | PASS with note | 218.3 × 0.513 = 111.99 → 112.0; 112.0 / 169.76 = 66 %; 169.76 − 112.0 = 57.8; 0.3 K × 169.76 = 50.9 ≈ 51. Inputs: `price_nominal.json` `state.s_cond` 0.51266 bar/K, `base.price.pr-c2` 169.760; 218.26 USD/h/bar in `equipment/14-pr-k2` (step 7, no. 21) = WS4 R0 `pr.cond` shadow price 218.28. Unrounded 218.26 × 0.51266 = 111.9 (remainder 57.9); `readme.py` hard-codes 218.3 and 0.513 (line 51) instead of reading them. |
| 3 | Internal sums | PASS | Four slopes 169.76 + 10.72 + 7.46 + 10.40 = 198.34; PR split 48.8 / 210.9 = 23 %, Jensen Table E.5 44.4 / 217.5 = 20 %, 20 % split moves 6.6 MW; pr-c2 margin to 15 °C 1.42 K; v10 T_out 12 − 11.835 = 0.165 K; table rows = rerun values. |
| 4 | No negative loss; base | PASS | `check_ws.py WS2c`: 0 negative losses, 0 base-J mismatches; J below J* only in the price finite differences (cooler outlet moved, legitimate). |
| 5 | Sources, 15 numbers | PASS with notes | Sourced: 15 °C (SFT 2004 cond. 3.4), 8 K rise (Ministry IA p. 31, also [ASUMSI]), 3–9 °C / 6 °C (thinkstep 2017 p. 51; Jensen 2003 Table E.5), SW1/SW2 44.4 / 173.1 MW (Table E.5), cp 3,995 (Sharqawy 2010), 130.59 USD/h per MW (v10 `plant.costs`), τ 90 s / θ 6 s, 0.25 bar split, fouling −10 % ([ASUMSI]), 218.26 / 0.513 (computed, files above). Weak: tube velocity 1.5–4.9 m/s "IOGP S-614" without clause/table; 55 m head "Coyle & Patel (2005)" without page; noise T 1 K / flow 1 % "Verheyleweghen & Jäschke" without year/page; pump efficiency 0.75 "from Hammerfest 43,000 m³/h with five 2.7 MW pumps" does not follow: 43,000 m³/h × 55 m is 6.6 MW hydraulic = 0.49 of the 13.5 MW installed rating. |
| 6 | Decisions | PASS | Six, each with the alternative. |

**WS2c verdict: PASS with notes.** Fix: (i) rerun `steps.py lr-c sr-ic sr-ac` and commit the three `steps.json`
(schema only, `Tout2: null`); delete or regenerate `runs/steps.log`; (ii) pump efficiency 0.75 as [ASUMSI] (or a pump
curve source): the cited flow and installed power give 0.49 at 55 m; (iii) clause/table for IOGP S-614, page for
Coyle & Patel 2005, year/page for Verheyleweghen & Jäschke; (iv) optional: 111.9 USD/h per K from the unrounded inputs,
or read 218.26 and `s_cond` from their files in `readme.py`.

#### WS3 · plant cost as a sum of loop costs (`model/v10/ws3_*.py`, `results/ws3/`, `WS3.md`)

| Item | Check | Result | Evidence |
|---|---|---|---|
| 1 | Re-solve one case: Tsw 9 °C (`verify/ws3_resolve.py tsw9`; `ws3_run.py cases` skips cases marked done, so a plain rerun recomputes nothing) | PASS | 13 s: J* 17,640.772219, ΣJ_k, J_PR/LR/SR, separate optimum at own Y 17,640.772219452 and held at mode I 17,643.150172 (gap +2.3780) all equal to `cases.json` to the last digit (`out/WS3/resolve_tsw9.json`). |
| 2 | ΣJ_k = J* (`cases.json`) | PASS | ΣJ_k − J* ≤ 7.3e-12 USD/h in all five cases; separate optima at the own Y: gap −2e-9 … 5e-8 (Tsw 15 LR subsystem fails, stated in §Step 1 and Open). J_LR 4,178.93 in all five: `lr.motor+` in the 12-row active set of every case. |
| 3 | No negative coupling cost | PASS | 23 gap fields in `cases.json` (held at mode I, rebuilt, path): min +0.548 (Tsw 9, PR+LR \| SR), max +112.43 (feed −5 %); none negative. Table values match. `check_ws.py WS3`: 0 negative losses; base-J flags are the disturbed cases' own J*; 4 violation flags (1.4e-4, 6.1e-5) are the feed ±5 % held solves stated infeasible in WS3.md. |
| 4 | ADMM final J vs centralised | PASS with note | `admm_modeI_monotone.json`: converged, 120 it., ΣJ_k − J* = −0.000556, assembled −0.000572 at violation 2e-6 (within 6e-4); `admm_tsw9_cap64` +0.000193, `admm_tsw15_cap64` +0.000312, both converged, violation 0. The Reading line "never below J*" and the Step-3 paragraph conflict with the mode I runs (−0.0006 and −0.0015 at violation 2–5e-6): below J* only within the consensus tolerance. `admm_tsw15.json` ends at ρ = 512, not 1,024 as the table says. |
| 5 | Price arithmetic | PASS | sr.Ph copy multipliers 15.97 − 58.31 + 40.44 = −1.90 = −7.58 / 4; each finite difference − multiplier = +1.89/1.90. |
| 6 | Sources (12 numbers) | PASS with note | Boyd et al. 2011 FTML 3(1) §3.4.1, §7; c = 130.59 USD/h per MW (v10 `plant.costs`); Tsw ±3 K (PLAN §0); every result number links to its `results/ws3/*.json`. Feed ±5 % case size has no source or [ASUMSI]; LR bound written "32.99 (v10's 32 MW rating)" without the conversion (32 / 0.97). |
| 7 | Decisions | PASS | Five, each with the alternative. |

**WS3 verdict: PASS with notes.** Fix: (i) "never below J*" → "within ±6e-4 USD/h of J* (mode I −0.0006 at
violation 2e-6; disturbed cases above)"; (ii) Tsw 15 stalled run ends at ρ = 512; (iii) feed ±5 % as [ASUMSI] or
sourced; LR bound 32.99 = 32 MW / 0.97 stated.

#### WS4 · SOC under noise and back-off (`model/v10/ws4_*.py`, `results/ws4/`, `WS4.md`)

| Item | Check | Result | Evidence |
|---|---|---|---|
| 1 | Rerun `ws4_soc.py design base` (82 s stored) from a clean process | PASS with note | 39 s; `soc_base_design.json`: the only difference is the `method` text (the docstring gained `OPENBLAS_NUM_THREADS=1` after the run); every number equal within 1e-6 (`out/rerun_WS4_r4.txt`). `check_ws` reports FAIL for that string alone. |
| 2 | Recommended structure from `soc_margins_design_design4_draws4.json` | PASS | Recomputed from `cases[].both`: 33 / 33 status compared with no crossed limit; mean 140.144, worst 283.496, min 8.567 USD/h; 23-case subset 23 / 23, mean 132.83. Fresh draws: 127 / 132, mean 141.64, worst 303.51. 0.77 % / 1.56 % / 1.67 % of J* hold. |
| 3 | Phase-regime exception on the accepted points | PASS with note | 14 of the 33 accepted cases carry a regime row: 13 × RPC-MP.lr5 modelled V but two-phase at the site (β 0.76–0.99), 1 × RPC-LP.lr6.vV crossed by 0.006. All pass the stated replay test (|dW| ≤ 0.25 kW < 1 kW, min approach 2.09 K ≥ 2 K). WS4.md states the rule but not that 14 of 33 rely on it. |
| 4 | No negative loss on feasible points | PASS | 28 negative losses over all `soc_*` / `repro_*` files (cases and draws), all on points with crossed limits; 0 on a feasible point; 0 in the recommended file. |
| 5 | Margins' cost | PASS | `regions[0]`: J_reference − J_region_optimum = 0.75996 = `margin_cost_actual`; R13 no margin. Into the optimum: RPC-MP.UA 0.676 − 0.588 = 0.088, lr.Pl 0.0654 − 0.0630 = 0.0024 bar; 0.088 × 15.51 + 0.0024 × 47.90 = 1.48 ≈ 1.5 predicted, as stated. |
| 6 | Back-off table | PASS | `regions[0].backoff_prices`: Tng4 242.12, pr.cond 218.28, sr.superheat 27.95, lr.motor 32.68, superheats 7.11 / 7.59 / 5.61, sr.Ph 7.58; sums 527 / 345 / 132; Tng4 share 90 % / 73 %. |
| 7 | 0.4 K T_LNG requirement flagged as unsourced | PASS with note | Open: "not met by a catalogue element … [ASUMSI]; the source for that accuracy is still to be found"; the requirement itself is derived (`context/decisions.md` l. 358–374: 0.4 K keeps the random-sign worst case under 2 %). Class B ±1.28 K at −196 °C = 0.3 + 0.005 × 196 (IEC 60751 form) checks. Method and Recommended structure item 1 state 0.4 K with no flag. |
| 8 | Sources | PASS with note | Alstad et al. 2009, Jacobsen & Skogestad 2011, Govatsmark & Skogestad 2005, vendor sheets [26–29], Rosemount 214C Table 6; no journal/page for the three papers; "Verheyleweghen & Jäschke" without year; margin factor 1.05 not marked [ASUMSI]. |

**WS4 verdict: PASS with notes.** The recommended structure's claims hold from the stored file. Fix: (i) mark 0.4 K as
"derived requirement, element not yet sourced [ASUMSI]" in Method and in Recommended structure item 1; (ii) state
that 14 of the 33 accepted points pass by the site-replay exception (RPC-MP.lr5 two-phase, β ≥ 0.76; one RPC-LP.lr6
row 0.006); (iii) rerun `design base` (or update the `method` strings) so the stored text matches the script;
(iv) journal/page for the cited papers, year for Verheyleweghen & Jäschke, [ASUMSI] on the 1.05 factor.

### Round 5 (18 Dec 2026)

#### WS2d · let-down devices (`equipment/25-sr-exp` … `31-lv4`, `equipment/tools/ws2d/`, `WS2d.md`)

Reruns from a clean process, the seven unit folders copied first (`git status` of `equipment/25-*` … `31-*` clean
afterwards, copy deleted). Re-solve: `verify/ws2d_resolve.py F.lr` (13 s, `loops.Fast('pr')` directly, not the WS2d
`Plant` class; writes only `out/WS2d_r5/`).

| Item | Check | Result | Evidence |
|---|---|---|---|
| 1a | `steps.py` (all seven units) from the repo root, usage line of its docstring | PASS | 37 s, exit 0; every `results/steps.json` and `fig_step9.png` byte-identical to git HEAD (`out/WS2d_r5/steps.log`). |
| 1b | `readme.py`, both usage forms (repo root as in the docstring; `cd equipment/tools/ws2d` as in WS2d.md) | PASS | 0.04 s each; the seven READMEs byte-identical. `v10runs.py` usage line (`cd <repo> && ... v10runs.py <task>`) matches WS2d.md; not rerun (plant runs, minutes each). |
| 2 | Re-solve one price point: F.lr held at x* ± δ (δ = 0.5 % = 28.026 mol/s), everything else re-optimised from the mode I optimum | PASS | x* 5,605.1788 mol/s = stored; J(+δ) 18,220.225833, J(−δ) 18,220.227632, both equal to `runs/prices.json` to 0.0 USD/h, valid, same 12-row active set; ½·second difference 3.4963e-4 USD/h per (mol/s)² = table 3.496e-4 (`out/WS2d_r5/resolve.json`). |
| 3 | Expander −511.7 USD/h as a design change | PASS | `runs/expander.json` φ = 1: J* − J = 384.836 = compressor shaft saved 2.9469 MW (PR1 0.467, PR2 1.867, SR1 0.363, SR2 0.250, LR 0 at its 32 MW limit) × 130.59; generator credit 126.824 = F.sr 6,217.42 × w 169.50 J/mol = 1.0539 MW × 0.95 = 1.0012 MWe × 126.674 (= 130.59 × η_motor 0.97); 384.836 + 126.824 = 511.659 = J* − J_net. All four φ rows and η 0.75 / 0.85 (480.4 / 542.8) recompute. Active set equal to mode I. The write-up and README call it a design benefit and measure expander SOC against J_net*(d), never a negative loss. Disturbed cases: 496.6 / 527.0 / 674.9 = `socexp.json` `_optimum` against `soc_a.json` case optima. |
| 4 | No negative loss on the valve units | PASS | `check_ws.py WS2d`: 16 JSON, 0 negative losses, 0 base-J mismatches, 206 closure fields 0 failing. 81 J < J*: 18 expander rows, 63 disturbed cases (seawater 3 °C, feed −5/−10 %), none at nominal on a valve. Recomputed every SOC row of `soc_a/b.json`: loss = J − J*(case) equal to the stored loss (0 mismatches), min −2.1e-8; case optima equal WS3 (Tsw 9 °C 17,640.772219). Worst losses and valid counts of all 15 CV rows match the WS2d.md Step 12 table. |
| 5 | 12 steps and closing table in each README | PASS | All seven: §1–§12, Open, "Summary of numbers and their status" (22–26 rows, status Confirmed / Partial / Not yet). |
| 6 | Sources, 15 numbers | PASS with notes | Checked: 0.2 bar cold-side drop, superheat ≥ 10 K, P ≤ 60 bar (Jensen & Skogestad 2006, note pp. 1569–1574); N2/C1/C2 0.0743 / 0.6488 / 0.2769 = 10/50/40 wt % (Jensen 2003 §3.1 p. 10, recomputed); 25-CT-101 / 25-PV-1282B / 3.1 barg (Havtil 2024 p. 10); turbine-and-valve quote (Jensen 2003 p. 10); 43 barg / −151 °C (Havtil p. 11); 3–9 °C (thinkstep 2020 p. 51 = PLAN §0); CE 130.59 and 126.67 (`runs/base.json`); η_motor 0.97 (`plant.py`); noise flow 1 % / 1 K / 0.2 bar / 1 bar (CONTEXT l. 301); SIMC (Skogestad 2003, JPC 13, 291–309); 25-CT-102 1.43 MW slide 25 (TEP10 note); FL 0.90, η 0.80, η_gen 0.95, feed ±5/±10 % all [ASUMSI]. Notes: 25-sr-exp summary row 1 gives inlet F "0.0 mol/s" (mode I φ = 0) while the README text uses 6,110.3 mol/s; noise values cite CONTEXT, not the paper page; v10 SR low side 2.33 bar a against the site's 3.1 barg is not discussed. |
| 7 | Open items stated honestly | PASS with note | Valve data, lv3/lv4 rebuild gap, sr-exp SOC open (README §12 says so; `socexp.json` holds only case optima), untested candidates: as stated. One mismatch: WS2d.md "expander at feed −10 % … no run reaches it", but `runs/socexp.json` `_optimum.feed-10` is a valid rebuild, J_net 15,755.38 (benefit 152.0 USD/h) on the same other local optimum as feed −5 % (no sr.Ph, no LR motor in the active set). |
| 8 | Decisions | PASS | Nine, each with the alternative. |

**WS2d verdict: PASS with notes.** Fix: (i) feed −10 % expander: state the `socexp.json` rebuild (152.0 USD/h, other
local optimum, lower bound) instead of "no run reaches it"; (ii) 25-sr-exp summary row 1: give the inlet flow as
"0 at φ = 0 (mode I), 6,110.3 mol/s SR"; (iii) page of Verheyleweghen & Jäschke for the noise values; (iv) one line
on the v10 SR low side (2.33 bar a) against the site's 3.1 barg.

## Decisions

- Tolerance of the bound checks · 1e-6 in model units · IPOPT's bound relaxation (1e-10 relative) leaves active
  bounds 1e-8 to 1e-9 outside; 1e-6 is far below any instrument resolution · a tighter tolerance would flag every
  active bound.
- Model vs site flows · 1e-5 relative · the EO model and the site replay agree to 2.7e-6 (0.015 mol/s on 5,447 mol/s),
  consistent with the 1 kW power criterion of `valid` · at 1e-6 item 2c would fail on solver precision, not physics.
- Thermosiphon drums in the unit balance · booked with the exchanger section duty · stream_map D3 merges drum and
  channel, so S22 → S26 etc. carry the evaporation heat · treated as plain drums they show −15 to −119 MW residuals
  that are a bookkeeping artefact.
- J&S benchmark verdict · FAIL on the published point, PASS on reproduction · the definition of "defensible"
  (PLAN, top) asks that the benchmark holds; the only point within 1 % is not the published one.
- Constants cited only to another repository file · counted as unsourced · LESSONS rule 6 asks for author, year, page
  or [ASUMSI]; a repository file is neither.
- Seawater source · FAIL although the quote is cited with URL and page in REPORT-handover · the task asks for the
  source in `context/papers/` or `context/research/`, and the quote could not be checked against the document here.
- WS1 long reruns · multistart (≈ 20 min), grid (≈ 37 min) not rerun; two multistart starts re-solved independently
  and the stored grid files read · the two starts reproduce J and composition exactly, and the rerun of `opt Bhold`
  reaches the same point from the base · a full rerun would only repeat the same optimiser.
- WS2e stale outputs · item FAIL, verdict PASS with notes after the fix · the numbers (closure, J, feasibility,
  vessel sizes) are reproduced; only the DOF bookkeeping of three floating drums and README text lag the code ·
  if the regenerated files changed a number, the verdict would have been FAIL.
- WS5 rerun differences · wall-clock and load fields are not counted as differences · they change with every run on a
  shared machine; all model outputs are identical.
