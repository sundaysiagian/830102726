# Naskah presentasi seminar, 4 Januari 2027

Isi teks dari `Panduan-presentasi-D-Day.pdf`: apa yang diucapkan di tiap slide, urutan menunjuk, dan bahan tanya jawab. Nomor slide sama dengan `slides.md` dan deck 118 slide. Dibawakan sendirian oleh Bennaya, dalam Bahasa Indonesia.

- Baris bertanda `>` adalah kalimat yang diucapkan. Kodenya, misalnya **4.2**, berarti slide 4 titik tunjuk kedua. Angka itu sama dengan angka merah di PDF.
- "Tunjuk" hanya petunjuk bagi pembicara, tidak diucapkan.
- Total sekitar 26:15 dari jatah 30 menit, 2799 kata yang diucapkan, dihitung pada 125 kata per menit ditambah jeda menunjuk.

## Slide 1. Sampul

Judul di layar: LNG Control  
Waktu: 0:30 (menit 0:00–0:30), 56 kata

**Yang harus tertangkap:** Salam, nama tim, dan apa yang dibuat, dalam setengah menit.

**1.1** (tunjuk: Nama tim)

> Selamat pagi, Pak Rahmat dan Pak Hilton. Perkenalkan, saya Bennaya, dan rekan satu tim saya Gregorius Yoga.

**1.2** (tunjuk: Judul)

> TA kami berjudul LNG Control. Kami merancang alat uji untuk sistem kendali kilang LNG Hammerfest di Norwegia. Saya akan menjelaskan masalah di B100, spesifikasi di B200, dan desain di B300.

**1.akhir** (penghubung ke slide 2)

> Saya mulai dari kilang yang kami pelajari.

Untuk tanya jawab, tidak ada di slide:

- Nama pembimbing dan kode mata kuliah tidak perlu dibacakan.

## Slide 2. Kilang Hammerfest LNG

Judul di layar: Latar Belakang (B100): kilang Hammerfest LNG  
Waktu: 1:20 (menit 0:30–1:50), 145 kata

**Yang harus tertangkap:** Penguji harus tahu kilang mana yang dibahas, seberapa besar, dan bahwa hasil TA tidak dipakai langsung di sana.

**2.1** (tunjuk: Foto udara)

> Kilang yang menjadi objek studi kami adalah Hammerfest LNG, di pulau Melkøya, Norwegia Utara. Ini fotonya saat masih dibangun.

**2.2** (tunjuk: Logo Equinor)

> Kilang ini dioperasikan oleh Equinor, perusahaan energi Norwegia yang 67 persen sahamnya dimiliki negara.

**2.3** (tunjuk: Empat kotak angka teratas)

> Kilang ini beroperasi sejak 2007, dengan kapasitas 4,3 juta ton LNG per tahun. Hasilnya sekitar 5 persen dari ekspor gas Norwegia, cukup untuk memasok 6,5 juta rumah tangga.

**2.4** (tunjuk: Kotak suhu)

> Gas alam didinginkan sampai minus 163 derajat Celsius supaya bisa dikirim dalam bentuk cair dengan kapal.

**2.5** (tunjuk: Kotak TRL 4, lalu TRL 7)

> Untuk tingkat kesiapan teknologi, atau TRL, sasaran TA kami adalah TRL 4, yaitu diuji di lab. Menurut user kami, acuan di Equinor adalah TRL 7, yaitu sudah terbukti di lapangan.

**2.6** (tunjuk: Kotak merah)

> Dengan sasaran TRL 4, hasil TA ini tidak ditujukan untuk digunakan langsung di kilang.

**2.akhir** (penghubung ke slide 3)

> Kebutuhan TA ini kami peroleh dari user yang berpengalaman di bidang kendali proses.

Bila waktu mepet, lewati 2.3.

Untuk tanya jawab, tidak ada di slide:

- Asal acuan TRL 7: bimbingan 25 Sep. 2026. User menjelaskan bahwa Equinor memakai 7 tingkat TRL, dan pernyataan memecahkan masalah Equinor baru dapat dinilai untuk diterbitkan bila hasilnya mencapai TRL 7. Jangan menyebutnya syarat tertulis Equinor, karena dokumen publiknya tidak ditemukan.
- Dua skala TRL (Lampiran AQ): skala API 17 di industri migas berhenti di 7, sedangkan skala umum sampai 9. TRL 4 di B200 berarti diuji di lab, yaitu arti pada skala umum. Pada skala API 17, alat uji lab setara tingkat 2.
- Angka 5%, 6,5 juta rumah tangga, dan 143 km berasal dari halaman Snøhvit milik Equinor. Kapasitas 4,3 juta ton berasal dari brosur Linde.
- Nama Equinor dipakai sejak 2018, sebelumnya Statoil. Logo hanya menunjukkan operator kilang, bukan dukungan Equinor pada TA ini.

## Slide 3. Profil user

Judul di layar: Latar Belakang (B100): profil pengguna  
Waktu: 0:55 (menit 1:50–2:45), 90 kata

**Yang harus tertangkap:** Permintaan dan penilaian user berasal dari ahli kendali proses yang juga berpengalaman di industri.

**3.1** (tunjuk: Foto dan nama)

> User hasil TA kami adalah Pak Risvan Dirza. Beliau bekerja di Equinor dan juga menjadi pembimbing industri kami.

**3.2** (tunjuk: Baris pertama)

> Beliau alumni Teknik Elektro ITB, dengan konsentrasi kendali.

**3.3** (tunjuk: Kotak tengah)

> Sebelum program doktor, beliau bekerja sekitar 7 tahun di bidang operasi dan proyek migas.

**3.4** (tunjuk: Baris terakhir, lalu kotak merah)

> Beliau mendapat gelar doktor dari NTNU di Norwegia. Disertasinya membahas kendali agar operasi migas tetap optimal.

**3.5** (tunjuk: Kotak kanan)

> Pembimbing doktornya, Profesor Skogestad, adalah penulis metode kendali yang menjadi dasar TA kami. Jadi, masukan Pak Risvan didasarkan pada keahlian kendali proses dan pengalaman di industri.

**3.akhir** (penghubung ke slide 4)

> Dari latar belakang ini, kami merumuskan masalah berikut.

Bila waktu mepet, lewati 3.3.

Untuk tanya jawab, tidak ada di slide:

- Sebut beliau “Pak Risvan” atau “Dr. Risvan”. Sumber publik mencantumkan gelar Ph.D., dan tidak ada yang mencantumkan jabatan profesor. Yang profesor adalah Sigurd Skogestad.
- Riwayat berasal dari CV di situs pribadinya, disertasi NTNU Juni 2024, dan daftar lulusan doktor Skogestad yang mencantumkan Equinor sebagai tempat kerjanya.
- Apakah satu orang cukup sebagai user? Beliau mewakili peneliti dan perancang sistem kendali di industri. Validasi dengan user dijadwalkan lagi pada B500 (WBS 4.3).
- Apakah beliau menyetujui semua spesifikasi? Tidak dapat dikatakan demikian. Tanggapan 20 Des. 2026 mendukung alat uji dan rencananya, bukan persetujuan per angka (slide 13).
- Metode kendali yang dimaksud adalah self-optimizing control. Penjelasannya baru dimulai di slide 7.

## Slide 4. Rumusan masalah

Judul di layar: Formulasi Masalah (B100): rumusan masalah  
Waktu: 1:15 (menit 2:45–4:00), 135 kata

**Yang harus tertangkap:** Penguji harus bisa mengulang rumusan masalah dan dua sebabnya. Jangan menyebut SOC atau angka kerugian di sini.

