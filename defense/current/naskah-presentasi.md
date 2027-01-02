# Naskah presentasi seminar, 4 Januari 2027

Isi teks dari `Panduan-presentasi-D-Day.pdf`: apa yang diucapkan di tiap slide, urutan menunjuk, dan bahan tanya jawab. Nomor slide sama dengan `slides.md` dan deck 118 slide. Slide 1–7 dibawakan Yoga, slide 8–32 dibawakan Bennaya, dalam Bahasa Indonesia.

- Baris bertanda `>` adalah kalimat yang diucapkan. Kodenya, misalnya **4.2**, berarti slide 4 titik tunjuk kedua. Angka itu sama dengan angka merah di PDF.
- "Tunjuk" hanya petunjuk bagi pembicara, tidak diucapkan.
- Total sekitar 30:20 dari jatah 30 menit, 3237 kata yang diucapkan, dihitung pada 125 kata per menit ditambah jeda menunjuk.

## Slide 1. Sampul

Judul di layar: LNG Control  
Waktu: 0:35 (menit 0:00–0:35), 60 kata

**Yang harus tertangkap:** Salam, nama tim, dan apa yang dibuat, dalam setengah menit.

**1.1** (tunjuk: Nama tim)

> Selamat pagi, Pak Rahmat dan Pak Hilton. Perkenalkan, saya Gregorius Yoga, dan rekan satu tim saya Bennaya.

**1.2** (tunjuk: Judul)

> TA kami berjudul LNG Control. Kami merancang alat uji untuk sistem kendali kilang LNG Hammerfest di Norwegia. Saya akan menjelaskan masalah di B100, lalu Bennaya melanjutkan dengan spesifikasi di B200 dan desain di B300.

**1.akhir** (penghubung ke slide 2)

> Saya mulai dari kilang yang kami pelajari.

Untuk tanya jawab, tidak ada di slide:

- Nama pembimbing dan kode mata kuliah tidak perlu dibacakan.

## Slide 2. Kilang Hammerfest LNG

Judul di layar: Latar Belakang (B100): kilang Hammerfest LNG  
Waktu: 1:20 (menit 0:35–1:55), 145 kata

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
- Dua skala TRL: skala API 17 di industri migas berhenti di 7, sedangkan skala umum sampai 9. TRL 4 di B200 berarti diuji di lab, yaitu arti pada skala umum. Pada skala API 17, alat uji lab setara tingkat 2.
- Angka 5%, 6,5 juta rumah tangga, dan 143 km berasal dari halaman Snøhvit milik Equinor. Kapasitas 4,3 juta ton berasal dari brosur Linde.
- Nama Equinor dipakai sejak 2018, sebelumnya Statoil. Logo hanya menunjukkan operator kilang, bukan dukungan Equinor pada TA ini.

## Slide 3. Profil user

Judul di layar: Latar Belakang (B100): profil pengguna  
Waktu: 0:55 (menit 1:55–2:50), 90 kata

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
Waktu: 1:15 (menit 2:50–4:05), 135 kata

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
- Bila ditanya besarnya dalam uang, jawab singkat bahwa hasil simulasinya ada di slide 28. Contoh besar noise dan peran komposisi ada di Lampiran U dan S, setelah SOC dijelaskan.

## Slide 5. Kebutuhan user dan tujuan

Judul di layar: Formulasi Masalah (B100): kebutuhan pengguna dan tujuan  
Waktu: 1:05 (menit 4:05–5:10), 120 kata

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
Waktu: 0:45 (menit 5:10–5:55), 74 kata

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
- Ponsel tersambung ke mana? Lewat Wi-Fi ke board kilang, yaitu Jetson. Jetson menjalankan dashboard web yang hanya bisa melihat, memakai password, menampilkan tren 1 Hz, dan bisa mengunduh log. Ponsel tidak bisa mengirim perintah. Wi-Fi di ESP32 dimatikan supaya tidak mengganggu waktu kendali.
- Berarti alatnya online? Tidak. Alat tidak memerlukan internet. B300 tidak merinci asal jaringan Wi-Fi-nya, dan usulan kami untuk B400 adalah hotspot dari Jetson sendiri, jadi tidak memakai jaringan lab. Bila Wi-Fi mati, uji tetap berjalan karena dashboard hanya menampilkan data.

## Slide 7. Alternatif solusi

Judul di layar: Alternatif Solusi (B100): justifikasi solusi terpilih  
Waktu: 1:10 (menit 5:55–7:05), 123 kata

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

> Masih ada satu hal yang belum diuji secara fisik di B100. Bagian ini akan dijelaskan oleh Bennaya.

Untuk tanya jawab, tidak ada di slide:

- Kapan pilihannya berubah? RTO menang bila bobot economic loss di atas 0,4885, atau bobot penanganan batas di atas 0,2553, dengan rasio bobot lain tetap.
- Skor AHP adalah pertimbangan konsep tim, bukan hasil pengukuran (B100 hlm. 18).
- Beda feedback RTO dan RTO konvensional: RTO konvensional menunggu steady state, sedangkan feedback RTO memperkirakan gradien biaya selama operasi (Lampiran Z).
- B100 halaman 19 menyebut Jetson Orin Nano dan ESP32 sebagai implementasi awal, dan komponen finalnya diputuskan di B300. Karena itu, keduanya dibahas di slide 20.

## Slide 8. Keterkaitan B100 ke B200

Judul di layar: Keterkaitan B100 ke B200: mengapa alat uji diperlukan  
Waktu: 1:25 (menit 7:05–8:30), 162 kata

**Yang harus tertangkap:** Jembatan paling penting: di B100 SOC dipilih, di B200 dan B300 SOC diuji.

**8.1** (tunjuk: Sebab 1)

> Terima kasih, Yoga. Seperti yang dijelaskan sebelumnya, kondisi kilang terus berubah akibat adanya disturbance. Dan pada B100, masalah ini dijawab dengan SOC.

**8.2** (tunjuk: Kotak merah, Sebab 2)

> Namun perlu kita ketahui bahwa pengendali fisik tidak pernah sempurna atau ideal seperti halnya pengendali software. Dengan demikian, kami masih perlu menguji struktur kendali SOC di suatu perangkat fisik.

**8.3** (tunjuk: Kotak alat uji)

> Di B200 dan B300, kami membuat suatu alat uji yang mengukur pengaruh penyebab kedua ini terhadap kinerja SOC.

**8.4** (tunjuk: Baris Produk)

> Dengan demikian, produk yang kami buat adalah suatu alat uji atau test bench hardware-in-the-loop atau HIL, di mana proses yang kami simulasikan bersifat virtual, yaitu model dari kilang. Sementara pengendali yang kami butuhkan itu tetap berupa suatu perangkat fisik.

**8.5** (tunjuk: Baris merah, Peran SOC)

> Perlu saya tekankan lagi bahwa peran SOC di B100 adalah metode kendali yang kami pilih untuk menjawab permasalahan user. Sedangkan di B200 dan B300, SOC adalah sistem kendali yang akan kami uji implementasinya secara fisik pada perangkat yang nyata.

**8.akhir** (penghubung ke slide 9)

> Berikutnya, kebutuhan yang harus dijawab alat uji ini.

Untuk tanya jawab, tidak ada di slide:

- Apakah topiknya berubah? Tidak. Tujuan B100 sudah memuat uji pada “model proses virtual yang terhubung ke perangkat kendali fisik” (hlm. 14), dan susunan HIL disebut di halaman 15. Kebutuhan N1–N5 tetap sama.
- Pembagian dua sebab mengikuti Skogestad (2000), hlm. 495–496, yaitu setpoint error dan implementation error (Lampiran R).
- Komposisi tetap ikut, lewat perintah rasio FF-1 sampai FF-3 ke model kilang (Lampiran T).
- Contoh alat uji HIL di penelitian lain ada di Lampiran AG, dan syarat bentuk alat ada di Lampiran P.

## Slide 9. Kebutuhan, tujuan, karakteristik

Judul di layar: Spesifikasi Produk (B200): kebutuhan, tujuan, dan karakteristik  
Waktu: 1:00 (menit 8:30–9:30), 102 kata

**Yang harus tertangkap:** Alat ini mengukur kinerja sistem kendali, bukan menjanjikan penghematan.

**9.1** (tunjuk: Kotak Kebutuhan)

> Sebelum diajukan ke DCS, atau distributed control system kilang, struktur kendali perlu diuji terlebih dahulu pada perangkat fisik dengan sinyal analog.

**9.2** (tunjuk: Kotak merah, Tujuan)

> Oleh karena itu, tujuan B200 adalah merancang dan membangun alat uji HIL beserta prosedur ujinya. Yang diukur adalah steady-state error, overshoot, settling time, dan pelanggaran batas.

**9.3** (tunjuk: Tabel, kolom Karakteristik dari atas ke bawah)

> Lima kebutuhan di B100 kami turunkan menjadi lima karakteristik di tabel ini, dari penyesuaian operasi sampai perekaman hasil.

**9.4** (tunjuk: Baris F2 dan F3)

> Dua di antaranya merupakan syarat gugur di B100, yaitu pemenuhan batas proses dan perintah yang tepat waktu.

**9.5** (tunjuk: Kalimat di bawah tabel)

> Sementara itu, kerugian ekonomi adalah hasil ukur alat uji, bukan spesifikasinya.

**9.akhir** (penghubung ke slide 10)

> Berikut gambaran produk yang menjawab kebutuhan tersebut.

Untuk tanya jawab, tidak ada di slide:

- Siapa user-nya di B200? Peneliti kendali, yaitu orang yang merancang struktur kendali dan ingin tahu bagaimana struktur itu bekerja di perangkat fisik.
- Bobot AHP di B200 Tabel 1: N1 0,394; N2 0,124; N3 0,234; N4 0,124; N5 0,124. Menurut Kano, N2, N3, dan N4 wajib, sedangkan N1 dan N5 kinerja (Lampiran B).
- Batasan proyek menghasilkan lima spesifikasi, S30 sampai S34, yang berlaku untuk semua kebutuhan.
- Anggaran tunai maksimal Rp1,5 juta. Kerja dimulai 18 Januari, lalu 16 minggu kuliah sejak 1 Februari, lihat slide 26.

## Slide 10. Gambaran produk dan cara pakainya

Judul di layar: Spesifikasi Produk (B200): gambaran produk dan cara pakainya  
Waktu: 0:50 (menit 9:30–10:20), 89 kata

**Yang harus tertangkap:** Pisahkan riset dari produk, supaya penguji menilai alatnya, bukan modelnya.

**10.1** (tunjuk: Kotak kiri)

> Pekerjaan kami terdiri atas dua bagian. Bagian riset mencakup pemodelan kilang dan perancangan struktur SOC melalui simulasi.

**10.2** (tunjuk: Kotak merah)

> Sedangkan produk TA kami adalah alat uji. Model kilangnya berjalan secara real-time, sementara pengendali dan sinyal di antara keduanya bersifat fisik. Gangguan sinyalnya juga dapat diatur.

**10.3** (tunjuk: Panah ke kanan, lalu panah balik)

> Bagian riset memberikan struktur kendali dan model kilang, sedangkan alat uji menghasilkan rekaman dan indeks kinerjanya.

**10.4** (tunjuk: Lima kotak bawah)

> Alat ini digunakan dalam lima tahap, mulai dari memasang alat dan memuat konfigurasi, sampai mengunduh hasilnya.

**10.akhir** (penghubung ke slide 11)

> Dari kebutuhan dan cara pakai ini, B200 menetapkan 45 spesifikasi.

Bila waktu mepet, lewati 10.3.

Untuk tanya jawab, tidak ada di slide:

- Di slide ini produk baru digambarkan dari sisi fungsi. Bentuk perangkatnya dipilih di slide 15, dan komponennya di slide 20.
- Waktu pasang ≤ 15 menit (S28) dan waktu memuat struktur kendali ≤ 5 menit (S22) ada di slide 12.
- Kondisi khusus: permintaan gas 110% membuat pengendali menurunkan laju gas (S42), dan simulasi kabel putus tercatat di log.
- Model proses memakai persamaan keadaan Peng-Robinson dan sudah diperiksa dengan tujuh cara di Lampiran AC. Data operasi kilang tidak tersedia.

## Slide 11. Spesifikasi waktu dan keabsahan uji

Judul di layar: Spesifikasi Produk (B200): target waktu dan keabsahan hasil uji  
Waktu: 0:55 (menit 10:20–11:15), 98 kata

**Yang harus tertangkap:** Jelaskan arti tiap kelompok, lalu ambil dua atau tiga angka saja sebagai contoh.

**11.1** (tunjuk: Judul kolom: Asal, Target, lalu Alasan)

> Dari 45 spesifikasi, 19 di antaranya wajib lulus dan kami bagi menjadi tiga kelompok.

**11.2** (tunjuk: Baris merah muda: S02, S05, lalu S41)

> Kelompok pertama adalah syarat gugur dari B100, yaitu perintah harus tepat waktu dan batas proses tidak boleh dilanggar. Setelah data valid diterima, perintah harus keluar paling lambat dalam 100 milidetik.

**11.3** (tunjuk: Baris S07 dan S08, lalu S19)

> Kelompok kedua menentukan apakah hasil uji dapat dipercaya. Error saluran ukur maksimal 1 persen dari rentang, resolusinya 0,05 persen, dan alat harus dapat memberikan minimal empat jenis gangguan. Jika tidak terpenuhi, kami tidak dapat membedakan perilaku pengendali dari error alat ukurnya sendiri.

**11.akhir** (penghubung ke slide 12)

> Kelompok ketiga ada di slide berikut.

Untuk tanya jawab, tidak ada di slide:

- “Dari mana angka ini?” Buka Lampiran E untuk alasan dan sumbernya, atau Lampiran AN untuk akibatnya bila nilainya separuh atau dua kali lipat.
- S05 dihitung sejak data valid diterima. Di hitungan desain slide 21, waktu kirimnya 2,6 ms ikut dihitung, sehingga angka 11,1 ms lebih ketat daripada definisi S05.
- S41 berlaku untuk uji tanpa gangguan sinyal.
- S25: lima field wajib rekaman. S26: keterulangan variabel terkendali. S20: akurasi bias yang disuntikkan.
- S01 menyebut persen terhadap periode hitung model, yaitu Δt. Dengan Δt 50 ms (S39), batasnya sama dengan 5 ms.

## Slide 12. Spesifikasi keselamatan dan kinerja

Judul di layar: Spesifikasi Produk (B200): target keselamatan dan kinerja  
Waktu: 0:40 (menit 11:15–11:55), 69 kata

**Yang harus tertangkap:** Bedakan spesifikasi yang wajib lulus dari yang dilaporkan sebagai temuan.

**12.1** (tunjuk: Baris S06, S30, lalu S34)

> Kelompok ketiga adalah batasan fisik dan keselamatan. Jika data tidak valid, alat harus masuk mode aman dalam 300 milidetik. Daya maksimalnya 30 watt dan tegangan maksimalnya 20 volt.

**12.2** (tunjuk: Tabel bawah, contohnya baris S14)

> Dua puluh enam spesifikasi lainnya tetap diuji dan dilaporkan, misalnya overshoot. Jika overshoot-nya besar tetapi alat mencatatnya dengan tepat, alat uji sudah bekerja, dan yang perlu diperbaiki adalah struktur kendalinya.

**12.akhir** (penghubung ke slide 13)

> Setiap spesifikasi juga sudah memiliki cara ujinya.

Untuk tanya jawab, tidak ada di slide:

- Setiap spesifikasi punya dua angka. Kolom TA diuji di B500, sedangkan kolom Ideal adalah sasaran bila waktu dan dana tidak dibatasi. Daftar lengkapnya ada di Lampiran C1–C6.
- S37–S38 menilai kesesuaian model. Perbandingan dua uji pada model yang sama mengurangi pengaruh bias bersama, tetapi perbedaan dinamika dan jarak ke batas proses tetap diperiksa.
- S34 20 V DC: satu catu daya alat memakai 19 V, dan batasnya jauh di bawah 120 V DC menurut IEC 61140.
- S06 di B200 memakai nama BACKUP untuk mode aman. Cara kerjanya dijelaskan di slide 19.

## Slide 13. Metode verifikasi

Judul di layar: Metode Verifikasi (B200): prosedur dan kriteria keberhasilan  
Waktu: 1:10 (menit 11:55–13:05), 128 kata

**Yang harus tertangkap:** Kriteria lulus ditetapkan sebelum uji, dan user sudah menanggapi rencana alat ini.

**13.1** (tunjuk: Diagram V: turun di kiri, lalu naik di kanan)

> Diagram ini menunjukkan bahwa setiap tahap perancangan di sebelah kiri memiliki pasangan pengujian di sebelah kanan, mulai dari modul, penggabungan modul, hingga alat secara utuh.

**13.2** (tunjuk: Tabel, contohnya baris Saluran)

> Tabel ini merangkum metode, jumlah percobaan, dan kriteria lulus yang ditetapkan sebelum pengujian. Sebagai contoh, setiap saluran analog diberi 11 titik uji dan dibaca dengan multimeter. Semua titik harus memenuhi batas.

**13.3** (tunjuk: Kotak merah Validasi pengguna)

> Verifikasi memeriksa apakah alat memenuhi spesifikasi, sedangkan validasi memeriksa apakah alat tersebut berguna bagi user.

**13.4** (tunjuk: Kutipan 20 Desember)

> Rencana alat ini sudah kami sampaikan kepada pembimbing industri. Tanggapan beliau, “menurut saya test bench ini produk yang menarik yang saya rasa sudah sejalan dengan diskusi saya di awal-awal dengan Pak Nur.” Lalu, “untuk tahap sekarang, kita construct dulu apa yang sudah direncanakan ini.” Validasi prototipe dilakukan di B500.

**13.akhir** (penghubung ke slide 14)

> Berikutnya, desain alat di B300.

Bila waktu mepet, lewati 13.3.

Untuk tanya jawab, tidak ada di slide:

- Jaga klaimnya. Kutipan ini mendukung alat uji dan kelanjutan rencananya. Kutipan ini tidak menyatakan bahwa tiap angka spesifikasi sudah disetujui satu per satu. Bila ditanya, katakan: “Tanggapannya untuk rencana secara keseluruhan. Penilaian per angka masih direncanakan sebagai validasi ahli.”
- Instrumen: logic analyzer 24 MHz untuk waktu; multimeter 4½ digit (±0,05% + 2 digit) untuk saluran; stopwatch, meter daya, timbangan, dan termokopel untuk bagian fisik.
- Jumlah percobaan: waktu selama 1 jam; saluran 11 titik × 6 saluran dan 5 bias; kinerja kendali 5 loop × 3; batas proses 3 skenario × 30 menit; operasi dan fisik 3–30 kali.
- Prosedur per spesifikasi ada di Lampiran F, dan rencana uji B500 di Lampiran C14.

## Slide 14. Konsep sistem, level 0

Judul di layar: Konsep Sistem (B300): diagram level 0  
Waktu: 0:50 (menit 13:05–13:55), 88 kata

**Yang harus tertangkap:** Alat dilihat sebagai satu kotak: apa yang masuk dan apa yang keluar.

**14.1** (tunjuk: Kotak tengah)

> Pada level 0, alat uji dipandang sebagai satu sistem utuh dengan batas kinerja dari B200.

**14.2** (tunjuk: Panah biru di kiri)

> Input-nya adalah konfigurasi struktur kendali, data model kilang, skenario proses, perintah user, dan gangguan sinyal.

**14.3** (tunjuk: Panah biru di kanan)

> Output-nya adalah log dan indeks kinerja, error sinyal terukur, catatan kejadian, dan status alat.

**14.4** (tunjuk: Kembali ke kiri: Skenario proses, lalu Gangguan sinyal)

> Dua input perlu dibedakan. Skenario proses, misalnya kenaikan suhu air laut, terjadi di dalam model kilang. Sementara itu, gangguan sinyal, misalnya kabel putus, terjadi di jalur sinyal tanpa mengubah kondisi kilang di model.

**14.akhir** (penghubung ke slide 15)

> Untuk merealisasikan sistem ini, kami membandingkan beberapa arsitektur.

Untuk tanya jawab, tidak ada di slide:

- Level 0 dibuat sebelum memilih alternatif, sesuai alur B300 di PPA07 slide 23: spesifikasi, level 0, alternatif dan pemilihan, level 1, lalu perilaku.
- Rentang tiap panah: skenario air laut 6–9 °C, laju gas 100–103%, N₂ ±0,002; gangguan bias ±5%, noise, kabel putus, valve macet; log 10 Hz; status ≤ 1 s.
- Panah abu-abu adalah energi, lingkungan, dan output tambahan. Daya DC maksimal 2 input dan 30 W, suhu ruang 20–30 °C.
- Perkiraan kerugian hanya bahan diskusi, bukan spesifikasi.

