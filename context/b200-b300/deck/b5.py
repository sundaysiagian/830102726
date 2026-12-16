S = []

S.append(dict(sid='konsep', tab='Konsep', num='B300 2.1', label='Pilihan Sistem',
              title='Tiga konsep arsitektur di atas tingkat 0 yang sama', src='Sumber: [4], [7], [14]', body='''
<p class="tx" style="font-size:24px">Produk menerima pengukuran proses, menghitung setpoint ekonomis untuk lapisan dasar, menjaga batas proses, dan dapat diambil alih operator. Diagram ini sekaligus menjadi DFD tingkat 0; masukan dan luarannya dipertahankan di setiap tingkat dekomposisi [7].</p>
<img class="fig" src="/_blob/b9a99eac51980d390aa484933f54675a" alt="Diagram blok tingkat 0: masukan dan luaran pengendali lapisan setpoint" style="width:1600px;height:492px;margin-top:10px">
<div class="row" style="gap:24px;margin-top:10px">
<div class="cell b" style="width:557px;box-sizing:border-box"><p class="code b">K-A</p><p class="ct" style="width:440px">Lapisan setpoint di mikrokontroler, di atas lapisan dasar yang diemulasikan. Bila gagal, lapisan dasar tetap bekerja dengan setpoint terakhir [14].</p></div>
<div class="cell m" style="width:557px;box-sizing:border-box"><p class="code m">K-B</p><p class="ct" style="width:440px">Lapisan dasar dan lapisan setpoint sama-sama berjalan di satu mikrokontroler.</p></div>
<div class="cell t" style="width:557px;box-sizing:border-box"><p class="code t">K-C</p><p class="ct" style="width:440px">Soft-PLC IEC 61131-3 di komputer papan tunggal, terhubung ke model melalui Modbus TCP.</p></div>
</div>
''', notes='''
Ketiga konsep memenuhi diagram tingkat 0 yang sama; yang berbeda adalah di mana lapisan dasar berjalan dan bagaimana pengendali terhubung ke model. Struktur berlapis K-A mengikuti Skogestad 2004: lapisan atas hanya memberi setpoint, sehingga kegagalannya tidak menghilangkan pengendalian dasar.
'''))

S.append(dict(sid='ahp', tab='Konsep', num='B300 2.2', label='Analisis konsep dengan AHP',
              title='Matriks keputusan: K-A terpilih', src='Sumber: [1], [3], [4], [29]', body='''
<p class="tx" style="font-size:24px">Bobot kriteria dari perbandingan berpasangan AHP [29]: λ_maks = 5,013, CR = 0,003 (&lt; 0,10); matriksnya di B300 L2. Kriteria diturunkan dari B200: C1 dari SP3 dan SP5, C2 dari SP2, SP5, dan syarat gugur N2, C3 dari SP6 dan SP8, C4 dari konstrain B100, C5 dari keterpakaian di industri.</p>
<table class="tbl" style="margin-top:16px">
<tr><th style="width:23%">Kriteria (bobot)</th><th class="c" style="width:7%">K-A</th><th class="c" style="width:7%">K-B</th><th class="c" style="width:7%">K-C</th><th style="width:56%">Alasan skor</th></tr>
<tr><td class="k">C1 Waktu (0,30)</td><td class="c">5</td><td class="c">3</td><td class="c">3</td><td>K-A: tugas kendali berprioritas tertinggi, anggaran 2,2 ms; K-B: lapisan dasar 10 Hz menambah beban; K-C: jitter Linux dan TCP</td></tr>
<tr class="z"><td class="k">C2 Kegagalan (0,30)</td><td class="c">5</td><td class="c">2</td><td class="c">4</td><td>K-A dan K-C: lapisan dasar terpisah; K-B: satu perangkat untuk kedua lapisan</td></tr>
<tr><td class="k">C3 Keterujian (0,16)</td><td class="c">4</td><td class="c">3</td><td class="c">3</td><td>UART dapat disadap penganalisis logika; Ethernet K-C sulit diukur dengan alat yang sama</td></tr>
<tr class="z"><td class="k">C4 Biaya dan waktu (0,16)</td><td class="c">4</td><td class="c">3</td><td class="c">2</td><td>K-A memakai perangkat milik tim; K-C perlu komputer papan tambahan</td></tr>
<tr><td class="k">C5 Industri (0,09)</td><td class="c">4</td><td class="c">2</td><td class="c">5</td><td>K-C memakai standar PLC; K-A meniru lapisan pengawas di atas DCS</td></tr>
<tr class="tot"><td>Total berbobot</td><td class="c">4,60</td><td class="c">2,61</td><td class="c">3,32</td><td>K-A terpilih; K-C baru unggul bila bobot C5 ≥ 0,61</td></tr>
</table>
''', notes='''
Bobot C1 dan C2 tertinggi karena keduanya menurunkan syarat gugur B100 (N2, N3). Uji kepekaan: K-C, yang paling dekat dengan praktik industri, baru menang bila bobot C5 dinaikkan sampai sekitar 0,61, hampir tujuh kali bobot AHP-nya.
'''))

