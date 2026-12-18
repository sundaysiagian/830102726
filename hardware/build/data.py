"""Spec register of the SOC test bench (B200), single source for hardware/spesifikasi.{md,csv} and the 18 Dec deck.
Every number: a repo file, a cited source [n] (list in REFS), or [ASUMSI]."""

# (id, kelompok, besaran, TA, Ideal, prosedur, alat, lulus, sumber, asal B100)
SPECS = [
 # A. Kesetiaan model kilang di papan
 ("S01","A","Selisih biaya tunak J model dinamik mendekati ideal di papan kilang terhadap v10, gangguan sama","≤ 1 % J","≤ 0,1 % J",
  "10 titik gangguan sah dari himpunan D; bandingkan J papan dengan J v10","log papan + berkas v10","semua titik di bawah batas",
  "TA: [3] §11; Ideal [ASUMSI]","N5/F5 (SP7)"),
 ("S02","A","Galat kerugian (J − J*) model dinamik terhadap v10","≤ 20 USD/jam","≤ 5 USD/jam",
  "titik yang sama dengan S01; hitung J − J* di papan dan di v10","log papan + berkas v10","semua titik di bawah batas",
  "Ideal: di bawah rugi SOC maksimum 4,76 USD/jam pada galat E1 [9]; TA: ≈ 1/7 rugi jarak aman 147,9 USD/jam [9] [ASUMSI]","N1/F1"),
 ("S03","A","Konstanta waktu tiap loop model dinamik terhadap model loop acuan","±20 %","±5 %",
  "uji langkah terbuka pada 8 loop; cocokkan orde-1 + tunda","log papan","8 dari 8 loop di dalam batas",
  "acuan τ 0,92–133,9 s [9 dynamics.json]; batas [ASUMSI]","N5/F5"),
 ("S04","A","Periode langkah model dinamik","≤ 10 ms","≤ 1 ms",
  "catat waktu tiap langkah selama 1 jam","pin uji + penganalisis logika","persentil 99 di bawah batas",
  "= 1/10 periode pindai S05 [ASUMSI]","N3/F3"),
 ("S42","A","Kecepatan model dinamik terhadap waktu nyata, pada langkah S04","≥ 10×","≥ 20×",
  "jalankan 1 jam waktu kilang; ukur waktu hitung tiap langkah","pin uji + penganalisis logika","persentil 99 waktu hitung ≤ 1/10 langkah (TA)",
  "keputusan tim 18 Des. [3]; syarat gugur papan kilang","N3/F3"),
 # B. Waktu pengendali
 ("S05","B","Periode pindai loop cepat pengendali","100 ms","50 ms",
  "ukur selang antarpindai selama 1 jam","pin uji + penganalisis logika","rerata dalam ±1 %",
  "tunda terkecil θ = 0,28 s [9]; Ts/2 = 0,05 s menambah 18 % θ [14]","N3/F3 (SP3)"),
 ("S06","B","Jitter periode pindai (persentil 99 |Ts − nominal|)","≤ 5 ms","≤ 1 ms",
  "data S05","penganalisis logika 24 MHz [24]","persentil 99 di bawah batas","TA: [3] §11; Ideal [ASUMSI]","N3/F3"),
 ("S07","B","Periode lapisan SOC dan kendali rasio","1 s","1 s",
  "ukur selang pembaruan setpoint selama 1 jam","penganalisis logika","rerata dalam ±1 %",
  "τc lapisan atas ≥ 10 s, Ts = τc/10 [10]","N1/F1"),
 ("S08","B","Latensi dari data ukur valid ke perintah keluar","≤ 100 ms","≤ 20 ms",
  "beda waktu bingkai ukur terakhir dan perintah pertama, 1 jam","penganalisis logika","maksimum di bawah batas","B100 SP3 [1]","N3/F3 (SP3)"),
 # C. Saluran sinyal
 ("S09","C","Galat total saluran analog ukur, setelah kalibrasi","≤ 0,5 % rentang","≤ 0,1 % rentang",
  "11 titik 0–100 % rentang tiap saluran; bandingkan nilai kirim dan nilai baca","multimeter 4½ digit + log","semua titik di bawah batas",
  "TA: [3] §11; Ideal: kelas pemancar industri 0,04 % [25]","N2/F2"),
 ("S10","C","Resolusi saluran analog ukur","≥ 12 bit","≥ 16 bit",
  "naikkan nilai kirim 1 kode; catat perubahan terkecil yang terbaca","log","perubahan terbaca ≤ 1/4096 rentang","TA: [3] §11; Ideal [ASUMSI]","N2/F2"),
 ("S11","C","Jumlah saluran analog ukur (kabel nyata)","≥ 4","≥ 14",
  "hitung dan uji tiap saluran dengan S09","daftar sinyal","jumlah lulus S09 ≥ batas",
  "TA: [3] §11; Ideal: semua 14 sinyal batas [10]","N2/F2"),
 ("S12","C","Jumlah saluran analog perintah (kabel nyata)","≥ 2","≥ 16",
  "hitung dan uji dengan prosedur S09","daftar sinyal","jumlah lulus ≥ batas","TA [ASUMSI]; Ideal: semua ≈ 16 setpoint [10]","N3/F3"),
 ("S13","C","Jumlah sinyal ukur yang sampai ke pengendali (analog + digital)","31","31",
  "periksa isi tiap bingkai terhadap daftar sinyal","log","31 dari 31","17 pengukuran SOC + 14 sinyal batas [10]","N1/F1"),
 ("S14","C","Bingkai digital hilang atau rusak tanpa injeksi gangguan","≤ 0,1 %","≤ 0,01 %",
  "hitung urutan dan CRC bingkai selama 1 jam","log","di bawah batas","[ASUMSI]","N3/F3"),
 # D. Kinerja kendali
 ("S15","D","Lewatan (overshoot) CV pada perubahan setpoint, tiap loop","≤ 10 %","≤ 5 %",
  "langkah setpoint 5 % rentang pada tiap loop","log CV","semua loop di bawah batas","Ideal: [3] §11; TA [ASUMSI]","N2/F2"),
 ("S16","D","Waktu tunak 2 % di alat uji per waktu tunak simulasi acuan","≤ 1,2","≤ 1,05",
  "langkah yang sama di alat uji dan di simulasi ideal dengan PI yang sama","log CV","semua loop di bawah batas","[ASUMSI]","N1/F1"),
 ("S17","D","Galat tunak CV, nilai sebenarnya di model papan","≤ 0,5 % rentang","≤ 0,1 % rentang",
  "rerata 60 s setelah tunak, tiap loop","log nilai sebenarnya","semua loop di bawah batas","= S09 (galat ukur menjadi galat tunak) [12]","N1/F1"),
 ("S18","D","Pelanggaran batas proses sebenarnya selama skenario uji","0","0",
  "periksa tiap sampel nilai sebenarnya terhadap batas","log model papan","nol sampel melewati batas","B100 SP2, syarat gugur [1]","N2/F2 (SP2)"),
 ("S19","D","Waktu pindah daerah operasi setelah syaratnya terpenuhi","≤ 3 pindai SOC (3 s)","≤ 1 pindai SOC (1 s)",
  "skenario yang melintasi batas daerah R1–R2, 10 kali","log mode dan daerah","10 dari 10 di bawah batas","TA: [3] §11; daerah R1/R2 [9]","N2/F2"),
 ("S20","D","Pindah daerah tanpa sebab (karena derau) per jam","≤ 1","0",
  "1 jam pada titik dekat batas daerah, derau ukur nominal","log daerah","di bawah batas","[ASUMSI]","N2/F2"),
 ("S21","D","Lonjakan perintah saat pindah AUTO ↔ MANUAL","≤ 0,5 % rentang","≤ 0,1 % rentang",
  "30 kali pindah mode tiap arah","log perintah","semua di bawah batas","Ideal: B100 SP5 [1]; TA [ASUMSI]","N4/F4 (SP5)"),
 ("S22","D","Waktu masuk BACKUP setelah data tidak valid","≤ 300 ms","≤ 200 ms",
  "putus kabel, bingkai rusak, bingkai terlambat; 30 kali tiap jenis","penganalisis logika","semua di bawah batas","B100 SP5 [1]","N4/F4 (SP5)"),
 # E. Injeksi gangguan sinyal
 ("S23","E","Jenis gangguan sinyal yang dapat disuntikkan saat uji berjalan","4","6",
  "suntikkan tiap jenis satu kali dan periksa jejaknya di log","log","semua jenis tercatat",
  "TA: bias, derau tambahan, putus, katup macet [3] §6; Ideal + nilai beku, tunda [ASUMSI]","N2/F2"),
 ("S24","E","Ketepatan bias yang disuntikkan","±0,5 % rentang","±0,1 % rentang",
  "5 nilai bias; bandingkan nilai setel dan beda bacaan","multimeter + log","semua di dalam batas","= S09 [ASUMSI]","N2/F2"),
 ("S25","E","Rentang bias yang dapat disuntikkan","±5 % rentang","±10 % rentang",
  "putar ke kedua ujung, ukur","multimeter","kedua ujung mencapai batas","TA: Monev ±5 % [1]; Ideal [ASUMSI]","N2/F2"),
 # F. Gangguan proses (masukan skenario)
 ("S26","F","Rentang suhu air laut","6–9 °C","3–9 °C",
  "skenario pada ujung dan tengah rentang","log model papan","kerugian terhitung pada semua titik",
  "Hammerfest 3–9 °C [21]; 3 °C tanpa optimum acuan sah di v10 [9]","N1/F1"),
 ("S27","F","Rentang laju gas masuk (terhadap nominal)","100–103 %","90–110 %",
  "skenario pada ujung rentang","log","kerugian terhitung pada semua titik","D ±3 % [9]; −3 % tanpa acuan sah [9]; Ideal B100 A4 [1]","N1/F1"),
 ("S28","F","Rentang fraksi nitrogen gas masuk","±0,002","±0,005",
  "skenario pada ujung rentang","log","kerugian terhitung","TA: himpunan D [9]; Ideal [ASUMSI]","N1/F1"),
 ("S29","F","Laju gas tercapai saat permintaan melebihi kapasitas, per kapasitas","≥ 95 %","≥ 99 %",
  "permintaan 110 % pada air laut 9 °C; kapasitas model 107,8 %","log","laju tercapai ≥ batas dan S18 = 0",
  "kapasitas 107,8 % dan batas motor PR 104,0 % di 9 °C [9 borders.json]; batas [ASUMSI]","N2/F2 (SP8)"),
 # G. Konfigurasi, pengoperasian, pengukuran
 ("S30","G","Waktu memuat konfigurasi baru, tanpa memprogram ulang","≤ 5 menit","≤ 1 menit",
  "muat berkas baru; ukur sampai uji pertama berjalan, 5 kali","stopwatch","5 dari 5 di bawah batas","[3] §11","N5/F5"),
 ("S31","G","Waktu nyala sampai siap uji, tanpa komputer luar","≤ 60 s","≤ 30 s",
  "nyalakan dari mati, 10 kali","stopwatch","10 dari 10 di bawah batas","[3] §11","N4/F4"),
 ("S32","G","Waktu pembaruan tampilan status","≤ 1 s","≤ 0,2 s",
  "ubah mode; ukur jeda ke tampilan, 30 kali","penganalisis logika","semua di bawah batas","B100 SP4 [1]","N4/F4 (SP4)"),
 ("S33","G","Kelengkapan rekaman tiap uji","100 %","100 %",
  "audit isi log terhadap daftar butir rekaman","daftar periksa","semua butir ada","B100 SP6 [1]","N5/F5 (SP6)"),
 ("S34","G","Keterulangan kerugian terukur (3 ulangan, kondisi sama)","±5 USD/jam","±0,5 USD/jam",
  "ulangi 3 skenario 3 kali","log","sebaran di bawah batas","Ideal: B100 SP6 [1]; TA [ASUMSI]","N5/F5 (SP6)"),
 ("S35","G","Galat hitung kerugian di alat uji terhadap hitung ulang dari log","≤ 1 USD/jam","≤ 0,1 USD/jam",
  "hitung ulang J dari log dengan skrip terpisah","log + skrip","semua uji di bawah batas","[ASUMSI]","N1/F1"),
 # H. Fisik
 ("S36","H","Daya listrik total","≤ 30 W","≤ 20 W",
  "ukur arus dan tegangan tiap masukan DC selama uji 1 jam","meter daya DC","maksimum di bawah batas","keputusan tim 18 Des. [3]; papan kilang 7–25 W [20]","Batasan B100"),
 ("S37","H","Ukuran luar (p × l × t)","≤ 350 × 250 × 120 mm","≤ 300 × 200 × 80 mm",
  "ukur kotak tertutup","penggaris/jangka sorong","ketiga sisi di bawah batas","kotak sepatu [3] §11 [ASUMSI]","Batasan B100"),
 ("S38","H","Massa (tanpa adaptor)","≤ 2,5 kg","≤ 1,5 kg","timbang","timbangan digital","di bawah batas","[ASUMSI]","Batasan B100"),
 ("S39","H","Sumber daya","adaptor DC bawaan papan kilang + 5 V DC untuk pengendali","satu masukan DC",
  "jalankan uji 1 jam dari masukan yang disebut","meter daya DC","berjalan tanpa sumber lain","catu 19 V, 45 W [29]; keputusan tim 18 Des. [3]","Batasan B100"),
 ("S40","H","Waktu pasang, dari kotak tertutup sampai uji berjalan","≤ 10 menit","≤ 5 menit",
  "orang di luar tim mengikuti kartu petunjuk, 3 orang","stopwatch","3 dari 3 di bawah batas","[ASUMSI]","N4/F4"),
 ("S41","H","Tegangan tertinggi di dalam kotak","≤ 20 V DC","≤ 20 V DC",
  "ukur semua titik di dalam kotak","multimeter","semua ≤ 20 V","masukan 19 V [29]; tegangan ekstra-rendah (SELV) [27]; B100 tegangan rendah [1]","Batasan B100"),
]

