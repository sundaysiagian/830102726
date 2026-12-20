# ---------- 1. Title
s = prs.slides[0]
T = {"Text 3": "Alat Uji Hardware-in-the-Loop untuk Sistem Kendali Self-Optimizing Kilang LNG Hammerfest (Snøhvit)",
     "Text 4": "B200 dan B300",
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
note(s, "Judul: alat uji HIL. Kilangnya dimodelkan; perangkat keras yang kami rancang adalah sistem kendali dan rantai sinyalnya. "
        "@@PLAN@@ "
        "Pertanyaan yang mungkin: 'SOC itu state of charge?' Jawab: self-optimizing control. "
        "Saat presentasi: bawa versi offline (pptx dan PDF di laptop dan flashdisk); tatap penguji, bukan layar; "
        "saat tanya jawab dengarkan pertanyaan sampai selesai, jeda sebentar, baru jawab; jangan memotong penanya.")

# ---------- 2. B100: problem
s = F("B100", "B100, Subbab 2.1 (rangkuman 1/4)", "Masalah", "[1], [9], [11]")
box(s, 0.78, 1.8, 5.75, 2.15, "Masalah di B100", ["Saat gas umpan, suhu air laut, atau batas daya berubah, operasi siklus pendingin MFC (mixed fluid cascade) bergeser menjauhi optimum.",
    "Studi self-optimizing control (SOC) pada kilang MFC menganggap komposisi refrigeran tetap [11]."], size=13, align=L)
box(s, 6.95, 1.8, 5.78, 2.15, "Masalah yang dijawab produk TA", ["Struktur kendali SOC hanya dirancang dan dinilai di simulasi ideal. Efek perangkat kendali fisik (noise, resolusi, waktu tunda, kabel putus) hanya diasumsikan.",
    "Akibatnya, struktur bisa diajukan ke sistem kendali terdistribusi (DCS) kilang padahal kinerjanya di perangkat belum diketahui."], size=13, align=L, fill=HI, edge=RED)
arrow(s, 6.55, 2.88, 6.93, 2.88)
table(s, 0.78, 4.15, 11.95, [["5W1H", "Jawaban"],
    ["Siapa", "Perancang struktur kendali (peneliti kendali di industri, misalnya pembimbing industri kami)"],
    ["Apa", "Kinerja sistem kendali saat berjalan di perangkat kendali fisik, lengkap dengan noise, resolusi terbatas, waktu tunda, dan sensor gagal"],
    ["Kapan, di mana", "Saat struktur kendali masih dirancang, sebelum diterapkan ke DCS kilang Hammerfest; alat uji dipakai di meja lab"],
    ["Mengapa (akar masalah)", "Efek perangkat belum diuji di perangkat fisik. Di model v10, kerugian terburuk naik dari 0,65 USD/jam (noise ukur saja) menjadi 281,4 USD/jam bila jarak aman (back-off) dan error ukur acak T_LNG 0,4 K dihitung bersama (hasil model [9])"],
    ["Bagaimana", "Sekarang: error perangkat hanya diasumsikan di simulasi. Ideal: kinerja kendali diukur di perangkat fisik dengan gangguan sinyal yang besarnya bisa diatur"]],
    [1.75, 10.2], size=12, rowh=0.38, bold_cols=(0,))
note(s, "Masalah B100 tidak berubah. Yang dijawab produk TA adalah sisi perangkatnya: struktur kendali belum pernah diuji di perangkat fisik. "
        "Angka 0,65 → 281,4 USD/jam adalah hasil model v10 tim (soc_robust_design.json), bukan data kilang. "
        "Pertanyaan: 'Dari mana tahu efeknya besar?' Dari v10: back-off saja maks. 147,9 USD/jam; back-off ditambah error ukur acak 0,4 K pada T_LNG maks. 281,4 USD/jam.")

# ---------- 3. B100: needs and stakeholders
s = F("B100", "B100, Subbab 2.1.4 (rangkuman 2/4)", "Kebutuhan dan stakeholder", "[1] Tabel 4, A6; [4] subbab 5.4; Catatan bimbingan 3 Okt. 2026")
table(s, 0.78, 1.78, 6.2, [["Kebutuhan B100", "Kano", "Bobot", "Pada alat uji"],
    ["N1 Kinerja ekonomi", "kinerja", "0,394", "kinerja kendali terukur tiap uji"],
    ["N2 Pemenuhan batas", "wajib (syarat gugur)", "0,124", "nilai proses di model tidak melewati batas"],
    ["N3 Perintah tepat waktu", "wajib (syarat gugur)", "0,234", "siklus scan, jitter, latensi terbatas"],
    ["N4 Kemudahan penggunaan", "wajib", "0,124", "status jelas, tanpa laptop"],
    ["N5 Bukti kinerja", "kinerja", "0,124", "rekaman lengkap, uji bisa diulang"]],
    [2.15, 1.2, 0.7, 2.15], size=11, rowh=0.4, align_cols={2: C})
text(s, 0.78, 4.52, 6.2, 0.35, "Bobot dari AHP kriteria B100 (CR ≈ 0,002); matriks dan pohon kebutuhan ada di Lampiran B.", size=10, color=MUTED)
box(s, 0.78, 4.95, 6.2, 1.85, "Kutipan langsung pengguna (3 Okt. 2026)", ["\u201cKeuntungan MFC justru pada flexibilitas untuk mengontrol komposisi refrigerantnya. [...] Pendekatan dengan loss yang paling sedikit adalah pendekatan terbaik.\u201d",
    "Untuk alat uji: pertanyaan validasi sudah dikirim 18 Des. 2026, jawabannya belum ada."], size=11, tsize=12, align=L, fill=WHITE)
table(s, 7.25, 1.78, 5.48, [["Stakeholder", "Kebutuhan utama", "Konflik"],
    ["Pengguna peneliti: Risvan Dirza, Ph.D.", "akurasi model, rekaman (N1, N5)", "akurasi vs. biaya board"],
    ["Penilai: pembimbing akademik, Dosen Tim TA", "perangkat keras sungguhan, spesifikasi yang bisa diukur", "lingkup vs. 32 minggu"],
    ["Pengguna lain: pengajar, peneliti lab", "mudah dipasang, status jelas (N4)", "sederhana vs. jumlah saluran"],
    ["Pendana: tim dan Prodi (anggaran tunai ≤ Rp1,5 juta)", "biaya terkendali", "anggaran vs. realisme"],
    ["Bukan pengguna: operator kilang", "tidak untuk keputusan operasi", "berlabel prototipe konsep"]],
    [2.05, 1.85, 1.58], size=10, rowh=0.48)
text(s, 7.25, 4.85, 5.48, 1.95, [[("Pembuat: ", {'bold': True}), "Bennaya (sistem kendali, perangkat keras, perangkat lunak board pengendali); Yoga (model proses, model kilang di board, skenario)."],
    [("Pengelola alat setelah TA: ", {'bold': True}), "laboratorium pembimbing industri [ASUMSI, ditanyakan saat validasi]."],
    [("Regulasi dan acuan: ", {'bold': True}), "Pedoman TA [4], IEC 61140 [27]. Mitra: pemasok modul dan PCB [22]–[24]."]], size=11)
note(s, "Kebutuhan sama dengan B100; bobotnya dari AHP B100. Kutipan pengguna diambil dari catatan bimbingan 3 Okt. 2026 dan menyangkut masalah riset. "
        "Validasi untuk alat uji belum dijawab, jadi tidak kami tulis sebagai sudah tervalidasi. Pertanyaan: 'Siapa user-nya?' Peneliti kendali (Pedoman 5.4).")

# ---------- 4. B100: constraints
s = F("B100", "B100, Subbab 2.1.3 dan 2.3 (rangkuman 3/4)", "Analisis batasan", "[1], [3], [4] subbab 4.2, [9], [20], [27], [33]")
table(s, 0.78, 1.78, 11.95, [["Batasan", "Nilai", "Akibat bagi desain"],
    ["Tim dan waktu", "2 orang × ≥ 15 jam/minggu × 32 minggu ≈ 960 jam [4]", "Modul siap pakai; hanya 2 PCB dirancang tim"],
    ["Anggaran tunai", "≤ Rp1,5 juta (batasan proyek, bukan spesifikasi)", "Board milik tim dipakai ulang (Rp0); PLC industri tidak terjangkau"],
    ["Data kilang", "tidak tersedia", "Model disusun dari pustaka dan data publik; alat uji berlabel prototipe konsep"],
    ["Aturan TA", "harus ada perancangan perangkat keras [4]", "Sistem kendali berjalan di perangkat keras sungguhan, tanpa laptop; jumlah board dipilih di B300 (slide 17)"],
    ["HSE", "tegangan ekstra-rendah; panas; limbah elektronik", "Di dalam enclosure hanya 19 V, 5 V, 3,3 V DC (≤ 20 V, S34); adaptor bersertifikat di luar; kenaikan suhu ≤ 15 K (S36); modul dipakai ulang"],
    ["Manufaktur", "dirakit tim di lab, satu unit", "Modul siap pakai di soket; 2 PCB dua lapis dari pabrik PCB; tanpa SMD fine-pitch yang harus disolder tangan"],
    ["Regulasi", "acuan ELV dan IP, bukan sertifikasi", "IEC 61140 (ELV ≤ 120 V DC) [27], IEC 60529 IP20 [33]; diberi label prototipe, bukan alat ukur bersertifikat"],
    ["Lingkup kendali", "lapisan setpoint; proteksi kilang terpisah", "Pengendali tidak menggantikan sistem proteksi; hanya diuji di lab, tidak tersambung ke kilang"],
    ["Komputasi model", "tiap titik operasi v10 dihitung dengan menyelesaikan satu sistem persamaan nonlinier", "Model dinamik dengan Δt tetap di board kilang; v10 tetap offline sebagai acuan"],
    ["Keamanan, kesejahteraan, budaya, global, keberlanjutan", "alat offline, tanpa data rahasia; tidak berdampak langsung pada kesejahteraan atau budaya", "Dashboard web read-only, dengan password; board dipakai ulang; tanpa baterai"]],
    [2.3, 4.0, 5.65], size=11, rowh=0.4, bold_cols=(0,))
note(s, "Batasan utama dikelompokkan: HSE, manufaktur, regulasi, lalu tim, anggaran, data, dan aturan TA. Batasan dari B100 ditambah aturan TA. Anggaran tunai adalah batasan proyek, bukan spesifikasi alat (Catatan bimbingan 17 Des.). "
        "Tegangan di dalam enclosure 19/5/3,3 V DC, semuanya ≤ 20 V. Kapasitas ≈ 960 jam; WBS memakai 720 jam-orang terencana, sisanya cadangan (slide 34–35).")

# ---------- 5. B100: solution alternatives
s = F("B100", "B100, Subbab 2.2 (rangkuman 4/4)", "Alternatif solusi", "[1] Tabel 6–7, A6; [8]")
text(s, 0.78, 1.8, 6.0, 0.3, "Metode kendali (AHP di B100)", size=15, bold=True, color=NAVY)
for i, (nm, v, ch) in enumerate([("S1 Penjadwalan setpoint", 0.243, False), ("S2 Self-optimizing control", 0.403, True), ("S3 Feedback RTO", 0.353, False)]):
    y = 2.3 + i * 0.68
    text(s, 0.78, y, 2.7, 0.45, nm, size=13, bold=ch, anchor=MSO_ANCHOR.MIDDLE)
    b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, I(3.5), I(y + 0.05), I(6.5 * v), I(0.36)); b.fill.solid()
    b.fill.fore_color.rgb = OK if ch else NAVY; b.line.fill.background()
    text(s, 3.55 + 6.5 * v, y, 1.0, 0.45, dec(v, 3), size=13, bold=ch, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.78, 4.4, 6.7, 1.2, ["Kriteria: C1 economic loss 0,394; C2 data dan perhitungan 0,234; C3 implementasi dan penggunaan, C4 penanganan batas, C5 kemudahan pembuktian, masing-masing 0,124. CR ≈ 0,002.",
    "RTO = real-time optimization. Matriks perbandingan berpasangan ada di Lampiran B."], size=12, color=MUTED)
