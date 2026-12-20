# Level 0 and level 1 block diagrams (slides 16 and 18).
# One frame for both: the same inputs on the left, the same outputs on the right, and the same system box in the
# middle. Level 1 opens that box and shows the modules inside; every external arrow keeps its place.
DX0, DX1, DY0, DY1 = 3.45, 9.6, 2.15, 6.65          # system box
D_IN = [("Konfigurasi struktur kendali", "file ≤ 4 kB: H, c_s, daerah, PI, rasio", "M2"),
        ("Data model kilang", "file parameter model dinamik dari v10", "M2"),
        ("Skenario gangguan proses", "air laut 6–9 °C; gas 100–103%; N₂ ±0,002", "M2"),
        ("Perintah pengguna", "tombol: mulai, berhenti, mode, pilih", "M2"),
        ("Injeksi gangguan manual", "bias ±5%, noise, kabel putus, valve macet", "M5"),
        ("Daya", "DC, ≤ 2 masukan, ≤ 30 W", "M6"),
        ("Gangguan lingkungan", "suhu ruang 20–30 °C, EMI, ESD", None)]
D_OUT = [("Log CV/MV dan indeks kinerja", "10 Hz; steady-state error, overshoot", "M3"),
         ("Error sinyal terukur", "% rentang (≤ 1%), ms", "M3"),
         ("Peristiwa batas, mode, daerah", "waktu dan jenis", "M3"),
         ("Status", "mode dan daerah, ≤ 1 s; layar, LED, ponsel", None),
         ("Perkiraan kerugian J − J*", "untuk diskusi, bukan spesifikasi", None),
         ("Panas", "≤ 30 W ke ruang", None)]
D_GREY = ("Daya", "Gangguan lingkungan", "Panas", "Perkiraan kerugian J − J*")
iy = lambda i: 2.2 + i * 0.64 + 0.47                 # y of input arrow i
oy = lambda i: 2.25 + i * 0.72 + 0.58                # y of output arrow i

def _line(s, x1, y1, x2, y2, color=NAVY, width=1.5):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(x1), I(y1), I(x2), I(y2))
    c.line.color.rgb = color; c.line.width = Pt(width); return c

def _steps(s, cur):
    steps = ["Spesifikasi", "Level 0", "Alternatif", "Level 1", "Perilaku", "WBS dan Gantt"]
    for i, t in enumerate(steps):
        on = (t == cur)
        box(s, 0.78 + i * 2.0, 1.72, 1.85, 0.32, t, None, tsize=10, fill=HI if on else WHITE, edge=RED if on else GREY, tcolor=RED if on else MUTED)

def _io_labels(s):
    for i, (a, b, _) in enumerate(D_IN):
        y = iy(i) - 0.47
        text(s, 0.78, y - 0.02, 2.6, 0.26, a, size=11, bold=True, color=NAVY)
        text(s, 0.78, y + 0.2, 2.6, 0.26, b, size=9)
    for i, (a, b, _) in enumerate(D_OUT):
        y = oy(i) - 0.58
        text(s, 9.8, y - 0.02, 2.95, 0.26, a, size=11, bold=True, color=NAVY)
        text(s, 9.8, y + 0.2, 2.95, 0.36, b, size=9, spacing=0)

def diag_l0(s):
    _steps(s, "Level 0")
    box(s, DX0, DY0, DX1 - DX0, DY1 - DY0, "Alat uji sistem kendali",
        ["Menjalankan sistem kendali di perangkat keras sungguhan, terhubung ke model kilang yang berjalan di embedded board.",
         "Model berjalan real-time 1:1, dengan waktu hitung ≤ 10% dari Δt; scan 100 ms / 1 s; daya ≤ 30 W."], size=12, tsize=18)
    _io_labels(s)
    for i, (a, _, _) in enumerate(D_IN):
        arrow(s, 0.78, iy(i), DX0, iy(i), None, color=GREY if a in D_GREY else NAVY)
    for i, (a, _, _) in enumerate(D_OUT):
        arrow(s, DX1, oy(i), 12.73, oy(i), None, color=GREY if a in D_GREY else NAVY)
    text(s, 0.78, 6.78, 11.95, 0.3, "Kotak = alat uji sebagai satu sistem; isi tiap panah ditulis di atasnya. Panah biru = sinyal atau data, abu-abu = energi atau keluaran tambahan. Belum ada nama komponen.", size=10, color=MUTED)
    note(s, "Level 0: alat uji dilihat sebagai satu kotak dengan semua masukan dan keluarannya, tanpa isi. Keluaran utama adalah ukuran kinerja sistem kendali; "
            "indeks kinerja dihitung dengan error hitung ≤ 1%. Perkiraan kerugian ekonomi hanya keluaran tambahan untuk diskusi. Level 1 (slide 18) memakai batas sistem yang sama: panah masuk dan keluar sama persis, "
            "kotaknya dibuka sehingga modul di dalamnya terlihat. Diagram ini diajukan ke pembimbing untuk disetujui (slide 39).")

