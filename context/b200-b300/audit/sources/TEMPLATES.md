# Audit TEMPLATES: kepatuhan struktur B200-002 dan B300-001 terhadap template resmi 2026

## 1. Header

- Source id: TEMPLATES. Sumber: `course/templates/B200-2026.docx`, `B300-2026.docx`, `B100-2026.docx` (hanya front matter bersama).
- Dibaca: seluruh teks ketiga template (pandoc) termasuk teks panduan, tabel contoh, dan header/footer XML. Template B100 hanya untuk lembar sampul, tabel persetujuan, daftar isi, dan footer.
- Dibaca dari deliverable: B200-002 (14 halaman, semua halaman teks; halaman 1, 4, 6-9, 12 juga dilihat sebagai gambar) dan B300-001 (17 halaman, semua teks; halaman 6-8 dan 10-14 dilihat sebagai gambar), `slides.md` (37 slide) lengkap, plus `gantt.png`.
- Tidak dibaca / tidak bisa dipastikan: template dalam bentuk render LibreOffice (tidak dirender; layout template diambil dari teks). Panjang halaman per subbab di bawah adalah ESTIMASI dari render PDF (tingkat akurasi sekitar ±0,2 halaman), bukan hitungan dari Word. Tanda tangan basah tidak dapat dinilai dari PDF.
- Catatan template: template B200 dan B300 tidak memuat daftar gambar atau daftar tabel. Front matter template: lembar sampul, Data Pemeriksaan dan Persetujuan, Daftar Isi, Catatan Sejarah Perbaikan, lalu Bab 1. Jadi tidak ada elemen "daftar gambar/tabel" yang dituntut.

## 2. Requirements dari template

### Front matter (B100/B200/B300 sama)
- R1 REQUIRED: Lembar sampul: logo ITB dan kop, "Lembar Sampul Dokumen", dan bidang Judul Dokumen (diawali "TUGAS AKHIR TEKNIK ELEKTRO:"), Jenis Dokumen (SPESIFIKASI / DESAIN SISTEM), catatan kendali penyebaran, Nomor Dokumen (B200/B300-TAXXXX.YY.ZZZ), Nomor Revisi, Nama File (...-VVV), Tanggal Penerbitan, Unit Penerbit, Jumlah Halaman "(termasuk lembar sampul ini)".
- R2 REQUIRED: Tabel Data Pemeriksaan dan Persetujuan: Ditulis Oleh (tiga slot: nama, jabatan, tanggal, tanda tangan), Diperiksa Oleh, Disetujui Oleh.
- R3 REQUIRED: DAFTAR ISI yang memuat Daftar Isi, Catatan Sejarah Perbaikan Dokumen, semua bab dan subbab dengan nomor halaman.
- R4 REQUIRED: Catatan Sejarah Perbaikan Dokumen, tabel "Versi, Tgl, Oleh | Perbaikan".
- R5 REQUIRED: Footer: Nomor Dokumen, Nomor Revisi, Tanggal, Halaman x dari y, hak cipta Prodi.

