## Draft 12: audit 03b_ahp (15 findings: 11 + 4 optional)
| ID | Sev | Finding (short) | Disposition | Draft-21 evidence / reason |
|---|---|---|---|---|
| F1 | Violation | S14 weight row sums to 0,99 | different | Weights re-derived instead of printing n/42: S17 "Bobot (AHP kebutuhan B100 × baris spesifikasi) \| 0,198 … 0,139 \| 1,000", method on S40 (HoQ 1/0 × AHP need weights). S40 also gives the count-only check "Dengan bobot = jumlah baris saja: A3 tetap teratas (4,22)" (verified: 45 rows, 10/7/8/7/7/6 → 4,222) |
| F2 | Gap | A3–A4 margin small; no "without K1" check | implemented | S17 "tanpa K1, A3 = A5 = 4,00: keunggulan A3 seluruhnya dari efek sinyal analog nyata"; K1 halved "A3 4,11, A5 3,78" (verified from data.py: 4,110 / 3,780) |
| F3 | Violation | Ratings not normalised per criterion | GAP | No normalisation and no footnote (grep "normalis": only the weight sentence on S40 "dinormalkan"). Scores stay raw 1–5 sums |
| F4 | Gap | S18 controller table has no weights row | implemented | S23 "Bobot \| 0,38 \| 0,08 \| 0,05 \| 0,10 \| 0,31 \| 0,08 \| 1,00" (HoQ-derived BW, not the old 0,25/0,20/…; reproduces 4,49/3,26/3,05) |
| F5 | Gap | No stated method for board weights | implemented | S23 "Bobot dari baris spesifikasi tiap kriteria (Lampiran B)"; S40 "Bobot papan … dihitung dengan cara yang sama dari baris S". The B-criterion → S-row map (e.g. B1 ← S03, S05, S06, S08; B0 ← S01, S02) is only in data.py BCRIT/PCRIT, not on a slide |
| F6 | Gap | No sensitivity on board tables | implemented | S23 "B0 dipotong setengah: Jetson tetap teratas" (verified ≈ 4,31 vs 3,42). Controller table has no sensitivity line; halving any single weight keeps ESP32 first (min 4,37 vs 3,55, computed) |
| F7 | Gap | 1–5 scale has no rubric on both tables | GAP | S17 has "Skala: 5 = memenuhi kolom Ideal; …"; S23 gives numeric bands only for B2, B3, B6, and nothing for B0, B1, B4, B5 |
| F8 | Gap | B2/B3/B6 and K5 rated subjectively | implemented | S23 "B2, B3, B6 dari angka: daya maks.: 5 ≤ 1 W …; nyala …; luas papan …" (scores checked against bands: consistent). S17 K5 (A2 5, A3 4, A5 4) is still a judgement, not derived from S39–S41 numbers |
| F9 | Gap | No min/x metric for minimised criteria | different | Banded numeric rubric (S23) instead of r = min(x)/x, which keeps one 1–5 scale across S17 and S23. Ratings come from datasheet numbers either way |
| F10 | Gap | B100 criteria unnamed; K-label clash | implemented | S5 "Kriteria: C1 economic loss 0,394; C2 data dan perhitungan 0,234; C3 implementasi dan penggunaan, C4 penanganan batas, C5 kemudahan pembuktian … CR ≈ 0,002" (renamed C1–C5 to avoid the clash; names match B100 rev. 2 Tabel 6) |
| F11 | Gap | B100 pairwise matrix not shown | implemented | S40 (Lampiran B) matrix "C1 \| 1 \| 2 \| 3 \| 3 \| 3 \| 0,394", "λmaks 5,010, CI 0,0025, CR 0,002". Checked against b100-002.pdf Tabel A6: identical. In Lampiran, not the recap |
| F12 | Optional | Weights fixed before rating A1–A5 | GAP | S17 notes "Bobot tidak dipilih bebas: bobot kebutuhan dari AHP B100" but do not say they were fixed before rating |
| F13 | Optional | Row counts per K | implemented | S40 "10 baris / 7 / 8 / 7 / 7 / 6" per K1–K6 |
| F14 | Optional | Give runner-up in K1-halved line | implemented | S17 "K1 dipotong setengah → A3 4,11, A5 3,78" (A4 gated out, so A5 is the runner-up) |
| F15 | Optional | G = screens before scoring | implemented | S17 "Syarat gugur G dinilai sebelum skor; yang gugur tidak diberi skor"; S23 "S04 = … syarat gugur" |

**Gaps:**
- F3: S17 footnote (option b): "Skor rubrik 1–5 tanpa normalisasi kolom; dengan normalisasi kolom (PPA03b) urutan tetap: A3 0,397 > A5 0,322 > A2 0,281." For S23, as speaker note or footnote: "Dengan normalisasi: papan kilang Jetson 0,575 > Pi 3B 0,425; pengendali ESP32 0,432 > Pi 3B 0,294 > Jetson 0,274." I computed these from the data.py weights (CW, PW, BW), normalising only over the alternatives that pass the gates. The values in the 03b digest (0,240 etc.) used the old weights and five alternatives and no longer apply.
- F7: S23, add under the tables "Skala B0, B1, B4, B5 sama dengan salindia 17: 5 = memenuhi kolom Ideal; 4 = memenuhi TA dengan cadangan; 3 = memenuhi TA; 2 = hampir; 1 = tidak memenuhi."
- F12 (optional): S17 notes, add "Bobot ditetapkan dari register S01–S45 dan AHP B100 sebelum A1–A5 dinilai."
- Residuals noted in implemented rows (optional fixes): S40, list the B-criterion → S-row map in one line ("B0 ← S01–S02; B1 ← S03, S05, S06, S08; B2 ← S39; B3 ← S32; B4 ← S31, S34; B5 ← S12–S14; B6 ← S40"). S23, add "Pengendali: tiap bobot dipotong setengah → ESP32 tetap teratas." S17 K5, derive the ratings from S39–S41, or say they are a judgement.
