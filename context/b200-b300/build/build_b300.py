"""Build B300-TA2627.01.038-001.docx on the ITB B300-2026 template. Model numbers come from angka.py."""
import json
import sys

import docx
from docx.oxml.ns import qn

sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
from lib import Builder, add_runs
from angka import N, f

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


def pc(v, n=2):
    """v as a percentage of the nominal optimum"""
    return f(100 * v / N['J0'], n)


E1, E2 = N['benchmark'], N['design']
T6, T13 = N['tlng0.6'], N['tlng1.28']
R1, R2 = N['regions']
NV, NT = N['cases_valid'], N['cases_total']
SP = N['shadow']
MG = N['margins_E1']
TU = N['tune']
MK = N['makeup']
H0, HB = N['comp_hold0'], N['comp_hold_base']
RG = [f(v, 2) for v in N['rga5']]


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
           'B100 Rev. 2 dan B200 revisi 002, termasuk lapisan komposisi refrigeran (FF-1/FF-2/FF-3 dan pengisian komponen) dan '
           'pasangan pengendali lapisan dasar.')
for r in range(2, len(th.rows)):
    b.set_cell(th.cell(r, 0), '')
    b.set_cell(th.cell(r, 1), '')

# ---------------------------------------------------------------- 1 Pengantar
p = b.par('Ringkas isi B300')
x = b.after(p, f'Dokumen ini merancang pengendali lapisan setpoint untuk tiga siklus refrigeran MFC agar memenuhi SP1–SP8 pada '
            f'B200 [@b200]. Konsep terpilih (K-A) menempatkan pengendali pada mikrokontroler ESP32. Di bawahnya, lapisan dasar '
            f'diemulasikan bersama model kilang virtual pada Jetson Orin Nano, sedangkan parameter pengendali dihitung lebih dahulu '
            f'oleh alat desain di laptop. Pengendali menjalankan self-optimizing control (SOC): beberapa kombinasi pengukuran dijaga '
            f'pada setpoint tetap yang dipilih sedemikian rupa sehingga operasi tetap dekat dengan optimum walaupun kondisi berubah. '
            f'Karena batas yang aktif ikut berubah menurut kondisi, kombinasi itu, H_{{r}}, dihitung per daerah batas aktif. Dari '
            f'{NV} kasus uji yang sah terdapat dua daerah [@jacobsen2011,alstad2009]. '
            f'Setpoint batas aktif digeser sejauh galat ukur (back-off), dan pemilih override menjaga batas yang hampir aktif. '
            f'Lapisan komposisi menjaga FF-1, FF-2, dan FF-3 pada pengisian minimum, lalu menahan komposisi refrigeran pada optimum '
            f'nominal bila sumber komponen tersedia.', align='justify')
x = b.after(x, f'Anggaran galat menuntut akurasi suhu LNG ≤ 0,4 K. Dengan akurasi itu, biaya back-off maksimum dalam simulasi '
            f'adalah {pc(E2["back-off"]["max"])}%, atau {pc(E2["both"]["max"])}% bila tanda galat diacak; keduanya di bawah batas 2%. '
            f'Rancangan ini juga menetapkan siklus kendali '
            f'1 s dengan anggaran waktu hitung ≤ 10 ms terhadap tenggat 100 ms, mesin keadaan lima mode, kas Rp1.312.200 dari batas '
            f'Rp1,5 juta, dan jadwal 16 minggu EL4091 beserta jalur kritisnya.', align='justify')
b.drop(p)
for t in ('Batasan Maksimum: 0,5 halaman.',):
    for q in [q for q in d.paragraphs if q.text.strip() == t]:
        b.drop(q)
p = b.par('Jelaskan bahwa B300 menerjemahkan')
b.after(p, 'B300 menerjemahkan spesifikasi B200 menjadi arsitektur, dekomposisi fungsi, model tingkah laku, pilihan komponen dan '
        'algoritma, serta jadwal yang siap diimplementasikan pada B400 dan diuji pada B500 [@pedoman]. Setiap modul ditelusuri ke '
        'spesifikasi yang dipenuhinya (Lampiran L1). Angka rancangan yang belum diukur ditandai [ASUMSI] beserta uji yang akan '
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
    'komposisi': 'Tim TA TA2627.01.038, “Komposisi refrigeran sebagai variabel operasi,” dokumen kerja equipment/06, repositori proyek, 16 Des. 2026.',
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
        ('Back-off', 'Jarak setpoint dari batas aktif, sebesar galat ukur besaran itu'),
        ('CRC', 'Cyclic Redundancy Check, pemeriksaan keutuhan bingkai data'),
        ('DFD', 'Data Flow Diagram'),
        ('EO', 'Equation-oriented: semua persamaan model diselesaikan serentak'),
        ('H_{r}, c_{s,r}', 'Matriks kombinasi pengukuran dan setpoint SOC untuk daerah r'),
        ('HIL', 'Hardware-in-the-loop'),
        ('IAE, M_{s}', 'Integral galat mutlak; puncak fungsi sensitivitas, ukuran ketahanan loop'),
        ('M1–M5', 'Modul tingkat 1 (Gambar 2)'),
        ('MV, RGA', 'Manipulated variable; relative gain array, ukuran interaksi antarpasangan pengendali'),
        ('PI, SIMC', 'Pengendali proporsional-integral; aturan penalaan Skogestad'),
        ('R1, R2', 'Daerah batas aktif (Subbab 3.2.2)'),
        ('SCHX, MP, LP', 'Penukar kalor pendinginan lanjut; tingkat tekanan menengah dan rendah'),
        ('SH', 'Superheat isap kompresor, yaitu suhu gas isap dikurangi titik embunnya (K)'),
        ('SOC', 'Self-Optimizing Control'),
        ('UART, SPI, GPIO', 'Antarmuka serial asinkron, serial sinkron, dan pin digital'),
        ('x^{*}(0)', 'Komposisi refrigeran dengan biaya terendah pada kondisi nominal'),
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
            'diambil alih operator. Konteksnya ditunjukkan Gambar 1, yang sekaligus menjadi DFD tingkat 0. Masukan dan luaran ini '
            'dipertahankan pada setiap tingkat dekomposisi [@dece].', align='justify')
