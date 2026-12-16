S = []

S.append(dict(sid='jadwal', tab='Jadwal', num='B300 4', label='Jadwal Pengerjaan',
              title='Jadwal EL4091: B400 minggu 17–22, B500 minggu 23–32', src='Sumber: [1], [4], [7], [34]', body='''
<div class="row" style="gap:36px;align-items:flex-start">
<img class="fig" src="/_blob/dd82f408434a4b1426f5986a75fad365" alt="Gantt chart EL4091 minggu proyek 17 sampai 32 dengan tugas A sampai O, jalur kritis, float, dan milestone B400 serta B500" style="width:1280px;height:670px">
<div class="stack" style="width:404px;gap:16px">
<p class="ct" style="width:404px"><b>Jalur kritis</b> (float 0): B → E → H → I → J → M → O dan C → F → H.</p>
<p class="ct" style="width:404px"><b>Milestone:</b> integrasi HIL akhir minggu 22 (B400) dan laporan B500 akhir minggu 32, sesuai rencana B100 [1].</p>
<p class="ct" style="width:404px">Uji waktu hitung Jetson (A) ditaruh di minggu pertama walaupun float-nya 4 minggu, karena hasilnya menentukan host model.</p>
<p class="ct" style="width:404px"><b>B</b> = Bennaya: model, kendali, uji proses. <b>Y</b> = Yoga: perangkat, komunikasi, uji waktu.</p>
<p class="mut" style="width:404px">WBS, jaringan aktivitas, dan kurva-S (38 orang-minggu) ada di B300 L7 [34].</p>
</div>
</div>
''', notes='''
Minggu 17 adalah minggu pertama EL4091. Jalur kritis dimulai dari format berkas parameter (B) dan model kilang virtual (C), karena firmware dan penalaan bergantung pada keduanya.
'''))

S.append(dict(sid='biaya', tab='Jadwal', num='B300 L5', label='Daftar komponen dan biaya',
              title='Biaya kas Rp1.312.200 dari batas Rp1.500.000', src='Sumber: [1], [4], [37]–[41]; harga katalog daring per tanggal akses, perangkat milik tim tidak menambah kas', body='''
<table class="tbl">
<tr><th style="width:22%">Komponen</th><th style="width:38%">Merek dan tipe</th><th class="c" style="width:7%">Jml</th><th style="width:13%">Harga (Rp)</th><th style="width:20%">Tempat</th></tr>
<tr><td class="k">Mikrokontroler</td><td>Espressif ESP32-DevKitC V4 WROOM-32D</td><td class="c">1</td><td>milik tim</td><td>–</td></tr>
<tr class="z"><td class="k">Mikrokontroler cadangan</td><td>Espressif ESP32-DevKitC V4 WROOM-32D</td><td class="c">1</td><td>81.500</td><td>CNC Store Bandung [39]</td></tr>
<tr><td class="k">Host model</td><td>NVIDIA Jetson Orin Nano Developer Kit</td><td class="c">1</td><td>milik tim</td><td>–</td></tr>
<tr class="z"><td class="k">Laptop perekam dan M1</td><td>milik anggota tim</td><td class="c">1</td><td>milik tim</td><td>–</td></tr>
<tr><td class="k">Tampilan</td><td>OLED 0,96" 128×64 SSD1306, 7 pin SPI</td><td class="c">1</td><td>31.000</td><td>Supreme ID [40]</td></tr>
<tr class="z"><td class="k">PCB papan antarmuka</td><td>FR4 full masking 10 × 10 cm (Rp1.200/cm²)</td><td class="c">3</td><td>360.000</td><td>Sirkuitku [37]</td></tr>
<tr><td class="k">Pasif dan konektor</td><td>LED 3 mm (4 warna), tombol taktil 6 × 6 mm, resistor, header</td><td class="c">1 paket</td><td>150.000</td><td>Tokoteknologi [38]</td></tr>
<tr class="z"><td class="k">Penganalisis logika</td><td>USB 24 MHz 8 kanal (sigrok/PulseView)</td><td class="c">1</td><td>89.700</td><td>Eltech Online [41]</td></tr>
<tr><td class="k">Enclosure dan dudukan</td><td>alokasi tim (B100)</td><td class="c">1</td><td>100.000</td><td>–</td></tr>
<tr class="z"><td class="k">Solder dan perakitan</td><td>fluks, pasta solder</td><td class="c">1 paket</td><td>150.000</td><td>CNC Store Bandung [39]</td></tr>
<tr><td class="k">Pengiriman</td><td>alokasi tim (B100)</td><td class="c">1</td><td>150.000</td><td>–</td></tr>
<tr class="z"><td class="k">Cadangan tak terduga</td><td>≈ 18% subtotal</td><td class="c">1</td><td>200.000</td><td>–</td></tr>
<tr class="tot"><td>Total kas</td><td>batas Rp1.500.000; sisa Rp187.800</td><td></td><td>1.312.200</td><td></td></tr>
</table>
''', notes='''
Pos terbesar adalah PCB papan antarmuka: tiga lembar 10 × 10 cm pada Rp1.200 per cm². Cadangan tak terduga Rp200.000 sekitar 18% dari subtotal Rp1.112.200.
'''))