### B200 (Spesifikasi)
- R6 REQUIRED: Bab 1 Pengantar dengan 1.1 Ringkasan Isi Dokumen (ringkas spesifikasi utama dan pendekatan verifikasi; "Hindari mengulang latar belakang masalah dari B100"; maks 0,5 halaman).
- R7 REQUIRED: 1.2 Tujuan Penulisan dan Aplikasi/Kegunaan (spesifikasi turunan dari kebutuhan, tujuan, karakteristik, konstrain B100; acuan tahap berikut; mendefinisikan cara verifikasi; maks 0,5 halaman).
- R8 REQUIRED: 1.3 Referensi: hanya yang dipakai sebagai dasar spesifikasi; format IEEE konsisten.
- R9 REQUIRED: 1.4 Daftar Singkatan (tabel Singkatan | Arti).
- R10 REQUIRED: Bab 2 Spesifikasi. Batas isi utama Bab 1-2: 6 halaman (di luar sampul, daftar isi, referensi, lampiran).
- R11 REQUIRED: 2.1 Spesifikasi Produk: setiap spesifikasi traceable, tidak ambigu, measurable/verifiable, abstrak (tidak bergantung implementasi), realistik; angka numerik dengan rentang/toleransi bila relevan; konsisten dengan karakteristik dan konstrain B100; maks 3 halaman (2.1 sampai 2.1.n).
- R12 REQUIRED: Tabel 1 Karakteristik Produk (No | Karakteristik Produk).
- R13 REQUIRED: Satu subbab per spesifikasi (2.1.1 ... ): keterkaitan dengan B100, target/rentang, alasan penetapan; maks 0,5 halaman masing-masing.
- R14 REQUIRED: 2.2 Tabel Spesifikasi Produk: Tabel 2 dengan kolom No | Karakteristik Produk (indeks dari Tabel 1/B100) | Spesifikasi | Target/Rincian; target, rentang/batas penerimaan, satuan; maks 1 halaman.
- R15 REQUIRED: 2.3 Verifikasi: metode pengukuran dan prosedur pengujian setiap spesifikasi.
- R16 REQUIRED: Satu tabel verifikasi per spesifikasi (2.3.n), baris Hal | Rincian | Metode Pengukuran (template kedua menulis "Metode Verifikasi") | Prosedur Pengujian | Kriteria Lulus; maks 0,5 halaman masing-masing.
- R17 REQUIRED: Bab 3 Lampiran: hanya dokumen pendukung yang benar-benar diperlukan (standar, datasheet, perhitungan pendukung batas spesifikasi, rincian setup verifikasi); tidak dihitung dalam batas halaman.
- R18 REQUIRED: Jumlah spesifikasi tidak dibatasi empat; tambah baris sesuai kebutuhan.

### B300 (Desain Sistem)
- R19 REQUIRED: 1.1 Ringkasan (konsep terpilih, arsitektur/desain utama, rencana implementasi; hindari mengulang B100/B200; maks 0,5 halaman); 1.2 Tujuan (B300 menerjemahkan B200 menjadi konsep dan desain siap implementasi; maks 0,5 halaman); 1.3 Referensi (hanya yang dipakai dalam keputusan desain); 1.4 Daftar Singkatan.
- R20 REQUIRED: Batas isi utama B300 (Bab 1-4): 8 halaman; referensi dan lampiran tidak dihitung.
- R21 REQUIRED: 2.1 Pilihan Sistem: arsitektur (utamakan blok diagram level 0 dan 1); interaksi pengguna dan antarmuka antar-subsistem; cara kerja/algoritma utama pada tingkat sistem bila relevan; keterkaitan modul dengan fungsi dan spesifikasi B200; konsisten dengan B100/B200; tidak mengulang alternatif solusi B100; maks 1 halaman.
- R22 REQUIRED (bersyarat): 2.2 Analisis bila ada alternatif: 2.2.1 Metode Analisis (decision matrix/AHP), 2.2.2 Analisis konsep; tidak mengulang deskripsi 2.1; maks 1 halaman.
- R23 REQUIRED: 2.3 Sistem yang akan dikembangkan: konsep terpilih, alasan utama, diagram arsitektur final bila perlu; maks 0,5 halaman.
- R24 REQUIRED: Bab 3 Desain Sistem: top-down, dekomposisi sampai cukup untuk implementasi; sub-blok mempertimbangkan alternatif dan trade-off; antarmuka penting antar-subblok (komunikasi, sinyal, format data); dokumentasikan keputusan desain utama dan trade-off.
- R25 REQUIRED: 3.1 Dekomposisi Fungsi: per subsistem/fungsi utama: Masukan, Luaran, Fungsi (tabel "Fungsi/Masukan/Luaran" sebagai contoh); maks 2 halaman.
- R26 REQUIRED: 3.2 Pemodelan Tingkah Laku: pilih model yang relevan (state diagram, flowchart, DFD, ERD, use case; tidak semua perlu); jelaskan komponen/algoritma terpilih dan satu-dua alternatif beserta alasan berdasarkan spesifikasi dan konstrain B200; hindari literature review. "Alternatif penulisan": struktur Bab 3 boleh disesuaikan asalkan dekomposisi, behavior model, keputusan desain terdokumentasi; maks 3 halaman.
- R27 REQUIRED: Bab 4 Jadwal Pengerjaan: Gantt chart sampai akhir TA II dengan pekerjaan utama, durasi, milestone, penanggung jawab anggota; maks 1 halaman.
- R28 REQUIRED: Bab 5 Lampiran (tidak dihitung dalam batas).

### Slide (tidak ada template slide dalam sumber ini)
- R29 RECOMMENDED: urutan dan penamaan slide mengikuti urutan bab/subbab dokumen yang dipresentasikan.