x = b.picture(x, FIG + 'l0.png', 15.0)
x = b.caption(x, 'Gambar 1 Diagram blok tingkat 0')
x = b.after(x, 'Tiga konsep arsitektur memenuhi tingkat 0 yang sama. Pada **K-A**, pengendali lapisan setpoint berjalan di '
            'mikrokontroler, di atas lapisan dasar yang diemulasikan. Bila pengendali gagal, lapisan dasar tetap bekerja dengan '
            'setpoint terakhir, sesuai struktur kendali berlapis [@skog2004]. Pada **K-B**, lapisan dasar dan lapisan setpoint '
            'sama-sama berjalan di mikrokontroler. Pada **K-C**, sebuah soft-PLC IEC 61131-3 di komputer papan tunggal '
            'berkomunikasi dengan model melalui Modbus TCP.', align='justify')
x = b.after(x, 'Gambar 2 adalah tingkat 1 dari K-A. M1 menghitung parameter sebelum operasi, M2 mewakili kilang dan lapisan '
            'dasarnya, M3 menjalankan F1–F5, M4 adalah papan operator, dan M5 menyediakan daya. Operator hanya berinteraksi melalui '
            'M4 (mode, langkah setpoint manual, dan status), sedangkan insinyur berinteraksi melalui berkas parameter dari M1. '
            'Algoritma utama M3 dijelaskan pada Subbab 3.2.', align='justify')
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
b.after(h221, f'Ketiga konsep dibandingkan dengan matriks keputusan berbobot. Bobot kriteria berasal dari perbandingan berpasangan '
        f'AHP [@saaty], dengan rasio konsistensi CR = {f3(CALC["CR"])} (< 0,10); matriksnya ada pada Lampiran L2. Kriteria '
        f'diturunkan dari B200: C1 ketepatan waktu yang deterministik (SP3, SP5; bobot {f3(w[0])}); C2 kegagalan pengendali tidak '
        f'menghilangkan lapisan dasar (SP2, SP5, syarat gugur N2; {f3(w[1])}); C3 dapat diuji dengan alat ukur fisik (SP6, SP8; '
        f'{f3(w[2])}); C4 biaya dan waktu sesuai konstrain B100 ({f3(w[3])}); dan C5 kemudahan dialihkan ke struktur kendali '
        f'industri ({f3(w[4])}). Skor 1–5 beserta alasannya ada pada Tabel 1.', align='justify')
S = CALC['S']
tot = CALC['tot']
x = b.after(h222, 'K-A unggul pada C1 dan C2. Lapisan setpoint bekerja dengan periode 1 s, dan kegagalannya hanya membuat '
            'setpoint tertahan, sementara lapisan dasar tetap berjalan. K-C unggul pada C5, tetapi jitter Linux dan TCP melemahkan C1, dan '
            'perangkat tambahannya melampaui sisa kas. K-B menggabungkan lapisan dasar dan pengawas, sehingga satu kegagalan '
            'menghilangkan keduanya. K-C baru unggul bila bobot C5 ≥ 0,61, jauh di atas bobot AHP-nya, 0,089.', align='justify')
x = b.caption(x, 'Tabel 1 Matriks keputusan konsep (skor 1–5)', keep_next=True)
fmt = lambda v: f'{v:.2f}'.replace('.', ',')
rows = [('Kriteria (bobot)', 'K-A', 'K-B', 'K-C', 'Alasan skor'),
        (f'C1 Waktu ({fmt(w[0])})', '5', '3', '3', 'K-A: tugas kendali berprioritas tertinggi, anggaran 2,2 ms; K-B: lapisan dasar 10 Hz menambah beban; K-C: jitter Linux dan TCP'),
        (f'C2 Kegagalan ({fmt(w[1])})', '5', '2', '4', 'K-A dan K-C: lapisan dasar terpisah; K-B: satu perangkat untuk kedua lapisan'),
        (f'C3 Keterujian ({fmt(w[2])})', '4', '3', '3', 'UART dapat disadap penganalisis logika; Ethernet K-C sulit diukur dengan alat yang sama'),
        (f'C4 Biaya, waktu ({fmt(w[3])})', '4', '3', '2', 'K-A memakai perangkat milik tim; K-C perlu komputer papan tambahan'),
        (f'C5 Industri ({fmt(w[4])})', '4', '2', '5', 'K-C memakai standar PLC; K-A meniru lapisan pengawas di atas DCS'),
        ('Total berbobot', fmt(tot['K-A']), fmt(tot['K-B']), fmt(tot['K-C']), 'K-A terpilih')]
