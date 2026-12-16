"""Build B200-TA2627.01.038-002.docx on the ITB B200-2026 template. Model numbers come from angka.py."""
import sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
import docx
from lib import Builder, add_runs
from docx.oxml.ns import qn
from angka import N, f

TEMPLATE = __import__('os').environ.get('B200_TEMPLATE', str(__import__('pathlib').Path(__file__).resolve().parents[3] / 'course' / 'templates' / 'B200-2026.docx'))
OUT = sys.argv[1] if len(sys.argv) > 1 else str(__import__('pathlib').Path(__file__).resolve().parent / 'out' / 'B200-TA2627.01.038-002.docx')
PAGES = sys.argv[2] if len(sys.argv) > 2 else 'XX'
TOC = None
if len(sys.argv) > 3:
    import json
    TOC = json.load(open(sys.argv[3]))

TITLE = 'Variabel Kendali untuk Operasi Optimal pada Kilang LNG Berjenjang dengan Fluida Campuran'
DATE = '16 Desember 2026'


def m(v, n=1):
    """signed number with a true minus sign"""
    return ('−' if v < 0 else '') + f(abs(v), n)


def pc(v, n=2):
    """v as a percentage of the nominal optimum"""
    return f(100 * v / N['J0'], n)


J0, W0 = N['J0s'], N['W0s']
E1, E2, Dz = N['benchmark'], N['design'], N['dyn']
T6, T8, T13 = N['tlng0.6'], N['tlng0.8'], N['tlng1.28']
NV, NT = N['cases_valid'], N['cases_total']
MK = N['makeup']
CL = N['comp_loop']
H0, HB = N['comp_hold0'], N['comp_hold_base']
BD = N['borders']
MS = N['motor_s']
TAU = {k: f(v['tau'], 1) for k, v in Dz.items()}
TH = {k: f(v['theta'], 2) for k, v in Dz.items()}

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
b.set_cell(th.cell(2, 1), 'Angka spesifikasi diturunkan dari model kilang terpadu yang dioptimasi dengan IPOPT; skenario gangguan menjadi '
           'himpunan uji, bukan cara mencari optimum. Biaya operasi dinyatakan sebagai biaya bahan bakar dan emisi CO₂ (USD/jam). '
           'SP1 dipisah menjadi kerugian akibat struktur kendali, biaya back-off, dan target lapisan komposisi refrigeran. Model '
           'memakai persamaan keadaan Peng–Robinson, dan rating motor dibaca sebagai daya poros. SP8 (ketahanan dan uji batas) '
           'ditambahkan, dan alat ukur setiap verifikasi ditetapkan.')
for r in (3, 4):
    if r < len(th.rows):
        b.set_cell(th.cell(r, 0), '')
        b.set_cell(th.cell(r, 1), '')

# ---------------------------------------------------------------- 1 Pengantar
p = b.par('Ringkas isi dokumen B200')
x = b.after(p, 'Kilang LNG Hammerfest mencairkan gas alam dengan tiga siklus pendingin bertingkat: pra-pendinginan (PR), pencairan (LR), '
            'dan pendinginan lanjut (SR). Kompresor ketiga siklus digerakkan motor listrik, dan listriknya dibangkitkan turbin gas. '
            'Karena itu, setiap megawatt yang dihemat kompresor berarti bahan bakar dan emisi CO₂ yang berkurang. Produk tugas akhir '
            'ini adalah pengendali lapisan setpoint, yaitu perangkat yang membaca pengukuran proses, menghitung setpoint paling hemat '
            'bagi pengendali dasar, menjaga semua batas proses, dan tetap dapat diambil alih operator.', align='justify')
x = b.after(x, 'Dokumen ini menurunkan delapan spesifikasi dari kebutuhan N1–N5 dan karakteristik F1–F5 pada B100 [@b100]. Kerugian '
            'akibat struktur kendali tidak boleh lebih dari 0,1% biaya optimum, dan biaya jarak aman terhadap batas (back-off) tidak '
            'lebih dari 2% (SP1). Tidak boleh ada satu pun pelanggaran batas proses (SP2). Perintah harus terkirim paling lambat '
            '100 ms setelah data valid diterima (SP3). Status harus tampil dalam 1 s, dan operator harus dapat menyelesaikan tiga '
            'tugas dasar masing-masing dalam 30 s (SP4). Mode cadangan harus aktif dalam 300 ms bila data gagal (SP5). Setiap uji '
            'harus terekam lengkap dan dapat diulang (SP6). Model harus lolos uji neraca dan cocok dengan dua hasil pembanding dari literatur (SP7). '
            'Terakhir, produk harus tetap aman pada uji ketahanan dan uji batas (SP8).', align='justify')
b.after(x, 'Komposisi refrigeran juga diperlakukan sebagai besaran operasi, bukan angka desain yang tetap. Komposisi ini berubah '
        'lambat, dalam hitungan hari, melalui pengisian ulang (make-up) dan pembuangan refrigeran; targetnya termasuk dalam SP1. '
        'Selama pengembangan, kilang diwakili model MFC virtual yang terhubung ke perangkat kendali fisik (hardware-in-the-loop, '
        'HIL). Besaran proses dibaca dari log model, besaran waktu diukur dengan penganalisis logika, dan kemudahan pemakaian '
        'diuji dengan peserta di luar tim.', align='justify')