## 3. Matriks kepatuhan

| R# | B200 | B300 | Slide | Status | Bukti |
|---|---|---|---|---|---|
| R1 | Sampul hlm 1 | Sampul hlm 1 | 1 | MET | Semua bidang terisi; "Jumlah Halaman" 14 dan 17 sama dengan jumlah halaman PDF; Jenis SPESIFIKASI / DESAIN SISTEM; Nomor Revisi 002 / 001; nama file benar. Baris "Dokumentasi Produk Tugas Akhir" memang ada di template. |
| R2 | hlm 1 | hlm 1 | - | PARTLY | Dua penulis terisi, slot ketiga "-". Diperiksa = Nur Ahmadi, Disetujui = Anggera Bayuwindra. Kolom tanggal dan tanda tangan pemeriksa/penyetuju kosong (wajar sebelum disetujui); tanda tangan mahasiswa tidak tampak di PDF. Kolom Jabatan berisi "Mahasiswa / 13223010" (garis miring menggantung pada render). |
| R3 | hlm 2 | hlm 2 | 2 | MET | ToC memuat semua bab dan subbab. Lampiran L1-L5 / L1-L7 tidak muncul di ToC (hanya "Lampiran"); template juga hanya menampilkan "Lampiran". |
| R4 | hlm 3 | hlm 3 | 5 | MET | B200: baris 001 (30 Okt 2026) dan 002 (16 Des 2026); B300: 001. Kolom "Oleh" berisi "Tim TA", bukan inisial orang. |
| R5 | semua hlm | semua hlm | - | MET | Footer sama dengan template, nomor dokumen, revisi 002/001, tanggal 16/12/2026, "Halaman x dari 14/17". |
| R6 | 1.1 | - | 5 | PARTLY | 1.1 ada dan memuat delapan spesifikasi dan pendekatan verifikasi. Tetapi kalimat pembuka (kilang, tiga siklus, turbin gas, setiap megawatt = bahan bakar dan CO₂) adalah latar belakang masalah. Panjang sekitar 0,4-0,5 halaman (di batas). |
| R7 | 1.2 | - | - | MET | Memuat turunan dari B100, acuan B300/B400/B500, cara verifikasi (angka bersumber, [ASUMSI]). |
| R8 | 1.3 | - | 35-37 | MET | 22 referensi, format IEEE; semua dikutip di teks (cek otomatis: tidak ada nomor yang tidak dikutip). [9], [10] tanpa tahun. |
| R9 | 1.4 | 1.4 | - | MET | Tabel Singkatan/Arti ada di keduanya. |
| R10 | Bab 2 | - | 6-17 | CONFLICT (batas halaman) | Isi utama Bab 1-2 tanpa referensi: 1.1+1.2 (~0,55 hlm) + 1.4 (~0,4 hlm) + hlm 6-12 (~6,2 hlm) = sekitar 7,1-7,3 halaman terhadap batas 6. |
| R11 | 2.1 | - | 6, 8-13 | PARTLY | Kelima sifat disebut di 2.1; tiap SP punya angka, satuan, kondisi. 2.1 membentang hlm 6 sampai sekitar dua pertiga hlm 9 = sekitar 3,5 halaman terhadap batas 3. Beberapa target menyebut implementasi (lihat Isu M7). |
| R12 | Tabel 1 | - | - | MET | Tabel 1 ada; kolom diperluas dengan Need dan Spesifikasi (sesuai tujuan penjagaan keterkaitan). Tabel terpotong antar halaman (hlm 6-7). |
| R13 | 2.1.1-2.1.8 | - | 8-13 | PARTLY | Setiap SP punya Asal, Target, Alasan. Batas 0,5 halaman: SP1 sekitar 0,9 halaman, SP2 sekitar 0,5, SP8 sekitar 0,5 (hlm 7 dan 9). |
| R14 | 2.2 | - | 14 | MET | Tabel 2 memuat 8 baris, kolom benar. Tabel terpotong (satu baris di hlm 9, sisanya hlm 10). Nama SP di tabel disingkat dan berbeda dengan judul subbab (mis. "Batas proses" vs "Pemenuhan batas proses", "Cadangan dan manual", "Rekaman dan ulangan", "Ketahanan dan uji batas"). |
| R15 | 2.3 | - | 15-16 | MET | Pembuka 2.3 menetapkan pembacaan log 10 Hz, penganalisis logika, statistik, dan batas bawah keandalan. |
| R16 | 2.3.1-2.3.8, Tabel 3-10 | - | 15-16 | MET | Delapan tabel dengan baris Hal / Rincian / Metode Pengukuran / Prosedur Pengujian / Kriteria Lulus, tiap SP satu tabel. Hlm 12 hampir kosong (hanya Tabel 10). |
| R17 | Bab 3 (L1-L5) | - | 7, 17 | MET | L1 penelusuran, L2 kondisi uji dan rumus J, L3 dasar angka waktu, L4 bukti realisme, L5 alat ukur (setup verifikasi). Judul "Lampiran" bernomor 3 sesuai template. |
| R18 | Tabel 2 | - | 14 | MET | Delapan SP, tidak dibatasi empat. |
| R19 | - | 1.1-1.4 | - | MET | 1.1 memuat konsep K-A, arsitektur, jadwal dan kas (sekitar 0,45 halaman); 1.2 ringkas; 26 referensi, semua dikutip; singkatan ada. |
| R20 | - | Bab 1-4 | - | CONFLICT (batas halaman) | 1.1/1.2 (~0,6) + 1.4 (~0,4) + Bab 2 (~2,5) + Bab 3 (~4,4) + Bab 4 (~0,6) = sekitar 8,4-8,6 halaman terhadap batas 8. |
| R21 | - | 2.1 | 18 | PARTLY | Diagram level 0 dan 1 (Gambar 1-2), konteks pengguna (operator, insinyur), tiga konsep. Tetapi (a) keterkaitan modul dengan fungsi dan spesifikasi B200 tidak ada di 2.1 (hanya di Tabel 2 dan L1); (b) cara kerja/algoritma tingkat sistem hanya ditunjuk ke 3.2; (c) panjang sekitar 1,3 halaman terhadap batas 1 karena dua gambar. |
| R22 | - | 2.2.1, 2.2.2, L2 | 19 | MET | AHP dengan CR 0,003, Tabel 1 matriks keputusan, K-A dipilih; sekitar 1 halaman. Heading "Analisis" tanpa tulisan "(jika ada alternatif)" benar. |
| R23 | - | 2.3 | 20 | MET | K-A, tiga keputusan utama, Gambar 2 dirujuk (tidak diulang). Sekitar 0,3 halaman. |
| R24 | - | Bab 3 intro, Tabel 3, Tabel 4 | 21-29 | MET | Intro top-down, antarmuka I1-I6 (Tabel 3, L3 format bingkai), keputusan beserta alternatif (Tabel 4). |
| R25 | - | 3.1 (Tabel 2) | 21-22 | MET | Satu tabel gabungan M1-M5 dengan kolom Fungsi, Masukan, Luaran, SP; sekitar 1,5 halaman. Template mengizinkan bentuk tabel. |
| R26 | - | 3.2.1-3.2.4 | 24-29 | PARTLY | State diagram (Gambar 3), flowchart (Gambar 4), DFD (Gambar 5), pilihan komponen dan alternatif (Tabel 4). 3.2 sekitar 3,3 halaman terhadap batas 3; 3.2.4 memuat Tabel 4 dan dua paragraf anggaran. |
| R27 | - | Bab 4, Gambar 6 | 31 | MET | Gantt minggu 17-32 dengan pekerjaan A-O, jalur kritis, float, milestone B400 dan B500, penanggung jawab [B]/[Y]/[B+Y]. Sekitar 0,6 halaman. Cakupan hanya EL4091 (TA II); itu yang diminta ("sampai akhir TA II"). |
| R28 | - | Bab 5 L1-L7 | 32, 34 | MET | Lampiran: penelusuran, AHP, bingkai, anggaran galat, komponen dan biaya, mode kegagalan, WBS/S-curve. |
| R29 | - | - | 1-37 | PARTLY | Urutan slide mengikuti dokumen (penelusuran, B200 2.1, 2.2, 2.3, L4, B300 2, 3.1, 3.2, 4, L5, ringkasan, L6, referensi). Tidak ada slide untuk Bab 1 Pengantar; label slide 5 keliru; L1 (slide 4) tampil sebelum 2.1. Lihat isu S1-S4. |

