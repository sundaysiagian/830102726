# Verifikasi model dan perpindahan basis

> **Catatan 15 Des 2026.** Angka di halaman ini berasal dari build sebelum koreksi rezim fasa SR (optimum lama 142,597 MW; 18.621,97 USD/jam). Metode dan struktur tetap berlaku. Angka yang berlaku ada di [STATUS.md](../STATUS.md) dan `results/*.json` (optimum terkoreksi 139,819 MW; 18.259,21 USD/jam).

Nomor rujukan mengikuti [daftar sumber](../REPORT-handover.md). Angka pembanding adalah masukan literatur. Semua kolom hasil berasal dari berkas yang ditautkan. Keputusan penerimaan mempertimbangkan neraca, fasa, beda suhu dan kendala aktif sekaligus.

## Siklus dua tingkat Verheyleweghen

Selesaikan neraca dari titik nominal, kemudian optimalkan fungsi ekonomi dan COP secara terpisah. Satuan Q dan daya mengikuti model tesis. Selisih bertanda adalah hasil dikurangi tesis. COP = (Q₁ + Q₂)/(PTH₁ + PTH₂). Data berasal dari [hasil VH](../results/vh2015.json), bagian difference, dan [37].

|Kriteria|Besaran|Hasil|Tesis|Selisih|
|---|---|---:|---:|---:|
|Ekonomi|Q₁|1044,18377|1044,2|−0,01623|
|Ekonomi|Q₂|74,47466|74,5|−0,02534|
|Ekonomi|PTH₁|288,48673|288,5|−0,01327|
|Ekonomi|PTH₂|545,16954|545,2|−0,03046|
|Ekonomi|COP|1,341870|1,342|−0,000130|
|COP maksimum|Q₁|524,76088|524,8|−0,03912|
|COP maksimum|Q₂|89,83750|89,8|+0,03750|
|COP maksimum|PTH₁|134,02565|134,0|+0,02565|
|COP maksimum|PTH₂|243,25009|243,3|−0,04991|
|COP maksimum|COP|1,629043|1,629|+0,000043|

Batas FCP3 aktif pada optimum ekonomi. Pada COP maksimum, N, XV1 dan FCP3 aktif. Hasil sesuai pembulatan tesis. Uji ini memverifikasi metode penyelesaian siklus dua tingkat. Kesamaan tersebut belum memverifikasi sifat termodinamika MFC.

## Uji Jensen dan Skogestad

Gunakan SRK, 1 kmol/s NG pada 61,5 bar(a), 11 °C dan ηs = 0,90 [1]. Urutan komponen N₂, C1, C2, C3. Komposisi mol NG adalah 0,0275/0,888/0,057/0,0275. PR memakai 0/0/0,377/0,623, LR memakai 0/0,0402/0,8296/0,1302 dan SR memakai 0,0455/0,5299/0,4245/0 yang dinormalisasi. Suhu antara 255,9/221,7/196,1 K. PR beroperasi pada 15,03/6,45/2 bar(a), LR pada 20,58/2 dan SR pada 56,99/28,38/2 [1, Tabel 1]. Target daya 10,896 MW dengan himpunan aktif A dijelaskan di bawah.

|Uji dan data|MW|Selisih relatif|Keputusan|
|---|---:|---:|---|
|[Titik publikasi](../results/continuation.json), baris J&S|10,55099|−3,17%|Tolak. prLiq dua fasa. ΔT minimum LCHX −2,226 K dan SCHX −0,261 K.|
|[BASE terdahulu](../results/site_base.json)|10,86042|−0,33%|Bukan reproduksi ketat. Tng3 = −74,9 °C. LR memakai 0/0,045/0,860/0,095 dan SR 0,062/0,506/0,432/0.|
|[Optimasi dengan batas konduktansi pengganti](../results/js_restore.json)|10,79605|−0,92%|Tolak meskipun daya masuk toleransi. Ada enam kesalahan fasa dan suhu bersilangan di SCHX. Hanya Pl LR yang aktif pada batas bawah.|
|[A dipaksakan, cabang fasa diperbarui](../results/js_active_test.json), percobaan kedua|11,17054|+2,52%|Tolak. ΔT minimum hasil hitung ulang 0,002 K di bawah syarat uji 0,2 K. Ada pula batas tambahan pada Ph SR, UA, fasa dan kondensasi.|

