# Current seminar deck, text copy (113 slides, 30 December 2026)

Automatic text copy of `TA262701038_Seminar.pptx` in this folder. Slide numbers here, in the deck and in the PDF are the same. The deck has no speaker notes and no hidden slides. Slides 1–24 are the talk, 25 is the appendix index, and 26–113 are the appendix.

- "Lampiran:" and "Kembali:" lines are the navigation buttons on the slide.
- `[Grafik, x: y]` lists the values plotted in a chart. Long curves are thinned out.
- `[Gambar: ...]` is a picture. Quoted journal and datasheet pages are pictures, so open the PDF to read them.
- Text inside diagrams is listed without its arrows; use the PDF for how the blocks connect.
- Subscripts are flattened: TLNG is the LNG temperature, cs the setpoint of c.
- Numbers in square brackets are the references on slides 60–62.

## Slide 1: LNG Control (judul)
[Gambar: Kapal tanker LNG di terminal Hammerfest]
[Gambar: Logo ITB]
[Gambar: Logo STEI ITB]
TA2627.01.038
LNG Control
Alat Uji Hardware-in-the-Loop untuk Sistem Kendali Self-Optimizing Kilang LNG Hammerfest (Snøhvit)
B200 dan B300
Bennaya Jonathan Raja Partogi Siagian (13223099)
Gregorius Yoga Robianto (13223010)
Pembimbing akademik: Nur Ahmadi, Ph.D. dan Anggera Bayuwindra, Ph.D. | Pembimbing industri: Risvan Dirza, Ph.D.
4 Januari 2027 | Capstone Engineering Design, EL4090

## Slide 2: Rumusan masalah
B100, Subbab 2.1 (rangkuman 1/4)
Lampiran: A angka model; I kilang nyata; R dua sebab; S komposisi; U noise; W metode SOC
Seberapa dekat operasi pendingin kilang LNG dengan titik termurahnya (optimum) bila kondisi kilang berubah dan pengendalinya tidak sempurna?
Operasi menjauh dari optimum karena dua sebab, dan pengaruh sebab kedua belum diukur di perangkat kendali fisik.
Sebab 1: kondisi kilang berubah
Gas umpan, suhu air laut, atau batas daya berubah, sehingga titik termurah siklus pendingin mixed fluid cascade (MFC) bergeser. Komposisi refrigeran ikut menentukan titik itu (Lampiran S).
Untuk sebab ini dipilih self-optimizing control (SOC), yang menjaga gabungan pengukuran tetap konstan (Lampiran W).
Sebab 2: pengendalinya tidak sempurna
Pengukuran membawa noise dan bias, resolusinya terbatas, perintah terlambat, dan sensor dapat gagal (Lampiran R).
Studi SOC kilang LNG yang dirujuk menetapkan besar noise di simulasi (Lampiran U), sedangkan produk TA ini dirancang untuk mengukur pengaruhnya di perangkat kendali fisik.

| 5W1H | Jawaban |
|---|---|
| Siapa | Perancang struktur kendali (peneliti kendali di industri, misalnya pembimbing industri kami) |
| Apa | Jarak operasi dari optimum, yaitu selisih terhadap biaya terendah pada kondisi yang sama |
| Kapan, di mana | Saat struktur kendali masih dirancang, sebelum diterapkan ke sistem kendali terdistribusi (DCS) kilang Hammerfest; alat uji dipakai di meja lab |
| Mengapa (akar masalah) | Besar error masih ditetapkan di simulasi, belum diukur. Pada model proses, kerugian terburuk naik dari 0,65 menjadi 281,4 USD/jam bila jarak aman (back-off) dan error acak instrumen (0,4 K untuk suhu LNG, TLNG) ikut dihitung (Lampiran A) |
| Bagaimana | Saat ini, pengaruh error pengendali dihitung lewat simulasi, sedangkan idealnya pengaruh itu diukur di perangkat fisik dengan gangguan sinyal yang besarnya dapat diatur |

Sumber: [1] hlm. 495–496, [22], [23], [24]; angka kerugian dari simulasi model proses

## Slide 3: Kebutuhan dan stakeholder
B100, Subbab 2.1.4 (rangkuman 2/4)
Lampiran: B bobot kebutuhan; L dokumen

| Kebutuhan B100 | Kano | Bobot | Pada alat uji |
|---|---|---|---|
| N1 Kinerja ekonomi | kinerja | 0,394 | kinerja kendali terukur tiap uji |
| N2 Pemenuhan batas | wajib (syarat gugur) | 0,124 | nilai proses di model tidak melewati batas |
| N3 Perintah tepat waktu | wajib (syarat gugur) | 0,234 | siklus scan, jitter, latensi terbatas |
| N4 Kemudahan penggunaan | wajib | 0,124 | status jelas, tanpa laptop |
| N5 Bukti kinerja | kinerja | 0,124 | rekaman lengkap, uji bisa diulang |

Bobot dari analytic hierarchy process (AHP) kriteria B100, consistency ratio (CR) ≈ 0,002; matriks dan pohon kebutuhan ada di Lampiran B.
Kutipan langsung pengguna (3 Okt. 2026)
“[...] keuntungan MFC justru pada flexibilitas untuk mengontrol komposisi refrigerantnya. [...] Pendekatan dengan loss yang paling sedikit adalah pendekatan terbaik.”
Untuk alat uji (20 Des. 2026): “test bench ini produk yang menarik yang saya rasa sudah sejalan dengan diskusi saya di awal-awal dengan Pak Nur.”

| Stakeholder | Kebutuhan utama | Konflik |
|---|---|---|
| Pengguna peneliti: Risvan Dirza, Ph.D. | akurasi model, rekaman (N1, N5) | akurasi vs. biaya board |
| Penilai: pembimbing akademik, Dosen Tim TA | perangkat keras sungguhan, spesifikasi yang terukur | lingkup vs. 32 minggu |
| Pengguna lain: pengajar, peneliti lab | mudah dipasang, status jelas (N4) | sederhana vs. jumlah saluran |
| Pendana: tim dan Prodi (anggaran tunai ≤ Rp1,5 juta) | biaya terkendali | anggaran vs. realisme |
| Bukan pengguna: operator kilang | tidak untuk keputusan operasi | berlabel prototipe konsep |

Pembuat: Bennaya (sistem kendali, perangkat keras, perangkat lunak board pengendali); Yoga (model proses, model kilang di board, skenario).
Pengelola alat setelah TA: laboratorium pembimbing (usulan).
Regulasi dan acuan: Pedoman TA [41], IEC 61140 [38]. Mitra: pemasok modul dan PCB [60], [61].
Sumber: dokumen B100 Tabel 4 dan A6; [41] subbab 5.4; [46]

## Slide 4: Analisis batasan
B100, Subbab 2.1.3 dan 2.3 (rangkuman 3/4)
Lampiran: A angka model; J biaya; C11 termal; C12 keselamatan; AC pemeriksaan model; AD data kilang

| Batasan | Nilai | Akibat bagi desain |
|---|---|---|
| Tim dan waktu | 2 orang × ≥ 15 jam/minggu × 32 minggu ≈ 960 jam [41] | Tim memakai modul siap pakai, sehingga hanya 2 PCB yang dirancang sendiri |
| Anggaran tunai | ≤ Rp1,5 juta (batasan proyek, bukan spesifikasi) | Modul siap pakai dari toko lokal; PLC industri tidak terjangkau |
| Data kilang | tidak tersedia | Model disusun dari pustaka dan data publik (Lampiran AD); alat uji berlabel prototipe konsep |
| Aturan TA | harus ada perancangan perangkat keras [41] | Sistem kendali berjalan di perangkat keras sungguhan, tanpa laptop; jumlah board dipilih di B300 (slide 13) |
| HSE | tegangan ekstra-rendah; panas; limbah elektronik | Di dalam enclosure hanya 19 V, 5 V, 3,3 V DC (≤ 20 V, S34); adaptor bersertifikat di luar; kenaikan suhu ≤ 15 K; modul dipakai ulang |
| Manufaktur | dirakit tim di lab, satu unit | Modul siap pakai di soket; 2 PCB dua lapis dari pabrik PCB; tanpa penyolderan manual SMD fine-pitch |
| Regulasi | acuan ELV dan IP, bukan sertifikasi | IEC 61140 (ELV ≤ 120 V DC) [38], IEC 60529 IP20 [39]; diberi label prototipe, bukan alat ukur bersertifikat |
| Lingkup kendali | lapisan setpoint; proteksi kilang terpisah | Pengendali tidak menggantikan sistem proteksi; hanya diuji di lab, tidak tersambung ke kilang |
| Komputasi model | tiap titik operasi model proses dihitung dengan menyelesaikan satu sistem persamaan nonlinier | Model dinamik dengan Δt tetap di board kilang; model proses dihitung offline sebagai acuan |
| Keamanan, kesejahteraan, budaya, global, keberlanjutan | alat offline, tanpa data rahasia; tidak berdampak langsung pada kesejahteraan atau budaya | Dashboard web read-only, dengan password; board dipakai ulang; tanpa baterai |

Sumber: [41] subbab 4.2, [57], [38], [39]; batasan proyek dari dokumen B100

## Slide 5: Alternatif solusi
B100, Subbab 2.2 (rangkuman 4/4)
Lampiran: B bobot kebutuhan; C asal konsep; W metode SOC; Z metode pembanding; AI 3/3 tabel setpoint
Metode kendali (AHP di B100)
S1 Penjadwalan setpoint
0,243
S2 Self-optimizing control
0,403
S3 Feedback RTO
0,353
Bentuk produk (dipilih di B300)
B100: model virtual di komputer (rencana Jetson Orin Nano), pengendali fisik, board antarmuka.
B300: lima arsitektur dibandingkan (slide 13), dan yang terpilih adalah dua embedded board yang tersambung lewat sinyal analog.
Feedback RTO unggul pada economic loss dan penanganan batas, sedangkan SOC unggul pada data dan perhitungan, implementasi, dan pembuktian, karena H dihitung sebelum operasi. Feedback RTO yang dibandingkan memerlukan estimasi gradien selama operasi, sedangkan RTO konvensional menunggu steady state (Lampiran Z). Arsitektur perangkat dipilih terpisah di B300 ([41] subbab 3.3.6).

| Kriteria | Bobot | SOC | Feedback RTO | Selisih × bobot |
|---|---|---|---|---|
| C1 economic loss | 0,394 | 0,309 | 0,582 | −0,108 |
| C2 data dan perhitungan | 0,234 | 0,582 | 0,109 | +0,111 |
| C3 implementasi dan penggunaan | 0,124 | 0,444 | 0,111 | +0,041 |
| C4 penanganan batas | 0,124 | 0,286 | 0,571 | −0,035 |
| C5 kemudahan pembuktian | 0,124 | 0,444 | 0,111 | +0,041 |

Kepekaan terhadap bobot
Selisih skornya 0,050. Feedback RTO baru melampaui SOC bila bobot C1 lebih dari 0,4885 atau bobot C4 lebih dari 0,2553, dengan rasio bobot lain tetap (dokumen B100).
CR ≈ 0,002; matriksnya ada di Lampiran B. RTO = real-time optimization.
Sumber: dokumen B100 Tabel 6–7 dan A6; [44]; [8] hlm. 2; [3] hlm. 230

## Slide 6: Dari B100 ke B200: alasan membuat alat uji
B100, Subbab 2.1.3–2.1.5 dan 2.2
Lampiran: B bobot; C asal konsep; P dasar bentuk; S komposisi; T rasio FF; AG alat HIL lain
Sebab 1: kondisi berubah
Operasi pendingin MFC menjauh dari optimum saat kondisi berubah.
B100 memilih SOC dari tiga metode (skor AHP 0,403).
Sebab 2: pengendali tak sempurna
B100 mencatat data sensor dapat bising, bias, atau terlambat (Tabel 8), dan belum ada uji pada perangkat kendali fisik (P5).
B200 dan B300: alat uji
B200 memuat spesifikasi alat ujinya, sedangkan B300 memuat desainnya.
Alat ini dirancang untuk mengukur pengaruh sebab 2 pada kinerja SOC.

|  | B100 | B200 dan B300 |
|---|---|---|
| Pertanyaan | Bagaimana operasi tetap dekat optimum saat kondisi berubah? | Seberapa besar pengaruh pengendali yang tidak sempurna pada kinerja SOC? |
| Produk | Prototipe pengatur setpoint dengan SOC, diuji secara hardware-in-the-loop (HIL) | Alat uji HIL: kilang dimodelkan, pengendalinya perangkat fisik |
| Peran SOC | Metode kendali yang dipilih | Sistem kendali yang diuji |
| Komposisi | Diatur lewat kendali rasio make-up | Perintah rasio FF-1/2/3 ke model kilang (Lampiran T) |
| Pengguna | Insinyur kendali proses dan operator panel | Peneliti kendali dan perancang struktur kendali |
| Ukuran utama | Economic loss kecil dan semua batas proses terpenuhi | Sinyal akurat, perintah tepat waktu, dan uji dapat diulang |

Dasar yang sama: kebutuhan N1–N5, susunan HIL, Jetson Orin Nano untuk model kilang, dan ESP32 untuk pengendali. Syarat bentuk alat ada di Lampiran P, dan contoh alat uji serupa ada di Lampiran AG.
Sumber: dokumen B100 Tabel 2, 3, 7, 8, Subbab 2.1.5, 2.2.1, 2.2.4; [41]

## Slide 7: Riset dan produk TA
Pemisahan riset dan prototipe
Lampiran: A angka model; C1 spesifikasi; I kilang nyata; K ICD; T rasio FF; AC pemeriksaan model; AD data kilang
Riset (simulasi tim, bersama pembimbing industri)
Model proses kilang: persamaan keadaan Peng-Robinson, CasADi + IPOPT
12 tahap per peralatan
SOC: 17 pengukuran digabung dengan matriks H (slide 8)
Kendali rasio make-up FF-1/2/3 (Lampiran T)
Produk TA: alat uji sistem kendali
Board kilang: model dinamik Δt tetap, diturunkan dari model proses
Rantai sinyal fisik dan panel gangguan
Board pengendali: sistem kendali (PI, c = Hy, mode)
Dirancang, dibangun, diuji di B400–B500
Spesifikasi S01–S45
file konfigurasi ≤ 4 kB
H, cs, daerah, batas, PI, rasio
parameter model dinamik
dan titik acuan uji
log CV/MV dan indeks kinerja
untuk menilai struktur
Skenario penggunaan (normal)
1) pasang alat ≤ 15 menit (S28); 2) muat konfigurasi struktur kendali ≤ 5 menit (S22); 3) pilih skenario gangguan proses; 4) jalankan uji, beri gangguan sinyal, pantau status; 5) unduh log dan indeks kinerja.
Kondisi khusus: data tidak valid → mode BACKUP ≤ 300 ms (S06); simulasi kabel putus → kejadiannya tercatat di log; permintaan gas 110% → pengendali menurunkan laju gas (S42).
Pembagian bidang: proses kimia dan model kilang (Yoga); kendali, elektronika, embedded software (Bennaya).
Sumber: [24]; pemeriksaan model proses ada di Lampiran AC

## Slide 8: Sistem kendali yang diuji
Struktur self-optimizing control (SOC)
Lampiran: U noise; V 17 pengukuran; W c = Hy; X pasangan; Y daerah; AI pasangan; AA PI; AF instrumen
17 pengukuran (y)
3 suhu gas, 7 tekanan, 4 laju alir, 3 suhu kompresor
Gabungan c = Hy
4 variabel terkendali, dihitung tiap 1 s
Pengendali PI
menjaga c dan 5 suhu tetap di setpoint
12 perintah
ke kompresor, valve, dan setpoint tekanan
Tugas dua belas perintah

| Tugas | Jumlah | Cara |
|---|---|---|
| Menjaga suhu LNG dan empat superheat (selisih suhu uap di atas titik jenuhnya) | 5 | loop PI tiap 100 ms, disetel dengan aturan SIMC (Lampiran AA) |
| Menahan batas yang selalu aktif: daya motor LR, tekanan kondensor PR, tekanan keluar SR | 3 | dijaga di nilai batasnya |
| Mendekatkan operasi ke optimum | 4 | c dijaga konstan tiap 1 s (Lampiran X) |

Alasan memakai 17 pengukuran
Himpunan kecil terbaik bergantung pada besar noise, sedangkan besar noise di kilang tidak diketahui. Karena itu, ke-17 pengukuran dipakai semua dan bobotnya diatur oleh matriks H (Lampiran V).
Kerugian rata-rata menurut jumlah pengukuran
[Grafik, x: y]
- kerugian: 4: 18.85; 5: 7.99; 6: 4.36; 7: 3.43; 8: 2.96; 9: 2.64; 10: 2.45; 11: 2.3; 12: 2.24; 13: 2.2; 14: 2.19; 15: 2.17; 16: 2.16; 17: 2.16
Dengan noise studi LNG (Lampiran U), kerugiannya 4,36 USD/jam untuk 6 pengukuran dan 2,16 USD/jam untuk 17 pengukuran. Dengan noise transmitter industri, 17 pengukuran memberi 0,18 USD/jam.
Sumber: [1], [4] hlm. 142; hasil simulasi pada titik nominal. PR, LR, SR = siklus precooling, liquefaction, subcooling

## Slide 9: Kebutuhan, tujuan, dan sasaran awal
B200, Subbab 1.1, 1.2, dan 2
Lampiran: B bobot kebutuhan; D tradeoff
Kebutuhan
Sebelum diajukan ke DCS, struktur kendali perlu diuji di perangkat kendali fisik dengan sinyal analog sungguhan dan gangguan sinyal yang besarnya dapat diatur.
Tujuan
Proyek ini merancang dan membangun alat uji HIL beserta prosedur ujinya untuk mengukur kinerja sistem kendali saat diberi gangguan sinyal dan gangguan proses: steady-state error, overshoot, settling time, dan pelanggaran batas proses.

| Sasaran awal | Ukuran |
|---|---|
| Spesifikasi wajib lulus | 19, diuji pada B500 (slide 11) |
| Spesifikasi kinerja | 26, diuji dan dilaporkan |
| Anggaran tunai | Rp1.247.500 dari batas Rp1,5 juta (slide 18) |
| Waktu | dua anggota, 16 minggu (EL4091) |

| Spesifikasi (sifat alat) | Bukan spesifikasi (hasil ukur alat) |
|---|---|
| Satu besaran, dua angka: kolom TA diuji pada B500; kolom Ideal = sasaran bila waktu dan dana tidak dibatasi | Kerugian ekonomi suatu struktur kendali (sasaran pertama B100); perkiraan besarnya di slide 23 |

Sumber: [43], [45]

## Slide 10: Spesifikasi wajib lulus
B200, Subbab 2.1
Lampiran: C1 register S01–S45; C2; C3; C4; C5; C6; E 1/3 alasan spesifikasi; E 2/3; E 3/3; AN asal angka
Syarat gugur B100 (Kano N2, N3) (5)
Bila salah satu spesifikasi berikut gagal, perintah kendali tidak tepat waktu atau batas proses dilanggar.

| ID | Besaran | TA |
|---|---|---|
| S01 | Waktu hitung model terhadap Δt | ≤ 10% |
| S02 | Periode scan PI | 100 ms |
| S05 | Latensi frame → perintah | ≤ 100 ms |
| S39 | Periode hitung model Δt | ≤ 50 ms |
| S41 | Sampel yang melanggar batas proses | 0 |

Keabsahan hasil uji (8)
Hasil uji dapat dipercaya bila sinyalnya benar, gangguannya sesuai setelan, dan ujinya dapat diulang.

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

Batasan B100 dan keselamatan (6)
Sesuai batasan B100, alat harus bertegangan rendah dan muat di satu meja lab, serta tetap aman saat data hilang.

| ID | Besaran | TA |
|---|---|---|
| S06 | Masuk BACKUP saat data tidak valid | ≤ 300 ms |
| S30 | Daya total | ≤ 30 W |
| S31 | Ukuran luar | ≤ 350 × 250 × 120 mm |
| S32 | Massa | ≤ 2,5 kg |
| S33 | Jumlah masukan DC | ≤ 2 |
| S34 | Tegangan tertinggi | ≤ 20 V DC |

19 dari 45 spesifikasi wajib lulus, sedangkan 26 lainnya adalah spesifikasi kinerja yang tetap diuji dan dilaporkan. Hasil yang gagal dicatat sebagai temuan tentang alat, struktur kendali, atau model.
Contohnya, S14–S18 (overshoot, settling time, perpindahan daerah operasi) mengukur sistem kendali yang diuji, bukan alatnya. S37–S38 menilai kesesuaian model. Perbandingan dua uji pada model yang sama mengurangi pengaruh bias bersama; perbedaan dinamika dan jarak ke batas proses tetap diperiksa. Analisis separuh dan dua kali nilai TA ada di Lampiran AN.
Sumber: dokumen B100 Tabel 4 (Kano) dan batasannya; register lengkap di C1–C6; alasan tiap baris di Lampiran E

## Slide 11: Rencana verifikasi spesifikasi
B200, Subbab 2.3
Lampiran: C14 rencana uji; F 1/3 prosedur uji; F 2/3; F 3/3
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
| E operasi, F fisik | stopwatch, meter daya DC, timbangan, termokopel | 3–30 kali | semua percobaan ≤ batas |

Sumber: [45], [36] Bab 8; tabel per baris di Lampiran F

## Slide 12: Diagram level 0
B300, Subbab 2.1
Lampiran: I kilang nyata; K ICD; AD data kilang
Spesifikasi
Level 0
Alternatif
Level 1
Perilaku
WBS dan Gantt
Alat uji sistem kendali
Menjalankan sistem kendali di perangkat keras sungguhan yang terhubung ke model kilang di embedded board.
Model berjalan real-time 1:1, dengan waktu hitung ≤ 10% dari Δt; scan 100 ms / 1 s; daya ≤ 30 W.
Konfigurasi struktur kendali
file ≤ 4 kB: H, cs, daerah, PI, rasio
Data model kilang
file parameter model dinamik
Skenario gangguan proses
air laut 6–9 °C; gas 100–103%; N₂ ±0,002
Perintah pengguna
tombol: mulai, berhenti, mode, pilih
Injeksi gangguan manual
bias ±5%, noise, kabel putus, valve macet
Daya
DC, ≤ 2 masukan, ≤ 30 W
Gangguan lingkungan
suhu ruang 20–30 °C, EMI, ESD
Log CV/MV dan indeks kinerja
10 Hz; steady-state error, overshoot
Error sinyal terukur
% rentang (≤ 1%), ms
Peristiwa batas, mode, daerah
waktu dan jenis
Status
mode dan daerah, ≤ 1 s; layar, LED, ponsel
Perkiraan kerugian J − J*
untuk diskusi, bukan spesifikasi
Panas
≤ 30 W ke ruang
Kotak = alat uji sebagai satu sistem; isi tiap panah ditulis di atasnya. Panah biru = sinyal atau data, abu-abu = energi atau keluaran tambahan.
Sumber: [45]; spesifikasi S01–S45

## Slide 13: Alternatif arsitektur dan pilihan akhir
B300, Subbab 2.2
Lampiran: B bobot kebutuhan; C asal konsep; D tradeoff

| Alt. | Arsitektur | G1 | G2 | G3 | K1 | K2 | K3 | K4 | K5 | K6 | Skor |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A1 | Simulasi di satu komputer (software-in-the-loop) | ✗ | ✓ | ✗ | – | – | – | – | – | – | gugur G1/G3 |
| A2 | Satu board menjalankan kilang dan pengendali | ✓ | ✓ | ✓ | 1 | 3 | 4 | 4 | 5 | 3 | 3,24 |
| A3 | Dua board, link analog fisik + digital | ✓ | ✓ | ✓ | 5 | 4 | 4 | 4 | 4 | 4 | 4,20 |
| A4 | PLC industri sebagai pengendali + board kilang | ✓ | ✗ | ✓ | – | – | – | – | – | – | gugur G2 |
| A5 | Dua board, link digital saja | ✓ | ✓ | ✓ | 2 | 4 | 4 | 4 | 4 | 4 | 3,60 |
|  | Bobot (AHP kebutuhan B100 × baris spesifikasi) |  |  |  | 0,20 | 0,16 | 0,28 | 0,09 | 0,13 | 0,14 | 1,00 |

Metode: matriks keputusan berbobot. Syarat gugur (G) diperiksa lebih dulu; alternatif yang gugur tidak diberi skor.
G1 bukan perangkat lunak murni di PC; G2 anggaran tunai ≤ Rp1,5 juta; G3 berjalan tanpa laptop.
K1 efek sinyal fisik; K2 ketepatan waktu; K3 akurasi model; K4 operasi mandiri; K5 aspek fisik; K6 kinerja kendali.
Skala: 5 = memenuhi kolom Ideal; 4 = memenuhi TA dengan cadangan; 3 = memenuhi TA; 2 = hampir memenuhi TA; 1 = tidak memenuhi.
Terpilih A3. A3 mendapat skor tertinggi (4,20), di atas A5 dengan link digital saja (3,60) dan A2 dengan satu board (3,24). A1 gugur di G1 dan G3, sedangkan A4 (PLC industri) gugur di G2 walaupun paling realistis.
Pada analisis sensitivitas, A3 tetap teratas walaupun tiap bobot diubah ±20%. Bila bobot K1 dipotong setengah, A3 mendapat 4,11 dan A5 3,78; tanpa K1, keduanya 4,00. Jadi, keunggulan A3 atas A5 seluruhnya datang dari efek sinyal analog fisik, dan efek itulah yang ingin diukur alat ini.
Sumber: [41] subbab 3.3.6, [44], [36] Bab 7; bobot dari dokumen B100; rincian di Lampiran B, Lampiran C, dan Lampiran D

## Slide 14: Diagram level 1
B300, Subbab 2.3
Lampiran: C7 DFD M3; C8 M2, M4–M6; K ICD; Q fungsi modul; C10 sinyal; H 1/2 blok M4/M5
Spesifikasi
Level 0
Alternatif
Level 1
Perilaku
WBS dan Gantt
Alat uji sistem kendali (enclosure M1)
M2 Board model kilang
model dinamik, Δt 50 ms
loop tekanan pc1–pc3
skenario, noise, valve macet
indeks kinerja
M4 Rantai sinyal
AI1–4: DAC → buffer → kabel twisted pair 1 m → filter RC → ADC
AO1–2: arah sebaliknya
M3 Board pengendali
validasi, kalibrasi
c = Hy (1 s), PI 5 loop
pembatas, mode
rasio FF-1/2/3, log
M5 Panel gangguan
bias, kabel putus, noise, valve macet
M6 Daya
19 V → M2; 5 V → M3
link digital UART: D1 ukur, D2 perintah,
D3 konfigurasi, D4 log
Konfigurasi struktur kendali
file ≤ 4 kB: H, cs, daerah, PI, rasio
Data model kilang
file parameter model dinamik
Skenario gangguan proses
air laut 6–9 °C; gas 100–103%; N₂ ±0,002
Perintah pengguna
tombol: mulai, berhenti, mode, pilih
Injeksi gangguan manual
bias ±5%, noise, kabel putus, valve macet
Daya
DC, ≤ 2 masukan, ≤ 30 W
Gangguan lingkungan
suhu ruang 20–30 °C, EMI, ESD
Log CV/MV dan indeks kinerja
10 Hz; steady-state error, overshoot
Error sinyal terukur
% rentang (≤ 1%), ms
Peristiwa batas, mode, daerah
waktu dan jenis
Status
mode dan daerah, ≤ 1 s; layar, LED, ponsel
Perkiraan kerugian J − J*
untuk diskusi, bukan spesifikasi
Panas
≤ 30 W ke ruang
Batas sistemnya sama dengan level 0, sedangkan isi kotak alat uji dirinci menjadi modul M1–M6.
Sumber: [47], [48], [35] Bab 6; fungsi tiap modul di Lampiran Q

## Slide 15: State diagram pengelola mode (M3.5)
B300, Subbab 3.2
Lampiran: C9 siklus kendali; G DFMEA; AJ kabel putus; AJ 3/3 FAULT
INIT
MANUAL
AUTO
BACKUP
FAULT
nyala
konfigurasi valid,
kalibrasi lulus
tombol, data valid
tombol (bumpless)
data tidak valid
(umur > 200 ms, CRC,
rentang): ≤ 300 ms
data valid ≥ 2 s +
konfirmasi → MANUAL
> 10 s di BACKUP
reset
semua mode: hash, watchdog, suhu
Setelah dinyalakan, alat berada di INIT dan masuk MANUAL bila konfigurasi valid (kode hash cocok) dan kalibrasi lulus. Dari MANUAL, tombol mode memindahkan alat ke AUTO bila data valid. Perpindahan AUTO ke MANUAL berlangsung tanpa lonjakan, karena PI mengikuti keluaran manual (tracking). Bila data tidak valid (umur > 200 ms, CRC salah, atau di luar rentang), alat pindah dari AUTO ke BACKUP, yang menahan perintah valid terakhir paling lama 10 s, lalu ke FAULT. Hash yang berubah, kalibrasi gagal, watchdog, tenggat hitungan model terlewat tiga kali berturut-turut, atau suhu board berlebih membawa mode apa pun ke FAULT, dan FAULT hanya dapat ditinggalkan lewat reset. Keluaran tiap sinyal pada FAULT dirinci di Lampiran AJ.
Sumber: [11], [36] Bab 14; dokumen B100 Tabel 8; S06, S18

