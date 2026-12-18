# WS5 · Plant emulator for the SOC test bench

A dynamic emulator of Hammerfest LNG System 25 (PR, LR, SR) that runs on the plant board in a fixed step, takes
the controller commands of `hardware/desain.md` §6 and returns the plant signals. It is calibrated to v10 mode I and
checked against v10 steady states, the v10 gain matrix and `dynamics.json`. numpy only at run time.

Code: `model/emulator/` (`emu.py` model, `fallback.py` light model, `tables.py` PR tables, `calibrate.py`,
`v10_cases.py` v10 reference runs, `compare.py`, `steps.py`, `fb_check.py`, `bench.py`, `bench_jetson.sh`, `run.py`,
`soak.py`, `tests/`, `interface.md`). Data: `model/emulator/data/`. Results: `model/emulator/results/`.
Peng-Robinson throughout (Peng and Robinson 1976): the tables come from the site flash (`src/thermo.js` through
`model/v10/optim/mfc/site.py`) after `choose('PR')`. Every v10 run starts from `results/mode_I_released.json`
(J 18,219.95 USD/h, W 139.519 MW). No v10 file is written.

## 1. Method

### 1.1 Structure and states

| Part | Model | States |
|---|---|---|
| Exchangers | NGPC-MP, RPC-MP, NGPC-LP, RPC-LP, LCHX, SCHX as counter-current two-side exchangers, 20 cells each. Hot side: the composite of the hot streams of v10 (NG; PR liquid, LR, SR in RPC-MP; PR liquid, LR, SR in RPC-LP; NG, LR, SR in LCHX; NG, SR in SCHX). Cold side: the boiling refrigerant after its valve. Fluid quasi-steady per cell, Q = ε (H_in − H(T_wall)), ε = 1 − exp(−UA_side/C), UA_side = 2 UA/20 (two equal film resistances **[ASUMSI]**), C = secant capacity rate of the cell. Closed-form sweep along each side | 120 wall temperatures; capacities 81, 63, 144, 143.6 MJ/K for MP, LP, LCHX, SCHX (`model/v10/dynamic.py`), MP and LP split between NG and refrigerant exchanger by UA share **[ASUMSI]** |
| Node temperatures | inverse of the tables by one safeguarded Newton step per substep (segment slope in the step direction, step kept inside the segment, so a node on a phase kink converges) | 252 node temperatures (algebraic memory) |
| Gas volumes | PR L/M/H, LR L/H, SR L/M/H; P = n Z R T / V, V = 42.4 m³ (3 m × 6 m, the buffer of `dynamic.py`), Z and T at mode I | 8 inventories |
| Compressors | static: F = W/Δh, Δh = (h2s − h1)/0.82 (η of v10), vapour tables in (T, ln P) | 15 temperatures, 5 heads (memory) |
| Valves | `opening`: F = Cv · a · sqrt(ΔP), Cv so that 50 % gives the mode I flow at mode I ΔP **[ASUMSI]**; `flow`: a is a flow command (50 % = mode I, the v10 MV) | — |
| Coolers | outlet Tsea + 6 K (v10 Tsw 12 °C at seawater 6 °C), first-order lag 20 s **[ASUMSI]** | 1 |
| PR condenser | accumulator delivers liquid at ≤ bubble point at Ph − 0.5 bar (the v10 `pr.cond` condition); the discharge pressure cannot fall below the bubble pressure at the cooler outlet + 0.5 bar (uncondensed vapour lifts it); a cooler outlet above the bubble point adds the two-phase enthalpy to the PR stream | — |
| Field loops (plant board) | pc1–pc3: PI on Pl writing the Ph set point (v10 pairing Pl ← Ph); inner PI holding Ph by inventory to/from storage, |m| ≤ 3 % of circulation **[ASUMSI]**, SIMC τc 2 s (Skogestad 2003) | 6 integrators |
| Precooler split | the cold PR flow of the MP and LP stages divides between NG and refrigerant precooler; a slow integral loop (2e-4 1/(s K) **[ASUMSI]**) moves the split until both hot outlets have one temperature, the common boundary temperature of v10 | 2 |
| Composition | per loop θ along the make-up line x = x0 + θ (z_src − x0)/max|z_src − x0|, M dθ/dt = m (θ_src − θ), M from `dynamics.json` (= 600 s × circulation, as `ws1/composition_states.json`); sources FF-1 and FF-2 feed gas, FF-3 System 27 (same as `composition_states.json`); make-up 100 % = 1 % of circulation **[ASUMSI]**; withdrawal at the loop composition through the inventory loop | 3 |
| Feed | NG flow, T, N2 shift (N2 up, C1 down) | — |
| Measurement | transport delays of `dynamics.json` (sh1–sh4 0.28–0.58 s, T_LNG 3.97 s, Pl 0.28–0.36 s), optional lag, noise, faults | ring buffers |