## Slide 15. Alternatif dan konsep terpilih

Judul di layar: Konsep Sistem (B300): alternatif dan konsep terpilih  
Waktu: 1:15 (menit 13:55–15:10), 132 kata

**Yang harus tertangkap:** Yang terpilih menang karena sinyal analognya, dan justru pengaruh sinyal itulah yang ingin diukur.

**15.1** (tunjuk: Baris Simulasi, lalu baris PLC)

> Kami membandingkan lima arsitektur, dan syarat gugur diperiksa terlebih dahulu. Simulasi di satu komputer gugur karena tidak melibatkan perancangan perangkat keras. PLC paling mendekati kondisi industri, tetapi melewati anggaran.

**15.2** (tunjuk: Baris Bobot)

> Tiga arsitektur yang tersisa dinilai dengan enam kriteria, dengan bobot terbesar pada akurasi model, diikuti sinyal fisik.

**15.3** (tunjuk: Baris hijau, sampai skor 4,20)

> Arsitektur yang terpilih adalah dua board dengan sinyal analog dan digital, dengan skor 4,20. Dua board yang hanya digital mendapat 3,60, sedangkan satu board mendapat 3,24.

**15.4** (tunjuk: Kotak kanan bawah)

> Jika setiap bobot diubah 20 persen, arsitektur ini tetap teratas. Pembedanya memang sinyal analog, karena tanpa bobot sinyal fisik, dua pilihan teratas menjadi seri.

**15.5** (tunjuk: Kotak hijau)

> Pengaruh sinyal inilah yang ingin kami ukur. Oleh karena itu, kami memilih dua embedded board yang terhubung melalui sinyal analog.

**15.akhir** (penghubung ke slide 16)

> Berikut arsitektur alat uji yang terpilih.

Untuk tanya jawab, tidak ada di slide:

- Metodenya matriks keputusan berbobot. Alternatif yang gugur tidak diberi skor.
- Syarat gugur: G1 bukan perangkat lunak murni di PC, G2 anggaran tunai ≤ Rp1,5 juta, G3 berjalan tanpa laptop.
- Kriteria: K1 efek sinyal fisik, K2 ketepatan waktu, K3 akurasi model, K4 operasi mandiri, K5 aspek fisik, K6 kinerja kendali.
- Skala: 5 memenuhi kolom Ideal, 4 memenuhi TA dengan cadangan, 3 memenuhi TA, 2 hampir memenuhi TA, 1 tidak memenuhi.
- Sensitivitas: bobot K1 dipotong setengah menghasilkan 4,11 lawan 3,78; tanpa K1 keduanya 4,00.
- Bobot kriteria terbesar: akurasi model 0,28, lalu sinyal fisik 0,20. Simulasi di satu komputer juga memerlukan laptop.

## Slide 16. Arsitektur dan antarmuka

Judul di layar: Arsitektur Sistem (B300): subsistem dan antarmuka  
Waktu: 1:25 (menit 15:10–16:35), 156 kata

**Yang harus tertangkap:** Dua board bertukar sinyal lewat jalur analog, dan gangguan disuntikkan di jalur itu.

**16.1** (tunjuk: Board kilang)

> Di sebelah kiri terdapat board model kilang, M2, yang menghitung keadaan kilang secara dinamik setiap 50 milidetik.

**16.2** (tunjuk: Board pengendali)

> Di sebelah kanan terdapat board pengendali, M3, yang menghitung SOC setiap satu detik dan memperbarui lima loop PI setiap 100 milidetik.

**16.3** (tunjuk: Kotak merah, ikuti panah dari kiri ke kanan)

> Kedua board berkomunikasi melalui jalur analog dan digital. Jalur analog direalisasikan melalui rantai sinyal fisik M4, yang membawa empat sinyal pengukuran dari M2 ke M3 dan dua sinyal perintah ke arah sebaliknya. Nilai digital dikonversi menjadi tegangan melalui DAC dan buffer, melewati kabel satu meter dan filter, lalu dibaca kembali oleh ADC. Di jalur inilah pengaruh noise dan error sinyal fisik dapat kami ukur.

**16.4** (tunjuk: Link digital)

> Data lainnya dikirim melalui UART.

**16.5** (tunjuk: Panel gangguan)

> Terakhir, panel gangguan M5 memungkinkan pemberian bias, noise, kabel putus, dan valve macet. Bias dan kabel putus direalisasikan secara hardware, sedangkan noise tambahan dan valve macet secara software. Posisi sakelar dicatat agar waktu pemberian gangguan dan respons pengendali dapat dianalisis dari rekaman hasil uji.

**16.akhir** (penghubung ke slide 17)

> Berikutnya, fungsi setiap modul.

Untuk tanya jawab, tidak ada di slide:

- Rantai sinyal ukur: DAC → buffer → kabel twisted pair 1 m → filter RC → ADC. Jalur perintah berjalan ke arah sebaliknya.
- Bias dan kabel putus terjadi pada tegangannya, sedangkan noise dan valve macet ditambahkan lewat program.
- Frame digital: D1 ukur, D2 perintah, D3 konfigurasi, D4 log (Lampiran K).
- Catu daya: 19 V untuk board kilang dan 5 V untuk board pengendali. Batas sistemnya sama dengan level 0. Perjalanan satu sinyal antarmodul ada di Lampiran Q.
- Isi file konfigurasi: matriks H, setpoint cs, daerah operasi, batas, setelan PI, dan rasio. Ukuran filenya ada di Lampiran C10.
- Rotary knob dan soket USB-A adalah tambahan setelah B300. Knob tersambung ke board pengendali: diputar untuk memilih, ditekan untuk konfirmasi. Gunanya memilih file konfigurasi dan, saat MANUAL, memilih perintah serta mengubah nilainya.

## Slide 17. Fungsi, masukan, dan luaran modul

Judul di layar: Dekomposisi Sistem (B300): fungsi, masukan, dan luaran modul  
Waktu: 1:00 (menit 16:35–17:35), 104 kata

**Yang harus tertangkap:** Setiap modul punya satu tugas, dan pembagian hardware dan software punya alasan.

**17.1** (tunjuk: Seluruh tabel, lalu baris M1)

> Pada slide ini kami merinci input, fungsi, output, serta realisasi setiap modul. M1 merupakan enclosure yang melindungi modul dan membuang panas.

**17.2** (tunjuk: Baris M2, lalu M3)

> M2 menghitung model kilang, sedangkan M3 memproses data, menghitung SOC, dan mengelola mode. Fungsi keduanya direalisasikan secara software agar model kilang dan struktur kendali mudah dimodifikasi.

**17.3** (tunjuk: Baris merah, M4)

> M4 direalisasikan secara hardware agar error fisik pada rantai sinyal dapat diukur.

**17.4** (tunjuk: Baris M5)

> Pada M5, bias dan kabel putus direalisasikan secara hardware, sedangkan noise tambahan dan valve macet secara software.

**17.5** (tunjuk: Baris M6)

> M6 mendistribusikan dan mengamankan daya.

**17.6** (tunjuk: Tabel bawah: dua baris analog, lalu dua baris digital)

> Antarmukanya terdiri atas enam sinyal analog dengan rentang 0 hingga 3 volt, sedangkan data lainnya dikirim secara digital.

**17.akhir** (penghubung ke slide 18)

> Berikutnya, perhitungan di board pengendali.

Bila waktu mepet, lewati 17.4.

Untuk tanya jawab, tidak ada di slide:

- Enam modulnya: M1 enclosure, M2 board kilang, M3 board pengendali, M4 rantai sinyal, M5 panel gangguan, dan M6 daya. Contoh perjalanan satu sinyal ada di Lampiran Q.
- Coupling rendah: M2 dan M3 hanya bertukar data lewat rantai sinyal dan empat jenis frame, D1 sampai D4. Karena itu, masing-masing dapat diuji sendiri dengan stub.
- Cohesion tinggi: tiap modul memegang satu tugas. Contohnya, hitungan model hanya ada di M2, dan keputusan mode hanya ada di M3.
- Isi dan waktu tiap frame ada di Lampiran K, dan daftar sinyalnya di Lampiran C10.

## Slide 18. Algoritma kendali di board pengendali

Judul di layar: Cara Kerja Sistem (B300): algoritma board pengendali (M3)  
Waktu: 1:15 (menit 17:35–18:50), 140 kata

**Yang harus tertangkap:** 17 pengukuran digabung menjadi 4 variabel, dan 12 perintah terbagi menjadi 5, 3, dan 4.

**18.1** (tunjuk: Kotak pertama)

> Sistem kami menggunakan 17 pengukuran yang dinotasikan sebagai y, terdiri atas tiga suhu gas, tujuh tekanan, empat laju alir, dan tiga suhu kompresor.

**18.2** (tunjuk: Kotak kedua)

> Dengan matriks pembobotan H, pengukuran tersebut digabungkan menjadi empat variabel terkendali, c₁ hingga c₄.

**18.3** (tunjuk: Angka 5, 3, lalu 4)

> Dari dua belas perintah kendali, lima digunakan untuk menjaga suhu LNG dan empat superheat. Tiga lainnya menjaga batas daya dan tekanan peralatan yang aktif pada kondisi optimum. Dengan demikian, tersisa empat derajat kebebasan yang dimanfaatkan SOC untuk mendekatkan operasi kilang ke optimum.

**18.4** (tunjuk: Grafik: titik 6, lalu geser ke titik 17)

> Mengapa menggunakan 17 pengukuran, padahal enam sudah cukup baik? Seperti terlihat pada Lampiran V, kombinasi enam pengukuran terbaik berubah tergantung asumsi noise yang digunakan. Oleh karena karakteristik noise aktual kilang belum diketahui, kami menggunakan seluruh 17 pengukuran dan menentukan kontribusi masing-masing melalui matriks H.

**18.akhir** (penghubung ke slide 19)

> SOC ini bekerja pada salah satu mode alat, yaitu AUTO. Berikut semua modenya.

Untuk tanya jawab, tidak ada di slide:

- Superheat adalah selisih suhu uap di atas titik jenuhnya, yang dijaga supaya cairan tidak masuk kompresor. Dua belas dikurangi lima dan tiga menyisakan empat derajat kebebasan.
- Rincian 17 pengukuran: 3 suhu gas, 7 tekanan, 4 laju alir, dan 3 suhu kompresor.
- Tiga batas yang selalu aktif: daya motor LR, tekanan kondensor PR, dan tekanan keluar SR.
- Angka grafik dengan noise studi LNG: 4,36 USD/jam untuk 6 pengukuran, dan 2,16 untuk 17. Dengan noise transmitter industri, 17 pengukuran memberi 0,18 USD/jam.
- Pasangan c dengan kompresornya baru dihitung pada satu titik operasi, dan diverifikasi di B400 (Lampiran X).
- Jangan mengatakan 17 diperiksa terhadap data kilang. Cukup katakan rencana ini sudah dibahas dengan pembimbing industri.

## Slide 19. Mode kerja alat uji

Judul di layar: Cara Kerja Sistem (B300): mode kerja alat uji  
Waktu: 1:20 (menit 18:50–20:10), 143 kata

**Yang harus tertangkap:** Alat selalu berada di satu dari lima mode, dan tidak kembali ke AUTO sendiri setelah gangguan.

**19.1** (tunjuk: INIT)

> Cara kerja alat kami bagi menjadi lima mode. Saat dinyalakan, alat masuk INIT untuk memeriksa dua hal: hash file konfigurasi harus cocok, dan keenam saluran analog harus lulus kalibrasi.

**19.2** (tunjuk: MANUAL, lalu AUTO)

> Setelah itu, alat masuk MANUAL. Di sini, pengguna yang menentukan perintah ke model kilang. Jika data valid dan tombol mode ditekan, alat masuk AUTO. Di AUTO, SOC dan PI menghitung perintah secara otomatis saat kondisi kilang berubah.

**19.3** (tunjuk: Panah turun dari AUTO, lalu BACKUP)

> Jika data terlalu lama, rusak, atau di luar rentang, alat masuk BACKUP dalam 300 milidetik dan menahan perintah valid terakhir.

**19.4** (tunjuk: Panah miring ke MANUAL, lalu panah ke FAULT)

> Jika data kembali valid selama 2 detik dan pengguna menekan konfirmasi, alat kembali ke MANUAL. Jika tidak, setelah 10 detik alat masuk FAULT.

**19.5** (tunjuk: FAULT, lalu panah reset ke INIT)

> Dari mode apa pun, alat juga masuk FAULT jika hash berubah, board terlalu panas, atau programnya macet. Untuk keluar dari FAULT, alat harus di-reset dan mulai lagi dari INIT.

**19.akhir** (penghubung ke slide 20)

> Selanjutnya, pemilihan komponennya.

Untuk tanya jawab, tidak ada di slide:

- Data disebut tidak valid bila umurnya lebih dari 200 ms, CRC-nya salah, atau nilainya di luar rentang.
- Hash adalah kode pemeriksa isi file. Bila satu nilai saja berubah, kodenya ikut berubah. Di MANUAL, perintahnya dipilih dan diubah dengan rotary knob, tambahan setelah B300.
- Mengapa ada batas 10 detik? Kondisi kilang terus berubah, sementara perintahnya tetap.
- Satu frame dengan CRC salah? Di PoC, alat langsung masuk BACKUP. Frame rusak itu dibuang, dan frame berikutnya ikut ditolak karena nomornya melompat, sesuai aturan B300. Umur data pun melewati 200 ms. Untuk B400 kami usulkan frame yang nomornya melompat tetap dipakai dan dicatat (Lampiran C10).
- Konfigurasi valid berarti kode hash-nya cocok.
- Tanpa lonjakan karena PI mengikuti output manual (tracking).
- Masuk FAULT dari mode apa pun: hash berubah, kalibrasi gagal, watchdog, tenggat hitungan model terlewat tiga kali berturut-turut, atau suhu board berlebih. Output tiap sinyalnya ada di Lampiran AJ.
- Diagram alir perangkat lunaknya ada di Lampiran C7 dan C8, sedangkan urutan satu siklus kendali di C9.
- Apa yang diperiksa saat INIT? Hash file di kedua board, isi file, lalu kalibrasi 11 titik. Batas angka kalibrasinya belum ditetapkan di B300 dan baru ditetapkan di B400 (Lampiran AR).

## Slide 20. Pemilihan board dan konverter

Judul di layar: Dekomposisi Sistem (B300): pemilihan board dan konverter  
Waktu: 1:15 (menit 20:10–21:25), 142 kata

**Yang harus tertangkap:** Jetson masih bersyarat, dan konverter bawaan ESP32 tidak cukup teliti.

**20.1** (tunjuk: Baris hijau Jetson, lalu catatan merah)

> Untuk board kilang, kami memilih Jetson Orin Nano dengan skor 4,38. Prioritas penilaiannya ada di akurasi dalam menjalankan model kilang dan ketepatan waktu. Pilihan ini masih bersyarat sampai waktu hitung modelnya kami ukur di awal B400.

**20.2** (tunjuk: Baris hijau ESP32)

> Untuk board pengendali, kami memilih ESP32-DevKitC V4 dengan skor 4,49. Prioritas penilaiannya ada di ketepatan waktu dan jumlah pin input-output.

**20.3** (tunjuk: ADC bawaan, lalu DAC bawaan)

> Untuk konverter, kami tidak menggunakan ADC dan DAC bawaan ESP32. Setelah kami cek di datasheet, error ADC dan resolusi DAC-nya tidak memenuhi spesifikasi.

**20.4** (tunjuk: Dua baris hijau: ADS1115, lalu MCP4725)

> Karena itu, kami menggunakan ADC eksternal ADS1115 dan DAC eksternal MCP4725. Berdasarkan datasheet, resolusi keduanya memenuhi spesifikasi 08. Untuk error total di spesifikasi 07, MCP4725 perlu dikalibrasi 11 titik.

**20.akhir** (penghubung ke slide 21)

> Hasil hitungannya ada di slide berikut.

Untuk tanya jawab, tidak ada di slide:

- Error ADC bawaan sekitar 2,6%, sedangkan batas S07 hanya 1%. Resolusi DAC bawaan 0,43%, sedangkan batas S08 0,05%.
- Raspberry Pi 3B dipakai hanya bila lulus S01, yaitu waktu hitung ≤ 10% dari periode model. ESP32 gugur sebagai board kilang karena memorinya tidak cukup.
- Kriteria board: B0 akurasi model dinamik penuh, B1 periode model dan scan, B2 daya, B3 waktu nyala, B4 file konfigurasi, rekaman, dan ponsel, B5 jumlah pin input dan output, B6 ukuran.
- MCP4725 dipakai satu modul per sinyal. Error-nya sampai ±2% sebelum kalibrasi, sehingga kalibrasi 11 titik wajib dijalankan tiap kali alat dinyalakan.
- Harga dan pembanding board ada di Lampiran AM.

## Slide 21. Verifikasi desain sebelum beli

Judul di layar: Verifikasi Desain (B300): anggaran error, latensi, daya, dan suhu  
Waktu: 1:20 (menit 21:25–22:45), 142 kata

**Yang harus tertangkap:** Desainnya sudah dihitung sebelum membeli komponen, dan hitungannya mengubah desain.

**21.1** (tunjuk: Baris Jumlah, 0,11%)

> Sebelum membeli komponen, kami menghitung dulu apakah desain ini memenuhi spesifikasi. Ada empat hal yang kami periksa, yaitu error, latensi, daya, dan suhu. Untuk error saluran ukur, kami menjumlahkan semua sumber error dari DAC sampai ADC. Hasilnya 0,11 persen, sedangkan batasnya 1 persen.

**21.2** (tunjuk: Baris merah, Drift VDD)

> Error terbesar berasal dari drift tegangan catu, karena tegangan ini menjadi referensi DAC.

**21.3** (tunjuk: Baris Jumlah, 11,1 ms)

> Untuk latensi, waktu dari data mulai dikirim sampai perintah keluar sekitar 11,1 milidetik, dengan batas 100 milidetik.

**21.4** (tunjuk: Kotak hijau, 26,0 W)

> Untuk daya, maksimumnya 26 watt, masih di bawah batas 30 watt.

**21.5** (tunjuk: Kotak merah, 18 K)

> Yang belum memenuhi batas adalah suhu. Tanpa kipas, suhu di dalam enclosure naik sekitar 18 kelvin, sedangkan batasnya 15 kelvin. Karena itu, kami memasukkan kipas ke desain.

**21.6** (tunjuk: Kalimat bawah)

> Semua angka ini masih hasil hitungan, jadi tetap perlu kami buktikan lewat pengukuran di B400.

**21.akhir** (penghubung ke slide 22)

> Berikutnya, daftar komponen dan biayanya.

Bila waktu mepet, lewati 21.2.

Untuk tanya jawab, tidak ada di slide:

- Tulis DAC lewat I2C, 0,5 ms (penjelasan Anda): misalkan hasil perhitungan pengendali pada ESP32 perlu direpresentasikan sebagai tegangan analog 1,65 V. Karena MCP4725 merupakan DAC 12-bit dengan tegangan referensi 3,3 V, ESP32 menghitung kode digitalnya, yaitu (1,65/3,3) × 4096 = 2048. Kode itu dikirim ke DAC melalui I2C dalam tiga byte: byte pertama berisi alamat DAC dan bit perintah write, byte kedua berisi empat bit konfigurasi dan empat bit pertama kode DAC, byte ketiga berisi delapan bit sisanya. Setelah setiap byte, DAC memberikan satu bit ACK sebagai tanda data telah diterima. Dengan demikian, satu transaksi fast write memerlukan 3 × (8 + 1) = 27 clock cycle. Dengan asumsi clock I2C 400 kHz, waktunya 27/400.000 = 67,5 mikrodetik, dan dua DAC membutuhkan sekitar 135 mikrodetik. Kami mengalokasikan 0,5 milidetik untuk waktu transmisi dan overhead, dan alokasi ini masih harus diverifikasi melalui pengukuran perangkat keras.
- Error saluran 3,24 mV dari rentang 3,0 V. Bila ketidakpastian multimeter ikut dihitung, menjadi 4,94 mV atau 0,16%, sehingga cadangannya sekitar enam kali. Arti error dalam kelvin ada di Lampiran AH.
- Kolom Ideal 0,1% (3 mV) belum tercapai, terutama karena drift catu 1,50 mV. Bila kalibrasi tidak mengurangi INL sama sekali, error-nya 14,32 mV, masih di bawah batas TA 30 mV (Lampiran AK).
- Latensi dihitung sejak frame D1 mulai dikirim. Sejak frame valid diterima, angkanya 8,5 ms.
- Umur frame diperiksa tiap 10 ms, sehingga dua frame yang hilang membawa alat ke BACKUP dalam ≤ 220 ms.
- Kabel analog putus: jawab apa adanya. Dengan nilai komponen awal baru terbaca setelah sekitar 1,8–2,4 s, belum memenuhi S06, dan usulan perbaikannya untuk B400 ada di Lampiran AJ.
- Tunda jalur ukur total sekitar 133 ms, atau 47% dari tunda loop terkecil, sehingga PI disetel dengan tunda ditambah 0,13 s.
- Dari mana angka latensi? Frame D1 2,6 ms dan D2 1,5 ms dihitung dari ukuran frame dan baud rate. CRC 0,5 ms, SOC dan PI 5 ms, DAC 0,5 ms, dan jitter 1 ms adalah anggaran. Hitungannya ada di Lampiran AO.

