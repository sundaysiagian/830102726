# ---------- 31. Test plan and validation (B500)
s = F("Uji", "B500 (rencana)", "Rencana uji dan validasi", "[4], [7], [31] Bab 8, 15; [32] Bab 10")
stages = [("Uji unit", "M2–M6 terpisah, pakai stub (pengganti modul)"), ("Uji integrasi", "AI, AO, D1–D4"), ("Uji sistem", "T-S01…T-S45"), ("Uji ketahanan", "burn-in test 24 jam, lalu S29 8 jam")]
for i, (a, b) in enumerate(stages):
    x = 0.78 + i * 3.05
    box(s, x, 1.8, 2.6, 0.8, a, [b], size=10, tsize=12)
    if i < 3: arrow(s, x + 2.62, 2.2, x + 3.03, 2.2)
text(s, 0.78, 2.8, 5.8, 0.3, "Eksperimen inti: pengaruh gangguan sinyal pada kinerja kendali", size=13, bold=True, color=NAVY)
bullets(s, 0.78, 3.15, 5.8, 3.8, ["Faktor: jenis gangguan (4, S19) × besar bias (0, ±2,5, ±5% rentang) × skenario proses (3 rentang dari S43–S45)",
    "Respons utama: steady-state error, overshoot, settling time, pelanggaran batas. Respons tambahan: J − J* (untuk pembahasan)",
    "Pembanding: uji tanpa injeksi gangguan pada perangkat yang sama; selisih dianggap berarti bila > 2× keterulangan (S26)",
    "Tiap sel diulang 3 kali dengan urutan acak; seed noise dicatat. Dilaporkan: rerata, simpangan baku, min–maks, n, dan selang kepercayaan 95% (t, n − 1 = 2); n dinaikkan ke 5 bila waktu cukup",
    "Uji unit dengan stub: M3 diberi frame D1 dari generator di PC; M4 diberi catu presisi sebagai pengganti M2",
    "Urutan QA: periksa modul yang datang → uji kontinuitas sebelum diberi daya → self-test saat dinyalakan → kalibrasi tiap sesi → uji penerimaan S01–S45"], size=10)
text(s, 6.95, 2.8, 5.78, 0.3, "Validasi oleh pengguna dan penanganan kegagalan", size=13, bold=True, color=NAVY)
table(s, 6.95, 3.15, 5.78, [["Tingkat", "Kegiatan", "Status"], ["Masalah", "pembimbing industri menilai masalah dan kebutuhan", "dijawab 20 Des. 2026"],
    ["Ahli", "meninjau kolom TA dan Ideal", "berikutnya"], ["Prototipe", "menguji satu struktur kendali pada 3 skenario, menilai log", "B500"],
    ["Lapangan", "tidak dilakukan: alat tidak tersambung ke kilang", "di luar batas TA"]], [1.0, 3.0, 1.78], size=10, rowh=0.42, hi_rows=(1,))
text(s, 6.95, 5.4, 5.78, 1.5, ["Uji yang gagal dicatat di issue tracker repo → analisis akar masalah (5 why) → perbaikan → uji regresi pada kelompok uji terkait.",
    "Format kasus uji: ID, tujuan, prosedur, lulus/gagal, penguji, tanggal (contoh di Lampiran F)."], size=10, color=MUTED)
note(s, "Yang diukur di sini adalah kinerja kendali, bukan USD. Uji spesifikasi kita pisahkan dari uji untuk mencari batas alat. Di uji batas, gangguan dinaikkan sedikit demi sedikit, tetap dalam batas aman catu daya.")

# ---------- 32. Traceability
s = F("Uji", "B200, Lampiran E; B300, Lampiran F", "Matriks ketertelusuran", "B200 Tabel E1; B300 Tabel F1")
def ids(k): return ", ".join(sp[0] for sp in SPECS if sp[9] == k)
rows = [["Masalah → tujuan → kebutuhan → fungsi (B100)", "Spesifikasi (B200)", "Elemen desain (B300)"],
    ["P1 → O1 → N1 Kinerja ekonomi → F1 Penyesuaian operasi", ids("N1"), "M2.1 model dinamik; M2.3 skenario; M3 siklus 100 ms/1 s; M2 Δt 50 ms; M3.2–M3.5; M4 rantai sinyal; M3.1 kalibrasi"],
    ["P2 → O2 → N2 Pemenuhan batas proses (gugur) → F2 Pembatasan operasi", ids("N2"), "M3.2 aturan daerah, M3.3 selektor; M3.2–M3.5; M2.1 model dinamik; M3.3 selektor kapasitas, M2.3 skenario; M4 rantai sinyal; M3.1 kalibrasi; M5 panel gangguan; M2.4 injeksi"],
    ["P3 → O3 → N3 Perintah tepat waktu (gugur) → F3 Pembaruan perintah", ids("N3"), "M2.1 model dinamik; M2 Δt 50 ms; M3 siklus 100 ms/1 s; M4 rantai sinyal; M3.1 kalibrasi"],
    ["P4 → O4 → N4 Kemudahan penggunaan → F4 Status dan mode", ids("N4"), "M1 enclosure, kartu petunjuk; M2.5 file dan ponsel; M3.6 log; M3 layar dan LED; M3.1 validasi, M3.5 mode; M3.3 tracking PI"],
    ["P5 → O5 → N5 Bukti kinerja → F5 Perekaman hasil", ids("N5"), "M2.5 file dan ponsel; M3.6 log; M2.6 indeks kinerja; M6 daya; M1 enclosure"],
    ["Batasan B100", ids("Batasan"), "M6 daya; M1 enclosure"]]
table(s, 0.78, 1.78, 11.95, rows, [3.6, 3.15, 5.2], size=10, rowh=0.6, bold_cols=(0,))
text(s, 0.78, 6.15, 11.95, 0.7, "Setiap spesifikasi S01–S45 diverifikasi oleh uji T-S01…T-S45 di B500. Tidak ada kebutuhan tanpa spesifikasi, dan tidak ada spesifikasi tanpa asal.", size=11, color=MUTED)
note(s, "Tabel ini menelusuri tiap masalah B100 ke spesifikasi B200 dan elemen desain B300; uji B500 memakai nomor yang sama (T-Sxx).")

