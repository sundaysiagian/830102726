"""B300-TA2627.01.038-002 (Desain sistem alat uji HIL) on the ITB B300-2026 template.
usage: python3 b300.py out.docx [pages] [toc.json]"""
import json
import sys

from common import (D, SPEC, WIDTH, Builder, ROOT, R, f, cover, history, abbreviations, abbr_used, ABBR, heading,
                    clear_section, paras, table, figure, fix_headers, REFS, add_runs)

OUT = sys.argv[1]
PAGES = sys.argv[2] if len(sys.argv) > 2 else 'XX'
TOC = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None

b = Builder(str(ROOT / 'course' / 'templates' / 'B300-2026.docx'))
d = b.doc
cover(b, 'DESAIN SISTEM', 'B300-TA2627.01.038', '002', 'B300-TA2627.01.038-002', PAGES)
history(b, [
    ('001, 16 Desember 2026, Tim TA', 'Desain lapisan setpoint SOC, lapisan komposisi refrigeran, dan rencana HIL awal.'),
    ('002, 20 Desember 2026, Tim TA', 'Desain alat uji hardware-in-the-loop: arsitektur dua board (A3), board kilang dan board '
     'pengendali, rantai sinyal analog, panel gangguan, anggaran error, latensi, dan daya, BOM, serta jadwal sampai B500. Bahasa '
     'disesuaikan dengan B100 dan setiap istilah dijelaskan saat pertama dipakai.'),
])

sub, cont, total, _ = D.bom_totals()
cp = D.cpm()

# ------------------------------------------------------------------ 1 Pengantar
h = heading(b, 'Ringkasan Isi Dokumen', 2)
clear_section(b, h)
paras(b, h, [
    'Dokumen ini menerjemahkan 45 spesifikasi pada B200 revisi 003 menjadi desain alat uji hardware-in-the-loop (HIL), yaitu alat yang '
    'menjalankan sistem kendali Self-Optimizing Control (SOC) di perangkat keras sungguhan sementara kilang liquefied natural gas (LNG) Hammerfest diwakili '
    'model. Kilang ini mendinginkan gas dengan tiga siklus refrigeran, yaitu precooling (PR), liquefaction (LR), dan subcooling (SR). Dari lima arsitektur yang dibandingkan, arsitektur A3 dipilih dengan skor 4,20. Arsitektur ini memakai dua embedded board '
    '(komputer kecil di dalam alat) yang tersambung lewat kabel sinyal analog dan link serial Universal Asynchronous Receiver-Transmitter '
    '(UART).',
    'Board pertama (Jetson Orin Nano Super Developer Kit, milik tim) menjalankan model dinamik kilang yang dihitung ulang setiap 50 ms (periode hitung Δt). '
    'Pilihan ini masih bersyarat sampai waktu hitungnya diukur pada Proof of Concept (PoC), yaitu uji awal sebelum prototipe lengkap. '
    'Board kedua (ESP32-DevKitC V4) menjalankan sistem kendali: lapisan SOC setiap 1 s, lima loop pengendali proporsional-integral (PI) '
    'setiap 100 ms, pembatas, kendali rasio aliran pengisi refrigeran FF-1/2/3 pada ketiga siklus, dan pengelola mode.',
    f'Sinyal analog melewati digital-to-analog converter (DAC), kabel, filter, lalu analog-to-digital converter (ADC). Error saluran ukur '
    f'dalam rancangan ini 3,24 mV atau 0,11% rentang, jauh di bawah batas 1%, dan perintah keluar 11,1 ms setelah data valid diterima, '
    f'di bawah batas 100 ms. Daya maksimum 26,0 W dari batas 30 W, anggaran tunai {D.rp(total)} dari batas Rp1,5 juta, dan jalur kritis '
    f'jadwal selesai satu minggu sebelum Monev B500.',
])
h = heading(b, 'Tujuan Penulisan dan Aplikasi/Kegunaan Dokumen', 2)
clear_section(b, h)
paras(b, h, [
    'Dokumen B300 ini menetapkan konsep dan desain alat uji sampai tingkat yang cukup untuk diimplementasikan di B400, yaitu arsitektur, '
    'pembagian fungsi, antarmuka, perilaku, pilihan komponen, serta jadwal pengerjaan dan pengujian sampai akhir Tugas Akhir II [4]. '
    'Setiap keputusan desain ditelusuri ke spesifikasi B200. Angka yang belum memiliki sumber luar ditandai [ASUMSI] dan akan diukur '
    'pada PoC atau B400.',
])
ref_anchor = heading(b, 'Referensi', 2)
clear_section(b, ref_anchor)
ref_anchor = b.after(ref_anchor, 'REFS')

