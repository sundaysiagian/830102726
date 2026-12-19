# ---------- 16. Level 0
s = F("Desain", "B300, Subbab 2.1", "Diagram tingkat 0", "[3], [7], spesifikasi S01–S45")
steps = ["Spesifikasi", "Tingkat 0", "Alternatif", "Tingkat 1", "Perilaku", "WBS dan Gantt"]
for i, t in enumerate(steps):
    box(s, 0.78 + i * 2.0, 1.72, 1.85, 0.32, t, None, tsize=10, fill=HI if i == 1 else WHITE, edge=RED if i == 1 else GREY, tcolor=RED if i == 1 else MUTED)
box(s, 5.05, 2.25, 3.2, 3.85, "Alat uji sistem kendali", ["menjalankan sistem kendali pada perangkat nyata terhadap model kilang tertanam;",
    "model ≥ 10× cadangan waktu, pindai 100 ms / 1 s, daya ≤ 30 W"], size=12, tsize=17)
ins = [("Konfigurasi struktur kendali", "berkas ≤ 4 kB: H, c_s, daerah, PI, rasio"), ("Data model kilang", "berkas parameter model dinamik dari v10"),
       ("Skenario gangguan proses", "air laut 6–9 °C; gas 100–103 %; N₂ ±0,002"), ("Gangguan sinyal", "bias ±5 %, derau, putus, katup macet"),
       ("Perintah pengguna", "tombol: mulai, berhenti, mode, pilih"), ("Daya", "DC, ≤ 2 masukan, ≤ 30 W"), ("Gangguan lingkungan", "suhu ruang 20–30 °C, EMI, ESD")]
outs = [("Log CV/MV dan indeks kinerja", "10 Hz; galat tunak, lewatan (galat hitung ≤ 1 %)"), ("Galat sinyal terukur", "% rentang (≤ 1 %), ms"),
        ("Peristiwa batas, mode, daerah", "waktu dan jenis"), ("Status", "mode dan daerah, ≤ 1 s"), ("Perkiraan kerugian J − J*", "untuk diskusi, bukan spesifikasi"), ("Panas", "≤ 30 W ke ruang")]
for i, (a, b) in enumerate(ins):
    y = 2.15 + i * 0.66
    text(s, 0.78, y - 0.02, 4.1, 0.3, a, size=11, bold=True, color=NAVY)
    arrow(s, 0.78, y + 0.5, 5.03, y + 0.5, None, color=GREY if a in ("Daya", "Gangguan lingkungan") else NAVY)
    text(s, 0.78, y + 0.22, 4.1, 0.3, b, size=10)
for i, (a, b) in enumerate(outs):
    y = 2.25 + i * 0.72
    arrow(s, 8.27, y + 0.52, 12.73, y + 0.52, None, color=GREY if a in ("Panas", "Perkiraan kerugian J − J*") else NAVY)
    text(s, 8.6, y - 0.02, 4.1, 0.3, a, size=11, bold=True, color=NAVY)
    text(s, 8.6, y + 0.22, 4.1, 0.3, b, size=10)
text(s, 0.78, 6.75, 11.95, 0.3, "Kotak = sistem; data di panah. Panah biru = sinyal/data, abu-abu = energi atau keluaran tambahan. Tanpa nama komponen.", size=10, color=MUTED)
note(s, "Tingkat 0: satu blok, semua masukan dan keluaran, tanpa implementasi. Keluaran utama adalah ukuran kinerja sistem kendali; kerugian ekonomi hanya keluaran tambahan untuk diskusi. "
        "Cek aturan: satu blok, semua I/O, tanpa nama komponen, nilai asumsi ditandai, diajukan ke pembimbing (salindia 39).")

# ---------- 17. Architecture alternatives
s = F("Desain", "B300, Subbab 2.2", "Alternatif arsitektur dan pemilihan", "[1], [4] subbab 3.3.6, [8], [31] Bab 7; Lampiran B–D")
rows = [["Alt.", "Arsitektur", "G1", "G2", "G3"] + [c[0] for c in CRIT] + ["Skor"]]
hi = None
for a in ARCH:
    ok = all(a[2])
    gate = "gugur " + "/".join(g[0] for g, p in zip(GATES, a[2]) if not p) if not ok else dec(wsum(W, a[3]))
    rows.append([a[0], a[1]] + ["✓" if g else "✗" for g in a[2]] + ([str(v) for v in a[3]] if ok else ["–"] * 6) + [gate])
    if a[0] == "A3": hi = len(rows) - 1
rows.append(["", "Bobot (AHP kebutuhan B100 × baris spesifikasi)", "", "", ""] + [dec(x, 3) for x in W] + ["1,000"])
ac = {j: C for j in range(2, 12)}
table(s, 0.78, 1.78, 11.95, rows, [0.5, 4.2, 0.42, 0.42, 0.42, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62, 1.25], size=11, rowh=0.4, hi_rows=(hi,), align_cols=ac)
text(s, 0.78, 4.75, 5.9, 2.2, ["Metode: matriks keputusan berbobot. Syarat gugur G dinilai sebelum skor; yang gugur tidak diberi skor.",
     "G1 bukan perangkat lunak murni di PC; G2 kas ≤ Rp1,5 juta; G3 tanpa laptop.",
     "K1 efek sinyal nyata; K2 ketepatan waktu; K3 kesetiaan model; K4 operasi mandiri; K5 fisik; K6 kinerja kendali.",
     "Skala: " + RUBRIC + "."], size=11, color=MUTED)
v = list(W); v[0] *= 0.5; t_ = sum(v); v = [x / t_ for x in v]
a3h = wsum(v, ARCH[2][3]); a5h = wsum(v, ARCH[4][3])
text(s, 6.95, 4.75, 5.78, 2.2, [[("Terpilih A3 (" + dec(wsum(W, ARCH[2][3])) + "). ", {'bold': True, 'color': RED}),
     "A5 tautan digital saja (" + dec(wsum(W, ARCH[4][3])) + ") tidak dapat menunjukkan galat konversi analog. A4 PLC realistis, tetapi gugur G2."],
     f"Uji kepekaan: tiap bobot ±20 % → A3 tetap teratas; K1 dipotong setengah → A3 {dec(a3h)}, A5 {dec(a5h)}; tanpa K1, A3 = A5 = 4,00: keunggulan A3 seluruhnya dari efek sinyal analog nyata, yang memang tujuan alat uji.",
     "Skor ternormalisasi (jumlah = 1): " + ", ".join(f"{a[0]} {dec(wsum(W, a[3]) / sum(wsum(W, b[3]) for b in ARCH if all(b[2])))}" for a in ARCH if all(a[2])) + "."], size=11)
note(s, "Bobot tidak dipilih bebas: bobot kebutuhan dari AHP B100 (CR 0,002) dibagikan ke kriteria menurut baris spesifikasi yang dicakup (HoQ, Lampiran B). "
        "Bobot ditetapkan sebelum alternatif dinilai. A1 dan A4 gugur syarat dan tidak diberi skor. Asal alternatif (SCAMPER), morfologi, kekuatan dan kelemahan di Lampiran C.")

