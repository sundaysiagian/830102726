"""Builds submissions/b200-b300-slides-18des.pptx. Run: python3 context/b200-b300/deck18/gen.py
Numbers come from hardware/build/data.py (spec register, selection, design) and model/v10/results via the files named on each slide."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'hardware', 'build'))
from lib import *
from data import *

prs = Presentation(os.path.join(ROOT, 'submissions', 'b200-b300-slides-17des.pptx'))
ids = prs.slides._sldIdLst
for sid in list(ids)[1:]:
    prs.part.drop_rel(sid.rId); ids.remove(sid)
LAY = prs.slide_layouts[0]
n = [1]
def F(section, label, title, sources):
    n[0] += 1; return frame(prs, LAY, section, label, title, sources, n[0])
C = PP_ALIGN.CENTER
pw = lambda x: "< 0,01 W" if x < 0.01 else f"{x:.2f}".replace(".", ",") + " W"
dec = lambda x, d=2: f"{x:.{d}f}".replace('.', ',')

# ---------- 1. Title
s = prs.slides[0]
T = {"Text 3": "Sistem kendali untuk operasi optimal pada kilang LNG berjenjang dengan fluida campuran",
     "Text 4": "B200 Spesifikasi dan B300 Desain: test bench sistem kendali self-optimizing control (SOC)",
     "Text 7": "Desember 2026   |   Capstone Engineering Design, EL4090"}
for sh in s.shapes:
    if sh.name in T:
        r = sh.text_frame.paragraphs[0].runs
        r[0].text = T[sh.name]
        for extra in r[1:]: extra.text = ""
        for p in sh.text_frame.paragraphs[1:]:
            for rr in p.runs: rr.text = ""
    if sh.name == "Text 3": sh.width = I(9.5)
    if sh.name == "Text 4": sh.width = I(11.5); sh.top = I(4.22)
text(s, 0.61, 4.6, 11.5, 0.3, "SOC = self-optimizing control: struktur kendali yang menjaga biaya operasi dekat optimum tanpa optimasi daring.",
     size=13, color=WHITE)

# ---------- 2. B100: problem
s = F("B100", "B100, Subbab 2.1 (rangkuman 1/4)", "Masalah", "[1], [3], [9]")
box(s, 0.78, 1.85, 5.75, 2.05, "Masalah di B100", ["Ketika gas umpan, suhu air laut, dan batas daya berubah, operasi pendingin MFC menjauh dari optimum.",
    "Studi SOC yang ada menganggap komposisi refrigeran tetap."], size=13, align=PP_ALIGN.LEFT)
box(s, 6.95, 1.85, 5.78, 2.05, "Masalah yang dijawab produk TA", ["Struktur SOC dirancang dan dinilai di komputer ideal. Galat ukur dan galat perangkat hanya diasumsikan; B200 kami memakai galat suhu LNG 0,4 K.",
    "Belum ada cara mengukur berapa penghematan yang tersisa saat struktur itu berjalan di perangkat kendali nyata."], size=13, align=PP_ALIGN.LEFT, fill=HI, edge=RED)
arrow(s, 6.55, 2.88, 6.93, 2.88)
table(s, 0.78, 4.15, 11.95, [["5W1H", "Jawaban"],
    ["Siapa", "Perancang struktur kendali (peneliti kendali industri, pembimbing industri tim)"],
    ["Apa", "Kerugian ekonomi dari satu struktur kendali ketika dijalankan perangkat kendali nyata, dengan derau, resolusi, tunda, dan sensor gagal"],
    ["Kapan", "Sebelum struktur diajukan ke sistem kendali kilang (DCS) atau ke tim operator"],
    ["Di mana", "Luring, di meja kerja; tidak terhubung ke kilang"],
    ["Mengapa", "Di model v10, galat ukur menaikkan kerugian terburuk dari 0,65 USD/jam (derau saja) menjadi 281,4 USD/jam (1,54 % J*)"],
    ["Bagaimana diukur", "USD/jam terhadap optimum J* = 18.219,95 USD/jam pada gangguan yang sama"]],
    [1.6, 10.35], size=12, rowh=0.36, bold_cols=(0,))

# ---------- 3. B100: needs and stakeholders
s = F("B100", "B100, Subbab 2.1.4 (rangkuman 2/4)", "Kebutuhan dan pemangku kepentingan", "[1], [4] subbab 5.4")
table(s, 0.78, 1.8, 7.6, [["Kebutuhan B100", "Kano", "Artinya pada test bench"],
    ["N1 Kinerja ekonomi", "kinerja", "Kerugian USD/jam terhadap optimum dilaporkan untuk tiap uji"],
    ["N2 Pemenuhan batas proses", "gugur", "Nilai sebenarnya di model kilang tidak melewati batas"],
    ["N3 Perintah tepat waktu", "gugur", "Periode pindai, jitter, dan latensi terukur dan terbatas"],
    ["N4 Kemudahan penggunaan", "dasar", "Status jelas, mode dapat dialihkan, dipasang tanpa laptop"],
    ["N5 Bukti kinerja", "kinerja", "Konfigurasi dan hasil terekam, uji dapat diulang"]],
    [2.6, 0.9, 4.1], size=12, rowh=0.55)
text(s, 8.7, 1.8, 4.0, 0.3, "Pemangku kepentingan", size=15, bold=True, color=NAVY)
bullets(s, 8.7, 2.2, 4.0, 4.4, [
    [("Pengguna peneliti: ", {'bold': True}), "Risvan Dirza, Ph.D. Pedoman 5.4: \u201cpeneliti dapat menjadi user dari testbed atau platform eksperimen\u201d."],
    [("Penilai: ", {'bold': True}), "pembimbing akademik dan tim dosen TA."],
    [("Pengguna tidak langsung: ", {'bold': True}), "insinyur kendali dan pengajar, hanya luring dan berlabel konsep."],
    [("Pembuat: ", {'bold': True}), "tim (kendali dan perangkat; proses)."],
    [("Bukan pengguna: ", {'bold': True}), "operator kilang untuk keputusan operasi."]], size=13)
text(s, 0.78, 5.35, 7.6, 0.9, "Kebutuhan tetap seperti B100. Yang berubah adalah wujud produknya: kebutuhan dipenuhi oleh alat uji, dan kerugian ekonomi menjadi hasil ukur alat itu.", size=13, color=MUTED)

# ---------- 4. B100: constraints
s = F("B100", "B100, Subbab 2.1.3 dan 2.3 (rangkuman 3/4)", "Analisis batasan", "[1], [3], [4], [9], [19], [20]")
table(s, 0.78, 1.8, 11.95, [["Batasan", "Nilai", "Akibat bagi desain"],
    ["Tim dan waktu", "2 orang, 32 minggu efektif", "Modul siap pakai; hanya 2 PCB dirancang tim"],
    ["Kas", "≤ Rp1,5 juta", "Papan milik tim dipakai ulang (Rp0); PLC industri tidak terjangkau"],
    ["Data kilang", "tidak tersedia", "Model kilang dari pustaka dan data publik; alat uji berlabel konsep"],
    ["Aturan TA", "bukan perangkat lunak murni di PC", "Kilang dan pengendali di papan tertanam terpisah, tanpa laptop"],
    ["Keselamatan", "tegangan rendah, bukan sertifikasi", "Hanya 5 V dan 3,3 V di dalam kotak"],
    ["Lingkup kendali", "lapisan setpoint; proteksi kilang terpisah", "Pengendali tidak menggantikan proteksi; diuji luring saja"],
    ["Komputasi model", "satu titik v10 = satu solusi nonlinier, ≈ 10 menit seluruh alur", "Model dinamik mendekati ideal di papan kilang, ≥ 10× waktu nyata; v10 tetap luring sebagai acuan"]],
    [2.2, 3.9, 5.85], size=13, rowh=0.52, bold_cols=(0,))

# ---------- 5. B100: solution alternatives
s = F("B100", "B100, Subbab 2.2 (rangkuman 4/4)", "Alternatif solusi", "[1], [8]")
text(s, 0.78, 1.8, 6.0, 0.3, "Metode kendali (AHP di B100)", size=15, bold=True, color=NAVY)
for i, (nm, v, ch) in enumerate([("S1 Penjadwalan setpoint", 0.243, False), ("S2 Self-optimizing control", 0.403, True), ("S3 Feedback RTO", 0.353, False)]):
    y = 2.35 + i * 0.75
    text(s, 0.78, y, 2.7, 0.45, nm, size=13, bold=ch, anchor=MSO_ANCHOR.MIDDLE)
    b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, I(3.5), I(y + 0.05), I(6.5 * v), I(0.36)); b.fill.solid()
    b.fill.fore_color.rgb = RED if ch else NAVY; b.line.fill.background()
    text(s, 3.55 + 6.5 * v, y, 1.0, 0.45, dec(v, 3), size=13, bold=ch, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.78, 4.6, 6.4, 0.9, "Bobot: K1 0,394, K2 0,234, K3–K5 0,124; rasio konsistensi ≈ 0,002. SOC dipilih dan menjadi muatan yang diuji dengan alat uji ini.", size=12, color=MUTED)
box(s, 7.8, 1.85, 4.93, 2.6, "Wujud produk (diputuskan di B300)", ["B100: model virtual di komputer, pengendali fisik, papan antarmuka.",
    "B300: lima arsitektur dibandingkan dengan bobot dari spesifikasi (salindia 14). Terpilih: dua papan tertanam dengan tautan analog nyata."], size=13, align=PP_ALIGN.LEFT)
text(s, 0.78, 5.75, 11.95, 0.8, "Pedoman 3.3.6 meminta alternatif pada tingkat arsitektur dan algoritma, bukan hanya komponen. Metode kendali sudah dipilih di B100; arsitektur perangkat dipilih di B300.", size=13)

# ---------- 6. Why a test bench
s = F("Produk", "Dasar wujud produk", "Mengapa test bench", "[2], [4], [5], [6]")
cols = [("Catatan 17 Des.", ["Harus ada perangkat keras, bukan perangkat lunak saja", "Kilang dimodelkan; perangkat kerasnya pengendali",
          "Perangkat tertanam yang mengirim data kilang, bukan komputer biasa", "Fokus membangun sistem kendali; judul \u201csistem kendali\u201d",
          "Spesifikasi alat: akurasi, laju cuplik, galat, overshoot, ukuran, massa, daya"]),
        ("Pedoman dan PPA", ["Pedoman 2, 3.3.1: setidaknya bukan software murni di PC, apalagi simulasi", "3.3.1: tidak cocok bila hanya menghasilkan model untuk simulasi",
          "5.4: peneliti dapat menjadi user dari testbed", "PPA01: integrasi sistem, perangkat keras dan lunak, tiga aspek wajib"])]
for k, (h, items) in enumerate(cols):
    x = 0.78 + k * 3.75
    text(s, x, 1.8, 3.55, 0.3, h, size=15, bold=True, color=NAVY)
    bullets(s, x, 2.2, 3.55, 4.4, items, size=12)
x = 8.3
text(s, x, 1.8, 4.43, 0.3, "Preseden PPA02, salindia 25", size=15, bold=True, color=NAVY)
table(s, x, 2.2, 4.43, [["", "Kartu Intel Pro1000 XF", "Alat uji ini"],
    ["Klien", "pengguna militer", "pembimbing industri"], ["Efek belum diketahui", "lingkungan keras pada margin daya optik", "perangkat kendali nyata pada penghematan SOC"],
    ["Produk", "alat eksperimen + prosedur uji", "alat uji + prosedur uji"]], [1.15, 1.6, 1.68], size=11, rowh=0.5, bold_cols=(0,))
text(s, x, 4.95, 4.43, 1.2, "Tujuan preseden: \u201cdesign the experimental equipment and test procedures to determine the effects\u201d.", size=12, color=MUTED)

# ---------- 7. Research vs prototype
s = F("Produk", "Pemisahan riset dan prototipe", "Riset dan produk TA", "[3], [9], [10]")
box(s, 0.78, 1.9, 4.6, 3.9, "Riset (simulasi)", ["Model kilang v10: Peng-Robinson, CasADi + IPOPT", "12 langkah per peralatan",
    "SOC robust: 2 daerah, 17 pengukuran, matriks H", "Kendali rasio FF-1/2/3", "Ditinjau bertahap bersama pembimbing industri"], size=13)
box(s, 8.0, 1.9, 4.73, 3.9, "Produk TA: test bench sistem kendali", ["Papan kilang: model dinamik mendekati ideal dari v10", "Rantai sinyal nyata dan panel gangguan",
    "Papan pengendali menjalankan struktur SOC", "Dirancang, dibangun, dan diuji di B400–B500", "Spesifikasi S01–S42"], size=13, fill=HI, edge=RED, tcolor=RED)
arrow(s, 5.4, 2.9, 7.98, 2.9, ["Berkas konfigurasi ≤ 4 kB", "H, c_s, daerah, batas, PI, rasio"], lw=2.55, lh=0.5)
arrow(s, 5.4, 4.2, 7.98, 4.2, ["Model dinamik: y = step(u, d, gangguan)", "acuan uji: v10 dan dynamics.json"], lw=2.55, lh=0.5)
arrow(s, 7.98, 5.3, 5.4, 5.3, ["Laporan kerugian (USD/jam)", "untuk menilai struktur"], lw=2.55, lh=0.5)
text(s, 0.78, 6.1, 11.95, 0.7, "Yang dinilai sebagai produk TA adalah alat uji. Model dan SOC adalah masukannya, dan tidak diubah untuk B200–B300. J* = 18.219,95 USD/jam menjadi acuan setiap kerugian.", size=13)

# ---------- 8. Need and objective
s = F("Spesifikasi", "B200, Subbab 1", "Kebutuhan dan tujuan", "[3], [6]")
box(s, 0.78, 1.85, 11.95, 1.15, "Pernyataan kebutuhan", ["Cara mengukur, sebelum struktur kendali dipakai di sistem kendali kilang, kerugian ekonomi struktur itu saat dijalankan perangkat kendali fisik dengan gangguan sinyal yang realistis."], size=14, align=PP_ALIGN.LEFT)
box(s, 0.78, 3.2, 11.95, 1.15, "Tujuan proyek", ["Merancang alat uji dan prosedur uji yang mengukur kerugian akibat perangkat kendali dan rantai sinyalnya."], size=14, align=PP_ALIGN.LEFT, fill=HI, edge=RED, tcolor=RED)
table(s, 0.78, 4.6, 11.95, [["Termasuk spesifikasi (sifat alat)", "Bukan spesifikasi (hasil ukur alat)"],
    ["Kesetiaan model, waktu, saluran sinyal, kinerja kendali, injeksi gangguan, rentang gangguan proses, pengoperasian, fisik", "Kerugian ekonomi struktur SOC tertentu (SP1 lama). Dibahas sebagai perkiraan dampak di akhir"],
    ["Kolom TA: angka yang diuji di B500. Kolom Ideal: sasaran tanpa batas sumber daya", "Angka biaya kilang yang bergantung pada perusahaan dan SOP-nya"]],
    [1, 1], size=12, rowh=0.55)

# ---------- 9–12. Spec register
groups = [("A", "B"), ("C", "E"), ("D", "F"), ("G", "H")]
TITLES = ["Model papan dan waktu pengendali", "Saluran sinyal dan injeksi gangguan", "Kinerja kendali dan gangguan proses", "Pengoperasian, pengukuran, dan fisik"]
for k, gs in enumerate(groups):
    rows = [["ID", "Besaran", "TA", "Ideal", "Instrumen uji", "Sumber"]]
    gl = []
    for g in gs:
        gl.append(GROUPS[g])
        for sp in SPECS:
            if sp[1] == g: rows.append([sp[0], sp[2], sp[3], sp[4], sp[6], refs_in(sp[8]) or "[ASUMSI]"])
    s = F("Spesifikasi", f"B200, Subbab 2 (register {k+1}/4)", TITLES[k], "[1], [3], [9], lihat kolom Sumber")
    table(s, 0.78, 1.78, 11.95, rows, [0.6, 4.6, 1.75, 1.75, 2.0, 1.25], size=11, rowh=0.32 if len(rows) > 12 else 0.36, bold_cols=(0,))
    if k == 2:
        text(s, 0.78, 6.45, 11.95, 0.6, "Kapasitas: laju gas tertinggi yang masih memenuhi semua batas di v10, ≈ 107,8 % pada air laut 9 °C. Angka 110 % adalah kondisi uji beban lebih yang ditetapkan tim di B100, bukan permintaan kilang. Suhu air laut adalah gangguan.", size=11, color=MUTED)

# ---------- 13. Level 0
s = F("Desain", "B300, Subbab 2.1", "Diagram tingkat 0", "[3] subbab 6, spesifikasi S26–S41")
box(s, 5.05, 1.95, 3.2, 4.45, "Test bench SOC", ["mengukur kerugian struktur kendali pada perangkat kendali nyata"], size=13, tsize=18)
ins = [("Konfigurasi SOC", "berkas ≤ 4 kB: H, c_s, daerah, PI, rasio"), ("Data model kilang", "model dinamik + parameter dari v10"),
       ("Skenario gangguan", "air laut 6–9 °C; gas 100–103 %; N₂ ±0,002"), ("Injeksi gangguan sinyal", "bias ±5 %, derau, putus, katup macet"),
       ("Perintah pengguna", "mulai, berhenti, mode"), ("Daya", "DC, ≤ 30 W")]
outs = [("Laporan kerugian", "USD/jam terhadap J*"), ("Log CV/MV", "berkas, 10 Hz"), ("Peristiwa batas dan daerah", "waktu dan jenis"),
        ("Galat sinyal terukur", "% rentang, ms per sinyal"), ("Status", "mode dan daerah, ≤ 1 s")]
for i, (a, b) in enumerate(ins):
    y = 1.8 + i * 0.75
    text(s, 0.78, y - 0.02, 4.1, 0.3, a, size=12, bold=True, color=NAVY)
    arrow(s, 0.78, y + 0.55, 5.03, y + 0.55, None)
    text(s, 0.78, y + 0.24, 4.1, 0.3, b, size=11)
for i, (a, b) in enumerate(outs):
    y = 2.05 + i * 0.85
    arrow(s, 8.27, y + 0.55, 12.73, y + 0.55, None)
    text(s, 8.6, y - 0.02, 4.1, 0.3, a, size=12, bold=True, color=NAVY)
    text(s, 8.6, y + 0.24, 4.1, 0.3, b, size=11)
text(s, 0.78, 6.62, 11.95, 0.4, "Tanpa nama komponen. Cara masuk dan tempat tampil ditetapkan di tingkat 1.", size=12, color=MUTED)

# ---------- 14. Architecture alternatives
s = F("Desain", "B300, Subbab 2.2", "Alternatif arsitektur dan pemilihan", "[1], [3], [4] subbab 3.3.6, hardware/pemilihan.md")
w = crit_weights()
rows = [["Alt.", "Arsitektur", "G1", "G2", "G3"] + [c[0] for c in CRIT] + ["Skor"]]
for a in ARCH:
    rows.append([a[0], a[1]] + ["✓" if g else "✗" for g in a[2]] + [str(v) for v in a[3]] + [dec(wsum(w, a[3]))])
rows.append(["", "Bobot = bagian baris spesifikasi", "", "", ""] + [dec(x) for x in w] + [""])
ac = {j: C for j in range(2, 12)}
table(s, 0.78, 1.78, 11.95, rows, [0.55, 4.3, 0.45, 0.45, 0.45, 0.6, 0.6, 0.6, 0.6, 0.6, 0.6, 0.75], size=12, rowh=0.42, hi_rows=(3,), align_cols=ac)
text(s, 0.78, 4.95, 5.8, 1.9, ["G1 bukan perangkat lunak murni di PC; G2 kas ≤ Rp1,5 juta; G3 tanpa laptop.",
     "K1 efek sinyal nyata; K2 ketepatan waktu; K3 kesetiaan model; K4 pengoperasian mandiri; K5 fisik; K6 kinerja kendali."], size=12, color=MUTED)
text(s, 6.9, 4.95, 5.83, 1.9, [[("Terpilih A3 (4,21). ", {'bold': True, 'color': RED}), "PLC (4,00) gagal batas kas. Tautan digital saja (3,57) tidak dapat menunjukkan galat konversi analog, satu-satunya efek yang tidak dapat ditiru perangkat lunak. Bobot K1 dipotong setengah: A3 tetap teratas (4,12). Papan kilang juga wajib lulus S42 (salindia 18)."]], size=13)

# ---------- 15. Level 1
s = F("Desain", "B300, Subbab 2.3", "Diagram tingkat 1", "[9], [15], [16], hardware/desain.md")
box(s, 0.78, 1.85, 2.9, 3.15, "Papan kilang (M2)", ["model dinamik mendekati ideal", "≥ 10× waktu nyata (S42)", "loop tekanan pc1–pc3", "skenario, derau, katup macet", "kerugian, berkas, ponsel"], size=11)
box(s, 4.95, 1.85, 3.0, 2.3, "Rantai sinyal (M4)", ["DAC 12 bit → penyangga", "→ panel → kabel 1 m", "→ filter RC fc ≈ 16 Hz", "→ ADC 16 bit"], size=11, fill=HI, edge=RED, tcolor=RED)
box(s, 9.83, 1.85, 2.9, 3.15, "Papan pengendali (M3)", ["validasi data, c = Hy", "PI 5 loop + selektor", "pembatas, back-off", "mode, log", "rasio FF-1/2/3"], size=11)
arrow(s, 3.7, 2.45, 4.93, 2.45, "AI1–4: 0–3,0 V", lx=3.7, lw=1.23, size=10, lh=0.3)
arrow(s, 7.97, 2.45, 9.81, 2.45, "AI1–4: 0–3,0 V, 10 Hz", lx=7.97, lw=1.84, size=10, lh=0.3)
arrow(s, 9.81, 3.45, 7.97, 3.45, "AO1–2: 0–3,0 V", lx=7.97, lw=1.84, size=10, lh=0.3)
arrow(s, 4.93, 3.45, 3.7, 3.45, "AO1–2", lx=3.7, lw=1.23, size=10, lh=0.3)
arrow(s, 3.7, 4.6, 9.81, 4.6, None, both=True)
text(s, 3.75, 4.65, 3.8, 0.7, ["RS-485, 460,8 kbaud", "D1 ukur 120 B/100 ms · D2 perintah 68 B/100 ms", "D3 konfigurasi ≤ 4 kB · D4 log 64 B/1 s"], size=9, spacing=0)
box(s, 4.95, 5.55, 3.0, 0.85, "Panel gangguan (M5)", ["putus ×4, bias, derau, katup macet"], size=10, tsize=12)
arrow(s, 7.7, 5.53, 7.7, 4.17, "putus, bias ±300 mV", lx=7.8, ly=4.85, lw=1.9, size=10, lalign=PP_ALIGN.LEFT, lh=0.3)
arrow(s, 4.93, 5.95, 3.2, 5.02, None)
text(s, 2.7, 5.9, 2.2, 0.5, ["derau, katup macet", "(biner)"], size=10, align=PP_ALIGN.RIGHT, spacing=0)
box(s, 9.83, 5.55, 2.9, 0.85, "Daya (M6)", ["adaptor 19 V (kilang) + 5 V (kendali)"], size=10, tsize=12)
arrow(s, 11.28, 5.53, 11.28, 5.02, "5 V ≤ 1,3 W", lx=11.38, ly=5.08, lw=1.3, size=10, lalign=PP_ALIGN.LEFT, lh=0.3)
box(s, 0.78, 5.55, 1.7, 0.85, "Ponsel", ["halaman Wi-Fi"], size=10, tsize=12, fill=WHITE)
arrow(s, 1.63, 5.53, 1.63, 5.02, "berkas, tren", lx=1.73, ly=5.08, lw=1.0, size=10, lalign=PP_ALIGN.LEFT, lh=0.3, both=True)
text(s, 0.78, 6.6, 11.95, 0.4, "Papan kilang menerima 19 V ≤ 25 W langsung dari adaptornya. Loop tekanan (τ ≈ 1 s) berjalan di papan kilang sebagai bagian lapangan.", size=12, color=MUTED)

# ---------- 16. Functional decomposition
s = F("Desain", "B300, Subbab 3.1", "Dekomposisi fungsi pengendali", "[9], [10], [12], [13], [26]")
chain = [("M3.1 Tautan dan validasi", "CRC, urutan, umur > 200 ms, rentang; kalibrasi", 1.8), ("M3.2 c = Hy", "H per daerah R1/R2, 1 s", 2.95),
         ("M3.3 PI + selektor", "5 loop, 100 ms; batas dan kapasitas", 4.1), ("M3.4 Pembatas dan back-off", "batas mutlak; laju ≤ 1 % rentang/s", 5.25)]
for t, b, y in chain: box(s, 2.3, y, 3.6, 0.72, t, [b], size=10, tsize=12)
labs = ["y: 17 pengukuran", "c: 4 nilai (R1) atau 3 (R2)", "u: ≈ 16 setpoint"]
for i in range(3):
    y1 = chain[i][2] + 0.74; y2 = chain[i + 1][2] - 0.02
    arrow(s, 4.1, y1, 4.1, y2, None)
    text(s, 4.2, y1 - 0.02, 2.4, 0.4, labs[i], size=10, anchor=MSO_ANCHOR.MIDDLE)
arrow(s, 0.78, 2.16, 2.28, 2.16, "31 sinyal", lx=0.78, lw=1.5, size=10, lh=0.3)
arrow(s, 2.28, 5.61, 0.78, 5.61, ["u terbatas", "ke papan kilang"], lx=0.78, lw=1.5, size=10, lh=0.5)
box(s, 8.1, 1.8, 4.63, 0.9, "M3.5 Pengelola mode", ["INIT, MANUAL, AUTO, BACKUP, FAULT"], size=10, tsize=12, fill=WHITE)
box(s, 8.1, 3.3, 4.63, 0.9, "M3.7 Kendali rasio FF-1/2/3", ["PI rasio pada aliran pengisi, 1 s; target dari berkas"], size=10, tsize=12)
box(s, 8.1, 4.9, 4.63, 0.9, "M3.6 Log", ["peristiwa, mode, daerah; ringkasan 1 Hz (D4, 64 B)"], size=10, tsize=12, fill=WHITE)
arrow(s, 8.08, 2.25, 5.92, 2.25, "mode, perintah manual", lx=6.0, lw=2.0, size=10, lh=0.3)
arrow(s, 8.08, 3.75, 5.92, 5.45, "3 setpoint rasio", lx=5.55, ly=4.1, lw=1.4, size=10, lh=0.3, lalign=PP_ALIGN.RIGHT)
arrow(s, 5.92, 5.8, 8.08, 5.5, "peristiwa", lx=6.5, ly=5.75, lw=1.2, size=10, lh=0.3)
text(s, 0.78, 6.5, 11.95, 0.45, "Struktur tetap; yang berubah antaruji hanya parameter dari berkas konfigurasi. CV yang dipakai adalah hasil seleksi SOC, bukan pilihan tangan.", size=12, color=MUTED)

# ---------- 17. State diagram
s = F("Desain", "B300, Subbab 3.2", "Diagram keadaan", "[1] Tabel 8, [26], spesifikasi S21–S22")
st = {"INIT": (0.9, 3.1), "MANUAL": (4.0, 3.1), "AUTO": (8.3, 3.1), "BACKUP": (8.3, 5.4), "FAULT": (4.0, 5.4)}
for k, (x, y) in st.items():
    box(s, x, y, 2.2, 0.85, k, None, tsize=15, fill=HI if k == "AUTO" else ROW, edge=RED if k == "AUTO" else NAVY, tcolor=RED if k == "AUTO" else NAVY)
arrow(s, 3.12, 3.52, 3.98, 3.52, ["konfigurasi sah,", "kalibrasi lulus"], lx=2.85, ly=2.4, lw=1.6, size=10, lh=0.6)
arrow(s, 6.22, 3.35, 8.28, 3.35, "tombol mode, data sah", lx=6.2, ly=2.85, lw=2.1, size=10, lh=0.45)
arrow(s, 8.28, 3.75, 6.22, 3.75, "tombol mode (tanpa lonjakan)", lx=6.0, ly=3.8, lw=2.5, size=10, lh=0.3)
arrow(s, 9.4, 3.97, 9.4, 5.38, ["data tidak sah:", "umur > 200 ms, CRC,", "di luar rentang;", "masuk ≤ 300 ms"], lx=9.55, ly=4.0, lw=2.2, size=10, lalign=PP_ALIGN.LEFT, lh=1.0)
arrow(s, 8.28, 5.82, 6.22, 4.05, ["data sah ≥ 2 s +", "konfirmasi pengguna"], lx=5.15, ly=4.55, lw=1.9, size=10, lh=0.5, lalign=PP_ALIGN.RIGHT)
arrow(s, 4.6, 5.38, 2.0, 3.97, "reset", lx=2.3, ly=4.5, lw=1.0, size=10, lh=0.3)
text(s, 0.78, 1.8, 11.95, 0.6, "Dari keadaan mana pun ke FAULT bila hash konfigurasi berubah, kalibrasi gagal, atau watchdog berbunyi. Di BACKUP pengendali menahan perintah sah terakhir.", size=13)
text(s, 0.78, 6.5, 11.95, 0.45, "Pindah AUTO ↔ MANUAL tanpa lonjakan: PI melacak keluaran yang sedang dipakai (S21 ≤ 0,5 % rentang).", size=12, color=MUTED)

# ---------- 18. Board selection
s = F("Desain", "B300, Subbab 2.4", "Pemilihan papan dan konverter", "[15]–[20], [29], hardware/pemilihan.md")
acb = {j: C for j in range(1, 10)}
r1 = [["Papan kilang", "S42"] + [b[0] for b in PCRIT] + ["Skor"]] + [[p[0].replace(" (milik tim)", "").replace(", model belum pasti", ""), p[1].replace(" [ASUMSI, diukur]", "*")] + [str(v) for v in p[2]] + [dec(wsum(PW, p[2]))] for p in PLANT] + [["Bobot [ASUMSI]", ""] + [dec(x) for x in PW] + [""]]
table(s, 0.78, 1.78, 6.75, r1, [2.2, 0.8, 0.46, 0.46, 0.46, 0.46, 0.46, 0.46, 0.46, 0.55], size=10, rowh=0.36, hi_rows=(1,), align_cols=acb)
hdr = ["Papan pengendali"] + [b[0] for b in BCRIT] + ["Skor"]
r2 = [hdr] + [[p[0].replace(" (milik tim)", "")] + [str(v) for v in p[1]] + [dec(wsum(BW, p[1]))] for p in CTRL]
table(s, 0.78, 4.25, 6.75, r2, [3.3, 0.45, 0.45, 0.45, 0.45, 0.45, 0.45, 0.6], size=10, rowh=0.36, hi_rows=(1,), align_cols=acb)
text(s, 0.78, 5.85, 6.75, 1.1, ["S42: model dinamik ≥ 10× waktu nyata, syarat gugur. *diperkirakan lulus, dipastikan dengan mengukur. B0 kesetiaan model; B1 waktu; B2 daya; B3 nyala; B4 berkas dan ponsel; B5 I/O; B6 ukuran. Pi 3B dipakai hanya bila lulus S42."], size=10, color=MUTED)
text(s, 7.85, 1.75, 4.88, 0.3, "Konverter terhadap S09 (≤ 0,5 % rentang)", size=14, bold=True, color=NAVY)
table(s, 7.85, 2.07, 4.88, [["Pilihan", "Lembar data", "S09"],
    ["ADC internal ESP32, 12 bit", "±60 mV pada 150–2.450 mV setelah kalibrasi (≈ 2,6 %) [17]", "gagal"],
    ["ADC luar 16 bit, 4 masukan", "galat penguatan 0,15 % maks, INL 1 LSB [15]", "lulus"],
    ["DAC luar 12 bit, 4 keluaran", "galat penguatan ±1,25 % maks, ofset 20 mV maks [16]", "lulus setelah kalibrasi 2 titik"],
    ["DAC internal ESP32, 8 bit", "langkah 0,39 % rentang [17]", "hampir habis"]], [1.45, 2.35, 1.08], size=10, rowh=0.55, hi_rows=(2,))
text(s, 7.85, 5.2, 4.88, 1.7, [[("Terpilih: ", {'bold': True, 'color': RED}), "Jetson Orin Nano Super Developer Kit (kilang, 4,20), ESP32-DevKitC V4 (pengendali, 4,55), ADC 16 bit di sisi penerima, DAC 12 bit di sisi pengirim. Galat sisa setelah kalibrasi adalah salah satu efek yang diukur alat uji."]], size=12)

# ---------- 19. Signal list and pin map
s = F("Desain", "B300, Subbab 3.3", "Daftar sinyal dan peta pin", "[9], [10], [17], [20], hardware/desain.md")
rows = [["Kode", "Sinyal", "Arah", "Rentang", "Laju"]] + [[a, b, c.replace("pengendali", "kendali"), e, f] for a, b, c, d, e, f, g in SIGNALS[:10]]
table(s, 0.78, 1.78, 8.1, rows, [0.55, 3.2, 1.45, 2.05, 0.85], size=10, rowh=0.38, bold_cols=(0,))
text(s, 9.15, 1.78, 3.58, 0.3, "Peta pin (ringkas)", size=14, bold=True, color=NAVY)
bullets(s, 9.15, 2.15, 3.58, 4.2, [
    [("Jetson (header 40 pin): ", {'bold': True}), "I2C pin 3/5 (DAC 0x60, ADC 0x48, OLED 0x3C); UART pin 8/10 + DE pin 12; tombol pin 29/31/33; sakelar pin 35/37; TP1 pin 7 [ASUMSI: pinmux dipastikan B400]"],
    [("ESP32: ", {'bold': True}), "I2C GPIO21/22; UART2 GPIO17/16 + DE GPIO4; tombol GPIO32/33/27; LED GPIO25/26/13; TP2–3 GPIO18/19; ADC siap GPIO35"],
    "Pin strapping ESP32 (0, 2, 5, 12, 15) tidak dipakai"], size=11)
text(s, 0.78, 6.15, 8.1, 0.8, "Empat sinyal analog dipilih dari harga bayangan tertinggi yang terukur: T_LNG 242,1 USD/jam per K, kondensasi PR 218,3 per bar, superheat SR 27,9 per K, motor LR (batas aktif). D1 = 120 B, 2,6 ms pada 460,8 kbaud.", size=11, color=MUTED)

# ---------- 20. Power, size, mass, enclosure
s = F("Desain", "B300, Subbab 3.4", "Daya, ukuran, massa, dan kotak", "[15]–[17], [20], [29], hardware/desain.md")
t1 = sum(p[1] for p in POWER); t2 = sum(p[2] for p in POWER)
rows = [["Bagian", "Tipikal", "Maks."]] + [[a, pw(b), pw(c)] for a, b, c, d in POWER] + [["Total (S36: TA ≤ 30 W)", dec(t1, 1) + " W", dec(t2, 1) + " W"]]
table(s, 0.78, 1.78, 6.0, rows, [3.9, 1.05, 1.05], size=11, rowh=0.36, hi_rows=(len(rows) - 1,), align_cols={1: PP_ALIGN.RIGHT, 2: PP_ALIGN.RIGHT})
text(s, 0.78, 5.6, 6.0, 1.3, ["Ukuran: 250 × 190 × 80 mm; papan kilang 100 × 79 × 21 mm [29]", f"Massa: ≈ {dec(sum(m for _, m in MASS)/1000, 1)} kg (S38 TA ≤ 2,5 kg)", "Catu: adaptor 19 V 45 W bawaan papan kilang [29] + 5 V untuk pengendali. S36 Ideal ≤ 20 W tercapai pada mode 15 W."], size=12)
# enclosure sketch
bx, by, bw, bh = 7.2, 1.85, 5.5, 3.8
outer = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, I(bx), I(by), I(bw), I(bh)); outer.adjustments[0] = 0.04
outer.fill.solid(); outer.fill.fore_color.rgb = WHITE; outer.line.color.rgb = NAVY; outer.line.width = Pt(1.5)
text(s, bx, by - 0.32, bw, 0.3, "Pelat depan, 250 × 190 mm", size=12, bold=True, color=NAVY)
box(s, bx + 0.25, by + 0.25, 1.6, 0.75, "OLED kilang", None, tsize=10, fill=TAB, tcolor=WHITE, edge=TAB)
box(s, bx + 3.65, by + 0.25, 1.6, 0.75, "OLED kendali", None, tsize=10, fill=TAB, tcolor=WHITE, edge=TAB)
for i, l in enumerate(["menu", "pilih", "kembali"]):
    o = s.shapes.add_shape(MSO_SHAPE.OVAL, I(bx + 0.3 + i * 0.55), I(by + 1.2), I(0.35), I(0.35)); o.fill.solid(); o.fill.fore_color.rgb = ROW; o.line.color.rgb = NAVY
    text(s, bx + 0.15 + i * 0.55, by + 1.58, 0.65, 0.25, l, size=8, align=C)
for i, l in enumerate(["start", "mode", "ok"]):
    o = s.shapes.add_shape(MSO_SHAPE.OVAL, I(bx + 3.7 + i * 0.55), I(by + 1.2), I(0.35), I(0.35)); o.fill.solid(); o.fill.fore_color.rgb = ROW; o.line.color.rgb = NAVY
    text(s, bx + 3.55 + i * 0.55, by + 1.58, 0.65, 0.25, l, size=8, align=C)
for i, (l, c) in enumerate([("AUTO", OK), ("MAN", RGBColor(0xE0, 0xA0, 0x00)), ("BACKUP", RED)]):
    o = s.shapes.add_shape(MSO_SHAPE.OVAL, I(bx + 3.8 + i * 0.55), I(by + 2.0), I(0.18), I(0.18)); o.fill.solid(); o.fill.fore_color.rgb = c; o.line.fill.background()
    text(s, bx + 3.6 + i * 0.55, by + 2.2, 0.6, 0.25, l, size=7, align=C)
pan = box(s, bx + 0.25, by + 2.05, 3.0, 1.5, "Panel gangguan", ["putus AI1–AI4 · bias + pemilih", "derau · katup macet · putus RS-485"], size=9, tsize=11, fill=HI, edge=RED, tcolor=RED)
text(s, bx + 3.45, by + 2.6, 1.9, 0.9, ["Belakang: masukan 19 V", "dan 5 V, lubang kipas,", "TP1–TP4, kartu memori"], size=9, color=MUTED, spacing=0)
text(s, bx, by + bh + 0.1, bw, 0.6, "Label tetap: \u201cKonsep, bukan data kilang. Tidak untuk keputusan operasi.\u201d", size=11, color=MUTED)

# ---------- 21. BOM
s = F("Desain", "B300, Subbab 3.5", "Daftar bahan", "[22]–[24], harga lain [ASUMSI]")
tot = sum(q * p for _, q, p, _ in BOM)
rows = [["Butir", "Jml", "Harga satuan", "Subtotal", "Sumber"]] + [[a, str(q), rp(p) if p else "Rp0", rp(q * p) if p else "Rp0", src] for a, q, p, src in BOM] + [["Total kas", "", "", rp(tot), f"sisa {rp(1500000 - tot)} dari Rp1.500.000"]]
table(s, 0.78, 1.7, 11.95, rows, [5.3, 0.5, 1.45, 1.45, 3.25], size=9, rowh=0.25, hi_rows=(len(rows) - 1,), align_cols={1: C, 2: PP_ALIGN.RIGHT, 3: PP_ALIGN.RIGHT})

# ---------- 22. Dynamic plant model and interface
s = F("Desain", "B300, Subbab 3.6", "Model kilang dinamik di papan dan antarmukanya", "[3] subbab 7–8, [9], [20]")
bullets(s, 0.78, 1.8, 5.75, 4.2, [
    [("v10 tunak: ", {'bold': True}), "semua turunan waktu nol. Ia memberi optimum, bukan respons waktu."],
    [("Model dinamik mendekati ideal: ", {'bold': True}), "langkah tetap y = step(u, d, gangguan). Tunaknya sama dengan v10 (S01–S02), responsnya sama dengan model loop acuan (S03; τ 0,92–133,9 s, θ 0,28–3,97 s)."],
    [("Tidak boleh gagal di tengah uji: ", {'bold': True}), "langkah tetap tanpa solver yang dapat berhenti."],
    [("Cukup cepat: ", {'bold': True}), "≥ 10× waktu nyata pada langkah 10 ms (S42). Inilah sebabnya papan kilang adalah Jetson."],
    [("v10 tetap luring ", {'bold': True}), "sebagai acuan semua uji kesetiaan."]], size=12)
box(s, 6.9, 1.85, 2.2, 1.2, "Model v10 (luring)", ["Peng-Robinson, CasADi + IPOPT"], size=10, tsize=12, fill=WHITE)
box(s, 6.9, 3.6, 2.2, 1.2, "SOC robust (luring)", ["H, c_s, daerah, back-off"], size=10, tsize=12, fill=WHITE)
box(s, 10.53, 1.85, 2.2, 1.2, "Papan kilang", ["model dinamik"], size=10, tsize=12)
box(s, 10.53, 3.6, 2.2, 1.2, "Papan pengendali", ["struktur tetap"], size=10, tsize=12)
arrow(s, 9.12, 2.45, 10.51, 2.45, "parameter, acuan", lx=9.12, lw=1.39, size=10, lh=0.3)
arrow(s, 9.12, 4.2, 10.51, 4.2, "parameter", lx=9.12, lw=1.39, size=10, lh=0.3)
arrow(s, 11.63, 3.07, 11.63, 3.58, "daftar sinyal", lx=11.73, ly=3.12, lw=1.2, size=10, lalign=PP_ALIGN.LEFT, lh=0.3, both=True)
text(s, 6.9, 5.1, 5.83, 1.8, [[("Mengapa model dan perangkat dapat dikembangkan terpisah: ", {'bold': True}), "yang melintas ke pengendali hanya parameter (H, setpoint, gain, batas, target rasio) sebagai data. Antarmukanya daftar sinyal. Sinyal ukur baru menambah satu baris di kedua sisi."]], size=12)

# ---------- 23. HSE, economics, manufacturability
s = F("Desain", "B300, Subbab 4", "Keselamatan, ekonomi, dan kemudahan produksi", "[1], [3], [22]–[24], [27]")
cols = [("Kesehatan, keselamatan, lingkungan", ["Di dalam kotak hanya 19 V, 5 V, 3,3 V DC (tegangan ekstra-rendah)", "Adaptor bersertifikat di luar kotak; lubang udara untuk kipas papan kilang (≤ 25 W)",
          "Tanpa baterai, tekanan, atau bahan kimia", "Papan milik tim dipakai ulang", "Selalu luring dan berlabel konsep; tidak untuk keputusan operasi"]),
        ("Ekonomi", [f"Kas {rp(tot)} dari batas Rp1.500.000", "Papan milik tim: Rp0 (Jetson, ESP32, Pi 3B, Pi kecil)", "Biaya pengembangan B100 termasuk tenaga kerja: Rp37,41 juta",
          "Nilai bagi pengguna: menguji struktur sebelum diajukan ke sistem kendali kilang"]),
        ("Kemudahan produksi", ["Modul siap pakai di soket header", "2 PCB dua lapis rancangan tim (Rp1.200/cm²)", "Konektor berkunci; satu templat bor pelat depan",
          "Uji mandiri saat nyala: kalibrasi DAC → ADC", "Konfigurasi dan model di kartu memori; dirakit ulang dari BOM dan berkas"])]
for k, (h, items) in enumerate(cols):
    x = 0.78 + k * 4.05
    box(s, x, 1.85, 3.85, 0.55, h, None, tsize=13)
    bullets(s, x + 0.05, 2.6, 3.75, 4.2, items, size=12)

# ---------- 24. Test plan
s = F("Uji", "B500 (pratinjau)", "Rencana uji: verifikasi dan validasi", "[4], [7], hardware/rencana-uji.md")
stages = [("Uji unit", "M2, M3, M4, M5 terpisah"), ("Uji integrasi", "AI, AO, D1–D4"), ("Uji sistem", "S01–S42"), ("Uji ketahanan", "8 jam [ASUMSI]")]
for i, (a, b) in enumerate(stages):
    x = 0.78 + i * 3.05
    box(s, x, 1.85, 2.6, 0.95, a, [b], size=11, tsize=13)
    if i < 3: arrow(s, x + 2.62, 2.32, x + 3.03, 2.32)
text(s, 0.78, 3.0, 5.8, 0.3, "Verifikasi (tim): apakah alat uji memenuhi spesifikasi?", size=14, bold=True, color=NAVY)
table(s, 0.78, 3.4, 5.8, [["Kelompok", "Instrumen", "Ulangan"], ["A kesetiaan model", "log + berkas v10", "10 titik, 8 loop"], ["B waktu", "penganalisis logika 24 MHz", "1 jam"],
    ["C saluran sinyal", "multimeter 4½ digit", "11 titik × 6 saluran"], ["D kinerja kendali", "log CV", "5 loop × 3; 30 tiap mode"], ["E injeksi gangguan", "multimeter + log", "5 nilai bias"],
    ["F–H skenario, operasi, fisik", "stopwatch, meter daya, timbangan", "3–10 kali"]], [2.0, 2.3, 1.5], size=10, rowh=0.4)
text(s, 6.95, 3.0, 5.78, 0.3, "Validasi (pengguna): apakah alat uji menjawab kebutuhan?", size=14, bold=True, color=NAVY)
table(s, 6.95, 3.4, 5.78, [["Tingkat", "Kegiatan", "Status"], ["Masalah", "pembimbing industri menilai masalah dan kebutuhan", "menunggu konfirmasi"],
    ["Ahli", "meninjau spesifikasi TA dan Ideal", "direncanakan"], ["Prototipe", "memuat satu struktur SOC, 3 skenario, menilai laporan", "direncanakan B500"],
    ["Lapangan", "tidak dilakukan: tanpa sambungan kilang", "di luar batas TA"]], [1.1, 3.0, 1.68], size=10, rowh=0.5, hi_rows=(1,))

# ---------- 25. Traceability
s = F("Uji", "B100 → B500", "Matriks ketertelusuran", "[1], hardware/traceability.md")
def ids(k): return ", ".join(sp[0] for sp in SPECS if sp[9].startswith(k))
rows = [["B100 P → O → N → F", "Spesifikasi (B200)", "Elemen desain (B300)", "Uji (B500)"],
    ["P1 → O1 → N1 → F1 penyesuaian operasi", ids("N1"), "M2 model dinamik + hitung kerugian, M3.2, M3.7", "T-S01…, kerugian dari log"],
    ["P2 → O2 → N2 → F2 pembatasan operasi", ids("N2"), "M4 rantai sinyal, M5 panel, M3.3–M3.4", "T-S09…, injeksi gangguan"],
    ["P3 → O3 → N3 → F3 pembaruan perintah", ids("N3"), "siklus 100 ms/1 s, model ≥ 10× waktu nyata, RS-485", "penganalisis logika 1 jam"],
    ["P4 → O4 → N4 → F4 status dan mode", ids("N4"), "M3.5 mode, OLED/LED, kotak", "uji mode, uji pasang"],
    ["P5 → O5 → N5 → F5 perekaman hasil", ids("N5"), "M2 berkas, M3.6 log, M3.1 kalibrasi", "audit log, uji ulang"],
    ["Batasan B100 (kas, tegangan, ukuran)", ", ".join(sp[0] for sp in SPECS if sp[9].startswith("Batasan")), "M6 daya, kotak, BOM", "meter daya, timbang, ukur"]]
table(s, 0.78, 1.78, 11.95, rows, [3.3, 3.2, 3.2, 2.25], size=11, rowh=0.62, bold_cols=(0,))
text(s, 0.78, 6.3, 11.95, 0.6, "Tiap kebutuhan punya spesifikasi, tiap spesifikasi punya asal dan uji. Rincian per baris di hardware/traceability.md.", size=12, color=MUTED)

# ---------- 26. WBS and Gantt
s = F("Jadwal", "B300, Subbab 5", "WBS dan Gantt sampai B500", "[1], [3]; EL4091 W1 = 18 Jan. 2027, B400 W8 dan B500 W16 [ASUMSI]")
tasks = [("A Dokumen B200/B300", 0, 2, False), ("B Validasi masalah (jawaban pengguna)", 0, 2, False), ("C Model dinamik di papan kilang, uji S42", 2, 6, False),
         ("D Perangkat lunak pengendali M3", 3, 8, False), ("E PCB: desain, pesan, rakit", 2, 7, True), ("F Kotak dan pelat depan", 5, 7, False),
         ("G Integrasi dan kalibrasi", 8, 10, True), ("H Dokumen B400", 10, 11, True), ("I Uji verifikasi S01–S42", 11, 15, True),
         ("J Uji ketahanan 8 jam", 15, 16, True), ("K Validasi prototipe dengan pengguna", 16, 17, True), ("L Dokumen B500", 17, 19, True)]
gx, gy, gw, rh, W = 4.4, 2.15, 8.3, 0.36, 19
mon = [("Des", 0), ("Jan", 2), ("Feb", 6), ("Mar", 10), ("Apr", 14), ("Mei", 18)]
for m, wk in mon: text(s, gx + gw * wk / W, 1.8, 0.8, 0.3, m, size=10, color=MUTED)
for i, (nm, a, b, crit) in enumerate(tasks):
    y = gy + i * rh
    text(s, 0.78, y, 3.55, rh, nm, size=11, anchor=MSO_ANCHOR.MIDDLE, bold=crit)
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, I(gx + gw * a / W), I(y + 0.07), I(gw * (b - a) / W), I(rh - 0.14))
    r.fill.solid(); r.fill.fore_color.rgb = RED if crit else NAVY; r.line.fill.background()
for wk, lab in [(11, "B400"), (19, "B500")]:
    xx = gx + gw * wk / W
    l = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(xx), I(gy - 0.05), I(xx), I(gy + rh * len(tasks))); l.line.color.rgb = GREY; l.line.dash_style = 4
    text(s, xx - 0.4, gy + rh * len(tasks) + 0.02, 0.8, 0.25, lab, size=10, bold=True, color=NAVY, align=C)
text(s, 0.78, 6.75, 11.95, 0.3, "Merah = jalur kritis E → G → H → I → J → K → L (17 minggu). Waktu pesan PCB 2 minggu [ASUMSI]; pengendali (D) harus selesai sebelum G.", size=11, color=MUTED)

# ---------- 27. Estimated impact
s = F("Dampak", "Pembahasan (bukan spesifikasi)", "Perkiraan dampak", "[9]; decisions 16 Des.; 8.000 jam/tahun [ASUMSI]")
stats = [("0,65", "USD/jam", "rugi terburuk SOC, derau ukur saja"), ("281,4", "USD/jam", "rugi terburuk, galat ukur acak, T_LNG 0,4 K (1,54 % J*)"),
         ("417,2", "USD/jam", "rugi terburuk yang sama pada T_LNG 0,6 K (2,29 % J*)")]
for i, (v, u, l) in enumerate(stats):
    x = 0.78 + i * 4.05
    text(s, x, 1.9, 3.8, 0.9, [[(v, {'size': 44, 'bold': True, 'color': RED if i == 2 else NAVY}), (" " + u, {'size': 16, 'color': MUTED})]])
    text(s, x, 2.85, 3.7, 0.8, l, size=13)
box(s, 0.78, 4.0, 11.95, 1.5, "Cara membaca", ["Bila alat uji menunjukkan bahwa rantai sinyal nyata berperilaku seperti galat 0,6 K, bukan 0,4 K, kerugian terburuk naik ≈ 136 USD/jam, setara ≈ 1,09 juta USD per tahun pada 8.000 jam operasi.",
    "Angka dari model v10, bukan dari kilang. Ini ilustrasi skala, bukan klaim penghematan kilang."], size=13, align=PP_ALIGN.LEFT)
text(s, 0.78, 5.75, 11.95, 1.0, "Acuan semua kerugian: J* = 18.219,95 USD/jam (bahan bakar + CO₂, mode produksi tetap). Pengaturan komposisi refrigeran di model: 163,25 USD/jam (0,90 %).", size=12, color=MUTED)

# ---------- 28. Limits, risks, examiner questions
s = F("Dampak", "Batas dan risiko", "Batas, risiko, dan pertanyaan yang diantisipasi", "[3] subbab 12–13, [9]")
bullets(s, 0.78, 1.8, 4.3, 5.0, [[("TRL ≈ 4: ", {'bold': True}), "prototipe di lab, jauh di bawah TRL 7"], [("Luring saja: ", {'bold': True}), "tanpa sambungan dan data kilang"],
    [("Model dinamik: ", {'bold': True}), "mendekati v10; galatnya dibatasi S01–S03, kecepatannya S42"], [("Tanpa sertifikasi ", {'bold': True}), "dan tanpa angka mutlak kilang"],
    [("Risiko: ", {'bold': True}), "waktu kirim PCB; galat penguatan DAC; kecepatan model di papan (S42); validasi pengguna belum dijawab"]], size=12)
table(s, 5.35, 1.8, 7.38, [["Pertanyaan", "Jawaban"],
    ["Mengapa tidak menambah derau di perangkat lunak?", "Nonlinieritas ADC, jitter, ofset tanah, dan kabel putus sungguhan tidak dapat ditebak; alat uji mengukurnya"],
    ["Solusinya sudah ditentukan sejak awal?", "Lima arsitektur dibandingkan dengan bobot dari spesifikasi (Pedoman 3.3.6)"],
    ["Apakah model papan cukup akurat?", "Model dinamik mendekati ideal; galatnya terhadap v10 dibatasi S01–S03"],
    ["Apakah pengguna memang membutuhkannya?", "Pertanyaan validasi sudah dikirim; jawabannya menjadi validasi masalah"],
    ["SOC itu state of charge?", "Self-optimizing control, dijelaskan di salindia 1"],
    ["Dua papan pengembangan hanya integrasi?", "Yang dirancang tim: rantai sinyal analog, panel gangguan, kabel, kotak, dan prosedur uji"]],
    [2.6, 4.78], size=10, rowh=0.62)

# ---------- 29. Next steps
s = F("Dampak", "Langkah berikut", "Langkah berikut dan validasi yang tertunda", "[3] subbab 14, 17")
box(s, 0.78, 1.85, 5.8, 2.2, "Validasi masalah: menunggu konfirmasi", ["Pertanyaan dikirim 18 Des. 2026: apakah alat uji ini berguna, misalnya untuk menguji struktur kendali sebelum diterapkan ke DCS atau diajukan ke tim operator.",
    "Jawabannya menjadi validasi pemangku kepentingan untuk B100–B200."], size=12, align=PP_ALIGN.LEFT, fill=HI, edge=RED, tcolor=RED)
table(s, 6.95, 1.85, 5.78, [["Kapan", "Langkah"], ["19 Des.", "Tinjauan pembimbing atas salindia ini"], ["20 Des.", "Pengumpulan B200–B300"],
    ["Setelah 20 Des.", "Dokumen B200/B300 lengkap; tinjauan model bertahap bersama pembimbing industri"], ["Jan. 2027", "Model dinamik diukur di papan kilang (S42); desain PCB"],
    ["EL4091", "Rakit (B400), uji dan validasi (B500)"]], [1.4, 4.38], size=12, rowh=0.48)
text(s, 0.78, 4.35, 5.8, 2.2, [[("Yang diminta dari pembimbing: ", {'bold': True}), "persetujuan judul \u201csistem kendali\u201d, arsitektur dua papan, dan angka kolom TA sebagai dasar perakitan di B400."]], size=13)

# ---------- 30. Backup: model numbers
s = F("Lampiran", "Lampiran A", "Angka model (masukan alat uji)", "[9] STATUS.md, soc_robust_design.json, ratios; TRACE.md")
table(s, 0.78, 1.78, 11.95, [["Besaran", "Nilai", "Berkas"],
    ["Biaya terendah nominal J* (mode produksi tetap)", "18.219,95 USD/jam; daya poros 139,52 MW", "model/v10/STATUS.md"],
    ["Batasan aktif / arah bebas", "12 / 4", "STATUS.md"], ["Kasus gangguan dengan optimum acuan sah", "23 dari 33", "soc_robust_design.json"],
    ["Daerah operasi", "R1: 20 kasus, 4 CV bebas; R2: 3 kasus, 3 CV bebas", "soc_robust_design.json"], ["Pengukuran untuk c = Hy", "17", "soc_robust_design.json"],
    ["Rugi SOC, derau ukur saja (galat instrumen)", "rerata 0,20; maks. 0,65 USD/jam", "soc_robust_design.json"],
    ["Rugi jarak aman (galat instrumen, T_LNG 0,4 K)", "maks. 147,9 USD/jam (0,81 %)", "soc_robust_design.json"],
    ["Biaya pengisian rasio per 0,1 % inventaris", "FF-3 +10,34; FF-1 +0,83; FF-2 +1,15 USD/jam", "TRACE.md, equipment/06"],
    ["Kapasitas pada air laut 9 °C", "≈ 107,8 %; motor PR di batas mulai 104,0 %", "borders.json"]],
    [4.6, 4.6, 2.75], size=12, rowh=0.43)

# ---------- 31. Backup: how real plants handle data
s = F("Lampiran", "Lampiran B", "Cara kilang nyata menangani data", "[3] subbab 9")
for i, (a, b) in enumerate([("Lapangan dan instrumen", "Papan kilang"), ("Pengendali DCS", "Papan pengendali"), ("Layar operator dan historian", "OLED, halaman ponsel, log")]):
    y = 1.95 + i * 1.15
    box(s, 0.78, y, 4.2, 0.85, a, None, tsize=14, fill=WHITE)
    box(s, 7.0, y, 4.2, 0.85, b, None, tsize=14)
    arrow(s, 5.0, y + 0.42, 6.98, y + 0.42, "dicerminkan", lx=5.0, lw=2.0, size=10, lh=0.3)
text(s, 0.78, 5.5, 11.95, 1.3, ["Pemancar lapangan mengirim 4–20 mA, HART, atau fieldbus ke kartu I/O pengendali DCS; DCS menjalankan loop PID. Layar operator, historian, dan server kendali lanjut berada di atasnya.",
     "Simulator pelatihan operator dan uji penerimaan pabrik (FAT) memakai prinsip yang sama: kilang virtual melawan pengendali nyata."], size=12)

# ---------- 32. References
s = F("Lampiran", "Lampiran C", "Referensi", None)
half = (len(REFS) + 1) // 2
for k, part in enumerate([REFS[:half], REFS[half:]]):
    text(s, 0.78 + k * 6.05, 1.75, 5.9, 5.2, part, size=10, color=INK, spacing=3)

out = os.path.join(ROOT, 'submissions', 'b200-b300-slides-18des.pptx')
prs.save(out); print('saved', out, len(prs.slides))
