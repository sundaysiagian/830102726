S = []

S.append(dict(sid='definisi', tab='Spesifikasi', num='B200 2.1', label='Spesifikasi Produk: definisi bersama',
              title='Biaya operasi, kerugian, dan back-off', src='Sumber: [3], [26], [27], [31]', body='''
<div class="row" style="gap:40px">
<div class="dl" style="width:1260px;grid-template-columns:290px 1fr;row-gap:18px">
<p class="dt">Biaya operasi J</p><p class="dd" style="font-size:24px">Bahan bakar turbin gas yang membangkitkan listrik kompresor, ditambah biaya emisi CO₂-nya, dalam USD/jam, pada produksi LNG tetap. Satu MW daya poros berharga 130,59 USD/jam.</p>
<p class="dt">Biaya optimum J_opt</p><p class="dd" style="font-size:24px">Biaya terendah yang dapat dicapai model pada kondisi yang sama, dicari dengan IPOPT dan diperiksa dari 30 titik awal; ketiga puluhnya kembali ke nilai yang sama.</p>
<p class="dt">Kerugian</p><p class="dd" style="font-size:24px">J − J_opt (<i>economic loss</i> di Monev). Karena produksi tetap, persentasenya terhadap J_opt sama dengan kenaikan energi per ton LNG pada SP1 B100.</p>
<p class="dt">Back-off</p><p class="dd" style="font-size:24px">Setpoint sebuah batas aktif ditempatkan di dalam batas sejauh galat ukur besaran itu. J_BO adalah optimum setelah semua batas aktif digeser sejauh back-off-nya.</p>
<p class="dt">Dua bagian kerugian</p><p class="dd" style="font-size:24px">L_SOC = J − J_BO: biaya karena pengendali menjaga beberapa besaran pada setpoint tetap. L_BO = J_BO − J_opt: harga jarak aman terhadap batas.</p>
<p class="dt">Komposisi</p><p class="dd" style="font-size:24px">J*(x) adalah biaya optimum bila komposisi refrigeran ditetapkan x; x*(d) adalah komposisi termurah pada gangguan d.</p>
</div>
<div class="stack" style="width:420px;gap:14px">
<div class="stat n"><p class="big" style="font-size:44px">18.219,95</p><p class="lbl">USD/jam, biaya optimum nominal J_opt</p></div>
<div class="stat b"><p class="big" style="font-size:44px">139,52 MW</p><p class="lbl">daya poros kompresor pada optimum</p></div>
<div class="stat t"><p class="big" style="font-size:44px">11.663,05</p><p class="lbl">USD/jam, bahan bakar turbin gas</p></div>
<div class="stat m"><p class="big" style="font-size:44px">6.556,90</p><p class="lbl">USD/jam, emisi CO₂ (68,8 t/jam)</p></div>
</div>
</div>
''', notes='''
Economic loss pada Monev sekarang punya satuan: USD per jam. Karena produksi LNG tetap, J sebanding dengan daya poros, jadi persen kerugian sama dengan persen kenaikan energi per ton LNG yang ditulis SP1 B100. Rumus lengkap ada di B200 Lampiran L2: harga gas 9 USD/MMBtu, faktor emisi EPA, harga CO₂ 86,69 EUR/t, efisiensi motor 0,97 (asumsi) dan turbin gas 0,42.
'''))