# ---------- 18. Level 1
s = F("Desain", "B300, Subbab 2.3", "Diagram tingkat 1", "[9], [15], [16], [30] Bab 6")
bd = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, I(0.7), I(1.72), I(10.4), I(4.85)); bd.fill.background(); bd.line.color.rgb = GREY; bd.line.dash_style = 4
text(s, 0.75, 1.72, 4.0, 0.25, "batas sistem: alat uji (kotak M1)", size=10, color=MUTED)
box(s, 0.9, 2.05, 2.75, 2.85, "M2 Papan kilang", ["model dinamik, langkah 10 ms", "loop tekanan pc1–pc3", "skenario, derau, katup macet", "indeks kinerja, berkas"], size=10, tsize=12)
box(s, 4.75, 2.05, 3.0, 1.95, "M4 Rantai sinyal", ["konversi D/A → penyangga", "→ kabel terpilin 1 m", "→ filter RC → konversi A/D"], size=10, tsize=12, fill=HI, edge=RED, tcolor=RED)
box(s, 8.3, 2.05, 2.65, 2.85, "M3 Papan pengendali", ["validasi, kalibrasi", "c = Hy, PI 5 loop", "pembatas, mode", "rasio FF-1/2/3, log"], size=10, tsize=12)
arrow(s, 3.67, 2.55, 4.73, 2.55, "AI1–4", lw=1.0, size=10, lh=0.3)
arrow(s, 7.77, 2.55, 8.28, 2.55, None)
arrow(s, 8.28, 3.55, 7.77, 3.55, None)
arrow(s, 4.73, 3.55, 3.67, 3.55, "AO1–2", lw=1.0, size=10, lh=0.3)
arrow(s, 3.67, 4.55, 8.28, 4.55, None, both=True)
text(s, 3.75, 4.6, 4.4, 0.5, ["tautan digital: D1 ukur 10 Hz · D2 perintah 10 Hz", "D3 konfigurasi ≤ 4 kB · D4 log 1 Hz"], size=9, spacing=0)
box(s, 4.75, 5.3, 3.0, 0.75, "M5 Panel gangguan", ["putus ×4, bias ±5 %, derau, katup macet"], size=9, tsize=11)
arrow(s, 6.25, 5.28, 6.25, 4.02, "putus, bias ±150 mV", lx=6.35, ly=4.62, lw=1.9, size=9, lalign=L, lh=0.3)
arrow(s, 4.73, 5.65, 2.3, 4.92, "derau, katup macet (biner)", lx=1.0, ly=5.35, lw=2.6, size=9, lh=0.3)
box(s, 8.3, 5.3, 2.65, 0.75, "M6 Daya", ["19 V → M2; 5 V → M3"], size=9, tsize=11)
arrow(s, 9.6, 5.28, 9.6, 4.92, None, color=GREY)
arrow(s, 9.0, 5.28, 3.2, 4.92, None, color=GREY)
box(s, 11.35, 2.05, 1.4, 0.9, "Antarmuka jarak jauh (luar)", ["hanya baca"], size=9, tsize=10, fill=WHITE, edge=GREY, tcolor=MUTED)
arrow(s, 11.33, 2.5, 10.97, 2.5, None, both=True, color=GREY, width=1)
text(s, 11.2, 3.1, 1.6, 2.6, ["Masuk dari luar:", "konfigurasi → M2", "data model, skenario → M2", "gangguan sinyal (tangan) → M5", "tombol → M2, M3", "DC 19 V, 5 V → M6", "", "Keluar:", "log, status layar", "dan LED, panas"], size=9, color=MUTED, spacing=0)
text(s, 0.78, 6.62, 11.95, 0.42, "Cara kerja: M2 menghitung model tiap 10 ms dan mengirim 4 ukuran utama lewat M4 serta 27 ukuran lain lewat tautan digital. M3 memvalidasi data, menghitung c = Hy, menjalankan PI tiap 100 ms, dan mengirim perintah kembali. M5 menyuntikkan gangguan di tengah jalur. Satu titik tanah (bintang) di PCB sisi pengendali.", size=10)
note(s, "Tingkat 1 tanpa nama komponen; komponen dipilih di salindia 24. M1 adalah kotak dan pelat depan (batas sistem). "
        "Bias TA ±5 % rentang = ±150 mV. Ponsel di luar batas sistem, hanya membaca. Arus catu tidak lewat kabel referensi analog.")

# ---------- 19. Functional requirements per module + HW/SW partition
s = F("Desain", "B300, Subbab 2.4", "Kebutuhan fungsional tiap modul", "[7], [31] Bab 6; spesifikasi terkait di kolom Target")
table(s, 0.78, 1.78, 11.95, [["Modul", "Masukan", "Keluaran", "Fungsi", "Fungsi dasar B100", "Target"],
    ["M1 Kotak dan pelat depan", "modul M2–M6, udara ruang", "kotak tertutup, ventilasi", "melindungi, mendinginkan, label konsep", "F4, bts", "S31–S36"],
    ["M2 Papan kilang", "AO1–2 (0–3,0 V), D2, D3, tombol", "AI1–4 kode DAC, D1, log 10 Hz", "model 1:1 waktu nyata, skenario, indeks kinerja", "F1, F5", "S01, S27, S37–S39, S43–S45"],
    ["M3 Papan pengendali", "AI1–4, D1, D3, tombol mode", "AO1–2, D2, D4, LED, layar", "validasi, c = Hy, PI, pembatas, mode, rasio", "F1–F4", "S02–S06, S14–S18, S40–S42"],
    ["M4 Rantai sinyal", "kode DAC 12 bit (I2C), 3,3 V", "0–3,0 V ke ADC 16 bit", "meneruskan sinyal: galat ≤ 1 % rentang, tunda ≈ 10 ms", "F2, F3", "S07–S10, S13"],
    ["M5 Panel gangguan", "posisi sakelar", "putus, bias, derau, katup macet", "menyuntikkan gangguan saat uji berjalan", "F2", "S19–S21"],
    ["M6 Daya", "19 V DC, 5 V DC", "rel 19 V, 5 V, 3,3 V", "membagi daya, sekring, sakelar utama", "bts", "S30, S33, S34"]],
    [2.0, 2.3, 2.25, 2.8, 1.0, 1.6], size=10, rowh=0.5, bold_cols=(0,))
text(s, 0.78, 5.45, 5.8, 1.5, [[("Partisi perangkat keras: ", {'bold': True}), "konversi analog, filter RC, sakelar putus (galat analog tidak dapat ditiru perangkat lunak, K1)."],
    [("Partisi perangkat lunak: ", {'bold': True}), "M3 validasi, c = Hy, PI, mode (parameter berganti tanpa memprogram ulang, S22); M2 model, skenario, berkas."]], size=11)
