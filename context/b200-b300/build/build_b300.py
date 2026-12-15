"""Build B300-TA2627.01.038-001.docx on the ITB B300-2026 template."""
import json
import sys

import docx
from docx.oxml.ns import qn

sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
from lib import Builder, add_runs

TEMPLATE = __import__('os').environ.get('B300_TEMPLATE', str(__import__('pathlib').Path(__file__).resolve().parents[3] / 'course' / 'templates' / 'B300-2026.docx'))
OUT = sys.argv[1] if len(sys.argv) > 1 else str(__import__('pathlib').Path(__file__).resolve().parent / 'out' / 'B300-TA2627.01.038-001.docx')
PAGES = sys.argv[2] if len(sys.argv) > 2 else 'XX'
TOC = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None
FIG = str(__import__('pathlib').Path(__file__).resolve().parent / 'fig') + '/'
CALC = json.load(open(FIG + 'calc.json'))

TITLE = 'Variabel Kendali untuk Operasi Optimal pada Kilang LNG Berjenjang dengan Fluida Campuran'
DATE = '16 Desember 2026'
b = Builder(TEMPLATE)
d = b.doc


def tail_until_sect(par):
    out, el = [], par._p.getnext()
    while el is not None and el.find('.//' + qn('w:sectPr')) is None:
        out.append(el)
        el = el.getnext()
    return out


LEFT = []
for _t in ('Sistem yang akan dikembangkan', 'Pemodelan Tingkah Laku Sistem'):
    LEFT += tail_until_sect(next(q for q in d.paragraphs if q.style.name.startswith('Heading') and q.text.strip() == _t))

# ---------------------------------------------------------------- cover, people, history
t0 = d.tables[0]
for r, v in [(0, None), (2, 'DESAIN SISTEM'), (4, 'B300-TA2627.01.038'), (6, '001'), (8, 'B300-TA2627.01.038-001'),
             (10, DATE), (12, 'Prodi Teknik Elektro - ITB')]:
    if v:
        b.set_cell(t0.cell(r, 1), v)
b.set_cell(t0.cell(1, 1), TITLE)
b.set_cell(t0.cell(14, 1), PAGES, bold=True)
b.set_cell(t0.cell(14, 2), '(termasuk lembar sampul ini)')
t1 = d.tables[1]
for r, name, role, date in [(1, 'Gregorius Yoga Robianto', 'Mahasiswa / 13223010', DATE),
                            (4, 'Bennaya Jonathan Raja Partogi Siagian', 'Mahasiswa / 13223099', DATE),
                            (7, '-', '-', '-'), (10, 'Nur Ahmadi, Ph.D.', 'Pembimbing', ''),
                            (13, 'Anggera Bayuwindra, Ph.D.', 'Pembimbing', '')]:
    b.set_cell(t1.rows[r].cells[2], name)
    b.set_cell(t1.rows[r].cells[4], role)
    b.set_cell(t1.rows[r + 1].cells[2], date)
th = d.tables[2]
b.set_cell(th.cell(1, 0), '001, 16 Desember 2026, Tim TA')
b.set_cell(th.cell(1, 1), 'Penyusunan awal B300: konsep, arsitektur, dekomposisi, model tingkah laku, dan jadwal, diturunkan dari '
           'B100 Rev. 2 dan B200 revisi 002, termasuk lapisan komposisi (ratio control make-up FF-1/FF-2/FF-3) dan pasangan lapisan dasar.')
for r in range(2, len(th.rows)):
    b.set_cell(th.cell(r, 0), '')
    b.set_cell(th.cell(r, 1), '')

# ---------------------------------------------------------------- 1 Pengantar
p = b.par('Ringkas isi B300')
x = b.after(p, 'Dokumen ini merancang pengendali lapisan setpoint untuk tiga siklus refrigeran MFC yang memenuhi SP1–SP8 B200 '
            '[@b200]. Konsep terpilih (K-A) menempatkan pengendali pada mikrokontroler ESP32 di atas lapisan dasar yang diemulasikan '
            'bersama model kilang virtual pada Jetson Orin Nano, dengan parameter dari alat desain offline di laptop. Pengendali '
            'menjalankan self-optimizing control per daerah batas aktif: tiga daerah dari 29 kasus uji, kombinasi pengukuran H_{r} '
            'per daerah, setpoint batas aktif digeser sebesar galat ukur (back-off), serta pemilih override untuk batas yang hampir '
            'aktif [@jacobsen2011,alstad2009]. Lapisan komposisi menjaga tiga ratio control make-up refrigeran (FF-1, FF-2, FF-3) pada '
            'make-up minimum, karena setiap make-up dari sumber pada P&ID menaikkan biaya, dan memantau komposisi. Anggaran galat '
            'menetapkan akurasi suhu LNG ≤ 0,4 K agar biaya back-off ≤ 2% juga dengan tanda galat acak (simulasi 0,99% dan 1,69%). '
            'Siklus kendali 1 s dengan anggaran waktu hitung ≤ 10 ms terhadap tenggat 100 ms, mesin '
            'keadaan lima mode, kas Rp1.312.200 dari batas Rp1,5 juta, dan jadwal 16 minggu EL4091 dengan jalur kritis.', align='justify')
b.drop(p)
for t in ('Batasan Maksimum: 0,5 halaman.',):
    for q in [q for q in d.paragraphs if q.text.strip() == t]:
        b.drop(q)
p = b.par('Jelaskan bahwa B300 menerjemahkan')
b.after(p, 'B300 menerjemahkan spesifikasi B200 menjadi arsitektur, dekomposisi fungsi, model tingkah laku, pilihan komponen dan '
        'algoritma, serta jadwal yang siap diimplementasikan pada B400 dan diuji pada B500 [@pedoman]. Setiap modul ditelusuri ke '
        'spesifikasi yang dipenuhinya (Lampiran L1). Angka rancangan yang belum diukur ditandai [ASUMSI] beserta uji yang '
        'memastikannya.', align='justify')
b.drop(p)
b.drop(b.par('Batas maksimum isi utama B300'))
ref_anchor = b.par('Cantumkan hanya referensi yang digunakan')