## Slide 22. Daftar komponen dan biaya

Judul di layar: Dekomposisi Sistem (B300): daftar komponen dan biaya  
Waktu: 0:55 (menit 22:45–23:40), 97 kata

**Yang harus tertangkap:** Nilai sistem sekitar 12,9 juta, sedangkan anggaran tunainya di bawah 1,5 juta.

**22.1** (tunjuk: Baris Nilai seluruh sistem)

> Nilai seluruh komponen alat ini sekitar 12,9 juta rupiah.

**22.2** (tunjuk: Dua baris pertama)

> Bagian terbesarnya adalah Jetson, yaitu 11,65 juta. Jetson dan ESP32 sudah tersedia, sehingga tidak masuk anggaran tunai.

**22.3** (tunjuk: Baris hijau)

> Di B300, anggaran tunainya Rp1.247.500, sudah termasuk kontingensi 10 persen.

**22.4** (tunjuk: Dua baris di bawah baris hijau)

> Setelah B300, kami menambahkan rotary knob dan soket USB.

**22.5** (tunjuk: Kalimat paling bawah)

> Dengan tambahan ini dan harga 30 Desember, anggarannya sekitar 1,48 juta, masih di bawah batas 1,5 juta.

**22.akhir** (penghubung ke slide 23)

> Sebelum rencana pengerjaan, saya tunjukkan keterkaitan ketiga dokumen kami.

Untuk tanya jawab, tidak ada di slide:

- Komponen yang dibeli Rp1.134.000, ditambah kontingensi Rp113.500. Harga dan tautan toko tiap komponen ada di Lampiran O.
- Hitungan 1,48 juta: subtotal harga 30 Des. Rp1.286.172, ditambah modul rotary encoder Rp21.000 dan kabel USB-A Rp38.000, lalu kontingensi 10%, hasilnya Rp1.479.689. Sisa dari batas sekitar 20 ribu. Kabel USB dihitung sebelum diskon; halaman tokonya menampilkan Rp13.000 pada 2 Jan.
- Rotary knob adalah kenop putar yang juga bisa ditekan. Komponennya rotary encoder, yang mengirim arah putaran sebagai dua sinyal biner. Ini tambahan setelah B300 ditandatangani, dan spesifikasinya tidak berubah.
- Bila harga PCB menjadi dua kali lipat, batas 1,5 juta terlewati, sehingga rantai sinyal dan panel gangguan digabung dalam satu PCB.
- Pemilihan kedua board memakai kriteria teknis di slide 20. Ketersediaannya tidak diberi skor.
- Harga kedua board dibaca 30 Des., harga komponen lain 19 Des. Harga Jaya Plaza adalah perkiraan dan dipastikan saat memesan. Logic analyzer dipinjam dari lab.
- B300 menyebut Rp37,41 juta. Itu total sumber daya dari B100, termasuk jam kerja tim dan board yang dinilai dalam rupiah. Uang yang dibelanjakan hanya anggaran tunai di slide ini.

## Slide 23. Matriks ketertelusuran

Judul di layar: Keterkaitan B100, B200, dan B300: matriks ketertelusuran  
Waktu: 0:40 (menit 23:40–24:20), 75 kata

**Yang harus tertangkap:** Baca satu baris saja sebagai contoh, dari kiri ke kanan.

**23.1** (tunjuk: Judul kolom, dari kiri ke kanan)

> B100 menjawab mengapa alat uji diperlukan, B200 menjawab apa yang harus dicapai, dan B300 menjawab bagaimana alatnya dirancang.

**23.2** (tunjuk: Baris merah)

> Sebagai contoh, kebutuhan perintah tepat waktu diturunkan menjadi delapan spesifikasi di B200, salah satunya latensi maksimal 100 milidetik. Di B300, kebutuhan ini dijawab dengan siklus kendali 100 milidetik.

**23.3** (tunjuk: Kalimat di bawah tabel)

> Dengan demikian, setiap spesifikasi memiliki asal yang jelas dan rencana uji di B500.

**23.akhir** (penghubung ke slide 24)

> Sebelum alatnya dirakit, cara kerjanya kami coba terlebih dahulu melalui PoC.

Untuk tanya jawab, tidak ada di slide:

- Bila penguji menyebut satu nomor spesifikasi, cari di kolom tengah untuk asalnya, lalu buka C1–C6 untuk rinciannya.
- Rantai lengkapnya: masalah P1–P5 → tujuan O1–O5 → kebutuhan N1–N5 → fungsi F1–F5 → S01–S45 → modul M1–M6 → uji T-S01 sampai T-S45.
- Jumlahnya 9 + 11 + 8 + 5 + 7, ditambah 5 dari batasan proyek, sehingga 45.

## Slide 24. PoC: simulasi alat uji

Judul di layar: Proof of Concept (PoC): simulasi alat uji  
Waktu: 0:50 (menit 24:20–25:10), 86 kata

**Yang harus tertangkap:** Katakan sejak awal: PoC ini seluruhnya simulasi.

**24.1** (tunjuk: Gambar alat)

> Ini adalah Proof of Concept atau PoC kami. Perlu saya tekankan bahwa PoC ini seluruhnya simulasi. Gambar ini tangkapan layar, bukan foto alat.

**24.2** (tunjuk: Tabel kanan)

> Di dalamnya berjalan model dinamik kilang dan program pengendali yang sama dengan program untuk ESP32. Sinyal, mode, dan gangguannya ikut ditirukan.

**24.3** (tunjuk: Kotak hijau)

> Dalam simulasi, urutan mode dan pengamannya sudah berjalan sesuai rancangan.

**24.4** (tunjuk: Kotak merah)

> Yang belum terbukti adalah error sinyal analog, waktu hitung di board kilang, dan kestabilan UART, yang akan kami ukur pada perangkat keras di awal B400.

**24.akhir** (penghubung ke slide 25)

> Berikut empat fitur utamanya.

Untuk tanya jawab, tidak ada di slide:

- Urutan pakainya di simulasi: isi formulir konfigurasi, simpan ke USB, pasang di dinding kanan, pilih file dengan knob, tunggu INIT selesai memeriksa, atur perintah di MANUAL, lalu pindah ke AUTO. Knob dan soket USB adalah tambahan setelah B300.
- Mengapa simulasi? Pedoman subbab 2 menyebut hasil B100 sampai B300 berupa prototipe awal atau setidaknya simulasi total. Perangkat keras dikerjakan di B400.
- Program pengendalinya satu kode C. Di PoC kode itu dijalankan di browser, dan kode yang sama disiapkan untuk ESP32. Kodenya belum dicoba di ESP32 fisik.
- Sembilan kombinasi itu mencakup laju gas 97–103% dan air laut 3–9 °C. Semuanya berakhir di dalam batas, dengan kerugian 109–158 USD/jam terhadap optimum menurut simulasi.
- Batasnya sempat terlewati saat peralihan. Pada tujuh dari sembilan kombinasi, ΔT terkecil sempat di bawah 2 K selama 2 sampai 53 menit, paling lama pada gas 103% dengan air laut 9 °C. Gangguannya diberikan sekaligus, dan laju perubahan setpoint masih perlu disetel.
- Uji awal perangkat keras, setup, dan kriteria lulusnya ada di Lampiran C14, slide 48.

## Slide 25. PoC: empat fitur utama

Judul di layar: Proof of Concept (PoC): empat fitur utama  
Waktu: 0:40 (menit 25:10–25:50), 70 kata

**Yang harus tertangkap:** Tunjuk gambarnya satu per satu, lalu sebut akibatnya.

**25.1** (tunjuk: Gambar 1, lalu gambar 2)

> Jika kabel suhu LNG dicabut, pengendali masuk BACKUP dan menahan perintah terakhir. Jika sinyalnya tidak kembali, setelah 10 detik alat masuk FAULT.

**25.2** (tunjuk: Gambar 3, garis biru dan oranye)

> Jika sensornya bias, suhu yang terbaca tampak normal, padahal suhu sebenarnya turun sekitar 1 kelvin.

**25.3** (tunjuk: Gambar 4, garis biru dan oranye)

> Jika gas naik 1,5 persen, operasi dengan SOC kembali stabil di dalam batas. Sedangkan tanpa SOC, batas selisih suhunya dilanggar.

**25.akhir** (penghubung ke slide 26)

> Simulasi alat ini akan saya tunjukkan langsung nanti. Berikut jadwal pengerjaannya.

Untuk tanya jawab, tidak ada di slide:

- Gambar 3: bias +5% rentang sama dengan 1 K. Pengendali mengejar suhu yang terbaca, sehingga suhu sebenarnya turun dari −155,4 ke sekitar −156,4 °C.
- Gambar 4: setelah 40 menit, ΔT terkecil 3,27 K dengan SOC dan 1,13 K tanpa SOC, sedangkan batasnya 2 K. Kerugiannya sekitar 135 USD/jam dengan SOC. Kerugian tanpa SOC tidak dibandingkan karena batasnya dilanggar.
- Tanpa SOC berarti semua perintah selain loop suhu LNG ditahan pada nilai awal.
- Untuk perubahan gas saja, perintah yang mengikuti laju gas hasilnya hampir sama dengan SOC. Kelebihan SOC terlihat saat gangguannya tidak diukur langsung, misalnya suhu air laut.

## Slide 26. Jadwal: Gantt chart dan kurva S

Judul di layar: Rencana Pengerjaan: Gantt chart dan kurva S sampai EE Days  
Waktu: 0:55 (menit 25:50–26:45), 96 kata

**Yang harus tertangkap:** Mulai 18 Januari, kuliah 1 Februari, Monev B400 sekitar UTS, dan EE Days sekitar akhir Juni.

**26.1** (tunjuk: Kolom P1 dan P2)

> Pekerjaan dimulai 18 Januari, sedangkan kuliah dimulai 1 Februari.

**26.2** (tunjuk: Jalur perangkat keras: uji rantai sinyal, lalu PCB)

> Batang merah menunjukkan pekerjaan dengan kelonggaran maksimal satu minggu. Jalur pertama adalah perangkat keras, dari uji rantai sinyal sampai PCB.

**26.3** (tunjuk: Jalur model: uji board kilang, lalu perangkat lunaknya)

> Jalur kedua adalah model kilang dan perangkat lunaknya. Keduanya bertemu pada tahap integrasi.

**26.4** (tunjuk: Wajik merah W8, W14, lalu kolom Juni)

> Monev B400 kami rencanakan di sekitar UTS, Monev B500 di W14, dan sidang di EE Days kami perkirakan sekitar akhir Juni.

**26.5** (tunjuk: Garis hijau, titik 71% lalu 96%)

> Garis hijau adalah kurva S, yaitu rencana kemajuan kumulatif, sebesar 71 persen di W8 dan 96 persen di W14.

**26.akhir** (penghubung ke slide 27)

> Jadwal ini tetap memiliki risiko.

Bila waktu mepet, lewati 26.5.

Untuk tanya jawab, tidak ada di slide:

- Kalender ITB: kuliah mulai 1 Feb., libur Idulfitri 10–16 Mar., UTS 29 Mar.–2 Apr. B300 memakai asumsi W1 = 18 Januari. Di sini 18 Januari tetap awal kerja tim, dan W1 mengikuti kalender ITB.
- Pedoman subbab 7.3: Monev B400 minggu 7, Monev B500 minggu 14, B-series minggu 16. Minggu Idulfitri 8–12 Mar. tidak dihitung, sehingga UTS jatuh di W8. Dokumen B400 selesai di W6, jadi siap bila Monev diadakan di W7. Tanggal resminya menunggu jadwal Prodi.
- EE Days 2025 berlangsung 23–26 Juni dan 2026 berlangsung 23–25 Juni. Tanggal 2027 belum diumumkan.
- PCB dipesan 4 Februari, sebelum libur Imlek, dan paling lambat 12 Februari. Integrasi selesai 5 Maret, sebelum Nyepi dan Idulfitri. Jaringan pekerjaan dan jalur kritisnya ada di Lampiran AP.
- Rincian pekerjaan beserta penanggung jawab dan kelonggarannya ada di Lampiran C15 dan C16. Kurva S dihitung dari beban kerja tiap tugas, totalnya 720 jam-orang. Ini rencana, bukan capaian.

## Slide 27. Risiko dan batas produk

Judul di layar: Rencana Pengerjaan: risiko proyek dan batas produk  
Waktu: 0:55 (menit 26:45–27:40), 93 kata

**Yang harus tertangkap:** Sebutkan tiga risiko teratas beserta tindakannya, lalu batas produknya.

**27.1** (tunjuk: Baris pertama, nilai 20)

> Risiko terbesar adalah model dinamik, dengan nilai 20 dari 25 menurut penilaian kami. Oleh karena itu, model diuji dulu di laptop, dan lingkupnya dikurangi jika terlalu berat.

**27.2** (tunjuk: Baris kedua, nilai 15)

> Risiko kedua, Jetson mungkin tidak memenuhi batas waktu hitung. Jika terjadi, modelnya akan kami sederhanakan.

**27.3** (tunjuk: Baris ketiga, PCB terlambat)

> Risiko ketiga, PCB terlambat. Jika terjadi, rantai sinyal kami rakit sementara di perfboard, atau PCB berlubang, agar integrasi tetap dapat dimulai.

**27.4** (tunjuk: Tiga kotak Batas produk)

> Terakhir, batas produk kami. Sasarannya teruji di lab. Alat ini tidak tersambung ke kilang dan tidak digunakan untuk keputusan operasi.

**27.akhir** (penghubung ke slide 28)

> Berikutnya, mengapa pengujian ini penting bagi SOC.

Untuk tanya jawab, tidak ada di slide:

- Mitigasi cadangan: periode model 100 ms bila S39 diubah; ADS1115 dibaca terus-menerus dan DAC dibagi ke dua bus I2C.
- Empat risiko lain: masukan user terlambat (9), panas enclosure (8), error DAC (6), dan harga modul naik (4).
- Risiko pada alatnya sendiri ada di DFMEA, Lampiran G. TRL 4 berarti teknologi sudah diuji di lab, dan alat ini tidak bersertifikat.

## Slide 28. Mengapa SOC perlu diuji?

Judul di layar: Mengapa SOC perlu diuji?  
Waktu: 1:15 (menit 27:40–28:55), 133 kata

**Yang harus tertangkap:** Di simulasi ideal SOC hampir sempurna. Error membuatnya menjauh dari optimum, dan error di perangkat keras belum diketahui, jadi harus diukur.

**28.1** (tunjuk: Baris pertama, 0,65)

> Mengapa SOC perlu diuji? Grafik ini menunjukkan seberapa jauh SOC dari biaya operasi terendah, pada kasus terburuk menurut simulasi. Pada simulasi ideal, selisihnya hanya 0,65 dolar per jam. Artinya, SOC hampir mencapai optimum.

**28.2** (tunjuk: Baris 281,4, lalu 417,2)

> Namun, jika suhu LNG diandaikan meleset 0,4 kelvin dan jarak aman dari batas ikut dihitung, selisihnya naik menjadi 281,4 dolar per jam. Jika melesetnya 0,6 kelvin, menjadi 417,2.

**28.3** (tunjuk: Baris merah, tanda tanya)

> Lalu, berapa error sebenarnya di perangkat keras? Kami belum mengetahuinya.

**28.4** (tunjuk: Kotak hijau)

> Oleh karena itu, SOC perlu diuji di perangkat keras. Alat uji kami mengukur error sinyal dan waktu tunda, serta pengaruhnya pada kinerja SOC.

**28.5** (tunjuk: Kalimat paling bawah)

> Perlu saya tekankan bahwa angka ini menunjukkan skala, bukan janji penghematan.

**28.akhir** (penghubung ke slide 29)

> Terakhir, saya rangkum keterkaitan B100, B200, dan B300.

Untuk tanya jawab, tidak ada di slide:

- Apakah ini berarti SOC mahal? Tidak. Angkanya adalah selisih biaya operasi kilang terhadap biaya terendah yang mungkin dicapai, bukan harga SOC atau harga alat uji. Yang menaikkan selisih itu adalah error dan jarak aman, bukan SOC-nya.
- Lalu apa manfaat SOC? Lihat slide 25, gambar 4: saat gas naik 1,5%, operasi dengan SOC berakhir di dalam batas, sedangkan tanpa SOC batasnya dilanggar.
- Dari 281,4 USD/jam, jarak aman (back-off) saja menyumbang 147,9 USD/jam (B200, Lampiran C). Jadi, jangan menyebut seluruhnya akibat error sensor.
- Biaya terendah nominal J* = 18.219,95 USD/jam, terdiri atas bahan bakar 11.663,05 dan CO₂ 6.556,90. Jadi, 281,4 adalah 1,54% dan 417,2 adalah 2,29% dari J*.
- Selisih 0,4 K dan 0,6 K sekitar 136 USD/jam. Bila bertahan 8.000 jam setahun, nilainya sekitar 1,09 juta USD tanpa diskonto (Lampiran AE).
- Komposisi refrigeran: aliran yang tersedia di P&ID tidak menurunkan biaya pada titik nominal. Penghematan 163,25 USD/jam (0,90% J*) memerlukan sumber etana, propana, dan nitrogen tambahan, dan belum dikurangi biaya pengadaannya (Lampiran T).
- Error 0,4 K adalah nilai yang diandaikan, bukan hasil ukur. Dasarnya ada di Lampiran AL.
- Mengapa back-off menambah biaya? Titik termurah ada di batas proses. Supaya batas tidak terlewati, setpoint digeser menjauh, sehingga biayanya naik. Gambarnya ada di Lampiran AQ.

## Slide 29. Kesimpulan

Judul di layar: Kesimpulan: keterkaitan B100, B200, dan B300  
Waktu: 0:55 (menit 28:55–29:50), 96 kata

**Yang harus tertangkap:** Satu kalimat untuk tiap dokumen: mengapa, apa, dan bagaimana.

**29.1** (tunjuk: Kotak B100, mengapa)

> B100 menjelaskan mengapa alat ini diperlukan. Operasi kilang menjauh dari optimum karena kondisinya terus berubah dan pengendalinya tidak sempurna. Sebab pertama kami jawab dengan SOC.

**29.2** (tunjuk: Kotak B200, apa)

> B200 menjelaskan apa yang harus dicapai, yaitu alat uji untuk mengukur pengaruh sebab kedua, dengan 45 spesifikasi dan 19 di antaranya wajib lulus.

**29.3** (tunjuk: Kotak B300, bagaimana)

> B300 menjelaskan bagaimana alatnya dirancang, yaitu dengan dua board yang terhubung melalui sinyal analog. Menurut hitungan, error dan latensinya di dalam batas.

**29.4** (tunjuk: Tabel kanan, dari atas ke bawah)

> Berikutnya, desain ini akan kami buktikan pada perangkat keras, dimulai dari uji awal pada 18 Januari.

**29.akhir** (penghubung ke slide 30)

> Selanjutnya, saya tunjukkan demonstrasinya.

Untuk tanya jawab, tidak ada di slide:

- Hitungan B300: error saluran ukur 0,11% dari batas 1%, dan latensi 11,1 ms dari batas 100 ms.
- Daya 26,0 W dan anggaran tunai Rp1.247.500 juga di dalam batas menurut hitungan.
- Implementasi W1–W8 juga memverifikasi pasangan kendali c dan aturan pindah daerah operasi (Lampiran X dan Lampiran Y).

## Slide 30. Demonstrasi PoC

Judul di layar: Demonstrasi Proof of Concept  
Waktu: 0:20 (menit 29:50–30:10), 35 kata

**Yang harus tertangkap:** Hanya kalimat pengantar. Isi demonya mengikuti panduan demo.

**30.1** (tunjuk: Tulisan di layar)

> Berikut demonstrasi PoC kami. Perlu saya tekankan kembali bahwa semuanya simulasi. Kilangnya berupa model dan rantai sinyalnya ditirukan, sehingga suhu dan daya pada layar berasal dari model.

