# WS4 · Self-optimising control under measurement noise and back-off together

Question: which control structure keeps the plant inside every true operating limit when both errors act at once
(the error on the measurements in H and the error on every measured active constraint, which is set back from its
limit by that error), and what does that cost?

## Method

- **Test set.** The 33 disturbance cases of `model/v10/results/soc.json` (feed ±3 %, cooler outlet Tsw ±3 K = seawater
  3 / 9 °C, feed temperature ±2 K, N2 ±0.002, their corners, 2 % single steps). `soc.json` has valid references for 23
  of them; the other 10 (seawater 3 °C, feed −3 %, their corners) are included here.
- **References** (`ws4_ref.py`, `results/ws4/references.json`). Every case solved three ways from the regime optimum:
  v10 rebuilt at the disturbed point (regime re-derived, WS6 warm-case start rule), the fixed-regime NLP warm-started
  at the nominal point, and the same NLP from 4 random starts. Fixed-regime points are accepted only when the site
  replay agrees (no phase mismatch, approaches ≥ 2 K, power within 1 kW). Reference J = lowest accepted J; spread
  between accepted starts ≤ 0.19 USD/h on all 33. All 33 fall in two regions: R0 (30 cases, 12 active, 4 free) and
  R13 (3 cases, SR leaving RPC-LP at its dew point, 3 free).
- **Controller** (`ws4_soc.py`, on `soc_robust.py`): per region the exact local H of Alstad et al. (2009, J. Process Control 19,
  138–148) on 17 measurements (Tng1–3, six pressures, four refrigerant flows, three temperatures), measured active constraints
  (Tng4, superheats, sr.Ph, pr.cond, lr.motor) held at limit ∓ error. Errors: every H measurement with the case's sign
  pattern, every held constraint with a random sign (seed 4801 + case).
- **Error levels.** benchmark = Verheyleweghen & Jäschke (undated author preprint, 37 pp.; year and page to confirm) (T 1 K, Pl 0.2 bar, Ph 1 bar, motor 1 %); instrument = vendor
  specifications (`model/v10/REPORT-handover.md` WP0d [26–29]: T 0.5 K, Pl 0.004 bar, Ph 0.024 bar, motor 0.5 %,
  T_LNG 1.28 K = class-B element at −196 °C, Rosemount 214C Table 6); design = instrument with T_LNG 0.4 K (derived requirement, element not yet sourced [ASUMSI]: the
  error-budget requirement of `context/decisions.md`, 16 Dec 2026).
- **Feasible** = no true operating limit crossed (validity rows of the phase regime excepted; those points must pass
  the site replay). 14 of the 33 accepted reference points pass by this exception: 13 with RPC-MP.lr5 modelled
  vapour but two-phase at the site (β 0.76–0.99) and 1 with the RPC-LP.lr6.vV row crossed by 0.006; all 14 meet the
  replay test (|dW| ≤ 0.25 kW < 1 kW, minimum approach 2.09 K ≥ 2 K). **Loss** = J(operating point) − J(reference, true limits, no error); it contains every back-off
  and margin.
- **Structures compared.**
  - *base*: region structure above, no margins.
  - *margins* (robust setpoints, Govatsmark & Skogestad 2005; journal and page to confirm): each crossed limit r is moved by
    m_r = 1.05 [ASUMSI] × (largest crossing in the region + slack of the reference), the region reference is re-optimised with
    the moved limit (not held), H is redesigned there; repeated until no case crosses; when a margin set has no
    feasible reference the largest feasible fraction of the step is taken (bisection).
  - *selectors*: a measured crossed limit (pressure, motor) takes over one degree of freedom when its measurement
    reaches limit ∓ error; the other combinations use an H designed at the region optimum with that row held.
  - *override*: same trigger, but the selector replaces the H row with the largest closed-loop gain to it and the
    other setpoints are kept.
  - The margin design can also be sized over extra random error patterns (`WS4_DESIGN_DRAWS`, seed tag 97) and is
    always tested on fresh patterns (`WS4_DRAWS`, seed tags 98/99), so the test is out of sample.

