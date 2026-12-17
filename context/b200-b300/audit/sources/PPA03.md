# Audit PPA03: EL4090 EdUnex PPA03a Solution Determination + PPA03b AHP Appendix

## 1. Header

- Sources read in full: `ppa-03a_solutiondetermination.pdf` (28 pages; read through the page-by-page transcription `3a.md` plus the PDF text layer, including the tables of pp. 6-7, 14, 15-16, 19, 21, 24), and `ppa-03b_ahpappendix.pdf` (8 pages, textbook Appendix B, pp. 231-238 of the book; read as text, tables B.1-B.7).
- `3a.md` is a transcription of the 28 slides, not a spoken lecture. There is no separate lecture audio text for 3a. Nothing in the assigned scope was unreadable. I did not view the PDF page images myself (the transcription describes the figures); I could not see the circles on Table 4.1 (p.21).
- Deliverables read in full: B200.txt, B300.txt (§2, Tabel 1, Lampiran L2, references), slides.md (all 37 slides; AHP is slide 19, concepts slide 18).
- **Important framing**: the course AHP is a *simple weighted decision matrix* (slides p.26-27, appendix B). The course does NOT require λmax, CI, RI or CR. It uses the **geometric mean of rows** for weights, **normalised ratings per criterion (sum = 1)**, pairwise comparison or a rubric for ratings, and a final "review the decision". B300 uses the stricter Saaty eigenvector/CR route, which is acceptable and goes beyond the course. The rubric scale in the appendix is 1/5/9 (does not meet / partly / fully); B300 uses 1-5.

## Recomputation of the AHP numbers (B300 L2, Tabel 1, slide 19)

I rebuilt the 5×5 matrix of Tabel L2 (rows C1,C2 = 1 1 2 2 3; C3,C4 = ½ ½ 1 1 2; C5 = ⅓ ⅓ ½ ½ 1) and ran it in numpy.

| Item | B300 / slide | Recomputed | Verdict |
|---|---|---|---|
| Priority vector (eigenvector) | 0,298 / 0,298 / 0,158 / 0,158 / 0,089 | 0,2978 / 0,2978 / 0,1578 / 0,1578 / 0,0888 | Match (3 d.p.) |
| Priority vector (geometric mean, the course method) | not stated | 0,2979 / 0,2979 / 0,1578 / 0,1578 / 0,0885 | Same to 3 d.p.; C5 0,089 either way |
| λmaks | 5,013 | 5,0133 | Match |
| CI = (λ−n)/(n−1) | 0,003 | 0,00332 | Match |
| RI (Saaty, n=5) | 1,12 | 1,12 is the standard Saaty value | Match |
| CR = CI/RI | 0,003 (< 0,10) | 0,00296 | Match |
| Weights sum | not stated | listed rounded weights sum to 1,001 | OK |
| Total K-A / K-B / K-C with exact weights | 4,60 / 2,61 / 3,32 | 4,596 / 2,613 / 3,318 | Match |
| Total with the weights printed in Tabel 1 (0,30; 0,30; 0,16; 0,16; 0,09) | 4,60 / 2,61 / 3,32 | **4,64 / 2,64 / 3,35** | **Mismatch for a reader who recomputes from the table** (see M2) |
| Sensitivity: weight of C5 at which K-C overtakes K-A (other weights rescaled proportionally) | "≥ 0,61", "sekitar 0,61", "hampir tujuh kali" | analytic crossover x = 0,60 exactly (K-A = K-C = 4,26 pada x = 0,60); 0,61/0,089 = 6,85 | Slightly off (0,60 not 0,61); and the redistribution rule is not stated |
| Ratings normalised per criterion as the appendix requires (each row / row sum) | not done (raw 1-5) | totals 0,436 / 0,251 / 0,312 | Ranking K-A > K-C > K-B unchanged |

No numerical error in weights, λmaks, CI or CR. Ranking is robust: ±1 on any single K-A score changes K-A by 0,09-0,30 and never reaches K-C (3,32); equal weights give 4,4 / 2,6 / 3,4.

## 2. Requirements from the source

REQUIRED = the source says the element must be there; RECOMMENDED = good practice in the source.