REFS = {
    'b100': 'Tim TA TA2627.01.038, “Variabel kendali untuk operasi optimal pada kilang LNG berjenjang dengan fluida campuran,” Dokumen B100-TA2627.01.038, Rev. 2, Prodi Teknik Elektro ITB, 29 Okt. 2026.',
    'b200': 'Tim TA TA2627.01.038, “Spesifikasi,” Dokumen B200-TA2627.01.038, revisi 002, Prodi Teknik Elektro ITB, 16 Des. 2026.',
    'pedoman': 'Prodi Teknik Elektro ITB, Pedoman Pelaksanaan Tugas Akhir Capstone Prodi Teknik Elektro, versi Okt. 2026, §3.3.6.',
    'dece': 'R. M. Ford dan C. S. Coulston, Design for Electrical and Computer Engineers: Theory, Concepts, and Practice. Open textbook, CC BY-NC-SA 4.0, 2024, Bab 5–7 dan 10.',
    'ppa06': 'Tim Pengajar EL4090, “Desain sistem B300-A: konsep, arsitektur, dekomposisi,” bahan kuliah EL4090, STEI ITB, 2026.',
    'ppa07': 'Tim Pengajar EL4090, “Desain sistem B300-B: model tingkah laku dan jadwal,” bahan kuliah EL4090, STEI ITB, 2026.',
    'lienig': 'J. Lienig dan H. Bruemmer, Fundamentals of Electronic Systems Design. Cham: Springer, 2017, §2.3.5–2.3.6.',
    'saaty': 'T. L. Saaty, “Decision making with the analytic hierarchy process,” Int. J. Services Sciences, vol. 1, no. 1, hlm. 83–98, 2008.',
    'js2006': 'J. B. Jensen dan S. Skogestad, “Optimal operation of a mixed fluid cascade LNG plant,” dalam Computer Aided Chemical Engineering, vol. 21 (ESCAPE-16/PSE 2006). Elsevier, 2006, hlm. 1569–1574.',
    'skog2000': 'S. Skogestad, “Plantwide control: The search for the self-optimizing control structure,” J. Process Control, vol. 10, no. 5, hlm. 487–507, 2000.',
    'alstad2009': 'V. Alstad, S. Skogestad, dan E. S. Hori, “Optimal measurement combinations as controlled variables,” J. Process Control, vol. 19, no. 1, hlm. 138–148, 2009.',
    'jacobsen2011': 'M. G. Jacobsen dan S. Skogestad, “Active constraint regions for optimal operation of chemical processes,” Ind. Eng. Chem. Res., vol. 50, no. 19, hlm. 11226–11236, 2011.',
    'govatsmark2005': 'M. S. Govatsmark dan S. Skogestad, “Selection of controlled variables and robust setpoints,” Ind. Eng. Chem. Res., vol. 44, no. 7, hlm. 2207–2217, 2005.',
    'skog2004': 'S. Skogestad, “Control structure design for complete chemical plants,” Comput. Chem. Eng., vol. 28, no. 1–2, hlm. 219–234, 2004.',
    'simc2003': 'S. Skogestad, “Simple analytic rules for model reduction and PID controller tuning,” J. Process Control, vol. 13, no. 4, hlm. 291–309, 2003.',
    'astrom': 'K. J. Åström dan R. M. Murray, Feedback Systems: An Introduction for Scientists and Engineers, ed. ke-2. Princeton Univ. Press, 2021, Bab 11.',
    'vj2019': 'A. Verheyleweghen dan J. Jäschke, “Self-optimizing control of an LNG liquefaction plant,” J. Process Control, vol. 74, hlm. 63–75, 2019.',
    'casadi': 'J. A. E. Andersson, J. Gillis, G. Horn, J. B. Rawlings, dan M. Diehl, “CasADi: A software framework for nonlinear optimization and optimal control,” Math. Program. Comput., vol. 11, hlm. 1–36, 2019.',
    'ipopt': 'A. Wächter dan L. T. Biegler, “On the implementation of an interior-point filter line-search algorithm for large-scale nonlinear programming,” Math. Program., vol. 106, no. 1, hlm. 25–57, 2006.',
    'jetson': 'NVIDIA, “Jetson Orin Nano Developer Kit: Quick start guide,” docs.nvidia.com, diakses 29 Okt. 2026.',
    'espuart': 'Espressif Systems, “ESP-IDF programming guide: UART, ESP32,” docs.espressif.com, diakses 29 Okt. 2026.',
    'ros214': 'Emerson, Rosemount 214C Temperature Sensors, lembar data 00813-0500-2654 (akurasi elemen pada −100 °C dan −196 °C).',
    'ros3051': 'Emerson, Rosemount 3051 Pressure Transmitter, lembar data 00813-0105-4001 (akurasi acuan 0,04% rentang).',
    'sirkuitku': 'Sirkuitku, “Layanan cetak PCB: FR4 full masking Rp1.200/cm²,” sirkuitku.com, diakses 29 Okt. 2026.',
    'tokotek': 'Tokoteknologi, katalog komponen elektronik, tokoteknologi.com, diakses 29 Okt. 2026.',
    'cncstore': 'CNC Store Bandung, katalog ESP32-DevKitC V4 WROOM-32D (Rp81.500) dan perlengkapan solder, tokopedia.com/cncstorebandung, diakses 15 Des. 2026.',
    'tokooled': 'Supreme ID, “0.96 inch 7-pin IIC/SPI OLED display 128x64,” tokopedia.com/supreme, diakses 15 Des. 2026.',
    'tokola': 'Eltech Online, “USB logic analyzer 24 MHz 8 ch,” tokopedia.com/eltech-online, diakses 15 Des. 2026.',
}

abbr = [('Singkatan', 'Arti'),
        ('AHP, CR', 'Analytic Hierarchy Process; rasio konsistensi'),
        ('Back-off', 'Jarak setpoint dari batas aktif, sama dengan galat ukur besaran itu'),
        ('CRC', 'Cyclic Redundancy Check, pemeriksaan keutuhan bingkai data'),
        ('DFD', 'Data Flow Diagram'),
        ('EO', 'Equation-oriented: semua persamaan model diselesaikan serentak'),
        ('H_{r}, c_{s,r}', 'Matriks kombinasi pengukuran dan setpoint SOC untuk daerah r'),
        ('HIL', 'Hardware-in-the-loop'),
        ('M1–M5', 'Modul tingkat 1 (Gambar 2)'),
        ('PI, SIMC', 'Pengendali proporsional-integral; aturan penalaan Skogestad'),
        ('R0, R2, R21', 'Daerah batas aktif (Subbab 3.2.2)'),
        ('SH', 'Superheat isap kompresor T − T_{dew} (K)'),
        ('SOC', 'Self-Optimizing Control'),
        ('UART, SPI, GPIO', 'Antarmuka serial asinkron, serial sinkron, dan pin digital'),
        ('y, z, u', 'Pengukuran untuk kombinasi, nilai batas, dan setpoint keluaran')]
