<!-- Slide numbers in this file belong to the 63-slide deck. The current deck has 118 slides: see defense/current/README.md. -->
# Slide seminar

Salinan teks otomatis dari `submissions/TA262701038_Seminar.pdf`. Tata letak tabel bisa bergeser dan gambar tidak ikut; kalau ragu, PDF yang berlaku.

## Slide 1

TA2627.01.038

LNG Control
Alat Uji Hardware-in-the-Loop untuk Sistem Kendali Self-Optimizing
Kilang LNG Hammerfest (Snøhvit)
B200 dan B300

Bennaya Jonathan Raja Partogi Siagian (13223099)
Gregorius Yoga Robianto (13223010)

Pembimbing akademik: Nur Ahmadi, Ph.D. dan Anggera Bayuwindra, Ph.D. | Pembimbing industri: Risvan Dirza, Ph.D.

4 Januari 2027 | Capstone Engineering Design, EL4090

## Slide 2

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B100, Subbab 2.1 (rangkuman 1/4)   A angka model   I kilang nyata

Masalah

 Masalah di B100   Masalah yang dijawab produk TA
 Saat gas umpan, suhu air laut, atau batas daya berubah, operasi   Struktur kendali SOC selama ini hanya dirancang dan dinilai di
 siklus pendingin MFC (mixed fluid cascade) bergeser menjauhi   simulasi ideal.
 optimum.   Perangkat kendali yang sebenarnya membawa noise, resolusi
 Studi self-optimizing control (SOC) pada kilang MFC   terbatas, waktu tunda, dan sensor yang dapat gagal, tetapi efek
 menganggap komposisi refrigeran tetap [11].   tersebut hanya diasumsikan.

 5W1H   Jawaban

 Siapa   Perancang struktur kendali (peneliti kendali di industri, misalnya pembimbing industri kami)
   Kinerja sistem kendali saat berjalan di perangkat kendali fisik, lengkap dengan noise, resolusi terbatas, waktu tunda, dan sensor
 Apa
   gagal
 Kapan, di mana   Saat struktur kendali masih dirancang, sebelum diterapkan ke DCS kilang Hammerfest; alat uji dipakai di meja lab
 Mengapa (akar   Efek perangkat belum diuji di perangkat fisik. Di model v10, kerugian terburuk naik dari 0,65 USD/jam (noise ukur saja) menjadi
 masalah)   281,4 USD/jam bila jarak aman (back-off) dan error ukur acak T_LNG 0,4 K dihitung bersama (hasil model [9])
   Sekarang: error perangkat hanya diasumsikan di simulasi. Ideal: kinerja kendali diukur di perangkat fisik dengan gangguan
 Bagaimana
   sinyal yang besarnya bisa diatur

Sumber: [1], [9], [11]   2

## Slide 3

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B100, Subbab 2.1.4 (rangkuman 2/4)   B bobot kebutuhan   L riwayat

Kebutuhan dan stakeholder
 Kebutuhan B100   Kano   Bobot   Pada alat uji   Stakeholder   Kebutuhan utama   Konflik

   kinerja kendali terukur tiap
 N1 Kinerja ekonomi   kinerja   0,394   Pengguna peneliti: Risvan   akurasi model, rekaman   akurasi vs. biaya
   uji
   Dirza, Ph.D.   (N1, N5)   board
   wajib (syarat   nilai proses di model tidak
 N2 Pemenuhan batas   0,124   perangkat keras
   gugur)   melewati batas   Penilai: pembimbing
   sungguhan, spesifikasi   lingkup vs. 32 minggu
   akademik, Dosen Tim TA
   wajib (syarat   siklus scan, jitter, latensi   yang bisa diukur
 N3 Perintah tepat waktu   0,234
   gugur)   terbatas
   Pengguna lain: pengajar,   mudah dipasang, status   sederhana vs. jumlah
 N4 Kemudahan   peneliti lab   jelas (N4)   saluran
   wajib   0,124   status jelas, tanpa laptop
 penggunaan
   Pendana: tim dan Prodi
   rekaman lengkap, uji bisa   biaya terkendali   anggaran vs. realisme
 N5 Bukti kinerja   kinerja   0,124   (anggaran tunai ≤ Rp1,5 juta)
   diulang
   Bukan pengguna: operator   tidak untuk keputusan   berlabel prototipe
Bobot dari AHP kriteria B100 (CR ≈ 0,002); matriks dan pohon kebutuhan ada di Lampiran B.   kilang   operasi   konsep

   Pembuat: Bennaya (sistem kendali, perangkat keras, perangkat lunak
   board pengendali); Yoga (model proses, model kilang di board, skenario).
 Kutipan langsung pengguna (3 Okt. 2026)   Pengelola alat setelah TA: laboratorium pembimbing industri [ASUMSI,
 “Keuntungan MFC justru pada flexibilitas untuk mengontrol komposisi   ditanyakan saat validasi].
 refrigerantnya. [...] Pendekatan dengan loss yang paling sedikit adalah   Regulasi dan acuan: Pedoman TA [4], IEC 61140 [27]. Mitra: pemasok
 pendekatan terbaik.”   modul dan PCB [22]–[24].
 Untuk alat uji (20 Des. 2026): “test bench ini produk yang menarik yang saya rasa
 sudah sejalan dengan diskusi saya di awal-awal dengan Pak Nur.”

Sumber: [1] Tabel 4, A6; [4] subbab 5.4; Catatan bimbingan 3 Okt. 2026   3

## Slide 4

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B100, Subbab 2.1.3 dan 2.3 (rangkuman 3/4)   J biaya   A angka model

Analisis batasan
 Batasan   Nilai   Akibat bagi desain

   2 orang × ≥ 15 jam/minggu × 32 minggu ≈ 960 jam
 Tim dan waktu   Modul siap pakai; hanya 2 PCB dirancang tim
   [4]

 Anggaran tunai   ≤ Rp1,5 juta (batasan proyek, bukan spesifikasi)   Board milik tim dipakai ulang (Rp0); PLC industri tidak terjangkau

   Model disusun dari pustaka dan data publik; alat uji berlabel prototipe
 Data kilang   tidak tersedia
   konsep
   Sistem kendali berjalan di perangkat keras sungguhan, tanpa laptop; jumlah
 Aturan TA   harus ada perancangan perangkat keras [4]
   board dipilih di B300 (slide 12)
   Di dalam enclosure hanya 19 V, 5 V, 3,3 V DC (≤ 20 V, S34); adaptor
 HSE   tegangan ekstra-rendah; panas; limbah elektronik
   bersertifikat di luar; kenaikan suhu ≤ 15 K (S36); modul dipakai ulang
   Modul siap pakai di soket; 2 PCB dua lapis dari pabrik PCB; tanpa SMD
 Manufaktur   dirakit tim di lab, satu unit
   fine-pitch yang harus disolder tangan
   IEC 61140 (ELV ≤ 120 V DC) [27], IEC 60529 IP20 [33]; diberi label
 Regulasi   acuan ELV dan IP, bukan sertifikasi
   prototipe, bukan alat ukur bersertifikat
   Pengendali tidak menggantikan sistem proteksi; hanya diuji di lab, tidak
 Lingkup kendali   lapisan setpoint; proteksi kilang terpisah
   tersambung ke kilang
   tiap titik operasi v10 dihitung dengan menyelesaikan   Model dinamik dengan Δt tetap di board kilang; v10 tetap offline sebagai
 Komputasi model
   satu sistem persamaan nonlinier   acuan
 Keamanan, kesejahteraan,
   alat offline, tanpa data rahasia; tidak berdampak   Dashboard web read-only, dengan password; board dipakai ulang; tanpa
 budaya, global,
   langsung pada kesejahteraan atau budaya   baterai
 keberlanjutan

Sumber: [1], [3], [4] subbab 4.2, [9], [20], [27], [33]   4

## Slide 5

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B100, Subbab 2.2 (rangkuman 4/4)   C asal konsep   B bobot kebutuhan

Alternatif solusi
Metode kendali (AHP di B100)

S1 Penjadwalan setpoint   0,243   Bentuk produk (dipilih di B300)
   B100: model virtual di komputer, pengendali fisik,
   board antarmuka.
S2 Self-optimizing control   0,403   B300: lima arsitektur dibandingkan (slide 12). Yang
   terpilih: dua embedded board yang tersambung lewat
   sinyal analog.
S3 Feedback RTO   0,353

Kriteria: C1 economic loss 0,394; C2 data dan perhitungan 0,234; C3 implementasi
dan penggunaan, C4 penanganan batas, C5 kemudahan pembuktian, masing-
masing 0,124. CR ≈ 0,002.
RTO = real-time optimization. Matriks perbandingan berpasangan ada di Lampiran B.

Alur pikirnya: masalah B100 (operasi menjauh dari optimum) → SOC sebagai jawaban → SOC belum diuji di perangkat kendali fisik → alat uji
ini mengisi celah itu. Metode kendali dipilih di B100; arsitektur perangkat dipilih di B300 (Pedoman 3.3.6).

Sumber: [1] Tabel 6–7, A6; [8]   5

## Slide 6

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B100, Subbab 2.1.3–2.1.5 dan 2.2   C asal konsep   P dasar bentuk

Dari B100 ke B200: mengapa alat uji
 B100: masalah dan metode   Celah yang tersisa di B100 (P5)   B200 dan B300: alat uji
 Operasi pendingin MFC menjauh dari   Belum ada uji pada perangkat kendali   B200 menetapkan spesifikasi alat uji,
 optimum saat kondisi berubah.   fisik.   dan B300 merancangnya.
 Self-optimizing control (SOC) terpilih   Manfaat SOC belum terbukti pada   Alat ini dirancang untuk mengukur
 dari tiga metode (skor AHP 0,403).   prototipe.   kinerja SOC di perangkat kendali fisik.

   B100   B200 dan B300

 Pertanyaan   Bagaimana operasi tetap dekat optimum saat kondisi berubah?   Seberapa baik SOC bekerja di perangkat kendali fisik?

   Prototipe pengatur setpoint dengan SOC, diuji secara
 Produk   Alat uji HIL: kilang dimodelkan, pengendalinya perangkat fisik
   hardware-in-the-loop (HIL)

 Peran SOC   Metode kendali yang dipilih   Sistem kendali yang diuji

 Pengguna   Insinyur kendali proses dan operator panel   Peneliti kendali dan perancang struktur kendali

 Ukuran utama   Economic loss kecil dan semua batas proses terpenuhi   Sinyal akurat, perintah tepat waktu, dan uji dapat diulang

Dasar yang sama: kebutuhan N1–N5, susunan HIL, Jetson Orin Nano untuk model kilang, dan ESP32 untuk pengendali (B100, Subbab 2.2.1 dan 2.2.4).
Pedoman TA mensyaratkan perancangan perangkat keras, sehingga simulasi di komputer saja tidak cukup (rinciannya di Lampiran P).

Sumber: [1] Tabel 2, 3, 7, Subbab 2.1.5, 2.2.1, 2.2.4; [4]   6

## Slide 7

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
Pemisahan riset dan prototipe   A angka model   I kilang nyata

Riset dan produk TA

   file konfigurasi ≤ 4 kB
   H, c_s, daerah, batas, PI, rasio

   Produk TA: alat uji sistem kendali
   Riset (simulasi tim, bersama pembimbing
   Board kilang: model dinamik Δt tetap, diturunkan dari
   industri)
   v10
   Model kilang v10: Peng-Robinson, CasADi + IPOPT   parameter model dinamik
   dan acuan uji (v10)
   Rantai sinyal fisik dan panel gangguan
   12 tahap per peralatan
   Board pengendali: sistem kendali (PI, c = Hy, mode)
   SOC robust: 2 daerah, 17 pengukuran, matriks H [28]
   Dirancang, dibangun, diuji di B400–B500
   Kendali rasio FF-1/2/3 (rasio make-up refrigeran)
   Spesifikasi S01–S45
   log CV/MV dan indeks kinerja
   untuk menilai struktur

Skenario penggunaan (normal)
1) pasang alat ≤ 15 menit (S28); 2) muat konfigurasi struktur kendali ≤ 5 menit (S22); 3) pilih skenario gangguan proses; 4) jalankan uji, beri gangguan
sinyal, pantau status; 5) unduh log dan indeks kinerja.
Kondisi khusus: data tidak valid → mode BACKUP ≤ 300 ms (S06); kabel putus disimulasikan → kejadiannya tercatat di log; permintaan gas 110% →
pengendali menurunkan laju gas (S42).
Pembagian bidang: proses kimia dan model kilang (Yoga); kendali, elektronika, embedded software (Bennaya).

Sumber: [3], [9], [10], [28]   7

## Slide 8

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B200, Subbab 1.1, 1.2, dan 2   B bobot kebutuhan   D tradeoff

Kebutuhan, tujuan, dan sasaran awal

 Kebutuhan
 Sebelum suatu struktur kendali diajukan ke DCS, struktur itu perlu dicoba di perangkat kendali fisik dengan sinyal analog sungguhan dan
 gangguan sinyal yang besarnya bisa diatur.

 Tujuan
 Proyek ini merancang dan membangun alat uji HIL beserta prosedur ujinya. Alat ini mengukur kinerja sistem kendali saat diberi gangguan
 sinyal dan gangguan proses: steady-state error, overshoot, settling time, dan pelanggaran batas proses.

 Sasaran awal   Ukuran
   Spesifikasi (sifat alat)   Bukan spesifikasi (hasil ukur alat)
 Spesifikasi wajib lulus   19, diuji pada B500
   Satu besaran, dua angka: kolom TA
   Kerugian ekonomi suatu struktur
 Spesifikasi kinerja   26, diuji dan dilaporkan   diuji pada B500; kolom Ideal =
   kendali (SP1 B100); perkiraan
   sasaran bila waktu dan dana tidak
   besarnya di slide 23
 Anggaran tunai   Rp1.247.500 dari batas Rp1,5 juta   dibatasi

 Waktu   dua anggota, 16 minggu (EL4091)

Sumber: [3], [6], [7]   8

## Slide 9

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B200, Subbab 2.1   C1 register S01–S45   C2   C3   C4   C5   C6   E 1/3 alasan spesifikasi   E 2/3   E 3/3

Spesifikasi wajib lulus
   Keabsahan hasil uji (8)   Batasan B100 dan keselamatan (6)
 Syarat gugur B100 (Kano N2, N3) (5)
   Kelompok ini menentukan apakah angka yang   Kelompok ini menjaga batasan yang disepakati di B100,
 Bila salah satu spesifikasi berikut gagal, perintah
   dikeluarkan alat dapat dipercaya, yaitu sinyal tidak   yaitu tegangan rendah dan alat yang muat di satu meja
 kendali tidak tepat waktu atau batas proses dilanggar.
   salah, gangguan sesuai setelan, dan uji dapat diulang.   lab, serta perilaku aman saat data hilang.

 ID   Besaran   TA   ID   Besaran   TA   ID   Besaran   TA

 S01   Waktu hitung model ≤ 10% Δt   ≤ 10%   S07   Error saluran ukur   ≤ 1% rentang   Masuk BACKUP saat data tidak
   S06   ≤ 300 ms
   valid
 S02   Periode scan PI   100 ms   S08   Resolusi saluran ukur   ≤ 0,05% rentang
   S30   Daya total   ≤ 30 W
 S05   Latensi frame → perintah   ≤ 100 ms   S13   Error saluran perintah   ≤ 1% rentang   ≤ 350 × 250 × 120
   S31   Ukuran luar
   mm
 S39   Periode hitung model Δt   ≤ 50 ms   S12   Frame hilang atau rusak   ≤ 0,1%
   S32   Massa   ≤ 2,5 kg
 S41   Batas proses tidak dilanggar   0   S19   Jenis gangguan sinyal   ≥4
   S33   Jumlah masukan DC   ≤2
   S20   Akurasi bias   ±1% rentang
   S34   Tegangan tertinggi   ≤ 20 V DC
   S25   Isian wajib rekaman   5 dari 5

   S26   Keterulangan CV   ≤ 1% rentang

19 dari 45 spesifikasi wajib lulus. 26 lainnya adalah spesifikasi kinerja: semuanya tetap diuji dan dilaporkan, tetapi hasil yang gagal menjadi temuan tentang struktur kendali atau
model, bukan alasan alat dinyatakan gagal.

Contohnya, S14–S18 (overshoot, settling time, perpindahan daerah operasi) mengukur sistem kendali yang diuji, bukan alatnya. S37–S38 (akurasi model) juga tidak menentukan, karena efek perangkat
diukur sebagai selisih dua uji pada model yang sama.

Sumber: [1] Tabel 4 (Kano), batasan B100; register lengkap S01–S45 dan alasan tiap baris di cadangan dan Lampiran E   9

## Slide 10

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B200, Subbab 2.3   F 1/3 prosedur uji   F 2/3   F 3/3   C14 rencana uji

Rencana verifikasi spesifikasi
   Kebutuhan N1–N5   Validasi pengguna

   Spesifikasi S01–S45   Uji sistem (T-S01…T-S45)

   Arsitektur M1–M6   Uji integrasi AI, AO, D1–D4

   Desain rinci M2.x–M6.x   Uji unit, dengan stub

   Kriteria lulus ditetapkan sebelum uji dijalankan.

