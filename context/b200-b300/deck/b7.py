S = []

S.append(dict(sid='daerah', tab='Desain', num='B300 3.2.2', label='Pemodelan Tingkah Laku: daerah batas aktif',
              title='Dua daerah batas aktif, satu pemilih daerah, tiga override', src='Sumber: [4], [11], [12], [42]', body='''
<div class="row" style="gap:40px;align-items:flex-start">
<div class="stack" style="width:800px;gap:16px">
<table class="tbl" style="width:800px">
<tr><th style="width:46%">Dari 23 kasus D yang sah</th><th class="c" style="width:27%">R1</th><th class="c" style="width:27%">R2</th></tr>
<tr><td class="k">Jumlah kasus</td><td class="c">20</td><td class="c">3</td></tr>
<tr class="z"><td class="k">Batas aktif</td><td class="c">12</td><td class="c">13</td></tr>
<tr><td class="k">DOF bebas = jumlah c</td><td class="c">4</td><td class="c">3</td></tr>
</table>
<p class="ct">Model memiliki 16 derajat kebebasan operasi. R2 terjadi pada umpan −3% dengan air laut 9 °C: aliran SR yang keluar dari pra-pendingin refrigeran bertekanan rendah tepat di titik embunnya, sehingga satu batas lagi aktif.</p>
<p class="ct">Untuk DOF bebas, setiap c = H_r·y dijaga pada setpoint tetap; H_r dipilih agar kerugian akibat gangguan dan galat ukur sekecil mungkin [12].</p>
</div>
<div class="stack" style="width:840px;gap:16px">
<div class="info"><b>Pemilihan daerah.</b> Indikator: selisih suhu aliran SR tadi terhadap titik embunnya, dihitung dari tekanan dan komposisi terukur. R2 dipilih bila selisih &lt; 2e (e = 0,5 K). Histeresis 2e dan tunda pindah ≥ 60 s (sekitar 3 × τ superheat PR) mencegah perpindahan bolak-balik [ASUMSI, diuji SP8b].</div>
<table class="tbl" style="width:840px">
<tr><th style="width:52%">Override (batas yang tidak dikendalikan)</th><th class="c" style="width:24%">Margin perlu, R1</th><th class="c" style="width:24%">R2</th></tr>
<tr><td class="k">Tekanan isap SR</td><td class="c">0,21 bar</td><td class="c">0,17 bar</td></tr>
<tr class="z"><td class="k">ΔT_min SCHX</td><td class="c">1,25 K</td><td class="c">1,17 K</td></tr>
<tr><td class="k">Daya motor PR</td><td class="c">12,6 MW</td><td class="c">–</td></tr>
</table>
<p class="mut">Margin perlu = jarak ke batas di titik acuan + pelampauan terburuk pada galat E1 (simulasi 23 kasus). Ambang override = batas + galat E2; pada galat E2 tidak ada batas yang terlampaui.</p>
</div>
</div>
''', notes='''
Dua belas batas aktif di R1: suhu LNG, tekanan buang SR, empat superheat, empat luas penukar kalor, daya motor LR, dan kondensasi PR. Di R2 ditambah titik embun aliran SR. Override diperlukan karena ketiga batas itu tidak dikendalikan langsung, tetapi dapat terlampaui bila galat ukur besar. Daya motor PR hanya muncul di R1.
'''))

