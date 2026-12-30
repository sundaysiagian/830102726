<!-- Slide numbers in this file belong to the 63-slide deck. The current deck has 118 slides: see defense/current/README.md. -->
# Modul sidang, versi GPT

Salinan teks otomatis dari `defense/Modul-sidang-4-Jan-versi-GPT.pdf`. Tata letak tabel bisa bergeser dan gambar tidak ikut; kalau ragu, PDF yang berlaku.

## Halaman 1

 TA2627.01.038

 Modul Sidang 4 Januari
 2027
 B100, B200, B300 dan test bench SOC

  Untuk Bennaya: pahami alasan teknis, bukan sekadar menghafal kata-kata.

 Versi belajar ulang, bahasa Indonesia yang lebih langsung. Fokus pada pemilihan kendali,
 spesifikasi, rancangan hardware, pengujian, serta cara menjawab pertanyaan seminar.

 Acuan: modul 88 halaman dan dokumen yang telah dikumpulkan. Tidak mengubah proposal,
 spesifikasi, rancangan, maupun slide resmi.

 Rencana seminar: Senin, 4 Januari 2027, 08.00-10.00. Jadwal resmi perlu dikonfirmasi (kemungkinan salah ketik
 tanggal di tabel panitia).

## Halaman 2

 Peta modul
 Baca berurutan jika masih bingung. Jika sedang latihan sidang, langsung buka bagian yang
 dibutuhkan.

 Hal    Topik                                         Hal   Topik
 .                                                    .

 3      Mulai dari sini: sebenarnya kita membuat      22    B300 - tiga perhitungan yang paling sering
        apa?                                                ditanya

 4      B100 - mengapa pemilihan kendali penting?     23    B300 - hitungan teknis lain dan biaya

 5      B100 - memilih apa yang perlu dikendalikan    24    Model, HIL dan representativitas

 6      B100 - memahami SOC tanpa takut matriks       25    PoC - yang didemokan dan yang belum

 7      B100 - mengapa error bisa membuat biaya       26    B400-B500 - pekerjaan setelah seminar
        naik?

 8      B100 - alur proposal yang harus kamu kuasai   27    Bagaimana keputusan desain dapat
                                                            ditelusuri?

 9      B100 - mengapa SOC menang, bukan              28    Pertahankan desain - tapi jangan menutupi
        metode lain?                                        kelemahan

 10     B100 - finansial dan transisi ke B200         29    Enam kelemahan yang harus kamu akui

 11     B100 - kalau penguji mengecek aturan TA       30    Sepuluh keputusan yang belum ditetapkan

 12     B200 - alat seperti apa yang kita butuhkan?   31    Latihan sidang - B100 dan masalah

 13     B200 - 19 spesifikasi wajib, bagian 1         32    Latihan sidang - produk dan B200

 14     B200 - 19 spesifikasi wajib, bagian 2         33    Latihan sidang - B300 dan perangkat keras

 15     B200 - 26 spesifikasi lainnya                 34    Latihan sidang - status, pembimbing, dan
                                                            keputusan

 16     B300 - memilih arsitektur yang masuk akal     35    Panduan presentasi - slide 1 sampai 6

 17     B300 - bagaimana kotak ini bekerja?           36    Panduan presentasi - slide 7 sampai 12

 18     B300 - ikuti satu sinyal dari awal sampai     37    Panduan presentasi - slide 13 sampai 18
        akhir

 19     B300 - PI dan waktu yang harus dipahami       38    Panduan presentasi - slide 19 sampai 24

 20     B300 - lima mode dan alasan pemilihannya      39    Lembar angka cepat - hafalkan jenis buktinya

 21     B300 - kenapa komponen-komponen ini?          40    Arah belajar dan rujukan

## Halaman 3

 PETA BESAR · PRIORITAS TERTINGGI

 Mulai dari sini: sebenarnya kita membuat
 apa?
 Bennaya, kamu sudah mengerti proses LNG. Jadi kita tidak perlu mengulang cara refrigeran
 menguap atau cara kompresor bekerja. Kita langsung ke alasan tugas akhir ini ada, dan
 mengapa sekarang produknya justru sebuah alat uji.

 Masalah di kilang: ada banyak cara menghasilkan LNG dengan mutu yang sama. Sebagian
 cara lebih mahal dibandingkan yang lain. Ketika suhu air laut, laju gas, atau kondisi lain
 berubah, cara paling murah juga bisa berubah.

 Solusi yang dipilih di B100: Self-Optimizing Control (SOC). Kita ingin membuat kendali
 yang mampu membawa proses mendekati kondisi paling ekonomis tanpa menjalankan
 optimasi berat terus-menerus.

 Produk yang dirancang di B200 dan B300: test bench Hardware-in-the-Loop (HIL). Kita
 tidak punya akses ke kilang sebenarnya, sehingga kilangnya ditiru oleh program dan
 pengendalinya dijalankan pada perangkat keras. Sebagian sinyal melewati rangkaian listrik
 sungguhan.

  Masalah ekonomi kilang → pilih SOC → perlu menguji implementasinya → buat
  alat uji HIL.

 Jangan sampai tiga hal ini tertukar
  Istilah                           Perannya dalam TA

  Metode SOC                        Cara memilih dan menjaga variabel agar operasi mendekati optimum.

  HIL                               Cara menguji pengendali fisik dengan proses virtual secara closed-loop.

  Test bench                        Produk nyata yang tim rancang, bangun, dan verifikasi.

 Kalau Pak Risvan menggunakan alat ini, beliau bisa memuat struktur kendali, menentukan
 suatu skenario, menyuntikkan gangguan, kemudian membandingkan respons dan kerugian
 ekonomi di dalam model.

 Bukan mini plant, bukan DCS Hammerfest, dan bukan alat yang sudah terbukti menghemat
 biaya kilang asli. Ini rancangan alat penelitian skala lab. Dokumen B100-B300 telah
 ditandatangani; B400 dan B500 belum dimulai. Emulator dan demo laptop satu loop sudah
 ada; belum ada hasil ukur dari prototipe HIL.

  Latihan: jelaskan produk dalam 20 detik, tanpa menyebut nama Jetson, ESP32,
  atau rumus apa pun.

 Sumber: START-HERE §3; B100 h.5, 13, 15; slide 6-7.

## Halaman 4

 KONSEP · SEBELUM MASUK KE AHP

 B100 - mengapa pemilihan kendali
 penting?
 Bayangkan ada tiga pengaturan kompresor dan valve yang sama-sama menghasilkan LNG
 -155 °C. Pengaturan A membutuhkan 150 MW, B 140 MW, C 145 MW. Angka ini hanya
 ilustrasi. Kalau semua batas aman terpenuhi dan produksinya sama, B paling menarik.

 Namun, ketika kondisi berubah, pengaturan B mungkin bukan lagi yang termurah. Kendali
 biasa bisa menjaga suhu tetap sesuai target, tetapi belum tentu mengatur seluruh proses
 agar biaya paling kecil.

 Kendali regulasi menjaga proses tetap stabil dan memenuhi setpoint. Optimasi ekonomi
 mencari setpoint atau kombinasi keputusan yang paling murah. Keduanya berkaitan, tetapi
 tidak identik.

 Apa sebenarnya yang dicari?
 J adalah biaya operasi per jam dalam model v10: biaya bahan bakar turbin gas dan CO₂.
 Tidak termasuk gaji, perawatan, dan biaya gas umpan. J* adalah biaya minimum model
 untuk gangguan yang sama, dengan semua batas proses terpenuhi.

  Kerugian ekonomi = J - J*. Ini biaya tambahan dibandingkan optimum, bukan
  rugi usaha.

 Contoh (ilustrasi): optimum untuk kondisi air laut saat ini Rp100/jam, tetapi kendali kita
 membuat proses bekerja dengan biaya Rp105/jam. Loss = Rp5/jam. Bila air laut menghangat
 dan optimum baru Rp110/jam, kenaikan Rp10 itu sendiri bukan loss kendali. Yang menjadi
 loss adalah selisih antara biaya kita dan optimum baru.

 Pada kondisi nominal v10, J* = 18.219,95 USD/jam: bahan bakar 11.663,05 + CO₂ 6.556,90.
 Daya kompresor 139,52 MW. Semuanya hasil simulasi, bukan biaya aktual Hammerfest.
 Kondisi nominal: air laut 6 °C, gas masuk 12 °C dan 62 bar, sekitar 627 ton/jam; LNG keluar
 -155 °C.

 Air laut 6 → 9 °C menaikkan optimum model menjadi sekitar 18.832 USD/jam. Kita tidak
 menjanjikan menghapus kenaikan itu; kita ingin mengurangi biaya tambahan akibat
 pengaturan yang kurang optimal.

  Latihan: jika J* berubah dari 100 ke 120 dan J aktual model 126, berapa loss? 6,
  bukan 26.

 Sumber: modul lama §1.4, 2.1; B200 h.14; slide 42.

## Halaman 5

 KONSEP · DERAJAT KEBEBASAN DAN BATAS AKTIF

 B100 - memilih apa yang perlu
 dikendalikan
 Sebelum menentukan algoritma, kita harus memahami apa saja yang masih bisa diatur.

 Bayangkan sebuah proses memiliki dua kenop. Satu kenop harus digunakan untuk menjaga
 kondisi produk, sehingga tidak bisa digunakan sesuka hati. Kenop yang tersisa bisa dipakai
 untuk mengurangi biaya. Inilah intuisi degree of freedom (DOF): banyaknya keputusan
 independen yang masih bebas.

 Batas aktif adalah batas yang tepat tersentuh di titik optimum. Misalnya LNG tidak boleh
 lebih hangat dari -155 °C. Bila mendinginkan lebih jauh lebih mahal, titik ekonomis
 cenderung berada tepat pada -155 °C.

 Perhitungan di model v10
  Batas aktif nominal          Jumlah                            Makna

  Suhu LNG                     1                                 Produk harus ≤ -155 °C

  Superheat compressor         4                                 Minimum 10 K, agar uap cukup jauh dari kondisi
  suction                                                        mengembun

  Kemampuan heat               4                                 Luas/kemampuan perpindahan panas terbatas
  exchanger (UA)

  Tekanan discharge SR         1                                 Maksimum 60 bar di model

  Daya motor LR                1                                 Batas kemampuan motor

  Pengembunan PR               1                                 Refrigeran perlu mengembun

  Total                        12                                Dari 16 besaran operasi, tersisa 4

 16 besaran operasi terdiri dari empat suhu gas di outlet heat exchanger, delapan tekanan
 dan empat laju alir refrigeran. Pada R1, 12 batas aktif menghabiskan 12 DOF (dengan asumsi
 independen). Tersisa empat DOF yang harus dipakai dengan baik.

 Pada R2, satu batas pengembunan SR tambahan menjadi aktif sehingga tersisa tiga DOF.
 Jadi struktur SOC juga berubah.

 Jangan mencampurkan hitungan v10 dengan makalah Jensen & Skogestad: mereka
 menghitung 26 variabel, dikurangi 12 batas aktif dan 1 throughput, tersisa 13; sembilan
 komposisi ditahan tetap, tersisa empat. Daftar variabelnya berbeda.

  Latihan: mengapa tepat menjaga suhu LNG saja tidak otomatis berarti biaya
  optimum? Karena masih ada keputusan bebas lain.

 Sumber: modul lama §2.2; slide 42; Jensen & Skogestad (2006).

