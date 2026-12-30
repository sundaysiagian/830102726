# Current seminar deck, text copy (98 slides, 30 December 2026)

Automatic text copy of `TA262701038_Seminar.pptx` in this folder, with speaker notes ("Catatan pembicara"). It replaces the 63-slide text in `defense/text/slides.md`. Slide 98 is hidden. Quoted journal pages are pictures: here only their captions appear, so open the PDF to read them.

## Slide 1
[Gambar: Kapal tanker LNG di terminal Hammerfest]
[Gambar: Logo ITB]
[Gambar: Logo STEI ITB]
TA2627.01.038
LNG Control
Alat Uji Hardware-in-the-Loop untuk Sistem Kendali Self-Optimizing Kilang LNG Hammerfest (Snøhvit)
B200 dan B300
Bennaya Jonathan Raja Partogi Siagian (13223099) Gregorius Yoga Robianto (13223010)
Pembimbing akademik: Nur Ahmadi, Ph.D. dan Anggera Bayuwindra, Ph.D.  |  Pembimbing industri: Risvan Dirza, Ph.D.
4 Januari 2027   |   Capstone Engineering Design, EL4090
**Catatan pembicara:** 0,5 menit
Selamat pagi, Bapak dan Ibu. Perkenalkan, saya Bennaya. Rekan satu tim saya Gregorius Yoga. Judul kami LNG Control, yaitu alat uji untuk sistem kendali kilang LNG Hammerfest. Kilangnya berupa model, sedangkan pengendalinya perangkat fisik.
Paparan ini sekitar 26 menit. Urutannya masalah, produk, spesifikasi, desain, lalu rencana pengujian. Kutipan halaman asli dari pustaka utama ada di lampiran.

## Slide 2
B100, Subbab 2.1 (rangkuman 1/4)
Lampiran:
A angka model
I kilang nyata
R dua sebab
S komposisi
U noise
W metode SOC
Masalah: dua sebab operasi menjauh dari optimum
Sebab 1: kondisi kilang berubah Gas umpan, suhu air laut, atau batas daya berubah, sehingga titik termurah siklus pendingin mixed fluid cascade (MFC) bergeser. Komposisi refrigeran ikut menentukan titik itu (Lampiran S). Self-optimizing control (SOC) dipilih terutama untuk sebab ini: gabungan pengukuran dijaga konstan sehingga operasi tetap dekat optimum (Lampiran W).
Sebab 2: pengendalinya tidak sempurna Pengukuran membawa noise dan bias, resolusinya terbatas, perintah terlambat, dan sensor dapat gagal (Lampiran R). Studi SOC kilang LNG yang dirujuk menetapkan besar noise di simulasi (Lampiran U). Pengaruhnya di perangkat kendali fisik diukur oleh produk TA ini.
| 5W1H | Jawaban |
|---|---|
| Siapa | Perancang struktur kendali (peneliti kendali di industri, misalnya pembimbing industri kami) |
| Apa | Seberapa dekat operasi dengan optimum (biaya terendah pada kondisi yang sama) bila kondisi kilang berubah dan pengendalinya tidak sempurna |
| Kapan, di mana | Saat struktur kendali masih dirancang, sebelum diterapkan ke sistem kendali terdistribusi (DCS) kilang Hammerfest; alat uji dipakai di meja lab |
| Mengapa (akar masalah) | Besar error masih ditetapkan di simulasi, belum diukur. Pada model proses, kerugian terburuk naik dari 0,65 menjadi 281,4 USD/jam bila jarak aman (back-off) dan error acak instrumen (0,4 K untuk suhu LNG, TLNG) ikut dihitung (Lampiran A) |
| Bagaimana | Keadaan saat ini: pengaruh error pengendali dihitung di simulasi. Keadaan ideal: pengaruhnya diukur di perangkat fisik dengan gangguan sinyal yang besarnya bisa diatur |
Sumber: [1] hlm. 495–496, [17], [18], [19]; angka kerugian dari simulasi model proses
2
**Catatan pembicara:** 1,6 menit
Gas alam perlu didinginkan sampai sekitar minus 162 derajat Celsius agar menjadi cair dan bisa dikirim dengan kapal. Kilang Hammerfest memakai tiga siklus pendingin bertingkat yang disebut mixed fluid cascade, atau MFC.
Ada satu titik operasi yang paling murah, yang kami sebut optimum. Operasi menjauh dari titik itu karena dua sebab. Pembagian ini mengikuti Skogestad, tahun 2000.
Sebab pertama, kondisi kilang berubah. Suhu air laut naik, laju gas berubah, atau batas daya tercapai. Komposisi refrigeran juga ikut menentukan letak titik termurah itu. Untuk sebab ini, kami memilih self-optimizing control, atau SOC. Gabungan beberapa pengukuran dijaga konstan, sehingga kilang tetap dekat optimum tanpa optimasi berulang.
Sebab kedua, pengendalinya tidak sempurna. Bacaannya bercampur noise, perintahnya terlambat, dan sensornya bisa rusak. Dalam simulasi kami, kerugian terburuk hanya 0,65 dolar per jam kalau yang dihitung noise saja. Kalau jarak aman dan error instrumen, dengan 0,4 kelvin untuk suhu LNG, ikut dihitung, angkanya menjadi 281,4 dolar per jam.
Di studi yang kami rujuk, besar error itu ditetapkan di simulasi. Produk kami adalah alat untuk mengukur pengaruhnya di perangkat kendali fisik.

## Slide 3
B100, Subbab 2.1.4 (rangkuman 2/4)
Lampiran:
B bobot kebutuhan
L dokumen
Kebutuhan dan stakeholder
| Kebutuhan B100 | Kano | Bobot | Pada alat uji |
|---|---|---|---|
| N1 Kinerja ekonomi | kinerja | 0,394 | kinerja kendali terukur tiap uji |
| N2 Pemenuhan batas | wajib (syarat gugur) | 0,124 | nilai proses di model tidak melewati batas |
| N3 Perintah tepat waktu | wajib (syarat gugur) | 0,234 | siklus scan, jitter, latensi terbatas |
| N4 Kemudahan penggunaan | wajib | 0,124 | status jelas, tanpa laptop |
| N5 Bukti kinerja | kinerja | 0,124 | rekaman lengkap, uji bisa diulang |
| Stakeholder | Kebutuhan utama | Konflik |
|---|---|---|
| Pengguna peneliti: Risvan Dirza, Ph.D. | akurasi model, rekaman (N1, N5) | akurasi vs. biaya board |
| Penilai: pembimbing akademik, Dosen Tim TA | perangkat keras sungguhan, spesifikasi yang bisa diukur | lingkup vs. 32 minggu |
| Pengguna lain: pengajar, peneliti lab | mudah dipasang, status jelas (N4) | sederhana vs. jumlah saluran |
| Pendana: tim dan Prodi (anggaran tunai ≤ Rp1,5 juta) | biaya terkendali | anggaran vs. realisme |
| Bukan pengguna: operator kilang | tidak untuk keputusan operasi | berlabel prototipe konsep |
Bobot dari analytic hierarchy process (AHP) kriteria B100, consistency ratio (CR) ≈ 0,002; matriks dan pohon kebutuhan ada di Lampiran B.
Kutipan langsung pengguna (3 Okt. 2026) “[...] keuntungan MFC justru pada flexibilitas untuk mengontrol komposisi refrigerantnya. [...] Pendekatan dengan loss yang paling sedikit adalah pendekatan terbaik.” Untuk alat uji (20 Des. 2026): “test bench ini produk yang menarik yang saya rasa sudah sejalan dengan diskusi saya di awal-awal dengan Pak Nur.”
Pembuat: Bennaya (sistem kendali, perangkat keras, perangkat lunak board pengendali); Yoga (model proses, model kilang di board, skenario). Pengelola alat setelah TA: diusulkan laboratorium pembimbing. Regulasi dan acuan: Pedoman TA [45], IEC 61140 [42]. Mitra: pemasok modul dan PCB [36]–[38].
Sumber: dokumen B100 Tabel 4 dan A6; [45] subbab 5.4; [50]
3
**Catatan pembicara:** 1,4 menit
Dari B100 ada lima kebutuhan. Dua di antaranya syarat gugur. Pertama, batas proses harus selalu dipenuhi. Kedua, perintah kendali harus keluar tepat waktu. Kalau salah satunya gagal, keunggulan lain tidak dihitung.
Bobot tertinggi ada di kinerja ekonomi, yaitu 0,394. Di alat uji, kebutuhan ini menjadi kinerja kendali yang diukur di setiap uji, karena biaya dipengaruhi seberapa baik suhu dan tekanan dijaga. Dua kebutuhan sisanya adalah alat harus mudah dipakai, dan hasil ujinya harus terekam lengkap supaya bisa diulang.
Pengguna alat ini adalah peneliti kendali, yaitu orang yang merancang struktur kendali dan ingin tahu bagaimana struktur itu bekerja di perangkat fisik. Operator kilang bukan penggunanya, dan alat ini tidak dipakai untuk keputusan operasi. Dosen pembimbing berperan sebagai penilai, dan kebutuhannya adalah perangkat keras sungguhan dengan spesifikasi yang bisa diukur.
Pada 20 Desember, pembimbing industri kami, sebagai calon pengguna, menilai alat uji ini menarik dan sejalan dengan diskusi awal.

## Slide 4
B100, Subbab 2.1.3 dan 2.3 (rangkuman 3/4)
Lampiran:
A angka model
J biaya
C11 termal
C12 keselamatan
AC pemeriksaan model
AD data kilang
Analisis batasan
| Batasan | Nilai | Akibat bagi desain |
|---|---|---|
| Tim dan waktu | 2 orang × ≥ 15 jam/minggu × 32 minggu ≈ 960 jam [45] | Modul siap pakai; hanya 2 PCB dirancang tim |
| Anggaran tunai | ≤ Rp1,5 juta (batasan proyek, bukan spesifikasi) | Board milik tim dipakai ulang (Rp0); PLC industri tidak terjangkau |
| Data kilang | tidak tersedia | Model disusun dari pustaka dan data publik (Lampiran AD); alat uji berlabel prototipe konsep |
| Aturan TA | harus ada perancangan perangkat keras [45] | Sistem kendali berjalan di perangkat keras sungguhan, tanpa laptop; jumlah board dipilih di B300 (slide 13) |
| HSE | tegangan ekstra-rendah; panas; limbah elektronik | Di dalam enclosure hanya 19 V, 5 V, 3,3 V DC (≤ 20 V, S34); adaptor bersertifikat di luar; kenaikan suhu ≤ 15 K; modul dipakai ulang |
| Manufaktur | dirakit tim di lab, satu unit | Modul siap pakai di soket; 2 PCB dua lapis dari pabrik PCB; tanpa SMD fine-pitch yang harus disolder tangan |
| Regulasi | acuan ELV dan IP, bukan sertifikasi | IEC 61140 (ELV ≤ 120 V DC) [42], IEC 60529 IP20 [43]; diberi label prototipe, bukan alat ukur bersertifikat |
| Lingkup kendali | lapisan setpoint; proteksi kilang terpisah | Pengendali tidak menggantikan sistem proteksi; hanya diuji di lab, tidak tersambung ke kilang |
| Komputasi model | tiap titik operasi model proses dihitung dengan menyelesaikan satu sistem persamaan nonlinier | Model dinamik dengan Δt tetap di board kilang; model proses dihitung offline sebagai acuan |
| Keamanan, kesejahteraan, budaya, global, keberlanjutan | alat offline, tanpa data rahasia; tidak berdampak langsung pada kesejahteraan atau budaya | Dashboard web read-only, dengan password; board dipakai ulang; tanpa baterai |
Sumber: [45] subbab 4.2, [33], [42], [43]; batasan proyek dari dokumen B100
4
**Catatan pembicara:** 1,0 menit
Ada empat batasan yang paling menentukan desain kami. Pertama, tim kami hanya dua orang, jadi kami memakai modul siap pakai dan hanya merancang dua PCB sendiri.
Kedua, anggaran tunainya 1,5 juta rupiah. PLC industri tidak terjangkau dengan anggaran ini. Ketiga, data operasi kilang tidak tersedia, jadi modelnya kami susun dari pustaka dan data publik. Ini cukup untuk tujuan kami, karena yang dibandingkan adalah dua uji pada model yang sama, untuk perubahan kecil di sekitar titik operasinya.
Keempat, aturan tugas akhir mengharuskan ada perancangan perangkat keras. Untuk keselamatan, tegangan di dalam enclosure paling tinggi 20 volt DC, dan adaptornya ada di luar. Adaptornya pun yang bersertifikat.

## Slide 5
B100, Subbab 2.2 (rangkuman 4/4)
Lampiran:
B bobot kebutuhan
C asal konsep
W metode SOC
Z metode pembanding
Alternatif solusi
Metode kendali (AHP di B100)
Bentuk produk (dipilih di B300) B100: model virtual di komputer (rencana Jetson Orin Nano), pengendali fisik, board antarmuka. B300: lima arsitektur dibandingkan (slide 13). Yang terpilih: dua embedded board yang tersambung lewat sinyal analog.
S1 Penjadwalan setpoint
0,243
S2 Self-optimizing control
0,403
S3 Feedback RTO
0,353
Kriteria: C1 economic loss 0,394; C2 data dan perhitungan 0,234; C3 implementasi dan penggunaan, C4 penanganan batas, C5 kemudahan pembuktian, masing-masing 0,124. CR ≈ 0,002. RTO = real-time optimization. Matriks perbandingan berpasangan ada di Lampiran B.
SOC dipilih karena hitungan beratnya selesai sebelum operasi. RTO konvensional harus menunggu proses mencapai steady state sebelum modelnya diperbarui, sedangkan feedback RTO yang dibandingkan memerlukan estimasi gradien selama operasi (Lampiran Z). Selisih skornya 0,05, sehingga urutan ini berlaku untuk kriteria dan bobot di atas. Arsitektur perangkat dipilih terpisah di B300 ([45] subbab 3.3.6).
Sumber: dokumen B100 Tabel 6–7 dan A6; [48]; [8] hlm. 2; [3] hlm. 230
5
**Catatan pembicara:** 0,9 menit
Di B100 kami membandingkan tiga metode kendali dengan perbandingan berpasangan. Penjadwalan setpoint mendapat 0,243. Feedback real-time optimization, atau feedback RTO, mendapat 0,353. SOC mendapat nilai tertinggi, 0,403.
SOC terpilih karena perhitungan beratnya selesai sebelum operasi. Saat berjalan, pengendali cukup mengalikan matriks dan menjalankan PI. RTO konvensional menunggu proses mencapai steady state sebelum modelnya disesuaikan. Feedback RTO tidak perlu menunggu, tetapi memerlukan estimasi gradien selama operasi.
Selisih skornya tipis, jadi kesimpulan ini berlaku untuk kriteria dan bobot di slide ini. Kelemahan SOC juga jelas: matriksnya berlaku di sekitar titik rancangannya. Arsitektur perangkatnya kami pilih terpisah, di B300.

## Slide 6
B100, Subbab 2.1.3–2.1.5 dan 2.2
Lampiran:
B bobot
C asal konsep
P dasar bentuk
S komposisi
T rasio FF
AG alat HIL lain
Dari B100 ke B200: mengapa alat uji
Sebab 1: kondisi berubah Operasi pendingin MFC menjauh dari optimum saat kondisi berubah. B100 memilih SOC dari tiga metode (skor AHP 0,403).
Sebab 2: pengendali tak sempurna B100 mencatat data sensor dapat bising, bias, atau terlambat (Tabel 8), dan belum ada uji pada perangkat kendali fisik (P5).
B200 dan B300: alat uji B200 menetapkan spesifikasi alat uji, dan B300 merancangnya. Alat ini dirancang untuk mengukur pengaruh sebab 2 pada kinerja SOC.
|  | B100 | B200 dan B300 |
|---|---|---|
| Pertanyaan | Bagaimana operasi tetap dekat optimum saat kondisi berubah? | Seberapa besar pengaruh pengendali yang tidak sempurna pada kinerja SOC? |
| Produk | Prototipe pengatur setpoint dengan SOC, diuji secara hardware-in-the-loop (HIL) | Alat uji HIL: kilang dimodelkan, pengendalinya perangkat fisik |
| Peran SOC | Metode kendali yang dipilih | Sistem kendali yang diuji |
| Komposisi | Diatur lewat kendali rasio make-up | Perintah rasio FF-1/2/3 ke model kilang (Lampiran T) |
| Pengguna | Insinyur kendali proses dan operator panel | Peneliti kendali dan perancang struktur kendali |
| Ukuran utama | Economic loss kecil dan semua batas proses terpenuhi | Sinyal akurat, perintah tepat waktu, dan uji dapat diulang |
Dasar yang sama: kebutuhan N1–N5, susunan HIL, Jetson Orin Nano untuk model kilang, dan ESP32 untuk pengendali. Syarat bentuk alat ada di Lampiran P, dan contoh alat uji serupa ada di Lampiran AG.
Sumber: dokumen B100 Tabel 2, 3, 7, 8, Subbab 2.1.5, 2.2.1, 2.2.4; [45]
6
**Catatan pembicara:** 0,7 menit
Slide ini menghubungkan B100 dengan B200. Untuk sebab pertama, kondisi yang berubah, B100 memilih SOC. Untuk sebab kedua, pengendali yang tidak sempurna, B100 mencatat bahwa datanya bisa bising atau terlambat, dan belum ada uji pada perangkat kendali fisik. Karena itu, B200 dan B300 merancang alat ujinya.
Jadi, di B100, SOC adalah metode yang dipilih. Di B200 dan B300, SOC adalah sistem yang diuji. Komposisi refrigeran tetap ikut, lewat perintah kendali rasio FF-1 sampai FF-3.

## Slide 7
Pemisahan riset dan prototipe
Lampiran:
A angka model
C1 spesifikasi
I kilang nyata
K ICD
T rasio FF
AC pemeriksaan model
AD data kilang
Riset dan produk TA
Riset (simulasi tim, bersama pembimbing industri) Model proses kilang: persamaan keadaan Peng-Robinson, CasADi + IPOPT 12 tahap per peralatan SOC: 17 pengukuran digabung dengan matriks H (slide 8) Kendali rasio make-up FF-1/2/3 (Lampiran T)
Produk TA: alat uji sistem kendali Board kilang: model dinamik Δt tetap, diturunkan dari model proses Rantai sinyal fisik dan panel gangguan Board pengendali: sistem kendali (PI, c = Hy, mode) Dirancang, dibangun, diuji di B400–B500 Spesifikasi S01–S45
file konfigurasi ≤ 4 kB H, cs, daerah, batas, PI, rasio
parameter model dinamik dan titik acuan uji
log CV/MV dan indeks kinerja untuk menilai struktur
Skenario penggunaan (normal)
1) pasang alat ≤ 15 menit (S28); 2) muat konfigurasi struktur kendali ≤ 5 menit (S22); 3) pilih skenario gangguan proses; 4) jalankan uji, beri gangguan sinyal, pantau status; 5) unduh log dan indeks kinerja. Kondisi khusus: data tidak valid → mode BACKUP ≤ 300 ms (S06); kabel putus disimulasikan → kejadiannya tercatat di log; permintaan gas 110% → pengendali menurunkan laju gas (S42). Pembagian bidang: proses kimia dan model kilang (Yoga); kendali, elektronika, embedded software (Bennaya).
Sumber: [19]; pemeriksaan model proses ada di Lampiran AC
7
**Catatan pembicara:** 0,8 menit
Slide ini memisahkan riset dan produk kami. Kotak kiri adalah riset, yaitu model kilang dan struktur SOC. Yang masuk ke alat uji adalah versi dinamiknya yang lebih ringkas, dan file konfigurasi berisi setelan pengendali.
Kotak kanan adalah produk tugas akhir, yaitu dua board, rantai sinyal, panel gangguan, dan perangkat lunaknya. Inilah yang kami rancang, bangun, dan uji.
Cara pakainya begini. Peneliti memuat file konfigurasi, memilih skenario, menjalankan uji sambil memberi gangguan, lalu mengunduh rekaman dan indeks kinerjanya. Struktur kendali lain juga bisa dicoba tanpa merakit ulang, selama sinyalnya sama.

## Slide 8
Struktur self-optimizing control (SOC)
Lampiran:
U noise
V 17 pengukuran
W c = Hy
X pasangan
Y daerah
AA PI
AF instrumen
Sistem kendali yang diuji
17 pengukuran (y) 3 suhu gas, 7 tekanan, 4 laju alir, 3 suhu kompresor
Gabungan c = Hy 4 variabel terkendali, dihitung tiap 1 s
Pengendali PI menjaga c dan 5 suhu tetap di setpoint
12 perintah ke kompresor, valve, dan setpoint tekanan
Tugas dua belas perintah
Kerugian rata-rata terhadap jumlah pengukuran
| Tugas | Jumlah | Cara |
|---|---|---|
| Menjaga suhu LNG dan empat superheat (selisih suhu uap di atas titik jenuhnya) | 5 | loop PI tiap 100 ms, disetel dengan aturan SIMC (Lampiran AA) |
| Menahan batas yang selalu aktif: daya motor LR, tekanan kondensor PR, tekanan keluar SR | 3 | dijaga di nilai batasnya |
| Mendekatkan operasi ke optimum | 4 | c dijaga konstan tiap 1 s (Lampiran X) |
Mengapa 17 pengukuran Himpunan kecil terbaik berubah bila besar noise berubah, sedangkan noise di kilang tidak diketahui. Karena itu, semua 17 dipakai dan matriks H yang memberi bobot (Lampiran V).
6 pengukuran: 4,36 USD/jam. 17 pengukuran: 2,16 USD/jam, dengan noise studi LNG (Lampiran U). Dengan noise transmitter industri: 0,18 USD/jam.
Sumber: [1], [4] hlm. 142; hasil simulasi pada titik nominal. PR, LR, SR = siklus precooling, liquefaction, subcooling
8
**Catatan pembicara:** 1,3 menit
Inilah sistem kendali yang diuji. Ada 17 pengukuran: tiga suhu gas, tujuh tekanan, empat laju alir, dan tiga suhu kompresor. Matriks H menggabungkan semuanya menjadi empat variabel c.
Pengendali punya dua belas perintah. Lima perintah dipakai loop PI untuk menjaga suhu LNG dan empat superheat. Tiga perintah menahan batas yang selalu aktif, misalnya daya motor. Empat sisanya dipakai untuk mendekatkan operasi ke titik termurah. Lima, tiga, dan empat, jumlahnya dua belas.
Mengapa 17 pengukuran? Grafik di kanan menunjukkan kerugian untuk himpunan terbaik di tiap jumlah pengukuran. Enam pengukuran sudah memberi sebagian besar manfaatnya. Namun, enam pengukuran yang terbaik berubah kalau besar noise-nya berubah, dan noise di kilang tidak kami ketahui. Jadi, kami memakai semuanya dan membiarkan matriks H mengatur bobotnya. Angka 17 bukan jumlah minimum.
Pasangan antara c dan kompresornya sudah dihitung pada satu titik operasi, dan akan diverifikasi di B400.

## Slide 9
B200, Subbab 1.1, 1.2, dan 2
Lampiran:
B bobot kebutuhan
D tradeoff
Kebutuhan, tujuan, dan sasaran awal
Kebutuhan Sebelum suatu struktur kendali diajukan ke DCS, struktur itu perlu dicoba di perangkat kendali fisik dengan sinyal analog sungguhan dan gangguan sinyal yang besarnya bisa diatur.
Tujuan Proyek ini merancang dan membangun alat uji HIL beserta prosedur ujinya. Alat ini mengukur kinerja sistem kendali saat diberi gangguan sinyal dan gangguan proses: steady-state error, overshoot, settling time, dan pelanggaran batas proses.
| Sasaran awal | Ukuran |
|---|---|
| Spesifikasi wajib lulus | 19, diuji pada B500 (slide 11) |
| Spesifikasi kinerja | 26, diuji dan dilaporkan |
| Anggaran tunai | Rp1.247.500 dari batas Rp1,5 juta (slide 18) |
| Waktu | dua anggota, 16 minggu (EL4091) |
| Spesifikasi (sifat alat) | Bukan spesifikasi (hasil ukur alat) |
|---|---|
| Satu besaran, dua angka: kolom TA diuji pada B500; kolom Ideal = sasaran bila waktu dan dana tidak dibatasi | Kerugian ekonomi suatu struktur kendali (sasaran pertama B100); perkiraan besarnya di slide 23 |
Sumber: [47], [49]
9
**Catatan pembicara:** 0,9 menit
Tujuan proyek ini adalah merancang dan membangun alat uji beserta prosedurnya. Alat ini mengukur empat hal pada sistem kendali, yaitu steady-state error, overshoot, settling time, dan pelanggaran batas proses. Pengukuran berlangsung saat prosesnya berubah atau sinyalnya diganggu. Besar bias dan noise bisa diatur.
Tiap spesifikasi punya dua angka. Kolom TA adalah angka yang diuji di B500. Kolom Ideal adalah sasaran bila waktu dan dana tidak dibatasi. Kami memisahkannya supaya batas ujinya realistis untuk prototipe, dan arah pengembangannya tetap terlihat.
Kerugian ekonomi tidak kami jadikan spesifikasi, karena angka itu ditentukan struktur kendali dan kilangnya, bukan alat yang kami bangun.

## Slide 10
B200, Subbab 2.1
Lampiran:
C1 register S01–S45
C2
C3
C4
C5
C6
E 1/3 alasan spesifikasi
E 2/3
E 3/3
Spesifikasi wajib lulus
Syarat gugur B100 (Kano N2, N3) (5) Bila salah satu spesifikasi berikut gagal, perintah kendali tidak tepat waktu atau batas proses dilanggar.
Keabsahan hasil uji (8) Kelompok ini menentukan apakah angka yang dikeluarkan alat dapat dipercaya, yaitu sinyal tidak salah, gangguan sesuai setelan, dan uji dapat diulang.
Batasan B100 dan keselamatan (6) Kelompok ini menjaga batasan yang disepakati di B100, yaitu tegangan rendah dan alat yang muat di satu meja lab, serta perilaku aman saat data hilang.
| ID | Besaran | TA |
|---|---|---|
| S01 | Waktu hitung model terhadap Δt | ≤ 10% |
| S02 | Periode scan PI | 100 ms |
| S05 | Latensi frame → perintah | ≤ 100 ms |
| S39 | Periode hitung model Δt | ≤ 50 ms |
| S41 | Sampel yang melanggar batas proses | 0 |
| ID | Besaran | TA |
|---|---|---|
| S07 | Error saluran ukur | ≤ 1% rentang |
| S08 | Resolusi saluran ukur | ≤ 0,05% rentang |
| S13 | Error saluran perintah | ≤ 1% rentang |
| S12 | Frame hilang atau rusak | ≤ 0,1% |
| S19 | Jenis gangguan sinyal | ≥ 4 |
| S20 | Akurasi bias | ±1% rentang |
| S25 | Isian wajib rekaman | 5 dari 5 |
| S26 | Keterulangan CV | ≤ 1% rentang |
| ID | Besaran | TA |
|---|---|---|
| S06 | Masuk BACKUP saat data tidak valid | ≤ 300 ms |
| S30 | Daya total | ≤ 30 W |
| S31 | Ukuran luar | ≤ 350 × 250 × 120 mm |
| S32 | Massa | ≤ 2,5 kg |
| S33 | Jumlah masukan DC | ≤ 2 |
| S34 | Tegangan tertinggi | ≤ 20 V DC |
19 dari 45 spesifikasi wajib lulus. 26 lainnya adalah spesifikasi kinerja: semuanya tetap diuji dan dilaporkan. Hasil yang gagal dicatat sebagai temuan tentang alat, struktur kendali, atau model.
Contohnya, S14–S18 (overshoot, settling time, perpindahan daerah operasi) mengukur sistem kendali yang diuji, bukan alatnya. S37–S38 (akurasi model) juga tidak menentukan, karena efek perangkat diukur sebagai selisih dua uji pada model yang sama.
Sumber: dokumen B100 Tabel 4 (Kano) dan batasannya; register lengkap di C1–C6; alasan tiap baris di Lampiran E
10
**Catatan pembicara:** 2,1 menit
B200 menetapkan 45 spesifikasi, dan 19 di antaranya wajib lulus. Sembilan belas itu terbagi dalam tiga kelompok.
Kelompok pertama adalah syarat gugur B100. Isinya lima spesifikasi tentang waktu dan batas proses. Misalnya, periode scan PI 100 milidetik, dan perintah harus keluar paling lambat 100 milidetik setelah data diterima. Selama uji tanpa gangguan sinyal, jumlah pelanggaran batas proses harus nol.
Kelompok kedua adalah keabsahan hasil uji. Isinya delapan spesifikasi yang menentukan apakah angka dari alat ini bisa dipercaya. Yang utama, error saluran ukur paling besar 1 persen dari rentang, resolusinya 0,05 persen, dan frame yang hilang paling banyak 0,1 persen. Alat juga harus bisa menyuntikkan minimal empat jenis gangguan, dan selisih tiap percobaan terhadap rata-ratanya paling besar 1 persen dari rentang. Kalau kelompok ini gagal, kami tidak tahu mana sifat pengendali dan mana kesalahan alat ukurnya.
Kelompok ketiga adalah batasan B100 dan keselamatan. Isinya enam spesifikasi. Dayanya paling besar 30 watt, massanya paling besar 2,5 kilogram, dan tegangan di dalamnya paling tinggi 20 volt. Saat data tidak valid, alat harus masuk mode BACKUP, yaitu menahan perintah terakhir, dalam 300 milidetik.
Sisanya, 26 spesifikasi, tetap kami uji dan laporkan. Isinya kinerja kendali, kemudahan pakai, dan ketahanan alat. Contohnya overshoot. Overshoot adalah sifat struktur kendali yang sedang diuji. Kalau overshoot-nya besar dan alat ini mencatatnya dengan tepat, alat ukurnya bekerja, dan yang perlu diperbaiki adalah struktur kendalinya.