def diag_l1(s):
    _steps(s, "Level 1")
    bd = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, I(DX0), I(DY0), I(DX1 - DX0), I(DY1 - DY0)); bd.adjustments[0] = 0.04
    bd.fill.background(); bd.line.color.rgb = NAVY; bd.line.width = Pt(1.25); bd.line.dash_style = 4
    text(s, DX0 + 0.1, DY0 + 0.02, 4.5, 0.25, "Alat uji sistem kendali (enclosure M1)", size=10, bold=True, color=NAVY)
    # modules
    M2 = (3.65, 2.4, 1.75, 2.35); M4 = (5.75, 2.85, 1.75, 1.5); M3 = (7.85, 2.4, 1.6, 2.35)
    M5 = (5.75, 4.95, 1.75, 0.6); M6 = (3.65, 5.65, 1.45, 0.55)
    box(s, *M2, "M2 Board model kilang", ["model dinamik, Δt 50 ms", "loop tekanan pc1–pc3", "skenario, noise, valve macet", "indeks kinerja"], size=8, tsize=10)
    box(s, *M4, "M4 Rantai sinyal", ["AI1–4: DAC → buffer → kabel twisted pair 1 m → filter RC → ADC", "AO1–2: arah sebaliknya"], size=8, tsize=10, fill=HI, edge=RED, tcolor=RED)
    box(s, *M3, "M3 Board pengendali", ["validasi, kalibrasi", "c = Hy (1 s), PI 5 loop", "pembatas, mode", "rasio FF-1/2/3, log"], size=8, tsize=10)
    box(s, *M5, "M5 Panel gangguan", ["bias, kabel putus, noise, valve macet"], size=8, tsize=10)
    box(s, *M6, "M6 Daya", ["19 V → M2; 5 V → M3"], size=8, tsize=10)
    # digital link above M4; analog path through M4
    arrow(s, 5.42, 2.5, 7.83, 2.5, None, both=True)
    text(s, 5.45, 2.52, 2.4, 0.32, ["link digital UART: D1 ukur, D2 perintah,", "D3 konfigurasi, D4 log"], size=7, spacing=0)
    arrow(s, 5.42, 3.3, 5.73, 3.3, None); arrow(s, 7.52, 3.3, 7.83, 3.3, None)
    arrow(s, 7.83, 3.95, 7.52, 3.95, None); arrow(s, 5.73, 3.95, 5.42, 3.95, None)
    # M5 injects into the middle of the signal path, and sends the noise and stuck-valve flags to M2
    arrow(s, 7.2, 4.93, 7.2, 4.37, None)
    _line(s, 5.73, 5.1, 5.2, 5.1); arrow(s, 5.2, 5.1, 5.2, 4.77, None)
    # power
    arrow(s, 4.0, 5.63, 4.0, 4.77, None, color=GREY)
    _line(s, 5.1, 5.95, 8.65, 5.95, color=GREY); arrow(s, 8.65, 5.95, 8.65, 4.77, None, color=GREY)
    # external arrows: identical to level 0, continued to the module that receives them
    _io_labels(s)
    tgt = {"M2": M2[0] - 0.02, "M5": M5[0] - 0.02, "M6": M6[0] - 0.02}
    for i, (a, _, m) in enumerate(D_IN):
        col = GREY if a in D_GREY else NAVY
        arrow(s, 0.78, iy(i), tgt.get(m, DX0), iy(i), None, color=col)
    for i, (a, _, m) in enumerate(D_OUT):
        col = GREY if a in D_GREY else NAVY
        arrow(s, M3[0] + M3[2] + 0.02 if m == "M3" else DX1, oy(i), 12.73, oy(i), None, color=col)
    text(s, 0.78, 6.78, 11.95, 0.3, "Batas sistem sama dengan level 0: panah masuk dan keluar tidak berubah, hanya kotak alat uji yang dibuka.", size=10, color=MUTED)
    note(s, "Level 1 adalah level 0 yang diperbesar. Panah dari kiri dan ke kanan sama persis dengan slide 16, hanya diteruskan ke modul yang menerimanya. "
            "Nama komponen belum dipakai; komponen dipilih di slide 24. M2 mengirim 4 pengukuran utama lewat M4 (analog) dan 27 pengukuran lain lewat link digital. "
            "M3 memvalidasi data, menghitung c = Hy, menjalankan PI tiap 100 ms, lalu mengirim 2 perintah kembali. M5 menyuntikkan gangguan di tengah jalur sinyal. "
            "Bias ±5% rentang = ±150 mV. Ponsel hanya membaca status dan berada di luar batas sistem. Satu titik ground (star ground) di PCB sisi pengendali; arus catu tidak lewat kabel referensi analog.")
