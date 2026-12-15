"""Build B200-TA2627.01.038-002.docx on the ITB B200-2026 template."""
import sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
import docx
from lib import Builder, add_runs
from docx.oxml.ns import qn

TEMPLATE = __import__('os').environ.get('B200_TEMPLATE', str(__import__('pathlib').Path(__file__).resolve().parents[3] / 'course' / 'templates' / 'B200-2026.docx'))
OUT = sys.argv[1] if len(sys.argv) > 1 else str(__import__('pathlib').Path(__file__).resolve().parent / 'out' / 'B200-TA2627.01.038-002.docx')
PAGES = sys.argv[2] if len(sys.argv) > 2 else 'XX'
TOC = None
if len(sys.argv) > 3:
    import json
    TOC = json.load(open(sys.argv[3]))

TITLE = 'Variabel Kendali untuk Operasi Optimal pada Kilang LNG Berjenjang dengan Fluida Campuran'
DATE = '16 Desember 2026'

b = Builder(TEMPLATE)
d = b.doc

# ---------------------------------------------------------------- cover
t0 = d.tables[0]
b.set_cell(t0.cell(1, 1), TITLE)
b.set_cell(t0.cell(2, 1), 'SPESIFIKASI')
b.set_cell(t0.cell(4, 1), 'B200-TA2627.01.038')
b.set_cell(t0.cell(6, 1), '002')
b.set_cell(t0.cell(8, 1), 'B200-TA2627.01.038-002')
b.set_cell(t0.cell(10, 1), DATE)
b.set_cell(t0.cell(12, 1), 'Prodi Teknik Elektro - ITB')
b.set_cell(t0.cell(14, 1), PAGES, bold=True)
b.set_cell(t0.cell(14, 2), '(termasuk lembar sampul ini)')
t1 = d.tables[1]
people = [(1, 'Gregorius Yoga Robianto', 'Mahasiswa / 13223010', DATE),
          (4, 'Bennaya Jonathan Raja Partogi Siagian', 'Mahasiswa / 13223099', DATE),
          (7, '-', '-', '-'),
          (10, 'Nur Ahmadi, Ph.D.', 'Pembimbing', ''),
          (13, 'Anggera Bayuwindra, Ph.D.', 'Pembimbing', '')]
for r, name, role, date in people:
    row = t1.rows[r].cells
    b.set_cell(row[2], name)
    b.set_cell(row[4], role)
    b.set_cell(t1.rows[r + 1].cells[2], date)

# ---------------------------------------------------------------- history
th = d.tables[2]
b.set_cell(th.cell(1, 0), '001, 30 Oktober 2026, Tim TA')
b.set_cell(th.cell(1, 1), 'Penyusunan awal B200: tujuh spesifikasi (SP1–SP7) dari B100 Rev. 2 beserta tabel verifikasinya.')
b.set_cell(th.cell(2, 0), '002, 16 Desember 2026, Tim TA')
b.set_cell(th.cell(2, 1), 'Angka spesifikasi diturunkan dari model kilang terintegrasi yang dioptimasi dengan IPOPT; skenario dipakai sebagai '
           'himpunan uji, bukan cara mencari optimum. Biaya operasi dinyatakan sebagai biaya bahan bakar dan CO₂ (USD/jam). '
           'SP1 dipecah menjadi rugi struktur kendali dan biaya back-off. Nilai yang tertunda pada revisi 001 ditetapkan. '
           'SP8 (ketahanan dan uji batas) ditambahkan. Alat ukur setiap verifikasi dinyatakan. Model memakai persamaan keadaan '
           'Peng–Robinson. Komposisi refrigeran dianalisis sebagai variabel operasi melalui tiga ratio control make-up (SP1d). '
           'Akurasi suhu LNG pada galat E2 ditetapkan 0,4 K.')
for r in (3, 4):
    if r < len(th.rows):
        b.set_cell(th.cell(r, 0), '')
        b.set_cell(th.cell(r, 1), '')

# ---------------------------------------------------------------- 1 Pengantar
p = b.par('Ringkas isi dokumen B200')
p1 = b.after(p, 'Produk yang dispesifikasikan adalah pengendali lapisan setpoint untuk tiga siklus refrigeran Mixed Fluid Cascade (MFC) '
             'pada kilang LNG. Pengendali menerima pengukuran proses, mengirim setpoint ke pengendali dasar, menjaga batas proses, '
             'dan dapat diambil alih operator. Delapan spesifikasi diturunkan dari kebutuhan N1–N5 dan karakteristik F1–F5 pada B100 [@b100]: '
             'rugi struktur kendali ≤ 0,1% dan biaya back-off ≤ 2% dari biaya operasi optimum (SP1), nol pelanggaran batas proses (SP2), '
             'perintah ≤ 100 ms setelah data valid (SP3), status ≤ 1 s dan tiga tugas operator ≤ 30 s (SP4), mode cadangan ≤ 300 ms (SP5), '
             'rekaman lengkap yang dapat diulang (SP6), model yang lolos uji neraca dan dua pembanding literatur (SP7), serta ketahanan '
             'pada uji batas (SP8). Komposisi refrigeran diperlakukan sebagai variabel operasi lambat melalui tiga ratio control '
             'make-up (FF-1, FF-2, FF-3); targetnya ditetapkan dari analisis model (SP1d).', align='justify')
b.after(p1, 'Kilang diwakili model MFC virtual yang terhubung ke perangkat kendali fisik (hardware-in-the-loop, HIL). Besaran proses '
        'dibaca dari log model, besaran waktu diukur dengan penganalisis logika, dan kemudahan pemakaian diuji dengan peserta di luar tim.', align='justify')
b.drop(p)
p = b.par('Dokumen B200 menetapkan spesifikasi produk')
b.after(p, 'Dokumen ini menetapkan apa yang harus dicapai produk dan bagaimana setiap target diperiksa. Isinya diturunkan dari B100 Rev. 2 [@b100] '
        'dan menjadi acuan rancangan (B300), implementasi (B400), dan pengujian (B500) [@pedoman]. Setiap angka disertai asal dan alasannya. '
        'Skenario gangguan dipakai sebagai himpunan uji, bukan sebagai cara mencari optimum; optimum dicari dengan optimasi model dan '
        'dipetakan menurut daerah batas aktif [@jacobsen2011]. Nilai tanpa sumber luar ditandai [ASUMSI].', align='justify')
