S = []

S.append(dict(sid='dekomposisi-2', tab='Desain', num='B300 3.1', label='Dekomposisi Fungsi Sistem (Tabel 2, bagian 2)',
              title='M3 sampai M5: pengendali, papan, dan daya', src='Sumber: [4], [16]', body='''
<table class="tbl">
<tr><th style="width:16%">Modul</th><th style="width:46%">Fungsi</th><th style="width:14%">Masukan</th><th style="width:14%">Luaran</th><th style="width:10%">SP</th></tr>
<tr><td class="k">M3.1 Tautan</td><td>Terima I1 lewat DMA; periksa CRC-16, urutan, dan rentang; catat umur data</td><td>Bingkai I1</td><td>y, z valid; status</td><td>SP3, SP5, SP8c</td></tr>
<tr class="z"><td class="k">M3.2 Kombinasi</td><td>c = H_r·y − c_s,r (3–4 nilai); margin setiap batas, z − z_lim</td><td>y, z, daerah r</td><td>c, margin</td><td>SP1</td></tr>
<tr><td class="k">M3.3 PI dan pemilih</td><td>Hingga 7 PI (SOC dan override) dengan pelacakan integrator [16]; pemilih min/maks; pemilihan daerah dengan histeresis</td><td>c, margin, mode</td><td>Setpoint mentah</td><td>SP1, SP2</td></tr>
<tr class="z"><td class="k">M3.4 Pembatas</td><td>Batas mutlak (batas SP2 − back-off) dan laju 1% rentang per detik</td><td>Setpoint mentah</td><td>Bingkai I2</td><td>SP2</td></tr>
<tr><td class="k">M3.5 Mode</td><td>Mesin keadaan lima mode; muat dan periksa parameter; pengawas umur data tiap 10 ms</td><td>Status data, tombol</td><td>Mode, LED</td><td>SP4, SP5</td></tr>
<tr class="z"><td class="k">M3.6 Perekam</td><td>Data, perintah, mode, dan kejadian berstempel waktu 1 ms</td><td>Semua modul M3</td><td>Rekaman (I4)</td><td>SP6</td></tr>
<tr><td class="k">M3.7 Komposisi</td><td>Tiap 60 s: FF-1/2/3 pada pengisian minimum yang menjaga inventori; bila sumber tersedia [ASUMSI], PI lambat menahan fraksi kunci di x*(0); alarm</td><td>Bingkai I6</td><td>Rasio FF, laju pengisian</td><td>SP1d–e, SP2</td></tr>
<tr class="z"><td class="k">M4 Papan</td><td>OLED 128×64, 4 LED, 4 tombol, titik uji TP1–TP4</td><td>Mode, status</td><td>Tampilan</td><td>SP4</td></tr>
<tr><td class="k">M5 Daya</td><td>USB 5 V ke regulator 3,3 V; arus papan ≤ 100 mA [ASUMSI]</td><td>USB 5 V</td><td>3,3 V</td><td>–</td></tr>
</table>
''', notes='''
M3 berjalan di ESP32 dan menjalankan kelima fungsi F1 sampai F5. Jumlah nilai c sama dengan derajat kebebasan bebas di daerah aktif: 4 di R1 dan 3 di R2. Tujuh PI terdiri atas 4 PI SOC dan 3 PI override.
'''))

S.append(dict(sid='antarmuka', tab='Desain', num='B300 3.1 · L3', label='Antarmuka antarmodul (Tabel 3)',
              title='Enam antarmuka dan isi bingkainya', src='Sumber: [4], [33]', body='''
<table class="tbl">
<tr><th style="width:13%">Antarmuka</th><th style="width:53%">Sinyal dan format</th><th style="width:22%">Laju dan waktu</th><th style="width:12%">SP</th></tr>
<tr><td class="k">I1 M2 → M3</td><td>UART 3,3 V, 460,8 kbaud, 8N1; 124 B: sinkron, urutan, waktu, 28 × float32 (y 17, z 11), status, CRC-16</td><td>10 Hz; 2,7 ms per bingkai (2,7% beban)</td><td>SP3, SP5</td></tr>
<tr class="z"><td class="k">I2 M3 → M2</td><td>UART 3,3 V; 80 B: sinkron, urutan, urutan I1 terakhir, mode, daerah, 17 × float32, status, CRC-16; 92 B bila tiga laju pengisian komponen dipakai</td><td>1 Hz; 1,7 ms (2,0 ms pada 92 B)</td><td>SP3, SP5</td></tr>
<tr><td class="k">I3 M3 ↔ M4</td><td>SPI 8 MHz ke OLED; GPIO untuk LED, tombol (debounce 20 ms), TP1 RX, TP2 TX, TP3 BACKUP, TP4 siklus</td><td>Tampilan 4 Hz; LED segera</td><td>SP4, SP5</td></tr>
<tr class="z"><td class="k">I4 M1 ↔ M3</td><td>USB-serial 115,2 kbaud; berkas parameter + CRC-32; aliran rekaman</td><td>Saat INIT; rekaman kontinu</td><td>SP6</td></tr>
<tr><td class="k">I5 M2 → laptop</td><td>Ethernet; berkas uji berstempel waktu</td><td>Kontinu</td><td>SP6</td></tr>
<tr class="z"><td class="k">I6 M2 → M3</td><td>Lewat jalur I1, di antara bingkai I1; 32 B: 3 fraksi kunci, 3 indikator inventori, status, CRC-16</td><td>0,1 Hz; 0,7 ms per bingkai</td><td>SP1d–e</td></tr>
</table>
<p class="mut" style="margin-top:14px">Waktu bingkai = jumlah byte × 10 bit ÷ 460.800 bit/s; misalnya I1: 124 × 10 ÷ 460.800 = 2,7 ms. Isi lengkap setiap byte ada di B300 L3.</p>
''', notes='''
UART dipilih karena setiap bingkai dapat disadap penganalisis logika pada TP1 dan TP2, sehingga SP3 dan SP5 diukur dari luar. I2 berisi 17 setpoint: 4 superheat, suhu LNG, 3 tekanan buang, tekanan antara SR, 4 perintah daya kompresor, batas laju umpan, dan 3 rasio FF.
'''))