Integration: fixed step dt (default 0.1 s), explicit Euler substeps h ≤ 0.05 s; a substep that moves a wall by more
than 2 K or an inventory by more than 5 % is split in two, up to three levels.

### 1.2 Tables (PR) and fit error

T grid 100–310 K, 0.5 K; P rows 0.5 bar (hot side) and 0.1 bar (cold side, with dew and bubble points); vapour
tables 170–470 K, 80 rows in ln P (1.2–65 bar). Refrigerants at θ = 0, 0.025, 0.05, 0.075, 0.10 (the ±0.1 mole
fraction box), NG at N2 shift −0.01, 0, +0.01. 0 failed flashes. Error against 400 fresh flashes per table,
expressed as temperature (h error / cp), `data/tables_fit.json`:

| Table | at a composition node: rms / p99 (K) | at θ = 0.0125 (worst, between nodes): rms / p99 (K) |
|---|---|---|
| hot.ng | 0.0008 / 0.004 | 0.0025 / 0.010 |
| hot.pr | 0.009 / 0.010 | 0.39 / 2.15 |
| hot.lr | 0.051 / 0.057 | 0.10 / 0.54 |
| hot.sr | 0.002 / 0.001 | 0.05 / 0.17 |
| cold.prMP | 0.007 / 0.008 | 0.37 / 1.90 |
| cold.prLP | 0.027 / 0.045 | 0.37 / 1.45 |
| cold.lr | 0.016 / 0.050 | 0.10 / 0.57 |
| cold.sr | 0.027 / 0.014 | 0.03 / 0.11 |

Between composition nodes the error is that of linear blending across a moving phase boundary (largest for the PR,
C2/C3).

### 1.3 Calibration to v10 mode I

Valve Cv, volumes, delays, inventories and the split come from mode I directly. The six UA are found by Newton so
that the six hot outlets equal the v10 boundary temperatures (`calibrate.py`, 13 s): residual 7e-9, hot outlets
within 3e-4 K. UA against v10 mode I: NGPC-MP 1.000, RPC-MP 0.992, NGPC-LP 0.979, RPC-LP 0.987, LCHX 1.052,
SCHX 1.060 (the cell discretisation of the composite curves against the 6-interval v10 sections).

### 1.4 v10 reference sets (`v10_cases.py`)

v10 lets every exchanger take any UA ≤ plant UA; at mode I RPC-MP and RPC-LP are below it (10.83 and 5.16 against
11.42 and 6.18 MW/K) and their UA moves from case to case (RPC-MP 9.93–11.42). The emulator has one geometry. The
like-for-like reference is therefore the v10 optimum with RPC-MP and RPC-LP held at their mode-I UA
(**fixed geometry**, `data/v10_geo.json`, 11 of 15 cases solved). The plain v10 optima (`data/v10_opt.json`, 12 of
16) are reported too. The v10 G of `rga.json` holds every UA row, i.e. the same geometry as the emulator.

## 2. Results

### 2.1 Mode I (`results/compare.json`, case base)

