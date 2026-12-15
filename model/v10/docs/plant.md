# Sistem 25 · Likuefaksi dan pengendalian terpadu

> **Catatan 15 Des 2026.** Angka di halaman ini berasal dari build sebelum koreksi rezim fasa SR (optimum lama 142,597 MW; 18.621,97 USD/jam). Metode dan struktur tetap berlaku. Angka yang berlaku ada di [STATUS.md](../STATUS.md) dan `results/*.json` (optimum terkoreksi 139,819 MW; 18.259,21 USD/jam).

**Tujuan studi** ialah menghasilkan LNG bertekanan tinggi pada −155 °C dengan biaya bahan bakar dan emisi serendah mungkin serta menentukan kapan laju produksi dapat dinaikkan. Hasil berikut bersyarat pada komposisi, kapasitas dan cabang fasa yang diuji. [Verifikasi acuan](benchmark.md) belum memenuhi seluruh syarat. Nomor sumber merujuk ke [laporan](../REPORT-handover.md).

## 1. Masukan

Gas alam masuk bagian kriogenik setelah pendingin umpan pada 12 °C, 62 bar(a) dan 627.101 kg/jam atau 10.327,526 mol/s [2, hasil konversi pada mode_I.point.ng]. Suhu masuk air laut nominal 6 °C [ASUMSI titik tengah rentang 3–9 °C, 22]. Komposisi mengikuti [basis bersama](benchmark.md). Dalam operasi nominal setiap loop tertutup dan rasio make-up nol [36, ASUMSI tanpa kehilangan].

## 2. Keluaran dan padanan nama

|Nama gambar [36]|Nama perhitungan|T, °C|P, bar(a)|Fasa nominal|
|---|---|---:|---:|---|
|feed|Tng[0], Tin|12,000|62,0|V|
|ng1 setelah NGPC-MP|Tng1|−22,512|61,5|V|
|ng2 menuju NG2|Tng2|−55,493|61,0|V, fluida rapat|
|ng3 menuju NG3|Tng3|−83,168|60,5|L|
|ng4, lng|Tng4|−155,000|60,0|L dengan N₂|

Sumber [mode I](../results/mode_I.json), streams. NG2 dan NG3 merujuk ke LCHX dan SCHX. NGPC-MP/LP serta RPC-MP/LP adalah sisi gas dan refrigeran precooler pada dua tekanan. Nama pr1 dan pr2 pada F adalah laju balik MP dan LP. PR1 adalah kompresi LP, PR2 adalah kompresi setelah mixPR. Jangan memasangkan angka indeks laju dan tingkat kompresi secara langsung. LR.T2 dan SR1.T2 adalah suhu lrDis dan srDis1. pr.Ph, lr.Ph dan sr.Ph adalah tekanan keluar tingkat terakhir. TswOut adalah suhu keluar refrigeran pada pendingin air laut. Air laut masuk pada suhu enam kelvin lebih rendah [ASUMSI]. Scrub, pemisahan N₂, end flash dan tangki berada di luar neraca.

## 3. Model

Keadaan tunak dihitung serentak melalui persamaan jumlah mol, neraca energi, kesamaan fugasitas fasa, persamaan kubik Peng–Robinson dan penjumlahan fraksi mol. Pada katup berlaku h keluar = h masuk. Kompresor memenuhi s₂s = s₁ dan ηs(h₂−h₁) = h₂s−h₁. Untuk setiap core, Σ F panas Δh panas = Q = F dingin Δh dingin. Satu variabel F.sr memasuki neraca LCHX dan SCHX [41, opsi B]. Nilai 6.559,75 mol/s setara 491,581 t/jam. Laju LR sebesar 5.615,42 mol/s atau 591,413 t/jam.

