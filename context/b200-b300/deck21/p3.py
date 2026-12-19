# ---------- 31. Test plan and validation (B500)
s = F("Uji", "B500 (rencana)", "Rencana uji dan validasi", "[4], [7], [31] Bab 8, 15; [32] Bab 10")
stages = [("Uji unit", "M2–M6 terpisah, dengan stub"), ("Uji integrasi", "AI, AO, D1–D4"), ("Uji sistem", "T-S01…T-S45"), ("Uji ketahanan", "rendam 24 jam, lalu S29 8 jam")]
for i, (a, b) in enumerate(stages):
    x = 0.78 + i * 3.05
    box(s, x, 1.8, 2.6, 0.8, a, [b], size=10, tsize=12)
    if i < 3: arrow(s, x + 2.62, 2.2, x + 3.03, 2.2)
text(s, 0.78, 2.8, 5.8, 0.3, "Eksperimen inti: efek gangguan sinyal pada kinerja kendali", size=13, bold=True, color=NAVY)
bullets(s, 0.78, 3.15, 5.8, 3.8, ["Faktor: jenis gangguan (4, S19) × besar bias (0, ±2,5, ±5 % rentang) × skenario proses (3 rentang dari S43–S45)",
    "Respons utama: galat tunak, lewatan, waktu tunak, pelanggaran batas. Respons tambahan: J − J* (untuk diskusi)",
    "Acuan: uji tanpa injeksi pada perangkat yang sama; beda dianggap nyata bila > 2× keterulangan (S26)",
    "Ulangan 3 per sel, seed derau tercatat, urutan acak; dilaporkan rerata, simpangan baku, min–maks, n, dan selang kepercayaan 95 % (t, n − 1 = 2); n dinaikkan ke 5 bila waktu cukup",
    "Uji unit dengan stub: M3 dengan generator bingkai D1 di PC; M4 dengan catu presisi pengganti M2",
    "Urutan QA: periksa modul masuk → uji kontinuitas sebelum catu → uji diri saat nyala → kalibrasi tiap sesi → uji penerimaan S01–S45"], size=10)
text(s, 6.95, 2.8, 5.78, 0.3, "Validasi (pengguna) dan penanganan kegagalan", size=13, bold=True, color=NAVY)
table(s, 6.95, 3.15, 5.78, [["Tingkat", "Kegiatan", "Status"], ["Masalah", "pembimbing industri menilai masalah dan kebutuhan", "menunggu jawaban"],
    ["Ahli", "meninjau kolom TA dan Ideal", "setelah jawaban di atas"], ["Prototipe", "memuat satu struktur, 3 skenario, menilai log", "B500"],
    ["Lapangan", "tidak dilakukan: tanpa sambungan kilang", "di luar batas TA"]], [1.0, 3.0, 1.78], size=10, rowh=0.42, hi_rows=(1,))
text(s, 6.95, 5.4, 5.78, 1.5, ["Kegagalan uji dicatat di pelacak isu repo → analisis akar masalah (5 mengapa) → perbaikan → uji ulang kelompok terkait (regresi).",
    "Format kasus uji: ID, tujuan, langkah, lulus/gagal, penguji, tanggal (contoh di Lampiran F)."], size=10, color=MUTED)
note(s, "Respons utama adalah kinerja kendali, bukan USD. Uji spesifikasi dipisah dari uji mencari batas (gangguan dinaikkan bertahap dalam batas aman catu).")

# ---------- 32. Traceability
s = F("Uji", "B100 → B500", "Matriks ketertelusuran", "[1]; hardware/traceability.md")
def ids(k): return ", ".join(sp[0] for sp in SPECS if sp[9] == k)
rows = [["B100 P → O → N → F", "Spesifikasi (B200)", "Elemen desain (B300)", "Implementasi (B400)", "Uji (B500)"],
    ["P1 → O1 → N1 → F1 penyesuaian operasi", ids("N1"), "M2.1, M2.3, M2.6, M3.2, M3.7", "berkas model M2, firmware M3", "T-S14–15, T-S37, T-S40, T-S43–45"],
    ["P2 → O2 → N2 → F2 pembatasan operasi", ids("N2"), "M4, M5, M3.3–M3.4", "PCB M4/M5, panel", "T-S07–09, T-S16–21, T-S41–42"],
    ["P3 → O3 → N3 → F3 pembaruan perintah", ids("N3"), "siklus 100 ms/1 s, M2 langkah 10 ms, D1–D2", "firmware M3, M2", "T-S01–S03, T-S05, T-S10, T-S12–S13, T-S39"],
    ["P4 → O4 → N4 → F4 status dan mode", ids("N4"), "M3.5 mode, layar dan LED, M1", "firmware M3.5, pelat depan", "T-S06, T-S18, T-S23–24, T-S28"],
    ["P5 → O5 → N5 → F5 perekaman hasil", ids("N5"), "M2.5 berkas, M3.6 log, M4.5 kalibrasi", "kartu memori, skrip", "T-S22, T-S25–27, T-S29"],
    ["Batasan B100 (daya, tegangan, ukuran, massa)", ids("Batasan"), "M6 daya, M1 kotak, BOM", "kotak, catu", "T-S30–S34"]]
table(s, 0.78, 1.78, 11.95, rows, [3.0, 3.1, 2.45, 1.75, 1.65], size=10, rowh=0.6, bold_cols=(0,))
text(s, 0.78, 6.15, 11.95, 0.7, "Tiap kebutuhan punya spesifikasi; tiap spesifikasi punya elemen desain, implementasi, dan uji. Baris per spesifikasi di hardware/traceability.md.", size=11, color=MUTED)
note(s, "Ketertelusuran dari masalah B100 sampai uji B500, termasuk kolom implementasi B400.")