| # | Requirement (source page) | Level |
|---|---|---|
| R1 | Solution characteristics = a requirements specification describing the final solution before it exists; each must be Abstract, Verifiable, Unambiguous, Traceable, Realistic (3a p.5) | REQUIRED |
| R2 | Abstract: say what, not how; do not name a technology (3a p.5, 7). A requirement that fixes a technology is a *constraint* and must be recognised as such (3a p.9) | REQUIRED |
| R3 | Traceable: every engineering requirement maps to a specific user/marketing need; example table with columns Marketing Req. / Characteristic / Justification (3a p.5, 13-14) | REQUIRED |
| R4 | Realistic: justify targets by research, modelling, prototype or benchmarking; if feasibility is uncertain, state tolerance (3a p.8) | REQUIRED |
| R5 | Cover categories of characteristics: performance, functionality, economic, energy, environmental, health and safety, manufacturability, operational, political/regulatory, reliability, availability, social, usability (3a p.11-12) | RECOMMENDED |
| R6 | Name applicable standards (safety/testing, communication, documentation, design/languages) (3a p.10) | RECOMMENDED |
| R7 | Analyse trade-offs between characteristics with an engineering-marketing trade-off matrix; integrate in House of Quality with targets row (3a p.15-16) | RECOMMENDED |
| R8 | Develop solutions with a questioning attitude, suspended judgment, creativity (3a p.18); use the SCAMPER-type prompts Substitute/Combine/Adapt/Modify/Put to other use/Eliminate/Rearrange (3a p.19) | RECOMMENDED |
| R9 | Concept generation starts from external search: literature, patents, benchmarking of market products, expert interviews; then brainstorming with five rules (3a p.20) | REQUIRED ("teams should search externally") |
| R10 | Concept table (morphological chart): subsystem options in columns, a concept = one choice per column (3a p.21, Table 4.1) | RECOMMENDED |
| R11 | Evaluate generated solutions with engineering judgment driven by customer needs and technical factors; do not treat numeric scores as infallible (3a p.23) | REQUIRED |
| R12 | Strengths and weaknesses analysis per alternative (3a p.24) | RECOMMENDED |
| R13 | AHP preconditions: a decision, criteria, competing alternatives; decision matrix with criteria m, weights ω, ratings α_ij, score S_j = Σ ω_i α_ij (3a p.26; 3b B.1, Eq. B.1) | REQUIRED |
| R14 | Step 1: determine criteria, ideally **before** identifying alternatives, to avoid choosing criteria biased toward one alternative (3b p.232, p.237) | REQUIRED/RECOMMENDED (the book says "ideally") |
| R15 | Step 2: weights by pairwise comparison with the scale 1/3/5/7/9, reciprocal matrix x_ij = 1/x_ji, diagonal 1; weights from row geometric means, normalised to sum 1 (3b p.232-233) | REQUIRED (method), alternatives (ranking, rubric 1/5/9) allowed (p.237) |
| R16 | Note and address inconsistency of judgments (3b p.233) | RECOMMENDED (λmax/CI/CR are not in the source) |
| R17 | Step 3: rate each alternative per criterion; use quantitative data and a proper metric where possible (e.g. min/cost for minimise criteria); otherwise pairwise comparison of alternatives or a rubric (1 = does not meet, 5 = partly, 9 = completely) (3b p.234, 238) | REQUIRED |
| R18 | Ratings must be **normalised so that they sum to 1 per criterion**, otherwise bias is introduced (3b p.234, 238) | REQUIRED |
| R19 | Step 4: compute weighted scores; scores sum to 1 (3b p.235) | REQUIRED |
| R20 | Hierarchical criteria: weight at each level, sub-criteria rated then rolled up (3b B.2) | RECOMMENDED (only if sub-criteria exist) |
| R21 | Step 5: review the decision against engineering judgment; vary weights and ratings (scenarios) and see what drives the result, revisit subjective ratings, state when scores are close (3b p.235, 237; 3a p.27) | REQUIRED |
| R22 | Source citation: the course text is Ford & Coulston, Design for ECE, Appendix B (AHP); original is Saaty (3b p.238) | RECOMMENDED |

## 3. Compliance matrix

