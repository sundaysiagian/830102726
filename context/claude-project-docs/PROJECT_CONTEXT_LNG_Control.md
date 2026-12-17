# Project Context — LNG Control (EL4090 Capstone, TA2627.01.038)

> Ringkasan konteks proyek untuk dipakai di sesi/tool lain. Sumber: B100 Rev 2 (29 Okt 2026), catatan B200 (status 30 Okt 2026), handoff Pak Risvan (29–30 Okt 2026). Status di bawah adalah per tanggal sumber; cek ulang sebelum dipakai.

---

## 1. Identitas proyek

| Item | Isi |
|---|---|
| Judul | **Variabel Kendali untuk Operasi Optimal pada Kilang LNG Berjenjang dengan Fluida Campuran** |
| Nama pendek | LNG Control |
| Kode tim | TA262701038 |
| Dokumen | B100-TA2627.01.038 (Rev 2) → B200-TA2627.01.038-001 |
| Mata kuliah | EL4090 Proposal Proyek Akhir (Teknik Elektro ITB) |
| Pengusul | Bennaya Jonathan Raja Partogi Siagian (13223099) — sisi proses/kimia; Gregorius Yoga Robianto / GOY (13223010) — sisi kendali (optimasi/SOC) |
| Pembimbing | Nur Ahmadi, Ph.D.; Anggera Bayuwindra, Ph.D.; Risvan Dirza, Ph.D. (pembimbing industri, juga *user*/penilai domain prototipe) |
| Penilai Monev | Pak Rahmat |
| Folder lokal | `D:\ITB\Semester 7\Akademik\EL4090 - Proposal Proyek Akhir` (subfolder W3–W10, `PPT Edunex`, `Markdown transcription`, dll.) |

**Catatan gaya untuk Pak Risvan:** sangat sibuk, mau cepat dan to-the-point, persis sesuai yang diminta; lebih menghargai hasil profit dan potongan kode daripada detail flowsheet.

---

## 2. Masalah, needs, tujuan

**Pernyataan masalah:** Ketika kondisi gas umpan, suhu air laut, dan batas daya listrik berubah, operasi pendingin MFC (Mixed Fluid Cascade) di Hammerfest LNG menjauh dari optimum. Studi kendali MFC yang ada (termasuk SOC) menganggap komposisi refrigeran tetap. Submasalah P1–P5.

**Tujuan:** merancang dan membangun prototipe pengatur *setpoint* untuk pendingin MFC yang menjaga *economic loss* kecil saat kondisi berubah, memenuhi batas proses, dan diuji pada model proses virtual yang terhubung ke perangkat kendali fisik. O1–O5 ↔ P1–P5 ↔ N1–N5.

| Need | Isi | Kategori Kano |
|---|---|---|
| N1 Kinerja ekonomi | Biaya operasi tetap dekat optimum saat kondisi berubah | kinerja |
| N2 Pemenuhan batas proses | Selalu memenuhi batas daya, suhu, tekanan, fasa (tunak & transisi) | dasar, syarat gugur |
| N3 Perintah tepat waktu | Perintah tersedia sebelum tenggat, dari data valid | dasar, syarat gugur |
| N4 Kemudahan penggunaan | Status jelas, mode bisa dialihkan, ambil alih manual tanpa lonjakan | dasar |
| N5 Bukti kinerja | Konfigurasi & hasil terekam untuk diperiksa/diulang | kinerja |

**Karakteristik produk (F1–F5):** F1 Penyesuaian operasi · F2 Pembatasan operasi · F3 Pembaruan perintah · F4 Status dan mode · F5 Perekaman hasil. Fitur *exciter*: estimasi *economic loss* ditampilkan terpisah dari siklus kendali.

---

## 3. Solusi terpilih

- Tiga konsep dibandingkan dengan AHP: S1 Penjadwalan *Setpoint* (0,243), **S2 Self-Optimizing Control (SOC) 0,403 — dipilih**, S3 Feedback RTO (0,353).
- Bobot kriteria K1 0,394 / K2 0,234 / K3–K5 0,124; CR ≈ 0,002. S3 menyalip S2 hanya jika K1 > 0,4885 atau K4 > 0,2553.
- SOC: *c* = *Hy* dijaga di *c*ₛ oleh PI + limiter; H dan *c*ₛ dihitung offline (diulang ≤ 1×/tahun); komposisi diubah lewat rasio tambah/buang refrigeran.
- Mitigasi: rate limit setpoint/komposisi; back-off di atas 10 K sesuai galat sensor; data > 200 ms → mode cadangan (tahan setpoint valid terakhir); bumpless transfer + anti-windup.
- Proses: MFC tiga siklus (PRE, LIQ, SUB), 26 variabel (12 untuk batas aktif, 1 laju umpan, 13 untuk optimasi), model mengikuti Jensen & Skogestad. Umpan 11 °C / 61,5 bar → LNG −155 °C / 55,1 bar.
- Bentuk produk minimum: komputer menjalankan model MFC virtual + perangkat kendali fisik (logika kendali + pembatas) + papan antarmuka rancangan tim. Implementasi awal: Jetson Orin Nano (model) + ESP32 (kendali) via UART — **komponen final diputuskan di B300**; timing belum diuji.

