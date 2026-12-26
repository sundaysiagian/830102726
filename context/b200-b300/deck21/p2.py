# ---------- 16. Level 0
s = F("Desain", "B300, Subbab 2.1", "Diagram level 0", "[3], [7], spesifikasi S01–S45")
diag_l0(s)

# ---------- 17. Architecture alternatives
s = F("Desain", "B300, Subbab 2.2", "Alternatif arsitektur dan pilihan akhir", "[1], [4] subbab 3.3.6, [8], [31] Bab 7; Lampiran B–D")
rows = [["Alt.", "Arsitektur", "G1", "G2", "G3"] + [c[0] for c in CRIT] + ["Skor"]]
hi = None
for a in ARCH:
    ok = all(a[2])
    gate = "gugur " + "/".join(g[0] for g, p in zip(GATES, a[2]) if not p) if not ok else dec(wsum(W, a[3]))
    rows.append([a[0], a[1]] + ["✓" if g else "✗" for g in a[2]] + ([str(v) for v in a[3]] if ok else ["–"] * 6) + [gate])
    if a[0] == "A3": hi = len(rows) - 1
rows.append(["", "Bobot (AHP kebutuhan B100 × baris spesifikasi)", "", "", ""] + [dec(x, 2) for x in W] + ["1,00"])
ac = {j: C for j in range(2, 12)}
table(s, 0.78, 1.78, 11.95, rows, [0.5, 4.2, 0.42, 0.42, 0.42, 0.62, 0.62, 0.62, 0.62, 0.62, 0.62, 1.25], size=11, rowh=0.4, hi_rows=(hi,), align_cols=ac)
text(s, 0.78, 4.75, 5.9, 2.2, ["Metode: matriks keputusan berbobot. Syarat gugur (G) diperiksa lebih dulu; alternatif yang gugur tidak diberi skor.",
     "G1 bukan perangkat lunak murni di PC; G2 anggaran tunai ≤ Rp1,5 juta; G3 berjalan tanpa laptop.",
     "K1 efek sinyal fisik; K2 ketepatan waktu; K3 akurasi model; K4 operasi mandiri; K5 aspek fisik; K6 kinerja kendali.",
     "Skala: " + RUBRIC + "."], size=11, color=MUTED)
v = list(W); v[0] *= 0.5; t_ = sum(v); v = [x / t_ for x in v]
a3h = wsum(v, ARCH[2][3]); a5h = wsum(v, ARCH[4][3])
text(s, 6.95, 4.75, 5.78, 2.2, [[("Terpilih A3. ", {'bold': True, 'color': OK}),
     "A3 mendapat skor tertinggi (" + dec(wsum(W, ARCH[2][3])) + "), di atas A5 dengan link digital saja (" + dec(wsum(W, ARCH[4][3])) + ") dan A2 dengan satu board (" + dec(wsum(W, ARCH[1][3])) + "). A1 gugur di G1 dan G3. A4 (PLC industri) gugur di G2 walaupun paling realistis."],
     f"Pada analisis sensitivitas, A3 tetap teratas walaupun tiap bobot diubah ±20%. Bila bobot K1 dipotong setengah, A3 mendapat {dec(a3h)} dan A5 {dec(a5h)}; tanpa K1, keduanya 4,00. Jadi, keunggulan A3 atas A5 seluruhnya datang dari efek sinyal analog fisik, dan efek itulah yang ingin diukur alat ini."], size=11)
note(s, "Bobotnya tidak kami pilih sesuka hati. Bobot kebutuhan dari AHP di B100 (CR 0,002) dibagi ke tiap kriteria sesuai baris spesifikasi yang dicakupnya (HoQ, Lampiran B). "
        "Bobot ditetapkan sebelum alternatif dinilai. A1 dan A4 gugur syarat, jadi tidak diberi skor. Asal-usul alternatif (SCAMPER), morfologi, serta kelebihan dan kekurangannya ada di Lampiran C.")

# ---------- 18. Level 1
s = F("Desain", "B300, Subbab 2.3", "Diagram level 1", "[9], [15], [16], [30] Bab 6")
diag_l1(s)

# ---------- 19. Functional requirements per module + HW/SW partition
s = F("Desain", "B300, Subbab 3.1 (Tabel 3)", "Kebutuhan fungsional tiap modul", "[7], [31] Bab 6")
table(s, 0.78, 1.78, 11.95, [["Modul", "Fungsi", "Masukan", "Luaran"],
    ["M1 Enclosure", "Wadah, panel depan, ventilasi, label \u201cKonsep, bukan data kilang\u201d", "modul M2–M6", "alat siap pakai di meja lab (S31, S32, S36)"],
    ["M2 Board kilang", "Model dinamik Δt 50 ms (M2.1); loop tekanan pc1–pc3 (M2.2); skenario gangguan proses (M2.3); injeksi noise dan valve macet (M2.4); file, log, dashboard ponsel (M2.5); indeks kinerja J − J*, overshoot, steady-state error (M2.6)",
     "AO1–AO2, D2, D4, D3 file, tombol menu, sakelar M5", "AI1–AI4 (lewat DAC), D1, D3, log, status"],
    ["M3 Board pengendali", "Validasi dan kalibrasi (M3.1); c = Hy tiap 1 s (M3.2); 5 loop PI + selektor tiap 100 ms (M3.3); pembatas dan back-off (M3.4); pengelola mode (M3.5); log (M3.6); kendali rasio FF-1/2/3 (M3.7)",
     "AI1–AI4 (lewat ADC), D1, D3, tombol", "AO1–AO2 (lewat DAC), D2, D4, layar dan LED"],
    ["M4 Rantai sinyal", "DAC 12 bit → buffer → kabel twisted pair 1 m → filter RC 1 kΩ, 10 µF, fc ≈ 16 Hz → ADC 16 bit, 250 sampel/s", "nilai digital dari board pengirim", "nilai terbaca di board penerima, dengan error fisik"],
    ["M5 Panel gangguan", "4 sakelar putus AI1–AI4, bias 5 posisi ±5% rentang, sakelar noise, valve macet, UART putus", "setelan pengguna", "gangguan sinyal; posisi sakelar tercatat di log (S19–S21)"],
    ["M6 Daya", "Adaptor 19 V 45 W untuk board kilang, adaptor 5 V 2 A untuk sisi pengendali, polyfuse, sakelar utama", "listrik dari 2 adaptor di luar enclosure", "19 V, 5 V, 3,3 V DC (S30, S33, S34)"]],
    [1.75, 5.6, 2.3, 2.3], size=10, rowh=0.5, bold_cols=(0,))
