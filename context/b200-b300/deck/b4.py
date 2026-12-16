S = []

S.append(dict(sid='tabel-spek', tab='Spesifikasi', num='B200 2.2', label='Tabel Spesifikasi Produk',
              title='Delapan spesifikasi dan posisinya saat ini', src='Sumber: [3], [42]', body='''
<table class="tbl">
<tr><th style="width:4%">No</th><th style="width:7%">F</th><th style="width:19%">Spesifikasi</th><th style="width:46%">Target (persen terhadap J_opt)</th><th style="width:24%">Posisi saat ini</th></tr>
<tr><td>1</td><td>F1</td><td class="k">SP1 Kinerja ekonomi</td><td>L_SOC ≤ 0,1% (E1); L_BO ≤ 2% dan rata-rata ≤ 2% (E2, tanda acak); FF minimum; komposisi ≤ 0,2% di atas J*(x*(d))</td><td>Model: 0,026%; 0,81%; 0,72%; ≤ 0,14%</td></tr>
<tr class="z"><td>2</td><td>F2</td><td class="k">SP2 Batas proses</td><td>Nol pelanggaran: ΔT_sup ≥ 10 K; T_LNG ≤ −155 °C; motor ≤ 65/32/65 MW; 2 ≤ P ≤ 60 bar; PR cair penuh; ΔT_min ≥ 2 K</td><td>Model: 23 dari 23 kasus</td></tr>
<tr><td>3</td><td>F3</td><td class="k">SP3 Tenggat perintah</td><td>≤ 100 ms dari bingkai data valid ke perintah, seluruh perintah selama 1 jam</td><td>Rancangan 2,2 ms; diukur di B500</td></tr>
<tr class="z"><td>4</td><td>F4</td><td class="k">SP4 Status dan kemudahan</td><td>Status ≤ 1 s; ≥ 4 dari 5 peserta menyelesaikan T1–T3, masing-masing ≤ 30 s dan ≤ 3 aksi</td><td>Diuji di B500</td></tr>
<tr><td>5</td><td>F4</td><td class="k">SP5 Cadangan dan manual</td><td>Cadangan ≤ 300 ms setelah data tidak valid (umur > 200 ms); |Δu| ≤ 0,1% rentang</td><td>Rancangan ≤ 210 ms; diukur di B500</td></tr>
<tr class="z"><td>6</td><td>F5</td><td class="k">SP6 Rekaman dan ulangan</td><td>100% butir rekaman; ulangan J dalam ±0,5 USD/jam</td><td>Diuji di B500</td></tr>
<tr><td>7</td><td>F5</td><td class="k">SP7 Konsistensi model</td><td>Residu massa ≤ 0,1%, energi ≤ 1%; fasa 100%; hitung ulang ≤ 1 kW; COP ±0,1%; Jensen–Skogestad ±1%</td><td>Model: semua butir lulus</td></tr>
<tr class="z"><td>8</td><td>F2, F3</td><td class="k">SP8 Ketahanan dan uji batas</td><td>Nol pelanggaran pada ketidakpastian; mode terdefinisi dan 100% gangguan terdeteksi; 100% masukan tidak sah ditolak</td><td>Kapasitas model ≈ 107,8% (9 °C); diuji di B500</td></tr>
</table>
<p class="mut" style="margin-top:14px">“Model” berarti hasil model kilang v10 pada titik operasi saat ini (B200 L4). Spesifikasi perangkat (SP3–SP6, SP8b–c) diukur pada HIL di B500.</p>
''', notes='''
Kolom terakhir membedakan yang sudah dibuktikan pada model (SP1, SP2, SP7, sebagian SP8) dan yang baru dirancang untuk diukur pada perangkat (SP3 sampai SP6). Angka rancangan 2,2 ms dan 210 ms berasal dari B300 Subbab 3.2.
'''))

