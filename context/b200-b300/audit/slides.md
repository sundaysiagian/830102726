# Slides deck "B200–B300 TA2627.01.038: Spesifikasi dan Desain Sistem" (37 slides, as presented on 17 Dec 2026)

Text of each slide in reading order. Images are named by file; the figure PNGs are in /home/claude/830102726/context/b200-b300/build/fig/. "Catatan pembicara" is the speaker note, not shown on the slide.


---
## Slide 1 (cover)
[GAMBAR: Kapal pengangkut LNG bersandar di terminal Hammerfest LNG, Melkøya]
[GAMBAR: Logo Institut Teknologi Bandung]
[GAMBAR: Logo STEI ITB]
TA2627.01.038
LNG Control
Variabel kendali untuk operasi optimal pada kilang LNG berjenjang dengan fluida campuran
B200 Spesifikasi (revisi 002) dan B300 Desain Sistem (revisi 001)
Bennaya Jonathan Raja Partogi Siagian (13223099)Gregorius Yoga Robianto (13223010)
Pembimbing: Nur Ahmadi, Ph.D., Anggera Bayuwindra, Ph.D., Risvan Dirza, Ph.D.
Kamis, 17 Desember 2026 · Capstone Engineering Design, EL4090

_Catatan pembicara:_ Perkenalan singkat. Presentasi ini mengikuti susunan dokumen B200 revisi 002 dan B300 revisi 001. Setiap slide mencantumkan nomor subbab dokumennya di kiri atas, sehingga setiap klaim dapat dicek langsung di dokumen.

---
## Slide 2 (isi)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
Struktur Presentasi
Daftar Isi
Penelusuran
Rantai Monev: submasalah, objective, need
Dari need ke spesifikasi, rancangan, dan uji
Yang berubah sejak Monev
Penutup
Kesimpulan dan arahan yang kami minta
Lampiran: mode kegagalan (B300 L6) dan referensi
B200 Spesifikasi, revisi 002
2.1   Spesifikasi Produk: definisi, kondisi uji, SP1–SP8
2.2   Tabel Spesifikasi Produk
2.3   Verifikasi: alat ukur, prosedur, kriteria lulus
L4   Bukti realisme dari model saat ini
B300 Desain Sistem, revisi 001
2   Konsep Sistem: tiga arsitektur, AHP, sistem terpilih
3.1   Dekomposisi fungsi dan antarmuka
3.2   Tingkah laku: mode, siklus kendali, aliran data
3.2.4   Keputusan desain, anggaran waktu dan galat
4   Jadwal Pengerjaan; L5 biaya
Label merah-biru di kiri atas setiap slide adalah nomor subbab atau lampiran di dokumen B200 atau B300, sehingga setiap angka dan klaim dapat dicek langsung di dokumen.
Sumber: [3], [4]

_Catatan pembicara:_ Urutan presentasi mengikuti dokumen: penelusuran dari Monev, lalu B200 (spesifikasi dan verifikasi), lalu B300 (konsep, desain, jadwal). Bila ditanya letak sebuah angka, lihat label kiri atas slide.

---
## Slide 3 (jejak-monev)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B100 2.1.4–2.1.5   Kebutuhan dan Tujuan Proyek (Monev hlm. 17)
Rantai Monev: submasalah, objective, dan need
PERMASALAHAN UTAMA
Operasi pendingin MFC menjauh dari optimum saat kondisi berubah, sementara komposisi refrigeran dianggap tetap dan belum dapat diatur tanpa melanggar batas proses.
Submasalah
P1
Economic loss bertambah saat kondisi berubah.
P2
Kelayakan penyesuaian pada MFC belum diketahui.
P3
Data dan tenggat perintah belum ditetapkan.
P4
Cara penggunaan belum dirancang.
P5
Manfaat belum terbukti pada prototipe.
Objective
O1
Economic loss tetap kecil ketika disturbance berubah.
O2
Setiap penyesuaian ekonomi memenuhi seluruh batas proses.
O3
Perintah tersedia tepat waktu dengan sumber daya yang ada.
O4
Pengguna memahami status dan dapat beralih mode.
O5
Kinerja dan batasnya dapat diperiksa melalui uji berulang.
Need
N1
Biaya operasi dekat nilai terbaik pada kondisi yang sama.
N2
Batas daya, suhu, tekanan, dan fasa selalu terpenuhi.
N3
Perintah terkirim sebelum tenggat dari data yang valid.
N4
Status mudah dibaca dan kendali dapat diambil alih.
N5
Konfigurasi dan hasil uji terekam dan dapat diulang.
Teks P, O, dan N disalin tanpa perubahan dari B100 Rev. 2 dan slide Monev. O1 menjawab P1, N1 diturunkan dari O1, dan seterusnya.
Sumber: [1], [2]

_Catatan pembicara:_ Slide ini sama dengan slide Monev halaman 17, tanpa perubahan kata. Seluruh spesifikasi B200 diturunkan dari lima need ini; slide berikutnya menunjukkan ke mana masing-masing need dibawa.

---
## Slide 4 (jejak-b200b300)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B200 L1 · B300 L1   Matriks Penelusuran
Dari need ke spesifikasi, rancangan, dan uji
Setiap need memiliki paling sedikit satu spesifikasi, setiap spesifikasi dipenuhi paling sedikit satu modul, dan setiap modul memenuhi paling sedikit satu spesifikasi. Setiap spesifikasi ditulis agar dapat ditelusuri, tidak ambigu, terukur, abstrak, dan realistis [6]–[8].
| B100 (need → fungsi) | Spesifikasi B200 | Rancangan B300 | Uji B500
| N1 → F1 Penyesuaian operasi | SP1 Kinerja ekonomi (a)–(e) | M1 optimasi offline: daerah, H_r, back-off, komposisi · M3.2–M3.3 c = H_r·y dan PI · M3.7 lapisan komposisi | T-SP1 pada D × E1, E2; komposisi 7 hari
| N2 → F2 Pembatasan operasi (syarat gugur) | SP2 Batas proses; SP8a | M3.3 pemilih override · M3.4 pembatas mutlak dan laju · back-off | T-SP2, T-SP8a
| N3 → F3 Pembaruan perintah (syarat gugur) | SP3 Tenggat perintah; SP8b | M3.1 tautan DMA · siklus kendali 1 s · anggaran waktu 2,2 ms | T-SP3 (1 jam), uji 8 jam
| N4 → F4 Status dan mode | SP4 Status dan kemudahan; SP5 Cadangan | M3.5 mesin keadaan dan pengawas 10 ms · M4 papan operator | T-SP4, T-SP5
| N5 → F5 Perekaman hasil | SP6 Rekaman; SP7 Konsistensi model | M3.6 dan M2.4 perekam · hash CRC-32 · audit model di M1 | T-SP6, T-SP7
| Tabel 8 B100; Monev: galat sensor ±5% | SP8 Ketahanan dan uji batas | M2.3 injeksi galat dan cacat data · M3.1 penolakan masukan | T-SP8
Sumber: [1], [3], [4], [6]–[8]

_Catatan pembicara:_ Baca dari kiri ke kanan. Contoh: N1 (biaya dekat nilai terbaik) menjadi fungsi F1, dispesifikasikan sebagai SP1, dipenuhi modul M1, M3.2, M3.3, dan M3.7, dan diuji pada T-SP1. N2 dan N3 adalah syarat gugur sejak Monev (kategori Kano: must have), sehingga SP2 dan SP3 tidak boleh gagal satu kali pun.

---
## Slide 5 (sejak-monev)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B200 Sejarah · 1.1   Catatan Perbaikan Dokumen
Yang berubah sejak Monev, dan dasarnya
| Butir | Saat Monev (B100 Rev. 2) | Sekarang (B200 dan B300) | Dasar
| Mencari optimum | Model tunak dioptimasi pada skenario uji | Optimum dicari dengan IPOPT pada model terpadu; skenario menjadi himpunan uji D dan T27 | B200 1.2; [11]
| Ukuran kinerja | Economic loss pada model awal | Biaya operasi J dalam USD/jam (bahan bakar dan CO₂); kerugian = J − J_opt | B200 2.1, L2
| Model kilang | Model awal, persamaan keadaan SRK | Skala Hammerfest, Peng–Robinson, dibangun alat demi alat dengan 12 langkah | B200 L4
| Komposisi refrigeran | Dianggap tetap: bagian dari masalah utama | Variabel operasi lambat: FF-1/2/3 pada pengisian minimum, komposisi ditahan di x*(0) bila sumber komponen tersedia | B200 SP1(d)–(e); [28]
| Manfaat komposisi | 2,22% pada model akademik (Tabel A5 B100) | 0,90% (163,25 USD/jam) pada skala Hammerfest, dengan luas penukar kalor tetap dan batas motor LR aktif | B200 L4; [28]
| Rating motor | 65/32/65 MWe | 65/32/65 MW daya poros; satu sumber menulis MWe, sedang dikonfirmasi | B200 SP2; [19]–[21]
| Ketahanan | Tabel 8 B100; masukan Monev | SP8 baru: ketidakpastian model, uji batas, dan bias ±5% pada satu sensor | B200 SP8
Sumber: [1]–[4], [11], [19]–[21], [28]

_Catatan pembicara:_ Angka 2,22% di Monev berasal dari model akademik 1 kmol/s. Pada model skala Hammerfest, luas penukar kalor dibatasi, batas motor LR dan batas kondensasi PR aktif, sehingga manfaat komposisi menjadi 0,90%. Arah pemodelan per alat (12 langkah) dan Peng–Robinson berasal dari arahan pembimbing industri.

