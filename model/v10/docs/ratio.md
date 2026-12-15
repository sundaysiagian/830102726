# Pengendalian komposisi PR, LR, dan SR

> **Catatan 15 Des 2026.** Angka di halaman ini berasal dari build sebelum koreksi rezim fasa SR (optimum lama 142,597 MW; 18.621,97 USD/jam). Metode dan struktur tetap berlaku. Angka yang berlaku ada di [STATUS.md](../STATUS.md) dan `results/*.json` (optimum terkoreksi 139,819 MW; 18.259,21 USD/jam).

**Keputusan desain.** Pertahankan FF-1, FF-2, dan FF-3 pada jalur make-up yang ditinjau [36]. Dalam perhitungan nominal, setpoint ketiganya nol. Belum ada bukti sambungan keluar yang mengimbangi make-up. Menetapkan rasio positif tetap akan menambah inventori atau mengubah komposisi. Keputusan ini berlaku untuk batas sistem dan komposisi dalam [hasil neraca](../results/ratios.json). Nomor sumber merujuk ke [daftar sumber](../REPORT-handover.md).

## Pemenuhan arahan pembimbing

|Arahan [36,40]|Pelaksanaan|
|---|---|
|Sebagian feed memasok jalur likuefaksi|Ambil dari ng2 sebelum LCHX untuk LR. Ukur cabang yang diambil, jangan gunakan seluruh feed sebagai pembilang.|
|Aliran dari subcooling dan dari gas alam harus mempunyai rasio|FF-2 membandingkan laju cabang ng3 cair dengan sirkulasi SR. FF-1 menggunakan sirkulasi LR.|
|“biasanya valvenya satu flow”|FIC mengubah satu katup make-up. FT sirkulasi menyediakan sinyal wild. Tidak ada katup kedua untuk memaksakan rasio.|
|“from system 27”|Pertahankan warna tersendiri dan label sumber tersebut. Vektor N₂/C1/C2/C3 adalah 0/0,913/0,059/0,028. Fluida ini kaya metana.|
|Rasio mengatur komposisi|Uji jumlah komponen yang benar-benar dapat dikendalikan dengan satu sumber. Analisis di bawah menunjukkan keterbatasannya.|
|“Betul, kita perlu identifikasi outletnya.”|Periksa kedua fasa semua drum yang relevan dan tujuan aktualnya. Status outlet eksternal masih belum terkonfirmasi.|
|“ada yg designnya yg dijaga 50-50”|Bedakan fraksi pada campuran akhir dan fraksi pembagian di tee. Uji pertama memakai rasio satu.|

## Definisi stasiun

Rᵢ = mᵢ/Fᵢ pada basis molar. Setpoint FIC cabang adalah mᵢ,sp = Rᵢ,sp Fᵢ,ukur. Jika FT membaca massa, gunakan mᵢ,sp dalam kg/s = Rᵢ,sp × Fᵢ,kg/s × MW sumber / MW sirkulasi. Fraksi mol berasal dari GC dan harus mempunyai cap waktu yang berlaku. Gunakan total sirkulasi PR sebelum pembagian cabang. Tag berasal dari [36]. Pemasangan FT di bawah merupakan usulan [ASUMSI] agar sensor tidak berada pada aliran dua fasa.

|Stasiun dan katup|FT wild, fasa nominal dan laju mol/s|FT terkontrol sebelum katup, T dan P nominal|Sumber setpoint luar dan tujuan|
|---|---|---|---|
|FF-1 · rv-1|lrRet setelah sdLR, V, 5.615,42|ng2, −55,49 °C, 61,00 bar(a), satu fasa rapat, label V|Estimasi defisit inventori LR dan batas komponen N₂ dari GC. Tujuan proses adalah LR di LCHX.|
|FF-2 · rv-2|srRet setelah sdSR, V, 6.559,75|ng3, −83,17 °C, 60,50 bar(a), L|Defisit SR dan batas C3 dari GC. Tujuan proses adalah SR di SCHX.|
|FF-3 · rv-27|prDis sebelum swPR, V, 15.645,49|“from System 27”, P dan T aktual belum diketahui. Contoh 10 bar(a), −155 °C [ASUMSI] menghasilkan L.|Defisit PR dari inventori termasuk acc, dengan batas C1 dari GC. Lokasi sambungan fisik belum tersedia.|