**4.1** (tunjuk: Kotak biru tua, bacakan utuh dengan tempo pelan)

> Rumusan masalah kami ada di sini. Seberapa dekat operasi pendingin kilang LNG dengan titik termurahnya, atau optimum, bila kondisi kilang berubah dan pengendalinya tidak sempurna?

**4.2** (tunjuk: Sebab 1)

> Operasi bisa menjauh dari optimum karena dua sebab. Pertama, kondisi kilang terus berubah, misalnya gas umpan, suhu air laut, atau batas daya. Titik optimum ikut bergeser.

**4.3** (tunjuk: Sebab 2, kotak merah)

> Kedua, pengendalinya tidak sempurna, misalnya error alat ukur, perintah yang terlambat, atau kegagalan sensor.

**4.4** (tunjuk: Tiga kotak data, dari kiri ke kanan)

> Kenapa penting secara ekonomi? Karena konsumsi energinya besar. Daya motor pendinginnya 162 megawatt. Setiap ton LNG butuh 243 kilowatt-jam. Pada kapasitas penuh, jumlahnya sekitar satu terawatt-jam per tahun.

**4.5** (tunjuk: Baris Mengapa pada 5W1H)

> Pengaruh pengendali yang tidak sempurna masih diperkirakan lewat simulasi, belum diukur pada perangkat fisik.

**4.akhir** (penghubung ke slide 5)

> Kondisi kilang terus berubah, dan pengendalinya tidak sempurna. Dari dua sebab ini, kami menentukan kebutuhan dan tujuan TA kami.

Untuk tanya jawab, tidak ada di slide:

- Pernyataan utuh di B100 halaman 10 adalah “Ketika kondisi gas umpan, suhu air laut, dan batas daya listrik berubah, operasi pendingin MFC di Hammerfest LNG menjauh dari optimum.” Rumusan di slide ini memuat hal yang sama, lalu memisahkan penyebabnya menjadi dua.
- Pembagian dua sebab mengikuti Skogestad (2000), hlm. 495–496, yaitu setpoint error dan implementation error (Lampiran R).
- 162 MW = 65 + 32 + 65 MW, daya motor siklus PR, LR, dan SR. Angka 1 TWh = 243 kWh × 4,3 juta ton, pada kapasitas penuh.
- Terukur dengan apa? Dengan economic loss, yaitu selisih biaya terhadap biaya terendah pada kondisi yang sama.
- Bila ditanya besarnya dalam uang, jawab singkat bahwa hasil simulasinya ada di slide 25. Contoh besar noise dan peran komposisi ada di Lampiran U dan S, setelah SOC dijelaskan.

## Slide 5. Kebutuhan user dan tujuan

Judul di layar: Formulasi Masalah (B100): kebutuhan pengguna dan tujuan  
Waktu: 1:05 (menit 4:00–5:05), 120 kata

**Yang harus tertangkap:** Ada lima kebutuhan, dan dua di antaranya syarat gugur.

**5.1** (tunjuk: N1 Kinerja ekonomi)

> Dari lima kebutuhan ini, bobot terbesar ada pada kinerja ekonomi, yaitu menjaga biaya operasi tetap dekat biaya terendah.

**5.2** (tunjuk: Dua baris merah)

> Dua berikutnya adalah syarat gugur: batas proses tidak boleh dilanggar dan perintah harus keluar sebelum tenggat. Kalau salah satunya gagal, kinerja ekonomi yang baik tidak cukup.

**5.3** (tunjuk: Tabel stakeholder)

> User alat ini adalah peneliti kendali, yang diwakili pembimbing industri kami. Operator kilang bukan user, karena alat ini tidak untuk keputusan operasi.

**5.4** (tunjuk: Kutipan pengguna)

> Masukan dari user kami, kelebihan mixed fluid cascade, atau MFC, ada pada fleksibilitas komposisi refrigerannya. Pendekatan terbaik adalah yang loss-nya paling kecil.

**5.5** (tunjuk: Kotak Tujuan)

> Tujuan B100 adalah merancang dan membangun prototipe pengatur setpoint yang menjaga economic loss tetap kecil, memenuhi batas proses, dan diuji pada perangkat kendali fisik.

**5.akhir** (penghubung ke slide 6)

> Untuk mencapai tujuan ini, ada beberapa konstrain.

Bila waktu mepet, lewati 5.4.

Untuk tanya jawab, tidak ada di slide:

- Bobot dari analytic hierarchy process (AHP), consistency ratio sekitar 0,002. Matriks dan pohon kebutuhannya di Lampiran B.
- Pembagian kerja: Bennaya untuk sistem kendali, perangkat keras, dan perangkat lunak board pengendali; Yoga untuk model proses, model kilang di board, dan skenario.
- Pengelola alat setelah TA: laboratorium pembimbing (usulan). Pendana: tim dan Prodi, anggaran tunai ≤ Rp1,5 juta.
- Operator Hammerfest tidak dapat diakses langsung, sehingga kebutuhan industrinya didukung literatur dan dinilai pembimbing sebagai ahli (B100 hlm. 12).

## Slide 6. Analisis konstrain

Judul di layar: Analisis Konstrain (B100): konstrain yang relevan  
Waktu: 0:45 (menit 5:05–5:50), 74 kata

**Yang harus tertangkap:** Pilih empat baris saja, lalu sebutkan akibatnya bagi desain.

**6.1** (tunjuk: Tim dan waktu, lalu Anggaran)

> Tim kami dua orang, dengan waktu 32 minggu dan anggaran tunai maksimal 1,5 juta rupiah. Kami memilih modul siap pakai dari toko lokal.

**6.2** (tunjuk: Data kilang)

> Data operasi kilang tidak tersedia, sehingga model kami susun dari literatur dan data publik.

**6.3** (tunjuk: Aturan TA)

> Pedoman TA mewajibkan perancangan perangkat keras. Artinya, simulasi di komputer saja tidak cukup.

**6.4** (tunjuk: Keselamatan, lalu Lingkup kendali)

> Untuk keselamatan, kami menggunakan tegangan rendah, dan proteksi kilang tetap terpisah.

**6.akhir** (penghubung ke slide 7)

> Dengan kebutuhan dan konstrain ini, kami membandingkan tiga solusi.

Bila waktu mepet, lewati 6.4.

Untuk tanya jawab, tidak ada di slide:

- Waktu: 2 orang × minimal 15 jam per minggu × 32 minggu, sekitar 960 jam.
- Mengapa boleh tanpa data kilang? Yang dibandingkan adalah dua uji pada model yang sama, untuk perubahan kecil di sekitar titik operasinya.
- HSE: tegangan paling tinggi 20 V DC (S34), kenaikan suhu di dalam enclosure paling besar 15 K, acuan IEC 61140 dan IP20 menurut IEC 60529.
- Manufaktur: modul dipasang di soket, dua PCB dua lapis dari pabrik, tanpa penyolderan manual SMD fine-pitch.
- Lingkungan: board dipakai ulang dan alat tidak memakai baterai. Proyek tidak mengklaim penurunan emisi (B100 hlm. 13).

## Slide 7. Alternatif solusi

Judul di layar: Alternatif Solusi (B100): justifikasi solusi terpilih  
Waktu: 1:05 (menit 5:50–6:55), 117 kata

**Yang harus tertangkap:** Di sinilah SOC pertama kali muncul, sebagai hasil perbandingan.

**7.1** (tunjuk: Batang pertama)

> Pilihan pertama adalah penjadwalan setpoint. Tabelnya disusun sebelum operasi. Perhitungannya ringan, tetapi kinerja di luar kondisi pada tabel tidak terjamin.