## Halaman 6

 KONSEP · C = HY

 B100 - memahami SOC tanpa takut
 matriks
 Intinya bukan membuat mesin yang bisa berpikir sendiri. SOC adalah cara menentukan
 variabel yang tepat untuk dijaga agar kita otomatis tetap dekat optimum ketika kondisi
 berubah.

 Misalkan ada dua pengukuran y1 dan y2 (sudah dinormalisasi). Kita gabungkan keduanya
 dengan bobot:

  c = 0,6 × y1 + 0,4 × y2

  Kondisi                                       y1              y2               c

  Optimum awal                                  10              20               14

  Optimum setelah gangguan                      12              17               14

  Sesaat setelah gangguan                       12              20               15,2

 Perhatikan: masing-masing pengukuran di optimum berubah, tetapi kombinasinya tetap 14.
 Kalau pengendali menjaga c = 14, proses bisa bergerak mendekati optimum baru tanpa
 perlu menghitung optimasi lagi pada saat operasi. Ini contoh ilustrasi, bukan matriks H
 proyek. Banyak pasangan lain juga menghasilkan 14, sehingga H perlu dirancang dari model,
 bukan dipilih asal-asalan.

 Pada proyek: y berisi 17 pengukuran; H adalah matriks bobot yang dipilih offline; c adalah
 kombinasi pengukuran yang dijaga; c_s adalah nilai targetnya. R1 punya H 4 × 17, R2 3 ×
 17. H tiap daerah dipilih dengan mempertimbangkan bagaimana optimum bergerak dan
 kesalahan pengukuran.

 SOC tidak menggantikan PI. SOC menentukan apa yang ingin dijaga. PI melakukan
 tindakan untuk mengurangi error. Setpoint lapisan bawah akan disesuaikan oleh lapisan
 SOC; pemetaan tiap c ke setpoint tertentu belum ditetapkan di dokumen.

 Mengapa kita perlu pindah daerah?
 Kalau daftar batas aktif berubah, jumlah DOF berubah. H yang tepat di R1 belum tentu tepat
 di R2. Model menemukan R1 pada 20 dari 23 kasus yang feasible dan R2 pada tiga kasus
 (laju gas -3% dengan air laut +3 K). B200 menargetkan pindah daerah ≤ 3 s dan salah
 pindah karena noise ≤ 1/jam. Variabel/ambang perpindahannya belum dipastikan.

  Coba hitung c ketika y1 = 12 dan y2 = 18. Hasil 14,4; pengendali perlu
  menurunkannya menuju 14.

 Sumber: modul lama §2.3, 2.7, 8.5; slide 42.

## Halaman 7

 KONSEP · BACK-OFF DAN RASIO REFRIGERAN

 B100 - mengapa error bisa membuat
 biaya naik?
 Bayangkan target asli -155 °C. Sensor meleset -0,4 K: ia membaca -155 °C saat suhu asli
 -154,6 °C. Pengendali mengira semuanya benar, padahal produk terlalu hangat.

 Salah satu solusinya adalah menggeser setpoint ke -155,4 °C. Pergeseran menjauhi batas ini
 disebut back-off: jarak aman. Untuk batas bawah superheat 10 K, arahnya kebalikan, yaitu
 lebih besar daripada 10 K. Jarak aman tidak gratis: kompresor bisa bekerja lebih berat.

  Loss terbesar terhadap             Apa yang dimasukkan dalam simulasi
  optimum

  0,65 USD/jam                       Noise pada 17 pengukuran SOC saja

  147,9 USD/jam                      Back-off saja pada kondisi akurasi sensor ±0,4 K

  281,4 USD/jam                      Back-off dan error ukur sekaligus, ±0,4 K (1,54% J*)

  417,2 USD/jam                      Back-off dan error ukur, ±0,6 K

 Jangan jumlahkan angka ini. Masing-masing adalah hasil simulasi tersendiri; bukan angka
 penghematan. Dari 33 kombinasi gangguan, hanya 23 punya optimum feasible. Tiap kasus
 menggunakan satu kombinasi error, jadi ini bukan estimasi statistik risiko. Slide 42 dan
 program berbeda tentang cara error diambil; jangan menebak.

 Lalu ratio control dipakai untuk apa?
 Komposisi refrigeran memengaruhi proses pendinginan dan biaya. Kendali rasio FF-1 (LR),
 FF-2 (SR), FF-3 (PR) mengatur aliran penambah refrigeran (make-up) sebagai rasio terhadap
 aliran refrigeran sirkulasi. Di desain, target rasio dimuat lewat konfigurasi dan PI mengatur
 valve. Rasio ini tidak berarti komposisi seluruh inventory langsung berubah sesuai perintah;
 perlu waktu dan sumber bahan yang tepat.

 Simulasi nominal memberi manfaat komposisi 163,25 USD/jam dengan asumsi sumber etana
 dan propana tambahan. Jika hanya menggunakan sumber yang tercantum pada P&ID,
 manfaatnya nol dalam kajian lanjutan. Sumber dan jalur pembuangan refrigeran tambahan
 belum dipastikan. Jangan menjadikan 163,25 sebagai penghematan terjamin.

  Kalau penguji meminta bukti penghematan: bedakan loss yang diperkirakan
  oleh model dari penghematan yang harus dibuktikan dengan data fasilitas
  nyata.

 Sumber: modul lama §1.3, 2.4, 8.4; B200 h.14; slide 23, 35, 42.

## Halaman 8

 DOKUMEN · P → N → K

 B100 - alur proposal yang harus kamu
 kuasai
 B100 adalah proposal, bukan dokumen pemilihan board. Tujuannya memastikan kita tahu
 masalah mana yang ingin dijawab dan memilih konsep berdasarkan kebutuhan yang
 diturunkan dari masalah itu.

  Masalah                                         Kebutuhan                           Bobot

  P1 Loss saat kondisi berubah                    N1 Kinerja ekonomi                  0,394

  P2 Penyesuaian operasi bisa mengenai            N2 Batas proses dipenuhi (gugur)    0,124
  batas

  P3 Data dan waktu perintah belum                N3 Perintah tepat waktu (gugur)     0,234
  ditetapkan

  P4 Cara penggunaan belum dirancang              N4 Mudah digunakan                  0,124

  P5 Belum ada uji kinerja fisik                  N5 Hasil uji terekam dan terulang   0,124

 Kano mengelompokkan kebutuhan: ada yang wajib dan ada yang kinerjanya makin baik
 makin bernilai. Syarat gugur = alternatif tidak boleh melewati batas minimum. Bobot =
 membedakan seberapa baik alternatif yang sudah lolos. Karena itu, batas proses boleh
 memiliki bobot 0,124 sekaligus merupakan syarat gugur.

 AHP (Analytic Hierarchy Process) mengubah penilaian berpasangan menjadi bobot.
 Misalnya tim menilai ekonomi dua kali lebih penting daripada data/perhitungan, dan tiga kali
 dari masing-masing tiga kriteria sisanya. Rata-rata geometrik baris = (1 × 2 × 3 × 3 ×
 3)^(1/5) ≈ 2,22. Setelah dinormalisasi dengan jumlah 5,64, bobotnya 0,394. Bobot adalah
 penilaian tim, bukan hasil pengukuran.

 Consistency ratio ≈ 0,002, lebih kecil dari 0,10; artinya perbandingan relatif konsisten.
 Bukan berarti preferensi tim objektif atau benar mutlak.

 Siapa stakeholder?
 Di B100, pengguna kendali nantinya adalah insinyur kendali dan operator; pemilik fasilitas
 menanggung biaya. Di B200-B300, pengguna test bench adalah peneliti/perancang struktur
 kendali, termasuk calon pengguna Pak Risvan. Operator Hammerfest tidak diwawancarai.
 Literatur dan evaluasi ahli dipakai sesuai jalur yang dibolehkan Pedoman bila pengguna tidak
 dapat diakses.

  Bisa jelaskan dalam satu kalimat bagaimana P5 menjadi alasan produk HIL?

 Sumber: B100 h.12-18, 28-29; modul lama §3.1, 3.5.

## Halaman 9

 DOKUMEN · ALTERNATIF SOLUSI

 B100 - mengapa SOC menang, bukan
 metode lain?
 Misalkan air laut menghangat dari 6 ke 8 °C. Tiga alternatif bisa merespons dengan cara
 berbeda.

  Metode                       Cara kerja                     Keterbatasan                    Skor

  Penjadwalan setpoint         Lihat gangguan, ambil target   Gangguan perlu diketahui;       0,243
                               dari tabel yang disiapkan      cakupan tabel terbatas

  Self-Optimizing Control      Tahan kombinasi c di target,   H berlaku dekat kondisi/range   0,403
                               dengan feedback                yang didesain

  Feedback RTO                 Perkirakan arah perubahan      Perlu model/estimator,          0,353
                               biaya dan optimalkan saat      komputasi, serta pemeliharaan
                               berjalan                       model

 Kenapa SOC? Perhitungan berat dipindahkan ke tahap desain. Saat operasi, pengendali
 menggunakan matriks dan feedback yang relatif sederhana. SOC menang secara
 keseluruhan berdasarkan kriteria proposal, bukan karena terbukti selalu paling ekonomis.
 RTO justru mendapat skor lebih baik khusus aspek ekonomi.

 Perhitungan skor SOC: 0,394×0,309 + 0,234×0,582 + 0,124×0,444 + 0,124×0,286 +
 0,124×0,444 ≈ 0,403.

 Sensitivitas: RTO akan menang jika bobot kerugian ekonomi naik melewati 0,4885, atau
 bobot penanganan batas melewati 0,2553, dengan perbandingan bobot lain tetap. Artinya
 keputusan dapat berubah jika kebutuhan pengguna berubah. Skor adalah penilaian B100.

 Kalau ditanya MPC?
 Model Predictive Control meramalkan respons proses beberapa langkah ke depan, lalu
 memilih aksi kendali dari hasil optimasi tersebut. MPC ekonomi mempertimbangkan biaya
 dalam optimasi. Ini tidak sama persis dengan RTO: MPC biasanya bekerja pada horizon
 dinamik dan RTO lazimnya mencari target operasi ekonomi. Keduanya bisa dikombinasikan
 dengan SOC.

 Jawaban jujur: MPC tidak dibandingkan terpisah dalam AHP B100. Pilihan saat itu fokus
 pada kapan optimasi dilakukan dan kompleksitas implementasi. Jangan mengatakan AHP
 telah membuktikan bahwa SOC lebih baik dari MPC.

  Saat sidang: SOC adalah metode yang dipilih atas pertimbangan kebutuhan dan
  implementabilitas, bukan klaim superioritas universal.

 Sumber: B100 h.15-18; modul lama §3.2, 8.2; slide 5, 43.

## Halaman 10

 DOKUMEN · TIGA JENIS BIAYA YANG JANGAN DICAMPUR

 B100 - finansial dan transisi ke B200
  Angka                              Artinya

  Rp1,11 juta                        Rencana uang tunai untuk prototipe pada B100; berubah menjadi
                                     Rp1.247.500 di B300

  Rp37,41 juta                       Nilai pengembangan B100: jam kerja 640 × Rp50.000, alat milik tim Rp4
                                     juta, operasional Rp0,3 juta, tunai Rp1,11 juta

  36,38 MWh/tahun                    Titik impas ilustratif bagi penerapan kendali di kilang

  Rp5,334 juta                       Perkiraan biaya membuat ulang satu unit test bench, termasuk nilai board
                                     yang sudah dimiliki

 Titik impas artinya manfaat minimum agar pengeluaran dan manfaat, dalam nilai sekarang
 (NPV), seimbang. B100 mengasumsikan investasi Rp100 juta, biaya operasi Rp10 juta/tahun,
 tarif listrik Rp1 juta/MWh, 5 tahun, diskonto 10%. Faktor anuitas (1-1,1^-5)/0,10 = 3,7908.
 Jadi (100/3,7908 + 10)/1 = 36,38 MWh/tahun. Semua input ini ilustratif, bukan data Equinor.

 Jika investasi dan biaya operasi dikali sepuluh, titik impasnya 363,8 MWh/tahun. B100
 memakai model literatur 95.449 MWh/tahun (10,896 MW × 8.760 jam), bukan model v10
 139,52 MW. 363,8/95.449 ≈ 0,38%. Ini bukan bukti kelayakan nyata.

 Mengapa produk berubah?
  B100                               B200 dan B300

  Pengatur setpoint untuk            Alat HIL itu sendiri; SOC merupakan objek pengujian
  proses MFC, diuji lewat HIL

  Operator dan insinyur              Peneliti kendali sebagai pengguna test bench
  kendali sebagai pengguna
  kendali

  Target loss energi per ton         Penghematan merupakan hasil model/diskusi, bukan syarat lulus alat
  LNG ≤ 2% (SP1)

  Model awal SRK, air laut           v10 Peng-Robinson; rentang uji 6-9 °C; 100-103%
  4/7/11 °C; feed 90/100/110%

  Manfaat komposisi 2,22%            163,25 USD/jam dalam asumsi khusus; bukan ukuran yang sama
  daya di titik nominal

 Slide 6 menjembatani perubahan: P5 di B100 dan prototipe HIL sudah disebut di proposal;
 B200/B300 merinci alat yang bisa dibangun dan diuji tim. Bukan berarti masalah awal sudah
 selesai.
 Sumber: B100 h.5, 13, 15, 20-21, 26, 31; B300 h.16; slide 6, 38.

