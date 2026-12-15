# HANDOFF — TA2627.01.038 LNG Control (W15)

Read this first in every session (Claude, GPT, Gemini Neon). Update it after every milestone.
Last update: Tue 15 Dec 2026 (integrated model v0.9, section 14).

---

## 0. Project in five lines
- ITB EE capstone (EL4090/EL4091). Plantwide optimisation and self-optimising control (SOC) of Hammerfest LNG (Snøhvit) System 25, a mixed fluid cascade (MFC): precooling (PR), liquefaction (LR), subcooling (SR).
- GOY (Bennaya Siagian): controls / optimisation / SOC. Teammate Yoga: process side.
- Supervisor: Pak Risvan Dirza. Wants goal → problem → method → result, graphs over tables, physics understood properly, every number sourced.
- Method per equipment = Risvan's 12 steps (Section 2). One PDF per equipment.
- Model boundary: feed → precooling (NG precooler + refrigerant precooler) → liquefaction SWHE → subcooling SWHE → LNG. Scrub column and NRU are outside the model.

## 1. Rules (keep)
1. **Where things live.** Repo: https://github.com/sundaysiagian/830102726 (renamed from ta2627.01.038 and made public on 7 Dec 2026, approved by the supervisor). This HANDOFF.md is in its root. Equipment work is in `equipment/NN-name/` (PDFs, LaTeX, presentation script, `code/`). Local working copy: `D:\ITB\Semester 7\Akademik\EL4090 - Proposal Proyek Akhir\W15`, one folder per equipment. The website (Vercel) builds from this same repo.
2. Equipment documents contain only the engineering content: no notes on tools or workflow.
3. **Every number has a verbatim source** (author, year, page, exact sentence). Verbatim quotes go in a box in the PDF. Anything without a source is flagged **[ASUMSI]**.
4. Chat explanations: English, brief. Documents and presentation scripts: Bahasa Indonesia, straightforward, semi-casual, Kompas-like. "Necessary. Sufficient. Not over." If a sentence is confusing on first read, rewrite it. No analogies.
5. Each of steps 9–12 starts on a new page.
6. Two PDF versions per equipment: clean, and a guide copy (red boxes and numbers marking presentation order).
7. Keep every presentation script the user asks for; compile them coherently on request.
8. **Every equipment PDF ends with a summary table of all plugged-in numbers and assumptions** ("Ringkasan angka dan asumsi"): No | Besaran | Nilai | Status | Sumber atau dasar. Status is one of: **Terkonfirmasi** (a quote matches the number and how we use it), **Sebagian** (a source exists but for another unit, plant or context, or the number is computed from an unconfirmed one), **Belum** (no source, our choice). End with one line naming the entries that matter most. Purpose: Pak Risvan accepts the method; he only needs to judge the numbers.
9. **Search prompts are always given in the chat**, as one paste-ready block (template + filled task), whenever a new equipment or a new number needs sourcing. The answering assistant states its name and returns everything as one compilable .tex file; the user attaches those .tex files here (shared chat links cannot be read: the pages load their content by script) and they are kept in `research/<equipment>/<assistant>-<date>.tex`.

## 2. Risvan's 12 steps (verbatim)
1. Informasi input (pressure, temperature, flow, composition)
2. Informasi output (pressure, temperature, flow composition)
3. Model seawater cooler
4. Identifikasi disturbance variable
5. identifikasi manipulated variable
6. Identifikasi controlled variable
7. Buat fungsi objektifnya.
8. Definisikan constraintnyanya.
9. Buat contour map Dari solusinya.
10. Gunakan IPOPT untuk mendapatkan solusi optimalnya.
11. Verifikasi hasilnya dengan countur map.
12. Lalu, tes metode SOC.

## 3. Equipment list (from the site, inside the model boundary) and status

One folder and one 1–12 PDF per equipment. Order follows the NG path first, then the refrigerant loops.