text(s, 6.95, 5.45, 5.78, 1.5, ["Kopling: 6 modul → paling banyak 15 sambungan; desain memakai 8 (salindia 26). Kohesi: tiap M3.x satu fungsi; M2 dipecah menjadi M2.1–M2.6 agar kohesinya fungsional.",
    "Top-down dari tingkat 0; bottom-up dari papan milik tim dan batas kas.",
    "Parameter desain (dipilih di sini): fc filter, laju ADC, batas umur 200 ms, mode daya. Masukan riset (tetap): H, c_s, penyetelan PI, τ dan θ dari v10."], size=10, color=MUTED)
note(s, "Tiap modul punya masukan, keluaran, fungsi, fungsi dasar B100 (F1 penyesuaian operasi, F2 pembatasan, F3 pembaruan perintah, F4 status dan mode, F5 perekaman), dan spesifikasi target. Partisi HW/SW: yang analog di perangkat keras karena itulah efek yang diukur.")

# ---------- 20. M3 DFD level 2
s = F("Desain", "B300, Subbab 3.1", "DFD tingkat 2: papan pengendali (M3)", "[9], [12], [13], [26]")
text(s, 0.78, 1.72, 11.95, 0.3, "Masukan: 31 sinyal ukur, D3, tombol mode  ·  Keluaran: ≈ 16 setpoint terbatas, 3 setpoint rasio, D4 log  ·  Fungsi: diagram di bawah", size=11, color=MUTED)
chain = [("M3.1 Tautan dan validasi", "CRC, urutan, umur > 200 ms, rentang; kalibrasi", 2.1), ("M3.2 c = Hy", "H per daerah R1/R2, 1 s", 3.15),
         ("M3.3 PI + selektor", "5 loop, 100 ms; anti-windup; batas kapasitas", 4.2), ("M3.4 Pembatas dan back-off", "batas mutlak; laju ≤ 1 % rentang/s", 5.25)]
for t, b, y in chain: box(s, 2.6, y, 3.4, 0.7, t, [b], size=10, tsize=12)
labs = ["y: 17 pengukuran", "c: 4 nilai (R1) atau 3 (R2)", "u: ≈ 16 setpoint"]
for i in range(3):
    y1 = chain[i][2] + 0.72; y2 = chain[i + 1][2] - 0.02
    arrow(s, 4.3, y1, 4.3, y2, None)
    text(s, 4.4, y1 - 0.02, 2.4, 0.35, labs[i], size=10, anchor=MSO_ANCHOR.MIDDLE)
box(s, 0.78, 2.1, 1.3, 0.75, "Papan kilang", None, tsize=11, shape=MSO_SHAPE.RECTANGLE, fill=WHITE)
box(s, 0.78, 5.25, 1.3, 0.75, "Papan kilang", None, tsize=11, shape=MSO_SHAPE.RECTANGLE, fill=WHITE)
arrow(s, 2.1, 2.45, 2.58, 2.45, "31 sinyal", lx=1.95, ly=1.95, lw=1.0, size=9, lh=0.3)
arrow(s, 2.58, 5.6, 2.1, 5.6, "u terbatas", lx=1.95, ly=6.0, lw=1.2, size=9, lh=0.3)
for (t, y) in [("D3 Konfigurasi (H, c_s, daerah, batas, PI, rasio, hash)", 2.1), ("Log (kartu memori papan kilang, lewat D4)", 6.2)]:
    ln1 = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(7.0), I(y), I(12.0), I(y)); ln1.line.color.rgb = NAVY
    ln2 = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(7.0), I(y + 0.45), I(12.0), I(y + 0.45)); ln2.line.color.rgb = NAVY
    text(s, 7.05, y + 0.08, 4.9, 0.3, t, size=10)
arrow(s, 6.98, 2.32, 6.02, 2.45, "dibaca", lx=6.05, ly=1.95, lw=0.9, size=9, lh=0.3)
box(s, 8.3, 3.0, 4.43, 0.75, "M3.5 Pengelola mode", ["INIT, MANUAL, AUTO, BACKUP, FAULT"], size=10, tsize=12, fill=WHITE)
box(s, 8.3, 4.05, 4.43, 0.75, "M3.7 Kendali rasio FF-1/2/3", ["PI rasio pada aliran pengisi, 1 s"], size=10, tsize=12)
box(s, 8.3, 5.1, 4.43, 0.75, "M3.6 Log", ["peristiwa, mode, daerah; ringkasan 1 Hz"], size=10, tsize=12, fill=WHITE)
box(s, 11.2, 2.15, 1.5, 0.6, "Pengguna", None, tsize=11, shape=MSO_SHAPE.RECTANGLE, fill=WHITE)
arrow(s, 11.9, 2.77, 11.9, 2.98, None)
text(s, 12.0, 2.7, 1.2, 0.3, "mode", size=9)
arrow(s, 8.28, 3.37, 6.02, 4.45, "mode, perintah manual", lx=6.1, ly=3.45, lw=2.0, size=9, lh=0.3)
arrow(s, 8.28, 4.42, 6.02, 5.55, "3 setpoint rasio", lx=6.2, ly=4.6, lw=1.6, size=9, lh=0.3)
arrow(s, 6.02, 5.7, 8.28, 5.5, None)
arrow(s, 10.5, 5.87, 10.5, 6.18, None)
note(s, "DFD tingkat 2 untuk M3: penyimpan data (D3, log) digambar sebagai garis ganda, sumber dan tujuan luar sebagai persegi. "
        "Struktur tetap; yang berganti antaruji hanya parameter dari D3. CV adalah hasil seleksi SOC, bukan pilihan tangan.")

# ---------- 21. M2, M4, M5, M6 decomposition + M2 flowchart
s = F("Desain", "B300, Subbab 3.2", "Dekomposisi M2, M4, M5, M6 dan diagram alir M2", "[15], [16], [30], hardware/desain.md")
bullets(s, 0.78, 1.8, 5.6, 5.1, [
    [("M2 papan kilang: ", {'bold': True}), "M2.1 langkah model x[k+1] = f(x[k], u, d), Δt = 10 ms; M2.2 loop tekanan pc1–pc3; M2.3 skenario gangguan proses (S43–S45); M2.4 injeksi derau dan katup macet; M2.5 berkas, log, halaman ponsel; M2.6 indeks kinerja (galat tunak, lewatan, J − J*)."],
    [("M4 rantai sinyal: ", {'bold': True}), "M4.1 konversi D/A 12 bit; M4.2 penyangga op-amp; M4.3 filter RC, H(s) = 1/(1 + sRC), R = 1 kΩ, C = 10 µF, fc = 15,9 Hz; M4.4 konversi A/D 16 bit, 250 SPS, 4 kanal bergiliran; M4.5 kalibrasi 11 titik."],
    [("M5 panel: ", {'bold': True}), "M5.1 pemutus AI1–AI4; M5.2 sakelar putar bias 5 posisi (pembagi resistor tetap); M5.3 derau; M5.4 katup macet; status sakelar tampil di layar dan log."],
    [("M6 daya: ", {'bold': True}), "M6.1 masukan 19 V dan 5 V (konektor beda jenis); M6.2 distribusi 3,3 V; M6.3 sakelar utama, polyfuse 5 V, LED daya."],
    "M4 dan M6 statis: perilakunya dinyatakan oleh S07–S13 dan S30–S34, bukan diagram keadaan."], size=11)