## 4. Isu

### CRITICAL
Tidak ada. Semua unsur wajib struktur (sampul, persetujuan, ToC, riwayat revisi, bab dan subbab, tabel wajib, lampiran) hadir dan berurutan. Catatan jujur: pelanggaran batas halaman di bawah adalah pelanggaran aturan eksplisit template dan bisa saja dikembalikan penguji; tingkat keparahannya MAJOR karena kontennya lengkap dan hanya perlu diringkas, serta berdasarkan estimasi render, bukan hitung Word.

### MAJOR

**M1. B200 isi utama Bab 1-2 sekitar 7,2 halaman, batas 6 (R10).**
Sumber: template B200 Bab 2 pembuka: "Batas maksimum isi utama Bab 1 dan Bab 2: 6 halaman, tidak termasuk lembar sampul, daftar isi, referensi, dan lampiran."
Letak: hlm 4-12 (ringkasan dan tujuan 0,55; singkatan hlm 5 sekitar 0,4; Bab 2 hlm 6-12 sekitar 6,2).
Perbaikan: pindahkan penjelasan panjang ke lampiran, yang tidak dihitung. Pilihan konkret: (a) angka dukung di "Alasan" SP1 (kerugian 2,95%, lima kasus tidak layak, biaya pengisian per 0,1%, kerugian menahan x*(0), dan seterusnya) sudah ada di L4, cukup rujuk "Lampiran L4"; (b) paragraf definisi "Biaya operasi dan kerugian", "Back-off", "Komposisi refrigeran" di 2.1 diringkas menjadi tiga kalimat masing-masing dan rumus tetap di L2; (c) "Konstrain" dan "Kondisi uji" di 2.1 diringkas karena Tabel L2 sudah memuatnya; (d) Daftar Singkatan boleh dipadatkan (hapus baris yang tidak dipakai di B200, mis. MP/LP, SCHX, UA, ΔTsup jika hanya muncul di lampiran).

