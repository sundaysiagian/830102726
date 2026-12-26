<!-- Salinan teks dari Modul-sidang-4-Jan.pdf (88 halaman). Gambar hanya ada di PDF. -->

TA2627.01.038 · LNG Control

# Modul sidang

Panduan memahami proposal, spesifikasi, rancangan, dan slide, supaya kamu mampu menjelaskan proyek LNG Control sendirian.

Proyek ini merancang alat uji di meja lab untuk mencoba sistem kendali kilang gas alam cair sebelum diajukan ke kilang. Modul ini mengajarkannya dari nol, merangkum dokumennya, lalu melatih jawabanmu di depan penguji.

| | |
|---|---|
| Seminar | Senin, 4 Januari 2027, 08.00–10.00, Ruang 1 (Ruang Seminar LSKK) |
| Penguji 1 | Rahmat Mulyawan (dosen Monev, yaitu monitoring dan evaluasi) |
| Penguji 2 | I. Hilton P. Tnunay (terbaca dari foto jadwal terbaru) |
| Pembimbing | Nur Ahmadi, Anggera Bayuwindra, Risvan Dirza |
| Susunan acara | Pembukaan 5 menit, pemaparan 30, tanya jawab 65, demo PoC (Proof of Concept) 15, penutup 5 |

Tabel resmi mencetak tanggalnya "04-Dec-26". Tanggal itu tertulis setelah 31 Desember dan harinya Senin, jadi kemungkinan besar salah ketik untuk 4 Januari 2027. Foto jadwal terbaru agak buram, jadi pastikan tanggal dan nama kedua penguji ke panitia.

**Prioritas belajar dan latihan**

| | |
|---|---|
| Pahami dulu | Bab 1 dan bab 2. Dua bab ini cukup untuk memahami proyeknya tanpa membuka dokumen lain. Semua bab berikutnya memakai istilah yang dijelaskan di sini. |
| Paling sering ditanya | **B100:** subbab 3.4–3.6 dan 9.2 (persiapan untuk Pak Hilton). **B200 dan B300:** subbab 4.2, 5.1–5.5, subbab 8.1–8.3 (cara menanggapi sanggahan penguji), dan 9.1 (Pak Rahmat). |
| Dilatih dengan suara | Naskah tiap slide di bab 10. |
| Cukup dibaca sekali | Bab 6, bab 7, subbab 8.4, bab 12, dan bagian yang bertanda Detail . Buka lagi kalau penguji masuk ke sana. |

## Daftar isi

Jadwal belajar per malam 3 1. Seluruh proyek dalam satu cerita 5 2. Konsep yang perlu dipahami 10 3. B100: kenapa proyek ini ada 19 4. B200: alatnya harus mampu apa 25 5. B300: alatnya disusun bagaimana 29 6. Bagian Yoga yang perlu kamu kuasai 36 7. Cara dokumennya dibuat dan peran tiap audit 37 8. Mempertahankan desain 41 9. Tanya jawab (65 menit) 48 10. Naskah tiap slide (pemaparan 30 menit) 56 11. Lembar angka dan daftar istilah 82 12. Sumber untuk memeriksa modul ini 86

### Cara membaca rujukan

B200 h.8 berarti halaman 8, sesuai nomor di bagian bawah halaman dokumen yang sudah ditandatangani. s17 berarti slide 17 di TA262701038_SemproFinal.pdf, sedangkan S17 dengan huruf besar berarti spesifikasi nomor 17. B100 yang dipakai adalah revisi 002 (31 halaman), B200 revisi 003 (15 halaman), dan B300 revisi 002 (17 halaman). Deck-nya 62 slide. Rujukan hanya untuk memeriksa bukti; penjelasannya ada di modul ini.

### Dari mana sebuah angka berasal?

Sebut asal angkanya setiap kali kamu menyebut angkanya. Ada enam jenis, dan satu angka bisa campuran. Biaya tunai, misalnya, menjumlahkan harga yang sebagian masih asumsi.

| Jenis bukti | Artinya | Contoh |
|---|---|---|
| **Hasil simulasi** | Keluar dari model kilang, bukan dari kilangnya. | Kerugian terburuk 281,4 USD/jam; waktu tunda terkecil 0,28 s |
| **Keputusan dan target** | Dipilih oleh tim. Bisa dipertahankan dengan alasan, tidak bisa "salah ukur". | Scan 100 ms; batas error 1%; 19 spesifikasi wajib |
| **Penilaian tim** | Skor yang diberikan tim dengan kriteria tertulis. | SOC 0,403; arsitektur A3 4,20 |
| **Perhitungan desain** | Dihitung dari datasheet, rumus, dan pilihan desain. | Error saluran ukur 3,24 mV; latensi 11,1 ms; daya 26,0 W; kenaikan suhu 18 K |
| **\[ASUMSI\]** | Perkiraan tim yang belum punya sumber luar. | Banyak batas TA, sebagian harga, massa enclosure 1,11 kg |
| **Hasil pengukuran** | Dibaca dari alat fisik. | **Belum ada di dokumen yang dikumpulkan** |

Jangan menyebut hasil perhitungan sebagai hasil pengukuran. "Menurut perhitungan desain, error saluran ukurnya 3,24 mV" itu benar. "Error alat kami 3,24 mV" itu salah, karena alatnya belum dibuat.

Istilah yang lazim di lab tetap ditulis dalam bahasa Inggris, misalnya error dan overshoot. Artinya dijelaskan saat pertama muncul dan dikumpulkan di bab 11. Label **Ilustrasi** berarti angkanya sengaja dipilih untuk menerangkan konsep dan tidak boleh dikutip sebagai angka proyek.

## Jadwal belajar per malam

Jadwal ini menganggap kamu bisa belajar sekitar pukul 19.30–23.00. Bab 1 dan 2 dibagi ke dua malam, karena semua bab lain bergantung pada keduanya. Setiap malam punya **hasil** yang bisa kamu periksa sendiri. Kalau hasilnya belum tercapai, ulangi bagian itu sebelum lanjut. Kalau waktumu sedikit, kerjakan kolom kanan saja. Mulai setiap malam dengan sepuluh menit mengingat. Tulis angka dari malam sebelumnya tanpa melihat, lalu cocokkan dengan bab 11.

| Malam | Rencana lengkap (sekitar 3 jam) | Hasil yang harus bisa kamu tunjukkan | Minimum (60 menit) |
|---|---|---|---|
| **Jum 25 Des** ; Kilang dan SOC | Kirim tiga pesan di bawah tabel ini. Baca bab 1 dan subbab 2.1–2.4 pelan-pelan. | Gambar satu siklus pendinginan dan tiga siklus MFC tanpa melihat. Jelaskan kenapa titik termurah berpindah. Ulangi contoh c = 14. | Bab 1, lalu ceritakan ulang sekali. |
| **Sab 26 Des** ; Kendali dan sinyal | Subbab 2.5–2.12, termasuk uji pemahaman. Tutup semuanya, lalu rekam cerita dua menit dari subbab 1.7. | Gambar peta sinyal di 2.8. Hitung satu contoh suhu ke tegangan dan satu contoh SIMC. | Subbab 2.1–2.5 dan 2.8. |
| **Min 27 Des** ; B100 dan B200 | Bab 3 sambil membuka B100 h.9–23, lalu bab 4 sambil membuka B200 h.6–9. | Ceritakan B100 dalam 1,5 menit. Jelaskan satu spesifikasi dari tiap kelompok: yang diukur, batasnya, dan cara ujinya. | Subbab 3.1–3.5 dan 4.2. |
| **Sen 28 Des** ; B300 dan demo | Bab 5, lalu hitung ulang angka di 5.5. Satu jam terakhir untuk membaca Panduan Demo PoC, menjalankan demonya sampai muncul SIAP DEMO, dan mencoba tiap bagian sekali. | Gambar alat sebagai satu kotak (level 0) dan isi kotaknya (level 1). Dapatkan lagi 3,24 mV, 11,1 ms, dan 26 W. | Subbab 5.1–5.4, lalu jalankan demo sekali. |
| **Sel 29 Des** ; Mempertahankan desain | Bab 6 dan subbab 8.1–8.3, lalu ucapkan tujuh argumennya sampai terdengar seperti kalimatmu sendiri. Satu jam terakhir untuk 14 pertanyaan B100 di subbab 9.2. | Jawab tiap argumen tanpa membaca: posisi, dasar, dan syarat yang membuat kamu berubah pikiran. | Tujuh argumen di 8.2, tabel 8.3, dan subbab 9.2. |
| **Rab 30 Des** ; Naskah slide 1–12 | Bab 7, lalu naskah slide 1–12 dengan stopwatch. Jalankan demo dua kali mengikuti Panduan Demo PoC. | Selesai dalam 15,5 menit, paling jauh meleset 1 menit. | Slide 1–12 sekali, demo sekali. |
| **Kam 31 Des** ; Malam ringan | Naskah slide 13–24 dengan stopwatch. Berhenti setelah 90 menit. | Selesai dalam 13 menit. | Slide 13–24 sekali. |
| **Jum 1 Jan** ; Latihan penuh pertama | Paparan penuh dengan stopwatch, lalu demo penuh. Setelah itu **siapkan video cadangan**. File Video-Demo-PoC.mp4 sudah ada di folder PoC. Lebih baik lagi kalau kamu merekam demonya di laptopmu sendiri. Simpan di laptop, flash disk, dan ponsel, lalu putar sekali. | Paparan 28–30 menit, demo sekitar 6 menit, dan video terbukti bisa diputar. | Simpan dan putar video cadangan. Bagian ini jangan dilewati. |
| **Sab 2 Jan** ; Simulasi tanya jawab | Tanya jawab 65 menit dari bab 9: 25 menit pertama khusus B100 (subbab 9.2), sisanya B200, B300, dan bab 8. Minta seseorang mengacak pertanyaannya. Jawab di bawah satu menit, lalu buka slide-nya. Latihan paparan kedua. Kemas barang dan tidur sebelum pukul 22.00, karena shuttle berangkat pukul 06.00. | Dua puluh jawaban di bawah satu menit, masing-masing dengan slide yang tepat. | 10 pertanyaan B100 dan 10 pertanyaan lain, lalu berkemas. |
| **Min 3 Jan** ; Perjalanan dan gladi | 06.00–10.00 di shuttle: dengarkan rekaman paparan dan cerita B100, lalu baca subbab 3.5 dan bab 11, tanpa membuka laptop. Setelah tiba, makan dan istirahat. Sore hari, gladi penuh 120 menit dengan pakaian formal. Coba proyektor kalau ruangannya buka, tetapi jangan diandalkan karena hari Minggu. Tidur pukul 22.00. | Satu gladi penuh tanpa berhenti. | Satu kali paparan penuh dan demo, lalu tidur. |
| **Sen 4 Jan** ; Seminar 08.00 | 05.45 bangun dan sarapan. 06.30 ucapkan kalimat pembuka dan penutup saja. 07.15 tiba di LSKK, sambungkan laptop, coba satu tombol lampiran, lalu nyalakan demo dan biarkan berjalan. 07.50 ponsel dimatikan, air minum siap. | Demo berjalan sebelum 08.00. | Sama. |

Tanggal di deck tertulis 20 Desember 2026, yaitu tanggal pengumpulan. Itu bukan kesalahan. Dokumen yang sudah ditandatangani tidak diubah selama belajar; kalau kamu menemukan kesalahan di dalamnya, catat dan sampaikan ke pembimbing.

**Tiga pesan untuk dikirim pada 25 Desember**

1.  **Panitia:** pastikan tanggalnya (tabel mencetak 04-Dec-26) dan nama kedua penguji, lalu tanyakan apakah kedua anggota wajib berbicara.
2.  **Yoga:** minta hadir, dan minta satu hal saja, yaitu jawaban satu menit untuk "apa bagian Anda?". Tetap bersiap seolah tidak ada balasan.
3.  **Pemegang Jetson dan ESP32:** tanyakan keberadaannya. Keduanya tercatat milik tim ( B300 h.15 ). Tercatat milik tim belum tentu siap dipakai, jadi tanyakan juga apakah masih menyala.

### Kalau ESP32 atau Jetson ada di tanganmu

- ESP32 dan kabel micro-USB DATA), jadi pasang paling lambat 29 Desember.
- **Jetson, waktu hitung (S01):** jalankan `bash model/emulator/bench_jetson.sh` dari repositori, lalu baca baris dengan Δt 0,05 s. Δt adalah selang antara dua hitungan model (50 ms), dan batas waktu hitungnya 5 ms. Yang diukur hanya waktu hitung modelnya, belum termasuk pembacaan konverter, Wi-Fi, dan penyimpanan rekaman (log). Jadi, sebut hasilnya "pengukuran awal", bukan "S01 sudah lulus".
- **Jetson, waktu nyala (S23):** nyalakan sepuluh kali dan catat waktunya. Batasnya 120 s sampai layar di kedua board menampilkan "INIT selesai". Waktu boot, yaitu waktu menyalakan sistem operasinya, baru sebagian dari itu.

Catat semua hasilnya, termasuk yang melewati batas, dan sebut sebagai hasil baru setelah dokumen ditandatangani.

**Barang bawaan:** laptop dan charger, adaptor HDMI, deck dalam PPTX dan PDF di laptop dan flash disk, demo beserta videonya, B100, B200, dan B300 cetak yang sudah diberi penanda, cetakan bab 11, pakaian formal, dan air minum.

## 1 Seluruh proyek dalam satu cerita

Bab ini tidak menganggap kamu sudah tahu apa pun tentang kilang LNG. Urutannya: apa yang dilakukan kilang, kenapa biayanya bisa berubah, metode kendali apa yang dipilih, dan kenapa produk akhirnya sebuah alat uji di meja lab.

Mulai dari sini, tiga label menandai kedalaman penjelasan. Intuisi adalah gagasan utamanya, cukup untuk memahami bab berikutnya. Mekanisme berisi cara kerja dan rumusnya. Untuk penguji berisi rincian yang baru diperlukan kalau pertanyaannya mendalam. Tulisan \[BELUM JELAS\] menandai hal yang tidak dijawab dokumen kita, jadi jangan ditebak.

### 1.1 Mendinginkan gas sampai mencair

Gas alam memakan tempat sangat besar. Setelah didinginkan sampai sekitar −162 °C pada tekanan atmosfer, gas itu mencair dan volumenya tinggal kira-kira 1/600. Wujud cair ini disebut **liquefied natural gas (LNG)**, dan dalam bentuk inilah gas bisa diangkut kapal tanker. Kilang yang menjadi objek proyek ini adalah Hammerfest LNG di Pulau Melkøya, Norwegia.

Di dalam kilang ada dua aliran yang tidak pernah bercampur. **Gas umpan** adalah gas alam yang ingin dicairkan. Gas ini masuk hangat, keluar sebagai LNG, lalu dijual. **Refrigeran** adalah fluida pendingin yang terus berputar di dalam pipa tertutup, seperti cairan pendingin di dalam kulkas. Tugasnya hanya memindahkan panas dari gas umpan ke air laut.

\[Gambar, tulisan di dalamnya: 2. Pendingin air laut \| panas dibuang, uap mengembun \| 3. Valve ekspansi \| tekanan turun, \| suhu ikut turun \| 4. Penukar panas \| refrigeran menyerap panas \| lalu menguap \| 1. Kompresor \| tekanan dan suhu naik \| (memakai energi) \| uap panas, tekanan tinggi \| cairan, tekanan tinggi \| dingin, tekanan rendah \| uap, tekanan rendah \| gas alam hangat \| gas alam lebih dingin\]

Satu siklus pendinginan. Panah biru adalah refrigeran yang berputar, dan panah hijau adalah gas alam yang lewat sekali saja.

Intuisi Kulkas bekerja dengan cara yang sama: panas diambil dari dalam lemari, lalu dibuang lewat bagian belakangnya. Panas tidak mau berpindah sendiri dari tempat dingin ke tempat hangat, jadi harus ada kompresor yang bekerja. Bedanya, kulkas hanya menahan makanan pada beberapa derajat, sedangkan kilang ini harus mencapai −155 °C dan membuang panasnya ke air laut.

Mekanisme Kompresor menaikkan tekanan uap refrigeran. Pada tekanan tinggi, uap itu bisa mengembun walaupun pendinginnya hanya air laut beberapa derajat di atas nol. Cairannya lalu melewati valve ekspansi, sehingga tekanan dan suhunya turun. Refrigeran yang sudah dingin ini menyerap panas gas umpan di penukar panas sampai menguap, lalu kembali ke kompresor. Seluruh kompresor kilang di model kami memerlukan daya poros 139,52 MW pada kondisi nominal, dan inilah pemakai energi terbesarnya.

### 1.2 Kenapa tiga siklus?

Satu siklus sulit mendinginkan gas dari 12 °C sampai −155 °C dengan hemat. Kalau refrigerannya jauh lebih dingin daripada gas yang didinginkan, sebagian kerja kompresor terbuang, karena refrigeran sudah dibuat lebih dingin daripada yang diperlukan. Jadi, yang dijaga kecil adalah **selisih suhu antara refrigeran dan gas umpan di dalam penukar panas**.

Hammerfest membagi pekerjaan itu ke tiga siklus yang bertingkat. **Precooling (PR)** mendinginkan awal, **liquefaction (LR)** mencairkan, dan **subcooling (SR)** mendinginkan cairannya lebih lanjut. Siklus yang lebih hangat juga membantu mendinginkan refrigeran siklus yang lebih dingin. Karena itu, perubahan di satu siklus ikut terasa di dua siklus lainnya. Karena refrigerannya berupa campuran dan siklusnya bertingkat, susunan ini disebut **Mixed Fluid Cascade (MFC)**.

\[Gambar, tulisan di dalamnya: gas alam 12 °C \| LNG \| −155 °C \| Precooling (PR) \| etana + propana \| Liquefaction (LR) \| terutama etana \| Subcooling (SR) \| metana + etana + nitrogen \| panas \| panas \| panas \| panas akhirnya dibuang ke air laut lewat pendingin tiap siklus \| Panah merah: arah perpindahan panas. Garis hijau: jalur gas alam. Refrigeran berputar di dalam kotaknya sendiri.\]

Tiga siklus MFC, disederhanakan. Setiap kotak berisi siklus lengkap seperti gambar sebelumnya.

\[Gambar, tulisan di dalamnya: Precooling 1 \| Precooling 2 \| Liquefaction \| Subcooling \| 12 °C \| −19,7 °C \| −52,3 °C \| −85,4 °C \| −155 °C \| suhu \| gas\]

Suhu gas alam di sepanjang penukar panas, menurut model pada kondisi nominal (hasil simulasi). Sumbu tegaknya suhu. Garis mendatar menandai perpindahan ke penukar panas berikutnya.

Grafik itu memuat empat tahap, padahal siklusnya tiga. Penyebabnya, siklus precooling menguapkan refrigerannya pada dua tekanan dan memakai dua penukar panas, sehingga tercatat dua kali. Grafik berhenti di −155 °C, sedangkan LNG di kapal bersuhu −162 °C. Pada −155 °C, LNG masih bertekanan tinggi. Suhu −162 °C baru tercapai ketika tekanannya diturunkan sampai mendekati atmosfer, dan peralatan itu berada di luar batas model kami.

### 1.3 Komposisi refrigeran

**Komposisi** adalah perbandingan bahan di dalam campuran refrigeran. Tiap siklus memakai campuran yang berbeda.

| Siklus | Isi campuran di kondisi nominal (persen mol) | Suhu gas yang ditangani |
|---|---|---|
| Precooling (PR) | etana 73,1; propana 26,9 | 12 sampai −52,3 °C |
| Liquefaction (LR) | etana 87,6; metana 9,1; propana 3,3 | −52,3 sampai −85,4 °C |
| Subcooling (SR) | metana 64,9; etana 27,7; nitrogen 7,4 | −85,4 sampai −155 °C |

Intuisi Zat murni seperti air mendidih pada satu suhu. Campuran mendidih sambil suhunya naik sedikit demi sedikit. Kalau perbandingan bahannya tepat, suhu refrigeran bisa mengikuti turunnya suhu gas dari ujung ke ujung, sehingga selisihnya tetap kecil dan kompresor bekerja lebih ringan. Karena itu, komposisi ikut menentukan biaya.

Mekanisme Komposisi tidak bisa diubah dengan memutar satu kenop. Bahannya harus ditambahkan atau dikeluarkan dari pipa, sehingga perubahannya lambat. Dalam rancangan kami, tiga **kendali rasio**, yaitu FF-1, FF-2, dan FF-3, mengatur aliran bahan penambah (disebut make-up) ke siklus LR, SR, dan PR. Laju penambahnya dihitung sebagai perbandingan terhadap laju refrigeran yang berputar, dan dari situlah nama "rasio". Komposisi juga tidak bebas diubah: campuran yang berubah menggeser suhu pengembunannya, sehingga cairan bisa ikut masuk ke kompresor dan merusaknya.

Untuk penguji Model kami memperkirakan komposisi yang lebih baik menghemat 163,25 USD/jam pada kondisi nominal. Angka itu mengandaikan tersedianya aliran etana dan propana tambahan. Dengan sumber yang tergambar di diagram perpipaan kilang, penghematannya nol, karena aliran itu kebanyakan berisi metana. \[BELUM JELAS: apakah aliran etana dan propana itu benar bisa disambungkan ke tiga siklus ini, dan lewat mana kelebihan refrigerannya dikeluarkan? Dokumen kita menandainya sebagai asumsi.\]

### 1.4 Masalah yang ingin diselesaikan

**Titik operasi** adalah kumpulan suhu, tekanan, dan laju alir saat kilang berjalan. Untuk jumlah LNG yang sama, ada banyak titik operasi yang bisa dipakai, dan salah satunya paling murah. Sayangnya, titik termurah itu berpindah.

Contohnya air laut. Kalau air laut lebih hangat, refrigeran lebih sulit mengembun. Tekanannya harus dinaikkan, sehingga kompresor bekerja lebih berat. Di model kami, kenaikan suhu air laut dari 6 ke 9 °C menaikkan biaya terbaik dari 18.220 menjadi 18.832 USD/jam, atau sekitar 3,4%. Kenaikan itu tidak bisa dihindari. Yang bisa dihindari adalah biaya tambahan kalau setelannya masih memakai setelan untuk air laut 6 °C.

Menghitung ulang titik termurah selama kilang berjalan memerlukan model lengkap dan komputasi yang berat. **Self-Optimizing Control (SOC)** mengambil cara lain. Sebelum operasi, kita mencari gabungan beberapa pengukuran yang nilainya hampir sama di semua titik termurah, untuk gangguan yang memang sudah diperhitungkan. Saat operasi, pengendali sederhana cukup menjaga gabungan itu tetap di nilai targetnya. Kilang pun ikut bergeser mendekati titik termurah yang baru. Contoh angkanya ada di subbab 2.3.

### 1.5 Dari masalah kilang ke alat uji

Bagian ini paling sering membingungkan, karena masalahnya ada di kilang sedangkan produknya ada di meja lab. Penghubungnya adalah empat kalimat berikut.

1.  Titik termurah kilang berpindah, dan komposisi refrigerannya selama ini tidak ikut diatur saat operasi.
2.  B100 membandingkan tiga metode kendali dan memilih SOC, karena perhitungan beratnya selesai sebelum operasi.
3.  Untuk kilang LNG, studi SOC yang kami rujuk menilai metodenya di komputer. Padahal, sinyal di perangkat kendali fisik bercampur noise, dibulatkan, datang terlambat, dan sensornya bisa rusak.
4.  Struktur kendali itu perlu dicoba dulu di perangkat fisik sebelum diajukan ke kilang. Tim tidak punya akses ke kilang, jadi yang dibuat adalah alat untuk mencobanya.

Di B100, produknya masih ditulis sebagai **pengatur setpoint**, yaitu pengendali yang menentukan nilai target untuk kendali dasar kilang. Pengendali itu akan diuji dengan prototipe. Di B200 dan B300, **alat ujinya yang menjadi produk**, sedangkan metode SOC dan model kilang menjadi isinya. Alasannya, spesifikasi harus menjelaskan benda yang bisa dirancang, dibuat, dan diukur sendiri oleh tim. Penghematan di kilang tidak memenuhi syarat itu.

### 1.6 Produknya: satu kotak, dua board

Alatnya berupa satu kotak di meja lab yang berisi dua komputer kecil. **Jetson** adalah komputer kecil yang cukup kuat untuk menghitung tiruan kilang. **ESP32** adalah mikrokontroler, yaitu komputer satu chip yang biasa dipakai untuk mengendalikan alat. Tiruan kilang di Jetson disebut **emulator**. Cara menguji dengan pengendali fisik dan proses tiruan seperti ini disebut **hardware-in-the-loop (HIL)**.

\[Gambar, tulisan di dalamnya: Kilang Hammerfest \| tidak tersambung \| ke alat \| data publik \| Model v10 \| steady state, mencari \| titik termurah \| dipakai untuk \| File konfigurasi \| H, c_s, aturan daerah, \| batas, setelan PI \| merancang \| Produk kita: alat uji hardware-in-the-loop \| Emulator dinamik \| kilang tiruan yang berubah \| menurut waktu (Jetson) \| Rantai sinyal \| DAC, kabel, filter, ADC \| + panel gangguan \| Pengendali \| SOC, PI, batas, mode \| (ESP32) \| atas: pengukuran ke pengendali · bawah: perintah ke emulator \| diringkas menjadi \| dimuat sebelum uji\]

Posisi produk. Model v10 adalah model kilang milik tim (versi kesepuluh). Kotak merah membedakan alat ini dari simulasi biasa, karena sinyal di sana benar-benar menjadi tegangan listrik.

Model v10 disusun dari literatur dan data yang terbuka untuk umum. Proyek ini tidak memakai data operasi Hammerfest, dan alatnya tidak tersambung ke kilang.

**Contoh satu pengujian.** Pengguna memilih skenario "air laut naik dari 6 ke 9 °C", lalu menambahkan bias pada sinyal suhu LNG. **Bias** adalah pergeseran bacaan yang tetap, misalnya suhu sebenarnya −155 °C tetapi terbaca −156 °C.

1.  Emulator menghitung kilang yang air lautnya menghangat, sehingga suhu LNG di model mulai naik.
2.  Suhu itu dikirim sebagai tegangan, ditambah bias, lalu dibaca pengendali.
3.  Pengendali menghitung perintah baru berdasarkan bacaan yang salah tadi, lalu mengirimkannya kembali ke emulator.
4.  Alat merekam suhu sebenarnya di model, suhu yang terbaca, dan perintahnya. Dari rekaman itu terlihat apakah suhu LNG melewati batas dan berapa lama pulihnya.

### 1.7 Lima dokumen, lima pertanyaan

Tugas akhir ini ditulis dalam lima dokumen berurutan. B100 adalah proposal, B200 spesifikasi, B300 rancangan, B400 pembuatan, dan B500 pengujian.

| Dokumen | Pertanyaannya | Jawaban dan statusnya |
|---|---|---|
| **B100** | Masalahnya apa, dan metode kendali mana yang dipilih? | SOC, dengan skor 0,403. Skor tiga metode kalau dijumlahkan sama dengan 1. Sudah ditandatangani. |
| **B200** | Alat ujinya harus mampu apa? | 45 spesifikasi, 19 di antaranya wajib lulus. Sudah ditandatangani. |
| **B300** | Alat ujinya disusun bagaimana? | Arsitektur A3, yaitu dua board dengan sinyal analog dan digital. Nilainya 4,20 pada skala 5. Sudah ditandatangani. |
| **B400** | Bagaimana alatnya dibuat? | Tahap resminya belum dimulai. Persiapannya sudah ada: program emulator dan demo satu loop di laptop. |
| **B500** | Apakah alatnya memenuhi spesifikasi? | Belum dimulai. Belum ada hasil ukur di perangkat keras. |

**Versi dua menit untuk diucapkan**

"Kilang LNG Hammerfest mendinginkan gas alam sampai menjadi cair dengan tiga siklus pendingin bertingkat. Energi terbesarnya dipakai kompresor. Masalahnya, titik operasi yang paling murah berpindah saat suhu air laut atau laju gas berubah. Di B100 kami membandingkan tiga metode kendali, dan yang terpilih adalah self-optimizing control atau SOC. Idenya, gabungan beberapa pengukuran dijaga tetap, supaya kilang selalu dekat titik termurahnya tanpa menghitung optimasi terus-menerus.

Untuk kilang LNG, studi yang kami rujuk menilai SOC di simulasi, dan pengaruh perangkatnya hanya diasumsikan. Di perangkat fisik, sinyal bercampur noise, resolusinya terbatas, datangnya terlambat, dan sensornya bisa rusak. Karena itu, produk kami adalah alat uji hardware-in-the-loop. Kilangnya kami modelkan di satu board, pengendalinya berjalan di board lain, dan sebagian sinyalnya lewat tegangan analog yang bisa kami ganggu dengan sengaja.

B200 menetapkan 45 spesifikasi, 19 di antaranya wajib lulus. B300 memilih arsitektur dua board. Menurut perhitungan desain, error, latensi, daya, dan biayanya di dalam batas. Berikutnya, di B400 dan B500, kami membangun alatnya dan mengukur semua angka itu."

## 2 Konsep yang perlu dipahami

Bab ini mengikuti urutan sebab-akibat. Kita mulai dari biaya dan batas kilang, lanjut ke cara SOC dan PI bekerja, lalu melihat perjalanan satu sinyal di dalam alat uji.

### 2.1 Biaya J, biaya terbaik J\*, dan kerugian

**J** adalah biaya operasi yang dihitung model, dalam USD per jam. Isinya dua, yaitu bahan bakar turbin gas yang menggerakkan kompresor dan biaya emisi CO₂-nya. Gaji, perawatan, dan harga gas umpan tidak dihitung. **J\*** (dibaca "J bintang") adalah J terendah yang bisa dicapai model pada gangguan yang sama, tanpa melanggar batas proses.

Pada kondisi nominal, bahan bakarnya 11.663,05 dan biaya CO₂-nya 6.556,90, sehingga J\* = **18.219,95 USD/jam** (hasil simulasi, B200 h.14 ). **Kondisi nominal** adalah titik acuan model: air laut 6 °C; gas umpan 12 °C, 62 bar, sekitar 627 ton per jam dengan 94,6% mol metana; dan LNG keluar pada −155 °C.

**Kerugian = J − J\*.** Jadi, kerugian di sini berarti selisih terhadap operasi terbaik, bukan rugi usaha. Kilang yang untung besar pun tetap punya kerugian dalam arti ini.

### 2.2 Batas aktif dan derajat kebebasan