fl = [("Mulai", MSO_SHAPE.ROUNDED_RECTANGLE), ("Muat model + D3; cek hash", MSO_SHAPE.RECTANGLE), ("Tunggu tik 10 ms", MSO_SHAPE.RECTANGLE),
      ("Baca AO1–2 dan D2", MSO_SHAPE.RECTANGLE), ("Langkah model, injeksi M5", MSO_SHAPE.RECTANGLE), ("Tulis AI1–4; tiap 100 ms kirim D1", MSO_SHAPE.RECTANGLE),
      ("Log; tombol berhenti?", MSO_SHAPE.DIAMOND)]
for i, (t, sh) in enumerate(fl):
    y = 1.8 + i * 0.68
    b = s.shapes.add_shape(sh, I(7.6), I(y), I(3.3), I(0.5)); b.fill.solid(); b.fill.fore_color.rgb = ROW if sh != MSO_SHAPE.DIAMOND else HI
    b.line.color.rgb = NAVY; tf = b.text_frame; tf.word_wrap = True; p = tf.paragraphs[0]; p.alignment = C
    r = p.add_run(); r.text = t; r.font.size = Pt(10); r.font.name = FONT; r.font.color.rgb = INK
    if i < len(fl) - 1: arrow(s, 9.25, y + 0.51, 9.25, y + 0.67, None)
yd = 1.8 + 6 * 0.68
arrow(s, 7.58, yd + 0.25, 7.2, yd + 0.25, None); arrow(s, 7.2, yd + 0.25, 7.2, 1.8 + 2 * 0.68 + 0.25, None)
arrow(s, 7.2, 1.8 + 2 * 0.68 + 0.25, 7.58, 1.8 + 2 * 0.68 + 0.25, None)
text(s, 6.6, yd - 0.3, 0.6, 0.3, "tidak", size=9, color=MUTED)
arrow(s, 10.92, yd + 0.25, 11.5, yd + 0.25, None)
box(s, 11.5, yd, 1.2, 0.5, "Selesai", None, tsize=10, fill=WHITE)
text(s, 10.95, yd - 0.05, 0.6, 0.3, "ya", size=9, color=MUTED)
text(s, 11.0, 1.8, 1.75, 1.8, ["Langkah lewat tenggat → peristiwa dicatat; 3 kali berturut-turut → FAULT"], size=9, color=MUTED)
note(s, "Dekomposisi tingkat 2 untuk semua modul, bukan hanya M3. Diagram alir M2 memakai simbol terminal, proses, keputusan. "
        "Filter RC: fc 15,9 Hz di bawah Nyquist per kanal 31 Hz (250 SPS / 4 kanal), di atas lebar pita sinyal kilang (≈ 0,2 Hz untuk τ ≥ 0,92 s).")

# ---------- 22. State diagram
s = F("Desain", "B300, Subbab 3.3", "Diagram keadaan pengelola mode (M3.5)", "[1] Tabel 8, [26], [31] Bab 14; S06, S18")
text(s, 0.78, 1.72, 11.95, 0.3, "Masukan: status validasi M3.1, tombol mode, hash, watchdog, suhu papan  ·  Keluaran: mode aktif, sumber perintah (PI, manual, tahan)", size=11, color=MUTED)
st = {"INIT": (1.4, 2.5), "MANUAL": (4.2, 2.5), "AUTO": (7.6, 2.5), "BACKUP": (7.6, 4.55), "FAULT": (4.2, 4.55)}
for k, (x, y) in st.items():
    box(s, x, y, 1.9, 0.7, k, None, tsize=14, fill=HI if k == "AUTO" else ROW, edge=RED if k == "AUTO" else NAVY, tcolor=RED if k == "AUTO" else NAVY)
o = s.shapes.add_shape(MSO_SHAPE.OVAL, I(0.85), I(2.73), I(0.25), I(0.25)); o.fill.solid(); o.fill.fore_color.rgb = NAVY; o.line.fill.background()
arrow(s, 1.1, 2.85, 1.38, 2.85, None); text(s, 0.75, 3.05, 1.0, 0.3, "nyala/reset", size=9)
arrow(s, 3.32, 2.85, 4.18, 2.85, ["konfigurasi sah,", "kalibrasi lulus"], lx=3.0, ly=1.95, lw=1.6, size=9, lh=0.5)
arrow(s, 6.12, 2.7, 7.58, 2.7, "tombol, data sah", lx=6.05, ly=2.2, lw=1.6, size=9, lh=0.45)
arrow(s, 7.58, 3.05, 6.12, 3.05, "tombol (tanpa lonjakan)", lx=5.85, ly=3.08, lw=2.0, size=9, lh=0.3)
arrow(s, 8.55, 3.22, 8.55, 4.53, ["data tidak sah", "(umur > 200 ms, CRC,", "rentang): ≤ 300 ms"], lx=8.65, ly=3.3, lw=1.9, size=9, lalign=L, lh=0.8)
arrow(s, 7.58, 4.75, 6.12, 3.2, ["data sah ≥ 2 s +", "konfirmasi → MANUAL"], lx=6.9, ly=3.5, lw=1.55, size=9, lh=0.5, lalign=L)
arrow(s, 7.58, 5.05, 6.12, 5.05, "> 10 s di BACKUP", lx=6.0, ly=5.1, lw=1.7, size=9, lh=0.3)
arrow(s, 4.6, 4.53, 2.6, 3.22, "reset", lx=2.6, ly=3.8, lw=1.0, size=9, lh=0.3)
arrow(s, 5.15, 3.22, 5.15, 4.53, None, color=GREY)
text(s, 3.55, 3.7, 1.5, 0.4, "hash, watchdog, suhu", size=9, color=MUTED, align=R)
table(s, 0.78, 5.5, 11.95, [["Keadaan", "Keluaran", "Keluar bila"],
    ["INIT", "perintah ditahan 0 %, LED kuning", "konfigurasi dan kalibrasi lulus"], ["MANUAL", "perintah dari tombol; PI melacak; data tidak sah → tetap MANUAL + alarm", "tombol mode dan data sah"],
    ["AUTO / BACKUP", "perintah PI / tahan perintah sah terakhir (≤ 10 s), LED oranye", "data tidak sah / data sah + konfirmasi"],
    ["FAULT (dari mana pun)", "perintah ke nilai aman, skenario berhenti, uji ditandai tidak sah, LED merah", "reset pengguna"]],
    [2.0, 6.6, 3.35], size=9, rowh=0.28)