**M2. B200 §2.1 sekitar 3,5 halaman (batas 3) dan SP1 sekitar 0,9 halaman (batas 0,5 per subbab) (R11, R13).**
Sumber: template B200 2.1: "Batas maksimum bagian 2.1 (termasuk 2.1.1-2.1.4): 3 halaman"; tiap Spesifikasi #n: "Batas maksimum: 0,5 halaman".
Letak: B200 hlm 6-9; SP1 hlm 7 (dua paragraf "Alasan" panjang); SP2 hlm 7-8 dan SP8 hlm 9 sekitar 0,5.
Perbaikan: potong "Alasan" SP1 menjadi sekitar 8 baris. Contoh pengganti paragraf kedua "Alasan" SP1: "Biaya pengisian dan kerugian menahan komposisi ada pada Lampiran L4 [11]. Komposisi berubah lambat (konstanta waktu sekitar 7 hari), sehingga laju pengisian dijaga minimum (target d) dan komposisi ditahan pada x*(0) (target e). Sumber C2, C3, dan N₂ belum dikonfirmasi pada P&ID System 25 [ASUMSI]."

**M3. B300 isi utama Bab 1-4 sekitar 8,5 halaman (batas 8); §3.2 sekitar 3,3 (batas 3); §2.1 sekitar 1,3 (batas 1) (R20, R21, R26).**
Sumber: template B300 pembuka: "Batas maksimum isi utama B300 (Bab 1-4): 8 halaman", Batasan Subbab 2.1: 1 halaman, Subbab 3.2: 3 halaman.
Letak: B300 hlm 4-14. Gambar 1 dan 2 berukuran besar sehingga 2.1 mengalir ke hlm 7; hlm 12-13 (Tabel 4 dan dua paragraf anggaran) membuat 3.2 melewati 3 halaman.
Perbaikan: (a) perkecil Gambar 2 atau pindahkan ke 2.3 dan di 2.1 cukup Gambar 1 plus rujukan; (b) pindahkan paragraf "Anggaran waktu SP3" dan "Anggaran galat SP1b" dari 3.2.4 ke Lampiran L4 (L4 sudah berjudul "Anggaran galat dan margin") dengan satu kalimat rujukan di 3.2.4; (c) daftar singkatan dan referensi tidak dihitung/referensi sudah di luar batas, jadi 1.4 cukup diperpendek.

### MINOR

