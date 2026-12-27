# Spesifikasi test bench SOC (B200)

Sumber tunggal tabel: `hardware/build/data.py` (dibangkitkan oleh `make_spec.py`; versi CSV: `hardware/spesifikasi.csv`).
Dasar keputusan: `context/decisions-2026-12-18-testbench.md` [3] dan catatan bimbingan 17 Des. [2].

## Apa yang dispesifikasikan

Produk TA adalah **test bench sistem kendali**: perangkat yang menjalankan model kilang dinamik mendekati ideal di satu
board dan struktur kendali self-optimizing control (SOC) di board lain; keduanya dihubungkan kabel sinyal fisik.
Spesifikasi di bawah menggambarkan perangkat itu (akurasi, waktu, kinerja kendali, ukuran, daya). Kerugian ekonomi
(SP1 lama) adalah keluaran yang diukur perangkat, bukan spesifikasi; perkiraannya ada di bagian akhir.

Aturan penulisan:
- satu baris, satu besaran, satu angka;
- kolom **TA** adalah angka yang diuji di alat uji pada B500; kolom **Ideal** adalah sasaran bila sumber daya
  tidak dibatasi (acuan untuk pengembangan lanjut bersama pembimbing industri);
- setiap angka bersumber atau diberi tanda [ASUMSI];
- tidak ada nama komponen (spesifikasi abstrak, Pedoman 3.3.5 [4]).

Istilah:
- **Rentang**: selisih nilai terbesar dan terkecil yang dapat dibawa satu saluran.
- **Nilai sebenarnya**: nilai di dalam model kilang di board, sebelum melewati saluran sinyal.
- **Kapasitas**: laju gas masuk tertinggi yang masih menghasilkan titik operasi yang memenuhi semua batas proses
  di model v10. Pada air laut 9 °C kapasitas itu sekitar 107,8% laju nominal; motor precooling mencapai batasnya
  mulai 104,0% [9, borders.json]. Angka 110% adalah kondisi uji overload yang ditetapkan tim di B100
  (Tabel A4) untuk menguji perilaku pengendali di atas kapasitas. Angka itu bukan permintaan dari kilang.
- **Suhu air laut** adalah gangguan (masukan skenario), bukan variabel yang dikendalikan.

## Register spesifikasi

### A. Waktu alat uji dan sistem kendali

| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |
|---|---|---|---|---|---|---|
| S01 | Waktu hitung model sebagai persen dari Δt (model berjalan real-time 1:1) | ≤ 10% | ≤ 5% | jalankan 1 jam waktu kilang pada beban penuh (log, Wi-Fi, injeksi aktif); ukur waktu hitung tiap Δt; pin uji + logic analyzer; lulus bila persentil 99 di bawah batas | keputusan tim 18 Des. [3]; syarat gugur board kilang | N3 |
| S02 | Periode scan nominal loop kendali (lapisan PI) | 100 ms | 50 ms | ukur selang antar-scan selama 1 jam; pin uji + logic analyzer; lulus bila rerata dalam ±1% nominal | θ terkecil 0,28 s [9]; Ts/2 = 0,05 s menambah 18% θ [14] | N3 |
| S03 | Jitter periode scan (persentil 99 |Ts − nominal|) | ≤ 10 ms | ≤ 1 ms | data S02; logic analyzer 24 MHz [24]; lulus bila persentil 99 di bawah batas | [ASUMSI] | N3 |
| S04 | Periode lapisan setpoint (c = Hy) dan kendali rasio | 1 s | 1 s | ukur selang pembaruan setpoint selama 1 jam; logic analyzer; lulus bila rerata dalam ±1%, jitter seperti S03 | τc lapisan atas ≥ 10 s, Ts = τc/10 [10] | N1 |
| S05 | Latensi sejak frame ukur valid diterima sampai perintah keluar | ≤ 100 ms | ≤ 20 ms | selisih timestamp frame ukur terakhir dan perintah pertama, 1 jam; logic analyzer; lulus bila maksimum di bawah batas | B100 SP3 [1] | N3 |
| S06 | Waktu sampai masuk BACKUP, sejak data mulai tidak valid | ≤ 300 ms | ≤ 250 ms | kabel putus, frame rusak, frame terlambat; 30 kali tiap jenis; logic analyzer; lulus bila semua di bawah batas | B100 SP5 [1] | N4 |

