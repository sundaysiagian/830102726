# Audit PPA06: EL4090 PPA06 "W11 (B300-A) Concept Design and System Decomposition" against B200-002, B300-001 and slides

## 1. Header

- **Source id**: PPA06. Title: "EL4090 Proposal of Final Project, W11: (B300-A) Concept Design and System Decomposition" (EdUnex course slides, May-26, 44 pages).
- **Read**: all 44 pages of `/home/claude/830102726/course/ppa/ppa-06_b300-a.pdf` (text extracted page by page; the example diagrams/tables on pp. 10-12, 17-20, 30-43 were read through their text and through the page-by-page transcription). Also all of `.../Markdown transcription/6.md`.
- **Important limitation**: `6.md` is a page-by-page transcription of the same 44-page PDF (its header says "Full Transcription ... Total pages: 44"). It is **not** a recording of the lecturer's spoken words. No spoken-only rules (verbal emphasis, grading hints) are available from this source; every requirement below comes from the slide text. Pages quoted as "p.N" are the PDF page numbers.
- **Deliverables read in full**: B200-002 (text; only the parts relevant to scope checked in detail: SP list, F1-F5, traceability), B300-001 (all 17 pages of text, p.6-7 rendered as image), slides.md (37 slides, detailed on slides 4, 18-23, 27), figures `l0.png`, `l1.png`, `dfd.png`.
- **Scope**: B300 §1-§3.1 (concepts, analysis, system to be developed, L0/L1 diagrams, decomposition tables, interfaces) and slides 18-23 (plus slides 4 and 27 where they carry the same claims). §3.2 onward only touched where it repeats an L0/L1 claim.
- **Not read / not possible**: no spoken lecture; no PPA06 appendix beyond the 44 pages. I did not re-verify model numbers (brief: flag inconsistencies only).

## 2. Requirements from the source

Tags: REQUIRED = the slide states it as a rule, mandatory, or as a workflow step; RECOMMENDED = presented as method or good practice.

**Part A: concept design**

- R1 (REQUIRED, p.28 workflow "Generate >=3 Alternatives: distinct architectures using concept table"): generate at least three distinct architectures, using a concept table.
- R2 (RECOMMENDED, p.7-9): lateral thinking first (SCAMPER, brainstorming/brainwriting/NGT, "separate generation from evaluation"); concept table = sub-functions as columns, alternatives per column, combine one per column, screen combinations (4 steps, p.9).
- R3 (RECOMMENDED, p.12): concept fan (decision circles, solution squares) to communicate hierarchical choices; prune infeasible paths.
- R4 (RECOMMENDED, p.14-15): evaluation pipeline = all concepts -> initial screening (remove: too costly, too slow to develop, fails requirements; caution: high technical risk; retain: previously validated) -> S&W analysis -> AHP/Pugh -> top 1-2 concepts.
- R5 (RECOMMENDED, p.16): S&W table (strengths, weaknesses, verdict); limited to 2-3 concepts; "move to AHP when criteria must be weighted".
- R6 (REQUIRED, p.28 "AHP / Pugh Selection: criteria + weights + scores + select"; method p.17-19): AHP in 5 steps: criteria from engineering requirements; weights by pairwise comparison (Saaty scale); rate alternatives (normalised ratings, minimise-criteria rating = min/metric); weighted score S = sum(w x alpha); review the decision.
- R7 (RECOMMENDED, p.20): Pugh (baseline, +1/0/-1, retain/improve/drop, synthesise, iterate until a clearly superior concept appears); "numerical scores guide, but do not replace, engineering judgment" (p.14).
- R8 (RECOMMENDED, p.22): alternate top-down (structure, requirements tracing) and bottom-up (technology feasibility).

**Part B: functional decomposition**