T_LNG +0.000 K, Tng1–3 ≤ 0.001 K, sh1 +0.08, sh2 +0.26, sh3 +0.05, sh4 +0.01 K, pr.Pm +0.005, pr.Pl +0.006,
lr.Pl +0.001, sr.Pm −0.001, sr.Pl 0.000 bar, Ph exact, PR.Tmix +0.16, PR1.T2 +0.26, LR.T2 +0.04, SR1.T2 +0.01 K,
valve flows within 1.7 mol/s, J identical (same W). Per signal group: T_LNG and Tng1–3 ≤ 0.0011 K, pressures
≤ 0.006 bar, superheats ≤ 0.26 K, compressor discharge and mix temperatures ≤ 0.26 K. Cooler duties 211.0/19.8/22.6/17.2 MW (v10 210.9/19.8/22.6/17.2).
At constant inputs over 300 s: T_LNG within 0.001 K, superheats within 0.03 K. sh2 +0.26 K comes from a 0.08 MW
(0.1 %) larger LP duty on the PR hot side (table pressure profile), worth 2 USD/h at the sh2 price 7.59 USD/h/K.

### 2.2 Case set (acceptance 1; S01)

The emulator gets the v10 inputs of each case (W, valve flows, Ph, disturbances), its steady state is found by a
pseudo-transient run and Newton; then W_SR1 is moved until T_LNG equals the v10 value and the J difference is the
cost error the bench would see.

| Set | n | T_LNG | Tng1–3 | sh1–sh4 | Pl, Pm | max abs ΔJ | max ΔJ/J | rms ΔJ |
|---|---|---|---|---|---|---|---|---|
| v10 optimum, fixed geometry | 11 | ≤ 0.18 K | ≤ 0.09 K | ≤ 0.65 K | ≤ 0.02 bar | 45.4 USD/h | 0.28 % | 20.6 USD/h |
| v10 optimum, UA free | 12 | ≤ 0.55 K | ≤ 0.45 K | ≤ 2.98 K | ≤ 0.04 bar | 162 USD/h | 0.95 % | 82 USD/h |

Fixed geometry per case (ΔJ USD/h, %): seawater 4.5 °C −8.3 (0.05), 3 °C −10.7 (0.06); feed −5 % +45.4 (0.26),
−10 % +45.4 (0.28), +5 % +0.9 (0.01); 3 °C & feed −10 % +8.0 (0.05), 3 °C & feed +10 % −16.0 (0.08); Tfeed −5 K
−2.5, +5 K 0.0; N2 −0.005 +2.4, +0.005 −4.6. S01 TA (≤ 1 %) holds on every case; S01 Ideal (≤ 0.1 %) on 9 of 11
(the two reduced-feed cases, with sh4 −0.55/−0.65 K and T_LNG +0.17 K, miss it). With free UA the spread is the
v10 area slack, not an emulator error.

Four references of the set are `v10_valid: false` (`results/compare.json`): seawater 4.5 °C, seawater 3 °C,
3 °C & feed −10 %, 3 °C & feed +10 % (Tsw 10.5 / 9 °C). At these points the PR condenser outlet sits exactly at its
bubble point (site flash `2P`), which `loops.good` accepts (WS6.md §4); they are kept in the set and read with that
flag.

Warm seawater (above 6 °C, Tsw > 12 °C): v10 solves these cases with the WS6 start rule (PR discharge pressure of
the start raised to `plant.pr_limit` + 0.02 bar, `model/v10/ws6_sens.py`); started from the mode-I seed without the
rule it stops (`Infeasible_Problem_Detected` / iteration limit, `data/v10_hot.json`). Stored v10 references
(`context/model-1812/verify/out/warm.json`, `verify/warm.py`; all valid, 12 active constraints, site power within
0.2 kW):