note(s, "Titik awal adalah lingkaran penuh. BACKUP dibatasi 10 s lalu FAULT, karena menahan perintah terakhir tidak terbukti aman untuk waktu lama. "
        "FAULT dari keadaan mana pun bila hash berubah, kalibrasi gagal, watchdog, atau suhu papan melewati batas. Masukan sama dapat memberi keluaran beda bergantung riwayat, maka dipakai diagram keadaan.")

# ---------- 22b. Behaviour in time: one 100 ms control cycle (sequence / timing)
s = F("Desain", "B300, Subbab 3.3 (lanjutan)", "Perilaku dalam waktu: satu siklus kendali 100 ms", "[15], [16], [30] Bab 6; anggaran S05 di salindia 25")
gx, gy, sc_ = 3.0, 2.05, 0.45   # x of t = 0, top lane, inch per ms (0–20 ms ditampilkan)
lanes = [("M2 Papan kilang", "langkah model tiap 10 ms"), ("M4 Rantai sinyal", "DAC → kabel → RC → ADC"), ("Tautan RS-485", "bingkai D1 dan D2"), ("M3 Papan pengendali", "tik 100 ms"), ("M5 Panel gangguan", "kapan saja")]
lh_ = 0.72
for i, (a, b) in enumerate(lanes):
    y = gy + i * lh_
    text(s, 0.78, y + 0.08, 2.1, 0.6, [[(a, {'bold': True})], b], size=10)
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(gx), I(y + lh_ - 0.04), I(gx + 20 * sc_), I(y + lh_ - 0.04)); ln.line.color.rgb = RULE
for ms in range(0, 21, 2):
    text(s, gx + ms * sc_ - 0.25, gy - 0.3, 0.5, 0.25, f"{ms}", size=8, color=MUTED, align=C)
text(s, gx + 20 * sc_ + 0.1, gy - 0.3, 1.0, 0.25, "ms", size=8, color=MUTED)
def bar(lane, t0, t1, label, col=NAVY):
    y = gy + lane * lh_ + 0.14
    r_ = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, I(gx + t0 * sc_), I(y), I(max(0.05, (t1 - t0) * sc_)), I(0.3)); r_.fill.solid(); r_.fill.fore_color.rgb = col; r_.line.fill.background()
    text(s, gx + t0 * sc_, y + 0.31, max(1.2, (t1 - t0) * sc_ + 0.6), 0.25, label, size=8, color=INK)
for k in (0, 10, 20):
    if k < 20: bar(0, k, k + 1.0, f"langkah ≤ 1 ms (S01)" if k == 0 else "langkah")
bar(1, 0, 20, "tunda filter RC τ = 10 ms; ADC 250 SPS, 4 kanal bergiliran", BLUE)
t_ = 0.0; ev = []
for nm, d in LATB: ev.append((t_, t_ + d, nm)); t_ += d
lane_of = {0: 2, 1: 3, 2: 3, 3: 2, 4: 3, 5: 3}
short = ["D1 2,6 ms", "CRC, umur 0,5", "c = Hy, PI 5,0", "D2 1,5", "DAC 0,5", "jitter 1,0"]
for j, (a, b, nm) in enumerate(ev):
    y = gy + lane_of[j] * lh_ + 0.14
    r_ = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, I(gx + a * sc_), I(y), I((b - a) * sc_), I(0.3)); r_.fill.solid(); r_.fill.fore_color.rgb = RED if j == 2 else NAVY; r_.line.color.rgb = WHITE
    text(s, gx + a * sc_, y + 0.31 + (0.17 if j % 2 else 0), 1.3, 0.22, short[j], size=8)
arrow(s, gx + 2.6 * sc_, gy + 2 * lh_ + 0.44, gx + 2.6 * sc_, gy + 3 * lh_ + 0.12, None)
arrow(s, gx + 9.6 * sc_, gy + 3 * lh_ + 0.12, gx + 9.6 * sc_, gy + 2 * lh_ + 0.44, None)
bar(4, 4.0, 4.6, "sakelar putus/bias: efek pada sampel ADC berikutnya")
text(s, 0.78, 5.85, 11.95, 1.0, [f"Ukur sah sampai perintah keluar: {sum(d for _, d in LATB):.1f}".replace(".", ",") + f" ms dari anggaran S05 ≤ 100 ms. Setelah ±11 ms M3 menunggu tik berikut; M2 tetap melangkah tiap 10 ms.",
    "Batas umur bingkai 200 ms diperiksa tiap 10 ms: dua bingkai hilang → BACKUP ≤ 220 ms (S06 ≤ 300 ms); 10 s di BACKUP → FAULT (salindia 22)."], size=11)
note(s, "Model perilaku kedua setelah diagram keadaan: urutan kejadian dalam satu siklus 100 ms, sumbu waktu 0–20 ms. Angka dari anggaran latensi (salindia 25). "
        "Pertanyaan yang mungkin: 'Mengapa 100 ms?' Jawab: konstanta waktu terkecil loop ≈ 0,92 s, jadi pindai ≥ 9 kali per konstanta waktu.")

# ---------- 23. Board and converter selection
s = F("Desain", "B300, Subbab 3.4", "Pemilihan papan dan konverter", "[15]–[20], [29]; Lampiran C")
acb = {j: C for j in range(1, 10)}
r1 = [["Papan kilang", "S01"] + [b[0] for b in PCRIT] + ["Skor"]]
for p in PLANT:
    nm = p[0].replace(" (milik tim)", "")
    r1.append([nm, p[1]] + ([str(v) for v in p[2]] + [dec(wsum(PW, p[2]))] if p[2] else ["–"] * 7 + ["gugur"]))
r1.append(["Bobot", ""] + [dec(x) for x in PW] + ["1,00"])
table(s, 0.78, 1.78, 6.85, r1, [2.0, 1.25, 0.42, 0.42, 0.42, 0.42, 0.42, 0.42, 0.42, 0.65], size=9, rowh=0.38, hi_rows=(1,), align_cols=acb)
hdr = ["Papan pengendali"] + [b[0] for b in BCRIT] + ["Skor"]
r2 = [hdr] + [[p[0].replace(" (milik tim)", "")] + [str(v) for v in p[1]] + [dec(wsum(BW, p[1]))] for p in CTRL] + [["Bobot"] + [dec(x) for x in BW] + ["1,00"]]
table(s, 0.78, 3.85, 6.85, r2, [3.0, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.6], size=9, rowh=0.33, hi_rows=(1,), align_cols=acb)
text(s, 0.78, 5.6, 6.85, 1.4, ["S01 = cadangan waktu hitung, syarat gugur; Jetson bersyarat sampai diukur di PoC, Pi 3B dipakai hanya bila lulus S01. B0 kesetiaan model; B1 waktu; B2 daya; B3 nyala; B4 berkas dan ponsel; B5 I/O; B6 ukuran.",
    "B2, B3, B6 dari angka: " + "; ".join(BRUBRIC.values()) + ". Bobot dari baris spesifikasi tiap kriteria (Lampiran B). B0 dipotong setengah: Jetson tetap teratas. Skala 1–5 untuk B0, B1, B4, B5 sama dengan salindia 17."], size=9, color=MUTED)
