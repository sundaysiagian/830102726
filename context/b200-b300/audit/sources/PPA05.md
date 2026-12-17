# Audit PPA05: EL4090 W5 "Engineering Specification & Verification" (EdUnex deck, Mar-26) against B200-002, B300-001 and the 37 slides

## 1. Header

**Source.** `/home/claude/830102726/course/ppa/ppa-05_engspecsnverif.pdf` (23 pages, all read via pdftotext; the page numbers below are the deck's footer numbers, p.1 to p.23). Lecture file `.../Markdown transcription/5.md`, all read. **Note:** 5.md is a slide-by-slide transcription of the same 23-page deck, not a spoken lecture. It adds no lecturer remarks beyond the slides (the IEEE 1233 diagram on p.13 is the only extra). Anything "the lecturer said" cannot be audited from it.

**Also read for context.** The ITB template `course/templates/B200-2026.docx` and the team digest `course/notes/06_PPA05_eng_specs_verif.md`. The deck says (digest §3) that the template is the authority on exact section names and the verification table, so some requirements below come from the template, not PPA05. They are marked "(template)".

**Deliverables read.** B200-002 in full (text of all 14 pages; pages 9 and 10 rendered; the "0,05^(1/n)" superscript in §2.3 checked in the PDF), B300 only as needed for traceability (B300 was not audited line by line here), slides.md in full (37 slides; slides 3 to 17 checked closely). B100 rev. 2 and the Monev slides were not re-read. B100 references (Tabel A3, A4, 5, 8) are taken from how B200 quotes them.

**Could not check.** Whether B100 Tabel 8 and Pedoman 3.3.8 say what B200 attributes to them. Whether B300 §3.2 really gives 2.2 ms and 210 ms (slide 14 cites it). Any unspoken lecturer requirement.

**Verdict in one line.** B200-002 is strong against PPA05: every spec is numeric, has a justification, a verification table and a trace row, and L4 supplies realism evidence. There are no CRITICAL issues. The MAJOR gaps are: SP1(d) and SP1(e) do not meet the measurable-spec rule, the scope "every D case" is claimed while only 23 of 33 can be verified, some WHAT/HOW leakage, a faulty SP5 rationale, and a spec/verification mismatch in SP8.

## 2. Requirements from the source

REQUIRED = the deck states it as a rule or in the final checklist (p.22). RECOMMENDED = shown as example or advice.

| # | Req | Deck page | Level |
|---|---|---|---|
| R1 | A specification is a measurable description of performance: it has a numerical value (and unit and condition, as in the examples "@ 1 m", "at 25 °C") | p.8, p.12, p.14–15 | REQUIRED |
| R2 | Verifiable: can be tested or proven | p.8 | REQUIRED |
| R3 | Non-ambiguous: only one interpretation | p.8, p.22 | REQUIRED |
| R4 | Traceable: it is clear why the spec exists | p.8, p.17–18 (Justification column) | REQUIRED |
| R5 | Realistic: achievable within the constraints | p.8, p.22 | REQUIRED |
| R6 | Abstract: say WHAT, not HOW; B200 = WHAT, B300 = HOW; do not decide HOW too early | p.8, p.9 | REQUIRED |
| R7 | No vague terms (fast, efficient, user-friendly, smart, autonomous, stable, high); each is converted to a number | p.2–3, p.6–7, p.12, p.22 | REQUIRED |
| R8 | Chain idea → requirement → specification; characteristic → specification (e.g. control: overshoot ≤ 5%, settling time ≤ 2 s) | p.10, p.12 | RECOMMENDED |
| R9 | Specification must follow the IEEE 1233 idea: identify all important requirements, yet leave the design team room | p.13 | RECOMMENDED |
| R10 | Consider the requirement categories (performance, functionality, energy, reliability and availability, environmental, health and safety, manufacturability, operational). The taxonomy is a guide, not strict; "clarity, not classification" | p.14–16 | RECOMMENDED |
| R11 | B200 structure: 1 Introduction (summary of 2–3 sentences, purpose, references), 2 Specification (CORE: list of characteristics, measurable specs, table recommended), 3 Verification (CORE: how each spec is tested, method, procedure), 4 Appendix (supporting data, standards) | p.11 | REQUIRED (structure); the 2 to 3 sentences is a guideline |
| R12 | Specification table with columns No, Specification, Justification | p.17–18 | RECOMMENDED ("table format recommended") |
| R13 | Verification has three key elements: measurement method (tool or sensor), test procedure, test conditions (environment, repetitions, setup) | p.19, p.20 | REQUIRED |
| R14 | Every specification MUST have a corresponding verification | p.19, p.22 | REQUIRED |
| R15 | Not acceptable: "Test the system", "Evaluate performance", "Check accuracy", "Run until battery finishes" | p.19, p.21 | REQUIRED |
| R16 | Verification must be repeatable (stated repetitions); "if your test cannot be repeated, it is not valid verification" | p.20 | REQUIRED |
| R17 | Verification table columns No, Specification, Method, Procedure, Condition (the template adds Kriteria Lulus) | p.20, template | RECOMMENDED / (template) |
| R18 | Final checklist: every characteristic has a numeric spec; spec ↔ verification 1-to-1; method, procedure and conditions defined; tests repeatable | p.22 | REQUIRED |
| R19 | "If it cannot be measured and tested, remove it" | p.22 | REQUIRED |
| R20 | B200 sets up B500: "define what to build AND how to verify" (a trace to B300 and B500) | p.5 | REQUIRED |
| R21 | (template) Caps: 1.1 and 1.2 each ≤ 0.5 page; 2.1 ≤ 3 pages, each spec ≤ 0.5 page; Tabel 2 ≤ 1 page; Bab 1 + 2 ≤ 6 pages excluding cover, TOC, references, appendix; each verification table ≤ 0.5 page; references only those that are a basis of the specs | template | REQUIRED (template) |
| R22 | (template) Specs "memiliki rentang atau toleransi jika relevan" | template | RECOMMENDED |

The deck does NOT define verification types (inspection, analysis, demonstration, test), does not say whether simulation counts as verification, and has no statistics requirement (the digest §5 says the same). I did not invent these as requirements. They appear only as optional advice in §4.

## 3. Compliance matrix

| R | Where met in B200 / B300 / slides | Status | Evidence |
|---|---|---|---|
| R1 | B200 §2.1.1–2.1.8, Tabel 2; slides 8–14 | PARTLY | Almost every target has number, unit, condition. Exceptions: SP1(d) "laju pengisian minimum" has no number. SP8(b) "mode selalu terdefinisi", "keluaran di dalam batas mutlak" give no number or reference. SP1(e) is conditional on [ASUMSI] sources. |
| R2 | B200 §2.3 Tabel 3–10 | MET | Each SP has a table with method, procedure, criteria. SP1(d) has no test (see issue M1). |
| R3 | B200 §2.1 | PARTLY | SP3 "bingkai data valid terakhir" is ambiguous when frames come at 10 Hz and commands at 1 s (issue M6). SP8(a) "dua sudut D" is unspecified. "Setiap kasus D" vs 23 valid cases. |
| R4 | B200 each SP "Asal" and "Alasan"; L1; slides 4, 8–13 | MET | Each SP has origin and reasoned justification. The table form of the deck (justification column) is absent in Tabel 2 (R12). |
| R5 | B200 L4; slide 17 | PARTLY | Strong for SP1, SP2, SP7, SP8a. No realism evidence in B200 for SP3 to SP6 and SP8b. Slide 14 gives design figures 2.2 ms / 210 ms from B300 but B200 itself does not. |
| R6 | B200 §2.1 | PARTLY | Most SPs state WHAT. HOW leaks: SP1(d) "FF-1/2/3 bekerja…"; SP5 "menahan setpoint valid terakhir", "Pelacakan integrator [18]" (rationale); SP4 "kartu petunjuk satu halaman"; E2 value T_LNG "dari anggaran galat B300". |
| R7 | B200, slides | PARTLY | "Mudah", "dekat", "hemat" are defined by numbers in SP4/SP1. Residual vague words: slide 8 title "tetap dekat operasi termurahnya", slide 9 "pengisian minimum", B200 §1.1 "setpoint paling hemat". |
| R8 | B200 Tabel 1, L1; slide 4 | MET | Table 1 maps F → N → SP. Control-type characteristics are given dynamic numbers (SP3, SP5). |
| R9 | B200 §2 | MET | The spec leaves design open mostly (see R6 exceptions). |
| R10 | B200 §2.1 | PARTLY | No category named; no statement of why no energy (controller board power), reliability/availability (uptime), operational (supply, interface) or environmental specs. Allowed by p.16, but a reviewer may ask. |
| R11 | B200 §1–3 | PARTLY | Follows the ITB template. Verification sits at §2.3 inside "Spesifikasi", not as its own chapter (deck p.11 has it as chapter 3). The template has the same layout, so this is fine. §1.1 is much longer than 2 to 3 sentences. |
| R12 | B200 Tabel 2, slide 14 | PARTLY | Tabel 2 has No / Karakteristik / Spesifikasi / Target. No Justification column (it follows the template). Justification is in the prose "Alasan". Slide 14 repeats the table without justification (it has "Posisi saat ini" instead). |
| R13 | B200 §2.3 Tabel 3–10 rows "Metode Pengukuran", "Prosedur Pengujian" | PARTLY | Method and procedure are strong. There is no explicit "Kondisi" row; conditions (HIL nominal, 10 Hz, seed, 3.600 s) are inside the procedure. Repetitions are given for HIL tests. |
| R14 | B200 §2.3.1–2.3.8 | MET | SP1 to SP8 each have a table; sub-items (a), (b), (c) are covered in SP4/SP8. Exception: SP1(d). |
| R15 | B200 §2.3 | MET | All procedures are specific (tool, n, duration, criteria). |
| R16 | B200 §2.3 | MET | Fixed seeds per case, n stated (3.600 commands, 180 trials, 30 repeats), reliability bound 0,05^(1/n). Good. |
| R17 | B200 Tabel 3–10 | MET (template form) | Hal / Rincian / Metode Pengukuran / Prosedur Pengujian / Kriteria Lulus follows the template. Slides 15–16 use Alat / Prosedur / Kriteria; no Kondisi. |
| R18 | B200 Tabel 1, 2, 3–10, L1 | PARTLY | 1-to-1 holds per SP, but not per sub-target (SP1(d)), and SP5/SP3 reliability numbers appear only in verification not in the spec (m.4). |
| R19 | B200 | PARTLY | SP1(d) and parts of SP8(b) cannot be measured as written. SP1(e) depends on an unconfirmed source. |
| R20 | B200 L1 (to B300 and B500); slides 4, 14 | MET | L1 links P→O→N→F→SP→B300 element→B500 test. Names T-SP1 to T-SP8 but their conditions are the B200 verification. |
| R21 | B200 §1–2 | CONFLICT (template) | §1.1 is about 0,6 page; SP1 is about 1 page (cap 0,5); Bab 1+2 content (pp. 4–12) clearly over 6 pages even excluding references and tables. See m.8. |
| R22 | B200 SP1 to SP8 | MET | Tolerances or one-sided limits everywhere, with units. |

## 4. Issues

### CRITICAL

None found against PPA05. (Nothing in B200 or the slides would make the deck's required elements missing: every SP has numeric targets and a verification.)

### MAJOR

**M1. SP1 target (d) is not measurable and has no verification (R1, R2, R14, R19).** B200 §2.1.1 (d) and Tabel 2 row 1: "FF-1, FF-2, FF-3 bekerja pada laju pengisian minimum yang menjaga inventori setiap siklus". There is no number, unit or tolerance for "minimum". The verification (Tabel 3 step 5) only compares J* at the end of 7 days with J*(x*(d)). Nothing checks the fill rate. It also names design elements (the three ratio controls), which breaks R6. Deck p.22: "If it cannot be measured and tested, remove it."
Fix: state it as an outcome with a number, for example: "Inventori setiap siklus (PR, LR, SR) tetap dalam ±[X]% nilai nominal selama 7 hari simulasi, dengan laju pengisian total ≤ [Y] mol/s [ASUMSI]." Add to Tabel 3: "Metode: log inventori dan laju make-up (10 Hz). Kriteria: inventori dalam ±[X]%; laju pengisian rata-rata ≤ [Y]". If the team cannot give X and Y by the presentation, move (d) to the description of the layer and keep only (e) as the spec. Do not change model numbers; the values X and Y must come from model v10.

**M2. SP1(e) is a conditional spec built on an unconfirmed assumption (R5, R19).** B200 §2.1.1 (e): "bila sumber komponen C2, C3, dan N₂ dapat dipakai untuk pengisian [ASUMSI]"; the Alasan then says C2/C3 are not on the System 25 P&ID and "pemakaiannya… masih perlu dikonfirmasi". Slide 9 repeats this. If the condition fails, (e) has no meaning, and a reviewer can say the target is not "realistic within constraints" yet.
Fix: keep the target but state the fallback explicitly in B200 and slide 9: "Bila sumber tidak tersedia, target (e) tidak berlaku dan komposisi tetap pada nilai nominal; (d) tetap berlaku." Add one line in the realism evidence (L4) that the best case is −163,25 USD/jam and the loss at held composition is ≤ 25,2 USD/jam, so (e) at 0,2% is already met by x*(0) with margin (25,2 / 18.219,95 = 0,14%).

**M3. Scope mismatch: the spec says "setiap kasus D" (33) but only 23 can be verified (R3, R5, R14).** B200 §2.1.1 "Pada setiap kasus D"; Tabel 2 "setiap kasus D, tunak"; SP2 §2.1.2 "D × E2". L4 and slide 7: 10 cases (all seawater 3 °C and the single feed −3% case) have no valid reference optimum. Tabel 3 criterion says "seluruh kasus D yang lolos SP7" and reports the others separately. So the spec as written (33) is stronger than what the verification can prove (23), and the pass criterion silently narrows it.
Fix: state the scope in the spec itself. Indonesian text to insert in §2.1.1 and Tabel 2: "Berlaku pada 23 kasus D yang memiliki optimum acuan sah; 10 kasus lainnya (air laut 3 °C dan umpan −3% tunggal) dilaporkan terpisah sebagai batas model sampai model memuat pola fasa itu." Do the same for SP2 (does SP2 run all 33 or 23? B200 L4 says "23 dari 23"; say which). Note SP2 on air laut 3 °C is in T27 anyway, so say explicitly that T27 covers 3 °C for SP2.

**M4. Spec and verification are not aligned for SP8(b) and SP8(a) (R3, R18).**
- Spec (b) "operasi 8 jam, 10% bingkai hilang dan 1% rusak"; Tabel 10 procedure: "10% bingkai hilang dan 1% rusak selama 1 jam" (within 8 h). A reviewer will ask which one is right.
- "mode selalu terdefinisi" and "keluaran di dalam batas mutlak" have no definition or number. Which modes? Which absolute limits (valve 0 to 100%? the SP2 limits?).
- SP8(a) tests "dua sudut D" without naming them, and uses E1 although §2.1.1 says E1 gives 5 infeasible feed +3% cases. L4 says the override selectors hold the margins at E1, which is the reason to test this, but the corners must be named.
Fix (Indonesian): "(b) … selama 8 jam, 10% bingkai hilang dan 1% rusak diinjeksikan sepanjang uji; mode selalu salah satu dari {OTOMATIS, CADANGAN, MANUAL}; setiap keluaran tetap dalam rentang mutlak aktuator [0–100%] dan laju perubahan maksimum…". Name the two corners in Tabel 10 (for example: umpan +3%/air laut 9 °C and umpan −3%/air laut 3 °C, if they are valid; otherwise choose from the 23 valid cases) and make §2.1.8 and Tabel 10 say the same number of hours.

**M5. Faulty reasoning in the SP5 rationale (R3, R5).** B200 §2.1.5 and slide 12: "Batas 300 ms lebih pendek daripada periode kendali, sehingga tidak ada perintah yang dihitung dari data tidak valid." Data is declared invalid at 200 ms of age; the fallback is active ≤ 300 ms after that. Between those two moments a control cycle (1 s) can still start and use invalid data. Being shorter than the period does not guarantee that no cycle falls in the window. The guarantee needs the check to happen before each command computation (B300 has a 10 ms supervisor, slide 4). Also "≤ 300 ms setelah itu" is ambiguous ("itu" = the moment the data becomes invalid or the last valid frame?); slide 14's "rancangan ≤ 210 ms" cannot be read without that definition.
Fix (Indonesian, §2.1.5 Alasan): "Pengawas umur data memeriksa setiap bingkai sebelum perintah dihitung, sehingga perintah tidak pernah dihitung dari data berumur lebih dari 200 ms; mode cadangan aktif paling lambat 300 ms setelah data dinyatakan tidak valid (umur > 200 ms), yaitu paling lambat 500 ms setelah bingkai valid terakhir." State the reference moment in the target and on slide 12/14. Keep this out of the spec if it names the supervisor (HOW); put it in B300.

**M6. SP3 definition is ambiguous when frames (10 Hz) and commands (1 s) have different rates (R3).** B200 §2.1.3 "paling lambat 100 ms setelah bingkai data valid terakhir diterima", Tabel 5 "dari bit henti terakhir bingkai data valid sampai bit awal bingkai perintah". Frames come every 100 ms; a command computed once per second from the latest frame can already be up to 100 ms old when the cycle starts. So "the last valid frame" must be defined: the frame used to compute that command, or the newest frame at the cycle start. Slide 14 gives "Rancangan 2,2 ms", so the intended meaning is probably the frame that triggers the cycle.
Fix (Indonesian, §2.1.3 Target): "…paling lambat 100 ms setelah bingkai data valid yang menjadi dasar perhitungan perintah itu diterima…". Add the same words to slide 11.

**M7. SP4(b) acceptance is weak and the sample is tiny (R5, R16).** "≥ 4 dari 5 peserta" for each of three tasks means 1 failure is allowed, and a pass can arise by chance. The deck asks for repeatable tests with stated repetitions (p.20). The text does not say who the participants are in a way that can be repeated (selection, no prior exposure). B200 does say "mahasiswa Teknik Elektro di luar tim", fine, but a reviewer can ask for the confidence statement that the team gives for SP3 and SP5.
Fix: add one sentence in Tabel 6 "Kriteria Lulus": "Hasil ini bukan bukti statistik; n = 5 dipilih karena batas biaya dan waktu [ASUMSI] dan dilaporkan sebagai uji kelayakan." No change to the target.

**M8. Realism evidence missing for SP3 to SP6 and SP8b (R5).** B200 L4 gives model evidence for SP1, SP2, SP7, SP8a only. The deck p.8 and p.22 ask for "realistic". Slide 14 mentions the design figures (2,2 ms; ≤ 210 ms) but B200 L4 lists nothing for the hardware specs, and B300 is a later document.
Fix: add a row to Tabel L4 (Indonesian): "SP3–SP6: anggaran waktu rancangan B300 §3.2 = 2,2 ms terhadap batas 100 ms; deteksi data usang ≤ 210 ms terhadap batas 300 ms; alat ukur ≥ 24 MHz untuk resolusi ≤ 0,1 ms [angka dari B300; belum diukur]." Check the numbers against B300 §3.2 before inserting.

### MINOR

**m1. Tabel 2 lacks a Justification column (R4, R12).** Template form is followed, but the deck's own tables (p.17–18) have a Justification column, and slide 14 (also without justification) is the page supervisors will read. Fix: on slide 14, replace "Posisi saat ini" width by a short "Dasar" column (one phrase per row, for example SP1 "0,1% = 1/20 dari anggaran 2% B100", SP3 "τ 19–134 s, tunda h/2 = 0,5 s", SP5 "data 10 Hz, 2 bingkai hilang", SP6 "< 1/9 dari kerugian 4,76 USD/jam"). In B200 keep Tabel 2 as is (template).

**m2. No explicit "Kondisi" row (R13, R17).** Add one row "Kondisi Uji" to Tabel 3–10 or a sentence in each "Prosedur". Example SP3: "Kondisi: HIL nominal, laju data 10 Hz, 1 jam, kabel serial tetap, suhu ruang [ASUMSI]". On slides 15–16 add "Kondisi" inside the Prosedur column.

**m3. §1.1 is too long (R11, R21).** The deck wants 2 to 3 sentences; the template 0,5 page. Current §1.1 runs about 14 sentences, repeating all numbers of SP1 to SP8. Fix: cut to the summary of the product and the verification approach (the last paragraph and one sentence of the first), and let §2.2 carry the numbers.

**m4. Targets appear only in the verification (R18).** SP3 "keandalan ≥ 99,9% pada kepercayaan 95%" (Tabel 5) and SP5 "≥ 90% per jenis" (Tabel 7) are not in the spec text, while the spec says "setiap perintah". Fix: either write the statistical statement in the spec ("…dengan keandalan ≥ 99,9% pada kepercayaan 95%") or explain in Tabel 5 that 3.600 error-free commands support but cannot prove "setiap".

**m5. E2 depends on B300 (R6).** L2 Tabel L2: "TLNG dari anggaran galat B300" (0,4 K). A B200 value derived from a later design document is HOW flowing into WHAT. Fix: write it as "asumsi akurasi pengukuran suhu LNG 0,4 K [ASUMSI; ditinjau di B300 §…]" and show the sensitivity (0,4 / 0,6 / 0,8 K → 0,81 / 1,14 / 1,48%), which L4 already has. Good practice, only the wording needs care.

**m6. Categories not discussed (R10).** Add one sentence in §2.1 (Indonesian): "Spesifikasi dikelompokkan sebagai kinerja (SP1, SP3), fungsi (SP4, SP5), keandalan (SP5, SP8), batas keselamatan proses (SP2) dan keterulangan (SP6, SP7). Kategori daya perangkat, lingkungan dan kemudahan manufaktur tidak ditetapkan karena produk hanya diuji sebagai prototipe HIL." Keep it a guide, in line with p.16.

**m7. Vague words left (R7).** Slide 8 title "kilang tetap dekat operasi termurahnya", slide 9 "laju pengisian minimum", B200 §1.1 "setpoint paling hemat", "Kerugian akibat struktur kendali hampir tidak memakai anggaran itu". The numbers follow, so this is polish. Keep the plain words in titles only if the number is in the same line, e.g. "SP1: kerugian ≤ 2% J_opt".

**m8. Page caps of the template (R21).** SP1 text is about a page (cap 0,5); §2.1 runs over 3 pages (pp. 6–9); Bab 1 + 2 content is longer than 6 pages. Fix by moving the SP1 composition reasoning (the "Alasan" numbers 10,34/0,83/1,15; 2,0–25,2; 122,2–190,0) to L4, where it already exists. This is the template, not PPA05, so lower priority than the content issues.

**m9. SP2 limit sources.** Tabel in SP2 mixes sources [12], [13], [14]; one of them (rating MWe/MW) is "masih perlu dikonfirmasi". Not a PPA05 matter, but "realistic" is tied to it: keep the flag on slide 10 (it is there) and say who confirms and by when.

## 5. Do not change

- The structure Intro → Spesifikasi → Tabel → Verifikasi → Lampiran follows both the deck p.11 and the template. Keep it.
- The reasoning chain of every SP ("Asal" with P→O→N→F, then target, then "Alasan" with numbers) satisfies R4 well. The checks I made are correct: 0,1% = 1/20 of 2%; 0,2% = 1/10 of 2%; 0,5 < 4,76/9 = 0,53; 30 s / 134 s = 0,22 < 0,25 and 1 − e^(−30/134) = 20%; 130,59 USD/jam per MW and J_opt = 139,52 × 130,59 = 18.219,95; 4,76 / 18.219,95 = 0,026%; 0,05^(1/3600) = 99,92% and 0,05^(1/30) = 90,5%.
- The verification tables (§2.3, Tabel 3–10): tool, resolution, n, seeds, durations and pass criteria are far above what the deck's examples ask for. Do not shorten them to the deck's one-line style.
- Matrix L1 and slide 4 (every need to spec to module to test) plus slide 14's "Posisi saat ini" column (separates proven on the model from to be measured on the HIL) are good and answer R5 and R20.
- Slides 15 and 16 (verification tables with a "Kriteria lulus" column) and the footnote that measurement must not use the software under test. Keep the principle "alat ukur tidak boleh sama dengan yang diuji".
- The honest statement that 10 D cases and the MWe/MW reading are open (slides 7, 10, 17) should stay; only fix the wording of the spec (M3).
- The deck's rule "if your test cannot be repeated, it is not valid" is met by fixed seeds and stated n.

## 6. Questions a supervisor could ask (from the slides), and whether they are answered

| # | Question | Answered? |
|---|---|---|
| Q1 | "What does 'minimum fill rate' in SP1(d) mean in numbers, and how do you test it?" (slide 9) | NO. Only the direction is given. See M1. |
| Q2 | "SP1 says every D case; why do you verify 23?" (slides 7, 8, 14) | Partly: slide 7 and its note explain the 10 cases, but slide 8 and 14 still say "setiap kasus D". See M3. |
| Q3 | "If C2/C3 sources are not available, what remains of SP1(e)?" (slide 9) | NO. See M2. |
| Q4 | "Is 100 ms measured from the frame that the command used?" (slide 11) | NO. See M6. |
| Q5 | "Why does a 300 ms limit guarantee that no command uses bad data?" (slide 12) | Not logically; see M5. |
| Q6 | "The test uses 5 students; what does that prove?" (slide 11 and 15) | Partly. The slide gives the numbers but no honest limit. See M7. |
| Q7 | "Which two D corners are used for SP8a, and why is E1 used there when E1 makes feed +3% infeasible?" (slide 13 and 16) | NO. See M4. |
| Q8 | "SP8(b): 8 hours or 1 hour of frame loss?" (slide 13 vs 16) | Slide 13 says 8 jam with 10% loss; B200 Tabel 10 says 1 jam. Inconsistent. See M4. |
| Q9 | "Where are reliability, controller power and supply requirements?" | Partly (no category statement). See m6. |
| Q10 | "How do you know SP3 (100 ms) and SP5 (300 ms) are achievable? Where is the evidence?" (slide 14, 17) | Slide 14 says 2,2 ms and ≤ 210 ms from B300 §3.2; slide 17 has no hardware row. See M8. |
| Q11 | "SP2 is a pass/fail 'nol pelanggaran' on the true value. What if the sensor is biased by 5%?" (slide 13) | Yes: stated as reported, protection is plant's job (slide 13 Alasan). Good, but add a number for what counts as "dampak dilaporkan". |
| Q12 | "Why is the average loss (c) accepted rather than the worst case?" (slide 8) | Yes: maximum is reported (1,54%) and is below 2%. Say on the slide that (c) is an average by design. |
| Q13 | "Is the E2 temperature accuracy 0,4 K a requirement on the sensor?" (slide 7) | Partly: "dari anggaran galat B300"; see m5. |
| Q14 | "Which verification is by test, which by analysis or simulation?" | Not stated as such; the deck does not require it. Slide 14's last column and footnote (model vs HIL) already answer it; B200 §2 intro also names which SPs are on the model and which on the HIL. Optional: add a "Metode: simulasi/HIL" tag to slides 15–16. |