## Slide 16: Pemilihan board dan konverter
B300, Subbab 3.2 dan Lampiran A
Lampiran: B bobot; C asal konsep; C10 daftar sinyal; H 1/2 blok M4/M5; H 2/2 enclosure; O tempat beli; AM harga board

| Board kilang | S01 | B0 | B1 | B2 | B3 | B4 | B5 | B6 | Skor |
|---|---|---|---|---|---|---|---|---|---|
| Jetson Orin Nano Super Dev Kit | bersyarat: diukur di PoC | 5 | 5 | 2 | 3 | 5 | 4 | 3 | 4,38 |
| Raspberry Pi 3 Model B | diukur di PoC | 2 | 3 | 3 | 4 | 5 | 4 | 4 | 3,24 |
| ESP32 kedua | gugur: memori tidak cukup | – | – | – | – | – | – | – | gugur |
| Bobot |  | 0,24 | 0,29 | 0,06 | 0,04 | 0,08 | 0,23 | 0,06 | 1,00 |

| Board pengendali | B1 | B2 | B3 | B4 | B5 | B6 | Skor |
|---|---|---|---|---|---|---|---|
| ESP32-DevKitC V4 WROOM-32D | 5 | 5 | 5 | 3 | 4 | 5 | 4,49 |
| Raspberry Pi 3 Model B | 2 | 3 | 4 | 5 | 4 | 4 | 3,26 |
| Jetson Orin Nano | 2 | 2 | 3 | 5 | 4 | 3 | 3,05 |
| Bobot | 0,38 | 0,08 | 0,05 | 0,10 | 0,31 | 0,08 | 1,00 |

Untuk board kilang, S01 (waktu hitung model ≤ 10% Δt) adalah syarat gugur. Bobot kriteria board diturunkan dengan cara yang sama dari baris spesifikasi.
B0 akurasi model dinamik penuh; B1 periode Δt/scan; B2 daya; B3 waktu nyala; B4 file konfigurasi, rekaman, ponsel; B5 jumlah pin masukan/keluaran (I/O); B6 ukuran.
Konverter terhadap S07 dan S08 (TA)

| Pilihan | Datasheet | Hasil |
|---|---|---|
| ADC internal ESP32, 12 bit | ±60 mV pada 150–2.450 mV setelah kalibrasi (≈ 2,6%) [56] | gagal S07 |
| ADC luar 12 bit (ADS1015) | resolusi 2 mV pada ±4,096 V = 0,067% rentang | gagal S08 |
| ADC luar 16 bit, 4 masukan (ADS1115) | gain error 0,15% maks., INL 1 LSB, 0,125 mV/kode [47] | lulus (hitungan) |
| DAC internal ESP32, 8 bit | resolusi 13 mV = 0,43% rentang [56] | gagal S08 |
| DAC PWM + filter RC | ripple kecil berarti tunda filter besar; perlu filter orde 2 | belum memenuhi |
| DAC luar 12 bit, 4 keluaran (MCP4728) | tidak dijual di toko Indonesia, sehingga harus diimpor | gugur (harus impor) |
| DAC luar 12 bit, 1 keluaran per modul (MCP4725) | ±2% maks. sebelum kalibrasi 11 titik; 0,81 mV/kode; referensi = VDD 3,3 V [48] | lulus (hitungan) |

Terpilih: Jetson Orin Nano Super sebagai board kilang, bersyarat sampai S01 diukur di PoC. Raspberry Pi 3B dipakai hanya bila lulus S01; harga dan pembanding lain ada di Lampiran AM. ESP32-DevKitC V4 dipilih sebagai board pengendali karena scan FreeRTOS-nya deterministik. Sisi penerima memakai ADC 16 bit ADS1115, sedangkan sisi pengirim memakai DAC 12 bit MCP4725 (satu modul per sinyal). MCP4728 gugur karena hanya bisa dibeli lewat impor.
Sumber: [47], [48], [56], [58]; konsep dan perbandingan di Lampiran C

## Slide 17: Verifikasi desain: anggaran error dan latensi
B300, Subbab 3.2 dan Lampiran B
Lampiran: C9 siklus kendali; C11 daya, termal; G DFMEA; H termal; AA PI; AH arti error; AJ kabel putus; AK INL, jadwal

| Sumber error (saluran ukur, rentang 3,0 V) | Dasar | mV |
|---|---|---|
| Sisa INL dan DNL DAC setelah kalibrasi 11 titik | nilai rancangan setara DNL ±0,75 LSB [48]; diukur di PoC | 0,60 |
| Kuantisasi DAC | ±0,5 LSB × 0,81 mV [48] | 0,40 |
| Drift gain DAC, ±10 K | 3 ppm/K × 10 K × 3 V [48] | 0,09 |
| Drift VDD 3,3 V sebagai referensi DAC, ±10 K, setelah kalibrasi | 50 ppm/K × 10 K × 3 V; nilai rancangan, diukur di PoC | 1,50 |
| Offset dan drift buffer op-amp setelah kalibrasi | nilai rancangan sisa offset, diukur di PoC | 0,10 |
| Pembebanan filter RC oleh ADC (1 kΩ / 6 MΩ), sisa setelah kalibrasi | 0,017% sebelum kalibrasi [47] | 0,05 |
| Drop tegangan ground (star ground, ≤ 3 mA × 84 mΩ) | [35] Bab 6 | 0,25 |
| INL dan noise ADC (rerata 6 sampel) | INL 1 LSB [47] + noise 1 LSB (nilai rancangan); 0,125 mV/LSB | 0,25 |
| Ketidakpastian multimeter 4½ digit pada 3 V | ±(0,05% + 2 digit), kelas alat 4½ digit | 1,70 |
| Jumlah error rancangan (desain / dengan multimeter) | 0,11% / 0,16% rentang | 3,24 / 4,94 |

Batas S07 TA 1% rentang = 30 mV; desain 3,24 mV (0,11% rentang), cadangan ≈ 9× (≈ 6× bila ketidakpastian multimeter ikut dihitung). S07 Ideal 0,1% = 3 mV belum tercapai: drift VDD sebagai referensi DAC paling besar. Bila kalibrasi tidak mengurangi INL sama sekali, error menjadi 14,32 mV, masih di bawah batas TA (Lampiran AK).
Gain error MCP4725 (±2% maks.) melebihi batas S07 sebelum kalibrasi, sehingga kalibrasi 11 titik wajib dijalankan tiap kali alat dinyalakan.

| Latensi S05 (kirim frame → perintah) | ms |
|---|---|
| Frame D1 di kabel (120 B, 460,8 kbaud) | 2,6 |
| Periksa CRC, nomor urut, umur | 0,5 |
| c = Hy, PI, pembatas (5 loop) | 5,0 |
| Frame D2 di kabel (68 B) | 1,5 |
| Tulis DAC lewat I2C 400 kHz | 0,5 |
| Cadangan jitter task | 1,0 |
| Jumlah sejak frame dikirim (TA ≤ 100 ms) | 11,1 |

Scan board pengendali dipicu oleh frame D1 yang tiba setiap 100 ms, sehingga data tidak perlu menunggu satu siklus scan penuh.
Umur frame diperiksa setiap 10 ms, sehingga dua frame yang hilang membawa pengendali ke BACKUP dalam ≤ 220 ms (S06 ≤ 300 ms). Kabel analog putus baru terbaca setelah ≈ 1,8–2,4 s pada nilai awal pull-up dan C, belum memenuhi S06; usulan perbaikan untuk B400 ada di Lampiran AJ.
Tunda jalur ukur total sekitar 10 + 48 + 25 + 50 ≈ 133 ms, atau 47% θ terkecil; PI disetel dengan θeff = θ + 0,13 s.
Daya maksimum 26,0 W (S30 ≤ 30 W). Dengan konveksi alami saja, suhu di dalam enclosure naik ≈ 18 K, di atas S36 TA 15 K, sehingga aliran udara kipas board kilang diperlukan.
Sumber: [47], [48], [35], [36] Bab 8; perhitungan rancangan; arti error dalam kelvin di Lampiran AH

## Slide 18: Daftar komponen (BOM) dan biaya
B300, Lampiran D
Lampiran: C13 ekonomi; J biaya; O tempat beli; AM harga board; AP hari libur

| Item | Kategori | Jml | Harga satuan | Subtotal | Lead time | Sumber |
|---|---|---|---|---|---|---|
| Jetson Orin Nano Super Developer Kit, dengan adaptor 19 V 45 W (kilang) | Elektronik, daya | 1 | Rp11.650.000 | Rp11.650.000 | tersedia | Tokopedia [T1]; [57], [58] |
| ESP32-DevKitC V4 WROOM-32D (pengendali) | Elektronik | 1 | Rp115.000 | Rp115.000 | tersedia | Tokopedia [T2] |
| Modul ADC 16 bit 4 kanal ADS1115 | Elektronik | 2 | Rp25.000 | Rp50.000 | 2–3 hari | Tokopedia [T3] |
| Modul DAC 12 bit MCP4725 (4 kilang, 2 pengendali) | Elektronik | 6 | Rp21.000 | Rp126.000 | 2–3 hari | Tokopedia [T4] |
| OLED 0,96 inci I2C (SSD1306) | Elektronik | 2 | Rp35.000 | Rp70.000 | 2–3 hari | Tokopedia [T5] |
| Op-amp rail-to-rail MCP6002, R 1 kΩ, C 10 µF | Elektronik | 1 | Rp50.000 | Rp50.000 | 1 hari | Tokopedia [T6]; Jaya Plaza (perkiraan) |
| PCB rantai sinyal + panel gangguan, 2 × 100 cm² | Elektronik | 2 | Rp120.000 | Rp240.000 | 2 minggu | Rp1.200/cm² [60]; [T7] |
| Sakelar, sakelar putar bias, tombol, LED | Mekanik | 1 | Rp120.000 | Rp120.000 | 2–3 hari | Tokopedia [T8] [T9]; Jaya Plaza (perkiraan) |
| Sakelar daya, LED daya, polyfuse 5 V | Daya | 1 | Rp25.000 | Rp25.000 | 2–3 hari | Jaya Plaza (perkiraan) |
| Konektor berkunci beda jenis (19 V, 5 V, analog, UART), kabel twisted pair | Mekanik | 1 | Rp55.000 | Rp55.000 | 2–3 hari | Tokopedia [T10] [T11] |
| Enclosure ABS ±250 × 190 × 80 mm, panel depan, dudukan | Mekanik | 1 | Rp250.000 | Rp250.000 | 1 minggu | Tokopedia [T12]; Jaya Plaza (perkiraan) |
| Adaptor 5 V 2 A untuk pengendali dan kabel USB | Daya | 1 | Rp60.000 | Rp60.000 | 2–3 hari | Tokopedia [T13] (perkiraan) |
| Kartu microSD 32 GB | Elektronik | 1 | Rp88.000 | Rp88.000 | 2–3 hari | Tokopedia [T14] |
| Nilai seluruh sistem |  |  |  | Rp12.899.000 |  | semua baris di atas |
| Total anggaran tunai, dengan kontingensi 10% |  |  |  | Rp1.247.500 |  | sisa Rp252.500 dari Rp1.500.000 |

Jetson dan ESP32 sudah tersedia, sehingga anggaran tunai hanya untuk komponen lain: Rp1.134.000 + dana kontingensi sekitar 10% Rp113.500. Pemilihan kedua board memakai kriteria teknis; ketersediaannya tidak diberi skor (slide 16). Harga kedua board dibaca pada 30 Des. 2026, harga komponen lain pada 19 Des. 2026; “perkiraan” dipastikan saat memesan.
Dengan harga 30 Des. 2026, anggaran tunai menjadi Rp1.414.789, masih di bawah Rp1,5 juta (Lampiran O). Bila harga PCB menjadi dua kali lipat, batas itu terlewati, sehingga M4 dan M5 perlu digabung dalam satu PCB. Logic analyzer dipinjam dari lab.
Sumber: toko T1–T16 di Lampiran O; [60], [57], [58]; harga Jaya Plaza adalah perkiraan

## Slide 19: Proof of Concept (PoC): rencana
B300, Subbab 4 (Tabel 4)
Lampiran: C14 rencana uji; H 1/2 blok M4/M5; H 2/2 enclosure; AB respons simulasi; AJ kabel putus; AK jadwal hitung; AP hari libur

| Proof of concept | Setup uji | Kriteria lulus | Kapan |
|---|---|---|---|
| Demonstrasi end-to-end: 1 loop tertutup (TLNG) | board kilang → DAC → kabel → ADC → board pengendali → perintah → board kilang | loop berjalan 10 menit; kabel dicabut → BACKUP lalu FAULT; log bisa diunduh | W1 |
| Model dinamik di board kilang (S01) | Δt 50 ms, pin uji TP1 + logic analyzer | waktu hitung ≤ 10% dari Δt pada beban penuh | L2–L4 |
| Rantai sinyal 1 kanal (S07, S08) | DAC → buffer → kabel 1 m → RC → ADC; multimeter, 11 titik | error ≤ 1% rentang setelah kalibrasi | L2–L3 |
| Link UART, frame D1 (S05, S12) | kabel twisted pair 1 m, log 1 jam | frame rusak ≤ 0,1%; D1 ≈ 2,6 ms | L4 |
| Waktu nyala board kilang (S23) | stopwatch, diulang 10 kali | ≤ 120 s | L2 |

Pilihan board kilang masih bersyarat sampai waktu hitungnya diukur pada PoC; Raspberry Pi 3B dipakai hanya bila lulus S01.
PCB baru dipesan setelah PoC rantai sinyal lulus (3.1 bergantung pada 2.2), dengan sasaran 21 Jan. agar tiba sebelum libur Imlek 5–6 Feb. (Lampiran AP). Bila PCB baru tiba setelah 4 minggu, float jalur kritis habis, sehingga rantai sinyal dirakit sementara di PCB berlubang (perfboard) agar integrasi tetap berjalan.
L1–L4 = minggu libur semester; W1–W16 = minggu kuliah; float = kelonggaran waktu.
Sumber: [57], [61]; WBS 2.1–2.3; contoh respons di simulasi ada di Lampiran AB

## Slide 20: Matriks ketertelusuran
B200, Lampiran E; B300, Lampiran F
Lampiran: E 1/3 alasan spesifikasi; E 2/3; E 3/3; F 1/3 prosedur uji; F 2/3; F 3/3

| Masalah (P) → tujuan (O) → kebutuhan (N) → fungsi (F) di B100 | Spesifikasi (B200) | Elemen desain (B300) |
|---|---|---|
| P1 → O1 → N1 Kinerja ekonomi → F1 Penyesuaian operasi | S04, S11, S15, S37, S38, S40, S43, S44, S45 | M2.1 model dinamik; M2.3 skenario; M3 siklus 100 ms/1 s; M2 Δt 50 ms; M3.2–M3.5; M4 rantai sinyal; M3.1 kalibrasi |
| P2 → O2 → N2 Pemenuhan batas proses (gugur) → F2 Pembatasan operasi | S07, S08, S09, S14, S16, S17, S19, S20, S21, S41, S42 | M3.2 aturan daerah, M3.3 selektor; M3.2–M3.5; M2.1 model dinamik; M3.3 selektor kapasitas, M2.3 skenario; M4 rantai sinyal; M3.1 kalibrasi; M5 panel gangguan; M2.4 injeksi |
| P3 → O3 → N3 Perintah tepat waktu (gugur) → F3 Pembaruan perintah | S01, S02, S03, S05, S10, S12, S13, S39 | M2.1 model dinamik; M2 Δt 50 ms; M3 siklus 100 ms/1 s; M4 rantai sinyal; M3.1 kalibrasi |
| P4 → O4 → N4 Kemudahan penggunaan → F4 Status dan mode | S06, S18, S23, S24, S28 | M1 enclosure, kartu petunjuk; M2.5 file dan ponsel; M3.6 log; M3 layar dan LED; M3.1 validasi, M3.5 mode; M3.3 tracking PI |
| P5 → O5 → N5 Bukti kinerja → F5 Perekaman hasil | S22, S25, S26, S27, S29, S35, S36 | M2.5 file dan ponsel; M3.6 log; M2.6 indeks kinerja; M6 daya; M1 enclosure |
| Batasan B100 | S30, S31, S32, S33, S34 | M6 daya; M1 enclosure |

Setiap kebutuhan sudah punya spesifikasi, dan setiap spesifikasi S01–S45 dapat ditelusuri kembali ke kebutuhan atau batasan asalnya, lalu diverifikasi di B500 oleh uji T-S01…T-S45.
Sumber: B200 Tabel E1; B300 Tabel F1; daftar S01–S45 di C1–C6

## Slide 21: Rencana kerja (Gantt) sampai B500
B300, Subbab 4 (Gambar 6)
Lampiran: C15 WBS; C16; AP hari libur; J biaya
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
Natal
Tahun Baru
Nyepi, Idulfitri 8–15 Mar. [40]
1.1 Dokumen B200/B300 ditandatangani (B+Y)
1 mgg
1.2 Validasi masalah dengan pengguna (B)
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
1 mgg
3.4.1 Perangkat lunak M3: validasi, kalibrasi, c = Hy, PI (B)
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
1 mgg
3.9 Dokumen B400 dan Monev B400 (W7) (B+Y)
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
1 mgg
5.2 Finalisasi dan tanda tangan dokumen B (W16) (B+Y)
1 mgg
B200–B300 20 Des.
Monev B400 W7
Monev B500 W14
B-series W16
Angka = durasi (mgg = minggu, +1 = melewati libur Idulfitri). Merah = float ≤ 1 minggu, pada dua jalur: perangkat keras (2.2, 3.1, 3.2, 3.7) dan model kilang (2.1, 3.5), yang bertemu di 3.8. Biru muda = float. Abu-abu = libur (Lampiran AP).
Isra Mikraj 5 Jan.
Imlek 5–6 Feb.
Paskah 25–26 Mar.
Kenaikan 6 Mei
Sumber: [41] subbab 7.2; [40]; jalur kritis dari WBS

## Slide 22: Risiko proyek dan batas produk
B300, Lampiran E
Lampiran: AP hari libur; C6 model kilang; C12 keselamatan; G DFMEA; AC pemeriksaan model

| Risiko | P | D | P×D | Pemicu | Mitigasi | PJ |
|---|---|---|---|---|---|---|
| Model dinamik terlambat atau belum stabil | 4 | 5 | 20 | pada akhir L3, waktu hitung model belum bisa diukur | model diuji dulu di laptop; Δt 100 ms diputuskan hari itu juga; lingkup model dikurangi | Y |
| Board kilang tidak memenuhi S01 | 3 | 5 | 15 | waktu hitung > 10% Δt di PoC (Jan. 2027) | profiling dan reduksi model; Δt 100 ms (= periode scan) bila S39 diubah; Pi 3B bila lulus | Y |
| PCB terlambat | 3 | 4 | 12 | belum tiba 2 minggu sejak dipesan, misalnya karena libur Imlek | sasaran pesan 21 Jan., paling lambat 29 Jan.; rantai sinyal sementara di PCB lubang (perfboard) | B |
| I/O I2C di board kilang menghabiskan anggaran S01 | 3 | 4 | 12 | waktu baca ADS1115 + tulis DAC > 2,5 ms per Δt (separuh anggaran S01) | I/O di thread terpisah; baca ADS1115 mode continuous; DAC dibagi ke 2 bus I2C | Y |
| Masukan lanjutan pengguna datang terlambat | 3 | 3 | 9 | belum diterima sampai W1 | pembimbing akademik sebagai pengguna pengganti; keterbatasannya dicatat | B |
| Panas di dalam enclosure | 2 | 4 | 8 | kenaikan > 15 K atau board kilang throttling | ventilasi bawah–atas; mode 15 W; kipas 5 V | Y |
| Error DAC melebihi anggaran | 2 | 3 | 6 | T-S07 awal > 0,5% setelah kalibrasi | kalibrasi 11 titik; DAC cadangan; turunkan rentang | B |
| Harga modul naik | 2 | 2 | 4 | anggaran tunai > Rp1,5 juta saat pesan | op-amp, sakelar, dan konektor dibeli di Jaya Plaza; ESP32 cadangan tetap tidak dibeli | Y |

Batas produk: target TRL 4, yaitu teknologi sudah diuji di lab; offline, tidak tersambung ke kilang dan tidak memakai data kilang; model dinamik mendekati model proses dengan error yang dibatasi S37–S38; tanpa sertifikasi. Alat selalu berlabel konsep dan tidak dipakai untuk keputusan operasi kilang.
P = peluang, D = dampak, skala 1–5 menurut penilaian tim; PJ = penanggung jawab.
Sumber: [36] Bab 4, 14

## Slide 23: Perkiraan dampak
B200, Lampiran C (bukan spesifikasi)
Lampiran: A angka model; J biaya; T komposisi; AC pemeriksaan model; AE angka latar; AH arti error; AL sensor suhu
0,65 USD/jam
kerugian terburuk SOC, hanya noise ukur
281,4 USD/jam
kerugian terburuk, back-off + error ukur acak, TLNG 0,4 K (1,54% J*)
417,2 USD/jam
kerugian terburuk yang sama pada TLNG 0,6 K (2,29% J*)
Cara membaca
Ketiga angka dihitung saat kondisi kilang berubah (sebab 1). Kenaikan dari 0,65 ke 281,4 berasal dari sebab 2, yaitu error instrumen di kilang, yang diandaikan 0,4 K untuk TLNG (Lampiran AL), dan jarak aman yang dibutuhkannya. Pengaruh scan, waktu tunda, dan konverter belum termasuk, dan itulah yang akan diukur alat uji.
Bila error pengukuran TLNG 0,6 K, bukan 0,4 K (Lampiran AH), kerugian terburuk naik sekitar 136 USD/jam. Bila selisih itu bertahan selama 8.000 jam setahun, nilainya sekitar 1,09 juta USD, tanpa diskonto (Lampiran AO).
Angka ini hanya menunjukkan skala, karena hasil sebenarnya bergantung pada kilang dan prosedur operasi standarnya.
Angka berasal dari simulasi model proses (Lampiran A), bukan dari kilang. Biaya terendah nominal J* = 18.219,95 USD/jam (bahan bakar 11.663,05 + CO₂ 6.556,90). Komposisi refrigeran: dengan aliran yang tersedia di P&ID, penyesuaiannya tidak mengubah biaya pada titik nominal; penghematan 163,25 USD/jam (0,90% J*) memerlukan sumber etana, propana, dan nitrogen tambahan, dan belum dikurangi biaya pengadaannya (Lampiran T).
Sumber: simulasi model proses; asal angka harga dan waktu operasi ada di Lampiran AE

## Slide 24: Kesimpulan dan rencana berikutnya
Ringkasan
Lampiran: L dokumen; M singkatan; N 1/3 referensi; N 2/3; N 3/3; X pasangan; Y daerah; AI 2/3 perpindahan
Kesimpulan
1) Produk: alat uji HIL untuk mengukur pengaruh pengendali yang tidak sempurna pada kinerja SOC. B200 menetapkan 45 spesifikasi alat (S01–S45), 19 di antaranya wajib lulus (slide 10).
2) Dari lima arsitektur yang dibandingkan, arsitektur A3 dipilih dengan skor 4,20 (slide 13), sedangkan board kilang masih bersyarat sampai waktu hitungnya diukur pada PoC.
3) Menurut perhitungan: error saluran ukur 3,24 mV (0,11% rentang), perintah keluar 11,1 ms sejak frame dikirim (slide 17), daya maksimum 26,0 W, anggaran tunai Rp1.247.500 dari batas Rp1,5 juta.
Tanggapan pembimbing industri, 20 Des. 2026
Kutipan langsung:
“[...] menurut saya test bench ini produk yang menarik yang saya rasa sudah sejalan dengan diskusi saya di awal-awal dengan Pak Nur. [...] untuk tahap sekarang, kita construct dulu apa yang sudah direncanakan ini.”

| Kapan | Kegiatan |
|---|---|
| 20 Des. 2026 | B200 dan B300 ditandatangani |
| L2–L4 (libur) | PoC: S01, S07, S08, S05, S12, S23 |
| W1 | PoC demonstrasi end-to-end: 1 loop tertutup (TLNG) |
| W1–W7 | Implementasi, termasuk verifikasi pasangan c dan aturan pindah daerah (Lampiran X, Lampiran Y); Monev B400 (W7) |
| W7–W14 | Pengujian; Monev B500 (W14) |
| W16 | Dokumen B ditandatangani |

Sumber: [41] subbab 6.1, 7.2; [46]

## Slide 25: Daftar lampiran dan slide cadangan
Lampiran
Kembali: ← slide 24
Slide cadangan
C1 Waktu alat uji dan sistem kendali 26
C2 Saluran sinyal 27
C3 Kinerja kendali dan injeksi gangguan 28
C4 Pengoperasian dan rekaman data 29
C5 Fisik, daya, dan lingkungan 30
C6 Model kilang dan gangguan proses 31
C7 DFD level 2 board pengendali (M3) 32
C8 Dekomposisi M2, M4, M5, dan M6 33
C9 Urutan satu siklus kendali 100 ms 34
C10 Daftar sinyal dan antarmuka 35
C11 Daya, termal, ukuran, dan massa 36
C12 Keselamatan, keandalan, dan standar 37
C13 Ekonomi dan kemudahan produksi 38
C14 Rencana uji dan validasi 39
C15 Struktur rincian kerja (WBS) 40
C16 Struktur rincian kerja (WBS), lanjutan 41
Rincian produk dan proses
A Rincian angka model proses 42
B Rincian hierarki kebutuhan dan asal bobot 43
C Rincian asal konsep dan alternatif 44
D Rincian tradeoff spesifikasi 45
E Rincian alasan dan sumber spesifikasi 46
F Rincian prosedur verifikasi spesifikasi 49
G Rincian analisis mode kegagalan 52
H Rincian rantai sinyal dan enclosure 53
I Keterangan mengenai alur data kilang 55
J Rincian biaya dan aliran nilai 56
K Rincian antarmuka digital (ICD) 57
L Rincian dokumen dan lisensi 58
M Daftar singkatan 59
N Referensi 60
O Rincian tempat membeli komponen 63
P Keterangan mengenai dasar bentuk produk 64
Q Rincian fungsi tiap modul 65
AJ Kabel putus dan keluaran FAULT 101
AK INL DAC dan jadwal hitungan 104
AL Ketelitian sensor suhu LNG 106
AM Harga dan pembanding board 107
AN Separuh dan dua kali nilai TA 108
Dasar teori dan bukti pustaka
R Dua sebab menjauh dari optimum 66
S Derajat kebebasan dan komposisi 68
T Pengaturan komposisi refrigeran 69
U Besar noise dan jumlah pengukuran 71
V Pemilihan 17 pengukuran 73
W Self-optimizing control c = Hy 74
X Pasangan kendali lapisan c = Hy 76
Y Daerah batas aktif dan perpindahan 78
Z Perbandingan metode kendali 80
AA Aturan penyetelan PI 83
AB Respons suhu LNG pada simulasi 84
AC Pemeriksaan model proses 86
AD Data publik kilang Hammerfest 89
AE Asal angka latar 91
AF Instrumen ukur kompresor 92
AG Alat uji HIL pada penelitian lain 93
AH Hubungan error sinyal dan suhu LNG 97
AI Dasar pasangan dan perpindahan 98
AO Hitungan biaya, harga, dan titik impas 111
AP Hari libur 2027 dan jadwal pembelian 113
Setiap baris dapat diklik. Angka di kanan adalah nomor slide. C1–C16 merinci slide utama; A–AP adalah lampiran.

## Slide 26: Waktu alat uji dan sistem kendali
Cadangan C1, B200, Subbab 2.2 (register 1/6): A Waktu alat uji dan sistem kendali
Kembali: ← slide 7; ← slide 10; daftar lampiran

| ID | Besaran | TA | Ideal | N | Instrumen uji |
|---|---|---|---|---|---|
| S01 | Waktu hitung model sebagai persen dari Δt (model berjalan real-time 1:1) | ≤ 10% | ≤ 5% | N3 | pin uji + logic analyzer |
| S02 | Periode scan nominal loop kendali (lapisan PI) | 100 ms | 50 ms | N3 | pin uji + logic analyzer |
| S03 | Jitter periode scan (persentil 99 \|Ts − nominal\|) | ≤ 10 ms | ≤ 1 ms | N3 | logic analyzer 24 MHz [61] |
| S04 | Periode lapisan setpoint (c = Hy) dan kendali rasio | 1 s | 1 s | N1 | logic analyzer |
| S05 | Latensi sejak frame ukur valid diterima sampai perintah keluar | ≤ 100 ms | ≤ 20 ms | N3 | logic analyzer |
| S06 | Waktu sampai masuk BACKUP, sejak data mulai tidak valid | ≤ 300 ms | ≤ 250 ms | N4 | logic analyzer |

