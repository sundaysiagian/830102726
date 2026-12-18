# 12_washington — Draft 8 vs "25 Years of the Washington Accord" (IEA 2014; WA1–12, WK1–8, WP1–7, EA1–5). 37 items: Compliant 22, Gap 11, Violation 1, N/A 3.

(Slide = S n; "S41/S42/S34" in spec context = spec register rows.)

## Findings (gaps, violation, and every fix the audit proposes)

F1 [VIOLATION] S4 (vs S15, S20, S23, spec S41): S4 "Keselamatan" says "Hanya 5 V dan 3,3 V di dalam kotak", but S23 says 19 V, 5 V, 3,3 V inside and S15/S20 have a 19 V adaptor input → FIX: "Di dalam kotak hanya DC tegangan ekstra-rendah: 19 V (papan kilang), 5 V, 3,3 V; adaptor bersertifikat di luar kotak (S41 ≤ 20 V DC)". Use the same wording in the B200/B300 docs. (row 12, WA10/WA3; Detailed F1; p. 17)

F2 [Gap] S24: the core experiment (loss vs injected signal error) has no factor plan, sample size or analysis logic → FIX: new panel "Rancangan eksperimen kerugian": "Faktor: jenis gangguan sinyal (4, S23) × besar bias (0, ±1, ±3, ±5 % rentang) × skenario proses (3: air laut 6/9 °C, gas 103 %)." / "Respons: kerugian J − J* (USD/jam), pelanggaran batas (S18)." / "Ulangan: 3 per sel (S34); dilaporkan rerata ± simpangan; selisih dianggap nyata bila > 2× keterulangan." / "Acuan: kondisi tanpa injeksi pada perangkat yang sama, lalu v10 ideal." If too long: "faktorial parsial, dipilih di B400" plus the run count. (row 6, WA4; Detailed F2; p. 17)
 ⚠ CONFLICT: the notes say to focus on the control system rather than SOC, and cost is discussion only, not a spec. A primary response in USD/jam and the S34 ±5 USD/jam acceptance limit make cost the test target. Also "6/9 °C" is a fixed point (the notes ask for ranges, e.g. 8–10 °C), and seawater is a disturbance, not a CV. RESOLUTION: keep the DoE structure (factors × repetitions × mean ± spread, > 2× repeatability rule). Make the primary responses device and control metrics: CV tracking error, overshoot, settling time, constraint violations. Report J − J* only as a secondary, discussion-level output. Write the scenarios as disturbance ranges (air laut 8–10 °C).

F3 [Gap] S3: the five stakeholder groups share one need list (N1–N5), with nothing per group and no conflicts → FIX: mini-table "Pemangku kepentingan | Kebutuhan utama | Potensi konflik": Peneliti (Risvan Dirza, Ph.D.) | kesetiaan model, rekaman lengkap (N1, N5) | kesetiaan vs. biaya papan; Penilai (pembimbing, dosen TA) | perangkat keras nyata, spesifikasi terukur (Pedoman 3.3.1) | ruang lingkup vs. waktu 32 minggu; Pengajar/insinyur kendali | mudah dipasang, status jelas (N4) | kesederhanaan vs. jumlah saluran; Operator kilang | tidak dipakai untuk keputusan operasi | batas tegas, label konsep. Add "Validasi kebutuhan peneliti: menunggu jawaban (S29)." (row 28, WP6; Detailed F3; p. 19)
 ⚠ CONFLICT (minor): S3 belongs to the B100 recap (≤ 5 slides). RESOLUTION: put the table in place of the current list on S3. Add no slide.

F4 [Gap] S28: the 4 risks have no trigger, mitigation or owner → FIX: table "Risiko | Pemicu | Mitigasi | Pemilik": Waktu kirim PCB | pesanan > 2 minggu | pesan di minggu 1 EL4091; papan lubang sebagai cadangan; Galat penguatan DAC | > 1,25 % saat uji mandiri | kalibrasi 2 titik; ganti DAC cadangan; S42 tidak tercapai | < 10× waktu nyata | langkah 20 ms, mode daya 25 W, atau Pi 3B bila lulus; Validasi pengguna belum dijawab | tidak ada jawaban sebelum B400 | ajukan ke pembimbing akademik sebagai pengguna pengganti. Take owners from the team's own allocation; do not invent them. (row 33, EA4; Detailed F4; p. 19)
 ? CHECK: 1,25 % DAC threshold and "10× waktu nyata" must match the current spec register (data.py S42 etc.).

F5 [Gap] S27, S23: impact is given only in USD, with no end-of-life statement → FIX S27 "Cara membaca": "Setara ≈ X t bahan bakar gas dan ≈ Y t CO₂ per tahun pada 8.000 jam [dihitung dari harga bahan bakar dan CO₂ di v10]". Compute X and Y from the v10 cost coefficients, not by hand. FIX S23 HSE: "Akhir pakai: modul siap pakai dapat dilepas dan dipakai ulang; PCB dibuang sebagai limbah elektronik." (row 9, WA7 + row 21 WK7; Detailed F5; p. 17–18)
 ⚠ CONFLICT (minor): plant savings belong only in an end-of-deck discussion. RESOLUTION: keep S27 as the closing "diskusi dampak" slide, labelled an estimate, not a spec. ? CHECK: X and Y from the v10 coefficients.