# ---------- 33. WBS
def _wbs_rows(lo, hi):
    rows = [["ID", "Kegiatan", "PJ", "Mg", "Bobot", "Pendahulu", "Mulai–selesai", "Float", "Keluaran"]]; hl = []
    ids = [w[0] for w in WBS]
    for i, w in enumerate(WBS[lo:hi]):
        if i == 0 and w[3] is not None:
            ph = next(x for x in WBS if x[0] == w[0].split(".")[0])
            rows.append([ph[0], ph[1] + " (lanjutan)", "", "", "", "", "", "", ""]); hl.append(len(rows) - 1)
        if w[3] is None:
            ph_h = sum(x[3] * x[6] * 15 for x in WBS if x[3] and x[0].split(".")[0] == w[0])
            rows.append([w[0], w[1], "", "", f"{100 * ph_h / hrs:.1f} %".replace(".", ","), "", "", "", ""]); hl.append(len(rows) - 1); continue
        es, ef, ls, lf, fl = CP[w[0]]
        rows.append([w[0], w[1], w[2], str(w[3]), f"{100 * w[3] * w[6] * 15 / hrs:.1f} %".replace(".", ","), ", ".join(w[4]) or "–", f"{wlabel(es)}–{wlabel(ef-1)}", str(fl), w[5]])
    return rows, hl
_cut = [w[0] for w in WBS].index("3.6")
for k, ph in enumerate(((0, _cut), (_cut, len(WBS)))):
    s = F("Jadwal", f"B300, Subbab 5.1 ({k+1}/2)", "Struktur rincian kerja (WBS)", "[4] subbab 4.2, 7.2; EL4091 W1 = 18 Jan. 2027 [ASUMSI]")
    rows, hl = _wbs_rows(*ph)
    table(s, 0.78, 1.7, 11.95, rows, [0.5, 3.8, 0.5, 0.4, 0.65, 1.0, 1.1, 0.5, 2.5], size=9, rowh=0.25, bold_cols=(0,), hi_rows=tuple(hl))
    text(s, 0.78, 6.55, 11.95, 0.4, f"B = Bennaya, Y = Yoga. Beban terencana {hrs} jam-orang (≈ {round(hrs/40)} jam/orang/minggu selama 20 minggu; Pedoman ≥ 15). L1–L4 = libur semester 21 Des.–17 Jan. Float dalam minggu terhadap tenggat Pedoman. Bobot = jam-orang kegiatan / total.", size=9, color=MUTED)
    note(s, "WBS bertingkat dengan PJ, durasi, pendahulu, float, dan keluaran. Float dihitung dengan metode jalur kritis terhadap tenggat Monev B400 (W7), Monev B500 (W14), dan tanda tangan B-series (W16)." if k == 0 else
            "Fase verifikasi dan penutup. Jalur kritis lewat 4.1.1, 4.1.2, dan 4.4; libur Idulfitri (W8) jatuh di dalam 4.1.")

# ---------- 34. Gantt
s = F("Jadwal", "B300, Subbab 5.2", "Gantt sampai B500", "[4] subbab 7.2; [34]; jalur kritis dari WBS")
leaves = [w for w in WBS if w[3] is not None]
gx, gy, gw, rh = 4.3, 2.0, 8.4, 0.185
W0, W1 = -3, 17
span = W1 - W0
for i in range(W0, W1):
    xx = gx + gw * (i - W0) / span
    text(s, xx, 1.78, gw / span, 0.22, wlabel(i), size=7, color=MUTED, align=C)
for hw, lab in HOLIDAYS:
    xx = gx + gw * (hw - W0) / span
    r_ = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, I(xx), I(gy - 0.03), I(gw / span), I(rh * len(leaves) + 0.06)); r_.fill.solid(); r_.fill.fore_color.rgb = RULE; r_.line.fill.background()
    text(s, xx - 0.3, gy + rh * len(leaves) + 0.05, gw / span + 0.6, 0.22, lab, size=7, color=MUTED, align=C)
for i, w in enumerate(leaves):
    es, ef, ls, lf, fl = CP[w[0]]
    y = gy + i * rh
    crit = fl <= 1 and w[0] != "1.2"
    text(s, 0.78, y, 3.45, rh, f"{w[0]} {w[1]} ({w[2]})", size=8, anchor=MSO_ANCHOR.MIDDLE, bold=crit)
    r_ = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, I(gx + gw * (es - W0) / span), I(y + 0.04), I(gw * (ef - es) / span), I(rh - 0.08))
    r_.fill.solid(); r_.fill.fore_color.rgb = RED if crit else NAVY; r_.line.fill.background()
    text(s, gx + gw * (es - W0) / span, y, max(0.42, gw * (ef - es) / span), rh, f"{w[3]} mg" + (" +1" if ef - es > w[3] else ""), size=7, bold=True, color=WHITE, align=C, anchor=MSO_ANCHOR.MIDDLE)
    if fl > 1:
        r2_ = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, I(gx + gw * (ef - W0) / span), I(y + 0.08), I(gw * min(fl, W1 - ef) / span), I(rh - 0.16))
        r2_.fill.solid(); r2_.fill.fore_color.rgb = BLUE; r2_.line.fill.background()
for wk, lab in [(-2.5, "B200–B300 20 Des."), (8, "Monev B400 W7"), (15, "Monev B500 W14"), (17, "B-series W16")]:
    xx = gx + gw * (wk - W0) / span
    d = s.shapes.add_shape(MSO_SHAPE.DIAMOND, I(xx - 0.08), I(gy - 0.3), I(0.16), I(0.16)); d.fill.solid(); d.fill.fore_color.rgb = RED; d.line.fill.background()
    l_ = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(xx), I(gy - 0.14), I(xx), I(gy + rh * len(leaves))); l_.line.color.rgb = GREY; l_.line.dash_style = 4
    if wk == 15: text(s, xx - 1.55, 6.64, 1.5, 0.22, lab, size=8, bold=True, color=NAVY, align=R)
    elif wk == 17: text(s, xx - 0.45, 6.64, 0.9, 0.22, lab, size=8, bold=True, color=NAVY, align=R)
    else: text(s, xx - 0.75, 6.64, 1.5, 0.22, lab, size=8, bold=True, color=NAVY, align=C)
text(s, 0.78, 6.84, 11.95, 0.2, "Angka di batang = durasi (minggu; +1 = melewati libur Idulfitri). Merah = jalur kritis (float ≤ 1 minggu): 2.2 → 3.1 → 3.2 → 3.7 → 3.8 → 3.9 → 4.1.1 → 4.1.2 → 4.4 → 5.1 → 5.2. Biru muda = float. Abu-abu = libur.", size=7.5, color=MUTED)
note(s, "Gantt mingguan dari libur semester sampai W16. Tenggat dari Pedoman 7.2: Monev B400 W7, Monev B500 W14, B-series ditandatangani W16. "
        "Idulfitri 2027 diperkirakan 9 Maret (KHGT), minggu W8, dan menambah satu minggu pada uji verifikasi.")