# ---------- 33. WBS
def _wbs_rows(lo, hi):
    rows = [["ID", "Kegiatan", "PIC", "Mgg", "Bobot", "Pendahulu", "Mulai–selesai", "Float", "Keluaran"]]; hl = []
    ids = [w[0] for w in WBS]
    for i, w in enumerate(WBS[lo:hi]):
        if i == 0 and w[3] is not None:
            ph = next(x for x in WBS if x[0] == w[0].split(".")[0])
            rows.append([ph[0], ph[1] + " (lanjutan)", "", "", "", "", "", "", ""]); hl.append(len(rows) - 1)
        if w[3] is None:
            ph_h = sum(x[3] * x[6] * 15 for x in WBS if x[3] and x[0].split(".")[0] == w[0])
            rows.append([w[0], w[1], "", "", f"{100 * ph_h / hrs:.1f}%".replace(".", ","), "", "", "", ""]); hl.append(len(rows) - 1); continue
        es, ef, ls, lf, fl = CP[w[0]]
        rows.append([w[0], w[1], w[2], str(w[3]), f"{100 * w[3] * w[6] * 15 / hrs:.1f}%".replace(".", ","), ", ".join(w[4]) or "–", f"{wlabel(es)}–{wlabel(ef-1)}", str(fl), w[5]])
    return rows, hl
_cut = [w[0] for w in WBS].index("3.6")
for k, ph in enumerate(((0, _cut), (_cut, len(WBS)))):
    s = F("Jadwal", f"B300, Subbab 4: WBS ({k+1}/2)", "Struktur rincian kerja (WBS)", "[4] subbab 4.2, 7.2; EL4091 W1 = 18 Jan. 2027 [ASUMSI]")
    rows, hl = _wbs_rows(*ph)
    table(s, 0.78, 1.7, 11.95, rows, [0.5, 3.8, 0.5, 0.4, 0.65, 1.0, 1.1, 0.5, 2.5], size=9, rowh=0.25, bold_cols=(0,), hi_rows=tuple(hl))
    text(s, 0.78, 6.55, 11.95, 0.4, f"B = Bennaya, Y = Yoga. Beban rencana {hrs} jam-orang (≈ {round(hrs/40)} jam/orang/minggu selama 20 minggu; Pedoman ≥ 15). L1–L4 = libur semester 21 Des.–17 Jan. Mgg = durasi (minggu). Float (minggu) dihitung terhadap tenggat Pedoman. Bobot = jam-orang kegiatan / total.", size=9, color=MUTED)
    note(s, "WBS ini bertingkat. Tiap kegiatan punya PIC, durasi, pendahulu, float, dan keluaran. Float dihitung dengan metode jalur kritis terhadap tiga tenggat: Monev B400 (W7), Monev B500 (W14), dan tanda tangan B-series (W16)." if k == 0 else
            "Bagian kedua: fase verifikasi dan penutup. Jalur kritis melewati 4.1.1, 4.1.2, dan 4.4. Libur Idulfitri (W8) jatuh di tengah kegiatan 4.1.")

# ---------- 34. Gantt
s = F("Jadwal", "B300, Subbab 4 (Gambar 6)", "Gantt sampai B500", "[4] subbab 7.2; [34]; jalur kritis dari WBS")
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
    text(s, gx + gw * (es - W0) / span, y, max(0.42, gw * (ef - es) / span), rh, f"{w[3]} mgg" + (" +1" if ef - es > w[3] else ""), size=7, bold=True, color=WHITE, align=C, anchor=MSO_ANCHOR.MIDDLE)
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
text(s, 0.78, 6.84, 11.95, 0.2, "Angka di batang = durasi (mgg = minggu; +1 = melewati libur Idulfitri). Merah = jalur kritis (float ≤ 1 minggu): 2.2 → 3.1 → 3.2 → 3.7 → 3.8 → 3.9 → 4.1.1 → 4.1.2 → 4.4 → 5.1 → 5.2. Biru muda = float. Abu-abu = libur.", size=7.5, color=MUTED)
note(s, "Gantt per minggu, dari libur semester sampai W16. Tenggat mengikuti Pedoman 7.2: Monev B400 di W7, Monev B500 di W14, dan B-series ditandatangani di W16. "
        "Idulfitri 2027 diperkirakan jatuh 9 Maret (KHGT), di minggu W8, sehingga uji verifikasi bertambah satu minggu.")

# ---------- 35. Risks and limits
s = F("Jadwal", "B300, Lampiran E", "Risiko proyek dan batas produk", "[3], [31] Bab 4, 14")
rows = [["Risiko", "P", "D", "P×D", "Pemicu", "Mitigasi", "PJ"]] + [[a, str(p), str(i), str(p * i), t, m, o] for a, p, i, t, m, o in RISKS]
table(s, 0.78, 1.78, 11.95, rows, [2.3, 0.35, 0.35, 0.5, 3.0, 4.75, 0.5], size=9, rowh=0.34, align_cols={1: C, 2: C, 3: C, 6: C})
text(s, 0.78, 5.85, 11.95, 1.1, [[("Batas produk: ", {'bold': True}), "target TRL 4, yaitu teknologi sudah diuji di lab; offline, tidak tersambung ke kilang dan tidak memakai data kilang; model dinamik mendekati v10 dengan error yang dibatasi S37–S38; tanpa sertifikasi. Alat selalu berlabel konsep dan tidak dipakai untuk keputusan operasi kilang."],
    "P = peluang, D = dampak, skala 1–5 [ASUMSI]; PJ = penanggung jawab."], size=11)
note(s, "Tiap risiko proyek punya pemicu, mitigasi, dan penanggung jawab (PJ). Bahaya dari produknya sendiri kami pisahkan ke DFMEA.")

# ---------- 36. Estimated impact (discussion)
s = F("Dampak", "B200, Lampiran C (bukan spesifikasi)", "Perkiraan dampak", "[9]; 8.000 jam/tahun [ASUMSI]")
stats = [("0,65", "USD/jam", "rugi terburuk SOC, hanya noise ukur"), ("281,4", "USD/jam", "rugi terburuk, back-off + error ukur acak, T_LNG 0,4 K (1,54% J*)"),
         ("417,2", "USD/jam", "rugi terburuk yang sama pada T_LNG 0,6 K (2,29% J*)")]
