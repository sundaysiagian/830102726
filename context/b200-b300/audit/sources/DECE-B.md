# Audit DECE-B: Ford & Coulston, *Design for Electrical and Computer Engineers* (2024), Part II (system design, behaviour models, testing, reliability), Part III (project management, ethics, presentations), Appendix C

Audited: B300-001 (main), B200-002 (only where it touches test and traceability), slides.md (37 slides), and figures l0, l1, state, flow, dfd, gantt, scurve.

## 1. Header: what I read and what I did not

Source PDF: `/home/claude/830102726/course/textbooks/ford-coulston-2024-design-for-ece-cc-by-nc-sa.pdf`. Printed book page = PDF page minus 10. Page numbers below are printed book pages.

Read closely (text extracted with `pdftotext -layout`):
- Ch. 5: 5.1–5.3 (pp. 75–79), the Level 0/1 examples in 5.4 and 5.7, 5.8 coupling and cohesion (pp. 91–92), 5.9 format for documenting a functional design (pp. 92–93).
- Ch. 6: 6.1 model properties (p. 98), 6.2 state diagrams (pp. 99–100), 6.3 flowcharts (pp. 100–101), 6.4 DFDs and event table (pp. 101–104).
- Ch. 7: 7.1 and 7.2 (test vee, black/white box, stubs, test-case properties, unit/matrix/step-by-step/automated tests, integration and acceptance test contents; pp. 120–128), 7.4 guidance (pp. 131–133).
- Ch. 8: 8.2 definitions (pp. 142–143) and 8.3 series/parallel/combination systems (pp. 152–156).
- Ch. 10 in full (WBS, network diagram, float, Gantt, cost estimation, guidance, project plan; pp. 175–187).
- Ch. 11: 11.6 only (pp. 204–205).
- Ch. 12 in full (pp. 209–215). Table 12.2 sits on PDF p. 225, one page beyond the assigned range; I read it because the chapter points to it.

Skimmed or not used:
- Ch. 5.4–5.7 worked examples (read only for the table format), the 5.11/6.9/7.6/8.5 problem sets, 6.5 ERD, 6.6 UML (not applicable: no database or object model in B300), 7.3 case study, Ch. 9 teams (not applicable to a two-person B300), 11.1–11.5.
- Appendix C (PDF 249–266): only the introduction and Table C.1 environment classes. It holds MIL-HDBK-217F failure-rate formulas for resistors, capacitors, diodes, BJTs, FETs, gate arrays and microprocessors. It has no entry for an ESP32 module or an OLED, so no failure rate can be computed from it for the actual parts. I did not check any Appendix C formula.

Could not do: measure font sizes on the delivered slides. I used `context/b200-b300/deck/deck.css` (minimum 24 px on a 1920×1080 canvas) as proxy.

## 2. Requirements from the source

REQ = the book says "must/should" as part of a required format; REC = good practice.

