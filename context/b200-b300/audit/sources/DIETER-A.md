# Audit DIETER-A: Dieter & Schmidt, *Engineering Design* (5th ed.), against B200-002, B300-001 and the 37 slides

## 1. Header

**Source id:** DIETER-A. Dieter & Schmidt, *Engineering Design*, 5th ed. (McGraw-Hill). Page numbers below are the printed book pages, not PDF pages.

**Read in full (text extracted with `pdftotext`, then read or searched):**
- PDF pp. 207–209: Sec. 5.8 Codes and Standards (book pp. 181–182). Read in full.
- PDF pp. 854–883: Ch. 17 Legal and Ethical Issues (book pp. ~830–860). Searched by heading, then read in full: 17.6.5 Design Aspect of Product Liability and 17.6.6 Business Procedures (book pp. 838–839), plus the Ethics, Codes of Ethics and IP passages. The contract-law and tort passages (17.3–17.5) were skimmed by headings only.
- PDF pp. 27–141, Ch. 1 and Ch. 3 (the parts that bear on a specification), read:
  - Ch. 1: Sec. 1.4 "Considerations of a good design", including 1.4.1 and 1.4.3 (book pp. 14–18). Also the phase list of the design process (pp. 19–20), "Designing to codes and standards" (pp. 26–27), "Design review" (pp. 29–30), and "Societal considerations" (pp. 31–33).
  - Ch. 3: 3.2 Identifying customer needs (pp. 77–), 3.3.2 Kano classes (pp. ~85–86), 3.4 Establishing engineering characteristics, with 3.4.4 (pp. 91–98), 3.5 House of Quality with 3.5.2–3.5.3 (pp. 102–109), and 3.6 Product design specification, Tables 3.3 and 3.4 (pp. 109–113).
- **Skimmed only, not read in full:** Ch. 2 (Product development process), apart from the stage-gate passage on reviews. The marketing, organisation and innovation parts (2.4–2.6) are not relevant to B200/B300. Ch. 1 Sec. 1.2–1.3, 1.5–1.7 and Ch. 3 Sec. 3.3.1, 3.4.1–3.4.3 and the end-of-chapter problems (book pp. 111–120) were skimmed. The worked CD-case examples were read only as far as the PDS Table 3.4.
- **Not read:** Ch. 5 beyond Sec. 5.8, and Chapters 7–16, which are outside the assigned scope.
- **Read in full for the deliverables:** B200 (text), B300 (text), `slides.md`, and the AUDIT-BRIEF. The B200 and B300 PDFs were not opened visually; the checks use the text only. Figures were not inspected. For B100 traceability I only grepped `b100-002.pdf` (stakeholder section 2.3.3 and Tabel 5).

**Caveat on the source.** Dieter is US-centred (OSHA, CPSC, UL, ANSI, ABET). No clause of it applies to Indonesia or to process-plant control software directly. I use it for the method (PDS, HOQ, review, codes versus standards), not for jurisdiction. Where a requirement is an analogy, I say so.

## 2. Requirements from the source

REQUIRED means the book says the PDS or design process must contain it. RECOMMENDED means good practice.