---
## Slide 6 (definisi)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B200 2.1   Spesifikasi Produk: definisi bersama
Biaya operasi, kerugian, dan back-off
Biaya operasi J
Bahan bakar turbin gas yang membangkitkan listrik kompresor, ditambah biaya emisi CO₂-nya, dalam USD/jam, pada produksi LNG tetap. Satu MW daya poros berharga 130,59 USD/jam.
Biaya optimum J_opt
Biaya terendah yang dapat dicapai model pada kondisi yang sama, dicari dengan IPOPT dan diperiksa dari 30 titik awal; ketiga puluhnya kembali ke nilai yang sama.
Kerugian
J − J_opt (economic loss di Monev). Karena produksi tetap, persentasenya terhadap J_opt sama dengan kenaikan energi per ton LNG pada SP1 B100.
Back-off
Setpoint sebuah batas aktif ditempatkan di dalam batas sejauh galat ukur besaran itu. J_BO adalah optimum setelah semua batas aktif digeser sejauh back-off-nya.
Dua bagian kerugian
L_SOC = J − J_BO: biaya karena pengendali menjaga beberapa besaran pada setpoint tetap. L_BO = J_BO − J_opt: harga jarak aman terhadap batas.
Komposisi
J*(x) adalah biaya optimum bila komposisi refrigeran ditetapkan x; x*(d) adalah komposisi termurah pada gangguan d.
18.219,95
USD/jam, biaya optimum nominal J_opt
139,52 MW
daya poros kompresor pada optimum
11.663,05
USD/jam, bahan bakar turbin gas
6.556,90
USD/jam, emisi CO₂ (68,8 t/jam)
Sumber: [3], [26], [27], [31]

_Catatan pembicara:_ Economic loss pada Monev sekarang punya satuan: USD per jam. Karena produksi LNG tetap, J sebanding dengan daya poros, jadi persen kerugian sama dengan persen kenaikan energi per ton LNG yang ditulis SP1 B100. Rumus lengkap ada di B200 Lampiran L2: harga gas 9 USD/MMBtu, faktor emisi EPA, harga CO₂ 86,69 EUR/t, efisiensi motor 0,97 (asumsi) dan turbin gas 0,42.

---
## Slide 7 (kondisi-uji)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B200 2.1 · L2   Kondisi uji dan himpunan gangguan
Gangguan D, galat ukur E1 dan E2, kondisi T27
| Butir | Isi | Dasar
| D (33 kasus) | Umpan ±3% (±309,8 mol/s), air laut ±3 K di sekitar 6 °C, suhu umpan ±2 K, N₂ ±0,002; 8 kasus tunggal, 16 sudut, 8 langkah kecil (2% rentang), dan nominal | Rentang operasi [18]; pembanding [10]
| E1 | Aliran 1%, suhu 1 K, tekanan isap 0,2 bar, tekanan buang 1 bar, daya motor 1% | Pembanding SOC LNG [10]
| E2 | Superheat 0,5 K (dua elemen 0,35 K), T_LNG 0,4 K, suhu lain 0,25–0,35 K, tekanan isap 0,004 bar, tekanan buang 0,024 bar, aliran 0,8%, daya 0,5% | Lembar data [24], [25]; T_LNG dari anggaran galat B300
| T27 | Air laut 3/6/9 °C × permintaan umpan 90/100/110% × daya penggerak 90/95/100% dari 65/32/65 MW | Tabel A4 B100 [1]; [18], [20]
| Kategori uji | Tipikal: D; batas: perbatasan daerah aktif dan T27; ekstrem: SP8b; tidak sah: SP8c | Ford dan Coulston, Bab 7 [7]
Dari 33 kasus D, 23 memiliki optimum acuan yang sah dan dipakai menilai SP1 dan SP2. Sepuluh kasus (semua kasus air laut 3 °C dan kasus umpan −3% tunggal) belum, karena pola fasa di penukar kalor berubah dan belum dimuat model. Kasus ini dilaporkan terpisah (B200 L4).
Konstrain B100 tetap: dua orang, 32 minggu, kas ≤ Rp1,5 juta, tanpa data kilang. SP1, SP2, SP7, SP8a diuji pada model; SP3–SP6, SP8b, SP8c pada HIL.
Sumber: [1], [3], [7], [10], [18], [20], [24], [25]

_Catatan pembicara:_ E1 adalah galat yang dipakai studi pembanding SOC LNG; E2 adalah galat instrumen dari lembar data Rosemount, dengan suhu LNG 0,4 K dari anggaran galat B300. Bila ditanya kenapa hanya 23 kasus: sepuluh kasus memerlukan pola fasa lain di penukar kalor (misalnya aliran yang mulai mengembun di interval lain). Model belum memuat pola itu, jadi kasus itu tidak dipakai untuk menilai SP1 dan dilaporkan sebagai batas model.

---
## Slide 8 (sp1)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B200 2.1.1   SP1 Kinerja ekonomi, target (a)–(c)
SP1: kilang tetap dekat operasi termurahnya
Asal: P1 → O1 → N1 → F1; SP1 B100: kerugian ≤ 2% pada kondisi setara.
Target pada setiap kasus D, keadaan tunak
(a)
L_SOC ≤ 0,1% J_opt pada galat E1.
(b)
L_BO ≤ 2% J_opt pada galat E2.
(c)
Dengan tanda galat E2 acak, rata-rata kerugian J − J_opt atas D ≤ 2% J_opt.
Alasan
0,1% adalah seperdua puluh anggaran 2% B100, sehingga struktur kendali hampir tidak memakai anggaran itu.
(b) dan (c) mempertahankan anggaran 2% B100 sekaligus menetapkan akurasi instrumen. Tanda galat sebenarnya tidak diketahui, sehingga kerugian nyata berada di antara nol dan sekitar 2 × L_BO; maksimumnya dilaporkan.
Model saat ini (23 kasus)
4,76 USD/jam
L_SOC maksimum pada E1 = 0,026% (target (a) ≤ 0,1%)
0,81%
L_BO maksimum pada E2 = 147,9 USD/jam (target (b) ≤ 2%)
0,72% · 1,54%
rata-rata dan maksimum dengan tanda acak (target (c) ≤ 2%)
2,95%
biaya back-off pada E1; 5 kasus umpan +3% tidak layak, jadi E1 tidak cukup
Sumber: [1], [3], [10], [24], [25]

_Catatan pembicara:_ SP1 dipecah dua karena ada dua sumber kerugian: struktur kendali (menjaga besaran tetap, bukan optimasi ulang) dan jarak aman terhadap batas akibat galat ukur. Angka kanan berasal dari simulasi tunak model v10 pada 23 kasus D yang sah (B200 Lampiran L4). Pada galat E1, lima kasus umpan +3% tidak punya titik operasi layak setelah batas digeser, jadi instrumen setingkat E1 tidak cukup.

---
## Slide 9 (sp1-komposisi)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B200 2.1.1   SP1 Kinerja ekonomi, target (d)–(e): lapisan komposisi
SP1: komposisi refrigeran sebagai variabel operasi
Asal: permasalahan utama Monev (komposisi dianggap tetap) → P1 → O1 → N1 → F1.
(d)
FF-1, FF-2, dan FF-3 bekerja pada laju pengisian minimum yang menjaga inventori setiap siklus.
(e)
Bila sumber C2, C3, dan N₂ dapat dipakai untuk pengisian [ASUMSI]: biaya optimum pada komposisi yang dipertahankan ≤ 0,2% J_opt di atas J*(x*(d)).
Alasan
Ketiga sumber pada P&ID kaya metana, sehingga setiap pengisian menaikkan J; tandanya positif di 22 titik gangguan yang konvergen (5 tidak konvergen).
Komposisi berubah lambat (τ ≈ 6,9 hari), sehingga tidak dapat mengikuti gangguan yang berubah dalam hitungan jam. Batas 0,2% adalah sepersepuluh anggaran B100.
C2 dan C3 diproduksi di lokasi (System 26) tetapi tidak tergambar pada P&ID System 25; pemakaiannya untuk pengisian refrigeran masih dikonfirmasi.
| Pengisian per 0,1% inventori | Kenaikan J
| FF-3 (System 27 → PR) | +10,34 USD/jam
| FF-1 (gas umpan → LR) | +0,83 USD/jam
| FF-2 (gas umpan → SR) | +1,15 USD/jam
| Komposisi yang ditahan | Kerugian terhadap x*(d)
| x*(0), optimum nominal | 2,0–25,2 USD/jam (≤ 0,14%)
| Komposisi desain | 122,2–190,0 USD/jam
−163,25 USD/jam
optimum komposisi gabungan (−0,90%): PR −30,4; LR −8,4; SR −114,3
Sumber: [1], [3], [28]

_Catatan pembicara:_ Ini permintaan utama pembimbing industri: komposisi refrigeran tidak lagi dianggap tetap. Hasilnya dua lapis. Ratio control FF-1/2/3 tetap pada pengisian minimum, karena ketiga sumbernya kaya metana dan selalu menaikkan biaya. Arah yang lebih murah adalah refrigeran yang lebih berat, yang hanya bisa dicapai dengan make-up komponen C2/C3 (System 26) dan N2 (unit pemisah udara) serta katup vent/drain. Karena komposisi berubah dalam hitungan hari, kami tahan di optimum nominal; kerugiannya terhadap optimum per gangguan paling banyak 25,2 USD/jam.

