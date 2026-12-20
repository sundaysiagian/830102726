"""Spec register and design data of the SOC test bench (B200/B300), draft 24 state (register R2: hardware S01–S36, model S37–S45).
Single source for hardware/spesifikasi.{md,csv}, hardware/*.md and the deck generator context/b200-b300/deck21/gen.py.
Every number: a repo file, a cited source [n] (list in REFS), or [ASUMSI] with a reason in the 'alasan' field.
Draft-8 version of this file: git show cf65a67:hardware/build/data.py (it builds draf-08 with deck18/gen.py)."""

# Kondisi uji umum (berlaku untuk tiap baris kecuali disebut lain): suhu ruang 20–30 °C, catu nominal, warm-up 15 menit,
# tanpa injeksi gangguan sinyal, mode AUTO, gangguan proses di dalam rentang S43–S45.
KONDISI = "suhu ruang 20–30 °C, catu nominal, warm-up 15 menit, tanpa injeksi gangguan sinyal, mode AUTO"

# (id, kelompok, besaran, TA, Ideal, prosedur, alat, lulus, sumber, N B100, alasan)
SPECS = [
 # A. Waktu alat uji dan sistem kendali
 ("S01","A","Waktu hitung model sebagai persen dari Δt (model berjalan real-time 1:1)","≤ 10%","≤ 5%",
  "jalankan 1 jam waktu kilang pada beban penuh (log, Wi-Fi, injeksi aktif); ukur waktu hitung tiap Δt","pin uji + logic analyzer","persentil 99 di bawah batas",
  "keputusan tim 18 Des. [3]; syarat gugur board kilang","N3",
  "Cadangan waktu ≥ 10× agar tenggat Δt = 50 ms tetap terpenuhi saat log dan Wi-Fi aktif. Model tetap berjalan 1:1; hasil mode dipercepat tidak dipakai sebagai bukti S02–S06"),
 ("S02","A","Periode scan nominal loop kendali (lapisan PI)","100 ms","50 ms",
  "ukur selang antar-scan selama 1 jam","pin uji + logic analyzer","rerata dalam ±1% nominal",
  "θ terkecil 0,28 s [9]; Ts/2 = 0,05 s menambah 18% θ [14]","N3",
  "Tambahan tunda Ts/2 tetap kecil dibanding θ terkecil; 100 ms mudah dicapai mikrokontroler kelas prototipe"),
 ("S03","A","Jitter periode scan (persentil 99 |Ts − nominal|)","≤ 10 ms","≤ 1 ms",
  "data S02","logic analyzer 24 MHz [24]","persentil 99 di bawah batas","[ASUMSI]","N3",
  "10% periode: tambahan tunda ≤ 10 ms, jauh di bawah θ terkecil 280 ms"),
 ("S04","A","Periode lapisan setpoint (c = Hy) dan kendali rasio","1 s","1 s",
  "ukur selang pembaruan setpoint selama 1 jam","logic analyzer","rerata dalam ±1%, jitter seperti S03",
  "τc lapisan atas ≥ 10 s, Ts = τc/10 [10]","N1",
  "Lapisan atas 10× lebih lambat dari loop PI; tidak perlu lebih cepat dari 1 s"),
 ("S05","A","Latensi sejak frame ukur valid diterima sampai perintah keluar","≤ 100 ms","≤ 20 ms",
  "selisih timestamp frame ukur terakhir dan perintah pertama, 1 jam","logic analyzer","maksimum di bawah batas","B100 SP3 [1]","N3",
  "Nilai B100. Anggaran desain ≈ 11 ms dari frame valid sampai perintah keluar; tunda jalur ukur total ≈ 0,13 s dihitung terpisah (slide Verifikasi desain)"),
 ("S06","A","Waktu sampai masuk BACKUP, sejak data mulai tidak valid","≤ 300 ms","≤ 250 ms",
  "kabel putus, frame rusak, frame terlambat; 30 kali tiap jenis","logic analyzer","semua di bawah batas","B100 SP5 [1]","N4",
  "Nilai B100. Desain: batas umur frame 200 ms diperiksa tiap 10 ms → ≤ 220 ms"),
 # B. Saluran sinyal
 ("S07","B","Error total saluran ukur analog setelah kalibrasi","≤ 1% rentang","≤ 0,1% rentang",
  "11 titik 0–100% rentang tiap saluran; bandingkan nilai kirim dan nilai baca","multimeter 4½ digit + log","semua titik di bawah batas",
  "Ideal: setingkat akurasi acuan transmitter tekanan industri, 0,04% [25]; TA [ASUMSI]","N2",
  "Anggaran desain ≈ 0,11% (0,16% termasuk ketidakpastian multimeter); TA 1% memberi cadangan ≈ 9× (≈ 6×) untuk prototipe di meja kerja"),
 ("S08","B","Perubahan terkecil yang terbaca (resolusi) saluran ukur analog","≤ 0,05% rentang","≤ 0,002% rentang",
  "naikkan nilai kirim satu kode; catat perubahan terkecil yang terbaca","log kode ADC 10 Hz + skrip","perubahan terbaca ≤ batas",
  "DAC 0,81 mV/kode [16], ADC 0,125 mV/kode [15]","N2",
  "0,05% ≈ 11 bit pada rentang 3,0 V; dibatasi kode DAC, bukan ADC 16 bit"),
 ("S09","B","Jumlah sinyal ukur yang melewati konversi analog fisik","≥ 4","≥ 14",
  "uji tiap saluran dengan prosedur S07","daftar sinyal + log","jumlah yang lulus S07 ≥ batas",
  "Ideal: semua 14 sinyal batas [10]","N2",
  "Empat sinyal dengan kerugian terbesar per 1% error rentang (shadow price × 1% rentang; slide daftar sinyal); sisanya lewat link digital"),
 ("S10","B","Jumlah sinyal perintah yang melewati konversi analog fisik","≥ 2","≥ 16",
  "uji tiap saluran dengan prosedur S13","daftar sinyal + log","jumlah yang lulus S13 ≥ batas","Ideal: semua ≈ 16 setpoint [10]","N3",
  "Satu loop suhu utama dan satu valve rasio sudah cukup menunjukkan efek konversi perintah"),
 ("S11","B","Jumlah sinyal ukur yang sampai ke pengendali (analog + digital)","31","31",
  "periksa isi tiap frame terhadap daftar sinyal","log + skrip","31 dari 31","17 pengukuran SOC + 14 sinyal batas [10]","N1",
  "Jumlah ditetapkan oleh struktur kendali yang diuji, bukan pilihan alat"),
 ("S12","B","Data ukur atau perintah hilang atau rusak tanpa injeksi gangguan","≤ 0,1%","≤ 0,01%",
  "periksa nomor urut dan CRC ≥ 36.000 frame (1 jam, 10 Hz)","log + skrip","di bawah batas","[ASUMSI]","N3",
  "≤ 1 frame per 100 s; BACKUP baru aktif setelah 2 frame berturut-turut hilang (200 ms)"),
 ("S13","B","Error total saluran perintah analog setelah kalibrasi","≤ 1% rentang","≤ 0,1% rentang",
  "11 titik 0–100% tiap saluran perintah","multimeter 4½ digit + log","semua titik di bawah batas","= S07 [ASUMSI]","N3",
  "Rantainya sama dengan S07, arahnya terbalik"),
 # C. Kinerja sistem kendali
 ("S14","C","Overshoot CV pada perubahan setpoint (step) 5% rentang, tiap loop","≤ 15%","≤ 5%",
  "step setpoint 5% rentang pada 5 loop suhu, diulang 3 kali","log CV 10 Hz + skrip","semua loop di bawah batas","Ideal: [3]; TA [ASUMSI]","N2",
  "PI disetel dengan SIMC pada model orde-1 + tunda; overshoot kecil tetapi tidak nol [14]. TA longgar karena error model ±20% (S38)"),
 ("S15","C","Settling time 2% di alat uji, dibanding simulasi acuan dengan PI yang sama","≤ 120%","≤ 105%",
  "step yang sama dengan S14, di alat uji dan di simulasi acuan","log CV + skrip","semua loop di bawah batas","[ASUMSI]","N1",
  "Perangkat keras boleh memperlambat loop paling banyak 20%, setara toleransi S38"),
 ("S16","C","Waktu pindah daerah operasi setelah syaratnya terpenuhi","≤ 3 s","≤ 1 s",
  "skenario yang melintasi batas daerah R1–R2, 10 kali","log mode dan daerah","10 dari 10 di bawah batas","daerah R1/R2 [9]; batas [3]","N2",
  "3 siklus lapisan setpoint (S04)"),
 ("S17","C","Perpindahan daerah yang keliru akibat noise, per jam (diamati ≥ 8 jam)","≤ 1","0",
  "8 jam pada titik dekat batas daerah, noise ukur nominal","log daerah 10 Hz + skrip","di bawah batas","[ASUMSI]","N2",
  "Ada deadband pada aturan daerah; satu kejadian per jam masih mudah dilacak di log"),
 ("S18","C","Lonjakan perintah (bump) saat pindah AUTO ↔ MANUAL","≤ 1% rentang","≤ 0,1% rentang",
  "30 kali pindah mode tiap arah","log perintah 10 Hz + skrip","semua di bawah batas","B100 SP5 [1]; TA [ASUMSI]","N4",
  "PI mengikuti keluaran yang sedang dipakai (tracking); sisanya hanya kuantisasi dan satu siklus scan"),
 # D. Injeksi gangguan sinyal
 ("S19","D","Jenis gangguan sinyal yang dapat disuntikkan saat uji berjalan (bias, noise, kabel putus, valve macet)","≥ 4","≥ 6",
  "suntikkan tiap jenis satu kali dan periksa jejaknya di log","log peristiwa + daftar periksa","semua jenis tercatat",
  "TA: [3]; Ideal + nilai beku dan tunda [ASUMSI]","N2","Empat jenis kesalahan perangkat yang paling sering disebut di B100 Tabel 8 [1]"),
 ("S20","D","Akurasi bias yang disuntikkan","±1% rentang","±0,1% rentang",
  "5 nilai bias; bandingkan nilai yang disetel dengan selisih bacaan","multimeter + log","semua di dalam batas","= S07 [ASUMSI]","N2",
  "Bias diukur di saluran yang sama, jadi ketelitiannya sama dengan S07"),
 ("S21","D","Rentang bias yang dapat disuntikkan","±5% rentang","±10% rentang",
  "setel ke kedua ujung, ukur","multimeter","kedua ujung tercapai tanpa saturasi","TA: Monev ±5% [1]; Ideal [ASUMSI]","N2",
  "±5% = error sensor terbesar di B100 setelah Monev; setara ±150 mV pada 0–3,0 V"),
 # E. Pengoperasian dan rekaman
 ("S22","E","Waktu memuat konfigurasi struktur kendali baru, tanpa memprogram ulang","≤ 5 menit","≤ 1 menit",
  "muat file baru; ukur waktu sampai uji pertama berjalan, 5 kali","stopwatch","5 dari 5 di bawah batas","[3]","N5",
  "Struktur kendali berganti antar-uji; board tidak diprogram ulang"),
 ("S23","E","Waktu nyala sampai siap uji (kedua layar menampilkan INIT selesai), tanpa komputer luar","≤ 120 s","≤ 60 s",
  "nyalakan dari mati, 10 kali","stopwatch","10 dari 10 di bawah batas","[3]; waktu boot board kilang [ASUMSI]","N4",
  "Waktu boot Linux board kilang belum diukur; TA dibuat longgar sampai diukur di PoC"),
 ("S24","E","Waktu pembaruan tampilan status","≤ 1 s","≤ 0,2 s",
  "ubah mode; ukur jeda ke tampilan, 30 kali","logic analyzer","semua di bawah batas","B100 SP4 [1]","N4","Nilai B100"),
 ("S25","E","Isian wajib di rekaman tiap uji (hash konfigurasi, skenario, CV/MV 10 Hz, event, indeks kinerja)","5 dari 5","5 dari 5",
  "audit isi log tiap uji terhadap 5 isian wajib","skrip audit log","5 dari 5 pada semua uji","B100 SP6 [1]","N5","Uji dapat diulang dari rekaman saja"),
 ("S26","E","Keterulangan CV steady state antar 3 percobaan (selisih terbesar terhadap rerata)","≤ 1% rentang","≤ 0,1% rentang",
  "jalankan 3 skenario, masing-masing 3 kali, dengan seed noise tercatat","log + skrip","semua di bawah batas","B100 SP6 [1]; batas [ASUMSI]","N5",
  "= S07: selisih antarpercobaan tidak boleh melebihi error saluran"),
 ("S27","E","Error indeks kinerja di alat uji terhadap hitung ulang dari log","≤ 1%","≤ 0,1%",
  "hitung ulang steady-state error, overshoot, dan J dari log dengan skrip terpisah","log + skrip","semua uji di bawah batas","[ASUMSI]","N5",
  "Hitungan di board memakai float32; 1% cukup untuk membandingkan dua uji"),
 ("S28","E","Waktu pasang dari enclosure tertutup sampai mode AUTO tampil, oleh orang luar tim","≤ 15 menit","≤ 5 menit",
  "3 orang luar tim mengikuti kartu petunjuk","stopwatch","3 dari 3 di bawah batas","[ASUMSI]","N4",
  "Cukup dipasang di awal sesi lab atau sidang"),
 ("S29","E","Operasi kontinu tanpa FAULT, reset, atau kehilangan log","≥ 8 jam","≥ 24 jam",
  "satu sesi tanpa henti dengan skenario berganti-ganti, log suhu board 1 Hz","log + skrip","nol kejadian","[ASUMSI]","N5",
  "Satu hari kerja lab; 8 jam adalah demonstrasi, bukan bukti keandalan statistik"),
 # F. Fisik, daya, dan lingkungan
 ("S30","F","Daya listrik total, dijumlah di semua masukan DC","≤ 30 W","≤ 20 W",
  "ukur V × I tiap masukan DC saat boot, uji penuh, dan Wi-Fi aktif, 1 jam","meter daya DC","maksimum di bawah batas","keputusan tim 18 Des. [3]; board kilang 7–25 W [20]","Batasan",
  "Satu adaptor setara laptop; board kilang mode 25 W ditambah sisi pengendali ≤ 1,3 W"),
 ("S31","F","Ukuran luar (p × l × t)","≤ 350 × 250 × 120 mm","≤ 300 × 200 × 80 mm",
  "ukur enclosure tertutup","jangka sorong","ketiga sisi di bawah batas","[ASUMSI]","Batasan","Muat di meja kerja dan dibawa satu orang"),
 ("S32","F","Massa tanpa adaptor","≤ 2,5 kg","≤ 1,5 kg","timbang","timbangan digital","di bawah batas","[ASUMSI]","Batasan",
  "Portabel: dapat dibawa satu orang ke lab atau ruang sidang"),
 ("S33","F","Jumlah masukan catu DC dari luar enclosure","≤ 2","1","inspeksi + multimeter","inspeksi","jumlah ≤ batas, alat berjalan 1 jam",
  "B100 batasan tegangan rendah [1]","Batasan","Adaptor bersertifikat tetap di luar enclosure"),
 ("S34","F","Tegangan tertinggi di dalam enclosure","≤ 20 V DC","≤ 20 V DC","ukur semua titik di dalam enclosure","multimeter","semua ≤ batas",
  "tegangan ekstra-rendah (ELV ≤ 120 V DC) [27]; B100 tegangan rendah [1]","Batasan","Jauh di bawah batas ELV; adaptor 19 V ±5% = 19,95 V"),
 ("S35","F","Rentang suhu ruang tempat alat tetap memenuhi S01–S34 dan S37–S45 (non-condensing)","20–30 °C","15–35 °C",
  "uji fungsi singkat pada kedua ujung rentang","termometer ruang + log","fungsi lulus pada kedua ujung","[ASUMSI]","N5",
  "Ruang lab ber-AC di Bandung; Ideal untuk ruang tanpa AC"),
 ("S36","F","Kenaikan suhu udara di dalam enclosure pada daya maksimum","≤ 15 K","≤ 10 K",
  "1 jam pada mode daya tertinggi, enclosure tertutup","termokopel + log suhu board","di bawah batas","perhitungan termal [30]; batas [ASUMSI]","N5",
  "Enclosure tertutup rapat diperkirakan +29 K; dengan ventilasi bawah–atas saja ≈ 18 K; ≤ 10 K perlu kipas board kilang ikut membuang udara keluar"),
 # G. Model kilang yang dijalankan alat uji (spesifikasi model, ditempatkan terakhir)
 ("S37","G","Error terbesar nilai steady-state CV dan MV model kilang dibanding v10, pada gangguan yang sama","≤ 5% rentang","≤ 1% rentang",
  "10 titik gangguan valid dari S43–S45; bandingkan nilai steady state model dengan v10","log model 10 Hz + file v10 + skrip","10 dari 10 titik di bawah batas",
  "v10 [9]; batas [ASUMSI]","N1",
  "Efek rantai sinyal diukur sebagai selisih dua uji pada model yang sama, sehingga error model terhadap v10 tidak ikut terhitung dalam selisih itu untuk perubahan kecil (pendekatan linear). TA longgar (5%) sesuai catatan bimbingan 17 Des. [2]"),
 ("S38","G","Selisih konstanta waktu tiap loop di model kilang dibanding model acuannya","±20%","±5%",
  "uji step loop terbuka pada 8 loop; cocokkan ke model orde-1 + tunda","log model + skrip identifikasi","8 dari 8 loop di dalam batas",
  "acuan τ 0,92–133,9 s, θ 0,28–3,97 s [9]; batas [ASUMSI]","N1",
  "±20% adalah akurasi yang lazim untuk identifikasi orde-1 + tunda dari uji step; SIMC tetap stabil pada error model sebesar itu [14]"),
 ("S39","G","Periode hitung model kilang (Δt)","≤ 50 ms","≤ 10 ms",
  "catat timestamp tiap Δt selama 1 jam; konvergensi: ulangi dengan Δt 25 dan 12,5 ms, selisih CV ≤ 0,5% rentang","pin uji + logic analyzer","persentil 99 di bawah batas",
  "turunan dari S02 dan θ terkecil 0,28 s [9]","N3",
  "Δt ≤ separuh periode scan 100 ms (S02) dan ≤ θ terkecil/5 (0,28 s → 56 ms); pengendali tidak merasakan diskretisasi model. Ideal 10 ms: 10 hitungan per siklus scan"),
 # H. Kinerja di model kilang
 ("S40","H","Steady-state error CV (nilai proses di model, bukan hasil baca ADC)","≤ 1% rentang","≤ 0,1% rentang",
  "rerata 60 s setelah steady state, tiap loop","log nilai proses + skrip","semua loop di bawah batas","= S07 [12]","N1",
  "Error ukur langsung menjadi steady-state error; batasnya sama dengan S07"),
 ("S41","H","Sampel nilai proses di model yang melewati batas proses, tanpa injeksi gangguan sinyal","0","0",
  "periksa tiap sampel 10 Hz terhadap batas, 3 skenario × 30 menit","log model + skrip","nol sampel","B100 SP2, syarat gugur [1]","N2",
  "Syarat gugur B100. Saat ada injeksi, pelanggaran batas adalah hasil ukur, bukan kegagalan alat"),
 ("S42","H","Laju gas yang tercapai dibanding kapasitas maksimum model, saat permintaan melebihi kapasitas itu","≥ 95%","≥ 99%",
  "permintaan 110% nominal (uji overload, ditetapkan tim di B100) pada air laut 8–9 °C; 3 kali","log model","laju tercapai ≥ batas dan S41 = 0",
  "kapasitas maksimum ≈ 107,8% pada 9 °C [9 borders.json]; 110% dari B100 A4 [1]","N2",
  "Pengendali menurunkan laju gas sampai semua batas terpenuhi; batas 95% memberi ruang selisih ≤ 5% akibat back-off"),
 # I. Gangguan proses (bukan variabel kendali)
 ("S43","I","Rentang suhu air laut yang dapat dijalankan","6–9 °C","3–9 °C",
  "skenario pada kedua ujung dan tengah rentang","log model 10 Hz + skrip","kinerja kendali terhitung pada semua titik",
  "Hammerfest 3–9 °C [21]; 3 °C tanpa optimum acuan valid di v10 [9]","N1","Rentang yang punya optimum acuan valid di v10"),
 ("S44","I","Rentang laju gas masuk terhadap nominal","100–103%","90–110%",
  "skenario pada kedua ujung rentang","log model 10 Hz + skrip","kinerja kendali terhitung pada semua titik","himpunan D ±3%, −3% tanpa acuan valid [9]; Ideal B100 A4 [1]","N1",
  "Rentang yang punya optimum layak di v10; uji overload 110% ada di S42"),
 ("S45","I","Rentang fraksi nitrogen gas masuk","±0,002","±0,005",
  "skenario pada kedua ujung rentang","log model 10 Hz + skrip","kinerja kendali terhitung","TA: himpunan D [9]; Ideal [ASUMSI]","N1","Rentang himpunan gangguan v10"),
]