for i, (v_, u, l) in enumerate(stats):
    x = 0.78 + i * 4.05
    text(s, x, 1.9, 3.8, 0.9, [[(v_, {'size': 40, 'bold': True, 'color': RED if i == 2 else NAVY}), (" " + u, {'size': 15, 'color': MUTED})]])
    text(s, x, 2.85, 3.7, 0.8, l, size=12)
box(s, 0.78, 3.85, 11.95, 1.75, "Cara membaca", ["Bila alat uji menunjukkan bahwa rantai sinyal fisik menghasilkan error setara 0,6 K, bukan 0,4 K, kerugian terburuk naik sekitar 136 USD/jam. Pada 8.000 jam operasi per tahun [ASUMSI], nilai maksimumnya sekitar 1,09 juta USD per tahun, tanpa diskonto.",
    "Angka ini gambaran skala, bukan janji penghematan; hasil sebenarnya bergantung pada kilang dan prosedur operasi standarnya."], size=12, align=L)
text(s, 0.78, 5.8, 11.95, 1.0, "Angka berasal dari model v10, bukan dari kilang. Biaya terendah nominal J* = 18.219,95 USD/jam (bahan bakar 11.663,05 + CO₂ 6.556,90). Penghematan dari pengaturan komposisi refrigeran: 163,25 USD/jam (0,90% J*).", size=11, color=MUTED)
note(s, "Ini SP1 dari B100. Kita taruh di bagian akhir sebagai bahan pembahasan, sesuai Catatan bimbingan 17 Des. Angka ini bukan spesifikasi dan tidak diuji di B500.")

# ---------- 37. Conclusion and next steps
s = F("Dampak", "Ringkasan", "Kesimpulan dan rencana berikutnya", "[3], [4] subbab 6.1, 7.2")
box(s, 0.78, 1.85, 5.8, 2.6, "Kesimpulan", ["1) Produk: alat uji HIL. B200 menetapkan 45 spesifikasi alat (S01–S45), 19 di antaranya wajib lulus.",
    f"2) Dari lima arsitektur yang dibandingkan, arsitektur A3 dipilih dengan skor {dec(wsum(W, ARCH[2][3]))}; board kilang masih bersyarat sampai waktu hitungnya diukur pada PoC.",
    f"3) Error saluran ukur 3,24 mV (0,11% rentang), perintah keluar 11,1 ms setelah data valid, daya maksimum 26,0 W, anggaran tunai {rp(TOT)} dari batas Rp1,5 juta; jalur kritis selesai satu minggu sebelum Monev B500."], size=12, align=L)
box(s, 0.78, 4.65, 5.8, 2.2, "Validasi masalah: dijawab 20 Des. 2026", ["Jawaban pembimbing industri, dicatat apa adanya:",
    "“Hi Ben dan Yoga, menurut saya test bench ini produk yang menarik yang saya rasa sudah sejalan dengan diskusi saya di awal-awal dengan Pak Nur. Saya ada terfikir beberap masukan. Tapi, untuk tahap sekarang, kita construct dulu apa yang sudah direncanakan ini.”"], size=10, align=L, fill=WHITE)
table(s, 6.95, 1.85, 5.78, [["Kapan", "Kegiatan"], ["20 Des. 2026", "B200 rev. 003 dan B300 rev. 002 ditandatangani"], ["L2–L4 (libur)", "PoC: S01, S07, S08, S05, S12, S23"],
    ["W1", "PoC demonstrasi end-to-end: 1 loop tertutup (T_LNG)"], ["W1–W7", "Implementasi; Monev B400 (W7)"], ["W7–W14", "Pengujian; Monev B500 (W14)"], ["W16", "Dokumen B ditandatangani"]], [1.6, 4.18], size=11, rowh=0.5)
note(s, "Tutup dengan tiga kesimpulan dan rencana berikutnya. Validasi masalah sudah dijawab pembimbing industri pada 20 Des. 2026: alat uji dinilai menarik dan sejalan dengan diskusi awal; masukan lanjutan menyusul, dan untuk tahap ini yang direncanakan dibangun dulu.")

# ================= Appendix
# A. model numbers
s = F("Lampiran", "Lampiran A", "Angka model (masukan alat uji)", "[9] STATUS.md, soc_robust_design.json, dynamics.json, borders.json")
table(s, 0.78, 1.78, 11.95, [["Besaran", "Nilai", "File"],
    ["Biaya minimum J* pada kondisi nominal (produksi tetap)", "18.219,95 USD/jam; daya poros 139,52 MW", "model/v10/STATUS.md"],
    ["Batasan aktif / derajat kebebasan tersisa", "12 / 4", "STATUS.md"], ["Kasus gangguan yang punya optimum acuan (domain valid)", "23 dari 33; 10 lainnya tidak punya optimum layak (rugi = N/A)", "soc_robust_design.json"],
    ["Daerah operasi", "R1: 20 kasus, 4 derajat kebebasan (4 CV SOC); R2: 3 kasus, 3", "soc_robust_design.json"], ["Pengukuran untuk c = Hy", "17", "soc_robust_design.json"],
    ["Rugi SOC, hanya noise ukur (23 kasus)", "rerata 0,20; maks. 0,65 USD/jam", "soc_robust_design.json"],
    ["Rugi back-off saja (error instrumen, T_LNG 0,4 K)", "maks. 147,9 USD/jam (0,81%)", "soc_robust_design.json"],
    ["Rugi back-off + error ukur acak (T_LNG 0,4 K)", "maks. 281,4 USD/jam (1,54%)", "soc_robust_design.json"],
    ["Konstanta waktu dan waktu tunda loop", "τ 0,92–133,9 s; θ 0,28–3,97 s (11 loop)", "dynamics.json"],
    ["Kapasitas pada air laut 9 °C", "≈ 107,8%; motor PR mencapai batas mulai 104,0%", "borders.json"]],
    [4.6, 4.6, 2.75], size=11, rowh=0.4)
text(s, 0.78, 6.45, 11.95, 0.5, "Error ukur acak diambil dari distribusi seragam dalam ±batas akurasi tiap instrumen; tiap kasus memakai satu sampel terburuk. Metode rinci ada di soc_robust_design.json ('method'). Ini bukan hasil Monte Carlo dengan selang kepercayaan.", size=10, color=MUTED)
note(s, "Semua angka di sini adalah masukan dari model v10, disalin langsung dari file hasil yang disebut di kolom kanan.")

