# ---------- 1. Title
s = prs.slides[0]
T = {"Text 3": "Alat Uji Hardware-in-the-Loop Sistem Kendali Self-Optimizing untuk Kilang LNG Hammerfest (Snøhvit)",
     "Text 4": f"B200 Spesifikasi dan B300 Desain   |   Draf {DRAFT}",
     "Text 7": "20 Desember 2026   |   Capstone Engineering Design, EL4090"}
for sh in s.shapes:
    if sh.name in T:
        r = sh.text_frame.paragraphs[0].runs
        r[0].text = T[sh.name]
        for extra in r[1:]: extra.text = ""
        for p in sh.text_frame.paragraphs[1:]:
            for rr in p.runs: rr.text = ""
    if sh.name == "Text 3": sh.width = I(9.5)
    if sh.name == "Text 4": sh.width = I(11.5); sh.top = I(4.22)
    if sh.name == "Text 7": sh.width = I(12.0)
text(s, 0.61, 4.58, 11.8, 0.5, ["Hardware-in-the-loop (HIL): model kilang berjalan di perangkat tertanam, sistem kendali berjalan di perangkat keras terpisah, keduanya dihubungkan sinyal nyata.",
     "Self-optimizing control (SOC): struktur kendali yang menjaga operasi dekat optimum tanpa optimasi daring."], size=10, color=WHITE)
note(s, "Judul: alat uji HIL. Kilangnya dimodelkan; perangkat keras yang kami rancang adalah sistem kendali dan rantai sinyalnya. "
        "Paparan 20 menit: salindia 2–8, 9–14 (sekilas), 15–19, 22–23, 25, 31, 34–36, 38–39; sisanya cadangan dan lampiran. "
        "Pertanyaan yang mungkin: 'SOC itu state of charge?' Jawab: self-optimizing control. "
        "Saat presentasi: bawa versi luring (pptx dan PDF di laptop dan flashdisk); jaga kontak mata dengan penguji, bukan layar; "
        "saat tanya jawab dengarkan pertanyaan sampai selesai, jeda sebentar, baru jawab; jangan memotong penanya.")

# ---------- 2. B100: problem
s = F("B100", "B100, Subbab 2.1 (rangkuman 1/4)", "Masalah", "[1], [9], [11]")
box(s, 0.78, 1.8, 5.75, 2.15, "Masalah di B100", ["Ketika gas umpan, suhu air laut, dan batas daya berubah, operasi pendingin MFC (mixed fluid cascade) menjauh dari optimum.",
    "Studi SOC kilang MFC menganggap komposisi refrigeran tetap [11]."], size=13, align=L)
box(s, 6.95, 1.8, 5.78, 2.15, "Masalah yang dijawab produk TA", ["Struktur kendali SOC dirancang dan dinilai hanya di simulasi ideal. Efek perangkat kendali nyata (derau, resolusi, tunda, kabel putus) hanya diasumsikan.",
    "Akibatnya struktur dapat diajukan ke sistem kendali terdistribusi (DCS) kilang dengan kinerja yang belum diketahui."], size=13, align=L, fill=HI, edge=RED)
arrow(s, 6.55, 2.88, 6.93, 2.88)
table(s, 0.78, 4.15, 11.95, [["5W1H", "Jawaban"],
    ["Siapa", "Perancang struktur kendali (peneliti kendali industri, pembimbing industri tim)"],
    ["Apa", "Kinerja sistem kendali ketika dijalankan perangkat kendali nyata, dengan derau, resolusi, tunda, dan sensor gagal"],
    ["Kapan, di mana", "Pada tahap perancangan struktur kendali, sebelum diterapkan ke DCS kilang Hammerfest; alat uji dipakai di meja lab"],
    ["Mengapa (akar)", "Efek perangkat tidak pernah diukur. Di model v10, galat ukur acak saja menaikkan kerugian terburuk dari 0,65 menjadi 281,4 USD/jam (hasil model [9])"],
    ["Bagaimana", "Sekarang: galat perangkat diasumsikan di simulasi. Ideal: kinerja kendali diukur pada perangkat nyata dengan gangguan sinyal terkendali"]],
    [1.75, 10.2], size=12, rowh=0.38, bold_cols=(0,))