### B. Saluran sinyal

| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |
|---|---|---|---|---|---|---|
| S07 | Error total saluran ukur analog setelah kalibrasi | ≤ 1% rentang | ≤ 0,1% rentang | 11 titik 0–100% rentang tiap saluran; bandingkan nilai kirim dan nilai baca; multimeter 4½ digit + log; lulus bila semua titik di bawah batas | Ideal: setingkat akurasi acuan transmitter tekanan industri, 0,04% [25]; TA [ASUMSI] | N2 |
| S08 | Perubahan terkecil yang terbaca (resolusi) saluran ukur analog | ≤ 0,05% rentang | ≤ 0,002% rentang | naikkan nilai kirim satu kode; catat perubahan terkecil yang terbaca; log kode ADC 10 Hz + skrip; lulus bila perubahan terbaca ≤ batas | DAC 0,81 mV/kode [16], ADC 0,125 mV/kode [15] | N2 |
| S09 | Jumlah sinyal ukur yang melewati konversi analog fisik | ≥ 4 | ≥ 14 | uji tiap saluran dengan prosedur S07; daftar sinyal + log; lulus bila jumlah yang lulus S07 ≥ batas | Ideal: semua 14 sinyal batas [10] | N2 |
| S10 | Jumlah sinyal perintah yang melewati konversi analog fisik | ≥ 2 | ≥ 16 | uji tiap saluran dengan prosedur S13; daftar sinyal + log; lulus bila jumlah yang lulus S13 ≥ batas | Ideal: semua ≈ 16 setpoint [10] | N3 |
| S11 | Jumlah sinyal ukur yang sampai ke pengendali (analog + digital) | 31 | 31 | periksa isi tiap frame terhadap daftar sinyal; log + skrip; lulus bila 31 dari 31 | 17 pengukuran SOC + 14 sinyal batas [10] | N1 |
| S12 | Data ukur atau perintah hilang atau rusak tanpa injeksi gangguan | ≤ 0,1% | ≤ 0,01% | periksa nomor urut dan CRC ≥ 36.000 frame (1 jam, 10 Hz); log + skrip; lulus bila di bawah batas | [ASUMSI] | N3 |
| S13 | Error total saluran perintah analog setelah kalibrasi | ≤ 1% rentang | ≤ 0,1% rentang | 11 titik 0–100% tiap saluran perintah; multimeter 4½ digit + log; lulus bila semua titik di bawah batas | = S07 [ASUMSI] | N3 |

### C. Kinerja sistem kendali

| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |
|---|---|---|---|---|---|---|
| S14 | Overshoot CV pada perubahan setpoint (step) 5% rentang, tiap loop | ≤ 15% | ≤ 5% | step setpoint 5% rentang pada 5 loop suhu, diulang 3 kali; log CV 10 Hz + skrip; lulus bila semua loop di bawah batas | Ideal: [3]; TA [ASUMSI] | N2 |
| S15 | Settling time 2% di alat uji, dibanding simulasi acuan dengan PI yang sama | ≤ 120% | ≤ 105% | step yang sama dengan S14, di alat uji dan di simulasi acuan; log CV + skrip; lulus bila semua loop di bawah batas | [ASUMSI] | N1 |
| S16 | Waktu pindah daerah operasi setelah syaratnya terpenuhi | ≤ 3 s | ≤ 1 s | skenario yang melintasi batas daerah R1–R2, 10 kali; log mode dan daerah; lulus bila 10 dari 10 di bawah batas | daerah R1/R2 [9]; batas [3] | N2 |
| S17 | Perpindahan daerah yang keliru akibat noise, per jam (diamati ≥ 8 jam) | ≤ 1 | 0 | 8 jam pada titik dekat batas daerah, noise ukur nominal; log daerah 10 Hz + skrip; lulus bila di bawah batas | [ASUMSI] | N2 |
| S18 | Lonjakan perintah (bump) saat pindah AUTO ↔ MANUAL | ≤ 1% rentang | ≤ 0,1% rentang | 30 kali pindah mode tiap arah; log perintah 10 Hz + skrip; lulus bila semua di bawah batas | B100 SP5 [1]; TA [ASUMSI] | N4 |