---

## 4. Konstrain

- Tim 2 orang, 32 minggu efektif, kas ≤ **Rp1,5 juta** (rencana Rp1,11 juta); tanpa data kilang → model virtual dari literatur.
- Pedoman TA: produk wajib memuat perancangan perangkat keras; simulasi saja tidak cukup.
- Proteksi kilang tetap independen; tegangan rendah; bukan sertifikasi keselamatan industri.
- Batas proses: superheat isap kompresor ≥ 10 K (+ *safety margin*); T_LNG ≤ −155 °C; daya & tekanan dalam batas.
- Model akademik (bukan data Hammerfest); sebaran numerik ≈ 5 kW; selisih properti SRK vs CoolProp s.d. 1,903 K; simulasi deterministik; HIL tidak diklaim real-time.
- Sistem hanya di lapisan *setpoint*; keselamatan/kestabilan dijaga pengendali dasar.

---

## 5. Spesifikasi (SP1–SP7, dari B100 Tabel A3 → dipakai di B200)

| Kode | Fungsi/Need | Spesifikasi | Cara uji |
|---|---|---|---|
| SP1 | F1/N1 | Selisih energi per ton ≤ 2% terhadap optimasi terbaik pada kondisi sama | Bandingkan pada produksi & gangguan sama; tunak dan peralihan dipisah |
| SP2 | F2/N2 | Daya & tekanan dalam batas, LNG ≤ −155 °C, superheat ≥ 10 K + margin | Catat tiap sampel, jumlah pelanggaran, jarak ke batas |
| SP3 | F3/N3 | Perintah terkirim ≤ 100 ms setelah data valid diterima | Uji perangkat fisik 1 jam, beban komunikasi maksimum |
| SP4 | F4/N4 | Tampilan status diperbarui ≤ 1 s | Ukur jeda data → tampilan |
| SP5 | F4/N4 | Mode cadangan aktif ≤ 300 ms setelah data invalid (umur > 200 ms); manual transfer tanpa lonjakan | Uji data terlambat, paket salah, kabel lepas, perpindahan manual |
| SP6 | F5/N5 | Konfigurasi, data, hasil tiap uji tersimpan lengkap | Audit rekaman, ulangi kasus |
| SP7 | F5/N5 | Residu neraca massa ≤ 0,1%, energi ≤ 1% (tunak) | Cek neraca tiap skenario; *gate* sebelum hasil ekonomi dinilai |

**Desain uji:** 27 kondisi = suhu air laut 4/7/11 °C × aliran umpan 90/100/110% × batas daya 90/95/100%; 54 perbandingan optimasi; ≥ 81 uji kendali (3 struktur × 27). Ketidakpastian: UA ±10%, galat sensor ±1% dan ±5% rentang penuh (±5% ditambahkan setelah Monev 29 Okt), respons aktuator 0,5/1/2× nominal. Verifikasi = sistem memenuhi SP; validasi = menjawab N1–N5 (pembimbing menjalankan skenario).

---

## 6. Bukti model & ekonomi

**Bukti model (B100 Tabel A5, daya poros 5 kompresor)** — bukan bukti kontroler:
- Nominal 12,740 → 12,457 MW (−283 kW, 2,22%) dengan re-optimasi komposisi
- Umpan +3%: −60 kW; umpan lebih berat: −12 kW (≈ sebaran numerik)
- Air laut +2 K: hanya komposisi re-optimasi yang feasible (13,272 MW)
- Batas daya 97%: komposisi tetap gagal; re-optimasi umpan 981,96 mol/s (−1,80%)

**Ekonomi B100 (Mode A, ilustratif):** I = Rp100 juta, 5 tahun, i = 10%, Rp1 juta/MWh, OPEX +Rp10 juta/tahun → break-even 36,38 MWh/tahun (≈ 0,038% dari 95.449 MWh/tahun). Kas prototipe Rp1,11 juta; NRE Rp37,41 juta; biaya unit Rp5.082.000.