# ---------- 35. Risks and limits
s = F("Jadwal", "Batas dan risiko proyek", "Risiko proyek dan batas produk", "[3], [31] Bab 4, 14")
rows = [["Risiko", "P", "D", "P×D", "Pemicu", "Mitigasi", "PJ"]] + [[a, str(p), str(i), str(p * i), t, m, o] for a, p, i, t, m, o in RISKS]
table(s, 0.78, 1.78, 11.95, rows, [2.3, 0.35, 0.35, 0.5, 3.0, 4.75, 0.5], size=10, rowh=0.5, align_cols={1: C, 2: C, 3: C, 6: C})
text(s, 0.78, 5.45, 11.95, 1.5, [[("Batas produk: ", {'bold': True}), "TRL sasaran 4 setelah demonstrasi lab (belum tercapai); luring, tanpa sambungan dan data kilang; model dinamik mendekati v10 dengan galat yang dibatasi S37–S38; tanpa sertifikasi."],
    [("Bahaya produk ", {'bold': True}), "(listrik, panas) ditangani di salindia 29 dan DFMEA Lampiran G, terpisah dari risiko proyek ini. P = peluang, D = dampak, skala 1–5 [ASUMSI]."]], size=11)
note(s, "Risiko proyek dengan pemicu, mitigasi, dan PJ. Bahaya produk dipisah ke DFMEA.")

# ---------- 36. Estimated impact (discussion)
s = F("Dampak", "Pembahasan (bukan spesifikasi)", "Perkiraan dampak", "[9]; decisions 16 Des.; 8.000 jam/tahun [ASUMSI]")
stats = [("0,65", "USD/jam", "rugi terburuk SOC, derau ukur saja"), ("281,4", "USD/jam", "rugi terburuk, galat ukur acak, T_LNG 0,4 K (1,54 % J*)"),
         ("417,2", "USD/jam", "rugi terburuk yang sama pada T_LNG 0,6 K (2,29 % J*)")]
for i, (v_, u, l) in enumerate(stats):
    x = 0.78 + i * 4.05
    text(s, x, 1.9, 3.8, 0.9, [[(v_, {'size': 40, 'bold': True, 'color': RED if i == 2 else NAVY}), (" " + u, {'size': 15, 'color': MUTED})]])
    text(s, x, 2.85, 3.7, 0.8, l, size=12)
box(s, 0.78, 3.85, 11.95, 1.75, "Cara membaca", ["Bila alat uji menunjukkan bahwa rantai sinyal nyata berperilaku seperti galat 0,6 K, bukan 0,4 K, kerugian terburuk naik ≈ 136 USD/jam: ilustrasi maksimum ≈ 1,09 juta USD per tahun pada 8.000 jam, setara ≈ 77.000 MMBtu gas bahan bakar dan ≈ 4.100 t CO₂ per tahun.",
    "Angka dari model v10, bukan dari kilang; tidak didiskonto dan bukan NPV. Ini ilustrasi skala, bukan janji penghematan; hasil sebenarnya bergantung pada kilang dan SOP-nya."], size=12, align=L)
text(s, 0.78, 5.8, 11.95, 1.0, "Acuan: J* = 18.219,95 USD/jam (bahan bakar 11.663,05 + CO₂ 6.556,90; 1.295,9 MMBtu/jam; 68,76 t CO₂/jam). Pengaturan komposisi refrigeran di model: 163,25 USD/jam (0,90 %). Manfaat alat bagi pengguna: jam rekayasa sebelum FAT yang dihemat, belum diukur.", size=11, color=MUTED)
note(s, "Ini SP1 B100 yang dipindah ke belakang sebagai diskusi, sesuai catatan 17 Des. Bukan spesifikasi dan tidak diuji di B500.")

# ---------- 37. Conclusion and next steps
s = F("Dampak", "Kesimpulan dan langkah berikut", "Kesimpulan dan persetujuan yang diminta", "[3], [4] subbab 6.1, 7.2")
box(s, 0.78, 1.85, 5.8, 2.6, "Kesimpulan", [f"1) Produk: alat uji HIL dengan sistem kendali di perangkat keras; 45 spesifikasi terukur, satu angka per baris, kolom TA dan Ideal.",
    f"2) Arsitektur A3 dua papan ({dec(wsum(W, ARCH[2][3]))}), tahan uji kepekaan; papan kilang bersyarat sampai PoC S01.",
    f"3) Kas {rp(TOT)} ≤ Rp1,5 juta; jalur kritis selesai W13 dengan float 1 minggu terhadap Monev B500."], size=12, align=L)
box(s, 0.78, 4.65, 5.8, 2.2, "Validasi masalah: menunggu jawaban", ["Pertanyaan dikirim 18 Des. 2026 kepada pembimbing industri (surel/WhatsApp): apakah alat uji ini berguna untuk menguji struktur kendali sebelum diterapkan ke DCS.",
    "Jawabannya dicatat apa adanya sebagai validasi pemangku kepentingan."], size=11, align=L, fill=HI, edge=RED, tcolor=RED)
table(s, 6.95, 1.85, 5.78, [["Kapan", "Langkah"], ["19 Des.", "Tinjauan pembimbing atas salindia ini"], ["20 Des. (EL4090, tenggat dosen)", "Pengumpulan B200–B300, tanda tangan pembimbing"],
    ["L2–L4 (libur)", "PoC: S01, S07, S12, S23"], ["W1–W7", "Rakit dan integrasi (B400)"], ["W7–W14", "Verifikasi dan validasi (B500)"]], [1.6, 4.18], size=11, rowh=0.42)
text(s, 6.95, 4.65, 5.78, 2.3, [[("Yang diminta dari pembimbing: ", {'bold': True}), "persetujuan diagram tingkat 0 (salindia 16), judul alat uji, arsitektur dua papan, dan angka kolom TA sebagai dasar B400."],
    [("Yang harus dipelajari tim: ", {'bold': True}), "pinmux dan perilaku waktu nyata papan kilang (≈ 1 minggu, WBS 2.1), reduksi model ke langkah tetap (≈ 2 minggu, WBS 2.1), kalibrasi rantai analog (≈ 1 minggu, WBS 2.2)."]], size=11)