## Slide 11
B200, Subbab 2.3
Lampiran:
C14 rencana uji
F 1/3 prosedur uji
F 2/3
F 3/3
Rencana verifikasi spesifikasi
Kebutuhan N1–N5
Validasi pengguna
Spesifikasi S01–S45
Uji sistem (T-S01…T-S45)
Arsitektur M1–M6
Uji integrasi AI, AO, D1–D4
Desain rinci M2.x–M6.x
Uji unit, dengan stub
Kriteria lulus ditetapkan sebelum uji dijalankan.
| Kelompok | Instrumen (ketidakpastian) | Jumlah percobaan | Lulus jika (TA) |
|---|---|---|---|
| A waktu, G model kilang | logic analyzer 24 MHz (≈ 0,04 µs); log 10 Hz + skrip | 1 jam; 10 titik; 8 loop | persentil 99 atau semua titik ≤ batas |
| B saluran, D injeksi | multimeter 4½ digit (±0,05% + 2 digit) | 11 titik × 6 saluran; 5 bias | semua titik ≤ batas |
| C kinerja kendali, H dan I di model | log CV/MV + skrip analisis | 5 loop × 3; 3 skenario × 30 menit | semua loop ≤ batas; S41 = 0 |
| E operasi, F fisik | stopwatch, meter daya DC, timbangan, termokopel | 1–30 kali | semua percobaan ≤ batas |
Sumber: [49], [40] Bab 8; tabel per baris di Lampiran F
11
**Catatan pembicara:** 1,5 menit
Setiap spesifikasi punya satu prosedur uji, dan syarat lulusnya ditetapkan sebelum uji dijalankan. Diagram V ini memasangkan setiap tahap perancangan di kiri dengan tahap pengujiannya di kanan. Desain rinci diuji per bagian, arsitektur diuji saat semua bagian digabung, spesifikasi diuji pada alat utuh, dan kebutuhan diperiksa bersama pengguna.
Dua contoh. Untuk waktu, kami akan memasang pin uji di board dan merekamnya dengan logic analyzer selama satu jam. Untuk error saluran, kami akan menguji 11 titik dari 0 sampai 100 persen rentang di setiap saluran, dengan multimeter sebagai acuan. Semua titik harus di dalam batas. Di uji ini yang dipakai adalah nilai terburuk, bukan rata-rata, karena satu titik yang meleset sudah bisa mengacaukan hasil uji.
Verifikasi menjawab apakah alat memenuhi spesifikasi. Validasi menjawab apakah alat berguna bagi penggunanya. Keduanya dijadwalkan di B500. Logic analyzer-nya dipinjam dari laboratorium, sehingga tidak membebani anggaran. Untuk kinerja kendali, setiap loop diuji tiga kali, sedangkan batas proses dipantau dalam tiga skenario yang masing-masing berjalan 30 menit.

## Slide 12
B300, Subbab 2.1
Lampiran:
I kilang nyata
K ICD
AD data kilang
Diagram level 0
Level 0
Alternatif
Level 1
Perilaku
WBS dan Gantt
Konfigurasi struktur kendali
Alat uji sistem kendali Menjalankan sistem kendali di perangkat keras sungguhan, terhubung ke model kilang yang berjalan di embedded board. Model berjalan real-time 1:1, dengan waktu hitung ≤ 10% dari Δt; scan 100 ms / 1 s; daya ≤ 30 W.
file ≤ 4 kB: H, cs, daerah, PI, rasio
Log CV/MV dan indeks kinerja
10 Hz; steady-state error, overshoot
Data model kilang
file parameter model dinamik
Error sinyal terukur
% rentang (≤ 1%), ms
Skenario gangguan proses
air laut 6–9 °C; gas 100–103%; N₂ ±0,002
Peristiwa batas, mode, daerah
waktu dan jenis
Perintah pengguna
tombol: mulai, berhenti, mode, pilih
Status
Injeksi gangguan manual
mode dan daerah, ≤ 1 s; layar, LED, ponsel
bias ±5%, noise, kabel putus, valve macet
Perkiraan kerugian J − J*
Daya
untuk diskusi, bukan spesifikasi
DC, ≤ 2 masukan, ≤ 30 W
Panas
Gangguan lingkungan
≤ 30 W ke ruang
suhu ruang 20–30 °C, EMI, ESD
Kotak = alat uji sebagai satu sistem; isi tiap panah ditulis di atasnya. Panah biru = sinyal atau data, abu-abu = energi atau keluaran tambahan.
Sumber: [49]; spesifikasi S01–S45
12
**Catatan pembicara:** 1,0 menit
Sekarang kita masuk ke B300. Di level 0, alat uji dilihat sebagai satu kotak: apa yang masuk dan apa yang keluar. Isinya belum dibahas.
Dari kiri, masukannya adalah konfigurasi struktur kendali, data model kilang, skenario seperti perubahan suhu air laut, perintah pengguna, dan gangguan yang disuntikkan dengan sengaja.
Di kanan, keluaran utamanya adalah rekaman dan indeks kinerja kendali, error sinyal yang terukur, serta catatan kejadian dan status alat. Perkiraan kerugian ekonomi hanya keluaran tambahan untuk bahan diskusi. Pembagian ini penting. Perubahan proses, seperti air laut yang lebih hangat, terjadi di dalam model. Gangguan sinyal, seperti kabel putus, terjadi di jalur sinyalnya, sedangkan kilangnya sendiri tidak berubah.

## Slide 13
B300, Subbab 2.2
Lampiran:
B bobot kebutuhan
C asal konsep
D tradeoff
Alternatif arsitektur dan pilihan akhir
| Alt. | Arsitektur | G1 | G2 | G3 | K1 | K2 | K3 | K4 | K5 | K6 | Skor |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A1 | Simulasi di satu komputer (software-in-the-loop) | ✗ | ✓ | ✗ | – | – | – | – | – | – | gugur G1/G3 |
| A2 | Satu board menjalankan kilang dan pengendali | ✓ | ✓ | ✓ | 1 | 3 | 4 | 4 | 5 | 3 | 3,24 |
| A3 | Dua board, link analog fisik + digital | ✓ | ✓ | ✓ | 5 | 4 | 4 | 4 | 4 | 4 | 4,20 |
| A4 | PLC industri sebagai pengendali + board kilang | ✓ | ✗ | ✓ | – | – | – | – | – | – | gugur G2 |
| A5 | Dua board, link digital saja | ✓ | ✓ | ✓ | 2 | 4 | 4 | 4 | 4 | 4 | 3,60 |
|  | Bobot (AHP kebutuhan B100 × baris spesifikasi) |  |  |  | 0,20 | 0,16 | 0,28 | 0,09 | 0,13 | 0,14 | 1,00 |
Metode: matriks keputusan berbobot. Syarat gugur (G) diperiksa lebih dulu; alternatif yang gugur tidak diberi skor. G1 bukan perangkat lunak murni di PC; G2 anggaran tunai ≤ Rp1,5 juta; G3 berjalan tanpa laptop. K1 efek sinyal fisik; K2 ketepatan waktu; K3 akurasi model; K4 operasi mandiri; K5 aspek fisik; K6 kinerja kendali. Skala: 5 = memenuhi kolom Ideal; 4 = memenuhi TA dengan cadangan; 3 = memenuhi TA; 2 = hampir memenuhi TA; 1 = tidak memenuhi.
Terpilih A3. A3 mendapat skor tertinggi (4,20), di atas A5 dengan link digital saja (3,60) dan A2 dengan satu board (3,24). A1 gugur di G1 dan G3. A4 (PLC industri) gugur di G2 walaupun paling realistis. Pada analisis sensitivitas, A3 tetap teratas walaupun tiap bobot diubah ±20%. Bila bobot K1 dipotong setengah, A3 mendapat 4,11 dan A5 3,78; tanpa K1, keduanya 4,00. Jadi, keunggulan A3 atas A5 seluruhnya datang dari efek sinyal analog fisik, dan efek itulah yang ingin diukur alat ini.
Sumber: [45] subbab 3.3.6, [48], [40] Bab 7; bobot dari dokumen B100; rincian di Lampiran B, Lampiran C, dan Lampiran D
13
**Catatan pembicara:** 1,3 menit
Kami membandingkan lima arsitektur. Syarat gugur diperiksa lebih dulu. Simulasi di satu komputer gugur karena tidak memakai perangkat keras dan perlu laptop. PLC adalah pengendali yang lazim di industri, jadi paling mirip lapangan, tetapi melewati anggaran.
Tiga yang tersisa dinilai dengan enam kriteria. Bobotnya diturunkan dari kebutuhan B100 dan ditetapkan sebelum penilaian. Bobot terbesar ada pada akurasi model dan skenario, yaitu 0,28, lalu pada efek sinyal fisik, yaitu 0,20. Arsitektur A3, yaitu dua board dengan sinyal analog dan digital, mendapat 4,20. A5 yang hanya digital mendapat 3,60, dan A2 dengan satu board 3,24.
Lalu kami periksa apakah hasilnya bergantung pada bobot. Kalau setiap bobot dinaikkan atau diturunkan 20 persen, A3 tetap teratas. Kalau bobot efek sinyal fisik dihapus, A3 dan A5 seri di 4,00. Jadi, keunggulan A3 memang datang dari sinyal analognya, dan pengaruh itulah yang ingin kami ukur.

## Slide 14
B300, Subbab 2.3
Lampiran:
C7 DFD M3
C8 M2, M4–M6
K ICD
Q fungsi modul
C10 sinyal
H 1/2 blok M4/M5
Diagram level 1
Level 0
Alternatif
Level 1
Perilaku
WBS dan Gantt
Konfigurasi struktur kendali
Alat uji sistem kendali (enclosure M1)
file ≤ 4 kB: H, cs, daerah, PI, rasio
M2 Board model kilang model dinamik, Δt 50 ms loop tekanan pc1–pc3 skenario, noise, valve macet indeks kinerja
M3 Board pengendali validasi, kalibrasi c = Hy (1 s), PI 5 loop pembatas, mode rasio FF-1/2/3, log
Log CV/MV dan indeks kinerja
link digital UART: D1 ukur, D2 perintah, D3 konfigurasi, D4 log
10 Hz; steady-state error, overshoot
Data model kilang
file parameter model dinamik
M4 Rantai sinyal AI1–4: DAC → buffer → kabel twisted pair 1 m → filter RC → ADC AO1–2: arah sebaliknya
Error sinyal terukur
% rentang (≤ 1%), ms
Skenario gangguan proses
air laut 6–9 °C; gas 100–103%; N₂ ±0,002
Peristiwa batas, mode, daerah
waktu dan jenis
Perintah pengguna
tombol: mulai, berhenti, mode, pilih
Status
Injeksi gangguan manual
mode dan daerah, ≤ 1 s; layar, LED, ponsel
bias ±5%, noise, kabel putus, valve macet
M5 Panel gangguan bias, kabel putus, noise, valve macet
Perkiraan kerugian J − J*
Daya
untuk diskusi, bukan spesifikasi
DC, ≤ 2 masukan, ≤ 30 W
M6 Daya 19 V → M2; 5 V → M3
Panas
Gangguan lingkungan
≤ 30 W ke ruang
suhu ruang 20–30 °C, EMI, ESD
Batas sistemnya sama dengan level 0; kotak alat uji hanya dibuka menjadi modul M1–M6.
Sumber: [30], [31], [39] Bab 6; fungsi tiap modul di Lampiran Q
14
**Catatan pembicara:** 1,4 menit
Level 1 membuka kotak tadi. Panah di luarnya sama persis dengan level 0.
Di kiri ada board kilang. Setiap 50 milidetik, board ini menghitung keadaan kilang yang baru. Di kanan ada board pengendali. Board ini menghitung SOC setiap 1 detik dan menjalankan lima loop PI setiap 100 milidetik.
Di antara keduanya ada rantai sinyal, yaitu bagian yang berwarna merah. Nilai dari board pengirim diubah menjadi tegangan, melewati kabel 1 meter dan filter, lalu dibaca lagi sebagai angka di board penerima. Filternya meredam sinyal yang lebih cepat dari sekitar 16 hertz. Di jalur inilah noise dan error fisik muncul.
Ada empat pengukuran dan dua perintah yang lewat jalur analog. Sinyal lainnya lewat UART. Panel gangguan di bawah punya empat jenis gangguan utama. Bias dan kabel putus terjadi pada tegangannya. Noise dan valve macet ditambahkan lewat program. Posisi setiap sakelar ikut tercatat, sehingga di rekaman terlihat kapan gangguan mulai dan bagaimana pengendali menanggapinya.

## Slide 15
B300, Subbab 3.2
Lampiran:
C9 siklus kendali
G DFMEA
State diagram pengelola mode (M3.5)
konfigurasi valid, kalibrasi lulus
tombol, data valid
INIT
MANUAL
AUTO
nyala
tombol (bumpless)
data tidak valid (umur > 200 ms, CRC, rentang): ≤ 300 ms
semua mode: hash, watchdog, suhu
data valid ≥ 2 s + konfirmasi → MANUAL
reset
FAULT
BACKUP
> 10 s di BACKUP
Setelah dinyalakan, alat berada di INIT dan masuk MANUAL bila konfigurasi valid (kode hash cocok) dan kalibrasi lulus. Dari MANUAL, tombol mode memindahkan alat ke AUTO bila data valid. Perpindahan AUTO ke MANUAL berlangsung tanpa lonjakan, karena PI mengikuti keluaran manual (tracking). Bila data tidak valid (umur > 200 ms, CRC salah, atau di luar rentang), alat pindah dari AUTO ke BACKUP, yang menahan perintah valid terakhir paling lama 10 s, lalu ke FAULT. Hash yang berubah, kalibrasi gagal, watchdog, tenggat hitungan model terlewat tiga kali berturut-turut, atau suhu board berlebih membawa mode apa pun ke FAULT, dan FAULT hanya dapat ditinggalkan lewat reset.
Sumber: [11], [40] Bab 14; dokumen B100 Tabel 8; S06, S18
15
**Catatan pembicara:** 0,9 menit
Alat ini punya lima mode. Setelah menyala, alat berada di INIT untuk memeriksa konfigurasi dan kalibrasi, lalu masuk MANUAL. Pengguna memindahkannya ke AUTO dengan tombol. Perpindahannya dirancang tanpa lonjakan perintah, karena selama MANUAL, PI ikut menyamakan nilainya dengan perintah pengguna.
Kalau data tidak valid, misalnya umurnya lebih dari 200 milidetik, alat masuk BACKUP dan menahan perintah valid terakhir. Ini dibatasi 10 detik. Setelah itu alat masuk FAULT, karena kilangnya terus berubah sedangkan perintahnya tidak. Kalau data kembali normal selama 2 detik dan pengguna mengonfirmasi, alat kembali ke MANUAL, tidak langsung ke AUTO. FAULT hanya bisa ditinggalkan lewat reset.

## Slide 16
B300, Subbab 3.2 dan Lampiran A
Lampiran:
B bobot
C asal konsep
C10 daftar sinyal
H 1/2 blok M4/M5
H 2/2 enclosure
O tempat beli
Pemilihan board dan konverter
| Board kilang | S01 | B0 | B1 | B2 | B3 | B4 | B5 | B6 | Skor |
|---|---|---|---|---|---|---|---|---|---|
| Jetson Orin Nano Super Dev Kit | bersyarat: diukur di PoC | 5 | 5 | 2 | 3 | 5 | 4 | 3 | 4,38 |
| Raspberry Pi 3 Model B | diukur di PoC | 2 | 3 | 3 | 4 | 5 | 4 | 4 | 3,24 |
| ESP32 kedua | gugur: memori tidak cukup | – | – | – | – | – | – | – | gugur |
| Bobot |  | 0,24 | 0,29 | 0,06 | 0,04 | 0,08 | 0,23 | 0,06 | 1,00 |
Konverter terhadap S07 dan S08 (TA)
| Pilihan | Datasheet | Hasil |
|---|---|---|
| ADC internal ESP32, 12 bit | ±60 mV pada 150–2.450 mV setelah kalibrasi (≈ 2,6%) [32] | gagal S07 |
| ADC luar 12 bit (ADS1015) | resolusi 2 mV pada ±4,096 V = 0,067% rentang | gagal S08 |
| ADC luar 16 bit, 4 masukan (ADS1115) | gain error 0,15% maks., INL 1 LSB, 0,125 mV/kode [30] | lulus (hitungan) |
| DAC internal ESP32, 8 bit | resolusi 13 mV = 0,43% rentang [32] | gagal S08 |
| DAC PWM + filter RC | ripple kecil berarti tunda filter besar; perlu filter orde 2 | belum memenuhi |
| DAC luar 12 bit, 4 keluaran (MCP4728) | tidak dijual di toko Indonesia; harus impor | gugur (harus impor) |
| DAC luar 12 bit, 1 keluaran per modul (MCP4725) | ±2% maks. sebelum kalibrasi 11 titik; 0,81 mV/kode; referensi = VDD 3,3 V [31] | lulus (hitungan) |
| Board pengendali | B1 | B2 | B3 | B4 | B5 | B6 | Skor |
|---|---|---|---|---|---|---|---|
| ESP32-DevKitC V4 WROOM-32D | 5 | 5 | 5 | 3 | 4 | 5 | 4,49 |
| Raspberry Pi 3 Model B | 2 | 3 | 4 | 5 | 4 | 4 | 3,26 |
| Jetson Orin Nano | 2 | 2 | 3 | 5 | 4 | 3 | 3,05 |
| Bobot | 0,38 | 0,08 | 0,05 | 0,10 | 0,31 | 0,08 | 1,00 |
Terpilih: Jetson Orin Nano Super sebagai board kilang, bersyarat sampai S01 diukur di PoC; Raspberry Pi 3B dipakai hanya bila lulus S01. ESP32-DevKitC V4 sebagai board pengendali karena scan FreeRTOS yang deterministik. ADC 16 bit ADS1115 di sisi penerima dan DAC 12 bit MCP4725 (satu modul per sinyal) di sisi pengirim. MCP4728 gugur karena hanya bisa dibeli lewat impor.
Untuk board kilang, S01 (waktu hitung model ≤ 10% Δt) adalah syarat gugur. Bobot kriteria board diturunkan dengan cara yang sama dari baris spesifikasi. B0 akurasi model dinamik penuh; B1 periode Δt/scan; B2 daya; B3 waktu nyala; B4 file konfigurasi, rekaman, ponsel; B5 jumlah pin masukan/keluaran (I/O); B6 ukuran.
Sumber: [30]–[33], [34]; konsep dan perbandingan di Lampiran C
16
**Catatan pembicara:** 0,8 menit
Untuk board kilang kami memilih Jetson Orin Nano Super dengan skor 4,38. Pilihan ini baru final setelah waktu hitung modelnya diukur. Untuk pengendali, ESP32 mendapat 4,49 karena FreeRTOS dirancang untuk menjaga jadwal. Seberapa teratur jadwalnya akan kami ukur.
Konverter bawaannya tidak kami pakai. Error ADC-nya sekitar 2,6 persen, padahal batas kami 1 persen. Karena itu kami memakai ADC luar 16 bit, ADS1115, dan DAC luar 12 bit, MCP4725. Menurut perhitungan, rantai sinyal dengan keduanya diperkirakan memenuhi spesifikasi setelah kalibrasi 11 titik.

## Slide 17
B300, Subbab 3.2 dan Lampiran B
Lampiran:
C9 siklus kendali
C11 daya, termal
G DFMEA
H termal
AA PI
AH arti error
Verifikasi desain: anggaran error dan latensi
| Sumber error (saluran ukur, rentang 3,0 V) | Dasar | mV |
|---|---|---|
| Sisa INL/DNL DAC setelah kalibrasi 11 titik | DNL ±0,75 LSB × 0,81 mV [31] | 0,60 |
| Kuantisasi DAC | ±0,5 LSB × 0,81 mV [31] | 0,40 |
| Drift gain DAC, ±10 K | 3 ppm/K × 10 K × 3 V [31] | 0,09 |
| Drift VDD 3,3 V sebagai referensi DAC, ±10 K, setelah kalibrasi | 50 ppm/K × 10 K × 3 V; nilai rancangan, diukur di PoC | 1,50 |
| Offset dan drift buffer op-amp setelah kalibrasi | nilai rancangan sisa offset, diukur di PoC | 0,10 |
| Pembebanan filter RC oleh ADC (1 kΩ / 6 MΩ), sisa setelah kalibrasi | 0,017% sebelum kalibrasi [30] | 0,05 |
| Drop tegangan ground (star ground, ≤ 3 mA × 84 mΩ) | [39] Bab 6 | 0,25 |
| INL dan noise ADC (rerata 6 sampel) | INL 1 LSB [30] + noise 1 LSB (nilai rancangan); 0,125 mV/LSB | 0,25 |
| Ketidakpastian multimeter 4½ digit pada 3 V | ±(0,05% + 2 digit), kelas alat 4½ digit | 1,70 |
| Jumlah error rancangan (desain / dengan multimeter) | 0,11% / 0,16% rentang | 3,24 / 4,94 |
| Latensi S05 (kirim frame → perintah) | ms |
|---|---|
| Frame D1 di kabel (120 B, 460,8 kbaud) | 2,6 |
| Periksa CRC, nomor urut, umur | 0,5 |
| c = Hy, PI, pembatas (5 loop) | 5,0 |
| Frame D2 di kabel (68 B) | 1,5 |
| Tulis DAC lewat I2C 400 kHz | 0,5 |
| Cadangan jitter task | 1,0 |
| Jumlah sejak frame dikirim (TA ≤ 100 ms) | 11,1 |
Scan board pengendali dipicu oleh frame D1 yang tiba setiap 100 ms, sehingga data tidak perlu menunggu satu siklus scan penuh. Umur frame diperiksa setiap 10 ms, sehingga dua frame yang hilang membawa pengendali ke BACKUP dalam ≤ 220 ms (S06 ≤ 300 ms). Kabel analog putus terbaca lebih lambat, sekitar 1,8 s pada nilai awal, sehingga pull-up dan C disetel di PoC (Lampiran H). Tunda jalur ukur total sekitar 10 + 48 + 25 + 50 ≈ 133 ms, atau 47% θ terkecil; PI disetel dengan θeff = θ + 0,13 s. Daya maksimum 26,0 W (S30 ≤ 30 W). Dengan konveksi alami saja, suhu di dalam enclosure naik ≈ 18 K, di atas S36 TA 15 K, sehingga aliran udara kipas board kilang diperlukan.
Batas S07 TA 1% rentang = 30 mV; desain 3,24 mV (0,11% rentang), cadangan ≈ 9× (≈ 6× bila ketidakpastian multimeter ikut dihitung). S07 Ideal 0,1% = 3 mV belum tercapai: drift VDD sebagai referensi DAC paling besar, sehingga kolom Ideal memerlukan referensi tegangan terpisah dan multimeter 6½ digit. Gain error MCP4725 (±2% maks.) melewati S07 sebelum kalibrasi, sehingga kalibrasi 11 titik wajib dijalankan tiap alat dinyalakan.
Sumber: [30], [31], [39], [40] Bab 8; perhitungan rancangan; arti error dalam kelvin di Lampiran AH
17
**Catatan pembicara:** 1,3 menit
Sebelum membeli komponen, kami menghitung dulu apakah desainnya memenuhi spesifikasi. Perkiraan error rancangannya adalah 3,24 milivolt, atau 0,11 persen dari rentang. Batasnya 1 persen, sekitar sembilan kali lebih besar.
Penyumbang terbesarnya drift tegangan catu, karena DAC memakainya sebagai referensi. Untuk mencapai kolom Ideal, kami perlu referensi tegangan terpisah.
Untuk latensi, waktu dari pengiriman frame data sampai perintah keluar diperkirakan 11,1 milidetik, dari batas 100 milidetik. Bagian terlamanya adalah perhitungan SOC dan PI, sekitar 5 milidetik. Daya maksimumnya 26 watt.
Perhitungan ini juga mengubah desainnya. Dengan ventilasi saja, suhu di dalam naik sekitar 18 kelvin, melewati batas 15 kelvin. Karena itu, aliran udara kipas kami masukkan ke desain.
Semua angka ini hasil perhitungan dari datasheet dan nilai rancangan. Error salurannya diperiksa lewat satu kanal sebelum PCB dipesan. Latensi, daya, dan suhunya punya uji sendiri.

## Slide 18
B300, Lampiran D
Lampiran:
C13 ekonomi
J biaya
O tempat beli
Daftar komponen (BOM) dan biaya
| Item | Kategori | Jml | Harga satuan | Subtotal | Lead time | Sumber |
|---|---|---|---|---|---|---|
| Milik tim: ESP32-DevKitC V4 (pengendali), Jetson Orin Nano Super (kilang), adaptor 19 V 45 W | Elektronik, daya | 3 | Rp0 | Rp0 | ada | nilai ganti dicatat di slide 38 [33], [37], [34] |
| Modul ADC 16 bit 4 kanal ADS1115 | Elektronik | 2 | Rp25.000 | Rp50.000 | 2–3 hari | Tokopedia [T3] |
| Modul DAC 12 bit MCP4725 (4 kilang, 2 pengendali) | Elektronik | 6 | Rp21.000 | Rp126.000 | 2–3 hari | Tokopedia [T2] |
| OLED 0,96 inci I2C (SSD1306) | Elektronik | 2 | Rp35.000 | Rp70.000 | 2–3 hari | Tokopedia [T4] |
| Op-amp rail-to-rail MCP6002, R 1 kΩ, C 10 µF | Elektronik | 1 | Rp50.000 | Rp50.000 | 1 hari | Jaya Plaza (perkiraan) |
| PCB rantai sinyal + panel gangguan, 2 × 100 cm² | Elektronik | 2 | Rp120.000 | Rp240.000 | 2 minggu | Rp1.200/cm² [36] |
| Sakelar, sakelar putar bias, tombol, LED | Mekanik | 1 | Rp120.000 | Rp120.000 | 2–3 hari | Tokopedia [T9]; Jaya Plaza (perkiraan) |
| Sakelar daya, LED daya, polyfuse 5 V | Daya | 1 | Rp25.000 | Rp25.000 | 2–3 hari | Jaya Plaza (perkiraan) |
| Konektor berkunci beda jenis (19 V, 5 V, analog, UART), kabel twisted pair | Mekanik | 1 | Rp55.000 | Rp55.000 | 2–3 hari | Tokopedia [T5] [T6] |
| Enclosure ABS ±250 × 190 × 80 mm, panel depan, dudukan | Mekanik | 1 | Rp250.000 | Rp250.000 | 1 minggu | Jaya Plaza (perkiraan) |
| Adaptor 5 V 2 A untuk pengendali dan kabel USB | Daya | 1 | Rp60.000 | Rp60.000 | 2–3 hari | Tokopedia [T10] (perkiraan) |
| Kartu microSD 32 GB | Elektronik | 1 | Rp88.000 | Rp88.000 | 2–3 hari | Tokopedia [T7] |
| Logic analyzer 24 MHz 8 kanal (pinjam lab) | Alat uji | 1 | Rp0 | Rp0 | ada | pinjam lab [38]; Tokopedia [T8] |
| ESP32-DevKitC cadangan (dibeli bila board rusak) | Cadangan | 1 | Rp0 | Rp0 | 1 hari | Tokopedia Rp115.000 [T1] |
| Total anggaran tunai |  |  |  | Rp1.247.500 |  | sisa Rp252.500 dari Rp1.500.000 |
Anggaran tunai = subtotal Rp1.134.000 + dana kontingensi 10% Rp113.500 (komponen rusak, ongkos kirim). Harga Tokopedia dicek pada 19 Des. 2026; harga yang ditulis “perkiraan” dipastikan saat memesan. Bila harga ADC dan DAC naik dua kali, total menjadi Rp1.441.100, masih di bawah batas. Bila harga PCB naik dua kali, total Rp1.511.500; mitigasinya M4 dan M5 digabung dalam satu PCB. Biaya pengembangan termasuk tenaga kerja ada di B100: Rp37,41 juta.
Sumber: [36]–[38]; toko T1–T10 di Lampiran O; harga Jaya Plaza adalah perkiraan
18
**Catatan pembicara:** 0,8 menit
Anggaran tunainya Rp1.247.500 dari batas 1,5 juta rupiah, sudah termasuk dana kontingensi 10 persen. Jetson, ESP32, dan adaptornya milik tim, jadi tercatat nol rupiah di sini. Biaya kalau semuanya harus dibeli tetap kami hitung di lampiran.
Kami juga memeriksa kalau harga naik. Bila harga ADC dan DAC naik dua kali, totalnya masih di bawah batas. Bila harga PCB naik dua kali, totalnya sedikit melewati batas, dan rencananya kedua PCB digabung menjadi satu. Harga yang masih perkiraan ditulis sebagai perkiraan, dan dipastikan saat memesan.