## Halaman 11

 DOKUMEN · KETAHUI APA YANG DIPERTAHANKAN DAN APA YANG DIAKUI

 B100 - kalau penguji mengecek aturan TA
 Ini bukan pertanyaan termodinamika. Penguji bisa memeriksa apakah cara tim menyusun
 proposal mengikuti Pedoman, template, dan materi perancangan.

  Pertanyaan                       Posisi yang bisa dijelaskan

  Mengapa analisis 5W1H?           Pedoman h.19 dan materi Problem Formulation memakai 5W1H; lima W
                                   template tetap ada.

  Masalah harus nyata, bukan       Perubahan kondisi dan batasan studi terdokumentasi; angka kerugian
  potensi                          model dipisahkan dari klaim data aktual.

  Pengguna belum                   Pedoman h.10 memberi jalur literatur/evaluasi ahli ketika pengguna tidak
  diwawancara                      dapat diakses.

  Pernyataan masalah teknis        SOC disebut sebagai studi yang ada, bukan dipaksakan sebagai hasil
  dan menyebut SOC                 pemilihan. Jelaskan versi sederhana.

  Harga finansial ilustratif       Asumsi dicantumkan; metode titik impas sesuai situasi data belum pasti.

  Produk dan pengguna              HIL sudah disebut B100 h.5, 15; slide 6 menjembatani.
  bergeser

  Komponen sudah muncul            Alternatif konsep dinilai lebih dulu, baru komponen awal disebut setelah
  B100 h.19                        pemilihan.

  Tujuan sudah menyebut            Itu bentuk luaran yang disyaratkan TA, bukan metode spesifik.
  hardware

  Tidak ada subbab                 Empat aspek batasan dibahas, lebih dari minimum tiga; standar alat di
  hukum/standar                    slide 4.

  Format dan panjang               Akui: dua subbab melampaui batas halaman; jumlah halaman pada sampul
                                   belum terisi.

 B100 Bab 2 berada di h.9-23 (15 halaman); ringkasan sekitar 385 kata (target 300-500);
 empat solusi yang ada dibanding minimum dua; empat aspek batasan dibanding minimum
 tiga. Ini hasil audit modul lama, bukan penilaian resmi penguji.

 Cara merespons: jika isi ada, tunjukkan halaman; jika memang ada kekurangan, akui.
 Jangan mengeklaim bahwa pemeriksaan AI adalah persetujuan panitia atau penelaahan
 manusia. Dokumen sudah bertanda tangan, jangan mengusulkan perubahan tanpa arahan
 pembimbing.
 Sumber: modul lama §3.5; Pedoman TA h.4, 8-12, 19; B100 h.9-23.

## Halaman 12

 DOKUMEN · TUJUAN DAN SPESIFIKASI

 B200 - alat seperti apa yang kita
 butuhkan?
 Pertanyaan B200 bukan lagi “SOC atau RTO?”. Metodenya sudah dipilih di B100. Sekarang
 kita perlu mengubah kebutuhan menjadi target yang bisa diuji.

 Contoh: kebutuhan “perintah harus tepat waktu” terlalu umum. Kapan dianggap tepat
 waktu? Dari peristiwa apa sampai peristiwa apa? Bagaimana kita tahu alatnya lulus?

  N3 perintah tepat waktu → S05 latensi maksimal 100 ms → desain anggaran
  waktu 11,1 ms → B500 ukur dengan logic analyzer.

 Inilah traceability: hubungan dari masalah, kebutuhan, spesifikasi, desain, sampai cara
 mengujinya. Kalau tidak bisa menunjukkan hubungan itu, spesifikasi bisa tampak muncul
 tanpa alasan.

 Setiap spesifikasi harus menjawab: yang diukur apa, batasnya berapa, dan prosedur uji
 seperti apa. B200 tidak perlu menyebut ADS1115 atau ESP32; itu keputusan desain B300.

 TA, Ideal, verifikasi, validasi
  Istilah                          Artinya

  TA                               Target yang akan diuji dan dilaporkan di B500

  Ideal                            Sasaran pengembangan jika punya sumber daya lebih besar

  Verifikasi                       Apakah produk memenuhi spesifikasi yang ditetapkan?

  Validasi                         Apakah produk benar-benar berguna untuk kebutuhan penggunanya?

 B200 memiliki 45 spesifikasi; 19 wajib lulus (5 + 8 + 6). Yang lain tetap diuji dan dilaporkan.
 Sebagian kinerja yang buruk merupakan temuan tentang controller atau model, bukan
 otomatis kegagalan alat uji; tetapi S23, S24, S29, S36 misalnya memang sifat alatnya.

 Pak Risvan menyatakan alatnya menarik dan sejalan dengan diskusi (20 Desember). Itu
 dukungan terhadap arah produk, bukan persetujuan semua angka spesifikasi. Validasi
 penggunaan prototipe dan seluruh verifikasi belum dilakukan.

  Kalau ditanya kenapa overshoot tidak wajib: alat yang mencatat overshoot
  besar dengan akurat tetap dapat berguna, meskipun controller yang diuji buruk.

 Sumber: B200 h.4-15; slide 8-10, 24, 39; START-HERE §3.

## Halaman 13

 DOKUMEN · PAHAMI MAKSUDNYA, BUKAN SEKADAR NOMORNYA

 B200 - 19 spesifikasi wajib, bagian 1
 5 spesifikasi: waktu dan batas proses
  ID            Target TA                                Cara verifikasi dan alasan

  S01           Waktu hitung model ≤ 5 ms (10%           Ukur 1 jam beban penuh; p99. Sisakan waktu untuk I/O
                dari 50 ms)                              dan log.

  S02           Scan PI 100 ms, rata-rata ±1%            Logic analyzer selama 1 jam; interval scan.

  S05           Latensi ≤ 100 ms                         Dari frame valid diterima sampai perintah keluar, nilai
                                                         maksimum selama 1 jam.

  S39           Δt model ≤ 50 ms                         Catat periode; ulang Δt 25/12,5 ms, selisih CV ≤ 0,5%
                                                         rentang.

  S41           Nol sampel melanggar batas tanpa         3 skenario × 30 menit, sampel 10 Hz, berdasarkan nilai
                injeksi sinyal                           proses model.

 8 spesifikasi: apakah hasil uji bisa dipercaya?
  ID            Target TA                                Cara verifikasi

  S07           Error ukur analog ≤ 1% rentang           11 nilai × 4 saluran, multimeter + log; semua harus
                                                         lulus.

  S08           Resolusi ukur ≤ 0,05%                    Naikkan satu kode DAC, cek perubahan terkecil yang
                                                         terbaca.

  S12           Frame hilang/rusak ≤ 0,1%                ≥ 36.000 frame atau 1 jam pada 10 Hz tanpa
                                                         gangguan injeksi.

  S13           Error perintah analog ≤ 1%               11 nilai × 2 saluran.

  S19           ≥4 tipe injeksi gangguan                 Aktifkan masing-masing, cek log.

  S20           Akurasi bias suntikan ±1% rentang        Uji 5 pengaturan bias.

  S25           5 isian log wajib                        Hash konfigurasi, skenario, CV/MV 10 Hz, event, indeks
                                                         kinerja.

  S26           Deviasi hasil ≤ 1% rentang               3 skenario × 3 pengulangan; catat noise seed.

 Akurasi berbeda dengan resolusi. Alat bisa punya banyak digit tetapi tetap salah. S07
 memeriksa dekatnya bacaan dengan nilai yang dikirim; S08 memeriksa seberapa kecil
 perubahan yang dapat dibedakan.
 Sumber: B200 h.7-13; slide 9, 26-31, 46-51; hardware/rencana-uji.md.

## Halaman 14

 DOKUMEN · KEAMANAN DAN BATAS FISIK

 B200 - 19 spesifikasi wajib, bagian 2
 6 spesifikasi: alat aman dan sesuai batasan
  ID            Target TA                             Cara verifikasi

  S06           BACKUP ≤ 300 ms sejak data mulai      30 kali tiap jenis: kabel putus, frame rusak, frame
                tidak valid                           terlambat.

  S30           Daya total ≤ 30 W                     Ukur V × I di semua masukan DC selama 1 jam.

  S31           Maks. 350 × 250 × 120 mm              Ukur kotak tertutup.

  S32           Massa ≤ 2,5 kg tanpa adaptor          Timbang.

  S33           ≤ 2 masukan DC                        Inspeksi, adaptor di luar.

  S34           Tegangan internal ≤ 20 V DC           Ukur seluruh titik catu.

 Banyak angka batas TA merupakan keputusan desain atau [ASUMSI], bukan standar baku.
 S07 misalnya: kita ingin menguji bias hingga 5% rentang, jadi batas error alat 1% rentang
 (seperlima ukuran gangguan maksimum). Ini alasan desain, bukan standar yang diwajibkan
 industri.

 Contoh bagaimana menilai S07
 Rentang analog 0-3,0 V. 1% = 30 mV. Jika nilai kirim 1,500 V dan baca 1,503 V, error 3 mV:
 titik itu lulus. Jika pada titik lain kirim 3,000 V, baca 2,965 V, error 35 mV: S07 gagal
 walaupun sepuluh titik lainnya lulus. Angka ini ilustrasi.

 Semua uji belum dilaksanakan pada alat fisik. Perhitungan desain 3,24 mV tidak
 membuktikan bahwa S07 sudah lulus.

 Kenapa hanya 19 yang wajib?
 Alat uji perlu dapat mengukur performa suatu controller, bahkan ketika controller tersebut
 tidak bagus. Tetapi alatnya sendiri harus dipercaya, tepat waktu, dan aman. 26 target lain
 tetap penting untuk melaporkan kinerja dan keterbatasan model.

  Coba jelaskan kenapa kegagalan S06 karena kabel putus lebih serius untuk
  produk daripada overshoot yang terlalu tinggi akibat struktur kendali tertentu.

 Sumber: B200 h.7-13; slide 9; modul lama §4.1-4.4.

## Halaman 15

 REFERENSI · BACA SESUAI KEBUTUHAN

 B200 - 26 spesifikasi lainnya
  Kelompok                         ID dan batas TA

  Waktu                            S03 jitter ≤ 10 ms (p99); S04 SOC/rasio tiap 1 s

  Sinyal                           S09 ≥ 4 pengukuran analog; S10 ≥ 2 perintah analog; S11 31 pengukuran

  Kinerja kendali                  S14 overshoot ≤ 15% step; S15 settling time ≤ 120% simulasi; S16 pindah
                                   daerah ≤ 3 s; S17 salah pindah ≤ 1/jam; S18 bump AUTO/MANUAL ≤ 1%
                                   rentang

  Injeksi                          S21 bias sampai ±5% rentang

  Penggunaan                       S22 muat konfigurasi ≤ 5 menit; S23 siap ≤ 120 s; S24 layar ≤ 1 s; S27
                                   error indeks ≤ 1%; S28 instalasi ≤ 15 menit; S29 operasi ≥ 8 jam tanpa
                                   fault/reset/log hilang

  Fisik                            S35 suhu ruang 20-30 °C; S36 kenaikan suhu udara kotak ≤ 15 K

  Model                            S37 steady-state error vs v10 ≤ 5% rentang (10 titik); S38 konstanta waktu
                                   ±20% dari acuan (8 loop)

  Performa di model                S40 steady-state error CV ≤ 1% rentang; S42 ≥ 95% kapasitas model saat
                                   request 110%

  Skenario                         S43 air laut 6-9 °C; S44 feed 100-103%; S45 nitrogen ±0,002 dari 0,018
                                   mol

 S14 mengukur lonjakan di atas target setelah perubahan setpoint. S15 mengukur berapa
 lama respons masuk dan tetap di pita 2%. S40 melihat selisih akhir dari setpoint. S37 dan
 S38 berbeda: yang pertama memastikan kondisi akhir emulator mendekati v10, yang kedua
 memastikan kecepatannya mendekati respons acuan.

 Mengapa rentang normal hanya 100-103% tetapi ada uji 110%?
 100-103% adalah rentang operasi normal. 110% sengaja diminta saat kapasitas model lebih
 rendah. Pada air laut 9 °C, kapasitas model ≈ 107,8%. S42 meminta minimal 95% kapasitas
 itu, yaitu 102,4% nominal, sambil menjaga batas proses. Ini uji ketika pengguna meminta
 terlalu banyak produksi.

 Air laut hanya 6-9 °C karena kondisi acuan feasible yang tersedia; 3 °C masuk Ideal. Jangan
 menganggap rentang ini data harian laut di Hammerfest.
 Sumber: B200 h.7-13; slide 26-31, 42; hardware/rencana-uji.md.