Kebutuhan UA dihitung dari jumlah ΔQ/ΔT_lm menggunakan pendekatan Chen pada delapan interval beban sama [ASUMSI diskretisasi]. Masing-masing kebutuhan dibatasi 1,08 kali nilai pada titik pemulihan [ASUMSI cadangan]. Ini mengizinkan sebagian konduktansi tidak terpakai. Persamaan area fisik, kapasitas air dan distribusi aliran aktual masih diperlukan. Profil fasa dan daya diperiksa lagi dengan perhitungan aliran berurutan yang memakai konstanta sifat sama. [Neraca](../results/verification.json) memberi panas ke air laut 273,543 MW dan residu energi 0,000227 MW untuk batas setelah pendingin umpan.

[Uji GERG-2008](../results/gerg.json) menyelesaikan 32 titik P–T. Beda entalpi feed ke ng4 ialah 12.679,39 J/mol menurut PR dan 12.792,78 J/mol menurut GERG. Pada prLiq ke prSub1 hasilnya 3.600,24 dan 3.415,78 J/mol. Perbandingan memakai selisih entalpi untuk menghilangkan acuan nol. Belum ada optimasi ulang seluruh sistem pada GERG. Uji SRK disajikan di [dokumen acuan](benchmark.md).

## 4. Gangguan

Uji perubahan laju feed ±3%, suhu laut ±3 K, suhu setelah pendingin umpan ±2 K dan perubahan fraksi mol N₂ ±0,002 yang berlawanan dengan C1 [22, ASUMSI rentang lokal pada laporan]. Suhu air laut tidak dimanipulasi. Perubahan suhu gas sebelum pendingin memerlukan model peralatan 1 yang terpisah.

## 5. Variabel manipulasi dan derajat kebebasan

|Kelompok|Jumlah menurut [1]|Implementasi dalam model terpadu|
|---|---:|---|
|Daya atau kecepatan|5|PR1, PR2, LR, SR1, SR2. Tekanan dan neraca menentukan daya. Gunakan daya atau kecepatan sebagai aktuator, jangan hitung keduanya.|
|Choke dan katup level|4|lvMP, lvLP, jtLR, jtSR. Laju cabang mengikuti neraca. Kendali level dan SH pada katup yang sama memerlukan pemilih atau aktuator tambahan.|
|Aliran air laut|4|swPR, swLR, swSRic, swSRac. Empat keluaran ditetapkan pada pendinginan maksimum pendekatan tetap. Posisi katup, pompa, dan aliran belum dihitung.|
|Feed|1|Diberikan pada mode I, bebas pada mode II. Katup air pendingin feed di luar batas perhitungan.|
|Komposisi|9|Tiga koordinat per campuran empat komponen menurut [1]. Ditetapkan dalam operasi. Komponen nol juga memperkecil ruang perubahan fisik.|
|Inventori aktif|3|Ph PR, LR dan SR sebagai koordinat pengganti [20]. Hubungan dengan massa inventori belum teridentifikasi.|
|rv-1, rv-2, rv-27|0 tambahan|Realisasi usulan penggantian komponen. Ketiganya tertutup dalam kasus dasar.|
|Katup level tambahan dan bypass expander|0 tambahan|Keseimbangan inventori menghabiskan aksi level. Bypass dipilih tetap. Tidak ada optimasi terpisah untuk katup yang belum terpetakan.|

Jensen [42, §8.3.5] membedakan 13 masukan aktual dan 24 DOF potensial untuk contoh MFC tiga komponen per siklus. Perbedaan itu terkait bypass, kejenuhan dan komposisi tetap. Untuk studi ini gunakan perumusan empat komponen pada [1] dan [42, Lampiran A]. Jangan menganggap adanya tangki yang memungkinkan perubahan inventori tanpa verifikasi sambungan.