ta = d.tables[3]
while len(ta.rows) < len(abbr):
    ta.add_row()
for i, (a, bb) in enumerate(abbr):
    for j, v in enumerate((a, bb)):
        c = ta.cell(i, j)
        for pp in c.paragraphs[1:]:
            pp._p.getparent().remove(pp._p)
        for r in list(c.paragraphs[0].runs):
            r._r.getparent().remove(r._r)
        add_runs(c.paragraphs[0], v, size=10)
        if i == 0:
            for r in c.paragraphs[0].runs:
                r.bold = True

# ---------------------------------------------------------------- 2 Konsep sistem
h21 = b.par('Pilihan Sistem', style='Heading 2')
h22 = b.par('Analisis (JIKA ADA ALTERNATIF KONSEP SISTEM)', style='Heading 2')
b.drop_between(h21, h22)
x = b.after(h21, 'Produk menerima pengukuran proses, menghitung setpoint ekonomis untuk lapisan dasar, menjaga batas proses, dan dapat '
            'diambil alih operator. Konteksnya (Gambar 1) sama dengan DFD tingkat 0: masukan dan luaran ini dipertahankan pada setiap '
            'tingkat dekomposisi [@dece].', align='justify')
x = b.picture(x, FIG + 'l0.png', 15.0)
x = b.caption(x, 'Gambar 1 Diagram blok tingkat 0')
x = b.after(x, 'Tiga konsep arsitektur memenuhi tingkat 0 yang sama. **K-A**: pengendali lapisan setpoint pada mikrokontroler di atas '
            'lapisan dasar teremulasi; bila pengendali gagal, lapisan dasar tetap bekerja dengan setpoint terakhir (struktur lapisan '
            '[@skog2004]). **K-B**: lapisan dasar dan lapisan setpoint sama-sama berjalan pada mikrokontroler. **K-C**: soft-PLC IEC '
            '61131-3 pada komputer papan tunggal yang berkomunikasi dengan model melalui Modbus TCP. Gambar 2 adalah tingkat 1 K-A: '
            'M1 menghitung parameter sebelum operasi, M2 mewakili kilang dan lapisan dasarnya, M3 menjalankan F1–F5, M4 adalah papan '
            'operator, dan M5 daya. Operator berinteraksi hanya melalui M4 (mode, langkah setpoint manual, status); insinyur '
            'berinteraksi melalui berkas parameter M1. Algoritma utama M3 dijelaskan pada Subbab 3.2.', align='justify')
x = b.picture(x, FIG + 'l1.png', 15.6)
x = b.caption(x, 'Gambar 2 Diagram blok tingkat 1 konsep K-A dan antarmuka I1–I5')

# 2.2
h22.text = ''
add_runs(h22, 'Analisis')
h221 = b.par('Metode Analisis', style='Heading 3')
h222 = b.par('Analisis konsep', style='Heading 3')
h23 = b.par('Sistem yang akan dikembangkan', style='Heading 2')
b.drop_between(h221, h222)
b.drop_between(h222, h23)
w = CALC['w']
f3 = lambda v: f'{v:.3f}'.replace('.', ',')
b.after(h221, f'Konsep dibandingkan dengan matriks keputusan berbobot. Bobot kriteria berasal dari perbandingan berpasangan AHP '
        f'[@saaty]; rasio konsistensi CR = {f3(CALC["CR"])} (< 0,10), matriksnya pada Lampiran L2. Kriteria diturunkan dari B200: '
        f'C1 ketepatan waktu deterministik (SP3, SP5; bobot {f3(w[0])}), C2 kegagalan tidak menghilangkan lapisan dasar (SP2, SP5, '
        f'syarat gugur N2; {f3(w[1])}), C3 keterujian dengan alat ukur fisik (SP6, SP8; {f3(w[2])}), C4 biaya dan waktu sesuai '
        f'konstrain B100 ({f3(w[3])}), dan C5 keteralihan ke struktur kendali industri ({f3(w[4])}). Skor 1–5 beserta alasannya '
        f'pada Tabel 1.', align='justify')
S = CALC['S']
tot = CALC['tot']
x = b.after(h222, 'K-A unggul pada C1 dan C2 karena lapisan setpoint bekerja dengan periode 1 s dan kegagalannya hanya menahan '
            'setpoint, sedangkan lapisan dasar tetap berjalan. K-C unggul pada C5 tetapi jitter Linux dan TCP melemahkan C1, dan '
            'perangkat tambahan melampaui sisa kas. K-B menggabungkan lapisan dasar dan pengawas sehingga satu kegagalan '
            'menghilangkan keduanya. K-C baru unggul bila bobot C5 ≥ 0,61, jauh di atas bobot AHP 0,089.', align='justify')
x = b.caption(x, 'Tabel 1 Matriks keputusan konsep (skor 1–5)', keep_next=True)
fmt = lambda v: f'{v:.2f}'.replace('.', ',')
rows = [('Kriteria (bobot)', 'K-A', 'K-B', 'K-C', 'Alasan skor'),
        (f'C1 Waktu ({fmt(w[0])})', '5', '3', '3', 'K-A: tugas kendali prioritas tertinggi, anggaran 2,2 ms; K-B: lapisan dasar 10 Hz menambah beban; K-C: jitter Linux dan TCP'),
        (f'C2 Kegagalan ({fmt(w[1])})', '5', '2', '4', 'K-A dan K-C: lapisan dasar terpisah; K-B: satu perangkat untuk kedua lapisan'),
        (f'C3 Keterujian ({fmt(w[2])})', '4', '3', '3', 'UART dapat disadap penganalisis logika; Ethernet K-C sulit diukur dengan alat yang sama'),
        (f'C4 Biaya, waktu ({fmt(w[3])})', '4', '3', '2', 'K-A memakai perangkat milik tim; K-C perlu komputer papan tambahan'),
        (f'C5 Industri ({fmt(w[4])})', '4', '2', '5', 'K-C memakai standar PLC; K-A meniru lapisan pengawas di atas DCS'),
        ('Total berbobot', fmt(tot['K-A']), fmt(tot['K-B']), fmt(tot['K-C']), 'K-A terpilih')]
