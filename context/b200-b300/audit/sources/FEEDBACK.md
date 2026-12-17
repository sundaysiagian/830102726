# FEEDBACK audit: B200-002, B300-001 and the 37 slides against everything supervisors, Monev and course reviewers have said

Source id: FEEDBACK. Audit date 17 Dec 2026 (morning of the 10:00 presentation). Findings in English, proposed replacement text in Indonesian.

## 1. Header: what was read

Read in full:
- `Guidance/PROF.md`, `CLASS.md`, `HAND.md`, `ELI.md` (W9/Notes). All four audit the B100 draft-3 deck (22 slides), not B200/B300. HAND.md was read for its first 9,000 characters and the rest was not read; ELI.md was read for its summary, the Capstone Guide section, the issue register E1–E25 and the correction order; PROF.md and CLASS.md were read to the end of their priority-change lists (the closing paragraphs may be cut off).
- `Reviews/B100-TA2627.01.038_catatan_audit.md`, `Dieter's fixes.md` (its §1–§6 fix section plus the ELI part it copies), `W9_audit_handover.md` (sections 1, 3, 10, 13 only; it concerns the W9 model run, not the documents).
- `course/notes/00b_EEDays2025_feedback.md` and `14_EEDays2025_final_check.md`.
- `context/feedback/`: the four Risvan notes (27 Nov progress report, 28 Nov answers, earlier notes, 4 Dec feedback), `bimbingan-1-notes.txt`, and the whole WhatsApp group chat (9 Sep to 14 Dec). The `img` folder was not opened.

Deliverables read: B200.txt and B300.txt in full, slides.md in full (all 37 slides and notes). The PDF pages were not viewed as images; only text, fonts and link annotations were inspected, so figure content was not checked. For traceability I extracted text from B100 rev. 2 and the Monev slides and checked the P/O/N chain, Tabel 8 and Tabel A4.

Could not check: signatures on the physical copies, whether the figures PNG match the text, the rest of HAND.md, and any feedback given orally and not in the notes (Pak Rahmat's comments exist only as the team's relayed quote of 29 Oct 11:58; Pak Bayu's and Pak Nur's guidance is only what is in the chat).

Honest overall verdict: most written requests have been answered somewhere. The gaps are (a) two Monev commitments that B100 Tabel 8 made and B200 does not carry (composition transients, response/oscillation), (b) a mis-cited and internally inconsistent T27 test set, (c) the slides, which follow the documents faithfully but not Pak Risvan's stated presentation style (goal first, explain the plant, graphs not tables), and (d) several items still open that the supervisors themselves assigned.

## 2. Requirements from the source

Format: R# | who, source, date | what was asked or expected | type. Type is REQUIRED (an explicit instruction or a document rule) or RECOMMENDED (a stated habit or expectation of a reviewer).

### Pak Risvan Dirza (industrial supervisor)
- R1 | Risvan, chat 3 Oct | Question to answer: how to optimise a 3-cycle LNG plant without RTO; success = least loss; loss from optimum; define objective, constraints, decision variables, run IPOPT. Constant-composition SOC studies are unrealistic because MFC value lies in composition flexibility. | REQUIRED
- R2 | Risvan, notes before 27 Nov (undated) | Present in order goal, problem, method, result; show the objective function first; "goalnya itu definisi dari fungsi objektif". | REQUIRED
- R3 | Risvan, same notes | Explain the plant: what each compressor and heat exchanger is for, phase behaviour at each line, how composition changes phase limits; "kalau menjelaskan kurang tepat, nanti diserang penguji". | REQUIRED
- R4 | Risvan, same notes | Prefer graphs with legend and axis definitions over tables ("satu slide tiga angka saja"); short slides. | RECOMMENDED
- R5 | Risvan, same notes | Make a Gantt chart. | REQUIRED
- R6 | Risvan, same notes and chat 14 Nov | Operating cost is gas burnt in the gas-turbine generator at 9 USD/MMBtu; show the MW to MMBtu conversion; CO2 penalty in the objective; mainland power set to zero; electricity price is not an extra constant. | REQUIRED
- R7 | Risvan, same notes and chat 14 Nov | Initial point decides which local optimum is found; check by mapping the cost over combinations of MVs (contour map) and use loss to show where the solver lands. | REQUIRED
- R8 | Risvan, chat 14 Nov | Review each equipment's parameters and constraints for practical realism. | REQUIRED
- R9 | Risvan, chat 14 Nov; notes 27 Nov; chat 8 Dec | Ratio control must be defined before composition can be optimised; three ratio controls (before LIQ, before SUB, "from System 27" into precooling); ratio control is part of the relevant subsystem. | REQUIRED
- R10 | Risvan, chat 28 Nov (Q3, Q4) | System 27 = nitrogen removal; its flow is liquefied product without N2. "Kita perlu identifikasi outletnya": the outlet where excess refrigerant leaves after make-up is a task for the team. | REQUIRED (task)
- R11 | Risvan, notes 27 Nov | Static model is enough for the optimum; "kalau mau pakai PID tuning harus punya dynamic model"; dynamic model seen from mdot (set to zero for static); build a simple dynamic model from mass balance later. | REQUIRED
- R12 | Risvan, chat 28 Nov | Use Peng-Robinson; SRK only with strong reasoning. | REQUIRED
- R13 | Risvan, chat 28 Nov | Start with what runs (Verheyleweghen code), then raise parameters slowly to actual ones; per-equipment 12 steps; minimise generic AI use before understanding. | REQUIRED (modelling, presentation only)
- R14 | Risvan, chat 25 Sep | Do not claim to solve problems at Equinor; the study is far below TRL 7; naming him as at Equinor is allowed. | REQUIRED
- R15 | Risvan, chat 29 Oct (answers to Monev) | In practice dynamics are handled manually by operators and should be considered; optimum is usually at constraints; basic control is the bottom layer (safety, stability, local, low delay, routine calibration); SOC computed once at start or at most once a year; RTO/gradient estimates are risky; safety margin can be cut with MPC instead of PID, "back off 5% itu sangat costly"; use anti-windup for switching. | REQUIRED / RECOMMENDED
- R16 | Risvan, 4 Dec feedback on equipment 1 | Seawater is a disturbance, not a CV; MV is mostly feed gas flow; contour map against Tso with all constraint lines C1 to C4 on one graph; after SOC the solver is no longer needed; optimum almost always lies on constraints; PID of active constraint control gives optimal performance; adjust scenarios. | REQUIRED (model), RECOMMENDED (presentation)
- R17 | Risvan, chat 29 Oct | Wants a flowsheet, explanation of scenarios and why they were chosen, and a cost/revenue table per scenario before a presentation session. | REQUIRED