GROUPS = {"A":"Waktu alat uji dan sistem kendali", "B":"Saluran sinyal", "C":"Kinerja sistem kendali", "D":"Injeksi gangguan sinyal", "E":"Pengoperasian dan rekaman", "F":"Fisik, daya, dan lingkungan", "G":"Model kilang", "H":"Kinerja di model kilang", "I":"Gangguan proses"}

REFS = [
 "[1] Tim TA TA2627.01.038, Dokumen B100-TA2627.01.038 rev. 2, Prodi Teknik Elektro ITB, 30 Okt. 2026.",
 "[2] Catatan bimbingan 17 Des. 2026, presentasi B200–B300.",
 "[3] Keputusan tim 18 Des. 2026: produk berupa alat uji (context/decisions-2026-12-18-testbench.md).",
 "[4] Tim Tugas Akhir STEI ITB, Pedoman Pelaksanaan Tugas Akhir Capstone Design, Prodi Teknik Elektro ITB, Okt. 2026, subbab 2, 3.3.1, 3.3.4–3.3.6, 4.2, 5.4, 6.1, 7.2.",
 "[5] Tim Pengajar EL4090, PPA01 Introduction, 2026.",
 "[6] Tim Pengajar EL4090, PPA02 Problem Formulation, 2026, slide 24–25.",
 "[7] Tim Pengajar EL4090, PPA05 Engineering Specification and Verification, 2026.",
 "[8] Tim Pengajar EL4090, PPA03a/b Solution Determination dan AHP, 2026.",
 "[9] Tim TA, model kilang v10: model/v10/STATUS.md dan results/*.json (dynamics, borders, soc_robust_design), 16 Des. 2026.",
 "[10] Tim TA, B200-002 dan B300-001, 16 Des. 2026; context/b200-b300/TRACE.md.",
 "[11] J. B. Jensen dan S. Skogestad, Optimal operation of a mixed fluid cascade LNG plant, ESCAPE-16, 2006.",
 "[12] V. Alstad, S. Skogestad, E. S. Hori, Optimal measurement combinations as controlled variables, J. Process Control 19, 2009.",
 "[13] M. G. Jacobsen dan S. Skogestad, Active constraint regions for optimal operation, Ind. Eng. Chem. Res. 50, 2011.",
 "[14] S. Skogestad, Simple analytic rules for model reduction and PID controller tuning, J. Process Control 13, 2003.",
 "[15] Texas Instruments, ADS111x data sheet SBAS444E, Des. 2024 (laju 8–860 SPS; impedansi masukan common-mode 6 MΩ pada ±4,096 V).",
 "[16] Microchip, MCP4725 data sheet DS22039D (gain error ±2% FSR maks., offset 0,75% FSR maks., INL ±14,5 LSB maks., DNL ±0,75 LSB maks., drift gain −3 ppm/°C; referensi = VDD).",
 "[17] Espressif, ESP32 Series Datasheet, subbab 4.9 (Tabel 4-3, 4-4, 4-6) dan Tabel 5-4.",
 "[18] Espressif, ESP32-DevKitC V4 User Guide, docs.espressif.com.",
 "[19] Raspberry Pi Ltd, Raspberry Pi 3 Model B, halaman produk (4 inti 1,2 GHz, 1 GB, catu micro-USB hingga 2,5 A), diakses 18 Des. 2026.",
 "[20] NVIDIA, Jetson Orin Nano Developer Kit User Guide (daya 7–25 W); NVIDIA Technical Blog, \u201cJetson Orin Nano Developer Kit gets a super boost\u201d, Des. 2024.",
 "[21] thinkstep AG, Greenhouse Gas Intensity of Natural Gas, 2017, hlm. 51.",
 "[22] Sirkuitku, layanan cetak PCB FR4 Rp1.200/cm², diakses 29 Okt. 2026.",
 "[23] CNC Store Bandung, ESP32-DevKitC V4 WROOM-32D Rp81.500, diakses 15 Des. 2026.",
 "[24] Eltech Online, USB logic analyzer 24 MHz 8 kanal, diakses 15 Des. 2026.",
 "[25] Emerson, Rosemount 3051 Pressure Transmitter, datasheet 00813-0105-4001 (akurasi acuan 0,04% rentang).",
 "[26] K. J. Åström dan R. M. Murray, Feedback Systems, ed. 2, 2021, Bab 11.",
 "[27] IEC 61140:2016, Protection against electric shock; IEC 60364-4-41 (ELV: ≤ 120 V DC tanpa riak).",
 "[28] A. Verheyleweghen dan J. Jäschke, Self-optimizing control of an LNG liquefaction plant, J. Process Control 74, 2019.",
 "[29] Core Electronics, NVIDIA Jetson Orin Nano Super Developer Kit (catu 19 V 45 W; 100 × 79 × 21 mm; 7–25 W), diakses 18 Des. 2026.",
 "[30] J. Lienig dan H. Bruemmer, Fundamentals of Electronic Systems Design, Springer, 2017, Bab 5 (termal) dan 6 (EMC, grounding).",
 "[31] G. E. Dieter dan L. C. Schmidt, Engineering Design, ed. 4, McGraw-Hill, 2009, Bab 3, 7, 14, 15.",
 "[32] R. M. Ford dan C. S. Coulston, Design for Electrical and Computer Engineers, McGraw-Hill, 2008.",
 "[33] IEC 60529, Degrees of protection provided by enclosures (IP code).",
 "[34] Muhammadiyah, Kalender Hijriah Global Tunggal: 1 Syawal 1448 H = 9 Mar. 2027 (dikutip metrotvnews.com), diakses 18 Des. 2026.",
]

