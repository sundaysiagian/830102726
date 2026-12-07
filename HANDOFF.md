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
| 2+3 | **Precooler NG1A + NG1B, merged** (NG + PR liquid + LR + SR hot, PR evaporating at two pressures) (`pfhe`) | `equipment/02-precooler/` | **Done, 7 Dec; not yet presented.** Merged model steps 1-12 computed (`code/precooler.py`, `code/steps4_8.py`, `code/steps9_12.py`, `results/*.json`, figures `precooler_step3_composite.png`, `precooler_step9_contour.png`); NG-only check in `ng-only-check/`. 1-12 PDF written: `precooler-1 to 12.tex/.pdf` (10 pp, Indonesian) — page 1 gives the three merge reasons, both figures embedded, assumption table (24 entries) at the end. Guide copy `precooler-1 to 12 (panduan).pdf`. Rerun of `precooler.py`/`steps4_8.py` confirms the section-7 numbers. |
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

**Next task: equipment 4, steps 4-8.** Steps 1-3 are done and recorded in section 11; the merge question for 4+5 is settled (kept separate, section 11). What remains:
1. **Step 4 disturbances:** throughput, the LCHX inlet temperature (the precooler's outlet, so the precooler's own disturbances propagate here), and the SR flow, which loads LCHX without belonging to its cycle.
2. **Step 5 MV:** the LR low pressure (one boiling level only — `CYC['lr'] = ['Ph','Pl']` in `optim/mfc/mfc.py`). Unlike the precooler there is no second pressure, so LCHX has **one** MV. Check whether the LR high pressure is a second MV or is set by the seawater condenser.
3. **Step 6 CV candidates:** NG outlet temperature, LR low pressure, LR flow, superheat, compressor power.
4. **Step 7 objective:** `J = W_LR + k_down (T_out + 74.04)`. Derive `k_down` the same way as the precooler's: heat per K carried by the streams leaving NG2 divided by the COP of the SUB cycle (the downstream cycle here is SR alone, not LR+SR). State the derivation.
5. **Step 8 constraints:** LNG at -155 C is downstream, so it enters as the price, not as a constraint here. The real constraints are `P_low >= 2 bar` (J&S), superheat >= 10 K, positive gap, and the UA of the exchanger.
6. Then steps 9-12 and the PDF, same rules.

Tooling note: the precooler guide copy was made with the same logic as `equipment/tools/annotate.py` but driven from a separate script (anchors per page), leaving `annotate.py` on its generic seawater defaults. For equipment 4, either edit `annotate.py`'s SRC/DST/ANCHORS or write a per-equipment driver the same way.

## 11. Equipment 4 — liquefaction SWHE NG2 (LCHX), state after steps 1-3

Code `equipment/04-liquefaction-swhe/code/lchx.py`; numbers `results/lchx_steps1_3.json`; figure `lchx_step3_composite.png`. All values below are computed by that code unless a source is named.

### Why 4 and 5 are NOT merged (decided 7 Dec, GOY)

The 2+3 merge rested on one fact: NG1A and NG1B boil the **same PR into one compressor train at two suction pressures**, so `W_PR(P_MP, P_LP)` cannot be split into an NG part and a refrigerant part. That does not carry over to the cold end:

- NG2 and NG3 are **distinct exchangers** (J&S 2006: "Main exchangers NG1A, NG1B, NG2, NG3"), not one unit split by service.
- They run **separate refrigerants on separate compressor trains**: LIQ one stage (`CYC['lr'] = ['Ph','Pl']`), SUB two stages with `P_m` a free DOF. Given the interface temperature, `W_LR` and `W_SR` **are** additive.
- The series coupling that does exist (SR is cooled inside NG2 by boiling LR; NG enters NG3 at NG2's outlet) is what step 7's `k_down` price already handles — the precooler is coupled to NG2 in exactly the same way and was not merged with it.
- Each keeps a clean J&S unconstrained DOF: NG temperature after NG2 (equipment 4), `P_m` in SUB (equipment 5), with `T_LNG = -155 C` an active constraint belonging to equipment 5.

### The data problem

**Jensen (2003) Table E.5 stops at NG1B.** There is no plant stream table for NG2 or NG3. What survives from the plant basis is: the three hot flows (the same streams continuing past NG1B), the inlet temperature (-53 C, the NG1B outlet), and the Table E.1 compositions. The outlet temperature, the LR low pressure and the superheat have no plant source.

### Structure (`optim/mfc/mfc.py` SECTIONS, validated against J&S 2006)

LCHX hot: NG, LR (high pressure, liquid), SR (high pressure). LCHX cold: LR boiling at one pressure. PR has already left the hot side; SR continues into NG3.

### What closes the model

LR is a **closed cycle**: the LR cooled on the hot side is the same LR that evaporates on the cold side, so the evaporating flow must equal the circulating flow of Table E.5 (434 260 kg/h). That **solves for the common hot outlet temperature** instead of assuming it — this replaces the missing datum.

Result: **-74.04 C (199.11 K)**, against J&S 2006's 196.1 K (optimisation result, 3.0 K away) and our own MFC model's 197.27 K (1.8 K away). Nothing was tuned to reach this.

### Nominal numbers (LR low pressure 2.35 bar)

| Quantity | Value | Note |
|---|---|---|
| Common hot outlet | -74.04 C | from the cycle closure, not data |
| Duty | 58.61 MW | NG 31.83, SR 20.18, LR 6.60 MW |
| UA | 6.214 MW/K | one UA on the composite curves [B3] |
| Pinch | 4.60 K, at the **warm** end | the precooler pinches at the cold end |
| Cold end gap | 13.61 K | wide, set by the valve outlet |
| LR after the valve | -87.64 C, vapour 0.102 | isenthalpic from the hot LR outlet [B4] |
| LR to the compressor | -57.60 C | dew -67.60 C + 10 K superheat [B4] |
| NG phase | vapour 1.000 -> 0.000 | fully liquefied in NG2, as the name says |
| SR phase | 0.745 -> 0.372 | keeps condensing; finishes in NG3 |
| Compressor power | 20.165 MW at plant scale | discharge 58.8 C |

**Independent check.** Our flows are 10.11 x J&S's 1 kmol/s basis. Per kmol/s the liquefaction compressor is **1.995 MW against J&S 2006 Table 1's 2.128 MW, -6.2 %** — from plant flows and the cycle closure alone, with no fitting. This is the strongest validation the cold end has so far.

### The trade-off that will drive steps 4-8

Scanning the one MV (LR low pressure), with the outlet re-closed each time:

| P_low (bar) | 2.00 | 2.20 | 2.35 | 2.50 | 2.70 | 3.00 |
|---|---|---|---|---|---|---|
| W per kmol/s (MW) | 2.157 | 2.061 | 1.995 | 1.934 | 1.857 | 1.754 |
| UA (MW/K) | 4.51 | 5.38 | 6.21 | 7.30 | 9.42 | — |
| Pinch (K) | 8.0 | 6.0 | 4.6 | 3.25 | 1.6 | infeasible |

Raising `P_low` always saves compressor work, so there is **no interior optimum**: the limit is the exchanger. UA rises steeply and the gap closes, going infeasible by 3.0 bar. With UA fixed at its design value (operation mode), **the UA constraint is active** and sets `P_low` — the analogue of the precooler's C1. The outlet temperature barely moves (-73.9 to -74.3 C) because the cycle closure pins it.

Note our pinch at 2.35 bar (4.6 K) is wider than the MFC model's dTmin there (1.14 K); that model also optimises compositions and the NG temperatures, which we hold at the Table E.1 / plant values.

### Assumptions to carry into the PDF

[B1] each hot stream at inlet - 1.25 bar (two 0.5 bar drops upstream plus half its own); [B2] all hot streams leave at one temperature; [B3] one UA on the composite curves; [B4] cold LR enters after an isenthalpic valve from the hot LR outlet and leaves 10 K superheated (J&S constraint, no plant value). Also unsourced: the LR low pressure itself, and the SR high pressure (38 bar from Jensen's text; our MFC model optimises to 47.3 bar; Havtil reports 43 barg at the cold end).
