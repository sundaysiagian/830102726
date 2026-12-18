# Spesifikasi test bench SOC (B200)

Sumber tunggal tabel: `hardware/build/data.py` (dibangkitkan oleh `make_spec.py`; versi CSV: `hardware/spesifikasi.csv`).
Dasar keputusan: `context/decisions-2026-12-18-testbench.md` [3] dan catatan 17 Des. [2].

## Apa yang dispesifikasikan

Produk TA adalah **test bench sistem kendali**: perangkat yang menjalankan model kilang dinamik mendekati ideal di satu
papan dan struktur kendali self-optimizing control (SOC) di papan lain, keduanya dihubungkan kabel sinyal nyata.
Spesifikasi di bawah menggambarkan perangkat itu (ketelitian, waktu, kinerja kendali, ukuran, daya). Kerugian ekonomi
(SP1 lama) adalah keluaran yang diukur perangkat, bukan spesifikasi; perkiraannya ada di bagian akhir.

Aturan penulisan:
- satu baris, satu besaran, satu angka;
- kolom **TA** adalah angka yang diuji di alat uji pada B500; kolom **Ideal** adalah sasaran bila sumber daya
  tidak dibatasi (acuan untuk pengembangan lanjut bersama pembimbing industri);
- setiap angka bersumber atau diberi tanda [ASUMSI];
- tidak ada nama komponen (spesifikasi abstrak, Pedoman 3.3.5 [4]).

Istilah:
- **Rentang**: selisih nilai terbesar dan terkecil yang dapat dibawa satu saluran.
- **Nilai sebenarnya**: nilai di dalam model kilang di papan, sebelum melewati saluran sinyal.
- **Kapasitas**: laju gas masuk tertinggi yang masih menghasilkan titik operasi yang memenuhi semua batas proses
  di model v10. Pada air laut 9 °C kapasitas itu sekitar 107,8 % laju nominal; motor prapendingin mencapai batasnya
  mulai 104,0 % [9, borders.json]. Angka 110 % adalah kondisi uji beban lebih yang ditetapkan tim di B100
  (Tabel A4) untuk menguji perilaku pengendali di atas kapasitas. Angka itu bukan permintaan dari kilang.
- **Suhu air laut** adalah gangguan (masukan skenario), bukan variabel yang dikendalikan.

## Register spesifikasi

### A. Kesetiaan model kilang di papan

| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |
|---|---|---|---|---|---|---|
| S01 | Selisih biaya tunak J model dinamik mendekati ideal di papan kilang terhadap v10, gangguan sama | ≤ 1 % J | ≤ 0,1 % J | 10 titik gangguan sah dari himpunan D; bandingkan J papan dengan J v10; log papan + berkas v10; lulus bila semua titik di bawah batas | TA: [3] §11; Ideal [ASUMSI] | N5/F5 (SP7) |
| S02 | Galat kerugian (J − J*) model dinamik terhadap v10 | ≤ 20 USD/jam | ≤ 5 USD/jam | titik yang sama dengan S01; hitung J − J* di papan dan di v10; log papan + berkas v10; lulus bila semua titik di bawah batas | Ideal: di bawah rugi SOC maksimum 4,76 USD/jam pada galat E1 [9]; TA: ≈ 1/7 rugi jarak aman 147,9 USD/jam [9] [ASUMSI] | N1/F1 |
| S03 | Konstanta waktu tiap loop model dinamik terhadap model loop acuan | ±20 % | ±5 % | uji langkah terbuka pada 8 loop; cocokkan orde-1 + tunda; log papan; lulus bila 8 dari 8 loop di dalam batas | acuan τ 0,92–133,9 s [9 dynamics.json]; batas [ASUMSI] | N5/F5 |
| S04 | Periode langkah model dinamik | ≤ 10 ms | ≤ 1 ms | catat waktu tiap langkah selama 1 jam; pin uji + penganalisis logika; lulus bila persentil 99 di bawah batas | = 1/10 periode pindai S05 [ASUMSI] | N3/F3 |
| S42 | Kecepatan model dinamik terhadap waktu nyata, pada langkah S04 | ≥ 10× | ≥ 20× | jalankan 1 jam waktu kilang; ukur waktu hitung tiap langkah; pin uji + penganalisis logika; lulus bila persentil 99 waktu hitung ≤ 1/10 langkah (TA) | keputusan tim 18 Des. [3]; syarat gugur papan kilang | N3/F3 |

### B. Waktu pengendali

| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |
|---|---|---|---|---|---|---|
| S05 | Periode pindai loop cepat pengendali | 100 ms | 50 ms | ukur selang antarpindai selama 1 jam; pin uji + penganalisis logika; lulus bila rerata dalam ±1 % | tunda terkecil θ = 0,28 s [9]; Ts/2 = 0,05 s menambah 18 % θ [14] | N3/F3 (SP3) |
| S06 | Jitter periode pindai (persentil 99 |Ts − nominal|) | ≤ 5 ms | ≤ 1 ms | data S05; penganalisis logika 24 MHz [24]; lulus bila persentil 99 di bawah batas | TA: [3] §11; Ideal [ASUMSI] | N3/F3 |
| S07 | Periode lapisan SOC dan kendali rasio | 1 s | 1 s | ukur selang pembaruan setpoint selama 1 jam; penganalisis logika; lulus bila rerata dalam ±1 % | τc lapisan atas ≥ 10 s, Ts = τc/10 [10] | N1/F1 |
| S08 | Latensi dari data ukur valid ke perintah keluar | ≤ 100 ms | ≤ 20 ms | beda waktu bingkai ukur terakhir dan perintah pertama, 1 jam; penganalisis logika; lulus bila maksimum di bawah batas | B100 SP3 [1] | N3/F3 (SP3) |

### C. Saluran sinyal

| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |
|---|---|---|---|---|---|---|
| S09 | Galat total saluran analog ukur, setelah kalibrasi | ≤ 0,5 % rentang | ≤ 0,1 % rentang | 11 titik 0–100 % rentang tiap saluran; bandingkan nilai kirim dan nilai baca; multimeter 4½ digit + log; lulus bila semua titik di bawah batas | TA: [3] §11; Ideal: kelas pemancar industri 0,04 % [25] | N2/F2 |
| S10 | Resolusi saluran analog ukur | ≥ 12 bit | ≥ 16 bit | naikkan nilai kirim 1 kode; catat perubahan terkecil yang terbaca; log; lulus bila perubahan terbaca ≤ 1/4096 rentang | TA: [3] §11; Ideal [ASUMSI] | N2/F2 |
| S11 | Jumlah saluran analog ukur (kabel nyata) | ≥ 4 | ≥ 14 | hitung dan uji tiap saluran dengan S09; daftar sinyal; lulus bila jumlah lulus S09 ≥ batas | TA: [3] §11; Ideal: semua 14 sinyal batas [10] | N2/F2 |
| S12 | Jumlah saluran analog perintah (kabel nyata) | ≥ 2 | ≥ 16 | hitung dan uji dengan prosedur S09; daftar sinyal; lulus bila jumlah lulus ≥ batas | TA [ASUMSI]; Ideal: semua ≈ 16 setpoint [10] | N3/F3 |
| S13 | Jumlah sinyal ukur yang sampai ke pengendali (analog + digital) | 31 | 31 | periksa isi tiap bingkai terhadap daftar sinyal; log; lulus bila 31 dari 31 | 17 pengukuran SOC + 14 sinyal batas [10] | N1/F1 |
| S14 | Bingkai digital hilang atau rusak tanpa injeksi gangguan | ≤ 0,1 % | ≤ 0,01 % | hitung urutan dan CRC bingkai selama 1 jam; log; lulus bila di bawah batas | [ASUMSI] | N3/F3 |

### D. Kinerja kendali

| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |
|---|---|---|---|---|---|---|
| S15 | Lewatan (overshoot) CV pada perubahan setpoint, tiap loop | ≤ 10 % | ≤ 5 % | langkah setpoint 5 % rentang pada tiap loop; log CV; lulus bila semua loop di bawah batas | Ideal: [3] §11; TA [ASUMSI] | N2/F2 |
| S16 | Waktu tunak 2 % di alat uji per waktu tunak simulasi acuan | ≤ 1,2 | ≤ 1,05 | langkah yang sama di alat uji dan di simulasi ideal dengan PI yang sama; log CV; lulus bila semua loop di bawah batas | [ASUMSI] | N1/F1 |
| S17 | Galat tunak CV, nilai sebenarnya di model papan | ≤ 0,5 % rentang | ≤ 0,1 % rentang | rerata 60 s setelah tunak, tiap loop; log nilai sebenarnya; lulus bila semua loop di bawah batas | = S09 (galat ukur menjadi galat tunak) [12] | N1/F1 |
| S18 | Pelanggaran batas proses sebenarnya selama skenario uji | 0 | 0 | periksa tiap sampel nilai sebenarnya terhadap batas; log model papan; lulus bila nol sampel melewati batas | B100 SP2, syarat gugur [1] | N2/F2 (SP2) |
| S19 | Waktu pindah daerah operasi setelah syaratnya terpenuhi | ≤ 3 pindai SOC (3 s) | ≤ 1 pindai SOC (1 s) | skenario yang melintasi batas daerah R1–R2, 10 kali; log mode dan daerah; lulus bila 10 dari 10 di bawah batas | TA: [3] §11; daerah R1/R2 [9] | N2/F2 |
| S20 | Pindah daerah tanpa sebab (karena derau) per jam | ≤ 1 | 0 | 1 jam pada titik dekat batas daerah, derau ukur nominal; log daerah; lulus bila di bawah batas | [ASUMSI] | N2/F2 |
| S21 | Lonjakan perintah saat pindah AUTO ↔ MANUAL | ≤ 0,5 % rentang | ≤ 0,1 % rentang | 30 kali pindah mode tiap arah; log perintah; lulus bila semua di bawah batas | Ideal: B100 SP5 [1]; TA [ASUMSI] | N4/F4 (SP5) |
| S22 | Waktu masuk BACKUP setelah data tidak valid | ≤ 300 ms | ≤ 200 ms | putus kabel, bingkai rusak, bingkai terlambat; 30 kali tiap jenis; penganalisis logika; lulus bila semua di bawah batas | B100 SP5 [1] | N4/F4 (SP5) |

### E. Injeksi gangguan sinyal

| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |
|---|---|---|---|---|---|---|
| S23 | Jenis gangguan sinyal yang dapat disuntikkan saat uji berjalan | 4 | 6 | suntikkan tiap jenis satu kali dan periksa jejaknya di log; log; lulus bila semua jenis tercatat | TA: bias, derau tambahan, putus, katup macet [3] §6; Ideal + nilai beku, tunda [ASUMSI] | N2/F2 |
| S24 | Ketepatan bias yang disuntikkan | ±0,5 % rentang | ±0,1 % rentang | 5 nilai bias; bandingkan nilai setel dan beda bacaan; multimeter + log; lulus bila semua di dalam batas | = S09 [ASUMSI] | N2/F2 |
| S25 | Rentang bias yang dapat disuntikkan | ±5 % rentang | ±10 % rentang | putar ke kedua ujung, ukur; multimeter; lulus bila kedua ujung mencapai batas | TA: Monev ±5 % [1]; Ideal [ASUMSI] | N2/F2 |

### F. Gangguan proses

| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |
|---|---|---|---|---|---|---|
| S26 | Rentang suhu air laut | 6–9 °C | 3–9 °C | skenario pada ujung dan tengah rentang; log model papan; lulus bila kerugian terhitung pada semua titik | Hammerfest 3–9 °C [21]; 3 °C tanpa optimum acuan sah di v10 [9] | N1/F1 |
| S27 | Rentang laju gas masuk (terhadap nominal) | 100–103 % | 90–110 % | skenario pada ujung rentang; log; lulus bila kerugian terhitung pada semua titik | D ±3 % [9]; −3 % tanpa acuan sah [9]; Ideal B100 A4 [1] | N1/F1 |
| S28 | Rentang fraksi nitrogen gas masuk | ±0,002 | ±0,005 | skenario pada ujung rentang; log; lulus bila kerugian terhitung | TA: himpunan D [9]; Ideal [ASUMSI] | N1/F1 |
| S29 | Laju gas tercapai saat permintaan melebihi kapasitas, per kapasitas | ≥ 95 % | ≥ 99 % | permintaan 110 % pada air laut 9 °C; kapasitas model 107,8 %; log; lulus bila laju tercapai ≥ batas dan S18 = 0 | kapasitas 107,8 % dan batas motor PR 104,0 % di 9 °C [9 borders.json]; batas [ASUMSI] | N2/F2 (SP8) |

### G. Konfigurasi, pengoperasian, pengukuran

| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |
|---|---|---|---|---|---|---|
| S30 | Waktu memuat konfigurasi baru, tanpa memprogram ulang | ≤ 5 menit | ≤ 1 menit | muat berkas baru; ukur sampai uji pertama berjalan, 5 kali; stopwatch; lulus bila 5 dari 5 di bawah batas | [3] §11 | N5/F5 |
| S31 | Waktu nyala sampai siap uji, tanpa komputer luar | ≤ 60 s | ≤ 30 s | nyalakan dari mati, 10 kali; stopwatch; lulus bila 10 dari 10 di bawah batas | [3] §11 | N4/F4 |
| S32 | Waktu pembaruan tampilan status | ≤ 1 s | ≤ 0,2 s | ubah mode; ukur jeda ke tampilan, 30 kali; penganalisis logika; lulus bila semua di bawah batas | B100 SP4 [1] | N4/F4 (SP4) |
| S33 | Kelengkapan rekaman tiap uji | 100 % | 100 % | audit isi log terhadap daftar butir rekaman; daftar periksa; lulus bila semua butir ada | B100 SP6 [1] | N5/F5 (SP6) |
| S34 | Keterulangan kerugian terukur (3 ulangan, kondisi sama) | ±5 USD/jam | ±0,5 USD/jam | ulangi 3 skenario 3 kali; log; lulus bila sebaran di bawah batas | Ideal: B100 SP6 [1]; TA [ASUMSI] | N5/F5 (SP6) |
| S35 | Galat hitung kerugian di alat uji terhadap hitung ulang dari log | ≤ 1 USD/jam | ≤ 0,1 USD/jam | hitung ulang J dari log dengan skrip terpisah; log + skrip; lulus bila semua uji di bawah batas | [ASUMSI] | N1/F1 |

### H. Fisik dan keselamatan

| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |
|---|---|---|---|---|---|---|
| S36 | Daya listrik total | ≤ 30 W | ≤ 20 W | ukur arus dan tegangan tiap masukan DC selama uji 1 jam; meter daya DC; lulus bila maksimum di bawah batas | keputusan tim 18 Des. [3]; papan kilang 7–25 W [20] | Batasan B100 |
| S37 | Ukuran luar (p × l × t) | ≤ 350 × 250 × 120 mm | ≤ 300 × 200 × 80 mm | ukur kotak tertutup; penggaris/jangka sorong; lulus bila ketiga sisi di bawah batas | kotak sepatu [3] §11 [ASUMSI] | Batasan B100 |
| S38 | Massa (tanpa adaptor) | ≤ 2,5 kg | ≤ 1,5 kg | timbang; timbangan digital; lulus bila di bawah batas | [ASUMSI] | Batasan B100 |
| S39 | Sumber daya | adaptor DC bawaan papan kilang + 5 V DC untuk pengendali | satu masukan DC | jalankan uji 1 jam dari masukan yang disebut; meter daya DC; lulus bila berjalan tanpa sumber lain | catu 19 V, 45 W [29]; keputusan tim 18 Des. [3] | Batasan B100 |
| S40 | Waktu pasang, dari kotak tertutup sampai uji berjalan | ≤ 10 menit | ≤ 5 menit | orang di luar tim mengikuti kartu petunjuk, 3 orang; stopwatch; lulus bila 3 dari 3 di bawah batas | [ASUMSI] | N4/F4 |
| S41 | Tegangan tertinggi di dalam kotak | ≤ 20 V DC | ≤ 20 V DC | ukur semua titik di dalam kotak; multimeter; lulus bila semua ≤ 20 V | masukan 19 V [29]; tegangan ekstra-rendah (SELV) [27]; B100 tegangan rendah [1] | Batasan B100 |

## Perkiraan dampak (bukan spesifikasi)

Bagian ini memperkirakan nilai yang dapat ditunjukkan test bench. Angkanya berasal dari model v10, bukan dari kilang,
dan tidak diuji sebagai spesifikasi.

| Besaran | Nilai dari model | Sumber |
|---|---|---|
| Biaya terendah nominal J* | 18.219,95 USD/jam | [9] |
| Rugi SOC karena derau ukur, galat instrumen | rerata 0,20, maksimum 0,65 USD/jam | [9] soc_robust_design |
| Rugi karena jarak aman (back-off), galat instrumen, T_LNG 0,4 K | maksimum 147,9 USD/jam (0,81 %) | [9] |
| Rugi total, tanda galat acak, T_LNG 0,4 K | maksimum 281,4 USD/jam (1,54 %) | [9], decisions 16 Des. |
| Rugi total, tanda galat acak, T_LNG 0,6 K | maksimum 417,2 USD/jam (2,29 %) | [9], decisions 16 Des. |
| Selisih komposisi refrigeran optimum bersama | 163,25 USD/jam (0,90 %) | [9], equipment/06 |

