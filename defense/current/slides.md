# D-Day seminar deck, text copy (118 slides, 2 January 2027)

Automatic text copy of `TA262701038_D-Day.pptx` in this folder. Slide numbers here, in the deck and in the PDF are the same. The deck has no speaker notes and no hidden slides. Slides 1–32 are the talk (B100: 2–7, B200: 8–13, B300: 14–27, closing: 28–29, demo title 30, backup video 31, closing cover 32), 33 is the appendix index, 34–50 are backup slides C1–C16, and 51–118 are appendices A–AR.

- "Lampiran:" and "Kembali:" lines are the navigation buttons on the slide.
- `[Grafik, x: y]` lists the values plotted in a chart. Long curves are thinned out.
- `[Gambar: ...]` is a picture. Quoted journal and datasheet pages are pictures, so open the PDF to read them.
- Text inside diagrams is listed without its arrows; use the PDF for how the blocks connect.
- Subscripts are flattened: TLNG is the LNG temperature, cs the setpoint of c.
- Numbers in square brackets are the references on slides 69–71.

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

## Slide 2: Latar Belakang (B100): kilang Hammerfest LNG
B100, Subbab 2.1
Lampiran: AD data kilang; N sumber latar
[Gambar: Foto udara pulau Melkøya saat kilang Hammerfest LNG dibangun]
Pulau Melkøya di Hammerfest, Norwegia Utara, pada masa pembangunan kilang
[Gambar: Logo Equinor]
Equinor, operator kilang
Perusahaan energi Norwegia, 67% sahamnya milik negara, kantor pusat di Stavanger [70]
2007
mulai beroperasi [68]
4,3 juta ton
LNG per tahun [26]
≈ 5%
ekspor gas Norwegia [68]
6,5 juta
rumah tangga terpasok [68]
143 km
pipa dari ladang gas [68]
−163 °C
suhu gas saat dicairkan [69]
TRL 4: diuji di lab [72]
sasaran hasil TA ini
TRL 7: terbukti di lapangan [71]
acuan Equinor sebelum hasil studi dapat diklaim menjawab masalahnya [46]
Tidak dipakai langsung di kilang
TRL = technology readiness level, tingkat kesiapan teknologi

Sumber: [26] hlm. 12; [68]; [69]; [70]; [71]; [72]; [46]

## Slide 3: Latar Belakang (B100): profil pengguna
B100, Subbab 2.1.4
Lampiran: L dokumen; N sumber latar
[Gambar: Foto Risvan Dirza, Ph.D.]
Risvan Dirza, Ph.D.
Bekerja di Equinor [75]
Pengguna hasil TA dan pembimbing industri

| Tahun | Pendidikan dan pekerjaan |
|---|---|
| 2011 | Sarjana Teknik Elektro (kendali), ITB |
| 2011–2012 | Instrumentation and control engineer, ExxonMobil |
| 2012–2020 | Project engineer, Pertamina Hulu Energi ONWJ |
| 2018 | M.Sc. Systems and Control, TU Eindhoven, Belanda |
| 2020–2024 | Ph.D. Teknik Kimia, NTNU, dibimbing Prof. Sigurd Skogestad [74] |

Ahli kendali proses
Disertasinya membahas kendali yang menjaga operasi migas tetap optimal [74].
Paham praktik industri
Sekitar 7 tahun di operasi dan proyek migas sebelum program doktor [73].
Rujukan yang sama
Prof. Skogestad adalah penulis metode kendali yang menjadi dasar TA ini [1].

Sumber: riwayat dari [73]; [1]; [74]; [75]

## Slide 4: Formulasi Masalah (B100): rumusan masalah
B100, Subbab 2.1
Lampiran: I kilang nyata; R dua sebab
Seberapa dekat operasi pendingin kilang LNG dengan titik termurahnya (optimum) bila kondisi kilang berubah dan pengendalinya tidak sempurna?
Sebab 1: kondisi kilang berubah
Gas umpan, suhu air laut, atau batas daya berubah, sehingga titik termurahnya bergeser.
Sebab 2: pengendalinya tidak sempurna
Alat ukur punya error, perintah datang terlambat, dan sensor dapat gagal.
162 MW
motor listrik tiga siklus pendingin [29]
243 kWh
energi untuk mencairkan setiap ton LNG [26]
≈ 1 TWh
energi setahun pada kapasitas 4,3 juta ton

| 5W1H | Jawaban |
|---|---|
| Siapa | Peneliti dan perancang sistem kendali di industri (slide 3) |
| Apa | Jarak operasi dari optimum, yaitu selisih terhadap biaya terendah |
| Kapan, di mana | Saat sistem kendali dirancang, sebelum dipasang di kilang seperti Hammerfest |
| Mengapa | Pengaruh pengendali yang tidak sempurna masih diperkirakan di simulasi, belum diukur |
| Bagaimana | Idealnya, pengaruh itu diukur di perangkat fisik dengan gangguan yang dapat diatur |


Sumber: [1] hlm. 495–496; [26] hlm. 12; [29]

## Slide 5: Formulasi Masalah (B100): kebutuhan pengguna dan tujuan
B100, Subbab 2.1.4
Lampiran: B bobot kebutuhan; L dokumen

| Kebutuhan | Kano | Bobot | Artinya |
|---|---|---|---|
| N1 Kinerja ekonomi | kinerja | 0,394 | biaya tetap dekat nilai terbaik |
| N2 Pemenuhan batas | wajib (syarat gugur) | 0,124 | batas proses tidak dilanggar |
| N3 Perintah tepat waktu | wajib (syarat gugur) | 0,234 | perintah keluar sebelum tenggat |
| N4 Kemudahan penggunaan | wajib | 0,124 | status jelas, mudah dioperasikan |
| N5 Bukti kinerja | kinerja | 0,124 | terekam dan dapat diulang |


| Stakeholder | Kebutuhan utama | Konflik |
|---|---|---|
| Peneliti: Risvan Dirza, Ph.D. | akurasi model, rekaman | akurasi vs. biaya |
| Penilai: pembimbing, Dosen Tim TA | perangkat keras sungguhan | lingkup vs. 32 minggu |
| Pengajar, peneliti lab | mudah dipasang, status jelas | sederhana vs. lengkap |
| Pendana: tim dan Prodi | biaya terkendali | anggaran vs. realisme |
| Bukan pengguna: operator kilang | tidak untuk keputusan operasi | berlabel prototipe |

Kutipan langsung pengguna, 3 Okt. 2026
“[...] keuntungan MFC justru pada flexibilitas untuk mengontrol komposisi refrigerantnya. [...] Pendekatan dengan loss yang paling sedikit adalah pendekatan terbaik.”
Tujuan pengembangan
Merancang dan membangun prototipe pengatur setpoint yang menjaga economic loss tetap kecil, memenuhi batas proses, dan diuji pada perangkat kendali fisik.

Sumber: dokumen B100 hlm. 14, Tabel 4 dan A6; [41] subbab 5.4; [46]

## Slide 6: Analisis Konstrain (B100): konstrain yang relevan
B100, Subbab 2.1.3 dan 2.3
Lampiran: A angka model; J jam kerja; C11 termal; C12 keselamatan; AC pemeriksaan model; AD data kilang

| Konstrain | Nilai | Akibat bagi desain |
|---|---|---|
| Tim dan waktu | 2 orang, 32 minggu, ≈ 960 jam [41] | Memakai modul siap pakai |
| Anggaran tunai | ≤ Rp1,5 juta | Komponen dibeli di toko lokal |
| Data kilang | tidak tersedia | Model disusun dari literatur dan data publik (Lampiran AD) |
| Aturan TA | wajib merancang perangkat keras [41] | Sistem kendali berjalan di perangkat keras sungguhan |
| Keselamatan (HSE) | tegangan rendah, panas, limbah elektronik | Tegangan rendah, bagian panas terlindung, komponen dipakai ulang |
| Manufaktur | dirakit tim di lab, satu unit | Dapat dirakit dan diperbaiki dengan alat lab |
| Regulasi | acuan, bukan sertifikasi | IEC 61140 [38] dan IEC 60529 [39] |
| Lingkup kendali | lapisan setpoint | Proteksi kilang terpisah, tidak tersambung ke kilang |
| Komputasi model | persamaan nonlinier, berat | Perhitungan berat diselesaikan sebelum operasi |
| Keamanan dan sosial | tanpa data rahasia | Alat offline, dashboard hanya untuk melihat |


Sumber: [41] subbab 4.2, [38], [39]; batasan proyek dari dokumen B100

## Slide 7: Alternatif Solusi (B100): justifikasi solusi terpilih
B100, Subbab 2.2
Lampiran: B bobot kebutuhan; C asal konsep; W metode SOC; Z metode pembanding; AI 3/3 tabel setpoint
S1 Penjadwalan setpoint
tabel setpoint disusun sebelum operasi
0,243
S2 Self-optimizing control (SOC)
gabungan pengukuran dijaga tetap
0,403 TERPILIH
S3 Feedback real-time optimization (RTO)
arah penurunan biaya dihitung saat operasi
0,353

| Kriteria | Bobot | SOC | RTO | Selisih × bobot |
|---|---|---|---|---|
| C1 Economic loss | 0,394 | 0,309 | 0,582 | −0,108 |
| C2 Data dan perhitungan | 0,234 | 0,582 | 0,109 | +0,111 |
| C3 Implementasi | 0,124 | 0,444 | 0,111 | +0,041 |
| C4 Penanganan batas | 0,124 | 0,286 | 0,571 | −0,035 |
| C5 Kemudahan pembuktian | 0,124 | 0,444 | 0,111 | +0,041 |

Paling seimbang
Hitungan berat SOC selesai sebelum operasi.
Selisihnya tipis, 0,050
RTO unggul bila bobot economic loss > 0,4885 atau penanganan batas > 0,2553 (Lampiran B).

Sumber: dokumen B100 Tabel 6–7 dan A6; [44]; [8] hlm. 2; [3] hlm. 230

## Slide 8: Keterkaitan B100 ke B200: mengapa alat uji diperlukan
B200, Subbab 1.1
Lampiran: B bobot; C asal konsep; P dasar bentuk; S komposisi; T rasio FF; AG alat HIL lain
Sebab 1: kondisi berubah
Titik optimum bergeser.
Dijawab di B100 dengan SOC
Sebab 2: pengendali tak sempurna
Noise, bias, tunda, sensor gagal.
Belum diuji di perangkat fisik
B200 dan B300: alat uji
Mengukur pengaruh sebab 2
pada kinerja SOC

|  | B100 | B200 dan B300 |
|---|---|---|
| Pertanyaan | Bagaimana operasi tetap dekat optimum saat kondisi berubah? | Seberapa besar pengaruh pengendali yang tidak sempurna pada kinerja SOC? |
| Produk | Prototipe pengatur setpoint | Alat uji hardware-in-the-loop (HIL): kilang dimodelkan, pengendali fisik |
| Peran SOC | Metode kendali yang dipilih | Sistem kendali yang diuji |
| Komposisi | Diatur lewat kendali rasio make-up | Ikut diuji lewat perintah rasio ke model kilang (Lampiran T) |
| Pengguna | Insinyur kendali proses, operator | Peneliti dan perancang struktur kendali |
| Ukuran utama | Economic loss kecil, batas terpenuhi | Sinyal akurat, tepat waktu, dapat diulang |


Sumber: dokumen B100 Tabel 2, 3, 7, 8, Subbab 2.1.5, 2.2.4; [41]

## Slide 9: Spesifikasi Produk (B200): kebutuhan, tujuan, dan karakteristik
B200, Subbab 1.2, 2, dan Tabel 1
Lampiran: B bobot kebutuhan; D tradeoff
Kebutuhan
Sebelum diajukan ke sistem kendali kilang, struktur kendali perlu diuji di perangkat fisik dengan sinyal analog dan gangguan yang dapat diatur.
Tujuan
Merancang dan membangun alat uji HIL beserta prosedur ujinya untuk mengukur steady-state error, overshoot, settling time, dan pelanggaran batas.

| Karakteristik produk | Kebutuhan B100 | Artinya bagi alat uji |
|---|---|---|
| F1 Penyesuaian operasi | N1 Kinerja ekonomi | Memperlihatkan kinerja sistem kendali saat kondisi kilang berubah |
| F2 Pembatasan operasi | N2 Batas proses (syarat gugur) | Sinyalnya akurat, dan pelanggaran batas proses terdeteksi |
| F3 Pembaruan perintah | N3 Tepat waktu (syarat gugur) | Setiap perintah keluar sebelum tenggat |
| F4 Status dan mode | N4 Kemudahan penggunaan | Mode kerja terlihat jelas dan perpindahannya aman |
| F5 Perekaman hasil | N5 Bukti kinerja | Hasil uji terekam dan dapat diulang |
| Batasan proyek | Semua kebutuhan | Tegangan rendah, muat di meja lab, dan sesuai anggaran |

Kerugian ekonomi suatu struktur kendali adalah hasil ukur alat uji, bukan spesifikasi alat uji.

Sumber: dokumen B100 Tabel 4; [43]; [45]

## Slide 10: Spesifikasi Produk (B200): gambaran produk dan cara pakainya
B200, Subbab 1.1; skenario dari B300, Subbab 2.1
Lampiran: A angka model; I kilang nyata; T rasio FF; AC pemeriksaan model; AD data kilang
struktur kendali
yang akan diuji
model kilang
dan titik acuan uji
rekaman dan indeks kinerja
untuk menilai struktur
Skenario penggunaan
1. Pasang
sambungkan daya
2. Konfigurasi
muat struktur kendali
3. Pilih skenario
gangguan proses
4. Jalankan uji
beri gangguan sinyal, pantau status
5. Unduh hasil
rekaman dan indeks kinerja
Bila data tidak valid, alat masuk mode aman dan menahan perintah terakhir.
Riset tim
Model proses kilang, persamaan keadaan Peng-Robinson, 12 tahap per peralatan
Struktur kendali SOC, termasuk kendali rasio make-up (Lampiran T)
Titik acuan untuk uji
Produk TA: alat uji HIL
Model kilang berjalan real-time
Pengendali fisik
Sinyal fisik di antara keduanya
Gangguan sinyal yang dapat diatur
Hasil uji terekam

Sumber: [45]; pemeriksaan model proses ada di Lampiran AC

## Slide 11: Spesifikasi Produk (B200): target waktu dan keabsahan hasil uji
B200, Subbab 2.1.1, 2.1.2, dan 2.2
Lampiran: C1 daftar S01–S45; C2; C3; C4; C6; E 1/3 alasan; E 2/3; E 3/3; AN asal angka

| ID | Asal | Spesifikasi | Target | Alasan |
|---|---|---|---|---|
| S01 | N3 | Waktu hitung model terhadap periodenya (Δt) | ≤ 10% Δt | Sisa waktunya untuk sinyal dan rekaman |
| S02 | N3 | Periode loop kendali | 100 ms | Di bawah tunda proses tercepat, 0,28 s |
| S05 | N3 | Latensi perintah sejak data valid diterima | ≤ 100 ms | Selesai sebelum data berikutnya datang |
| S39 | N3 | Periode hitung model kilang (Δt) | ≤ 50 ms | Paling lama separuh periode loop kendali |
| S41 | N2 | Pelanggaran batas, tanpa gangguan sinyal | 0 | Syarat gugur di B100 |
| S07 | N2 | Error saluran ukur | ≤ 1% rentang | Setara 0,2 K pada suhu LNG |
| S08 | N2 | Resolusi saluran ukur | ≤ 0,05% rentang | 20 kali lebih halus dari batas error |
| S13 | N3 | Error saluran perintah | ≤ 1% rentang | Sama dengan saluran ukur |
| S12 | N3 | Data hilang atau rusak | ≤ 0,1% | Paling banyak 1 dari 1.000 data |
| S19 | N2 | Jenis gangguan sinyal yang dapat diberikan | ≥ 4 | Bias, noise, kabel putus, valve macet |
| S20 | N2 | Akurasi bias yang diberikan | ±1% rentang | Diukur di saluran yang sama dengan S07 |
| S25 | N5 | Isian wajib dalam rekaman uji | 5 dari 5 | Uji dapat diulang dari rekamannya saja |
| S26 | N5 | Selisih antara tiga percobaan yang sama | ≤ 1% rentang | Tidak melebihi batas error saluran |

Merah muda: syarat gugur B100 (5). Lainnya: penentu keabsahan hasil uji (8). Semua baris wajib lulus.

Sumber: 45 spesifikasi di Lampiran C1–C6; alasan dan sumber tiap angka di Lampiran E

## Slide 12: Spesifikasi Produk (B200): target keselamatan dan kinerja
B200, Subbab 2.1.3, 2.1.4, dan 2.2
Lampiran: C1 daftar S01–S45; C3; C4; C5; C6; E 1/3 alasan; E 2/3; E 3/3; AN asal angka
Wajib lulus: batasan dan keselamatan (6)

| ID | Asal | Spesifikasi | Target | Alasan |
|---|---|---|---|---|
| S06 | N4 | Waktu masuk mode aman saat data tidak valid | ≤ 300 ms | Tiga periode loop kendali |
| S30 | Batasan | Daya listrik total | ≤ 30 W | Cukup dengan adaptor setara laptop |
| S31 | Batasan | Ukuran luar (mm) | ≤ 350 × 250 × 120 | Muat di satu meja lab |
| S32 | Batasan | Massa | ≤ 2,5 kg | Dapat dibawa satu orang |
| S33 | Batasan | Jumlah masukan daya DC | ≤ 2 | Adaptor bersertifikat tetap di luar alat |
| S34 | Batasan | Tegangan tertinggi di dalam alat | ≤ 20 V DC | Jauh di bawah batas aman 120 V DC [38] |

Spesifikasi kinerja: contoh 5 dari 26

| ID | Asal | Spesifikasi | Target | Alasan |
|---|---|---|---|---|
| S14 | N2 | Overshoot saat setpoint berubah | ≤ 15% | Setara 0,15 K pada suhu LNG |
| S15 | N1 | Settling time terhadap simulasi acuan | ≤ 120% | Perangkat fisik boleh 20% lebih lambat |
| S22 | N5 | Waktu memuat struktur kendali baru | ≤ 5 menit | Berganti struktur tanpa memprogram ulang |
| S28 | N4 | Waktu pasang sampai alat siap dipakai | ≤ 15 menit | Dipasang oleh orang luar tim |
| S37 | N1 | Error steady state model terhadap acuan | ≤ 5% rentang | Dua uji dibandingkan pada model yang sama |

19 dari 45 spesifikasi wajib lulus. 26 lainnya diuji dan dilaporkan sebagai temuan tentang sistem kendali atau model.
Target di atas diuji pada B500. Tiap spesifikasi juga punya nilai Ideal, yaitu sasaran bila waktu dan dana tidak dibatasi.

Sumber: 45 spesifikasi di Lampiran C1–C6; alasan dan sumber tiap angka di Lampiran E

## Slide 13: Metode Verifikasi (B200): prosedur dan kriteria keberhasilan
B200, Subbab 2.3
Lampiran: C14 rencana uji; F 1/3 prosedur uji; F 2/3; F 3/3
Kebutuhan N1–N5
Validasi pengguna
Spesifikasi S01–S45
Uji sistem (T-S01…T-S45)
Arsitektur (B300)
Uji integrasi antarmodul
Desain rinci (B300)
Uji unit, dengan stub

| Parameter | Metode dan prosedur | Jumlah percobaan | Kriteria lulus |
|---|---|---|---|
| Waktu, model kilang | ukur pin uji dengan logic analyzer 24 MHz | 1 jam; 10 titik; 8 loop | persentil 99 atau semua titik |
| Saluran, gangguan sinyal | beri 11 titik, baca multimeter 4½ digit | 11 titik × 6 saluran; 5 bias | semua titik ≤ batas |
| Kinerja kendali, batas | beri step dan skenario, olah log CV/MV | 5 loop × 3; 3 skenario | semua loop ≤ batas; S41 = 0 |
| Operasi, fisik | stopwatch, meter daya DC, termokopel | 3–30 kali | semua percobaan ≤ batas |

Tanggapan pengguna atas alat uji, 20 Des. 2026 (kutipan langsung)
“[...] menurut saya test bench ini produk yang menarik yang saya rasa sudah sejalan dengan diskusi saya di awal-awal dengan Pak Nur. [...] untuk tahap sekarang, kita construct dulu apa yang sudah direncanakan ini.”
Kondisi uji: suhu ruang 20–30 °C, warm-up 15 menit, mode AUTO, tanpa gangguan sinyal kecuali disebut lain.

Sumber: [45], [36] Bab 8; tabel per baris di Lampiran F; kutipan dari Catatan bimbingan [46]

## Slide 14: Konsep Sistem (B300): diagram level 0
B300, Subbab 2.1
Lampiran: I kilang nyata; AD data kilang
Spesifikasi
Level 0
Alternatif
Level 1
Perilaku
WBS dan Gantt
Konfigurasi struktur kendali
data, dimuat sebelum uji
Data model kilang
data, dimuat sebelum uji
Skenario gangguan proses
air laut 6–9 °C; gas 100–103%; N₂ ±0,002
Perintah pengguna
mulai, berhenti, mode, pilih
Gangguan sinyal manual
bias ±5%, noise, kabel putus, valve macet
Daya
DC, ≤ 2 masukan, ≤ 30 W
Gangguan lingkungan
suhu ruang 20–30 °C, EMI, ESD
Log CV/MV dan indeks kinerja
10 Hz; steady-state error, overshoot
Error sinyal terukur
% rentang (≤ 1%), ms
Peristiwa batas, mode, daerah
waktu dan jenis
Status
mode dan daerah, ≤ 1 s
Perkiraan kerugian J − J*
untuk diskusi, bukan spesifikasi
Panas
≤ 30 W ke ruang
Panah biru = sinyal atau data. Panah abu-abu = energi, lingkungan, atau keluaran tambahan.
Alat uji sistem kendali
Menjalankan sistem kendali terhadap model kilang secara real-time, memberi gangguan sinyal, dan merekam kinerjanya
Kinerja yang harus dipenuhi
Perintah keluar ≤ 100 ms
Error sinyal ≤ 1% rentang
Daya ≤ 30 W
Anggaran tunai ≤ Rp1,5 juta