S.append(dict(sid='kesimpulan', tab='Kesimpulan', num='Ringkasan', label='Posisi saat ini',
              title='Sudah terbukti, diuji di B500, dan masih terbuka', src='Sumber: [3], [4], [9], [19], [20], [21], [42]', body='''
<div class="row" style="gap:24px;align-items:stretch">
<div class="stack" style="width:557px;gap:0">
<p class="hdr n">Terpenuhi pada model v10</p>
<div class="box" style="flex:1">
<p class="ct">SP1: L_SOC maks 0,026% (E1); L_BO maks 0,81% dan rata-rata tanda acak 0,72% (E2).</p>
<p class="ct">SP1 komposisi: menahan x*(0) paling banyak 0,14% di atas J*(x*(d)).</p>
<p class="ct">SP2: nol pelanggaran batas pada 23 dari 23 kasus D.</p>
<p class="ct">SP7: semua butir konsistensi lulus; selisih daya terhadap Jensen–Skogestad −0,92% (target ±1%) [9].</p>
</div>
</div>
<div class="stack" style="width:557px;gap:0">
<p class="hdr b">Diukur pada HIL di B500</p>
<div class="box" style="flex:1">
<p class="ct">SP3 tenggat perintah: rancangan 2,2 ms, batas 100 ms.</p>
<p class="ct">SP4 status dan kemudahan: 5 peserta, tugas T1–T3.</p>
<p class="ct">SP5 cadangan: rancangan ≤ 210 ms, batas 300 ms.</p>
<p class="ct">SP6 rekaman dan ulangan; SP8 ketahanan dan uji batas (kapasitas model ≈ 107,8% pada air laut 9 °C).</p>
</div>
</div>
<div class="stack" style="width:557px;gap:0">
<p class="hdr m">Masih terbuka</p>
<div class="box" style="flex:1">
<p class="ct">Titik keluar tiap loop yang menyeimbangkan pengisian, dan ada tidaknya sumber C2/C3; keduanya menentukan komposisi yang dapat dicapai.</p>
<p class="ct">Titik masuk aliran "from System 27" ke loop PR serta titik ambil FF-1 dan FF-2.</p>
<p class="ct">Rating motor 65/32/65 MW dibaca sebagai daya poros [20], [21], sedangkan [19] menulis MWe; bila daya listrik, J naik ≈ 32–35 USD/jam.</p>
<p class="ct">Galat T_LNG ≤ 0,4 K pada instrumen nyata [ASUMSI, B400].</p>
</div>
</div>
</div>
<div class="lead" style="margin-top:20px"><p class="lead-k">Permohonan</p><p class="lead-v">Persetujuan spesifikasi B200 dan desain K-A B300 untuk dilanjutkan ke B400 pada minggu 17.</p></div>
''', notes='''
Kolom kiri adalah hasil model yang sudah dihitung, dengan angka yang sama seperti di slide verifikasi. Kolom tengah adalah spesifikasi perangkat yang hanya bisa diukur setelah papan dan firmware ada. Kolom kanan adalah data kilang yang belum dapat dipastikan dari literatur dan akan dikonfirmasi ke pembimbing industri.
'''))

