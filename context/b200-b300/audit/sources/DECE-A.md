# Audit DECE-A: Ford & Coulston, *Design for Electrical and Computer Engineers* (2024), against B200-002, B300-001 and the 37 slides

## 1. Header

- Source id: DECE-A. Ford & Coulston, *Design for Electrical and Computer Engineers: Theory, Concepts, and Practice*, open textbook, CC BY-NC-SA 4.0, 2024. PDF: `/home/claude/830102726/course/textbooks/ford-coulston-2024-design-for-ece-cc-by-nc-sa.pdf`.
- Read in full: PDF pp. 13–81. These are Ch. 1 (design process), Ch. 2 (project selection, needs identification, needs/objectives statements, §2.7 Problem Statement format), Ch. 3 (the Requirements Specification, §3.1–3.8) and Ch. 4 (concept generation and evaluation, §4.1–4.4). Also read PDF pp. 241–248 (Appendix B, AHP). Page numbers below are the book's printed pages (about PDF page minus 10).
- Skimmed rather than read line by line: the Ch. 3 catalogue of requirement categories (reliability, maintainability and the like, pp. 40–44) and the Ch. 1 and Ch. 2 feasibility and project-selection text. Neither affects the findings.
- Not read, and out of my scope: Ch. 5–10, in particular Ch. 7 (testing). B200 cites "Bab 3 dan 7" and B300 cites "Bab 5–7 dan 10". I could not check those chapter-level citations.
- Deliverables read in full: B200-002 text (14 pp.), B300-001 text (17 pp.), `slides.md` (37 slides, speaker notes included). I did not view the PDF page images or the PNG figures, so figure content (`l0/l1/state/flow/dfd`) is not audited here.
- Cross-check: B100 rev. 2 text, only for the AHP method and Kano categories.
- I recomputed these numbers, and they are correct: AHP weights (0.298/0.298/0.158/0.158/0.089), the totals 4.60/2.61/3.32, and CR ≈ 0.003. I also rechecked the J formula (130.59 USD/h per MW), the percentages in L4, the 0.05^(1/n) reliability bounds, the SP3 "one fifth" ratio, the SP4 "about 20%" ratio and the Σλe = 131.8 sum.

## 2. Requirements from the source

REQUIRED means the book says "should/must" in the normative sense of the chapter (properties, format, checklist Table 3.8). RECOMMENDED means good practice.