**7.2** (tunjuk: Batang ketiga)

> Pilihan ketiga adalah feedback real-time optimization, atau RTO. Metode ini paling dekat mengikuti optimum, tetapi perhitungannya lebih berat saat operasi.

**7.3** (tunjuk: Batang hijau)

> Pilihan kedua adalah self-optimizing control, atau SOC. Gabungan beberapa pengukuran dijaga di setpoint, supaya operasi tetap dekat optimum tanpa optimasi berulang. Skornya tertinggi, 0,403.

**7.4** (tunjuk: Baris C1, lalu C2)

> Untuk economic loss, RTO lebih unggul. Untuk kebutuhan data dan perhitungan, SOC jauh lebih unggul.

**7.5** (tunjuk: Kotak kanan)

> SOC kami pilih karena paling seimbang. Perhitungan beratnya selesai sebelum operasi. Selisih skornya memang tipis, hanya 0,050.

**7.akhir** (penghubung ke slide 8)

> Masih ada satu hal yang belum diuji secara fisik di B100.

Untuk tanya jawab, tidak ada di slide:

- Kapan pilihannya berubah? RTO menang bila bobot economic loss di atas 0,4885, atau bobot penanganan batas di atas 0,2553, dengan rasio bobot lain tetap.
- Skor AHP adalah pertimbangan konsep tim, bukan hasil pengukuran (B100 hlm. 18).
- Beda feedback RTO dan RTO konvensional: RTO konvensional menunggu steady state, sedangkan feedback RTO memperkirakan gradien biaya selama operasi (Lampiran Z).
- B100 halaman 19 menyebut Jetson Orin Nano dan ESP32 sebagai implementasi awal, dan komponen finalnya diputuskan di B300. Karena itu, keduanya dibahas di slide 18.

## Slide 8. Keterkaitan B100 ke B200

Judul di layar: Keterkaitan B100 ke B200: mengapa alat uji diperlukan  
Waktu: 0:50 (menit 6:55–7:45), 87 kata

**Yang harus tertangkap:** Jembatan paling penting: di B100 SOC dipilih, di B200 dan B300 SOC diuji.

**8.1** (tunjuk: Sebab 1)

> Seperti dijelaskan sebelumnya, kondisi kilang terus berubah. Di B100, sebab pertama ini dijawab dengan SOC.

**8.2** (tunjuk: Kotak merah, Sebab 2)

> Kedua, pengendali yang tidak sempurna. Di B100, SOC belum diuji pada perangkat kendali fisik.

**8.3** (tunjuk: Kotak alat uji)

> B200 dan B300 merancang test bench berskala lab untuk mengukur pengaruh sebab kedua pada kinerja SOC.

**8.4** (tunjuk: Baris Produk)

> Disebut hardware-in-the-loop, atau HIL, karena pengendalinya fisik, sedangkan prosesnya virtual, yaitu model kilang.

**8.5** (tunjuk: Baris merah, Peran SOC)

> Di B100, SOC adalah metode yang dipilih. Di B200 dan B300, SOC adalah sistem yang diuji.

**8.akhir** (penghubung ke slide 9)

> Berikut bentuk produk dan cara penggunaannya.

Untuk tanya jawab, tidak ada di slide:

- Apakah topiknya berubah? Tidak. Tujuan B100 sudah memuat uji pada “model proses virtual yang terhubung ke perangkat kendali fisik” (hlm. 14), dan susunan HIL disebut di halaman 15. Kebutuhan N1–N5 tetap sama.
- Pembagian dua sebab mengikuti Skogestad (2000), hlm. 495–496, yaitu setpoint error dan implementation error (Lampiran R).
- Komposisi tetap ikut, lewat perintah rasio FF-1 sampai FF-3 ke model kilang (Lampiran T).
- Contoh alat uji HIL di penelitian lain ada di Lampiran AG, dan syarat bentuk alat ada di Lampiran P.

## Slide 9. Produk TA dan cara pakainya

Judul di layar: Spesifikasi Produk (B200): produk TA dan cara pakainya  
Waktu: 0:45 (menit 7:45–8:30), 79 kata

**Yang harus tertangkap:** Pisahkan riset dari produk, supaya penguji menilai alatnya, bukan modelnya.

**9.1** (tunjuk: Kotak kiri)

> Ada dua bagian. Bagian riset mencakup pemodelan kilang dan perancangan struktur SOC lewat simulasi.

**9.2** (tunjuk: Kotak merah)

> Produk TA kami adalah alat uji. Ada model kilang di satu board, rantai sinyal fisik, panel gangguan, dan board pengendali.

**9.3** (tunjuk: Panah ke kanan, lalu panah balik)

> Dari riset kami memasukkan file konfigurasi dan parameter model. Dari alat uji kami mendapat log dan indeks kinerja struktur kendali.

**9.4** (tunjuk: Lima kotak bawah)

> Cara penggunaannya lima tahap: pasang, muat konfigurasi, pilih skenario, jalankan uji sambil memberi gangguan, lalu unduh hasilnya.

**9.akhir** (penghubung ke slide 10)

> Sistem kendali seperti apa yang akan kami uji?

Bila waktu mepet, lewati 9.3.

Untuk tanya jawab, tidak ada di slide:

- File konfigurasi maksimal 4 kB, berisi matriks H, setpoint cs, daerah operasi, batas, setelan PI, dan rasio.
- Pasang alat ≤ 15 menit (S28), muat konfigurasi ≤ 5 menit (S22).
- Kondisi khusus: permintaan gas 110% membuat pengendali menurunkan laju gas (S42), dan simulasi kabel putus tercatat di log.
- Model proses memakai persamaan keadaan Peng-Robinson dan sudah diperiksa dengan tujuh cara di Lampiran AC. Data operasi kilang tidak tersedia.

## Slide 10. Sistem kendali yang diuji

Judul di layar: Spesifikasi Produk (B200): sistem kendali yang diuji  
Waktu: 1:05 (menit 8:30–9:35), 119 kata

**Yang harus tertangkap:** 17 pengukuran digabung menjadi 4 variabel, dan 12 perintah terbagi menjadi 5, 3, dan 4.

**10.1** (tunjuk: Dua kotak pertama)

> Sistem kendali ini membaca 17 pengukuran: suhu, tekanan, dan laju alir. Matriks H menggabungkannya menjadi empat variabel yang disebut c.

**10.2** (tunjuk: Angka 5, 3, lalu 4)

> Dari dua belas perintah, lima menjaga suhu: satu untuk suhu LNG dan empat untuk superheat. Superheat adalah selisih suhu gas di atas titik jenuh, yang dijaga supaya cairan tidak masuk kompresor. Tiga perintah menjaga batas yang selalu aktif, dan empat lainnya mendekatkan operasi ke optimum.

**10.3** (tunjuk: Grafik: titik 6, lalu geser ke titik 17)

> Kenapa 17 pengukuran? Dari grafik ini, enam pengukuran sudah memberi sebagian besar manfaatnya. Tetapi enam pengukuran terbaik bergantung pada besar noise, sedangkan noise di kilang belum kami ketahui. Maka, kami memakai semuanya, dengan bobot yang diatur matriks H. Jadi, 17 bukan jumlah minimum.

**10.akhir** (penghubung ke slide 11)

> Berikutnya, kebutuhan alat untuk menguji sistem kendali ini.

Untuk tanya jawab, tidak ada di slide:

- Rincian 17 pengukuran: 3 suhu gas, 7 tekanan, 4 laju alir, dan 3 suhu kompresor.
- Tiga batas yang selalu aktif: daya motor LR, tekanan kondensor PR, dan tekanan keluar SR.
- Angka grafik dengan noise studi LNG: 4,36 USD/jam untuk 6 pengukuran, dan 2,16 untuk 17. Dengan noise transmitter industri, 17 pengukuran memberi 0,18 USD/jam.
- Pasangan c dengan kompresornya baru dihitung pada satu titik operasi, dan diverifikasi di B400 (Lampiran X).
- Jangan mengatakan 17 diperiksa terhadap data kilang. Cukup katakan rencana ini sudah dibahas dengan pembimbing industri.

## Slide 11. Kebutuhan, tujuan, sasaran

Judul di layar: Spesifikasi Produk (B200): kebutuhan, tujuan, dan sasaran  
Waktu: 0:55 (menit 9:35–10:30), 99 kata

**Yang harus tertangkap:** Alat ini mengukur kinerja sistem kendali, bukan menjanjikan penghematan.

**11.1** (tunjuk: Kotak Kebutuhan)

> Sebelum diajukan ke DCS, atau distributed control system kilang, struktur kendali perlu diuji di perangkat fisik dengan sinyal analog sungguhan.

**11.2** (tunjuk: Kotak merah, Tujuan)

> Tujuan B200 adalah merancang dan membangun alat uji HIL beserta prosedur ujinya untuk mengukur steady-state error, overshoot, settling time, dan pelanggaran batas.

**11.3** (tunjuk: Tabel Sasaran awal)

> Sasarannya, 19 spesifikasi wajib lulus dan 26 spesifikasi kinerja dilaporkan, dengan anggaran tunai 1,5 juta rupiah dan waktu 16 minggu.

**11.4** (tunjuk: Tabel kanan)

> Kerugian ekonomi bergantung pada struktur kendali dan kilangnya. Kerugian ini adalah hasil ukur alat uji, bukan spesifikasi alat uji.

**11.akhir** (penghubung ke slide 12)

> Dari tujuan ini, B200 menetapkan 45 spesifikasi.

Untuk tanya jawab, tidak ada di slide:

- Setiap spesifikasi punya dua angka. Kolom TA diuji di B500, sedangkan kolom Ideal adalah sasaran bila waktu dan dana tidak dibatasi.
- Siapa user-nya di B200? Peneliti kendali, yaitu orang yang merancang struktur kendali dan ingin tahu bagaimana struktur itu bekerja di perangkat fisik.

## Slide 12. Target spesifikasi utama

Judul di layar: Spesifikasi Produk (B200): target tiap spesifikasi utama  
Waktu: 1:25 (menit 10:30–11:55), 161 kata

**Yang harus tertangkap:** Jelaskan arti tiap kelompok, lalu ambil dua atau tiga angka saja sebagai contoh.

**12.1** (tunjuk: Kalimat 19 dari 45)

> Dari 45 spesifikasi, 19 wajib lulus, dan kami bagi menjadi tiga kelompok.

**12.2** (tunjuk: Kolom kiri: S02, S05, lalu S41)

> Kelompok pertama adalah syarat gugur B100 tadi: perintah tepat waktu dan batas proses tidak dilanggar. Periode scan PI 100 milidetik. Perintah harus keluar paling lambat 100 milidetik setelah data dikirim, dan pelanggaran batas proses harus nol.

**12.3** (tunjuk: Kolom tengah: S07, S08, S19)

> Kelompok kedua menentukan apakah hasil uji bisa dipercaya. Error saluran ukur maksimal 1 persen dari rentang, resolusinya 0,05 persen, dan alat harus bisa memberi minimal empat jenis gangguan. Kalau kelompok ini gagal, kami tidak bisa membedakan sifat pengendali dari error alat ukurnya.

**12.4** (tunjuk: Kolom kanan: S06, S30, S34)

> Kelompok ketiga adalah batasan fisik dan keselamatan. Daya maksimal 30 watt, tegangan maksimal 20 volt. Jika data tidak valid, alat harus masuk BACKUP dalam 300 milidetik.

**12.5** (tunjuk: Kembali ke kalimat atas: 26 lainnya)

> Dua puluh enam lainnya tetap diuji dan dilaporkan. Contohnya overshoot. Jika overshoot-nya besar tetapi alat uji mencatatnya dengan tepat, alat uji bekerja. Yang perlu diperbaiki adalah struktur kendalinya.

**12.akhir** (penghubung ke slide 13)

> Masing-masing spesifikasi sudah punya cara uji.

Untuk tanya jawab, tidak ada di slide:

- “Dari mana angka ini?” Buka Lampiran E untuk alasan dan sumbernya, atau Lampiran AN untuk akibatnya bila nilainya separuh atau dua kali lipat.
- S05 dihitung sejak frame mulai dikirim, termasuk waktu kirimnya 2,6 ms.
- S41 berlaku untuk uji tanpa gangguan sinyal.
- S25: lima field wajib rekaman. S26: keterulangan variabel terkendali. S20: akurasi bias yang disuntikkan.
- S37–S38 menilai kesesuaian model. Perbandingan dua uji pada model yang sama mengurangi pengaruh bias bersama, tetapi perbedaan dinamika dan jarak ke batas proses tetap diperiksa.

## Slide 13. Metode verifikasi

Judul di layar: Metode Verifikasi (B200): prosedur dan kriteria keberhasilan  
Waktu: 1:10 (menit 11:55–13:05), 128 kata

**Yang harus tertangkap:** Kriteria lulus ditetapkan sebelum uji, dan user sudah menanggapi rencana alat ini.

**13.1** (tunjuk: Diagram V: turun di kiri, lalu naik di kanan)

> Setiap tahap perancangan di kiri punya pasangan uji di kanan. Desain rinci diuji per modul, arsitektur diuji saat modul digabung, dan spesifikasi diuji pada alat utuh.

**13.2** (tunjuk: Tabel, contohnya baris Saluran)

> Tabel ini merangkum metode, jumlah percobaan, dan kriteria lulus. Contohnya, tiap saluran analog diberi 11 titik uji, lalu dibaca dengan multimeter. Semua titik harus memenuhi batas. Kriterianya ditetapkan sebelum pengujian.

**13.3** (tunjuk: Kotak merah Validasi pengguna)

> Verifikasi menjawab apakah alat memenuhi spesifikasi. Validasi menjawab apakah alat yang kami rancang berguna bagi user.

**13.4** (tunjuk: Kutipan 20 Desember)

> Rencana alat ini sudah kami sampaikan ke pembimbing industri. Beliau menanggapi, “menurut saya test bench ini produk yang menarik yang saya rasa sudah sejalan dengan diskusi saya di awal-awal dengan Pak Nur.” Lalu, “untuk tahap sekarang, kita construct dulu apa yang sudah direncanakan ini.” Validasi prototipe dilakukan di B500.

**13.akhir** (penghubung ke slide 14)

> Berikut desainnya di B300.

Bila waktu mepet, lewati 13.3.

Untuk tanya jawab, tidak ada di slide:

- Jaga klaimnya. Kutipan ini mendukung alat uji dan kelanjutan rencananya. Kutipan ini tidak menyatakan bahwa tiap angka spesifikasi sudah disetujui satu per satu. Bila ditanya, katakan: “Tanggapannya untuk rencana secara keseluruhan. Penilaian per angka masih direncanakan sebagai validasi ahli.”
- Instrumen: logic analyzer 24 MHz untuk waktu; multimeter 4½ digit (±0,05% + 2 digit) untuk saluran; stopwatch, meter daya, timbangan, dan termokopel untuk bagian fisik.
- Jumlah percobaan: waktu selama 1 jam; saluran 11 titik × 6 saluran dan 5 bias; kinerja kendali 5 loop × 3; batas proses 3 skenario × 30 menit; operasi dan fisik 3–30 kali.
- Prosedur per spesifikasi ada di Lampiran F, dan rencana uji B500 di Lampiran C14.