Kelompok   Instrumen (ketidakpastian)   Jumlah percobaan   Lulus jika (TA)

   persentil 99 atau semua titik ≤
A waktu, G model kilang   logic analyzer 24 MHz (≈ 0,04 µs); log 10 Hz + skrip   1 jam; 10 titik; 8 loop
   batas

B saluran, D injeksi   multimeter 4½ digit (±0,05% + 2 digit)   11 titik × 6 saluran; 5 bias   semua titik ≤ batas

C kinerja kendali, H dan I di model log CV/MV + skrip analisis   5 loop × 3; 3 skenario × 30 menit   semua loop ≤ batas; S41 = 0

E operasi, F fisik   stopwatch, meter daya DC, timbangan, termokopel   3–30 kali   semua percobaan ≤ batas

Sumber: [7], [31] Bab 8; tabel per baris di Lampiran F   10

## Slide 11

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B300, Subbab 2.1   I kilang nyata   K ICD

Diagram level 0
   Spesifikasi   Level 0   Alternatif   Level 1   Perilaku   WBS dan Gantt

Konfigurasi struktur kendali   Log CV/MV dan indeks kinerja
file ≤ 4 kB: H, c_s, daerah, PI, rasio   10 Hz; steady-state error, overshoot

Data model kilang
file parameter model dinamik dari v10
   Error sinyal terukur
   % rentang (≤ 1%), ms

Skenario gangguan proses
air laut 6–9 °C; gas 100–103%; N₂ ±0,002   Peristiwa batas, mode, daerah
   Alat uji sistem kendali   waktu dan jenis
Perintah pengguna   Menjalankan sistem kendali di perangkat keras sungguhan, terhubung ke
tombol: mulai, berhenti, mode, pilih
   model kilang yang berjalan di embedded board.   Status
   Model berjalan real-time 1:1, dengan waktu hitung ≤ 10% dari Δt; scan   mode dan daerah, ≤ 1 s; layar, LED, ponsel
Injeksi gangguan manual   100 ms / 1 s; daya ≤ 30 W.
bias ±5%, noise, kabel putus, valve macet
   Perkiraan kerugian J − J*
   untuk diskusi, bukan spesifikasi
Daya
DC, ≤ 2 masukan, ≤ 30 W

   Panas
Gangguan lingkungan   ≤ 30 W ke ruang
suhu ruang 20–30 °C, EMI, ESD

Kotak = alat uji sebagai satu sistem; isi tiap panah ditulis di atasnya. Panah biru = sinyal atau data, abu-abu = energi atau keluaran tambahan. Tanpa nama komponen.

Sumber: [3], [7], spesifikasi S01–S45   11

## Slide 12

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B300, Subbab 2.2   C asal konsep   D tradeoff   B bobot kebutuhan

Alternatif arsitektur dan pilihan akhir
Alt.   Arsitektur   G1   G2   G3   K1   K2   K3   K4   K5   K6   Skor

A1   Simulasi di satu komputer (software-in-the-loop)   ✗   ✓   ✗   –   –   –   –   –   –   gugur G1/G3

A2   Satu board menjalankan kilang dan pengendali   ✓   ✓   ✓   1   3   4   4   5   3   3,24

A3   Dua board, link analog fisik + digital   ✓   ✓   ✓   5   4   4   4   4   4   4,20

A4   PLC industri sebagai pengendali + board kilang   ✓   ✗   ✓   –   –   –   –   –   –   gugur G2

A5   Dua board, link digital saja   ✓   ✓   ✓   2   4   4   4   4   4   3,60

   Bobot (AHP kebutuhan B100 × baris spesifikasi)   0,20   0,16   0,28   0,09   0,13   0,14   1,00

Metode: matriks keputusan berbobot. Syarat gugur (G) diperiksa lebih dulu;   Terpilih A3. A3 mendapat skor tertinggi (4,20), di atas A5 dengan link digital
alternatif yang gugur tidak diberi skor.   saja (3,60) dan A2 dengan satu board (3,24). A1 gugur di G1 dan G3. A4 (PLC
G1 bukan perangkat lunak murni di PC; G2 anggaran tunai ≤ Rp1,5 juta; G3   industri) gugur di G2 walaupun paling realistis.
berjalan tanpa laptop.   Pada analisis sensitivitas, A3 tetap teratas walaupun tiap bobot diubah ±20%.
K1 efek sinyal fisik; K2 ketepatan waktu; K3 akurasi model; K4 operasi mandiri;   Bila bobot K1 dipotong setengah, A3 mendapat 4,11 dan A5 3,78; tanpa K1,
K5 aspek fisik; K6 kinerja kendali.   keduanya 4,00. Jadi, keunggulan A3 atas A5 seluruhnya datang dari efek sinyal
   analog fisik, dan efek itulah yang ingin diukur alat ini.
Skala: 5 = memenuhi kolom Ideal; 4 = memenuhi TA dengan cadangan; 3 =
memenuhi TA; 2 = hampir memenuhi TA; 1 = tidak memenuhi.

Sumber: [1], [4] subbab 3.3.6, [8], [31] Bab 7; Lampiran B–D   12

## Slide 13

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B300, Subbab 2.3   C7 DFD M3   C8 dekomposisi M2–M6   K ICD

Diagram level 1
   Spesifikasi   Level 0   Alternatif   Level 1   Perilaku   WBS dan Gantt

Konfigurasi struktur kendali   Alat uji sistem kendali (enclosure M1)
   Log CV/MV dan indeks kinerja
file ≤ 4 kB: H, c_s, daerah, PI, rasio   10 Hz; steady-state error, overshoot
   link digital UART: D1 ukur, D2 perintah,
   D3 konfigurasi, D4 log

Data model kilang
file parameter model dinamik dari v10
   Error sinyal terukur
   M2 Board model   M3 Board
   % rentang (≤ 1%), ms
   kilang   M4 Rantai sinyal   pengendali
   model dinamik, Δt 50 ms   AI1–4: DAC → buffer → kabel   validasi, kalibrasi
Skenario gangguan proses   twisted pair 1 m → filter RC
   loop tekanan pc1–pc3   c = Hy (1 s), PI 5 loop
air laut 6–9 °C; gas 100–103%; N₂ ±0,002
   skenario, noise, valve macet
   → ADC
   pembatas, mode
   Peristiwa batas, mode, daerah
   AO1–2: arah sebaliknya
   indeks kinerja   rasio FF-1/2/3, log   waktu dan jenis
Perintah pengguna
tombol: mulai, berhenti, mode, pilih
   Status
   mode dan daerah, ≤ 1 s; layar, LED, ponsel
Injeksi gangguan manual
bias ±5%, noise, kabel putus, valve macet
   M5 Panel gangguan
   bias, kabel putus, noise,
   Perkiraan kerugian J − J*
   valve macet   untuk diskusi, bukan spesifikasi
Daya
DC, ≤ 2 masukan, ≤ 30 W
   M6 Daya
   Panas
   19 V → M2; 5 V → M3
Gangguan lingkungan   ≤ 30 W ke ruang
suhu ruang 20–30 °C, EMI, ESD

Batas sistemnya sama dengan level 0; kotak alat uji hanya dibuka menjadi modul M1–M6.

Sumber: [9], [15], [16], [30] Bab 6   13

## Slide 14

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B300, Subbab 3.1 (Tabel 3)   C7 DFD M3   C8 dekomposisi M2–M6

Kebutuhan fungsional tiap modul
Modul   Fungsi   Masukan   Luaran

   alat siap pakai di meja lab (S31,
M1 Enclosure   Wadah, panel depan, ventilasi, label “Konsep, bukan data kilang”   modul M2–M6
   S32, S36)

   Model dinamik Δt 50 ms (M2.1); loop tekanan pc1–pc3 (M2.2); skenario gangguan
   AO1–AO2, D2, D4, D3 file, tombol   AI1–AI4 (lewat DAC), D1, D3, log,
M2 Board kilang   proses (M2.3); injeksi noise dan valve macet (M2.4); file, log, dashboard ponsel
   menu, sakelar M5   status
   (M2.5); indeks kinerja J − J*, overshoot, steady-state error (M2.6)
   Validasi dan kalibrasi (M3.1); c = Hy tiap 1 s (M3.2); 5 loop PI + selektor tiap 100 ms
   AI1–AI4 (lewat ADC), D1, D3,   AO1–AO2 (lewat DAC), D2, D4,
M3 Board pengendali   (M3.3); pembatas dan back-off (M3.4); pengelola mode (M3.5); log (M3.6); kendali
   tombol   layar dan LED
   rasio FF-1/2/3 (M3.7)

   DAC 12 bit → buffer → kabel twisted pair 1 m → filter RC 1 kΩ, 10 µF, fc ≈ 16 Hz →   nilai terbaca di board penerima,
M4 Rantai sinyal   nilai digital dari board pengirim
   ADC 16 bit, 250 sampel/s   dengan error fisik

   4 sakelar putus AI1–AI4, bias 5 posisi ±5% rentang, sakelar noise, valve macet,   gangguan sinyal; posisi sakelar
M5 Panel gangguan   setelan pengguna
   UART putus   tercatat di log (S19–S21)

   Adaptor 19 V 45 W untuk board kilang, adaptor 5 V 2 A untuk sisi pengendali,   listrik dari 2 adaptor di luar   19 V, 5 V, 3,3 V DC (S30, S33,
M6 Daya
   polyfuse, sakelar utama   enclosure   S34)

Pembagian loop. Loop tekanan pc1–pc3 (konstanta waktu τ 0,92–1,19 s) dijalankan board kilang sebagai bagian lapangan, seperti pengendali lokal di kilang. Board
pengendali menutup lima loop suhu (superheat sh1–sh4 dan T_LNG), lapisan SOC, selektor, dan kendali rasio.

Sumber: [7], [31] Bab 6   14

## Slide 15

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B300, Subbab 3.2   C9 siklus kendali   G DFMEA

State diagram pengelola mode (M3.5)

   konfigurasi valid,
   kalibrasi lulus
   tombol, data valid

   INIT   MANUAL   AUTO
nyala/reset
   tombol (bumpless)

   hash, watchdog, suhu   data valid ≥ 2 s +   data tidak valid
   konfirmasi → MANUAL   (umur > 200 ms, CRC,
   reset   rentang): ≤ 300 ms

   FAULT   BACKUP

   > 10 s di BACKUP

Setelah dinyalakan, alat berada di INIT dan masuk MANUAL bila konfigurasi valid (kode hash cocok) dan kalibrasi lulus. Dari MANUAL, tombol mode memindahkan
alat ke AUTO bila data valid. Perpindahan AUTO ke MANUAL berlangsung tanpa lonjakan, karena PI mengikuti keluaran manual (tracking). Bila data tidak valid (umur
> 200 ms, CRC salah, atau di luar rentang), alat pindah dari AUTO ke BACKUP, yang menahan perintah valid terakhir paling lama 10 s, lalu ke FAULT. Hash yang
berubah, kalibrasi gagal, watchdog, atau suhu board berlebih membawa mode apa pun ke FAULT, dan FAULT hanya dapat ditinggalkan lewat reset.

Sumber: [1] Tabel 8, [26], [31] Bab 14; S06, S18   15

## Slide 16

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B300, Subbab 3.2 dan Lampiran A   C10 daftar sinyal   H 1/2 blok M4/M5, enclosure   H 2/2   O tempat beli

Pemilihan board dan konverter
 Board kilang   S01   B0   B1   B2   B3   B4   B5   B6   Skor
   Konverter terhadap S07 dan S08 (TA)

 Jetson Orin Nano Super Dev   bersyarat: diukur   Pilihan   Datasheet   Hasil
   5   5   2   3   5   4   3   4,38
 Kit   di PoC
   ADC internal ESP32,   ±60 mV pada 150–2.450 mV setelah
   gagal S07
 Raspberry Pi 3 Model B   belum diukur   2   3   3   4   5   4   4   3,24   12 bit   kalibrasi (≈ 2,6%) [17]
   ADC luar 12 bit   resolusi 2 mV pada ±4,096 V =
   gugur: memori   gagal S08
 ESP32 kedua   –   –   –   –   –   –   –   gugur   (ADS1015)   0,067% rentang
   tidak cukup
   ADC luar 16 bit, 4   gain error 0,15% maks., INL 1 LSB,   lulus
 Bobot   0,24   0,29   0,06   0,04   0,08   0,23   0,06   1,00   masukan (ADS1115)   0,125 mV/kode [15]   (hitungan)
   DAC internal ESP32, 8
   resolusi 13 mV = 0,43% rentang [17]   gagal S08
   bit
 Board pengendali   B1   B2   B3   B4   B5   B6   Skor
   ripple kecil berarti tunda filter besar;
   DAC PWM + filter RC   hampir
   perlu filter orde 2
 ESP32-DevKitC V4 WROOM-32D   5   5   5   3   4   5   4,49
   DAC luar 12 bit, 4   tidak dijual di toko Indonesia; harus   gugur (harus
 Raspberry Pi 3 Model B   2   3   4   5   4   4   3,26   keluaran (MCP4728)   impor   impor)
   DAC luar 12 bit, 1   ±2% maks. sebelum kalibrasi 11 titik;
   lulus
 Jetson Orin Nano   2   2   3   5   4   3   3,05   keluaran per modul   0,81 mV/kode; referensi = VDD 3,3 V
   (hitungan)
   (MCP4725)   [16]
 Bobot   0,38   0,08   0,05   0,10   0,31   0,08   1,00
   Terpilih: Jetson Orin Nano Super sebagai board kilang, bersyarat
Untuk board kilang, S01 (waktu hitung model ≤ 10% Δt) adalah syarat gugur. Bobot kriteria board   sampai S01 diukur di PoC; Raspberry Pi 3B dipakai hanya bila lulus
diturunkan dengan cara yang sama dari baris spesifikasi.   S01. ESP32-DevKitC V4 sebagai board pengendali karena scan
B0 akurasi model dinamik penuh; B1 periode Δt/scan; B2 daya; B3 waktu nyala; B4 file konfigurasi,   FreeRTOS yang deterministik. ADC 16 bit ADS1115 di sisi penerima
rekaman, ponsel; B5 jumlah pin masukan/keluaran (I/O); B6 ukuran.   dan DAC 12 bit MCP4725 (satu modul per sinyal) di sisi pengirim.
   MCP4728 gugur karena hanya bisa dibeli lewat impor.

Sumber: [15]–[20], [29]; Lampiran C   16

## Slide 17

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B300, Subbab 3.2 dan Lampiran B   C9 siklus kendali   C11 daya, termal   G DFMEA

Verifikasi desain: anggaran error dan latensi
 Sumber error (saluran ukur, rentang 3,0 V)   Dasar   mV   Latensi S05 (frame valid → perintah)   ms

 Sisa INL/DNL DAC setelah kalibrasi 11 titik   DNL ±0,75 LSB × 0,81 mV [16]   0,60   Frame D1 di kabel (120 B, 460,8 kbaud)   2,6

 Kuantisasi DAC   ±0,5 LSB × 0,81 mV [16]   0,40   Periksa CRC, nomor urut, umur   0,5

   c = Hy, PI, pembatas (5 loop)   5,0
 Drift gain DAC, ±10 K   3 ppm/K × 10 K × 3 V [16]   0,09

 Drift VDD 3,3 V sebagai referensi DAC, ±10 K, setelah   50 ppm/K × 10 K × 3 V [ASUMSI   Frame D2 di kabel (68 B)   1,5
   1,50
 kalibrasi   regulator]
   Tulis DAC lewat I2C 400 kHz   0,5
 Offset dan drift buffer op-amp setelah kalibrasi   [ASUMSI]   0,10
   Cadangan jitter task   1,0
 Pembebanan filter RC oleh ADC (1 kΩ / 6 MΩ), sisa setelah
   0,017% sebelum kalibrasi [15]   0,05
 kalibrasi   Jumlah (TA ≤ 100 ms)   11,1
 Drop tegangan ground (star ground, ≤ 3 mA × 84 mΩ)   [30] Bab 6   0,25
   Scan board pengendali dipicu oleh frame D1 yang tiba setiap 100 ms,
   1 LSB + 1 LSB × 0,125 mV [15] [ASUMSI   sehingga data tidak perlu menunggu satu siklus scan penuh.
 INL dan noise ADC (rerata 6 sampel)   0,25
   noise]
   Umur frame diperiksa setiap 10 ms, sehingga dua frame yang hilang
 Ketidakpastian multimeter 4½ digit pada 3 V   ±(0,05% + 2 digit) [ASUMSI]   1,70   membawa pengendali ke BACKUP dalam ≤ 220 ms (S06 ≤ 300 ms).

 Jumlah kasus terburuk (desain / dengan multimeter)   0,11% / 0,16% rentang   3,24 / 4,94
   Tunda jalur ukur total sekitar 10 + 48 + 25 + 50 ≈ 133 ms, atau 47% θ
   terkecil; PI disetel dengan θ_eff = θ + 0,13 s.
   Daya maksimum 26,0 W (S30 ≤ 30 W). Dengan konveksi alami saja,