**30.akhir** (penghubung ke slide 31)

> Demonstrasinya selesai. (Pindah ke slide 32.)

Untuk tanya jawab, tidak ada di slide:

- Demo memakai jatah 15 menit tersendiri, dan waktunya tidak masuk hitungan paparan.
- Bila penguji meminta demo sesudah tanya jawab, lompat ke slide 32 dan kembali ke slide ini nanti.
- Yang dapat dilihat di demo: loop tertutup, perpindahan mode, BACKUP saat kabel putus, serta pembandingan dengan SOC dan tanpa SOC. Yang belum dibuktikan: error sinyal analog, waktu hitung di Jetson, dan link UART.
- Untuk pembandingan SOC, pilih gas 101,5% dengan air laut 6 °C. Pada gangguan yang lebih besar, ΔT sempat di bawah 2 K sebelum pulih, jadi sebutkan hal itu bila penguji memintanya.

## Slide 31. Video demo PoC (cadangan)

Judul di layar: Proof of Concept (PoC): video demonstrasi  
Waktu: cadangan, tidak dihitung

**Yang harus tertangkap:** Video ini hanya dipakai bila demo langsung terkendala.

**31.1** (tunjuk: Video)

> Karena demo langsung terkendala, kami tampilkan rekamannya. Ini simulasi alat uji yang sama dengan yang kami siapkan untuk demo.

**31.akhir** (penghubung ke slide 32)

> Terima kasih. Kami siap menerima pertanyaan.

Untuk tanya jawab, tidak ada di slide:

- Bila demo langsung berjalan, lewati slide ini dan langsung ke slide 32.
- Video sudah disisipkan di file PowerPoint, jadi tidak memerlukan internet. Klik gambarnya untuk memutar. Lamanya sekitar 2 menit, tanpa suara, dan diatur tampil layar penuh.
- Di video, file konfigurasinya memakai setpoint suhu LNG −155,6 °C. Karena itu, saat gas naik 1,5%, kerugian dengan SOC terbaca 142 USD/jam, bukan 135 USD/jam seperti pada setpoint bawaan −155,4 °C. Tanpa SOC, kerugiannya 471 USD/jam dan ΔT terkecilnya 1,2 K. Keduanya benar untuk setpoint masing-masing.

## Slide 32. Penutup

Judul di layar: LNG Control  
Waktu: 0:10 (menit 30:10–30:20), 14 kata

**Yang harus tertangkap:** Slide ini tetap terbuka selama tanya jawab.

**32.1** (tunjuk: Sampul)

> Sekian dari kami. Terima kasih, Pak Rahmat dan Pak Hilton.

**32.akhir** (kalimat terakhir)

> Kami siap menerima pertanyaan.

Untuk tanya jawab, tidak ada di slide:

- Slide berikutnya, slide 33, adalah daftar semua lampiran. Setiap barisnya dapat diklik.
- Dari slide mana pun selain sampul dan demo, tab di bagian atas membuka daftar itu.

# Penjelasan slide cadangan dan lampiran

Dipakai saat tanya jawab. Di slide hanya ada gambar dan poin singkat.

## Slide 34. Waktu alat uji dan sistem kendali

**Enam spesifikasi waktu ini memastikan perintah selalu selesai dihitung sebelum data berikutnya datang.**

Ada dua board dengan tempo yang berbeda. Periode scan loop PI adalah 100 ms, sedangkan c = Hy dihitung tiap 1 s. Mengapa c = Hy lebih lambat? Karena tugasnya memberi setpoint, dan PI butuh waktu untuk mengejar setpoint itu. Jitter adalah variasi periode scan, jadi 100 ms tidak selalu tepat 100 ms. Kata kunci: periode, jitter, latensi. Perlu saya tekankan, satu baris hanya memuat satu besaran dan satu angka supaya lulus atau gagalnya jelas. S01 sampai S36 mengatur perangkat keras, sedangkan S37 sampai S45 mengatur model kilang.

- **Apa beda periode dan latensi?** Periode adalah jarak antara dua scan, yaitu 100 ms. Latensi adalah waktu dari frame ukur valid diterima sampai perintah keluar, dengan batas 100 ms.
- **Mengapa jitter dinilai dengan persentil 99?** Supaya yang dinilai adalah hampir semua scan, bukan rata-ratanya saja. Artinya, 99% scan harus menyimpang paling banyak 10 ms.

## Slide 35. Saluran sinyal

**Saluran sinyal harus jauh lebih teliti daripada gangguan yang akan kita berikan.**

Mengapa error saluran dibatasi 1% rentang? Misalkan pada AI1, rentang −165 sampai −145 °C dipetakan ke tegangan. Satu persennya setara 0,2 K pada suhu LNG. Resolusi 0,05% setara 0,01 K, jadi perubahan kecil masih terbaca. Kata kunci: error berbeda dengan resolusi. Error adalah seberapa jauh bacaan dari nilai sebenarnya, sedangkan resolusi adalah perubahan terkecil yang terbaca. Dari 31 sinyal ukur, minimal empat melewati konversi analog fisik dan sisanya lewat link digital. Semua angka ini adalah target, belum hasil ukur.

- **Mengapa tidak semua 31 sinyal dibuat analog?** Setiap saluran analog menambah DAC, ADC, kabel, dan kalibrasi. Jadi, kami memilih sinyal yang pengaruhnya paling penting, dan alasannya ada di slide 43.
- **Apakah resolusi yang halus berarti akurat?** Tidak. Bacaan bisa sangat halus tetapi tetap bergeser dari nilai sebenarnya, sehingga S07 dan S08 diuji terpisah.

## Slide 36. Kinerja sistem kendali dan injeksi gangguan sinyal

**Kelompok C menilai respons kendali, sedangkan kelompok D menilai kemampuan alat memberi gangguan sinyal.**

Lima loop PI yang dinilai adalah suhu LNG dan empat superheat, yaitu PR1, PR2, LR, dan SR. Setpoint-nya adalah batas proses yang diberi back-off, yaitu jarak aman antara setpoint dan batas. Di atasnya, lapisan c = Hy bekerja tiap 1 s. Overshoot adalah seberapa jauh respons melewati setpoint. Settling time adalah waktu sampai respons menetap di sekitar nilai akhirnya. Perlu saya tekankan, settling time tidak dibatasi dalam detik, tetapi dibandingkan dengan simulasi acuan yang memakai PI yang sama. Dengan demikian, yang terlihat adalah pengaruh perangkat kerasnya.

- **Mengapa S15 memakai persen, bukan detik?** Setiap loop punya kecepatan alami yang berbeda. Dengan batas 120% dari simulasi acuan, semua loop dinilai dengan aturan yang sama.
- **Apa beda gangguan sinyal dan gangguan proses?** Gangguan sinyal terjadi di jalur elektronik, misalnya bias, noise, kabel putus, dan valve macet. Gangguan proses terjadi di kilang, misalnya perubahan suhu air laut, dan ada di slide 39.
- **Steady-state error dibaca di mana?** Di nilai proses pada model, bukan hasil baca ADC. Itu diatur oleh S40.

## Slide 37. Pengoperasian dan rekaman data

**Setiap hasil uji harus bisa diulang hanya dari rekamannya.**

Apa yang wajib ada di rekaman? Ada lima: hash konfigurasi, skenario, CV dan MV 10 Hz, event, dan indeks kinerja. Hash adalah sidik jari file. Kalau isi file berubah sedikit saja, hash-nya ikut berubah, sehingga kita tahu struktur kendali mana yang diuji. Pengguna cukup memuat file konfigurasi baru dalam waktu paling lama 5 menit, tanpa memprogram ulang. Tampilan, kartu petunjuk, dan log memakai Bahasa Indonesia, sedangkan istilah tekniknya bahasa Inggris. Hal ini diperiksa bersama uji S28 oleh orang luar tim.

- **Mengapa pemasangan diuji oleh orang luar tim?** Karena kami sudah hafal alatnya. Orang luar tim menunjukkan apakah kartu petunjuknya benar-benar cukup untuk sampai ke mode AUTO dalam 15 menit.
- **Apa arti selisih antara tiga percobaan ≤ 1% rentang?** CV steady state dari tiga percobaan yang sama dibandingkan dengan rata-ratanya. Selisih terbesarnya tidak boleh melewati 1% rentang, sama dengan batas error saluran ukur.

## Slide 38. Fisik, daya, dan lingkungan

**Alat harus aman, muat di meja lab, dan tidak terlalu panas.**

Tanda bts artinya batasan dari dokumen B100, bukan kebutuhan pengguna yang berbobot. Daya dibatasi 30 W, tegangan tertinggi 20 V DC, dan massa 2,5 kg tanpa adaptor. Mengapa kenaikan suhu dibatasi 15 K? Karena panas memengaruhi board, DAC, dan komponen analog. Alat juga harus tetap memenuhi spesifikasi lainnya pada suhu ruang 20 sampai 30 °C. Kondisi penyimpanan, yaitu −10 sampai 50 °C dengan kelembapan paling tinggi 80% non-condensing, adalah nilai rancangan dan tidak diuji di B500.

- **Apakah spesifikasi suhu sudah terpenuhi?** Belum dengan ventilasi pasif. Menurut hitungan, kenaikannya sekitar 18 K (slide 63), sehingga perlu aliran udara dari kipas, dan hasilnya baru diketahui saat diukur.
- **Mengapa tegangan dibatasi 20 V DC?** Supaya di dalam enclosure hanya ada tegangan rendah. Tegangan listrik PLN diubah di adaptor, dan adaptornya berada di luar.

## Slide 39. Model kilang, kinerja di model, dan gangguan proses

**Kelompok G, H, dan I memeriksa model kilang, kinerja di model, dan rentang gangguan prosesnya.**

Yang paling menarik adalah S42. Misalkan laju gas yang diminta 110%, padahal kapasitas maksimum model hanya sekitar 107,8% pada air laut 9 °C. Apa yang harus dilakukan pengendali? Menurunkan laju gas sampai semua batas terpenuhi, tetapi tetap mencapai minimal 95% kapasitas maksimum. Jadi, pengendali tidak boleh melanggar batas, dan tidak boleh juga terlalu menahan produksi. Perlu saya tekankan, suhu air laut, laju gas, dan nitrogen adalah gangguan. Ketiganya bukan CV ataupun MV. Error terhadap setpoint dibaca dari nilai proses di model.

- **Mengapa permintaannya 110%?** Itu kondisi uji overload yang ditetapkan di dokumen B100. Permintaannya sengaja dibuat melebihi kapasitas supaya terlihat apakah pengendali menjaga batas proses.
- **Mengapa pelanggaran batas harus nol?** Karena itu syarat gugur. S41 berlaku saat tidak ada injeksi gangguan sinyal, jadi tidak ada alasan bagi alat untuk melanggar batas.

## Slide 40. DFD level 2: board pengendali (M3)

**Di dalam board pengendali, data diperiksa dulu, lalu dihitung, lalu dibatasi sebelum menjadi perintah.**

Alurnya dibaca dari kiri ke kanan. Input-nya 31 sinyal ukur, konfigurasi D3, dan tombol mode. Pertama, M3.1 memeriksa CRC, nomor urut, umur, dan rentang data. Kedua, M3.2 mengubah 17 pengukuran menjadi empat nilai c di R1, atau tiga di R2. Ketiga, PI dan selector menghitung perintah. Terakhir, pembatas menjaga perintah tetap di rentangnya dan membatasi perubahannya paling cepat 1% rentang per detik. Hasilnya sekitar 16 perintah, termasuk tiga setpoint rasio. Log dikirim lewat D4 dan disimpan di kartu memori board kilang.

- **Apa itu anti-windup?** Anti-windup adalah cara menahan bagian integral PI saat perintah sudah mentok di batasnya. Tanpa itu, integral terus menumpuk dan pengendali terlambat berbalik arah.
- **Apa yang terjadi bila data tidak valid?** Data itu tidak dipakai. Bila umur data valid terakhir melewati 200 ms, pengelola mode memindahkan alat ke BACKUP.

## Slide 41. Isi modul M2, M4, M5, M6 dan alur program board kilang

**Board kilang mengulang urutan yang sama tiap 50 ms: baca perintah, hitung model, lalu kirim sinyal ukur.**

M2 adalah pengganti kilang. Tiap 50 ms, M2 membaca perintah, menghitung keadaan kilang berikutnya, lalu menulis empat sinyal analog. Frame D1 dikirim tiap 100 ms. M4 adalah rantai sinyal: DAC 12 bit, buffer op-amp, filter RC dengan frekuensi batas 15,9 Hz, lalu ADC 16 bit. M5 memberi gangguan, dan posisi sakelarnya tercatat di log. M6 membagi daya. M4 dan M6 tidak punya mode, sehingga cukup dijelaskan lewat spesifikasi tanpa state diagram. Bila hitungan melewati 50 ms, kejadiannya dicatat. Bila terjadi tiga kali berturut-turut, alat masuk FAULT.

- **Mengapa tiga loop tekanan berada di board kilang?** Karena loop tekanan pc1 sampai pc3 adalah loop yang paling cepat. Pengendali yang diuji cukup memberi setpoint tekanannya.
- **Apa fungsi buffer op-amp?** Supaya rangkaian setelahnya tidak membebani output DAC. Buffer ideal tidak mengubah tegangan, sedangkan buffer sungguhan menambah sedikit offset.

## Slide 42. Urutan kejadian dalam satu siklus kendali 100 ms

**Satu perintah hanya memakan sekitar 11,1 ms dari siklus 100 ms.**

Urutannya begini. D1 dikirim selama 2,6 ms, diperiksa 0,5 ms, lalu c = Hy dan PI mendapat anggaran 5,0 ms. Setelah itu D2 dikirim 1,5 ms, DAC ditulis 0,5 ms, dan ada cadangan jitter 1,0 ms. Jumlahnya 11,1 ms. Sisa waktunya untuk apa? M3 menunggu frame D1 berikutnya, sedangkan M2 tetap menghitung tiap 50 ms. Perlu saya tekankan, angka ini adalah anggaran. Waktu komputasi sebenarnya bisa lebih singkat dan belum diukur.

- **Bagaimana alat tahu bahwa komunikasi putus?** Umur frame diperiksa tiap 10 ms dengan batas 200 ms. Bila dua frame hilang, alat masuk BACKUP dalam paling lama 220 ms, masih di bawah batas 300 ms.
- **Apa yang terjadi bila BACKUP terlalu lama?** Setelah 10 s di BACKUP, alat masuk FAULT, karena perintah yang ditahan sudah tidak sesuai dengan kondisi kilang.

## Slide 43. Daftar sinyal

**Empat sinyal dipilih untuk jalur analog karena pengaruhnya pada biaya dan batas proses paling penting.**

Mengapa hanya empat? Kami menghitung kerugian bila setiap bacaan meleset 1% rentang. Suhu LNG sekitar 48 USD/jam, tekanan discharge PR sekitar 33, dan superheat SR sekitar 8. Yang keempat, daya motor LR, dipilih karena batasnya aktif. Sinyal lainnya lewat UART: D1 membawa 27 pengukuran, sedangkan D2 membawa 14 perintah. D3 membawa konfigurasi dan D4 membawa log. Jadi, totalnya 31 sinyal ukur, yaitu 4 analog dan 27 digital. Dari jumlah itu, 17 dipakai untuk menghitung c, dan semuanya ada di D1.

- **Dari mana angka 48 USD/jam?** Dari shadow price simulasi, yaitu 242,1 USD/jam per K, dikalikan 1% rentang atau 0,2 K. Itu perkiraan di sekitar titik nominal.
- **Mengapa UART dan analog memakai konektor terpisah?** Supaya jalur digital yang cepat berubah tidak berdekatan dengan sinyal analog, dan supaya kabelnya tidak tertukar.
- **Apa itu rotary knob?** Tambahan setelah B300 untuk memilih file konfigurasi: putar untuk memilih, tekan untuk konfirmasi. Sinyalnya dua untuk arah putar dan satu untuk tekan.

## Slide 44. Daya, panas, ukuran, dan massa

**Daya maksimum 26,0 W masih di bawah 30 W, tetapi panasnya tetap perlu aliran udara.**

Hampir semua daya dipakai Jetson, yaitu 25 W dari 26,0 W. Komponen lain sangat kecil. Mengapa panas tetap menjadi masalah? Karena seluruh daya listrik akhirnya menjadi panas di dalam kotak. Bila enclosure tertutup rapat, suhu udaranya naik sekitar 29 K, sehingga gagal S36. Supaya kenaikannya hanya 10 K, perlu aliran udara minimal 8,6 m³/jam. Oleh karena itu, udara masuk dari bawah dan keluar dari atas, lalu PCB ADC dan DAC diletakkan di sisi udara masuk. Adaptor 19 V hanya terbebani 56%. Semua angka ini hasil hitungan.

- **Apa yang terjadi bila board terlalu panas?** Suhunya direkam tiap 1 s. Bila melewati batas atau CPU mengalami throttling, alat masuk FAULT supaya data yang tidak bisa dipercaya tidak dipakai.
- **Mengapa casing-nya plastik ABS, bukan logam?** Supaya sinyal Wi-Fi tetap tembus. Konsekuensinya, panas lebih sulit keluar lewat dinding, sehingga ventilasi menjadi penting.

## Slide 45. Keselamatan, keandalan, dan standar

**Alat aman karena tegangannya rendah, dan kegagalannya dicari sejak perancangan.**

Di dalam enclosure hanya ada 19 V, 5 V, dan 3,3 V DC. Konektornya dibuat berbeda supaya 19 V tidak masuk ke jalur 5 V. Kapan alat disebut gagal? Saat nilainya keluar dari spesifikasi, atau saat terjadi reset atau FAULT yang tidak direncanakan. M2, M3, M4, dan M6 tersusun seri, jadi satu modul gagal berarti alat berhenti. Titik lemahnya adalah kipas, kartu memori, konektor analog, dan adaptor. Standar IEC dipakai sebagai acuan, tetapi alatnya tidak disertifikasi. Perlu saya tekankan, hasil alat ini bukan dasar untuk keputusan operasi kilang.

- **Mengapa kedua board tidak diisolasi secara galvanik?** Keduanya memakai tegangan rendah, kabelnya hanya 1 m, dan ground-nya bertemu di satu titik. Jadi, isolasi sengaja tidak dipakai.
- **Apakah 8 jam operasi membuktikan alat ini andal?** Tidak. S29 hanya demonstrasi bahwa alat sanggup menjalani satu sesi kerja, bukan bukti statistik umur alat.

## Slide 46. Ekonomi dan kemudahan produksi

**Alat ini dibuat satu unit untuk riset, sehingga yang dihitung adalah biaya membuat dan memakainya.**

Biaya dibagi dua. NRE adalah biaya sekali, yaitu waktu merancang dan menguji. Biaya per unit adalah biaya kalau alat yang sama dibuat lagi. Komponen dan board bernilai Rp12.899.000, lalu perakitan 4 jam, sehingga totalnya Rp13.099.000. Pemakaian dua tahun juga murah: listrik sekitar Rp35.000, lalu penggantian kartu memori dan kipas sekitar Rp150.000. Modulnya dipasang di soket, jadi bisa diganti tanpa solder ulang. Sekitar 74% nilai komponen dari anggaran tunai bisa dilepas dan dipakai lagi.

- **Mengapa tidak ada harga jual, BEP, atau NPV?** Karena alat ini hanya dibuat satu unit untuk riset. Menghitung harga jual berarti menebak jumlah pembeli yang belum kami teliti.
- **Apa biaya yang tidak masuk anggaran tunai?** Ruang lab, listrik, dan alat ukur, karena disediakan lab Prodi.

## Slide 47. Rencana uji dan validasi

**Pengujian naik bertahap dari modul, integrasi, sistem, sampai eksperimen inti.**

Mengapa bertahap? Supaya kalau ada masalah, kita tahu asalnya. Saat M3 diuji sendiri, PC berperan sebagai stub yang mengirim frame D1. Eksperimen intinya menggabungkan jenis gangguan, besar bias, dan skenario proses. Setiap kombinasi diuji tiga kali dengan urutan acak. Hasilnya dibandingkan dengan uji tanpa gangguan di perangkat yang sama. Selisih baru dianggap berarti bila lebih dari dua kali keterulangan alat. Bila uji gagal, akar masalahnya dicari, diperbaiki, lalu kelompok uji terkait dijalankan lagi.