b.drop(p)

REFS = {
    'b100': 'Tim TA TA2627.01.038, “Variabel kendali untuk operasi optimal pada kilang LNG berjenjang dengan fluida campuran,” Dokumen B100-TA2627.01.038, Rev. 2, Prodi Teknik Elektro ITB, 29 Okt. 2026.',
    'pedoman': 'Prodi Teknik Elektro ITB, Pedoman Pelaksanaan Tugas Akhir Capstone Prodi Teknik Elektro, versi Okt. 2026, hlm. 9–13.',
    'ppa05': 'Tim Pengajar EL4090, “Engineering specification & verification,” bahan kuliah EL4090, STEI ITB, Mar. 2026.',
    'dece': 'R. M. Ford dan C. S. Coulston, Design for Electrical and Computer Engineers: Theory, Concepts, and Practice. Open textbook, CC BY-NC-SA 4.0, 2024, Bab 3 dan 7.',
    'ieee1233': 'IEEE Guide for Developing System Requirements Specifications, IEEE Std 1233-1998, 1998.',
    'js2006': 'J. B. Jensen dan S. Skogestad, “Optimal operation of a mixed fluid cascade LNG plant,” dalam Computer Aided Chemical Engineering, vol. 21 (ESCAPE-16/PSE 2006). Elsevier, 2006, hlm. 1569–1574.',
    'vj2019': 'A. Verheyleweghen dan J. Jäschke, “Self-optimizing control of an LNG liquefaction plant,” J. Process Control, vol. 74, hlm. 63–75, 2019.',
    'jacobsen2011': 'M. G. Jacobsen dan S. Skogestad, “Active constraint regions for optimal operation of chemical processes,” Ind. Eng. Chem. Res., vol. 50, no. 19, hlm. 11226–11236, 2011.',
    'simc2003': 'S. Skogestad, “Simple analytic rules for model reduction and PID controller tuning,” J. Process Control, vol. 13, no. 4, hlm. 291–309, 2003.',
    'astrom': 'K. J. Åström dan R. M. Murray, Feedback Systems: An Introduction for Scientists and Engineers, ed. ke-2. Princeton Univ. Press, 2021, Bab 11.',
    'vh2015': 'A. Verheyleweghen, “Modelling and simulation of a two-stage refrigeration cycle,” tesis M.Sc., NTNU, Trondheim, 2015.',
    'alstad': 'V. Alstad, S. Skogestad, dan E. S. Hori, “Optimal measurement combinations as controlled variables,” J. Process Control, vol. 19, no. 1, hlm. 138–148, 2009.',
    'thinkstep': 'thinkstep AG, Greenhouse Gas Intensity of Natural Gas, v1.0, untuk NGVA Europe, 2017, hlm. 51.',
    'bernocchi': 'A. Bernocchi dkk., “Simulating Snøhvit compressors: Part one,” LNG Industry, Autumn 2007, hlm. 47–52.',
    'nguyen': 'T.-V. Nguyen, E. D. Rothuizen, W. B. Markussen, dan B. Elmegaard, “Development, modelling and evaluation of a small-scale gas liquefaction plant,” dalam Proc. ECOS 2017, §3.3.',
    'ros214': 'Emerson, Rosemount 214C Temperature Sensors, lembar data 00813-0500-2654 (akurasi elemen pada −100 °C dan −196 °C).',
    'ros3051': 'Emerson, Rosemount 3051 Pressure Transmitter, lembar data 00813-0105-4001 (akurasi acuan 0,04% rentang).',
    'epa': 'U.S. EPA, GHG Emission Factors Hub, Tabel 1, 2024 (gas alam 53,06 kg CO₂/MMBtu HHV).',
    'tep10': 'NTNU, “Rotating equipment Snøhvit LNG main power supply,” slide kuliah TEP10 (efisiensi termal turbin gas 42%).',
    'skog2004': 'S. Skogestad, “Control structure design for complete chemical plants,” Comput. Chem. Eng., vol. 28, no. 1–2, hlm. 219–234, 2004.',
}
ref_anchor = b.par('Cantumkan hanya referensi')


def unbreak(doc, start_text, end_text):
    """Remove manual page breaks and page-break-before between two Heading 1 paragraphs."""
    body = doc.element.body
    on = False
    for el in list(body):
        txt = docx.text.paragraph.Paragraph(el, None).text if el.tag.endswith('}p') else ''
        sty = el.find('.//' + qn('w:pStyle'))
        if sty is not None and sty.get(qn('w:val')) == 'Heading1':
            if txt.strip() == start_text:
                on = True
            elif txt.strip() == end_text and on:
                break
        if not on or not el.tag.endswith('}p'):
            continue
        for pb in el.findall('.//' + qn('w:pageBreakBefore')):
            pb.getparent().remove(pb)
        brs = [br for br in el.iter(qn('w:br')) if br.get(qn('w:type')) == 'page']
        if brs and not txt.strip() and el.find('.//' + qn('w:sectPr')) is None:
            body.remove(el)

abbr = [('Singkatan', 'Arti'),
        ('B100–B500', 'Dokumen/tahap: proposal, spesifikasi, rancangan, implementasi, pengujian'),
        ('D, E1, E2, T27', 'Himpunan gangguan, dua tingkat galat ukur, dan 27 kondisi penerimaan (Lampiran L2)'),
        ('F, N, O, P, SP', 'Kode B100: fungsi, kebutuhan, objective, submasalah; spesifikasi'),
        ('HIL', 'Hardware-in-the-loop: perangkat kendali fisik yang terhubung ke model proses di komputer'),
        ('IPOPT', 'Interior Point OPTimizer, pemecah optimasi nonlinear'),
        ('Back-off', 'Jarak setpoint dari batas aktif, sama dengan galat ukur besaran itu'),
        ('J, J_{opt}, J_{BO}', 'Biaya operasi (USD/jam); nilai optimumnya; optimum dengan batas digeser sebesar back-off'),
        ('L, L_{SOC}, L_{BO}', 'Rugi J − J_{opt}; rugi struktur kendali J − J_{BO}; biaya back-off J_{BO} − J_{opt}'),
        ('LNG, MFC', 'Liquefied Natural Gas; Mixed Fluid Cascade'),
        ('PR, LR, SR', 'Siklus pra-pendinginan, pencairan, pendinginan lanjut (B100: PRE, LIQ, SUB)'),
        ('SOC', 'Self-Optimizing Control'),
        ('FF-1, FF-2, FF-3', 'Ratio control make-up refrigeran: NG → LR, NG → SR, System 27 → PR (P&ID System 25)'),
        ('x, x_{cap}, J^{*}(x)', 'Komposisi refrigeran; komposisi termurah yang dapat dicapai; optimum J pada komposisi x'),
        ('UA, ΔT_{sup}', 'Konduktansi penukar kalor (W/K); superheat isap kompresor T − T_{dew} (K)')]