**m1. B200 §1.1 membuka dengan latar belakang masalah (R6).** Template: "Hindari mengulang latar belakang masalah dari B100." Kalimat 1-3 paragraf pertama adalah latar belakang. Ganti pembuka dengan: "Dokumen ini menetapkan delapan spesifikasi (SP1-SP8) bagi pengendali lapisan setpoint untuk kilang LNG Hammerfest, yaitu perangkat yang menghitung setpoint paling hemat bagi pengendali dasar, menjaga semua batas proses, dan dapat diambil alih operator." lalu lanjut ke daftar SP.

**m2. Tabel 2 B200 memakai nama SP yang disingkat dan berbeda dengan judul subbab (R14).** Samakan: "SP2 Pemenuhan batas proses", "SP5 Mode cadangan dan peralihan manual", "SP6 Perekaman dan keterulangan". Slide 14 sudah memakai versi penuh sebagian; samakan juga.

**m3. Tabel 1 dan Tabel 2 B200 terpotong antar halaman; hlm 12 nyaris kosong (R12, R14).** Beri pengaturan "keep with next/jangan pecah baris" dan tambahkan page break sebelum 2.2 atau ringkas supaya Tabel 2 utuh pada satu halaman; perbaikan M1/M2 akan menggeser ini, jadi periksa ulang setelahnya.

**m4. Spesifikasi menyebut cara implementasi (R11, sifat "abstrak").** SP3 ("bingkai data valid"), SP5 ("Mode cadangan, yang menahan setpoint valid terakhir"; "bingkai"), SP6 ("seed"), SP4 ("kartu petunjuk satu halaman"). Template: abstrak berarti "menyatakan apa yang harus dicapai tanpa menentukan teknologi implementasinya". Tidak perlu mengubah angka; cukup pindahkan istilah "bingkai/seed/kartu" ke kolom Metode Pengukuran dan Prosedur Pengujian, dan di target pakai "data masukan valid terakhir" dan "perilaku aman yang ditetapkan". Pertimbangkan risiko: ini ringan, jangan ubah angka.

**m5. B300 §2.1 belum menyatakan keterkaitan modul dengan fungsi dan spesifikasi B200, dan algoritma utama hanya dirujuk (R21).** Tambahkan satu kalimat di 2.1 sesudah paragraf Gambar 2: "Setiap modul M1-M5 memenuhi spesifikasi B200 tertentu; keterkaitan lengkap ada pada Tabel 2 (Subbab 3.1) dan Lampiran L1. Algoritma utama M3 adalah kombinasi pengukuran c = Hr·y per daerah batas aktif dengan pemilih override (Subbab 3.2.2)."

**m6. Slide 5 berlabel "B200 Sejarah · 1.1 Catatan Perbaikan Dokumen".** Catatan Sejarah Perbaikan adalah bagian tanpa nomor (hlm 3), bukan 1.1 (yang adalah Ringkasan Isi Dokumen). Ganti label menjadi "B200 Catatan Sejarah Perbaikan · 1.2" bila isi mengacu 1.2 dan L4, atau "B200 hlm 3 · 1.2 · L4".

**m7. Tidak ada slide untuk Bab 1 Pengantar (R29).** Bab 1 B200 dan B300 (ringkasan, tujuan, singkatan) tidak punya slide, dan slide 2 tidak mencantumkannya. Slide 6 membawa definisi, slide 5 membawa perubahan, jadi isi substansial tertutup. Cukup tambahkan satu baris di slide 2 "1 Pengantar: lihat slide 3-5" atau terima. Singkatan (1.4) tidak ada di slide; pastikan istilah SP, FF, SOC, HIL, M1-M5 didefinisikan pada slide pertama pemakaiannya.

**m8. Urutan slide menyimpang dari dokumen pada slide 4 (L1 sebelum 2.1) dan slide 33 (ringkasan sebelum L6).** Penyimpangan ini disengaja (agenda slide 2 menjelaskan "Penelusuran" lebih dulu), jadi tidak perlu diubah; sebut saja di catatan pembicara slide 4 bahwa "L1 ditampilkan lebih dulu agar rantai need-spesifikasi-rancangan terlihat sebelum rinci".

**m9. Cakupan sampul dan persetujuan.** Kolom "Jabatan" berisi NIM dan garis miring ("Mahasiswa /" + "13223010"); gunakan "Mahasiswa, 13223010". Kolom "Oleh" di Catatan Sejarah memakai "Tim TA"; template berisi inisial (contoh "RM"), gunakan "BS, GYR". Tanda tangan mahasiswa belum tampak; tanda tangan hanya diperlukan pada salinan cetak/diserahkan.

