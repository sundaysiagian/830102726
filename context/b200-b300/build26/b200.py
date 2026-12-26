"""B200-TA2627.01.038-003 (Spesifikasi alat uji HIL) on the ITB B200-2026 template.
usage: python3 b200.py out.docx [pages] [toc.json]"""
import json
import sys

from common import (D, SPEC, MUST, WIDTH, Builder, ROOT, R, f, cover, history, abbreviations, abbr_used, ABBR, heading,
                    clear_section, paras, table, fix_headers, REFS, add_runs)

OUT = sys.argv[1]
PAGES = sys.argv[2] if len(sys.argv) > 2 else 'XX'
TOC = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None

b = Builder(str(ROOT / 'course' / 'templates' / 'B200-2026.docx'))
d = b.doc
cover(b, 'SPESIFIKASI', 'B200-TA2627.01.038', '003', 'B200-TA2627.01.038-003', PAGES)
history(b, [
    ('001, 30 Oktober 2026, Tim TA', 'Penyusunan awal: tujuh spesifikasi SP1–SP7 dari B100 rev. 2 beserta verifikasinya.'),
    ('002, 16 Desember 2026, Tim TA', 'Angka spesifikasi diturunkan dari model kilang v10 (Peng–Robinson); SP8 ketahanan dan uji batas.'),
    ('003, 20 Desember 2026, Tim TA', 'Produk ditetapkan sebagai alat uji hardware-in-the-loop untuk sistem kendali. Spesifikasi '
     'S01–S45 dengan kolom TA dan Ideal, 19 di antaranya wajib lulus; verifikasi per kelompok spesifikasi. Bahasa disesuaikan dengan '
     'B100 dan setiap istilah dijelaskan saat pertama dipakai; urutan pembimbing pada lembar persetujuan mengikuti ketentuan prodi.'),
])

# ------------------------------------------------------------------ 1 Pengantar
h = heading(b, 'Ringkasan Isi Dokumen', 2)
clear_section(b, h)
paras(b, h, [
    'Gas alam perlu didinginkan hingga sekitar −162 °C agar berubah menjadi cair dan dapat dikirim dengan kapal tanker. Di kilang '
    'Hammerfest LNG (liquefied natural gas), Norwegia, pendinginan ini dijalankan oleh Mixed Fluid Cascade (MFC), yaitu tiga siklus pendingin bertingkat yang '
    'masing-masing digerakkan kompresor besar. Cara mengatur kompresor tersebut menentukan biaya bahan bakar dan emisi kilang. Salah '
    'satu cara mengaturnya adalah Self-Optimizing Control (SOC), yaitu memilih besaran yang dijaga tetap oleh pengendali sehingga '
    'operasi tetap dekat optimum ketika kondisi berubah [11], [28].',
    'Masalahnya, struktur kendali SOC selama ini hanya dirancang dan dinilai di simulasi ideal. Perangkat kendali yang sebenarnya '
    'membawa noise, resolusi terbatas, waktu tunda, dan sensor yang dapat gagal, tetapi efek tersebut hanya diasumsikan. Pada model '
    'kilang tim (model v10), kerugian terburuk naik dari 0,65 USD/jam bila hanya noise pengukuran yang dihitung, menjadi 281,4 USD/jam '
    'bila jarak aman dari batas (back-off) dan error ukur suhu LNG sebesar 0,4 K ikut dihitung [9].',
    'Produk tugas akhir ini adalah alat uji hardware-in-the-loop (HIL), yaitu alat yang menjalankan sistem kendali di perangkat keras '
    'sungguhan, sementara kilangnya diwakili model. Model dinamik kilang berjalan di satu embedded board (komputer kecil di dalam alat), '
    'sistem kendali SOC berjalan di board kedua, dan keduanya tersambung lewat kabel sinyal analog serta panel untuk memberi gangguan '
    'sinyal. Dokumen ini menetapkan 45 spesifikasi alat (S01–S45). Setiap spesifikasi memuat satu besaran dengan dua angka: kolom TA '
    '(target Tugas Akhir) yang diuji pada B500, dan kolom Ideal, yaitu sasaran bila waktu dan dana tidak dibatasi. Sebanyak 19 '
    'spesifikasi wajib lulus. Cara memeriksa setiap spesifikasi diringkas di Subbab 2.3 dan dirinci di Lampiran A.',
])