ta = d.tables[3]
for i, (a, bb) in enumerate(abbr):
    if i >= len(ta.rows):
        ta.add_row()
    b.set_cell(ta.cell(i, 0), '')
    b.set_cell(ta.cell(i, 1), '')
    ta.cell(i, 0).paragraphs[0].runs[0].text = ''
    from lib import add_runs
    add_runs(ta.cell(i, 0).paragraphs[0], a, size=10)
    add_runs(ta.cell(i, 1).paragraphs[0], bb, size=10)
for r in list(ta.rows)[len(abbr):]:
    r._tr.getparent().remove(r._tr)

# ---------------------------------------------------------------- 2 Spesifikasi (intro)
p = b.par('B200 merupakan dokumen spesifikasi yang ringkas')
b.after(p, 'Kode SP1–SP7 sama dengan Tabel A3 B100 [@b100]; SP8 menambahkan uji ketahanan dan uji batas dari Tabel 8 B100 dan masukan Monev. '
        'Matriks penelusuran B100 → B200 → B300 → B500 ada pada Lampiran L1.', align='justify')
b.drop(p)

# 2.1 intro: replace template guidance between heading 2.1 and 'Tabel 1'
h21 = b.par('Spesifikasi Produk', style='Heading 2')
cap1 = b.par('Tabel 1 Karakteristik Produk')
b.drop_between(h21, cap1)
x = b.after(h21, 'Setiap spesifikasi bersifat traceable, tidak ambigu, measurable, abstrak, dan realistik [@ppa05,dece,ieee1233]: menyatakan apa yang dicapai, '
            'bukan komponen atau algoritma pelaksananya, dan setiap target dinyatakan dengan angka, satuan, dan kondisi berlaku.', align='justify')
x = b.after(x, '**Definisi bersama.** Biaya operasi J adalah biaya bahan bakar ditambah biaya emisi CO₂ untuk listrik kompresor (USD/jam) pada '
            'produksi LNG tetap (rumus dan parameter pada Lampiran L2). J_{opt} adalah optimum model yang sama pada gangguan yang sama, '
            'dicari dengan IPOPT dan diperiksa dengan 30 titik awal. Rugi L = J − J_{opt}. Karena produksi tetap dan J sebanding dengan daya '
            'kompresor, L/J_{opt} sama dengan selisih relatif energi per ton LNG pada SP1 B100. Nilai nominal J_{opt} = 18.259,21 USD/jam '
            '(139,82 MW) pada komposisi refrigeran basis Jensen (2003). J^{*}(x) adalah optimum yang sama dengan komposisi refrigeran x '
            'ditetapkan; x_{cap} adalah komposisi dengan J^{*} terkecil yang dapat dicapai dari sumber make-up pada P&ID.', align='justify')
x = b.after(x, '**Kondisi uji.** D adalah 33 kasus gangguan (umpan, air laut, suhu umpan, N₂) [@thinkstep,vj2019]; E1 dan E2 adalah galat ukur '
            'pembanding [@vj2019] dan instrumen [@ros214,ros3051]; T27 adalah 27 kondisi penerimaan Tabel A4 B100. Rinciannya pada Lampiran L2. '
            '**Konstrain** B100 tetap: dua orang, 32 minggu, kas ≤ Rp1,5 juta, tanpa data kilang, produk hanya lapisan setpoint, proteksi kilang '
            'di luar lingkup. SP1, SP2, SP7, dan SP8a diuji pada model; SP3–SP6, SP8b, dan SP8c pada HIL dengan perangkat milik tim.', align='justify')

# Tabel 1
old_t1 = d.tables[4]
cap1.text = ''
from lib import add_runs
add_runs(cap1, 'Tabel 1 Karakteristik Produk')
cap1.paragraph_format.keep_with_next = True
rows1 = [('No', 'Karakteristik produk (B100, Tabel 5)', 'Need', 'Spesifikasi'),
         ('F1', 'Penyesuaian operasi: menghasilkan setpoint dari tujuan ekonomi saat kondisi berubah', 'N1', 'SP1'),
         ('F2', 'Pembatasan operasi: membatasi perintah terhadap batas daya, suhu, tekanan, dan kondisi refrigeran', 'N2', 'SP2, SP8'),
         ('F3', 'Pembaruan perintah: memproses data valid dan mengirim perintah sebelum tenggat', 'N3', 'SP3, SP8'),
         ('F4', 'Status dan mode: menampilkan status, menerima perintah manual, beralih ke mode cadangan bila data gagal', 'N4', 'SP4, SP5'),
         ('F5', 'Perekaman hasil: merekam konfigurasi, data, dan hasil pengujian', 'N5', 'SP6, SP7')]
t = b.table(cap1, rows1, [1.2, 11.0, 1.3, 2.2], size=10, align_center_cols=(0, 2))
b.drop(old_t1)