note(s, "Masalah B100 tetap. Yang dijawab produk TA adalah bagian perangkatnya: struktur kendali belum pernah dijalankan di perangkat nyata. "
        "Angka 0,65 → 281,4 USD/jam adalah hasil model v10 tim (soc_robust_design.json), bukan data kilang. "
        "Pertanyaan: 'Dari mana tahu efeknya besar?' Dari v10 dengan galat ukur acak T_LNG 0,4 K.")

# ---------- 3. B100: needs and stakeholders
s = F("B100", "B100, Subbab 2.1.4 (rangkuman 2/4)", "Kebutuhan dan pemangku kepentingan", "[1] Tabel 4, A6; [4] subbab 5.4; WhatsApp 3 Okt. 2026")
table(s, 0.78, 1.78, 6.2, [["Kebutuhan B100", "Kano", "Bobot", "Pada alat uji"],
    ["N1 Kinerja ekonomi", "kinerja", "0,394", "kinerja kendali terukur tiap uji"],
    ["N2 Pemenuhan batas", "dasar (gugur)", "0,124", "nilai sebenarnya tidak melewati batas"],
    ["N3 Perintah tepat waktu", "dasar (gugur)", "0,234", "pindai, jitter, latensi terbatas"],
    ["N4 Kemudahan penggunaan", "dasar", "0,124", "status jelas, tanpa laptop"],
    ["N5 Bukti kinerja", "kinerja", "0,124", "rekaman lengkap, uji berulang"]],
    [2.15, 1.2, 0.7, 2.15], size=11, rowh=0.4, align_cols={2: C})
text(s, 0.78, 4.52, 6.2, 0.35, "Bobot: AHP kriteria B100 (CR ≈ 0,002); matriks dan pohon kebutuhan di Lampiran B.", size=10, color=MUTED)
box(s, 0.78, 4.95, 6.2, 1.85, "Pernyataan pengguna (mentah, 3 Okt. 2026)", ["\u201cKeuntungan MFC justru pada flexibilitas untuk mengontrol komposisi refrigerantnya. [...] Pendekatan dengan loss yang paling sedikit adalah pendekatan terbaik.\u201d",
    "Untuk alat uji: pertanyaan validasi dikirim 18 Des. 2026, jawaban belum diterima."], size=11, tsize=12, align=L, fill=WHITE)
table(s, 7.25, 1.78, 5.48, [["Pemangku kepentingan", "Kebutuhan utama", "Konflik"],
    ["Pengguna peneliti: Risvan Dirza, Ph.D.", "kesetiaan model, rekaman (N1, N5)", "kesetiaan vs. biaya papan"],
    ["Penilai: pembimbing akademik, dosen TA", "perangkat keras nyata, spesifikasi terukur", "lingkup vs. 32 minggu"],
    ["Pengguna lain: pengajar, peneliti lab", "mudah dipasang, status jelas (N4)", "sederhana vs. jumlah saluran"],
    ["Pendana: tim dan Prodi (kas ≤ Rp1,5 juta)", "biaya terkendali", "kas vs. realisme"],
    ["Bukan pengguna: operator kilang", "tidak untuk keputusan operasi", "label konsep"]],
    [2.05, 1.85, 1.58], size=10, rowh=0.48)
text(s, 7.25, 4.85, 5.48, 1.95, [[("Pembuat: ", {'bold': True}), "Bennaya (sistem kendali, perangkat keras, perangkat lunak pengendali); Yoga (model proses, model kilang di papan, skenario)."],
    [("Perawat alat setelah TA: ", {'bold': True}), "laboratorium pembimbing industri [ASUMSI, ditanyakan saat validasi]."],
    [("Regulator/acuan: ", {'bold': True}), "Pedoman TA [4], IEC 61140 [27]. Mitra: pemasok modul dan PCB [22]–[24]."]], size=11)
note(s, "Kebutuhan tetap seperti B100; bobotnya dari AHP B100. Pernyataan pengguna adalah kutipan WhatsApp grup 3 Okt. 2026 untuk masalah riset; "
        "validasi untuk alat uji belum dijawab dan tidak kami tulis sebagai tervalidasi. Pertanyaan: 'Siapa user-nya?' Peneliti kendali (Pedoman 5.4).")