Batas S07 TA 1% rentang = 30 mV; desain 3,24 mV (0,11% rentang), cadangan ≈ 9× (≈ 6× bila ketidakpastian
   suhu di dalam enclosure naik ≈ 18 K, di atas S36 TA 15 K, sehingga
multimeter ikut dihitung). S07 Ideal 0,1% = 3 mV belum tercapai: drift VDD sebagai referensi DAC paling
   aliran udara kipas board kilang diperlukan.
besar, sehingga kolom Ideal memerlukan referensi tegangan terpisah dan multimeter 6½ digit.
Gain error MCP4725 (±2% maks.) melewati S07 sebelum kalibrasi, sehingga kalibrasi 11 titik wajib dijalankan
tiap alat dinyalakan.

Sumber: [15], [16], [30], [31] Bab 8; perhitungan tim   17

## Slide 18

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B300, Lampiran D   O tempat beli   C13 ekonomi   J biaya

Daftar komponen (BOM) dan biaya
 Item   Kategori   Jml   Harga satuan   Subtotal   Lead time   Sumber
 Milik tim: ESP32-DevKitC V4 (pengendali), Jetson Orin Nano Super   Elektronik,
   3   Rp0   Rp0   ada   nilai ganti dicatat di slide 38 [20], [23], [29]
 (kilang), adaptor 19 V 45 W   daya
 Modul ADC 16 bit 4 kanal ADS1115   Elektronik   2   Rp25.000   Rp50.000   2–3 hari   Tokopedia [T4]
 Modul DAC 12 bit MCP4725 (4 kilang, 2 pengendali)   Elektronik   6   Rp21.000   Rp126.000   2–3 hari   Tokopedia [T2]
 OLED 0,96 inci I2C (SSD1306)   Elektronik   2   Rp35.000   Rp70.000   2–3 hari   Tokopedia [T5]
 Op-amp MCP6002/LMV358 (bukan LM358), R 1 kΩ, C 10 µF   Elektronik   1   Rp50.000   Rp50.000   1 hari   Jaya Plaza [ASUMSI]
 PCB rantai sinyal + panel gangguan, 2 × 100 cm²   Elektronik   2   Rp120.000   Rp240.000   2 minggu   Rp1.200/cm² [22]
 Sakelar, sakelar putar bias, tombol, LED   Mekanik   1   Rp120.000   Rp120.000   2–3 hari   Tokopedia [T10]; Jaya Plaza [ASUMSI]
 Sakelar daya, LED daya, polyfuse 5 V   Daya   1   Rp25.000   Rp25.000   2–3 hari   Jaya Plaza [ASUMSI]
 Konektor berkunci beda jenis (19 V, 5 V, analog, UART), kabel twisted pair   Mekanik   1   Rp55.000   Rp55.000   2–3 hari   Tokopedia [T6] [T7]
 Enclosure ABS ±250 × 190 × 80 mm, panel depan, dudukan   Mekanik   1   Rp250.000   Rp250.000   1 minggu   Jaya Plaza [ASUMSI]
 Adaptor 5 V 2 A untuk pengendali dan kabel USB   Daya   1   Rp60.000   Rp60.000   2–3 hari   Tokopedia [T11] [ASUMSI]
 Kartu microSD 32 GB   Elektronik   1   Rp88.000   Rp88.000   2–3 hari   Tokopedia [T8]
 Logic analyzer 24 MHz 8 kanal (pinjam lab)   Alat uji   1   Rp0   Rp0   ada   pinjam lab [24]; Tokopedia [T9]
 ESP32-DevKitC cadangan (dibeli bila board rusak)   Cadangan   1   Rp0   Rp0   1 hari   Tokopedia Rp115.000 [T1]

 Total anggaran tunai   Rp1.247.500   sisa Rp252.500 dari Rp1.500.000

Anggaran tunai = subtotal Rp1.134.000 + dana kontingensi 10% Rp113.500 [ASUMSI] (komponen rusak, ongkos kirim). Harga tanpa label dicek di toko daring pada 19 Des. 2026; harga bertanda [ASUMSI]
adalah perkiraan tim dan dipastikan saat memesan.
Bila harga ADC dan DAC naik dua kali, total menjadi Rp1.441.100, masih di bawah batas. Bila harga PCB naik dua kali, total Rp1.511.500; mitigasinya M4 dan M5 digabung dalam satu PCB. Biaya
pengembangan termasuk tenaga kerja ada di B100: Rp37,41 juta.

Sumber: [22]–[24], harga lain [ASUMSI]; BOM lengkap di hardware/bom.csv   18

## Slide 19

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B300, Subbab 4 (Tabel 4)   C14 rencana uji   H 1/2 blok M4/M5, enclosure   H 2/2

Proof of Concept (PoC): rencana
Proof of concept   Setup uji   Kriteria lulus   Kapan

Demonstrasi end-to-end: 1 loop tertutup   board kilang → DAC → kabel → ADC → board pengendali →   loop berjalan 10 menit; kabel dicabut → BACKUP
   W1
(T_LNG)   perintah → board kilang   lalu FAULT; log bisa diunduh

Model dinamik di board kilang (S01)   Δt 50 ms, pin uji TP1 + logic analyzer   waktu hitung ≤ 10% dari Δt pada beban penuh   L2–L4

Rantai sinyal 1 kanal (S07, S08)   DAC → buffer → kabel 1 m → RC → ADC; multimeter, 11 titik   error ≤ 1% rentang setelah kalibrasi   L2–L3

Link UART, frame D1 (S05, S12)   kabel twisted pair 1 m, log 1 jam   frame rusak ≤ 0,1%; D1 ≈ 2,6 ms   L4

Waktu nyala board kilang (S23)   stopwatch, diulang 10 kali   ≤ 120 s   L2

Pilihan board kilang masih bersyarat sampai waktu hitungnya diukur pada PoC; Raspberry Pi 3B dipakai hanya bila lulus S01.
PCB baru dipesan setelah PoC rantai sinyal lulus (3.1 bergantung pada 2.2). Bila PCB baru tiba setelah 4 minggu, float jalur kritis habis; mitigasinya adalah rantai
sinyal sementara di PCB lubang.

Sumber: [3], [20], [24]; WBS 2.1–2.3   19

## Slide 20

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B300, Subbab 4 (Gambar 6)   C15 WBS   C16   J biaya

Gantt sampai B500
   L1   L2   L3   L4   W1   W2   W3   W4   W5   W6   W7   W8   W9   W10   W11   W12   W13   W14   W15   W16

1.1 Dokumen B200/B300 ditandatangani (B+Y)   1 mgg
1.2 Validasi masalah dengan pengguna (B)   3 mgg
2.1 Model kilang di board kilang, ukur S01 (Y)   3 mgg
2.2 Rantai sinyal 1 kanal di board uji, ukur S07 (B)   2 mgg
2.3 Link UART, frame D1, ukur S12 dan S05 (B)   1 mgg
3.1 Desain skema dan PCB M4/M5 (B)   2 mgg
3.2 Pesan dan kirim PCB (B)   2 mgg
3.3 Pengadaan modul BOM (Y)   1 mgg
3.4.1 Perangkat lunak M3: validasi, kalibrasi, c = Hy, PI (B)   3 mgg
3.4.2 Perangkat lunak M3: mode, BACKUP, rasio, log (B)   2 mgg
3.5 Perangkat lunak board kilang M2 (I/O, file, ponsel) (Y)   4 mgg
3.6 Enclosure, panel depan, ventilasi (Y)   2 mgg
3.7 Rakit PCB dan uji unit M4/M5 (B)   1 mgg
3.8 Integrasi dan kalibrasi (B+Y)   1 mgg
3.9 Dokumen B400 dan Monev B400 (W7) (B+Y)   1 mgg
4.1.1 Uji verifikasi A, B, G (waktu, saluran sinyal, model) (B+Y)   2 mgg +1
4.1.2 Uji verifikasi C–F, H, I (kendali, injeksi, operasi, fisik,
   2 mgg
kinerja di model, skenario) (B+Y)
4.2 Uji ketahanan 8 jam (Y)   1 mgg
4.3 Validasi prototipe dengan pengguna (B)   1 mgg
4.4 Dokumen B500 dan Monev B500 (W14) (B+Y)   1 mgg
5.1 Makalah, poster, video, slide EE Days (B+Y)   1 mgg
5.2 Revisi dan tanda tangan B-series (W16) (B+Y)   1 mgg

   Natal Tahun Baru   Idulfitri ≈ 9 Mar. [34]

   B200–B300 20 Des.   Monev B400 W7   Monev B500 W14   B-series W16
Angka di batang = durasi (mgg = minggu; +1 = melewati libur Idulfitri). Merah = jalur kritis (float ≤ 1 minggu): 2.2 → 3.1 → 3.2 → 3.7 → 3.8 → 3.9 → 4.1.1 → 4.1.2 → 4.4 → 5.1 → 5.2. Biru muda = float. Abu-abu = libur.

Sumber: [4] subbab 7.2; [34]; jalur kritis dari WBS   20

## Slide 21

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B300, Lampiran E   G DFMEA   C12 keselamatan

Risiko proyek dan batas produk
Risiko   P   D   P×D   Pemicu   Mitigasi   PJ

   profiling dan reduksi model; Δt 100 ms (= periode scan) bila S39 diubah; Pi 3B
Board kilang tidak memenuhi S01   3   5   15   waktu hitung > 10% Δt di PoC (Jan. 2027)   Y
   bila lulus

PCB terlambat   3   4   12   belum diterima 2 minggu setelah pesan   pesan di W3; rantai sinyal sementara di PCB lubang (perfboard)   B

Error DAC melebihi anggaran   2   3   6   T-S07 awal > 0,5% setelah kalibrasi   kalibrasi 11 titik; DAC cadangan; turunkan rentang   B

Panas di dalam enclosure   2   4   8   kenaikan > 15 K atau board kilang throttling   ventilasi bawah–atas; mode 15 W; kipas 5 V   Y

Pengguna belum menjawab validasi   3   3   9   tidak ada jawaban sebelum W1   pembimbing akademik sebagai pengguna pengganti; catat apa adanya   B

Model dinamik dari v10 belum stabil   pada akhir L3, waktu hitung model belum bisa   model diuji dulu di laptop; Δt 100 ms diputuskan hari itu juga; lingkup model
   4   5   20   Y
atau terlambat   diukur   dikurangi
I/O I2C di board kilang   waktu baca ADS1115 + tulis DAC > 2,5 ms per Δt
   3   4   12   I/O di thread terpisah; baca ADS1115 mode continuous; DAC dibagi ke 2 bus I2C   Y
menghabiskan anggaran S01   (separuh anggaran S01)
   op-amp, sakelar, dan konektor dibeli di Jaya Plaza; ESP32 cadangan tetap
Harga modul naik   2   2   4   anggaran tunai > Rp1,5 juta saat pesan   Y
   tidak dibeli

Batas produk: target TRL 4, yaitu teknologi sudah diuji di lab; offline, tidak tersambung ke kilang dan tidak memakai data kilang; model dinamik mendekati v10
dengan error yang dibatasi S37–S38; tanpa sertifikasi. Alat selalu berlabel konsep dan tidak dipakai untuk keputusan operasi kilang.
P = peluang, D = dampak, skala 1–5 [ASUMSI]; PJ = penanggung jawab.

Sumber: [3], [31] Bab 4, 14   21

## Slide 22

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B200, Lampiran E; B300, Lampiran F   E 1/3 alasan spesifikasi   E 2/3   E 3/3   F 1/3 prosedur uji   F 2/3   F 3/3

Matriks ketertelusuran
Masalah → tujuan → kebutuhan → fungsi (B100)   Spesifikasi (B200)   Elemen desain (B300)

P1 → O1 → N1 Kinerja ekonomi → F1 Penyesuaian   M2.1 model dinamik; M2.3 skenario; M3 siklus 100 ms/1 s; M2 Δt 50 ms;
   S04, S11, S15, S37, S38, S40, S43, S44, S45
operasi   M3.2–M3.5; M4 rantai sinyal; M3.1 kalibrasi

   M3.2 aturan daerah, M3.3 selektor; M3.2–M3.5; M2.1 model dinamik; M3.3
P2 → O2 → N2 Pemenuhan batas proses (gugur) →   S07, S08, S09, S14, S16, S17, S19, S20, S21,
   selektor kapasitas, M2.3 skenario; M4 rantai sinyal; M3.1 kalibrasi; M5 panel
F2 Pembatasan operasi   S41, S42
   gangguan; M2.4 injeksi

P3 → O3 → N3 Perintah tepat waktu (gugur) → F3   M2.1 model dinamik; M2 Δt 50 ms; M3 siklus 100 ms/1 s; M4 rantai sinyal;
   S01, S02, S03, S05, S10, S12, S13, S39
Pembaruan perintah   M3.1 kalibrasi

P4 → O4 → N4 Kemudahan penggunaan → F4   M1 enclosure, kartu petunjuk; M2.5 file dan ponsel; M3.6 log; M3 layar dan
   S06, S18, S23, S24, S28
Status dan mode   LED; M3.1 validasi, M3.5 mode; M3.3 tracking PI

P5 → O5 → N5 Bukti kinerja → F5 Perekaman hasil   S22, S25, S26, S27, S29, S35, S36   M2.5 file dan ponsel; M3.6 log; M2.6 indeks kinerja; M6 daya; M1 enclosure

Batasan B100   S30, S31, S32, S33, S34   M6 daya; M1 enclosure

Setiap spesifikasi S01–S45 diverifikasi oleh uji T-S01…T-S45 di B500. Tidak ada kebutuhan tanpa spesifikasi, dan tidak ada spesifikasi tanpa asal.

Sumber: B200 Tabel E1; B300 Tabel F1   22

## Slide 23

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
B200, Lampiran C (bukan spesifikasi)   A angka model   J biaya

Perkiraan dampak

0,65   USD/jam   281,4   USD/jam   417,2   USD/jam

rugi terburuk SOC, hanya noise ukur   rugi terburuk, back-off + error ukur acak,   rugi terburuk yang sama pada T_LNG 0,6 K
   T_LNG 0,4 K (1,54% J*)   (2,29% J*)

 Cara membaca
 Bila alat uji menunjukkan bahwa rantai sinyal fisik menghasilkan error setara 0,6 K, bukan 0,4 K, kerugian terburuk naik sekitar 136 USD/jam. Pada
 8.000 jam operasi per tahun [ASUMSI], nilai maksimumnya sekitar 1,09 juta USD per tahun, tanpa diskonto.
 Angka ini gambaran skala, bukan janji penghematan; hasil sebenarnya bergantung pada kilang dan prosedur operasi standarnya.

Angka berasal dari model v10, bukan dari kilang. Biaya terendah nominal J* = 18.219,95 USD/jam (bahan bakar 11.663,05 + CO₂ 6.556,90). Penghematan dari
pengaturan komposisi refrigeran: 163,25 USD/jam (0,90% J*).

Sumber: [9]; 8.000 jam/tahun [ASUMSI]   23

## Slide 24

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Lampiran:
Ringkasan   L riwayat   M singkatan   N 1/2 referensi   N 2/2

Kesimpulan dan rencana berikutnya
   Kapan   Kegiatan
 Kesimpulan
 1) Produk: alat uji HIL. B200 menetapkan 45 spesifikasi alat (S01–
 S45), 19 di antaranya wajib lulus.   20 Des. 2026   B200 rev. 003 dan B300 rev. 002 ditandatangani
 2) Dari lima arsitektur yang dibandingkan, arsitektur A3 dipilih dengan
 skor 4,20; board kilang masih bersyarat sampai waktu hitungnya   L2–L4 (libur)   PoC: S01, S07, S08, S05, S12, S23
 diukur pada PoC.
 3) Error saluran ukur 3,24 mV (0,11% rentang), perintah keluar 11,1 ms   W1   PoC demonstrasi end-to-end: 1 loop tertutup (T_LNG)
 setelah data valid, daya maksimum 26,0 W, anggaran tunai
 Rp1.247.500 dari batas Rp1,5 juta; jalur kritis selesai satu minggu
 sebelum Monev B500.   W1–W7   Implementasi; Monev B400 (W7)

   W7–W14   Pengujian; Monev B500 (W14)

   W16   Dokumen B ditandatangani
 Validasi masalah: dijawab 20 Des. 2026
 Jawaban pembimbing industri, dicatat apa adanya:
 “Hi Ben dan Yoga, menurut saya test bench ini produk yang menarik yang saya rasa
 sudah sejalan dengan diskusi saya di awal-awal dengan Pak Nur. Saya ada terfikir
 beberap masukan. Tapi, untuk tahap sekarang, kita construct dulu apa yang sudah
 direncanakan ini.”

Sumber: [3], [4] subbab 6.1, 7.2   24

## Slide 25

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran   ← slide utama terakhir

Daftar lampiran dan slide cadangan
C1 Waktu alat uji dan sistem kendali   slide 26 · dari 9   D Matriks tradeoff spesifikasi   slide 45 · dari 8

C2 Saluran sinyal   slide 27 · dari 9   E Alasan dan sumber tiap spesifikasi (1/3)   slide 46 · dari 9

C3 Kinerja sistem kendali dan injeksi gangguan sinyal   slide 28 · dari 9   E Alasan dan sumber tiap spesifikasi (2/3)   slide 47 · dari 9