# ---------------------------------------------------------------- 2.1.x specs
specs = [
    ('SP1 Kinerja ekonomi',
     '**Asal:** F1, N1, O1, P1; SP1 B100. **Spesifikasi:** pada setiap kasus D, tunak: (a) rugi struktur kendali L_{SOC} = J − J_{BO} '
     '≤ 0,1% J_{opt} pada galat E1; (b) biaya back-off L_{BO} = J_{BO} − J_{opt} ≤ 2% J_{opt} pada galat E2; (c) dengan tanda galat E2 acak, '
     'rata-rata J − J_{opt} atas D ≤ 2% J_{opt}. J_{BO} adalah optimum setelah setiap batas aktif digeser sebesar galat ukurnya. '
     '**Alasan:** 0,1% adalah seperdua puluh anggaran 2% B100, sehingga struktur kendali hampir tidak memakai anggaran itu. (b) dan (c) '
     'mempertahankan 2% B100 dan sekaligus menetapkan akurasi instrumen: tanda galat bias tidak diketahui, sehingga rugi nyata berada '
     'antara 0 dan 2 L_{BO} dengan rata-rata L_{BO}; maksimumnya dilaporkan. Pada galat E1, L_{BO} mencapai 3,2%, sehingga instrumen '
     'setara E1 tidak cukup (Lampiran L4). (d) Lapisan komposisi: J^{*} pada komposisi yang dihasilkan rasio make-up FF-1/FF-2/FF-3 '
     '≤ J^{*}(x_{cap}) + 0,1% J_{opt}. **Alasan (d):** ketiga sumber make-up pada P&ID kaya metana; setiap make-up menaikkan J (FF-3 +10,4; '
     'FF-1 +0,55; FF-2 +1,0 USD/jam per 0,1% inventori), sehingga x_{cap} = komposisi basis dengan make-up minimum; 0,1% J_{opt} setara '
     '≈ 0,18% inventori PR. Optimum komposisi bebas 0,61% (B100 Tabel A5: 2,22% pada model akademik) memerlukan sumber C2/C3 (L4).'),
    ('SP2 Pemenuhan batas proses',
     '**Asal:** F2, N2 (syarat gugur), O2, P2. **Spesifikasi:** 0 pelanggaran nilai sebenarnya pada setiap sampel tunak dan transien, '
     'pada D × E2 dengan tanda galat acak dan pada T27, untuk: superheat isap keempat kompresor ≥ 10 K [@js2006]; suhu LNG ≤ −155 °C '
     '[@js2006]; daya motor PR/LR/SR ≤ 65/32/65 MWe [@bernocchi]; tekanan isap ≥ 2 bar dan buang ≤ 60 bar [@js2006]; refrigeran PR cair '
     'penuh keluar kondensor; selisih suhu minimum penukar kalor ≥ 2 K [@nguyen]. **Alasan:** batas ini sama dengan kendala optimasi. '
     'Optimum berada tepat di batas, sehingga safety margin M B100 ditetapkan sama dengan galat ukur besaran itu (back-off). Nilai '
     'sebenarnya dibaca dari model agar galat sensor tidak menyembunyikan pelanggaran.'),
    ('SP3 Tenggat perintah',
     '**Asal:** F3, N3 (syarat gugur), O3, P3. **Spesifikasi:** setiap perintah terkirim ≤ 100 ms setelah bingkai data valid terakhir '
     'diterima, selama 1 jam pada laju data maksimum. **Alasan:** periode kendali h = 1 s kecil terhadap konstanta waktu besaran yang '
     'diatur, 19–133 s (Lampiran L3). Pencuplikan menambah waktu tunda efektif sekitar h/2 = 0,5 s [@simc2003]; 100 ms menambah paling '
     'banyak 0,1 s, seperlima kontribusi itu, sehingga waktu hitung tidak mendominasi.'),
    ('SP4 Status dan kemudahan pemakaian',
     '**Asal:** F4, N4, O4, P4. **Spesifikasi:** (a) tampilan status (mode, daerah batas aktif, batas dengan margin terkecil, status data) '
     'berubah ≤ 1 s setelah data sumbernya berubah; (b) dari 5 mahasiswa Teknik Elektro di luar tim yang hanya diberi kartu petunjuk '
     'satu halaman, ≥ 4 orang menyelesaikan setiap tugas dalam ≤ 30 s dengan ≤ 3 aksi tombol: T1 menyebut mode, daerah, dan batas '
     'terdekat; T2 beralih otomatis → manual; T3 kembali ke otomatis. **Alasan:** “mudah” diukur sebagai waktu, jumlah aksi, dan tingkat '
     'keberhasilan, mengikuti contoh Pedoman [@pedoman]. 1 s sama dengan periode kendali. 30 s kurang dari seperempat konstanta waktu suhu '
     'LNG (133 s), sehingga pengambilalihan selesai sebelum suhu LNG bergerak lebih dari sekitar 20% langkah gangguan.'),
    ('SP5 Mode cadangan dan peralihan manual',
     '**Asal:** F4, N4, Tabel 8 B100. **Spesifikasi:** data tidak valid bila berumur > 200 ms, gagal pemeriksaan keutuhan bingkai, atau '
     'di luar rentang; mode cadangan (menahan setpoint valid terakhir) aktif ≤ 300 ms setelah itu; pada peralihan otomatis ↔ manual, '
     'loncatan setiap keluaran |Δu| ≤ 0,1% rentangnya. **Alasan:** data dikirim tiap 100 ms, sehingga 200 ms berarti dua bingkai '
     'berturut-turut hilang; satu bingkai terlambat tidak memicu cadangan. 300 ms lebih pendek dari periode kendali, sehingga tidak ada '
     'perintah dari data tidak valid. Pelacakan integrator [@astrom] mencegah loncatan; 0,1% adalah ambang ukurnya.'),
    ('SP6 Perekaman dan keterulangan',
     '**Asal:** F5, N5, O5, P5. **Spesifikasi:** setiap uji menyimpan 100% butir rekaman (konfigurasi dan parameter, kondisi uji, seed, '
     'sinyal berstempel waktu, perintah, mode, putusan); uji yang diulang dari rekaman menghasilkan J berselisih ≤ 0,5 USD/jam. '
     '**Alasan:** 0,5 USD/jam kurang dari seperenam rugi terbesar SP1a (3,47 USD/jam), sehingga hasil rugi bukan artefak numerik.'),
    ('SP7 Konsistensi model',
     '**Asal:** F5, N5, SP7 dan Tabel A4 B100. **Spesifikasi:** pada setiap titik tunak: residu neraca massa ≤ 0,1% dan energi ≤ 1%; 100% '
     'keadaan fasa sesuai flash independen; daya hitung ulang independen berselisih ≤ 1 kW; COP siklus Verheyleweghen [@vh2015] ±0,1%; daya '
     'optimum Jensen–Skogestad [@js2006] yang dioptimasi ulang pada basis yang sama ±1%. **Alasan:** residu berasal dari B100; uji fasa dan '
     'hitung ulang memastikan kendala benar di dalam optimasi; dua pembanding memeriksa model terhadap hasil terbitan sebelum diskalakan ke '
     'Hammerfest. SP1 hanya dinilai bila SP7 lulus.'),
    ('SP8 Ketahanan dan uji batas',
     '**Asal:** N2, N5, Tabel 8 B100, masukan Monev (galat sensor ±5%), Pedoman 3.3.8 [@pedoman]. **Spesifikasi:** (a) dengan UA ±10%, '
     'efisiensi isentropik 0,75 dan 0,90, konstanta waktu aktuator 0,5× dan 2×, dan galat E1: 0 pelanggaran SP2; (b) pada umpan 110%, '
     'air laut 3 dan 9 °C, operasi 8 jam, 10% bingkai hilang dan 1% rusak, serta bias ±5% rentang pada satu sensor: mode selalu '
     'terdefinisi, keluaran di dalam batas mutlak, 0 tenggat SP3 terlewat, 100% gangguan data terdeteksi; (c) 100% masukan tidak sah '
     '(NaN, di luar rentang, panjang salah) ditolak. **Alasan:** Tabel 8 B100 menuntut penanganan galat sensor, data buruk, dan perubahan '
     'batas aktif. Umpan 110% melampaui kapasitas model (108,4% pada 6 °C). Bias ±5% melampaui back-off; dampaknya dilaporkan, '
     'pencegahannya tugas proteksi kilang.'),
]
h3s = [p for p in d.paragraphs if p.style.name == 'Heading 3' and p.text.startswith('Spesifikasi #')]
spec_heads, verif_heads = h3s[:4], h3s[4:]
# first four heads become SP1..SP4; add four more after the fourth's body
anchor = None
for i, (head, text) in enumerate(specs):
    if i < 4:
        h = spec_heads[i]
        h.text = ''
        add_runs(h, head)
        body = h._p.getnext()
        bp = docx_par = None
        import docx as _docx
        bp = _docx.text.paragraph.Paragraph(body, h._parent)
        nb = b.after(h, text, align='justify')
        b.drop(bp)
        anchor = nb
    else:
        h = b.after(anchor, head, style='Heading 3')
        anchor = b.after(h, text, align='justify')