b.table(x, rows, [3.6, 1.1, 1.1, 1.1, 8.8], size=9, align_center_cols=(1, 2, 3), keep=True)

b.after(h23, 'Sistem yang dikembangkan adalah K-A pada Gambar 2. Keputusan utamanya: (1) produk hanya lapisan setpoint, sehingga '
        'proteksi dan lapisan dasar tetap independen sesuai B100; (2) model kilang dan lapisan dasar berjalan pada perangkat terpisah '
        'dari pengendali, sehingga jalur data di antara keduanya adalah kabel fisik yang dapat diukur (SP3–SP5); (3) parameter '
        'dihitung offline dan dimuat dengan hash, sehingga pengendali tidak menjalankan optimasi daring. Jetson Orin Nano dipilih '
        'sebagai host model karena milik tim dan memisahkan beban model dari laptop perekam; laptop menjadi cadangan bila uji '
        'waktu hitung minggu 17 gagal (kriteria: persentil ke-99 langkah model ≤ 50 ms) [@jetson].', align='justify')
for q in [q for q in d.paragraphs if q.text.startswith('Batasan Maksimum')]:
    b.drop(q)

# ---------------------------------------------------------------- 3 Desain sistem
h3 = b.par('Desain Sistem', style='Heading 1')
h31 = b.par('Dekomposisi Fungsi Sistem', style='Heading 2')
b.drop_between(h3, h31)
b.after(h3, 'Desain diturunkan dari atas ke bawah: tingkat 1 (Gambar 2) diuraikan menjadi modul yang masing-masing memenuhi '
        'spesifikasi tertentu, lalu tingkah laku modul yang menentukan SP2–SP5 dimodelkan. Keputusan desain dan alternatifnya dicatat '
        'pada Subbab 3.2.4 [@dece,ppa06].', align='justify')
h32 = b.par('Pemodelan Tingkah Laku Sistem', style='Heading 2')
b.drop_between(h31, h32)
x = b.after(h31, 'Tabel 2 memuat fungsi, masukan, dan luaran setiap modul beserta spesifikasi yang dipenuhinya. Antarmuka antarmodul '
            'pada Tabel 3; format bingkai lengkap pada Lampiran L3.', align='justify')
x = b.caption(x, 'Tabel 2 Dekomposisi fungsi', keep_next=True)
rows = [('Modul', 'Fungsi', 'Masukan', 'Luaran', 'SP'),
        ('M1 Alat desain offline (laptop)', 'Optimasi model v10 (CasADi + IPOPT [@casadi,ipopt]) per kasus D; identifikasi daerah; H_{r} '
         'metode lokal eksak [@alstad2009]; back-off = galat E2; ambang override; penalaan SIMC [@simc2003]; analisis komposisi J^{*}(x) '
         'dan arah make-up (pita komposisi)', 'Model, D, E2, batas SP2, sumber make-up',
         'Berkas parameter biner + CRC-32', 'SP1, SP2, SP7'),
        ('M2.1 Model kuasi-tunak', 'Tiap 100 ms: selesaikan model EO dengan Newton dari titik sebelumnya, lalu lag orde satu dan '
         'tunda per besaran (τ, θ Lampiran L3 B200); neraca inventori dan komposisi tiap loop (make-up, kehilangan [ASUMSI])',
         'Setpoint lapisan dasar, gangguan d', 'Nilai sebenarnya x, y, z', 'SP1d, SP7, SP8a'),
        ('M2.2 Lapisan dasar', 'PI SIMC untuk 4 SH, T_{LNG}, 3 tekanan; pasangan di R0: SH1←katup pr1, SH2←pr2, SH3←lr, SH4←sr, T_{LNG}←W_{SR1} '
         '(diagonal RGA 0,94/0,84/0,91/0,69/0,73); 3 pengendali rasio FF-1/2/3; menahan setpoint terakhir bila I2 berhenti', 'Bingkai I2', 'MV model', 'SP5'),
        ('M2.3 Injeksi', 'Galat E1/E2 bertanda acak dengan seed; bias ±5%; bingkai hilang, rusak, terlambat', 'x, y, z, skenario uji', 'Bingkai I1', 'SP8'),
        ('M2.4 Perekam', 'Simpan nilai sebenarnya dan terukur 10 Hz', 'x, y, z', 'Berkas uji (I5)', 'SP2, SP6'),
        ('M3.1 Tautan', 'Terima I1 via DMA; periksa CRC-16, urutan, rentang; catat umur data', 'Bingkai I1', 'y, z valid; status data', 'SP3, SP5, SP8c'),
        ('M3.2 Kombinasi', 'c = H_{r} y − c_{s,r} (2–3 nilai); hitung margin batas z − z_{lim}', 'y, z, daerah r', 'c, margin', 'SP1'),
        ('M3.3 PI dan pemilih', 'Hingga 7 PI (SOC dan override) dengan pelacakan integrator; pemilih min/maks; pemilihan daerah dengan '
         'histeresis', 'c, margin, mode', 'Setpoint mentah', 'SP1, SP2'),
        ('M3.4 Pembatas', 'Batas mutlak (batas SP2 − back-off) dan laju 1% rentang per detik', 'Setpoint mentah', 'Bingkai I2', 'SP2'),
        ('M3.5 Mode', 'Mesin keadaan Gambar 3; muat dan periksa parameter; tugas pengawas umur data 10 ms', 'Status data, tombol, berkas', 'Mode, LED', 'SP4, SP5'),
        ('M3.6 Perekam', 'Kirim data, perintah, mode, dan kejadian berstempel waktu 1 ms', 'Semua modul M3', 'Aliran rekaman (I4)', 'SP6'),
        ('M3.7 Lapisan komposisi', 'Tiap 60 s: rasio make-up FF-1/2/3 pada minimum; make-up hanya bila indikator inventori loop di bawah pita; '
         'alarm bila fraksi kunci keluar pita [ASUMSI]', 'Bingkai I6', 'Rasio FF-1/2/3 (I2); alarm', 'SP1d, SP2'),
        ('M4 Papan', 'OLED 128×64 (mode, daerah, batas terdekat, status data), 4 LED, 4 tombol, TP1–TP4', 'Mode, status', 'Tampilan, tombol', 'SP4'),
        ('M5 Daya', 'USB 5 V ke regulator 3,3 V DevKitC; arus papan ≤ 100 mA [ASUMSI]', 'USB 5 V', '3,3 V', '–')]