## Results

Loss in USD/h; J* = 18,219.95 USD/h (nominal). "23" = the cases with a valid reference in `soc.json`.

| Structure | Level | Feasible / 33 | Feasible / 23 | Mean loss | Worst loss | Crossed limits | File |
|---|---|---|---|---|---|---|---|
| base | benchmark | 7 | 5 | 292.5 (23: 397.7) | 566.4 | sr.Pl 16×, SCHX.dTN 8×, pr.motor 4× | `soc_base_benchmark.json` |
| margins | benchmark | 5 | 5 | 541.5 | 729.2 | lr/sr superheat, pr.motor, RPC-MP.UA, … (diverges) | `soc_margins_benchmark.json` |
| selectors | benchmark | 4 | 4 | 1,036.3 | 1,333.1 | UA rows, Newton failures | `soc_selectors_benchmark.json` |
| override | benchmark | 4 | 4 | 1,124.7 | 2,038.3 | Newton failures | `soc_override_benchmark.json` |
| base | instrument | 26 | 21 | 340.3 (23: 370.4) | 945.9 | RPC-MP.UA 4×, RPC-MP.ordh5 2×, sr.Pl 2×, sr.motor 1× | `soc_base_instrument.json` |
| margins | instrument | 10 | 7 | 371.8 | 821.5 | pr.motor, sr.Pl, LCHX.dTN, pr.Pl, lr.Pl | `soc_margins_instrument.json` |
| selectors | instrument | 4 | 4 | 285.3 | 821.5 | UA rows, Newton failures | `soc_selectors_instrument.json` |
| override | instrument | 4 | 4 | 285.3 | 821.5 | Newton failures, pr.motor | `soc_override_instrument.json` |
| base | design | 32 | 23 | 137.1 | 281.4 | RPC-MP.UA (case 10, 0.049) | `soc_base_design.json` |
| **margins** | **design** | **33** | **23** | **138.5 (23: 131.3)** | **280.2** | none | `soc_margins_design.json` |
| margins, fresh patterns | design | 125 / 132 | | 142.6 | 300.1 | SCHX.dTN 3×, RPC-MP.UA 2×, RPC-MP.ordh5 2×, pr.motor 1× (all ≤ 0.07) | `soc_margins_design_draws4.json` |
| **margins sized on 4 extra patterns** | **design** | **33** | **23** | **140.1 (23: 132.8)** | **283.5** | none | `soc_margins_design_design4_draws4.json` |
| same, fresh patterns | design | 127 / 132 | | 141.6 | 303.5 | RPC-MP.ordh5 4× (≤ 0.18), RPC-MP.UA 2× (≤ 0.06), SCHX.dTN 1× (0.011) | same file, `draws` |

Base at design level, fresh patterns: 64 / 66 feasible, mean 147.5, worst 301.2, only RPC-MP.UA crossed
(`soc_base_design_draws2.json`).

**Where the loss comes from (back-off).** Shadow price × error of each held constraint, region R0
(`regions[0].backoff_prices` in each file):

| Held constraint | Shadow price (USD/h per unit) | benchmark error → cost | instrument error → cost | design error → cost |
|---|---|---|---|---|
| Tng4 (LNG temperature) | 242.1 per K | 1 K → 242.1 | 1.28 K → 309.9 | 0.4 K → 96.8 |
| pr.cond (PR condensing limit) | 218.3 per bar | 1 bar → 218.3 | 0.024 → 5.2 | 0.024 → 5.2 |
| sr.superheat | 27.9 per K | 1 K → 27.9 | 0.5 K → 14.0 | 0.5 K → 14.0 |
| lr.motor | 32.7 per MW | 0.33 MW → 10.8 | 0.165 MW → 5.4 | 0.165 MW → 5.4 |
| pr1 / pr2 / lr superheat | 7.1 / 7.6 / 5.6 per K | 1 K → 20.3 | 0.5 K → 10.2 | 0.5 K → 10.2 |
| sr.Ph | 7.6 per bar | 1 bar → 7.6 | 0.024 → 0.2 | 0.024 → 0.2 |
| **sum (predicted)** | | **527** | **345** | **132** |