h = heading(b, 'Tujuan Penulisan dan Aplikasi/Kegunaan Dokumen', 2)
clear_section(b, h)
paras(b, h, [
    'Dokumen B200 ini menurunkan spesifikasi alat uji dari kebutuhan (N1–N5), karakteristik produk (F1–F5), dan batasan yang ditetapkan '
    'pada B100 revisi 2 [1]. Isinya menjadi acuan bagi B300 (desain), B400 (implementasi), dan B500 (pengujian) [4]. Spesifikasi '
    'menyatakan apa yang harus dicapai alat tanpa menyebut komponen; pilihan komponen dibahas di B300. Setiap angka disertai sumbernya, '
    'sedangkan angka yang belum memiliki sumber luar ditandai [ASUMSI].',
    'Kerugian ekonomi suatu struktur kendali, yang pada B100 ditulis sebagai SP1, tidak dijadikan spesifikasi. Kerugian tersebut adalah '
    'hasil ukur alat, bukan sifat alat. Perkiraan besarnya ada di Lampiran C.',
])

ref_anchor = heading(b, 'Referensi', 2)
clear_section(b, ref_anchor)
ref_anchor = b.after(ref_anchor, 'REFS')


# ------------------------------------------------------------------ 2 Spesifikasi
h = heading(b, 'Spesifikasi', 1)
clear_section(b, h)
x = paras(b, h, [
    '**Kebutuhan dan tujuan.** Sebelum suatu struktur kendali diajukan ke Distributed Control System (DCS), yaitu sistem kendali '
    'terdistribusi yang menjalankan kilang, struktur itu perlu dicoba di perangkat kendali fisik dengan sinyal analog sungguhan dan '
    'gangguan sinyal yang besarnya bisa diatur [1], [3]. Karena itu, proyek ini merancang dan membangun alat uji HIL beserta prosedur '
    'ujinya. Alat ini mengukur kinerja sistem kendali saat diberi gangguan sinyal dan gangguan proses: steady-state error (selisih '
    'akhir antara nilai dan setpoint), overshoot (lonjakan melewati setpoint), settling time (waktu sampai nilai tenang), dan '
    'pelanggaran batas proses [6], [7].',
    '**Istilah.** Controlled variable (CV) adalah besaran yang dijaga pengendali, sedangkan manipulated variable (MV) '
    'adalah besaran yang diubahnya. Pengendali proporsional-integral (PI) membaca data dan mengirim perintah setiap periode scan, '
    'sementara model kilang dihitung ulang setiap periode Δt. Data digital dikirim dalam paket yang disebut frame, sedangkan sinyal analog dibuat oleh digital-to-analog converter (DAC) dan '
    'dibaca oleh analog-to-digital converter (ADC). Alat bekerja dalam lima mode: INIT (persiapan setelah dinyalakan), MANUAL '
    '(perintah diatur pengguna), AUTO (pengendali bekerja otomatis), BACKUP (perintah valid terakhir ditahan saat data hilang), dan '
    'FAULT (alat berhenti dengan aman). Rentang adalah '
    'selisih nilai terbesar dan terkecil yang dibawa satu saluran sinyal, dan nilai sebenarnya adalah nilai di dalam model kilang '
    'sebelum melewati saluran sinyal.',
    '**Kondisi uji.** Bila tidak disebut lain, setiap uji dilakukan pada '
    f'{D.KONDISI}. Dengan dua anggota selama 16 minggu Tugas Akhir II '
    '(EL4091) dan anggaran tunai Rp1.247.500 dari batas Rp1,5 juta, lingkup ini dapat dikerjakan; rinciannya ada di B300.',
])