C4 Pengoperasian dan rekaman data   slide 29 · dari 9   E Alasan dan sumber tiap spesifikasi (3/3)   slide 48 · dari 9

C5 Fisik, daya, dan lingkungan   slide 30 · dari 9   F Prosedur verifikasi tiap spesifikasi (1/3)   slide 49 · dari 10

C6 Model kilang, kinerja di model, dan gangguan proses   slide 31 · dari 9   F Prosedur verifikasi tiap spesifikasi (2/3)   slide 50 · dari 10

C7 DFD level 2: board pengendali (M3)   slide 32 · dari 13   F Prosedur verifikasi tiap spesifikasi (3/3)   slide 51 · dari 10

C8 Dekomposisi M2, M4, M5, M6 dan diagram alir M2   slide 33 · dari 13   G DFMEA ringkas   slide 52 · dari 15

C9 Urutan kejadian dalam satu siklus kendali 100 ms   slide 34 · dari 15   H Diagram blok M4/M5, tata letak, dan termal (1/2)   slide 53 · dari 16

C10 Daftar sinyal dan antarmuka   slide 35 · dari 16   H Enclosure, panel depan, dan ventilasi (2/2)   slide 54 · dari 16

C11 Daya, termal, ukuran, massa, dan enclosure   slide 36 · dari 17   I Alur data di kilang sungguhan, dan pembanding   slide 55 · dari 2

C12 Keselamatan, keandalan, dan standar   slide 37 · dari 21   J Biaya pengembangan dan aliran nilai   slide 56 · dari 4

C13 Ekonomi dan kemudahan produksi   slide 38 · dari 18   K Antarmuka komunikasi digital (ICD ringkas)   slide 57 · dari 11

C14 Rencana uji dan validasi   slide 39 · dari 10   L Dokumen, bimbingan, persetujuan, dan lisensi   slide 58 · dari 3

C15 Struktur rincian kerja (WBS) (1/2)   slide 40 · dari 20   M Daftar singkatan   slide 59 · dari 24

C16 Struktur rincian kerja (WBS) (2/2)   slide 41 · dari 20   N Referensi (1/2)   slide 60 · dari 24

A Angka model (masukan alat uji)   slide 42 · dari 2   N Referensi (2/2)   slide 61 · dari 24

B Hierarki kebutuhan dan asal bobot   slide 43 · dari 3   O Tempat membeli komponen   slide 62 · dari 16

C Asal konsep dan perbandingan alternatif   slide 44 · dari 5   P Dasar bentuk produk: syarat, aturan TA, dan contoh   slide 63 · dari 6

C = slide cadangan (rincian slide utama), A–P = lampiran. Tiap baris bisa diklik; “dari” = slide utama yang menunjuk ke sini.
   25

## Slide 26

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Cadangan C1 · B200, Subbab 2.2 (register 1/6): A Waktu alat uji dan sistem kendali   ← slide 9   daftar lampiran

Waktu alat uji dan sistem kendali
ID   Besaran   TA   Ideal   N   Instrumen uji

   Waktu hitung model sebagai persen dari Δt (model berjalan real-
S01   ≤ 10%   ≤ 5%   N3   pin uji + logic analyzer
   time 1:1)

S02   Periode scan nominal loop kendali (lapisan PI)   100 ms   50 ms   N3   pin uji + logic analyzer

S03   Jitter periode scan (persentil 99 |Ts − nominal|)   ≤ 10 ms   ≤ 1 ms   N3   logic analyzer 24 MHz [24]

S04   Periode lapisan setpoint (c = Hy) dan kendali rasio   1s   1s   N1   logic analyzer

S05   Latensi sejak frame ukur valid diterima sampai perintah keluar   ≤ 100 ms   ≤ 20 ms   N3   logic analyzer

S06   Waktu sampai masuk BACKUP, sejak data mulai tidak valid   ≤ 300 ms   ≤ 250 ms   N4   logic analyzer

Kondisi uji umum: suhu ruang 20–30 °C, catu nominal, warm-up 15 menit, tanpa injeksi gangguan sinyal, mode AUTO. Satu baris = satu besaran = satu angka. Urutan
register: perangkat keras S01–S36, model kilang S37–S45.

Sumber: [1], [3], [9]; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus   26

## Slide 27

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Cadangan C2 · B200, Subbab 2.2 (register 2/6): B Saluran sinyal   ← slide 9   daftar lampiran

Saluran sinyal
ID   Besaran   TA   Ideal   N   Instrumen uji

S07   Error total saluran ukur analog setelah kalibrasi   ≤ 1% rentang   ≤ 0,1% rentang   N2   multimeter 4½ digit + log

   ≤ 0,002%
S08   Perubahan terkecil yang terbaca (resolusi) saluran ukur analog   ≤ 0,05% rentang   N2   log kode ADC 10 Hz + skrip
   rentang

S09   Jumlah sinyal ukur yang melewati konversi analog fisik   ≥4   ≥ 14   N2   daftar sinyal + log

S10   Jumlah sinyal perintah yang melewati konversi analog fisik   ≥2   ≥ 16   N3   daftar sinyal + log

S11   Jumlah sinyal ukur yang sampai ke pengendali (analog + digital)   31   31   N1   log + skrip

S12   Data ukur atau perintah hilang atau rusak tanpa injeksi gangguan   ≤ 0,1%   ≤ 0,01%   N3   log + skrip

S13   Error total saluran perintah analog setelah kalibrasi   ≤ 1% rentang   ≤ 0,1% rentang   N3   multimeter 4½ digit + log

Dalam satuan fisik: 1% rentang AI1 = 0,2 K pada T_LNG (rentang −165…−145 °C); 0,05% = 0,01 K.

Sumber: [1], [3], [9]; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus   27

## Slide 28

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

Cadangan C3 · B200, Subbab 2.2 (register 3/6): C Kinerja sistem kendali, D Injeksi gangguan sinyal

Kinerja sistem kendali dan injeksi gangguan sinyal
 ID   Besaran   TA   Ideal   N   Instrumen uji

   Overshoot CV pada perubahan setpoint (step) 5% rentang, tiap
 S14   ≤ 15%   ≤ 5%   N2   log CV 10 Hz + skrip
   loop
   Settling time 2% di alat uji, dibanding simulasi acuan dengan PI
 S15   ≤ 120%   ≤ 105%   N1   log CV + skrip
   yang sama

 S16   Waktu pindah daerah operasi setelah syaratnya terpenuhi   ≤3s   ≤1s   N2   log mode dan daerah

   Perpindahan daerah yang keliru akibat noise, per jam (diamati ≥ 8
 S17   ≤1   0   N2   log daerah 10 Hz + skrip
   jam)

 S18   Lonjakan perintah (bump) saat pindah AUTO ↔ MANUAL   ≤ 1% rentang   ≤ 0,1% rentang   N4   log perintah 10 Hz + skrip

   Jenis gangguan sinyal yang dapat disuntikkan saat uji berjalan
 S19   ≥4   ≥6   N2   log peristiwa + daftar periksa
   (bias, noise, kabel putus, valve macet)

 S20   Akurasi bias yang disuntikkan   ±1% rentang   ±0,1% rentang   N2   multimeter + log

 S21   Rentang bias yang dapat disuntikkan   ±5% rentang   ±10% rentang   N2   multimeter
Loop pada S14–S15: 5 loop PI (superheat PR1, PR2, LR, SR dan T_LNG), setpoint-nya dari lapisan c = Hy tiap 1 s; CV yang melewati saluran analog: T_LNG, superheat SR, tekanan
discharge PR, daya motor LR (batas). MV dan daftar lengkapnya di slide 35. Steady-state error CV dibaca di model (S40).

Sumber: [1], [3], [9]; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus   Kembali:   ← slide 9   daftar lampiran   28

## Slide 29

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Cadangan C4 · B200, Subbab 2.2 (register 4/6): E Pengoperasian dan rekaman   ← slide 9   daftar lampiran

Pengoperasian dan rekaman data
ID   Besaran   TA   Ideal   N   Instrumen uji

   Waktu memuat konfigurasi struktur kendali baru, tanpa
S22   ≤ 5 menit   ≤ 1 menit   N5   stopwatch
   memprogram ulang
   Waktu nyala sampai siap uji (kedua layar menampilkan INIT
S23   ≤ 120 s   ≤ 60 s   N4   stopwatch
   selesai), tanpa komputer luar

S24   Waktu pembaruan tampilan status   ≤1s   ≤ 0,2 s   N4   logic analyzer

   Isian wajib di rekaman tiap uji (hash konfigurasi, skenario, CV/MV
S25   5 dari 5   5 dari 5   N5   skrip audit log
   10 Hz, event, indeks kinerja)
   Keterulangan CV steady state antar 3 percobaan (selisih terbesar
S26   ≤ 1% rentang   ≤ 0,1% rentang   N5   log + skrip
   terhadap rerata)

S27   Error indeks kinerja di alat uji terhadap hitung ulang dari log   ≤ 1%   ≤ 0,1%   N5   log + skrip

   Waktu pasang dari enclosure tertutup sampai mode AUTO tampil,
S28   ≤ 15 menit   ≤ 5 menit   N4   stopwatch
   oleh orang luar tim

S29   Operasi kontinu tanpa FAULT, reset, atau kehilangan log   ≥ 8 jam   ≥ 24 jam   N5   log + skrip
Bahasa tampilan, kartu petunjuk, dan log: Bahasa Indonesia, istilah teknik dalam bahasa Inggris; diperiksa bersama T-S28.

Sumber: [1], [3], [9]; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus   29

## Slide 30

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Cadangan C5 · B200, Subbab 2.2 (register 5/6): F Fisik, daya, dan lingkungan   ← slide 9   daftar lampiran

Fisik, daya, dan lingkungan
ID   Besaran   TA   Ideal   N   Instrumen uji

S30   Daya listrik total, dijumlah di semua masukan DC   ≤ 30 W   ≤ 20 W   bts   meter daya DC

   ≤ 350 × 250 ×   ≤ 300 × 200 × 80
S31   Ukuran luar (p × l × t)   bts   jangka sorong
   120 mm   mm

S32   Massa tanpa adaptor   ≤ 2,5 kg   ≤ 1,5 kg   bts   timbangan digital

S33   Jumlah masukan catu DC dari luar enclosure   ≤2   1   bts   inspeksi

S34   Tegangan tertinggi di dalam enclosure   ≤ 20 V DC   ≤ 20 V DC   bts   multimeter

   Rentang suhu ruang tempat alat tetap memenuhi S01–S34 dan
S35   20–30 °C   15–35 °C   N5   termometer ruang + log
   S37–S45 (non-condensing)

S36   Kenaikan suhu udara di dalam enclosure pada daya maksimum   ≤ 15 K   ≤ 10 K   N5   termokopel + log suhu board

bts = batasan B100. Penyimpanan dan pengangkutan: −10–50 °C, kelembapan ≤ 80% non-condensing [ASUMSI], tidak diuji di B500.

Sumber: [1], [3], [9]; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus   30

## Slide 31

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

Cadangan C6 · B200, Subbab 2.2 (register 6/6): G Model kilang, H Kinerja di model kilang, I Gangguan proses

Model kilang, kinerja di model, dan gangguan proses
 ID   Besaran   TA   Ideal   N   Instrumen uji

   Error terbesar nilai steady-state CV dan MV model kilang dibanding   log model 10 Hz + file v10 +
 S37   ≤ 5% rentang   ≤ 1% rentang   N1
   v10, pada gangguan yang sama   skrip
   Selisih konstanta waktu tiap loop di model kilang dibanding model
 S38   ±20%   ±5%   N1   log model + skrip identifikasi
   acuannya

 S39   Periode hitung model kilang (Δt)   ≤ 50 ms   ≤ 10 ms   N3   pin uji + logic analyzer

 S40   Steady-state error CV (nilai proses di model, bukan hasil baca ADC)   ≤ 1% rentang   ≤ 0,1% rentang   N1   log nilai proses + skrip

   Sampel nilai proses di model yang melewati batas proses, tanpa injeksi
 S41   0   0   N2   log model + skrip
   gangguan sinyal
   Laju gas yang tercapai dibanding kapasitas maksimum model, saat
 S42   ≥ 95%   ≥ 99%   N2   log model
   permintaan melebihi kapasitas itu

 S43   Rentang suhu air laut yang dapat dijalankan   6–9 °C   3–9 °C   N1   log model 10 Hz + skrip

 S44   Rentang laju gas masuk terhadap nominal   100–103%   90–110%   N1   log model 10 Hz + skrip

 S45   Rentang fraksi nitrogen gas masuk   ±0,002   ±0,005   N1   log model 10 Hz + skrip
Kelompok I adalah masukan skenario (gangguan), bukan CV atau MV; titik uji ditulis sebagai rentang. S40–S42 dibaca dari log nilai proses di model.

Kapasitas maksimum (S42): laju gas tertinggi yang masih memenuhi semua batas proses di model, ≈ 107,8% dari nominal pada suhu air laut 9 °C [9]. Permintaan 110% adalah kondisi
uji overload yang ditetapkan tim di B100 [1]; pengendali harus menurunkan laju gas ke ≥ 95% kapasitas maksimum tanpa melanggar batas (S41).

Sumber: [1], [3], [9]; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus   Kembali:   ← slide 9   daftar lampiran   31

## Slide 32

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Cadangan C7 · B300, Subbab 3.1   ← slide 13   daftar lampiran

DFD level 2: board pengendali (M3)
Masukan: 31 sinyal ukur, D3, tombol mode · Keluaran: ≈ 16 setpoint (sudah dibatasi), 3 setpoint rasio, D4 log · Fungsi: lihat diagram

   31 sinyal   dibaca
   M3.1 Terima data dan validasi   D3 Konfigurasi (H, c_s, daerah, batas, PI, rasio, hash)
  Board kilang   cek CRC, nomor urut, umur > 200 ms, rentang;   Pengguna
   kalibrasi
   mode
   y: 17 pengukuran

   M3.5 Pengelola mode
   M3.2 c = Hy   INIT, MANUAL, AUTO, BACKUP, FAULT
   H sesuai daerah operasi R1/R2, tiap 1 s   mode, perintah manual

   c: 4 nilai (R1) atau 3 (R2)

   M3.7 Kendali rasio FF-1/2/3
   M3.3 PI + selektor   PI rasio pada aliran make-up refrigeran, 1 s
   5 loop, 100 ms; anti-windup; batas kapasitas
   3 setpoint rasio

   u: ≈ 16 setpoint

   M3.6 Log
   M3.4 Pembatas dan back-off   peristiwa, mode, daerah; ringkasan 1 Hz
  Board kilang
   batas mutlak; laju perubahan ≤ 1% rentang/s

   u terbatas
   Log (kartu memori board kilang, lewat D4)

Sumber: [9], [12], [13], [26]   32

## Slide 33

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Cadangan C8 · B300, Subbab 3.2   ← slide 13   daftar lampiran

Dekomposisi M2, M4, M5, M6 dan diagram alir M2
• M2 board kilang: M2.1 perhitungan model x[k+1] = f(x[k], u, d), Δt = 50   Perhitungan melewati
  ms; M2.2 loop tekanan pc1–pc3; M2.3 skenario gangguan proses (S43–   Mulai   tenggat 50 ms → kejadian
   dicatat; 3 kali berturut-turut
  S45); M2.4 injeksi noise dan valve macet; M2.5 file, log, dashboard web di   → FAULT
  ponsel; M2.6 indeks kinerja (steady-state error, overshoot, J − J*).
• M4 rantai sinyal: M4.1 konversi D/A 12 bit; M4.2 buffer op-amp; M4.3 filter   Muat model + D3; cek hash
  RC, H(s) = 1/(1 + sRC), R = 1 kΩ, C = 10 µF, fc = 15,9 Hz; M4.4 konversi A/D
  16 bit, 250 SPS, 4 kanal bergiliran; M4.5 kalibrasi 11 titik.
• M5 panel gangguan: M5.1 sakelar pemutus AI1–AI4; M5.2 sakelar putar
   Tunggu tick 50 ms
  bias 5 posisi (pembagi tegangan resistor tetap); M5.3 noise; M5.4 valve
  macet; posisi sakelar tampil di layar dan tercatat di log.
• M6 daya: M6.1 masukan 19 V dan 5 V (konektor beda jenis); M6.2
   Baca AO1–2 dan D2
  distribusi 3,3 V; M6.3 sakelar utama, polyfuse 5 V, LED daya.
• M4 dan M6 tidak punya mode atau logika keadaan, jadi perilakunya cukup
  dinyatakan lewat S07–S13 dan S30–S34, tanpa state diagram.
   Hitung model, injeksi M5

   Tulis AI1–4; tiap 100 ms kirim D1
   tidak
   ya
   Log; tombol berhenti?   Selesai

Sumber: [15], [16], [30], hardware/desain.md   33

## Slide 34

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Cadangan C9 · B300, Subbab 3.2 (lanjutan)   ← slide 15   daftar lampiran

Urutan kejadian dalam satu siklus kendali 100 ms
   0   2   4   6   8   10   12   14   16   18   20 ms

M2 Board kilang
model dihitung tiap 50 ms
   hitung ≤ 5 ms (S01); hitungan berikutnya di t = 50 ms