---
## Slide 10 (sp2)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B200 2.1.2   SP2 Pemenuhan batas proses (syarat gugur)
SP2: tidak satu pun batas proses terlampaui
Asal: P2 → O2 → N2 → F2. Target: nol pelanggaran pada nilai sebenarnya, tunak maupun transien, pada D × E2 dengan tanda galat acak dan pada T27.
| Batas yang dijaga | Nilai | Sumber
| Superheat isap keempat kompresor | ≥ 10 K | [9]
| Suhu LNG keluar SCHX | ≤ −155 °C | [9]
| Daya poros motor PR / LR / SR | ≤ 65 / 32 / 65 MW | [20], [21]
| Tekanan isap / tekanan buang | ≥ 2 bar / ≤ 60 bar | [9]
| Refrigeran PR keluar kondensor | cair penuh | B200 SP2
| Selisih suhu minimum penukar kalor | ≥ 2 K | [23]
Alasan. Batas ini sama dengan kendala optimasi. Optimum berada tepat di batas, sehingga safety margin M pada B100 sama dengan galat ukur besaran itu (back-off). Nilai sebenarnya dibaca dari model agar galat sensor tidak menyembunyikan pelanggaran.
23 dari 23
kasus D tanpa pelanggaran pada E2 dengan tanda galat acak
Pada galat E1
Tekanan isap SR, selisih suhu minimum SCHX, dan daya motor PR memerlukan margin 0,21 bar, 1,25 K, dan 12,6 MW; ketiganya dijaga pemilih override di B300.
Bacaan rating motor. 65/32/65 MW dibaca sebagai daya poros: IEC 60034-1 klausul 5.5.3 dan data pemasok motor. Satu sumber menulis MWe; bila itu yang benar, J_opt naik sekitar 32–35 USD/jam. Sedang dikonfirmasi.
Beban poros nominal: 55,5 / 32,0 / 52,0 MW; motor LR tepat di batasnya.
Sumber: [1], [3], [9], [19]–[21], [23]

_Catatan pembicara:_ SP2 adalah syarat gugur sejak Monev (N2, kategori Kano must have). Nilai batas diambil dari Jensen dan Skogestad 2006, kecuali rating motor (Siemens, IEC) dan selisih suhu minimum (Nguyen dkk.). Soal rating motor: standar IEC mendefinisikan rating motor sebagai daya mekanis di poros; satu artikel LNG Industry 2007 menulis MWe. Kami pakai bacaan poros dan sedang mengonfirmasi ke pembimbing industri.

---
## Slide 11 (sp3-sp4)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B200 2.1.3–2.1.4   SP3 Tenggat perintah (syarat gugur) dan SP4 Status serta kemudahan
SP3 dan SP4: perintah tepat waktu, status mudah dibaca
SP3 Tenggat perintah
Asal: P3 → O3 → N3 → F3
Target. Setiap perintah terkirim paling lambat 100 ms setelah bingkai data valid terakhir diterima, selama 1 jam pada laju data maksimum.
Alasan. Periode kendali 1 s jauh lebih kecil daripada konstanta waktu besaran yang diatur, 19–134 s (B200 L3). Pencuplikan dengan periode h menambah tunda efektif sekitar h/2 = 0,5 s [15]. Tenggat 100 ms menambah paling banyak 0,1 s, seperlima kontribusi pencuplikan, sehingga waktu hitung tidak mendominasi.
SP4 Status dan kemudahan pemakaian
Asal: P4 → O4 → N4 → F4
Target. (a) Status (mode, daerah batas aktif, batas dengan margin terkecil, status data) berubah ≤ 1 s setelah datanya berubah. (b) Dari 5 mahasiswa Teknik Elektro di luar tim yang hanya diberi kartu petunjuk satu halaman, ≥ 4 orang menyelesaikan setiap tugas dalam ≤ 30 s dan ≤ 3 aksi tombol.
Tugas. T1 menyebut mode, daerah, dan batas terdekat; T2 beralih otomatis → manual; T3 kembali ke otomatis.
Alasan. “Mudah” diukur sebagai waktu, jumlah aksi, dan keberhasilan [5]. 1 s sama dengan periode kendali. 30 s kurang dari seperempat τ suhu LNG (134 s): suhu LNG bergerak kurang dari sekitar 20% langkah gangguan sebelum pengambilalihan selesai.
Sumber: [1], [3], [5], [15]

_Catatan pembicara:_ SP3 juga syarat gugur (N3). Rantai alasannya: 1 s cukup cepat karena besaran yang diatur punya konstanta waktu 19 sampai 134 s; 100 ms dipilih agar waktu hitung tidak menambah tunda lebih dari seperlima tunda pencuplikan. SP4 mengukur kata mudah dengan angka: waktu, jumlah tombol, dan berapa dari lima peserta yang berhasil.

---
## Slide 12 (sp5-sp6)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B200 2.1.5–2.1.6   SP5 Mode cadangan dan SP6 Perekaman
SP5 dan SP6: aman saat data gagal, hasil dapat diulang
SP5 Mode cadangan dan peralihan manual
Asal: F4, N4, Tabel 8 B100
Target. Data tidak valid bila berumur lebih dari 200 ms, gagal pemeriksaan keutuhan bingkai, atau di luar rentang. Mode cadangan, yang menahan setpoint valid terakhir, aktif ≤ 300 ms setelah itu. Saat peralihan otomatis ↔ manual, loncatan setiap keluaran |Δu| ≤ 0,1% rentangnya.
Alasan. Data dikirim tiap 100 ms, sehingga 200 ms berarti dua bingkai berturut-turut hilang; satu bingkai terlambat tidak memicu cadangan. 300 ms lebih pendek daripada periode kendali, sehingga tidak ada perintah dari data tidak valid. Pelacakan integrator [16] mencegah loncatan.
SP6 Perekaman dan keterulangan
Asal: P5 → O5 → N5 → F5
Target. Setiap uji menyimpan 100% butir rekaman: konfigurasi dan parameter, kondisi uji, seed, sinyal berstempel waktu, perintah, mode, dan putusan. Uji yang diulang dari rekaman menghasilkan J yang berselisih ≤ 0,5 USD/jam.
Alasan. 0,5 USD/jam kurang dari sepersembilan kerugian terbesar pada SP1a (4,76 USD/jam), sehingga kerugian yang dilaporkan bukan artefak numerik.
Sumber: [1], [3], [16]

_Catatan pembicara:_ SP5 menjawab kebutuhan mengambil alih kendali (N4) dan butir data buruk di Tabel 8 B100. Angka 200 ms dan 300 ms diturunkan dari laju data 10 Hz dan periode kendali 1 s. SP6 menjawab O5: kinerja dan batasnya dapat diperiksa melalui uji berulang.

---
## Slide 13 (sp7-sp8)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B200 2.1.7–2.1.8   SP7 Konsistensi model dan SP8 Ketahanan serta uji batas
SP7 dan SP8: model benar dulu, lalu diuji di batas
SP7 Konsistensi model
Asal: F5, N5, SP7 dan Tabel A4 B100
Target. Pada setiap titik tunak: residu massa ≤ 0,1%, energi ≤ 1%; fasa 100% sesuai flash independen; hitung ulang daya ≤ 1 kW. COP siklus Verheyleweghen [17] ±0,1% dan daya optimum Jensen–Skogestad [9] ±1% pada basis yang sama.
Model saat ini. Residu energi 1,1 × 10⁻⁶; nol ketidaksesuaian fasa; hitung ulang 0,13 kW; COP 1,34187 terhadap 1,342 (−0,01%); Jensen–Skogestad 10,796 terhadap 10,896 MW (−0,92%).
Alasan. Batas residu dari B100. SP1 hanya dinilai bila SP7 lulus.
SP8 Ketahanan dan uji batas
Asal: N2, N5, Tabel 8 B100, Monev (galat sensor ±5%), Pedoman 3.3.8 [5]
Target. (a) UA ±10%, η_s 0,75 dan 0,90, aktuator 0,5× dan 2×, galat E1: nol pelanggaran SP2. (b) Umpan 110%, air laut 3 dan 9 °C, 8 jam, 10% bingkai hilang dan 1% rusak, bias ±5% satu sensor: mode terdefinisi, keluaran dalam batas mutlak, nol tenggat terlewat, 100% gangguan data terdeteksi. (c) 100% masukan tidak sah ditolak.
Alasan. Umpan 110% sengaja melampaui kapasitas model (sekitar 107,8% pada air laut 9 °C). Bias ±5% melampaui back-off: dampaknya dilaporkan, pencegahannya tugas proteksi kilang.
Sumber: [1], [3], [5], [9], [17]

_Catatan pembicara:_ SP7 adalah gerbang: tanpa model yang lolos neraca dan dua pembanding terbitan, angka SP1 tidak berarti. SP8 menambahkan uji yang diminta Tabel 8 B100 dan masukan Monev tentang galat sensor plus minus 5%. Kapasitas umpan model pada air laut 9 °C berakhir sekitar 107,8%, sehingga permintaan 110% pasti menguji batas kapasitas.

---
## Slide 14 (tabel-spek)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B200 2.2   Tabel Spesifikasi Produk
Delapan spesifikasi dan posisinya saat ini
| No | F | Spesifikasi | Target (persen terhadap J_opt) | Posisi saat ini
| 1 | F1 | SP1 Kinerja ekonomi | L_SOC ≤ 0,1% (E1); L_BO ≤ 2% dan rata-rata ≤ 2% (E2, tanda acak); FF minimum; komposisi ≤ 0,2% di atas J*(x*(d)) | Model: 0,026%; 0,81%; 0,72%; ≤ 0,14%
| 2 | F2 | SP2 Batas proses | Nol pelanggaran: ΔT_sup ≥ 10 K; T_LNG ≤ −155 °C; motor ≤ 65/32/65 MW; 2 ≤ P ≤ 60 bar; PR cair penuh; ΔT_min ≥ 2 K | Model: 23 dari 23 kasus
| 3 | F3 | SP3 Tenggat perintah | ≤ 100 ms dari bingkai data valid ke perintah, seluruh perintah selama 1 jam | Rancangan 2,2 ms; diukur di B500
| 4 | F4 | SP4 Status dan kemudahan | Status ≤ 1 s; ≥ 4 dari 5 peserta menyelesaikan T1–T3, masing-masing ≤ 30 s dan ≤ 3 aksi | Diuji di B500
| 5 | F4 | SP5 Cadangan dan manual | Cadangan ≤ 300 ms setelah data tidak valid (umur > 200 ms); |Δu| ≤ 0,1% rentang | Rancangan ≤ 210 ms; diukur di B500
| 6 | F5 | SP6 Rekaman dan ulangan | 100% butir rekaman; ulangan J dalam ±0,5 USD/jam | Diuji di B500
| 7 | F5 | SP7 Konsistensi model | Residu massa ≤ 0,1%, energi ≤ 1%; fasa 100%; hitung ulang ≤ 1 kW; COP ±0,1%; Jensen–Skogestad ±1% | Model: semua butir lulus
| 8 | F2, F3 | SP8 Ketahanan dan uji batas | Nol pelanggaran pada ketidakpastian; mode terdefinisi dan 100% gangguan terdeteksi; 100% masukan tidak sah ditolak | Kapasitas model ≈ 107,8% (9 °C); diuji di B500
“Model” berarti hasil model kilang v10 pada titik operasi saat ini (B200 L4). Spesifikasi perangkat (SP3–SP6, SP8b–c) diukur pada HIL di B500.
Sumber: [3], [42]