S.append(dict(sid='dfd', tab='Desain', num='B300 3.2.3', label='Aliran data',
              title='DFD tingkat 1: tujuh proses dan dua penyimpan data', src='Sumber: [4], [7], [36]', body='''
<div class="row" style="gap:36px;align-items:flex-start">
<img class="fig" src="/_blob/83f66e85dcd4676e44ea189fec97d657" alt="DFD tingkat 1 M3: proses validasi data, hitung c dan z, hitung setpoint, batasi setpoint, kelola mode, rekam, tampilkan status, dengan penyimpan D1 parameter dan D2 rekaman" style="width:1280px;height:599px">
<div class="stack" style="width:404px;gap:16px">
<p class="ct" style="width:404px">Proses 0 pada diagram tingkat 0 diuraikan menjadi tujuh proses; aliran masuk dan keluarnya tetap sama [7].</p>
<p class="ct" style="width:404px"><b>D1 Parameter</b> hanya ditulis insinyur melalui M1 dan dibaca dengan pemeriksaan hash.</p>
<p class="ct" style="width:404px"><b>D2 Rekaman</b> ditulis oleh semua proses yang menentukan keputusan, sehingga setiap uji B500 dapat diulang dari rekamannya (SP6).</p>
</div>
</div>
''', notes='''
DFD ini memakai nama yang sama dengan modul M3.1 sampai M3.6. Kilang virtual digambar dua kali karena entitasnya sama: sebagai sumber bingkai data dan sebagai penerima setpoint.
'''))

S.append(dict(sid='keputusan-1', tab='Desain', num='B300 3.2.4', label='Pilihan algoritma dan komponen (Tabel 4, bagian 1)',
              title='Keputusan desain: struktur kendali dan model', src='Sumber: [4], [11], [12], [13], [28], [42]', body='''
<table class="tbl">
<tr><th style="width:15%">Keputusan</th><th style="width:18%">Dipilih</th><th style="width:19%">Alternatif</th><th style="width:48%">Dasar pemilihan</th></tr>
<tr><td class="k">Variabel terkendali SOC</td><td>c = H_r·y, 17 pengukuran</td><td>Himpunan pengukuran tunggal terbaik</td><td>Kerugian rata-rata menurut model linear di sekitar optimum: 2,16 vs 18,85 USD/jam pada E1, dan 0,18 vs 6,19 pada E2 (SP1a) [12]</td></tr>
<tr class="z"><td class="k">Struktur terhadap gangguan</td><td>H_r per daerah + pemilih</td><td>Satu struktur tetap</td><td>Struktur tetap layak pada 19 dari 23 kasus; per daerah dengan override layak pada 23 dari 23, kerugian maksimum 4,76 USD/jam pada E1 [11]</td></tr>
<tr><td class="k">Setpoint batas aktif</td><td>Back-off = galat E2</td><td>Tepat di batas</td><td>Tanpa back-off, galat ukur melanggar SP2; biaya back-off maksimum 0,81% ≤ 2% (tanda acak 1,54%) [13]</td></tr>
<tr class="z"><td class="k">Lapisan komposisi</td><td>FF-1/2/3 pada pengisian minimum; komposisi ditahan di x*(0)</td><td>Komposisi mengikuti x*(d); komposisi desain tetap</td><td>Pengisian menaikkan J (FF-3 +10,34, FF-1 +0,83, FF-2 +1,15 USD/jam per 0,1% inventori). Komposisi berubah dalam hitungan hari; menahan x*(0) rugi 2,0–25,2 USD/jam terhadap x*(d), menahan komposisi desain 122,2–190,0 [28]</td></tr>
<tr><td class="k">Model kilang di M2</td><td>Kuasi-tunak EO + lag</td><td>Optimasi ulang IPOPT; model dinamik penuh; linear per daerah</td><td>Newton rata-rata 12 ms, maks 18 ms pada 10 kasus (IPOPT 395 ms &gt; 100 ms); model dinamik penuh perlu volume peralatan yang tidak tersedia; model linear tidak menguji perpindahan daerah [42]</td></tr>
</table>
''', notes='''
Baris pertama dan kedua menjawab kenapa memakai kombinasi pengukuran dan kenapa per daerah. Baris keempat adalah keputusan komposisi: pengisian refrigeran selalu menambah biaya, dan komposisi berubah sangat lambat (konstanta waktu sekitar 6,9 hari), sehingga komposisi ditahan pada optimum titik nominal x*(0), bukan dikejar mengikuti setiap gangguan.
'''))

