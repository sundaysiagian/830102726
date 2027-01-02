# Peta nomor slide

Kolom kiri adalah nomor di deck 118 slide (30 Desember 2026), kolom tengah nomor di deck 120 slide, dan kolom kanan nomor di deck 122 slide. Dua yang terakhir bertanggal 1 Januari 2027, dan yang dipakai adalah 122 slide.

| Isi | 118 slide | 120 slide | 122 slide |
|---|---|---|---|
| Sampul sampai keterkaitan B100 ke B200 | 1–8 | 1–8, urutan sama | 1–8, urutan sama |
| Kebutuhan, tujuan, karakteristik | 11 | 9 | 9 |
| Gambaran produk dan cara pakai | 9 | 10 | 10 |
| Spesifikasi waktu dan keabsahan hasil uji | 12 | 11 | 11 |
| Spesifikasi keselamatan dan kinerja | 12 | 12 | 12 |
| Metode verifikasi | 13 | 13 | 13 |
| Level 0 | 14 | 14 | 14 |
| Alternatif dan konsep terpilih | 15 | 15 | 15 |
| Level 1 dan antarmuka | 16 | 16 | 16 |
| Fungsi, masukan, dan luaran modul | 17 (strip bawah) | 17 | 17 |
| Algoritma kendali, 17 pengukuran | 10 | 18 | 18 |
| Mode kerja | 17 | 19 | 19 |
| Pemilihan board dan konverter | 18 | 20 | 20 |
| Verifikasi desain: error, latensi, daya, suhu | 19 | 21 | 21 |
| Daftar komponen dan biaya | 20 | 22 | 22 |
| Matriks ketertelusuran | 22 | 23 | 23 |
| PoC: simulasi alat uji dan empat fitur utama | – | – | 24, 25 |
| Uji awal perangkat keras, kriteria lulus (semula rencana PoC) | 21 | 24 | 47 (Lampiran C14) |
| Gantt chart dan kurva S | 23 | 25 | 26 |
| Risiko dan batas produk | 24 | 26 | 27 |
| Mengapa SOC perlu diuji? (dulu Perkiraan dampak) | 25 | 27 | 28 |
| Kesimpulan | 26 | 28 | 29 |
| Demo, penutup, daftar lampiran | 27, 28, 29 | 29, 30, 31 | 30, 31, 32 |
| Lampiran C1–C14 | 30–43 | 32–45 | 33–46 (nomor 120 slide + 1) |
| Lampiran C15 sampai AQ | 44–118 | 46–120 | 48–122 (nomor 120 slide + 2) |

## Tempat tiap isi

| Isi | Tempat di deck 122 slide | Alasan |
|---|---|---|
| Waktu pasang ≤ 15 menit, muat konfigurasi ≤ 5 menit, masuk mode aman ≤ 300 ms | 12 | Angka target tempatnya di tabel spesifikasi |
| Ukuran file konfigurasi ≤ 4 kB | Lampiran C10 (42) dan E (55) | Rincian frame data, bukan spesifikasi S01–S45 |
| Isi file konfigurasi: H, cs, daerah, batas, PI, rasio | 16 | Rincian antarmuka level 1 |
| Nama board, rantai sinyal, panel gangguan | 15–17 | Bentuk alat baru dipilih lewat alternatif |
| 17 pengukuran, matriks H, pembagian 12 perintah | 18 | Algoritma board pengendali, bagian cara kerja B300 |
| Tombol, layar, LED, ponsel | 16 | Cara mewujudkan antarmuka, bukan isi level 0 |
| Kode modul M1–M6 pada diagram V | 17 | Modul baru ada setelah arsitektur |
| CasADi dan IPOPT | Lampiran A (50) dan L (66) | Alat bantu hitung, bukan spesifikasi produk |
| Anggaran rinci Rp1.247.500 | 22 | Hasil daftar komponen; batas Rp1,5 juta ada di 6 dan 14 |
| Arti kolom TA dan Ideal | 12 | Menjelaskan target spesifikasi |
| IP20, PCB dari pabrik, modul di soket | Lampiran C11, C12, H (43, 44, 62) | Pilihan desain, bukan konstrain |

## Slide 1–7

Dibanding deck 118 slide, hanya slide 6 yang berbeda, pada kolom "Akibat bagi desain". Urutan, judul, dan naskah slide 1–7 sama.

| Baris | 118 slide | 120 slide |
|---|---|---|
| Keselamatan (HSE) | Adaptor bersertifikat di luar alat, modul dipakai ulang | Tegangan rendah, bagian panas terlindung, komponen dipakai ulang |
| Manufaktur | Modul di soket, PCB dari pabrik | Dapat dirakit dan diperbaiki dengan alat lab |
| Regulasi | IEC 61140 dan IP20 menurut IEC 60529 | IEC 61140 dan IEC 60529 |
| Komputasi model | Model dinamik di alat, model proses dihitung offline | Perhitungan berat diselesaikan sebelum operasi |
