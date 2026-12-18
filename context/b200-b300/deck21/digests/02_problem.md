# Digest 02_problem
Audit AUDIT_02_ProblemFormulation, against PPA02 "Problem Formulation" (EL4090, 29 pp.). Counts as stated: 45 checked; Compliant 22, Gap 20, Violation 0, N/A 3.

## Findings (all 20 gaps)

F1 [Gap] S2, S27, S29: worth of problem shown only from v10 model (281,4 USD/jam); no confirmation "from a human perspective" (S29 "menunggu konfirmasi") → FIX: add user confirmation/quote (see F14). (row 6; p. 5)

F2 [Gap] S6, S29: no stakeholder interview/focus group/observation recorded (S6 notes are assessor feedback; S29 one emailed question) → FIX: state method, date, participant; S29 add one line "Metode: wawancara terstruktur / surel; peserta: pembimbing industri". (row 7, D2; p. 5)

F3 [Gap] S2, S31: supporting research thin; S31 names OTS and FAT without limitations → FIX: new slide "Penelitian pendukung" (or expand S31 Lampiran B), columns "Cara yang ada | Keterbatasan | Sumber"; rows: simulasi software-in-the-loop, simulator pelatihan operator, FAT / HIL komersial, studi SOC LNG ([11], [28]); limitations must be cited. (row 9, D4; p. 7–8) ⚠ CONFLICT: B100 recap ≤ 5 slides → put it in Lampiran (expand S31), not after S2. ? CHECK: each limitation needs a real citation.

F4 [Gap] S2, S6, S31: no explicit research conclusion → FIX: add "Kesimpulan: perangkat uji sudah ada, tetapi tidak ada yang mengukur kerugian ekonomi struktur SOC akibat perangkat kendali nyata dengan biaya sesuai TA." (row 10, D4; p. 8) ⚠ CONFLICT: frames the gap as economic loss of SOC; notes say focus on the control system, cost only as discussion → reword: "…tidak ada yang menguji struktur kendali pada perangkat kendali nyata dengan rantai sinyal analog dan gangguan sinyal, dengan biaya sesuai TA." Put in Lampiran.

F5 [Gap] S12, S20, S21, S32: Jetson adaptor 19 V 45 W and size 100 × 79 × 21 mm cite retailer [29] Core Electronics → FIX: cite NVIDIA's own spec/datasheet ([20] or official kit datasheet); keep [29] as backup only. Shop prices [22]–[24] are fine. (row 12, D8; p. 7) ? CHECK: confirm 19 V/45 W and 100 × 79 × 21 mm in the NVIDIA document.

F6 [Gap] S3, S26: no maintainer after project, no owner per subsystem M2–M6 → FIX: add "Perawat alat setelah TA: … (laboratorium / pembimbing industri)"; owner column in WBS S26 or initials on M2–M6 (S15). (row 16, D5; p. 9)

F7 [Gap] S2, S4: "Di mana" says where the bench sits, not where the problem occurs; no environmental implications → FIX: "Pada tahap perancangan struktur kendali, sebelum diterapkan ke DCS kilang Hammerfest; alat uji dipakai di meja lab (suhu ruang, tanpa sambungan kilang)." + "→ kotak tertutup, tegangan rendah, berlabel konsep". (row 17, D5; p. 10, 15)

F8 [Gap] S2: "Mengapa" gives size of loss, not root cause → FIX: "Struktur SOC dirancang dengan model ideal; efek perangkat kendali (derau, resolusi, tunda, sensor gagal) tidak pernah diukur, hanya diasumsikan. Akibatnya, di v10 kerugian terburuk naik dari 0,65 menjadi 281,4 USD/jam." (row 21, D5; p. 11, 17) ? CHECK: 0,65 / 281,4 USD/jam and 1,54 % J* against the v10 run. Keep in recap only.

F9 [Gap] S9–S12: rows S04, S14, S16, S20, S24, S35, S38, S40 cite only "[ASUMSI]" → FIX: one-line rationale per row (speaker notes or shared footnote), e.g. "S16 ≤ 1,2: waktu tunak alat uji boleh 20 % lebih lambat agar perbandingan kerugian tetap pada kondisi tunak yang sama."; derive where possible, e.g. "S04 ≤ 10 ms dari S05 pindai 100 ms, sepuluh langkah model per pindai". (row 22, D6; p. 11) Justify, do not tighten.

F10 [Gap] S2, S31: "Bagaimana" row is a metric; no current-vs-ideal pair → FIX: "Sekarang: galat perangkat diasumsikan di simulasi. Ideal: kerugian diukur pada perangkat kendali nyata dengan gangguan sinyal terkendali." (row 23, D5; p. 11, 18) Suggest "Ideal: … kinerja struktur kendali diukur pada perangkat…" to keep control-system focus.

F11 [Gap] S4, S23: p. 12 aspects missing: security, welfare, social, culture, global, sustainability → FIX (compact row/footnote on S23): Keamanan: Wi-Fi AP berkata sandi, halaman hanya-baca, hash konfigurasi (sudah dipakai untuk FAULT di S17); Kesejahteraan/sosial/budaya/global: "tidak berdampak langsung; alat luring dan berlabel konsep, tidak dipakai untuk keputusan operasi"; Keberlanjutan: papan milik tim dipakai ulang, tanpa baterai, komponen dapat dilepas dan dipakai ulang. (row 25, D7; p. 12) Keep to one row (≤ 5-slide recap).

