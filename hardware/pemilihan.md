# Pemilihan arsitektur dan board (B300)

Dibangkitkan dari `hardware/build/data.py` (make_sel.py); jangan diedit tangan.

Urutan keputusan mengikuti Pedoman 3.3.6 [4]: arsitektur dulu, komponen sesudahnya. Bobot kriteria berasal dari bobot
kebutuhan AHP B100 (CR 0,002) yang dibagikan ke kriteria menurut baris spesifikasi yang dicakup (gaya HoQ). Syarat gugur
dicek lebih dulu; alternatif yang gagal tidak diberi skor.

## 1. Kriteria dan bobot

| Kode | Kriteria | Spesifikasi yang dilayani | Bobot |
|---|---|---|---|
| K1 | Efek sinyal fisik dapat diukur | S07, S08, S09, S10, S11, S12, S13, S19, S20, S21 | 0,20 |
| K2 | Ketepatan waktu | S02, S03, S04, S05, S06, S16, S24 | 0,16 |
| K3 | Akurasi model dan skenario | S37, S38, S39, S01, S42, S43, S44, S45 | 0,28 |
| K4 | Pengoperasian mandiri dan rekaman | S22, S23, S25, S26, S27, S28, S29 | 0,09 |
| K5 | Fisik, daya, keselamatan | S30, S31, S32, S33, S34, S35, S36 | 0,13 |
| K6 | Kinerja kendali di perangkat keras | S14, S15, S40, S41, S17, S18 | 0,14 |

Syarat gugur:

- G1: Bukan perangkat lunak murni di PC (Pedoman 2, 3.3.1 [4])
- G2: Anggaran tunai ≤ Rp1,5 juta (B100 [1])
- G3: Tanpa laptop saat beroperasi (keputusan 18 Des. [3])

## 2. Alternatif arsitektur

Skala: 5 = memenuhi kolom Ideal; 4 = memenuhi TA dengan cadangan; 3 = memenuhi TA; 2 = hampir memenuhi TA; 1 = tidak memenuhi.

| Alt. | Arsitektur | G1 | G2 | G3 | K1 | K2 | K3 | K4 | K5 | K6 | Skor | Kekuatan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A1 | Simulasi di satu komputer (software-in-the-loop) | gagal | lulus | gagal | – | – | – | – | – | – | gugur | murah, cepat diubah |
| A2 | Satu board menjalankan kilang dan pengendali | lulus | lulus | lulus | 1 | 3 | 4 | 4 | 5 | 3 | 3,24 | paling ringkas dan hemat daya |
| A3 | Dua board, link analog fisik + digital | lulus | lulus | lulus | 5 | 4 | 4 | 4 | 4 | 4 | 4,20 | error konversi analog fisik dapat diukur dan diganggu |
| A4 | PLC industri sebagai pengendali + board kilang | lulus | gagal | lulus | – | – | – | – | – | – | gugur | realisme industri, I/O analog bersertifikat |
| A5 | Dua board, link digital saja | lulus | lulus | lulus | 2 | 4 | 4 | 4 | 4 | 4 | 3,60 | sederhana, tanpa kalibrasi analog |

**Hasil: A3, dua board, link analog fisik + digital (skor 4,20).** Analisis sensitivitas: bila bobot K1 dipotong setengah lalu
dinormalkan ulang: A2 3,49; A3 4,11; A5 3,78.

## 3. Board kilang

Syarat gugur: S01, waktu hitung model ≤ 10% periode hitung Δt (model berjalan real-time 1:1).

| Board | S01 | B0 | B1 | B2 | B3 | B4 | B5 | B6 | Skor | Dasar |
|---|---|---|---|---|---|---|---|---|---|---|
| Bobot | | 0,24 | 0,29 | 0,06 | 0,04 | 0,08 | 0,23 | 0,06 | | |
| Jetson Orin Nano Super Dev Kit (milik tim) | bersyarat: diukur di PoC | 5 | 5 | 2 | 3 | 5 | 4 | 3 | 4,38 | 6 inti 1,7 GHz, 7–25 W [20]; 100 × 79 mm [29]; nyala ≤ 60 s [ASUMSI] |
| Raspberry Pi 3 Model B (milik tim) | belum diukur | 2 | 3 | 3 | 4 | 5 | 4 | 4 | 3,24 | 4 inti 1,2 GHz, 1 GB; catu ≤ 2,5 A × 5 V = 12,5 W [19] |
| ESP32 kedua | gugur: memori tidak cukup | – | – | – | – | – | – | – | gugur | tanpa file system; 520 kB SRAM [17] |