note(s, "Tutup dengan kesimpulan dan permintaan persetujuan. Jangan menyebut validasi sebagai selesai.")

# ================= Appendix
# A. model numbers
s = F("Lampiran", "Lampiran A", "Angka model (masukan alat uji)", "[9] STATUS.md, soc_robust_design.json, dynamics.json, borders.json")
table(s, 0.78, 1.78, 11.95, [["Besaran", "Nilai", "Berkas"],
    ["Biaya terendah nominal J* (mode produksi tetap)", "18.219,95 USD/jam; daya poros 139,52 MW", "model/v10/STATUS.md"],
    ["Batasan aktif / arah bebas", "12 / 4", "STATUS.md"], ["Domain sah: kasus gangguan dengan optimum acuan", "23 dari 33; 10 lainnya tanpa optimum layak (kerugian = N/A)", "soc_robust_design.json"],
    ["Daerah operasi", "R1: 20 kasus, 4 CV bebas; R2: 3 kasus, 3 CV bebas", "soc_robust_design.json"], ["Pengukuran untuk c = Hy", "17", "soc_robust_design.json"],
    ["Rugi SOC, derau ukur saja (23 kasus)", "rerata 0,20; maks. 0,65 USD/jam", "soc_robust_design.json"],
    ["Rugi jarak aman (galat instrumen, T_LNG 0,4 K)", "maks. 147,9 USD/jam (0,81 %)", "soc_robust_design.json"],
    ["Konstanta waktu dan tunda loop", "τ 0,92–133,9 s; θ 0,28–3,97 s (11 loop)", "dynamics.json"],
    ["Kapasitas pada air laut 9 °C", "≈ 107,8 %; motor PR di batas mulai 104,0 %", "borders.json"]],
    [4.6, 4.6, 2.75], size=11, rowh=0.42)
text(s, 0.78, 6.15, 11.95, 0.8, "Galat ukur acak: seragam dalam ±batas instrumen tiap pengukuran, satu realisasi terburuk per kasus; metode rinci di soc_robust_design.json ('method'). Bukan hasil Monte Carlo dengan selang kepercayaan.", size=10, color=MUTED)
note(s, "Angka masukan dari model v10, disalin dari berkas hasil yang disebut.")

# B. Needs weights, AHP, HoQ
s = F("Lampiran", "Lampiran B", "Kebutuhan bertingkat dan asal bobot", "[1] Tabel A6; [31] Bab 3; [8]")
table(s, 0.78, 1.78, 5.6, [["", "C1", "C2", "C3", "C4", "C5", "Bobot"]] + [[f"C{i+1}"] + [("1/" + str(round(1/x)) if x < 1 else str(x)) for x in row] + [dec(NEEDS[[0,2,3,1,4][i]][4], 3)] for i, row in enumerate(B100_AHP)],
      [0.6, 0.8, 0.8, 0.8, 0.8, 0.8, 1.0], size=11, rowh=0.36, align_cols={j: C for j in range(1, 7)})
text(s, 0.78, 4.05, 5.6, 0.8, "Matriks berpasangan B100 (Tabel A6): λmaks 5,010, CI 0,0025, CR 0,002. C1 → N1, C2 → N3, C3 → N4, C4 → N2, C5 → N5.", size=10, color=MUTED)
bullets(s, 0.78, 4.8, 5.6, 2.2, ["Akar: alat uji sistem kendali pada perangkat nyata",
    "N1 kinerja: galat tunak, lewatan, waktu tunak · N2 batas: nol pelanggaran, injeksi gangguan · N3 waktu: pindai, latensi, BACKUP",
    "N4 penggunaan: status jelas, mode, tanpa laptop, portabel · N5 bukti: konfigurasi terekam, uji dapat diulang"], size=10)
rows = [["Kriteria", "Baris spesifikasi", "Σ bobot N", "Bobot"]]
raw = [sum(row_weight(x) for x in c[2]) for c in CRIT]
for c, r_, w_ in zip(CRIT, raw, W): rows.append([f"{c[0]} {c[1]}", f"{len(c[2])} baris", dec(r_, 3), dec(w_, 3)])
table(s, 6.7, 1.78, 6.03, rows, [2.9, 1.1, 1.0, 1.0], size=10, rowh=0.36, align_cols={2: R, 3: R})
text(s, 6.7, 4.45, 6.03, 2.5, ["Bobot kriteria = jumlah bobot kebutuhan (AHP B100) dari baris spesifikasi yang dicakup, dinormalkan (House of Quality ringkas, hubungan 1/0).",
    "Baris batasan B100 memakai rerata bobot kebutuhan.", "Dengan bobot = jumlah baris saja: A3 tetap teratas (" + dec(wsum(count_weights(CRIT), ARCH[2][3])) + ").",
    "Bobot papan (salindia 24) dihitung dengan cara yang sama dari baris S yang dicakup tiap kriteria B."], size=10)
note(s, "Bobot kriteria berasal dari bobot kebutuhan yang sudah ditetapkan dengan AHP di B100, bukan dari pilihan bebas tim.")

# C. Morphology, SCAMPER, discarded ideas, strengths
s = F("Lampiran", "Lampiran C", "Pembangkitan konsep dan kekuatan alternatif", "[8], [31] Bab 6–7")
rows = [["Fungsi", "Pilihan (* = A3)"]] + [[a, " · ".join(b)] for a, b in MORPH]
table(s, 0.78, 1.78, 6.0, rows, [2.0, 4.0], size=9, rowh=0.34)
table(s, 0.78, 4.55, 6.0, [["Ide yang dicatat", "Alasan gugur"]] + [list(d) for d in DISCARDED], [2.2, 3.8], size=9, rowh=0.35)
rows = [["Alt.", "Asal (SCAMPER)", "Kekuatan", "Kelemahan"]] + [[a[0], a[6], a[4], a[5]] for a in ARCH]
table(s, 7.05, 1.78, 5.68, rows, [0.45, 1.45, 1.8, 1.98], size=9, rowh=0.55)
text(s, 7.05, 5.2, 5.68, 1.7, ["Alternatif dibangkitkan dari matriks morfologi dan SCAMPER pada A3 sebagai acuan.",
    "Penelusuran paten (Google Patents, 18 Des. 2026: \u201chardware-in-the-loop test bench controller fault injection\u201d): ditemukan US 10.331.804 \u201cApparatus and method for testing an automatic control device\u201d, isi belum terbaca. Prinsip HIL sudah umum (FAT, OTS); alat ini tidak diklaim baru."], size=9, color=MUTED)