Intuisi Bayangkan kamu menyalakan AC dan diminta menjaga ruangan paling hangat 25 °C dengan biaya listrik serendah mungkin. Kamu pasti menyetelnya tepat di 25 °C, karena mendinginkan lebih jauh hanya menambah biaya. Batas yang tersentuh persis di titik termurah seperti ini disebut **batas aktif**. Di kilang, contohnya suhu LNG yang tidak boleh lebih hangat dari −155 °C.

**Derajat kebebasan** adalah banyaknya hal yang masih bebas diatur. Kalau alat punya dua kenop dan satu kenop harus dipakai untuk menjaga satu batas, tinggal satu kenop yang bebas dipakai untuk menghemat. Contoh ini berlaku selama setiap batas benar-benar menghabiskan satu kenop.

Mekanisme Di v10 ada 16 besaran operasi: 4 suhu gas di keluaran penukar panas, 8 tekanan refrigeran, dan 4 laju alir refrigeran. Di titik termurah, 12 batas aktif menghabiskan 12 di antaranya. Sisanya **empat** derajat kebebasan, dan SOC menentukan cara memakai yang empat itu.

| 12 batas aktif (nominal) | Jumlah | Kenapa batas ini ada |
|---|---|---|
| Suhu LNG paling hangat −155 °C | 1 | Syarat produknya. Lebih dingin berarti lebih mahal. |
| Superheat minimal 10 K | 4 | Uap yang masuk ke kompresor harus benar-benar kering. **Superheat** adalah selisih suhu uap terhadap **titik embunnya**, yaitu suhu saat tetes cairan pertama muncul. Superheat 0 K berarti uap tepat mulai mengembun, bukan suhu nol mutlak. |
| Kemampuan penukar panas | 4 | Ukuran penukar panas sudah tetap. Batasnya tersentuh ketika seluruh kemampuan memindahkan panasnya (disebut UA) sudah terpakai. |
| Tekanan keluar kompresor SR paling tinggi 60 bar | 1 | Tekanan tertinggi yang diizinkan di model. |
| Daya motor LR | 1 | Motor tidak boleh melewati kemampuannya. |
| Pengembunan di siklus PR | 1 | Tekanannya harus cukup supaya refrigeran mengembun seluruhnya dengan air laut. |

Untuk penguji Makalah Jensen dan Skogestad yang dirujuk B100 memakai hitungan lain: 26 variabel, 12 habis untuk batas aktif, 1 untuk laju gas umpan, sehingga tersisa 13. Sembilan di antaranya komposisi refrigeran, yang di makalah itu **tidak diubah selama operasi**, sehingga tersisa 4. Angka 26 dan 16 berbeda karena daftar variabelnya berbeda. Sama-sama berakhir di empat adalah kebetulan yang menarik, bukan bukti bahwa kedua model sama.

### 2.3 SOC dan persamaan c = Hy

Intuisi Pengemudi yang ingin irit tidak menghitung rumus mesin. Ia cukup menjaga putaran mesin di kisaran tertentu, dan mobilnya tetap irit di jalan datar maupun sedikit menanjak. SOC mencari "putaran mesin" untuk kilang, yaitu angka yang kalau dijaga membuat biaya tetap dekat titik terbaik.

Mekanisme Angka itu biasanya bukan satu pengukuran, melainkan gabungan beberapa pengukuran:

c = H y

| | |
|---|---|
| **y** | Daftar 17 pengukuran: 3 suhu gas antartahap, 7 tekanan refrigeran, 4 laju alir refrigeran, dan 3 suhu di sekitar kompresor. |
| **H** | Tabel bobot. Satu baris untuk satu angka gabungan. Bobot inilah yang membuat kelvin, bar, dan laju alir bisa dijumlahkan. |
| **c** | Angka gabungan, tiga atau empat buah. Inilah yang dijaga. |
| **c_s** | Nilai target untuk c. Dihitung dari titik termurah model sebelum operasi, lalu dimuat bersama H lewat file konfigurasi. |

**Ilustrasi, bukan H proyek.** Ambil dua pengukuran yang sudah dibuat tanpa satuan, dengan c = 0,6·y₁ + 0,4·y₂. Pada kondisi awal, titik termurahnya y₁ = 10 dan y₂ = 20, sehingga c = 6 + 8 = **14**. Setelah air laut menghangat, titik termurahnya pindah ke y₁ = 12 dan y₂ = 17, tetapi c = 7,2 + 6,8 = **14** juga. Jadi, targetnya tetap 14.

Misalkan sesaat setelah air laut menghangat, y₁ sudah naik ke 12 sedangkan y₂ masih 20. Maka c = 7,2 + 8 = 15,2, lebih besar 1,2 daripada target. Pengendali tidak tahu air lautnya berubah. Ia hanya melihat selisih 1,2, lalu mengubah perintahnya sampai c kembali ke 14. Dalam contoh ini, perintah itu menurunkan y₂ ke 17, dan kilang sampai di titik termurah yang baru.

Contoh itu juga memperlihatkan kelemahannya. Banyak pasangan y₁ dan y₂ yang menghasilkan 14, dan tidak semuanya murah. Karena itu H harus dipilih dengan mempelajari ke mana titik termurah berpindah saat ada gangguan, dan jumlah angka gabungan harus sama dengan jumlah derajat kebebasan yang tersisa.

**Daerah operasi.** H hanya berlaku selama daftar batas aktifnya sama. Kumpulan kondisi dengan daftar batas aktif yang sama disebut daerah operasi, dan kami memakai dua:

| Daerah | Kapan terjadi di model | Akibatnya untuk H |
|---|---|---|
| **R1** | 20 dari 23 kasus gangguan yang bisa dinilai, termasuk kondisi nominal | 12 batas aktif, 4 angka gabungan, H berukuran 4 × 17 |
| **R2** | 3 kasus, semuanya laju gas −3% bersamaan dengan air laut +3 K | Satu batas lagi ikut aktif, yaitu batas pengembunan refrigeran SR di penukar panas precooling. Sisa kebebasannya 3, dan H-nya 3 × 17. |

B200 meminta perpindahan daerah selesai dalam 3 detik (S16) dan tidak lebih dari satu kali salah pindah per jam karena noise (S17). \[BELUM JELAS: pengukuran dan ambang mana yang dipakai pengendali untuk memutuskan pindah dari R1 ke R2? B300 hanya menyebut "aturan daerah" di file konfigurasi.\] \[BELUM JELAS: tiap angka c mengubah setpoint yang mana? B300 menyebut lapisan ini "lapisan setpoint", tanpa daftar pasangannya.\]

### 2.4 Back-off: jarak aman karena sensor bisa meleset

Kalau sensor suhu bisa meleset 0,4 K dan target diletakkan tepat di −155 °C, suhu sebenarnya bisa saja −154,6 °C tanpa ada yang tahu. Karena itu targetnya digeser menjadi −155,4 °C. Jarak aman ini disebut **back-off**.

\[Gambar, tulisan di dalamnya: Batas atas: T_LNG \| daerah terlarang \| batas −155 °C \| setpoint, lebih dingin \| back-off \| Batas bawah: superheat \| daerah terlarang \| batas 10 K \| setpoint, lebih besar \| back-off\]

Back-off selalu menjauhi daerah terlarang. Untuk suhu LNG arahnya ke bawah (lebih dingin), untuk superheat arahnya ke atas.

Jarak aman ada biayanya, karena kilang bekerja sedikit lebih keras daripada yang perlu. Untuk suhu LNG, model memperkirakan sekitar 242 USD/jam untuk setiap 1 K ( s35 ). Pada 0,4 K, biayanya sekitar 97 USD/jam. Superheat, tekanan, dan daya motor juga diberi jarak aman, sehingga jumlahnya di kasus terburuk menjadi 147,9 USD/jam.

| Kerugian terburuk | Akurasi sensor suhu LNG | Yang ikut dihitung | Letak |
|---|---|---|---|
| 0,65 USD/jam | tidak ikut dihitung | Noise pada 17 pengukuran SOC, tanpa jarak aman | s23, s42 |
| 147,9 USD/jam | ±0,4 K | Jarak aman saja | s42 |
| 281,4 USD/jam | ±0,4 K | Jarak aman dan error ukur sekaligus | s2, s23, s42 |
| 417,2 USD/jam | ±0,6 K | Sama dengan baris di atasnya, dengan sensor yang lebih buruk | s23 |

Keempatnya hasil simulasi v10, dan tiap baris adalah satu perhitungan utuh. Jangan dijumlahkan, dan jangan menyebutnya penghematan. Angka 281,4 setara 1,54% dari J\*.

Untuk penguji Model mencoba 33 kombinasi gangguan: laju gas ±3%, air laut ±3 K, suhu gas umpan ±2 K, dan nitrogen ±0,002. Di 10 kombinasi, model tidak menemukan titik termurah yang memenuhi semua batas, sehingga J\*-nya tidak ada dan kerugiannya tidak bisa dihitung. Nilai terburuk diambil dari 23 sisanya. Untuk error ukur, setiap kasus dihitung dengan **satu kombinasi error saja**. Jadi, angka ini tidak menyatakan seberapa sering kerugian itu terjadi, dan kombinasi lain bisa memberi angka yang berbeda. \[PERLU DIPASTIKAN: slide 42 menulis errornya diambil dari distribusi seragam dan yang dipakai "satu sampel terburuk". Di program perhitungannya, besar error dibuat tetap selebar batas akurasi, dan hanya tanda plus atau minusnya yang diacak satu kali. Kalau ditanya, jawab "satu kombinasi error per kasus", karena bagian itu cocok dengan keduanya.\]

**Dua error yang harus dibedakan.** Angka 0,4 K dan 0,6 K adalah akurasi **sensor di kilang**, dan dimasukkan ke model. Error **alat uji kita** jauh lebih kecil, yaitu 3,24 mV atau sekitar 0,02 K menurut perhitungan. Seperti timbangan, alat uji harus lebih teliti daripada perubahan yang ingin dilihat. Untuk meniru sensor kilang yang meleset, pengguna menambahkan bias dengan sengaja.

### 2.5 Pengendali PI

Setiap loop kendali punya dua besaran. **Controlled variable (CV)** adalah besaran yang dijaga, misalnya suhu LNG. **Manipulated variable (MV)** adalah besaran yang digerakkan untuk menjaganya, misalnya daya kompresor SR. **Setpoint** adalah nilai yang diminta untuk CV. Selisihnya disebut error: e = r − y, dengan r setpoint dan y nilai yang terbaca. Di sini y hanya satu pengukuran, berbeda dari y di subbab 2.3 yang berupa daftar.

Pengendali proporsional-integral (PI) menjumlahkan dua reaksi terhadap error:

u = K_c · ( e + (1/τ_I) ∫ e dt )

u adalah perubahan perintah ke MV, K_c menentukan kuatnya reaksi, dan τ_I (dalam detik) menentukan seberapa cepat bagian integralnya bekerja. Bagian **proporsional** bereaksi terhadap error saat ini. Bagian **integral** menjumlahkan error dari waktu ke waktu, sehingga perintahnya terus bergeser selama masih ada selisih. Selisih akhirnya bisa habis selama loop-nya stabil dan MV-nya belum mencapai batas.

**Contoh dengan angka model.** Setpoint suhu LNG −155,4 °C, tetapi yang terbaca −155,0 °C. Error-nya −155,4 − (−155,0) = −0,4 K, artinya LNG masih terlalu hangat. Di v10, menambah daya kompresor SR sebesar 1 MW menurunkan suhu LNG 0,37 K setelah prosesnya tenang. Untuk menutup 0,4 K, dayanya harus naik sekitar 0,4 / 0,37 = **1,1 MW**. PI mencapai nilai itu sedikit demi sedikit, tanpa perlu tahu angka 0,37.

\[Gambar, tulisan di dalamnya: overshoot: lonjakan melewati setpoint \| waktu tunda θ: belum ada respons \| settling time: \| masuk pita ±2% dan tetap di sana \| besaran yang dijaga (CV) \| setpoint (nilai yang diminta) \| sisa selisih di sini = steady-state error \| waktu\]

Ilustrasi, bukan data proyek: respons setelah setpoint dinaikkan. Setelan PI-nya sengaja dibuat agresif supaya overshoot-nya terlihat. Pita hijau adalah ±2% dari perubahan setpoint.

Empat istilah di gambar itu menjadi ukuran kinerja di B200. **Overshoot** adalah lonjakan melewati setpoint. **Settling time** adalah waktu sampai respons masuk pita ±2% dan tidak keluar lagi. **Steady-state error** adalah selisih yang tersisa setelah nilainya tidak berubah. **Waktu tunda** adalah jeda sebelum respons mulai terlihat.

### 2.6 Cara menyetel PI: K, τ, θ, dan SIMC

Supaya bisa disetel, tiap proses diringkas menjadi tiga angka:

| Angka | Pertanyaannya | Loop suhu LNG di v10 |
|---|---|---|
| **Gain K** | Kalau MV diubah satu satuan, CV akhirnya berubah berapa? | −0,37 K per MW daya kompresor SR |
| **Konstanta waktu τ** | Berapa lama sampai 63% perubahan itu tercapai? | 133,9 s |
| **Waktu tunda θ** | Berapa lama sebelum CV mulai bergerak? | 3,97 s |

Intuisi Waktu tunda berbahaya, seperti mengatur air panas di pancuran yang pipanya panjang. Kran dibuka, airnya belum hangat, kran dibuka lagi, lalu tiba-tiba terlalu panas. Makin panjang tundanya, makin pelan kran harus diputar.

Mekanisme **SIMC** (Skogestad internal model control) adalah aturan yang menghitung setelan PI dari tiga angka tadi:

K_c = τ / ( K (τ_c + θ) )     τ_I = yang terkecil dari τ dan 4(τ_c + θ)

τ_c, dalam detik, adalah konstanta waktu yang kita minta untuk loop yang sudah dikendalikan. Nilai kecil berarti minta respons cepat. Kami memakai τ_c = θ. Pilihan ini lazim karena responsnya cukup cepat, tetapi loop tidak mudah berayun kalau modelnya sedikit meleset.

**Ilustrasi.** K = 2, τ = 10 s, θ = 1 s, jadi τ_c = 1 s. K_c = 10 / (2 × (1 + 1)) = **2,5**, dan τ_I = yang terkecil dari 10 dan 4 × 2 = **8 s**.

Sekarang tundanya menjadi 1,5 s, dan τ_c ikut menjadi 1,5 s. K_c = 10 / (2 × 3) = **1,67**, dan τ_I = yang terkecil dari 10 dan 12 = **10 s**. Reaksinya lebih lemah dan integralnya lebih lambat, jadi pengendalinya lebih hati-hati.

Hubungannya dengan alat kita: jalur ukur menambah tunda sekitar 0,13 s (subbab 2.9). Untuk loop dengan tunda terkecil, 0,28 s, tundanya menjadi 0,41 s, sehingga K_c harus turun menjadi sekitar 0,28/0,41 = 68% dari nilai semula.

### 2.7 Semua loop dan kecepatannya

Alat ini punya beberapa loop yang bertingkat. Lapisan bawah menjaga besaran yang berubah cepat. Lapisan atas menentukan setpoint untuk lapisan di bawahnya, jadi diulang lebih jarang supaya lapisan bawah punya waktu untuk mengejar.

| Loop | Besaran yang dijaga (CV) | Yang digerakkan (MV) | τ / θ di v10 | Dihitung di, tiap |
|---|---|---|---|---|
| SOC | Angka gabungan c (3 atau 4) | Setpoint lapisan bawah; pasangannya belum tertulis | — | ESP32, 1 s |
| FF-1, FF-2, FF-3 | Rasio aliran penambah terhadap aliran yang berputar di LR, SR, PR | Valve aliran penambah | sangat lambat | ESP32, 1 s |
| sh1 | Superheat PR tekanan tengah | Valve ekspansi PR 1 | 19,1 / 0,58 s | ESP32, 100 ms |
| sh2 | Superheat PR tekanan rendah | Valve ekspansi PR 2 | 23,8 / 0,36 s | ESP32, 100 ms |
| sh3 | Superheat LR | Valve ekspansi LR | 56,9 / **0,28** s | ESP32, 100 ms |
| sh4 | Superheat SR | Valve ekspansi SR | 133,9 / 0,30 s | ESP32, 100 ms |
| T_LNG | Suhu LNG | Daya kompresor SR tekanan rendah | 133,9 / 3,97 s | ESP32, 100 ms |
| pc1, pc2, pc3 | Tekanan isap PR, LR, SR | Tekanan keluar kompresor | 0,92–1,19 / 0,28–0,36 s | Jetson, bersama model |

Baris sh3 punya waktu tunda terkecil di antara loop yang ditutup ESP32. Itulah θ terkecil 0,28 s yang sering disebut sebagai patokan kecepatan. Nilai τ dihitung dari ukuran peralatan yang sebagian masih asumsi. Loop tekanan pc1–pc3 diletakkan di Jetson karena berubah paling cepat. Di kilang, loop seperti ini juga ditangani pengendali di dekat peralatannya.

**Selektor** adalah blok yang memilih satu dari dua perintah. Contohnya, PI suhu LNG meminta daya kompresor 60 MW, sedangkan batas motornya hanya mengizinkan 58 MW. Selektor minimum meneruskan 58 MW (angka ilustrasi).

\[Gambar, tulisan di dalamnya: Model, 50 ms \| PI, 100 ms \| SOC, 1 s \| 0 ms \| 200 ms \| 400 ms \| 600 ms \| 800 ms \| 1.000 ms\]

Dalam satu detik, model dihitung 20 kali, PI 10 kali, dan SOC satu kali. Selang antara dua hitungan model disebut Δt, yaitu 50 ms.

### 2.8 Peta sinyal: satu putaran penuh

\[Gambar, tulisan di dalamnya: Board kilang (Jetson): kilang tiruan \| Board pengendali (ESP32) \| Skenario gangguan proses \| air laut, laju gas, nitrogen \| Emulator dinamik \| dihitung tiap 50 ms, termasuk \| loop tekanan pc1–pc3 \| Rekaman (log) \| nilai model, nilai terbaca, \| perintah, mode, kejadian \| 1. Periksa dan terima \| 31 pengukuran \| 2. SOC, tiap 1 s \| c = Hy dan rasio FF \| 3. PI + selektor, 100 ms \| sh1–sh4 dan T_LNG \| 4. Pembatas dan mode \| batas nilai, laju perubahan, \| AUTO, BACKUP, … \| 4 pengukuran analog \| DAC → kabel → filter RC → ADC \| 27 pengukuran digital \| UART, frame D1 tiap 100 ms \| 2 perintah analog \| DAC → kabel → filter RC → ADC \| 14 perintah digital \| UART, frame D2 tiap 100 ms \| Panel gangguan \| bias, kabel putus, noise, valve macet \| mengganggu sinyal, bukan proses\]

Yang fisik hanya bagian berwarna merah, kedua board, dan kabelnya. Kilangnya program. Di panel gangguan, bias dan kabel putus terjadi pada tegangannya, sedangkan noise dan valve macet ditambahkan lewat program di Jetson.

Alat ini membawa **31 pengukuran** dan **16 perintah**. Hanya sebagian yang menjadi tegangan, karena setiap saluran analog menambah komponen dan biaya.

| | Pengukuran: 17 untuk SOC + 14 untuk batas = 31 | Perintah: 16 |
|---|---|---|
| **Analog** ; 0–3,0 V | **4:** suhu LNG (−165…−145 °C), superheat SR (0–30 K), tekanan keluar PR (15–30 bar), daya motor LR (0–40 MW) | **2:** daya kompresor SR tekanan rendah (0–100% dari 65 MW) dan valve FF-1 |
| **Digital** ; lewat UART | **27:** 17 pengukuran untuk SOC, dan 10 lainnya untuk batas serta indeks, misalnya sh1–sh3, daya motor PR dan SR, dan J | **14:** 4 daya kompresor lain, 4 valve ekspansi, 3 setpoint tekanan, FF-2, FF-3, dan 1 tempat cadangan |

Jumlah 31, 16, dan empat sinyal analognya tertulis di B300. Rincian isi 27 dan 14 sinyal digital berasal dari catatan antarmuka emulator di repositori, bukan dari dokumen yang ditandatangani. Menurut rincian itu, semua 17 pengukuran untuk SOC lewat jalur digital.

Empat pengukuran analog dipilih karena paling berpengaruh. Tiga yang pertama menimbulkan kerugian terbesar kalau bacaannya meleset 1% rentang, yaitu sekitar 48, 8, dan 33 USD/jam. Daya motor LR dipilih karena batasnya aktif.

**Dari suhu ke tegangan, lalu kembali.** DAC (digital-to-analog converter) mengubah angka menjadi tegangan, dan ADC (analog-to-digital converter) mengubah tegangan menjadi angka. Suhu −165 °C diwakili 0 V dan −145 °C diwakili 3,0 V.

**Pengukuran.** Model menghitung −155 °C. DAC mengeluarkan (−155 + 165) / 20 × 3,0 V = **1,5 V**. Tegangan itu lewat kabel dan filter, dibaca ADC, lalu diubah lagi: −165 + 1,5 / 3,0 × 20 = −155 °C.

**Skala.** Rentang 20 K setara 3.000 mV, jadi **1 K = 150 mV**. Error 1% rentang adalah 30 mV atau 0,2 K. Bias 5% rentang adalah 150 mV atau 1 K.

**Kalau ada bias +60 mV** (ilustrasi). Suhu sebenarnya tetap −155 °C, tetapi yang tiba 1,56 V, sehingga terbaca −154,6 °C. Pengendali mengira LNG terlalu hangat, lalu menambah daya kompresor. Suhu sebenarnya turun ke −155,4 °C sampai bacaannya menjadi −155 °C. Pengendali merasa tugasnya selesai, padahal kilang sekarang lebih dingin dan lebih boros. Inilah yang dicatat alat uji.

**Perintah.** Arahnya kebalikannya. Daya kompresor 0–65 MW diwakili 0–3,0 V, jadi tambahan 1,1 MW hanya mengubah tegangan sekitar 51 mV.

**Tiga jenis gangguan.** Jangan menyebut semuanya "gangguan" tanpa keterangan, karena letaknya berbeda.

| Jenis | Contoh | Yang terjadi |
|---|---|---|
| **Gangguan proses** | Air laut 6–9 °C, laju gas 100–103%, nitrogen ±0,002 | Kilang di model benar-benar berubah, dan titik termurahnya ikut berpindah. |
| **Gangguan sinyal** | Bias, noise, kabel putus, valve macet | Kilangnya baik-baik saja, tetapi pengendali menerima bacaan yang salah atau perintahnya tidak dijalankan. |
| **Sifat perangkat** | Pembulatan DAC, drift, tunda filter | Selalu ada walaupun tidak ada yang menyuntikkan gangguan. Besarnya diukur dengan uji saluran. |

### 2.9 Dua angka waktu yang sering tertukar

\[Gambar, tulisan di dalamnya: A. Latensi perintah: dari frame data sampai perintah keluar \| 2,6 \| kirim D1 \| 0,5 \| cek \| 5,0 \| c = Hy, PI, pembatas \| 1,5 \| kirim D2 \| 0,5 \| DAC \| 1,0 \| cadangan \| = 11,1 ms \| B. Ketertinggalan bacaan: rata-rata, seberapa lama informasi di pengendali tertinggal dari model \| 10 \| filter \| 48 \| rata-rata 6 sampel ADC \| 25 \| ½ Δt model \| 50 \| ½ periode scan \| = 133 ms \| Skala A dan B berbeda. Kalau digambar dengan skala yang sama, batang A hanya sepanjang seperduabelas batang B.\]

Keduanya perhitungan desain, belum diukur.

**11,1 ms** adalah waktu dari datangnya data sampai perintah keluar. Bayangkan kasir: waktunya dihitung sejak barang diletakkan di meja sampai struk keluar. Batasnya 100 ms (S05).

**133 ms** adalah umur rata-rata informasinya. Pengendali membaca suhu yang sudah agak lama, karena bacaan diratakan dari enam sampel dan karena model serta pengendali bekerja berkala. Angka ini tidak punya batas sendiri di B200. Pengaruhnya masuk lewat setelan PI, sebagai tambahan waktu tunda.

Kenapa setengah periode? Kalau bus datang setiap 10 menit dan kamu tiba kapan saja, rata-rata kamu menunggu 5 menit. Begitu juga nilai model yang menunggu scan 100 ms berikutnya, rata-rata 50 ms.

Untuk penguji Definisi S05 mulai menghitung setelah frame data valid diterima, jadi waktu kirim D1 (2,6 ms) sebetulnya sudah lewat. B300 tetap memasukkannya, sehingga 11,1 ms sedikit lebih hati-hati. Tanpa D1 hasilnya 8,5 ms. \[BELUM JELAS: apa yang memulai satu scan? Slide 17 menulis scan dimulai oleh frame D1 yang tiba, sedangkan slide 34 menulis pengendali menunggu tick 100 ms. Kalau tick yang benar, frame yang datang tepat setelah tick bisa menunggu hampir 100 ms.\]

### 2.10 Model, emulator, dan empat tingkat pengujian

**Steady state** adalah keadaan ketika semua suhu, tekanan, dan laju alir sudah tidak berubah. Sebuah foto cukup untuk menggambarkannya. **Dinamik** berarti menggambarkan perubahannya dari waktu ke waktu, seperti video.

| Nama | Tugasnya | Statusnya |
|---|---|---|
| **Model v10** | Foto. Mencari titik termurah pada satu kondisi. Dipakai untuk merancang H dan c_s. | Sudah ada. Belum dibandingkan dengan data operasi kilang. |
| **Emulator** | Video. Versi ringkas yang dihitung ulang tiap 50 ms, dan dirancang berhenti di titik yang sama dengan v10. | Programnya ada. Belum diukur di Jetson, dan responsnya masih terlalu cepat (subbab 8.4). |
| **Alat uji HIL** | Emulator, pengendali di board lain, dan sinyal fisik di antaranya. | Baru dirancang. Belum dibuat. |

| Cara menguji pengendali | Kilang | Pengendali | Yang belum teruji |
|---|---|---|---|
| Software-in-the-loop (SIL), termasuk demo laptop | program | program | Kabel, konverter, dan waktu hitung di board |
| Hardware-in-the-loop (HIL), produk kita | program | board fisik | Perilaku kilang yang sebenarnya |
| Pilot plant | proses fisik berskala kecil | fisik | Pengaruh ukuran penuh |
| Kilang sesungguhnya | fisik | fisik | Tidak ada, tetapi risikonya paling besar |

### 2.11 Kenapa model yang tidak sempurna tetap berguna?

Pertanyaan ini hampir pasti muncul. Jawabannya ada pada cara membandingkan. Alat ini tidak dipakai untuk menjawab "berapa kinerja di Hammerfest?", tetapi "seberapa besar kinerja kendali berubah kalau sinyalnya terganggu?" Untuk itu, ada dua uji yang hanya berbeda di satu hal.

| | Uji A (pembanding) | Uji B |
|---|---|---|
| Model, titik awal, skenario, setelan PI | sama persis | |
| Gangguan sinyal | tidak ada | bias 2% rentang pada suhu LNG |
| Overshoot (ilustrasi) | 6% | 9% |
| Suhu akhir sebenarnya (ilustrasi) | −155,4 °C | −155,8 °C |

Selisihnya, 3 poin persen overshoot dan 0,4 K, muncul karena gangguan sinyal. Kalau model meleset, misalnya selalu 1 K terlalu dingin, pergeseran itu ada di kedua uji dan ikut hilang saat dikurangkan.

**Batasnya.** Alasan itu hanya berlaku untuk perubahan kecil di sekitar titik operasi yang sama. Kalau modelnya merespons terlalu cepat, pengendali di kedua uji menghadapi proses yang terlalu mudah, dan selisihnya bisa ikut salah. Karena itu B200 membatasi penyimpangan nilai akhir (S37) dan konstanta waktu (S38). Jadi, jangan mengatakan "kesalahan modelnya hilang". Katakan, "kesalahan yang sama di kedua uji tidak ikut terhitung untuk perubahan kecil."

### 2.12 Uji pemahaman

Jawab dulu tanpa melihat, baru baca kuncinya.

1.  Apa beda gas umpan dan refrigeran?
2.  Kenapa air laut yang hangat menambah biaya?
3.  Kenapa 0,65 bisa menjadi 281,4 USD/jam?
4.  Pada contoh c = 0,6·y₁ + 0,4·y₂, berapa c kalau y₁ = 12 dan y₂ = 18? Ke arah mana c harus dikoreksi?
5.  Superheat SR diwakili 0–3,0 V untuk 0–30 K. Berapa tegangan untuk 10 K, dan berapa kelvin 30 mV?
6.  Sensor suhu LNG terbaca 0,4 K lebih dingin daripada sebenarnya. Setelah PI selesai mengoreksi, LNG sebenarnya terlalu hangat atau terlalu dingin?
7.  Apa akibatnya kalau PI hanya diulang sekali per detik?
8.  Hitung K_c dan τ_I untuk K = 1, τ = 20 s, θ = 2 s, dengan τ_c = θ.
9.  Kenapa error 3,24 mV di alat kita tidak menimbulkan kerugian 281,4 USD/jam?

**Kunci.** (1) Gas umpan adalah produk yang dicairkan dan lewat sekali; refrigeran berputar terus untuk memindahkan panas. (2) Refrigeran lebih sulit mengembun, tekanannya harus naik, dan kompresor bekerja lebih berat. (3) Angka pertama hanya menghitung noise pada pengukuran SOC. Angka kedua juga memasukkan jarak aman dari batas dan error sensor. (4) 7,2 + 7,2 = 14,4, jadi harus diturunkan 0,4. (5) 1,0 V; 0,3 K. (6) Terlalu hangat. PI membuat *bacaannya* −155 °C, sehingga suhu sebenarnya −154,6 °C dan melewati batas. Itu sebabnya ada back-off. (7) Tunda rata-ratanya naik dari 0,05 s menjadi 0,5 s, lebih besar daripada θ terkecil 0,28 s, sehingga PI harus disetel jauh lebih pelan. (8) K_c = 20 / (1 × 4) = 5; τ_I = yang terkecil dari 20 dan 16 = 16 s. (9) Karena 281,4 berasal dari akurasi sensor kilang di dalam model, sedangkan 3,24 mV adalah error jalur sinyal alat uji, hanya sekitar 0,02 K.

## 3 B100: kenapa proyek ini ada

Ditandatangani 30 Oktober 2026, revisi 002, 31 halaman. Judulnya saat itu *Variabel Kendali untuk Operasi Optimal pada Kilang LNG Berjenjang dengan Fluida Campuran*. File yang kamu kirim lengkap dengan lima tanda tangan.