- R9 (REQUIRED, p.24): every module is described by inputs / function / outputs at every level. Inputs: type, range/amplitude/units, bandwidth or sampling rate, source. Function: unambiguous, says WHAT not HOW, testable ("can I verify this FR?"). Outputs: type, range, units, loading assumptions, accuracy/error-budget contribution, destination. Unknown values underlined and resolved iteratively.
- R10 (REQUIRED, p.25): Level 0 rules R1-R6: (1) single block, no subsystems visible; (2) ALL external inputs; (3) ALL external outputs; (4) functionality = overall transformation, solution-independent, with ALL performance requirements (accuracy, speed, power, cost), no implementation; (5) unknowns underlined, each with a documented assumption; (6) all stakeholders agree on Level 0 before Level 1 begins. Template: Module name / Inputs (type, range, units, power source V, Hz) / Outputs (type, range, units, accuracy) / Functionality. "Verify R1-R6 after completing Level 0" (p.25); the amplifier example shows an explicit rule check (p.31).
- R11 (REQUIRED, p.26): Level 1 rules R1-R6: (1) every L0 input/output accounted for, none appears or disappears; (2) modules of similar complexity and granularity at one level; (3) each module has a complete, unambiguous FR; (4) theory of operation in prose, 2-4 sentences, "mandatory (§5.9)", distinct from the FR tables; (5) ALL interfaces specified (signal name, type, direction, range, timing); (6) architecture complete only when modules together satisfy the L0 FR.
- R12 (REQUIRED, p.26 template): per-module FR table: Module (name + role); Inputs (type, range, source module); Outputs (type, range, destination); Function (transformation + performance targets).
- R13 (RECOMMENDED, p.27): stop decomposing when modules map to identifiable components or one well-defined function; "total-page rule".
- R14 (REQUIRED, p.27 + p.28): HW/SW partitioning: assign each function to HW or SW and "document the rationale explicitly", justified "against specific requirements, not preference".
- R15 (REQUIRED, p.27): interface specification for every signal (name, type, direction, range, timing); "Complete an interface table for EVERY module boundary in Level 1"; interface table = bilateral contract.
- R16 (REQUIRED, p.27, p.28): evaluate coupling and cohesion ("Evaluate every Level 1 design against both criteria before B300 submission"; max connections n(n-1)/2).
- R17 (REQUIRED, p.28 workflow, p.30, p.38): start from requirements and derived values (compute derived specs, error budget); the derived values fill the unknowns in the FR tables (p.38 "callback to Step 2", p.41: ADC bits derived, not arbitrary).
- R18 (RECOMMENDED, p.28, p.37): iterate to Level N+1 where a module is not yet realisable.
- R19 (RECOMMENDED, p.33): check electrical compatibility at an interface (R_in/R_out loading calculation).

## 3. Compliance matrix