x = b.table(x, rows, [2.4, 6.4, 2.6, 2.4, 1.6], size=8.5, first_col_bold=True)
x = b.caption(x, 'Tabel 3 Antarmuka antarmodul', keep_next=True)
x.paragraph_format.space_before = docx.shared.Pt(6)
rows = [('Antarmuka', 'Sinyal dan format', 'Laju dan waktu', 'SP'),
        ('I1 M2 → M3', 'UART 3,3 V, 460,8 kbaud, 8N1; 124 B: sinkron, urutan, waktu, 28 × float32 (y 17, z 11), status, CRC-16', '10 Hz; 2,7 ms per bingkai (2,7% beban)', 'SP3, SP5'),
        ('I2 M3 → M2', 'UART 3,3 V; 80 B: sinkron, urutan, urutan data terakhir, mode, daerah, 17 × float32, status, CRC-16', '1 Hz; 1,7 ms per bingkai', 'SP3, SP5'),
        ('I3 M3 ↔ M4', 'SPI 8 MHz ke OLED; GPIO untuk LED, tombol (debounce 20 ms), TP1 RX, TP2 TX, TP3 BACKUP, TP4 siklus', 'Tampilan 4 Hz; LED segera', 'SP4, SP5'),
        ('I4 M1 ↔ M3', 'USB-serial DevKitC 115,2 kbaud; berkas parameter + CRC-32; aliran rekaman', 'Saat INIT; rekaman kontinu', 'SP6'),
        ('I5 M2 → laptop', 'Ethernet; berkas uji berstempel waktu', 'Kontinu', 'SP6'),
        ('I6 M2 → M3', 'Jalur I1, di antara bingkai I1; 32 B: sinkron, urutan, 3 fraksi kunci, 3 indikator inventori, status, CRC-16', '0,1 Hz; 0,7 ms per bingkai', 'SP1d')]
x = b.table(x, rows, [2.4, 8.3, 3.6, 1.5], size=8.5, first_col_bold=True)

h32_children = []
x = b.after(h32, 'Tingkah laku M3 dimodelkan dengan mesin keadaan (mode), diagram alir (satu siklus kendali), dan DFD tingkat 1 '
            '(aliran data); ketiganya memakai nama modul yang sama dengan Gambar 2 [@dece,ppa07].', align='justify')
h = b.after(x, 'Mode operasi', style='Heading 3')
x = b.after(h, 'Gambar 3 menetapkan lima keadaan. INIT tidak pernah langsung ke AUTO: operator harus memilih AUTO. AUTO → BACKUP '
            'terjadi bila data tidak valid (umur > 200 ms, CRC salah, atau di luar rentang); tugas pengawas 10 ms membuat '
            'peralihan ≤ 210 ms, di bawah batas 300 ms SP5. BACKUP hanya kembali ke MANUAL setelah data valid 1 s dan operator '
            'menekan MODE, sehingga tidak ada peralihan otomatis ke AUTO dengan data yang baru pulih. Peralihan MANUAL ↔ AUTO tanpa '
            'loncatan karena integrator PI melacak setpoint yang sedang dikirim [@astrom].', align='justify')
x = b.picture(x, FIG + 'state.png', 10.0)
x = b.caption(x, 'Gambar 3 Mesin keadaan M3.5')
h = b.after(x, 'Siklus kendali dan daerah batas aktif', style='Heading 3')
x = b.after(h, 'Gambar 4 adalah satu siklus 1 s. Tiga daerah berasal dari optimasi 29 kasus D yang lolos SP7: R0 (18 kasus, 2 DOF '
            'bebas, aliran LR keluar pra-pendingin LP berada pada batas cair jenuh), R2 (7 kasus, 3 DOF, batas fasa itu lepas), dan R21 '
            '(4 kasus, 2 DOF, batas daya motor PR aktif). Indikator daerah adalah besaran terukur: pemilih daya PR aktif untuk R21 dan '
            'margin subcooling LR > 2e untuk R2, dengan e galat ukur 0,5 K; histeresis 2e dan tunda ≥ 60 s (sekitar tiga kali τ '
            'superheat PR) mencegah perpindahan bolak-balik [ASUMSI, diuji SP8b]. Override menjaga batas yang hampir aktif dan pernah '
            'terlampaui dalam simulasi: tekanan isap SR, ΔT_{min} SCHX, dan daya motor SR di R21 (Lampiran L4). Kapasitas: bila daya '
            'semua motor di batas dan margin T_{LNG} habis, batas laju umpan diturunkan (permintaan 110% pada SP8b). Lapisan komposisi '
            '(M3.7) berjalan sekali tiap 60 siklus di tugas yang sama; keluarannya hanya rasio make-up, sehingga tidak mengubah '
            'anggaran waktu SP3.', align='justify')
x = b.picture(x, FIG + 'flow.png', 16.0)
x = b.caption(x, 'Gambar 4 Diagram alir siklus kendali M3 (1 s)')
h = b.after(x, 'Aliran data', style='Heading 3')
x = b.after(h, 'Gambar 5 menguraikan proses 0 (Gambar 1) menjadi tujuh proses dan dua penyimpan; aliran masuk dan keluar sama dengan '
            'tingkat 0. Parameter (D1) hanya ditulis insinyur melalui M1 dan dibaca dengan pemeriksaan hash; rekaman (D2) ditulis semua '
            'proses yang menentukan keputusan, sehingga setiap uji B500 dapat diulang dari rekamannya (SP6).', align='justify')
x = b.picture(x, FIG + 'dfd.png', 16.0)
x = b.caption(x, 'Gambar 5 DFD tingkat 1 M3')
h = b.after(x, 'Pilihan algoritma dan komponen', style='Heading 3')
x = b.after(h, 'Tabel 4 mencatat keputusan utama dengan alternatifnya. Angka berasal dari model saat ini (model/v10 di repositori '
            'proyek) atau dari katalog; anggaran galat dan biaya rinci pada Lampiran L4 dan L5.', align='justify')