text(s, 7.9, 1.75, 4.83, 0.3, "Konverter terhadap S07 dan S08 (TA)", size=13, bold=True, color=NAVY)
table(s, 7.9, 2.07, 4.83, [["Pilihan", "Lembar data", "Hasil"]] + [list(c) for c in CONV], [1.45, 2.4, 0.98], size=9, rowh=0.44, hi_rows=(3, 6))
text(s, 7.9, 5.25, 4.83, 1.7, [[("Terpilih: ", {'bold': True, 'color': RED}), "Jetson Orin Nano Super (kilang, bersyarat S01), ESP32-DevKitC V4 (pengendali), ADC 16 bit ADS1115 di sisi penerima, DAC 12 bit MCP4728 di sisi pengirim. Galat sisa setelah kalibrasi adalah salah satu efek yang diukur alat uji."]], size=11)
note(s, "Papan yang gugur syarat tidak diberi skor. Skor daya, nyala, dan ukuran dihitung dari angka lembar data dengan rubrik tertulis; waktu nyala papan kilang masih asumsi. "
        "Alternatif konverter: ADC 12 bit gagal resolusi, DAC PWM hampir, DAC 8 bit gagal.")

# ---------- 24. Design verification: budgets
s = F("Desain", "B300, Subbab 3.5", "Verifikasi desain: anggaran galat dan waktu", "[15], [16], [30], [31] Bab 8; perhitungan tim")
eb = ERRB; tot_d = sum(e[2] for e in eb[:-1]); tot = sum(e[2] for e in eb)
rows = [["Sumber galat (saluran ukur, rentang 3,0 V)", "Dasar", "mV"]] + [[a, b, dec(c)] for a, b, c in eb] + \
       [["Jumlah terburuk (desain / dengan multimeter)", f"{dec(tot_d/30, 3)} % / {dec(tot/30, 2)} % rentang", f"{dec(tot_d)} / {dec(tot)}"]]
table(s, 0.78, 1.78, 7.1, rows, [3.6, 2.6, 0.9], size=9, rowh=0.32, hi_rows=(len(rows) - 1,), align_cols={2: R})
text(s, 0.78, 5.1, 7.1, 1.9, ["S07 TA ≤ 1 % = 30 mV: lulus dengan cadangan 8×. S07 Ideal ≤ 0,1 % = 3 mV: desain 2,0 mV memenuhi, tetapi multimeter 4½ digit tidak cukup untuk membuktikannya (perlu 6½ digit).",
    "Tanpa kalibrasi: galat penguatan DAC ±1,25 % (37,5 mV) + ofset 20 mV [16] gagal S07; kalibrasi 11 titik saat nyala wajib (M4.5)."], size=10)
lt = sum(x[1] for x in LATB)
table(s, 8.15, 1.78, 4.58, [["Latensi S05 (bingkai sah → perintah)", "ms"]] + [[a, dec(b, 1)] for a, b in LATB] + [["Jumlah (TA ≤ 100 ms)", dec(lt, 1)]],
      [3.7, 0.88], size=9, rowh=0.3, hi_rows=(len(LATB) + 1,), align_cols={1: R})
text(s, 8.15, 4.35, 4.58, 2.6, ["Pindai dipicu bingkai D1 yang tiba tiap 100 ms, jadi data tidak menunggu satu pindai penuh.",
    "S06: umur 200 ms diperiksa tiap 10 ms → BACKUP ≤ 220 ms (TA ≤ 300 ms).",
    "Filter: τ = RC = 10 ms; ADC 250 SPS, 4 kanal → 62,5 S/s per kanal; rerata 6 sampel → 10 Hz.",
    "Konflik spesifikasi: S01 butuh mode daya tinggi papan kilang (25 W), S30 Ideal ≤ 20 W; mode 15 W dipakai hanya bila S01 tetap lulus (diputuskan di PoC)."], size=10)
note(s, "Anggaran dihitung dari lembar data; nilai berlabel asumsi diukur di PoC. Ketidakpastian alat ukur ikut dihitung. "
        "Pertanyaan: 'ADC 16 bit kenapa resolusi hanya 11 bit?' Langkahnya dibatasi DAC 12 bit pada rentang 3,0 V.")

# ---------- 25. Signal list and interfaces
s = F("Desain", "B300, Subbab 3.6", "Daftar sinyal dan antarmuka", "[9], [10], [17], [20], [30]; Lampiran K")
rows = [["Kode", "Sinyal", "Arah", "Rentang", "Laju"]] + [[a, b, c.replace("pengendali", "kendali"), e, f] for a, b, c, d, e, f, g in SIGNALS]
table(s, 0.78, 1.78, 7.9, rows, [0.5, 3.1, 1.4, 2.1, 0.8], size=9, rowh=0.33, bold_cols=(0,))
text(s, 8.95, 1.78, 3.78, 0.3, "Antarmuka lain", size=13, bold=True, color=NAVY)
bullets(s, 8.95, 2.12, 3.78, 4.9, [
    "Bingkai: " + FRAME[0], FRAME[1], FRAME[2],
    "M6 → M2: 19 V ≤ 25 W (konektor barel); M6 → M3: 5 V ≤ 1,3 W (USB); tidak dapat tertukar",
    "Tombol → M2/M3: biner, debounce 20 ms [ASUMSI]; layar OLED I2C, ≤ 1 s (S24)",
    "Analog: 6 sinyal + 6 kawat balik pada satu konektor; RS-485 pada konektor terpisah",
    "M2 → antarmuka jarak jauh: Wi-Fi, halaman hanya-baca dengan sandi, tren 1 Hz, unduh log",
    "Pin: Jetson header 40 pin (I2C 3/5, UART 8/10); ESP32 GPIO21/22, 17/16 [pinmux dipastikan B400]"], size=9, spacing=3)
text(s, 0.78, 6.3, 7.9, 0.7, "Empat sinyal analog dipilih dari harga bayangan tertinggi di v10: T_LNG 242,1 USD/jam per K, tekanan buang PR 218,3 per bar, superheat SR 27,9 per K, motor LR (batas aktif). Sinyal lain lewat RS-485.", size=10, color=MUTED)
note(s, "Daftar sinyal lengkap dan format bingkai. ICD rinci (urutan medan, polinomial CRC, batas waktu) di Lampiran K. Data hidup pada panah; kotak adalah sistem.")