| R# | B200 | B300 | Slides | Status | Evidence |
|---|---|---|---|---|---|
| R1 | - | §2.1 | 18 | PARTLY | Three concepts K-A/B/C exist, described in one paragraph each. No concept table of sub-functions, no evidence they were generated systematically. |
| R2 | - | - | - | MISSING | No concept table, SCAMPER or brainstorming trace anywhere in §2. (RECOMMENDED only; but R1 asks for the table.) |
| R3 | - | - | - | MISSING | No concept fan (RECOMMENDED). |
| R4 | - | §2.2.2 | 18, 19 | PARTLY | No initial-screening step. §2.2.2 says K-C's extra hardware "melampaui sisa kas", which by p.15 is a "Too costly: Remove" ground, yet K-C is scored C4 = 2 and kept in AHP. |
| R5 | - | - | - | MISSING | No S&W table (RECOMMENDED; acceptable to skip when AHP is used, but the pipeline on p.14 puts it before AHP). |
| R6 | - | §2.2.1, Tabel 1, L2 | 19 | MET | Criteria C1-C5 derived from SP; pairwise matrix, lambda_max 5,013, CI, RI, CR 0,003; weighted totals; sensitivity (K-C wins only if C5 >= 0,61). I recomputed the weights from L2: 0,2976 / 0,1579 / 0,0889; consistent. Scores are 1-5 judgments with a reason column, not normalised min/metric ratings (acceptable, see Issue m1). |
| R7 | - | - | - | MISSING | No Pugh/iteration (RECOMMENDED; AHP chosen instead). |
| R8 | - | §3 intro | 21 | MET | "Desain diturunkan dari atas ke bawah"; bottom-up feasibility appears (Jetson p99 <= 50 ms, catalogue prices, model/v10/diag/timing). |
| R9 | - | Tabel 2, Tabel 3 | 21-23 | PARTLY | Table 2 has Fungsi / Masukan / Luaran / SP, but inputs/outputs are names only (no type, range, units, source, destination, accuracy); functions mix WHAT and HOW (CasADi, IPOPT, DMA, SIMC). |
| R10 | - | §2.1, Gambar 1 | 18 | PARTLY | See Issues C1, M3: single block with all external I/O present (R1-R3 met), but the functionality text embeds implementation (R4 fails), accuracy/power/cost absent, no FR table, no stakeholder agreement recorded (R6), no rule check. |
| R11 | - | §2.3, §3.1, Gambar 2, L1 | 20, 4 | PARTLY | I/O accounted for at the controller boundary; granularity unbalanced (M5 vs M1); no explicit theory-of-operation paragraph; interface set incomplete; Gambar 2 omits M3.7 and I6. |
| R12 | - | Tabel 2 | 21-22 | PARTLY | One combined table instead of per-module tables; acceptable form, but columns lack type/range/source/destination and per-module performance targets (see M3). |
| R13 | - | Tabel 2 | 21-22 | MET | Leaves are single functions (M3.1-M3.7, M2.1-M2.4). M1 is the exception (six functions in one row). |
| R14 | - | Tabel 4 (partly) | 28-29 | PARTLY | Alternatives and reasons exist for ESP32 vs STM32, SPI vs I2C, UART vs RS-485, but there is no explicit HW/SW assignment per module/function. |
| R15 | - | Tabel 3, L3 | 23 | PARTLY | I1-I6 give format and timing; ranges/units only in the parameter file; power (M5), M1->M2 and internal M3/M2 boundaries not tabulated. |
| R16 | - | - | - | MISSING | No coupling/cohesion evaluation anywhere (p.27 says it must precede B300 submission). |
| R17 | SP table | §3.2.4 (SP1b, SP3 budgets), L4 | 30 | MET | Error budget (T_LNG <= 0,4 K, back-off 0,81%/1,54%) and timing budget 2,2 ms are derived and fed into M1/M2.3/M3. L0 itself does not carry the derived values (see M3). |
| R18 | - | M3.1-M3.7 | 22 | MET | Level 2 for M2 and M3 is given in Table 2. |
| R19 | - | Tabel 3 | 23 | PARTLY | "UART 3,3 V" stated for both ends; no check of baud-rate error or logic-level compatibility Jetson-ESP32 (RECOMMENDED only). |

