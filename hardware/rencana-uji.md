# Rencana uji B500 dan pemisahan verifikasi–validasi

Verifikasi menjawab "apakah alat uji memenuhi spesifikasinya?" dan dilakukan tim terhadap S01–S45.
Validasi menjawab "apakah alat uji memenuhi kebutuhan pengguna?" dan dilakukan bersama pengguna. Keduanya dipisah [4, 7].

## 1. Verifikasi (tim, di alat uji)

Urutan: uji unit (modul) → uji integrasi (antarmuka AI/AO/D1–D4) → uji sistem (S01–S45) → uji ketahanan 8 jam [ASUMSI].
Instrumen: penganalisis logika 24 MHz [24], multimeter 4½ digit (lab, [ASUMSI]), meter daya USB, timbangan, stopwatch, skrip hitung ulang.

| ID | Besaran | Lulus bila (TA) | Prosedur | Alat | Jumlah ulangan |
|---|---|---|---|---|---|
| S01 | Waktu hitung tiap langkah model terhadap panjang langkah (model berjalan 1:1 waktu nyata) | ≤ 10 %; persentil 99 di bawah batas | jalankan 1 jam waktu kilang pada beban penuh (log, Wi-Fi, injeksi aktif); ukur waktu hitung tiap langkah | pin uji + penganalisis logika | 1 |
| S02 | Periode pindai nominal loop kendali (lapisan PI) | 100 ms; rerata dalam ±1 % nominal | ukur selang antarpindai selama 1 jam | pin uji + penganalisis logika | 1 |
| S03 | Jitter periode pindai (persentil 99 |Ts − nominal|) | ≤ 10 ms; persentil 99 di bawah batas | data S02 | penganalisis logika 24 MHz [24] | 1 |
| S04 | Periode lapisan setpoint (c = Hy) dan kendali rasio | 1 s; rerata dalam ±1 %, jitter seperti S03 | ukur selang pembaruan setpoint selama 1 jam | penganalisis logika | 1 |
| S05 | Latensi dari bingkai ukur sah diterima sampai perintah keluar | ≤ 100 ms; maksimum di bawah batas | beda cap waktu bingkai ukur terakhir dan perintah pertama, 1 jam | penganalisis logika | 1 |
| S06 | Waktu masuk BACKUP, dihitung dari awal kondisi data tidak sah | ≤ 300 ms; semua di bawah batas | putus kabel, bingkai rusak, bingkai terlambat; 30 kali tiap jenis | penganalisis logika | 30 tiap jenis |
| S07 | Galat total saluran ukur analog setelah kalibrasi | ≤ 1 % rentang; semua titik di bawah batas | 11 titik 0–100 % rentang tiap saluran; bandingkan nilai kirim dan nilai baca | multimeter 4½ digit + log | 11 titik × 4 saluran |
| S08 | Langkah terkecil yang terbaca di saluran ukur analog | ≤ 0,05 % rentang; perubahan terbaca ≤ batas | naikkan nilai kirim satu kode; catat perubahan terkecil yang terbaca | log kode ADC 10 Hz + skrip | 4 |
| S09 | Jumlah sinyal ukur yang melewati konversi analog fisik | ≥ 4; jumlah yang lulus S07 ≥ batas | uji tiap saluran dengan prosedur S07 | daftar sinyal + log | 4 |
| S10 | Jumlah sinyal perintah yang melewati konversi analog fisik | ≥ 2; jumlah yang lulus S13 ≥ batas | uji tiap saluran dengan prosedur S13 | daftar sinyal + log | 2 |
| S11 | Jumlah sinyal ukur yang sampai ke pengendali (analog + digital) | 31; 31 dari 31 | periksa isi tiap bingkai terhadap daftar sinyal | log + skrip | 1 |
| S12 | Data ukur atau perintah hilang atau rusak tanpa injeksi gangguan | ≤ 0,1 %; di bawah batas | hitung urutan dan CRC ≥ 36.000 bingkai (1 jam, 10 Hz) | log + skrip | ≥ 36.000 bingkai |
| S13 | Galat total saluran perintah analog setelah kalibrasi | ≤ 1 % rentang; semua titik di bawah batas | 11 titik 0–100 % tiap saluran perintah | multimeter 4½ digit + log | 11 titik × 2 saluran |
| S14 | Lewatan (overshoot) CV pada langkah setpoint 5 % rentang, tiap loop | ≤ 15 %; semua loop di bawah batas | langkah setpoint 5 % rentang pada 5 loop suhu, 3 ulangan | log CV 10 Hz + skrip | 5 loop × 3 |
| S15 | Waktu tunak 2 % di alat uji terhadap simulasi acuan dengan PI yang sama | ≤ 120 %; semua loop di bawah batas | langkah yang sama dengan S14 di alat uji dan di simulasi acuan | log CV + skrip | 5 loop × 3 |
| S16 | Waktu pindah daerah operasi setelah syaratnya terpenuhi | ≤ 3 s; 10 dari 10 di bawah batas | skenario yang melintasi batas daerah R1–R2, 10 kali | log mode dan daerah | 10 |
| S17 | Pindah daerah tanpa sebab (karena derau) per jam, diamati ≥ 8 jam | ≤ 1; di bawah batas | 8 jam pada titik dekat batas daerah, derau ukur nominal | log daerah 10 Hz + skrip | 8 jam |
| S18 | Lonjakan perintah saat pindah AUTO ↔ MANUAL | ≤ 1 % rentang; semua di bawah batas | 30 kali pindah mode tiap arah | log perintah 10 Hz + skrip | 30 tiap arah |
| S19 | Jenis gangguan sinyal yang dapat disuntikkan saat uji berjalan (bias, derau, putus, katup macet) | ≥ 4; semua jenis tercatat | suntikkan tiap jenis satu kali dan periksa jejaknya di log | log peristiwa + daftar periksa | 4 |
| S20 | Ketepatan bias yang disuntikkan | ±1 % rentang; semua di dalam batas | 5 nilai bias; bandingkan nilai setel dan beda bacaan | multimeter + log | 5 |
| S21 | Rentang bias yang dapat disuntikkan | ±5 % rentang; kedua ujung tercapai tanpa saturasi | setel ke kedua ujung, ukur | multimeter | 2 |
| S22 | Waktu memuat konfigurasi struktur kendali baru, tanpa memprogram ulang | ≤ 5 menit; 5 dari 5 di bawah batas | muat berkas baru; ukur sampai uji pertama berjalan, 5 kali | stopwatch | 5 |
| S23 | Waktu nyala sampai siap uji (kedua layar menampilkan INIT selesai), tanpa komputer luar | ≤ 120 s; 10 dari 10 di bawah batas | nyalakan dari mati, 10 kali | stopwatch | 10 |
| S24 | Waktu pembaruan tampilan status | ≤ 1 s; semua di bawah batas | ubah mode; ukur jeda ke tampilan, 30 kali | penganalisis logika | 30 |
| S25 | Medan wajib yang ada di rekaman tiap uji (hash konfigurasi, skenario, CV/MV 10 Hz, peristiwa, indeks kinerja) | 5 dari 5; 5 dari 5 pada semua uji | audit isi log tiap uji terhadap 5 medan wajib | skrip audit log | semua uji |
| S26 | Keterulangan CV tunak antar 3 ulangan (selisih terbesar terhadap rerata) | ≤ 1 % rentang; semua di bawah batas | ulangi 3 skenario 3 kali dengan seed derau tercatat | log + skrip | 3 skenario × 3 |
| S27 | Galat hitung indeks kinerja di alat uji terhadap hitung ulang dari log | ≤ 1 %; semua uji di bawah batas | hitung ulang galat tunak, lewatan, dan J dari log dengan skrip terpisah | log + skrip | semua uji |
| S28 | Waktu pasang dari kotak tertutup sampai mode AUTO tampil, oleh orang di luar tim | ≤ 15 menit; 3 dari 3 di bawah batas | 3 orang di luar tim mengikuti kartu petunjuk | stopwatch | 3 |
| S29 | Operasi kontinu tanpa FAULT, reset, atau kehilangan log | ≥ 8 jam; nol kejadian | satu sesi kontinu pada skenario berganti, log suhu papan 1 Hz | log + skrip | 1 |
| S30 | Daya listrik total, dijumlah di semua masukan DC | ≤ 30 W; maksimum di bawah batas | ukur V × I tiap masukan DC saat boot, uji penuh, dan Wi-Fi aktif, 1 jam | meter daya DC | 1 |
| S31 | Ukuran luar (p × l × t) | ≤ 350 × 250 × 120 mm; ketiga sisi di bawah batas | ukur kotak tertutup | jangka sorong | 1 |
| S32 | Massa tanpa adaptor | ≤ 2,5 kg; di bawah batas | timbang | timbangan digital | 1 |
| S33 | Jumlah masukan catu DC dari luar kotak | ≤ 2; jumlah ≤ batas, alat berjalan 1 jam | inspeksi + multimeter | inspeksi | 1 |
| S34 | Tegangan tertinggi di dalam kotak | ≤ 20 V DC; semua ≤ batas | ukur semua titik di dalam kotak | multimeter | 1 |
| S35 | Rentang suhu ruang operasi yang memenuhi S01–S34, S37–S45 (tanpa embun) | 20–30 °C; fungsi lulus pada kedua ujung | uji fungsi singkat pada kedua ujung rentang | termometer ruang + log | 2 |
| S36 | Kenaikan suhu udara di dalam kotak pada daya maksimum | ≤ 15 K; di bawah batas | 1 jam pada mode daya tertinggi, kotak tertutup | termokopel + log suhu papan | 1 |
| S37 | Galat nilai tunak CV dan MV model kilang terhadap v10 pada gangguan yang sama (galat terbesar) | ≤ 5 % rentang; 10 dari 10 titik di bawah batas | 10 titik gangguan sah dari S43–S45; bandingkan nilai tunak model dengan v10 | log model 10 Hz + berkas v10 + skrip | 10 |
| S38 | Konstanta waktu tiap loop model terhadap model loop acuan | ±20 %; 8 dari 8 loop di dalam batas | uji langkah terbuka pada 8 loop; cocokkan orde-1 + tunda | log model + skrip identifikasi | 8 |
| S39 | Langkah waktu model kilang | ≤ 10 ms; persentil 99 di bawah batas | catat cap waktu tiap langkah selama 1 jam; konvergensi: ulang dengan langkah 5 dan 2,5 ms, selisih CV ≤ 0,5 % rentang | pin uji + penganalisis logika | 1 |
| S40 | Galat tunak CV (nilai sebenarnya di model) | ≤ 1 % rentang; semua loop di bawah batas | rerata 60 s setelah tunak, tiap loop | log nilai sebenarnya + skrip | 5 loop × 3 |
| S41 | Sampel nilai sebenarnya yang melewati batas proses, tanpa injeksi gangguan sinyal | 0; nol sampel | periksa tiap sampel 10 Hz terhadap batas, 3 skenario × 30 menit | log model + skrip | 3 skenario × 30 menit |
| S42 | Laju gas tercapai terhadap laju maksimum layak model, saat permintaan melebihi laju itu | ≥ 95 %; laju tercapai ≥ batas dan S41 = 0 | permintaan 110 % nominal (uji beban lebih, ditetapkan tim di B100) pada air laut 8–9 °C; 3 kali | log model | 3 |
| S43 | Rentang suhu air laut yang dapat dijalankan | 6–9 °C; kinerja kendali terhitung pada semua titik | skenario pada kedua ujung dan tengah rentang | log model 10 Hz + skrip | 3 |
| S44 | Rentang laju gas masuk terhadap nominal | 100–103 %; kinerja kendali terhitung pada semua titik | skenario pada kedua ujung rentang | log model 10 Hz + skrip | 2 |
| S45 | Rentang fraksi nitrogen gas masuk | ±0,002; kinerja kendali terhitung | skenario pada kedua ujung rentang | log model 10 Hz + skrip | 2 |

## 2. Validasi (pengguna)

| Tingkat (Pedoman [4]) | Kegiatan | Status |
|---|---|---|
| Masalah | Pak Risvan menilai apakah masalah dan kebutuhan (alat uji untuk menguji struktur kendali sebelum ke DCS) sesuai dengan pekerjaannya | pertanyaan dikirim 18 Des. 2026; **menunggu konfirmasi** |
| Pemangku kepentingan / ahli | Pak Risvan meninjau spesifikasi TA dan Ideal | direncanakan setelah jawaban di atas |
| Prototipe | Pak Risvan memuat satu struktur SOC, menjalankan 3 skenario, dan menilai apakah laporan kerugian menjawab pertanyaannya | direncanakan B500 |
| Lapangan | tidak dilakukan: alat uji tidak terhubung ke kilang (TRL ≈ 4) | di luar batas TA |

Tidak ada jawaban pengguna yang ditulis sebelum diterima.