h = heading(b, 'Spesifikasi Produk', 2)
clear_section(b, h)
x = paras(b, h, [
    'Setiap spesifikasi harus dapat ditelusuri ke kebutuhan B100, tidak ambigu, terukur, abstrak (tidak bergantung pada komponen), dan '
    'realistis [4], [7]. Karena itu, setiap baris hanya memuat satu besaran dan satu angka pada tiap kolom. Tabel 1 menghubungkan '
    'karakteristik produk B100 dengan spesifikasi. Bobotnya berasal dari Analytic Hierarchy Process (AHP), yaitu metode pembobotan '
    'dengan perbandingan berpasangan, dan jenis kebutuhannya dari analisis Kano, yaitu pengelompokan kebutuhan menurut dampaknya bagi '
    'pengguna [1].',
])
rows1 = [('No', 'Karakteristik produk (B100)', 'Kebutuhan (Kano, bobot AHP)', 'Spesifikasi')]
needF = {r[2].split(' ')[0]: r[3] for r in D.B100}
for n, name, kano, crit, w in D.NEEDS:
    ids = [s[0] for s in D.SPECS if s[9] == n]
    rows1.append((needF[n].split(' ')[0], needF[n][3:], f'{n} {name} ({kano}, {f(w, 3)})', ', '.join(ids)))
rows1.append(('–', 'Batasan B100: anggaran tunai, tegangan rendah, tanpa data kilang', 'semua kebutuhan',
              ', '.join(s[0] for s in D.SPECS if s[9] == 'Batasan')))
x = table(b, x, 'Tabel 1 Karakteristik Produk', rows1, [1.0, 4.6, 4.4, 5.4], size=8.5, align_center_cols=(0,))
x = paras(b, x, ['Spesifikasi dikelompokkan menurut sifat alat: A waktu alat uji dan sistem kendali, B saluran sinyal, C kinerja sistem '
                 'kendali, D injeksi gangguan sinyal, E pengoperasian dan rekaman, F fisik, daya, dan lingkungan, G model kilang, H kinerja '
                 'di model kilang, I gangguan proses. Subbab 2.1.1–2.1.3 menjelaskan 19 spesifikasi wajib lulus; Subbab 2.1.4 menjelaskan '
                 '26 spesifikasi kinerja. Alasan dan sumber setiap baris ada di Lampiran B.'])


def spec_par(ids):
    out = []
    for i in ids:
        s = SPEC[i]
        out.append(f'**{i}** {s[2]}: TA {s[3]}, Ideal {s[4]}. {s[10].rstrip(".")}. Sumber: {s[8]}.')
    return out


descr = {
    0: 'Analisis Kano pada B100 menandai N2 dan N3 sebagai syarat gugur: bila tidak dipenuhi, produk dianggap gagal [1]. Bila salah '
       'satu spesifikasi berikut gagal, perintah kendali tidak tepat waktu atau batas proses dilanggar.',
    1: 'Kelompok ini menentukan apakah angka yang dikeluarkan alat dapat dipercaya, yaitu sinyal tidak salah, gangguan sesuai setelan, '
       'dan uji dapat diulang.',
    2: 'Kelompok ini menjaga batasan yang disepakati di B100, yaitu tegangan rendah dan alat yang muat di satu meja lab, serta perilaku '
       'aman saat data hilang. Pada kondisi itu alat masuk mode BACKUP.',
}
h3s = [p for p in d.paragraphs if p.style.name == 'Heading 3' and p.text.startswith('Spesifikasi #')]
spec_heads = h3s[:4]
titles = [g[0] for g in D.MUST_GROUPS] + ['Spesifikasi kinerja']
# heading 3 placeholders were removed by clear_section of 2.1? they are headings, so clear_section stops at them.
anchor = x
for k in range(4):
    hh = spec_heads[k]
    for r in list(hh.runs):
        r._r.getparent().remove(r._r)
    add_runs(hh, titles[k])
    clear_section(b, hh)
    if k < 3:
        y = paras(b, hh, [descr[k]])
        ids = D.MUST_GROUPS[k][2]
        paras(b, y, ['Spesifikasi: ' + '; '.join(f'{i} {D.MUST_SHORT[i].lower() if False else D.MUST_SHORT[i]} ({SPEC[i][3]})' for i in ids) + '. Alasan setiap baris ada di Lampiran B.'])
    else:
        rest = [s[0] for s in D.SPECS if s[0] not in MUST]
        paras(b, hh, [
            f'Sebanyak {len(rest)} spesifikasi lainnya ({", ".join(rest)}) adalah spesifikasi kinerja. Semuanya tetap diuji dan '
            'dilaporkan, tetapi hasil yang gagal menjadi temuan tentang struktur kendali atau model, bukan alasan alat dinyatakan gagal. '
            'Contohnya, S14–S18 (overshoot, settling time, perpindahan daerah operasi) mengukur sistem kendali yang diuji, bukan alatnya. '
            'Daerah operasi adalah rentang kondisi yang optimumnya berada pada kumpulan batas proses yang sama [13]. S37–S38 (akurasi '
            'model) juga tidak menentukan, karena efek perangkat diukur sebagai selisih dua uji pada model yang sama.',
            'Rentang gangguan proses pada S43–S45 dibatasi oleh kondisi yang memiliki titik optimum acuan yang valid di model v10, yaitu '
            'suhu air laut 6–9 °C dan laju gas 100–103% nominal [9]. Air laut 3 °C dan laju gas −3% belum memiliki acuan yang valid, '
            'sehingga hanya masuk kolom Ideal. Permintaan gas 110% pada S42 adalah uji beban lebih (overload) yang ditetapkan di B100 '
            '(Tabel A4) untuk melihat perilaku pengendali di atas kapasitas kilang [1].',
        ])