# B. Needs weights, AHP, HoQ
s = F("Lampiran", "Lampiran B", "Hierarki kebutuhan dan asal bobot", "[1] Tabel A6; [31] Bab 3; [8]")
table(s, 0.78, 1.78, 5.6, [["", "C1", "C2", "C3", "C4", "C5", "Bobot"]] + [[f"C{i+1}"] + [("1/" + str(round(1/x)) if x < 1 else str(x)) for x in row] + [dec(NEEDS[[0,2,3,1,4][i]][4], 3)] for i, row in enumerate(B100_AHP)],
      [0.6, 0.8, 0.8, 0.8, 0.8, 0.8, 1.0], size=11, rowh=0.36, align_cols={j: C for j in range(1, 7)})
text(s, 0.78, 4.05, 5.6, 0.8, "Matriks perbandingan berpasangan B100 (Tabel A6): λmaks 5,010, CI 0,0025, CR 0,002. C1 → N1, C2 → N3, C3 → N4, C4 → N2, C5 → N5.", size=10, color=MUTED)
bullets(s, 0.78, 4.8, 5.6, 2.2, ["Puncak hierarki: alat uji sistem kendali pada perangkat keras sungguhan",
    "N1 kinerja: steady-state error, overshoot, settling time · N2 batas: nol pelanggaran, injeksi gangguan · N3 waktu: siklus scan, latensi, BACKUP",
    "N4 penggunaan: status jelas, mode, tanpa laptop, portabel · N5 bukti: konfigurasi terekam, uji dapat diulang"], size=10)
rows = [["Kriteria", "Baris spesifikasi", "Σ bobot N", "Bobot"]]
raw = [sum(row_weight(x) for x in c[2]) for c in CRIT]
for c, r_, w_ in zip(CRIT, raw, W): rows.append([f"{c[0]} {c[1]}", f"{len(c[2])} baris", dec(r_, 3), dec(w_, 3)])
table(s, 6.7, 1.78, 6.03, rows, [2.9, 1.1, 1.0, 1.0], size=10, rowh=0.36, align_cols={2: R, 3: R})
text(s, 6.7, 4.45, 6.03, 2.5, ["Bobot kriteria = jumlah bobot kebutuhan (AHP B100) dari baris spesifikasi yang dicakup kriteria itu, lalu dinormalkan (House of Quality ringkas, hubungan 1/0).",
    "Baris batasan B100 memakai rerata bobot kebutuhan.", "Bila bobot hanya dihitung dari jumlah baris, A3 tetap teratas (" + dec(wsum(count_weights(CRIT), ARCH[2][3])) + ").",
    "Bobot pemilihan board (slide 24) dihitung dengan cara yang sama dari baris S yang dicakup tiap kriteria B."], size=10)
note(s, "Bobot kriteria diturunkan dari bobot kebutuhan hasil AHP di B100, jadi bukan angka yang dipilih bebas oleh tim.")

# C. Morphology, SCAMPER, discarded ideas, strengths
s = F("Lampiran", "Lampiran C", "Asal konsep dan perbandingan alternatif", "[8], [31] Bab 6–7")
rows = [["Fungsi", "Pilihan (* = A3)"]] + [[a, " · ".join(b)] for a, b in MORPH]
table(s, 0.78, 1.78, 6.0, rows, [2.0, 4.0], size=9, rowh=0.34)
table(s, 0.78, 4.55, 6.0, [["Ide yang dicatat", "Alasan gugur"]] + [list(d) for d in DISCARDED], [2.2, 3.8], size=9, rowh=0.35)
rows = [["Alt.", "Asal (SCAMPER)", "Kekuatan", "Kelemahan"]] + [[a[0], a[6], a[4], a[5]] for a in ARCH]
table(s, 7.05, 1.78, 5.68, rows, [0.45, 1.45, 1.8, 1.98], size=9, rowh=0.55)
text(s, 7.05, 5.2, 5.68, 1.7, ["Alternatif disusun dari matriks morfologi, lalu dengan SCAMPER memakai A3 sebagai titik awal.",
    "Pencarian paten (Google Patents, 18 Des. 2026: \u201chardware-in-the-loop test bench controller fault injection\u201d): ditemukan US 10.331.804 \u201cApparatus and method for testing an automatic control device\u201d; isinya belum dibaca. Prinsip HIL sudah umum (FAT, OTS), jadi alat ini tidak diklaim sebagai hal baru."], size=9, color=MUTED)
note(s, "Slide ini menunjukkan asal tiap alternatif, ide yang gugur beserta alasannya, kekuatan dan kelemahan tiap alternatif, serta hasil pencarian paten apa adanya: satu paten ditemukan, isinya belum dibaca, dan kami tidak mengklaim kebaruan.")

# D. Tradeoff matrix
s = F("Lampiran", "Lampiran D", "Matriks tradeoff spesifikasi", "[31] Bab 3; [32] Bab 4")
table(s, 0.78, 1.78, 11.95, [["Pasangan", "Arah", "Akibat", "Keputusan"],
    ["S39 Δt ↓ ↔ S30 daya ↑", "−", "Δt lebih kecil butuh CPU lebih besar", "Δt 50 ms; mode daya dipilih saat PoC"],
    ["S01 cadangan waktu ↑ ↔ S37 akurasi model ↑", "−", "model lebih rinci, hitungan lebih lambat", "model dengan Δt tetap; S37 TA 5%"],
    ["S07 error ↓ ↔ S05 latensi ↓", "−", "merata-ratakan lebih banyak sampel menambah tunda", "6 sampel, filter 10 ms; latensi S05 11 ms, tunda jalur ukur ≈ 0,13 s"],
    ["Filter fc ↓ ↔ noise ↓ ↔ tunda ↑", "−", "fc kecil meredam noise tetapi menambah tunda", "fc 15,9 Hz, τ 10 ms"],
    ["S21 rentang bias ↑ ↔ S20 akurasi bias ↓", "−", "rentang lebar butuh sakelar dengan resolusi lebih halus", "5 posisi, ±5%"],
    ["S02 siklus scan ↓ ↔ S05 latensi ↓", "+", "siklus scan lebih cepat juga menurunkan latensi", "100 ms, dipicu frame"],
    ["S30 daya ↑ ↔ S36 kenaikan suhu ↑", "−", "daya lebih besar menambah panas", "ventilasi bawah–atas"],
    ["S09 saluran analog ↑ ↔ anggaran ↑", "−", "tiap saluran menambah DAC/ADC", "4 ukur + 2 perintah"]],
    [3.6, 0.6, 3.9, 3.85], size=11, rowh=0.48, align_cols={1: C})