# ---------- 4. B100: constraints
s = F("B100", "B100, Subbab 2.1.3 dan 2.3 (rangkuman 3/4)", "Analisis batasan", "[1], [3], [4] subbab 4.2, [9], [20], [27], [33]")
table(s, 0.78, 1.78, 11.95, [["Batasan", "Nilai", "Akibat bagi desain"],
    ["Tim dan waktu", "2 orang × ≥ 15 jam/minggu × 32 minggu ≈ 960 jam [4]", "Modul siap pakai; hanya 2 PCB dirancang tim"],
    ["Kas", "≤ Rp1,5 juta (batasan proyek, bukan spesifikasi)", "Papan milik tim dipakai ulang (Rp0); PLC industri tidak terjangkau"],
    ["Data kilang", "tidak tersedia", "Model dari pustaka dan data publik; alat uji berlabel konsep"],
    ["Aturan TA", "harus ada perancangan perangkat keras [4]", "Sistem kendali berjalan di perangkat keras nyata, tanpa laptop; jumlah papan dipilih di B300 (salindia 17)"],
    ["HSE", "tegangan ekstra-rendah; panas; limbah elektronik", "Di dalam kotak hanya 19 V, 5 V, 3,3 V DC (≤ 20 V, S34); adaptor bersertifikat di luar; kenaikan suhu ≤ 15 K (S36); modul dipakai ulang"],
    ["Manufaktur", "dirakit tim di lab, satu unit", "Modul siap pakai di soket; 2 PCB dua lapis dari pabrik PCB; tanpa komponen SMD halus dirakit tangan"],
    ["Regulasi", "acuan ELV dan IP, bukan sertifikasi", "IEC 61140 (ELV ≤ 120 V DC) [27], IEC 60529 IP20 [33]; label prototipe, bukan alat ukur bersertifikat"],
    ["Lingkup kendali", "lapisan setpoint; proteksi kilang terpisah", "Pengendali tidak menggantikan proteksi; diuji luring saja"],
    ["Komputasi model", "satu titik v10 = satu solusi nonlinier", "Model dinamik langkah tetap di papan kilang; v10 tetap luring sebagai acuan"],
    ["Keamanan, kesejahteraan, budaya, global, keberlanjutan", "alat luring, tanpa data rahasia; tidak berdampak langsung pada kesejahteraan atau budaya", "Halaman jarak jauh hanya-baca dengan sandi; papan dipakai ulang; tanpa baterai"]],
    [2.3, 4.0, 5.65], size=11, rowh=0.4, bold_cols=(0,))
note(s, "Konstrain utama dikelompokkan: HSE, manufaktur, regulasi, lalu tim, kas, data, dan aturan TA. Batasan dari B100 ditambah aturan TA. Kas adalah batasan proyek, bukan spesifikasi alat (catatan 17 Des.). "
        "Tegangan di dalam kotak 19/5/3,3 V DC, semuanya ≤ 20 V. Kapasitas ≈ 960 jam; WBS memakai 720 jam-orang terencana, sisanya cadangan (salindia 34–35).")

# ---------- 5. B100: solution alternatives
s = F("B100", "B100, Subbab 2.2 (rangkuman 4/4)", "Alternatif solusi", "[1] Tabel 6–7, A6; [8]")
text(s, 0.78, 1.8, 6.0, 0.3, "Metode kendali (AHP di B100)", size=15, bold=True, color=NAVY)
for i, (nm, v, ch) in enumerate([("S1 Penjadwalan setpoint", 0.243, False), ("S2 Self-optimizing control", 0.403, True), ("S3 Feedback RTO", 0.353, False)]):
    y = 2.3 + i * 0.68
    text(s, 0.78, y, 2.7, 0.45, nm, size=13, bold=ch, anchor=MSO_ANCHOR.MIDDLE)
    b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, I(3.5), I(y + 0.05), I(6.5 * v), I(0.36)); b.fill.solid()
    b.fill.fore_color.rgb = RED if ch else NAVY; b.line.fill.background()
    text(s, 3.55 + 6.5 * v, y, 1.0, 0.45, dec(v, 3), size=13, bold=ch, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.78, 4.4, 6.7, 1.2, ["Kriteria: C1 economic loss 0,394; C2 data dan perhitungan 0,234; C3 implementasi dan penggunaan, C4 penanganan batas, C5 kemudahan pembuktian masing-masing 0,124. CR ≈ 0,002.",
    "RTO = real-time optimization. Matriks berpasangan di Lampiran B."], size=12, color=MUTED)
