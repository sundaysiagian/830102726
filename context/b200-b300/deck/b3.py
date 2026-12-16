S = []

S.append(dict(sid='sp2', tab='Spesifikasi', num='B200 2.1.2', label='SP2 Pemenuhan batas proses (syarat gugur)',
              title='SP2: tidak satu pun batas proses terlampaui', src='Sumber: [1], [3], [9], [19]–[21], [23]', body='''
<div class="row" style="gap:40px">
<div class="stack" style="width:1080px;gap:14px">
<p class="info"><b>Asal:</b> P2 → O2 → N2 → F2. <b>Target:</b> nol pelanggaran pada nilai sebenarnya, tunak maupun transien, pada D × E2 dengan tanda galat acak dan pada T27.</p>
<table class="tbl" style="width:1080px">
<tr><th style="width:52%">Batas yang dijaga</th><th style="width:26%">Nilai</th><th style="width:22%">Sumber</th></tr>
<tr><td class="k">Superheat isap keempat kompresor</td><td>≥ 10 K</td><td>[9]</td></tr>
<tr class="z"><td class="k">Suhu LNG keluar SCHX</td><td>≤ −155 °C</td><td>[9]</td></tr>
<tr><td class="k">Daya poros motor PR / LR / SR</td><td>≤ 65 / 32 / 65 MW</td><td>[20], [21]</td></tr>
<tr class="z"><td class="k">Tekanan isap / tekanan buang</td><td>≥ 2 bar / ≤ 60 bar</td><td>[9]</td></tr>
<tr><td class="k">Refrigeran PR keluar kondensor</td><td>cair penuh</td><td>B200 SP2</td></tr>
<tr class="z"><td class="k">Selisih suhu minimum penukar kalor</td><td>≥ 2 K</td><td>[23]</td></tr>
</table>
<p class="ct"><b>Alasan.</b> Batas ini sama dengan kendala optimasi. Optimum berada tepat di batas, sehingga <i>safety margin</i> M pada B100 sama dengan galat ukur besaran itu (back-off). Nilai sebenarnya dibaca dari model agar galat sensor tidak menyembunyikan pelanggaran.</p>
</div>
<div class="stack" style="width:600px;gap:14px">
<div class="stat t"><p class="big" style="font-size:44px">23 dari 23</p><p class="lbl">kasus D tanpa pelanggaran pada E2 dengan tanda galat acak</p></div>
<div class="box"><p class="h3b">Pada galat E1</p><p class="ct">Tekanan isap SR, selisih suhu minimum SCHX, dan daya motor PR memerlukan margin 0,21 bar, 1,25 K, dan 12,6 MW; ketiganya dijaga pemilih override di B300.</p></div>
<p class="note"><b>Bacaan rating motor.</b> 65/32/65 MW dibaca sebagai daya poros: IEC 60034-1 klausul 5.5.3 dan data pemasok motor. Satu sumber menulis MWe; bila itu yang benar, J_opt naik sekitar 32–35 USD/jam. Sedang dikonfirmasi.</p>
<p class="mut">Beban poros nominal: 55,5 / 32,0 / 52,0 MW; motor LR tepat di batasnya.</p>
</div>
</div>
''', notes='''
SP2 adalah syarat gugur sejak Monev (N2, kategori Kano must have). Nilai batas diambil dari Jensen dan Skogestad 2006, kecuali rating motor (Siemens, IEC) dan selisih suhu minimum (Nguyen dkk.). Soal rating motor: standar IEC mendefinisikan rating motor sebagai daya mekanis di poros; satu artikel LNG Industry 2007 menulis MWe. Kami pakai bacaan poros dan sedang mengonfirmasi ke pembimbing industri.
'''))