S.append(dict(sid='fmea', tab='Lampiran', num='B300 L6', label='Mode kegagalan dan uji',
              title='Setiap mode kegagalan punya deteksi, respons, dan uji', src='Sumber: [4], [42]', body='''
<table class="tbl">
<tr><th style="width:27%">Kegagalan</th><th style="width:25%">Deteksi</th><th style="width:32%">Respons</th><th style="width:16%">Uji</th></tr>
<tr><td class="k">Tautan I1 putus atau terlambat</td><td>Umur data &gt; 200 ms (tugas 10 ms)</td><td>BACKUP ≤ 300 ms; tahan setpoint</td><td>T-SP5</td></tr>
<tr class="z"><td class="k">Bingkai rusak</td><td>CRC-16</td><td>Tolak; BACKUP bila berulang</td><td>T-SP5, T-SP8b</td></tr>
<tr><td class="k">Bias sensor ≤ E2</td><td>–</td><td>Ditanggung back-off</td><td>T-SP2</td></tr>
<tr class="z"><td class="k">Bias sensor ±5%</td><td>Tidak selalu terdeteksi</td><td>Dilaporkan; pencegahan oleh proteksi kilang</td><td>T-SP8b</td></tr>
<tr><td class="k">Berkas parameter salah</td><td>CRC-32 dan rentang</td><td>FAULT; tidak masuk AUTO</td><td>T-SP8c</td></tr>
<tr class="z"><td class="k">Firmware macet</td><td>Watchdog tugas 1 s</td><td>Restart ke INIT; M2.2 menahan setpoint</td><td>T-SP5</td></tr>
<tr><td class="k">Perpindahan daerah bolak-balik</td><td>Hitung perpindahan per jam</td><td>Histeresis 2e, tunda ≥ 60 s</td><td>T-SP8b</td></tr>
<tr class="z"><td class="k">Integrator jenuh</td><td>Pemilih tidak aktif</td><td>Pelacakan integrator</td><td>T-SP1, T-SP2</td></tr>
<tr><td class="k">Analyser komposisi gagal</td><td>Nilai beku atau di luar rentang</td><td>M3.7 menahan laju pengisian terakhir; alarm</td><td>T-SP8b</td></tr>
<tr class="z"><td class="k">Model di luar rezim (10 kasus D)</td><td>Audit fasa SP7</td><td>Kasus dilaporkan; rezim diperluas di B400</td><td>T-SP7</td></tr>
</table>
''', notes='''
Baris terakhir menjawab pertanyaan tentang sepuluh kasus D yang tidak dipakai: model mendeteksinya lewat audit fasa, melaporkannya, dan rezim fasa akan diperluas pada B400.
'''))