# ------------------------------------------------------------------ 2 Konsep sistem
h = heading(b, 'Pilihan Sistem', 2)
clear_section(b, h)
x = paras(b, h, [
    'Gambar 1 menunjukkan alat uji sebagai satu sistem (diagram level 0), tanpa nama komponen. Pengguna memuat file konfigurasi '
    'struktur kendali, memilih skenario gangguan proses, menjalankan uji, memberi gangguan sinyal dari panel, lalu mengunduh log dan '
    'indeks kinerja. File konfigurasi berisi matriks H, setpoint c_s, aturan daerah operasi, setelan PI, dan target rasio. Alat '
    'berjalan tanpa laptop, karena status tampil di layar, lampu LED, dan dashboard web di ponsel.',
])
x = figure(b, x, 'level0.png', 'Gambar 1 Diagram level 0 alat uji sistem kendali')
x = paras(b, x, [
    '**Skenario penggunaan.** Pengguna (1) memasang alat dalam ≤ 15 menit (S28), (2) memuat konfigurasi dalam ≤ 5 menit (S22), (3) '
    'memilih skenario gangguan proses, (4) menjalankan uji sambil memberi gangguan sinyal dan memantau status, lalu (5) mengunduh log '
    'dan indeks kinerja. Ada tiga kondisi khusus. Bila data tidak valid, pengendali masuk mode cadangan BACKUP dalam ≤ 300 ms (S06). Bila '
    'kabel putus disimulasikan, kejadiannya tercatat di log. Bila permintaan gas mencapai 110%, pengendali menurunkan laju gas ke '
    'kapasitas model (S42).',
    '**Algoritma utama.** SOC menjaga gabungan pengukuran c = Hy pada nilai tetap, dengan y adalah 17 pengukuran dan H adalah matriks '
    'bobot yang dipilih sesuai daerah operasi, yaitu rentang kondisi dengan kumpulan batas aktif yang sama (R1: 4 controlled variable '
    'atau CV, R2: 3 CV) [9], [12], [13]. Di bawahnya, lima loop PI mengatur superheat (selisih suhu gas isap terhadap titik embunnya) '
    'sh1–sh4 dan suhu LNG T_LNG, sedangkan selektor min/maks menjaga batas proses dan kendali rasio FF-1/2/3 mengatur aliran pengisi '
    'refrigeran. Di board kilang, model dinamik diturunkan dari model v10 (persamaan keadaan Peng–Robinson), sehingga keadaan tunaknya '
    'sama dengan v10 dan respons tiap loop sama dengan hasil identifikasi dinamika v10 [9].',
])

h = next(p for p in d.paragraphs if p.style.name == 'Heading 2' and p.text.strip().startswith('Analisis'))
for r in list(h.runs):
    r._r.getparent().remove(r._r)
add_runs(h, 'Analisis')
clear_section(b, h)
h = heading(b, 'Metode Analisis', 3)
clear_section(b, h)
W = D.crit_weights()
x = paras(b, h, [
    'Alternatif dibandingkan dengan matriks keputusan berbobot [8], [31]. Tiga syarat gugur diperiksa lebih dulu, dan alternatif yang '
    'gugur tidak diberi skor: G1 bukan perangkat lunak murni di PC [4], G2 anggaran tunai ≤ Rp1,5 juta [1], dan G3 berjalan tanpa laptop '
    f'[3]. Skala skornya: {D.RUBRIC}.',
    'Bobot kriteria tidak dipilih bebas. Bobot kebutuhan N1–N5 dihitung dengan Analytic Hierarchy Process (AHP) pada B100, dengan '
    'consistency ratio (CR) ≈ 0,002 [1]. Bobot ini lalu dibagikan ke kriteria menurut baris spesifikasi yang dicakup tiap kriteria, '
    'seperti pada house of quality (Tabel 1).',
])
rows = [('Kode', 'Kriteria', 'Spesifikasi yang dilayani', 'Bobot')]
for (k, name, ids), w in zip(D.CRIT, W):
    rows.append((k, name, ', '.join(ids), f(w, 2)))
table(b, x, 'Tabel 1 Kriteria dan bobot', rows, [1.2, 5.0, 7.6, 1.6], size=8.5, align_center_cols=(0, 3))

h = heading(b, 'Analisis konsep', 3)
clear_section(b, h)
rows = [('Alt.', 'Arsitektur', 'G1', 'G2', 'G3', 'K1', 'K2', 'K3', 'K4', 'K5', 'K6', 'Skor')]
for a in D.ARCH:
    ok = all(a[2])
    sc = [str(v) if ok else '–' for v in a[3]]
    tot = f(D.wsum(W, a[3]), 2) if ok else 'gugur'
    rows.append((a[0], a[1].replace('PLC industri', 'Programmable logic controller (PLC) industri'), *['✓' if g else '✗' for g in a[2]], *sc, tot))
x = table(b, h, 'Tabel 2 Matriks keputusan arsitektur', rows,
          [1.0, 4.9, 0.8, 0.8, 0.8, 0.8, 0.8, 0.8, 0.8, 0.8, 0.8, 2.3], size=8.5,
          align_center_cols=tuple(range(2, 12)))