note(s, "Daftar tradeoff antarspesifikasi dan keputusan kami untuk tiap pasangan. Tabel ini sekaligus menjadi atap House of Quality versi ringkas.")

# E. Justification per spec (2 slides)
for k, part in enumerate([SPECS[:15], SPECS[15:30], SPECS[30:]]):
    s = F("Lampiran", f"Lampiran E ({k+1}/3)", "Alasan dan sumber tiap spesifikasi", "lihat kolom Sumber; [ASUMSI] = ditetapkan tim, alasannya tertulis")
    rows = [["ID", "TA", "Alasan", "Sumber"]] + [[sp[0], sp[3], sp[10], sp[8]] for sp in part]
    table(s, 0.78, 1.7, 11.95, rows, [0.5, 1.4, 6.85, 3.2], size=9, rowh=0.3, bold_cols=(0,))
    note(s, "Setiap angka punya alasan. Angka yang belum punya sumber luar ditandai [ASUMSI], dan alasannya tetap ditulis.")

# F. Verification per spec (3 slides)
for k, part in enumerate([SPECS[:15], SPECS[15:30], SPECS[30:]]):
    s = F("Lampiran", f"Lampiran F ({k+1}/3)", "Prosedur verifikasi tiap spesifikasi", "[7]; kondisi umum: " + KONDISI)
    rows = [["ID", "Prosedur", "Alat", "Lulus bila", "Jumlah percobaan"]] + [[sp[0], sp[5], sp[6], sp[7], str(RUNS[sp[0]])] for sp in part]
    table(s, 0.78, 1.7, 11.95, rows, [0.5, 5.0, 2.5, 2.5, 1.45], size=9, rowh=0.3, bold_cols=(0,))
    note(s, "Satu baris uji untuk tiap spesifikasi: prosedur, alat, syarat lulus, dan jumlah percobaan. Contoh kasus uji T-S07: tujuannya mengukur error saluran, prosedurnya 11 titik ukur, dan lulus bila semua titik ≤ 1%.")

# G. DFMEA
s = F("Lampiran", "Lampiran G", "DFMEA ringkas", "[31] Bab 14; nilai S/O/D ilustratif [ASUMSI]")
rows = [["Modul", "Mode gagal", "Efek", "S", "O", "D", "RPN", "Pengendalian / tindakan"]] + [[a, b, c, s_, o_, d_, str(int(s_) * int(o_) * int(d_)), k_] for a, b, c, s_, o_, d_, k_ in DFMEA]
table(s, 0.78, 1.78, 11.95, rows, [0.6, 2.8, 2.4, 0.4, 0.4, 0.4, 0.55, 4.4], size=10, rowh=0.48, align_cols={3: C, 4: C, 5: C, 6: C})
text(s, 0.78, 6.3, 11.95, 0.6, "S = keparahan (severity), O = kemungkinan terjadi (occurrence), D = sulitnya terdeteksi (detection), skala 1–10. Untuk S ≥ 8, tindakan tetap diambil walau RPN rendah. Nilai ditinjau ulang setelah PoC.", size=10, color=MUTED)
note(s, "DFMEA ini membahas kegagalan pada desain alat itu sendiri. Jangan dicampur dengan panel gangguan, yang sengaja menyuntikkan gangguan untuk diukur efeknya.")

# H. Block schematic, layout, thermal
s = F("Lampiran", "Lampiran H (1/2)", "Diagram blok M4/M5, tata letak, dan termal", "[15], [16], [30] Bab 5–6")
bullets(s, 0.78, 1.8, 6.0, 3.0, ["Saluran ukur: MCP4725, satu modul per sinyal (0x60/0x61, referensi VDD 3,3 V) → op-amp rail-to-rail sebagai voltage follower → konektor → kabel twisted pair 1 m → R 1 kΩ / C 10 µF → ADS1115 (0x48, ±4,096 V, 250 SPS)",
    "Saluran perintah: arah sebaliknya; DAC di board pengendali, ADC di board kilang",
    "Kabel putus (open circuit): sakelar seri + resistor pull-up 100 kΩ ke 3,3 V di masukan ADC; kabel putus terbaca ≈ 3,3 V, di atas rentang kerja 0–3,0 V. Pembagi 1 kΩ / 100 kΩ linear, jadi efeknya hilang saat kalibrasi",
    "Bias: sakelar putar 5 posisi dengan pembagi resistor tetap, ditambahkan oleh penguat penjumlah op-amp non-inverting setelah DAC (tanpa potensiometer); tanpa catu negatif, bias negatif diuji pada titik operasi ≥ 0,15 V",
    "PCB dua lapis: lapisan bawah ground plane; bagian analog dan digital dipisah; kapasitor 100 nF di tiap IC; jalur I2C/UART dijauhkan dari input analog",
    "Grounding: star ground (satu titik) di PCB sisi pengendali; ground 19 V dan 5 V hanya bertemu di titik itu; kedua adaptor tidak membentuk ground loop"], size=9, spacing=2)
# top-view layout sketch, enclosure 250 x 190 mm (rear at the top), positions from src/hil.js
ox, oy, sc = 0.9, 4.88, 0.0098
box(s, ox, oy, 250 * sc, 190 * sc, "", None, fill=WHITE, edge=NAVY)
for nm, x0, y0, w0, h0 in [("board kilang", 137, 26, 100, 79), ("PCB ADC/DAC", 8, 56, 100, 100), ("PCB panel (tegak)", 55, 163, 140, 12), ("ESP32", 15, 12, 54, 28)]:
    box(s, ox + x0 * sc, oy + y0 * sc, w0 * sc, h0 * sc, nm, None, tsize=7 if h0 < 20 else 8, fill=ROW)