b.drop(p)
p = b.par('Dokumen B200 menetapkan spesifikasi produk')
b.after(p, 'Dokumen ini menetapkan apa yang harus dicapai produk dan bagaimana setiap target diperiksa. Isinya diturunkan dari '
        'B100 Rev. 2 [@b100] dan menjadi acuan bagi rancangan (B300), implementasi (B400), dan pengujian (B500) [@pedoman]. '
        'Setiap angka disertai asal dan alasannya; nilai tanpa sumber luar ditandai [ASUMSI]. Skenario gangguan dipakai sebagai '
        'himpunan uji. Kondisi optimum setiap skenario dicari dengan optimasi model, lalu dikelompokkan menurut daerah batas '
        'aktif, yaitu rentang kondisi yang optimumnya berada pada kumpulan batas yang sama [@jacobsen2011].', align='justify')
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
    'thinkstep': 'thinkstep AG, Greenhouse Gas Intensity of Natural Gas, v1.0, untuk NGVA Europe, 2017, hlm. 51.',
    'bernocchi': 'A. Bernocchi dkk., “Simulating Snøhvit compressors: Part one,” LNG Industry, Autumn 2007, hlm. 47–52.',
    'siemens2020': 'Siemens Energy, “All-electric LNG maximizes process control in the Arctic,” Gas Processing & LNG, Mar./Apr. 2020.',
    'iec60034': 'IEC 60034-1:2004, Rotating Electrical Machines – Part 1: Rating and Performance, klausul 5.5.3 (salinan IS/IEC 60034-1:2004).',
    'ogj2007': 'S. Mosbergvik, “Statoil to begin Snøhvit LNG operations by yearend 2007,” Oil & Gas Journal, 9 Apr. 2007.',
    'komposisi': 'Tim TA TA2627.01.038, “Komposisi refrigeran sebagai variabel operasi,” dokumen kerja equipment/06, repositori proyek, 16 Des. 2026.',
    'nguyen': 'T.-V. Nguyen, E. D. Rothuizen, W. B. Markussen, dan B. Elmegaard, “Development, modelling and evaluation of a small-scale gas liquefaction plant,” dalam Proc. ECOS 2017, §3.3.',
    'ros214': 'Emerson, Rosemount 214C Temperature Sensors, lembar data 00813-0500-2654 (akurasi elemen pada −100 °C dan −196 °C).',
    'ros3051': 'Emerson, Rosemount 3051 Pressure Transmitter, lembar data 00813-0105-4001 (akurasi acuan 0,04% rentang).',
    'epa': 'U.S. EPA, GHG Emission Factors Hub, Tabel 1, 2024 (gas alam 53,06 kg CO₂/MMBtu HHV).',
    'tep10': 'NTNU, “Rotating equipment Snøhvit LNG main power supply,” slide kuliah TEP10 (efisiensi termal turbin gas 42%).',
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
        ('B100–B500', 'Dokumen atau tahap: proposal, spesifikasi, rancangan, implementasi, pengujian'),
        ('D, E1, E2, T27', 'Himpunan gangguan, dua tingkat galat ukur, dan 27 kondisi penerimaan (Lampiran L2)'),
        ('F, N, O, P, SP', 'Kode B100: fungsi, kebutuhan, objective, submasalah; kode spesifikasi'),
        ('HIL', 'Hardware-in-the-loop: perangkat kendali fisik yang terhubung ke model proses di komputer'),
        ('IPOPT', 'Interior Point OPTimizer, pemecah optimasi nonlinear'),
        ('Back-off', 'Jarak setpoint dari batas aktif, sebesar galat ukur besaran itu'),
        ('J, J_{opt}, J_{BO}', 'Biaya operasi (USD/jam); biaya optimum; biaya optimum setelah batas aktif digeser sejauh back-off'),
        ('L_{SOC}, L_{BO}', 'Kerugian akibat struktur kendali, J − J_{BO}; biaya back-off, J_{BO} − J_{opt}'),
        ('LNG, MFC', 'Liquefied Natural Gas; Mixed Fluid Cascade'),
        ('PR, LR, SR', 'Siklus pra-pendinginan, pencairan, pendinginan lanjut (B100: PRE, LIQ, SUB)'),
        ('SOC', 'Self-Optimizing Control'),
        ('FF-1, FF-2, FF-3', 'Ratio control pengisian refrigeran: gas umpan → LR, gas umpan → SR, System 27 → PR (P&ID System 25)'),
        ('x, x^{*}(d), J^{*}(x)', 'Komposisi refrigeran; komposisi termurah pada gangguan d; biaya optimum bila komposisi ditetapkan x'),
        ('MP, LP', 'Tingkat tekanan menengah dan rendah pada siklus PR'),
        ('SCHX, COP', 'Penukar kalor pendinginan lanjut; coefficient of performance, yaitu kalor yang diserap dibagi kerja kompresor'),
        ('UA, ΔT_{sup}', 'Konduktansi penukar kalor (W/K); superheat isap kompresor, yaitu suhu gas isap dikurangi titik embunnya (K)')]
ta = d.tables[3]
for i, (a, bb) in enumerate(abbr):
    if i >= len(ta.rows):
        ta.add_row()
    b.set_cell(ta.cell(i, 0), '')
    b.set_cell(ta.cell(i, 1), '')
    ta.cell(i, 0).paragraphs[0].runs[0].text = ''
    add_runs(ta.cell(i, 0).paragraphs[0], a, size=10)
    add_runs(ta.cell(i, 1).paragraphs[0], bb, size=10)
for r in list(ta.rows)[len(abbr):]:
    r._tr.getparent().remove(r._tr)

# ---------------------------------------------------------------- 2 Spesifikasi (intro)
p = b.par('B200 merupakan dokumen spesifikasi yang ringkas')
b.after(p, 'Kode SP1–SP7 sama dengan Tabel A3 B100 [@b100]. SP8 menambahkan uji ketahanan dan uji batas dari Tabel 8 B100 dan '
        'masukan Monev. Matriks penelusuran B100 → B200 → B300 → B500 ada pada Lampiran L1.', align='justify')
b.drop(p)

# 2.1 intro: replace template guidance between heading 2.1 and 'Tabel 1'
h21 = b.par('Spesifikasi Produk', style='Heading 2')
cap1 = b.par('Tabel 1 Karakteristik Produk')
b.drop_between(h21, cap1)
x = b.after(h21, 'Setiap spesifikasi harus dapat ditelusuri, tidak ambigu, terukur, abstrak, dan realistis [@ppa05,dece,ieee1233]. '
            'Artinya, spesifikasi menyatakan apa yang dicapai, bukan komponen atau algoritma pelaksananya, dan setiap target '
            'memiliki angka, satuan, dan kondisi berlakunya. Beberapa istilah dipakai di semua spesifikasi, sehingga '
            'didefinisikan lebih dahulu.', align='justify')
x = b.after(x, f'**Biaya operasi dan kerugian.** Biaya operasi J adalah biaya bahan bakar turbin gas yang membangkitkan listrik untuk '
            f'kompresor, ditambah biaya emisi CO₂-nya, dalam USD per jam (rumus pada Lampiran L2). '
            f'Produksi LNG dianggap tetap, sehingga J sebanding dengan daya poros kompresor. Biaya terendah yang dapat dicapai model pada kondisi '
            f'yang sama disebut biaya optimum J_{{opt}}. Nilai ini dicari dengan IPOPT dan diperiksa dari 30 titik awal yang '
            f'berbeda; ketiga puluhnya kembali ke nilai yang sama. Pada kondisi nominal, J_{{opt}} = {J0} USD/jam, setara daya '
            f'poros {W0} MW. Selisih J − J_{{opt}} disebut kerugian (economic loss). Persentasenya terhadap J_{{opt}} '
            f'sama dengan kenaikan relatif energi per ton LNG, besaran yang dipakai SP1 pada B100.', align='justify')
x = b.after(x, '**Back-off.** Optimum hampir selalu berada tepat di beberapa batas proses, misalnya suhu LNG tepat −155 °C. '
            'Pengukuran tidak pernah tepat, sehingga setpoint untuk batas seperti ini ditempatkan sedikit di dalam batas, sejauh '
            'galat ukur besaran tersebut. Jarak ini disebut back-off. J_{BO} adalah biaya optimum setelah setiap batas aktif '
            'digeser sejauh back-off-nya. Dengan demikian, kerugian terbagi dua. Kerugian akibat struktur kendali, '
            'L_{SOC} = J − J_{BO}, adalah biaya tambahan karena pengendali menjaga beberapa besaran pada setpoint tetap, bukan '
            'menghitung ulang optimum setiap saat. Biaya back-off, L_{BO} = J_{BO} − J_{opt}, adalah harga jarak aman tadi.', align='justify')
