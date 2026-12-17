# DIETER-B audit: Dieter & Schmidt, Engineering Design 5th ed., ch. 6-9

## 1. Header

- Source id: DIETER-B. Dieter and Schmidt, *Engineering Design*, 5th ed. (PDF "Engineering_Design_-_Dieter.pdf", 971 pages).
- PDF pages 222-436 were extracted (printed pp. 196-410; printed page = PDF page - 26). Page numbers below are printed page numbers.
- Read in full or near-full: 6.4 (refinement of ideas), 6.5.3-6.5.4 (function structure), 6.6 (morphological chart), 6.8.2 (axioms), 7.3.1-7.3.5 (absolute filters, Pugh, scales, weighted matrix, AHP), 7.4 summary, 8.2 (product architecture), 8.3.1, 8.4.2-8.4.3 (interfaces, checklist), 8.5.1/8.5.5/8.5.6, 8.8.1-8.8.4 (human factors), 8.10.1-8.10.5 (prototypes, test plan), 9.4 (design review).
- Skimmed or not read in detail (headings and openings only): 6.1-6.3 creativity methods, 6.7 TRIZ (principles and matrix), 6.8.3-6.8.5, 7.2 decision theory, utility, decision trees, 8.6 tolerances and GD&T, 8.7 aesthetics, 8.9 DFE scoring, 8.10.3-8.10.4 rapid prototyping, 8.10.6 statistical test design, 9.1-9.3, 9.5. None of these is needed for a controller board, except DFE (8.9), which gets one MINOR item.
- Deliverables read: B200-002 text, B300-001 text and Gambar 1, 2, 5 (l0.png, l1.png, dfd.png viewed), slides.md all 37 slides. I did not view state.png, flow.png, gantt.png or scurve.png. I did not open the PDFs page by page; table content was taken from the text extraction.
- I re-computed the AHP: weights 0.298/0.298/0.158/0.158/0.089, lambda_max 5.013, CI 0.0033. Totals 4.60 / 2.62 / 3.32 (B300 prints 2.61; the exact-weight value is 2.613, so this is a rounding matter only). K-C overtakes K-A at w(C5) = 0.61 when the other weights are scaled proportionally. These numbers are consistent with B300 and slide 19.

## 2. Requirements from the source

Dieter is a mechanical-design text. I applied only what transfers to a control/electronics system design and say so where the transfer is imperfect.