# ---- Needs (B100 rev 2) with AHP weights of the B100 criteria (Tabel A6, CR ≈ 0,002) [1]
NEEDS = [  # (N, name, Kano B100, B100 criterion, weight)
 ("N1","Kinerja ekonomi","kinerja","C1 Kerugian ekonomi",0.394),
 ("N2","Pemenuhan batas proses","wajib (syarat gugur)","C4 Penanganan batas operasi",0.124),
 ("N3","Perintah tepat waktu","wajib (syarat gugur)","C2 Data dan perhitungan",0.234),
 ("N4","Kemudahan penggunaan","wajib","C3 Implementasi dan penggunaan",0.124),
 ("N5","Bukti kinerja","kinerja","C5 Kemudahan pembuktian",0.124),
]
NW = {n[0]: n[4] for n in NEEDS}
# Rows traced to a B100 constraint ("Batasan") get the mean need weight: they are limits every concept must respect.
NW["Batasan"] = sum(n[4] for n in NEEDS) / len(NEEDS)
B100_AHP = [[1,2,3,3,3],[1/2,1,2,2,2],[1/3,1/2,1,1,1],[1/3,1/2,1,1,1],[1/3,1/2,1,1,1]]

# ---- Architecture selection. Criteria and the spec rows each one covers.
CRIT = [  # (code, name, spec ids)
 ("K1","Efek sinyal fisik dapat diukur",["S07","S08","S09","S10","S11","S12","S13","S19","S20","S21"]),
 ("K2","Ketepatan waktu",["S02","S03","S04","S05","S06","S16","S24"]),
 ("K3","Akurasi model dan skenario",["S37","S38","S39","S01","S42","S43","S44","S45"]),
 ("K4","Pengoperasian mandiri dan rekaman",["S22","S23","S25","S26","S27","S28","S29"]),
 ("K5","Fisik, daya, keselamatan",["S30","S31","S32","S33","S34","S35","S36"]),
 ("K6","Kinerja kendali di perangkat keras",["S14","S15","S40","S41","S17","S18"]),
]
GATES = [("G1","Bukan perangkat lunak murni di PC (Pedoman 2, 3.3.1 [4])"),
         ("G2","Anggaran tunai ≤ Rp1,5 juta (B100 [1])"),
         ("G3","Tanpa laptop saat beroperasi (keputusan 18 Des. [3])")]