Kondisi uji umum: suhu ruang 20–30 °C, catu nominal, warm-up 15 menit, tanpa injeksi gangguan sinyal, mode AUTO. Satu baris = satu besaran = satu angka. Urutan register: perangkat keras S01–S36, model kilang S37–S45.
Sumber: dokumen B100 dan simulasi model proses; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus

## Slide 27: Saluran sinyal
Cadangan C2, B200, Subbab 2.2 (register 2/6): B Saluran sinyal
Kembali: ← slide 10; daftar lampiran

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

## Slide 28: Kinerja sistem kendali dan injeksi gangguan sinyal
Cadangan C3, B200, Subbab 2.2 (register 3/6): C dan D
Kembali: ← slide 10; daftar lampiran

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

## Slide 29: Pengoperasian dan rekaman data
Cadangan C4, B200, Subbab 2.2 (register 4/6): E Pengoperasian dan rekaman
Kembali: ← slide 10; daftar lampiran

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

## Slide 30: Fisik, daya, dan lingkungan
Cadangan C5, B200, Subbab 2.2 (register 5/6): F Fisik, daya, dan lingkungan
Kembali: ← slide 10; daftar lampiran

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

## Slide 31: Model kilang, kinerja di model, dan gangguan proses
Cadangan C6, B200, Subbab 2.2 (register 6/6): G, H, dan I
Kembali: ← slide 10; ← slide 22; daftar lampiran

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

## Slide 32: DFD level 2: board pengendali (M3)
Cadangan C7, B300, Subbab 3.1
Kembali: ← slide 14; daftar lampiran
Masukan: 31 sinyal ukur, D3, tombol mode; keluaran: ≈ 16 perintah termasuk 3 setpoint rasio, D4 log
M3.1 Terima data dan validasi
cek CRC, nomor urut, umur > 200 ms, rentang; kalibrasi
M3.2 c = Hy
H sesuai daerah operasi R1/R2, tiap 1 s
M3.3 PI + selektor
5 loop, 100 ms; anti-windup; batas kapasitas
M3.4 Pembatas dan back-off
batas mutlak; laju perubahan ≤ 1% rentang/s
y: 17 pengukuran
c: 4 nilai (R1) atau 3 (R2)
u: ≈ 16 perintah
Board kilang
Board kilang
31
sinyal
u terbatas
D3 Konfigurasi (H, cs, daerah, batas, PI, rasio, hash)
Log (kartu memori board kilang, lewat D4)
dibaca
M3.5 Pengelola mode
INIT, MANUAL, AUTO, BACKUP, FAULT
M3.7 Kendali rasio FF-1/2/3
PI rasio pada aliran make-up refrigeran, 1 s
M3.6 Log
peristiwa, mode, daerah; ringkasan 1 Hz
Pengguna
mode
mode, perintah manual
3 setpoint rasio
Sumber: [4], [5], [11]

## Slide 33: Dekomposisi M2, M4, M5, M6 dan diagram alir M2
Cadangan C8, B300, Subbab 3.2
Kembali: ← slide 14; daftar lampiran
M2 board kilang: M2.1 perhitungan model x[k+1] = f(x[k], u, d), Δt = 50 ms; M2.2 loop tekanan pc1–pc3; M2.3 skenario gangguan proses (S43–S45); M2.4 injeksi noise dan valve macet; M2.5 file, log, dashboard web di ponsel; M2.6 indeks kinerja (steady-state error, overshoot, J − J*).
M4 rantai sinyal: M4.1 konversi D/A 12 bit; M4.2 buffer op-amp; M4.3 filter RC, H(s) = 1/(1 + sRC), R = 1 kΩ, C = 10 µF, fc = 15,9 Hz; M4.4 konversi A/D 16 bit, 250 SPS, 4 kanal bergiliran; M4.5 kalibrasi 11 titik.
M5 panel gangguan: M5.1 sakelar pemutus AI1–AI4; M5.2 sakelar putar bias 5 posisi (pembagi tegangan resistor tetap); M5.3 noise; M5.4 valve macet; posisi sakelar tampil di layar dan tercatat di log.
M6 daya: M6.1 masukan 19 V dan 5 V (konektor beda jenis); M6.2 distribusi 3,3 V; M6.3 sakelar utama, polyfuse 5 V, LED daya.
M4 dan M6 tidak punya mode atau logika keadaan, sehingga perilakunya cukup dinyatakan lewat S07–S13 dan S30–S34 tanpa state diagram.
Mulai
Muat model + D3; cek hash
Tunggu tick 50 ms
Baca AO1–2 dan D2
Hitung model, injeksi M5
Tulis AI1–4; tiap 100 ms kirim D1
Log; tombol berhenti?
tidak
Selesai
ya
Perhitungan melewati tenggat 50 ms → kejadian dicatat; 3 kali berturut-turut → FAULT
Sumber: [47], [48], [35]

## Slide 34: Urutan kejadian dalam satu siklus kendali 100 ms
Cadangan C9, B300, Subbab 3.2 (lanjutan)
Kembali: ← slide 15; ← slide 17; daftar lampiran
M2 Board kilang
model dihitung tiap 50 ms
M4 Rantai sinyal
DAC → kabel → RC → ADC
Link UART
frame D1 dan D2
M3 Board pengendali
dipicu frame D1, tiap 100 ms
M5 Panel gangguan
kapan saja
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
hitung ≤ 5 ms (S01); hitungan berikutnya di t = 50 ms
konstanta waktu filter RC τ = 10 ms; ADC 250 SPS, 4 kanal bergiliran
D1 2,6 ms
CRC, umur 0,5
c = Hy, PI 5,0
D2 1,5
DAC 0,5
jitter 1,0
sakelar putus/bias: efek di sampel ADC berikutnya
Sejak frame D1 dikirim sampai perintah keluar: 11,1 ms (anggaran S05 ≤ 100 ms). Setelah itu, M3 menunggu frame D1 berikutnya, sedangkan M2 tetap menghitung tiap 50 ms.
Umur frame diperiksa tiap 10 ms (batas 200 ms): bila dua frame hilang → BACKUP dalam ≤ 220 ms (S06 ≤ 300 ms); 10 s di BACKUP → FAULT (slide 15).
Sumber: [47], [48], [35] Bab 6; anggaran S05 di slide 17

## Slide 35: Daftar sinyal dan antarmuka
Cadangan C10, B300, Lampiran C
Kembali: ← slide 14; ← slide 16; daftar lampiran

| Kode | Sinyal | Arah | Rentang | Laju |
|---|---|---|---|---|
| AI1 | Suhu LNG keluar penukar subcooling, TLNG | kilang → kendali | −165 … −145 °C → 0–3,0 V | 10 Hz |
| AI2 | Superheat suction SR | kilang → kendali | 0 … 30 K → 0–3,0 V | 10 Hz |
| AI3 | Tekanan discharge PR | kilang → kendali | 15 … 30 bar → 0–3,0 V | 10 Hz |
| AI4 | Daya motor LR | kilang → kendali | 0 … 40 MW → 0–3,0 V | 10 Hz |
| AO1 | Perintah daya kompresor SR (MV loop TLNG) | kendali → kilang | 0 … 100% → 0–3,0 V | 10 Hz |
| AO2 | Perintah bukaan valve rasio FF-1 | kendali → kilang | 0 … 100% → 0–3,0 V | 1 Hz |
| D1 | 27 pengukuran, termasuk ke-17 masukan H | kilang → kendali | float32, ≤ 120 B per frame | 10 Hz |
| D2 | 14 perintah lain: 11 perintah kendali, FF-2, FF-3, dan 1 cadangan | kendali → kilang | float32, ≤ 68 B per frame | 10 Hz |
| D3 | Konfigurasi (H, cs, daerah, batas, PI, rasio, hash) | kilang → kendali | ≤ 4 kB, sekali muat | sesuai perlu |
| D4 | Log pengendali (mode, daerah, peristiwa) | kendali → kilang | 64 B per frame | 1 Hz |
| F1 | Sakelar gangguan (kabel putus ×4, noise, valve macet, UART putus) | panel → kedua board | biner 3,3 V | saat uji |
| F2 | Sakelar putar bias 5 posisi + pemilih saluran | panel → AI1–AI4 | −5, −2,5, 0, +2,5, +5% rentang (±150 mV) | saat uji |

Antarmuka lain
Frame: 0xAA 0x55 | nomor urut (1 B) | jenis (1 B) | panjang (1 B) | data float32 little-endian | CRC-16/CCITT (2 B)
8N1, 460,8 kbaud; D1 120 B = 2,6 ms, D2 68 B = 1,5 ms; beban tiap arah ≈ 3% (hasil hitung)
batas umur frame 200 ms; nomor urut berulang = frame ditolak; nomor melompat = frame hilang dan dicatat; kabel twisted pair 1 m, TX/RX masing-masing berpasangan dengan GND; full duplex, tanpa transceiver
M6 → M2: 19 V ≤ 25 W (konektor barrel); M6 → M3: 5 V ≤ 1,3 W (USB); konektornya tidak bisa tertukar
Tombol → M2/M3: biner, debounce 20 ms (nilai rancangan); layar OLED I2C, ≤ 1 s (S24)
Analog: 6 sinyal + 6 jalur return di satu konektor; UART di konektor terpisah
M2 → akses jarak jauh: Wi-Fi, dashboard web read-only, dengan password, tren 1 Hz, unduh log
Pin: Jetson header 40 pin (I2C 3/5, UART 8/10); ESP32 GPIO21/22, 17/16 (pinmux dipastikan di B400)
Empat sinyal analog dipilih karena kerugiannya paling besar bila bacaan meleset 1% rentang (shadow price dari simulasi × 1% rentang): TLNG ≈ 48 USD/jam (242,1 per K × 0,2 K), tekanan discharge PR ≈ 33 (218,3 per bar × 0,15 bar), superheat SR ≈ 8 (27,9 per K × 0,3 K); daya motor LR karena batasnya aktif. Sinyal lain lewat UART.
Sumber: [56], [57], [35]; simulasi model proses; Lampiran K

## Slide 36: Daya, termal, ukuran, massa, dan enclosure
Cadangan C11, B300, Lampiran B
Kembali: ← slide 4; ← slide 17; daftar lampiran

| Bagian | Rail | Tipikal | Maks. |
|---|---|---|---|
| Jetson Orin Nano Super Dev Kit (board kilang), mode 25 W | 19 V | 10,00 W | 25,00 W |
| ESP32-DevKitC, Wi-Fi mati, 240 MHz | 5 V | 0,30 W | 0,50 W |
| ADC 4 kanal ×2 | 3,3 V | < 0,01 W | < 0,01 W |
| DAC MCP4725 ×6 | 3,3 V | < 0,01 W | < 0,01 W |
| OLED 0,96" ×2 | 3,3 V | 0,10 W | 0,20 W |
| Buffer op-amp dan panel gangguan | 3,3 V | 0,05 W | 0,10 W |
| LED ×7 (termasuk LED daya) | 3,3 V | 0,12 W | 0,23 W |
| Total di masukan DC (S30 TA ≤ 30 W) |  | 10,6 W | 26,0 W |

Ukuran 250 × 190 × 90 mm termasuk kaki (S31 TA ≤ 350 × 250 × 120); massa ≈ 1,11 kg (S32 ≤ 2,5 kg), sehingga dapat dibawa satu orang.
Catu daya: adaptor 19 V 45 W bawaan board kilang (beban 56%) + adaptor 5 V 2 A (beban ≈ 10%). Daya diukur sebagai jumlah V × I di kedua masukan DC.
Enclosure ABS 3 mm (sinyal Wi-Fi tetap tembus), IP20 [39], kelas proteksi III [38].
Termal (beban panas = daya listrik)

| Besaran | Nilai |
|---|---|
| Luas permukaan enclosure | 0,165 m² |
| Kerapatan daya maks. | 157 W/m² |
| Enclosure tertutup: suhu udara dalam naik | ≈ +29 K → gagal S36 |
| Aliran udara untuk ΔT 10 K, Bandung | ≥ 8,6 m³/jam |
| Ventilasi | masuk bawah, keluar atas, ≈ 35 cm² tiap sisi (lubang Ø 5 mm) |

Tata letak: board kilang di sisi udara keluar (atas); PCB ADC/DAC di sisi udara masuk, ≥ 20 mm dari heatsink board kilang; ruang kosong ≥ 15 mm di atas kipas; kabel di luar jalur udara; kaki ≥ 10 mm.
Suhu board kilang direkam tiap 1 s; bila melewati batas atau CPU mengalami throttling → FAULT (slide 15). Perhitungan dan gambar enclosure di Lampiran H.
Sumber: [47], [48], [56], [57], [58], [35] Bab 5, [39]

## Slide 37: Keselamatan, keandalan, dan standar
Cadangan C12, rincian tim
Kembali: ← slide 4; ← slide 22; daftar lampiran
Keselamatan
Di dalam enclosure hanya ada 19 V, 5 V, dan 3,3 V DC; adaptor bersertifikat di luar
Konektor 19 V dan 5 V beda jenis; polyfuse 5 V; sakelar dan LED daya
Kipas di dalam enclosure, tidak terjangkau jari; label “matikan daya sebelum membuka”
Dirakit di meja antistatis; test point tersembunyi di dalam (recessed)
Sengaja tanpa isolasi galvanik antarboard: satu catu ELV, star ground (grounding satu titik)
Keandalan
Alat dinyatakan gagal bila nilainya keluar dari spesifikasi atau bila terjadi reset atau FAULT yang tidak direncanakan
Titik lemah: kipas board kilang, kartu memori, konektor analog, adaptor
Burn-in test 24 jam sebelum verifikasi; S29 ≥ 8 jam hanya demonstrasi, bukan bukti statistik
DFMEA 8 mode kegagalan; mode dengan S ≥ 8 tetap ditindaklanjuti meski RPN-nya rendah
Diagram blok keandalan (seri) M2–M3–M4–M6, tanpa redundansi; ESP32 cadangan hanya suku cadang servis
Derating ≤ 50% rating tegangan dan daya; kipas dan kartu memori diperiksa tiap 100 jam operasi (jadwal rancangan)
Standar dan hukum
IEC 61140 (ELV, kelas III) dan IEC 60529 (IP20): dipakai sebagai acuan, tidak disertifikasi
UART TTL 3,3 V (tanpa standar lapisan fisik; kabel ≤ 1 m), I2C (NXP UM10204), IEEE 802.11
Data kilang dari literatur publik dan model tim; topologi dari P&ID yang digambar ulang dengan izin pembimbing industri, tanpa data operasi
Hasil alat uji tidak bersertifikat dan bukan dasar untuk keputusan operasi
Etika pelaporan: nilai rancangan, hasil hitungan, dan hasil ukur ditulis terpisah
Sumber: [38], [35], [36] Bab 14, [39]; DFMEA di Lampiran G

## Slide 38: Ekonomi dan kemudahan produksi
Cadangan C13, rincian tim
Kembali: ← slide 18; daftar lampiran
Biaya
NRE (biaya sekali): 720 jam-orang × Rp50.000 (tarif yang ditetapkan di B100) = Rp36.000.000; anggaran tunai Rp1.247.500
Biaya produksi per unit (replikasi): seluruh komponen dan board Rp12.899.000 (slide 18) + perakitan 4 jam × Rp50.000 = Rp13.099.000
Biaya tidak langsung: ruang lab, listrik, dan alat ukur ditanggung lab Prodi (Rp0 tunai)
Harga jual, BEP, dan NPV alat ini tidak dihitung, karena hanya dibuat satu unit untuk riset; titik impas penerapan di kilang (dokumen B100) ada di Lampiran AO
Biaya pemakaian 2 tahun: listrik 30 W × 8 jam × 100 hari = 24 kWh ≈ Rp35.000; ganti kartu memori dan kipas ≈ Rp150.000 (perkiraan)
Tidak ada biaya instalasi lapangan: cukup diletakkan di meja lab (S28)
Model pemakaian
Satu unit per laboratorium riset kendali; rancangan terbuka (BOM + file)
B2B bila dikembangkan: alat atau layanan uji struktur kendali
Alternatif setara: rig HIL komersial atau PLC + simulator FAT, di luar batas anggaran tunai
Kemudahan produksi
Modul siap pakai dipasang di soket header; ganti modul tanpa solder ulang
2 PCB dua lapis, ground plane di lapisan bawah; aturan tata letak EMC (Lampiran H)
Urutan perakitan: dudukan → board → kabel → panel → catu daya → kalibrasi
Akhir masa pakai: modul dilepas dan dipakai ulang; PCB masuk limbah elektronik kampus
Bisa dipakai ulang: 74% nilai komponen (anggaran tunai) berupa modul dan bagian mekanik yang bisa dilepas tanpa solder
Untuk satu unit: PCB dibuat pabrik dengan DRC pemasok; FR-4 1,6 mm, tembaga 1 oz, solder bebas timbal; template bor panel depan dengan datum X–Y
Strain relief kabel; konektor dan tombol diuji 100 siklus (jumlah rancangan)
Sumber: [60], [61], [36] Bab 13, 16; dokumen B100; Lampiran J

## Slide 39: Rencana uji dan validasi
Cadangan C14, B500 (rencana)
Kembali: ← slide 11; ← slide 19; daftar lampiran
Uji unit
M2–M6 terpisah, pakai stub (pengganti modul)
Uji integrasi
AI, AO, D1–D4; burn-in test 24 jam
Uji sistem
T-S01…T-S45
Uji ketahanan
S29, 8 jam
Eksperimen inti: pengaruh gangguan sinyal pada kinerja kendali
Faktor: jenis gangguan (4, S19) × besar bias (0, ±2,5, ±5% rentang) × skenario proses (3 rentang dari S43–S45)
Respons utama: steady-state error, overshoot, settling time, pelanggaran batas. Respons tambahan: J − J* (untuk pembahasan)
Pembanding: uji tanpa injeksi gangguan pada perangkat yang sama; selisih dianggap berarti bila > 2× keterulangan (S26)
Tiap kombinasi diuji 3 kali dengan urutan acak; seed noise dicatat. Dilaporkan: rerata, simpangan baku, min–maks, n, dan selang kepercayaan 95% (t, n − 1 = 2); n dinaikkan ke 5 bila waktu cukup
Uji unit dengan stub: M3 diberi frame D1 dari generator di PC; M4 diberi catu presisi sebagai pengganti M2
Urutan QA: periksa modul yang datang → uji kontinuitas sebelum diberi daya → self-test saat dinyalakan → kalibrasi tiap sesi → uji penerimaan S01–S45
Validasi oleh pengguna dan penanganan kegagalan

| Tingkat | Kegiatan | Status |
|---|---|---|
| Masalah | pembimbing industri menilai masalah dan kebutuhan | dijawab 20 Des. 2026 |
| Ahli | meninjau kolom TA dan Ideal | direncanakan |
| Prototipe | menguji satu struktur kendali pada 3 skenario, menilai log | B500 |
| Lapangan | tidak dilakukan: alat tidak tersambung ke kilang | di luar batas TA |

Uji yang gagal dicatat di daftar temuan uji → analisis akar masalah (metode 5 Whys) → perbaikan → uji regresi pada kelompok uji terkait.
Format kasus uji: ID, tujuan, prosedur, lulus/gagal, penguji, tanggal (contoh di Lampiran F).
Sumber: [41], [45], [36] Bab 8, 15; [37] Bab 10

## Slide 40: Struktur rincian kerja (WBS)
Cadangan C15, B300, Subbab 4: WBS (1/2)
Kembali: ← slide 21; daftar lampiran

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
Sumber: [41] subbab 4.2, 7.2; W1 EL4091 dihitung mulai 18 Jan. 2027

## Slide 41: Struktur rincian kerja (WBS)
Cadangan C16, B300, Subbab 4: WBS (2/2)
Kembali: ← slide 21; daftar lampiran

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
Sumber: [41] subbab 4.2, 7.2; W1 EL4091 dihitung mulai 18 Jan. 2027

## Slide 42: Rincian angka model proses
Lampiran A
Kembali: ← slide 2; ← slide 4; ← slide 7; ← slide 23; daftar lampiran

| Besaran | Nilai | Cara memperoleh |
|---|---|---|
| Biaya minimum J* pada kondisi nominal (produksi tetap) | 18.219,95 USD/jam; daya poros 139,52 MW | optimasi steady state |
| Batasan aktif / derajat kebebasan tersisa | 12 / 4 | suhu LNG, 4 superheat, 3 batas daya dan tekanan, 4 batas luas penukar panas |
| Kasus gangguan yang punya optimum acuan (domain valid) | 23 dari 33, sedangkan 10 kasus lain tidak disertakan karena tidak punya acuan pada perhitungan ini | optimasi ulang tiap kasus gangguan |
| Daerah operasi | R1: 20 kasus (4 CV SOC); R2: 3 kasus (3 CV SOC) | perbandingan batas aktif antar-kasus |
| Pengukuran untuk c = Hy | 17 | jumlah kolom matriks H |
| Rugi SOC, hanya noise ukur (23 kasus) | rerata 0,20; maks. 0,65 USD/jam | evaluasi model nonlinier, 23 kasus |
| Rugi back-off saja (error instrumen, TLNG 0,4 K) | maks. 147,9 USD/jam (0,81%) | evaluasi model nonlinier, 23 kasus |
| Rugi back-off + error ukur acak (TLNG 0,4 K) | maks. 281,4 USD/jam (1,54%) | evaluasi model nonlinier, 23 kasus |
| Konstanta waktu dan waktu tunda loop | τ 0,92–133,9 s; θ 0,28–3,97 s (8 loop: 5 suhu, 3 tekanan) | identifikasi dari uji step di simulasi |
| Kapasitas pada air laut 9 °C | ≈ 107,8%; motor PR mencapai batas mulai 104,0% | optimasi dengan laju gas dinaikkan bertahap |

Error ukur ditetapkan sebesar batas akurasi tiap instrumen dengan tanda + atau −. Tiap kasus memakai satu pola tanda, dan 281,4 adalah kerugian terbesar dari 23 kasus. Perhitungan ini bukan simulasi Monte Carlo, sehingga tidak memberi selang kepercayaan.
Sumber: simulasi model proses kilang; pemeriksaan modelnya ada di Lampiran AC

## Slide 43: Rincian hierarki kebutuhan dan asal bobot
Lampiran B
Kembali: ← slide 3; ← slide 5; ← slide 6; ← slide 9; ← slide 13; daftar lampiran

|  | C1 | C2 | C3 | C4 | C5 | Bobot |
|---|---|---|---|---|---|---|
| C1 | 1 | 2 | 3 | 3 | 3 | 0,394 |
| C2 | 1/2 | 1 | 2 | 2 | 2 | 0,234 |
| C3 | 1/3 | 1/2 | 1 | 1 | 1 | 0,124 |
| C4 | 1/3 | 1/2 | 1 | 1 | 1 | 0,124 |
| C5 | 1/3 | 1/2 | 1 | 1 | 1 | 0,124 |

Matriks perbandingan berpasangan B100 (Tabel A6): λmaks 5,010, CI 0,0025, CR 0,002. C1 → N1, C2 → N3, C3 → N4, C4 → N2, C5 → N5.
Puncak hierarki: alat uji sistem kendali pada perangkat keras sungguhan
N1 kinerja: steady-state error, overshoot, settling time; N2 batas: nol pelanggaran, injeksi gangguan; N3 waktu: siklus scan, latensi
N4 penggunaan: status jelas, mode, BACKUP, tanpa laptop, portabel; N5 bukti: konfigurasi terekam, uji dapat diulang

| Kriteria | Baris spesifikasi | Σ bobot N | Bobot |
|---|---|---|---|
| K1 Efek sinyal fisik dapat diukur | 10 baris | 1,840 | 0,198 |
| K2 Ketepatan waktu | 7 baris | 1,468 | 0,158 |
| K3 Akurasi model dan skenario | 8 baris | 2,562 | 0,276 |
| K4 Pengoperasian mandiri dan rekaman | 7 baris | 0,868 | 0,094 |
| K5 Fisik, daya, keselamatan | 7 baris | 1,248 | 0,135 |
| K6 Kinerja kendali di perangkat keras | 6 baris | 1,284 | 0,139 |

Bobot kriteria dihitung dengan menjumlahkan bobot kebutuhan (AHP B100) dari baris spesifikasi yang dicakup kriteria itu, lalu dinormalkan (House of Quality ringkas, hubungan 1/0).
Baris batasan B100 memakai rerata bobot kebutuhan.
Bila bobot hanya dihitung dari jumlah baris, A3 tetap teratas (4,22).
Bobot pemilihan board (slide 16) dihitung dengan cara yang sama dari baris S yang dicakup tiap kriteria B.
Sumber: dokumen B100 Tabel A6; [36] Bab 3; [44]

## Slide 44: Rincian asal konsep dan perbandingan alternatif
Lampiran C
Kembali: ← slide 5; ← slide 6; ← slide 13; ← slide 16; daftar lampiran

| Fungsi | Pilihan (* = A3) |
|---|---|
| Tempat model kilang | PC; embedded board Linux*; mikrokontroler; FPGA |
| Tempat pengendali | sama dengan model; mikrokontroler terpisah*; PLC; PC |
| Link ukur dan perintah | perangkat lunak; digital saja; analog + digital*; 4–20 mA |
| Injeksi gangguan | perangkat lunak; panel fisik + perangkat lunak*; generator sinyal luar |
| Antarmuka pengguna | laptop; layar + tombol di enclosure*; dashboard web di ponsel* |
| Catu daya | satu adaptor + regulator; dua adaptor bersertifikat*; baterai; catu lab |

| Ide yang dicatat | Alasan gugur |
|---|---|
| FPGA sebagai board kilang | menulis model di HDL > 32 minggu; tim tidak punya board FPGA |
| PC + kartu DAQ | gagal G1 dan G3; harga kartu DAQ melebihi anggaran tunai |
| MATLAB/Simulink Real-Time + PC target | gagal G1, G3; lisensi |
| Model di cloud server | bergantung jaringan; latensi tidak terjamin (S05) |
| Sinyal 4–20 mA | transmitter dan receiver arus menambah biaya dan kalibrasi; dicadangkan untuk kolom Ideal |

| Alt. | Asal (SCAMPER) | Kekuatan | Kelemahan |
|---|---|---|---|
| A1 | Eliminate: perangkat keras dihapus | murah, cepat diubah | tanpa perangkat keras: efek ADC, kabel, dan jitter tidak ada |
| A2 | Combine: kilang dan pengendali digabung | paling ringkas dan hemat daya | tanpa rantai sinyal; kilang dan pengendali berebut prosesor |
| A3 | acuan | error konversi analog fisik dapat diukur dan diganggu | kabel dan kalibrasi lebih banyak |
| A4 | Substitute: pengendali diganti PLC | realisme industri, I/O analog bersertifikat | gagal G2 (anggaran); c = Hy dan logika daerah lebih sulit di PLC |
| A5 | Eliminate: link analog dihapus | sederhana, tanpa kalibrasi analog | tanpa error konversi analog, hanya gangguan tingkat frame |

Alternatif disusun dari matriks morfologi, lalu dikembangkan dengan SCAMPER dari A3 sebagai titik awal.
Pencarian paten (Google Patents, 18 Des. 2026: “hardware-in-the-loop test bench controller fault injection”): ditemukan US 10.331.804 “Apparatus and method for testing an automatic control device”, yang topiknya paling dekat. Prinsip HIL sudah umum (FAT, OTS), jadi alat ini tidak diklaim sebagai hal baru.
Sumber: [44], [36] Bab 6–7

## Slide 45: Rincian tradeoff spesifikasi
Lampiran D
Kembali: ← slide 9; ← slide 13; daftar lampiran

| Pasangan | Arah | Akibat | Keputusan |
|---|---|---|---|
| S39 Δt ↓ ↔ S30 daya ↑ | − | Δt lebih kecil menambah beban CPU | Δt 50 ms; mode daya dipilih saat PoC |
| S01 cadangan waktu ↑ ↔ S37 akurasi model ↑ | − | model lebih rinci, hitungan lebih lambat | model dengan Δt tetap; S37 TA 5% |
| S07 error ↓ ↔ S05 latensi ↓ | − | merata-ratakan lebih banyak sampel menambah tunda | 6 sampel, filter 10 ms; latensi S05 11 ms, tunda jalur ukur ≈ 0,13 s |
| Filter fc ↓ ↔ noise ↓ ↔ tunda ↑ | − | fc kecil meredam noise tetapi menambah tunda | fc 15,9 Hz, τ 10 ms |
| S21 rentang bias ↑ ↔ S20 akurasi bias ↓ | − | rentang lebar butuh sakelar dengan resolusi lebih halus | 5 posisi, ±5% |
| S02 siklus scan ↓ ↔ S05 latensi ↓ | + | siklus scan lebih cepat juga menurunkan latensi | 100 ms, dipicu frame |
| S30 daya ↑ ↔ S36 kenaikan suhu ↑ | − | daya lebih besar menambah panas | ventilasi bawah–atas |
| S09 saluran analog ↑ ↔ anggaran ↑ | − | tiap saluran menambah DAC/ADC | 4 ukur + 2 perintah |

