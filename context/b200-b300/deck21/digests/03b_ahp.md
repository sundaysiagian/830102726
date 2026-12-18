# Digest 03b_ahp
AUDIT_03b_AHPAppendix: draft 8 S5/S14/S18 (S28) vs PPA03b Appendix B "Decision Making with AHP" (book pp. 231–238). Audit counts: 13 Compliant, 9 Gap, 2 Violation, 3 N/A (27 rows).

**Arithmetic recomputed from data.py (crit_weights, wsum, PW, BW). Two audit numbers are wrong; corrected below.**
- S14 weights = spec-row counts 9/8/8/6/5/6 of 42 → **0,214 | 0,190 | 0,190 | 0,143 | 0,119 | 0,143** (exact sum 1). The audit's 0,212/0,192/0,192/0,141/0,121/0,141 is wrong: it renormalises the rounded values. Scores from the exact weights: A1 3,238; A2 3,143; A3 4,214; A4 4,000; A5 3,571. The printed 3,24/3,14/4,21/4,00/3,57 are correct. They come from n/42, not "÷0,99".
- S18 controller: data.py has `BW = [0,25, 0,20, 0,15, 0,15, 0,15, 0,10]` [ASUMSI], which gives exactly 4,55 / 3,65 / 2,80. The scores are reproducible from the code; the slide only omits the weights row.
- S18 plant: PW sums to 1,00; 4,20/3,30/2,80 are exact. S5: 0,394/0,234/0,124×3 sum to 1,000; scores sum to 0,999.

## Findings