RUBRIC = "5 = memenuhi kolom Ideal; 4 = memenuhi TA dengan cadangan; 3 = memenuhi TA; 2 = hampir memenuhi TA; 1 = tidak memenuhi"
ARCH = [  # (code, name, gates pass?, scores K1..K6, strength, weakness, SCAMPER origin)
 ("A1","Simulasi di satu komputer (software-in-the-loop)",[False,True,False],[1,3,5,5,3,3],
  "murah, cepat diubah","tanpa perangkat keras: efek ADC, kabel, dan jitter tidak ada","Eliminate: perangkat keras dihapus"),
 ("A2","Satu board menjalankan kilang dan pengendali",[True,True,True],[1,3,4,4,5,3],
  "paling ringkas dan hemat daya","tanpa rantai sinyal; kilang dan pengendali berebut prosesor","Combine: kilang dan pengendali digabung"),
 ("A3","Dua board, link analog fisik + digital",[True,True,True],[5,4,4,4,4,4],
  "error konversi analog fisik dapat diukur dan diganggu","kabel dan kalibrasi lebih banyak","acuan"),
 ("A4","PLC industri sebagai pengendali + board kilang",[True,False,True],[5,5,4,3,3,3],
  "realisme industri, I/O analog bersertifikat","gagal G2 (anggaran); c = Hy dan logika daerah lebih sulit di PLC","Substitute: pengendali diganti PLC"),
 ("A5","Dua board, link digital saja",[True,True,True],[2,4,4,4,4,4],
  "sederhana, tanpa kalibrasi analog","tanpa error konversi analog, hanya gangguan tingkat frame","Eliminate: link analog dihapus"),
]
DISCARDED = [  # ideas recorded and why they were dropped
 ("FPGA sebagai board kilang","menulis model di HDL > 32 minggu; tim tidak punya board FPGA"),
 ("PC + kartu DAQ","gagal G1 dan G3; harga kartu DAQ melebihi anggaran tunai"),
 ("MATLAB/Simulink Real-Time + PC target","gagal G1, G3; lisensi"),
 ("Model di cloud server","bergantung jaringan; latensi tidak terjamin (S05)"),
 ("Sinyal 4–20 mA","transmitter dan receiver arus menambah biaya dan kalibrasi; disimpan untuk versi Ideal"),
]
MORPH = [  # function: options (chosen marked *)
 ("Tempat model kilang", ["PC", "embedded board Linux*", "mikrokontroler", "FPGA"]),
 ("Tempat pengendali", ["sama dengan model", "mikrokontroler terpisah*", "PLC", "PC"]),
 ("Link ukur dan perintah", ["perangkat lunak", "digital saja", "analog + digital*", "4–20 mA"]),
 ("Injeksi gangguan", ["perangkat lunak", "panel fisik + perangkat lunak*", "generator sinyal luar"]),
 ("Antarmuka pengguna", ["laptop", "layar + tombol di enclosure*", "dashboard web di ponsel*"]),
 ("Catu daya", ["satu adaptor + regulator", "dua adaptor bersertifikat*", "baterai", "catu lab"]),
]