### Pak Anggera Bayuwindra (Bayu), Pak Nur Ahmadi
- R18 | Bayu, chat 29 Oct | B200-level specifications (B100 §2.2.1) belong in B200; use qualitative rubric rather than invented quantitative scoring for alternatives; include stakeholder analysis in B100. | REQUIRED
- R19 | Bayu and Nur, chat 15 and 21 Sep | Funding form: purchases must be TA-related (microcontroller, PCB, 3D printing), maximum Rp500,000 per person from the prodi; Nur asked "kenapa dikali 6" for a subscription. | REQUIRED
- R20 | Bayu, EE Days 2025 note (`00b`) | "Banyak nanya WHY-nya sesuatu. Hati-hati kalau nge-cite satu sumber multiple times." | RECOMMENDED
- R21 | Bayu and Nur, chat 14 Dec | B200-B300 must be ready for end of week; one joint guidance session Thursday 10:00; Bayu prefers daytime. | REQUIRED (schedule)
- R22 | Bayu, chat 26 Oct | The Monev lecturer is Pak Rahmat (from the TA team of lecturers) and Monev must be presented to him. | REQUIRED (done in B100 stage)

### Pak Rahmat (Monev), relayed 29 Oct 11:58
- R23 | Not only steady state: composition change takes time and changes thermodynamics; make sure it is safe during the transition. | REQUIRED
- R24 | The most economic optimum is not automatically the safest; explain safety considerations and margin, above all preventing liquid entering the compressor. | REQUIRED
- R25 | Optimisation may have no solution and computation time varies; prepare a fallback to the last setting. | REQUIRED
- R26 | Sensor accuracy: noise and delay; "kasih margin kesalahan pengukuran +-5%". | REQUIRED
- R27 | Automatic to operator take-over must be bumpless and seamless; explain how. | REQUIRED
- R28 | No cons of the solution are stated; give them. | REQUIRED
- R29 | "Justifikasi aja gimana ngitungnya, bahwa penghematan benar-benar ada." Ask Risvan: steady state or dynamics, and wrong sensor data. | REQUIRED

### Course and examiners (EE Days 2025, `00b`, `14`, and B100 audits)
- R30 | EE Days A | Every number has an origin and a reason; alternatives considered. | REQUIRED
- R31 | EE Days B | Pass/fail written before testing; each test linked to a spec. | REQUIRED
- R32 | EE Days C | Data credibility: n, sampling rate, statistic, tolerance; consequence if the spec is missed ("Bila tidak tercapai"). | RECOMMENDED
- R33 | EE Days D | Honest model-fidelity statement; benchmark results must match the reference, no "normalising" small differences. | REQUIRED
- R34 | EE Days E | Units everywhere, consistent table/figure numbering, complete abbreviation list, real checkable citations. | REQUIRED
- R35 | EE Days F, G, I | Plain-language summary first; problem 5W1H; no hedges ("mungkin", "diharapkan"); no "karena keterbatasan waktu". | RECOMMENDED
- R36 | EE Days H, J | Operator-facing spec, cost within budget, logbook and signed documents; Pedoman: at least 3 supervisor meetings per document logged, signed before week 16. | REQUIRED
- R37 | B100 audits E4, E5, E6 (ELI, PROF, CLASS) | Close the P/O/N chain, keep needs solution-neutral, reconcile 500 ms vs 100 ms. | REQUIRED
- R38 | B100 audits E8, E21 | Commit to a hardware path and a realisable, testable product. | REQUIRED
- R39 | B100 audits E22, E23 (ELI) | Separate verification (spec) from validation (need); say what a virtual model can and cannot show; do not convert simulated savings into plant benefit. | REQUIRED
- R40 | B100 audits E7, E12, E13 | Criteria traceable to needs with scoring rationale; define every acronym once; both NIMs and "Capstone Engineering Design" on the cover. | RECOMMENDED
- R41 | `B100 catatan_audit` (28 Oct) | House conventions: team-made sources are not cited as references; internal hyperlinks on every citation (B100: 144 of 144); English terms in italics; no semicolons stringing sentences; summary 300 to 500 words. | RECOMMENDED
- R42 | Dieter's fixes §3 and §6 | Solution-neutral specifications with metric, unit, target; separate NRE/prototype budget from deployment economics and give a break-even. | RECOMMENDED

## 3. Compliance matrix