| # | Page | Requirement | Type |
|---|---|---|---|
| R1 | 77 | Functional decomposition: every module has inputs, outputs and functionality (the functional requirement), refined level by level until implementable. | REQ |
| R2 | 77, 92 | Level 0: single block with inputs and outputs, plus its functional requirement (inputs, outputs, functionality). | REQ |
| R3 | 77, 93 | Level 1: architecture diagram with all modules and interconnections; each module has its functional requirement; each level satisfies the level above. | REQ |
| R4 | 93 | Describe the theory of operation (how the modules work together) at Level 1; repeat for Level N. | REQ |
| R5 | 93, Ch. 4 | Design alternatives, trade-offs and rationale, from concept-evaluation methods. | REQ |
| R6 | 78 | Modules of similar complexity and granularity at each level; interfaces and functionality well defined; do not specify trivial elements. | REC |
| R7 | 78–79 | Combine functional decomposition with other behaviour models (flowchart for logic, state diagram for stimulus-response, DFD for data); one page of information per level, else add a level. | REC |
| R8 | 91–92 | Maximise cohesion, minimise coupling; connections grow as n(n−1)/2; high cohesion makes a module testable alone. | REC |
| R9 | 98 | A model should be abstract, unambiguous, standardised (do not invent notation), communicative, verifiable. | REC |
| R10 | 99 | State diagram: rounded-rectangle states with meaningful names; initial and final state symbols; arcs labelled with inputs; outputs listed in the state; table of state meanings if names are ambiguous; unspecified inputs keep the state. | REQ (notation) |
| R11 | 100–101 | Flowchart: terminators (start/end), process rectangles, double-sided rectangle for an elaborated process, decision diamond with the condition inside and values on the arcs; 10–20 steps; weak at concurrency. | REQ (notation) |
| R12 | 101–104 | DFD: four symbols (rounded process, arrow flow, open-rectangle store, square interface); a process needs at least one input and one output; the refinement of level N must have the same inputs and outputs as level N−1; data must be transformed; data dictionary and event table (event, trigger, process, source) as companions. | REQ for the rules; event table REC |
| R13 | 98–104 | Behaviour models are embedded in a function table (Module / Inputs / Outputs / Functionality). | REC |
| R14 | 119–120 | Test vee: each design level has a test level; acceptance tests written with the requirements, integration tests written during system design, unit tests with construction; avoid "smoke tests". | REQ |
| R15 | 121–122 | Black-box tests with typical, boundary, extreme, invalid inputs; white-box tests on internal nodes; design for controllability and observability; stubs for missing parts. | REC |
| R16 | 123 | Test-case properties: accurate, economical, limited (10–15 steps), repeatable, appropriate, traceable, self-cleaning. | REC |
| R17 | 125–127 | Unit tests per module (matrix, step-by-step or script), covering each processing path, boundaries and extremes; for a state machine, one test per path; documented with ID, setup, expected result, pass/fail. | REQ for unit-level tests, format REC |
| R18 | 127–128 | Integration tests from the architecture: every module, every interface signal, every interface mode, timing requirements. | REQ |
| R19 | 128 | Acceptance test document: approach, schedule, problem reporting, resources, environment, equipment, post-delivery tests, test IDs. | REC |
| R20 | 132–133 | Each functional requirement table carries a Test ID (Table 7.5 "Test" row). | REC |
| R21 | 142–156 | Reliability: R(t), λ constant in service life, series system λs = Σλi, MTTF = 1/λs, redundancy (parallel) to raise reliability, combination systems. | REC (no explicit "must") |
| R22 | 204–205 | Consider all ways the system can fail (failure-mode analysis, reliability), misuse and operator error, safety standards, realistic cost and schedule, design review. | REC |
| R23 | 175–178, 187 | WBS table: ID, activity, description, deliverables/checkpoints, duration, people (primary/secondary), resources, predecessors; hierarchical IDs; WBS follows the design architecture. | REQ (project plan) |
| R24 | 178–181, 187 | Network diagram (AON, start/end nodes), list of paths with durations, critical path, float = tcp − tlp. | REQ |
| R25 | 181, 187 | Gantt chart of the WBS on a timeline; dependencies as arrows in modern tools; critical path and float understood. | REQ |
| R26 | 182–186, 187 | Cost: tabulated equipment, materials, labour; person-hours estimate "good practice"; WBS as base for cost; PERT-style optimistic/likely/pessimistic estimates. | REQ for equipment/material table; labour REC |
| R27 | 178, 186 | Durations: include time for unexpected problems; PERT te = (ta+4tm+tb)/6, or double the first estimate; lots of time for test and integration; part lead times; single accountable owner with a backup; track progress against plan. | REC |
| R28 | 210–211 | Presentation: analyse the audience; 2–5 main points; introduction (problem in plain terms, relevant overview), body grouped 2–4 slides per point, conclusion with next steps; define jargon and acronyms. | REQ (Table 12.2) |
| R29 | 212 | Slides: font at least 24 pt; five to seven bullets per page; no useless graphics; group slides by main point; discuss every equation and graph shown; do not read from slides. | REC |
| R30 | 212–213 | Fit the time slot (minutes ÷ 2 ≈ slides); rehearse; leave time for Q&A; prepare for questions. | REC |
| R31 | 214 | Design-review presentation (Table 12.1): introduction, requirements recap, proposed design with alternatives, preliminary test results, project-plan summary (schedule, responsibilities, cost). | REQ |
| R32 | 215 | All presenters take part with reasonably equal load. | REC |

## 3. Compliance matrix

