# Pemilihan arsitektur dan papan (B300)

Urutan keputusan mengikuti Pedoman 3.3.6 [4]: arsitektur dulu, komponen sesudahnya. Bobot kriteria tidak dipilih
bebas: bobot = bagian baris spesifikasi (hardware/spesifikasi.md) yang dilayani kriteria itu. Tiga syarat gugur dicek
lebih dulu; alternatif yang gagal tidak dinilai lanjut, tetapi skornya tetap ditampilkan agar terlihat apa yang hilang.

## 1. Kriteria dan bobot

| Kode | Kriteria | Spesifikasi yang dilayani | Bobot |
|---|---|---|---|
| K1 | Efek sinyal nyata dapat diukur | S09, S10, S11, S12, S13, S14, S23, S24, S25 | 0,21 |
| K2 | Ketepatan waktu | S04, S05, S06, S07, S08, S19, S22, S32 | 0,19 |
| K3 | Kesetiaan model dan skenario | S01, S02, S03, S42, S26, S27, S28, S29 | 0,19 |
| K4 | Pengoperasian mandiri | S30, S31, S33, S34, S35, S40 | 0,14 |
| K5 | Daya, ukuran, massa, keselamatan | S36, S37, S38, S39, S41 | 0,12 |
| K6 | Kinerja kendali di perangkat | S15, S16, S17, S18, S20, S21 | 0,14 |

Syarat gugur:

- G1: Bukan perangkat lunak murni di PC (Pedoman 2, 3.3.1 [4])
- G2: Kas ≤ Rp1,5 juta (B100 [1])
- G3: Tanpa laptop saat beroperasi (keputusan 18 Des. [3])

## 2. Alternatif arsitektur

Skor 1 (buruk) sampai 5 (baik), dasar penilaian di kolom terakhir.

| Alt. | Arsitektur | G1 | G2 | G3 | K1 | K2 | K3 | K4 | K5 | K6 | Skor | Alasan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A1 | Simulasi di satu komputer (software-in-the-loop) | gagal | lulus | gagal | 1 | 3 | 5 | 5 | 3 | 3 | 3,24 | gagal G1 dan G3; efek ADC, kabel, dan jitter tidak ada |
| A2 | Satu papan menjalankan kilang dan pengendali | lulus | lulus | lulus | 1 | 3 | 4 | 4 | 5 | 3 | 3,14 | tanpa rantai sinyal; kedua tugas berebut prosesor yang sama |
| A3 | Dua papan, tautan analog nyata + digital | lulus | lulus | lulus | 5 | 4 | 4 | 4 | 4 | 4 | 4,21 | rantai sinyal nyata dapat diukur dan diganggu; kilang dan pengendali terpisah |
| A4 | PLC industri sebagai pengendali + papan kilang | lulus | gagal | lulus | 5 | 5 | 4 | 3 | 3 | 3 | 4,00 | gagal G2: PLC dengan I/O analog di atas batas kas [ASUMSI]; matriks c = Hy dan logika daerah lebih sulit |
| A5 | Dua papan, tautan digital saja | lulus | lulus | lulus | 2 | 4 | 4 | 4 | 4 | 4 | 3,57 | hanya gangguan tingkat bingkai; tidak ada galat konversi analog |

**Hasil: A3, dua papan dengan tautan analog nyata ditambah tautan digital (skor 4,21).** A4 (PLC) mendekati
(4,00) tetapi gagal batas kas. A5 kehilangan satu-satunya hal yang tidak dapat ditiru perangkat lunak: galat konversi
dan gangguan pada kabel analog. Kepekaan: bila bobot K1 dipotong setengah lalu dinormalkan ulang, A3 tetap teratas
(A3 4,12; A4 3,88; A5 3,76).

## 3. Papan kilang

Syarat gugur: S42, model dinamik ≥ 10× waktu nyata pada langkah S04. Bobot B0–B6 [ASUMSI].

| Papan | S42 | B0 | B1 | B2 | B3 | B4 | B5 | B6 | Skor | Catatan |
|---|---|---|---|---|---|---|---|---|---|---|
| Bobot | | 0,30 | 0,20 | 0,10 | 0,10 | 0,10 | 0,10 | 0,10 | | |
| Jetson Orin Nano Super Developer Kit (milik tim) | lulus [ASUMSI, diukur] | 5 | 5 | 2 | 3 | 5 | 4 | 3 | 4,20 | 6 inti CPU 1,7 GHz, 102 GB/s, 7–25 W [20]; 100 × 79 × 21 mm [29] |
| Raspberry Pi 3 Model B (milik tim) | belum diukur | 2 | 3 | 4 | 4 | 5 | 4 | 4 | 3,30 | 4 inti 1,2 GHz, 1 GB [19]; dipakai hanya bila lulus S42 |
| Papan Raspberry Pi kecil (milik tim, model belum pasti) | belum diukur | 1 | 2 | 5 | 4 | 4 | 4 | 5 | 2,90 | model perlu dipastikan GOY |
| ESP32 kedua | gagal | 1 | 2 | 5 | 5 | 2 | 4 | 5 | 2,80 | tanpa sistem berkas; memori tidak cukup untuk model dinamik penuh |