Acuan mempunyai 26 MV, 12 batas aktif, satu feed tetap dan sembilan koordinat komposisi tetap. Empat DOF tersisa adalah tiga suhu NG antara dan Pm SR [1]. Dalam model ini 26−1−9−4 = 12 sebelum spesifikasi tambahan. Representasi perhitungan melepaskan empat kebutuhan UA core yang biasanya ditetapkan sebagai persamaan dalam model gabungan. Secara langsung terdapat 16 koordinat yaitu empat suhu NG, delapan tekanan dan empat SH. Dua pembagian laju tambahan ditentukan oleh neraca core terpisah. [Daftar batas](../results/constraints.json) memberi 791 variabel dan 775 baris tetap atau persamaan. Pada titik nominal 13 batas lokal tambahan memberi 3 DOF. Mode II menambah satu DOF. Derajat kebebasan ini berlaku pada cabang fasa yang sedang dipakai.

## 6. Variabel terkendali

Prioritaskan level, gas isap kering, batas motor dan suhu produk. Ukur SH dari suhu isap dikurangi suhu embun pada P dan komposisi yang sama. Perbarui suhu embun bila komposisi berubah. Batas minimum tekanan dijaga sebagai pembatas ketika aktif. Saat tidak aktif, tekanan boleh bergerak. Usulan pasangan dan hasil uji terdapat pada langkah 12. [FF-1/2/3](ratio.md) bekerja pada make-up. Feedforward sirkulasi terhadap feed melengkapi pengendali suhu di lapisan regulasi.

## 7. Fungsi tujuan

Karena laju SR memengaruhi kedua SWHE dan beban PR, seluruh kerja kompresi masuk satu fungsi tujuan. Jangan menambah biaya unit lama yang sudah memuat beban hilir. Daya jaringan daratan nol [40].

$$
P_e=\frac{\sum W_{poros}}{0{,}97},\qquad
Q_f=\frac{P_e}{0{,}42}\frac{3{,}6}{1{,}05505585262}\,1{,}109,\qquad
E_{CO₂}=0{,}05306Q_f .
$$

W dalam MW, P_e dalam MWe, Q_f dalam MMBtu HHV/jam dan E dalam ton CO₂/jam. Faktor 3,6 mengubah MWh menjadi GJ dan 1,05505585262 menyatakan GJ per MMBtu. Efisiensi motor [41, ASUMSI], efisiensi GT berbasis LHV [23, ASUMSI], rasio HHV/LHV [35] dan faktor emisi [24] berlaku untuk titik studi. J_I = 9 Q_f + (86,69 × 1,10) E_CO₂. Asumsi pajak tambahan nol hanya berlaku untuk kategori ETS yang sesuai [25,35]. Harga EUA merupakan skenario proyek.

J_II = J_I − 9 E_LNG dengan E_LNG = 0,0036 F_feed Σ zᵢ HHVᵢ / 1,05505585262 dalam MMBtu/jam. HHV molar dalam kJ/mol [38]. Harga produk 9 USD/MMBtu [ASUMSI paritas] mengutamakan kenaikan produksi. Mode II merupakan maksimum ekonomi bersyarat. Produk kotor HP dipakai tanpa koreksi kehilangan hilir. Nilai J negatif menunjukkan kredit produk melebihi biaya yang dihitung di batas ini.

## 8. Kendala

|Kode|Batas|Keadaan mode I|
|---|---|---|
|C1|Motor PR/LR/SR ≤ 65/32/65 MWe [4]|PR dan LR aktif, SR 50,007 MWe|
|C2|UA perlu ≤ UA tersedia [ASUMSI, area.json]|NGPC-MP, NGPC-LP, LCHX dan SCHX aktif. RPC-MP dan RPC-LP longgar.|
|C3|SH ≥ 10 K dan Tng4 ≤ −155 °C [1]|Kelima batas aktif|
|C4|ΔT ≥ 2 K di seluruh simpul [21, ASUMSI]|Longgar. Minimum profil ulang 3,347 K di SCHX.|
|C5|Pl ≥ 2 bar [1], kotak tekanan 2–60 bar dan kondensasi PR [ASUMSI]|pr.cond aktif. Pl LR 2,00355 bar sangat dekat dengan batas.|
|C6|Validitas fasa, urutan suhu dan tekanan, arah kalor, laju positif, batas numerik|Fraksi uap sr3 mencapai nol. Ini batas representasi fasa dan tidak dapat digunakan sebagai setpoint perangkat keras.|