| # | Requirement (page) | Level |
|---|---|---|
| R1 | Start function structure with a solution-neutral black box listing the overall function and ALL input/output flows, flows classed as energy, material, signal (6.5.3 step 1, p. 229-230) | REQUIRED (method step) |
| R2 | Refine into function blocks; keep input/output flows of the black box at every level; refine until each block can be met by one solution (6.5.3 steps 3-7, p. 230-231) | REQUIRED (method step) |
| R3 | Function structure is solution-neutral (verbs, not hardware); it is a visual model, not an analytical one (p. 230-233) | RECOMMENDED |
| R4 | Concept generation must produce several well-developed, genuinely different concepts; documenting ideas and the rationale for pursuing or dropping each (6.4.1, p. 217; 6.6.2 p. 236) | RECOMMENDED |
| R5 | Morphological chart: subproblems from function structure as columns, several solutions per subproblem, combine, then check feasibility and coupling between subproblems (6.6.1-6.6.2, p. 233-237) | RECOMMENDED |
| R6 | Axiomatic design: independence of functional requirements and design parameters; minimum information content (6.8.2, p. 250-251) | RECOMMENDED |
| R7 | Screen concepts first with absolute filters: feasibility (not feasible / conditional / works), technology readiness (parameters known, failure modes identified, hardware demonstrated), go/no-go against customer requirements (7.3.1, p. 275-276) | RECOMMENDED |
| R8 | Pugh method: criteria at the same abstraction level, datum concept, +/-/S, second round with new datum, examine the winner for improvement; criteria all concepts satisfy equally do not discriminate; no weights at concept level (7.3.2, p. 277-279) | RECOMMENDED (alternative to R9) |
| R9 | Weighted decision matrix: weights sum to 1; scores on a defined point scale (5-point when information is coarse), several knowledgeable people take part; check what drives the total; Pugh warns totals are not absolute and depend on criteria (7.3.4, p. 282-284) | RECOMMENDED |
| R10 | AHP: 1-9 pairwise scale, normalise, weight vector, consistency check CI/RI with RI by n (Table 7.8: n=5 gives 1.11), CR < 0.10; rate alternatives per criterion by pairwise comparison, or use direct scoring; use the template to test sensitivity of the selection (7.3.5, p. 285-292) | RECOMMENDED |
| R11 | Divergent/convergent cycle: new hybrid concepts may be added during selection; end with a single concept or small set (7.4, p. 292-293) | RECOMMENDED |
| R12 | Product architecture: schematic of elements with energy/material/signal flows (at most about 30 elements), cluster into modules, rough geometric layout, define interactions (8.2.3-8.2.5, p. 305-308) | REQUIRED (method step) |
| R13 | State whether architecture is modular or integral and why; use standard interfaces where possible; keep interfaces simple and stable (8.2, p. 301-302) | RECOMMENDED |
| R14 | Module documentation: functional requirements, sketches, preliminary component selection, placement, interface descriptions, interaction models; four interaction types: spatial, energy, information, material (8.2.6, p. 308-309) | REQUIRED (stated as what "should" be documented at end of embodiment) |
| R15 | Interfaces provide consistent flow of energy, material and information (8.4.2, p. 321) | RECOMMENDED |
| R16 | Configuration checklist: failure modes identified, FMEA used, tolerances, knowledge gaps declared (8.4.3, p. 324) | RECOMMENDED |
| R17 | Generate several alternative configurations for each component; patching too often means return to conceptual design (8.3.1, p. 312-315) | RECOMMENDED |
| R18 | Parametric design: state function traceable to PDS, solution evaluation parameters, design variables (name, symbol, units, limits), problem definition parameters, plan for solving (8.5.1, p. 326-327) | RECOMMENDED |
| R19 | Reliability, safety, robustness addressed in embodiment (8.5.5-8.5.6, p. 337-338) | RECOMMENDED |
| R20 | Human factors: displays suited to information type and illumination; controls not needing awkward or large actuation; audible alarms for trouble; user population dimensions; serviceability (8.8.1-8.8.4, p. 360-362, Table 8.1 "controls logically labeled and located", "operating instructions clear", p. 314) | RECOMMENDED |
| R21 | Prototype stages: proof-of-concept at conceptual stage (physical, quick), alpha-prototype at end of embodiment; "just build it" (8.10.1-8.10.2, p. 371-372) | RECOMMENDED |
| R22 | Test plan, part of the specification: types of tests, when in the process, cost (8.10.5, p. 377) | REQUIRED (stated as "should be part of the PDS") |
| R23 | Two kinds of test: verification against specification, and tests to failure (step stress); test at specification extremes; human-engineering test with actual users; built-in test and diagnostics (8.10.5, p. 377-378) | RECOMMENDED |
| R24 | DFE / life cycle (8.9) | RECOMMENDED (low relevance) |
| R25 | Design review: input documents (PDS, FMEA, test plan and results, drawings, cost); structured checklist; pass/fail per item; failed items become action items with a named owner and date; documented decision (9.4.1-9.4.3, p. 402-403) | RECOMMENDED |

## 3. Compliance matrix