x = b.after(x, '**Komposisi refrigeran.** J^{*}(x) adalah biaya optimum bila komposisi refrigeran ditetapkan pada x, sedangkan '
            'x^{*}(d) adalah komposisi dengan J^{*} terendah pada gangguan d. Komposisi berubah melalui pengisian ulang (make-up) '
            'dan pembuangan (vent atau drain) refrigeran. Ratio control FF-1, FF-2, dan FF-3 mengatur laju pengisian dari tiga '
            'sumber yang tergambar pada P&ID System 25.', align='justify')
x = b.after(x, '**Kondisi uji.** Himpunan D berisi 33 kasus gangguan pada laju umpan, suhu air laut, suhu umpan, dan kadar N₂ '
            '[@thinkstep,vj2019]. E1 dan E2 adalah dua tingkat galat ukur: E1 dari studi pembanding [@vj2019] dan E2 dari lembar '
            'data instrumen [@ros214,ros3051]. T27 adalah 27 kondisi penerimaan dari Tabel A4 B100. Rinciannya ada pada '
            'Lampiran L2.', align='justify')
x = b.after(x, '**Konstrain.** Konstrain B100 tetap berlaku: dua orang, 32 minggu, kas paling banyak Rp1,5 juta, tanpa data '
            'kilang, produk hanya lapisan setpoint, dan proteksi kilang di luar lingkup. SP1, SP2, SP7, dan SP8a diuji pada model; '
            'SP3–SP6, SP8b, dan SP8c diuji pada HIL dengan perangkat milik tim.', align='justify')

# Tabel 1
old_t1 = d.tables[4]
cap1.text = ''
add_runs(cap1, 'Tabel 1 Karakteristik Produk')
cap1.paragraph_format.keep_with_next = True
rows1 = [('No', 'Karakteristik produk (B100, Tabel 5)', 'Need', 'Spesifikasi'),
         ('F1', 'Penyesuaian operasi: menghasilkan setpoint dari tujuan ekonomi ketika kondisi berubah', 'N1', 'SP1'),
         ('F2', 'Pembatasan operasi: membatasi perintah terhadap batas daya, suhu, tekanan, dan kondisi refrigeran', 'N2', 'SP2, SP8'),
         ('F3', 'Pembaruan perintah: memproses data valid dan mengirim perintah sebelum tenggat', 'N3', 'SP3, SP8'),
         ('F4', 'Status dan mode: menampilkan status, menerima perintah manual, dan beralih ke mode cadangan bila data gagal', 'N4', 'SP4, SP5'),
         ('F5', 'Perekaman hasil: merekam konfigurasi, data, dan hasil pengujian', 'N5', 'SP6, SP7')]
t = b.table(cap1, rows1, [1.2, 11.0, 1.3, 2.2], size=10, align_center_cols=(0, 2))
b.drop(old_t1)