**Inti B100 dalam bahasa biasa.** Kilang pendingin gas dirancang untuk satu keadaan, padahal cuaca, sumber gas, dan jatah listriknya berubah. Perbandingan bahan refrigerannya (komposisi) ditetapkan saat perancangan, lalu tidak diubah lagi selama operasi. Akibatnya, kilang bisa memakai energi lebih banyak daripada yang perlu. B100 menurunkan masalah itu menjadi lima kebutuhan, membandingkan tiga metode kendali, dan memilih SOC. Di B100, produk yang dituju adalah pengatur setpoint, yaitu pengendali yang memberi nilai target kepada kendali dasar kilang.

### 3.1 Alur pikirnya

| Masalah (h.13–14) | Kebutuhan (h.13–14) | Jenis Kano | Bobot (h.17, h.28) |
|---|---|---|---|
| P1 Kerugian (selisih terhadap biaya terbaik) bertambah saat kondisi berubah | N1 Kinerja ekonomi | kinerja | 0,394 |
| P2 Belum diketahui apakah penyesuaian operasi pada MFC tiga siklus tetap memenuhi semua batas | N2 Batas proses selalu dipenuhi | wajib, syarat gugur | 0,124 |
| P3 Belum ditetapkan data apa yang dibutuhkan dan kapan perintah harus keluar | N3 Perintah tepat waktu | wajib, syarat gugur | 0,234 |
| P4 Cara pakai belum dirancang | N4 Mudah dipakai | wajib | 0,124 |
| P5 Manfaat belum terbukti di prototipe | N5 Bukti kinerja: hasil uji terekam dan bisa diulang | kinerja | 0,124 |

Huruf depannya menunjukkan urutan berpikir: **P** adalah masalah, **N** kebutuhan (need), dan **K** kriteria penilaian. Setiap kriteria diturunkan dari satu kebutuhan, tetapi nomornya tidak sama. K2 "data dan perhitungan", misalnya, berasal dari N3. Bobot di kolom terakhir sudah diurutkan menurut kebutuhan.

Tabel ini memakai tiga alat yang tugasnya berbeda:

- **Kano** menjelaskan jenis kebutuhan. Kebutuhan wajib harus ada, seperti rem pada mobil. Kebutuhan kinerja menambah kepuasan seiring mutunya, seperti hemat bahan bakar.
- **Syarat gugur** menyaring. Alternatif yang melanggarnya tidak dinilai lagi, sebaik apa pun nilai lainnya. Setelah lolos, kriteria yang sama tetap diberi bobot untuk membedakan seberapa baik ia dipenuhi. Karena itu N2 bisa menjadi syarat gugur sekaligus berbobot hanya 0,124.
- **AHP** (Analytic Hierarchy Process) memberi bobot. Kriteria dibandingkan berpasangan, misalnya "kerugian ekonomi 2 kali lebih penting daripada data dan perhitungan". Hasilnya disusun menjadi matriks, diambil rata-rata geometrik tiap baris, lalu dibagi jumlahnya supaya total bobotnya 1.

**Dari mana bobot 0,394?** Tim menilai kerugian ekonomi 1 kali dirinya sendiri, 2 kali data dan perhitungan, dan 3 kali masing-masing dari tiga kriteria lainnya. Rata-rata geometrik barisnya (1 × 2 × 3 × 3 × 3)<sup>1/5</sup> = 2,22. Baris kedua (1/2, 1, 2, 2, 2) menghasilkan 1,32, dan tiga baris lainnya (1/3, 1/2, 1, 1, 1) masing-masing 0,70. Jumlahnya 5,64, sehingga bobotnya 2,22 / 5,64 = **0,394**, 1,32 / 5,64 = **0,234**, dan 0,70 / 5,64 = **0,124**.

Consistency ratio-nya sekitar 0,002, jauh di bawah ambang 0,10 ( B100 h.28 ). Angka ini memeriksa apakah perbandingannya masuk akal satu sama lain. Contohnya, kalau A dinilai 2 kali B dan B 2 kali C, maka A seharusnya sekitar 4 kali C. Angka ini tidak membuktikan bahwa bobotnya benar, karena bobot tetap penilaian tim.

### 3.2 Tiga alternatif metode

Cara paling mudah membedakannya adalah melihat reaksinya terhadap kejadian yang sama. Misalkan air laut menghangat dari 6 ke 8 °C.

- **Penjadwalan setpoint** mengukur suhu air laut, lalu membuka tabel yang dibuat sebelumnya: "untuk 8 °C, pakai setelan ini." Kalau yang berubah sesuatu yang tidak diukur, tabelnya tidak membantu.
- **SOC** tidak membuka tabel. Ia melihat gabungan pengukuran c menjauh dari target, lalu mengembalikannya. Penyebabnya tidak perlu diketahui.
- **Feedback RTO** memperkirakan arah biaya: "kalau daya ini ditambah sedikit, biaya naik atau turun?" Ia bergerak ke arah yang lebih murah, lalu menghitung lagi. Arah ini disebut gradien.

| Metode (h.16–17) | Idenya | Kelemahannya | Skor (h.18) |
|---|---|---|---|
| S1 Penjadwalan setpoint | Tabel setpoint yang dibuat sebelumnya | Perlu mengukur gangguannya dan terbatas pada titik di dalam tabel | 0,243 |
| S2 SOC | Menjaga c = Hy tetap konstan | H hanya berlaku di sekitar titik operasinya | **0,403** |
| S3 Feedback real-time optimization (RTO) | Memperkirakan arah perubahan biaya saat operasi, lalu bergerak ke arah yang lebih murah | Perlu model, penaksir keadaan (estimator), dan perhitungan selama operasi | 0,353 |

**Cara skor 0,403 terbentuk.** Di setiap kriteria, tiga metode dibandingkan berpasangan sampai jumlah nilainya 1. Nilai SOC lalu dikalikan bobot kriterianya:

0,394 × 0,309 + 0,234 × 0,582 + 0,124 × 0,444 + 0,124 × 0,286 + 0,124 × 0,444 = **0,403**

Urutannya: kerugian ekonomi, data dan perhitungan, implementasi, penanganan batas, pembuktian.

SOC terpilih karena nilainya seimbang di semua kriteria. Untuk kerugian ekonomi saja, S3 lebih baik (0,582 berbanding 0,309). Pilihannya berbalik ke S3 kalau bobot kerugian ekonomi naik di atas 0,4885, atau bobot penanganan batas operasi di atas 0,2553, dengan perbandingan bobot lainnya tetap ( B100 h.18 ). Titik itu disebut **titik balik**, yaitu bobot saat pemenangnya berganti. Jelaskan ini kalau ditanya seberapa kuat pilihannya.

### 3.3 Tiga angka biaya yang berbeda

| Angka | Nilai | Artinya |
|---|---|---|
| Uang tunai prototipe | Rp1,11 juta | Uang yang benar-benar keluar. Rencana belanja saat B100, dari batas Rp1,5 juta ( h.20 ). Di B300 angkanya menjadi Rp1.247.500. |
| Nilai pengembangan | Rp37,41 juta | Nilai semua yang dipakai, termasuk yang tidak dibayar: jam kerja 640 × Rp50.000 = Rp32 juta (tarif asumsi), perangkat milik tim Rp4 juta, operasional Rp0,3 juta, dan uang tunai Rp1,11 juta ( h.20 ) |
| Titik impas penerapan | 36,38 MWh/tahun | Penghematan listrik minimum agar penerapan di kilang balik modal. Semua masukannya ilustratif, bukan data Equinor ( h.21, h.31 ). |

**Hitung titik impasnya sekali dengan tangan.** Titik impas berarti net present value (NPV), yaitu nilai sekarang dari semua uang masuk dan keluar, sama dengan nol. Uang tahun depan dinilai lebih kecil daripada uang hari ini, karena uang hari ini bisa diinvestasikan. Pada diskonto 10%, Rp110 tahun depan senilai Rp100 sekarang.

Faktor anuitas mengubah uang tahunan menjadi nilai sekarang: (1 − 1,10⁻⁵) / 0,10 = 3,7908 untuk diskonto 10% selama 5 tahun. Investasinya Rp100 juta, jadi manfaat bersih per tahun = 100 / 3,7908 = Rp26,38 juta. Ditambah biaya operasi Rp10 juta per tahun menjadi Rp36,38 juta. Dengan harga listrik Rp1 juta per MWh, hasilnya **36,38 MWh per tahun**.

### 3.4 Cerita B100 dalam satu setengah menit

Kalau diminta menjelaskan B100, ceritakan urutan ini: kondisi, masalah, siapa yang terkena, kebutuhan, pilihan, lalu batasnya. Latih sampai lancar tanpa membaca.

"Kilang LNG mendinginkan gas sampai sekitar minus 162 derajat, dan sebagian besar energinya dipakai kompresor pendinginnya. Kondisinya terus berubah. Suhu permukaan laut di Hammerfest bergerak dari sekitar 4 sampai 10 derajat, sumber gasnya bertambah, dan jatah listriknya bisa ikut berubah.

Masalahnya, studi kendali untuk proses ini menganggap komposisi refrigeran, yaitu perbandingan bahan pendinginnya, tetap selama operasi. Akibatnya, operasi menjauh dari titik termurah, dan belum ada cara menyesuaikan komposisi tanpa melanggar batas proses. Yang merasakannya insinyur kendali dan operator, sedangkan yang membayar energinya pemilik fasilitas.

Dari sana kami menurunkan lima kebutuhan. Dua di antaranya syarat gugur, yaitu batas proses selalu dipenuhi dan perintah tepat waktu. Kami membandingkan tiga konsep kendali: penjadwalan setpoint, self-optimizing control, dan real-time optimization. Self-optimizing control terpilih dengan skor 0,403, karena perhitungan beratnya selesai sebelum operasi.

Sebelum diajukan ke kilang, kinerjanya harus terbukti di perangkat fisik. Itu sebabnya produk minimumnya prototipe hardware-in-the-loop."

**Isi 5W1H di B100** ( h.12 ). Slide 2 memuat 5W1H versi alat uji, jadi jawabannya berbeda di beberapa baris.

| | B100: masalah di kilang | Slide 2: masalah yang dijawab alat uji |
|---|---|---|
| Apa | Operasi pendingin MFC menjauh dari optimum | Kinerja kendali di perangkat fisik belum diketahui |
| Siapa | Insinyur kendali dan operator panel; pemilik fasilitas menanggung biaya | Perancang struktur kendali |
| Kapan, di mana | Saat air laut, gas umpan, atau batas daya berubah, di Hammerfest LNG | Saat struktur masih dirancang, di meja lab |
| Mengapa | Komposisi dianggap tetap, sehingga biaya energi naik atau produksi turun | Efek perangkat hanya diasumsikan di simulasi |
| Bagaimana | Sekarang komposisi tetap; idealnya ikut diatur dalam batas proses | Sekarang diasumsikan; idealnya diukur |

### 3.5 B100 dibandingkan dengan aturan Tim TA

Isi B100 yang ditandatangani dibandingkan dengan Pedoman TA Oktober 2026 (subbab 3.3.4), template B100 2026, dan materi kuliah EL4090. Sebagian besar isi wajibnya ada:

- Bab 2 menempati 15 halaman ( h.9–23 ), tepat di batas template. Ringkasannya sekitar 385 kata dari rentang 300–500.
- Ada empat **solusi yang sudah ada** beserta kekurangannya (minimum dua): penyesuaian komposisi di kilang satu atau dua siklus, SOC dengan komposisi tetap, RTO berbasis umpan balik, dan SOC dinamik.
- Ada empat **aspek batasan** (minimum tiga): ekonomi dan manufakturabilitas; kesehatan, keselamatan, dan lingkungan; lingkungan dan keberlanjutan; serta sosial dan budaya kerja.
- Ada tiga alternatif yang berbeda konsep, seperti dijelaskan di subbab 3.2.
- Kriteria diturunkan dari kebutuhan, dinilai dengan AHP, dan diuji titik baliknya. Analisis finansialnya memuat metode, asumsi, indikator, dan tafsiran.

Sepuluh hal di bawah bisa dipersoalkan. Urutannya dari yang tampaknya paling mungkin ditanyakan; ini perkiraan, bukan bocoran. Nomor 1 sampai 9 punya dasar, jadi pertahankan dengan halamannya. Nomor 10 dan penyelarasan produk di nomor 6 cukup diakui.

| Yang bisa dipersoalkan | Aturannya | Posisimu |
|---|---|---|
| **1.** Analisis masalah memakai 5W1H ( h.12 ) | Template 2.1.3 hanya meminta What, Who, Where, When, Why | Kami mengikuti materi kuliah Problem Formulation (slide 9–11) dan Pedoman h.19, yang sama-sama menulis 5W1H. Kelima W yang diminta template tetap lengkap. How berisi kondisi saat ini dan ideal, bukan desain. |
| **2.** Kerugiannya berasal dari model ( h.11, h.27 ) | Masalah harus nyata, bukan prediksi atau potensi (Pedoman h.4) | Masalahnya bersumber: kondisi berubah, dan sembilan variabel komposisi tidak diubah selama operasi di studi yang dirujuk. Model hanya memberi perkiraan besarnya, dan B100 membedakan keduanya ( h.11 ). Pedoman h.10 menerima literatur sebagai validasi masalah. Lihat argumen 5. |
| **3.** Belum ada wawancara operator; kebutuhan masih "rumusan tim" ( h.14 ) | Harus jelas siapa yang membutuhkan. Kalau tidak bisa diakses, jelaskan alasannya dan pakai evaluasi ahli (Pedoman h.8–10) | Ini jalur yang disediakan Pedoman h.10. Alasannya ditulis di h.12 , dan bukti penggantinya literatur serta penilaian pembimbing sebagai ahli. |
| **4.** Pernyataan masalah memuat istilah teknis dan menyebut SOC ( h.10 ) | Dinyatakan tanpa jargon (Pedoman h.8) | SOC di sana menunjuk studi yang sudah ada dan kekurangannya, bukan usulan. Lima kebutuhannya tidak menyebut metode. Untuk jargonnya, langsung berikan versi awam di subbab 9.2. |
| **5.** Masukan finansial ilustratif ( h.21, h.31 ) | Harga harus punya sumber atau asumsi yang jelas (template 2.3) | Asumsinya ditulis jelas, dan titik impas memang alat untuk masukan yang belum pasti. Siapkan pertanyaan tentang investasi Rp100 juta dari subbab 3.6. |
| **6.** Bentuk produk dan penggunanya berbeda dari slide | B100 sampai B500 harus bisa ditelusuri (Pedoman h.10) | Prototipe HIL sudah ada di B100 ( h.5, h.15 ); titik beratnya yang bergeser. Penyelarasannya masuk B100 revisi 3 (slide 58). |
| **7.** Jetson, ESP32, dan UART disebut di solusi terpilih ( h.19 ) | Alternatif tidak boleh hanya berbeda komponen (Pedoman h.12) | Ketiga alternatif dibandingkan tanpa menyebut komponen ( h.15–18 ). Komponen baru disebut setelah konsepnya terpilih, sebagai implementasi awal. Keputusannya di B300. |
| **8.** Tujuan sudah menyebut prototipe dan perangkat fisik ( h.14 ) | Tujuan tidak menjelaskan metode teknis (template 2.1.5) | Itu bentuk luarannya, karena Pedoman mewajibkan perancangan hardware (h.4). Metodenya, yaitu SOC, belum disebut di sana. |
| **9.** Tidak ada subbab hukum dan standar, dan regulator tidak masuk daftar stakeholder ( h.13, h.22 ) | Pilih minimal tiga aspek; regulator disebut bila relevan (template 2.1.3, 2.3.3) | Empat aspek sudah dibahas. Standar yang dipakai alat uji ada di slide 4: IEC 61140 dan IEC 60529. |
| **10.** Dua subbab melewati batas panjang, dan "Jumlah Halaman" di sampul kosong | 2.1.3 paling panjang 1,5 halaman; 2.2.4 satu halaman | **Akui cepat.** Sekitar 1,7 dan 1,6 halaman menurut hitungan di modul ini. |

Kalau isinya ada tetapi letaknya berbeda: "Isinya ada di halaman …, Pak. Kami meletakkannya di sana karena …"

Kalau memang tidak ada: "Bagian itu belum ada. Kami tambahkan di B100 revisi 3."

### 3.6 Seberapa kuat analisis finansialnya?

Metodenya tepat. Titik impas dipakai ketika ada masukan yang belum pasti (Dieter h.891, **L1**), dan itulah keadaan kita. Masukan yang paling mungkin ditanyakan adalah investasi Rp100 juta. B100 sendiri mengutip tarif controls engineer (insinyur yang merancang dan menyetel sistem kendali) USD70–120 per jam ( h.20–21 ). Dengan kurs Rp16.000 per dolar \[ASUMSI modul ini\], Rp100 juta hanya membayar sekitar 52–89 jam kerja, belum termasuk perangkat dan pengujian.

Karena itu, siapkan jawaban dengan masukan yang lebih berat. Tabel ini **hitungan latihan dari modul ini, tidak ada di B100**. Pembandingnya energi kompresor model acuan, 95.449 MWh per tahun ( h.21 ), yaitu 10,896 MW × 8.760 jam. Itu model literatur berskala kecil. Jangan dicampur dengan v10 yang dayanya 139,52 MW, karena skalanya berbeda. MW menyatakan laju pemakaian energi, sedangkan MWh jumlah energinya.

Perhatikan juga harganya. Titik impas ini memakai harga listrik, sedangkan J di bab 2 memakai harga bahan bakar turbin gas dan CO₂. Keduanya tidak bisa dibandingkan langsung.

| Yang diubah | Titik impas (MWh/tahun) | Terhadap energi acuan |
|---|---|---|
| Tidak ada, sesuai B100 | 36,38 | 0,038% |
| Harga listrik separuhnya, Rp0,5 juta/MWh | 72,76 | 0,076% |
| Diskonto 15% | 39,83 | 0,042% |
| Investasi dan biaya operasi sepuluh kali lipat | 363,8 | 0,38% |
| Sepuluh kali lipat, dan harga listrik separuhnya | 727,6 | 0,76% |

Cara menghitungnya sama: (investasi / 3,7908 + biaya operasi) / harga listrik. Untuk baris keempat, (1.000 / 3,7908 + 100) / 1 = 363,8. Diskonto 15% memakai faktor 3,3522.

Jangan menyimpulkan "pasti untung karena 2,22% lebih besar dari 0,76%". Angka 2,22% berasal dari satu titik nominal di model, sedangkan pada laju gas +3% penghematannya hanya 60 kW ( h.11 ). Energi poros, yaitu energi mekanik yang memutar kompresor, juga masih harus diubah menjadi energi listrik yang dibayar ( h.31 ).

"Kami memakai titik impas karena penghematannya belum pasti. Pertanyaannya menjadi: penghematan minimumnya berapa supaya balik modal? Dengan asumsi B100, 36,38 MWh per tahun. Kalau investasi dan biaya operasinya naik sepuluh kali, kebutuhannya menjadi 363,8, atau sekitar 0,38 persen dari energi kompresor model acuan. Angka itulah yang harus dibuktikan sebelum ada yang berinvestasi."

### 3.7 Perbedaan B100 dengan dokumen berikutnya

Urutannya seperti ini. Masalahnya ada di kilang. B100 memilih SOC untuk masalah itu. SOC untuk kilang LNG belum kami temukan pernah diuji di perangkat fisik setingkat tugas akhir. Karena itu dibuatlah alat ujinya. Setelah presentasi 17 Desember, alat uji inilah yang menjadi produk, menggantikan pengatur setpoint. Alasannya, spesifikasi harus menjelaskan benda yang bisa dirancang dan diukur sendiri oleh tim. Perubahan lain di tabel ini mengikuti keputusan itu atau mengikuti model yang lebih baru.

| Topik | B100 | B200, B300, dan slide |
|---|---|---|
| Produk | Pengatur setpoint untuk kilang, diuji dengan prototipe HIL | Alat uji HIL itu sendiri |
| Pengguna utama | Insinyur kendali dan operator panel (h.5) | Peneliti kendali; operator kilang bukan pengguna (s3) |
| Kerugian ekonomi | Spesifikasi SP1: energi per ton LNG paling banyak 2% di atas hasil optimasi terbaik (h.26) | Hanya bahan diskusi (B200 h.14, s23) |
| Air laut dan laju gas | 4/7/11 °C dan 90/100/110% (h.26) | 6–9 °C dan 100–103% (B200 h.7, h.9) |
| Persamaan keadaan | Soave–Redlich–Kwong (SRK), model akademik kecil | Peng–Robinson, di model v10 berskala Hammerfest |
| Manfaat mengatur komposisi refrigeran | 2,22% daya kompresor (h.11) | 163,25 USD/jam atau 0,90% J\* (B200 h.14) |
| Pembagian peran | Bennaya model dan kendali, Yoga perangkat keras (h.24, h.30) | Bennaya kendali, perangkat keras, dan perangkat lunak pengendali; Yoga model proses dan board kilang (s3) |

Dua angka manfaat komposisi itu tidak bisa dibandingkan langsung, karena yang satu persen dari daya kompresor dan yang lain persen dari biaya J\*, dengan model yang berbeda. Kalau ada yang menilai dokumennya tidak cocok, jawab bahwa prototipe HIL sudah ada di B100 h.5, titik beratnya bergeser ke alat ujinya, dan penyelarasannya masuk revisi 3 (slide 58).

**Kode yang sama, arti yang berbeda.** Sebut nama kriterianya, jangan kodenya saja.

| Kode | Di B100 (metode); di slide ditulis C1–C5 | Di B300 (arsitektur) |
|---|---|---|
| K1 | Kerugian ekonomi | Efek sinyal fisik dapat diukur |
| K2 | Data dan perhitungan | Ketepatan waktu |
| K3 | Implementasi dan penggunaan | Akurasi model dan skenario |
| K4 | Penanganan batas operasi | Pengoperasian mandiri dan rekaman |
| K5, K6 | K5 kemudahan pembuktian | K5 fisik, daya, keselamatan; K6 kinerja kendali |

## 4 B200: alatnya harus mampu apa

### 4.1 Cara berpikir dokumennya

Bagian utamanya ada di h.4–9. Lampiran di h.10–15 memuat prosedur uji dan alasan tiap angka. Prosedur itu adalah rencana, belum bukti bahwa alatnya lulus. Setiap spesifikasi berisi satu besaran dengan satu batas dan satu prosedur uji, bisa ditelusuri ke kebutuhan B100, dan tidak menyebut nama komponen.

- **Kolom TA** berisi batas yang diuji dan dilaporkan di B500. **Kolom Ideal** berisi sasaran pengembangan kalau waktu dan dananya lebih besar.
- **Verifikasi** bertanya, "apakah alat memenuhi spesifikasi?" **Validasi** bertanya, "apakah alat berguna bagi penggunanya?" ( h.9 )

**Kenapa kolom TA lebih longgar daripada kolom Ideal?** Alatnya prototipe berbiaya Rp1,5 juta, dan akurasi kelas industri memerlukan komponen yang jauh lebih mahal. Batas TA tetap harus cukup ketat supaya hasil ujinya berarti, dan alasannya ditulis untuk setiap baris ( h.12–13 ). Banyak batas TA masih bertanda \[ASUMSI\].

**Satu benang dari B100 sampai pengujian.** Kebutuhan N3 di B100: "perintah tepat waktu". Di arsitektur B300, kebutuhan ini menjadi kriteria K2, "ketepatan waktu". Di B200 ia menjadi S05: perintah keluar paling lambat 100 ms setelah data valid diterima. Di desain ia menjadi anggaran waktu 11,1 ms. Di B500 ia menjadi uji satu jam dengan logic analyzer, yaitu alat yang merekam kapan sinyal digital berubah. Kalau penguji meminta "telusuri satu kebutuhan", pakai benang ini.

### 4.2 Sembilan belas spesifikasi wajib, dalam tiga pertanyaan

**Cara membaca satu baris, contohnya S07.** Yang diukur adalah selisih antara nilai yang dikirim board kilang dan nilai yang terbaca di pengendali. Batasnya 1% dari rentang 3,0 V, jadi 30 mV. Cara ujinya: kirim 11 nilai dari 0 sampai 3,0 V di setiap saluran, catat bacaannya, dan pakai multimeter sebagai acuan. Alat lulus kalau **semua** titik di dalam batas.

| Titik (angka ilustrasi, bukan hasil uji) | Dikirim | Terbaca | Selisih | Hasil |
|---|---|---|---|---|
| 1 | 0,000 V | 0,004 V | 4 mV | lulus |
| 6 | 1,500 V | 1,503 V | 3 mV | lulus |
| 11 | 3,000 V | 2,965 V | 35 mV | gagal, sehingga S07 gagal walaupun 10 titik lain lulus |

Enam istilah untuk membaca tabelnya:

- **Scan** adalah satu putaran kerja pengendali: baca data, hitung, kirim perintah.
- **Frame** adalah satu paket data digital. Frame disebut valid kalau kode pemeriksanya cocok, nomornya berurutan, dan umurnya belum lewat 200 ms.
- **Gangguan sinyal** disuntikkan pengguna lewat panel. "Tanpa gangguan sinyal" berarti semua sakelar panel dalam posisi mati.
- **Rentang** adalah selisih nilai terbesar dan terkecil yang bisa dibawa satu saluran. Untuk saluran analog, 3,0 V. Untuk suhu LNG, 3,0 V itu mewakili 20 K, jadi 1% = 0,2 K. Tanda % di S07, S08, S13, S20, dan S26 berarti persen dari rentang.
- **Akurasi dan resolusi berbeda.** Akurasi menyatakan seberapa dekat bacaan dengan nilai benar. Resolusi menyatakan perubahan terkecil yang terlihat. Timbangan bisa menampilkan 0,01 kg tetapi tetap salah 1 kg.
- **Δt** adalah selang waktu antara dua hitungan model.

| ID | Besaran | Batas TA | Cara ujinya | Dasar angkanya |
|---|---|---|---|---|
| Pertanyaan 1. Apakah kendalinya tepat waktu dan batas prosesnya aman? (5, syarat gugur B100) | | | | |
| S01 | Waktu hitung model untuk satu Δt | ≤ 10% Δt = 5 ms | 1 jam pada beban penuh; 99% hitungan harus di bawah batas (persentil ke-99) | Sisa 90% waktunya untuk log, Wi-Fi, dan input-output |
| S02 | Selang antar-scan PI | 100 ms | 1 jam; rata-rata dalam ±1% | Data menunggu rata-rata setengah periode, 50 ms, atau 18% dari waktu tunda terkecil 0,28 s |
| S05 | Waktu sejak frame ukur valid diterima sampai perintah keluar | ≤ 100 ms | 1 jam. Pin uji di pengendali direkam logic analyzer: mulai dari frame ukur terakhir, selesai saat perintah pertama keluar. Yang dipakai nilai maksimum. | Angka dari B100; perhitungan desain 11,1 ms |
| S39 | Periode hitung model Δt | ≤ 50 ms | Catat waktunya 1 jam, lalu ulangi dengan 25 dan 12,5 ms | Separuh periode scan, dan di bawah seperlima θ terkecil, 56 ms (patokan desain). Model juga harus berjalan secepat waktu sebenarnya. |
| S41 | Sampel yang melewati batas proses, tanpa gangguan sinyal | 0 | Tiap sampel 10 Hz, 3 skenario × 30 menit | Dihitung dari nilai di model, bukan dari bacaan pengendali. Hasilnya berlaku untuk skenario yang diuji. |
| Pertanyaan 2. Apakah angka dari alat ini bisa dipercaya? (8) | | | | |
| S07 | Error saluran ukur: nilai kirim dibanding nilai baca | ≤ 1% (30 mV) | 11 titik × 4 saluran; semua titik harus lulus | Perhitungan desain 0,11%, atau sepersembilan batasnya |
| S08 | Resolusi: perubahan terkecil yang terbaca | ≤ 0,05% (1,5 mV) | Naikkan nilai kirim satu kode DAC, lihat apakah bacaannya ikut berubah, 4 saluran | DAC 12 bit punya kode 0,81 mV |
| S13 | Error saluran perintah | ≤ 1% | 11 titik × 2 saluran | Rantai yang sama dengan S07, arahnya terbalik |
| S12 | Frame hilang atau rusak tanpa disengaja | ≤ 0,1% | Minimal 36.000 frame, yaitu 1 jam pada 10 frame/s | Paling banyak 36 dari 36.000 frame, atau rata-rata satu dalam 100 s |
| S19 | Jenis gangguan sinyal yang bisa disuntikkan | ≥ 4 | Suntikkan tiap jenis, periksa jejaknya di log | Bias (bacaan bergeser), noise (bacaan bergetar), kabel putus, dan valve macet (perintah tidak dijalankan) |
| S20 | Selisih bias yang disetel dan yang terbaca | ±1% | 5 nilai bias: −5, −2,5, 0, +2,5, dan +5%. Dibandingkan di ujung penerima. | Lewat saluran yang sama dengan S07 |
| S25 | Isian wajib di rekaman | 5 dari 5 | Skrip memeriksa log semua uji | Hash (sidik digital) konfigurasi, skenario, CV dan MV 10 kali per detik, kejadian, dan indeks kinerja. Contoh kejadian: "12,4 s, kabel saluran 1 putus". |
| S26 | Selisih terbesar terhadap rata-rata 3 percobaan | ≤ 1% | 3 skenario × 3 percobaan | Indeks tiap percobaan dibandingkan dengan rata-rata ketiganya. Tanpa S26, perbedaan dua pengendali tidak bisa dipercaya. |
| Pertanyaan 3. Apakah alatnya aman dan sesuai batasan B100? (6) | | | | |
| S06 | Waktu sejak data mulai tidak valid sampai mode BACKUP aktif | ≤ 300 ms | 30 kali untuk tiap jenis: kabel putus, frame rusak, frame terlambat | Angka dari B100; kabel analog belum memenuhi, lihat subbab 8.4 |
| S30 | Daya total semua masukan DC | ≤ 30 W | V × I selama 1 jam; nilai maksimum | Jetson 25 W, sisanya sekitar 1 W |
| S31 | Ukuran luar | ≤ 350 × 250 × 120 mm | Jangka sorong | Muat di meja lab \[ASUMSI\] |
| S32 | Massa tanpa adaptor | ≤ 2,5 kg | Timbangan | Bisa dibawa satu orang \[ASUMSI\] |
| S33 | Jumlah masukan DC | ≤ 2 | Inspeksi | Adaptor bersertifikat tetap di luar |
| S34 | Tegangan tertinggi di dalam | ≤ 20 V DC | Multimeter | 19 V + 5% = 19,95 V |

### 4.3 Dua puluh enam lainnya

Semuanya tetap diuji dan dilaporkan. Bedanya, kegagalan di kelompok ini tidak otomatis membuat alatnya ditolak, sedangkan 19 yang wajib harus lulus semua. B200 h.7 menulis bahwa kegagalan di kelompok ini adalah temuan tentang struktur kendali atau modelnya. Kalimat itu tepat untuk kelompok C, G, dan H, tetapi kurang tepat untuk sebagian baris. Waktu nyala (S23), pembaruan layar (S24), operasi 8 jam (S29), dan kenaikan suhu (S36) adalah sifat alatnya sendiri. Kalau ditanya, jelaskan perbedaan itu.