S.append(dict(sid='kondisi-uji', tab='Spesifikasi', num='B200 2.1 · L2', label='Kondisi uji dan himpunan gangguan',
              title='Gangguan D, galat ukur E1 dan E2, kondisi T27', src='Sumber: [1], [3], [7], [10], [18], [20], [24], [25]', body='''
<table class="tbl">
<tr><th style="width:15%">Butir</th><th style="width:60%">Isi</th><th style="width:25%">Dasar</th></tr>
<tr><td class="k">D (33 kasus)</td><td>Umpan ±3% (±309,8 mol/s), air laut ±3 K di sekitar 6 °C, suhu umpan ±2 K, N₂ ±0,002; 8 kasus tunggal, 16 sudut, 8 langkah kecil (2% rentang), dan nominal</td><td>Rentang operasi [18]; pembanding [10]</td></tr>
<tr class="z"><td class="k">E1</td><td>Aliran 1%, suhu 1 K, tekanan isap 0,2 bar, tekanan buang 1 bar, daya motor 1%</td><td>Pembanding SOC LNG [10]</td></tr>
<tr><td class="k">E2</td><td>Superheat 0,5 K (dua elemen 0,35 K), T_LNG 0,4 K, suhu lain 0,25–0,35 K, tekanan isap 0,004 bar, tekanan buang 0,024 bar, aliran 0,8%, daya 0,5%</td><td>Lembar data [24], [25]; T_LNG dari anggaran galat B300</td></tr>
<tr class="z"><td class="k">T27</td><td>Air laut 3/6/9 °C × permintaan umpan 90/100/110% × daya penggerak 90/95/100% dari 65/32/65 MW</td><td>Tabel A4 B100 [1]; [18], [20]</td></tr>
<tr><td class="k">Kategori uji</td><td>Tipikal: D; batas: perbatasan daerah aktif dan T27; ekstrem: SP8b; tidak sah: SP8c</td><td>Ford dan Coulston, Bab 7 [7]</td></tr>
</table>
<p class="note" style="margin-top:22px">Dari 33 kasus D, 23 memiliki optimum acuan yang sah dan dipakai menilai SP1 dan SP2. Sepuluh kasus (semua kasus air laut 3 °C dan kasus umpan −3% tunggal) belum, karena pola fasa di penukar kalor berubah dan belum dimuat model. Kasus ini dilaporkan terpisah (B200 L4).</p>
<p class="mut" style="margin-top:14px">Konstrain B100 tetap: dua orang, 32 minggu, kas ≤ Rp1,5 juta, tanpa data kilang. SP1, SP2, SP7, SP8a diuji pada model; SP3–SP6, SP8b, SP8c pada HIL.</p>
''', notes='''
E1 adalah galat yang dipakai studi pembanding SOC LNG; E2 adalah galat instrumen dari lembar data Rosemount, dengan suhu LNG 0,4 K dari anggaran galat B300. Bila ditanya kenapa hanya 23 kasus: sepuluh kasus memerlukan pola fasa lain di penukar kalor (misalnya aliran yang mulai mengembun di interval lain). Model belum memuat pola itu, jadi kasus itu tidak dipakai untuk menilai SP1 dan dilaporkan sebagai batas model.
'''))

S.append(dict(sid='sp1', tab='Spesifikasi', num='B200 2.1.1', label='SP1 Kinerja ekonomi, target (a)–(c)',
              title='SP1: kilang tetap dekat operasi termurahnya', src='Sumber: [1], [3], [10], [24], [25]', body='''
<div class="row" style="gap:40px">
<div class="stack" style="width:1180px;gap:14px">
<p class="info"><b>Asal:</b> P1 → O1 → N1 → F1; SP1 B100: kerugian ≤ 2% pada kondisi setara.</p>
<p class="h3">Target pada setiap kasus D, keadaan tunak</p>
<div class="cell n"><p class="code n">(a)</p><p class="ct">L_SOC ≤ 0,1% J_opt pada galat E1.</p></div>
<div class="cell n"><p class="code n">(b)</p><p class="ct">L_BO ≤ 2% J_opt pada galat E2.</p></div>
<div class="cell n"><p class="code n">(c)</p><p class="ct">Dengan tanda galat E2 acak, rata-rata kerugian J − J_opt atas D ≤ 2% J_opt.</p></div>
<p class="h3" style="margin-top:8px">Alasan</p>
<p class="ct">0,1% adalah seperdua puluh anggaran 2% B100, sehingga struktur kendali hampir tidak memakai anggaran itu.</p>
<p class="ct">(b) dan (c) mempertahankan anggaran 2% B100 sekaligus menetapkan akurasi instrumen. Tanda galat sebenarnya tidak diketahui, sehingga kerugian nyata berada di antara nol dan sekitar 2 × L_BO; maksimumnya dilaporkan.</p>
</div>
<div class="stack" style="width:500px;gap:14px">
<p class="h3b">Model saat ini (23 kasus)</p>
<div class="stat n"><p class="big" style="font-size:44px">4,76 USD/jam</p><p class="lbl">L_SOC maksimum pada E1 = 0,026% (target (a) ≤ 0,1%)</p></div>
<div class="stat b"><p class="big" style="font-size:44px">0,81%</p><p class="lbl">L_BO maksimum pada E2 = 147,9 USD/jam (target (b) ≤ 2%)</p></div>
<div class="stat t"><p class="big" style="font-size:44px">0,72% · 1,54%</p><p class="lbl">rata-rata dan maksimum dengan tanda acak (target (c) ≤ 2%)</p></div>
<div class="stat m"><p class="big" style="font-size:44px">2,95%</p><p class="lbl">biaya back-off pada E1; 5 kasus umpan +3% tidak layak, jadi E1 tidak cukup</p></div>
</div>
</div>
''', notes='''
SP1 dipecah dua karena ada dua sumber kerugian: struktur kendali (menjaga besaran tetap, bukan optimasi ulang) dan jarak aman terhadap batas akibat galat ukur. Angka kanan berasal dari simulasi tunak model v10 pada 23 kasus D yang sah (B200 Lampiran L4). Pada galat E1, lima kasus umpan +3% tidak punya titik operasi layak setelah batas digeser, jadi instrumen setingkat E1 tidak cukup.
'''))