F1 [Violation] S14: the weight row 0,21/0,19/0,19/0,14/0,12/0,14 sums to 0,99, not 1 → FIX: weight row `0,214 | 0,190 | 0,190 | 0,143 | 0,119 | 0,143` (not the audit's 0,212…), or show the counts: "Bobot = jumlah baris spesifikasi / 42: 9, 8, 8, 6, 5, 6". Footnote: *"Bobot = n/42, jumlah 1 (dibulatkan)."* (row 11, D1; p. 3, p. 8)

F2 [Gap] S14 notes/footnote: the gap between A3 and A4 is small (4,21 vs 4,00) and A4 drops out only by G2. With the K1 weight set to 0, A3 = A5 = 4,00 → FIX: add *"Tanpa K1, A3 dan A5 setara (4,00); keunggulan A3 seluruhnya berasal dari efek sinyal analog nyata, yang memang menjadi tujuan alat uji."* Verified: K1×0,5 gives A3 4,12, A4 3,88, A5 3,76. K1×0,25 gives A3 4,06, A5 3,87. (row 23, D1; p. 5)

F3 [Violation] S14 and S18: ratings are raw 1–5 values, not normalised per criterion, so the scores do not sum to 1 (S14 sum 18,17; S18 plant 10,30) → FIX, option (b), the smaller edit: footnote *"Skor rubrik 1–5 tanpa normalisasi kolom; dengan normalisasi (PPA03b) urutan tetap: A3 0,240 > A4 0,228."* Option (a): replace the Skor columns with normalised values. Verified: S14 A1 0,171 / A2 0,167 / **A3 0,240** / A4 0,228 / A5 0,194. S14 with K1 halved: A3 0,226 / A4 0,213 / A5 0,200 / A1 0,182 / A2 0,178. Plant: Jetson 0,431 / Pi 0,313 / ESP32 0,256. **Controller with BW: ESP32 0,428 / Pi 0,327 / Jetson 0,246** (the audit's 0,430/0,318/0,252 used plant weights, not BW). Option (a) also changes the S18 closing text ("4,20", "4,55") and the S14 text. (row 18, D2; p. 4, p. 5, p. 8)

F4 [Gap] S18 controller table: no weights row → FIX: add `Bobot [ASUMSI] | 0,25 | 0,20 | 0,15 | 0,15 | 0,15 | 0,10`. This is BW in data.py and reproduces 4,55/3,65/2,80. The audit's other option (plant weights without B0 → 0,286/0,143×5 → 4,57/3,57/2,86) is not what the code uses. (row 3, D3; p. 1)

F5 [Gap] S18: "Bobot [ASUMSI]" has no stated method for either table, and B0 0,30 and B1 0,20 are not justified → FIX: state the basis, e.g. *"Bobot diturunkan dari K S14: B0 ← K3 kesetiaan model, B1 ← K2 waktu, …"*, or put a small pairwise matrix in the appendix. ? CHECK: the team must confirm the actual mapping; the data.py comment says only "ordered by the spec group weights". (row 13, D3; p. 1–2, p. 7)

F6 [Gap] S18: no sensitivity check on either board table; the Jetson pick depends on B0 (0,30) and on S42 → FIX: *"Bila bobot B0 diturunkan ke 0,15, Jetson tetap teratas (4,00 > Pi 3B 3,60 > ESP32 3,23)"*, with the removed 0,15 spread evenly over B1–B6. Verified (ESP32 = 3,225). (row 22, D3; p. 5)

F7 [Gap] S14 and S18: the 1–5 scale has no rubric → FIX: legend under both tables: *"Skala nilai: 1 = tidak memenuhi, 3 = memenuhi sebagian, 5 = memenuhi penuh kriteria."* (row 19, D4; p. 4, p. 7–8)

F8 [Gap] S18 boards (B2 daya, B3 nyala, B6 ukuran) and S14 K5 fisik use subjective 1–5 values, although the deck already has W and mm → FIX: rate them from the numbers. Note: *"Nilai B2, B3, B6 dihitung dari data lembar data (min/x), bukan penilaian."* (row 15, D4; p. 4, p. 8)

F9 [Gap] S18, S14: no min/x metric (Eq. B.3) for criteria to be minimised → FIX: r = min(x)/x. B2: Jetson 25 W [20] vs ESP32 0,5 W (S20), Pi 3B from [19]. B6: Jetson 100 × 79 × 21 mm [29] vs the other footprints. B3: boot time against S31 ≤ 60 s. K5: power and size per architecture against S36–S38. Then normalise (F3). ? CHECK: ESP32 0,5 W, the Pi 3B power and footprint, and the boot times need datasheet or measured values before going on the slide. Jetson 7–25 W [20] and 100 × 79 × 21 mm [29] are already cited. (row 16, D4; p. 4, p. 6)

F10 [Gap] S5: B100 criteria K1–K5 are unnamed, and the labels clash with K1–K6 on S14 → FIX: *"Bobot: C1 [nama] 0,394, C2 [nama] 0,234, C3–C5 [nama] 0,124 masing-masing; CR ≈ 0,002 (rata-rata geometrik baris)."* ? CHECK: take the criterion names from B100 [1]. (row 5, D5; p. 1)

F11 [Gap] S5: the B100 pairwise matrix is not shown → FIX: add it to Lampiran A (S30) or to a new appendix slide. The auditor's reconstruction is [1,2,3,3,3; ½,1,2,2,2; ⅓,½,1,1,1 ×3]. Verified: geometric means give 0,394/0,234/0,124×3, λmax 5,010, CI 0,0025, CR 0,0022 (RI 1,12). ? CHECK: copy the real matrix from B100 [1]; the reconstruction is not the source. ⚠ CONFLICT: the meeting notes cap the B100 recap at 5 slides → put the matrix in the Lampiran, not in the recap, and keep S5 as one slide. (row 7, D5; p. 2–3)

Optional items (marked Compliant, with an optional fix):
F12 [opt] S14 notes: one line saying the weights were fixed from the register (S01–S42) before A1–A5 were rated. (row 4)
F13 [opt] S14 notes: give the row counts per K (9/8/8/6/5/6 of 42). This merges with F1. (row 12)
F14 [opt] S14: in the K1-halved line, also give the runner-up: "A4 3,88, A5 3,76". (row 21)
F15 [opt] S14/S18: *"G = syarat gugur, dinilai sebelum skor"* (G1–G3 and S42 are screens, not sub-criteria). (row 24)

## Already satisfied / no action
Rows 1, 2, 6, 8, 9, 10, 14, 17, 20, 25 Compliant (row 4, 12, 21 Compliant with optional F12–F14). N/A: 24, 26, 27.