box(s, 7.8, 1.85, 4.93, 2.6, "Wujud produk (dipilih di B300)", ["B100: model virtual di komputer, pengendali fisik, papan antarmuka.",
    "B300: lima arsitektur dibandingkan (salindia 17). Terpilih dua papan tertanam dengan tautan analog nyata."], size=13, align=L)
text(s, 0.78, 5.75, 11.95, 1.0, "Rantai: masalah B100 (operasi menjauh dari optimum) → SOC sebagai jawabannya → belum terbukti di perangkat kendali nyata → alat uji ini menutup kesenjangan itu. Metode kendali dipilih di B100; arsitektur perangkat dipilih di B300 (Pedoman 3.3.6).", size=13)
note(s, "Ringkasan B100 selesai di sini (4 salindia). SOC dipilih di B100. Wujud produk B100 berubah di B300 menjadi dua papan tertanam; perubahan ini dicatat di Lampiran L.")

# ---------- 6. Why a HIL test bench
s = F("Produk", "Dasar wujud produk", "Mengapa alat uji hardware-in-the-loop", "[2], [4], [5], [6]")
cols = [("Masukan pembimbing 17 Des. (diuji di salindia 17)", ["Harus ada perangkat keras, bukan perangkat lunak saja", "Kilang dimodelkan; perangkat kerasnya pengendali",
          "Perangkat tertanam yang mengirim data kilang, bukan komputer biasa", "Fokus membangun sistem kendali", "Spesifikasi alat: akurasi, laju cuplik, galat, lewatan, ukuran, massa, daya"]),
        ("Pedoman dan PPA", ["Pedoman 2: harus mengandung perancangan perangkat keras", "Pedoman 3.3.1: setidaknya bukan software murni di PC, terlebih simulasi dengan software yang sudah ada",
          "Pedoman 5.4: peneliti dapat menjadi user dari testbed", "PPA01: integrasi sistem, perangkat keras dan lunak"])]
for k, (h, items) in enumerate(cols):
    x = 0.78 + k * 3.75
    text(s, x, 1.8, 3.55, 0.5, h, size=14, bold=True, color=NAVY)
    bullets(s, x, 2.35, 3.55, 4.4, items, size=12)
x = 8.3
text(s, x, 1.8, 4.43, 0.3, "Preseden PPA02, salindia 26", size=14, bold=True, color=NAVY)
table(s, x, 2.2, 4.43, [["", "Kartu Intel Pro1000 XF", "Alat uji ini"],
    ["Klien", "pengguna militer", "pembimbing industri"], ["Efek belum diketahui", "lingkungan keras pada margin daya optik", "perangkat kendali nyata pada kinerja kendali"],
    ["Produk", "alat eksperimen + prosedur uji", "alat uji + prosedur uji"]], [1.15, 1.6, 1.68], size=11, rowh=0.5, bold_cols=(0,))
text(s, x, 4.6, 4.43, 2.0, ["Tujuan preseden: \u201cdesign the experimental equipment and test procedures to determine the effects\u201d.",
    "Bentuk HIL adalah hasil pemilihan arsitektur (G1 dari Pedoman 3.3.1), bukan titik awal."], size=12, color=MUTED)
note(s, "Dasar wujud produk: aturan TA dan masukan 17 Des. Bentuk HIL tidak dipilih sebelum alternatif dibandingkan; G1 berasal dari Pedoman. "
        "Pertanyaan: 'Bukankah solusinya sudah ditentukan?' Lima arsitektur dibandingkan di salindia 17.")

# ---------- 7. Research vs prototype + usage scenario
s = F("Produk", "Pemisahan riset dan prototipe", "Riset dan produk TA", "[3], [9], [10], [28]")
box(s, 0.78, 1.85, 4.6, 3.2, "Riset (simulasi, pembimbing industri)", ["Model kilang v10: Peng-Robinson, CasADi + IPOPT", "12 langkah per peralatan",
    "SOC robust: 2 daerah, 17 pengukuran, matriks H [28]", "Kendali rasio FF-1/2/3 (umpan maju rasio refrigeran)"], size=12)