### D. Injeksi gangguan sinyal

| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |
|---|---|---|---|---|---|---|
| S19 | Jenis gangguan sinyal yang dapat disuntikkan saat uji berjalan (bias, noise, kabel putus, valve macet) | ≥ 4 | ≥ 6 | suntikkan tiap jenis satu kali dan periksa jejaknya di log; log peristiwa + daftar periksa; lulus bila semua jenis tercatat | TA: [3]; Ideal + nilai beku dan tunda [ASUMSI] | N2 |
| S20 | Akurasi bias yang disuntikkan | ±1% rentang | ±0,1% rentang | 5 nilai bias; bandingkan nilai yang disetel dengan selisih bacaan; multimeter + log; lulus bila semua di dalam batas | = S07 [ASUMSI] | N2 |
| S21 | Rentang bias yang dapat disuntikkan | ±5% rentang | ±10% rentang | setel ke kedua ujung, ukur; multimeter; lulus bila kedua ujung tercapai tanpa saturasi | TA: Monev ±5% [1]; Ideal [ASUMSI] | N2 |

### E. Pengoperasian dan rekaman

| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |
|---|---|---|---|---|---|---|
| S22 | Waktu memuat konfigurasi struktur kendali baru, tanpa memprogram ulang | ≤ 5 menit | ≤ 1 menit | muat file baru; ukur waktu sampai uji pertama berjalan, 5 kali; stopwatch; lulus bila 5 dari 5 di bawah batas | [3] | N5 |
| S23 | Waktu nyala sampai siap uji (kedua layar menampilkan INIT selesai), tanpa komputer luar | ≤ 120 s | ≤ 60 s | nyalakan dari mati, 10 kali; stopwatch; lulus bila 10 dari 10 di bawah batas | [3]; waktu boot board kilang [ASUMSI] | N4 |
| S24 | Waktu pembaruan tampilan status | ≤ 1 s | ≤ 0,2 s | ubah mode; ukur jeda ke tampilan, 30 kali; logic analyzer; lulus bila semua di bawah batas | B100 SP4 [1] | N4 |
| S25 | Isian wajib di rekaman tiap uji (hash konfigurasi, skenario, CV/MV 10 Hz, event, indeks kinerja) | 5 dari 5 | 5 dari 5 | audit isi log tiap uji terhadap 5 isian wajib; skrip audit log; lulus bila 5 dari 5 pada semua uji | B100 SP6 [1] | N5 |
| S26 | Keterulangan CV steady state antar 3 percobaan (selisih terbesar terhadap rerata) | ≤ 1% rentang | ≤ 0,1% rentang | jalankan 3 skenario, masing-masing 3 kali, dengan seed noise tercatat; log + skrip; lulus bila semua di bawah batas | B100 SP6 [1]; batas [ASUMSI] | N5 |
| S27 | Error indeks kinerja di alat uji terhadap hitung ulang dari log | ≤ 1% | ≤ 0,1% | hitung ulang steady-state error, overshoot, dan J dari log dengan skrip terpisah; log + skrip; lulus bila semua uji di bawah batas | [ASUMSI] | N5 |
| S28 | Waktu pasang dari enclosure tertutup sampai mode AUTO tampil, oleh orang luar tim | ≤ 15 menit | ≤ 5 menit | 3 orang luar tim mengikuti kartu petunjuk; stopwatch; lulus bila 3 dari 3 di bawah batas | [ASUMSI] | N4 |
| S29 | Operasi kontinu tanpa FAULT, reset, atau kehilangan log | ≥ 8 jam | ≥ 24 jam | satu sesi tanpa henti dengan skenario berganti-ganti, log suhu board 1 Hz; log + skrip; lulus bila nol kejadian | [ASUMSI] | N5 |

### F. Fisik, daya, dan lingkungan

| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |
|---|---|---|---|---|---|---|
| S30 | Daya listrik total, dijumlah di semua masukan DC | ≤ 30 W | ≤ 20 W | ukur V × I tiap masukan DC saat boot, uji penuh, dan Wi-Fi aktif, 1 jam; meter daya DC; lulus bila maksimum di bawah batas | keputusan tim 18 Des. [3]; board kilang 7–25 W [20] | Batasan |
| S31 | Ukuran luar (p × l × t) | ≤ 350 × 250 × 120 mm | ≤ 300 × 200 × 80 mm | ukur enclosure tertutup; jangka sorong; lulus bila ketiga sisi di bawah batas | [ASUMSI] | Batasan |
| S32 | Massa tanpa adaptor | ≤ 2,5 kg | ≤ 1,5 kg | timbang; timbangan digital; lulus bila di bawah batas | [ASUMSI] | Batasan |
| S33 | Jumlah masukan catu DC dari luar enclosure | ≤ 2 | 1 | inspeksi + multimeter; inspeksi; lulus bila jumlah ≤ batas, alat berjalan 1 jam | B100 batasan tegangan rendah [1] | Batasan |
| S34 | Tegangan tertinggi di dalam enclosure | ≤ 20 V DC | ≤ 20 V DC | ukur semua titik di dalam enclosure; multimeter; lulus bila semua ≤ batas | tegangan ekstra-rendah (ELV ≤ 120 V DC) [27]; B100 tegangan rendah [1] | Batasan |
| S35 | Rentang suhu ruang tempat alat tetap memenuhi S01–S34 dan S37–S45 (non-condensing) | 20–30 °C | 15–35 °C | uji fungsi singkat pada kedua ujung rentang; termometer ruang + log; lulus bila fungsi lulus pada kedua ujung | [ASUMSI] | N5 |
| S36 | Kenaikan suhu udara di dalam enclosure pada daya maksimum | ≤ 15 K | ≤ 10 K | 1 jam pada mode daya tertinggi, enclosure tertutup; termokopel + log suhu board; lulus bila di bawah batas | perhitungan termal [30]; batas [ASUMSI] | N5 |

### G. Model kilang

| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |
|---|---|---|---|---|---|---|
| S37 | Error terbesar nilai steady-state CV dan MV model kilang dibanding v10, pada gangguan yang sama | ≤ 5% rentang | ≤ 1% rentang | 10 titik gangguan valid dari S43–S45; bandingkan nilai steady state model dengan v10; log model 10 Hz + file v10 + skrip; lulus bila 10 dari 10 titik di bawah batas | v10 [9]; batas [ASUMSI] | N1 |
| S38 | Selisih konstanta waktu tiap loop di model kilang dibanding model acuannya | ±20% | ±5% | uji step loop terbuka pada 8 loop; cocokkan ke model orde-1 + tunda; log model + skrip identifikasi; lulus bila 8 dari 8 loop di dalam batas | acuan τ 0,92–133,9 s, θ 0,28–3,97 s [9]; batas [ASUMSI] | N1 |
| S39 | Periode hitung model kilang (Δt) | ≤ 50 ms | ≤ 10 ms | catat timestamp tiap Δt selama 1 jam; konvergensi: ulangi dengan Δt 25 dan 12,5 ms, selisih CV ≤ 0,5% rentang; pin uji + logic analyzer; lulus bila persentil 99 di bawah batas | turunan dari S02 dan θ terkecil 0,28 s [9] | N3 |

### H. Kinerja di model kilang

| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |
|---|---|---|---|---|---|---|
| S40 | Steady-state error CV (nilai proses di model, bukan hasil baca ADC) | ≤ 1% rentang | ≤ 0,1% rentang | rerata 60 s setelah steady state, tiap loop; log nilai proses + skrip; lulus bila semua loop di bawah batas | = S07 [12] | N1 |
| S41 | Sampel nilai proses di model yang melewati batas proses, tanpa injeksi gangguan sinyal | 0 | 0 | periksa tiap sampel 10 Hz terhadap batas, 3 skenario × 30 menit; log model + skrip; lulus bila nol sampel | B100 SP2, syarat gugur [1] | N2 |
| S42 | Laju gas yang tercapai dibanding kapasitas maksimum model, saat permintaan melebihi kapasitas itu | ≥ 95% | ≥ 99% | permintaan 110% nominal (uji overload, ditetapkan tim di B100) pada air laut 8–9 °C; 3 kali; log model; lulus bila laju tercapai ≥ batas dan S41 = 0 | kapasitas maksimum ≈ 107,8% pada 9 °C [9 borders.json]; 110% dari B100 A4 [1] | N2 |

