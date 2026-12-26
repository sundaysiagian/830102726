# 00b — EE Days 2025 examiner feedback (uploaded by Bennaya) — digest for B200

Source: `2025-20261030T054545Z-1-001.zip` → 8 PDFs (Day 1: TA242501001, 006, 012; Day 2: 011, 019, 024; Day 3: 018, 019). **Day 2 and Day 3 `TA242501019.pdf` are byte-identical** (7 unique notes). They are a student's notes of examiner questions and comments at the 2025 final-project sessions (informal, in Indonesian, with the note-taker's own asides). They are about final presentations (EL4091-level), not B200 documents as such, but the examiners' habits tell us what B200 must withstand: the same lecturers will ask "where does this number come from?" at later reviews, and B200 is where every number is born.

Note on examiners: the notes name Pak Syarif Hidayat, Pak Hilton, Pak Baskara, Dr. Ike Yuni, Pak Suksmandhira, Bu Elvayandri, Pak Rahadian, Pak Infall, Pak Nana, Pak Arief Syaichu, Pak Arie, Pak Reza (two different), Pak Bayu (= Anggera Bayuwindra, one of Bennaya's own pembimbing), Pak Rahmat Mulyawan (Bennaya's Monev lecturer, if "Pak Rahmat" in the project notes is the same person), Pak Asong, Bu Pradita, Pak Akhmadi Surawijaya. Anggera Bayuwindra: "Banyak nanya WHY-nya sesuatu. Hati-hati kalo nge-cite satu sumber multiple times." Pak Rahmat asked about interface choices (UART vs SPI) and why a custom serial port rather than an existing library — i.e., he challenges implementation choices.

## 1. Recurring themes (with who said it) and what they mean for B200

**A. Every spec must have a visible origin and reasoning — "Spesifikasi JANGAN NGASAL."**
- Pak Asong (Day 3): "Spesifikasi itu harus jelas diturunkan dari mana, kenapa spesifikasinya ditetapkan begitu, apakah dari user, apa konsiderasinya." Problem statement "harus yang jelas, spesifik, dan terukur"; specs should be "lebih detail, target lebih jelas" (Day 2).
- Pak Arief Syaichu: "Untuk setiap spesifikasi yang kita cantumkan, kita harus mengerti spesifikasi itu diturunkan dari mana… Harus punya reasoning juga semisal ada alternatif spesifikasi lain, kenapa malah milih itu."
- Pak Reza (Day 2): no engineering choice is arbitrary — "kenapa pake delay 1000ms? Jangan jawab ga tau atau biasanya begitu." Bu Pradita: "kenapa interval waktunya begitu".
→ B200: each target (2%, 100 ms, 1 s, 300 ms, 200 ms, 0,1%, 1%) needs a one-line justification traceable to B100/model/benchmark/supervisor, kept in the spec table's Rincian column or 2.1 text.

**B. Pass/fail criteria must be defined in advance.**
- Pak Nana: "Bagaimana kalian menentukan kriteria keberhasilan dari suatu pengujian itu pass atau fail? … dibuat matriks kriteria keberhasilannya yang jelas, jangan tiba-tiba disajikan … pass atau fail."
- Pak Asong: every test must connect to a spec ("mau tau kecepatan keran air, ya lakukan testing yang berhubungan dengan kecepatan air"); Pak Reza Darmakusuma: test procedure should state the target measurement, the gap, and why it is not yet met.
→ B200 "Kriteria Lulus" column is exactly this; add one overview matrix if space permits (or a sentence in 2.3).

**C. Data credibility in verification.** Pak Arief Syaichu: measured data should come with "standar deviasi, batas atas, batas bawah, confidence interval, sampling rate". Pak Rahadian: hand-calculate accumulated error (tolerances); explain impact/risk of a stated error; "ketercapaian" analysis per item. Pak Akhmadi: what if output is 4.97 V instead of 5 V — does 0.03 matter?
→ B200 procedures should specify number of repetitions, sampling/logging rate, statistic used (mean/max/95th percentile) and tolerance, and say what happens if the spec is missed (consequence).