GROUPS = {"A":"Kesetiaan model kilang di papan","B":"Waktu pengendali","C":"Saluran sinyal",
          "D":"Kinerja kendali","E":"Injeksi gangguan sinyal","F":"Gangguan proses","G":"Konfigurasi, pengoperasian, pengukuran","H":"Fisik dan keselamatan"}

REFS = [
 "[1] Tim TA TA2627.01.038, Dokumen B100-TA2627.01.038 rev. 2, Prodi Teknik Elektro ITB, 29 Okt. 2026 (submissions/b100-002.pdf).",
 "[2] Catatan presentasi B200–B300, 17 Des. 2026 (context/feedback/2026-12-17-presentasi-b200-b300-catatan.md).",
 "[3] Keputusan tim 18 Des. 2026: produk berupa test bench SOC (context/decisions-2026-12-18-testbench.md).",
 "[4] Prodi Teknik Elektro ITB, Pedoman Pelaksanaan TA Capstone, versi Okt. 2026, subbab 2, 3.3.1, 3.3.4–3.3.6, 5.4.",
 "[5] Tim Pengajar EL4090, PPA01 Introduction, 2026, slide 10–11, 28–29.",
 "[6] Tim Pengajar EL4090, PPA02 Problem Formulation, 2026, slide 24–25.",
 "[7] Tim Pengajar EL4090, PPA05 Engineering Specification and Verification, 2026.",
 "[8] Tim Pengajar EL4090, PPA03a/b Solution Determination dan AHP, 2026.",
 "[9] Tim TA, model kilang v10: model/v10/STATUS.md dan results/*.json (dynamics, borders, soc_robust_design), 16 Des. 2026.",
 "[10] Tim TA, B200-002 dan B300-001, 16 Des. 2026; context/b200-b300/TRACE.md.",
 "[11] J. B. Jensen dan S. Skogestad, Optimal operation of a mixed fluid cascade LNG plant, ESCAPE-16, 2006.",
 "[12] V. Alstad, S. Skogestad, E. S. Hori, Optimal measurement combinations as controlled variables, J. Process Control 19, 2009.",
 "[13] M. G. Jacobsen dan S. Skogestad, Active constraint regions for optimal operation, Ind. Eng. Chem. Res. 50, 2011.",
 "[14] S. Skogestad, Simple analytic rules for model reduction and PID controller tuning, J. Process Control 13, 2003.",
 "[15] Texas Instruments, ADS111x data sheet SBAS444E, Des. 2024, subbab 5.5.",
 "[16] Microchip, MCP4728 data sheet DS22187E, Electrical Characteristics.",
 "[17] Espressif, ESP32 Series Datasheet, subbab 4.9 (Tabel 4-3, 4-4, 4-6) dan Tabel 5-4.",
 "[18] Espressif, ESP32-DevKitC V4 User Guide, docs.espressif.com.",
 "[19] Raspberry Pi Ltd, Raspberry Pi 3 Model B, halaman produk raspberrypi.com.",
 "[20] NVIDIA, Jetson Orin Nano Developer Kit User Guide (daya 7–25 W), docs.nvidia.com; NVIDIA Technical Blog, \u201cJetson Orin Nano Developer Kit gets a super boost\u201d (mode 25 W, CPU 1,7 GHz, 102 GB/s), Des. 2024.",
 "[21] thinkstep AG, Greenhouse Gas Intensity of Natural Gas, 2017, hlm. 51.",
 "[22] Sirkuitku, layanan cetak PCB FR4 Rp1.200/cm², diakses 29 Okt. 2026.",
 "[23] CNC Store Bandung, ESP32-DevKitC V4 WROOM-32D Rp81.500, diakses 15 Des. 2026.",
 "[24] Eltech Online, USB logic analyzer 24 MHz 8 kanal, diakses 15 Des. 2026.",
 "[25] Emerson, Rosemount 3051 Pressure Transmitter, lembar data 00813-0105-4001 (akurasi acuan 0,04 % rentang).",
 "[26] K. J. Åström dan R. M. Murray, Feedback Systems, ed. 2, 2021, Bab 11.",
 "[27] IEC 61140, Protection against electric shock (tegangan ekstra-rendah, SELV).",
 "[28] A. Verheyleweghen dan J. Jäschke, Self-optimizing control of an LNG liquefaction plant, J. Process Control 74, 2019.",
 "[29] Core Electronics, NVIDIA Jetson Orin Nano Super Developer Kit, spesifikasi produk (catu 19 V 45 W; 100 × 79 × 21 mm), diakses 18 Des. 2026.",
]