| R# | B200 | B300 | Slides | Status | Evidence |
|---|---|---|---|---|---|
| R1 | – | Table 2 (3.1) | 21–22 | MET | Every module has function, inputs, outputs, SP. Weakness: inputs/outputs have no units or rates (see MI-4). |
| R2 | – | Fig. 1 (2.1) | 18 | PARTLY | Fig. 1 (l0.png) shows 4 inputs, 3 outputs and F1–F5. No function table. Inputs omit I6 (fraksi kunci, indikator inventori) and outputs omit component make-up rates (CR-1). |
| R3 | – | Fig. 2 (2.1), Table 3 | 20 | PARTLY | Fig. 2 shows M1–M5 and I1–I5 but not M3.7 and not I6; its caption says "I1–I5" while Table 3 has I1–I6 (CR-1). |
| R4 | – | 2.1, 2.3, 3 intro | 20 | PARTLY | Two sentences in 2.1 and three decisions in 2.3. Region selection and composition layer are described in 3.2.2 but never in the module-to-module story. |
| R5 | – | 2.2, Table 1, Table 4 | 18–19, 28–29 | MET | Three concepts, AHP with CR = 0.003, alternatives per decision. |
| R6 | – | Table 2 | 21–22 | PARTLY | M1 packs ~7 functions; M5 is one line (MA-9). |
| R7 | – | 3.2 | 24–27 | MET | State diagram + flowchart + DFD, all named to Fig. 2 modules; content errors in CR-1, CR-2, MA-1, MA-2. |
| R8 | – | none | – | MISSING | No coupling/cohesion argument anywhere (MA-9). |
| R9 | – | 3.2 | 24–27 | PARTLY | Standard models used; DFD uses circles instead of the book's rounded rectangles (MI-3). |
| R10 | – | Fig. 3, 3.2.1 | 24 | PARTLY | Initial state, meaningful names, outputs in states, guards on arcs: yes. No exit from FAULT, no state table, text describes 4 of 5 states (MA-2). |
| R11 | – | Fig. 4, 3.2.2 | 25 | PARTLY | 15 steps, diamonds with yes/no: yes. No start/end terminators, M3.7 branch absent, concurrent 10 ms task drawn as a dashed note (MI-2). |
| R12 | – | Fig. 5, 3.2.3 | 27 | CONFLICT | Level-1 DFD does not keep level-0 inputs/outputs (no I6 input, no FF/make-up output); D2 writers do not match the text; flows entity→store and store→entity (CR-1, MA-1). |
| R13 | – | none | – | MISSING | Behaviour models are not embedded in a function table with inputs/outputs (MI-2, MI-3). Low priority. |
| R14 | 2.3 | L1 | 4, 15–16 | PARTLY | Acceptance-level tests T-SP1…T-SP8 are defined and traced. No unit- or integration-level tests defined in B300 (MA-3). |
| R15 | 2.3, L2 | L6 | 7, 15 | MET | Typical/boundary/extreme/invalid categories (slide 7); virtual plant M2 = stub; TP1–TP4 give observability. |
| R16 | 2.3 | – | 15–16 | PARTLY | Procedures are traceable and repeatable (seed, 30 trials). No step counts, no self-cleaning/reset step. |
| R17 | – | – | – | MISSING | No unit tests per module, no FSM path tests for Fig. 3 (MA-3). |
| R18 | – | – | – | MISSING | No integration tests for I1–I6 or all modes; Gantt activity I mixes them (MA-3, MA-4). |
| R19 | 2.3 | 4 | 15–16, 31 | PARTLY | Approach, equipment, IDs, schedule present. Problem reporting and test environment per test not stated. |
| R20 | – | L1 | 4 | PARTLY | Test IDs exist per SP, not per module. |
| R21 | – | L6 | 34 | MISSING | No reliability estimate or argument for why none (MA-8). B200 reliability ≥ 99.9% is a success-run statistic, not R(t). |
| R22 | – | L6 | 34 | PARTLY | 10 failure modes with detection/response/test. Missing power loss, I2 loss, M4 failure, operator error, severity (MA-8). |
| R23 | – | L7 | 31 | PARTLY | Only six level-1 groups in prose; no table with deliverables, resources, ID hierarchy; M3.7 not covered (MA-5, MA-6). |
| R24 | – | L7 | 31 | PARTLY | Predecessors and durations in prose; I recomputed all paths and the critical path (B,E,H,I,J,M,O and C,F,H = 16 weeks) and floats in Fig. 6 are correct. No diagram, no path list (MA-6). |
| R25 | – | Fig. 6 | 31 | PARTLY | Gantt with critical path, float, milestones; no dependency arrows. |
| R26 | – | L5 | 32 | PARTLY | Equipment/material table sums correctly (1,112,200 + 200,000 = 1,312,200; contingency 18.0%). No labour/person-hours cost (38 person-weeks appear only in the S-curve text), no cost per WBS item. |
| R27 | – | 4, L7 | 31 | PARTLY | Test/integration time is generous (10 of 16 weeks). Critical path equals the whole 16-week window, single-point estimates, one owner per task, no lead-time note (MA-7, MI-7). |
| R28 | – | – | 1–5, 33 | PARTLY | Audience (supervisors) is the stated target, so dense slides are deliberate. No 2–5 main-points slide, jargon undefined (MA-10, MA-11). |
| R29 | – | – | all | CONFLICT | Median 233 words per slide (without notes), 19 of 37 slides above 230; body text 24–28 px, about 12–14 pt at 13.33 in width (MA-10). |
| R30 | – | – | all | PARTLY | Slot length not recorded in the files; 37 slides. Heuristic is minutes ÷ 2. Appendix slides 34–37 serve as Q&A backup. |
| R31 | – | – | 3–17, 18–30, 31–32 | MET | Introduction, requirements, design and alternatives, model-based test results (slide 17), plan (schedule, owners, cost). |
| R32 | – | – | notes | PARTLY | Speaker notes do not say who presents which slide. |