Selisih terbesar berasal dari tingkat HP PR. Bandingkan daya per tingkat sebelum mengubah model sifat.

|Daya poros, MW|Perhitungan, continuation[0].W|Tabel 1 [1]|
|---|---:|---:|
|PR LP|1,26244|1,2565|
|PR HP setelah pencampuran|2,38179|2,644|
|LR|2,12076|2,128|
|SR tingkat pertama|3,70852|3,780|
|SR tingkat kedua|1,07748|1,086|

Ada pula perbedaan kondisi batas. Empat penurunan 0,5 bar pada sisi panas dari 61,5 bar memberi ng4 pada 59,5 bar(a) dalam perhitungan, sedangkan [1, §2] menetapkan produk pada 55,1 bar(a). Selisih 4,4 bar belum dialokasikan. Verifikasi lokasi batas produk dan entalpi sebelum serta setelah katup akhir. Periksa juga apakah SH MP berlaku pada prMPv atau pada campuran prMix. Jangan menambahkan penurunan tekanan fiktif untuk menyamakan daya.

Pada uji pemulihan, UA dari BASE dipakai sebagai pengganti geometri yang belum diketahui [ASUMSI]. Periksa konstanta interaksi, basis entalpi, tekanan sepanjang penukar dan data geometri sebelum mengubah parameter. Mengubah komposisi agar angka daya cocok akan menghilangkan nilai uji acuan.

## Perpindahan bertahap ke Hammerfest

A mencakup empat superheat 10 K, empat keluaran pendingin pada batas pendinginan, tiga Pl = 2 bar dan Tng4 = −155 °C [1]. B mencakup semua anggota A kecuali tiga Pl. Pada baris perhitungan ulang, suhu keluaran pendingin mengikuti basis yang sedang diuji. A dan B adalah kondisi yang **diberikan**. DOF nol berarti seluruh spesifikasi operasi ditahan untuk mengisolasi pengaruh perubahan. Hanya dua baris terakhir merupakan optimasi operasi dengan batas UA. Nilai negatif ΔT menandakan persilangan suhu.

|Perubahan berurutan|MW poros|ΔT terkecil, K|Batas yang mengikat atau dipaksakan|DOF bebas|
|---|---:|---:|---|---:|
|SRK, J&S|10,551|−2,226|A, PR belum cair|0|
|SRK menjadi PR|10,237|−1,863|A|0|
|Laju dan komposisi J03|—|—|Gagal, F.pr1 = −383.791 mol/s|0|
|Pemulihan Ph PR ke 26 bar [ASUMSI]|162,523|4,481|A|0|
|Pisahkan NGPC dan RPC|162,523|4,481|A|0|
|Tekanan dan suhu basis J03|144,609|−7,562|B, PR dua fasa|0|
|ηs 0,90 menjadi 0,82|158,948|−7,562|B, PR dua fasa|0|
|Pemulihan P dan T untuk penentuan UA [ASUMSI]|157,089|3,459|B|0|
|Mode I, batas UA tetap|142,597|3,347|C|3|
|Mode II, umpan bebas|157,140|3,592|C tanpa SH SR, ditambah motor SR|4|

C terdiri atas Tng4, empat SH, motor PR dan LR, kondensasi PR, empat UA (NGPC-MP, NGPC-LP, LCHX, SCHX) serta batas bawah fraksi uap sr3. Batas sr3 berasal dari cabang fasa numerik. Bacaan DOF lokal bergantung pada batas tersebut. Dengan suhu ujung bersama dan aliran yang dihitung dari neraca, pemisahan core tidak mengubah daya sampai diberlakukan batas perpindahan panas terpisah. Sumber hasil adalah [tahapan](../results/continuation.json), [UA](../results/area.json), [I](../results/mode_I.json) dan [II](../results/mode_II.json). Rangkaian memuat titik gagal dan pemulihan sehingga belum menjadi kelanjutan optimum layak pada setiap langkah.

## Penyamaan basis