x = paras(b, x, [
    'A1 (software-in-the-loop, semuanya di satu komputer) gugur di G1 dan G3. A4 (PLC industri) gugur di G2 walaupun paling realistis. A3 mendapat skor '
    'tertinggi (4,20), di atas A5 dengan link digital saja (3,60) dan A2 dengan satu board (3,24). Pada analisis sensitivitas, A3 tetap '
    'teratas walaupun tiap bobot diubah ±20%. Bila bobot K1 dipotong setengah, A3 mendapat 4,11 dan A5 3,78; tanpa K1, keduanya 4,00. Jadi, keunggulan '
    'A3 atas A5 seluruhnya datang dari efek sinyal analog fisik, dan efek itulah yang ingin diukur alat ini.',
])

h = heading(b, 'Sistem yang akan dikembangkan', 2)
clear_section(b, h)
x = paras(b, h, [
    'Sistem yang dikembangkan adalah A3, yaitu dua board di dalam satu kotak (enclosure). Empat sinyal ukur dan dua sinyal perintah '
    'melewati rantai sinyal analog fisik, sedangkan sinyal lainnya dikirim lewat link digital UART (Gambar 2). Batas sistemnya sama '
    'dengan level 0; kotak alat uji hanya dibuka menjadi modul M1–M6.',
])
x = figure(b, x, 'level1.png', 'Gambar 2 Diagram level 1 (arsitektur A3)')

# ------------------------------------------------------------------ 3 Desain sistem
h = heading(b, 'Desain Sistem', 1)
clear_section(b, h)
paras(b, h, [
    'Desain diuraikan dari atas ke bawah, mulai dari modul M1–M6 hingga fungsi di dalam board pengendali (M3.1–M3.7). Keputusan desain '
    'utamanya adalah pembagian loop, waktu sampling, pilihan board dan konverter, serta anggaran error, latensi (jeda waktu), dan daya.',
])
h = heading(b, 'Dekomposisi Fungsi Sistem', 2)
clear_section(b, h)
for t in list(d.tables):
    if t.rows and t.rows[0].cells[0].text.strip() == 'Fungsi':
        b.drop(t)
x = paras(b, h, ['Tabel 3 memberi fungsi, masukan, dan luaran tiap modul. Saluran AI1–AI4 adalah sinyal analog yang masuk ke board pengendali '
                 '(nilai ukur), AO1–AO2 adalah sinyal analog yang keluar darinya (perintah), dan D1–D4 adalah frame digital lewat UART. '
                 'Gambar 3 menguraikan board pengendali sampai tingkat fungsi.'])
rows = [('Modul', 'Fungsi', 'Masukan', 'Luaran'),
        ('M1 Enclosure', 'Wadah, panel depan, ventilasi, label “Konsep, bukan data kilang”', 'modul M2–M6', 'alat siap pakai di meja lab (S31, S32, S36)'),
        ('M2 Board kilang', 'Model dinamik Δt 50 ms (M2.1); loop tekanan pc1–pc3 (M2.2); skenario gangguan proses (M2.3); injeksi noise '
                            'dan valve macet (M2.4); file, log, dashboard ponsel (M2.5); indeks kinerja J − J*, overshoot, steady-state error (M2.6)',
         'AO1–AO2, D2, D4, D3 file, tombol menu, sakelar M5', 'AI1–AI4 (lewat DAC), D1, D3, log, status'),
        ('M3 Board pengendali', 'Validasi dan kalibrasi (M3.1); c = Hy tiap 1 s (M3.2); 5 loop PI + selektor tiap 100 ms (M3.3); pembatas '
                                'dan back-off (M3.4); pengelola mode (M3.5); log (M3.6); kendali rasio FF-1/2/3 (M3.7)',
         'AI1–AI4 (lewat ADC), D1, D3, tombol', 'AO1–AO2 (lewat DAC), D2, D4, layar dan LED'),
        ('M4 Rantai sinyal', 'DAC 12 bit → buffer → kabel twisted pair 1 m → filter resistor-kapasitor (RC) 1 kΩ, 10 µF, fc ≈ 16 Hz → ADC 16 bit, 250 sampel/s',
         'nilai digital dari board pengirim', 'nilai terbaca di board penerima, dengan error fisik'),
        ('M5 Panel gangguan', '4 sakelar putus AI1–AI4, bias 5 posisi ±5% rentang, sakelar noise, valve macet, UART putus',
         'setelan pengguna', 'gangguan sinyal; posisi sakelar tercatat di log (S19–S21)'),
        ('M6 Daya', 'Adaptor 19 V 45 W untuk board kilang, adaptor 5 V 2 A untuk sisi pengendali, polyfuse, sakelar utama',
         'listrik dari 2 adaptor di luar enclosure', '19 V, 5 V, 3,3 V arus searah (DC) (S30, S33, S34)')]