# ---------------------------------------------------------------- 2.1.x specs (each: lead + origin, target, reason)
specs = [
    ('SP1 Kinerja ekonomi', [
        'Produk harus menjaga kilang tetap dekat dengan operasi termurahnya ketika kondisi berubah. **Asal:** F1, N1, O1, P1; '
        'SP1 B100.',
        '**Target.** Pada setiap kasus D dalam keadaan tunak: (a) L_{SOC} ≤ 0,1% J_{opt} pada galat E1; (b) L_{BO} ≤ 2% J_{opt} '
        'pada galat E2; (c) bila tanda galat E2 diacak, rata-rata kerugian J − J_{opt} atas D ≤ 2% J_{opt}. Untuk lapisan '
        'komposisi: (d) FF-1, FF-2, dan FF-3 bekerja pada laju pengisian minimum yang menjaga inventori setiap siklus; (e) bila '
        'sumber komponen C2, C3, dan N₂ dapat dipakai untuk pengisian [ASUMSI], biaya optimum pada komposisi yang dipertahankan '
        'paling banyak 0,2% J_{opt} di atas biaya optimum pada komposisi terbaiknya, J^{*}(x^{*}(d)).',
        f'**Alasan.** Batas 0,1% adalah seperdua puluh anggaran 2% B100, sehingga struktur kendali hampir tidak memakai anggaran '
        f'itu. Target (b) dan (c) mempertahankan anggaran 2% sekaligus menetapkan akurasi instrumen. Tanda galat yang sebenarnya '
        f'tidak diketahui, sehingga kerugian nyata berada di antara nol dan sekitar dua kali L_{{BO}}; nilai maksimumnya '
        f'dilaporkan. Pada galat E1, biaya back-off mencapai {pc(E1["back-off"]["max"])}%, dan lima kasus dengan umpan +3% tidak '
        f'lagi memiliki titik operasi yang layak setelah batasnya digeser. Jadi, instrumen setingkat E1 tidak cukup (Lampiran L4).',
        f'Untuk lapisan komposisi, setiap pengisian dari ketiga sumber pada P&ID menaikkan J, karena ketiganya kaya metana: FF-3 +{f(MK["FF-3"], 2)}, '
        f'FF-1 +{f(MK["FF-1"], 2)}, dan FF-2 +{f(MK["FF-2"], 2)} USD/jam per 0,1% inventori yang diganti [@komposisi]. Karena '
        f'itu, laju pengisian dijaga minimum (target d). Komposisi sendiri berubah lambat, dengan konstanta waktu sekitar '
        f'{f(N["ff_tau_days"], 0)} hari, sehingga tidak dapat mengikuti gangguan yang berubah dalam hitungan jam. Menahan '
        f'komposisi pada optimum nominalnya, x^{{*}}(0), merugikan {f(H0[0])}–{f(H0[1])} USD/jam (paling banyak {pc(H0[1])}%) terhadap x^{{*}}(d), sedangkan menahan '
        f'komposisi desain merugikan {f(HB[0])}–{f(HB[1])} USD/jam. Batas 0,2% pada target (e) adalah sepersepuluh anggaran B100. Arah '
        f'komposisi optimum memerlukan C2 dan C3, yang diproduksi di lokasi (System 26) tetapi tidak tergambar pada P&ID System 25; '
        f'pemakaiannya untuk pengisian refrigeran masih perlu dikonfirmasi.']),
    ('SP2 Pemenuhan batas proses', [
        'Produk tidak boleh membuat satu pun batas proses terlampaui. **Asal:** F2, N2 (syarat gugur), O2, P2.',
        '**Target.** Tidak ada satu pun pelanggaran pada nilai sebenarnya, baik pada sampel tunak maupun transien, untuk D × E2 '
        'dengan tanda galat acak dan untuk T27. Batas yang dijaga: superheat isap keempat kompresor ≥ 10 K [@js2006]; suhu LNG ≤ −155 °C [@js2006]; '
        'daya poros motor PR, LR, dan SR ≤ 65, 32, dan 65 MW [@siemens2020]; tekanan isap ≥ 2 bar dan tekanan buang ≤ 60 bar '
        '[@js2006]; refrigeran PR keluar kondensor dalam keadaan cair penuh; selisih suhu minimum di setiap penukar kalor ≥ 2 K '
        '[@nguyen].',
        f'**Alasan.** Batas-batas ini sama dengan kendala optimasi. Karena optimum berada tepat di batas, safety margin M pada '
        f'B100 ditetapkan sama dengan galat ukur besaran itu, yaitu back-off. Nilai sebenarnya dibaca dari model agar galat sensor '
        f'tidak menyembunyikan pelanggaran. Rating motor dibaca sebagai daya poros, sesuai definisi rating motor pada IEC 60034-1 '
        f'[@iec60034] dan data pemasok motor [@siemens2020]. Satu sumber lain mencantumkan angka yang sama dalam MWe [@bernocchi]; '
        f'bila bacaan itu yang benar, batas daya poros turun 3% dan biaya optimum naik sekitar 32–35 USD/jam. Bacaan ini masih '
        f'perlu dikonfirmasi. Pada titik nominal, beban poros motor adalah {f(MS[0], 1)} MW (PR), {f(MS[1], 1)} MW (LR), dan '
        f'{f(MS[2], 1)} MW (SR); '
        f'motor LR tepat berada di batasnya.']),
    ('SP3 Tenggat perintah', [
        'Setiap perintah harus terkirim sebelum datanya menjadi usang. **Asal:** F3, N3 (syarat gugur), O3, P3.',
        '**Target.** Setiap perintah terkirim paling lambat 100 ms setelah bingkai data valid terakhir diterima, selama 1 jam pada '
        'laju data maksimum.',
        f'**Alasan.** Periode kendali 1 s jauh lebih kecil daripada konstanta waktu besaran yang diatur, yaitu '
        f'{f(Dz["sh1"]["tau"], 0)}–{f(Dz["tc1"]["tau"], 0)} s (Lampiran L3). Pencuplikan dengan periode h menambah waktu tunda '
        f'efektif sekitar h/2 = 0,5 s [@simc2003]. Tenggat 100 ms menambah paling banyak 0,1 s, seperlima kontribusi '
        f'pencuplikan, sehingga waktu hitung tidak mendominasi.']),
    ('SP4 Status dan kemudahan pemakaian', [
        'Operator harus dapat membaca keadaan produk dan mengambil alih kendali dengan cepat. **Asal:** F4, N4, O4, P4.',
        '**Target.** (a) Tampilan status (mode, daerah batas aktif, batas dengan margin terkecil, dan status data) berubah paling '
        'lambat 1 s setelah data sumbernya berubah. (b) Dari 5 mahasiswa Teknik Elektro di luar tim yang hanya diberi kartu '
        'petunjuk satu halaman, paling sedikit 4 orang menyelesaikan setiap tugas dalam 30 s dengan paling banyak 3 aksi tombol. '
        'Tugas T1: menyebut mode, daerah, dan batas terdekat; T2: beralih dari otomatis ke manual; T3: kembali ke otomatis.',
        f'**Alasan.** Kata “mudah” diukur sebagai waktu, jumlah aksi, dan tingkat keberhasilan, mengikuti contoh Pedoman '
        f'[@pedoman]. Batas 1 s sama dengan periode kendali. Batas 30 s kurang dari seperempat konstanta waktu suhu LNG '
        f'({f(Dz["tc1"]["tau"], 0)} s), sehingga pengambilalihan selesai sebelum suhu LNG bergerak lebih dari sekitar 20% '
        f'langkah gangguan.']),
    ('SP5 Mode cadangan dan peralihan manual', [
        'Bila data gagal, produk harus berhenti memakai data itu tanpa mengguncang proses. **Asal:** F4, N4, Tabel 8 B100.',
        '**Target.** Data dinyatakan tidak valid bila berumur lebih dari 200 ms, gagal pemeriksaan keutuhan bingkai, atau berada '
        'di luar rentang. Mode cadangan, yang menahan setpoint valid terakhir, aktif paling lambat 300 ms setelah itu. Pada '
        'peralihan otomatis ↔ manual, loncatan setiap keluaran |Δu| ≤ 0,1% rentangnya.',
        '**Alasan.** Data dikirim tiap 100 ms, sehingga batas 200 ms berarti dua bingkai berturut-turut hilang; satu bingkai '
        'terlambat tidak memicu mode cadangan. Batas 300 ms lebih pendek daripada periode kendali, sehingga tidak ada perintah '
        'yang dihitung dari data tidak valid. Pelacakan integrator [@astrom] mencegah loncatan, dan 0,1% adalah ambang ukurnya.']),
    ('SP6 Perekaman dan keterulangan', [
        'Setiap hasil uji harus dapat diperiksa ulang oleh orang lain. **Asal:** F5, N5, O5, P5.',
        '**Target.** Setiap uji menyimpan 100% butir rekaman, yaitu konfigurasi dan parameter, kondisi uji, seed, sinyal '
        'berstempel waktu, perintah, mode, dan putusan. Uji yang diulang dari rekaman menghasilkan J yang berselisih paling '
        'banyak 0,5 USD/jam.',
        f'**Alasan.** Nilai 0,5 USD/jam kurang dari sepersembilan kerugian terbesar pada SP1a ({f(E1["noise"]["max"], 2)} '
        f'USD/jam), sehingga kerugian yang dilaporkan bukan artefak numerik.']),
    ('SP7 Konsistensi model', [
        'Model yang dipakai untuk menilai produk harus benar lebih dahulu. **Asal:** F5, N5, SP7 dan Tabel A4 B100.',
        '**Target.** Pada setiap titik tunak, residu neraca massa ≤ 0,1% dan neraca energi ≤ 1%; keadaan fasa 100% sesuai dengan '
        'perhitungan flash independen; daya yang dihitung ulang secara independen berselisih ≤ 1 kW. Model juga harus '
        'mereproduksi COP siklus Verheyleweghen [@vh2015] dalam ±0,1% dan daya optimum Jensen–Skogestad [@js2006] dalam ±1% '
        'bila dioptimasi ulang pada basis yang sama.',
        '**Alasan.** Batas residu berasal dari B100. Uji fasa dan hitung ulang memastikan kendala di dalam optimasi benar. Dua '
        'pembanding memeriksa model terhadap hasil terbitan sebelum model diskalakan ke Hammerfest. SP1 hanya dinilai bila SP7 '
        'lulus.']),
    ('SP8 Ketahanan dan uji batas', [
        'Produk harus tetap aman ketika model, sensor, atau jalur data tidak sempurna. **Asal:** N2, N5, Tabel 8 B100, masukan '
        'Monev (galat sensor ±5%), Pedoman 3.3.8 [@pedoman].',
        '**Target.** (a) Dengan UA ±10%, efisiensi isentropik 0,75 dan 0,90, konstanta waktu aktuator setengah dan dua kali nilai '
        'nominal, serta galat E1: tidak ada pelanggaran SP2. (b) Pada permintaan umpan 110%, air laut 3 dan 9 °C, operasi 8 jam, 10% '
        'bingkai hilang dan 1% rusak, serta bias ±5% rentang pada satu sensor: mode selalu terdefinisi, keluaran tetap di dalam '
        'batas mutlak, tidak ada tenggat SP3 yang terlewat, dan 100% gangguan data terdeteksi. (c) Semua masukan tidak sah '
        '(NaN, di luar rentang, panjang salah) ditolak.',
        f'**Alasan.** Tabel 8 B100 menuntut penanganan galat sensor, data buruk, dan perubahan batas aktif. Permintaan umpan 110% '
        f'sengaja melampaui kapasitas model, yang pada air laut 9 °C berakhir di sekitar {f(100 * BD[9.0]["no solution"], 1)}%. '
        f'Bias ±5% melampaui back-off; dampaknya dilaporkan, sedangkan pencegahannya adalah tugas sistem proteksi kilang.']),
]
h3s = [p for p in d.paragraphs if p.style.name == 'Heading 3' and p.text.startswith('Spesifikasi #')]
spec_heads, verif_heads = h3s[:4], h3s[4:]
# first four heads become SP1..SP4; add four more after the fourth's body
anchor = None
for i, (head, pars) in enumerate(specs):
    if i < 4:
        h = spec_heads[i]
        h.text = ''
        add_runs(h, head)
        bp = docx.text.paragraph.Paragraph(h._p.getnext(), h._parent)
        nb = h
        for t in pars:
            nb = b.after(nb, t, align='justify')
        b.drop(bp)
        anchor = nb
    else:
        h = b.after(anchor, head, style='Heading 3')
        anchor = h
        for t in pars:
            anchor = b.after(anchor, t, align='justify')