M4 Rantai sinyal
DAC → kabel → RC → ADC
   konstanta waktu filter RC τ = 10 ms; ADC 250 SPS, 4 kanal bergiliran

Link UART
frame D1 dan D2
   D1 2,6 ms
   D2 1,5
M3 Board pengendali
tick 100 ms
   c = Hy, PI 5,0   DAC 0,5
   CRC, umur 0,5   jitter 1,0
M5 Panel gangguan
kapan saja
   sakelar putus/bias:
   efek di sampel ADC
   berikutnya

Data valid sampai perintah keluar: 11,1 ms (anggaran S05 ≤ 100 ms). Setelah itu M3 menunggu tick berikutnya; M2 tetap menghitung tiap 50 ms.
Umur frame diperiksa tiap 10 ms (batas 200 ms): bila dua frame hilang → BACKUP dalam ≤ 220 ms (S06 ≤ 300 ms); 10 s di BACKUP → FAULT (slide 15).

Sumber: [15], [16], [30] Bab 6; anggaran S05 di slide 17   34

## Slide 35

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Cadangan C10 · B300, Lampiran C   ← slide 16   daftar lampiran

Daftar sinyal dan antarmuka
 Kode   Sinyal   Arah   Rentang   Laju   Antarmuka lain
   •   Frame: 0xAA 0x55 | nomor urut (1 B) | jenis (1 B) | panjang (1
 AI1   Suhu LNG keluar penukar subcooling, T_LNG   kilang → kendali   −165 … −145 °C → 0–3,0 V   10 Hz
   B) | data float32 little-endian | CRC-16/CCITT (2 B)
   •   8N1, 460,8 kbaud; D1 120 B = 2,6 ms, D2 68 B = 1,5 ms;
 AI2   Superheat suction SR   kilang → kendali   0 … 30 K → 0–3,0 V   10 Hz
   beban tiap arah ≈ 3% [hitung]
   •   batas umur frame 200 ms; nomor urut berulang atau
 AI3   Tekanan discharge PR   kilang → kendali   15 … 30 bar → 0–3,0 V   10 Hz
   melompat = tidak valid; kabel twisted pair 1 m, TX/RX
   masing-masing berpasangan dengan GND; full duplex,
 AI4   Daya motor LR   kilang → kendali   0 … 40 MW → 0–3,0 V   10 Hz
   tanpa transceiver
   •   M6 → M2: 19 V ≤ 25 W (konektor barrel); M6 → M3: 5 V ≤
 AO1   Perintah daya kompresor SR (MV loop T_LNG)   kendali → kilang   0 … 100% → 0–3,0 V   10 Hz
   1,3 W (USB); konektornya tidak bisa tertukar
   •   Tombol → M2/M3: biner, debounce 20 ms [ASUMSI]; layar
 AO2   Perintah bukaan valve rasio FF-1   kendali → kilang   0 … 100% → 0–3,0 V   1 Hz
   OLED I2C, ≤ 1 s (S24)
   •   Analog: 6 sinyal + 6 jalur return di satu konektor; UART di
 D1   27 pengukuran lain (SOC dan batas)   kilang → kendali   float32, ≤ 120 B per frame   10 Hz
   konektor terpisah
 D2   14 perintah lain (setpoint, FF-2, FF-3)   kendali → kilang   float32, ≤ 68 B per frame   10 Hz   •   M2 → akses jarak jauh: Wi-Fi, dashboard web read-only,
   dengan password, tren 1 Hz, unduh log
   sesuai   •   Pin: Jetson header 40 pin (I2C 3/5, UART 8/10); ESP32
 D3   Konfigurasi (H, c_s, daerah, batas, PI, rasio, hash)   kilang → kendali   ≤ 4 kB, sekali muat
   perlu   GPIO21/22, 17/16 [pinmux dipastikan B400]
 D4   Log pengendali (mode, daerah, peristiwa)   kendali → kilang   64 B per frame   1 Hz

   Sakelar gangguan (kabel putus ×4, noise, valve
 F1   panel → kedua board   biner 3,3 V   saat uji
   macet, UART putus)
   −5, −2,5, 0, +2,5, +5% rentang
 F2   Sakelar putar bias 5 posisi + pemilih saluran   panel → AI1–AI4   saat uji
   (±150 mV)

Empat sinyal analog dipilih karena kerugiannya paling besar bila bacaan meleset 1% rentang (shadow price v10 × 1%
rentang): T_LNG ≈ 48 USD/jam (242,1 per K × 0,2 K), tekanan discharge PR ≈ 33 (218,3 per bar × 0,15 bar), superheat SR
≈ 8 (27,9 per K × 0,3 K); daya motor LR karena batasnya aktif. Sinyal lain lewat UART.

Sumber: [9], [10], [17], [20], [30]; Lampiran K   35

## Slide 36

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Cadangan C11 · B300, Lampiran B   ← slide 17   daftar lampiran

Daya, termal, ukuran, massa, dan enclosure
 Bagian   Rail   Tipikal   Maks.   Termal (beban panas = daya listrik)

 Jetson Orin Nano Super Dev Kit (board kilang)   19 V   10,00 W   25,00 W   Besaran   Nilai

 ESP32-DevKitC, Wi-Fi mati, 240 MHz   5V   0,30 W   0,50 W   Luas permukaan enclosure   0,165 m²
 ADC 4 kanal ×2   3,3 V   < 0,01 W   < 0,01 W
   Kerapatan daya maks.   158 W/m²
 DAC MCP4725 ×6   3,3 V   < 0,01 W   < 0,01 W   Enclosure tertutup: suhu udara dalam
   ≈ +29 K → gagal S36
   naik
 OLED 0,96" ×2   3,3 V   0,10 W   0,20 W
   Aliran udara untuk ΔT 10 K, Bandung   ≥ 8,6 m³/jam
 Buffer op-amp dan panel gangguan   3,3 V   0,05 W   0,10 W
   masuk bawah, keluar atas, ≈ 35 cm² tiap
   Ventilasi
 LED ×7 (termasuk LED daya)   3,3 V   0,12 W   0,23 W   sisi (lubang Ø 5 mm)

 Total di masukan DC (S30 TA ≤ 30 W)   10,6 W   26,0 W   Tata letak: board kilang di sisi udara keluar (atas); PCB ADC/DAC di sisi udara
   masuk, ≥ 20 mm dari heatsink board kilang; ruang kosong ≥ 15 mm di atas kipas;
   kabel di luar jalur udara; kaki ≥ 10 mm.
   Suhu board kilang direkam tiap 1 s; bila melewati batas atau CPU mengalami
Ukuran 250 × 190 × 80 mm (S31 TA ≤ 350 × 250 × 120); massa ≈ 1,11 kg (S32 ≤ 2,5 kg):   throttling → FAULT (slide 15). Perhitungan dan gambar enclosure di Lampiran H
portabel, bisa dibawa satu orang.   (slide 53–54).
Catu daya: adaptor 19 V 45 W bawaan board kilang (beban 56%) + adaptor 5 V 2 A (beban
12%). Daya diukur sebagai jumlah V × I di kedua masukan DC.
Enclosure ABS 3 mm (sinyal Wi-Fi tetap tembus), IP20 [33], kelas proteksi III [27].

Sumber: [15]–[17], [20], [29], [30] Bab 5, [33]   36

## Slide 37

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Cadangan C12 · Rincian tim, di luar B300   ← slide 21   daftar lampiran

Keselamatan, keandalan, dan standar
   Keselamatan   Keandalan   Standar dan hukum

•   Di dalam enclosure hanya ada 19 V, 5 V, dan 3,3 V DC;   •   Disebut gagal bila nilai keluar dari spesifikasi, atau   •   IEC 61140 (ELV, kelas III) dan IEC 60529 (IP20):
   adaptor bersertifikat di luar   terjadi reset atau FAULT yang tidak direncanakan   dipakai sebagai acuan, tidak disertifikasi
•   Konektor 19 V dan 5 V beda jenis; polyfuse 5 V;   •   Titik lemah: kipas board kilang, kartu memori,   •   UART TTL 3,3 V (tanpa standar lapisan fisik; kabel ≤ 1
   sakelar dan LED daya   konektor analog, adaptor   m), I2C (NXP UM10204), IEEE 802.11
•   Kipas di dalam enclosure, tidak terjangkau jari; label   •   Burn-in test 24 jam sebelum verifikasi; S29 ≥ 8 jam   •   Data kilang dari literatur publik dan model tim;
   “matikan daya sebelum membuka”   hanya demonstrasi, bukan bukti statistik   topologi dari P&ID yang digambar ulang dengan izin
•   •   pembimbing industri, tanpa data operasi
   Dirakit di meja antistatis; test point tersembunyi di   DFMEA 8 mode kegagalan; mode dengan S ≥ 8 tetap
   dalam (recessed)   ditindaklanjuti meski RPN-nya rendah   •   Hasil alat uji tidak bersertifikat dan bukan dasar untuk
•   •   keputusan operasi
   Sengaja tanpa isolasi galvanik antarboard: satu catu   Diagram blok keandalan (seri) M2–M3–M4–M6, tanpa
   ELV, star ground (grounding satu titik)   redundansi; ESP32 cadangan hanya suku cadang   •   Etika pelaporan: nilai tanpa sumber diberi label
   servis   [ASUMSI]; yang belum diukur ditulis “belum diukur”
   •   Derating ≤ 50% rating tegangan dan daya; kipas dan
   kartu memori diperiksa tiap 100 jam operasi [ASUMSI]

Sumber: [27], [30], [31] Bab 14, [33]; DFMEA di Lampiran G   37

## Slide 38

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Cadangan C13 · Rincian tim, di luar B300   ← slide 18   daftar lampiran

Ekonomi dan kemudahan produksi
   Biaya   Model pemakaian   Kemudahan produksi

•   NRE (biaya sekali): 720 jam-orang × Rp50.000 (tarif   •   Satu unit per laboratorium riset kendali; rancangan   •   Modul siap pakai dipasang di soket header; ganti
   asumsi B100) = Rp36.000.000; anggaran tunai   terbuka (BOM + file)   modul tanpa solder ulang
   Rp1.247.500   •   •
   B2B bila dikembangkan: alat atau layanan uji struktur   2 PCB dua lapis, ground plane di lapisan bawah;
•   Biaya produksi per unit (replikasi): komponen   kendali   aturan tata letak EMC (Lampiran H)
   Rp1.134.000 + nilai ganti board Rp4.000.000 [1] +   •   •
   Alternatif setara: rig HIL komersial atau PLC +   Urutan perakitan: dudukan → board → kabel → panel
   perakitan 4 jam × Rp50.000 = Rp5.334.000
   simulator FAT, di luar batas anggaran tunai   → catu daya → kalibrasi
•   Biaya tidak langsung: ruang lab, listrik, dan alat ukur   •   Akhir masa pakai: modul dilepas dan dipakai ulang;
   ditanggung lab Prodi (Rp0 tunai) [ASUMSI]
   PCB masuk limbah elektronik kampus
•   Harga jual, BEP, dan NPV tidak dihitung: alat ini satu   •   Bisa dipakai ulang: 74% nilai komponen (anggaran
   unit instrumen riset dan tidak dijual
   tunai) berupa modul yang bisa dilepas tanpa solder
•   Biaya pemakaian 2 tahun: listrik 30 W × 8 jam × 100   •   Untuk satu unit: PCB dibuat pabrik dengan DRC
   hari = 24 kWh ≈ Rp35.000; ganti kartu memori dan
   pemasok; FR-4 1,6 mm, tembaga 1 oz, solder bebas
   kipas ≈ Rp150.000 [ASUMSI]
   timbal; template bor panel depan dengan datum X–Y
•   Tidak ada biaya instalasi lapangan: cukup diletakkan   •   Strain relief kabel; konektor dan tombol diuji 100 siklus
   di meja lab (S28)
   [ASUMSI]

Sumber: [1], [22]–[24], [31] Bab 13, 16; Lampiran J   38

## Slide 39

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Cadangan C14 · B500 (rencana)   ← slide 10   daftar lampiran

Rencana uji dan validasi
   Uji unit
   Uji integrasi   Uji sistem   Uji ketahanan
   M2–M6 terpisah, pakai stub
   AI, AO, D1–D4   T-S01…T-S45   burn-in test 24 jam, lalu S29 8 jam
   (pengganti modul)

Eksperimen inti: pengaruh gangguan sinyal pada kinerja kendali   Validasi oleh pengguna dan penanganan kegagalan
•   Faktor: jenis gangguan (4, S19) × besar bias (0, ±2,5, ±5% rentang) × skenario
   proses (3 rentang dari S43–S45)   Tingkat   Kegiatan   Status
•   Respons utama: steady-state error, overshoot, settling time, pelanggaran batas.   pembimbing industri menilai masalah dan
   Respons tambahan: J − J* (untuk pembahasan)   Masalah   dijawab 20 Des. 2026
   kebutuhan
•   Pembanding: uji tanpa injeksi gangguan pada perangkat yang sama; selisih dianggap
   berarti bila > 2× keterulangan (S26)   Ahli   meninjau kolom TA dan Ideal   berikutnya
•   Tiap sel diulang 3 kali dengan urutan acak; seed noise dicatat. Dilaporkan: rerata,   menguji satu struktur kendali pada 3
   simpangan baku, min–maks, n, dan selang kepercayaan 95% (t, n − 1 = 2); n   Prototipe   B500
   skenario, menilai log
   dinaikkan ke 5 bila waktu cukup
   tidak dilakukan: alat tidak tersambung ke
•   Uji unit dengan stub: M3 diberi frame D1 dari generator di PC; M4 diberi catu presisi   Lapangan   di luar batas TA
   kilang
   sebagai pengganti M2
•   Urutan QA: periksa modul yang datang → uji kontinuitas sebelum diberi daya → self-   Uji yang gagal dicatat di issue tracker repo → analisis akar masalah (5 why) → perbaikan
   test saat dinyalakan → kalibrasi tiap sesi → uji penerimaan S01–S45   → uji regresi pada kelompok uji terkait.
   Format kasus uji: ID, tujuan, prosedur, lulus/gagal, penguji, tanggal (contoh di Lampiran
   F).

Sumber: [4], [7], [31] Bab 8, 15; [32] Bab 10   39

## Slide 40

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Cadangan C15 · B300, Subbab 4: WBS (1/2)   ← slide 20   daftar lampiran

Struktur rincian kerja (WBS)
 ID   Kegiatan   PIC   Mgg   Bobot   Pendahulu   Mulai–selesai   Float   Keluaran

 1   Dokumen dan validasi   10,4%

 1.1   Dokumen B200/B300 ditandatangani   B+Y   1   4,2%   –   L1–L1   1   B200/B300 bertanda tangan
 1.2   Validasi masalah dengan pengguna   B   3   6,2%   –   L1–L3   17   jawaban pengguna tercatat

 2   Proof of Concept (PoC)   12,5%

 2.1   Model kilang di board kilang, ukur S01   Y   3   6,2%   1.1   L2–L4   1   waktu hitung per Δt terukur
 2.2   Rantai sinyal 1 kanal di board uji, ukur S07   B   2   4,2%   1.1   L2–L3   1   error 11 titik terukur
 2.3   Link UART, frame D1, ukur S12 dan S05   B   1   2,1%   2.2   L4–L4   5   log 1 jam; demo 1 loop tertutup

 3   Prototipe (B400)   43,8%

 3.1   Desain skema dan PCB M4/M5   B   2   4,2%   2.2   L4–W1   1   file Gerber
 3.2   Pesan dan kirim PCB   B   2   4,2%   3.1   W2–W3   1   PCB diterima
 3.3   Pengadaan modul BOM   Y   1   2,1%   1.1   L2–L2   5   modul diterima
 3.4.1   Perangkat lunak M3: validasi, kalibrasi, c = Hy, PI   B   3   6,2%   1.1   L2–L4   3   demo loop PI dengan stub
 3.4.2   Perangkat lunak M3: mode, BACKUP, rasio, log   B   2   4,2%   3.4.1   W1–W2   3   demo AUTO/BACKUP
 3.5   Perangkat lunak board kilang M2 (I/O, file, ponsel)   Y   4   8,3%   2.1   W1–W4   1   demo skenario

B = Bennaya, Y = Yoga. Beban rencana 720 jam-orang (≈ 18 jam/orang/minggu selama 20 minggu; Pedoman ≥ 15). L1–L4 = libur semester 21 Des.–17 Jan. Mgg = durasi (minggu). Float (minggu) dihitung
terhadap tenggat Pedoman. Bobot = jam-orang kegiatan / total.

Sumber: [4] subbab 4.2, 7.2; EL4091 W1 = 18 Jan. 2027 [ASUMSI]   40

## Slide 41

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Cadangan C16 · B300, Subbab 4: WBS (2/2)   ← slide 20   daftar lampiran