x = b.caption(x, 'Tabel 4 Keputusan desain dan alternatifnya', keep_next=True)
rows = [('Keputusan', 'Dipilih', 'Alternatif', 'Dasar pemilihan'),
        ('Variabel terkendali SOC', 'c = H_{r} y, 17 pengukuran', 'Pasangan pengukuran tunggal terbaik', 'Rugi lokal 0,65 vs 6,11 USD/jam pada E1; 0,041 vs 0,59 pada E2 (SP1a)'),
        ('Struktur terhadap gangguan', 'H_{r} per daerah + pemilih', 'Satu struktur tetap', 'Tetap: 25/33 kasus layak, rugi maks 22,34 USD/jam; per daerah: 29/29, maks 3,47 USD/jam [@jacobsen2011]'),
        ('Setpoint batas aktif', 'Back-off = galat E2', 'Tepat di batas', 'Tanpa back-off, galat ukur melanggar SP2; biaya back-off maks 0,99% ≤ 2% (tanda acak 1,69%) [@govatsmark2005]'),
        ('Lapisan komposisi', 'Rasio make-up minimum + alarm', 'Komposisi sebagai MV yang dioptimasi', 'Setiap make-up dari sumber P&ID menaikkan J (FF-3 +10,4; FF-1 +0,55; FF-2 +1,0 USD/jam per 0,1% inventori; 26/26 titik gangguan); optimum komposisi −0,61% perlu sumber C2/C3'),
        ('Model kilang di M2', 'Kuasi-tunak EO + lag', 'Optimasi ulang IPOPT; model dinamik penuh; linear per daerah', 'Newton rata-rata 12 ms, maks 18 ms pada 10 kasus (IPOPT 395 ms > 100 ms; model/v10/diag/timing.txt); dinamik penuh perlu volume peralatan yang tidak tersedia; linear tidak menguji perpindahan daerah'),
        ('Penalaan PI', 'SIMC, τ_{c} = θ', 'Ziegler–Nichols', 'ZN: IAE T_{LNG} 0,74 vs 2,25 K·s, tetapi puncak MV 39% lebih besar dan margin lebih kecil [@simc2003]'),
        ('Mikrokontroler', 'ESP32-DevKitC V4', 'STM32 Nucleo-F446RE', 'Milik tim, dua inti (kendali dan tampilan terpisah), FPU, 3 UART [@espuart]'),
        ('Tampilan', 'OLED SSD1306 SPI', 'OLED I2C; LCD 16×2', 'SPI: satu layar ≈ 1 ms dan sinyal pilih-chip untuk SP4a; I2C ≈ 23 ms; LCD 32 karakter tidak memuat status'),
        ('Tautan data', 'UART 460,8 kbaud', 'RS-485 Modbus RTU; CAN', 'Bingkai 2,7 ms, dapat disadap TP1/TP2; RS-485 dan CAN perlu transceiver tanpa menambah uji SP')]
x = b.table(x, rows, [2.9, 2.9, 3.1, 6.9], size=8.5, first_col_bold=True)
x = b.after(x, '**Anggaran waktu SP3.** Dari bit henti bingkai I1 terakhir: penerimaan DMA ≤ 0,5 ms, CRC dan validasi ≤ 0,2 ms, '
            'perhitungan c, PI, pemilih, dan pembatas ≤ 0,5 ms, antre kirim ≤ 1 ms (tick FreeRTOS); total ≤ 2,2 ms, dirancang ≤ 10 ms '
            'atau sepersepuluh tenggat 100 ms [ASUMSI, diukur pada uji unit dengan TP4]. Tampilan dan rekaman berjalan pada inti 0 '
            'sehingga tidak menunda tugas kendali pada inti 1.', align='justify')
x.paragraph_format.space_before = docx.shared.Pt(6)
x = b.after(x, '**Anggaran galat SP1b.** Biaya back-off kira-kira Σ λ_{i} e_{i}, dengan λ_{i} harga bayangan batas aktif dari IPOPT. '
            'Suhu LNG mendominasi (λ = 248,3 USD/jam per K). Dengan galat lain pada tingkat instrumen [@ros214,ros3051], perkiraan '
            'linear memberi 134,3 USD/jam (0,74%) bila e_{T,LNG} = 0,4 K; simulasi memberi maksimum 180,0 USD/jam (0,99%), dan 309,5 '
            'USD/jam (1,69%) dengan tanda galat acak. Pada 0,8 K maksimum dengan tanda acak 586,6 USD/jam (3,21%) melampaui 2%; elemen '
            'kelas B pada −196 °C (1,28 K) memberi 2,67%. Penerapan memerlukan pengukuran T_{LNG} ≤ 0,4 K, misalnya elemen yang '
            'dikalibrasi bersama transmitter [ASUMSI, diperiksa pada B400] (Lampiran L4).', align='justify')
for q in [q for q in d.paragraphs if q.text.startswith('Batasan Maksimum')]:
    b.drop(q)

# ---------------------------------------------------------------- 4 Jadwal
h4 = b.par('Jadwal Pengerjaan', style='Heading 1')
h5 = b.par('Lampiran', style='Heading 1')
# remove template guidance between h4 and the section break before Lampiran
el = h4._p.getnext()
while el is not None and el is not h5._p:
    nxt = el.getnext()
    if el.tag.endswith('}p') and el.find('.//' + qn('w:sectPr')) is None and docx.text.paragraph.Paragraph(el, None).text.strip():
        el.getparent().remove(el)
    el = nxt
x = b.after(h4, 'Gambar 6 memuat pekerjaan EL4091 dari minggu 17 sampai 32, sesuai rencana B100: B400 minggu 17–22 dan B500 minggu '
            '23–32 [@b100]. Jalur kritis (float 0) adalah B → E → H → I → J → M → O dan C → F → H; uji waktu hitung Jetson (A) '
            'dijadwalkan di minggu pertama walaupun memiliki float 4 minggu karena hasilnya menentukan host model. Milestone: '
            'integrasi HIL akhir minggu 22 dan laporan B500 akhir minggu 32. Penanggung jawab: B = Bennaya (model, kendali, uji '
            'proses), Y = Yoga (perangkat, komunikasi, uji waktu). WBS, jaringan, dan kurva-S pada Lampiran L7 [@dece,lienig].', align='justify')
x = b.picture(x, FIG + 'gantt.png', 16.0)
x = b.caption(x, 'Gambar 6 Gantt chart EL4091 (minggu proyek 17–32)')