Gunakan 627.101 kg/jam [2] dan susunan massa empat komponen NG 3/90/5/2, PR 0/0/65/35, LR 0/5/90/5, SR 10/50/40/0 [2, E.1, proyeksi empat komponen dan pengabaian jejak merupakan ASUMSI]. Fraksi mol dihitung dengan membagi masing-masing massa dengan massa molar [38] lalu menormalisasi. Gas masuk penukar pada 62 bar(a), 12 °C. Titik J03 dalam tahapan memakai −21/−53/−80/−155 °C, PR 21/8,7/3,3 bar, LR 20/4 bar dan SR 38/15/3 bar [2,5,39, ASUMSI untuk nilai penghubung]. Titik pemulihan terdapat pada area.seed.point. Angka tersebut dipakai untuk menguji model, bukan sebagai rekomendasi operasi.

|ηs, P dan T tetap|MW poros|MWe motor PR / LR / SR|Implikasi|
|---|---:|---|---|
|0,75 [2]|156,317|71,491 / 34,987 / 54,675|PR dan LR melampaui rating|
|0,82 [ASUMSI, 39]|142,597|65,000 / 32,000 / 50,007|PR dan LR tepat di batas dalam toleransi|
|0,90 [1]|129,593|58,884 / 29,156 / 45,562|Ada cadangan pada ketiga motor|

Sumber perhitungan adalah mode_I.sensitivity. Pilih 0,82 sementara agar konsisten dengan analisis v0.9 dan berada di antara dua basis literatur. Kedekatan daya pada 0,90 dengan 127 MW tidak membuktikan efisiensi lapangan. OGJ [5] mencantumkan 127 MW untuk 4,3 juta ton/tahun. Pada 8.760 jam/tahun [ASUMSI operasi penuh], itu setara 258,73 kWh/t. Model menghasilkan 227,39 kWh/t umpan dan 5,493 juta ton/tahun sebelum penghilangan N₂. Pada hasil massa 100% [ASUMSI pembanding], 4,3 juta ton memerlukan 6.857 jam. ST02 [3] mencantumkan beban 57/32/55 MW, sedangkan B07 [4] memberi rating motor 65/32/65 MWe. Jangan membandingkan daya poros dengan rating listrik tanpa efisiensi motor. Lihat mode_I.compare.

v0.9 [39] memberi 125,84 MW neto dan 123,78 MW ketika tekanan PR dilepas. Ada potongan scrub, pemulihan 0,61 MW, area tetap sebagai persamaan, dan SH MP 2 K. Di sini ketiga tekanan tinggi dan suhu antara dilepas, SH minimum 10 K dan bypass expander dipakai. Selisih total tidak dapat dibebankan kepada satu perubahan saja.

## Koreksi dokumen peralatan 1–5

|Peralatan [41]|Angka atau batas yang dipertahankan|Penggantian untuk basis terpadu|
|---|---|---|
|1, pendingin umpan|627.101 kg/jam dan 12 °C di keluaran nominal|Gunakan 62 bar(a) di feed. Hitung ulang duty dan biaya pompa jika suhu masuk berubah. Optimum T_so lama hanya berlaku pada model peralatan 1.|
|2, NG1A (digabung dengan 3)|Dua tekanan PR dan dua kelompok core|Ganti −21/−53 °C dengan −22,512/−55,493 °C. Gunakan 7,767 dan 2,472 bar(a) pada uap balik.|
|3, NG1B (digabung dengan 2)|Kanal LR, SR dan PR|Dokumen 02 mencakup kedua tingkat [41]. Gunakan RPC-MP dan RPC-LP 126,092 dan 68,787 MW. Hindari penjumlahan dua kali dengan peralatan 2.|
|4, NG2|LCHX dengan tiga aliran tube|Ganti SR sekitar 464 t/jam menjadi 491,581 t/jam. LR 591,413 t/jam. Suhu ng3 −83,168 °C. Duty 82,880 MW.|
|5, NG3|SCHX dan produk −155 °C|Ganti SR sekitar 632 t/jam menjadi 491,581 t/jam. Tekanan isap SR 2,275 bar(a), duty 80,593 MW. Verifikasi ulang batas volumetrik, SOC dan penyetelan.|

Angka pengganti berasal dari mode_I bagian F, Q, P, Tng dan z dengan massa molar [38]. Peralatan yang memakai ηs lain perlu menghitung kembali daya dan sensitivitas dengan 0,82 [ASUMSI]. Opsi B [41] menutup NG2 dan NG3 dengan satu laju SR. Batas volumetrik kompresor lama belum tersertifikasi pada basis baru.