text(s, ox + 1.75, oy - 0.25, 1.3, 0.25, "udara keluar (atas)", size=8, color=MUTED)
text(s, ox, oy + 190 * sc + 0.02, 3.4, 0.2, "panel depan: layar OLED, tombol, panel gangguan", size=8, color=MUTED)
text(s, ox - 0.12, oy - 0.25, 2.0, 0.25, "tampak atas, 250 × 190 mm", size=8, bold=True, color=NAVY)
table(s, 7.05, 1.8, 5.68, [["Perhitungan termal", "Hasil"], ["Luas A = 2(0,25·0,19 + 0,25·0,08 + 0,19·0,08)", "0,165 m²"],
    ["Kerapatan daya maks. 26,0 W / A", "158 W/m²"], ["Casing plastik tertutup, h ≈ 5,5 W/m²K", "ΔT ≈ 29 K"],
    ["Debit udara V = P / (ρ c ΔT), ΔT 10 K, ρ Bandung 1,09", "8,6 m³/jam"], ["Lubang masuk dan keluar", "≈ 35 cm² tiap sisi"]], [3.9, 1.78], size=10, rowh=0.4)
text(s, 7.05, 4.4, 5.68, 2.5, ["Ruang bebas di atas board kilang: 47 mm di dalam enclosure (80 − 21 = 59 mm bila dihitung dari tinggi luar).", "h ≈ 5,5 W/m²K adalah nilai lazim konveksi alami [30] [ASUMSI]; diperiksa lewat uji S36.",
    "Bahan casing: ABS 3 mm (ringan, tembus Wi-Fi, mudah dibor). Aluminium lebih baik untuk pelindung EMI dan membuang panas, tetapi menghalangi Wi-Fi dan lebih berat (S32).",
    "Kaki 10 mm sudah cukup untuk lubang masuk 35 cm² di samping-bawah; kaki 30 mm tidak dipakai agar tinggi total tetap ≤ 120 mm (S31).",
    "Gambar enclosure dan templat bor panel depan: slide 52. Skematik rinci dan file gerber dibuat di B400 (WBS 3.1)."], size=10, color=MUTED)
note(s, "Diagram blok dan perhitungan termal. Gambar rinci menyusul di B400; yang ada di sini sudah cukup untuk memeriksa error, grounding, dan panas.")

# H (lanjutan). Enclosure, front panel, ventilation: images from the website page #hil (src/hil.js)
if DRAFT >= 23:
    s = F("Lampiran", "Lampiran H (2/2)", "Enclosure, panel depan, dan ventilasi", "[29], [30] Bab 5–6, [33]; BOM; ukuran lubang komponen [ASUMSI], diukur dengan jangka sorong sebelum mengebor")
    IMG = os.path.join(HERE, 'img')
    w3 = 5.85; h3 = w3 * 912 / 1336; wf = 5.75; hf = wf * 916 / 2000; xf = 13.333 - 0.6 - wf
    for f_, x_, w_, h_ in [('hil_3d.png', 0.78, w3, h3), ('hil_front.png', xf, wf, hf)]:
        pic = s.shapes.add_picture(os.path.join(IMG, f_), I(x_), I(1.72), I(w_), I(h_)); pic.line.color.rgb = RGBColor(0xD5, 0xDC, 0xE1); pic.line.width = Pt(0.5)
    B_ = lambda a, b: [(a, {'bold': True, 'color': NAVY}), b]
    text(s, 0.78, 1.72 + h3 + 0.14, w3, 1.0, [B_("Exploded view. ", "Tutup, panel depan, dan board dilepas; PCB digambar sebagai kotak sederhana saja. Biru = udara masuk, merah = keluar; kotak hijau = ruang bebas 15 mm di atas kipas."),
        B_("Konektor berkunci, jenisnya berbeda-beda. ", "Belakang: J1 19 V DC barrel (M2), J2 5 V USB-C (M3). Kanan: J3 analog 12 kawat (6 sinyal + 6 return), J4 UART 4 pin (TX, RX, 2 × GND) terpisah.")], size=10, color=MUTED, spacing=5)
    text(s, xf, 1.72 + hf + 0.18, wf, 2.4, [B_("Ukuran. ", "250 × 190 × 80 mm + kaki karet 10 mm, ABS 3 mm, IP20 (S31 TA ≤ 350 × 250 × 120). Massa ≈ 1,11 kg (S32 ≤ 2,5 kg)."),
        B_("Tata letak. ", "Board kilang di belakang-kanan (sisi udara keluar). PCB M4 100 × 100 mm datar di depan-kiri, 29 mm dari board kilang. PCB M5 140 × 71 mm tegak di belakang sakelar panel gangguan, 58 mm dari board kilang. ESP32 di belakang-kiri."),
        B_("Ruang bebas. ", "47 mm dari atas board kilang ke tutup (lantai 3 + dudukan 6 + board 21; tutup 3). Dari tinggi luar: 80 − 21 = 59 mm. Syarat ≥ 15 mm."),
        B_("Termal. ", "Konveksi alami lewat lubang saja: suhu naik ≈ 18 K, di atas S36 TA 15 K. Debit 8,6 m³/jam untuk ΔT 10 K bergantung pada kipas board kilang; arah aliran diperiksa di uji S36."),
        B_("Ventilasi Ø5 mm, pitch 8 mm. ", "Masuk 180 lubang = 35,3 cm² (lantai 16 × 7, dinding samping bawah 2 × 17 × 2). Keluar 180 lubang = 35,3 cm² (tutup 13 × 10 di atas board kilang, dinding belakang atas 25 × 2).")], size=10, color=MUTED, spacing=5)
    note(s, "Bentuk fisik alat: enclosure 250 × 190 × 80 mm, tata letak di dalamnya, dan panel depan berlubang dengan datum di kiri-bawah. Gambar 3D, templat bor, dan tabel cek ukuran ada di situs, halaman Alat uji HIL.")

# I. Real plants, benchmark
s = F("Lampiran", "Lampiran I", "Alur data di kilang sungguhan, dan pembanding", "[3]; harga pembanding [ASUMSI]")
for i, (a, b) in enumerate([("Instrumen lapangan", "Board kilang"), ("Pengendali DCS", "Board pengendali"), ("Layar operator dan historian", "Layar, ponsel, log")]):
    y = 1.85 + i * 0.75
    box(s, 0.78, y, 3.6, 0.58, a, None, tsize=12, fill=WHITE)
    box(s, 5.9, y, 3.6, 0.58, b, None, tsize=12)
    arrow(s, 4.4, y + 0.29, 5.88, y + 0.29, "ditiru oleh", lx=4.4, lw=1.5, size=9, lh=0.3)