b.table(x, rows, [3.6, 1.1, 1.1, 1.1, 8.8], size=9, align_center_cols=(1, 2, 3), keep=True)

b.after(h23, 'Sistem yang dikembangkan adalah K-A pada Gambar 2, dengan tiga keputusan utama. Pertama, produk hanya berisi lapisan '
        'setpoint, sehingga proteksi dan lapisan dasar tetap independen sesuai B100. Kedua, model kilang dan lapisan dasar berjalan '
        'di perangkat yang terpisah dari pengendali, sehingga jalur data di antara keduanya berupa kabel fisik yang dapat diukur '
        '(SP3–SP5). Ketiga, parameter dihitung offline dan dimuat dengan pemeriksaan hash, sehingga pengendali tidak menjalankan '
        'optimasi selama operasi. Jetson Orin Nano dipilih sebagai host model karena milik tim dan memisahkan beban model dari '
        'laptop perekam. Laptop menjadi cadangan bila uji waktu hitung pada minggu 17 gagal, dengan kriteria persentil ke-99 '
        'langkah model ≤ 50 ms [@jetson].', align='justify')
for q in [q for q in d.paragraphs if q.text.startswith('Batasan Maksimum')]:
    b.drop(q)

# ---------------------------------------------------------------- 3 Desain sistem
h3 = b.par('Desain Sistem', style='Heading 1')
h31 = b.par('Dekomposisi Fungsi Sistem', style='Heading 2')
b.drop_between(h3, h31)
b.after(h3, 'Desain diturunkan dari atas ke bawah. Tingkat 1 (Gambar 2) diuraikan menjadi modul yang masing-masing memenuhi '
        'spesifikasi tertentu, lalu tingkah laku modul yang menentukan SP2–SP5 dimodelkan. Keputusan desain beserta alternatifnya '
        'dicatat pada Subbab 3.2.4 [@dece,ppa06].', align='justify')
h32 = b.par('Pemodelan Tingkah Laku Sistem', style='Heading 2')
b.drop_between(h31, h32)
x = b.after(h31, 'Tabel 2 memuat fungsi, masukan, dan luaran setiap modul beserta spesifikasi yang dipenuhinya. Antarmuka antarmodul '
            'ada pada Tabel 3, dan format bingkai lengkap pada Lampiran L3.', align='justify')
x = b.caption(x, 'Tabel 2 Dekomposisi fungsi', keep_next=True)
rows = [('Modul', 'Fungsi', 'Masukan', 'Luaran', 'SP'),
        ('M1 Alat desain offline (laptop)', 'Optimasi model v10 (CasADi + IPOPT [@casadi,ipopt]) per kasus D; identifikasi daerah; H_{r} '
         'dengan metode lokal eksak [@alstad2009]; back-off = galat E2; ambang override; penalaan SIMC [@simc2003]; analisis '
         'komposisi J^{*}(x) dan komposisi yang ditahan, x^{*}(0) [@komposisi]', 'Model, D, E2, batas SP2, sumber pengisian',
         'Berkas parameter biner + CRC-32', 'SP1, SP2, SP7'),
        ('M2.1 Model kuasi-tunak', 'Tiap 100 ms: selesaikan model EO dengan metode Newton dari titik sebelumnya, lalu terapkan lag '
         'orde satu dan tunda per besaran (τ dan θ pada Lampiran L3 B200); neraca inventori dan komposisi tiap siklus (pengisian, '
         'pembuangan, kehilangan [ASUMSI])', 'Setpoint lapisan dasar, gangguan d', 'Nilai sebenarnya x, y, z', 'SP1d–e, SP7, SP8a'),
        ('M2.2 Lapisan dasar', f'PI SIMC untuk 4 SH, T_{{LNG}}, dan 3 tekanan. Pasangan di R1: SH1←katup pr1, SH2←pr2, SH3←lr, SH4←sr, '
         f'T_{{LNG}}←daya SR1 (elemen diagonal RGA {RG[0]}/{RG[1]}/{RG[2]}/{RG[3]}/{RG[4]}); 3 pengendali rasio FF-1/2/3; menahan '
         f'setpoint terakhir bila I2 berhenti', 'Bingkai I2', 'MV model', 'SP5'),
        ('M2.3 Injeksi', 'Galat E1/E2 bertanda acak dengan seed; bias ±5%; bingkai hilang, rusak, dan terlambat', 'x, y, z, skenario uji', 'Bingkai I1', 'SP8'),
        ('M2.4 Perekam', 'Menyimpan nilai sebenarnya dan terukur pada 10 Hz', 'x, y, z', 'Berkas uji (I5)', 'SP2, SP6'),
        ('M3.1 Tautan', 'Menerima I1 melalui DMA; memeriksa CRC-16, urutan, dan rentang; mencatat umur data', 'Bingkai I1', 'y, z valid; status data', 'SP3, SP5, SP8c'),
        ('M3.2 Kombinasi', 'c = H_{r} y − c_{s,r} (3–4 nilai); margin setiap batas, z − z_{lim}', 'y, z, daerah r', 'c, margin', 'SP1'),
        ('M3.3 PI dan pemilih', 'Hingga 7 PI (SOC dan override) dengan pelacakan integrator; pemilih min/maks; pemilihan daerah dengan '
         'histeresis', 'c, margin, mode', 'Setpoint mentah', 'SP1, SP2'),
        ('M3.4 Pembatas', 'Batas mutlak (batas SP2 − back-off) dan laju 1% rentang per detik', 'Setpoint mentah', 'Bingkai I2', 'SP2'),
        ('M3.5 Mode', 'Mesin keadaan Gambar 3; memuat dan memeriksa parameter; tugas pengawas umur data tiap 10 ms', 'Status data, tombol, berkas', 'Mode, LED', 'SP4, SP5'),
        ('M3.6 Perekam', 'Mengirim data, perintah, mode, dan kejadian berstempel waktu 1 ms', 'Semua modul M3', 'Aliran rekaman (I4)', 'SP6'),
        ('M3.7 Lapisan komposisi', 'Tiap 60 s: FF-1/2/3 pada pengisian minimum yang menjaga indikator inventori di dalam pita. Bila '
         'sumber komponen tersedia [ASUMSI], PI lambat pada fraksi kunci menahan komposisi di x^{*}(0) melalui laju pengisian '
         'komponen dan vent. Alarm bila fraksi kunci keluar pita', 'Bingkai I6', 'Rasio FF-1/2/3 dan laju pengisian komponen (I2); alarm', 'SP1d–e, SP2'),
        ('M4 Papan', 'OLED 128×64 (mode, daerah, batas terdekat, status data), 4 LED, 4 tombol, TP1–TP4', 'Mode, status', 'Tampilan, tombol', 'SP4'),
        ('M5 Daya', 'USB 5 V ke regulator 3,3 V DevKitC; arus papan ≤ 100 mA [ASUMSI]', 'USB 5 V', '3,3 V', '–')]