# ---- Architecture selection (S2). Criterion weights = share of spec rows each criterion covers.
CRIT = [  # (code, name, spec ids)
 ("K1","Efek sinyal nyata dapat diukur",["S09","S10","S11","S12","S13","S14","S23","S24","S25"]),
 ("K2","Ketepatan waktu",["S04","S05","S06","S07","S08","S19","S22","S32"]),
 ("K3","Kesetiaan model dan skenario",["S01","S02","S03","S42","S26","S27","S28","S29"]),
 ("K4","Pengoperasian mandiri",["S30","S31","S33","S34","S35","S40"]),
 ("K5","Daya, ukuran, massa, keselamatan",["S36","S37","S38","S39","S41"]),
 ("K6","Kinerja kendali di perangkat",["S15","S16","S17","S18","S20","S21"]),
]
GATES = [("G1","Bukan perangkat lunak murni di PC (Pedoman 2, 3.3.1 [4])"),
         ("G2","Kas ≤ Rp1,5 juta (B100 [1])"),
         ("G3","Tanpa laptop saat beroperasi (keputusan 18 Des. [3])")]
ARCH = [  # (code, name, gates pass?, scores K1..K6, reason)
 ("A1","Simulasi di satu komputer (software-in-the-loop)",[False,True,False],[1,3,5,5,3,3],
  "gagal G1 dan G3; efek ADC, kabel, dan jitter tidak ada"),
 ("A2","Satu papan menjalankan kilang dan pengendali",[True,True,True],[1,3,4,4,5,3],
  "tanpa rantai sinyal; kedua tugas berebut prosesor yang sama"),
 ("A3","Dua papan, tautan analog nyata + digital",[True,True,True],[5,4,4,4,4,4],
  "rantai sinyal nyata dapat diukur dan diganggu; kilang dan pengendali terpisah"),
 ("A4","PLC industri sebagai pengendali + papan kilang",[True,False,True],[5,5,4,3,3,3],
  "gagal G2: PLC dengan I/O analog di atas batas kas [ASUMSI]; matriks c = Hy dan logika daerah lebih sulit"),
 ("A5","Dua papan, tautan digital saja",[True,True,True],[2,4,4,4,4,4],
  "hanya gangguan tingkat bingkai; tidak ada galat konversi analog"),
]
# ---- Board selection (owned boards first). Criteria tied to specs.
BCRIT = [("B1","Waktu langkah/pindai (S04, S05, S06)"),("B2","Daya (S36)"),("B3","Waktu nyala (S31)"),
         ("B4","Berkas konfigurasi dan halaman ponsel (S30)"),("B5","I/O: I2C, UART, GPIO (S11–S13)"),("B6","Ukuran (S37)")]