| R | B200 | B300 | Slides | Status | Evidence |
|---|---|---|---|---|---|
| R1 | - | 2.1, Gambar 1 | 18 | PARTLY | Level-0 box (l0.png) lists inputs and outputs but not as energy/material/signal, and is already solution-bound ("UART", "OLED", "USB"). It omits the I6 input (3 key fractions + 3 inventory indicators, 0.1 Hz, Tabel 3) and the optional 3 fill-rate outputs (I2 becomes 92 B). It says "17 nilai" and "28 nilai". |
| R2 | - | 3.1, Gambar 2, Gambar 5 | 20-22, 27 | PARTLY | Table 2 decomposes to M1-M5, but the DFD (dfd.png) shows 7 processes and no composition process (M3.7) and no I6 flow. Slide 27 says the DFD uses "nama yang sama dengan M3.1 sampai M3.6". B300 3.2.3 says inputs/outputs are "sama dengan tingkat 0", which is not true if I6 is an input. |
| R3 | - | Table 2 | 21-22 | PARTLY | Table 2 mixes functions and physical modules (M3.1 "DMA", M4 "OLED 128x64", M5 "USB 5 V"). Function-only decomposition F1-F5 to sub-functions to modules is not shown. Dieter p. 232 says function structure gives cues for architecture; the link is only implicit through Lampiran L1. |
| R4 | - | 2.1 | 18 | PARTLY | Three concepts K-A/K-B/K-C. No record of how they were generated or of other ideas dropped and why. |
| R5 | - | - | - | MISSING | No morphological chart. Each concept is a single bundle; subproblem choices (where base layer runs, link, display, MCU) appear only later in Tabel 4 (3.2.4) as separate decisions, after the concept was chosen. |
| R6 | L1 (traceability) | L1, Tabel 2 SP column | 4 | PARTLY | Not framed as axiomatic design; SP-to-module is many-to-many (e.g. SP2 met by M1, M3.3, M3.4, M3.7, M2.4). No statement of coupling. |
| R7 | - | 2.2 | 19 | MISSING | No absolute screening (feasibility, technology readiness, go/no-go) before the matrix. |
| R8 | - | - | - | MISSING | Pugh not used (acceptable if R9/R10 done well). |
| R9 | - | 2.2.1, Tabel 1 | 19 | PARTLY | Weights sum to 1; scores 1-5 given with reasons. No definition of what a 1, 3, 5 means (Table 7.4); no statement of who scored; no check of which cells drive the result. |
| R10 | - | 2.2.1, L2 | 19 | MET (with notes) | Matrix, normalised weights, lambda_max, CI, RI, CR given; CR 0.003 re-computed correctly. RI printed as 1.12 (Saaty); Dieter Table 7.8 gives 1.11 for n=5; CR is 0.003 either way. Sensitivity given for C5 only (K-C wins at 0.61, verified). Alternatives are scored directly, not by pairwise AHP; B300 does not say this is a hybrid. |
| R11 | - | 2.2.2 | 19 | MISSING | No hybrid concept considered (e.g. K-A's board with K-C's standard link). |
| R12 | - | 2.1, Gambar 2, 3.1 | 20 | PARTLY | Block diagram and modules exist. No geometric/physical layout of board, wiring or enclosure, although L5 buys PCB (3 x 10x10 cm) and enclosure (Rp100,000). |
| R13 | - | 2.3 | 20, 23 | PARTLY | Standard interfaces used (UART, SPI, USB, Ethernet) and justified in Tabel 4. Modular vs integral not stated. |
| R14 | - | Tabel 2, 3, L3 | 21-23 | PARTLY | Information interfaces are specified very well (byte-level frames). Missing: sketches, placement, spatial interactions, energy interactions other than "USB 5 V to 3,3 V", physical connector and pin assignment, common ground and logic levels between Jetson and ESP32, ESP32 pin map. |
| R15 | - | Tabel 3 | 23 | PARTLY | M5 power has no interface row; Gambar 2 caption says I1-I5 but Tabel 3 has I6, which Gambar 2 does not draw. |
| R16 | - | L6 | 34 | MET | Failure modes with detection, response, test (FMEA-like). |
| R17 | - | Tabel 4 | 28-29 | MET | MCU, display, link and tuning each have at least one alternative with basis. |
| R18 | - | M1 row, L4 | 30 | PARTLY | Tunable quantities (hysteresis 2e, 60 s delay, override thresholds, back-off, PI gains) are spread through the text; no table of design variables with units and limits. |
| R19 | SP8 | L6, 3.2.1 | 13, 34 | MET | Backup mode, watchdog, CRC, rate limiter, robustness test SP8. |
| R20 | SP4 | M4 row, Tabel 4 (display) | 11, 22, 24 | PARTLY | Display choice reasoned (1 ms SPI, 32-character LCD too small). No design of screen content, button labels/placement, alarm indication (M3.7 "alarm" has no stated output device), accidental-press protection other than 20 ms debounce, or the instruction card. |
| R21 | - | L7 (A-O) | 31 | PARTLY | Only task A (Jetson timing test) is a pre-commitment test. No proof-of-concept of the ESP32-Jetson UART loop before building the PCB; no alpha/beta prototype naming. |
| R22 | 2.3, L5 | L1, L7 | 15-16, 31 | MET | Types of test (T-SP1...T-SP8), timing (weeks 23-32), instruments, duration. Cost only for the logic analyser. |
| R23 | 2.3.3-2.3.8 | L6 | 13, 16 | PARTLY | Verification tests: yes. Stress tests: SP8 (110% feed beyond model capacity, 10% frame loss) are beyond-spec tests but not a step-to-failure plan. Human test: 5 students, not plant operators (not justified). Built-in test: FAULT, watchdog, TP1-TP4, yes. |
| R24 | - | - | - | MISSING | No statement on lead-free solder, reuse of DevKit/Jetson, disposal. |
| R25 | - | - | 33 | PARTLY | Slide 33 lists open items but no owner and date for each; no review checklist with pass/fail. |

