# Audit PPA07: EL4090 W7 "Behaviour Modelling, Implementation Schedule & PoC Plan" (B300-B)

## 1. Header

- Source id: PPA07. Title: EL4090 Proposal of Final Project, W7 "Behaviour Modelling, Implementation Schedule & PoC Plan" (EdUnex, May-26). File: `/home/claude/830102726/course/ppa/ppa-07_b300-b.pdf`.
- Read: all 33 pages (text extraction of every page; the example diagrams and tables on pp. 5, 11, 12, 15, 16, 19, 20, 23, 29-32 were read through the transcription's description of them, not as page images). The transcription `.../Markdown transcription/7.md` was read in full.
- Limitation: **7.md is a slide-by-slide transcription of the PDF, not a lecture recording.** It adds nothing spoken. Any rule the lecturer gave only orally (for example how float is to be shown) cannot be checked here. The PDF gives only the learning objective "determine the critical path and calculate float times" (p. 2) and shows no critical-path example. Cost and FMEA are not covered by PPA07; they come from other decks and are judged here only for internal consistency.
- Deliverables read in full: B200-002 (14 pp.), B300-001 (17 pp., text and figures `state, flow, dfd, gantt, scurve, l0, l1`), slides.md (37 slides). Focus: B300 §3.2 to §4, L3 to L7, slides 24-27, 28-34. B100 rev. 2 §3.5 (Tabel A10) was read for the schedule trace.
- Computation checks were run on `build/fig/calc.json` (critical path, floats, person-weeks, AHP).

## 2. Requirements from the source

| # | Requirement | Page | Level |
|---|---|---|---|
| R1 | Behaviour models complement functional decomposition (what) with behaviour (how): dynamics, sequencing, interactions. | 7 | RECOMMENDED |
| R2 | Use a state diagram for systems with memory ("can the same input give different outputs?"); states plus transitions triggered by events/conditions; suited to controllers and embedded systems. | 10 | REQUIRED (if used) |
| R3 | State diagram symbols: state (rounded rectangle), initial state (filled circle), transition arrow, final state (circle with ring). Example frames the model with Module / Inputs / Outputs / Functionality. | 11-12 | REQUIRED (symbols), RECOMMENDED (frame) |
| R4 | Flowchart: sequence of operations, decisions, branching. Symbols: terminator, process, elaborated process, decision, data (parallelogram), stored data, displayed data, direct data. Example has Start/End terminators and a loop. | 14-16 | REQUIRED (symbols) |
| R5 | DFD: data view; no control or sequencing; concurrent processes allowed; focus on what data is processed, not control logic. | 18 | REQUIRED |
| R6 | DFD symbols: process = rounded rectangle; data flow = labelled arrow; data store = open rectangle; interface/external entity = square (source/sink). Example has Module / Inputs / Outputs frame. | 19-20 | REQUIRED |
| R7 | Strengths and limits: DFD has no timing/control flow and no explicit state; state diagram not focused on data; flowchart scales poorly. Choose the tool for the aspect modelled. | 22 | RECOMMENDED |
| R8 | Workflow: requirements, level 0, **at least 3 alternatives with concept selection (AHP or Pugh)**, level-1 architecture, then a behaviour model of each level-1 subsystem (state diagram, flowchart **OR** DFD level 2). | 23 | REQUIRED |
| R9 | Level 0 and level 1 decomposition kept (inputs/outputs preserved) before behaviour modelling. | 5, 23 | REQUIRED |
| R10 | Planning translates the decomposition into an executable plan, between design and B400/B500; WBS = what to do, Gantt = how long. | 25 | REQUIRED |
| R11 | WBS: hierarchical decomposition; levels Project (0), major deliverables (1), subsystems/modules (2), tasks (3+); each element clearly defined, assignable, measurable. | 26 | REQUIRED |
| R12 | WBS planning steps: define final deliverable; decompose into subsystems/components (reuse functional decomposition and behaviour modelling); break into tasks with **deliverables, responsibility, estimated duration**; no overlap between tasks, nothing left out. | 28 | REQUIRED |
| R13 | WBS table columns in the example: ID, Activity, Description, Deliverables/Checkpoints, Duration, People, Resources, Predecessors. | 30-31 | RECOMMENDED (format) |
| R14 | Gantt: tasks from WBS, timeline, duration bars, **dependencies**, **milestones**; each WBS task is one Gantt entry; hierarchy/grouping preserved. | 27, 32 | REQUIRED |
| R15 | Gantt steps: estimate duration, define dependencies (sequential or parallel), assign start/end, identify milestones. | 28 | REQUIRED |
| R16 | Determine the critical path and calculate float times. | 2 | REQUIRED (learning objective) |
| R17 | Schedule must meet requirements on time and within budget, coordinate the team and track progress. | 25 | REQUIRED |
| R18 | Tasks are traceable to the design modules (system decomposition drives the WBS; the example's three tasks map to the three block groups). | 28-29 | REQUIRED |

## 3. Compliance matrix

| R# | B200 | B300 | Slides | Status | Evidence |
|---|---|---|---|---|---|
| R1 | - | §3.2 intro, Gambar 3-5 share module names with Gambar 2 | 24-27 | MET | "Ketiganya memakai nama modul yang sama dengan Gambar 2". |
| R2 | - | §3.2.1, Gambar 3 | 24 | PARTLY | Mode state machine is the right use. The memory test is not stated. Gambar 3 and the flowchart disagree (see issue 6). |
| R3 | - | Gambar 3 | 24 | PARTLY | Rounded states, filled initial circle, labelled transitions: OK. No final state and no statement that none exists. No Module/Inputs/Outputs frame. |
| R4 | - | Gambar 4 | 25 | PARTLY | Decisions and branches present. No Start/End terminators, no data (parallelogram) symbol for I1/I2, all steps are rounded boxes, a dashed non-standard box. |
| R5 | - | §3.2.3, Gambar 5 | 27 | PARTLY | Data view mostly kept. M3.7 and I6 missing; some flows inconsistent with text (issues 7, 8). |
| R6 | - | Gambar 5, Gambar 1 | 27, 18 | CONFLICT | Processes are circles, not rounded rectangles. Gambar 1 is called "DFD tingkat 0" but has no interface squares. |
| R7 | - | §3.2 intro (one sentence) | - | PARTLY | Three tools used, but no reason given per tool. |
| R8 | B200 not applicable | §2.1-2.2, Tabel 1, L2 | 18, 19 | MET | Three concepts K-A/K-B/K-C; AHP with CR = 0.003; weighted matrix. |
| R9 | - | Gambar 1, 2; §3.1 | 18, 20 | MET | Level 0 and level 1; inputs/outputs retained. |
| R10 | - | §4, L7 | 31 | PARTLY | Plan exists but WBS is one sentence. |
| R11 | - | L7 | 31 (pointer only) | MISSING | No hierarchy beyond one flat level; no deliverable per element. |
| R12 | - | L7, §4 | 31 | PARTLY | Durations, predecessors and owners exist (L7, Gantt labels). No task deliverables. Some modules have no task (issue 5). |
| R13 | - | - | - | MISSING | No table with deliverables, resources, predecessors per task. |
| R14 | - | Gambar 6 | 31 | PARTLY | Tasks, week axis, bars, two milestone lines. No dependency arrows, no start/finish, no grouping, no WBS ids. |
| R15 | - | §4 | 31 | PARTLY | Durations and predecessors only in L7 prose. |
| R16 | - | §4, L7 | 31 | PARTLY | Critical path stated and correct (checked). Float given only for A (4). No table of ES/EF/LS/LF/float; no network diagram. |
| R17 | B200 §2.1 constraint (2 people, 32 weeks, Rp1,5 juta) | §4, L5, L7 | 31, 32 | CONFLICT | 38 person-weeks do not fit 2 people for 16 weeks (issue 1). Cost within limit (checked). |
| R18 | B200 L1 (to B300 elements) | L1, L7 | 4, 31 | PARTLY | B300 L1 traces SP to modules; the schedule does not trace modules to tasks (issue 5). |

## 4. Issues

### CRITICAL

**1. The schedule is not feasible for two people, and slide 31 shows the numbers that expose it.**
- Where: B300 §4 and L7 ("kurva-S ... total 38 orang-minggu"), Gambar 6; slide 31 ("38 orang-minggu"); source R17, R12 (p. 25, p. 28 "responsibility ... estimated duration").
- What: EL4091 has 16 weeks and two people, so 32 person-weeks of capacity at one task per person per week. The plan books 38 (tasks H, I, M, O count twice). Counting from `calc.json`: Bennaya carries two tasks in weeks 17 and 18 (B and C), and again in week 31 (N and O). Yoga carries two tasks in weeks 17 (A, D), 19 (D, E) and 20 (E, G). Before HIL integration (weeks 17-21, five weeks), Yoga's tasks A, D, E, G need 8 person-weeks and Bennaya's B, C, F need 7. That is 15 against 10 available. B100 Tabel 10/§2.3 assumes 10 h per person per week; at that rate the plan needs about 380 h in EL4091 against 320 h available. The critical path (16 weeks, float 0) is computed without resource limits, so "milestone HIL akhir minggu 22" and every float value are not defensible as written.
- Fix: either (a) state the unit and show it fits ("1 orang-minggu = 10 jam; kapasitas 2 × 16 × 10 jam = 320 jam; rencana ... jam"), reduce task loads to fractions, and show a per-person load row under the Gantt; or (b) resource-level the plan (serialise A, D, G behind E for Yoga; C behind B or F earlier for Bennaya) and recompute the path and the 22-week milestone. Suggested text for L7: "Satuan orang-minggu = 1 orang × 10 jam. Beban per minggu per orang ditunjukkan pada Gambar L1b; tidak ada orang yang dijadwalkan melebihi 1 orang-minggu per minggu setelah perataan beban."

### MAJOR

**2. No real WBS.** Where: B300 L7 (one sentence listing six level-1 groups), slide 31. Source: R11, R12, R13 (pp. 26, 28, 30-31). Problems: only one level; no deliverable or checkpoint per task; no resources; Gantt entries use letters A-O, not WBS ids; group (1) "parameter dan model, A–C dan F" puts A (Jetson timing test, a hardware task owned by Y) under model work; group (5) "uji, I–N" is six tasks with no substructure. Fix: add a table in L7 with columns ID | Aktivitas | Deskripsi | Luaran/titik periksa | Durasi (minggu) | Orang | Sumber daya | Pendahulu, using ids 1 to 6 for level 1, 1.1... for tasks, and map A-O onto them. Each task needs a measurable deliverable, for example "B: berkas parameter biner + CRC-32 yang lolos muat di INIT (uji I4)"; "E: firmware M3.1-M3.6 yang lolos uji unit CRC, mode, pembatas"; "K: rekaman penganalisis logika T-SP3, T-SP5 (180 percobaan)".

**3. The Gantt omits dependencies, dates and grouping; milestones are unlabelled lines.** Where: Gambar 6, slide 31. Source: R14, R15 (pp. 27-28, 32 example has dependency arrows, start/finish/duration columns, grouped summary bars with milestone markers). Fix: redraw `gantt.png` with (i) elbow arrows for the predecessors listed in L7, (ii) columns Mulai/Selesai/Durasi, (iii) summary bars for the six WBS groups, (iv) diamond markers named "M-B400: integrasi HIL (akhir minggu 22)" and "M-B500: laporan B500 (akhir minggu 32)". Add one line on the slide: "Panah = pendahulu (L7)".

**4. Critical path and float are asserted but not calculated on the page.** Where: B300 §4 and L7; slide 31. Source: R16 (p. 2, learning objective 5). I recomputed from the L7 network: the path B→E→H→I→J→M→O (2+3+1+2+3+3+2 = 16) and C→F→H are correct; floats are A 4, D 1, G 1, K 1, L 5, N 1, others 0 (L shows 5 in `calc.json` and in the hatch on Gambar 6, but the text does not give it). Fix: add Tabel L7 with ES, EF, LS, LF, float per activity, and one worked line: "Float = LS − ES; D: ES 0, LS 1, float 1 minggu". Draw the network (nodes with duration, ES/EF/LS/LF) as Gambar L2; the text says "jaringan aktivitas pada simpul" but no figure exists.

**5. Schedule tasks do not trace to all design modules or all B500 tests.** Where: B300 L7 vs Tabel 2, L1; slide 31. Source: R18, R12 (p. 28 "all the works must be included"). Gaps: M3.7 composition layer (SP1d-e) has no firmware task (E covers only M3.1-M3.6); M4 display/button firmware (OLED SPI driver, debounce) appears in no task (D and G are hardware); M2.3 error/defect injection and M2.4 recorder are inside C (3 weeks) without being named; M1 composition analysis J*(x), x*(0) is in no task; "T-SP1 komposisi (7 hari)" and the 8-hour test in B200 L1 are not named (J, M are broad). B100 Tabel A10 weeks 29-32 also include "perbaikan, pengulangan uji, analisis biaya, demonstrasi penerimaan"; none exists in A-O. Fix: add tasks or sub-rows: "E2 Firmware M3.7 + I6 (1 minggu, Y)", "E3 Driver M4 (OLED, LED, tombol)", "B2 Analisis komposisi M1", "P Perbaikan dan pengulangan uji (2 minggu)", "Q Demonstrasi penerimaan". Add a trace table "Modul → tugas → uji" to L7.

**6. No schedule contingency; plan ends exactly at week 32.** Where: B300 §4 ("jalur kritis ... 16"). Critical path length 16 = the whole EL4091. Float 0 on seven tasks, and the B100 rework weeks are not planned (issue 5). Source: R17 (p. 25 "on-time"). Fix: add a stated buffer (for example 1 week before the report) or state the risk response: "Bila H terlambat satu minggu, J dipadatkan menjadi 2 minggu dan SP7 dikerjakan paralel [ASUMSI]". Name the fallback for A (Jetson fails: laptop host) as a schedule branch.

**7. State diagram and flowchart disagree; manual setpoint is not modelled.** Where: Gambar 3 vs Gambar 4, B300 §3.2.1-3.2.2; slides 24-25. Source: R2, R5 (p. 10 state = net effect of past inputs; p. 18). (a) Gambar 4 sends any invalid I1 frame to BACKUP regardless of mode; Gambar 3 has BACKUP only from AUTO, and MANUAL has no transition on bad data. B200 SP5 (Tabel 7) tests bad frames, and the model in MANUAL is unspecified. (b) Gambar 3 says MANUAL has "setpoint dari operator" and Gambar 1 has the input "langkah setpoint manual", but Gambar 4's non-AUTO branch only holds the last u; no step is read from the buttons. (c) The text says "lima keadaan" but §3.2.1 never describes FAULT; FAULT appears only in the figure and L6. Fix: add a transition "MANUAL → BACKUP: data tidak valid" (or state that the check only applies in AUTO and change the flowchart box to "tandai tidak valid; bila mode = AUTO → BACKUP"); add a flowchart step "mode = MANUAL: baca langkah setpoint dari tombol, batasi laju 1%/s"; add one sentence on FAULT: "FAULT dimasuki bila hash atau rentang parameter salah, galat internal, atau watchdog; setpoint ditahan dan hanya restart yang keluar."

**8. The composition layer M3.7 and interface I6 are absent from all three behaviour models.** Where: Gambar 3-5; B300 §3.2.3 and slide 27 note ("M3.1 sampai M3.6"). Source: R1, R5, R8 (pp. 7, 18, 23: behaviour of **each** level-1 subsystem). SP1d-e depends on M3.7, but the DFD has seven processes and no flow for the key fractions and inventory indicators (I6) or the fill-rate output (part of I2); the flowchart shows no "tiap 60 siklus" branch (it appears only in the slide text). Fix: add process "8 Lapisan komposisi (tiap 60 s)" with flows "fraksi kunci, indikator inventori" in (from process 1) and "rasio FF, laju pengisian" out (to process 4), and a diamond "siklus ke-60?" in Gambar 4; update "tujuh proses" to "delapan proses".

**9. DFD notation and content deviate from the deck and from B300's own text.** Where: Gambar 5, B300 §3.2.3, slide 27, Gambar 1. Source: R5, R6 (pp. 18-19). Points: (a) processes are circles; the deck uses rounded rectangles. (b) Gambar 1 is called "DFD tingkat 0" but shows no external entities (squares) and no process symbol; the balancing claim "aliran masuk dan keluarnya sama dengan tingkat 0" cannot be checked visually. (c) D2 Rekaman flows straight to the external entity Arsip; a store should be read by a process. (d) The text says D2 is written "oleh semua proses yang menentukan keputusan", but only processes 3 (u) and 5 (kejadian) feed process 6; y, z and c are not recorded in the figure though M3.6 records "data". (e) The figure takes "mode, daerah" from process 5, but Tabel 2 assigns region selection (with hysteresis) to M3.3 and Gambar 4 puts it in the cycle; the DFD therefore places region logic in the mode manager. (f) The operator's manual step flows nowhere (see issue 7b). Fix: redraw with rounded rectangles and label Gambar 1 with the same entity squares (Kilang virtual, Operator, Insinyur M1, Arsip); add flows 1→6 "data", 2→6 "c, margin"; route D2→"7 atau proses ekspor"→Arsip; move "daerah" to process 3. One line to add under Gambar 5: "Lingkaran = proses; persegi = entitas luar; garis terbuka = penyimpan data" if circles are kept on purpose, but then state it as a deviation.

### MINOR

**10. Flowchart notation.** Gambar 4 / slide 25. Source: R4 (pp. 15-16). No Start/End terminators; I1 reception and I2 transmission drawn as processes, not data symbols; "tugas 10 ms terpisah" is a dashed box with no standard meaning; the flowchart has a loop in practice (wait for next frame) but no arrow back. Fix: add "Mulai/Selesai" terminators, parallelograms for "Bingkai I1" and "Bingkai I2", and an arrow from "selesai, tunggu bingkai" back to the first box; show the 10 ms watchdog as its own small flowchart or as a note.

**11. S-curve axis is off by one and the unit is undefined.** Gambar L1 (`scurve.png`). The script plots `weeks + 1`, so the first point (end of week 17) is labelled 18 and the curve reaches 100% at "33", while the plan ends at week 32. The curve is nearly linear, so "S" is not visible; no unit is given for the y-values. Fix: plot `weeks` as "Akhir minggu ke-" (17 to 32), label the axis "Kemajuan rencana kumulatif (% orang-minggu, total 38)", and add the week-22 B400 marker.

**12. Behaviour models lack the Module / Inputs / Outputs frame and the reason for each tool.** §3.2, slides 24-27. Source: R3, R6, R7 (pp. 12, 16, 20, 22). Add under each figure a two-line frame, for example for Gambar 3: "Modul: M3.5 manajer mode. Masukan: tombol MODE, status data, hash. Luaran: mode, LED. Dipakai karena pengendali memiliki memori (masukan sama, luaran berbeda menurut mode)."

**13. Schedule has no procurement task and uses project weeks only.** Gambar 6. The deck example includes a purchase task of 10 days; here PCB fabrication (D) is the only order step, while ESP32 cadangan, OLED, logic analyser and passives (Rp202.200 plus passives Rp150.000) are not scheduled. Gambar 6 uses "minggu proyek 17-32" with no calendar dates. Fix: add "pesan komponen (1 minggu, Y)" before G and one line mapping week 17 to its calendar date.

**14. Cost differs from B100 without explanation.** B300 L5 and slide 32: Rp1.312.200 versus Rp1.110.000 in B100 Tabel A. The increase of Rp202.200 equals the spare ESP32 (81.500), OLED (31.000) and logic analyser (89.700). The arithmetic of L5 is right (subtotal 1.112.200; 200.000 = 18%; sisa 187.800). Fix: one sentence in L5: "Dibanding B100 (Rp1.110.000), tiga pos ditambahkan: ESP32 cadangan, OLED, dan penganalisis logika (Rp202.200); total tetap di bawah batas."

**15. AHP break-even.** B300 §2.2.2 says K-C wins only if C5 weight ≥ 0,61. Recomputing with the weights in `calc.json` (other weights rescaled proportionally) gives 0,600. Change to "≥ 0,60" or state the rescaling rule.

**16. The failure table (L6, slide 34) is not rated.** It has detection, response and test, but no severity or likelihood column, and the slide id is "fmea". PPA07 does not require FMEA. Either rename "Tabel mode kegagalan" or add S/O/D columns. Missing modes: I2 link loss from M3 to M2 (M2.2 holds setpoint, but L6 has no row), USB power dropout/brownout on M5, Jetson overload (fallback in §2.3).

**17. B500 unit-test placement.** Task I "Uji unit dan integrasi" (weeks 23-24) is in B500, but B100 Tabel A10 puts "pengukuran tenggat dan respons data gagal" in B400 (weeks 17-22), and §3.2.4 says the SP3 budget is "diukur pada uji unit dengan TP4". Clarify which timing measurement is B400 and which is B500, or move the unit test into H.

## 5. Do not change

- Concept selection: three alternatives K-A/K-B/K-C, AHP weights, CR = 0,003, weighted totals 4,60/2,61/3,32 (recomputed and correct), and the sensitivity statement (R8). Keep Tabel 1 and L2.
- Level 0 / level 1 decomposition with preserved I/O and consistent module names across Gambar 2-5 (R1, R9).
- Critical path text "B→E→H→I→J→M→O dan C→F→H" and the A float of 4 weeks: both recomputed and correct. B400 = weeks 17-22 and B500 = 23-32 match B100 Tabel A10.
- The WBS responsibility split (B = model/kendali/uji proses, Y = perangkat/komunikasi/uji waktu) matches B100 §3.5.
- Table 4 (algorithm and component alternatives with a numeric basis), the SP3 time budget and the error budget (L4); the state machine's guard that AUTO is never entered without operator action.
- L5 cost arithmetic (checked); L1 trace table.
- Slide 31 pairing of the Gantt with the A-float explanation and the B/Y legend.

## 6. Questions a supervisor could ask (from the slides), given PPA07

1. "Dua orang, 16 minggu, tetapi 38 orang-minggu: siapa mengerjakan apa pada minggu 17-18?" Slide 31 states 38 but does not answer; documents do not either (issue 1).
2. "Mana WBS-nya, dan apa luaran tugas E?" Not on the slides; L7 has no deliverables (issue 2).
3. "Apa yang terjadi bila tugas H terlambat satu minggu?" No contingency (issue 6).
4. "Mengapa panah ketergantungan tidak ada pada Gantt?" Slide 31 does not show them (issue 3).
5. "Bagaimana float K dan D dihitung?" Only A is given; L7 has the rule but no table (issue 4).
6. "Pada mode MANUAL, apa yang terjadi bila bingkai rusak?" Slide 24 shows BACKUP only from AUTO; slide 25 sends any bad frame to BACKUP (issue 7).
7. "Di mana lapisan komposisi pada diagram alir dan DFD?" Only in slide 25's text line (issue 8).
8. "Mengapa tiga alat pemodelan sekaligus, bukan satu?" Not stated (issue 12); the deck allows "OR".
9. "Mengapa DFD memakai lingkaran?" Not answered (issue 9).
10. "Mengapa jalur kritis dimulai dari B dan C, bukan dari pengujian Jetson?" Answered on slide 31 (A has float 4 but is scheduled early).
11. "Mengapa biaya naik dari Rp1,11 juta (B100) ke Rp1,31 juta?" Not answered on slide 32 (issue 14).
12. "Mengapa unit test di B500, bukan B400?" Not answered (issue 17).

Counts: CRITICAL 1, MAJOR 8, MINOR 8.