BW = [0.25,0.20,0.15,0.15,0.15,0.10]   # controller board weights [ASUMSI], ordered by the spec group weights
# Plant board: model fidelity first; S42 (>= 10x real time) is a knock-out
PCRIT = [("B0","Kesetiaan model: model dinamik penuh (S01–S03, S42)")] + BCRIT
PW = [0.30,0.20,0.10,0.10,0.10,0.10,0.10]  # [ASUMSI]
PLANT = [("Jetson Orin Nano Super Developer Kit (milik tim)","lulus [ASUMSI, diukur]",[5,5,2,3,5,4,3],"6 inti CPU 1,7 GHz, 102 GB/s, 7–25 W [20]; 100 × 79 × 21 mm [29]"),
         ("Raspberry Pi 3 Model B (milik tim)","belum diukur",[2,3,4,4,5,4,4],"4 inti 1,2 GHz, 1 GB [19]; dipakai hanya bila lulus S42"),
         ("Papan Raspberry Pi kecil (milik tim, model belum pasti)","belum diukur",[1,2,5,4,4,4,5],"model perlu dipastikan GOY"),
         ("ESP32 kedua","gagal",[1,2,5,5,2,4,5],"tanpa sistem berkas; memori tidak cukup untuk model dinamik penuh")]
CTRL  = [("ESP32-DevKitC V4 WROOM-32D (milik tim)",[5,5,5,3,4,5],"2 inti hingga 240 MHz, UART hingga 5 MBaud [17]; FreeRTOS, pindai deterministik"),
         ("Raspberry Pi 3 Model B",[2,4,4,5,4,4],"Linux tanpa patch waktu-nyata: jitter tidak terjamin [ASUMSI]"),
         ("Jetson Orin Nano",[2,1,3,5,4,3],"daya 7–25 W [20], Linux")]