| # | Source location | Requirement | Level |
|---|---|---|---|
| R1 | 3.1, p. 77 | The team writes a starting PDS at problem definition. The PDS is the governing document and evolves. It is not final until detail design. | REQUIRED |
| R2 | 3.2, p. 77 | Identify customers broadly: end users, purchasers and influencers, and internal customers. Consult both. | RECOMMENDED |
| R3 | 3.3.2, Kano, pp. ~85–86 | Classify customer requirements (expecters, spokens, unspokens, exciters) and prioritise them. Do not maximise everything. | RECOMMENDED |
| R4 | 3.4, pp. 91–92 | State the requirements as solution-neutral engineering characteristics (ECs): design parameters, design variables and constraints. Do not suggest a single concept. Do not reinterpret the customer's words without checking. | REQUIRED |
| R5 | 3.5.2, Room 2, p. 102 | Each EC is a measurable value with units and an improvement direction (↑/↓/none). | REQUIRED for a HOQ, RECOMMENDED otherwise |
| R6 | 3.5.2, Rooms 1, 4, 5 | Link customer requirements to ECs in a relationship matrix with strength codes (9/3/1). Rate CR importance 1–5. Rank ECs. CTQ requirements are those rated 4–5. | RECOMMENDED (streamlined HOQ) |
| R7 | 3.5.3, p. 108 | Use the HOQ ranking to decide which ECs are constraints and which are design variables or selection criteria. Parameters fixed by regulation or physics need not appear in the HOQ. | RECOMMENDED |
| R8 | 3.6, pp. 109–110 | The PDS is quantitative, with ranges or limits (example: "5 hp ± 0.25 hp"). It says as little as possible about how. | REQUIRED |
| R9 | Table 3.3 | PDS elements: product identification (functions, key performance targets, **service environment including predictable misuse**, user training); key deadlines; physical description (fixed variables and constraints); financial requirements; life-cycle targets (useful life, cost of operation, maintenance, reliability, end of life); social, political and legal requirements (**safety and environmental regulations, standards, safety and product liability, intellectual property**); manufacturing and suppliers. Not every item is needed for every product. | RECOMMENDED checklist |
| R10 | 1.4.1, p. 14–15 | Performance requirements: primary (function) and complementary (life, robustness, reliability, maintenance and safety, noise). The design must meet legal requirements. | REQUIRED |
| R11 | 1.4.3, p. 18 | Codes of ethics demand that the engineer protect public health and safety. Foreseeable unintended use must be anticipated. Where it cannot be designed out, warnings and instructions are needed. Human-factors engineering applies (display, response time). | REQUIRED (principle) |
| R12 | pp. 26–27 | Design to codes and standards. A code is a legal collection of rules (what, when). A standard says how and is a recommendation. A specification is specific to one situation. | RECOMMENDED |
| R13 | 5.8, pp. 181–182 | Know where the applicable standards and specifications come from (ANSI, ASTM, ISO). Standards are expensive and not free on the web. | RECOMMENDED (informative) |
| R14 | Design review, pp. 29–30 | Hold design reviews (at least conceptual, interim and final). Each has a technical part, checked against the PDS, and a business part (cost, schedule, resources). The reviewers are independent of the designers. Minutes record decisions and action items. The PDS is kept updated. The outcome may be to stop the project. | REQUIRED for a formal process |
| R15 | p. 20 and Ch. 1 phase list | After concept selection, return to the PDS and commit to CTQ values and the cost–performance trade-offs. A design review precedes the next phase. | RECOMMENDED |
| R16 | Societal considerations, pp. 31–33, Table 1.1 | Treat environmental performance as a design consideration, not only a regulatory duty. | RECOMMENDED |
| R17 | 17.6.5, pp. 838–839 | To limit liability: (1) adhere to industry and government standards; (2) test thoroughly and identify the ways the product can become unsafe, then design out the failure modes; (3) study upstream and downstream components and warn of foreseeable misuse from those relations; (4) keep complete documentation of design, test and quality; (5) design warning labels and manuals as part of the design; (6) take legal advice for unfamiliar designs; (7) hold a formal design review before release. | RECOMMENDED (US product-liability frame, but the engineering content generalises) |
| R18 | Ch. 17, ethics and IP | Know the legal and ethical duties: confidentiality, ownership of ideas, intellectual property (patents, copyright, trade secrets), and the professional code of ethics. | RECOMMENDED |

## 3. Compliance matrix