## Halaman 16

 DOKUMEN · BUKAN MEMILIH METODE KENDALI LAGI

 B300 - memilih arsitektur yang masuk
 akal
 Arsitektur adalah gambaran besar tentang bagaimana alat dibagi menjadi komponen. B300
 harus menunjukkan kita tidak sekadar memilih dua board karena sudah punya barangnya.

  Alternatif                   Hasil                    Alasan

  A1 Satu komputer             Gugur G1, G3             Semua software, perlu laptop.

  A2 Satu board                3,24                     Model dan controller berbagi memori; tidak ada
                                                        jalur sinyal fisik yang dipisah.

  A3 Dua board +               4,20                     Jalur analog fisik bisa diukur/diinjeksi; masuk
  analog/digital                                        anggaran.

  A4 PLC industri              Gugur G2                 Lebih representatif industri, tetapi di luar
                                                        anggaran.

  A5 Dua board digital         3,60                     Bisa HIL, tetapi tidak menguji efek konversi
  saja                                                  analog.

 Syarat gugur: G1 perangkat keras, G2 tunai ≤ Rp1,5 juta, G3 dapat beroperasi tanpa laptop.
 Skor 1-5: tiga kira-kira memenuhi TA, empat ada cadangan, lima mencapai Ideal.

  Kriteria                                      Bobot        A2               A3              A5

  K1 Efek sinyal fisik                          0,20         1                5               2

  K2 Ketepatan waktu                            0,16         3                4               4

  K3 Akurasi model/skenario                     0,28         4                4               4

  K4 Mandiri dan log                            0,09         4                4               4

  K5 Fisik, daya, keselamatan                   0,13         5                4               4

  K6 Kinerja kendali                            0,14         3                4               4

 A3 = 5×0,2 + 4×0,8 = 4,20. A5 = 2×0,2 + 4×0,8 = 3,60. A2 dari bobot dibulatkan
 menghasilkan 3,23; angka resmi 3,24 menggunakan bobot sebelum pembulatan. A3 tetap
 unggul saat bobot diubah ±20% satu per satu. Jika bobot efek sinyal fisik = 0, A3 dan A5 seri.
 Ini skor tim; pengujian nyata tetap diperlukan.
 Sumber: B300 h.6-7; slide 12, 43-45.

## Halaman 17

 DOKUMEN · LEVEL 0 DAN LEVEL 1

 B300 - bagaimana kotak ini bekerja?
 Level 0: lihat alat sebagai satu kotak hitam. Masukannya konfigurasi SOC, model kilang,
 skenario proses, injeksi gangguan, perintah pengguna dan daya. Keluarannya log, status,
 indikator batas, error sinyal, dan laporan loss dari model.

 Level 1: buka kotak yang sama, lalu lihat siapa mengerjakan apa.

            JETSON                                31 pengukuran                              ESP32
          Emulator kilang                                                                SOC + PI + rasio
                                                   Analog + UART

                                                    16 perintah

                                   Panel gangguan, rantai sinyal fisik, log hasil uji

  Modul                             Tugas

  M1 Enclosure                      Kotak, panel, ventilasi dan penempatan komponen

  M2 Board kilang                   Jetson menjalankan emulator, loop tekanan lokal, skenario dan log/web

  M3 Board pengendali               ESP32 membaca data, menghitung SOC, PI, rasio, selector dan mode

  M4 Rantai sinyal                  DAC, buffer, kabel, filter RC, ADC dan komunikasi UART

  M5 Panel gangguan                 Sakelar/knob untuk mengatur gangguan

  M6 Daya                           Adaptor 19 V untuk Jetson dan 5 V untuk controller

 Kilangnya virtual, tetapi perangkat, kabel, converter, dan sinyal listriknya nyata. Controller
 terus membaca keadaan model, memberi perintah, model menghitung respons baru, dan
 loop berulang.

 31 pengukuran → ESP32: 4 analog (T_LNG, superheat SR, tekanan discharge PR, daya
 motor LR), 27 digital. 16 perintah → Jetson: 2 analog (perintah daya kompresor SR dan
 valve FF-1), 14 digital. Menurut catatan antarmuka emulator, 17 pengukuran untuk SOC
 berada pada jalur digital; empat analog dipilih terutama untuk batas dan loop dasar. Jadi
 jangan mengklaim seluruh c = Hy diuji oleh konversi analog.

 Analog pertama dipilih karena sensitif pada loss: T_LNG ≈48, tekanan PR ≈33, superheat SR
 ≈8 USD/jam per 1% rentang (simulasi). Daya motor LR karena batasnya aktif.
 Sumber: B300 h.7-8, 14; slide 11-14, 35; hardware/desain.md.

## Halaman 18

 DOKUMEN · CARA KERJA ADC, DAC DAN GANGGUAN FISIK

 B300 - ikuti satu sinyal dari awal sampai
 akhir
 Misalkan model menghitung suhu LNG -155 °C. Komputer menyimpannya sebagai angka.
 Agar benar-benar melewati kabel analog, angka itu harus diubah menjadi tegangan.

  Tahap                            Apa yang terjadi

  Model Jetson                     Hitung suhu virtual -155 °C.

  DAC                              Ubah angka ke 1,500 V, karena rentang suhu -165 sampai -145 °C
                                   dipetakan ke 0-3 V.

  Buffer, kabel, filter            Tegangan melewati rangkaian nyata. Dapat muncul error, delay dan noise.

  ADC                              Ukur tegangan, ubah ke angka digital.

  ESP32                            Konversi angka kembali ke suhu, hitung perintah PI.

  Jalur kembali                    Perintah daya kompresor dikirim, model memperbarui respons.

 Perhitungan: V = (T + 165)/20 × 3 V. Jadi -155 °C → 1,5 V. 1 K = 150 mV; 1% rentang = 30
 mV = 0,2 K. Dengan tambahan bias +60 mV, ESP32 membaca -154,6 °C walaupun model
 -155 °C. Controller mengira terlalu hangat. Ia bisa menambah pendinginan hingga
 pembacaan kembali ke target, tetapi suhu model lebih dingin dan biaya bisa naik.

 Panel gangguan
  Jenis                            Cara diwujudkan di rancangan

  Bias                             Op-amp penjumlah dan pemilih saluran; -5, -2,5, 0, +2,5, +5% rentang
                                   (maks. ±150 mV).

  Noise                            Sakelar mengaktifkan penambahan noise oleh software Jetson.

  Kabel putus                      Sakelar fisik memutus jalur analog; tersedia gangguan link UART.

  Valve macet                      Emulator mengabaikan perubahan perintah dan menahan posisi valve
                                   virtual.

 Gangguan proses (contoh perubahan feed) berbeda dari gangguan sinyal (bias) dan
 gangguan bawaan perangkat (drift, konversi, jitter). Bias dan kabel analog putus betul-betul
 fisik; noise tambahan dan valve macet diimplementasikan oleh software.
 Sumber: B300 h.8-10, 14; modul lama §2.8; hardware/desain.md.

## Halaman 19

 KONSEP TEKNIS · KENAPA ADA 50 MS, 100 MS DAN 1 S?

 B300 - PI dan waktu yang harus dipahami
 PI menerima setpoint r dan pengukuran y, menghitung error e = r - y, lalu mengubah MV. P
 bereaksi terhadap error sekarang; I menjumlahkan error sepanjang waktu agar selisih akhir
 dapat hilang (bila loop stabil, tanpa saturasi).

  Istilah                          Pertanyaan yang dijawab

  CV                               Apa yang dijaga? Misalnya suhu LNG.

  MV                               Apa yang digerakkan? Misalnya daya kompresor SR.

  K                                Perubahan output steady state untuk satu perubahan input.

  τ                                Waktu mencapai 63% perubahan setelah tunda (model orde satu).

  θ                                Waktu tunda sebelum respons terlihat.

 v10 memberi K T_LNG ≈ -0,37 K/MW, τ = 133,9 s, θ = 3,97 s. Jadi jika LNG terlalu hangat 0,4
 K, kebutuhan perubahan daya steady state sekitar +1,1 MW, berdasarkan model. PI tidak
 perlu langsung mengetahui besarnya; feedback menyesuaikan perintah.

 SIMC adalah aturan tuning PI dari model orde satu + tunda: K_c = τ/[K(τ_c+θ)], τ_I = min[τ,
 4(τ_c+θ)]. τ_c adalah kecepatan respons closed-loop yang diinginkan. Tim memakai τ_c = θ.
 Kalau delay membesar, setelan harus lebih hati-hati.

 Ilustrasi K=2, τ=10 s, θ=1 s → K_c=2,5, τ_I=8 s. Bila θ=1,5 s dan τ_c ikut 1,5 → K_c=1,67,
 τ_I=10 s. Ini bukan tuning proyek.

 Model 50 ms

 PI 100 ms

 SOC 1 s
                      0                200             400               600           800         1000

 Jetson menghitung model setiap 50 ms (20 kali/s), ESP32 PI setiap 100 ms (10 kali/s), SOC
 dan rasio setiap 1 s. Loop tekanan pc1-pc3 cepat di sisi Jetson; ESP32 menangani empat
 superheat dan T_LNG. Lapisan SOC lebih lambat agar loop dasar sempat mengikuti target.
 Tunda terkecil sh3 = 0,28 s dari simulasi. Tambahan delay scan 100 ms rata-rata 50 ms, 18%
 θ tersebut.
 Sumber: B300 h.10; modul lama §2.5-2.7; SIMC Skogestad (2003).

## Halaman 20

 DOKUMEN · STATE MACHINE

 B300 - lima mode dan alasan
 pemilihannya
 Alat tidak selalu berada pada AUTO. Kita perlu tahu apa yang dilakukan pengendali ketika
 baru menyala, pengguna mengambil alih, atau data yang diterima tidak dapat dipercaya.

  Mode                          Tindakan                     Pindah mode

  INIT                          Periksa hash konfigurasi,    Lulus → MANUAL
                                kalibrasi

  MANUAL                        Perintah pengguna, PI        Tombol dan data valid → AUTO
                                tracking

  AUTO                          Controller beroperasi        Data tidak valid → BACKUP; tombol → MANUAL

  BACKUP                        Tahan perintah valid         Data valid ≥ 2 s + konfirmasi → MANUAL; >10 s
                                terakhir, maks. 10 s         → FAULT

  FAULT                         Keadaan gagal, perlu reset   Reset → INIT; nilai output aman belum
                                                             ditentukan

 CRC mendeteksi frame rusak; nomor urut membantu mendeteksi paket hilang; umur data
 >200 ms menunjukkan data basi; rentang menunjukkan apakah nilai masuk akal. Watchdog
 membantu mendeteksi program macet. Hash yang salah, kegagalan kalibrasi, dan watchdog
 dapat memicu FAULT.

 Bumpless transfer: saat beralih manual ke otomatis, PI melacak output sebelumnya agar
 tidak terjadi lonjakan perintah. S18 menargetkan bump ≤1% rentang.

 Contoh UART terputus: frame terakhir semakin tua. Setelah lebih dari 200 ms, BACKUP.
 Perhitungan worst-case 220 ms termasuk pemeriksaan/cadangan, masih di bawah S06 300
 ms. Jika tak pulih dalam 10 s, FAULT. Ini perhitungan rancangan, bukan uji hardware.

 Kabel analog putus berbeda. Rangkaian pull-up menarik tegangan hingga di luar rentang,
 tetapi kapasitor membuat kenaikan lambat. Dari 1,5 V, perhitungan mencapai 3,0 V sekitar
 1,8 s: S06 belum terpenuhi. Jangan gunakan demo kabel data sebagai bukti kabel analog.

 Dokumen/PoC juga memperlihatkan potensi satu frame rusak membuat frame berikutnya
 ditolak karena nomor urut melompat. Ini belum tuntas.

  Jika sensor bias tetapi masih di rentang, apakah pasti masuk BACKUP? Tidak. Ia
  mungkin tetap terlihat valid. Justru hal itu yang kita uji.

 Sumber: B300 h.9; slide 15, 34, 52; modul lama §5.3, 8.4.