### I. Gangguan proses

| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |
|---|---|---|---|---|---|---|
| S43 | Rentang suhu air laut yang dapat dijalankan | 6–9 °C | 3–9 °C | skenario pada kedua ujung dan tengah rentang; log model 10 Hz + skrip; lulus bila kinerja kendali terhitung pada semua titik | Hammerfest 3–9 °C [21]; 3 °C tanpa optimum acuan valid di v10 [9] | N1 |
| S44 | Rentang laju gas masuk terhadap nominal | 100–103% | 90–110% | skenario pada kedua ujung rentang; log model 10 Hz + skrip; lulus bila kinerja kendali terhitung pada semua titik | himpunan D ±3%, −3% tanpa acuan valid [9]; Ideal B100 A4 [1] | N1 |
| S45 | Rentang fraksi nitrogen gas masuk | ±0,002 | ±0,005 | skenario pada kedua ujung rentang; log model 10 Hz + skrip; lulus bila kinerja kendali terhitung | TA: himpunan D [9]; Ideal [ASUMSI] | N1 |

## Perkiraan dampak (bukan spesifikasi)

Bagian ini memperkirakan nilai yang dapat ditunjukkan test bench. Angkanya berasal dari model v10, bukan dari kilang,
dan tidak diuji sebagai spesifikasi.

| Besaran | Nilai dari model | Sumber |
|---|---|---|
| Biaya terendah nominal J* | 18.219,95 USD/jam | [9] |
| Rugi SOC karena noise ukur, error instrumen | rerata 0,20, maksimum 0,65 USD/jam | [9] soc_robust_design |
| Rugi karena jarak aman (back-off) saja, error instrumen, T_LNG 0,4 K | maksimum 147,9 USD/jam (0,81%) | [9] |
| Rugi back-off + error ukur acak, T_LNG 0,4 K | maksimum 281,4 USD/jam (1,54%) | [9], decisions 16 Des. |
| Rugi total, tanda error acak, T_LNG 0,6 K | maksimum 417,2 USD/jam (2,29%) | [9], decisions 16 Des. |
| Selisih komposisi refrigeran optimum bersama | 163,25 USD/jam (0,90%) | [9], equipment/06 |

Cara membacanya: bila alat uji menunjukkan bahwa rantai sinyal fisik berperilaku seperti error T_LNG 0,6 K, bukan 0,4 K,
selisih kerugian terburuk sekitar 136 USD/jam. Pada 8.000 jam operasi per tahun [ASUMSI] itu setara ≈ 1,09 juta USD per
tahun. Angka ini ilustrasi skala, bukan klaim penghematan kilang.

## Referensi