text(s, 9.8, 1.9, 2.93, 2.6, "Transmitter di lapangan mengirim sinyal 4–20 mA, HART, atau fieldbus ke kartu I/O DCS. Operator training simulator (OTS) dan factory acceptance test (FAT) memakai prinsip yang sama: kilang virtual dihubungkan ke pengendali sungguhan.", size=10)
table(s, 0.78, 4.2, 11.95, [["Pembanding", "I/O analog fisik", "Menjalankan struktur SOC", "Keterbatasan untuk masalah ini", "Sumber"],
    ["Simulasi software-in-the-loop di PC", "tidak", "ya", "error ADC, kabel, dan jitter tidak ikut", "[3], [9]"],
    ["Studi SOC kilang LNG (simulasi)", "tidak", "ya", "komposisi refrigeran tetap; tanpa perangkat kendali fisik", "[11], [28]"],
    ["Rig HIL komersial (dSPACE, Speedgoat, OPAL-RT)", "ya, kelas industri", "ya, dengan pemrograman", "di luar anggaran tunai; harga tidak dipublikasikan", "[ASUMSI]"],
    ["PLC + simulator FAT", "ya", "terbatas (c = Hy, daerah)", "gugur G2 (anggaran)", "[ASUMSI]"], ["Alat uji ini", "4 ukur + 2 perintah", "ya (file D3)", "prototipe TA, saluran terbatas", "S09, S10"]],
    [3.3, 1.7, 2.2, 3.85, 0.9], size=10, rowh=0.34)
text(s, 0.78, 6.45, 11.95, 0.4, "Kesimpulan: dari pembanding yang kami periksa, tidak ada yang menguji struktur SOC kilang MFC pada perangkat kendali fisik dengan anggaran setingkat TA. Ini sebatas hasil penelusuran kami, bukan klaim kebaruan.", size=10, color=MUTED)
note(s, "Pembanding ini hanya konteks. Angka kolom TA tidak dinaikkan ke kelas industri (Catatan bimbingan 17 Des.).")

# J. Development cost (ABC) and value flow
s = F("Lampiran", "Lampiran J", "Biaya pengembangan dan aliran nilai", "[1], tarif asumsi (shadow rate) Rp50.000/jam; WBS")
grp = {}
for w in WBS:
    if w[3]: grp.setdefault(w[0].split('.')[0], 0); grp[w[0].split('.')[0]] += w[3] * w[6] * 15
names = {w[0]: w[1] for w in WBS if w[3] is None}
rows = [["Aktivitas (WBS)", "Pemicu biaya", "Jam", "Biaya"]] + [[f"{k} {names[k]}", "jam kerja", str(v_), rp(v_ * 50000)] for k, v_ in grp.items()] + [["Total tenaga kerja (NRE)", "", str(hrs), rp(hrs * 50000)]]
table(s, 0.78, 1.78, 6.4, rows, [3.0, 1.2, 0.8, 1.4], size=10, rowh=0.38, hi_rows=(len(rows) - 1,), align_cols={2: R, 3: R})
bullets(s, 7.5, 1.8, 5.23, 5.0, ["Tim → peneliti pengguna: produk (alat uji) + informasi (log, indeks kinerja)",
    "Pengguna → tim: informasi (struktur kendali, umpan balik validasi)", "Pemasok → tim: produk (modul, PCB); tim → pemasok: uang",
    "Prodi dan penilai ↔ tim: informasi (spesifikasi, penilaian); Prodi menyediakan ruang dan alat ukur", "Kotak = pelaku; label panah = apa yang mengalir"], size=11)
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
text(s, 7.5, 6.55, 5.23, 0.4, "B300 Lampiran D mengutip biaya pengembangan B100: Rp37,41 juta. Tabel ini merinci jam kerja WBS B300–B500 dengan tarif yang sama.", size=9, color=MUTED)
note(s, "Biaya pengembangan per aktivitas, dihitung dengan tarif asumsi (shadow rate) dari B100, ditambah peta aliran nilai sederhana. Tidak ada angka penjualan.")

# K. ICD
s = F("Lampiran", "Lampiran K", "Antarmuka komunikasi digital (ICD ringkas)", "[30] Bab 6; perhitungan tim")
table(s, 0.78, 1.78, 11.95, [["Field", "Ukuran", "Isi"], ["Awal frame", "2 B", "0xAA 0x55"], ["Nomor urut", "1 B", "0–255, berputar; nomor yang melompat atau terulang = tidak valid"],
    ["Jenis", "1 B", "D1 ukur, D2 perintah, D3 konfigurasi, D4 log"], ["Panjang", "1 B", "jumlah byte data"], ["Data", "≤ 112 B", "float32 little-endian, urutan sesuai daftar sinyal; D3 dipotong per 112 B"],
    ["CRC", "2 B", "CRC-16/CCITT (polinomial 0x1021, awal 0xFFFF)"]], [1.6, 1.2, 9.15], size=11, rowh=0.4)
text(s, 0.78, 4.8, 11.95, 2.0, ["Lapisan fisik: UART TTL 3,3 V, full duplex (TX dan RX terpisah), 460,8 kbaud 8N1; kabel twisted pair 1 m, tiap jalur berpasangan dengan GND; tanpa transceiver karena kabel hanya 1 m dan kedua board berbagi star ground. Untuk kabel panjang di luar meja kerja, RS-485 adalah pilihan Ideal.",
    "Waktu: D1 120 B = 2,6 ms, D2 68 B = 1,5 ms, beban tiap arah ≈ 3% pada 10 Hz. Frame berumur > 200 ms dianggap kedaluwarsa. Pemetaan 31 sinyal ukur (17 masuk ke H) dan ≈ 16 perintah mengikuti daftar sinyal; versi ICD dicatat di hash D3."], size=11)
note(s, "ICD ini cukup rinci sehingga dua orang bisa menulis software di kedua sisi secara terpisah.")