Kriteria: B0 Kesetiaan model: model dinamik penuh (S01–S03, S42); B1 Waktu langkah/pindai (S04, S05, S06); B2 Daya (S36); B3 Waktu nyala (S31); B4 Berkas konfigurasi dan halaman ponsel (S30); B5 I/O: I2C, UART, GPIO (S11–S13); B6 Ukuran (S37).

**Hasil: Jetson Orin Nano Super Developer Kit sebagai papan kilang (M2).** Papan kilang menjalankan model dinamik
mendekati ideal (bukan tabel), sehingga kesetiaan model menjadi kriteria terberat dan S42 (≥ 10× waktu nyata) menjadi
syarat gugur. Hanya Jetson yang diperkirakan lulus; angka ini dipastikan dengan mengukur model dinamik di papan.
Raspberry Pi 3B menjadi alternatif hanya bila model dinamik memenuhi S42 di papan itu. Daya Jetson (7–25 W [20])
masuk dalam S36 TA ≤ 30 W; S36 Ideal ≤ 20 W terpenuhi pada mode 15 W. Model papan Raspberry Pi kecil perlu dipastikan GOY.

## 4. Papan pengendali

| Papan | B1 | B2 | B3 | B4 | B5 | B6 | Skor | Catatan |
|---|---|---|---|---|---|---|---|---|
| ESP32-DevKitC V4 WROOM-32D (milik tim) | 5 | 5 | 5 | 3 | 4 | 5 | 4,55 | 2 inti hingga 240 MHz, UART hingga 5 MBaud [17]; FreeRTOS, pindai deterministik |
| Raspberry Pi 3 Model B | 2 | 4 | 4 | 5 | 4 | 4 | 3,65 | Linux tanpa patch waktu-nyata: jitter tidak terjamin [ASUMSI] |
| Jetson Orin Nano | 2 | 1 | 3 | 5 | 4 | 3 | 2,80 | daya 7–25 W [20], Linux |

**Hasil: ESP32-DevKitC V4 WROOM-32D sebagai pengendali**, sama dengan B300-001. Satu inti menjalankan siklus kendali,
inti lain menangani tampilan dan tautan.

## 5. Konverter: ADC internal ESP32 tidak memenuhi S09

| Pilihan | Angka lembar data | Terhadap S09 (≤ 0,5 % rentang) |
|---|---|---|
| ADC internal ESP32, 12 bit | galat total setelah kalibrasi ±60 mV pada 150–2.450 mV (≈ 2,6 % rentang); DNL ±7, INL ±12 LSB [17] | gagal |
| ADC luar 16 bit, 4 masukan (ADS1115) | galat penguatan 0,01 % tipikal, 0,15 % maksimum; INL 1 LSB; ofset ±3 LSB [15] | lulus dengan cadangan |
| DAC luar 12 bit, 4 keluaran (MCP4728) | galat penguatan ±1,25 % FSR maks, ofset 20 mV maks; INL ±13 LSB maks [16] | lulus hanya setelah kalibrasi 2 titik per saluran |
| DAC internal ESP32, 8 bit, 2 keluaran | resolusi 1/256 = 0,39 % [17] | resolusi saja hampir menghabiskan S09 |

Karena galat penguatan DAC melebihi S09, setiap saluran dikalibrasi 2 titik saat nyala: papan kilang mengirim 10 % dan 90 %
rentang, pengendali membaca dengan ADC 16 bit, dan koefisien koreksi disimpan bersama konfigurasi. Inilah salah satu
efek perangkat keras yang diukur alat uji: galat sisa setelah kalibrasi.

## 6. Jenis sinyal

Dasar: 0–3,0 V di dalam sistem 3,3 V. Batas atas 3,0 V memberi ruang +10 % untuk bias yang
disuntikkan (S25) tanpa melewati batas masukan ADC (VDD + 0,3 V [15]). Sasaran tambahan: 4–20 mA, seperti pemancar lapangan.
Keputusan ini perlu dikonfirmasi GOY.

## Referensi
Lihat `hardware/spesifikasi.md`.