note(s, "Asal tiap alternatif, ide yang gugur, kekuatan dan kelemahan, dan catatan penelusuran paten yang jujur: satu hasil, belum terbaca, tanpa klaim kebaruan.")

# D. Tradeoff matrix
s = F("Lampiran", "Lampiran D", "Matriks tradeoff spesifikasi", "[31] Bab 3; [32] Bab 4")
table(s, 0.78, 1.78, 11.95, [["Pasangan", "Arah", "Akibat", "Keputusan"],
    ["S39 langkah ↓ ↔ S30 daya ↑", "−", "langkah lebih kecil butuh CPU lebih", "langkah 10 ms; mode daya dipilih di PoC"],
    ["S01 cadangan waktu ↑ ↔ S37 kesetiaan model ↑", "−", "model lebih rinci lebih lambat", "model langkah tetap; S37 TA 5 %"],
    ["S07 galat ↓ ↔ S05 latensi ↓", "−", "rerata lebih banyak sampel menambah tunda", "6 sampel, 10 ms filter, latensi 11 ms"],
    ["Filter fc ↓ ↔ derau ↓ ↔ tunda ↑", "−", "fc kecil menekan derau tetapi menambah tunda", "fc 15,9 Hz, τ 10 ms"],
    ["S21 rentang bias ↑ ↔ S20 ketepatan bias ↓", "−", "rentang lebar butuh resolusi sakelar lebih", "5 posisi, ±5 %"],
    ["S02 pindai ↓ ↔ S05 latensi ↓", "+", "pindai cepat juga menurunkan latensi", "100 ms, dipicu bingkai"],
    ["S30 daya ↑ ↔ S36 kenaikan suhu ↑", "−", "daya lebih menambah panas", "ventilasi bawah–atas"],
    ["S09 saluran analog ↑ ↔ kas ↑", "−", "tiap saluran menambah DAC/ADC", "4 ukur + 2 perintah"]],
    [3.6, 0.6, 3.9, 3.85], size=11, rowh=0.48, align_cols={1: C})
note(s, "Tradeoff yang tercatat dan keputusannya; ini juga atap House of Quality ringkas.")

# E. Justification per spec (2 slides)
for k, part in enumerate([SPECS[:15], SPECS[15:30], SPECS[30:]]):
    s = F("Lampiran", f"Lampiran E ({k+1}/3)", "Alasan dan sumber tiap spesifikasi", "lihat kolom Sumber; [ASUMSI] = ditetapkan tim, alasannya tertulis")
    rows = [["ID", "TA", "Alasan", "Sumber"]] + [[sp[0], sp[3], sp[10], sp[8]] for sp in part]
    table(s, 0.78, 1.7, 11.95, rows, [0.5, 1.4, 6.85, 3.2], size=9, rowh=0.3, bold_cols=(0,))
    note(s, "Setiap angka punya alasan; yang belum punya sumber luar ditandai [ASUMSI] dengan alasannya.")

# F. Verification per spec (3 slides)
for k, part in enumerate([SPECS[:15], SPECS[15:30], SPECS[30:]]):
    s = F("Lampiran", f"Lampiran F ({k+1}/3)", "Prosedur verifikasi tiap spesifikasi", "[7]; kondisi umum: " + KONDISI)
    rows = [["ID", "Prosedur", "Alat", "Lulus bila", "Ulangan"]] + [[sp[0], sp[5], sp[6], sp[7], str(RUNS[sp[0]])] for sp in part]
    table(s, 0.78, 1.7, 11.95, rows, [0.5, 5.0, 2.5, 2.5, 1.45], size=9, rowh=0.3, bold_cols=(0,))
    note(s, "Satu baris uji per spesifikasi: prosedur, alat, syarat lulus, dan jumlah ulangan. Contoh kasus uji: T-S07, tujuan galat saluran, langkah 11 titik, lulus bila semua ≤ 1 %.")

# G. DFMEA
s = F("Lampiran", "Lampiran G", "DFMEA ringkas", "[31] Bab 14; nilai S/O/D ilustratif [ASUMSI]")
rows = [["Modul", "Mode gagal", "Efek", "S", "O", "D", "RPN", "Kendali / tindakan"]] + [[a, b, c, s_, o_, d_, str(int(s_) * int(o_) * int(d_)), k_] for a, b, c, s_, o_, d_, k_ in DFMEA]
table(s, 0.78, 1.78, 11.95, rows, [0.6, 2.8, 2.4, 0.4, 0.4, 0.4, 0.55, 4.4], size=10, rowh=0.48, align_cols={3: C, 4: C, 5: C, 6: C})
text(s, 0.78, 6.3, 11.95, 0.6, "S keparahan, O kejadian, D deteksi (1–10). Tindakan diambil untuk S ≥ 8 meski RPN rendah. Nilai ditinjau ulang setelah PoC.", size=10, color=MUTED)
note(s, "DFMEA desain alat; berbeda dari panel gangguan, yang menyuntikkan gangguan untuk diukur.")

# H. Block schematic, layout, thermal
s = F("Lampiran", "Lampiran H", "Skema blok M4/M5, tata letak, dan termal", "[15], [16], [30] Bab 5–6")
bullets(s, 0.78, 1.8, 6.0, 3.0, ["Saluran ukur: MCP4728 (0x60, Vref internal 2,048 V × 2) → op-amp rail-to-rail pengikut tegangan → konektor → kabel terpilin 1 m → R 1 kΩ / C 10 µF → ADS1115 (0x48, ±4,096 V, 250 SPS)",
    "Saluran perintah: kebalikannya, DAC di papan pengendali, ADC di papan kilang",
    "Putus: sakelar seri + resistor tarik 100 kΩ ke 0 V, sehingga kabel putus terbaca di luar rentang hidup",
    "Bias: sakelar putar 5 posisi dengan pembagi resistor tetap, dijumlahkan di penyangga (tanpa potensiometer)",
    "PCB dua lapis: lapisan bawah bidang tanah; analog dan digital dipisah; kapasitor 100 nF di tiap IC; jalur I2C/UART jauh dari masukan analog",
    "Pentanahan: satu titik bintang di PCB sisi pengendali; tanah 19 V dan 5 V hanya bertemu di titik itu; kedua adaptor tidak dibumikan ganda"], size=9, spacing=2)