The predicted sums match the measured mean losses (benchmark back-off only 528, `STATUS.md` §5; instrument 340.3;
design 138.5). The loss is the back-off. The LNG temperature carries 90 % of it at instrument level and 73 % at
design level; at benchmark level Tng4 and pr.cond together carry 87 %.

**Cost of the margins.** Sized on the case patterns only: one margin, RPC-MP.UA (upper), m = 0.669 with 0.588 slack
at the region optimum, so the limit moves 0.081 (row units of v10) into the optimum; actual cost J_ref − J_opt =
0.45 USD/h; shadow price at the robust reference 10.9 per unit → 0.081 × 10.9 = 0.9 USD/h predicted. Sized on 4 extra
patterns per case: RPC-MP.UA 0.676 (0.088 into the optimum, price 15.5), SCHX.dTN 0.833 (0.025, price 0), lr.Pl 0.0654
bar (0.0024, price 47.9 per bar); actual cost 0.76 USD/h, predicted 0.088 × 15.5 + 0.0024 × 47.9 = 1.5 USD/h. The
file's `predicted_cost` multiplies the whole margin including the slack and overstates the cost. R13 needs no margin.
Every margin sits on a limit that is not active at the optimum, so it costs < 1 USD/h; the expensive margins
(LESSONS 12) are the back-offs on the active Tng4 and pr.cond, which are held, not margined.

**Why margins and selectors fail at benchmark and instrument level.** Each margin on a limit that is not active at the
optimum (pr.motor slack 9.8 MW, sr.motor 13.4 MW, sr.Pl 0.13 bar) puts that row into the active set of the robust
reference; H redesigned there moves the operating point onto other limits (lr.Pl, LCHX.dTN, superheats), and the
crossings grow from iteration to iteration (benchmark R0: 23 → 25 → 25 failed; instrument R0: 7 → 22 → 23). The
crossings themselves come from the large back-off on Tng4 (± 1–1.28 K, random sign) pushing the whole plant. The
selector variants drive the Newton solve of the closed loop to non-physical points (UA rows crossed by 10^5–10^6),
i.e. with a held pressure or motor row the remaining H combinations do not define a nearby operating point.

**Negative losses.** None on any feasible point. Negative values appear only on rejected points that cross limits
(they buy J by crossing them); the re-solve of the plant NLP from those points returns the stored reference J for
cases 4, 5, 10, 12, 20, 31 (to 0.1 USD/h), which confirms the references; case 9's re-solve did not converge.

## Recommended structure

Region structure (Jacobsen & Skogestad 2011, IECR 50, regions R0 / R13, exact local H of Alstad et al. 2009 on the 17
measurements, measured active constraints held at limit ∓ error) with:
1. the LNG temperature (Tng4) measured to ≤ 0.4 K (derived requirement, element not yet sourced [ASUMSI]), all other elements at instrument level [26–29];
2. robust setpoints in R0, sized over 5 error patterns per case: RPC-MP.UA 0.088, SCHX.dTN 0.025 K, lr.Pl
   0.0024 bar into the optimum (cost 0.76 USD/h); none in R13;
3. no selectors or overrides.
Result: 33 / 33 feasible, mean loss 140.1 USD/h (0.77 % of J*), worst 283.5 USD/h (1.56 %), of which ≈ 132 USD/h
is the back-off of the held constraints. On 132 fresh error patterns 127 are feasible (mean 141.6, worst 303.5 =
1.67 %); the five misses cross by ≤ 0.06 on RPC-MP.UA / SCHX.dTN or by ≤ 0.18 on the RPC-MP.ordh5 regime row.