# ---- Board selection. Criteria map to spec rows, weights from the same need weights.
BCRIT = [("B1","Periode Δt/scan",["S39","S02","S03","S05"]),("B2","Daya",["S30"]),("B3","Waktu nyala",["S23"]),
         ("B4","File konfigurasi, rekaman, ponsel",["S22","S25"]),("B5","I/O: I2C, UART, GPIO",["S09","S10","S11"]),("B6","Ukuran",["S31"])]
PCRIT = [("B0","Akurasi model dinamik penuh",["S37","S38"])] + BCRIT
BRUBRIC = {"B2":"daya maks.: 5 ≤ 1 W, 4 ≤ 5 W, 3 ≤ 15 W, 2 ≤ 25 W, 1 > 25 W",
           "B3":"nyala: 5 ≤ 5 s, 4 ≤ 30 s, 3 ≤ 60 s, 2 ≤ 120 s, 1 > 120 s",
           "B6":"luas board: 5 ≤ 20 cm², 4 ≤ 50 cm², 3 ≤ 80 cm², 2 ≤ 120 cm², 1 > 120 cm²"}
PLANT = [  # (name, gate S01, scores B0..B6, basis)
 ("Jetson Orin Nano Super Dev Kit (milik tim)","bersyarat: diukur di PoC",[5,5,2,3,5,4,3],"6 inti 1,7 GHz, 7–25 W [20]; 100 × 79 mm [29]; nyala ≤ 60 s [ASUMSI]"),
 ("Raspberry Pi 3 Model B (milik tim)","belum diukur",[2,3,3,4,5,4,4],"4 inti 1,2 GHz, 1 GB; catu ≤ 2,5 A × 5 V = 12,5 W [19]"),
 ("ESP32 kedua","gugur: memori tidak cukup",None,"tanpa file system; 520 kB SRAM [17]"),
]
CTRL = [  # (name, scores B1..B6, basis)
 ("ESP32-DevKitC V4 WROOM-32D (milik tim)",[5,5,5,3,4,5],"2 inti hingga 240 MHz, FreeRTOS, scan deterministik; 0,3–0,5 W [17]"),
 ("Raspberry Pi 3 Model B",[2,3,4,5,4,4],"Linux tanpa patch real-time: jitter tidak terjamin [ASUMSI]"),
 ("Jetson Orin Nano",[2,2,3,5,4,3],"daya 7–25 W [20], Linux"),
]
CONV = [  # converter options against S07/S08 (TA)
 ("ADC internal ESP32, 12 bit","±60 mV pada 150–2.450 mV setelah kalibrasi (≈ 2,6%) [17]","gagal S07"),
 ("ADC luar 12 bit (ADS1015)","resolusi 2 mV pada ±4,096 V = 0,067% rentang","gagal S08"),
 ("ADC luar 16 bit, 4 masukan (ADS1115)","gain error 0,15% maks., INL 1 LSB, 0,125 mV/kode [15]","lulus (hitungan)"),
 ("DAC internal ESP32, 8 bit","resolusi 13 mV = 0,43% rentang [17]","gagal S08"),
 ("DAC PWM + filter RC","ripple kecil berarti tunda filter besar; perlu filter orde 2","hampir"),
 ("DAC luar 12 bit, 4 keluaran (MCP4728)","tidak dijual di toko Indonesia; harus impor","gugur (harus impor)"),
 ("DAC luar 12 bit, 1 keluaran per modul (MCP4725)","±2% maks. sebelum kalibrasi 11 titik; 0,81 mV/kode; referensi = VDD 3,3 V [16]","lulus (hitungan)"),
]

def wsum(w, s): return sum(a*b for a,b in zip(w,s))
def row_weight(sid):
    n = next(s[9] for s in SPECS if s[0] == sid); return NW[n]
def hoq_weights(crit):
    raw = [sum(row_weight(x) for x in c[2]) for c in crit]; t = sum(raw); return [r/t for r in raw]
def count_weights(crit):
    n = sum(len(c[2]) for c in crit); return [len(c[2])/n for c in crit]
def crit_weights(): return hoq_weights(CRIT)
PW = None; BW = None
def _init():
    global PW, BW
    PW = hoq_weights(PCRIT); BW = hoq_weights(BCRIT)
_init()

# ---- Design data (B300)
SIGNALS = [  # (kode, sinyal, arah, jenis, rentang besaran -> listrik, laju, sumber besaran)
 ("AI1","Suhu LNG keluar penukar subcooling, T_LNG","kilang → pengendali","analog","−165 … −145 °C → 0–3,0 V","10 Hz","batas −155 °C [9]; harga 242,1 USD/jam per K [9]"),
 ("AI2","Superheat suction SR","kilang → pengendali","analog","0 … 30 K → 0–3,0 V","10 Hz","batas ≥ 10 K; 27,9 USD/jam per K [9]"),
 ("AI3","Tekanan discharge PR","kilang → pengendali","analog","15 … 30 bar → 0–3,0 V","10 Hz","nominal 23,98 bar; 218,3 USD/jam per bar [9]"),
 ("AI4","Daya motor LR","kilang → pengendali","analog","0 … 40 MW → 0–3,0 V","10 Hz","32,99 MWe, rating 32 [9]"),
 ("AO1","Perintah daya kompresor SR (MV loop T_LNG)","pengendali → kilang","analog","0 … 100% → 0–3,0 V","10 Hz","pasangan T_LNG ← W_SR1 [10]"),
 ("AO2","Perintah bukaan valve rasio FF-1","pengendali → kilang","analog","0 … 100% → 0–3,0 V","1 Hz","FF-1 [9 ratios.json]"),
 ("D1","27 pengukuran lain (SOC dan batas)","kilang → pengendali","UART 3,3 V, 460,8 kbaud","float32, ≤ 120 B per frame","10 Hz","17 + 14 = 31 sinyal [10]"),
 ("D2","14 perintah lain (setpoint, FF-2, FF-3)","pengendali → kilang","UART","float32, ≤ 68 B per frame","10 Hz","≈ 16 setpoint [10]"),
 ("D3","Konfigurasi (H, c_s, daerah, batas, PI, rasio, hash)","kilang → pengendali","UART","≤ 4 kB, sekali muat","sesuai perlu","[3]"),
 ("D4","Log pengendali (mode, daerah, peristiwa)","pengendali → kilang","UART","64 B per frame","1 Hz","[10]"),
 ("F1","Sakelar gangguan (kabel putus ×4, noise, valve macet, UART putus)","panel → kedua board","digital","biner 3,3 V","saat uji","[3]"),
 ("F2","Sakelar putar bias 5 posisi + pemilih saluran","panel → AI1–AI4","analog","−5, −2,5, 0, +2,5, +5% rentang (±150 mV)","saat uji","S21"),
]
FRAME = ["0xAA 0x55 | nomor urut (1 B) | jenis (1 B) | panjang (1 B) | data float32 little-endian | CRC-16/CCITT (2 B)",
         "8N1, 460,8 kbaud; D1 120 B = 2,6 ms, D2 68 B = 1,5 ms; beban tiap arah ≈ 3% [hitung]",
         "batas umur frame 200 ms; nomor urut berulang atau melompat = tidak valid; kabel twisted pair 1 m, TX/RX masing-masing berpasangan dengan GND; full duplex, tanpa transceiver"]