F6 [Gap] S23: legal issues and responsibility are missing → FIX bullet: "Hukum dan tanggung jawab: data kilang hanya dari pustaka publik [9], [11], [28]; nama Hammerfest/Snøhvit hanya sebagai studi kasus, bukan data Equinor; hasil alat uji tidak bersertifikat dan bukan dasar keputusan operasi." (row 8, WA6 + row 21 WK7; Detailed F6; p. 17)
 ? CHECK: the plant data really come only from [9], [11], [28]. The P&ID is redrawn from a restricted Statoil drawing (CLAUDE.md), so "hanya pustaka publik" may not be strictly true. Word it accordingly.

F7 [Gap] S2, S7: the S2 literature claim cites only internal [1], [3], [9]; [11] and [28] are only in S32 → FIX S2: "Sumber: [1], [3], [9], [11], [28]" and "Studi SOC kilang MFC [11], [28] menganggap komposisi refrigeran tetap." Do this only if [11]/[28] support the claim; otherwise phrase it as the team's own finding with [9]. On S7 append [28] to "SOC robust". (rows 4, 18, 22; WA2, WK4, WK8; Detailed F7; p. 16, 18)
 ? CHECK: that [11] Jensen & Skogestad and [28] Verheyleweghen & Jäschke assume a fixed refrigerant composition (context/papers notes).

F8 [Gap] S9–S12: 22 of 42 spec rows are tagged [ASUMSI] with no stated basis → FIX S9 footer: "[ASUMSI] = nilai ditetapkan tim dari praktik umum alat uji; dasar tiap nilai di hardware/traceability.md dan diuji ulang di B400." Then make sure traceability.md holds the basis for all 22 rows. (row 4, WA2; Detailed F8)
 Note: consistent with the notes (loose TA targets). The basis can be "achievable prototype range", not an industry standard.

F9 [Gap] S26, S3: no owner per WBS task, and no names in the split of work → FIX: add column "PJ" to WBS A–L ("B", "Y", "B+Y"). On S3, change "Pembuat: tim (kendali dan perangkat; proses)" to name who covers each area. (row 11, WA9; Detailed F9; p. 17)

F10 [Gap] S28 or S23: the standards argument is missing (only IEC 61140) → FIX: "Standar terkait: IEC 61140 (SELV, dipakai); praktik FAT/HIL dan IEC 61131-3 (acuan perilaku pengendali, tidak disertifikasi); IEC 61326 EMC (di luar lingkup). Tidak ada standar yang mengatur pengukuran kerugian ekonomi struktur kendali pada perangkat nyata. Itulah celah yang diisi alat uji ini." (row 27, WP5; Detailed F10; p. 19)
 ? CHECK: the audit did not verify the scope of IEC 61131-3 or IEC 61326. ⚠ CONFLICT (minor): the notes say not to follow industry standards for targets. RESOLUTION: cite them as context and boundary only, not as targets. Reword the gap line toward the control system ("pengujian sistem kendali pada perangkat nyata") rather than economic loss.

F11 [Gap, low] S29: no learning needs stated → FIX: "Yang harus dipelajari tim di EL4091: pinmux dan perilaku waktu nyata Jetson, reduksi model ke langkah tetap, kalibrasi rantai analog." (row 14, WA12; Detailed F11; p. 17)

F12 [VIOLATION part] all slides, S9: speaker notes exist only on S1 (1 of 32); S42 is listed between S04 and S05 → FIX: notes for S2–S29 (at minimum S13–S28), each with the one sentence the presenter must say and the expected question. On S9, move S42 to S12 or add "(S42 ditambahkan setelah register S01–S41 dikunci)". (row 12, WA10; Detailed F12)

Optional fixes on compliant rows:
F13 [optional] S23: state that the honest-reporting labels are a deliberate ethical choice. (row 10, WA8)
F14 [optional] S31: say why the bench uses 0–3,0 V instead of 4–20 mA and what that leaves out. (row 20, WK6)
F15 [optional] S14: name the conflicting requirements in one line (cost vs PLC, analogue realism vs simplicity, Jetson speed vs power 26,2 W/30 W, ADC accuracy). (row 24, WP2)
F16 [optional] S6/S2: strengthen the "belum ada cara mengukur" novelty with literature (via F7). (row 26, WP4)

## Already satisfied / no action
Rows 1, 2, 3, 5 (apart from F1), 7, 10, 13, 15, 16 (statistics via F2), 17, 18 (via F7), 19, 20, 23, 24, 25, 26, 29, 30, 31, 32, 34. N/A: 35, 36, 37. Audit note: PDF p. 2 and p. 27 had no extractable text and were not visually checked.