| Case | Geometry | J v10 (USD/h) | W (MW) |
|---|---|---|---|
| Tsw 12.5 °C (seawater 6.5 °C) | free | 18,319.58 | 140.28 |
| Tsw 12.5 °C | fixed (RPC-MP, RPC-LP at mode-I UA) | 18,319.59 | 140.28 |
| Tsw 15 °C (seawater 9 °C) | free | 18,832.06 | 144.21 |
| Tsw 15 °C | fixed | 18,832.73 | 144.21 |
| Tsw 15 °C, feed −5 % | fixed | 17,620.85 | 134.93 |

The emulator comparison of §2.2 (ΔJ at matched T_LNG) does not yet cover these five references; the emulator runs
there open loop (2.5).

### 2.3 Gains and step responses (acceptance 2; S03) — `results/steps.json`

Steady gains of the emulator (valves as flows, Ph held, central differences) against `rga.json`, and step responses
from mode I with the transport delays:

| Loop | k emulator | k v10 | ratio | t10 / t63 / t90 emulator (s) | τ / θ v10 (s) |
|---|---|---|---|---|---|
| sh1 ← F.pr1 (K per mol/s) | −0.0160 | −0.0146 | 1.09 | 0.7 / 2.7 / 12.2 | 19.1 / 0.58 |
| sh2 ← F.pr2 | −0.0345 | −0.0327 | 1.06 | 0.5 / 1.7 / 15.9 | 23.8 / 0.36 |
| sh3 ← F.lr | −0.0253 | −0.0260 | 0.97 | 0.5 / 1.5 / 2.5 | 56.9 / 0.28 |
| sh4 ← F.sr | −0.0164 | −0.0141 | 1.16 | 1.0 / 10.5 / 40 | 133.9 / 0.30 |
| tc1: T_LNG ← W_SR1 (K/MW) | −0.451 | −0.370 | 1.22 | 8 / 25 / 45 | 133.9 / 3.97 |
| pc1: pr.Pl ← Ph.pr (bar/bar) | 0.078 (step +0.2) | 0.099 | 0.79 | 1.8 / 6.5 / 31 | 1.19 / 0.36 |
| pc2: lr.Pl ← Ph.lr | −0.003 (steady) / 0.031 (step) | 0.015 | — | 0.7 / 1.5 / 1.8 | 0.92 / 0.28 |
| pc3: sr.Pl ← Ph.sr | 0.0099 | 0.0124 | 0.80 | 3.1 / 8.1 / 11.3 | 0.99 / 0.30 |

Gains: sh1–sh4 within −3/+16 %, tc1 +22 %, pc1/pc3 −20 %; S03 does not apply to gains. Mode I sits on the PR
condensation limit, so Ph.pr cannot move down (floor of 1.1): the pc1 steady gain is one-sided (+0.10 upward).
pc2 has a steady gain near zero in both models (v10 +0.015, emulator −0.003) and a sign change with the slow
thermal response (0.03–0.07 within 10 s); pc2/pc3 are tuned on the 10 s response.

Time constants: the emulator responds 5–40 times faster than the lumped `dynamics.json` values, so S03 (τ within
±20 % / ±5 %) against `dynamics.json` fails for sh1–sh4 and tc1. The v10 τ is C/W for a whole section (exchanger
heat capacity over the NG heat-capacity rate, `dynamic.py`), one lag for everything. In the distributed model with
the same capacities, (a) a superheat responds at once to a valve flow change (the fluid is quasi-steady; the walls
are fixed in the first instant), and (b) at high NTU the outlet next to the other stream's inlet follows the cold
end walls, whose local time constant is Cw/(2 UA_side) ≈ 2–4 s; the whole-section lag remains only as a slow tail
(sh4: 90 % at 40 s, still 5 % moving to 800 s). The bench should take its S03 reference τ from the emulator
(`results/steps.json`), or `dynamics.json` should carry the distributed values; the fallback model reproduces the
`dynamics.json` τ by construction for a bench that needs those.

### 2.4 Speed (acceptance 3; S04) — `results/bench_*.json`