x = b.table(x, rows, [2.4, 6.4, 2.6, 2.4, 1.6], size=8.5, first_col_bold=True)
x = b.caption(x, 'Tabel 3 Antarmuka antarmodul', keep_next=True)
x.paragraph_format.space_before = docx.shared.Pt(6)
rows = [('Antarmuka', 'Sinyal dan format', 'Laju dan waktu', 'SP'),
        ('I1 M2 → M3', 'UART 3,3 V, 460,8 kbaud, 8N1; 124 B: sinkron, urutan, waktu, 28 × float32 (y 17, z 11), status, CRC-16', '10 Hz; 2,7 ms per bingkai (2,7% beban)', 'SP3, SP5'),
        ('I2 M3 → M2', 'UART 3,3 V; 80 B: sinkron, urutan, urutan data terakhir, mode, daerah, 17 × float32, status, CRC-16; 92 B bila '
         'tiga laju pengisian komponen dipakai', '1 Hz; 1,7 ms per bingkai (2,0 ms pada 92 B)', 'SP3, SP5'),
        ('I3 M3 ↔ M4', 'SPI 8 MHz ke OLED; GPIO untuk LED, tombol (debounce 20 ms), TP1 RX, TP2 TX, TP3 BACKUP, TP4 siklus', 'Tampilan 4 Hz; LED segera', 'SP4, SP5'),
        ('I4 M1 ↔ M3', 'USB-serial DevKitC 115,2 kbaud; berkas parameter + CRC-32; aliran rekaman', 'Saat INIT; rekaman kontinu', 'SP6'),
        ('I5 M2 → laptop', 'Ethernet; berkas uji berstempel waktu', 'Kontinu', 'SP6'),
        ('I6 M2 → M3', 'Jalur I1, di antara bingkai I1; 32 B: sinkron, urutan, 3 fraksi kunci, 3 indikator inventori, status, CRC-16', '0,1 Hz; 0,7 ms per bingkai', 'SP1d–e')]
x = b.table(x, rows, [2.4, 8.3, 3.6, 1.5], size=8.5, first_col_bold=True)

h32_children = []
x = b.after(h32, 'Tingkah laku M3 dimodelkan dengan tiga cara: mesin keadaan untuk mode, diagram alir untuk satu siklus kendali, dan '
            'DFD tingkat 1 untuk aliran data. Ketiganya memakai nama modul yang sama dengan Gambar 2 [@dece,ppa07].', align='justify')
h = b.after(x, 'Mode operasi', style='Heading 3')
x = b.after(h, 'Gambar 3 menetapkan lima keadaan. INIT tidak pernah langsung berpindah ke AUTO; operator harus memilih AUTO. '
            'Peralihan AUTO → BACKUP terjadi bila data tidak valid (umur > 200 ms, CRC salah, atau di luar rentang). Tugas pengawas '
            'yang berjalan tiap 10 ms membuat peralihan ini selesai ≤ 210 ms, di bawah batas 300 ms pada SP5. BACKUP hanya kembali '
            'ke MANUAL setelah data valid selama 1 s dan operator menekan MODE, sehingga tidak ada peralihan otomatis ke AUTO dengan '
            'data yang baru pulih. Peralihan MANUAL ↔ AUTO berlangsung tanpa loncatan karena integrator PI melacak setpoint yang '
            'sedang dikirim [@astrom].', align='justify')