## Slide 19
B300, Subbab 4 (Tabel 4)
Lampiran:
C14 rencana uji
H 1/2 blok M4/M5
H 2/2 enclosure
AB respons simulasi
Proof of Concept (PoC): rencana
| Proof of concept | Setup uji | Kriteria lulus | Kapan |
|---|---|---|---|
| Demonstrasi end-to-end: 1 loop tertutup (TLNG) | board kilang → DAC → kabel → ADC → board pengendali → perintah → board kilang | loop berjalan 10 menit; kabel dicabut → BACKUP lalu FAULT; log bisa diunduh | W1 |
| Model dinamik di board kilang (S01) | Δt 50 ms, pin uji TP1 + logic analyzer | waktu hitung ≤ 10% dari Δt pada beban penuh | L2–L4 |
| Rantai sinyal 1 kanal (S07, S08) | DAC → buffer → kabel 1 m → RC → ADC; multimeter, 11 titik | error ≤ 1% rentang setelah kalibrasi | L2–L3 |
| Link UART, frame D1 (S05, S12) | kabel twisted pair 1 m, log 1 jam | frame rusak ≤ 0,1%; D1 ≈ 2,6 ms | L4 |
| Waktu nyala board kilang (S23) | stopwatch, diulang 10 kali | ≤ 120 s | L2 |
Pilihan board kilang masih bersyarat sampai waktu hitungnya diukur pada PoC; Raspberry Pi 3B dipakai hanya bila lulus S01. PCB baru dipesan setelah PoC rantai sinyal lulus (3.1 bergantung pada 2.2). Bila PCB baru tiba lebih dari 3 minggu setelah dipesan, float jalur kritis habis; mitigasinya adalah rantai sinyal sementara di PCB berlubang (perfboard). L1–L4 = minggu libur semester; W1–W16 = minggu kuliah; float = kelonggaran waktu.
Sumber: [33], [38]; WBS 2.1–2.3; contoh respons di simulasi ada di Lampiran AB
19
**Catatan pembicara:** 1,1 menit
Slide ini memuat rencana Proof of Concept, atau PoC, di perangkat keras. Yang diuji lebih dulu adalah bagian paling berisiko, yaitu waktu hitung model di Jetson dan satu kanal rantai sinyal. PCB baru dipesan setelah kanal itu lulus. Setelah itu satu loop suhu LNG akan dijalankan utuh, dari model ke pengendali dan kembali lagi. Kabelnya akan dicabut untuk melihat apakah alat masuk BACKUP lalu FAULT.
Uji di slide ini berjalan setelah modulnya dibeli. Yang sudah siap hari ini adalah demo perangkat lunak, dan akan kami tunjukkan di sesi demo. Demo itu memeriksa logika kendalinya pada satu loop, termasuk perpindahan ke BACKUP dan FAULT. Error analog dan latensinya baru bisa diperiksa di perangkat fisik.

## Slide 20
B200, Lampiran E; B300, Lampiran F
Lampiran:
E 1/3 alasan spesifikasi
E 2/3
E 3/3
F 1/3 prosedur uji
F 2/3
F 3/3
Matriks ketertelusuran
| Masalah (P) → tujuan (O) → kebutuhan (N) → fungsi (F) di B100 | Spesifikasi (B200) | Elemen desain (B300) |
|---|---|---|
| P1 → O1 → N1 Kinerja ekonomi → F1 Penyesuaian operasi | S04, S11, S15, S37, S38, S40, S43, S44, S45 | M2.1 model dinamik; M2.3 skenario; M3 siklus 100 ms/1 s; M2 Δt 50 ms; M3.2–M3.5; M4 rantai sinyal; M3.1 kalibrasi |
| P2 → O2 → N2 Pemenuhan batas proses (gugur) → F2 Pembatasan operasi | S07, S08, S09, S14, S16, S17, S19, S20, S21, S41, S42 | M3.2 aturan daerah, M3.3 selektor; M3.2–M3.5; M2.1 model dinamik; M3.3 selektor kapasitas, M2.3 skenario; M4 rantai sinyal; M3.1 kalibrasi; M5 panel gangguan; M2.4 injeksi |
| P3 → O3 → N3 Perintah tepat waktu (gugur) → F3 Pembaruan perintah | S01, S02, S03, S05, S10, S12, S13, S39 | M2.1 model dinamik; M2 Δt 50 ms; M3 siklus 100 ms/1 s; M4 rantai sinyal; M3.1 kalibrasi |
| P4 → O4 → N4 Kemudahan penggunaan → F4 Status dan mode | S06, S18, S23, S24, S28 | M1 enclosure, kartu petunjuk; M2.5 file dan ponsel; M3.6 log; M3 layar dan LED; M3.1 validasi, M3.5 mode; M3.3 tracking PI |
| P5 → O5 → N5 Bukti kinerja → F5 Perekaman hasil | S22, S25, S26, S27, S29, S35, S36 | M2.5 file dan ponsel; M3.6 log; M2.6 indeks kinerja; M6 daya; M1 enclosure |
| Batasan B100 | S30, S31, S32, S33, S34 | M6 daya; M1 enclosure |
Setiap spesifikasi S01–S45 diverifikasi oleh uji T-S01…T-S45 di B500. Tidak ada kebutuhan tanpa spesifikasi, dan tidak ada spesifikasi tanpa asal.
Sumber: B200 Tabel E1; B300 Tabel F1; daftar S01–S45 di C1–C6
20
**Catatan pembicara:** 0,8 menit
Tabel ini menghubungkan ketiga dokumen. Cara membacanya dari kiri ke kanan, yaitu dari masalah dan kebutuhan di B100, ke spesifikasi di B200, lalu ke elemen desain di B300. Contohnya baris ketiga. Kebutuhannya, perintah tepat waktu. Di B200 kebutuhan ini menjadi beberapa spesifikasi, misalnya batas waktu hitung model, periode scan, dan batas latensi. Di B300, jawabannya adalah model dengan periode hitung 50 milidetik dan siklus kendali 100 milidetik.
Di B500, nomor ujinya sama dengan nomor spesifikasinya. Jadi, setiap kebutuhan punya spesifikasi, dan setiap spesifikasi punya rencana uji.

## Slide 21
B300, Subbab 4 (Gambar 6)
Lampiran:
C15 WBS
C16
J biaya
Rencana kerja (Gantt) sampai B500
L1
L2
L3
L4
W1
W2
W3
W4
W5
W6
W7
W8
W9
W10
W11
W12
W13
W14
W15
W16
1.1 Dokumen B200/B300 ditandatangani (B+Y)
1.2 Validasi masalah dengan pengguna (B)
1 mgg
3 mgg
2.1 Model kilang di board kilang, ukur S01 (Y)
3 mgg
2.2 Rantai sinyal 1 kanal di board uji, ukur S07 (B)
2 mgg
2.3 Link UART, frame D1, ukur S12 dan S05 (B)
1 mgg
3.1 Desain skema dan PCB M4/M5 (B)
2 mgg
3.2 Pesan dan kirim PCB (B)
2 mgg
3.3 Pengadaan modul BOM (Y)
3.4.1 Perangkat lunak M3: validasi, kalibrasi, c = Hy, PI (B)
1 mgg
3 mgg
3.4.2 Perangkat lunak M3: mode, BACKUP, rasio, log (B)
2 mgg
3.5 Perangkat lunak board kilang M2 (I/O, file, ponsel) (Y)
4 mgg
3.6 Enclosure, panel depan, ventilasi (Y)
2 mgg
3.7 Rakit PCB dan uji unit M4/M5 (B)
1 mgg
3.8 Integrasi dan kalibrasi (B+Y)
3.9 Dokumen B400 dan Monev B400 (W7) (B+Y)
1 mgg
1 mgg
4.1.1 Uji verifikasi A, B, G (waktu, saluran sinyal, model) (B+Y)
2 mgg +1
4.1.2 Uji verifikasi C–F, H, I (kendali, fisik, skenario) (B+Y)
2 mgg
4.2 Uji ketahanan 8 jam (Y)
1 mgg
4.3 Validasi prototipe dengan pengguna (B)
1 mgg
4.4 Dokumen B500 dan Monev B500 (W14) (B+Y)
1 mgg
5.1 Makalah, poster, video, slide EE Days (B+Y)
5.2 Finalisasi dan tanda tangan dokumen B (W16) (B+Y)
1 mgg
1 mgg
Natal
Tahun Baru
Idulfitri ≈ 9 Mar. [44]
B200–B300 20 Des.
Monev B400 W7
Monev B500 W14
B-series W16
Angka di batang = durasi (mgg = minggu; +1 = melewati libur Idulfitri). Merah = float ≤ 1 minggu, pada dua jalur: perangkat keras (2.2, 3.1, 3.2, 3.7) dan model kilang (2.1, 3.5), yang bertemu di 3.8. Biru muda = float. Abu-abu = libur.
Sumber: [45] subbab 7.2; [44]; jalur kritis dari WBS
21
**Catatan pembicara:** 0,9 menit
Jadwal ini dibuat per minggu sampai W16. Batang merah adalah pekerjaan yang kelonggarannya paling banyak satu minggu. Ada dua jalur. Jalur perangkat keras dimulai dari rantai sinyal satu kanal, lalu PCB dan perakitan. Jalur kedua adalah model dan perangkat lunak board kilang. Keduanya bertemu di integrasi, lalu dilanjutkan pengujian. Monev B400 ada di W7 dan Monev B500 di W14. Libur Idulfitri di sekitar W8 sudah kami perhitungkan, sehingga pengujian tahap pertama diberi tambahan satu minggu.
Pengadaan modul dijadwalkan di L2 dan uji satu kanal di L2 sampai L3. Jalur perangkat keras hanya punya kelonggaran satu minggu, sehingga keduanya kami kerjakan paling dulu.

## Slide 22
B300, Lampiran E
Lampiran:
C6 model kilang
C12 keselamatan
G DFMEA
AC pemeriksaan model
Risiko proyek dan batas produk
| Risiko | P | D | P×D | Pemicu | Mitigasi | PJ |
|---|---|---|---|---|---|---|
| Model dinamik terlambat atau belum stabil | 4 | 5 | 20 | pada akhir L3, waktu hitung model belum bisa diukur | model diuji dulu di laptop; Δt 100 ms diputuskan hari itu juga; lingkup model dikurangi | Y |
| Board kilang tidak memenuhi S01 | 3 | 5 | 15 | waktu hitung > 10% Δt di PoC (Jan. 2027) | profiling dan reduksi model; Δt 100 ms (= periode scan) bila S39 diubah; Pi 3B bila lulus | Y |
| PCB terlambat | 3 | 4 | 12 | belum diterima 2 minggu setelah pesan | pesan di awal W2; rantai sinyal sementara di PCB lubang (perfboard) | B |
| I/O I2C di board kilang menghabiskan anggaran S01 | 3 | 4 | 12 | waktu baca ADS1115 + tulis DAC > 2,5 ms per Δt (separuh anggaran S01) | I/O di thread terpisah; baca ADS1115 mode continuous; DAC dibagi ke 2 bus I2C | Y |
| Masukan lanjutan pengguna datang terlambat | 3 | 3 | 9 | belum diterima sampai W1 | pembimbing akademik sebagai pengguna pengganti; keterbatasannya dicatat | B |
| Panas di dalam enclosure | 2 | 4 | 8 | kenaikan > 15 K atau board kilang throttling | ventilasi bawah–atas; mode 15 W; kipas 5 V | Y |
| Error DAC melebihi anggaran | 2 | 3 | 6 | T-S07 awal > 0,5% setelah kalibrasi | kalibrasi 11 titik; DAC cadangan; turunkan rentang | B |
| Harga modul naik | 2 | 2 | 4 | anggaran tunai > Rp1,5 juta saat pesan | op-amp, sakelar, dan konektor dibeli di Jaya Plaza; ESP32 cadangan tetap tidak dibeli | Y |
Batas produk: target TRL 4, yaitu teknologi sudah diuji di lab; offline, tidak tersambung ke kilang dan tidak memakai data kilang; model dinamik mendekati model proses dengan error yang dibatasi S37–S38; tanpa sertifikasi. Alat selalu berlabel konsep dan tidak dipakai untuk keputusan operasi kilang. P = peluang, D = dampak, skala 1–5 menurut penilaian tim; PJ = penanggung jawab.
Sumber: [40] Bab 4, 14
22
**Catatan pembicara:** 1,0 menit
Risiko terbesar kami ada di model dinamik. Nilainya 20 dari 25, yaitu peluang 4 dikali dampak 5, menurut penilaian kami. Mitigasinya, model diuji di laptop dulu, dan lingkupnya dikurangi bila terlalu berat.
Berikutnya, dengan nilai 15, adalah board kilang yang ternyata tidak memenuhi batas waktu hitung. Kalau itu terjadi, modelnya kami ringkas. Ada juga risiko PCB datang terlambat. Untuk itu, kami menyiapkan rantai sinyal sementara di perfboard, yaitu PCB berlubang, sehingga penggabungan tetap bisa dimulai.
Batas produknya juga jelas. Alat ini tidak tersambung ke kilang, tidak bersertifikat, dan tidak dipakai untuk keputusan operasi. Sasarannya TRL 4, tingkat kesiapan teknologi yang sudah diuji di lab.

## Slide 23
B200, Lampiran C (bukan spesifikasi)
Lampiran:
A angka model
J biaya
T komposisi
AC pemeriksaan model
AE angka latar
AH arti error
Perkiraan dampak
0,65 USD/jam
281,4 USD/jam
417,2 USD/jam
kerugian terburuk SOC, hanya noise ukur
kerugian terburuk, back-off + error ukur acak, TLNG 0,4 K (1,54% J*)
kerugian terburuk yang sama pada TLNG 0,6 K (2,29% J*)
Cara membaca Ketiga angka dihitung saat kondisi kilang berubah (sebab 1). Kenaikan dari 0,65 ke 281,4 berasal dari sebab 2, yaitu error instrumen di kilang (0,4 K untuk TLNG) dan jarak aman yang dibutuhkannya. Pengaruh scan, waktu tunda, dan konverter belum termasuk; itulah yang diukur alat uji. Bila error pengukuran TLNG 0,6 K, bukan 0,4 K (Lampiran AH), kerugian terburuk naik sekitar 136 USD/jam. Dengan patokan 8.000 jam operasi per tahun, nilai maksimumnya sekitar 1,09 juta USD per tahun, tanpa diskonto (Lampiran AE). Angka ini gambaran skala, bukan janji penghematan; hasil sebenarnya bergantung pada kilang dan prosedur operasi standarnya.
Angka berasal dari simulasi model proses (Lampiran A), bukan dari kilang. Biaya terendah nominal J* = 18.219,95 USD/jam (bahan bakar 11.663,05 + CO₂ 6.556,90). Komposisi refrigeran: dengan aliran yang tersedia di P&ID, penyesuaiannya tidak mengubah biaya pada titik nominal; penghematan 163,25 USD/jam (0,90% J*) memerlukan sumber etana, propana, dan nitrogen tambahan (Lampiran T).
Sumber: simulasi model proses; asal angka harga dan waktu operasi ada di Lampiran AE
23
**Catatan pembicara:** 0,9 menit
Tiga angka ini hasil simulasi. Kalau yang dihitung hanya noise pengukuran, kerugian terburuknya 0,65 dolar per jam. Kalau error instrumen di kilang, dengan 0,4 kelvin untuk suhu LNG, dan jarak amannya ikut dihitung, angkanya menjadi 281,4. Pada error 0,6 kelvin, 417,2 dolar per jam. Ini gambaran skala, bukan janji penghematan. Pengaruh scan, waktu tunda, dan konverter belum termasuk, dan itulah yang akan diukur alat uji.
Untuk komposisi refrigeran, aliran yang tersedia di P&ID tidak menurunkan biaya pada titik nominal. Penghematan 163 dolar per jam baru muncul kalau ada sumber etana, propana, dan nitrogen tambahan.

## Slide 24
Ringkasan
Lampiran:
L dokumen
M singkatan
N 1/3 referensi
N 2/3
N 3/3
X pasangan
Y daerah
Kesimpulan dan rencana berikutnya
Kesimpulan 1) Produk: alat uji HIL untuk mengukur pengaruh pengendali yang tidak sempurna pada kinerja SOC. B200 menetapkan 45 spesifikasi alat (S01–S45), 19 di antaranya wajib lulus (slide 10). 2) Dari lima arsitektur yang dibandingkan, arsitektur A3 dipilih dengan skor 4,20 (slide 13); board kilang masih bersyarat sampai waktu hitungnya diukur pada PoC. 3) Error saluran ukur 3,24 mV (0,11% rentang), perintah keluar 11,1 ms sejak frame dikirim (slide 17), daya maksimum 26,0 W, anggaran tunai Rp1.247.500 dari batas Rp1,5 juta.
| Kapan | Kegiatan |
|---|---|
| 20 Des. 2026 | B200 dan B300 ditandatangani |
| L2–L4 (libur) | PoC: S01, S07, S08, S05, S12, S23 |
| W1 | PoC demonstrasi end-to-end: 1 loop tertutup (TLNG) |
| W1–W7 | Implementasi, termasuk verifikasi pasangan c dan aturan pindah daerah (Lampiran X, Lampiran Y); Monev B400 (W7) |
| W7–W14 | Pengujian; Monev B500 (W14) |
| W16 | Dokumen B ditandatangani |
Tanggapan pembimbing industri, 20 Des. 2026 Kutipan langsung: “[...] menurut saya test bench ini produk yang menarik yang saya rasa sudah sejalan dengan diskusi saya di awal-awal dengan Pak Nur. [...] untuk tahap sekarang, kita construct dulu apa yang sudah direncanakan ini.”
Sumber: [45] subbab 6.1, 7.2; [50]
24
**Catatan pembicara:** 1,2 menit
Saya tutup dengan tiga kesimpulan. Pertama, produk kami adalah alat uji hardware-in-the-loop dengan 45 spesifikasi, dan 19 di antaranya wajib lulus.
Kedua, dari lima arsitektur, yang terpilih adalah dua board dengan sinyal analog sungguhan. Keunggulannya datang dari jalur analognya, dan itulah yang ingin kami ukur.
Ketiga, menurut perhitungan, error salurannya 0,11 persen, perintah keluar 11,1 milidetik sejak frame dikirim, dayanya 26 watt, dan biayanya di bawah 1,5 juta rupiah. Keempatnya masih perkiraan desain, dan semuanya di dalam batas.
Pekerjaan berikutnya adalah membuktikannya di perangkat keras. Kami mulai dari satu kanal sinyal dan waktu hitung model. PCB dipesan setelah kanal itu lulus. Setelah itu kami masuk ke implementasi, termasuk memverifikasi pasangan kendali c dan aturan pindah daerah, sampai Monev B400 di W7.
Terima kasih, Bapak dan Ibu. Kami siap menerima pertanyaan.

## Slide 25
Kembali:
← slide 24
Daftar lampiran dan slide cadangan
Slide cadangan
Rincian produk dan proses
Dasar teori dan bukti pustaka
C1	Waktu alat uji dan sistem kendali	26
A	Rincian angka model proses	42
R	Dua sebab menjauh dari optimum	66
C2	Saluran sinyal	27
B	Rincian hierarki kebutuhan dan asal bobot	43
S	Derajat kebebasan dan komposisi	68
C3	Kinerja kendali dan injeksi gangguan	28
C	Rincian asal konsep dan alternatif	44
T	Pengaturan komposisi refrigeran	69
C4	Pengoperasian dan rekaman data	29
D	Rincian tradeoff spesifikasi	45
U	Besar noise dan jumlah pengukuran	71
C5	Fisik, daya, dan lingkungan	30
E	Rincian alasan dan sumber spesifikasi	46
V	Pemilihan 17 pengukuran	73
C6	Model kilang dan gangguan proses	31
F	Rincian prosedur verifikasi spesifikasi	49
W	Self-optimizing control c = Hy	74
C7	DFD level 2 board pengendali (M3)	32
G	Rincian analisis mode kegagalan	52
X	Pasangan kendali lapisan c = Hy	76
C8	Dekomposisi M2, M4, M5, dan M6	33
H	Rincian rantai sinyal dan enclosure	53
Y	Daerah batas aktif dan perpindahan	78
C9	Urutan satu siklus kendali 100 ms	34
I	Keterangan mengenai alur data kilang	55
Z	Perbandingan metode kendali	80
C10	Daftar sinyal dan antarmuka	35
J	Rincian biaya dan aliran nilai	56
AA	Aturan penyetelan PI	83
C11	Daya, termal, ukuran, dan massa	36
K	Rincian antarmuka digital (ICD)	57
AB	Respons suhu LNG pada simulasi	84
C12	Keselamatan, keandalan, dan standar	37
L	Rincian dokumen dan lisensi	58
AC	Pemeriksaan model proses	86
C13	Ekonomi dan kemudahan produksi	38
M	Daftar singkatan	59
AD	Data publik kilang Hammerfest	89
C14	Rencana uji dan validasi	39
N	Referensi	60
AE	Asal angka latar	91
C15	Struktur rincian kerja (WBS)	40
O	Rincian tempat membeli komponen	63
AF	Instrumen ukur kompresor	92
C16	Struktur rincian kerja (WBS), lanjutan	41
P	Keterangan mengenai dasar bentuk produk	64
AG	Alat uji HIL pada penelitian lain	93
Q	Rincian fungsi tiap modul	65
AH	Hubungan error sinyal dan suhu LNG	97
Setiap baris dapat diklik. Angka di kanan adalah nomor slide. C1–C16 merinci slide utama; A–AH adalah lampiran.
25
**Catatan pembicara:** Setiap baris membuka slide yang dituju. Tombol di kanan atas tiap lampiran membawa kembali ke slide utama.

## Slide 26
Cadangan C1, B200, Subbab 2.2 (register 1/6): A Waktu alat uji dan sistem kendali
Kembali:
← slide 7
← slide 10
daftar lampiran
Waktu alat uji dan sistem kendali
| ID | Besaran | TA | Ideal | N | Instrumen uji |
|---|---|---|---|---|---|
| S01 | Waktu hitung model sebagai persen dari Δt (model berjalan real-time 1:1) | ≤ 10% | ≤ 5% | N3 | pin uji + logic analyzer |
| S02 | Periode scan nominal loop kendali (lapisan PI) | 100 ms | 50 ms | N3 | pin uji + logic analyzer |
| S03 | Jitter periode scan (persentil 99 /Ts − nominal/) | ≤ 10 ms | ≤ 1 ms | N3 | logic analyzer 24 MHz [38] |
| S04 | Periode lapisan setpoint (c = Hy) dan kendali rasio | 1 s | 1 s | N1 | logic analyzer |
| S05 | Latensi sejak frame ukur valid diterima sampai perintah keluar | ≤ 100 ms | ≤ 20 ms | N3 | logic analyzer |
| S06 | Waktu sampai masuk BACKUP, sejak data mulai tidak valid | ≤ 300 ms | ≤ 250 ms | N4 | logic analyzer |
Kondisi uji umum: suhu ruang 20–30 °C, catu nominal, warm-up 15 menit, tanpa injeksi gangguan sinyal, mode AUTO. Satu baris = satu besaran = satu angka. Urutan register: perangkat keras S01–S36, model kilang S37–S45.
Sumber: dokumen B100 dan simulasi model proses; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus
26
**Catatan pembicara:** S01–S36 menyangkut perangkat keras alat uji; spesifikasi model kilang ada di akhir register (S37–S45, slide 31). S01 adalah cadangan waktu board kilang: model berjalan real-time (1:1), dan tiap periode hitung selesai dalam ≤ 10% dari panjang periode itu. Urutan register: perangkat keras dulu, model kilang di akhir.

## Slide 27
Cadangan C2, B200, Subbab 2.2 (register 2/6): B Saluran sinyal
Kembali:
← slide 10
daftar lampiran
Saluran sinyal
| ID | Besaran | TA | Ideal | N | Instrumen uji |
|---|---|---|---|---|---|
| S07 | Error total saluran ukur analog setelah kalibrasi | ≤ 1% rentang | ≤ 0,1% rentang | N2 | multimeter 4½ digit + log |
| S08 | Perubahan terkecil yang terbaca (resolusi) saluran ukur analog | ≤ 0,05% rentang | ≤ 0,002% rentang | N2 | log kode ADC 10 Hz + skrip |
| S09 | Jumlah sinyal ukur yang melewati konversi analog fisik | ≥ 4 | ≥ 14 | N2 | daftar sinyal + log |
| S10 | Jumlah sinyal perintah yang melewati konversi analog fisik | ≥ 2 | ≥ 16 | N3 | daftar sinyal + log |
| S11 | Jumlah sinyal ukur yang sampai ke pengendali (analog + digital) | 31 | 31 | N1 | log + skrip |
| S12 | Data ukur atau perintah hilang atau rusak tanpa injeksi gangguan | ≤ 0,1% | ≤ 0,01% | N3 | log + skrip |
| S13 | Error total saluran perintah analog setelah kalibrasi | ≤ 1% rentang | ≤ 0,1% rentang | N3 | multimeter 4½ digit + log |
Dalam satuan fisik: 1% rentang AI1 = 0,2 K pada TLNG (rentang −165…−145 °C); 0,05% = 0,01 K.
Sumber: dokumen B100 dan simulasi model proses; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus
27
**Catatan pembicara:** Error dan resolusi dihitung terhadap rentang sinyal. Batas TA 1% memberi ruang cadangan terhadap anggaran error desain 0,11% (0,16% bila ketidakpastian multimeter ikut dihitung; slide 17).

## Slide 28
Cadangan C3, B200, Subbab 2.2 (register 3/6): C dan D
Kembali:
← slide 10
daftar lampiran
Kinerja sistem kendali dan injeksi gangguan sinyal
| ID | Besaran | TA | Ideal | N | Instrumen uji |
|---|---|---|---|---|---|
| S14 | Overshoot CV pada perubahan setpoint (step) 5% rentang, tiap loop | ≤ 15% | ≤ 5% | N2 | log CV 10 Hz + skrip |
| S15 | Settling time 2% di alat uji, dibanding simulasi acuan dengan PI yang sama | ≤ 120% | ≤ 105% | N1 | log CV + skrip |
| S16 | Waktu pindah daerah operasi setelah syaratnya terpenuhi | ≤ 3 s | ≤ 1 s | N2 | log mode dan daerah |
| S17 | Perpindahan daerah yang keliru akibat noise, per jam (diamati ≥ 8 jam) | ≤ 1 | 0 | N2 | log daerah 10 Hz + skrip |
| S18 | Lonjakan perintah (bump) saat pindah AUTO ↔ MANUAL | ≤ 1% rentang | ≤ 0,1% rentang | N4 | log perintah 10 Hz + skrip |
| S19 | Jenis gangguan sinyal yang dapat disuntikkan saat uji berjalan (bias, noise, kabel putus, valve macet) | ≥ 4 | ≥ 6 | N2 | log peristiwa + daftar periksa |
| S20 | Akurasi bias yang disuntikkan | ±1% rentang | ±0,1% rentang | N2 | multimeter + log |
| S21 | Rentang bias yang dapat disuntikkan | ±5% rentang | ±10% rentang | N2 | multimeter |
Loop pada S14–S15: 5 loop PI (superheat PR1, PR2, LR, SR dan TLNG), setpoint-nya batas proses dengan jarak aman (back-off); lapisan c = Hy di atasnya bekerja tiap 1 s; CV yang melewati saluran analog: TLNG, superheat SR, tekanan discharge PR, daya motor LR (batas). MV dan daftar lengkapnya di slide 35. Steady-state error CV dibaca di model (S40).
Sumber: dokumen B100 dan simulasi model proses; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus
28
**Catatan pembicara:** Overshoot, settling time, perpindahan daerah operasi, dan lonjakan perintah (bump) adalah spesifikasi sistem kendali di perangkat. Injeksi gangguan sinyal S19–S21 memakai panel gangguan M5.
Lima loop PI menjaga besaran yang berada di batas proses, yaitu superheat dan T_LNG, dengan jarak aman. Lapisan c = Hy memakai derajat kebebasan yang tersisa: 4 di R1 dan 3 di R2.