S.append(dict(sid='keputusan-2', tab='Desain', num='B300 3.2.4', label='Pilihan algoritma dan komponen (Tabel 4, bagian 2)',
              title='Keputusan desain: penalaan, perangkat, dan anggaran waktu', src='Sumber: [4], [15], [33], [42]', body='''
<table class="tbl">
<tr><th style="width:15%">Keputusan</th><th style="width:18%">Dipilih</th><th style="width:19%">Alternatif</th><th style="width:48%">Dasar pemilihan</th></tr>
<tr><td class="k">Penalaan PI</td><td>SIMC, τ_c = θ</td><td>Ziegler–Nichols</td><td>Pada loop T_LNG, ZN memberi IAE gangguan 0,61 vs 1,89 K·s, tetapi puncak MV 66% lebih besar, overshoot 68% vs 21%, dan M_s 2,74 vs 1,67 [15]</td></tr>
<tr class="z"><td class="k">Mikrokontroler</td><td>ESP32-DevKitC V4</td><td>STM32 Nucleo-F446RE</td><td>Milik tim; dua inti (kendali dan tampilan terpisah), FPU, 3 UART [33]</td></tr>
<tr><td class="k">Tampilan</td><td>OLED SSD1306 SPI</td><td>OLED I2C; LCD 16×2</td><td>Satu layar 1024 B: SPI 8 MHz ≈ 1 ms, I2C 400 kHz ≈ 23 ms; SPI memberi sinyal pilih-chip untuk SP4a; LCD 32 karakter tidak memuat status</td></tr>
<tr class="z"><td class="k">Tautan data</td><td>UART 460,8 kbaud</td><td>RS-485 Modbus RTU; CAN</td><td>Bingkai 2,7 ms dan dapat disadap TP1/TP2; RS-485 dan CAN perlu transceiver tanpa menambah uji SP</td></tr>
</table>
<div class="box" style="margin-top:20px">
<p class="h3b">Anggaran waktu SP3, dihitung dari bit henti bingkai I1 terakhir</p>
<p class="ct">Penerimaan DMA ≤ 0,5 ms + CRC dan validasi ≤ 0,2 ms + hitung c, PI, pemilih, pembatas ≤ 0,5 ms + antrean kirim ≤ 1 ms (satu tick FreeRTOS pada 1 kHz) = <b>≤ 2,2 ms</b>. Batas rancangan ≤ 10 ms, sepersepuluh tenggat 100 ms [ASUMSI, diukur dengan TP4 pada uji unit]. Tampilan dan rekaman di inti 0, kendali di inti 1.</p>
</div>
''', notes='''
SIMC dipilih walaupun Ziegler–Nichols memberi IAE lebih kecil, karena ZN membuat aktuator bergerak jauh lebih keras dan margin kestabilannya kecil (M_s 2,74, margin fasa 27°; SIMC 50°). Waktu layar: 128 × 64 piksel = 1024 byte; pada SPI 8 MHz sekitar 1 ms, pada I2C 400 kHz dengan bit ACK sekitar 23 ms.
'''))


def bar(pct, color):
    w = round(pct / 3.5 * 330)
    return (f'<div class="brow" style="gap:12px"><div class="btrack" style="width:330px;height:26px">'
            f'<div class="bfill" style="width:{w}px;height:26px;background:{color}"></div>'
            f'<div style="position:absolute;left:189px;top:-4px;width:3px;height:34px;background:#E4003B"></div></div>'
            f'<p class="bval" style="width:210px">{str(pct).replace(".", ",")}%</p></div>')


def group(lab, a, b):
    second = bar(b, '#83002C') if b is not None else ('<div class="brow" style="gap:12px"><div class="btrack" style="width:330px;height:26px">'
                                                      '<div style="position:absolute;left:189px;top:-4px;width:3px;height:34px;background:#E4003B"></div></div>'
                                                      '<p class="bval" style="width:210px">2 kasus tak layak</p></div>')
    return (f'<div class="row" style="gap:14px;align-items:center"><p class="blab" style="width:96px">{lab}</p>'
            f'<div class="stack" style="gap:6px">{bar(a, "#243746")}{second}</div></div>')