_Catatan pembicara:_ Kolom terakhir membedakan yang sudah dibuktikan pada model (SP1, SP2, SP7, sebagian SP8) dan yang baru dirancang untuk diukur pada perangkat (SP3 sampai SP6). Angka rancangan 2,2 ms dan 210 ms berasal dari B300 Subbab 3.2.

---
## Slide 15 (verifikasi-1)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B200 2.3.1–2.3.4   Verifikasi SP1–SP4
Cara memeriksa SP1 sampai SP4
Kriteria lulus ditetapkan sebelum uji. Besaran proses dibaca dari log model 10 Hz yang memisahkan nilai sebenarnya dan terukur; besaran waktu diukur dengan penganalisis logika pada jalur fisik, bukan dengan jam perangkat lunak yang diuji.
| Spek | Alat dan cara ukur | Prosedur | Kriteria lulus
| SP1 | Log model 10 Hz; J dari daya kompresor (rumus L2); J_opt dan J_BO dari IPOPT, 30 titik awal | Langkah gangguan D pada t = 0, simulasi 3.600 s; J tunak = rata-rata 300 s terakhir; E1 → L_SOC; batas digeser E2 → L_BO; E2 tanda acak; komposisi 7 hari | Semua target pada seluruh kasus D yang lolos SP7; maksimum dan kasus gagal SP7 dilaporkan
| SP2 | Nilai sebenarnya setiap batas dari log model 10 Hz | D × E2 tanda acak (seed per kasus), 3.600 s; lalu T27, 27 × 3.600 s; catat margin minimum | Margin minimum ≥ 0 untuk semua batas, sampel, dan kasus
| SP3 | Penganalisis logika ≥ 24 MHz pada jalur serial; dekoder protokol; resolusi ≤ 0,1 ms | HIL nominal, data 10 Hz, 1 jam (3.600 perintah); jeda setiap perintah; n, maks, rata-rata, simpangan baku, P99 | Maks ≤ 100 ms; 3.600 tanpa gagal: keandalan ≥ 99,9% (kepercayaan 95%)
| SP4 | Penganalisis logika pada data masuk dan pilih-chip tampilan; tombol 1 ms; video 30 fps | 30 perubahan status; 5 peserta mengerjakan T1–T3 sekali, urutan acak, hanya kartu satu halaman | 30 dari 30 jeda ≤ 1 s; setiap tugas ≥ 4 dari 5 peserta, ≤ 30 s, ≤ 3 aksi
Sumber: [3]

_Catatan pembicara:_ Prinsipnya: alat ukur tidak boleh sama dengan yang diuji. Waktu diukur dari luar dengan penganalisis logika pada kabel data. Untuk n percobaan tanpa kegagalan, batas bawah keandalan pada kepercayaan 95% adalah 0,05 pangkat 1/n; untuk 3.600 perintah hasilnya 99,9%.

---
## Slide 16 (verifikasi-2)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B200 2.3.5–2.3.8   Verifikasi SP5–SP8
Cara memeriksa SP5 sampai SP8
Jumlah percobaan dipilih agar keandalan dapat dinyatakan: n percobaan tanpa gagal memberi batas bawah 0,05^(1/n) pada kepercayaan 95%, yaitu ≥ 90% untuk 30 percobaan.
| Spek | Alat dan cara ukur | Prosedur | Kriteria lulus
| SP5 | Penganalisis logika pada data masuk dan pin indikator cadangan; |Δu| dari bingkai perintah | Empat gangguan data × 30: terlambat > 200 ms, rusak, kabel dicabut, di luar rentang; 30 otomatis → manual, 30 manual → otomatis | 180 dari 180 lulus; keandalan ≥ 90% per jenis
| SP6 | Skrip audit rekaman; J tunak dari log model | Audit semua uji B500; ulangi tiga kasus T27 (nominal, terdingin, terhangat) di komputer lain | 100% butir lengkap; |ΔJ| ≤ 0,5 USD/jam
| SP7 | Skrip audit independen: hitung ulang berurutan dengan flash sendiri | Setiap titik tunak uji SP1 dan SP2; siklus Verheyleweghen [17]; MFC Jensen–Skogestad, 1 kmol/s, SRK [9] | Semua butir di setiap titik; titik gagal tidak dipakai untuk SP1
| SP8 | Log model, log status, penganalisis logika 8 jam, penghitung injeksi | 8 kombinasi UA, η_s, aktuator; T27 dengan umpan 110%, air laut 3 dan 9 °C; 8 jam; 10% bingkai hilang, 1% rusak; bias ±5% per sensor; 100 bingkai tidak sah per jenis | Margin ≥ 0; semua butir; 100% ditolak; dampak bias ±5% dilaporkan
Sumber: [3], [9], [17]

_Catatan pembicara:_ SP7 memakai dua pembanding terbitan: siklus dua tingkat Verheyleweghen (COP) dan MFC Jensen dan Skogestad (daya optimum). Pembanding Jensen dan Skogestad sengaja memakai SRK karena publikasinya memakai SRK; model kilang sendiri memakai Peng–Robinson.

---
## Slide 17 (realisme)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B200 L4   Bukti realisme dari model saat ini
Target B200 dapat dicapai: bukti dari model v10
| Spesifikasi | Hasil model saat ini (persen terhadap J_opt = 18.219,95 USD/jam)
| SP1 | L_SOC maks 4,76 USD/jam (0,026%) pada E1, 0,65 pada E2. L_BO maks pada E2: 147,9 USD/jam (0,81%) dengan T_LNG 0,4 K; 207,0 (1,14%) pada 0,6 K; 269,1 (1,48%) pada 0,8 K. Tanda acak: rata-rata 131,6 (0,72%), maks 281,4 (1,54%). E1: 537,2 (2,95%), 5 kasus tidak layak
| SP1 komposisi | Optimum gabungan 18.056,70 USD/jam (−163,25; −0,90%): PR −30,4, LR −8,4, SR −114,3, jumlah −153,1, sehingga ketiga siklus hampir terpisah. Pengisian FF-3/FF-1/FF-2: +10,34/+0,83/+1,15 USD/jam per 0,1% inventori
| SP2 | 23 dari 23 kasus tanpa pelanggaran (E2, tanda acak). Pada E1 diperlukan margin 0,21 bar, 1,25 K, 12,6 MW, dijaga override. Sepuluh kasus belum punya optimum acuan yang sah
| SP7 | Residu energi 1,1 × 10⁻⁶; nol ketidaksesuaian fasa; hitung ulang 0,13 kW; 30 titik awal ke J_opt yang sama; COP −0,01%; Jensen–Skogestad −0,92%
| SP8 | Kapasitas umpan ≈ 107,8% pada air laut 9 °C; pada 6 °C solusi masih ada di 108% (ujung sapuan). Motor PR mulai aktif pada 107,6% (6 °C), 105,8% (7,5 °C), 104,1% (9 °C)
| Skala | 139,52 MW pada η_s 0,82 [ASUMSI]; 152,9 MW pada 0,75 dan 126,8 MW pada 0,90, sebanding dengan 127 MW untuk Hammerfest [22]. Suhu gas 12,0 → −19,7 → −52,3 → −85,4 → −155,0 °C
Sumber: [3], [22], [28], [42]

_Catatan pembicara:_ Semua angka ini dapat dibangun ulang dari repositori proyek (model/v10, run_all.py dan composition_run.py). Daya poros 139,5 MW lebih tinggi dari 127 MW Hammerfest karena efisiensi isentropik 0,82 adalah asumsi; pada 0,90 model memberi 126,8 MW.

---
## Slide 18 (konsep)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B300 2.1   Pilihan Sistem
Tiga konsep arsitektur di atas tingkat 0 yang sama
Produk menerima pengukuran proses, menghitung setpoint ekonomis untuk lapisan dasar, menjaga batas proses, dan dapat diambil alih operator. Diagram ini sekaligus menjadi DFD tingkat 0; masukan dan luarannya dipertahankan di setiap tingkat dekomposisi [7].
[GAMBAR: Diagram blok tingkat 0: masukan dan luaran pengendali lapisan setpoint]
K-A
Lapisan setpoint di mikrokontroler, di atas lapisan dasar yang diemulasikan. Bila gagal, lapisan dasar tetap bekerja dengan setpoint terakhir [14].
K-B
Lapisan dasar dan lapisan setpoint sama-sama berjalan di satu mikrokontroler.
K-C
Soft-PLC IEC 61131-3 di komputer papan tunggal, terhubung ke model melalui Modbus TCP.
Sumber: [4], [7], [14]

_Catatan pembicara:_ Ketiga konsep memenuhi diagram tingkat 0 yang sama; yang berbeda adalah di mana lapisan dasar berjalan dan bagaimana pengendali terhubung ke model. Struktur berlapis K-A mengikuti Skogestad 2004: lapisan atas hanya memberi setpoint, sehingga kegagalannya tidak menghilangkan pengendalian dasar.