x = b.picture(x, FIG + 'state.png', 10.0)
x = b.caption(x, 'Gambar 3 Mesin keadaan M3.5')
h = b.after(x, 'Siklus kendali dan daerah batas aktif', style='Heading 3')
x = b.after(h, f'Gambar 4 menunjukkan satu siklus 1 s. Dari {NT} kasus D, {NV} memiliki optimum acuan yang sah, dan kasus-kasus itu '
            f'terbagi atas dua daerah batas aktif. Model memiliki {len(R1["active"]) + R1["free"]} derajat kebebasan operasi. Di daerah '
            f'R1 ({R1["n"]} kasus), {len(R1["active"])} di antaranya habis untuk menjaga batas aktif, sehingga tersisa {R1["free"]} '
            f'yang bebas. Di daerah R2 ({R2["n"]} kasus, umpan −3% dengan air laut 9 °C), satu batas lagi aktif: aliran SR yang '
            f'keluar dari pra-pendingin refrigeran bertekanan rendah tepat berada di titik embunnya, sehingga tersisa {R2["free"]}. '
            f'Untuk derajat kebebasan yang bebas inilah H_{{r}} dihitung: setiap kombinasi c = H_{{r}} y dijaga pada setpoint tetap, '
            f'dan H_{{r}} dipilih agar kerugian akibat gangguan dan galat ukur sekecil mungkin [@alstad2009].', align='justify')
x = b.after(x, 'Daerah ditentukan dari besaran terukur, yaitu selisih suhu aliran SR tersebut terhadap titik embunnya, yang dihitung '
            'dari tekanan dan komposisi. R2 dipilih bila selisih itu kurang dari 2e, dengan e = 0,5 K galat ukurnya. Histeresis 2e '
            'dan tunda pindah ≥ 60 s (sekitar tiga kali τ superheat PR) mencegah perpindahan bolak-balik [ASUMSI, diuji SP8b]. '
            'Pemilih override mengambil alih satu PI bila sebuah batas yang biasanya tidak aktif mendekat. Pada galat E1 ada tiga '
            'batas seperti ini: tekanan isap SR, selisih suhu minimum SCHX, dan daya motor PR (Lampiran L4). Bila semua motor sudah di batas dan margin T_{LNG} habis, batas laju umpan '
            'diturunkan (permintaan 110% pada SP8b). Lapisan komposisi (M3.7) berjalan sekali tiap 60 siklus di tugas yang sama; '
            'keluarannya hanya setpoint pengisian, sehingga anggaran waktu SP3 tidak berubah.', align='justify')
x = b.picture(x, FIG + 'flow.png', 16.0)
x = b.caption(x, 'Gambar 4 Diagram alir siklus kendali M3 (1 s)')
h = b.after(x, 'Aliran data', style='Heading 3')
x = b.after(h, 'Gambar 5 menguraikan proses 0 (Gambar 1) menjadi tujuh proses dan dua penyimpan data; aliran masuk dan keluarnya '
            'sama dengan tingkat 0. Parameter (D1) hanya ditulis insinyur melalui M1 dan dibaca dengan pemeriksaan hash. Rekaman (D2) '
            'ditulis oleh semua proses yang menentukan keputusan, sehingga setiap uji B500 dapat diulang dari rekamannya (SP6).',
            align='justify')
x = b.picture(x, FIG + 'dfd.png', 16.0)
x = b.caption(x, 'Gambar 5 DFD tingkat 1 M3')
h = b.after(x, 'Pilihan algoritma dan komponen', style='Heading 3')
x = b.after(h, 'Tabel 4 mencatat keputusan utama beserta alternatifnya. Angkanya berasal dari model saat ini (model/v10 di '
            'repositori proyek) atau dari katalog; anggaran galat dan biaya rinci ada pada Lampiran L4 dan L5.', align='justify')
x = b.caption(x, 'Tabel 4 Keputusan desain dan alternatifnya', keep_next=True)
zs, zz = TU['SIMC'], TU['ZN']
rows = [('Keputusan', 'Dipilih', 'Alternatif', 'Dasar pemilihan'),
        ('Variabel terkendali SOC', 'c = H_{r} y, 17 pengukuran', 'Himpunan pengukuran tunggal terbaik',
         f'Kerugian rata-rata menurut model linear di sekitar optimum: {f(N["soc_H_E1"], 2)} vs {f(N["soc_single_E1"], 2)} USD/jam pada E1, dan '
         f'{f(N["soc_H_E2"], 2)} vs {f(N["soc_single_E2"], 2)} pada E2 (SP1a)'),
        ('Struktur terhadap gangguan', 'H_{r} per daerah + pemilih', 'Satu struktur tetap',
         f'Struktur tetap layak pada {N["soc_fixed_ok"]} dari {NV} kasus; per daerah dengan override layak pada {NV} dari {NV}, '
         f'kerugian maksimum {f(E1["noise"]["max"], 2)} USD/jam pada E1 [@jacobsen2011]'),
        ('Setpoint batas aktif', 'Back-off = galat E2', 'Tepat di batas',
         f'Tanpa back-off, galat ukur melanggar SP2; biaya back-off maksimum {pc(E2["back-off"]["max"])}% ≤ 2% (tanda acak '
         f'{pc(E2["both"]["max"])}%) [@govatsmark2005]'),
        ('Lapisan komposisi', 'FF-1/2/3 pada pengisian minimum; komposisi ditahan di x^{*}(0)', 'Komposisi mengikuti x^{*}(d); komposisi desain tetap',
         f'Pengisian FF menaikkan J (FF-3 +{f(MK["FF-3"], 2)}, FF-1 +{f(MK["FF-1"], 2)}, FF-2 +{f(MK["FF-2"], 2)} USD/jam per 0,1% '
         f'inventori). Komposisi berubah dalam hitungan hari; menahan x^{{*}}(0) merugikan {f(H0[0])}–{f(H0[1])} USD/jam terhadap '
         f'x^{{*}}(d), menahan komposisi desain {f(HB[0])}–{f(HB[1])} [@komposisi]'),
        ('Model kilang di M2', 'Kuasi-tunak EO + lag', 'Optimasi ulang IPOPT; model dinamik penuh; linear per daerah',
         'Newton rata-rata 12 ms, maksimum 18 ms pada 10 kasus (IPOPT 395 ms > 100 ms; model/v10/diag/timing.txt); model dinamik '
         'penuh perlu volume peralatan yang tidak tersedia; model linear tidak menguji perpindahan daerah'),
        ('Penalaan PI', 'SIMC, τ_{c} = θ', 'Ziegler–Nichols',
         f'Pada loop T_{{LNG}}, ZN memberi IAE gangguan {f(zz["IAE_d"], 2)} vs {f(zs["IAE_d"], 2)} K·s, tetapi puncak MV '
         f'{f(100 * (zz["umax"] / zs["umax"] - 1), 0)}% lebih besar, overshoot {f(zz["over"], 0)}% vs {f(zs["over"], 0)}%, dan '
         f'M_{{s}} {f(zz["Ms"], 2)} vs {f(zs["Ms"], 2)} [@simc2003]'),
        ('Mikrokontroler', 'ESP32-DevKitC V4', 'STM32 Nucleo-F446RE', 'Milik tim, dua inti (kendali dan tampilan terpisah), FPU, 3 UART [@espuart]'),
        ('Tampilan', 'OLED SSD1306 SPI', 'OLED I2C; LCD 16×2', 'SPI: satu layar ≈ 1 ms dan sinyal pilih-chip untuk SP4a; I2C ≈ 23 ms; LCD 32 karakter tidak memuat status'),
        ('Tautan data', 'UART 460,8 kbaud', 'RS-485 Modbus RTU; CAN', 'Bingkai 2,7 ms dan dapat disadap TP1/TP2; RS-485 dan CAN perlu transceiver tanpa menambah uji SP')]