- **Mengapa pembandingnya perangkat yang sama?** Supaya perbedaan yang terlihat berasal dari gangguan yang kami berikan. Kalau dibandingkan dengan simulasi PC saja, solver dan perangkat kerasnya juga ikut berbeda.
- **Apakah tiga percobaan cukup?** Cukup untuk melihat keterulangan awal, tetapi selang kepercayaannya masih lebar. Karena itu, jumlahnya dinaikkan menjadi lima bila waktunya cukup.
- **Apakah alat divalidasi di kilang?** Tidak. Alat tidak tersambung ke kilang, sehingga validasi lapangan berada di luar batas TA.

## Slide 48. Uji awal perangkat keras dan kriteria lulus

**Bagian yang paling berisiko diuji lebih dulu sebelum PCB dipesan.**

Yang paling menentukan ada dua, yaitu waktu hitung model di Jetson dan rantai sinyal satu kanal. Mengapa didahulukan? Karena bila salah satunya gagal, rancangan PCB ikut berubah. Waktu hitung harus paling lama 10% dari 50 ms. Error saluran diperiksa pada 11 titik dengan batas 1% rentang. Setelah itu, link UART dijalankan selama 1 jam, lalu satu loop suhu LNG ditutup di perangkat keras. Pada uji itu, kabel sengaja dicabut untuk melihat BACKUP lalu FAULT. Perlu saya tekankan, semua uji perangkat keras ini belum dijalankan.

- **Apa yang dilakukan bila rantai sinyal tidak lulus?** PCB belum dipesan, jadi rangkaiannya masih bisa diubah di board uji tanpa membuang PCB.
- **Kapan uji ini dimulai?** Pada minggu persiapan P1, yaitu mulai 18 Januari 2027. Satu loop tertutup ditargetkan di W2.

## Slide 49. Struktur rincian kerja (WBS)

**WBS membagi kerja menjadi kegiatan yang punya PIC, pendahulu, dan output yang bisa diperiksa.**

Cara membacanya: kolom pendahulu menunjukkan apa yang harus selesai dulu, sedangkan float adalah kelonggaran dalam minggu. Misalkan float 1, artinya kegiatan itu boleh terlambat satu minggu tanpa melewati tenggat. Bobot adalah jam-orang kegiatan dibagi total 720 jam-orang. Porsi terbesar adalah prototipe, yaitu 43,8%. Bennaya memegang rantai sinyal, PCB, dan perangkat lunak pengendali, sedangkan Yoga memegang model dan perangkat lunak board kilang.

- **Berapa yang sudah selesai?** 75 dari 720 jam-orang, yaitu dokumen B200/B300 dan validasi masalah dengan pengguna.
- **Mengapa PCB tidak langsung dikerjakan?** Desain PCB menunggu uji rantai sinyal satu kanal, supaya nilai komponennya sudah diperiksa.

## Slide 50. Struktur rincian kerja (WBS)

**Setelah integrasi di W5, pekerjaan bergeser dari membuat alat ke membuktikan spesifikasinya.**

Integrasi adalah titik temu. Link UART, perangkat lunak M3, perangkat lunak M2, enclosure, dan PCB harus selesai sebelum W5. Verifikasi lalu dibagi dua: kelompok waktu, sinyal, dan model lebih dulu, baru kinerja kendali dan operasi. Mengapa begitu? Karena kinerja kendali baru bermakna kalau salurannya sudah terbukti teliti. Minggu Idulfitri tidak dihitung sebagai minggu kerja. Satu-satunya kegiatan dengan float 0 adalah finalisasi dokumen di W16.

- **Apa risiko terbesar jadwal ini?** Integrasi di W5, karena menunggu lima kegiatan sekaligus dan float-nya hanya satu minggu.
- **Berapa beban kerjanya?** Sekitar 18 jam per orang per minggu dari P1 sampai W16, di atas minimum Pedoman yaitu 15 jam.

## Slide 51. Angka model proses

**Semua angka kilang di presentasi ini berasal dari optimasi steady state pada model proses kami.**

Pada kondisi nominal, biaya minimum J* adalah 18.219,95 USD/jam dengan daya poros 139,52 MW. Dari 16 derajat kebebasan, 12 terpakai oleh active constraint: suhu LNG, empat superheat, tiga batas daya dan tekanan, dan empat batas luas penukar panas. Sisanya empat, dan empat inilah yang diatur lewat c = Hy. Bila hanya ada noise, kerugian SOC rata-rata 0,20 USD/jam. Namun, saat ada back-off dan error ukur, kerugian terburuknya 281,4 USD/jam. Jadi, kualitas pengukuran sangat menentukan.

- **Mengapa 10 dari 33 kasus tidak dipakai?** Kesepuluh kasus itu tidak punya optimum acuan pada perhitungan ini. Tanpa acuan, kerugiannya tidak bisa dihitung.
- **Apakah 281,4 itu hasil Monte Carlo?** Bukan. Setiap kasus memakai satu pola tanda error, dan 281,4 adalah yang terbesar dari 23 kasus. Karena itu, tidak ada selang kepercayaannya.
- **Mengapa kerugian relatif terhadap optimum model?** Karena optimum kilang sebenarnya tidak kita ketahui. Jadi, economic loss di sini adalah selisih terhadap optimum model.
- **Bagaimana daya 139,52 MW menjadi 18.219,95 USD/jam?** Daya dibagi efisiensi motor 0,97 dan turbin gas 0,42, lalu dikali harga gas dan harga CO₂. Hasilnya 11.663,05 USD/jam untuk bahan bakar dan 6.556,90 USD/jam untuk CO₂.

## Slide 52. Asal bobot kebutuhan dan kriteria

**Bobot kriteria diturunkan dari kebutuhan pengguna, bukan ditebak.**

AHP adalah cara membandingkan kebutuhan dua per dua. Misalkan C1 dinilai dua kali lebih penting daripada C2, maka selnya berisi 2, dan sel kebalikannya berisi 1/2. Hasilnya, kinerja kendali mendapat bobot terbesar, yaitu 0,394. Apakah penilaiannya konsisten? Ya, CR-nya 0,002. Bobot kebutuhan itu lalu dijumlahkan dari baris spesifikasi yang dicakup tiap kriteria konsep, kemudian dinormalkan. Kata kunci: bobot kriteria mengikuti kebutuhan. Bobot pemilihan board di slide 20 dihitung dengan cara yang sama.

- **Apakah pemenangnya berubah bila bobotnya diganti?** Bila bobot hanya dihitung dari jumlah baris spesifikasi, A3 tetap teratas dengan skor 4,22.
- **Apa arti CR 0,002?** CR mengukur apakah perbandingannya saling bertentangan. Nilai 0,002 sangat kecil, jadi penilaiannya hampir sepenuhnya konsisten.

## Slide 53. Asal konsep dan perbandingan alternatif

**A3 menang karena hanya dengan link analog fisik pengaruh ADC, kabel, dan jitter bisa dilihat tanpa melewati anggaran.**

Alternatif disusun dari matriks morfologi, yaitu daftar pilihan untuk setiap fungsi, lalu dikembangkan dengan SCAMPER dari A3. A1 menghapus perangkat keras, jadi murah tetapi efek sinyalnya tidak ada. A2 menggabungkan kilang dan pengendali dalam satu board, sehingga keduanya berebut prosesor. A4 memakai PLC yang realistis, tetapi gagal di anggaran. A5 menghapus link analog, sehingga error konversi tidak terlihat. Dengan demikian, A3 dipilih walaupun kabel dan kalibrasinya lebih banyak.

- **Mengapa tidak memakai FPGA?** Menulis model kilang di HDL diperkirakan lebih dari 32 minggu, dan tim tidak punya board-nya.
- **Mengapa tidak memakai 4–20 mA seperti di industri?** Transmitter dan receiver arus menambah biaya dan kalibrasi. Pilihan itu dicadangkan untuk kolom Ideal.
- **Apakah alat ini hal baru?** Tidak kami klaim begitu. Prinsip HIL sudah umum, dan kami menemukan paten US 10.331.804 yang topiknya dekat.

## Slide 54. Tradeoff spesifikasi

**Memperbaiki satu spesifikasi sering memperburuk spesifikasi lain, jadi yang dicari adalah nilai yang cukup.**

Contoh yang paling mudah adalah filter. Kalau frekuensi batasnya diturunkan, noise makin teredam, tetapi sinyalnya makin terlambat. Kami memilih 15,9 Hz dengan konstanta waktu 10 ms. Contoh kedua adalah rerata sampel. Makin banyak sampel dirata-ratakan, error-nya makin kecil, tetapi tundanya bertambah. Dengan 6 sampel, tunda jalur ukur sekitar 0,13 s. Tunda ini ikut dihitung saat PI disetel. Dari semua pasangan, hanya siklus scan dan latensi yang saling menguntungkan: scan lebih cepat juga menurunkan latensi.

- **Mengapa Δt tidak dibuat lebih kecil dari 50 ms?** Δt yang lebih kecil menambah beban CPU dan daya. Nilai 50 ms sudah separuh dari siklus scan 100 ms.
- **Mengapa biasnya hanya 5 posisi?** Supaya besar biasnya pasti dan bisa diulang. Rentang yang lebih lebar membutuhkan sakelar dengan resolusi yang lebih halus.

## Slide 55. Alasan dan sumber spesifikasi

**Setiap angka target punya alasan, dan yang berupa keputusan tim ditulis jujur sebagai keputusan perancangan.**

Contohnya S02. Mengapa 100 ms? Waktu tunda terkecil di model adalah 0,28 s. Scan 100 ms menambah tunda setengah periode, yaitu 0,05 s, atau sekitar 18%. Contoh lain adalah S06. Untuk frame yang hilang, alat masuk BACKUP dalam 220 ms. Untuk kabel analog putus, nilai awal B300 belum memenuhi 300 ms, sehingga usulannya ada di slide 104.

- **Mana angka yang tidak punya sumber luar?** S01, S03, dan S12, misalnya, ditulis sebagai keputusan perancangan. Alasannya tetap ada, yaitu sepersepuluh Δt, sepersepuluh periode scan, dan paling banyak satu frame per 100 s.
- **Dari mana jumlah 31 sinyal di S11?** Dari struktur kendali yang diuji, yaitu 17 pengukuran SOC ditambah 14 sinyal batas.

## Slide 56. Alasan dan sumber spesifikasi

**Target operasi dibuat dari satu sesi kerja lab yang wajar.**

Contohnya S16, yaitu 3 s untuk pindah daerah. Dua detik dipakai untuk konfirmasi supaya noise sesaat tidak memicu perpindahan, lalu sisanya untuk eksekusi. S22 memberi 5 menit untuk mengganti konfigurasi. Mengirim file 4 kB hanya 0,09 s, jadi waktunya habis untuk memilih file, memeriksa hash, dan mengganti mode. S29 meminta 8 jam, yaitu satu hari kerja lab.

- **Mengapa empat jenis gangguan di S19?** Keempatnya adalah kesalahan perangkat yang paling sering disebut di dokumen B100: bias, noise, kabel putus, dan valve macet.
- **Mengapa bias dibatasi ±5%?** Karena itu error sensor terbesar di dokumen B100, setara ±150 mV.

## Slide 57. Alasan dan sumber spesifikasi

**Target fisik mengikuti meja lab, sedangkan target model mengikuti dinamika kilang tercepat.**

S39 menarik untuk dijelaskan. Δt harus paling lama separuh periode scan dan paling lama seperlima waktu tunda terkecil. Seperlima dari 0,28 s adalah 56 ms, jadi 50 ms memenuhi keduanya. S36 juga penting: enclosure tertutup rapat naik sekitar 29 K, dan dengan ventilasi saja masih sekitar 18 K, di atas batas 15 K. Karena itu, kipas harus ikut membuang udara keluar.

- **Mengapa laju gas hanya diuji 100–103%?** Karena bagian itulah yang punya optimum acuan di model. Kondisi overload 110% diuji terpisah di S42.
- **Bila batas dilanggar saat ada injeksi gangguan, apakah alatnya gagal?** Tidak. Saat ada injeksi, pelanggaran itu adalah hasil ukur tentang struktur kendali yang diuji.

## Slide 58. Prosedur verifikasi spesifikasi

**Setiap spesifikasi punya prosedur, alat ukur, batas lulus, dan jumlah percobaan sendiri.**

Spesifikasi waktu diuji selama 1 jam dengan logic analyzer. Mengapa 1 jam? Pada 10 Hz, satu jam berisi 36.000 frame, sehingga kejadian yang jarang pun punya kesempatan muncul. Saluran analog diuji di 11 titik dari 0 sampai 100% rentang dengan multimeter, lalu nilai yang dikirim dibandingkan dengan nilai yang dibaca.

- **Bagaimana masuk BACKUP diuji?** Ada tiga penyebab: kabel putus, frame rusak, dan frame terlambat. Masing-masing diuji 30 kali, dan semuanya harus di bawah batas.
- **Apakah semua uji ini sudah dijalankan?** Belum. Slide ini adalah prosedur untuk B500.

## Slide 59. Prosedur verifikasi spesifikasi

**Spesifikasi yang bergantung pada orang dan kejadian acak diuji berkali-kali, bukan sekali.**

Pindah daerah diuji 10 kali, pindah mode 30 kali tiap arah, dan nyala dari mati 10 kali. Semua percobaan harus lulus, jadi rata-rata yang bagus saja tidak cukup. Untuk perpindahan keliru, alat dijalankan 8 jam di titik dekat batas daerah, karena di situlah noise paling mudah memicu kesalahan.

- **Bagaimana indeks kinerja diperiksa?** Steady-state error, overshoot, dan J dihitung ulang dari log dengan skrip terpisah, lalu dibandingkan dengan angka di alat.
- **Siapa yang menguji S28?** Tiga orang luar tim yang mengikuti kartu petunjuk, dan ketiganya harus selesai di bawah batas.

## Slide 60. Prosedur verifikasi spesifikasi

**Model kilang diuji terpisah dari perangkat kerasnya supaya sumber error-nya jelas.**

Untuk S37, 10 titik gangguan dijalankan dan nilai steady state-nya dibandingkan dengan titik acuan. Untuk S38, delapan loop diuji step dalam keadaan terbuka, lalu dicocokkan dengan model orde-1 dan waktu tunda. Apakah Δt 50 ms cukup halus? Hitungannya diulang dengan Δt 25 dan 12,5 ms, dan selisih CV-nya harus paling besar 0,5% rentang.

- **Mengapa delapan loop, bukan lima?** Lima loop suhu ada di pengendali, sedangkan tiga loop tekanan ada di board kilang. Dinamika semuanya perlu diperiksa.
- **Bagaimana pelanggaran batas dihitung?** Setiap sampel 10 Hz diperiksa pada 3 skenario yang masing-masing berjalan 30 menit. Jumlah pelanggarannya harus nol.

## Slide 61. Analisis mode kegagalan (DFMEA)

**Kegagalan yang paling berbahaya adalah yang datanya salah tetapi masih tampak wajar.**

RPN adalah perkalian severity, occurrence, dan detection. Yang tertinggi, yaitu 144, adalah kabel AI putus tetapi bacaannya masih di dalam rentang. Mengapa berbahaya? Karena pengendali percaya pada nilai yang salah. Solusinya adalah resistor pull-up, supaya kabel putus terbaca sekitar 3,3 V, jelas di atas rentang 0 sampai 3,0 V. Perlu saya tekankan, RPN rendah bukan berarti aman. Salah sambung 19 V ke 5 V hanya bernilai 54, tetapi severity-nya 9, sehingga tetap ditangani.

- **Dari mana nilai S, O, dan D?** Dari penilaian tim dengan skala 1 sampai 10. Nilainya ditinjau ulang setelah uji awal B400, saat sudah ada data.
- **Bagaimana mencegah konfigurasi yang salah ikut diuji?** Hash konfigurasi tampil di layar, dan AUTO ditolak bila hash kedua board berbeda.

## Slide 62. Diagram blok rantai sinyal dan hitungan panas

**Satu nilai dari model menjadi tegangan di DAC, melewati kabel dan filter, lalu kembali menjadi angka di ADC.**

Jalurnya adalah MCP4725, buffer op-amp, kabel 1 m, filter RC, lalu ADS1115. Untuk perintah, arahnya dibalik. Bias ditambahkan setelah DAC oleh op-amp penjumlah dengan pembagi resistor tetap, sehingga besarnya selalu sama. Karena tidak ada catu negatif, bias negatif diuji pada sinyal minimal 0,15 V. Kedua ground bertemu di satu titik saja, yaitu star ground, supaya tidak ada ground loop. Bagian analog dan digital juga dipisah di PCB.

- **Mengapa pull-up kabel putus perlu diubah?** Dengan nilai awal B300, tegangan baru mencapai ambang setelah sekitar 1,8 sampai 2,4 s, padahal S06 meminta 300 ms. Usulannya ada di slide 104.
- **Mengapa h konveksi diambil 5,5 W/m²K?** Itu nilai lazim untuk konveksi alami. Kebenarannya diperiksa lewat uji S36.

## Slide 63. Enclosure, panel depan, dan ventilasi

**Enclosure disusun mengikuti arah udara: masuk dari bawah, melewati board yang panas, lalu keluar di atas.**

Warna biru adalah udara masuk, sedangkan merah adalah udara keluar. Jetson, sumber panas terbesar, berada di sisi udara keluar. PCB ADC dan DAC diletakkan 29 mm darinya supaya tetap dingin. Lubang masuk dan keluar masing-masing 180 buah, atau 35,3 cm². Apakah itu cukup? Belum bila hanya mengandalkan konveksi alami, karena kenaikannya sekitar 18 K dan batasnya 15 K. Karena itu, kipas board kilang harus membantu mendorong udara. Rotary knob dan soket USB-A belum digambar, karena ditambahkan setelah B300.

- **Mengapa ruang di atas board harus 15 mm?** Supaya kipas Jetson bisa mengisap udara dengan leluasa. Rancangannya menyediakan sekitar 33 mm.
- **Bagaimana mencegah kabel tertukar?** Jenis konektornya berbeda: barrel untuk 19 V, USB-C untuk 5 V, lalu konektor analog dan UART terpisah.

## Slide 64. Alur data kilang dan pembanding alat uji

**Alat ini meniru susunan kilang: instrumen diganti board kilang, sedangkan DCS diganti board pengendali.**

Di kilang, transmitter mengirim sinyal 4–20 mA, HART, atau fieldbus ke DCS. Di alat ini, board kilang mengirim sinyal ukur ke board pengendali. Prinsip ini juga dipakai pada FAT dan simulator pelatihan operator: kilangnya virtual, pengendalinya sungguhan. Lalu apa yang tidak ada pada pembanding lain? Simulasi PC tidak membawa error ADC, kabel, dan jitter. Rig HIL komersial bisa, tetapi di luar anggaran tunai. PLC gugur di anggaran dan terbatas untuk menjalankan c = Hy.

- **Apakah alat ini yang pertama?** Tidak kami klaim. Dari pembanding yang kami periksa, tidak ada yang menguji struktur SOC kilang MFC di perangkat fisik dengan anggaran TA, tetapi penelusuran kami terbatas.
- **Apa keterbatasan alat ini?** Ini prototipe TA dengan empat saluran ukur analog dan dua saluran perintah analog, sehingga sinyal lain lewat link digital.

## Slide 65. Jam kerja dan kurva S

**Porsi terbesar pengembangan adalah membuat prototipe, lalu memverifikasinya.**

Yang dihitung di sini adalah jam kerja menurut WBS, bukan uang yang dibelanjakan. Dari 720 jam, prototipe memakai 315 jam, sedangkan verifikasi dan validasi 180 jam. Mengapa verifikasinya besar? Karena nilai alat uji terletak pada hasil ukurnya yang bisa dipercaya. Aliran nilainya dua arah: tim memberi alat, log, dan indeks kinerja kepada pengguna, lalu pengguna memberi struktur kendali dan umpan balik. Prodi menyediakan ruang dan alat ukur.

- **B300 menyebut Rp37,41 juta. Itu apa?** Itu total sumber daya pengembangan dari B100, termasuk jam kerja tim dan board yang dinilai dalam rupiah. Yang benar-benar dibelanjakan hanya anggaran tunai, Rp1.247.500 di B300. Karena jam kerja tidak dibayar, slide ini hanya menampilkan jamnya.

## Slide 66. Susunan frame data UART (ICD)

**Setiap frame membawa cukup informasi untuk memeriksa apakah datanya utuh, urut, dan masih baru.**

Frame dibuka dengan 0xAA 0x55, seperti tanda mulai. Setelah itu ada nomor urut, jenis, panjang, data, dan CRC. Untuk apa nomor urut? Kalau nomornya berulang, frame ditolak. Kalau nomornya melompat, berarti ada frame yang hilang. CRC memeriksa apakah isi frame rusak di perjalanan. Urutan byte data adalah little-endian, yaitu byte terkecil dikirim lebih dulu. TX dan RX terpisah, sehingga kedua board bisa mengirim bersamaan. Beban tiap arah hanya sekitar 3% pada 10 Hz.