# top-view layout sketch, enclosure 250 x 190 mm (rear at the top), positions from src/hil.js
ox, oy, sc = 0.9, 4.88, 0.0098
box(s, ox, oy, 250 * sc, 190 * sc, "", None, fill=WHITE, edge=NAVY)
for nm, x0, y0, w0, h0 in [("papan kilang", 137, 26, 100, 79), ("PCB ADC/DAC", 8, 56, 100, 100), ("PCB panel (tegak)", 55, 163, 140, 12), ("ESP32", 15, 12, 54, 28)]:
    box(s, ox + x0 * sc, oy + y0 * sc, w0 * sc, h0 * sc, nm, None, tsize=7 if h0 < 20 else 8, fill=ROW)
text(s, ox + 1.75, oy - 0.25, 1.3, 0.25, "keluar udara (atas)", size=8, color=MUTED)
text(s, ox, oy + 190 * sc + 0.02, 3.4, 0.2, "pelat depan: layar OLED, tombol, panel gangguan", size=8, color=MUTED)
text(s, ox - 0.12, oy - 0.25, 2.0, 0.25, "tampak atas, 250 × 190 mm", size=8, bold=True, color=NAVY)
table(s, 7.05, 1.8, 5.68, [["Langkah termal", "Hasil"], ["Luas A = 2(0,25·0,19 + 0,25·0,08 + 0,19·0,08)", "0,165 m²"],
    ["Rapat daya maks. 26,2 W / A", "158 W/m²"], ["Kotak plastik tertutup, h ≈ 5,5 W/m²K", "ΔT ≈ 29 K"],
    ["Aliran V = P / (ρ c ΔT), ΔT 10 K, ρ Bandung 1,09", "8,6 m³/jam"], ["Lubang masuk dan keluar", "≈ 35 cm² tiap sisi"]], [3.9, 1.78], size=10, rowh=0.4)
text(s, 7.05, 4.4, 5.68, 2.5, ["Tinggi bebas di atas papan kilang: 47 mm di dalam kotak (80 − 21 = 59 mm dari tinggi luar).", "h ≈ 5,5 W/m²K adalah nilai konveksi alami lazim [30] [ASUMSI]; diperiksa dengan uji S36.",
    "Bahan kotak: ABS 3 mm dipilih (ringan, Wi-Fi tembus, mudah dibor); aluminium memberi pelindung EMI dan buang panas lebih baik, tetapi menghalangi Wi-Fi dan lebih berat (S32).",
    "Kaki 10 mm cukup untuk lubang masuk samping-bawah 35 cm²; kaki 30 mm tidak dipakai agar tinggi tetap ≤ 120 mm (S31).",
    "Gambar kotak dan templat bor pelat depan: salindia 52. Skema rinci dan gerber dibuat di B400 (WBS 3.1)."], size=10, color=MUTED)
note(s, "Skema blok dan perhitungan termal. Gambar rinci menyusul di B400; yang ada di sini cukup untuk memeriksa galat, pentanahan, dan panas.")

# H (lanjutan). Enclosure, front panel, ventilation: images from the website page #hil (src/hil.js)
if DRAFT >= 23:
    s = F("Lampiran", "Lampiran H", "Kotak, pelat depan, dan ventilasi", "[29], [30] Bab 5–6, [33]; BOM; ukuran lubang komponen [ASUMSI], diukur dengan jangka sorong sebelum mengebor")
    IMG = os.path.join(HERE, 'img')
    w3 = 5.85; h3 = w3 * 912 / 1336; wf = 5.75; hf = wf * 916 / 2000; xf = 13.333 - 0.6 - wf
    for f_, x_, w_, h_ in [('hil_3d.png', 0.78, w3, h3), ('hil_front.png', xf, wf, hf)]:
        pic = s.shapes.add_picture(os.path.join(IMG, f_), I(x_), I(1.72), I(w_), I(h_)); pic.line.color.rgb = RGBColor(0xD5, 0xDC, 0xE1); pic.line.width = Pt(0.5)
    B_ = lambda a, b: [(a, {'bold': True, 'color': NAVY}), b]
    text(s, 0.78, 1.72 + h3 + 0.14, w3, 1.0, [B_("Tampilan urai. ", "Tutup, pelat depan, dan papan dilepas; PCB hanya kotak batas. Biru udara masuk, merah keluar; kotak hijau = 15 mm bebas di atas kipas."),
        B_("Konektor berkunci beda jenis. ", "Belakang: J1 19 V DC barrel (M2), J2 5 V USB-C (M3). Kanan: J3 analog 12 kawat (6 sinyal + 6 balik), J4 RS-485 terpisah.")], size=10, color=MUTED, spacing=5)
    text(s, xf, 1.72 + hf + 0.18, wf, 2.4, [B_("Ukuran. ", "250 × 190 × 80 mm + kaki karet 10 mm, ABS 3 mm, IP20 (S31 TA ≤ 350 × 250 × 120). Massa ≈ 1,11 kg (S32 ≤ 2,5 kg)."),
        B_("Tata letak. ", "Papan kilang belakang-kanan (sisi keluar). PCB M4 100 × 100 mm datar di depan-kiri, 29 mm dari papan kilang. PCB M5 140 × 71 mm tegak di belakang sakelar panel gangguan, 58 mm dari papan kilang. ESP32 belakang-kiri."),
        B_("Tinggi bebas. ", "47 mm dari atas papan kilang ke tutup (lantai 3 + dudukan 6 + papan 21; tutup 3). Dari tinggi luar: 80 − 21 = 59 mm. Syarat ≥ 15 mm."),
        B_("Termal. ", "Konveksi alami lewat lubang saja ≈ 18 K, di atas S36 TA 15 K. Aliran 8,6 m³/jam untuk ΔT 10 K bergantung pada kipas papan kilang; arah aliran diperiksa di uji S36."),
        B_("Ventilasi Ø5 mm, pitch 8 mm. ", "Masuk 180 lubang = 35,3 cm² (lantai 16 × 7, dinding samping bawah 2 × 17 × 2). Keluar 180 lubang = 35,3 cm² (tutup 13 × 10 di atas papan kilang, dinding belakang atas 25 × 2).")], size=10, color=MUTED, spacing=5)
    note(s, "Bentuk fisik alat: kotak 250 × 190 × 80 mm, tata letak di dalam, pelat depan berlubang dengan datum kiri-bawah. Gambar 3D, templat bor, dan tabel cek ukur ada di situs, halaman Alat uji HIL.")