x = table(b, x, 'Tabel 3 Fungsi, masukan, dan luaran modul', rows, [2.6, 6.6, 3.1, 3.1], size=8.5)
x = figure(b, x, 'dfd.png', 'Gambar 3 Data flow diagram board pengendali (M3)')
x = paras(b, x, [
    '**Pembagian loop.** Loop tekanan pc1–pc3 (konstanta waktu τ 0,92–1,19 s [9]) dijalankan board kilang sebagai bagian lapangan, '
    'seperti pengendali lokal di kilang. Board pengendali menutup lima loop suhu (superheat sh1–sh4 dan T_LNG), lapisan SOC, selektor, '
    'dan kendali rasio.',
    '**Antarmuka.** Empat sinyal ukur (T_LNG, superheat SR, tekanan keluaran kompresor PR, daya motor LR) dan dua sinyal perintah '
    'melewati jalur analog 0–3,0 V di dalam sistem 3,3 V. Sisanya dikirim lewat UART 3,3 V, 460,8 kbaud, dua arah, dengan kabel 1 m '
    '(Lampiran C). Setiap frame berisi header, nomor urut, jenis, panjang, data, dan cyclic redundancy check (CRC-16), yaitu kode untuk '
    'mendeteksi data rusak; frame yang berumur lebih dari 200 ms dianggap tidak valid. Frame D1 (120 B) butuh 2,6 ms dan D2 (68 B) '
    '1,5 ms, keduanya kurang dari 5% periode scan.',
])

h = heading(b, 'Pemodelan Tingkah Laku Sistem', 2)
clear_section(b, h)
x = paras(b, h, [
    '**Pengelola mode (M3.5).** Board pengendali memiliki lima mode (Gambar 4). Setelah dinyalakan, alat berada di INIT dan masuk '
    'MANUAL bila konfigurasi valid (kode hash cocok) dan kalibrasi lulus. Dari MANUAL, tombol mode memindahkan alat ke AUTO bila data '
    'valid. Perpindahan AUTO ke MANUAL berlangsung tanpa lonjakan, karena PI mengikuti keluaran manual (tracking) [26]. Bila data tidak '
    'valid (umur > 200 ms, CRC salah, atau di luar rentang), alat pindah dari AUTO ke BACKUP, yang menahan perintah valid terakhir paling '
    'lama 10 s [1], lalu ke FAULT. Hash yang berubah, kalibrasi gagal, watchdog (penanda program macet), atau suhu board berlebih membawa mode apa pun ke FAULT, '
    'dan FAULT hanya dapat ditinggalkan lewat reset.',
])
x = figure(b, x, 'state.png', 'Gambar 4 State diagram pengelola mode (M3.5)')
x = paras(b, x, [
    '**Urutan dalam satu siklus kendali (Gambar 5).** Scan board pengendali dipicu oleh frame D1 yang tiba setiap 100 ms, sehingga data '
    'tidak perlu menunggu satu siklus scan penuh. Sejak data valid diterima sampai perintah keluar, waktu yang dibutuhkan 11,1 ms '
    '(S05 ≤ 100 ms). Umur frame diperiksa setiap 10 ms, sehingga dua frame yang hilang membawa pengendali ke BACKUP dalam ≤ 220 ms '
    '(S06 ≤ 300 ms).',
])
x = figure(b, x, 'timing.png', 'Gambar 5 Urutan kejadian dalam satu siklus kendali 100 ms')
x = paras(b, x, [
    '**Waktu sampling.** Waktu tunda (θ) terkecil di antara loop yang ditutup pengendali adalah 0,28 s, pada superheat sh3 [9]. Dengan '
    'aturan penyetelan SIMC (Skogestad internal model control), τc = θ [14], sampling 100 ms menambah tunda sekitar Ts/2 = 50 ms, atau '
    '18% θ. Lapisan SOC dan rasio cukup diperbarui setiap 1 s karena konstanta waktunya ≥ 10 s. Model kilang dihitung setiap Δt = 50 ms, '
    'yaitu separuh periode scan dan ≤ θ terkecil/5 (S39); hasilnya dibandingkan lagi dengan Δt 25 dan 12,5 ms. ADC mencuplik 250 '
    'sampel/s bergiliran di 4 saluran, pengendali merata-rata 6 sampel (≈ 96 ms), dan filter RC (resistor-kapasitor) fc ≈ 16 Hz menahan '
    'aliasing, yaitu sinyal cepat yang terbaca seolah lambat. Tunda jalur ukur total sekitar 10 + 48 + 25 + 50 ≈ 133 ms, atau 47% θ terkecil. Karena itu, PI disetel dengan tunda '
    'efektif θ_eff = θ + 0,13 s.',
])