Status: MET, PARTLY, MISSING, CONFLICT. Slide numbers are the 37 slides of slides.md.

| R | B200 | B300 | Slides | Status | Evidence |
|---|---|---|---|---|---|
| R1 | 1.1, 1.2, 2.1 SP1 | 2.2, Tabel 4 | 3, 8, 9, 28 | MET | B200 1.1 states product without RTO online; J_opt by IPOPT with 30 starts; loss = J - J_opt; composition layer (SP1d-e). |
| R2 | 1.1 (plain language first) | 1.1 | 1, 3 | PARTLY | Documents open with the goal. Slide 1 goes to slide 2 (index) and 3 (Monev chain). The objective J appears only on slide 6; the purpose of the product is stated first on slide 18. No "goal, problem, method, result" arc (Issue 1). |
| R3 | 1.1 only | - | none | MISSING | No slide explains the MFC (three cycles, why three stages, compressors, SWHE, what phase limits mean). Slide 17 has only a temperature chain. B100 audit and Risvan's notes ask for exactly this. |
| R4 | - | Fig. 1-6 | 19 of 37 slides are tables (4,5,7,9,10,14,15,16,17,19,21,22,23,26,28,29,30,32,34); 7 have figures (1,18,20,24,25,27,31); one real data chart (30) | PARTLY | Chart on slide 30 is the only plot of results. No loss-vs-disturbance or constraint-map graph (Issue 2). |
| R5 | - | 4, Fig. 6, L7 | 31 | MET | Gantt with critical path, float, WBS and S-curve. |
| R6 | L2 formula, 1.1 | - | 6 (formula only in notes) | PARTLY | B200 L2 gives 9 USD/MMBtu, EPA 53.06 kg/MMBtu, eta_GT 0.42, mainland power zero, CO2 price [ASUMSI]. Slide 6 shows 130.59 USD/h per MW but not the conversion or the 9 USD/MMBtu (Issue 11). |
| R7 | 2.1 definition of J_opt; L4 | - | 6, 17 | PARTLY | "30 starts return to the same value" answers the initial-point worry; no contour/loss map shown anywhere (Issue 2). |
| R8 | 2.1.2, L4 SP8 | L4 | 10 | PARTLY | Limits sourced ([12],[13],[14],[15],[16]) and flagged; motor MW vs MWe open; model power 139.5 MW vs 127 MW at eta_s 0.82 [ASUMSI]. |
| R9 | 2.1 "Komposisi", SP1d-e, abbreviations FF-1/2/3 | M2.2, M3.7, I6 | 9, 33 | PARTLY | Three ratio controls defined and modelled; their outlet and the C2/C3 source are still open (Issue 3). |
| R10 | SP1 "Alasan" | L6 | 9, 33 | PARTLY | Open list on slide 33: exit of each loop that balances make-up, and whether C2/C3 exist. This is the exact task given on 28 Nov. |
| R11 | L3 | M2.1, Tabel 4 | 21, 28, 29 | PARTLY | Quasi-steady EO plus first-order lag and delay; tau from assumed holdups [ASUMSI]; PI by SIMC. Risvan said PID tuning needs a dynamic model (Issue 5). |
| R12 | 2.1 text, 2.3.7 | - | 5, 16 | MET | PR in the plant model; SRK only for the Jensen-Skogestad benchmark, explained in note of slide 16. |
| R13 | - | - | 5 (note) | MET | Slide 5 row "dibangun alat demi alat dengan 12 langkah". |
| R14 | 1.2 and constraints "tanpa data kilang" | 1.1 | 1, 5, 17 | PARTLY | Equinor is not claimed anywhere. "Skala Hammerfest" (slide 5, 17) with no plant data may read as validation (Issue 17). |
| R15 | SP5, SP8 | 3.2.1, L6 | 24, 34 | PARTLY | Anti-windup/tracking and hold-last-setpoint present. Recompute interval of M1 absent; MPC alternative absent; 5% back-off cost not given (Issues 4, 13). |
| R16 | D includes seawater temperature as disturbance | M2.1, 3.2.2 | 7, 26 | MET (content), MISSING (graphs) | Seawater as disturbance and active-constraint regions are present. No contour/constraint plot. |
| R17 | L2, L4 | - | 7, 17 | PARTLY | Scenarios D, T27 explained; "why these" is thin for T27 and the B100 source is mis-cited (Issue C1). No cost/revenue per scenario (only USD/h). |
| R18 | whole document | AHP | 19 | MET | B200 holds the specifications; B300 AHP uses scores 1-5 with reasons, not invented quantitative claims. |
| R19 | Constraints para. | L5 | 32 | MET | All items TA-related; total Rp1,312,200 of Rp1,500,000. Split between prodi aid and own money not stated. |
| R20 | [1] cited 4 times, [12] 6 times | [5] 5 times | [3] and [4] on almost every slide | PARTLY | Self-references dominate; see Issue 10. |
| R21 | cover | cover | 1 | PARTLY | Both documents dated 16 Dec; "Diperiksa" and "Disetujui" dates and signatures are empty (Issue 9). |
| R22 | - | - | 3 | MET | Slide 3 repeats the Monev chain unchanged (verified: P1-P5, O1-O5, N1-N5 text equals B100 rev. 2 and the Monev slide). |
| R23 | SP1(d)-(e) 7-day run only; SP2 transient on D steps | M3.7 | 9 | MISSING | No specification that limits are respected during composition transition (Issue C2). |
| R24 | SP2 superheat >= 10 K | 3.2.2 override | 10 | MET (liquid to compressor), PARTLY (economic vs safe) | Superheat 10 K and override selectors; margin = E2 error, not a stated safety-margin policy. |
| R25 | SP5 | M3.5, L6 | 12, 24, 34 | MET | Hold last valid setpoint; optimisation is offline so online non-convergence cannot occur. State this explicitly (Do-not-change). |
| R26 | SP8b bias +-5% | L6 | 13, 34 | PARTLY | +-5% tested but "dampaknya dilaporkan"; no margin applied (Issue 4). |
| R27 | SP5 |du| <= 0.1% | 3.2.1 | 12, 24 | MET | Integrator tracking. |
| R28 | none | 2.2.2 | 19, 33 | PARTLY | Only "Masih terbuka" on slide 33. No explicit list of K-A's disadvantages. |
| R29 | L2, L4 | - | 5, 9 | PARTLY | Loss in USD/h and % given; no annual figure, no link back to B100 Mode A/B (Issue 7). |
| R30 | "Alasan" in every SP | Tabel 4 | 8-13 | MET | Arithmetic checked: 0.1 s/0.5 s = 1/5; 30 s < 134/4; 4.76/9 = 0.53 > 0.5; 0.05^(1/3600) = 99.92%; 0.05^(1/30) = 90.5%. |
| R31 | 2.3 "Kriteria Lulus" | L1 | 15, 16 | MET | Present for all eight SP. |
| R32 | 2.3 intro | - | 15, 16 | PARTLY | n, max, mean, SD, P99 and reliability stated. The "Bila tidak tercapai" row of rev. 001 is gone (Issue 6). |
| R33 | 2.1.7, L4 | - | 13, 17 | PARTLY | Jensen-Skogestad 10.796 vs 10.896 MW is -0.92% against a +-1% target (Issue 12). Property gap with an independent source (flagged in `00b`) not shown. |
| R34 | 1.4 | 1.4 | 35-37 | PARTLY | Monev and P&ID used in B200 without definition; DCS, RTO, DMA in B300 undefined (Issue 14). Units present. |
| R35 | 1.1 | 1.1 | - | MET | No "mungkin/kemungkinan/diharapkan" in B200 (0) and one "sekecil mungkin" in B300 (an idiom, fine). "sekitar/kira-kira" appears 9 times in B200 and 3 in B300, always with numbers. |
| R36 | cover | cover | 1 | PARTLY | See Issue 9. No evidence of logged guidance meetings in either document. |
| R37 | 2, L1 | L1 | 3, 4 | MET | P3 and the dangling O3 are fixed: P1-P5 exist; only 100 ms remains (500 ms removed). |
| R38 | 1.1, constraints | 2.3, L5 | 20, 32 | MET | ESP32 board against Jetson-hosted model, committed, budgeted. |
| R39 | L4 notes, 2.1.8 | - | 33 | PARTLY | Verification is detailed; need-level validation (B100 Tabel A4: the supervisor runs scenarios and judges N1-N5) is absent from B200, B300 and slides (Issue 8). |
| R40 | L1 | Tabel 1 | 19 | MET | Criteria C1-C5 derived from SP and constraints, with reasons. Scores are direct 1-5, not pairwise. |
| R41 | 0 hyperlinks (B100: 199) | 0 hyperlinks | - | PARTLY | Team-made references [11] (B200) and [13] (B300) reintroduced (Issue 10). |
| R42 | - | L5 | 32 | PARTLY | Student cash only; deployment economics live in B100. Acceptable for B200/B300; slides 5 and 9 quote USD/h. |