Sumber numerik adalah [mode I](../results/mode_I.json), bagian streams, F dan point, serta sizing tiap FF. Label V pada ng2 mengikuti akar persamaan keadaan. Periksa daerah dekat kritis dan perubahan fasa di meter pada seluruh beban. Penempatan cabang harus menghasilkan panjang lurus, tekanan dan penurunan tekanan yang sesuai dengan meter. FT cair dapat memakai Coriolis [27]. Pada gas gunakan FT terkompensasi P, T dan komposisi [29]. Kinerja terpasang harus diuji.

## Neraca dan batas kendali

Untuk inventori M mol dengan komposisi rata-rata x, sumber z, pengeluaran b berkomposisi y dan make-up m, berlaku

$$
\dot M=m-b,\qquad \frac{d(Mx_i)}{dt}=m z_i-b y_i .
$$

Sirkulasi internal saling meniadakan. Pada keadaan tunak, m = b dan untuk m positif harus berlaku z = y pada setiap komponen. Tanpa pengeluaran, M meningkat. Dengan pengeluaran representatif y = x dan inventori tetap,

$$
x(t)=z+(x(0)-z)\exp[-R F t/M].
$$

Untuk R positif, x tunak menuju z. Turunan x tunak terhadap R sama dengan nol. Rasio menentukan waktu perubahan M/(RF). Untuk R nol, komposisi awal bertahan. Jika hanya satu fasa dikeluarkan, perlu ditentukan x yang menghasilkan y(x,P,T) = z. Tidak ada jaminan solusi tersebut berada pada komposisi target. Pengukuran GC sirkulasi belum tentu mewakili inventori total [16].

|Loop|x awal, N₂/C1/C2/C3 dalam mol/mol|x jangka panjang jika y = x dan R positif|Komponen yang menghalangi|
|---|---|---|---|
|LR|0 / 0,09118 / 0,87565 / 0,03317|0,01806 / 0,94624 / 0,02805 / 0,00765|N₂ masuk ke target tanpa N₂|
|SR|0,07431 / 0,64878 / 0,27691 / 0|sama dengan sumber ng2 karena tidak ada pemisahan NG di antara kedua titik|C3 masuk ke target tanpa C3|
|PR|0 / 0 / 0,73143 / 0,26857|0 / 0,913 / 0,059 / 0,028|C1 masuk ke target tanpa C1|

Jika sisa pengganti dipasok sebagai komponen murni dengan laju nonnegatif, bagian maksimum sumber yang diizinkan untuk mengganti kehilangan representatif ialah min(xᵢ/zᵢ) untuk zᵢ positif. Hasilnya nol pada ketiga loop. Ini konsekuensi adanya nol eksak pada komposisi model. Jejak komponen terukur atau pemisahan selektif dapat mengubah batas itu. Sembilan koordinat komposisi dalam [1] dibekukan dalam operasi. Menambah satu katup per loop tidak menyediakan sembilan arah kendali independen.

### Pemeriksaan pengeluaran

Uji R = 0,001 mol/mol dan M = 600 F [ASUMSI] memberikan skala waktu yang sama untuk membandingkan ketiga loop. Baris pertama tiap pasangan menyatakan neraca jika aliran keluar homogen. Kolom terakhir menguji pengambilan fasa dari drum yang ada pada komposisi awal. Angka merupakan jumlah nilai absolut ketidakseimbangan komponen. Nol diperlukan pada keadaan tunak.

