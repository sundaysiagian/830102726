# 00 — B100 digest (source for B200 traceability)

Copied 15 Dec 2026 from the claude.ai Project note `claude/b200-notes/00_B100_digest.md` (written 30 Oct 2026).
Sources read then: `W9\B100-TA2627.01.038_word_revisi_2.docx` (Rev. 2, 29 Okt 2026), `W9\B100-TA2627.01.038_powerpoint_revisi_2.pdf` (39 pp), `W9\Context\W8_reference\9_Fixes\B200_batas_studi_spesifikasi_draf.tex`, project note `risvan-response-2026-10-29.md`. Section numbers are B100 Word section numbers (Word "Lampiran 3.3" = Tabel A3–A5). Submitted PDF: `submissions/b100-002.pdf`.

## 1. Cover / document-control facts
- Judul: **"Variabel Kendali untuk Operasi Optimal pada Kilang LNG Berjenjang dengan Fluida Campuran"** (cover prefix "TUGAS AKHIR TEKNIK ELEKTRO:"). Short name on slides: "LNG Control".
- Nomor dokumen B100: **B100-TA2627.01.038**. Team code on slides: TA262701038.
- Pengusul: Bennaya Jonathan Raja Partogi Siagian — Mahasiswa / 13223099; Gregorius Yoga Robianto — Mahasiswa / 13223010. Pembimbing: Nur Ahmadi, Ph.D.; Anggera Bayuwindra, Ph.D.; Risvan Dirza, Ph.D. (the last is also the named prototype user/domain assessor).
- B100 cover dates: Tanggal Penerbitan 29 Oktober 2026, signature dates 30 Oktober 2026; "Jumlah Halaman" left blank.
- Revision history in B100 (Draf 3 → Draf 4 → Rev 1 → Rev 2) uses "Draf/Revisi n, tanggal, Tim TA". B200 template uses "Versi, Tgl, Oleh".

## 2. Problem, needs, objectives (verbatim anchors)
Pernyataan masalah: "Ketika kondisi gas umpan, suhu air laut, dan batas daya listrik berubah, operasi pendingin MFC di Hammerfest LNG menjauh dari *optimum*. Studi kendali MFC yang ada, termasuk SOC, menganggap komposisi refrigeran tetap selama operasi…" Submasalah P1–P5.

**Needs (B100 §2.1.4, Kano category):**
- **N1 Kinerja ekonomi (kinerja).** Biaya operasi tetap dekat nilai terbaik ketika kondisi berubah, dibandingkan pada gangguan dan batas proses yang sama.
- **N2 Pemenuhan batas proses (dasar, syarat gugur).** Penyesuaian operasi selalu memenuhi batas daya, suhu, tekanan, dan fasa, baik pada kondisi tunak maupun selama transisi.
- **N3 Perintah tepat waktu (dasar, syarat gugur).** Perintah kendali tersedia sebelum tenggat pembaruan proses, berdasarkan data yang valid.
- **N4 Kemudahan penggunaan (dasar).** Status mudah dipahami, mode dapat dialihkan, dan kendali dapat diambil alih tanpa lonjakan perintah.
- **N5 Bukti kinerja (kinerja).** Konfigurasi dan hasil terekam cukup lengkap untuk memeriksa dan mengulang evaluasi.

**Tujuan proyek (§2.1.5):** "merancang dan membangun prototipe pengatur *setpoint* untuk pendingin MFC yang menjaga *economic loss* tetap kecil saat kondisi berubah, memenuhi batas proses, dan diuji pada model proses virtual yang terhubung ke perangkat kendali fisik." Objectives O1–O5 map 1:1 to P1–P5 and N1–N5 (Tabel 4). "angka target ditempatkan pada Lampiran 3.3 untuk dijabarkan pada B200."

## 3. Product characteristics (§2.2.1, Tabel 5)
- **F1 Penyesuaian operasi** — menghasilkan *setpoint* dari tujuan ekonomi saat kondisi berubah (N1)
- **F2 Pembatasan operasi** — membatasi perintah terhadap batas daya, suhu, tekanan, dan kondisi refrigeran (N2)
- **F3 Pembaruan perintah** — memproses data valid dan mengirim perintah sebelum tenggat (N3)
- **F4 Status dan mode** — menampilkan status, menerima perintah manual, beralih ke mode cadangan bila data gagal (N4)
- **F5 Perekaman hasil** — merekam konfigurasi, data, dan hasil pengujian (N5)

Extra: perkiraan *economic loss* ditampilkan terpisah dari siklus kendali (*exciter*). Minimum product form: komputer menjalankan model proses MFC virtual + perangkat kendali fisik (logika kendali + pembatas) + papan antarmuka rancangan tim. Implementation start in B100: Jetson Orin Nano (model) + ESP32 (kendali) via UART, "kecocokan model dan ketepatan waktu … belum diuji"; final components decided at B300.

## 4. Constraints (§2.1.3, §2.2.4, §2.3.1)
- Tim dua orang, 32 minggu efektif, **kas paling besar Rp1,5 juta** (planned Rp1,11 juta), tanpa akses data kilang → prototipe dengan model proses virtual dari literatur.
- Pedoman TA mensyaratkan produk memuat perancangan perangkat keras; simulasi saja tidak cukup.
- Proteksi kilang tetap independen; tegangan rendah, bukan sertifikasi keselamatan industri.
- Process limits: superheat isap ΔT_sup ≥ 10 K (+ *safety margin*, set in B200); LNG ≤ −155 °C; daya dan tekanan dalam batas.
- Model: academic, not Hammerfest data; numerical scatter ≈ 5 kW; SRK vs CoolProp up to 1,903 K; deterministic simulation; HIL not claimed real-time if simulation time ≠ physical time.
- Setpoint layer only; safety/stability by the base controllers.