Cara membacanya: bila alat uji menunjukkan bahwa rantai sinyal nyata berperilaku seperti galat T_LNG 0,6 K, bukan 0,4 K,
selisih kerugian terburuk sekitar 136 USD/jam. Pada 8.000 jam operasi per tahun [ASUMSI] itu setara ≈ 1,09 juta USD per
tahun. Angka ini ilustrasi skala, bukan klaim penghematan kilang.

## Referensi

- [1] Tim TA TA2627.01.038, Dokumen B100-TA2627.01.038 rev. 2, Prodi Teknik Elektro ITB, 29 Okt. 2026 (submissions/b100-002.pdf).
- [2] Catatan presentasi B200–B300, 17 Des. 2026 (context/feedback/2026-12-17-presentasi-b200-b300-catatan.md).
- [3] Keputusan tim 18 Des. 2026: produk berupa test bench SOC (context/decisions-2026-12-18-testbench.md).
- [4] Prodi Teknik Elektro ITB, Pedoman Pelaksanaan TA Capstone, versi Okt. 2026, subbab 2, 3.3.1, 3.3.4–3.3.6, 5.4.
- [5] Tim Pengajar EL4090, PPA01 Introduction, 2026, slide 10–11, 28–29.
- [6] Tim Pengajar EL4090, PPA02 Problem Formulation, 2026, slide 24–25.
- [7] Tim Pengajar EL4090, PPA05 Engineering Specification and Verification, 2026.
- [8] Tim Pengajar EL4090, PPA03a/b Solution Determination dan AHP, 2026.
- [9] Tim TA, model kilang v10: model/v10/STATUS.md dan results/*.json (dynamics, borders, soc_robust_design), 16 Des. 2026.
- [10] Tim TA, B200-002 dan B300-001, 16 Des. 2026; context/b200-b300/TRACE.md.
- [11] J. B. Jensen dan S. Skogestad, Optimal operation of a mixed fluid cascade LNG plant, ESCAPE-16, 2006.
- [12] V. Alstad, S. Skogestad, E. S. Hori, Optimal measurement combinations as controlled variables, J. Process Control 19, 2009.
- [13] M. G. Jacobsen dan S. Skogestad, Active constraint regions for optimal operation, Ind. Eng. Chem. Res. 50, 2011.
- [14] S. Skogestad, Simple analytic rules for model reduction and PID controller tuning, J. Process Control 13, 2003.
- [15] Texas Instruments, ADS111x data sheet SBAS444E, Des. 2024, subbab 5.5.
- [16] Microchip, MCP4728 data sheet DS22187E, Electrical Characteristics.
- [17] Espressif, ESP32 Series Datasheet, subbab 4.9 (Tabel 4-3, 4-4, 4-6) dan Tabel 5-4.
- [18] Espressif, ESP32-DevKitC V4 User Guide, docs.espressif.com.
- [19] Raspberry Pi Ltd, Raspberry Pi 3 Model B, halaman produk raspberrypi.com.
- [20] NVIDIA, Jetson Orin Nano Developer Kit User Guide (daya 7–25 W), docs.nvidia.com; NVIDIA Technical Blog, “Jetson Orin Nano Developer Kit gets a super boost” (mode 25 W, CPU 1,7 GHz, 102 GB/s), Des. 2024.
- [21] thinkstep AG, Greenhouse Gas Intensity of Natural Gas, 2017, hlm. 51.
- [22] Sirkuitku, layanan cetak PCB FR4 Rp1.200/cm², diakses 29 Okt. 2026.
- [23] CNC Store Bandung, ESP32-DevKitC V4 WROOM-32D Rp81.500, diakses 15 Des. 2026.
- [24] Eltech Online, USB logic analyzer 24 MHz 8 kanal, diakses 15 Des. 2026.
- [25] Emerson, Rosemount 3051 Pressure Transmitter, lembar data 00813-0105-4001 (akurasi acuan 0,04 % rentang).
- [26] K. J. Åström dan R. M. Murray, Feedback Systems, ed. 2, 2021, Bab 11.
- [27] IEC 61140, Protection against electric shock (tegangan ekstra-rendah, SELV).
- [28] A. Verheyleweghen dan J. Jäschke, Self-optimizing control of an LNG liquefaction plant, J. Process Control 74, 2019.
- [29] Core Electronics, NVIDIA Jetson Orin Nano Super Developer Kit, spesifikasi produk (catu 19 V 45 W; 100 × 79 × 21 mm), diakses 18 Des. 2026.