---
## Slide 19 (ahp)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B300 2.2   Analisis konsep dengan AHP
Matriks keputusan: K-A terpilih
Bobot kriteria dari perbandingan berpasangan AHP [29]: λ_maks = 5,013, CR = 0,003 (< 0,10); matriksnya di B300 L2. Kriteria diturunkan dari B200: C1 dari SP3 dan SP5, C2 dari SP2, SP5, dan syarat gugur N2, C3 dari SP6 dan SP8, C4 dari konstrain B100, C5 dari keterpakaian di industri.
| Kriteria (bobot) | K-A | K-B | K-C | Alasan skor
| C1 Waktu (0,30) | 5 | 3 | 3 | K-A: tugas kendali berprioritas tertinggi, anggaran 2,2 ms; K-B: lapisan dasar 10 Hz menambah beban; K-C: jitter Linux dan TCP
| C2 Kegagalan (0,30) | 5 | 2 | 4 | K-A dan K-C: lapisan dasar terpisah; K-B: satu perangkat untuk kedua lapisan
| C3 Keterujian (0,16) | 4 | 3 | 3 | UART dapat disadap penganalisis logika; Ethernet K-C sulit diukur dengan alat yang sama
| C4 Biaya dan waktu (0,16) | 4 | 3 | 2 | K-A memakai perangkat milik tim; K-C perlu komputer papan tambahan
| C5 Industri (0,09) | 4 | 2 | 5 | K-C memakai standar PLC; K-A meniru lapisan pengawas di atas DCS
| Total berbobot | 4,60 | 2,61 | 3,32 | K-A terpilih; K-C baru unggul bila bobot C5 ≥ 0,61
Sumber: [1], [3], [4], [29]

_Catatan pembicara:_ Bobot C1 dan C2 tertinggi karena keduanya menurunkan syarat gugur B100 (N2, N3). Uji kepekaan: K-C, yang paling dekat dengan praktik industri, baru menang bila bobot C5 dinaikkan sampai sekitar 0,61, hampir tujuh kali bobot AHP-nya.

---
## Slide 20 (arsitektur)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B300 2.3   Sistem yang akan dikembangkan
K-A: arsitektur tingkat 1 dan tiga keputusan utama
[GAMBAR: Diagram blok tingkat 1 konsep K-A dengan modul M1 sampai M5 dan antarmuka I1 sampai I5]
1
Produk hanya berisi lapisan setpoint; proteksi dan lapisan dasar tetap independen, sesuai batas lingkup B100.
2
Model kilang dan lapisan dasar berjalan di perangkat terpisah dari pengendali, sehingga jalur data di antaranya berupa kabel fisik yang dapat diukur (SP3–SP5).
3
Parameter dihitung offline dan dimuat dengan pemeriksaan hash; pengendali tidak menjalankan optimasi selama operasi.
M1 menghitung parameter, M2 mewakili kilang dan lapisan dasar, M3 menjalankan F1–F5, M4 adalah papan operator, M5 penyedia daya. Operator hanya memakai M4; insinyur memakai berkas parameter dari M1.
Jetson Orin Nano dipilih sebagai host model karena milik tim. Laptop menjadi cadangan bila uji waktu hitung minggu 17 gagal, dengan kriteria persentil ke-99 langkah model ≤ 50 ms [32].
Sumber: [1], [4], [32]

_Catatan pembicara:_ Keputusan kedua adalah yang membuat SP3 sampai SP5 dapat diukur dengan jujur: data antara model dan pengendali lewat kabel UART yang bisa disadap penganalisis logika. Keputusan ketiga menjelaskan kenapa pengendali murah cukup: optimasi berat dilakukan offline di M1.

---
## Slide 21 (dekomposisi-1)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B300 3.1   Dekomposisi Fungsi Sistem (Tabel 2, bagian 1)
M1 dan M2: alat desain dan kilang virtual
Desain diturunkan dari atas ke bawah: setiap modul tingkat 1 diuraikan menjadi submodul yang masing-masing memenuhi spesifikasi tertentu [7], [35].
| Modul | Fungsi | Masukan | Luaran | SP
| M1 Alat desain offline | Optimasi model v10 (CasADi + IPOPT [30], [31]) per kasus D; daerah batas aktif; H_r dengan metode lokal eksak [12]; back-off = galat E2; ambang override; penalaan SIMC [15]; analisis komposisi J*(x) | Model, D, E2, batas SP2 | Berkas parameter + CRC-32 | SP1, SP2, SP7
| M2.1 Model kuasi-tunak | Tiap 100 ms: model diselesaikan dengan Newton dari titik sebelumnya, lalu lag orde satu dan tunda per besaran; neraca inventori dan komposisi tiap siklus | Setpoint lapisan dasar, gangguan d | Nilai sebenarnya x, y, z | SP1d–e, SP7, SP8a
| M2.2 Lapisan dasar | PI SIMC untuk 4 superheat, T_LNG, 3 tekanan. Di R1: SH1←katup pr1, SH2←pr2, SH3←lr, SH4←sr, T_LNG←daya SR1 (diagonal RGA 0,94/0,85/0,90/0,64/0,69). Rasio FF-1/2/3. Tahan setpoint bila I2 berhenti | Bingkai I2 | MV model | SP5
| M2.3 Injeksi | Galat E1/E2 bertanda acak dengan seed; bias ±5%; bingkai hilang, rusak, terlambat | x, y, z, skenario uji | Bingkai I1 | SP8
| M2.4 Perekam | Menyimpan nilai sebenarnya dan terukur pada 10 Hz | x, y, z | Berkas uji (I5) | SP2, SP6
x: keadaan model; y: 17 pengukuran untuk kombinasi; z: 11 nilai batas. Diagonal RGA dihitung dari matriks penguatan model pada titik nominal.
Sumber: [4], [7], [12], [15], [30], [31], [35]

_Catatan pembicara:_ M2 adalah kilang virtual: model persamaan yang sama dengan M1, tetapi diselesaikan cepat dengan Newton dari titik sebelumnya (rata-rata 12 ms per langkah), lalu diberi lag dan tunda per besaran dari Lampiran L3 B200. Pasangan lapisan dasar dipilih dengan RGA; semua elemen diagonal positif, terendah 0,64 untuk superheat SR.

---
## Slide 22 (dekomposisi-2)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B300 3.1   Dekomposisi Fungsi Sistem (Tabel 2, bagian 2)
M3 sampai M5: pengendali, papan, dan daya
| Modul | Fungsi | Masukan | Luaran | SP
| M3.1 Tautan | Terima I1 lewat DMA; periksa CRC-16, urutan, dan rentang; catat umur data | Bingkai I1 | y, z valid; status | SP3, SP5, SP8c
| M3.2 Kombinasi | c = H_r·y − c_s,r (3–4 nilai); margin setiap batas, z − z_lim | y, z, daerah r | c, margin | SP1
| M3.3 PI dan pemilih | Hingga 7 PI (SOC dan override) dengan pelacakan integrator [16]; pemilih min/maks; pemilihan daerah dengan histeresis | c, margin, mode | Setpoint mentah | SP1, SP2
| M3.4 Pembatas | Batas mutlak (batas SP2 − back-off) dan laju 1% rentang per detik | Setpoint mentah | Bingkai I2 | SP2
| M3.5 Mode | Mesin keadaan lima mode; muat dan periksa parameter; pengawas umur data tiap 10 ms | Status data, tombol | Mode, LED | SP4, SP5
| M3.6 Perekam | Data, perintah, mode, dan kejadian berstempel waktu 1 ms | Semua modul M3 | Rekaman (I4) | SP6
| M3.7 Komposisi | Tiap 60 s: FF-1/2/3 pada pengisian minimum yang menjaga inventori; bila sumber tersedia [ASUMSI], PI lambat menahan fraksi kunci di x*(0); alarm | Bingkai I6 | Rasio FF, laju pengisian | SP1d–e, SP2
| M4 Papan | OLED 128×64, 4 LED, 4 tombol, titik uji TP1–TP4 | Mode, status | Tampilan | SP4
| M5 Daya | USB 5 V ke regulator 3,3 V; arus papan ≤ 100 mA [ASUMSI] | USB 5 V | 3,3 V | –
Sumber: [4], [16]

_Catatan pembicara:_ M3 berjalan di ESP32 dan menjalankan kelima fungsi F1 sampai F5. Jumlah nilai c sama dengan derajat kebebasan bebas di daerah aktif: 4 di R1 dan 3 di R2. Tujuh PI terdiri atas 4 PI SOC dan 3 PI override.

---
## Slide 23 (antarmuka)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B300 3.1 · L3   Antarmuka antarmodul (Tabel 3)
Enam antarmuka dan isi bingkainya
| Antarmuka | Sinyal dan format | Laju dan waktu | SP
| I1 M2 → M3 | UART 3,3 V, 460,8 kbaud, 8N1; 124 B: sinkron, urutan, waktu, 28 × float32 (y 17, z 11), status, CRC-16 | 10 Hz; 2,7 ms per bingkai (2,7% beban) | SP3, SP5
| I2 M3 → M2 | UART 3,3 V; 80 B: sinkron, urutan, urutan I1 terakhir, mode, daerah, 17 × float32, status, CRC-16; 92 B bila tiga laju pengisian komponen dipakai | 1 Hz; 1,7 ms (2,0 ms pada 92 B) | SP3, SP5
| I3 M3 ↔ M4 | SPI 8 MHz ke OLED; GPIO untuk LED, tombol (debounce 20 ms), TP1 RX, TP2 TX, TP3 BACKUP, TP4 siklus | Tampilan 4 Hz; LED segera | SP4, SP5
| I4 M1 ↔ M3 | USB-serial 115,2 kbaud; berkas parameter + CRC-32; aliran rekaman | Saat INIT; rekaman kontinu | SP6
| I5 M2 → laptop | Ethernet; berkas uji berstempel waktu | Kontinu | SP6
| I6 M2 → M3 | Lewat jalur I1, di antara bingkai I1; 32 B: 3 fraksi kunci, 3 indikator inventori, status, CRC-16 | 0,1 Hz; 0,7 ms per bingkai | SP1d–e
Waktu bingkai = jumlah byte × 10 bit ÷ 460.800 bit/s; misalnya I1: 124 × 10 ÷ 460.800 = 2,7 ms. Isi lengkap setiap byte ada di B300 L3.
Sumber: [4], [33]