Struktur rincian kerja (WBS)
 ID   Kegiatan   PIC   Mgg   Bobot   Pendahulu   Mulai–selesai   Float   Keluaran

 3   Prototipe (B400) (lanjutan)

 3.6   Enclosure, panel depan, ventilasi   Y   2   4,2%   3.3   L3–L4   5   enclosure siap
 3.7   Rakit PCB dan uji unit M4/M5   B   1   2,1%   3.2, 3.3   W4–W4   1   uji unit lulus
   2.3, 3.4.2, 3.5,
 3.8   Integrasi dan kalibrasi   B+Y   1   4,2%   W5–W5   1   T-S07 awal lulus
   3.6, 3.7
 3.9   Dokumen B400 dan Monev B400 (W7)   B+Y   1   4,2%   3.8   W6–W6   1   B400

 4   Verifikasi dan validasi (B500)   25,0%

 4.1.1   Uji verifikasi A, B, G (waktu, saluran sinyal, model)   B+Y   2   8,3%   3.9   W7–W9   1   laporan T-S01…T-S13, T-S37…T-S39
   Uji verifikasi C–F, H, I (kendali, injeksi, operasi, fisik, kinerja di
 4.1.2   B+Y   2   8,3%   4.1.1   W10–W11   1   laporan T-S14…T-S36, T-S40…T-S45
   model, skenario)
 4.2   Uji ketahanan 8 jam   Y   1   2,1%   4.1.2   W12–W12   1   log 8 jam
 4.3   Validasi prototipe dengan pengguna   B   1   2,1%   4.1.2   W12–W12   1   umpan balik pengguna
 4.4   Dokumen B500 dan Monev B500 (W14)   B+Y   1   4,2%   4.2, 4.3   W13–W13   1   B500

 5   Penutup   8,3%

 5.1   Makalah, poster, video, slide EE Days   B+Y   1   4,2%   4.4   W14–W14   1   bahan EE Days
 5.2   Revisi dan tanda tangan B-series (W16)   B+Y   1   4,2%   5.1   W15–W15   1   B-series final

B = Bennaya, Y = Yoga. Beban rencana 720 jam-orang (≈ 18 jam/orang/minggu selama 20 minggu; Pedoman ≥ 15). L1–L4 = libur semester 21 Des.–17 Jan. Mgg = durasi (minggu). Float (minggu) dihitung
terhadap tenggat Pedoman. Bobot = jam-orang kegiatan / total.

Sumber: [4] subbab 4.2, 7.2; EL4091 W1 = 18 Jan. 2027 [ASUMSI]   41

## Slide 42

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran A   ← slide 2   daftar lampiran

Angka model (masukan alat uji)
 Besaran   Nilai   File

 Biaya minimum J* pada kondisi nominal (produksi tetap)   18.219,95 USD/jam; daya poros 139,52 MW   model/v10/STATUS.md

 Batasan aktif / derajat kebebasan tersisa   12 / 4   STATUS.md

 Kasus gangguan yang punya optimum acuan (domain valid)   23 dari 33; 10 lainnya tidak punya optimum layak (rugi = N/A)   soc_robust_design.json

   R1: 20 kasus, 4 derajat kebebasan (4 CV SOC); R2: 3 kasus,
 Daerah operasi   soc_robust_design.json
   3

 Pengukuran untuk c = Hy   17   soc_robust_design.json

 Rugi SOC, hanya noise ukur (23 kasus)   rerata 0,20; maks. 0,65 USD/jam   soc_robust_design.json

 Rugi back-off saja (error instrumen, T_LNG 0,4 K)   maks. 147,9 USD/jam (0,81%)   soc_robust_design.json

 Rugi back-off + error ukur acak (T_LNG 0,4 K)   maks. 281,4 USD/jam (1,54%)   soc_robust_design.json

 Konstanta waktu dan waktu tunda loop   τ 0,92–133,9 s; θ 0,28–3,97 s (11 loop)   dynamics.json

 Kapasitas pada air laut 9 °C   ≈ 107,8%; motor PR mencapai batas mulai 104,0%   borders.json

Error ukur acak diambil dari distribusi seragam dalam ±batas akurasi tiap instrumen; tiap kasus memakai satu sampel terburuk. Metode rinci ada di soc_robust_design.json ('method').
Ini bukan hasil Monte Carlo dengan selang kepercayaan.

Sumber: [9] STATUS.md, soc_robust_design.json, dynamics.json, borders.json   42

## Slide 43

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran B   ← slide 3   daftar lampiran

Hierarki kebutuhan dan asal bobot
   Baris
   C1   C2   C3   C4   C5   Bobot   Kriteria   Σ bobot N   Bobot
   spesifikasi
   C1   1   2   3   3   3   0,394   K1 Efek sinyal fisik dapat diukur   10 baris   1,840   0,198

   C2   1/2   1   2   2   2   0,234   K2 Ketepatan waktu   7 baris   1,468   0,158

   C3   1/3   1/2   1   1   1   0,124   K3 Akurasi model dan skenario   8 baris   2,562   0,276

   C4   1/3   1/2   1   1   1   0,124   K4 Pengoperasian mandiri dan rekaman   7 baris   0,868   0,094

   C5   1/3   1/2   1   1   1   0,124   K5 Fisik, daya, keselamatan   7 baris   1,248   0,135

Matriks perbandingan berpasangan B100 (Tabel A6): λmaks 5,010, CI 0,0025, CR   K6 Kinerja kendali di perangkat keras   6 baris   1,284   0,139
0,002. C1 → N1, C2 → N3, C3 → N4, C4 → N2, C5 → N5.
   Bobot kriteria = jumlah bobot kebutuhan (AHP B100) dari baris spesifikasi yang dicakup
   kriteria itu, lalu dinormalkan (House of Quality ringkas, hubungan 1/0).
•   Puncak hierarki: alat uji sistem kendali pada perangkat keras sungguhan   Baris batasan B100 memakai rerata bobot kebutuhan.
•   N1 kinerja: steady-state error, overshoot, settling time · N2 batas: nol pelanggaran,   Bila bobot hanya dihitung dari jumlah baris, A3 tetap teratas (4,22).
   injeksi gangguan · N3 waktu: siklus scan, latensi, BACKUP   Bobot pemilihan board (slide 16) dihitung dengan cara yang sama dari baris S yang dicakup
•   N4 penggunaan: status jelas, mode, tanpa laptop, portabel · N5 bukti: konfigurasi   tiap kriteria B.
   terekam, uji dapat diulang

Sumber: [1] Tabel A6; [31] Bab 3; [8]   43

## Slide 44

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran C   ← slide 5   daftar lampiran

Asal konsep dan perbandingan alternatif
Fungsi   Pilihan (* = A3)
   Alt.   Asal (SCAMPER)   Kekuatan   Kelemahan
Tempat model kilang   PC · embedded board Linux* · mikrokontroler · FPGA
   Eliminate: perangkat   tanpa perangkat keras: efek
Tempat pengendali   sama dengan model · mikrokontroler terpisah* · PLC · PC   A1   murah, cepat diubah
   keras dihapus   ADC, kabel, dan jitter tidak ada

Link ukur dan perintah   perangkat lunak · digital saja · analog + digital* · 4–20 mA
   Combine: kilang dan   paling ringkas dan hemat   tanpa rantai sinyal; kilang dan
   A2
   perangkat lunak · panel fisik + perangkat lunak* · generator   pengendali digabung   daya   pengendali berebut prosesor
Injeksi gangguan
   sinyal luar

Antarmuka pengguna   laptop · layar + tombol di enclosure* · dashboard web di ponsel*   error konversi analog fisik   kabel dan kalibrasi lebih
   A3   acuan
   dapat diukur dan diganggu   banyak
   satu adaptor + regulator · dua adaptor bersertifikat* · baterai ·
Catu daya
   catu lab   Substitute:   gagal G2 (anggaran); c = Hy
   realisme industri, I/O analog
   A4   pengendali diganti   dan logika daerah lebih sulit di
   bersertifikat
   PLC   PLC

Ide yang dicatat   Alasan gugur   Eliminate: link analog   sederhana, tanpa kalibrasi   tanpa error konversi analog,
   A5
   dihapus   analog   hanya gangguan tingkat frame
   menulis model di HDL > 32 minggu; tim tidak punya board
FPGA sebagai board kilang
   FPGA
   Alternatif disusun dari matriks morfologi, lalu dengan SCAMPER memakai A3 sebagai titik awal.
PC + kartu DAQ   gagal G1 dan G3; harga kartu DAQ melebihi anggaran tunai   Pencarian paten (Google Patents, 18 Des. 2026: “hardware-in-the-loop test bench controller
   fault injection”): ditemukan US 10.331.804 “Apparatus and method for testing an automatic
MATLAB/Simulink Real-Time + PC   control device”; isinya belum dibaca. Prinsip HIL sudah umum (FAT, OTS), jadi alat ini tidak
   gagal G1, G3; lisensi
target   diklaim sebagai hal baru.
Model di cloud server   bergantung jaringan; latensi tidak terjamin (S05)

   transmitter dan receiver arus menambah biaya dan kalibrasi;
Sinyal 4–20 mA
   disimpan untuk versi Ideal

Sumber: [8], [31] Bab 6–7   44

## Slide 45

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran D   ← slide 8   daftar lampiran

Matriks tradeoff spesifikasi
Pasangan   Arah   Akibat   Keputusan

S39 Δt ↓ ↔ S30 daya ↑   −   Δt lebih kecil butuh CPU lebih besar   Δt 50 ms; mode daya dipilih saat PoC

S01 cadangan waktu ↑ ↔ S37 akurasi model
   −   model lebih rinci, hitungan lebih lambat   model dengan Δt tetap; S37 TA 5%
↑
   merata-ratakan lebih banyak sampel menambah   6 sampel, filter 10 ms; latensi S05 11 ms, tunda jalur
S07 error ↓ ↔ S05 latensi ↓   −
   tunda   ukur ≈ 0,13 s

Filter fc ↓ ↔ noise ↓ ↔ tunda ↑   −   fc kecil meredam noise tetapi menambah tunda   fc 15,9 Hz, τ 10 ms

   rentang lebar butuh sakelar dengan resolusi lebih
S21 rentang bias ↑ ↔ S20 akurasi bias ↓   −   5 posisi, ±5%
   halus

S02 siklus scan ↓ ↔ S05 latensi ↓   +   siklus scan lebih cepat juga menurunkan latensi   100 ms, dipicu frame

S30 daya ↑ ↔ S36 kenaikan suhu ↑   −   daya lebih besar menambah panas   ventilasi bawah–atas

S09 saluran analog ↑ ↔ anggaran ↑   −   tiap saluran menambah DAC/ADC   4 ukur + 2 perintah

Sumber: [31] Bab 3; [32] Bab 4   45

## Slide 46

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran E (1/3)   ← slide 9   daftar lampiran

Alasan dan sumber tiap spesifikasi
ID   TA   Alasan   Sumber

   Cadangan waktu ≥ 10× agar tenggat Δt = 50 ms tetap terpenuhi saat log dan Wi-Fi aktif. Model tetap berjalan 1:1;
S01   ≤ 10%   keputusan tim [3]; syarat gugur board kilang
   hasil mode dipercepat tidak dipakai sebagai bukti S02–S06
   θ terkecil 0,28 s [9]; Ts/2 = 0,05 s menambah 18%
S02   100 ms   Tambahan tunda Ts/2 tetap kecil dibanding θ terkecil; 100 ms mudah dicapai mikrokontroler kelas prototipe
   θ [14]

S03   ≤ 10 ms   10% periode: tambahan tunda ≤ 10 ms, jauh di bawah θ terkecil 280 ms   [ASUMSI]

S04   1s   Lapisan atas 10× lebih lambat dari loop PI; tidak perlu lebih cepat dari 1 s   τc lapisan atas ≥ 10 s, Ts = τc/10 [10]

   Nilai B100. Anggaran desain ≈ 11 ms dari frame valid sampai perintah keluar; tunda jalur ukur total ≈ 0,13 s
S05   ≤ 100 ms   B100 SP3 [1]
   dihitung terpisah (slide Verifikasi desain)

S06   ≤ 300 ms   Nilai B100. Desain: batas umur frame 200 ms diperiksa tiap 10 ms → ≤ 220 ms   B100 SP5 [1]

   Anggaran desain ≈ 0,11% (0,16% termasuk ketidakpastian multimeter); TA 1% memberi cadangan ≈ 9× (≈ 6×)   Ideal: setingkat akurasi acuan transmitter tekanan
S07   ≤ 1% rentang
   untuk prototipe di meja kerja   industri, 0,04% [25]; TA [ASUMSI]

S08   ≤ 0,05% rentang   0,05% ≈ 11 bit pada rentang 3,0 V; dibatasi kode DAC, bukan ADC 16 bit   DAC 0,81 mV/kode [16], ADC 0,125 mV/kode [15]

   Empat sinyal dengan kerugian terbesar per 1% error rentang (shadow price × 1% rentang; slide daftar sinyal);
S09   ≥4   Ideal: semua 14 sinyal batas [10]
   sisanya lewat link digital

S10   ≥2   Satu loop suhu utama dan satu valve rasio sudah cukup menunjukkan efek konversi perintah   Ideal: semua ≈ 16 setpoint [10]

S11   31   Jumlah ditetapkan oleh struktur kendali yang diuji, bukan pilihan alat   17 pengukuran SOC + 14 sinyal batas [10]

S12   ≤ 0,1%   ≤ 1 frame per 100 s; BACKUP baru aktif setelah 2 frame berturut-turut hilang (200 ms)   [ASUMSI]

S13   ≤ 1% rentang   Rantainya sama dengan S07, arahnya terbalik   = S07 [ASUMSI]

   PI disetel dengan SIMC pada model orde-1 + tunda; overshoot kecil tetapi tidak nol [14]. TA longgar karena error
S14   ≤ 15%   Ideal: [3]; TA [ASUMSI]
   model ±20% (S38)

S15   ≤ 120%   Perangkat keras boleh memperlambat loop paling banyak 20%, setara toleransi S38   [ASUMSI]

Sumber: lihat kolom Sumber; [ASUMSI] = ditetapkan tim, alasannya tertulis   46

## Slide 47

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran E (2/3)   ← slide 9   daftar lampiran

Alasan dan sumber tiap spesifikasi
ID   TA   Alasan   Sumber

S16   ≤3s   3 siklus lapisan setpoint (S04)   daerah R1/R2 [9]; batas [3]

S17   ≤1   Ada deadband pada aturan daerah; satu kejadian per jam masih mudah dilacak di log   [ASUMSI]

S18   ≤ 1% rentang   PI mengikuti keluaran yang sedang dipakai (tracking); sisanya hanya kuantisasi dan satu siklus scan   B100 SP5 [1]; TA [ASUMSI]

S19   ≥4   Empat jenis kesalahan perangkat yang paling sering disebut di B100 Tabel 8 [1]   TA: [3]; Ideal + nilai beku dan tunda [ASUMSI]

S20   ±1% rentang   Bias diukur di saluran yang sama, jadi ketelitiannya sama dengan S07   = S07 [ASUMSI]

S21   ±5% rentang   ±5% = error sensor terbesar di B100; setara ±150 mV pada 0–3,0 V   TA: B100 ±5% [1]; Ideal [ASUMSI]

S22   ≤ 5 menit   Struktur kendali berganti antar-uji; board tidak diprogram ulang   [3]

S23   ≤ 120 s   Waktu boot Linux board kilang belum diukur; TA dibuat longgar sampai diukur di PoC   [3]; waktu boot board kilang [ASUMSI]

S24   ≤1s   Nilai B100   B100 SP4 [1]

S25   5 dari 5   Uji dapat diulang dari rekaman saja   B100 SP6 [1]

S26   ≤ 1% rentang   = S07: selisih antarpercobaan tidak boleh melebihi error saluran   B100 SP6 [1]; batas [ASUMSI]

S27   ≤ 1%   Hitungan di board memakai float32; 1% cukup untuk membandingkan dua uji   [ASUMSI]

S28   ≤ 15 menit   Cukup dipasang di awal sesi lab atau sidang   [ASUMSI]

S29   ≥ 8 jam   Satu hari kerja lab; 8 jam adalah demonstrasi, bukan bukti keandalan statistik   [ASUMSI]

S30   ≤ 30 W   Satu adaptor setara laptop; board kilang mode 25 W ditambah sisi pengendali ≤ 1,3 W   keputusan tim [3]; board kilang 7–25 W [20]

Sumber: lihat kolom Sumber; [ASUMSI] = ditetapkan tim, alasannya tertulis   47

## Slide 48

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran E (3/3)   ← slide 9   daftar lampiran

Alasan dan sumber tiap spesifikasi
ID   TA   Alasan   Sumber

   ≤ 350 × 250 × 120
S31   Muat di meja kerja dan dibawa satu orang   [ASUMSI]
   mm

S32   ≤ 2,5 kg   Portabel: dapat dibawa satu orang ke lab atau ruang sidang   [ASUMSI]

S33   ≤2   Adaptor bersertifikat tetap di luar enclosure   B100 batasan tegangan rendah [1]

   tegangan ekstra-rendah (ELV ≤ 120 V DC) [27];
S34   ≤ 20 V DC   Jauh di bawah batas ELV; adaptor 19 V ±5% = 19,95 V
   B100 tegangan rendah [1]

S35   20–30 °C   Ruang lab ber-AC di Bandung; Ideal untuk ruang tanpa AC   [ASUMSI]

   Enclosure tertutup rapat diperkirakan +29 K; dengan ventilasi bawah–atas saja ≈ 18 K; ≤ 10 K perlu kipas board