## 5. Chosen solution and key design facts
S1 Penjadwalan *Setpoint* (AHP 0,243), **S2 Self-Optimizing Control (SOC) 0,403 — dipilih**, S3 Feedback RTO (0,353). Weights K1 0,394 / K2 0,234 / K3–K5 0,124; CR ≈ 0,002. SOC: *c* = *Hy* held at *c*_s by PI plus limiter; H and c_s computed offline (≤ once a year); **composition changed via add/remove ratio**. Mitigations (Tabel 8): rate limit on setpoint/composition, back-off above 10 K sized to sensor error, data older than 200 ms → backup mode (hold last valid setpoint), bumpless transfer + anti-windup. Process: three-cycle MFC (PRE, LIQ, SUB), 26 variables (12 active constraints, 1 feed rate, 13 for optimisation), after Jensen & Skogestad; feed 11 °C / 61,5 bar → LNG −155 °C / 55,1 bar.

## 6. Numeric targets in B100 (Lampiran, Tabel A3 "Spesifikasi awal")
"Angka pada lampiran ini merupakan usulan tim untuk dijabarkan pada B200 dan dapat direvisi bila bukti tidak mendukung."

| Kode | Fungsi/Need | Spesifikasi awal | Cara uji |
|---|---|---|---|
| SP1 | F1/N1 | Selisih energi per ton ≤ 2% terhadap hasil optimasi terbaik pada kondisi yang sama | Bandingkan pada produksi & gangguan sama; tunak dan peralihan dipisahkan |
| SP2 | F2/N2 | Daya dan tekanan dalam batas, LNG ≤ −155 °C, superheat isap ≥ 10 K + *safety margin* (ditetapkan di B200) | Catat setiap sampel, jumlah pelanggaran, jarak ke batas |
| SP3 | F3/N3 | Perintah terkirim ≤ 100 ms setelah data valid diterima | Uji perangkat fisik 1 jam pada beban komunikasi maksimum |
| SP4 | F4/N4 | Tampilan status diperbarui ≤ 1 s | Ukur jeda perubahan data → tampilan |
| SP5 | F4/N4 | Mode cadangan aktif ≤ 300 ms setelah data tidak valid (umur > 200 ms); peralihan manual tanpa lonjakan perintah | Uji data terlambat, paket salah, kabel lepas, perpindahan manual |
| SP6 | F5/N5 | Konfigurasi, data, hasil setiap uji tersimpan lengkap | Audit rekaman, ulangi kasus yang sama |
| SP7 | F5/N5 | Residu neraca massa ≤ 0,1% dan energi ≤ 1% pada kondisi tunak | Periksa neraca model tiap skenario |

Test design (Tabel A4): 27 conditions = seawater 4/7/11 °C × feed 90/100/110% × power limit 90/95/100%; 2 optimisations per condition → 54 comparisons; 3 control structures × 27 ≥ 81 control tests; uncertainty: UA ±10%, sensor error ±1% and ±5% of full range (±5% added after Monev 29 Okt), actuator response 0,5/1/2×. SP7 is a gate before economic results.

**Model evidence (Tabel A5, academic model, five-compressor shaft power) — composition re-optimisation:** nominal 12,740 → 12,457 MW (−283 kW, 2,22%); feed +3% 13,182 → 13,122 MW (−60 kW); heavier feed 12,464 → 12,452 MW (−12 kW, near numerical scatter); feed T +2 K inconclusive; seawater +2 K only re-optimised composition feasible (13,272 MW); 97% power cap: fixed composition fails, re-optimised feed 981,96 mol/s (−1,80%). Not controller evidence.

Economics (Mode A, illustrative): I = Rp100 juta, 5 years, i = 10%, p = Rp1 juta/MWh, OPEX +Rp10 juta/yr; break-even 36,38 MWh/yr. Prototype cash Rp1,11 juta (A1–A6); NRE total Rp37,41 juta; unit cost Rp5.082.000. Work plan Tabel A10: weeks 1–4 B200, 5–16 B300, 17–22 B400, 23–32 B500.

## 7. References to reuse
B100 has 37 references in order of appearance. Bearing on B200: [6] Jensen & Skogestad 2006; [7] Pedoman TA Capstone v2026_10 pp. 2–14; [11] Skogestad 2000; [12] Alstad et al. 2009; [21] Dieter & Schmidt 4th ed. (pp. 89–91, 282–291, 715–718, 882–891); [22] EL4090 Solution Determination; [29] Åström & Murray (bumpless/anti-windup); [37] EL4090 "Engineering specification & verification"; [27],[28] Jetson/ESP32 docs.

## 8. Inconsistencies noted on 30 Oct
1. The W8 draft (`B200_batas_studi_spesifikasi_draf`) uses other IDs (N1–N4, SC1–SC6); outdated relative to B100 Rev 2, ideas only.
2. F1–F5 (Tabel 5) must be reformatted as B200 Tabel 1.
3. SP2 has no numeric power/pressure limits; the safety margin is deferred to B200.
4. SP1's reference optimum (multistart count, tolerance) is not defined in B100. SP1's 2 % loss target is not the 2,22 % composition gain.
5. SP7 vs property mismatch (SRK vs CoolProp up to 1,903 K) and ≈ 5 kW scatter.
6. Timing targets (100/200/300 ms, 1 s) are team proposals, untested.
7. The Word file is authoritative over the slides for the SP table.