PINS = [  # (papan, pin, fungsi); Jetson 40-pin header numbers, pinmux confirmed in B400 [ASUMSI]
 ("Jetson","pin 3 / 5 (I2C bus 1)","DAC AI1 0x60, DAC AI2 0x61, ADC 4 kanal 0x48, OLED 0x3C"),
 ("Jetson","pin 27 / 28 (I2C bus 0)","DAC AI3 0x60, DAC AI4 0x61"),
 ("Jetson","pin 8 / 10 (UART1)","UART TX / RX ke ESP32"),
 ("Jetson","pin 29, 31, 33","tombol menu, pilih, kembali"),
 ("Jetson","pin 35, 37","sakelar noise, sakelar valve macet"),("Jetson","pin 7, 40","pin uji siklus model (TP1), LED status"),
 ("ESP32","GPIO21 / GPIO22 (I2C)","ADC 4 kanal 0x48, DAC AO1 0x60, DAC AO2 0x61, OLED 0x3C"),
 ("ESP32","GPIO17 / GPIO16 (UART2)","UART TX / RX ke Jetson"),
 ("ESP32","GPIO32, GPIO33, GPIO27","tombol mulai/berhenti, mode, konfirmasi"),
 ("ESP32","GPIO25, GPIO26, GPIO13","LED AUTO, MANUAL, BACKUP/FAULT"),
 ("ESP32","GPIO18, GPIO19","pin uji scan (TP2), pin uji perintah (TP3)"),("ESP32","GPIO35 (masukan saja)","ADC siap (ALERT/RDY)"),
]
POWER = [  # (bagian, tipikal W, maksimum W, rel, sumber)
 ("Jetson Orin Nano Super Dev Kit (board kilang)",10.0,25.0,"19 V","mode 7–25 W [20]; tipikal [ASUMSI], diukur di PoC"),
 ("ESP32-DevKitC, Wi-Fi mati, 240 MHz",0.3,0.5,"5 V","30–68 mA [17] + regulator [ASUMSI]"),
 ("ADC 4 kanal ×2",0.001,0.002,"3,3 V","≤ 300 µA [15]"),
 ("DAC MCP4725 ×6",0.004,0.008,"3,3 V","6 × 210–400 µA [16]"),
 ("OLED 0,96\" ×2",0.1,0.2,"3,3 V","[ASUMSI]"),
 ("Buffer op-amp dan panel gangguan",0.05,0.1,"3,3 V","[ASUMSI]"),
 ("LED ×7 (termasuk LED daya)",0.12,0.23,"3,3 V","7 × 10 mA × 3,3 V [ASUMSI]"),
]
MASS = [("Jetson Orin Nano Super Dev Kit (dengan pendingin)",250),("ESP32-DevKitC",10),("2 PCB rantai sinyal dan panel",80),("Modul ADC, DAC, OLED",40),
        ("Sakelar, tombol, LED, konektor",130),("Enclosure ABS 250 × 190 × 80 mm dan panel depan",500),("Kabel dan dudukan",100)]
# Error budget of one analog measurement channel (S07), 0–3,0 V span, after 11-point calibration. mV, worst case.
ERRB = [
 ("Sisa INL/DNL DAC setelah kalibrasi 11 titik","DNL ±0,75 LSB × 0,81 mV [16]",0.60),
 ("Kuantisasi DAC","±0,5 LSB × 0,81 mV [16]",0.40),
 ("Drift gain DAC, ±10 K","3 ppm/K × 10 K × 3 V [16]",0.09),
 ("Drift VDD 3,3 V sebagai referensi DAC, ±10 K, setelah kalibrasi","50 ppm/K × 10 K × 3 V [ASUMSI regulator]",1.50),
 ("Offset dan drift buffer op-amp setelah kalibrasi","[ASUMSI]",0.10),
 ("Pembebanan filter RC oleh ADC (1 kΩ / 6 MΩ), sisa setelah kalibrasi","0,017% sebelum kalibrasi [15]",0.05),
 ("Drop tegangan ground (star ground, ≤ 3 mA × 84 mΩ)","[30] Bab 6",0.25),
 ("INL dan noise ADC (rerata 6 sampel)","1 LSB + 1 LSB × 0,125 mV [15] [ASUMSI noise]",0.25),
 ("Ketidakpastian multimeter 4½ digit pada 3 V","±(0,05% + 2 digit) [ASUMSI]",1.70),
]
# Latency budget S05 (ms) and BACKUP timing S06
LATB = [("Frame D1 di kabel (120 B, 460,8 kbaud)",2.6),("Periksa CRC, nomor urut, umur",0.5),("c = Hy, PI, pembatas (5 loop)",5.0),
        ("Frame D2 di kabel (68 B)",1.5),("Tulis DAC lewat I2C 400 kHz",0.5),("Cadangan jitter task",1.0)]