Traceability (the brief's main question): L1 appendix says "setiap spesifikasi dipenuhi paling sedikit satu modul, dan setiap modul memenuhi paling sedikit satu spesifikasi". Result: **CONFLICT** (M5 has "SP -" in Tabel 2; mapping in Tabel 2 and Tabel L1 differs for M2.1, M2.2, M2.4, M3.7). Details in Issue M1.

## 4. Issues

### CRITICAL

**C1. Level 0 is not solution-independent, and it contradicts the statement that all three concepts share the same Level 0.**
- Where: B300 §2.1 Gambar 1 and the sentences "Konteksnya ditunjukkan Gambar 1 ... Tiga konsep arsitektur memenuhi tingkat 0 yang sama"; slide 18 (same figure and the same sentence in the slide text and note).
- What is wrong: the L0 box (l0.png) lists "F1 penyesuaian operasi (SOC per daerah)", "F2 pembatasan (pemilih, pembatas, back-off)", and inputs/outputs "UART", "OLED, 4 LED", "USB ke laptop", "hash", "H_r, c_s". PPA06 p.25 R4: functionality is "NOT HOW it is achieved. Solution-independent" and the template says "Do NOT describe implementation". Because the box fixes UART, K-C (Modbus TCP over Ethernet, §2.1) does not satisfy this L0, so the claim "three concepts meet the same level 0" is false as drawn. Also the template p.25 wants every output with "type, range, units, accuracy"; the box gives none for setpoints/status.
- Fix: keep the figure as the product boundary but make the labels solution-neutral and move the technology names into concept descriptions. Suggested labels: inputs "Pengukuran proses (28 besaran, 10 Hz)", "Perintah operator (mode, langkah setpoint manual)", "Parameter desain terverifikasi", "Daya catu"; outputs "Setpoint lapisan dasar (17 besaran, 1 Hz)", "Status dan mode untuk operator", "Rekaman kejadian dan data berstempel waktu". Box text: "Pengendali lapisan setpoint MFC" only; put F1-F5 as a table (Issue M3) not inside the box. Replace "Konteksnya ... sekaligus DFD tingkat 0" by: "Gambar 1 menunjukkan batas produk; masukan dan luaran ini sama untuk K-A, K-B, dan K-C. Pilihan antarmuka fisik (UART, Ethernet) baru ditetapkan pada tiap konsep."
- Note: the L0 may keep UART in the **concept** descriptions and in Gambar 2 (L1), which is concept-specific.

**C2. The Level 1 figure and the DFD omit module M3.7 and interface I6, although they are in Table 2, Table 3 and the traceability for SP1d-e.**
- Where: B300 Gambar 2 (caption "antarmuka I1-I5", `l1.png` shows M3.1-M3.6 only, no M3.7, no I6), Gambar 5 (`dfd.png` has 7 processes, none for the composition layer, no I6 flow), slide 20 (same figure, text "antarmuka I1 sampai I5") vs slide 22 (M3.7 row) and slide 23 ("Enam antarmuka"), slide 4 (M3.7 is the module for SP1d-e).
- Why it matters: PPA06 p.26 R1/R5/R6: the architecture is complete only when all modules and all interfaces are shown and together satisfy L0. A supervisor who reads slide 20 sees five interfaces and no composition layer, though SP1(d)-(e) (the novelty claimed in slide 5) is implemented only by M3.7. DFD "tujuh proses" are M3.1-M3.6 plus the OLED display (M4's function); M3.7 is missing.
- Fix: add to `l1.png` a block "M3.7 Lapisan komposisi (60 s)" inside M3 with arrows "fraksi kunci, indikator inventori" from M2 (I6, on the I1 wire) and "rasio FF-1/2/3, laju pengisian" into M3.4 or the I2 frame; caption "antarmuka I1-I6". In `dfd.png` add process "Kelola komposisi" fed by I6 and writing to "Hitung setpoint"/"Batasi setpoint"; then the text should say "delapan proses" (or keep seven by merging 7 into M4 and state it). Slide 20 text: "antarmuka I1 sampai I6".

### MAJOR

**M1. Module-to-specification traceability is inconsistent (the "every module meets at least one spec" claim is false).**
- B300 L1 sentence and slide 4 claim both directions. Table 2 gives M5 "SP -" (and slide 22 also "-"). Table 2 vs Table L1 (and slide 4) disagree: Table 2 M2.2 -> SP5 only, but L1 lists M2.2 under SP1d-e ("rasio FF-1/2/3"); Table 2 M2.4 -> SP2, SP6, L1 only SP6; Table 2 M2.1 -> SP1d-e, SP7, SP8a, L1 lists M2.1 under SP1d-e only (SP7 row names only M1; SP2/SP8a row does not name M2.1); Table 2 M3.7 -> SP1d-e, SP2, L1 only SP1d-e; M5 is absent from L1. PPA06 p.26 R6 and the traceability stated in the brief.
- Fix: (a) give M5 a specification it serves: SP4 (status readable needs a powered board) and the BOM/cash constraint of B100 (C4), or state that M5 is a support module and reword the sentence to "setiap modul fungsional ...". Suggested Indonesian: "Setiap spesifikasi dipenuhi paling sedikit satu modul, dan setiap modul memenuhi paling sedikit satu spesifikasi atau mendukung modul yang memenuhinya (M5 mencatu M3 dan M4 untuk SP4 dan SP5)." and write "SP4, SP5 (pendukung)" in Table 2. (b) Make the SP column in Table 2 and the rows in L1 identical (generate one from the other). Slide 4 and 22 follow.

**M2. Concept generation is not shown; screening is inconsistent with the stated reasoning.**
- B300 §2.1-2.2, slide 18: three concepts differ in a single dimension (where the base layer runs and how the model is connected); no concept table (platform, plant host, link, display, power), no SCAMPER/brainstorming record, no concept fan, no screening table. Slide 18 shows only text for K-A/B/C and no diagram of the three; K-B and K-C descriptions do not say where the plant model runs (laptop? Jetson?). By p.15 "Too costly" is a removal ground; §2.2.2 says K-C "melampaui sisa kas" but K-C is kept and scored 2 on C4.
- Fix: insert in §2.1 a small concept table (columns: Lapisan setpoint / Lapisan dasar / Model kilang / Tautan data / Antarmuka operator / Daya) with 2-3 options each, mark the three combinations K-A, K-B, K-C, and add a line for removed combinations (e.g. "lapisan setpoint di PC: ditolak, gagal syarat N2/SP5"). Suggested Indonesian: "Tabel 0 (tabel konsep) menguraikan produk menjadi enam sub-fungsi. Dari kombinasi yang mungkin, tiga yang lolos penyaringan awal (biaya, waktu pengembangan, kelayakan terhadap SP2-SP5, risiko teknis) dibandingkan pada Subbab 2.2." In §2.2.2 reword K-C: "perangkat tambahannya mengurangi sisa kas, tetapi masih dalam batas Rp1,5 juta sehingga K-C tidak disaring" if true; otherwise remove it from the AHP. Add on slide 18 a three-box mini diagram and a one-line screening result.

**M3. No Level 0 FR table and no per-module FR content to the template's standard.**
- B300 §2.1/§3.1, Tabel 2, slides 21-22. p.25 template (Module name, Inputs, Outputs, Functionality) and p.24/p.26 (type, range, units, source/destination, accuracy, performance targets). B300 has only Gambar 1 and F1-F5 in the figure. Table 2 inputs/outputs are bare names ("c, margin, mode"; "Setpoint mentah") with no type, range, unit, source or destination; the function cells state HOW ("DMA", "CasADi + IPOPT", "metode lokal eksak", "SIMC"). Performance targets are missing for M3.1, M3.2, M3.3, M4 (refresh), M2.2.
- Fix: add Tabel 1a (L0 FR) with the four template rows, e.g. Fungsi: "Menjaga operasi dekat optimum ekonomi (L_SOC <= 0,1% J_opt pada E1; L_BO <= 2% pada E2), tanpa melampaui batas proses (SP2), perintah <= 100 ms setelah data valid (SP3), peralihan ke cadangan <= 300 ms (SP5), biaya <= Rp1,5 juta." Add to Table 2 two columns or sub-lines: "Jenis, rentang, satuan, sumber" for Masukan and "tujuan" for Luaran, and move implementation names to Tabel 4. Use "[ASUMSI]" in place of underlined unknowns (this is a fair equivalent of p.24-25; say so in the table note).

**M4. Theory of operation is not written as a separate narrative.**
- p.26: "Theory of operation is mandatory ... 2-4 sentences explaining how the modules cooperate to achieve Level 0". B300 §2.3 only lists roles ("M1 menghitung ..., M2 mewakili ..., M3 menjalankan F1-F5 ..."); §3.2 explains M3 only. The cooperation (data path) is not narrated in one place.
- Fix: add to §2.3 (and a text line on slide 20): "Teori operasi. Sebelum operasi, M1 menghitung daerah batas aktif, H_r, c_s,r, back-off, dan penalaan PI, lalu menuliskannya ke M3 sebagai berkas berhash (I4). Saat operasi, M2 mengirim 28 pengukuran ke M3 sepuluh kali per detik (I1); M3 memeriksa data, menghitung c = H_r y - c_s,r, menjalankan PI dan pemilih, membatasi hasilnya, lalu mengirim 17 setpoint sekali per detik (I2) ke lapisan dasar di M2. M3.5 mengatur mode dan mengalihkan ke BACKUP bila data tidak valid; M4 menampilkan status dan menerima perintah operator; M3.6 merekam semuanya ke laptop. M5 mencatu M3 dan M4."

**M5. No HW/SW partitioning rationale and no coupling/cohesion evaluation.**
- p.27/p.28 mark both as steps to complete before B300 submission. Table 4 gives component choices but no statement of which functions are hardware (OLED, LED, buttons, level conversion, regulator), which firmware on the ESP32 (M3.1-M3.7), which run on Jetson/laptop software, and why against specific SP. No cohesion/coupling check: M3.5 combines state machine, parameter loading/checking and the 10 ms watchdog (three things); M3.3 combines PI, selector and region selection with hysteresis; M1 has six functions.
- Fix: add a column "HW/PL" to Table 2 and a short paragraph in §3.1: "Pembagian HW/PL. Fungsi dengan batas waktu keras (penerimaan DMA, pengawas 10 ms) dijalankan di inti 1 ESP32 sebagai tugas berprioritas tertinggi karena SP3 dan SP5; antarmuka operator (OLED, LED, tombol) di perangkat keras dengan tugas inti 0 agar tidak menunda siklus kendali; optimasi dan penalaan di laptop (M1) karena IPOPT 395 ms > 100 ms (Tabel 4)." Add "Evaluasi kohesi dan kopling": count of connections between L1 modules (M1-M3, M2-M3, M3-M4, M2-laptop, M5-M3/M4 = 5 of at most 10) and say M3.5 is split or justified.

**M6. Interface table incomplete against p.27 ("EVERY module boundary", name, type, direction, range, timing).**
- Tabel 3 / Tabel L3 / slide 23: ranges and units of the 28/17 float32 values are not in the interface table (only "rentang fisik ... pada berkas parameter"); direction only by arrow; no entry for power M5 -> M3/M4 (and Jetson/laptop supply), for M1 -> M2 (model and scenarios), for operator-M4 (buttons) as a separate row, and no interface table for the internal M3.1-M3.7 and M2.1-M2.4 boundaries (Gambar 2 shows arrows "status data", "mode, daerah", "kejadian" without a table). I6 has a table row but no figure line (C2).
- Fix: add rows "I7 M5 -> M3, M4: 3,3 V DC, <= 100 mA [ASUMSI]" and "I8 M1 -> M2: berkas model dan kasus uji (laptop -> Jetson, Ethernet)"; add column "Rentang/satuan" (e.g. TLNG -165 ... -100 degC [ASUMSI]) or the sentence "rentang dan satuan setiap butir ada pada berkas parameter (L3)" plus one example; add a short Tabel 3b for M3-internal signals (name, type, from, to).

**M7. Level 1 modules are not of similar granularity, and Gambar 2 mixes two levels.**
- p.26 R2. M1 (whole offline optimisation chain, six functions) and M2 (virtual plant, four submodules) sit beside M5 (a USB regulator row) and M4 (display). Gambar 2 draws M4 and M5 inside one box and shows M2.1-M2.4 and M3.1-M3.6 (level 2) in the same figure as M1-M5 (level 1), while the text says "Gambar 2 adalah tingkat 1".
- Fix: caption "Gambar 2 Diagram blok konsep K-A: tingkat 1 (M1-M5) dengan submodul M2 dan M3 (tingkat 2)". Split M1 in Table 2 into M1.1 Optimasi dan identifikasi daerah, M1.2 Hr dan c_s,r (metode lokal eksak), M1.3 Back-off dan ambang override, M1.4 Penalaan SIMC, M1.5 Analisis komposisi, or state in the table note that M1 is offline software and is not decomposed further (justified by p.27 "single well-defined function" only if true). Draw M4 and M5 as two boxes.

**M8. Slides 18-20 cannot be defended from their own text.**
- Slide 18: only L0 and three one-line concepts; F1-F5, H_r, c_s, "28 nilai" are not defined on the slide; no concept diagram, no screening, so a supervisor asking "dari mana tiga konsep itu?" is answered only by the speaker note. Slide 19: the pairwise matrix is "di B300 L2", not on the slide; the sensitivity result is only a half-line in the last row. Slide 20: figure has no M3.7/I6 (C2); the sentence "M3 menjalankan F1-F5" gives no F definitions.
- Fix: slide 18: add a three-box K-A/K-B/K-C mini diagram or a three-column list, plus the one-line screening result and, under the L0 figure, "F1 penyesuaian operasi, F2 pembatasan, F3 pembaruan perintah, F4 status dan mode, F5 perekaman". Slide 19: add the 5x5 pairwise matrix in small type or the line "Bobot: C1 0,298; C2 0,298; C3 0,158; C4 0,158; C5 0,089". Slide 20: add "Teori operasi" as 3 lines (M4 text above), caption "I1-I6".

### MINOR

- m1. B300 Tabel 1 prints weights as 0,30 / 0,30 / 0,16 / 0,16 / 0,09 but totals use 0,298 / 0,158 / 0,089 (printed in text). Recomputing from the exact L2 weights gives K-A 4,59, K-B 2,61, K-C 3,32; with the printed 3-decimal weights K-A 4,60, K-B 2,62. Print the 3-decimal weights in Tabel 1 and slide 19, and state "dibulatkan dua desimal". p.19's example uses normalised ratings; scores here are 1-5 judgments with reasons, which is acceptable for non-measurable criteria; add one line: "Skor 1-5 adalah penilaian tim berdasarkan alasan di kolom kanan; uji kepekaan di Subbab 2.2.2."
- m2. Sensitivity threshold: scaling the other weights proportionally, I get K-C overtaking K-A at C5 of about 0,60, not 0,61 (depends on how the remaining weights are rescaled). Check and state the rescaling rule; "hampir tujuh kali" holds either way (0,60/0,089 = 6,7).
- m3. Gambar 1 is called both "diagram blok tingkat 0" and "DFD tingkat 0". A DFD level 0 shows named external entities (kilang/model, operator, insinyur, laptop); the figure has unlabelled arrow origins. Either name it only "diagram blok" or add entity labels. Two diagrams called "tingkat 1" (Gambar 2 block level 1 and Gambar 5 DFD level 1 of M3) invite confusion; call Gambar 5 "DFD tingkat 1 untuk M3".
- m4. Module names differ between Table 2, Gambar 2 and the DFD: "M3.1 Tautan" / "Tautan dan validasi data" / "Validasi data"; "M3.3 PI dan pemilih" / "PI SOC dan batas, pemilih" / "Hitung setpoint"; "M3.5 Mode" / "Manajer mode" / "Kelola mode"; "M3.6 Perekam" / "Perekam kejadian" / "Rekam". The text (§3.2) says all use the same names. Use the Table 2 names in the figures.
- m5. L0 stakeholder agreement (p.25 R6) is not recorded; "Diperiksa/Disetujui" fields in the cover are blank. Add a line in the revision history or §2.1: "Tingkat 0 disepakati dengan pembimbing pada [tanggal]" only when it happens; otherwise leave it out and do not claim it.
- m6. M2.2 lists the RGA diagonal for five loops (4 SH + T_LNG) but says nothing about the pairing of the 3 pressure loops; add "tiga tekanan buang dipasangkan dengan ... [ASUMSI]" or the reference.
- m7. Slide 22 and Table 2 "M5 ... arus papan <= 100 mA [ASUMSI]": say what the assumption is tested by (e.g. "diukur dengan multimeter pada uji unit"), consistent with §1.2 "beserta uji yang akan memastikannya".
- m8. p.33-style interface check: UART 3,3 V is stated for both ends and baud 460,8 k (2,7 ms per frame computed correctly: 124 x 10 / 460 800 = 2,69 ms; 80 B: 1,74 ms; 92 B: 2,0 ms; 32 B: 0,69 ms, all correct). Add "tegangan logika Jetson dan ESP32 sama (3,3 V), tanpa pengubah level" as a verified fact, if true.

## 5. Do not change (already satisfy the source well)

- AHP in §2.2.1 and L2: criteria derived from B200 SP, pairwise matrix, lambda_max, CI/RI/CR (checked: CR = 0,0029), weighted totals, and the sensitivity statement. This exceeds the p.17-19 method.
- Top-down structure and the explicit alternatives column in Tabel 4 (p.22, p.28 "design decisions with alternatives").
- Frame sizes and timing in Tabel 3 (byte counts 124, 80, 92, 32 and frame times verified); the 2,2 ms budget (0,5 + 0,2 + 0,5 + 1,0) and the 210 ms chain (200 ms + 10 ms) are arithmetically right.
- Error budget derivation (§3.2.4, L4) feeding the specification, in the spirit of p.30/p.38.
- Level 2 leaves M3.1-M3.7 each a single function with a stated rate or period.
- L0 diagram carries all external inputs and outputs (operator, parameter file, measurements, power; setpoints, status, recording): keep these, only neutralise the wording (C1).
- Source labels on every slide ("B300 2.1", "B300 3.1") and the Sumber lines.
- L5 budget arithmetic (sum Rp1.312.200; 18% reserve) is consistent.

## 6. Questions a supervisor could ask, given this source

1. "Dari mana tiga konsep ini? Mengapa tidak ada konsep lain, misalnya pengendali di PC atau PLC sungguhan?" Slide 18 does not answer (no concept table or screening); B300 §2.1 does not either. Fix M2.
2. "Tingkat 0 Anda menyebut UART dan OLED. Apakah K-C memenuhi tingkat 0 yang sama?" Not answerable: it does not (C1).
3. "Di mana lapisan komposisi di diagram arsitektur?" Slide 20 does not show it; slide 22 and 23 do (C2).
4. "Modul mana yang memenuhi SP-nya M5?" Slides 4 and 22 contradict each other (M1).
5. "Bagaimana modul-modul bekerja sama? Jelaskan dalam tiga kalimat." The speaker note on slide 20 has half; the slide text has only the role list (M4).
6. "Mengapa kendali ada di perangkat keras ESP32 dan bukan di perangkat lunak di PC? Apa dasarnya terhadap SP?" B300 Tabel 4 and slide 28 answer for the microcontroller choice, not as HW/SW partition (M5).
7. "Berapa rentang dan satuan nilai yang dikirim di I1 dan I2?" Not on slide 23; only in parameter file (M6).
8. "Apakah K-C benar-benar kalah? Bagaimana kalau bobot C5 Anda ubah?" Slide 19 and B300 answer with the 0,61 threshold; recheck the number (m2).
9. "Seberapa terikat M3.5 dengan modul lain?" No coupling/cohesion evaluation (M5).
10. "Apakah pembimbing sudah menyetujui tingkat 0?" Not recorded (m5).