| R | B200 | B300 | Slides | Status | Evidence |
|---|---|---|---|---|---|
| R1 | §2 intro line 223 ("dapat ditelusuri, tidak ambigu, terukur, abstrak, realistis") | – | s.14 | MET | SP1-SP8 table has number targets; the statement of the five properties is present |
| R2 | SP table; constraints at line 253 "Konstrain B100" | – | s.14 | PARTLY | SP2 names "daya poros motor ≤ 65/32/65 MW" (plant data, fine); but B100 constraints (2 people, 32 weeks, Rp1,5 jt) are stated as constraints, good. Concept names specific tech (Jetson, ESP32, Modbus TCP) only in B300, correct place |
| R3 | each SP has "Asal: F, N, O, P" (lines 279, 306, 328, 339, 352, 364, 376, 388) | Tabel 2 maps SP to modules | s.4 "jejak" | MET | traceability via Asal is explicit and strong; format differs from the course 3-column table but content is equivalent |
| R4 | L4 "Bukti realisme" + L4 tabel | – | s.17 | MET | model v10 results per SP, scale check 139,5 vs 127 MW |
| R5 | SP cover performance, process safety, timing, usability, backup, logging, model consistency, robustness | – | s.14 | PARTLY | no explicit economic (cost), regulatory or standards line as a characteristic; cost is only a B100 constraint |
| R6 | IEC 60034-1 (motor rating) only | IEC 61131-3 in K-C only | – | PARTLY | no statement which standards apply to the product (communication, documentation); minor |
| R7 | none | none | none | MISSING | no engineering-marketing trade-off matrix or HOQ (RECOMMENDED only) |
| R8 | – | – | – | MISSING | no record of how K-A/K-B/K-C were generated |
| R9 | – | §2.1 cites Skogestad [6] for layered structure only | s.18 notes (Skogestad) | MISSING | no literature/benchmark/expert search for the three concepts; no industrial reference practice for K-C |
| R10 | – | no concept table | – | MISSING | the three concepts differ in one dimension (where the base layer runs and how the model is linked); other subsystem choices (hardware, link, algorithm) are not tabulated as options |
| R11 | – | §2.2.2 prose | s.19 notes | PARTLY | judgement is discussed; scores 1-5 are team judgments with no label |
| R12 | – | §2.2.2 text, Tabel 1 "Alasan skor" | s.19 | PARTLY | reasons given per cell, but not per concept as strengths/weaknesses and some cells lack reasons (see M3) |
| R13 | – | §2.2.1, Tabel 1 | s.19 | MET | criteria, weights, ratings, S_j all present |
| R14 | – | §2.2.1 "Kriteria diturunkan dari B200" | s.19 | PARTLY | criteria are derived from B200 SP (good) but C2 is almost the definition of K-A; B300 does not say criteria were fixed before the concepts (see M4) |
| R15 | – | L2: Saaty scale, reciprocal matrix, weights | s.19 only cites result | PARTLY | method valid and recomputes; but no rationale per judgment (C1:C3 = 2 etc.) and the matrix is not on the slide |
| R16 | – | L2: λmaks, CI, RI, CR | s.19 λ_maks, CR | MET (exceeds course) | recomputed OK |
| R17 | – | Tabel 1 raw 1-5 with a reason | s.19 | PARTLY | 1-5 scale differs from the course rubric 1/5/9 (acceptable if the scale is defined); the scale definition (what 1, 3, 5 mean) is not written anywhere |
| R18 | – | not normalised | – | CONFLICT | course says ratings per criterion must sum to 1; B300 totals are on a 1-5 scale (ranking unaffected, see section 1) |
| R19 | – | 4,60 / 2,61 / 3,32 | s.19 | MET numerically with exact weights | not reproducible from the rounded weights printed (M2) |
| R20 | – | – | – | n/a | no sub-criteria used; fine |
| R21 | – | §2.2.2 one sensitivity statement | s.19 notes | PARTLY | only C5 weight is varied; redistribution rule not stated; 0,61 vs analytic 0,60; no rating sensitivity; no statement of what would change the decision other than C5 |
| R22 | – | cites Saaty [7] only | s.19 cites [29] Saaty | PARTLY | the course source (Ford & Coulston Appendix B) is not cited for AHP; [5]/[7] cite "Bab 5–7, 10" which do not include Appendix B |

## 4. Issues

### CRITICAL
None. The AHP numbers (weights, λmaks, CI, CR, totals) are correct and the ranking is robust.

### MAJOR

**M1. Slide 19 cannot be defended from its own text: the pairwise matrix and the rating scale are absent.**
Slide 19 gives λ_maks and CR but says "matriksnya di B300 L2". Supervisors question from the slide; they cannot see the judgments that produce 0,298/0,298/0,158/0,158/0,089, nor what a score of 1, 3 or 5 means. Source: 3b p.232-233 (the comparison matrix is the core of Step 2), 3b p.234 (rubric definition).
Fix: add a compact 5×5 matrix on slide 19 or a new appendix slide (Lampiran) and one line defining the scale. Suggested line: "Skala skor 1–5: 1 = tidak memenuhi kriteria, 3 = memenuhi sebagian, 5 = memenuhi penuh. Skor adalah penilaian tim [ASUMSI], alasannya pada kolom kanan."

