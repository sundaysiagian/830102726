# Peta nomor slide

Kolom kiri adalah nomor di deck 118 slide (30 Desember 2026), kolom kanan nomor di deck 120 slide (1 Januari 2027).

| Isi | 118 slide | 120 slide |
|---|---|---|
| Sampul sampai keterkaitan B100 ke B200 | 1–8 | 1–8, urutan sama |
| Kebutuhan, tujuan, karakteristik | 11 | 9 |
| Gambaran produk dan cara pakai | 9 | 10 |
| Spesifikasi waktu dan keabsahan hasil uji | 12 | 11 |
| Spesifikasi keselamatan dan kinerja | 12 | 12 |
| Metode verifikasi | 13 | 13 |
| Level 0 | 14 | 14 |
| Alternatif dan konsep terpilih | 15 | 15 |
| Level 1 dan antarmuka | 16 | 16 |
| Fungsi, masukan, dan luaran modul | 17 (strip bawah) | 17 |
| Algoritma kendali, 17 pengukuran | 10 | 18 |
| Mode kerja | 17 | 19 |
| Pemilihan board dan konverter | 18 | 20 |
| Verifikasi desain: error, latensi, daya, suhu | 19 | 21 |
| Daftar komponen dan biaya | 20 | 22 |
| Matriks ketertelusuran | 22 | 23 |
| Rencana PoC | 21 | 24 |
| Gantt chart dan kurva S | 23 | 25 |
| Risiko dan batas produk | 24 | 26 |
| Perkiraan dampak | 25 | 27 |
| Kesimpulan | 26 | 28 |
| Demo, penutup, daftar lampiran | 27, 28, 29 | 29, 30, 31 |
| Semua lampiran | 30–118 | nomor lama + 2 (32–120) |

## Tempat tiap isi

| Isi | Tempat di deck 120 slide | Alasan |
|---|---|---|
| Waktu pasang ≤ 15 menit, muat konfigurasi ≤ 5 menit, masuk mode aman ≤ 300 ms | 12 | Angka target tempatnya di tabel spesifikasi |
| Ukuran file konfigurasi ≤ 4 kB | Lampiran C10 (41) dan E (53) | Rincian frame data, bukan spesifikasi S01–S45 |
| Isi file konfigurasi: H, cs, daerah, batas, PI, rasio | 16 | Rincian antarmuka level 1 |
| Nama board, rantai sinyal, panel gangguan | 15–17 | Bentuk alat baru dipilih lewat alternatif |
| 17 pengukuran, matriks H, pembagian 12 perintah | 18 | Algoritma board pengendali, bagian cara kerja B300 |
| Tombol, layar, LED, ponsel | 16 | Cara mewujudkan antarmuka, bukan isi level 0 |
| Kode modul M1–M6 pada diagram V | 17 | Modul baru ada setelah arsitektur |
| CasADi dan IPOPT | Lampiran A (48) dan L (64) | Alat bantu hitung, bukan spesifikasi produk |
| Anggaran rinci Rp1.247.500 | 22 | Hasil daftar komponen; batas Rp1,5 juta ada di 6 dan 14 |
| Arti kolom TA dan Ideal | 12 | Menjelaskan target spesifikasi |
| IP20, PCB dari pabrik, modul di soket | Lampiran C11, C12, H (42, 43, 60) | Pilihan desain, bukan konstrain |

## Slide 1–7

Hanya slide 6 yang berbeda, pada kolom "Akibat bagi desain". Urutan, judul, dan naskah slide 1–7 sama.

| Baris | 118 slide | 120 slide |
|---|---|---|
| Keselamatan (HSE) | Adaptor bersertifikat di luar alat, modul dipakai ulang | Tegangan rendah, bagian panas terlindung, komponen dipakai ulang |
| Manufaktur | Modul di soket, PCB dari pabrik | Dapat dirakit dan diperbaiki dengan alat lab |
| Regulasi | IEC 61140 dan IP20 menurut IEC 60529 | IEC 61140 dan IEC 60529 |
| Komputasi model | Model dinamik di alat, model proses dihitung offline | Perhitungan berat diselesaikan sebelum operasi |