Sumber: [36] Bab 3; [37] Bab 4

## Slide 46: Rincian alasan dan sumber spesifikasi
Lampiran E (1/3)
Kembali: ← slide 10; ← slide 20; daftar lampiran

| ID | TA | Alasan | Sumber |
|---|---|---|---|
| S01 | ≤ 10% | Pada Δt 50 ms, persentil 99 waktu hitung ≤ 5 ms dan sisanya untuk I/O, log, dan Wi-Fi, sedangkan periode hitungnya diatur di S39 | keputusan perancangan: sepersepuluh Δt |
| S02 | 100 ms | Tambahan tunda Ts/2 tetap kecil dibanding θ terkecil; 100 ms mudah dicapai mikrokontroler kelas prototipe | θ terkecil 0,28 s (simulasi model proses); Ts/2 = 0,05 s menambah 18% θ [6] |
| S03 | ≤ 10 ms | 10% periode scan, setara 3,6% dari θ terkecil 280 ms; dinyatakan sebagai persentil 99 | keputusan perancangan: 10% periode scan |
| S04 | 1 s | Sepersepuluh dari τc lapisan atas (≥ 10 s); tidak perlu lebih cepat | τc ≥ 10 s, Ts = τc/10 (perhitungan) |
| S05 | ≤ 100 ms | Satu periode PI sejak frame valid diterima, sehingga perintah selesai sebelum frame berikutnya. Anggaran desain 11,1 ms, dihitung sejak D1 mulai dikirim (slide 17) | dokumen B100, SP3 |
| S06 | ≤ 300 ms | Tiga periode PI. Frame hilang: ≤ 220 ms. Kabel analog putus belum memenuhi batas ini pada nilai awal pull-up dan C; usulan B400 ≈ 238 ms (Lampiran AJ) | dokumen B100, SP5 |
| S07 | ≤ 1% rentang | 1% rentang = 30 mV, setara 0,2 K pada AI1. Perkiraan error 0,11%, dan 0,48% bila INL DAC tidak berkurang oleh kalibrasi (Lampiran AK) | Ideal: setingkat akurasi acuan transmitter tekanan industri, 0,04% [59]; TA: nilai rancangan |
| S08 | ≤ 0,05% rentang | 0,05% ≈ 11 bit pada rentang 3,0 V; dibatasi kode DAC, bukan ADC 16 bit | DAC 0,81 mV/kode [48], ADC 0,125 mV/kode [47] |
| S09 | ≥ 4 | Empat sinyal dengan kerugian terbesar per 1% error rentang (shadow price × 1% rentang; slide 35); sisanya lewat link digital | Ideal: semua 14 sinyal batas |
| S10 | ≥ 2 | Satu loop suhu utama dan satu valve rasio sudah cukup menunjukkan efek konversi perintah | Ideal: semua ≈ 16 perintah |
| S11 | 31 | Jumlah ditetapkan oleh struktur kendali yang diuji, bukan pilihan alat | 17 pengukuran SOC + 14 sinyal batas |
| S12 | ≤ 0,1% | ≤ 36 dari 36.000 frame per jam tiap arah; dua frame hilang berurutan memicu BACKUP | keputusan perancangan: ≤ 1 frame per 100 s |
| S13 | ≤ 1% rentang | Rantainya sama dengan S07, arahnya terbalik | sama dengan S07 |
| S14 | ≤ 15% | 15% dari step 5% rentang = 0,75% rentang, atau 0,15 K pada suhu LNG. Tidak diturunkan dari S38; hubungan keduanya dihitung di Lampiran AN | keputusan perancangan; diuji pada 5 loop |
| S15 | ≤ 120% | Perangkat keras boleh memperlambat loop paling banyak 20%, setara toleransi S38 | mengikuti toleransi S38 |

Sumber: lihat kolom Sumber; “keputusan perancangan” = nilai yang ditetapkan tim dengan alasan di kolom Alasan

## Slide 47: Rincian alasan dan sumber spesifikasi
Lampiran E (2/3)
Kembali: ← slide 10; ← slide 20; daftar lampiran

| ID | TA | Alasan | Sumber |
|---|---|---|---|
| S16 | ≤ 3 s | 3 siklus lapisan setpoint (S04): 2 s konfirmasi, sisanya untuk eksekusi | tiga siklus S04; daerah R1/R2 dari simulasi model proses |
| S17 | ≤ 1 | Paling banyak satu perpindahan keliru per jam pada titik dekat batas daerah dengan noise nominal; setiap kejadian ditelusuri di log | keputusan perancangan |
| S18 | ≤ 1% rentang | PI mengikuti keluaran yang sedang dipakai (tracking); sisanya hanya kuantisasi dan satu siklus scan | dokumen B100, SP5; batas mengikuti S07 |
| S19 | ≥ 4 | Empat jenis kesalahan perangkat yang paling sering disebut di dokumen B100 Tabel 8 | dokumen B100 Tabel 8; Ideal menambah nilai beku dan tunda |
| S20 | ±1% rentang | Bias diukur di saluran yang sama, jadi ketelitiannya sama dengan S07 | sama dengan S07 |
| S21 | ±5% rentang | ±5% = error sensor terbesar di B100; setara ±150 mV pada 0–3,0 V | TA: dokumen B100 ±5%; Ideal: sasaran pengembangan |
| S22 | ≤ 5 menit | Dari memuat file sampai uji pertama berjalan. Mengirim file 4 kB hanya 0,09 s; sisanya memilih, memeriksa hash, dan mengganti mode | keputusan perancangan |
| S23 | ≤ 120 s | Dari daya menyala sampai kedua layar menampilkan INIT selesai: boot Linux, I/O, konfigurasi, dan kalibrasi | keputusan perancangan; diukur di PoC |
| S24 | ≤ 1 s | Nilai B100 | dokumen B100, SP4 |
| S25 | 5 dari 5 | Uji dapat diulang dari rekaman saja | dokumen B100, SP6 |
| S26 | ≤ 1% rentang | = S07: selisih antarpercobaan tidak boleh melebihi error saluran | dokumen B100, SP6; batas mengikuti S07 |
| S27 | ≤ 1% | Hitungan indeks dibandingkan dengan hitung ulang dari log. Untuk kerugian kecil, selisih biaya dua uji dihitung langsung (Lampiran AN) | keputusan perancangan |
| S28 | ≤ 15 menit | Dari enclosure tertutup sampai AUTO, oleh 3 orang luar tim dengan kartu petunjuk | keputusan perancangan |
| S29 | ≥ 8 jam | Satu sesi kerja lab penuh. Uji ini memeriksa kelengkapan log dan kestabilan, bukan umur alat (Lampiran AN) | keputusan perancangan: satu hari kerja lab |
| S30 | ≤ 30 W | Jumlah kedua masukan DC. Perkiraan 26,0 W: board kilang mode 25 W dan sisi pengendali | keputusan perancangan; mode daya [57], [55] |

Sumber: lihat kolom Sumber; “keputusan perancangan” = nilai yang ditetapkan tim dengan alasan di kolom Alasan

## Slide 48: Rincian alasan dan sumber spesifikasi
Lampiran E (3/3)
Kembali: ← slide 10; ← slide 20; daftar lampiran

| ID | TA | Alasan | Sumber |
|---|---|---|---|
| S31 | ≤ 35 × 25 × 12 cm | Muat di satu meja kerja; rancangan 250 × 190 × 90 mm termasuk kaki | keputusan perancangan: muat di satu meja lab |
| S32 | ≤ 2,5 kg | Dapat dibawa satu orang; perkiraan massa 1,11 kg tanpa adaptor | keputusan perancangan: dibawa satu orang |
| S33 | ≤ 2 | Adaptor bersertifikat tetap di luar enclosure | dokumen B100, batasan tegangan rendah |
| S34 | ≤ 20 V DC | Jauh di bawah batas ELV; adaptor 19 V ±5% = 19,95 V | ELV ≤ 120 V DC [38]; dokumen B100 |
| S35 | 20–30 °C | Ruang lab ber-AC di Bandung; Ideal untuk ruang tanpa AC | kondisi ruang uji |
| S36 | ≤ 15 K | Enclosure tertutup rapat diperkirakan +29 K; dengan ventilasi bawah–atas saja ≈ 18 K; ≤ 10 K perlu kipas board kilang ikut membuang udara keluar | perhitungan termal [35] |
| S37 | ≤ 5% rentang | Selisih steady state terbesar tiap CV dan MV terhadap model proses pada 10 titik gangguan. Bila hasilnya dekat batas proses, diperiksa juga apakah selisih itu mengubah status batas | keputusan perancangan |
| S38 | ±20% | ±20% adalah akurasi yang lazim untuk identifikasi orde-1 + tunda dari uji step; SIMC tetap stabil pada error model itu [6] | τ 0,92–133,9 s dan θ 0,28–3,97 s dari simulasi model proses |
| S39 | ≤ 50 ms | Δt ≤ separuh periode scan 100 ms (S02) dan ≤ θ terkecil/5 (0,28 s → 56 ms); pengendali tidak merasakan diskretisasi model. Ideal 10 ms: 10 hitungan per siklus scan | turunan dari S02 dan θ terkecil 0,28 s |
| S40 | ≤ 1% rentang | Error ukur langsung menjadi steady-state error; batasnya sama dengan S07 | = S07 [4] |
| S41 | 0 | Syarat gugur B100. Saat ada injeksi, pelanggaran batas adalah hasil ukur, bukan kegagalan alat | dokumen B100, SP2 (syarat gugur) |
| S42 | ≥ 95% | Pengendali menurunkan laju gas sampai semua batas terpenuhi; batas 95% memberi ruang selisih ≤ 5% akibat back-off | kapasitas ≈ 107,8% pada 9 °C dari simulasi model proses; 110% dari dokumen B100 |
| S43 | 6–9 °C | Rentang yang punya optimum acuan di model proses | skenario uji; batas bawah dari simulasi model proses |
| S44 | 100–103% | Bagian himpunan gangguan yang punya optimum acuan; uji overload 110% ada di S42 | himpunan gangguan ±3%, sisi −3% punya acuan hanya pada air laut +3 K; Ideal dari dokumen B100 |
| S45 | ±0,002 | Rentang himpunan gangguan simulasi | himpunan gangguan simulasi |

Sumber: lihat kolom Sumber; “keputusan perancangan” = nilai yang ditetapkan tim dengan alasan di kolom Alasan

## Slide 49: Rincian prosedur verifikasi spesifikasi
Lampiran F (1/3)
Kembali: ← slide 11; ← slide 20; daftar lampiran

| ID | Prosedur | Alat | Lulus bila | Jumlah percobaan |
|---|---|---|---|---|
| S01 | jalankan 1 jam waktu kilang pada beban penuh (log, Wi-Fi, injeksi aktif); ukur waktu hitung tiap Δt | pin uji + logic analyzer | persentil 99 di bawah batas | 1 |
| S02 | ukur selang antar-scan selama 1 jam | pin uji + logic analyzer | rerata dalam ±1% nominal | 1 |
| S03 | data S02 | logic analyzer 24 MHz [61] | persentil 99 di bawah batas | 1 |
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

Sumber: [45]; kondisi umum: suhu ruang 20–30 °C, catu nominal, warm-up 15 menit, tanpa injeksi gangguan sinyal, mode AUTO

## Slide 50: Rincian prosedur verifikasi spesifikasi
Lampiran F (2/3)
Kembali: ← slide 11; ← slide 20; daftar lampiran

| ID | Prosedur | Alat | Lulus bila | Jumlah percobaan |
|---|---|---|---|---|
| S16 | skenario yang melintasi batas daerah R1–R2, 10 kali; waktu dihitung dari sampel pertama yang memenuhi syarat | log mode dan daerah | 10 dari 10 di bawah batas | 10 |
| S17 | 8 jam pada titik dekat batas daerah, noise ukur nominal; dihitung per jendela 60 menit | log daerah 10 Hz + skrip | di bawah batas | 8 jam |
| S18 | 30 kali pindah mode tiap arah | log perintah 10 Hz + skrip | semua di bawah batas | 30 tiap arah |
| S19 | suntikkan tiap jenis satu kali dan periksa jejaknya di log | log peristiwa + daftar periksa | semua jenis tercatat | 4 |
| S20 | 5 nilai bias; bandingkan nilai yang disetel dengan selisih bacaan | multimeter + log | semua di dalam batas | 5 |
| S21 | setel ke kedua ujung, ukur | multimeter | kedua ujung tercapai tanpa saturasi | 2 |
| S22 | muat file baru; ukur waktu sampai uji pertama berjalan, 5 kali | stopwatch | 5 dari 5 di bawah batas | 5 |
| S23 | nyalakan dari mati, 10 kali | stopwatch | 10 dari 10 di bawah batas | 10 |
| S24 | ubah mode; ukur jeda ke tampilan, 30 kali | logic analyzer | semua di bawah batas | 30 |
| S25 | audit isi log tiap uji terhadap 5 isian wajib | skrip audit log | 5 dari 5 pada semua uji | semua uji |
| S26 | jalankan 3 skenario, masing-masing 3 kali, dengan seed noise tercatat | log + skrip | semua di bawah batas | 3 skenario × 3 |
| S27 | hitung ulang steady-state error, overshoot, dan J dari log dengan skrip terpisah; bila acuannya nol, yang dilaporkan selisih absolutnya | log + skrip | semua uji di bawah batas | semua uji |
| S28 | 3 orang luar tim mengikuti kartu petunjuk | stopwatch | 3 dari 3 di bawah batas | 3 |
| S29 | satu sesi tanpa henti dengan skenario berganti-ganti, log suhu board 1 Hz | log + skrip | nol kejadian | 1 |
| S30 | ukur V × I tiap masukan DC saat boot, uji penuh, dan Wi-Fi aktif, 1 jam | meter daya DC | maksimum di bawah batas | 1 |

Sumber: [45]; kondisi umum: suhu ruang 20–30 °C, catu nominal, warm-up 15 menit, tanpa injeksi gangguan sinyal, mode AUTO

## Slide 51: Rincian prosedur verifikasi spesifikasi
Lampiran F (3/3)
Kembali: ← slide 11; ← slide 20; daftar lampiran

| ID | Prosedur | Alat | Lulus bila | Jumlah percobaan |
|---|---|---|---|---|
| S31 | ukur enclosure tertutup | jangka sorong | ketiga sisi di bawah batas | 1 |
| S32 | timbang | timbangan digital | di bawah batas | 1 |
| S33 | inspeksi + multimeter | inspeksi | jumlah ≤ batas, alat berjalan 1 jam | 1 |
| S34 | ukur semua titik di dalam enclosure | multimeter | semua ≤ batas | 1 |
| S35 | uji fungsi singkat pada kedua ujung rentang | termometer ruang + log | fungsi lulus pada kedua ujung | 2 |
| S36 | 1 jam pada mode daya tertinggi, enclosure tertutup | termokopel + log suhu board | di bawah batas | 1 |
| S37 | 10 titik gangguan valid dari S43–S45; bandingkan nilai steady state model dengan titik acuan | log model 10 Hz + titik acuan + skrip | 10 dari 10 titik di bawah batas | 10 |
| S38 | uji step pada 8 loop dalam keadaan terbuka, lalu cocokkan dengan model orde-1 + tunda | log model + skrip identifikasi | 8 dari 8 loop di dalam batas | 8 |
| S39 | catat timestamp tiap Δt selama 1 jam; konvergensi: ulangi dengan Δt 25 dan 12,5 ms, selisih CV ≤ 0,5% rentang | pin uji + logic analyzer | persentil 99 di bawah batas | 1 |
| S40 | rerata 60 s setelah steady state, tiap loop | log nilai proses + skrip | semua loop di bawah batas | 5 loop × 3 |
| S41 | periksa tiap sampel 10 Hz terhadap batas, 3 skenario × 30 menit | log model + skrip | nol sampel | 3 skenario × 30 menit |
| S42 | permintaan 110% nominal (uji overload, ditetapkan tim di B100) pada air laut 8–9 °C; 3 kali | log model | laju tercapai ≥ batas dan S41 = 0 | 3 |
| S43 | skenario pada kedua ujung dan tengah rentang | log model 10 Hz + skrip | kinerja kendali terhitung pada semua titik | 3 |
| S44 | skenario pada kedua ujung rentang | log model 10 Hz + skrip | kinerja kendali terhitung pada semua titik | 2 |
| S45 | skenario pada kedua ujung rentang | log model 10 Hz + skrip | kinerja kendali terhitung | 2 |

Sumber: [45]; kondisi umum: suhu ruang 20–30 °C, catu nominal, warm-up 15 menit, tanpa injeksi gangguan sinyal, mode AUTO

## Slide 52: Rincian analisis mode kegagalan (DFMEA)
Lampiran G
Kembali: ← slide 15; ← slide 17; ← slide 22; daftar lampiran

| Modul | Mode gagal | Efek | S | O | D | RPN | Pengendalian / tindakan |
|---|---|---|---|---|---|---|---|
| M2 | hitungan model melewati tenggat | kerugian dan respons salah | 8 | 4 | 3 | 96 | pin uji TP1, log tenggat, S01 |
| M4 | drift error DAC/ADC | CV salah, steady-state error | 7 | 4 | 5 | 140 | kalibrasi tiap sesi, control chart offset |
| M4 | AI putus tetapi bacaan masih di dalam rentang | pengendali memakai nilai salah | 8 | 3 | 6 | 144 | resistor pull-up: kabel putus terbaca ≈ 3,3 V, di atas rentang 0–3,0 V (Lampiran AJ); uji kabel putus |
| M3 | frame rusak atau diulang | perintah dari data lama | 7 | 3 | 3 | 63 | CRC, nomor urut, batas umur 200 ms |
| M3 | konfigurasi salah atau usang | struktur salah diuji | 7 | 3 | 3 | 63 | hash di layar; AUTO ditolak bila hash beda |
| M6 | 19 V masuk ke rail 5 V | board pengendali rusak | 9 | 2 | 3 | 54 | konektor beda jenis, polyfuse, cek kontinuitas |
| M2 | kartu memori penuh atau rusak | log hilang | 6 | 3 | 4 | 72 | cek ruang saat nyala; S29 |
| M5 | sakelar gangguan tertinggal aktif | hasil uji tanpa injeksi tercemar | 5 | 4 | 4 | 80 | status sakelar di layar dan log |

S = keparahan (severity), O = kemungkinan terjadi (occurrence), D = sulitnya terdeteksi (detection), skala 1–10. Bila S ≥ 8, tindakan tetap diambil meskipun RPN-nya rendah. Nilai ditinjau ulang setelah PoC.
Sumber: [36] Bab 14; nilai S/O/D menurut penilaian tim

## Slide 53: Diagram blok M4/M5, tata letak, dan termal
Lampiran H (1/2)
Kembali: ← slide 14; ← slide 16; ← slide 17; ← slide 19; daftar lampiran
Saluran ukur: MCP4725, satu modul per sinyal (0x60/0x61, referensi VDD 3,3 V) → op-amp rail-to-rail sebagai voltage follower → konektor → kabel twisted pair 1 m → R 1 kΩ / C 10 µF → ADS1115 (0x48, ±4,096 V, 250 SPS)
Saluran perintah: arah sebaliknya; DAC di board pengendali, ADC di board kilang
Kabel putus: sakelar seri dan pull-up ke 3,3 V. Nilai awal B300 (100 kΩ, 10 µF) mencapai ambang setelah ≈ 1,8–2,4 s; S06 menuntut ≤ 300 ms, sehingga nilainya diubah di B400 (usulan di Lampiran AJ)
Bias: sakelar putar 5 posisi dengan pembagi resistor tetap, ditambahkan oleh penguat penjumlah op-amp non-inverting setelah DAC (tanpa potensiometer); tanpa catu negatif, bias negatif diuji pada titik operasi ≥ 0,15 V
PCB dua lapis: lapisan bawah ground plane; bagian analog dan digital dipisah; kapasitor 100 nF di tiap IC; jalur I2C/UART dijauhkan dari input analog
Grounding: star ground (satu titik) di PCB sisi pengendali; ground 19 V dan 5 V hanya bertemu di titik itu; kedua adaptor tidak membentuk ground loop
board kilang
PCB ADC/DAC
PCB panel (tegak)
ESP32
udara keluar (atas)
panel depan: layar OLED, tombol, panel gangguan
tampak atas, 250 × 190 mm

| Perhitungan termal | Hasil |
|---|---|
| Luas A = 2(0,25 × 0,19 + 0,25 × 0,08 + 0,19 × 0,08) | 0,165 m² |
| Kerapatan daya maks. 26,0 W / A | 157 W/m² |
| Casing plastik tertutup, h ≈ 5,5 W/m²K | ΔT ≈ 29 K |
| Debit udara V = P / (ρ c ΔT), ΔT 10 K, ρ Bandung 1,09 | 8,6 m³/jam |
| Lubang masuk dan keluar | ≈ 35 cm² tiap sisi |

Ruang bebas di atas board kilang: ≈ 33 mm di dalam enclosure, dengan tinggi board 34,8 mm termasuk pendingin [58]. Syaratnya ≥ 15 mm.
h ≈ 5,5 W/m²K adalah nilai lazim konveksi alami [35]; diperiksa lewat uji S36.
Bahan casing: ABS 3 mm (ringan, tembus Wi-Fi, mudah dibor). Aluminium lebih baik meredam EMI dan membuang panas, tetapi menghalangi Wi-Fi dan lebih berat (S32).
Kaki 10 mm sudah cukup untuk lubang masuk 35 cm² di samping-bawah; tinggi total 90 mm (S31 ≤ 120 mm).
Gambar enclosure dan template bor panel depan: slide 54. Skematik rinci dan file gerber dibuat di B400 (WBS 3.1).
Sumber: [47], [48], [35] Bab 5–6

## Slide 54: Enclosure, panel depan, dan ventilasi
Lampiran H (2/2)
Kembali: ← slide 16; ← slide 19; daftar lampiran
[Gambar: Gambar urai enclosure alat uji]
[Gambar: Tata letak panel depan alat uji, ukuran dalam milimeter]
Exploded view. Tutup, panel depan, dan board dilepas; PCB digambar sebagai kotak hijau. Biru = udara masuk, merah = keluar; garis tepi hijau di atas M2 = ruang bebas 15 mm di atas kipas.
Konektor berkunci, jenisnya berbeda-beda. Belakang: J1 19 V DC barrel (M2), J2 5 V USB-C (M3). Kanan: J3 analog 12 kawat (6 sinyal + 6 return), J4 UART 4 pin (TX, RX, 2 × GND) terpisah.
Ukuran. 250 × 190 × 80 mm + kaki karet 10 mm, ABS 3 mm, IP20 (S31 TA ≤ 350 × 250 × 120). Massa ≈ 1,11 kg (S32 ≤ 2,5 kg).
Tata letak. Board kilang di kanan belakang (sisi udara keluar). PCB M4 100 × 100 mm datar di kiri depan, 29 mm dari board kilang. PCB M5 140 × 71 mm tegak di belakang sakelar panel gangguan, 58 mm dari board kilang. ESP32 di kiri belakang.
Ruang bebas. ≈ 33 mm dari atas board kilang ke tutup (lantai 3 + dudukan 6 + board 34,8; tutup 3). Syarat ≥ 15 mm.
Termal. Konveksi alami lewat lubang saja: suhu naik ≈ 18 K, di atas S36 TA 15 K. Debit 8,6 m³/jam untuk ΔT 10 K bergantung pada kipas board kilang; arah aliran diperiksa di uji S36.
Ventilasi Ø5 mm, pitch 8 mm. Masuk 180 lubang = 35,3 cm² (lantai 16 × 7, dinding samping bawah 2 × 17 × 2). Keluar 180 lubang = 35,3 cm² (tutup 13 × 10 di atas board kilang, dinding belakang atas 25 × 2).
Sumber: [58], [35] Bab 5–6, [39]; BOM; ukuran lubang komponen adalah nilai rancangan, diukur dengan jangka sorong sebelum mengebor

## Slide 55: Keterangan mengenai alur data kilang dan pembanding
Lampiran I
Kembali: ← slide 2; ← slide 7; ← slide 12; daftar lampiran
Instrumen lapangan
Board kilang
ditiru oleh
Pengendali DCS
Board pengendali
ditiru oleh
Layar operator dan historian
Layar, ponsel, log
ditiru oleh
Transmitter di lapangan mengirim sinyal 4–20 mA, HART, atau fieldbus ke kartu I/O DCS. Operator training simulator (OTS) dan factory acceptance test (FAT) memakai prinsip yang sama: kilang virtual dihubungkan ke pengendali sungguhan.

| Pembanding | I/O analog fisik | Menjalankan struktur SOC | Keterbatasan untuk masalah ini | Sumber |
|---|---|---|---|---|
| Simulasi software-in-the-loop di PC | tidak | ya | error ADC, kabel, dan jitter tidak ikut | simulasi model proses |
| Studi SOC kilang LNG (simulasi) | tidak | ya | komposisi refrigeran tetap; tanpa perangkat kendali fisik | [22], [24] |
| Rig HIL komersial (dSPACE, Speedgoat, OPAL-RT) | ya, kelas industri | ya, dengan pemrograman | di luar anggaran tunai | informasi produk; harga tidak dipublikasikan |
| PLC + simulator FAT | ya | terbatas (c = Hy, daerah) | gugur G2 (anggaran) | perbandingan arsitektur (slide 13) |
| Alat uji ini | 4 ukur + 2 perintah | ya (file D3) | prototipe TA, saluran terbatas | S09, S10 |

Kesimpulan: dari pembanding yang kami periksa, tidak ada yang menguji struktur SOC kilang MFC pada perangkat kendali fisik dengan anggaran setingkat TA. Karena kesimpulan ini terbatas pada penelusuran kami, alat ini tidak diklaim sebagai hal baru.
Sumber: lihat kolom Sumber; contoh alat uji HIL di penelitian lain ada di Lampiran AG

## Slide 56: Rincian biaya pengembangan dan aliran nilai
Lampiran J
Kembali: ← slide 4; ← slide 18; ← slide 21; ← slide 23; daftar lampiran

| Aktivitas (WBS) | Pemicu biaya | Jam | Biaya |
|---|---|---|---|
| 1 Dokumen dan validasi | jam kerja | 75 | Rp3.750.000 |
| 2 Proof of Concept (PoC) | jam kerja | 90 | Rp4.500.000 |
| 3 Prototipe (B400) | jam kerja | 315 | Rp15.750.000 |
| 4 Verifikasi dan validasi (B500) | jam kerja | 180 | Rp9.000.000 |
| 5 Penutup | jam kerja | 60 | Rp3.000.000 |
| Total tenaga kerja (NRE) |  | 720 | Rp36.000.000 |

Aliran nilai
Tim → peneliti pengguna: produk (alat uji) + informasi (log, indeks kinerja)
Pengguna → tim: informasi (struktur kendali, umpan balik validasi)
Pemasok → tim: produk (modul, PCB); tim → pemasok: uang
Prodi dan penilai ↔ tim: informasi (spesifikasi, penilaian); Prodi menyediakan ruang dan alat ukur
[Grafik, x: y]
- Kumulatif rencana (%): L1: 6.2; L2: 16.7; L3: 27.1; L4: 37.5; W1: 43.8; W2: 50; W3: 54.2; W4: 58.3; W5: 62.5; W6: 66.7; W7: 70.8; W8: 70.8; W9: 75; W10: 79.2; W11: 83.3; W12: 87.5; W13: 91.7; W14: 95.8; W15: 100; W16: 100
Tabel ini merinci jam kerja WBS B300–B500 dengan tarif B100. B300 Lampiran D mengutip biaya pengembangan B100, Rp37,41 juta, yang mencakup 640 jam kerja dan nilai kedua board Rp4 juta. Dengan harga toko, kedua board bernilai Rp11.765.000, dan perbandingan lengkapnya ada di Lampiran AO.
Sumber: dokumen B100; tarif tenaga kerja ditetapkan Rp50.000/jam; WBS

## Slide 57: Rincian antarmuka komunikasi digital (ICD)
Lampiran K
Kembali: ← slide 7; ← slide 12; ← slide 14; daftar lampiran

| Field | Ukuran | Isi |
|---|---|---|
| Awal frame | 2 B | 0xAA 0x55 |
| Nomor urut | 1 B | 0–255, berputar; nomor berulang ditolak, nomor yang melompat dicatat sebagai frame hilang |
| Jenis | 1 B | D1 ukur, D2 perintah, D3 konfigurasi, D4 log |
| Panjang | 1 B | jumlah byte data |
| Data | ≤ 112 B | float32 little-endian, urutan sesuai daftar sinyal; D3 dibagi per 112 B |
| CRC | 2 B | CRC-16/CCITT (polinomial 0x1021, awal 0xFFFF) |