## Slide 29
Cadangan C4, B200, Subbab 2.2 (register 4/6): E Pengoperasian dan rekaman
Kembali:
← slide 10
daftar lampiran
Pengoperasian dan rekaman data
| ID | Besaran | TA | Ideal | N | Instrumen uji |
|---|---|---|---|---|---|
| S22 | Waktu memuat konfigurasi struktur kendali baru, tanpa memprogram ulang | ≤ 5 menit | ≤ 1 menit | N5 | stopwatch |
| S23 | Waktu nyala sampai siap uji (kedua layar menampilkan INIT selesai), tanpa komputer luar | ≤ 120 s | ≤ 60 s | N4 | stopwatch |
| S24 | Waktu pembaruan tampilan status | ≤ 1 s | ≤ 0,2 s | N4 | logic analyzer |
| S25 | Isian wajib di rekaman tiap uji (hash konfigurasi, skenario, CV/MV 10 Hz, event, indeks kinerja) | 5 dari 5 | 5 dari 5 | N5 | skrip audit log |
| S26 | Keterulangan CV steady state antar 3 percobaan (selisih terbesar terhadap rerata) | ≤ 1% rentang | ≤ 0,1% rentang | N5 | log + skrip |
| S27 | Error indeks kinerja di alat uji terhadap hitung ulang dari log | ≤ 1% | ≤ 0,1% | N5 | log + skrip |
| S28 | Waktu pasang dari enclosure tertutup sampai mode AUTO tampil, oleh orang luar tim | ≤ 15 menit | ≤ 5 menit | N4 | stopwatch |
| S29 | Operasi kontinu tanpa FAULT, reset, atau kehilangan log | ≥ 8 jam | ≥ 24 jam | N5 | log + skrip |
Bahasa tampilan, kartu petunjuk, dan log: Bahasa Indonesia, istilah teknik dalam bahasa Inggris; diperiksa bersama T-S28.
Sumber: dokumen B100 dan simulasi model proses; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus
29
**Catatan pembicara:** Rekaman memakai 5 isian wajib; keterulangan dinyatakan dalam % rentang CV, bukan USD/jam.

## Slide 30
Cadangan C5, B200, Subbab 2.2 (register 5/6): F Fisik, daya, dan lingkungan
Kembali:
← slide 10
daftar lampiran
Fisik, daya, dan lingkungan
| ID | Besaran | TA | Ideal | N | Instrumen uji |
|---|---|---|---|---|---|
| S30 | Daya listrik total, dijumlah di semua masukan DC | ≤ 30 W | ≤ 20 W | bts | meter daya DC |
| S31 | Ukuran luar (p × l × t) | ≤ 350 × 250 × 120 mm | ≤ 300 × 200 × 80 mm | bts | jangka sorong |
| S32 | Massa tanpa adaptor | ≤ 2,5 kg | ≤ 1,5 kg | bts | timbangan digital |
| S33 | Jumlah masukan catu DC dari luar enclosure | ≤ 2 | 1 | bts | inspeksi |
| S34 | Tegangan tertinggi di dalam enclosure | ≤ 20 V DC | ≤ 20 V DC | bts | multimeter |
| S35 | Rentang suhu ruang tempat alat tetap memenuhi S01–S34 dan S37–S45 (non-condensing) | 20–30 °C | 15–35 °C | N5 | termometer ruang + log |
| S36 | Kenaikan suhu udara di dalam enclosure pada daya maksimum | ≤ 15 K | ≤ 10 K | N5 | termokopel + log suhu board |
bts = batasan B100. Penyimpanan dan pengangkutan: −10–50 °C, kelembapan ≤ 80% non-condensing (nilai rancangan), tidak diuji di B500.
Sumber: dokumen B100 dan simulasi model proses; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus
30
**Catatan pembicara:** Ukuran, massa, daya, dan catu daya menunjukkan bentuk fisik alat. Alat ini portabel dan bisa dibawa satu orang.

## Slide 31
Cadangan C6, B200, Subbab 2.2 (register 6/6): G, H, dan I
Kembali:
← slide 10
← slide 22
daftar lampiran
Model kilang, kinerja di model, dan gangguan proses
| ID | Besaran | TA | Ideal | N | Instrumen uji |
|---|---|---|---|---|---|
| S37 | Error terbesar nilai steady-state CV dan MV model kilang dibanding model proses, pada gangguan yang sama | ≤ 5% rentang | ≤ 1% rentang | N1 | log model 10 Hz + titik acuan + skrip |
| S38 | Selisih konstanta waktu tiap loop di model kilang dibanding model acuannya | ±20% | ±5% | N1 | log model + skrip identifikasi |
| S39 | Periode hitung model kilang (Δt) | ≤ 50 ms | ≤ 10 ms | N3 | pin uji + logic analyzer |
| S40 | Steady-state error CV (nilai proses di model, bukan hasil baca ADC) | ≤ 1% rentang | ≤ 0,1% rentang | N1 | log nilai proses + skrip |
| S41 | Sampel nilai proses di model yang melewati batas proses, tanpa injeksi gangguan sinyal | 0 | 0 | N2 | log model + skrip |
| S42 | Laju gas yang tercapai dibanding kapasitas maksimum model, saat permintaan melebihi kapasitas itu | ≥ 95% | ≥ 99% | N2 | log model |
| S43 | Rentang suhu air laut yang dapat dijalankan | 6–9 °C | 3–9 °C | N1 | log model 10 Hz + skrip |
| S44 | Rentang laju gas masuk terhadap nominal | 100–103% | 90–110% | N1 | log model 10 Hz + skrip |
| S45 | Rentang fraksi nitrogen gas masuk | ±0,002 | ±0,005 | N1 | log model 10 Hz + skrip |
Kelompok I adalah masukan skenario (gangguan), bukan CV atau MV; titik uji ditulis sebagai rentang. S40–S42 dibaca dari log nilai proses di model.
Kapasitas maksimum (S42): laju gas tertinggi yang masih memenuhi semua batas proses di model, ≈ 107,8% dari nominal pada suhu air laut 9 °C menurut simulasi model proses. Permintaan 110% adalah kondisi uji overload yang ditetapkan di dokumen B100; pengendali harus menurunkan laju gas ke ≥ 95% kapasitas maksimum tanpa melanggar batas (S41).
Sumber: dokumen B100 dan simulasi model proses; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus
31
**Catatan pembicara:** S37–S45 menyangkut model kilang yang dijalankan alat uji, bukan perangkat kerasnya. S40–S42 dibaca dari log nilai proses di model, bukan dari hasil baca ADC; S42 menunjukkan besar pengurangan laju gas. Suhu air laut, laju gas, dan N₂ (S43–S45) adalah gangguan, bukan CV atau MV; rentangnya dibatasi pada titik yang punya optimum acuan di model proses.

## Slide 32
Cadangan C7, B300, Subbab 3.1
Kembali:
← slide 14
daftar lampiran
DFD level 2: board pengendali (M3)
Masukan: 31 sinyal ukur, D3, tombol mode; keluaran: ≈ 16 perintah termasuk 3 setpoint rasio, D4 log
dibaca
Board kilang
31 sinyal
M3.1 Terima data dan validasi cek CRC, nomor urut, umur > 200 ms, rentang; kalibrasi
D3 Konfigurasi (H, cs, daerah, batas, PI, rasio, hash)
Pengguna
y: 17 pengukuran
mode
M3.5 Pengelola mode INIT, MANUAL, AUTO, BACKUP, FAULT
M3.2 c = Hy H sesuai daerah operasi R1/R2, tiap 1 s
mode, perintah manual
c: 4 nilai (R1) atau 3 (R2)
M3.7 Kendali rasio FF-1/2/3 PI rasio pada aliran make-up refrigeran, 1 s
M3.3 PI + selektor 5 loop, 100 ms; anti-windup; batas kapasitas
3 setpoint rasio
u: ≈ 16 perintah
M3.6 Log peristiwa, mode, daerah; ringkasan 1 Hz
Board kilang
M3.4 Pembatas dan back-off batas mutlak; laju perubahan ≤ 1% rentang/s
u terbatas
Log (kartu memori board kilang, lewat D4)
Sumber: [4], [5], [11]
32
**Catatan pembicara:** DFD level 2 untuk M3. Penyimpan data (D3 dan log) digambar sebagai garis ganda; sumber dan tujuan di luar M3 digambar sebagai persegi. Strukturnya tetap; dari satu uji ke uji berikutnya, yang berganti hanya parameter dari D3. CV ditentukan lewat seleksi SOC, tidak dipilih manual.

## Slide 33
Cadangan C8, B300, Subbab 3.2
Kembali:
← slide 14
daftar lampiran
Dekomposisi M2, M4, M5, M6 dan diagram alir M2
M2 board kilang: M2.1 perhitungan model x[k+1] = f(x[k], u, d), Δt = 50 ms; M2.2 loop tekanan pc1–pc3; M2.3 skenario gangguan proses (S43–S45); M2.4 injeksi noise dan valve macet; M2.5 file, log, dashboard web di ponsel; M2.6 indeks kinerja (steady-state error, overshoot, J − J*). M4 rantai sinyal: M4.1 konversi D/A 12 bit; M4.2 buffer op-amp; M4.3 filter RC, H(s) = 1/(1 + sRC), R = 1 kΩ, C = 10 µF, fc = 15,9 Hz; M4.4 konversi A/D 16 bit, 250 SPS, 4 kanal bergiliran; M4.5 kalibrasi 11 titik. M5 panel gangguan: M5.1 sakelar pemutus AI1–AI4; M5.2 sakelar putar bias 5 posisi (pembagi tegangan resistor tetap); M5.3 noise; M5.4 valve macet; posisi sakelar tampil di layar dan tercatat di log. M6 daya: M6.1 masukan 19 V dan 5 V (konektor beda jenis); M6.2 distribusi 3,3 V; M6.3 sakelar utama, polyfuse 5 V, LED daya. M4 dan M6 tidak punya mode atau logika keadaan, jadi perilakunya cukup dinyatakan lewat S07–S13 dan S30–S34, tanpa state diagram.
Mulai
Perhitungan melewati tenggat 50 ms → kejadian dicatat; 3 kali berturut-turut → FAULT
Muat model + D3; cek hash
Tunggu tick 50 ms
Baca AO1–2 dan D2
Hitung model, injeksi M5
Tulis AI1–4; tiap 100 ms kirim D1
tidak
Log; tombol berhenti?
ya
Selesai
Sumber: [30], [31], [39]
33
**Catatan pembicara:** Dekomposisi level 2 dibuat untuk semua modul, tidak hanya M3. Diagram alir M2 memakai simbol terminal, proses, dan keputusan. Filter RC: fc 15,9 Hz berada di bawah frekuensi Nyquist per kanal, 31 Hz (250 SPS dibagi 4 kanal), dan di atas lebar pita sinyal kilang (≈ 0,2 Hz untuk τ ≥ 0,92 s).

## Slide 34
Cadangan C9, B300, Subbab 3.2 (lanjutan)
Kembali:
← slide 15
← slide 17
daftar lampiran
Urutan kejadian dalam satu siklus kendali 100 ms
0
2
4
6
8
10
12
14
16
18
20
ms
M2 Board kilang model dihitung tiap 50 ms
hitung ≤ 5 ms (S01); hitungan berikutnya di t = 50 ms
M4 Rantai sinyal DAC → kabel → RC → ADC
konstanta waktu filter RC τ = 10 ms; ADC 250 SPS, 4 kanal bergiliran
Link UART frame D1 dan D2
D1 2,6 ms
D2 1,5
M3 Board pengendali dipicu frame D1, tiap 100 ms
c = Hy, PI 5,0
DAC 0,5
M5 Panel gangguan kapan saja
CRC, umur 0,5
jitter 1,0
sakelar putus/bias: efek di sampel ADC berikutnya
Sejak frame D1 dikirim sampai perintah keluar: 11,1 ms (anggaran S05 ≤ 100 ms). Setelah itu M3 menunggu frame D1 berikutnya; M2 tetap menghitung tiap 50 ms. Umur frame diperiksa tiap 10 ms (batas 200 ms): bila dua frame hilang → BACKUP dalam ≤ 220 ms (S06 ≤ 300 ms); 10 s di BACKUP → FAULT (slide 15).
Sumber: [30], [31], [39] Bab 6; anggaran S05 di slide 17
34
**Catatan pembicara:** Ini model perilaku kedua setelah state diagram: urutan kejadian dalam satu siklus 100 ms, dengan sumbu waktu 0–20 ms. Angkanya dari anggaran latensi (slide 17).

## Slide 35
Cadangan C10, B300, Lampiran C
Kembali:
← slide 14
← slide 16
daftar lampiran
Daftar sinyal dan antarmuka
| Kode | Sinyal | Arah | Rentang | Laju |
|---|---|---|---|---|
| AI1 | Suhu LNG keluar penukar subcooling, TLNG | kilang → kendali | −165 … −145 °C → 0–3,0 V | 10 Hz |
| AI2 | Superheat suction SR | kilang → kendali | 0 … 30 K → 0–3,0 V | 10 Hz |
| AI3 | Tekanan discharge PR | kilang → kendali | 15 … 30 bar → 0–3,0 V | 10 Hz |
| AI4 | Daya motor LR | kilang → kendali | 0 … 40 MW → 0–3,0 V | 10 Hz |
| AO1 | Perintah daya kompresor SR (MV loop TLNG) | kendali → kilang | 0 … 100% → 0–3,0 V | 10 Hz |
| AO2 | Perintah bukaan valve rasio FF-1 | kendali → kilang | 0 … 100% → 0–3,0 V | 1 Hz |
| D1 | 27 pengukuran lain (SOC dan batas) | kilang → kendali | float32, ≤ 120 B per frame | 10 Hz |
| D2 | 14 perintah lain: 11 perintah kendali, FF-2, FF-3, dan 1 cadangan | kendali → kilang | float32, ≤ 68 B per frame | 10 Hz |
| D3 | Konfigurasi (H, cs, daerah, batas, PI, rasio, hash) | kilang → kendali | ≤ 4 kB, sekali muat | sesuai perlu |
| D4 | Log pengendali (mode, daerah, peristiwa) | kendali → kilang | 64 B per frame | 1 Hz |
| F1 | Sakelar gangguan (kabel putus ×4, noise, valve macet, UART putus) | panel → kedua board | biner 3,3 V | saat uji |
| F2 | Sakelar putar bias 5 posisi + pemilih saluran | panel → AI1–AI4 | −5, −2,5, 0, +2,5, +5% rentang (±150 mV) | saat uji |
Antarmuka lain
Frame: 0xAA 0x55 | nomor urut (1 B) | jenis (1 B) | panjang (1 B) | data float32 little-endian | CRC-16/CCITT (2 B) 8N1, 460,8 kbaud; D1 120 B = 2,6 ms, D2 68 B = 1,5 ms; beban tiap arah ≈ 3% (hasil hitung) batas umur frame 200 ms; nomor urut berulang atau melompat = tidak valid; kabel twisted pair 1 m, TX/RX masing-masing berpasangan dengan GND; full duplex, tanpa transceiver M6 → M2: 19 V ≤ 25 W (konektor barrel); M6 → M3: 5 V ≤ 1,3 W (USB); konektornya tidak bisa tertukar Tombol → M2/M3: biner, debounce 20 ms (nilai rancangan); layar OLED I2C, ≤ 1 s (S24) Analog: 6 sinyal + 6 jalur return di satu konektor; UART di konektor terpisah M2 → akses jarak jauh: Wi-Fi, dashboard web read-only, dengan password, tren 1 Hz, unduh log Pin: Jetson header 40 pin (I2C 3/5, UART 8/10); ESP32 GPIO21/22, 17/16 (pinmux dipastikan di B400)
Empat sinyal analog dipilih karena kerugiannya paling besar bila bacaan meleset 1% rentang (shadow price dari simulasi × 1% rentang): TLNG ≈ 48 USD/jam (242,1 per K × 0,2 K), tekanan discharge PR ≈ 33 (218,3 per bar × 0,15 bar), superheat SR ≈ 8 (27,9 per K × 0,3 K); daya motor LR karena batasnya aktif. Sinyal lain lewat UART.
Sumber: [32], [33], [39]; simulasi model proses; Lampiran K
35
**Catatan pembicara:** Daftar sinyal lengkap dan format frame. ICD rinci (urutan field, polinomial CRC, batas waktu) ada di Lampiran K. Di diagram, data digambar pada panah dan sistem digambar sebagai kotak.

## Slide 36
Cadangan C11, B300, Lampiran B
Kembali:
← slide 4
← slide 17
daftar lampiran
Daya, termal, ukuran, massa, dan enclosure
| Bagian | Rail | Tipikal | Maks. |
|---|---|---|---|
| Jetson Orin Nano Super Dev Kit (board kilang) | 19 V | 10,00 W | 25,00 W |
| ESP32-DevKitC, Wi-Fi mati, 240 MHz | 5 V | 0,30 W | 0,50 W |
| ADC 4 kanal ×2 | 3,3 V | < 0,01 W | < 0,01 W |
| DAC MCP4725 ×6 | 3,3 V | < 0,01 W | < 0,01 W |
| OLED 0,96" ×2 | 3,3 V | 0,10 W | 0,20 W |
| Buffer op-amp dan panel gangguan | 3,3 V | 0,05 W | 0,10 W |
| LED ×7 (termasuk LED daya) | 3,3 V | 0,12 W | 0,23 W |
| Total di masukan DC (S30 TA ≤ 30 W) |  | 10,6 W | 26,0 W |
Termal (beban panas = daya listrik)
| Besaran | Nilai |
|---|---|
| Luas permukaan enclosure | 0,165 m² |
| Kerapatan daya maks. | 158 W/m² |
| Enclosure tertutup: suhu udara dalam naik | ≈ +29 K → gagal S36 |
| Aliran udara untuk ΔT 10 K, Bandung | ≥ 8,6 m³/jam |
| Ventilasi | masuk bawah, keluar atas, ≈ 35 cm² tiap sisi (lubang Ø 5 mm) |
Tata letak: board kilang di sisi udara keluar (atas); PCB ADC/DAC di sisi udara masuk, ≥ 20 mm dari heatsink board kilang; ruang kosong ≥ 15 mm di atas kipas; kabel di luar jalur udara; kaki ≥ 10 mm. Suhu board kilang direkam tiap 1 s; bila melewati batas atau CPU mengalami throttling → FAULT (slide 15). Perhitungan dan gambar enclosure di Lampiran H.
Ukuran 250 × 190 × 80 mm (S31 TA ≤ 350 × 250 × 120); massa ≈ 1,11 kg (S32 ≤ 2,5 kg): portabel, bisa dibawa satu orang. Catu daya: adaptor 19 V 45 W bawaan board kilang (beban 56%) + adaptor 5 V 2 A (beban 12%). Daya diukur sebagai jumlah V × I di kedua masukan DC. Enclosure ABS 3 mm (sinyal Wi-Fi tetap tembus), IP20 [43], kelas proteksi III [42].
Sumber: [30]–[32], [33], [34], [39] Bab 5, [43]
36
**Catatan pembicara:** Daya tipikal 10,6 W dan maksimum 26,0 W, masih di bawah 30 W. Enclosure yang tertutup rapat terlalu panas, jadi udara dialirkan lewat ventilasi dari bawah ke atas.

## Slide 37
Cadangan C12, rincian tim
Kembali:
← slide 4
← slide 22
daftar lampiran
Keselamatan, keandalan, dan standar
Keselamatan
Keandalan
Standar dan hukum
Di dalam enclosure hanya ada 19 V, 5 V, dan 3,3 V DC; adaptor bersertifikat di luar Konektor 19 V dan 5 V beda jenis; polyfuse 5 V; sakelar dan LED daya Kipas di dalam enclosure, tidak terjangkau jari; label “matikan daya sebelum membuka” Dirakit di meja antistatis; test point tersembunyi di dalam (recessed) Sengaja tanpa isolasi galvanik antarboard: satu catu ELV, star ground (grounding satu titik)
Disebut gagal bila nilai keluar dari spesifikasi, atau terjadi reset atau FAULT yang tidak direncanakan Titik lemah: kipas board kilang, kartu memori, konektor analog, adaptor Burn-in test 24 jam sebelum verifikasi; S29 ≥ 8 jam hanya demonstrasi, bukan bukti statistik DFMEA 8 mode kegagalan; mode dengan S ≥ 8 tetap ditindaklanjuti meski RPN-nya rendah Diagram blok keandalan (seri) M2–M3–M4–M6, tanpa redundansi; ESP32 cadangan hanya suku cadang servis Derating ≤ 50% rating tegangan dan daya; kipas dan kartu memori diperiksa tiap 100 jam operasi (jadwal rancangan)
IEC 61140 (ELV, kelas III) dan IEC 60529 (IP20): dipakai sebagai acuan, tidak disertifikasi UART TTL 3,3 V (tanpa standar lapisan fisik; kabel ≤ 1 m), I2C (NXP UM10204), IEEE 802.11 Data kilang dari literatur publik dan model tim; topologi dari P&ID yang digambar ulang dengan izin pembimbing industri, tanpa data operasi Hasil alat uji tidak bersertifikat dan bukan dasar untuk keputusan operasi Etika pelaporan: nilai rancangan, hasil hitungan, dan hasil ukur ditulis terpisah
Sumber: [42], [39], [40] Bab 14, [43]; DFMEA di Lampiran G
37
**Catatan pembicara:** K3L dan keandalan. Standar dipakai sebagai acuan batas, bukan target sertifikasi, karena alat prototipe tidak mengikuti spesifikasi industri.

## Slide 38
Cadangan C13, rincian tim
Kembali:
← slide 18
daftar lampiran
Ekonomi dan kemudahan produksi
Biaya
Model pemakaian
Kemudahan produksi
NRE (biaya sekali): 720 jam-orang × Rp50.000 (tarif yang ditetapkan di B100) = Rp36.000.000; anggaran tunai Rp1.247.500 Biaya produksi per unit (replikasi): komponen Rp1.134.000 + nilai ganti board Rp4.000.000 (dokumen B100) + perakitan 4 jam × Rp50.000 = Rp5.334.000 Biaya tidak langsung: ruang lab, listrik, dan alat ukur ditanggung lab Prodi (Rp0 tunai) Harga jual, BEP, dan NPV tidak dihitung: alat ini satu unit instrumen riset dan tidak dijual Biaya pemakaian 2 tahun: listrik 30 W × 8 jam × 100 hari = 24 kWh ≈ Rp35.000; ganti kartu memori dan kipas ≈ Rp150.000 (perkiraan) Tidak ada biaya instalasi lapangan: cukup diletakkan di meja lab (S28)
Satu unit per laboratorium riset kendali; rancangan terbuka (BOM + file) B2B bila dikembangkan: alat atau layanan uji struktur kendali Alternatif setara: rig HIL komersial atau PLC + simulator FAT, di luar batas anggaran tunai
Modul siap pakai dipasang di soket header; ganti modul tanpa solder ulang 2 PCB dua lapis, ground plane di lapisan bawah; aturan tata letak EMC (Lampiran H) Urutan perakitan: dudukan → board → kabel → panel → catu daya → kalibrasi Akhir masa pakai: modul dilepas dan dipakai ulang; PCB masuk limbah elektronik kampus Bisa dipakai ulang: 74% nilai komponen (anggaran tunai) berupa modul yang bisa dilepas tanpa solder Untuk satu unit: PCB dibuat pabrik dengan DRC pemasok; FR-4 1,6 mm, tembaga 1 oz, solder bebas timbal; template bor panel depan dengan datum X–Y Strain relief kabel; konektor dan tombol diuji 100 siklus (jumlah rancangan)
Sumber: [36]–[38], [40] Bab 13, 16; dokumen B100; Lampiran J
38
**Catatan pembicara:** Biaya dibagi menjadi NRE (keluar sekali) dan biaya per unit. Slide ini tidak mengklaim penghematan di kilang; dampaknya dibahas sebagai diskusi di slide 23.

## Slide 39
Cadangan C14, B500 (rencana)
Kembali:
← slide 11
← slide 19
daftar lampiran
Rencana uji dan validasi
Uji unit M2–M6 terpisah, pakai stub (pengganti modul)
Uji integrasi AI, AO, D1–D4; burn-in test 24 jam
Uji sistem T-S01…T-S45
Uji ketahanan S29, 8 jam
Eksperimen inti: pengaruh gangguan sinyal pada kinerja kendali
Validasi oleh pengguna dan penanganan kegagalan
Faktor: jenis gangguan (4, S19) × besar bias (0, ±2,5, ±5% rentang) × skenario proses (3 rentang dari S43–S45) Respons utama: steady-state error, overshoot, settling time, pelanggaran batas. Respons tambahan: J − J* (untuk pembahasan) Pembanding: uji tanpa injeksi gangguan pada perangkat yang sama; selisih dianggap berarti bila > 2× keterulangan (S26) Tiap sel diulang 3 kali dengan urutan acak; seed noise dicatat. Dilaporkan: rerata, simpangan baku, min–maks, n, dan selang kepercayaan 95% (t, n − 1 = 2); n dinaikkan ke 5 bila waktu cukup Uji unit dengan stub: M3 diberi frame D1 dari generator di PC; M4 diberi catu presisi sebagai pengganti M2 Urutan QA: periksa modul yang datang → uji kontinuitas sebelum diberi daya → self-test saat dinyalakan → kalibrasi tiap sesi → uji penerimaan S01–S45
| Tingkat | Kegiatan | Status |
|---|---|---|
| Masalah | pembimbing industri menilai masalah dan kebutuhan | dijawab 20 Des. 2026 |
| Ahli | meninjau kolom TA dan Ideal | direncanakan |
| Prototipe | menguji satu struktur kendali pada 3 skenario, menilai log | B500 |
| Lapangan | tidak dilakukan: alat tidak tersambung ke kilang | di luar batas TA |
Uji yang gagal dicatat di daftar temuan uji → analisis akar masalah (metode 5 Whys) → perbaikan → uji regresi pada kelompok uji terkait. Format kasus uji: ID, tujuan, prosedur, lulus/gagal, penguji, tanggal (contoh di Lampiran F).
Sumber: [45], [49], [40] Bab 8, 15; [41] Bab 10
39
**Catatan pembicara:** Yang diukur di sini adalah kinerja kendali, bukan USD. Uji spesifikasi dipisahkan dari uji untuk mencari batas alat. Di uji batas, gangguan dinaikkan sedikit demi sedikit, tetap dalam batas aman catu daya.

## Slide 40
Cadangan C15, B300, Subbab 4: WBS (1/2)
Kembali:
← slide 21
daftar lampiran
Struktur rincian kerja (WBS)
| ID | Kegiatan | PIC | Mgg | Bobot | Pendahulu | Mulai–selesai | Float | Keluaran |
|---|---|---|---|---|---|---|---|---|
| 1 | Dokumen dan validasi |  |  | 10,4% |  |  |  |  |
| 1.1 | Dokumen B200/B300 ditandatangani | B+Y | 1 | 4,2% | – | L1–L1 | 1 | B200/B300 bertanda tangan |
| 1.2 | Validasi masalah dengan pengguna | B | 3 | 6,2% | – | L1–L3 | 17 | jawaban pengguna tercatat |
| 2 | Proof of Concept (PoC) |  |  | 12,5% |  |  |  |  |
| 2.1 | Model kilang di board kilang, ukur S01 | Y | 3 | 6,2% | 1.1 | L2–L4 | 1 | waktu hitung per Δt terukur |
| 2.2 | Rantai sinyal 1 kanal di board uji, ukur S07 | B | 2 | 4,2% | 1.1 | L2–L3 | 1 | error 11 titik terukur |
| 2.3 | Link UART, frame D1, ukur S12 dan S05 | B | 1 | 2,1% | 2.2 | L4–L4 | 5 | log 1 jam; bahan demo 1 loop (W1) |
| 3 | Prototipe (B400) |  |  | 43,8% |  |  |  |  |
| 3.1 | Desain skema dan PCB M4/M5 | B | 2 | 4,2% | 2.2 | L4–W1 | 1 | file Gerber |
| 3.2 | Pesan dan kirim PCB | B | 2 | 4,2% | 3.1 | W2–W3 | 1 | PCB diterima |
| 3.3 | Pengadaan modul BOM | Y | 1 | 2,1% | 1.1 | L2–L2 | 5 | modul diterima |
| 3.4.1 | Perangkat lunak M3: validasi, kalibrasi, c = Hy, PI | B | 3 | 6,2% | 1.1 | L2–L4 | 3 | demo loop PI dengan stub |
| 3.4.2 | Perangkat lunak M3: mode, BACKUP, rasio, log | B | 2 | 4,2% | 3.4.1 | W1–W2 | 3 | demo AUTO/BACKUP |
| 3.5 | Perangkat lunak board kilang M2 (I/O, file, ponsel) | Y | 4 | 8,3% | 2.1 | W1–W4 | 1 | demo skenario |
B = Bennaya, Y = Yoga. Beban rencana 720 jam-orang (≈ 18 jam/orang/minggu selama 20 minggu; Pedoman ≥ 15). L1–L4 = libur semester 21 Des.–17 Jan. Mgg = durasi (minggu). Float (minggu) dihitung terhadap tenggat Pedoman. Bobot = jam-orang kegiatan / total.
Sumber: [45] subbab 4.2, 7.2; W1 EL4091 dihitung mulai 18 Jan. 2027
40
**Catatan pembicara:** WBS ini bertingkat. Tiap kegiatan punya PIC, durasi, pendahulu, float, dan keluaran. Float dihitung dengan metode jalur kritis terhadap tiga tenggat: Monev B400 (W7), Monev B500 (W14), dan tanda tangan dokumen B (W16).