# ---------- 26. Power, thermal, size, mass, enclosure
s = F("Desain", "B300, Subbab 3.7", "Daya, termal, ukuran, massa, dan kotak", "[15]–[17], [20], [29], [30] Bab 5, [33]")
t1 = sum(p[1] for p in POWER); t2 = sum(p[2] for p in POWER)
rows = [["Bagian", "Rel", "Tipikal", "Maks."]] + [[a, r, pw(b), pw(c)] for a, b, c, r, d in POWER] + [["Total di masukan DC (S30 TA ≤ 30 W)", "", dec(t1, 1) + " W", dec(t2, 1) + " W"]]
table(s, 0.78, 1.78, 6.2, rows, [3.6, 0.7, 0.95, 0.95], size=10, rowh=0.33, hi_rows=(len(rows) - 1,), align_cols={2: R, 3: R})
text(s, 0.78, 5.2, 6.2, 1.8, [f"Ukuran 250 × 190 × 80 mm (S31 TA ≤ 350 × 250 × 120); massa ≈ {dec(sum(m for _, m in MASS)/1000, 2)} kg (S32 ≤ 2,5 kg): portabel, satu orang.",
    "Catu: adaptor 19 V 45 W bawaan papan kilang (beban 56 %) + adaptor 5 V 2 A (beban 12 %). Daya diukur sebagai jumlah V × I di kedua masukan DC.",
    "Kotak ABS 3 mm (antena Wi-Fi tetap bekerja), IP20 [33], kelas proteksi III [27]."], size=10)
text(s, 7.3, 1.78, 5.43, 0.3, "Termal (beban panas = daya listrik)", size=13, bold=True, color=NAVY)
table(s, 7.3, 2.12, 5.43, [["Besaran", "Nilai"], ["Luas permukaan kotak", "0,165 m²"], ["Rapat daya maks.", "158 W/m²"],
    ["Kotak tertutup: kenaikan udara dalam", "≈ +29 K → gagal S36"], ["Aliran udara untuk ΔT 10 K, Bandung", "≥ 8,6 m³/jam"],
    ["Ventilasi", "masuk bawah, keluar atas, ≈ 35 cm² tiap sisi (lubang Ø 5 mm)"]], [2.6, 2.83], size=10, rowh=0.36)
text(s, 7.3, 4.45, 5.43, 2.5, ["Tata letak: papan kilang di sisi keluar udara (atas); PCB ADC/DAC di sisi masuk, ≥ 20 mm dari pendingin papan kilang; ≥ 15 mm bebas di atas kipas; kabel di luar jalur udara; kaki ≥ 10 mm.",
    "Suhu papan kilang direkam 1 Hz; melewati batas atau penurunan frekuensi → FAULT (salindia 22). " + ("Perhitungan dan gambar kotak di Lampiran H (salindia 51–52)." if DRAFT >= 23 else "Perhitungan di Lampiran H.")], size=10)
note(s, "Daya tipikal 10,6 W, maksimum 26,2 W, di bawah 30 W. Kotak tertutup terlalu panas, jadi ventilasi bawah ke atas. "
        "Pertanyaan: 'Portabel?' Ya, ≈ 1,1 kg, dua adaptor.")

# ---------- 27. BOM
s = F("Desain", "B300, Subbab 3.8", "Daftar bahan dan biaya", "[22]–[24], harga lain [ASUMSI]; BOM lengkap di hardware/bom.csv")
rows = [["Butir", "Kategori", "Jml", "Harga satuan", "Subtotal", "Waktu tunggu", "Sumber"]]
own = [b for b in BOM if not b[3] and b[6] == "unit"] if any((not b[3]) for b in BOM) else []
if own:
    rows.append(["Milik tim: ESP32-DevKitC V4 (pengendali), Jetson Orin Nano Super (kilang), adaptor 19 V 45 W", "Elektronik, daya", str(sum(b[2] for b in own)), "Rp0", "Rp0", "ada", "nilai ganti dicatat di salindia 30 [20], [23], [29]"])
for a, cat, q, p, src, lead, u in BOM:
    if own and (a, cat, q, p, src, lead, u) in own: continue
    rows.append([a, cat, str(q), rp(p) if p else "Rp0", rp(q * p) if p else "Rp0", lead, src])
rows += [["Total kas", "", "", "", rp(TOT), "", f"sisa {rp(CASH_CAP - TOT)} dari {rp(CASH_CAP)}"]]
table(s, 0.78, 1.7, 11.95, rows, [4.1, 0.95, 0.4, 1.1, 1.1, 1.15, 3.15], size=8, rowh=0.22, hi_rows=(len(rows) - 1,), align_cols={2: C, 3: R, 4: R})
text(s, 0.78, 6.1, 11.95, 0.3, f"Total kas = subtotal {rp(SUB)} + dana tak terduga {int(CONTINGENCY*100)} % {rp(CONT)} (komponen gagal, ongkos kirim) [ASUMSI]. Harga [ASUMSI] = perkiraan tim; toko dan tanggal dicatat saat pesan (WBS 3.3).", size=9, color=MUTED)
wi = TOT + 200000 + round(200000 * CONTINGENCY)
text(s, 0.78, 6.4, 11.95, 0.5, f"Bila harga ADC + DAC naik 2×: total {rp(wi)}, melewati batas; mitigasi: penganalisis logika dipinjam dari lab dan ESP32 cadangan ditunda (−Rp171.500). Harga PCB 2×: total {rp(TOT + 264000)}; mitigasi: satu PCB gabungan M4/M5. PCB dikirim 4 minggu, bukan 2: float jalur kritis habis (salindia 34–35). Pemasok kedua ADC/DAC: distributor modul resmi [ASUMSI].", size=9, color=MUTED)
note(s, "Kas dihitung dengan subtotal dan dana tak terduga 10 %. Papan milik tim Rp0 di kas, tetapi nilai gantinya dicatat untuk biaya per unit (salindia 30). "
        "Harga berlabel asumsi diperiksa saat memesan.")

# ---------- 28. Safety, reliability, standards
s = F("Desain", "B300, Subbab 4.1", "Keselamatan, keandalan, dan standar", "[27], [30], [31] Bab 14, [33]; DFMEA di Lampiran G")
cols = [("Keselamatan", ["Di dalam kotak hanya 19 V, 5 V, 3,3 V DC; adaptor bersertifikat di luar kotak", "Konektor 19 V dan 5 V beda jenis; polyfuse 5 V; sakelar dan LED daya",
          "Kipas di dalam kotak, tidak terjangkau jari; label \u201cmatikan catu sebelum membuka\u201d", "Perakitan di meja anti-statik; titik uji tersembunyi", "Tanpa isolasi galvanik antarpapan, sengaja: satu catu ELV, satu titik tanah"]),
        ("Keandalan", ["Kegagalan = nilai di luar spesifikasi, reset atau FAULT tak terencana", "Titik lemah: kipas papan kilang, kartu memori, konektor analog, adaptor",
          "Uji rendam 24 jam sebelum verifikasi; S29 ≥ 8 jam adalah demonstrasi, bukan bukti statistik", "DFMEA 8 mode gagal; tindakan untuk S ≥ 8 meski RPN rendah",
          "Blok keandalan seri M2–M3–M4–M6, tanpa redundansi; ESP32 cadangan adalah suku cadang servis",
          "Derating ≤ 50 % rating tegangan dan daya; kipas dan kartu memori diperiksa tiap 100 jam operasi [ASUMSI]"]),
        ("Standar dan hukum", ["IEC 61140 (ELV, kelas III) dan IEC 60529 (IP20): acuan, tidak disertifikasi", "RS-485 (TIA/EIA-485-A), I2C (NXP UM10204), IEEE 802.11",
          "Data kilang dari pustaka publik dan model tim; topologi dari P&ID yang digambar ulang dengan izin pembimbing industri, tanpa data operasi", "Hasil alat uji tidak bersertifikat dan bukan dasar keputusan operasi",
          "Etika pelaporan: nilai tanpa sumber berlabel [ASUMSI]; yang belum diukur ditulis belum diukur"])]