text(s, 0.78, 6.0, 11.95, 0.9, [[("Pembagian loop. ", {'bold': True}), "Loop tekanan pc1–pc3 (konstanta waktu τ 0,92–1,19 s) dijalankan board kilang sebagai bagian lapangan, seperti pengendali lokal di kilang. Board pengendali menutup lima loop suhu (superheat sh1–sh4 dan T_LNG), lapisan SOC, selektor, dan kendali rasio."]], size=11)
note(s, "Tiap modul punya masukan, keluaran, fungsi, fungsi dasar dari B100 (F1 penyesuaian operasi, F2 pembatasan, F3 pembaruan perintah, F4 status dan mode, F5 perekaman), dan spesifikasi target. Soal pembagian HW/SW: semua yang analog dikerjakan perangkat keras, karena justru efek analog itulah yang mau diukur.")

# ---------- 20. M3 DFD level 2
s = F("Desain", "B300, Subbab 3.1", "DFD level 2: board pengendali (M3)", "[9], [12], [13], [26]")
text(s, 0.78, 1.72, 11.95, 0.3, "Masukan: 31 sinyal ukur, D3, tombol mode  ·  Keluaran: ≈ 16 setpoint (sudah dibatasi), 3 setpoint rasio, D4 log  ·  Fungsi: lihat diagram", size=11, color=MUTED)
chain = [("M3.1 Terima data dan validasi", "cek CRC, nomor urut, umur > 200 ms, rentang; kalibrasi", 2.1), ("M3.2 c = Hy", "H sesuai daerah operasi R1/R2, tiap 1 s", 3.15),
         ("M3.3 PI + selektor", "5 loop, 100 ms; anti-windup; batas kapasitas", 4.2), ("M3.4 Pembatas dan back-off", "batas mutlak; laju perubahan ≤ 1% rentang/s", 5.25)]
for t, b, y in chain: box(s, 2.6, y, 3.4, 0.7, t, [b], size=10, tsize=12)
labs = ["y: 17 pengukuran", "c: 4 nilai (R1) atau 3 (R2)", "u: ≈ 16 setpoint"]
for i in range(3):
    y1 = chain[i][2] + 0.72; y2 = chain[i + 1][2] - 0.02
    arrow(s, 4.3, y1, 4.3, y2, None)
    text(s, 4.4, y1 - 0.02, 2.4, 0.35, labs[i], size=10, anchor=MSO_ANCHOR.MIDDLE)
box(s, 0.78, 2.1, 1.3, 0.75, "Board kilang", None, tsize=11, shape=MSO_SHAPE.RECTANGLE, fill=WHITE)
box(s, 0.78, 5.25, 1.3, 0.75, "Board kilang", None, tsize=11, shape=MSO_SHAPE.RECTANGLE, fill=WHITE)
arrow(s, 2.1, 2.45, 2.58, 2.45, "31 sinyal", lx=1.95, ly=1.95, lw=1.0, size=9, lh=0.3)
arrow(s, 2.58, 5.6, 2.1, 5.6, "u terbatas", lx=1.95, ly=6.0, lw=1.2, size=9, lh=0.3)
for (t, y) in [("D3 Konfigurasi (H, c_s, daerah, batas, PI, rasio, hash)", 2.1), ("Log (kartu memori board kilang, lewat D4)", 6.2)]:
    ln1 = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(7.0), I(y), I(12.0), I(y)); ln1.line.color.rgb = NAVY
    ln2 = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(7.0), I(y + 0.45), I(12.0), I(y + 0.45)); ln2.line.color.rgb = NAVY
    text(s, 7.05, y + 0.08, 4.9, 0.3, t, size=10)
arrow(s, 6.98, 2.32, 6.02, 2.45, "dibaca", lx=6.05, ly=1.95, lw=0.9, size=9, lh=0.3)
box(s, 8.3, 3.0, 4.43, 0.75, "M3.5 Pengelola mode", ["INIT, MANUAL, AUTO, BACKUP, FAULT"], size=10, tsize=12, fill=WHITE)
box(s, 8.3, 4.05, 4.43, 0.75, "M3.7 Kendali rasio FF-1/2/3", ["PI rasio pada aliran make-up refrigeran, 1 s"], size=10, tsize=12)
box(s, 8.3, 5.1, 4.43, 0.75, "M3.6 Log", ["peristiwa, mode, daerah; ringkasan 1 Hz"], size=10, tsize=12, fill=WHITE)
box(s, 11.2, 2.15, 1.5, 0.6, "Pengguna", None, tsize=11, shape=MSO_SHAPE.RECTANGLE, fill=WHITE)
arrow(s, 11.9, 2.77, 11.9, 2.98, None)
text(s, 12.0, 2.7, 1.2, 0.3, "mode", size=9)
arrow(s, 8.28, 3.37, 6.02, 4.45, "mode, perintah manual", lx=6.1, ly=3.45, lw=2.0, size=9, lh=0.3)
arrow(s, 8.28, 4.42, 6.02, 5.55, "3 setpoint rasio", lx=6.2, ly=4.6, lw=1.6, size=9, lh=0.3)
arrow(s, 6.02, 5.7, 8.28, 5.5, None)
arrow(s, 10.5, 5.87, 10.5, 6.18, None)
note(s, "DFD level 2 untuk M3. Penyimpan data (D3 dan log) digambar sebagai garis ganda; sumber dan tujuan di luar M3 digambar sebagai persegi. "
        "Strukturnya tetap; dari satu uji ke uji berikutnya, yang berganti hanya parameter dari D3. CV ditentukan lewat seleksi SOC, tidak dipilih manual.")