## Halaman 21

 DOKUMEN · HUBUNGKAN KOMPONEN DENGAN SPESIFIKASI

 B300 - kenapa komponen-komponen ini?
  Pilihan                          Alasan utama                            Yang harus diakui

  Jetson Orin Nano Super           Model harus dihitung ≤5 ms setiap       Waktu di Jetson belum diukur; score
                                   Δt; sudah dimiliki tim                  4,38 vs Pi 3B 3,24.

  ESP32 DevKitC V4                 FreeRTOS membantu penjadwalan           Bukan DCS industri; performa
                                   scan 100 ms                             timing harus diuji. Score 4,49.

  ADS1115 ADC 16-bit               ADC bawaan ESP32 ≈60 mV error           ADC bukan penentu resolusi
                                   pada 2,3 V, >1%; ADS1015 2 mV           seluruh chain; tetap perlu kalibrasi.
                                   gagal resolusi

  MCP4725 DAC 12-bit               0,81 mV per kode, di bawah batas 1,5    Referensi dari 3,3 V, rentan drift
                                   mV                                      catu; gain error sebelum kalibrasi.

  MCP6002 buffer                   Rail-to-rail input/output untuk 0-3 V   LMV358 bukan pengganti setara
                                   dari suplai 3,3 V                       karena batas inputnya.

  UART 460,8 kbaud                 Dua arah, 1 m, murah; CRC untuk         RS-485 lebih cocok jarak panjang;
                                   deteksi frame rusak                     CRC tidak memperbaiki data.

  RC 1 kΩ, 10 µF                   Filter melemahkan noise frekuensi       Delay tambahan; anti-aliasing
                                   tinggi                                  masih terbatas.

 ADC mengubah tegangan menjadi angka. DAC mengubah angka menjadi tegangan. Buffer
 memungkinkan tegangan tetap serupa sambil menggerakkan beban rangkaian. Filter RC
 memperlambat perubahan cepat, sehingga noise teredam tetapi sinyal yang dibutuhkan juga
 bisa terlambat.

 Mengapa ADC 16-bit padahal DAC 12-bit? Resolusi chain dibatasi DAC, tetapi kita perlu ADC
 yang tidak menjadi bottleneck. ADC yang dibandingkan punya resolusi 2 mV, gagal target
 1,5 mV. Simbol bit tidak langsung memastikan akurasi.

  Kalau ditanya “Jetson terlalu powerful?” jawab: dipilih untuk cadangan waktu
  hitung, sudah tersedia, tetapi kecukupan aktualnya masih perlu diverifikasi.
  Jangan mengklaim GPU wajib atau model sudah berjalan di Jetson.

 Sumber: B300 h.8-13; slide 16, 44, 53, 62.

## Halaman 22

 DOKUMEN · SEMUA INI PERHITUNGAN DESAIN, BELUM HASIL UKUR

 B300 - tiga perhitungan yang paling
 sering ditanya
 1. Anggaran error analog S07
  Sumber                             mV

  INL DAC setelah kalibrasi          0,60

  Kuantisasi DAC                     0,40

  Drift gain DAC terhadap suhu       0,09

  Drift catu 3,3 V                   1,50

  Offset/drift buffer (asumsi)       0,10

  Pembebanan filter                  0,05

  Perbedaan ground                   0,25

  INL dan noise ADC                  0,25

  Total                              3,24

 3,24 / 3.000 = 0,108% ≈ 0,11%, target 1% = 30 mV. Semua suku dijumlahkan ke arah
 terburuk. Jika memasukkan ketidakpastian multimeter 1,70 mV, batas perbandingan menjadi
 4,94 mV (0,16%). Batas Ideal 3 mV belum tercapai. Offset = geser; gain error = salah skala;
 drift = berubah perlahan; noise = fluktuasi; kuantisasi = pembulatan.

 2. Latensi S05
 D1 2,6 + validasi 0,5 + hitung 5 + D2 1,5 + DAC 0,5 + cadangan 1 = 11,1 ms, target 100
 ms. D1 = 120 B×10 bit / 460.800 bit/s = 2,6 ms; D2 68 B = 1,5 ms. S05 sebenarnya mulai
 sesudah frame valid diterima sehingga memasukkan D1 konservatif (8,5 ms tanpa D1).

 3. Umur rata-rata informasi
 RC 10 + rata-rata ADC 48 + setengah Δt model 25 + setengah scan 50 = 133 ms. Ini bukan
 S05. Informasi sudah agak tua sebelum perhitungan pengendali dimulai. Tambahan 0,13 s
 dipakai untuk tuning PI (θ_eff = θ+0,13 s).

  11,1 ms: waktu transaksi menuju perintah. 133 ms: rata-rata ketertinggalan
  pengukuran. Jangan tertukar.

 Sumber: B300 h.10, 13; slide 17, 34, 36, 46.

## Halaman 23

 DOKUMEN · BISA DIHITUNG DENGAN TANGAN

 B300 - hitungan teknis lain dan biaya
 Resolusi: DAC 12-bit punya 4096 kode. 3,3 V/4096 = 0,81 mV = 0,027% rentang 3,0 V. S08
 meminta ≤0,05% (≤1,5 mV). Butuh sedikitnya 2.000 bagian; 11-bit secara ideal memberi
 2.048. Karena referensi 3,3 V dan rentang 3 V, hanya kira-kira 3.700 kode 12-bit dipakai.

 Filter RC: f_c = 1/(2πRC) = 1/(2π×1000×0,00001) = 15,9 Hz. ADC membaca 250 sampel/s
 bergantian empat kanal → 62,5 sampel/s per kanal, interval 16 ms. Rata-rata enam sampel
 mewakili jendela sekitar 96 ms; umur rata-rata kira-kira 48 ms. Penghalang anti-aliasing
 tidak sempurna: di Nyquist 31 Hz redaman hanya sekitar 7 dB.

 Daya: Jetson maks. 25 W + sisi pengendali dan komponen ≈1 W = 26,0 W. Target S30 ≤30
 W. Ini perhitungan. Kotak berukuran rencana 250 × 190 × 80 mm, massa perkiraan 1,11 kg.

 Termal: kotak tertutup, ΔT = 26/(5,5×0,165) ≈29 K. Ventilasi saja sekitar 18 K, lebih tinggi
 dari batas 15 K. Kipas diperlukan dan hasilnya harus diukur pada S36. Ini kenaikan suhu
 terhadap ruangan, bukan suhu kotak sebagai angka absolut.

 Biaya tunai: Rp1.134.000 + kontingensi Rp113.500 = Rp1.247.500, batas Rp1,5 juta. Jika
 PCB naik dua kali, perkiraan Rp1.511.500 melewati batas. Jetson dan ESP32 tercatat milik
 tim, Rp0 tunai, tetapi tidak gratis secara nilai aset.

 Kalibrasi: uji sebelas titik untuk mengetahui apakah nilai kirim dan baca sesuai. Koreksi
 dapat mengurangi offset/gain yang tetap. Rumus koreksi sebenarnya belum dipilih; drift
 sesudah kalibrasi masih dapat terjadi.

  Jika penguji meminta cara membuktikan hasil: sebut instrumen, kondisi uji dan
  kriteria lulus, bukan hanya rumus di B300.

 Sumber: B300 h.12-16; slide 17-18, 36, 38, 53, 56.

## Halaman 24

 PERTANYAAN PALING MENDASAR · JANGAN KLAIM SESUATU YANG TIDAK DIUJI

 Model, HIL dan representativitas
  Tahap                        Plant                            Controller

  SIL (demo saat ini)          Program komputer                 Program komputer

  HIL (produk rencana)         Model dinamik real-time          Hardware pengendali fisik, closed-loop

  Pilot plant                  Proses mini fisik                Pengendali fisik

  Kilang asli                  Proses ukuran penuh              Perangkat industri

 Semua HIL memakai simulasi pada bagian plant, tetapi tidak semua simulasi merupakan HIL.
 Yang penting: pengendali fisik menerima sensor (virtual), memberi perintah, model
 merespons dan mengirim feedback berikutnya sesuai tenggat waktu. Sinyal analog bukan
 syarat definisi HIL; A5 digital saja juga bisa HIL. A3 dipilih karena tujuan penelitian kita
 mencakup rantai analog. Contoh umum: pengendali mesin mobil (ECU) dapat diuji dengan
 model kendaraan real-time tanpa memasang mesin fisik. Prinsipnya sama; tingkat
 representativitasnya bergantung pada perangkat yang diuji.

 v10 adalah model steady state berbasis literatur dan data publik, belum tervalidasi dengan
 data operasi Hammerfest. CasADi menyusun optimasi; IPOPT mencari solusi lokal. 30 titik
 awal berakhir sama pada pengujian model, memperkuat keyakinan tetapi tidak
 membuktikan optimum global.

 Emulator adalah versi dinamik yang dirancang bergerak menuju kondisi akhir v10 setiap 50
 ms. Ia tidak menjalankan optimasi v10 setiap langkah. Kecepatan respons emulator saat ini
 berbeda dari acuan. S37 dan S38 diperlukan untuk mengontrol fidelity.

 Uji A/B: mengapa masih berguna?
 Uji A: skenario, model, setelan sama, tanpa injeksi. Uji B: semuanya sama, tambahkan bias.
 Bandingkan error, overshoot, pelanggaran batas, loss. Selisih menggambarkan dampak
 gangguan dalam model itu, bukan otomatis di kilang asli. Bila kesalahan model sama dan
 aditif, sebagian error bisa saling hilang; jika dinamika atau interaksi model salah, kesimpulan
 juga bisa salah.

 ESP32 bukan DCS yang dipakai Hammerfest; kita menguji implementasi laboratorium, bukan
 kesiapan deployment industrial. Target TRL 4 (validasi di lab) belum tercapai sampai bench
 dibangun dan diuji.
 Sumber: START-HERE §3, 5; modul lama §2.10-2.11, 6.1, 8.2; slide 21, 55.

## Halaman 25

 SEMINAR · BUKTI AWAL BUKAN HASIL FINAL

 PoC - yang didemokan dan yang belum
 PoC (proof of concept) adalah uji awal untuk memeriksa konsep berisiko dengan cara yang
 murah. Pada seminar, demo laptop memiliki dua program terpisah: model kilang dan
 controller. Mereka bertukar frame melalui software. Ini SIL.

 Hanya loop T_LNG yang ditutup oleh controller demo. Empat loop superheat berada di plant
 side; perintah lain mengikuti acuan. c = Hy, analog fisik, waktu di Jetson, ESP32 fisik, serta
 komunikasi UART satu jam belum dibuktikan dengan demo laptop.

  Waktu                            Lakukan dan jelaskan

  0:00                             Tunjuk dua program. Kilang model, controller program terpisah, belum ada
                                   chain analog.

  0:40                             Tunjuk AUTO dan setpoint -155,4 °C (back-off 0,4 K).

  1:00                             Feed 103%; tunjuk tambahan beban dan respons closed-loop.

  2:20                             Bias T_LNG -1 K; controller melihat suhu lebih dingin daripada sebenarnya,
                                   sehingga ada risiko batas terlanggar di model.

  2:50                             Bias 0; tunjuk pemulihan.

  3:30                             Kabel data putus; BACKUP lalu FAULT setelah 10 s.

  4:00                             Sambung, reset, AUTO. Jelaskan state.

  4:40                             Unduh CSV; log 10 Hz dapat dianalisis ulang.

  5:20                             Kembali slide 19: tahap selanjutnya integrasi fisik.

 Jika hanya 3 menit: 0:00, 1:00, 3:30. Uji demo terlebih dahulu, persiapkan video cadangan
 dan simpan di laptop, flashdisk, ponsel. Bila laptop macet: refresh atau hentikan dan mulai
 ulang; jelaskan apa yang sebenarnya terjadi.

 Tuning demo dipilih dari enam pasangan: gain 4 MW/K (arah aksi sesuai loop), integral 12 s,
 overshoot step 1 K di model <3%, laju perintah 0,65 MW/s. Tidak membuktikan tuning
 hardware final.
 Sumber: defense/text/poc-guide.md; poc/README.md; slide 19. Ikuti panduan demo asli untuk tombol dan
 troubleshooting.

## Halaman 26

 DOKUMEN · STATUS, RENCANA DAN RISIKO

 B400-B500 - pekerjaan setelah seminar
 B100, B200, B300 selesai ditandatangani. B400 membuat alat sesuai desain; B500
 mengujinya terhadap spesifikasi serta melakukan validasi pengguna. Yang sekarang ada:
 model v10, program emulator, dan demo laptop. Tidak ada pengukuran hardware prototipe.

 Urutan yang logis
 1. Uji model di Jetson (S01), termasuk beban real-time; Δt 50 ms, waktu hitung target 5 ms.
 Perkiraan dari cloud 0,85-1,05 ms untuk Jetson belum hasil ukur.

 2. Rakit satu kanal DAC-buffer-kabel-RC-ADC di perfboard, uji 11 titik. Perbaiki masalah
 deteksi kabel putus sebelum pesan PCB.

 3. Uji komunikasi UART selama satu jam: frame rusak/hilang, jitter dan latensi.

 4. Rakit PCB, panel gangguan, enclosure dan daya; integrasikan board.

 5. Uji closed-loop T_LNG dan loop lain, SOC serta rasio; uji skenario, log, daya, suhu dan
 ketahanan 8 jam.

 6. Verifikasi semua 45 spesifikasi, prioritaskan 19 wajib. Validasi dengan calon pengguna
 menggunakan struktur dan tiga skenario.

 Jalur kritis: rantai satu kanal → desain PCB → pemesanan → perakitan → integrasi →
 pengujian. Kalau pekerjaan di jalur ini mundur, target selesai ikut terdorong. Rencana W1
 semester depan = 18 Januari 2027 [ASUMSI]; Monev B400 W7 dan B500 W14; tanda tangan
 W16.

 Risiko tertinggi: model dinamik lambat/tidak stabil (skor tim 20/25). Mitigasi: ringkas model
 dan siapkan model orde satu + tunda sebagai cadangan. PCB terlambat: lanjut integrasi
 sementara lewat perfboard. S01 gagal: ringkas model. S07 gagal: revisi chain sebelum PCB.

 Pembagian kerja di slide: Bennaya kendali, hardware dan software controller; Yoga
 model/board kilang, pembelian, enclosure, uji 8 jam. Jangan mengarang rekap kontribusi.
 Rencana 56% untuk Bennaya menurut jam kerja bukan bukti persentase realisasi saat ini.
 Sumber: B300 h.11, 15-17; slide 19-21, 40-41; modul lama §5.6, 6.