Lapisan fisik: UART TTL 3,3 V, full duplex (TX dan RX terpisah), 460,8 kbaud 8N1; kabel twisted pair 1 m, tiap jalur berpasangan dengan GND; tanpa transceiver karena kabel hanya 1 m dan kedua board berbagi star ground. Untuk kabel panjang di luar meja kerja, RS-485 adalah pilihan Ideal.
Waktu: D1 120 B = 2,6 ms, D2 68 B = 1,5 ms, beban tiap arah ≈ 3% pada 10 Hz. Frame dengan CRC salah dibuang. Mode berpindah ke BACKUP bila data valid terakhir berumur > 200 ms. Pemetaan 31 sinyal ukur (17 masuk ke H) dan ≈ 16 perintah mengikuti daftar sinyal; versi ICD dicatat di hash D3.
Sumber: [35] Bab 6; perhitungan rancangan

## Slide 58: Rincian dokumen, bimbingan, dan lisensi
Lampiran L
Kembali: ← slide 3; ← slide 24; daftar lampiran

| Dokumen | Tanggal | Isi dan status |
|---|---|---|
| B100 | 30 Okt. 2026 | proposal; ditandatangani |
| B200 | 20 Des. 2026 | spesifikasi; ditandatangani |
| B300 | 20 Des. 2026 | desain; ditandatangani |

| Tanggal | Dokumen | Dengan | Hasil |
|---|---|---|---|
| 27 Nov. 2026 | B200 | pembimbing industri | lingkup P&ID dan model |
| 28 Nov. 2026 | B200 | pembimbing industri | batas produk dan aliran make-up |
| 4 Des. 2026 | B200/B300 | pembimbing industri | air laut sebagai gangguan; format per peralatan |
| 17 Des. 2026 | B200/B300 | pembimbing akademik dan dosen | presentasi B200 dan B300; bentuk alat uji |
| 20 Des. 2026 | B200/B300 | pembimbing industri | tanggapan atas alat uji |

B100 menjadi dasar B200 dan B300, lalu model kilang virtual dan pengendali fisiknya dirinci di B300 menjadi dua embedded board.

| Perangkat lunak | Lisensi |
|---|---|
| CasADi 3.8.2 | LGPL-3.0+ (PyPI) |
| IPOPT | EPL-2.0 (halaman proyek) |
| ESP-IDF / FreeRTOS | Apache-2.0 / MIT |

Manifest rilis tiap uji: versi program, versi model proses, file model, firmware, BOM/skematik, skrip, log, checksum.
Logbook kegiatan diisi tiap pertemuan dan dilengkapi sebelum tiap Monev (Pedoman 4.1); Pedoman meminta ≥ 3 bimbingan per dokumen.
Etika: nilai rancangan, hasil hitungan, dan hasil ukur ditulis terpisah.
Sumber: [41] subbab 4.1, 6.1; [46]

## Slide 59: Daftar singkatan
Lampiran M
Kembali: ← slide 24; daftar lampiran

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

## Slide 60: Referensi
Lampiran N (1/3)
Kembali: ← slide 24; daftar lampiran
Optimasi dan kendali proses
[1] S. Skogestad, “Plantwide control: the search for the self-optimizing control structure,” J. Process Control 10(5), 2000, hlm. 487–507. Buka sumber
[2] I. J. Halvorsen, S. Skogestad, J. C. Morud, V. Alstad, “Optimal selection of controlled variables,” Ind. Eng. Chem. Res. 42(14), 2003, hlm. 3273–3284. Buka sumber
[3] S. Skogestad, “Control structure design for complete chemical plants,” Comput. Chem. Eng. 28, 2004, hlm. 219–234. Buka sumber
[4] V. Alstad, S. Skogestad, E. S. Hori, “Optimal measurement combinations as controlled variables,” J. Process Control 19, 2009, hlm. 138–148. Buka sumber
[5] M. G. Jacobsen dan S. Skogestad, “Active constraint regions for optimal operation of chemical processes,” Ind. Eng. Chem. Res. 50, 2011, hlm. 11226–11236. Buka sumber
[6] S. Skogestad, “Simple analytic rules for model reduction and PID controller tuning,” J. Process Control 13, 2003, hlm. 291–309. Buka sumber
[7] M. S. Govatsmark dan S. Skogestad, “Selection of controlled variables and robust setpoints,” Ind. Eng. Chem. Res. 44, 2005, hlm. 2207–2217. Buka sumber
[8] D. Krishnamoorthy dan S. Skogestad, “Real-time optimization as a feedback control problem – a review,” Comput. Chem. Eng. 161, 2022, 107723. Buka sumber
[9] J. Jäschke, Y. Cao, V. Kariwala, “Self-optimizing control – a survey,” Annual Reviews in Control 43, 2017, hlm. 199–223. Buka sumber
[10] V. S. Devarakonda, W. Sun, X. Tang, Y. Tian, “Recent advances in reinforcement learning for chemical process control,” Processes 13, 2025, 1791. Buka sumber
[11] K. J. Åström dan R. M. Murray, Feedback Systems, ed. 2, Princeton University Press, 2021, Bab 11. Buka sumber
[12] M. Hovd dan S. Skogestad, “Pairing criteria for unstable plants,” AIChE Annual Meeting, St. Louis, Nov. 1993, makalah 149i. Buka sumber
[13] S. Skogestad, “Advanced control using decomposition and simple elements,” Annual Reviews in Control 56, 2023, 100903. Buka sumber
[14] D. Krishnamoorthy dan S. Skogestad, “Systematic design of active constraint switching using selectors,” Comput. Chem. Eng. 143, 2020, 107106. Buka sumber
[15] J. P. Hespanha, D. Liberzon, A. S. Morse, “Hysteresis-based switching algorithms for supervisory control of uncertain systems,” Automatica 39, 2003, hlm. 263–272. Buka sumber
[16] S. W. Ham dkk., “A non-intrusive, scalable digital twin for data center cooling plant optimization,” Open Compute Project (OCP) Global, 2026. Buka sumber
Pengujian perangkat kendali
[17] M. Short, F. Abugchem, U. Abrar, “Dependable control for wireless distributed control systems,” Electronics 4(4), 2015, hlm. 857–878. Buka sumber
[18] Q. Gao, Y. Chang, Z. Xiao, X. Yu, “Monitoring of distillation column based on indiscernibility dynamic kernel PCA,” Math. Probl. Eng., 2016, artikel 9567967. Buka sumber
[19] J. Li dkk., “Development of a hardware-in-the-loop (HIL) simulation system for a large-scale helium refrigerator,” IOP Conf. Ser.: Mater. Sci. Eng. 1327, 2025, 012010. Buka sumber
[20] O. Haggag dkk., “Hardware-in-the-loop testing of control of a precooled desiccant air-cooling system,” Front. Mech. Eng. 9, 2023, doi 10.3389/fmech.2023.1228466. Buka sumber
[21] R. G. Sargent, “An introductory tutorial on verification and validation of simulation models,” Proc. Winter Simulation Conf., 2015, hlm. 1734. Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2000/self1/self1.pdf
Tautan: https://skoge.folk.ntnu.no/publications/2003/self2/ie020833t.pdf
Tautan: https://skoge.folk.ntnu.no/publications/2004/control_structure_design_cce/cce04_skogestad.pdf
Tautan: https://skoge.folk.ntnu.no/publications/2009/alstad_extended_nullspace_jpc/JJPC852.pdf
Tautan: https://skoge.folk.ntnu.no/publications/2011/jacobsen_active-constraints-part1/ie2012196.pdf
Tautan: https://skoge.folk.ntnu.no/publications/2003/tuningPID/finalpaper.pdf
Tautan: https://skoge.folk.ntnu.no/publications/2005/govatsmark_robust_setpoints/ie049750y.pdf
Tautan: https://skoge.folk.ntnu.no/publications/2022/krishnamoorthy_cce_2022_rto-as-feedback-review/RTO-as-feedback-control-review-2022.pdf
Tautan: https://doi.org/10.1016/j.arcontrol.2017.03.001
Tautan: https://www.mdpi.com/2227-9717/13/6/1791
Tautan: https://www.cds.caltech.edu/~murray/amwiki/Second_Edition.html
Tautan: https://skoge.folk.ntnu.no/publications/1993/aiche93_Pairing/aiche93_Pairing.pdf
Tautan: https://skoge.folk.ntnu.no/publications/2023/skogestad-advanced-regulatory-control_arc/Skogestad-Advanced-control-elements-JARAP-2023.pdf
Tautan: https://skoge.folk.ntnu.no/publications/2020/krishnamoorthy_selectors_cce/main.pdf
Tautan: https://www.eng.yale.edu/controls/2003/hysteresis.automatica.pdf
Tautan: https://www.opencompute.org/documents/9365-global26-paper/
Tautan: https://doi.org/10.3390/electronics4040857
Tautan: https://doi.org/10.1155/2016/9567967
Tautan: https://doi.org/10.1088/1757-899x/1327/1/012010
Tautan: https://www.frontiersin.org/journals/mechanical-engineering/articles/10.3389/fmech.2023.1228466/pdf
Tautan: https://www.informs-sim.org/wsc15papers/182.pdf

## Slide 61: Referensi
Lampiran N (2/3)
Kembali: ← slide 24; daftar lampiran
Kilang LNG dan siklus pendingin
[22] J. B. Jensen dan S. Skogestad, “Optimal operation of a mixed fluid cascade LNG plant,” ESCAPE-16, 2006. Buka sumber
[23] J. B. Jensen dan S. Skogestad, “Steady-state operational degrees of freedom with application to refrigeration cycles,” Ind. Eng. Chem. Res. 48(14), 2009, hlm. 6652–6659. Buka sumber
[24] A. Verheyleweghen dan J. Jäschke, “Self-optimizing control of an LNG liquefaction plant,” J. Process Control 74, 2019; halaman mengikuti naskah pracetak penulis. Buka sumber
[25] A. Verheyleweghen, Modelling and Simulation of a Two-Stage Refrigeration Cycle, tesis magister, NTNU, 2015. Buka sumber
[26] Linde Engineering, LNG Technology, brosur, hlm. 12. Buka sumber
[27] A. Neby, “Intake/outlet tunnels – Melkøya – cooling water tunnels – piercing blasts,” subbab 8.3.1 dalam Norwegian Tunnelling Society (NFF), Publication No. 16, hlm. 107. Buka sumber
[28] A. B. Rian, H. Lie, I. S. Ertesvåg, “Energy and exergy analysis of Snøhvit – an LNG processing plant in Norway,” ECOS 2006. Buka sumber
[29] R. Skiebe, “All-electric LNG maximizes process control in the Arctic,” Gas Processing & LNG, Mar./Apr. 2020. Buka sumber
[30] A. Leguizamón Robayo, Optimal Operation of Small LNG Refrigeration Cycles, tesis magister, NTNU, 2016. Buka sumber
[31] P. Nekså, E. Brendeng, M. Drescher, B. Norberg, “Development and analysis of a natural gas reliquefaction plant for small gas carriers,” J. Nat. Gas Sci. Eng., 2010, doi 10.1016/j.jngse.2010.05.001 (dirujuk dari abstraknya). Buka sumber
[32] T. He dan Y. Ju, “Dynamic simulation of mixed refrigerant process for small-scale LNG plant in skid mount packages,” Energy, 2016, doi 10.1016/j.energy.2016.01.001 (dirujuk dari abstraknya). Buka sumber
[33] I. Nemov, “Optimal control of mixed refrigerant composition at Sakhalin LNG plant,” Gas Processing & LNG, Okt. 2018. Buka sumber
[34] Copeland, manual kompresor ulir tunggal seri VSG dan VSSG, dokumen 35391SB, hlm. 3–9. Buka sumber
Buku, standar, dan pedoman
[35] J. Lienig dan H. Bruemmer, Fundamentals of Electronic Systems Design, Springer, 2017, Bab 5 (termal) dan 6 (EMC, grounding). Buka sumber
[36] G. E. Dieter dan L. C. Schmidt, Engineering Design, ed. 4, McGraw-Hill, 2009, Bab 3, 4, 6–8, 13–16.
[37] R. M. Ford dan C. S. Coulston, Design for Electrical and Computer Engineers, McGraw-Hill, 2008.
[38] IEC 61140:2016, Protection against electric shock; IEC 60364-4-41 (ELV: ≤ 120 V DC tanpa riak).
[39] IEC 60529, Degrees of protection provided by enclosures (IP code).
[40] Keputusan Bersama Menteri Agama No. 1205, Menteri Ketenagakerjaan No. 3, dan Menteri PANRB No. 2 Tahun 2026, Hari Libur Nasional dan Cuti Bersama Tahun 2027, 15 Sep. 2026 (dimuat di setneg.go.id). Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2006/jensen_pse06_lng/1455.pdf
Tautan: https://skoge.folk.ntnu.no/publications/2009/jensen_dof_iec/ie800565z.pdf
Tautan: https://jaschke.folk.ntnu.no/preprints/2019/Verheyleweghen_LNG_JPC_SpecialIssueEnergyEfficiency/paper.pdf
Tautan: https://jaschke.folk.ntnu.no/Masters/MasterTheses/2015/Verheyleweghen/masterVerheyleveghen.pdf
Tautan: https://assets.linde.com/-/media/global/engineering/engineering/home/about/locations/linde-engineering-hangzhou/lng-technology.pdf
Tautan: https://nff.no/wp-content/uploads/sites/2/2020/04/Publication-16.pdf
Tautan: https://ivarse.folk.ntnu.no/ECOS%202006_rian_lie_ertesvag.pdf
Tautan: https://gasprocessingnews.com/articles/2020/04/all-electric-lng-maximizes-process-control-in-the-arctic
Tautan: https://skoge.folk.ntnu.no/diplom/diplom16/leguizamon/Thesis.pdf
Tautan: https://doi.org/10.1016/j.jngse.2010.05.001
Tautan: https://doi.org/10.1016/j.energy.2016.01.001
Tautan: https://gasprocessingnews.com/articles/2018/10/optimal-control-of-mixed-refrigerant-composition-at-sakhalin-lng-plant
Tautan: https://media.copeland.com/26f8f8d5-c9cf-41d5-badb-b16b0108b943/VILTER%20VSG%20VSSG%20Single%20Screw%20Bare%20Shaft%20Compressor%20Manual%20%28Version%200.9%29.pdf
Tautan: https://link.springer.com/book/10.1007/978-3-319-55840-0
Tautan: https://setneg.go.id/baca/index/inilah_skb_3_menteri_libur_nasional_dan_cuti_bersama_2027

## Slide 62: Referensi
Lampiran N (3/3)
Kembali: ← slide 24; daftar lampiran
Pedoman dan bahan kuliah
[41] Tim Tugas Akhir STEI ITB, Pedoman Pelaksanaan Tugas Akhir Capstone Design, Prodi Teknik Elektro ITB, Okt. 2026, subbab 2, 3.3.1, 3.3.4–3.3.6, 4.1, 4.2, 5.4, 6.1, 7.2.
[42] Tim Pengajar EL4090, PPA01 Introduction, 2026.
[43] Tim Pengajar EL4090, PPA02 Problem Formulation, 2026, slide 16–17 dan 35.
[44] Tim Pengajar EL4090, PPA03a/b Solution Determination dan AHP, 2026.
[45] Tim Pengajar EL4090, PPA05 Engineering Specification and Verification, 2026.
[46] R. Dirza, diskusi bimbingan industri, 3 Okt. 2026 dan 20 Des. 2026.
Komponen dan harga
[47] Texas Instruments, ADS111x data sheet SBAS444E, Des. 2024 (laju 8–860 SPS; impedansi masukan common-mode 6 MΩ pada ±4,096 V). Buka sumber
[48] Microchip, MCP4725 data sheet DS22039D. Buka sumber
[49] Microchip, MCP6001/2/4 data sheet DS21733F (ayunan keluaran 25 mV dari rel, arus hubung singkat ±6 mA pada 1,8 V). Buka sumber
[50] Texas Instruments, desain acuan TIDU385A, Nov. 2014, hlm. 27 (rangkuman NAMUR NE43). Buka sumber
[51] WIKA, manual termometer hambatan TR10-W dan TC10-W, hlm. 9 (batas toleransi Pt100 menurut DIN EN 60751). Buka sumber
[52] NIST, layanan kalibrasi industrial platinum resistance thermometer, tabel ketidakpastian kalibrasi, diakses 30 Des. 2026. Buka sumber
[53] NIST/SEMATECH e-Handbook of Statistical Methods, subbab 8.4.5.1 (batas bawah MTBF pada uji tanpa kegagalan). Buka sumber
[54] Seeed Studio Wiki, uji cyclictest pada Jetson Orin Nano Super dengan kernel standar dan PREEMPT_RT, diakses 30 Des. 2026. Buka sumber
[55] NVIDIA, Jetson Linux Developer Guide R39.2.2, tabel mode daya Jetson Orin Nano Super (25 W: CPU 1.344 MHz; MAXN_SUPER: CPU 1.728 MHz). Buka sumber
[56] Espressif, ESP32 Series Datasheet, subbab 4.9 (Tabel 4-3, 4-4, 4-6) dan Tabel 5-4. Buka sumber
[57] NVIDIA, Jetson Orin Nano Developer Kit User Guide (daya 7–25 W); NVIDIA Technical Blog, “Jetson Orin Nano Developer Kit gets a super boost”, Des. 2024. Buka sumber
[58] Core Electronics, NVIDIA Jetson Orin Nano Super Developer Kit (catu 19 V 45 W; 103 × 90,5 × 34,77 mm; 7–25 W), diakses 30 Des. 2026. Buka sumber
[59] Emerson, Rosemount 3051 Pressure Transmitter, datasheet 00813-0100-4001, hlm. 76 (akurasi acuan 0,04% rentang). Buka sumber
[60] Sirkuitku, layanan cetak PCB FR4 Rp1.200/cm², diakses 29 Okt. 2026.
[61] Eltech Online, USB logic analyzer 24 MHz 8 kanal, diakses 15 Des. 2026.
Harga energi, emisi, kurs, dan jadwal kurir
[62] World Bank, Commodity Price Data (The Pink Sheet), Juni 2024, hlm. 1 (gas alam Eropa: Maret 8,55; April 9,09 USD/MMBtu). Buka sumber
[63] S&P Global Energy, berita EU ETS, 9 Nov. 2026 (penilaian Platts 6 Nov. 2026 untuk EUA Des. 2026: 86,69 EUR/ton CO₂e). Buka sumber
[64] US EPA, Emission Factors for Greenhouse Gas Inventories, 2024, Tabel 1 (gas alam: 53,06 kg CO₂/MMBtu). Buka sumber
[65] European Central Bank, Economic Bulletin 2/2024, Statistics, Tabel 4.9, hlm. S 16 (rerata 1,090 USD/EUR Des. 2023; 1,091 Jan. 2024). Buka sumber
[66] Permen ESDM No. 7 Tahun 2024, Lampiran IV, hlm. 14 (tarif industri I-4/TT Rp996,74 per kWh). Buka sumber
[67] Katadata, “Jadwal Libur Kurir TikTok Tokopedia, Shopee, Lazada saat Lebaran”, 17 Mar. 2026 (sebagian kurir libur 20–24 Mar. 2026; normal kembali 25 Mar.). Buka sumber
Tautan: https://www.ti.com/lit/gpn/ads1115
Tautan: https://ww1.microchip.com/downloads/en/devicedoc/22039d.pdf
Tautan: https://peshkin.mech.northwestern.edu/datasheets/Opamps/MCP6002.pdf
Tautan: https://www.ti.com/lit/ug/tidu385a/tidu385a.pdf
Tautan: https://www.wika.com/media/Operating-instructions/Operating-instructions/Temperature/Resistance-thermometers/oi_tr10_w_tc10_w_archived_en_de.pdf
Tautan: https://www.nist.gov/pml/sensor-science/thermodynamic-metrology/industrial-thermometer-calibrations
Tautan: https://www.itl.nist.gov/div898/handbook/apr/section4/apr451.htm
Tautan: https://wiki.seeedstudio.com/deploy_preempt_rt_kernel_with_prebuilt_deb_package_on_recomputer_jetson/
Tautan: https://docs.nvidia.com/jetson/archives/r39.2.2/DeveloperGuide/SD/PlatformPowerAndPerformance/JetsonOrinNanoSeriesJetsonOrinNxSeriesAndJetsonAgxOrinSeries.html
Tautan: https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf#page=43
Tautan: https://docs.nvidia.com/jetson/orin-nano-devkit/user-guide/latest/
Tautan: https://core-electronics.com.au/nvidia-jetson-orin-nano-developer-kit.html
Tautan: https://www.emerson.com/is/content/emerson/en/measurement-instrumentation/technical/products/pressure/documents/doc-rosemount-3051-00813-0105-4001.pdf#page=76
Tautan: https://thedocs.worldbank.org/en/doc/5d903e848db1d1b83e0ec8f744e55570-0350012021/related/CMO-Pink-Sheet-June-2024.pdf
Tautan: https://www.spglobal.com/energy/en/news-research/latest-news/energy-transition/110926-eu-cuts-ets-emissions-2-in-2025-as-revenues-hit-432-billion
Tautan: https://www.epa.gov/system/files/documents/2024-02/ghg-emission-factors-hub-2024.pdf
Tautan: https://www.ecb.europa.eu/pub/pdf/ecbu/ecb.eb_annex202402~790cfab780.en.pdf
Tautan: https://jdih.esdm.go.id/common/dokumen-external/Permen%20ESDM%20No%207%20Tahun%202024.pdf
Tautan: https://katadata.co.id/digital/e-commerce/69b8cfe8b277b/jadwal-libur-kurir-tiktok-tokopedia-shopee-lazada-saat-lebaran

## Slide 63: Rincian tempat membeli komponen
Lampiran O
Kembali: ← slide 16; ← slide 18; daftar lampiran
Harga dibaca di Tokopedia pada 30 Des. 2026 tanpa potongan kupon, sedangkan stok dan harganya dapat berubah. Subtotal Rp1.286.172 = harga × jumlah di atas (PCB Rp1.200/cm²) + bahan kecil dari Jaya Plaza Rp211.700 (perkiraan). Dengan kontingensi 10%, anggaran tunai Rp1.414.789. Modul ADC, DAC, dan OLED di toko lokal umumnya tanpa merek, sehingga tiap modul diperiksa pada T-S07 sebelum dipasang. MCP6002-I/SN berkemasan SO-8. Box 250 × 180 × 105 mm masih di dalam batas S31.

| Kode | Komponen | Toko | Harga | Jumlah di anggaran | Tautan |
|---|---|---|---|---|---|
| T1 | Jetson Orin Nano Super Developer Kit | Win Computech, Malang | Rp11.650.000 | – | Buka halaman toko |
| T2 | ESP32-DevKitC V4 WROOM-32D | CNC Store Bandung | Rp115.000 | – | Buka halaman toko |
| T3 | ADC ADS1115 16 bit | CNC Store Bandung | Rp32.500 | 2 | Buka halaman toko |
| T4 | DAC MCP4725 12 bit | Alfa Electronics, Bandung | Rp23.862 | 6 | Buka halaman toko |
| T5 | OLED 0,96 inci SSD1306 | Beetrona | Rp35.000 | 2 | Buka halaman toko |
| T6 | Op-amp MCP6002-I/SN | Pacalaya Elektronika, Kab. Bandung | Rp17.400 | 3 | Buka halaman toko |
| T7 | Cetak PCB dua lapis FR4 | raftechbandung, Bandung | menurut luas | 200 cm² | Buka halaman toko |
| T8 | Sakelar toggle MTS-102 | CNC Store Bandung | Rp4.200 | 7 | Buka halaman toko |
| T9 | Sakelar putar 1 kutub 8 posisi | Power Jaya Plaza | Rp49.500 | 2 | Buka halaman toko |
| T10 | Konektor GX16 | DW-Store | Rp3.600 | – | Buka halaman toko |
| T11 | Soket DC barrel 5,5 × 2,1 mm | ichibot | Rp10.800 | – | Buka halaman toko |
| T12 | Box ABS 250 × 180 × 105 mm | IOTNEUTRON | Rp135.000 | 1 | Buka halaman toko |
| T13 | Adaptor 5 V 2 A | kedaicomp | Rp24.900 | 1 | Buka halaman toko |
| T14 | microSD 32 GB | SanDisk Indonesia | Rp215.800 | 1 | Buka halaman toko |
| T15 | Logic analyzer 24 MHz 8 kanal | DW-Store, Kab. Bandung | Rp89.890 | – | Buka halaman toko |
| T16 | Raspberry Pi 5, 8 GB (pembanding) | badank Electronic, Jakarta | Rp5.882.000 | – | Buka halaman toko |
Tautan: https://www.tokopedia.com/wincomputech/nvidia-jetson-orin-nano-super-developer-kit-1729925546369844401-1736257968867542193
Tautan: https://www.tokopedia.com/cncstorebandung/esp32-esp-32-devkitc-v4-wroom-32d-wifi-bluetooth-plus-kabel-micro-usb
Tautan: https://www.tokopedia.com/cncstorebandung/modul-16bit-i2c-ads1115-adc-4-channel-with-pro-gain-amplifier-arduino
Tautan: https://www.tokopedia.com/alfaelectro/mcp4725-12-bit-dac-module
Tautan: https://www.tokopedia.com/beetrona/module-display-oled-128x64-lcd-12c-0-96-inch-arduino-putih
Tautan: https://www.tokopedia.com/pacalaya-elektronika/mcp6002-i-sn-mcp6002-op-amps-dual-1-8v-1mhz-smd-8-soic-original
Tautan: https://www.tokopedia.com/raftech/jasa-cetak-pcb-double-layer-fr4-full-masking-jalur-masking-silkscreen
Tautan: https://www.tokopedia.com/cncstorebandung/toggle-switch-mts-102-125v-6a-250v-saklar-on-on-3-kaki
Tautan: https://www.tokopedia.com/powerjayaplaza/rotary-switch-selector-switch-1x8-alps-japan-1pole-8posisi
Tautan: https://www.tokopedia.com/dw-store/socket-jack-plug-konektor-aviation-cb-gx16-gx-16-2p-3p-4p-5p-6p-7p-8p-male-2p
Tautan: https://www.tokopedia.com/ichibot/socket-power-dc-dengan-baut-untuk-box-dc-022-dc-5-5-x-2-1mm
Tautan: https://www.tokopedia.com/iotneutron/abs-panel-box-250-x-180-x-105-mm-1736987157259781928
Tautan: https://www.tokopedia.com/kedaicomp/adaptor-5v-2a-adapter-power-supply-5-volt-2amper-adaptor-dc-5v-2a
Tautan: https://www.tokopedia.com/sandisk-indonesia/sandisk-microsdhc-ultra-32gb-no-adapter-1729815418419185634
Tautan: https://www.tokopedia.com/dw-store/usb-logic-analyzer-8-channel-analyze-8ch-24mhz-for-arduino-avr-arm-fpga-esp32-mcu-digital-debugging-tool-1733869662368466254
Tautan: https://www.tokopedia.com/badank/raspberry-pi-5-8gb-ram-quad-core-processor-2-4ghz-1731250842433651854

Sumber: Tokopedia, 30 Des. 2026; semua komponen tersedia di toko Indonesia

## Slide 64: Keterangan mengenai dasar bentuk produk
Lampiran P
Kembali: ← slide 6; daftar lampiran
Syarat bentuk alat (diuji di slide 13)
Harus ada perangkat keras, bukan perangkat lunak saja
Kilang cukup dimodelkan; perangkat kerasnya adalah pengendali
Embedded board yang mengirim data kilang, bukan komputer biasa
Fokus pada membangun sistem kendali
Spesifikasi alat: akurasi, laju sampling, error, overshoot, ukuran, massa, daya
Pedoman dan PPA
Pedoman 2: harus mengandung perancangan perangkat keras
Pedoman 3.3.1: setidaknya bukan software murni di PC, terlebih simulasi dengan software yang sudah ada
Pedoman 5.4: peneliti dapat menjadi user dari testbed
PPA01: integrasi sistem, perangkat keras dan perangkat lunak
Contoh di PPA02, slide 35

|  | Kartu Intel Pro1000 XF | Alat uji ini |
|---|---|---|
| Klien | pengguna militer | pembimbing industri |
| Efek yang belum diketahui | pengaruh lingkungan ekstrem terhadap margin daya optik | pengaruh perangkat kendali fisik terhadap kinerja kendali |
| Produk | alat eksperimen + prosedur uji | alat uji + prosedur uji |

Tujuan proyek contoh itu: “design the experimental equipment and test procedures to determine the effects”.
Bentuk HIL adalah hasil pemilihan arsitektur (G1 dari Pedoman 3.3.1), bukan titik awal.
Sumber: [41], [42], [43]