box(s, 7.8, 1.85, 4.93, 2.6, "Bentuk produk (dipilih di B300)", ["B100: model virtual di komputer, pengendali fisik, board antarmuka.",
    "B300: lima arsitektur dibandingkan (slide 17). Yang terpilih: dua embedded board yang tersambung lewat sinyal analog."], size=13, align=L)
text(s, 0.78, 5.75, 11.95, 1.0, "Alur pikirnya: masalah B100 (operasi menjauh dari optimum) → SOC sebagai jawaban → SOC belum diuji di perangkat kendali fisik → alat uji ini mengisi celah itu. Metode kendali dipilih di B100; arsitektur perangkat dipilih di B300 (Pedoman 3.3.6).", size=13)
note(s, "Ringkasan B100 ada di 4 slide (2 di paparan utama, 2 di cadangan). SOC dipilih di B100. Di B300, bentuk produk B100 berubah menjadi dua embedded board; perubahan ini dicatat di Lampiran L.")

# ---------- 6. Why a HIL test bench
s = F("Produk", "Dasar bentuk produk", "Mengapa alat uji hardware-in-the-loop", "[2], [4], [5], [6]")
cols = [("Masukan pembimbing 17 Des. (diuji di slide 17)", ["Harus ada perangkat keras, bukan perangkat lunak saja", "Kilang cukup dimodelkan; perangkat kerasnya adalah pengendali",
          "Embedded board yang mengirim data kilang, bukan komputer biasa", "Fokus pada membangun sistem kendali", "Spesifikasi alat: akurasi, laju sampling, error, overshoot, ukuran, massa, daya"]),
        ("Pedoman dan PPA", ["Pedoman 2: harus mengandung perancangan perangkat keras", "Pedoman 3.3.1: setidaknya bukan software murni di PC, terlebih simulasi dengan software yang sudah ada",
          "Pedoman 5.4: peneliti dapat menjadi user dari testbed", "PPA01: integrasi sistem, perangkat keras dan perangkat lunak"])]