x = b.table(x, rows, [2.9, 2.9, 3.1, 6.9], size=8.5, first_col_bold=True)
x = b.after(x, '**Anggaran waktu SP3.** Dihitung dari bit henti bingkai I1 terakhir: penerimaan DMA ≤ 0,5 ms, CRC dan validasi '
            '≤ 0,2 ms, perhitungan c, PI, pemilih, dan pembatas ≤ 0,5 ms, serta antrean kirim ≤ 1 ms (satu tick FreeRTOS). Totalnya '
            '≤ 2,2 ms. Rancangan memakai batas ≤ 10 ms, sepersepuluh tenggat 100 ms [ASUMSI, diukur pada uji unit dengan TP4]. '
            'Tampilan dan rekaman berjalan di inti 0, sehingga tidak menunda tugas kendali di inti 1.', align='justify')
x.paragraph_format.space_before = docx.shared.Pt(6)
x = b.after(x, f'**Anggaran galat SP1b.** Biaya back-off kira-kira sama dengan Σ λ_{{i}} e_{{i}}. Di sini λ_{{i}} adalah harga '
            f'bayangan batas aktif ke-i, yaitu kenaikan J bila batas itu digeser satu satuan (dari pengali IPOPT), dan e_{{i}} galat '
            f'ukurnya. Suhu LNG mendominasi, dengan λ = {f(SP["Tng4"]["price"], 1)} USD/jam per K. Dengan galat lain pada tingkat '
            f'instrumen [@ros214,ros3051] dan galat T_{{LNG}} 0,4 K, perkiraan linear memberi {f(N["lin_sum"], 1)} USD/jam '
            f'({pc(N["lin_sum"])}%). Simulasi pada {NV} kasus memberi maksimum {f(E2["back-off"]["max"], 1)} USD/jam '
            f'({pc(E2["back-off"]["max"])}%), atau {f(E2["both"]["max"], 1)} USD/jam ({pc(E2["both"]["max"])}%) bila tanda galat '
            f'diacak.', align='justify')
x = b.after(x, f'Akurasi yang lebih longgar cepat menghabiskan anggaran. Target SP1b dan SP1c masih terpenuhi sampai galat '
            f'T_{{LNG}} 0,8 K (L_{{BO}} maksimum {f(N["tlng0.8"]["back-off"]["max"], 1)} USD/jam, {pc(N["tlng0.8"]["back-off"]["max"])}%), '
            f'tetapi pada 0,6 K maksimum dengan tanda acak sudah {f(T6["both"]["max"], 1)} USD/jam ({pc(T6["both"]["max"])}%), di atas 2%. '
            f'Elemen sensor suhu kelas B pada −196 °C (1,28 K) melanggar SP1b: {f(T13["back-off"]["max"], 1)} USD/jam '
            f'({pc(T13["back-off"]["max"])}%) bahkan tanpa tanda acak. Desain memakai galat T_{{LNG}} ≤ 0,4 K agar kasus terburuk '
            f'dengan tanda acak juga tetap di bawah 2%, misalnya dengan elemen yang dikalibrasi bersama transmitter-nya '
            f'[ASUMSI, diperiksa pada B400] (Lampiran L4).', align='justify')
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
x = b.after(h4, 'Gambar 6 memuat pekerjaan EL4091 dari minggu 17 sampai 32, sesuai rencana B100: B400 pada minggu 17–22 dan B500 '
            'pada minggu 23–32 [@b100]. Jalur kritis (float 0) adalah B → E → H → I → J → M → O dan C → F → H. Uji waktu hitung '
            'Jetson (A) dijadwalkan di minggu pertama walaupun memiliki float 4 minggu, karena hasilnya menentukan host model. '
            'Milestone-nya adalah integrasi HIL pada akhir minggu 22 dan laporan B500 pada akhir minggu 32. Penanggung jawab: '
            'B = Bennaya (model, kendali, uji proses), Y = Yoga (perangkat, komunikasi, uji waktu). WBS, jaringan, dan kurva-S ada '
            'pada Lampiran L7 [@dece,lienig].', align='justify')