Batas tingkat kompresi minimum 1 bar [ASUMSI numerik] termasuk C6. Seluruh 1.360 baris batas skalar, termasuk variabel internal, tercatat pada constraints.json. Periksa nilai aktual masing-masing melalui nama dan indeks. Keadaan nominal SR berada pada batas cair jenuh di sr3. Penggantian cabang fasa dapat mengubah jumlah DOF dan sensitivitas.

## 9. Kontur biaya dan batas operasi

![Dua suhu keluaran kompresor](../figures/plant.png)

![Suhu keluaran SR dan laju balik PR LP](../figures/prflow.png)

Kontur menggunakan dua dari tiga koordinat lokal. Koordinat ketiga dipertahankan pada nilai nominal. Neraca nonlinear dan spesifikasi aktif diselesaikan kembali pada setiap titik. Garis berwarna menunjukkan batas yang melintasi bidang. Garis bertumpuk dapat memiliki lokasi sama. Di kanan, biaya ditampilkan pada irisan horizontal beserta status terburuk setiap kelompok. Hijau menunjukkan kelayakan atau kelonggaran, merah pelanggaran, dan kuning kendala aktif. Batas konstan tidak mempunyai garis potong tersendiri. [Data grid](../results/slices.json) memisahkan batas yang selalu aktif, selalu longgar dan yang melintasi bidang. Grid menguji kelayakan persamaan lokal, tanpa memilih ulang cabang fasa di seluruh titik.

## 10. Optimasi

|Besaran|Mode I|Mode II|
|---|---:|---:|
|Feed, t/jam|627,101|665,490|
|Ph / Pm / Pl PR, bar(a)|23,979 / 7,767 / 2,472|23,979 / 8,228 / 2,773|
|Ph / Pl LR, bar(a)|18,674 / 2,004|19,961 / 2,320|
|Ph / Pm / Pl SR, bar(a)|43,720 / 26,554 / 2,275|47,928 / 26,497 / 2,251|
|Daya poros, MW|142,597|157,140|
|Daya listrik, MWe|147,007|162,000|
|Bahan bakar, MMBtu/jam|1.324,488|1.459,568|
|Emisi, t/jam|70,277|77,445|
|Biaya bahan bakar + emisi, USD/jam|11.920,39 + 6.701,58|13.136,11 + 7.385,05|
|Energi produk, MMBtu/jam|31.837,41|33.786,41|
|J, USD/jam|18.621,97|−283.556,57|

Sumber [I](../results/mode_I.json), [II](../results/mode_II.json) dan [neraca](../results/verification.json). Pada mode II ketiga motor aktif dan SH SR naik menjadi 15,074 K. Kedua mode tidak memasukkan kurva kompresor.

**Uji tambahan volume isap.** Pada mode I, volume masuk PR LP, LR dan SR sebesar 42,925/47,449/43,296 m³/s. Data inlet B07 [4] adalah 36/42/42 m³/s. Nilai rancangan belum tentu merupakan batas atas. Dalam [uji terpisah](../results/volume_case.json) ketiga nilai itu dijadikan batas keras [ASUMSI konservatif]. Mode I mencapai batas iterasi sehingga kelayakannya belum terbukti. Mode II setelah pembaruan cabang fasa memberikan 10.048,08 mol/s dan 140,029 MW, dengan ketiga batas volume aktif. Laju itu lebih rendah dari umpan J03. Jangan memakai hasil mode II tanpa batas volume sebagai kapasitas terjamin.

## 11. Verifikasi dan peralihan kendala

![Hasil tiga puluh titik awal](../figures/starts.png)

Seluruh [30 titik awal](../results/starts.json) memvariasikan empat suhu dan delapan tekanan di sekitar solusi. Koordinat internal lain memakai tebakan nominal. Nilai terbaik dan optimum nominal sama dalam 0,01 USD/jam. Pada dua bidang kilang masing-masing 336 dan 441 dari 441 titik lolos. Pada lima irisan peralatan masing-masing 121 titik lolos. Pusat grid termasuk dalam pencarian. Kesamaan nilai menunjukkan konsistensi lokal. Minimum global dan cabang fasa lain belum terbukti.