## Slide 65: Rincian fungsi tiap modul
Lampiran Q
Kembali: ← slide 14; daftar lampiran

| Modul | Fungsi | Masukan | Keluaran |
|---|---|---|---|
| M1 Enclosure | Wadah, panel depan, ventilasi, label “Konsep, bukan data kilang” | modul M2–M6 | alat siap pakai di meja lab (S31, S32, S36) |
| M2 Board kilang | Model dinamik Δt 50 ms (M2.1); loop tekanan pc1–pc3 (M2.2); skenario gangguan proses (M2.3); injeksi noise dan valve macet (M2.4); file, log, dashboard ponsel (M2.5); indeks kinerja J − J*, overshoot, steady-state error (M2.6) | AO1–AO2, D2, D4, D3 file, tombol menu, sakelar M5 | AI1–AI4 (lewat DAC), D1, D3, log, status |
| M3 Board pengendali | Validasi dan kalibrasi (M3.1); c = Hy tiap 1 s (M3.2); 5 loop PI + selektor tiap 100 ms (M3.3); pembatas dan back-off (M3.4); pengelola mode (M3.5); log (M3.6); kendali rasio FF-1/2/3 (M3.7) | AI1–AI4 (lewat ADC), D1, D3, tombol | AO1–AO2 (lewat DAC), D2, D4, layar dan LED |
| M4 Rantai sinyal | DAC 12 bit → buffer → kabel twisted pair 1 m → filter RC 1 kΩ, 10 µF, fc ≈ 16 Hz → ADC 16 bit, 250 sampel/s | nilai digital dari board pengirim | nilai terbaca di board penerima, dengan error fisik |
| M5 Panel gangguan | 4 sakelar putus AI1–AI4, bias 5 posisi ±5% rentang, sakelar noise, valve macet, UART putus | setelan pengguna | gangguan sinyal; posisi sakelar tercatat di log (S19–S21) |
| M6 Daya | Adaptor 19 V 45 W untuk board kilang, adaptor 5 V 2 A untuk sisi pengendali, polyfuse, sakelar utama | listrik dari 2 adaptor di luar enclosure | 19 V, 5 V, 3,3 V DC (S30, S33, S34) |

Pembagian loop. Loop tekanan pc1–pc3 (konstanta waktu τ 0,92–1,19 s) dijalankan board kilang seperti pengendali lokal di lapangan, sedangkan board pengendali menutup lima loop suhu (superheat sh1–sh4 dan TLNG), lapisan SOC, selektor, dan kendali rasio.
Sumber: [45], [36] Bab 6

## Slide 66: Keterangan mengenai dua sebab menjauh dari optimum
Lampiran R (1/2)
Kembali: ← slide 2; daftar lampiran
Setpoint error
Selisih antara setpoint dan nilai optimum yang sebenarnya, yang timbul karena gangguan, yaitu perubahan titik operasi kilang. Pada slide 2, gangguan ini disebut Sebab 1.
Implementation error
Selisih antara nilai aktual dan setpoint, yang timbul karena error pengukuran (noise) dan kendali yang kurang baik. Pada slide 2, keduanya disebut Sebab 2.
Yang dijumlahkan
Persamaan 13 menjumlahkan kedua error pada variabel terkendali c. Karena kerugian biaya dihitung dari error total itu, angka kerugian tiap sebab tidak dapat langsung dijumlahkan.
[Gambar: Kutipan halaman: Skogestad (2000), hlm. 495, subbab 5.2]
[1] Skogestad (2000), hlm. 495, subbab 5.2 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2000/self1/self1.pdf#page=9
[Gambar: Kutipan halaman: Skogestad (2000), hlm. 496, persamaan 13]
[1] Skogestad (2000), hlm. 496, persamaan 13 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2000/self1/self1.pdf#page=10
Sumber: [1] hlm. 495–496

## Slide 67: Keterangan mengenai isi implementation error
Lampiran R (2/2)
Kembali: ← slide 2; daftar lampiran
Dua bagian implementation error
Govatsmark dan Skogestad (2005) menguraikannya menjadi error pengukuran (c − cm) dan error kendali (cm − cs).
Kaitannya dengan alat uji
Error pengukuran ditiru dengan noise, bias, dan kabel putus di rantai sinyal, sedangkan error kendali muncul dari periode scan, waktu tunda, dan penyetelan PI di board pengendali.
Peran aksi integral
Aksi integral menghilangkan error kendali saat steady state, tetapi error itu tetap ada selama transisi. Karena itu, alat merekam seluruh respons, tidak hanya nilai akhirnya.
[Gambar: Kutipan halaman: Govatsmark dan Skogestad (2005), hlm. 2208, subbab 2.5.2]
[7] Govatsmark dan Skogestad (2005), hlm. 2208, subbab 2.5.2 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2005/govatsmark_robust_setpoints/ie049750y.pdf
Sumber: [7] hlm. 2208

## Slide 68: Keterangan mengenai derajat kebebasan dan komposisi
Lampiran S
Kembali: ← slide 2; ← slide 6; daftar lampiran
Komposisi adalah derajat kebebasan
Jensen dan Skogestad (2006) mencatat 26 variabel manipulasi pada siklus MFC, dan sembilan di antaranya adalah komposisi tiga refrigeran.
Alasan sering dianggap tetap
Dalam makalah yang sama, komposisi tidak dimanipulasi selama operasi. Jensen dan Skogestad (2009) menyebut komposisi praktis dijaga konstan dan diubah pada skala waktu lebih panjang lewat sistem make-up.
Kaitannya dengan proyek ini
Kendali rasio FF-1/2/3 mengikuti jalur make-up itu, dan hasil simulasinya ada di Lampiran T.
[Gambar: Kutipan halaman: Jensen dan Skogestad (2006), subbab 3.1]
[22] Jensen dan Skogestad (2006), subbab 3.1 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2006/jensen_pse06_lng/1455.pdf#page=3
[Gambar: Kutipan halaman: Jensen dan Skogestad (2006), subbab 3.4]
[22] Jensen dan Skogestad (2006), subbab 3.4 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2006/jensen_pse06_lng/1455.pdf#page=3
[Gambar: Kutipan halaman: Jensen dan Skogestad (2009), hlm. 6658]
[23] Jensen dan Skogestad (2009), hlm. 6658 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2009/jensen_dof_iec/ie800565z.pdf#page=7
Sumber: [22] subbab 3.1 dan 3.4; [23] hlm. 6658

## Slide 69: Rincian pengaturan komposisi refrigeran
Lampiran T (1/2)
Kembali: ← slide 6; ← slide 7; ← slide 23; daftar lampiran
Tiga kendali rasio make-up

| Rasio | Aliran | Perintah |
|---|---|---|
| FF-1 | gas alam yang sudah didinginkan, ke siklus LR | analog (AO2) |
| FF-2 | gas alam cair, ke siklus SR | digital (D2) |
| FF-3 | aliran dari System 27, ke siklus PR | digital (D2) |

Perubahan biaya minimum pada titik nominal

| Skenario aliran | Terhadap J* 18.219,95 |
|---|---|
| Aliran di P&ID (FF-1, FF-2, FF-3) | 0 |
| Ditambah pembuangan fraksi ringan SR | −33,56 USD/jam |
| Ditambah etana, propana, N₂; diisi sekali | −163,25 USD/jam (0,90%) |
| Sumber sama; diisi terus-menerus | −31,26 USD/jam |

Cara membaca
Ketiga aliran make-up di P&ID kaya metana, sehingga menambahkannya pada titik nominal tidak menurunkan biaya. Penghematan baru muncul bila ada aliran yang membuang fraksi ringan atau memasok etana, propana, dan nitrogen.
Angka 2,22% di dokumen B100 adalah penurunan daya poros pada model yang lebih kecil, sedangkan 0,90% adalah penurunan biaya bahan bakar dan CO₂, sehingga keduanya tidak dibandingkan langsung.
Pada alat uji: komposisi berubah perlahan, sehingga perintah rasio dikirim oleh board pengendali dan dampaknya dihitung oleh model kilang. Perhitungan kerugian SOC di Lampiran A memakai komposisi tetap.
Batas hasil: perhitungan steady state; tiap baris adalah skenario terpisah. Komposisi System 27, jalur pembuangan, dan sumber tambahan adalah asumsi model. Baris “diisi sekali” mengabaikan kebocoran refrigeran. Biaya pengadaan, penyimpanan, dan modifikasi pipa belum dikurangkan, dan perubahan komposisi gas umpan belum termasuk.
Sumber: simulasi model proses pada titik nominal; aliran make-up mengikuti P&ID

## Slide 70: Keterangan mengenai kendali komposisi di kilang Sakhalin
Lampiran T (2/2)
Kembali: ← slide 6; ← slide 23; daftar lampiran
Praktik di industri
Nemov (2018) melaporkan kendali inventori refrigeran campuran di kilang LNG Sakhalin dengan multivariable model-predictive control yang mengatur make-up tiap komponen.
Hasilnya
Data satu bulan setelah commissioning menunjukkan bahwa komposisi berada di dalam jendela target selama sekitar 98,5% waktu kerja pengendali, dengan lebar jendela rata-rata ±0,3 mol%.
Perbedaannya
Sakhalin mengatur inventori komponen dengan MPC, sedangkan proyek ini memakai kendali rasio make-up. Contoh ini menunjukkan bahwa komposisi dapat diatur saat kilang beroperasi.
[Gambar: Kutipan halaman: Nemov (2018), Gambar 8]
[33] Nemov (2018), Gambar 8 Buka sumber
Tautan: https://gasprocessingnews.com/articles/2018/10/optimal-control-of-mixed-refrigerant-composition-at-sakhalin-lng-plant
[Gambar: Kutipan halaman: Nemov (2018), bagian hasil penerapan]
[33] Nemov (2018), bagian hasil penerapan Buka sumber
Tautan: https://gasprocessingnews.com/articles/2018/10/optimal-control-of-mixed-refrigerant-composition-at-sakhalin-lng-plant
Sumber: [33]

## Slide 71: Keterangan mengenai besar noise dan jumlah pengukuran
Lampiran U (1/2)
Kembali: ← slide 2; ← slide 8; daftar lampiran
Studi yang paling dekat
Verheyleweghen dan Jäschke menerapkan SOC pada kilang LNG dengan siklus pendingin bertingkat, dalam bentuk simulasi dengan refrigeran komponen murni.
Besar noise ditetapkan
Noise semua pengukuran suhu ditetapkan 1 °C, dan nilai yang sama dipakai pada hitungan noise acuan di Lampiran V.
Jumlah pengukuran dipilih
Dari 49 calon pengukuran, dipilih delapan sebagai kompromi antara kerugian rata-rata dan biaya atau kerumitan. Proyek ini memakai semua 17, karena himpunan kecil terbaiknya ikut berubah bersama noise (Lampiran V).
[Gambar: Kutipan halaman: Verheyleweghen dan Jäschke, naskah pracetak, hlm. 20]
[24] Verheyleweghen dan Jäschke, naskah pracetak, hlm. 20 Buka sumber
Tautan: https://jaschke.folk.ntnu.no/preprints/2019/Verheyleweghen_LNG_JPC_SpecialIssueEnergyEfficiency/paper.pdf#page=20
[Gambar: Kutipan halaman: Verheyleweghen dan Jäschke, naskah pracetak, hlm. 20]
[24] Verheyleweghen dan Jäschke, naskah pracetak, hlm. 20 Buka sumber
Tautan: https://jaschke.folk.ntnu.no/preprints/2019/Verheyleweghen_LNG_JPC_SpecialIssueEnergyEfficiency/paper.pdf#page=20
Sumber: [24] naskah pracetak hlm. 20

## Slide 72: Keterangan mengenai kurva kerugian pada studi LNG
Lampiran U (2/2)
Kembali: ← slide 2; ← slide 8; daftar lampiran
Isi grafik
Sumbu mendatar adalah jumlah pengukuran, sedangkan sumbu tegak adalah kerugian rata-rata. Kurvanya turun tajam di awal, lalu mendatar.
Persamaan dengan hasil kami
Kurva pada slide 8 juga turun tajam lalu mendatar. Bedanya, kurva studi itu menekuk di sekitar tiga pengukuran, sedangkan kurva kami di sekitar enam.
Yang tidak dapat dibandingkan
Besar kerugiannya tidak dapat dibandingkan, karena kilang, refrigeran, dan satuannya berbeda.
[Gambar: Kutipan halaman: Verheyleweghen dan Jäschke, naskah pracetak, hlm. 21, Gambar 6]
[24] Verheyleweghen dan Jäschke, naskah pracetak, hlm. 21, Gambar 6 Buka sumber
Tautan: https://jaschke.folk.ntnu.no/preprints/2019/Verheyleweghen_LNG_JPC_SpecialIssueEnergyEfficiency/paper.pdf#page=21
Sumber: [24] naskah pracetak hlm. 21

## Slide 73: Rincian pemilihan 17 pengukuran
Lampiran V
Kembali: ← slide 8; daftar lampiran

| Kelompok | Pengukuran | Jumlah |
|---|---|---|
| Suhu gas | gas alam setelah penukar PR tekanan menengah, PR tekanan rendah, dan LR (Tng1–Tng3) | 3 |
| Tekanan | PR menengah dan rendah; LR tinggi dan rendah; SR tinggi, menengah, dan rendah | 7 |
| Laju alir | PR1, PR2, LR, dan SR | 4 |
| Suhu kompresor | campuran antartingkat PR, keluaran LR, keluaran SR1 | 3 |

| Jumlah | Terbaik, noise studi LNG | Terbaik, noise transmitter |
|---|---|---|
| 4 | Tng3, campuran PR, keluaran LR, keluaran SR1 | LR tinggi, LR rendah, SR menengah, campuran PR |
| 6 | 4 laju alir, campuran PR, keluaran SR1 | 5 tekanan, laju alir PR1 |

Seluruh kombinasi 4 sampai 17 pengukuran dihitung, dan himpunan terbaiknya berbeda untuk tiap besar noise. Dengan 17 pengukuran, matriks H menyesuaikan bobot; tekanan tinggi SR, misalnya, berbobot nol.
Batas analisis: kerugian rata-rata lokal di sekitar titik nominal. Angka 17 bukan jumlah minimum. Ke-17 pengukuran dikirim lewat D1, terpisah dari empat saluran analog.
Kerugian rata-rata himpunan terbaik (skala logaritma)
[Grafik, x: y]
- noise studi LNG (suhu 1 °C): 4: 18.85; 5: 7.99; 6: 4.36; 7: 3.43; 8: 2.96; 9: 2.64; 10: 2.45; 11: 2.3; 12: 2.24; 13: 2.2; 14: 2.19; 15: 2.17; 16: 2.16; 17: 2.16
- noise sekelas transmitter industri: 4: 6.191; 5: 2.453; 6: 0.245; 7: 0.211; 8: 0.199; 9: 0.188; 10: 0.184; 11: 0.182; 12: 0.18; 13: 0.179; 14: 0.178; 15: 0.178; 16: 0.178; 17: 0.178
Kerugiannya 4,36 dan 0,25 USD/jam untuk 6 pengukuran, sedangkan untuk 17 pengukuran 2,16 dan 0,18 USD/jam. Tanpa laju alir SR, kerugian pada noise studi LNG naik menjadi 7,61 USD/jam.
Sumber: simulasi model proses pada titik nominal; metode [2], [4]; noise suhu 1 °C dari [24]

## Slide 74: Keterangan mengenai self-optimizing control
Lampiran W (1/2)
Kembali: ← slide 2; ← slide 5; ← slide 8; daftar lampiran
Definisi
SOC tercapai bila setpoint yang konstan memberi kerugian yang masih dapat diterima, tanpa optimasi ulang saat gangguan terjadi.
Dari pengukuran ke variabel c
Semua pengukuran digabung menjadi c = Hy. Alstad dkk. (2009) memberi rumus H yang menekan kerugian akibat gangguan dan error pengukuran sekaligus (persamaan 31), dan rumus itulah yang kami pakai.
Pada alat uji
H berukuran 4 × 17, dan board pengendali menghitung c tiap 1 s, lalu PI menjaganya pada cs.
[Gambar: Kutipan halaman: Skogestad (2000), hlm. 488]
[1] Skogestad (2000), hlm. 488 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2000/self1/self1.pdf#page=2
[Gambar: Kutipan halaman: Alstad, Skogestad, dan Hori (2009), hlm. 142, Teorema 1]
[4] Alstad, Skogestad, dan Hori (2009), hlm. 142, Teorema 1 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2009/alstad_extended_nullspace_jpc/JJPC852.pdf#page=5
Sumber: [1] hlm. 488; [4] hlm. 142

## Slide 75: Keterangan mengenai perhitungan kerugian
Lampiran W (2/2)
Kembali: ← slide 2; ← slide 5; ← slide 8; daftar lampiran
Metode lokal eksak
Halvorsen dkk. (2003) menghitung kerugian dari dua sumber: gangguan (Md) dan error implementasi (Mn). Keduanya masuk ke matriks M.
Dua ukuran kerugian
Makalah memberi kerugian terburuk, yaitu ½ σ̄(M)². Grafik di Lampiran V memakai kerugian rata-rata, yaitu ½ jumlah kuadrat elemen M, dengan anggapan gangguan dan noise berdistribusi normal.
Batasnya
Perhitungan ini berlaku di sekitar titik operasi. Angka 0,65; 281,4; dan 417,2 USD/jam pada slide 23 dihitung dengan model nonlinier penuh.
[Gambar: Kutipan halaman: Halvorsen dkk. (2003), hlm. 3279, pers. 38–42]
[2] Halvorsen dkk. (2003), hlm. 3279, pers. 38–42 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2003/self2/ie020833t.pdf#page=7
[Gambar: Kutipan halaman: Halvorsen dkk. (2003), hlm. 3279, subbab 5.1]
[2] Halvorsen dkk. (2003), hlm. 3279, subbab 5.1 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2003/self2/ie020833t.pdf#page=7
Sumber: [2] hlm. 3279; kerugian rata-rata [24]

## Slide 76: Rincian pasangan kendali lapisan c = Hy
Lampiran X (1/2)
Kembali: ← slide 8; ← slide 24; daftar lampiran

| Variabel | Pengukuran wakil | Perintah | RGA |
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

Cara membaca
RGA tabel kiri dihitung setelah lima loop PI bekerja dan tiga batas dijaga. H diskalakan sehingga hasil kali H dan gain pengukuran sama dengan matriks identitas. Akibatnya, gain steady state tiap c sama dengan gain pengukuran wakilnya, sehingga RGA ini juga berlaku untuk c di titik nominal.
Bila pasangan c2 dan c3 ditukar, RGA-nya turun menjadi 0,48 dan 0,20. Nilai 0,52 tetap menandakan interaksi, karena keduanya memakai dua kompresor pada siklus PR yang sama.
Indeks Niederlinski bernilai 1,93 untuk c dan 1,67 untuk PI. Nilai positif adalah syarat perlu yang diturunkan untuk proses stabil; besarnya bukan ukuran kestabilan (Lampiran AI).
Verifikasi di B400: kestabilan tiap lapisan diperiksa di model dinamik, lalu setiap pasangan diuji satu per satu dengan uji step, dimulai dari c4, karena perintahnya setpoint tekanan. Setelah itu, c2 dan c3 dijalankan bersama untuk memeriksa interaksinya.
Bila interaksinya terlalu besar: kedua loop dibuat berbeda kecepatan, atau perintah PR1 dan PR2 dihitung bersama dengan matriks decoupling.
Sumber: analisis steady state model proses pada titik nominal daerah R1; aturan RGA dan indeks Niederlinski dari [12]

## Slide 77: Keterangan mengenai lapisan kendali
Lampiran X (2/2)
Kembali: ← slide 8; ← slide 24; daftar lampiran
Susunan bertingkat
Skogestad (2004) membagi kendali pabrik menurut skala waktu. Lapisan atas mengubah setpoint, sedangkan lapisan bawah menjaga proses di setpoint itu.
Posisi struktur yang diuji
Lapisan c = Hy bekerja tiap 1 s sebagai kendali supervisory, sedangkan lima loop PI bekerja tiap 100 ms sebagai kendali regulatory. Tiga loop tekanan yang paling cepat berada di board kilang.
Alasan pemisahan
Lapisan atas disetel lebih lambat daripada loop di bawahnya agar tidak saling mengganggu. Skogestad (2023) menganjurkan konstanta waktu loop tertutup lapisan atas 4 sampai 10 kali lapisan bawah. Periode 1 s dan 100 ms hanya jadwal hitung, sehingga jarak konstanta waktunya diukur di B400.
[Gambar: Kutipan halaman: Skogestad (2004), hlm. 220, Gambar 1]
[3] Skogestad (2004), hlm. 220, Gambar 1 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2004/control_structure_design_cce/cce04_skogestad.pdf#page=2
[Gambar: Kutipan halaman: Skogestad (2023), hlm. 9]
[13] Skogestad (2023), hlm. 9 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2023/skogestad-advanced-regulatory-control_arc/Skogestad-Advanced-control-elements-JARAP-2023.pdf#page=9
Sumber: [3] hlm. 220; [13] hlm. 9

## Slide 78: Keterangan mengenai daerah batas aktif
Lampiran Y (1/2)
Kembali: ← slide 8; ← slide 24; daftar lampiran
Batas aktif dapat berubah
Jacobsen dan Skogestad (2011) menegaskan bahwa batas aktif perlu diketahui sebagai fungsi gangguan. Bila variabel yang dikendalikan menjadi batas di daerah sebelah, struktur kendalinya mungkin harus diganti.
Peta daerah
Gambar 6 pada makalah itu membagi ruang gangguan menjadi beberapa daerah dengan batas aktif yang berbeda.
Pada proyek ini
Dari 33 kasus gangguan, 20 kasus berada di daerah R1 dan 3 kasus di R2, dengan susunan fasa dianggap tetap. Sepuluh kasus tidak diklasifikasikan karena tidak punya acuan pada perhitungan ini.
[Gambar: Kutipan halaman: Jacobsen dan Skogestad (2011), hlm. 11226]
[5] Jacobsen dan Skogestad (2011), hlm. 11226 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2011/jacobsen_active-constraints-part1/ie2012196.pdf
[Gambar: Kutipan halaman: Jacobsen dan Skogestad (2011), hlm. 11232]
[5] Jacobsen dan Skogestad (2011), hlm. 11232 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2011/jacobsen_active-constraints-part1/ie2012196.pdf#page=7
Sumber: [5] hlm. 11226 dan 11232

## Slide 79: Rincian rancangan perpindahan daerah operasi
Lampiran Y (2/2)
Kembali: ← slide 8; ← slide 24; daftar lampiran

| Unsur | Rancangan | Verifikasi |
|---|---|---|
| Pemicu | laju gas umpan dibandingkan dengan garis batas yang bergantung pada suhu air laut; letak garisnya dicari dengan optimasi ulang di model proses | B400, simulasi |
| Anti bolak-balik | ambang masuk dan ambang keluar berbeda, dengan celah lebih lebar dari noise puncak ke puncak; tiga sampel berturut-turut harus memenuhi syarat | T-S17 |
| Waktu pindah | dihitung dari sampel pertama yang memenuhi syarat sampai perintah baru keluar: 2 s konfirmasi ditambah waktu eksekusi, batas 3 s | T-S16 |
| Perpindahan mulus | tiap daerah punya H dan cs sendiri; integrator PI dihitung ulang agar perintah tidak melonjak; T-S18 hanya mencakup AUTO dan MANUAL | lonjakan dibaca dari log T-S16, batas 1% rentang seperti S18 |
| Data tidak valid | alat tetap di daerah terakhir, lalu masuk BACKUP | T-S06 |

Perlunya daerah R2
Pada tiga kasus R2, batas tambahannya berasal dari susunan fasa yang dianggap tetap di model. Bila susunan fasanya dihitung ulang, batas aktifnya kembali sama dengan R1, dan biayanya berbeda kurang dari 0,2 USD/jam.
Jeda sampling: bila kondisi berubah tepat sesudah sebuah sampel, sampel pertama yang memenuhi syarat baru datang hampir 1 s kemudian. Dihitung dari perubahan fisiknya, perpindahan memerlukan 2 sampai 3 s ditambah waktu eksekusi. Kedua waktu dicatat di log.
Urutan kerja di B400: pertama, pastikan apakah satu matriks H cukup untuk seluruh rentang uji. Bila cukup, fungsi pindah daerah diuji dengan dua konfigurasi buatan untuk memeriksa logika perangkat, bukan manfaat ekonominya.
Letak R2: ketiga kasusnya muncul pada laju gas −3% dan air laut +3 K, di luar rentang uji S44 (100–103%).
Sumber: rancangan sistem kendali; daerah R1 dan R2 dari simulasi model proses; dasar pustaka di Lampiran AI

## Slide 80: Rincian perbandingan metode kendali
Lampiran Z (1/3)
Kembali: ← slide 5; daftar lampiran

| Metode | Cara kerja | Kekuatan | Keterbatasan untuk proyek ini | Rujukan |
|---|---|---|---|---|
| Tabel setpoint | setpoint dibaca dari tabel menurut gangguan yang terukur | sederhana; optimasi selesai sebelum operasi | tidak merespons perubahan di luar indeks tabel, misalnya komposisi gas | [16] |
| SOC | gabungan pengukuran dijaga konstan | hitungan berat selesai sebelum operasi | berlaku di sekitar titik rancangan, selama batas aktifnya sama | [1], [9] |
| RTO | model dicocokkan dengan data, lalu setpoint dihitung ulang | mendekati optimum bila modelnya cocok | menunggu steady state; model harus terus dipelihara | [8], [3] |
| Feedback RTO | kondisi optimum dikejar lewat umpan balik | tidak perlu menyelesaikan optimasi berulang | memerlukan estimasi gradien selama operasi, dengan atau tanpa model | [8] |
| MPC | perintah dihitung dari prediksi beberapa saat ke depan | menangani interaksi dan batas yang berubah | memerlukan model dinamik dan optimasi di tiap siklus | [3] |
| Economic MPC | biaya langsung menjadi tujuan MPC | kendali dan optimasi menyatu | model dinamiknya harus akurat di beberapa skala waktu; menurut survei 2017 jarang dipakai | [9] |
| Reinforcement learning | aturan kendali dipelajari dari data atau simulasi | tidak memerlukan rumus kendali | memerlukan data sangat banyak; keamanan saat belajar menjadi masalah | [10] |

Alasan memilih SOC: H dihitung sebelum operasi, sehingga ESP32 cukup mengalikan matriks 4 × 17 dan menjalankan PI. Waktu eksekusi dan jitter-nya diukur di board (S03, S05). MPC tetap menjadi pembanding yang wajar bila batas aktif sering berubah.
Dalam pengelompokan [8], SOC juga termasuk optimasi lewat umpan balik; modelnya hanya dipakai sebelum operasi.
Sumber: sintesis tim dari pustaka pada kolom Rujukan; halaman aslinya ada di dua slide berikutnya

## Slide 81: Keterangan mengenai real-time optimization
Lampiran Z (2/3)
Kembali: ← slide 5; daftar lampiran
Salah satu kendala RTO
Krishnamoorthy dan Skogestad (2022), dengan mengutip Darby dkk. (2011), menyebut waktu tunggu steady state sebagai salah satu pembatas mendasar RTO.
Kondisi tanpa RTO
Skogestad (2004): bila batas aktif tidak berubah dan variabel self-optimizing yang baik ditemukan, manfaat RTO kecil.
Syaratnya
Kesimpulan kedua hanya berlaku bila batas aktifnya tetap. Karena itu, perpindahan daerah diperiksa terpisah (Lampiran Y).
[Gambar: Kutipan halaman: Krishnamoorthy dan Skogestad (2022), hlm. 2]
[8] Krishnamoorthy dan Skogestad (2022), hlm. 2 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2022/krishnamoorthy_cce_2022_rto-as-feedback-review/RTO-as-feedback-control-review-2022.pdf
[Gambar: Kutipan halaman: Krishnamoorthy dan Skogestad (2022), hlm. 2, Gambar 1]
[8] Krishnamoorthy dan Skogestad (2022), hlm. 2, Gambar 1 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2022/krishnamoorthy_cce_2022_rto-as-feedback-review/RTO-as-feedback-control-review-2022.pdf
[Gambar: Kutipan halaman: Skogestad (2004), hlm. 230]
[3] Skogestad (2004), hlm. 230 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2004/control_structure_design_cce/cce04_skogestad.pdf#page=12
Sumber: [8] hlm. 2; [3] hlm. 230