CHART = ''.join([group('0,4 K', 0.81, 1.54), group('0,6 K', 1.14, 2.29), group('0,8 K', 1.48, 3.15), group('1,28 K', 2.37, None)])

S.append(dict(sid='anggaran', tab='Desain', num='B300 3.2.4 · L4', label='Anggaran galat',
              title='Suhu LNG menentukan akurasi sensor yang diperlukan', src='Sumber: [4], [13], [24], [25], [31], [42]', body=f'''
<p class="tx" style="font-size:24px">Biaya back-off ≈ Σ λ_i·e_i: λ_i adalah harga bayangan batas aktif ke-i, yaitu kenaikan J bila batas digeser satu satuan (pengali IPOPT [31]); e_i adalah galat ukurnya pada E2 [24], [25]. Batas luas penukar kalor juga aktif, tetapi tanpa back-off.</p>
<div class="row" style="gap:40px;align-items:flex-start;margin-top:14px">
<div class="stack" style="width:1000px;gap:12px">
<table class="tbl" style="width:1000px">
<tr><th style="width:40%">Batas aktif</th><th style="width:24%">λ (USD/jam per satuan)</th><th style="width:16%">Galat e</th><th style="width:20%">λ·e (USD/jam)</th></tr>
<tr><td class="k">T_LNG ≤ −155 °C</td><td>242,1 per K</td><td>0,4 K</td><td class="r">96,8</td></tr>
<tr class="z"><td class="k">Superheat SR ≥ 10 K</td><td>27,9 per K</td><td>0,5 K</td><td>14,0</td></tr>
<tr><td class="k">Superheat PR MP / PR LP / LR</td><td>7,1 / 7,6 / 5,6 per K</td><td>0,5 K</td><td>3,6 / 3,8 / 2,8</td></tr>
<tr class="z"><td class="k">Daya motor LR ≤ 32 MW</td><td>32,7 per MW</td><td>0,16 MW</td><td>5,4</td></tr>
<tr><td class="k">Kondensasi PR (tekanan)</td><td>218,3 per bar</td><td>0,024 bar</td><td>5,2</td></tr>
<tr class="z"><td class="k">Tekanan buang SR ≤ 60 bar</td><td>7,6 per bar</td><td>0,024 bar</td><td>0,2</td></tr>
<tr class="tot"><td>Jumlah linear</td><td></td><td></td><td>131,8 (0,72%)</td></tr>
</table>
<p class="info">Simulasi 23 kasus pada 0,4 K: L_BO rata-rata 137,6, maks 147,9 USD/jam; tanda acak rata-rata 131,6 (0,72%), maks 281,4 (1,54%).</p>
</div>
<div class="stack" style="width:680px;gap:12px">
<p class="h3b">Biaya maksimum terhadap galat T_LNG (% J_opt)</p>
{CHART}
<p class="mut">Biru tua: galat bertanda sama (L_BO). Merah tua: tanda acak. Garis merah: 2%.</p>
</div>
</div>
<p class="note" style="margin-top:16px">SP1b dan SP1c terpenuhi sampai 0,8 K (L_BO 1,48%; rata-rata tanda acak 1,34%); desain memakai T_LNG ≤ 0,4 K agar kasus terburuk dengan tanda acak juga di bawah 2%. Elemen kelas B pada −196 °C (±1,28 K [24]) melanggar SP1b (2,37%); kalibrasi elemen bersama transmitter [ASUMSI, B400].</p>
''', notes='''
Harga bayangan suhu LNG jauh lebih besar dari batas lain: menggeser batas suhu LNG satu kelvin lebih dingin menaikkan biaya sekitar 242 USD per jam. Karena itu akurasi sensor suhu LNG yang menentukan back-off. Kelas B menurut IEC 60751: ±(0,30 + 0,005·|t|) K, pada −196 °C menjadi ±1,28 K.
'''))

SLIDES = S