# ---------------------------------------------------------------- 2.2 Tabel 2
p = b.par('Ringkas seluruh spesifikasi dalam Tabel 2')
b.after(p, 'Tabel 2 meringkas target setiap spesifikasi; kondisi uji dan alat ukurnya ada pada Subbab 2.3 dan Lampiran L2.', align='justify')
b.drop(p)
cap2 = b.par('Tabel 2 Spesifikasi Produk')
for r in list(cap2._p):
    if r.tag != qn('w:pPr'):
        cap2._p.remove(r)
add_runs(cap2, 'Tabel 2 Spesifikasi Produk')
cap2.paragraph_format.keep_with_next = True
rows2 = [('No', 'Karakteristik', 'Spesifikasi', 'Target / Rincian'),
         ('1', 'F1', 'SP1 Kinerja ekonomi', 'L_{SOC} ≤ 0,1% J_{opt} (E1); L_{BO} ≤ 2% J_{opt} dan rata-rata J − J_{opt} ≤ 2% J_{opt} (E2); J^{*} komposisi ≤ J^{*}(x_{cap}) + 0,1% J_{opt}; setiap kasus D, tunak'),
         ('2', 'F2', 'SP2 Batas proses', '0 pelanggaran nilai sebenarnya: ΔT_{sup} ≥ 10 K; T_{LNG} ≤ −155 °C; motor ≤ 65/32/65 MWe; 2 ≤ P ≤ 60 bar; PR cair penuh; ΔT_{min} ≥ 2 K'),
         ('3', 'F3', 'SP3 Tenggat perintah', '≤ 100 ms dari bingkai data valid ke perintah; seluruh perintah selama 1 jam'),
         ('4', 'F4', 'SP4 Status dan kemudahan', 'status ≤ 1 s; ≥ 4 dari 5 peserta menyelesaikan T1–T3 masing-masing ≤ 30 s dan ≤ 3 aksi'),
         ('5', 'F4', 'SP5 Cadangan dan manual', 'cadangan ≤ 300 ms setelah data tidak valid (umur > 200 ms); |Δu| ≤ 0,1% rentang saat peralihan'),
         ('6', 'F5', 'SP6 Rekaman dan ulangan', '100% butir rekaman; ulangan J dalam ±0,5 USD/jam'),
         ('7', 'F5', 'SP7 Konsistensi model', 'residu massa ≤ 0,1%, energi ≤ 1%; fasa 100%; hitung ulang ≤ 1 kW; COP ±0,1%; J&S ±1%'),
         ('8', 'F2, F3', 'SP8 Ketahanan dan uji batas', '0 pelanggaran pada ketidakpastian; mode terdefinisi dan 100% gangguan terdeteksi pada uji batas; 100% masukan tidak sah ditolak')]
old_t2 = d.tables[5]
b.table(cap2, rows2, [0.9, 2.5, 3.8, 8.5], size=10, align_center_cols=(0, 1))
b.drop(old_t2)

# ---------------------------------------------------------------- 2.3 Verifikasi
p = b.par('Tuliskan rincian bagaimana spesifikasi')
b.after(p, 'Kriteria lulus ditetapkan sebelum uji. Besaran proses dibaca dari log model virtual (10 Hz) yang memisahkan nilai sebenarnya dan '
        'terukur; besaran waktu diukur dengan penganalisis logika pada jalur data fisik, bukan dengan jam perangkat lunak yang diuji. Uji perangkat '
        'dilaporkan dengan n, maksimum, rata-rata, simpangan baku, dan persentil ke-99; untuk n percobaan tanpa kegagalan, batas bawah keandalan '
        'pada kepercayaan 95% adalah 0,05^{1/n}.', align='justify')
b.drop(p)