| R# | B200 / B300 / slides location | Status | Evidence |
|---|---|---|---|
| R1 | B200 whole; revision history (B200 p. 3); slide 5 | MET | B200 is the controlled spec. Rev. 002 records what changed. Slide 5 shows the evolution since Monev. |
| R2 | B100 2.3.3 (not B200); B200 §1.1 says only "operator"; slides 3–4 | PARTLY | B100 names control engineers, panel operators, Pak Risvan as prototype user, and the facility owner. B200 and the slides name no user class beside N1–N5. |
| R3 | B200 §2.1.2, §2.1.3 ("syarat gugur"); slides 4, 10, 11 (speaker notes: "Kano must have") | PARTLY | Only N2 and N3 are marked as knock-out. N1, N4 and N5 have no class or importance. The Kano word appears only in speaker notes, with "must have" instead of the book's "expecters". |
| R4 | B200 §2.1 (intro: "abstrak"), Tabel 1, Tabel 2 | PARTLY | The text states solution neutrality, but "karakteristik produk" in Tabel 1 means the functions F1–F5, which are not measurable ECs. SP5 prescribes "tahan setpoint terakhir" (a behaviour, not only a result). |
| R5 | B200 Tabel 2, SP targets | PARTLY | Targets carry numbers and units. There is no improvement direction column and no explicit design variable versus constraint split. |
| R6 | B200 Tabel 1 and Lampiran L1; slide 4 | PARTLY | A need → function → SP → module → test trace exists (L1) and is complete. There is no importance rating of needs and no strength of link between needs and ECs. |
| R7 | B200 §2.1 "Konstrain"; SP2 "Alasan" | PARTLY | The constraints are listed. SP2 limits are treated as constraints because they equal the optimisation constraints, which is sound. There is no ranking showing which SPs are critical to quality. |
| R8 | B200 §2.1.1–2.1.8, Tabel 2 | MET | Quantitative, with a condition for each target. SP4 states pass counts, and verification gives n and confidence. |
| R9 | B200 §2.1 and §1.3 | PARTLY | Covered: functions, key performance targets, constraints (B100), deadline (32 weeks), cash limit, user training (SP4 card), reliability statistics (§2.3). Missing: service environment and misuse, applicable standards and regulations, safety and liability statement, intellectual property, life-cycle targets (useful life, maintenance, end of life). See issues 3–6. |
| R10 | B200 SP1–SP8 | MET | Primary function is SP1. Complementary: robustness (SP8), reliability (§2.3 statistics), safety of operation (SP2, SP5), record-keeping (SP6). |
| R11 | B200 SP2, SP5, SP8; B200 "Alasan" of SP8; B300 L6; slide 34 | PARTLY | The plant-safety logic is strong (limit violation = 0, backup mode, FMEA-style L6). There is no statement about public or operator safety as a duty, no foreseeable-misuse statement, and no statement of the intended safe use of the prototype. Human factors appear only in SP4. |
| R12 | B200 §1.3 [6] IEEE 1233, [15] IEC 60034-1; B300 §2.1 (IEC 61131-3 for K-C only) | PARTLY | Standards are cited for the specification method and the motor rating. No standard is named for the control or safety function, and no sentence says why none applies. |
| R13 | – | N/A | Informative. |
| R14 | B300 §4 and Gambar 6 (milestones: HIL integration week 22, B500 report week 32); slide 33 ("Permohonan") | PARTLY | The slides ask for approval, which works as a conceptual/interim review. No review criteria are stated. Nothing says that a later review will compare B400/B500 results against B200. The independent reviewer and the minutes are the supervisors' role, but this is not written. |
| R15 | B200 revision history; B300 §2.3 | PARTLY | CTQ-type values are committed (0.1%, 2%, 100 ms). The cost–performance trade-off is shown for instrument accuracy (L4 table, T_LNG 0.4 K), which is good, but is not framed as a PDS refinement. |
| R16 | B200 §2.1 ("biaya operasi" includes CO₂, L2) | MET | CO₂ is priced into J (68.8 t/h at the nominal point). It is not stated as an environmental objective. |
| R17 | B200 SP6 (documentation), SP8 (failure modes), L6 B300; B200 "Konstrain" ("proteksi kilang di luar lingkup") | PARTLY | (2) and (4) are met. (3) is partly met: the upstream/downstream relation is stated as plant protection being out of scope (B200 SP8 "Alasan"; slide 13). (1), (5) and (7) are not addressed. |
| R18 | B200 §1.3 [9], [10], [13], [16] | PARTLY | Sources are cited. Nothing is said about the licences of the tools (CasADi, IPOPT, Jetson/ESP32 SDKs) or about the confidentiality of the restricted P&ID content. |