box(s, 8.0, 1.85, 4.73, 3.2, "Produk TA: alat uji sistem kendali", ["Papan kilang: model dinamik langkah tetap dari v10", "Rantai sinyal nyata dan panel gangguan",
    "Papan pengendali: sistem kendali (PI, c = Hy, mode)", "Dirancang, dibangun, diuji di B400–B500", "Spesifikasi S01–S45"], size=12, fill=HI, edge=RED, tcolor=RED)
arrow(s, 5.4, 2.6, 7.98, 2.6, ["berkas konfigurasi ≤ 4 kB", "H, c_s, daerah, batas, PI, rasio"], lw=2.55, lh=0.5)
arrow(s, 5.4, 3.65, 7.98, 3.65, ["parameter model dinamik", "dan acuan uji (v10)"], lw=2.55, lh=0.5)
arrow(s, 7.98, 4.6, 5.4, 4.6, ["log CV/MV dan indeks kinerja", "untuk menilai struktur"], lw=2.55, lh=0.5)
text(s, 0.78, 5.25, 11.95, 0.3, "Skenario penggunaan (normal)", size=14, bold=True, color=NAVY)
text(s, 0.78, 5.6, 11.95, 1.3, ["1) pasang ≤ 15 menit (S28); 2) muat konfigurasi struktur kendali ≤ 5 menit (S22); 3) pilih skenario gangguan proses; 4) jalankan, suntikkan gangguan sinyal, amati status; 5) unduh log dan indeks kinerja.",
    "Kondisi penting: data tidak sah → BACKUP ≤ 300 ms (S06); kabel putus disuntik → peristiwa tercatat; permintaan gas 110 % → pengendali menurunkan laju gas (S42).",
    "Disiplin: proses kimia dan model kilang (Yoga); kendali, elektronika, perangkat lunak tertanam (Bennaya)."], size=12)
note(s, "Yang dinilai sebagai produk TA adalah alat uji dan sistem kendalinya. Model v10 dan SOC adalah masukan dari riset pembimbing industri dan tidak diubah di B200–B300. "
        "Pertanyaan: 'Apa bedanya dengan riset Pak Risvan?' Riset beliau simulasi; produk kami perangkat yang menjalankan hasilnya.")

# ---------- 8. Need, objective, preliminary goals
s = F("Spesifikasi", "B200, Subbab 1", "Kebutuhan, tujuan, dan sasaran awal", "[3], [6], [7]")
box(s, 0.78, 1.8, 11.95, 1.25, "Pernyataan kebutuhan", ["Dibutuhkan alat untuk menjalankan dan menguji sistem kendali kilang LNG pada perangkat kendali fisik, dengan sinyal analog nyata dan gangguan sinyal yang dapat diatur (S19–S21), sebelum struktur kendali diajukan ke sistem kendali kilang. Saat ini galat ukur dan galat perangkat hanya diasumsikan di simulasi (salindia 2)."], size=13, align=L)
box(s, 0.78, 3.2, 11.95, 1.4, "Tujuan proyek", ["Merancang dan membangun alat uji hardware-in-the-loop: model kilang dinamik di papan tertanam pertama, sistem kendali di papan pengendali kedua, dihubungkan rantai sinyal analog nyata dan panel gangguan, beserta prosedur uji untuk mengukur kinerja sistem kendali (galat tunak, lewatan, waktu tunak, pelanggaran batas) di bawah gangguan sinyal dan gangguan proses."], size=13, align=L, fill=HI, edge=RED, tcolor=RED)
table(s, 0.78, 4.8, 5.8, [["Sasaran awal", "Ukuran"], ["Kolom TA terpenuhi", "S01–S45 lulus di B500"], ["Gangguan disuntik saat uji berjalan", "4 jenis (S19)"],
    ["Mandiri tanpa laptop", "S23, S28"], ["Kas dan waktu", "≤ Rp1,5 juta; selesai Monev B500 (W14)"]], [2.6, 3.2], size=11, rowh=0.38)
table(s, 6.95, 4.8, 5.78, [["Termasuk spesifikasi (sifat alat)", "Bukan spesifikasi (hasil ukur alat)"],
    ["Kesetiaan model, waktu, saluran sinyal, kinerja kendali, injeksi gangguan, rentang skenario, operasi, fisik", "Kerugian ekonomi struktur tertentu (SP1 B100): perkiraan dampak di akhir (salindia 38)"],
    ["Kolom TA: angka yang diuji di B500. Kolom Ideal: sasaran tanpa batas sumber daya", "Angka biaya kilang yang bergantung pada perusahaan dan SOP-nya"]],
    [1, 1], size=11, rowh=0.6)