Sumber: [45]; spesifikasi S01–S45

## Slide 15: Konsep Sistem (B300): alternatif dan konsep terpilih
B300, Subbab 2.2
Lampiran: B bobot kebutuhan; C asal konsep; D tradeoff

| Arsitektur | G1 Perangkat keras | G2 Anggaran | G3 Tanpa laptop | K1 Sinyal fisik | K2 Tepat waktu | K3 Akurasi model | K4 Mandiri | K5 Aspek fisik | K6 Kinerja kendali | Skor |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 Simulasi di satu komputer | × | ✓ | × | – | – | – | – | – | – | gugur |
| A2 Satu board untuk semua | ✓ | ✓ | ✓ | 1 | 3 | 4 | 4 | 5 | 3 | 3,24 |
| A3 Dua board, analog + digital | ✓ | ✓ | ✓ | 5 | 4 | 4 | 4 | 4 | 4 | 4,20 |
| A4 PLC industri + board kilang | ✓ | × | ✓ | – | – | – | – | – | – | gugur |
| A5 Dua board, digital saja | ✓ | ✓ | ✓ | 2 | 4 | 4 | 4 | 4 | 4 | 3,60 |
| Bobot (AHP) |  |  |  | 0,20 | 0,16 | 0,28 | 0,09 | 0,13 | 0,14 | 1,00 |

Skala: 5 memenuhi kolom Ideal, 3 memenuhi kolom TA, 1 tidak memenuhi. Alternatif yang gagal di syarat gugur (G) tidak diberi skor.
Bentuk produk terpilih: A3
Dua embedded board, tersambung lewat sinyal analog
Pembedanya sinyal analog (K1)
A3 tetap teratas walaupun tiap bobot diubah ±20%

Sumber: [41] subbab 3.3.6, [44], [36] Bab 7; rincian di Lampiran B, Lampiran C, dan Lampiran D

## Slide 16: Arsitektur Sistem (B300): subsistem dan antarmuka
B300, Subbab 2.3
Lampiran: C10 sinyal; K ICD; H 1/2 blok M4/M5; AK 2/2 waktu
Spesifikasi
Level 0
Alternatif
Level 1
Perilaku
WBS dan Gantt
Alat uji sistem kendali (enclosure M1)
M2 Board model kilang
model dinamik
Δt 50 ms
skenario, noise, valve macet
indeks kinerja
M4 Rantai sinyal
AI1–4: DAC → ADC
lewat kabel 1 m
AO1–2: sebaliknya
M3 Board pengendali
c = Hy tiap 1 s
5 loop PI, 100 ms
mode, rasio, log
M5 Panel gangguan
bias, noise, kabel putus
M6 Daya
19 V dan 5 V
link digital UART, D1–D4
Konfigurasi struktur kendali
file: H, cs, daerah, batas, PI, rasio
Data model kilang
file parameter model dinamik
Skenario gangguan proses
air laut 6–9 °C; gas 100–103%; N₂ ±0,002
Perintah pengguna
tombol mulai, berhenti, mode, pilih; knob*
Gangguan sinyal manual
bias ±5%, noise, kabel putus, valve macet
Daya
DC, ≤ 2 masukan, ≤ 30 W
Gangguan lingkungan
suhu ruang 20–30 °C, EMI, ESD
Log CV/MV dan indeks kinerja
10 Hz; steady-state error, overshoot
Error sinyal terukur
% rentang (≤ 1%), ms
Peristiwa batas, mode, daerah
waktu dan jenis
Status
mode dan daerah, ≤ 1 s; layar, LED, ponsel
Perkiraan kerugian J − J*
untuk diskusi, bukan spesifikasi
Panas
≤ 30 W ke ruang
Cara kerja: board kilang mengirim nilai ukur lewat rantai sinyal, lalu board pengendali menghitung perintah dan mengirimnya kembali. Panel gangguan mengubah sinyal di tengah jalur, dan kejadiannya terekam di log.
* Rotary knob, tambahan setelah B300: putar = pilih, tekan = konfirmasi

Sumber: [47], [48], [35] Bab 6; fungsi tiap modul di Lampiran Q

## Slide 17: Dekomposisi Sistem (B300): fungsi, masukan, dan luaran modul
B300, Subbab 3.1
Lampiran: Q alur sinyal; C7 DFD M3; C8 M2, M4–M6; C10 sinyal; K ICD

| Modul | Masukan | Fungsi | Luaran | Realisasi dan alasannya |
|---|---|---|---|---|
| M1 Enclosure | modul M2–M6 | Melindungi modul dan membuang panas | alat siap pakai di meja lab | mekanik |
| M2 Board kilang | perintah, konfigurasi, skenario | Menghitung model tiap 50 ms, mencatat indeks kinerja | nilai ukur, log | software: parameter dan skenario dapat diganti |
| M3 Board pengendali | nilai ukur, konfigurasi, tombol, rotary knob* | Memeriksa data, c = Hy, PI, pengelola mode, log | perintah, status, log | software: struktur kendali dapat diganti |
| M4 Rantai sinyal | nilai digital dari board pengirim | Mengubah 4 sinyal ukur dan 2 perintah menjadi tegangan, lalu membacanya | nilai terbaca dengan error fisik | hardware: error fisiknya yang ingin diukur |
| M5 Panel gangguan | setelan pengguna | Memberi bias, noise, kabel putus, dan valve macet | sinyal terganggu, posisi sakelar | bias dan kabel putus di hardware, lainnya software |
| M6 Daya | listrik dari 2 adaptor | Membagi dan mengamankan daya | 19 V untuk M2, 5 V untuk M3 | hardware |

Antarmuka antarmodul

| Sinyal | Jenis | Arah | Rentang | Laju |
|---|---|---|---|---|
| 4 sinyal ukur (AI1–AI4) | analog | M2 → M4 → M3 | 0–3,0 V | 10 Hz |
| 2 sinyal perintah (AO1–AO2) | analog | M3 → M4 → M2 | 0–3,0 V | 10 Hz dan 1 Hz |
| Data ukur dan perintah lain (D1, D2) | digital | M2 ↔ M3 | ≤ 120 B per frame | 10 Hz |
| Konfigurasi dan log (D3, D4) | digital | M2 ↔ M3 | D3 sekali muat, D4 64 B | D4 1 Hz |

* Tambahan setelah B300

Sumber: dokumen B300 Tabel 3 dan Lampiran C; rincian tiap modul di Lampiran Q

## Slide 18: Cara Kerja Sistem (B300): algoritma board pengendali (M3)
B300, Subbab 2.1 dan 3.1
Lampiran: C7 DFD M3; U noise; V 17 pengukuran; W c = Hy; X pasangan; Y daerah; AI pasangan; AA PI; AF instrumen
[Grafik, x: y]
- kerugian: 4: 18.85; 5: 7.99; 6: 4.36; 7: 3.43; 8: 2.96; 9: 2.64; 10: 2.45; 11: 2.3; 12: 2.24; 13: 2.2; 14: 2.19; 15: 2.17; 16: 2.16; 17: 2.16
17 pengukuran (y)
3 suhu gas, 7 tekanan, 4 laju alir, 3 suhu kompresor
Gabungan c = Hy
4 variabel terkendali, dihitung tiap 1 s
Pengendali PI
menjaga c dan 5 suhu tetap di setpoint
12 perintah
ke kompresor, valve, dan setpoint tekanan
Tugas dua belas perintah

| Tugas | Jumlah | Cara |
|---|---|---|
| Menjaga suhu LNG dan empat superheat (selisih suhu uap di atas titik jenuh) | 5 | loop PI tiap 100 ms, aturan SIMC (Lampiran AA) |
| Menahan batas yang selalu aktif: daya motor LR, tekanan kondensor PR, tekanan keluar SR | 3 | dijaga di nilai batasnya |
| Mendekatkan operasi ke optimum | 4 | c dijaga konstan tiap 1 s (Lampiran X) |

Kerugian rata-rata menurut jumlah pengukuran

Sumber: [1], [4] hlm. 142; hasil simulasi pada titik nominal, noise dari studi LNG (Lampiran U)

## Slide 19: Cara Kerja Sistem (B300): mode kerja alat uji
B300, Subbab 3.2
Lampiran: C7 DFD M3; C8 diagram alir M2; C9 siklus kendali; G DFMEA; AJ kabel putus; AJ 3/3 FAULT; AR INIT
INIT
periksa konfigurasi
MANUAL
perintah dari pengguna
AUTO
SOC dan PI bekerja
BACKUP
perintah terakhir ditahan
FAULT
keluar hanya lewat reset
nyala
konfigurasi valid,
kalibrasi lulus
tombol, data valid
tombol, tanpa lonjakan
data tidak valid:
umur > 200 ms, CRC,
atau di luar rentang
(≤ 300 ms)
data valid ≥ 2 s
+ konfirmasi
> 10 s
reset
semua mode:
hash, suhu,
watchdog
Perilaku bagian lain
Board kilang (M2)
diagram alir satu hitungan model
Buka C8
Board pengendali (M3)
alur data dari sinyal ukur ke perintah
Buka C7
Satu siklus kendali
urutan kejadian dalam 100 ms
Buka C9

Sumber: [11], [36] Bab 14; dokumen B100 Tabel 8; S06, S18

## Slide 20: Dekomposisi Sistem (B300): pemilihan board dan konverter
B300, Subbab 3.2 dan Lampiran A
Lampiran: B bobot; C asal konsep; C10 daftar sinyal; H 1/2 blok M4/M5; H 2/2 enclosure; O tempat beli; AM harga board

| Board kilang | B0 Akurasi | B1 Periode | B2 Daya | B3 Nyala | B4 File | B5 I/O | B6 Ukuran | Skor |
|---|---|---|---|---|---|---|---|---|
| Jetson Orin Nano* | 5 | 5 | 2 | 3 | 5 | 4 | 3 | 4,38 |
| Raspberry Pi 3 Model B | 2 | 3 | 3 | 4 | 5 | 4 | 4 | 3,24 |
| ESP32 kedua | – | – | – | – | – | – | – | gugur |
| Bobot | 0,24 | 0,29 | 0,06 | 0,04 | 0,08 | 0,23 | 0,06 | 1,00 |


| Board pengendali | B1 Periode | B2 Daya | B3 Nyala | B4 File | B5 I/O | B6 Ukuran | Skor |
|---|---|---|---|---|---|---|---|
| ESP32-DevKitC V4 | 5 | 5 | 5 | 3 | 4 | 5 | 4,49 |
| Raspberry Pi 3 Model B | 2 | 3 | 4 | 5 | 4 | 4 | 3,26 |
| Jetson Orin Nano | 2 | 2 | 3 | 5 | 4 | 3 | 3,05 |
| Bobot | 0,38 | 0,08 | 0,05 | 0,10 | 0,31 | 0,08 | 1,00 |

* Bersyarat sampai S01 diukur di awal B400. ESP32 kedua: memori tidak cukup.

| Konverter | Datasheet | Hasil |
|---|---|---|
| ADC bawaan ESP32 | error ≈ 2,6% [56] | gagal S07 |
| ADC 12 bit ADS1015 | resolusi 0,067% | gagal S08 |
| ADC 16 bit ADS1115 | error 0,15% [47] | lulus |
| DAC bawaan ESP32 | resolusi 0,43% [56] | gagal S08 |
| DAC PWM + filter | ripple atau tunda | belum |
| DAC 12 bit MCP4728 | harus diimpor | gugur |
| DAC 12 bit MCP4725 | 0,81 mV/kode [48] | lulus |

Lulus = menurut hitungan, belum diukur

Sumber: [47], [48], [56], [58]; konsep dan perbandingan di Lampiran C; harga di Lampiran AM

## Slide 21: Verifikasi Desain (B300): anggaran error, latensi, daya, dan suhu
B300, Lampiran B
Lampiran: C9 siklus kendali; C11 daya, termal; G DFMEA; H termal; AA PI; AB simulasi; AH arti error; AJ kabel putus; AK letak error; AO latensi

| Error saluran ukur (rentang 3,0 V) | Dasar | mV |
|---|---|---|
| Sisa INL dan DNL DAC setelah kalibrasi | DNL ±0,75 LSB [48] | 0,60 |
| Kuantisasi DAC | ±0,5 LSB [48] | 0,40 |
| Drift gain DAC, ±10 K | 3 ppm/K [48] | 0,09 |
| Drift VDD 3,3 V (referensi DAC), ±10 K | 50 ppm/K | 1,50 |
| Offset buffer op-amp setelah kalibrasi | nilai rancangan | 0,10 |
| Pembebanan filter RC oleh ADC | 0,017% [47] | 0,05 |
| Drop tegangan ground | [35] Bab 6 | 0,25 |
| INL dan noise ADC | 1 LSB + 1 LSB [47] | 0,25 |
| Ketidakpastian multimeter 4½ digit | 0,05% + 2 digit | 1,70 |
| Jumlah desain / dengan multimeter | 0,11% / 0,16% | 3,24 / 4,94 |


| Latensi (kirim frame → perintah) | ms |
|---|---|
| Frame D1 di kabel | 2,6 |
| Periksa CRC, nomor urut, umur | 0,5 |
| c = Hy, PI, pembatas (5 loop) | 5,0 |
| Frame D2 di kabel | 1,5 |
| Tulis DAC lewat I2C | 0,5 |
| Cadangan jitter task | 1,0 |
| Jumlah (batas 100 ms) | 11,1 |

Daya maksimum
26,0 W
batas 30 W
Kenaikan suhu
≈ 18 K
batas 15 K, perlu kipas
Semua angka hasil hitungan, belum diukur.

Sumber: [47], [48], [35], [36] Bab 8; perhitungan rancangan; arti error dalam kelvin di Lampiran AH

## Slide 22: Dekomposisi Sistem (B300): daftar komponen dan biaya
B300, Lampiran D
Lampiran: C13 ekonomi; J jam kerja; O tempat beli; AM harga board

| Item | Jml | Harga satuan (Rp) | Subtotal (Rp) | Lead time | Sumber |
|---|---|---|---|---|---|
| Jetson Orin Nano Super Developer Kit, adaptor 19 V | 1 | 11.650.000 | 11.650.000 | tersedia | [T1]; [57], [58] |
| ESP32-DevKitC V4 WROOM-32D | 1 | 115.000 | 115.000 | tersedia | [T2] |
| Modul ADC 16 bit ADS1115 | 2 | 25.000 | 50.000 | 2–3 hari | [T3] |
| Modul DAC 12 bit MCP4725 | 6 | 21.000 | 126.000 | 2–3 hari | [T4] |
| OLED 0,96 inci I2C | 2 | 35.000 | 70.000 | 2–3 hari | [T5] |
| Op-amp MCP6002, R 1 kΩ, C 10 µF | 1 | 50.000 | 50.000 | 1 hari | [T6], (p) |
| PCB rantai sinyal + panel gangguan, 2 × 100 cm² | 2 | 120.000 | 240.000 | 2 minggu | [60]; [T7] |
| Sakelar, sakelar putar bias, tombol, LED | 1 | 120.000 | 120.000 | 2–3 hari | [T8] [T9], (p) |
| Sakelar daya, LED daya, polyfuse 5 V | 1 | 25.000 | 25.000 | 2–3 hari | (p) |
| Konektor berkunci, kabel twisted pair | 1 | 55.000 | 55.000 | 2–3 hari | [T10] [T11] |
| Enclosure ABS, panel depan, dudukan | 1 | 250.000 | 250.000 | 1 minggu | [T12], (p) |
| Adaptor 5 V 2 A dan kabel USB | 1 | 60.000 | 60.000 | 2–3 hari | [T13] |
| Kartu microSD 32 GB | 1 | 88.000 | 88.000 | 2–3 hari | [T14] |
| Nilai seluruh sistem |  |  | 12.899.000 |  |  |
| Anggaran tunai, dengan kontingensi 10% |  |  | 1.247.500 |  | batas Rp1.500.000 |
| Rotary knob (tambahan setelah B300) | 1 | 21.000 | 21.000 | 2–3 hari | [T17] |
| Kabel USB-A untuk panel (tambahan setelah B300) | 1 | 38.000 | 38.000 | 2–3 hari | [T18] |

Jetson dan ESP32 sudah tersedia. Dengan harga 30 Des. 2026 dan dua tambahan ini, anggaran tunai Rp1.479.689 (Lampiran O).

Sumber: toko T1–T18 di Lampiran O; [60], [57], [58]; (p) = harga Jaya Plaza, perkiraan

## Slide 23: Keterkaitan B100, B200, dan B300: matriks ketertelusuran
B200, Lampiran E; B300, Lampiran F
Lampiran: E 1/3 alasan spesifikasi; E 2/3; E 3/3; F 1/3 prosedur uji; F 2/3; F 3/3

| B100, mengapa: masalah → kebutuhan | B200, apa: spesifikasi | B300, bagaimana: elemen desain |
|---|---|---|
| P1 → O1 → N1 Kinerja ekonomi → F1 Penyesuaian operasi | S04, S11, S15, S37, S38, S40, S43, S44, S45 | Model dinamik (M2.1), skenario (M2.3), siklus kendali (M3) |
| P2 → O2 → N2 Pemenuhan batas → F2 Pembatasan operasi | S07, S08, S09, S14, S16, S17, S19, S20, S21, S41, S42 | Aturan daerah (M3.2), selektor (M3.3), rantai sinyal (M4), panel gangguan (M5) |
| P3 → O3 → N3 Perintah tepat waktu → F3 Pembaruan perintah | S01, S02, S03, S05, S10, S12, S13, S39 | Δt 50 ms (M2), siklus 100 ms dan 1 s (M3), rantai sinyal (M4) |
| P4 → O4 → N4 Kemudahan penggunaan → F4 Status dan mode | S06, S18, S23, S24, S28 | Pengelola mode (M3.5), layar dan LED (M3), file dan ponsel (M2.5) |
| P5 → O5 → N5 Bukti kinerja → F5 Perekaman hasil | S22, S25, S26, S27, S29, S35, S36 | Log (M3.6), indeks kinerja (M2.6), file dan ponsel (M2.5) |
| Batasan B100 | S30, S31, S32, S33, S34 | Daya (M6), enclosure (M1) |

Ke-45 spesifikasi punya asal dan uji (T-S01…T-S45).

Sumber: B200 Tabel E1; B300 Tabel F1; daftar S01–S45 di C1–C6

## Slide 24: Proof of Concept (PoC): simulasi alat uji
B300, Subbab 4
Lampiran: C14 rencana uji; C14 uji awal; AB respons simulasi; AJ kabel putus; W c = Hy
[Gambar: Tangkapan layar simulasi alat uji: ponsel, enclosure terbuka dengan rotary knob di panel depan, flash drive USB, dan multimeter]
Tangkapan layar simulasi, bukan foto alat. * Tambahan setelah B300

| Bagian alat | Yang dijalankan di PoC |
|---|---|
| Kilang | model dinamik kilang, dihitung tiap 50 ms |
| Pengendali | kode C yang sama dengan kode untuk ESP32 |
| Sinyal | DAC, kabel, ADC, dan UART ditirukan |
| SOC | c = Hy mengatur setpoint saat gas dan air laut berubah |
| Konfigurasi* | file dari USB dipilih dengan rotary knob |
| Mode | INIT, MANUAL, AUTO, BACKUP, FAULT |
| Gangguan | kabel putus, bias, noise, valve macet |

Ditunjukkan oleh simulasi
Urutan mode dan pengaman berjalan sesuai rancangan. Pada 9 kombinasi laju gas dan suhu air laut, operasi dengan SOC berakhir di dalam batas, walaupun ΔT sempat di bawah 2 K saat gangguan besar.
Belum dibuktikan
Error sinyal analog, waktu hitung di board kilang, dan kestabilan UART. Ketiganya diukur di perangkat keras pada awal B400 (Lampiran C14).

Sumber: simulasi tim, 2 Jan. 2027 (Lampiran AB); [41] subbab 2: PPA menghasilkan prototipe awal atau setidaknya simulasi total

## Slide 25: Proof of Concept (PoC): empat fitur utama
B300, Subbab 4
Lampiran: C6 model kilang; AJ kabel putus; AH error dan suhu; W c = Hy; Y daerah
[Gambar: Kabel sinyal AI1 terlepas dari soket]
1. Kabel dicabut
Kabel AI1, pembawa suhu LNG, dilepas dari soketnya.
[Gambar: Layar pengendali menampilkan mode BACKUP]
2. Pindah ke BACKUP
Perintah terakhir ditahan. Setelah 10 s tanpa sinyal, mode menjadi FAULT.
[Gambar: Ponsel menampilkan suhu terbaca dan suhu sebenarnya saat ada bias]
3. Bias sensor +5%
Terbaca normal, tetapi suhu sebenarnya turun sekitar 1 K.
[Gambar: Ponsel membandingkan delta T dengan SOC dan tanpa SOC]
4. Gas naik 1,5%
Dengan SOC ΔT 3,3 K. Tanpa SOC ΔT 1,1 K, melanggar batas.
Simulasi, bukan pengukuran. Tanpa SOC = semua perintah lain ditahan pada nilai awal.