## 4. Issues

### CRITICAL
None found against this source. Nothing in B200/B300 contradicts Dieter, and the spec is more quantitative than the book's own example PDS (Table 3.4). The items below are gaps, not errors.

### MAJOR

**M1. B200 has no statement of applicable standards, regulations and safety/liability position (R9, R11, R12, R17).**
Where: B200 §2.1 (Konstrain paragraph) or a new §2.1.9. Slides 10 and 13. Source: Table 3.3, "Social, Political, and Legal Requirements"; 1.4.3 (p. 18); 17.6.5 (pp. 838–839).
Problem: a supervisor can ask "which standards does the product have to follow, and why none?". The documents cite IEC 60034-1 (motor rating) and IEEE 1233 (spec method) only. The product sits above a base layer in an LNG plant, and the only statement on safety is "proteksi kilang di luar lingkup". Dieter expects that the PDS names the standards or says explicitly that they do not apply.
Fix: add a short paragraph, marked as scope and not as a certification claim. Text to insert in B200 after "Konstrain.":
> "Standar dan batas penggunaan. Produk ini adalah prototipe penelitian yang hanya diuji pada model kilang virtual (HIL) di laboratorium; produk tidak dipasang pada kilang dan tidak menggantikan sistem proteksi atau sistem instrumentasi keselamatan kilang. Karena itu standar keselamatan fungsional kilang (misalnya seri IEC 61508/61511) tidak diterapkan pada prototipe ini [ASUMSI: lingkup disetujui pembimbing]. Standar yang dipakai adalah IEEE 1233 untuk penulisan spesifikasi [6] dan IEC 60034-1 untuk definisi rating motor [15]. Pemasangan pada kilang nyata memerlukan penilaian keselamatan tersendiri di luar lingkup tugas akhir."
Check before inserting: I did not verify the IEC 61508/61511 numbers against any file in this task. Mark them [ASUMSI] or confirm them against the team's own sources. Do not add them if the team cannot cite them.

**M2. B200 does not prioritise the needs or identify the critical-to-quality ones (R3, R6, R7).**
Where: B200 Tabel 1, B200 L1; slides 3, 4, 14. Source: 3.3.2 (Kano), 3.5.2 (Room 1 importance 1–5; CTQ = 4–5), 3.5.3.
Problem: only N2 and N3 are called "syarat gugur". N1, N4 and N5 have no stated class, and the reader cannot see which SPs matter most. The slide speaker notes use "Kano must have", which is not the book's wording. Supervisors question from the slides, and the notes are not shown.
Fix: add one column to B200 Tabel 1 and to slide 4: "Kelas kebutuhan (Kano)". Suggested wording, to be confirmed by the team: N2, N3 "syarat gugur (expecter): tidak boleh gagal satu kali pun"; N1 "dinyatakan pelanggan (spoken): ukuran utama nilai produk"; N4 "expecter/spoken"; N5 "unspoken: dibutuhkan penilai agar hasil dapat dipercaya". Do not invent importance numbers 1–5. Either give them with a source (Pak Risvan's or the supervisors' rating) or leave the column as a class only.

**M3. "Karakteristik produk" in B200 Tabel 1 is a list of functions, not engineering characteristics (R4, R5).**
Where: B200 Tabel 1 heading ("Karakteristik produk (B100, Tabel 5)"), §1.1 ("karakteristik F1–F5"). Source: 3.4 and 3.5.2 Room 2 (p. 102): ECs are measurable, with units and improvement direction; "function" and "EC" are different things.
Problem: a reader familiar with Dieter or Ford and Coulston will read F1–F5 as ECs and find no units. The measurable ECs are in Tabel 2, but that table's first column also says "Karakteristik".
Fix: rename the Tabel 1 heading to "Fungsi produk (B100, Tabel 5)" and the Tabel 2 column to "Fungsi". Add one line under Tabel 2: "Setiap target adalah karakteristik rekayasa terukur dengan satuan; arah yang diinginkan ditulis dengan ≤ atau ≥, dan 100% berarti tidak ada pengecualian." Change B100 references accordingly only if the B100 table caption is itself "Fungsi dasar" (B100 Tabel 5 reads "Fungsi dasar dan kebutuhan yang dipenuhi"). This also removes a small risk of a naming conflict between B100 and B200.