# I. Real plants, benchmark
s = F("Lampiran", "Lampiran I", "Cara kilang nyata menangani data, dan pembanding", "[3], [25]")
for i, (a, b) in enumerate([("Lapangan dan instrumen", "Papan kilang"), ("Pengendali DCS", "Papan pengendali"), ("Layar operator dan historian", "Layar, ponsel, log")]):
    y = 1.85 + i * 0.75
    box(s, 0.78, y, 3.6, 0.58, a, None, tsize=12, fill=WHITE)
    box(s, 5.9, y, 3.6, 0.58, b, None, tsize=12)
    arrow(s, 4.4, y + 0.29, 5.88, y + 0.29, "dicerminkan", lx=4.4, lw=1.5, size=9, lh=0.3)
text(s, 9.8, 1.9, 2.93, 2.6, "Pemancar lapangan mengirim 4–20 mA, HART, atau fieldbus ke kartu I/O DCS. Simulator pelatihan operator (OTS) dan uji penerimaan pabrik (FAT) memakai prinsip yang sama: kilang virtual melawan pengendali nyata.", size=10)
table(s, 0.78, 4.2, 11.95, [["Pembanding", "I/O analog nyata", "Menjalankan struktur SOC", "Keterbatasan untuk masalah ini", "Sumber"],
    ["Simulasi software-in-the-loop di PC", "tidak", "ya", "galat ADC, kabel, dan jitter tidak ada", "[3], [9]"],
    ["Studi SOC kilang LNG (simulasi)", "tidak", "ya", "komposisi refrigeran tetap; tanpa perangkat kendali nyata", "[11], [28]"],
    ["Rig HIL komersial (dSPACE, Speedgoat, OPAL-RT)", "ya, kelas industri", "ya, dengan pemrograman", "di luar batas kas; harga tidak dipublikasikan", "[25]"],
    ["PLC + simulator FAT", "ya", "terbatas (c = Hy, daerah)", "gugur G2 (kas)", "[25]"], ["Alat uji ini", "4 ukur + 2 perintah", "ya (berkas D3)", "prototipe TA, saluran terbatas", "S09, S10"]],
    [3.3, 1.7, 2.2, 3.85, 0.9], size=10, rowh=0.34)
text(s, 0.78, 6.45, 11.95, 0.4, "Kesimpulan: di antara pembanding yang kami periksa, tidak ada yang menguji struktur SOC kilang MFC pada perangkat kendali nyata dalam batas kas TA; ini batas penelusuran kami, bukan klaim kebaruan.", size=10, color=MUTED)
note(s, "Pembanding hanya konteks; kolom TA tidak ditarik ke kelas industri (catatan 17 Des.).")

# J. Development cost (ABC) and value flow
s = F("Lampiran", "Lampiran J", "Biaya pengembangan dan aliran nilai", "[1] (tarif bayangan Rp50.000/jam); WBS")
grp = {}
for w in WBS:
    if w[3]: grp.setdefault(w[0].split('.')[0], 0); grp[w[0].split('.')[0]] += w[3] * w[6] * 15
names = {w[0]: w[1] for w in WBS if w[3] is None}
rows = [["Aktivitas (WBS)", "Pemicu biaya", "Jam", "Biaya"]] + [[f"{k} {names[k]}", "jam kerja", str(v_), rp(v_ * 50000)] for k, v_ in grp.items()] + [["Total NRE tenaga kerja", "", str(hrs), rp(hrs * 50000)]]
table(s, 0.78, 1.78, 6.4, rows, [3.0, 1.2, 0.8, 1.4], size=10, rowh=0.38, hi_rows=(len(rows) - 1,), align_cols={2: R, 3: R})
bullets(s, 7.5, 1.8, 5.23, 5.0, ["Tim → pengguna peneliti: produk (alat uji) + informasi (log, indeks kinerja)",
    "Pengguna → tim: informasi (struktur kendali, umpan balik validasi)", "Pemasok → tim: produk (modul, PCB); tim → pemasok: uang",
    "Prodi dan penilai ↔ tim: informasi (spesifikasi, penilaian); Prodi: ruang dan alat ukur", "Kotak = pelaku; isi panah = apa yang mengalir"], size=11)
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
_wk = list(range(WBS_START, 17)); _load = {k: 0.0 for k in _wk}
for w in WBS:
    if not w[3]: continue
    es, ef, *_ = CP[w[0]]; span_ = [k for k in range(es, ef) if k != 8 or ef - es == 1] or [es]
    for k in span_: _load[k] += w[3] * w[6] * 15 / len(span_)
_cum = []; acc = 0
for k in _wk: acc += _load[k]; _cum.append(round(100 * acc / hrs, 1))
cd = CategoryChartData(); cd.categories = [wlabel(k) for k in _wk]; cd.add_series("Kumulatif rencana (%)", _cum)
ch = s.shapes.add_chart(XL_CHART_TYPE.LINE, I(0.78), I(4.6), I(6.4), I(2.35), cd).chart
ch.has_legend = False; ch.has_title = True; ch.chart_title.text_frame.text = "Kurva S: bobot kumulatif rencana (% dari " + str(hrs) + " jam-orang)"
ch.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(10)
ch.value_axis.maximum_scale = 100; ch.value_axis.minimum_scale = 0
ch.value_axis.tick_labels.font.size = Pt(8); ch.category_axis.tick_labels.font.size = Pt(7)
ch.plots[0].series[0].format.line.color.rgb = NAVY; ch.plots[0].series[0].smooth = False
note(s, "Biaya pengembangan per aktivitas dengan tarif bayangan B100 dan peta aliran nilai sederhana. Tidak ada angka penjualan.")