## Slide 82: Keterangan mengenai MPC dan reinforcement learning
Lampiran Z (3/3)
Kembali: ← slide 5; daftar lampiran
MPC
Skogestad (2004) menganjurkan pengendali multivariabel seperti MPC bila batas aktifnya dapat berubah, dan itulah keunggulan MPC atas SOC.
Economic MPC
Biaya selama transien ikut dioptimalkan. Jäschke dkk. (2017) mencatat metode ini jarang dipakai karena modelnya harus akurat di beberapa skala waktu. Di proyek ini, dinamika modelnya masih perlu disesuaikan (Lampiran AC).
Reinforcement learning
Devarakonda dkk. (2025) menyebut kebutuhan data yang besar sebagai tantangan yang diakui luas. Dengan mengutip Swan dkk., mereka juga menyebut risiko keamanan saat melatih di proses nyata.
[Gambar: Kutipan halaman: Skogestad (2004), hlm. 229]
[3] Skogestad (2004), hlm. 229 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2004/control_structure_design_cce/cce04_skogestad.pdf#page=11
[Gambar: Kutipan halaman: Jäschke dkk. (2017), hlm. 4 berkas artikel]
[9] Jäschke dkk. (2017), hlm. 4 berkas artikel Buka sumber
Tautan: https://doi.org/10.1016/j.arcontrol.2017.03.001
[Gambar: Kutipan halaman: Devarakonda dkk. (2025), subbab 5.2]
[10] Devarakonda dkk. (2025), subbab 5.2 Buka sumber
Tautan: https://www.mdpi.com/2227-9717/13/6/1791
Sumber: [3] hlm. 229; [9] hlm. 4 pada berkas artikel; [10] subbab 5.2

## Slide 83: Keterangan mengenai aturan penyetelan PI
Lampiran AA
Kembali: ← slide 8; ← slide 17; daftar lampiran
Aturan SIMC
Parameter PI dihitung dari gain k, konstanta waktu τ₁, dan waktu tunda θ. Satu-satunya parameter yang dipilih sendiri adalah τc, yaitu kecepatan respons yang diinginkan.
Pilihan τc
Skogestad (2003) menganjurkan τc = θ sebagai kompromi antara respons cepat dan ketahanan terhadap error model.
Pada alat uji
Waktu tunda rantai sinyal ikut dihitung: θeff = θ + 0,13 s. Dengan begitu, penyetelan sudah memperhitungkan filter, ADC, dan periode scan. Rentang τ dan θ ada di Lampiran A.
[Gambar: Kutipan halaman: Skogestad (2003), hlm. 296, persamaan 23–25]
[6] Skogestad (2003), hlm. 296, persamaan 23–25 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2003/tuningPID/finalpaper.pdf#page=6
[Gambar: Kutipan halaman: Skogestad (2003), hlm. 296]
[6] Skogestad (2003), hlm. 296 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2003/tuningPID/finalpaper.pdf#page=6
Sumber: [6] hlm. 296

## Slide 84: Rincian respons suhu LNG pada simulasi
Lampiran AB (1/2)
Kembali: ← slide 19; daftar lampiran
[Grafik, x: y]
- setpoint turun 1 K: -10: -155.4; -4: -155.4; 2: -155.41; 8: -155.64; 14: -156.04; 20: -156.28; 26: -156.36; 32: -156.37; 38: -156.36; 44: -156.34; 50: -156.33; 56: -156.33; 62: -156.33; 68: -156.33; 74: -156.33; 80: -156.34; 86: -156.34; 92: -156.35; 98: -156.36; 104: -156.36; 110: -156.37; 116: -156.38 (22 dari 65 titik)
- gas umpan naik 3%: -10: -155.4; -4: -155.4; 2: -155.36; 8: -155.31; 14: -155.27; 20: -155.25; 26: -155.25; 32: -155.27; 38: -155.29; 44: -155.3; 50: -155.32; 56: -155.33; 62: -155.34; 68: -155.34; 74: -155.35; 80: -155.35; 86: -155.36; 92: -155.36; 98: -155.37; 104: -155.37; 110: -155.38; 116: -155.38 (22 dari 65 titik)
[Grafik, x: y]
- ekor respons setpoint turun 1 K: 60: -156.33; 86: -156.34; 112: -156.37; 138: -156.4; 164: -156.41; 190: -156.42; 216: -156.43; 242: -156.43; 268: -156.42; 294: -156.42; 320: -156.42; 346: -156.42; 372: -156.41; 398: -156.41; 424: -156.41; 450: -156.41; 476: -156.41; 502: -156.41; 528: -156.41; 554: -156.41; 580: -156.41 (21 dari 270 titik)
- pita ±2% (±0,02 K): 60: -156.38; 600: -156.38
- batas bawah pita: 60: -156.42; 600: -156.42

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

Penyetelan awal: Kc = 4 MW/K, τI = 12 s, perintah daya kompresor SR1, laju perubahan dibatasi. Nilai SIMC dihitung setelah konstanta waktu model disesuaikan di B400.
Arti hasil: suhu LNG mencapai setpoint, tetapi perlu waktu lama untuk benar-benar mendatar, sehingga pengendali disetel ulang di B400. Pada B500, S15 membandingkan settling time alat dengan simulasi acuan yang disetel sama.
Batas: satu loop, tanpa noise saluran analog. Grafik bawah memperbesar detik ke-60 sampai ke-600.
Sumber: simulasi model kilang di alat uji, satu loop suhu LNG, tanpa perangkat keras

## Slide 85: Keterangan mengenai respons kilang LNG skala kecil
Lampiran AB (2/2)
Kembali: ← slide 19; daftar lampiran
Pembanding dari pustaka
He dan Ju (2016) menyimulasikan kilang LNG kecil dengan refrigeran campuran. Gangguannya antara lain suhu, komposisi, tekanan, dan laju gas alam, serta suhu pendingin.
Temuannya
Suhu LNG kembali ke setpoint dalam beberapa menit. Waktunya tidak dibandingkan langsung dengan alat uji, karena skala kilangnya berbeda dan konstanta waktu model dinamik masih disesuaikan.
Cara memeriksa model dinamik
Hasil dinamiknya dibandingkan dengan simulasi steady state. Cara yang sama dipakai di proyek ini (Lampiran AC).
[Gambar: Kutipan halaman: He dan Ju (2016), abstrak]
[32] He dan Ju (2016), abstrak Buka sumber
Tautan: https://doi.org/10.1016/j.energy.2016.01.001
[Gambar: Kutipan halaman: He dan Ju (2016), kutipan pada halaman artikel]
[32] He dan Ju (2016), kutipan pada halaman artikel Buka sumber
Tautan: https://doi.org/10.1016/j.energy.2016.01.001
Sumber: [32], abstrak dan kutipan pada halaman artikel

## Slide 86: Rincian pemeriksaan model proses
Lampiran AC (1/3)
Kembali: ← slide 4; ← slide 7; ← slide 22; ← slide 23; daftar lampiran

| Pemeriksaan | Hasil | Kesimpulan |
|---|---|---|
| Neraca energi seluruh kilang | selisih 0,29 kW dari 270 MW kalor yang dibuang | terpenuhi |
| Hitung ulang dengan program terpisah | selisih daya total 0,13 kW dari 139,52 MW | terpenuhi |
| Optimasi dari 30 titik awal acak | 30 dari 30 menuju optimum yang sama | optimum konsisten |
| Sifat fluida terhadap GERG-2008 | entalpi pendinginan gas umpan −0,9%; entalpi refrigeran −1,1 sampai +5,7%; densitas cairan sampai +12% | entalpi cukup dekat; densitas cairan tidak dipakai untuk menghitung biaya |
| Siklus dua tingkat dari tesis NTNU | COP 1,3419 dan 1,6290; tesis: 1,342 dan 1,629 | cocok |
| Kasus MFC Jensen dan Skogestad (2006) | 10,55 MW dan 11,16 MW; makalah: 10,896 MW. Hitungan 10,55 MW memuat persilangan suhu, sehingga tidak layak secara fisik | belum memenuhi batas 1%: selisih −3,2% dan +2,4% |
| Model dinamik terhadap model proses | suhu LNG berselisih ≤ 0,18 K dan biaya ≤ 0,28% pada 11 titik optimum dengan geometri tetap | memadai untuk steady state |

Yang tidak tersedia: data operasi kilang, sehingga model tidak dikalibrasi terhadap pengukuran di lapangan. Alat uji membandingkan dua uji pada model yang sama. Cara ini mengurangi pengaruh kesalahan yang sama, tetapi dinamika model tetap memengaruhi dampak delay dan noise.
Pekerjaan B400: lima loop di model dinamik merespons 6 sampai 67 kali lebih cepat daripada model proses. Konstanta waktu kedelapan loop disesuaikan dan diperiksa lebih dulu (S38), sebelum pengendali disetel. Kasus MFC dihitung ulang dengan basis feed, komposisi, dan efisiensi yang disamakan.
Sumber: simulasi model proses; pembanding [25] hlm. 46, [22]; persamaan keadaan GERG-2008

## Slide 87: Keterangan mengenai acuan pemeriksaan model
Lampiran AC (2/3)
Kembali: ← slide 7; ← slide 23; daftar lampiran
Angka pembanding
Tesis Verheyleweghen (2015) mencantumkan COP 1,342 untuk operasi nominal dan 1,629 untuk COP maksimum. Program kami menghitung ulang siklus yang sama dan memperoleh 1,3419 dan 1,6290.
Penilaian ahli
Sargent (2015) menjelaskan face validation, yaitu penilaian ahli atas model konseptual. Cara ini direncanakan untuk melengkapi pemeriksaan angka.
[Gambar: Kutipan halaman: Verheyleweghen (2015), persamaan 3.45 dan 3.46]
[25] Verheyleweghen (2015), persamaan 3.45 dan 3.46 Buka sumber
Tautan: https://jaschke.folk.ntnu.no/Masters/MasterTheses/2015/Verheyleweghen/masterVerheyleveghen.pdf#page=66
[Gambar: Kutipan halaman: Sargent (2015), hlm. 1734]
[21] Sargent (2015), hlm. 1734 Buka sumber
Tautan: https://www.informs-sim.org/wsc15papers/182.pdf
Sumber: [25] hlm. 46; [21] hlm. 1734

## Slide 88: Keterangan mengenai data ukur pada unit LNG kecil
Lampiran AC (3/3)
Kembali: ← slide 7; ← slide 23; daftar lampiran
Contoh bila data tersedia
Nekså dkk. (2010) membandingkan simulasi dengan pengukuran pada Mini-LNG, unit pencairan ulang gas, dan gambarnya dimuat kembali oleh Leguizamón Robayo (2016).
Unitnya pernah diuji
Abstrak Nekså dkk. menyebut pengujian di laboratorium dan skala penuh, dengan kapasitas sekitar 20 ton LNG per hari.
Pelajaran untuk proyek ini
Pemeriksaan serupa memerlukan data suhu, tekanan, dan laju alir di titik yang sama, sedangkan data seperti itu tidak dipublikasikan untuk Hammerfest.
[Gambar: Kutipan halaman: Leguizamón Robayo (2016), Gambar 5.1, mengutip Nekså dkk. (2010)]
[30] Leguizamón Robayo (2016), Gambar 5.1, mengutip Nekså dkk. (2010) Buka sumber
Tautan: https://skoge.folk.ntnu.no/diplom/diplom16/leguizamon/Thesis.pdf#page=60
[Gambar: Kutipan halaman: Nekså dkk. (2010), abstrak]
[31] Nekså dkk. (2010), abstrak Buka sumber
Tautan: https://doi.org/10.1016/j.jngse.2010.05.001
Sumber: [30] Gambar 5.1; [31] abstrak

## Slide 89: Keterangan mengenai data publik kilang Hammerfest
Lampiran AD (1/2)
Kembali: ← slide 4; ← slide 7; ← slide 12; daftar lampiran
Data yang dipublikasikan pemasok
Linde merancang proses MFC di kilang ini. Brosurnya mencantumkan kapasitas 4,3 juta ton LNG per tahun, pendinginan langsung dengan air laut, dan konsumsi energi 243 kWh per ton LNG.
Pemakaiannya
Angka-angka ini dipakai untuk memeriksa skala model proses, bukan untuk kalibrasi. Daya poros hasil simulasi adalah 139,52 MW untuk tiga siklus pendingin.
Batasnya
Brosur tidak memuat suhu, tekanan, atau laju alir tiap aliran.
[Gambar: Kutipan halaman: Linde Engineering, brosur LNG Technology, hlm. 12]
[26] Linde Engineering, brosur LNG Technology, hlm. 12 Buka sumber
Tautan: https://assets.linde.com/-/media/global/engineering/engineering/home/about/locations/linde-engineering-hangzhou/lng-technology.pdf#page=12
Sumber: [26] hlm. 12

## Slide 90: Keterangan mengenai air laut pendingin
Lampiran AD (2/2)
Kembali: ← slide 7; ← slide 12; daftar lampiran
Asal air pendingin
Air laut diambil dari kedalaman 80 m di dekat Melkøya melalui terowongan.
Suhunya
Rian dkk. (2006) memakai 4 °C, yang disebut hampir tetap sepanjang tahun pada kedalaman 50–100 m.
Skenario uji 6–9 °C
Rentang S43 adalah skenario uji, bukan catatan musiman, dan batas bawahnya mengikuti titik yang punya optimum acuan di model proses. Perubahan suhu di kilang dapat lebih kecil dari rentang ini.
[Gambar: Kutipan halaman: Neby, NFF Publication 16, hlm. 107]
[27] Neby, NFF Publication 16, hlm. 107 Buka sumber
Tautan: https://nff.no/wp-content/uploads/sites/2/2020/04/Publication-16.pdf#page=109
[Gambar: Kutipan halaman: Neby, NFF Publication 16, hlm. 107]
[27] Neby, NFF Publication 16, hlm. 107 Buka sumber
Tautan: https://nff.no/wp-content/uploads/sites/2/2020/04/Publication-16.pdf#page=109
[Gambar: Kutipan halaman: Rian dkk. (2006), hlm. 4]
[28] Rian dkk. (2006), hlm. 4 Buka sumber
Tautan: https://ivarse.folk.ntnu.no/ECOS%202006_rian_lie_ertesvag.pdf#page=4
Sumber: [27] hlm. 107; [28] hlm. 4

## Slide 91: Rincian asal angka latar
Lampiran AE
Kembali: ← slide 23; daftar lampiran

| Angka | Nilai | Asal | Pengaruh pada biaya |
|---|---|---|---|
| Kapasitas kilang | 4,3 juta ton per tahun | brosur Linde [26] hlm. 12 | menentukan laju gas umpan |
| Daya motor PR, LR, SR | 65, 32, 65 MW | data pemasok motor [29] | motor LR mencapai batasnya |
| Daya poros nominal | 139,52 MW | simulasi model proses | menentukan J* |
| Harga gas bahan bakar | 9 USD/MMBtu | ditetapkan untuk perhitungan; pembanding di Lampiran AO | naik 1 USD/MMBtu: +1.296 USD/jam |
| Harga emisi CO₂ | 86,69 EUR/ton; kurs 1,10 USD/EUR | ditetapkan untuk perhitungan; pembanding di Lampiran AO | naik 1 EUR/ton: +75,6 USD/jam |
| Waktu operasi | 8.000 jam per tahun | patokan perhitungan tahunan | sebanding dengan hasil tahunan |
| Laju gas umpan | ±3% dari nominal | pilihan tim untuk himpunan gangguan | menentukan kasus terburuk |
| Suhu air laut | 6–9 °C | skenario uji (Lampiran AD) | menentukan kasus terburuk |
| Error pengukuran TLNG | 0,4 K dan 0,6 K | dua tingkat untuk analisis sensitivitas | 281,4 dan 417,2 USD/jam |

Harga bahan bakar dan emisi memengaruhi besar biaya dalam USD, tetapi tidak menentukan kelulusan alat uji. Karena itu, kerugian ekonomi tidak dijadikan spesifikasi (slide 9).
Sumber: lihat kolom Asal

## Slide 92: Keterangan mengenai instrumen ukur kompresor
Lampiran AF
Kembali: ← slide 8; daftar lampiran
Contoh instrumen bawaan
Manual kompresor ulir Copeland menyebut empat transduser tekanan dan empat pembacaan suhu untuk pengendalinya, termasuk tekanan dan suhu di sisi isap dan sisi keluar.
Kaitannya dengan 17 pengukuran
Tujuh tekanan dan tiga suhu kompresor di Lampiran V termasuk jenis yang sama. Pengukuran ini lazim ada untuk kendali dan proteksi kompresor, sehingga sepuluh pengukuran ini tidak menuntut jenis sensor baru. Empat laju alir diperiksa terpisah.
Batasnya
Manual ini untuk kompresor ulir tunggal, sedangkan daftar instrumen kompresor kilang Hammerfest tidak dipublikasikan.
[Gambar: Kutipan halaman: Copeland 35391SB, hlm. 3–9]
[34] Copeland 35391SB, hlm. 3–9 Buka sumber
Tautan: https://media.copeland.com/26f8f8d5-c9cf-41d5-badb-b16b0108b943/VILTER%20VSG%20VSSG%20Single%20Screw%20Bare%20Shaft%20Compressor%20Manual%20%28Version%200.9%29.pdf#page=33
[Gambar: Kutipan halaman: Copeland 35391SB, hlm. 3–9]
[34] Copeland 35391SB, hlm. 3–9 Buka sumber
Tautan: https://media.copeland.com/26f8f8d5-c9cf-41d5-badb-b16b0108b943/VILTER%20VSG%20VSSG%20Single%20Screw%20Bare%20Shaft%20Compressor%20Manual%20%28Version%200.9%29.pdf#page=33
Yang tidak dinyatakan manual
Manual tidak mencantumkan akurasi sensornya. Batas S07 adalah nilai rancangan, dan perkiraan errornya dihitung dari datasheet komponen alat uji.
Sumber: [34] hlm. 3–9

## Slide 93: Keterangan mengenai HIL pada sistem pendingin besar
Lampiran AG (1/4)
Kembali: ← slide 6; daftar lampiran
Kasus yang paling mirip
Li dkk. (2025) membuat alat uji HIL untuk refrigerator helium skala besar, dengan proses yang disimulasikan dan PLC sungguhan sebagai pengendalinya.
Kesamaan susunan
Model proses, antarmuka I/O fisik, dan pengendali fisik terhubung dalam satu loop, dan susunan ini sama dengan arsitektur A3 pada slide 13.
Perbedaan
Li dkk. memakai PLC dan perangkat National Instruments, sedangkan alat uji ini memakai dua embedded board.
[Gambar: Kutipan halaman: Li dkk. (2025), hlm. 4, Gambar 2]
[19] Li dkk. (2025), hlm. 4, Gambar 2 Buka sumber
Tautan: https://doi.org/10.1088/1757-899x/1327/1/012010
[Gambar: Kutipan halaman: Li dkk. (2025), hlm. 5, Gambar 3]
[19] Li dkk. (2025), hlm. 5, Gambar 3 Buka sumber
Tautan: https://doi.org/10.1088/1757-899x/1327/1/012010
Sumber: [19] hlm. 4–5

## Slide 94: Keterangan mengenai selisih simulasi dan HIL
Lampiran AG (2/4)
Kembali: ← slide 6; daftar lampiran
Isi pengujian
Haggag dkk. (2023) menguji kendali pendingin udara dengan dua pengendali yang saling terhubung, yaitu satu menjalankan model dan satu lagi menjalankan logika kendali.
Hasil yang relevan
Suhu ruang pada HIL sedikit berbeda dari simulasi. Menurut penulis, penyebabnya adalah solver numerik yang berbeda dan keterbatasan perangkat lunak, dan model di HIL juga lebih sederhana.
Pada alat uji ini
Selisih HIL dan simulasi belum tentu berasal dari sinyal fisik. Karena itu, pembanding utamanya adalah uji tanpa gangguan di perangkat yang sama (slide 39).
[Gambar: Kutipan halaman: Haggag dkk. (2023), Gambar 4]
[20] Haggag dkk. (2023), Gambar 4 Buka sumber
Tautan: https://www.frontiersin.org/journals/mechanical-engineering/articles/10.3389/fmech.2023.1228466/pdf
[Gambar: Kutipan halaman: Haggag dkk. (2023), Gambar 5]
[20] Haggag dkk. (2023), Gambar 5 Buka sumber
Tautan: https://www.frontiersin.org/journals/mechanical-engineering/articles/10.3389/fmech.2023.1228466/pdf
Sumber: [20] Gambar 4 dan 5

## Slide 95: Keterangan mengenai injeksi gangguan sinyal
Lampiran AG (3/4)
Kembali: ← slide 6; daftar lampiran
Cara uji yang sama
Short dkk. (2015) menjalankan percobaan tanpa gangguan, lalu mengulanginya dengan gangguan yang disuntikkan ke jalur komunikasi. Kinerjanya dinyatakan sebagai rasio integral of squared error (ISE).
Hasil
Rasio ISE-nya 677,0% untuk metode pertama dan 319,1% untuk metode kedua, dan nilai yang lebih besar berarti kinerja yang lebih buruk.
Kaitannya
Alat uji ini memakai pola yang sama: satu uji tanpa gangguan sebagai acuan, lalu uji dengan gangguan yang besarnya diketahui. Pada studi itu, proses yang disimulasikan adalah servomotor.
[Gambar: Kutipan halaman: Short dkk. (2015), hlm. 871]
[17] Short dkk. (2015), hlm. 871 Buka sumber
Tautan: https://doi.org/10.3390/electronics4040857
[Gambar: Kutipan halaman: Short dkk. (2015), hlm. 872]
[17] Short dkk. (2015), hlm. 872 Buka sumber
Tautan: https://doi.org/10.3390/electronics4040857
[Gambar: Kutipan halaman: Short dkk. (2015), hlm. 873, Tabel 1]
[17] Short dkk. (2015), hlm. 873, Tabel 1 Buka sumber
Tautan: https://doi.org/10.3390/electronics4040857
Sumber: [17] hlm. 871–873

## Slide 96: Keterangan mengenai HIL pada industri proses
Lampiran AG (4/4)
Kembali: ← slide 6; daftar lampiran
Skala industri
Gao dkk. (2016) memakai sistem HIL industri proses yang menghubungkan model kolom distilasi dengan DCS Siemens PCS 7.
Kesamaan
Prosesnya dimodelkan, sedangkan pengendali dan jaringannya perangkat sungguhan, dan stasiun diagnosis gangguannya disediakan terpisah.
Letak alat uji ini
Alat uji ini mengambil susunan yang sama pada skala meja, dengan sinyal analog untuk empat pengukuran dan dua perintah.
[Gambar: Kutipan halaman: Gao dkk. (2016), hlm. 5, Gambar 2]
[18] Gao dkk. (2016), hlm. 5, Gambar 2 Buka sumber
Tautan: https://doi.org/10.1155/2016/9567967
Sumber: [18] hlm. 5, Gambar 2

## Slide 97: Rincian hubungan error sinyal dan suhu LNG
Lampiran AH
Kembali: ← slide 17; ← slide 23; daftar lampiran

| Error pada saluran TLNG | % rentang | Tegangan | Suhu | Arti |
|---|---|---|---|---|
| Saluran alat uji, hasil hitungan rancangan | 0,11% | 3,24 mV | 0,02 K | batas kemampuan alat setelah kalibrasi |
| Batas S07 kolom TA | 1% | 30 mV | 0,2 K | batas lulus alat |
| Error sensor pada analisis kerugian | 2% | 60 mV | 0,4 K | kerugian terburuk 281,4 USD/jam |
| Error sensor yang lebih besar | 3% | 90 mV | 0,6 K | kerugian terburuk 417,2 USD/jam |
| Bias terbesar dari panel gangguan | 5% | 150 mV | 1 K | batas atas S21 |

Dua error yang berbeda
Error 0,4 K dan 0,6 K menggambarkan sensor suhu di kilang, sedangkan 3,24 mV adalah error alat uji sendiri. Alat uji harus jauh lebih teliti daripada gangguan yang ditirunya, dan menurut hitungan rancangan syarat itu terpenuhi karena 0,02 K jauh di bawah 0,4 K. Bila sisa nonlinearitas DAC tidak berkurang sama sekali oleh kalibrasi, error itu menjadi 0,10 K (Lampiran AK).
Cara memakai panel: bias 2,5% rentang setara 0,5 K, di antara 0,4 K dan 0,6 K pada analisis kerugian. Setelah itu, perubahan biaya dan pelanggaran batas dibaca dari rekaman. Noise dan sinyal hilang diuji dengan cara yang sama.
Status angka: 3,24 mV dihitung dari datasheet, sedangkan nilai terukurnya diperoleh pada PoC satu kanal (T-S07).
Sumber: perhitungan rancangan; rentang TLNG −165 sampai −145 °C dipetakan ke 0–3 V

## Slide 98: Keterangan mengenai RGA dan indeks Niederlinski
Lampiran AI (1/3)
Kembali: ← slide 8; daftar lampiran
Aturan yang dipakai
Pasangan dengan RGA atau indeks Niederlinski negatif pada steady state dihindari. Semua pasangan di Lampiran X bernilai positif.
Batas berlakunya
Hovd dan Skogestad (1993) mengingatkan bahwa aturan ini diturunkan untuk proses yang stabil tanpa kendali. Untuk proses tak stabil, tandanya dapat terbalik.
Yang belum dijawab
Kedua angka ini hanya menggambarkan steady state, sehingga kestabilan penyetelan dan kecepatan respons diperiksa di model dinamik pada B400.
Bila interaksi kuat
Skogestad (2023) menganjurkan decoupling atau kendali multivariabel seperti MPC.
[Gambar: Kutipan halaman: Hovd dan Skogestad (1993), hlm. 2]
[12] Hovd dan Skogestad (1993), hlm. 2 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/1993/aiche93_Pairing/aiche93_Pairing.pdf#page=2
[Gambar: Kutipan halaman: Hovd (1993), lembar presentasi 9]
[12] Hovd (1993), lembar presentasi 9 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/1993/aiche93_Pairing/aiche93_Pairing.pdf#page=14
[Gambar: Kutipan halaman: Skogestad (2023), hlm. 9]
[13] Skogestad (2023), hlm. 9 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2023/skogestad-advanced-regulatory-control_arc/Skogestad-Advanced-control-elements-JARAP-2023.pdf#page=9
Sumber: [12] hlm. 2 dan lembar presentasi 9; [13] hlm. 9

## Slide 99: Keterangan mengenai perpindahan daerah
Lampiran AI (2/3)
Kembali: ← slide 24; daftar lampiran
Berganti variabel terkendali
Krishnamoorthy dan Skogestad (2020) memakai selector untuk berganti variabel terkendali saat batas aktif berubah. Alat uji ini memilih daerah dari peta gangguan, sehingga petanya harus diperiksa di B400.
Konfirmasi dan dwell time
Dwell time adalah waktu minimum antara dua perpindahan. Tiga sampel berturut-turut pada Lampiran Y adalah konfirmasi sebelum pindah, jadi fungsinya berbeda.
Perpindahan mulus
Skogestad (2023) menyamakan keluaran pengendali baru dengan perintah terakhir pada saat berpindah. Cara yang sama dipakai saat H dan cs berganti.
[Gambar: Kutipan halaman: Krishnamoorthy dan Skogestad (2020), hlm. 1, abstrak]
[14] Krishnamoorthy dan Skogestad (2020), hlm. 1, abstrak Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2020/krishnamoorthy_selectors_cce/main.pdf
[Gambar: Kutipan halaman: Hespanha dkk. (2003), hlm. 263]
[15] Hespanha dkk. (2003), hlm. 263 Buka sumber
Tautan: https://www.eng.yale.edu/controls/2003/hysteresis.automatica.pdf
[Gambar: Kutipan halaman: Skogestad (2023), hlm. 43]
[13] Skogestad (2023), hlm. 43 Buka sumber
Tautan: https://skoge.folk.ntnu.no/publications/2023/skogestad-advanced-regulatory-control_arc/Skogestad-Advanced-control-elements-JARAP-2023.pdf#page=43
Sumber: [14] hlm. 1; [15] hlm. 263; [13] hlm. 43

## Slide 100: Keterangan mengenai tabel setpoint
Lampiran AI (3/3)
Kembali: ← slide 5; daftar lampiran
Contoh pemakaian
Ham dkk. (2026) menghitung setpoint hemat energi untuk pendingin pusat data sebelum operasi, lalu menyimpannya di tabel dengan indeks beban dan suhu bola basah udara luar.
Syarat tabel memadai
Tabel praktis bila gangguan utamanya terukur dan daerah operasinya sudah dipetakan.
Alasan memilih SOC
Pada laju gas dan suhu air laut yang sama, komposisi gas dapat berbeda, sedangkan tabel dua indeks memberi setpoint yang sama. SOC dapat merespons bila perubahan itu terlihat pada 17 pengukuran.
[Gambar: Kutipan halaman: Ham dkk. (2026), hlm. 2, subbab III.B]
[16] Ham dkk. (2026), hlm. 2, subbab III.B Buka sumber
Tautan: https://www.opencompute.org/documents/9365-global26-paper/#page=2
Sumber: [16] hlm. 2

