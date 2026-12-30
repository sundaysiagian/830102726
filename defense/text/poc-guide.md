<!-- Slide numbers in this file belong to the 63-slide deck. The current deck has 118 slides: see defense/current/README.md. -->
# Panduan Demo PoC

Salinan teks otomatis dari `defense/Panduan-Demo-PoC.pdf`. Tata letak tabel bisa bergeser dan gambar tidak ikut; kalau ragu, PDF yang berlaku.

## Halaman 1

Panduan Demo PoC
TA2627.01.038 · Seminar proposal Senin, 4 Januari 2027, 08.00–10.00, Ruang Seminar LSKK
Demo ini menunjukkan satu loop tertutup suhu LNG (T_LNG), baris pertama rencana Proof of Concept (PoC)
di slide 19. Laptop menjalankan dua program terpisah. Program pertama adalah model kilang. Program kedua
adalah pengendali, dengan kode yang juga disiapkan untuk ESP32. Keduanya hanya bertukar frame data.

Apa yang dibuktikan dan apa yang belum
 Sudah ditunjukkan   Belum ditunjukkan
   Loop T_LNG tertutup dan stabil terhadap model   Rantai sinyal analog: DAC, kabel, filter, ADC
   kilang, waktu nyata 1:1, Δt 50 ms   (S07, S08)
   Pengelola mode: INIT, MANUAL, AUTO,   Waktu hitung model di Jetson (S01)
   BACKUP, FAULT (slide 15)   Kabel UART antarboard selama 1 jam (S12)
   Kabel data putus → BACKUP dalam ≤ 300 ms,   Pengendali di ESP32, kecuali versi ESP32 yang
   lalu FAULT setelah 10 s   dipakai
   Format frame dan pemeriksaan data sesuai   Empat loop superheat (selisih suhu gas isap
   Lampiran K   terhadap titik embunnya). Di demo ini
   Log 10 Hz yang bisa diunduh   keempatnya dijaga di sisi kilang.

Semua angka suhu dan daya berasal dari model. Jangan menyebutnya hasil pengukuran. Waktu di pojok
kanan bawah layar memang diukur, tetapi di laptop, sehingga tidak membuktikan S01.

Sebelum seminar dimulai
1. Colokkan charger. Matikan notifikasi Windows (Focus atau Do not disturb).
2. Klik dua kali 1 MULAI DEMO. Satu jendela hitam dan layar operator terbuka. Jendela hitam itu menjaga
   demo, jadi perkecil saja.
3. Klik dua kali 2 PERIKSA DEMO, tunggu sekitar satu menit sampai muncul SIAP DEMO. Loop sudah AUTO.
4. Tekan F11 di browser. Buka PowerPoint, lalu coba pindah dengan Alt+Tab.
5. Biarkan demo berjalan selama presentasi dan tanya jawab. Saat giliran demo, loop sudah AUTO lebih dari
   10 menit, sesuai kriteria slide 19.

Susunan demo, sekitar 6 menit
 Menit Yang dilakukan   Yang dikatakan
 0:00   Tunjuk dua kotak di atas   “Ini versi awal PoC di slide 19. Kilangnya model, pengendalinya
   grafik.   program terpisah. Keduanya hanya bertukar frame data. Rantai
   sinyal analognya belum ada, karena modul ADC dan DAC belum
   dibeli.”
 0:40   Tunjuk mode AUTO dan   “Loop sudah berjalan lebih dari 10 menit. Setpoint-nya −155,4 °C,
   waktu di kiri bawah.   0,4 K di bawah batas −155 °C, sebagai jarak aman.”
 1:00   Klik Laju gas masuk 103%.   “Gas masuk naik 3%, jadi beban pendinginan bertambah.
   Tunggu sekitar satu menit.   Pengendali menaikkan daya kompresor. Garis putus-putus
   adalah suhu bila perintahnya ditahan: terus naik, sedangkan loop
   tertutup kembali ke setpoint.”

## Halaman 2

Menit Yang dilakukan   Yang dikatakan
 2:20   Klik Bias T_LNG −1. Tunggu   “Sensornya sekarang salah 1 K. Bagi pengendali suhunya terlihat
   sekitar 25 s.   baik, padahal suhu proses melewati batas. Selisih inilah yang
   ingin diukur alat uji kami, dengan gangguan yang besarnya bisa
   diatur.”
 2:50   Klik Bias 0. Tunggu sekitar 40   “Bias dihilangkan, suhu kembali ke bawah batas.”
   s.
 3:30   Klik Kabel data: putus.   “Data berhenti datang. Pengendali masuk BACKUP dan menahan
   perintah sah terakhir. Waktunya terlihat di bawah, batasnya 300
   ms. Setelah 10 s mode menjadi FAULT.”
 4:00   Klik tersambung, lalu Reset,   “FAULT hanya bisa ditinggalkan lewat reset. Konfigurasi
   lalu AUTO.   diperiksa ulang, masuk MANUAL, lalu AUTO tanpa lonjakan
   perintah.”
 4:40   Klik Unduh log, buka file CSV.   “Semua kejadian terekam 10 kali per detik, jadi uji bisa dianalisis
   ulang.”
 5:20   Kembali ke slide 19.   “Berikutnya model pindah ke Jetson, pengendali ke ESP32, dan
   T_LNG lewat DAC, kabel, dan ADC. Kriteria lulusnya tetap.”