S.append(dict(sid='sp3-sp4', tab='Spesifikasi', num='B200 2.1.3–2.1.4', label='SP3 Tenggat perintah (syarat gugur) dan SP4 Status serta kemudahan',
              title='SP3 dan SP4: perintah tepat waktu, status mudah dibaca', src='Sumber: [1], [3], [5], [15]', body='''
<div class="row" style="gap:40px">
<div class="box" style="width:840px;gap:14px">
<p class="h3b">SP3 Tenggat perintah</p>
<p class="mut">Asal: P3 → O3 → N3 → F3</p>
<p class="ct"><b>Target.</b> Setiap perintah terkirim paling lambat 100 ms setelah bingkai data valid terakhir diterima, selama 1 jam pada laju data maksimum.</p>
<p class="ct"><b>Alasan.</b> Periode kendali 1 s jauh lebih kecil daripada konstanta waktu besaran yang diatur, 19–134 s (B200 L3). Pencuplikan dengan periode h menambah tunda efektif sekitar h/2 = 0,5 s [15]. Tenggat 100 ms menambah paling banyak 0,1 s, seperlima kontribusi pencuplikan, sehingga waktu hitung tidak mendominasi.</p>
</div>
<div class="box" style="width:840px;gap:14px">
<p class="h3b">SP4 Status dan kemudahan pemakaian</p>
<p class="mut">Asal: P4 → O4 → N4 → F4</p>
<p class="ct"><b>Target.</b> (a) Status (mode, daerah batas aktif, batas dengan margin terkecil, status data) berubah ≤ 1 s setelah datanya berubah. (b) Dari 5 mahasiswa Teknik Elektro di luar tim yang hanya diberi kartu petunjuk satu halaman, ≥ 4 orang menyelesaikan setiap tugas dalam ≤ 30 s dan ≤ 3 aksi tombol.</p>
<p class="ct"><b>Tugas.</b> T1 menyebut mode, daerah, dan batas terdekat; T2 beralih otomatis → manual; T3 kembali ke otomatis.</p>
<p class="ct"><b>Alasan.</b> “Mudah” diukur sebagai waktu, jumlah aksi, dan keberhasilan [5]. 1 s sama dengan periode kendali. 30 s kurang dari seperempat τ suhu LNG (134 s): suhu LNG bergerak kurang dari sekitar 20% langkah gangguan sebelum pengambilalihan selesai.</p>
</div>
</div>
''', notes='''
SP3 juga syarat gugur (N3). Rantai alasannya: 1 s cukup cepat karena besaran yang diatur punya konstanta waktu 19 sampai 134 s; 100 ms dipilih agar waktu hitung tidak menambah tunda lebih dari seperlima tunda pencuplikan. SP4 mengukur kata mudah dengan angka: waktu, jumlah tombol, dan berapa dari lima peserta yang berhasil.
'''))

S.append(dict(sid='sp5-sp6', tab='Spesifikasi', num='B200 2.1.5–2.1.6', label='SP5 Mode cadangan dan SP6 Perekaman',
              title='SP5 dan SP6: aman saat data gagal, hasil dapat diulang', src='Sumber: [1], [3], [16]', body='''
<div class="row" style="gap:40px">
<div class="box" style="width:840px;gap:14px">
<p class="h3b">SP5 Mode cadangan dan peralihan manual</p>
<p class="mut">Asal: F4, N4, Tabel 8 B100</p>
<p class="ct"><b>Target.</b> Data tidak valid bila berumur lebih dari 200 ms, gagal pemeriksaan keutuhan bingkai, atau di luar rentang. Mode cadangan, yang menahan setpoint valid terakhir, aktif ≤ 300 ms setelah itu. Saat peralihan otomatis ↔ manual, loncatan setiap keluaran |Δu| ≤ 0,1% rentangnya.</p>
<p class="ct"><b>Alasan.</b> Data dikirim tiap 100 ms, sehingga 200 ms berarti dua bingkai berturut-turut hilang; satu bingkai terlambat tidak memicu cadangan. 300 ms lebih pendek daripada periode kendali, sehingga tidak ada perintah dari data tidak valid. Pelacakan integrator [16] mencegah loncatan.</p>
</div>
<div class="box" style="width:840px;gap:14px">
<p class="h3b">SP6 Perekaman dan keterulangan</p>
<p class="mut">Asal: P5 → O5 → N5 → F5</p>
<p class="ct"><b>Target.</b> Setiap uji menyimpan 100% butir rekaman: konfigurasi dan parameter, kondisi uji, seed, sinyal berstempel waktu, perintah, mode, dan putusan. Uji yang diulang dari rekaman menghasilkan J yang berselisih ≤ 0,5 USD/jam.</p>
<p class="ct"><b>Alasan.</b> 0,5 USD/jam kurang dari sepersembilan kerugian terbesar pada SP1a (4,76 USD/jam), sehingga kerugian yang dilaporkan bukan artefak numerik.</p>
</div>
</div>
''', notes='''
SP5 menjawab kebutuhan mengambil alih kendali (N4) dan butir data buruk di Tabel 8 B100. Angka 200 ms dan 300 ms diturunkan dari laju data 10 Hz dan periode kendali 1 s. SP6 menjawab O5: kinerja dan batasnya dapat diperiksa melalui uji berulang.
'''))