for k, (h, items) in enumerate(cols):
    x = 0.78 + k * 3.75
    text(s, x, 1.8, 3.55, 0.5, h, size=14, bold=True, color=NAVY)
    bullets(s, x, 2.35, 3.55, 4.4, items, size=12)
x = 8.3
text(s, x, 1.8, 4.43, 0.3, "Contoh di PPA02, slide 26", size=14, bold=True, color=NAVY)
table(s, x, 2.2, 4.43, [["", "Kartu Intel Pro1000 XF", "Alat uji ini"],
    ["Klien", "pengguna militer", "pembimbing industri"], ["Efek yang belum diketahui", "pengaruh lingkungan ekstrem terhadap margin daya optik", "pengaruh perangkat kendali fisik terhadap kinerja kendali"],
    ["Produk", "alat eksperimen + prosedur uji", "alat uji + prosedur uji"]], [1.15, 1.6, 1.68], size=11, rowh=0.5, bold_cols=(0,))
text(s, x, 4.6, 4.43, 2.0, ["Tujuan proyek contoh itu: \u201cdesign the experimental equipment and test procedures to determine the effects\u201d.",
    "Bentuk HIL adalah hasil pemilihan arsitektur (G1 dari Pedoman 3.3.1), bukan titik awal."], size=12, color=MUTED)