**M4. The PDS has no service-environment or misuse statement, and no statement of who uses the product (R2, R9, R11).**
Where: B200 §1.1 and §2.1; slide 4 or 6. Source: Table 3.3 "Service environment (use conditions, storage, transportation, use and predictable misuse)"; 1.4.3 (foreseeable unintended use); 17.6.5 point 3.
Problem: B200 covers the plant conditions (D, E1, E2, T27) but not the environment of the physical board (laboratory bench, 5 V USB supply, no EMC target) and not the foreseeable misuse. A foreseeable misuse here is concrete: someone connects the board to a real DCS, or runs it with a parameter file for another region or plant. B300 L6 handles a wrong parameter file (CRC-32, FAULT) but does not name the risk as misuse.
Fix: add to B200 §2.1 a "Lingkungan pemakaian dan penyalahgunaan yang dapat diperkirakan" paragraph, in the form:
> "Pengguna: insinyur kendali proses dan operator panel (pengguna yang dituju), pembimbing sebagai penilai prototipe [1]. Lingkungan: bangku laboratorium, catu 5 V USB, tanpa target ketahanan lingkungan. Penyalahgunaan yang dapat diperkirakan: (i) memuat berkas parameter untuk kilang atau daerah lain (ditolak oleh CRC-32 dan rentang; B300 L6); (ii) memakai keluaran pada kilang nyata tanpa penilaian keselamatan (di luar lingkup; lihat Standar dan batas penggunaan)."
This text uses only facts already in B100 2.3.3 and B300 L6. Check the "5 V USB" wording against B300 M5 (it matches).

### MINOR

**m1. Slide 14 and B200 Tabel 2 have no improvement-direction column (R5).** The symbols ≤ and ≥ already carry the direction. A footnote "≤ lebih kecil lebih baik" is enough. It is not worth a new column.

**m2. No formal design-review plan (R14, R15).** B300 §4 gives two milestones, week 22 and week 32. Dieter expects a conceptual review (now), an interim review (when the architecture and critical parameters are fixed) and a final review. Fix: add one sentence in B300 §4, for example "Tinjauan rancangan: konsep (kini, B200/B300), antara (akhir minggu 22, integrasi HIL), akhir (minggu 32, B500), masing-masing membandingkan hasil dengan B200." Flag that the supervisors set their own review schedule, so phrase it as a proposal. On slide 33 ("Permohonan") the request already works as the conceptual review. Add "kriteria tinjauan: B200 Tabel 2" if there is room.

**m3. No life-cycle targets (R9).** The PDS template lists useful life, maintenance and end of life. For a research prototype, say so in one line, for instance "Masa pakai, pemeliharaan, dan akhir pakai tidak ditargetkan pada prototipe; parameter dihitung ulang oleh M1 bila kilang atau model berubah." This also answers the question about retuning (see section 6). Do not claim a number for MTTF.

**m4. No benchmarking against what exists (Dieter 3.4.1–3.4.2, skimmed).** The targets (0.1%, 2%) are derived from the B100 budget and from the literature (Jensen–Skogestad for the model). No statement compares the product with current industrial practice (for example, a fixed-setpoint plan or a commercial optimiser). Dieter treats benchmarking as the basis for the EC targets. Fix: one sentence in B200 §2.1 or slide 6, "Pembanding: setpoint tetap (Hr tunggal) pada 19 dari 23 kasus layak (B300 Tabel 4)", which is already in B300 Tabel 4. Do not claim data about commercial systems without a source.

**m5. Tools and IP (R18).** B300 §3.2.4 uses CasADi, IPOPT, FreeRTOS and ESP-IDF; B200 uses Verheyleweghen's code as a comparison. No one asked about licences. If a supervisor does, answer "terbuka; hanya dipakai untuk penelitian" only after the team checks the licences. I could not verify this, so do not add it to the documents without a check.