## Halaman 27

 DOKUMEN · PERSIAPAN PERTANYAAN CARA KERJA TIM

 Bagaimana keputusan desain dapat
 ditelusuri?
 Jejak perkembangan proyek: B100 Monev 29-30 Oktober; 27-28 November Pak Risvan
 membahas lingkup P&ID dan tiga kendali rasio; 4 Desember menegaskan air laut adalah
 gangguan; 17 Desember pembimbing mengarahkan spesifikasi untuk alat fisik; 20 Desember
 B200/B300 ditandatangani dan Risvan mendukung arah bench.

 Tim menggunakan satu sumber data untuk spesifikasi, komponen, biaya, dan pekerjaan, lalu
 membuat tabel dan slide dari data yang sama. Ini membantu konsistensi tetapi belum
 menjamin semua file identik. Contoh konflik timing scan dan biaya tenaga kerja masih ada.

  Acuan yang digunakan              Contoh diterapkan

  Materi PPA01/02                   Tanggung jawab, Gantt, masalah, pengguna dan validasi

  PPA03/03b                         Alternatif solusi, AHP dan sensitivitas

  PPA04                             Biaya tunai vs nilai aset, kontingensi

  PPA05                             Spesifikasi terukur, prosedur uji, alasan target

  PPA06/07                          Level 0/1, fungsi modul, state diagram, jalur kritis

  Ford & Coulston, Design for       Anggaran error/latensi, trade-off, pengujian
  ECE

  Dieter & Schmidt                  Iterasi desain, sensitivitas, prototipe dan risiko

  Lienig & Brümmer                  Termal, ventilasi, grounding dan layout

  Pedoman TA dan Washington         Traceability, jadwal verifikasi, risiko, batas keselamatan
  Accord

 Modul lama mencatat pemeriksaan dengan bantuan AI terhadap 13 acuan. Jumlah temuan
 adalah cakupan audit, bukan penilaian mutu eksternal. Salah satu temuan terbuka: prototipe
 awal belum fisik.

 Bagian Yoga: v10 memakai neraca massa, energi, batas perpindahan panas, dan
 Peng-Robinson untuk menghitung sifat campuran. Ketahui peran CasADi/IPOPT, model
 steady state versus emulator, serta status emulator dan enclosure (kipas, ventilasi,
 deadline). Jangan mengarang hasil ukur atau pembagian jam aktual.
 Sumber: modul lama §6-7; slide 40-41, 53-58; context/feedback.

## Halaman 28

 SIDANG · JAWAB POSISI, ALASAN, BATAS

 Pertahankan desain - tapi jangan
 menutupi kelemahan
 “Kilangnya cuma model. Apa gunanya?” Tujuannya bukan mengukur kinerja aktual
 Hammerfest, melainkan dampak gangguan pada struktur kendali dengan model yang sama.
 S37/S38 membatasi perbedaan model terhadap acuan. Ketepatan acuan sendiri terhadap
 kilang belum diketahui. Uji sensitivitas penting jika dinamika berbeda.

 “Noise bisa disimulasikan. Kenapa perlu hardware?” Bisa. Namun HIL menguji juga
 converter, drift, timing, komunikasi, serta efek gangguan pada implementasi nyata. Jika SIL
 yang dikalibrasi ternyata menghasilkan respons sama, itu hasil yang bermanfaat; hardware
 bukan selalu diperlukan untuk semua kajian.

 “RTO atau MPC lebih baik.” Keduanya dapat lebih baik dalam kondisi tertentu. B100
 memilih SOC atas skor, kompleksitas implementasi dan pemindahan perhitungan berat ke
 offline. MPC tidak dinilai secara terpisah; AHP bukan pembuktian bahwa SOC unggul umum.

 “Produknya berubah.” B100 sudah menyebut prototipe HIL dan P5, uji fisik belum ada.
 B200-B300 menjadikan alat uji sebagai produk yang dapat diverifikasi. Masalah ekonomi
 kilang baru dijawab sebagian.

 “AHP subjektif.” Benar, bobot dan skor penilaian tim. Ada rubrik dan sensitivitas. Jika
 kriteria efek sinyal dihilangkan, A3/A5 seri. Setelah pengujian skor dapat ditinjau ulang.

 “Masalahnya cuma prediksi.” Literatur menunjukkan variabel komposisi tetap pada studi
 yang dirujuk; kondisi proses berubah. Besar loss dan praktik aktual Hammerfest belum
 dibuktikan dengan data operasi. B100 mengandalkan literatur dan evaluasi ahli, bukan
 wawancara operator.

 “Belum ada pengukuran.” Benar. Ini tahap desain. Perhitungan memberikan alasan
 komponen dan menunjukkan beberapa kelemahan, bukan kelulusan. PoC laptop belum HIL
 lengkap.

  Cara jawab: satu kalimat posisi, satu bukti, satu batas. Jika memang tidak tahu,
  jelaskan apa yang perlu diukur/diputuskan.

 Sumber: modul lama §8.1-8.3; B100 h.18, B300 h.6-13, slide 6, 21, 55.

## Halaman 29

 SIDANG · KESALAHAN DESAIN BUKAN ALASAN UNTUK MENGARANG JAWABAN

 Enam kelemahan yang harus kamu akui
 1. Tidak ada hasil ukur hardware. S01, S07, timing, noise dan daya belum diuji pada
 bench lengkap. Demo menunjukkan software satu loop, bukan SOC penuh.

 2. S06 analog putus gagal menurut hitungan. V(t) naik menuju 3,3 V. R pull-up 100 kΩ
 + 1 kΩ dan C 10 µF → RC≈1,01 s. Dari 1,5 V, untuk melewati 3 V: 1,01×ln[(3,3-1,5)/0,3]≈1,8
 s. Dari 0 V ≈2,4 s. Target 0,3 s. Pilihan perbaikan: pull-up lebih kuat, kapasitor lebih kecil,
 deteksi laju perubahan; trade-off noise/beban/false alarm belum ditentukan.

 3. LMV358 bukan substitusi MCP6002. Range input LMV358 pada catu 3,3 V tidak
 dijamin menerima 3 V. Cari op-amp rail-to-rail yang sesuai, cek datasheet, sebelum membeli.

 4. S38 belum tercapai. Konstanta waktu emulator terlalu cepat relatif terhadap v10:

  Loop                         τ v10                       τ emulator               Rasio

  sh1                          19,1 s                      3,1 s                    6×

  sh2                          23,8 s                      2,3 s                    10×

  sh3                          56,9 s                      0,85 s                   67×

  sh4                          133,9 s                     10,5 s                   13×

  T_LNG                        133,9 s                     19,0 s                   7×

 5. Manfaat komposisi bersyarat. 163,25 USD/jam perlu sumber tambahan etana/propana
 yang belum dipastikan. Sumber yang ada di P&ID memberi nol pada studi lanjutan. Tidak
 layak disebut penghematan nyata.

 6. Ada inkonsistensi dokumen. Scan event D1 (s17) vs tick (s34); PoC memakai event.
 Rincian error 281,4 berbeda; gunakan kata “satu kombinasi error per kasus”. B100 dan slide
 38 menggunakan jam kerja berbeda; nilai harus dirujuk ke versi yang tepat.
 Sumber: START-HERE §5-6; modul lama §8.4-8.5; model/emulator/results/steps.json.

## Halaman 30

 SIDANG · JANGAN MENJAWAB SEOLAH-OLAH SUDAH DISEPAKATI

 Sepuluh keputusan yang belum
 ditetapkan
  Pertanyaan                       Yang bisa dikatakan sekarang

  1. Output saat FAULT?            Dokumen menulis berhenti aman; nilai 2 analog dan 14 digital belum
                                   ditetapkan.

  2. Scan dimulai oleh frame       Slide 17 dan 34 berbeda; PoC memakai frame.
  atau tick?

  3. Satu frame rusak boleh        Aturan sequence number bisa menolak frame berikutnya juga; perlu
  memicu BACKUP?                   keputusan.

  4. Tiap c mengubah setpoint      Layer setpoint disebut, pemetaan belum tertulis. Perlu Pak Risvan.
  apa?

  5. R1/R2 berpindah               S16/S17 memberi target waktu/false switch, tetapi threshold belum
  berdasarkan apa?                 ditetapkan. Perlu Pak Risvan.

  6. Rumus kalibrasi 11 titik?     Belum jelas linear atau tabel; perlu diuji.

  7. Batas laju perubahan          Baru merupakan usulan mitigasi S06.
  untuk kabel putus?

  8. Sumber etana/propana          Asumsinya belum dipastikan; bicarakan dengan Pak Risvan.
  dan pembuangan?

  9. Daftar lengkap 27 ukur        Catatan interface emulator tersedia; belum menjadi daftar lengkap
  dan 14 perintah digital?         dokumen bertanda tangan.

  10. Sampling error pada          Slide 42 dan program berbeda; satu kombinasi error per kasus.
  281,4?

 Kalimat aman:

  “Hal itu belum kami tetapkan di B300, Pak. Yang sudah kami tentukan adalah …
  dan yang perlu kami putuskan di awal B400 adalah ….”

 Jika pertanyaan sedang membahas model, jangan mengarang hasil ukur. Jika pertanyaan
 membahas alat industri, jangan mengklaim board lab sama dengan DCS. Jika penguji
 menemukan masalah yang valid, akui dan jelaskan rencana verifikasi.

 Soal AI dan kontribusi tim
 Jika ditanya, jawab dengan transparan: AI membantu draf, perhitungan awal dan
 pemeriksaan terhadap acuan. Keputusan utama dan tanggung jawab tetap tim. Jangan
 berkata sudah mengulang perhitungan kalau belum. Ketahui arah keputusan dan bisa
 menghitung contoh konkret. Pembimbing perlu tahu jika pembagian kerja aktual tidak sama
 dengan Gantt.
 Sumber: START-HERE §6; modul lama §6.5, 7.4, 8.5.

## Halaman 31

 TANYA JAWAB · JAWAB TANPA MEMBACA, KEMUDIAN COCOKKAN

 Latihan sidang - B100 dan masalah
 1. Apa masalah kalian tanpa jargon? Kilang harus menyesuaikan pengaturan agar tetap
 hemat ketika kondisi berubah; metode yang dikaji belum punya bukti implementasi fisik
 untuk lingkup kita. (B100 h.9-13)

 2. Sudah terbukti masalahnya nyata? Perubahan kondisi dan asumsi komposisi tetap
 ada di sumber. Besar kerugian adalah estimasi model, bukan data Hammerfest. (B100
 h.9-11)

 3. Sudah wawancara operator? Belum; akses tidak tersedia. Literatur dan evaluasi ahli
 sesuai jalur Pedoman. Dukungan Risvan untuk produk bukan validasi semua spesifikasi. (s3,
 s24)

 4. Mengapa stakeholder berubah? Pengguna kendali di B100 adalah insinyur/operator.
 Pengguna alat uji yang dibuat adalah peneliti. (s6)

 5. Apakah B100 tidak terjawab? SOC dipilih untuk masalah kilang, HIL untuk menguji
 implementasinya; belum membuktikan penghematan aktual. (s6-7)

 6. Template 5W, mengapa ada How? Materi Problem Formulation dan Pedoman h.19
 memakai 5W1H. How menjelaskan kondisi saat ini dan ideal, bukan pemilihan komponen.

 7. Masalah sudah menyebut SOC, bukankah bias? SOC disebut sebagai studi yang
 sudah ada. Kebutuhan tidak menetapkan metode. Alternatif memiliki konsep berbeda. (B100
 h.10, 14-18)

 8. Apa beda tiga alternatif? Scheduling membaca tabel, SOC menjaga kombinasi
 pengukuran, feedback RTO mengoptimasi saat operasi. (s5)

 9. Bagaimana AHP dapat dipercaya? Penilaian tim, rubrik, consistency dan uji
 sensitivitas. RTO menang jika bobot ekonomi >0,4885. (B100 h.18, 28)

 10. Mengapa batas proses bobot kecil? Syarat gugur menyaring; bobot membandingkan
 alternatif yang lolos. (B100 h.14, 17)

 11. Dari mana investasi Rp100 juta? Asumsi untuk titik impas, bukan penawaran vendor.
 (B100 h.21, 31)

 12. Mengapa slide 38 tak punya NPV? Alat lab yang tidak dijual berbeda dari penerapan
 kendali di kilang; slide 38 menghitung biaya pengembangan/pembuatan ulang.

 13. Seberapa realistis? Model belum dibandingkan data plant asli, controller lab berbeda
 dari DCS. Yang dapat dievaluasi adalah dampak gangguan dalam model. (s55)

 14. Mengapa komposisi diubah? Agar operating point bisa lebih ekonomis; penyesuaian
 lambat lewat make-up. Manfaat bersyarat sumber aliran. (B100 h.10, B300 h.6)
 Sumber: modul lama §9.2; lokasi slide B100 terdapat di lampiran deck.