- **Apakah CRC memperbaiki data yang rusak?** Tidak. CRC hanya mendeteksi, lalu frame yang rusak dibuang. Bila data valid terakhir berumur lebih dari 200 ms, alat masuk BACKUP.
- **Mengapa tidak memakai RS-485?** Kabelnya hanya 1 m dan kedua board berbagi star ground, jadi UART TTL 3,3 V cukup. RS-485 cocok untuk kabel yang lebih panjang.

## Slide 67. Dokumen, bimbingan, dan lisensi

**Dokumen, bimbingan, dan perangkat lunak dicatat supaya asal setiap keputusan bisa ditelusuri.**

Alurnya: B100 menentukan masalah dan batasan, B200 menerjemahkannya menjadi spesifikasi, lalu B300 merinci desain dua board. Ketiganya sudah ditandatangani. Perangkat lunak yang dipakai bersifat open source, yaitu CasADi, IPOPT, dan ESP-IDF dengan FreeRTOS. Setiap uji nantinya punya manifest rilis: versi program, model, firmware, skematik, log, dan checksum. Jadi, kalau hasil uji dipertanyakan, kita tahu persis versi mana yang dipakai. Nilai rancangan, hasil hitungan, dan hasil ukur selalu ditulis terpisah.

- **Mengapa lisensi perlu dicatat?** Karena setiap lisensi punya syarat pemakaian. Mencatatnya sejak awal memudahkan bila alat ini dibagikan ke peneliti lain.
- **Apa bedanya manifest dan hash konfigurasi?** Hash menandai satu file konfigurasi, sedangkan manifest mencatat seluruh versi yang dipakai pada satu uji.

## Slide 68. Daftar singkatan

**Slide ini dipakai saat ada singkatan yang ditanyakan.**

Yang paling sering tertukar adalah CV dan MV. CV adalah variabel yang sengaja dikendalikan, sedangkan MV adalah variabel yang diubah oleh pengendali. Lalu AI dan AO: AI adalah input analog, sedangkan AO adalah output analog. c adalah skor gabungan pengukuran saat ini, sedangkan cs adalah setpoint untuk skor itu. J adalah biaya operasi, sedangkan J* adalah biaya terendah menurut model. PoC di presentasi ini berarti simulasi, bukan perangkat keras.

- **Apa beda PR, LR, dan SR?** Ketiganya adalah siklus pendingin. PR mendinginkan paling awal, LR mencairkan, dan SR mendinginkan paling akhir sampai suhu LNG tercapai.

## Slide 69. Referensi

**Kelompok pertama berisi dasar optimasi dan kendali proses.**

Rujukan [1] adalah dasar SOC, sedangkan [4] adalah metode yang kami pakai untuk menghitung H. Buka slide ini hanya bila dosen menanyakan asal sebuah klaim, lalu sebutkan nomor rujukannya.

- **Rujukan mana yang paling penting untuk SOC?** Rujukan [1] untuk konsepnya dan [4] untuk cara menghitung matriks H.

## Slide 70. Referensi

**Kelompok kedua berisi rujukan kilang LNG dan siklus pendingin.**

Rujukan [22] dan [23] membahas siklus MFC dan komposisi refrigeran. Rujukan [26] adalah brosur pemasok yang memuat kapasitas Hammerfest. Angka dari sumber publik dipakai untuk memeriksa skala model, bukan untuk kalibrasi.

- **Apakah ada data operasi kilang yang dipakai?** Tidak. Yang dipakai adalah literatur publik dan model tim.

## Slide 71. Referensi

**Kelompok terakhir berisi pedoman, datasheet, dan sumber harga.**

Datasheet [47] adalah ADC ADS1115 dan [48] adalah DAC MCP4725. Keduanya menjadi dasar anggaran error di slide 21. Pedoman TA ada di [41].

- **Apakah angka datasheet sama dengan hasil ukur?** Tidak. Datasheet memberi batas dari pabrik, sedangkan error alat kami baru diketahui setelah diukur pada uji satu kanal.

## Slide 72. Tempat membeli komponen

**Semua komponen tersedia di toko Indonesia, dan anggaran tunainya masih di bawah Rp1,5 juta.**

Subtotal Rp1.286.172 berasal dari harga kali jumlah, ditambah bahan kecil sekitar Rp211.700. Dengan kontingensi 10%, anggaran tunainya menjadi Rp1.414.789. Bila rotary encoder dan kabel USB-A ikut dihitung, nilainya Rp1.479.689. Harga dibaca pada 30 Desember 2026 dan 2 Januari 2027, tanpa potongan kupon, sehingga bisa berubah. Modul ADC, DAC, dan OLED di toko lokal umumnya tanpa merek. Karena itu, tiap modul diperiksa dulu sebelum dipasang.

- **Mengapa Jetson tidak masuk anggaran tunai?** Karena Jetson dan ESP32 sudah tersedia, jadi tidak perlu dibeli. Harganya tetap ditampilkan supaya nilai alat seluruhnya terlihat.
- **Bagaimana bila modulnya palsu atau tidak akurat?** Setiap modul diuji dengan prosedur S07 pada 11 titik. Modul yang melewati batas error tidak dipakai.

## Slide 73. Dasar bentuk produk

**Produk TA ini harus punya perangkat keras, dan yang diuji adalah sistem kendalinya.**

Mengapa bentuknya test bench, bukan simulasi saja? Karena Pedoman meminta perancangan perangkat keras, dan setidaknya bukan software murni di PC. Kilangnya cukup dimodelkan, sedangkan pengendalinya harus fisik. PPA memberi contoh yang mirip, yaitu alat eksperimen untuk kartu jaringan Intel. Pada contoh itu, yang belum diketahui adalah pengaruh lingkungan ekstrem. Pada alat kami, yang belum diketahui adalah pengaruh perangkat kendali fisik terhadap kinerja kendali. Produknya sama-sama alat dan prosedur uji.

- **Apakah HIL sudah ditentukan dari awal?** Tidak. HIL adalah hasil pemilihan arsitektur di slide 15, setelah syarat dari Pedoman diterapkan.
- **Siapa pengguna alat ini?** Peneliti yang merancang struktur kendali. Pedoman juga menyebut bahwa peneliti dapat menjadi user dari testbed.

## Slide 74. Perjalanan satu sinyal antarmodul

**Nilai sebenarnya ada di model, sedangkan pengendali hanya melihat nilai yang terbaca.**

Misalkan suhu LNG di model −155 °C. Rentang −165 sampai −145 °C dipetakan ke 0–3 V, jadi −155 °C menjadi 1,50 V, atau kode DAC 1862. Tegangan itu lewat panel gangguan, kabel, dan filter RC, lalu ADC mengubahnya kembali menjadi angka. Board pengendali membaca −155 °C ditambah error dari semua bagian tadi. Dari nilai itu, SOC menghitung setpoint baru, PI menghitung perintah kompresor, dan perintahnya kembali ke model lewat jalur yang sama. Dengan demikian, loop-nya tertutup.

- **Apa beda model kilang dan SOC?** Model kilang meniru proses fisiknya: bila perintah berubah, suhu dan tekanannya ikut berubah. SOC adalah metode untuk memilih apa yang dikendalikan. Model ada di Jetson, sedangkan hitungan c = Hy ada di ESP32.
- **Mengapa sebagian sinyal digital saja?** Empat sinyal ukur dengan pengaruh terbesar sudah cukup untuk melihat efek sinyal fisik. Sisanya lewat UART supaya jumlah DAC, ADC, dan kabelnya tetap masuk akal.
- **Dari mana kode 1862?** 1,50 V dibagi 3,3 V, lalu dikali 4096 kode.

## Slide 75. Dua sebab kilang menjauh dari optimum

**Kilang menjauh dari optimum karena dua hal: setpoint-nya sudah tidak tepat, atau setpoint itu tidak benar-benar tercapai.**

Setpoint error adalah selisih antara setpoint dan nilai optimum yang sebenarnya. Ini muncul karena gangguan menggeser optimum, sedangkan setpoint tetap. Implementation error adalah selisih antara nilai aktual dan setpoint. Isinya dua: error pengukuran, yaitu sensor salah membaca, dan error kendali, yaitu PI belum sampai ke setpoint. Aksi integral menghilangkan error kendali saat steady state, tetapi error pengukuran tetap ada. Karena itu, di alat uji, error pengukuran ditiru dengan noise, bias, dan kabel putus. Seluruh respons direkam, tidak hanya nilai akhirnya.

- **Apakah kerugian dari kedua sebab bisa dijumlahkan?** Tidak langsung. Yang dijumlahkan adalah error pada c, sedangkan kerugian biaya dihitung dari error totalnya.
- **Mengapa aksi integral tidak menghilangkan error pengukuran?** Karena PI hanya melihat nilai yang terukur. Kalau sensornya bergeser, PI membawa nilai terukur ke setpoint, tetapi nilai sebenarnya tetap meleset.

## Slide 76. Derajat kebebasan dan komposisi

**Komposisi refrigeran termasuk derajat kebebasan, tetapi berubahnya jauh lebih lambat daripada tekanan atau daya kompresor.**

Derajat kebebasan adalah jumlah besaran independen yang masih bebas kita tentukan. Jensen dan Skogestad mencatat 26 variabel manipulasi pada siklus MFC, dan sembilan di antaranya adalah komposisi tiga refrigeran. Lalu mengapa sering dianggap tetap? Karena mengubah komposisi berarti menambah atau membuang refrigeran lewat sistem make-up, dan itu perlu waktu lebih panjang. Di proyek ini, jalur make-up itulah yang diatur oleh kendali rasio FF-1, FF-2, dan FF-3. Hasil simulasinya ada di slide 77.

- **Apakah 26 itu sama dengan derajat kebebasan model kami?** Tidak. Angka 26 berasal dari makalah itu. Model kami memiliki 16 derajat kebebasan operasi, dan 12 di antaranya dipakai active constraint.
- **Mengapa jumlah komposisinya sembilan?** Karena setiap refrigeran adalah campuran beberapa komponen, dan fraksinya selalu berjumlah satu. Jadi, satu fraksi di tiap campuran tidak bebas.

## Slide 77. Pengaturan komposisi refrigeran

**Mengubah komposisi baru menghemat biaya bila ada aliran dengan komponen yang tepat.**

Ketiga aliran make-up di P&ID kaya metana. Kalau ditambahkan pada titik nominal, apakah biayanya turun? Tidak, perubahannya 0. Penghematan baru muncul bila fraksi ringan SR dibuang, yaitu 33,56 USD/jam, atau bila etana, propana, dan nitrogen bisa ditambahkan. Dengan sekali isi, penghematannya 163,25 USD/jam atau 0,90%. Perlu saya tekankan, ini skenario steady state yang berdiri sendiri, dengan sumber tambahan sebagai asumsi model. Biaya pengadaan, penyimpanan, dan pipa belum dikurangkan. Pada alat uji, board pengendali mengirim perintah rasio, lalu model menghitung dampaknya.

- **Mengapa berbeda dengan 2,22% di B100?** Yang 2,22% adalah penurunan daya poros pada model yang lebih kecil. Yang 0,90% adalah penurunan biaya bahan bakar dan CO₂, jadi keduanya tidak dibandingkan langsung.
- **Mengapa diisi terus-menerus lebih kecil hematnya?** Skenario itu menghemat 31,26 USD/jam, sedangkan skenario sekali isi mengabaikan kebocoran refrigeran. Karena itu, angka sekali isi jangan dibaca sebagai penghematan yang pasti.
- **Apakah kerugian SOC sudah memasukkan komposisi yang berubah?** Belum. Kerugian SOC di slide 51 dihitung dengan komposisi tetap.

## Slide 78. Kendali komposisi di kilang Sakhalin

**Kilang Sakhalin menunjukkan bahwa komposisi refrigeran memang bisa diatur saat kilang beroperasi.**

Nemov melaporkan kendali inventori refrigeran campuran di kilang LNG Sakhalin. Yang dipakai adalah MPC multivariabel, yaitu pengendali yang menghitung perintah dari prediksi ke depan, untuk mengatur make-up tiap komponen. Hasilnya, selama satu bulan setelah commissioning, komposisi berada di jendela target sekitar 98,5% dari waktu kerja pengendali. Lebar jendelanya rata-rata ±0,3 mol%. Kami tidak meniru metodenya. Kami memakai kendali rasio make-up, sedangkan contoh ini membuktikan bahwa mengatur komposisi saat operasi adalah praktik nyata di industri.

- **Mengapa tidak memakai MPC seperti Sakhalin?** MPC memerlukan model dinamik dan optimasi di setiap siklus. Kendali rasio lebih sederhana dan mengikuti jalur make-up di P&ID.
- **Apakah 98,5% itu hasil alat kami?** Bukan. Itu hasil yang dilaporkan di kilang Sakhalin.

## Slide 79. Besar noise dan jumlah pengukuran

**Besar noise menentukan pengukuran mana yang layak dipakai dan berapa jumlahnya.**

Studi yang paling dekat adalah Verheyleweghen dan Jäschke, yaitu SOC pada kilang LNG dengan siklus pendingin bertingkat. Mereka memakai noise suhu 1 °C dan memilih delapan dari 49 calon pengukuran. Mengapa kami memakai 17? Karena himpunan kecil yang terbaik berubah ketika besar noise-nya berubah. Grafik mereka dan grafik kami punya pola yang sama: kerugian turun tajam di awal, lalu mendatar. Kurva mereka menekuk di sekitar tiga pengukuran, sedangkan kurva kami di sekitar enam.

- **Bisakah kerugian kedua studi dibandingkan?** Tidak. Kilang, refrigeran, dan satuannya berbeda, jadi yang dibandingkan hanya bentuk kurvanya.
- **Apakah lebih banyak pengukuran selalu lebih baik?** Secara perhitungan kerugiannya tidak naik, karena H bisa memberi bobot nol. Namun, manfaat tambahannya makin kecil, sedangkan biaya dan kerumitannya bertambah.

## Slide 80. Pemilihan 17 pengukuran

**Kami memakai 17 pengukuran supaya pilihannya tidak bergantung pada satu asumsi noise.**

Ke-17 pengukuran terdiri dari 3 suhu gas, 7 tekanan, 4 laju alir, dan 3 suhu kompresor. Seluruh kombinasi dari 4 sampai 17 pengukuran dihitung. Hasilnya, enam pengukuran terbaik untuk noise studi LNG berbeda dengan enam terbaik untuk noise transmitter. Dengan 17 pengukuran, H yang menyesuaikan bobotnya. Misalkan tekanan tinggi SR tidak membantu, maka bobotnya nol. Kerugian rata-ratanya turun dari 4,36 menjadi 2,16 USD/jam pada noise studi LNG, dan dari 0,25 menjadi 0,18 pada noise transmitter.

- **Apakah 17 jumlah minimum?** Bukan. Enam pengukuran pun sudah memberi kerugian kecil, tetapi pilihannya berubah mengikuti noise.
- **Pengukuran mana yang penting?** Laju alir SR, misalnya. Tanpa pengukuran itu, kerugian pada noise studi LNG naik menjadi 7,61 USD/jam.
- **Apakah hasil ini berlaku di semua kondisi?** Tidak. Ini analisis lokal di sekitar titik nominal.

## Slide 81. Self-optimizing control

**SOC memilih variabel yang dijaga konstan, supaya operasi tetap dekat optimum tanpa optimasi ulang.**

SOC adalah metode perancangan struktur kendali, bukan algoritma pengendali seperti PI. Mengapa pengukurannya digabung? Karena ada kemungkinan setiap pengukuran berubah saat terjadi gangguan, tetapi kombinasi tertentu justru relatif konstan pada kondisi optimum. H adalah matriks bobotnya, sedangkan c adalah hasil gabungannya. Board pengendali menghitung c = Hy tiap 1 s dengan H berukuran 4 × 17, lalu PI menjaga c pada cs. Baik H maupun cs dihitung sebelum operasi. Dengan demikian, operasi yang dihasilkan adalah near-optimal, bukan dijamin 100% optimal.

- **Bagaimana H dihitung?** Dengan rumus Alstad dkk. Rumus itu menekan kerugian akibat gangguan dan error pengukuran sekaligus, jadi H tidak dipilih dengan coba-coba.
- **Mengapa H punya 4 baris dan 17 kolom?** Jumlah baris mengikuti derajat kebebasan yang tersisa, yaitu 4 di R1. Jumlah kolom mengikuti jumlah pengukuran.
- **Apakah pengendali tahu nilai c yang optimal?** Tidak. Pengendali hanya tahu c dan cs, karena tidak menjalankan optimasi ekonomi saat operasi.

## Slide 82. Dari mana matriks H berasal

**H dihitung offline dari tiga hal: pengaruh gangguan, besar noise, dan pengaruh perintah.**

F adalah pergeseran nilai y yang optimum ketika gangguan berubah. Gʸ adalah perubahan y ketika perintah berubah. Wd dan Wn adalah besar gangguan dan besar noise. Dari ketiganya, H dipilih supaya kerugiannya paling kecil. Kata kunci: HF mendekati nol, tetapi HGʸ tidak boleh nol. Artinya, c hampir tidak terpengaruh oleh gangguan, tetapi masih bisa digerakkan oleh perintah. Oleh karena itu, setpoint c bisa dibuat tetap.

- **Bagaimana noise memengaruhi H?** Pengukuran yang noise-nya besar mendapat bobot lebih kecil. Karena itu, kombinasi enam pengukuran terbaik berubah ketika asumsi noise-nya berubah.
- **Apakah H dihitung di ESP32?** Tidak. H dihitung offline, lalu dimuat lewat file konfigurasi. ESP32 hanya mengalikan H dengan y.
- **Mengapa HF tidak persis nol?** Karena noise ikut diperhitungkan. Bila HF dipaksa nol, pengukuran yang noise-nya besar bisa mendapat bobot besar.

## Slide 83. Tugas 12 perintah dan pasangannya

**Dua belas perintah terbagi menjadi lima, tiga, dan empat.**

Lima perintah dipakai loop PI untuk menjaga suhu LNG dan empat superheat. Superheat dijaga supaya refrigeran yang masuk ke kompresor berupa uap, karena cairan dapat merusak kompresor. Tiga perintah menjaga batas yang aktif, yaitu daya motor LR, tekanan kondensor PR, dan tekanan keluar SR. Sisanya empat perintah, dan inilah yang dipakai SOC. Di daerah R2, satu batas lagi aktif, sehingga sisa derajat kebebasannya tiga.

- **Mengapa c2 dipasangkan dengan kompresor PR1?** Karena RGA-nya 0,52, lebih besar daripada 0,48 bila ditukar. Untuk c3 pilihannya lebih jelas, yaitu 0,80 dibanding 0,20.
- **Bukankah 0,52 berarti interaksinya kuat?** Ya. Karena itu, c2 dan c3 diuji bersama di B400. Bila interaksinya terlalu besar, kecepatan kedua loop dibedakan atau dipakai decoupling.
- **Apakah pasangan ini ada di B300?** Lima loop PI ada di B300. Pasangan untuk c adalah analisis tambahan setelah dokumen dikumpulkan, dan masih hasil perhitungan steady state.

## Slide 84. Lapisan kendali

**SOC menentukan apa yang dijaga, sedangkan PI yang menjaganya, dan keduanya bekerja pada kecepatan berbeda.**

Susunannya bertingkat. Paling bawah adalah tiga loop tekanan yang paling cepat, dan letaknya di board kilang. Di atasnya ada lima loop PI, yaitu kendali regulatory, tiap 100 ms. Paling atas adalah lapisan c = Hy, yaitu kendali supervisory, tiap 1 s. Mengapa harus dipisah? Karena kalau lapisan atas mengubah setpoint sebelum lapisan bawah selesai mengejar, keduanya saling mengganggu. Skogestad menganjurkan lapisan atas 4 sampai 10 kali lebih lambat, dan yang dimaksud adalah konstanta waktu loop tertutupnya.

- **Apakah 1 s dan 100 ms sudah memenuhi anjuran itu?** Belum tentu. Keduanya hanya jadwal hitung. Jarak konstanta waktunya baru diukur di B400.
- **Di mana selector berada?** Di lapisan PI. Selector adalah mekanisme yang memilih satu dari beberapa perintah untuk aktuator yang sama, misalnya saat batas lain lebih penting.

## Slide 85. Daerah batas aktif

**Ketika gangguan berubah, batas yang aktif bisa berubah, sehingga struktur kendalinya mungkin ikut berubah.**