|FF|m = b (mol/s)|Akumulasi N₂ / C1 / C2 / C3 (mol/s)|Sisa jika hanya cair / uap (mol/s)|
|---|---:|---|---|
|1|5,615|+0,101 / +4,802 / −4,760 / −0,143|sepLR 10,310 / 3,667|
|2|6,560|−0,369 / +1,951 / −1,633 / +0,050|sepSR 3,776 / 8,076|
|3|15,645|0 / +14,284 / −10,521 / −3,764|drMP dan drLP masing-masing 28,569 / 28,569|

Data lengkap ada di net_mol_s dan internal_phase_withdrawal_test. Kedua fasa sepLR dan sepSR menuju shell. Uap drMP dan drLP kembali ke kompresor, sedangkan cairannya memasok kanal PR [36]. Tidak ada yang meninggalkan batas loop. Mengambil uap flash untuk bahan bakar akan memerlukan sambungan baru, verifikasi tekanan, penerimaan komposisi dan neraca ulang. [12] menjelaskan pemulihan pada kebocoran, [33] mengirim cairan berlebih ke fraksinasi. Keduanya belum membuktikan adanya sambungan tersebut di Melkøya. Sistem 27 memisahkan N₂ [5–8]. Survei Melkøya dan Nyhamna [43] melaporkan pengeluaran N₂ ke udara dengan pengukuran laju dan analisis metana di salah satu lokasi. Penafsiran bahwa lokasi itu Melkøya merupakan inferensi berdasarkan [6–8]. Pengeluaran N₂ dari gas alam tidak menutup neraca refrigeran. Produk rendah N₂ tidak otomatis merupakan sumber C2/C3 murni.

## Pemeriksaan awal katup

Gunakan bentuk turbulen IEC 60534 menurut [30]. Gunakan Q aktual m³/jam di inlet, ρ kg/m³, tekanan absolut bar, dan Fp = 1 [ASUMSI] tanpa reducer. Untuk cairan gunakan ΔP efektif terkecil antara P₁−P₂ dan FL²(P₁−FF Pv), FF = 0,96−0,28√(Pv/Pc), Kv = Q√[(ρ/1000)/ΔP efektif]. Pv ialah tekanan bubble hasil perhitungan pada T masuk. Pc campuran didekati dengan rata-rata molar dan FL = 0,90 [ASUMSI] karena trim belum dipilih. Untuk gas gunakan x* = min[(P₁−P₂)/P₁, xT γ/1,4], Y = 1−x*/(3 xT γ/1,4), Kv = (Q/Y)√[(ρ/1000)/(P₁ x*)]. Gunakan xT = 0,70 dan γ = 1,30 [ASUMSI] untuk uji awal. Periksa ulang dengan sifat gas rapat dan karakteristik pabrikan.

|Katup|P₁ → P₂ bar(a)|Q m³/jam|ρ kg/m³|Kv pada R uji|Kondisi setelah katup|
|---|---|---:|---:|---:|---|
|rv-1|61,00 → 2,204|3,396|100,42|0,256|x = 0,964 melampaui x* = 0,650. Tercekik, flash PH memberi β = 0,984.|
|rv-2|60,50 → 2,475|1,382|288,30|0,149|ΔP batas 24,66 bar, Pv 43,80 bar. Tercekik, flashing, β = 0,601.|
|rv-27|10,00 → 2,472|1,998|497,69|0,534|ΔP batas 6,96 bar, Pv 1,54 bar. Tercekik dengan risiko kavitasi, keluaran cair pada contoh ini.|

[ASUMSI] Tekanan penerima pada contoh diambil dari lrJT, srJT dan sisi isap PR untuk menguji beda tekanan. Titik sambung belum terkonfirmasi. Jangan alirkan keluaran dua fasa langsung ke isap kompresor. Diperlukan pemisahan, verifikasi kompatibilitas termal, kapasitas penerima, aliran minimum dan maksimum, bunyi, erosi, serta konfirmasi faktor katup. Angka tabel tidak menentukan ukuran badan katup.