x = paras(b, x, [
    '**Pilihan komponen.** Jetson Orin Nano Super Developer Kit (milik tim) dipilih sebagai board kilang dengan skor 4,38, bersyarat '
    'sampai S01 diukur pada PoC; Raspberry Pi 3B dipakai hanya bila lulus S01. ESP32-DevKitC V4 dipilih sebagai board pengendali (4,49) '
    'karena sistem operasi waktu nyata FreeRTOS menjamin periode scan yang tetap. ADC 16 bit ADS1115 dan DAC 12 bit MCP4725 memenuhi S07 '
    'dan S08 menurut hitungan. Sebaliknya, ADC internal ESP32 gagal S07, dan MCP4728 gugur karena hanya dapat dibeli lewat impor. '
    'Kalibrasi 11 titik dijalankan setiap alat dinyalakan (Lampiran A).',
    '**Verifikasi desain.** Error saluran ukur dalam rancangan ini 3,24 mV atau 0,11% rentang, dengan cadangan ≈ 9× terhadap batas S07 '
    '1%. Perintah keluar 11,1 ms setelah data valid diterima (S05 ≤ 100 ms), daya maksimum 26,0 W (S30 ≤ 30 W), dan enclosure '
    '250 × 190 × 80 mm dengan massa ≈ 1,11 kg memenuhi S31 dan S32. Satu hal belum terpenuhi oleh konveksi alami saja: suhu di dalam '
    'enclosure naik ≈ 18 K, di atas S36 TA 15 K, sehingga aliran udara kipas board kilang diperlukan. Rinciannya ada di Lampiran B, '
    'sedangkan daftar sinyal, diagram alir board kilang, dan peta pin ada di Lampiran C.',
])

# ------------------------------------------------------------------ 4 Jadwal
h = heading(b, 'Jadwal Pengerjaan', 1)
clear_section(b, h)
crit_path = [k for k, v in cp.items() if v[4] <= 1 and k not in ('1.1', '2.1', '3.5', '3.4.1')]
x = paras(b, h, [
    'Gambar 6 memuat rencana implementasi dan pengujian sampai akhir Tugas Akhir II. Nomor tugas seperti 2.2 atau 3.1 mengikuti '
    'work breakdown structure (WBS), yaitu rincian pekerjaan proyek. Minggu L1–L4 adalah libur semester (21 Des. '
    '2026–11 Jan. 2027), dan minggu pertama EL4091 (W1) jatuh pada 18 Jan. 2027 [ASUMSI]. Penanggung jawab ditulis B untuk Bennaya dan Y '
    'untuk Yoga. Monitoring dan evaluasi (Monev) B400 berlangsung di W7, Monev B500 di W14, dan seluruh dokumen B ditandatangani di W16 '
    '[4]. Libur Idulfitri (≈ 9 Mar. 2027, W8) menambah satu minggu pada tugas yang melewatinya [34].',
])
x = figure(b, x, 'gantt.png', 'Gambar 6 Gantt chart sampai B500')
x = paras(b, x, [
    'Jalur kritis, yaitu rangkaian tugas dengan waktu longgar (float) ≤ 1 minggu, adalah 2.2 → 3.1 → 3.2 → 3.7 → 3.8 → 3.9 → 4.1.1 → 4.1.2 → 4.4 → 5.1 → 5.2. Papan rangkaian cetak (PCB) baru dipesan setelah PoC '
    'rantai sinyal lulus (3.1 bergantung pada 2.2). Bila PCB baru tiba setelah 4 minggu, float jalur kritis habis; mitigasinya adalah '
    'rantai sinyal sementara di PCB lubang (Lampiran E).',
])
rows = [('Proof of concept', 'Setup uji', 'Kriteria lulus', 'Kapan'),
        ('Demonstrasi end-to-end: 1 loop tertutup (T_LNG)', 'board kilang → DAC → kabel → ADC → board pengendali → perintah → board kilang',
         'loop berjalan 10 menit; kabel dicabut → BACKUP lalu FAULT; log bisa diunduh', 'W1'),
        ('Model dinamik di board kilang (S01)', 'Δt 50 ms, pin uji TP1 + logic analyzer (perekam sinyal digital)', 'waktu hitung ≤ 10% dari Δt pada beban penuh', 'L2–L4'),
        ('Rantai sinyal 1 kanal (S07, S08)', 'DAC → buffer → kabel 1 m → RC → ADC; multimeter, 11 titik', 'error ≤ 1% rentang setelah kalibrasi', 'L2–L3'),
        ('Link UART, frame D1 (S05, S12)', 'kabel twisted pair 1 m, log 1 jam', 'frame rusak ≤ 0,1%; D1 ≈ 2,6 ms', 'L4'),
        ('Waktu nyala board kilang (S23)', 'stopwatch, diulang 10 kali', '≤ 120 s', 'L2')]
table(b, x, 'Tabel 4 Rencana proof of concept', rows, [4.2, 5.2, 4.6, 1.4], size=8)