## 4. Issues

### CRITICAL

None. Nothing in B200, B300 or the slides contradicts Dieter. The weakest area is concept generation and selection (C1, C2 below), which a supervisor trained on Dieter or Ford could challenge hard, but it is incomplete, not wrong.

Not counted as CRITICAL, but note: the numerical results (AHP weights, totals, sensitivity threshold, frame times of I1/I2/I6) all re-compute correctly.

### MAJOR

**M1. Concepts K-A/K-B/K-C are variants of one idea, not a generated set; no generation method is recorded (B300 2.1; slide 18; R4, R5, R11; Dieter p. 217, 233-237).**
All three differ only in where the base layer and the setpoint layer run (ESP32 + emulated base layer, one ESP32 for both, soft-PLC on an SBC). They share the same algorithm, the same virtual plant and the same operator-board idea. Dieter's point is that concepts should come from a function structure with alternatives per subproblem (morphological chart), checked for coupling, and may be combined (hybrids). Fix: add a short morphological chart to B300 2.1 and slide 18 (or a backup slide), columns = subproblems from Table 2 (host of setpoint layer; link to plant; operator interface; parameter delivery; recording), rows = options already considered in Tabel 4 (ESP32 / STM32 / SBC soft-PLC / laptop; UART / RS-485 / CAN / Modbus TCP; OLED SPI / I2C / LCD). Then show how K-A, K-B, K-C are three paths through the chart, and name one hybrid (K-A with a standard industrial link). Text to insert (B300 2.1, after the paragraph on three concepts):
"Konsep dibentuk dengan bagan morfologis (Tabel 1a): kolomnya adalah submasalah dari dekomposisi fungsi (tempat lapisan setpoint berjalan, tautan ke kilang, antarmuka operator, pengiriman parameter, perekaman), barisnya adalah pilihan yang tersedia. K-A, K-B, dan K-C adalah tiga lintasan yang layak melalui bagan itu; kombinasi lain digugurkan karena [alasan: mis. perlu transceiver tambahan tanpa menambah uji SP]. [Dieter, Sec. 6.6]"
Mark as [ASUMSI] any claim of how the team actually generated the options if this was done after the fact; do not state a process that did not happen.

**M2. Concept K-B and the K-C comparison measure things outside the product scope, and C2 scores are not justified (B300 2.2.1-2.2.2, Tabel 1; slide 19; R7, R8, R9; Dieter p. 277, 282-284).**
(a) B100 puts the base layer and plant protection outside the product (B300 2.3 says so). Yet C2 ("kegagalan pengendali tidak menghilangkan lapisan dasar") and C1 are scored by where the base layer is emulated, i.e. a property of the test rig. A supervisor can ask: "which of the three is the product and which is the test bench?" Fix: say explicitly in 2.1 that the three concepts are HIL architectures, and that the product is only the setpoint layer (M3, M4), and which criteria concern the product and which the bench.
(b) Table 1 gives C2: K-A 5 and K-C 4 with the same reason ("lapisan dasar terpisah"). The 1-point difference carries 0.298 weight and is unexplained. Fix: either give a reason for the difference or equalise; if K-C is raised to 5 on C2 (equal to K-A), K-C becomes 3.32 + 0.298 = 3.62 and K-A stays 4.60, so K-A still wins and the choice is robust. Add this robustness sentence.
(c) C1: all three concepts meet the 100 ms deadline with large margin (budget 2.2 ms, design limit 10 ms); Dieter says a criterion that all concepts satisfy does not discriminate (p. 277). Either score C1 on measurable margin or say "K-B 3 and K-C 3 are estimates; the check is the week-17 timing test".
(d) No absolute screening was done (R7). Add one sentence: "Ketiga konsep lolos saringan mutlak: layak, teknologi tersedia (ESP32, Jetson milik tim), dan memenuhi N2/N3." with a basis for K-C's feasibility under Rp1,5 juta (it already says it exceeds remaining cash).
(e) Scores are given, but no scale definition and nobody named as scorer (Dieter p. 282 asks several knowledgeable people). Fix: add under Tabel 1: "Skala: 1 = tidak memenuhi, 3 = memenuhi sebagian, 5 = memenuhi penuh (Dieter, Tabel 7.4). Skor diberikan oleh kedua anggota tim dan [pembimbing industri / tidak dikonfirmasi]." Only write the second part if true.