BOM = [  # (butir, kategori, jml, harga satuan Rp, sumber, waktu tunggu, unit?)
 ("ESP32-DevKitC V4 WROOM-32D (pengendali)","Elektronik",1,0,"milik tim; nilai ganti Rp81.500 [23]","ada","unit"),
 ("Jetson Orin Nano Super Developer Kit (board kilang)","Elektronik",1,0,"milik tim; harga peluncuran US$249 [20]","ada","unit"),
 ("Adaptor 19 V 45 W bawaan board kilang","Daya",1,0,"milik tim [29]","ada","unit"),
 ("Modul ADC 16 bit 4 kanal ADS1115","Elektronik",2,25000,"Tokopedia [T4]","2–3 hari","unit"),
 ("Modul DAC 12 bit MCP4725 (4 kilang, 2 pengendali)","Elektronik",6,21000,"Tokopedia [T2]","2–3 hari","unit"),
 ("OLED 0,96 inci I2C (SSD1306)","Elektronik",2,35000,"Tokopedia [T5]","2–3 hari","unit"),
 ("Op-amp MCP6002/LMV358 (bukan LM358), R 1 kΩ, C 10 µF","Elektronik",1,50000,"Jaya Plaza [ASUMSI]","1 hari","unit"),
 ("PCB rantai sinyal + panel gangguan, 2 × 100 cm²","Elektronik",2,120000,"Rp1.200/cm² [22]","2 minggu","unit"),
 ("Sakelar, sakelar putar bias, tombol, LED","Mekanik",1,120000,"Tokopedia [T10]; Jaya Plaza [ASUMSI]","2–3 hari","unit"),
 ("Sakelar daya, LED daya, polyfuse 5 V","Daya",1,25000,"Jaya Plaza [ASUMSI]","2–3 hari","unit"),
 ("Konektor berkunci beda jenis (19 V, 5 V, analog, UART), kabel twisted pair","Mekanik",1,55000,"Tokopedia [T6] [T7]","2–3 hari","unit"),
 ("Enclosure ABS ±250 × 190 × 80 mm, panel depan, dudukan","Mekanik",1,250000,"Jaya Plaza [ASUMSI]","1 minggu","unit"),
 ("Adaptor 5 V 2 A untuk pengendali dan kabel USB","Daya",1,60000,"Tokopedia [T11] [ASUMSI]","2–3 hari","unit"),
 ("Kartu microSD 32 GB","Elektronik",1,88000,"Tokopedia [T8]","2–3 hari","unit"),
 ("Logic analyzer 24 MHz 8 kanal (pinjam lab)","Alat uji",1,0,"pinjam lab [24]; Tokopedia [T9]","ada","alat"),
 ("ESP32-DevKitC cadangan (dibeli bila board rusak)","Cadangan",1,0,"Tokopedia Rp115.000 [T1]","1 hari","cadangan"),
]
CONTINGENCY = 0.10  # dana tak terduga, fraksi dari subtotal [ASUMSI]
CASH_CAP = 1500000
BOMLINKS = [  # (kode, butir, toko, link) checked 19 Des. 2026; "Jaya Plaza" = pasar elektronik Bandung, cek langsung
 ("T1","ESP32-DevKitC V4 (cadangan)","CNC Store Bandung","https://www.tokopedia.com/cncstorebandung/esp32-esp-32-devkitc-v4-wroom-32d-wifi-bluetooth-plus-kabel-micro-usb"),
 ("T2","DAC MCP4725 12 bit","Akhishop Electronics","https://www.tokopedia.com/akhishop/mcp4725-i2c-dac-breakout-module"),
 ("T4","ADC ADS1115 16 bit","Jogjarobotika","https://www.tokopedia.com/jogjarobotika/ads1115-module-i2c-16-bit-adc-4-channel-adc-analog-to-digital-module-1730825830861145181"),
 ("T5","OLED 0,96 inci SSD1306","Beetrona","https://www.tokopedia.com/beetrona/module-display-oled-128x64-lcd-12c-0-96-inch-arduino-putih"),
 ("T6","Konektor GX16","DW-Store Online","https://www.tokopedia.com/dw-store/socket-jack-plug-konektor-aviation-cb-gx16-gx-16-2p-3p-4p-5p-6p-7p-8p-male-2p"),
 ("T7","Soket DC barrel panel 5,5 × 2,1","ichibot","https://www.tokopedia.com/ichibot/socket-power-dc-dengan-baut-untuk-box-dc-022-dc-5-5-x-2-1mm"),
 ("T8","microSD 32 GB","Jayjayshop","https://www.tokopedia.com/jay-jays/sandisk-ultra-microsdhc-xc-card-uhs-i-class-10-a1-120mb-s-sdsqua4-32gb"),
 ("T9","Logic analyzer 24 MHz 8 kanal","Akhishop Electronics","https://www.tokopedia.com/akhishop/usb-logic-analyze-24m-8ch"),
 ("T10","Sakelar toggle","arduino-robot","https://www.tokopedia.com/arduino-robot/saklar-toggle-rocker-on-off-lampu-dot-led-12v"),
 ("T11","Adaptor 5 V 2 A","kedaicomp","https://www.tokopedia.com/kedaicomp/adaptor-5v-2a-adapter-power-supply-5-volt-2amper-adaptor-dc-5v-2a"),
 ("–","Op-amp MCP6002/LMV358, sakelar putar, tombol, LED, polyfuse, standoff M3, enclosure ABS","Jaya Plaza","Jaya Plaza"),
 ("–","PCB dua lapis","JLCPCB (dikirim ke Indonesia)","https://jlcpcb.com"),
]
def rp(x): return "Rp" + f"{x:,.0f}".replace(",", ".")
def bom_totals():
    sub = sum(q * p for _, _, q, p, _, _, _ in BOM); cont = round(sub * CONTINGENCY / 500) * 500
    unit = sum(q * p for _, _, q, p, _, _, u in BOM if u == "unit")
    return sub, cont, sub + cont, unit

# ---- Work breakdown (EL4091 W1 = 18 Jan. 2027 [ASUMSI]; weeks before W1 are the semester break, W-4 = 21 Des. 2026)
# (id, name, PJ, duration weeks, predecessors, output, people)
WBS = [
 ("1","Dokumen dan validasi",None,None,None,None,None),
 ("1.1","Dokumen B200/B300 ditandatangani","B+Y",1,[],"B200/B300 bertanda tangan",2),
 ("1.2","Validasi masalah dengan pengguna","B",3,[],"jawaban pengguna tercatat",1),
 ("2","Proof of Concept (PoC)",None,None,None,None,None),
 ("2.1","Model kilang di board kilang, ukur S01","Y",3,["1.1"],"waktu hitung per Δt terukur",1),
 ("2.2","Rantai sinyal 1 kanal di board uji, ukur S07","B",2,["1.1"],"error 11 titik terukur",1),
 ("2.3","Link UART, frame D1, ukur S12 dan S05","B",1,["2.2"],"log 1 jam; demo 1 loop tertutup",1),
 ("3","Prototipe (B400)",None,None,None,None,None),
 ("3.1","Desain skema dan PCB M4/M5","B",2,["2.2"],"file Gerber",1),
 ("3.2","Pesan dan kirim PCB","B",2,["3.1"],"PCB diterima",1),
 ("3.3","Pengadaan modul BOM","Y",1,["1.1"],"modul diterima",1),
 ("3.4.1","Perangkat lunak M3: validasi, kalibrasi, c = Hy, PI","B",3,["1.1"],"demo loop PI dengan stub",1),
 ("3.4.2","Perangkat lunak M3: mode, BACKUP, rasio, log","B",2,["3.4.1"],"demo AUTO/BACKUP",1),
 ("3.5","Perangkat lunak board kilang M2 (I/O, file, ponsel)","Y",4,["2.1"],"demo skenario",1),
 ("3.6","Enclosure, panel depan, ventilasi","Y",2,["3.3"],"enclosure siap",1),
 ("3.7","Rakit PCB dan uji unit M4/M5","B",1,["3.2","3.3"],"uji unit lulus",1),
 ("3.8","Integrasi dan kalibrasi","B+Y",1,["2.3","3.4.2","3.5","3.6","3.7"],"T-S07 awal lulus",2),
 ("3.9","Dokumen B400 dan Monev B400 (W7)","B+Y",1,["3.8"],"B400",2),
 ("4","Verifikasi dan validasi (B500)",None,None,None,None,None),
 ("4.1.1","Uji verifikasi A, B, G (waktu, saluran sinyal, model)","B+Y",2,["3.9"],"laporan T-S01…T-S13, T-S37…T-S39",2),
 ("4.1.2","Uji verifikasi C–F, H, I (kendali, injeksi, operasi, fisik, kinerja di model, skenario)","B+Y",2,["4.1.1"],"laporan T-S14…T-S36, T-S40…T-S45",2),
 ("4.2","Uji ketahanan 8 jam","Y",1,["4.1.2"],"log 8 jam",1),
 ("4.3","Validasi prototipe dengan pengguna","B",1,["4.1.2"],"umpan balik pengguna",1),
 ("4.4","Dokumen B500 dan Monev B500 (W14)","B+Y",1,["4.2","4.3"],"B500",2),
 ("5","Penutup",None,None,None,None,None),
 ("5.1","Makalah, poster, video, slide EE Days","B+Y",1,["4.4"],"bahan EE Days",2),
 ("5.2","Revisi dan tanda tangan B-series (W16)","B+Y",1,["5.1"],"B-series final",2),
]
WBS_START = -3   # week index: -3 = 21 Des. 2026 ... 0 = 11 Jan. 2027 (libur semester, label L1–L4); 1 = W1 = 18 Jan. 2027 [ASUMSI]
def wlabel(i): return f"L{i+4}" if i <= 0 else f"W{i}"
HOLIDAYS = [(-3, "Natal"), (-2, "Tahun Baru"), (8, "Idulfitri ≈ 9 Mar. [34]")]
DEADLINES = {"3.9": 8, "4.4": 15, "5.2": 17}   # end index (exclusive): Monev B400 W7, Monev B500 W14, B-series ditandatangani W16 (Pedoman 7.2 [4])
def cpm():
    """Forward/backward pass on WBS leaves in weeks. The Idulfitri week (W8) adds one week to a task that spans it.
    Late finish is bounded by the successors and by the Pedoman deadlines, so float is slack against those deadlines."""
    T = {w[0]: w for w in WBS if w[3] is not None}
    es, ef = {}, {}
    def fwd(i):
        if i in ef: return ef[i]
        s = max([fwd(p) for p in T[i][4]] or [WBS_START])
        e = s + T[i][3]
        if s <= 8 < e: e += 1
        es[i], ef[i] = s, e; return e
    for i in T: fwd(i)
    succ = {i: [j for j in T if i in T[j][4]] for i in T}
    ls, lf = {}, {}
    def back(i):
        if i in ls: return ls[i]
        f = min([back(j) for j in succ[i]] + [DEADLINES.get(i, 17)])
        lf[i] = f; ls[i] = f - (ef[i] - es[i]); return ls[i]
    for i in T: back(i)
    return {i: (es[i], ef[i], ls[i], lf[i], ls[i] - es[i]) for i in T}