Active constraint adalah batas yang nilainya tepat tercapai. Misalkan batas suhu LNG −155 °C. Pada −155 °C batasnya aktif, pada −158 °C tidak aktif, dan pada −154 °C dilanggar. Setiap batas aktif memakai satu derajat kebebasan. Di R1, tersisa empat derajat kebebasan, sedangkan di R2 tersisa tiga. Karena itu, kondisi gangguan dibagi menjadi daerah. Dari 33 kasus, 20 berada di R1 dan 3 di R2. Sepuluh kasus tidak diklasifikasikan karena tidak punya optimum acuan.

- **Apakah batas yang tidak aktif boleh diabaikan?** Tidak. Batas itu bisa menjadi aktif ketika ada gangguan, sehingga tetap harus dipantau.
- **Mengapa optimizer memilih tepat di batas suhu?** Karena mendinginkan LNG lebih dingin dari yang diminta hanya menambah kerja kompresor. Namun, tidak semua batas harus aktif pada optimum.

## Slide 86. Rancangan perpindahan daerah operasi

**Pindah daerah dibuat sengaja hati-hati supaya noise tidak membuat pengendali bolak-balik.**

Bagaimana alat tahu harus pindah? Laju gas umpan dibandingkan dengan garis batas yang bergantung pada suhu air laut. Ambang masuk dan keluarnya berbeda, dan tiga sampel berturut-turut harus memenuhi syarat. Karena itu, ada konfirmasi 2 s sebelum eksekusi, dengan batas total 3 s. Saat pindah, H dan cs ikut berganti, lalu integrator PI dihitung ulang supaya perintah tidak melonjak. Perlu saya tekankan, bila susunan fasa di model dihitung ulang, batas aktif R2 kembali sama dengan R1, dan beda biayanya kurang dari 0,2 USD/jam.

- **Kalau begitu, apakah R2 masih perlu?** Itu yang diperiksa pertama di B400. Bila satu H cukup, fungsi pindah daerah tetap diuji dengan dua konfigurasi buatan untuk memeriksa logikanya.
- **Mengapa tiga sampel hanya 2 s?** Sampelnya tiap 1 s, dan dihitung dari sampel pertama. Jarak dari sampel pertama ke sampel ketiga adalah 2 s.
- **Kapan R2 muncul?** Pada laju gas −3% dan air laut +3 K. Kondisi itu berada di luar rentang uji laju gas 100–103%.

## Slide 87. Perbandingan metode kendali

**SOC dipilih karena hitungan beratnya selesai sebelum operasi, sehingga cukup dijalankan mikrokontroler.**

Semua metode di tabel ini punya tujuan yang mirip, yaitu operasi yang ekonomis. Bedanya, kapan optimasinya dihitung? RTO menghitung ulang setpoint saat operasi, tetapi harus menunggu steady state. MPC menghitung prediksi di setiap siklus. Tabel setpoint sederhana, tetapi hanya merespons gangguan yang menjadi indeksnya. Dengan SOC, ESP32 hanya mengalikan matriks 4 × 17 lalu menjalankan PI. Konsekuensinya, SOC hanya berlaku di sekitar titik rancangan, selama batas aktifnya sama.

- **Kapan MPC lebih baik daripada SOC?** Bila batas aktifnya sering berubah atau interaksi antarloop kuat. Karena itu, MPC tetap pembanding yang wajar.
- **Apakah SOC pasti lebih baik daripada RTO?** Tidak. SOC menerima sedikit kerugian sebagai ganti hitungan yang lebih sederhana.

## Slide 88. RTO, MPC, dan reinforcement learning

**RTO, MPC, dan reinforcement learning tetap berguna, tetapi masing-masing menuntut hal yang belum tersedia di proyek ini.**

RTO adalah optimasi yang menghitung ulang setpoint saat kilang beroperasi. Kendalanya, RTO menunggu steady state sebelum memperbarui modelnya. Menurut Skogestad, manfaat RTO kecil bila batas aktif tidak berubah dan variabel SOC-nya bagus. Lalu kapan MPC dianjurkan? Saat batas aktifnya dapat berubah. Economic MPC menuntut model dinamik yang akurat di beberapa skala waktu, sedangkan model dinamik kami masih perlu disesuaikan. Reinforcement learning memerlukan data yang sangat banyak, dan belajar langsung di proses nyata berisiko.

- **Apakah Anda menolak RTO?** Tidak. Kesimpulan bahwa manfaatnya kecil hanya berlaku bila batas aktifnya tetap. Karena itu, perpindahan daerah kami periksa terpisah di slide 86.
- **Bisakah alat uji ini menguji MPC?** Susunan alatnya tidak melarang, tetapi programnya belum dirancang untuk itu. Konfigurasi yang didukung adalah c = Hy dan PI.

## Slide 89. Aturan penyetelan PI

**Dengan SIMC, hanya satu parameter yang kita pilih sendiri, yaitu τc.**

Kita menggunakan PI untuk menjalankan struktur kendali SOC. Parameternya dihitung dari gain, konstanta waktu τ₁, dan waktu tunda θ. Satu-satunya pilihan kita adalah τc, yaitu seberapa cepat respons yang diinginkan. Kalau τc kecil, respons cepat tetapi mudah berosilasi. Kalau τc besar, respons lambat tetapi lebih tahan terhadap error model. Skogestad menganjurkan τc = θ sebagai kompromi. Di alat uji, rantai sinyal menambah tunda 0,13 s, sehingga yang dipakai adalah θ + 0,13 s.

- **Mengapa PI, bukan PID?** PI sudah menghilangkan error saat steady state. Aksi derivatif menanggapi perubahan cepat, sehingga noise ikut diperkuat.
- **Apa akibatnya bila tunda 0,13 s diabaikan?** PI disetel untuk proses yang dianggap lebih cepat dari kenyataannya, sehingga overshoot dan osilasi lebih mudah muncul.

## Slide 90. Respons suhu LNG pada simulasi

**Pada simulasi, suhu LNG mencapai setpoint, tetapi perlu waktu lama untuk benar-benar mendatar.**

Setpoint diturunkan 1 K. Suhu mencapai 90% perubahan dalam 21 s dan masuk ±0,05 K setelah 92 s. Mengapa settling time 2% sampai sekitar 311 s? Karena ada overshoot kecil, 2,6%, yang kembali dengan lambat. Saat gas umpan naik 3%, suhu hanya menyimpang 0,15 K, lalu kembali dalam 74 s. Penyetelannya masih nilai awal. Perlu saya tekankan, ini simulasi satu loop tanpa noise saluran analog dan tanpa perangkat keras. Studi kilang LNG kecil oleh He dan Ju juga melaporkan suhu kembali dalam beberapa menit, tetapi waktunya tidak kami bandingkan langsung.

- **Apakah 311 s terlalu lama?** Batasnya bukan detik. S15 membandingkan settling time alat dengan simulasi acuan yang disetel sama. Meski begitu, PI tetap disetel ulang di B400.
- **Mengapa tidak dibandingkan langsung dengan He dan Ju?** Skala kilangnya berbeda, dan konstanta waktu model dinamik kami masih disesuaikan.

## Slide 91. Pemeriksaan model proses

**Hitungan modelnya konsisten, tetapi dinamikanya masih harus disesuaikan sebelum pengendali disetel.**

Ada dua pertanyaan. Pertama, apakah hitungannya benar? Neraca energinya hanya selisih 0,29 kW dari 270 MW, dan 30 titik awal acak menuju optimum yang sama. Kedua, apakah mirip acuan luar? Siklus dua tingkat dari tesis NTNU cocok. Kasus MFC Jensen dan Skogestad belum memenuhi batas 1%, karena selisihnya −3,2% dan +2,4%. Saya sampaikan apa adanya. Lima loop di model dinamik juga masih 6 sampai 67 kali lebih cepat daripada model proses. Karena itu, konstanta waktunya disesuaikan lebih dulu di B400.

- **Bagaimana model dipercaya tanpa data kilang?** Model tidak dikalibrasi ke data lapangan, karena datanya tidak tersedia. Alat membandingkan dua uji pada model yang sama, sehingga kesalahan yang sama berkurang pengaruhnya.
- **Mengapa kasus MFC belum cocok?** Basis feed, komposisi, dan efisiensinya belum sepenuhnya sama. Hitungan 10,55 MW bahkan memuat persilangan suhu, jadi tidak layak secara fisik. Kasus ini dihitung ulang di B400.
- **Apakah densitas cairan yang meleset 12% memengaruhi biaya?** Tidak. Densitas cairan tidak dipakai untuk menghitung biaya.

## Slide 92. Acuan pemeriksaan model

**Model diperiksa dengan angka dari pustaka, sedangkan data lapangan Hammerfest memang tidak dipublikasikan.**

Cara pertama adalah menghitung ulang kasus yang sudah ada jawabannya. Tesis Verheyleweghen mencantumkan COP 1,342 dan 1,629. Program kami memperoleh 1,3419 dan 1,6290. Cara kedua adalah face validation, yaitu ahli menilai apakah model masuk akal, dan ini masih direncanakan. Bagaimana bila data ukur tersedia? Contohnya unit Mini-LNG yang dilaporkan Nekså dkk., dengan hasil simulasi yang dibandingkan dengan pengukuran. Pemeriksaan seperti itu memerlukan suhu, tekanan, dan laju alir di titik yang sama.

- **Apakah kecocokan COP membuktikan model Hammerfest benar?** Tidak. Itu membuktikan program kami bisa mengulang siklus dua tingkat dari tesis. Model Hammerfest-nya diperiksa lewat cara lain di slide 91.
- **Apa itu COP?** COP adalah perbandingan kalor yang dipindahkan terhadap kerja kompresor. Makin besar nilainya, makin hemat siklusnya.

## Slide 93. Data publik kilang Hammerfest

**Brosur Linde cukup untuk memeriksa skala model, tetapi tidak cukup untuk kalibrasi.**

Apa yang kita tahu dari sumber publik? Kapasitasnya 4,3 juta ton LNG per tahun, pendinginannya langsung dengan air laut, dan konsumsi energinya 243 kWh per ton LNG. Dari simulasi, daya poros tiga siklus pendingin adalah 139,52 MW. Jadi, kita bisa memeriksa apakah ukurannya sewajarnya kilang sebesar itu. Namun, brosur tidak memuat suhu, tekanan, atau laju alir tiap aliran. Karena itu, kata yang tepat adalah pemeriksaan skala, bukan kalibrasi.

- **Apa beda kalibrasi dan pemeriksaan skala?** Kalibrasi menyesuaikan parameter model dengan data ukur. Pemeriksaan skala hanya melihat apakah besar angkanya masuk akal.
- **Mengapa tidak meminta data ke operator?** Data operasi kilang tidak tersedia untuk proyek ini, sehingga model memakai literatur publik dan P&ID yang digambar ulang.

## Slide 94. Air laut pendingin

**Rentang 6–9 °C adalah skenario uji, bukan catatan suhu laut Hammerfest.**

Air pendingin diambil dari kedalaman 80 m di dekat Melkøya. Rian dkk. memakai 4 °C, yang hampir tetap sepanjang tahun pada kedalaman 50 sampai 100 m. Lalu mengapa kami menguji 6 sampai 9 °C? Karena batas bawahnya mengikuti titik yang punya optimum acuan di model proses. Air laut yang lebih hangat membuat refrigeran lebih sulit melepas panas, sehingga kompresor bekerja lebih berat. Jadi, rentang ini dipakai untuk menguji respons kendali. Perubahan suhu di kilang dapat lebih kecil dari rentang ini.

- **Apakah skenario ini realistis?** Sebagai uji, ya, karena rentangnya sengaja memberi gangguan yang jelas. Namun, kami tidak mengklaim bahwa suhu di kilang berubah sebesar itu.
- **Mengapa tidak memakai 4 °C?** Karena di model kami, rentang yang punya optimum acuan mulai dari 6 °C. Tanpa acuan, kerugiannya tidak bisa dihitung.

## Slide 95. Asal angka latar

**Setiap angka latar punya asal yang jelas: sumber publik, simulasi, atau asumsi yang ditetapkan.**

Misalkan dosen bertanya, angka ini dari mana? Kapasitas berasal dari brosur Linde. Daya motor 65, 32, dan 65 MW berasal dari data pemasok motor. Daya poros 139,52 MW berasal dari simulasi. Harga gas 9 USD/MMBtu dan harga CO₂ 86,69 EUR/ton ditetapkan untuk perhitungan. Seberapa peka hasilnya? Naik 1 USD/MMBtu menambah 1.296 USD/jam, sedangkan naik 1 EUR/ton menambah 75,6 USD/jam. Namun, harga tidak menentukan lulus atau tidaknya alat uji.

- **Mengapa kerugian ekonomi bukan spesifikasi?** Karena besarnya ikut berubah bersama harga bahan bakar dan emisi. Alat uji dinilai dari ketelitian dan waktunya, bukan dari harga gas.
- **Mengapa memakai dua tingkat error suhu?** Untuk analisis sensitivitas. Dengan 0,4 K, kerugian terburuknya 281,4 USD/jam, sedangkan dengan 0,6 K menjadi 417,2 USD/jam.

## Slide 96. Instrumen ukur kompresor

**Sepuluh dari 17 pengukuran memakai jenis sensor yang lazim ada di kompresor.**

Pertanyaannya, apakah 17 pengukuran itu menuntut banyak sensor baru? Manual kompresor ulir Copeland menyebut empat transduser tekanan dan empat pembacaan suhu, termasuk di sisi isap dan sisi keluar. Di daftar kami, ada tujuh tekanan dan tiga suhu kompresor yang jenisnya sama. Pengukuran seperti ini lazim dipakai untuk kendali dan proteksi kompresor. Empat laju alir diperiksa terpisah. Perlu saya tekankan, ini contoh kompresor ulir tunggal. Daftar instrumen kompresor Hammerfest tidak dipublikasikan.

- **Apakah ini membuktikan sensornya ada di Hammerfest?** Tidak. Ini hanya menunjukkan bahwa jenis pengukurannya lazim. Daftar instrumen kilangnya tidak tersedia.
- **Apakah akurasi S07 diambil dari manual ini?** Tidak. Manualnya tidak mencantumkan akurasi sensor. S07 adalah nilai rancangan, dan perkiraan errornya dihitung dari datasheet komponen alat uji.

## Slide 97. HIL pada sistem pendingin dan industri proses

**Susunan model proses, I/O fisik, dan pengendali fisik sudah dipakai di penelitian dan industri.**

HIL adalah metode pengujian dengan perangkat keras yang berinteraksi secara closed-loop dengan sistem yang disimulasikan secara real-time. Contoh yang paling mirip adalah Li dkk., yaitu refrigerator helium skala besar dengan PLC sungguhan. Contoh industrinya adalah Gao dkk., yang menghubungkan model kolom distilasi dengan DCS Siemens PCS 7. Apa bedanya dengan alat kami? Kami memakai dua embedded board di skala meja, dengan empat pengukuran dan dua perintah lewat sinyal analog. Jadi, metodenya punya landasan literatur, sedangkan ukurannya disesuaikan dengan kebutuhan riset SOC.

- **Mengapa tidak memakai PLC seperti Li dkk.?** PLC melewati anggaran tunai, dan c = Hy lebih sulit dijalankan di PLC. Perbandingan lengkapnya ada di slide 53.
- **Mana yang fisik dan mana yang virtual di alat kami?** Pengendali dan jalur sinyalnya fisik, sedangkan kilangnya virtual.

## Slide 98. Selisih simulasi dan HIL

**Perbedaan hasil HIL dan simulasi belum tentu berasal dari sinyal fisik, sehingga pembandingnya harus tepat.**

Haggag dkk. menguji kendali pendingin udara dengan dua pengendali: satu menjalankan model, satu lagi menjalankan logika kendali. Suhu ruang pada HIL sedikit berbeda dari simulasi. Apa penyebabnya? Menurut penulis, solver numeriknya berbeda, perangkat lunaknya terbatas, dan model di HIL lebih sederhana. Pelajarannya untuk kami jelas. Kalau HIL hanya dibandingkan dengan simulasi PC, kita tidak tahu penyebab selisihnya. Oleh karena itu, pembanding utama kami adalah uji tanpa gangguan di perangkat yang sama.

- **Lalu untuk apa simulasi acuan di S15?** Untuk melihat apakah alat secara keseluruhan memperlambat loop. Sementara itu, pengaruh satu gangguan dibaca dari selisih terhadap uji tanpa gangguan.
- **Apakah solver di alat dan di simulasi acuan sama?** Ini yang harus dijaga saat B400, supaya selisih settling time tidak berasal dari solver.

## Slide 99. Injeksi gangguan sinyal

**Cara menilainya sederhana: jalankan tanpa gangguan, ulangi dengan gangguan, lalu bandingkan.**

Short dkk. memakai cara ini pada jalur komunikasi. Kinerjanya dinyatakan dengan integral of squared error, atau ISE, yaitu jumlah kuadrat error sepanjang waktu. Kalau rasionya lebih dari 100%, artinya kinerja memburuk dibanding uji tanpa gangguan. Hasilnya 677,0% untuk metode pertama dan 319,1% untuk metode kedua, jadi metode kedua lebih tahan. Alat kami memakai pola yang sama, dan besar gangguannya diketahui. Bedanya, proses pada studi itu adalah servomotor, sehingga angkanya tidak berlaku untuk kilang LNG.

- **Mengapa gangguannya harus diketahui besarnya?** Supaya sebab dan akibatnya bisa dihubungkan. Misalkan bias +2,5% menghasilkan kenaikan biaya tertentu, uji itu bisa diulang dengan besar yang sama.
- **Apakah alat kami juga memakai ISE?** Respons utama kami adalah steady-state error, overshoot, settling time, dan pelanggaran batas.

## Slide 100. Hubungan error sinyal dan suhu LNG

**Error alat sekitar 0,02 K, jauh lebih kecil daripada error sensor 0,4 K yang ingin ditiru.**

Cara membacanya: rentang 20 K dipetakan ke 3 V, jadi 1% adalah 30 mV atau 0,2 K. Ada dua error yang berbeda. Error 0,4 dan 0,6 K menggambarkan sensor di kilang. Error 3,24 mV adalah milik alat uji sendiri. Mengapa harus jauh berbeda? Supaya perubahan kinerja yang terlihat benar-benar berasal dari gangguan yang kita berikan. Misalkan bias disetel 2,5%, maka setara 0,5 K, tepat di antara 0,4 dan 0,6 K pada analisis kerugian. Angka 3,24 mV dihitung dari datasheet, belum diukur.

- **Bagaimana bila kalibrasi tidak mengurangi INL?** Error alat menjadi 0,10 K. Itu masih di bawah batas S07, yaitu 0,2 K, dan di bawah 0,4 K.
- **Kapan angka ini diukur?** Pada uji satu kanal di awal B400, dengan prosedur S07.

## Slide 101. RGA: apa yang terjadi saat loop lain ikut bekerja

**RGA menunjukkan perubahan pengaruh suatu perintah ketika loop lain ikut bekerja.**

RGA adalah perbandingan gain suatu pasangan ketika loop lain terbuka terhadap gain-nya ketika loop lain tertutup. Misalkan RGA 0,50. Artinya, ketika loop lain bekerja, pengaruh perintah itu menjadi dua kali lipat, sehingga loop bisa terlalu agresif. RGA 1,00 berarti loop lain tidak berpengaruh. RGA 2,00 berarti pengaruhnya tinggal separuh. Kalau negatif, arah responsnya terbalik. Dengan demikian, kami memilih pasangan yang positif dan paling dekat dengan 1.

- **Mengapa dua kompresor PR saling memengaruhi?** Karena keduanya bekerja pada aliran refrigeran siklus PR yang sama. Bila salah satunya berubah, laju alir dan tekanan di siklus itu ikut berubah.
- **Apakah RGA sudah cukup?** Belum. RGA di sini hanya untuk steady state di satu titik operasi. Kestabilannya diperiksa di model dinamik pada B400.
- **Apa itu indeks Niederlinski?** Syarat perlu kestabilan pasangan. Nilainya 1,93 untuk c dan 1,67 untuk PI, keduanya positif. Positif belum membuktikan stabil.

## Slide 102. Perpindahan daerah

**Saat batas aktif berubah, variabel yang dikendalikan berganti tanpa membuat perintah melonjak.**

Selector adalah mekanisme yang memilih salah satu dari beberapa perintah kendali untuk satu aktuator. Krishnamoorthy dan Skogestad memakai selector untuk berganti variabel saat batas aktif berubah. Alat kami berbeda: daerahnya dipilih dari peta gangguan, sehingga petanya harus diperiksa di B400. Kata kunci berikutnya adalah konfirmasi dan dwell time. Konfirmasi adalah menunggu tiga sampel berturut-turut sebelum pindah, sedangkan dwell time adalah waktu minimum antara dua perpindahan. Supaya mulus, output pengendali baru disamakan dulu dengan perintah terakhir.