**M3. Sensitivity of the selection is shown for one weight only (B300 2.2.2; slide 19; R10; Dieter p. 292).**
Dieter says the point of the AHP template is to test sensitivity to the decision maker's assumptions. Re-computed: K-C needs w(C5) >= 0.61 (correct). Not shown: sensitivity to C1/C2 scores. Quick extra check I can vouch for: with equal weights (0.2 each), K-A = 4.4, K-B = 2.6, K-C = 3.4; K-A still wins. Fix: add one sentence and one line in the speaker note: "Dengan bobot sama (0,2) skor K-A 4,4, K-C 3,4, K-B 2,6; urutan tidak berubah." (Verify arithmetic before use: K-A (5+5+4+4+4)/5 = 4.4; K-B (3+2+3+3+2)/5 = 2.6; K-C (3+4+3+2+5)/5 = 3.4.)

**M4. Decomposition is not consistent across levels: level-0 flows, Gambar 2, Gambar 5 and Tabel 2/3 disagree (B300 2.1, 3.1, 3.2.3; slides 18, 20, 23, 27; R1, R2, R14, R15; Dieter p. 230-231, 308-309, 321).**
- Gambar 1 (l0.png) does not show the I6 input (key fractions, inventory indicators) or the composition-layer outputs (three fill rates, FF ratios are inside the 17 setpoints). B300 3.2.3 states the DFD flows are "sama dengan tingkat 0", and slide 18 and 27 repeat that. Dieter step 5: preserve input and output flows from the black box through refinement.
- Gambar 5 (DFD) has seven processes: no process for M3.7 (composition layer) and no I6 flow, while slide 27's note says names match M3.1-M3.6. M3.7 is a main new element of B200 rev 002 (SP1d-e).
- Gambar 2 caption says I1-I5; Tabel 3 has I6; I5 is drawn only as a label inside M2.4; M5 power has no interface.
Fix: (i) update l0.png so inputs include "fraksi kunci dan indikator inventori (0,1 Hz)" and outputs include "laju pengisian komponen [ASUMSI: bila sumber tersedia]"; (ii) add a process "Atur komposisi (M3.7)" to the DFD with flow from M2 (I6) and to M2 (rasio FF, laju pengisian); (iii) caption of Gambar 2 "antarmuka I1-I6"; draw I5 as an arrow and I6 as a dashed arrow on the I1 line. Do not change numbers; this is a drawing consistency fix. If time before 10:00 is short, fix at least slide 27's sentence: "Aliran masuk dan keluar sama dengan tingkat 0" must become true or be removed.

**M5. Physical architecture and interface detail missing: no layout, pin map, power or ground interface (B300 2.1, 3.1, L5; slides 20, 23, 32; R12, R14, R15; Dieter p. 305-309).**
Dieter lists spatial and energy interactions and a rough layout as part of defining architecture and says interface description is "the most critical item". B300 specifies the frames to the byte but not: which ESP32 UARTs/pins carry I1, I2, I4; common ground and 3.3 V logic compatibility between Jetson header and ESP32; what the M4 board contains physically (connectors for TP1-TP4, buttons); PCB size vs enclosure; where the Jetson and logic analyser connect. The budget buys a PCB and an enclosure, so an examiner can ask what they look like. Fix: add Lampiran (e.g. L8) "Tata letak dan pemetaan pin": one table (signal, ESP32 GPIO/UART, connector, level) and one block sketch of the physical arrangement (laptop - Jetson - ESP32 board - logic analyser). Mark GPIO numbers [ASUMSI, ditetapkan di B400] if not yet decided. On the slides, one backup slide is enough.