Sumber: tangkapan layar simulasi tim, 2 Jan. 2027; ΔT = selisih suhu terkecil di penukar panas, batas 2 K

## Slide 26: Rencana Pengerjaan: Gantt chart dan kurva S sampai EE Days
B300, Subbab 4
Lampiran: C15 WBS; C16; AP jaringan kerja; J jam kerja
1.1 Tanda tangan B200 dan B300 (B+Y)
1.2 Validasi masalah dengan pengguna (B)
2.1 Model kilang di board, ukur S01 (Y)
2.2 Rantai sinyal 1 kanal, ukur S07 (B)
2.3 Link UART, ukur S12 dan S05 (B)
3.1 Desain skema dan PCB M4/M5 (B)
3.2 Pesan dan kirim PCB (B)
3.3 Pengadaan modul BOM (Y)
3.4.1 Perangkat lunak M3: c = Hy, PI (B)
3.4.2 Perangkat lunak M3: mode, log (B)
3.5 Perangkat lunak board kilang M2 (Y)
3.6 Enclosure, panel depan, ventilasi (Y)
3.7 Rakit PCB, uji unit M4/M5 (B)
3.8 Integrasi dan kalibrasi (B+Y)
3.9 Dokumen B400 (B+Y)
4.1.1 Uji verifikasi A, B, G (B+Y)
4.1.2 Uji verifikasi C–F, H, I (B+Y)
4.2 Uji ketahanan 8 jam (Y)
4.3 Validasi dengan pengguna (B)
4.4 Dokumen B500 (B+Y)
5.1 Makalah, poster, video (B+Y)
5.2 Finalisasi, tanda tangan (B+Y)
Merah = float ≤ 1 minggu. Garis biru muda = float. Abu-abu = libur. Hijau = kurva S. Tanggal = hari Senin. *Perkiraan 21–25 Juni menurut EE Days 2025 dan 2026 [77], [78]. Monev menunggu jadwal resmi.
selesai
P1
18/1
P2
25/1
W1
1/2
W2
8/2
W3
15/2
W4
22/2
W5
1/3
libur
8/3
W6
15/3
W7
22/3
W8
29/3
W9
5/4
W10
12/4
W11
19/4
W12
26/4
W13
3/5
W14
10/5
W15
17/5
W16
24/5
31/5
7/6
14/6
21/6
Juni
3 mgg
2 mgg
1 mgg
2 mgg
2 mgg
1 mgg
3 mgg
2 mgg
4 mgg
2 mgg
1 mgg
1 mgg
1 mgg
2 mgg
2 mgg
1 mgg
1 mgg
1 mgg
1 mgg
1 mgg
27%
71%
96%
Imlek 5–6 Feb.
Nyepi, Idulfitri 8–15 Mar.
UTS 29/3–2/4
Kenaikan 6 Mei
Iduladha, Waisak 17–20 Mei
Tim mulai 18 Jan.
Kuliah 1 Feb.
Monev B400, W8
Monev B500, W14
B-series, W16
EE Days*

Sumber: [41] subbab 7.2, 7.3; [40]; [76]; jalur kritis dari WBS

## Slide 27: Rencana Pengerjaan: risiko proyek dan batas produk
B300, Lampiran E
Lampiran: AP jaringan kerja; C6 model kilang; C12 keselamatan; G DFMEA; AC pemeriksaan model

| Risiko | P | D | P×D | Pemicu | Mitigasi | PJ |
|---|---|---|---|---|---|---|
| Model dinamik terlambat atau belum stabil | 4 | 5 | 20 | waktu hitung belum terukur di akhir W1 | Uji di laptop dulu; Δt 100 ms; kurangi lingkup | Y |
| Board kilang tidak memenuhi S01 | 3 | 5 | 15 | waktu hitung > 10% Δt pada uji awal | Ringkas model; Δt 100 ms bila S39 diubah | Y |
| PCB terlambat | 3 | 4 | 12 | belum tiba 2 minggu sejak dipesan | Pesan 4 Feb., paling lambat 12 Feb.; perfboard | B |
| Baca-tulis I2C terlalu lama | 3 | 4 | 12 | baca ADC + tulis DAC > 2,5 ms per Δt | Thread terpisah; DAC dibagi ke 2 bus I2C | Y |
| Masukan pengguna terlambat | 3 | 3 | 9 | belum diterima sampai W1 | Pembimbing akademik sebagai pengganti | B |
| Panas di dalam enclosure | 2 | 4 | 8 | naik > 15 K atau throttling | Ventilasi, mode 15 W, kipas 5 V | Y |
| Error DAC melebihi anggaran | 2 | 3 | 6 | uji awal > 0,5% setelah kalibrasi | Kalibrasi 11 titik, DAC cadangan | B |
| Harga modul naik | 2 | 2 | 4 | anggaran tunai > Rp1,5 juta | Beli op-amp dan sakelar di Jaya Plaza | Y |

Batas produk
Diuji di lab (TRL 4)
Tidak tersambung ke kilang
Tidak untuk keputusan operasi
P = peluang, D = dampak, skala 1–5 menurut penilaian tim. PJ = penanggung jawab.

Sumber: [36] Bab 4, 14

## Slide 28: Mengapa SOC perlu diuji?
B200, Lampiran C (bukan spesifikasi)
Lampiran: A angka model; T komposisi; AC pemeriksaan model; AE angka latar; AH arti error; AL sensor suhu; AQ back-off
Seberapa jauh SOC dari biaya operasi terendah?
Selisih biaya operasi kilang terhadap biaya terendah J*, kasus terburuk menurut simulasi
Simulasi ideal
hanya noise ukur
0,65
USD/jam
hampir sama dengan biaya terendah
Error suhu LNG 0,4 K
diandaikan, dengan back-off
281,4
USD/jam
1,54% dari J*
Error suhu LNG 0,6 K
diandaikan, back-off sama
417,2
USD/jam
2,29% dari J*
Perangkat keras
error sebenarnya
?
Belum diketahui, jadi harus diukur
Jadi, SOC perlu diuji di perangkat keras
Alat uji mengukur error sinyal, waktu tunda, dan pengaruhnya pada kinerja SOC. Tanpa pengujian, selisih dari biaya terendah hanya berupa dugaan.
Error kecil, pengaruhnya besar
0,2 K lebih besar = 136 USD/jam, atau ≈ 1,09 juta USD per tahun (Lampiran AE)
J* = 18.219,95 USD/jam. Back-off = jarak aman dari batas proses, dan pengaruhnya saja 147,9 USD/jam. Angka simulasi ini menunjukkan skala, bukan janji penghematan atau data kilang.

Sumber: simulasi model proses (Lampiran A); harga dan waktu operasi di Lampiran AE

## Slide 29: Kesimpulan: keterkaitan B100, B200, dan B300
Penutup
Lampiran: L dokumen; M singkatan; N 1/3 referensi; N 2/3; N 3/3; X pasangan; Y daerah; AI 2/3 perpindahan
B100: mengapa diperlukan
Operasi menjauh dari optimum karena dua sebab. SOC dipilih untuk sebab 1.
B200: apa yang harus dicapai
Alat uji HIL untuk mengukur sebab 2, dengan 45 spesifikasi, 19 wajib lulus.
B300: bagaimana dirancang
Arsitektur A3 (skor 4,20). Hitungan: error 0,11%, latensi 11,1 ms, daya 26,0 W, tunai Rp1.247.500.

| Kapan | Rencana berikutnya |
|---|---|
| 18 Jan.–5 Feb. | Uji awal perangkat keras: S01, S07, S08, S05, S12, S23 |
| W2 | Satu loop tertutup di perangkat keras (suhu LNG) |
| W1–W8 | Implementasi, verifikasi pasangan c dan pindah daerah; Monev B400 sekitar UTS |
| W7–W14 | Pengujian; Monev B500 |
| W16, Juni | Dokumen B ditandatangani; EE Days |


Sumber: [41] subbab 6.1, 7.2

## Slide 30: Demonstrasi Proof of Concept

## Slide 31: Proof of Concept (PoC): video demonstrasi
[Video: demo PoC, sekitar 2 menit, tanpa suara, tersimpan di file PowerPoint. Di PDF hanya sampulnya.]

Sumber: rekaman simulasi tim, 2 Jan. 2027. Simulasi, bukan pengukuran.

## Slide 32: LNG Control (judul)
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

## Slide 33: Daftar lampiran dan slide cadangan
Lampiran
Kembali: ← slide 29
Slide cadangan
C1 Waktu alat uji dan sistem kendali 34
C2 Saluran sinyal 35
C3 Kinerja kendali dan injeksi gangguan 36
C4 Operasi dan pencatatan data 37
C5 Fisik, daya, dan lingkungan 38
C6 Model kilang dan gangguan proses 39
C7 DFD level 2 board pengendali (M3) 40
C8 Modul M2, M4, M5, M6 41
C9 Satu siklus kendali 100 ms 42
C10 Daftar sinyal dan antarmuka 43
C11 Daya, termal, ukuran, dan massa 44
C12 Keselamatan, keandalan, dan standar 45
C13 Ekonomi dan kemudahan produksi 46
C14 Rencana uji, validasi, dan uji awal 47
C15 Struktur rincian kerja (WBS) 49
C16 Struktur rincian kerja (WBS), lanjutan 50
Rincian produk dan proses
A Hasil model proses 51
B Hierarki kebutuhan dan asal bobot 52
C Asal dan perbandingan konsep 53
D Tradeoff spesifikasi 54
E Alasan dan sumber spesifikasi 55
F Prosedur verifikasi spesifikasi 58
G Analisis mode kegagalan (DFMEA) 61
H Rantai sinyal dan enclosure 62
I Alur data kilang dan pembanding 64
J Jam kerja dan kurva S 65
K Susunan frame data UART (ICD) 66
L Dokumen dan lisensi 67
M Daftar singkatan 68
N Referensi 69
O Tempat membeli komponen 72
P Dasar bentuk produk 73
Q Alur satu sinyal antarmodul 74
AJ Kabel putus dan output FAULT 104
AK Letak error dan waktu hitung 107
AL Ketelitian sensor suhu LNG 109
AM Harga dan pembanding board 110
AN Separuh dan dua kali nilai TA 111
Dasar teori dan bukti pustaka
R Dua sebab menjauh dari optimum 75
S Derajat kebebasan dan komposisi 76
T Pengaturan komposisi refrigeran 77
U Besar noise dan jumlah pengukuran 79
V Pemilihan 17 pengukuran 80
W Self-optimizing control dan matriks H 81
X Tugas 12 perintah dan lapisan kendali 83
Y Daerah batas aktif dan perpindahan 85
Z Perbandingan metode kendali 87
AA Aturan tuning PI 89
AB Respons suhu LNG pada simulasi 90
AC Pemeriksaan model proses 91
AD Data publik kilang Hammerfest 93
AE Sumber angka latar 95
AF Instrumen ukur kompresor 96
AG Alat uji HIL pada penelitian lain 97
AH Hubungan error sinyal dan suhu LNG 100
AI RGA, perpindahan daerah, tabel setpoint 101
AO Hitungan latensi UART dan I2C 114
AP Jaringan pekerjaan dan float 116
AQ Back-off dan biaya 117
AR Konfigurasi dan pemeriksaan INIT 118
Klik baris untuk membuka slide. Nomornya di kanan. C1–C16 merinci slide utama, A–AR berisi lampiran.

## Slide 34: Waktu alat uji dan sistem kendali
Cadangan C1, B200, Subbab 2.2 (register 1/6): A Waktu alat uji dan sistem kendali
Kembali: ← slide 11; ← slide 12; ← slide 23; daftar lampiran

| ID | Besaran | TA | Ideal | N | Instrumen uji |
|---|---|---|---|---|---|
| S01 | Waktu hitung model (% dari Δt) | ≤ 10% | ≤ 5% | N3 | pin uji + logic analyzer |
| S02 | Periode scan loop PI | 100 ms | 50 ms | N3 | pin uji + logic analyzer |
| S03 | Jitter periode scan (persentil 99) | ≤ 10 ms | ≤ 1 ms | N3 | logic analyzer 24 MHz [61] |
| S04 | Periode lapisan SOC (c = Hy) dan kendali rasio | 1 s | 1 s | N1 | logic analyzer |
| S05 | Latensi: frame ukur diterima → perintah keluar | ≤ 100 ms | ≤ 20 ms | N3 | logic analyzer |
| S06 | Waktu dari data tidak valid sampai BACKUP | ≤ 300 ms | ≤ 250 ms | N4 | logic analyzer |

Kondisi uji: 20–30 °C, warm-up 15 menit, mode AUTO tanpa injeksi gangguan sinyal.

Sumber: dokumen B100 dan simulasi model proses; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus

## Slide 35: Saluran sinyal
Cadangan C2, B200, Subbab 2.2 (register 2/6): B Saluran sinyal
Kembali: ← slide 11; daftar lampiran

| ID | Besaran | TA | Ideal | N | Instrumen uji |
|---|---|---|---|---|---|
| S07 | Error saluran ukur analog setelah kalibrasi | ≤ 1% rentang | ≤ 0,1% rentang | N2 | multimeter 4½ digit + log |
| S08 | Resolusi saluran ukur analog | ≤ 0,05% rentang | ≤ 0,002% rentang | N2 | log kode ADC 10 Hz + skrip |
| S09 | Jumlah sinyal ukur analog | ≥ 4 | ≥ 14 | N2 | daftar sinyal + log |
| S10 | Jumlah sinyal perintah analog | ≥ 2 | ≥ 16 | N3 | daftar sinyal + log |
| S11 | Total sinyal ukur (analog + digital) | 31 | 31 | N1 | log + skrip |
| S12 | Data hilang atau rusak tanpa injeksi gangguan | ≤ 0,1% | ≤ 0,01% | N3 | log + skrip |
| S13 | Error saluran perintah analog setelah kalibrasi | ≤ 1% rentang | ≤ 0,1% rentang | N3 | multimeter 4½ digit + log |

1% rentang suhu LNG = 0,2 K, dan 0,05% = 0,01 K.

Sumber: dokumen B100 dan simulasi model proses; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus

## Slide 36: Kinerja sistem kendali dan injeksi gangguan sinyal
Cadangan C3, B200, Subbab 2.2 (register 3/6): C dan D
Kembali: ← slide 11; ← slide 12; daftar lampiran

| ID | Besaran | TA | Ideal | N | Instrumen uji |
|---|---|---|---|---|---|
| S14 | Overshoot pada step setpoint 5% rentang | ≤ 15% | ≤ 5% | N2 | log CV 10 Hz + skrip |
| S15 | Settling time 2%, dibanding simulasi acuan | ≤ 120% | ≤ 105% | N1 | log CV + skrip |
| S16 | Waktu pindah daerah operasi R1 ↔ R2 | ≤ 3 s | ≤ 1 s | N2 | log mode dan daerah |
| S17 | Salah pindah daerah akibat noise, per jam | ≤ 1 | 0 | N2 | log daerah 10 Hz + skrip |
| S18 | Lonjakan perintah saat AUTO ↔ MANUAL | ≤ 1% rentang | ≤ 0,1% rentang | N4 | log perintah 10 Hz + skrip |
| S19 | Jenis gangguan sinyal: bias, noise, kabel putus, valve macet | ≥ 4 | ≥ 6 | N2 | log peristiwa + daftar periksa |
| S20 | Akurasi bias yang diberikan | ±1% rentang | ±0,1% rentang | N2 | multimeter + log |
| S21 | Rentang injeksi bias | ±5% rentang | ±10% rentang | N2 | multimeter |


Sumber: dokumen B100 dan simulasi model proses; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus

## Slide 37: Operasi dan pencatatan data
Cadangan C4, B200, Subbab 2.2 (register 4/6): E Pengoperasian dan rekaman
Kembali: ← slide 11; ← slide 12; daftar lampiran

| ID | Besaran | TA | Ideal | N | Instrumen uji |
|---|---|---|---|---|---|
| S22 | Waktu ganti struktur kendali tanpa pemrograman ulang | ≤ 5 menit | ≤ 1 menit | N5 | stopwatch |
| S23 | Waktu nyala sampai siap uji, tanpa komputer luar | ≤ 120 s | ≤ 60 s | N4 | stopwatch |
| S24 | Waktu update tampilan status | ≤ 1 s | ≤ 0,2 s | N4 | logic analyzer |
| S25 | Isi wajib log: hash, skenario, CV/MV, event, indeks kinerja | 5 dari 5 | 5 dari 5 | N5 | skrip audit log |
| S26 | Selisih CV steady state antar 3 uji | ≤ 1% rentang | ≤ 0,1% rentang | N5 | log + skrip |
| S27 | Error indeks terhadap hitung ulang dari log | ≤ 1% | ≤ 0,1% | N5 | log + skrip |
| S28 | Waktu pasang sampai AUTO, oleh orang luar tim | ≤ 15 menit | ≤ 5 menit | N4 | stopwatch |
| S29 | Operasi tanpa FAULT, reset, atau kehilangan log | ≥ 8 jam | ≥ 24 jam | N5 | log + skrip |


Sumber: dokumen B100 dan simulasi model proses; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus

## Slide 38: Fisik, daya, dan lingkungan
Cadangan C5, B200, Subbab 2.2 (register 5/6): F Fisik, daya, dan lingkungan
Kembali: ← slide 12; daftar lampiran

| ID | Besaran | TA | Ideal | N | Instrumen uji |
|---|---|---|---|---|---|
| S30 | Daya listrik total | ≤ 30 W | ≤ 20 W | bts | meter daya DC |
| S31 | Ukuran luar (p × l × t) | ≤ 350 × 250 × 120 mm | ≤ 300 × 200 × 80 mm | bts | jangka sorong |
| S32 | Massa tanpa adaptor | ≤ 2,5 kg | ≤ 1,5 kg | bts | timbangan digital |
| S33 | Jumlah adaptor eksternal | ≤ 2 | 1 | bts | inspeksi |
| S34 | Tegangan maksimum dalam enclosure | ≤ 20 V DC | ≤ 20 V DC | bts | multimeter |
| S35 | Suhu ruang saat alat diuji | 20–30 °C | 15–35 °C | N5 | termometer ruang + log |
| S36 | Kenaikan suhu dalam enclosure | ≤ 15 K | ≤ 10 K | N5 | termokopel + log suhu board |

bts = batasan dari B100.

Sumber: dokumen B100 dan simulasi model proses; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus

## Slide 39: Model kilang, kinerja di model, dan gangguan proses
Cadangan C6, B200, Subbab 2.2 (register 6/6): G, H, dan I
Kembali: ← slide 11; ← slide 12; ← slide 25; ← slide 27; daftar lampiran

| ID | Besaran | TA | Ideal | N | Instrumen uji |
|---|---|---|---|---|---|
| S37 | Error steady state model kilang terhadap model proses | ≤ 5% rentang | ≤ 1% rentang | N1 | log model + titik acuan |
| S38 | Selisih konstanta waktu loop terhadap model acuan | ±20% | ±5% | N1 | log model + skrip identifikasi |
| S39 | Periode hitung model kilang (Δt) | ≤ 50 ms | ≤ 10 ms | N3 | pin uji + logic analyzer |
| S40 | Steady-state error CV di model | ≤ 1% rentang | ≤ 0,1% rentang | N1 | log nilai proses + skrip |
| S41 | Jumlah pelanggaran batas proses tanpa injeksi gangguan | 0 | 0 | N2 | log model + skrip |
| S42 | Laju gas tercapai dibanding kapasitas maksimum | ≥ 95% | ≥ 99% | N2 | log model |
| S43 | Rentang suhu air laut | 6–9 °C | 3–9 °C | N1 | log model 10 Hz + skrip |
| S44 | Rentang laju gas umpan | 100–103% | 90–110% | N1 | log model 10 Hz + skrip |
| S45 | Rentang fraksi nitrogen gas umpan | ±0,002 | ±0,005 | N1 | log model 10 Hz + skrip |


Sumber: dokumen B100 dan simulasi model proses; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus

## Slide 40: DFD level 2: board pengendali (M3)
Cadangan C7, B300, Subbab 3.1
Kembali: ← slide 17; ← slide 18; ← slide 19; daftar lampiran
M3.1 Terima dan periksa data
cek CRC, nomor urut, umur > 200 ms, rentang; kalibrasi
M3.2 c = Hy
H sesuai daerah operasi R1/R2, tiap 1 s
M3.3 PI + selektor
5 loop, 100 ms; anti-windup; batas kapasitas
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
Log lewat D4 ke kartu memori board kilang
dibaca
M3.5 Pengelola mode
INIT, MANUAL, AUTO, BACKUP, FAULT
M3.7 Kendali rasio FF-1/2/3
PI rasio pada aliran make-up refrigeran, 1 s
M3.6 Log
peristiwa, mode, daerah; ringkasan 1 Hz
Pengguna
mode
mode, perintah manual
3 setpoint rasio

Sumber: [4], [5], [11]

## Slide 41: Modul M2, M4, M5, M6 dan alur kerja board kilang
Cadangan C8, B300, Subbab 3.2
Kembali: ← slide 17; ← slide 19; daftar lampiran
Mulai
Muat model + D3; cek hash
Tunggu tick 50 ms
Baca AO1–2 dan D2
Hitung model, injeksi M5
Tulis AI1–4; tiap 100 ms kirim D1
Log; tombol berhenti?
tidak
Selesai
ya
Hitungan melewati tenggat 50 ms → dicatat; 3 kali berturut-turut → FAULT