- [1] Tim TA TA2627.01.038, Dokumen B100-TA2627.01.038 rev. 2, Prodi Teknik Elektro ITB, 30 Okt. 2026.
- [2] Catatan bimbingan 17 Des. 2026, presentasi B200–B300.
- [3] Keputusan tim 18 Des. 2026: produk berupa alat uji (context/decisions-2026-12-18-testbench.md).
- [4] Tim Tugas Akhir STEI ITB, Pedoman Pelaksanaan Tugas Akhir Capstone Design, Prodi Teknik Elektro ITB, Okt. 2026, subbab 2, 3.3.1, 3.3.4–3.3.6, 4.2, 5.4, 6.1, 7.2.
- [5] Tim Pengajar EL4090, PPA01 Introduction, 2026.
- [6] Tim Pengajar EL4090, PPA02 Problem Formulation, 2026, slide 24–25.
- [7] Tim Pengajar EL4090, PPA05 Engineering Specification and Verification, 2026.
- [8] Tim Pengajar EL4090, PPA03a/b Solution Determination dan AHP, 2026.
- [9] Tim TA, model kilang v10: model/v10/STATUS.md dan results/*.json (dynamics, borders, soc_robust_design), 16 Des. 2026.
- [10] Tim TA, Dokumen B200 rev. 002 dan B300 rev. 001, Prodi Teknik Elektro ITB, 16 Des. 2026.
- [11] J. B. Jensen dan S. Skogestad, Optimal operation of a mixed fluid cascade LNG plant, ESCAPE-16, 2006.
- [12] V. Alstad, S. Skogestad, E. S. Hori, Optimal measurement combinations as controlled variables, J. Process Control 19, 2009.
- [13] M. G. Jacobsen dan S. Skogestad, Active constraint regions for optimal operation, Ind. Eng. Chem. Res. 50, 2011.
- [14] S. Skogestad, Simple analytic rules for model reduction and PID controller tuning, J. Process Control 13, 2003.
- [15] Texas Instruments, ADS111x data sheet SBAS444E, Des. 2024 (laju 8–860 SPS; impedansi masukan common-mode 6 MΩ pada ±4,096 V).
- [16] Microchip, MCP4725 data sheet DS22039D (gain error ±2% FSR maks., offset 0,75% FSR maks., INL ±14,5 LSB maks., DNL ±0,75 LSB maks., drift gain −3 ppm/°C; referensi = VDD).
- [17] Espressif, ESP32 Series Datasheet, subbab 4.9 (Tabel 4-3, 4-4, 4-6) dan Tabel 5-4.
- [18] Espressif, ESP32-DevKitC V4 User Guide, docs.espressif.com.
- [19] Raspberry Pi Ltd, Raspberry Pi 3 Model B, halaman produk (4 inti 1,2 GHz, 1 GB, catu micro-USB hingga 2,5 A), diakses 18 Des. 2026.
- [20] NVIDIA, Jetson Orin Nano Developer Kit User Guide (daya 7–25 W); NVIDIA Technical Blog, “Jetson Orin Nano Developer Kit gets a super boost”, Des. 2024.
- [21] thinkstep AG, Greenhouse Gas Intensity of Natural Gas, 2017, hlm. 51.
- [22] Sirkuitku, layanan cetak PCB FR4 Rp1.200/cm², diakses 29 Okt. 2026.
- [23] CNC Store Bandung, ESP32-DevKitC V4 WROOM-32D Rp81.500, diakses 15 Des. 2026.
- [24] Eltech Online, USB logic analyzer 24 MHz 8 kanal, diakses 15 Des. 2026.
- [25] Emerson, Rosemount 3051 Pressure Transmitter, datasheet 00813-0105-4001 (akurasi acuan 0,04% rentang).
- [26] K. J. Åström dan R. M. Murray, Feedback Systems, ed. 2, 2021, Bab 11.
- [27] IEC 61140:2016, Protection against electric shock; IEC 60364-4-41 (ELV: ≤ 120 V DC tanpa riak).
- [28] A. Verheyleweghen dan J. Jäschke, Self-optimizing control of an LNG liquefaction plant, J. Process Control 74, 2019.
- [29] Core Electronics, NVIDIA Jetson Orin Nano Super Developer Kit (catu 19 V 45 W; 100 × 79 × 21 mm; 7–25 W), diakses 18 Des. 2026.
- [30] J. Lienig dan H. Bruemmer, Fundamentals of Electronic Systems Design, Springer, 2017, Bab 5 (termal) dan 6 (EMC, grounding).
- [31] G. E. Dieter dan L. C. Schmidt, Engineering Design, ed. 4, McGraw-Hill, 2009, Bab 3, 7, 14, 15.
- [32] R. M. Ford dan C. S. Coulston, Design for Electrical and Computer Engineers, McGraw-Hill, 2008.
- [33] IEC 60529, Degrees of protection provided by enclosures (IP code).
- [34] Muhammadiyah, Kalender Hijriah Global Tunggal: 1 Syawal 1448 H = 9 Mar. 2027 (dikutip metrotvnews.com), diakses 18 Des. 2026.