# ---------- 21. M2, M4, M5, M6 decomposition + M2 flowchart
s = F("Desain", "B300, Subbab 3.2", "Dekomposisi M2, M4, M5, M6 dan diagram alir M2", "[15], [16], [30], hardware/desain.md")
bullets(s, 0.78, 1.8, 5.6, 5.1, [
    [("M2 board kilang: ", {'bold': True}), "M2.1 perhitungan model x[k+1] = f(x[k], u, d), Δt = 50 ms; M2.2 loop tekanan pc1–pc3; M2.3 skenario gangguan proses (S43–S45); M2.4 injeksi noise dan valve macet; M2.5 file, log, dashboard web di ponsel; M2.6 indeks kinerja (steady-state error, overshoot, J − J*)."],
    [("M4 rantai sinyal: ", {'bold': True}), "M4.1 konversi D/A 12 bit; M4.2 buffer op-amp; M4.3 filter RC, H(s) = 1/(1 + sRC), R = 1 kΩ, C = 10 µF, fc = 15,9 Hz; M4.4 konversi A/D 16 bit, 250 SPS, 4 kanal bergiliran; M4.5 kalibrasi 11 titik."],
    [("M5 panel gangguan: ", {'bold': True}), "M5.1 sakelar pemutus AI1–AI4; M5.2 sakelar putar bias 5 posisi (pembagi tegangan resistor tetap); M5.3 noise; M5.4 valve macet; posisi sakelar tampil di layar dan tercatat di log."],
    [("M6 daya: ", {'bold': True}), "M6.1 masukan 19 V dan 5 V (konektor beda jenis); M6.2 distribusi 3,3 V; M6.3 sakelar utama, polyfuse 5 V, LED daya."],
    "M4 dan M6 tidak punya mode atau logika keadaan, jadi perilakunya cukup dinyatakan lewat S07–S13 dan S30–S34, tanpa state diagram."], size=11)