# L. Document history, supervision, approval, licences
s = F("Lampiran", "Lampiran L", "Riwayat dokumen, bimbingan, persetujuan, dan lisensi", "[1], [4] subbab 4.1, 6.1; Catatan bimbingan")
table(s, 0.78, 1.78, 6.1, [["Draf", "Tanggal", "Isi"], ["06", "17 Des. 2026", "deck yang dipresentasikan"], ["07–08", "18 Des. 2026", "produk menjadi alat uji; board kilang"],
    ["09–26", "18–20 Des. 2026", "ditinjau terhadap 13 acuan desain; bahasa; komponen lokal"], [str(DRAFT), "20 Des. 2026", "Sempro: isi disamakan dengan B200 rev. 003 dan B300 rev. 002"]], [0.8, 1.5, 3.8], size=10, rowh=0.36)
table(s, 0.78, 3.75, 6.1, [["Tanggal", "Dokumen", "Dengan", "Hasil"], ["27 Nov. 2026", "B200", "pembimbing industri", "lingkup P&ID dan model"], ["28 Nov. 2026", "B200", "pembimbing industri", "batas produk, System 27"],
    ["4 Des. 2026", "B200/B300", "pembimbing industri", "air laut sebagai gangguan; format per peralatan"], ["17 Des. 2026", "B200/B300", "pembimbing akademik dan dosen", "presentasi; Catatan bimbingan 17 Des."]], [1.15, 0.95, 1.7, 2.3], size=9, rowh=0.34)
text(s, 0.78, 5.7, 6.1, 1.2, ["Bentuk produk di B100 rev. 2 (model virtual + pengendali fisik) berubah di B300 menjadi dua embedded board, sehingga perlu B100 rev. 3.",
    "B200 rev. 003 dan B300 rev. 002 ditandatangani 20 Des. 2026."], size=10)
table(s, 7.2, 1.78, 5.53, [["Perangkat lunak", "Lisensi"], ["CasADi 3.8.2", "LGPL-3.0+ (PyPI)"], ["IPOPT", "EPL-2.0 [ASUMSI, halaman proyek]"], ["ESP-IDF / FreeRTOS", "Apache-2.0 / MIT [ASUMSI]"],
    ["File hasil", "\u201cmodel/simulasi, bukan data Hammerfest\u201d"]], [2.2, 3.33], size=10, rowh=0.38)
text(s, 7.2, 4.15, 5.53, 2.8, ["Manifest rilis tiap uji: commit repo, versi v10, file model, firmware, BOM/skematik, skrip, log, checksum.",
    "Logbook kegiatan diisi tiap pertemuan dan diperbarui sebelum tiap Monev (Pedoman 4.1); Pedoman meminta ≥ 3 bimbingan per dokumen.",
    "Etika: nilai tanpa sumber diberi label [ASUMSI]; hasil yang belum diukur ditulis \u201cbelum diukur\u201d."], size=10, color=MUTED)
note(s, "Riwayat dokumen dan persetujuan mengikuti Pedoman 6.1. Lembar tanda tangan ada di dokumen B200/B300.")

# M. Acronyms
s = F("Lampiran", "Lampiran M", "Daftar singkatan", None)
acr = [("ADC / DAC", "konverter analog ke digital / digital ke analog"), ("AHP", "analytic hierarchy process"), ("BOM", "bill of materials (daftar komponen)"),
       ("CV / MV", "variabel terkendali / variabel manipulasi"), ("DCS", "distributed control system, sistem kendali terdistribusi"), ("DFMEA", "design failure mode and effects analysis"),
       ("FAT / OTS", "factory acceptance test / operator training simulator"), ("FF-1/2/3", "kendali rasio make-up refrigeran"), ("HIL", "hardware-in-the-loop"),
       ("HoQ", "House of Quality"), ("ICD", "interface control document"), ("MFC", "mixed fluid cascade"), ("PI", "pengendali proporsional-integral"),
       ("PoC", "proof of concept"), ("RTO", "real-time optimization"), ("SELV / ELV", "safety extra-low voltage / extra-low voltage"),
       ("SOC", "self-optimizing control"), ("TRL", "technology readiness level"), ("WBS", "work breakdown structure"),
       ("c = Hy", "variabel terkendali gabungan: kombinasi pengukuran y dengan matriks H"), ("back-off", "jarak aman setpoint dari batas proses"), ("bts", "batasan B100 (kolom N register)")]
half = (len(acr) + 1) // 2
for k, part in enumerate([acr[:half], acr[half:]]):
    table(s, 0.78 + k * 6.05, 1.78, 5.9, [["Singkatan", "Arti"]] + [list(a) for a in part], [1.5, 4.4], size=10, rowh=0.36)
note(s, "Singkatan juga ditulis lengkap saat pertama muncul di slide.")

# N. References
half = (len(REFS) + 1) // 2
for k, part in enumerate([REFS[:half], REFS[half:]]):
    s = F("Lampiran", f"Lampiran N ({k+1}/2)", "Referensi", None)
    text(s, 0.78, 1.75, 11.95, 5.2, part, size=10, color=INK, spacing=3)
    note(s, "Daftar referensi.")

# O. Where to buy
s = F("Lampiran", "Lampiran O", "Tempat membeli komponen", "Tokopedia, dicek 19 Des. 2026; Jaya Plaza = pasar elektronik Bandung")
rows = [["Kode", "Komponen", "Toko", "Link"]] + [[a, b, c, d.replace("https://www.", "")] for a, b, c, d in BOMLINKS]
table(s, 0.78, 1.7, 11.95, rows, [0.55, 3.1, 1.9, 6.4], size=8, rowh=0.3)
text(s, 0.78, 6.45, 11.95, 0.45, "Semua komponen dibeli di Indonesia; hanya PCB yang dipesan ke JLCPCB, atau ke pembuat PCB lokal (Sirkuitku [22]). MCP4728 tidak dijual di toko lokal, sehingga diganti MCP4725. Op-amp MCP6002 tidak ditemukan di toko online; dicari di Jaya Plaza, dengan LMV358 sebagai pengganti. Jangan memakai LM358: keluarannya tidak sampai 3 V pada catu 3,3 V.", size=10, color=MUTED)
note(s, "Kode T1–T11 dipakai di kolom sumber BOM (slide 28). Link dicek 19 Des. 2026; harga bisa berubah, jadi cek lagi saat memesan. Barang bertanda Jaya Plaza dibeli langsung di toko.")