- **Mengapa memakai peta, bukan selector saja?** Karena yang berganti adalah H dan cs sekaligus, bukan satu perintah saja. Konsekuensinya, peta yang salah membuat daerah yang dipilih ikut salah.
- **Apa akibatnya bila perpindahannya tidak mulus?** Perintah kompresor atau valve bisa melonjak tiba-tiba. Batas lonjakannya 1% rentang.

## Slide 103. Tabel setpoint

**Tabel setpoint cocok bila gangguannya terukur, tetapi tabel tidak melihat hal di luar indeksnya.**

Ham dkk. menghitung setpoint hemat energi untuk pendingin data center sebelum operasi. Hasilnya disimpan di tabel dengan dua indeks, yaitu beban dan suhu wet-bulb udara luar. Cara ini sederhana. Lalu mengapa kami tidak memakainya? Misalkan laju gas dan suhu air laut sama, tetapi komposisi gasnya berbeda. Tabel dua indeks tetap memberi setpoint yang sama. SOC dapat merespons, asalkan perubahan itu terlihat pada 17 pengukuran. Kata kunci: tabel membaca gangguan, sedangkan SOC membaca keadaan plant.

- **Bukankah komposisi bisa ditambahkan sebagai indeks?** Bisa, tetapi komposisinya harus diukur, dan jumlah titik tabel bertambah cepat setiap kali indeks ditambah.
- **Apakah SOC selalu menangkap perubahan komposisi?** Tidak selalu. Syaratnya, perubahan itu harus terlihat pada pengukuran yang dipakai.

## Slide 104. Deteksi kabel analog putus

**Nilai awal B300 terlalu lambat mendeteksi kabel putus, sehingga pull-up dan kapasitornya diperkecil di B400.**

Saat kabel putus, pull-up menarik tegangan ke 3,3 V. Kalau tegangan melewati ambang, alat tahu kabelnya putus. Mengapa nilai B300 lambat? Karena resistor 100 kΩ harus mengisi kapasitor 10 µF, sehingga perlu 1,79 sampai 2,40 s. Usulannya 10 kΩ dan 1 µF, sehingga tegangan naik dalam 22 sampai 28 ms. Setelah ditambah giliran ADC, rerata 6 sampel, dan scan, BACKUP tercapai dalam 238 ms. Kondisi terburuknya 283 ms, dengan batas 300 ms. Angka ini hasil hitungan dan harus diuji sebelum PCB dipesan.

- **Jadi, apakah B300 belum memenuhi S06?** Untuk kabel analog putus, belum. Untuk frame digital yang hilang, sudah. Kami menemukannya lewat hitungan dan sudah menyiapkan usulan perbaikannya.
- **Apa yang terjadi selama tegangan naik?** Bacaannya masih tampak wajar. Karena itu, BACKUP menahan perintah dari sebelum kenaikan tersebut.
- **Apakah semua kerusakan terdeteksi pull-up?** Tidak. Hubung singkat ke ground dan sinyal beku diperiksa lewat laju perubahan dan perbandingan dengan D1.

## Slide 105. Dasar deteksi kabel putus

**Nilai di luar rentang ukur dipakai sebagai tanda kerusakan, sama seperti prinsip 4–20 mA di industri.**

Pada loop 4–20 mA, NAMUR NE43 memakai 3,8 sampai 20,5 mA untuk pengukuran. Di bawah 3,6 mA atau di atas 21 mA berarti ada kegagalan. Alat kami memakai prinsip yang sama pada tegangan: 0 sampai 3,0 V adalah pengukuran, sedangkan di atas 3,05 V berarti kabel putus. Apa konsekuensinya? Kapasitor yang lebih kecil menaikkan frekuensi batas filter dari 15,9 menjadi sekitar 159 Hz. Noise yang lolos lebih banyak, sehingga S07 harus diuji ulang.

- **Apakah bias +5% bisa disangka kabel putus?** Bisa, bila sinyalnya di atas 2,90 V, karena bias 150 mV membawanya melewati 3,05 V. Jadi, uji bias dijalankan di bawah nilai itu.
- **Apakah buffer sanggup mencapai 3,0 V?** Ya. Output MCP6002 dapat mencapai 25 mV dari catu, jadi pada catu 3,3 V masih ada ruang.

## Slide 106. Output pada mode FAULT

**Pada mode FAULT, uji dihentikan dan perintah tidak lagi ditahan.**

Apa beda BACKUP dan FAULT? BACKUP menahan perintah terakhir paling lama 10 s, siapa tahu datanya kembali. Setelah itu, perintah lama sudah tidak sesuai dengan kondisi model. Karena itu, alat masuk FAULT: board kilang menghentikan model dan menolak perintah, lalu AO1 dan AO2 turun ke kode 0. D4, log, dan LED tetap berjalan supaya penyebab dan waktunya tercatat. Alat harus kembali ke INIT sebelum menerima konfigurasi lagi. Ini usulan rancangan B400.

- **Bukankah perintah 0 berbahaya untuk kompresor?** Di alat ini tidak, karena modelnya sudah berhenti dan nilai 0 itu tidak dipakai. Yang dikendalikan hanya model, jadi tidak ada peralatan kilang yang ikut berhenti.
- **Bagaimana bila ESP32 yang mati?** Board kilang mendeteksi bahwa frame berhenti datang, lalu berhenti sendiri.

## Slide 107. Letak tiap error di saluran ukur

**Dari 3,24 mV, sekitar 2,59 mV berasal dari DAC, terutama karena referensinya mengikuti tegangan 3,3 V.**

DNL menjawab apakah tinggi suatu anak tangga sama dengan anak tangga lainnya. INL menjawab apakah posisi tangga menyimpang dari posisi ideal. Pada gambar, hanya satu anak tangga yang terlalu tinggi. Namun, semua anak tangga sesudahnya ikut bergeser, sehingga INL-nya tetap ada. Kalibrasi 11 titik mengoreksi penyimpangan di titik yang diukur. Drift VDD paling besar karena MCP4725 memakai catu 3,3 V sebagai referensi.

- **Bagaimana kalau kalibrasi tidak mengurangi INL?** Error-nya menjadi 14,32 mV, atau 16,02 mV bila multimeter ikut dihitung, yaitu 0,53% rentang. Batas S07 30 mV, jadi masih lulus menurut hitungan.
- **Apa itu drop ground?** Ground kedua board tidak persis sama karena ada arus di kabelnya. Dengan 84 mΩ dan 3 mA, bedanya 0,25 mV. Anggap saja lantai kedua ruangan berbeda tinggi, sehingga tinggi benda yang sama terbaca berbeda.
- **Mengapa filter RC menambah error?** ADC menarik arus kecil lewat resistor 1 kΩ. Impedansi input ADC 6 MΩ, jadi tegangannya turun 0,017%.
- **Apakah offset buffer berasal dari datasheet?** Bukan, 0,10 mV adalah nilai rancangan setelah kalibrasi. Nilai ini diperiksa pada uji satu kanal.

## Slide 108. Dua detik di kedua board

**Periode adalah jarak antarmulai, sedangkan lama hitung adalah waktu yang benar-benar dipakai.**

Selama 2 s, model kilang dihitung 40 kali, loop PI bekerja 20 kali, dan SOC 2 kali. Perlu saya tekankan, periode 50 ms bukan berarti hitungannya memakan 50 ms. Batasnya 5 ms, sehingga sisanya untuk I/O, log, dan Wi-Fi. Kedua board bekerja bersamaan, karena masing-masing punya prosesor sendiri. Di dalam ESP32, lima loop PI dihitung bergantian dalam satu scan, bukan paralel.

- **Mengapa SOC lebih lambat daripada PI?** SOC mengubah setpoint, sedangkan PI mengejarnya. Kalau setpoint berubah sebelum PI sempat mengejar, keduanya saling mengganggu.
- **Apa yang terjadi bila hitungan model terlambat?** Keterlambatannya dicatat. Tiga kali berturut-turut melewati tenggat 50 ms, alat masuk FAULT.
- **Dari mana 1.909 µs?** Dari pengujian Seeed Studio pada Jetson Orin Nano Super dengan kernel Linux standar. Itu bukan hasil ukur kami. Cadangannya adalah jadwal 25 ms atau kernel PREEMPT_RT.

## Slide 109. Ketelitian sensor suhu LNG

**Error 0,4 K masuk akal untuk sensor yang dikalibrasi, tetapi terlalu optimistis untuk sensor kelas B tanpa kalibrasi.**

Angka 0,4 dan 0,6 K adalah skenario, bukan angka dari datasheet sensor tertentu. Lalu seberapa teliti sensor industri? Toleransi Pt100 kelas B membesar saat suhunya menjauh dari 0 °C. Pada −155 °C, nilainya ±1,08 K. Kelas A kumparan kawat hanya berlaku sampai −100 °C, jadi tidak mencakup suhu LNG. Namun, toleransi bukan batas terbaik sensor. NIST mengalibrasi termometer platinum industri pada −196 °C dengan ketidakpastian 2,3 mK. Dengan demikian, kalibrasi tiap sensor sangat menentukan.

- **Mengapa tidak memakai 1,08 K sebagai skenario?** Itu kasus sensor kelas B tanpa kalibrasi. Skenario 0,4 K mengandaikan tiap sensor suhu LNG dikalibrasi, sehingga kalibrasi itu menjadi syaratnya.
- **Apakah 2,3 mK berarti sensor di kilang seteliti itu?** Tidak. Itu ketidakpastian kalibrasi di laboratorium. Di lapangan masih ada pengaruh pemasangan, kabel, dan drift.

## Slide 110. Harga dan pembanding board kilang

**Jetson memberi ruang komputasi yang longgar, tetapi Raspberry Pi 5 layak diuji bila alat diperbanyak.**

Berapa besar komputasi yang dibutuhkan? Satu hitungan model memerlukan sekitar 0,5 ms di komputer x86 2,3 GHz, sedangkan batasnya 5 ms. Artinya, board boleh sekitar sembilan kali lebih lambat daripada komputer itu. Mengapa Jetson? Enam intinya memberi ruang untuk memisahkan model, I/O, log, dan Wi-Fi. Perlu saya sampaikan juga, GPU-nya tidak dipakai oleh model kilang. Harga Raspberry Pi 5 sekitar setengahnya. Jadi, bila alat ini diperbanyak, S01 di board itu diuji dulu dengan program yang sama.

- **Apakah Jetson berlebihan?** Dari sisi GPU, ya. Dari sisi CPU, belum bisa dipastikan, karena waktu hitung di ketiga board belum diukur.
- **Mengapa Raspberry Pi 5 tidak ada di matriks B300?** Yang dinilai di B300 adalah Raspberry Pi 3 Model B, dengan skor 3,24 dibanding 4,38 untuk Jetson.

## Slide 111. Mengapa bukan separuh atau dua kali nilai TA: wajib lulus

**Nilai TA dipilih di tengah: separuhnya terlalu ketat, sedangkan dua kalinya mulai merusak fungsi alat.**

Cara menjelaskannya adalah bertanya, bagaimana kalau angkanya diganti? Misalkan S07 menjadi 2%, setara 0,4 K. Itu sama besar dengan error sensor yang ingin ditiru, jadi alat tidak bisa membedakan keduanya. Kalau menjadi 0,5%, perkiraan terburuk 16,02 mV sudah melewatinya. Contoh lain, S06 tidak bisa 150 ms karena batas umur frame saja 200 ms.

- **Bila latensi terukur 40 ms, apa yang dilaporkan?** Tetap 40 ms, dengan keterangan bahwa syarat 100 ms terpenuhi. Alat dinilai terhadap kolom TA, tetapi nilai ukurnya tidak disembunyikan.
- **Mengapa daya tidak dibuat 15 W?** Karena mode 25 W board kilang sudah tidak muat.

## Slide 112. Mengapa bukan separuh atau dua kali nilai TA: kinerja

**Batas kinerja memberi ruang yang wajar tanpa menyembunyikan pengaruh gangguan.**

Contohnya S14. Overshoot 15% dari step 5% rentang setara 0,15 K pada suhu LNG. Kalau dua kali lipat, menjadi 0,30 K dan jarak ke batas proses berkurang. Kalau separuh, baru satu loop yang disimulasikan, sehingga kami belum bisa menjanjikannya. Untuk S37, 10% berarti 2 K pada suhu LNG, dan itu dapat mengubah status batas dari tidak aktif menjadi aktif.

- **Mengapa S29 bukan 16 jam?** Delapan jam mewakili satu sesi kerja lab. Target yang lebih panjang, yaitu 24 jam, ada di kolom Ideal.
- **Mengapa S23 120 s?** Karena dua kalinya, yaitu 240 s, sudah memakan 27% dari jatah pemasangan 15 menit.

## Slide 113. Overshoot, indeks biaya, dan durasi uji

**Model yang lolos S38 belum tentu lolos batas overshoot, sehingga S14 tetap diuji langsung.**

Misalkan PI disetel dengan τ 4 s dan θ 1 s. Ternyata τ sebenarnya 20% lebih kecil dan θ 20% lebih besar. Overshoot-nya menjadi 16,5%, melewati batas 15%, padahal τ-nya masih di dalam toleransi S38. Karena itu, kelima loop diuji satu per satu. Lalu soal S27: 1% dari J* nominal adalah 182 USD/jam, jauh di atas kerugian 0,65 USD/jam. Artinya, S27 hanya memeriksa kebenaran hitungan. Untuk kerugian kecil, selisih biaya dua uji dihitung langsung dari log.

- **Apa yang dibuktikan oleh 8 jam tanpa kegagalan?** Hanya batas bawah waktu rata-rata antarkegagalan, yaitu 2,67 jam dengan keyakinan 95%. Jadi, S29 memeriksa satu sesi kerja, bukan umur alat.
- **Apakah 0,1% frame hilang selalu aman?** Belum tentu. Frame yang hilang satu-satu tidak memicu BACKUP, tetapi dua yang berurutan memicunya. Karena itu, urutannya ikut dibaca dari nomor frame.

## Slide 114. Asal angka latensi 11,1 ms

**Hanya waktu di kabel yang dihitung. Waktu proses di board masih anggaran, belum diukur.**

Frame D1 berisi 27 pengukuran, masing-masing 4 byte, jadi 108 byte. Ditambah 7 byte untuk header, nomor urut, jenis, panjang, dan CRC, totalnya 115 byte, dan kami menganggarkan 120. UART mengirim 10 bit untuk setiap byte, karena ada satu start bit dan satu stop bit. Maka, 1.200 bit dibagi 460.800 bit per detik sama dengan 2,6 ms. Dengan cara yang sama, D2 68 byte memerlukan 1,5 ms.

- **Dari mana 0,5 ms, 5 ms, dan 1 ms yang lain?** Itu anggaran waktu, bukan hasil hitungan atau pengukuran. Pemeriksaan CRC dianggarkan 0,5 ms, SOC dan PI 5 ms, dan jitter 1 ms. Nilai sebenarnya diukur dengan logic analyzer di awal B400.
- **Mengapa mengirim 27 pengukuran, padahal SOC hanya memakai 17?** Sepuluh sisanya untuk menjaga batas, superheat, dan pemantauan.
- **Mengapa baud rate-nya 460.800?** Supaya frame D1 selesai dalam 2,6 ms, kurang dari 5% periode scan 100 ms.

## Slide 115. Asal waktu tulis DAC lewat I2C

**Menulis satu DAC hanya perlu 27 clock, atau 67,5 µs pada 400 kHz.**

Misalkan kode yang dikirim 2048, separuh dari 4096 kode. ESP32 mengirim tiga byte lewat I2C: alamat DAC, lalu dua byte yang membawa 12 bit data. Setiap byte diikuti satu bit ACK, jadi 3 dikali 9 sama dengan 27 clock. Pada 400 kHz, lamanya 67,5 µs, dan output-nya menjadi 1,65 V. Untuk dua DAC, 135 µs. Kami menganggarkan 0,5 ms supaya ada ruang untuk start, stop, dan antrean I2C.

- **Mengapa ADC tidak dihitung di 11,1 ms?** Karena 11,1 ms dihitung sejak frame D1 dikirim sampai perintah keluar. Waktu baca ADC dan filter masuk ke tunda jalur ukur, sekitar 0,13 s, dan sudah ikut diperhitungkan di penyetelan PI.
- **Dari mana 96 ms?** ADC bekerja 250 sampel per detik, jadi 4 ms per saluran. Empat saluran dibaca bergantian dan dirata-rata enam sampel, sehingga 4 × 4 × 6 sama dengan 96 ms.
- **Apakah kode 2048 berarti perintah 50%?** Tidak. Rentang sinyal kami 0–3,0 V, sedangkan DAC sampai 3,3 V. Perintah 50% setara 1,50 V, atau kode 1862.

## Slide 116. Jaringan pekerjaan dan float

**Ada dua jalur yang sama-sama kritis, yaitu PCB dan program board kilang.**

Float adalah waktu yang boleh terlambat tanpa menggeser tenggat. Jalur pertama adalah rantai sinyal, desain PCB, cetak PCB, lalu perakitan. Jalur kedua adalah model kilang di board, lalu program M2. Keduanya bertemu di integrasi, kegiatan 3.8. Dengan demikian, bila salah satunya terlambat lebih dari satu minggu, integrasi dan semua kegiatan sesudahnya ikut mundur. Sebaliknya, pembelian modul masih punya float empat minggu.

- **Apa arti area abu-abu di Gantt chart?** Libur nasional, cuti bersama, dan UTS. Minggu Idulfitri 8–12 Maret tidak dihitung sebagai minggu kerja.
- **Apa arti garis tipis setelah batang?** Itu float. Batangnya adalah waktu kerja, sedangkan garisnya adalah kelonggaran.
- **Bagaimana kalau PCB terlambat?** PCB dipesan 4 Februari dan paling lambat 12 Februari. Bila tetap terlambat, rangkaian dirakit dulu di perfboard.

## Slide 117. Mengapa back-off menambah biaya

**Back-off menjaga batas, tetapi membuat operasi menjauh dari titik termurah.**

Back-off adalah jarak antara setpoint dan batas proses. Mengapa diperlukan? Karena nilai sebenarnya selalu bergerak di sekitar setpoint. Bila setpoint tepat di batas, sebagian waktu batasnya terlewati. Namun, titik termurahnya justru ada di batas. Oleh karena itu, makin besar back-off, makin besar pula biayanya. Dalam simulasi, back-off 0,4 K saja menambah paling besar 147,9 USD/jam. Bila error ukurnya ikut, menjadi 281,4 USD/jam.

- **Kalau begitu, apa gunanya HIL?** HIL mengukur error yang sebenarnya dari perangkat keras. Bila error-nya ternyata kecil, back-off bisa dikecilkan. Bila besar, kita tahu sebelum struktur itu diajukan ke kilang.
- **Apa gunanya SOC kalau ada back-off?** SOC mengurangi kerugian akibat gangguan, sedangkan back-off menjaga batas dari error. Simulasinya menunjukkan, dengan noise ukur saja, kerugian SOC paling besar 0,65 USD/jam.
- **Apakah gambar gelombangnya hasil simulasi?** Bukan, gambar atas hanya ilustrasi. Angka di grafik batang adalah hasil simulasi.

## Slide 118. Konfigurasi dan pemeriksaan saat INIT

**Alat hanya masuk MANUAL bila file konfigurasinya utuh dan kalibrasinya lulus.**

Hash adalah sidik jari file. Hash dihitung sekali saat file dibuat, lalu diperiksa dua kali, yaitu di board kilang dan di board pengendali. Bila satu angka saja di H berubah, hash-nya ikut berubah. Setelah itu, kalibrasi 11 titik dijalankan setiap alat dinyalakan. Kata kuncinya: hash memeriksa apakah file berubah, sedangkan pemeriksaan isi memastikan angkanya masuk akal.

- **Berapa batas lulus kalibrasinya?** B300 belum menetapkannya. Yang sudah ada adalah batas akhir S07, 1% rentang, dan tanda waspada 0,5% rentang di daftar risiko. Angka lulus saat INIT ditetapkan di B400, setelah uji satu kanal.
- **Kalau hash cocok, apakah struktur kendalinya pasti benar?** Tidak. Hash hanya membuktikan filenya sama dengan yang dibuat. Benar atau tidaknya struktur kendali justru yang diuji.
- **Apa isi file konfigurasinya?** Daerah operasi, H, setpoint c, batas dan back-off, setelan PI, tiga rasio, dan hash. Ukurannya paling besar 4 kB.