![Peralihan kendala terhadap suhu dan laju](../figures/border.png)

Pada tiap suhu, laju relatif dibagi menjadi rentang 0,94–1 dan 1–1,08 [ASUMSI jendela uji]. Bila himpunan aktif pada kedua ujung berbeda, bagi rentang secara rekursif hingga lebar di bawah 0,0005. Pada 6 °C, batas Pl LR berubah di sekitar 98,29%, pergantian Pl LR dan motor PR terjadi di sekitar 99,93%, dan SH SR berubah di sekitar 101,11% [hasil biseksi](../results/borders.json). Kegagalan konvergensi pada sekitar 106,11% tidak membuktikan batas fisik. Daerah sempit dengan kedua ujung sama dapat terlewat. Hasil ini belum melacak seluruh perbatasan dua dimensi.

## 12. Pengendalian optimum mandiri

### Pasangan kendali

Hitung Λ = G ⊙ (G⁻¹)ᵀ dari respons keadaan tunak. Pertahankan empat batas UA aktif untuk menghitung matriks persegi. Hasil berikut berasal dari [matriks 12 × 12](../results/rga.json). Ph hanya koordinat pengganti inventori. Laju katup dipakai sebagai masukan karena karakteristik bukaan belum ada.

|CV|MV calon [1]|Λ|Keputusan|
|---|---|---:|---|
|SH PR MP dan LP|F.pr1 dan F.pr2|0,775 dan 0,729|Uji kendali aliran di dalam dan koreksi SH di luar. Level memiliki prioritas.|
|SH LR|F.lr lewat jtLR|0,764|Uji lanjut dengan batas motor LR.|
|SH SR|F.sr lewat jtSR|−1,995|Jangan tutup pasangan secara independen. Uji koordinasi dengan tingkat SR.|
|Tng4|Daya SR1|1,647|Calon dengan pembatas daya total SR.|
|Pl PR, LR, SR|Inventori melalui Ph|−596,922 / −60,262 / −1,258|Pengaruh silang sangat kuat. Identifikasi dinamika inventori dan lakukan pemilihan ulang.|
|Motor PR dan LR|Pembatas perintah daya total masing-masing|—|Saat batas aktif, tahan daya dan kurangi permintaan beban bila suhu produk tidak tercapai.|

Batas UA dan fraksi uap model bukan aktuator. Batas kondensasi memerlukan pemeriksaan tekanan dan subcooling terukur. Jangan memerintahkan level dan SH dari dua pengendali bebas pada satu katup. Gunakan logika pemilih, pelacakan integrator, serta penurunan beban ketika beberapa batas aktif bersamaan [ASUMSI rancangan]. [Uji dinamika](dynamics.md) hanya menguji loop terpisah.

### Kombinasi pengukuran

Pada himpunan aktif nominal, linierkan persamaan proses dan kendala aktif. Gunakan tiga koordinat bebas u = (T_srDis1, F_prLPv, T_lrDis). Bentuk G_y = ∂y/∂u, serta J_uu dan J_ud dari Hessian Lagrangian tereduksi. Sensitivitas pengukuran optimum F = G_d − G_y J_uu⁻¹ J_ud sudah mengandung skala gangguan. Untuk matriks kesalahan diagonal W_n, tetapkan A = FFᵀ + W_n W_nᵀ dan

$$
H=(G_y^T A^{-1}G_y)^{-1}G_y^T A^{-1},\qquad H(y-y_0)=0.
$$