F12 [Gap] S3, S6: no raw user statement (S3 quote from guideline, S6 from assessors) → FIX: box "Pernyataan pengguna (mentah)" on S3, 2–4 short quotes from the industry supervisor tagged [N1]…[N5], with date and channel (wawancara / surel); if none: "Belum ada pernyataan mentah; pertanyaan dikirim 18 Des. 2026, wawancara dijadwalkan …". (row 27, D2; p. 19, 26) ? CHECK: quotes must be real and verbatim; confirm send date.

F13 [Gap] S3, S25: N1–N5 flat list; S25 is a trace, not an objective tree → FIX: tree, root "Alat uji kerugian struktur SOC pada perangkat nyata"; primary N1 Kinerja ekonomi, N2 Pemenuhan batas, N3 Ketepatan waktu, N4 Kemudahan penggunaan, N5 Bukti kinerja; secondary e.g. N5: "konfigurasi terekam", "uji dapat diulang"; N4: "status jelas", "mode dapat dialihkan", "tanpa laptop". (row 29, D3; p. 19–20) ⚠ CONFLICT: root and N1 framed as SOC loss/economics; notes: focus on control system, not SOC, cost as discussion → root "Alat uji sistem kendali pada perangkat nyata", N1 e.g. "Kinerja kendali" (akurasi, overshoot, waktu tunak); put the tree in Lampiran to respect ≤ 5 recap slides.

F14 [Gap] S3: no primary/secondary split → FIX: as F13. (row 30, D3; p. 27)

F15 [Gap] S3, S5, S14, S18: no pairwise importance weights; S14 "bagian baris spesifikasi", S18 "[ASUMSI]", S5 AHP only B100 method criteria → FIX: column "Bobot (perbandingan berpasangan)" + CR on N1–N5; S14 weights K1–K6 mapped from N weights, add "Bobot dari perbandingan berpasangan kebutuhan (CR = …)", keep sensitivity sentence; S18 replace "Bobot [ASUMSI]" likewise or give the pairwise matrix in an appendix. (row 31, D3; p. 19, 21, 27) ? CHECK: CR must be computed (< 0,1) from an actual matrix.

F16 [Gap] S24, S29: review step not reported (problem validation "menunggu konfirmasi", expert review "direncanakan") → FIX: S24 "Validasi", row "Masalah": replace with outcome + date once the answer arrives; before B200 is final. (row 33, D2; p. 19)

F17 [Gap] S8: needs statement lacks supporting figure → FIX: add "Di model v10, galat ukur saja sudah menaikkan kerugian terburuk dari 0,65 menjadi 281,4 USD/jam (1,54 % J*); efek perangkat kendali nyata belum diketahui." (row 36, D1; p. 22, 24–25) ⚠ CONFLICT: puts plant cost in the B200 needs statement; notes: cost/savings only as discussion → keep the figure in the B100 recap (S2) and use a device-side anecdote in S8, or one short clause "(lihat S2)".

F18 [Gap] S8: needs statement lacks current limitation → FIX: add "Saat ini galat ukur dan galat perangkat hanya diasumsikan di simulasi." Full proposed need: "Dibutuhkan cara mengukur, sebelum struktur kendali dipakai di sistem kendali kilang, kerugian ekonomi struktur itu saat dijalankan perangkat kendali fisik dengan gangguan sinyal yang realistis." (row 37, D1; p. 22) ⚠ CONFLICT (mild): "kerugian ekonomi" → "kinerja struktur kendali (akurasi, tunda, overshoot)" to match control-system focus.

F19 [Gap] S8: no preliminary objectives incl. budget/time → FIX: "Sasaran awal: (1) kerugian terukur berulang dalam ±5 USD/jam; (2) gangguan sinyal dapat disuntikkan saat uji berjalan; (3) berjalan mandiri tanpa laptop; (4) kas ≤ Rp1,5 juta dan selesai dalam 32 minggu efektif." (row 40, D1; p. 23, 28) ⚠ CONFLICT: (1) is a plant-cost (USD/jam) target, hard to verify per notes → replace with a device metric, e.g. "(1) galat rantai sinyal analog dan waktu pindai dalam rentang spesifikasi TA". (4) budget/time is a project constraint (already in deck: Rp1.341.500 of Rp1.500.000; 2 orang, 32 minggu), not a price spec: OK. Shrink/move the "Termasuk / Bukan spesifikasi" table.

F20 [Gap] S8: objective lacks technical description → FIX: "Merancang alat uji hardware-in-the-loop dan prosedur ujinya: model kilang dinamik berjalan di satu papan tertanam, struktur SOC di papan pengendali terpisah, dihubungkan rantai sinyal analog nyata dan panel gangguan, untuk mengukur kerugian (USD/jam terhadap J*) akibat perangkat kendali dan rantai sinyalnya." (row 41, D1; p. 23) ⚠ CONFLICT: end clause is cost-centred and SOC-centred → "…model kilang sederhana di papan tertanam, sistem kendali di papan pengendali terpisah (perangkat keras), … untuk menguji kinerja sistem kendali (akurasi, tunda, overshoot) di bawah gangguan sinyal"; USD/jam only in closing discussion.

## Already satisfied / no action
Rows 1, 2, 3, 4, 8, 11, 13, 14, 15, 18, 19, 20, 24, 26, 28 (link N to raw quotes later), 32 (keep; weight source per F15), 34, 35 (optional "Dibutuhkan cara…"), 38 (optional: name design review/FAT), 39, 42, 43. N/A: 5 (optional pointer to B100), 44, 45.