**M2. Totals do not reproduce from the weights printed in Tabel 1 / slide 19.**
The table prints weights 0,30/0,30/0,16/0,16/0,09 (sum 1,01). Recomputing with them gives 4,64 / 2,64 / 3,35, not 4,60 / 2,61 / 3,32 (which need the three-digit weights of §2.2.1 and L2). A reviewer with a calculator will see a mismatch. B300 §2.2.1 gives 0,298 and Tabel 1 gives 0,30 for the same weight.
Fix: print the weights with three decimals in Tabel 1 and slide 19 (0,298; 0,298; 0,158; 0,158; 0,089) and add the note "Total dihitung dari bobot tiga desimal." Alternatively round the totals consistently after recomputing.

**M3. Several scores have no reason, or reasons that do not explain the difference.**
- C2: K-A = 5 and K-C = 4, but the same reason is given for both ("lapisan dasar terpisah"). Why does K-C lose one point?
- C1: K-B = K-C = 3 although the reasons differ (10 Hz base-layer load vs Linux jitter/TCP); no number given for either, while K-A has "2,2 ms".
- C3: K-B = 3 with no reason; C4: K-B = 3 and K-A = 4 with no reason (K-B also uses team-owned microcontroller hardware, so why costlier than K-A or K-C?); C4 K-C = 2 is justified by "komputer papan tambahan" but no price is given while B100 has a cash limit (Rp1,5 jt).
- C5: K-A 4 vs K-B 2 with no reason for K-B.
Source: 3b p.234 and p.238 (use quantitative data and a metric where available; otherwise justify the qualitative rating); 3a p.23 (do not treat scores as infallible).
Fix: for each cell give a number or a short checkable fact. Example for C2 K-C: "K-C 4: lapisan dasar terpisah, tetapi tautan Modbus TCP dan Linux menambah satu mode kegagalan (SBC hang) di jalur setpoint [ASUMSI]". For C4: add the estimated extra cost of the SBC (Rp … [ASUMSI]) from the cost section, and give K-B a reason.

**M4. Criteria are not shown to be independent of the preferred concept, and the concept set is thin.**
C2 "kegagalan pengendali tidak menghilangkan lapisan dasar" describes exactly what K-A's architecture provides and what K-B lacks by construction; C1 and C2 together carry 0,596 of the weight. The appendix warns that criteria must not be chosen to support a pre-conceived decision (3b p.232, p.237). B300 does not state that criteria were fixed before concepts. Further, K-A/K-B/K-C vary a single dimension; the course expects external search (literature, benchmarking, experts) and a concept table (3a p.20-21), and does not allow dismissing ideas early (3a p.18). The record of how the three concepts arose is missing, and K-B looks like a straw man (it fails C2 by definition).
Fix (B300 §2.1/2.2.1): add 2-3 sentences, e.g. "Kriteria C1–C5 ditetapkan dari B200 sebelum konsep dibandingkan. Konsep disusun dari tabel konsep dua dimensi: letak lapisan dasar (di model / di mikrokontroler yang sama / di PLC lunak) × penghubung ke model (UART / Modbus TCP) [ASUMSI]; konsep lain (mis. algoritma di laptop, atau semua di Jetson) gugur pada N2 atau N3 karena …" and add a small concept table (new Tabel) or a line stating which benchmark/industry practice K-C reflects. If no external search was made, say so rather than imply it.

**M5. Ratings are not normalised and the 1-5 scale differs from the course, without saying so.**
The course requires ratings per criterion to be normalised to sum 1 (3b p.234, 238) and offers rubric 1/5/9. B300 uses raw 1-5. The ranking is unchanged after normalisation (0,436 / 0,251 / 0,312), so this is not a result error, but a supervisor who knows the course method can ask. Fix: add one sentence in §2.2.1: "Skor 1–5 dipakai langsung sebagai peringkat; dinormalkan per kriteria urutan peringkat tidak berubah (K-A 0,44; K-C 0,31; K-B 0,25)." (numbers from my recomputation).

### MINOR