## 4. Issues

Ranking: CRITICAL = a reviewer would reject or the content is wrong; MAJOR = a committed or explicitly requested item is incomplete; MINOR = polish. The numbers C1, C2 and 1 to 17 are the ones used in the matrix above.

### CRITICAL

**C1. T27 is mis-cited, and SP2 demands zero violations on conditions the model cannot reach.**
- Where: B200 L2 Tabel L2 row T27 and §2.1.2 SP2 target; slide 7 (same row); slide 10; slide 17 (SP8 row); B200 L4 "Sepuluh kasus D".
- Evidence: B200 and slide 7 say T27 comes from "Tabel A4 B100" with seawater 3/6/9 °C. B100 rev. 2 Tabel A4 text says "suhu air laut 4/7/11 °C, aliran gas umpan 90/100/110%, dan batas daya 90/95/100%" and gives 4 °C and 11 °C as monthly averages for Hammerfest. The hottest B100 case (11 °C) is not tested; the coldest tested case (3 °C) is one for which the model has no valid reference (B200 L4: all 3 °C cases are in the 10 D cases without a valid optimum). SP2 requires "nol pelanggaran ... untuk T27" (27 conditions x 3,600 s) while 110% feed exceeds model capacity (about 107.8% at 9 °C, B200 SP8 "Alasan"); SP8 then says 110% is deliberately beyond capacity. The same condition is a pass-required test in SP2 and an expected-limit test in SP8.
- Source: Risvan 14 Nov ("review parameter dan constraint... realistis"), 4 Dec ("harus diadjust scenarionya"); EE Days A and B (every number traceable; pass/fail defined in advance); `00b` D.
- Fix: choose one of two honest forms and say it in B200 L2 and slide 7. (a) Re-cite T27 as a team revision of B100 Tabel A4 with the reason, e.g. "Air laut 3/6/9 °C menggantikan 4/7/11 °C pada Tabel A4 B100 karena kapasitas model pada 11 °C belum mencapai produksi penuh", or (b) restore 4/7/11 and report which cells are outside model capacity. Then split SP2: "T27 pada permintaan umpan 90% dan 100% harus lolos; pada 110% produk harus menurunkan batas laju umpan sehingga nol pelanggaran" (this is what B300 §3.2.2 already does: "batas laju umpan diturunkan"). Remove the contradiction between SP2 and SP8.