| # | Equipment (site key) | Folder / PDF | Status |
|---|---|---|---|
| 1 | Feed gas seawater cooler (`swcooler`, NG part) | `equipment/01-seawater-cooler/` | **Reworked 9 Dec (v3)**: Jensen 2003 / Statoil basis matching the precooler inlet, MVs seawater flow + bypass, full-plant outlet price, J vs T_so figure, PID pairing, FOPTD + SIMC vs ZN. PDF + guide rebuilt (10 pages, 31-entry table: 10 Terkonfirmasi / 10 Sebagian / 11 Belum). Code `code/v3*.py`; the v2 files stay for history. |
| 2+3 | **Precooler NG1A + NG1B, merged** (NG + PR liquid + LR + SR hot, PR evaporating at two pressures) (`pfhe`) | `equipment/02-precooler/` | **Reworked 9 Dec**: 75 % basis, full-plant downstream cost from `optim/mfc` (k_down only as check), interior optimum with C1 active and C7 inactive, sensitivity to k, C1 and C7 limits, J-vs-CV figure, SOC picks F_LP, PID pairing + FOPTD + SIMC vs ZN. PDF + guide rebuilt (12 pages, 30-entry table: 6 Terkonfirmasi / 18 Sebagian / 6 Belum). See section 7. |
| 4 | Liquefaction SWHE NG2 (`lchx`) — multistream: NG + LR + SR hot, LR boiling | `equipment/04-liquefaction-swhe/` | **Steps 7-12 redone 10 Dec on the NG3 cost** (GOY's choice, 9 Dec): downstream cost = SR power at NG3's optimum (equipment 5, Jensen basis), 2.4-4.3 MW/K. Optimum P_low 2.0 bar = design (C1 active), J 31.462 MW; C7 (SR motor 65 MW, through NG3) 0.046 bar above. No free DOF: PC at 2 bar + W_LR <= 32 MW override (max-selector), loss 0 in the 16 feasible cases, 11 of 27 beyond capacity (C7). SIMC on the override loop. PDF + guide 10 pages, 24-entry table 5/10/9. See section 10. |
| 5 | Subcooling SWHE NG3 (`schx`) — multistream: NG + SR hot, SR boiling | `equipment/05-subcooling-swhe/` | **Steps 1-12 done 10 Dec.** Closure SH 10 K + 42 m3/s: P_low 3.08 bar, SR 632 t/h, W 63.57 MW. Optimum only C1 (T_LNG -155 C, 2.27 MW/K), SH 11.72 K, W 63.440 MW. SOC: T_LNG -> P_low, warm-end approach dTw -> F_SR with SH >= 10 K override, worst loss 0.024 MW. SIMC. PDF + guide 11 pages, 24-entry table 5/9/10. See section 13. **Open: SR flow differs from NG2's (632 vs 464 t/h).** |
| 6 | Refrigerant seawater coolers and PR condenser (`swcooler`, refrigerant part) | `model/v09/` (no PDF yet) | **Integrated model v0.9 (15 Dec)**: duties, water, area use, PR discharge as a degree of freedom (optimum 24.6 bar, condenser at capacity). Section 14. |
| 7 | Refrigerant compressors PR/LR/SR (`compressor`) | `model/v09/` (no PDF yet) | **v0.9**: sections and trains against B07 (heads 0.85–0.98, suction volumes 0.83–0.94 of B07), motor margins. No compressor maps. |
| 8 | JT valves and level valves (`jtvalve`) | `model/v09/` (no PDF yet) | **v0.9**: isenthalpic let-down, IEC 60534 sizing of the two ratio valves (choked, flashing). |
| 9 | Liquid expanders (`expander`) | `model/v09/` (no PDF yet) | **v0.9**: SR expander to 10 bar, ηs 0.76 [ASUMSI], 0.61 MW. No degree of freedom of its own. |
| 10 | Drums and flash separators (`drum`) | `model/v09/` (no PDF yet) | **v0.9**: zero liquid at compressor suction at steady state (superheat floors). No degree of freedom of their own. |
| 11 | Ratio control, refrigerant make-up FF-1/2/3 (`takeoff`) | — (no PDF yet) | **Open.** The reviewed design is FF-1/FF-2/FF-3 as make-up lines (AGENTS.md §4). `model/v09` analyses circulation-to-feed ratios instead (R1 = LR/NG, R2 = SR/NG) and an ethane R3: not the reviewed design; redesign pending. |

Outside the model boundary (no 1–12 PDF): scrub column, NRU and end flash (System 27 appears only as the make-up source for FF-3), power island (gas turbine generators; enters only as compressor power demand).

Note: for valves, drums and expanders, several steps are trivial (no DOF of their own). Their PDFs will be short and say so explicitly rather than invent an optimisation problem.

## 4. Equipment 1 — feed gas seawater cooler: what is settled

### Inputs and outputs (steps 1–2)
| Quantity | Value | Source |
|---|---|---|
| Composition N2/C1/C2/C3 | 0.0275 / 0.888 / 0.057 / 0.0275 | Jensen & Skogestad 2006, p.1569 |
| Flow | 1000 mol/s | Jensen & Skogestad 2006, p.1569 |
| Outlet pressure | 61.5 bar | Jensen & Skogestad 2006, p.1569 |
| Pressure drop | 0.5 bar | Jensen & Skogestad 2006, p.1570 (refrigerant SW coolers, applied by analogy) [ASUMSI by analogy] |
| Gas outlet T | 13 °C | Statoil 2001 (Norwegian impact assessment): "Tørket gass kjøles deretter til ca. 13 °C ved bruk av sjøvann som kuldemedium" |
| Seawater inlet T | 5 °C nominal; 4 °C extreme | OGJ 2007 (intake at 80 m depth); Rian 2006 |
| Gas inlet T | 40 °C | **[ASUMSI] unsourced.** An unverified search result claimed 27.5 °C (Aker Solutions); not confirmed. |
| Seawater c_p | 3995 J/kg·K | CoolProp MITSW (Sharqawy 2010) |

### Model (step 3)
- Steady-state, lumped, counter-current, constant UA, single phase (gas above cricondentherm −46 °C, CoolProp GERG-2008), no heat loss, no reaction.
- Equations: gas energy balance, seawater energy balance, rate law Q = UA·LMTD. Unknowns: Q, T_out, T_so, ṁ. DOF = 4 − 3 = 1 → seawater flow ṁ (valve).
- Thermo: Peng–Robinson. Δh 1247.2 J/mol vs GERG-2008 1247.7 (−0.04 %); SRK +0.30 %; ideal gas c_p·ΔT is 19 % off. Z ≈ 0.86–0.90.
- LMTD vs 2000-segment distributed model: UA differs 0.5 %.
- Modelling procedure: Seborg, Edgar & Mellichamp Table 2.1. Same structure as Verheyleweghen 2015 §3.1.2 (eqs 3.10–3.12, from Asmar 1991).
- Design: ΔT_sw 8.6 K [ASUMSI] → ṁ 36.3 kg/s, UA 80.9 kW/K. Closure check: T_out 13.000 °C.

### DV / MV / CV (steps 4–6, as presented 4 Dec)
- DV: seawater inlet T, gas inlet T, gas flow. MV: seawater flow ṁ. CV: gas outlet T (and T_so tested as SOC candidate).

### Objective and constraints (steps 7–8)
- J = 0.719·ṁ + 6.99·(T_out − 13) kW. Pump: g·H/η with H 55 m (Coyle & Patel 2005, 50–60 m), η 0.75 [ASUMSI]. k_plant 6.99 kW/K from first-order Taylor expansion of plant power vs NG temperature (Brodal 2019: ~1 %/K for seawater; feed-only effect 0.066 %/K).
- C1: seawater outlet ≤ 15 °C (SFT 2004 discharge permit, condition 3.4). C2: T_out ≥ T_si + 3 K pinch (Brodal 2019 Table 4; ALPEMA 1–3 K). C3: seawater velocity 1.5–4.9 m/s → ṁ 21.8–71.2 kg/s (IOGP S-614). C4: hydrate/dew margin.

### Results (steps 9–12)
- Nominal optimum: ṁ* 30.78 kg/s, J* 24.71 kW, T_out 13.37 °C, T_so 15.00 °C. **C1 active.**
- IPOPT (CasADi, PR in equation form, Z bounded 0.6–1.2) agrees with 600-point grid within 0.073 kg/s. Multistart (5 starts) gives the same optimum. Shadow price of C1: −0.54 kW/K.
- SOC (36 disturbance cases): only T_so is a feasible CV. Setpoint 15.0 → mean loss 0.68, worst 2.12 kW, 36 violations; 14.5 (back-off) → 0.79 / 4.75 kW, 0 violations; 14.0 → 1.74 / 8.02 kW, 1 violation.
- Bottleneck: with a 40 °C inlet, C1 is active almost everywhere, so SOC reduces to active-constraint control. At a 30 °C inlet, 7 of 12 cases are unconstrained and the full SOC method (Verheyleweghen: exact local method, c = Hy) is needed.

## 5. Pak Risvan's feedback, meeting Fri 4 Dec 2026 (as noted by GOY)
1. The MV could be the **feed gas flow**, not only seawater flow.
2. **Seawater is a disturbance.** "Bagaimana mengontrol suhu air laut? Ga bisa... Consider jadi disturbance."
3. Contour map: plot against **T_so**, with the C1–C3 (C4) lines on **one cost-function graph**.
4. The gas temperature going into liquefaction controls the flow to the seawater cooler.
5. Adjust the scenario.
6. Constrained optimisation is the norm.
7. PID built from active-constraint control is optimal.
8. Dynamic model comes later: simple (mass balance, lag).
9. Tuning: SIMC, SimTuning, Ziegler–Nichols.
10. Next equipment: the HX, complex, double stage.
11. Combining two systems needs linearity/decoupling; otherwise build a new cost function.

## 6. Rework list for equipment 1 (done 9 Dec, v3)
- [ ] Clarify with Risvan: "can't control seawater temperature" = inlet T_si (true, DV) or outlet T_so (our CV, controllable through m)? v3 treats T_si as a DV and keeps m as an MV.
- [x] Re-scenario: MVs seawater flow m and gas bypass fraction beta (GOY's choice, 9 Dec); T_si, T_in, throughput, UA as DVs.
- [x] Contour over (m, beta) with C1-C4, and J vs T_so with every constraint line (`v3_figs.py`).
- [x] Dynamic model + SIMC vs Ziegler-Nichols (`v3_dynamics.py`, `equipment/tools/tuning.py`).
- [ ] Source for the 40 C gas inlet: still none (search prompt 9 Dec asked; both answers NOT FOUND). Tested 35-45 C.

**v3 results** (`results/v3_steps.json`, `v3_dynamics.json`):
- basis: 627 101 kg/h (10 328 mol/s = 10.33 x J&S), z 1.81/94.62/2.80/0.77 mol%, out 12 C / 62 bar (Jensen 2003 s2.2), seawater 6 C (Table E.5); design Q 12.737 MW, m 370.7 kg/s, UA 947.4 kW/K; closure exact.
- outlet price from the full plant (`optim/mfc/downstream.py --k 0`, 7-26 C): 109 kW/K at 12 C (75 % basis), nearly linear.
- optimum m 352.98 kg/s, beta 0, C1 active (T_so 15.000), J 264.547 kW, lambda_C1 3.76 kW/K; 5 starts agree; grid 265.43 kW.
- 27 cases: bypass closed in 27, C1 active in 15. T_so 14.5 C by m: mean loss 6.3 kW, worst 18.8, no violation with +-0.5 K sensor error. Bypass holding T_mix 12 C at design m (Risvan pt 4): mean 119 kW, infeasible in 12. The bypass is only an override for a gas lower limit, which the 4-component gas never reaches.
- **sensitivity (decisive):** C1 leaves the active set above an outlet price of 125 kW/K, only 14 % above 109. The price scales with 1/eta: 90 % -> 91 kW/K (C1 active), 60 % -> 136 kW/K (C1 inactive; optimum T_so 14 C at 164 kW/K). The CV stays T_so; its optimal setpoint moves. Design seawater rise 5 K -> C3 min active instead (`results/v3_sensitivity.json`).
- loop T_so -> m: k -0.0236 K/(kg/s), tau 29.4 s (assumed geometry: U 400, 3/4 in Ti tubes), theta 10 s; SIMC Kc -62.3 (kg/s)/K, tauI 29.4 s, Ms 1.59, GM 3.14 (= Skogestad 2003); ZN Kc -100.5, Ms 2.29, 31 % overshoot.

## 7. Next: equipment 2 — NG precooler (two stages), state after steps 1-3
**Design basis: Jensen (2003) NTNU MSc with Statoil** (note: `context/papers/jensen-2003-thesis.md`). Jensen & Skogestad (2006) is kept as the optimisation benchmark (same scripts, basis `js2006`).

### CORRECTION APPLIED 8 Dec: k_down was about 1.9x too high, and three defects followed

**The k_down error.** The document's `k_down = 2.471 MW/K / COP 1.387 = 1782 kW/K` paired two
different populations of streams, both off the same way:

- **Numerator** `2.471 MW/K` was `H_hot` over *all* of NG1B's hot streams, PR included. PR's hot
  side **ends** at NG1B (`LAST['pr'] = 2` in `optim/mfc/mfc.py`; LCHX hot is `ng, lr, sr`), so PR
  carries nothing downstream. The streams that do cross into NG2 are NG 0.797 + LR 0.328 +
  SR 0.970 = **2.103 MW/K**.
- **Divisor** `1.387` was an **NG-only** duty over the LR+SR work while the numerator counted
  every stream. The downstream units cool all of them:
  `(Q_LCHX + Q_SCHX) / (W_LR + W_SR) = 2.254`.

No self-consistent pairing reaches 1782: all/all gives **933 kW/K**, NG-only/NG-only 575, and the
document's all/NG-only 1782. `K_DOWN = 933e3` in `code/steps4_8.py`.

**What that exposed.** Correcting it moved the optimum from the interior onto a constraint, and
everything downstream that had never run at a boundary then misbehaved. Three further defects,
each only visible once the one before it was fixed:

1. **C7 was missing from the NLP.** With J monotone in P_LP the optimum goes to the warm-end
   limit, but only the spline box bounded P_LP, so IPOPT reported `Infeasible_Problem_Detected`.
   C7 (`dew(P_LP) + SH_LP + DT_WARM_MIN <= T1`) is now in `plp_max` and in the NLP.
2. **C7's boundary had zero driving force.** At a zero approach `operate_stage`'s bisection
   converges to a spurious branch instead of failing: at P_LP 4.1000000 bar it returned
   T2 -46.81 C and at 4.1000001 nothing, while a point just outside returned -45.53 C, and that
   wrong value reached `ipopt.json`. C7 now carries `DT_WARM_MIN = 1.0` K, a minimum warm-end
   approach. **This is our assumption, and because C7 is active it helps set the optimum.**
3. **~~J(P_LP) is not unimodal~~ — withdrawn 8 Dec (later).** The golden search produced a negative
   loss, and the "kink" behind it (the pinch apparently jumping from the cold to the warm end
   between 3.90 and 3.95 bar) was an artifact: `dew_T` interpolated the *vapour fraction* between
   property tables on a 0.1 bar grid, and the interpolated fraction reaches 1 only where both tables
   do, so the dew point was a step function of pressure (and, inside a table, of its 0.05 K grid).
   The segment-count test could not see it because the steps were in the pressure tables. Now the
   cold tables are built at the pressure itself and dew/bubble points come from a bisection on T with
   the same flash (`precooler.py`, and the same fix in `04-liquefaction-swhe/code/lchx.py`). With it,
   J along C1 at throughput 0.9 is smooth and strictly decreasing (3.80-4.00 bar, second differences
   < 0.001 MW), and C7 at 1 K approach is 4.011 bar, not 4.000. The scan in `optimum()` stays (it is
   robust either way); the PDF's step 11 check 4 must be rewritten.

**Superseded 9 Dec.** The 8 Dec result (corner C1 + C7, J 48.558 MW, SOC = active-constraint control,
"1.17 MW is the warm-end approach") was built on the linear k_down and the 90 % efficiency. Both are
replaced; see the next subsection. Do not quote the 8 Dec numbers.

### State 9 Dec: full-plant cost, 75 % basis -> interior optimum, C1 only

**Basis.** Compressors adiabatic 75 % (Jensen 2003 p.18 "Det brukes en virkningsgrad på 75 %";
`precooler.ETA = 0.75`, `ETA_JS = 0.90` for anything taken from optim/mfc). Downstream cost
`V_down(T2)` from `optim/mfc/downstream.py --k 2`: T2 held, LR + SR re-optimised, power x 10.107
(NG into NG1B) x 1.2 (90 -> 75 %), quadratic fit `results/downstream_Tng2_plant.json`, slope
1409 / 1427 / 1450 kW/K at -57.7 / -53 / -46.75 C, rms 44 kW. Below -57.7 C the J&S PR low pressure
hits its 2 bar bound (cold side of the march cannot go further): extrapolation there. Linear
k_down = 933 x 0.90/0.75 = **1120 kW/K** kept only as the first-order check (`PRECOOLER_COST=linear`).

**Result** (`results/ipopt.json`, `soc.json`, `sensitivity.json`, `cost_cv.json`, `dynamics.json`):

| | value |
|---|---|
| optimum (IPOPT, 5 starts) | P_MP 8.6999, **P_LP 3.5844 bar**, J_spline 60.1049 MW |
| rigorous at that point | J 60.1048 MW, T1 -21.000, T2 -50.75 C, W_PR 56.89 MW (< 65 MW driver, Brighenti 2007) |
| multipliers | **C1 0.517 MW/K, C7 0.000** -> C1 only |
| scan along C1 (61 pts) | min P_LP 3.576 bar, J 60.1047 MW |
| corner C1 + C7 (4.0114 bar) | J 60.3567 MW (+0.252) |
| Statoil (8.7, 3.3) | J 60.2297 MW (+0.125, 0.2 %) = C7 with dTmin 6 K |
| grid optimum | 60.359 at (8.6, 3.5) |

Why interior: along C1 the PR compressor saving per K of T2 falls (1.83 MW/K at -57.7 C,
1.54 at -53, 1.30 at -47.6) while the downstream cost per K rises slightly (1.41 -> 1.45). They
cross at T2 -50.75 C (1.435 MW/K). The linear 1.12 MW/K is always below the saving -> corner.

**Sensitivity** (`sensitivity.py`): linear k flips corner -> interior between 1250 and 1300 kW/K
(plant slope 11 % above). T1max -25 ... -17 C: P_LP* 3.29 ... 3.93, J 62.64 ... 58.54, C1 always
active. dTmin 0.5-3 K: C7 inactive; 4 K touches at 3.57; 6 K active at 3.30 (= Statoil). Efficiency:
W_PR x1.21 and V_down x1.20 from 90 to 75 %, so the optimum hardly moves (not recomputed at 90 %).

**SOC** (27 cases, loss NaN when a limit is violated): P_LP const 0.1226 / 0.2004 MW (mean/worst),
T2 0.1718 / 0.2728, **F_LP 0.0049 / 0.0118**, W 0.0636 / 0.2450 (11 infeasible), c = Hy
0.0026 / 0.0070 with H = (-0.735, 6.666, -0.00245, 1.2e-8) on (T2, P_LP, F_LP, W). Chosen: F_LP.

**Control** (`dynamics.py`): loop 1 TC T1 -> MP suction PC: k 4.717 K/bar, tau 26.3 s (81.0 + 12.2
MJ/K over 3.540 MW/K), theta 10 s [ASUMSI]; SIMC Kc 0.279 bar/K tauI 26.3 Ms 1.59; ZN 0.457 / 29.4,
Ms 2.27, overshoot 28 %. Loop 2 FC F_LP -> LP suction PC: k -151.5 (t/h)/bar, tau 36.4 s (63.0 +
12.5 MJ/K over 2.077 MW/K), theta 5 s [ASUMSI]; SIMC -0.0240 bar/(t/h) tauI 36.4 Ms 1.59; ZN
-0.0358 / 15.8, Ms 2.51, overshoot 52 %. Inner PC residence 0.63 s. SIMC chosen (ZN overshoot
would push T1 past C1).

**PDF** rebuilt 9 Dec: 12 pages (step 7 and 8 on separate pages, implementation page), figures
`precooler_step9_contour.png`, `precooler_cost_cv.png` (J vs P_LP and F_LP along C1, every
constraint line, plant vs linear cost), `precooler_dynamics.png`. Table 30 entries:
6 Terkonfirmasi / 18 Sebagian / 6 Belum (was 4/14/7 of 25). Most decisive: the downstream cost
(11 % above the flip), then C1's value (0.517 MW/K). The "large SWHE" wording is gone (NG1A/B are
PFHE; Statoil's 3.3 bar matches a ~6 K warm-end approach).

## 8. File map
- `equipment/01-seawater-cooler/seawatercooler-1 to 12.pdf`: the 12 steps, ending with the assumption table (clean version).
- `equipment/01-seawater-cooler/seawatercooler-1 to 12 (panduan).pdf`: same, with red boxes and numbers marking presentation order.
- `equipment/01-seawater-cooler/naskah-presentasi.pdf`: presentation script (Indonesian).
- `equipment/01-seawater-cooler/code/`: `eos.py` (Peng-Robinson), `model_v2.py` (cooler model, steps 1-3), `disturbances.py` (step 4), `constraints_check.py` (step 8), `steps9_12.py` (contour map + IPOPT), `soc_fair.py` (multistart, back-off, 36 disturbance cases). Run from inside `code/`.
- `optim/mfc/`: full MFC plant model in CasADi (operation optimum 10.708 MW).
- `context/papers/`: one note per paper; `papers/`: the PDFs.

## 9. Workflow between agents
- **Claude**: modelling, derivations, code, LaTeX, scripts, final check. Reads and writes W15 and the repo directly.
- **GPT** and **Gemini Neon**: source hunting with exact quotes. Send both the same prompt (below) and compare. Any number that matters needs agreement, or a clear explanation of the disagreement.
- No number enters a document until its quote is checked in the source itself.
- The repo is public; no account connection is needed to read it.

### Search prompt template (copy, fill in [TASK])

```
You are an independent research assistant for a final-year engineering project. Your job is to find and verify numbers from primary sources. You are not here to agree with us: a contradiction or a NOT FOUND is as useful to us as a confirmation.

First line of your answer: your model name and version, today's date, and whether web browsing was on.

STEP 0. Read the context first.
Open the public GitHub repository https://github.com/sundaysiagian/830102726. Read HANDOFF.md in the repository root completely. Then, if you can open them, read context/papers/README.md and equipment/01-seawater-cooler/README.md (a plain-text summary of the finished example, with every number and its status). Only HANDOFF.md is required: if any other file cannot be opened, say which one in the header and continue with the task. Do not stop. From HANDOFF.md, note: the plant (Hammerfest LNG / Snøhvit, System 25, Statoil-Linde mixed fluid cascade), the model boundary, the equipment we are working on (the "Next" section), and the numbers already sourced, so you do not repeat that work. If you cannot open HANDOFF.md, stop and say so. Do not guess what it contains.

STEP 1. The task.
[TASK]

STEP 2. Search in at least three separate rounds, each with a different technique. Do not reuse the same query.
Round A, direct: English keywords (plant name + equipment + quantity + unit).
Round B, Norwegian sources: Statoil/Equinor and Norwegian authority documents (konsekvensutredning, utslippstillatelse, SFT/Miljodirektoratet, Petroleumstilsynet, Stortinget). Search with Norwegian terms (for example sjovann, kjoling, forkjoling, trykk, temperatur, varmeveksler).
Round C, academic: Google Scholar and publisher sites; NTNU theses and NTNU Open (Skogestad, Gundersen and Jaeschke groups); ESCAPE, Gastech and LNG conference papers. Follow citations backward (what the best paper cites) and forward (who cites it).
Round D, industry and standards: Linde Engineering publications on the MFC process and Hammerfest, Aker Solutions, heat exchanger vendors (plate-fin, coil-wound), ALPEMA, API, IOGP, trade press (Oil & Gas Journal, LNG Journal, Hydrocarbon Processing).
After each round, write what you found and what is still missing, then change your terms for the next round. If a round finds the answer, still run the others to cross-check it.

STEP 3. Verify every number.
Open the source itself, not a summary, a search snippet or another AI's answer. For each number give: the exact sentence as written (original language, plus an English translation if needed); author, year, title, journal or publisher; page, table or section; URL or DOI. State whether the value is for Hammerfest/Snøhvit specifically, for MFC plants in general, or for LNG plants in general, and whether it is a measured, design, or simulation/model value. If sources disagree, report all of them; do not pick one silently.

STEP 4. Rules.
- Never estimate, round, interpolate or calculate a value and present it as found. If it is not found, write NOT FOUND.
- Never cite a source you did not open. If you only saw it cited elsewhere, write "cited in [X], not seen".
- Treat the numbers in HANDOFF.md as claims to be checked, not as facts. If a source contradicts one of them, say so clearly.
- No preferred answer. Do not lean towards the values we already use.

STEP 5. Output: one complete LaTeX file.
Your whole answer, after the first line, is ONE complete LaTeX document in ONE code block, ready to save as a .tex file and compile with pdflatex. Use only these packages: inputenc (utf8), fontenc (T1), lmodern, geometry, booktabs, longtable, array, hyperref, xurl. Escape LaTeX special characters (% & _ # $). Put every URL in \url{}. Leave nothing out: this file is the only part of your work we will read.
The document has these sections, in this order:
1. Header: your model name and version, date, browsing on or off, and the task in one sentence.
2. Results: a longtable with columns Quantity | Value found | Exact quote (original language) | English translation | Full citation with page, table or section | URL or DOI | Scope (Hammerfest / MFC general / LNG general) | Type (measured / design / model) | Confidence (high, medium, low) and why. One row per value per source: if two sources give a value, two rows.
3. Contradictions with HANDOFF.md, each with both values and both sources.
4. NOT FOUND: each item, with the queries and sources you tried for it.
5. Search log: for each round (A, B, C, D), every query you ran, word for word, and what came back (useful, nothing, paywalled, could not open).
6. Every source you opened, including those that gave nothing, with full citation and URL.
7. Anything else you noticed that could matter to the task, clearly separated from the results.
```

### [TASK] for the current open question (cold end: SR flow and compressor efficiency, 10 Dec)

```
Plant: Hammerfest LNG (Snohvit, System 25, Statoil-Linde mixed fluid cascade). Cold end: liquefaction exchanger NG2 (plant tag 25-HX-101) and subcooling exchanger NG3 (25-HX-102), subcooling refrigerant (SR) receiver 25-VD-114, SR liquid turbine 25-CT-101. Find:
1. The subcooling refrigerant (SR) circulation rate (kg/h, t/h or mol/s), at design or in operation. Our NG3 model needs about 632 t/h; Jensen (2003, NTNU MSc, Table E.5) lists 463 642 kg/h. Which is right, and is Table E.5's SR row a plant value or a model input?
2. The liquefaction refrigerant (LR) circulation rate. Our model: 523 t/h from the compressor's 42 m3/s inlet volume (Brighenti et al. 2007, LNG Industry, Table 1); Table E.5: 434 t/h.
3. Efficiency of the three refrigerant compressors (precooling, liquefaction, subcooling): isentropic/adiabatic or polytropic, design or guaranteed, and the shaft or motor power at design. Brighenti et al. (2007) part one and part two (LNG Industry, Autumn 2007 and later), Siemens or MAN compressor references, Statoil papers. Jensen (2003) uses 75 % adiabatic as a model value; Jensen & Skogestad (2006) use 90 %. Mosbergvik (2007, OGJ) gives 127 000 kW for all three.
4. The SR pressures: suction (after NG3) and discharge, and the pressure upstream of the SR turbine. (Jensen 2003: about 38 and 3 bar; Havtil 2024: about 43 barg upstream of the turbine, 3.1 barg in 25-VD-114.)
5. The SR composition with its basis (mole or weight). (Jensen 2003 text: 50/40/10 wt% methane/ethane/nitrogen; Havtil 2024: 53/35/11 % without a basis.)
6. The NG/LNG temperature between NG2 and NG3 at design. (Mosbergvik 2007: liquefaction to -80 C; our model -78.6 C.)
```

## 10. Starting a new chat
Paste: "Read HANDOFF.md in https://github.com/sundaysiagian/830102726 (or W15) first, then do the Next task in section 10."

**Next task: settle the cold-end SR flow (decision for GOY, section 13), then presentation scripts
(equipment 1 v3, 4 and 5), then the website.**

**Equipment 4, state 10 Dec (NG3 cost).** `code/steps9_12.py` (default fit `results/downstream_ng3model.json`,
written by `equipment/05-subcooling-swhe/code/fit_ng2_cost.py`; `LCHX_FIT_FILE` switches to the `optim/mfc` fit),
`code/dynamics.py` (`LCHX_CV=W`), `code/fig_eq4.py`, `code/annotate_lchx.py`.
- Cost: SR power at NG3's optimum vs NG3 inlet, cubic, rms 7 kW, -81 ... -74 C; slope 2.36 / 2.83 / 3.26 /
  3.91 / 4.29 MW/K at -81 / -78.6 / -77 / -75 / -74 C; W_SR 63.44 MW at -78.6, 65 MW at -78.07 C.
- New constraint C7: W_SR <= 65 MW (SR motor), reached at P_low 2.046 bar. Throughput limit 1.016 at 2 bar.
- Optimum P_low 2.000 bar (C1), J 31.4617 MW, T_out -78.61, W_LR 31.48, W_SR 63.43; IPOPT (3 starts) and
  golden search agree; dJ/dP_low 13.7 MW/bar. dTmin no effect (approach 8.02 K).
- Cost sensitivity: NG3 cubic/quadratic -> 2.0 bar; optim/mfc -> 2.775 bar (C5'); linear 0 -> 2.775 (C5'),
  500/1000/1460 kW/K -> 2.279/2.134/2.091 (C7), >= 1750 -> 2.0 (C1). Flip ~1.7 MW/K; NG3 and 44 bara
  slopes are above it.
- SOC, 27 cases: 12 C1, 4 C6 (W_LR 32 MW; T_in -50 C or SR x1.1), 11 no feasible point (throughput 1.1:
  C7; throughput 1.0 with T_in -50 and SR >= 1: C6 vs C7). Single CVs: P_low 0/0 (4 infeasible, C6),
  T_out 0.996/1.752, F_LR 0.418/0.783 (13), W 0.190/0.293 (13), dTw 1.490/4.200 (8). Structure:
  P_low setpoint = max(2.0 bar, W_LR controller at 32 MW), loss 0. C7 goes to the plant feed.
- Override loop: k dW_LR/dP_low -20.29 MW/bar, tau 51.5 s, theta 10 s; SIMC Kc -0.127 bar/MW, tauI 51.5,
  Ms 1.59; ZN -0.194 / 31.1, Ms 2.43, overshoot 45 %. SIMC.
- Scale check: PR 56.89 + LR 31.48 + SR 63.44 = 151.8 MW at 75 % vs 127 MW (Mosbergvik 2007); 90 % -> 126.5.
- The 9 Dec (night) result on the optim/mfc cost (2.775 bar on C5', T_out + dTw selector) is history:
  `context/decisions.md`.

Tooling note: `equipment/tools/annotate.py` still carries its generic seawater defaults. The precooler now has its own driver, `equipment/02-precooler/code/annotate_precooler.py`: same box-and-number logic, anchors per page, and it fails loudly listing every anchor it could not place rather than silently skipping one. Equipment 4 and 5 have their own copies (`annotate_lchx.py`, `annotate_schx.py`).

## 11. Equipment 4 — liquefaction SWHE NG2 (LCHX), state after steps 1-3

Code `equipment/04-liquefaction-swhe/code/lchx.py`; numbers `results/lchx_steps1_3.json`;
figure `lchx_step3_composite.png`; source hunt `research/04-liquefaction-swhe/` (GPT-6 and
Gemini 4 Neon, 7 Dec); plant-side quotes `context/papers/hammerfest-plant-sources.md`.

### Why 4 and 5 are NOT merged (decided 7 Dec, GOY)

The 2+3 merge rested on one fact: NG1A and NG1B boil the **same PR into one compressor
train at two suction pressures**, so `W_PR(P_MP, P_LP)` cannot be split. That does not
carry over to the cold end:

- NG2 and NG3 are **distinct exchangers**: two spiral-wound units, 22 m and 27 m high,
  both almost 5 m diameter (OGJ 2007); "2 units for Snøhvit LNG" (Linde, Schier 2014).
- They run **separate refrigerants on separate compressor trains**: the liquefaction
  train is one casing, 6 impellers, 32 MWe; the subcooling train is tandem casings,
  65 MWe (Bernocchi et al. 2007). Given the interface temperature, `W_LR` and `W_SR`
  **are** additive.
- The series coupling (SR cooled inside NG2; NG entering NG3 at NG2's outlet) is what
  step 7's `k_down` price already handles, as it does between the precooler and NG2.

### Structure — now confirmed from two independent sources

LCHX hot: NG, LR (high pressure, liquid), SR (high pressure). LCHX cold: LR boiling at one
pressure. PR has already left the hot side; SR continues into NG3.

- Heiersted (2002, Gastech, Statoil): the sub-cooling cycle is "further cooled in heat
  exchangers E1A, E1B, E2 and E3, expanded in liquid turbine X1 and used as refrigerant in
  subcooler E3" — so **SR is cooled inside NG2 (= E2)**.
- Jensen & Skogestad (2006) Figure 2(c) "NG2" plots exactly four curves: NG, LIQ, SUB,
  LIQcold.

This was the one structural claim the model rested on without a source. It is now sourced.

### The data problem, and what closes the model

**Jensen (2003) Table E.5 stops at NG1B.** There is no plant stream table for NG2. From the
plant basis we keep: the NG and SR flows, the -53 C inlet, and the Table E.1 compositions
(the LR composition 90/5/5 wt% ethane/methane/propane was checked at source).

LR is a closed cycle, so the evaporating flow equals the circulating flow. **Two independent
plant data fix that flow and they disagree by 20 %:**

| | LR flow | NG2 outlet | shaft | driver loading |
|---|---|---|---|---|
| **Nominal — compressor, 42 m3/s** (Bernocchi 2007) | **523 t/h** | **-78.6 C** | 26.2 MW | 82 % (96 % on their own head) |
| Cross-check — Table E.5 LR row | 434 t/h | -73.9 C | 21.8 MW | 68 % |

**Decided 7 Dec (GOY): the nominal closes on the compressor.** Three plant-side data agree
there: OGJ 2007 says the plant liquefies to **-80 C** (we get -78.6 C, within 1.4 K); the
driver is **32 MWe** (we get 26.2 MW on 90 % isentropic, 30.8 MW via Bernocchi's own
170 kJ/kg head at 80 % polytropic); and `P_low = 2 bar` is exactly J&S's active lower bound.

The datum that disagrees is Table E.5's LR row — and **the precooler document already found
Table E.5 short of the PR its hot streams need by 25-35 %.** This is the same defect, found
again from a completely independent source (the compressor OEM, not our own energy balance).
Worth saying plainly in both PDFs.

Honest caveat: on *per kmol/s* compressor power the cross-check is the better match to J&S
(2.157 vs their 2.128 MW; the nominal gives 2.595 MW). Both of those are model quantities at
a smaller optimum, while the nominal matches the plant's own hardware. Keep the comparison in
the PDF rather than hiding it.

### Why not Jensen's "ca. 4 bar"

Jensen (2003) 3.1 says the LR "trykkavspennes (til ca. 4 bar)" before evaporating in NG2
(checked at source). We do not use it, for three reasons:

1. At 4 bar the Table E.1 mixture dews at **-55.5 C**, so with any superheat the cold stream
   leaves NG2 warmer than the -53 C hot inlet: no feasible exchanger. Even at zero superheat
   the warm end is only 2.5 K.
2. Filling the compressor's 42 m3/s at 4 bar needs **2.3 x** the Table E.5 LR flow.
3. The same section's other approximate pressure, PR "ca. 21 bar", was **already shown
   impossible** in the precooler document (PR is 48 % vapour there, not liquid). Jensen's
   precise pressures (PR 8.7 / 3.3 bar) hold; his "ca." ones do not.

### Nominal numbers (P_low 2.0 bar, 10 K superheat)

| Quantity | Value |
|---|---|
| Common hot outlet | **-78.60 C** (194.55 K) |
| Duty | 71.59 MW — NG 38.60, SR 25.02, LR 7.97 |
| LR flow | 522.6 t/h (1.20 x Table E.5) |
| UA | 6.698 MW/K |
| Pinch | 8.00 K at the **warm** end, with a second near-minimum at about 75 % of duty |
| Cold end gap | 13.11 K |
| LR after the valve | -91.71 C, vapour 0.098; to the compressor at -61.00 C |
| NG phase | vapour 1.000 -> 0.000, fully liquefied in NG2 |
| SR phase | 0.745 -> 0.260, finishes condensing in NG3 |
| Shaft | 26.23 MW, discharge 63.3 C at 90 % (7 Dec); **31.48 MW, discharge 80.2 C at 75 %** (9 Dec, `python3 lchx.py`; `results/lchx_steps1_3.json` is still the 7 Dec 90 % file) |

### The trade-off for steps 4-8

Raising `P_low` always saves compressor work, so there is **no interior optimum**: the limit
is the exchanger. Two things bind as `P_low` rises — UA climbs steeply, and the cold outlet
(dew + superheat) approaches the -53 C hot inlet, which is what makes 3 bar and above
infeasible at this inlet temperature. With UA fixed at design, **the UA constraint is
active** and sets `P_low`, the analogue of the precooler's C1.

### Assumptions to carry into the PDF

[B1] each hot stream at inlet - 1.25 bar; [B2] all hot streams leave at one temperature;
[B3] one UA on the composite curves; [B4] cold LR enters after an isenthalpic valve from the
hot LR outlet and leaves 10 K superheated (J&S constraint, no plant value — note the plant's
own PR superheats differ, 1.8 K and 11.1 K). Also unsourced for NG2: heat-transfer area or
UA, minimum approach, shell count, measured pressure drop and outlet pressure. SR high
pressure stays 38 bar (Jensen text) against 43 barg at the cold end (Havtil) and 47.3 bar in
our MFC model.

## Steps 4-8 (7 Dec)

Code `code/steps4_8.py`; numbers `results/lchx_steps4_8.json`. Operation mode: UA fixed at
the design value 6.698 MW/K, so the common hot outlet follows from the MV and the disturbances.

**Step 5, the MV.** One only: the LR low pressure. The LIQ cycle has a single boiling level
(`CYC['lr'] = ['Ph','Pl']`), unlike PR's two, and the high side is set by the seawater
condenser. Feasible range **2.00 to 2.85 bar**.

**Step 7, the objective.** `J = W_LR + k_down (T_out + 78.60)`, with k_down derived here,
not assumed: heat per K carried by NG + SR out of NG2 is **2.384 MW/K**; the NG3 duty to
reach -155 C is 91.6 MW against an SR compressor of 46.7 MW at plant scale, so the SUB
cycle's ratio is 1.959, giving **k_down = 1217 kW/K**.

**Step 4, disturbances** (nominal MV, UA fixed):

| Disturbance | T_out (C) | J (MW) | dJ (MW) |
|---|---|---|---|
| nominal | -78.60 | 26.23 | - |
| throughput 90 / 110 % | -79.92 / -77.41 | 22.98 / 29.18 | -3.25 / +2.95 |
| inlet -56 / -50 C | -78.57 / -78.60 | 23.91 / 28.52 | -2.32 / +2.29 |
| SR flow 90 / 110 % | -79.04 / -78.19 | 25.13 / 27.28 | -1.10 / +1.05 |

Throughput is strongest. The inlet temperature is the precooler's own outlet, so the
precooler's disturbances propagate straight into this unit. SR flow matters at about 1 MW
per 10 %, which is the cost of carrying another cycle's refrigerant through NG2.

**Step 8, constraints.** C1 `P_low >= 2 bar` (J&S 2006) - at the nominal it sits **on** the
bound. C2 superheat `>= 10 K` (J&S). C3 positive gap everywhere. C4 `UA <= 6.698 MW/K`.
C5 the cold outlet must stay below the -53 C inlet: `dew(P_low) + superheat <= T_in`. **C5 is
what bounds the MV from above**, at 2.85 bar, where the warm-end gap is only 0.40 K; with a
1 K minimum approach the MV stops at 2.75 bar (T_out -71.25 C).

### The result that must be settled before steps 9-12

With k_down = 1217 kW/K, `J` falls monotonically from 26.23 MW at 2.0 bar to 14.61 + the
price at 2.85 bar: **no interior optimum, the answer sits at the C5 feasibility edge.**
But the break-even is close:

| k_down (kW/K) | basis | optimum | sits at |
|---|---|---|---|
| **1217** | ours: 2.384 MW/K / COP 1.959 (SUB only) | 2.85 bar, -70.4 C | feasibility edge |
| 1420 | break-even, J flat | 2.80 bar | interior |
| 1719 | same dH/dT, the precooler's COP 1.387 | 2.00 bar, -78.6 C | lower bound |
| 1782 | the precooler document's own k_down | 2.00 bar, -78.6 C | lower bound |

**The sign of the answer flips at 1420 kW/K, and ours is only 14 % below it.**

**Settled 8 Dec.** The SUB-cycle ratio was recomputed consistently from `optim/mfc`'s own
saved point, which already stores a duty per section: `COP_SUB = Q_SCHX / (W_SR1 + W_SR2) =
8.997 / 4.625 = 1.945`, so **k_down(NG2) = 2.384 / 1.945 = 1225 kW/K**, against the 1217 we
had. The mixed basis was not the problem, and **the equipment 4 conclusion stands**: 1225 is
14 % below the 1420 break-even, so J falls monotonically and the optimum sits at the C5
feasibility edge, near 2.75-2.85 bar.

### Open, worth one more look

- Havtil's section 4.1 (pp. 9-14) was truncated for both research assistants; it holds the
  real plant tags (25-HX-101 = SR recondensed against the liquefaction circuit, 25-HX-102,
  25-VD-114). Reading those pages locally would tie our NG2/NG3 labels to plant tags.
- IEAGHG (2019) puts an expander and scrub column *before* liquefaction, which conflicts with
  section 7's note that the expander sits after NG2/NG3. Worth resolving before the PDF.

## 12. Audit, 8 Dec (baseline: equipment 1 PDF + Pak Risvan's 4 Dec feedback)

**What is at or above baseline.** Precooler: merge reasons stated with evidence; 6 boxed quotes (same as eq. 1); published data checked and the shortfall shown; corrections caught and documented (k_down, C7, non-unimodal J); SOC result (active-constraint control) matches feedback points 6-7. Equipment 4: sources verified, 4/5 split argued from plant facts.

**What is below baseline (fix before presenting):**
1. **The decisive numbers are unsourced.** Eq. 1's active constraint (T_so <= 15 °C) was Terkonfirmasi (SFT permit). The precooler's optimum sits on C1 (T1 <= -21 °C, Statoil stream value used as a limit) and C7 (1.0 K warm-end approach): both **Belum**, and they set the answer. Status counts: eq. 1 7/11/8 (Terkonfirmasi/Sebagian/Belum), precooler 4/14/7. Not too many assumptions; the wrong ones are decisive.
2. **The answer flips with k_down.** Eq. 2 moved from interior to corner when k_down went 1782 -> 933 (the 1782 was an error in the first chat); eq. 4 flips at 1420 with 1217 sitting 14 % below. A linear price that decides the structure is exactly Risvan's point 11: when the parts are not decoupled, build a new cost function. `optim/mfc` can supply it: plant power with Tng1/Tng2 fixed and the rest re-optimised (as `lossmap.py` does, about 60 s per point).
3. **Interfaces do not match between equipment.** Eq. 1 uses J&S composition, 1000 mol/s, gas out 13 °C, seawater 5 °C; eq. 2 uses Jensen (2003) composition, plant flow, gas in 12 °C; Table E.5 has seawater 6 °C. Outlet of one equipment must equal inlet of the next.
4. **Risvan's 4 Dec requests are still open** (section 6 untouched): re-scenario for eq. 1 (feed-gas bypass MV, seawater as DV), contour in CV space (J vs T_so, and for eq. 2 J vs T2 with T1 held at its limit) with every constraint line on one plot, PID pairing for the active constraints, simple dynamic model + SIMC vs Ziegler-Nichols tuning.
5. Smaller: IPOPT runs on a spline surrogate (flagged; acceptable for 2 MVs at a corner); compressor discharge 58 vs 76 °C unexplained; no search prompt was issued for the decisive limits (C1, C7, k_down basis).

**Fix order:** (a) search prompt for C1, C7 and the compressor data; (b) replace k_down by the full-plant cost from `optim/mfc` for eq. 2 and eq. 4, keep k_down only as the first-order check, show the optimum against the limit values (C1, C7) as sensitivity; (c) one data basis from feed to LNG (Statoil/Jensen 2003, J&S as benchmark) and redo eq. 1 on it together with the section 6 rework; (d) CV-space contour figures; (e) PID pairing + first-order dynamic model + SIMC for eq. 1 and eq. 2; (f) rebuild both PDFs, then continue eq. 4.

**Fix order status, 9 Dec.** (a) done: answers in `research/02-ng-precooler/*-2026-12-09*.tex`, verified items in `context/papers/hammerfest-plant-sources.md` ("Verified 9 Dec"). (b) done for eq. 2 (section 7); eq. 4 march `optim/mfc/downstream.py --k 3` running (warm side at 0.125 K steps), fit and rerun pending. (c) done: eq. 1 v3 on the Jensen 2003 basis, compressors 75 %. (d) done for eq. 1 (`v3_cost_vs_Tso.png`) and eq. 2 (`precooler_cost_cv.png`). (e) done for eq. 1 and eq. 2. (f) both PDFs and guides rebuilt; eq. 4 next.
Status counts after the rework: eq. 1 10/10/11 (was 7/11/8), eq. 2 6/18/6 (was 4/14/7).

## 13. Equipment 5 — subcooling SWHE NG3 (SCHX), state 10 Dec

Code `equipment/05-subcooling-swhe/code/`: `schx.py` (model, closure, steps 1-3), `steps4_12.py`
(steps 4, 9, 10, 10b, 11, 12, `cost`, `sh`), `fit_ng2_cost.py`, `dynamics.py`, `fig_eq5.py`,
`annotate_schx.py`. Results `results/*.json`. Sources: `research/05-subcooling-swhe/` (GPT-6, Gemini,
9 Dec); verified quotes in `context/papers/hammerfest-plant-sources.md` ("equipment 5").

- Structure (Havtil 2024 §4.1, quote): SR from receiver 25-VD-114 (3.1 barg, -157 C) to the shell side
  of 25-HX-102 (NG3); turbine 25-CT-101 / valve 25-PV-1282B. Jensen 2003: SR "omlag 38 og 3 bar".
- Closure: SH 10 K + compressor 42 m3/s (Brighenti 2007): P_low 3.076 bar, SR 632 t/h, cold SR in
  -157.23 C, UA 13.52 MW/K, Q 104.98 MW, W 63.57 MW (two stages, Pm 10.88 bar, 75 %). Table E.5 SR flow
  (464 t/h) is infeasible in NG3; J&S 2 bar needs 64.9 m3/s.
- Optimum: only C1 (T_LNG -155 C) active, multiplier 2.27 MW/K. Along C1: SH* 11.72 K, P_low 3.0535 bar,
  SR 626.5 t/h, W 63.440 MW (design SH 10 K: 63.560). The minimum sits at a kink where the smallest
  approach moves from near the cold end to the warm end; C4 (1 K) bound at SH 12.55 K.
- Sensitivity: T_LNG limit -157 ... -153 C -> W 67.92 ... 59.27 MW; colder than -155.7 C exceeds 65 MW.
  dTmin >= 1.84 K: no feasible point (design approach 1.83 K).
- SOC (27 cases: throughput 0.90/0.95/1.00 x T_in -80/-79.3/-78.6 x T_ic 8/12/16): SH 0.0032/0.0084
  (15 infeasible, C4), tco 0.0092/0.0239 (9, C4), dTw 0.0082/0.0239 (3, C2), F_SR (24, C2), ratio
  0.0058/0.0099 (18, C2), SH 10 K 0.0585/0.1234 (0). Chosen: dTw -> F_SR with SH >= 10 K override
  (min-selector), 0.0083/0.0239, override in 3. Nullspace not used (optimum at a kink).
- Pairing T_LNG -> P_low, dTw -> F_SR, RGA 0.80. k1 5.262 K/bar, k2 0.230 K/(t/h); tau 105 s (221 t
  metal [ASUMSI] x 650 J/kgK [ASUMSI] / 1.368 MW/K), theta 10 s. SIMC Kc 0.997 bar/K and 22.8 (t/h)/K,
  tauI 80 s, Ms 1.61; ZN Ms 2.59, overshoot 57 %. SIMC.
- NG2 cost (step 7): W_SR at NG3's optimum vs T_in, -81 ... -74 C: 57.26 ... 79.56 MW (`ng2_cost.json`).
- Table 24 entries: 5 Terkonfirmasi / 9 Sebagian / 10 Belum (equipment 1: 10/10/11). Weaker than eq. 1.

### Open decision: one SR flow for the cold end

NG2 (equipment 4) carries the Table E.5 SR flow, 464 t/h; NG3 needs 632 t/h to close. With 632 t/h in
NG2 at 2 bar (`04-liquefaction-swhe/results/probe_sr632.json`): T_out -77.20 C, LR 561 t/h (about
45 m3/s, above 42), W_LR 33.8 MW (> 32), and NG3 at -77.2 C would need about 67-68 MW (> 65). So at 75 %
the cold end does not close with both motors and both 42 m3/s volumes. The total power check (151.8 vs
127 MW) points to a higher efficiency (about 90 % gives 126.5 MW), and at that efficiency both motors
have room. Options: (A) keep each equipment on its own closure and flag it (current state); (B) one
cold-end closure for NG2 + NG3 with one SR flow, solving P_low(LR), P_low(SR), both flows and the
interface temperature together, with the efficiency as the stated sensitivity. Recommended: B.


## 14. Integrated model v0.9 (15 Dec) — superseded by §15 (model v10)

Folder `model/v09/` (on top of the independent build `model/gpt-v0.8/`, which is unchanged). Read
`model/v09/README.md` first; `model/v09/EQUIPMENT_12_STEPS.md` has Risvan's 12 steps per equipment
(C1, C2+C3, C4, C5, C6, C7, C8–C10, C11), every number generated from `model/v09/results/`.
Figures: `model/v09/figures/` (cost against each variable with the constraint lines, NG setpoint grid,
PR discharge scan, ratio-control schematic). Audit of v0.8: Claude Docs "Independent audit of MFC-25
v0.8"; its F2 was corrected on 15 Dec (the 21 bar PR / 4.1 bar SR levers are physically forced, not
savings).

- Basis: PR EOS (v0.8 fit), superheat floors A 2 K, B/L/S 10 K (sourced), areas re-sized at a 3 K
  design pinch, operating floor 2 K, ηs 0.82 [ASUMSI], J03 E.5 feed 627 101 kg/h.
- Nominal optimum 125.84 MW (OGJ 127 MW for 4.3 Mt/yr; bases differ, see README). Active: ANG superheat
  2 K, BNG and BMR superheat 10 K; two unconstrained degrees of freedom.
- PR discharge free: 24.6 bar, −2.06 MW, PR condenser at capacity (capacity assumed).
- Limits: feed +9.7 %, seawater 8.5 °C at full feed, xC2 down to 0.0531.
- Operating windows are narrow (LR/NG −0.35/+0.78 %, SR/NG −0.32/+1.30 %): area equations plus 1 K
  slack between design pinch and floor. These circulation-to-feed ratios are not self-optimising
  (infeasible with ±1 % flow error). Note: v0.9's R1/R2/R3 are NOT the reviewed FF-1/FF-2/FF-3
  make-up design (AGENTS.md §4); the ratio-control design is open.
- Re-check 15 Dec (AGENTS.md §6, P1–P12): v0.9 is a cross-check, not yet the defensible basis
  (SLSQP not IPOPT, no 2-D contour or multistart, no benchmark run, DOF not mapped to J&S 2006,
  SOC noise tighter than Verheyleweghen & Jäschke, objective in MW only).
- SOC result (provisional): Pm 25.33 bar a and subcooler warm-end approach 2.40 K (back-off), worst
  loss 20.9 kW over 8 disturbances with ±0.3 K approach error; fails at the benchmark noise level
  (1 °C). Same CV as equipment 5 (10 Dec).
- Regulatory layer: bundle outlet temperatures → refrigerant flows; ANG SH → pA, BNG SH → pB,
  BMR SH → pL, subcooler approach → pS, Pm; gain matrix lower triangular (RGA = I); SIMC.
- GERG-2008: 122.51 MW, R1 +1.0 %, R2 −5.7 %; the PR optimum is infeasible on GERG properties.
- The single-equipment PDFs for equipment 2–5 used per-equipment closures (75 % efficiency, Jensen
  basis). Where they differ from v0.9, v0.9 is the integrated basis; say so in the document rather
  than mixing numbers.

Rerun: `model/v09/README.md`, Files table (venv as `model/gpt-v0.8/requirements.txt`).

## 15. Model v10 (15 Dec) — current basis for the B200–B300 document

Folder `model/v10/`. Read `model/v10/STATUS.md` first: every number there is generated from
`model/v10/results/*.json` by `status.py`. Rebuild everything with `python -I model/v10/run_all.py`
from the repository root (venv: `model/v10/requirements.txt`; about 8 min).

- Method chain as AGENTS.md §5: VH2015 reproduced (COP 1.341870 vs 1.342); J&S 2006 bracketed
  (strict replay 10.551 MW, site basis 10.860, area-limited re-optimisation 10.796, all twelve
  published active constraints forced 11.161, against 10.896 MW); then Hammerfest scale.
- Phase-regime correction (15 Dec, `regime.py`): the first v10 optimum held the SR at its bubble
  point at the LCHX outlet (a fixed two-phase block at vV = 0). Regime switching gives the corrected
  optimum; a regime-free complementarity flash gives the same point within 4.6 USD/h.
- Mode I: 139.82 MW, 18,259.21 USD/h; motors PR/LR/SR 58.11/32.00/54.03 MWe; 14 active constraints
  (two are node guards of the phase regime), 2 free directions. ηs 0.90 gives 127.1 MW (OGJ 127 MW).
- Verification: 30/30 multistarts, seven 21 × 21 sections with the optimum at the best point.
- SOC: region-based (selectors, H per region), 29/29 cases feasible with benchmark noise, maximum loss
  3.47 USD/h; back-off on measured active constraints costs about 400–545 USD/h, most of it the LNG
  temperature (248 USD/h per K). Near-active sr.Pl and SCHX approach need extra margin (STATUS §5).
- Ratio control: make-up balance result in AGENTS.md §4.
- Superseded: the 142.597 MW / 18,621.97 USD/h numbers in `model/v10/docs/*.md` and in the handover
  report.