## Slide 14. Konsep sistem, level 0

Judul di layar: Konsep Sistem (B300): diagram level 0  
Waktu: 0:45 (menit 13:05–13:50), 81 kata

**Yang harus tertangkap:** Alat dilihat sebagai satu kotak: apa yang masuk dan apa yang keluar.

**14.1** (tunjuk: Kotak tengah)

> Di level 0, kita lihat alat uji sebagai satu sistem utuh.

**14.2** (tunjuk: Panah biru di kiri)

> Input-nya adalah konfigurasi struktur kendali, data model kilang, skenario proses, perintah user, dan gangguan sinyal.

**14.3** (tunjuk: Panah biru di kanan)

> Output-nya adalah log dan indeks kinerja, error sinyal yang terukur, catatan kejadian, dan status alat.

**14.4** (tunjuk: Kembali ke kiri: Skenario proses, lalu Gangguan sinyal)

> Dua input ini perlu dibedakan. Skenario proses, misalnya kenaikan suhu air laut, terjadi di model kilang. Gangguan sinyal, misalnya kabel putus, terjadi di jalur sinyal tanpa mengubah kondisi kilang di model.

**14.akhir** (penghubung ke slide 15)

> Untuk alat ini, kami membandingkan beberapa arsitektur.

Untuk tanya jawab, tidak ada di slide:

- Isi tiap panah: konfigurasi maksimal 4 kB (H, cs, daerah, PI, rasio); skenario air laut 6–9 °C, laju gas 100–103%, N₂ ±0,002; gangguan bias ±5%, noise, kabel putus, valve macet; log 10 Hz; status ≤ 1 s di layar, LED, dan ponsel.
- Panah abu-abu adalah energi, lingkungan, dan keluaran tambahan. Daya DC maksimal 2 masukan dan 30 W, suhu ruang 20–30 °C.
- Perkiraan kerugian hanya bahan diskusi, bukan spesifikasi.

## Slide 15. Alternatif dan konsep terpilih

Judul di layar: Konsep Sistem (B300): alternatif dan konsep terpilih  
Waktu: 1:20 (menit 13:50–15:10), 143 kata

**Yang harus tertangkap:** Yang terpilih menang karena sinyal analognya, dan justru pengaruh sinyal itulah yang ingin diukur.

**15.1** (tunjuk: Baris Simulasi, lalu baris PLC)

> Kami membandingkan lima arsitektur. Syarat gugur diperiksa terlebih dahulu. Simulasi di satu komputer gugur karena tidak melibatkan perancangan perangkat keras dan perlu laptop. PLC paling mendekati kondisi industri, tetapi gugur karena melewati anggaran.

**15.2** (tunjuk: Baris Bobot)

> Tiga yang tersisa dinilai dengan enam kriteria. Bobot terbesar ada pada akurasi model, 0,28, lalu sinyal fisik, 0,20.

**15.3** (tunjuk: Baris hijau, sampai skor 4,20)

> Yang terpilih adalah dua board dengan sinyal analog dan digital, dengan skor 4,20. Dua board yang hanya digital mendapat 3,60, dan satu board mendapat 3,24.

**15.4** (tunjuk: Kotak kanan bawah)

> Kalau setiap bobot diubah 20 persen, arsitektur ini tetap teratas. Jika bobot sinyal fisik dihilangkan, dua pilihan teratas menjadi seri. Pembedanya memang sinyal analog.

**15.5** (tunjuk: Kotak hijau)

> Maka, kami memilih dua embedded board yang terhubung lewat sinyal analog, karena pengaruh sinyal analog inilah yang ingin kami ukur.

**15.akhir** (penghubung ke slide 16)

> Berikut arsitektur alat uji yang kami pilih.

Untuk tanya jawab, tidak ada di slide:

- Metodenya matriks keputusan berbobot. Alternatif yang gugur tidak diberi skor.
- Syarat gugur: G1 bukan perangkat lunak murni di PC, G2 anggaran tunai ≤ Rp1,5 juta, G3 berjalan tanpa laptop.
- Kriteria: K1 efek sinyal fisik, K2 ketepatan waktu, K3 akurasi model, K4 operasi mandiri, K5 aspek fisik, K6 kinerja kendali.
- Skala: 5 memenuhi kolom Ideal, 4 memenuhi TA dengan cadangan, 3 memenuhi TA, 2 hampir memenuhi TA, 1 tidak memenuhi.
- Sensitivitas: bobot K1 dipotong setengah menghasilkan 4,11 lawan 3,78; tanpa K1 keduanya 4,00.

## Slide 16. Arsitektur dan antarmuka

Judul di layar: Arsitektur Sistem (B300): subsistem dan antarmuka  
Waktu: 1:00 (menit 15:10–16:10), 110 kata

**Yang harus tertangkap:** Dua board bertukar sinyal lewat jalur analog, dan gangguan disuntikkan di jalur itu.

**16.1** (tunjuk: Board kilang)

> Di kiri ada board model kilang, yang menghitung keadaan kilang setiap 50 milidetik.

**16.2** (tunjuk: Board pengendali)

> Di kanan, board pengendali menghitung SOC setiap 1 detik dan menjalankan lima loop PI setiap 100 milidetik.

**16.3** (tunjuk: Kotak merah, ikuti panah dari kiri ke kanan)

> Kedua board terhubung lewat rantai sinyal fisik. Nilai dari satu board dikonversi menjadi tegangan, lewat kabel 1 meter dan filter, lalu dibaca sebagai angka di board lainnya. Di sinilah noise dan error fisik muncul. Empat pengukuran dan dua perintah lewat jalur ini.

**16.4** (tunjuk: Link digital)

> Sinyal lainnya dikirim lewat link digital.

**16.5** (tunjuk: Panel gangguan)

> Panel gangguan dirancang untuk memberi bias, noise, kabel putus, dan valve macet. Posisi sakelar ikut dicatat, sehingga waktu mulai gangguan dan respons pengendalinya bisa dilihat.

**16.akhir** (penghubung ke slide 17)

> Bagaimana jika data yang diterima bermasalah?

Untuk tanya jawab, tidak ada di slide:

- Rantai sinyal ukur: DAC → buffer → kabel twisted pair 1 m → filter RC → ADC. Jalur perintah berjalan ke arah sebaliknya.
- Bias dan kabel putus terjadi pada tegangannya, sedangkan noise dan valve macet ditambahkan lewat program.
- Frame digital: D1 ukur, D2 perintah, D3 konfigurasi, D4 log (Lampiran K).
- Catu daya: 19 V untuk board kilang dan 5 V untuk board pengendali. Batas sistemnya sama dengan level 0. Fungsi tiap modul ada di Lampiran Q.

## Slide 17. Fungsi dan mode kerja

Judul di layar: Dekomposisi dan Cara Kerja Sistem (B300): fungsi dan mode  
Waktu: 1:10 (menit 16:10–17:20), 119 kata

**Yang harus tertangkap:** Alat selalu berada di satu dari lima mode, dan tidak kembali ke AUTO sendiri setelah gangguan.

**17.1** (tunjuk: Baris bawah, Fungsi tiap subsistem)

> Enam subsistem tadi punya fungsinya masing-masing: enclosure, board kilang, board pengendali, rantai sinyal, panel gangguan, dan daya.