## Slide 41
Cadangan C16, B300, Subbab 4: WBS (2/2)
Kembali:
← slide 21
daftar lampiran
Struktur rincian kerja (WBS)
| ID | Kegiatan | PIC | Mgg | Bobot | Pendahulu | Mulai–selesai | Float | Keluaran |
|---|---|---|---|---|---|---|---|---|
| 3 | Prototipe (B400) (lanjutan) |  |  |  |  |  |  |  |
| 3.6 | Enclosure, panel depan, ventilasi | Y | 2 | 4,2% | 3.3 | L3–L4 | 5 | enclosure siap |
| 3.7 | Rakit PCB dan uji unit M4/M5 | B | 1 | 2,1% | 3.2, 3.3 | W4–W4 | 1 | uji unit lulus |
| 3.8 | Integrasi dan kalibrasi | B+Y | 1 | 4,2% | 2.3, 3.4.2, 3.5, 3.6, 3.7 | W5–W5 | 1 | T-S07 awal lulus; burn-in 24 jam |
| 3.9 | Dokumen B400 dan Monev B400 (W7) | B+Y | 1 | 4,2% | 3.8 | W6–W6 | 1 | B400 |
| 4 | Verifikasi dan validasi (B500) |  |  | 25,0% |  |  |  |  |
| 4.1.1 | Uji verifikasi A, B, G (waktu, saluran sinyal, model) | B+Y | 2 | 8,3% | 3.9 | W7–W9 | 1 | laporan T-S01…T-S13, T-S37…T-S39 |
| 4.1.2 | Uji verifikasi C–F, H, I (kendali, injeksi, operasi, fisik, kinerja di model, skenario) | B+Y | 2 | 8,3% | 4.1.1 | W10–W11 | 1 | laporan T-S14…T-S36, T-S40…T-S45 |
| 4.2 | Uji ketahanan 8 jam | Y | 1 | 2,1% | 4.1.2 | W12–W12 | 1 | log 8 jam |
| 4.3 | Validasi prototipe dengan pengguna | B | 1 | 2,1% | 4.1.2 | W12–W12 | 1 | umpan balik pengguna |
| 4.4 | Dokumen B500 dan Monev B500 (W14) | B+Y | 1 | 4,2% | 4.2, 4.3 | W13–W13 | 1 | B500 |
| 5 | Penutup |  |  | 8,3% |  |  |  |  |
| 5.1 | Makalah, poster, video, slide EE Days | B+Y | 1 | 4,2% | 4.4 | W14–W14 | 1 | bahan EE Days |
| 5.2 | Finalisasi dan tanda tangan dokumen B (W16) | B+Y | 1 | 4,2% | 5.1 | W15–W15 | 1 | B-series final |
B = Bennaya, Y = Yoga. Beban rencana 720 jam-orang (≈ 18 jam/orang/minggu selama 20 minggu; Pedoman ≥ 15). L1–L4 = libur semester 21 Des.–17 Jan. Mgg = durasi (minggu). Float (minggu) dihitung terhadap tenggat Pedoman. Bobot = jam-orang kegiatan / total.
Sumber: [45] subbab 4.2, 7.2; W1 EL4091 dihitung mulai 18 Jan. 2027
41
**Catatan pembicara:** Bagian kedua: fase verifikasi dan penutup. Jalur kritis melewati 4.1.1, 4.1.2, dan 4.4. Libur Idulfitri (W8) jatuh di tengah kegiatan 4.1.

## Slide 42
Lampiran A
Kembali:
← slide 2
← slide 4
← slide 7
← slide 23
daftar lampiran
Rincian angka model proses
| Besaran | Nilai | Cara memperoleh |
|---|---|---|
| Biaya minimum J* pada kondisi nominal (produksi tetap) | 18.219,95 USD/jam; daya poros 139,52 MW | optimasi steady state |
| Batasan aktif / derajat kebebasan tersisa | 12 / 4 | suhu LNG, 4 superheat, 3 batas daya dan tekanan, 4 batas luas penukar panas |
| Kasus gangguan yang punya optimum acuan (domain valid) | 23 dari 33; 10 kasus tidak disertakan karena tidak punya acuan pada perhitungan ini | optimasi ulang tiap kasus gangguan |
| Daerah operasi | R1: 20 kasus (4 CV SOC); R2: 3 kasus (3 CV SOC) | perbandingan batas aktif antar-kasus |
| Pengukuran untuk c = Hy | 17 | jumlah kolom matriks H |
| Rugi SOC, hanya noise ukur (23 kasus) | rerata 0,20; maks. 0,65 USD/jam | evaluasi model nonlinier, 23 kasus |
| Rugi back-off saja (error instrumen, TLNG 0,4 K) | maks. 147,9 USD/jam (0,81%) | evaluasi model nonlinier, 23 kasus |
| Rugi back-off + error ukur acak (TLNG 0,4 K) | maks. 281,4 USD/jam (1,54%) | evaluasi model nonlinier, 23 kasus |
| Konstanta waktu dan waktu tunda loop | τ 0,92–133,9 s; θ 0,28–3,97 s (8 loop: 5 suhu, 3 tekanan) | identifikasi dari uji step di simulasi |
| Kapasitas pada air laut 9 °C | ≈ 107,8%; motor PR mencapai batas mulai 104,0% | optimasi dengan laju gas dinaikkan bertahap |
Error ukur diberi nilai penuh sebesar batas akurasi tiap instrumen, dengan tanda + atau −. Tiap kasus memakai satu pola tanda; 281,4 adalah kerugian terbesar dari 23 kasus. Perhitungan ini bukan simulasi Monte Carlo, sehingga tidak memberi selang kepercayaan.
Sumber: simulasi model proses kilang; pemeriksaan modelnya ada di Lampiran AC
42
**Catatan pembicara:** Semua angka di sini hasil simulasi model proses, bukan pengukuran di kilang.
Tanda error pada besaran yang dijaga di batas proses dipilih acak dengan seed tetap, sehingga hitungannya bisa diulang.

## Slide 43
Lampiran B
Kembali:
← slide 3
← slide 5
← slide 6
← slide 9
← slide 13
daftar lampiran
Rincian hierarki kebutuhan dan asal bobot
|  | C1 | C2 | C3 | C4 | C5 | Bobot |
|---|---|---|---|---|---|---|
| C1 | 1 | 2 | 3 | 3 | 3 | 0,394 |
| C2 | 1/2 | 1 | 2 | 2 | 2 | 0,234 |
| C3 | 1/3 | 1/2 | 1 | 1 | 1 | 0,124 |
| C4 | 1/3 | 1/2 | 1 | 1 | 1 | 0,124 |
| C5 | 1/3 | 1/2 | 1 | 1 | 1 | 0,124 |
| Kriteria | Baris spesifikasi | Σ bobot N | Bobot |
|---|---|---|---|
| K1 Efek sinyal fisik dapat diukur | 10 baris | 1,840 | 0,198 |
| K2 Ketepatan waktu | 7 baris | 1,468 | 0,158 |
| K3 Akurasi model dan skenario | 8 baris | 2,562 | 0,276 |
| K4 Pengoperasian mandiri dan rekaman | 7 baris | 0,868 | 0,094 |
| K5 Fisik, daya, keselamatan | 7 baris | 1,248 | 0,135 |
| K6 Kinerja kendali di perangkat keras | 6 baris | 1,284 | 0,139 |
Matriks perbandingan berpasangan B100 (Tabel A6): λmaks 5,010, CI 0,0025, CR 0,002. C1 → N1, C2 → N3, C3 → N4, C4 → N2, C5 → N5.
Bobot kriteria = jumlah bobot kebutuhan (AHP B100) dari baris spesifikasi yang dicakup kriteria itu, lalu dinormalkan (House of Quality ringkas, hubungan 1/0). Baris batasan B100 memakai rerata bobot kebutuhan. Bila bobot hanya dihitung dari jumlah baris, A3 tetap teratas (4,22). Bobot pemilihan board (slide 16) dihitung dengan cara yang sama dari baris S yang dicakup tiap kriteria B.
Puncak hierarki: alat uji sistem kendali pada perangkat keras sungguhan N1 kinerja: steady-state error, overshoot, settling time; N2 batas: nol pelanggaran, injeksi gangguan; N3 waktu: siklus scan, latensi N4 penggunaan: status jelas, mode, BACKUP, tanpa laptop, portabel; N5 bukti: konfigurasi terekam, uji dapat diulang
Sumber: dokumen B100 Tabel A6; [40] Bab 3; [48]
43
**Catatan pembicara:** Bobot kriteria diturunkan dari bobot kebutuhan hasil AHP di B100, jadi bukan angka yang dipilih bebas oleh tim.

## Slide 44
Lampiran C
Kembali:
← slide 5
← slide 6
← slide 13
← slide 16
daftar lampiran
Rincian asal konsep dan perbandingan alternatif
| Fungsi | Pilihan (* = A3) |
|---|---|
| Tempat model kilang | PC; embedded board Linux*; mikrokontroler; FPGA |
| Tempat pengendali | sama dengan model; mikrokontroler terpisah*; PLC; PC |
| Link ukur dan perintah | perangkat lunak; digital saja; analog + digital*; 4–20 mA |
| Injeksi gangguan | perangkat lunak; panel fisik + perangkat lunak*; generator sinyal luar |
| Antarmuka pengguna | laptop; layar + tombol di enclosure*; dashboard web di ponsel* |
| Catu daya | satu adaptor + regulator; dua adaptor bersertifikat*; baterai; catu lab |
| Alt. | Asal (SCAMPER) | Kekuatan | Kelemahan |
|---|---|---|---|
| A1 | Eliminate: perangkat keras dihapus | murah, cepat diubah | tanpa perangkat keras: efek ADC, kabel, dan jitter tidak ada |
| A2 | Combine: kilang dan pengendali digabung | paling ringkas dan hemat daya | tanpa rantai sinyal; kilang dan pengendali berebut prosesor |
| A3 | acuan | error konversi analog fisik dapat diukur dan diganggu | kabel dan kalibrasi lebih banyak |
| A4 | Substitute: pengendali diganti PLC | realisme industri, I/O analog bersertifikat | gagal G2 (anggaran); c = Hy dan logika daerah lebih sulit di PLC |
| A5 | Eliminate: link analog dihapus | sederhana, tanpa kalibrasi analog | tanpa error konversi analog, hanya gangguan tingkat frame |
| Ide yang dicatat | Alasan gugur |
|---|---|
| FPGA sebagai board kilang | menulis model di HDL > 32 minggu; tim tidak punya board FPGA |
| PC + kartu DAQ | gagal G1 dan G3; harga kartu DAQ melebihi anggaran tunai |
| MATLAB/Simulink Real-Time + PC target | gagal G1, G3; lisensi |
| Model di cloud server | bergantung jaringan; latensi tidak terjamin (S05) |
| Sinyal 4–20 mA | transmitter dan receiver arus menambah biaya dan kalibrasi; dicadangkan untuk kolom Ideal |
Alternatif disusun dari matriks morfologi, lalu dengan SCAMPER memakai A3 sebagai titik awal. Pencarian paten (Google Patents, 18 Des. 2026: “hardware-in-the-loop test bench controller fault injection”): ditemukan US 10.331.804 “Apparatus and method for testing an automatic control device”, yang topiknya paling dekat. Prinsip HIL sudah umum (FAT, OTS), jadi alat ini tidak diklaim sebagai hal baru.
Sumber: [48], [40] Bab 6–7
44
**Catatan pembicara:** Slide ini menunjukkan asal tiap alternatif, ide yang gugur beserta alasannya, kekuatan dan kelemahan tiap alternatif, serta hasil pencarian paten. Alat ini tidak diklaim sebagai hal baru.

## Slide 45
Lampiran D
Kembali:
← slide 9
← slide 13
daftar lampiran
Rincian tradeoff spesifikasi
| Pasangan | Arah | Akibat | Keputusan |
|---|---|---|---|
| S39 Δt ↓ ↔ S30 daya ↑ | − | Δt lebih kecil butuh CPU lebih besar | Δt 50 ms; mode daya dipilih saat PoC |
| S01 cadangan waktu ↑ ↔ S37 akurasi model ↑ | − | model lebih rinci, hitungan lebih lambat | model dengan Δt tetap; S37 TA 5% |
| S07 error ↓ ↔ S05 latensi ↓ | − | merata-ratakan lebih banyak sampel menambah tunda | 6 sampel, filter 10 ms; latensi S05 11 ms, tunda jalur ukur ≈ 0,13 s |
| Filter fc ↓ ↔ noise ↓ ↔ tunda ↑ | − | fc kecil meredam noise tetapi menambah tunda | fc 15,9 Hz, τ 10 ms |
| S21 rentang bias ↑ ↔ S20 akurasi bias ↓ | − | rentang lebar butuh sakelar dengan resolusi lebih halus | 5 posisi, ±5% |
| S02 siklus scan ↓ ↔ S05 latensi ↓ | + | siklus scan lebih cepat juga menurunkan latensi | 100 ms, dipicu frame |
| S30 daya ↑ ↔ S36 kenaikan suhu ↑ | − | daya lebih besar menambah panas | ventilasi bawah–atas |
| S09 saluran analog ↑ ↔ anggaran ↑ | − | tiap saluran menambah DAC/ADC | 4 ukur + 2 perintah |
Sumber: [40] Bab 3; [41] Bab 4
45
**Catatan pembicara:** Daftar tradeoff antarspesifikasi dan keputusan kami untuk tiap pasangan. Tabel ini sekaligus menjadi atap House of Quality versi ringkas.

## Slide 46
Lampiran E (1/3)
Kembali:
← slide 10
← slide 20
daftar lampiran
Rincian alasan dan sumber spesifikasi
| ID | TA | Alasan | Sumber |
|---|---|---|---|
| S01 | ≤ 10% | Cadangan waktu ≥ 10× agar tenggat Δt = 50 ms tetap terpenuhi saat log dan Wi-Fi aktif. Model tetap berjalan 1:1; hasil mode dipercepat tidak dipakai sebagai bukti S02–S06 | keputusan perancangan: cadangan 10× |
| S02 | 100 ms | Tambahan tunda Ts/2 tetap kecil dibanding θ terkecil; 100 ms mudah dicapai mikrokontroler kelas prototipe | θ terkecil 0,28 s (simulasi model proses); Ts/2 = 0,05 s menambah 18% θ [6] |
| S03 | ≤ 10 ms | 10% periode: tambahan tunda ≤ 10 ms, jauh di bawah θ terkecil 280 ms | keputusan perancangan: 10% periode scan |
| S04 | 1 s | Sepersepuluh dari τc lapisan atas (≥ 10 s); tidak perlu lebih cepat | τc ≥ 10 s, Ts = τc/10 (perhitungan) |
| S05 | ≤ 100 ms | Nilai B100. Anggaran desain ≈ 11 ms sejak frame dikirim sampai perintah keluar; tunda jalur ukur total ≈ 0,13 s dihitung terpisah (slide 17) | dokumen B100, SP3 |
| S06 | ≤ 300 ms | Nilai B100. Desain: batas umur frame 200 ms diperiksa tiap 10 ms → ≤ 220 ms | dokumen B100, SP5 |
| S07 | ≤ 1% rentang | Anggaran desain ≈ 0,11% (0,16% termasuk ketidakpastian multimeter); TA 1% memberi cadangan ≈ 9× (≈ 6×) untuk prototipe di meja kerja | Ideal: setingkat akurasi acuan transmitter tekanan industri, 0,04% [35]; TA: nilai rancangan |
| S08 | ≤ 0,05% rentang | 0,05% ≈ 11 bit pada rentang 3,0 V; dibatasi kode DAC, bukan ADC 16 bit | DAC 0,81 mV/kode [31], ADC 0,125 mV/kode [30] |
| S09 | ≥ 4 | Empat sinyal dengan kerugian terbesar per 1% error rentang (shadow price × 1% rentang; slide 35); sisanya lewat link digital | Ideal: semua 14 sinyal batas |
| S10 | ≥ 2 | Satu loop suhu utama dan satu valve rasio sudah cukup menunjukkan efek konversi perintah | Ideal: semua ≈ 16 perintah |
| S11 | 31 | Jumlah ditetapkan oleh struktur kendali yang diuji, bukan pilihan alat | 17 pengukuran SOC + 14 sinyal batas |
| S12 | ≤ 0,1% | ≤ 1 frame per 100 s; BACKUP baru aktif setelah 2 frame berturut-turut hilang (200 ms) | keputusan perancangan: di bawah 2 frame |
| S13 | ≤ 1% rentang | Rantainya sama dengan S07, arahnya terbalik | sama dengan S07 |
| S14 | ≤ 15% | PI disetel dengan SIMC pada model orde-1 + tunda; overshoot kecil tetapi tidak nol [6]. TA longgar karena error model ±20% (S38) | nilai rancangan dari toleransi S38 |
| S15 | ≤ 120% | Perangkat keras boleh memperlambat loop paling banyak 20%, setara toleransi S38 | mengikuti toleransi S38 |
Sumber: lihat kolom Sumber; “keputusan perancangan” = nilai yang ditetapkan tim dengan alasan di kolom Alasan
46
**Catatan pembicara:** Setiap angka punya alasan. Kolom Sumber membedakan pustaka, simulasi, dan keputusan perancangan.

## Slide 47
Lampiran E (2/3)
Kembali:
← slide 10
← slide 20
daftar lampiran
Rincian alasan dan sumber spesifikasi
| ID | TA | Alasan | Sumber |
|---|---|---|---|
| S16 | ≤ 3 s | 3 siklus lapisan setpoint (S04) | tiga siklus S04; daerah R1/R2 dari simulasi model proses |
| S17 | ≤ 1 | Ada deadband pada aturan daerah; satu kejadian per jam masih mudah dilacak di log | keputusan perancangan |
| S18 | ≤ 1% rentang | PI mengikuti keluaran yang sedang dipakai (tracking); sisanya hanya kuantisasi dan satu siklus scan | dokumen B100, SP5; batas mengikuti S07 |
| S19 | ≥ 4 | Empat jenis kesalahan perangkat yang paling sering disebut di dokumen B100 Tabel 8 | dokumen B100 Tabel 8; Ideal menambah nilai beku dan tunda |
| S20 | ±1% rentang | Bias diukur di saluran yang sama, jadi ketelitiannya sama dengan S07 | sama dengan S07 |
| S21 | ±5% rentang | ±5% = error sensor terbesar di B100; setara ±150 mV pada 0–3,0 V | TA: dokumen B100 ±5%; Ideal: sasaran pengembangan |
| S22 | ≤ 5 menit | Struktur kendali berganti antar-uji; board tidak diprogram ulang | keputusan perancangan |
| S23 | ≤ 120 s | TA dibuat longgar karena waktu boot Linux board kilang baru diukur di PoC | keputusan perancangan; diukur di PoC |
| S24 | ≤ 1 s | Nilai B100 | dokumen B100, SP4 |
| S25 | 5 dari 5 | Uji dapat diulang dari rekaman saja | dokumen B100, SP6 |
| S26 | ≤ 1% rentang | = S07: selisih antarpercobaan tidak boleh melebihi error saluran | dokumen B100, SP6; batas mengikuti S07 |
| S27 | ≤ 1% | Hitungan di board memakai float32; 1% cukup untuk membandingkan dua uji | keputusan perancangan |
| S28 | ≤ 15 menit | Cukup dipasang di awal sesi lab atau sidang | keputusan perancangan |
| S29 | ≥ 8 jam | Satu hari kerja lab; 8 jam adalah demonstrasi, bukan bukti keandalan statistik | keputusan perancangan: satu hari kerja lab |
| S30 | ≤ 30 W | Satu adaptor setara laptop; board kilang mode 25 W ditambah sisi pengendali ≤ 1,3 W | keputusan perancangan; board kilang 7–25 W [33] |
Sumber: lihat kolom Sumber; “keputusan perancangan” = nilai yang ditetapkan tim dengan alasan di kolom Alasan
47
**Catatan pembicara:** Setiap angka punya alasan. Kolom Sumber membedakan pustaka, simulasi, dan keputusan perancangan.

## Slide 48
Lampiran E (3/3)
Kembali:
← slide 10
← slide 20
daftar lampiran
Rincian alasan dan sumber spesifikasi
| ID | TA | Alasan | Sumber |
|---|---|---|---|
| S31 | ≤ 35 × 25 × 12 cm | Muat di meja kerja dan dibawa satu orang | keputusan perancangan: muat di satu meja lab |
| S32 | ≤ 2,5 kg | Portabel: dapat dibawa satu orang ke lab atau ruang sidang | keputusan perancangan: dibawa satu orang |
| S33 | ≤ 2 | Adaptor bersertifikat tetap di luar enclosure | dokumen B100, batasan tegangan rendah |
| S34 | ≤ 20 V DC | Jauh di bawah batas ELV; adaptor 19 V ±5% = 19,95 V | ELV ≤ 120 V DC [42]; dokumen B100 |
| S35 | 20–30 °C | Ruang lab ber-AC di Bandung; Ideal untuk ruang tanpa AC | kondisi ruang uji |
| S36 | ≤ 15 K | Enclosure tertutup rapat diperkirakan +29 K; dengan ventilasi bawah–atas saja ≈ 18 K; ≤ 10 K perlu kipas board kilang ikut membuang udara keluar | perhitungan termal [39] |
| S37 | ≤ 5% rentang | Efek rantai sinyal diukur sebagai selisih dua uji pada model yang sama, sehingga error model terhadap acuan tidak ikut terhitung dalam selisih itu untuk perubahan kecil (pendekatan linear). Karena itu, batas TA dibuat 5% | keputusan perancangan |
| S38 | ±20% | ±20% adalah akurasi yang lazim untuk identifikasi orde-1 + tunda dari uji step; SIMC tetap stabil pada error model itu [6] | τ 0,92–133,9 s dan θ 0,28–3,97 s dari simulasi model proses |
| S39 | ≤ 50 ms | Δt ≤ separuh periode scan 100 ms (S02) dan ≤ θ terkecil/5 (0,28 s → 56 ms); pengendali tidak merasakan diskretisasi model. Ideal 10 ms: 10 hitungan per siklus scan | turunan dari S02 dan θ terkecil 0,28 s |
| S40 | ≤ 1% rentang | Error ukur langsung menjadi steady-state error; batasnya sama dengan S07 | = S07 [4] |
| S41 | 0 | Syarat gugur B100. Saat ada injeksi, pelanggaran batas adalah hasil ukur, bukan kegagalan alat | dokumen B100, SP2 (syarat gugur) |
| S42 | ≥ 95% | Pengendali menurunkan laju gas sampai semua batas terpenuhi; batas 95% memberi ruang selisih ≤ 5% akibat back-off | kapasitas ≈ 107,8% pada 9 °C dari simulasi model proses; 110% dari dokumen B100 |
| S43 | 6–9 °C | Rentang yang punya optimum acuan di model proses | skenario uji; batas bawah dari simulasi model proses |
| S44 | 100–103% | Bagian himpunan gangguan yang punya optimum acuan; uji overload 110% ada di S42 | himpunan gangguan ±3%, sisi −3% tanpa acuan; Ideal dari dokumen B100 |
| S45 | ±0,002 | Rentang himpunan gangguan simulasi | himpunan gangguan simulasi |
Sumber: lihat kolom Sumber; “keputusan perancangan” = nilai yang ditetapkan tim dengan alasan di kolom Alasan
48
**Catatan pembicara:** Setiap angka punya alasan. Kolom Sumber membedakan pustaka, simulasi, dan keputusan perancangan.

## Slide 49
Lampiran F (1/3)
Kembali:
← slide 11
← slide 20
daftar lampiran
Rincian prosedur verifikasi spesifikasi
| ID | Prosedur | Alat | Lulus bila | Jumlah percobaan |
|---|---|---|---|---|
| S01 | jalankan 1 jam waktu kilang pada beban penuh (log, Wi-Fi, injeksi aktif); ukur waktu hitung tiap Δt | pin uji + logic analyzer | persentil 99 di bawah batas | 1 |
| S02 | ukur selang antar-scan selama 1 jam | pin uji + logic analyzer | rerata dalam ±1% nominal | 1 |
| S03 | data S02 | logic analyzer 24 MHz [38] | persentil 99 di bawah batas | 1 |
| S04 | ukur selang pembaruan setpoint selama 1 jam | logic analyzer | rerata dalam ±1%, jitter seperti S03 | 1 |
| S05 | selisih timestamp frame ukur terakhir dan perintah pertama, 1 jam | logic analyzer | maksimum di bawah batas | 1 |
| S06 | kabel putus, frame rusak, frame terlambat; 30 kali tiap jenis | logic analyzer | semua di bawah batas | 30 tiap jenis |
| S07 | 11 titik 0–100% rentang tiap saluran; bandingkan nilai kirim dan nilai baca | multimeter 4½ digit + log | semua titik di bawah batas | 11 titik × 4 saluran |
| S08 | naikkan nilai kirim satu kode; catat perubahan terkecil yang terbaca | log kode ADC 10 Hz + skrip | perubahan terbaca ≤ batas | 4 |
| S09 | uji tiap saluran dengan prosedur S07 | daftar sinyal + log | jumlah yang lulus S07 ≥ batas | 4 |
| S10 | uji tiap saluran dengan prosedur S13 | daftar sinyal + log | jumlah yang lulus S13 ≥ batas | 2 |
| S11 | periksa isi tiap frame terhadap daftar sinyal | log + skrip | 31 dari 31 | 1 |
| S12 | periksa nomor urut dan CRC ≥ 36.000 frame (1 jam, 10 Hz) | log + skrip | di bawah batas | ≥ 36.000 frame |
| S13 | 11 titik 0–100% tiap saluran perintah | multimeter 4½ digit + log | semua titik di bawah batas | 11 titik × 2 saluran |
| S14 | step setpoint 5% rentang pada 5 loop suhu, diulang 3 kali | log CV 10 Hz + skrip | semua loop di bawah batas | 5 loop × 3 |
| S15 | step yang sama dengan S14, di alat uji dan di simulasi acuan | log CV + skrip | semua loop di bawah batas | 5 loop × 3 |
Sumber: [49]; kondisi umum: suhu ruang 20–30 °C, catu nominal, warm-up 15 menit, tanpa injeksi gangguan sinyal, mode AUTO
49
**Catatan pembicara:** Satu baris uji untuk tiap spesifikasi: prosedur, alat, syarat lulus, dan jumlah percobaan. Contoh kasus uji T-S07: tujuannya mengukur error saluran, prosedurnya 11 titik ukur, dan lulus bila semua titik ≤ 1%.