_Catatan pembicara:_ UART dipilih karena setiap bingkai dapat disadap penganalisis logika pada TP1 dan TP2, sehingga SP3 dan SP5 diukur dari luar. I2 berisi 17 setpoint: 4 superheat, suhu LNG, 3 tekanan buang, tekanan antara SR, 4 perintah daya kompresor, batas laju umpan, dan 3 rasio FF.

---
## Slide 24 (mode)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B300 3.2.1   Pemodelan Tingkah Laku: mode operasi
Mesin keadaan lima mode
[GAMBAR: Mesin keadaan M3.5 dengan keadaan INIT, MANUAL, AUTO, BACKUP, dan FAULT beserta syarat perpindahannya]
INIT
Memuat parameter dan memeriksa hash CRC-32 serta rentang; tidak pernah langsung ke AUTO.
MANUAL ↔ AUTO
Dipilih operator dengan tombol MODE; tanpa loncatan (|Δu| ≤ 0,1%) karena integrator PI melacak setpoint yang sedang dikirim [16].
AUTO → BACKUP
Data tidak valid: umur > 200 ms, CRC salah, atau di luar rentang. Pengawas 10 ms membuat peralihan selesai ≤ 210 ms setelah bingkai valid terakhir; batas SP5 300 ms.
BACKUP → MANUAL
Hanya setelah data valid ≥ 1 s dan operator menekan MODE; tidak ada kembali otomatis ke AUTO.
→ FAULT
Hash atau rentang parameter salah, galat internal, atau watchdog; setpoint ditahan dan hanya restart yang keluar.
Sumber: [4], [16]

_Catatan pembicara:_ Keputusan penting: produk tidak pernah masuk AUTO tanpa keputusan operator, baik saat menyala maupun setelah data pulih. Ini menjawab N4: status mudah dibaca dan kendali dapat diambil alih.

---
## Slide 25 (siklus)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B300 3.2.2   Pemodelan Tingkah Laku: siklus kendali
Satu siklus kendali 1 s
[GAMBAR: Diagram alir siklus kendali M3: validasi bingkai, penentuan daerah, kombinasi pengukuran, PI, pemilih override, pembatas, dan pengiriman bingkai I2]
Tiap 100 ms bingkai I1 diperiksa (CRC-16, rentang); data cacat langsung menandai BACKUP.
Tiap 1 s, dalam mode AUTO: tentukan daerah r, hitung c = H_r·y − c_s,r, jalankan PI SOC menuju 0 dan PI batas aktif menuju batas − back-off [12], [13].
Pemilih override menjaga tekanan isap SR, ΔT_min SCHX, dan daya motor PR; lalu pembatas mutlak dan laju 1%/s.
Kirim I2 (17 setpoint) dan rekam. Di luar AUTO, integrator melacak u yang ditahan.
Lapisan komposisi M3.7 berjalan sekali tiap 60 siklus dan hanya mengirim setpoint pengisian.
Sumber: [4], [11], [12], [13]

_Catatan pembicara:_ Urutan di kanan sama dengan kotak-kotak di diagram alir. Bagian yang paling sering ditanya adalah penentuan daerah; slide berikutnya menjelaskan kedua daerah dan indikatornya.

---
## Slide 26 (daerah)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B300 3.2.2   Pemodelan Tingkah Laku: daerah batas aktif
Dua daerah batas aktif, satu pemilih daerah, tiga override
| Dari 23 kasus D yang sah | R1 | R2
| Jumlah kasus | 20 | 3
| Batas aktif | 12 | 13
| DOF bebas = jumlah c | 4 | 3
Model memiliki 16 derajat kebebasan operasi. R2 terjadi pada umpan −3% dengan air laut 9 °C: aliran SR yang keluar dari pra-pendingin refrigeran bertekanan rendah tepat di titik embunnya, sehingga satu batas lagi aktif.
Untuk DOF bebas, setiap c = H_r·y dijaga pada setpoint tetap; H_r dipilih agar kerugian akibat gangguan dan galat ukur sekecil mungkin [12].
Pemilihan daerah. Indikator: selisih suhu aliran SR tadi terhadap titik embunnya, dihitung dari tekanan dan komposisi terukur. R2 dipilih bila selisih < 2e (e = 0,5 K). Histeresis 2e dan tunda pindah ≥ 60 s (sekitar 3 × τ superheat PR) mencegah perpindahan bolak-balik [ASUMSI, diuji SP8b].
| Override (batas yang tidak dikendalikan) | Margin perlu, R1 | R2
| Tekanan isap SR | 0,21 bar | 0,17 bar
| ΔT_min SCHX | 1,25 K | 1,17 K
| Daya motor PR | 12,6 MW | –
Margin perlu = jarak ke batas di titik acuan + pelampauan terburuk pada galat E1 (simulasi 23 kasus). Ambang override = batas + galat E2; pada galat E2 tidak ada batas yang terlampaui.
Sumber: [4], [11], [12], [42]

_Catatan pembicara:_ Dua belas batas aktif di R1: suhu LNG, tekanan buang SR, empat superheat, empat luas penukar kalor, daya motor LR, dan kondensasi PR. Di R2 ditambah titik embun aliran SR. Override diperlukan karena ketiga batas itu tidak dikendalikan langsung, tetapi dapat terlampaui bila galat ukur besar. Daya motor PR hanya muncul di R1.

---
## Slide 27 (dfd)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B300 3.2.3   Aliran data
DFD tingkat 1: tujuh proses dan dua penyimpan data
[GAMBAR: DFD tingkat 1 M3: proses validasi data, hitung c dan z, hitung setpoint, batasi setpoint, kelola mode, rekam, tampilkan status, dengan penyimpan D1 parameter dan D2 rekaman]
Proses 0 pada diagram tingkat 0 diuraikan menjadi tujuh proses; aliran masuk dan keluarnya tetap sama [7].
D1 Parameter hanya ditulis insinyur melalui M1 dan dibaca dengan pemeriksaan hash.
D2 Rekaman ditulis oleh semua proses yang menentukan keputusan, sehingga setiap uji B500 dapat diulang dari rekamannya (SP6).
Sumber: [4], [7], [36]

_Catatan pembicara:_ DFD ini memakai nama yang sama dengan modul M3.1 sampai M3.6. Kilang virtual digambar dua kali karena entitasnya sama: sebagai sumber bingkai data dan sebagai penerima setpoint.

---
## Slide 28 (keputusan-1)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B300 3.2.4   Pilihan algoritma dan komponen (Tabel 4, bagian 1)
Keputusan desain: struktur kendali dan model
| Keputusan | Dipilih | Alternatif | Dasar pemilihan
| Variabel terkendali SOC | c = H_r·y, 17 pengukuran | Himpunan pengukuran tunggal terbaik | Kerugian rata-rata menurut model linear di sekitar optimum: 2,16 vs 18,85 USD/jam pada E1, dan 0,18 vs 6,19 pada E2 (SP1a) [12]
| Struktur terhadap gangguan | H_r per daerah + pemilih | Satu struktur tetap | Struktur tetap layak pada 19 dari 23 kasus; per daerah dengan override layak pada 23 dari 23, kerugian maksimum 4,76 USD/jam pada E1 [11]
| Setpoint batas aktif | Back-off = galat E2 | Tepat di batas | Tanpa back-off, galat ukur melanggar SP2; biaya back-off maksimum 0,81% ≤ 2% (tanda acak 1,54%) [13]
| Lapisan komposisi | FF-1/2/3 pada pengisian minimum; komposisi ditahan di x*(0) | Komposisi mengikuti x*(d); komposisi desain tetap | Pengisian menaikkan J (FF-3 +10,34, FF-1 +0,83, FF-2 +1,15 USD/jam per 0,1% inventori). Komposisi berubah dalam hitungan hari; menahan x*(0) rugi 2,0–25,2 USD/jam terhadap x*(d), menahan komposisi desain 122,2–190,0 [28]
| Model kilang di M2 | Kuasi-tunak EO + lag | Optimasi ulang IPOPT; model dinamik penuh; linear per daerah | Newton rata-rata 12 ms, maks 18 ms pada 10 kasus (IPOPT 395 ms > 100 ms); model dinamik penuh perlu volume peralatan yang tidak tersedia; model linear tidak menguji perpindahan daerah [42]
Sumber: [4], [11], [12], [13], [28], [42]

_Catatan pembicara:_ Baris pertama dan kedua menjawab kenapa memakai kombinasi pengukuran dan kenapa per daerah. Baris keempat adalah keputusan komposisi: pengisian refrigeran selalu menambah biaya, dan komposisi berubah sangat lambat (konstanta waktu sekitar 6,9 hari), sehingga komposisi ditahan pada optimum titik nominal x*(0), bukan dikejar mengikuti setiap gangguan.