# ------------------------------------------------------------------ 2.2 Tabel spesifikasi
h = heading(b, 'Tabel Spesifikasi Produk', 2)
clear_section(b, h)
x = paras(b, h, ['Tabel 2 memuat seluruh spesifikasi. Baris bertanda ✓ wajib lulus. Kolom N menunjuk kebutuhan B100 pada Tabel 1, dan Bts berarti batasan B100.'])
rows2 = [('ID', 'N', 'Besaran', 'TA', 'Ideal', 'Wajib')]
for g, gname in D.GROUPS.items():
    rows2.append(('', '', f'**{g}. {gname}**', '', '', ''))
    for s in D.SPECS:
        if s[1] == g:
            rows2.append((s[0], s[9].replace('Batasan', 'Bts'), s[2], s[3], s[4], '✓' if s[0] in MUST else ''))
table(b, x, 'Tabel 2 Spesifikasi Produk', rows2, [1.1, 0.9, 7.0, 2.6, 2.6, 1.2], size=8, align_center_cols=(0, 1, 5))

# ------------------------------------------------------------------ 2.3 Verifikasi
h = heading(b, 'Verifikasi', 2)
clear_section(b, h)
x = paras(b, h, [
    'Verifikasi menjawab pertanyaan apakah alat uji memenuhi spesifikasinya, sedangkan validasi menjawab apakah alat memenuhi kebutuhan '
    'pengguna. Keduanya dipisah [4], [7]. Verifikasi mengikuti model V: setiap modul diuji sendiri lebih dulu (uji unit), lalu sambungan '
    'antarmodul (uji integrasi), kemudian alat secara utuh terhadap S01–S45 (uji sistem T-S01…T-S45), dan terakhir uji ketahanan 8 jam. '
    'Kriteria lulus ditetapkan sebelum uji dijalankan. Rincian setiap spesifikasi ada di Lampiran A, dan validasi bersama pengguna di '
    'Lampiran D.',
    '**Instrumen.** Besaran waktu diukur dengan logic analyzer, yaitu alat perekam sinyal digital, 24 MHz 8 kanal dengan resolusi '
    '≈ 0,04 µs [24]. Saluran analog diukur dengan multimeter 4½ digit (±0,05% + 2 digit) [ASUMSI]. Log model dan log pengendali 10 Hz '
    'diperiksa dengan skrip hitung ulang yang terpisah dari perangkat lunak alat. Ketidakpastian multimeter ikut dihitung dalam '
    'anggaran error saluran pada B300. Instrumen lain diringkas pada Tabel 3.',
])
for hh in h3s[4:]:
    clear_section(b, hh)
    b.drop(hh)