S36   ≤ 15 K   perhitungan termal [30]; batas [ASUMSI]
   kilang ikut membuang udara keluar
   Efek rantai sinyal diukur sebagai selisih dua uji pada model yang sama, sehingga error model terhadap v10 tidak
S37   ≤ 5% rentang   ikut terhitung dalam selisih itu untuk perubahan kecil (pendekatan linear). TA longgar (5%) sesuai catatan   v10 [9]; batas [ASUMSI]
   bimbingan [2]
   ±20% adalah akurasi yang lazim untuk identifikasi orde-1 + tunda dari uji step; SIMC tetap stabil pada error model   acuan τ 0,92–133,9 s, θ 0,28–3,97 s [9]; batas
S38   ±20%
   sebesar itu [14]   [ASUMSI]
   Δt ≤ separuh periode scan 100 ms (S02) dan ≤ θ terkecil/5 (0,28 s → 56 ms); pengendali tidak merasakan
S39   ≤ 50 ms   turunan dari S02 dan θ terkecil 0,28 s [9]
   diskretisasi model. Ideal 10 ms: 10 hitungan per siklus scan

S40   ≤ 1% rentang   Error ukur langsung menjadi steady-state error; batasnya sama dengan S07   = S07 [12]

S41   0   Syarat gugur B100. Saat ada injeksi, pelanggaran batas adalah hasil ukur, bukan kegagalan alat   B100 SP2, syarat gugur [1]

   Pengendali menurunkan laju gas sampai semua batas terpenuhi; batas 95% memberi ruang selisih ≤ 5% akibat   kapasitas maksimum ≈ 107,8% pada 9 °C [9
S42   ≥ 95%
   back-off   borders.json]; 110% dari B100 A4 [1]
   Hammerfest 3–9 °C [21]; 3 °C tanpa optimum acuan
S43   6–9 °C   Rentang yang punya optimum acuan valid di v10
   valid di v10 [9]
   himpunan D ±3%, −3% tanpa acuan valid [9]; Ideal
S44   100–103%   Rentang yang punya optimum layak di v10; uji overload 110% ada di S42
   B100 A4 [1]

 S45  ±0,002
Sumber:   Rentang
   lihat kolom Sumber;   himpunan
   [ASUMSI]   gangguan v10
   = ditetapkan  tim, alasannya tertulis   TA: himpunan D [9]; Ideal [ASUMSI]   48

## Slide 49

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran F (1/3)   ← slide 10   daftar lampiran

Prosedur verifikasi tiap spesifikasi
ID   Prosedur   Alat   Lulus bila   Jumlah percobaan

   jalankan 1 jam waktu kilang pada beban penuh (log, Wi-Fi, injeksi aktif); ukur
S01   pin uji + logic analyzer   persentil 99 di bawah batas   1
   waktu hitung tiap Δt

S02   ukur selang antar-scan selama 1 jam   pin uji + logic analyzer   rerata dalam ±1% nominal   1

S03   data S02   logic analyzer 24 MHz [24]   persentil 99 di bawah batas   1

S04   ukur selang pembaruan setpoint selama 1 jam   logic analyzer   rerata dalam ±1%, jitter seperti S03   1

S05   selisih timestamp frame ukur terakhir dan perintah pertama, 1 jam   logic analyzer   maksimum di bawah batas   1

S06   kabel putus, frame rusak, frame terlambat; 30 kali tiap jenis   logic analyzer   semua di bawah batas   30 tiap jenis

S07   11 titik 0–100% rentang tiap saluran; bandingkan nilai kirim dan nilai baca   multimeter 4½ digit + log   semua titik di bawah batas   11 titik × 4 saluran

S08   naikkan nilai kirim satu kode; catat perubahan terkecil yang terbaca   log kode ADC 10 Hz + skrip   perubahan terbaca ≤ batas   4

S09   uji tiap saluran dengan prosedur S07   daftar sinyal + log   jumlah yang lulus S07 ≥ batas   4

S10   uji tiap saluran dengan prosedur S13   daftar sinyal + log   jumlah yang lulus S13 ≥ batas   2

S11   periksa isi tiap frame terhadap daftar sinyal   log + skrip   31 dari 31   1

S12   periksa nomor urut dan CRC ≥ 36.000 frame (1 jam, 10 Hz)   log + skrip   di bawah batas   ≥ 36.000 frame

S13   11 titik 0–100% tiap saluran perintah   multimeter 4½ digit + log   semua titik di bawah batas   11 titik × 2 saluran

S14   step setpoint 5% rentang pada 5 loop suhu, diulang 3 kali   log CV 10 Hz + skrip   semua loop di bawah batas   5 loop × 3

S15   step yang sama dengan S14, di alat uji dan di simulasi acuan   log CV + skrip   semua loop di bawah batas   5 loop × 3

Sumber: [7]; kondisi umum: suhu ruang 20–30 °C, catu nominal, warm-up 15 menit, tanpa injeksi gangguan sinyal, mode AUTO   49

## Slide 50

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran F (2/3)   ← slide 10   daftar lampiran

Prosedur verifikasi tiap spesifikasi
ID   Prosedur   Alat   Lulus bila   Jumlah percobaan

S16   skenario yang melintasi batas daerah R1–R2, 10 kali   log mode dan daerah   10 dari 10 di bawah batas   10

S17   8 jam pada titik dekat batas daerah, noise ukur nominal   log daerah 10 Hz + skrip   di bawah batas   8 jam

S18   30 kali pindah mode tiap arah   log perintah 10 Hz + skrip   semua di bawah batas   30 tiap arah

S19   suntikkan tiap jenis satu kali dan periksa jejaknya di log   log peristiwa + daftar periksa   semua jenis tercatat   4

S20   5 nilai bias; bandingkan nilai yang disetel dengan selisih bacaan   multimeter + log   semua di dalam batas   5

S21   setel ke kedua ujung, ukur   multimeter   kedua ujung tercapai tanpa saturasi   2

S22   muat file baru; ukur waktu sampai uji pertama berjalan, 5 kali   stopwatch   5 dari 5 di bawah batas   5

S23   nyalakan dari mati, 10 kali   stopwatch   10 dari 10 di bawah batas   10

S24   ubah mode; ukur jeda ke tampilan, 30 kali   logic analyzer   semua di bawah batas   30

S25   audit isi log tiap uji terhadap 5 isian wajib   skrip audit log   5 dari 5 pada semua uji   semua uji

S26   jalankan 3 skenario, masing-masing 3 kali, dengan seed noise tercatat   log + skrip   semua di bawah batas   3 skenario × 3

S27   hitung ulang steady-state error, overshoot, dan J dari log dengan skrip terpisah   log + skrip   semua uji di bawah batas   semua uji

S28   3 orang luar tim mengikuti kartu petunjuk   stopwatch   3 dari 3 di bawah batas   3

S29   satu sesi tanpa henti dengan skenario berganti-ganti, log suhu board 1 Hz   log + skrip   nol kejadian   1

S30   ukur V × I tiap masukan DC saat boot, uji penuh, dan Wi-Fi aktif, 1 jam   meter daya DC   maksimum di bawah batas   1

Sumber: [7]; kondisi umum: suhu ruang 20–30 °C, catu nominal, warm-up 15 menit, tanpa injeksi gangguan sinyal, mode AUTO   50

## Slide 51

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran F (3/3)   ← slide 10   daftar lampiran

Prosedur verifikasi tiap spesifikasi
ID   Prosedur   Alat   Lulus bila   Jumlah percobaan

S31   ukur enclosure tertutup   jangka sorong   ketiga sisi di bawah batas   1

S32   timbang   timbangan digital   di bawah batas   1

S33   inspeksi + multimeter   inspeksi   jumlah ≤ batas, alat berjalan 1 jam   1

S34   ukur semua titik di dalam enclosure   multimeter   semua ≤ batas   1

S35   uji fungsi singkat pada kedua ujung rentang   termometer ruang + log   fungsi lulus pada kedua ujung   2

S36   1 jam pada mode daya tertinggi, enclosure tertutup   termokopel + log suhu board   di bawah batas   1

   10 titik gangguan valid dari S43–S45; bandingkan nilai steady state model dengan
S37   log model 10 Hz + file v10 + skrip   10 dari 10 titik di bawah batas   10
   v10

S38   uji step loop terbuka pada 8 loop; cocokkan ke model orde-1 + tunda   log model + skrip identifikasi   8 dari 8 loop di dalam batas   8

   catat timestamp tiap Δt selama 1 jam; konvergensi: ulangi dengan Δt 25 dan 12,5
S39   pin uji + logic analyzer   persentil 99 di bawah batas   1
   ms, selisih CV ≤ 0,5% rentang

S40   rerata 60 s setelah steady state, tiap loop   log nilai proses + skrip   semua loop di bawah batas   5 loop × 3

S41   periksa tiap sampel 10 Hz terhadap batas, 3 skenario × 30 menit   log model + skrip   nol sampel   3 skenario × 30 menit

   permintaan 110% nominal (uji overload, ditetapkan tim di B100) pada air laut 8–9
S42   log model   laju tercapai ≥ batas dan S41 = 0   3
   °C; 3 kali
   kinerja kendali terhitung pada semua
S43   skenario pada kedua ujung dan tengah rentang   log model 10 Hz + skrip   3
   titik
   kinerja kendali terhitung pada semua
S44   skenario pada kedua ujung rentang   log model 10 Hz + skrip   2
   titik

S45   skenario pada kedua ujung rentang   log model 10 Hz + skrip   kinerja kendali terhitung   2

Sumber: [7]; kondisi umum: suhu ruang 20–30 °C, catu nominal, warm-up 15 menit, tanpa injeksi gangguan sinyal, mode AUTO   51

## Slide 52

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran G   ← slide 15   daftar lampiran

DFMEA ringkas
 Modul   Mode gagal   Efek   S   O   D   RPN   Pengendalian / tindakan

 M2   hitungan model melewati tenggat   kerugian dan respons salah   8   4   3   96   pin uji TP1, log tenggat, S01

 M4   drift error DAC/ADC   CV salah, steady-state error   7   4   5   140   kalibrasi tiap sesi, control chart offset

   AI putus tetapi bacaan masih di dalam   resistor pull-up 100 kΩ ke 3,3 V: kabel putus terbaca ≈ 3,3 V, di
 M4   pengendali memakai nilai salah   8   3   6   144
   rentang   atas rentang 0–3,0 V; uji kabel putus

 M3   frame rusak atau diulang   perintah dari data lama   7   3   3   63   CRC, nomor urut, batas umur 200 ms

 M3   konfigurasi salah atau usang   struktur salah diuji   7   3   3   63   hash di layar; AUTO ditolak bila hash beda

 M6   19 V masuk ke rail 5 V   board pengendali rusak   9   2   3   54   konektor beda jenis, polyfuse, cek kontinuitas

 M2   kartu memori penuh atau rusak   log hilang   6   3   4   72   cek ruang saat nyala; S29

 M5   sakelar gangguan tertinggal aktif   hasil uji tanpa injeksi tercemar   5   4   4   80   status sakelar di layar dan log

S = keparahan (severity), O = kemungkinan terjadi (occurrence), D = sulitnya terdeteksi (detection), skala 1–10. Untuk S ≥ 8, tindakan tetap diambil walau RPN rendah. Nilai ditinjau
ulang setelah PoC.

Sumber: [31] Bab 14; nilai S/O/D ilustratif [ASUMSI]   52

## Slide 53

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran H (1/2)   ← slide 16   daftar lampiran

Diagram blok M4/M5, tata letak, dan termal
•   Saluran ukur: MCP4725, satu modul per sinyal (0x60/0x61, referensi VDD 3,3 V) → op-amp rail-
   to-rail sebagai voltage follower → konektor → kabel twisted pair 1 m → R 1 kΩ / C 10 µF → ADS1115   Perhitungan termal   Hasil
   (0x48, ±4,096 V, 250 SPS)
•   Saluran perintah: arah sebaliknya; DAC di board pengendali, ADC di board kilang   Luas A = 2(0,25·0,19 + 0,25·0,08 + 0,19·0,08)   0,165 m²
•   Kabel putus (open circuit): sakelar seri + resistor pull-up 100 kΩ ke 3,3 V di masukan ADC; kabel
   putus terbaca ≈ 3,3 V, di atas rentang kerja 0–3,0 V. Pembagi 1 kΩ / 100 kΩ linear, jadi efeknya
   hilang saat kalibrasi   Kerapatan daya maks. 26,0 W / A   158 W/m²
•   Bias: sakelar putar 5 posisi dengan pembagi resistor tetap, ditambahkan oleh penguat penjumlah
   op-amp non-inverting setelah DAC (tanpa potensiometer); tanpa catu negatif, bias negatif diuji   Casing plastik tertutup, h ≈ 5,5 W/m²K   ΔT ≈ 29 K
   pada titik operasi ≥ 0,15 V
•   PCB dua lapis: lapisan bawah ground plane; bagian analog dan digital dipisah; kapasitor 100 nF di
   tiap IC; jalur I2C/UART dijauhkan dari input analog   Debit udara V = P / (ρ c ΔT), ΔT 10 K, ρ Bandung 1,09   8,6 m³/jam
•   Grounding: star ground (satu titik) di PCB sisi pengendali; ground 19 V dan 5 V hanya bertemu di
   titik itu; kedua adaptor tidak membentuk ground loop   Lubang masuk dan keluar   ≈ 35 cm² tiap sisi

   Ruang bebas di atas board kilang: 47 mm di dalam enclosure (80 − 21 = 59 mm bila
tampak atas, 250 × 190 mm   udara keluar (atas)   dihitung dari tinggi luar).
   h ≈ 5,5 W/m²K adalah nilai lazim konveksi alami [30] [ASUMSI]; diperiksa lewat uji S36.
   ESP32   Bahan casing: ABS 3 mm (ringan, tembus Wi-Fi, mudah dibor). Aluminium lebih baik
   untuk pelindung EMI dan membuang panas, tetapi menghalangi Wi-Fi dan lebih berat
   (S32).
   board kilang
   Kaki 10 mm sudah cukup untuk lubang masuk 35 cm² di samping-bawah; kaki 30 mm
   PCB   tidak dipakai agar tinggi total tetap ≤ 120 mm (S31).
   ADC/DAC
   Gambar enclosure dan templat bor panel depan: slide 54. Skematik rinci dan file
   gerber dibuat di B400 (WBS 3.1).

   PCB panel (tegak)

   panel depan: layar OLED, tombol, panel gangguan

Sumber: [15], [16], [30] Bab 5–6   53

## Slide 54

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran H (2/2)   ← slide 16   daftar lampiran

Enclosure, panel depan, dan ventilasi

   Ukuran. 250 × 190 × 80 mm + kaki karet 10 mm, ABS 3 mm, IP20 (S31 TA ≤ 350 × 250
   × 120). Massa ≈ 1,11 kg (S32 ≤ 2,5 kg).
   Tata letak. Board kilang di belakang-kanan (sisi udara keluar). PCB M4 100 × 100 mm
   datar di depan-kiri, 29 mm dari board kilang. PCB M5 140 × 71 mm tegak di belakang
   sakelar panel gangguan, 58 mm dari board kilang. ESP32 di belakang-kiri.
   Ruang bebas. 47 mm dari atas board kilang ke tutup (lantai 3 + dudukan 6 + board 21;
   tutup 3). Dari tinggi luar: 80 − 21 = 59 mm. Syarat ≥ 15 mm.
Exploded view. Tutup, panel depan, dan board dilepas; PCB digambar sebagai kotak   Termal. Konveksi alami lewat lubang saja: suhu naik ≈ 18 K, di atas S36 TA 15 K. Debit
sederhana saja. Biru = udara masuk, merah = keluar; kotak hijau = ruang bebas 15 mm di   8,6 m³/jam untuk ΔT 10 K bergantung pada kipas board kilang; arah aliran diperiksa di
atas kipas.   uji S36.
Konektor berkunci, jenisnya berbeda-beda. Belakang: J1 19 V DC barrel (M2), J2 5 V   Ventilasi Ø5 mm, pitch 8 mm. Masuk 180 lubang = 35,3 cm² (lantai 16 × 7, dinding
USB-C (M3). Kanan: J3 analog 12 kawat (6 sinyal + 6 return), J4 UART 4 pin (TX, RX, 2 ×   samping bawah 2 × 17 × 2). Keluar 180 lubang = 35,3 cm² (tutup 13 × 10 di atas board
GND) terpisah.   kilang, dinding belakang atas 25 × 2).
Sumber: [29], [30] Bab 5–6, [33]; BOM; ukuran lubang komponen [ASUMSI], diukur dengan jangka sorong sebelum mengebor   54

## Slide 55

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran I   ← slide 2   daftar lampiran