RISKS = [  # (risiko, P 1-5, I 1-5, pemicu, mitigasi, PJ)
 ("Board kilang tidak memenuhi S01",3,5,"waktu hitung > 10% Δt di PoC (Jan. 2027)","profiling dan reduksi model; Δt 100 ms (= periode scan) bila S39 diubah; Pi 3B bila lulus","Y"),
 ("PCB terlambat",3,4,"belum diterima 2 minggu setelah pesan","pesan di W3; rantai sinyal sementara di PCB lubang (perfboard)","B"),
 ("Error DAC melebihi anggaran",2,3,"T-S07 awal > 0,5% setelah kalibrasi","kalibrasi 11 titik; DAC cadangan; turunkan rentang","B"),
 ("Panas di dalam enclosure",2,4,"kenaikan > 15 K atau board kilang throttling","ventilasi bawah–atas; mode 15 W; kipas 5 V","Y"),
 ("Pengguna belum menjawab validasi",3,3,"tidak ada jawaban sebelum W1","pembimbing akademik sebagai pengguna pengganti; catat apa adanya","B"),
 ("Model dinamik dari v10 belum stabil atau terlambat",4,5,"pada akhir L3, waktu hitung model belum bisa diukur","model diuji dulu di laptop; Δt 100 ms diputuskan hari itu juga; lingkup model dikurangi","Y"),
 ("I/O I2C di board kilang menghabiskan anggaran S01",3,4,"waktu baca ADS1115 + tulis DAC > 2,5 ms per Δt (separuh anggaran S01)","I/O di thread terpisah; baca ADS1115 mode continuous; DAC dibagi ke 2 bus I2C","Y"),
 ("Harga modul naik",2,2,"anggaran tunai > Rp1,5 juta saat pesan","op-amp, sakelar, dan konektor dibeli di Jaya Plaza; ESP32 cadangan tetap tidak dibeli","Y"),
]
DFMEA = [  # (modul, mode gagal, efek, S, O, D, kendali/aksi) illustrative ratings [ASUMSI]
 ("M2","hitungan model melewati tenggat","kerugian dan respons salah","8","4","3","pin uji TP1, log tenggat, S01"),
 ("M4","drift error DAC/ADC","CV salah, steady-state error","7","4","5","kalibrasi tiap sesi, control chart offset"),
 ("M4","AI putus tetapi bacaan masih di dalam rentang","pengendali memakai nilai salah","8","3","6","resistor pull-up 100 kΩ ke 3,3 V: kabel putus terbaca ≈ 3,3 V, di atas rentang 0–3,0 V; uji kabel putus"),
 ("M3","frame rusak atau diulang","perintah dari data lama","7","3","3","CRC, nomor urut, batas umur 200 ms"),
 ("M3","konfigurasi salah atau usang","struktur salah diuji","7","3","3","hash di layar; AUTO ditolak bila hash beda"),
 ("M6","19 V masuk ke rail 5 V","board pengendali rusak","9","2","3","konektor beda jenis, polyfuse, cek kontinuitas"),
 ("M2","kartu memori penuh atau rusak","log hilang","6","3","4","cek ruang saat nyala; S29"),
 ("M5","sakelar gangguan tertinggal aktif","hasil uji tanpa injeksi tercemar","5","4","4","status sakelar di layar dan log"),
]
# ---- Traceability: B100 P, O, N, F
B100 = [
 ("P1","O1","N1 Kinerja ekonomi","F1 Penyesuaian operasi"),("P2","O2","N2 Pemenuhan batas proses (gugur)","F2 Pembatasan operasi"),
 ("P3","O3","N3 Perintah tepat waktu (gugur)","F3 Pembaruan perintah"),("P4","O4","N4 Kemudahan penggunaan","F4 Status dan mode"),
 ("P5","O5","N5 Bukti kinerja","F5 Perekaman hasil")]
ELEM = {"A":"M3 siklus 100 ms/1 s; M2 Δt 50 ms","B":"M4 rantai sinyal; M3.1 kalibrasi","C":"M3.2–M3.5","D":"M5 panel gangguan; M2.4 injeksi",
 "E":"M2.5 file dan ponsel; M3.6 log","F":"M6 daya; M1 enclosure","G":"M2.1 model dinamik","H":"M3.2–M3.5; M2.1 model dinamik","I":"M2.3 skenario"}
ELEM_OVR = {"S01":"M2.1 model dinamik; M2 Δt 50 ms","S06":"M3.1 validasi, M3.5 mode","S18":"M3.3 tracking PI, M3.5","S16":"M3.2 aturan daerah, M3.3 selektor",
 "S42":"M3.3 selektor kapasitas, M2.3 skenario","S27":"M2.6 indeks kinerja","S24":"M3 layar dan LED","S28":"M1 enclosure, kartu petunjuk"}
RUNS = {"S37":10,"S38":8,"S39":1,"S01":1,"S02":1,"S03":1,"S04":1,"S05":1,"S06":"30 tiap jenis","S07":"11 titik × 4 saluran","S08":4,"S09":4,
 "S10":2,"S11":1,"S12":"≥ 36.000 frame","S13":"11 titik × 2 saluran","S14":"5 loop × 3","S15":"5 loop × 3","S40":"5 loop × 3","S41":"3 skenario × 30 menit",
 "S16":10,"S17":"8 jam","S18":"30 tiap arah","S42":3,"S19":4,"S20":5,"S21":2,"S43":3,"S44":2,"S45":2,"S22":5,"S23":10,"S24":30,"S25":"semua uji",
 "S26":"3 skenario × 3","S27":"semua uji","S28":3,"S29":1,"S30":1,"S31":1,"S32":1,"S33":1,"S34":1,"S35":2,"S36":1}

# ---- Must-pass specifications (wajib lulus): 19 of 45. The rest are performance specs, tested by priority.
MUST_GROUPS = [
 ("Syarat gugur B100 (Kano N2, N3)", "Bila salah satu spesifikasi berikut gagal, perintah kendali tidak tepat waktu atau batas proses dilanggar.",
  ["S01","S02","S05","S39","S41"]),
 ("Keabsahan hasil uji", "Kelompok ini menentukan apakah angka yang dikeluarkan alat dapat dipercaya, yaitu sinyal tidak salah, gangguan sesuai setelan, dan uji dapat diulang.",
  ["S07","S08","S13","S12","S19","S20","S25","S26"]),
 ("Batasan B100 dan keselamatan", "Kelompok ini menjaga batasan yang disepakati di B100, yaitu tegangan rendah dan alat yang muat di satu meja lab, serta perilaku aman saat data hilang.",
  ["S06","S30","S31","S32","S33","S34"]),
]
MUST = [i for _, _, L in MUST_GROUPS for i in L]
MUST_SHORT = {"S01":"Waktu hitung model ≤ 10% Δt","S02":"Periode scan PI","S05":"Latensi frame → perintah","S39":"Periode hitung model Δt",
 "S41":"Batas proses tidak dilanggar","S07":"Error saluran ukur","S08":"Resolusi saluran ukur","S13":"Error saluran perintah","S12":"Frame hilang atau rusak",
 "S19":"Jenis gangguan sinyal","S20":"Akurasi bias","S25":"Isian wajib rekaman","S26":"Keterulangan CV","S06":"Masuk BACKUP saat data tidak valid",
 "S30":"Daya total","S31":"Ukuran luar","S32":"Massa","S33":"Jumlah masukan DC","S34":"Tegangan tertinggi"}