Ini memberi HG_y = I [31]. [Data SOC](../results/soc.json) memuat urutan 17 sensor, y0, G_y, F, Hessian, matriks H lengkap dan kandidat teratas. Nilai eigen Hessian 0,000266 / 0,24265 / 2,02743 positif pada koordinat ini. Kombinasi tiga sensor tunggal terbaik adalah F.pr2, LR.T2 dan SR1.T2. Kesalahan acuan [40] ialah 1% laju, 1 K suhu, 0,2 bar sisi rendah dan 1 bar sisi tinggi atau menengah. Kasus instrumen menggunakan 0,8% laju, 0,25 atau 0,35 K, serta 0,004 atau 0,024 bar [26–29, ASUMSI rentang dan pemasangan]. Ini hanya uji sensitivitas.

Untuk gangguan ternormalisasi dengan kovarians satuan, taksiran kerugian kuadratik rata-rata adalah ½ tr(J_uu H A Hᵀ). H menghasilkan 1,499 USD/jam dibanding 22,428 USD/jam untuk tiga sensor tunggal. Nilai terburuk pada bola satuan masing-masing 1,076 dan 16,279 USD/jam. Kovarians satuan dan bola satuan mendefinisikan himpunan berbeda. Kesalahan serentak bertanda ± pada semua kanal tidak dibatasi bola satuan.

### Validasi nonlinear

Gunakan titik nominal, delapan ujung sumbu, enam belas sudut dan delapan gangguan kecil pada 2% skala sumbu [ASUMSI pengujian]. Setiap pembanding dihitung ulang dengan optimasi. Kebijakan tetap diselesaikan dengan neraca dan persamaan setpoint, tanpa optimasi ekonomi tersisa. Hanya 28 dari 33 acuan lolos pemeriksaan. Biaya dibandingkan bila kedua solusi layak dan konsisten dengan profil fasa.

|Kebijakan|Dibandingkan / 33|Tidak lolos|Rata-rata bersyarat, USD/jam|Maksimum teramati, USD/jam|
|---|---:|---:|---:|---:|
|H tanpa galat|17|16|10,76|138,05|
|Tiga CV tunggal tanpa galat|13|20|31,23|183,36|
|H dengan galat acuan|14|19|13,46|132,37|
|H dengan galat instrumen|18|15|17,44|136,03|
|H dengan cadangan|15|18|40,60|84,29|

![Kerugian bersyarat](../figures/soc.png)

Cadangan menurunkan batas PR dan LR masing-masing 0,1 MWe dan target Tng4 sebesar 0,1 K [ASUMSI]. Maksimum teramati turun, tetapi himpunan kasus yang lolos berubah. Jangan menganggap kasus gagal memiliki kerugian nol. Pada uji kecil dengan kenaikan feed 6,197 mol/s dan galat acuan, prediksi 1,258 USD/jam dibanding 1,260 USD/jam nonlinear [verification.benchmark_small]. Pada skala penuh, Pl LR dilanggar pada 13 pengujian kebijakan acuan. Pengendalian kombinasi tetap belum dapat menggantikan optimasi pengawas. Pertahankan optimasi untuk perpindahan daerah, lakukan validasi ulang saat cabang fasa berganti, dan batasi setpoint berdasarkan kelayakan peralatan.

## Ringkasan angka dan asumsi

|No|Besaran|Nilai|Status|Sumber|
|---|---|---|---|---|
|1|Produk Sistem 25|−155 °C, masih mengandung N₂|Terkonfirmasi|[36], spesifikasi|
|2|Umpan nominal|627,101 t/jam|Sebagian|[2], verification.json|
|3|Sirkulasi SR bersama|491,581 t/jam|Sebagian|verification.json, opsi B|
|4|Daya dan biaya mode I|142,597 MW, 18.621,97 USD/jam|Sebagian|mode_I.json|
|5|Efisiensi kompresor|0,82 [ASUMSI] untuk perbandingan|Belum|[39], benchmark.md|
|6|Konduktansi terpasang|1,08 kali titik pemulihan [ASUMSI] untuk uji cadangan|Belum|area.json|
|7|SOC dengan galat acuan|14 dari 33 kasus terbandingkan|Sebagian|soc.json|
|8|Batas volume aktual|Belum tersedia|Belum|[4], volume_case.json|