Alur data di kilang sungguhan, dan pembanding
   ditiru oleh   Transmitter di lapangan mengirim sinyal 4–
   Instrumen lapangan   Board kilang   20 mA, HART, atau fieldbus ke kartu I/O
   DCS. Operator training simulator (OTS) dan
   factory acceptance test (FAT) memakai
   prinsip yang sama: kilang virtual
   ditiru oleh   dihubungkan ke pengendali sungguhan.
   Pengendali DCS   Board pengendali

   ditiru oleh
   Layar operator dan historian   Layar, ponsel, log

 Pembanding   I/O analog fisik   Menjalankan struktur SOC   Keterbatasan untuk masalah ini   Sumber

 Simulasi software-in-the-loop di PC   tidak   ya   error ADC, kabel, dan jitter tidak ikut   [3], [9]

 Studi SOC kilang LNG (simulasi)   tidak   ya   komposisi refrigeran tetap; tanpa perangkat kendali fisik   [11], [28]

 Rig HIL komersial (dSPACE, Speedgoat, OPAL-
   ya, kelas industri   ya, dengan pemrograman   di luar anggaran tunai; harga tidak dipublikasikan   [ASUMSI]
 RT)

 PLC + simulator FAT   ya   terbatas (c = Hy, daerah)   gugur G2 (anggaran)   [ASUMSI]

 Alat uji ini   4 ukur + 2 perintah   ya (file D3)   prototipe TA, saluran terbatas   S09, S10

Kesimpulan: dari pembanding yang kami periksa, tidak ada yang menguji struktur SOC kilang MFC pada perangkat kendali fisik dengan anggaran setingkat TA. Ini sebatas hasil
penelusuran kami, bukan klaim kebaruan.

Sumber: [3]; harga pembanding [ASUMSI]   55

## Slide 56

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran J   ← slide 4   daftar lampiran

Biaya pengembangan dan aliran nilai
   • Tim → peneliti pengguna: produk (alat uji) + informasi (log, indeks
Aktivitas (WBS)   Pemicu biaya   Jam   Biaya
   kinerja)
1 Dokumen dan validasi   jam kerja   75   Rp3.750.000   • Pengguna → tim: informasi (struktur kendali, umpan balik validasi)
   • Pemasok → tim: produk (modul, PCB); tim → pemasok: uang
2 Proof of Concept (PoC)   jam kerja   90   Rp4.500.000
   • Prodi dan penilai ↔ tim: informasi (spesifikasi, penilaian); Prodi
3 Prototipe (B400)   jam kerja   315   Rp15.750.000   menyediakan ruang dan alat ukur
   • Kotak = pelaku; label panah = apa yang mengalir
4 Verifikasi dan validasi (B500)   jam kerja   180   Rp9.000.000

5 Penutup   jam kerja   60   Rp3.000.000

Total tenaga kerja (NRE)   720   Rp36.000.000

   Kurva S: bobot kumulatif rencana (% dari 720 jam-orang)
 100
  90
  80
  70
  60
  50
  40
  30
  20
  10
   0
   B300 Lampiran D mengutip biaya pengembangan B100: Rp37,41 juta. Tabel ini merinci
   L1   L2   L3   L4   W1   W2   W3   W4   W5   W6   W7   W8   W9   W10   W11   W12   W13   W14   W15   W16
   jam kerja WBS B300–B500 dengan tarif yang sama.

Sumber: [1], tarif asumsi (shadow rate) Rp50.000/jam; WBS   56

## Slide 57

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran K   ← slide 11   daftar lampiran

Antarmuka komunikasi digital (ICD ringkas)
Field   Ukuran   Isi

Awal frame   2B   0xAA 0x55

Nomor urut   1B   0–255, berputar; nomor yang melompat atau terulang = tidak valid

Jenis   1B   D1 ukur, D2 perintah, D3 konfigurasi, D4 log

Panjang   1B   jumlah byte data

Data   ≤ 112 B   float32 little-endian, urutan sesuai daftar sinyal; D3 dipotong per 112 B

CRC   2B   CRC-16/CCITT (polinomial 0x1021, awal 0xFFFF)

Lapisan fisik: UART TTL 3,3 V, full duplex (TX dan RX terpisah), 460,8 kbaud 8N1; kabel twisted pair 1 m, tiap jalur berpasangan dengan GND; tanpa transceiver
karena kabel hanya 1 m dan kedua board berbagi star ground. Untuk kabel panjang di luar meja kerja, RS-485 adalah pilihan Ideal.
Waktu: D1 120 B = 2,6 ms, D2 68 B = 1,5 ms, beban tiap arah ≈ 3% pada 10 Hz. Frame berumur > 200 ms dianggap kedaluwarsa. Pemetaan 31 sinyal ukur (17 masuk
ke H) dan ≈ 16 perintah mengikuti daftar sinyal; versi ICD dicatat di hash D3.

Sumber: [30] Bab 6; perhitungan tim   57

## Slide 58

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran L   ← slide 3   daftar lampiran

Dokumen, bimbingan, persetujuan, dan lisensi
 Dokumen   Tanggal   Isi dan status   Perangkat lunak   Lisensi

 B100 rev. 2   30 Okt. 2026   proposal; ditandatangani   CasADi 3.8.2   LGPL-3.0+ (PyPI)

 B200 rev. 003   20 Des. 2026   spesifikasi; ditandatangani   IPOPT   EPL-2.0 [ASUMSI, halaman proyek]

 B300 rev. 002   20 Des. 2026   desain; ditandatangani
   ESP-IDF / FreeRTOS   Apache-2.0 / MIT [ASUMSI]

   File hasil   “model/simulasi, bukan data Hammerfest”

 Tanggal   Dokumen   Dengan   Hasil

 27 Nov. 2026   B200   pembimbing industri   lingkup P&ID dan model   Manifest rilis tiap uji: commit repo, versi v10, file model, firmware, BOM/skematik,
   skrip, log, checksum.
 28 Nov. 2026   B200   pembimbing industri   batas produk, System 27   Logbook kegiatan diisi tiap pertemuan dan diperbarui sebelum tiap Monev
   (Pedoman 4.1); Pedoman meminta ≥ 3 bimbingan per dokumen.
   air laut sebagai gangguan; format
 4 Des. 2026   B200/B300   pembimbing industri
   per peralatan   Etika: nilai tanpa sumber diberi label [ASUMSI]; hasil yang belum diukur ditulis
   pembimbing akademik   presentasi B200 dan B300; bentuk   “belum diukur”.
 17 Des. 2026   B200/B300
   dan dosen   alat uji

B100 rev. 2 menjadi dasar B200 dan B300: model kilang virtual dan pengendali fisiknya
dirinci di B300 menjadi dua embedded board.

Sumber: [1], [4] subbab 4.1, 6.1; Catatan bimbingan   58

## Slide 59

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran M   ← slide 24   daftar lampiran

Daftar singkatan
Singkatan   Arti   Singkatan   Arti

ADC / DAC   konverter analog ke digital / digital ke analog   MFC   mixed fluid cascade

AHP   analytic hierarchy process   PI   pengendali proporsional-integral

BOM   bill of materials (daftar komponen)   PoC   proof of concept

CV / MV   variabel terkendali / variabel manipulasi   RTO   real-time optimization

DCS   distributed control system, sistem kendali terdistribusi   SELV / ELV   safety extra-low voltage / extra-low voltage

DFMEA   design failure mode and effects analysis   SOC   self-optimizing control

FAT / OTS   factory acceptance test / operator training simulator   TRL   technology readiness level

FF-1/2/3   kendali rasio make-up refrigeran   WBS   work breakdown structure

HIL   hardware-in-the-loop   variabel terkendali gabungan: kombinasi pengukuran y dengan
   c = Hy
   matriks H
HoQ   House of Quality   back-off   jarak aman setpoint dari batas proses

ICD   interface control document   bts   batasan B100 (kolom N register)

   59

## Slide 60

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran N (1/2)   ← slide 24   daftar lampiran

Referensi
[1] Tim TA TA2627.01.038, Dokumen B100-TA2627.01.038 rev. 2, Prodi Teknik Elektro ITB, 30 Okt. 2026.
[2] Catatan bimbingan 17 Des. 2026, presentasi B200–B300.
[3] Tim TA, “Keputusan desain: produk berupa alat uji hardware-in-the-loop,” catatan proyek, 18 Des. 2026.
[4] Tim Tugas Akhir STEI ITB, Pedoman Pelaksanaan Tugas Akhir Capstone Design, Prodi Teknik Elektro ITB, Okt. 2026, subbab 2, 3.3.1, 3.3.4–3.3.6, 4.2, 5.4, 6.1, 7.2.
[5] Tim Pengajar EL4090, PPA01 Introduction, 2026.
[6] Tim Pengajar EL4090, PPA02 Problem Formulation, 2026, slide 16–17.
[7] Tim Pengajar EL4090, PPA05 Engineering Specification and Verification, 2026.
[8] Tim Pengajar EL4090, PPA03a/b Solution Determination dan AHP, 2026.
[9] Tim TA, model kilang v10: model/v10/STATUS.md dan results/*.json (dynamics, borders, soc_robust_design), 16 Des. 2026.
[10] Tim TA, Dokumen B200 rev. 002 dan B300 rev. 001, Prodi Teknik Elektro ITB, 16 Des. 2026.
[11] J. B. Jensen dan S. Skogestad, Optimal operation of a mixed fluid cascade LNG plant, ESCAPE-16, 2006.
[12] V. Alstad, S. Skogestad, E. S. Hori, Optimal measurement combinations as controlled variables, J. Process Control 19, 2009.
[13] M. G. Jacobsen dan S. Skogestad, Active constraint regions for optimal operation, Ind. Eng. Chem. Res. 50, 2011.
[14] S. Skogestad, Simple analytic rules for model reduction and PID controller tuning, J. Process Control 13, 2003.
[15] Texas Instruments, ADS111x data sheet SBAS444E, Des. 2024 (laju 8–860 SPS; impedansi masukan common-mode 6 MΩ pada ±4,096 V).
[16] Microchip, MCP4725 data sheet DS22039D (gain error ±2% FSR maks., offset 0,75% FSR maks., INL ±14,5 LSB maks., DNL ±0,75 LSB maks., drift gain −3 ppm/°C; referensi =
VDD).
[17] Espressif, ESP32 Series Datasheet, subbab 4.9 (Tabel 4-3, 4-4, 4-6) dan Tabel 5-4.

   60

## Slide 61

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran N (2/2)   ← slide 24   daftar lampiran

Referensi
[18] Espressif, ESP32-DevKitC V4 User Guide, docs.espressif.com.
[19] Raspberry Pi Ltd, Raspberry Pi 3 Model B, halaman produk (4 inti 1,2 GHz, 1 GB, catu micro-USB hingga 2,5 A), diakses 18 Des. 2026.
[20] NVIDIA, Jetson Orin Nano Developer Kit User Guide (daya 7–25 W); NVIDIA Technical Blog, “Jetson Orin Nano Developer Kit gets a super boost”, Des. 2024.
[21] thinkstep AG, Greenhouse Gas Intensity of Natural Gas, 2017, hlm. 51.
[22] Sirkuitku, layanan cetak PCB FR4 Rp1.200/cm², diakses 29 Okt. 2026.
[23] CNC Store Bandung, ESP32-DevKitC V4 WROOM-32D Rp81.500, diakses 15 Des. 2026.
[24] Eltech Online, USB logic analyzer 24 MHz 8 kanal, diakses 15 Des. 2026.
[25] Emerson, Rosemount 3051 Pressure Transmitter, datasheet 00813-0105-4001 (akurasi acuan 0,04% rentang).
[26] K. J. Åström dan R. M. Murray, Feedback Systems, ed. 2, 2021, Bab 11.
[27] IEC 61140:2016, Protection against electric shock; IEC 60364-4-41 (ELV: ≤ 120 V DC tanpa riak).
[28] A. Verheyleweghen dan J. Jäschke, Self-optimizing control of an LNG liquefaction plant, J. Process Control 74, 2019.
[29] Core Electronics, NVIDIA Jetson Orin Nano Super Developer Kit (catu 19 V 45 W; 100 × 79 × 21 mm; 7–25 W), diakses 18 Des. 2026.
[30] J. Lienig dan H. Bruemmer, Fundamentals of Electronic Systems Design, Springer, 2017, Bab 5 (termal) dan 6 (EMC, grounding).
[31] G. E. Dieter dan L. C. Schmidt, Engineering Design, ed. 4, McGraw-Hill, 2009, Bab 3, 7, 14, 15.
[32] R. M. Ford dan C. S. Coulston, Design for Electrical and Computer Engineers, McGraw-Hill, 2008.
[33] IEC 60529, Degrees of protection provided by enclosures (IP code).
[34] Muhammadiyah, Kalender Hijriah Global Tunggal: 1 Syawal 1448 H = 9 Mar. 2027 (dikutip metrotvnews.com), diakses 18 Des. 2026.

   61

## Slide 62

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran O   ← slide 16   daftar lampiran

Tempat membeli komponen
 Kode   Komponen   Toko   Link

 T1   ESP32-DevKitC V4 (cadangan)   CNC Store Bandung   tokopedia.com/cncstorebandung/esp32-esp-32-devkitc-v4-wroom-32d-wifi-bluetooth-plus-kabel-micro-usb

 T2   DAC MCP4725 12 bit   Akhishop Electronics   tokopedia.com/akhishop/mcp4725-i2c-dac-breakout-module

   tokopedia.com/jogjarobotika/ads1115-module-i2c-16-bit-adc-4-channel-adc-analog-to-digital-module-
 T4   ADC ADS1115 16 bit   Jogjarobotika
   1730825830861145181

 T5   OLED 0,96 inci SSD1306   Beetrona   tokopedia.com/beetrona/module-display-oled-128x64-lcd-12c-0-96-inch-arduino-putih

 T6   Konektor GX16   DW-Store Online   tokopedia.com/dw-store/socket-jack-plug-konektor-aviation-cb-gx16-gx-16-2p-3p-4p-5p-6p-7p-8p-male-2p

 T7   Soket DC barrel panel 5,5 × 2,1   ichibot   tokopedia.com/ichibot/socket-power-dc-dengan-baut-untuk-box-dc-022-dc-5-5-x-2-1mm

 T8   microSD 32 GB   Jayjayshop   tokopedia.com/jay-jays/sandisk-ultra-microsdhc-xc-card-uhs-i-class-10-a1-120mb-s-sdsqua4-32gb

 T9   Logic analyzer 24 MHz 8 kanal   Akhishop Electronics   tokopedia.com/akhishop/usb-logic-analyze-24m-8ch

 T10   Sakelar toggle   arduino-robot   tokopedia.com/arduino-robot/saklar-toggle-rocker-on-off-lampu-dot-led-12v

 T11   Adaptor 5 V 2 A   kedaicomp   tokopedia.com/kedaicomp/adaptor-5v-2a-adapter-power-supply-5-volt-2amper-adaptor-dc-5v-2a

   Op-amp MCP6002/LMV358, sakelar putar, tombol, LED,
 –   Jaya Plaza   Jaya Plaza
   polyfuse, standoff M3, enclosure ABS

 –   PCB dua lapis   JLCPCB (dikirim ke Indonesia)   https://jlcpcb.com

Semua komponen dibeli di Indonesia; hanya PCB yang dipesan ke JLCPCB, atau ke pembuat PCB lokal (Sirkuitku [22]). DAC memakai MCP4725 karena dijual di toko lokal. Op-amp
MCP6002 tidak ditemukan di toko online; dicari di Jaya Plaza, dengan LMV358 sebagai pengganti. Jangan memakai LM358: keluarannya tidak sampai 3 V pada catu 3,3 V.

Sumber: Tokopedia, dicek 19 Des. 2026; Jaya Plaza = pasar elektronik Bandung   62

## Slide 63

   B100   Produk   Spesifikasi   Desain   Uji   Jadwal   Dampak   Lampiran

   Kembali:
Lampiran P   ← slide 6   daftar lampiran

Dasar bentuk produk: syarat, aturan TA, dan contoh
Syarat bentuk alat (diuji di slide 12)   Pedoman dan PPA   Contoh di PPA02, slide 35

• Harus ada perangkat keras, bukan   • Pedoman 2: harus mengandung   Kartu Intel Pro1000
   Alat uji ini
   XF
  perangkat lunak saja   perancangan perangkat keras
• Kilang cukup dimodelkan; perangkat   • Pedoman 3.3.1: setidaknya bukan software   Klien   pengguna militer   pembimbing industri
  kerasnya adalah pengendali   murni di PC, terlebih simulasi dengan
• Embedded board yang mengirim data   software yang sudah ada   pengaruh   pengaruh perangkat
   Efek yang
   lingkungan ekstrem   kendali fisik
  kilang, bukan komputer biasa   • Pedoman 5.4: peneliti dapat menjadi user   belum
   terhadap margin   terhadap kinerja
   dari testbed   diketahui
• Fokus pada membangun sistem kendali   daya optik   kendali
   • PPA01: integrasi sistem, perangkat keras
• Spesifikasi alat: akurasi, laju sampling,   alat eksperimen +
   dan perangkat lunak   Produk   alat uji + prosedur uji
  error, overshoot, ukuran, massa, daya   prosedur uji

   Tujuan proyek contoh itu: “design the experimental
   equipment and test procedures to determine the
   effects”.
   Bentuk HIL adalah hasil pemilihan arsitektur (G1 dari
   Pedoman 3.3.1), bukan titik awal.

Sumber: [2], [4], [5], [6]   63