## 4. Issues

### CRITICAL

**CR-1. The composition layer (M3.7, interface I6, FF-1/2/3 make-up outputs) is missing from Level 0, Level 1 and the DFD, so the "same inputs and outputs at every level" rule is broken.**
- Where: Fig. 1 (l0.png; slide 18) shows inputs y,z (28 values), operator, parameter file, power, and outputs "17 nilai", status, recording. It has no I6 input and no composition make-up output. Fig. 2 (l1.png; slide 20) has no M3.7 box and no I6 arrow, although Table 2 and Table 3 define both. Fig. 5 (dfd.png; slide 27) has seven processes and no composition process. B300 3.2.3 says the DFD has "aliran masuk dan keluarnya sama dengan tingkat 0"; that is not true as drawn, because the three FF ratios are part of I2's 17 values and nothing in Fig. 5 produces them, and the six I6 values enter nowhere.
- Source: pp. 77 and 92–93 (Level 1 "all modules and interconnections"; each level satisfies the level above); p. 102 (refinement "must have the same inputs and outputs").
- Why it matters: the composition layer is the headline change since Monev (slides 5, 9, 28). A supervisor reading slide 20 or 27 will not find it.
- Fix:
  1. Fig. 1: add input "Fraksi kunci dan indikator inventori (6 nilai, 0,1 Hz, UART)" and extend the setpoint output to "Setpoint lapisan dasar dan rasio FF (17 nilai, 1 Hz); laju pengisian komponen (3 nilai, opsional)". Add an alarm to the status output.
  2. Fig. 2: add box "M3.7 Lapisan komposisi" inside M3, fed by I6 from M2 (name the M2 module that emits I6, see MI-4), feeding M3.4 or the I2 frame; change the caption to "antarmuka I1–I6".
  3. Fig. 5: add process "8 Atur komposisi" (input: fraksi kunci, indikator inventori from D1 limits; output: rasio FF, laju pengisian, alarm to process 7 and 6). Change slide 27 title to "delapan proses".
  4. Replace the sentence in 3.2.3: "Gambar 5 menguraikan proses 0 (Gambar 1) menjadi delapan proses dan dua penyimpan data; aliran masuk dan keluarnya sama dengan tingkat 0, kecuali daya 5 V, yang bukan aliran data."

**CR-2. The owner of region selection (R1/R2) is inconsistent across four artefacts, and M3.2 has an input with no producer.**
- Where: Table 2 gives "pemilihan daerah dengan histeresis" to M3.3, whose output is "setpoint mentah", yet M3.2 lists "daerah r" as an input. Table 2 gives M3.5 outputs "Mode, LED" (no region). Fig. 2 draws "mode, daerah" from M3.5 to M3.3 only (not to M3.2). Fig. 4 determines the region before computing c (so before M3.3). Fig. 5 draws "mode, daerah" from process 5 (Kelola mode) to process 3, while process 2 (Hitung c dan z) gets only H_r, c_s from D1 and no region.
- Source: p. 78 (interfaces and functionality well defined); pp. 77, 93 (functional requirement per module); R9 (unambiguous).
- Fix: put region selection in M3.2 (it needs y and D1, and its output is needed by c = H_r y − c_s,r). Then: Table 2 M3.2 function "pemilih daerah r (indikator selisih suhu titik embun, histeresis 2e, tunda ≥ 60 s); c = H_r y − c_s,r; margin batas", output "r, c, margin"; M3.3 input "r, c, margin, mode"; M3.5 output "Mode, LED" (and "r" only to M4 for display). Redraw Fig. 2 and Fig. 5 so "daerah" leaves M3.2/process 2 and goes to process 3 and process 7. Update slides 20, 22, 25, 27 and the note of slide 22.

### MAJOR

**MA-1. DFD recording flows contradict the text and SP6.**
Fig. 5 sends only "u mentah" (from process 3) and "kejadian" (from process 5) to process 6, never y, z or the final limited setpoint from process 4. B300 3.2.3 and slide 27 say D2 is "ditulis oleh semua proses yang menentukan keputusan", and Fig. 2 (l1.png) shows "data" from M3.1 to M3.6. SP6 requires signals, commands, mode, verdict to be stored. Also, "Insinyur → D1" and "D2 → Arsip" connect an external entity directly to a store; p. 102 defines a flow as a relationship between two processes. Fix: add flows y,z valid (1→6), setpoint u terbatas (4→6), c and margin (2→6); add a process "Muat parameter" (part of M3.5) between Insinyur/M1 and D1, and make process 6 export D2 to Arsip. Text: "D2 Rekaman ditulis oleh proses 6, yang menerima data valid, c dan margin, setpoint terbatas, mode, dan kejadian dari proses 1–5."