def wsum(w, s): return sum(a*b for a,b in zip(w,s))
def crit_weights():
    n = sum(len(c[2]) for c in CRIT); return [len(c[2])/n for c in CRIT]

# ---- Design data (S3)
SIGNALS = [  # (kode, sinyal, arah, jenis, rentang besaran -> listrik, laju, sumber besaran)
 ("AI1","Suhu LNG keluar penukar subcooling, T_LNG","kilang → pengendali","analog","−165 … −145 °C → 0–3,0 V","10 Hz","batas −155 °C [9]; harga 242,1 USD/jam per K [9]"),
 ("AI2","Superheat isap SR","kilang → pengendali","analog","0 … 30 K → 0–3,0 V","10 Hz","batas ≥ 10 K; 27,9 USD/jam per K [9]"),
 ("AI3","Tekanan buang PR","kilang → pengendali","analog","15 … 30 bar → 0–3,0 V","10 Hz","nominal 23,98 bar; pr.cond 218,3 USD/jam per bar [9]"),
 ("AI4","Daya motor LR","kilang → pengendali","analog","0 … 40 MW → 0–3,0 V","10 Hz","32,99 MWe, rating 32 [9]"),
 ("AO1","Perintah daya kompresor SR (MV loop T_LNG)","pengendali → kilang","analog","0 … 100 % → 0–3,0 V","10 Hz","pasangan T_LNG ← W_SR1 [10]"),
 ("AO2","Perintah bukaan katup rasio FF-1","pengendali → kilang","analog","0 … 100 % → 0–3,0 V","1 Hz","FF-1 [9 ratios.json]"),
 ("D1","27 pengukuran lain (SOC dan batas)","kilang → pengendali","RS-485, 460,8 kbaud","float32, 120 B per bingkai","10 Hz","17 + 14 = 31 sinyal [10]"),
 ("D2","14 perintah lain (setpoint, FF-2, FF-3)","pengendali → kilang","RS-485","float32, 68 B per bingkai","10 Hz","≈ 16 setpoint [10]"),
 ("D3","Konfigurasi (H, c_s, daerah, batas, PI, rasio, hash)","kilang → pengendali","RS-485","≤ 4 kB, sekali muat","sesuai perlu","[3] §6"),
 ("D4","Log pengendali (mode, daerah, peristiwa)","pengendali → kilang","RS-485","64 B per bingkai","1 Hz","[10]"),
 ("F1","Sakelar gangguan (putus ×4, derau, katup macet, putus RS-485)","panel → kedua papan","digital/analog","biner","saat uji","[3] §6"),
 ("F2","Kenop bias + pemilih saluran","panel → AI1–AI4","analog","±10 % rentang (±300 mV)","saat uji","S25"),
]
PINS = [  # (papan, pin, fungsi); Jetson 40-pin header numbers, pinmux confirmed in B400 [ASUMSI]
 ("Jetson","pin 3 / 5 (I2C)","DAC 4 kanal 0x60, ADC 4 kanal 0x48, OLED 0x3C"),
 ("Jetson","pin 8 / 10 (UART)","RS-485 DI / RO"),("Jetson","pin 12","RS-485 DE/RE"),
 ("Jetson","pin 29, 31, 33","tombol menu, pilih, kembali"),
 ("Jetson","pin 35, 37","sakelar derau, sakelar katup macet"),("Jetson","pin 7, 40","pin uji langkah model (TP1), LED status"),
 ("ESP32","GPIO21 / GPIO22 (I2C)","ADC 4 kanal 0x48, DAC 4 kanal 0x60, OLED 0x3C"),
 ("ESP32","GPIO17 / GPIO16 (UART2)","RS-485 DI / RO"),("ESP32","GPIO4","RS-485 DE/RE"),
 ("ESP32","GPIO32, GPIO33, GPIO27","tombol start/stop, mode, konfirmasi"),
 ("ESP32","GPIO25, GPIO26, GPIO13","LED AUTO, MANUAL, BACKUP/FAULT"),
 ("ESP32","GPIO18, GPIO19","pin uji pindai (TP2), pin uji perintah (TP3)"),("ESP32","GPIO35 (masukan saja)","ADC siap (ALERT/RDY)"),
]
POWER = [  # (bagian, tipikal W, maksimum W, sumber)
 ("Jetson Orin Nano Super Dev Kit (papan kilang)",10.0,25.0,"mode 7–25 W [20]; tipikal [ASUMSI], diukur B400"),
 ("ESP32-DevKitC, Wi-Fi mati, 240 MHz",0.3,0.5,"30–68 mA modem-sleep [17] + regulator [ASUMSI]"),
 ("ADC 4 kanal ×2",0.001,0.002,"≤ 300 µA [15]"),
 ("DAC 4 kanal ×2",0.008,0.014,"800–1.400 µA pada 5 V [16]"),
 ("OLED 0,96\" ×2",0.1,0.2,"[ASUMSI]"),
 ("Transceiver RS-485 ×2",0.05,0.2,"[ASUMSI]"),
 ("Penguat sinyal dan panel gangguan",0.05,0.1,"[ASUMSI]"),
 ("LED ×6",0.1,0.2,"6 × 10 mA × 3,3 V [ASUMSI]"),
]
MASS = [("Jetson Orin Nano Super Dev Kit (dengan pendingin)",250),("ESP32-DevKitC",10),("2 PCB rantai sinyal dan panel",80),("Modul ADC, DAC, RS-485, OLED",40),
        ("Sakelar, kenop, tombol, LED, konektor",120),("Kotak 250 × 190 × 80 mm dan pelat depan",500),("Kabel dan dudukan",100)]