# ---------------------------------------------------------------- Lampiran
p = b.par('Lampirkan dokumen pendukung')
x = b.after(p, '**L1 Penelusuran B100 → B200 → B300.** Setiap spesifikasi dipenuhi minimal satu modul, dan setiap modul memenuhi '
            'minimal satu spesifikasi.', align='justify')
x = b.caption(x, 'Tabel L1 Penelusuran spesifikasi ke modul dan uji', keep_next=True)
rows = [('B100', 'B200', 'B300', 'Uji B500'),
        ('N1, F1', 'SP1', 'M1 (daerah, H_{r}, c_{s,r}, back-off); M3.2; M3.3', 'T-SP1: D × E1, E2'),
        ('N1, F1, B100 (komposisi)', 'SP1d', 'M1 analisis komposisi; M3.7 rasio make-up; M2.1 neraca inventori; M2.2 rasio FF-1/2/3', 'T-SP1d (7 hari)'),
        ('N2, F2', 'SP2, SP8a', 'M1 (batas, ambang override); M3.3 pemilih; M3.4 pembatas', 'T-SP2, T-SP8a'),
        ('N3, F3', 'SP3, SP8b', 'M3.1 DMA; tugas kendali inti 1; anggaran 2,2 ms', 'T-SP3 (1 jam), uji 8 jam'),
        ('N4, F4', 'SP4, SP5', 'M3.5 mesin keadaan dan pengawas 10 ms; M4 OLED SPI, LED, tombol', 'T-SP4, T-SP5'),
        ('N5, F5', 'SP6, SP7', 'M3.6, M2.4, hash CRC-32; audit model M1', 'T-SP6, T-SP7'),
        ('Tabel 8 B100', 'SP8', 'M2.3 injeksi galat dan cacat data; M3.1 penolakan masukan', 'T-SP8')]
x = b.table(x, rows, [2.4, 2.2, 8.0, 3.2], size=9, keep=True)

A = CALC['A']
x = b.after(x, f'**L2 Matriks AHP kriteria.** Nilai a_{{ij}} menyatakan kepentingan Ci terhadap Cj (skala Saaty 1–9). λ_{{maks}} = '
            f'{f3(CALC["lam"])}, CI = {f3((CALC["lam"] - 5) / 4)}, RI = 1,12, CR = {f3(CALC["CR"])}.', align='justify')
x.paragraph_format.space_before = docx.shared.Pt(6)
x = b.caption(x, 'Tabel L2 Perbandingan berpasangan dan bobot', keep_next=True)
names = ['C1', 'C2', 'C3', 'C4', 'C5']


def frac(v):
    if v >= 1:
        return str(int(round(v)))
    return '1/' + str(int(round(1 / v)))


rows = [('', *names, 'Bobot')] + [(names[i], *[frac(A[i][j]) for j in range(5)], f'{w[i]:.3f}'.replace('.', ',')) for i in range(5)]
x = b.table(x, rows, [2.0, 1.6, 1.6, 1.6, 1.6, 1.6, 2.0], size=9, first_col_bold=True, align_center_cols=(1, 2, 3, 4, 5, 6), keep=True)

x = b.after(x, '**L3 Format bingkai.** Semua nilai little-endian. CRC-16/CCITT-FALSE atas seluruh byte sebelum CRC. Nilai di luar rentang '
            'fisik yang tercatat pada berkas parameter menandai bingkai tidak valid.', align='justify')
x.paragraph_format.space_before = docx.shared.Pt(6)
x = b.caption(x, 'Tabel L3 Isi bingkai I1, I2, dan I6', keep_next=True)
rows = [('Bingkai', 'Isi (byte)'),
        ('I1 (124 B)', 'sinkron 0xA55A (2), urutan (2), waktu ms (4), y: T_{NG1–3}, P_{m} dan P_{l} PR, P_{h} dan P_{l} LR, P_{h}, P_{m}, P_{l} SR, laju PR1, '
         'PR2, LR, SR, T campuran PR, T keluar LR, T keluar SR1 (17 × 4), z: 4 SH, T_{LNG}, 3 daya motor, margin kondensasi PR, ΔT_{min} SCHX, '
         'margin subcooling LR (11 × 4), status (2), CRC-16 (2)'),
        ('I2 (80 B)', 'sinkron 0x5AA5 (2), urutan (2), urutan I1 terakhir yang dipakai (2), mode (1), daerah (1), 17 setpoint × 4: 4 SH, '
         'T_{LNG}, 3 tekanan buang, tekanan antara SR, 4 perintah daya kompresor (PR1, PR2, LR, SR2), batas laju umpan, 3 rasio make-up '
         'FF-1/FF-2/FF-3; status (2), CRC-16 (2). Slot yang digerakkan PI SOC ditetapkan di berkas parameter (tugas F, Gambar 6)'),
        ('I6 (32 B)', 'sinkron 0xA66A (2), urutan (2), 3 fraksi kunci × 4: C3 di PR, C1 di LR, N2 di SR; 3 indikator inventori × 4: '
         'level akumulator PR, level drum LR, tekanan SR saat tunak [ASUMSI]; status (2), CRC-16 (2)')]
x = b.table(x, rows, [2.4, 13.4], size=8.5, first_col_bold=True, keep=True)

x = b.after(x, '**L4 Anggaran galat dan margin.** Harga bayangan pada titik nominal dari pengali IPOPT; galat tingkat E2.', align='justify')
x.paragraph_format.space_before = docx.shared.Pt(6)
x = b.caption(x, 'Tabel L4 Biaya back-off per batas aktif', keep_next=True)
rows = [('Batas aktif', 'λ (USD/jam per satuan)', 'Galat e', 'λ e (USD/jam)'),
        ('Suhu LNG ≤ −155 °C', '248,3 per K', '0,4 K', '99,3'),
        ('SH SR / PR MP / PR LP / LR ≥ 10 K', '24,7 / 6,9 / 7,9 / 6,2 per K', '0,5 K', '12,4 / 3,5 / 4,0 / 3,1'),
        ('Daya motor LR ≤ 32 MWe', '41,8 per MW', '0,16 MW (0,5%)', '6,7'),
        ('Kondensasi PR (tekanan)', '219,4 per bar', '0,024 bar', '5,3'),
        ('Tekanan buang SR ≤ 60 bar', '8,5 per bar', '0,024 bar', '0,2'),
        ('Jumlah linear', '', '', '134,3 (0,74%)'),
        ('Simulasi 29 kasus D, E2', '', '', 'rata-rata 143,9; maks 180,0 (0,99%)'),
        ('Simulasi, E2 tanda acak', '', '', 'rata-rata 142,1; maks 309,5 (1,69%)')]