S.append(dict(sid='arsitektur', tab='Konsep', num='B300 2.3', label='Sistem yang akan dikembangkan',
              title='K-A: arsitektur tingkat 1 dan tiga keputusan utama', src='Sumber: [1], [4], [32]', body='''
<div class="row" style="gap:40px;align-items:flex-start">
<img class="fig" src="/_blob/7c4cd941e1cbc0b702d980f62a21b087" alt="Diagram blok tingkat 1 konsep K-A dengan modul M1 sampai M5 dan antarmuka I1 sampai I5" style="width:920px;height:660px">
<div class="stack" style="width:760px;gap:14px">
<div class="cell b"><p class="code b">1</p><p class="ct" style="width:640px">Produk hanya berisi lapisan setpoint; proteksi dan lapisan dasar tetap independen, sesuai batas lingkup B100.</p></div>
<div class="cell b"><p class="code b">2</p><p class="ct" style="width:640px">Model kilang dan lapisan dasar berjalan di perangkat terpisah dari pengendali, sehingga jalur data di antaranya berupa kabel fisik yang dapat diukur (SP3–SP5).</p></div>
<div class="cell b"><p class="code b">3</p><p class="ct" style="width:640px">Parameter dihitung offline dan dimuat dengan pemeriksaan hash; pengendali tidak menjalankan optimasi selama operasi.</p></div>
<p class="ct">M1 menghitung parameter, M2 mewakili kilang dan lapisan dasar, M3 menjalankan F1–F5, M4 adalah papan operator, M5 penyedia daya. Operator hanya memakai M4; insinyur memakai berkas parameter dari M1.</p>
<p class="note">Jetson Orin Nano dipilih sebagai host model karena milik tim. Laptop menjadi cadangan bila uji waktu hitung minggu 17 gagal, dengan kriteria persentil ke-99 langkah model ≤ 50 ms [32].</p>
</div>
</div>
''', notes='''
Keputusan kedua adalah yang membuat SP3 sampai SP5 dapat diukur dengan jujur: data antara model dan pengendali lewat kabel UART yang bisa disadap penganalisis logika. Keputusan ketiga menjelaskan kenapa pengendali murah cukup: optimasi berat dilakukan offline di M1.
'''))

S.append(dict(sid='dekomposisi-1', tab='Desain', num='B300 3.1', label='Dekomposisi Fungsi Sistem (Tabel 2, bagian 1)',
              title='M1 dan M2: alat desain dan kilang virtual', src='Sumber: [4], [7], [12], [15], [30], [31], [35]', body='''
<p class="tx" style="font-size:24px">Desain diturunkan dari atas ke bawah: setiap modul tingkat 1 diuraikan menjadi submodul yang masing-masing memenuhi spesifikasi tertentu [7], [35].</p>
<table class="tbl" style="margin-top:14px">
<tr><th style="width:15%">Modul</th><th style="width:45%">Fungsi</th><th style="width:15%">Masukan</th><th style="width:15%">Luaran</th><th style="width:10%">SP</th></tr>
<tr><td class="k">M1 Alat desain offline</td><td>Optimasi model v10 (CasADi + IPOPT [30], [31]) per kasus D; daerah batas aktif; H_r dengan metode lokal eksak [12]; back-off = galat E2; ambang override; penalaan SIMC [15]; analisis komposisi J*(x)</td><td>Model, D, E2, batas SP2</td><td>Berkas parameter + CRC-32</td><td>SP1, SP2, SP7</td></tr>
<tr class="z"><td class="k">M2.1 Model kuasi-tunak</td><td>Tiap 100 ms: model diselesaikan dengan Newton dari titik sebelumnya, lalu lag orde satu dan tunda per besaran; neraca inventori dan komposisi tiap siklus</td><td>Setpoint lapisan dasar, gangguan d</td><td>Nilai sebenarnya x, y, z</td><td>SP1d–e, SP7, SP8a</td></tr>
<tr><td class="k">M2.2 Lapisan dasar</td><td>PI SIMC untuk 4 superheat, T_LNG, 3 tekanan. Di R1: SH1←katup pr1, SH2←pr2, SH3←lr, SH4←sr, T_LNG←daya SR1 (diagonal RGA 0,94/0,85/0,90/0,64/0,69). Rasio FF-1/2/3. Tahan setpoint bila I2 berhenti</td><td>Bingkai I2</td><td>MV model</td><td>SP5</td></tr>
<tr class="z"><td class="k">M2.3 Injeksi</td><td>Galat E1/E2 bertanda acak dengan seed; bias ±5%; bingkai hilang, rusak, terlambat</td><td>x, y, z, skenario uji</td><td>Bingkai I1</td><td>SP8</td></tr>
<tr><td class="k">M2.4 Perekam</td><td>Menyimpan nilai sebenarnya dan terukur pada 10 Hz</td><td>x, y, z</td><td>Berkas uji (I5)</td><td>SP2, SP6</td></tr>
</table>
<p class="mut" style="margin-top:12px">x: keadaan model; y: 17 pengukuran untuk kombinasi; z: 11 nilai batas. Diagonal RGA dihitung dari matriks penguatan model pada titik nominal.</p>
''', notes='''
M2 adalah kilang virtual: model persamaan yang sama dengan M1, tetapi diselesaikan cepat dengan Newton dari titik sebelumnya (rata-rata 12 ms per langkah), lalu diberi lag dan tunda per besaran dari Lampiran L3 B200. Pasangan lapisan dasar dipilih dengan RGA; semua elemen diagonal positif, terendah 0,64 untuk superheat SR.
'''))

SLIDES = S