fl = [("Mulai", MSO_SHAPE.ROUNDED_RECTANGLE), ("Muat model + D3; cek hash", MSO_SHAPE.RECTANGLE), ("Tunggu tick 50 ms", MSO_SHAPE.RECTANGLE),
      ("Baca AO1–2 dan D2", MSO_SHAPE.RECTANGLE), ("Hitung model, injeksi M5", MSO_SHAPE.RECTANGLE), ("Tulis AI1–4; tiap 100 ms kirim D1", MSO_SHAPE.RECTANGLE),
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
text(s, 11.0, 1.8, 1.75, 1.8, ["Perhitungan melewati tenggat 50 ms → kejadian dicatat; 3 kali berturut-turut → FAULT"], size=9, color=MUTED)
note(s, "Dekomposisi level 2 dibuat untuk semua modul, tidak hanya M3. Diagram alir M2 memakai simbol terminal, proses, dan keputusan. "
        "Filter RC: fc 15,9 Hz berada di bawah frekuensi Nyquist per kanal, 31 Hz (250 SPS dibagi 4 kanal), dan di atas lebar pita sinyal kilang (≈ 0,2 Hz untuk τ ≥ 0,92 s).")

# ---------- 22. State diagram
s = F("Desain", "B300, Subbab 3.2", "State diagram pengelola mode (M3.5)", "[1] Tabel 8, [26], [31] Bab 14; S06, S18")
st = {"INIT": (1.4, 2.5), "MANUAL": (4.2, 2.5), "AUTO": (7.6, 2.5), "BACKUP": (7.6, 4.55), "FAULT": (4.2, 4.55)}
for k, (x, y) in st.items():
    box(s, x, y, 1.9, 0.7, k, None, tsize=14, fill=HI if k == "AUTO" else ROW, edge=RED if k == "AUTO" else NAVY, tcolor=RED if k == "AUTO" else NAVY)
o = s.shapes.add_shape(MSO_SHAPE.OVAL, I(0.85), I(2.73), I(0.25), I(0.25)); o.fill.solid(); o.fill.fore_color.rgb = NAVY; o.line.fill.background()
arrow(s, 1.1, 2.85, 1.38, 2.85, None); text(s, 0.75, 3.05, 1.0, 0.3, "nyala/reset", size=9)
arrow(s, 3.32, 2.85, 4.18, 2.85, ["konfigurasi valid,", "kalibrasi lulus"], lx=3.0, ly=1.95, lw=1.6, size=9, lh=0.5)
arrow(s, 6.12, 2.7, 7.58, 2.7, "tombol, data valid", lx=6.05, ly=2.2, lw=1.6, size=9, lh=0.45)
arrow(s, 7.58, 3.05, 6.12, 3.05, "tombol (bumpless)", lx=5.85, ly=3.08, lw=2.0, size=9, lh=0.3)
arrow(s, 8.55, 3.22, 8.55, 4.53, ["data tidak valid", "(umur > 200 ms, CRC,", "rentang): ≤ 300 ms"], lx=8.65, ly=3.3, lw=1.9, size=9, lalign=L, lh=0.8)
arrow(s, 7.58, 4.75, 6.12, 3.2, ["data valid ≥ 2 s +", "konfirmasi → MANUAL"], lx=6.9, ly=3.5, lw=1.55, size=9, lh=0.5, lalign=L)
arrow(s, 7.58, 5.05, 6.12, 5.05, "> 10 s di BACKUP", lx=6.0, ly=5.1, lw=1.7, size=9, lh=0.3)
arrow(s, 4.6, 4.53, 2.6, 3.22, "reset", lx=2.6, ly=3.8, lw=1.0, size=9, lh=0.3)
arrow(s, 5.15, 3.22, 5.15, 4.53, None, color=GREY)
text(s, 3.55, 3.7, 1.5, 0.4, "hash, watchdog, suhu", size=9, color=MUTED, align=R)
text(s, 0.78, 5.5, 11.95, 1.45, "Setelah dinyalakan, alat berada di INIT dan masuk MANUAL bila konfigurasi valid (kode hash cocok) dan kalibrasi lulus. Dari MANUAL, tombol mode memindahkan alat ke AUTO bila data valid. Perpindahan AUTO ke MANUAL berlangsung tanpa lonjakan, karena PI mengikuti keluaran manual (tracking). Bila data tidak valid (umur > 200 ms, CRC salah, atau di luar rentang), alat pindah dari AUTO ke BACKUP, yang menahan perintah valid terakhir paling lama 10 s, lalu ke FAULT. Hash yang berubah, kalibrasi gagal, watchdog, atau suhu board berlebih membawa mode apa pun ke FAULT, dan FAULT hanya dapat ditinggalkan lewat reset.", size=11)
note(s, "Titik awal digambar sebagai lingkaran penuh. BACKUP dibatasi 10 s, setelah itu FAULT, karena menahan perintah terakhir belum terbukti aman untuk waktu lama. "
        "FAULT bisa terjadi dari state mana pun: hash berubah, kalibrasi gagal, watchdog terpicu, atau suhu board melewati batas. Kami pakai state diagram karena masukan yang sama bisa menghasilkan keluaran berbeda, tergantung riwayatnya.")

# ---------- 22b. Behaviour in time: one 100 ms control cycle (sequence / timing)
s = F("Desain", "B300, Subbab 3.2 (lanjutan)", "Urutan kejadian dalam satu siklus kendali 100 ms", "[15], [16], [30] Bab 6; anggaran S05 di slide 25")
gx, gy, sc_ = 3.0, 2.05, 0.45   # x of t = 0, top lane, inch per ms (0–20 ms ditampilkan)
lanes = [("M2 Board kilang", "model dihitung tiap 50 ms"), ("M4 Rantai sinyal", "DAC → kabel → RC → ADC"), ("Link UART", "frame D1 dan D2"), ("M3 Board pengendali", "tick 100 ms"), ("M5 Panel gangguan", "kapan saja")]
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
bar(0, 0, 5.0, "hitung ≤ 5 ms (S01); hitungan berikutnya di t = 50 ms")
bar(1, 0, 20, "konstanta waktu filter RC τ = 10 ms; ADC 250 SPS, 4 kanal bergiliran", BLUE)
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
bar(4, 4.0, 4.6, "sakelar putus/bias: efek di sampel ADC berikutnya")
text(s, 0.78, 5.85, 11.95, 1.0, [f"Data valid sampai perintah keluar: {sum(d for _, d in LATB):.1f}".replace(".", ",") + f" ms (anggaran S05 ≤ 100 ms). Setelah itu M3 menunggu tick berikutnya; M2 tetap menghitung tiap 50 ms.",
    "Umur frame diperiksa tiap 10 ms (batas 200 ms): bila dua frame hilang → BACKUP dalam ≤ 220 ms (S06 ≤ 300 ms); 10 s di BACKUP → FAULT (slide 22)."], size=11)
note(s, "Ini model perilaku kedua setelah state diagram: urutan kejadian dalam satu siklus 100 ms, dengan sumbu waktu 0–20 ms. Angkanya dari anggaran latensi (slide 25). "
        "Kalau ditanya 'Kenapa 100 ms?': konstanta waktu loop yang paling kecil ≈ 0,92 s, jadi dalam satu konstanta waktu ada ≥ 9 siklus scan.")

# ---------- 23. Board and converter selection
s = F("Desain", "B300, Subbab 3.2 dan Lampiran A", "Pemilihan board dan konverter", "[15]–[20], [29]; Lampiran C")
acb = {j: C for j in range(1, 10)}
r1 = [["Board kilang", "S01"] + [b[0] for b in PCRIT] + ["Skor"]]
for p in PLANT:
    nm = p[0].replace(" (milik tim)", "")
    r1.append([nm, p[1]] + ([str(v) for v in p[2]] + [dec(wsum(PW, p[2]))] if p[2] else ["–"] * 7 + ["gugur"]))
r1.append(["Bobot", ""] + [dec(x) for x in PW] + ["1,00"])
table(s, 0.78, 1.78, 6.85, r1, [2.0, 1.25, 0.42, 0.42, 0.42, 0.42, 0.42, 0.42, 0.42, 0.65], size=9, rowh=0.38, hi_rows=(1,), align_cols=acb)
hdr = ["Board pengendali"] + [b[0] for b in BCRIT] + ["Skor"]
r2 = [hdr] + [[p[0].replace(" (milik tim)", "")] + [str(v) for v in p[1]] + [dec(wsum(BW, p[1]))] for p in CTRL] + [["Bobot"] + [dec(x) for x in BW] + ["1,00"]]
table(s, 0.78, 3.85, 6.85, r2, [3.0, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.6], size=9, rowh=0.33, hi_rows=(1,), align_cols=acb)
text(s, 0.78, 5.6, 6.85, 1.4, ["Untuk board kilang, S01 (waktu hitung model ≤ 10% Δt) adalah syarat gugur. Bobot kriteria board diturunkan dengan cara yang sama dari baris spesifikasi.",
    "B0 akurasi model dinamik penuh; B1 periode Δt/scan; B2 daya; B3 waktu nyala; B4 file konfigurasi, rekaman, ponsel; B5 jumlah pin masukan/keluaran (I/O); B6 ukuran."], size=10, color=MUTED)
text(s, 7.9, 1.75, 4.83, 0.3, "Konverter terhadap S07 dan S08 (TA)", size=13, bold=True, color=NAVY)
table(s, 7.9, 2.07, 4.83, [["Pilihan", "Datasheet", "Hasil"]] + [list(c) for c in CONV], [1.45, 2.4, 0.98], size=9, rowh=0.38, hi_rows=(3, 7))
text(s, 7.9, 5.45, 4.83, 1.55, [[("Terpilih: ", {'bold': True, 'color': OK}), "Jetson Orin Nano Super sebagai board kilang, bersyarat sampai S01 diukur di PoC; Raspberry Pi 3B dipakai hanya bila lulus S01. ESP32-DevKitC V4 sebagai board pengendali karena scan FreeRTOS yang deterministik. ADC 16 bit ADS1115 di sisi penerima dan DAC 12 bit MCP4725 (satu modul per sinyal) di sisi pengirim. MCP4728 gugur karena hanya bisa dibeli lewat impor."]], size=11)
note(s, "Rubrik angka untuk B2, B3, B6: " + "; ".join(BRUBRIC.values()) + ". Board yang gugur syarat tidak diberi skor. Skor daya, waktu nyala, dan ukuran dihitung dari angka di datasheet dengan rubrik tertulis; waktu nyala board kilang masih asumsi. "
        "Untuk konverter: ADC 12 bit gagal di resolusi, DAC PWM nyaris lulus, DAC 8 bit gagal.")

# ---------- 24. Design verification: budgets
s = F("Desain", "B300, Subbab 3.2 dan Lampiran B", "Verifikasi desain: anggaran error dan latensi", "[15], [16], [30], [31] Bab 8; perhitungan tim")
eb = ERRB; tot_d = sum(e[2] for e in eb[:-1]); tot = sum(e[2] for e in eb)
rows = [["Sumber error (saluran ukur, rentang 3,0 V)", "Dasar", "mV"]] + [[a, b, dec(c)] for a, b, c in eb] + \
       [["Jumlah kasus terburuk (desain / dengan multimeter)", f"{dec(tot_d/30, 2)}% / {dec(tot/30, 2)}% rentang", f"{dec(tot_d)} / {dec(tot)}"]]
table(s, 0.78, 1.78, 7.1, rows, [3.6, 2.6, 0.9], size=9, rowh=0.32, hi_rows=(len(rows) - 1,), align_cols={2: R})
text(s, 0.78, 5.6, 7.1, 1.4, [f"Batas S07 TA 1% rentang = 30 mV; desain {dec(tot_d)} mV ({dec(tot_d/30, 2)}% rentang), cadangan ≈ {30/tot_d:.0f}× (≈ {30/tot:.0f}× bila ketidakpastian multimeter ikut dihitung). S07 Ideal 0,1% = 3 mV belum tercapai: drift VDD sebagai referensi DAC paling besar, sehingga kolom Ideal memerlukan referensi tegangan terpisah dan multimeter 6½ digit.",
    "Gain error MCP4725 (±2% maks.) melewati S07 sebelum kalibrasi, sehingga kalibrasi 11 titik wajib dijalankan tiap alat dinyalakan."], size=10)
lt = sum(x[1] for x in LATB)
table(s, 8.15, 1.78, 4.58, [["Latensi S05 (frame valid → perintah)", "ms"]] + [[a, dec(b, 1)] for a, b in LATB] + [["Jumlah (TA ≤ 100 ms)", dec(lt, 1)]],
      [3.7, 0.88], size=9, rowh=0.3, hi_rows=(len(LATB) + 1,), align_cols={1: R})
text(s, 8.15, 4.35, 4.58, 2.6, ["Scan board pengendali dipicu oleh frame D1 yang tiba setiap 100 ms, sehingga data tidak perlu menunggu satu siklus scan penuh.",
    "Umur frame diperiksa setiap 10 ms, sehingga dua frame yang hilang membawa pengendali ke BACKUP dalam ≤ 220 ms (S06 ≤ 300 ms).",
    "Tunda jalur ukur total sekitar 10 + 48 + 25 + 50 ≈ 133 ms, atau 47% θ terkecil; PI disetel dengan θ_eff = θ + 0,13 s.",
    "Daya maksimum 26,0 W (S30 ≤ 30 W). Dengan konveksi alami saja, suhu di dalam enclosure naik ≈ 18 K, di atas S36 TA 15 K, sehingga aliran udara kipas board kilang diperlukan."], size=10)
note(s, "Filter: τ = RC = 10 ms; ADC 250 SPS, 4 kanal bergiliran, rata-rata 6 sampel. S30 Ideal ≤ 20 W hanya tercapai pada mode 15 W board kilang bila S01 tetap lulus; diputuskan di PoC. Anggaran dihitung dari datasheet; nilai berlabel asumsi akan diukur di PoC. Ketidakpastian alat ukur ikut dihitung. "
        "Kalau ditanya 'ADC-nya 16 bit, kenapa resolusinya hanya 11 bit?': resolusinya dibatasi DAC 12 bit pada rentang 3,0 V.")

# ---------- 25. Signal list and interfaces
s = F("Desain", "B300, Lampiran C", "Daftar sinyal dan antarmuka", "[9], [10], [17], [20], [30]; Lampiran K")
rows = [["Kode", "Sinyal", "Arah", "Rentang", "Laju"]] + [[a, b, c.replace("pengendali", "kendali"), e, f] for a, b, c, d, e, f, g in SIGNALS]
table(s, 0.78, 1.78, 7.9, rows, [0.5, 3.1, 1.4, 2.1, 0.8], size=9, rowh=0.33, bold_cols=(0,))
text(s, 8.95, 1.78, 3.78, 0.3, "Antarmuka lain", size=13, bold=True, color=NAVY)
bullets(s, 8.95, 2.12, 3.78, 4.9, [
    "Frame: " + FRAME[0], FRAME[1], FRAME[2],
    "M6 → M2: 19 V ≤ 25 W (konektor barrel); M6 → M3: 5 V ≤ 1,3 W (USB); konektornya tidak bisa tertukar",
    "Tombol → M2/M3: biner, debounce 20 ms [ASUMSI]; layar OLED I2C, ≤ 1 s (S24)",
    "Analog: 6 sinyal + 6 jalur return di satu konektor; UART di konektor terpisah",
    "M2 → akses jarak jauh: Wi-Fi, dashboard web read-only, dengan password, tren 1 Hz, unduh log",
    "Pin: Jetson header 40 pin (I2C 3/5, UART 8/10); ESP32 GPIO21/22, 17/16 [pinmux dipastikan B400]"], size=9, spacing=3)
text(s, 0.78, 6.3, 7.9, 0.7, "Empat sinyal analog dipilih karena kerugiannya paling besar bila bacaan meleset 1% rentang (shadow price v10 × 1% rentang): T_LNG ≈ 48 USD/jam (242,1 per K × 0,2 K), tekanan discharge PR ≈ 33 (218,3 per bar × 0,15 bar), superheat SR ≈ 8 (27,9 per K × 0,3 K); daya motor LR karena batasnya aktif. Sinyal lain lewat UART.", size=10, color=MUTED)
note(s, "Daftar sinyal lengkap dan format frame. ICD rinci (urutan field, polinomial CRC, batas waktu) ada di Lampiran K. Di diagram, data digambar pada panah dan sistem digambar sebagai kotak.")

# ---------- 26. Power, thermal, size, mass, enclosure
s = F("Desain", "B300, Lampiran B", "Daya, termal, ukuran, massa, dan enclosure", "[15]–[17], [20], [29], [30] Bab 5, [33]")
t1 = sum(p[1] for p in POWER); t2 = sum(p[2] for p in POWER)
rows = [["Bagian", "Rail", "Tipikal", "Maks."]] + [[a, r, pw(b), pw(c)] for a, b, c, r, d in POWER] + [["Total di masukan DC (S30 TA ≤ 30 W)", "", dec(t1, 1) + " W", dec(t2, 1) + " W"]]
table(s, 0.78, 1.78, 6.2, rows, [3.6, 0.7, 0.95, 0.95], size=10, rowh=0.33, hi_rows=(len(rows) - 1,), align_cols={2: R, 3: R})
text(s, 0.78, 5.2, 6.2, 1.8, [f"Ukuran 250 × 190 × 80 mm (S31 TA ≤ 350 × 250 × 120); massa ≈ {dec(sum(m for _, m in MASS)/1000, 2)} kg (S32 ≤ 2,5 kg): portabel, bisa dibawa satu orang.",
    "Catu daya: adaptor 19 V 45 W bawaan board kilang (beban 56%) + adaptor 5 V 2 A (beban 12%). Daya diukur sebagai jumlah V × I di kedua masukan DC.",
    "Enclosure ABS 3 mm (sinyal Wi-Fi tetap tembus), IP20 [33], kelas proteksi III [27]."], size=10)
text(s, 7.3, 1.78, 5.43, 0.3, "Termal (beban panas = daya listrik)", size=13, bold=True, color=NAVY)
table(s, 7.3, 2.12, 5.43, [["Besaran", "Nilai"], ["Luas permukaan enclosure", "0,165 m²"], ["Kerapatan daya maks.", "158 W/m²"],
    ["Enclosure tertutup: suhu udara dalam naik", "≈ +29 K → gagal S36"], ["Aliran udara untuk ΔT 10 K, Bandung", "≥ 8,6 m³/jam"],
    ["Ventilasi", "masuk bawah, keluar atas, ≈ 35 cm² tiap sisi (lubang Ø 5 mm)"]], [2.6, 2.83], size=10, rowh=0.36)
text(s, 7.3, 4.45, 5.43, 2.5, ["Tata letak: board kilang di sisi udara keluar (atas); PCB ADC/DAC di sisi udara masuk, ≥ 20 mm dari heatsink board kilang; ruang kosong ≥ 15 mm di atas kipas; kabel di luar jalur udara; kaki ≥ 10 mm.",
    "Suhu board kilang direkam tiap 1 s; bila melewati batas atau CPU mengalami throttling → FAULT (slide 22). " + ("Perhitungan dan gambar enclosure di Lampiran H (slide 51–52)." if DRAFT >= 23 else "Perhitungan di Lampiran H.")], size=10)
note(s, "Daya tipikal 10,6 W dan maksimum 26,0 W, masih di bawah 30 W. Enclosure yang tertutup rapat terlalu panas, jadi udara dialirkan lewat ventilasi dari bawah ke atas. "
        "Kalau ditanya 'Portabel?': ya, sekitar 1,1 kg, dengan dua adaptor.")

# ---------- 27. BOM
s = F("Desain", "B300, Lampiran D", "Daftar komponen (BOM) dan biaya", "[22]–[24], harga lain [ASUMSI]; BOM lengkap di hardware/bom.csv")
rows = [["Item", "Kategori", "Jml", "Harga satuan", "Subtotal", "Lead time", "Sumber"]]
own = [b for b in BOM if not b[3] and b[6] == "unit"] if any((not b[3]) for b in BOM) else []
if own:
    rows.append(["Milik tim: ESP32-DevKitC V4 (pengendali), Jetson Orin Nano Super (kilang), adaptor 19 V 45 W", "Elektronik, daya", str(sum(b[2] for b in own)), "Rp0", "Rp0", "ada", "nilai ganti dicatat di slide 30 [20], [23], [29]"])
for a, cat, q, p, src, lead, u in BOM:
    if own and (a, cat, q, p, src, lead, u) in own: continue
    rows.append([a, cat, str(q), rp(p) if p else "Rp0", rp(q * p) if p else "Rp0", lead, src])
rows += [["Total anggaran tunai", "", "", "", rp(TOT), "", f"sisa {rp(CASH_CAP - TOT)} dari {rp(CASH_CAP)}"]]
table(s, 0.78, 1.7, 11.95, rows, [4.1, 0.95, 0.4, 1.1, 1.1, 1.15, 3.15], size=8, rowh=0.22, hi_rows=(len(rows) - 1,), align_cols={2: C, 3: R, 4: R})
_ad = sum(q * p for a, _, q, p, _, _, _ in BOM if a.startswith(("Modul ADC", "Modul DAC"))); wi = TOT + _ad + round(_ad * CONTINGENCY)
assert rp(wi) == "Rp1.441.100" and rp(TOT + 264000) == "Rp1.511.500", (rp(wi), rp(TOT + 264000))
text(s, 0.78, 6.1, 11.95, 0.8, [f"Anggaran tunai = subtotal {rp(SUB)} + dana kontingensi {int(CONTINGENCY*100)}% {rp(CONT)} [ASUMSI] (komponen rusak, ongkos kirim). Harga tanpa label dicek di toko daring pada 19 Des. 2026; harga bertanda [ASUMSI] adalah perkiraan tim dan dipastikan saat memesan.",
    f"Bila harga ADC dan DAC naik dua kali, total menjadi {rp(wi)}, masih di bawah batas. Bila harga PCB naik dua kali, total {rp(TOT + 264000)}; mitigasinya M4 dan M5 digabung dalam satu PCB. Biaya pengembangan termasuk tenaga kerja ada di B100: Rp37,41 juta."], size=9, color=MUTED)
note(s, "Anggaran tunai = subtotal + dana kontingensi 10%. Board milik tim tercatat Rp0 di anggaran tunai, tetapi nilai gantinya tetap dihitung untuk biaya produksi per unit (slide 30). "
        "Harga berlabel asumsi dicek lagi saat memesan.")

# ---------- 28. Safety, reliability, standards
s = F("Desain", "Rincian tim, di luar B300", "Keselamatan, keandalan, dan standar", "[27], [30], [31] Bab 14, [33]; DFMEA di Lampiran G")
cols = [("Keselamatan", ["Di dalam enclosure hanya ada 19 V, 5 V, dan 3,3 V DC; adaptor bersertifikat di luar", "Konektor 19 V dan 5 V beda jenis; polyfuse 5 V; sakelar dan LED daya",
          "Kipas di dalam enclosure, tidak terjangkau jari; label \u201cmatikan daya sebelum membuka\u201d", "Dirakit di meja antistatis; test point tersembunyi di dalam (recessed)", "Sengaja tanpa isolasi galvanik antarboard: satu catu ELV, star ground (grounding satu titik)"]),
        ("Keandalan", ["Disebut gagal bila nilai keluar dari spesifikasi, atau terjadi reset atau FAULT yang tidak direncanakan", "Titik lemah: kipas board kilang, kartu memori, konektor analog, adaptor",
          "Burn-in test 24 jam sebelum verifikasi; S29 ≥ 8 jam hanya demonstrasi, bukan bukti statistik", "DFMEA 8 mode kegagalan; mode dengan S ≥ 8 tetap ditindaklanjuti meski RPN-nya rendah",
          "Diagram blok keandalan (seri) M2–M3–M4–M6, tanpa redundansi; ESP32 cadangan hanya suku cadang servis",
          "Derating ≤ 50% rating tegangan dan daya; kipas dan kartu memori diperiksa tiap 100 jam operasi [ASUMSI]"]),
        ("Standar dan hukum", ["IEC 61140 (ELV, kelas III) dan IEC 60529 (IP20): dipakai sebagai acuan, tidak disertifikasi", "UART TTL 3,3 V (tanpa standar lapisan fisik; kabel ≤ 1 m), I2C (NXP UM10204), IEEE 802.11",
          "Data kilang dari literatur publik dan model tim; topologi dari P&ID yang digambar ulang dengan izin pembimbing industri, tanpa data operasi", "Hasil alat uji tidak bersertifikat dan bukan dasar untuk keputusan operasi",
          "Etika pelaporan: nilai tanpa sumber diberi label [ASUMSI]; yang belum diukur ditulis \u201cbelum diukur\u201d"])]
for k, (h, items) in enumerate(cols):
    x = 0.78 + k * 4.05
    box(s, x, 1.85, 3.85, 0.5, h, None, tsize=13)
    bullets(s, x + 0.05, 2.5, 3.75, 4.4, items, size=10)
note(s, "K3L dan keandalan. Standar dipakai sebagai acuan batas, bukan target sertifikasi, karena alat prototipe tidak mengikuti spesifikasi industri (Catatan bimbingan 17 Des.).")

# ---------- 29. Economics and production
s = F("Desain", "Rincian tim, di luar B300", "Ekonomi dan kemudahan produksi", "[1], [22]–[24], [31] Bab 13, 16; Lampiran J")
hrs = sum(w[3] * w[6] * 15 for w in WBS if w[3])
REUSE = sum(q * p for a, _, q, p, _, _, u in BOM if u == "unit" and not a.startswith(("PCB", "Op-amp")))
cols = [("Biaya", [f"NRE (biaya sekali): {hrs} jam-orang × Rp50.000 (tarif asumsi B100) = {rp(hrs*50000)}; anggaran tunai {rp(TOT)}",
          f"Biaya produksi per unit (replikasi): komponen {rp(UNIT)} + nilai ganti board Rp4.000.000 [1] + perakitan 4 jam × Rp50.000 = {rp(UNIT + 4000000 + 200000)}",
          "Biaya tidak langsung: ruang lab, listrik, dan alat ukur ditanggung lab Prodi (Rp0 tunai) [ASUMSI]",
          "Harga jual, BEP, dan NPV tidak dihitung: alat ini satu unit instrumen riset dan tidak dijual",
          "Biaya pemakaian 2 tahun: listrik 30 W × 8 jam × 100 hari = 24 kWh ≈ Rp35.000; ganti kartu memori dan kipas ≈ Rp150.000 [ASUMSI]",
          "Tidak ada biaya instalasi lapangan: cukup diletakkan di meja lab (S28)"]),
        ("Model pemakaian", ["Satu unit per laboratorium riset kendali; rancangan terbuka (BOM + file)", "B2B bila dikembangkan: alat atau layanan uji struktur kendali",
          "Alternatif setara: rig HIL komersial atau PLC + simulator FAT, di luar batas anggaran tunai"]),
        ("Kemudahan produksi", ["Modul siap pakai dipasang di soket header; ganti modul tanpa solder ulang", "2 PCB dua lapis, ground plane di lapisan bawah; aturan tata letak EMC (Lampiran H)",
          "Urutan perakitan: dudukan → board → kabel → panel → catu daya → kalibrasi", "Akhir masa pakai: modul dilepas dan dipakai ulang; PCB masuk limbah elektronik kampus",
          f"Bisa dipakai ulang: {round(100 * REUSE / UNIT)}% nilai komponen (anggaran tunai) berupa modul yang bisa dilepas tanpa solder",
          "Untuk satu unit: PCB dibuat pabrik dengan DRC pemasok; FR-4 1,6 mm, tembaga 1 oz, solder bebas timbal; template bor panel depan dengan datum X–Y",
          "Strain relief kabel; konektor dan tombol diuji 100 siklus [ASUMSI]"])]
for k, (h, items) in enumerate(cols):
    x = 0.78 + k * 4.05
    box(s, x, 1.85, 3.85, 0.5, h, None, tsize=13)
    bullets(s, x + 0.05, 2.5, 3.75, 4.4, items, size=10)
note(s, "Biaya dibagi menjadi NRE (keluar sekali) dan biaya per unit. Slide ini tidak mengklaim penghematan di kilang; dampaknya dibahas sebagai diskusi di slide 38.")

# ---------- 30. Proof of concept
s = F("Desain", "B300, Subbab 4 (Tabel 4)", "Proof of Concept (PoC): rencana", "[3], [20], [24]; WBS 2.1–2.3")
table(s, 0.78, 1.78, 11.95, [["Proof of concept", "Setup uji", "Kriteria lulus", "Kapan"],
    ["Demonstrasi end-to-end: 1 loop tertutup (T_LNG)", "board kilang → DAC → kabel → ADC → board pengendali → perintah → board kilang", "loop berjalan 10 menit; kabel dicabut → BACKUP lalu FAULT; log bisa diunduh", "W1"],
    ["Model dinamik di board kilang (S01)", "Δt 50 ms, pin uji TP1 + logic analyzer", "waktu hitung ≤ 10% dari Δt pada beban penuh", "L2–L4"],
    ["Rantai sinyal 1 kanal (S07, S08)", "DAC → buffer → kabel 1 m → RC → ADC; multimeter, 11 titik", "error ≤ 1% rentang setelah kalibrasi", "L2–L3"],
    ["Link UART, frame D1 (S05, S12)", "kabel twisted pair 1 m, log 1 jam", "frame rusak ≤ 0,1%; D1 ≈ 2,6 ms", "L4"],
    ["Waktu nyala board kilang (S23)", "stopwatch, diulang 10 kali", "≤ 120 s", "L2"]],
    [3.2, 4.2, 3.4, 1.15], size=10, rowh=0.5, bold_cols=(0,), hi_rows=(1,))
text(s, 0.78, 5.0, 11.95, 1.9, ["Pilihan board kilang masih bersyarat sampai waktu hitungnya diukur pada PoC; Raspberry Pi 3B dipakai hanya bila lulus S01.",
    "PCB baru dipesan setelah PoC rantai sinyal lulus (3.1 bergantung pada 2.2). Bila PCB baru tiba setelah 4 minggu, float jalur kritis habis; mitigasinya adalah rantai sinyal sementara di PCB lubang."], size=11)
note(s, "Kami belum punya hasil prototipe, dan tidak menuliskannya seolah-olah sudah ada. PoC dijadwalkan saat libur semester, sebelum PCB dipesan.")