| # | Source (printed page) | Requirement | Level |
|---|---|---|---|
| R1 | §3.2 p.33 | Each engineering requirement is **abstract**: states what, not how (no implementation unless a declared constraint). | REQUIRED |
| R2 | §3.2 p.33 | Each is **verifiable**: there is a way to measure or demonstrate it in the final system; "if there is no way to verify, it should not be a requirement". | REQUIRED |
| R3 | §3.2 p.33 | Each is **unambiguous**: a single meaning, short complete sentences. | REQUIRED |
| R4 | §3.2 p.33 | Each is **traceable** to a marketing requirement (customer need). | REQUIRED |
| R5 | §3.2 p.34 | Fifth property **realism**: show the target is technically feasible (model, prototype, benchmark, experience). If feasibility cannot be shown, build in tolerance and update as development proceeds. | REQUIRED (book's own addition to IEEE 1233) |
| R6 | §3.2 p.34 | A good requirement has a **capability** and a **condition** (measurable/testable attributes). | RECOMMENDED |
| R7 | §3.2 pp.34–35 | **Constraints** (design decisions imposed by the environment or stakeholder) may violate abstractness. They should be identified as constraints. | REQUIRED (identify) |
| R8 | §3.2 pp.35–36 | Identify applicable **standards** (safety, testing, reliability, communications, data formats, documentation, connectors), the level of interaction (user, implementation, development), and ask the client. | REQUIRED (Table 3.8 item 6) |
| R9 | §3.2 p.36 | Identify requirements from the customer, the environment and the technical community, using the IEEE 1233 techniques (workshops, interviews, benchmarking, prototyping and simulation, document review). | RECOMMENDED |
| R10 | §3.3 p.44 | The specification set is **normalized/orthogonal** (no overlap or redundancy). | REQUIRED |
| R11 | §3.3 p.44 | The set is **complete**: all end-user needs and the needs of implementation. | REQUIRED |
| R12 | §3.3 p.44 | The set is **consistent** (not self-contradictory). | REQUIRED |
| R13 | §3.3 p.44 | The set is **bounded**: minimum acceptable bounds, no over-specification. | REQUIRED |
| R14 | §3.3 p.44 | The set is **modifiable**: baseline requirements, version-tracked, changes agreed by affected parties. | REQUIRED |
| R15 | §3.3 pp.44–45 | **Validation** ("are we building the right product?"): review by stakeholders. Check traceability and verifiability per requirement, orthogonality, completeness and consistency for the set. | REQUIRED |
| R16 | §3.3 p.45 | The specification contains **both marketing and engineering requirements and the mapping** between them. | REQUIRED |
| R17 | §3.4 pp.45–48, §3.6 p.54 | Table format: **Marketing Req. (mapped) / Engineering Req. / Justification** per row, with the marketing requirements listed under the table. | REQUIRED (format) |
| R18 | §3.6 p.54 | The requirements document includes **Needs, Objectives, Background** (the Problem Statement) followed by the requirements table, plus tradeoff matrices and benchmarks "as necessary". | REQUIRED/RECOMMENDED |
| R19 | §3.6 Table 3.8 p.54 | Self-assessment checklist: abstract, verifiable, unambiguous and concise, traceable, realistic and justified, standards/constraints identified; normalized, organized by similarity, complete, bounded, validated by all stakeholders. | RECOMMENDED |
| R20 | §3.5 pp.50–53 | Advanced analysis: engineering–marketing tradeoff matrix (with polarity), engineering tradeoff matrix, competitive benchmark table, House of Quality. | RECOMMENDED |
| R21 | §2.4 pp.19–22 | Needs elicitation (Ulrich–Eppinger, 5 steps): raw data → needs (marketing requirements in customer language, no number, "state of being") → hierarchy (objective tree) → **relative importance (pairwise weights)** → review. Do not let the customer's solution limit the design space. | REQUIRED for B100, RECOMMENDED to carry forward |
| R22 | §2.6–2.7 pp.25–27 | The needs statement must not give a solution and must describe current limits. The objectives statement gives preliminary objectives and an input/output description of the solution, without implementation detail. | REQUIRED |
| R23 | §4.2 pp.62–65 | **Concept generation**: external search (literature, patents, benchmarks, experts), internal search (brainstorming, brainwriting, NGT, SCAMPER) and systematic exploration (decompose into sub-functions, concept table, concept fan). | REQUIRED for the concept stage |
| R24 | §4.2 p.65, §4.3 p.70 | Evaluate concepts from user needs and engineering considerations. Discard infeasible concepts first (cost, time, risk), without discarding good ideas permanently. Warning: numeric scores are not infallible and can be geared to a preconceived solution. | REQUIRED |
| R25 | §4.2 p.66, §4.3 p.70 | Strengths/weaknesses analysis, AHP/decision matrix, and Pugh selection as alternative evaluation methods. Critically and objectively evaluate all concepts against **common criteria**, and **identify the selected concept and the rationale**. | REQUIRED (common criteria, rationale), RECOMMENDED (methods) |
| R26 | App. B pp.231–234 (§4.2 pp.66–69) | AHP steps: (1) criteria, **ideally before the alternatives** (otherwise bias); (2) weights by pairwise comparison, scale 1–9, matrix reciprocal, weights normalized by geometric mean or similar, and note inconsistency; (3) rate alternatives per criterion, with a quantitative metric or a stated rubric, and **ratings normalized per criterion**; (4) weighted-sum score S = Σωα; (5) **review the decision** by varying weights and ratings and re-examining subjective ratings. | REQUIRED (steps), RECOMMENDED (geometric mean) |
| R27 | App. B pp.235–237 | Hierarchical criteria and sub-criteria are weighted at each level. | RECOMMENDED |
| R28 | §3.2 p.37 and §3.4 | A requirement states its verification (test or measurement) and its test conditions. Test conditions follow the book's Ch. 7. | REQUIRED (verifiable) |

## 3. Compliance matrix

| R | B200 | B300 | Slides | Status | Evidence |
|---|---|---|---|---|---|
| R1 abstract | §2.1 intro claims abstractness. SP1(d), SP4(a), SP5, SP4 target name solution elements. | §3.2.4 (design decisions are correctly kept here) | 8, 9, 11, 12 | PARTLY | SP1(d) "FF-1, FF-2, FF-3 bekerja pada laju pengisian minimum" names the control element. SP4(a) "daerah batas aktif" is SOC vocabulary. SP5 "Mode cadangan, yang menahan setpoint valid terakhir". None is marked as a constraint. See issue 3. |
| R2 verifiable | §2.3 (Tables 3–10), L5 | – | 15, 16 | PARTLY | Every SP has a method, a procedure and a pass criterion except SP1(d), which has no pass criterion. SP8(b) "mode selalu terdefinisi" has no definition. See issues 1 and 7. |
| R3 unambiguous | §2.1.x | – | 8–13 | PARTLY | "minimum" (SP1d), "batas mutlak" (SP8b), "cair penuh" (SP2) have no tolerance. SP5 time origin is ambiguous. See issues 1 and 7. |
| R4 traceable | Table 1, L1, "Asal" lines | L1 | 3, 4 | PARTLY | SP1–SP6 trace cleanly. SP7 and SP8 do not trace to a need (issue 4). |
| R5 realistic | L4 plus "Alasan" paragraphs | §3.2.4 budgets | 17 | PARTLY | Strong for SP1, SP2 (23 of 33 D cases), SP7. Weak or absent for T27, the 10 unvalidated D cases, SP8a/b, SP4b. See issue 5. |
| R6 capability + condition | all SP "Target" | – | 8–13 | MET | Each target has a number, a unit and a condition (D, E1/E2, 1 h, 8 h). |
| R7 constraints identified | §2.1 "Konstrain" paragraph | §2.3 | 7 | PARTLY | B100 constraints are listed. Solution-bearing requirements are not labelled as constraints (issue 3). |
| R8 standards | IEC 60034-1 only for motor rating [15] | IEC 61131-3 mentioned for K-C | – | MISSING | There is no statement of applicable standards (communication, safety, test) and no statement that none apply. See minor issue 14. |
| R9 elicitation techniques | §1.1, L4 (model, data sheets, literature) | – | 3 | PARTLY | Benchmark, simulation and document review are used. There is no stakeholder-technique statement. B100 covers needs. |
| R10 orthogonal | – | – | – | PARTLY | SP8a/b/c restate SP2, SP3 and SP5 under stress. SP7 is a model property, not a product property (issue 10). |
| R11 complete | §2 intro, Table 1 | L1 | 4 | PARTLY | There is no statement on completeness. Standards/environment categories are not mentioned (issues 10 and 14). |
| R12 consistent | – | – | – | PARTLY | "Produksi LNG tetap" (SP1) versus "batas laju umpan diturunkan" (B300 §3.2.2, T27 at 110%) is not reconciled (issue 5). |
| R13 bounded | "Alasan" paragraphs | – | – | MET | Targets are tied to a budget or a physical reason (0.1% = 1/20 of 2%, and so on). |
| R14 modifiable | Revision history (001→002) | revision history | 5 | MET | Baseline and changes are recorded. |
| R15 validation | signature block (empty dates) | same | 33 | PARTLY | Slide 33 requests approval. The set-level checks are not written anywhere. |
| R16 marketing + engineering + mapping | Table 1, L1 | L1 | 3, 4 | PARTLY | The mapping exists. The marketing requirements (N1–N5 text) are not in B200, only the codes (issue 2). |
| R17 table format | Table 2 (No/F/SP/Target) | – | 14 | PARTLY | There is no need column and no justification column. Justification sits in prose (issue 2). |
| R18 Needs/Objectives/Background | none (refers to B100 [1]) | none | 3 | PARTLY | Slide 3 has them, B200 does not (issue 2). |
| R19 checklist | – | – | – | MISSING | No self-assessment. |
| R20 tradeoff matrix / benchmark | – | – | – | MISSING | Literature comparisons exist (127 MW, Jensen–Skogestad, Verheyleweghen). There is no tradeoff matrix (minor issue 13). |
| R21 needs → importance | N2/N3 "syarat gugur" only | AHP weights are for B300 criteria | 3, 4 | PARTLY | B100 has Kano categories. Relative weights of N1–N5 are not carried to B200 (minor issue 12). |
| R22 needs/objectives style | – | – | 3 | MET | Slide 3 is in neutral wording. |
| R23 concept generation | – | §2.1 (3 concepts K-A/B/C), §3.2.4 Table 4 | 18, 28, 29 | PARTLY | No external or internal search or decomposition is described. There are 3 architecture options plus option tables per sub-decision (issue 8). |
| R24 evaluation / discard infeasible | – | §2.2.2 | 19 | PARTLY | K-C is discarded for cost and jitter. No statement on screening or on the geared-score warning (issues 8 and 9). |
| R25 common criteria + rationale | – | §2.2.1–2.2.2 | 19 | MET | The same 5 criteria are applied to all 3 concepts. The rationale is stated. |
| R26 AHP steps | – | §2.2.1, L2, Table 1 | 19 | PARTLY | Step 2 is done well (full matrix, λmax, CI, CR). Step 1 (criteria before alternatives) is not stated. Step 3 uses 1–5 scores without a rubric and without normalization. Step 5 covers only the C5 weight (issue 9). |
| R27 hierarchical criteria | – | – | – | n/a | Not needed with 5 flat criteria. |
| R28 verification + conditions | §2.3, L2, L5 | L6 | 15, 16 | MET | The method, procedure and pass criterion are specified per SP with a test-category list (typical/boundary/extreme/invalid). |

## 4. Issues

### CRITICAL

**1. SP1(d) is not a verifiable requirement (R2, R3, R6).**
- Where: B200 §2.1.1 target (d), Table 2 row 1, Table 3 "Kriteria Lulus"; slides 4, 8, 9, 14, 33; B300 M3.7.
- Source: the book's rule is that if no way exists to verify, it should not be a requirement (p.33), and a requirement needs a capability and a measurable condition (p.34).
- Defect: "FF-1, FF-2, dan FF-3 bekerja pada laju pengisian minimum yang menjaga inventori setiap siklus" has no number, no unit, no tolerance and no pass condition. "Minimum" is undefined: minimum with respect to what inventory band? The verification procedure (step 5) only compares J* at 7 days against J*(x*(d)), which is target (e). "Semua target terpenuhi" therefore cannot be applied to (d). Slide 9 presents the composition layer as the industrial supervisor's main request, so this is the weakest requirement on the most visible slide.
- Fix: make (d) a measurable inventory-band requirement. Proposed text for B200 §2.1.1 (d), with the numbers to be filled from model v10 or marked [ASUMSI]:
  > "(d) Laju pengisian total dari FF-1, FF-2, dan FF-3 tidak lebih dari laju kehilangan refrigeran (kebocoran, pembuangan) ditambah [X] % inventori per hari, dan indikator inventori setiap siklus (level akumulator PR, level drum LR, tekanan SR) tetap di dalam pita ±[Y] % nilai nominal selama simulasi 7 hari. [ASUMSI X, Y; laju kehilangan dari Tabel 3 langkah (5)]"
- Also add to Table 3 "Kriteria Lulus": "(d) pita inventori tidak keluar selama 7 hari; laju pengisian rata-rata dilaporkan". Mirror in Table 2, slide 9 (d) and slide 14.

### MAJOR

**2. B200 is not self-contained and does not use the book's requirements table format (R16, R17, R18).**
- Where: B200 §1.1, Table 1, Table 2, L1; slide 14.
- Source: §3.4 (pp.45–48) and §3.6 (p.54). The table has columns Marketing Req. / Engineering Req. / Justification, with the marketing requirements listed beneath. The document includes Needs, Objectives and Background.
- Defect: B200 never states the text of N1–N5 or O1–O5 (only codes in Table 1, with the text left in B100 [1]). Table 2 has no need column and no justification column. The justification (the "Alasan" prose) is separated from the target by 2–3 pages. A reviewer who holds only B200 cannot read the chain need → spec → reason. Slide 14 repeats the same table without N.
- Fix: (a) add a short §2.0 "Kebutuhan dari B100" listing N1–N5 verbatim (the same text as slide 3). (b) Extend Table 2 to `No | Kebutuhan (N) | Spesifikasi dan target | Dasar singkat (pointer ke Alasan §2.1.x / L4)`. Suggested "Dasar" cells: SP1 "0,1% = 1/20 anggaran 2% B100; L4"; SP3 "1/5 tunda pencuplikan; L3"; SP5 "2 bingkai hilang; 300 ms < periode kendali". (c) On slide 14, add the N column and a one-line Dasar column. Remove the "Posisi saat ini" column if space is short, because it is already on slide 17.

**3. Solution content in requirements is not declared as a constraint (R1, R7).**
- Where: B200 SP1(d), SP4(a), SP5 target "yang menahan setpoint valid terakhir", SP5 Alasan "Pelacakan integrator [18]", §2.1 intro "spesifikasi menyatakan apa yang dicapai, bukan komponen atau algoritma pelaksananya". Slides 9, 11, 12.
- Source: p.33 (abstractness; avoid naming implementation) and pp.34–35 (constraints may violate abstractness, but should be identified as such).
- Defect: the intro asserts abstractness, then SP1(d), SP4(a) and SP5 name the ratio controls, "daerah batas aktif" and "hold last setpoint". Because the AHP in B300 §2.2 scores concepts against criteria derived from SP5, a reader can argue that the concept K-A was written into the requirement.
- Fix: keep the content (B100 fixed SOC and the setpoint-layer scope), but declare it. Add to the "Konstrain" paragraph of B200 §2.1:
  > "Konstrain dari B100 yang menyebut cara, bukan hanya hasil: (i) produk berupa lapisan setpoint dengan self-optimizing control dan ratio control FF-1/2/3 pada P&ID System 25 (dipakai dalam SP1d dan SP4a); (ii) bila data tidak valid, produk menahan setpoint valid terakhir (SP5), sesuai struktur kendali berlapis. Selain butir ini, spesifikasi tidak menetapkan perangkat atau algoritma."
- Rewrite SP4(a) abstractly: "status operasi dan batas terdekat ke batasnya" with "daerah batas aktif" in parentheses.

**4. Traceability is broken for SP7 and SP8, and L1's completeness claim is not true as written (R4, R10).**
- Where: B200 §2.1.7 "Asal: F5, N5, SP7 dan Tabel A4 B100", §2.1.8 "Asal: N2, N5, Tabel 8 B100, masukan Monev", Table 1, L1 (rows "N5…SP6, SP7" and "Tabel 8 B100, Monev → SP8"). Slide 4 repeats the L1 row. B300 L1.
- Source: p.33 (traceable to a marketing requirement) and p.45 (the mapping must show that all marketing requirements are addressed).
- Defects:
  - L1 states "tidak ada spesifikasi tanpa kebutuhan", yet SP8 is mapped to "Tabel 8 B100; Monev: galat sensor ±5%". That is a source, not a need.
  - SP8 "Asal" lists N5, but Table 1 and L1 map N5 only to SP6 and SP7.
  - SP7 "Asal" cites its own code (a circular reference; the intended target is B100 SP7).
  - SP7 constrains the evaluation model, not the product. Its link to N5 ("konfigurasi dan hasil uji terekam dan dapat diulang") is weak.
- Fix: (a) Add a need for the SP8 row, using the existing wording: "N2 (batas proses terpenuhi) dan N3 (tenggat) pada kondisi tidak sempurna". Edit §2.1.8 "Asal" to "N2, N3; Tabel 8 B100; masukan Monev", and drop N5 or add SP8 to the N5 row. (b) Change SP7's "Asal" to "F5, N5; SP7 dan Tabel A4 B100", and add one sentence: "SP7 adalah prasyarat validitas verifikasi (model benar sebelum SP1/SP2 dinilai), bukan fungsi produk." (c) Mirror in slide 4 row 6, and in slide 14, where SP7 sits under F5.

**5. Realism is unproven in the places where B200 itself sets the strictest targets (R5, R12).**
- Where: B200 SP2 target "D × E2 … dan T27", SP8, L4 (rows SP2, SP8), §2.1 "Produksi LNG dianggap tetap"; B300 §3.2.2 "batas laju umpan diturunkan (permintaan 110%)"; slides 7, 10, 13, 17.
- Source: §3.2 p.34 (a target needs a demonstration of feasibility; otherwise tolerance and a note that it will be updated), §3.3 p.44 (consistent).
- Defects:
  - SP2 is a "syarat gugur" target of zero violations on D × E2 and T27. L4 evidence covers 23 of 33 D cases. T27 results are not reported anywhere. For the ten D cases without a valid reference optimum, nothing shows the target is achievable.
  - T27 and SP8(b) include 110% feed demand, but model capacity is about 107.8% at 9 °C. SP2 can then only be met by cutting throughput. That contradicts the assumption "Produksi LNG dianggap tetap" used to convert J into a cost per tonne, and B200 never says that throttling counts as compliance.
  - SP8(a) (E1 plus UA, ηs, actuator variations) and SP8(b) (8 h, frame loss) have no model or HIL evidence in L4. Only capacity numbers are given.
- Fix: add one sentence to SP2 and SP8 "Alasan", plus a status marker:
  > "Pada permintaan umpan di atas kapasitas model (≈107,8% pada air laut 9 °C), pemenuhan SP2 dicapai dengan menurunkan laju umpan; produksi LNG tidak lagi dianggap tetap dan kasus ini dilaporkan terpisah dari penilaian SP1."
  > "Bukti realisme untuk T27 dan 10 kasus D belum ada (L4); target SP2 pada kasus ini berstatus belum terbukti dan diperiksa di B400."
- Add an L4 row "T27: belum dijalankan" to Table L4. On slide 17 and slide 10, put "T27 dan 10 kasus D: belum terbukti" next to "23 dari 23".

**6. Numeric targets and test conditions without a source or an [ASUMSI] tag (R5, house rule).**
- Where: B200 §2.1.8 (SP8) and §2.1.4–2.1.5; slides 13, 16.
- Source: pp.34 and 45 (each requirement realistic and justified; Table 3.8 item 5).
- Defect: the numbers below carry no source and no [ASUMSI] tag, while the house rule is that every number is sourced or marked.
  - SP8: UA ±10%, ηs 0.75/0.90 (the 0.75/0.90 values are tied to scale checks in L4, but not as test conditions), actuator constants ×0.5/×2, 10% of frames lost, 1% corrupted, 8 h.
  - SP4: 5 participants, 4 of 5, at most 3 actions.
  - SP5: 0.1% of range ("ambang ukurnya", which is circular).
  - SP7: 1 kW.
- The "Alasan" of SP8 explains why the tests exist (Tabel 8 B100) but not why those magnitudes.
- Fix: in §2.1.8 target, mark the values [ASUMSI] and add: "Besaran ketidakpastian ini adalah tingkat uji tegar [ASUMSI]; nilai ±5% bias sensor dari Monev. Besaran frame hilang 10% dan rusak 1% dipilih jauh di atas kondisi serial kabel pendek agar uji batas bermakna." In §2.1.4 add "[ASUMSI: 5 peserta dan 4 dari 5 mengikuti contoh Pedoman [2]]". For SP5 replace "0,1% adalah ambang ukurnya" with a physical reason, for example "satu langkah kuantisasi keluaran 12-bit ≈ 0,024%, sehingga 0,1% masih terukur" (only if that is true for the DAC or serial resolution used; otherwise tag [ASUMSI]).

**7. Time origin of SP5 and a few ambiguous terms (R3).**
- Where: B200 §2.1.5 target and Table 7; B300 §3.2.1 "peralihan selesai ≤ 210 ms, di bawah batas 300 ms"; slides 14, 24, 33.
- Source: p.33 (single unambiguous meaning, "short complete sentences").
- Defects:
  - SP5 says backup mode is active ≤300 ms after data is invalid, and data becomes invalid at age >200 ms. B300 and slides 14, 24, 33 compare "≤210 ms after last valid frame" with "300 ms". These are two different time origins. Read literally, the SP5 limit is 500 ms after the last valid frame and the design budget is 10 ms after invalidity, not "210 vs 300".
  - Other undefined terms: "batas mutlak" (SP8b, defined only in B300 M3.4); "mode selalu terdefinisi"; "PR cair penuh" (no subcooling tolerance); "tidak ada tenggat SP3 yang terlewat" at 10% frame loss (SP3 measures from the last valid frame, so state that).
- Fix: replace SP5 target with a single origin: "Mode cadangan aktif paling lambat 300 ms setelah bingkai valid terakhir (data dinyatakan tidak valid pada 200 ms; pengalihan ≤ 100 ms sesudahnya)". Then B300 §3.2.1 becomes "≤ 210 ms setelah bingkai valid terakhir, di bawah 300 ms", and the slide 14 cell is consistent without edits to numbers. (If the team prefers the current reading, state instead "300 ms setelah data dinyatakan tidak valid, rancangan ≤ 10 ms". Either is acceptable. They must not be mixed.) Add the missing definitions as a one-line glossary in §2.1.

**8. Concept generation is not documented (R23, R24).**
- Where: B300 §2.1–2.2 (K-A, K-B, K-C appear as given), §3.2.4 Table 4; slides 18, 19, 28, 29.
- Source: §4.2 pp.62–65 (external search, internal search, systematic exploration by sub-functions via concept table or concept fan) and §4.3 p.70 ("take it as a challenge to identify as many concepts as possible", and examine concepts for sub-functions and components).
- Defect: three architectures share one level-0 diagram, but how they were found is not stated. The three concepts differ mainly in where the base layer and the setpoint layer run. Alternatives on the other axes (the setpoint algorithm, the data link, the display) appear only inside Table 4 and are not a documented concept table. The B100 stage compared SOC with RTO and others, but B300 does not cite that. A supervisor can ask "adakah konsep yang dibuang sebelum K-A/B/C?".
- Fix: add 3–4 sentences and one small concept table to B300 §2.1 (data already in Table 4):
  > "Konsep dihasilkan dengan menguraikan fungsi menjadi sub-fungsi (lokasi lapisan dasar, lokasi lapisan setpoint, tautan data, tampilan) dan menyusun tabel konsep. Konsep yang tidak layak dibuang pada penyaringan awal: pengendali pada laptop tanpa perangkat keras terpisah (SP3–SP5 tidak dapat diukur dari luar), dan PLC komersial (melampaui kas Rp1,5 juta). Tiga konsep tersisa diperbandingkan dengan kriteria yang sama."
- Add a "Tabel konsep" (rows: lokasi lapisan dasar, lokasi lapisan setpoint, tautan data, tampilan; the columns are the options already in §3.2.4 Table 4). Show the table on slide 18, or move K-B and K-C to the notes. Only state facts that are true; the screened-out concepts above are my suggestion and the team must confirm which ones were actually considered.

**9. AHP execution does not follow the book's steps 1, 3 and 5, and slide 19 hides the weighting judgements (R24, R26).**
- Where: B300 §2.2.1–2.2.2, Table 1, L2; slide 19 (the matrix is only in B300 L2, not on any slide).
- Source: App. B pp.231–234; §4.2 pp.65–69 (warning that numeric scores can be "geared to select a preconceived notion").
- Defects:
  - Step 1: no statement that the criteria were fixed before the alternatives. C1 and C2 (timing, failure isolation) are weighted highest and favour the architecture that was already chosen in B100 and uses team-owned hardware. C4 "biaya dan waktu" is also decided by who owns the hardware. K-A cannot lose on C1/C2/C4 by construction.
  - Step 2: the pairwise matrix is consistent (CR 0.003), but there is no reason given for any individual judgement (why C1 = C2 and 2× C3; why C5 = 1/3 of C1). With CR 0.003 and two identical rows, the matrix is highly regular, which a reviewer may read as hand-made.
  - Step 3: ratings are integer 1–5 with no rubric and are not normalized per criterion. The book normalizes (or uses a stated 1/5/9 rubric). Table 1 weights are rounded to 0.30/0.30/0.16/0.16/0.09 (sum 1.01) while the totals use the exact weights. K-A C2 = 5 versus K-C C2 = 4 with the same stated reason ("lapisan dasar terpisah") is not explained.
  - Step 5: sensitivity is shown only for C5 (K-C wins at C5 ≥ 0.61; my recomputation with proportional re-scaling of the other weights gives 0.60). There is no sensitivity on C1, C2, C4, which decide the result.
- Fix: add to B300 §2.2.1:
  > "Kriteria C1–C5 ditetapkan dari B200 sebelum konsep dinilai. Skor 1–5 memakai rubrik: 1 = tidak memenuhi, 3 = memenuhi sebagian atau perlu perangkat tambahan, 5 = memenuhi penuh tanpa perangkat tambahan; setiap skor beralasan di Tabel 1."
  > "Uji kepekaan: K-A tetap unggul bila bobot C1 dan C2 diturunkan bersama menjadi [0,15 masing-masing] dan bila skor C4 K-A diturunkan menjadi 3 (total [x,xx] versus [y,yy])."
- Compute the bracketed values before inserting. Put one line per pairwise judgement in L2 (for example "C1 vs C3 = 2: SP3/SP5 adalah syarat gugur, SP6/SP8 bukan"). Add a slide, or a compact box on slide 19, showing the pairwise matrix and the C1/C2 sensitivity. Show 2-decimal weights consistently, or a note that totals use the unrounded weights.

**10. The specification set is not checked as a set; SP8 overlaps SP2/SP3/SP5 (R10–R12, R15, R19).**
- Where: B200 §2 intro and §2.1 (the 5 properties are checked per requirement only); Table 1; slide 4 ("Setiap spesifikasi ditulis agar … [6]–[8]").
- Source: §3.3 pp.44–45 and Table 3.8 p.54 (normalized, complete, consistent, bounded, modifiable, validated).
- Defect: the properties of the set are not mentioned. SP8(a) repeats SP2 under perturbation. SP8(b) repeats SP3 and SP5. SP8(c) overlaps the data-validity rule in SP5. The book asks for minimal overlap and, for completeness, the standards and environmental categories (item 8 below).
- Fix: add a short paragraph at the end of §2 (for the slides, one line on slide 4):
  > "Himpunan SP1–SP8 diperiksa: tidak ada kebutuhan tanpa spesifikasi (L1); SP8 tidak menambah fungsi baru, melainkan menguji SP2, SP3, dan SP5 pada kondisi tidak sempurna; SP7 adalah prasyarat validitas; batas atas ditetapkan sebesar yang perlu (bagian Alasan); revisi dilacak pada Catatan Sejarah Perbaikan."

### MINOR

**11. Citation of the properties and chapters (R5, R26).** B200 §2.1 cites [4]–[6] for "dapat ditelusuri, tidak ambigu, terukur, abstrak, dan realistis". The fifth property (realism) is the book's addition and is not in IEEE 1233 (p.34). Cite it as "[5] (realisme)" and the other four as "[5], [6]". B300 §2.2 cites only Saaty [7] for AHP. Add "[5], Bab 4 dan Lampiran B" as the course method, and Bab 4 for concept evaluation. I could not verify the chapter claims "Bab 7" (B200 L2 test categories) and "Bab 5–7 dan 10" (B300), because those chapters are outside this scope.

**12. Needs carry no relative importance (R21).** The book's Step 4 (p.21) gives pairwise weights for the needs. B100 uses Kano categories (N2 and N3 are must-have), and B200 and B300 use only that. State once in B200 §1.2: "N2 dan N3 adalah syarat gugur (kategori Kano dasar); bobot relatif N1, N4, N5 tidak dipakai di B200." Also N1 ("biaya operasi") and N2 ("fasa") are phrased in engineering terms, whereas the book's marketing requirements are in the customer's language without numbers (p.21). This is acceptable, but note it.

**13. No tradeoff matrix or benchmark table (R20).** There is a real tradeoff to show: back-off versus economic loss (E1/E2, 0.4 K versus 0.8 K T_LNG sensor, L4) and base-layer speed versus safety. A 5×5 matrix is optional. At minimum, add a "benchmark" row set to L4, which is already largely there (127 MW Hammerfest, Jensen–Skogestad, COP 1.342). Label it "pembanding".

**14. No statement on standards (R8, R11).** Add one sentence to §2.1 "Konstrain": "Standar yang berlaku: IEC 60034-1 (rating motor, SP2); IEC 60751 kelas elemen suhu (anggaran galat, B300); tidak ada standar keselamatan produk karena produk adalah prototipe laboratorium di luar proteksi kilang." State the last clause only if the team agrees it is true.

**15. SP4 sample statistics.** 4 of 5 passing implies a very wide confidence interval, while SP3 and SP5 use explicit reliability bounds. Say in §2.1.4: "uji kemudahan bersifat indikatif (n = 5), bukan klaim statistik [ASUMSI]". Slides 11 and 15 should show the same wording.

**16. SP2 minimum approach 2 K comes from a small-scale plant [14]** (Nguyen et al., ECOS 2017). The source is for a small liquefaction plant, not a main cryogenic heat exchanger of a 4–5 Mtpa mixed-fluid cascade. Say "[ASUMSI: nilai dari pabrik skala kecil]" or cite a better source. The supervisor may ask.

**17. SP7 margin and wording.** The Jensen–Skogestad check gives −0.92% against a ±1% limit. The margin is 0.08 percentage points. Say this plainly on slide 13 ("lolos dengan margin tipis; basis SRK pada pembanding, Peng–Robinson pada model"). The word "Keterujian" (C3, Table 1 and slide 19) is unusual; "Kemampuan diuji" is clearer.

**18. Slide 18 (levels) lacks K-B and K-C figures and slide 19 omits the AHP sources for ratings.** Add a one-line thumbnail for K-B and K-C, or put them in the notes. Slide 19 should cite [29] and the Ford appendix next to the weights.

## 5. Do not change

- The 5-property statement plus the capability/condition form in each SP target (number, unit, condition, test case). It matches pp.33–34 well.
- The verification block per SP (Tables 3–10): measuring instrument, procedure, pass criterion, and the 0.05^(1/n) reliability bound. It exceeds the book's expectation and the numbers recompute.
- The "Alasan" paragraphs that tie each target to a budget (0.1% = 1/20 of 2%, 0.2% = 1/10, 100 ms = 1/5 of the sampling delay, 30 s < τ/4). They are the book's "justification" column in prose form and are correct. Keep them. Just add the short pointer column of issue 2.
- L4 as a realism table, with the model-generated numbers and the open items (10 D cases, MWe reading). This is exactly what R5 asks for. Add only T27 (issue 5).
- Revision history and the 001→002 change note (R14).
- The traceability matrix B100→B200→B300→B500 (L1 and slide 4). Fix only the SP7/SP8 rows (issue 4).
- AHP arithmetic: weights, CI/CR and weighted totals all recompute. The idea of a sensitivity statement and a stated threshold (C5) is good practice (R26 step 5). Extend, do not replace.
- Design decisions kept in B300 §3.2.4 (Table 4) rather than in B200. This keeps B200 abstract (R1). Do not move SIMC, UART or ESP32 into B200.

## 6. Questions a supervisor could ask (from the slides), given this source

| # | Question | Where answered |
|---|---|---|
| 1 | "Berapa 'laju pengisian minimum' pada SP1(d)? Bagaimana Anda tahu lulus?" | Not answered: slide 9 (d), B200 Table 3 (issue 1). |
| 2 | "Apa teks kebutuhan N2? Kenapa ada 'fasa' di kebutuhan?" | Slide 3 answers. B200 does not (issue 2). |
| 3 | "SP4(a) menyebut daerah batas aktif. Bukankah itu sudah memilih solusi SOC?" | Partly: slide 5 and B100, but not stated as a constraint (issue 3). |
| 4 | "Bagaimana SP8 menelusur ke kebutuhan? L1 bilang tidak ada spesifikasi tanpa kebutuhan." | Not answered (issue 4). |
| 5 | "Bagaimana nol pelanggaran SP2 pada T27 dengan umpan 110% bila kapasitas hanya 107,8%? Apakah produksi tetap?" | Slide 13 says the 110% exceeds capacity "sengaja". Slide 10 and B200 do not say how SP2 is met (issue 5). |
| 6 | "Apakah T27 dan 10 kasus D sudah dijalankan?" | Slides 7 and 17: ten D cases are open. T27 is silent (issue 5). |
| 7 | "Apa dasar 10% bingkai hilang, UA ±10%, aktuator 0,5×/2×?" | Not answered (issue 6). |
| 8 | "SP5 300 ms dihitung dari mana? Slide 24 bilang 210 ms." | Partly (issue 7). |
| 9 | "Apa saja konsep lain yang dipertimbangkan selain K-A/K-B/K-C? Bagaimana mereka dihasilkan?" | Not answered (issue 8). |
| 10 | "Kenapa bobot C1 sama dengan C2 dan dua kali C3? Bagaimana bila bobot C1/C2 diturunkan?" | Matrix is in B300 L2 only. Slide 19 shows λmax and CR, with sensitivity only for C5 (issue 9). |
| 11 | "Bagaimana skor 1–5 ditentukan? Siapa menilai?" | Slide 19 gives one-line reasons, no rubric (issue 9). |
| 12 | "Kenapa 5 peserta dan 4 dari 5 untuk SP4?" | Slide 11: "ukur sebagai waktu, jumlah aksi, keberhasilan [5]". The numbers are not justified (issue 15). |
| 13 | "Apakah SP7 persyaratan produk atau model?" | Slide 13 says "model benar dulu": answers in spirit, not as traceability (issue 4). |
| 14 | "Selisih suhu minimum 2 K dari mana?" | Slide 10 cites [23] (small-scale plant) (issue 16). |
| 15 | "Seberapa kuat bukti SP7 Jensen–Skogestad −0,92% terhadap batas ±1%?" | Slides 13, 17, 33 report it. The thin margin is not discussed (issue 17). |