| Modul | Isi |
|---|---|
| M2 Board kilang | model dinamik tiap 50 ms, loop tekanan, skenario gangguan, log, dashboard, indeks kinerja |
| M4 Rantai sinyal | DAC 12 bit → buffer → filter RC → ADC 16 bit, dengan kalibrasi 11 titik |
| M5 Panel gangguan | kabel putus, bias 5 posisi, noise, valve macet |
| M6 Daya | 19 V dan 5 V, sakelar utama, polyfuse, LED |

Melewati tenggat 50 ms tiga kali berturut-turut → FAULT

Sumber: [47], [48], [35]

## Slide 42: Satu siklus kendali 100 ms
Cadangan C9, B300, Subbab 3.2 (lanjutan)
Kembali: ← slide 19; ← slide 21; daftar lampiran
M2 Board kilang
model dihitung tiap 50 ms
M4 Rantai sinyal
DAC → kabel → RC → ADC
Link UART
frame D1 dan D2
M3 Board pengendali
dipicu frame D1, tiap 100 ms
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
hitung ≤ 5 ms (S01); ulang pada t = 50 ms
filter RC τ = 10 ms (nilai B300); ADC 250 SPS, 4 kanal bergiliran
D1 2,6 ms
CRC, umur 0,5
c = Hy, PI 5,0
D2 1,5
DAC 0,5
jitter 1,0
putus/bias terlihat di sampel ADC berikutnya
11,1 ms
sejak D1 mulai dikirim; 8,5 ms sejak D1 diterima (S05)
≤ 220 ms
dua frame hilang → BACKUP; batas 300 ms
10 s
di BACKUP → FAULT (slide 19)

Sumber: [47], [48], [35] Bab 6; anggaran S05 di slide 21

## Slide 43: Daftar sinyal
Cadangan C10, B300, Lampiran C
Kembali: ← slide 16; ← slide 17; ← slide 20; daftar lampiran

|  | Sinyal | Arah | Rentang |
|---|---|---|---|
| AI1 | Suhu LNG | kilang → kendali | −165 … −145 °C |
| AI2 | Superheat suction SR | kilang → kendali | 0 … 30 K |
| AI3 | Tekanan discharge PR | kilang → kendali | 15 … 30 bar |
| AI4 | Daya motor LR | kilang → kendali | 0 … 40 MW |
| AO1 | Daya kompresor SR | kendali → kilang | 0 … 100% |
| AO2 | Bukaan valve rasio FF-1 | kendali → kilang | 0 … 100% |
| D1 | 27 pengukuran, 17 untuk SOC | kilang → kendali | 10 Hz, ≤ 120 byte |
| D2 | 14 perintah lain, termasuk FF-2, FF-3 | kendali → kilang | 10 Hz, ≤ 68 byte |
| D3 | Konfigurasi: H, setpoint, batas, PI | kilang → kendali | sekali muat |
| D4 | Log: mode, daerah, peristiwa | kendali → kilang | 1 Hz |
| F1 | Kabel putus, noise, valve macet | panel → board | sakelar |
| F2 | Bias | panel → AI1–AI4 | −5 … +5% |

Mengapa AI1–AI4 analog?
Kerugian bila bacaan meleset 1% rentang:
≈ 48 USD/jam
suhu LNG
≈ 33 USD/jam
tekanan discharge PR
≈ 13 USD/jam
daya motor LR
≈ 8 USD/jam
superheat SR

Sumber: [56], [57], [35]; simulasi model proses; Lampiran K

## Slide 44: Daya, panas, ukuran, dan massa
Cadangan C11, B300, Lampiran B
Kembali: ← slide 6; ← slide 21; daftar lampiran

| Bagian | Rail | Tipikal | Maks. |
|---|---|---|---|
| Jetson Orin Nano, mode 25 W | 19 V | 10,0 W | 25,0 W |
| ESP32, Wi-Fi mati | 5 V | 0,30 W | 0,50 W |
| ADC dan DAC | 3,3 V | < 0,02 W | < 0,02 W |
| Dua layar OLED | 3,3 V | 0,10 W | 0,20 W |
| Buffer dan panel gangguan | 3,3 V | 0,05 W | 0,10 W |
| Tujuh LED | 3,3 V | 0,12 W | 0,23 W |
| Total |  | 10,6 W | 26,0 W |

26,0 W
daya maksimum, batas 30 W (S30)
250 × 190 × 90 mm
batas 350 × 250 × 120 mm (S31)
≈ 1,11 kg
batas 2,5 kg (S32)
+29 K bila tertutup rapat
batas 15 K (S36), perlu ventilasi (Lampiran H)

Sumber: [47], [48], [56], [57], [58], [35] Bab 5, [39]

## Slide 45: Keselamatan, keandalan, dan standar
Cadangan C12, rincian tim
Kembali: ← slide 6; ← slide 27; daftar lampiran
Keselamatan
Hanya 19 V, 5 V, dan 3,3 V DC di dalam enclosure
Adaptor bersertifikat tetap di luar
Konektor 19 V dan 5 V beda jenis, jadi tidak tertukar
Polyfuse, sakelar utama, dan LED daya
Keandalan
Burn-in test 24 jam sebelum verifikasi
Uji kontinu ≥ 8 jam (S29)
8 mode gagal dinilai di Lampiran G
Titik lemah: kipas, microSD, konektor, adaptor
Standar
IEC 61140: tegangan ekstra-rendah [38]
IEC 60529: IP20 [39]
Acuan saja, tanpa sertifikasi
Hasil uji bukan dasar keputusan operasi kilang

Sumber: [38], [35], [36] Bab 14, [39]; DFMEA di Lampiran G

## Slide 46: Ekonomi dan kemudahan produksi
Cadangan C13, rincian tim
Kembali: ← slide 22; daftar lampiran
Biaya
Rp1.247.500 anggaran tunai di B300
Rp12.899.000 untuk semua komponen, termasuk board milik tim (slide 22)
Ruang, listrik, dan alat ukur memakai fasilitas lab
Pemakaian
Satu unit per laboratorium riset kendali
Ganti struktur lewat file tanpa pemrograman ulang
Rancangan terbuka: BOM dan file
Produksi
Modul di soket bisa diganti tanpa solder
Dua PCB dua lapis
Dudukan → board → kabel → panel → daya → kalibrasi
Modul dapat dipakai ulang

Sumber: [60], [61], [36] Bab 13, 16; dokumen B300

## Slide 47: Rencana uji dan validasi
Cadangan C14 (1/2), B500 (rencana)
Kembali: ← slide 13; ← slide 24; daftar lampiran; bagian 2/2 →
Uji unit
M2–M6 terpisah
Uji integrasi
burn-in test 24 jam
Uji sistem
T-S01 … T-S45
Uji ketahanan
8 jam (S29)
Eksperimen inti: pengaruh gangguan sinyal

|  | Rancangan eksperimen |
|---|---|
| Diubah | jenis gangguan × besar bias × skenario proses |
| Diukur | steady-state error, overshoot, settling time, pelanggaran batas |
| Pembanding | uji alat yang sama tanpa gangguan |
| Diulang | 3 kali, urutan acak |
| Berarti bila | selisih > 2× keterulangan (S26) |

Validasi oleh pengguna

| Tingkat | Kegiatan | Status |
|---|---|---|
| Masalah | menilai masalah dan kebutuhan | dijawab 20 Des. 2026 |
| Ahli | meninjau kolom TA dan Ideal | direncanakan |
| Prototipe | mencoba 3 skenario, menilai log | B500 |
| Lapangan | tidak tersambung ke kilang | di luar batas TA |


Sumber: [41], [45], [36] Bab 8, 15; [37] Bab 10

## Slide 48: Uji awal perangkat keras dan kriteria lulus
Cadangan C14 (2/2), awal B400
Kembali: ← slide 24; bagian 1/2; daftar lampiran; H 1/2 blok M4/M5; H 2/2 enclosure; AK waktu

| Uji awal | Setup uji | Kriteria lulus | Kapan |
|---|---|---|---|
| Satu loop tertutup di perangkat keras (suhu LNG) | board kilang → DAC → kabel → ADC → board pengendali → perintah → board kilang | uji 10 menit; kabel dicabut → BACKUP lalu FAULT; log bisa diunduh | W2 |
| Model dinamik di board kilang (S01) | Δt 50 ms, pin uji + logic analyzer | waktu hitung ≤ 10% dari Δt pada beban penuh | P1–W1 |
| Rantai sinyal 1 kanal (S07, S08) | DAC → buffer → kabel 1 m → RC → ADC; multimeter, 11 titik | error ≤ 1% rentang setelah kalibrasi | P1–P2 |
| Link UART, frame D1 (S05, S12) | kabel twisted pair 1 m, log 1 jam | frame rusak ≤ 0,1%; D1 ≈ 2,6 ms | W1 |
| Waktu nyala board kilang (S23) | stopwatch, diulang 10 kali | ≤ 120 s | P1 |

Hardware belum diuji. PCB dipesan setelah rantai sinyal lulus.
P1–P2 = persiapan 18–29 Jan. 2027; W1 = minggu kuliah pertama, mulai 1 Feb. 2027

Sumber: [57], [61]; WBS 2.1–2.3; contoh respons di simulasi ada di Lampiran AB

## Slide 49: Struktur rincian kerja (WBS)
Cadangan C15, B300, Subbab 4: WBS (1/2)
Kembali: ← slide 26; daftar lampiran

| ID | Kegiatan | PIC | Mgg | Bobot | Pendahulu | Mulai–selesai | Float | Output |
|---|---|---|---|---|---|---|---|---|
| 1 | Dokumen dan validasi |  |  | 10,4% |  |  |  |  |
| 1.1 | Dokumen B200/B300 ditandatangani | B+Y | 1 | 4,2% | – | selesai | – | B200/B300 bertanda tangan |
| 1.2 | Validasi masalah dengan pengguna | B | 3 | 6,2% | – | selesai | – | jawaban pengguna tercatat |
| 2 | Uji awal perangkat keras (B400) |  |  | 12,5% |  |  |  |  |
| 2.1 | Model kilang di board kilang, ukur S01 | Y | 3 | 6,2% | 1.1 | P1–W1 | 1 | waktu hitung per Δt terukur |
| 2.2 | Rantai sinyal 1 kanal di board uji, ukur S07 | B | 2 | 4,2% | 1.1 | P1–P2 | 1 | error 11 titik terukur |
| 2.3 | Link UART, frame D1, ukur S12 dan S05 | B | 1 | 2,1% | 2.2 | W1–W1 | 4 | log 1 jam; bahan uji 1 loop (W2) |
| 3 | Prototipe (B400) |  |  | 43,8% |  |  |  |  |
| 3.1 | Desain skema dan PCB M4/M5 | B | 2 | 4,2% | 2.2 | P2–W1 | 1 | file Gerber |
| 3.2 | Pesan dan kirim PCB | B | 2 | 4,2% | 3.1 | W2–W3 | 1 | PCB diterima |
| 3.3 | Pengadaan modul BOM | Y | 1 | 2,1% | 1.1 | P1–P1 | 4 | modul diterima |
| 3.4.1 | Software M3: validasi, kalibrasi, c = Hy, PI | B | 3 | 6,2% | 1.1 | P1–W1 | 2 | demo loop PI dengan stub |
| 3.4.2 | Software M3: mode, BACKUP, rasio, log | B | 2 | 4,2% | 3.4.1 | W2–W3 | 2 | demo AUTO/BACKUP |
| 3.5 | Software board kilang M2 (I/O, file, ponsel) | Y | 4 | 8,3% | 2.1 | W1–W4 | 1 | demo skenario |

B = Bennaya, Y = Yoga. Mgg = durasi (minggu). Float = batas penundaan (minggu). P1 = 18 Jan. 2027, W1 = 1 Feb. 2027.

Sumber: [41] subbab 4.2, 7.2; kalender ITB [76]: W1 mulai 1 Feb. 2027

## Slide 50: Struktur rincian kerja (WBS)
Cadangan C16, B300, Subbab 4: WBS (2/2)
Kembali: ← slide 26; daftar lampiran

| ID | Kegiatan | PIC | Mgg | Bobot | Pendahulu | Mulai–selesai | Float | Output |
|---|---|---|---|---|---|---|---|---|
| 3 | Prototipe (B400) (lanjutan) |  |  |  |  |  |  |  |
| 3.6 | Enclosure, panel depan, ventilasi | Y | 2 | 4,2% | 3.3 | W1–W2 | 3 | enclosure siap |
| 3.7 | Rakit PCB dan uji unit M4/M5 | B | 1 | 2,1% | 3.2, 3.3 | W4–W4 | 1 | uji unit lulus |
| 3.8 | Integrasi dan kalibrasi | B+Y | 1 | 4,2% | 2.3, 3.4.2, 3.5, 3.6, 3.7 | W5–W5 | 1 | T-S07 awal lulus; burn-in 24 jam |
| 3.9 | Dokumen B400 dan Monev B400 (sekitar UTS, W8) | B+Y | 1 | 4,2% | 3.8 | W6–W6 | 1 | B400 |
| 4 | Verifikasi dan validasi (B500) |  |  | 25,0% |  |  |  |  |
| 4.1.1 | Uji verifikasi A, B, G (waktu, saluran sinyal, model) | B+Y | 2 | 8,3% | 3.9 | W7–W9 | 1 | laporan T-S01…T-S13, T-S37…T-S39 |
| 4.1.2 | Uji verifikasi C–F, H, I (kendali, injeksi, operasi, fisik, kinerja di model, skenario) | B+Y | 2 | 8,3% | 4.1.1 | W10–W11 | 1 | laporan T-S14…T-S36, T-S40…T-S45 |
| 4.2 | Uji ketahanan 8 jam | Y | 1 | 2,1% | 4.1.2 | W12–W12 | 1 | log 8 jam |
| 4.3 | Validasi prototipe dengan pengguna | B | 1 | 2,1% | 4.1.2 | W12–W12 | 1 | umpan balik pengguna |
| 4.4 | Dokumen B500 dan Monev B500 (W14) | B+Y | 1 | 4,2% | 4.2, 4.3 | W13–W13 | 1 | B500 |
| 5 | Penutup |  |  | 8,3% |  |  |  |  |
| 5.1 | Makalah, poster, video, slide EE Days | B+Y | 1 | 4,2% | 4.4 | W14–W14 | 3 | bahan EE Days |
| 5.2 | Finalisasi dan tanda tangan dokumen B (W16) | B+Y | 1 | 4,2% | 4.4 | W16–W16 | 0 | B-series final |

B = Bennaya, Y = Yoga. Mgg = durasi (minggu). Float = batas penundaan (minggu). P1 = 18 Jan. 2027, W1 = 1 Feb. 2027.

Sumber: [41] subbab 4.2, 7.2; kalender ITB [76]: W1 mulai 1 Feb. 2027

## Slide 51: Hasil model proses
Lampiran A
Kembali: ← slide 6; ← slide 10; ← slide 28; daftar lampiran

| Besaran | Nilai | Cara memperoleh |
|---|---|---|
| Biaya terendah J* pada kondisi nominal | 18.219,95 USD/jam | optimasi steady state |
| Daya poros nominal | 139,52 MW | optimasi steady state |
| Batas aktif / derajat kebebasan tersisa | 12 / 4 | dari 16 derajat kebebasan |
| Kasus gangguan yang dihitung | 23 dari 33 | 10 kasus tanpa optimum acuan |
| Daerah operasi | R1: 20 kasus; R2: 3 kasus | batas aktif tiap kasus |
| Kerugian SOC, hanya noise ukur | maks. 0,65 USD/jam | model nonlinier |
| Kerugian back-off saja (0,4 K) | maks. 147,9 USD/jam | model nonlinier |
| Back-off + error ukur (0,4 K) | maks. 281,4 USD/jam (1,54%) | model nonlinier |
| Konstanta waktu τ dan delay θ | 0,92–133,9 s; 0,28–3,97 s | uji step di simulasi |
| Kapasitas pada air laut 9 °C | ≈ 107,8% | laju gas dinaikkan bertahap |


Sumber: simulasi model proses kilang; pemeriksaan modelnya ada di Lampiran AC

## Slide 52: Asal bobot kebutuhan dan kriteria
Lampiran B
Kembali: ← slide 5; ← slide 7; ← slide 8; ← slide 9; ← slide 15; ← slide 20; daftar lampiran
Perbandingan berpasangan dari B100

|  | C1 | C2 | C3 | C4 | C5 | Bobot |
|---|---|---|---|---|---|---|
| C1 → N1 kinerja | 1 | 2 | 3 | 3 | 3 | 0,394 |
| C2 → N3 waktu | 1/2 | 1 | 2 | 2 | 2 | 0,234 |
| C3 → N4 penggunaan | 1/3 | 1/2 | 1 | 1 | 1 | 0,124 |
| C4 → N2 batas | 1/3 | 1/2 | 1 | 1 | 1 | 0,124 |
| C5 → N5 bukti | 1/3 | 1/2 | 1 | 1 | 1 | 0,124 |

Bobot kriteria arsitektur dari baris spesifikasi

| Kriteria | Jumlah baris | Bobot |
|---|---|---|
| K1 Efek sinyal fisik dapat diukur | 10 | 0,198 |
| K2 Ketepatan waktu | 7 | 0,158 |
| K3 Akurasi model dan skenario | 8 | 0,276 |
| K4 Pengoperasian mandiri | 7 | 0,094 |
| K5 Fisik, daya, keselamatan | 7 | 0,135 |
| K6 Kinerja kendali | 6 | 0,139 |

CR = 0,002
jauh di bawah 0,1 → perbandingan konsisten
A3 tetap teratas
walaupun bobot hanya dihitung dari jumlah baris (4,22)

Sumber: dokumen B100 Tabel A6; [36] Bab 3; [44]

## Slide 53: Asal dan perbandingan konsep
Lampiran C
Kembali: ← slide 7; ← slide 8; ← slide 15; ← slide 20; daftar lampiran

| Alternatif | Kekuatan | Kelemahan |
|---|---|---|
| A1 Simulasi di satu komputer | murah, cepat diubah | tidak ada efek ADC, kabel, dan jitter |
| A2 Satu board untuk semua | ringkas, hemat daya | tidak ada rantai sinyal antarboard |
| A3 Dua board, analog + digital | efek sinyal fisik dapat diukur dan diganggu | kabel dan kalibrasi lebih banyak |
| A4 PLC industri | standar industri | melebihi anggaran; c = Hy lebih sulit |
| A5 Dua board, digital saja | sederhana, tanpa kalibrasi | tidak ada error konversi analog |

Ide lain yang gugur sebelum dinilai

| Ide | Alasan |
|---|---|
| FPGA sebagai board kilang | penulisan model > 32 minggu; board tidak tersedia |
| PC + kartu DAQ, atau Simulink Real-Time | gugur di G1 dan G3 karena masih perlu komputer |
| Model di cloud server | latensi tidak terjamin |
| Sinyal 4–20 mA | biaya dan kalibrasi tambahan; masuk kolom Ideal |


Sumber: [44], [36] Bab 6–7

## Slide 54: Tradeoff spesifikasi
Lampiran D
Kembali: ← slide 9; ← slide 15; daftar lampiran

| Bila … | akibatnya … | Keputusan |
|---|---|---|
| Δt model diperkecil | beban CPU dan daya naik | Δt 50 ms |
| model dibuat lebih rinci | hitungan lebih lambat | error model ≤ 5% (S37) |
| lebih banyak sampel dirata-rata | noise turun, delay naik | 6 sampel, delay ≈ 0,13 s |
| cutoff frequency diturunkan | noise turun, delay naik | 15,9 Hz (nilai B300) |
| rentang bias diperlebar | resolusi bias lebih kasar | 5 posisi, ±5% |
| siklus scan dipercepat | latensi ikut turun | 100 ms, dipicu frame D1 |
| daya dinaikkan | enclosure lebih panas | ventilasi bawah–atas |
| saluran analog ditambah | DAC, ADC, dan biaya bertambah | 4 ukur + 2 perintah |


Sumber: [36] Bab 3; [37] Bab 4

## Slide 55: Alasan dan sumber spesifikasi
Lampiran E (1/3)
Kembali: ← slide 11; ← slide 12; ← slide 23; daftar lampiran; bagian 2/3 →

| ID | Batas TA | Alasan | Sumber |
|---|---|---|---|
| S01 | ≤ 10% | 5 ms untuk model, sisanya untuk I/O, log, dan Wi-Fi | keputusan perancangan |
| S02 | 100 ms | delay Ts/2 = 0,05 s masih kecil dibanding θ minimum 0,28 s | simulasi model proses; [6] |
| S03 | ≤ 10 ms | 10% dari periode scan | keputusan perancangan |
| S04 | 1 s | sepersepuluh konstanta waktu lapisan atas (≥ 10 s) | perhitungan |
| S05 | ≤ 100 ms | perintah harus keluar sebelum frame berikutnya | dokumen B100 |
| S06 | ≤ 300 ms | tiga periode PI; kabel analog putus dibahas di Lampiran AJ | dokumen B100 |
| S07 | ≤ 1% | 30 mV = 0,2 K; hitungan rancangan 0,11% | nilai rancangan; Ideal dari [59] |
| S08 | ≤ 0,05% | dibatasi resolusi DAC 12 bit, bukan ADC 16 bit | [47], [48] |
| S09 | ≥ 4 | empat sinyal dengan kerugian terbesar bila salah baca | slide 43 |
| S10 | ≥ 2 | satu loop suhu utama dan satu valve rasio | keputusan perancangan |
| S11 | 31 | 17 pengukuran SOC + 14 sinyal batas | struktur kendali yang diuji |
| S12 | ≤ 0,1% | maks. 36 dari 36.000 frame per jam | keputusan perancangan |
| S13 | ≤ 1% | rantainya sama dengan S07, arahnya terbalik | sama dengan S07 |
| S14 | ≤ 15% | setara 0,15 K pada step suhu LNG 1 K | keputusan perancangan |
| S15 | ≤ 120% | perangkat keras boleh memperlambat loop ≤ 20% | mengikuti S38 |