| Kelompok | Spesifikasi (batas TA) dan artinya |
|---|---|
| A Waktu | S03 jitter ≤ 10 ms, yaitu selisih periode scan terhadap 100 ms pada 99% data; S04 SOC dan rasio diperbarui tiap 1 s |
| B Sinyal | S09 minimal 4 pengukuran analog; S10 minimal 2 perintah analog; S11 total 31 pengukuran sampai ke pengendali (4 analog + 27 digital) |
| C Kinerja kendali | S14 overshoot ≤ 15% dari step setpoint 5% rentang; S15 settling time (masuk pita 2%) ≤ 120% simulasi acuan dengan PI yang sama; S16 pindah daerah operasi, yaitu ganti dari H milik R1 ke R2 atau sebaliknya, ≤ 3 s atau tiga putaran SOC; S17 salah pindah daerah akibat noise ≤ 1 per jam; S18 lonjakan perintah saat pindah mode ≤ 1% rentang |
| D Injeksi gangguan | S21 bias bisa disetel sampai ±5% rentang |
| E Pengoperasian | S22 muat struktur kendali baru ≤ 5 menit; S23 siap uji ≤ 120 s; S24 layar diperbarui ≤ 1 s; S27 error indeks kinerja terhadap hitung ulang ≤ 1%; S28 dipasang orang di luar tim ≤ 15 menit; S29 berjalan ≥ 8 jam tanpa FAULT, reset, atau log hilang |
| F Fisik | S35 tetap memenuhi spesifikasi pada suhu ruang 20–30 °C; S36 udara di dalam kotak naik ≤ 15 K |
| G Model | S37 nilai akhir (steady state) menyimpang ≤ 5% rentang dari v10, diperiksa pada 10 titik gangguan; S38 konstanta waktu tiap loop menyimpang ≤ 20% dari acuannya |
| H Kinerja di model | S40 steady-state error ≤ 1% rentang; S42 laju gas ≥ 95% kapasitas model saat permintaan 110% |
| I Gangguan proses | S43 air laut 6–9 °C; S44 laju gas 100–103% nominal; S45 fraksi mol nitrogen dalam gas umpan berubah ±0,002. Nominalnya 0,018, jadi rentangnya 0,016–0,020. |

### 4.4 Tiga hal yang sering ditanyakan

**Kenapa overshoot tidak wajib?** Overshoot adalah lonjakan melewati setpoint, dan itu sifat struktur kendali yang sedang diuji. Kalau struktur yang buruk menghasilkan overshoot besar dan alatnya mencatat angka itu dengan tepat, alat ukurnya bekerja. Ketepatan alat sendiri dibuktikan lewat S07, S12, S26, dan spesifikasi wajib lainnya. Batas overshoot tetap ada di S14.

**Kenapa 6–9 °C?** Hanya rentang itu yang punya optimum acuan yang valid di v10. Optimum acuan berarti J\* yang memenuhi semua batas, sebagai pembanding hasil uji. Beberapa kombinasi pada 3 °C belum punya acuan itu, jadi 3 °C masuk kolom Ideal ( h.7 , h.13 ).

**Kenapa S42 memakai 110%, sedangkan S44 hanya 103%?** S44 adalah operasi normal. S42 adalah beban berlebih yang disengaja. Kapasitas model sekitar 107,8% pada 9 °C, jadi pada permintaan 110% pengendali harus menurunkan laju gas ke nilai yang sanggup dilayani. S42 meminta laju akhirnya paling sedikit 95% dari kapasitas itu: 0,95 × 107,8% = **102,4%** nominal. Kalau turun lebih jauh, pengendalinya terlalu takut pada batas dan produksi terbuang.

## 5 B300: alatnya disusun bagaimana

### 5.1 Memilih arsitektur

Arsitektur adalah susunan besarnya: berapa board yang dipakai, dan bagaimana sinyal berpindah di antaranya. Lima arsitektur diperiksa dengan tiga syarat gugur: harus ada perangkat kerasnya (G1, dari Pedoman), biaya tunai paling banyak Rp1,5 juta (G2), dan bisa berjalan tanpa laptop (G3). Yang gugur tidak diberi skor. Sisanya dinilai dengan enam kriteria berbobot pada skala 1–5. Nilai 3 berarti memenuhi kolom TA, 4 memenuhi dengan cadangan, dan 5 memenuhi kolom Ideal ( B300 h.6–7 , s12 ).

| Pilihan | Hasil | Alasannya |
|---|---|---|
| A1 Semua di satu komputer | gugur G1, G3 | Semuanya program, dan perlu laptop |
| A2 Satu board untuk keduanya | 3,24 | Sinyalnya hanya berpindah di memori. Beban hitung model bisa mengganggu waktu pengendali. |
| A3 Dua board, analog + digital | **4,20** | Satu-satunya pilihan terjangkau yang jalur analognya bisa diukur dan diganggu |
| A4 PLC (pengendali terprogram kelas industri) | gugur G2 | Paling realistis karena jenis pengendali inilah yang dipakai di industri, tetapi melewati anggaran |
| A5 Dua board, digital saja | 3,60 | Sederhana, tetapi tidak ada error konversi yang bisa dipelajari |

| Kriteria | Bobot | A2 | A3 | A5 |
|---|---|---|---|---|
| K1 Efek sinyal fisik dapat diukur | 0,20 | 1 | **5** | **2** |
| K2 Ketepatan waktu | 0,16 | 3 | 4 | 4 |
| K3 Akurasi model dan skenario | 0,28 | 4 | 4 | 4 |
| K4 Pengoperasian mandiri dan rekaman | 0,09 | 4 | 4 | 4 |
| K5 Fisik, daya, keselamatan | 0,13 | 5 | 4 | 4 |
| K6 Kinerja kendali | 0,14 | 3 | 4 | 4 |

**Hitung satu skor.** A3 mendapat 5 di kriteria berbobot 0,20 dan 4 di semua kriteria lain yang bobotnya berjumlah 0,80. Jadi, 5 × 0,20 + 4 × 0,80 = **4,20**. Untuk A5, 2 × 0,20 + 4 × 0,80 = **3,60**. Hitungan A2 dengan bobot yang dibulatkan ini menghasilkan 3,23, bukan 3,24, karena B300 memakai bobot sebelum dibulatkan.

**Seberapa kuat pilihan ini?** A3 dan A5 mendapat nilai yang sama di lima kriteria. Bedanya hanya pada "efek sinyal fisik dapat diukur": 5 berbanding 2. Karena itu A3 tidak pernah kalah dari A5, berapa pun bobotnya, dan keduanya seri di 4,00 kalau bobot kriteria itu nol. A2 hanya lebih baik di kriteria fisik dan daya. Hasil ini adalah sifat skema penilaiannya. Bukti bahwa jalur analognya memang berguna baru datang dari pengukuran.

### 5.2 Enam modul

\[Gambar, lihat PDF\]

Diagram level 1, B300 h.7 dan s13. Level 0 melihat alat sebagai satu kotak (B300 h.6, s11), dan level 1 membuka kotak yang sama. Cara membacanya: ikuti satu sinyal dari M2 ke M4, M3, lalu kembali lewat M4 ke M2. Peta yang lebih rinci ada di subbab 2.8.

| Modul | Dalam satu kalimat |
|---|---|
| M1 Enclosure | Kotak plastik ABS dengan panel depan dan ventilasi. Labelnya "Konsep, bukan data kilang", karena modelnya tidak memakai data operasi kilang. |
| M2 Board kilang | Jetson. Menjalankan model, loop tekanan, skenario, log, dan dashboard di ponsel. |
| M3 Board pengendali | ESP32. Memeriksa data, menghitung c = Hy, menjalankan PI, dan mengatur mode. |
| M4 Rantai sinyal | DAC → buffer (op-amp yang meneruskan tegangan yang sama, tetapi lebih kuat menggerakkan kabel dan filter) → kabel twisted pair 1 m (dua kabel yang dipilin supaya gangguan dari luar saling menghapus) → filter RC (resistor dan kapasitor peredam noise) → ADC. Error dan noise fisik yang ingin diuji muncul di sini. |
| M5 Panel gangguan | Sakelar gangguan. Bias dan kabel putus terjadi pada tegangannya. Noise dan valve macet ditambahkan oleh perangkat lunak di board kilang. |
| M6 Daya | 19 V 45 W untuk Jetson, 5 V 2 A untuk sisi pengendali. |

| Jalur | Pengukuran ke pengendali: 31 | Perintah ke kilang: 16 |
|---|---|---|
| Analog, 0–3,0 V | 4: T_LNG, superheat isap SR, tekanan buang PR, daya motor LR | 2: daya kompresor SR dan bukaan valve rasio FF-1 |
| Digital, lewat UART | 27, dikirim sebagai frame D1, yaitu paket data dari kilang ke pengendali | 14, dikirim sebagai frame D2, yaitu paket perintah dari pengendali ke kilang |

UART (universal asynchronous receiver-transmitter) adalah jalur serial, yaitu bit dikirim satu per satu lewat kabel. Tiga sinyal analog pertama dipilih karena kerugiannya paling besar kalau bacaannya meleset 1% rentang: T_LNG sekitar 48 USD/jam, tekanan buang PR 33, dan superheat SR 8. Untuk T_LNG, 1% rentang adalah 0,2 K, dan 0,2 × 242 = 48. Daya motor LR dipilih karena batasnya aktif ( s35 , B300 h.14 ).

### 5.3 Lima mode dan satu siklus kendali

\[Gambar, lihat PDF\]

State diagram, B300 h.9 dan s15.

| Mode | Yang dilakukan alat | Kapan keluar dari mode ini |
|---|---|---|
| **INIT** | Memeriksa file konfigurasi dan menjalankan kalibrasi, yaitu mengirim nilai yang diketahui lalu mengoreksi bacaannya | Hash konfigurasi cocok dan kalibrasi lulus: ke MANUAL |
| **MANUAL** | Pengguna menentukan perintah. PI ikut menyamakan hitungannya dengan nilai itu (tracking), supaya perintah tidak melonjak saat pindah ke AUTO. | Tombol ditekan dan datanya valid: ke AUTO |
| **AUTO** | SOC dan PI menentukan perintah | Tombol: ke MANUAL. Data tidak valid: ke BACKUP |
| **BACKUP** | Menahan perintah valid terakhir, paling lama 10 s | Data valid lagi selama 2 s dan pengguna mengonfirmasi: ke MANUAL. Lewat 10 s: ke FAULT |
| **FAULT** | Keadaan gagal yang menunggu reset. \[BELUM JELAS: berapa nilai perintah yang keluar saat FAULT? B200 hanya menulis "berhenti dengan aman". B300 dan slide tidak menulis angkanya.\] | Hanya lewat reset |

**Hash** adalah ringkasan digital isi file. Kalau satu huruf saja berubah, hash-nya berbeda, sehingga file yang salah bisa ditolak. Hash yang berubah, kalibrasi gagal, watchdog (penghitung waktu yang menandai program macet), tiga tenggat hitungan model yang terlewat berturut-turut, atau board terlalu panas membawa mode apa pun ke FAULT.

**Kapan data dianggap tidak valid?** Ada tiga tanda: frame terakhir berumur lebih dari 200 ms, kode CRC-nya salah, atau nilainya di luar rentang. CRC (cyclic redundancy check) adalah kode pemeriksa yang ikut dikirim di setiap frame. Kabel analog yang putus tidak merusak frame, jadi hanya bisa dikenali dari nilainya yang keluar rentang, dan itu memerlukan waktu lebih lama (subbab 8.4).

\[Gambar, lihat PDF\]

Satu siklus kendali, B300 h.9 dan s34. Yang dihitung dalam 11,1 ms adalah pengiriman D1, pemeriksaan, perhitungan, pengiriman D2, dan penulisan DAC. Setelah itu pengendali menunggu putaran 100 ms berikutnya.

| Yang terjadi | Tanda yang dilihat pengendali | Akibatnya menurut rancangan |
|---|---|---|
| Satu frame rusak | CRC tidak cocok; frame itu dibuang | Data terakhir dipakai dulu. Kalau frame berikutnya diterima, alat tetap di AUTO. Lihat catatan nomor urut di subbab 8.4. |
| Dua frame berturut-turut hilang | Data terakhir berumur lebih dari 200 ms | BACKUP paling lambat 220 ms: batas umur 200 ms, ditambah selang pemeriksaan 10 ms dan cadangan |
| Kabel analog putus | Tegangan naik pelan melewati 3,0 V | BACKUP, tetapi sekitar 1,8 s, melewati batas S06 |
| Sensor bias | Tidak ada; nilainya tetap di dalam rentang | Tetap AUTO dengan bacaan yang salah. Akibatnya terlihat di rekaman. |

### 5.4 Dasar pemilihan komponen

Untuk tiap komponen, ingat tiga hal: syaratnya, alternatif yang tidak dipilih, dan angka yang menentukan.

| Komponen | Syarat | Alternatif yang tidak dipilih | Keterbatasannya |
|---|---|---|---|
| **Jetson Orin Nano Super** ; board kilang, 4,38 | S01: hitungan model ≤ 5 ms | Raspberry Pi 3B mendapat 3,24; waktu hitungnya belum diukur. ESP32 kedua gugur karena memorinya tidak cukup untuk model ini. | Bersyarat sampai S01 diukur. Milik tim, jadi Rp0 tunai. Kemampuannya melebihi kebutuhan kalau hanya untuk membaca dan menulis sinyal. |
| **ESP32-DevKitC V4** ; pengendali, 4,49 | S02, S03: scan 100 ms yang teratur | Raspberry Pi 3,26 dan Jetson 3,05. Linux biasa tidak dirancang untuk menjaga jadwal yang ketat. | FreeRTOS, sistem operasi real-time-nya, membantu menjaga jadwal. Buktinya tetap harus diukur di uji S02 dan S03. ADC dan DAC bawaannya tidak dipakai. |
| **ADS1115** ; ADC 16 bit | S07 ≤ 1%, S08 ≤ 0,05% | ADC ESP32: ±60 mV pada rentang ukur 2.300 mV-nya, ≈ 2,6%, gagal S07. ADS1015: resolusi 2 mV = 0,067%, gagal S08. | Resolusi seluruh rantai tetap dibatasi DAC 12 bit. |
| **MCP4725 × 6** ; DAC 12 bit | S08 ≤ 0,05% | DAC ESP32 8 bit: resolusi 13 mV = 0,43%, gagal S08. MCP4728, yang berisi empat DAC sekaligus, harus impor. | Gain error (kemiringan skala yang salah) sampai ±2% sebelum kalibrasi. Tegangan acuannya catu 3,3 V, jadi keluarannya ikut bergeser kalau catunya bergeser. |
| **MCP6002** ; op-amp buffer | Menerima dan mengeluarkan 0–3,0 V dengan catu 3,3 V | LM358, karena pada catu 3,3 V keluarannya tidak sampai 3,0 V ( s62 ). | LMV358 di daftar bukan pengganti yang setara; lihat subbab 8.4. |
| **UART 460,8 kbaud** | Dua arah, kabel 1 m di satu meja. Kbaud berarti ribu bit per detik. | RS-485 memakai sinyal diferensial untuk kabel panjang. Untuk 1 m belum diperlukan. | Mudah terganggu di kabel panjang. CRC mendeteksi frame rusak, tetapi tidak memperbaikinya. |
| **RC 1 kΩ, 10 µF** | Meredam noise sebelum ADC | Resistor 10 kΩ membuat bacaan ADC lebih meleset, karena arus masukan ADC lewat resistor itu. | Filter orde satu di 16 Hz masih lemah; lihat catatan di subbab 8.4. |

Sumber tabel: B300 h.8–10, h.12–13, s16, s44, s53. Skor board memakai bobot yang dibulatkan, jadi hitungan tangan bisa selisih 0,01.

### 5.5 Perhitungan yang perlu diulang dengan tangan

Semua angka di subbab ini adalah perhitungan desain, belum hasil pengukuran.

**Anggaran error, S07** ( B300 h.13 )

| Sumber error | mV |
|---|---|
| Sisa ketidaklurusan DAC setelah kalibrasi | 0,60 |
| Pembulatan ke kode DAC (kuantisasi) | 0,40 |
| Drift gain DAC karena suhu | 0,09 |
| **Drift catu 3,3 V** | **1,50** |
| Offset dan drift buffer \[ASUMSI\] | 0,10 |
| Pembebanan filter oleh ADC | 0,05 |
| Beda tegangan ground | 0,25 |
| Ketidaklurusan dan noise ADC | 0,25 |
| **Jumlah kasus terburuk** | **3,24** |
| Ditambah multimeter 1,70 | 4,94 |

**Latensi, S05** ( B300 h.13 )

| Kegiatan | ms |
|---|---|
| Frame D1 di kabel | 2,6 |
| Periksa CRC, nomor urut, umur | 0,5 |
| c = Hy, PI, dan pembatas | 5,0 |
| Frame D2 di kabel | 1,5 |
| Tulis ke DAC | 0,5 |
| Cadangan jitter | 1,0 |
| **Jumlah** | **11,1** |

**Tunda jalur ukur** ( B300 h.10 )

| Sumber tunda | ms |
|---|---|
| Filter RC | 10 |
| Rata-rata 6 sampel ADC | 48 |
| Setengah Δt model | 25 |
| Setengah periode scan | 50 |
| **Jumlah** | **133** |

**Error.** 3,24 / 3.000 = **0,11%**. Batasnya 30 mV, sekitar 9 kali lebih besar. Dengan ketidakpastian multimeter, sekitar 6 kali. Batas Ideal 3 mV belum tercapai. Semua suku dijumlahkan seolah-olah terjadi bersamaan ke arah yang sama, jadi ini perkiraan yang hati-hati.

**Istilah di tabel error.** **Offset** menggeser semua bacaan sama besar. **Gain error** membuat skalanya terlalu besar atau kecil, jadi makin meleset di nilai tinggi. **Ketidaklurusan** membuat penyimpangannya berbeda di tiap titik. **Drift** adalah pergeseran perlahan, misalnya karena suhu. **Noise** berubah acak dari satu bacaan ke bacaan berikutnya. **Kuantisasi** adalah pembulatan ke kode terdekat.

**Kenapa ada 4,94?** Angka 3,24 mV adalah error salurannya. Saat diuji, multimeter yang menjadi acuan juga bisa meleset sekitar 1,70 mV \[ASUMSI\]. Dalam kasus terburuk keduanya berjumlah 4,94 mV atau 0,16%.

**Kenapa rata-rata ADC menjadi 48 ms?** ADC membaca empat saluran bergiliran, 250 kali per detik, sehingga tiap saluran terbaca tiap 16 ms. Enam sampel memerlukan 96 ms, dan rata-ratanya mewakili keadaan di tengah jendela itu, 48 ms yang lalu.

**Waktu kirim D1.** 120 byte × 10 bit / 460.800 bit per detik = 2,6 ms. Tiap byte butuh 10 bit, yaitu 8 bit data ditambah bit awal dan bit akhir. D2 berisi 68 byte, jadi 1,5 ms.

**Frekuensi potong filter.** 1 / (2π × 1.000 Ω × 0,00001 F) = 15,9 Hz. Di frekuensi ini amplitudo sinyal tinggal sekitar 71%, dan sinyal yang lebih cepat makin teredam.

**Resolusi.** DAC 12 bit punya 2<sup>12</sup> = 4.096 kode. 3,3 V / 4.096 = 0,81 mV per kode, atau 0,027% dari rentang 3,0 V. S08 meminta 0,05%, artinya rentang harus terbagi menjadi sedikitnya 2.000 bagian. Untuk itu cukup 11 bit, karena 2<sup>11</sup> = 2.048. Rentang 3,0 V sendiri memakai sekitar 3.700 kode DAC, jadi masih ada kelebihan.

**Daya, S30.** Jetson 25 W, yaitu batas mode daya tertingginya, ditambah sekitar 1,0 W untuk ESP32, dua layar, buffer, dan LED = **26,0 W** dari batas 30 W.

**Panas, S36.** Kenaikan suhu = daya / (koefisien perpindahan panas × luas) = 26 W / (5,5 W/m²K × 0,165 m²) ≈ **29 K** untuk kotak yang tertutup rapat. Dengan lubang ventilasi sekitar **18 K**, karena sebagian panas terbawa udara yang mengalir. Batasnya 15 K, jadi kipas harus mengalirkan udara. Semuanya kenaikan terhadap suhu ruang, bukan suhu di dalam kotak. (18 K: B300 h.13; 29 K: s36, s53)

**Biaya tunai.** Rp1.134.000 + dana kontingensi Rp113.500 = **Rp1.247.500**. Sepuluh persennya tepat Rp113.400, lalu dibulatkan ke atas. Kalau harga PCB (papan rangkaian cetak) naik dua kali, totalnya Rp1.511.500, sedikit melewati batas. (B300 h.16)

**Jangan menukar 11,1 ms dengan 133 ms.** **11,1 ms** menjawab "berapa lama pengendali mengeluarkan perintah setelah frame datanya tiba?" Waktu kirim D1 ikut dihitung, sehingga angkanya sedikit lebih hati-hati daripada definisi S05. **133 ms** menjawab "seberapa jauh bacaan suhu tertinggal dari suhu di model?" Angka ini pendekatan rata-rata, setara 47% dari θ terkecil. Karena itu PI disetel dengan θ + 0,13 s.

**Apa yang dikoreksi kalibrasi 11 titik?** Alat mengirim 11 nilai yang diketahui, membaca hasilnya di ujung lain, lalu memakai pasangan nilai itu untuk mengoreksi bacaan berikutnya. Kesalahan skala (gain) dan pergeseran nol (offset) yang tetap jadi berkurang banyak. \[BELUM JELAS: koreksinya memakai garis lurus atau tabel 11 titik? B300 belum menulis rumusnya.\] Drift yang muncul sesudah kalibrasi tidak ikut terkoreksi. Karena itu drift catu menjadi suku terbesar di anggaran error.

### 5.6 Jadwal dan PoC

\[Gambar, lihat PDF\]

Gantt chart, B300 h.11 dan s20. Merah berarti jalur kritis. L1–L4 adalah minggu libur, dan L3 dimulai pada hari seminar.

Jadwal ini memakai kode minggu. **L1–L4** adalah empat minggu libur, 21 Desember–11 Januari (tanggal mulai tiap minggu). **W1–W16** adalah minggu kuliah semester depan (EL4091), dengan W1 = 18 Januari 2027 \[ASUMSI\].

**Jalur kritis** adalah rangkaian pekerjaan yang menentukan tanggal selesai. Kalau satu terlambat, akhirnya ikut mundur. Di sini urutannya rantai sinyal satu kanal, desain PCB, pemesanan, perakitan, integrasi, lalu pengujian. PCB baru dipesan setelah rantai satu kanal lulus. Nilai risiko adalah peluang dikali dampak, masing-masing 1 sampai 5 menurut penilaian tim. Yang tertinggi adalah model dinamik, 4 × 5 = 20 dari 25 ( B300 h.16 ).

**Proof of Concept (PoC)** adalah uji kecil untuk membuktikan bagian yang paling berisiko sebelum semuanya dibangun. Rencananya empat tahap: (1) satu DAC, satu buffer, 1 m kabel, filter, dan satu ADC dirakit di perfboard, yaitu papan berlubang untuk menyolder rangkaian percobaan; (2) sebelas tegangan dikirim dan dibandingkan dengan multimeter untuk S07; (3) UART dijalankan satu jam dan frame yang hilang dihitung; (4) loop suhu LNG ditutup selama 10 menit, lalu kabel dicabut untuk melihat BACKUP dan FAULT. Kalau yang dicabut kabel UART, hasilnya diperkirakan memenuhi 300 ms. Kalau kabel analog, belum. Demo di laptop baru menguji logika tahap keempat.

**Siapkan jawaban untuk "sudah sampai mana?"**

| Pekerjaan | Rencana pada 4 Januari | Kenyataan per 25 Desember |
|---|---|---|
| 2.1 Model kilang di board kilang, ukur S01 | sedang berjalan | Program emulator sudah ada; belum diukur di Jetson |
| 2.2 Rantai sinyal satu kanal, ukur S07 | sedang berjalan | Belum dimulai |
| 3.3 Pembelian modul | selesai | Belum ada komponen tambahan yang dibeli. Jetson dan ESP32 tercatat milik tim. |
| 3.4.1 Perangkat lunak pengendali | sedang berjalan | Versi demo untuk satu loop sudah berjalan di laptop |

Sampaikan apa adanya, lalu sebutkan rencananya: modul ADC dan DAC dipesan lebih dulu setelah seminar, karena uji satu kanal ada di jalur kritis.

## 6 Bagian Yoga yang perlu kamu kuasai

Di dokumen yang ditandatangani, Yoga memegang model proses, board kilang, pembelian, enclosure, dan uji 8 jam ( s40–41 ). Kamu tidak perlu menguasainya sedalam pembuatnya. Kamu perlu bisa menjelaskan prinsip, angka utama, dan statusnya.

### 6.1 Model kilang

v10 adalah model **steady state**, yaitu keadaan ketika semua suhu, tekanan, dan laju alir sudah tidak berubah. Isinya empat hal. **Neraca massa**: bahan yang masuk harus sama dengan yang keluar. **Neraca energi**: energi yang masuk ke tiap alat, termasuk kerja kompresor, harus sama dengan yang keluar. **Kemampuan penukar panas** yang ukurannya sudah tetap. Terakhir, **persamaan keadaan** Peng–Robinson. Persamaan keadaan menghubungkan tekanan, suhu, dan volume campuran, sehingga entalpi dan fasanya (gas atau cair) bisa dihitung.

Modelnya ditulis dengan CasADi, pustaka untuk menyusun persamaan optimasi, lalu diselesaikan oleh IPOPT, program yang mencari titik termurah yang memenuhi semua batas. IPOPT hanya menjamin titik terbaik di sekitar titik awalnya, seperti orang yang menuruni bukit dalam kabut dan berhenti di lembah pertama. Karena itu pencariannya diulang dari 30 titik awal, dan semuanya berakhir di titik yang sama ( STATUS.md, bagian 4 ). Ini memperkuat hasilnya, tetapi bukan bukti matematis. Model disusun dari literatur dan data publik, dan belum divalidasi dengan data operasi kilang.

Alat uji tidak menjalankan optimasi v10, karena terlalu berat untuk diulang setiap 50 ms. Yang dijalankan adalah **emulator dinamik**, versi ringkas yang menghitung perubahan dari waktu ke waktu dan dirancang berakhir di keadaan steady state v10. Kecepatan responsnya belum cocok; lihat subbab 8.4.

### 6.2 Yang sudah ada

Program emulatornya ada di repositori (`model/emulator/`), bertanggal 18 Desember. Untuk memajukan simulasi sebesar 50 ms, cloud server perlu waktu hitung sekitar 0,50 ms. Perkiraan untuk Jetson 0,85–1,05 ms dari batas 5 ms. Angka Jetson itu diperkirakan dari perbandingan kecepatan prosesor kedua mesin, belum diukur, dan belum termasuk membaca serta menulis sinyal. Slide yang dikumpulkan tidak menyebutnya, jadi sampaikan sebagai informasi tambahan.

### 6.3 Panas dan enclosure

Kotaknya 250 × 190 × 80 mm dengan massa sekitar 1,11 kg \[ASUMSI\]. Udara masuk dari bawah di dekat PCB dan keluar dari atas di dekat Jetson, dengan lubang sekitar 35 cm² tiap sisi. PCB panel gangguan dipasang tegak karena tidak muat mendatar. Ruang bebas di atas Jetson 47 mm. Ukuran, massa, dan angka 18 K ada di B300 h.13 ; ventilasi dan ruang bebasnya di s53–54 .

\[Gambar, lihat PDF\]

Tata letak modul, B300 h.14. Udara sejuk masuk dari bawah dan udara hangat keluar dari atas.

### 6.4 Kalau Yoga tidak hadir dan pertanyaannya tentang bagiannya

"Bagian itu dipegang Yoga, dan saya bisa menjelaskan prinsipnya. Yang penting untuk alat ini adalah …"

### 6.5 Kalau ditanya soal pembagian kerja

Ada dua angka dengan sumber berbeda. Bagianmu 56% menurut jam kerja di rencana yang ditandatangani. Angka mendekati 90% adalah perkiraanmu sendiri untuk pekerjaan sampai sekarang, dan belum ada rekap jamnya, jadi jangan menyebutnya sebagai data. Jangan menyatakan pembagiannya setara kalau tidak begitu kenyataannya. Sebutkan rencananya, lalu faktanya dalam satu kalimat netral.

"Pembagian di Gantt adalah rencana untuk B400 dan B500. Untuk penyusunan dokumen sampai tahap ini, porsi saya lebih besar. Pembagian kerja semester depan akan kami tinjau bersama pembimbing."

Sampaikan ini ke salah satu pembimbing sebelum 4 Januari, supaya pembimbing sudah mengetahui situasinya sebelum seminar.

## 7 Cara dokumennya dibuat dan peran tiap audit

### 7.1 Urutan waktunya

| Tanggal (2026) | Yang terjadi | Yang terlihat di dokumen |
|---|---|---|
| 29–30 Okt. | Monev B100 dengan Pak Rahmat, lalu B100 revisi 002 ditandatangani | B100 h.4, h.19–20 |
| 27–28 Nov. | Pak Risvan menetapkan lingkup P&ID (gambar perpipaan dan instrumentasi kilang), batas produk, dan tiga kendali rasio | FF-1/2/3; s58 |
| 4 Des. | Pak Risvan: suhu air laut adalah gangguan, bukan sesuatu yang kita kendalikan | B200 kelompok I |
| 16–17 Des. | B200 revisi 002 dan B300 revisi 001, lalu presentasi online. Masukannya: spesifikasi masih menjelaskan biaya kilang, belum menjelaskan alat, dan perangkat keras wajib ada | Lingkup spesifikasi berpindah dari kilang ke alat uji |
| 18 Des. | Produk menjadi alat uji HIL. Kamu memilih judul dan Jetson. Dokumen diaudit terhadap 13 acuan, lalu temuannya ditangani satu per satu (deck draf 9–21) | s1, s6, s7; sebagian besar B200 dan B300 |
| 18–19 Des. | Dicocokkan dengan catatan 17 Desember (draf 22), gambar enclosure (23), spesifikasi perangkat keras didahulukan (24), bahasanya dirapikan dan komponennya disesuaikan dengan toko lokal (25), lalu keputusanmu soal waktu scan, UART, dan tautan lampiran (26) | Penomoran S01–S45, s25, s54, s62 |
| 20 Des. | Dokumen Word B200 revisi 003 dan B300 revisi 002 dibuat dari draf 26, dirapikan lima putaran, lalu ditandatangani. Deck kemudian disamakan dengan keduanya (draf 27 = SemproFinal) | Tiga file yang dikumpulkan |