def app_boards(x):
    # component choices
    x = paras(b, x, ['**Pilihan board.** Bobot kriteria board diturunkan dengan cara yang sama dari baris spesifikasi. Untuk board kilang, '
                     'S01 (waktu hitung model ≤ 10% Δt) adalah syarat gugur.'])
    crit = [c[0] for c in D.PCRIT]
    rows = [('Board kilang', 'S01', *crit, 'Skor')]
    rows.append(('Bobot', '', *[f(w, 2) for w in D.PW], '1,00'))
    for name, gate, sc, basis in D.PLANT:
        rows.append((name, gate, *([str(v) for v in sc] if sc else ['–'] * 7), f(D.wsum(D.PW, sc), 2) if sc else 'gugur'))
    x = table(b, x, 'Tabel A1 Pemilihan board kilang', rows, [4.0, 2.8] + [0.95] * 7 + [1.95], size=8, align_center_cols=tuple(range(2, 10)))
    crit = [c[0] for c in D.BCRIT]
    rows = [('Board pengendali', *crit, 'Skor')]
    rows.append(('Bobot', *[f(w, 2) for w in D.BW], '1,00'))
    for name, sc, basis in D.CTRL:
        rows.append((name, *[str(v) for v in sc], f(D.wsum(D.BW, sc), 2)))
    x = table(b, x, 'Tabel A2 Pemilihan board pengendali', rows, [5.8] + [1.25] * 6 + [2.1], size=8, align_center_cols=tuple(range(1, 8)))
    x = paras(b, x, [
        'B0 akurasi model dinamik penuh; B1 periode Δt/scan; B2 daya; B3 waktu nyala; B4 file konfigurasi, rekaman, ponsel; B5 jumlah pin '
        'masukan/keluaran (I/O); '
        'B6 ukuran. Jetson Orin Nano Super (6 inti 1,7 GHz, 7–25 W [20]) dipilih sebagai board kilang, bersyarat sampai S01 diukur di PoC; '
        'Raspberry Pi 3B dipakai hanya bila lulus S01. ESP32-DevKitC V4 dipilih sebagai board pengendali karena scan FreeRTOS yang '
        'deterministik dan daya 0,3–0,5 W [17]; Linux tanpa patch real-time pada Pi atau Jetson tidak menjamin jitter.',
    ])
    x = paras(b, x, ['Tabel A3 memakai istilah datasheet berikut. LSB (least significant bit) adalah satu langkah kode konverter; INL dan DNL '
                     '(integral dan differential nonlinearity) adalah penyimpangan kurva konverter dari garis lurus; VDD adalah tegangan '
                     'catu yang sekaligus menjadi referensi DAC; PWM (pulse-width modulation) adalah pulsa digital yang lebarnya diatur.'])
    rows = [('Pilihan konverter', 'Data dari datasheet', 'Hasil terhadap S07, S08 (TA)')] + [tuple(c) for c in D.CONV]
    x = table(b, x, 'Tabel A3 Pemilihan konverter', rows, [4.8, 7.4, 3.2], size=8)
    x = paras(b, x, [
        'ADC 16 bit ADS1115 dipakai di sisi penerima dan DAC 12 bit MCP4725 (satu modul per sinyal) di sisi pengirim. MCP4728 gugur karena '
        'hanya bisa dibeli lewat impor. Gain error MCP4725 (±2% maks.) melewati S07 sebelum kalibrasi, sehingga kalibrasi 11 titik wajib '
        'dijalankan tiap alat dinyalakan. Error yang tersisa setelah kalibrasi justru bagian dari efek yang diukur alat uji.',
    ])

    return x