This machine: Intel Xeon (KVM guest, 4 vCPU, 2.30 GHz nominal, AVX-512 + AMX: Sapphire Rapids class), Python 3.13,
numpy 2.4, one thread. 5 runs of 60 s simulated each, inputs moving.

| dt | substep | load avg | step median (best) | RTF median (best) | 10x | 20x |
|---|---|---|---|---|---|---|
| 0.01 s | 0.01 s | 1.7 | 0.64 ms (0.51) | 15.6 (19.8) | pass | fail |
| 0.05 s | 0.05 s | 1.7 | 0.50 ms (0.50) | 99.5 (100.2) | pass | pass |
| **0.1 s** | 0.05 s | 1.7 | 0.86 ms (0.86) | **116 (117)** | pass | pass |
| 0.1 s | 0.05 s | 5.0 | 0.99 ms (0.95) | 101 (105) | pass | pass |
| 0.1 s | 0.1 s | 1.7 | 0.52 ms (0.51) | 193 (196) | pass | pass |
| 0.5 s | 0.05 s | 1.7 | 3.64 ms (3.63) | 137 (138) | pass | pass |
| fallback, 0.1 s | — | 1.7 | 0.015 ms | 6500 | pass | pass |

Substep 0.1 s instead of 0.05 s: superheats within 0.10 K, T_LNG within 0.002 K of a 0.01 s substep (0.05 s:
0.04 K); 0.2 s: 0.23 K.

Expected margins from Geekbench 6 single-core scores (no Geekbench run here; this VM is placed with two
Sapphire Rapids QEMU guests at 2.7 GHz, 1407 and 1625 **[ASUMSI: same class, range 1400–1625]**):

| Board | GB6 single-core | ratio to here | RTF dt 0.1 s, h 0.05 s | h 0.1 s | fallback |
|---|---|---|---|---|---|
| Jetson Orin Nano Super, 6× A78AE 1.73 GHz | 778–808 | 1.7–2.1 | 48–68: passes 20x, margin ≥ 2.4 | 92–114 | > 3000 |
| Raspberry Pi 3B, 4× A53 1.2 GHz | 92–100 | 14–18 | 5.7–8.3: fails 10x | 11–14: passes 10x, fails 20x | ≈ 370 |

Sources: Jetson Orin Nano Engineering Reference Developer Kit Super, GB6 808 (browser.geekbench.com/v6/cpu/10022139)
and 778 (/v6/cpu/13369516); Raspberry Pi 3 Model B Rev 1.2, GB6 100 (Debian 12, aarch64, /v6/cpu/9350525) and 92
(/v6/cpu/4079790); Sapphire Rapids QEMU guests 1407 (/v6/cpu/12645854) and 1625 (/v6/cpu/13305984). The numpy
per-call overhead dominates (arrays of 20–400 entries), which tracks single-core integer speed; an in-order A53 may
lose more than its Geekbench ratio **[ASUMSI ±30 %]**. `bench_jetson.sh` measures it on the board.

desain §5 names a 10 ms model step. At dt 0.01 s the emulator makes 16–20x here and about 8–11x on the Jetson
(fails 10x on the median); dt 0.1 s equals the scan period and the D1/D2 frame period and its hold delay (≤ 0.1 s)
is below the smallest closed-loop delay (sh3 0.28 s), so the emulator runs at dt 0.1 s and the I/O layer holds
outputs between steps.

### 2.5 Robustness (acceptance 4) and scenarios

Guards: input NaN/None ignored (last valid command holds), inputs clipped to ranges, train shaft limits 65/32/65 MW
(scaled together); states clipped (temperatures inside the table window, inventories 0.5–80 bar, θ inside the
tables, split 0.02–0.6); adaptive substep halving; a non-finite step restores the last good state and returns the
last good outputs; after 5 failed steps in a row the fallback model takes over bumplessly. Counters in `em.flags`.

