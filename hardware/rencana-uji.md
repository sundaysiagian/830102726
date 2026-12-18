# Rencana uji B500 dan pemisahan verifikasi–validasi

Verifikasi menjawab "apakah alat uji memenuhi spesifikasinya?" dan dilakukan tim terhadap S01–S42.
Validasi menjawab "apakah alat uji memenuhi kebutuhan pengguna?" dan dilakukan bersama pengguna. Keduanya dipisah [4, 7].

## 1. Verifikasi (tim, di alat uji)

Urutan: uji unit (modul) → uji integrasi (antarmuka AI/AO/D1–D4) → uji sistem (S01–S42) → uji ketahanan 8 jam [ASUMSI].
Instrumen: penganalisis logika 24 MHz [24], multimeter 4½ digit (lab, [ASUMSI]), meter daya USB, timbangan, stopwatch, skrip hitung ulang.

| ID | Besaran | Lulus bila (TA) | Prosedur | Alat | Jumlah ulangan |
|---|---|---|---|---|---|
| S01 | Selisih biaya tunak J model dinamik mendekati ideal di papan kilang terhadap v10, gangguan sama | ≤ 1 % J; semua titik di bawah batas | 10 titik gangguan sah dari himpunan D; bandingkan J papan dengan J v10 | log papan + berkas v10 | 10 |
| S02 | Galat kerugian (J − J*) model dinamik terhadap v10 | ≤ 20 USD/jam; semua titik di bawah batas | titik yang sama dengan S01; hitung J − J* di papan dan di v10 | log papan + berkas v10 | 10 |
| S03 | Konstanta waktu tiap loop model dinamik terhadap model loop acuan | ±20 %; 8 dari 8 loop di dalam batas | uji langkah terbuka pada 8 loop; cocokkan orde-1 + tunda | log papan | 8 |
| S04 | Periode langkah model dinamik | ≤ 10 ms; persentil 99 di bawah batas | catat waktu tiap langkah selama 1 jam | pin uji + penganalisis logika | 1 |
| S42 | Kecepatan model dinamik terhadap waktu nyata, pada langkah S04 | ≥ 10×; persentil 99 waktu hitung ≤ 1/10 langkah (TA) | jalankan 1 jam waktu kilang; ukur waktu hitung tiap langkah | pin uji + penganalisis logika | 1 |
| S05 | Periode pindai loop cepat pengendali | 100 ms; rerata dalam ±1 % | ukur selang antarpindai selama 1 jam | pin uji + penganalisis logika | 1 |
| S06 | Jitter periode pindai (persentil 99 |Ts − nominal|) | ≤ 5 ms; persentil 99 di bawah batas | data S05 | penganalisis logika 24 MHz [24] | 1 |
| S07 | Periode lapisan SOC dan kendali rasio | 1 s; rerata dalam ±1 % | ukur selang pembaruan setpoint selama 1 jam | penganalisis logika | 1 |
| S08 | Latensi dari data ukur valid ke perintah keluar | ≤ 100 ms; maksimum di bawah batas | beda waktu bingkai ukur terakhir dan perintah pertama, 1 jam | penganalisis logika | 1 |
| S09 | Galat total saluran analog ukur, setelah kalibrasi | ≤ 0,5 % rentang; semua titik di bawah batas | 11 titik 0–100 % rentang tiap saluran; bandingkan nilai kirim dan nilai baca | multimeter 4½ digit + log | 11 titik × 6 saluran |
| S10 | Resolusi saluran analog ukur | ≥ 12 bit; perubahan terbaca ≤ 1/4096 rentang | naikkan nilai kirim 1 kode; catat perubahan terkecil yang terbaca | log | 6 |
| S11 | Jumlah saluran analog ukur (kabel nyata) | ≥ 4; jumlah lulus S09 ≥ batas | hitung dan uji tiap saluran dengan S09 | daftar sinyal | 4 |
| S12 | Jumlah saluran analog perintah (kabel nyata) | ≥ 2; jumlah lulus ≥ batas | hitung dan uji dengan prosedur S09 | daftar sinyal | 2 |
| S13 | Jumlah sinyal ukur yang sampai ke pengendali (analog + digital) | 31; 31 dari 31 | periksa isi tiap bingkai terhadap daftar sinyal | log | 1 |
| S14 | Bingkai digital hilang atau rusak tanpa injeksi gangguan | ≤ 0,1 %; di bawah batas | hitung urutan dan CRC bingkai selama 1 jam | log | 1 |
| S15 | Lewatan (overshoot) CV pada perubahan setpoint, tiap loop | ≤ 10 %; semua loop di bawah batas | langkah setpoint 5 % rentang pada tiap loop | log CV | 5 loop × 3 |
| S16 | Waktu tunak 2 % di alat uji per waktu tunak simulasi acuan | ≤ 1,2; semua loop di bawah batas | langkah yang sama di alat uji dan di simulasi ideal dengan PI yang sama | log CV | 5 loop × 3 |
| S17 | Galat tunak CV, nilai sebenarnya di model papan | ≤ 0,5 % rentang; semua loop di bawah batas | rerata 60 s setelah tunak, tiap loop | log nilai sebenarnya | 5 loop × 3 |
| S18 | Pelanggaran batas proses sebenarnya selama skenario uji | 0; nol sampel melewati batas | periksa tiap sampel nilai sebenarnya terhadap batas | log model papan | semua uji |
| S19 | Waktu pindah daerah operasi setelah syaratnya terpenuhi | ≤ 3 pindai SOC (3 s); 10 dari 10 di bawah batas | skenario yang melintasi batas daerah R1–R2, 10 kali | log mode dan daerah | 10 |
| S20 | Pindah daerah tanpa sebab (karena derau) per jam | ≤ 1; di bawah batas | 1 jam pada titik dekat batas daerah, derau ukur nominal | log daerah | 1 |
| S21 | Lonjakan perintah saat pindah AUTO ↔ MANUAL | ≤ 0,5 % rentang; semua di bawah batas | 30 kali pindah mode tiap arah | log perintah | 30 tiap arah |
| S22 | Waktu masuk BACKUP setelah data tidak valid | ≤ 300 ms; semua di bawah batas | putus kabel, bingkai rusak, bingkai terlambat; 30 kali tiap jenis | penganalisis logika | 30 tiap jenis |
| S23 | Jenis gangguan sinyal yang dapat disuntikkan saat uji berjalan | 4; semua jenis tercatat | suntikkan tiap jenis satu kali dan periksa jejaknya di log | log | 4 |
| S24 | Ketepatan bias yang disuntikkan | ±0,5 % rentang; semua di dalam batas | 5 nilai bias; bandingkan nilai setel dan beda bacaan | multimeter + log | 5 |
| S25 | Rentang bias yang dapat disuntikkan | ±5 % rentang; kedua ujung mencapai batas | putar ke kedua ujung, ukur | multimeter | 2 |
| S26 | Rentang suhu air laut | 6–9 °C; kerugian terhitung pada semua titik | skenario pada ujung dan tengah rentang | log model papan | 3 |
| S27 | Rentang laju gas masuk (terhadap nominal) | 100–103 %; kerugian terhitung pada semua titik | skenario pada ujung rentang | log | 2 |
| S28 | Rentang fraksi nitrogen gas masuk | ±0,002; kerugian terhitung | skenario pada ujung rentang | log | 2 |
| S29 | Laju gas tercapai saat permintaan melebihi kapasitas, per kapasitas | ≥ 95 %; laju tercapai ≥ batas dan S18 = 0 | permintaan 110 % pada air laut 9 °C; kapasitas model 107,8 % | log | 3 |
| S30 | Waktu memuat konfigurasi baru, tanpa memprogram ulang | ≤ 5 menit; 5 dari 5 di bawah batas | muat berkas baru; ukur sampai uji pertama berjalan, 5 kali | stopwatch | 5 |
| S31 | Waktu nyala sampai siap uji, tanpa komputer luar | ≤ 60 s; 10 dari 10 di bawah batas | nyalakan dari mati, 10 kali | stopwatch | 10 |
| S32 | Waktu pembaruan tampilan status | ≤ 1 s; semua di bawah batas | ubah mode; ukur jeda ke tampilan, 30 kali | penganalisis logika | 30 |
| S33 | Kelengkapan rekaman tiap uji | 100 %; semua butir ada | audit isi log terhadap daftar butir rekaman | daftar periksa | semua uji |
| S34 | Keterulangan kerugian terukur (3 ulangan, kondisi sama) | ±5 USD/jam; sebaran di bawah batas | ulangi 3 skenario 3 kali | log | 3 skenario × 3 |
| S35 | Galat hitung kerugian di alat uji terhadap hitung ulang dari log | ≤ 1 USD/jam; semua uji di bawah batas | hitung ulang J dari log dengan skrip terpisah | log + skrip | semua uji |
| S36 | Daya listrik total | ≤ 30 W; maksimum di bawah batas | ukur arus dan tegangan tiap masukan DC selama uji 1 jam | meter daya DC | 1 |
| S37 | Ukuran luar (p × l × t) | ≤ 350 × 250 × 120 mm; ketiga sisi di bawah batas | ukur kotak tertutup | penggaris/jangka sorong | 1 |
| S38 | Massa (tanpa adaptor) | ≤ 2,5 kg; di bawah batas | timbang | timbangan digital | 1 |
| S39 | Sumber daya | adaptor DC bawaan papan kilang + 5 V DC untuk pengendali; berjalan tanpa sumber lain | jalankan uji 1 jam dari masukan yang disebut | meter daya DC | 1 |
| S40 | Waktu pasang, dari kotak tertutup sampai uji berjalan | ≤ 10 menit; 3 dari 3 di bawah batas | orang di luar tim mengikuti kartu petunjuk, 3 orang | stopwatch | 3 |
| S41 | Tegangan tertinggi di dalam kotak | ≤ 20 V DC; semua ≤ 20 V | ukur semua titik di dalam kotak | multimeter | 1 |

## 2. Validasi (pengguna)

| Tingkat (Pedoman [4]) | Kegiatan | Status |
|---|---|---|
| Masalah | Pak Risvan menilai apakah masalah dan kebutuhan (alat uji untuk menguji struktur kendali sebelum ke DCS) sesuai dengan pekerjaannya | pertanyaan dikirim 18 Des. 2026; **menunggu konfirmasi** |
| Pemangku kepentingan / ahli | Pak Risvan meninjau spesifikasi TA dan Ideal | direncanakan setelah jawaban di atas |
| Prototipe | Pak Risvan memuat satu struktur SOC, menjalankan 3 skenario, dan menilai apakah laporan kerugian menjawab pertanyaannya | direncanakan B500 |
| Lapangan | tidak dilakukan: alat uji tidak terhubung ke kilang (TRL ≈ 4) | di luar batas TA |

Tidak ada jawaban pengguna yang ditulis sebelum diterima.