note(s, "Kebutuhan dan tujuan ditulis untuk alat: menguji sistem kendali di perangkat nyata. Kerugian ekonomi bukan spesifikasi; hanya dibahas di akhir. "
        "Kolom TA adalah angka yang ditagih di B500; kolom Ideal adalah sasaran pembimbing industri.")

# ---------- 9–14. Spec register
groups = [("A",), ("B",), ("C", "D"), ("E",), ("F",), ("G", "H", "I")]
TITLES = ["Waktu alat uji dan sistem kendali", "Saluran sinyal", "Kinerja sistem kendali dan injeksi gangguan sinyal", "Pengoperasian dan rekaman",
          "Fisik, daya, dan lingkungan", "Model kilang, kinerja di model, dan gangguan proses"]
NOTES = ["S01–S36 tentang perangkat keras alat uji; spesifikasi model kilang ada di akhir register (S37–S45, salindia 14). S01 adalah cadangan waktu papan kilang: model dipacu 1:1 waktu nyata dan tiap langkah dihitung dalam ≤ 10 % panjang langkah.",
         "Galat dan resolusi dihitung terhadap rentang sinyal. TA 1 % memberi cadangan terhadap anggaran desain 0,12 % (salindia 25).",
         "Lewatan, waktu tunak, pindah daerah, dan lonjakan perintah adalah spesifikasi sistem kendali di perangkat (catatan 17 Des.). Injeksi gangguan sinyal S19–S21 memakai panel gangguan M5.",
         "Rekaman memakai 5 medan wajib; keterulangan dinyatakan dalam % rentang CV, bukan USD/jam.",
         "Ukuran, massa, daya, dan catu menjawab 'bendanya apa, portabel atau tidak'. Alat portabel, dibawa satu orang.",
         "S37–S45 tentang model kilang yang dijalankan alat uji, bukan perangkat kerasnya, dan ditempatkan terakhir. S40–S42 dibaca dari log nilai sebenarnya di model; S42 menjawab 'harus mengurangi gas berapa persen'. Suhu air laut, laju gas, dan N₂ (S43–S45) adalah gangguan, bukan variabel kendali; rentangnya dibatasi pada titik yang punya acuan sah di v10."]
for k, gs in enumerate(groups):
    rows = [["ID", "Besaran", "TA", "Ideal", "N", "Instrumen uji"]]
    for g in gs:
        for sp in SPECS:
            if sp[1] == g: rows.append([sp[0], sp[2], sp[3], sp[4], sp[9].replace("Batasan", "bts"), sp[6]])
    s = F("Spesifikasi", f"B200, Subbab 2 (register {k+1}/6): " + ", ".join(f"{g} {GROUPS[g]}" for g in gs), TITLES[k],
          "[1], [3], [9]; alasan dan sumber tiap baris di Lampiran E")
    rh = 0.44 if len(rows) <= 9 else 0.4
    table(s, 0.78, 1.78, 11.95, rows, [0.55, 5.3, 1.55, 1.55, 0.55, 2.45], size=12 if len(rows) <= 9 else 11, rowh=rh, bold_cols=(0,))
    ytxt = 1.78 + rh * len(rows) + 0.15
    if k == 5:
        text(s, 0.78, ytxt, 11.95, 0.3, "Kelompok I adalah masukan skenario (gangguan), bukan variabel kendali; titik uji ditulis sebagai rentang. S40–S42 dibaca dari log nilai sebenarnya di model.", size=10, color=MUTED)
        text(s, 0.78, ytxt + 0.33, 11.95, 0.6, "Laju maksimum layak (S42): laju gas tertinggi yang masih memenuhi semua batas proses di model, ≈ 107,8 % nominal pada air laut 9 °C [9]. Permintaan 110 % adalah kondisi uji beban lebih yang ditetapkan tim di B100 [1]; pengendali harus menurunkan laju gas ke ≥ 95 % laju maksimum layak tanpa pelanggaran (S41).", size=10, color=MUTED)
    elif k == 2:
        text(s, 0.78, ytxt, 11.95, 0.3, "Variabel kendali S14–S15: 5 loop PI pada CV c = Hy; CV yang lewat saluran analog: T_LNG, superheat SR, tekanan buang PR, daya motor LR (batas). MV dan daftar lengkap di salindia 26. Galat tunak CV dibaca di model (S40).", size=10, bold=True, color=NAVY)
    elif k == 0:
        text(s, 0.78, ytxt, 11.95, 0.6, "Kondisi uji umum: " + KONDISI + ". Satu baris = satu besaran = satu angka. Urutan register: perangkat keras S01–S36, model kilang S37–S45.", size=11, color=MUTED)
    elif k == 1:
        text(s, 0.78, ytxt, 11.95, 0.6, "Dalam satuan fisik: 1 % rentang AI1 = 0,2 K pada T_LNG (rentang −165…−145 °C); 0,05 % = 0,01 K.", size=11, color=MUTED)
    elif k == 3:
        text(s, 0.78, ytxt, 11.95, 0.6, "Bahasa tampilan, kartu petunjuk, dan log: Bahasa Indonesia, istilah teknik dalam bahasa Inggris; diperiksa bersama T-S28.", size=11, color=MUTED)
    elif k == 4:
        text(s, 0.78, ytxt, 11.95, 0.6, "bts = batasan B100. Simpan dan angkut: −10–50 °C, kelembapan ≤ 80 % tanpa embun [ASUMSI], di luar uji B500.", size=11, color=MUTED)
    note(s, NOTES[k] + ((" Register ini versi R2 (draf " + str(DRAFT) + "): perangkat keras dulu, model kilang terakhir; peta nomor R1 → R2 di CHANGELOG." if DRAFT >= 24 else " Register ini baseline R1 (draf " + str(DRAFT) + ", 20 Des. 2026); perubahan setelahnya diberi nomor versi dan alasan.") if k == 0 else ""))