**M6. Human-factors design of the operator interface is not shown, though SP4 and N4 rest on it (B300 M4 row, Tabel 4; B200 SP4; slides 11, 22, 24; R20; Dieter p. 314, 360-362).**
What is specified: OLED 128x64 with four items, 4 LED, 4 buttons, debounce 20 ms, display at 4 Hz, MODE button. What is missing: screen layout (what shows where, character size), meaning of each LED colour, button labels and which are protected against accidental press (MANUAL transition has no confirmation), audible or visual alarm for M3.7's alarm and for BACKUP/FAULT, and the contents of the "kartu petunjuk satu halaman" that the SP4 test depends on. Dieter: controls logically labelled and located, instructions clear, alarms where trouble is likely, test with real users. Also, the real operator uses a DCS HMI; the board is a test substitute, and this relation is not stated. Fix: add a short subsection 3.1.1 "Antarmuka operator" with (i) screen layout sketch, (ii) table of 4 LED and 4 buttons with function, (iii) rule for accidental press, e.g. "Peralihan AUTO ke MANUAL cukup satu tekan; MANUAL ke AUTO memerlukan tekan MODE dua kali dalam 2 s [ASUMSI, diuji di T-SP4]" (only if the team agrees; this changes behaviour and SP4's "<= 3 aksi" limit), (iv) a sentence that the board stands for the control-room HMI. Do not change the SP4 numbers.

**M7. No proof-of-concept prototype step before committing to K-A, and the prototype stages are not named (B300 4, L7; slide 31; R21; Dieter p. 371-372).**
Dieter: a quick physical proof-of-concept at conceptual stage; alpha prototype at end of embodiment. Gantt shows A (Jetson timing) in week 17, D (perangkat, 3 weeks), G, then integration H in week 22. The riskiest assumption of K-A is the UART loop timing between Jetson and ESP32 under Linux. Task A covers the Jetson step time (Newton 12 ms average), not the serial link jitter. Fix: in B300 4 add one sentence naming the stages, e.g. "Tahap 1 (minggu 17): prototipe pembuktian konsep, ESP32-DevKitC + Jetson tanpa PCB, mengukur tenggat bingkai I1 ke I2 dengan penganalisis logika. Tahap 2: PCB papan antarmuka (tiga lembar memungkinkan satu revisi). Tahap 3: HIL terintegrasi minggu 22." Mention that three PCBs allow one revision. If this is not what the team plans, do not claim it; ask the team.

### MINOR

**m1. AHP RI value (B300 L2; slide 19; R10).** L2 uses RI = 1.12 (Saaty/Ford); Dieter Table 7.8 prints 1.11 for n = 5. Result 0.003 either way. Add "(RI = 1,12 menurut Saaty; Dieter Tabel 7.8 memberi 1,11; CR tetap 0,003)" only if a supervisor reads Dieter; otherwise no change. Also B300 cites Saaty 2008 but not Dieter for the matrix; adding Dieter Sec. 7.3.5 to [7] costs nothing.

**m2. Table 1 prints 2.61 for K-B; with the printed weights (0.298 ...) the sum is 2.616, with exact weights 2.613 (R9).** 2.61 is the exact-weights value; fine. If the printed weights (0.30, 0.30, 0.16, 0.16, 0.09) are used by a reader, they get 2.64. The header of Tabel 1 shows rounded weights and the text shows 3 decimals; add "(bobot dibulatkan; total dihitung dengan bobot L2)".

**m3. Tabel 2 mixes function and hardware (R3).** For purists: add a column "Fungsi (netral)" to Tabel 2, e.g. M3.1 "memvalidasi masukan", M3.5 "mengelola mode", M4 "menyajikan status dan menerima perintah", using Dieter's function-basis verbs. Optional.

**m4. Axiomatic design not used (R6).** SP-to-module mapping in L1 is many-to-many. Optional sentence in B300 3.1: "Pemetaan spesifikasi ke modul tidak sepenuhnya tak terkait (mis. SP2 dipenuhi M3.3, M3.4, M3.7); ketergantungan ini ditangani oleh urutan M3.2 -> M3.3 -> M3.4 pada Gambar 4." Only if true per flow.png.

**m5. Parametric design variables not tabulated (R18).** One table "Variabel rancangan M1" with name, symbol, unit, limit, source: back-off e_i, hysteresis 2e, switch delay >= 60 s, override thresholds, rate limit 1%/s, PI tau_c = theta. All values already exist in the text.