---
## Slide 29 (keputusan-2)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B300 3.2.4   Pilihan algoritma dan komponen (Tabel 4, bagian 2)
Keputusan desain: penalaan, perangkat, dan anggaran waktu
| Keputusan | Dipilih | Alternatif | Dasar pemilihan
| Penalaan PI | SIMC, τ_c = θ | Ziegler–Nichols | Pada loop T_LNG, ZN memberi IAE gangguan 0,61 vs 1,89 K·s, tetapi puncak MV 66% lebih besar, overshoot 68% vs 21%, dan M_s 2,74 vs 1,67 [15]
| Mikrokontroler | ESP32-DevKitC V4 | STM32 Nucleo-F446RE | Milik tim; dua inti (kendali dan tampilan terpisah), FPU, 3 UART [33]
| Tampilan | OLED SSD1306 SPI | OLED I2C; LCD 16×2 | Satu layar 1024 B: SPI 8 MHz ≈ 1 ms, I2C 400 kHz ≈ 23 ms; SPI memberi sinyal pilih-chip untuk SP4a; LCD 32 karakter tidak memuat status
| Tautan data | UART 460,8 kbaud | RS-485 Modbus RTU; CAN | Bingkai 2,7 ms dan dapat disadap TP1/TP2; RS-485 dan CAN perlu transceiver tanpa menambah uji SP
Anggaran waktu SP3, dihitung dari bit henti bingkai I1 terakhir
Penerimaan DMA ≤ 0,5 ms + CRC dan validasi ≤ 0,2 ms + hitung c, PI, pemilih, pembatas ≤ 0,5 ms + antrean kirim ≤ 1 ms (satu tick FreeRTOS pada 1 kHz) = ≤ 2,2 ms. Batas rancangan ≤ 10 ms, sepersepuluh tenggat 100 ms [ASUMSI, diukur dengan TP4 pada uji unit]. Tampilan dan rekaman di inti 0, kendali di inti 1.
Sumber: [4], [15], [33], [42]

_Catatan pembicara:_ SIMC dipilih walaupun Ziegler–Nichols memberi IAE lebih kecil, karena ZN membuat aktuator bergerak jauh lebih keras dan margin kestabilannya kecil (M_s 2,74, margin fasa 27°; SIMC 50°). Waktu layar: 128 × 64 piksel = 1024 byte; pada SPI 8 MHz sekitar 1 ms, pada I2C 400 kHz dengan bit ACK sekitar 23 ms.

---
## Slide 30 (anggaran)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B300 3.2.4 · L4   Anggaran galat
Suhu LNG menentukan akurasi sensor yang diperlukan
Biaya back-off ≈ Σ λ_i·e_i: λ_i adalah harga bayangan batas aktif ke-i, yaitu kenaikan J bila batas digeser satu satuan (pengali IPOPT [31]); e_i adalah galat ukurnya pada E2 [24], [25]. Batas luas penukar kalor juga aktif, tetapi tanpa back-off.
| Batas aktif | λ (USD/jam per satuan) | Galat e | λ·e (USD/jam)
| T_LNG ≤ −155 °C | 242,1 per K | 0,4 K | 96,8
| Superheat SR ≥ 10 K | 27,9 per K | 0,5 K | 14,0
| Superheat PR MP / PR LP / LR | 7,1 / 7,6 / 5,6 per K | 0,5 K | 3,6 / 3,8 / 2,8
| Daya motor LR ≤ 32 MW | 32,7 per MW | 0,16 MW | 5,4
| Kondensasi PR (tekanan) | 218,3 per bar | 0,024 bar | 5,2
| Tekanan buang SR ≤ 60 bar | 7,6 per bar | 0,024 bar | 0,2
| Jumlah linear |  |  | 131,8 (0,72%)
Simulasi 23 kasus pada 0,4 K: L_BO rata-rata 137,6, maks 147,9 USD/jam; tanda acak rata-rata 131,6 (0,72%), maks 281,4 (1,54%).
Biaya maksimum terhadap galat T_LNG (% J_opt)
0,4 K
0,81%
1,54%
0,6 K
1,14%
2,29%
0,8 K
1,48%
3,15%
1,28 K
2,37%
2 kasus tak layak
Biru tua: galat bertanda sama (L_BO). Merah tua: tanda acak. Garis merah: 2%.
SP1b dan SP1c terpenuhi sampai 0,8 K (L_BO 1,48%; rata-rata tanda acak 1,34%); desain memakai T_LNG ≤ 0,4 K agar kasus terburuk dengan tanda acak juga di bawah 2%. Elemen kelas B pada −196 °C (±1,28 K [24]) melanggar SP1b (2,37%); kalibrasi elemen bersama transmitter [ASUMSI, B400].
Sumber: [4], [13], [24], [25], [31], [42]

_Catatan pembicara:_ Harga bayangan suhu LNG jauh lebih besar dari batas lain: menggeser batas suhu LNG satu kelvin lebih dingin menaikkan biaya sekitar 242 USD per jam. Karena itu akurasi sensor suhu LNG yang menentukan back-off. Kelas B menurut IEC 60751: ±(0,30 + 0,005·|t|) K, pada −196 °C menjadi ±1,28 K.

---
## Slide 31 (jadwal)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B300 4   Jadwal Pengerjaan
Jadwal EL4091: B400 minggu 17–22, B500 minggu 23–32
[GAMBAR: Gantt chart EL4091 minggu proyek 17 sampai 32 dengan tugas A sampai O, jalur kritis, float, dan milestone B400 serta B500]
Jalur kritis (float 0): B → E → H → I → J → M → O dan C → F → H.
Milestone: integrasi HIL akhir minggu 22 (B400) dan laporan B500 akhir minggu 32, sesuai rencana B100 [1].
Uji waktu hitung Jetson (A) ditaruh di minggu pertama walaupun float-nya 4 minggu, karena hasilnya menentukan host model.
B = Bennaya: model, kendali, uji proses. Y = Yoga: perangkat, komunikasi, uji waktu.
WBS, jaringan aktivitas, dan kurva-S (38 orang-minggu) ada di B300 L7 [34].
Sumber: [1], [4], [7], [34]

_Catatan pembicara:_ Minggu 17 adalah minggu pertama EL4091. Jalur kritis dimulai dari format berkas parameter (B) dan model kilang virtual (C), karena firmware dan penalaan bergantung pada keduanya.

---
## Slide 32 (biaya)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B300 L5   Daftar komponen dan biaya
Biaya kas Rp1.312.200 dari batas Rp1.500.000
| Komponen | Merek dan tipe | Jml | Harga (Rp) | Tempat
| Mikrokontroler | Espressif ESP32-DevKitC V4 WROOM-32D | 1 | milik tim | –
| Mikrokontroler cadangan | Espressif ESP32-DevKitC V4 WROOM-32D | 1 | 81.500 | CNC Store Bandung [39]
| Host model | NVIDIA Jetson Orin Nano Developer Kit | 1 | milik tim | –
| Laptop perekam dan M1 | milik anggota tim | 1 | milik tim | –
| Tampilan | OLED 0,96" 128×64 SSD1306, 7 pin SPI | 1 | 31.000 | Supreme ID [40]
| PCB papan antarmuka | FR4 full masking 10 × 10 cm (Rp1.200/cm²) | 3 | 360.000 | Sirkuitku [37]
| Pasif dan konektor | LED 3 mm (4 warna), tombol taktil 6 × 6 mm, resistor, header | 1 paket | 150.000 | Tokoteknologi [38]
| Penganalisis logika | USB 24 MHz 8 kanal (sigrok/PulseView) | 1 | 89.700 | Eltech Online [41]
| Enclosure dan dudukan | alokasi tim (B100) | 1 | 100.000 | –
| Solder dan perakitan | fluks, pasta solder | 1 paket | 150.000 | CNC Store Bandung [39]
| Pengiriman | alokasi tim (B100) | 1 | 150.000 | –
| Cadangan tak terduga | ≈ 18% subtotal | 1 | 200.000 | –
| Total kas | batas Rp1.500.000; sisa Rp187.800 |  | 1.312.200 |
Sumber: [1], [4], [37]–[41]; harga katalog daring per tanggal akses, perangkat milik tim tidak menambah kas

_Catatan pembicara:_ Pos terbesar adalah PCB papan antarmuka: tiga lembar 10 × 10 cm pada Rp1.200 per cm². Cadangan tak terduga Rp200.000 sekitar 18% dari subtotal Rp1.112.200.

---
## Slide 33 (kesimpulan)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
Ringkasan   Posisi saat ini
Sudah terbukti, diuji di B500, dan masih terbuka
Terpenuhi pada model v10
SP1: L_SOC maks 0,026% (E1); L_BO maks 0,81% dan rata-rata tanda acak 0,72% (E2).
SP1 komposisi: menahan x*(0) paling banyak 0,14% di atas J*(x*(d)).
SP2: nol pelanggaran batas pada 23 dari 23 kasus D.
SP7: semua butir konsistensi lulus; selisih daya terhadap Jensen–Skogestad −0,92% (target ±1%) [9].
Diukur pada HIL di B500
SP3 tenggat perintah: rancangan 2,2 ms, batas 100 ms.
SP4 status dan kemudahan: 5 peserta, tugas T1–T3.
SP5 cadangan: rancangan ≤ 210 ms, batas 300 ms.
SP6 rekaman dan ulangan; SP8 ketahanan dan uji batas (kapasitas model ≈ 107,8% pada air laut 9 °C).
Masih terbuka
Titik keluar tiap loop yang menyeimbangkan pengisian, dan ada tidaknya sumber C2/C3; keduanya menentukan komposisi yang dapat dicapai.
Titik masuk aliran "from System 27" ke loop PR serta titik ambil FF-1 dan FF-2.
Rating motor 65/32/65 MW dibaca sebagai daya poros [20], [21], sedangkan [19] menulis MWe; bila daya listrik, J naik ≈ 32–35 USD/jam.
Galat T_LNG ≤ 0,4 K pada instrumen nyata [ASUMSI, B400].
Permohonan
Persetujuan spesifikasi B200 dan desain K-A B300 untuk dilanjutkan ke B400 pada minggu 17.
Sumber: [3], [4], [9], [19], [20], [21], [42]

_Catatan pembicara:_ Kolom kiri adalah hasil model yang sudah dihitung, dengan angka yang sama seperti di slide verifikasi. Kolom tengah adalah spesifikasi perangkat yang hanya bisa diukur setelah papan dan firmware ada. Kolom kanan adalah data kilang yang belum dapat dipastikan dari literatur dan akan dikonfirmasi ke pembimbing industri.