BOM = [  # (butir, jml, harga satuan Rp, sumber)
 ("ESP32-DevKitC V4 WROOM-32D (pengendali)",1,0,"milik tim"),
 ("Jetson Orin Nano Super Developer Kit (papan kilang)",1,0,"milik tim"),
 ("Raspberry Pi 3 Model B (alternatif papan kilang)",1,0,"milik tim"),
 ("Adaptor 19 V 45 W bawaan papan kilang",1,0,"milik tim [29]"),
 ("Papan Raspberry Pi kecil (cadangan)",1,0,"milik tim"),
 ("Modul ADC 16 bit 4 kanal (ADS1115)",2,35000,"[ASUMSI]"),
 ("Modul DAC 12 bit 4 kanal (MCP4728)",2,65000,"[ASUMSI]"),
 ("Modul transceiver RS-485 3,3 V",2,15000,"[ASUMSI]"),
 ("OLED 0,96 inci I2C",2,30000,"[ASUMSI]"),
 ("Penguat operasional rail-to-rail, resistor, kapasitor",1,50000,"[ASUMSI]"),
 ("PCB rantai sinyal + panel gangguan, 2 × 100 cm²",2,120000,"Rp1.200/cm² [22]"),
 ("Sakelar, kenop, tombol, LED, konektor berkunci",1,120000,"[ASUMSI]"),
 ("Kotak, pelat depan, dudukan, kabel",1,250000,"[ASUMSI]"),
 ("Adaptor 5 V 2 A untuk pengendali dan kabel USB",1,60000,"[ASUMSI]"),
 ("Kartu microSD 32 GB",1,60000,"[ASUMSI]"),
 ("Penganalisis logika 24 MHz 8 kanal (alat uji)",1,90000,"[24], harga [ASUMSI]"),
 ("ESP32-DevKitC cadangan",1,81500,"Rp81.500 [23]"),
 ("Dana tak terduga",1,100000,"[ASUMSI]"),
]
def rp(x): return "Rp" + f"{x:,.0f}".replace(",", ".")