Evidence: `python3 -m pytest -q model/emulator/tests` (12 tests, 24 s: mode I, Newton, 300 s drift, bad inputs,
every fault type, NaN injection and forced failures → fallback, three disturbance corners × 600 s, make-up moves
composition, Pl loop tracking, fallback gain, interface coverage, step time); the same 12 pass with Python 3.10.20 +
numpy 1.21.5 (the JetPack 6 / Ubuntu 22.04 numpy). `soak.py`: 2 h simulated, open loop, random commands and
disturbances every 5 min (valves 40–60 %, powers ±10 %, Pl set points ±5 %, seawater 3–9 °C, feed ±10 %, Tfeed
7–17 °C, N2 ±0.01, FF-1 0–100 %), stuck SR valve and sensor noise in alternate 10 min blocks: 72,000 steps in 72 s,
0 non-finite outputs, 0 NaN restores, 0 fallback steps, while the open-loop plant went to T_LNG −161…−119 °C and
sr.Pl to its 0.5 bar floor.

Seawater scenario open loop (`run.py --scenario seawater`, mode I commands): at 3 °C the PR suction loop holds Pl,
Ph.pr rises to 25.3 bar, sh1 falls to −0.4 K (wet PR suction without the superheat loops); at 9 °C Ph.pr floats to
the condensing pressure 25.55 bar, pc1 saturates, Pl.pr rises to 3.18 bar and T_LNG drifts warm (−154.3 °C after
10 min). The controller has to act; the emulator shows the constraint.

### 2.6 Fallback model (`fallback.py`, `results/fallback.json`)

Linear v10 map at mode I (`rga.json` G and Dy) + first-order lag and delay per output from `dynamics.json`, bias
from the hand-over state. Speed 15 µs per step. Case-set error (J at matched T_LNG through the tc1 gain): seawater,
Tfeed and N2 cases ≤ 0.32 % (59 USD/h); feed ±5–10 % 1.1–2.8 % (up to 579 USD/h, T_LNG up to 1.6 K). Meets S01 TA
only near mode I.

**The bench uses the emulator** (`emu.py`, dt 0.1 s, substep 0.05 s): S01 TA on the whole case set, 48–68x on the
Jetson. The fallback stays as the automatic backup and as the model for a Pi 3B if the board stays a Pi 3B (or the
emulator with substep 0.1 s at 11–14x, TA only).

## 3. Open items

- Emulator against the warm-seawater v10 references of §2.2 (Tsw 12.5 and 15 °C, feed −5 % at Tsw 15 °C): the
  matched-T_LNG comparison of `compare.py` is still to be run on them.
- S03 against `dynamics.json` fails by construction (2.3); the reference τ for the bench needs a decision.
- `hardware/desain.md` §2 still lists M2 on a Raspberry Pi 3B with "table model + first-order dynamics"; with the
  emulator on the Jetson the M2 row, the power budget (5 V ≤ 6.2 W; the Jetson takes 7–25 W, `pemilihan.md`) and
  §5 (10 ms model step) change. D1 is listed as 27 floats with "17 + 14 = 31 signals" as source; `interface.md`
  proposes 17 SOC + 10 limit/cost signals and flags the remaining outputs as additions.
- Liquid holdups (drums, accumulator level) are not states: the drum level dynamics of `dynamics.json` (34–96 s) and
  vapour carry-over into the PR liquid line are represented only through the condensing-pressure floor.
- Composition interpolation error up to 0.39 K rms (2.2 K p99) for the PR between table nodes; more θ nodes in
  `tables.py` reduce it.
- Buffer volume (42.4 m³ each), split-loop gain, cooler lag, make-up and inventory-flow limits are **[ASUMSI]**.

## Decisions