**m6. Slide notes use "Kano must have" (slides 4 and 10 notes).** Use the book's words ("expecter" / "syarat gugur") or define "must have" at first use. The Kano labels in this edition are expecters, spokens, unspokens and exciters, not must-be/one-dimensional/attractive.

**m7. Solution-neutrality wording (R4, R8).** SP5 target says "Mode cadangan, yang menahan setpoint valid terakhir". SP4 target says "dengan paling banyak 3 aksi tombol" and "kartu petunjuk satu halaman". These describe behaviour that is also design. Because B100's objective already fixed the product as a setpoint layer, this is acceptable. If a reviewer pushes, point to B200 §2.1 "spesifikasi menyatakan apa yang dicapai, bukan komponen". No change needed.

## 5. Do not change

- B200 §2.1 quantitative targets with units, conditions and rationale (R8). They exceed Dieter's own example PDS in precision. Keep the "Alasan" paragraphs; they supply the "why this number" that the book asks for.
- The need → function → SP → module → test trace (B200 L1, B300 L1, slide 4). It is a complete streamlined HOQ chain (R6) without the matrix symbols. Do not convert it into a matrix; the table form is clearer.
- Pass criteria fixed before testing, and independent measurement (§2.3; slide 15). This is stronger than anything Dieter requires of a PDS.
- SP7 as a gate ("SP1 hanya dinilai bila SP7 lulus"). Dieter's 17.6.5 point 2 (test thoroughly) is met in a better form.
- The revision history and slide 5 (R1: PDS evolves). Keep both.
- The CO₂ cost inside J (R16). Do not add a separate environmental SP; it would duplicate SP1.
- B300 L6 failure-mode table and slide 34 (R17 point 2): correct and traceable to tests.
- The scope statement "proteksi kilang di luar lingkup" and SP8 "dampaknya dilaporkan; pencegahan tugas sistem proteksi" (R11, R17 point 3). Only add the explanation in M1; do not rewrite the SP.

## 6. Questions a supervisor could ask, given this source

| Question | Answered by slides or documents? |
|---|---|
| "Who is the customer, and who decided N1–N5?" | B100 2.3.3 answers it. Slides 3–4 do not name users. Answer orally: control engineers and panel operators, Pak Risvan as prototype user (see M4). |
| "Which needs are most important, and how do you know?" | Only N2 and N3 are called "syarat gugur". Not answered for N1, N4, N5 (M2). |
| "Is 'karakteristik produk' the same as an engineering characteristic with a unit?" | Not clear (M3). |
| "What standards apply to this product, and why none for the safety function?" | Not answered (M1). |
| "What happens if someone connects the board to the real plant?" | Partly: slide 13 and B200 SP8 say protection is the plant's job. No misuse statement (M4). |
| "Where is the design review, and what will the next one check?" | Slide 33 requests approval. No later review is planned in writing (m2). |
| "How do you know 2% and 0.1% are the right budgets?" | Answered: slide 8 (0.1% is one-twentieth of the 2% B100 budget; 2% from B100). |
| "Why does 100 ms (SP3) matter?" | Answered: slide 11 gives the chain from 1 s control period to h/2 = 0.5 s delay. |
| "Is the product safe if the model is wrong?" | Answered: SP8a (UA ±10%, ηs, actuators) and SP8b; slide 13 and slide 16. |
| "What is the useful life or the maintenance of the product?" | Not answered (m3). Prototype; one line would settle it. |
| "How does this compare with what industry does today?" | Partly: B300 Tabel 4 gives fixed structure versus per-region (19 of 23 versus 23 of 23). Not framed as benchmarking (m4). |
| "Who owns the code and the model, and may the P&ID content be shown?" | Not answered; B200 refers to P&ID System 25 content (sources of FF-1/2/3) and slide 9 shows it. The project notes say publication was approved by the supervisor. Confirm the wording of that approval before the presentation. I could not check it from the files in this audit. |

**One-line summary:** 0 critical, 4 major, 7 minor issues; the gaps are standards and safety statement, need prioritisation, "characteristic" terminology, and environment/misuse.