**C2. Safety during composition transition (Monev) is committed in B100 but absent from B200.**
- Where: B200 §2.1.1 SP1 ("keadaan tunak"), §2.1.2 SP2 test procedure (D x E2 and T27 only), L1 row "Tabel 8 B100, Monev -> SP8"; B300 M3.7; slides 4, 9, 13.
- Evidence: B100 Tabel 8 row 1 reads "Laju perubahan setpoint dan komposisi dibatasi. Transisi diuji dengan model dinamik yang memuat inventori refrigeran", checked by "SP1 (tunak dan peralihan dinilai terpisah) dan SP2". B100 Tabel A4 text says response to disturbances, oscillation and overshoot "tetap diuji". B200 SP1 applies only to "keadaan tunak"; the 7-day composition run (SP1 procedure step 5) measures cost only; SP2 is not applied to it; SP8 contains no composition transition. B200 has no specification for response, oscillation or overshoot at all.
- Source: Pak Rahmat 29 Oct (relayed by Ben): "ubah komposisi perlu waktu... ubah komposisi mengubah unsur thermodynamics... memastikan aman selama transisi"; Risvan 14 Nov notes (phase limits change as composition changes); Risvan 29 Oct (consider dynamic conditions).
- Fix: add one target to SP2 and one to SP1, and say so in L1. Indonesian text for SP2: "(g) Selama peralihan komposisi 7 hari pada laju pengisian yang dipakai, margin minimum setiap batas pada Tabel 2 tetap >= 0 dan laju perubahan setpoint tidak melampaui 1% rentang per detik." For SP1 add: "(f) Pada langkah gangguan D, IAE, overshoot dan waktu penetapan (2%) dilaporkan untuk TLNG dan superheat; overshoot TLNG tidak melewati batas -155 °C." Matching rows in Tabel 2, Tabel 3, Tabel 4 and slide 14.

### MAJOR