| Decision | Choice | Why | What changes otherwise |
|---|---|---|---|
| Model step | dt 0.1 s fixed, substep ≤ 0.05 s, adaptive halving | equals the scan and frame period; ≥ 48x on the Jetson; 10 ms steps give ≈ 10x there | dt 0.01 s: desain §5 met literally, S04 Ideal lost on the Jetson |
| Exchanger geometry | six UA calibrated to v10 mode I and held | a plant has one geometry; the v10 area slack on RPC-MP/LP is a relaxation | v10 UA per case: unphysical for a dynamic plant |
| Reference for the case set | v10 optimum with RPC UA held at mode I | same geometry as the emulator and as `rga.json` | free-UA optima: errors up to 0.95 % that are v10 slack |
| Field loops pc1–pc3 | PI on Pl → Ph set point → inventory PI on Ph (cascade on the plant board); pc2/pc3 tuned on the 10 s response | v10 pairing Pl ← Ph and desain §2 (field loops on the plant board); steady gains of pc2/pc3 near zero | `pc_cv='Ph'`: the board holds Ph, the controller closes Pl |
| Precooler split | integral loop to equal hot outlets | the common boundary temperature of v10; Tng1 errors ≤ 0.05 K | fixed split: Tng1 errors 1–1.8 K at Tfeed ±5 K and seawater 3 °C |
| PR condenser | pressure floor at the bubble pressure of the cooler outlet + partial-condensation enthalpy | without it mode I (on `pr.cond`) drifts away under the Pl loop | fixed-Ph model condenses below seawater temperature |
| Valves | opening with Cv (default); flow mode for v10 comparisons | the controller moves valve positions; v10 MVs are flows | flow mode as default = ideal flow controllers under the sh loops |
| Thermodynamics | PR tables, bilinear in (T, P), linear in composition (5 nodes) | 0.86 ms per step in numpy; node error ≤ 0.06 K p99 | flash calls per step: ≥ 100x slower |
| Bench model | emulator on the Jetson; fallback as backup | S01 TA on the whole set and 48–68x | Pi 3B: fallback or substep 0.1 s (TA speed only) |

## Commands (repository root, clean process)

    export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
    (cd model/v10 && python3 -I ../emulator/tables.py)               # PR tables, 35 s -> data/tables.npz, tables_fit.json
    (cd model/v10 && python3 -I ../emulator/v10_cases.py)            # mode I + fixed-MV cases -> data/v10_cases.json
    (cd model/v10 && python3 -I ../emulator/v10_cases.py opt)        # v10 optima, UA free -> data/v10_opt.json
    (cd model/v10 && python3 -I ../emulator/v10_cases.py geo)        # v10 optima, fixed geometry -> data/v10_geo.json
    (cd model/v10 && python3 -I ../emulator/v10_cases.py hot)        # warm seawater continuation -> data/v10_hot.json
    python3 -I model/emulator/calibrate.py 20                       # 13 s -> data/calibration.json
    python3 -I model/emulator/compare.py                            # 5 min -> results/compare.json
    python3 -I model/emulator/steps.py                              # 2 min -> results/steps.json
    python3 -I model/emulator/fb_check.py                           # -> results/fallback.json
    bash model/emulator/bench_jetson.sh 5 60                        # -> results/bench_<host>.json
    python3 -m pytest -q model/emulator/tests                       # 12 tests, 24 s
    python3 -I model/emulator/soak.py                               # 2 h simulated, 72 s
    python3 -I model/emulator/run.py --scenario seawater --t 900    # scenarios: base seawater feed feedT n2 makeup faults

## Sources

- Peng, D.-Y., Robinson, D.B. (1976). A new two-constant equation of state. Ind. Eng. Chem. Fundam. 15(1), 59–64.
- Skogestad, S. (2003). Simple analytic rules for model reduction and PID controller tuning. J. Process Control 13,
  291–309 (SIMC: Kc = τ1/(k(τc + θ)), τI = min(τ1, 4(τc + θ))).
- v10 model: `model/v10/results/mode_I_released.json`, `rga.json`, `dynamics.json` (from `dynamic.py`),
  `ws1/composition_states.json`; `hardware/desain.md` §2, §5, §6.
- Geekbench 6 browser entries cited in 2.4 (browser.geekbench.com, read 18 Dec 2026).