def app_budgets(x):
    # error and latency budgets
    rows = [('Sumber error (saluran ukur, rentang 3,0 V)', 'Dasar', 'mV')]
    for name, basis, mv in D.ERRB:
        rows.append((name, basis, f(mv, 2)))
    dsum = sum(e[2] for e in D.ERRB[:-1])
    rows.append(('**Jumlah kasus terburuk (desain / dengan multimeter)**', '', f'{f(dsum, 2)} / {f(dsum + D.ERRB[-1][2], 2)}'))
    x = table(b, x, 'Tabel B1 Anggaran error saluran ukur (S07)', rows, [7.6, 5.8, 2.0], size=8, align_center_cols=(2,))
    x = paras(b, x, [
        f'Batas S07 TA 1% rentang = 30 mV; desain {f(dsum, 2)} mV ({f(100 * dsum / 3000, 2)}% rentang), cadangan ≈ 9× (≈ 6× bila '
        'ketidakpastian multimeter ikut dihitung). S07 Ideal 0,1% = 3 mV belum tercapai: drift VDD sebagai referensi DAC paling besar, '
        'sehingga kolom Ideal memerlukan referensi tegangan terpisah dan multimeter 6½ digit.',
    ])
    rows = [('Latensi S05 (frame valid → perintah)', 'ms')] + [(n, f(v, 1)) for n, v in D.LATB]
    rows.append(('**Jumlah (TA ≤ 100 ms)**', f(sum(v for _, v in D.LATB), 1)))
    x = table(b, x, 'Tabel B2 Anggaran latensi', rows, [12.4, 3.0], size=8.5, align_center_cols=(1,))

    # power, size, mass
    rows = [('Bagian', 'Rel', 'Tipikal (W)', 'Maks. (W)', 'Sumber')]
    for name, ty, mx, rail, src in D.POWER:
        rows.append((name, rail, f(ty, 3), f(mx, 3), src))
    rows.append(('**Total**', '', f(sum(p[1] for p in D.POWER), 1), f(sum(p[2] for p in D.POWER), 1), 'S30: TA ≤ 30 W, Ideal ≤ 20 W'))
    x = table(b, x, 'Tabel B3 Anggaran daya', rows, [5.0, 1.3, 1.7, 1.7, 5.7], size=8, align_center_cols=(1, 2, 3))
    mass = sum(m for _, m in D.MASS)
    x = paras(b, x, [
        'Maksimum 26,0 W memenuhi S30 TA; S30 Ideal ≤ 20 W hanya tercapai pada mode 15 W board kilang bila S01 tetap lulus, dan hal ini '
        'diputuskan di PoC. Di dalam enclosure hanya ada 19 V, 5 V, dan 3,3 V DC, semuanya tegangan ekstra-rendah [27]; kedua adaptor '
        'bersertifikat berada di luar enclosure (S33, S34). Konektor berbeda jenis untuk 19 V, 5 V, analog, dan UART mencegah salah pasang.',
        f'Enclosure plastik ABS 250 × 190 × 80 mm [ASUMSI] memuat board kilang 100 × 79 × 21 mm [29] dan memenuhi S31 TA. Massa perkiraan '
        f'{f(mass / 1000, 2)} kg [ASUMSI, ditimbang di B400] memenuhi S32. Dengan konveksi alami lewat lubang ventilasi saja, suhu udara '
        'di dalam naik ≈ 18 K, di atas S36 TA 15 K; batas itu hanya terpenuhi dengan aliran udara kipas board kilang (≈ 8,6 m³/jam untuk '
        'ΔT 10 K) atau kipas 5 V tambahan, dan diukur di uji S36 [30].',
    ])
    x = figure(b, x, 'enclosure.png', 'Gambar B1 Tata letak modul di dalam enclosure', width=10.0)

    return x


def app_signals(x):
    rows = [('Kode', 'Sinyal', 'Arah', 'Jenis', 'Rentang', 'Laju')]
    for s in D.SIGNALS:
        rows.append(s[:6])
    x = table(b, x, 'Tabel C1 Daftar sinyal dan antarmuka', rows, [1.0, 4.4, 2.6, 2.3, 3.7, 1.4], size=8)
    x = paras(b, x, [
        '**Siklus board kilang (M2).** Board kilang memuat model dan konfigurasi, memeriksa hash, lalu setiap tick 50 ms membaca AO1–AO2 dan '
        'D2, menghitung model dengan injeksi gangguan, menulis AI1–AI4, dan setiap 100 ms mengirim D1 (Gambar C1). Perhitungan yang melewati '
        'tenggat dicatat; tiga kali berturut-turut membawa alat ke FAULT.',
    ])
    x = figure(b, x, 'flow.png', 'Gambar C1 Diagram alir board kilang (M2)', width=7.0)
    return x


# ------------------------------------------------------------------ 5 Lampiran
h = heading(b, 'Lampiran', 1)
clear_section(b, h)
x = b.after(h, '**Lampiran A. Pemilihan board dan konverter**', keep_next=True)
x = app_boards(x)
x = b.after(x, '**Lampiran B. Anggaran error, latensi, daya, dan enclosure**', keep_next=True)
x = app_budgets(x)
x = b.after(x, '**Lampiran C. Daftar sinyal, diagram alir board kilang, dan peta pin**', keep_next=True)
x = app_signals(x)
rows = [('Board', 'Pin', 'Fungsi')] + [tuple(p) for p in D.PINS]
x = table(b, x, 'Tabel C2 Peta pin', rows, [1.8, 4.4, 9.2], size=8)
x = paras(b, x, ['GPIO (general-purpose input/output) adalah pin serbaguna board, dan I2C adalah bus serial dua kabel yang dipakai ADC, '
                 'DAC, dan layar OLED (organic light-emitting diode). Pin strapping ESP32 (GPIO0, 2, 5, 12, 15), yaitu pin yang menentukan '
                 'cara board menyala, tidak dipakai. Pembagian pin I2C dan UART di board kilang [ASUMSI] dipastikan pada butir WBS 2.1. '
                 'Ketiga perangkat I2C di tiap bus memakai alamat berbeda.'])