---
## Slide 34 (fmea)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
B300 L6   Mode kegagalan dan uji
Setiap mode kegagalan punya deteksi, respons, dan uji
| Kegagalan | Deteksi | Respons | Uji
| Tautan I1 putus atau terlambat | Umur data > 200 ms (tugas 10 ms) | BACKUP ≤ 300 ms; tahan setpoint | T-SP5
| Bingkai rusak | CRC-16 | Tolak; BACKUP bila berulang | T-SP5, T-SP8b
| Bias sensor ≤ E2 | – | Ditanggung back-off | T-SP2
| Bias sensor ±5% | Tidak selalu terdeteksi | Dilaporkan; pencegahan oleh proteksi kilang | T-SP8b
| Berkas parameter salah | CRC-32 dan rentang | FAULT; tidak masuk AUTO | T-SP8c
| Firmware macet | Watchdog tugas 1 s | Restart ke INIT; M2.2 menahan setpoint | T-SP5
| Perpindahan daerah bolak-balik | Hitung perpindahan per jam | Histeresis 2e, tunda ≥ 60 s | T-SP8b
| Integrator jenuh | Pemilih tidak aktif | Pelacakan integrator | T-SP1, T-SP2
| Analyser komposisi gagal | Nilai beku atau di luar rentang | M3.7 menahan laju pengisian terakhir; alarm | T-SP8b
| Model di luar rezim (10 kasus D) | Audit fasa SP7 | Kasus dilaporkan; rezim diperluas di B400 | T-SP7
Sumber: [4], [42]

_Catatan pembicara:_ Baris terakhir menjawab pertanyaan tentang sepuluh kasus D yang tidak dipakai: model mendeteksinya lewat audit fasa, melaporkannya, dan rezim fasa akan diperluas pada B400.

---
## Slide 35 (ref-1)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
Pustaka   Daftar pustaka (1/3)
Referensi [1]–[14]
[1] Tim TA TA2627.01.038, “Variabel kendali untuk operasi optimal pada kilang LNG berjenjang dengan fluida campuran,” Dokumen B100-TA2627.01.038, Rev. 2, Prodi Teknik Elektro ITB, 29 Okt. 2026.
[2] Tim TA TA2627.01.038, salindia Monev EL4090, draft 13, Prodi Teknik Elektro ITB, 29 Okt. 2026.
[3] Tim TA TA2627.01.038, “Spesifikasi,” Dokumen B200-TA2627.01.038, revisi 002, Prodi Teknik Elektro ITB, 16 Des. 2026.
[4] Tim TA TA2627.01.038, “Desain sistem,” Dokumen B300-TA2627.01.038, revisi 001, Prodi Teknik Elektro ITB, 16 Des. 2026.
[5] Prodi Teknik Elektro ITB, Pedoman Pelaksanaan Tugas Akhir Capstone Prodi Teknik Elektro, versi Okt. 2026, hlm. 9–13 dan §3.3.6.
[6] Tim Pengajar EL4090, “Engineering specification & verification,” bahan kuliah EL4090, STEI ITB, Mar. 2026.
[7] R. M. Ford dan C. S. Coulston, Design for Electrical and Computer Engineers: Theory, Concepts, and Practice. Open textbook, CC BY-NC-SA 4.0, 2024, Bab 3, 5–7, dan 10.
[8] IEEE Guide for Developing System Requirements Specifications, IEEE Std 1233-1998, 1998.
[9] J. B. Jensen dan S. Skogestad, “Optimal operation of a mixed fluid cascade LNG plant,” dalam Computer Aided Chemical Engineering, vol. 21 (ESCAPE-16/PSE 2006). Elsevier, 2006, hlm. 1569–1574.
[10] A. Verheyleweghen dan J. Jäschke, “Self-optimizing control of an LNG liquefaction plant,” J. Process Control, vol. 74, hlm. 63–75, 2019.
[11] M. G. Jacobsen dan S. Skogestad, “Active constraint regions for optimal operation of chemical processes,” Ind. Eng. Chem. Res., vol. 50, no. 19, hlm. 11226–11236, 2011.
[12] V. Alstad, S. Skogestad, dan E. S. Hori, “Optimal measurement combinations as controlled variables,” J. Process Control, vol. 19, no. 1, hlm. 138–148, 2009.
[13] M. S. Govatsmark dan S. Skogestad, “Selection of controlled variables and robust setpoints,” Ind. Eng. Chem. Res., vol. 44, no. 7, hlm. 2207–2217, 2005.
[14] S. Skogestad, “Control structure design for complete chemical plants,” Comput. Chem. Eng., vol. 28, no. 1–2, hlm. 219–234, 2004.

_Catatan pembicara:_ Nomor referensi sama di semua slide.

---
## Slide 36 (ref-2)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
Pustaka   Daftar pustaka (2/3)
Referensi [15]–[28]
[15] S. Skogestad, “Simple analytic rules for model reduction and PID controller tuning,” J. Process Control, vol. 13, no. 4, hlm. 291–309, 2003.
[16] K. J. Åström dan R. M. Murray, Feedback Systems: An Introduction for Scientists and Engineers, ed. ke-2. Princeton Univ. Press, 2021, Bab 11.
[17] A. Verheyleweghen, “Modelling and simulation of a two-stage refrigeration cycle,” tesis M.Sc., NTNU, Trondheim, 2015.
[18] thinkstep AG, Greenhouse Gas Intensity of Natural Gas, v1.0, untuk NGVA Europe, 2017, hlm. 51.
[19] A. Bernocchi dkk., “Simulating Snøhvit compressors: Part one,” LNG Industry, Autumn 2007, hlm. 47–52.
[20] Siemens Energy, “All-electric LNG maximizes process control in the Arctic,” Gas Processing & LNG, Mar./Apr. 2020.
[21] IEC 60034-1:2004, Rotating Electrical Machines – Part 1: Rating and Performance, klausul 5.5.3 (salinan IS/IEC 60034-1:2004).
[22] S. Mosbergvik, “Statoil to begin Snøhvit LNG operations by yearend 2007,” Oil & Gas Journal, 9 Apr. 2007.
[23] T.-V. Nguyen, E. D. Rothuizen, W. B. Markussen, dan B. Elmegaard, “Development, modelling and evaluation of a small-scale gas liquefaction plant,” dalam Proc. ECOS 2017, §3.3.
[24] Emerson, Rosemount 214C Temperature Sensors, lembar data 00813-0500-2654 (akurasi elemen pada −100 °C dan −196 °C).
[25] Emerson, Rosemount 3051 Pressure Transmitter, lembar data 00813-0105-4001 (akurasi acuan 0,04% rentang).
[26] U.S. EPA, GHG Emission Factors Hub, Tabel 1, 2024 (gas alam 53,06 kg CO₂/MMBtu HHV).
[27] NTNU, “Rotating equipment Snøhvit LNG main power supply,” slide kuliah TEP10 (efisiensi termal turbin gas 42%).
[28] Tim TA TA2627.01.038, “Komposisi refrigeran sebagai variabel operasi,” dokumen kerja equipment/06, repositori proyek, 16 Des. 2026.

_Catatan pembicara:_ Nomor referensi sama di semua slide.

---
## Slide 37 (ref-3)
Penelusuran
Spesifikasi
Verifikasi
Konsep
Desain
Jadwal
Kesimpulan
Lampiran
Pustaka   Daftar pustaka (3/3)
Referensi [29]–[42]
[29] T. L. Saaty, “Decision making with the analytic hierarchy process,” Int. J. Services Sciences, vol. 1, no. 1, hlm. 83–98, 2008.
[30] J. A. E. Andersson, J. Gillis, G. Horn, J. B. Rawlings, dan M. Diehl, “CasADi: A software framework for nonlinear optimization and optimal control,” Math. Program. Comput., vol. 11, hlm. 1–36, 2019.
[31] A. Wächter dan L. T. Biegler, “On the implementation of an interior-point filter line-search algorithm for large-scale nonlinear programming,” Math. Program., vol. 106, no. 1, hlm. 25–57, 2006.
[32] NVIDIA, “Jetson Orin Nano Developer Kit: Quick start guide,” docs.nvidia.com, diakses 29 Okt. 2026.
[33] Espressif Systems, “ESP-IDF programming guide: UART, ESP32,” docs.espressif.com, diakses 29 Okt. 2026.
[34] J. Lienig dan H. Bruemmer, Fundamentals of Electronic Systems Design. Cham: Springer, 2017, §2.3.5–2.3.6.
[35] Tim Pengajar EL4090, “Desain sistem B300-A: konsep, arsitektur, dekomposisi,” bahan kuliah EL4090, STEI ITB, 2026.
[36] Tim Pengajar EL4090, “Desain sistem B300-B: model tingkah laku dan jadwal,” bahan kuliah EL4090, STEI ITB, 2026.
[37] Sirkuitku, “Layanan cetak PCB: FR4 full masking Rp1.200/cm²,” sirkuitku.com, diakses 29 Okt. 2026.
[38] Tokoteknologi, katalog komponen elektronik, tokoteknologi.com, diakses 29 Okt. 2026.
[39] CNC Store Bandung, katalog ESP32-DevKitC V4 WROOM-32D (Rp81.500) dan perlengkapan solder, tokopedia.com/cncstorebandung, diakses 15 Des. 2026.
[40] Supreme ID, “0.96 inch 7-pin IIC/SPI OLED display 128x64,” tokopedia.com/supreme, diakses 15 Des. 2026.
[41] Eltech Online, “USB logic analyzer 24 MHz 8 ch,” tokopedia.com/eltech-online, diakses 15 Des. 2026.
[42] Tim TA TA2627.01.038, model kilang v10 (model/v10/results), repositori proyek github.com/sundaysiagian/830102726, 16 Des. 2026.

_Catatan pembicara:_ Nomor referensi sama di semua slide.