for k, (h, items) in enumerate(cols):
    x = 0.78 + k * 4.05
    box(s, x, 1.85, 3.85, 0.5, h, None, tsize=13)
    bullets(s, x + 0.05, 2.5, 3.75, 4.4, items, size=10)
note(s, "K3L dan keandalan. Standar dipakai sebagai acuan batas, bukan target sertifikasi; alat prototipe tidak mengikuti spesifikasi industri (catatan 17 Des.).")

# ---------- 29. Economics and production
s = F("Desain", "B300, Subbab 4.2", "Ekonomi dan kemudahan produksi", "[1], [22]–[24], [31] Bab 13, 16; Lampiran J")
hrs = sum(w[3] * w[6] * 15 for w in WBS if w[3])
REUSE = sum(q * p for a, _, q, p, _, _, u in BOM if u == "unit" and not a.startswith(("PCB", "Op-amp")))
cols = [("Biaya", [f"NRE (sekali): {hrs} jam-orang × Rp50.000 (tarif bayangan B100) = {rp(hrs*50000)}; kas {rp(TOT)}",
          f"Biaya produk per unit (salinan): komponen {rp(UNIT)} + nilai ganti papan Rp4.000.000 [1] + rakit 4 jam × Rp50.000 = {rp(UNIT + 4000000 + 200000)}",
          "Tidak langsung: ruang lab, listrik, alat ukur ditanggung lab Prodi (Rp0 kas) [ASUMSI]",
          "Harga jual, BEP, dan NPV tidak dihitung: satu unit instrumen riset, tidak dijual",
          "Biaya 2 tahun pakai: listrik 30 W × 8 jam × 100 hari = 24 kWh ≈ Rp35.000; ganti kartu memori dan kipas ≈ Rp150.000 [ASUMSI]",
          "Tanpa biaya instalasi lapangan: dipasang di meja lab (S28)"]),
        ("Model pemakaian", ["Satu unit per laboratorium riset kendali; rancangan terbuka (BOM + berkas)", "B2B bila dikembangkan: alat atau layanan uji struktur kendali",
          "Alternatif setara: rig HIL komersial atau PLC + simulator FAT, di luar batas kas"]),
        ("Kemudahan produksi", ["Modul siap pakai di soket header; tanpa solder ulang saat ganti modul", "2 PCB dua lapis, bidang tanah di lapisan bawah; aturan tata letak EMC (Lampiran H)",
          "Urutan rakit: dudukan → papan → kabel → panel → catu → kalibrasi", "Akhir pakai: modul dilepas dan dipakai ulang; PCB ke limbah elektronik kampus",
          f"Dapat dipakai ulang: {round(100 * REUSE / UNIT)} % nilai komponen kas berupa modul yang dilepas tanpa solder",
          "Satu unit: PCB pabrik dengan DRC pemasok; FR-4 1,6 mm, tembaga 1 oz, solder bebas timbal; templat bor pelat depan dengan datum X–Y",
          "Pelepas tegangan kabel; uji 100 siklus konektor dan tombol [ASUMSI]"])]
for k, (h, items) in enumerate(cols):
    x = 0.78 + k * 4.05
    box(s, x, 1.85, 3.85, 0.5, h, None, tsize=13)
    bullets(s, x + 0.05, 2.5, 3.75, 4.4, items, size=10)
note(s, "Biaya dibagi NRE (sekali) dan biaya per unit. Tidak ada klaim penghematan kilang di sini; dampak dibahas di salindia 38 sebagai diskusi.")

# ---------- 30. Proof of concept
s = F("Desain", "B300, Subbab 4.3", "Bukti konsep (PoC): rencana dan status", "[3], [20], [24]; WBS 2.1–2.3")
table(s, 0.78, 1.78, 11.95, [["Yang dibuktikan", "Susunan uji", "Kriteria lulus", "Kapan", "Status 20 Des."],
    ["Demonstrasi fungsi ujung-ke-ujung: 1 loop tertutup (T_LNG)", "papan kilang → DAC → kabel → ADC → papan pengendali → perintah → papan kilang", "loop berjalan 10 menit; kabel dicabut → BACKUP lalu FAULT; log terunduh", "W1", "belum diukur"],
    ["Model dinamik di papan kilang (S01)", "langkah 10 ms, pin TP1 + penganalisis logika", "waktu hitung ≤ 10 % langkah pada beban penuh", "L2–L4", "belum diukur"],
    ["Rantai sinyal 1 kanal (S07, S08)", "DAC → penyangga → kabel 1 m → RC → ADC; multimeter, 11 titik", "galat ≤ 1 % rentang setelah kalibrasi", "L2–L3", "belum diukur"],
    ["Tautan RS-485, bingkai D1 (S05, S12)", "2 transceiver, log 1 jam", "bingkai rusak ≤ 0,1 %; D1 ≈ 2,6 ms", "L4", "belum diukur"],
    ["Waktu nyala papan kilang (S23)", "stopwatch, 10 kali", "≤ 120 s", "L2", "belum diukur"]],
    [3.0, 3.6, 2.6, 0.85, 1.9], size=10, rowh=0.5, bold_cols=(0,), hi_rows=(1,))
text(s, 0.78, 5.0, 11.95, 1.9, ["PoC mengutamakan demonstrasi fungsi sistem: baris pertama menunjukkan alat uji bekerja sebagai satu sistem; baris lain mengukur syaratnya.",
    "Hasil yang sudah ada adalah perhitungan desain (salindia 25) dan angka model v10 (Lampiran A), bukan hasil prototipe.",
    "Pilihan papan kilang bersyarat sampai PoC: bila S01 gagal, model diprofilkan dan direduksi, lalu S37–S39 diperiksa ulang; Pi 3B dipakai hanya bila lulus.",
    "PCB tidak dipesan sebelum PoC rantai sinyal lulus (WBS 3.1 bergantung pada 2.2)."], size=11)
note(s, "Kami belum punya hasil prototipe, dan kami tidak menulisnya seolah ada. PoC dijadwalkan di libur semester, sebelum PCB dipesan.")