**MA-2. State machine, text and failure table disagree about FAULT and the watchdog.**
- 3.2.1 says "lima keadaan" but explains four; FAULT (reached from INIT, MANUAL, AUTO, BACKUP) is explained only on slide 24.
- Fig. 3 label says "hanya restart" but draws no arc out of FAULT. L6 (slide 34) says "Firmware macet → Watchdog tugas 1 s → Restart ke INIT", whereas Fig. 3 sends "watchdog" to FAULT ("tahan setpoint ... hanya restart"). A watchdog reset and a held FAULT are two different behaviours.
- No table of state meanings (p. 99), no final state symbol (acceptable for a non-terminating controller, but say so).
- Fix: add arc FAULT → INIT labelled "restart (daya atau reset watchdog)"; make L6 read "Firmware macet: watchdog 1 s mereset mikrokontroler; pada restart masuk INIT; M2.2 menahan setpoint terakhir". Add to 3.2.1: "FAULT dicapai dari keadaan mana pun bila hash atau rentang parameter salah, terjadi galat internal, atau watchdog habis. Di FAULT setpoint terakhir ditahan, LED merah berkedip, dan hanya restart (daya atau reset watchdog) yang keluar ke INIT; INIT tidak pernah langsung ke AUTO." Add a four-row state table (INIT, MANUAL, AUTO, BACKUP, FAULT with output and meaning) to B300, or to slide 24 as a right-hand column.