S.append(dict(sid='verifikasi-1', tab='Verifikasi', num='B200 2.3.1–2.3.4', label='Verifikasi SP1–SP4',
              title='Cara memeriksa SP1 sampai SP4', src='Sumber: [3]', body='''
<p class="tx" style="font-size:24px">Kriteria lulus ditetapkan sebelum uji. Besaran proses dibaca dari log model 10 Hz yang memisahkan nilai sebenarnya dan terukur; besaran waktu diukur dengan penganalisis logika pada jalur fisik, bukan dengan jam perangkat lunak yang diuji.</p>
<table class="tbl" style="margin-top:16px">
<tr><th style="width:12%">Spek</th><th style="width:27%">Alat dan cara ukur</th><th style="width:35%">Prosedur</th><th style="width:26%">Kriteria lulus</th></tr>
<tr><td class="k">SP1</td><td>Log model 10 Hz; J dari daya kompresor (rumus L2); J_opt dan J_BO dari IPOPT, 30 titik awal</td><td>Langkah gangguan D pada t = 0, simulasi 3.600 s; J tunak = rata-rata 300 s terakhir; E1 → L_SOC; batas digeser E2 → L_BO; E2 tanda acak; komposisi 7 hari</td><td>Semua target pada seluruh kasus D yang lolos SP7; maksimum dan kasus gagal SP7 dilaporkan</td></tr>
<tr class="z"><td class="k">SP2</td><td>Nilai sebenarnya setiap batas dari log model 10 Hz</td><td>D × E2 tanda acak (seed per kasus), 3.600 s; lalu T27, 27 × 3.600 s; catat margin minimum</td><td>Margin minimum ≥ 0 untuk semua batas, sampel, dan kasus</td></tr>
<tr><td class="k">SP3</td><td>Penganalisis logika ≥ 24 MHz pada jalur serial; dekoder protokol; resolusi ≤ 0,1 ms</td><td>HIL nominal, data 10 Hz, 1 jam (3.600 perintah); jeda setiap perintah; n, maks, rata-rata, simpangan baku, P99</td><td>Maks ≤ 100 ms; 3.600 tanpa gagal: keandalan ≥ 99,9% (kepercayaan 95%)</td></tr>
<tr class="z"><td class="k">SP4</td><td>Penganalisis logika pada data masuk dan pilih-chip tampilan; tombol 1 ms; video 30 fps</td><td>30 perubahan status; 5 peserta mengerjakan T1–T3 sekali, urutan acak, hanya kartu satu halaman</td><td>30 dari 30 jeda ≤ 1 s; setiap tugas ≥ 4 dari 5 peserta, ≤ 30 s, ≤ 3 aksi</td></tr>
</table>
''', notes='''
Prinsipnya: alat ukur tidak boleh sama dengan yang diuji. Waktu diukur dari luar dengan penganalisis logika pada kabel data. Untuk n percobaan tanpa kegagalan, batas bawah keandalan pada kepercayaan 95% adalah 0,05 pangkat 1/n; untuk 3.600 perintah hasilnya 99,9%.
'''))

S.append(dict(sid='verifikasi-2', tab='Verifikasi', num='B200 2.3.5–2.3.8', label='Verifikasi SP5–SP8',
              title='Cara memeriksa SP5 sampai SP8', src='Sumber: [3], [9], [17]', body='''
<p class="tx" style="font-size:24px">Jumlah percobaan dipilih agar keandalan dapat dinyatakan: n percobaan tanpa gagal memberi batas bawah 0,05^(1/n) pada kepercayaan 95%, yaitu ≥ 90% untuk 30 percobaan.</p>
<table class="tbl" style="margin-top:16px">
<tr><th style="width:12%">Spek</th><th style="width:27%">Alat dan cara ukur</th><th style="width:35%">Prosedur</th><th style="width:26%">Kriteria lulus</th></tr>
<tr><td class="k">SP5</td><td>Penganalisis logika pada data masuk dan pin indikator cadangan; |Δu| dari bingkai perintah</td><td>Empat gangguan data × 30: terlambat > 200 ms, rusak, kabel dicabut, di luar rentang; 30 otomatis → manual, 30 manual → otomatis</td><td>180 dari 180 lulus; keandalan ≥ 90% per jenis</td></tr>
<tr class="z"><td class="k">SP6</td><td>Skrip audit rekaman; J tunak dari log model</td><td>Audit semua uji B500; ulangi tiga kasus T27 (nominal, terdingin, terhangat) di komputer lain</td><td>100% butir lengkap; |ΔJ| ≤ 0,5 USD/jam</td></tr>
<tr><td class="k">SP7</td><td>Skrip audit independen: hitung ulang berurutan dengan flash sendiri</td><td>Setiap titik tunak uji SP1 dan SP2; siklus Verheyleweghen [17]; MFC Jensen–Skogestad, 1 kmol/s, SRK [9]</td><td>Semua butir di setiap titik; titik gagal tidak dipakai untuk SP1</td></tr>
<tr class="z"><td class="k">SP8</td><td>Log model, log status, penganalisis logika 8 jam, penghitung injeksi</td><td>8 kombinasi UA, η_s, aktuator; T27 dengan umpan 110%, air laut 3 dan 9 °C; 8 jam; 10% bingkai hilang, 1% rusak; bias ±5% per sensor; 100 bingkai tidak sah per jenis</td><td>Margin ≥ 0; semua butir; 100% ditolak; dampak bias ±5% dilaporkan</td></tr>
</table>
''', notes='''
SP7 memakai dua pembanding terbitan: siklus dua tingkat Verheyleweghen (COP) dan MFC Jensen dan Skogestad (daya optimum). Pembanding Jensen dan Skogestad sengaja memakai SRK karena publikasinya memakai SRK; model kilang sendiri memakai Peng–Robinson.
'''))