rowsV = [('Kelompok', 'Instrumen (ketidakpastian)', 'Jumlah percobaan', 'Lulus jika (TA)'),
         ('A waktu, G model kilang', 'logic analyzer 24 MHz (≈ 0,04 µs); log 10 Hz + skrip', '1 jam; 10 titik; 8 loop', 'persentil 99 atau semua titik ≤ batas'),
         ('B saluran, D injeksi', 'multimeter 4½ digit (±0,05% + 2 digit)', '11 titik × 6 saluran; 5 bias', 'semua titik ≤ batas'),
         ('C kinerja kendali, H dan I di model', 'log CV/MV + skrip analisis', '5 loop × 3; 3 skenario × 30 menit', 'semua loop ≤ batas; S41 = 0'),
         ('E operasi, F fisik', 'stopwatch, meter daya DC, timbangan, termokopel', '3–30 kali', 'semua percobaan ≤ batas')]
x = table(b, x, 'Tabel 3 Ringkasan verifikasi per kelompok', rowsV, [3.6, 5.0, 3.4, 3.4], size=8.5)


def app_verif(x):
    tabno = 1
    anchor = x

    groups = list(D.GROUPS.items())
    for gi, (g, gname) in enumerate(groups):
        title = f'{g}. {gname}'
        hh = b.after(anchor, f'**{title}**', keep_next=True)
        rows = [('ID', 'Rincian (TA)', 'Prosedur pengujian', 'Metode / alat', 'Kriteria lulus', 'Perc.')]
        for s in D.SPECS:
            if s[1] == g:
                rows.append((s[0], f'{s[2]}: {s[3]}', s[5], s[6], s[7], str(D.RUNS.get(s[0], 1))))
        anchor = table(b, hh, f'Tabel A{tabno} Verifikasi kelompok {title}', rows, [1.0, 3.6, 4.6, 2.4, 2.4, 1.4], size=7.5,
                       align_center_cols=(0,))
        tabno += 1


    return anchor


# drop leftover template tables/captions in 2.3 (old Tabel 4/5) if any remain
for t in list(d.tables):
    if t.rows and t.rows[0].cells[0].text.strip() == 'Hal':
        b.drop(t)

# ------------------------------------------------------------------ 3 Lampiran
h = heading(b, 'Lampiran', 1)
clear_section(b, h)
x = paras(b, h, ['Lampiran memakai beberapa istilah teknis berikut. Proof of concept (PoC) adalah uji awal sebelum prototipe lengkap. '
                 'Cyclic redundancy check (CRC) adalah kode untuk mendeteksi data yang rusak. SIMC (Skogestad internal model control) '
                 'adalah aturan penyetelan pengendali PI dari model orde satu dengan tunda. Work breakdown structure (WBS) adalah rincian '
                 'pekerjaan proyek pada B300.'])
x = b.after(x, '**Lampiran A. Prosedur verifikasi setiap spesifikasi**', keep_next=True)
x = app_verif(x)
x = b.after(x, '**Lampiran B. Alasan dan sumber setiap spesifikasi**', keep_next=True)
rowsA = [('ID', 'Alasan', 'Sumber atau [ASUMSI]')]
for s in D.SPECS:
    rowsA.append((s[0], s[10], s[8]))
x = table(b, x, 'Tabel B1 Alasan dan sumber spesifikasi', rowsA, [1.0, 9.6, 4.8], size=7.5, align_center_cols=(0,))

x = b.after(x, '**Lampiran C. Perkiraan dampak (bukan spesifikasi)**', keep_next=True)
x = paras(b, x, ['Angka berikut berasal dari model v10, bukan dari kilang, dan tidak diuji sebagai spesifikasi. Biaya operasi J adalah '
                 'biaya bahan bakar turbin gas untuk kompresor ditambah biaya emisi CO₂-nya, dan J* adalah biaya terendah yang dapat dicapai model pada kondisi yang sama [9], [21].'])