x = b.table(x, rows, [5.2, 4.2, 3.0, 3.4], size=9, keep=True)
x = b.after(x, 'Margin yang diperlukan agar batas tidak terlampaui pada galat E1 (simulasi): tekanan isap SR 0,205 bar, ΔT_{min} SCHX '
            '1,342 K (1,729 K di R2), daya motor SR di R21 13,98 MW. Ketiganya menjadi override dengan ambang batas + galat E2.', align='justify')

x = b.after(x, '**L5 Daftar komponen dan biaya.** Harga katalog daring per tanggal akses; perangkat milik tim tidak menambah kas.', align='justify')
x.paragraph_format.space_before = docx.shared.Pt(6)
x = b.caption(x, 'Tabel L5 Daftar komponen (merek, tipe, harga, tempat beli)', keep_next=True)
rows = [('Komponen', 'Merek dan tipe', 'Jml', 'Harga (Rp)', 'Tempat'),
        ('Mikrokontroler', 'Espressif ESP32-DevKitC V4 WROOM-32D', '1', 'milik tim', '–'),
        ('Mikrokontroler cadangan', 'Espressif ESP32-DevKitC V4 WROOM-32D', '1', '81.500', 'CNC Store Bandung [@cncstore]'),
        ('Host model', 'NVIDIA Jetson Orin Nano Developer Kit', '1', 'milik tim', '–'),
        ('Laptop perekam dan M1', 'milik anggota tim', '1', 'milik tim', '–'),
        ('Tampilan', 'OLED 0,96" 128×64 SSD1306, 7 pin SPI', '1', '31.000', 'Supreme ID [@tokooled]'),
        ('PCB papan antarmuka', 'FR4 full masking 10 × 10 cm', '3', '360.000', 'Sirkuitku [@sirkuitku]'),
        ('Komponen pasif dan konektor', 'LED 3 mm (4 warna), tombol taktil 6 × 6 mm, resistor, header', '1 paket', '150.000', 'Tokoteknologi [@tokotek]'),
        ('Penganalisis logika', 'USB 24 MHz 8 kanal (kompatibel sigrok/PulseView)', '1', '89.700', 'Eltech Online [@tokola]'),
        ('Enclosure dan dudukan', 'alokasi tim (B100)', '1', '100.000', '–'),
        ('Solder dan bahan perakitan', 'fluks, pasta solder', '1 paket', '150.000', 'CNC Store Bandung [@cncstore]'),
        ('Pengiriman', 'alokasi tim (B100)', '1', '150.000', '–'),
        ('Cadangan tak terduga', '≈ 18% subtotal', '1', '200.000', '–'),
        ('Total kas', 'batas Rp1.500.000; sisa Rp187.800', '', '1.312.200', '')]
x = b.table(x, rows, [3.4, 5.6, 1.2, 1.9, 3.7], size=8.5, keep=True)

x = b.after(x, '**L6 Mode kegagalan dan uji.** Setiap mode kegagalan memiliki deteksi, respons, dan uji B500.', align='justify')
x.paragraph_format.space_before = docx.shared.Pt(6)
x = b.caption(x, 'Tabel L6 Analisis mode kegagalan ringkas', keep_next=True)
rows = [('Kegagalan', 'Deteksi', 'Respons', 'Uji'),
        ('Tautan I1 putus atau terlambat', 'Umur data > 200 ms (tugas 10 ms)', 'BACKUP ≤ 300 ms; tahan setpoint', 'T-SP5'),
        ('Bingkai rusak', 'CRC-16', 'Tolak; BACKUP bila berulang', 'T-SP5, T-SP8b'),
        ('Bias sensor ≤ E2', '–', 'Ditanggung back-off', 'T-SP2'),
        ('Bias sensor ±5%', 'Tidak selalu terdeteksi', 'Dilaporkan; pencegahan oleh proteksi kilang', 'T-SP8b'),
        ('Berkas parameter salah', 'CRC-32 dan rentang', 'FAULT; tidak masuk AUTO', 'T-SP8c'),
        ('Firmware macet', 'Watchdog tugas 1 s', 'Restart ke INIT; M2.2 menahan setpoint', 'T-SP5'),
        ('Perpindahan daerah bolak-balik', 'Hitung perpindahan per jam', 'Histeresis 2e, tunda ≥ 60 s', 'T-SP8b'),
        ('Integrator jenuh', 'Pemilih tidak aktif', 'Pelacakan integrator', 'T-SP1, T-SP2'),
        ('Model di luar rezim (4 sudut D)', 'Audit fasa SP7', 'Kasus dilaporkan; rezim diperluas di B400', 'T-SP7')]
x = b.table(x, rows, [4.0, 3.9, 5.0, 2.9], size=8.5, keep=True)

x = b.after(x, '**L7 WBS, jaringan, dan kurva-S.** WBS tingkat 1: (1) parameter dan model, A–C, F; (2) perangkat, D, G; (3) firmware, E; '
            '(4) integrasi, H; (5) uji, I–N; (6) laporan, O. Jaringan aktivitas pada simpul dengan durasi (minggu) dan pendahulu: '
            + '; '.join(f"{t['id']} {t['dur']}" + (f" ← {','.join(t['pre'])}" if t['pre'] else '') for t in CALC['tasks'])
            + '. Float = waktu mulai terlambat − waktu mulai tercepat. Kurva-S dihitung dari orang-minggu terencana (total 38).', align='justify')
x.paragraph_format.space_before = docx.shared.Pt(6)
x = b.picture(x, FIG + 'scurve.png', 8.5)
x = b.caption(x, 'Gambar L1 Kurva-S rencana kemajuan')
b.drop(p)

# ---------------------------------------------------------------- finish
for el in LEFT:
    if el.getparent() is not None:
        el.getparent().remove(el)
b.cite(REFS, ref_anchor)
b.fix_footer('B300-TA2627.01.038', '001', '16/12/2026')
if TOC:
    b.set_toc(TOC)
b.save(OUT)
print('saved', OUT)
