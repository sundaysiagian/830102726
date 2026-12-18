# Ketertelusuran B100 → B200 → B300 → B500

Rantai: masalah P → tujuan O → kebutuhan N → fungsi F (B100 rev 2 [1]) → spesifikasi (hardware/spesifikasi.md) →
elemen desain (hardware/desain.md) → uji (hardware/rencana-uji.md). Batasan B100 (kas, tegangan rendah, tanpa data kilang)
menurunkan spesifikasi fisik S36–S41.

| P | O | N | F | Spesifikasi | Elemen desain | Uji B500 |
|---|---|---|---|---|---|---|
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S02 Galat kerugian (J − J*) model dinamik terhadap v10 | M2.1 model dinamik mendekati ideal | T-S02 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S07 Periode lapisan SOC dan kendali rasio | M3 siklus 100 ms/1 s, M2 langkah 10 ms | T-S07 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S13 Jumlah sinyal ukur yang sampai ke pengendali (analog + digital) | M4 rantai sinyal, M3.1 kalibrasi | T-S13 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S16 Waktu tunak 2 % di alat uji per waktu tunak simulasi acuan | M3.2–M3.5 | T-S16 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S17 Galat tunak CV, nilai sebenarnya di model papan | M3.2–M3.5 | T-S17 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S26 Rentang suhu air laut | M2 skenario | T-S26 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S27 Rentang laju gas masuk (terhadap nominal) | M2 skenario | T-S27 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S28 Rentang fraksi nitrogen gas masuk | M2 skenario | T-S28 |
| P1 | O1 | N1 Kinerja ekonomi | F1 Penyesuaian operasi | S35 Galat hitung kerugian di alat uji terhadap hitung ulang dari log | M2 hitung kerugian | T-S35 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S09 Galat total saluran analog ukur, setelah kalibrasi | M4 rantai sinyal, M3.1 kalibrasi | T-S09 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S10 Resolusi saluran analog ukur | M4 rantai sinyal, M3.1 kalibrasi | T-S10 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S11 Jumlah saluran analog ukur (kabel nyata) | M4 rantai sinyal, M3.1 kalibrasi | T-S11 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S15 Lewatan (overshoot) CV pada perubahan setpoint, tiap loop | M3.2–M3.5 | T-S15 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S18 Pelanggaran batas proses sebenarnya selama skenario uji | M3.2–M3.5 | T-S18 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S19 Waktu pindah daerah operasi setelah syaratnya terpenuhi | M3.2 aturan daerah, M3.3 selektor | T-S19 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S20 Pindah daerah tanpa sebab (karena derau) per jam | M3.2–M3.5 | T-S20 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S23 Jenis gangguan sinyal yang dapat disuntikkan saat uji berjalan | M5 panel gangguan, M2 injeksi | T-S23 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S24 Ketepatan bias yang disuntikkan | M5 panel gangguan, M2 injeksi | T-S24 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S25 Rentang bias yang dapat disuntikkan | M5 panel gangguan, M2 injeksi | T-S25 |
| P2 | O2 | N2 Pemenuhan batas proses (gugur) | F2 Pembatasan operasi | S29 Laju gas tercapai saat permintaan melebihi kapasitas, per kapasitas | M3.3 selektor kapasitas, M2 skenario | T-S29 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S04 Periode langkah model dinamik | M2.1 model dinamik mendekati ideal | T-S04 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S42 Kecepatan model dinamik terhadap waktu nyata, pada langkah S04 | M2.1 model dinamik mendekati ideal | T-S42 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S05 Periode pindai loop cepat pengendali | M3 siklus 100 ms/1 s, M2 langkah 10 ms | T-S05 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S06 Jitter periode pindai (persentil 99 |Ts − nominal|) | M3 siklus 100 ms/1 s, M2 langkah 10 ms | T-S06 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S08 Latensi dari data ukur valid ke perintah keluar | M3 siklus 100 ms/1 s, M2 langkah 10 ms | T-S08 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S12 Jumlah saluran analog perintah (kabel nyata) | M4 rantai sinyal, M3.1 kalibrasi | T-S12 |
| P3 | O3 | N3 Perintah tepat waktu (gugur) | F3 Pembaruan perintah | S14 Bingkai digital hilang atau rusak tanpa injeksi gangguan | M4 rantai sinyal, M3.1 kalibrasi | T-S14 |
| P4 | O4 | N4 Kemudahan penggunaan | F4 Status dan mode | S21 Lonjakan perintah saat pindah AUTO ↔ MANUAL | M3.3 pelacakan PI, M3.5 | T-S21 |
| P4 | O4 | N4 Kemudahan penggunaan | F4 Status dan mode | S22 Waktu masuk BACKUP setelah data tidak valid | M3.1 validasi, M3.5 mode | T-S22 |
| P4 | O4 | N4 Kemudahan penggunaan | F4 Status dan mode | S31 Waktu nyala sampai siap uji, tanpa komputer luar | M2 berkas/halaman ponsel, M3.6 log | T-S31 |
| P4 | O4 | N4 Kemudahan penggunaan | F4 Status dan mode | S32 Waktu pembaruan tampilan status | M3 OLED dan LED | T-S32 |
| P4 | O4 | N4 Kemudahan penggunaan | F4 Status dan mode | S40 Waktu pasang, dari kotak tertutup sampai uji berjalan | kotak, kartu petunjuk | T-S40 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S01 Selisih biaya tunak J model dinamik mendekati ideal di papan kilang terhadap v10, gangguan sama | M2.1 model dinamik mendekati ideal | T-S01 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S03 Konstanta waktu tiap loop model dinamik terhadap model loop acuan | M2.1 model dinamik mendekati ideal | T-S03 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S30 Waktu memuat konfigurasi baru, tanpa memprogram ulang | M2 berkas/halaman ponsel, M3.6 log | T-S30 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S33 Kelengkapan rekaman tiap uji | M2 berkas/halaman ponsel, M3.6 log | T-S33 |
| P5 | O5 | N5 Bukti kinerja | F5 Perekaman hasil | S34 Keterulangan kerugian terukur (3 ulangan, kondisi sama) | M2 berkas/halaman ponsel, M3.6 log | T-S34 |
| batasan B100 | | | | S36 Daya listrik total | M6 daya, kotak | T-S36 |
| batasan B100 | | | | S37 Ukuran luar (p × l × t) | M6 daya, kotak | T-S37 |
| batasan B100 | | | | S38 Massa (tanpa adaptor) | M6 daya, kotak | T-S38 |
| batasan B100 | | | | S39 Sumber daya | M6 daya, kotak | T-S39 |
| batasan B100 | | | | S41 Tegangan tertinggi di dalam kotak | M6 daya, kotak | T-S41 |

Cek celah: N1 → 9 spesifikasi, N2 → 11 spesifikasi, N3 → 7 spesifikasi, N4 → 5 spesifikasi, N5 → 5 spesifikasi; batasan → 5. Tidak ada kebutuhan tanpa spesifikasi, tidak ada spesifikasi tanpa asal.