### 7.2 Proses pembuatannya

1.  Satu file data (bukan dokumen Word) menyimpan semua spesifikasi, komponen, anggaran, dan pekerjaan. Tabel spesifikasi, BOM (bill of materials, daftar komponen beserta harganya), ketertelusuran (hubungan dari kebutuhan ke spesifikasi, desain, dan ujinya), dan slide dibuat dari file itu. Cara ini mengurangi risiko angka yang berbeda antar-dokumen. Hasil akhirnya tetap dicocokkan, dan beberapa perbedaan yang tersisa ada di subbab 8.4.
2.  Program lain menautkan slide utama ke slide lampiran, lalu memeriksa apakah setiap tautan membuka slide yang dimaksud.
3.  Tiap audit menghasilkan daftar temuan. Setiap temuan ditandai: diterapkan, ditangani dengan cara lain beserta alasannya, atau masih terbuka.
4.  Isi deck dicocokkan dengan dokumen yang ditandatangani. Deck boleh lebih singkat, tetapi isinya tidak boleh bertentangan.

### 7.3 Siapa memutuskan apa

| Keputusanmu | Usulan Claude yang kamu setujui | Dari pembimbing atau aturan |
|---|---|---|
| Judul dan arah alat uji; Jetson sebagai board kilang; model yang tetap mendekati v10; scan 100 ms dan UART; spesifikasi perangkat keras didahulukan; gaya bahasa; pembagian kerja yang tertulis | Skor arsitektur dan pilihan A3; sebagian besar batas TA dan Ideal; 19 spesifikasi wajib; pilihan konverter; anggaran error dan latensi; teks dan tata letak | Harus ada perangkat keras; tidak ada spesifikasi harga; kolom TA dan Ideal; minggu Monev; batas halaman |

### 7.4 Kalau ditanya soal AI

Claude menulis sebagian besar teks, perhitungan, dan slide. Pemeriksaan di subbab 7.5 juga dikerjakan AI, yang membandingkan dokumen dengan materi kuliah dan buku. Itu bukan penelaahan oleh orang lain. Aturan tentang pemakaian AI belum ditemukan di teks Pedoman dan catatan kuliah yang ada di repositori, tetapi bisa saja ada di tempat lain. Jadi, tanyakan harapan Pak Nur atau Pak Bayu sebelum seminar, lalu jawab dengan jujur. Pakai jawaban di bawah hanya kalau perhitungannya memang sudah kamu ulang sendiri.

"Ya, kami memakai AI, yaitu Claude, untuk menyusun draf teks, membuat perhitungan awal, dan memeriksa dokumen terhadap Pedoman dan buku acuan. Arah produk dan keputusan utamanya kami tentukan sendiri dengan masukan pembimbing. Perhitungan utamanya sudah saya ulang, dan tanggung jawab isinya ada pada kami."

### 7.5 Tiap audit memperbaiki apa

Detail Kode PPA adalah materi kuliah persiapan TA, dan nama lainnya adalah buku atau pedoman. Jumlah temuan (346 utama dan 24 opsional) menunjukkan cakupan pemeriksaan, bukan ukuran mutu dokumen. Kalau diminta contoh, pakai empat masalah di bawah tabel.

| Audit | Jumlah | Yang diperbaiki | Letak |
|---|---|---|---|
| PPA01 Pengantar | 19 | Penanggung jawab tiap pekerjaan, Gantt mingguan, waktu satu siklus, riwayat bimbingan | B300 h.9, h.11; s40, s58 |
| PPA02 Perumusan masalah | 20 | Masalah ditulis sebagai masalah, akar masalah, pembanding, validasi pengguna | s2, s3, s55; B200 h.14 |
| PPA03 Solusi | 25 | Spesifikasi tidak menyebut komponen; tegangan 5 V dan 19 V yang bertentangan dirapikan; standar dicantumkan | B200 h.8–9; s4, s37 |
| PPA03b AHP | 11 | Bobot dijelaskan, analisis sensitivitas, skala penilaian | B300 h.6–7; s43 |
| PPA04 Finansial | 18 | Dana kontingensi, waktu tunggu pembelian, akibat kalau harga naik dua kali, biaya pengembangan dipisah dari biaya per unit | B300 h.15–16; s38, s56 |
| PPA05 Spesifikasi | 36 | Satu besaran dan satu batas per baris, beserta prosedur uji dan alasannya | B200 h.8–13 |
| PPA06 B300 bagian A | 31 | Pilihan yang gugur tidak diberi skor; masukan dan keluaran tiap modul; batas sistem level 0 dan 1 sama | B300 h.6–8; s44 |
| PPA07 B300 bagian B | 23 | State diagram, aliran data, WBS (rincian pekerjaan), jalur kritis, kriteria PoC | B300 h.8–11 |
| Design for ECE | 33 | Anggaran error dan latensi menyeluruh, matriks tradeoff, uji ketahanan, suhu ruang | B300 h.13; s17, s45 |
| Dieter | 57 | DFMEA (daftar cara desain bisa gagal, akibatnya, dan pencegahannya), BACKUP tidak ditahan selamanya, Jetson bersyarat, model berjalan secepat waktu sebenarnya (1:1) | B300 h.9, h.16–17; s52 |
| Lienig & Brümmer | 32 | Hitungan panas, aliran udara, grounding satu titik, konektor yang tidak bisa tertukar | B300 h.13–14; s53–54 |
| Pedoman | 29 | Tanggal Monev W7 dan W14, kurva S, B100 perlu revisi 3. Satu temuan masih **terbuka**: prototipe awal belum ada | B300 h.11; s56, s58 |
| Washington Accord | 12 | Rencana eksperimen, batas hukum dan etika, pemicu dan penanggung jawab tiap risiko | s21, s37, s39 |

**Empat masalah yang ditemukan sebelum dokumen ditandatangani.** Di rancangan awal, kabel putus terbaca 0 V. Bagi pengendali, 0 V berarti suhu −165 °C. Suhu itu tidak masuk akal untuk kilang ini, tetapi secara elektronik masih di dalam rentang 0–3,0 V, sehingga alat menerimanya sebagai data yang sah. Rancangannya diubah supaya kabel putus terbaca sekitar 3,3 V, yaitu di luar rentang. Anggaran error tertulis 2,0 mV, padahal jumlahnya 3,24 mV. Batas panas mengabaikan bahwa ventilasi saja menghasilkan 18 K. Angka 147,9 dan 281,4 USD/jam sempat tertukar.

"Dokumen ini kami periksa dengan bantuan AI terhadap 13 acuan, yaitu materi kuliah, Pedoman, dan buku desain. Tiap temuan kami catat sebagai diterapkan, ditangani dengan cara lain, atau masih terbuka. Yang masih terbuka bisa kami tunjukkan."

## 8 Mempertahankan desain

Keputusan di dokumen kita punya dasar, jadi pertahankan. Penguji menilai cara berpikirmu, dan jawaban yang langsung menyerah tidak menunjukkan apa pun. Bab ini memuat tujuh sanggahan yang paling mungkin muncul beserta jawaban yang didukung bukti, lalu enam hal yang justru lebih baik diakui cepat. Semua istilahnya sudah dijelaskan di bab 1 sampai 5. Kalau satu jawaban terasa seperti hafalan, kembali dulu ke subbab yang ditulis di bawah judulnya.

### 8.1 Cara membalas

| | |
|---|---|
| **1. Posisi** | Satu kalimat, tanpa "mungkin", "sebenarnya", atau "maaf". "Kami memilih A3 karena …" |
| **2. Dasar** | Satu angka atau satu sumber, lalu buka halamannya. |
| **3. Periksa anggapannya** | Banyak pertanyaan berangkat dari anggapan (premis) yang belum tentu tepat. "Pertanyaan itu menganggap alat ini membuktikan penghematan. Yang diukur alat ini adalah …" |
| **4. Kapan ditinjau lagi** | Sebut bukti yang akan membuatmu meninjau keputusan itu. Ini tanda keputusan yang dipikirkan, bukan tanda ragu. |

Kalau penguji mendesak dua kali dengan alasan yang sama, jangan mengulang jawaban lebih keras. Tanyakan, "Bagian mana yang menurut Bapak belum cukup, datanya atau cara menilainya?" Kalau alasannya baru dan benar, terima. Jawab sesuai yang ditanyakan. Kelemahan yang tidak ditanyakan tidak perlu kamu tawarkan, tetapi pertanyaan langsung selalu dijawab benar.

Sebut nama buku atau makalah hanya kalau halamannya sudah kamu buka sendiri. Halaman tiap sumber ada di bab 12. Untuk tujuh argumen di bawah cukup lima bacaan pendek: L1, L4, L5, L6, dan L8.

### 8.2 Tujuh sanggahan dan jawabannya

#### 1. "Kilangnya cuma model. Hasilnya tidak berarti untuk kilang sungguhan."

"Yang kami ukur adalah pengaruh perangkat, bukan kinerja kilangnya. Kami menjalankan dua uji pada model yang sama, dengan dan tanpa gangguan sinyal, lalu membandingkan hasilnya. Titik awal, skenario, dan setelan pengendalinya sama. Kesalahan model yang sama muncul di kedua uji, jadi untuk perubahan kecil tidak ikut terhitung di selisihnya. Kilangnya boleh diwakili model, tetapi pengendali dan sinyalnya harus fisik."

| | |
|---|---|
| Pahami dulu | Subbab 2.11 (dua uji) |
| Dasar | B200 h.7 dan h.13 (S37). Industri memakai cara yang sama untuk uji penerimaan sistem kendali: kilang virtual, pengendali sungguhan (s55, **L14**). Contoh lain: pembimbing industri kami menguji kendali sumur minyak di rig lab berisi air dan udara, bukan minyak dan gas (**L10**, B100 \[25\]). |
| Kalau didesak | **Kalau modelnya salah, selisihnya kan juga bisa salah?** "Betul untuk perubahan besar, karena alasan itu berlaku di sekitar satu titik operasi. Karena itu nilai akhir dan konstanta waktunya kami batasi di S37 dan S38, dan kesimpulannya hanya untuk skenario yang diuji." |
| Ditinjau lagi kalau | Urutan struktur kendali terbaik berubah ketika konstanta waktu model digeser ±20%. |

#### 2. "Kenapa harus perangkat keras? Noise bisa ditambahkan di simulasi."

"Simulasi hanya memuat error yang sudah kita pikirkan dan masukkan sendiri. Di makalah SOC untuk kilang LNG yang kami rujuk, noise suhunya diasumsikan 1 derajat. Di alat kami, noise, resolusi, tunda, dan drift muncul dari komponennya sendiri, yaitu DAC, kabel, ADC, dan jadwal prosesor. Dengan begitu, yang tadinya asumsi menjadi angka yang bisa diukur."

| | |
|---|---|
| Pahami dulu | Subbab 2.8 (tiga jenis gangguan) dan 2.10 (SIL dan HIL) |
| Dasar | Verheyleweghen dan Jäschke memakai asumsi noise dan simulasi (**L4**). Dieter: kalau perilaku sistem terlalu rumit untuk dianalisis dengan model, uji prototipe fisiknya (**L1**, h.412). Pedoman h.6 juga meminta bagian perangkat keras. |
| Kalau didesak | **Error saluran Anda cuma 0,11%. Berarti alatnya tidak menunjukkan apa-apa?** "Error dasar yang kecil memang tujuannya. Ketidakpastian alat ukur harus jauh lebih kecil daripada perubahan yang ingin kami bedakan. Gangguannya kami suntikkan dengan besar yang diketahui. Untuk bias, sampai 5% rentang." |
| Kalau didesak | **Contoh efek yang tidak terlihat di simulasi?** "Kabel analog putus. Kalau di simulasi kabel putus langsung dianggap data hilang, masalah ini tidak terlihat. Di rangkaian kami, kapasitor filter menahan tegangannya, dan menurut perhitungan baru terbaca putus setelah sekitar 1,8 detik. Itu melewati batas S06, jadi rancangannya harus kami perbaiki sebelum PCB dipesan." |
| Ditinjau lagi kalau | Hasil uji fisik selalu sama dengan simulasi yang diberi noise. Kalau begitu, simulasi cukup untuk kasus itu, dan itu pun temuan yang berguna. |

#### 3. "RTO atau MPC (model predictive control) lebih optimal. Kenapa memilih SOC?"

"Lebih dekat ke optimum belum tentu lebih cocok untuk alat ini. RTO dan MPC ekonomi terus menghitung selama operasi, dan hasilnya bergantung pada model yang harus selalu cocok. SOC memindahkan perhitungan berat itu ke sebelum operasi. Saat berjalan, pengendali cukup mengalikan matriks dan menjalankan PI. Itu bisa diperiksa dan bisa berjalan di mikrokontroler."

| | |
|---|---|
| Pahami dulu | Subbab 2.3 (SOC) dan 3.2 (tiga metode) |
| Dasar | RTO mencari titik operasi termurah secara berkala. MPC meramalkan beberapa saat ke depan dengan model, lalu memilih perintah terbaik di setiap putaran; MPC ekonomi memakai biaya sebagai tujuannya. Di studi kilang LNG kaskade dengan refrigeran murni, kerugian rata-rata (daya kompresor yang terbuang dibandingkan dengan optimum) turun dari 1.710 kW dengan kendali suhu biasa menjadi 3,4 kW dengan SOC delapan pengukuran, menurut simulasi, sehingga penulisnya menyimpulkan lapisan RTO tidak diperlukan untuk gangguan yang diuji (**L4**). Dirza dan Skogestad: RTO lebih jarang dipakai daripada yang diperkirakan, terutama karena biaya membuat dan memperbarui modelnya (**L6**). |
| Kalau didesak | **Studi itu memakai refrigeran murni.** "Benar, dan itu tertulis di B100 h.10. Kami mengambil caranya, bukan angkanya. Untuk MFC, Jensen dan Skogestad menyebut pemilihan variabel yang dijaga sebagai pekerjaan berikutnya." |
| Kalau didesak | **Kenapa MPC tidak ada di AHP?** "MPC memang tidak kami nilai terpisah. B100 membedakan konsep menurut kapan optimasinya dikerjakan, dan MPC ekonomi berada di kelompok yang sama dengan RTO: mengoptimasi saat operasi. Kalau nanti MPC mau diuji, program pengendalinya yang diganti, asalkan hitungannya masih sanggup dikerjakan board itu. Rantai sinyalnya tetap terpakai." |
| Ditinjau lagi kalau | Bobot kerugian ekonomi di atas 0,4885 (sekarang 0,394), atau hasil uji menunjukkan kerugian SOC terlalu besar saat daerah operasinya berpindah. |

#### 4. "Solusinya sudah ditentukan dari awal, dan produknya berubah dari B100."

"Bentuk hardware-in-the-loop sudah ada di B100, sebagai prototipe minimumnya. Yang berubah adalah titik beratnya: dari pengendali yang diuji menjadi alat yang mengujinya. Kami mengubahnya karena spesifikasi harus menjelaskan benda yang bisa kami bangun dan ukur sendiri. Arsitekturnya tetap kami pilih dari lima alternatif dengan syarat gugur dan bobot."

| | |
|---|---|
| Pahami dulu | Subbab 1.5 (dari masalah kilang ke alat uji) |
| Dasar | B100 h.5 dan h.15 (prototipe HIL); B300 h.6–7. Dieter: desain memang bergerak bolak-balik antara solusi dan perumusan masalah (**L1**, h.13). Pedoman h.12 juga menyebut perancangan iteratif. |
| Kalau didesak | **Lalu masalah B100 siapa yang menjawab?** "SOC adalah jawaban B100 untuk masalah di kilang. Alat ini menjawab pertanyaan sebelum SOC diajukan ke kilang: apakah kinerjanya bertahan di perangkat fisik." |
| Ditinjau lagi kalau | Ada arsitektur lain yang lolos ketiga syarat gugur dan mengukur efek sinyal lebih baik daripada A3. |

#### 5. "Masalahnya belum terbukti nyata. Itu hanya hasil model."

"Ada dua hal yang berbeda: masalahnya, dan besar kerugiannya. Masalahnya terdokumentasi. Di studi MFC yang kami rujuk, sembilan variabel komposisi refrigeran tidak diubah selama operasi. Dari 13 derajat kebebasan, yang dipakai tinggal empat. Kondisi kilangnya juga berubah. Yang masih angka model adalah besarnya, dan kami menyebutnya begitu."

| | |
|---|---|
| Pahami dulu | Subbab 1.3 dan 1.4 (komposisi dan masalahnya) |
| Dasar | Jensen dan Skogestad 2006 (**L5**). Tinjauan 2019 menemukan perbaikan sistem kendali hanya pada proses SMR, bukan MFC, dan menunjuk perlunya simulasi dinamik (**L7**). Pedoman h.10 menerima literatur sebagai validasi masalah. |
| Kalau didesak | **Air pendinginnya diambil dari kedalaman 80 meter. Suhunya kan hampir tetap?** "Suhu di kedalaman memang lebih stabil. Angka 4 sampai 10 derajat di B100 adalah suhu permukaan. Karena itu alat uji tidak bergantung pada air laut saja: laju gas dan komposisi nitrogen juga menjadi gangguan, dan 6 sampai 9 derajat adalah rentang uji, bukan pernyataan tentang suhu harian di kilang." |
| Kalau didesak | **Sudah tanya operatornya?** "Operator tidak dapat kami akses, dan alasannya kami tulis di B100 h.12. Pedoman menyediakan jalurnya, yaitu literatur dan evaluasi ahli. Itu yang kami pakai." |
| Ditinjau lagi kalau | Data operasi menunjukkan kilang selalu berada di titik yang sama. |

#### 6. "Skornya subjektif. Anda bisa mengatur supaya A3 dan SOC menang."

"Semua pembobotan memuat penilaian. Yang bisa diuji adalah apakah kesimpulannya bertahan kalau bobotnya diganti, dan itu kami lakukan. Setiap bobot arsitektur kami naikkan dan turunkan 20 persen dari nilainya, satu per satu, dan A3 tetap teratas. Untuk metode kendali, kami juga menulis kapan RTO yang menang, yaitu kalau bobot kerugian ekonomi melewati 0,4885."

| | |
|---|---|
| Pahami dulu | Subbab 3.1 (AHP) dan 5.1 (skor A3) |
| Dasar | B300 h.7; B100 h.18. Menurut Dieter, di antara cara menentukan bobot yang dibahasnya, AHP paling sedikit bergantung pada selera penilai, dan menyarankan menguji sensitivitasnya (**L1**, h.283 dan h.292). |
| Kalau didesak | **Kalau bobot sinyal fisik dihapus, A3 dan A5 seri. Berarti A3 tidak lebih baik?** "Seri di 4,00, dan itu tepat seperti yang diharapkan. Bedanya memang hanya jalur analog. Alat ini dibuat untuk mengukur efek sinyal, jadi menghapus kriteria itu berarti menghapus tujuan alatnya." |
| Kalau didesak | **Siapa yang memberi skor?** "Tim, dengan rubrik 1 sampai 5 yang artinya ditulis di B300 h.6. Skor 3 berarti memenuhi kolom TA. Bapak bisa memeriksa barisnya satu per satu." |
| Ditinjau lagi kalau | Skor satu kriteria berubah setelah komponennya diukur. Penilaiannya dihitung ulang, bukan dipertahankan. |

#### 7. "Belum ada pengukuran. Desainnya belum terbukti."

"Memang belum diukur, karena B300 adalah tahap desain. Di tahap ini kami memeriksanya dengan perhitungan, dan perhitungan itu sudah mengubah desainnya: ADC bawaan dicoret, kalibrasi 11 titik diwajibkan, dan aliran udara kipas ditambahkan. Jaraknya ke batas juga lebar. Error saluran dan latensinya sama-sama sekitar sepersembilan dari batasnya."

| | |
|---|---|
| Pahami dulu | Subbab 5.5 (perhitungan) dan 5.6 (PoC) |
| Dasar | Pedoman h.12: "Verifikasi dapat berupa perhitungan dan simulasi." B300 h.10–13. Untuk scan 100 ms, aturan SIMC memberi tambahan tunda setengah periode, yaitu 50 ms (**L8**), dan tambahan itu sudah masuk setelan PI. |
| Kalau didesak | **Pedoman meminta prototipe awal.** "Pedoman h.4 meminta prototipe awal, atau setidaknya simulasi menyeluruh. Demo hari ini menjalankan satu loop tertutup, lengkap dengan BACKUP dan FAULT, di perangkat lunak. Rantai sinyal fisiknya menyusul sebagai pengukuran pertama." |
| Kalau didesak | **Kalau hasil ukurnya meleset?** "Setiap risiko sudah punya pemicu dan tindakannya. Kalau waktu hitung melewati 5 milidetik, modelnya diringkas. PCB baru dipesan setelah satu kanal lulus, jadi kesalahan ketahuan sebelum biaya PCB keluar." |
| Ditinjau lagi kalau | Satu kanal gagal S07 setelah kalibrasi, atau S01 gagal setelah model diringkas. |

### 8.3 Enam hal yang lebih baik diakui cepat

Dokumen yang ditandatangani atau perhitungan kita sendiri sudah memperlihatkan jawabannya. Membela hal ini merusak tujuh argumen di atas. Akui dalam satu kalimat, sebut rencananya, lalu berhenti.

| Kalau ditanya | Jawaban singkat |
|---|---|
| Sudah ada hasil ukur di perangkat keras? | "Belum. Angkanya hasil perhitungan desain. Yang diukur pertama adalah satu kanal sinyal dan waktu hitung model." |
| Kabel analog putus terdeteksi dalam 300 ms (S06)? | "Untuk frame yang hilang, ya, paling lambat 220 milidetik menurut perhitungan. Untuk kabel analog belum, sekitar 1,8 detik, karena kapasitor filternya harus terisi dulu sampai tegangannya keluar dari rentang. Ini kami temukan sebelum PCB dipesan. Usulannya, pengendali ikut memeriksa seberapa cepat sinyalnya berubah." |
| LMV358 bisa menggantikan MCP6002? | "Tidak untuk sinyal sampai 3,0 volt pada catu 3,3 volt. Pilihannya MCP6002, atau op-amp lain yang masukan dan keluarannya bisa mendekati tegangan catu." |
| Respons model sudah sama dengan v10 (S38)? | "Nilai akhirnya mengikuti v10. Kecepatan responsnya masih lebih tinggi daripada acuan. Cadangannya model orde satu dengan tunda, dan PI disetel ulang setelah modelnya tetap." |
| B100 cocok dengan B200, dan panjangnya sesuai template? | "Produk dan penggunanya perlu disamakan di B100 revisi 3. Dua subbab juga melewati batas halaman, dan kami rapikan di revisi yang sama." |
| Dokumen ini dibuat dengan AI? | Jawab langsung dengan kalimat di subbab 7.4. Tunjukkan penguasaanmu lewat jawaban berikutnya, misalnya dengan menghitung ulang satu angka. |

### 8.4 Rincian teknis di balik jawaban

Detail Baca sekali, lalu buka lagi kalau penguji masuk ke sana.

#### Kabel analog putus (S06, wajib)

Angka ≤ 220 ms berlaku untuk **frame UART yang hilang**: batas umurnya 200 ms dan diperiksa tiap 10 ms, jadi paling lambat ketahuan pada 210 ms, ditambah cadangan 10 ms. **Kabel analog yang putus** dikenali dengan cara lain. Resistor pull-up menarik tegangan yang lepas ke 3,3 V, di atas batas 3,0 V. Arus lewat resistor itu harus mengisi kapasitor filter dulu, seperti mengisi ember lewat selang kecil. Selama ember belum cukup penuh, tegangannya masih di dalam rentang dan alat mengira suhunya hanya naik pelan.

\[Gambar, tulisan di dalamnya: 3,3 V \| 1 kΩ \| pull-up 100 kΩ \| kapasitor filter 10 µF \| ADS1115, \| dibaca ESP32 \| kabel putus \| V(t) = 3,3 − (3,3 − V₀)·e^(−t/RC) \| RC ≈ 101 kΩ × 10 µF ≈ 1,01 s \| V₀ = tegangan saat kabel putus\]

Rangkaian saat kabel putus, disederhanakan dari B300 h.8, h.17, dan s53. ADS1115 adalah ADC luar, dan ESP32 membaca hasilnya.

\[Gambar, tulisan di dalamnya: 0 \| 1 \| 2 \| 3 \| detik setelah kabel putus \| 0 V \| 1 V \| 2 V \| 3 V \| S06: 0,3 s \| 1,8 s dari 1,5 V \| 2,4 s dari 0 V \| terbaca putus di atas 3,0 V\]

Bacaan baru melewati 3,0 V setelah t = 1,01 × ln((3,3 − V₀) / 0,3). Dari 1,5 V (T_LNG −155 °C), t ≈ **1,8 s**. Dari 0 V, t ≈ 2,4 s. Batas S06 0,3 s, dan prosedur ujinya mencakup kabel putus ( B200 h.10 ). Ini perhitungan kita sendiri, belum diukur. Pada contoh pertama, t = 1,01 × ln(1,8 / 0,3) = 1,01 × 1,79 = 1,8 s.

Ada dua usulan: memeriksa laju perubahan sinyal \[BELUM DITETAPKAN: batas lajunya\] , dan memakai kapasitor yang lebih kecil atau pull-up yang lebih kuat. Kapasitor kecil meredam noise lebih sedikit, dan pull-up yang kuat menambah beban op-amp saat kabelnya normal, jadi keduanya masih harus dihitung dan diuji. Tombol "Kabel data: putus" di demo memutus jalur data, bukan kabel analog, jadi tidak bisa dipakai sebagai bukti untuk kasus ini.

#### Op-amp

B300 menulis "MCP6002/LMV358" ( h.15 ). MCP6002 menerima masukan sampai 0,3 V di atas tegangan catunya. Menurut datasheet Texas Instruments, batas atas masukan LMV358 sekitar 1,7 V pada catu 2,7 V dan 4,0 V pada catu 5 V. Untuk 3,3 V tidak ada angkanya, tetapi perkiraannya 2,3–2,5 V, padahal rentang kita 3,0 V. s62 menyebut MCP6002 tidak ditemukan di toko online. Kalau di Jaya Plaza juga tidak ada, cari op-amp lain yang masukan dan keluarannya rail-to-rail, lalu periksa datasheet-nya.

#### Kecepatan respons model

B300 h.6 menulis bahwa respons tiap loop sama dengan hasil identifikasi v10. Emulator yang ada merespons jauh lebih cepat daripada acuan itu, jadi S38 (±20%) belum terpenuhi.

| Loop | τ acuan v10 | τ emulator | Kira-kira |
|---|---|---|---|
| sh1 | 19,1 s | 3,1 s | 6 kali lebih cepat |
| sh2 | 23,8 s | 2,3 s | 10 kali |
| sh3 | 56,9 s | 0,85 s | 67 kali |
| sh4 | 133,9 s | 10,5 s | 13 kali |
| T_LNG | 133,9 s | 19,0 s | 7 kali |

Angka ini dari hasil uji step di repositori ( model/emulator/results/steps.json ), semuanya simulasi. Catatan ringkas di repositori menulis "5–40 kali", yang tidak mencakup sh3, jadi pakai tabel ini. Penyebabnya, acuan v10 menghitung penukar panas sebagai satu gumpalan besar, sedangkan emulator membaginya menjadi beberapa bagian. Belum bisa dipastikan mana yang lebih dekat dengan kilang, karena data operasinya tidak ada. S38 tidak wajib, tetapi berpengaruh pada penyetelan PI.

#### Panas

Kenaikan 18 K dihitung untuk ventilasi saja, dan B300 menjawabnya dengan aliran udara kipas. Sebagai pembanding, Lienig dan Brümmer memberi patokan kasar untuk enclosure tertutup: 100 W/m² untuk logam polos dan 200 W/m² untuk permukaan bercat, pada selisih 20 K (**L9**). Luas permukaan enclosure kita 0,165 m². Untuk 26 W, patokan itu memberi sekitar 31 K dan 16 K. Perhitungan kita untuk enclosure tertutup, 29 K, ada di antaranya dan dekat ke sisi yang lebih panas. Hitungan pembanding ini dibuat di modul ini, tidak ada di B300.

#### Angka biaya

- Kenaikan ke 281,4 USD/jam berasal dari akurasi sensor lapangan dan back-off, bukan dari board pengendali. Rantai sinyal kita sendiri hanya menyumbang sekitar 0,02 K pada T_LNG (0,11% dari rentang 20 K). Sensor yang meleset 0,4–0,6 K bisa ditiru dengan **menyuntikkan bias**: 0,4 K = 60 mV = 2% rentang, masih di dalam ±5%. Bias hanya meniru error yang tetap, sedangkan angka 281,4 dihitung dengan error di banyak pengukuran sekaligus. Jadi, uji bias tidak mengulang angka itu.
- Penghematan 163,25 USD/jam dari komposisi bergantung pada sumber refrigeran tambahan yang diasumsikan. Tambahan itu berupa etana dan propana dari unit pemisah di kilang. Dengan sumber yang ada di P&ID (gambar perpipaan dan instrumentasi), studi model berikutnya menghasilkan penghematan nol. Jadi, jangan memakai angka itu sebagai alasan utama proyek.
- Kami belum menemukan sensor di katalog dengan akurasi 0,4 K pada −155 °C.

#### Perbedaan kecil antar-file

- Validasi pengguna: B200 h.14 menulis "menunggu jawaban", sedangkan slide 3, 24, dan 39 menulis sudah dijawab 20 Desember. Jawabannya memang baru masuk malam itu. Isinya mendukung produknya, belum menyetujui angka spesifikasinya, dan Pak Risvan menyebut masih ada masukan. Slide 21 masih mencantumkan risiko "pengguna belum menjawab validasi".
- Catatan pembicara di slide 3 masih menulis validasinya belum dijawab. Pakai naskah di bab 10. Buka juga PDF yang benar-benar kamu unggah dan periksa slide 24, karena satu salinan di folder Downloads berisi teks lama.
- Slide 17 menulis bahwa scan pengendali dipicu oleh frame D1 yang tiba, sedangkan slide 34 menulis bahwa M3 menunggu tick berikutnya. Demo memakai cara di slide 17. Untuk alatnya sendiri, keputusan akhirnya perlu ditulis di B400.
- Slide 38 menulis biaya tenaga kerja Rp36 juta (720 jam), sedangkan B100 menulis Rp37,41 juta untuk semuanya (dengan 640 jam).

#### Catatan yang lebih kecil