x = b.picture(x, FIG + 'gantt.png', 16.0)
x = b.caption(x, 'Gambar 6 Gantt chart EL4091 (minggu proyek 17–32)')

# ---------------------------------------------------------------- Lampiran
p = b.par('Lampirkan dokumen pendukung')
x = b.after(p, '**L1 Penelusuran B100 → B200 → B300.** Setiap spesifikasi dipenuhi paling sedikit satu modul, dan setiap modul '
            'memenuhi paling sedikit satu spesifikasi.', align='justify')
x = b.caption(x, 'Tabel L1 Penelusuran spesifikasi ke modul dan uji', keep_next=True)
rows = [('B100', 'B200', 'B300', 'Uji B500'),
        ('N1, F1', 'SP1a–c', 'M1 (daerah, H_{r}, c_{s,r}, back-off); M3.2; M3.3', 'T-SP1: D × E1, E2'),
        ('N1, F1, B100 (komposisi)', 'SP1d–e', 'M1 analisis komposisi; M3.7 pengisian dan komposisi; M2.1 neraca inventori; M2.2 rasio FF-1/2/3', 'T-SP1 komposisi (7 hari)'),
        ('N2, F2', 'SP2, SP8a', 'M1 (batas, ambang override); M3.3 pemilih; M3.4 pembatas', 'T-SP2, T-SP8a'),
        ('N3, F3', 'SP3, SP8b', 'M3.1 DMA; tugas kendali di inti 1; anggaran 2,2 ms', 'T-SP3 (1 jam), uji 8 jam'),
        ('N4, F4', 'SP4, SP5', 'M3.5 mesin keadaan dan pengawas 10 ms; M4 OLED SPI, LED, tombol', 'T-SP4, T-SP5'),
        ('N5, F5', 'SP6, SP7', 'M3.6, M2.4, hash CRC-32; audit model M1', 'T-SP6, T-SP7'),
        ('Tabel 8 B100', 'SP8', 'M2.3 injeksi galat dan cacat data; M3.1 penolakan masukan', 'T-SP8')]
x = b.table(x, rows, [2.4, 2.2, 8.0, 3.2], size=9, keep=True)

A = CALC['A']
x = b.after(x, f'**L2 Matriks AHP kriteria.** Nilai a_{{ij}} menyatakan kepentingan Ci terhadap Cj (skala Saaty 1–9). λ_{{maks}} = '
            f'{f3(CALC["lam"])}, CI = {f3((CALC["lam"] - 5) / 4)}, RI = 1,12, dan CR = {f3(CALC["CR"])}.', align='justify')
x.paragraph_format.space_before = docx.shared.Pt(6)
x = b.caption(x, 'Tabel L2 Perbandingan berpasangan dan bobot', keep_next=True)
names = ['C1', 'C2', 'C3', 'C4', 'C5']


def frac(v):
    if v >= 1:
        return str(int(round(v)))
    return '1/' + str(int(round(1 / v)))


rows = [('', *names, 'Bobot')] + [(names[i], *[frac(A[i][j]) for j in range(5)], f'{w[i]:.3f}'.replace('.', ',')) for i in range(5)]
x = b.table(x, rows, [2.0, 1.6, 1.6, 1.6, 1.6, 1.6, 2.0], size=9, first_col_bold=True, align_center_cols=(1, 2, 3, 4, 5, 6), keep=True)

x = b.after(x, '**L3 Format bingkai.** Semua nilai little-endian. CRC-16/CCITT-FALSE dihitung atas seluruh byte sebelum CRC. Nilai '
            'di luar rentang fisik yang tercatat pada berkas parameter menandai bingkai tidak valid.', align='justify')
x.paragraph_format.space_before = docx.shared.Pt(6)
x = b.caption(x, 'Tabel L3 Isi bingkai I1, I2, dan I6', keep_next=True)
rows = [('Bingkai', 'Isi (byte)'),
        ('I1 (124 B)', 'sinkron 0xA55A (2), urutan (2), waktu ms (4), y: T_{NG1–3}, P_{m} dan P_{l} PR, P_{h} dan P_{l} LR, P_{h}, P_{m}, P_{l} SR, laju PR1, '
         'PR2, LR, SR, T campuran PR, T keluar LR, T keluar SR1 (17 × 4), z: 4 SH, T_{LNG}, 3 daya motor, margin kondensasi PR, ΔT_{min} SCHX, '
         'margin titik embun SR keluar pra-pendingin LP (11 × 4), status (2), CRC-16 (2)'),
        ('I2 (80 B)', 'sinkron 0x5AA5 (2), urutan (2), urutan I1 terakhir yang dipakai (2), mode (1), daerah (1), 17 setpoint × 4: 4 SH, '
         'T_{LNG}, 3 tekanan buang, tekanan antara SR, 4 perintah daya kompresor (PR1, PR2, LR, SR2), batas laju umpan, 3 rasio FF-1/FF-2/FF-3; '
         'status (2), CRC-16 (2). Bila sumber komponen tersedia, tiga laju pengisian komponen (3 × 4) ditambahkan sebelum status (92 B). '
         'Slot yang digerakkan PI SOC ditetapkan di berkas parameter (tugas F, Gambar 6)'),
        ('I6 (32 B)', 'sinkron 0xA66A (2), urutan (2), 3 fraksi kunci × 4: C3 di PR, C1 di LR, N2 di SR; 3 indikator inventori × 4: '
         'level akumulator PR, level drum LR, tekanan SR saat tunak [ASUMSI]; status (2), CRC-16 (2)')]