Kriteria: B0 Akurasi model dinamik penuh; B1 Periode Δt/scan; B2 Daya; B3 Waktu nyala; B4 File konfigurasi, rekaman, ponsel; B5 I/O: I2C, UART, GPIO; B6 Ukuran. Angka B2, B3, B6: daya maks.: 5 ≤ 1 W, 4 ≤ 5 W, 3 ≤ 15 W, 2 ≤ 25 W, 1 > 25 W; nyala: 5 ≤ 5 s, 4 ≤ 30 s, 3 ≤ 60 s, 2 ≤ 120 s, 1 > 120 s; luas board: 5 ≤ 20 cm², 4 ≤ 50 cm², 3 ≤ 80 cm², 2 ≤ 120 cm², 1 > 120 cm².

**Hasil: Jetson Orin Nano Super Developer Kit sebagai board kilang (M2), bersyarat sampai S01 diukur di PoC.**
Raspberry Pi 3B dipakai hanya bila lulus S01. Daya Jetson (7–25 W [20]) masuk dalam S30 TA ≤ 30 W.

## 4. Board pengendali

| Board | B1 | B2 | B3 | B4 | B5 | B6 | Skor | Dasar |
|---|---|---|---|---|---|---|---|---|
| Bobot | 0,38 | 0,08 | 0,05 | 0,10 | 0,31 | 0,08 | | |
| ESP32-DevKitC V4 WROOM-32D (milik tim) | 5 | 5 | 5 | 3 | 4 | 5 | 4,49 | 2 inti hingga 240 MHz, FreeRTOS, scan deterministik; 0,3–0,5 W [17] |
| Raspberry Pi 3 Model B | 2 | 3 | 4 | 5 | 4 | 4 | 3,26 | Linux tanpa patch real-time: jitter tidak terjamin [ASUMSI] |
| Jetson Orin Nano | 2 | 2 | 3 | 5 | 4 | 3 | 3,05 | daya 7–25 W [20], Linux |

**Hasil: ESP32-DevKitC V4 WROOM-32D sebagai board pengendali (M3).**

## 5. Konverter terhadap S07 dan S08 (kolom TA)

| Pilihan | Datasheet | Hasil |
|---|---|---|
| ADC internal ESP32, 12 bit | ±60 mV pada 150–2.450 mV setelah kalibrasi (≈ 2,6%) [17] | gagal S07 |
| ADC luar 12 bit (ADS1015) | resolusi 2 mV pada ±4,096 V = 0,067% rentang | gagal S08 |
| ADC luar 16 bit, 4 masukan (ADS1115) | gain error 0,15% maks., INL 1 LSB, 0,125 mV/kode [15] | lulus (hitungan) |
| DAC internal ESP32, 8 bit | resolusi 13 mV = 0,43% rentang [17] | gagal S08 |
| DAC PWM + filter RC | ripple kecil berarti tunda filter besar; perlu filter orde 2 | hampir |
| DAC luar 12 bit, 4 keluaran (MCP4728) | tidak dijual di toko Indonesia; harus impor | gugur (harus impor) |
| DAC luar 12 bit, 1 keluaran per modul (MCP4725) | ±2% maks. sebelum kalibrasi 11 titik; 0,81 mV/kode; referensi = VDD 3,3 V [16] | lulus (hitungan) |

Gain error DAC MCP4725 (±2% maks.) melewati batas S07 sebelum kalibrasi; MCP4728 gugur karena hanya bisa dibeli lewat impor; tiap saluran dikalibrasi 11 titik per sesi.
Error sisa setelah kalibrasi adalah salah satu efek perangkat keras yang diukur alat uji.

## 6. Jenis sinyal

0–3,0 V di dalam sistem 3,3 V; 4–20 mA dicatat sebagai pengembangan kolom Ideal.

## Referensi
Lihat `hardware/spesifikasi.md`.