**m1. Sensitivity figure and method.** "K-C baru unggul bila bobot C5 ≥ 0,61" (B300 §2.2.2, s.19 table and notes). With the other four weights rescaled proportionally the crossover is exactly 0,60 (K-A and K-C both 4,26); 0,61 is the first value *above* it. The notes say "sekitar 0,61", "hampir tujuh kali" (0,61/0,089 = 6,85, fine). State the rule: "bobot lain diskalakan proporsional" and say "sekitar 0,60 (6,8 kali bobot AHP)". Also add that K-B never wins under any weight set tried, and one rating sensitivity (e.g. K-A's lowest score −1 still gives ≥ 4,3 vs K-C 3,32).

**m2. L2 gives no rationale for any pairwise judgment.** C1 and C2 have identical rows and C3/C4 identical rows; that is allowed but invites "why are they equal?". Add one line per row, e.g. "C1 = C2: dua syarat gugur B100 (N2, N3) sama penting; C3 = C4: …". The Saaty scale reading ("1 = sama penting … 9 = mutlak") should be printed once.

**m3. Citation of the AHP method.** B300 [7] and slide 19 [29] cite Saaty 2008 only. The course material is Ford & Coulston Appendix B (decision matrix, geometric mean, normalised ratings). Slide 18's [7] cites Ford & Coulston "Bab 3, 5–7, 10" and B300 [5] "Bab 5–7 dan 10", neither listing Appendix B, though the 2-level DFD guidance comes from other chapters. Add "Lampiran B" to the Ford & Coulston citation and cite it next to Saaty on slide 19. Also note that the reference numbers differ between B300 (Ford = [5], Saaty = [7]) and the slides (Ford = [7], Saaty = [29]); fine if intentional, but check that slide 19's "[29]" is the one printed in the slide reference list (it is, slide 37).

**m4. Review step (Step 5).** §2.2.2 does not say the result was reviewed against the original problem. Add: "Hasil dikaji terhadap N2 dan N3: K-A satu-satunya yang menjaga lapisan dasar tetap berjalan bila pengendali gagal, sesuai SP5."

**m5. No trade-off matrix or HOQ, and no statement of applicable standards or economic characteristic in B200 (R5-R7).** These are RECOMMENDED only. If time is short, add one sentence to B200 §2 on which characteristic trade-offs were considered (e.g. SP1 loss vs SP2 margin: the back-off cost in B300 L5-type table already shows this) and list standards used (IEC 61131-3, IEC 60034-1, CRC-16/CCITT, UART).

## 5. Do not change

- Weights, λmaks = 5,013, CI = 0,003, RI = 1,12, CR = 0,003 and the totals 4,60 / 2,61 / 3,32: all recompute correctly (section 1).
- The traceability scheme "Asal: F, N, O, P" in B200 plus Tabel 2 in B300 (SP to module): it meets the "traceable" property better than the course example.
- B200 L4 and slide 17 (realism evidence from the model, with the 127 MW benchmark and [ASUMSI] on η_s): satisfies 3a p.8.
- CR threshold < 0,10 and use of the Saaty route: exceeds the course requirement; do not drop it.
- Criteria linked to B200 SP (C1 to SP3/SP5 etc.) and the speaker note linking C1/C2 to N2/N3.
- The statement that K-C wins only for an implausible C5 weight: the idea is right; only correct the number and state the rule (m1).

## 6. Questions a supervisor could ask, given slide 19 and the course source

1. "Why are C1 and C2 equal and each twice C3?" Slide: no (matrix not shown). B300 L2: shows numbers but no reasons. Fix M1, m2.
2. "Who decided the 1-5 scores? Are they measured?" Slide: partly (only K-A 2,2 ms is a number). Not answered for the other cells. Fix M3.
3. "Weights 0,30 × 5 + … gives 4,64, not 4,60." Slide: not answered. Fix M2.
4. "Did you choose the criteria after you knew K-A was your design? C2 is exactly K-A's feature." Slide notes say criteria come from B200 syarat gugur, partly defending it; B300 does not say criteria came first. Fix M4.
5. "Where did K-B and K-C come from? Did you consider other concepts (e.g. everything on the Jetson, or a PLC)?" Not answered anywhere. Fix M4.
6. "What if K-A's C5 score is 2, or K-C's C2 is 5?" Not answered (only weight sensitivity). Short answer from my recomputation: K-A stays ≥ 4,3 vs K-C ≤ 3,6. Add under m1.
7. "Why is the C4 cost score of K-C lower: how much more does the single-board computer cost and does it exceed the Rp1,5 jt cash limit?" §2.2.2 says "melampaui sisa kas" but gives no figure; slide does not either. Add the figure from the cost section.
8. "Is AHP overkill for three alternatives, and why did you not normalise the ratings as the course shows?" Answer in M5.
9. "Which standards/benchmarks support the realism of SP3 100 ms and SP5 300 ms?" Slide 17 covers realism of SP1, SP2, SP7, SP8 only (SP3-SP6 not on that slide); B200 L4 not checked beyond the table titles. Say so if asked; answer from B300 §3 timing budget (2,2 ms).