## Slide 50
Lampiran F (2/3)
Kembali:
← slide 11
← slide 20
daftar lampiran
Rincian prosedur verifikasi spesifikasi
| ID | Prosedur | Alat | Lulus bila | Jumlah percobaan |
|---|---|---|---|---|
| S16 | skenario yang melintasi batas daerah R1–R2, 10 kali | log mode dan daerah | 10 dari 10 di bawah batas | 10 |
| S17 | 8 jam pada titik dekat batas daerah, noise ukur nominal | log daerah 10 Hz + skrip | di bawah batas | 8 jam |
| S18 | 30 kali pindah mode tiap arah | log perintah 10 Hz + skrip | semua di bawah batas | 30 tiap arah |
| S19 | suntikkan tiap jenis satu kali dan periksa jejaknya di log | log peristiwa + daftar periksa | semua jenis tercatat | 4 |
| S20 | 5 nilai bias; bandingkan nilai yang disetel dengan selisih bacaan | multimeter + log | semua di dalam batas | 5 |
| S21 | setel ke kedua ujung, ukur | multimeter | kedua ujung tercapai tanpa saturasi | 2 |
| S22 | muat file baru; ukur waktu sampai uji pertama berjalan, 5 kali | stopwatch | 5 dari 5 di bawah batas | 5 |
| S23 | nyalakan dari mati, 10 kali | stopwatch | 10 dari 10 di bawah batas | 10 |
| S24 | ubah mode; ukur jeda ke tampilan, 30 kali | logic analyzer | semua di bawah batas | 30 |
| S25 | audit isi log tiap uji terhadap 5 isian wajib | skrip audit log | 5 dari 5 pada semua uji | semua uji |
| S26 | jalankan 3 skenario, masing-masing 3 kali, dengan seed noise tercatat | log + skrip | semua di bawah batas | 3 skenario × 3 |
| S27 | hitung ulang steady-state error, overshoot, dan J dari log dengan skrip terpisah | log + skrip | semua uji di bawah batas | semua uji |
| S28 | 3 orang luar tim mengikuti kartu petunjuk | stopwatch | 3 dari 3 di bawah batas | 3 |
| S29 | satu sesi tanpa henti dengan skenario berganti-ganti, log suhu board 1 Hz | log + skrip | nol kejadian | 1 |
| S30 | ukur V × I tiap masukan DC saat boot, uji penuh, dan Wi-Fi aktif, 1 jam | meter daya DC | maksimum di bawah batas | 1 |
Sumber: [49]; kondisi umum: suhu ruang 20–30 °C, catu nominal, warm-up 15 menit, tanpa injeksi gangguan sinyal, mode AUTO
50
**Catatan pembicara:** Satu baris uji untuk tiap spesifikasi: prosedur, alat, syarat lulus, dan jumlah percobaan. Contoh kasus uji T-S07: tujuannya mengukur error saluran, prosedurnya 11 titik ukur, dan lulus bila semua titik ≤ 1%.

## Slide 51
Lampiran F (3/3)
Kembali:
← slide 11
← slide 20
daftar lampiran
Rincian prosedur verifikasi spesifikasi
| ID | Prosedur | Alat | Lulus bila | Jumlah percobaan |
|---|---|---|---|---|
| S31 | ukur enclosure tertutup | jangka sorong | ketiga sisi di bawah batas | 1 |
| S32 | timbang | timbangan digital | di bawah batas | 1 |
| S33 | inspeksi + multimeter | inspeksi | jumlah ≤ batas, alat berjalan 1 jam | 1 |
| S34 | ukur semua titik di dalam enclosure | multimeter | semua ≤ batas | 1 |
| S35 | uji fungsi singkat pada kedua ujung rentang | termometer ruang + log | fungsi lulus pada kedua ujung | 2 |
| S36 | 1 jam pada mode daya tertinggi, enclosure tertutup | termokopel + log suhu board | di bawah batas | 1 |
| S37 | 10 titik gangguan valid dari S43–S45; bandingkan nilai steady state model dengan titik acuan | log model 10 Hz + titik acuan + skrip | 10 dari 10 titik di bawah batas | 10 |
| S38 | uji step loop terbuka pada 8 loop; cocokkan ke model orde-1 + tunda | log model + skrip identifikasi | 8 dari 8 loop di dalam batas | 8 |
| S39 | catat timestamp tiap Δt selama 1 jam; konvergensi: ulangi dengan Δt 25 dan 12,5 ms, selisih CV ≤ 0,5% rentang | pin uji + logic analyzer | persentil 99 di bawah batas | 1 |
| S40 | rerata 60 s setelah steady state, tiap loop | log nilai proses + skrip | semua loop di bawah batas | 5 loop × 3 |
| S41 | periksa tiap sampel 10 Hz terhadap batas, 3 skenario × 30 menit | log model + skrip | nol sampel | 3 skenario × 30 menit |
| S42 | permintaan 110% nominal (uji overload, ditetapkan tim di B100) pada air laut 8–9 °C; 3 kali | log model | laju tercapai ≥ batas dan S41 = 0 | 3 |
| S43 | skenario pada kedua ujung dan tengah rentang | log model 10 Hz + skrip | kinerja kendali terhitung pada semua titik | 3 |
| S44 | skenario pada kedua ujung rentang | log model 10 Hz + skrip | kinerja kendali terhitung pada semua titik | 2 |
| S45 | skenario pada kedua ujung rentang | log model 10 Hz + skrip | kinerja kendali terhitung | 2 |
Sumber: [49]; kondisi umum: suhu ruang 20–30 °C, catu nominal, warm-up 15 menit, tanpa injeksi gangguan sinyal, mode AUTO
51
**Catatan pembicara:** Satu baris uji untuk tiap spesifikasi: prosedur, alat, syarat lulus, dan jumlah percobaan. Contoh kasus uji T-S07: tujuannya mengukur error saluran, prosedurnya 11 titik ukur, dan lulus bila semua titik ≤ 1%.

## Slide 52
Lampiran G
Kembali:
← slide 15
← slide 17
← slide 22
daftar lampiran
Rincian analisis mode kegagalan (DFMEA)
| Modul | Mode gagal | Efek | S | O | D | RPN | Pengendalian / tindakan |
|---|---|---|---|---|---|---|---|
| M2 | hitungan model melewati tenggat | kerugian dan respons salah | 8 | 4 | 3 | 96 | pin uji TP1, log tenggat, S01 |
| M4 | drift error DAC/ADC | CV salah, steady-state error | 7 | 4 | 5 | 140 | kalibrasi tiap sesi, control chart offset |
| M4 | AI putus tetapi bacaan masih di dalam rentang | pengendali memakai nilai salah | 8 | 3 | 6 | 144 | resistor pull-up 100 kΩ ke 3,3 V: kabel putus terbaca ≈ 3,3 V, di atas rentang 0–3,0 V; uji kabel putus |
| M3 | frame rusak atau diulang | perintah dari data lama | 7 | 3 | 3 | 63 | CRC, nomor urut, batas umur 200 ms |
| M3 | konfigurasi salah atau usang | struktur salah diuji | 7 | 3 | 3 | 63 | hash di layar; AUTO ditolak bila hash beda |
| M6 | 19 V masuk ke rail 5 V | board pengendali rusak | 9 | 2 | 3 | 54 | konektor beda jenis, polyfuse, cek kontinuitas |
| M2 | kartu memori penuh atau rusak | log hilang | 6 | 3 | 4 | 72 | cek ruang saat nyala; S29 |
| M5 | sakelar gangguan tertinggal aktif | hasil uji tanpa injeksi tercemar | 5 | 4 | 4 | 80 | status sakelar di layar dan log |
S = keparahan (severity), O = kemungkinan terjadi (occurrence), D = sulitnya terdeteksi (detection), skala 1–10. Untuk S ≥ 8, tindakan tetap diambil walau RPN rendah. Nilai ditinjau ulang setelah PoC.
Sumber: [40] Bab 14; nilai S/O/D menurut penilaian tim
52
**Catatan pembicara:** DFMEA ini membahas kegagalan pada desain alat itu sendiri. Panel gangguan dibahas terpisah, karena gangguannya disuntikkan dengan sengaja.

## Slide 53
Lampiran H (1/2)
Kembali:
← slide 14
← slide 16
← slide 17
← slide 19
daftar lampiran
Diagram blok M4/M5, tata letak, dan termal
Saluran ukur: MCP4725, satu modul per sinyal (0x60/0x61, referensi VDD 3,3 V) → op-amp rail-to-rail sebagai voltage follower → konektor → kabel twisted pair 1 m → R 1 kΩ / C 10 µF → ADS1115 (0x48, ±4,096 V, 250 SPS) Saluran perintah: arah sebaliknya; DAC di board pengendali, ADC di board kilang Kabel putus: sakelar seri + pull-up 100 kΩ ke 3,3 V, terbaca ≈ 3,3 V. Dengan C 10 µF, ambang 3,0 V tercapai sekitar 1,8 s; nilai pull-up dan C disetel di PoC agar memenuhi S06 (≤ 300 ms). Pembagi 1 kΩ / 100 kΩ linear, efeknya hilang saat kalibrasi Bias: sakelar putar 5 posisi dengan pembagi resistor tetap, ditambahkan oleh penguat penjumlah op-amp non-inverting setelah DAC (tanpa potensiometer); tanpa catu negatif, bias negatif diuji pada titik operasi ≥ 0,15 V PCB dua lapis: lapisan bawah ground plane; bagian analog dan digital dipisah; kapasitor 100 nF di tiap IC; jalur I2C/UART dijauhkan dari input analog Grounding: star ground (satu titik) di PCB sisi pengendali; ground 19 V dan 5 V hanya bertemu di titik itu; kedua adaptor tidak membentuk ground loop
| Perhitungan termal | Hasil |
|---|---|
| Luas A = 2(0,25 × 0,19 + 0,25 × 0,08 + 0,19 × 0,08) | 0,165 m² |
| Kerapatan daya maks. 26,0 W / A | 158 W/m² |
| Casing plastik tertutup, h ≈ 5,5 W/m²K | ΔT ≈ 29 K |
| Debit udara V = P / (ρ c ΔT), ΔT 10 K, ρ Bandung 1,09 | 8,6 m³/jam |
| Lubang masuk dan keluar | ≈ 35 cm² tiap sisi |
Ruang bebas di atas board kilang: 47 mm di dalam enclosure (80 − 21 = 59 mm bila dihitung dari tinggi luar). h ≈ 5,5 W/m²K adalah nilai lazim konveksi alami [39]; diperiksa lewat uji S36. Bahan casing: ABS 3 mm (ringan, tembus Wi-Fi, mudah dibor). Aluminium lebih baik untuk pelindung EMI dan membuang panas, tetapi menghalangi Wi-Fi dan lebih berat (S32). Kaki 10 mm sudah cukup untuk lubang masuk 35 cm² di samping-bawah; tinggi total 90 mm (S31 ≤ 120 mm). Gambar enclosure dan template bor panel depan: slide 54. Skematik rinci dan file gerber dibuat di B400 (WBS 3.1).
tampak atas, 250 × 190 mm
udara keluar (atas)
ESP32
board kilang
PCB ADC/DAC
PCB panel (tegak)
panel depan: layar OLED, tombol, panel gangguan
Sumber: [30], [31], [39] Bab 5–6
53
**Catatan pembicara:** Diagram blok dan perhitungan termal. Skematik rinci dibuat di B400.

## Slide 54
Lampiran H (2/2)
Kembali:
← slide 16
← slide 19
daftar lampiran
Enclosure, panel depan, dan ventilasi
[Gambar: Gambar urai enclosure alat uji]
[Gambar: Tata letak panel depan alat uji, ukuran dalam milimeter]
Ukuran. 250 × 190 × 80 mm + kaki karet 10 mm, ABS 3 mm, IP20 (S31 TA ≤ 350 × 250 × 120). Massa ≈ 1,11 kg (S32 ≤ 2,5 kg). Tata letak. Board kilang di belakang-kanan (sisi udara keluar). PCB M4 100 × 100 mm datar di depan-kiri, 29 mm dari board kilang. PCB M5 140 × 71 mm tegak di belakang sakelar panel gangguan, 58 mm dari board kilang. ESP32 di belakang-kiri. Ruang bebas. 47 mm dari atas board kilang ke tutup (lantai 3 + dudukan 6 + board 21; tutup 3). Dari tinggi luar: 80 − 21 = 59 mm. Syarat ≥ 15 mm. Termal. Konveksi alami lewat lubang saja: suhu naik ≈ 18 K, di atas S36 TA 15 K. Debit 8,6 m³/jam untuk ΔT 10 K bergantung pada kipas board kilang; arah aliran diperiksa di uji S36. Ventilasi Ø5 mm, pitch 8 mm. Masuk 180 lubang = 35,3 cm² (lantai 16 × 7, dinding samping bawah 2 × 17 × 2). Keluar 180 lubang = 35,3 cm² (tutup 13 × 10 di atas board kilang, dinding belakang atas 25 × 2).
Exploded view. Tutup, panel depan, dan board dilepas; PCB digambar sebagai kotak hijau. Biru = udara masuk, merah = keluar; garis tepi hijau di atas M2 = ruang bebas 15 mm di atas kipas. Konektor berkunci, jenisnya berbeda-beda. Belakang: J1 19 V DC barrel (M2), J2 5 V USB-C (M3). Kanan: J3 analog 12 kawat (6 sinyal + 6 return), J4 UART 4 pin (TX, RX, 2 × GND) terpisah.
Sumber: [34], [39] Bab 5–6, [43]; BOM; ukuran lubang komponen adalah nilai rancangan, diukur dengan jangka sorong sebelum mengebor
54
**Catatan pembicara:** Bentuk fisik alat: enclosure 250 × 190 × 80 mm, tata letak di dalamnya, dan panel depan berlubang dengan datum di kiri-bawah.

## Slide 55
Lampiran I
Kembali:
← slide 2
← slide 7
← slide 12
daftar lampiran
Keterangan mengenai alur data kilang dan pembanding
Instrumen lapangan
ditiru oleh
Board kilang
Transmitter di lapangan mengirim sinyal 4–20 mA, HART, atau fieldbus ke kartu I/O DCS. Operator training simulator (OTS) dan factory acceptance test (FAT) memakai prinsip yang sama: kilang virtual dihubungkan ke pengendali sungguhan.
Pengendali DCS
ditiru oleh
Board pengendali
Layar operator dan historian
ditiru oleh
Layar, ponsel, log
| Pembanding | I/O analog fisik | Menjalankan struktur SOC | Keterbatasan untuk masalah ini | Sumber |
|---|---|---|---|---|
| Simulasi software-in-the-loop di PC | tidak | ya | error ADC, kabel, dan jitter tidak ikut | simulasi model proses |
| Studi SOC kilang LNG (simulasi) | tidak | ya | komposisi refrigeran tetap; tanpa perangkat kendali fisik | [17], [19] |
| Rig HIL komersial (dSPACE, Speedgoat, OPAL-RT) | ya, kelas industri | ya, dengan pemrograman | di luar anggaran tunai | informasi produk; harga tidak dipublikasikan |
| PLC + simulator FAT | ya | terbatas (c = Hy, daerah) | gugur G2 (anggaran) | perbandingan arsitektur (slide 13) |
| Alat uji ini | 4 ukur + 2 perintah | ya (file D3) | prototipe TA, saluran terbatas | S09, S10 |
Kesimpulan: dari pembanding yang kami periksa, tidak ada yang menguji struktur SOC kilang MFC pada perangkat kendali fisik dengan anggaran setingkat TA. Ini sebatas hasil penelusuran kami, bukan klaim kebaruan.
Sumber: lihat kolom Sumber; contoh alat uji HIL di penelitian lain ada di Lampiran AG
55
**Catatan pembicara:** Pembanding ini hanya konteks. Angka kolom TA tidak dinaikkan ke kelas industri.

## Slide 56
Lampiran J
Kembali:
← slide 4
← slide 18
← slide 21
← slide 23
daftar lampiran
Rincian biaya pengembangan dan aliran nilai
| Aktivitas (WBS) | Pemicu biaya | Jam | Biaya |
|---|---|---|---|
| 1 Dokumen dan validasi | jam kerja | 75 | Rp3.750.000 |
| 2 Proof of Concept (PoC) | jam kerja | 90 | Rp4.500.000 |
| 3 Prototipe (B400) | jam kerja | 315 | Rp15.750.000 |
| 4 Verifikasi dan validasi (B500) | jam kerja | 180 | Rp9.000.000 |
| 5 Penutup | jam kerja | 60 | Rp3.000.000 |
| Total tenaga kerja (NRE) |  | 720 | Rp36.000.000 |
Aliran nilai Tim → peneliti pengguna: produk (alat uji) + informasi (log, indeks kinerja) Pengguna → tim: informasi (struktur kendali, umpan balik validasi) Pemasok → tim: produk (modul, PCB); tim → pemasok: uang Prodi dan penilai ↔ tim: informasi (spesifikasi, penilaian); Prodi menyediakan ruang dan alat ukur
B300 Lampiran D mengutip biaya pengembangan B100: Rp37,41 juta. Tabel ini merinci jam kerja WBS B300–B500 dengan tarif yang sama.
Sumber: dokumen B100; tarif tenaga kerja ditetapkan Rp50.000/jam; WBS
56
**Catatan pembicara:** Biaya pengembangan per aktivitas, dihitung dengan tarif Rp50.000/jam yang ditetapkan di B100, ditambah peta aliran nilai sederhana. Tidak ada angka penjualan.

## Slide 57
Lampiran K
Kembali:
← slide 7
← slide 12
← slide 14
daftar lampiran
Rincian antarmuka komunikasi digital (ICD)
| Field | Ukuran | Isi |
|---|---|---|
| Awal frame | 2 B | 0xAA 0x55 |
| Nomor urut | 1 B | 0–255, berputar; nomor yang melompat atau terulang = tidak valid |
| Jenis | 1 B | D1 ukur, D2 perintah, D3 konfigurasi, D4 log |
| Panjang | 1 B | jumlah byte data |
| Data | ≤ 112 B | float32 little-endian, urutan sesuai daftar sinyal; D3 dipotong per 112 B |
| CRC | 2 B | CRC-16/CCITT (polinomial 0x1021, awal 0xFFFF) |
Lapisan fisik: UART TTL 3,3 V, full duplex (TX dan RX terpisah), 460,8 kbaud 8N1; kabel twisted pair 1 m, tiap jalur berpasangan dengan GND; tanpa transceiver karena kabel hanya 1 m dan kedua board berbagi star ground. Untuk kabel panjang di luar meja kerja, RS-485 adalah pilihan Ideal. Waktu: D1 120 B = 2,6 ms, D2 68 B = 1,5 ms, beban tiap arah ≈ 3% pada 10 Hz. Frame berumur > 200 ms dianggap kedaluwarsa. Pemetaan 31 sinyal ukur (17 masuk ke H) dan ≈ 16 perintah mengikuti daftar sinyal; versi ICD dicatat di hash D3.
Sumber: [39] Bab 6; perhitungan rancangan
57
**Catatan pembicara:** ICD ini cukup rinci sehingga dua orang bisa menulis software di kedua sisi secara terpisah.

## Slide 58
Lampiran L
Kembali:
← slide 3
← slide 24
daftar lampiran
Rincian dokumen, bimbingan, dan lisensi
| Dokumen | Tanggal | Isi dan status |
|---|---|---|
| B100 | 30 Okt. 2026 | proposal; ditandatangani |
| B200 | 20 Des. 2026 | spesifikasi; ditandatangani |
| B300 | 20 Des. 2026 | desain; ditandatangani |
| Perangkat lunak | Lisensi |
|---|---|
| CasADi 3.8.2 | LGPL-3.0+ (PyPI) |
| IPOPT | EPL-2.0 (halaman proyek) |
| ESP-IDF / FreeRTOS | Apache-2.0 / MIT |
| Tanggal | Dokumen | Dengan | Hasil |
|---|---|---|---|
| 27 Nov. 2026 | B200 | pembimbing industri | lingkup P&ID dan model |
| 28 Nov. 2026 | B200 | pembimbing industri | batas produk dan aliran make-up |
| 4 Des. 2026 | B200/B300 | pembimbing industri | air laut sebagai gangguan; format per peralatan |
| 17 Des. 2026 | B200/B300 | pembimbing akademik dan dosen | presentasi B200 dan B300; bentuk alat uji |
| 20 Des. 2026 | B200/B300 | pembimbing industri | tanggapan atas alat uji |
Manifest rilis tiap uji: versi program, versi model proses, file model, firmware, BOM/skematik, skrip, log, checksum. Logbook kegiatan diisi tiap pertemuan dan dilengkapi sebelum tiap Monev (Pedoman 4.1); Pedoman meminta ≥ 3 bimbingan per dokumen. Etika: nilai rancangan, hasil hitungan, dan hasil ukur ditulis terpisah.
B100 menjadi dasar B200 dan B300: model kilang virtual dan pengendali fisiknya dirinci di B300 menjadi dua embedded board.
Sumber: [45] subbab 4.1, 6.1; [50]
58
**Catatan pembicara:** Persetujuan dokumen mengikuti Pedoman 6.1. Lembar tanda tangan ada di dokumen B200 dan B300.

## Slide 59
Lampiran M
Kembali:
← slide 24
daftar lampiran
Daftar singkatan
| Singkatan | Arti |
|---|---|
| ADC / DAC | konverter analog ke digital / digital ke analog |
| AHP | analytic hierarchy process, pembobotan berpasangan |
| AI / AO | masukan analog / keluaran analog |
| back-off | jarak aman setpoint dari batas proses |
| BOM | bill of materials, daftar komponen |
| bts | batasan B100 (kolom N pada register) |
| c = Hy | gabungan pengukuran y dengan matriks H |
| CR | consistency ratio, kekonsistenan AHP |
| CRC | kode pemeriksa data rusak |
| CV / MV | variabel terkendali / variabel manipulasi |
| D1–D4 | jenis frame data digital |
| DCS | distributed control system |
| DFMEA | analisis mode kegagalan desain |
| EMI / ESD | gangguan elektromagnetik / listrik statis |
| ELV | extra-low voltage, tegangan ekstra-rendah |
| FAT / OTS | uji terima pabrik / simulator pelatihan operator |
| Singkatan | Arti |
|---|---|
| FF-1/2/3 | kendali rasio make-up refrigeran |
| HIL | hardware-in-the-loop |
| HSE | kesehatan, keselamatan, dan lingkungan |
| I2C / UART | jalur komunikasi digital antarkomponen |
| ICD | interface control document |
| INL / DNL | ketidaklinearan konverter |
| IP20 | tingkat perlindungan enclosure |
| J, J* | biaya operasi, biaya terendah |
| LSB | satu tingkat kode konverter |
| L1–L4 | minggu libur semester |
| MFC | mixed fluid cascade |
| MPC | model predictive control |
| P&ID | diagram pipa dan instrumen |
| PCB | printed circuit board |
| PI | pengendali proporsional-integral |
| PLC | programmable logic controller |
| Singkatan | Arti |
|---|---|
| PoC | proof of concept |
| PR / LR / SR | siklus precooling / liquefaction / subcooling |
| RC | filter resistor-kapasitor |
| RGA | relative gain array |
| RTO | real-time optimization |
| SIMC | aturan penyetelan PI dari Skogestad |
| SMD | komponen tempel permukaan |
| SOC | self-optimizing control |
| superheat | selisih suhu uap di atas titik jenuh |
| TA | tugas akhir; kolom TA = batas uji |
| TLNG | suhu LNG keluar penukar panas terakhir |
| TRL | technology readiness level |
| W1–W16 | minggu kuliah semester EL4091 |
| WBS | work breakdown structure |
| cs | setpoint untuk c |
| pc1–pc3 | tiga loop tekanan di board kilang |
| DFD | data flow diagram, diagram aliran data |
59
**Catatan pembicara:** Istilah dan singkatan yang dipakai di slide dijelaskan di tabel ini.

## Slide 60
Lampiran N (1/3)
Kembali:
← slide 24
daftar lampiran
Referensi
Optimasi dan kendali proses [1]  S. Skogestad, “Plantwide control: the search for the self-optimizing control structure,” J. Process Control 10(5), 2000, hlm. 487–507. [2]  I. J. Halvorsen, S. Skogestad, J. C. Morud, V. Alstad, “Optimal selection of controlled variables,” Ind. Eng. Chem. Res. 42(14), 2003, hlm. 3273–3284. [3]  S. Skogestad, “Control structure design for complete chemical plants,” Comput. Chem. Eng. 28, 2004, hlm. 219–234. [4]  V. Alstad, S. Skogestad, E. S. Hori, “Optimal measurement combinations as controlled variables,” J. Process Control 19, 2009, hlm. 138–148. [5]  M. G. Jacobsen dan S. Skogestad, “Active constraint regions for optimal operation of chemical processes,” Ind. Eng. Chem. Res. 50, 2011, hlm. 11226–11236. [6]  S. Skogestad, “Simple analytic rules for model reduction and PID controller tuning,” J. Process Control 13, 2003, hlm. 291–309. [7]  M. S. Govatsmark dan S. Skogestad, “Selection of controlled variables and robust setpoints,” Ind. Eng. Chem. Res. 44, 2005, hlm. 2207–2217. [8]  D. Krishnamoorthy dan S. Skogestad, “Real-time optimization as a feedback control problem – a review,” Comput. Chem. Eng. 161, 2022, 107723. [9]  J. Jäschke, Y. Cao, V. Kariwala, “Self-optimizing control – a survey,” Annual Reviews in Control 43, 2017, hlm. 199–223. [10]  V. S. Devarakonda, W. Sun, X. Tang, Y. Tian, “Recent advances in reinforcement learning for chemical process control,” Processes 13, 2025, 1791. [11]  K. J. Åström dan R. M. Murray, Feedback Systems, ed. 2, Princeton University Press, 2021, Bab 11. Pengujian perangkat kendali [12]  M. Short, F. Abugchem, U. Abrar, “Dependable control for wireless distributed control systems,” Electronics 4(4), 2015, hlm. 857–878. [13]  Q. Gao, Y. Chang, Z. Xiao, X. Yu, “Monitoring of distillation column based on indiscernibility dynamic kernel PCA,” Math. Probl. Eng., 2016, artikel 9567967. [14]  J. Li dkk., “Development of a hardware-in-the-loop (HIL) simulation system for a large-scale helium refrigerator,” IOP Conf. Ser.: Mater. Sci. Eng. 1327, 2025, 012010. [15]  O. Haggag dkk., “Hardware-in-the-loop testing of control of a precooled desiccant air-cooling system,” Front. Mech. Eng. 9, 2023, doi 10.3389/fmech.2023.1228466. [16]  R. G. Sargent, “An introductory tutorial on verification and validation of simulation models,” Proc. Winter Simulation Conf., 2015, hlm. 1734.
60
**Catatan pembicara:** Pustaka dikelompokkan menurut topik.

## Slide 61
Lampiran N (2/3)
Kembali:
← slide 24
daftar lampiran
Referensi
Kilang LNG dan siklus pendingin [17]  J. B. Jensen dan S. Skogestad, “Optimal operation of a mixed fluid cascade LNG plant,” ESCAPE-16, 2006. [18]  J. B. Jensen dan S. Skogestad, “Steady-state operational degrees of freedom with application to refrigeration cycles,” Ind. Eng. Chem. Res. 48(14), 2009, hlm. 6652–6659. [19]  A. Verheyleweghen dan J. Jäschke, “Self-optimizing control of an LNG liquefaction plant,” J. Process Control 74, 2019; halaman mengikuti naskah pracetak penulis. [20]  A. Verheyleweghen, Modelling and Simulation of a Two-Stage Refrigeration Cycle, tesis magister, NTNU, 2015. [21]  Linde Engineering, LNG Technology, brosur, hlm. 12. [22]  A. Neby, “Intake/outlet tunnels – Melkøya – cooling water tunnels – piercing blasts,” subbab 8.3.1 dalam Norwegian Tunnelling Society (NFF), Publication No. 16, hlm. 107. [23]  A. B. Rian, H. Lie, I. S. Ertesvåg, “Energy and exergy analysis of Snøhvit – an LNG processing plant in Norway,” ECOS 2006. [24]  R. Skiebe, “All-electric LNG maximizes process control in the Arctic,” Gas Processing & LNG, Mar./Apr. 2020. [25]  A. Leguizamón Robayo, Optimal Operation of Small LNG Refrigeration Cycles, tesis magister, NTNU, 2016. [26]  P. Nekså, E. Brendeng, M. Drescher, B. Norberg, “Development and analysis of a natural gas reliquefaction plant for small gas carriers,” J. Nat. Gas Sci. Eng., 2010, doi 10.1016/j.jngse.2010.05.001 (dirujuk dari abstraknya). [27]  T. He dan Y. Ju, “Dynamic simulation of mixed refrigerant process for small-scale LNG plant in skid mount packages,” Energy, 2016, doi 10.1016/j.energy.2016.01.001 (dirujuk dari abstraknya). [28]  I. Nemov, “Optimal control of mixed refrigerant composition at Sakhalin LNG plant,” Gas Processing & LNG, Okt. 2018. [29]  Copeland, manual kompresor ulir tunggal seri VSG dan VSSG, dokumen 35391SB, hlm. 3–9.
61
**Catatan pembicara:** Pustaka dikelompokkan menurut topik.