**17.2** (tunjuk: INIT)

> Cara kerja alat kami bagi menjadi lima mode. Saat dinyalakan, alat masuk INIT untuk memeriksa konfigurasi dan kalibrasi.

**17.3** (tunjuk: MANUAL, lalu AUTO)

> Setelah itu, alat masuk MANUAL. User memindahkannya ke AUTO dengan tombol. Perpindahan kembali ke MANUAL dirancang tanpa lonjakan perintah.

**17.4** (tunjuk: Panah turun dari AUTO, lalu BACKUP)

> Jika data tidak valid, alat harus masuk BACKUP dalam 300 milidetik dan menahan perintah valid terakhir.

**17.5** (tunjuk: FAULT)

> Perintah ini ditahan maksimal 10 detik, lalu alat masuk FAULT. Sebab, kondisi kilang terus berubah sementara perintahnya tetap. Untuk keluar dari FAULT, alat harus di-reset.

**17.6** (tunjuk: Panah miring dari BACKUP ke MANUAL)

> Jika data kembali normal selama 2 detik dan user mengonfirmasi, alat kembali ke MANUAL, bukan langsung ke AUTO.

**17.akhir** (penghubung ke slide 18)

> Selanjutnya, pemilihan komponennya.

Untuk tanya jawab, tidak ada di slide:

- Data disebut tidak valid bila umurnya lebih dari 200 ms, CRC-nya salah, atau nilainya di luar rentang.
- Konfigurasi valid berarti kode hash-nya cocok.
- Tanpa lonjakan karena PI mengikuti keluaran manual (tracking).
- Masuk FAULT dari mode apa pun: hash berubah, kalibrasi gagal, watchdog, tenggat hitungan model terlewat tiga kali berturut-turut, atau suhu board berlebih. Keluaran tiap sinyalnya ada di Lampiran AJ.
- Diagram alir perangkat lunaknya ada di Lampiran C7 dan C8, sedangkan urutan satu siklus kendali di C9.

## Slide 18. Pemilihan board dan konverter

Judul di layar: Dekomposisi Sistem (B300): pemilihan board dan konverter  
Waktu: 1:00 (menit 17:20–18:20), 110 kata

**Yang harus tertangkap:** Jetson masih bersyarat, dan konverter bawaan ESP32 tidak cukup teliti.

**18.1** (tunjuk: Baris hijau Jetson)

> Untuk board kilang, kami memilih Jetson Orin Nano Super dengan skor 4,38.

**18.2** (tunjuk: Catatan merah)

> Pemilihan Jetson masih bersyarat sampai waktu hitung modelnya diukur.

**18.3** (tunjuk: Baris hijau ESP32)

> Untuk board pengendali, ESP32 mendapat skor 4,49. FreeRTOS, sistem operasinya, dirancang untuk menjaga jadwal eksekusi. Keteraturan jadwal ini masih perlu kami ukur.

**18.4** (tunjuk: ADS1115)

> ADC bawaan ESP32 tidak kami pakai. Error-nya sekitar 2,6 persen, sedangkan batas yang kami tetapkan hanya 1 persen. Kami memilih ADC eksternal 16 bit.

**18.5** (tunjuk: MCP4725)

> Resolusi DAC bawaan juga tidak cukup, sehingga kami memilih DAC eksternal 12 bit. Berdasarkan hitungan, keduanya memenuhi spesifikasi setelah kalibrasi 11 titik.

**18.akhir** (penghubung ke slide 19)

> Hitungan desainnya ada di slide berikut.

Untuk tanya jawab, tidak ada di slide:

- Raspberry Pi 3B dipakai hanya bila lulus S01, yaitu waktu hitung ≤ 10% dari periode model. ESP32 gugur sebagai board kilang karena memorinya tidak cukup.
- Kriteria board: B0 akurasi model dinamik penuh, B1 periode model dan scan, B2 daya, B3 waktu nyala, B4 file konfigurasi, rekaman, dan ponsel, B5 jumlah pin masukan dan keluaran, B6 ukuran.
- MCP4725 dipakai satu modul per sinyal. Error-nya sampai ±2% sebelum kalibrasi, sehingga kalibrasi 11 titik wajib dijalankan tiap kali alat dinyalakan.
- Harga dan pembanding board ada di Lampiran AM.

## Slide 19. Anggaran error dan latensi

Judul di layar: Dekomposisi Sistem (B300): anggaran error dan latensi  
Waktu: 1:10 (menit 18:20–19:30), 120 kata

**Yang harus tertangkap:** Desainnya sudah dihitung sebelum membeli komponen, dan hitungannya mengubah desain.

**19.1** (tunjuk: Baris Jumlah, 0,11%)

> Sebelum membeli komponen, kami hitung apakah desain memenuhi spesifikasi. Error saluran ukur menurut hitungan 0,11 persen. Batasnya 1 persen, jadi cadangannya sekitar sembilan kali.

**19.2** (tunjuk: Baris merah, Drift VDD)

> Kontribusi error terbesar berasal dari drift tegangan catu, karena ini menjadi referensi DAC.

**19.3** (tunjuk: Baris Jumlah, 11,1 ms)

> Latensi dari frame mulai dikirim sampai perintah keluar diperkirakan 11,1 milidetik, dengan batas 100 milidetik.

**19.4** (tunjuk: Kotak hijau, 26,0 W)

> Daya maksimumnya menurut hitungan adalah 26 watt, di bawah batas 30 watt.

**19.5** (tunjuk: Kotak merah, 18 K)

> Yang belum memenuhi batas adalah suhu. Menurut hitungan tanpa kipas, suhu enclosure naik sekitar 18 kelvin, sedangkan batasnya 15 kelvin. Maka, kipas kami masukkan ke desain.

**19.6** (tunjuk: Kalimat bawah)

> Semua angka ini hasil hitungan dari datasheet dan nilai rancangan. Angkanya masih perlu kami buktikan lewat pengukuran.

**19.akhir** (penghubung ke slide 20)

> Berikut daftar komponennya.

Bila waktu mepet, lewati 19.2.

Untuk tanya jawab, tidak ada di slide:

- Error saluran 3,24 mV dari rentang 3,0 V. Bila ketidakpastian multimeter ikut dihitung, menjadi 4,94 mV atau 0,16%, sehingga cadangannya sekitar enam kali. Arti error dalam kelvin ada di Lampiran AH.
- Kolom Ideal 0,1% (3 mV) belum tercapai, terutama karena drift catu 1,50 mV. Bila kalibrasi tidak mengurangi INL sama sekali, error-nya 14,32 mV, masih di bawah batas TA 30 mV (Lampiran AK).
- Latensi dihitung sejak frame D1 mulai dikirim. Sejak frame valid diterima, angkanya 8,5 ms.
- Umur frame diperiksa tiap 10 ms, sehingga dua frame yang hilang membawa alat ke BACKUP dalam ≤ 220 ms.
- Kabel analog putus: jawab apa adanya. Dengan nilai komponen awal baru terbaca setelah sekitar 1,8–2,4 s, belum memenuhi S06, dan usulan perbaikannya untuk B400 ada di Lampiran AJ.
- Tunda jalur ukur total sekitar 133 ms, atau 47% dari tunda loop terkecil, sehingga PI disetel dengan tunda ditambah 0,13 s.

## Slide 20. Daftar komponen dan biaya

Judul di layar: Dekomposisi Sistem (B300): daftar komponen dan biaya  
Waktu: 1:00 (menit 19:30–20:30), 105 kata