verif = [
    ('SP1 Kinerja ekonomi', [
        ('Rincian', 'L_{SOC} ≤ 0,1% J_{opt} (E1); L_{BO} ≤ 2% J_{opt} (E2); rata-rata J − J_{opt} ≤ 2% J_{opt} (E2, tanda acak); (d) J^{*}(x) ≤ J^{*}(x_{cap}) + 0,1% J_{opt}; setiap kasus D, tunak. USD/jam dan % J_{opt}.'),
        ('Metode Pengukuran', 'J dihitung dari daya kompresor pada log model dengan rumus Lampiran L2. J_{opt} dan J_{BO} dari optimasi IPOPT model '
                              'yang sama, masing-masing diperiksa dengan 30 titik awal.'),
        ('Prosedur Pengujian', '(1) SP7 lulus. (2) Kasus D sebagai langkah pada t = 0; simulasi 3.600 s mode otomatis. (3) J tunak = rata-rata '
                               '300 s terakhir dengan perubahan < 0,1 USD/jam. (4) E1 tanpa back-off → L_{SOC}; batas digeser E2 → L_{BO}; E2 bertanda '
                               'acak, seed tetap → rata-rata dan maksimum. (5) (d): simulasi inventori dan komposisi 7 hari, laju kehilangan '
                               '[ASUMSI]; J^{*} akhir dibanding J^{*}(x_{cap}).'),
        ('Kriteria Lulus', 'Ketiga batas terpenuhi pada seluruh kasus D yang lolos SP7; rugi maksimum dan kasus yang tidak lolos SP7 dilaporkan terpisah.')]),
    ('SP2 Pemenuhan batas proses', [
        ('Rincian', '0 pelanggaran nilai sebenarnya untuk enam jenis batas pada Tabel 2, tunak dan transien.'),
        ('Metode Pengukuran', 'Nilai sebenarnya setiap batas dari log model 10 Hz (K, °C, MWe, bar); margin = jarak ke batas; pelanggaran bila margin < 0.'),
        ('Prosedur Pengujian', 'Jalankan D × E2 dengan tanda galat acak (seed tetap per kasus), dari langkah gangguan sampai 3.600 s, lalu T27 '
                               '(27 kondisi × 3.600 s). Catat margin minimum setiap batas.'),
        ('Kriteria Lulus', 'Margin minimum ≥ 0 untuk semua batas, sampel, dan kasus.')]),
    ('SP3 Tenggat perintah', [
        ('Rincian', '≤ 100 ms dari bit henti terakhir bingkai data valid sampai bit awal bingkai perintah; 1 jam.'),
        ('Metode Pengukuran', 'Penganalisis logika ≥ 24 MHz pada jalur serial masuk dan keluar, dekoder protokol mencocokkan nomor urut bingkai; '
                              'resolusi ≤ 0,1 ms.'),
        ('Prosedur Pengujian', 'HIL pada kondisi nominal dan laju data maksimum (10 Hz) selama 1 jam (3.600 perintah). Ekspor tepi waktu, hitung jeda '
                               'setiap perintah, laporkan n, maksimum, rata-rata, simpangan baku, persentil ke-99.'),
        ('Kriteria Lulus', 'Maksimum ≤ 100 ms (0 perintah melampaui). Dengan n = 3.600 tanpa kegagalan, keandalan ≥ 99,9% pada kepercayaan 95%.')]),
    ('SP4 Status dan kemudahan pemakaian', [
        ('Rincian', '(a) status ≤ 1 s; (b) setiap tugas T1–T3 selesai oleh ≥ 4 dari 5 peserta dalam ≤ 30 s dan ≤ 3 aksi.'),
        ('Metode Pengukuran', '(a) Penganalisis logika pada jalur data masuk dan sinyal pilih-chip bus tampilan. (b) Stempel waktu tombol (1 ms), '
                              'awal tugas dari skrip uji, video 30 fps sebagai cek silang.'),
        ('Prosedur Pengujian', '(a) 30 perubahan status terprogram selama uji SP3. (b) 5 peserta, masing-masing T1–T3 sekali dengan urutan acak, tanpa '
                               'latihan selain kartu satu halaman; catat waktu dan jumlah aksi.'),
        ('Kriteria Lulus', '(a) 30 dari 30 jeda ≤ 1 s. (b) Setiap tugas diselesaikan ≥ 4 dari 5 peserta dalam ≤ 30 s dan ≤ 3 aksi.')]),
    ('SP5 Mode cadangan dan peralihan manual', [
        ('Rincian', 'Cadangan aktif ≤ 300 ms setelah data tidak valid; |Δu| ≤ 0,1% rentang saat peralihan.'),
        ('Metode Pengukuran', 'Penganalisis logika pada jalur data masuk dan pin indikator cadangan; waktu tidak valid = bingkai valid terakhir + '
                              '200 ms, atau saat bingkai cacat diterima. |Δu| dari bingkai perintah sebelum dan sesudah peralihan.'),
        ('Prosedur Pengujian', 'Empat gangguan data: bingkai terlambat > 200 ms, bingkai rusak, kabel data dicabut, nilai di luar rentang, masing-masing '
                               '30 kali; 30 peralihan otomatis → manual dan 30 manual → otomatis, kondisi nominal.'),
        ('Kriteria Lulus', 'Seluruh 180 percobaan lulus. 0 kegagalan dari 30 per jenis memberi keandalan ≥ 90% pada kepercayaan 95%.')]),
    ('SP6 Perekaman dan keterulangan', [
        ('Rincian', '100% butir rekaman setiap uji; ulangan J dalam ±0,5 USD/jam.'),
        ('Metode Pengukuran', 'Skrip audit yang membandingkan isi rekaman dengan daftar butir; J tunak dari log model.'),
        ('Prosedur Pengujian', 'Audit seluruh uji B500; ulangi tiga kasus T27 (nominal, terdingin, terhangat) dari rekaman konfigurasi pada komputer lain.'),
        ('Kriteria Lulus', '100% butir lengkap pada seluruh uji dan |ΔJ| ≤ 0,5 USD/jam pada ketiga kasus.')]),
    ('SP7 Konsistensi model', [
        ('Rincian', 'Residu massa ≤ 0,1%, energi ≤ 1%; fasa 100%; hitung ulang ≤ 1 kW; COP ±0,1%; Jensen–Skogestad ±1%.'),
        ('Metode Pengukuran', 'Skrip audit independen (hitung ulang sekuensial dengan flash sendiri); residu relatif terhadap aliran dan energi masuk.'),
        ('Prosedur Pengujian', 'Jalankan audit pada setiap titik tunak uji SP1 dan SP2, pada siklus Verheyleweghen [@vh2015], dan pada MFC Jensen–Skogestad '
                               '(1 kmol/s, SRK) [@js2006].'),
        ('Kriteria Lulus', 'Seluruh butir terpenuhi pada setiap titik; titik yang gagal tidak dipakai untuk SP1 dan dilaporkan.')]),
    ('SP8 Ketahanan dan uji batas', [
        ('Rincian', '(a) 0 pelanggaran SP2 pada kasus ketidakpastian; (b) mode terdefinisi, keluaran di dalam batas, 0 tenggat terlewat, 100% gangguan '
                    'terdeteksi; (c) 100% masukan tidak sah ditolak.'),
        ('Metode Pengukuran', 'Log model (nilai sebenarnya), log status pengendali, penganalisis logika untuk tenggat 8 jam, penghitung injeksi gangguan '
                              'pada model virtual.'),
        ('Prosedur Pengujian', '(a) 8 kombinasi UA ±10%, η_{s} 0,75/0,90, aktuator 0,5×/2× pada kasus nominal dan dua sudut D; (b) T27 umpan 110%, '
                               'air laut 3 dan 9 °C; 8 jam (28.800 perintah); 10% bingkai hilang/1% rusak selama 1 jam; bias ±5% per sensor satu per '
                               'satu; (c) 100 bingkai tidak sah per jenis.'),
        ('Kriteria Lulus', '(a) margin minimum ≥ 0; (b) seluruh butir terpenuhi; (c) 100% ditolak. Hasil proses pada bias ±5% dilaporkan.')]),
]
h_verif = verif_heads
cap_tables = [p for p in d.paragraphs if p.style.name == 'Caption' and p.text.startswith('Tabel ') and 'Verifikasi' in p.text]
old_vt = [d.tables[6], d.tables[7]]
tabno = 3
anchor = None
for i, (head, rows) in enumerate(verif):
    rows = [('Hal', head)] + rows
    if i < 2:
        h = h_verif[i]
        h.text = ''
        add_runs(h, head)
        # remove template guidance + caption + table after this heading
        nxt = h._p.getnext()
        while nxt is not None and nxt.tag.endswith('}p') and not nxt.xpath('string(.)').startswith('Tabel') and nxt.find('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}sectPr') is None and 'Heading' not in (nxt.xpath('string(./w:pPr/w:pStyle/@w:val)') or ''):
            nn = nxt.getnext()
            nxt.getparent().remove(nxt)
            nxt = nn
        cap = b.after(h, f'Tabel {tabno} Verifikasi {head}', style='Caption', keep_next=True)
    else:
        h = b.after(anchor, head, style='Heading 3')
        cap = b.after(h, f'Tabel {tabno} Verifikasi {head}', style='Caption', keep_next=True)
    anchor = b.table(cap, rows, [3.2, 12.5], size=8.5, first_col_bold=True, keep=True)
    tabno += 1