# ---- Test plan (S4): runs per spec and design element per spec
RUNS = {"S01":10,"S02":10,"S03":8,"S04":1,"S05":1,"S06":1,"S07":1,"S08":1,"S09":"11 titik × 6 saluran","S10":6,"S11":4,"S12":2,"S13":1,
 "S14":1,"S15":"5 loop × 3","S16":"5 loop × 3","S17":"5 loop × 3","S18":"semua uji","S19":10,"S20":1,"S21":"30 tiap arah","S22":"30 tiap jenis",
 "S23":4,"S24":5,"S25":2,"S26":3,"S27":2,"S28":2,"S29":3,"S30":5,"S31":10,"S32":30,"S33":"semua uji","S34":"3 skenario × 3","S35":"semua uji",
 "S42":1,"S36":1,"S37":1,"S38":1,"S39":1,"S40":3,"S41":1}
ELEM = {"A":"M2.1 model dinamik mendekati ideal","B":"M3 siklus 100 ms/1 s, M2 langkah 10 ms","C":"M4 rantai sinyal, M3.1 kalibrasi",
 "D":"M3.2–M3.5","E":"M5 panel gangguan, M2 injeksi","F":"M2 skenario","G":"M2 berkas/halaman ponsel, M3.6 log","H":"M6 daya, kotak"}
ELEM_OVR = {"S22":"M3.1 validasi, M3.5 mode","S21":"M3.3 pelacakan PI, M3.5","S19":"M3.2 aturan daerah, M3.3 selektor",
 "S29":"M3.3 selektor kapasitas, M2 skenario","S35":"M2 hitung kerugian","S32":"M3 OLED dan LED","S40":"kotak, kartu petunjuk"}
B100 = [  # P, O, N, F (B100 rev 2 Tabel 4-5 [1])
 ("P1","O1","N1 Kinerja ekonomi","F1 Penyesuaian operasi"),("P2","O2","N2 Pemenuhan batas proses (gugur)","F2 Pembatasan operasi"),
 ("P3","O3","N3 Perintah tepat waktu (gugur)","F3 Pembaruan perintah"),("P4","O4","N4 Kemudahan penggunaan","F4 Status dan mode"),
 ("P5","O5","N5 Bukti kinerja","F5 Perekaman hasil")]