S.append(dict(sid='realisme', tab='Verifikasi', num='B200 L4', label='Bukti realisme dari model saat ini',
              title='Target B200 dapat dicapai: bukti dari model v10', src='Sumber: [3], [22], [28], [42]', body='''
<table class="tbl">
<tr><th style="width:15%">Spesifikasi</th><th style="width:85%">Hasil model saat ini (persen terhadap J_opt = 18.219,95 USD/jam)</th></tr>
<tr><td class="k">SP1</td><td>L_SOC maks 4,76 USD/jam (0,026%) pada E1, 0,65 pada E2. L_BO maks pada E2: 147,9 USD/jam (0,81%) dengan T_LNG 0,4 K; 207,0 (1,14%) pada 0,6 K; 269,1 (1,48%) pada 0,8 K. Tanda acak: rata-rata 131,6 (0,72%), maks 281,4 (1,54%). E1: 537,2 (2,95%), 5 kasus tidak layak</td></tr>
<tr class="z"><td class="k">SP1 komposisi</td><td>Optimum gabungan 18.056,70 USD/jam (−163,25; −0,90%): PR −30,4, LR −8,4, SR −114,3, jumlah −153,1, sehingga ketiga siklus hampir terpisah. Pengisian FF-3/FF-1/FF-2: +10,34/+0,83/+1,15 USD/jam per 0,1% inventori</td></tr>
<tr><td class="k">SP2</td><td>23 dari 23 kasus tanpa pelanggaran (E2, tanda acak). Pada E1 diperlukan margin 0,21 bar, 1,25 K, 12,6 MW, dijaga override. Sepuluh kasus belum punya optimum acuan yang sah</td></tr>
<tr class="z"><td class="k">SP7</td><td>Residu energi 1,1 × 10⁻⁶; nol ketidaksesuaian fasa; hitung ulang 0,13 kW; 30 titik awal ke J_opt yang sama; COP −0,01%; Jensen–Skogestad −0,92%</td></tr>
<tr><td class="k">SP8</td><td>Kapasitas umpan ≈ 107,8% pada air laut 9 °C; pada 6 °C solusi masih ada di 108% (ujung sapuan). Motor PR mulai aktif pada 107,6% (6 °C), 105,8% (7,5 °C), 104,1% (9 °C)</td></tr>
<tr class="z"><td class="k">Skala</td><td>139,52 MW pada η_s 0,82 [ASUMSI]; 152,9 MW pada 0,75 dan 126,8 MW pada 0,90, sebanding dengan 127 MW untuk Hammerfest [22]. Suhu gas 12,0 → −19,7 → −52,3 → −85,4 → −155,0 °C</td></tr>
</table>
''', notes='''
Semua angka ini dapat dibangun ulang dari repositori proyek (model/v10, run_all.py dan composition_run.py). Daya poros 139,5 MW lebih tinggi dari 127 MW Hammerfest karena efisiensi isentropik 0,82 adalah asumsi; pada 0,90 model memberi 126,8 MW.
'''))

SLIDES = S