x = b.after(x, '**Lampiran D. Daftar bahan (bill of materials, BOM) dan biaya**', keep_next=True)
rows = [('Butir', 'Jml', 'Harga satuan', 'Subtotal', 'Waktu tunggu', 'Sumber')]
for name, cat, q, pr, src, lead, unit in D.BOM:
    rows.append((name, str(q), D.rp(pr), D.rp(q * pr), lead, src))
rows.append(('Subtotal', '', '', D.rp(sub), '', ''))
rows.append(('Dana kontingensi 10% [ASUMSI]', '', '', D.rp(cont), '', 'komponen rusak, ongkos kirim'))
rows.append(('**Total anggaran tunai**', '', '', f'**{D.rp(total)}**', '', f'batas Rp1.500.000, sisa {D.rp(D.CASH_CAP - total)}'))
x = table(b, x, 'Tabel D1 Daftar bahan', rows, [5.2, 0.8, 1.9, 1.9, 1.7, 3.9], size=7.5, align_center_cols=(1,))
x = paras(b, x, [
    'Harga tanpa label dicek di toko daring pada 19 Des. 2026; harga bertanda [ASUMSI] adalah perkiraan tim dan dipastikan saat memesan. '
    'Bila harga ADC dan DAC naik dua kali, total menjadi Rp1.441.100, masih di bawah batas. Bila harga PCB naik dua kali, total '
    'Rp1.511.500; mitigasinya M4 dan M5 digabung dalam satu papan rangkaian cetak (PCB). Biaya pengembangan termasuk tenaga kerja ada di B100: Rp37,41 juta [1].',
])
rows = [('Kode', 'Komponen', 'Toko', 'Tautan')] + [tuple(r) for r in D.BOMLINKS]
x = table(b, x, 'Tabel D2 Tempat membeli komponen (dicek 19 Des. 2026)', rows, [1.0, 3.6, 2.8, 8.0], size=7)

x = b.after(x, '**Lampiran E. Risiko proyek dan DFMEA**', keep_next=True)
x = paras(b, x, ['Design failure mode and effects analysis (DFMEA) adalah daftar cara sebuah modul bisa gagal, akibatnya, dan '
                 'pencegahannya. Pada Tabel E2, S adalah tingkat keparahan, O peluang terjadi, dan D peluang lolos dari deteksi; pada '
                 'Tabel E1, PJ adalah penanggung jawab.'])
rows = [('Risiko', 'P', 'D', 'P×D', 'Pemicu', 'Mitigasi', 'PJ')]
for r_, p_, i_, trig, mit, pj in D.RISKS:
    rows.append((r_, str(p_), str(i_), str(p_ * i_), trig, mit, pj))
x = table(b, x, 'Tabel E1 Risiko proyek (P = peluang, D = dampak, skala 1–5 [ASUMSI])', rows,
          [3.4, 0.6, 0.6, 0.9, 3.8, 5.4, 0.7], size=7.5, align_center_cols=(1, 2, 3, 6))
rows = [('Modul', 'Mode gagal', 'Efek', 'S', 'O', 'D', 'Kendali / aksi')] + [tuple(r) for r in D.DFMEA]
x = table(b, x, 'Tabel E2 DFMEA ringkas (peringkat ilustratif [ASUMSI])', rows, [1.1, 3.4, 3.0, 0.6, 0.6, 0.6, 6.1], size=7.5,
          align_center_cols=(0, 3, 4, 5))
x = paras(b, x, ['Batas produk: target Technology Readiness Level (TRL) 4, yaitu teknologi sudah diuji di lab; offline, tidak tersambung ke kilang dan tidak memakai data kilang; '
                 'model dinamik mendekati v10 dengan error yang dibatasi S37–S38; tanpa sertifikasi. Alat selalu berlabel konsep dan tidak '
                 'dipakai untuk keputusan operasi kilang.'])

x = b.after(x, '**Lampiran F. Ketertelusuran spesifikasi ke desain**', keep_next=True)
rows = [('Kelompok spesifikasi', 'Spesifikasi', 'Elemen desain')]
for g, gname in D.GROUPS.items():
    ids = [s[0] for s in D.SPECS if s[1] == g]
    rows.append((f'{g}. {gname}', ', '.join(ids), D.ELEM[g]))
table(b, x, 'Tabel F1 Spesifikasi B200 dan elemen desain B300', rows, [5.0, 5.0, 5.4], size=8)

abbreviations(b, 3, abbr_used(d, ABBR + [('M1–M6', 'Modul alat uji: enclosure, board kilang, board pengendali, rantai sinyal, panel gangguan, daya'),
                            ('AI, AO, D1–D4', 'Saluran analog masuk ke pengendali, analog keluar dari pengendali, dan frame digital UART')]))
b.cite(REFS, ref_anchor, size=9)
fix_headers(b, 'B300-TA2627.01.038', '002')
if TOC:
    b.set_toc(TOC)
b.update_fields_on_open()
b.save(OUT)
print('saved', OUT)