# ---------------------------------------------------------------- 2.2 Tabel 2
p = b.par('Ringkas seluruh spesifikasi dalam Tabel 2')
b.after(p, 'Tabel 2 meringkas target setiap spesifikasi. Kondisi uji dan alat ukurnya ada pada Subbab 2.3 dan Lampiran L2.', align='justify')
b.drop(p)
cap2 = b.par('Tabel 2 Spesifikasi Produk')
for r in list(cap2._p):
    if r.tag != qn('w:pPr'):
        cap2._p.remove(r)
add_runs(cap2, 'Tabel 2 Spesifikasi Produk')
cap2.paragraph_format.keep_with_next = True
rows2 = [('No', 'Karakteristik', 'Spesifikasi', 'Target / Rincian'),
         ('1', 'F1', 'SP1 Kinerja ekonomi', 'L_{SOC} ≤ 0,1% J_{opt} (E1); L_{BO} ≤ 2% J_{opt} dan rata-rata J − J_{opt} ≤ 2% J_{opt} (E2, tanda acak); FF-1/2/3 pada pengisian minimum; komposisi yang dipertahankan ≤ 0,2% J_{opt} di atas J^{*}(x^{*}(d)); setiap kasus D, tunak'),
         ('2', 'F2', 'SP2 Batas proses', 'Nol pelanggaran nilai sebenarnya: ΔT_{sup} ≥ 10 K; T_{LNG} ≤ −155 °C; daya poros motor ≤ 65/32/65 MW; 2 ≤ P ≤ 60 bar; PR cair penuh; ΔT_{min} ≥ 2 K'),
         ('3', 'F3', 'SP3 Tenggat perintah', '≤ 100 ms dari bingkai data valid ke perintah; seluruh perintah selama 1 jam'),
         ('4', 'F4', 'SP4 Status dan kemudahan', 'Status ≤ 1 s; ≥ 4 dari 5 peserta menyelesaikan T1–T3, masing-masing ≤ 30 s dan ≤ 3 aksi'),
         ('5', 'F4', 'SP5 Cadangan dan manual', 'Cadangan ≤ 300 ms setelah data tidak valid (umur > 200 ms); |Δu| ≤ 0,1% rentang saat peralihan'),
         ('6', 'F5', 'SP6 Rekaman dan ulangan', '100% butir rekaman; ulangan J dalam ±0,5 USD/jam'),
         ('7', 'F5', 'SP7 Konsistensi model', 'Residu massa ≤ 0,1%, energi ≤ 1%; fasa 100%; hitung ulang ≤ 1 kW; COP ±0,1%; Jensen–Skogestad ±1%'),
         ('8', 'F2, F3', 'SP8 Ketahanan dan uji batas', 'Nol pelanggaran pada ketidakpastian; mode terdefinisi dan 100% gangguan terdeteksi pada uji batas; 100% masukan tidak sah ditolak')]
old_t2 = d.tables[5]
b.table(cap2, rows2, [0.9, 2.5, 3.8, 8.5], size=10, align_center_cols=(0, 1))
b.drop(old_t2)

# ---------------------------------------------------------------- 2.3 Verifikasi
p = b.par('Tuliskan rincian bagaimana spesifikasi')
b.after(p, 'Kriteria lulus ditetapkan sebelum uji dijalankan. Besaran proses dibaca dari log model virtual (10 Hz), yang mencatat '
        'nilai sebenarnya dan nilai terukur secara terpisah. Besaran waktu diukur dengan penganalisis logika pada jalur data '
        'fisik, bukan dengan jam perangkat lunak yang sedang diuji. Uji perangkat dilaporkan dengan n, maksimum, rata-rata, '
        'simpangan baku, dan persentil ke-99. Untuk n percobaan tanpa kegagalan, batas bawah keandalan pada tingkat kepercayaan '
        '95% adalah 0,05^{1/n}.', align='justify')
b.drop(p)