- Filter RC lemah sebagai anti-aliasing, yaitu penyaring supaya sinyal cepat tidak terbaca sebagai sinyal lambat palsu. ADC membaca tiap kanal 62,5 kali per detik. Sinyal yang lebih cepat dari setengahnya, 31 Hz, tidak bisa dikenali dengan benar (batas Nyquist). Di sana redamannya sekitar 7 dB, atau tersisa 45% amplitudonya. Rata-rata enam sampel ikut membantu.
- Satu frame rusak bisa membawa alat ke BACKUP. Misalnya, frame 7 diterima, lalu frame 8 rusak dan dibuang bersama nomornya. Frame 9 sebetulnya baik, tetapi nomornya melompat dari 7, jadi ikut ditolak. Data terakhir akhirnya berumur 200 ms lebih. Ini ditemukan saat demo dibuat, dan bergantung pada cara nomor urut diperbarui.
- MCP4728 dicoret karena harus impor. Harga PCB yang dipakai berasal dari toko lokal, Sirkuitku.
- Pada 17 Desember, pembimbing menyarankan kilangnya disederhanakan, sedangkan kamu mempertahankan model yang mendekati v10. Jawabannya: yang berjalan di alat sudah versi ringkas.

### 8.5 Hal yang belum dijawab dokumen

Jangan menebak di depan penguji. Kalau ditanya, jawab, "Itu belum kami tetapkan di B300, dan akan diputuskan di awal B400." Kolom terakhir menunjukkan siapa yang bisa menjawabnya.

| Pertanyaan | Yang sudah diketahui | Bisa dijawab oleh |
|---|---|---|
| **1.** Berapa nilai dua keluaran analog dan 14 perintah digital saat FAULT? | B200 menulis "berhenti dengan aman" tanpa angka. Draf lama menulis "perintah ke nilai aman", tetapi versi akhirnya tidak. | Kamu, disetujui pembimbing |
| **2.** Apa yang memulai satu scan: frame yang tiba atau tick 100 ms? | Slide 17 dan slide 34 berbeda. Berpengaruh ke latensi. | Kamu |
| **3.** Apakah satu frame rusak boleh membawa alat ke BACKUP? | Alasan di S12 menganggap BACKUP baru terjadi setelah dua frame berturut-turut hilang. Aturan nomor urutnya bisa membuatnya terjadi setelah satu. | Kamu |
| **4.** Tiap angka gabungan c mengubah setpoint yang mana? | B300 hanya menyebut "lapisan setpoint". Tanpa daftar ini, SOC-nya belum bisa diprogram. | Kamu dan Pak Risvan |
| **5.** Kapan pengendali pindah dari R1 ke R2? | Ada syarat waktunya (S16, S17), tetapi pengukuran dan ambangnya belum tertulis. | Kamu dan Pak Risvan |
| **6.** Bagaimana rumus koreksi kalibrasi 11 titik? | Garis lurus atau tabel. Berpengaruh ke sisa ketidaklurusan 0,60 mV. | Kamu |
| **7.** Berapa batas laju perubahan untuk mengenali kabel analog putus? | Usulan perbaikan S06, belum dihitung. | Kamu |
| **8.** Dari mana etana dan propana tambahan, dan lewat mana kelebihannya dikeluarkan? | Menentukan apakah penghematan 163,25 USD/jam mungkin tercapai. | Pak Risvan |
| **9.** Rincian isi 27 pengukuran dan 14 perintah digital | Hanya ada di catatan antarmuka emulator. B300 menulis jumlahnya saja. | Kamu dan Yoga |
| **10.** Cara error diambil pada angka 281,4 USD/jam | Keterangan di slide 42 berbeda dari program perhitungannya (subbab 2.4). | Kamu |

## 9 Tanya jawab (65 menit)

Dengarkan pertanyaannya sampai selesai, beri jeda, sebut posisimu, dukung dengan satu angka, lalu buka slide-nya. Pola lengkapnya ada di subbab 8.1. Baris **Didesak** dipakai kalau penguji bertanya lagi. Kalimat di sini tidak perlu dihafal; yang harus tepat adalah isi dan angkanya.

### 9.1 Yang ditanyakan Pak Rahmat pada 29 Oktober

Dosennya sama dengan Penguji 1, jadi topik ini mungkin muncul lagi. Isinya dari catatan Monev-mu sendiri. Kesan teman tentang gaya bertanyanya hanya cerita, jadi jangan dijadikan patokan.

| Yang disinggung di Monev | Jawabanmu | Buka |
|---|---|---|
| Mengubah komposisi butuh waktu, dan transisinya harus aman | Alat ini memakai model dinamik, jadi transisinya ikut diuji: overshoot (S14), settling time (S15), dan pelanggaran batas (S41). B100 juga merencanakan pembatas laju perubahan setpoint dan komposisi. | B100 h.19; B200 h.8–9 |
| Titik termurah belum tentu paling aman, jadi perlu margin | Ya. Setpoint diberi back-off, yaitu jarak aman dari batas. Menurut model, biayanya paling besar 147,9 USD/jam. | s42; M3.4 di B300 h.8 |
| Optimasi bisa gagal atau terlambat, jadi perlu cadangan | Ada dua kejadian yang berbeda. **Optimasi gagal** tidak terjadi saat operasi, karena alat ini tidak menjalankan program optimasi. Yang dimuat hanya hasilnya, yaitu H dan c_s. Kegagalan lain tetap mungkin. **Data tidak valid** bisa terjadi, dan ditangani BACKUP paling lama 10 s, lalu FAULT. | B300 h.9; s15 |
| Noise dan tunda sensor, siapkan ±5% | Bias sampai ±5% rentang bisa disuntikkan (S21). Tunda jalur ukur 0,13 s sudah masuk penyetelan PI. | B200 h.8; B300 h.10 |
| Pindah dari otomatis ke operator tanpa lonjakan | S18: lonjakan ≤ 1% rentang, diuji 30 kali tiap arah. | B200 h.8, h.11 |
| Kekurangan solusi belum disebut | Ada di Tabel 8 B100: setpoint dihitung dari steady state, optimum dekat dengan batas, dan H hanya berlaku lokal. Tiap baris ada penanganannya. | B100 h.19–20 |
| Buktikan bahwa penghematannya nyata | Alat ini memeriksa hal yang harus diketahui lebih dulu, yaitu apakah kinerja kendalinya bertahan di perangkat fisik. Penghematan di kilang perlu data operasi, jadi tidak kami jadikan spesifikasi. Angka biayanya hasil model. | B200 h.14; s23 |

### 9.2 Persiapan untuk Pak Hilton: B100

Menurut teman, Pak Hilton teliti pada aturan Tim TA dan banyak bertanya soal B100: alur cerita, perumusan masalah, alternatif, dan finansial. Ini cerita dari seminar lain, jadi pakai sebagai arah latihan. Pertanyaan nomor 13 berasal dari catatan mahasiswa di sidang 2025, ketika beliau menanyakan seberapa realistis sebuah alat simulasi.

Mulai dari posisimu, tunjukkan halamannya, lalu jelaskan alasannya. Untuk soal aturan, jawab dengan aturan juga: sebut halaman Pedoman atau materi kuliahnya. Kalau aturannya memang terlewat, akui sekali dan lanjutkan. Daftarnya ada di subbab 3.5.

| | | |
|---|---|---|
| 1 | **Coba ceritakan masalahnya tanpa istilah teknis.** Kilang ini mendinginkan gas dengan campuran beberapa bahan pendingin. Perbandingan campurannya ditetapkan saat kilang dirancang. Cuaca, sumber gas, dan jatah listriknya kemudian berubah, tetapi campurannya tetap. Akibatnya kilang bisa memakai energi lebih banyak daripada yang diperlukan, dan belum ada cara mengubah campuran itu yang terbukti aman untuk kilang jenis ini. | B100 h.9–10 |
| 2 | **Apa buktinya masalah ini nyata, bukan sekadar potensi?** Perubahan kondisinya terdokumentasi: suhu air laut 4 sampai 10 °C dan sumber gas yang bertambah. Di studi yang kami rujuk, komposisi refrigeran juga tidak diubah selama operasi. Jadi, kedua hal itu punya sumber. Yang berasal dari model kami adalah perkiraan besarnya, yaitu 2,22% daya kompresor pada satu titik nominal. ; **Didesak:** "Berarti kerugian di Hammerfest belum terbukti?" Betul, itu perlu data operasi, dan B100 h.11 menulisnya. Yang harus terbukti di tahap proposal adalah masalahnya. | B100 h.9–11; argumen 5 |
| 3 | **Siapa yang mengeluhkan masalah ini? Sudah wawancara?** Kebutuhannya kami susun dari literatur dan dinilai pembimbing sebagai ahli. Pedoman menyediakan jalur ini untuk pengguna yang tidak dapat diakses, dan operator Hammerfest memang tidak dapat kami akses. Untuk alat ujinya, pembimbing industri adalah calon penggunanya, dan beliau menilai produknya menarik dan sejalan. ; **Didesak:** "Jadi belum wawancara operator?" Belum. Bukti kami literatur dan evaluasi ahli. | B100 h.12, h.14; Pedoman h.10; s24 |
| 4 | **B100 menyebut operator sebagai pengguna, slide 3 menyebut bukan. Mana yang benar?** Keduanya benar untuk produk yang berbeda. B100 membahas kendali yang nantinya dipakai di kilang, jadi penggunanya insinyur kendali dan operator. Produk yang kami bangun adalah alat uji di lab, jadi penggunanya peneliti kendali. Penyelarasannya masuk B100 revisi 3. | B100 h.5, h.12; s3, s58 |
| 5 | **Masalahnya di kilang, produknya alat uji. Berarti masalah B100 tidak terjawab?** Terjawab bertahap. B100 memilih SOC sebagai metode kendali untuk masalah di kilang. Sebelum diajukan ke kilang, metode itu perlu dicoba di perangkat fisik. Bagian itulah yang dikerjakan alat kami, dan prototipe HIL memang sudah disebut di B100. Penghematan di kilangnya sendiri belum kami buktikan. | B100 h.5; s2, s5 |
| 6 | **Analisis masalah itu 5W. Kenapa ada How?** Kami mengikuti materi kuliah perumusan masalah dan Pedoman halaman 19, yang memakai 5W1H. Lima W yang diminta template lengkap. How-nya membandingkan kondisi saat ini dengan kondisi ideal, sedangkan cara membuat solusinya tetap di B300. | B100 h.12; Pedoman h.19 |
| 7 | **Pernyataan masalah menyebut SOC, lalu SOC yang menang. Bukankah sudah diarahkan?** SOC di sana disebut sebagai contoh studi yang sudah ada dan kekurangannya, yaitu komposisinya dianggap tetap. Kebutuhan N1 sampai N5 tidak menyebut metode apa pun. Tiga konsep lalu dinilai dengan kriteria yang sama, dan kami menulis kapan RTO yang menang. | B100 h.10, h.13–14 |
| 8 | **Apa beda konsep ketiga alternatifnya?** Bedanya pada kapan optimasinya dikerjakan. Penjadwalan setpoint membaca tabel yang dihitung sebelum operasi. SOC juga menghitung di awal, lalu menjaga satu gabungan pengukuran tetap konstan. RTO terus memperkirakan arah biaya selama operasi. Ketiganya bisa berjalan di perangkat yang sama, jadi ini bukan pemilihan komponen. | B100 h.15–17; s5 |
| 9 | **Nilai AHP-nya dari mana? Subjektif?** Dari penilaian tim dengan rubrik, seperti semua pembobotan. Yang lebih penting, seberapa kuat hasilnya. Kami menghitung titik baliknya: RTO menang kalau bobot kerugian ekonomi melewati 0,4885 dari 0,394, atau bobot penanganan batas melewati 0,2553 dari 0,124. Jadi, bobot ekonominya harus naik hampir seperempat dulu sebelum pemenangnya berganti. | B100 h.18, h.28–29 |
| 10 | **Batas proses itu wajib. Kenapa bobotnya cuma 0,124?** Karena batas proses sudah menjadi syarat gugur. Alternatif yang melanggar tidak masuk penilaian. Bobot 0,124 hanya membedakan seberapa baik alternatif yang lolos menangani batas yang berubah. | B100 h.14, h.17 |
| 11 | **Investasi Rp100 juta itu dari mana?** Itu asumsi, dan ditulis sebagai asumsi. Karena nilainya belum pasti, kami memakai titik impas dan bisa menguji pengaruhnya. Kalau investasi dan biaya operasinya kami naikkan sepuluh kali, titik impasnya juga naik sepuluh kali, menjadi 363,8 MWh per tahun. Itu sekitar 0,38% energi kompresor model acuan. Jadi, kebutuhannya masih di bawah satu persen. ; **Didesak:** "Berarti pasti untung?" Belum tentu. Yang kami tunjukkan adalah batas yang harus dilewati, dan pembuktiannya perlu data kilang. | B100 h.21, h.31; subbab 3.6 |
| 12 | **Di B100 ada NPV, di slide 38 tidak dihitung. Kenapa?** Objeknya berbeda. NPV di B100 menilai penerapan kendali di kilang. Slide 38 membahas satu alat uji untuk lab yang tidak dijual, jadi tidak ada pendapatan untuk dihitung. Yang kami hitung biaya membuatnya, Rp5.334.000 per unit. | B100 h.21; s38 |
| 13 | **Seberapa realistis sistem Anda dibandingkan dengan kilang yang sebenarnya?** Realistis di bagian yang ingin kami uji. Pengendali, kabel, dan konversi sinyalnya dirancang fisik, jadi error dan tundanya muncul sendiri. Kilangnya diwakili model Peng-Robinson berskala Hammerfest. Yang kami bandingkan adalah dua uji pada model yang sama, satu dengan gangguan dan satu tanpa gangguan. Untuk perubahan kecil, pengaruh gangguannya tetap terlihat walaupun modelnya tidak persis sama dengan kilang. ; **Didesak:** "Sudah divalidasi dengan data kilang?" Belum, datanya tidak tersedia untuk kami. Karena itu kami tidak menyimpulkan kinerja di Hammerfest. | B200 h.7, h.13; argumen 1 |
| 14 | **Komposisi refrigeran biasanya memang dijaga tetap. Kenapa Anda mengubahnya?** Karena komposisi memengaruhi titik operasi terbaik, dan dampaknya bisa dihitung. Kami tidak mengubahnya cepat-cepat. Tiga kendali rasio mengatur aliran pengisi refrigeran, sehingga komposisinya bergeser pelan. Literatur MFC juga menyebut jalur ini: komposisi diubah pada skala waktu yang lebih panjang lewat sistem pengisian. ; **Didesak:** "Seberapa besar manfaatnya?" Bergantung pada sumber refrigeran yang tersedia. Dengan sumber tambahan yang diasumsikan, model memberi 163,25 USD/jam. Tanpa sumber itu manfaatnya bisa nol, jadi angka ini bukan janji. | B100 h.10; B300 h.6; L11 di bab 12 |

### 9.3 Produk dan masalah

| | | |
|---|---|---|
| 15 | **Produk Anda sebenarnya apa? Model, metode, atau alat?** Alat. Produk kami adalah alat uji hardware-in-the-loop, yaitu alat yang mempertemukan pengendali fisik dengan kilang tiruan. Model kilang dan struktur SOC adalah masukannya. Yang kami rancang, bangun, dan uji adalah dua board, rantai sinyal, panel gangguan, dan perangkat lunaknya. | s7, s11 |
| 16 | **Siapa penggunanya?** Peneliti atau perancang struktur kendali, yang perlu mencoba strukturnya di perangkat fisik sebelum diajukan ke sistem kendali kilang. Operator kilang bukan pengguna alat ini. | s3; B200 h.14 |
| 17 | **Bukankah solusinya sudah ditentukan dari awal?** Yang ditentukan dari awal hanya syaratnya: produk harus memuat perangkat keras, sesuai Pedoman. Bentuknya kami pilih dari lima arsitektur dengan tiga syarat gugur dan enam kriteria. Dua board menang karena efek sinyal analognya bisa diukur. | s12; B300 h.6–7; argumen 4 |
| 18 | **Kenapa SOC, bukan RTO?** Karena SOC menyelesaikan perhitungan beratnya sebelum operasi. Saat berjalan, pengendali cukup menghitung c = Hy dan menjalankan PI. RTO bisa lebih dekat ke optimum, tetapi hanya kalau modelnya terus cocok selama operasi. Di AHP, SOC mendapat 0,403 dan RTO 0,353. ; **Didesak:** "Kapan Anda memilih RTO?" Kalau bobot kerugian ekonomi di atas 0,4885, atau kalau hasil uji menunjukkan kerugian SOC terlalu besar. | s5, s43; argumen 3 |
| 19 | **Judulnya berubah dari B100. Kenapa?** Masalah dan prototipe HIL-nya sudah ada di B100. Titik beratnya bergeser ke alat ujinya, karena spesifikasi harus menjelaskan benda yang bisa kami rancang dan ukur sendiri. Catatan perubahannya ada di slide 58, dan penyelarasannya masuk B100 revisi 3. | B100 h.5; s58 |
| 20 | **Kenapa kilang Hammerfest?** Kilang ini memakai tiga siklus refrigeran campuran yang saling memengaruhi, jadi kendalinya sulit dan layak diuji. Literatur dan data publiknya juga cukup untuk menyusun model. ; **Didesak:** "Punya data operasinya?" Tidak. Karena itu yang kami ukur adalah selisih dua uji pada model yang sama. | B100 h.9; s4 |
| 21 | **Apa bedanya dengan riset Pak Risvan?** Riset itu menghasilkan metode dan simulasinya. Produk kami adalah perangkat fisik untuk menjalankan struktur kendali hasil riset itu, lalu mengukur kinerjanya saat ada noise, tunda, dan kabel putus. | s7 |
| 22 | **Apa yang baru?** Yang kami tawarkan adalah gabungannya: struktur SOC untuk kilang MFC, rantai sinyal analog fisik, dan gangguan yang besarnya bisa diatur, di satu alat dengan biaya tunai Rp1,25 juta. Prinsip hardware-in-the-loop sendiri sudah lama dipakai industri, dan itu justru alasan kami percaya caranya. ; **Didesak:** "Belum ada yang membuatnya?" Dari pembanding yang kami periksa, tidak ada yang menggabungkan ketiganya. Itu hasil penelusuran kami, bukan klaim kebaruan. | s44, s55 |
| 23 | **Kenapa bukan MPC?** MPC ekonomi mengulang optimasi di setiap periode dan membutuhkan model dinamik yang teliti. Kelompoknya sama dengan RTO: perhitungan beratnya saat operasi. Kami memilih metode yang perhitungannya selesai sebelum operasi, supaya pengendalinya sederhana dan mudah diperiksa. ; **Didesak:** "MPC sudah Anda bandingkan?" Tidak secara terpisah di AHP. Alasannya sama dengan alasan memilih SOC daripada RTO. | argumen 3; L4 dan L6 di bab 12 |
| 24 | **Kenapa tidak cukup simulasi yang diberi noise?** Karena simulasi hanya memuat error yang kita masukkan sendiri. Di perangkat fisik, noise, drift, dan tunda muncul dari komponennya. Perbedaan keduanya justru yang ingin kami ukur. | s6; argumen 2 |

### 9.4 Spesifikasi dan pengujian (B200)

| | | |
|---|---|---|
| 25 | **Kenapa hanya 19 yang wajib dari 45?** Sembilan belas itu menjawab tiga hal: perintah tepat waktu dan batas aman, hasil uji bisa dipercaya, serta alat aman dan sesuai batasan. Sisanya tetap diuji dan dilaporkan. Sebagian besar mengukur struktur kendali dan modelnya, dan sebagian lagi kenyamanan pakai serta ketahanan alat. | s9; B200 h.7 |
| 26 | **Dari mana angka 1%?** Alat ukur harus jauh lebih teliti daripada yang diukurnya. Gangguan yang kami suntikkan sampai 5% rentang, jadi error salurannya kami batasi seperlimanya, yaitu 1%. Perhitungan desainnya 0,11%, sekitar sepersembilan dari batas itu. ; **Didesak:** "Ada standarnya?" Tidak ada standar yang kami rujuk. Ini keputusan desain, dan di B200 berlabel \[ASUMSI\]. | s17, s46; B200 h.13 |
| 27 | **Bagaimana menguji latensi 100 ms?** Kami pasang pin uji di pengendali dan merekamnya dengan logic analyzer selama satu jam. Yang diukur adalah selisih waktu antara frame ukur terakhir dan perintah pertama. Yang dipakai adalah nilai maksimum, bukan rata-rata. | s49; B200 h.10 |
| 28 | **Bagaimana menguji error saluran?** Sebelas titik dari 0 sampai 100% rentang di tiap saluran. Nilai kirim dibandingkan dengan nilai baca, dan multimeter 4½ digit menjadi acuannya. | s49; B200 h.10 |
| 29 | **Overshoot kok tidak wajib?** Overshoot tetap menjadi spesifikasi, yaitu S14, maksimum 15%. Kami tidak menjadikannya syarat wajib karena overshoot adalah sifat struktur kendali yang diuji. Tugas alat ini adalah mengukurnya dengan tepat. | s9, s28 |
| 30 | **Kenapa air laut hanya 6–9 °C?** Rentang ini yang punya titik optimum acuan yang valid di model kami, jadi hasil ujinya bisa dibandingkan. Menguji 3 °C tanpa acuan hanya menghasilkan angka yang tidak bisa dinilai. Karena itu 3 °C masuk kolom Ideal. | s31; B200 h.7 |
| 31 | **Apa beda verifikasi dan validasi?** Verifikasi memeriksa apakah alat memenuhi spesifikasi. Validasi memeriksa apakah alat menjawab kebutuhan pengguna. Pembimbing industri sudah menilai alat uji ini sejalan, tetapi belum meninjau angka spesifikasinya satu per satu. | s10, s39; B200 h.9, h.14 |
| 32 | **Tiga kali percobaan apakah cukup?** Cukup untuk tujuannya, yaitu memeriksa apakah alat memberi hasil yang sama. Batasnya jelas, selisih paling besar 1%. Bersama rerata, kami melaporkan simpangan baku dan selang kepercayaan, jadi pembaca bisa menilai kekuatannya sendiri. ; **Didesak:** "Tiga data lemah secara statistik." Betul, selang kepercayaannya jadi lebar. Kalau waktunya ada, percobaannya kami tambah menjadi lima. | s39 |

### 9.5 Desain dan perangkat keras (B300)

| | | |
|---|---|---|
| 33 | **Kenapa perlu dua board?** Kalau kilang dan pengendali ada di satu board, sinyalnya hanya berpindah di memori. Dengan dua board, sinyal melewati DAC, kabel, dan ADC, sehingga error dan tundanya terjadi secara fisik dan bisa diukur. | s12, s13 |
| 34 | **Jetson bukannya berlebihan?** Tidak untuk tugas ini. Board harus menghitung model kilang di bawah 5 ms tiap 50 ms, sambil mencatat log dan melayani dashboard. Board ini juga sudah milik tim, jadi memilih yang lebih kecil tidak menghemat uang tunai dan justru mempersempit cadangan waktu hitung. ; **Didesak:** "Buktinya cukup cepat?" Itu yang diukur di PoC. Pilihannya bersyarat sampai S01 lulus. | s16; B300 h.12 |
| 35 | **Kenapa ESP32, bukan PLC?** Karena yang dibutuhkan adalah scan 100 ms yang teratur, dan FreeRTOS di ESP32 dirancang untuk tugas berjadwal. PLC lebih mirip lapangan, tetapi gugur di anggaran Rp1,5 juta. Yang diuji adalah jalur sinyal dan waktunya, bukan merek pengendalinya. ; **Didesak:** "Yakin jadwalnya tepat?" S02 dan S03 mengukurnya selama satu jam. | s12, s16 |
| 36 | **Kenapa tidak pakai ADC bawaan ESP32?** Error-nya sekitar 60 mV pada rentang ukur 2.300 mV, atau 2,6%, melewati batas 1%. Untuk ADS1115, gain error-nya paling besar 0,15% sebelum kalibrasi. | s16; B300 h.12 |
| 37 | **ADC 16 bit, DAC 12 bit. Apa gunanya 16 bit?** Resolusi rantai memang dibatasi DAC, sekitar 0,81 mV. ADC 12 bit yang kami bandingkan hanya mampu 2 mV, sehingga tidak lolos S08. Dengan ADC 16 bit, ADC bukan lagi bagian yang membatasi. | s17; B300 h.12 |
| 38 | **Kenapa sampling 100 ms?** Karena cukup cepat untuk loop kami. Waktu tunda terkecilnya 0,28 detik. Menurut aturan SIMC, sampling menambah tunda setengah periode, jadi 50 ms atau 18%, dan tambahan itu sudah masuk ke setelan PI. ; **Didesak:** "Kenapa tidak 10 ms?" Tambahan tundanya memang turun menjadi 5 ms, tetapi tunda dari sumber lain, seperti rata-rata ADC 48 ms, tetap ada. Beban hitungnya naik, sedangkan manfaatnya kecil. | B300 h.10; L8 di bab 12 |
| 39 | **Kenapa model dihitung tiap 50 ms?** Supaya ada nilai model yang baru untuk setiap scan pengendali. Lima puluh milidetik adalah separuh periode scan dan lebih kecil dari seperlima waktu tunda terkecil. Untuk memeriksa ketelitiannya, hasilnya akan dibandingkan dengan 25 dan 12,5 ms. | B300 h.10; B200 h.12 |
| 40 | **Apa yang terjadi kalau data hilang?** Kalau frame terakhir sudah berumur lebih dari 200 ms, alat masuk BACKUP dan menahan perintah valid terakhir. Setelah 10 detik, alat masuk FAULT dan harus di-reset, karena menahan perintah terlalu lama tidak bisa dianggap aman. ; **Didesak:** "Kalau kabel analognya yang putus?" Deteksinya sekitar 1,8 detik menurut perhitungan, belum memenuhi S06. Rancangannya harus kami perbaiki sebelum PCB dipesan. | s15; B300 h.9 |
| 41 | **Sumber error terbesarnya apa?** Drift tegangan catu 3,3 V, karena DAC memakainya sebagai acuan. Sumbangannya 1,5 dari 3,24 mV menurut perhitungan. Untuk mencapai kolom Ideal, perlu referensi tegangan terpisah. | s17; B300 h.13 |
| 42 | **Kenapa UART, bukan RS-485 atau CAN?** Kedua board ada di satu meja dengan kabel 1 meter. UART cukup, lebih murah, dan CRC mendeteksi frame rusak. Untuk jarak jauh, kami akan memilih RS-485. | s35; B300 h.8–9 |
| 43 | **Panasnya bagaimana?** Sudah masuk desain. Perhitungan menunjukkan ventilasi saja menghasilkan kenaikan 18 K dari batas 15 K, jadi aliran udara kipas board kilang ikut dipakai. Hasilnya diperiksa di uji S36. | s53; B300 h.13 |
| 44 | **Bagaimana Anda menyetel PI?** Dengan aturan SIMC. Tiap loop didekati dengan model orde satu dan tunda. Respons yang diminta disamakan dengan waktu tundanya, dan tunda jalur ukur 0,13 detik ikut dihitung. | B300 h.10 |
| 45 | **Kenapa modelnya tidak disederhanakan saja?** Board menjalankan versi dinamik yang sudah diringkas dari v10, bukan optimasi penuhnya. Kalau tetap terlalu berat, kami sudah menyiapkan model orde satu dengan tunda. | s21; B300 h.16 |
| 46 | **Kalau sensornya salah tetapi datanya normal, apakah alat tahu?** Tidak, dan itu sengaja. Sensor yang bias tetap mengirim data yang terlihat sah, seperti di lapangan. Alat uji meniru keadaan ini, lalu mencatat selisih antara nilai proses di model dan nilai yang dibaca pengendali. | s13; B200 h.11 |

### 9.6 Jadwal, biaya, dan tim

| | | |
|---|---|---|
| 47 | **Sudah sampai mana pengerjaannya?** Dokumen B200 dan B300 ditandatangani 20 Desember. Emulator kilang dan logika kendali satu loop sudah berjalan di laptop, dan akan kami tunjukkan di sesi demo. Berikutnya pembelian modul dan pengukuran satu kanal sinyal. ; **Didesak:** "Perangkat kerasnya?" Belum ada yang diukur, karena modulnya belum dibeli. | s19, s20 |
| 48 | **Kenapa PoC-nya belum pakai perangkat keras?** Kami mendahulukan logika kendali, karena bisa diperiksa tanpa membeli apa pun. Kesalahan logika lebih murah diperbaiki di laptop daripada setelah PCB dicetak. Rantai sinyal satu kanal adalah pengukuran berikutnya, dan PCB baru dipesan setelah kanal itu lulus. ; **Didesak:** "Jadi belum ada hasil analog?" Belum. Demo ini hanya menunjukkan logikanya. | s19; B300 h.11; argumen 7 |
| 49 | **Risiko terbesar proyek ini?** Model dinamik terlambat atau tidak stabil, nilainya 20 dari 25. Mitigasinya, model diuji di laptop dulu dan lingkupnya dikurangi bila perlu. | s21; B300 h.16 |
| 50 | **Bagaimana kalau PCB terlambat?** Kami memakai rantai sinyal sementara di perfboard, yaitu PCB berlubang untuk rangkaian percobaan, supaya penggabungan kedua board tetap bisa dimulai. Pemesanan PCB ada di jalur kritis, jadi keterlambatan yang panjang akan menggeser jadwal berikutnya. | s20; B300 h.11, h.16 |
| 51 | **Kenapa Jetson dihitung Rp0?** Karena sudah milik tim, jadi tidak keluar uang tunai. Untuk biaya membuat ulang satu unit, nilainya tetap kami hitung, dan totalnya sekitar Rp5,33 juta. | s18, s38 |
| 52 | **Bagian mana yang Anda kerjakan sendiri?** Di rencana, saya memegang sistem kendali, perangkat keras, dan perangkat lunak pengendali. Yoga memegang model proses dan board kilang. Untuk penyusunan dokumen, porsi saya lebih besar. | s3, s40–41 |
| 53 | **Apa yang akan Anda ubah kalau mengulang?** Saya akan mengukur satu kanal sinyal lebih awal, sebelum menulis B300, supaya anggaran error-nya langsung bisa dibandingkan dengan hasil ukur. | s53 |
| 54 | **Bukankah demo ini software-in-the-loop, pilihan A1 yang gugur?** Ya, versi laptopnya software-in-the-loop, dan itu tahap pertama yang wajar. A1 gugur sebagai produk akhir, karena tidak menguji sinyal fisik. Sebagai tahap awal, versi ini memeriksa logika kendali dan format datanya. Produknya tetap A3. | s12, s19 |
| 55 | **Apakah dokumen ini dibuat dengan AI?** Ya, kami memakai AI untuk draf teks, perhitungan awal, dan pemeriksaan terhadap Pedoman. Keputusan utamanya kami tentukan sendiri dengan masukan pembimbing. Perhitungan utamanya sudah saya ulang. | subbab 7.4 |