x = b.table(x, rows, [2.4, 13.4], size=8.5, first_col_bold=True, keep=True)

x = b.after(x, '**L4 Anggaran galat dan margin.** Harga bayangan dihitung pada titik nominal dari pengali IPOPT; galat pada tingkat E2. '
            'Batas luas penukar kalor (UA) juga aktif, tetapi bersifat fisik dan tidak memerlukan back-off.', align='justify')
x.paragraph_format.space_before = docx.shared.Pt(6)
x = b.caption(x, 'Tabel L4 Biaya back-off per batas aktif', keep_next=True)
sh = [SP[k] for k in ('sr.superheat', 'pr1.superheat', 'pr2.superheat', 'lr.superheat')]
rows = [('Batas aktif', 'λ (USD/jam per satuan)', 'Galat e', 'λ e (USD/jam)'),
        ('Suhu LNG ≤ −155 °C', f'{f(SP["Tng4"]["price"], 1)} per K', '0,4 K', f(SP['Tng4']['cost'], 1)),
        ('SH SR / PR MP / PR LP / LR ≥ 10 K', ' / '.join(f(s['price'], 1) for s in sh) + ' per K', '0,5 K', ' / '.join(f(s['cost'], 1) for s in sh)),
        ('Daya motor LR ≤ 32 MW (poros)', f'{f(SP["lr.motor"]["price"], 1)} per MW', f'{f(SP["lr.motor"]["err"], 2)} MW (0,5%)', f(SP['lr.motor']['cost'], 1)),
        ('Kondensasi PR (tekanan)', f'{f(SP["pr.cond"]["price"], 1)} per bar', '0,024 bar', f(SP['pr.cond']['cost'], 1)),
        ('Tekanan buang SR ≤ 60 bar', f'{f(SP["sr.Ph"]["price"], 1)} per bar', '0,024 bar', f(SP['sr.Ph']['cost'], 1)),
        ('Jumlah linear', '', '', f'{f(N["lin_sum"], 1)} ({pc(N["lin_sum"])}%)'),
        (f'Simulasi {NV} kasus D, E2', '', '', f'rata-rata {f(E2["back-off"]["mean"], 1)}; maks {f(E2["back-off"]["max"], 1)} ({pc(E2["back-off"]["max"])}%)'),
        ('Simulasi, E2 tanda acak', '', '', f'rata-rata {f(E2["both"]["mean"], 1)}; maks {f(E2["both"]["max"], 1)} ({pc(E2["both"]["max"])}%)')]
x = b.table(x, rows, [5.2, 4.2, 3.0, 3.4], size=9, keep=True)
x = b.after(x, f'Margin yang diperlukan agar batas yang tidak dikendalikan tetap aman pada galat E1 (simulasi): tekanan isap SR '
            f'{f(MG[0]["sr.Pl"], 2)} bar ({f(MG[1]["sr.Pl"], 2)} bar di R2), selisih suhu minimum SCHX {f(MG[0]["SCHX.dTN"], 2)} K '
            f'({f(MG[1]["SCHX.dTN"], 2)} K di R2), dan daya motor PR {f(MG[0]["pr.motor"], 1)} MW di R1. Ketiganya menjadi override '
            f'dengan ambang batas + galat E2. Pada galat E2 tidak ada batas yang terlampaui.', align='justify')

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

x = b.after(x, '**L6 Mode kegagalan dan uji.** Setiap mode kegagalan memiliki cara deteksi, respons, dan uji B500.', align='justify')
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
        ('Analyser komposisi gagal', 'Nilai beku atau di luar rentang', 'M3.7 menahan laju pengisian terakhir; alarm', 'T-SP8b'),
        (f'Model di luar rezim ({NT - NV} kasus D)', 'Audit fasa SP7', 'Kasus dilaporkan; rezim diperluas di B400', 'T-SP7')]
x = b.table(x, rows, [4.0, 3.9, 5.0, 2.9], size=8.5, keep=True)

x = b.after(x, '**L7 WBS, jaringan, dan kurva-S.** WBS tingkat 1: (1) parameter dan model, A–C dan F; (2) perangkat, D dan G; '
            '(3) firmware, E; (4) integrasi, H; (5) uji, I–N; (6) laporan, O. Jaringan aktivitas pada simpul dengan durasi (minggu) '
            'dan pendahulunya: '
            + '; '.join(f"{t['id']} {t['dur']}" + (f" ← {','.join(t['pre'])}" if t['pre'] else '') for t in CALC['tasks'])
            + '. Float = waktu mulai paling lambat − waktu mulai paling cepat. Kurva-S dihitung dari orang-minggu terencana (total 38).',
            align='justify')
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