**D. Realism of simulation-based work (directly relevant).** Pak Hilton: "Seberapa realistis sistem Anda? Mungkin karena membuat alat simulasi, maka harus diverifikasi dengan [yang] ‘beneran’-nya." Pak Suksmandhira: when benchmarking against a paper, results must really match the reference ("jangan menormalisasi beda dikit"); differences between slide and paper results are noticed. Bu Pradita: understand the role of every external model in the design.
→ B200 needs an explicit model-fidelity/validation spec (B100 SP7 and Tabel A5 evidence) and honest wording about what is simulated vs real. The earlier flag about SRK–CoolProp gap (1,903 K) should be handled openly, not hidden.

**E. Terms, units, formatting must be spotless.** Pak Reza: units in every table, correct units (N vs kg), consistent table/figure naming, readable diagram text; Pak Arief Syaichu: define every term, fewer typos, grammar, figures not too small; Pak Reza Darmakusuma: central legend of terms; Pak Akhmadi: axis names, diagram conventions; Bu Elvayandri: scrutiny "sampai ke level KATA", citations must be showable on demand because "akibat penggunaan AI, dosen jadi curiga perihal sitasi fiktif"; Pak Bayu: don't cite one source many times.
→ B200: every reference real and checkable (DOI/page), spread sources, abbreviations list complete (1.4), units in all numeric cells, consistent "Tabel n"/"Gambar n" numbering and captions, Indonesian grammar proofread.

**F. Explain simply first, then technically; honesty about limits.** Pak Arief Syaichu ("PENTING… jelaskan keseluruhan produk secara general lebih dulu"); Pak Reza ("<10 detik", "telanjangin sistemnya… faults dan constraints-nya"); Pak Baskara (non-EL examiners need visualization); Bu Elvayandri.
→ B200 1.1 Ringkasan should start in plain language (what the controller does and why it matters for energy per ton), then specs. State constraints/limitations explicitly (e.g., virtual process, no plant data).

**G. Problem statement clarity and 5W1H.** Pak Bayu: all 5W1H answered; Pak Reza Darmakusuma and Pak Suksmandhira: problem too vague / too narrow; operation to improve must be specified up front "karena itu akan menentukan jenis pengujian". Continuity from background to solution (Pak Suksmandhira).
→ B200 1.2 Tujuan should restate the B100 problem/objective in measurable terms and keep the thread to the specs.

**H. Economics, usability, sustainability.** Bu Elvayandri (capacity, budget, worst/best case power use, minimum operator education level), Pak Reza/Pak Bayu (human-oriented design, user testing, resource use), Dr. Ike Yuni (usability and sustainability), Pak Arie (long-term behaviour of components).
→ For LNG Control: an operator-facing spec (status visibility SP4, bumpless manual transfer SP5), long-run stability (1 h test SP3) and the cost constraint should be present and justified; avoid claiming more than needed ("elektro itu presisi… ga selalu more is better").

**I. Never use these answers.** "mungkin" (Pak Reza Darmakusuma: answers must be data-based); "karena keterbatasan waktu / mepet" (Pak Akhmadi); "gabisa, ga match" as reason for not choosing an alternative (Pak Asong). Say "terima kasih" and stay polite (Pak Arie).
→ Wording in B200 should not contain hedges like "kemungkinan", "sekitar", "diharapkan" without number; where unknown use `[PERLU KONFIRMASI]` during drafting and resolve before submission.

**J. Other process points.** Division of work should be weighted immediately (Pak Asong) and shown in the level-1 architecture with names and percentages (Pak Rahadian) — that is B300, but keep it in mind; keep logbook with timeline (Pak Syarif Hidayat); don't be a deadliner, last-week changes look unprepared; have supporting documents ready (transfer function, user spec, component-consideration document: Pak Akhmadi); demo video as evidence (Pak Arief Syaichu).

## 2. How I will use this in the writing step
1. Draft B200 with the PPA05 checklist + the points above built in (justification per number; consequence of missing spec; repetition/sampling statistics; units everywhere).
2. After the draft, run a separate **EE Days 2025 final check** (new step 14): go through A–J row by row against the finished document, list each finding with the page/section, apply fixes that do not change content decided by Bennaya, and report the rest as open questions. Save as `B200_notes/14_EEDays2025_final_check.md`.
3. Questions to expect from examiners in Q&A (prepare answers, not for the document): why 2% / 100 ms / 300 ms; how is the virtual model validated against real plant behaviour; what happens if sensor data is lost; why not RTO or setpoint scheduling; why those 27 conditions; hand-computed error bounds.