S.append(dict(sid='sp7-sp8', tab='Spesifikasi', num='B200 2.1.7–2.1.8', label='SP7 Konsistensi model dan SP8 Ketahanan serta uji batas',
              title='SP7 dan SP8: model benar dulu, lalu diuji di batas', src='Sumber: [1], [3], [5], [9], [17]', body='''
<div class="row" style="gap:40px">
<div class="box" style="width:840px;gap:12px">
<p class="h3b">SP7 Konsistensi model</p>
<p class="mut">Asal: F5, N5, SP7 dan Tabel A4 B100</p>
<p class="ct"><b>Target.</b> Pada setiap titik tunak: residu massa ≤ 0,1%, energi ≤ 1%; fasa 100% sesuai flash independen; hitung ulang daya ≤ 1 kW. COP siklus Verheyleweghen [17] ±0,1% dan daya optimum Jensen–Skogestad [9] ±1% pada basis yang sama.</p>
<p class="ct"><b>Model saat ini.</b> Residu energi 1,1 × 10⁻⁶; nol ketidaksesuaian fasa; hitung ulang 0,13 kW; COP 1,34187 terhadap 1,342 (−0,01%); Jensen–Skogestad 10,796 terhadap 10,896 MW (−0,92%).</p>
<p class="ct"><b>Alasan.</b> Batas residu dari B100. SP1 hanya dinilai bila SP7 lulus.</p>
</div>
<div class="box" style="width:840px;gap:12px">
<p class="h3b">SP8 Ketahanan dan uji batas</p>
<p class="mut">Asal: N2, N5, Tabel 8 B100, Monev (galat sensor ±5%), Pedoman 3.3.8 [5]</p>
<p class="ct"><b>Target.</b> (a) UA ±10%, η_s 0,75 dan 0,90, aktuator 0,5× dan 2×, galat E1: nol pelanggaran SP2. (b) Umpan 110%, air laut 3 dan 9 °C, 8 jam, 10% bingkai hilang dan 1% rusak, bias ±5% satu sensor: mode terdefinisi, keluaran dalam batas mutlak, nol tenggat terlewat, 100% gangguan data terdeteksi. (c) 100% masukan tidak sah ditolak.</p>
<p class="ct"><b>Alasan.</b> Umpan 110% sengaja melampaui kapasitas model (sekitar 107,8% pada air laut 9 °C). Bias ±5% melampaui back-off: dampaknya dilaporkan, pencegahannya tugas proteksi kilang.</p>
</div>
</div>
''', notes='''
SP7 adalah gerbang: tanpa model yang lolos neraca dan dua pembanding terbitan, angka SP1 tidak berarti. SP8 menambahkan uji yang diminta Tabel 8 B100 dan masukan Monev tentang galat sensor plus minus 5%. Kapasitas umpan model pada air laut 9 °C berakhir sekitar 107,8%, sehingga permintaan 110% pasti menguji batas kapasitas.
'''))

SLIDES = S
