# Kepatuhan deck terhadap aturan PPA

Nomor slide mengikuti deck 118 slide. Sumber aturan: slide PPA05 (B200), PPA06 dan PPA07 (B300), Pedoman TA Capstone, template B200 dan B300, Ford dan Coulston (bab 3 dan 5), serta panduan materi seminar.

## B200

| Aturan | Sumber | Slide | Terpenuhi |
|---|---|---|---|
| Urutan: kebutuhan → karakteristik → spesifikasi → verifikasi | PPA05 s11–12; template B200 | 9 → 11–12 → 13 | ya |
| Spesifikasi abstrak: apa yang dicapai, tanpa komponen | PPA05 s8–9; Pedoman 3.3.5 | 8–13 tanpa nama board atau modul | ya |
| Spesifikasi terukur, dapat diuji, dan tidak ambigu | PPA05 s8–9 | 11, 12: satu besaran dan satu batas per baris | ya |
| Tiap spesifikasi punya asal kebutuhan dan alasan | PPA05 s17–18; Ford dan Coulston bab 3 | 11, 12 kolom Asal dan Alasan; semuanya di 55–57 | ya |
| Tiap spesifikasi punya metode, prosedur, kondisi, dan jumlah percobaan | PPA05 s19–22 | 13; per spesifikasi di 58–60 | ya |
| Ke-45 spesifikasi lengkap | template B200 Tabel 2 | 34–39 (slide utama memuat 19 wajib dan 5 contoh) | ya, lewat lampiran |

## B300

| Aturan | Sumber | Slide | Terpenuhi |
|---|---|---|---|
| Urutan: spesifikasi → level 0 → minimal 3 alternatif → level 1 → perilaku | PPA07 s23; PPA06 s28 | 14 → 15 → 16–17 → 18–19 | ya |
| Level 0: satu kotak, semua masukan dan luaran dengan jenis atau rentang, batas kinerja | PPA06 s25 | 14 | ya |
| Minimal 3 alternatif arsitektur, pemilihan dengan matriks | PPA06 s28; Pedoman 3.3.6 | 15 (lima alternatif) | ya |
| Level 1: masukan dan luaran sama dengan level 0, fungsi tiap modul, cara kerja dalam kalimat | PPA06 s26; Ford dan Coulston bab 5 | 16, 17 | ya |
| Semua antarmuka: nama, jenis, arah, rentang, waktu | PPA06 s26 | 17; rincian di 43 dan 66 | ya |
| Pembagian hardware dan software beserta alasannya | PPA06 s27 | 17 | ya |
| Coupling dan cohesion | PPA06 s27 | 17, dijelaskan di tanya jawab panduan | ya, lisan |
| Model perilaku: diagram alir, algoritma, state | PPA07 s23 | 18, 19; 40–42 | ya |
| Komponen dipilih setelah perilaku | Pedoman 3.3.6 | 20 | ya |
| Keputusan desain diverifikasi, minimal dengan simulasi atau hitungan | Pedoman 3.3.6 | 21; simulasi di 90 | ya, belum dengan pengukuran |
| PPA menghasilkan prototipe awal atau setidaknya simulasi total | Pedoman subbab 2 | 24, 25, 30 | ya, simulasi total |
| WBS, Gantt dengan jalur kritis, dan kurva S | Pedoman 3.3.6 | 26; WBS di 49–50, jaringan pekerjaan di 116 | ya |
| Monev B400 minggu 7, Monev B500 minggu 14, B-series minggu 16 | Pedoman 7.3 | 26 | ya; Monev B400 diperkirakan di sekitar UTS, dokumennya siap di W6 |
| Ketertelusuran spesifikasi ke desain | template B300 | 23 | ya |

## Panduan materi seminar

Ada di [panduan-seminar-dan-cakupan.md](panduan-seminar-dan-cakupan.md). Ketujuh bagian dan semua butirnya punya slide.

## Yang tidak dapat dipenuhi hanya dari slide

- Bukti awal kelayakan di perangkat keras belum ada. Panduan seminar menulis "jika sudah tersedia". PoC dan demo berupa simulasi, sehingga yang ditunjukkan adalah logika kendali, bukan error sinyal.
- Angka error, latensi, daya, dan suhu masih hasil hitungan.
- Lampiran E mengutip alasan spesifikasi dari B200 yang ditandatangani. Beberapa di antaranya menyebut hitungan desain atau tipe konverter.
- B100 yang ditandatangani menyebut Jetson dan ESP32 di halaman 19. Deck baru menyebut keduanya di slide 20.