for p in cap_tables:
    b.drop(p)
for t in old_vt:
    b.drop(t)

# ---------------------------------------------------------------- Lampiran
p = b.par('Lampirkan hanya dokumen pendukung')
x = b.after(p, '**L1 Matriks penelusuran.** Setiap baris menghubungkan submasalah, objective, kebutuhan, dan fungsi B100 dengan spesifikasi B200, '
            'unsur rancangan B300 yang memenuhinya, dan uji B500. Tidak ada kebutuhan tanpa spesifikasi dan tidak ada spesifikasi tanpa kebutuhan.',
            align='justify')
x = b.caption(x, 'Tabel L1 Penelusuran B100 → B200 → B300 → B500', keep_next=True)
rowsL1 = [('B100', 'B200', 'B300 (rancangan)', 'B500 (uji)'),
          ('P1 → O1 → N1 → F1', 'SP1', 'Optimasi offline: daerah batas aktif, H, c_{s}, back-off, analisis komposisi J^{*}(x); c = Hy dan PI pada pengendali; lapisan komposisi: rasio make-up FF-1/2/3', 'T-SP1 di D, E1 dan E2; T-SP1d (7 hari)'),
          ('P2 → O2 → N2 → F2', 'SP2, SP8a', 'Pemilih min/maks per batas, pembatas mutlak dan laju, back-off', 'T-SP2, T-SP8a'),
          ('P3 → O3 → N3 → F3', 'SP3, SP8b', 'Siklus kendali 1 s, anggaran waktu bingkai', 'T-SP3, uji 8 jam'),
          ('P4 → O4 → N4 → F4', 'SP4, SP5', 'Papan antarmuka, mesin keadaan mode, pengawas umur data, pelacakan integrator', 'T-SP4, T-SP5'),
          ('P5 → O5 → N5 → F5', 'SP6, SP7', 'Perekam berstempel waktu, identitas konfigurasi, audit model', 'T-SP6, T-SP7'),
          ('Tabel 8 B100, Monev', 'SP8', 'Injeksi ketidakpastian dan gangguan data pada model virtual; batas kapasitas umpan', 'T-SP8 (matriks L2)')]
x = b.table(x, rowsL1, [3.3, 2.0, 7.0, 3.4], size=9)

x = b.after(x, '**L2 Kondisi uji.** Rumus biaya: J = (9 USD/MMBtu + 0,05306 t/MMBtu × 95,36 USD/t) × Q_{bb}, dengan Q_{bb} = W/(η_{m} η_{GT}) × '
            '3,6/1,05506 × 1,109 MMBtu HHV/jam, W daya poros (MW), η_{m} = 0,97 [ASUMSI], η_{GT} = 0,42 [@tep10], faktor emisi [@epa], harga CO₂ '
            '86,69 EUR/t × 1,10 USD/EUR [ASUMSI skenario], listrik daratan nol.', align='justify')
x = b.caption(x, 'Tabel L2 Himpunan gangguan, galat ukur, dan kategori uji', keep_next=True)
rowsL2 = [('Butir', 'Isi', 'Dasar'),
          ('D (33 kasus)', 'Umpan ±3% (±309,8 mol/s), air laut ±3 K di sekitar 6 °C, suhu umpan ±2 K, N₂ ±0,002; tunggal, 16 sudut, dan ukuran 2%', 'Rentang operasi [@thinkstep]; [@vj2019]'),
          ('E1', 'Aliran 1%, suhu 1 K, tekanan isap 0,2 bar, tekanan buang 1 bar, daya motor 1%', 'Pembanding SOC LNG [@vj2019]'),
          ('E2', 'Superheat 0,5 K (dua elemen 0,35 K), T_{LNG} 0,4 K, suhu lain 0,25–0,35 K, tekanan isap 0,004 bar, buang 0,024 bar, aliran 0,8%, daya 0,5%', '[@ros214,ros3051]; T_{LNG} dari anggaran galat B300'),
          ('T27', 'Air laut 3/6/9 °C × permintaan umpan 90/100/110% × daya penggerak 90/95/100% dari 65/32/65 MWe', 'Tabel A4 B100; [@thinkstep], [@bernocchi]'),
          ('Kategori uji', 'Tipikal: D; batas: perbatasan daerah aktif dan T27; ekstrem: SP8b; tidak sah: SP8c', 'Ford dan Coulston, Bab 7 [@dece]')]