## Slide 62
Lampiran N (3/3)
Kembali:
← slide 24
daftar lampiran
Referensi
Komponen dan harga [30]  Texas Instruments, ADS111x data sheet SBAS444E, Des. 2024 (laju 8–860 SPS; impedansi masukan common-mode 6 MΩ pada ±4,096 V). [31]  Microchip, MCP4725 data sheet DS22039D (gain error ±2% FSR maks., offset 0,75% FSR maks., INL ±14,5 LSB maks., DNL ±0,75 LSB maks., drift gain −3 ppm/°C; referensi = VDD). [32]  Espressif, ESP32 Series Datasheet, subbab 4.9 (Tabel 4-3, 4-4, 4-6) dan Tabel 5-4. [33]  NVIDIA, Jetson Orin Nano Developer Kit User Guide (daya 7–25 W); NVIDIA Technical Blog, “Jetson Orin Nano Developer Kit gets a super boost”, Des. 2024. [34]  Core Electronics, NVIDIA Jetson Orin Nano Super Developer Kit (catu 19 V 45 W; 100 × 79 × 21 mm; 7–25 W), diakses 18 Des. 2026. [35]  Emerson, Rosemount 3051 Pressure Transmitter, datasheet 00813-0105-4001 (akurasi acuan 0,04% rentang). [36]  Sirkuitku, layanan cetak PCB FR4 Rp1.200/cm², diakses 29 Okt. 2026. [37]  CNC Store Bandung, ESP32-DevKitC V4 WROOM-32D Rp81.500, diakses 15 Des. 2026. [38]  Eltech Online, USB logic analyzer 24 MHz 8 kanal, diakses 15 Des. 2026. Buku, standar, dan pedoman [39]  J. Lienig dan H. Bruemmer, Fundamentals of Electronic Systems Design, Springer, 2017, Bab 5 (termal) dan 6 (EMC, grounding). [40]  G. E. Dieter dan L. C. Schmidt, Engineering Design, ed. 4, McGraw-Hill, 2009, Bab 3, 4, 6–8, 13–16. [41]  R. M. Ford dan C. S. Coulston, Design for Electrical and Computer Engineers, McGraw-Hill, 2008. [42]  IEC 61140:2016, Protection against electric shock; IEC 60364-4-41 (ELV: ≤ 120 V DC tanpa riak). [43]  IEC 60529, Degrees of protection provided by enclosures (IP code). [44]  Muhammadiyah, Kalender Hijriah Global Tunggal: 1 Syawal 1448 H = 9 Mar. 2027 (dikutip metrotvnews.com), diakses 18 Des. 2026. [45]  Tim Tugas Akhir STEI ITB, Pedoman Pelaksanaan Tugas Akhir Capstone Design, Prodi Teknik Elektro ITB, Okt. 2026, subbab 2, 3.3.1, 3.3.4–3.3.6, 4.1, 4.2, 5.4, 6.1, 7.2. [46]  Tim Pengajar EL4090, PPA01 Introduction, 2026. [47]  Tim Pengajar EL4090, PPA02 Problem Formulation, 2026, slide 16–17 dan 35. [48]  Tim Pengajar EL4090, PPA03a/b Solution Determination dan AHP, 2026. [49]  Tim Pengajar EL4090, PPA05 Engineering Specification and Verification, 2026. [50]  R. Dirza, diskusi bimbingan industri, 3 Okt. 2026 dan 20 Des. 2026.
62
**Catatan pembicara:** Pustaka dikelompokkan menurut topik.

## Slide 63
Lampiran O
Kembali:
← slide 16
← slide 18
daftar lampiran
Rincian tempat membeli komponen
| Kode | Komponen | Toko | Link |
|---|---|---|---|
| T1 | ESP32-DevKitC V4 (cadangan) | CNC Store Bandung | tokopedia.com/cncstorebandung/esp32-esp-32-devkitc-v4-wroom-32d-wifi-bluetooth-plus-kabel-micro-usb |
| T2 | DAC MCP4725 12 bit | Akhishop Electronics | tokopedia.com/akhishop/mcp4725-i2c-dac-breakout-module |
| T3 | ADC ADS1115 16 bit | Jogjarobotika | tokopedia.com/jogjarobotika/ads1115-module-i2c-16-bit-adc-4-channel |
| T4 | OLED 0,96 inci SSD1306 | Beetrona | tokopedia.com/beetrona/module-display-oled-128x64-lcd-12c-0-96-inch-arduino-putih |
| T5 | Konektor GX16 | DW-Store Online | tokopedia.com/dw-store/socket-jack-plug-konektor-aviation-cb-gx16-gx-16-2p-3p-4p-5p-6p-7p-8p-male-2p |
| T6 | Soket DC barrel panel 5,5 × 2,1 | ichibot | tokopedia.com/ichibot/socket-power-dc-dengan-baut-untuk-box-dc-022-dc-5-5-x-2-1mm |
| T7 | microSD 32 GB | Jayjayshop | tokopedia.com/jay-jays/sandisk-ultra-microsdhc-xc-card-uhs-i-class-10-a1-120mb-s-sdsqua4-32gb |
| T8 | Logic analyzer 24 MHz 8 kanal | Akhishop Electronics | tokopedia.com/akhishop/usb-logic-analyze-24m-8ch |
| T9 | Sakelar toggle | arduino-robot | tokopedia.com/arduino-robot/saklar-toggle-rocker-on-off-lampu-dot-led-12v |
| T10 | Adaptor 5 V 2 A | kedaicomp | tokopedia.com/kedaicomp/adaptor-5v-2a-adapter-power-supply-5-volt-2amper-adaptor-dc-5v-2a |
| – | Op-amp rail-to-rail MCP6002, sakelar putar, tombol, LED, polyfuse, standoff M3, enclosure ABS | Jaya Plaza | Jaya Plaza |
| – | PCB dua lapis | Sirkuitku; pilihan lain JLCPCB | layanan cetak PCB lokal, Rp1.200/cm² |
Harga dan ketersediaan dicek di toko Indonesia. DAC memakai MCP4725 karena dijual di toko lokal. Op-amp MCP6002 dicari di Jaya Plaza; penggantinya harus rail-to-rail di masukan dan keluaran. LM358 dan LMV358 tidak memenuhi syarat itu untuk sinyal sampai 3,0 V pada catu 3,3 V.
Sumber: Tokopedia, dicek 19 Des. 2026; Jaya Plaza = pasar elektronik Bandung
63
**Catatan pembicara:** Kode T1–T10 dipakai di kolom sumber BOM (slide 18). Link dicek 19 Des. 2026; harga dipastikan saat memesan. Barang bertanda Jaya Plaza dibeli langsung di toko.

## Slide 64
Lampiran P
Kembali:
← slide 6
daftar lampiran
Keterangan mengenai dasar bentuk produk
Syarat bentuk alat (diuji di slide 13)
Pedoman dan PPA
Contoh di PPA02, slide 35
Harus ada perangkat keras, bukan perangkat lunak saja Kilang cukup dimodelkan; perangkat kerasnya adalah pengendali Embedded board yang mengirim data kilang, bukan komputer biasa Fokus pada membangun sistem kendali Spesifikasi alat: akurasi, laju sampling, error, overshoot, ukuran, massa, daya
Pedoman 2: harus mengandung perancangan perangkat keras Pedoman 3.3.1: setidaknya bukan software murni di PC, terlebih simulasi dengan software yang sudah ada Pedoman 5.4: peneliti dapat menjadi user dari testbed PPA01: integrasi sistem, perangkat keras dan perangkat lunak
|  | Kartu Intel Pro1000 XF | Alat uji ini |
|---|---|---|
| Klien | pengguna militer | pembimbing industri |
| Efek yang belum diketahui | pengaruh lingkungan ekstrem terhadap margin daya optik | pengaruh perangkat kendali fisik terhadap kinerja kendali |
| Produk | alat eksperimen + prosedur uji | alat uji + prosedur uji |
Tujuan proyek contoh itu: “design the experimental equipment and test procedures to determine the effects”. Bentuk HIL adalah hasil pemilihan arsitektur (G1 dari Pedoman 3.3.1), bukan titik awal.
Sumber: [45], [46], [47]
64
**Catatan pembicara:** Dasar bentuk produk: syarat bentuk alat dan aturan TA. Bentuk HIL baru dipilih setelah alternatif dibandingkan; G1 berasal dari Pedoman.

## Slide 65
Lampiran Q
Kembali:
← slide 14
daftar lampiran
Rincian fungsi tiap modul
| Modul | Fungsi | Masukan | Keluaran |
|---|---|---|---|
| M1 Enclosure | Wadah, panel depan, ventilasi, label “Konsep, bukan data kilang” | modul M2–M6 | alat siap pakai di meja lab (S31, S32, S36) |
| M2 Board kilang | Model dinamik Δt 50 ms (M2.1); loop tekanan pc1–pc3 (M2.2); skenario gangguan proses (M2.3); injeksi noise dan valve macet (M2.4); file, log, dashboard ponsel (M2.5); indeks kinerja J − J*, overshoot, steady-state error (M2.6) | AO1–AO2, D2, D4, D3 file, tombol menu, sakelar M5 | AI1–AI4 (lewat DAC), D1, D3, log, status |
| M3 Board pengendali | Validasi dan kalibrasi (M3.1); c = Hy tiap 1 s (M3.2); 5 loop PI + selektor tiap 100 ms (M3.3); pembatas dan back-off (M3.4); pengelola mode (M3.5); log (M3.6); kendali rasio FF-1/2/3 (M3.7) | AI1–AI4 (lewat ADC), D1, D3, tombol | AO1–AO2 (lewat DAC), D2, D4, layar dan LED |
| M4 Rantai sinyal | DAC 12 bit → buffer → kabel twisted pair 1 m → filter RC 1 kΩ, 10 µF, fc ≈ 16 Hz → ADC 16 bit, 250 sampel/s | nilai digital dari board pengirim | nilai terbaca di board penerima, dengan error fisik |
| M5 Panel gangguan | 4 sakelar putus AI1–AI4, bias 5 posisi ±5% rentang, sakelar noise, valve macet, UART putus | setelan pengguna | gangguan sinyal; posisi sakelar tercatat di log (S19–S21) |
| M6 Daya | Adaptor 19 V 45 W untuk board kilang, adaptor 5 V 2 A untuk sisi pengendali, polyfuse, sakelar utama | listrik dari 2 adaptor di luar enclosure | 19 V, 5 V, 3,3 V DC (S30, S33, S34) |
Pembagian loop. Loop tekanan pc1–pc3 (konstanta waktu τ 0,92–1,19 s) dijalankan board kilang sebagai bagian lapangan, seperti pengendali lokal di kilang. Board pengendali menutup lima loop suhu (superheat sh1–sh4 dan TLNG), lapisan SOC, selektor, dan kendali rasio.
Sumber: [49], [40] Bab 6
65
**Catatan pembicara:** Tiap modul punya fungsi, masukan, dan keluaran sendiri, sehingga dapat dibangun dan diuji terpisah. Tiga loop tekanan yang cepat berjalan di board kilang, sedangkan lima loop suhu ditutup oleh board pengendali.

## Slide 66
Lampiran R (1/2)
Kembali:
← slide 2
daftar lampiran
Keterangan mengenai dua sebab menjauh dari optimum
Setpoint error Selisih antara setpoint dan nilai optimum yang sebenarnya. Penyebabnya gangguan, yaitu perubahan titik operasi kilang. Pada slide 2, ini Sebab 1. Implementation error Selisih antara nilai aktual dan setpoint. Penyebabnya error pengukuran (noise) dan kendali yang kurang baik. Pada slide 2, ini Sebab 2. Yang dijumlahkan Persamaan 13 menjumlahkan kedua error pada variabel terkendali c. Kerugian biaya dihitung dari error total itu, sehingga angka kerugian per sebab tidak dapat dijumlahkan langsung.
[Gambar: Kutipan halaman: Skogestad (2000), hlm. 495, subbab 5.2]
[1] Skogestad (2000), hlm. 495, subbab 5.2
[Gambar: Kutipan halaman: Skogestad (2000), hlm. 496, persamaan 13]
[1] Skogestad (2000), hlm. 496, persamaan 13
Sumber: [1] hlm. 495–496
66
**Catatan pembicara:** Yang ditandai: definisi setpoint error dan implementation error, penyebab masing-masing, dan persamaan yang menjumlahkannya. Penjumlahannya berlaku untuk error pada c, bukan untuk biaya.

## Slide 67
Lampiran R (2/2)
Kembali:
← slide 2
daftar lampiran
Keterangan mengenai isi implementation error
Dua bagian implementation error Govatsmark dan Skogestad (2005) menguraikannya menjadi error pengukuran (c − cm) dan error kendali (cm − cs). Kaitannya dengan alat uji Error pengukuran ditiru dengan noise, bias, dan kabel putus di rantai sinyal. Error kendali muncul dari periode scan, waktu tunda, dan penyetelan PI di board pengendali. Peran aksi integral Aksi integral menghilangkan error kendali saat steady state. Selama transisi, error kendali tetap ada. Karena itu, alat merekam seluruh respons, bukan hanya nilai akhirnya.
[Gambar: Kutipan halaman: Govatsmark dan Skogestad (2005), hlm. 2208, subbab 2.5.2]
[7] Govatsmark dan Skogestad (2005), hlm. 2208, subbab 2.5.2
Sumber: [7] hlm. 2208
67
**Catatan pembicara:** Yang ditandai: implementation error adalah jumlah error pengukuran dan error kendali.

## Slide 68
Lampiran S
Kembali:
← slide 2
← slide 6
daftar lampiran
Keterangan mengenai derajat kebebasan dan komposisi
Komposisi adalah derajat kebebasan Jensen dan Skogestad (2006) mencatat 26 variabel manipulasi pada siklus MFC. Sembilan di antaranya komposisi tiga refrigeran. Mengapa sering dianggap tetap Dalam makalah yang sama, komposisi tidak dimanipulasi selama operasi. Jensen dan Skogestad (2009) menyebut komposisi praktis dijaga konstan dan diubah pada skala waktu lebih panjang lewat sistem make-up. Kaitannya dengan proyek ini Kendali rasio FF-1/2/3 mengikuti jalur make-up itu. Hasil simulasinya ada di Lampiran T.
[Gambar: Kutipan halaman: Jensen dan Skogestad (2006), subbab 3.1]
[17] Jensen dan Skogestad (2006), subbab 3.1
[Gambar: Kutipan halaman: Jensen dan Skogestad (2006), subbab 3.4]
[17] Jensen dan Skogestad (2006), subbab 3.4
[Gambar: Kutipan halaman: Jensen dan Skogestad (2009), hlm. 6658]
[18] Jensen dan Skogestad (2009), hlm. 6658
Sumber: [17] subbab 3.1 dan 3.4; [18] hlm. 6658
68
**Catatan pembicara:** Yang ditandai: sembilan komposisi masuk daftar derajat kebebasan, makalah menganggapnya tetap selama operasi, dan praktiknya diubah lewat sistem make-up.

## Slide 69
Lampiran T (1/2)
Kembali:
← slide 6
← slide 7
← slide 23
daftar lampiran
Rincian pengaturan komposisi refrigeran
Tiga kendali rasio make-up
Perubahan biaya minimum pada titik nominal
| Rasio | Aliran | Perintah |
|---|---|---|
| FF-1 | gas alam yang sudah didinginkan, ke siklus LR | analog (AO2) |
| FF-2 | gas alam cair, ke siklus SR | digital (D2) |
| FF-3 | aliran dari System 27, ke siklus PR | digital (D2) |
| Sumber komponen yang tersedia | Terhadap J* 18.219,95 USD/jam |
|---|---|
| Aliran di P&ID (FF-1, FF-2, FF-3) | 0 |
| Ditambah pembuangan fraksi ringan SR | −33,56 USD/jam |
| Ditambah sumber etana, propana, dan nitrogen | −163,25 USD/jam (0,90%) |
Cara membaca Ketiga aliran make-up di P&ID kaya metana. Pada titik nominal, menambahkannya tidak menurunkan biaya. Penghematan baru muncul bila ada aliran yang membuang fraksi ringan atau memasok etana, propana, dan nitrogen. Dokumen B100 memuat 2,22% dari model berskala lebih kecil. Kedua angka tidak dibandingkan langsung.
Pada alat uji: komposisi berubah perlahan, sehingga perintah rasio dikirim oleh board pengendali dan dampaknya dihitung oleh model kilang. Perhitungan kerugian SOC di Lampiran A memakai komposisi tetap. Batas hasil: perhitungan steady state; kebocoran refrigeran dan perubahan komposisi gas umpan belum termasuk.
Sumber: simulasi model proses pada titik nominal; aliran make-up mengikuti P&ID
69
**Catatan pembicara:** Inti slide: aliran make-up di P&ID kaya metana, sehingga biaya pada titik nominal tidak berubah. Penghematan memerlukan aliran lain.

## Slide 70
Lampiran T (2/2)
Kembali:
← slide 6
← slide 23
daftar lampiran
Keterangan mengenai kendali komposisi di kilang Sakhalin
Praktik di industri Nemov (2018) melaporkan kendali inventori refrigeran campuran di kilang LNG Sakhalin. Pengendalinya multivariable model-predictive control yang mengatur make-up tiap komponen. Hasilnya Pada data satu bulan setelah commissioning, komposisi berada di dalam jendela target selama sekitar 98,5% waktu kerja pengendali. Lebar jendelanya rata-rata ±0,3 mol%. Perbedaannya Sakhalin mengatur inventori komponen dengan MPC, sedangkan proyek ini memakai kendali rasio make-up. Contoh ini menunjukkan bahwa komposisi dapat diatur saat kilang beroperasi.
[Gambar: Kutipan halaman: Nemov (2018), Gambar 8]
[28] Nemov (2018), Gambar 8
[Gambar: Kutipan halaman: Nemov (2018), bagian hasil penerapan]
[28] Nemov (2018), bagian hasil penerapan
Sumber: [28]
70
**Catatan pembicara:** Yang ditandai: komposisi berada dalam jendela target selama sekitar 98,5% waktu kerja pengendali. Pengendalinya MPC atas inventori komponen, bukan kendali rasio.

## Slide 71
Lampiran U (1/2)
Kembali:
← slide 2
← slide 8
daftar lampiran
Keterangan mengenai besar noise dan jumlah pengukuran
Studi yang paling dekat Verheyleweghen dan Jäschke menerapkan SOC pada kilang LNG dengan siklus pendingin bertingkat. Studi itu simulasi, dan refrigerannya komponen murni. Besar noise ditetapkan Noise semua pengukuran suhu ditetapkan 1 °C. Nilai yang sama dipakai pada hitungan noise acuan di Lampiran V. Jumlah pengukuran dipilih Dari 49 calon pengukuran, dipilih delapan sebagai kompromi antara kerugian rata-rata dan biaya atau kerumitan. Proyek ini memakai semua 17, karena himpunan kecil terbaiknya ikut berubah bersama noise (Lampiran V).
[Gambar: Kutipan halaman: Verheyleweghen dan Jäschke, naskah pracetak, hlm. 20]
[19] Verheyleweghen dan Jäschke, naskah pracetak, hlm. 20
[Gambar: Kutipan halaman: Verheyleweghen dan Jäschke, naskah pracetak, hlm. 20]
[19] Verheyleweghen dan Jäschke, naskah pracetak, hlm. 20
Sumber: [19] naskah pracetak hlm. 20
71
**Catatan pembicara:** Yang ditandai: 49 calon pengukuran, pilihan delapan pengukuran, dan noise suhu 1 °C yang ditetapkan.

## Slide 72
Lampiran U (2/2)
Kembali:
← slide 2
← slide 8
daftar lampiran
Keterangan mengenai kurva kerugian pada studi LNG
Isi grafik Sumbu mendatar adalah jumlah pengukuran, sumbu tegak adalah kerugian rata-rata. Kurvanya turun tajam di awal, lalu mendatar. Persamaan dengan hasil kami Kurva pada slide 8 punya pola serupa: turun tajam, lalu mendatar. Pada studi itu tekukannya di sekitar tiga pengukuran, pada hasil kami di sekitar enam. Yang tidak dapat dibandingkan Besar kerugiannya, karena kilang, refrigeran, dan satuannya berbeda.
[Gambar: Kutipan halaman: Verheyleweghen dan Jäschke, naskah pracetak, hlm. 21, Gambar 6]
[19] Verheyleweghen dan Jäschke, naskah pracetak, hlm. 21, Gambar 6
Sumber: [19] naskah pracetak hlm. 21
72
**Catatan pembicara:** Grafik asli kerugian rata-rata terhadap jumlah pengukuran. Yang dibandingkan hanya bentuk kurvanya.

## Slide 73
Lampiran V
Kembali:
← slide 8
daftar lampiran
Rincian pemilihan 17 pengukuran
| Kelompok | Pengukuran | Jumlah |
|---|---|---|
| Suhu gas | gas alam setelah tiap penukar panas (Tng1–Tng3) | 3 |
| Tekanan | PR menengah dan rendah; LR tinggi dan rendah; SR tinggi, menengah, dan rendah | 7 |
| Laju alir | PR1, PR2, LR, dan SR | 4 |
| Suhu kompresor | campuran antartingkat PR, keluaran LR, keluaran SR1 | 3 |
Kerugian rata-rata himpunan terbaik (skala logaritma)
| Jumlah | Terbaik, noise studi LNG | Terbaik, noise transmitter |
|---|---|---|
| 4 | Tng3, campuran PR, keluaran LR, keluaran SR1 | LR tinggi, LR rendah, SR menengah, campuran PR |
| 6 | 4 laju alir, campuran PR, keluaran SR1 | 5 tekanan, laju alir PR1 |
Seluruh kombinasi 4 sampai 17 pengukuran dihitung. Himpunan terbaiknya berbeda pada dua besar noise itu. Dengan 17 pengukuran, matriks H menyesuaikan bobot; tekanan tinggi SR, misalnya, berbobot nol. Batas analisis: kerugian rata-rata lokal di sekitar titik nominal. Angka 17 bukan jumlah minimum.
6 pengukuran: 4,36 dan 0,25 USD/jam. 17 pengukuran: 2,16 dan 0,18 USD/jam. Tanpa laju alir SR, kerugian pada noise studi LNG naik menjadi 7,61 USD/jam.
Sumber: simulasi model proses pada titik nominal; metode [2], [4]; noise suhu 1 °C dari [19]
73
**Catatan pembicara:** Seluruh kombinasi dihitung. Himpunan terbaik bergantung pada besar noise, sehingga semua 17 pengukuran dipakai.

## Slide 74
Lampiran W (1/2)
Kembali:
← slide 2
← slide 5
← slide 8
daftar lampiran
Keterangan mengenai self-optimizing control
Definisi SOC tercapai bila setpoint yang konstan memberi kerugian yang masih dapat diterima, tanpa optimasi ulang saat gangguan terjadi. Dari pengukuran ke variabel c Semua pengukuran digabung menjadi c = Hy. Alstad dkk. (2009) memberi rumus H yang menekan kerugian akibat gangguan dan error pengukuran sekaligus (persamaan 31). Rumus ini yang kami pakai. Pada alat uji H berukuran 4 × 17. Board pengendali menghitung c tiap 1 s, lalu PI menjaganya pada cs.
[Gambar: Kutipan halaman: Skogestad (2000), hlm. 488]
[1] Skogestad (2000), hlm. 488
[Gambar: Kutipan halaman: Alstad, Skogestad, dan Hori (2009), hlm. 142, Teorema 1]
[4] Alstad, Skogestad, dan Hori (2009), hlm. 142, Teorema 1
Sumber: [1] hlm. 488; [4] hlm. 142
74
**Catatan pembicara:** Yang ditandai: definisi SOC dan masalah kombinasi pengukuran optimal, yang jawabannya persamaan 31.

## Slide 75
Lampiran W (2/2)
Kembali:
← slide 2
← slide 5
← slide 8
daftar lampiran
Keterangan mengenai perhitungan kerugian
Metode lokal eksak Halvorsen dkk. (2003) menghitung kerugian dari dua sumber: gangguan (Md) dan error implementasi (Mn). Keduanya masuk ke matriks M. Dua ukuran kerugian Makalah memberi kerugian terburuk, yaitu ½ σ̄(M)². Grafik di Lampiran V memakai kerugian rata-rata, yaitu ½ jumlah kuadrat elemen M, dengan anggapan gangguan dan noise berdistribusi normal. Batasnya Perhitungan ini berlaku di sekitar titik operasi. Angka 0,65; 281,4; dan 417,2 USD/jam pada slide 23 dihitung dengan model nonlinier penuh.
[Gambar: Kutipan halaman: Halvorsen dkk. (2003), hlm. 3279, pers. 38–42]
[Gambar: Kutipan halaman: Halvorsen dkk. (2003), hlm. 3279, subbab 5.1]
[2] Halvorsen dkk. (2003), hlm. 3279, subbab 5.1
[2] Halvorsen dkk. (2003), hlm. 3279, pers. 38–42
Sumber: [2] hlm. 3279; kerugian rata-rata [19]
75
**Catatan pembicara:** Yang ditandai: rumus kerugian terburuk dan prosedur lokal eksak. Grafik kami memakai kerugian rata-rata.

## Slide 76
Lampiran X (1/2)
Kembali:
← slide 8
← slide 24
daftar lampiran
Rincian pasangan kendali lapisan c = Hy
| Variabel | Diwakili oleh | Perintah | RGA |
|---|---|---|---|
| c1 | suhu keluar kompresor SR1 | daya kompresor SR2 | 1,00 |
| c2 | laju alir PR2 | daya kompresor PR1 | 0,52 |
| c3 | laju alir SR | daya kompresor PR2 | 0,80 |
| c4 | suhu keluar kompresor LR | setpoint tekanan LR | 1,00 |
| Loop PI | Perintah | RGA |
|---|---|---|
| Suhu LNG | daya kompresor SR1 | 0,69 |
| Superheat 1 | valve PR tekanan menengah | 0,94 |
| Superheat 2 | valve PR tekanan rendah | 0,85 |
| Superheat 3 | valve LR | 0,90 |
| Superheat 4 | valve SR | 0,64 |
Cara membaca RGA dihitung untuk pengukuran wakil di tabel kiri. Nilai mendekati 1 berarti interaksi dua arah pada steady state kecil; pengaruh satu arah masih mungkin ada. Pasangan c2 dan c3 saling memengaruhi, karena keduanya memakai dua kompresor pada siklus PR yang sama. Indeks Niederlinski bernilai positif pada kedua lapisan (1,93 untuk c dan 1,67 untuk PI), sehingga pasangan ini memenuhi syarat perlu kestabilan.
Verifikasi di B400: setiap pasangan diuji satu per satu dengan uji step di model dinamik, dimulai dari c4, karena perintahnya setpoint tekanan, bukan daya kompresor. Setelah itu, c2 dan c3 dijalankan bersama untuk memeriksa interaksinya. Bila interaksinya terlalu besar: kedua loop dibuat berbeda kecepatan, atau perintah PR1 dan PR2 dihitung bersama dengan matriks decoupling.
Sumber: analisis steady state model proses pada titik nominal dengan relative gain array (RGA)
76
**Catatan pembicara:** RGA dihitung pada satu titik operasi steady state. Pasangan ini diverifikasi di B400, dimulai dari c4. RGA dihitung untuk pengukuran wakil.

## Slide 77
Lampiran X (2/2)
Kembali:
← slide 8
← slide 24
daftar lampiran
Keterangan mengenai lapisan kendali
Susunan bertingkat Skogestad (2004) membagi kendali pabrik menurut skala waktu. Lapisan atas mengubah setpoint, lapisan bawah menjaga proses di setpoint itu. Posisi struktur yang diuji Lapisan c = Hy bekerja tiap 1 s sebagai kendali supervisory. Lima loop PI bekerja tiap 100 ms sebagai kendali regulatory. Tiga loop tekanan yang paling cepat berada di board kilang. Mengapa dipisah Lapisan atas disetel lebih lambat daripada loop di bawahnya agar tidak saling mengganggu. Ukurannya waktu respons loop tertutup, bukan periode hitung. Jaraknya diperiksa di B400.
[Gambar: Kutipan halaman: Skogestad (2004), hlm. 220, Gambar 1]
[3] Skogestad (2004), hlm. 220, Gambar 1
Sumber: [3] hlm. 220
77
**Catatan pembicara:** Gambar 1 menunjukkan lapisan kendali menurut skala waktu.