### 9.7 Kalau tidak tahu jawabannya

"Itu belum kami hitung, dan saya belum dapat menyimpulkannya dari data yang ada. Dugaan awal saya … karena …, dan cara memastikannya adalah …. Saya catat sebagai masukan untuk B400."

"Saya melihatnya sedikit berbeda, Pak. Alasannya …, dan itu tertulis di halaman …. Kalau … ternyata terjadi, baru pilihannya kami ubah."

"Saya belum dapat memastikan definisi yang Bapak maksud. Di dokumen kami, istilah … berarti …. Kalau maksudnya berbeda, mohon dijelaskan."

"Hal itu belum kami tetapkan di B300. Pilihannya … atau …, dan akan kami putuskan di awal B400." (Daftarnya di subbab 8.5.)

"Boleh saya pastikan pertanyaannya? Yang Bapak maksud … atau …?"

## 10 Naskah tiap slide (pemaparan 30 menit)

Pemaparan dijadwalkan pukul 08.05–08.35, setelah pembukaan 5 menit. Naskah ini diatur untuk **28,5 menit**: 30 detik untuk slide judul dan 28 menit untuk slide 2–24. Sisanya 1,5 menit untuk cadangan.

- **Kecepatan bicaranya** sekitar 105 kata per menit. Ini lebih pelan daripada obrolan biasa, supaya ada ruang untuk jeda dan menunjuk gambar. Waktunya dihitung dari jumlah kata, belum diukur dengan suaramu, jadi pakai stopwatch pada 30 Desember.
- **Jam di kanan atas** adalah target selesai tiap slide kalau pemaparan mulai tepat 08.05. Kalau mulainya mundur, geser semuanya dengan selisih yang sama.
- **Naskahnya tidak perlu dihafal kata demi kata.** Yang harus keluar adalah kalimat pertama dan angka-angkanya. Jangan membacakan isi tabel.

### Titik periksa waktu

| Selesai slide | Target | Kalau terlambat lebih dari 2 menit |
|---|---|---|
| 5 (akhir B100) | 08.11.00 | Slide 6 dan 7 cukup dua kalimat. |
| 10 (akhir B200) | 08.18.00 | Slide 11 dan 14 cukup dua kalimat. |
| 17 (akhir desain) | 08.26.30 | Slide 21 dan 22 cukup dua kalimat. |
| 24 (selesai) | 08.33.30 | Slide 9, 12, 17, 19, dan 24 tetap dibawakan utuh. |

**Versi dua kalimat** untuk slide yang boleh dipersingkat:

| | |
|---|---|
| **Slide 6** | "Alat uji hardware-in-the-loop berarti kilangnya model, sedangkan pengendali dan sebagian sinyalnya fisik. Pedoman meminta perangkat keras, dan bentuk ini memungkinkan kami menguji kendali tanpa menyentuh kilang." |
| **Slide 7** | "Di kiri riset kami, yaitu model kilang dan struktur SOC. Di kanan produk tugas akhirnya, yaitu alat yang menguji struktur itu dan merekam hasilnya." |
| **Slide 11** | "Di level 0, alat uji menerima konfigurasi, skenario, perintah, dan gangguan. Keluarannya rekaman, indeks kinerja, serta status alat." |
| **Slide 14** | "Setiap modul punya fungsi, masukan, dan keluaran yang jelas. Tiga loop tekanan yang cepat ada di board kilang, dan lima loop suhu ditutup board pengendali lewat rantai sinyal." |
| **Slide 21** | "Risiko terbesar kami model dinamik, nilainya 20 dari 25, dan mitigasinya mengurangi lingkup model. Alat ini tidak tersambung ke kilang dan tidak dipakai untuk keputusan operasi." |
| **Slide 22** | "Tabel ini menghubungkan masalah di B100, spesifikasi di B200, dan elemen desain di B300. Setiap spesifikasi punya rencana uji dengan nomor yang sama." |

### Setelah pemaparan

| Acara | Jam | Yang kamu lakukan |
|---|---|---|
| Tanya jawab, 65 menit | 08.35–09.40 | Buka slide 25, yaitu daftar lampiran yang bisa diklik. Catat tiap pertanyaan sebelum menjawab. |
| Demo PoC, 15 menit | 09.40–09.55 | Ikuti Panduan Demo PoC, sekitar 6 menit, lalu tanya jawab demo. Kalau waktunya tinggal 3 menit, pakai tiga bagian saja: pengenalan dua program (0:00), laju gas naik ke 103% (1:00), dan kabel data diputus sampai BACKUP lalu FAULT (3:30). |
| Penutup, 5 menit | 09.55–10.00 | Catat semua masukan. Ruangannya dipakai seminar lain pukul 10.00. |

Urutan ini bisa berubah; menurut teman, di ruang lain demonya pernah didahulukan. Karena itu, nyalakan demo sebelum pukul 08.00 dan biarkan berjalan. Kalau demo gagal dua kali, putar videonya. Jangan memperbaiki program di depan penguji.

### Slide 1. Judul

**30 detik** · selesai 08.05.30

\[Gambar, lihat PDF\]

Selamat pagi, Bapak dan Ibu. Perkenalkan, saya Bennaya. Rekan satu tim saya Gregorius Yoga. Judul kami LNG Control, yaitu alat uji untuk sistem kendali kilang LNG Hammerfest. Kilangnya berupa model, sedangkan pengendalinya perangkat fisik.

Paparan ini sekitar 28 menit. Urutannya masalah, spesifikasi, desain, lalu rencana pengujian.

Kalau Yoga tidak hadir: "Saya Bennaya. Rekan satu tim saya, Gregorius Yoga, berhalangan hadir."

| | |
|---|---|
| Tunjuk | Belum perlu menunjuk apa pun. Tatap penguji. |
| Mungkin ditanya | SOC itu state of charge? Bukan, self-optimizing control. Buka s59 |

### Slide 2. Masalah

**2 menit** · selesai 08.07.30

\[Gambar, lihat PDF\]

Gas alam perlu didinginkan sampai sekitar minus 162 derajat Celsius agar menjadi cair dan bisa dikirim dengan kapal. Kilang Hammerfest memakai tiga siklus pendingin bertingkat yang disebut mixed fluid cascade, atau MFC.

Titik operasi yang paling hemat di kilang ini tidak tetap. Saat suhu air laut naik, atau laju gas berubah, titik itu ikut bergeser. Di B100 kami memilih self-optimizing control, atau SOC. Idenya, gabungan beberapa pengukuran dijaga tetap konstan, sehingga kilang tetap dekat titik terbaiknya tanpa menghitung optimasi terus-menerus.

Masalahnya, untuk kilang LNG, studi SOC yang kami rujuk menilainya di simulasi, dan efek perangkatnya hanya diasumsikan. Di perangkat yang sebenarnya, sinyal bercampur noise, resolusinya terbatas, datangnya terlambat, dan sensornya bisa rusak.

Seberapa besar pengaruh sensor yang tidak sempurna? Menurut simulasi kami, selisih biaya terhadap operasi terbaik paling besar 0,65 dolar per jam kalau yang dihitung hanya noise. Kalau jarak aman dari batas dan error sensor suhu 0,4 kelvin ikut dihitung, angkanya menjadi 281,4 dolar per jam. Yang dimaksud di sini sensor di kilang, bukan error alat kami. Jadi, ketelitian sinyal tidak bisa diabaikan.

Jadi, sebelum sebuah struktur kendali diajukan ke sistem kendali kilang, struktur itu perlu dicoba dulu di perangkat fisik. Untuk itulah alat ini dibuat.

| | |
|---|---|
| Tunjuk | Kotak merah di kanan atas saat menyebut simulasi ideal, lalu baris “Mengapa” saat menyebut 281,4. |
| Mungkin ditanya | Dari mana angka 281,4? Bukankah studinya sudah memasukkan noise? Buka s42; argumen 2 |

### Slide 3. Kebutuhan dan stakeholder

**1,5 menit** · selesai 08.09.00

\[Gambar, lihat PDF\]

Dari B100 ada lima kebutuhan. Dua di antaranya syarat gugur. Pertama, batas proses harus selalu dipenuhi. Kedua, perintah kendali harus keluar tepat waktu. Kalau salah satunya gagal, keunggulan lain tidak dihitung.

Bobot tertinggi ada di kinerja ekonomi, yaitu 0,394. Di alat uji, kebutuhan ini menjadi kinerja kendali yang diukur di setiap uji, karena biaya dipengaruhi seberapa baik suhu dan tekanan dijaga. Dua kebutuhan sisanya adalah alat harus mudah dipakai, dan hasil ujinya harus terekam lengkap supaya bisa diulang.

Pengguna alat ini adalah peneliti kendali, yaitu orang yang merancang struktur kendali dan ingin tahu bagaimana struktur itu bekerja di perangkat fisik. Operator kilang bukan penggunanya, dan alat ini tidak dipakai untuk keputusan operasi. Dosen pembimbing berperan sebagai penilai, dan kebutuhannya adalah perangkat keras sungguhan dengan spesifikasi yang bisa diukur.

Pada 20 Desember, pembimbing industri kami, sebagai calon pengguna, menilai alat uji ini menarik dan sejalan dengan diskusi awal. Masukan lanjutannya kami bawa ke tahap implementasi.

| | |
|---|---|
| Tunjuk | Dua baris “wajib (syarat gugur)” di tabel kiri, lalu kutipan di kiri bawah. |
| Mungkin ditanya | Siapa penggunanya? Apakah sudah divalidasi? Buka s39, s43 |

### Slide 4. Analisis batasan

**1 menit** · selesai 08.10.00

\[Gambar, lihat PDF\]

Ada empat batasan yang paling menentukan desain kami. Pertama, tim kami hanya dua orang, jadi kami memakai modul siap pakai dan hanya merancang dua PCB sendiri.

Kedua, anggaran tunainya 1,5 juta rupiah. PLC industri tidak terjangkau dengan anggaran ini. Ketiga, data operasi kilang tidak tersedia, jadi modelnya kami susun dari pustaka dan data publik. Ini cukup untuk tujuan kami, karena yang dibandingkan adalah dua uji pada model yang sama, untuk perubahan kecil di sekitar titik operasinya.

Keempat, aturan tugas akhir mengharuskan ada perancangan perangkat keras. Untuk keselamatan, tegangan di dalam enclosure paling tinggi 20 volt DC, dan adaptornya ada di luar. Adaptornya pun yang bersertifikat.

| | |
|---|---|
| Tunjuk | Baris “Anggaran tunai”, “Data kilang”, dan “Aturan TA”. Baris lain tidak perlu dibaca. |
| Mungkin ditanya | Kenapa tidak memakai PLC? Buka s44 |

### Slide 5. Alternatif solusi

**1 menit** · selesai 08.11.00

\[Gambar, lihat PDF\]

Di B100 kami membandingkan tiga metode kendali. Nilainya berasal dari perbandingan berpasangan, dan jumlah ketiganya satu. Penjadwalan setpoint mendapat 0,243. Feedback real-time optimization, atau RTO, mendapat 0,353. SOC mendapat nilai tertinggi, 0,403.

SOC terpilih karena perhitungan beratnya selesai sebelum operasi. Saat berjalan, pengendali cukup mengalikan matriks dan menjalankan PI. RTO bisa lebih dekat ke optimum, tetapi harus terus menghitung selama operasi, dan modelnya harus selalu cocok. Kelemahan SOC, matriksnya hanya berlaku di sekitar titik operasinya, jadi kami menyiapkan dua matriks.

Jadi, metode kendalinya dipilih di B100, sedangkan arsitektur perangkatnya dipilih di B300.

| | |
|---|---|
| Tunjuk | Batang hijau S2, lalu kotak “Bentuk produk”. |
| Mungkin ditanya | Kapan RTO menang? Buka s43; B100 h.18 |

### Slide 6. Mengapa alat uji hardware-in-the-loop

**1 menit** · selesai 08.12.00

\[Gambar, lihat PDF\]

Kenapa bentuknya alat uji hardware-in-the-loop? Artinya, kilangnya model, sedangkan pengendali dan sebagian sinyalnya fisik. Kami tidak perlu menyentuh kilang, dan pengendalinya tetap menghadapi sinyal yang tidak sempurna seperti di lapangan.

Ada dua dasarnya. Pedoman tugas akhir meminta perancangan perangkat keras, jadi perangkat lunak di komputer saja tidak cukup. Masukan pembimbing juga mengarah ke sana, yaitu kilang cukup dimodelkan, dan fokusnya membangun sistem kendali.

Di kanan ada contoh serupa dari materi kuliah. Produknya juga alat eksperimen beserta prosedur ujinya. Bentuk akhirnya tetap kami pilih lewat perbandingan lima arsitektur, nanti di slide 12. Jadi, aturan menentukan syaratnya, dan perbandingan menentukan bentuknya.

| | |
|---|---|
| Tunjuk | Kolom kiri dan tengah, lalu tabel contoh di kanan. |
| Mungkin ditanya | Bukankah solusinya sudah ditentukan dari awal? Buka s12, s44 |

### Slide 7. Riset dan produk TA

**1 menit** · selesai 08.13.00

\[Gambar, lihat PDF\]

Slide ini memisahkan riset dan produk kami. Kotak kiri adalah riset, yaitu model kilang dan struktur SOC. Model itu berskala Hammerfest. Yang masuk ke alat uji adalah versi ringkasnya dan file konfigurasi berisi setelan pengendali. Risetnya tetap berjalan terpisah.

Kotak kanan adalah produk tugas akhir, yaitu dua board, rantai sinyal, panel gangguan, dan perangkat lunaknya. Inilah yang kami rancang, bangun, dan uji.

Cara pakainya begini. Peneliti memuat file konfigurasi, memilih skenario, menjalankan uji sambil memberi gangguan, lalu mengunduh rekaman dan indeks kinerjanya. Rekaman itu menjadi bahan untuk menilai dan memperbaiki struktur kendalinya. Struktur lain juga bisa dicoba tanpa merakit ulang, selama sinyalnya sama.

| | |
|---|---|
| Tunjuk | Kotak kiri, kotak kanan, lalu panah bawah yang kembali ke riset. |
| Mungkin ditanya | Apa bedanya dengan riset pembimbing? Buka s55 |

### Slide 8. Kebutuhan, tujuan, dan sasaran awal

**1 menit** · selesai 08.14.00

\[Gambar, lihat PDF\]

Tujuan proyek ini adalah merancang dan membangun alat uji beserta prosedurnya. Alat ini mengukur empat hal pada sistem kendali, yaitu steady-state error, overshoot, settling time, dan pelanggaran batas proses. Pengukuran berlangsung saat prosesnya berubah atau sinyalnya diganggu. Besar bias dan noise bisa diatur.

Tiap spesifikasi punya dua angka. Kolom TA adalah angka yang diuji di B500. Kolom Ideal adalah sasaran bila waktu dan dana tidak dibatasi. Kami memisahkannya supaya batas ujinya realistis untuk prototipe, dan arah pengembangannya tetap terlihat.

Kerugian ekonomi tidak kami jadikan spesifikasi, karena angka itu ditentukan struktur kendali dan kilangnya, bukan alat yang kami bangun.

| | |
|---|---|
| Tunjuk | Kotak “Tujuan”, lalu tabel kanan bawah. |
| Mungkin ditanya | Kenapa penghematan bukan spesifikasi? Buka s23 |

### Slide 9. Spesifikasi wajib lulus

**2,5 menit** · selesai 08.16.30

\[Gambar, lihat PDF\]

B200 menetapkan 45 spesifikasi, dan 19 di antaranya wajib lulus. Kami memilih 19 itu dengan tiga pertanyaan.

Pertanyaan pertama, apakah kendalinya tepat waktu dan batas prosesnya aman? Ini lima spesifikasi yang berasal dari syarat gugur B100. Misalnya, periode scan PI 100 milidetik, dan perintah harus keluar paling lambat 100 milidetik setelah data diterima. Selama uji tanpa gangguan sinyal, jumlah pelanggaran batas proses harus nol. Model kilangnya dihitung tiap 50 milidetik, dan 99 persen hitungannya harus selesai dalam 5 milidetik, supaya masih ada waktu untuk membaca sinyal dan menyimpan rekaman.

Pertanyaan kedua, apakah angka dari alat ini bisa dipercaya? Ada delapan spesifikasi. Yang utama, error saluran ukur paling besar 1 persen dari rentang, resolusinya 0,05 persen, dan frame yang hilang paling banyak 0,1 persen. Alat juga harus bisa menyuntikkan minimal empat jenis gangguan, dan hasil tiap percobaan paling jauh 1 persen dari rata-ratanya. Kalau kelompok ini gagal, kami tidak tahu mana sifat pengendali dan mana kesalahan alat ukurnya.

Pertanyaan ketiga, apakah alatnya aman dan sesuai batasan? Ada enam spesifikasi. Dayanya paling besar 30 watt, massanya paling besar 2,5 kilogram, dan tegangan di dalamnya paling tinggi 20 volt. Saat data tidak valid, alat harus masuk mode BACKUP, yaitu menahan perintah terakhir, dalam 300 milidetik. Batasan ukuran dan massa berasal dari B100, karena alat ini harus muat di satu meja lab dan bisa dibawa satu orang.

Sisanya, 26 spesifikasi, tetap kami uji dan laporkan. Isinya kinerja kendali, kemudahan pakai, dan ketahanan alat. Contohnya overshoot. Overshoot adalah sifat struktur kendali yang sedang diuji. Kalau overshoot-nya besar dan alat ini mencatatnya dengan tepat, alat ukurnya bekerja, dan yang perlu diperbaiki adalah struktur kendalinya.

| | |
|---|---|
| Tunjuk | Tunjuk satu kolom untuk satu pertanyaan, dari kiri ke kanan. |
| Mungkin ditanya | Kenapa overshoot tidak wajib? Dari mana angka 1%? Buka s26–31, s46–48 |

### Slide 10. Rencana verifikasi spesifikasi

**1,5 menit** · selesai 08.18.00

\[Gambar, lihat PDF\]

Setiap spesifikasi punya satu prosedur uji, dan syarat lulusnya ditetapkan sebelum uji dijalankan. Diagram V ini memasangkan setiap tahap perancangan di kiri dengan tahap pengujiannya di kanan. Desain rinci diuji per bagian, arsitektur diuji saat semua bagian digabung, spesifikasi diuji pada alat utuh, dan kebutuhan diperiksa bersama pengguna.

Dua contoh. Untuk waktu, kami akan memasang pin uji di board dan merekamnya dengan logic analyzer selama satu jam. Untuk error saluran, kami akan menguji 11 titik dari 0 sampai 100 persen rentang di setiap saluran, dengan multimeter sebagai acuan. Semua titik harus di dalam batas. Di uji ini yang dipakai adalah nilai terburuk, bukan rata-rata, karena satu titik yang meleset sudah bisa mengacaukan hasil uji.

Verifikasi menjawab apakah alat memenuhi spesifikasi. Validasi menjawab apakah alat berguna bagi penggunanya. Keduanya dijadwalkan di B500. Logic analyzer-nya dipinjam dari laboratorium, sehingga tidak membebani anggaran. Untuk kinerja kendali, setiap loop diuji tiga kali, sedangkan batas proses dipantau dalam tiga skenario yang masing-masing berjalan 30 menit.

| | |
|---|---|
| Tunjuk | Pasangan kotak kiri dan kanan pada diagram V, lalu baris A dan B di tabel. |
| Mungkin ditanya | Bagaimana cara mengukur latensi? Buka s49–51 |

### Slide 11. Diagram level 0

**1 menit** · selesai 08.19.00

\[Gambar, lihat PDF\]

Sekarang kita masuk ke B300. Di level 0, alat uji dilihat sebagai satu kotak: apa yang masuk dan apa yang keluar. Isinya belum dibahas.

Dari kiri, masukannya adalah konfigurasi struktur kendali, data model kilang, skenario seperti perubahan suhu air laut, perintah pengguna, dan gangguan yang disuntikkan dengan sengaja.

Di kanan, keluaran utamanya adalah rekaman dan indeks kinerja kendali, error sinyal yang terukur, serta catatan kejadian dan status alat. Perkiraan kerugian ekonomi hanya keluaran tambahan untuk bahan diskusi. Pembagian ini penting. Perubahan proses, seperti air laut yang lebih hangat, terjadi di dalam model. Gangguan sinyal, seperti kabel putus, terjadi di jalur sinyalnya, sedangkan kilangnya sendiri tidak berubah.

| | |
|---|---|
| Tunjuk | Panah kiri dari atas ke bawah, lalu panah kanan. |
| Mungkin ditanya | Mana yang gangguan, mana yang perintah? Buka s35, s57 |

### Slide 12. Alternatif arsitektur dan pilihan akhir

**1,5 menit** · selesai 08.20.30

\[Gambar, lihat PDF\]

Kami membandingkan lima arsitektur. Syarat gugur diperiksa lebih dulu. Simulasi di satu komputer gugur karena tidak memakai perangkat keras dan perlu laptop. PLC adalah pengendali yang lazim di industri, jadi paling mirip lapangan, tetapi melewati anggaran.

Tiga yang tersisa dinilai dengan enam kriteria. Bobotnya diturunkan dari kebutuhan B100 dan ditetapkan sebelum penilaian. Bobot terbesar ada pada akurasi model dan skenario, yaitu 0,28, lalu pada efek sinyal fisik, yaitu 0,20. Arsitektur A3, yaitu dua board dengan sinyal analog dan digital, mendapat 4,20. A5 yang hanya digital mendapat 3,60, dan A2 dengan satu board 3,24.

Lalu kami periksa apakah hasilnya bergantung pada bobot. Kalau setiap bobot dinaikkan atau diturunkan 20 persen, A3 tetap teratas. Kalau bobot efek sinyal fisik dihapus, A3 dan A5 seri di 4,00. Jadi, keunggulan A3 memang datang dari sinyal analognya, dan pengaruh itulah yang ingin kami ukur.

| | |
|---|---|
| Tunjuk | Baris A1 dan A4 yang gugur, lalu baris A3. |
| Mungkin ditanya | Bagaimana kalau bobotnya berubah? Buka s43–45 |

### Slide 13. Diagram level 1

**1,5 menit** · selesai 08.22.00

\[Gambar, lihat PDF\]

Level 1 membuka kotak tadi. Panah di luarnya sama persis dengan level 0.

Di kiri ada board kilang. Setiap 50 milidetik, board ini menghitung keadaan kilang yang baru. Di kanan ada board pengendali. Board ini menghitung SOC setiap 1 detik dan menjalankan lima loop PI setiap 100 milidetik.

Di antara keduanya ada rantai sinyal, yaitu bagian yang berwarna merah. Nilai dari board pengirim diubah menjadi tegangan, melewati kabel 1 meter dan filter, lalu dibaca lagi sebagai angka di board penerima. Filternya meredam sinyal yang lebih cepat dari sekitar 16 hertz. Di jalur inilah noise dan error fisik muncul.

Ada empat pengukuran dan dua perintah yang lewat jalur analog. Sinyal lainnya lewat UART. Panel gangguan di bawah punya empat jenis gangguan. Bias dan kabel putus terjadi pada tegangannya. Noise dan valve macet ditambahkan lewat program. Posisi setiap sakelar ikut tercatat, sehingga di rekaman terlihat kapan gangguan mulai dan bagaimana pengendali menanggapinya.

| | |
|---|---|
| Tunjuk | Ikuti sinyalnya dengan tangan: M2, M4, M3, lalu kembali ke M2. |
| Mungkin ditanya | Kenapa hanya empat pengukuran yang analog? Buka s32, s35 |

### Slide 14. Kebutuhan fungsional tiap modul

**1 menit** · selesai 08.23.00

\[Gambar, lihat PDF\]

Setiap modul punya fungsi, masukan, dan keluaran yang jelas, jadi bisa dibangun dan diuji sendiri-sendiri.

Yang perlu saya tekankan adalah pembagian loop. Tiga loop tekanan yang cepat berjalan di board kilang, seperti pengendali lokal di lapangan. Lima loop suhu, yaitu empat superheat dan suhu LNG, ditutup oleh board pengendali lewat rantai sinyal. Pembagian ini meniru praktik di kilang, yaitu loop yang cepat ditangani di dekat peralatannya, sedangkan pengaturan keseluruhannya ada di sistem kendali.

Modul M4 dan M5, yaitu rantai sinyal dan panel gangguan, kami rancang PCB-nya sendiri. Board, ADC, dan DAC memakai modul siap pakai.

| | |
|---|---|
| Tunjuk | Baris M2, M3, dan M4, lalu teks “Pembagian loop”. |
| Mungkin ditanya | Bagian mana yang dirancang sendiri? Buka s32–33, s53 |

### Slide 15. State diagram pengelola mode

**1 menit** · selesai 08.24.00

\[Gambar, lihat PDF\]

Alat ini punya lima mode. Setelah menyala, alat berada di INIT untuk memeriksa konfigurasi dan kalibrasi, lalu masuk MANUAL. Pengguna memindahkannya ke AUTO dengan tombol. Perpindahannya dirancang tanpa lonjakan perintah, karena selama MANUAL, PI ikut menyamakan nilainya dengan perintah pengguna.

Kalau data tidak valid, misalnya umurnya lebih dari 200 milidetik, alat masuk BACKUP dan menahan perintah valid terakhir. Ini dibatasi 10 detik. Setelah itu alat masuk FAULT, karena kilangnya terus berubah sedangkan perintahnya tidak. Kalau data kembali normal selama 2 detik dan pengguna mengonfirmasi, alat kembali ke MANUAL, tidak langsung ke AUTO. FAULT hanya bisa ditinggalkan lewat reset.

| | |
|---|---|
| Tunjuk | Ikuti panah INIT, MANUAL, AUTO, BACKUP, FAULT. |
| Mungkin ditanya | Aman tidak menahan perintah terakhir? Buka s34, s52 |

### Slide 16. Pemilihan board dan konverter

**1 menit** · selesai 08.25.00

\[Gambar, lihat PDF\]

Untuk board kilang kami memilih Jetson Orin Nano Super dengan skor 4,38. Pilihan ini baru final setelah waktu hitung modelnya diukur. Untuk pengendali, ESP32 mendapat 4,49 karena FreeRTOS dirancang untuk menjaga jadwal. Keteraturannya akan kami ukur.

Konverter bawaannya tidak kami pakai. Error ADC-nya sekitar 2,6 persen, padahal batas kami 1 persen. Karena itu kami memakai ADC luar 16 bit, ADS1115, dan DAC luar 12 bit, MCP4725. Menurut perhitungan, rantai sinyal dengan keduanya diperkirakan memenuhi spesifikasi setelah kalibrasi 11 titik.

| | |
|---|---|
| Tunjuk | Baris merah di tiap tabel dan kolom “Hasil” di kanan. |
| Mungkin ditanya | Jetson bukannya berlebihan? Buka s45, s53 |

### Slide 17. Anggaran error dan latensi

**1,5 menit** · selesai 08.26.30

\[Gambar, lihat PDF\]

Sebelum membeli komponen, kami menghitung dulu apakah desainnya memenuhi spesifikasi. Perkiraan error pada kasus terburuk adalah 3,24 milivolt, atau 0,11 persen dari rentang. Batasnya 1 persen, sekitar sembilan kali lebih besar.

Penyumbang terbesarnya drift tegangan catu, karena DAC memakainya sebagai referensi. Untuk mencapai kolom Ideal, kami perlu referensi tegangan terpisah.

Untuk latensi, waktu dari pengiriman frame data sampai perintah keluar diperkirakan 11,1 milidetik, dari batas 100 milidetik. Bagian terlamanya adalah perhitungan SOC dan PI, sekitar 5 milidetik. Daya maksimumnya 26 watt.

Perhitungan ini juga mengubah desainnya. Dengan ventilasi saja, suhu di dalam naik sekitar 18 kelvin, melewati batas 15 kelvin. Karena itu, aliran udara kipas kami masukkan ke desain.

Semua angka ini hasil perhitungan dari datasheet dan asumsi yang kami beri label. Error salurannya diperiksa lewat satu kanal sebelum PCB dipesan. Latensi, daya, dan suhunya punya uji sendiri.

| | |
|---|---|
| Tunjuk | Dua baris jumlah yang berwarna merah, lalu kalimat terakhir di kanan bawah. |
| Mungkin ditanya | Sudah diukur? (Belum, lihat 8.3.) ADC 16 bit, kenapa resolusinya 11 bit? Buka s34, s36, s46 |

### Slide 18. Daftar komponen dan biaya

**1 menit** · selesai 08.27.30

\[Gambar, lihat PDF\]

Anggaran tunainya Rp1.247.500 dari batas 1,5 juta rupiah, sudah termasuk dana kontingensi 10 persen. Jetson, ESP32, dan adaptornya milik tim, jadi tercatat nol rupiah di sini. Biaya kalau semuanya harus dibeli tetap kami hitung di lampiran.

Kami juga memeriksa kalau harga naik. Bila harga ADC dan DAC naik dua kali, totalnya masih di bawah batas. Bila harga PCB naik dua kali, totalnya sedikit melewati batas, dan rencananya kedua PCB digabung menjadi satu. Harga yang belum pasti kami beri label asumsi.

| | |
|---|---|
| Tunjuk | Baris total di bawah tabel. |
| Mungkin ditanya | Kenapa Jetson dihitung nol rupiah? Buka s38, s56, s62 |

### Slide 19. Proof of Concept: rencana

**1 menit** · selesai 08.28.30

\[Gambar, lihat PDF\]

Slide ini memuat rencana Proof of Concept, atau PoC, di perangkat keras. Yang diuji lebih dulu adalah bagian paling berisiko, yaitu waktu hitung model di Jetson dan satu kanal rantai sinyal. PCB baru dipesan setelah kanal itu lulus. Setelah itu satu loop suhu LNG akan dijalankan utuh, dari model ke pengendali dan kembali lagi. Kabelnya akan dicabut untuk melihat apakah alat masuk BACKUP lalu FAULT.

Uji di slide ini berjalan setelah modulnya dibeli. Yang sudah siap hari ini adalah demo perangkat lunak, dan akan kami tunjukkan di sesi demo. Demo itu memeriksa logika kendalinya pada satu loop, termasuk perpindahan ke BACKUP dan FAULT. Error analog dan latensinya baru bisa diperiksa di perangkat fisik.

Kalau pengendali di demo sudah berjalan di ESP32, ganti "demo perangkat lunak" menjadi "demo dengan pengendali di ESP32 dan kilang di laptop".

