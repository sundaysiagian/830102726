# WS2d · let-down devices: SR expander, SR bypass, LR JT valve, PR level valves lv1–lv4

Units: `equipment/25-sr-exp/`, `26-sr-byp/`, `27-lr-jt/`, `28-lv1/`, `29-lv2/`, `30-lv3/`, `31-lv4/`.
Shared code: `equipment/tools/ws2d/` (`v10runs.py` plant runs on v10, `valves.py` unit models, `steps.py` the twelve
steps, `readme.py` the unit pages). Plant runs: `equipment/tools/ws2d/runs/*.json`.

Reproduce (from the repo root, one process each, `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`):

```
python3 -I equipment/tools/ws2d/v10runs.py base prices dist expander wide      # plant runs -> runs/*.json
python3 -I equipment/tools/ws2d/v10runs.py expcont                             # expander feed cases by continuation
WS2D_SOC_UNITS=lv1,lv3,lv2 WS2D_SOC_NAME=soc_a python3 -I equipment/tools/ws2d/v10runs.py soc
WS2D_SOC_UNITS=lv4,lr-jt,sr-byp WS2D_SOC_NAME=soc_b python3 -I equipment/tools/ws2d/v10runs.py soc
python3 -I equipment/tools/ws2d/v10runs.py socexp
cd equipment/tools/ws2d && python3 -I steps.py && python3 -I readme.py          # steps 1-12 -> equipment/2x-*/results, README.md
```

Every plant point starts from the mode I optimum (`loops.start()`, `choose('PR')`), is the v10 plant NLP warm-started from
it, and counts only if the site flash audit agrees (phases, PR liquid at the condenser outlet, power within 1 kW); a fast
point that fails the audit is rebuilt with `loops.solve_free` (seawater cases with the WS6 warm-case start rule).
Nothing is written to `model/v10/results`.

## Method

- Steps 1–3 (inputs, outputs, model): states from v10 mode I through `equipment/00-plant-map/stream_map.json`; valve
  model isenthalpic, Peng–Robinson flash; expander isentropic efficiency η on the same flash (site `thermo.js expand`).
- Steps 4–8: disturbance cases seawater 3 / 9 °C (v10 Tsw 9 / 15 °C), feed ±5 / ±10 %; MV = the valve opening
  (equal percentage, R 50, Kv sized for 60 % at mode I, IEC 60534-2-1 liquid with choked flashing, FL 0.90 [ASUMSI]);
  objective = plant J (USD/h) of v10 with every other DOF re-optimised; constraints = the v10 limits.
- Steps 9–11: price of each unit flow (v10 re-optimised at ±0.5 … ±1.5 % of x*), quadratic fit, IPOPT on the fit,
  grid and multi-start check; wide sweep ±2 … ±35 % to find the ends of the feasible range.
- Step 12: candidate CVs per unit held at setpoint and setpoint ± noise in five cases (nominal, seawater 3 / 9 °C,
  feed ±10 %), v10 re-optimised in every point; loss = J − J*(d). Noise: flow 1 %, temperature 1 K, low-side pressure
  0.2 bar, high-side pressure 1 bar, a ratio √2 % (Verheyleweghen & Jäschke benchmark values, CONTEXT §5). A CV on an
  active limit (superheat ≥ 10 K, P_SR,h ≤ 60 bar) is held at the limit plus its noise (back-off). Loops: level loop of
  each PR level valve and the J&S superheat loops, tuned with SIMC (Skogestad 2003, J. Process Control 13, 291–309).

## Results

Valve flows at mode I and their prices (curvature of J in the held flow, v10 re-optimised; all smooth, no negative loss):

| Unit | Flow held | x* (mol/s) | Curvature (USD/h per (mol/s)²) | Kv (m³/h) | Feasible range of the held flow (wide sweep) |
|---|---|---|---|---|---|
| 26-sr-byp | F.sr | 6,110.3 | 2.894e-4 | 440.4 | −2 … +20 % |
| 27-lr-jt | F.lr | 5,605.2 | 3.496e-4 | 1,084.6 | −20 … +2 % |
| 28-lv1 | F.NGPC-MP | 1,089.3 | 4.866e-3 | 262.7 | −20 … +10 % |
| 29-lv2 | F.NGPC-LP | 1,253.9 | 1.592e-3 | 245.6 | −10 … +35 % |
| 30-lv3 | F.pr1 − F.NGPC-MP | 8,440.1 | 1.343e-4 | 2,035.3 | −2 … +10 % |
| 31-lv4 | F.pr2 − F.NGPC-LP | 4,193.2 | 1.543e-4 | 821.4 | −5 … +5 % |

