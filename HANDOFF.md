# HANDOFF — TA2627.01.038 LNG Control (W15)

Read this first in every session (Claude, GPT, Gemini Neon). Update it after every milestone.
Last update: Mon 7 Dec 2026, 16:45 WIB.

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
| 1 | Feed gas seawater cooler (`swcooler`, NG part) | `equipment/01-seawater-cooler/` | Done, presented 4 Dec. Assumption table added (page 9, 26 entries). Rework needed (Section 6). |
| 2+3 | **Precooler NG1A + NG1B, merged** (NG + PR liquid + LR + SR hot, PR evaporating at two pressures) (`pfhe`) | `equipment/02-precooler/` | **Done 7 Dec, but NEEDS A CORRECTION before it is presented** (k_down, see section 7). Merged model steps 1-12 computed (`code/precooler.py`, `code/steps4_8.py`, `code/steps9_12.py`, `results/*.json`, figures `precooler_step3_composite.png`, `precooler_step9_contour.png`); NG-only check in `ng-only-check/`. 1-12 PDF written: `precooler-1 to 12.tex/.pdf` (10 pp, Indonesian) — page 1 gives the three merge reasons, both figures embedded, assumption table (24 entries) at the end. Guide copy `precooler-1 to 12 (panduan).pdf`. Rerun of `precooler.py`/`steps4_8.py` confirms the section-7 numbers. |
| 4 | Liquefaction SWHE NG2 (`lchx`) — multistream: NG + LR + SR hot, LR boiling | `equipment/04-liquefaction-swhe/` | **In progress.** Steps 1-3 done (`code/lchx.py`, figure `lchx_step3_composite.png`, `results/lchx_steps1_3.json`), see section 11. Next: steps 4-8. |
| 5 | Subcooling SWHE NG3 (`schx`) — multistream: NG + SR hot, SR boiling | `equipment/05-subcooling-swhe/` | Not started. **Kept separate from 4** (decided 7 Dec, section 11). |
| 6 | Refrigerant seawater coolers and PR condenser (`swcooler`, refrigerant part) | `equipment/06-ref-sw-coolers/` | Not started (reuses model of #1) |
| 7 | Refrigerant compressors PR/LR/SR (`compressor`) | `equipment/07-compressors/` | Not started |
| 8 | JT valves and level valves (`jtvalve`) | `equipment/08-valves/` | Not started |
| 9 | Liquid expanders (`expander`) | `equipment/09-expanders/` | Not started |
| 10 | Drums and flash separators (`drum`) | `equipment/10-drums/` | Not started |
| 11 | Ratio control, refrigerant make-up FF-1/2/3 (`takeoff`) | `equipment/11-ratio-control/` | Not started |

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

## 6. Rework list for equipment 1 (not started)
- [ ] Clarify with Risvan: "can't control seawater temperature" = inlet T_si (true, DV) or outlet T_so (our CV, controllable through ṁ)?
- [ ] Re-scenario: feed gas flow (or a gas bypass around the cooler) as MV option; seawater (T_si, possibly ṁ) as DV.
- [ ] Redraw contour: J vs T_so with C1–C4 lines on one plot.
- [ ] Dynamic model: first-order lag + mass/energy balance; tune PID with SIMC, compare Ziegler–Nichols.
- [ ] Find a source for the 40 °C gas inlet, or replace it.

## 7. Next: equipment 2 — NG precooler (two stages), state after steps 1-3
**Design basis: Jensen (2003) NTNU MSc with Statoil** (note: `context/papers/jensen-2003-thesis.md`). Jensen & Skogestad (2006) is kept as the optimisation benchmark (same scripts, basis `js2006`).

### CORRECTION NEEDED: k_down is about 1.9x too high (found 8 Dec)

The document's `k_down = 2.471 MW/K / COP 1.387 = 1782 kW/K` pairs two different
populations of streams, and both halves are off in the same direction:

- **Numerator** `2.471 MW/K` is `H_hot` over *all* of NG1B's hot streams, PR included. PR's
  hot side **ends** at NG1B (`LAST['pr'] = 2` in `optim/mfc/mfc.py`; LCHX hot is `ng, lr, sr`),
  so PR carries nothing downstream. The streams that do cross into NG2 are NG 0.797 +
  LR 0.328 + SR 0.970 = **2.096 MW/K**.
- **Divisor** `1.387` is an **NG-only** duty (`Q_ng` at 1 kmol/s) over the LR+SR work, while
  the numerator counts every stream. The downstream units actually cool all of them:
  `(Q_LCHX + Q_SCHX) / (W_LR + W_SR) = 13.924 / 6.178 = 2.254`.

No self-consistent pairing reaches 1782: all/all gives **930 kW/K**, NG-only/NG-only gives
575 kW/K, and the document's all/NG-only gives 1782. The right one is **930 kW/K**.

**What it changes.** Re-scanning stage B in operation mode at P_MP 8.7 bar:

| k_down | optimal P_LP | T2 | J* | J at Statoil 3.3 bar | gap |
|---|---|---|---|---|---|
| 1782 (document) | 2.30 bar | -61.86 C | 47.10 MW | 49.73 MW | 2.63 MW |
| **930 (correct)** | **4.10 bar** (edge of the scan) | **-46.81 C** | 48.46 MW | 49.73 MW | **1.27 MW** |

The optimum crosses to the **other side of the Statoil operating point**: the document says
run colder than Statoil, the corrected number says run warmer. The gap roughly halves. This
touches the PDF's steps 7, 9, 10, 11 and 12 and assumption-table entry 20, so the IPOPT
point, the contour figure and the SOC setpoints all have to be redone. Note 4.10 bar was the
edge of the scan, so the true optimum may lie beyond it: widen the range when redoing.

Equipment 4 is unaffected: its k_down was derived with the matched pairing from the start
(2.384 MW/K / COP_SUB 1.945 = 1225 kW/K, section 11).

- Steps 1-2 (`code/steps1_2.py`): NG 12 -> -21 °C in stage MP (1000 mol/s), -27 -> -53 °C in stage LP (978.6 mol/s: the separation column between the stages removes 2.14 % of the mass and the gas enters stage LP 6 K colder). Pressures 61.5 -> 61.0 -> 60.5 bar [J&S 0.5 bar per stage; the column's pressure drop unknown]. Duty 1.659 + 1.954 MW. 4.6 % liquid at the LP outlet (4-component surrogate; real gas has C4+).
- PR: 65/35 wt% C2/C3 = 73.14/26.86 mol%, at 8.7 bar (MP) and 3.3 bar (LP). Plant PR streams: MP -24 -> -9 °C (enters 31.5 % vapour, leaves 1.8 K superheated); LP -55 -> -27 °C (enters 14.7 % vapour, leaves 11 K superheated). Peng-Robinson reproduces these: the data are consistent.
- **Multistream finding:** in an NG-only stage LP the PR cannot leave at -27 °C (0 K gap at the warm end, NG enters at -27 °C): in the plant the PR is heated by the other hot streams entering at -21 °C. So NG1A/NG1B are multistream exchangers (NG + three other hot streams), consistent with Table E.5. For the NG-only model the LP PR outlet is set to -30 °C (3 K below the NG inlet) [ASUMSI]; UA moves 403-422 kW/K between dew point and -30 °C. Merging equipment 2 and 3 into one multistream model per stage is an open question.
- Step 3 (`code/model.py`): design UA MP 168.9 kW/K (pinch 3.0 K, cold end), LP 422.0 kW/K (pinch 2.0 K, cold end; NG starts condensing at -47.8 °C, 71 % of the LP duty). One-LMTD would be off by +6 % (MP) and +88 % (LP). Closure: -21.000 / -53.000 °C. Per 1000 mol/s; the plant flow is 174 kg/s, 9.7 times larger, so plant UA and duty are 9.7 times these.
- Response at fixed UA (PR in at fixed vapour fraction, out at fixed superheat): P_MP 8.1 / 8.7 / 9.3 / 9.9 bar gives -23.3 / -21.0 / -18.8 / -16.8 °C after MP; at 7.5 bar stage LP becomes infeasible (gas enters colder than the PR outlet spec). P_LP 2.9 / 3.3 / 3.7 bar gives -56.0 / -53.0 / -50.1 °C. NG flow ±10 % moves outlets < 0.7 K; NG inlet ±2 K moves them < 0.05 K.
- **Merging equipment 2 + 3 (7 Dec, agreed with GOY):** one multistream precooler per stage, because the gas and the three refrigerant streams share the same boiling PR at the same two pressures, so their costs are coupled and cannot be added. Stream identities (Jensen 2003, p.22 §4.6 and p.10 §3.1): 1 = PR cold (evaporating), 2 = NG, 3 = PR liquid (hot, 'Forkjøler'), 4 = liquefaction refrigerant ('Mellomkjøler', condenses in NG1B, HP about 20 bar), 5 = subcooling refrigerant ('Etterkjøler', HP about 38 bar in the thesis; Havtil 2023 report: about 43 barg at -151 °C, 53/35/11 % C1/C2/N2). The expander is after NG2/NG3, not between NG1A and NG1B. A second column follows NG1B.
- **Energy-balance check of the Statoil table (Peng-Robinson, thesis compositions):** with the text pressures (PR 21, LR 20, SR 38 bar) NG1A does not close (cold/hot 0.46: PR enters two-phase, LR condenses in NG1A); with PR above 23.5 bar (liquid at 12 °C) and LR below 13.4 bar (vapour at -21 °C) NG1A closes (1.03) but NG1B then has ~45 MW more hot duty than cold (ratio 0.56), about the LR latent heat. No pair of pressures closes both stages. All hot streams in Table E.5 share identical temperatures (12 -> -21, -21 -> -53 °C), so the hot-side rows look like simplified model inputs, not a measured balance. The NG and the cold PR rows are consistent with Peng-Robinson.
- **Merged model, option B (7 Dec, `equipment/02-precooler/code/precooler.py`):** Statoil temperatures, flows and compositions (Jensen 2003 Tables E.1, E.5); hot pressures NG 62, PR 24 [A1: liquid at 12 °C needs >= 23.5 bar; text says 21], LR 20, SR 38 bar; mean of a 0.5 bar drop per stage [A2]; all hot streams leave at one temperature [A3]; one UA per stage on composite curves [A4]; PR evaporating flow from the energy balance [A5]. Plant scale (kg/h from the table).
  NG1A: hot duty 116.8 MW (NG 16.2, PR liquid 45.6, LR 45.1 incl. condensing to 11.7 % vapour, SR 9.9); PR evaporating needed 1400 t/h vs 969 t/h in the table (1.44x); UA 13.57 MW/K; pinch 3.0 K at the cold end.
  NG1B: hot duty 67.3 MW; PR needed 574 t/h vs 506 t/h (1.14x); UA 9.75 MW/K; pinch 2.0 K at the cold end.
  Both stages need 1860-1970 t/h of evaporating PR (LR pressure 12-20 bar) against 1475 t/h evaporating and 1607 t/h circulating in the table: the published table lacks about 25-35 % of the refrigeration its hot streams need. Reported in the assumption table, not hidden.
- **Steps 4-8 (`code/steps4_8.py`, UA fixed at design, PR inlet vapour fraction and outlet superheat held as in the plant data):**
  DV: throughput (all hot flows ±10 %), hot inlet temperatures (10-14 °C), PR liquid temperature from the seawater condenser (10-16 °C). MV: P_MP, P_LP (compressor suction); the two PR valves hold the superheats. CV candidates: T1 (NG1A outlet), T2 (NG1B outlet), P_MP, P_LP, PR flows, superheats.
  Objective: J = W_PR + k_down (T2 + 53 °C). W_PR: isentropic 90 % (J&S), discharge 25 bar [assumption]; nominal 49.73 MW, discharge 58 °C vs 76 °C in Table E.5 (efficiency ~0.6 would match; flagged). k_down = 2.471 MW/K / COP 1.387 (LR+SR cycles of our full model, optim/mfc op.json) = 1782 kW/K [Sebagian].
  Responses: P_MP 7.7 -> 9.7 bar moves T1 -25.9 -> -16.6 °C and lowers J 52.7 -> 48.5 MW (monotone: optimum at an upper bound). P_LP 2.0 / 2.5 / 2.9 / 3.3 / 3.7 bar gives T2 -64.8 / -60.0 / -56.4 / -53.0 / -49.9 °C and J 47.66 / 47.23 / 48.20 / 49.73 / 51.58 MW: an interior minimum near 2.5 bar (unconstrained DOF -> real SOC case). Strongest disturbance: PR liquid temperature from the condenser (16 °C: +11.5 MW), i.e. seawater, via the PR condenser.
  Constraints: C1 T1 <= -21 °C (scrub-column feed, Statoil value used as a limit [Belum]) -> bounds P_MP; C2 P_LP >= 2 bar (J&S); C3 superheat held (MP 1.8 K, LP 11.1 K, plant; J&S uses >= 10 K); C4 positive gap everywhere (automatic with finite UA); C5 P_LP < P_MP < discharge.
- **Steps 9-12 (`code/steps9_12.py`, results in `equipment/02-precooler/results/`):**
  Step 9: rigorous model on a 15 x 21 grid (P_MP 7.6-10.4, P_LP 2.0-4.0 bar); 19 points infeasible (C6: NG1B cannot run, low P_MP with high P_LP). Grid optimum respecting C1: (8.6, 2.3) bar, J 47.218 MW.
  Step 10: IPOPT (CasADi) on a bicubic spline of the grid [surrogate, flagged]: (8.6997, 2.3188) bar from all 5 starts, J_spline 47.094 MW, multiplier on C1 0.247 MW/K -> C1 active.
  Step 11: rigorous model at the IPOPT point J 47.156 MW, T1 -21.000 °C, T2 -61.66 °C; golden-section on the rigorous model with T1 held at -21 °C gives P_LP 2.40 bar, J 47.123 MW (flat optimum; 0.07 % apart). Statoil point (8.7, 3.3) bar has J 49.73 MW: 2.6 MW above the optimum, but this rests on k_down.
  Step 12: C1 active -> P_MP controls T1 at -21 °C. One DOF left (P_LP). 27 cases (throughput 0.9/1/1.1, hot inlets 10/12/14 °C, PR liquid 10/12/14 °C). With T1 controlled the optimal P_LP depends on throughput only. Loss (mean / worst, MW): P_LP const 0.070 / 0.181; T2 const 0.165 / 0.347; PR LP flow const 0.030 / 0.135; compressor power const 0.348 / 1.684 (1 infeasible); nullspace c = H y with y = (T2, P_LP, F_LP, W), H = (-0.542, 8.399, -4.69e-4, ~0): 0.043 / 0.070. All below 0.4 % of J.
- Open: cost of the NG outlet temperature (liquefaction side), PR compressor power per stage, multistream question, column pressure drop.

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

### [TASK] for the current equipment (liquefaction SWHE, NG2 / LCHX)

Note the data problem: Jensen (2003) Table E.5 covers only NG1A, NG1B and the seawater coolers. There is **no plant stream table for NG2 or NG3**. Everything below is therefore either a J&S 2006 optimisation result or our own model's value, and needs a plant or design source if one exists.

```
Equipment: the liquefaction heat exchanger NG2 (we call it LCHX), the main cryogenic exchanger between the precooler and the subcooling exchanger at Hammerfest LNG (Snohvit, System 25, Statoil-Linde mixed fluid cascade). In this unit the natural gas is liquefied by the evaporating liquefaction refrigerant (LR); the high-pressure liquefaction refrigerant and the high-pressure subcooling refrigerant (SR) are cooled in the same unit. Find:
1. NG temperature at the outlet of NG2, that is, after liquefaction and before subcooling. (Jensen & Skogestad 2006 report 196.1 K as an optimisation result; our model gives 197.3 K. We want a plant or design value, or confirmation that none is published.)
2. Composition of the liquefaction refrigerant (LR). (Our model uses about 5.6 % methane, 92.4 % ethane, 2.0 % propane, mole basis. Jensen 2003 Table E.1 gives a weight-percent basis. Check both.)
3. LR evaporating pressure or evaporating temperature in NG2, and the LR high pressure after compression. (Our model: 2.35 bar low, 18.74 bar high.)
4. LR circulation flow rate, and the liquefaction compressor's shaft power and number of stages. (Jensen & Skogestad 2006 Table 1 gives LIQ 2.128 MW; our model 1.55 MW.)
5. Exchanger type and size for NG2: coil-wound / spiral-wound or plate-fin, vendor, number of shells or cores, and any UA, heat transfer area, or minimum temperature approach (delta T min). Linde built these; dimensions or shipping weights are often in trade press.
6. NG pressure drop across NG2, and the NG/LNG pressure at its outlet.
7. Structural check: is the high-pressure subcooling refrigerant (SR) really cooled inside NG2 before it is expanded into NG3, or is it cooled somewhere else? Any flow diagram of the Hammerfest MFC that shows which streams enter NG2 and NG3 would settle this.
8. Boundary value for the next unit: the LNG temperature leaving NG3. (Jensen & Skogestad 2006 treat -155 C as an active constraint; our model sits exactly there. Is -155 C a plant specification, a product spec, or only a modelling bound?)
```

## 10. Starting a new chat
Paste: "Read HANDOFF.md in https://github.com/sundaysiagian/830102726 (or W15) first, then do the Next task in section 10."

**Next task: equipment 4, resolve k_down, then steps 9-12.**
1. **First, k_down.** Section 11 shows the sign of the NG2 optimisation flips at
   k_down = 1420 kW/K and our 1217 sits 14 % below it. Compute the SUB-cycle ratio
   consistently inside `optim/mfc` (NG3 duty and SR compressor power from the same model at
   the same point) instead of mixing our tables with a scaled power, and re-run
   `code/steps4_8.py`. Everything downstream depends on which side of 1420 it lands.
2. **Step 9**, contour of J over the MV. With one MV this is a line, not a map, so plot J,
   W_LR and the k_down term against P_low on one axis with C1 and C5 marked, and add a second
   panel over (P_low, k_down) so the flip at 1420 is visible. That is the honest figure here.
3. **Step 10** IPOPT, **step 11** verification against the grid and the rigorous model,
   **step 12** SOC: active constraint first (C1 or C5, whichever binds once k_down is settled),
   then the loss for single CVs and the nullspace combination over the step 4 disturbance set.
4. Then the 1-12 PDF and guide copy, same style and rules.

Tooling note: the precooler guide copy was made with the same logic as `equipment/tools/annotate.py` but driven from a separate script (anchors per page), leaving `annotate.py` on its generic seawater defaults. For equipment 4, either edit `annotate.py`'s SRC/DST/ANCHORS or write a per-equipment driver the same way.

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
| Shaft | 26.23 MW, discharge 63.3 C |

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
