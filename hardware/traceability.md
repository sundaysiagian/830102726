# Ketertelusuran B100 → B200 → B300 → B500

Rantai: masalah P → tujuan O → kebutuhan N → fungsi F (B100 rev 2 [1]) → spesifikasi (hardware/spesifikasi.md) →
elemen desain (hardware/desain.md) → uji (hardware/rencana-uji.md). Batasan B100 (kas, tegangan rendah, tanpa data kilang)
menurunkan spesifikasi fisik S30–S36.

| P | O | N | F | Spesifikasi | Elemen desain | Uji B500 |
|---|---|---|---|---|---|---|
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S04 Periode lapisan setpoint (c = Hy) dan kendali rasio | M3 siklus 100 ms/1 s; M2 langkah 10 ms | T-S04 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S11 Jumlah sinyal ukur yang sampai ke pengendali (analog + digital) | M4 rantai sinyal; M3.1 kalibrasi | T-S11 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S15 Waktu tunak 2 % di alat uji terhadap simulasi acuan dengan PI yang sama | M3.2–M3.5 | T-S15 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S37 Galat nilai tunak CV dan MV model kilang terhadap v10 pada gangguan yang sama (galat terbesar) | M2.1 model dinamik | T-S37 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S38 Konstanta waktu tiap loop model terhadap model loop acuan | M2.1 model dinamik | T-S38 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S40 Galat tunak CV (nilai sebenarnya di model) | M3.2–M3.5; M2.1 model dinamik | T-S40 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S43 Rentang suhu air laut yang dapat dijalankan | M2.3 skenario | T-S43 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S44 Rentang laju gas masuk terhadap nominal | M2.3 skenario | T-S44 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S45 Rentang fraksi nitrogen gas masuk | M2.3 skenario | T-S45 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S07 Galat total saluran ukur analog setelah kalibrasi | M4 rantai sinyal; M3.1 kalibrasi | T-S07 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S08 Langkah terkecil yang terbaca di saluran ukur analog | M4 rantai sinyal; M3.1 kalibrasi | T-S08 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S09 Jumlah sinyal ukur yang melewati konversi analog fisik | M4 rantai sinyal; M3.1 kalibrasi | T-S09 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S14 Lewatan (overshoot) CV pada langkah setpoint 5 % rentang, tiap loop | M3.2–M3.5 | T-S14 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S16 Waktu pindah daerah operasi setelah syaratnya terpenuhi | M3.2 aturan daerah, M3.3 selektor | T-S16 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S17 Pindah daerah tanpa sebab (karena derau) per jam, diamati ≥ 8 jam | M3.2–M3.5 | T-S17 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S19 Jenis gangguan sinyal yang dapat disuntikkan saat uji berjalan (bias, derau, putus, katup macet) | M5 panel gangguan; M2.4 injeksi | T-S19 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S20 Ketepatan bias yang disuntikkan | M5 panel gangguan; M2.4 injeksi | T-S20 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S21 Rentang bias yang dapat disuntikkan | M5 panel gangguan; M2.4 injeksi | T-S21 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S41 Sampel nilai sebenarnya yang melewati batas proses, tanpa injeksi gangguan sinyal | M3.2–M3.5; M2.1 model dinamik | T-S41 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S42 Laju gas tercapai terhadap laju maksimum layak model, saat permintaan melebihi laju itu | M3.3 selektor kapasitas, M2.3 skenario | T-S42 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S01 Waktu hitung tiap langkah model terhadap panjang langkah (model berjalan 1:1 waktu nyata) | M2.1 model dinamik; M2 langkah 10 ms | T-S01 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S02 Periode pindai nominal loop kendali (lapisan PI) | M3 siklus 100 ms/1 s; M2 langkah 10 ms | T-S02 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S03 Jitter periode pindai (persentil 99 |Ts − nominal|) | M3 siklus 100 ms/1 s; M2 langkah 10 ms | T-S03 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S05 Latensi dari bingkai ukur sah diterima sampai perintah keluar | M3 siklus 100 ms/1 s; M2 langkah 10 ms | T-S05 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S10 Jumlah sinyal perintah yang melewati konversi analog fisik | M4 rantai sinyal; M3.1 kalibrasi | T-S10 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S12 Data ukur atau perintah hilang atau rusak tanpa injeksi gangguan | M4 rantai sinyal; M3.1 kalibrasi | T-S12 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S13 Galat total saluran perintah analog setelah kalibrasi | M4 rantai sinyal; M3.1 kalibrasi | T-S13 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S39 Langkah waktu model kilang | M2.1 model dinamik | T-S39 |
| P4 | O4 | N4 Kemudahan penggunaan | F4 Status dan mode | S06 Waktu masuk BACKUP, dihitung dari awal kondisi data tidak sah | M3.1 validasi, M3.5 mode | T-S06 |
| P4 | O4 | N4 Kemudahan penggunaan | F4 Status dan mode | S18 Lonjakan perintah saat pindah AUTO ↔ MANUAL | M3.3 pelacakan PI, M3.5 | T-S18 |
| P4 | O4 | N4 Kemudahan penggunaan | F4 Status dan mode | S23 Waktu nyala sampai siap uji (kedua layar menampilkan INIT selesai), tanpa komputer luar | M2.5 berkas dan ponsel; M3.6 log | T-S23 |
| P4 | O4 | N4 Kemudahan penggunaan | F4 Status dan mode | S24 Waktu pembaruan tampilan status | M3 layar dan LED | T-S24 |
| P4 | O4 | N4 Kemudahan penggunaan | F4 Status dan mode | S28 Waktu pasang dari kotak tertutup sampai mode AUTO tampil, oleh orang di luar tim | M1 kotak, kartu petunjuk | T-S28 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S22 Waktu memuat konfigurasi struktur kendali baru, tanpa memprogram ulang | M2.5 berkas dan ponsel; M3.6 log | T-S22 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S25 Medan wajib yang ada di rekaman tiap uji (hash konfigurasi, skenario, CV/MV 10 Hz, peristiwa, indeks kinerja) | M2.5 berkas dan ponsel; M3.6 log | T-S25 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S26 Keterulangan CV tunak antar 3 ulangan (selisih terbesar terhadap rerata) | M2.5 berkas dan ponsel; M3.6 log | T-S26 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S27 Galat hitung indeks kinerja di alat uji terhadap hitung ulang dari log | M2.6 indeks kinerja | T-S27 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S29 Operasi kontinu tanpa FAULT, reset, atau kehilangan log | M2.5 berkas dan ponsel; M3.6 log | T-S29 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S35 Rentang suhu ruang operasi yang memenuhi S01–S34, S37–S45 (tanpa embun) | M6 daya; M1 kotak | T-S35 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S36 Kenaikan suhu udara di dalam kotak pada daya maksimum | M6 daya; M1 kotak | T-S36 |
| batasan B100 | | | | S30 Daya listrik total, dijumlah di semua masukan DC | M6 daya; M1 kotak | T-S30 |
| batasan B100 | | | | S31 Ukuran luar (p × l × t) | M6 daya; M1 kotak | T-S31 |
| batasan B100 | | | | S32 Massa tanpa adaptor | M6 daya; M1 kotak | T-S32 |
| batasan B100 | | | | S33 Jumlah masukan catu DC dari luar kotak | M6 daya; M1 kotak | T-S33 |
| batasan B100 | | | | S34 Tegangan tertinggi di dalam kotak | M6 daya; M1 kotak | T-S34 |

Cek celah: N1 → 9 spesifikasi, N2 → 11 spesifikasi, N3 → 8 spesifikasi, N4 → 5 spesifikasi, N5 → 7 spesifikasi; batasan → 5. Tidak ada kebutuhan tanpa spesifikasi, tidak ada spesifikasi tanpa asal.