# ---------- 15. Verification plan (B200)
s = F("Spesifikasi", "B200, Subbab 3: rencana verifikasi (dijalankan di B500)", "Rencana verifikasi spesifikasi", "[7], [31] Bab 8; tabel per baris di Lampiran F")
lv = [("Kebutuhan N1–N5", "Validasi pengguna"), ("Spesifikasi S01–S45", "Uji sistem (T-S01…T-S45)"), ("Arsitektur M1–M6", "Uji integrasi AI, AO, D1–D4"), ("Desain rinci M2.x–M6.x", "Uji unit, dengan stub")]
for i, (a, b) in enumerate(lv):
    y = 1.85 + i * 0.62; dx = i * 0.45
    box(s, 0.78 + dx, y, 2.9, 0.5, a, None, tsize=11, fill=WHITE)
    box(s, 9.83 - dx, y, 2.9, 0.5, b, None, tsize=11)
    arrow(s, 3.7 + dx, y + 0.25, 9.81 - dx, y + 0.25, None, both=True, color=GREY, width=1)
text(s, 4.9, 4.33, 3.6, 0.3, "Model V: tiap tingkat desain punya uji", size=11, color=MUTED, align=C)
table(s, 0.78, 4.7, 11.95, [["Kelompok", "Instrumen (ketidakpastian)", "Ulangan", "Lulus bila (TA)"],
    ["A waktu, G model kilang", "penganalisis logika 24 MHz (≈ 0,04 µs); log 10 Hz + skrip", "1 jam; 10 titik; 8 loop", "persentil 99 atau semua titik ≤ batas"],
    ["B saluran, D injeksi", "multimeter 4½ digit (±0,05 % + 2 digit)", "11 titik × 6 saluran; 5 bias", "semua titik ≤ batas"],
    ["C kinerja kendali, H dan I di model", "log CV/MV + skrip analisis", "5 loop × 3; 3 skenario × 30 menit", "semua loop ≤ batas; S41 = 0"],
    ["E operasi, F fisik", "stopwatch, meter daya DC, timbangan, termokopel", "3–30 kali, lihat Lampiran F", "semua ulangan ≤ batas"]],
    [2.6, 4.4, 2.6, 2.35], size=11, rowh=0.4)
note(s, "Verifikasi adalah bagian B200; prosedurnya dijalankan di B500. Tiap spesifikasi punya satu baris uji di Lampiran F dengan prosedur, kondisi, dan jumlah ulangan. "
        "Instrumen ukur dipinjam dari lab; hanya penganalisis logika dibeli.")