**m10. Referensi.** B200 [9], [10] tanpa tahun (IEEE); B300 [5] (buku, Bab 5-7 dan 10) umum. Template menuntut referensi "hanya yang digunakan sebagai dasar", jadi pertahankan; tambahkan tahun pada [9], [10] (tahun revisi lembar data) bila diketahui, jangan dikarang.

**m11. ToC tidak memuat L1-L5 (B200) dan L1-L7 (B300).** Template tidak menuntut, tetapi penguji dan slide merujuk "B300 L6", "B200 L4". Opsional: jadikan tiap L sebagai Heading 2 bergaya lampiran agar muncul di ToC (hanya bila tidak menambah halaman isi utama).

## 5. Jangan diubah

- Sampul B200/B300: semua bidang template terisi, jumlah halaman cocok dengan PDF, nama file, nomor revisi, tanggal terbit, footer.
- Urutan bab dan subbab B200 dan B300 identik dengan template (1.1-1.4, 2.1-2.3, 3.1-3.2, 4, 5; "Analisis" 2.2 ada karena ada tiga alternatif). Tidak ada subbab yang hilang, dipindah, atau digabung.
- B200: Tabel 1 dan Tabel 2 sesuai bentuk template (kolom diperluas dengan Need dan Spesifikasi masih sah); delapan tabel verifikasi dengan baris Hal / Rincian / Metode Pengukuran / Prosedur Pengujian / Kriteria Lulus; setiap SP berformat Asal / Target / Alasan; Lampiran berisi hanya pendukung (matriks penelusuran, kondisi uji, dasar angka waktu, bukti realisme, alat ukur).
- B300: 3.2 memakai tiga model (state diagram, flowchart, DFD) dan Tabel 4 memuat keputusan, alternatif, dasar (persis yang diminta template); 3.1 memakai satu tabel Masukan/Luaran/Fungsi; Gantt memuat pekerjaan, durasi, milestone, dan penanggung jawab; 2.2 hanya ada karena ada alternatif.
- Seluruh referensi B200 dan B300 dikutip di teks (diperiksa otomatis).
- Slide: tiap slide memuat label subbab dokumen di kiri atas (memudahkan penguji menelusuri), dan urutan slide mengikuti dokumen. Pertahankan label itu.

## 6. Pertanyaan yang mungkin diajukan penguji (dari sisi struktur/template)

1. "Mengapa B200 Bab 1-2 lebih dari enam halaman?" Slide tidak menjawab; dokumen melanggar batas (isu M1/M2). Siapkan jawaban: angka pendukung dipindah ke L4 dan sisanya akan diringkas; sebaiknya diperbaiki sebelum mengumpulkan.
2. "Di mana modul-modul B300 dipetakan ke SP B200?" Dijawab slide 4 (Matriks Penelusuran) dan slide 21-22 (kolom SP pada Tabel 2); B300 §2.1 sendiri tidak (isu m5).
3. "Apakah semua SP punya tabel verifikasi dengan kriteria lulus?" Ya, slide 15-16 dan B200 Tabel 3-10.
4. "Mengapa Anda memakai AHP, padahal template bilang analisis formal tidak diperlukan bila hanya satu konsep?" Ada tiga alternatif (K-A/B/C), jadi 2.2 sah; slide 19 menampilkan matriks, bobot, dan uji kepekaan (bobot C5 ≥ 0,61).
5. "Mana jadwal sampai akhir TA II, siapa penanggung jawabnya?" Slide 31 (Gantt minggu 17-32 dengan [B]/[Y]), B300 Bab 4 dan L7.
6. "Mengapa spesifikasi menyebut bingkai/seed/kartu petunjuk, bukankah spesifikasi harus abstrak?" Slide 11-12 menampilkan istilah itu pada target; jawab bahwa angka (100 ms, 300 ms, 4 dari 5 peserta) tidak bergantung implementasi dan istilah teknis hanya menjelaskan titik ukur (isu m4).
7. "Singkatan SP/FF/SOC/HIL/M1-M5 artinya apa?" Daftar singkatan (§1.4) tidak ada di slide; jawaban hanya dari dokumen (isu m7).