rowsB = [('Besaran', 'Nilai dari model', 'Sumber'),
         ('Biaya terendah nominal J*', '18.219,95 USD/jam (bahan bakar 11.663,05 + CO₂ 6.556,90)', '[9]'),
         ('Rugi SOC karena noise ukur, error instrumen', 'rerata 0,20, maksimum 0,65 USD/jam', '[9]'),
         ('Rugi karena back-off saja, T_LNG 0,4 K', 'maksimum 147,9 USD/jam (0,81% J*)', '[9]'),
         ('Rugi back-off + error ukur acak, T_LNG 0,4 K', 'maksimum 281,4 USD/jam (1,54% J*)', '[9]'),
         ('Rugi yang sama pada T_LNG 0,6 K', 'maksimum 417,2 USD/jam (2,29% J*)', '[9]'),
         ('Penghematan dari pengaturan komposisi refrigeran', '163,25 USD/jam (0,90% J*)', '[9]')]
x = table(b, x, 'Tabel C1 Angka model sebagai masukan alat uji', rowsB, [6.2, 7.6, 1.6], size=8.5)
x = paras(b, x, ['Cara membacanya: bila alat uji menunjukkan bahwa rantai sinyal fisik menghasilkan error setara 0,6 K, bukan 0,4 K, kerugian '
                 'terburuk naik sekitar 136 USD/jam. Pada 8.000 jam operasi per tahun [ASUMSI], nilai maksimumnya sekitar 1,09 juta USD per '
                 'tahun, tanpa diskonto. Angka ini gambaran skala, bukan janji penghematan; hasil sebenarnya bergantung pada kilang dan prosedur operasi standarnya.'])

x = b.after(x, '**Lampiran D. Rencana validasi dengan pengguna**', keep_next=True)
rowsC = [('Tingkat [4]', 'Kegiatan', 'Waktu'),
         ('Masalah', 'Pembimbing industri, sebagai pengguna peneliti kendali, menilai apakah alat uji ini berguna untuk menguji struktur '
                     'kendali sebelum diterapkan ke DCS. Jawabannya dicatat apa adanya.', 'pertanyaan dikirim 18 Des. 2026; menunggu jawaban'),
         ('Stakeholder / ahli', 'Pembimbing industri meninjau kolom TA dan Ideal', 'setelah jawaban validasi masalah'),
         ('Prototipe', 'Pengguna memuat satu struktur SOC, menjalankan 3 skenario, dan menilai apakah laporan kerugian menjawab '
                       'pertanyaannya', 'B500 (WBS 4.3)'),
         ('Lapangan', 'Tidak dilakukan: alat uji tidak tersambung ke kilang. Targetnya Technology Readiness Level (TRL) 4, yaitu teknologi sudah diuji di lab', 'di luar batas TA')]
x = table(b, x, 'Tabel D1 Tingkat validasi', rowsC, [2.6, 9.0, 3.8], size=8.5)

x = b.after(x, '**Lampiran E. Ketertelusuran B100 → B200 → B300 → B500**', keep_next=True)
rowsD = [('Masalah → tujuan → kebutuhan → fungsi (B100)', 'Spesifikasi (B200)', 'Elemen desain (B300)')]
for p_, o_, n_, f_ in D.B100:
    nid = n_.split(' ')[0]
    ids = [s[0] for s in D.SPECS if s[9] == nid]
    elems = sorted({D.ELEM_OVR.get(i, D.ELEM[SPEC[i][1]]) for i in ids})
    rowsD.append((f'{p_} → {o_} → {n_} → {f_}', ', '.join(ids), '; '.join(elems)))
ids = [s[0] for s in D.SPECS if s[9] == 'Batasan']
rowsD.append(('Batasan B100', ', '.join(ids), 'M6 daya; M1 enclosure'))
x = table(b, x, 'Tabel E1 Matriks ketertelusuran', rowsD, [5.2, 4.2, 6.0], size=8)
paras(b, x, ['Setiap spesifikasi S01–S45 diverifikasi oleh uji T-S01…T-S45 di B500. Tidak ada kebutuhan tanpa spesifikasi, dan tidak ada '
             'spesifikasi tanpa asal.'])

# references and finishing
used = {}
abbreviations(b, 3, abbr_used(d, ABBR))
b.cite(REFS, ref_anchor, size=9)
fix_headers(b, 'B200-TA2627.01.038', '003')
if TOC:
    b.set_toc(TOC)
b.update_fields_on_open()
b.save(OUT)
print('saved', OUT)