verif = [
    ('SP1 Kinerja ekonomi', [
        ('Rincian', 'L_{SOC} ≤ 0,1% J_{opt} (E1); L_{BO} ≤ 2% J_{opt} (E2); rata-rata J − J_{opt} ≤ 2% J_{opt} (E2, tanda acak); '
                    'FF-1/2/3 pada pengisian minimum; komposisi yang dipertahankan ≤ 0,2% J_{opt} di atas J^{*}(x^{*}(d)); setiap '
                    'kasus D, tunak. Satuan USD/jam dan % J_{opt}.'),
        ('Metode Pengukuran', 'J dihitung dari daya kompresor pada log model dengan rumus Lampiran L2. J_{opt} dan J_{BO} berasal '
                              'dari optimasi IPOPT pada model yang sama, masing-masing diperiksa dari 30 titik awal.'),
        ('Prosedur Pengujian', '(1) Pastikan SP7 lulus. (2) Berikan kasus D sebagai langkah pada t = 0, lalu simulasikan 3.600 s '
                               'dalam mode otomatis. (3) J tunak adalah rata-rata 300 s terakhir, dengan perubahan < 0,1 USD/jam. '
                               '(4) Galat E1 tanpa back-off memberi L_{SOC}; batas yang digeser sejauh E2 memberi L_{BO}; galat E2 '
                               'bertanda acak dengan seed tetap memberi rata-rata dan maksimum. (5) Untuk komposisi, simulasikan '
                               'inventori dan komposisi selama 7 hari dengan laju kehilangan [ASUMSI], lalu bandingkan J^{*} akhir '
                               'dengan J^{*}(x^{*}(d)).'),
        ('Kriteria Lulus', 'Semua target terpenuhi pada seluruh kasus D yang lolos SP7. Kerugian maksimum dan kasus yang tidak lolos '
                           'SP7 dilaporkan terpisah.')]),
    ('SP2 Pemenuhan batas proses', [
        ('Rincian', 'Nol pelanggaran nilai sebenarnya untuk enam jenis batas pada Tabel 2, tunak dan transien.'),
        ('Metode Pengukuran', 'Nilai sebenarnya setiap batas dibaca dari log model 10 Hz (K, °C, MW, bar). Margin adalah jarak ke '
                              'batas; pelanggaran terjadi bila margin < 0.'),
        ('Prosedur Pengujian', 'Jalankan D × E2 dengan tanda galat acak (seed tetap per kasus), dari langkah gangguan sampai 3.600 s, '
                               'lalu T27 (27 kondisi × 3.600 s). Catat margin minimum setiap batas.'),
        ('Kriteria Lulus', 'Margin minimum ≥ 0 untuk semua batas, sampel, dan kasus.')]),
    ('SP3 Tenggat perintah', [
        ('Rincian', '≤ 100 ms dari bit henti terakhir bingkai data valid sampai bit awal bingkai perintah; selama 1 jam.'),
        ('Metode Pengukuran', 'Penganalisis logika ≥ 24 MHz pada jalur serial masuk dan keluar; dekoder protokol mencocokkan nomor '
                              'urut bingkai; resolusi ≤ 0,1 ms.'),
        ('Prosedur Pengujian', 'Jalankan HIL pada kondisi nominal dan laju data maksimum (10 Hz) selama 1 jam (3.600 perintah). '
                               'Ekspor tepi waktu, hitung jeda setiap perintah, lalu laporkan n, maksimum, rata-rata, simpangan '
                               'baku, dan persentil ke-99.'),
        ('Kriteria Lulus', 'Maksimum ≤ 100 ms, tanpa satu pun perintah yang melampaui. Dengan n = 3.600 tanpa kegagalan, keandalan '
                           '≥ 99,9% pada tingkat kepercayaan 95%.')]),
    ('SP4 Status dan kemudahan pemakaian', [
        ('Rincian', '(a) Status ≤ 1 s; (b) setiap tugas T1–T3 diselesaikan ≥ 4 dari 5 peserta dalam ≤ 30 s dan ≤ 3 aksi.'),
        ('Metode Pengukuran', '(a) Penganalisis logika pada jalur data masuk dan sinyal pilih-chip bus tampilan. (b) Stempel waktu '
                              'tombol (1 ms), awal tugas dari skrip uji, dan video 30 fps sebagai pemeriksaan silang.'),
        ('Prosedur Pengujian', '(a) 30 perubahan status terprogram selama uji SP3. (b) Lima peserta, masing-masing mengerjakan T1–T3 '
                               'sekali dengan urutan acak, tanpa latihan selain kartu satu halaman; catat waktu dan jumlah aksi.'),
        ('Kriteria Lulus', '(a) 30 dari 30 jeda ≤ 1 s. (b) Setiap tugas diselesaikan ≥ 4 dari 5 peserta dalam ≤ 30 s dan ≤ 3 aksi.')]),
    ('SP5 Mode cadangan dan peralihan manual', [
        ('Rincian', 'Mode cadangan aktif ≤ 300 ms setelah data tidak valid; |Δu| ≤ 0,1% rentang saat peralihan.'),
        ('Metode Pengukuran', 'Penganalisis logika pada jalur data masuk dan pin indikator mode cadangan. Waktu tidak valid adalah '
                              'bingkai valid terakhir + 200 ms, atau saat bingkai cacat diterima. |Δu| dihitung dari bingkai perintah '
                              'sebelum dan sesudah peralihan.'),
        ('Prosedur Pengujian', 'Empat gangguan data, masing-masing 30 kali: bingkai terlambat > 200 ms, bingkai rusak, kabel data '
                               'dicabut, dan nilai di luar rentang. Ditambah 30 peralihan otomatis → manual dan 30 manual → '
                               'otomatis pada kondisi nominal.'),
        ('Kriteria Lulus', 'Seluruh 180 percobaan lulus. Nol kegagalan dari 30 percobaan per jenis memberi keandalan ≥ 90% pada '
                           'tingkat kepercayaan 95%.')]),
    ('SP6 Perekaman dan keterulangan', [
        ('Rincian', '100% butir rekaman pada setiap uji; ulangan J dalam ±0,5 USD/jam.'),
        ('Metode Pengukuran', 'Skrip audit yang membandingkan isi rekaman dengan daftar butir; J tunak dari log model.'),
        ('Prosedur Pengujian', 'Audit seluruh uji B500. Ulangi tiga kasus T27 (nominal, terdingin, terhangat) dari rekaman '
                               'konfigurasi pada komputer lain.'),
        ('Kriteria Lulus', '100% butir lengkap pada seluruh uji dan |ΔJ| ≤ 0,5 USD/jam pada ketiga kasus.')]),
    ('SP7 Konsistensi model', [
        ('Rincian', 'Residu massa ≤ 0,1%, energi ≤ 1%; fasa 100%; hitung ulang ≤ 1 kW; COP ±0,1%; Jensen–Skogestad ±1%.'),
        ('Metode Pengukuran', 'Skrip audit independen (hitung ulang berurutan dengan perhitungan flash sendiri); residu dinyatakan '
                              'relatif terhadap aliran dan energi masuk.'),
        ('Prosedur Pengujian', 'Jalankan audit pada setiap titik tunak uji SP1 dan SP2, pada siklus Verheyleweghen [@vh2015], dan '
                               'pada MFC Jensen–Skogestad (1 kmol/s, SRK) [@js2006].'),
        ('Kriteria Lulus', 'Seluruh butir terpenuhi pada setiap titik. Titik yang gagal tidak dipakai untuk SP1 dan dilaporkan.')]),
    ('SP8 Ketahanan dan uji batas', [
        ('Rincian', '(a) Nol pelanggaran SP2 pada kasus ketidakpastian; (b) mode terdefinisi, keluaran di dalam batas, tidak ada '
                    'tenggat yang terlewat, 100% gangguan data terdeteksi; (c) 100% masukan tidak sah ditolak.'),
        ('Metode Pengukuran', 'Log model (nilai sebenarnya), log status pengendali, penganalisis logika untuk tenggat selama 8 jam, '
                              'dan penghitung injeksi gangguan pada model virtual.'),
        ('Prosedur Pengujian', '(a) 8 kombinasi UA ±10%, η_{s} 0,75/0,90, dan aktuator 0,5×/2× pada kasus nominal dan dua sudut D. '
                               '(b) T27 dengan umpan 110% serta air laut 3 dan 9 °C; operasi 8 jam (28.800 perintah); 10% bingkai '
                               'hilang dan 1% rusak selama 1 jam; bias ±5% pada setiap sensor secara bergantian. (c) 100 bingkai '
                               'tidak sah per jenis.'),
        ('Kriteria Lulus', '(a) Margin minimum ≥ 0; (b) seluruh butir terpenuhi; (c) 100% ditolak. Dampak proses pada bias ±5% '
                           'dilaporkan.')]),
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
C = N['cost']
p = b.par('Lampirkan hanya dokumen pendukung')
x = b.after(p, '**L1 Matriks penelusuran.** Setiap baris menghubungkan submasalah, objective, kebutuhan, dan fungsi B100 dengan '
            'spesifikasi B200, unsur rancangan B300 yang memenuhinya, dan uji B500. Tidak ada kebutuhan tanpa spesifikasi, dan '
            'tidak ada spesifikasi tanpa kebutuhan.', align='justify')
x = b.caption(x, 'Tabel L1 Penelusuran B100 → B200 → B300 → B500', keep_next=True)
rowsL1 = [('B100', 'B200', 'B300 (rancangan)', 'B500 (uji)'),
          ('P1 → O1 → N1 → F1', 'SP1', 'Optimasi offline: daerah batas aktif, H, c_{s}, back-off, analisis komposisi J^{*}(x); c = Hy dan PI pada pengendali; lapisan komposisi: FF-1/2/3 pada pengisian minimum, komposisi dipertahankan', 'T-SP1 pada D, E1, dan E2; T-SP1 komposisi (7 hari)'),
          ('P2 → O2 → N2 → F2', 'SP2, SP8a', 'Pemilih min/maks per batas, pembatas mutlak dan laju, back-off', 'T-SP2, T-SP8a'),
          ('P3 → O3 → N3 → F3', 'SP3, SP8b', 'Siklus kendali 1 s, anggaran waktu bingkai', 'T-SP3, uji 8 jam'),
          ('P4 → O4 → N4 → F4', 'SP4, SP5', 'Papan antarmuka, mesin keadaan mode, pengawas umur data, pelacakan integrator', 'T-SP4, T-SP5'),
          ('P5 → O5 → N5 → F5', 'SP6, SP7', 'Perekam berstempel waktu, identitas konfigurasi, audit model', 'T-SP6, T-SP7'),
          ('Tabel 8 B100, Monev', 'SP8', 'Injeksi ketidakpastian dan gangguan data pada model virtual; batas kapasitas umpan', 'T-SP8 (matriks L2)')]
x = b.table(x, rowsL1, [3.3, 2.0, 7.0, 3.4], size=9)

x = b.after(x, f'**L2 Kondisi uji.** Biaya operasi dihitung dengan J = (9 USD/MMBtu + 0,05306 t/MMBtu × 95,36 USD/t) × Q_{{bb}}, '
            f'dengan Q_{{bb}} = W/(η_{{m}} η_{{GT}}) × 3,6/1,05506 × 1,109 MMBtu HHV/jam. Di sini W adalah daya poros kompresor '
            f'(MW), η_{{m}} = 0,97 efisiensi motor [ASUMSI], η_{{GT}} = 0,42 efisiensi turbin gas [@tep10], faktor emisi dari '
            f'[@epa], harga CO₂ 86,69 EUR/t × 1,10 USD/EUR [ASUMSI skenario], dan pasokan listrik dari jaringan darat dianggap nol. '
            f'Dengan rumus ini, setiap megawatt daya poros menambah biaya 130,59 USD/jam. Pada kondisi nominal, J terdiri atas bahan bakar '
            f'{f(C["fuel_USD_h"], 2)} USD/jam dan CO₂ {f(C["carbon_USD_h"], 2)} USD/jam ({f(C["tCO2_h"], 1)} t CO₂/jam).',
            align='justify')
x = b.caption(x, 'Tabel L2 Himpunan gangguan, galat ukur, dan kategori uji', keep_next=True)
rowsL2 = [('Butir', 'Isi', 'Dasar'),
          ('D (33 kasus)', 'Umpan ±3% (±309,8 mol/s), air laut ±3 K di sekitar 6 °C, suhu umpan ±2 K, N₂ ±0,002; 8 kasus tunggal, 16 sudut, 8 langkah kecil (2% rentang), dan nominal', 'Rentang operasi [@thinkstep]; [@vj2019]'),
          ('E1', 'Aliran 1%, suhu 1 K, tekanan isap 0,2 bar, tekanan buang 1 bar, daya motor 1%', 'Pembanding SOC LNG [@vj2019]'),
          ('E2', 'Superheat 0,5 K (dua elemen 0,35 K), T_{LNG} 0,4 K, suhu lain 0,25–0,35 K, tekanan isap 0,004 bar, tekanan buang 0,024 bar, aliran 0,8%, daya 0,5%', '[@ros214,ros3051]; T_{LNG} dari anggaran galat B300'),
          ('T27', 'Air laut 3/6/9 °C × permintaan umpan 90/100/110% × daya penggerak 90/95/100% dari 65/32/65 MW', 'Tabel A4 B100; [@thinkstep], [@siemens2020]'),
          ('Kategori uji', 'Tipikal: D; batas: perbatasan daerah aktif dan T27; ekstrem: SP8b; tidak sah: SP8c', 'Ford dan Coulston, Bab 7 [@dece]')]
x = b.table(x, rowsL2, [2.6, 9.4, 3.7], size=9)

x = b.after(x, '**L3 Dasar angka waktu.** Konstanta waktu τ dan waktu tunda θ setiap besaran yang diatur dihitung dari neraca '
            'energi dan massa model. Untuk suhu, τ adalah kapasitas kalor logam dan fluida dibagi laju kapasitas kalor aliran; untuk '
            'tekanan, τ adalah volume dibagi laju aliran volumetrik [ASUMSI massa logam dan volume, karena data pabrik tidak '
            'tersedia]. Periode kendali 1 s kecil dibandingkan τ superheat dan suhu LNG. Tekanan isap (τ ≈ 1 s) diatur pengendali '
            'dasar, bukan oleh produk. Komposisi refrigeran berubah paling lambat, dengan τ sebesar inventori siklus dibagi laju '
            'pengisian nominal.', align='justify')
x = b.caption(x, 'Tabel L3 Konstanta waktu dan waktu tunda (model)', keep_next=True)
rowsL3 = [('Besaran', 'τ (s)', 'θ (s)', 'Diatur oleh'),
          ('Superheat PR MP / PR LP', f'{TAU["sh1"]} / {TAU["sh2"]}', f'{TH["sh1"]} / {TH["sh2"]}', 'setpoint dari produk'),
          ('Superheat LR / SR', f'{TAU["sh3"]} / {TAU["sh4"]}', f'{TH["sh3"]} / {TH["sh4"]}', 'setpoint dari produk'),
          ('Suhu LNG keluar SCHX', TAU['tc1'], TH['tc1'], 'setpoint dari produk'),
          ('Tekanan isap PR / LR / SR', f'{f(Dz["pc1"]["tau"], 2)} / {f(Dz["pc2"]["tau"], 2)} / {f(Dz["pc3"]["tau"], 2)}',
           f'{TH["pc1"]} / {TH["pc2"]} / {TH["pc3"]}', 'pengendali dasar'),
          ('Komposisi refrigeran', f'{f(N["ff_tau_days"] * 0.864, 1)} × 10^{{5}} (≈ {f(N["ff_tau_days"], 1)} hari)', '–', 'lapisan komposisi')]
x = b.table(x, rowsL3, [5.6, 3.3, 3.3, 3.5], size=9, align_center_cols=(1, 2))

A = N['audit']
x = b.after(x, '**L4 Bukti realisme dari model saat ini.** Model kilang terpadu (persamaan keadaan Peng–Robinson, CasADi + IPOPT) '
            'beserta seluruh hasilnya dapat dibangun ulang dari repositori proyek (model/v10: STATUS.md dan run_all.py; komposisi: '
            'composition_run.py). Persentase dihitung terhadap J_{opt} nominal.', align='justify')
x = b.caption(x, 'Tabel L4 Angka acuan untuk realisme target', keep_next=True)
miss = NT - NV
rowsL4 = [('Spesifikasi', 'Hasil model saat ini'),
          ('SP1', f'L_{{SOC}} maksimum {f(E1["noise"]["max"], 2)} USD/jam ({pc(E1["noise"]["max"], 3)}%) pada E1 dan '
                  f'{f(E2["noise"]["max"], 2)} USD/jam pada E2, {NV} kasus D. L_{{BO}} maksimum pada E2: {f(E2["back-off"]["max"])} '
                  f'USD/jam ({pc(E2["back-off"]["max"])}%) dengan T_{{LNG}} 0,4 K, {f(T6["back-off"]["max"])} USD/jam '
                  f'({pc(T6["back-off"]["max"])}%) pada 0,6 K, dan {f(T8["back-off"]["max"])} USD/jam ({pc(T8["back-off"]["max"])}%) '
                  f'pada 0,8 K. Pada E1: {f(E1["back-off"]["max"])} USD/jam ({pc(E1["back-off"]["max"])}%), dan '
                  f'{len(N["backoff_E1_infeasible"])} kasus umpan +3% tidak layak. E2 dengan tanda acak: rata-rata '
                  f'{f(E2["both"]["mean"])} USD/jam ({pc(E2["both"]["mean"])}%), maksimum {f(E2["both"]["max"])} USD/jam '
                  f'({pc(E2["both"]["max"])}%)'),
          ('SP1 komposisi', f'Optimum komposisi gabungan {f(N["J0"] + N["comp_all"], 2)} USD/jam, {m(N["comp_all"], 2)} USD/jam '
                            f'({m(100 * N["comp_all"] / N["J0"], 2)}%): PR {m(CL["pr"])}, LR {m(CL["lr"])}, SR {m(CL["sr"])} '
                            f'(jumlah {m(sum(CL.values()))}; ketiga siklus hampir terpisah). Pengisian FF-3/FF-1/FF-2: '
                            f'+{f(MK["FF-3"], 2)}/+{f(MK["FF-1"], 2)}/+{f(MK["FF-2"], 2)} USD/jam per 0,1% inventori; positif di '
                            f'semua {N["comp_makeup_pos"][0]} titik gangguan yang konvergen ({N["comp_makeup_pos"][1]} tidak '
                            f'konvergen). Menahan x^{{*}}(0): kerugian {f(H0[0])}–{f(H0[1])} USD/jam terhadap x^{{*}}(d); menahan '
                            f'komposisi desain: {f(HB[0])}–{f(HB[1])} USD/jam. B100 Tabel A5 memperkirakan 2,22% pada model '
                            f'akademik [@komposisi]'),
          ('SP2', f'D × E2 dengan galat acak: {NV} dari {NV} kasus tanpa pelanggaran; satu kasus menunjukkan pergeseran fasa kecil '
                  f'(0,006 fraksi uap) di pra-pendingin refrigeran. Pada E1, tekanan isap SR, selisih suhu minimum SCHX, dan daya '
                  f'motor PR memerlukan margin {f(N["margins_E1"][0]["sr.Pl"], 2)} bar, {f(N["margins_E1"][0]["SCHX.dTN"], 2)} K, '
                  f'dan {f(N["margins_E1"][0]["pr.motor"], 1)} MW; ketiganya dijaga pemilih pada B300. Sepuluh kasus D (semua kasus '
                  f'air laut 3 °C dan kasus umpan −3% tunggal) belum memiliki optimum acuan yang sah karena pola fasa di penukar '
                  f'kalor berubah dan belum dimuat model'),
          ('SP7', f'Residu energi relatif {f(A["thermal"] * 1e6, 1)} × 10^{{−6}}; nol ketidaksesuaian fasa; hitung ulang daya '
                  f'berselisih {f(A["Wdiff_kW"], 2)} kW; 30 titik awal kembali ke J_{{opt}} yang sama; COP 1,34187 terhadap 1,342 '
                  f'(−0,01%); Jensen–Skogestad 10,796 MW terhadap 10,896 MW (−0,92%)'),
          ('SP8', f'Kapasitas umpan pada air laut 9 °C sekitar {f(100 * BD[9.0]["no solution"], 1)}%; pada 6 °C solusi masih ada '
                  f'pada 108%, ujung rentang yang disapu. Batas motor PR mulai aktif pada {f(100 * BD[6.0]["pr.motor"], 1)}% (6 °C), '
                  f'{f(100 * BD[7.5]["pr.motor"], 1)}% (7,5 °C), dan {f(100 * BD[9.0]["pr.motor"], 1)}% (9 °C); batas motor LR '
                  f'sudah aktif di atas sekitar {f(100 * BD[3.0]["lr.motor"], 1)}%'),
          ('Skala', f'Daya poros {W0} MW pada efisiensi isentropik kompresor η_{{s}} 0,82 [ASUMSI]; 152,9 MW pada 0,75 dan 126,8 MW pada 0,90, sebanding dengan '
                    f'127 MW untuk Hammerfest [@ogj2007]. Suhu gas {" → ".join(m(t) for t in N["Tng"])} °C. Beban poros motor '
                    f'{f(MS[0], 1)}/{f(MS[1], 1)}/{f(MS[2], 1)} MW terhadap rating 65/32/65 MW')]
x = b.table(x, rowsL4, [2.4, 13.3], size=9)

x = b.after(x, '**L5 Alat ukur.** Penganalisis logika USB 8 kanal ≥ 24 MHz (SP3, SP4a, SP5, SP8); log model virtual 10 Hz dengan '
            'nilai sebenarnya dan terukur (SP1, SP2, SP7, SP8); log tombol perangkat kendali 1 ms, skrip uji, dan video 30 fps '
            '(SP4b); skrip audit rekaman (SP6). Resolusi setiap alat ukur paling besar 10% dari batas yang diukur.', align='justify')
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