**Yang harus tertangkap:** Nilai sistem sekitar 12,9 juta, sedangkan anggaran tunainya di bawah 1,5 juta.

**20.1** (tunjuk: Baris Nilai seluruh sistem)

> Nilai seluruh komponen alat ini sekitar 12,9 juta rupiah.

**20.2** (tunjuk: Dua baris pertama)

> Bagian terbesarnya Jetson, yaitu 11,65 juta. Jetson dan ESP32 sudah tersedia, jadi anggaran tunai dipakai untuk komponen lainnya.

**20.3** (tunjuk: Baris hijau)

> Anggaran tunai yang dibutuhkan adalah Rp1.247.500 dari batas 1,5 juta rupiah, sudah termasuk kontingensi 10 persen.

**20.4** (tunjuk: Kalimat paling bawah)

> Ini harga 19 Desember, sesuai B300. Dengan harga 30 Desember, anggarannya sekitar 1,41 juta, masih di bawah batas, tetapi sisa anggarannya sekitar 85 ribu.

**20.akhir** (penghubung ke slide 21)

> Komponen ini akan dipakai untuk menguji bagian yang paling berisiko.

Untuk tanya jawab, tidak ada di slide:

- Komponen yang dibeli Rp1.134.000, ditambah kontingensi Rp113.500. Harga dan tautan toko tiap komponen ada di Lampiran O.
- Bila harga PCB menjadi dua kali lipat, batas 1,5 juta terlewati, sehingga rantai sinyal dan panel gangguan digabung dalam satu PCB.
- Pemilihan kedua board memakai kriteria teknis di slide 18. Ketersediaannya tidak diberi skor.
- Harga kedua board dibaca 30 Des., harga komponen lain 19 Des. Harga Jaya Plaza adalah perkiraan dan dipastikan saat memesan. Logic analyzer dipinjam dari lab.

## Slide 21. Rencana PoC

Judul di layar: Proof of Concept (PoC): rencana uji dan kriteria lulus  
Waktu: 0:45 (menit 20:30–21:15), 84 kata

**Yang harus tertangkap:** Sampaikan terus terang: ini rencana, dan uji perangkat kerasnya belum dijalankan.

**21.1** (tunjuk: Dua baris pertama)

> Ini rencana Proof of Concept, atau PoC, di perangkat keras. Kami uji dulu bagian paling berisiko: waktu hitung model di Jetson dan satu kanal sinyal analog.

**21.2** (tunjuk: Baris merah)

> Setelah itu, satu loop suhu LNG kami uji utuh, dari model ke pengendali dan kembali lagi. Kabel dicabut untuk menguji apakah alat masuk BACKUP, lalu FAULT.

**21.3** (tunjuk: Kotak bawah)

> Uji perangkat keras belum kami jalankan. PCB baru akan dipesan setelah kanal tersebut lulus, dengan sasaran 21 Januari, supaya tiba sebelum Imlek.

**21.akhir** (penghubung ke slide 22)

> Sebelum jadwal, saya tunjukkan keterkaitan ketiga dokumen kami.

Untuk tanya jawab, tidak ada di slide:

- Bila PCB baru tiba setelah 4 minggu, kelonggaran jalur kritis habis, sehingga rantai sinyal dirakit sementara di PCB berlubang.
- Demo perangkat lunak memeriksa logika kendali pada satu loop. Error analog dan latensinya baru bisa diperiksa di perangkat fisik.
- Raspberry Pi 3B dipakai hanya bila lulus S01.
- Hasil simulasi satu loop suhu LNG ada di Lampiran AB.

## Slide 22. Matriks ketertelusuran

Judul di layar: Keterkaitan B100, B200, dan B300: matriks ketertelusuran  
Waktu: 0:40 (menit 21:15–21:55), 66 kata

**Yang harus tertangkap:** Baca satu baris saja sebagai contoh, dari kiri ke kanan.

**22.1** (tunjuk: Judul kolom, dari kiri ke kanan)

> B100 menjawab mengapa alat uji diperlukan, B200 menjawab apa yang harus dicapai, dan B300 menjawab bagaimana alatnya dirancang.

**22.2** (tunjuk: Baris merah)

> Contohnya, kebutuhan perintah tepat waktu diturunkan di B200 menjadi delapan spesifikasi, salah satunya latensi maksimal 100 milidetik. Di B300, desainnya menggunakan siklus kendali 100 milidetik.

**22.3** (tunjuk: Kalimat di bawah tabel)

> Ke-45 spesifikasi ini punya asal dan masing-masing punya rencana uji di B500.

**22.akhir** (penghubung ke slide 23)

> Berikut jadwal pengerjaannya.

Untuk tanya jawab, tidak ada di slide:

- Bila penguji menyebut satu nomor spesifikasi, cari di kolom tengah untuk asalnya, lalu buka C1–C6 untuk rinciannya.
- Rantai lengkapnya: masalah P1–P5 → tujuan O1–O5 → kebutuhan N1–N5 → fungsi F1–F5 → S01–S45 → modul M1–M6 → uji T-S01 sampai T-S45.
- Jumlahnya 9 + 11 + 8 + 5 + 7, ditambah 5 dari batasan proyek, sehingga 45.

## Slide 23. Jadwal (Gantt chart)

Judul di layar: Rencana Pengerjaan: jadwal (Gantt chart) sampai B500  
Waktu: 0:50 (menit 21:55–22:45), 80 kata

**Yang harus tertangkap:** Ada dua jalur merah yang bertemu di integrasi, dan pembelian diatur di luar hari libur.

**23.1** (tunjuk: Jalur perangkat keras: PoC rantai sinyal, lalu PCB)

> Batang merah menunjukkan pekerjaan dengan kelonggaran maksimal satu minggu. Ada dua jalur. Yang pertama jalur perangkat keras, dari uji rantai sinyal sampai PCB.

**23.2** (tunjuk: Jalur model: PoC board kilang, lalu perangkat lunaknya)

> Jalur yang kedua adalah model kilang dan perangkat lunaknya.

**23.3** (tunjuk: Perakitan dan integrasi, lalu Uji verifikasi)

> Keduanya bertemu pada tahap integrasi, lalu dilanjutkan pengujian.

**23.4** (tunjuk: Baris 3.9, lalu 4.4)

> Monev B400 dijadwalkan di W7, dan Monev B500 di W14.

**23.5** (tunjuk: Kolom abu-abu W8)

> Bagian abu-abu menunjukkan libur. PCB kami targetkan tiba sebelum Imlek. Uji yang melewati libur Nyepi dan Idulfitri diberi tambahan satu minggu.

**23.akhir** (penghubung ke slide 24)

> Jadwal ini tetap punya risiko.

Bila waktu mepet, lewati 23.4.

Untuk tanya jawab, tidak ada di slide:

- Rincian pekerjaan beserta penanggung jawab dan kelonggarannya ada di Lampiran C15 dan C16.
- Libur menurut SKB Tiga Menteri: Imlek 5–6 Feb., Nyepi dan Idulfitri 8–15 Mar., Paskah 25–26 Mar., Kenaikan 6 Mei (Lampiran AP).
- W1 pada 18 Januari adalah asumsi di B300. PCB dipesan paling lambat 29 Januari. Tanda tangan dokumen di W16.

## Slide 24. Risiko dan batas produk

Judul di layar: Rencana Pengerjaan: risiko proyek dan batas produk  
Waktu: 0:50 (menit 22:45–23:35), 90 kata

**Yang harus tertangkap:** Sebutkan tiga risiko teratas beserta tindakannya, lalu batas produknya.

**24.1** (tunjuk: Baris pertama, nilai 20)