## Open

- **T_LNG 0.4 K at −155 °C** is not met by a catalogue element: class B is ±1.28 K at −196 °C [26]. It needs an
  individually calibrated element or a redundant pair [ASUMSI]; the source for that accuracy is still to be found.
  Without it (instrument level) no tested structure is feasible on all cases (best: base, 26 / 33).
- Benchmark level: no tested structure exceeds 7 / 33. The fix there is the same: the back-off on Tng4 (1 K) and
  pr.cond (1 bar) is what drives the crossings.
- Small crossings on fresh patterns (5 of 132): RPC-MP.UA, SCHX.dTN (≤ 0.06) and RPC-MP.ordh5 (≤ 0.18; enthalpy-order
  row of the phase regime, not an operating limit, so no margin is applied to it; to be judged by the site replay).
  More design patterns would shrink the tail at a cost below a few USD/h (shadow prices above).
- Override with a different pairing rule (e.g. by RGA of the reduced system) was not tried.

## Decisions

| Decision | Choice | Why | What changes otherwise |
|---|---|---|---|
| Reference of a case | lowest accepted J over rebuild / fixed / 4 random starts | a single solve missed 10 cases and is not proof of the optimum | losses against a non-optimal reference could be negative or too small |
| Negative loss on rejected points | not a loss; re-solve from the point, report | the point crosses limits; the re-solve returned the reference J | — |
| Margin size | 1.05 × (largest crossing + slack of the reference), largest feasible fraction when infeasible | Govatsmark & Skogestad robust setpoint, small safety factor; bisection keeps a valid reference | larger factor → higher cost, smaller → more iterations |
| Margins only on operating-limit rows | yes (`physical()`), not on regime / ordering rows | a regime row is checked by the site replay, not by a limit | — |
| Recommended error level | design (T_LNG 0.4 K) | the back-off on Tng4 is 73–90 % of the loss at instrument / design level and drives the crossings; this is the existing error-budget requirement | at instrument level the best structure is 26 / 33 feasible |
| Selectors / overrides | rejected | 4 / 33 at both levels, Newton failures, losses 285–1,124 USD/h | — |
| Design patterns vs test patterns | separate seeds (97 vs 98/99) | the test stays out of sample | — |
| Margins sized on 5 patterns per case | 1 case pattern + 4 random (WS4_DESIGN_DRAWS=4) | one pattern left 7 / 132 fresh misses; 5 patterns leave 5 at +0.3 USD/h | more patterns: fewer misses, slightly higher cost and run time |

## Reproduce

```
cd model/v10
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -I ws4_soc.py design margins                         # margins on the case patterns, ~2 min -> results/ws4/soc_margins_design.json
WS4_DRAWS=4 python3 -I ws4_soc.py design margins             # + fresh error patterns -> soc_margins_design_draws4.json
WS4_DESIGN_DRAWS=4 WS4_DRAWS=4 python3 -I ws4_soc.py design margins   # recommended structure, ~7 min -> soc_margins_design_design4_draws4.json
python3 -I ws4_soc.py <benchmark|instrument|design> <base|margins|selectors|override>   # the other table rows, 2-7 min each
python3 -I ws4_ref.py                                        # references of the 33 cases (several hours)
python3 -I ws4_repro.py <benchmark|instrument>               # reproduces soc_robust.py (5/23, 21/23)
```
Each run writes `results/ws4/soc_<policy>_<level>[...].json` (overwrites only its own WS4 file) and needs
`results/ws4/references.json`.
The `method` text stored in the result files is the script docstring at run time; in `soc_base_design.json` its
policy list reads `base | margins | selectors` (the docstring also lists `override`). A rerun of `design base`
reproduces every number of that file within 1e-6.