## Slide 78
Lampiran Y (1/2)
Kembali:
← slide 8
← slide 24
daftar lampiran
Keterangan mengenai daerah batas aktif
Batas aktif dapat berubah Jacobsen dan Skogestad (2011) menegaskan bahwa batas aktif perlu diketahui sebagai fungsi gangguan. Bila variabel yang dikendalikan menjadi batas di daerah sebelah, struktur kendalinya mungkin harus diganti. Peta daerah Gambar 6 pada makalah itu membagi ruang gangguan menjadi beberapa daerah dengan batas aktif yang berbeda. Pada proyek ini Dari 33 kasus gangguan, 20 kasus berada di daerah R1, 3 kasus di R2, dan 10 kasus tidak disertakan karena tidak punya acuan pada perhitungan ini.
[Gambar: Kutipan halaman: Jacobsen dan Skogestad (2011), hlm. 11226]
[Gambar: Kutipan halaman: Jacobsen dan Skogestad (2011), hlm. 11232]
[5] Jacobsen dan Skogestad (2011), hlm. 11226
[5] Jacobsen dan Skogestad (2011), hlm. 11232
Sumber: [5] hlm. 11226 dan 11232
78
**Catatan pembicara:** Yang ditandai: batas aktif perlu diketahui sebagai fungsi gangguan, dan struktur kendali mungkin harus diganti di daerah sebelah.

## Slide 79
Lampiran Y (2/2)
Kembali:
← slide 8
← slide 24
daftar lampiran
Rincian rancangan perpindahan daerah operasi
| Unsur | Rancangan | Verifikasi |
|---|---|---|
| Pemicu | laju gas umpan dibandingkan dengan garis batas yang bergantung pada suhu air laut | B400, simulasi 33 kasus |
| Anti bolak-balik | ambang masuk dan ambang keluar berbeda; syarat harus terpenuhi 3 siklus berturut-turut (3 s) | T-S16 dan T-S17 |
| Perpindahan mulus | tiap daerah punya H dan cs sendiri; integrator PI dihitung ulang agar perintah tidak melonjak | T-S18 |
| Data tidak valid | alat tetap di daerah terakhir, lalu masuk BACKUP | T-S06 |
Perlunya daerah R2 Pada tiga kasus R2, batas tambahannya berasal dari susunan fasa yang dianggap tetap di model. Bila susunan fasanya dihitung ulang, batas aktifnya kembali sama dengan R1, dan biayanya berbeda kurang dari 0,2 USD/jam.
Urutan kerja di B400: pertama, pastikan apakah satu matriks H sudah cukup untuk seluruh rentang uji. Bila cukup, alat berjalan dengan satu daerah, dan fungsi pindah daerah diuji dengan dua konfigurasi buatan. Bila tidak cukup, rancangan di atas dipakai. Letak garis batas: R2 muncul saat laju gas umpan sekitar 97% dari nominal atau lebih rendah, bergantung pada suhu air laut. Letaknya di luar rentang uji S44 (100–103%).
Sumber: rancangan sistem kendali; daerah R1 dan R2 dari simulasi model proses
79
**Catatan pembicara:** Tugas pertama di B400 adalah memastikan apakah daerah R2 diperlukan.

## Slide 80
Lampiran Z (1/3)
Kembali:
← slide 5
daftar lampiran
Rincian perbandingan metode kendali
| Metode | Cara kerja | Kekuatan | Keterbatasan untuk proyek ini | Rujukan |
|---|---|---|---|---|
| SOC | gabungan pengukuran dijaga konstan | hitungan berat selesai sebelum operasi | berlaku di sekitar titik rancangan, selama batas aktifnya sama | [1], [9] |
| RTO | model dicocokkan dengan data, lalu setpoint dihitung ulang | mendekati optimum bila modelnya cocok | menunggu steady state; model harus terus dipelihara | [8], [3] |
| Feedback RTO | kondisi optimum dikejar lewat umpan balik | tidak perlu menyelesaikan optimasi berulang | memerlukan estimasi gradien selama operasi, dengan atau tanpa model | [8] |
| MPC | perintah dihitung dari prediksi beberapa saat ke depan | menangani interaksi dan batas yang berubah | memerlukan model dinamik dan optimasi di tiap siklus | [3] |
| Economic MPC | biaya langsung menjadi tujuan MPC | kendali dan optimasi menyatu | jarang dipakai di praktik; modelnya harus akurat di beberapa skala waktu | [9] |
| Reinforcement learning | aturan kendali dipelajari dari data atau simulasi | tidak memerlukan rumus kendali | memerlukan data sangat banyak; keamanan saat belajar menjadi masalah | [10] |
Alasan memilih SOC: ESP32 cukup mengalikan matriks 4 × 17 dan menjalankan PI, sehingga waktu hitungnya pasti. MPC tetap menjadi pembanding yang wajar bila batas aktif sering berubah. Dalam pengelompokan [8], SOC juga termasuk optimasi lewat umpan balik; modelnya hanya dipakai sebelum operasi.
Sumber: sintesis tim dari pustaka pada kolom Rujukan; halaman aslinya ada di dua slide berikutnya
80
**Catatan pembicara:** Tabel ini rangkuman tim. Halaman asli tiap rujukan ada di dua slide berikutnya.

## Slide 81
Lampiran Z (2/3)
Kembali:
← slide 5
daftar lampiran
Keterangan mengenai real-time optimization
Salah satu kendala RTO Krishnamoorthy dan Skogestad (2022), dengan mengutip Darby dkk. (2011), menyebut waktu tunggu steady state sebagai salah satu pembatas mendasar RTO. Kapan RTO tidak diperlukan Skogestad (2004): bila batas aktif tidak berubah dan variabel self-optimizing yang baik ditemukan, manfaat RTO kecil. Syaratnya Kesimpulan kedua hanya berlaku bila batas aktifnya tetap. Karena itu, perpindahan daerah diperiksa terpisah (Lampiran Y).
[Gambar: Kutipan halaman: Krishnamoorthy dan Skogestad (2022), hlm. 2]
[Gambar: Kutipan halaman: Skogestad (2004), hlm. 230]
[3] Skogestad (2004), hlm. 230
[8] Krishnamoorthy dan Skogestad (2022), hlm. 2
[Gambar: Kutipan halaman: Krishnamoorthy dan Skogestad (2022), hlm. 2, Gambar 1]
[8] Krishnamoorthy dan Skogestad (2022), hlm. 2, Gambar 1
Sumber: [8] hlm. 2; [3] hlm. 230
81
**Catatan pembicara:** Yang ditandai: waktu tunggu steady state sebagai salah satu pembatas RTO, dan syarat ketika manfaat RTO kecil.

## Slide 82
Lampiran Z (3/3)
Kembali:
← slide 5
daftar lampiran
Keterangan mengenai MPC dan reinforcement learning
MPC Skogestad (2004) menganjurkan pengendali multivariabel seperti MPC bila batas aktifnya dapat berubah. Ini keunggulan MPC atas SOC. Economic MPC Jäschke dkk. (2017): jarang dipakai di praktik karena memerlukan model yang akurat di beberapa skala waktu. Reinforcement learning Devarakonda dkk. (2025): kebutuhan data yang besar adalah tantangan yang diakui luas. Dengan mengutip Swan dkk., mereka juga menyebut risiko keamanan saat melatih di proses nyata.
[Gambar: Kutipan halaman: Skogestad (2004), hlm. 229]
[Gambar: Kutipan halaman: Devarakonda dkk. (2025), subbab 5.2]
[3] Skogestad (2004), hlm. 229
[Gambar: Kutipan halaman: Jäschke dkk. (2017), hlm. 4 berkas artikel]
[9] Jäschke dkk. (2017), hlm. 4 berkas artikel
[10] Devarakonda dkk. (2025), subbab 5.2
Sumber: [3] hlm. 229; [9] hlm. 4 pada berkas artikel; [10] subbab 5.2
82
**Catatan pembicara:** Yang ditandai: kapan MPC lebih sesuai, keterbatasan economic MPC, dan kebutuhan data reinforcement learning.

## Slide 83
Lampiran AA
Kembali:
← slide 8
← slide 17
daftar lampiran
Keterangan mengenai aturan penyetelan PI
Aturan SIMC Parameter PI dihitung dari gain k, konstanta waktu τ₁, dan waktu tunda θ. Satu-satunya parameter pilihan adalah τc, yaitu kecepatan respons yang diinginkan. Pilihan τc Skogestad (2003) menganjurkan τc = θ sebagai kompromi antara respons cepat dan ketahanan terhadap error model. Pada alat uji Waktu tunda rantai sinyal ikut dihitung: θeff = θ + 0,13 s. Dengan begitu, penyetelan sudah memperhitungkan filter, ADC, dan periode scan. Rentang τ dan θ ada di Lampiran A.
[Gambar: Kutipan halaman: Skogestad (2003), hlm. 296, persamaan 23–25]
[6] Skogestad (2003), hlm. 296, persamaan 23–25
[Gambar: Kutipan halaman: Skogestad (2003), hlm. 296]
[6] Skogestad (2003), hlm. 296
Sumber: [6] hlm. 296
83
**Catatan pembicara:** Yang ditandai: τc sebagai satu-satunya parameter penyetelan dan anjuran τc = θ.

## Slide 84
Lampiran AB (1/2)
Kembali:
← slide 19
daftar lampiran
Rincian respons suhu LNG pada simulasi
| Uji setpoint turun 1 K | Hasil simulasi |
|---|---|
| Mencapai 90% perubahan | 21 s |
| Tetap dalam ±0,05 K | setelah 92 s |
| Tetap dalam ±2% (S15) | setelah sekitar 311 s |
| Overshoot terbesar | 2,6%, sekitar detik ke-229 |
| Uji gas umpan naik 3% | Hasil simulasi |
|---|---|
| Simpangan terbesar | 0,15 K, pada 22 s |
| Kembali dalam ±0,05 K | setelah 74 s |
Penyetelan awal: Kc = 4 MW/K, τI = 12 s, perintah daya kompresor SR1, laju perubahan dibatasi. Nilai SIMC dihitung setelah konstanta waktu model disesuaikan di B400. Arti hasil: suhu LNG mencapai setpoint, tetapi mendatarnya lambat; pengendali perlu disetel ulang di B400. Overshoot dan settling time di perangkat keras diukur pada B500 (S14, S15). Batas: satu loop, tanpa noise saluran analog. Grafik menampilkan 120 s pertama; simulasi dijalankan 1.490 s setelah perubahan setpoint.
Sumber: simulasi model kilang di alat uji, satu loop suhu LNG, tanpa perangkat keras
84
**Catatan pembicara:** Hasil simulasi satu loop. Overshoot dan settling time di perangkat keras diukur pada B500.

## Slide 85
Lampiran AB (2/2)
Kembali:
← slide 19
daftar lampiran
Keterangan mengenai respons kilang LNG skala kecil
Pembanding dari pustaka He dan Ju (2016) menyimulasikan kilang LNG kecil dengan refrigeran campuran. Gangguannya antara lain suhu, komposisi, tekanan, dan laju gas alam, serta suhu pendingin. Temuannya Suhu LNG kembali ke setpoint dalam beberapa menit. Waktunya tidak dibandingkan langsung dengan alat uji, karena skala kilangnya berbeda dan konstanta waktu model dinamik masih disesuaikan. Cara memeriksa model dinamik Hasil dinamiknya dibandingkan dengan simulasi steady state. Cara yang sama dipakai di proyek ini (Lampiran AC).
[Gambar: Kutipan halaman: He dan Ju (2016), abstrak]
[27] He dan Ju (2016), abstrak
[Gambar: Kutipan halaman: He dan Ju (2016), kutipan pada halaman artikel]
[27] He dan Ju (2016), kutipan pada halaman artikel
Sumber: [27], abstrak dan kutipan pada halaman artikel
85
**Catatan pembicara:** Yang ditandai: jenis gangguan yang diuji dan suhu LNG yang kembali ke setpoint dalam beberapa menit. Artikel dirujuk dari abstraknya.

## Slide 86
Lampiran AC (1/3)
Kembali:
← slide 4
← slide 7
← slide 22
← slide 23
daftar lampiran
Rincian pemeriksaan model proses
| Pemeriksaan | Hasil | Kesimpulan |
|---|---|---|
| Neraca energi seluruh kilang | selisih 0,29 kW dari 270 MW kalor yang dibuang | terpenuhi |
| Hitung ulang dengan program terpisah | selisih daya total 0,13 kW dari 139,52 MW | terpenuhi |
| Optimasi dari 30 titik awal acak | 30 dari 30 menuju optimum yang sama | optimum konsisten |
| Sifat fluida terhadap GERG-2008 | entalpi pendinginan gas umpan −0,9%; entalpi refrigeran −1,1 sampai +5,7%; densitas cairan sampai +12% | entalpi cukup dekat; densitas cairan tidak dipakai untuk menghitung biaya |
| Siklus dua tingkat dari tesis NTNU | COP 1,3419 dan 1,6290; tesis: 1,342 dan 1,629 | cocok |
| Kasus MFC Jensen dan Skogestad (2006) | 10,55 MW dan 11,16 MW; makalah: 10,896 MW. Hitungan 10,55 MW memuat persilangan suhu, sehingga tidak layak secara fisik | selisih −3,2% dan +2,4%; lebih besar dari batas terima 1% |
| Model dinamik terhadap model proses | suhu LNG berselisih ≤ 0,18 K dan biaya ≤ 0,28% pada 11 titik optimum | memadai untuk steady state |
Yang tidak tersedia: data operasi kilang, sehingga model tidak dikalibrasi terhadap pengukuran di lapangan. Yang dibandingkan alat uji adalah dua uji pada model yang sama, sehingga kesalahan model yang sama muncul di kedua uji. Pekerjaan B400: lima loop di model dinamik merespons 6 sampai 67 kali lebih cepat daripada model proses. Konstanta waktunya disesuaikan lebih dulu, lalu diperiksa dengan S38.
Sumber: simulasi model proses; pembanding [20] hlm. 46, [17]; persamaan keadaan GERG-2008
86
**Catatan pembicara:** Tabel memuat pemeriksaan yang terpenuhi dan yang tidak terpenuhi. Data operasi kilang tidak tersedia.

## Slide 87
Lampiran AC (2/3)
Kembali:
← slide 7
← slide 23
daftar lampiran
Keterangan mengenai acuan pemeriksaan model
Angka pembanding Tesis Verheyleweghen (2015) mencantumkan COP 1,342 untuk operasi nominal dan 1,629 untuk COP maksimum. Program kami menghitung ulang siklus yang sama dan memperoleh 1,3419 dan 1,6290. Penilaian ahli Sargent (2015) menjelaskan face validation, yaitu penilaian ahli atas model konseptual. Cara ini direncanakan sebagai pelengkap pemeriksaan angka, bukan penggantinya.
[Gambar: Kutipan halaman: Verheyleweghen (2015), persamaan 3.45 dan 3.46]
[20] Verheyleweghen (2015), persamaan 3.45 dan 3.46
[Gambar: Kutipan halaman: Sargent (2015), hlm. 1734]
[16] Sargent (2015), hlm. 1734
Sumber: [20] hlm. 46; [16] hlm. 1734
87
**Catatan pembicara:** Yang ditandai: dua nilai COP yang dihitung ulang, dan definisi face validation.

## Slide 88
Lampiran AC (3/3)
Kembali:
← slide 7
← slide 23
daftar lampiran
Keterangan mengenai data ukur pada unit LNG kecil
Contoh bila data tersedia Nekså dkk. (2010) membandingkan simulasi dengan pengukuran pada Mini-LNG, unit pencairan ulang gas. Gambarnya dimuat kembali oleh Leguizamón Robayo (2016). Unitnya pernah diuji Abstrak Nekså dkk. menyebut pengujian di laboratorium dan skala penuh, dengan kapasitas sekitar 20 ton LNG per hari. Pelajaran untuk proyek ini Pemeriksaan serupa memerlukan data suhu, tekanan, dan laju alir di titik yang sama. Data seperti itu tidak dipublikasikan untuk Hammerfest.
[Gambar: Kutipan halaman: Leguizamón Robayo (2016), Gambar 5.1, mengutip Nekså dkk. (2010)]
[25] Leguizamón Robayo (2016), Gambar 5.1, mengutip Nekså dkk. (2010)
[Gambar: Kutipan halaman: Nekså dkk. (2010), abstrak]
[26] Nekså dkk. (2010), abstrak
Sumber: [25] Gambar 5.1; [26] abstrak
88
**Catatan pembicara:** Gambar membandingkan pengukuran dan simulasi pada unit pencairan ulang. Sebagian nilai pada gambar adalah masukan simulasi.

## Slide 89
Lampiran AD (1/2)
Kembali:
← slide 4
← slide 7
← slide 12
daftar lampiran
Keterangan mengenai data publik kilang Hammerfest
Data yang dipublikasikan pemasok Linde merancang proses MFC di kilang ini. Brosurnya mencantumkan kapasitas 4,3 juta ton LNG per tahun, pendinginan langsung dengan air laut, dan konsumsi energi 243 kWh per ton LNG. Pemakaiannya Angka-angka ini dipakai untuk memeriksa skala model proses, bukan untuk kalibrasi. Daya poros hasil simulasi adalah 139,52 MW untuk tiga siklus pendingin. Batasnya Brosur tidak memuat suhu, tekanan, atau laju alir tiap aliran.
[Gambar: Kutipan halaman: Linde Engineering, brosur LNG Technology, hlm. 12]
[21] Linde Engineering, brosur LNG Technology, hlm. 12
Sumber: [21] hlm. 12
89
**Catatan pembicara:** Yang ditandai: kapasitas 4,3 juta ton per tahun, pendinginan air laut, dan 243 kWh per ton LNG.

## Slide 90
Lampiran AD (2/2)
Kembali:
← slide 7
← slide 12
daftar lampiran
Keterangan mengenai air laut pendingin
Asal air pendingin Air laut diambil dari kedalaman 80 m di dekat Melkøya melalui terowongan. Suhunya Rian dkk. (2006) memakai 4 °C, yang disebut hampir tetap sepanjang tahun pada kedalaman 50–100 m. Skenario uji 6–9 °C Rentang S43 adalah skenario uji, bukan catatan musiman. Batas bawahnya mengikuti titik yang punya optimum acuan di model proses. Perubahan suhu di kilang dapat lebih kecil dari rentang ini.
[Gambar: Kutipan halaman: Neby, NFF Publication 16, hlm. 107]
[Gambar: Kutipan halaman: Neby, NFF Publication 16, hlm. 107]
[22] Neby, NFF Publication 16, hlm. 107
[22] Neby, NFF Publication 16, hlm. 107
[Gambar: Kutipan halaman: Rian dkk. (2006), hlm. 4]
[23] Rian dkk. (2006), hlm. 4
Sumber: [22] hlm. 107; [23] hlm. 4
90
**Catatan pembicara:** Yang ditandai: pengambilan air laut pada kedalaman 80 m dan suhu 4 °C pada analisis Rian dkk. Rentang 6–9 °C adalah skenario uji.

## Slide 91
Lampiran AE
Kembali:
← slide 23
daftar lampiran
Rincian asal angka latar
| Angka | Nilai | Asal | Pengaruh pada biaya |
|---|---|---|---|
| Kapasitas kilang | 4,3 juta ton per tahun | brosur Linde [21] hlm. 12 | menentukan laju gas umpan |
| Daya motor PR, LR, SR | 65, 32, 65 MW | data pemasok motor [24] | motor LR mencapai batasnya |
| Daya poros nominal | 139,52 MW | simulasi model proses | menentukan J* |
| Harga gas bahan bakar | 9 USD/MMBtu | ditetapkan untuk perhitungan | naik 1 USD/MMBtu: +1.296 USD/jam |
| Harga emisi CO₂ | 86,69 EUR/ton; kurs 1,10 USD/EUR | ditetapkan untuk perhitungan | naik 1 EUR/ton: +75,6 USD/jam |
| Waktu operasi | 8.000 jam per tahun | patokan perhitungan tahunan | sebanding dengan hasil tahunan |
| Laju gas umpan | ±3% dari nominal | pilihan tim untuk himpunan gangguan | menentukan kasus terburuk |
| Suhu air laut | 6–9 °C | skenario uji (Lampiran AD) | menentukan kasus terburuk |
| Error pengukuran TLNG | 0,4 K dan 0,6 K | dua tingkat untuk analisis sensitivitas | 281,4 dan 417,2 USD/jam |
Harga bahan bakar dan emisi mengubah besar biaya dalam USD, tetapi tidak dipakai untuk menilai lulus atau tidaknya alat uji. Karena itu, kerugian ekonomi tidak dijadikan spesifikasi (slide 9).
Sumber: lihat kolom Asal
91
**Catatan pembicara:** Harga bahan bakar dan emisi ditetapkan untuk perhitungan. Pengaruhnya pada biaya ada di kolom kanan.

## Slide 92
Lampiran AF
Kembali:
← slide 8
daftar lampiran
Keterangan mengenai instrumen ukur kompresor
Contoh instrumen bawaan Manual kompresor ulir Copeland menyebut empat transduser tekanan dan empat pembacaan suhu untuk pengendalinya. Termasuk di dalamnya tekanan dan suhu di sisi isap dan sisi keluar. Kaitannya dengan 17 pengukuran Tujuh tekanan dan tiga suhu kompresor di Lampiran V termasuk jenis yang sama. Pengukuran ini lazim ada untuk kendali dan proteksi kompresor, sehingga sepuluh pengukuran ini tidak menuntut jenis sensor baru. Empat laju alir diperiksa terpisah. Batasnya Manual ini untuk kompresor ulir tunggal, bukan kompresor kilang Hammerfest. Daftar instrumen kilang itu tidak dipublikasikan.
[Gambar: Kutipan halaman: Copeland 35391SB, hlm. 3–9]
[Gambar: Kutipan halaman: Copeland 35391SB, hlm. 3–9]
[29] Copeland 35391SB, hlm. 3–9
[29] Copeland 35391SB, hlm. 3–9
Yang tidak dinyatakan manual Manual tidak mencantumkan akurasi sensornya. Batas S07 adalah nilai rancangan, dan perkiraan errornya dihitung dari datasheet komponen alat uji.
Sumber: [29] hlm. 3–9
92
**Catatan pembicara:** Yang ditandai: empat transduser tekanan dan empat pembacaan suhu. Manual ini contoh instrumen kompresor, bukan data kilang Hammerfest.

## Slide 93
Lampiran AG (1/4)
Kembali:
← slide 6
daftar lampiran
Keterangan mengenai HIL pada sistem pendingin besar
Kasus yang paling mirip Li dkk. (2025) membuat alat uji HIL untuk refrigerator helium skala besar. Prosesnya disimulasikan, sedangkan pengendalinya PLC sungguhan. Kesamaan susunan Model proses, antarmuka I/O fisik, dan pengendali fisik terhubung dalam satu loop. Susunan ini sama dengan arsitektur A3 pada slide 13. Perbedaan Li dkk. memakai PLC dan perangkat National Instruments. Alat uji ini memakai dua embedded board agar masuk anggaran.
[Gambar: Kutipan halaman: Li dkk. (2025), hlm. 4, Gambar 2]
[14] Li dkk. (2025), hlm. 4, Gambar 2
[Gambar: Kutipan halaman: Li dkk. (2025), hlm. 5, Gambar 3]
[14] Li dkk. (2025), hlm. 5, Gambar 3
Sumber: [14] hlm. 4–5
93
**Catatan pembicara:** Alat uji untuk refrigerator helium. Prosesnya simulasi, pengendalinya PLC.

## Slide 94
Lampiran AG (2/4)
Kembali:
← slide 6
daftar lampiran
Keterangan mengenai selisih simulasi dan HIL
Isi pengujian Haggag dkk. (2023) menguji kendali pendingin udara dengan dua pengendali yang saling terhubung. Satu menjalankan model, satu menjalankan logika kendali. Hasil yang relevan Suhu ruang pada HIL sedikit berbeda dari simulasi. Penulis menyebut penyebabnya solver numerik yang berbeda dan keterbatasan perangkat lunak. Model di HIL juga lebih sederhana. Pada alat uji ini Selisih HIL dan simulasi belum tentu berasal dari sinyal fisik. Karena itu, pembanding utamanya uji tanpa gangguan di perangkat yang sama (slide 39).
[Gambar: Kutipan halaman: Haggag dkk. (2023), Gambar 4]
[Gambar: Kutipan halaman: Haggag dkk. (2023), Gambar 5]
[15] Haggag dkk. (2023), Gambar 5
[15] Haggag dkk. (2023), Gambar 4
Sumber: [15] Gambar 4 dan 5
94
**Catatan pembicara:** Suhu ruang pada HIL dan simulasi sedikit berbeda. Menurut penulis, penyebabnya solver yang berbeda dan keterbatasan perangkat lunak.

## Slide 95
Lampiran AG (3/4)
Kembali:
← slide 6
daftar lampiran
Keterangan mengenai injeksi gangguan sinyal
[Gambar: Kutipan halaman: Short dkk. (2015), hlm. 871]
Cara uji yang sama Short dkk. (2015) menjalankan percobaan tanpa gangguan, lalu mengulanginya dengan gangguan yang disuntikkan ke jalur komunikasi. Kinerjanya dinyatakan sebagai rasio integral of squared error (ISE). Hasil Rasio ISE 677,0% untuk metode pertama dan 319,1% untuk metode kedua. Nilai lebih besar berarti kinerja lebih buruk. Kaitannya Alat uji ini memakai pola yang sama: satu uji tanpa gangguan sebagai acuan, lalu uji dengan gangguan yang besarnya diketahui. Pada studi itu, prosesnya servomotor yang disimulasikan.
[12] Short dkk. (2015), hlm. 871
[Gambar: Kutipan halaman: Short dkk. (2015), hlm. 872]
[12] Short dkk. (2015), hlm. 872
[Gambar: Kutipan halaman: Short dkk. (2015), hlm. 873, Tabel 1]
[12] Short dkk. (2015), hlm. 873, Tabel 1
Sumber: [12] hlm. 871–873
95
**Catatan pembicara:** Yang ditandai: percobaan diulang dengan injeksi gangguan, dan rasio ISE pada Tabel 1.

## Slide 96
Lampiran AG (4/4)
Kembali:
← slide 6
daftar lampiran
Keterangan mengenai HIL pada industri proses
Skala industri Gao dkk. (2016) memakai sistem HIL industri proses yang menghubungkan model kolom distilasi dengan DCS Siemens PCS 7. Kesamaan Prosesnya dimodelkan, sedangkan pengendali dan jaringannya perangkat sungguhan. Stasiun diagnosis gangguan disediakan terpisah. Letak alat uji ini Alat uji ini mengambil susunan yang sama pada skala meja, dengan sinyal analog untuk empat pengukuran dan dua perintah.
[Gambar: Kutipan halaman: Gao dkk. (2016), hlm. 5, Gambar 2]
[13] Gao dkk. (2016), hlm. 5, Gambar 2
Sumber: [13] hlm. 5, Gambar 2
96
**Catatan pembicara:** Sistem HIL dengan model kolom distilasi dan DCS.

## Slide 97
Lampiran AH
Kembali:
← slide 17
← slide 23
daftar lampiran
Rincian hubungan error sinyal dan suhu LNG
| Error pada saluran TLNG | % rentang | Tegangan | Suhu | Arti |
|---|---|---|---|---|
| Saluran alat uji, hasil hitungan rancangan | 0,11% | 3,24 mV | 0,02 K | batas kemampuan alat setelah kalibrasi |
| Batas S07 kolom TA | 1% | 30 mV | 0,2 K | batas lulus alat |
| Error sensor pada analisis kerugian | 2% | 60 mV | 0,4 K | kerugian terburuk 281,4 USD/jam |
| Error sensor yang lebih besar | 3% | 90 mV | 0,6 K | kerugian terburuk 417,2 USD/jam |
| Bias terbesar dari panel gangguan | 5% | 150 mV | 1 K | batas atas S21 |
Dua error yang berbeda Error 0,4 K dan 0,6 K menggambarkan sensor suhu di kilang. Error 3,24 mV adalah error alat uji sendiri. Alat uji harus jauh lebih teliti daripada gangguan yang ditirunya; menurut hitungan rancangan, selisihnya sekitar 18 kali.
Cara memakai panel: bias 2,5% rentang setara 0,5 K, di antara 0,4 K dan 0,6 K pada analisis kerugian. Setelah itu, perubahan biaya dan pelanggaran batas dibaca dari rekaman. Noise dan sinyal hilang diuji dengan cara yang sama. Status angka: 3,24 mV dihitung dari datasheet. Nilai terukurnya diperoleh pada PoC satu kanal (T-S07).
Sumber: perhitungan rancangan; rentang TLNG −165 sampai −145 °C dipetakan ke 0–3 V
97
**Catatan pembicara:** Error 0,4 K menggambarkan sensor di kilang. Error 3,24 mV adalah error alat uji menurut hitungan rancangan.

## Slide 98 (hidden)
Lampiran AC (tambahan)
Kembali:
daftar lampiran
Keterangan mengenai uji trip kompresor di Snøhvit
Ruang gambar E. S. Schjølberg, E. Hyllseth, G. Skofteland, H. Nordhus, ASME GT2008-51235 (2008), Gambar 7
98