S.append(dict(sid='sp1-komposisi', tab='Spesifikasi', num='B200 2.1.1', label='SP1 Kinerja ekonomi, target (d)–(e): lapisan komposisi',
              title='SP1: komposisi refrigeran sebagai variabel operasi', src='Sumber: [1], [3], [28]', body='''
<div class="row" style="gap:40px">
<div class="stack" style="width:1060px;gap:14px">
<p class="info"><b>Asal:</b> permasalahan utama Monev (komposisi dianggap tetap) → P1 → O1 → N1 → F1.</p>
<div class="cell n"><p class="code n">(d)</p><p class="ct">FF-1, FF-2, dan FF-3 bekerja pada laju pengisian minimum yang menjaga inventori setiap siklus.</p></div>
<div class="cell n"><p class="code n">(e)</p><p class="ct">Bila sumber C2, C3, dan N₂ dapat dipakai untuk pengisian [ASUMSI]: biaya optimum pada komposisi yang dipertahankan ≤ 0,2% J_opt di atas J*(x*(d)).</p></div>
<p class="h3" style="margin-top:6px">Alasan</p>
<p class="ct">Ketiga sumber pada P&amp;ID kaya metana, sehingga setiap pengisian menaikkan J; tandanya positif di 22 titik gangguan yang konvergen (5 tidak konvergen).</p>
<p class="ct">Komposisi berubah lambat (τ ≈ 6,9 hari), sehingga tidak dapat mengikuti gangguan yang berubah dalam hitungan jam. Batas 0,2% adalah sepersepuluh anggaran B100.</p>
<p class="ct">C2 dan C3 diproduksi di lokasi (System 26) tetapi tidak tergambar pada P&amp;ID System 25; pemakaiannya untuk pengisian refrigeran masih dikonfirmasi.</p>
</div>
<div class="stack" style="width:620px;gap:14px">
<table class="tbl" style="width:620px">
<tr><th style="width:55%">Pengisian per 0,1% inventori</th><th style="width:45%">Kenaikan J</th></tr>
<tr><td class="k">FF-3 (System 27 → PR)</td><td>+10,34 USD/jam</td></tr>
<tr class="z"><td class="k">FF-1 (gas umpan → LR)</td><td>+0,83 USD/jam</td></tr>
<tr><td class="k">FF-2 (gas umpan → SR)</td><td>+1,15 USD/jam</td></tr>
</table>
<table class="tbl" style="width:620px">
<tr><th style="width:55%">Komposisi yang ditahan</th><th style="width:45%">Kerugian terhadap x*(d)</th></tr>
<tr><td class="k">x*(0), optimum nominal</td><td>2,0–25,2 USD/jam (≤ 0,14%)</td></tr>
<tr class="z"><td class="k">Komposisi desain</td><td>122,2–190,0 USD/jam</td></tr>
</table>
<div class="stat n"><p class="big" style="font-size:44px">−163,25 USD/jam</p><p class="lbl">optimum komposisi gabungan (−0,90%): PR −30,4; LR −8,4; SR −114,3</p></div>
</div>
</div>
''', notes='''
Ini permintaan utama pembimbing industri: komposisi refrigeran tidak lagi dianggap tetap. Hasilnya dua lapis. Ratio control FF-1/2/3 tetap pada pengisian minimum, karena ketiga sumbernya kaya metana dan selalu menaikkan biaya. Arah yang lebih murah adalah refrigeran yang lebih berat, yang hanya bisa dicapai dengan make-up komponen C2/C3 (System 26) dan N2 (unit pemisah udara) serta katup vent/drain. Karena komposisi berubah dalam hitungan hari, kami tahan di optimum nominal; kerugiannya terhadap optimum per gangguan paling banyak 25,2 USD/jam.
'''))

SLIDES = S