## Slide 101: Rincian deteksi kabel analog putus
Lampiran AJ (1/3)
Kembali: ← slide 15; ← slide 17; ← slide 19; daftar lampiran
DAC MCP4725
Buffer MCP6002
Kabel 1 m, sakelar putus
Konektor penerima
R 1 kΩ, C 1 µF
ADC ADS1115
pull-up 10 kΩ ke 3,3 V, dipasang sebelum R 1 kΩ

| Besaran | Nilai B300 | Usulan B400 |
|---|---|---|
| Pull-up; C | 100 kΩ; 10 µF | 10 kΩ; 1 µF |
| Ambang kabel putus | 3,0 V | 3,05 V |
| Waktu naik dari 0 V | 2,40 s | 28 ms |
| Waktu naik dari 1,5 V | 1,79 s | 22 ms |
| Konstanta waktu saat tersambung | 10 ms | ≈ 1 ms |
| Masuk BACKUP, nominal | > 1,8 s | 238 ms |
| Masuk BACKUP, kondisi terburuk | > 1,8 s | 283 ms |

| Anggaran waktu B400 (ms) | Nominal | Terburuk |
|---|---|---|
| Tegangan naik dari 0 V ke 3,05 V | 28,4 | 48,1 |
| Menunggu giliran ADC | 4 | 5 |
| Rerata 6 sampel | 96 | 120 |
| Menunggu scan berikutnya | 100 | 100 |
| Mengganti mode | 10 | 10 |
| Jumlah (S06 ≤ 300) | 238,4 | 283,1 |

Status: nilai B300 belum memenuhi S06 untuk kabel analog. Usulan B400 dipastikan di PoC satu kanal sebelum PCB dipesan. Kondisi terburuk: R +1%, C +20%, catu −3%, arus bocor 5 µA, ambang +10 mV, rerata ADC 25% lebih lama. Cadangannya 17 ms, sehingga T-S06 mengukur waktu sejak kontak terbuka. Pemeriksaan terpisah pada dua sampel langsung dari ADC dapat memangkasnya menjadi sekitar 103 ms.
Selama tegangan naik, bacaan masih tampak wajar, sehingga BACKUP menahan perintah dari sebelum kenaikan itu. Hubung singkat ke ground dan sinyal beku tidak terdeteksi oleh pull-up, sehingga keduanya diperiksa lewat laju perubahan dan perbandingan dengan D1.
Sumber: perhitungan rancangan; [47] hlm. 5, [49] hlm. 2; batas S06 ≤ 300 ms

## Slide 102: Keterangan mengenai dasar deteksi kabel putus
Lampiran AJ (2/3)
Kembali: ← slide 15; ← slide 17; daftar lampiran
Rentang diagnostik
Pada loop 4–20 mA, NAMUR NE43 memisahkan sinyal pengukuran (3,8–20,5 mA) dari tanda kegagalan (di bawah 3,6 atau di atas 21 mA). Alat uji ini memakai prinsip yang sama pada tegangan: 0–3,0 V untuk pengukuran, di atas 3,05 V berarti kabel putus.
Kemampuan buffer
Keluaran MCP6002 mencapai 25 mV dari rel catu, sehingga 3,0 V masih tercapai pada catu 3,3 V, dan arus pull-up 10 kΩ hanya sekitar 0,33 mA.
Laju ADC
Laju data ADS1115 dapat berbeda 10% dari nominal, dan anggaran kondisi terburuk memakai penyimpangan yang lebih besar dari itu.
[Gambar: Kutipan halaman: TIDU385A, hlm. 27]
[50] TIDU385A, hlm. 27 Buka sumber
Tautan: https://www.ti.com/lit/ug/tidu385a/tidu385a.pdf#page=27
[Gambar: Kutipan halaman: ADS111x, hlm. 5]
[47] ADS111x, hlm. 5 Buka sumber
Tautan: https://www.ti.com/lit/gpn/ads1115#page=5
[Gambar: Kutipan halaman: MCP6001/2/4, hlm. 2]
[49] MCP6001/2/4, hlm. 2 Buka sumber
Tautan: https://peshkin.mech.northwestern.edu/datasheets/Opamps/MCP6002.pdf#page=2
Pengaruh usulan pada bagian lain
Dengan C 1 µF, frekuensi batas filter naik dari 15,9 Hz menjadi sekitar 159 Hz. Noise di atas 31 Hz tidak lagi ditahan filter ini dan hanya diredam oleh rerata 6 sampel, sehingga S07 diuji ulang di PoC satu kanal.
Bias +5% (150 mV) dapat melewati ambang 3,05 V bila sinyal di atas 2,90 V, jadi uji bias dijalankan di bawah nilai itu.
Sumber: [50] hlm. 27; [47] hlm. 5; [49] hlm. 2

## Slide 103: Rincian keluaran pada mode FAULT
Lampiran AJ (3/3)
Kembali: ← slide 15; daftar lampiran

| Sinyal | Perilaku pada FAULT |
|---|---|
| Urutan | board kilang menghentikan model dan menolak perintah, lalu keluaran analog diturunkan |
| AO1, AO2 | turun ke kode 0; nilai ini tidak dipakai model karena model sudah berhenti |
| AI1–AI4, D1 | menahan nilai terakhir dan diberi tanda tidak valid |
| D2 | tidak dikirim |
| D3 | ditolak sampai alat kembali ke INIT |
| D4, log, LED | tetap berjalan, dengan sebab FAULT dan waktunya |
| ESP32 mati | board kilang mendeteksi hilangnya frame, lalu berhenti sendiri |
| Saat dinyalakan | EEPROM MCP4725 berisi kode 0, sehingga keluaran mulai dari 0 V |

Alasan keluaran tidak ditahan
BACKUP menahan perintah paling lama 10 s. Setelah itu, perintah lama tidak lagi sesuai dengan kondisi model, sehingga ujinya dihentikan. Karena yang dikendalikan hanya model, tidak ada peralatan kilang yang ikut berhenti.
[Gambar: Kutipan halaman: MCP4725, hlm. 20]
[48] MCP4725, hlm. 20 Buka sumber
Tautan: https://ww1.microchip.com/downloads/en/devicedoc/22039d.pdf#page=20
Sumber: usulan rancangan B400; [48] hlm. 20; state diagram di slide 15

## Slide 104: Rincian INL DAC dan kalibrasi
Lampiran AK (1/2)
Kembali: ← slide 17; daftar lampiran
Dua jenis ketidaklinearan
DNL adalah selisih antar kode yang berdekatan, sedangkan INL adalah simpangan kurva dari garis lurus. INL MCP4725 paling besar 14,5 LSB atau 11,68 mV. Kalibrasi 11 titik mengurangi simpangan yang berubah perlahan, sedangkan sisanya diketahui setelah titik sela di antara titik kalibrasi diukur.

| Sisa INL setelah kalibrasi | Error saluran | % rentang |
|---|---|---|
| Setara DNL, 0,60 mV (nilai rancangan) | 3,24 mV | 0,11% |
| Tidak berkurang, 11,68 mV | 14,32 mV | 0,48% |
| Tidak berkurang, dengan multimeter | 16,02 mV | 0,53% |
| Batas S07 | 30 mV | 1% |

Pemeriksaan di PoC
Selain 11 titik kalibrasi, 10 titik sela dari 0,15 sampai 2,85 V diukur dengan multimeter. Offset MCP4725 bisa mencapai 24,75 mV dan tidak bisa dikoreksi di bawah kode 0, sehingga nilai rendah diperiksa tersendiri. Di atas daerah offset itu, S07 tetap terpenuhi walaupun INL tidak berkurang.
[Gambar: Kutipan halaman: MCP4725, hlm. 3]
[48] MCP4725, hlm. 3 Buka sumber
Tautan: https://ww1.microchip.com/downloads/en/devicedoc/22039d.pdf#page=3
Sumber: [48] hlm. 3; [47] hlm. 5; perhitungan rancangan

## Slide 105: Rincian jadwal hitungan kedua board
Lampiran AK (2/2)
Kembali: ← slide 19; daftar lampiran

| ID | Yang diukur | Batas |
|---|---|---|
| S01 | waktu hitung satu Δt, persentil 99 | 5 ms pada Δt 50 ms |
| S39 | selang antarhitungan, persentil 99 | 50 ms |
| S02 | periode scan PI, rerata | 100 ms ±1% |
| S03 | jitter scan, persentil 99 | 10 ms |
| S05 | frame valid sampai perintah keluar, maksimum | 100 ms; rancangan 8,5 ms |

Selang hitungan model: bila jadwal nominalnya tepat 50 ms, keterlambatan kecil saja sudah melewati batas S39, sehingga rancangan B400 menyediakan jadwal 25 ms, yaitu empat hitungan untuk tiap frame D1. Batas S01 ikut turun menjadi 2,5 ms.
Pembagian tugas: model berjalan di satu inti CPU dengan prioritas waktu nyata, sedangkan I/O, log, dan Wi-Fi berjalan di inti lain.
ESP32: task PI dipicu oleh frame D1, sedangkan tampilan dan log berprioritas lebih rendah, sehingga tidak menunda perintah.
[Gambar: Kutipan halaman: Seeed Studio Wiki, bagian Cyclictest Latency]
[54] Seeed Studio Wiki, bagian Cyclictest Latency Buka sumber
Tautan: https://wiki.seeedstudio.com/deploy_preempt_rt_kernel_with_prebuilt_deb_package_on_recomputer_jetson/
Arti hasil uji itu
Uji pihak lain pada Jetson Orin Nano Super dengan beban penuh selama 30 s memberi rerata latensi penjadwalan 8–21 µs dan maksimum 1.909 µs pada kernel standar. Nilai maksimum itu 3,8% dari 50 ms, tetapi sudah 38% dari jatah hitung 5 ms.
Di alat ini, periode dan waktu hitung diukur bersama selama 1 jam. Kernel PREEMPT_RT menjadi pilihan bila maksimumnya mengganggu S01 atau S39.
Sumber: anggaran waktu di slide 17; [54]; spesifikasi S01–S05 dan S39

## Slide 106: Keterangan mengenai ketelitian sensor suhu LNG
Lampiran AL
Kembali: ← slide 23; daftar lampiran
Error 0,4 K adalah skenario
Analisis kerugian memakai dua tingkat error TLNG, 0,4 dan 0,6 K, untuk melihat kepekaan biaya. Keduanya tidak diambil dari datasheet sensor tertentu.
Toleransi sensor industri
Untuk Pt100 kelas B, toleransinya ±(0,30 + 0,005|t|) °C, sehingga pada −155 °C nilainya ±1,08 K. Kelas A kumparan kawat hanya berlaku sampai −100 °C, sehingga tidak mencakup suhu LNG.
Setelah dikalibrasi
Laboratorium NIST mengalibrasi termometer platinum industri pada −196 °C dengan ketidakpastian 2,3 mK. Jadi, 0,4 K masuk akal bila tiap sensor dikalibrasi, tetapi terlalu optimistis untuk sensor kelas B tanpa kalibrasi.
[Gambar: Kutipan halaman: WIKA TR10-W, hlm. 9]
[51] WIKA TR10-W, hlm. 9 Buka sumber
Tautan: https://www.wika.com/media/Operating-instructions/Operating-instructions/Temperature/Resistance-thermometers/oi_tr10_w_tc10_w_archived_en_de.pdf#page=9
[Gambar: Kutipan halaman: NIST, tabel ketidakpastian kalibrasi]
[52] NIST, tabel ketidakpastian kalibrasi Buka sumber
Tautan: https://www.nist.gov/pml/sensor-science/thermodynamic-metrology/industrial-thermometer-calibrations
Sumber: [51] hlm. 9; [52]

## Slide 107: Rincian harga dan pembanding board kilang
Lampiran AM
Kembali: ← slide 16; ← slide 18; daftar lampiran

|  | Jetson Orin Nano Super | Raspberry Pi 5, 8 GB | Raspberry Pi 3 Model B |
|---|---|---|---|
| Harga toko | Rp11.650.000, termasuk adaptor 19 V | Rp5.882.000, tanpa adaptor | tidak dibandingkan |
| CPU | 6 inti Cortex-A78AE; 1,344 GHz pada mode 25 W, 1,728 GHz pada MAXN_SUPER | 4 inti Cortex-A76, 2,4 GHz | 4 inti Cortex-A53, 1,2 GHz |
| Memori | 8 GB | 8 GB | 1 GB |
| GPU | ada, tidak dipakai model kilang | tidak dipakai model kilang | tidak dipakai model kilang |
| Waktu hitung model (S01) | belum diukur | belum diukur | belum diukur |
| Skor matriks B300 | 4,38 | di luar matriks | 3,24 |

Kebutuhan komputasi: satu hitungan model memerlukan sekitar 0,5 ms di komputer x86 2,3 GHz, sedangkan batas S01 5 ms. Karena itu, board boleh sekitar sembilan kali lebih lambat daripada komputer itu, atau empat kali bila Δt 25 ms.
Alasan Jetson: enam inti memberi ruang untuk memisahkan model, I/O, log, dan Wi-Fi, serta untuk Δt yang lebih pendek pada kolom Ideal (S39 ≤ 10 ms).
Pilihan yang lebih murah
Model hanya memakai CPU, sehingga GPU Jetson tidak memberi manfaat, sedangkan harga Raspberry Pi 5 sekitar setengahnya. Karena itu, bila alat ini diperbanyak, S01 di Raspberry Pi 5 diuji lebih dulu dengan program yang sama. Pengganti yang dinilai di B300 adalah Raspberry Pi 3 Model B.
Sumber: Tokopedia, 30 Des. 2026 (tautan di Lampiran O); [55]; uji kecepatan model di komputer x86

## Slide 108: Rincian separuh dan dua kali nilai TA, wajib lulus
Lampiran AN (1/3)
Kembali: ← slide 10; daftar lampiran

| ID | Separuh | Akibat | Nilai TA | Dua kali | Akibat |
|---|---|---|---|---|---|
| S01 | 5% (2,5 ms) | board dengan waktu 3 ms gugur walau tenggat 50 ms terpenuhi; menjadi kolom Ideal | 10% (5 ms) | 20% (10 ms) | ruang untuk I/O, log, dan Wi-Fi menyempit |
| S05 | 50 ms | menuntut setengah siklus, sedangkan PI baru diperbarui tiap 100 ms | 100 ms | 200 ms | frame berikutnya datang sebelum perintah lama selesai |
| S06 | 150 ms | lebih pendek dari batas umur frame 200 ms | 300 ms | 600 ms | perintah lama bertahan enam periode PI |
| S07 | 0,5% (15 mV) | perkiraan terburuk 16,02 mV (Lampiran AK), sehingga belum terjamin | 1% (30 mV) | 2% (60 mV) | setara 0,4 K, sama besar dengan error sensor yang ditiru |
| S12 | 18 frame/jam | lebih ketat, tetapi dua frame berurutan tetap bisa hilang | 36 frame/jam | 72 frame/jam | rata-rata satu frame hilang tiap 50 s |
| S30 | 15 W | mode 25 W board kilang tidak muat | 30 W | 60 W | kebutuhan aliran udara naik dari 8,6 menjadi 19,7 m³/jam |
| S31 | 175 × 125 × 60 mm | PCB panel setinggi 71 mm tidak muat | 350 × 250 × 120 mm | 700 × 500 × 240 mm | memakai empat kali luas meja |
| S32 | 1,25 kg | hanya 0,14 kg di atas perkiraan massa 1,11 kg | 2,5 kg | 5 kg | 4,5 kali perkiraan massa, lebih berat untuk dibawa satu orang |

Aturan penilaian: alat dinilai terhadap kolom TA, dan nilai ukurnya tetap dilaporkan. Latensi 40 ms, misalnya, dilaporkan sebagai 40 ms dengan syarat 100 ms terpenuhi.
Sumber: perhitungan dari B200 dan rancangan B300; nilai TA ditetapkan dengan alasan di Lampiran E

## Slide 109: Rincian separuh dan dua kali nilai TA, kinerja
Lampiran AN (2/3)
Kembali: ← slide 10; daftar lampiran

| ID | Separuh | Akibat | Nilai TA | Dua kali | Akibat |
|---|---|---|---|---|---|
| S03 | 5 ms | 1,8% dari waktu tunda terkecil; manfaat tambahannya belum terbukti | 10 ms | 20 ms | selang scan dapat berkisar antara 80 dan 120 ms |
| S14 | 7,5% | 0,075 K pada suhu LNG; baru satu loop yang disimulasikan (2,6%) | 15% | 30% | 0,30 K pada suhu LNG, jarak ke batas proses berkurang |
| S17 | 0,5 per jam | paling banyak empat perpindahan keliru dalam 8 jam | 1 per jam | 2 per jam | setara satu kali bolak-balik tiap jam |
| S22 | 2,5 menit | waktu kerja pengguna baru belum diukur | 5 menit | 10 menit | tiga kali ganti struktur memakan 30 menit |
| S23 | 60 s | menjadi kolom Ideal | 120 s | 240 s | 27% dari jatah pemasangan 15 menit |
| S27 | 0,5% | 91 USD/jam bila acuannya J* nominal | 1% | 2% | 364 USD/jam, di atas kerugian 281,4 |
| S28 | 7,5 menit | tersisa 5,5 menit setelah waktu nyala terlama | 15 menit | 30 menit | setengah jam sebelum uji pertama |
| S29 | 4 jam | 144.000 baris rekaman, cukup untuk pemeriksaan awal | 8 jam | 16 jam | syarat lebih ketat; kolom Ideal 24 jam |
| S37 | 2,5% | 0,5 K; baru suhu LNG yang diperiksa di simulasi (selisih 0,18 K) | 5% | 10% | 2 K pada suhu LNG, dapat mengubah status batas |

Sumber: perhitungan dari B200 dan rancangan B300; nilai TA ditetapkan dengan alasan di Lampiran E

## Slide 110: Rincian overshoot, indeks biaya, dan durasi uji
Lampiran AN (3/3)
Kembali: ← slide 10; daftar lampiran
[Grafik, x: y]
- θ −20%: 0: 0; 0.8: 0.12496; 1.6: 48.956; 2.4: 83.7; 3.2: 96.083; 4: 97.379; 4.8: 96.308; 5.6: 95.894; 6.4: 96.253; 7.2: 96.879; 8: 97.458; 8.8: 97.912; 9.6: 98.263; 10.4: 98.545; 11.2: 98.781; 12: 98.979; 12.8: 99.146; 13.6: 99.286; 14.4: 99.403; 15.2: 99.501 (20 dari 160 titik)
- θ nominal: 0: 0; 0.8: 0; 1.6: 36.951; 2.4: 81.184; 3.2: 103.12; 4: 105.67; 4.8: 100.69; 5.6: 96.389; 6.4: 95.108; 7.2: 95.882; 8: 97.175; 8.8: 98.128; 9.6: 98.606; 10.4: 98.802; 11.2: 98.914; 12: 99.039; 12.8: 99.184; 13.6: 99.327; 14.4: 99.448; 15.2: 99.545 (20 dari 160 titik)
- θ +20%: 0: 0; 0.8: 0; 1.6: 24.816; 2.4: 72.61; 3.2: 106.55; 4: 116.55; 4.8: 110.48; 5.6: 100.24; 6.4: 93.589; 7.2: 92.334; 8: 94.528; 8.8: 97.433; 9.6: 99.346; 10.4: 99.935; 11.2: 99.698; 12: 99.279; 12.8: 99.064; 13.6: 99.121; 14.4: 99.331; 15.2: 99.552 (20 dari 160 titik)
- batas S14: 0: 115; 16: 115
Respons satu loop bila τ sebenarnya 20% lebih kecil dari nilai penyetelan

| Overshoot | τ −20% | τ nominal | τ +20% |
|---|---|---|---|
| θ −20% | 0,0% | 0,1% | 3,3% |
| θ nominal | 6,2% | 4,1% | 5,5% |
| θ +20% | 16,5% | 11,7% | 10,4% |

S38 tidak menjamin S14
Contoh ini memakai τ 4 s, θ 1 s, gain 1, dan τc = θ. Bila τ turun 20% dan θ naik 20%, overshoot menjadi 16,5%, melewati 15%. Karena itu, S14 diuji langsung pada lima loop, dan batas prosesnya tetap diperiksa lewat S41.
S27 dan kerugian kecil
Satu persen dari J* nominal adalah 182 USD/jam, jauh di atas kerugian 0,65 USD/jam. S27 memeriksa kebenaran hitungan indeks. Untuk membandingkan kerugian kecil, selisih biaya dua uji dihitung langsung dari log.
S29 dan keandalan
Delapan jam tanpa kegagalan hanya memberi batas bawah waktu rata-rata antarkegagalan 2,67 jam, dengan keyakinan 95% dan laju kegagalan konstan. S29 memeriksa satu sesi kerja, bukan umur alat.
S12 dan urutan frame hilang
36 frame yang hilang terpisah dan 18 pasang frame yang hilang berurutan sama-sama bernilai 0,1%, tetapi hanya pasangan itu yang memicu BACKUP. Karena itu, urutannya dibaca dari nomor frame.
Sumber: perhitungan satu loop dengan aturan SIMC [6]; [53]; J* dari Lampiran A

## Slide 111: Rincian hitungan biaya nominal dan harga pembanding
Lampiran AO (1/2)
Kembali: ← slide 23; daftar lampiran
Dari daya poros ke USD per jam

| Tahap | Hitungan | Hasil |
|---|---|---|
| Listrik motor | 139,5186 / 0,97 | 143,83 MW |
| Bahan bakar (LHV) | 143,8336 / 0,42 | 342,46 MW |
| Bahan bakar (HHV) | 342,461 × 3,6 × 1,109 / 1,0551 | 1.295,89 MMBtu/jam |
| Emisi CO₂ | 1.295,89 × 53,06 / 1.000 | 68,76 ton/jam |
| Biaya bahan bakar | 1.295,89 × 9 | 11.663,05 USD/jam |
| Biaya CO₂ | 68,7602 × 86,69 × 1,10 | 6.556,90 USD/jam |
| J* nominal | bahan bakar + CO₂ | 18.219,95 USD/jam |

Efisiensi motor 0,97 dan turbin gas 0,42 adalah parameter model. Faktor 1,109 mengubah nilai kalor bawah (LHV) menjadi nilai kalor atas (HHV), sesuai basis faktor emisi EPA.
Kenaikan satu satuan harga menambah J* sebesar 1.295,89 USD/jam untuk gas (per USD/MMBtu) dan 75,64 USD/jam untuk CO₂ (per EUR/ton).
Harga pada perhitungan dan pembandingnya

| Masukan | Nilai | Pembanding |
|---|---|---|
| Gas | 9 USD/MMBtu | gas Eropa 8,55 (Maret) dan 9,09 (April 2024) [62] |
| CO₂ | 86,69 EUR/ton | sama dengan penilaian EUA pada 6 Nov. 2026 [63] |
| Kurs | 1,10 USD/EUR | rerata 1,090 (Des. 2023) dan 1,091 (Jan. 2024) [65] |
| Waktu | 8.000 jam/tahun | 91,3% dari 8.760 jam setahun |

Cara membaca
Keempat nilai ini adalah skenario perhitungan, bukan harga kontrak atau catatan operasi Hammerfest. Pembanding hanya menunjukkan bahwa besarnya wajar; tanggalnya tidak sama.
Selisih biaya 135,8 USD/jam antara error 0,4 K dan 0,6 K menjadi 1,09 juta USD per tahun hanya bila bertahan selama 8.000 jam, karena nilai tahunan sebenarnya bergantung pada lama tiap kondisi operasi.
Sumber: model proses; [64] Tabel 1; [62], [63], [65]

## Slide 112: Rincian lingkup biaya dan titik impas
Lampiran AO (2/2)
Kembali: ← slide 18; ← slide 23; daftar lampiran
Lingkup biaya

| Lingkup | Dokumen B100 | Harga dan WBS B300 |
|---|---|---|
| Anggaran tunai | Rp1.110.000 | Rp1.247.500 |
| Nilai kedua board | Rp4.000.000 | Rp11.765.000 |
| Membuat satu alat lagi | Rp5.082.000 | Rp13.099.000 |
| Jam kerja tim | 640 jam | 720 jam |
| Nilai jam kerja | Rp32.000.000 | Rp36.000.000 |

Dasar angka: B100 memakai nilai pengganti Rp4 juta untuk kedua board, sedangkan angka di kolom kanan memakai harga toko 30 Des. 2026 untuk Jetson Orin Nano Super dan ESP32.
Akibatnya: biaya membuat satu alat lagi menjadi sekitar 2,6 kali perkiraan B100, dan Jetson menjadi bagian terbesarnya. Pilihan board yang lebih murah dibahas di Lampiran AM.
Total sumber daya B100, Rp37,41 juta, terdiri dari tunai 1,11, jam kerja 32,00, nilai board 4,00, dan operasional 0,30 juta rupiah.
Titik impas penerapan di kilang

| Asumsi ilustratif | Hemat energi untuk impas |
|---|---|
| Acuan B100: Rp100 juta, 10%, 5 tahun | 36,38 MWh/tahun |
| Bila investasi Rp200 juta | 62,76 MWh/tahun |
| Bila OPEX Rp20 juta | 46,38 MWh/tahun |
| Bila diskonto 5% dan 15% | 33,10 dan 39,83 MWh/tahun |
| Bila horizon 3 tahun | 50,21 MWh/tahun |

Cara menghitung dan batasnya
Investasi Rp100 juta, tambahan OPEX Rp10 juta per tahun, dan faktor anuitas 3,7908 (5 tahun, 10%). Maka, titik impas = (100 / 3,7908 + 10) / 1 = 36,38 MWh/tahun.
Harga energi Rp1 juta per MWh setara Rp1.000 per kWh, dekat dengan tarif industri I-4/TT Rp996,74 per kWh [66]. Investasi dan OPEX adalah asumsi, bukan penawaran. Empat baris terakhir adalah analisis sensitivitas. Hitungan ini menyatakan kebutuhan hemat energi, bukan bukti kelayakan, dan tidak berlaku untuk alat uji yang hanya dibuat satu unit.
Sumber: dokumen B100, Subbab 2.3 (Tabel 9–11); [66]; harga toko di Lampiran O

## Slide 113: Rincian hari libur 2027 dan jadwal pembelian
Lampiran AP
Kembali: ← slide 18; ← slide 19; ← slide 21; ← slide 22; daftar lampiran

| Hari libur dan cuti bersama | Minggu | Kegiatan yang terkena | Pengaturan |
|---|---|---|---|
| Jum. 1 Jan. Tahun Baru; Sel. 5 Jan. Isra Mikraj | L2–L3 | 3.3 pengadaan modul (2–3 hari kirim); 2.2 uji satu kanal | modul dipesan sebelum Tahun Baru; bila baru dipesan Sen. 4 Jan., float satu minggu terpakai dan PCB dipesan paling lambat 29 Jan.; bahan kecil dibeli langsung di Jaya Plaza, Bandung |
| Jum. 5 Feb. cuti bersama; Sab. 6 Feb. Imlek | W3 | 3.2 pesan dan kirim PCB (2 minggu) | sasaran pesan Kam. 21 Jan. agar tiba Kam. 4 Feb.; bila dipesan Jum. 29 Jan., PCB tiba sekitar 12 Feb. dan float satu minggu terpakai |
| Sen. 8 Mar. Nyepi; Rab.–Kam. 10–11 Mar. Idulfitri; cuti bersama 9, 12, dan 15 Mar. | W8–W9 | 4.1.1 uji waktu, saluran sinyal, dan model | suku cadang dipesan paling lambat Jum. 26 Feb.; uji yang memerlukan lab dijalankan pada W7 dan mulai lagi Sel. 16 Mar.; data uji diolah selama libur |
| Kam. 25 Mar. cuti bersama; Jum. 26 Mar. Wafat Yesus Kristus | W10 | 4.1.2 uji kendali, fisik, dan skenario | 8 dari 10 hari kerja tersisa pada W10–W11, sehingga uji yang memerlukan lab didahulukan; float satu minggu menjadi cadangannya |
| Sab. 1 Mei Hari Buruh; Kam. 6 Mei Kenaikan Yesus Kristus | W15–W16 | 5.2 tanda tangan dokumen B | tanda tangan dikumpulkan paling lambat Rab. 5 Mei |

Milestone tetap: Monev B400 di W7, Monev B500 di W14, dan tanda tangan dokumen B di W16. Idulfitri jatuh di W8, sesuai tambahan satu minggu pada kegiatan 4.1.1.
Bila kalender akademik ITB menetapkan awal kuliah lain, minggu W1–W16 ikut bergeser, sedangkan tanggal liburnya tetap.
Toko dan kurir
Pada Lebaran 2026 sebagian kurir libur antara 20 dan 24 Maret, lalu sebagian besar layanan normal lagi mulai 25 Maret [67]. Karena itu, tidak ada pembelian penting yang dijadwalkan pada 1–19 Mar. 2027.
Sumber: [40]; [67]; WBS B300 (Lampiran C15–C16); W1 dihitung mulai 18 Jan. 2027