## Halaman 32

 TANYA JAWAB · FOKUS PADA TUJUAN DAN PENGUJIAN

 Latihan sidang - produk dan B200
 15. Produk, model, atau metode? Produk test bench HIL; model dan metode adalah
 bagian yang digunakan untuk pengujian. (s7, s11)

 16. Pengguna? Perancang/peneliti struktur kendali, salah satunya calon pengguna Pak
 Risvan. (s3)

 17. Solusi ditentukan dari awal? Syarat hardware wajib, tetapi pilihan arsitektur dinilai
 dari lima alternatif dan tiga syarat gugur. (s12)

 18. Kenapa SOC? Komputasi sederhana saat operasi; skor 0,403 vs RTO 0,353. Skor bukan
 bukti universal. (s5, s43)

 19. Kenapa judul bergeser? Produk dipertegas menjadi alat yang bisa dibangun dan
 diukur. HIL sudah disebut B100. (s6)

 20. Kenapa Hammerfest? MFC tiga siklus saling terhubung, kompleks untuk kendali
 ekonomi; ada basis literatur publik, bukan data operasi langsung.

 21. Apa beda dengan riset Pak Risvan? Riset mengembangkan struktur kendali; produk
 membantu mengujinya dalam implementasi lab dengan gangguan sinyal. (s7)

 22. Apa yang baru? Gabungan objek MFC/SOC, jalur analog fisik, gangguan yang dapat
 diatur dan logging dalam satu bench biaya rendah. HIL itu sendiri bukan inovasi baru. (s44,
 s55)

 23. Mengapa bukan MPC? Fokus pada konsep offline-vs-online. MPC tidak dibandingkan
 tersendiri; jangan mengklaim sudah. (§8 pembelaan)

 24. Kenapa bukan simulasi noise? HIL ikut menguji implementasi fisik dan timing;
 simulasi tetap bisa berguna.

 25. Kenapa 19 wajib? Lima timing/batas, delapan kualitas bukti, enam fisik/keamanan. 26
 lain tetap diuji. (s9)

 26. Kenapa 1%? Target error alat seperlima bias maksimum 5% rentang, keputusan/asumsi
 tim. (B200 h.13)

 27. Uji latensi? Logic analyzer, frame valid sampai perintah, maksimum satu jam. (s49)

 28. Uji error? 11 titik per saluran dengan acuan multimeter, setiap titik harus lulus. (s49)

 29. Kenapa overshoot tidak wajib? Kinerja controller yang diuji. Alat harus dapat
 mencatat hasil dengan benar. (s28)

 30. Kenapa air laut 6-9 °C? Optimum acuan feasible tersedia dalam range uji, bukan
 seluruh kondisi Hammerfest. (s31)

 31. Verifikasi vs validasi? Memenuhi spesifikasi vs berguna bagi pengguna. (s10, s39)

 32. Tiga pengulangan cukup? Cukup sebagai cek awal keterulangan dengan target 1%;
 daya statistik terbatas. Laporkan sebaran, tambah pengulangan jika memungkinkan.
 Sumber: modul lama §9.3-9.4.

## Halaman 33

 TANYA JAWAB · KUASAI FUNGSI, ALASAN, BATAS

 Latihan sidang - B300 dan perangkat
 keras
 33. Dua board untuk apa? Mengisolasi emulator/controller dan memungkinkan jalur
 analog serta digital fisik. (s12-13)

 34. Jetson terlalu kuat? Model butuh deadline 5 ms; sudah dimiliki tim. Klaim kecukupan
 masih bersyarat uji S01. (s16)

 35. Mengapa ESP32 bukan PLC? Budget, penjadwalan prototipe; PLC lebih realistis
 industri tetapi melewati budget. (s12, s16)

 36. ADC bawaan tidak digunakan? Perkiraan error 60 mV / 2,3 V = 2,6%, melewati 1%.
 (s16)

 37. ADC 16 bit, DAC 12 bit? Chain dibatasi DAC 0,81 mV; ADC 12-bit yang dibandingkan 2
 mV gagal 1,5 mV. (s17)

 38. Scan 100 ms? Tambah tunda rata-rata 50 ms, sekitar 18% θ terkecil 0,28 s. Perlu
 verifikasi. (B300 h.10)

 39. Model 50 ms? Separuh scan dan kurang dari θ/5; periksa konvergensi dengan langkah
 lebih kecil. (S39)

 40. Jika data hilang? BACKUP setelah data basi >200 ms, tahan perintah terakhir maks. 10
 s, FAULT. Kabel analog berbeda: hitungan 1,8 s gagal S06. (s15)

 41. Error terbesar? Drift catu DAC 1,5 mV dari total estimasi 3,24 mV. (s17)

 42. UART vs RS-485/CAN? Kabel 1 m, murah dan cukup untuk target desain; industrial link
 memerlukan pertimbangan berbeda. (s35)

 43. Bagaimana panas? Ventilasi saja 18 K vs batas 15 K, maka perlu kipas. (s53)

 44. Bagaimana tuning PI? Model orde satu plus tunda, aturan SIMC, θ ditambah delay
 ukur. (B300 h.10)

 45. Mengapa tidak menyederhanakan model? Emulator sudah lebih ringkas; jika masih
 gagal deadline, fallback model orde satu + tunda. (s21)

 46. Sensor bias tapi terlihat normal? Tidak selalu terdeteksi; ini alasan merekam nilai
 proses model dan nilai diterima pengendali. (s13)
 Sumber: modul lama §9.5; B300 h.6-14.

## Halaman 34

 TANYA JAWAB · HINDARI OVERCLAIM

 Latihan sidang - status, pembimbing, dan
 keputusan
 47. Sudah sampai mana? Dokumen selesai; emulator dan demo satu loop laptop ada.
 Hardware belum dibangun/diukur. (s19-20)

 48. Kenapa PoC belum fisik? Logika dapat diuji murah lebih awal. Uji chain satu kanal
 adalah tahap berikutnya. (s19)

 49. Risiko terbesar? Model dinamik terlambat/tidak stabil, skor 20/25. Ringkas model kalau
 perlu. (s21)

 50. PCB terlambat? Rakit perfboard sementara; jadwal critical path tetap diperbarui. (s20)

 51. Kenapa Jetson Rp0? Uang tunai tidak keluar karena tercatat milik tim. Biaya replikasi
 tetap memasukkan aset. (s38)

 52. Pembagian kerja? Bennaya memegang kendali, hardware, software controller menurut
 slide. Yoga model dan board plant. Jangan buat data persentase aktual. (s40-41)

 53. Kalau mengulang? Uji satu kanal sinyal lebih awal, sebelum membekukan anggaran
 error. (s53)

 54. Demo SIL berarti alternatif A1? Ya untuk tahap awal. A1 gugur sebagai bentuk
 produk akhir, tetapi SIL tetap berguna untuk logika. Produk A3. (s12, s19)

 55. Apakah menggunakan AI? Ya untuk draf, perhitungan awal dan pemeriksaan
 dokumen. Tanggung jawab tetap tim. Hanya katakan telah menghitung ulang hal yang
 memang sudah kamu kerjakan.

 Topik yang sudah pernah disinggung Pak Rahmat
 - Transisi komposisi harus aman: perubahan lambat, S14/S15/S41 dan pembatas setpoint.

 - Optimum terlalu dekat batas: back-off; simulasi margin saja 147,9 USD/jam.

 - Optimasi gagal: tidak ada solver online di SOC, tetapi data dan controller bisa gagal; state
 machine.

 - Noise, delay, ±5%: bias injeksi S21, tambahan delay ukur sekitar 0,13 s.

 - Pindah manual/auto tanpa lonjakan: S18.

 - Kekurangan solusi: H lokal, optimum dekat batas, acuan steady state.

 - Penghematan perlu bukti lapangan: belum dapat kami klaim.

 Topik Pak Hilton berdasarkan cerita mahasiswa lain bukan bocoran; persiapkan 5W1H,
 kebutuhan, AHP, finansial, dan hubungan dokumen. Kalau penguji membawa aturan, jawab
 dengan rujukan, bukan opini.
 Sumber: modul lama §9.1, 9.2, 9.6-9.7.

## Halaman 35

 NASKAH LATIHAN · JANGAN DIHAFAL KATA PER KATA

 Panduan presentasi - slide 1 sampai 6
 Slide 1 - Judul (30 dtk). “Selamat pagi, Pak. Kami merancang test bench untuk menguji
 implementasi struktur self-optimizing control pada model kilang LNG mixed fluid cascade.
 Fokus kami bukan pembangunan kilangnya, melainkan alat penguji kendalinya.”

 Slide 2 - Masalah (2 menit). “Secara ekonomi, titik optimum proses berubah ketika
 kondisi berubah. Kita memilih SOC, tetapi saat implementasi, pengukuran tidak ideal.
 Literatur LNG yang kami rujuk banyak menilai kendali lewat simulasi dengan asumsi noise. Di
 model kami, loss noise saja 0,65 USD/jam; dengan back-off dan error lapangan ±0,4 K,
 skenario terburuk 281,4 USD/jam. Angka itu simulasi, belum pengukuran. Karena itu perlu
 alat untuk menguji efek implementasinya.” Tunjuk 5W1H dan gap hardware.

 Slide 3 - Stakeholder (1,5 menit). “Di B100 ada kebutuhan ekonomi, batas proses,
 ketepatan waktu, kemudahan dan bukti kinerja. Pengguna alat uji ini peneliti kendali. Pak
 Risvan mendukung arah produknya pada 20 Desember; angka spesifikasi masih perlu
 ditinjau dan diuji.” Jangan bilang operator sudah diwawancara.

 Slide 4 - Batasan (1 menit). “Kami punya keterbatasan anggaran tunai, akses plant,
 waktu TA dan kebutuhan perangkat keras. Karena tidak punya data operasi kilang, model
 disusun dari referensi publik. Target keselamatan dan ukuran ditetapkan untuk alat lab,
 bukan sertifikasi DCS.”

 Slide 5 - Alternatif solusi (1 menit). “Setpoint scheduling memilih target dari tabel; SOC
 menjaga kombinasi pengukuran; feedback RTO mengoptimasi saat operasi. AHP memilih
 SOC 0,403, dengan alasan keseimbangan ekonomi dan implementasi. RTO bisa menang jika
 prioritas ekonomi berubah.”

 Slide 6 - Jembatan B100/B200 (1 menit). “B100 menetapkan SOC sebagai pendekatan
 untuk masalah ekonomi kilang. P5 mencatat gap pembuktian fisik. Produk HIL sudah disebut
 sebagai prototipe, dan kini kami menjadikan test bench sebagai produk yang spesifikasinya
 bisa diverifikasi. Jika controller yang diuji berkinerja buruk namun alat mencatatnya dengan
 benar, itu temuan yang berguna.”

  Checkpoint sumber asli: akhir slide 5 sekitar 08.11; slide 6 selesai sekitar 08.12.

 Sumber: modul lama §10, slide 1-6; B100 h.5-18.