**m6. Test to failure and test users (R23).** SP8 is a beyond-spec test but not a step-stress sequence. Optional sentence in B200 SP8 or B300 L6: "Uji batas dinaikkan bertahap (umpan 100%, 105%, 110%, ...) sampai model kehilangan solusi, untuk melaporkan margin." Also, SP4's participants are electrical engineering students, not plant operators; add one sentence in B200 SP4 Alasan stating the limitation: "Peserta mahasiswa mewakili pengguna baru yang hanya memakai kartu petunjuk; uji dengan operator kilang di luar lingkup." (do not claim more).

**m7. DFE (R24).** One line in B300 L5: "Solder bebas timbal dan modul DevKitC dapat dipakai ulang setelah TA." Only if the team intends so.

**m8. Design-review framing (R25; slide 33).** "Masih terbuka" lists four items without owner or date. Add owner and due week, e.g. "Rating motor: dikonfirmasi ke Pak Risvan, minggu 17 [ASUMSI]". Ask the team for the real dates.

## 5. Do not change

- AHP computation and its presentation (B300 2.2.1, L2; slide 19): correct, consistent, and the C5 sensitivity (0.61) is verified. Do not rework weights or scores except for M2b above.
- Tabel 4 alternatives and bases (slides 28-29): this is what Dieter 8.3.1 asks for (alternatives per component with reasons). Keep the quantified reasons (SPI 1 ms vs I2C 23 ms; ZN vs SIMC).
- Interface frame definitions, byte counts and timing in Tabel 3 and L3: I re-computed I1 124 B, I2 80/92 B, I6 32 B and frame times 2.7/1.7/2.0/0.7 ms; all are correct.
- L6 failure-mode table (slide 34): meets Dieter's FMEA expectation (8.4.3).
- Mode state machine, backup logic, no automatic return to AUTO (3.2.1; slide 24): good reliability and safety practice (8.5.5).
- Verification tables with instrument, procedure, criterion and confidence statement (B200 2.3; slides 15-16): meet the test-plan requirement (8.10.5) and are stronger than Dieter's minimum.
- Traceability matrix (L1 in both documents; slide 4): keep as is; it satisfies the review input "PDS and traceability" (9.4.1).
- Slide structure with section labels top-left: helps the examiner and matches "design review as audit" (9.4.2).

## 6. Questions a supervisor could ask (from the slides, given this source)

1. "How did you arrive at three concepts? Were there others?" (slide 18). Not answered on the slide or in B300. Fix: M1.
2. "Which of K-A, K-B, K-C is the product, and which is the test setup?" (slides 18-20). Partly: slide 20 decision 1 says the product is only the setpoint layer, but the comparison on slide 19 scores base-layer placement. Fix: M2a.
3. "Why is C2 5 for K-A and 4 for K-C when both have a separate base layer?" (slide 19). Not answered. Fix: M2b.
4. "What if you weigh time and failure equally with cost?" or "how sensitive is the choice?" (slide 19). Answered only for C5 (speaker note). Fix: M3.
5. "Why did you not use Pugh or a screening step before scoring?" Not answered. Fix: M2d, or a one-line note that the AHP matrix was used because weights are derived from specifications.
6. "Where is M3.7 in your DFD?" (slides 25, 27). Not answered; slide 27 note names only M3.1-M3.6. Fix: M4.
7. "Does the level-1 diagram conserve the inputs and outputs of level 0?" (slides 18, 20, 27). Not fully (I6, fill rates). Fix: M4.
8. "Show me the operator screen. What does each LED and button do? What stops an accidental MANUAL press?" (slide 22, 24). Not answered. Fix: M6.
9. "Who will you test the interface with, and why are students valid users?" (slide 11). Partly: slide says 5 students outside the team; no validity statement. Fix: m6.
10. "What is the physical layout: which pins, what voltage, common ground between Jetson and ESP32?" (slide 23). Not answered. Fix: M5.
11. "When do you first test the real UART loop?" (slide 31). Only Jetson step time (A, week 17); not the serial jitter. Fix: M7.
12. "Why is I6 at 0,1 Hz and does it fit in the same UART with I1?" (slide 23). Answered: frame fits between I1 frames, 0.7 ms (checked).
13. "What are the open issues and who closes them by when?" (slide 33). Items answered, owners and dates not. Fix: m8.
14. "Is the 0.4 K LNG-temperature accuracy realistic?" (slide 30). Answered with budget and [ASUMSI, B400]; outside this source.