S.append(dict(sid='mode', tab='Desain', num='B300 3.2.1', label='Pemodelan Tingkah Laku: mode operasi',
              title='Mesin keadaan lima mode', src='Sumber: [4], [16]', body='''
<div class="row" style="gap:40px;align-items:flex-start">
<img class="fig" src="/_blob/d8fc04553394c9e28db614b9dfce2c21" alt="Mesin keadaan M3.5 dengan keadaan INIT, MANUAL, AUTO, BACKUP, dan FAULT beserta syarat perpindahannya" style="width:740px;height:658px">
<div class="stack" style="width:940px;gap:12px">
<div class="cell b"><p class="code b" style="min-width:200px">INIT</p><p class="ct" style="width:680px">Memuat parameter dan memeriksa hash CRC-32 serta rentang; tidak pernah langsung ke AUTO.</p></div>
<div class="cell b"><p class="code b" style="min-width:200px">MANUAL ↔ AUTO</p><p class="ct" style="width:680px">Dipilih operator dengan tombol MODE; tanpa loncatan (|Δu| ≤ 0,1%) karena integrator PI melacak setpoint yang sedang dikirim [16].</p></div>
<div class="cell m"><p class="code m" style="min-width:200px">AUTO → BACKUP</p><p class="ct" style="width:680px">Data tidak valid: umur > 200 ms, CRC salah, atau di luar rentang. Pengawas 10 ms membuat peralihan selesai ≤ 210 ms setelah bingkai valid terakhir; batas SP5 300 ms.</p></div>
<div class="cell m"><p class="code m" style="min-width:200px">BACKUP → MANUAL</p><p class="ct" style="width:680px">Hanya setelah data valid ≥ 1 s dan operator menekan MODE; tidak ada kembali otomatis ke AUTO.</p></div>
<div class="cell t"><p class="code t" style="min-width:200px">→ FAULT</p><p class="ct" style="width:680px">Hash atau rentang parameter salah, galat internal, atau watchdog; setpoint ditahan dan hanya restart yang keluar.</p></div>
</div>
</div>
''', notes='''
Keputusan penting: produk tidak pernah masuk AUTO tanpa keputusan operator, baik saat menyala maupun setelah data pulih. Ini menjawab N4: status mudah dibaca dan kendali dapat diambil alih.
'''))

S.append(dict(sid='siklus', tab='Desain', num='B300 3.2.2', label='Pemodelan Tingkah Laku: siklus kendali',
              title='Satu siklus kendali 1 s', src='Sumber: [4], [11], [12], [13]', body='''
<div class="row" style="gap:40px;align-items:flex-start">
<img class="fig" src="/_blob/41650abc03847d01d8f0fd46cd5aca41" alt="Diagram alir siklus kendali M3: validasi bingkai, penentuan daerah, kombinasi pengukuran, PI, pemilih override, pembatas, dan pengiriman bingkai I2" style="width:1110px;height:661px">
<div class="stack" style="width:570px;gap:12px">
<p class="ct"><b>Tiap 100 ms</b> bingkai I1 diperiksa (CRC-16, rentang); data cacat langsung menandai BACKUP.</p>
<p class="ct"><b>Tiap 1 s</b>, dalam mode AUTO: tentukan daerah r, hitung c = H_r·y − c_s,r, jalankan PI SOC menuju 0 dan PI batas aktif menuju batas − back-off [12], [13].</p>
<p class="ct"><b>Pemilih override</b> menjaga tekanan isap SR, ΔT_min SCHX, dan daya motor PR; lalu pembatas mutlak dan laju 1%/s.</p>
<p class="ct"><b>Kirim I2</b> (17 setpoint) dan rekam. Di luar AUTO, integrator melacak u yang ditahan.</p>
<p class="mut">Lapisan komposisi M3.7 berjalan sekali tiap 60 siklus dan hanya mengirim setpoint pengisian.</p>
</div>
</div>
''', notes='''
Urutan di kanan sama dengan kotak-kotak di diagram alir. Bagian yang paling sering ditanya adalah penentuan daerah; slide berikutnya menjelaskan kedua daerah dan indikatornya.
'''))

SLIDES = S
