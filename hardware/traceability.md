# Ketertelusuran B100 → B200 → B300 → B500

Rantai: masalah P → tujuan O → kebutuhan N → fungsi F (B100 rev 2 [1]) → spesifikasi (hardware/spesifikasi.md) →
elemen desain (hardware/desain.md) → uji (hardware/rencana-uji.md). Batasan B100 (kas, tegangan rendah, tanpa data kilang)
menurunkan spesifikasi fisik S36–S41.

| P | O | N | F | Spesifikasi | Elemen desain | Uji B500 |
|---|---|---|---|---|---|---|
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S01 Galat nilai tunak CV dan MV model kilang terhadap v10 pada gangguan yang sama (galat terbesar) | M2.1 model dinamik | T-S01 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S02 Konstanta waktu tiap loop model terhadap model loop acuan | M2.1 model dinamik | T-S02 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S07 Periode lapisan setpoint (c = Hy) dan kendali rasio | M3 siklus 100 ms/1 s; M2 langkah 10 ms | T-S07 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S14 Jumlah sinyal ukur yang sampai ke pengendali (analog + digital) | M4 rantai sinyal; M3.1 kalibrasi | T-S14 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S18 Waktu tunak 2 % di alat uji terhadap simulasi acuan dengan PI yang sama | M3.2–M3.5 | T-S18 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S19 Galat tunak CV (nilai sebenarnya di model) | M3.2–M3.5 | T-S19 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S28 Rentang suhu air laut yang dapat dijalankan | M2.3 skenario | T-S28 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S29 Rentang laju gas masuk terhadap nominal | M2.3 skenario | T-S29 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S30 Rentang fraksi nitrogen gas masuk | M2.3 skenario | T-S30 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S10 Galat total saluran ukur analog setelah kalibrasi | M4 rantai sinyal; M3.1 kalibrasi | T-S10 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S11 Langkah terkecil yang terbaca di saluran ukur analog | M4 rantai sinyal; M3.1 kalibrasi | T-S11 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S12 Jumlah sinyal ukur yang melewati konversi analog fisik | M4 rantai sinyal; M3.1 kalibrasi | T-S12 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S17 Lewatan (overshoot) CV pada langkah setpoint 5 % rentang, tiap loop | M3.2–M3.5 | T-S17 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S20 Sampel nilai sebenarnya yang melewati batas proses, tanpa injeksi gangguan sinyal | M3.2–M3.5 | T-S20 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S21 Waktu pindah daerah operasi setelah syaratnya terpenuhi | M3.2 aturan daerah, M3.3 selektor | T-S21 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S22 Pindah daerah tanpa sebab (karena derau) per jam, diamati ≥ 8 jam | M3.2–M3.5 | T-S22 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S24 Laju gas tercapai terhadap laju maksimum layak model, saat permintaan melebihi laju itu | M3.3 selektor kapasitas, M2.3 skenario | T-S24 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S25 Jenis gangguan sinyal yang dapat disuntikkan saat uji berjalan (bias, derau, putus, katup macet) | M5 panel gangguan; M2.4 injeksi | T-S25 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S26 Ketepatan bias yang disuntikkan | M5 panel gangguan; M2.4 injeksi | T-S26 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S27 Rentang bias yang dapat disuntikkan | M5 panel gangguan; M2.4 injeksi | T-S27 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S03 Langkah waktu model kilang | M2.1 model dinamik | T-S03 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S04 Waktu hitung tiap langkah model terhadap panjang langkah (model berjalan 1:1 waktu nyata) | M2.1 model dinamik | T-S04 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S05 Periode pindai nominal loop kendali (lapisan PI) | M3 siklus 100 ms/1 s; M2 langkah 10 ms | T-S05 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S06 Jitter periode pindai (persentil 99 |Ts − nominal|) | M3 siklus 100 ms/1 s; M2 langkah 10 ms | T-S06 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S08 Latensi dari bingkai ukur sah diterima sampai perintah keluar | M3 siklus 100 ms/1 s; M2 langkah 10 ms | T-S08 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S13 Jumlah sinyal perintah yang melewati konversi analog fisik | M4 rantai sinyal; M3.1 kalibrasi | T-S13 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S15 Data ukur atau perintah hilang atau rusak tanpa injeksi gangguan | M4 rantai sinyal; M3.1 kalibrasi | T-S15 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S16 Galat total saluran perintah analog setelah kalibrasi | M4 rantai sinyal; M3.1 kalibrasi | T-S16 |
| P4 | O4 | N4 Kemudahan penggunaan | F4 Status dan mode | S09 Waktu masuk BACKUP, dihitung dari awal kondisi data tidak sah | M3.1 validasi, M3.5 mode | T-S09 |
| P4 | O4 | N4 Kemudahan penggunaan | F4 Status dan mode | S23 Lonjakan perintah saat pindah AUTO ↔ MANUAL | M3.3 pelacakan PI, M3.5 | T-S23 |
| P4 | O4 | N4 Kemudahan penggunaan | F4 Status dan mode | S32 Waktu nyala sampai siap uji (kedua layar menampilkan INIT selesai), tanpa komputer luar | M2.5 berkas dan ponsel; M3.6 log | T-S32 |
| P4 | O4 | N4 Kemudahan penggunaan | F4 Status dan mode | S33 Waktu pembaruan tampilan status | M3 layar dan LED | T-S33 |
| P4 | O4 | N4 Kemudahan penggunaan | F4 Status dan mode | S37 Waktu pasang dari kotak tertutup sampai mode AUTO tampil, oleh orang di luar tim | M1 kotak, kartu petunjuk | T-S37 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S31 Waktu memuat konfigurasi struktur kendali baru, tanpa memprogram ulang | M2.5 berkas dan ponsel; M3.6 log | T-S31 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S34 Medan wajib yang ada di rekaman tiap uji (hash konfigurasi, skenario, CV/MV 10 Hz, peristiwa, indeks kinerja) | M2.5 berkas dan ponsel; M3.6 log | T-S34 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S35 Keterulangan CV tunak antar 3 ulangan (selisih terbesar terhadap rerata) | M2.5 berkas dan ponsel; M3.6 log | T-S35 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S36 Galat hitung indeks kinerja di alat uji terhadap hitung ulang dari log | M2.6 indeks kinerja | T-S36 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S38 Operasi kontinu tanpa FAULT, reset, atau kehilangan log | M2.5 berkas dan ponsel; M3.6 log | T-S38 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S44 Rentang suhu ruang operasi yang memenuhi S01–S43 (tanpa embun) | M6 daya; M1 kotak | T-S44 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S45 Kenaikan suhu udara di dalam kotak pada daya maksimum | M6 daya; M1 kotak | T-S45 |
| batasan B100 | | | | S39 Daya listrik total, dijumlah di semua masukan DC | M6 daya; M1 kotak | T-S39 |
| batasan B100 | | | | S40 Ukuran luar (p × l × t) | M6 daya; M1 kotak | T-S40 |
| batasan B100 | | | | S41 Massa tanpa adaptor | M6 daya; M1 kotak | T-S41 |
| batasan B100 | | | | S42 Jumlah masukan catu DC dari luar kotak | M6 daya; M1 kotak | T-S42 |
| batasan B100 | | | | S43 Tegangan tertinggi di dalam kotak | M6 daya; M1 kotak | T-S43 |

Cek celah: N1 → 9 spesifikasi, N2 → 11 spesifikasi, N3 → 8 spesifikasi, N4 → 5 spesifikasi, N5 → 7 spesifikasi; batasan → 5. Tidak ada kebutuhan tanpa spesifikasi, tidak ada spesifikasi tanpa asal.