**MA-3. No unit-level or integration-level test plan, although B300 is where the book says it is written.**
L1 maps every module to T-SP tests only (acceptance level, defined in B200). Nothing defines: a unit test for M3.1 (CRC-16 reject, sequence gap, out-of-range), M3.4 (absolute and 1 %/s limits), M3.5 (one test per path of Fig. 3, as in the book's FSM path test, Table 7.2, p. 127), M3.3 (anti-windup, override hand-over), or integration tests for the interface signals and modes I1–I6 and timing (p. 128). Source: pp. 119–120 (integration tests written during system design), 125–128.
Fix: add B300 Lampiran L8 "Rencana uji unit dan integrasi" with a table: ID | modul/antarmuka | jenis (kotak hitam/putih) | masukan: tipikal, batas, ekstrem, tidak sah | hasil yang diharapkan | alat (TP1–TP4, penganalisis logika). Minimum rows: UT-M3.1, UT-M3.2, UT-M3.3, UT-M3.4, UT-M3.5 (8 jalur Fig. 3), UT-M2.2, IT-I1, IT-I2, IT-I3, IT-I4, IT-I6, IT-mode (semua peralihan), IT-waktu (TP4). Add a "Uji" row (Test ID) to Table 2 (p. 133, Table 7.5). Add one sentence to 1.2: "Uji unit dan integrasi ditulis pada B300; uji penerimaan pada B200 (Bab 2.3)."

**MA-4. Schedule order inverts the test vee: unit tests come after HIL integration.**
Fig. 6: H "Integrasi HIL; milestone B400" (week 22) precedes I "Uji unit dan integrasi" (weeks 23–24). The book places unit tests with construction, before integration (p. 120, Fig. 7.1). The 2.2 ms budget is also "diukur pada uji unit dengan TP4" (3.2.4), which would then be measured only after integration. Fix: move unit tests into E, F, G (weeks 19–21, "uji unit modul" as deliverable of each) and rename I "Uji integrasi dan penerimaan awal"; keep the 16-week total (I is on the critical path, so shorten I only if unit tests are removed from it; otherwise report the added effort). Update slide 31 note.

**MA-5. M3.7 and the composition tests are absent from the WBS and the Gantt.**
Activity E is "Firmware M3.1–M3.6"; no activity builds M3.7, I6 or the composition analysis in M1; the 7-day composition test (T-SP1 komposisi) fits nowhere in J (SP1, SP2, SP7, weeks 25–27). Fix: add activity "E2 Firmware M3.7 dan I6 [Y]" (1–2 weeks, predecessor E, successor H) or widen E to M3.1–M3.7; add "J2 Uji komposisi 7 hari" in parallel with K. Recheck critical path and the 38 person-weeks.

**MA-6. The WBS is not a WBS table, and the network diagram is not drawn.**
L7 gives six level-1 groups in a sentence and a prose list "A 1; B 2; C 3; …". The book requires a table with ID hierarchy, deliverables/checkpoints, resources, people with primary/secondary, predecessors (pp. 176–178, 187), a network diagram with start/end nodes (p. 178–179), and a list of paths with durations (p. 179). I verified your numbers (paths: B-E-H-I-J-M-O = 16, C-F-H-I-J-M-O = 16, D-G-H… = 15, K path = 15, A path = 12; floats A 4, D 1, G 1, K 1, L 5, N 1), so only presentation is missing. Fix: replace L7 by (a) Tabel L7 with columns ID | Aktivitas | Deliverable/titik periksa | Durasi (minggu) | Penanggung jawab (utama/cadangan) | Sumber daya | Pendahulu | Float; (b) Gambar L2 AON diagram (node = ID + durasi; start, end), (c) one line per path: "Jalur 1: B–E–H–I–J–M–O = 16 minggu (kritis)…". On Fig. 6, draw dependency arrows (p. 181). Hierarchical IDs should follow the module structure (1 M1, 2 M2, 3 M3, 4 M4/M5, 5 integrasi, 6 uji, 7 laporan), as in the book's WBS that "follows the design architecture" (p. 177).

**MA-7. Zero schedule contingency.**
The critical path (16 weeks) equals the whole EL4091 window (weeks 17–32), every duration is a single number, and nothing absorbs a late Jetson, PCB or firmware slip. Source: pp. 178, 186 (allow for unexpected problems; PERT te = (ta+4tm+tb)/6; or double the estimate). Fix: add optimistic/likely/pessimistic for E, F, H, I, J, M (PERT te), state the expected completion and the buffer, or state which work is dropped first (candidate: L SP4b, N SP6 repeat, K float tasks). Replace in 4: "Jalur kritis 16 minggu memenuhi seluruh jendela EL4091; tidak ada cadangan waktu. Bila aktivitas kritis mundur, pengujian ketahanan (M, SP8b) dipersingkat lebih dulu dan dilaporkan." Only use this wording if the team agrees it is true.

**MA-8. Failure analysis has gaps and there is no reliability statement.**
L6 omits: loss of M5 power or brown-out of the ESP32 (the single point of failure of M3, M4 and the recorder), I2 link cut (M2.2 holds, but no test row), M4 failure (operator cannot take over), operator misuse (wrong MODE press, manual step beyond limits, wrong parameter file; hash covers only the last), SPI/display failure. No severity or likelihood ranking. Source: pp. 204–205 (consider all failure modes, misuse, operator error), pp. 152–153 (series system: one failure kills the whole). Add rows, for example: "Daya M5 hilang | tegangan 3,3 V < ambang, LED mati | M2.2 menahan setpoint terakhir; tidak ada perintah baru | T-SP5 (cabut USB)"; "Tautan I2 putus | M2.2 tidak menerima bingkai > 2 s | tahan setpoint terakhir | T-SP5"; "Operator menekan MODE salah | peralihan tanpa loncatan, batas mutlak tetap berlaku | T-SP5". Add a short paragraph, in the book's terms: "Produk dan lapisan dasar adalah dua sistem yang berdiri sendiri; kegagalan M3 (sistem seri M3–M4–M5) hanya menghentikan penyesuaian setpoint dan tidak menghentikan lapisan dasar. Prediksi R(t) menurut MIL-HDBK-217F tidak dilakukan karena ESP32 dan OLED tidak ada pada data (Lampiran C) dan masa uji hanya 8 jam." Also say in B200/slide 15 that "keandalan ≥ 99,9%" is a per-command success probability (success-run test), not R(t). I did not verify the 0.05^(1/n) arithmetic against the book (the book does not contain it); I checked it numerically: 0.05^(1/3600) = 0.99917, 0.05^(1/30) = 0.905, both consistent with the stated 99.9% and 90%.

**MA-9. No coupling/cohesion argument; granularity of modules is uneven.**
M1 holds seven distinct functions (optimisation, region identification, H_r, back-off, override thresholds, SIMC tuning, composition analysis) while M5 is one line; M3.5 mixes the state machine, parameter loading/checking and the 10 ms watchdog (temporal cohesion); M3.3 mixes PI, selectors and (per Table 2) region selection. M3.5 is also the hub that talks to M3.1, M3.3, M3.6, M4, M1 (high coupling). Source: pp. 78 (similar complexity), 91–92. Fix: split M1 into M1.1 Identifikasi daerah dan H_r, M1.2 Back-off dan ambang override, M1.3 Penalaan dan berkas parameter, M1.4 Analisis komposisi; split M3.5 into M3.5a Mesin keadaan and M3.5b Pemuat parameter dan pengawas. Add to 3.1: "Antarmuka antar-submodul M3 hampir berantai (M3.1→M3.2→M3.3→M3.4); hanya M3.5 dan M3.6 berhubungan dengan banyak modul, sehingga keduanya diuji paling awal."

**MA-10. Slides are denser than the book allows, and the body text is small.**
Median 233 words per slide excluding notes; 19 of 37 slides exceed 230 words (slide 14: 328, slide 35: 314, slide 30: 297, slides 4, 15, 21, 22, 32 about 260–280). Body font 24–28 px (deck.css) on a 1920 px canvas is about 12–14 pt at 13.33 in width. The book asks for ≥ 24 pt, 5–7 bullets, and not cramming (p. 212). Counter-argument that is valid here: the brief says supervisors judge the slides without the speaker; but the book's Table 12.2 still requires large fonts. Fix (lowest effort): keep dense tables only on slides 14–17 and 21–23 as "read" slides; for slides 4, 7, 10, 26, 28–30 and 32 enlarge to at least 24 pt by moving the "Alasan" paragraphs to the notes or to a backup slide; put the three or four numbers that matter first in large type. If the deck is delivered at 10 in width, the same text is about 9 pt: check.

**MA-11. Jargon and the plant are not explained on the slides.**
"MFC" (slide 3), "SOC" (slides 4, 6, 8), "SCHX", "PR/LR/SR", "back-off" before slide 6, "lapisan dasar" and "override" are not expanded. No slide shows, even schematically, the three refrigerant loops (not the restricted P&ID). Book: introduction in plain terms, define jargon and acronyms at first use (p. 211; Table 12.2). House rule in the brief is the same. Fix: add to slide 3 (or a new slide 3a) one-line definitions and a block sketch (feed gas → PR → LR → SR → LNG, with the three ratio controls); text: "MFC (mixed fluid cascade): tiga siklus refrigeran berurutan yang mendinginkan gas alam sampai cair. SOC (self-optimizing control): menjaga kombinasi pengukuran pada nilai tetap sehingga operasi tetap dekat dengan optimum tanpa menghitung ulang optimum." Expand acronyms on first slide where used (SCHX = penukar kalor pendinginan lanjut).

### MINOR

- **MI-1. S-curve axis (scurve.png, Gambar L1).** Points are labelled "Akhir minggu ke-" 18…33, with the first point 10.5% (4 of 38 person-weeks = week 17 only) and the last 100% at "33". The project ends at the end of week 32 (Fig. 6). Relabel the axis 17…32 (end of week).
- **MI-2. Flowchart notation.** Fig. 4 has no start/end terminators (p. 100–101), no elaborated-process symbol (double-sided rectangle) for "pemilih override" or "tentukan daerah", and the 10 ms watchdog is a dashed side box. M3.7's every-60th-cycle branch is described in 3.2.2 but not drawn. Fix: add oval "Mulai: bingkai I1 diterima" and "Selesai", draw a decision "siklus ke-60?" with a double-sided process "Lapisan komposisi M3.7", and a second small flowchart for the 10 ms task (the book notes flowcharts are weak at concurrency, p. 101).
- **MI-3. DFD notation.** Processes are circles; the book uses rounded rectangles (p. 102, Fig. 6.3). Acceptable if stated, but "standardized, do not invent" (p. 98): add one sentence "Notasi DFD mengikuti Ford dan Coulston (proses persegi bersudut bulat…)" or redraw. No event table; Table 6.4 style would suit this system well: Kejadian | Pemicu | Proses | Sumber, e.g. "Bingkai I1 diterima | I1 | Validasi data | M2"; "MODE ditekan | tombol | Kelola mode | Operator"; "Siklus 1 s | waktu | Hitung setpoint | sistem (temporal)"; "Siklus ke-60 | waktu | Atur komposisi | sistem"; "Umur data > 200 ms | status | Kelola mode | sistem (state)". Table 3 + L3 already serve as the data dictionary; say so.
- **MI-4. Table 2 detail.** Inputs/outputs have names but no units, ranges or rates ("setpoint mentah", "c, margin", "mode"). The book's tables carry values (p. 80, Table 5.1). Add a column "Format dan laju". M3.1 lists only I1 as input but must also parse I6; no M2 module is listed as the source of I6 (M2.3 outputs "Bingkai I1" only), and no module produces "skenario uji" or "gangguan d" (M2.1/M2.3 inputs), which come from the test engineer on the laptop and are not on Fig. 2.
- **MI-5. Level 0 has no function table** (p. 77, 92; Table 5.1). Add Tabel 1a: Modul "Pengendali lapisan setpoint MFC"; Masukan (with units and rates); Luaran; Fungsi (one sentence per F1–F5).
- **MI-6. SP3 budget end point.** The 2.2 ms budget stops at "antrean kirim", but I2 itself takes 1.7 ms (2.0 ms at 92 B) on the wire. Say whether SP3 is measured to the first or last bit of I2 (B200 2.3.3 and 3.2.4): "diukur sampai bit awal I2; bila sampai bit henti, tambahkan 1,7–2,0 ms (total ≤ 4,2 ms, di bawah batas rancangan 10 ms)".
- **MI-7. Owners and tracking.** Single owner for A–G, J–L, N (p. 178, 187: a backup helps); no progress-tracking statement. Add "(cadangan: …)" per activity.
- **MI-8. SP7 gate inside J.** Slide 13 says SP1 is judged only if SP7 passes, but Fig. 6 runs SP1, SP2 and SP7 together in J (weeks 25–27). Split J1 = SP7, J2 = SP1/SP2.
- **MI-9. Cost.** Add a line "Tenaga kerja: 38 orang-minggu (dihitung orang-jam, tidak dibiayai)" and map each L5 line to its WBS ID (p. 184, 187). No break-even or PERT cost is needed (no product for sale).
- **MI-10. Presentation housekeeping.** No "tiga pesan utama" slide (p. 211); add to slide 2 or 33: "(1) komposisi refrigeran kini variabel operasi; (2) delapan spesifikasi terukur dan tiga sudah terbukti pada model; (3) K-A dengan lapisan dasar terpisah dapat diuji dengan alat ukur." Notes do not say who presents which slide (Table 12.2, p. 215). Slot length is not in the files; check 37 slides against minutes ÷ 2 (p. 212).
- **MI-11. Inconsistent figure references.** l1.png box M3.5 says "Gambar 3", fine; but Fig. 2 puts the archive on the laptop box with "I4 USB: rekaman" while Table 3 lists I4 as "M1 ↔ M3" and I5 as "M2 → laptop"; the recorded file (SP6 archive) is not an M1 function. Add "Arsip rekaman" as module M6 or note it in Table 3.

## 5. Do not change

- Top-down structure and the traceability table L1 (B100 → B200 → B300 → test): meets p. 93 and the "traceable" test property (p. 123).
- Level-0 block (Fig. 1) idea, with F1–F5 inside the box; keep it as the Level 0 picture and only add what CR-1 lists.
- Table 2 per-module function/inputs/outputs/SP layout (R1), and Table 3 interface table with frame times. The frame-time arithmetic checks (124 B × 10 bit ÷ 460 800 = 2.69 ms; 80 B = 1.74 ms; 92 B = 2.0 ms; 32 B = 0.69 ms; I1 124 B = 2+2+4+112+2+2; I2 80 B and I6 32 B also add up).
- The concept stage (three concepts, AHP, weights 0.298/0.298/0.158/0.158/0.089, sensitivity C5 ≥ 0.61), Table 4 alternatives: satisfies R5. The weighted sums 4.60 / 2.61 / 3.32 are consistent with the stated weights (K-B computes to 2.616).
- Test categories typical/boundary/extreme/invalid (slide 7) and the use of the virtual plant as stub, TP1–TP4 test points, external logic analyser: these are the book's controllability/observability and stub advice (pp. 121–123).
- State machine design decisions (no automatic return to AUTO, 200 ms + 10 ms = 210 ms ≤ 300 ms): good, only the FAULT and watchdog points in MA-2 need alignment.
- Gantt content: dependencies, critical path and floats are arithmetically correct (see MA-6); keep the critical-path highlighting and the milestone lines.
- L5 cost table with brand, type, price, shop, date; totals and 18% contingency are correct.
- Design-review structure of the deck (slides 3–33) matches Table 12.1 (p. 214), including preliminary results from the model (slide 17) and the project-plan summary (slides 31–32).

## 6. Questions a supervisor could ask, given this source

1. "Where is the composition layer on your block diagram?" Slide 20 does not show M3.7; Table 2 and slide 22 do. Not answered on the diagram until CR-1 is fixed.
2. "Who decides the region, and does c use the old or new region?" Slides 22, 25, 26, 27 say different things (CR-2). Slide 26 explains the logic, not the module.
3. "Your DFD level 1: does it have the same inputs and outputs as level 0?" Not as drawn (CR-1, MA-1).
4. "What happens after FAULT? How does the watchdog differ from FAULT?" Slide 24 says restart only; slide 34 says restart to INIT (MA-2).
5. "How do you test each module before integration?" Only B500 acceptance tests are defined (MA-3); slide 31 puts unit tests after integration (MA-4).
6. "What is the slack in your schedule? What gets cut if Jetson timing fails in week 17?" Slide 31 gives the 4-week float of A but no total buffer (MA-7). B300 2.3 names the laptop as fallback with P99 ≤ 50 ms, which answers the Jetson part.
7. "What if the ESP32 loses power?" Slide 34 has no row (MA-8). Slides 18–20 answer the general case (base layer keeps last setpoint), not power loss.
8. "Is 99.9% reliability a failure rate?" Slide 15 explains the success-run statistic (0.05^(1/n)) but does not say it is per command, not R(t) (MA-8).
9. "How many people are in the 38 person-weeks, and who covers if one is ill?" Slide 31 gives owners B/Y only (MI-7).
10. "Why does M1 do seven things in one module?" Not answered (MA-9).
11. "Is the cost of labour included?" Slide 32 states cash only; person-weeks not stated on the slide (MI-9).
12. "What is SOC / MFC?" Not defined on any slide (MA-11).