Sumber: lihat kolom Sumber; “keputusan perancangan” = nilai yang ditetapkan tim dengan alasan di kolom Alasan

## Slide 56: Alasan dan sumber spesifikasi
Lampiran E (2/3)
Kembali: ← slide 11; ← slide 12; ← slide 23; daftar lampiran; bagian 3/3 →

| ID | Batas TA | Alasan | Sumber |
|---|---|---|---|
| S16 | ≤ 3 s | 2 s konfirmasi + waktu eksekusi | tiga siklus S04 |
| S17 | ≤ 1 per jam | noise tidak boleh memicu pindah bolak-balik | keputusan perancangan |
| S18 | ≤ 1% | PI mengikuti perintah terakhir, jadi tidak melonjak | dokumen B100 |
| S19 | ≥ 4 jenis | bias, noise, kabel putus, valve macet | dokumen B100 Tabel 8 |
| S20 | ±1% | bias diukur di saluran yang sama dengan S07 | sama dengan S07 |
| S21 | ±5% | error sensor terbesar di B100, setara ±150 mV | dokumen B100 |
| S22 | ≤ 5 menit | pilih file → cek hash → ganti mode | keputusan perancangan |
| S23 | ≤ 120 s | boot Linux, I/O, konfigurasi, kalibrasi | diukur di awal B400 |
| S24 | ≤ 1 s | status terbaca oleh operator | dokumen B100 |
| S25 | 5 dari 5 | uji dapat diulang hanya dari rekamannya | dokumen B100 |
| S26 | ≤ 1% | selisih antarpercobaan tidak melebihi error saluran | dokumen B100 |
| S27 | ≤ 1% | indeks dicek dengan hitung ulang dari log | keputusan perancangan |
| S28 | ≤ 15 menit | oleh 3 orang luar tim dengan kartu petunjuk | keputusan perancangan |
| S29 | ≥ 8 jam | satu sesi kerja lab penuh | keputusan perancangan |
| S30 | ≤ 30 W | hitungan rancangan 26,0 W | keputusan perancangan; [55], [57] |


Sumber: lihat kolom Sumber; “keputusan perancangan” = nilai yang ditetapkan tim dengan alasan di kolom Alasan

## Slide 57: Alasan dan sumber spesifikasi
Lampiran E (3/3)
Kembali: ← slide 11; ← slide 12; ← slide 23; daftar lampiran

| ID | Batas TA | Alasan | Sumber |
|---|---|---|---|
| S31 | 35 × 25 × 12 cm | muat di satu meja lab; rancangan 25 × 19 × 9 cm | keputusan perancangan |
| S32 | ≤ 2,5 kg | dibawa satu orang; perkiraan 1,11 kg | keputusan perancangan |
| S33 | ≤ 2 | adaptor bersertifikat tetap di luar | dokumen B100 |
| S34 | ≤ 20 V DC | jauh di bawah batas ELV 120 V | [38]; dokumen B100 |
| S35 | 20–30 °C | ruang lab ber-AC | kondisi ruang uji |
| S36 | ≤ 15 K | tertutup rapat +29 K → perlu ventilasi | perhitungan termal [35] |
| S37 | ≤ 5% | selisih terbesar pada 10 titik gangguan | keputusan perancangan |
| S38 | ±20% | akurasi umum identifikasi lewat uji step | [6]; simulasi model proses |
| S39 | ≤ 50 ms | separuh periode scan dan ≤ θ terkecil / 5 | S02; simulasi model proses |
| S40 | ≤ 1% | error ukur langsung menjadi steady-state error | sama dengan S07; [4] |
| S41 | 0 | syarat gugur dari B100 | dokumen B100 |
| S42 | ≥ 95% | ada ruang ≤ 5% untuk back-off | simulasi; dokumen B100 |
| S43 | 6–9 °C | punya optimum acuan di model | simulasi model proses |
| S44 | 100–103% | punya optimum acuan di model | simulasi; Ideal dari B100 |
| S45 | ±0,002 | rentang himpunan gangguan simulasi | simulasi model proses |


Sumber: lihat kolom Sumber; “keputusan perancangan” = nilai yang ditetapkan tim dengan alasan di kolom Alasan

## Slide 58: Prosedur verifikasi spesifikasi
Lampiran F (1/3)
Kembali: ← slide 13; ← slide 23; daftar lampiran; bagian 2/3 →

| ID | Cara uji | Alat | Lulus bila | Jumlah |
|---|---|---|---|---|
| S01 | ukur waktu hitung tiap Δt pada beban penuh, 1 jam | logic analyzer | persentil 99 ≤ batas | 1 |
| S02 | ukur selang antar-scan, 1 jam | logic analyzer | rerata ±1% | 1 |
| S03 | pakai data S02 | logic analyzer | persentil 99 ≤ batas | 1 |
| S04 | ukur selang pembaruan setpoint, 1 jam | logic analyzer | rerata ±1% | 1 |
| S05 | selisih waktu dari frame ukur diterima sampai perintah keluar, 1 jam | logic analyzer | maksimum ≤ batas | 1 |
| S06 | cabut kabel, rusak frame, tunda frame | logic analyzer | semua ≤ batas | 30 tiap jenis |
| S07 | bandingkan nilai kirim dan bacaan di 11 titik | multimeter + log | semua titik ≤ batas | 4 saluran |
| S08 | naikkan nilai kirim satu kode | log kode ADC | perubahan terbaca | 4 |
| S09 | tiap saluran ukur diuji seperti S07 | log | ≥ 4 lulus | 4 |
| S10 | tiap saluran perintah diuji seperti S13 | log | ≥ 2 lulus | 2 |
| S11 | cocokkan isi frame dengan daftar sinyal | skrip | 31 dari 31 | 1 |
| S12 | periksa nomor urut dan CRC selama 1 jam | skrip | ≤ 0,1% | 36.000 frame |
| S13 | seperti S07, untuk saluran perintah | multimeter + log | semua titik ≤ batas | 2 saluran |
| S14 | step setpoint 5% pada 5 loop suhu | log 10 Hz + skrip | semua loop ≤ batas | 5 loop × 3 |
| S15 | step yang sama di alat dan simulasi | log + skrip | semua loop ≤ batas | 5 loop × 3 |


Sumber: [45]; kondisi uji: 20–30 °C, warm-up 15 menit, mode AUTO, tanpa injeksi gangguan

## Slide 59: Prosedur verifikasi spesifikasi
Lampiran F (2/3)
Kembali: ← slide 13; ← slide 23; daftar lampiran; bagian 3/3 →

| ID | Cara uji | Alat | Lulus bila | Jumlah |
|---|---|---|---|---|
| S16 | jalankan skenario yang melintasi batas R1–R2 | log mode | 10 dari 10 ≤ batas | 10 |
| S17 | diam di dekat batas daerah dengan noise nominal | log 10 Hz | ≤ 1 per jam | 8 jam |
| S18 | pindah AUTO ↔ MANUAL | log 10 Hz | semua ≤ batas | 30 tiap arah |
| S19 | berikan tiap jenis gangguan, lalu cek log | log peristiwa | semua tercatat | 4 |
| S20 | bandingkan setelan bias dengan bacaan | multimeter + log | semua ≤ batas | 5 |
| S21 | setel bias ke kedua ujung | multimeter | keduanya tercapai | 2 |
| S22 | muat file baru sampai uji berjalan | stopwatch | 5 dari 5 ≤ batas | 5 |
| S23 | nyalakan dari mati | stopwatch | 10 dari 10 ≤ batas | 10 |
| S24 | ganti mode → ukur jeda ke layar | logic analyzer | semua ≤ batas | 30 |
| S25 | audit isi log tiap uji | skrip | 5 dari 5 isian | semua uji |
| S26 | ulangi 3 skenario dengan seed noise yang dicatat | log + skrip | semua ≤ batas | 3 × 3 |
| S27 | hitung ulang indeks dengan skrip terpisah | log + skrip | semua ≤ batas | semua uji |
| S28 | 3 orang luar tim mengikuti kartu petunjuk | stopwatch | 3 dari 3 ≤ batas | 3 |
| S29 | satu sesi tanpa henti | log | nol kejadian | 1 |
| S30 | ukur V × I tiap adaptor, 1 jam | meter daya DC | maksimum ≤ batas | 1 |


Sumber: [45]; kondisi uji: 20–30 °C, warm-up 15 menit, mode AUTO, tanpa injeksi gangguan

## Slide 60: Prosedur verifikasi spesifikasi
Lampiran F (3/3)
Kembali: ← slide 13; ← slide 23; daftar lampiran

| ID | Cara uji | Alat | Lulus bila | Jumlah |
|---|---|---|---|---|
| S31 | ukur enclosure tertutup | jangka sorong | ketiga sisi ≤ batas | 1 |
| S32 | timbang | timbangan digital | ≤ batas | 1 |
| S33 | hitung adaptor | inspeksi | ≤ 2 | 1 |
| S34 | ukur semua titik di dalam enclosure | multimeter | semua ≤ batas | 1 |
| S35 | uji pada suhu ruang min. dan maks. | termometer + log | fungsi lulus | 2 |
| S36 | 1 jam pada daya tertinggi, enclosure tertutup | termokopel + log | ≤ batas | 1 |
| S37 | bandingkan steady state dengan titik acuan | log model + skrip | 10 dari 10 | 10 |
| S38 | uji step, lalu cocokkan dengan orde-1 + delay | log model + skrip | 8 dari 8 loop | 8 |
| S39 | catat selang tiap Δt, 1 jam | logic analyzer | persentil 99 ≤ batas | 1 |
| S40 | rerata 60 s setelah steady state | log + skrip | semua loop ≤ batas | 5 loop × 3 |
| S41 | cek tiap sampel terhadap batas proses | log model + skrip | nol pelanggaran | 3 × 30 menit |
| S42 | minta 110% laju gas pada 8–9 °C | log model | ≥ 95% dan S41 = 0 | 3 |
| S43 | kedua ujung dan tengah suhu air laut | log model + skrip | kinerja terhitung | 3 |
| S44 | kedua ujung laju gas | log model + skrip | kinerja terhitung | 2 |
| S45 | kedua ujung fraksi nitrogen | log model + skrip | kinerja terhitung | 2 |


Sumber: [45]; kondisi uji: 20–30 °C, warm-up 15 menit, mode AUTO, tanpa injeksi gangguan

## Slide 61: Analisis mode kegagalan (DFMEA)
Lampiran G
Kembali: ← slide 19; ← slide 21; ← slide 27; daftar lampiran

| Modul | Yang gagal | Akibat | S | O | D | RPN | Penanganan |
|---|---|---|---|---|---|---|---|
| M4 | kabel putus, bacaan tetap wajar | pengendali salah baca | 8 | 3 | 6 | 144 | pull-up: kabel putus terbaca ≈ 3,3 V |
| M4 | drift ADC atau DAC | steady-state error | 7 | 4 | 5 | 140 | kalibrasi tiap sesi |
| M2 | hitungan model terlambat | respons salah | 8 | 4 | 3 | 96 | waktu hitung diukur (S01), tenggat 50 ms dicatat |
| M5 | sakelar gangguan tertinggal aktif | hasil uji tercemar | 5 | 4 | 4 | 80 | status di layar dan log |
| M2 | microSD penuh atau rusak | log hilang | 6 | 3 | 4 | 72 | cek ruang saat nyala |
| M3 | frame rusak atau berulang | perintah dari data lama | 7 | 3 | 3 | 63 | CRC, nomor urut, umur data |
| M3 | konfigurasi salah | struktur yang diuji salah | 7 | 3 | 3 | 63 | hash beda → AUTO ditolak |
| M6 | 19 V masuk ke jalur 5 V | board rusak | 9 | 2 | 3 | 54 | konektor beda jenis, polyfuse |

RPN = S × O × D. Bila S ≥ 8, tetap ditangani walaupun RPN kecil.

Sumber: [36] Bab 14; nilai S/O/D menurut penilaian tim

## Slide 62: Diagram blok rantai sinyal dan hitungan panas
Lampiran H (1/2)
Kembali: ← slide 16; ← slide 20; ← slide 21; ← slide 48; daftar lampiran; bagian 2/2 →
Jalur ukur (4 sinyal). Jalur perintah (2 sinyal) sama, arahnya terbalik.
DAC MCP4725
12 bit, 0–3,0 V
Bias
5 posisi, ±5%
Buffer op-amp
MCP6002
Kabel 1 m
sakelar putus
Filter RC
1 kΩ, 10 µF
ADC ADS1115
16 bit, 250 SPS
Merah = gangguan dari panel M5. Ground kedua board bertemu di satu titik (star ground).
Seberapa panas di dalam enclosure pada 26 W?
Tertutup rapat
+29 K, gagal S36
Lubang ventilasi
≈ +18 K, masih di atas 15 K
Lubang + kipas board kilang
+10 K bila aliran 8,6 m³/jam
0,165 m²
luas permukaan enclosure
35 cm² tiap sisi
lubang masuk di bawah, keluar di atas
≥ 15 mm
ruang bebas di atas kipas; rancangan ≈ 33 mm
Masih hasil hitungan, diperiksa pada uji S36.

Sumber: [47], [48], [35] Bab 5–6

## Slide 63: Enclosure, panel depan, dan ventilasi
Lampiran H (2/2)
Kembali: ← slide 20; ← slide 48; daftar lampiran
[Gambar: Gambar urai enclosure alat uji]
[Gambar: Tata letak panel depan alat uji, ukuran dalam milimeter]
250 × 190 × 90 mm
ABS 3 mm, ≈ 1,11 kg
180 lubang Ø 5 mm
masuk di bawah (biru), keluar di atas (merah)
Konektor berbeda jenis
19 V, 5 V, analog, dan UART tidak bisa tertukar
Rotary knob dan soket USB-A belum tergambar (tambahan setelah B300).

Sumber: [58], [35] Bab 5–6, [39]; BOM; ukuran lubang komponen adalah nilai rancangan, diukur dengan jangka sorong sebelum mengebor

## Slide 64: Alur data kilang dan pembanding alat uji
Lampiran I
Kembali: ← slide 4; ← slide 10; ← slide 14; daftar lampiran
Instrumen lapangan
Board kilang
ditiru oleh
Pengendali DCS
Board pengendali
ditiru oleh
Layar operator, historian
Layar, ponsel, log
ditiru oleh

| Pembanding | Sinyal analog fisik | Menjalankan SOC | Keterbatasan |
|---|---|---|---|
| Simulasi di PC | tidak | ya | tidak ada efek perangkat keras |
| Studi SOC kilang LNG [22], [24] | tidak | ya | simulasi saja |
| HIL komersial (dSPACE, Speedgoat, OPAL-RT) | ya | ya | di luar anggaran |
| PLC + simulator FAT | ya | terbatas | di luar anggaran |
| Alat uji ini | 4 ukur + 2 perintah | ya, lewat file | skala laboratorium |

Perbandingan ini hanya mencakup studi yang kami periksa.

Sumber: lihat kolom Sumber; contoh alat uji HIL di penelitian lain ada di Lampiran AG

## Slide 65: Jam kerja dan kurva S
Lampiran J
Kembali: ← slide 6; ← slide 22; ← slide 26; daftar lampiran
[Grafik, x: y]
- Kumulatif rencana (%): ≤17/1: 10.4; P1: 18.8; P2: 27.1; W1: 39.6; W2: 47.9; W3: 54.2; W4: 58.3; W5: 62.5; W6: 66.7; W7: 70.8; W8: 70.8; W9: 75; W10: 79.2; W11: 83.3; W12: 87.5; W13: 91.7; W14: 95.8; W15: 95.8; W16: 100

| Kegiatan | Jam |
|---|---|
| 1 Dokumen dan validasi | 75 |
| 2 Uji awal perangkat keras | 90 |
| 3 Prototipe (B400) | 315 |
| 4 Verifikasi dan validasi (B500) | 180 |
| 5 Penutup | 60 |
| Total | 720 |

44% untuk prototipe
porsi jam kerja terbesar
≈ 18 jam per orang per minggu
dari P1 (18 Jan.) sampai W16
75 jam sudah selesai
dokumen B200 dan B300, validasi masalah

Sumber: WBS B300

## Slide 66: Susunan frame data UART (ICD)
Lampiran K
Kembali: ← slide 16; ← slide 17; daftar lampiran
Awal
2 byte
0xAA 0x55
Nomor
1 byte
urutan 0–255
Jenis
1 byte
D1, D2, D3, D4
Panjang
1 byte
jumlah data
Data
≤ 112 byte
float32, 4 byte per nilai
CRC-16
2 byte
cek data rusak
Contoh: satu frame D1

| Isi | Ukuran |
|---|---|
| 27 pengukuran × 4 byte | 108 byte |
| Awal, nomor, jenis, panjang, CRC | 7 byte |
| Total | 115 byte |
| Alokasi per frame | 120 byte |

Bila datanya bermasalah

| Keadaan | Tindakan |
|---|---|
| CRC salah | frame dibuang |
| Nomor berulang | frame ditolak |
| Nomor melompat | dicatat sebagai frame hilang (usulan B400) |
| Data berumur > 200 ms | masuk BACKUP |

460.800 bps, 8N1
UART 3,3 V, full duplex
Kabel twisted pair 1 m
tiap jalur berpasangan dengan GND
D1 2,6 ms; D2 1,5 ms
hitungannya di Lampiran AO

Sumber: [35] Bab 6; perhitungan rancangan

## Slide 67: Dokumen, bimbingan, dan lisensi
Lampiran L
Kembali: ← slide 3; ← slide 5; ← slide 29; daftar lampiran

| Dokumen | Tanggal | Status |
|---|---|---|
| B100 | 30 Okt. 2026 | proposal, ditandatangani |
| B200 | 20 Des. 2026 | spesifikasi, ditandatangani |
| B300 | 20 Des. 2026 | desain, ditandatangani |


| Software | Lisensi |
|---|---|
| CasADi 3.8.2 | LGPL-3.0+ |
| IPOPT | EPL-2.0 |
| ESP-IDF / FreeRTOS | Apache-2.0 / MIT |

Bimbingan untuk B200 dan B300

| Tanggal | Dengan | Hasil |
|---|---|---|
| 27 Nov. 2026 | pembimbing industri | lingkup P&ID dan model |
| 28 Nov. 2026 | pembimbing industri | batas produk dan aliran make-up |
| 4 Des. 2026 | pembimbing industri | air laut sebagai gangguan |
| 17 Des. 2026 | pembimbing akademik dan dosen | presentasi B200 dan B300, bentuk alat uji |
| 20 Des. 2026 | pembimbing industri | tanggapan atas alat uji |


Sumber: [41] subbab 4.1, 6.1; [46]

## Slide 68: Daftar singkatan
Lampiran M
Kembali: ← slide 29; daftar lampiran

| Singkatan | Kepanjangan (arti) |
|---|---|
| ADC | Analog-to-Digital Converter (ubah tegangan ke angka) |
| AHP | Analytic Hierarchy Process (penentuan bobot) |
| AI / AO | Analog Input / Output (sinyal masuk / keluar) |
| back-off | jarak aman setpoint ke batas proses |
| BOM | Bill of Materials (daftar komponen) |
| bts | batasan B100, kolom N di register |
| c = Hy | skor saat ini: H memberi bobot pada y |
| CR | Consistency Ratio (rasio konsistensi AHP) |
| CRC | Cyclic Redundancy Check (cek data rusak) |
| cs | target skor c |
| CV | Controlled Variable (variabel yang dijaga) |
| D1–D4 | jenis frame data digital |
| DAC | Digital-to-Analog Converter (ubah angka ke tegangan) |
| DCS | Distributed Control System (sistem kendali pabrik) |
| DFD | Data Flow Diagram (diagram alur data) |
| DFMEA | Design Failure Mode and Effects Analysis (analisis risiko kegagalan desain) |
| DNL | Differential Nonlinearity (error ukuran step) |
| ELV | Extra-Low Voltage (tegangan ekstra-rendah) |
| EMI | Electromagnetic Interference (gangguan elektromagnetik) |


| Singkatan | Kepanjangan (arti) |
|---|---|
| ESD | Electrostatic Discharge (listrik statis) |
| FAT | Factory Acceptance Test (uji terima di pabrik) |
| FF-1/2/3 | kendali rasio make-up refrigeran |
| HIL | Hardware-in-the-Loop (uji dengan model) |
| HSE | Health, Safety and Environment (kesehatan, keselamatan, lingkungan) |
| I2C | Inter-Integrated Circuit (komunikasi antar-IC) |
| ICD | Interface Control Document (isi antarmuka) |
| INL | Integral Nonlinearity (selisih dari garis ideal) |
| IP20 | kode tingkat proteksi enclosure |
| J / J* | biaya operasi / biaya terendah |
| LSB | Least Significant Bit (satu tingkat kode) |
| MFC | Mixed Fluid Cascade (pendinginan bertingkat, refrigeran campuran) |
| MPC | Model Predictive Control (kendali prediktif) |
| MV | Manipulated Variable (variabel yang diubah) |
| OTS | Operator Training Simulator (simulator latihan operator) |
| P&ID | Piping and Instrumentation Diagram (diagram pipa dan instrumen) |
| P1–P2 | minggu persiapan, 18–29 Jan. 2027 |
| pc1–pc3 | tiga loop tekanan di board kilang |