> Risiko terbesar kami adalah model dinamik, dengan nilai 20 dari 25 menurut penilaian kami. Mitigasinya, model diuji di laptop dulu dan lingkup dikurangi jika terlalu berat.

**24.2** (tunjuk: Baris kedua, nilai 15)

> Berikutnya, Jetson mungkin tidak memenuhi batas waktu hitung. Jika terjadi, model akan kami sederhanakan.

**24.3** (tunjuk: Baris ketiga, PCB terlambat)

> Jika PCB terlambat, rantai sinyal kami rakit sementara di perfboard, atau PCB berlubang, supaya integrasi tetap bisa dimulai.

**24.4** (tunjuk: Tiga kotak Batas produk)

> Batas produk kami tetap sama. Sasarannya teruji di lab. Alat ini tidak tersambung ke kilang dan tidak untuk keputusan operasi.

**24.akhir** (penghubung ke slide 25)

> Terakhir, seberapa besar dampak ekonomi pengendali yang tidak sempurna?

Untuk tanya jawab, tidak ada di slide:

- Mitigasi cadangan: periode model 100 ms bila S39 diubah; ADS1115 dibaca terus-menerus dan DAC dibagi ke dua bus I2C.
- Empat risiko lain: masukan user terlambat (9), panas enclosure (8), error DAC (6), dan harga modul naik (4).
- Risiko pada alatnya sendiri ada di DFMEA, Lampiran G. TRL 4 berarti teknologi sudah diuji di lab, dan alat ini tidak bersertifikat.

## Slide 25. Perkiraan dampak

Judul di layar: Perkiraan Dampak: pengaruh error pada biaya operasi  
Waktu: 1:10 (menit 23:35–24:45), 127 kata

**Yang harus tertangkap:** Angka ini menunjukkan skala masalah, bukan janji penghematan. Kalimat itu wajib terucap.

**25.1** (tunjuk: Angka 0,65)

> Ini hasil simulasi, bukan data kilang. Jika hanya noise pengukuran yang dihitung, kerugian terburuknya 0,65 dolar per jam.

**25.2** (tunjuk: Angka 281,4)

> Jika suhu LNG diasumsikan meleset 0,4 kelvin dan jarak aman dari batas ikut dihitung, kerugiannya menjadi 281,4 dolar per jam.

**25.3** (tunjuk: Angka merah 417,2)

> Dengan error 0,6 kelvin, kerugiannya menjadi 417,2 dolar per jam. Error yang lebih besar berarti biaya yang lebih besar.

**25.4** (tunjuk: Kotak kiri bawah)

> Kenaikan 0,65 ke 281,4 menunjukkan pengaruh sebab kedua tadi: pengendali yang tidak sempurna.

**25.5** (tunjuk: Kalimat paling bawah)

> Angka ini menunjukkan skala dampaknya, bukan janji penghematan. Pengaruh scan, waktu tunda, dan konverter belum termasuk. Itulah yang akan kami ukur.

**25.akhir** (penghubung ke slide 26)

> Saya rangkum keterkaitan B100, B200, dan B300.

Untuk tanya jawab, tidak ada di slide:

- Biaya terendah nominal J* = 18.219,95 USD/jam, terdiri atas bahan bakar 11.663,05 dan CO₂ 6.556,90. Jadi, 281,4 adalah 1,54% dan 417,2 adalah 2,29% dari J*.
- Selisih 0,4 K dan 0,6 K sekitar 136 USD/jam. Bila bertahan 8.000 jam setahun, nilainya sekitar 1,09 juta USD tanpa diskonto (Lampiran AO).
- Komposisi refrigeran: aliran yang tersedia di P&ID tidak menurunkan biaya pada titik nominal. Penghematan 163,25 USD/jam (0,90% J*) memerlukan sumber etana, propana, dan nitrogen tambahan, dan belum dikurangi biaya pengadaannya (Lampiran T).
- Error 0,4 K adalah nilai yang diandaikan, bukan hasil ukur. Dasarnya ada di Lampiran AL.

## Slide 26. Kesimpulan

Judul di layar: Kesimpulan: keterkaitan B100, B200, dan B300  
Waktu: 1:00 (menit 24:45–25:45), 105 kata

**Yang harus tertangkap:** Satu kalimat untuk tiap dokumen: mengapa, apa, dan bagaimana.

**26.1** (tunjuk: Kotak B100, mengapa)

> B100 menjelaskan mengapa alat ini diperlukan. Operasi menjauh dari optimum karena dua sebab: kondisi kilang terus berubah dan pengendalinya tidak sempurna. Untuk sebab pertama, kami memilih SOC.

**26.2** (tunjuk: Kotak B200, apa)

> B200 menjelaskan apa yang harus dicapai: alat uji untuk mengukur sebab kedua, dengan 45 spesifikasi dan 19 di antaranya wajib lulus.

**26.3** (tunjuk: Kotak B300, bagaimana)

> B300 menjelaskan bagaimana alatnya dirancang: dua board dengan sinyal analog sungguhan. Menurut hitungan, error-nya 0,11 persen dan latensinya 11,1 milidetik, keduanya dalam batas.

**26.4** (tunjuk: Tabel kanan, dari atas ke bawah)

> Berikutnya, desain akan kami buktikan pada perangkat keras, dimulai dari PoC, implementasi sampai W7, dan pengujian sampai W14.

**26.akhir** (penghubung ke slide 27)

> Selanjutnya, saya tunjukkan demonstrasinya.

Untuk tanya jawab, tidak ada di slide:

- Daya 26,0 W dan anggaran tunai Rp1.247.500 juga di dalam batas menurut hitungan.
- Implementasi W1–W7 juga memverifikasi pasangan kendali c dan aturan pindah daerah operasi (Lampiran X dan Lampiran Y).

## Slide 27. Demonstrasi PoC

Judul di layar: Demonstrasi Proof of Concept  
Waktu: 0:20 (menit 25:45–26:05), 35 kata

**Yang harus tertangkap:** Hanya kalimat pengantar. Isi demonya mengikuti panduan demo.

**27.1** (tunjuk: Tulisan di layar)

> Berikut demonstrasi satu loop suhu LNG. Kilangnya berupa model, dengan program pengendali terpisah. Rantai sinyal analognya belum ada, sehingga suhu dan daya pada layar berasal dari model.

**27.akhir** (penghubung ke slide 28)

> Demonstrasinya selesai. (Pindah ke slide 28.)

Untuk tanya jawab, tidak ada di slide:

- Demo memakai jatah 15 menit tersendiri, dan waktunya tidak masuk hitungan paparan.
- Bila penguji meminta demo sesudah tanya jawab, lompat ke slide 28 dan kembali ke slide ini nanti.
- Yang dapat dilihat di demo: loop tertutup, perpindahan mode, dan BACKUP saat kabel data putus. Yang belum dibuktikan: error sinyal analog, waktu hitung di Jetson, dan link UART.

## Slide 28. Penutup

Judul di layar: LNG Control  
Waktu: 0:10 (menit 26:05–26:15), 14 kata

**Yang harus tertangkap:** Slide ini tetap terbuka selama tanya jawab.

**28.1** (tunjuk: Sampul)

> Sekian dari kami. Terima kasih, Pak Rahmat dan Pak Hilton.

**28.akhir** (kalimat terakhir)

> Kami siap menerima pertanyaan.

Untuk tanya jawab, tidak ada di slide:

- Slide berikutnya, slide 29, adalah daftar semua lampiran. Setiap barisnya dapat diklik.
- Dari slide mana pun selain sampul dan demo, tab di bagian atas membuka daftar itu.