The range ends are the last valid points of the sweep (the next step is infeasible or has no audited optimum); for
the two differences (lv3, lv4) the hold is an extra equality row, so a fast point that fails the audit cannot be
rebuilt and the range is a lower bound. The asymmetric ranges of F.sr and F.lr are consistent with the active limits of mode I (SR superheat and
P_SR,h at their limits when SR flow falls; the 32 MW LR motor at its limit when LR flow rises); the sweep does not
name the limit that ends each range.

Expander 25-CT-101 vs JT bypass 25-PV-1282B (share φ of the SR through the expander, η 0.80 [ASUMSI], generator
η 0.95 [ASUMSI], v10 re-optimised in every row, active set unchanged):

| φ | J compressors (USD/h) | J_net (USD/h) | W expander (MW) | Benefit J* − J_net (USD/h) |
|---|---|---|---|---|
| 0 (bypass) | 18,219.95 | 18,219.95 | 0 | 0 |
| 0.25 | 18,121.4 | 18,089.7 | 0.264 | 130.2 |
| 0.50 | 18,024.5 | 17,961.1 | 0.527 | 258.9 |
| 0.75 | 17,929.1 | 17,833.9 | 0.790 | 386.0 |
| 1.00 | 17,835.1 | 17,708.3 | 1.054 | 511.7 |

η 0.75 / 0.85 at φ = 1: benefit 480.4 / 542.8 USD/h. J_net lies below J* because the expander is a design change: a
new machine with its own DOF φ and a generator credit, not an operating point of the v10 plant. It is not a loss;
every SOC loss with the expander in line is measured against J_net*(d) of the plant with the expander. The optimum
is the bound φ = 1: the expander takes the whole SR, the bypass trims and covers trips. With the expander F.sr rises
6,110.3 → 6,217.4 mol/s and T_ng1–3 rise by 0.9–1.4 K while F.pr1 / F.pr2 fall: the cheaper SR refrigeration takes
duty from the warmer cycles.

Expander under disturbances (φ = 1, η 0.80), benefit against the bypass optimum of the same case:
seawater 3 °C 496.6, seawater 9 °C 527.0, feed +5 % 556.5 USD/h (active set of the bypass case in all three).
EXPDIST

## Step 12 (SOC)

SOCTEXT

## Open

- Valve data (characteristic, Kv, FL) and the expander η are [ASUMSI]; no vendor data public.
- The difference CVs of lv3 / lv4 (F.pr − F.NGPC) cannot be rebuilt when the fast point fails the audit (Tsw 9 °C and
  feed −10 % cases); their SOC rows there are marked not valid rather than solved another way.
- Feed ±10 % is an [ASUMSI] operating range.

## Decisions

| Decision | Choice | Why | What changes otherwise |
|---|---|---|---|
| Split of the two v10 PR valves into lv1–lv4 | lv1/lv2 carry the v10 branch flows F.NGPC-MP / F.NGPC-LP, lv3/lv4 carry F.pr1 − F.NGPC-MP / F.pr2 − F.NGPC-LP | v10 sets each branch from its core's duty (F_branch = Q_core / Δh_cold, same cold-side states in both cores), so the split by section duty is the v10 split | a different split (e.g. by area) moves only the per-valve flows and openings, not J |
| Valve characteristic and sizing | equal percentage, R = 50, Kv sized for the mode I flow at 60 % opening, IEC 60534-2-1 liquid equation with choked flashing (FL 0.90) | no vendor data public; these are the textbook defaults for control valves in flashing service | openings in steps 4/8 shift; the plant optimum does not |
| Expander model in v10 | the SR let-down row of v10 shifted by φ·w (fixed point on w from the solved state), site check with the site model's expander at effective efficiency φη | v10 has no expander DOF; this keeps every other equation and the active set of v10 | — |
| Expander benefit and J* | J_net(φ = 1) − J* reported as the design benefit of the expander, not as a loss | the expander adds a machine and a DOF, so the plant with it is a different design; J* of the v10 basis is no bound for it | — |
| Reference of SOC losses with the expander | J_net*(d) of the plant with the expander in line, same case | a loss must compare like with like | the losses would carry the design benefit of about 500 USD/h |
| Expander feed cases | feed continuation (1 % steps, fast path) from the nominal expander optimum; kept when it reaches the case and gives the lower J_net | the direct rebuild at feed −5 % lands on another local optimum (active set without sr.Ph and the LR motor, benefit only 188 USD/h) | the feed −5 % benefit stays a lower bound |
| SOC holds of the lv3 / lv4 differences | extra equality row, fast path only (no rebuild) | the rebuild path fixes plain variables only | the points where the fast path fails the audit stay not valid |
| SOC runs split over two processes | `WS2D_SOC_UNITS` / `WS2D_SOC_NAME`, files `runs/soc_a.json`, `runs/soc_b.json`, merged in `steps.py` | time limit; each unit's rows are independent | none on the numbers |