| Singkatan | Kepanjangan (arti) |
|---|---|
| PCB | Printed Circuit Board (tempat komponen disolder) |
| PI | Proportional–Integral (jenis pengendali) |
| PLC | Programmable Logic Controller (pengendali pabrik) |
| PoC | Proof of Concept (di sini berupa simulasi) |
| PR / LR / SR | Precooling / Liquefaction / Subcooling (pendinginan awal / pencairan / lanjut) |
| RC | Resistor–Capacitor (filter sebelum ADC) |
| RGA | Relative Gain Array (interaksi antarloop) |
| RTO | Real-Time Optimization (optimasi saat operasi) |
| SIMC | Skogestad Internal Model Control (aturan tuning PI) |
| SMD | Surface-Mount Device (komponen permukaan PCB) |
| SOC | Self-Optimizing Control (kendali agar operasi dekat optimum) |
| superheat | suhu uap dikurangi suhu jenuh |
| TA | Tugas Akhir (kolom TA = batas uji) |
| TLNG | suhu LNG keluar penukar panas terakhir |
| TRL | Technology Readiness Level (tingkat kesiapan teknologi) |
| UART | Universal Asynchronous Receiver/Transmitter (komunikasi serial) |
| W1–W16 | minggu kuliah EL4091, W1 = 1 Feb. 2027 |
| WBS | Work Breakdown Structure (rincian pekerjaan) |


## Slide 69: Referensi
Lampiran N (1/3)
Kembali: ← slide 29; daftar lampiran; bagian 2/3 →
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

## Slide 70: Referensi
Lampiran N (2/3)
Kembali: ← slide 29; daftar lampiran; bagian 3/3 →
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
[38] IEC 61140:2016, Protection against electric shock; IEC 60364-4-41 (ELV: ≤ 120 V DC tanpa riak).
[39] IEC 60529, Degrees of protection provided by enclosures (IP code).
[40] Keputusan Bersama Menteri Agama No. 1205, Menteri Ketenagakerjaan No. 3, dan Menteri PANRB No. 2 Tahun 2026, Hari Libur Nasional dan Cuti Bersama Tahun 2027, 15 Sep. 2026 (dimuat di setneg.go.id). Buka sumber
Pedoman dan bahan kuliah
[41] Tim Tugas Akhir STEI ITB, Pedoman Pelaksanaan Tugas Akhir Capstone Design, Prodi Teknik Elektro ITB, Okt. 2026, subbab 2, 3.3.1, 3.3.4–3.3.6, 4.1, 4.2, 5.4, 6.1, 7.2, 7.3.
[42] Tim Pengajar EL4090, PPA01 Introduction, 2026.
[43] Tim Pengajar EL4090, PPA02 Problem Formulation, 2026, slide 16–17 dan 35.
[44] Tim Pengajar EL4090, PPA03a/b Solution Determination dan AHP, 2026.
[45] Tim Pengajar EL4090, PPA05 Engineering Specification and Verification, 2026.
[46] R. Dirza, diskusi bimbingan industri, 25 Sep., 3 Okt., dan 20 Des. 2026.

## Slide 71: Referensi
Lampiran N (3/3)
Kembali: ← slide 29; daftar lampiran
Komponen dan harga
[47] Texas Instruments, ADS111x data sheet SBAS444E, Des. 2024 (laju 8–860 SPS; impedansi masukan common-mode 6 MΩ pada ±4,096 V). Buka sumber
[48] Microchip, MCP4725 data sheet DS22039D. Buka sumber
[49] Microchip, MCP6001/2/4 data sheet DS21733F (ayunan keluaran 25 mV dari rel, arus hubung singkat ±6 mA pada 1,8 V). Buka sumber
[50] Texas Instruments, desain acuan TIDU385A, Nov. 2014, hlm. 27 (rangkuman NAMUR NE43). Buka sumber
[51] WIKA, manual termometer hambatan TR10-W dan TC10-W, hlm. 9 (batas toleransi Pt100 menurut DIN EN 60751). Buka sumber
[52] NIST, layanan kalibrasi industrial platinum resistance thermometer, tabel ketidakpastian kalibrasi, diakses 30 Des. 2026. Buka sumber
[53] NIST/SEMATECH e-Handbook of Statistical Methods, subbab 8.4.5.1 (batas bawah MTBF pada uji tanpa kegagalan). Buka sumber
[54] Seeed Studio Wiki, uji cyclictest pada Jetson Orin Nano Super dengan kernel standar dan PREEMPT_RT, diakses 30 Des. 2026. Buka sumber
[55] NVIDIA, Jetson Linux Developer Guide R39.2.2, tabel mode daya Jetson Orin Nano Super (25 W: CPU 1.344 MHz; MAXN_SUPER: CPU 1.728 MHz). Buka sumber
[56] Espressif, ESP32 Series Datasheet, subbab 4.9 (Tabel 4-3, 4-4, 4-6) dan Tabel 5-4. Buka sumber
[57] NVIDIA, Jetson Orin Nano Developer Kit User Guide (daya 7–25 W); NVIDIA Technical Blog, “Jetson Orin Nano Developer Kit gets a super boost”, Des. 2024. Buka sumber
[58] Core Electronics, NVIDIA Jetson Orin Nano Super Developer Kit (catu 19 V 45 W; 103 × 90,5 × 34,77 mm; 7–25 W), diakses 30 Des. 2026. Buka sumber
[59] Emerson, Rosemount 3051 Pressure Transmitter, datasheet 00813-0100-4001, hlm. 76 (akurasi acuan 0,04% rentang). Buka sumber
[60] Sirkuitku, layanan cetak PCB FR4 Rp1.200/cm², diakses 29 Okt. 2026.
[61] Eltech Online, USB logic analyzer 24 MHz 8 kanal, diakses 15 Des. 2026.
Lainnya: data teknis, harga energi, dan emisi
[62] World Bank, Commodity Price Data (The Pink Sheet), Juni 2024, hlm. 1 (gas alam Eropa: Maret 8,55; April 9,09 USD/MMBtu). Buka sumber
[63] S&P Global Energy, berita EU ETS, 9 Nov. 2026 (penilaian Platts 6 Nov. 2026 untuk EUA Des. 2026: 86,69 EUR/ton CO₂e). Buka sumber
[64] US EPA, Emission Factors for Greenhouse Gas Inventories, 2024, Tabel 1 (gas alam: 53,06 kg CO₂/MMBtu). Buka sumber
[65] European Central Bank, Economic Bulletin 2/2024, Statistics, Tabel 4.9, hlm. S 16 (rerata 1,090 USD/EUR Des. 2023; 1,091 Jan. 2024). Buka sumber
[66] Espressif, ESP32 Technical Reference Manual, v5.9, hlm. 314 (susunan frame data UART). Buka sumber
[67] Texas Instruments, A Basic Guide to I2C, SBAA565, hlm. 8 (tiap byte diikuti bit ACK). Buka sumber
[68] Equinor, “Snøhvit”, diakses 30 Des. 2026 (mulai berproduksi Agustus 2007, pipa 143 km, sekitar 5% ekspor gas Norwegia, 6,5 juta rumah tangga). Buka sumber
[69] Statoil, berita produksi pertama Snøhvit, 21 Sep. 2007 (suhu −163 °C). Buka sumber
[70] Store norske leksikon, “Equinor” (saham negara 67%, kantor pusat Stavanger, nama Equinor sejak 2018). Buka sumber
[71] Astrimar, API 17 Technology Readiness Level Ladder (skala 0–7 industri migas bawah laut). Buka sumber
[72] US Department of Energy, EERE R 540.112-02, Technology Readiness Levels (skala 1–9; TRL 4 diuji di lab). Buka sumber
[73] R. Dirza, curriculum vitae di situs pribadi. Buka sumber
[74] R. Dirza, Coordinated Feedback-optimizing Control for Large Scale Processes, disertasi, NTNU, Juni 2024. Buka sumber
[75] S. Skogestad, daftar lulusan doktor dengan tempat kerjanya, NTNU. Buka sumber
[76] ITB, Kalender Pendidikan ITB 2026/2027 (Revisi): kuliah semester II mulai 1 Feb. 2027; libur Idulfitri 10–16 Mar.; UTS 29 Mar.–2 Apr. Buka sumber
[77] STEI ITB, berita Electrical Engineering Days 2025, Aula Timur ITB, 23–26 Juni 2025. Buka sumber
[78] STEI ITB, berita Electrical Engineering Days 2026, Aula Timur ITB, 23–25 Juni 2026. Buka sumber

## Slide 72: Tempat membeli komponen
Lampiran O
Kembali: ← slide 20; ← slide 22; daftar lampiran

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
| T11 | Soket DC barrel 5,5 × 2,1 mm | ichibot | Rp10.800 | – | Buka halaman toko |
| T12 | Box ABS 250 × 180 × 105 mm | IOTNEUTRON | Rp135.000 | 1 | Buka halaman toko |
| T13 | Adaptor 5 V 2 A | kedaicomp | Rp24.900 | 1 | Buka halaman toko |
| T14 | microSD 32 GB | SanDisk Indonesia | Rp215.800 | 1 | Buka halaman toko |
| T15 | Logic analyzer 24 MHz 8 kanal | DW-Store, Kab. Bandung | Rp89.890 | – | Buka halaman toko |
| T16 | Raspberry Pi 5, 8 GB (pembanding) | badank Electronic, Jakarta | Rp5.882.000 | – | Buka halaman toko |
| T17 | Rotary encoder (setelah B300) | toko-komponen, Kota Semarang | Rp21.000 | 1 | Buka halaman toko |
| T18 | Kabel USB-A panel (setelah B300) | MultiShopbdg, Bandung | Rp38.000 | 1 | Buka halaman toko |

Harga Tokopedia 30 Des. 2026 (T17 dan T18: 2 Jan. 2027), bisa berubah. Anggaran tunai dengan harga ini dan kontingensi 10%: Rp1.479.689, termasuk T17 dan T18. T12 hanya acuan harga.

Sumber: Tokopedia, 30 Des. 2026 dan 2 Jan. 2027; semua komponen tersedia di toko Indonesia

## Slide 73: Dasar bentuk produk
Lampiran P
Kembali: ← slide 8; daftar lampiran

| Pedoman dan bahan kuliah | Penerapan di alat |
|---|---|
| Wajib merancang hardware (Pedoman 2) | dua board, rantai sinyal, panel gangguan |
| Bukan software murni di PC (Pedoman 3.3.1) | pengendali fisik, kilang dimodelkan |
| Peneliti bisa menjadi user testbed (Pedoman 5.4) | pengguna: peneliti struktur kendali |
| Integrasi perangkat keras dan lunak (PPA01) | ESP32, Jetson, dan firmware dalam satu loop |

Bentuk yang sama ada di contoh bahan kuliah PPA02 [43]

|  | Kartu Intel Pro1000 XF | Alat uji ini |
|---|---|---|
| Yang belum diketahui | pengaruh lingkungan ekstrem | pengaruh perangkat kendali fisik |
| Produk | alat eksperimen + prosedur uji | alat uji + prosedur uji |


Sumber: [41], [42], [43]

## Slide 74: Alur satu sinyal antarmodul
Lampiran Q
Kembali: ← slide 16; ← slide 17; daftar lampiran
Contoh: suhu LNG −155 °C dibaca → perintah kompresor dikirim
M2 Model kilang
nilai sebenarnya
−155 °C
M4 DAC
kode 1862
→ 1,50 V
M5 Panel
kabel putus
atau bias
M4 Filter RC
meredam noise
M4 ADC
1,50 V
→ kode 12.000
M3 Validasi
nilai terbaca
−155 °C + error
M2 Model kilang
suhu baru
tiap 50 ms
M4 ADC
tegangan
→ kode
M4 Filter RC
meredam noise
M4 DAC
kode
→ tegangan AO1
M3 PI
daya kompresor
tiap 100 ms
M3 SOC: c = Hy
setpoint baru
tiap 1 s
Jalur digital UART: 27 pengukuran (D1) dan 14 perintah (D2), tanpa error analog
Nilai sebenarnya
hanya ada di model kilang, sehingga error bisa dihitung
Nilai terbaca
bacaan pengendali memuat error DAC, kabel, dan ADC
Perintah
pengendali memakai bacaan, bukan nilai sebenarnya

Sumber: dokumen B300; rentang −165 sampai −145 °C dipetakan ke 0–3 V; [47], [48]

## Slide 75: Dua sebab kilang menjauh dari optimum
Lampiran R
Kembali: ← slide 3; ← slide 4; ← slide 18; daftar lampiran
[Gambar: Kutipan halaman: Skogestad (2000), hlm. 495, subbab 5.2]
[1] Skogestad (2000), hlm. 495, subbab 5.2 Buka sumber
[Gambar: Kutipan halaman: Skogestad (2000), hlm. 496, persamaan 13]
[1] Skogestad (2000), hlm. 496, persamaan 13 Buka sumber
[Gambar: Kutipan halaman: Govatsmark dan Skogestad (2005), hlm. 2208, subbab 2.5.2]
[7] Govatsmark dan Skogestad (2005), hlm. 2208, subbab 2.5.2 Buka sumber
Dua jenis error
Setpoint error: optimumnya bergeser karena gangguan proses
Implementation error: nilai aktual ≠ setpoint
Implementation error = error ukur + error kendali
Alat uji memberi keduanya lewat perangkat fisik

Sumber: [1] hlm. 495–496; [7] hlm. 2208

## Slide 76: Derajat kebebasan dan komposisi
Lampiran S
Kembali: ← slide 8; daftar lampiran
[Gambar: Kutipan halaman: Jensen dan Skogestad (2006), subbab 3.1]
[22] Jensen dan Skogestad (2006), subbab 3.1 Buka sumber
[Gambar: Kutipan halaman: Jensen dan Skogestad (2006), subbab 3.4]
[22] Jensen dan Skogestad (2006), subbab 3.4 Buka sumber
[Gambar: Kutipan halaman: Jensen dan Skogestad (2009), hlm. 6658]
[23] Jensen dan Skogestad (2009), hlm. 6658 Buka sumber
Komposisi refrigeran adalah variabel operasi
9 dari 26 variabel manipulasi adalah komposisi
Studi itu menjaga komposisi tetap
Komposisi berubah lambat lewat make-up

Sumber: [22] subbab 3.1 dan 3.4; [23] hlm. 6658

## Slide 77: Pengaturan komposisi refrigeran
Lampiran T (1/2)
Kembali: ← slide 8; ← slide 10; ← slide 28; daftar lampiran; bagian 2/2 →
FF-1 → siklus LR
gas alam yang sudah didinginkan; sinyal analog AO2
FF-2 → siklus SR
gas alam cair; sinyal digital D2
FF-3 → siklus PR
aliran dari System 27; sinyal digital D2
Bila aliran ditambah, biaya turun berapa?
Aliran di P&ID saja (FF-1, FF-2, FF-3)
0
Diisi terus-menerus: etana, propana, N₂
−31,26
Fraksi ringan SR dibuang
−33,56
Diisi sekali: etana, propana, N₂
−163,25
USD/jam terhadap J* = 18.219,95. Penurunan terbesar setara 0,90%.
Aliran di P&ID kaya metana
jadi menambahkannya pada titik nominal tidak menurunkan biaya
Hasil simulasi steady state
model mengasumsikan sumber tambahan dan jalur buang

Sumber: simulasi model proses pada titik nominal; aliran make-up mengikuti P&ID

## Slide 78: Kendali komposisi di kilang Sakhalin
Lampiran T (2/2)
Kembali: ← slide 8; ← slide 28; daftar lampiran
[Gambar: Kutipan halaman: Nemov (2018), Gambar 8]
[33] Nemov (2018), Gambar 8 Buka sumber
[Gambar: Kutipan halaman: Nemov (2018), bagian hasil penerapan]
[33] Nemov (2018), bagian hasil penerapan Buka sumber
98,5%
waktu pengendali aktif, komposisi dalam rentang target
Toleransi rata-rata ±0,3 mol%
Dilakukan di kilang yang beroperasi
Sakhalin memakai MPC, kami memakai kendali rasio

Sumber: [33]

## Slide 79: Besar noise dan jumlah pengukuran
Lampiran U
Kembali: ← slide 18; daftar lampiran
[Gambar: Kutipan halaman: Verheyleweghen dan Jäschke, naskah pracetak, hlm. 20]
[24] Verheyleweghen dan Jäschke, naskah pracetak, hlm. 20 Buka sumber
[Gambar: Kutipan halaman: Verheyleweghen dan Jäschke, naskah pracetak, hlm. 20]
[24] Verheyleweghen dan Jäschke, naskah pracetak, hlm. 20 Buka sumber
[Gambar: Kutipan halaman: Verheyleweghen dan Jäschke, naskah pracetak, hlm. 21, Gambar 6]
[24] Verheyleweghen dan Jäschke, naskah pracetak, hlm. 21, Gambar 6 Buka sumber
Studi SOC pada kilang LNG sebagai acuan
Noise suhu: 1 °C
Dari 49 calon, dipilih 8 pengukuran
Kurvanya turun tajam, lalu mendatar
Bandingkan bentuk kurva, bukan nilainya (Lampiran V)

Sumber: [24] naskah pracetak hlm. 20–21

## Slide 80: Pemilihan 17 pengukuran
Lampiran V
Kembali: ← slide 18; daftar lampiran
[Grafik, x: y]
- noise studi LNG (suhu 1 °C): 4: 18.85; 5: 7.99; 6: 4.36; 7: 3.43; 8: 2.96; 9: 2.64; 10: 2.45; 11: 2.3; 12: 2.24; 13: 2.2; 14: 2.19; 15: 2.17; 16: 2.16; 17: 2.16
- noise sekelas transmitter industri: 4: 6.191; 5: 2.453; 6: 0.245; 7: 0.211; 8: 0.199; 9: 0.188; 10: 0.184; 11: 0.182; 12: 0.18; 13: 0.179; 14: 0.178; 15: 0.178; 16: 0.178; 17: 0.178

| Kelompok | Lokasi | Jumlah |
|---|---|---|
| Tekanan | PR, LR, SR | 7 |
| Laju alir | PR1, PR2, LR, SR | 4 |
| Suhu gas alam | setelah PR (2), LR | 3 |
| Suhu kompresor | PR, LR, SR1 | 3 |
| Total |  | 17 |

Kerugian rata-rata (USD/jam)

| Noise yang dipakai | 6 ukur | 17 ukur |
|---|---|---|
| studi LNG (1 °C) | 4,36 | 2,16 |
| transmitter industri | 0,25 | 0,18 |

Kurva mendatar setelah 6 pengukuran. 17 bukan jumlah minimum.
Kerugian rata-rata terhadap jumlah pengukuran (skala log)

Sumber: simulasi model proses pada titik nominal; metode [2], [4]; noise suhu 1 °C dari [24]

## Slide 81: Self-optimizing control
Lampiran W (1/2)
Kembali: ← slide 7; ← slide 18; ← slide 24; ← slide 25; daftar lampiran; bagian 2/2 →
[Gambar: Kutipan halaman: Skogestad (2000), hlm. 488]
[1] Skogestad (2000), hlm. 488 Buka sumber
[Gambar: Kutipan halaman: Alstad, Skogestad, dan Hori (2009), hlm. 142, Teorema 1]
[4] Alstad, Skogestad, dan Hori (2009), hlm. 142, Teorema 1 Buka sumber
Setpoint tetap, kerugian tetap kecil
c = Hy: gabungan berbobot dari pengukuran y
H dan cs dihitung offline
SOC memilih variabel yang dijaga, PI menjaganya

Sumber: [1] hlm. 488; [4] hlm. 142

## Slide 82: Cara menghitung matriks H
Lampiran W (2/2)
Kembali: ← slide 7; ← slide 18; daftar lampiran
H memberi bobot pada tiap pengukuran supaya c = Hy tetap dekat optimum
F
pergeseran y optimum saat gangguan berubah
Wd dan Wn
besar gangguan dan besar noise
Gy
perubahan y saat perintah berubah
H
bobot tiap pengukuran, 4 × 17
[Gambar: Kutipan halaman: Halvorsen dkk. (2003), hlm. 3279, pers. 38–42]
[2] Halvorsen dkk. (2003), hlm. 3279, pers. 38–42 Buka sumber
HF ≈ 0, tetapi HGy ≠ 0
c optimum hampir tidak bergeser karena gangguan, tetapi c tetap bisa digerakkan perintah
Noise besar → bobot kecil
bacaan dengan noise besar diberi bobot kecil
Kerugian terburuk = ½ σ̄(M)²
Md dari gangguan, Mn dari error ukur dan kendali

Sumber: [2] hlm. 3279; [4] hlm. 142

## Slide 83: Tugas 12 perintah dan pasangannya
Lampiran X (1/2)
Kembali: ← slide 18; ← slide 29; daftar lampiran; bagian 2/2 →