note(s, "Dasar bentuk produk: aturan TA dan masukan 17 Des. Bentuk HIL baru dipilih setelah alternatif dibandingkan; G1 berasal dari Pedoman. "
        "Pertanyaan: 'Bukankah solusinya sudah ditentukan dari awal?' Lima arsitektur dibandingkan di slide 17.")

# ---------- 7. Research vs prototype + usage scenario
s = F("Produk", "Pemisahan riset dan prototipe", "Riset dan produk TA", "[3], [9], [10], [28]")
box(s, 0.78, 1.85, 4.6, 3.2, "Riset (simulasi tim, bersama pembimbing industri)", ["Model kilang v10: Peng-Robinson, CasADi + IPOPT", "12 tahap per peralatan",
    "SOC robust: 2 daerah, 17 pengukuran, matriks H [28]", "Kendali rasio FF-1/2/3 (rasio make-up refrigeran)"], size=12)
box(s, 8.0, 1.85, 4.73, 3.2, "Produk TA: alat uji sistem kendali", ["Board kilang: model dinamik Δt tetap, diturunkan dari v10", "Rantai sinyal fisik dan panel gangguan",
    "Board pengendali: sistem kendali (PI, c = Hy, mode)", "Dirancang, dibangun, diuji di B400–B500", "Spesifikasi S01–S45"], size=12, fill=HI, edge=RED, tcolor=RED)