Bila waktunya hanya 3 menit, pakai bagian 0:00, 1:00, dan 3:30.

Bila ada masalah
 Gejala   Tindakan
 Mode BACKUP muncul sendiri   Tunggu 2 s, klik Konfirmasi, lalu AUTO. Laptop sempat tersendat
   lebih dari 100 ms. Katakan apa adanya: “data terlambat, dan
   pengendali bereaksi sesuai rancangan.”
 Mode FAULT   Pastikan kabel tersambung, klik Reset, lalu AUTO.
 Layar tidak bergerak   Tekan F5. Bila tetap diam, jalankan 4 HENTIKAN DEMO, lalu 1 MULAI
   DEMO.
 Laptop atau proyektor bermasalah   Putar video cadangan. Simpan salinannya di ponsel dan flash disk.

Pertanyaan yang mungkin muncul
 Pertanyaan   Jawaban
 Bukankah ini software-in-the-   Ya, versi laptop ini software-in-the-loop. A1 gugur sebagai bentuk
 loop, alternatif A1 yang gugur?   produk, karena tidak menguji efek sinyal fisik. Untuk PoC tahap awal,
   versi ini berguna untuk memeriksa logika kendali dan format data
   sebelum ada perangkat yang dibeli. Produknya tetap A3.
 Jadi apa yang baru terbukti?   Logika kendali, pengelola mode, format frame, dan log bekerja
   bersama dalam waktu nyata. Error sinyal, jitter, dan waktu hitung di
   board belum terbukti.

## Halaman 3

Mengapa BACKUP kadang 150   Batasnya umur data 200 ms, dihitung dari frame sah terakhir. Saat
 ms, kadang 200 ms?   kabel diputus, frame terakhir sudah berumur 0–100 ms, jadi BACKUP
   datang sekitar 100–210 ms setelah kabel putus. Semuanya di bawah
   300 ms.
 Dari mana setelan PI-nya?   Dari respons model: tunda sekitar 4 s dan respons awal beberapa
   detik. Dipilih gain 4 MW/K dan waktu integral 12 s dari enam
   pasangan yang dicoba, dengan overshoot (lonjakan melewati
   setpoint) di bawah 3% untuk step 1 K di model. Laju perintah dibatasi
   0,65 MW/s, yaitu 1% rentang per detik.
 Mengapa perangkat kerasnya   Pengadaan modul (pekerjaan 3.3, minggu L2) belum dimulai.
 belum ada?   Pekerjaan 3.3 masih punya float, tetapi uji rantai sinyal (2.2) ada di
   jalur kritis dan membutuhkan modul itu. Karena itu, modul ADC dan
   DAC dipesan lebih dulu setelah seminar.
 Mengapa hanya satu loop?   T_LNG adalah sinyal dengan kerugian terbesar per 1% rentang (slide
   35), dan satu loop sudah melewati semua bagian utama. Perintah lain
   mengikuti titik optimum model v10 di sisi kilang. Loop superheat dan
   lapisan c = Hy masuk di pekerjaan 3.4.1 (slide 20).
 Apakah modelnya sudah   Belum, karena data kilang tidak tersedia. Model dibandingkan
 divalidasi dengan kilang?   dengan model v10. Efek perangkat dinilai dari selisih dua uji pada
   model yang sama.
 Apa yang dipelajari dari PoC ini?   Menurut Lampiran K, frame yang nomor urutnya melompat ditolak.
   Akibatnya, satu frame rusak membuat dua frame hilang dan
   pengendali masuk BACKUP, padahal alasan S12 mengandaikan dua
   kerusakan berturut-turut. Aturan ini perlu diputuskan di B400,
   misalnya dengan menerima lompatan maju yang datanya masih
   segar.

Bila ESP32 ada di tangan
Versi ini lebih kuat, karena pengendalinya berjalan di perangkat keras sungguhan. Tidak perlu komponen lain,
cukup kabel micro-USB yang bisa membawa data.
 1. Colokkan ESP32, lalu jalankan PASANG KE ESP32 sekali saja. Bila muncul “Connecting…”, tahan tombol
   BOOT sampai proses mulai. Isi ESP32 yang lama akan tertimpa.
 2. Jalankan 3 MULAI DEMO ESP32 sebagai pengganti 1 MULAI DEMO, lalu 2 PERIKSA DEMO.
 3. Saat demo, tahan tombol BOOT untuk memutus jalur data ke ESP32: 1 s untuk BACKUP, lebih dari 10 s
   untuk FAULT. Tombol EN me-reset board.
Kalimat pembukanya menjadi: “Pengendalinya sudah berjalan di ESP32. Kilangnya masih di laptop, dan
T_LNG masih lewat USB, belum lewat sinyal analog.” Firmware ini sudah berjalan di emulator ESP32, tetapi
belum dicoba di board fisik.