**1. Slides do not follow goal, problem, method, result, and never explain the plant (R2, R3).**
- Where: slides 1 to 6.
- Evidence: slide 2 is an index, slide 3 the Monev chain, slide 4 a traceability table, slide 5 a change table, slide 6 definitions. The first slide that states what the product does is slide 18; the plant (three cycles, role of each SWHE and compressor, why 3 stages, where phase change happens) is explained nowhere. B200 1.1 does this well in prose.
- Source: Risvan, notes before 27 Nov ("runutnya: goal, problem, metode, hasil"; "jelaskan kilangnya seperti apa, kompresor gunanya apa, heat exchanger gunanya"; "kalau menjelaskan kurang tepat, malah nanti diserang"); EE Days F.
- Fix: insert two slides after slide 1 (cutting slide 2's index to a strip or merging slides 4 and 5): (i) "Tujuan dan produk": one plain sentence ("Pengendali lapisan setpoint yang menjaga biaya operasi tiga siklus MFC dekat nilai terbaiknya ketika umpan, air laut, dan batas daya berubah"), the J definition and the nominal J_opt; (ii) "Kilang yang dikendalikan": block diagram of PR, LR, SR with compressors, SWHE, FF-1/2/3 and the product at -155 °C, drawn from the model, not from the restricted P&ID. Keep the document-section labels.

**2. Mostly tables, no graph of results (R4, R7, R16).**
- Where: 19 of 37 slides are tables; only slide 30 is a data chart; slides 8, 9, 17 and 26 hold the central results as numbers.
- Source: Risvan, notes before 27 Nov ("lebih banyak graphical information daripada table... satu slide tiga angka"), "tidak bisa bicara lokal dan global optimum kalau tidak ada contour map"; 4 Dec (contour map against Tso, constraint lines C1 to C4 and cost on one graph). Bayu and Nur question from the written slide, so the text must stay; the figure should be added, not replace it.
- Fix: add two figures from model v10: (a) loss L_SOC and L_BO (USD/h) against each D case or against seawater temperature, with the 2% line (slide 30 already has the style); (b) a cost-versus-seawater-temperature plot with the active constraint lines on one axis. Replace the four numeric tiles on slide 8 with that bar chart. If no time, state on slide 17 that the contour/loss map is in model/v10 and open it live.

**3. The refrigerant outlet and the make-up sources are still unresolved (R9, R10).**
- Where: slide 33 "Masih terbuka"; B200 SP1(d)-(e); B300 M3.7, I6 (indicators marked [ASUMSI]).
- Evidence: SP1(e) is conditional on "bila sumber komponen C2, C3, dan N2 dapat dipakai [ASUMSI]". Slide 9 calls composition "permintaan utama pembimbing industri" while its own target (d) and (e) depend on an unidentified outlet and an unconfirmed source. Risvan answered "Betul, kita perlu identifikasi outletnya" on 28 Nov and the deliverable still lists it as open.
- Fix: say it plainly on slide 9: "Yang dapat diverifikasi sekarang: pengisian dari tiga sumber P&ID selalu menaikkan J. Yang bergantung pada data kilang: outlet kelebihan refrigeran dan sumber C2/C3." Prepare the one question for Risvan to answer in the session. Keep the SP1(e) condition; do not upgrade it.

**4. The +-5% sensor margin and the safety-margin policy (R24, R26, R15).**
- Where: B200 SP8(b) and "Alasan"; B200 SP2 "Alasan"; B300 Tabel 4 row "Setpoint batas aktif", L6 row "Bias sensor +-5%"; slides 13, 30, 34.
- Evidence: Rahmat asked for a +-5% measurement margin; B200 sets the margin to the instrument error E2 (0.4 K on TLNG) and treats +-5% bias as "dampaknya dilaporkan, pencegahannya tugas sistem proteksi". That is a defensible engineering choice, but it is never argued against the request. Risvan said a 5% back-off is "sangat costly" and that MPC would reduce the margin. B300 Tabel 4 has no MPC row. The cost of a 5% back-off is not stated, although L4 gives the cost at 0.4, 0.6, 0.8 and 1.28 K.
- Fix: add one sentence to B200 SP8 "Alasan" and one row to B300 Tabel 4: "Margin keamanan: back-off = galat ukur E2, bukan 5% rentang. Alasan: pada TLNG back-off 1,28 K sudah membuat LBO 2,37% (> 2%); 5% rentang jauh lebih besar dan menghabiskan anggaran 2%. MPC dapat memperkecil margin tetapi memerlukan model dinamik dan perangkat yang lebih berat; dicatat sebagai pengembangan." Compute the actual USD/h for the 5% case with model v10 if possible before presenting.

**5. Dynamics and PI tuning rest on assumed holdups (R11, R15, R23).**
- Where: B200 L3 (tau and theta "[ASUMSI massa logam dan volume]"); B300 M2.1, M2.2, Tabel 4 rows "Model kilang di M2" and "Penalaan PI"; slides 21, 28, 29.
- Evidence: Risvan 27 Nov: "kalau mau pakai PID tuning harus punya dynamic model", "bikin model dinamik sederhana dari mass balance". B300 does build a first-order-plus-delay model with tau from heat capacity and assumed metal mass and volume, and tunes SIMC on it. The SIMC versus ZN comparison (slide 29) uses these assumed values. The documents do not say that the numbers 19 to 134 s are placeholders to be replaced when equipment data exist, apart from the [ASUMSI] tag in L3.
- Fix: add to slide 21 and B300 Tabel 4 row "Penalaan PI": "tau dan theta dari neraca model dan holdup [ASUMSI]; PI ditala ulang setelah holdup diukur atau diperbarui (B400)". State that the quasi-steady choice follows Risvan's 27 Nov guidance (static optimum, simple dynamics from mass balance).

**6. Consequence of missing a specification was dropped (R32).**
- Where: B200 Tabel 3-10 (rows: Rincian, Metode, Prosedur, Kriteria Lulus).
- Evidence: `14_EEDays2025_final_check` records that rev. 001 had a "Bila tidak tercapai" row per spec. Rev. 002 has none. An examiner asks "what if 0.2 s is not met?".
- Fix: add a fifth row "Bila tidak tercapai" to each table, one line each. Example SP3: "Siklus kendali dinaikkan dari 1 s ke 2 s dan SP3 diuji ulang; bila tetap gagal, periode diganti dengan inti prosesor kedua." SP2: "Perbesar back-off atau ubah ambang override dan jalankan ulang D x E2."

**7. No justification of the savings in a form Monev asked for (R29).**
- Where: B200 L2, L4; slides 5, 6, 9, 17.
- Evidence: results are USD/h and % of J_opt. Rahmat: "justifikasi... bahwa penghematan benar-benar ada". Slide 5 shows 2.22% (B100) becoming 0.90% (163.25 USD/h) without an annual figure or the scenario weighting used in B100 Mode A and B.
- Fix: add one line to slide 5 or 9: "163,25 USD/jam x 8.000 jam per tahun = Rp/USD [hitung dengan jam operasi yang diberi tanda ASUMSI]; tidak diklaim sebagai penghematan kilang karena model belum divalidasi dengan data kilang." Link to B100 Mode A/B or say B100 holds the economics.

**8. Need-level validation is absent (R39).**
- Where: B200 (the word "validasi" appears 0 times), B300 1 time (CRC context), slides.
- Evidence: B100 Tabel A4: "Apakah produk menjawab kebutuhan? (validasi): pembimbing menjalankan skenario, membaca status, dan beralih mode; N1 sampai N5 dinilai pengguna prototipe." Nothing in B200 L1, B300 L1 or the slides plans this.
- Fix: add a line under B200 L1: "Validasi: pada B500 Pak Risvan sebagai pengguna prototipe menjalankan tiga skenario, membaca status, dan beralih mode; N1-N5 dinilai pengguna. Hasil model tidak dinyatakan sebagai manfaat di kilang." Add one bullet to slide 33 "Diukur pada HIL di B500".

**9. Approval fields and meeting log (R36).**
- Where: cover of B200 and B300 (Diperiksa: Nur Ahmadi, Disetujui: Anggera Bayuwindra; dates and signatures empty); slide 1 lists three supervisors; no guidance log.
- Evidence: `14` open questions 5 and 6 (Pedoman: at least three logged meetings per document, signatures before week 16). The chat shows the joint session on 17 Dec and Risvan not in the signature block.
- Fix: before submission obtain signatures from Nur and Bayu, and decide whether Risvan is listed (as "Pembimbing industri") on both covers. Add the guidance dates (3 Oct, 29 Oct, 13/14 Nov, 27 Nov, 4 Dec, 17 Dec) as a line in the revision history if the Pedoman log has to appear in the document.

**10. Team-made references and heavy self-citation (R20, R41).**
- Where: B200 [11] and B300 [13] ("Tim TA, Komposisi refrigeran sebagai variabel operasi, dokumen kerja equipment/06, repositori proyek"); slide [28], [42] (model v10 repository); slide footers cite [3] and [4] on nearly all slides.
- Evidence: the 28 Oct B100 audit removed team-made sources and recast their numbers as assumptions or team calculations; EE Days (Bayu: do not cite one source many times; Elvayandri: citations must be showable). The composition results (+10.34/+0.83/+1.15 USD/h, 0.90%) rest only on [11]/[13]/[28].
- Fix: keep the repository as a "Lampiran/artefak" reference, not as a literature reference, and label every number from it "hasil model tim (model/v10)". On slides, cite the section ("B200 §2.1.1") instead of "[3]". Say in the speaker notes that the repository is the evidence for numbers, not a source of authority.

**11. The cost formula lives only in speaker notes (R6).**
- Where: slide 6.
- Evidence: Risvan wants the MW to MMBtu conversion visible ("tunjukkan konversi MMBtu nya"). Slide 6 shows 130.59 USD/h per MW and the nominal costs, but the gas price, emission factor, CO2 price and efficiencies are in the note or only in B200 L2. Bayu and Nur read the slide, not the notes.
- Fix: add to slide 6: "J = (9 USD/MMBtu + 0,05306 t/MMBtu x 95,36 USD/t) x W/(0,97 x 0,42) x 3,6/1,05506 x 1,109 MMBtu/jam; 0,97 [ASUMSI]; 0,42 [20]; CO2 86,69 EUR/t x 1,10 [ASUMSI]". Put one example: "1 MW poros = 130,59 USD/jam".

### MINOR

**12. Benchmark margin against the reference (R33).** Jensen-Skogestad 10.796 vs 10.896 MW is -0.92% against a +-1% target; the earlier project site recorded a gate of 10.860 vs 10.896 MW. EE Days: results "jangan menormalisasi beda dikit". Fix: in B200 §2.1.7 "Alasan", say why +-1% (basis difference: pressures and compositions) and that the earlier 10.860 value belonged to the older site model, or remove one of the two. Slide 13 note should answer "kenapa 0,92%?".

**13. Recompute interval of the offline design (R15).** Risvan 29 Oct: SOC computed at start or at most once a year; B100 Tabel 8 says "paling sering setahun sekali". B300 M1 does not state it. Fix: add to B300 §2.3 decision 3: "M1 dijalankan ulang paling sering setahun sekali atau bila batas aktif berganti secara menetap."

**14. Undefined abbreviations (R34).** B200 uses Monev (3 times) and P&ID (4) without entries in §1.4; B300 uses DCS, RTO, DMA without entries in §1.4 (DMA 3 times). Fix: add "DCS: sistem kendali terdistribusi", "RTO: real-time optimization", "DMA: akses memori langsung", "Monev: monitoring dan evaluasi" and "P&ID: diagram pipa dan instrumentasi".

**15. House conventions of the B100 audit (R41).** B200 and B300 PDFs have 0 internal hyperlinks (B100: 199); B200 and B300 contain 109 and 119 semicolons (many are list separators, but the narrative "Alasan" blocks chain sentences with ";"). Fix: add citation hyperlinks if time allows; otherwise accept and do not spend the morning on it.

**16. Reliability formula rendering.** B200 §2.3 prints "0,051/n" in the extracted text. If the PDF shows the exponent as a superscript it is fine; if it does not, it reads as 0.051 divided by n. Fix: write "0,05^(1/n)" as on slides 15 and 16.

**17. "Skala Hammerfest" wording (R14).** Slides 5, 17 and B200 L4 say the model is "skala Hammerfest" and compare 139.5 MW (eta_s 0.82 assumed) to 127 MW. Risvan (25 Sep) objected to wording that implies solving a real plant problem. Fix: "model berukuran Hammerfest dari data publik, belum divalidasi dengan data kilang" in both places, and add "System 27 -> PR" correct label: Risvan asked for "from System 27", not "PR from System 27", and a different colour from precooling because its composition differs (27 Nov).

## 5. Carried-over B100 audit issues

| B100 issue | Status in B200, B300, slides |
|---|---|
| E4 P3 undefined, broken P/O/N chain | Resolved: P1-P5, O1-O5, N1-N5 all defined; slide 3 equals B100 rev. 2 text; L1 in both documents has no dangling ID. |
| E5 needs prescribe SOC, no RTO, DCS | Resolved in N1-N5 wording. SOC/DCS appear only in B300 (design), correctly. |
| E6 500 ms vs 100 ms | Resolved: B200 has only 100 ms and 300 ms; B300 explains Newton step 12 ms and IPOPT 395 ms. |
| E7 criteria without need link or rubric | Partly resolved for B300: C1-C5 derived from SP; scale anchors for 1-5 not given. |
| E8, E21 hardware path | Resolved: ESP32 plus Jetson, budgeted. Not an industrial controller; B300 C5 gives that honestly. |
| E9, E10 cost basis, break-even, business model | Not applicable at B200 stage; student cash shown; savings annualisation open (Issue 7). |
| E12 acronyms | Partly open (Issue 14). |
| E13 cover NIMs, "Capstone Engineering Design" | Resolved on slide 1; both NIMs on both covers. |
| E16 investigation plan, conclusion validity | Partly resolved: SP1/SP7/SP8 and 30-start check. No sensitivity of conclusions to the box of composition, no contour map. |
| E22, E23 verification vs validation | Open (Issue 8). |
| E1, E19 problem statement short and evidenced | Out of scope of B200; slide 3 repeats the Monev text, which is accepted. |
| E24 aspects change design | Partly: HSE and cost visible (SP2, L5); manufacturability not discussed in B200/B300. |
| `catatan_audit` convention: no team-made sources | Open (Issue 10). |
| `catatan_audit` convention: hyperlinks | Open (Issue 15). |
| EE Days open question 1 (reason for each number) | Resolved (R30 arithmetic checked). |
| EE Days open question 2 (SP1 transient and uncertainty limits) | SP1 transient limit still open (C2). |
| EE Days open question 4 (model-literature match criterion) | Resolved: COP +-0.1%, J&S +-1%. |
| EE Days open question 5 and 6 (meeting log, signatures) | Open (Issue 9). |
| `W9_audit_handover` item 5 (seawater range 3.9-10.5 °C vs model reach) | Still open and now visible: tested 3-9 °C (C1). |
| `W9_audit_handover` item 9 (steady state only, no dynamic stability) | Partly addressed by M2.1 lag model; stability not argued (Issue 5). |

## 6. Do not change

- B200 §1.1: starts in plain language (product, why megawatts mean fuel and CO2) then states all eight targets. Satisfies EE Days F and Risvan's "explain first".
- The "Alasan" lines of SP1, SP3, SP4, SP5, SP6; the arithmetic checks out (see R30). Do not rewrite them; only add the missing rows.
- SP5 and §3.2.1: 200 ms and 300 ms, hold last valid setpoint, integrator tracking, no automatic return to AUTO. This answers Rahmat's fallback and bumpless questions and Risvan's anti-windup point. Add one explicit sentence: "optimasi dilakukan offline, sehingga kegagalan konvergensi tidak dapat terjadi saat operasi".
- Peng-Robinson for the plant model and SRK only for the Jensen-Skogestad comparison, with the reason in the slide 16 note.
- The 30-start check for J_opt, the split L_SOC and L_BO, and the honest L4 table including the 10 invalid D cases and 5 infeasible E1 cases.
- B300 AHP with sensitivity (K-C wins only if C5 >= 0.61), the DFD, state machine, flowchart, Gantt with critical path and S-curve, and the cost list limited to TA-related items (Nur, 21 Sep).
- Slide 3 (Monev chain unchanged), slide 14 (position of each spec "Posisi saat ini") and slide 33 (proved, to be measured, open). Slide 33 shows exactly the honesty the supervisors asked for.
- No mention of AI tools, no restricted P&ID reproduced, no rev. 001 scenario method.

## 7. Questions the supervisors are most likely to ask on 17 Dec (from what they asked before)

| Likely question | Who and why | Answered by | Quality |
|---|---|---|---|
| Why does your 7-day composition run not check the process limits? Is it safe during the change? | Rahmat 29 Oct; Risvan 14 Nov | Nowhere (C2) | Gap. Prepare: M3.4 rate limit 1% per second, make-up rate minimum, SP2 applied in the run. |
| What is the outlet of the excess refrigerant? Does C2/C3 make-up exist? | Risvan 28 Nov | Slide 33 lists it as open | Honest but unresolved. |
| Why not a 5% margin? Why PI and selectors, not MPC? | Rahmat 29 Oct; Risvan 29 Oct | B200 SP8 note only | Weak (Issue 4). |
| How was the PI model tuned if the holdup is assumed? | Risvan 27 Nov | L3 [ASUMSI] | Partly (Issue 5). |
| Where is the contour or loss map that shows you are at the global optimum? | Risvan notes and 4 Dec | Only the 30-start statement | Partly (Issue 2). |
| Why 3/6/9 °C and 90/100/110% when B100 said 4/7/11? Why zero violations at 110% when capacity is 107.8%? | Examiners (EE Days A, B); Risvan "review parameter" | Inconsistent | Gap (C1). |
| Why is the Jensen-Skogestad result 0.92% different, and why is +-1% acceptable? | Examiners (EE Days D) | Slide 13 note says "pada basis yang sama" | Needs a prepared answer (Issue 12). |
| Is motor power 65/32/65 MW shaft or electric? | Risvan, who knows the plant | Slides 10 and 33 say open | Good: he can resolve it live. If MWe, J_opt +32-35 USD/h. |
| Why 5 EE students in the usability test, not operators? Why 4 of 5? | Bayu (human-oriented, "WHY") | SP4 "Alasan" only gives the 30 s and 3 actions | Prepare: B100 plans Risvan as the validating user. |
| Why ESP32 and not a PLC? Why Jetson for the model? | Nur, Bayu, Risvan | B300 Tabel 1 and Tabel 4, slide 19 | Good; add that the aim is a measurable timing path, not an industrial product. |
| How does the saving translate to money, and is it real? | Rahmat 29 Oct | Slide 5 gives 0.90% and 163.25 USD/h | Weak (Issue 7). |
| Why is Rp1.312.200 spent when the prodi aid is Rp500,000 per person? Why three PCBs and 18% contingency? | Nur (15 and 21 Sep, "kenapa dikali 6") | Slide 32 only lists items | Prepare: who pays beyond Rp1.000.000; three PCBs for spare and revision. |
| How often do you recompute Hr, and what triggers it? | Risvan 29 Oct ("setahun sekali") | Not stated | Gap (Issue 13). |
| Is the model validated at Hammerfest? Do you claim a saving at the plant? | Risvan 25 Sep; ELI E22 | B200 constraints "tanpa data kilang" | Say no, in these words. |
| Why does the slide say System 27 goes to PR? | Risvan 27 Nov | FF-3 label | Check against the corrected labelling. |