arrow(s, 5.4, 2.6, 7.98, 2.6, ["file konfigurasi ≤ 4 kB", "H, c_s, daerah, batas, PI, rasio"], lw=2.55, lh=0.5)
arrow(s, 5.4, 3.65, 7.98, 3.65, ["parameter model dinamik", "dan acuan uji (v10)"], lw=2.55, lh=0.5)
arrow(s, 7.98, 4.6, 5.4, 4.6, ["log CV/MV dan indeks kinerja", "untuk menilai struktur"], lw=2.55, lh=0.5)
text(s, 0.78, 5.25, 11.95, 0.3, "Skenario penggunaan (normal)", size=14, bold=True, color=NAVY)
text(s, 0.78, 5.6, 11.95, 1.3, ["1) pasang alat ≤ 15 menit (S28); 2) muat konfigurasi struktur kendali ≤ 5 menit (S22); 3) pilih skenario gangguan proses; 4) jalankan uji, beri gangguan sinyal, pantau status; 5) unduh log dan indeks kinerja.",
    "Kondisi khusus: data tidak valid → mode BACKUP ≤ 300 ms (S06); kabel putus disimulasikan → kejadiannya tercatat di log; permintaan gas 110% → pengendali menurunkan laju gas (S42).",
    "Pembagian bidang: proses kimia dan model kilang (Yoga); kendali, elektronika, embedded software (Bennaya)."], size=12)
note(s, "Yang dinilai sebagai produk TA adalah alat uji dan sistem kendalinya. Model v10 dan SOC adalah masukan dari riset pembimbing industri dan tidak diubah di B200–B300. "
        "Pertanyaan: 'Apa bedanya dengan riset pembimbing industri?' Riset beliau berupa simulasi; produk kami adalah perangkat yang menjalankan hasilnya.")

# ---------- 8. Need, objective, preliminary goals
s = F("Spesifikasi", "B200, Subbab 1", "Kebutuhan, tujuan, dan sasaran awal", "[3], [6], [7]")
box(s, 0.78, 1.8, 11.95, 1.25, "Pernyataan kebutuhan", ["Dibutuhkan alat untuk menjalankan dan menguji sistem kendali kilang LNG di perangkat kendali fisik, dengan sinyal analog sungguhan dan gangguan sinyal yang bisa diatur (S19–S21). Pengujian ini dilakukan sebelum struktur kendali diajukan ke DCS kilang. Saat ini error ukur dan error perangkat hanya diasumsikan di simulasi (slide 2)."], size=13, align=L)
box(s, 0.78, 3.2, 11.95, 1.4, "Tujuan proyek", ["Merancang dan membangun alat uji hardware-in-the-loop: model dinamik kilang berjalan di embedded board pertama, sistem kendali di board kedua, keduanya tersambung lewat rantai sinyal analog dan panel gangguan. Alat dilengkapi prosedur uji untuk mengukur kinerja sistem kendali (steady-state error, overshoot, settling time, pelanggaran batas) saat diberi gangguan sinyal dan gangguan proses."], size=13, align=L, fill=HI, edge=RED, tcolor=RED)
table(s, 0.78, 4.8, 5.8, [["Sasaran awal", "Ukuran"], ["Semua angka kolom TA tercapai", "S01–S45 lulus di B500"], ["Gangguan diberikan saat uji berjalan", "4 jenis (S19)"],
    ["Berjalan tanpa laptop", "S23, S28"], ["Anggaran dan waktu", "≤ Rp1,5 juta; selesai Monev B500 (W14)"]], [2.6, 3.2], size=11, rowh=0.38)
