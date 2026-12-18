# Pemilihan arsitektur dan papan (B300)

Urutan keputusan mengikuti Pedoman 3.3.6 [4]: arsitektur dulu, komponen sesudahnya. Bobot kriteria tidak dipilih
bebas: bobot = bagian baris spesifikasi (hardware/spesifikasi.md) yang dilayani kriteria itu. Tiga syarat gugur dicek
lebih dulu; alternatif yang gagal tidak dinilai lanjut, tetapi skornya tetap ditampilkan agar terlihat apa yang hilang.

## 1. Kriteria dan bobot

| Kode | Kriteria | Spesifikasi yang dilayani | Bobot |
|---|---|---|---|
| K1 | Efek sinyal nyata dapat diukur | S09, S10, S11, S12, S13, S14, S23, S24, S25 | 0,22 |
| K2 | Ketepatan waktu | S04, S05, S06, S07, S08, S19, S22, S32 | 0,20 |
| K3 | Kesetiaan model dan skenario | S01, S02, S03, S26, S27, S28, S29 | 0,17 |
| K4 | Pengoperasian mandiri | S30, S31, S33, S34, S35, S40 | 0,15 |
| K5 | Daya, ukuran, massa, keselamatan | S36, S37, S38, S39, S41 | 0,12 |
| K6 | Kinerja kendali di perangkat | S15, S16, S17, S18, S20, S21 | 0,15 |

Syarat gugur:

- G1: Bukan perangkat lunak murni di PC (Pedoman 2, 3.3.1 [4])
- G2: Kas ≤ Rp1,5 juta (B100 [1])
- G3: Tanpa laptop saat beroperasi (keputusan 18 Des. [3])

## 2. Alternatif arsitektur

Skor 1 (buruk) sampai 5 (baik), dasar penilaian di kolom terakhir.

| Alt. | Arsitektur | G1 | G2 | G3 | K1 | K2 | K3 | K4 | K5 | K6 | Skor | Alasan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A1 | Simulasi di satu komputer (software-in-the-loop) | gagal | lulus | gagal | 1 | 3 | 5 | 5 | 3 | 3 | 3,20 | gagal G1 dan G3; efek ADC, kabel, dan jitter tidak ada |
| A2 | Satu papan menjalankan kilang dan pengendali | lulus | lulus | lulus | 1 | 3 | 4 | 4 | 5 | 3 | 3,12 | tanpa rantai sinyal; kedua tugas berebut prosesor yang sama |
| A3 | Dua papan, tautan analog nyata + digital | lulus | lulus | lulus | 5 | 4 | 4 | 4 | 4 | 4 | 4,22 | rantai sinyal nyata dapat diukur dan diganggu; kilang dan pengendali terpisah |
| A4 | PLC industri sebagai pengendali + papan kilang | lulus | gagal | lulus | 5 | 5 | 4 | 3 | 3 | 3 | 4,00 | gagal G2: PLC dengan I/O analog di atas batas kas [ASUMSI]; matriks c = Hy dan logika daerah lebih sulit |
| A5 | Dua papan, tautan digital saja | lulus | lulus | lulus | 2 | 4 | 4 | 4 | 4 | 4 | 3,56 | hanya gangguan tingkat bingkai; tidak ada galat konversi analog |

**Hasil: A3, dua papan dengan tautan analog nyata ditambah tautan digital (skor 4,22).** A4 (PLC) mendekati
(4,00) tetapi gagal batas kas. A5 kehilangan satu-satunya hal yang tidak dapat ditiru perangkat lunak: galat konversi
dan gangguan pada kabel analog. Kepekaan: bila bobot K1 dipotong setengah lalu dinormalkan ulang, A3 tetap teratas
(A3 4,12; A4 3,88; A5 3,75).

## 3. Papan kilang

Bobot B1–B6 [ASUMSI] diurutkan dari bobot kelompok spesifikasi di atas.

| Papan | B1 | B2 | B3 | B4 | B5 | B6 | Skor | Catatan |
|---|---|---|---|---|---|---|---|---|
| Bobot | 0,25 | 0,20 | 0,15 | 0,15 | 0,15 | 0,10 | | |
| Raspberry Pi 3 Model B (milik tim) | 4 | 4 | 4 | 5 | 4 | 4 | 4,15 | 4 inti 1,2 GHz, 1 GB [19]; catu 5 V hingga 2,5 A [19] |
| Jetson Orin Nano (milik tim) | 5 | 1 | 3 | 5 | 4 | 3 | 3,55 | 7–25 W [20]: satu papan saja dapat melampaui S36 ideal |
| Papan Raspberry Pi kecil (milik tim, model belum pasti) | 3 | 5 | 4 | 4 | 4 | 5 | 4,05 | model perlu dipastikan GOY |
| ESP32 kedua | 2 | 5 | 5 | 2 | 4 | 5 | 3,65 | tanpa sistem berkas dan server web yang memadai untuk tabel model |

Kriteria: B1 Waktu langkah/pindai (S04, S05, S06); B2 Daya (S36); B3 Waktu nyala (S31); B4 Berkas konfigurasi dan halaman ponsel (S30); B5 I/O: I2C, UART, GPIO (S11–S13); B6 Ukuran (S37).

**Hasil: Raspberry Pi 3 Model B sebagai papan kilang.** Model di papan berupa tabel dari v10 ditambah dinamika orde-1,
sehingga daya komputasi Jetson tidak diperlukan, sedangkan dayanya (7–25 W [20]) memakan sebagian besar batas S36.
Jetson dipakai di luar alat uji untuk menjalankan v10 sebagai pemeriksa silang (sasaran tambahan). Papan Raspberry Pi kecil
dapat menggantikan Pi 3B bila modelnya punya Wi-Fi dan ≥ 512 MB RAM: model papan itu perlu dipastikan GOY.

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