## Halaman 36

 NASKAH LATIHAN · B200 → B300

 Panduan presentasi - slide 7 sampai 12
 Slide 7 - Riset dan produk (1 menit). “Model dan struktur SOC berada pada sisi riset. Alat
 fisik yang menjalankan pengujian, menginjeksi gangguan dan menyimpan log adalah produk
 TA. Model/struktur dapat diperbarui selama interface-nya sesuai.”

 Slide 8 - Kebutuhan dan tujuan (1 menit). “Tujuannya menyediakan lingkungan uji yang
 dapat dipakai peneliti untuk membandingkan perilaku kendali saat dijalankan pada
 hardware. Sasaran kami bukan membuktikan penghematan di Hammerfest, karena tidak
 terhubung ke fasilitas tersebut.”

 Slide 9 - Wajib lulus (2,5 menit). “19 dari 45 spesifikasi wajib kami bagi dalam tiga
 pertanyaan: apakah timing dan batas aman (5), apakah bukti pengujian bisa dipercaya (8),
 apakah alat aman dan sesuai keterbatasan (6). Contoh target S07, 1% analog; S05, 100 ms;
 S06, 300 ms; S30, 30 W. Sisanya tetap dilaporkan.” Tunjuk tiga kelompok.

 Slide 10 - Verifikasi (1,5 menit). “Kami memakai pengujian unit, integrasi, sistem, dan
 ketahanan. Misalnya S07 diuji pada tiap kanal dengan 11 titik dan multimeter; S05 diukur
 menggunakan logic analyzer selama satu jam. Validasi dilakukan bersama pengguna untuk
 mengetahui apakah alat berguna.” Jangan bilang rencana sudah dilakukan.

 Slide 11 - Level 0 (1 menit). “Kotak menerima konfigurasi SOC, model, gangguan
 proses/sinyal, perintah pengguna dan daya. Keluaran utamanya log, status dan indeks
 kinerja. Alat mengukur respons berdasarkan model.” Ikuti arah input-output.

 Slide 12 - Alternatif arsitektur (1,5 menit). “A1 semua software gugur, PLC juga gugur
 karena biaya. Tiga sisanya diberi skor. A3 dua board dengan analog dan digital mendapat
 4,20 dari 5; A5 digital-only 3,60. Yang membedakan keduanya adalah jalur fisik untuk
 menguji efek analog.”

  Checkpoint sumber asli: slide 10 selesai 08.18, slide 12 sekitar 08.20.30.

 Sumber: modul lama §10, slide 7-12; B200 h.4-13; B300 h.6-7.

## Halaman 37

 NASKAH LATIHAN · RANCANGAN HARDWARE

 Panduan presentasi - slide 13 sampai 18
 Slide 13 - Level 1 (1,5 menit). “Jetson menjalankan emulator. ESP32 menjalankan
 controller. Di antaranya terdapat jalur digital UART dan enam saluran analog. Empat
 pengukuran dan dua perintah lewat DAC, buffer, kabel, filter, ADC. Panel memberi bias dan
 putus kabel secara fisik, sedangkan noise tambahan dan valve macet di model.”

 Slide 14 - Fungsi modul (1 menit). “Tiga loop tekanan lokal ada di board kilang. Lima
 loop suhu, SOC, selector dan rasio berada pada controller. Model setiap 50 ms, PI 100 ms,
 SOC/rasio 1 s. Log dan dashboard dikelola board kilang.”

 Slide 15 - State diagram (1 menit). “Alat mulai INIT, memeriksa konfigurasi dan kalibrasi,
 kemudian MANUAL. AUTO menjalankan kendali. Data tidak valid membawa ke BACKUP yang
 menahan perintah terakhir untuk sementara, maksimal 10 s. Jika tidak pulih, FAULT dan
 reset diperlukan. Output saat FAULT belum ditentukan rinci.”

 Slide 16 - Komponen (1 menit). “Jetson dipilih untuk komputasi emulator dan cadangan
 deadline; ESP32 dipilih untuk scan periodik. ADS1115/MCP4725 mendukung akurasi dan
 resolusi yang ditargetkan. Buffer rail-to-rail, filter RC, UART 460,8 kbaud melengkapi chain.”

 Slide 17 - Error dan latensi (1,5 menit). “Perhitungan desain worst-case error saluran
 3,24 mV atau 0,11% dari batas 1%. Estimasi transaksi 11,1 ms dari target 100 ms. Ini
 berbeda dengan umur informasi rata-rata 133 ms. Tambahan delay itu masuk tuning PI.
 Semua angka desain belum diukur.”

 Slide 18 - BOM dan biaya (1 menit). “Tunai Rp1.247.500 dari batas Rp1,5 juta, termasuk
 kontingensi. Jetson dan ESP32 tercatat milik tim sehingga nilainya Rp0 untuk cash cost,
 bukan untuk replikasi. Estimasi total daya 26 W.”

  Checkpoint: slide 17 sekitar 08.26.30; slide 18 sekitar 08.27.30.

 Sumber: modul lama §10, slide 13-18; B300 h.7-16.

## Halaman 38

 NASKAH LATIHAN · PENUTUP DAN TRANSISI KE DEMO

 Panduan presentasi - slide 19 sampai 24
 Slide 19 - PoC (1 menit). “Versi demo hari ini menguji loop T_LNG, logika mode, link dan
 log di laptop. Bagian analog, Jetson dan ESP32 fisik belum diuji. Tahap berikutnya menguji
 satu kanal analog dan timing model sebelum PCB dibuat.”

 Slide 20 - Gantt (1 menit). “Jalur kritis dimulai uji satu kanal, desain dan pemesanan PCB,
 perakitan, integrasi dan uji sistem. Monev B400 W7, B500 W14, tanda tangan W16.
 Prioritasnya memastikan chain sebelum mengunci desain PCB.”

 Slide 21 - Risiko (1 menit). “Risiko model dinamik tertinggi 20/25. Mitigasinya pengujian
 model lebih awal, pengurangan kompleksitas atau model cadangan. Alat bukan pengendali
 industri siap pakai, tidak terhubung ke plant dan tidak menghasilkan klaim kinerja
 lapangan.”

 Slide 22 - Traceability (1 menit). “Kami memastikan spesifikasi berasal dari kebutuhan.
 Misalnya P3/N3 waktu perintah → S05 → anggaran waktu → prosedur logic analyzer. Dengan
 itu tiap pilihan desain bisa dilacak sampai metode verifikasi.”

 Slide 23 - Dampak (sekitar 30-60 dtk). “Model menunjukkan loss akibat
 ketidaksempurnaan sinyal dapat lebih besar daripada loss SOC ideal. Angka 0,65, 147,9 dan
 281,4 USD/jam masing-masing skenario terpisah. Bukan hasil ukur atau penghematan nyata.
 Alat membantu menguji hubungan tersebut.”

 Slide 24 - Kesimpulan (1,5 menit). “B100 memilih SOC, B200 menetapkan 45 spesifikasi
 dengan 19 wajib, B300 memilih rancangan A3. Selanjutnya kami membangun dan
 memverifikasi alat serta melakukan validasi pengguna. Kontribusi kami adalah test bench
 skala lab untuk menguji struktur kendali dan efek implementasinya.”

  Presentasi target 28-30 menit. Checkpoint akhir slide 24 sekitar 08.33.30.
  Setelah presentasi, buka daftar lampiran slide 25; tanya jawab 65 menit, demo
  15 menit. Jadwal resmi perlu konfirmasi karena tabel mencetak 04-Dec-26,
  kemungkinan typo untuk Senin 4 Januari 2027.

 Sumber: modul lama §10, slide 19-24; deck dan Panduan Demo PoC.

## Halaman 39

 REFERENSI · ANGKA YANG PERLU BISA DIJELASKAN

 Lembar angka cepat - hafalkan jenis
 buktinya
  Angka                                    Jenis                Makna

  0,243 / 0,403 / 0,353                    Skor tim             Scheduling / SOC / RTO

  45; 19 = 5+8+6                           Keputusan            Total; wajib

  3,24 / 4,20 / 3,60                       Skor tim             A2/A3/A5

  50 ms / 100 ms / 1 s                     Keputusan            Model/PI/SOC-rasio

  5 ms                                     Target               Waktu hitung per step model

  11,1 ms / 133 ms                         Hitungan             Latensi perintah / umur pengukuran

  0,28 s                                   Simulasi             θ terkecil sh3

  200 ms / 300 ms / 10 s                   Keputusan            Umur data / waktu BACKUP / lama BACKUP

  220 ms / 1,8 s                           Hitungan             Deteksi frame hilang / kabel analog putus

  31 = 4+27; 16 = 2+14                     Keputusan            Sinyal ukur dan perintah

  0-3 V; ±150 mV                           Keputusan            Rentang; bias maksimal

  3,24 mV / 0,11%                          Hitungan             Error analog desain

  4,94 mV / 0,16%                          Hitungan             Termasuk ketidakpastian multimeter

  0,81 mV                                  Hitungan             Satu kode DAC

  460,8 kbaud / 120 B / 68 B               Keputusan            UART, frame D1, frame D2

  26 W; batas 30 W                         Hitungan/target      Daya total

  29 K / 18 K / 15 K                       Hitungan/target      Tertutup/ventilasi/batas termal

  Rp1.247.500 / Rp1,5 juta                 Hitungan/target      Cash cost / budget

  18.219,95 USD/jam                        Simulasi             J* nominal

  139,52 MW                                Simulasi             Daya poros kompresor nominal

  0,65 / 147,9 / 281,4 / 417,2             Simulasi USD/jam     Noise / margin / margin+error ±0,4 K / ±0,6
                                                                K

  16 / 12 / 4                              Simulasi             Besaran operasi, batas aktif, DOF R1

  163,25 USD/jam                           Simulasi bersyarat   Manfaat komposisi jika tersedia sumber
                                                                tambahan

 Tidak ada angka hasil ukur prototipe hardware. Jika ditanya asal angka, gunakan kata
 simulasi, perhitungan desain, keputusan/target, skor tim atau asumsi.
 Sumber: START-HERE §4; modul lama §11; B100-B300, slide 42.

## Halaman 40

 PENUTUP · GUNAKAN MODUL INI BERSAMA DECK ASLI

 Arah belajar dan rujukan
 Modul ini dipadatkan khusus untuk persiapan, bukan pengganti dokumen resmi. Susunan
 utamanya mengikuti topik modul lama, tetapi proses LNG dasar tidak diulang. Fokus utama:
 alasan B100, spesifikasi B200, desain B300, interpretasi angka, dan pembelaan batas
 proyek. Tidak menggunakan analogi UAV.

 Cara menilai kesiapanmu
 - Ceritakan alasan metode kendali dipilih dan alasan HIL dibuat dalam 90 detik.

 - Hitung c = 14 dari contoh, jelaskan DOF, R1/R2, back-off dan ratio control.

 - Sebut 19 spesifikasi wajib menurut tiga kelompok; jelaskan satu cara uji tiap kelompok.

 - Gambar Level 0 dan Level 1 tanpa melihat. Ikuti T_LNG model → tegangan → pengendali →
 perintah.

 - Hitung 3,24 mV, 11,1 ms, 133 ms, resolusi 0,81 mV, biaya dan termal.

 - Jelaskan kenapa S06 analog dan S38 saat ini bermasalah; hafalkan sepuluh keputusan
 terbuka.

 - Coba pertanyaan latihan sambil cari slide appendix; jalankan PoC dan siapkan cadangan.

 Rujukan utama (klik untuk membuka)
 Modul asli (88 halaman), versi teks
 START-HERE, status 27 Desember 2026
 B100 revisi 002
 B200 revisi 003
 B300 revisi 002
 Slide seminar (63 slide)
 Panduan demo PoC
 Rencana uji
 Literatur penting: Skogestad (2000) untuk prinsip SOC; Jensen & Skogestad (2006) MFC,
 fixed composition; Verheyleweghen & Jäschke (2019) untuk simulasi SOC LNG; Dirza &
 Skogestad (2024) terkait implementasi RTO; Skogestad (2003) SIMC; Dieter & Schmidt
 (2009) desain. Buka bab 12 modul asli untuk halaman dan daftar lengkap literatur. Untuk
 klaim fisik umum, studi Yin, Li & Cai (2015), DOI 10.1016/j.compchemeng.2015.05.005,
 melaporkan evaluasi eksperimental SOC pada refrigerasi kompresi uap; tidak membuktikan
 implementasi System 25. HIL sendiri sudah lazim dalam pengujian embedded controller.

  Kamu tidak harus menghafal semua kalimat. Yang perlu kamu kuasai adalah
  bagaimana sebuah keputusan menjadi sebuah desain, dan bagaimana desain itu
  nantinya diuji.