table(s, 6.95, 4.8, 5.78, [["Termasuk spesifikasi (sifat alat)", "Bukan spesifikasi (hasil ukur alat)"],
    ["Akurasi model, waktu, saluran sinyal, kinerja kendali, injeksi gangguan, rentang skenario, operasi, fisik", "Kerugian ekonomi suatu struktur kendali (SP1 B100): perkiraan dampaknya dibahas di akhir (slide 38)"],
    ["Kolom TA: angka yang diuji di B500. Kolom Ideal: sasaran bila sumber daya tidak terbatas", "Angka biaya kilang yang bergantung pada perusahaan dan SOP-nya"]],
    [1, 1], size=11, rowh=0.6)
note(s, "Kebutuhan dan tujuan ditulis untuk alat: menguji sistem kendali di perangkat fisik. Kerugian ekonomi bukan spesifikasi; hanya dibahas di akhir. "
        "Kolom TA berisi angka yang ditagih di B500; kolom Ideal berisi sasaran pembimbing industri.")

# ---------- 8b. Must-pass specifications
s = F("Spesifikasi", "B200, Subbab 2 (ringkasan register)", "Spesifikasi wajib lulus", "[1] Tabel 4 (Kano), batasan B100; register lengkap S01–S45 dan alasan tiap baris di cadangan dan Lampiran E")
for k, (gname, why, LL) in enumerate(MUST_GROUPS):
    x = 0.78 + k * 4.05
    box(s, x, 1.75, 3.85, 1.15, f"{gname} ({len(LL)})", why, size=10, tsize=11, align=PP_ALIGN.LEFT, fill=WHITE)
    table(s, x, 3.05, 3.85, [["ID", "Besaran", "TA"]] + [[i, MUST_SHORT[i], SP[i][3]] for i in LL], [0.5, 2.05, 1.3], size=9, rowh=0.3, bold_cols=(0,))
text(s, 0.78, 5.9, 11.95, 0.5, [[(f"{len(MUST)} dari {len(SPECS)} spesifikasi wajib lulus. ", {'bold': True, 'color': NAVY}),
    f"{len(SPECS) - len(MUST)} lainnya adalah spesifikasi kinerja: diuji dan dilaporkan sesuai prioritas. Hasil gagal di sana menjadi temuan tentang struktur kendali atau model, bukan alasan alat gugur."]], size=10)
text(s, 0.78, 6.4, 11.95, 0.6, "Baris berwarna di register (cadangan) = wajib lulus. Contoh yang tidak wajib: S14–S18 (overshoot, settling time) mengukur sistem kendali yang diuji, bukan alatnya; S37–S38 (akurasi model) tidak menentukan, karena efek perangkat diukur sebagai selisih dua uji pada model yang sama.", size=9, color=MUTED)
note(s, "Kriteria pemilihan ada tiga. (1) Syarat gugur Kano B100: N3 perintah tepat waktu (S01, S02, S05, S39) dan N2 batas proses (S41). "
        "(2) Keabsahan hasil uji: kalau rantai sinyal (S07, S08, S13), integritas data (S12), injeksi gangguan (S19, S20), atau rekaman dan keterulangan (S25, S26) gagal, angka yang dikeluarkan alat tidak bisa dipakai. "
        "(3) Batasan B100 dan keselamatan: S30–S34 dari batasan tegangan rendah dan portabilitas, S06 perilaku aman saat data hilang. "
        "Kalau ditanya 'kenapa S03 jitter tidak wajib?': S03 diukur dari data yang sama dengan S02 dan dilaporkan, tetapi dampaknya sudah tertangkap oleh S05 dan tunda total. "
        "Kalau ditanya 'kenapa kinerja kendali tidak wajib?': S14–S18 dan S40, S42 adalah sifat struktur kendali yang diuji; alat uji justru ada untuk mengukurnya.")