**Ekonomi untuk Pak Risvan (29–30 Okt):** J = p_W·W_el − (p_LNG − p_feed)·E_LNG (bentuk PRICO Jensen & Skogestad). p_LNG €47,4/MWh, margin €8/MWh, p_el €25/MWh, 8000 jam/tahun. Profit nominal ≈ €6.742/jam. Selisih strategi komposisi €0,2–7,4/jam; rugi produksi pada batas daya 97% €118–121/jam. Break-even harga listrik ≈ €323/MWh → **Mode II (maksimasi produksi) yang relevan secara ekonomi**.

**Hasil stage 4 (air laut):**
- 4 °C: komposisi tetap 12,939 MW vs re-optimasi 12,893 MW (−46 kW, +€1,1/jam) → komposisi tetap cukup di musim dingin.
- 10 °C, batas daya 100%: tidak feasible di atas ~85% umpan untuk kedua strategi (penukar panas *pinch* karena tekanan & UA tetap) → tekanan perlu jadi DOF (keterbatasan model).
- Batas daya 97%, 5 °C: komposisi bebas lulus pada 98,20% umpan; komposisi tetap 98,06% (superheat sedikit < 10 K). Komposisi bebas +0,13% umpan ≈ €9,5/jam.
- Caveat yang harus disebut: 3 dari 5 koordinat komposisi nominal di tepi kotak ±0,01; tekanan tetap; SLSQP lokal; tunak; letdown di luar batas sistem (flash 8,4%).

---

## 7. Status dokumen

| Tahap | Status | Catatan |
|---|---|---|
| B100 | Rev 2 selesai (29 Okt 2026) | Word + PPT (39 slide). Word = sumber otoritatif |
| Tanggapan Pak Risvan | Draft 5 (12 slide) | PDF belum diekspor; generator di `W9\Risvan\builder\` |
| B200 | `B200-TA2627.01.038-001` ditulis di W10 (11 hlm) | Sudah dicek terhadap feedback EE Days 2025 (tema A–J) |
| B300–B500 | Belum | Rencana: minggu 1–4 B200, 5–16 B300, 17–22 B400, 23–32 B500 |

**Aturan penulisan B200:** spesifikasi tetap abstrak — tidak menyebut Jetson/ESP32/UART/AHP/CoolProp/SOC. Angka baru yang tidak ada di B100 ditandai `[PERLU KONFIRMASI]`.

---

## 8. Open items (`[PERLU KONFIRMASI]` di B200 — 13 sorotan)

1. Batas tekanan (bar)
2. Nilai *safety margin* M (K) untuk superheat
3. Batas bumpless (% rentang)
4. Jumlah titik multi-start untuk referensi optimum E_opt (draf W8 usul ≥ 10)
5. Jendela rata-rata kondisi tunak
6. Batas SP1 saat transien dan kasus ketidakpastian
7. n untuk uji SP4/SP5 (usul 10 → ≥ 74% keandalan pada 95%)
8. Dasar angka timing (100 ms, 200 ms, 1 s, 2%) — penguji akan tanya "kenapa?"
9. Apakah 300 ms = 200 + 100 ms memang dasar B100
10. SP7 terlalu ketat vs selisih properti 1,903 K?
11. Kriteria kecocokan model vs literatur (saat ini hanya "dilaporkan")
12. Nama & tanggal Diperiksa/Disetujui di cover
13. Logbook ≥ 3 pertemuan pembimbing per dokumen, ditandatangani sebelum minggu 16

**Inkonsistensi yang diketahui:** draf W8 (`B200_batas_studi_spesifikasi_draf.tex`) memakai penomoran lama (N1–N4, SC1–SC6) — hanya sumber ide, bukan ID. SP1 2% (target loss-ke-optimum) jangan dicampur dengan 2,22% (manfaat re-optimasi komposisi). Cover B100: terbit 29 Okt, tanda tangan 30 Okt, jumlah halaman kosong.

---

## 9. Referensi kunci

- [6] Jensen & Skogestad 2006 — model MFC, superheat 10 K, −155 °C
- [7] Pedoman TA Capstone v2026_10, hlm. 2–14
- [11] Skogestad 2000; [12] Alstad et al. 2009 — SOC
- [21] Dieter & Schmidt, *Engineering Design* 4th ed.
- [29] Åström & Murray — bumpless/anti-windup
- [22], [37] Materi EL4090: Solution Determination; Engineering Specification & Verification
- IEEE Std 1233-1998 (dipakai di B200)

## 10. Catatan proyek lain (di Project "B100-B200")

`claude/b200-notes/00`–`14` — digest B100, materi PPA01–PPA07, Dieter, Washington Accord, Pedoman TA, feedback EE Days 2025, status B200, final check. `claude/risvan-response-2026-10-29.md` — handoff tanggapan Pak Risvan.