| Tugas | Yang dijaga | Diatur oleh | RGA |
|---|---|---|---|
| 5 loop PI | Suhu LNG | kompresor SR1 | 0,69 |
|  | Superheat 1 (PR) | valve PR tekanan menengah | 0,94 |
|  | Superheat 2 (PR) | valve PR tekanan rendah | 0,85 |
|  | Superheat 3 (LR) | valve LR | 0,90 |
|  | Superheat 4 (SR) | valve SR | 0,64 |
| 3 batas aktif | Daya motor LR | kompresor LR | – |
|  | Tekanan kondensor PR | setpoint tekanan PR | – |
|  | Tekanan keluar SR | setpoint tekanan SR | – |
| 4 SOC | c1, mewakili suhu keluar SR1 | kompresor SR2 | 1,00 |
|  | c2, mewakili laju alir PR2 | kompresor PR1 | 0,52 |
|  | c3, mewakili laju alir SR | kompresor PR2 | 0,80 |
|  | c4, mewakili suhu keluar LR | setpoint tekanan LR | 1,00 |

5 menjaga peralatan
suhu LNG sesuai produk, dan refrigeran masuk kompresor sebagai uap
3 menjaga batas
dijaga tepat di batas, karena di situlah optimumnya
4 mencari optimum
sisa derajat kebebasan, dipakai SOC
Semua RGA positif
bila c2 dan c3 ditukar: 0,48 dan 0,20

Sumber: analisis steady state model proses pada titik nominal daerah R1; aturan RGA [12], contohnya di Lampiran AI

## Slide 84: Lapisan kendali
Lampiran X (2/2)
Kembali: ← slide 18; ← slide 29; daftar lampiran
[Gambar: Kutipan halaman: Skogestad (2004), hlm. 220, Gambar 1]
[3] Skogestad (2004), hlm. 220, Gambar 1 Buka sumber
[Gambar: Kutipan halaman: Skogestad (2023), hlm. 9]
[13] Skogestad (2023), hlm. 9 Buka sumber
Lapisan atas lambat, lapisan bawah cepat
SOC tiap 1 s: mengubah setpoint
PI tiap 100 ms: menjaga nilai di setpoint
Rasio konstanta waktu 4 sampai 10 kali, diukur di B400

Sumber: [3] hlm. 220; [13] hlm. 9

## Slide 85: Daerah batas aktif
Lampiran Y (1/2)
Kembali: ← slide 18; ← slide 25; ← slide 29; daftar lampiran; bagian 2/2 →
[Gambar: Kutipan halaman: Jacobsen dan Skogestad (2011), hlm. 11226]
[5] Jacobsen dan Skogestad (2011), hlm. 11226 Buka sumber
[Gambar: Kutipan halaman: Jacobsen dan Skogestad (2011), hlm. 11232]
[5] Jacobsen dan Skogestad (2011), hlm. 11232 Buka sumber
Batas aktif berubah mengikuti gangguan
Variabel yang dijaga bisa berbeda tiap daerah
Di model kami: R1 20 kasus, R2 3 kasus
10 kasus lain tidak punya optimum acuan

Sumber: [5] hlm. 11226 dan 11232

## Slide 86: Rancangan perpindahan daerah operasi
Lampiran Y (2/2)
Kembali: ← slide 18; ← slide 29; daftar lampiran
Baca gangguan
laju gas dan suhu air laut
Lewat garis batas?
ambang masuk ≠ ambang keluar
Konfirmasi
3 sampel berturut-turut, 2 s
Ganti H dan setpoint
integrator PI disesuaikan

| Yang dijaga | Caranya | Diuji lewat |
|---|---|---|
| Tidak bolak-balik | celah antarambang lebih lebar dari noise | T-S17 |
| Cepat | total ≤ 3 s sejak syarat terpenuhi | T-S16 |
| Perintah tidak melonjak | lonjakan ≤ 1% rentang | log T-S16 |
| Data tidak valid | tetap di daerah terakhir, lalu BACKUP | T-S06 |

R2 berasal dari anggapan fase tetap
bila fase dihitung ulang, batas aktifnya sama dengan R1; selisih biaya < 0,2 USD/jam
Periksa dulu di B400
cukupkah satu matriks H untuk seluruh rentang uji?

Sumber: rancangan sistem kendali; daerah R1 dan R2 dari simulasi model proses; dasar pustaka di Lampiran AI

## Slide 87: Perbandingan metode kendali
Lampiran Z (1/2)
Kembali: ← slide 7; daftar lampiran; bagian 2/2 →

| Metode | Cara kerja | Kendala untuk proyek ini | Rujukan |
|---|---|---|---|
| SOC | menjaga gabungan pengukuran tetap | berlaku selama batas aktifnya sama | [1], [9] |
| Tabel setpoint | membaca setpoint dari tabel | tidak merespons hal di luar indeks tabel | [16] |
| RTO | menghitung ulang optimum saat operasi | menunggu steady state | [8], [3] |
| Feedback RTO | mengejar optimum lewat umpan balik | perlu estimasi gradien | [8] |
| MPC | memprediksi, lalu mengoptimalkan | perlu optimasi di tiap siklus | [3] |
| Economic MPC | MPC dengan tujuan biaya | model harus akurat di banyak skala waktu | [9] |
| Reinforcement learning | belajar dari data | butuh data sangat banyak | [10] |

Mengapa SOC? Hitungan beratnya dilakukan offline, jadi ESP32 cukup menghitung c = Hy dan PI.

Sumber: sintesis tim dari pustaka pada kolom Rujukan; halaman aslinya ada di dua slide berikutnya

## Slide 88: RTO, MPC, dan reinforcement learning
Lampiran Z (2/2)
Kembali: ← slide 7; daftar lampiran
[Gambar: Kutipan halaman: Krishnamoorthy dan Skogestad (2022), hlm. 2]
[8] Krishnamoorthy dan Skogestad (2022), hlm. 2 Buka sumber
[Gambar: Kutipan halaman: Skogestad (2004), hlm. 229]
[3] Skogestad (2004), hlm. 229 Buka sumber
[Gambar: Kutipan halaman: Jäschke dkk. (2017), hlm. 4 berkas artikel]
[9] Jäschke dkk. (2017), hlm. 4 berkas artikel Buka sumber
[Gambar: Kutipan halaman: Devarakonda dkk. (2025), subbab 5.2]
[10] Devarakonda dkk. (2025), subbab 5.2 Buka sumber
Lebih mampu, tetapi lebih berat
RTO harus menunggu steady state
MPC cocok bila batas aktif berubah
Economic MPC perlu model akurat di banyak skala waktu
RL butuh data sangat banyak

Sumber: [8] hlm. 2; [3] hlm. 229; [9] hlm. 4 pada berkas artikel; [10] subbab 5.2

## Slide 89: Aturan tuning PI
Lampiran AA
Kembali: ← slide 18; ← slide 21; daftar lampiran
[Gambar: Kutipan halaman: Skogestad (2003), hlm. 296, persamaan 23–25]
[6] Skogestad (2003), hlm. 296, persamaan 23–25 Buka sumber
[Gambar: Kutipan halaman: Skogestad (2003), hlm. 296]
[6] Skogestad (2003), hlm. 296 Buka sumber
Kita hanya memilih τc
τc = θ: cepat, tetapi tetap tahan terhadap error model
θ ditambah 0,13 s dari rantai sinyal
Rentang τ dan θ semua loop: Lampiran A

Sumber: [6] hlm. 296

## Slide 90: Respons suhu LNG pada simulasi
Lampiran AB
Kembali: ← slide 21; ← slide 24; ← slide 48; daftar lampiran
[Grafik, x: y]
- setpoint turun 1 K: -10: -155.4; -6: -155.4; -2: -155.4; 2: -155.407; 6: -155.525; 10: -155.782; 14: -156.044; 18: -156.222; 22: -156.32; 26: -156.362; 30: -156.374; 34: -156.37; 38: -156.36; 42: -156.349; 46: -156.34; 50: -156.333; 54: -156.328; 58: -156.326; 62: -156.326; 66: -156.327; 70: -156.329; 74: -156.332; 78: -156.336; 82: -156.34; 86: -156.344; 90: -156.348; 94: -156.352; 98: -156.357; 102: -156.362; 106: -156.366; 110: -156.371; 114: -156.375; 118: -156.379
- gas umpan naik 3%: -10: -155.4; -6: -155.4; -2: -155.4; 2: -155.359; 6: -155.326; 10: -155.295; 14: -155.271; 18: -155.256; 22: -155.252; 26: -155.255; 30: -155.263; 34: -155.274; 38: -155.287; 42: -155.299; 46: -155.31; 50: -155.319; 54: -155.327; 58: -155.333; 62: -155.338; 66: -155.343; 70: -155.347; 74: -155.35; 78: -155.353; 82: -155.356; 86: -155.358; 90: -155.361; 94: -155.364; 98: -155.367; 102: -155.37; 106: -155.373; 110: -155.376; 114: -155.379; 118: -155.382
[Grafik, x: y]
- ekor respons setpoint turun 1 K: 60: -156.326; 80: -156.338; 100: -156.359; 120: -156.381; 140: -156.399; 160: -156.412; 180: -156.42; 200: -156.424; 220: -156.426; 240: -156.426; 260: -156.425; 280: -156.423; 300: -156.421; 320: -156.419; 340: -156.417; 360: -156.415; 380: -156.413; 400: -156.412; 420: -156.411; 440: -156.41; 460: -156.409; 480: -156.408; 500: -156.408; 520: -156.407; 540: -156.407; 560: -156.406; 580: -156.406
- pita ±2% (±0,02 K): 60: -156.38; 600: -156.38
- batas bawah pita: 60: -156.42; 600: -156.42
21 s
mencapai 90% setelah setpoint turun 1 K
2,6%
overshoot, batas S14 15%
0,15 K
simpangan terbesar saat gas umpan naik 3%
≈ 311 s
baru stabil di ±2% → tuning ulang PI di B400
Satu loop, tanpa hardware. Di kilang LNG kecil, suhu kembali ke setpoint dalam beberapa menit [32].

Sumber: simulasi model kilang di alat uji, satu loop suhu LNG; pembanding [32], dirujuk dari abstraknya

## Slide 91: Pemeriksaan model proses
Lampiran AC (1/2)
Kembali: ← slide 6; ← slide 10; ← slide 27; ← slide 28; daftar lampiran; bagian 2/2 →

| Yang diperiksa | Hasil | Kesimpulan |
|---|---|---|
| Neraca energi | selisih 0,29 kW dari 270 MW | cocok |
| Hitung ulang dengan program lain | selisih 0,13 kW dari 139,52 MW | cocok |
| 30 titik awal acak | semuanya menuju optimum yang sama | konsisten |
| Siklus dua tingkat, tesis NTNU | COP 1,3419 dan 1,6290; tesis 1,342 dan 1,629 | cocok |
| Entalpi terhadap GERG-2008 | gas −0,9%; refrigeran −1,1 sampai +5,7% | cukup dekat |
| Model dinamik terhadap steady state | suhu LNG ≤ 0,18 K, biaya ≤ 0,28% | memadai |
| Kasus MFC Jensen 2006 | selisih −3,2% dan +2,4%, batas 1% | belum terpenuhi |

Data operasi kilang tidak tersedia
jadi model dicek, tanpa kalibrasi ke data kilang
Dinamika masih terlalu cepat
lima loop 6–67 kali; disesuaikan di B400 (S38)

Sumber: simulasi model proses; pembanding [25] hlm. 46, [22]; persamaan keadaan GERG-2008

## Slide 92: Acuan pemeriksaan model
Lampiran AC (2/2)
Kembali: ← slide 10; ← slide 28; daftar lampiran
[Gambar: Kutipan halaman: Verheyleweghen (2015), persamaan 3.45 dan 3.46]
[25] Verheyleweghen (2015), persamaan 3.45 dan 3.46 Buka sumber
[Gambar: Kutipan halaman: Sargent (2015), hlm. 1734]
[21] Sargent (2015), hlm. 1734 Buka sumber
[Gambar: Kutipan halaman: Leguizamón Robayo (2016), Gambar 5.1, mengutip Nekså dkk. (2010)]
[30] Leguizamón Robayo (2016), Gambar 5.1, mengutip Nekså dkk. (2010) Buka sumber
[Gambar: Kutipan halaman: Nekså dkk. (2010), abstrak]
[31] Nekså dkk. (2010), abstrak Buka sumber
Hasil kami sama dengan tesis NTNU
COP nominal: 1,3419, di tesis 1,342
COP maksimum: 1,6290, di tesis 1,629
Berikutnya: penilaian ahli (face validation)
Unit LNG kecil sudah divalidasi dengan data ukur; untuk Hammerfest belum ada validasi yang dipublikasikan

Sumber: [25] hlm. 46; [21] hlm. 1734; [30] Gambar 5.1; [31] abstrak

## Slide 93: Data publik kilang Hammerfest
Lampiran AD (1/2)
Kembali: ← slide 2; ← slide 6; ← slide 10; ← slide 14; daftar lampiran; bagian 2/2 →
[Gambar: Kutipan halaman: Linde Engineering, brosur LNG Technology, hlm. 12]
[26] Linde Engineering, brosur LNG Technology, hlm. 12 Buka sumber
Skala model mengikuti data pemasok
4,3 juta ton LNG per tahun
243 kWh per ton LNG
Didinginkan langsung dengan air laut
Untuk cek skala saja, tanpa kalibrasi

Sumber: [26] hlm. 12

## Slide 94: Air laut pendingin
Lampiran AD (2/2)
Kembali: ← slide 10; ← slide 14; daftar lampiran
[Gambar: Kutipan halaman: Neby, NFF Publication 16, hlm. 107]
[27] Neby, NFF Publication 16, hlm. 107 Buka sumber
[Gambar: Kutipan halaman: Neby, NFF Publication 16, hlm. 107]
[27] Neby, NFF Publication 16, hlm. 107 Buka sumber
[Gambar: Kutipan halaman: Rian dkk. (2006), hlm. 4]
[28] Rian dkk. (2006), hlm. 4 Buka sumber
Diambil dari kedalaman 80 m, sekitar 4 °C
Suhunya hampir tetap sepanjang tahun
Rentang uji 6–9 °C adalah skenario, bukan catatan musiman

Sumber: [27] hlm. 107; [28] hlm. 4

## Slide 95: Sumber angka latar
Lampiran AE
Kembali: ← slide 28; daftar lampiran

| Angka | Nilai | Asal | Pengaruh |
|---|---|---|---|
| Kapasitas kilang | 4,3 juta ton/tahun | brosur Linde [26] | laju gas umpan |
| Daya motor PR, LR, SR | 65, 32, 65 MW | data pemasok motor [29] | LR mencapai batasnya |
| Daya poros nominal | 139,52 MW | simulasi model proses | menentukan J* |
| Harga gas | 9 USD/MMBtu | ditetapkan; pembanding 8,55–9,09 [62] | +1 USD: J* +1.296 USD/jam |
| Harga CO₂ | 86,69 EUR/ton | penilaian EUA 6 Nov. 2026 [63] | +1 EUR: J* +75,6 USD/jam |
| Faktor emisi gas | 53,06 kg CO₂/MMBtu | US EPA [64] | biaya CO₂ |
| Kurs | 1,10 USD/EUR | rerata Des. 2023–Jan. 2024 [65] | biaya CO₂ |
| Waktu operasi | 8.000 jam/tahun | patokan perhitungan | hasil tahunan |
| Error suhu LNG | 0,4 K dan 0,6 K | dua tingkat sensitivitas | 281,4 dan 417,2 USD/jam |

Angka ekonomi tidak menentukan kelulusan alat uji (slide 9).

Sumber: lihat kolom Asal

## Slide 96: Instrumen ukur kompresor
Lampiran AF
Kembali: ← slide 18; daftar lampiran
[Gambar: Kutipan halaman: Copeland 35391SB, hlm. 3–9]
[34] Copeland 35391SB, hlm. 3–9 Buka sumber
[Gambar: Kutipan halaman: Copeland 35391SB, hlm. 3–9]
[34] Copeland 35391SB, hlm. 3–9 Buka sumber
Sensornya sudah lazim ada di kompresor
4 tekanan dan 4 suhu dipakai pengendali kompresor
10 dari 17 pengukuran kami sejenis
Daftar sensor Hammerfest tidak dipublikasikan

Sumber: [34] hlm. 3–9

## Slide 97: HIL pada sistem pendingin dan industri proses
Lampiran AG (1/3)
Kembali: ← slide 8; daftar lampiran; bagian 2/3 →
[Gambar: Kutipan halaman: Li dkk. (2025), hlm. 4, Gambar 2]
[19] Li dkk. (2025), hlm. 4, Gambar 2 Buka sumber
[Gambar: Kutipan halaman: Li dkk. (2025), hlm. 5, Gambar 3]
[19] Li dkk. (2025), hlm. 5, Gambar 3 Buka sumber
[Gambar: Kutipan halaman: Gao dkk. (2016), hlm. 5, Gambar 2]
[18] Gao dkk. (2016), hlm. 5, Gambar 2 Buka sumber
Prosesnya dimodelkan, pengendalinya fisik
Refrigerator helium skala besar: pengendalinya PLC
Kolom distilasi: pengendalinya DCS Siemens PCS 7
Kami memakai susunan serupa dengan dua embedded board

Sumber: [19] hlm. 4–5; [18] hlm. 5

## Slide 98: Selisih simulasi dan HIL
Lampiran AG (2/3)
Kembali: ← slide 8; daftar lampiran; bagian 3/3 →
[Gambar: Kutipan halaman: Haggag dkk. (2023), Gambar 4]
[20] Haggag dkk. (2023), Gambar 4 Buka sumber
[Gambar: Kutipan halaman: Haggag dkk. (2023), Gambar 5]
[20] Haggag dkk. (2023), Gambar 5 Buka sumber
Hasil HIL tidak persis sama dengan simulasi
Menurut penulis: solver berbeda dan model HIL lebih sederhana
Selisih belum tentu akibat sinyal fisik
Pembanding kami: uji tanpa gangguan di alat yang sama

Sumber: [20] Gambar 4 dan 5

## Slide 99: Injeksi gangguan sinyal
Lampiran AG (3/3)
Kembali: ← slide 8; daftar lampiran
[Gambar: Kutipan halaman: Short dkk. (2015), hlm. 871]
[17] Short dkk. (2015), hlm. 871 Buka sumber
[Gambar: Kutipan halaman: Short dkk. (2015), hlm. 872]
[17] Short dkk. (2015), hlm. 872 Buka sumber
[Gambar: Kutipan halaman: Short dkk. (2015), hlm. 873, Tabel 1]
[17] Short dkk. (2015), hlm. 873, Tabel 1 Buka sumber
Uji normal, lalu tambah gangguan
Polanya sama dengan rencana uji kami
Rasio ISE naik menjadi 677% dan 319%
Makin besar, makin buruk kinerjanya

Sumber: [17] hlm. 871–873

## Slide 100: Hubungan error sinyal dan suhu LNG
Lampiran AH
Kembali: ← slide 21; ← slide 25; ← slide 28; daftar lampiran
Rentang 20 K dipetakan ke 3 V, jadi 1% = 30 mV = 0,2 K
Error alat uji, hasil hitungan
0,11% = 3,24 mV = 0,02 K
Batas S07
1% = 30 mV = 0,2 K
Error sensor pada analisis kerugian
2% = 60 mV = 0,4 K → 281,4 USD/jam
Error sensor lebih besar
3% = 90 mV = 0,6 K → 417,2 USD/jam
Bias terbesar dari panel M5
5% = 150 mV = 1 K
Alat uji jauh lebih teliti
0,02 K dibanding gangguan 0,4 K yang ditirunya
Terburuk 0,10 K
bila INL DAC tidak berkurang oleh kalibrasi (Lampiran AK)
Belum diukur
ukur error aktual saat uji satu kanal (S07)

Sumber: perhitungan rancangan; rentang TLNG −165 sampai −145 °C dipetakan ke 0–3 V

## Slide 101: RGA saat loop lain ikut bekerja
Lampiran AI (1/3)
Kembali: ← slide 18; daftar lampiran; bagian 2/3 →
Dua loop SOC memakai dua kompresor PR
Kompresor PR1
perintah
Kompresor PR2
perintah
c2
laju alir PR2
c3
laju alir SR
0,52
0,80
0,20
0,48
Garis utuh = pasangan terpilih. Putus-putus = pengaruh silang.
Gain saat loop lain aktif = 1/RGA kali gain sendiri
RGA 1,00
1×, loop lain tidak berpengaruh
RGA 0,80 (c3)
1,25×
RGA 0,52 (c2)
1,9×, jadi diperiksa di B400
RGA 2,00
0,5×, perintah terasa lemah
RGA negatif: arah responsnya terbalik, jadi dihindari
[Gambar: Kutipan halaman: Hovd dan Skogestad (1993), hlm. 2]
[12] Hovd dan Skogestad (1993), hlm. 2 Buka sumber
[Gambar: Kutipan halaman: Hovd (1993), lembar presentasi 9]
[12] Hovd (1993), lembar presentasi 9 Buka sumber

Sumber: [12] hlm. 2 dan lembar presentasi 9; nilai dari Lampiran X; [13] hlm. 9

## Slide 102: Perpindahan daerah
Lampiran AI (2/3)
Kembali: ← slide 29; daftar lampiran; bagian 3/3 →
[Gambar: Kutipan halaman: Krishnamoorthy dan Skogestad (2020), hlm. 1, abstrak]
[14] Krishnamoorthy dan Skogestad (2020), hlm. 1, abstrak Buka sumber
[Gambar: Kutipan halaman: Hespanha dkk. (2003), hlm. 263]
[15] Hespanha dkk. (2003), hlm. 263 Buka sumber
[Gambar: Kutipan halaman: Skogestad (2023), hlm. 43]
[13] Skogestad (2023), hlm. 43 Buka sumber
Pindah daerah tanpa bolak-balik dan tanpa lonjakan
Selector memilih variabel yang dikendalikan
Dwell time: waktu minimum antarperpindahan
Bumpless transfer: perintah baru mulai dari nilai perintah terakhir