# ---------- 9–14. Spec register
groups = [("A",), ("B",), ("C", "D"), ("E",), ("F",), ("G", "H", "I")]
TITLES = ["Waktu alat uji dan sistem kendali", "Saluran sinyal", "Kinerja sistem kendali dan injeksi gangguan sinyal", "Pengoperasian dan rekaman data",
          "Fisik, daya, dan lingkungan", "Model kilang, kinerja di model, dan gangguan proses"]
NOTES = ["S01–S36 menyangkut perangkat keras alat uji; spesifikasi model kilang ada di akhir register (S37–S45, slide 14). S01 adalah cadangan waktu board kilang: model berjalan real-time (1:1), dan tiap periode hitung selesai dalam ≤ 10% dari panjang periode itu.",
         "Error dan resolusi dihitung terhadap rentang sinyal. Batas TA 1% memberi ruang cadangan terhadap anggaran error desain 0,11% (0,16% bila ketidakpastian multimeter ikut dihitung; slide 25).",
         "Overshoot, settling time, perpindahan daerah operasi, dan lonjakan perintah (bump) adalah spesifikasi sistem kendali di perangkat (Catatan bimbingan 17 Des.). Injeksi gangguan sinyal S19–S21 memakai panel gangguan M5.",
         "Rekaman memakai 5 field wajib; keterulangan dinyatakan dalam % rentang CV, bukan USD/jam.",
         "Ukuran, massa, daya, dan catu daya menjawab pertanyaan 'bendanya seperti apa, portabel atau tidak'. Alat ini portabel dan bisa dibawa satu orang.",
         "S37–S45 menyangkut model kilang yang dijalankan alat uji, bukan perangkat kerasnya, jadi ditaruh paling akhir. S40–S42 dibaca dari log nilai proses di model, bukan dari hasil baca ADC; S42 menjawab pertanyaan 'gas harus dikurangi berapa persen'. Suhu air laut, laju gas, dan N₂ (S43–S45) adalah gangguan, bukan CV atau MV; rentangnya dibatasi pada titik yang punya optimum layak di v10."]
for k, gs in enumerate(groups):
    rows = [["ID", "Besaran", "TA", "Ideal", "N", "Instrumen uji"]]
    for g in gs:
        for sp in SPECS:
            if sp[1] == g: rows.append([sp[0], sp[2], sp[3], sp[4], sp[9].replace("Batasan", "bts"), sp[6]])
    s = F("Spesifikasi", f"B200, Subbab 2 (register {k+1}/6): " + ", ".join(f"{g} {GROUPS[g]}" for g in gs), TITLES[k],
          "[1], [3], [9]; alasan dan sumber tiap baris di Lampiran E; baris berwarna = wajib lulus")
    rh = 0.44 if len(rows) <= 9 else 0.4
    table(s, 0.78, 1.78, 11.95, rows, [0.55, 5.3, 1.55, 1.55, 0.55, 2.45], size=12 if len(rows) <= 9 else 11, rowh=rh, bold_cols=(0,), hi_rows=tuple(i for i, r in enumerate(rows) if r[0] in MUST))
    ytxt = 1.78 + rh * len(rows) + 0.15
    if k == 5:
        text(s, 0.78, ytxt, 11.95, 0.3, "Kelompok I adalah masukan skenario (gangguan), bukan CV atau MV; titik uji ditulis sebagai rentang. S40–S42 dibaca dari log nilai proses di model.", size=10, color=MUTED)
        text(s, 0.78, ytxt + 0.33, 11.95, 0.6, "Kapasitas maksimum (S42): laju gas tertinggi yang masih memenuhi semua batas proses di model, ≈ 107,8% dari nominal pada suhu air laut 9 °C [9]. Permintaan 110% adalah kondisi uji overload yang ditetapkan tim di B100 [1]; pengendali harus menurunkan laju gas ke ≥ 95% kapasitas maksimum tanpa melanggar batas (S41).", size=10, color=MUTED)
    elif k == 2:
        text(s, 0.78, ytxt, 11.95, 0.3, "Loop pada S14–S15: 5 loop PI (superheat PR1, PR2, LR, SR dan T_LNG), setpoint-nya dari lapisan c = Hy tiap 1 s; CV yang melewati saluran analog: T_LNG, superheat SR, tekanan discharge PR, daya motor LR (batas). MV dan daftar lengkapnya di slide 26. Steady-state error CV dibaca di model (S40).", size=10, bold=True, color=NAVY)
    elif k == 0:
        text(s, 0.78, ytxt, 11.95, 0.6, "Kondisi uji umum: " + KONDISI + ". Satu baris = satu besaran = satu angka. Urutan register: perangkat keras S01–S36, model kilang S37–S45.", size=11, color=MUTED)
    elif k == 1:
        text(s, 0.78, ytxt, 11.95, 0.6, "Dalam satuan fisik: 1% rentang AI1 = 0,2 K pada T_LNG (rentang −165…−145 °C); 0,05% = 0,01 K.", size=11, color=MUTED)
    elif k == 3:
        text(s, 0.78, ytxt, 11.95, 0.6, "Bahasa tampilan, kartu petunjuk, dan log: Bahasa Indonesia, istilah teknik dalam bahasa Inggris; diperiksa bersama T-S28.", size=11, color=MUTED)
    elif k == 4:
        text(s, 0.78, ytxt, 11.95, 0.6, "bts = batasan B100. Penyimpanan dan pengangkutan: −10–50 °C, kelembapan ≤ 80% non-condensing [ASUMSI], tidak diuji di B500.", size=11, color=MUTED)
    note(s, NOTES[k] + (" Urutan register: perangkat keras dulu, model kilang di akhir." if k == 0 else ""))