R = [
    'Tim TA TA2627.01.038, “Variabel kendali untuk operasi optimal pada kilang LNG berjenjang dengan fluida campuran,” Dokumen B100-TA2627.01.038, Rev. 2, Prodi Teknik Elektro ITB, 29 Okt. 2026.',
    'Tim TA TA2627.01.038, salindia Monev EL4090, draft 13, Prodi Teknik Elektro ITB, 29 Okt. 2026.',
    'Tim TA TA2627.01.038, “Spesifikasi,” Dokumen B200-TA2627.01.038, revisi 002, Prodi Teknik Elektro ITB, 16 Des. 2026.',
    'Tim TA TA2627.01.038, “Desain sistem,” Dokumen B300-TA2627.01.038, revisi 001, Prodi Teknik Elektro ITB, 16 Des. 2026.',
    'Prodi Teknik Elektro ITB, Pedoman Pelaksanaan Tugas Akhir Capstone Prodi Teknik Elektro, versi Okt. 2026, hlm. 9–13 dan §3.3.6.',
    'Tim Pengajar EL4090, “Engineering specification & verification,” bahan kuliah EL4090, STEI ITB, Mar. 2026.',
    'R. M. Ford dan C. S. Coulston, Design for Electrical and Computer Engineers: Theory, Concepts, and Practice. Open textbook, CC BY-NC-SA 4.0, 2024, Bab 3, 5–7, dan 10.',
    'IEEE Guide for Developing System Requirements Specifications, IEEE Std 1233-1998, 1998.',
    'J. B. Jensen dan S. Skogestad, “Optimal operation of a mixed fluid cascade LNG plant,” dalam Computer Aided Chemical Engineering, vol. 21 (ESCAPE-16/PSE 2006). Elsevier, 2006, hlm. 1569–1574.',
    'A. Verheyleweghen dan J. Jäschke, “Self-optimizing control of an LNG liquefaction plant,” J. Process Control, vol. 74, hlm. 63–75, 2019.',
    'M. G. Jacobsen dan S. Skogestad, “Active constraint regions for optimal operation of chemical processes,” Ind. Eng. Chem. Res., vol. 50, no. 19, hlm. 11226–11236, 2011.',
    'V. Alstad, S. Skogestad, dan E. S. Hori, “Optimal measurement combinations as controlled variables,” J. Process Control, vol. 19, no. 1, hlm. 138–148, 2009.',
    'M. S. Govatsmark dan S. Skogestad, “Selection of controlled variables and robust setpoints,” Ind. Eng. Chem. Res., vol. 44, no. 7, hlm. 2207–2217, 2005.',
    'S. Skogestad, “Control structure design for complete chemical plants,” Comput. Chem. Eng., vol. 28, no. 1–2, hlm. 219–234, 2004.',
    'S. Skogestad, “Simple analytic rules for model reduction and PID controller tuning,” J. Process Control, vol. 13, no. 4, hlm. 291–309, 2003.',
    'K. J. Åström dan R. M. Murray, Feedback Systems: An Introduction for Scientists and Engineers, ed. ke-2. Princeton Univ. Press, 2021, Bab 11.',
    'A. Verheyleweghen, “Modelling and simulation of a two-stage refrigeration cycle,” tesis M.Sc., NTNU, Trondheim, 2015.',
    'thinkstep AG, Greenhouse Gas Intensity of Natural Gas, v1.0, untuk NGVA Europe, 2017, hlm. 51.',
    'A. Bernocchi dkk., “Simulating Snøhvit compressors: Part one,” LNG Industry, Autumn 2007, hlm. 47–52.',
    'Siemens Energy, “All-electric LNG maximizes process control in the Arctic,” Gas Processing &amp; LNG, Mar./Apr. 2020.',
    'IEC 60034-1:2004, Rotating Electrical Machines – Part 1: Rating and Performance, klausul 5.5.3 (salinan IS/IEC 60034-1:2004).',
    'S. Mosbergvik, “Statoil to begin Snøhvit LNG operations by yearend 2007,” Oil &amp; Gas Journal, 9 Apr. 2007.',
    'T.-V. Nguyen, E. D. Rothuizen, W. B. Markussen, dan B. Elmegaard, “Development, modelling and evaluation of a small-scale gas liquefaction plant,” dalam Proc. ECOS 2017, §3.3.',
    'Emerson, Rosemount 214C Temperature Sensors, lembar data 00813-0500-2654 (akurasi elemen pada −100 °C dan −196 °C).',
    'Emerson, Rosemount 3051 Pressure Transmitter, lembar data 00813-0105-4001 (akurasi acuan 0,04% rentang).',
    'U.S. EPA, GHG Emission Factors Hub, Tabel 1, 2024 (gas alam 53,06 kg CO₂/MMBtu HHV).',
    'NTNU, “Rotating equipment Snøhvit LNG main power supply,” slide kuliah TEP10 (efisiensi termal turbin gas 42%).',
    'Tim TA TA2627.01.038, “Komposisi refrigeran sebagai variabel operasi,” dokumen kerja equipment/06, repositori proyek, 16 Des. 2026.',
    'T. L. Saaty, “Decision making with the analytic hierarchy process,” Int. J. Services Sciences, vol. 1, no. 1, hlm. 83–98, 2008.',
    'J. A. E. Andersson, J. Gillis, G. Horn, J. B. Rawlings, dan M. Diehl, “CasADi: A software framework for nonlinear optimization and optimal control,” Math. Program. Comput., vol. 11, hlm. 1–36, 2019.',
    'A. Wächter dan L. T. Biegler, “On the implementation of an interior-point filter line-search algorithm for large-scale nonlinear programming,” Math. Program., vol. 106, no. 1, hlm. 25–57, 2006.',
    'NVIDIA, “Jetson Orin Nano Developer Kit: Quick start guide,” docs.nvidia.com, diakses 29 Okt. 2026.',
    'Espressif Systems, “ESP-IDF programming guide: UART, ESP32,” docs.espressif.com, diakses 29 Okt. 2026.',
    'J. Lienig dan H. Bruemmer, Fundamentals of Electronic Systems Design. Cham: Springer, 2017, §2.3.5–2.3.6.',
    'Tim Pengajar EL4090, “Desain sistem B300-A: konsep, arsitektur, dekomposisi,” bahan kuliah EL4090, STEI ITB, 2026.',
    'Tim Pengajar EL4090, “Desain sistem B300-B: model tingkah laku dan jadwal,” bahan kuliah EL4090, STEI ITB, 2026.',
    'Sirkuitku, “Layanan cetak PCB: FR4 full masking Rp1.200/cm²,” sirkuitku.com, diakses 29 Okt. 2026.',
    'Tokoteknologi, katalog komponen elektronik, tokoteknologi.com, diakses 29 Okt. 2026.',
    'CNC Store Bandung, katalog ESP32-DevKitC V4 WROOM-32D (Rp81.500) dan perlengkapan solder, tokopedia.com/cncstorebandung, diakses 15 Des. 2026.',
    'Supreme ID, “0.96 inch 7-pin IIC/SPI OLED display 128x64,” tokopedia.com/supreme, diakses 15 Des. 2026.',
    'Eltech Online, “USB logic analyzer 24 MHz 8 ch,” tokopedia.com/eltech-online, diakses 15 Des. 2026.',
    'Tim TA TA2627.01.038, model kilang v10 (model/v10/results), repositori proyek github.com/sundaysiagian/830102726, 16 Des. 2026.',
]
assert len(R) == 42


def refcol(a, b):
    items = ''.join(f'<p class="ct" style="width:830px;font-size:24px;line-height:1.3"><b>[{i + 1}]</b> {R[i]}</p>' for i in range(a, b))
    return f'<div class="stack" style="width:830px;gap:10px">{items}</div>'


for k, (a, b) in enumerate([(0, 14), (14, 28), (28, 42)]):
    m = (a + b) // 2
    S.append(dict(sid=f'ref-{k + 1}', tab='Lampiran', num='Pustaka', label=f'Daftar pustaka ({k + 1}/3)',
                  title=f'Referensi [{a + 1}]–[{b}]', src='', body=f'''
<div class="row" style="gap:60px;align-items:flex-start">{refcol(a, m)}{refcol(m, b)}</div>
''', notes='Nomor referensi sama di semua slide.'))

SLIDES = S