## Dampak terhadap daya dan alternatif

![Neraca komponen dan perubahan daya](../figures/11.png)

|R mol/mol|Daya jika hanya FF-1 berubah|Hanya FF-2|Hanya FF-3|
|---|---:|---:|---:|
|0|142,597 MW|142,597 MW|142,597 MW|
|0,0001|142,649 MW|142,612 MW|143,278 MW|
|0,001|143,120 MW|142,746 MW|148,079 MW|
|0,01|147,726 MW|144,076 MW|183,971 MW|
|1|Tidak terselesaikan|210,427 MW, pendekatan negatif|Tidak terselesaikan|

Tabel memakai drift setelah satu jam dengan P, T dan superheat tetap. Laju sirkulasi dihitung ulang. Pengaruh pengurangan feed dan entalpi make-up belum digabungkan. Semua R positif yang diuji gagal setidaknya satu pemeriksaan kapasitas, fasa kondensor, pendekatan atau penyelesaian. Nilai MW pada baris tersebut hanya menunjukkan arah sensitivitas. Waktu karakteristik pada R = 0,001 ialah 600.000 s. Tundaan transport yang dihitung dari volume pipa dibagi Q untuk FF-1/2/3 ialah 7,81/19,19/13,27 s [ASUMSI geometri pada laporan, hasil dynamics.json]. Karena penguatan komposisi tunak terhadap R nol, penyetelan PI komposisi terhadap R tidak terdefinisi pada model ini.

|Alternatif|Keuntungan|Keterbatasan dan keputusan|
|---|---|---|
|50–50 di campuran akhir, m/(F+m) = 0,5|R = 1 mudah diperiksa|Pada basis molar, cabang FF-1 dan FF-2 bersama sudah melebihi feed. Hasil tabel juga gagal. Tolak. Bila maksudnya separuh feed di tee, m = 0,5 F_feed dan R bergantung pada F loop. Neraca tunak tetap gagal.|
|Satu katup pada sumber gambar dengan koreksi inventori|Konstruksi sederhana dan mengikuti gambar|Rentang tunak yang terbukti hanya [0,0]. Perubahan inventori sesaat perlu batas komposisi, lokasi injeksi dan persetujuan operasi.|
|Penggantian sesuai komponen hilang [13,14,33,34]|Dapat memenuhi neraca komponen dan mengatasi kehilangan selektif|Perlu sumber komponen, analisis dan katup independen. Usulan pengembangan di luar gambar yang ditinjau. Direkomendasikan bila kehilangan terukur memang ada.|

**Logika usulan [ASUMSI].** Estimator inventori mengubah defisit menjadi kebutuhan penggantian lambat. GC mengizinkan hanya bagian yang memenuhi neraca komponen dan batas operasi. R_sp merupakan bagian yang diizinkan dibagi F wild. Prioritas pertama ialah batas inventori dan kekeringan isap. Bila FT wild rendah atau tidak sah, GC kedaluwarsa, beda tekanan tidak memadai, atau batas level tercapai, setpoint turun ke nol, integrator mengikuti perintah terakhir yang dibatasi, katup diperintahkan menutup dan alarm muncul. Untuk FF-1 dan FF-2 periksa juga fasa di cabang. Untuk FF-3 blokir permintaan bila mutu dan tekanan System 27 belum terverifikasi. Posisi gagal fisik perlu persetujuan kajian keselamatan. Tidak ada alasan membuka vent otomatis.

**Lapisan regulasi.** Laju feed dapat mengantisipasi beban pendinginan lewat setpoint sirkulasi LR dan SR dengan koreksi suhu dan pembatas superheat [10,11]. Fungsi ini terpisah dari FF-1/2/3. Uji interaksi pada [dokumen kilang](plant.md) membatasi penggunaan langsung pasangan tersebut.