Sumber: [14] hlm. 1; [15] hlm. 263; [13] hlm. 43

## Slide 103: Tabel setpoint
Lampiran AI (3/3)
Kembali: ← slide 7; daftar lampiran
[Gambar: Kutipan halaman: Ham dkk. (2026), hlm. 2, subbab III.B]
[16] Ham dkk. (2026), hlm. 2, subbab III.B Buka sumber
Dihitung dulu, lalu dibaca dari tabel
Dipakai pada pendingin data center
Indeksnya beban dan suhu wet-bulb
Kelemahannya: komposisi gas berubah, tabel tetap memberi setpoint yang sama

Sumber: [16] hlm. 2

## Slide 104: Deteksi kabel analog putus
Lampiran AJ (1/3)
Kembali: ← slide 19; ← slide 21; ← slide 24; ← slide 25; ← slide 48; daftar lampiran; bagian 2/3 →
DAC
MCP4725
Buffer
MCP6002
Kabel putus
sakelar panel
Pull-up 10 kΩ
ke 3,3 V
Filter RC
1 kΩ, 1 µF
ADC
ADS1115
Kabel putus → pull-up menaikkan tegangan > 3,05 V → BACKUP

|  | Nilai B300 | Usulan B400 |
|---|---|---|
| Pull-up; C | 100 kΩ; 10 µF | 10 kΩ; 1 µF |
| Ambang | 3,0 V | 3,05 V |
| Waktu naik dari 0 V | 2,40 s | 28 ms |
| Masuk BACKUP | > 1,8 s | 238 ms |
| Terburuk | > 1,8 s | 283 ms |


| Dari mana 238 ms? (ms) | Nominal | Terburuk |
|---|---|---|
| Tegangan naik ke 3,05 V | 28,4 | 48,1 |
| Menunggu giliran ADC | 4 | 5 |
| Rerata 6 sampel | 96 | 120 |
| Menunggu scan berikutnya | 100 | 100 |
| Mengganti mode | 10 | 10 |
| Jumlah, batas 300 | 238,4 | 283,1 |

Nilai B300 belum memenuhi S06
jadi nilainya diubah di B400
Masih hasil hitungan
dicek saat uji satu kanal, sebelum memesan PCB

Sumber: perhitungan rancangan; [47] hlm. 5, [49] hlm. 2; batas S06 ≤ 300 ms

## Slide 105: Dasar deteksi kabel putus
Lampiran AJ (2/3)
Kembali: ← slide 19; ← slide 21; daftar lampiran; bagian 3/3 →
[Gambar: Kutipan halaman: TIDU385A, hlm. 27]
[50] TIDU385A, hlm. 27 Buka sumber
[Gambar: Kutipan halaman: ADS111x, hlm. 5]
[47] ADS111x, hlm. 5 Buka sumber
[Gambar: Kutipan halaman: MCP6001/2/4, hlm. 2]
[49] MCP6001/2/4, hlm. 2 Buka sumber
Di luar rentang = tanda kerusakan
Industri 4–20 mA: ≤ 3,6 atau ≥ 21 mA berarti gagal
Alat uji: > 3,05 V berarti kabel putus
Buffer masih mencapai 3,0 V; laju ADC dapat meleset ±10%

Sumber: [50] hlm. 27; [47] hlm. 5; [49] hlm. 2

## Slide 106: Output pada mode FAULT
Lampiran AJ (3/3)
Kembali: ← slide 19; daftar lampiran
[Gambar: Kutipan halaman: MCP4725, hlm. 20]
[48] MCP4725, hlm. 20 Buka sumber
Model berhenti
board kilang
Perintah ditolak
D2 tidak dikirim
DAC turun ke 0 V
AO1 dan AO2
Log tetap jalan
sebab FAULT tercatat

| Sinyal | Saat FAULT |
|---|---|
| AI1–AI4, D1 | menahan nilai terakhir, ditandai tidak valid |
| D3 | ditolak sampai kembali ke INIT |
| ESP32 mati | board kilang berhenti sendiri |
| Saat dinyalakan | DAC mulai dari 0 V, dari EEPROM |

BACKUP menahan perintah paling lama 10 s
setelah itu perintah lama tidak lagi sesuai kondisi kilang → FAULT

Sumber: usulan rancangan B400; [48] hlm. 20; state diagram di slide 19

## Slide 107: Letak tiap error di saluran ukur
Lampiran AK (1/2)
Kembali: ← slide 21; daftar lampiran; bagian 2/2 →
DAC
MCP4725
2,59 mV
drift VDD 1,50
INL dan DNL 0,60
kuantisasi 0,40
drift gain 0,09
Buffer
MCP6002
0,10 mV
offset 0,10
Kabel 1 m
ground bersama
0,25 mV
drop ground 0,25
Filter RC
1 kΩ
0,05 mV
beban ADC 0,05
ADC
ADS1115
0,25 mV
INL dan noise 0,25
Total 3,24 mV = 0,11% rentang, batas S07 30 mV. DAC menyumbang lebih dari tiga perempatnya.
Tangga DAC: contoh satu anak tangga terlalu tinggi
DNL
apakah tinggi satu anak tangga sama dengan yang lain?
INL
apakah posisi tangga menyimpang dari posisi ideal (garis biru)?
[Gambar: Kutipan halaman: MCP4725, hlm. 3]
[48] MCP4725, hlm. 3 Buka sumber
Kalibrasi 11 titik
mengoreksi INL di titik yang diukur; 10 titik sela ikut diperiksa
Bila INL tidak berkurang sama sekali
0,53% termasuk multimeter, masih di bawah 1%

Sumber: [48] hlm. 3; [47] hlm. 5; angka mV dari slide 21, hasil hitungan

## Slide 108: Dua detik di kedua board
Lampiran AK (2/2)
Kembali: ← slide 16; ← slide 48; daftar lampiran
0 s
0,5 s
1 s
1,5 s
2 s
lama tiap kali
Jetson: Model kilang
tiap 50 ms
40 kali
≤ 5 ms (S01)
Kabel: Frame D1 dan D2
tiap 100 ms
20 kali
2,6 + 1,5 ms
ESP32: Lima loop PI
tiap 100 ms
20 kali
≤ 5 ms
ESP32: SOC: c = Hy
tiap 1 s
2 kali
di dalam scan PI
Lebar garis mengikuti skala waktu. Bagian kosong adalah waktu cadangan.
Periode ≠ waktu hitung
model mulai tiap 50 ms, selesai dalam ≤ 5 ms; sisanya untuk I/O, Wi-Fi, dan log
Kedua board bekerja bersamaan
ESP32 menghitung lima PI bergantian dalam satu scan
Yang perlu dijaga: 1.909 µs
latensi terburuk Linux standar pada board yang sama [54], 38% dari jatah 5 ms

Sumber: dokumen B300; spesifikasi S01–S05 dan S39; [54]. Lama hitung adalah batas atau anggaran, belum diukur

## Slide 109: Ketelitian sensor suhu LNG
Lampiran AL
Kembali: ← slide 28; daftar lampiran
[Gambar: Kutipan halaman: WIKA TR10-W, hlm. 9]
[51] WIKA TR10-W, hlm. 9 Buka sumber
[Gambar: Kutipan halaman: NIST, tabel ketidakpastian kalibrasi]
[52] NIST, tabel ketidakpastian kalibrasi Buka sumber
Error 0,4 K masuk akal bila sensornya dikalibrasi
Pt100 kelas B tanpa kalibrasi: ±1,08 K pada −155 °C
Kalibrasi NIST pada −196 °C: 2,3 mK
0,4 dan 0,6 K adalah skenario, bukan nilai datasheet

Sumber: [51] hlm. 9; [52]

## Slide 110: Harga dan pembanding board kilang
Lampiran AM
Kembali: ← slide 20; ← slide 22; daftar lampiran

|  | Jetson Orin Nano Super | Raspberry Pi 5 | Raspberry Pi 3 B |
|---|---|---|---|
| Harga toko | Rp11.650.000 | Rp5.882.000 | tidak dibandingkan |
| CPU | 6 inti, 1,34–1,73 GHz | 4 inti, 2,4 GHz | 4 inti, 1,2 GHz |
| Memori | 8 GB | 8 GB | 1 GB |
| Waktu hitung (S01) | belum diukur | belum diukur | belum diukur |
| Skor B300 | 4,38 | di luar matriks | 3,24 |

Jetson sudah tersedia
jadi tidak menambah anggaran tunai
GPU tidak dipakai
model hanya memakai CPU; enam inti memisahkan model, Wi-Fi, dan log
Bila alat diperbanyak
Raspberry Pi 5 diuji dulu, karena harganya sekitar setengah

Sumber: Tokopedia, 30 Des. 2026 (tautan di Lampiran O); [55]; uji kecepatan model di komputer x86

## Slide 111: Mengapa bukan separuh atau dua kali nilai TA: wajib lulus
Lampiran AN (1/3)
Kembali: ← slide 11; ← slide 12; daftar lampiran; bagian 2/3 →

| ID | Bila separuhnya | Nilai TA | Bila dua kalinya |
|---|---|---|---|
| S01 | 5%: board dengan waktu 3 ms pun gugur | 10% | 20%: ruang untuk log dan Wi-Fi menyempit |
| S05 | 50 ms: PI baru diperbarui tiap 100 ms | 100 ms | 200 ms: frame baru datang sebelum perintah selesai |
| S06 | 150 ms: di bawah batas umur frame 200 ms | 300 ms | 600 ms: perintah lama bertahan enam periode PI |
| S07 | 0,5%: hitungan terburuk 0,53% tidak lulus | 1% | 2%: sama besar dengan error sensor 0,4 K |
| S12 | 18 frame/jam: lebih ketat tanpa manfaat jelas | 36 frame/jam | 72 frame/jam: satu frame hilang tiap 50 s |
| S30 | 15 W: mode 25 W tidak muat | 30 W | 60 W: aliran udara 8,6 → 19,7 m³/jam |
| S31 | 175 × 125 × 60 mm: PCB panel tidak muat | 350 × 250 × 120 mm | 700 × 500 × 240 mm: empat kali luas meja |
| S32 | 1,25 kg: hanya 0,14 kg di atas perkiraan | 2,5 kg | 5 kg: lebih berat untuk dibawa satu orang |


Sumber: perhitungan dari B200 dan rancangan B300; nilai TA ditetapkan dengan alasan di Lampiran E

## Slide 112: Mengapa bukan separuh atau dua kali nilai TA: kinerja
Lampiran AN (2/3)
Kembali: ← slide 11; daftar lampiran; bagian 3/3 →

| ID | Bila separuhnya | Nilai TA | Bila dua kalinya |
|---|---|---|---|
| S03 | 5 ms: manfaat tambahannya belum terbukti | 10 ms | 20 ms: selang scan 80–120 ms |
| S14 | 7,5%: baru satu loop yang disimulasikan | 15% | 30%: 0,30 K pada suhu LNG |
| S17 | 0,5 per jam: paling banyak 4 dalam 8 jam | 1 per jam | 2 per jam: satu kali bolak-balik tiap jam |
| S22 | 2,5 menit: waktu pengguna baru belum diukur | 5 menit | 10 menit: ganti 3 struktur perlu 30 menit |
| S23 | 60 s: masuk kolom Ideal | 120 s | 240 s: 27% dari waktu pemasangan |
| S27 | 0,5%: 91 USD/jam terhadap J* | 1% | 2%: 364 USD/jam, di atas kerugian 281,4 |
| S28 | 7,5 menit: tersisa 5,5 menit setelah nyala | 15 menit | 30 menit sebelum uji pertama |
| S29 | 4 jam: cukup untuk pemeriksaan awal | 8 jam | 16 jam: mendekati Ideal 24 jam |
| S37 | 2,5%: 0,5 K, baru suhu LNG yang diperiksa | 5% | 10%: 2 K, bisa mengubah status batas |


Sumber: perhitungan dari B200 dan rancangan B300; nilai TA ditetapkan dengan alasan di Lampiran E

## Slide 113: Overshoot, indeks biaya, dan durasi uji
Lampiran AN (3/3)
Kembali: ← slide 11; daftar lampiran
[Grafik, x: y]
- θ −20%: 0: 0; 0.6: 0; 1.2: 24.8163; 1.8: 60.058; 2.4: 83.6996; 3: 94.5016; 3.6: 97.4191; 4.2: 97.1345; 4.8: 96.3075; 5.4: 95.907; 6: 96.0094; 6.6: 96.4019; 7.2: 96.8787; 7.8: 97.3243; 8.4: 97.6999; 9: 98.0078; 9.6: 98.263; 10.2: 98.4799; 10.8: 98.6681; 11.4: 98.8334; 12: 98.9788; 12.6: 99.1067; 13.2: 99.2188; 13.8: 99.3169; 14.4: 99.4027; 15: 99.4777; 15.6: 99.5432
- θ nominal: 0: 0; 0.6: 0; 1.2: 12.5439; 1.8: 48.9563; 2.4: 81.184; 3: 99.8686; 3.6: 106.072; 4.2: 104.7; 4.8: 100.689; 5.4: 97.19; 6: 95.3917; 6.6: 95.1745; 7.2: 95.8824; 7.8: 96.8648; 8.4: 97.7151; 9: 98.2871; 9.6: 98.6062; 10.2: 98.7666; 10.8: 98.8597; 11.4: 98.9431; 12: 99.0392; 12.6: 99.1472; 13.2: 99.2572; 13.8: 99.3595; 14.4: 99.4484; 15: 99.5229; 15.6: 99.5848
- θ +20%: 0: 0; 0.6: 0; 1.2: 0.124961; 1.8: 36.951; 2.4: 72.6099; 3: 100.418; 3.6: 114.306; 4.2: 116.044; 4.8: 110.475; 5.4: 102.657; 6: 96.2287; 6.6: 92.8062; 7.2: 92.3341; 7.8: 93.8149; 8.4: 96.0323; 9: 98.0385; 9.6: 99.3462; 10.2: 99.8916; 10.8: 99.8761; 11.4: 99.5892; 12: 99.2791; 12.6: 99.0908; 13.2: 99.064; 13.8: 99.1654; 14.4: 99.3315; 15: 99.5015; 15.6: 99.637
- batas S14: 0: 115; 16: 115
Jika τ 20% di bawah nilai saat tuning

| Overshoot | τ −20% | τ nominal | τ +20% |
|---|---|---|---|
| θ nominal | 6,2% | 4,1% | 5,5% |
| θ +20% | 16,5% | 11,7% | 10,4% |

Lulus S38 belum tentu lulus S14
overshoot bisa 16,5%, jadi S14 diuji langsung
1% dari J* = 182 USD/jam
kerugian kecil dihitung dari selisih dua uji (S27)
8 jam tanpa gagal
membuktikan satu sesi kerja, bukan umur alat (S29)
Dua frame hilang berurutan
memicu BACKUP walaupun totalnya hanya 0,1% (S12)

Sumber: perhitungan satu loop dengan aturan SIMC [6]; [53]; J* dari Lampiran A

## Slide 114: Asal angka latensi 11,1 ms
Lampiran AO (1/2)
Kembali: ← slide 21; daftar lampiran; bagian 2/2 →
2,6
D1
0,5
CRC
5,0
c = Hy dan PI
1,5
D2
0,5
DAC
1,0
jitter
dari ukuran frame dan baud rate UART
anggaran waktu, nilai aktualnya diukur di board
Frame D1 di kabel: 2,6 ms

| Hitungan | Hasil |
|---|---|
| 27 pengukuran × 4 byte + 7 byte | 115 byte |
| dianggarkan | 120 byte |
| tiap byte = start + 8 bit + stop | 10 bit |
| 120 × 10 / 460.800 bps | 2,6 ms |
| Frame D2: 68 × 10 / 460.800 bps | 1,5 ms |

[Gambar: [66] ESP32 Technical Reference Manual, hlm. 314]
[66] ESP32 Technical Reference Manual, hlm. 314 Buka sumber
Dari 27 pengukuran yang dikirim, SOC memakai 17
10 lainnya untuk batas dan pemantauan
11,1 ms dari batas 100 ms
sejak D1 diterima 8,5 ms, sesuai definisi S05

Sumber: [66] hlm. 314; dokumen B300; anggaran latensi di slide 21

## Slide 115: Waktu tulis DAC lewat I2C
Lampiran AO (2/2)
Kembali: ← slide 21; daftar lampiran
Contoh: kode 2048
separuh dari 4096 kode
3 byte lewat I2C
alamat, data, data
Output DAC berubah
setelah ACK byte ke-3
1,65 V
2048/4096 × 3,3 V
[Gambar: [48] MCP4725, hlm. 24, Figure 6-1]
[48] MCP4725, hlm. 24, Figure 6-1 Buka sumber

| Hitungan | Arti |
|---|---|
| 3 × (8 + 1) = 27 | clock: 8 bit + ACK [67] |
| 27 / 400 kHz | 67,5 µs, satu DAC |
| × 2 | 135 µs, AO1 dan AO2 |
| dianggarkan | 0,5 ms, termasuk antrean |

[Gambar: [48] MCP4725, hlm. 27]
[48] MCP4725, hlm. 27 Buka sumber
[Gambar: [47] ADS111x, hlm. 15]
[47] ADS111x, hlm. 15 Buka sumber
Membaca ADC lebih lama
250 SPS = 4 ms per saluran
4 saluran × 6 sampel = 96 ms

Sumber: [48] hlm. 24 dan 27; [47] hlm. 15; [67] hlm. 8. Hasil hitungan, belum diukur

## Slide 116: Jaringan pekerjaan dan float
Lampiran AP
Kembali: ← slide 26; ← slide 27; daftar lampiran
Jalur 1, PCB (Bennaya)
2.2 Rantai sinyal
2 minggu
3.1 Desain PCB
2 minggu
3.2 Cetak PCB
2 minggu
3.7 Rakit, uji unit
1 minggu
Jalur 2, model kilang (Yoga)
2.1 Model di board
3 minggu
3.5 Program M2
4 minggu
Pekerjaan yang masih punya float
3.4.1 c = Hy, PI
float 2 minggu
3.4.2 Mode, log
float 2 minggu
3.3 Beli modul
float 4 minggu
3.6 Enclosure
float 3 minggu
3.8 Integrasi
mulai setelah semua selesai
Setelah integrasi, semua berurutan
3.8
Integrasi
3.9
Dokumen B400
4.1.1
Uji A, B, G
4.1.2
Uji C–F, H, I
4.2 dan 4.3
8 jam; pengguna
4.4
Dokumen B500
5.2
Finalisasi
Float
lama penundaan tanpa menggeser tenggat
Kotak merah: float ≤ 1 minggu
jalur 1 dan 2 sama-sama kritis, bertemu di 3.8
Panah
pekerjaan berikutnya baru mulai setelah yang ini selesai

Sumber: WBS B300 (slide 49 dan slide 50). 3.4.2 dan 2.3 (link UART, float 4 minggu) juga masuk ke 3.8

## Slide 117: Mengapa back-off menambah biaya
Lampiran AQ
Kembali: ← slide 28; daftar lampiran
Setpoint tepat di batas: termurah, tetapi batas terlewati
batas proses, tidak boleh dilewati
Setpoint diberi jarak: batas aman, tetapi lebih mahal
batas proses, tidak boleh dilewati
back-off
Kerugian terbesar terhadap biaya terendah J* (USD/jam), hasil simulasi
SOC, hanya noise ukur
0,65
Back-off saja, 0,4 K
147,9
Back-off + error 0,4 K
281,4
Back-off + error 0,6 K
417,2
Tugas SOC
menjaga operasi dekat optimum tanpa menghitung ulang optimasi
Tugas alat uji (HIL)
mengukur error aktual, supaya back-off cukup tanpa berlebihan

Sumber: simulasi model proses (Lampiran A); gambar atas adalah ilustrasi

## Slide 118: Konfigurasi dan pemeriksaan saat INIT
Lampiran AR
Kembali: ← slide 19; daftar lampiran
Contoh isi file konfigurasi (D3)

| Bagian | Isi |
|---|---|
| daerah | R1 atau R2, dengan garis batasnya |
| H | 4 × 17 (R1), 3 × 17 (R2) |
| cs | 4 setpoint (R1), 3 setpoint (R2) |
| batas | batas proses dan back-off |
| PI | Kc dan τI untuk 5 loop |
| rasio | FF-1, FF-2, FF-3 |
| hash | sidik digital H, cs, dan setelan pengendali |

Yang terjadi sejak dinyalakan
File dibuat
hash dihitung
Jetson
hash dicek
ESP32
hash dicek lagi
Kalibrasi
11 titik
MANUAL
siap dipakai

| Diperiksa | Lulus bila | Angka batasnya |
|---|---|---|
| Hash | sama di ketiga tempat | sama persis (B300) |
| Isi file | ukuran H dan cs cocok, nilai masuk akal | ditetapkan di B400 |
| Kalibrasi | error sisa di 11 titik cukup kecil | ditetapkan di B400 |

Satu saja gagal → FAULT
AUTO terkunci, dan keluar dari FAULT hanya lewat reset
Mengapa hash?
satu angka di H berubah, hash-nya ikut berubah, jadi file yang rusak langsung ketahuan
Mengapa tiap dinyalakan?
tegangan 3,3 V acuan DAC bisa bergeser karena suhu

Sumber: dokumen B300, Subbab 3.2 dan Lampiran C; [48]