# K. ICD
s = F("Lampiran", "Lampiran K", "Antarmuka tautan digital (ICD ringkas)", "[30] Bab 6; perhitungan tim")
table(s, 0.78, 1.78, 11.95, [["Medan", "Ukuran", "Isi"], ["Awal", "2 B", "0xAA 0x55"], ["Urutan", "1 B", "0–255, berulang; lompat atau ulang = tidak sah"],
    ["Jenis", "1 B", "D1 ukur, D2 perintah, D3 konfigurasi, D4 log"], ["Panjang", "1 B", "jumlah byte data"], ["Data", "≤ 112 B", "float32 little-endian, urutan sesuai daftar sinyal; D3 dipotong per 112 B"],
    ["CRC", "2 B", "CRC-16/CCITT (polinomial 0x1021, awal 0xFFFF)"]], [1.6, 1.2, 9.15], size=11, rowh=0.4)
text(s, 0.78, 4.8, 11.95, 2.0, ["Fisik: RS-485 setengah dupleks, 460,8 kbaud 8N1; DE aktif 1 bit sebelum kirim; kabel 1 m pasangan terpilin; bias gagal-aman; tanpa terminasi karena panjang gelombang ≈ 650 m ≫ 1 m.",
    "Waktu: D1 120 B = 2,6 ms, D2 68 B = 1,5 ms, beban bus ≈ 4 % pada 10 Hz. Batas umur bingkai 200 ms. Pemetaan 31 ukuran (17 ke H) dan ≈ 16 perintah mengikuti daftar sinyal; versi ICD dicatat di hash D3."], size=11)
note(s, "ICD cukup untuk dua orang menulis perangkat lunak di dua sisi secara terpisah.")

# L. Document history, supervision, approval, licences
s = F("Lampiran", "Lampiran L", "Riwayat dokumen, bimbingan, persetujuan, dan lisensi", "[1], [4] subbab 4.1, 6.1; context/feedback")
table(s, 0.78, 1.78, 6.1, [["Draf", "Tanggal", "Isi"], ["06", "17 Des. 2026", "deck yang dipresentasikan"], ["07–08", "18 Des. 2026", "produk menjadi alat uji; papan kilang"],
    ["09–21", "18–19 Des. 2026", "tinjauan terhadap 13 acuan rancangan"], [str(DRAFT), "20 Des. 2026", "dokumen ini"]], [0.8, 1.5, 3.8], size=10, rowh=0.36)
table(s, 0.78, 3.75, 6.1, [["Tanggal", "Dokumen", "Dengan", "Hasil"], ["27 Nov. 2026", "B200", "pembimbing industri", "lingkup P&ID dan model"], ["28 Nov. 2026", "B200", "pembimbing industri (WA)", "batas produk, System 27"],
    ["4 Des. 2026", "B200/B300", "pembimbing industri", "air laut sebagai gangguan; format per peralatan"], ["17 Des. 2026", "B200/B300", "pembimbing akademik dan dosen", "presentasi; catatan 17 Des."]], [1.15, 0.95, 1.7, 2.3], size=9, rowh=0.34)
text(s, 0.78, 5.7, 6.1, 1.2, ["Wujud produk B100 rev. 2 (model virtual + pengendali fisik) diperbarui di B300 menjadi dua papan tertanam; B100 rev. 3 diperlukan.",
    "Disetujui: __________ (pembimbing), tanggal ______"], size=10)
table(s, 7.2, 1.78, 5.53, [["Perangkat lunak", "Lisensi"], ["CasADi 3.8.2", "LGPL-3.0+ (PyPI)"], ["IPOPT", "EPL-2.0 [ASUMSI, halaman proyek]"], ["ESP-IDF / FreeRTOS", "Apache-2.0 / MIT [ASUMSI]"],
    ["Berkas hasil", "\u201cmodel/simulasi, bukan data Hammerfest\u201d"]], [2.2, 3.33], size=10, rowh=0.38)
text(s, 7.2, 4.15, 5.53, 2.8, ["Manifes rilis tiap uji: commit repo, versi v10, berkas model, firmware, BOM/skema, skrip, log, checksum.",
    "Logbook kegiatan dicatat tiap pertemuan dan diperbarui sebelum tiap Monev (Pedoman 4.1); Pedoman meminta ≥ 3 bimbingan per dokumen.",
    "Etika: nilai tanpa sumber berlabel [ASUMSI]; hasil yang belum diukur ditulis belum diukur."], size=10, color=MUTED)
note(s, "Riwayat dan persetujuan sesuai Pedoman 6.1. Lembar tanda tangan ada di dokumen B200/B300.")

# M. Acronyms
s = F("Lampiran", "Lampiran M", "Daftar singkatan", None)
acr = [("ADC / DAC", "pengubah analog ke digital / digital ke analog"), ("AHP", "analytic hierarchy process"), ("BOM", "bill of materials, daftar bahan"),
       ("CV / MV", "variabel terkendali / variabel termanipulasi"), ("DCS", "distributed control system, sistem kendali terdistribusi"), ("DFMEA", "design failure mode and effects analysis"),
       ("FAT / OTS", "factory acceptance test / operator training simulator"), ("FF-1/2/3", "kendali rasio refrigeran pengisi"), ("HIL", "hardware-in-the-loop"),
       ("HoQ", "House of Quality"), ("ICD", "interface control document"), ("MFC", "mixed fluid cascade"), ("PI", "pengendali proporsional-integral"),
       ("PoC", "proof of concept, bukti konsep"), ("RTO", "real-time optimization"), ("SELV / ELV", "tegangan ekstra-rendah (aman) / extra-low voltage"),
       ("SOC", "self-optimizing control"), ("TRL", "technology readiness level"), ("WBS", "work breakdown structure"),
       ("c = Hy", "variabel terkendali gabungan: kombinasi pengukuran y dengan matriks H"), ("back-off", "jarak aman setpoint dari batas proses"), ("bts", "batasan B100 (kolom N register)")]
half = (len(acr) + 1) // 2
for k, part in enumerate([acr[:half], acr[half:]]):
    table(s, 0.78 + k * 6.05, 1.78, 5.9, [["Singkatan", "Arti"]] + [list(a) for a in part], [1.5, 4.4], size=10, rowh=0.36)
note(s, "Singkatan juga ditulis lengkap saat pertama muncul di salindia.")

# N. References
half = (len(REFS) + 1) // 2
for k, part in enumerate([REFS[:half], REFS[half:]]):
    s = F("Lampiran", f"Lampiran N ({k+1}/2)", "Referensi", None)
    text(s, 0.78, 1.75, 11.95, 5.2, part, size=10, color=INK, spacing=3)
    note(s, "Daftar referensi.")