# ---------- 15. Verification plan (B200)
s = F("Spesifikasi", "B200, Subbab 3: rencana verifikasi (dijalankan di B500)", "Rencana verifikasi spesifikasi", "[7], [31] Bab 8; tabel per baris di Lampiran F")
lv = [("Kebutuhan N1–N5", "Validasi pengguna"), ("Spesifikasi S01–S45", "Uji sistem (T-S01…T-S45)"), ("Arsitektur M1–M6", "Uji integrasi AI, AO, D1–D4"), ("Desain rinci M2.x–M6.x", "Uji unit, dengan stub")]
for i, (a, b) in enumerate(lv):
    y = 1.85 + i * 0.62; dx = i * 0.45
    box(s, 0.78 + dx, y, 2.9, 0.5, a, None, tsize=11, fill=WHITE)
    box(s, 9.83 - dx, y, 2.9, 0.5, b, None, tsize=11)
    arrow(s, 3.7 + dx, y + 0.25, 9.81 - dx, y + 0.25, None, both=True, color=GREY, width=1)
text(s, 4.9, 4.33, 3.6, 0.3, "Model V: tiap tingkat desain punya ujinya sendiri", size=11, color=MUTED, align=C)
table(s, 0.78, 4.7, 11.95, [["Kelompok", "Instrumen (ketidakpastian)", "Jumlah percobaan", "Lulus jika (TA)"],
    ["A waktu, G model kilang", "logic analyzer 24 MHz (≈ 0,04 µs); log 10 Hz + skrip", "1 jam; 10 titik; 8 loop", "persentil 99 atau semua titik ≤ batas"],
    ["B saluran, D injeksi", "multimeter 4½ digit (±0,05% + 2 digit)", "11 titik × 6 saluran; 5 bias", "semua titik ≤ batas"],
    ["C kinerja kendali, H dan I di model", "log CV/MV + skrip analisis", "5 loop × 3; 3 skenario × 30 menit", "semua loop ≤ batas; S41 = 0"],
    ["E operasi, F fisik", "stopwatch, power meter DC, timbangan, termokopel", "3–30 kali, lihat Lampiran F", "semua percobaan ≤ batas"]],
    [2.6, 4.4, 2.6, 2.35], size=11, rowh=0.4)
note(s, "Verifikasi adalah bagian B200; prosedurnya dijalankan di B500. Tiap spesifikasi punya satu baris uji di Lampiran F, lengkap dengan prosedur, kondisi, dan jumlah percobaan. "
        "Semua alat ukur dipinjam dari lab; logic analyzer dibeli hanya bila lab tidak punya.")