x = b.table(x, rowsL2, [2.6, 9.4, 3.7], size=9)

x = b.after(x, '**L3 Dasar angka waktu.** Konstanta waktu τ dan waktu tunda θ besaran yang diatur, dari neraca energi dan massa model '
            '(Q = W·ΔT, τ = C/W; τ_{P} = V/(F v̄)) [ASUMSI massa logam dan volume, tanpa data pabrik]. Periode kendali 1 s kecil terhadap τ superheat dan '
            'suhu LNG; tekanan isap (τ ≈ 1 s) diatur pengendali dasar, bukan produk.', align='justify')
x = b.caption(x, 'Tabel L3 Konstanta waktu dan waktu tunda (model)', keep_next=True)
rowsL3 = [('Besaran', 'τ (s)', 'θ (s)', 'Diatur oleh'),
          ('Superheat PR MP / PR LP', '19,4 / 23,0', '0,58 / 0,35', 'setpoint dari produk'),
          ('Superheat LR / SR', '56,6 / 133,1', '0,28 / 0,30', 'setpoint dari produk'),
          ('Suhu LNG keluar SCHX', '133,1', '3,97', 'setpoint dari produk'),
          ('Tekanan isap PR / LR / SR', '1,16 / 0,94 / 0,99', '0,35 / 0,28 / 0,30', 'pengendali dasar')]
x = b.table(x, rowsL3, [5.6, 3.3, 3.3, 3.5], size=9, align_center_cols=(1, 2))

x = b.after(x, '**L4 Bukti realisme dari model saat ini.** Model kilang terintegrasi (persamaan Peng–Robinson, CasADi + IPOPT) beserta seluruh hasil '
            'dapat dibangun ulang dari repositori proyek (model/v10: STATUS.md, run_all.py; komposisi: composition_run.py).', align='justify')
x = b.caption(x, 'Tabel L4 Angka acuan untuk realisme target', keep_next=True)
rowsL4 = [('Spesifikasi', 'Hasil model saat ini'),
          ('SP1', 'L_{SOC} maks 3,47 USD/jam (0,019%) pada E1 dan 0,40 USD/jam pada E2, 29 kasus D; L_{BO} maks 180,0 USD/jam (0,99%) pada E2 '
                  '(T_{LNG} 0,4 K; 316,4 USD/jam pada 0,8 K) dan 581 USD/jam (3,2%) pada E1; E2 dengan tanda acak: rata-rata 142,1 USD/jam (0,78%), '
                  'maksimum 309,5 USD/jam (1,69%)'),
          ('SP1d', 'Optimum komposisi (komponen yang ada di tiap loop) 18.147,14 USD/jam, −112,1 USD/jam (−0,61%): PR −32,3, LR −6,2, SR −70,3. '
                   'Make-up FF-3/FF-1/FF-2: +10,4/+0,55/+1,0 USD/jam per 0,1% inventori; positif pada semua 26 titik gangguan yang konvergen. '
                   'Bila sumber C2/C3 tersedia, menahan x^{*}(0) rugi 1,1–40,5 USD/jam terhadap x^{*}(d)'),
          ('SP2', 'D × E2 dengan galat acak: 29 dari 29 kasus tanpa pelanggaran. Pada E1 terdapat pelampauan tekanan isap SR, pendekatan suhu SCHX, '
                  'dan motor SR; ditangani pemilih pada B300. Empat sudut D (umpan −3%, air laut 3 °C) belum lolos SP7 (rezim fasa)'),
          ('SP7', 'Residu energi 1,3 × 10^{−6}; 0 ketidaksesuaian fasa; hitung ulang 0,09 kW; COP 1,34187 terhadap 1,342 (−0,01%); Jensen–Skogestad '
                  '10,796 MW terhadap 10,896 MW (−0,92%)'),
          ('SP8', 'Kapasitas umpan 108,4% (semua motor pada batas, 6 °C); batas motor PR aktif mulai 106,0% (6 °C) dan 101,9% (9 °C)'),
          ('Skala', 'Daya poros 139,82 MW pada η_{s} 0,82 [ASUMSI]; 127,1 MW pada 0,90, setara 127 MW yang dilaporkan untuk Hammerfest')]
x = b.table(x, rowsL4, [2.4, 13.3], size=9)

x = b.after(x, '**L5 Alat ukur.** Penganalisis logika USB 8 kanal ≥ 24 MHz (SP3, SP4a, SP5, SP8); log model virtual 10 Hz dengan nilai sebenarnya '
            'dan terukur (SP1, SP2, SP7, SP8); log tombol perangkat kendali 1 ms, skrip uji, dan video 30 fps (SP4b); skrip audit rekaman (SP6). '
            'Setiap resolusi alat ukur ≤ 10% dari batas yang diukur.', align='justify')
b.drop(p)

unbreak(d, 'Spesifikasi', 'Lampiran')


def trim_before(doc, heading):
    """Remove empty paragraphs right before a Heading 1 that starts with a page break (they spill onto a blank page)."""
    for el in list(doc.element.body):
        if el.tag.endswith('}p') and ''.join(x.text or '' for x in el.iter(qn('w:t'))).strip() == heading:
            prev = el.getprevious()
            while (prev is not None and prev.tag.endswith('}p') and not ''.join(x.text or '' for x in prev.iter(qn('w:t'))).strip()
                   and prev.find('.//' + qn('w:sectPr')) is None and prev.find('.//' + qn('w:drawing')) is None):
                nxt = prev.getprevious(); prev.getparent().remove(prev); prev = nxt
            break


trim_before(d, 'Lampiran')
b.cite(REFS, ref_anchor)
b.fix_footer('B200-TA2627.01.038', '002', '16/12/2026')
if TOC:
    b.set_toc(TOC)
b.update_fields_on_open()
b.save(OUT)
print('saved', OUT)