| | |
|---|---|
| Tunjuk | Baris merah “Demonstrasi end-to-end”, lalu baris S01 dan S07. |
| Mungkin ditanya | Kenapa belum ada perangkat kerasnya? Buka s39, s53 |

### Slide 20. Gantt sampai B500

**1 menit** · selesai 08.29.30

\[Gambar, lihat PDF\]

Jadwal ini dibuat per minggu sampai W16. Batang merah adalah jalur kritis, yaitu rangkaian pekerjaan yang kalau terlambat akan memundurkan tanggal selesai. Urutannya rantai sinyal satu kanal, desain PCB, perakitan, integrasi, lalu pengujian. Monev B400 ada di W7 dan Monev B500 di W14. Libur Idulfitri di sekitar W8 sudah kami perhitungkan, sehingga pengujian tahap pertama diberi tambahan satu minggu.

Pembelian modul dan uji satu kanal kami geser ke setelah seminar. Dua pekerjaan itu menjadi prioritas pertama, karena pekerjaan sesudahnya menunggu keduanya. Pengembangan perangkat lunak berjalan bersamaan, jadi waktunya tidak terbuang.

| | |
|---|---|
| Tunjuk | Batang merah dari kiri atas ke kanan bawah, lalu garis W7 dan W14. |
| Mungkin ditanya | Sudah sampai mana? Masih terkejar? Buka s40–41, s56 |

### Slide 21. Risiko proyek dan batas produk

**1 menit** · selesai 08.30.30

\[Gambar, lihat PDF\]

Risiko terbesar kami ada di model dinamik. Nilainya 20 dari 25, yaitu peluang 4 dikali dampak 5, menurut penilaian kami. Mitigasinya, model diuji di laptop dulu, dan lingkupnya dikurangi bila terlalu berat.

Berikutnya adalah board kilang yang ternyata tidak memenuhi batas waktu hitung. Kalau itu terjadi, modelnya kami ringkas. Ada juga risiko PCB datang terlambat. Untuk itu, kami menyiapkan rantai sinyal sementara di perfboard, yaitu PCB berlubang, sehingga penggabungan tetap bisa dimulai.

Batas produknya juga jelas. Alat ini tidak tersambung ke kilang, tidak bersertifikat, dan tidak dipakai untuk keputusan operasi. Sasarannya TRL 4, tingkat kesiapan teknologi yang sudah diuji di lab.

| | |
|---|---|
| Tunjuk | Baris “Model dinamik” dengan nilai 20, lalu teks “Batas produk”. |
| Mungkin ditanya | Apa rencana cadangannya? Buka s52, s37 |

### Slide 22. Matriks ketertelusuran

**1 menit** · selesai 08.31.30

\[Gambar, lihat PDF\]

Tabel ini menghubungkan ketiga dokumen. Cara membacanya dari kiri ke kanan, yaitu dari masalah dan kebutuhan di B100, ke spesifikasi di B200, lalu ke elemen desain di B300. Contohnya baris ketiga. Masalahnya, tenggat perintah belum ditetapkan. Kebutuhannya, perintah tepat waktu. Di B200 kebutuhan ini menjadi beberapa spesifikasi, misalnya batas waktu hitung model, periode scan, dan batas latensi. Di B300, jawabannya adalah model dengan periode hitung 50 milidetik dan siklus kendali 100 milidetik.

Di B500, nomor ujinya sama dengan nomor spesifikasinya. Jadi, setiap kebutuhan punya spesifikasi, dan setiap spesifikasi punya rencana uji.

| | |
|---|---|
| Tunjuk | Baris P3 dari kiri ke kanan. |
| Mungkin ditanya | Coba telusuri satu contoh lain. Buka s46–51 |

### Slide 23. Perkiraan dampak

**30 detik** · selesai 08.32.00

\[Gambar, lihat PDF\]

Slide ini menunjukkan seberapa peka biaya terhadap akurasi sensor. Dalam simulasi, kerugian terburuk naik dari 281,4 menjadi 417,2 dolar per jam kalau error sensor suhu LNG naik dari 0,4 ke 0,6 kelvin. Ini gambaran skala, bukan janji penghematan.

| | |
|---|---|
| Tunjuk | Angka tengah dan angka kanan. |
| Mungkin ditanya | Apakah penghematannya nyata? Buka s42 |

### Slide 24. Kesimpulan dan rencana berikutnya

**1,5 menit** · selesai 08.33.30

\[Gambar, lihat PDF\]

Saya tutup dengan tiga kesimpulan. Pertama, produk kami adalah alat uji hardware-in-the-loop dengan 45 spesifikasi, dan 19 di antaranya wajib lulus.

Kedua, dari lima arsitektur, yang terpilih adalah dua board dengan sinyal analog sungguhan. Keunggulannya datang dari jalur analognya, dan itulah yang ingin kami ukur.

Ketiga, menurut perhitungan, error salurannya 0,11 persen, perintah keluar dalam 11,1 milidetik, dayanya 26 watt, dan biayanya di bawah 1,5 juta rupiah. Keempatnya masih perkiraan desain, dan semuanya di dalam batas.

Pekerjaan berikutnya adalah membuktikannya di perangkat keras. Kami mulai dari satu kanal sinyal dan waktu hitung model. PCB dipesan setelah kanal itu lulus. Setelah itu kami masuk ke implementasi dan Monev B400 di W7.

Terima kasih, Bapak dan Ibu. Kami siap menerima pertanyaan.

| | |
|---|---|
| Tunjuk | Kotak “Kesimpulan”, lalu tabel jadwal. Kalimat terakhir diucapkan sambil menatap penguji. |
| Mungkin ditanya | Apa yang pertama kali akan dikerjakan? Buka s39–41 |

## 11 Lembar angka dan daftar istilah

Cetak bab ini. Tutup kolom Nilai, lalu uji dirimu sendiri. Kolom Jenis bukti mengingatkan kata yang harus kamu pakai: "menurut simulasi", "menurut perhitungan", atau "kami menetapkan". Belum ada satu pun hasil pengukuran di perangkat keras prototipe. Waktu hitung 0,50 ms di cloud server (subbab 6.2) memang hasil ukur, tetapi mesinnya bukan Jetson.

| Besaran | Nilai | Jenis bukti | Rujukan |
|---|---|---|---|
| Pilihan dan spesifikasi | | | |
| Jumlah spesifikasi; yang wajib | 45; 19 = 5 + 8 + 6 | keputusan | B200 h.7, s9 |
| Skor metode: penjadwalan / SOC / RTO | 0,243 / 0,403 / 0,353 (jumlahnya 1) | penilaian tim | B100 h.18 |
| Bobot N1; N2; N3; N4; N5 | 0,394; 0,124; 0,234; 0,124; 0,124 | penilaian tim | B100 h.17, h.28 |
| Skor arsitektur A2 / A3 / A5 (skala 5) | 3,24 / 4,20 / 3,60 | penilaian tim | B300 h.7 |
| Skor board kilang: Jetson / Pi 3B | 4,38 / 3,24 | penilaian tim | B300 h.12 |
| Skor pengendali: ESP32 / Pi 3B / Jetson | 4,49 / 3,26 / 3,05 | penilaian tim | B300 h.12 |
| Waktu | | | |
| Periode SOC / scan PI / Δt model | 1 s / 100 ms / 50 ms | keputusan | B300 h.10 |
| Batas waktu hitung model | 5 ms = 10% Δt | keputusan | B200 S01 |
| Latensi sampai perintah keluar (S05) | 11,1 ms, sudah termasuk kirim D1 2,6 ms; batas 100 ms | perhitungan | B300 h.13 |
| Ketertinggalan rata-rata bacaan | ≈ 133 ms, 47% dari θ terkecil; menambah tunda di setelan PI | perhitungan | B300 h.10 |
| Waktu tunda θ terkecil | 0,28 s, superheat sh3 | simulasi | B300 h.10 |
| Umur frame yang masih boleh dipakai | 200 ms | keputusan | B300 h.9 |
| Batas waktu masuk BACKUP (S06) | 300 ms; perhitungan untuk frame hilang 220 ms | keputusan; perhitungan | B200 S06, B300 h.9 |
| Lama BACKUP sebelum FAULT | 10 s | keputusan | B300 h.9 |
| UART; frame D1; frame D2 | 460,8 kbaud; 120 B, 2,6 ms; 68 B, 1,5 ms | perhitungan | B300 h.9 |
| Deteksi kabel analog putus dari 1,5 V | ≈ 1,8 s, belum memenuhi S06 | perhitungan sendiri | subbab 8.4 |
| Sinyal | | | |
| Pengukuran: SOC + batas | 31 = 17 + 14; analog 4, digital 27 | keputusan | B300 h.14 |
| Perintah | 16 = analog 2 + digital 14 | keputusan | B300 h.14 |
| Rentang analog; T_LNG | 0–3,0 V; −165…−145 °C, 1 K = 150 mV | keputusan | B300 h.14 |
| Error saluran ukur; dengan multimeter | 3,24 mV = 0,11%; 4,94 mV = 0,16% | perhitungan | B300 h.13 |
| Filter RC | 1 kΩ, 10 µF, 15,9 Hz | perhitungan | s33 |
| Bias maksimum | ±5% = ±150 mV = ±1 K pada T_LNG | keputusan | B300 h.14 |
| Fisik dan biaya | | | |
| Daya maksimum | 26,0 W dari batas 30 W | perhitungan | B300 h.13 |
| Ukuran; massa | 250 × 190 × 80 mm; 1,11 kg | \[ASUMSI\] | B300 h.13 |
| Kenaikan suhu udara terhadap ruangan pada 26 W | 29 K tertutup; 18 K dengan ventilasi; batas 15 K, jadi perlu aliran kipas | perhitungan | s53, B300 h.13 |
| Biaya tunai | Rp1.247.500 dari Rp1,5 juta | perhitungan, sebagian \[ASUMSI\] | B300 h.16 |
| Model kilang | | | |
| Biaya terbaik nominal J\* | 18.219,95 USD/jam | simulasi | B200 h.14 |
| Daya poros kompresor nominal | 139,52 MW | simulasi | s42 |
| Kerugian terburuk terhadap J\*, 23 kasus: noise saja | 0,65 USD/jam | simulasi | s42 |
| … jarak aman saja, 0,4 K | 147,9 USD/jam | simulasi | s42 |
| … jarak aman + error acak, 0,4 K | 281,4 USD/jam | simulasi | s42 |
| … jarak aman + error acak, 0,6 K | 417,2 USD/jam | simulasi | s23 |
| Besaran operasi; batas aktif; sisa derajat kebebasan | 16; 12; 4 (di R1) | simulasi | s42 |
| Kapasitas pada air laut 9 °C | ≈ 107,8% nominal | simulasi | s42 |
| Jadwal | | | |
| W1 EL4091 | 18 Januari 2027 | \[ASUMSI\] | B300 h.11 |
| Monev B400 / Monev B500 / tanda tangan | W7 / W14 / W16 | rencana | s20 |

### Mana yang sudah terbukti?

| Pernyataan | Status | Yang boleh dikatakan | Yang belum boleh disimpulkan |
|---|---|---|---|
| SOC menjaga biaya dekat J\* | simulasi v10 | "Di model, kerugiannya kecil kalau hanya ada noise." | Kilang Hammerfest akan lebih hemat |
| Error 0,11%, latensi 11,1 ms, daya 26 W | perhitungan desain | "Diperkirakan memenuhi batas." | Alatnya sudah lulus |
| A3 dan SOC paling cocok | penilaian tim | "Skornya tertinggi dan bertahan pada perubahan bobot yang kami uji." | Pilihan ini terbukti terbaik |
| Kendali satu loop, BACKUP, dan FAULT berjalan | demo di laptop | "Logikanya sudah berjalan di perangkat lunak." | Error analog dan waktunya sudah terbukti |
| Kabel analog putus dalam 1,8 s | perhitungan modul | "Menurut perhitungan, S06 belum terpenuhi untuk kasus ini." | Nilai pastinya di alat |
| Kinerja di perangkat keras; data kilang | **belum ada** | "Belum diukur." | Apa pun |

### Daftar istilah

| | | | |
|---|---|---|---|
| **ADC / DAC** | Pengubah tegangan menjadi angka / angka menjadi tegangan. | **LNG** | Liquefied natural gas, gas alam yang dicairkan. |
| **AHP** | Cara memberi bobot dengan membandingkan kriteria berpasangan. | **LSB** | Satu kode terkecil pada konverter. |
| **Akurasi / resolusi** | Kedekatan dengan nilai benar / perubahan terkecil yang terbaca. | **MFC** | Mixed Fluid Cascade: tiga siklus refrigeran campuran yang bertingkat. |
| **B100–B500** | Dokumen TA: proposal, spesifikasi, desain, implementasi, pengujian. | **Monev** | Monitoring dan evaluasi oleh dosen selama TA. |
| **Back-off** | Jarak aman setpoint dari batas. | **NPV** | Nilai sekarang dari semua uang masuk dan keluar. |
| **Batas aktif** | Batas yang tersentuh persis di titik termurah. | **Overshoot** | Lonjakan melewati setpoint. |
| **Baud** | Laju sinyal UART; di sini sama dengan bit per detik. | **Peng–Robinson / SRK** | Dua persamaan keadaan untuk menghitung sifat campuran gas dan cairan. |
| **Bias / drift** | Pergeseran bacaan yang tetap / yang berubah menurut waktu atau suhu. | **PI / SIMC** | Pengendali proporsional-integral / aturan menyetelnya dari K, τ, dan θ. |
| **BOM / WBS** | Daftar komponen / rincian pekerjaan. | **P&ID** | Gambar perpipaan dan instrumentasi. |
| **Bumpless** | Pindah mode tanpa lonjakan perintah. | **Rail-to-rail** | Op-amp yang jangkauannya mencapai tegangan catu. |
| **c = Hy** | Gabungan pengukuran yang dijaga SOC. H berisi bobotnya. | **Rasio FF-1/2/3** | Kendali aliran penambah refrigeran, yang menentukan komposisinya. |
| **CRC** | Kode pemeriksa untuk mendeteksi frame rusak. | **RTO** | Real-time optimization: optimasi yang diulang selama operasi. |
| **CV / MV** | Besaran yang dijaga / besaran yang digerakkan pengendali. | **Selektor** | Blok min atau maks yang memilih perintah paling aman. |
| **DCS / PLC** | Sistem kendali terdistribusi kilang / pengendali terprogram industri. | **Settling time** | Waktu sampai respons masuk pita 2% dan tetap di sana. |
| **DFMEA** | Analisis cara desain bisa gagal: penyebab, akibat, tingkat bahaya, dan tindakannya. | **SOC** | Self-optimizing control. Bukan state of charge. |
| **FreeRTOS** | Sistem operasi real-time untuk board kecil seperti ESP32. | **Steady state** | Keadaan saat nilainya sudah tidak berubah. |
| **Gain / offset** | Kemiringan skala / pergeseran titik nol. | **Superheat** | Suhu gas dikurangi titik embunnya pada tekanan yang sama. |
| **Hash** | Ringkasan digital isi file, untuk mendeteksi perubahan. | **τ / θ / τ_c** | Konstanta waktu / waktu tunda / konstanta waktu yang diminta untuk loop tertutup, dalam detik. |
| **HIL / SIL** | Uji dengan pengendali fisik / dengan pengendali berupa program. Kilangnya sama-sama model. | **TRL 4** | Tingkat kesiapan teknologi: sudah diuji di lab. Ini sasaran proyek. |
| **INL / DNL** | Ketidaklurusan seluruh kurva konverter / ketidakseragaman lebar antar-kodenya. | **UART** | Jalur serial digital dua arah antarboard. |
| **Jalur kritis** | Rangkaian pekerjaan yang menentukan tanggal selesai. | **v10** | Versi ke-10 model kilang milik tim. |
| **Jitter** | Variasi periode scan terhadap nilai nominalnya. | **Watchdog** | Penghitung waktu yang bertindak kalau program macet. |
| Tambahan | | | |
| **Anti-aliasing** | Menyaring sinyal cepat supaya tidak terbaca sebagai sinyal lambat palsu. | **Bandwidth** | Kecepatan perubahan tertinggi yang masih bisa diikuti loop atau rangkaian. |
| **CR** | Consistency ratio, pemeriksa apakah perbandingan AHP saling cocok. | **Δt** | Selang antara dua hitungan model, 50 ms. |
| **Emulator** | Kilang tiruan dinamik di Jetson. Emulator ESP32 adalah hal lain, yaitu program peniru board. | **Full scale (FS)** | Nilai terbesar satu saluran; %FS berarti persen dari rentang penuhnya. |
| **Latensi** | Waktu dari datangnya data sampai perintah keluar. | **Make-up** | Bahan penambah untuk campuran refrigeran. |
| **MPC** | Model predictive control: meramalkan beberapa saat ke depan, lalu memilih perintah terbaik di setiap putaran. | **Op-amp / buffer** | Penguat; sebagai buffer, ia meneruskan tegangan yang sama dengan tenaga lebih besar. |
| **PCB / perfboard** | Papan rangkaian cetak / PCB berlubang untuk rangkaian percobaan. | **PoC** | Proof of Concept, uji kecil untuk bagian paling berisiko. |
| **Pull-up** | Resistor yang menarik kabel lepas ke tegangan catu. | **RC** | Resistor dan kapasitor, di sini sebagai filter peredam noise. |
| **Real-time** | Selesai sebelum tenggatnya, setiap kali. Bukan sekadar cepat. | **Rig** | Perangkat uji di lab. |
| **Robust** | Tetap bekerja baik walaupun modelnya sedikit meleset. | **SMR** | Single mixed refrigerant, pencairan gas dengan satu siklus refrigeran campuran. |
| **Twisted pair** | Dua kabel yang dipilin untuk mengurangi gangguan. | **V-model** | Diagram yang memasangkan tahap desain dengan tahap ujinya. |
| **EL4091, W1** | Kuliah TA semester depan; W1 adalah minggu pertamanya. | **UA** | Kemampuan penukar panas memindahkan panas. |

### Daftar periksa sebelum 4 Januari

Jawab dengan suara, tanpa membuka modul. Kalau ada yang macet, kembali ke subbab di dalam kurung.

- [ ] Jelaskan pencairan gas kepada teman yang bukan anak teknik (1.1–1.2)
- [ ] Apa itu komposisi, dan kenapa sulit diubah? (1.3)
- [ ] Kenapa masalahnya di kilang tetapi produknya alat uji? (1.5)
- [ ] Dari mana angka 16, 12, dan 4? (2.2)
- [ ] Ulangi contoh c = 14, lalu bedakan R1 dan R2 (2.3)
- [ ] Bedakan 0,65; 147,9; 281,4; dan 417,2 (2.4)
- [ ] Gambar lapisan kendali dengan periodenya (2.7)
- [ ] Ikuti suhu LNG satu putaran penuh (2.8)

<!-- -->

- [ ] Bedakan 11,1 ms dan 133 ms (2.9)
- [ ] Bedakan v10, emulator, SIL, HIL, dan pilot plant (2.10)
- [ ] Kenapa model yang tidak sempurna tetap berguna, dan kapan tidak? (2.11)
- [ ] Jelaskan satu spesifikasi dari tiap kelompok (4.2)
- [ ] Hitung skor A3 dan satu skor SOC (3.2, 5.1)
- [ ] Hitung 3,24 mV menjadi 0,11%, lalu jelaskan 4,94 (5.5)
- [ ] Kenapa kabel analog putus perlu 1,8 s? (8.4)
- [ ] Sebut lima hal yang belum ditetapkan (8.5)

## 12 Sumber untuk memeriksa modul ini

Detail Bab ini tidak perlu dihafal. Gunanya supaya setiap klaim utama bisa diperiksa. Inti tiap sumber sudah dijelaskan di argumen yang memakainya, jadi bab ini bukan syarat untuk memahami modul. Kutipannya sengaja pendek dan dibiarkan dalam bahasa aslinya.

### 12.1 Literatur yang dibuka untuk modul ini

Yang dibaca adalah halaman yang tertulis di sini, bukan seluruh buku. Halaman memakai nomor cetak, kecuali yang ditandai PDF. Kolom terakhir menunjukkan nomor argumen di subbab 8.2.

| Kalau kamu mengutip | Arti untuk proyek kita | Yang tidak dibuktikan sumber itu |
|---|---|---|
| L1 Dieter | Cara kita memilih, menguji sensitivitas, dan memakai prototipe punya dasar di buku desain. | Bahwa skor A3 atau SOC kita benar |
| L4 Verheyleweghen | SOC pernah bekerja baik untuk kilang LNG bertingkat, di simulasi. | Hasil yang sama untuk refrigeran campuran atau perangkat fisik |
| L5 Jensen | Komposisi memang tidak diubah selama operasi di studi MFC itu. | Bahwa Hammerfest saat ini juga begitu |
| L6 Dirza | RTO jarang dipakai antara lain karena biaya modelnya. | Bahwa RTO selalu lebih buruk |
| L8 SIMC | Tambahan tunda 50 ms dan pilihan τ_c = θ punya rujukan. | Bahwa loop kita stabil di perangkat fisik |

| Kode | Sumber | Yang tertulis di sana | Dipakai di |
|---|---|---|---|
| L1 | Dieter & Schmidt, *Engineering Design*, ed. 4, 2009 | h.13: desain "moving back and forth between partial solutions and problem definition". h.283: AHP "the least arbitrary" di antara cara menentukan bobot. h.292: asumsi penilai bisa diganti untuk "test the sensitivity of the selection". h.371: prototipe proof of concept menunjukkan fungsi, tidak perlu mirip produk akhir. h.372: simulasi lebih murah dan cepat, tetapi model fisik jangan sepenuhnya diganti pada tahap konsep awal. h.412: kalau perilaku "too complex to model analytically", uji prototipe fisiknya. h.891: titik impas dipakai "when there is particular uncertainty about one of the factors". | Argumen 2, 4, 6; subbab 3.6 |
| L2 | Ford & Coulston, *Design for Electrical and Computer Engineers*, 2024 | h.33: spesifikasi harus abstrak, bisa diverifikasi, tidak ambigu, dan bisa ditelusuri. h.34: harus realistis, dan targetnya boleh diperkirakan dari model. h.122: *stub*, pengganti bagian sistem yang belum ada atau berisiko rusak kalau dipakai menguji. | QA B200; konsep kilang yang diwakili |
| L3 | Skogestad, *J. Process Control* 10, 2000, 487–507 | h.488: optimasi dinamik penuh secara online "is unrealistic", jadi dicari cara yang lebih sederhana dengan kerugian yang masih diterima. h.493: menjaga variabel yang tepat mengurangi kebutuhan optimasi ulang dan informasi model. h.496: implementation error "is caused by measurement error (noise) and poor control". | Argumen 3; slide 2 |
| L4 | Verheyleweghen & Jäschke, SOC untuk kilang LNG, naskah pracetak Feb. 2018 (terbit 2019, B100 \[10\]) | PDF h.20: "we assumed that the magnitude of the noise is 1 °C". PDF h.22, 24: kerugian rata-rata 1.710,4 kW (kendali suhu biasa), 781,3 kW (dua pengukuran), 3,438 kW (delapan pengukuran). Abstrak: "no need for a supervisory real-time optimization layer" untuk gangguan yang ditinjau. Semuanya simulasi, dan refrigerannya murni. | Argumen 2, 3 |
| L5 | Jensen & Skogestad, ESCAPE-16, 2006, 1569–1574 (B100 \[6\]) | h.1571: 26 variabel, 12 batas aktif, 13 derajat kebebasan, dan "we will not consider manipulating refrigerant composition in operation". h.1574: empat derajat kebebasan yang tersisa penting untuk dipakai secara optimal; membandingkan variabel yang dijaga adalah "future work". | Argumen 3, 5 |
| L6 | Dirza & Skogestad, *J. Process Control* 138, 2024 (B100 \[24\]) | h.1: "RTO is less used in practice than one might expect", terutama karena biaya membuat dan memperbarui model. PLC "currently unsuitable for solving nonlinear optimization online". | Argumen 3 |
| L7 | Zhang dkk., tinjauan proses pencairan gas alam, 2019 | PDF h.10: perbaikan sistem kendali "appears only in the SMR process", dan studinya menunjuk perlunya simulasi dinamik. Berlaku untuk makalah yang ditinjau, sampai 2019. | Argumen 5 |
| L8 | Skogestad, aturan SIMC, *J. Process Control* 13, 2003 (B300 \[10\]) | h.293: periode sampling h menambah tunda efektif "approximately h/2". h.296: pilihan τ_c = θ untuk respons cepat yang tetap robust. | Argumen 7; B300 h.10 |
| L9 | Lienig & Brümmer, *Fundamentals of Electronic Systems Design*, 2017 (B300 \[16\]) | h.120: patokan 100 dan 200 W/m² pada selisih 20 K untuk enclosure tertutup; 30–60 W/dm³ untuk enclosure terbuka. h.151: ground sebaiknya bertemu di satu titik. h.155: kabel twisted pair mengurangi gangguan magnetik. | Subbab 8.4; bab 5 |
| L10 | Dirza dkk., *Control Engineering Practice* 126, 2022, 105253 (B100 \[25\]) | Optimasi berbasis umpan balik diuji di rig lab. Subbab 3.1: rignya "uses water and air as working fluids instead of oil and gas". Subbab 3.3: pengendalinya disetel dengan SIMC. **Dibaca lewat ringkasan halaman web, bukan PDF-nya langsung.** | Argumen 1 |
| L11 | Jensen, disertasi NTNU, 2008 | h.3: struktur SOC untuk MFC "still remains to find". h.144: komposisi biasanya konstan dan "may be changed on a larger timescale by utilizing the make-up system". | 9.2, soal komposisi |
| L12 | Skogestad & Postlethwaite, *Multivariable Feedback Control*, ed. 2 | h.183: waktu tunda θ membatasi bandwidth, kira-kira ω_c \< 1/θ. h.393: kerugian berasal dari gangguan dan dari implementation error. | Pendukung L3 dan L8 |
| L13 | Rian dkk., ECOS 2006, h.4; laporan dampak Barentshavet sørøst, PDF h.31 | Air pendingin Hammerfest diambil dari sekitar 80 m. Pada 50–100 m suhunya "typical and close to constant" 4 °C. | Argumen 5 |
| L14 | Fakir, Brunini & Godoy (Emerson dan UNESP), *Hardware in the Loop Simulation for Industrial Process Control*, 2014 | Subbab 1: "a physical controller is connected to a virtual plant executed on a real-time simulator". Contohnya proses tangki yang disimulasikan dan dikendalikan DCS sungguhan. **Dibaca lewat ringkasan halaman web.** Tidak dirujuk di dokumen kita. | Argumen 1 |

**Dirujuk di dokumen kita, tetapi tidak dibuka untuk modul ini:** Åström & Murray bab 11; Krishnamoorthy 2019 dan 2022; Darby 2011; Xu 2013 dan 2014; Nemov 2018; Zhou 2024; Jäschke dkk. 2017; standar IEC 61140 dan IEC 60529. Jangan menyebut isinya lebih jauh daripada yang tertulis di B100, B200, atau B300.

### 12.2 Yang ditemukan saat dokumen dibandingkan dengan literatur

| Tertulis di dokumen kita | Kata literatur | Cara menyampaikannya |
|---|---|---|
| "Struktur kendali SOC selama ini hanya dirancang dan dinilai di simulasi ideal" (s2) | L4 memasukkan noise dan simulasi dinamik. L10 menguji optimasi berbasis umpan balik di rig fisik. | Persempit: "Untuk kilang LNG, studi yang kami rujuk menilainya di simulasi, dengan noise yang diasumsikan." Jangan bilang belum pernah ada yang menguji di alat fisik. |
| Air laut 4–10 °C (B100 h.9) | Itu suhu permukaan. Air pendinginnya dari sekitar 80 m dan lebih stabil (L13). | Lihat argumen 5. |
| Komposisi tetap selama operasi (B100 h.10) | Cocok dengan L5. L11 menambahkan bahwa komposisi bisa diubah perlahan lewat pengisian. | Mendukung tiga kendali rasio kita: komposisi diatur pelan lewat aliran pengisi. |
| Sampling menambah tunda 50 ms, dan τ_c = θ (B300 h.10) | Cocok dengan L8. | Boleh dikutip langsung. |
| AHP dan analisis sensitivitas (B100 h.18, B300 h.7) | Cocok dengan L1. Contoh AHP di Dieter juga menguji konsistensinya. | Boleh dikutip langsung. |
| MPC tidak dibahas di B100, B200, dan B300 | L4 menyebut MPC ekonomi sebagai cara optimasi online. | Celah yang mungkin ditanyakan; jawabannya di argumen 3. |

### 12.3 Klaim utama dari dokumen kita

| Klaim | Jenis | Letak |
|---|---|---|
| Pengaruh perangkat "diukur sebagai selisih dua uji pada model yang sama", untuk perubahan kecil | metode uji, belum dijalankan | B200 h.7; h.13 baris S37 |
| Skor SOC 0,403; RTO 0,353; penjadwalan 0,243; titik balik 0,4885 | penilaian tim | B100 h.18 |
| Skor A3 4,20; A5 3,60; A2 3,24; tetap teratas pada ±20%; seri 4,00 tanpa K1 | penilaian tim | B300 h.7 |
| Prototipe hardware-in-the-loop sudah disebut sebagai produk minimum | keputusan | B100 h.5, h.15 |
| Error 3,24 mV (0,11%); latensi 11,1 ms; daya 26,0 W; kenaikan suhu 18 K | perhitungan desain | B300 h.13 |
| Kabel analog putus terdeteksi setelah ≈ 1,8 s | perhitungan modul ini | subbab 8.4; komponennya di B300 h.17 |
| Kerugian 0,65; 281,4; dan 417,2 USD/jam | simulasi v10 | B200 h.14; s23, s42 |
| Loop T_LNG tertutup, BACKUP, dan FAULT berjalan di demo | perangkat lunak di laptop | Panduan Demo PoC |
| Hasil ukur di perangkat keras | **belum ada** | — |
| Validasi pada data operasi Hammerfest | **belum ada** | B100 h.11; s55 |

### Sumber lain di luar dokumen kita

Rentang masukan op-amp: datasheet LMV358 dari Texas Instruments (ti.com/lit/gpn/lmv358) dan datasheet MCP6001/2/4 dari Microchip (ece-classes.usc.edu/ee459/library/datasheets/MCP6004.pdf), dibaca 24 Desember 2026. Tabel LMV358 dibaca lewat ekstraksi teks, jadi lihat sendiri tabel di PDF-nya sebelum mengutipnya. Susunan acara: tangkapan layar pengumuman resmi yang kamu kirim 24 Desember. Urutan demo: Panduan Demo PoC. Selebihnya dari B100 revisi 002, B200 revisi 003, B300 revisi 002, deck SemproFinal, Pedoman (Oktober 2026), dan repositori proyek.
