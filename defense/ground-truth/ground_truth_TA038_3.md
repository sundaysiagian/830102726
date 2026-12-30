# Ground truth & defense reference — TA2627.01.038

**Alat Uji Hardware-in-the-Loop untuk Sistem Kendali Self-Optimizing Kilang LNG Hammerfest (Snøhvit)**  
Persiapan seminar proposal, 4 Januari 2027 | Rekonstruksi 30 Desember 2026

Dokumen ini adalah indeks bukti eksternal untuk dipakai saat Q&A, bukan daftar hasil yang dihasilkan tim. Sumber pembuktian adalah paper, buku, standar, datasheet, laporan resmi, atau dokumentasi industri. B100/B200/B300/slide **hanya digunakan sebagai lokasi klaim yang perlu dibela**.

**Status bukti:**
- **V** — publikasi/informasi sumber eksternal yang berhasil ditemukan dan bagian yang disebut dapat ditelusuri (sebagian hanya abstrak atau cuplikan PDF).
- **R** — lokasi bukti yang direkonstruksi dari catatan pembelajaran dan daftar referensi sebelumnya; buka sumber asli untuk memeriksa detail sebelum mengutip di depan penguji.
- **N** — sumber tambahan ditemukan untuk memperkuat atau mengoreksi pembelaan; bukan berarti digunakan sewaktu desain awal.
- Jika angka/halaman belum terverifikasi, jangan dibuat-buat. Tautan ke PDF dalam folder papers adalah salinan publikasi **eksternal**, bukan hasil penelitian tim. Nomor h. = halaman tercetak; PDF h. = nomor halaman file (mulai 1). Kutipan dibuat pendek; selebihnya parafrasa.

**Lingkup:** rekonstruksi pembahasan 26–30 Desember berdasarkan percakapan yang tersedia, dokumen pemilihan PI terdahulu, Bab 12 modul belajar dan referensi B100–B300; arsip chat lain tidak dapat diakses lengkap, sehingga kelengkapan seluruh sumber historis tidak bisa dijamin. Sumber primer ditautkan bila tersedia. Versi anchor: B100 rev.002 (31 halaman), B200 rev.003 (15 halaman), B300 rev.002 (17 halaman), deck TA262701038_Seminar (63 slide). Tidak mengasumsikan semua referensi merupakan standar wajib.

**Dokumen yang dipetakan (bukan sumber pembuktian):** [B100 PDF](https://github.com/sundaysiagian/830102726/blob/main/submissions/b100-002.pdf), [B200 PDF](https://github.com/sundaysiagian/830102726/blob/main/defense/submitted/B200-TA2627.01.038-003.pdf), [B300 PDF](https://github.com/sundaysiagian/830102726/blob/main/defense/submitted/B300-TA2627.01.038-002.pdf), [deck PDF](https://github.com/sundaysiagian/830102726/blob/main/submissions/TA262701038_Seminar.pdf). Nomor slide merujuk deck ini, bukan otomatis versi final yang berbeda.

## 0. Indeks cepat untuk sidang

| Pertanyaan penguji | Bukti eksternal utama | Anchor proyek |
|---|---|---|
| Mengapa SOC? Mengapa bukan optimasi online? | [SOC-01](#soc-01), [SOC-02](#soc-02), [SOC-06](#soc-06) | B100 h.10–18; slide 2, 5, 44 |
| Mengapa memilih 17 pengukuran/H dan dua daerah? | [SOC-03](#soc-03), [SOC-04](#soc-04), [SOC-05](#soc-05) | B200 h.8–9, 14; B300 h.8, 14; slide 7, 32, 35, 42, 46 |
| Mengapa ada back-off dan economic loss akibat implementasi? | [SOC-01](#soc-01), [SOC-05](#soc-05), [SOC-07](#soc-07) | B100 h.10–17; B200 h.14; slide 2, 23, 42 |
| Apakah SOC sudah diuji fisik? | [SOC-08](#soc-08), [SOC-09](#soc-09), [HIL-03](#hil-03) | B100 h.16–19; slide 2, 5–7 |
| Mengapa perlu HIL, bukan hanya simulasi? | [HIL-01](#hil-01), [HIL-02](#hil-02), [HIL-06](#hil-06) | B100 h.19–20; B200 h.6; B300 h.6–9; slide 6, 11, 13, 55, 63 |
| Apakah injeksi disturbance/fault lazim? | [HIL-02](#hil-02), [HIL-03](#hil-03), [HIL-04](#hil-04), [HIL-05](#hil-05) | B200 h.8–12; B300 h.9, 14; slide 28, 31, 33, 39 |
| Benarkah Hammerfest memakai DCS? | [HIL-06](#hil-06), [HIL-07](#hil-07) | slide 55; B200 h.6; B300 h.6–9 |
| Mengapa PI, bukan P/PID? | [PI-01](#pi-01)–[PI-05](#pi-05) | B300 h.10; slide 16, 34; B200 S14–S15 |
| Mengapa periode sampling? | [PI-01](#pi-01), [PI-05](#pi-05), [HIL-07](#hil-07) | B200 h.7–8, 12–13, S01–S06; B300 h.10, 13; slide 26, 34, 46 |
| Dari mana topologi MFC, motor, biaya dan karbon? | [LNG-01](#lng-01)–[LNG-08](#lng-08) | B100 h.9–11; B200 h.14; slide 23, 42, 55 |
| Apakah hardware sanggup? | [HW-01](#hw-01)–[HW-07](#hw-07) | B300 h.10, 12–17; slide 16–18, 36, 53, 57 |
| Bagaimana membenarkan proses desain dan revisi setelah seminar? | [ENG-01](#eng-01)–[ENG-04](#eng-04) | B100 h.15–18, 26, 28; B200 h.6–15; B300 h.7, 11, 17; slide 12, 19, 22, 39 |

---

## 1. Self-Optimizing Control: landasan metode, bukan klaim hasil tim

<a id="soc-01"></a>
### SOC-01 — Skogestad (2000): prinsip SOC dan implementation error [V/R]

S. Skogestad, *Plantwide control: The search for the self-optimizing control structure*, Journal of Process Control 10(5), 487–507.
- [PDF publikasi](https://github.com/sundaysiagian/830102726/blob/main/papers/skogestad-2000-self-optimizing-jpc.pdf) | [PDF eksternal](https://citeseerx.ist.psu.edu/document?doi=dcb3370179ff4f302a505971776c0f414ae92b32&repid=rep1&type=pdf).
- **Lokasi:** abstrak; h.488 (alasan menyederhanakan optimasi dinamik online); h.493 (pemilihan CV); h.496 (implementation error).
- Kutipan pendek h.496: “is caused by measurement error (noise) and poor control”.
- **Arti:** SOC memilih CV yang dipertahankan pada setpoint tetap agar operasi mendekati optimum dengan loss yang dapat diterima. Pengukuran dan tracking yang tidak ideal berkontribusi pada loss.
- **Anchor:** B100 [11], h.10–18; B200 h.14; slide 2, 5, 7, 42.
- **Bela:** “Prinsip SOC memang mempertimbangkan implementation error. Testbench diperlukan untuk menilai dampak implementasi fisik, bukan untuk membuktikan bahwa noise baru ditemukan.”
- **Batas:** tidak menyatakan bahwa SOC selalu lebih ekonomis daripada seluruh jenis RTO, tidak menentukan ESP32, sampling time, ataupun 17 pengukuran TA.

Publikasi pendamping: Skogestad (2000), *Self-optimizing control: the missing link between steady-state optimization and control*, Computers & Chemical Engineering 24, 569–575. [Halaman penulis](https://skoge.folk.ntnu.no/publications/2000/self1_pse2000/). Abstrak menjelaskan hubungan optimasi steady-state dengan implementasi feedback pada CV tetap. Rujukan konsep, bukan bukti hardware.

<a id="soc-02"></a>
### SOC-02 — Jensen & Skogestad (2006): dasar MFC dan alasan komposisi menjadi peluang desain [V/R]

J. B. Jensen, S. Skogestad, *Optimal operation of a mixed fluid cascade LNG plant*, Computer Aided Chemical Engineering 21, 1569–1574.
- [DOI](https://doi.org/10.1016/S1570-7946(06)80271-3) | [PDF](https://github.com/sundaysiagian/830102726/blob/main/papers/jensen-skogestad-2006-mfc-escape16.pdf) | [OCR](https://github.com/sundaysiagian/830102726/blob/main/papers/jensen-skogestad-2006-mfc-escape16.ocr.txt).
- **Fig. 1:** topologi MFC Statoil–Linde (acuan proses, bukan P&ID lengkap Hammerfest).
- **h.1571 §3.3–3.4:** 26 manipulated inputs dikurangi 12 active constraints dan satu throughput = 13 DOF. Sembilan koordinat komposisi tidak diubah saat operasi, menyisakan empat DOF.
- Kutipan §3.4: “we will not consider manipulating refrigerant composition in operation”.
- **Fig. 2 dan Table 1 (§4):** profil temperatur exchanger dan nilai siklus optimum; daya poros model 10,896 MW.
- **h.1574, kesimpulan:** penelitian lebih lanjut untuk menemukan controlled variables yang memberikan operasi mendekati optimum.
- **Anchor:** B100 [6], h.9–11, 15–17, 31; B200 [1], h.14; slide 2, 7, 42.
- **Bela:** kita tidak menebak topologi MFC. Kita mengambil studi MFC yang secara eksplisit menyinggung pemilihan CV dan asumsi komposisi tetap selama operasi.
- **Batas:** 10,896 MW dan hitungan 26/12/13/4 adalah milik model paper; bukan daya, batas aktif, atau DOF otomatis untuk Hammerfest maupun model v10 kita.

<a id="soc-03"></a>
### SOC-03 — Alstad, Skogestad & Hori (2009): kombinasi pengukuran [V]

V. Alstad, S. Skogestad, E. S. Hori, *Optimal measurement combinations as controlled variables*, Journal of Process Control 19(1), 138–148.
- [PDF penulis](https://skoge.folk.ntnu.no/publications/2009/alstad_extended_nullspace_jpc/JJPC852.pdf#page=1) | [PDF salinan](https://github.com/sundaysiagian/830102726/blob/main/papers/alstad-skogestad-hori-2009-measurement-combinations-jpc.pdf).
- **Abstrak h.138:** “optimal selection of linear measurement combinations as controlled variables”. Formulasi c = Hy; objektif adalah loss kecil ketika CV dijaga tetap. Bagian metode mengembangkan pemilihan H dengan mempertimbangkan gangguan dan error pengukuran.
- **Anchor:** B100 [12], h.16–19; B200 [19], S11/S22 dan h.14; B300 [3], h.8, 14; slide 7, 32, 35, 42, 46.
- **Yang dibela:** kombinasi linear pengukuran bukan konsep karangan sendiri; desain H harus memperhitungkan sensitivitas dan error pengukuran.
- **Yang tidak dibuktikan:** paper tidak menentukan jumlah 17 atau jenis sensor proyek. Pilihan himpunan kandidat, ranking/seleksi, observabilitas, conditioning, noise, dan feasibility harus ditunjukkan dari analisis proyek. Tidak cukup mengatakan 'karena Alstad'.

Pendamping [R]: Halvorsen, Skogestad, Morud & Alstad (2003), *Optimal selection of controlled variables*, Ind. Eng. Chem. Res. [PDF](https://github.com/sundaysiagian/830102726/blob/main/papers/halvorsen-skogestad-morud-alstad-2003-cv-selection-iecr.pdf); Alstad & Skogestad (2007), metode null space [PDF](https://github.com/sundaysiagian/830102726/blob/main/papers/alstad-skogestad-2007-null-space-iecr.pdf). Lokasi: abstrak dan bagian metode seleksi CV; nomor persamaan belum diperiksa ulang.

<a id="soc-04"></a>
### SOC-04 — Jacobsen & Skogestad (2011): daerah active constraint [V]

M. G. Jacobsen, S. Skogestad, *Active constraint regions for optimal operation*, Industrial & Engineering Chemistry Research 50, 2011.
- [PDF penulis](https://skoge.folk.ntnu.no/publications/2011/jacobsen_active-constraints-part1/ie2012196.pdf#page=1) | [salinan](https://github.com/sundaysiagian/830102726/blob/main/papers/jacobsen-skogestad-2011-active-constraint-regions-iecr.pdf).
- **Lokasi:** abstrak, bagian metode dan studi kasus reactor–separator–recycle (lima daerah aktif). Disturbance dapat mengubah himpunan batas yang aktif di optimum; daerah bisa dipetakan dengan pengetahuan proses dan optimasi.
- **Anchor:** B200 [9], S16–S17 dan S22; B300 [4], h.8–10; slide 7, 32, 42, 48.
- **Bela:** perubahan R1/R2 memiliki dasar active-set; ini alasan untuk struktur yang bisa dikonfigurasi.
- **Batas:** tidak memberi kebenaran otomatis bagi batas R1/R2 tim. Phase guard numerik bukan otomatis constraint fisik. Perpindahan aktual harus diuji, termasuk deteksi dan stabilitas transisi.

<a id="soc-05"></a>
### SOC-05 — Verheyleweghen & Jäschke (2019): SOC LNG dan measurement noise [V/R]

A. Verheyleweghen, J. Jäschke, *Self-optimizing control of an LNG liquefaction plant*, Journal of Process Control 74, 63–75.
- [Artikel](https://www.sciencedirect.com/science/article/abs/pii/S0959152418300192) | [preprint PDF](https://github.com/sundaysiagian/830102726/blob/main/papers/verheyleweghen-jaschke-lng-soc-preprint.pdf).
- **Abstrak:** studi SOC cascaded LNG, meminimalkan energi dengan batas operasi; pemilihan subset pengukuran dengan branch and bound.
- **Preprint PDF h.20:** magnitude noise diasumsikan 1 °C; h.22 dan h.24: perbandingan loss rata-rata kendali temperatur ≈1.710,4 kW, dua pengukuran ≈781,3 kW, delapan pengukuran ≈3,438 kW (lokasi dan angka tercatat pada modul sebelumnya; cek tabel/grafik di preprint sebelum membacakan angka).
- **Anchor:** B100 [10], h.10–17; B200 [2], h.14; slide 2, 5, 7, 23, 42.
- **Bela:** SOC pernah dianalisis pada plant LNG bertingkat dengan gangguan dan asumsi measurement noise, sehingga metode punya preseden LNG.
- Pendamping [V]: Verheyleweghen & Jäschke (2016), *Self-Optimizing Control of a Two-Stage Refrigeration Cycle*, [PDF penulis](https://jaschke.folk.ntnu.no/preprints/2016/VerheyleweghenDYCOPS/0074.pdf). Abstrak dan §3, §5 menyebut hasil simulasi dan dua DOF bebas; bukan laporan implementasi hardware.
- **Batas:** paper 2019 ini simulasi, bukan implementasi fisik end-to-end Hammerfest. Kondisi dan jenis refrigeran berbeda. Jangan menyebut studi terdahulu “ideal tanpa noise”.

<a id="soc-06"></a>
### SOC-06 — Dirza & Skogestad (2024): biaya RTO dan constraint override [R]

R. Dirza, S. Skogestad, *Primal–dual feedback-optimizing control with override for real-time optimization*, Journal of Process Control 138, 103208.
- [PDF](https://github.com/sundaysiagian/830102726/blob/main/papers/dirza-skogestad-2024-primal-dual-override-jpc.pdf).
- **h.1, Introduction:** “RTO is less used in practice than one might expect”; hambatannya meliputi kebutuhan model, pembaruan, dan perhitungan optimasi nonlinear online. Bagian metode mengembangkan override untuk menangani constraints.
- **Anchor:** B100 [24], h.17–18; B300 h.8–10; slide 5, 12, 32, 44.
- **Bela:** pembanding feedback RTO relevan; selector/override adalah pendekatan kendali yang dikenal. SOC menjadi kompromi struktur yang lebih sederhana, bukan klaim bahwa RTO buruk.
- **Batas:** tidak semua metode feedback RTO memerlukan penyelesaian NLP online terus-menerus. Jangan menyamakan RTO konvensional model-based dengan feedback-optimizing control.

Pendamping [R]: Krishnamoorthy & Skogestad (2022), *Real-time optimization as a feedback control problem: A review*, C&CE 161, 107723; Darby et al. (2011), *RTO: An overview and assessment of current practice*, JPC 21, 874–884; Jäschke, Cao & Kariwala (2017), *Self-optimizing control: A survey*, Annual Reviews in Control 43, 199–223. Daftar B100 [17], [18], [23]; halaman detail belum diverifikasi, gunakan abstrak sebagai orientasi.

<a id="soc-07"></a>
### SOC-07 — Govatsmark & Skogestad (2005): back-off [V/N]

M. S. Govatsmark, S. Skogestad, *Selection of controlled variables and robust setpoints*, Ind. Eng. Chem. Res. 44, 2207–2217.
- [PDF](https://folk.ntnu.no/skoge/publications/2005/govatsmark_robust_setpoints/ie049750y.pdf#page=1).
- **Abstrak h.2207:** gangguan bisa menyebabkan infeasibility pada setpoint tetap; membahas constraint backoff dan flexible backoff.
- **Anchor:** B200 h.14, slide 23, 42; desain batas dan selector B300 h.8–10.
- **Bela:** memberikan jarak setpoint terhadap batas merupakan metode untuk mempertahankan feasibility ketika ada uncertainty; trade-off ekonominya nyata.
- **Batas:** magnitude backoff yang tepat harus ditentukan berdasarkan measurement error dan batas model kita, bukan angka baku dari publikasi.

<a id="soc-08"></a>
### SOC-08 — Yin, Li & Cai (2015): bukti eksperimen SOC refrigerasi [V]

X. Yin, S. Li, W. Cai, *Enhanced-efficiency operating variables selection for vapor compression refrigeration cycle system*, Computers & Chemical Engineering 80, 1–14.
- [DOI](https://doi.org/10.1016/j.compchemeng.2015.05.005) | [artikel](https://www.sciencedirect.com/science/article/abs/pii/S0098135415001453).
- **Highlights:** “Experimental results confirm the effectiveness of the proposed operating variables.”
- **Abstrak:** tiga DOF unconstrained; seleksi CV tunggal dan gabungan melalui dua metode SOC, diuji dengan pengendali berbasis MPC dan PID pada sistem refrigerasi kompresi uap untuk kenyamanan termal.
- **Anchor:** B100 pembanding SOC h.15–18, slide 2, 5–7.
- **Bela:** SOC bukan sekadar metode di kertas. Ada validasi eksperimental pada sistem refrigerasi.
- **Batas:** bukan plant LNG Hammerfest, bukan keseluruhan MFC, bukan bukti Jetson/ESP32. Platform hardware dan skema wiring belum terverifikasi dari full text.

<a id="soc-09"></a>
### SOC-09 — Krishnamoorthy dkk. (2019): optimal operation melalui feedback di rig fisik [V]

*Optimal operation of oil and gas production using simple feedback control structures*, Control Engineering Practice, 2019.
- [PDF penulis](https://skoge.folk.ntnu.no/publications/2019/krishnamoorthy-simple-structures-oil-and-gas_CEP/Krishnamoorthy-CEP-2019.pdf#page=3).
- **Abstrak/introduction (PDF h.1–3):** studi menggunakan fasilitas uji skala besar dengan electric submersible pump ukuran penuh dan crude oil multiphase untuk memvalidasi feedback controller sederhana bagi operasi optimal.
- **Anchor:** B100 h.16–18, slide 5–7.
- **Bela:** feedback-based economic operation telah dicoba pada rig fisik oil & gas. Ini preceden konsep, bukan bukti plant LNG.
- **Batas:** jangan menyatakan paper ini memakai HIL, ESP32 atau Jetson tanpa bagian eksperimen yang mengonfirmasi.

---

## 2. HIL, disturbance injection, fault injection, dan industri

<a id="hil-01"></a>
### HIL-01 — Fakir, Brunini & Godoy (2014): HIL untuk industri proses [V]

F. Fakir, D. Brunini, E. P. Godoy, *Hardware in the Loop Simulation for Industrial Process Control*, 2014 (technical paper Emerson/UNESP).
- [PDF, h.2](https://www.emersonautomationexperts.com/wp-content/uploads/2014/11/Hardware-in-the-Loop-Simulation-for-Industrial-Process-Control.pdf#page=2) | [ringkasan Emerson](https://www.emersonautomationexperts.com/2014/technologies/simulation/hardware-in-the-loop-simulation-for-process-control/).
- **Abstrak dan awal §1; diagram HIL PDF h.2:** proses virtual berjalan real-time bersamaan dengan peralatan kendali sungguhan; memberikan keamanan, repeatability, mengurangi waktu/biaya pengembangan. Contoh DCS dan model proses tangki.
- **Anchor:** B100 h.19 Gambar 5; B200 h.6; B300 h.6–9; slide 6, 11, 13, 55, 63.
- **Bela:** HIL merupakan metode pengujian dengan controller fisik, proses virtual dan closed loop real-time. Testbench adalah alat untuk melaksanakan metode itu.
- **Batas:** paper mendukung kategori produk, bukan klaim representativitas elektronik TA terhadap DCS aktual.

<a id="hil-02"></a>
### HIL-02 — Gao, Chang, Xiao & Yu (2016): bukti langsung injeksi disturbance/fault pada HIL industri proses [V]

*Monitoring of Distillation Column Based on Indiscernibility Dynamic Kernel PCA*, Mathematical Problems in Engineering 2016, article 9567967.
- [DOI](https://doi.org/10.1155/2016/9567967) | [PDF h.5](https://pdfs.semanticscholar.org/9d01/529b94109cce49f5cc8c800ae0dd33061e11.pdf#page=5).
- **h.5, §3, Fig. 2** — “The process industry integrated automation hardware-in-the-loop simulation system.” DCS fisik memakai jaringan industri, unit controller, dan model distillation column Siemens PCS 7.
- **Paragraf tepat setelah Fig.2:** penulis menjelaskan bahwa fault valve, konsentrasi dan aliran dapat diatur, termasuk perubahan konsentrasi feed sebesar 0,01. Kondisi fault/disturbance dapat dipilih tanpa eksperimen pada pabrik yang berbahaya dan mahal.
- **§3/Tables 1–2:** daftar 14 variabel monitoring dan skenario fault; §4 Conclusion menjelaskan implementasi DCS nyata dengan proses simulasi.
- **Anchor:** B200 S19–S21 (injeksi sinyal), S43–S45 (suhu seawater, laju NG, fraksi nitrogen); B300 h.8–9, 14; slide 28, 31, 33, 39.
- **Bela:** praktik kita menyuntikkan gangguan proses dan kesalahan sinyal punya preseden sangat dekat pada chemical/process industry.
- **Batas:** penelitian menguji fault diagnosis, bukan economic control LNG. Tidak menetapkan amplitudo gangguan atau periode sampling kita.

<a id="hil-03"></a>
### HIL-03 — Dirza, Matias, Skogestad & Krishnamoorthy (2022): disturbance eksperimental yang repeatable [V]

*Experimental validation of distributed feedback-based real-time optimization in a gas-lifted oil well rig*, Control Engineering Practice 126, 105253.
- [PDF penulis, h.7](https://skoge.folk.ntnu.no/publications/2022/dirza_cep_experimental/dirza_primal-dual-rto_experimental-rig_cep_2022.pdf#page=7).
- **Abstrak + §3.1, Fig.2:** rig skala lab yang mengemulasi jaringan sumur minyak, dengan air dan udara sebagai working fluids. **Fig.3** control structure yang diimplementasikan; **§3.3/Table 1** tuning.
- **§4 h.7, Fig.5:** bukaan valve reservoir diubah untuk mewakili gangguan; Fig.6–7 respons setpoint dan laju gas lift, Fig.8 constraint satisfaction, Fig.9 total production.
- Kutipan h.7: “it is possible to repeat the independent experiments with the same disturbance profile.”
- Di paragraf yang sama disebut bahwa LabVIEW mengotomasi gangguan.
- **Anchor:** B100 [25], h.17–19, 26–27; B200 h.10–12; slide 10, 19, 31, 39.
- **Bela:** untuk membandingkan dua struktur kendali dengan adil, profil gangguan yang sama dapat diulang; metode ini bahkan pernah dilakukan pembimbing industri kita.
- **Batas:** rig fisik dengan working fluids, bukan HIL LNG. Metode yang diuji DFRTO/HRTO, bukan SOC TA secara identik. Jangan menyebut perangkat Jetson/ESP32.

<a id="hil-04"></a>
### HIL-04 — Software-implemented fault injection pada PLC (2017) [V]

*A Light-Weight Fault Injection Approach to Test Automated Production System PLC Software in Industrial Practice*, Control Engineering Practice 58, 12–23.
- [DOI](https://doi.org/10.1016/j.conengprac.2016.09.012) | [artikel](https://www.sciencedirect.com/science/article/pii/S0967066116302143).
- **Introduction:** “execution of SWIFI as Hardware-in-the-Loop (HiL) is considered using commercially available tools.”
- **§3** klasifikasi technical process faults sebagaimana dilihat PLC; **§4** spesifikasi test case SWIFI; **§5** evaluasi kasus dan ahli.
- **Anchor:** B200 kelompok D (S19–S21), B300 h.9 dan 17, slide 15, 28, 39, 52.
- **Bela:** program dapat sengaja menimbulkan fault untuk menguji error handling tanpa merusak mesin aktual.
- **Batas:** fault simulasi bukan otomatis identik dengan kegagalan hardware fisik; metode ini untuk PLC automated production systems, bukan SOC LNG tertentu.

Tambahan [N]: *Assessment of performance and dependability in embedded control systems: Methodology and case study*, CEP 16(11), 1293–1307 (2008). [DOI](https://doi.org/10.1016/j.conengprac.2008.03.007). Abstrak mendeskripsikan statistical fault-injection plus model-based performance monitoring untuk HIL.

<a id="hil-05"></a>
### HIL-05 — National Instruments: fault insertion pada jalur listrik nyata [V]

NI, *Fault Insertion Units*, user manual NI-SWITCH.
- [Manual](https://www.ni.com/docs/en-US/bundle/ni-switch/page/fault-insertion-units.html) | [Technical article](https://www.ni.com/en/solutions/transportation/hardware-in-the-loop/using-fault-insertion-units--fius--for-electronic-testing.html).
- **Bagian pembuka + gambar FIU placement; No-Fault Operation; Open Circuit Faults:** relays dapat menempatkan open circuit, short to ground/power, pin-to-pin short antara test equipment dan DUT.
- **Anchor:** B200 S19–S21; B300 h.9, 14, 17; slide 28, 33, 52, 53.
- **Bela:** fault insertion di antara emulator plant dan DUT memang dikenal secara komersial. Inilah alasan adanya jalur analog fisik jika tujuan kita mencakup error antarmuka.
- **Batas:** NI tidak menetapkan 0–3 V, empat kanal, atau fault range kita. Jangan menjanjikan short circuit fisik jika tidak dirancang dan divalidasi aman.

<a id="hil-06"></a>
### HIL-06 — Krause (2007): contoh langsung virtual commissioning Hammerfest LNG [V/N — sangat kuat]

H. Krause, *Virtual commissioning of a large LNG plant with the DCS “800xA” by ABB*, 6th EUROSIM Congress, 2007.
- [Proceedings PDF](https://www.asim-gi.org/fileadmin/user_upload_eurosim/EUROSIM_OA/Congress/2007/Contributions/Contribution172.pdf#page=1) | [PDF alternatif, h.2](https://www.secolon.de/P172.pdf#page=2).
- **Abstrak PDF h.1:** Hammerfest/Snøhvit memakai ABB 800xA Extended Automation untuk control & automation, dan simulator high fidelity bagi testing, training, virtual commissioning.
- **PDF h.2:** Statoil dan Linde memutuskan melakukan virtual commissioning sebelum commissioning nyata guna menguji dan menyetel solusi kontrol.
- **Anchor:** B100 h.19–20; B200 h.6; B300 h.6–7; slide 6, 12, 55, 63.
- **Bela:** “Pengujian terhadap plant virtual bukan hal baru di Hammerfest. Bahkan saat pembangunan kilang, pernah digunakan simulasi untuk virtual commissioning.”
- **Batas:** benchmark historis 2007; bukan konfirmasi konfigurasi DCS paling baru. Tujuan dan fidelity simulator industri berbeda dengan prototipe SOC TA. Ini bukan bukti bahwa perangkat kita setara virtual commissioning sistem penuh.

<a id="hil-07"></a>
### HIL-07 — ABB: industri, HART dan scan time [V/N]

1. [ABB Hammerfest LNG case study](https://new.stage.abb.com/oil-and-gas/case-studies/offshore/hammerfest) — bagian equipment: Safety and Automation System serta integrated control/electrical systems.
2. [ABB LNG brochure, PDF h.4](https://library.e.abb.com/public/3a076b5740ada57385257559007541b0/brochure_LNG_final_LowRes.pdf#page=4) — pada bagian Smart Operations tertulis lebih dari 4.000 instrumen terhubung lewat HART di kilang dekat Hammerfest. Ini preseden analog/digital hybrid pada industri, bukan bukti instrumentasi 0–3 V TA.
3. [ABB Compact Control Builder AC 800M 6.0 Product Guide, Appendix A, PDF h.78](https://library.e.abb.com/public/e20532bbb7b9415f8697f4e815d08091/3BSE041586-600_A_en_Compact_Control_Builder_AC_800M_6.0_Product_Guide.pdf#page=78) — *Example Scan Time and Cyclic Load*: contoh konfigurasi fastest scan cycle 8 ms serta penjelasan waktu update sebagai fungsi scan. Bukan nilai scan Hammerfest.
4. [ABB Simulator References](https://library.e.abb.com/public/65d61041edf347c780395a3e2f0f5f9c/Simulator%209AKK10103A4220_02.pdf#page=4) — baris “2004 | Hammerfest | Norway | Equinor | Kongsberg Digital | 800xA Simulator, Melody | LNG”.
- **Anchor:** B200 S01–S13; B300 h.8–10, 14; slide 26–27, 35, 46, 55, 57.
- **Bela:** Industrial DCS bekerja dengan task timing dan beragam antarmuka fisik/digital. Analogi fungsional dapat dipakai; pembanding AC800M memberi reference class jika dibutuhkan.
- **Batas:** tidak ada dasar untuk klaim DCS similarity X%. Untuk menghitungnya perlu spesifikasi unit aktual (controller/I/O, fieldbus, signal conditioning, timing, noise, failover) + kriteria terukur + bobot yang disepakati + data uji. Referensi ABB ini tidak menentukan S01–S45.

---

## 3. PI vs P vs PID dan pemilihan periode

<a id="pi-01"></a>
### PI-01 — Skogestad (2003): SIMC dan FOPDT [R/V]

S. Skogestad, *Simple analytic rules for model reduction and PID controller tuning*, JPC 13(4), 291–309.
- [DOI](https://doi.org/10.1016/S0959-1524(02)00062-8) | [PDF h.291](https://skoge.folk.ntnu.no/publications/2003/tuningPID/finalpaper.pdf#page=1).
- **h.291 §1, Step 2:** “PI-settings result if we start from a first-order model, whereas PID-settings result from a second-order model.”
- **h.293:** sampling menambah effective delay sekitar h/2. **h.296:** pilihan τc = θ untuk respons cepat dengan robustness yang baik. **h.306 §6.6:** diskusi penggunaan derivative untuk model orde dua.
- **Anchor:** B200 [11], S02/S14/S15; B300 [10], h.10; slide 26, 34, 46.
- **Bela:** jika model loop referensi adalah FOPDT, SIMC menghasilkan PI; delay digital perlu dipertimbangkan saat tuning. Dengan Ts 100 ms, kontribusi sampling sekitar 50 ms.
- **Batas:** 100 ms, 50 ms plant step, dan 1 s SOC adalah keputusan desain yang perlu diuji. Rumus tidak menetapkan angka tersebut secara universal. Model FOPDT dan loop yang aktual harus diperiksa.

<a id="pi-02"></a>
### PI-02 — Grimholt & Skogestad (2018): trade-off noise dan performa [V]

*Optimal PI and PID control of first-order plus delay processes and evaluation of the original and improved SIMC rules*, JPC 70, 36–46.
- [DOI](https://doi.org/10.1016/j.jprocont.2018.06.011) | [PDF h.44](https://skoge.folk.ntnu.no/publications/2018/grimholt-skogestad-jpc-2018-Optimal-PI-and-PID-control-of-first-order-plus-delay-processes/grimholt-jpc-pid-2018.pdf#page=9).
- **§6.1, h.44, Eq.(22), Fig.11:** “The high-frequency input usage may then increase by a factor 4 to 8 compared to PI-control.”
- **Arti:** untuk kondisi dan filtering yang dianalisis, PID dapat meningkatkan aktivitas input high-frequency; peningkatan performa perlu dibandingkan dengan noise dan usaha aktuator.
- **Anchor:** B300 h.10; B200 S14–S15; slide 34.
- **Batas:** bukan bukti PI selalu lebih baik; angka 4–8 bergantung tuning dan filter. PID bisa mendapat IAE lebih rendah.

<a id="pi-03"></a>
### PI-03 — Cekdin, Juniar & Fadilah (2022): simulasi heat exchanger [V/R]

*A program design to form an oscillation curve and reduction with PID control on a heat exchanger*, Przegląd Elektrotechniczny 98(10), 67–71.
- [PDF h.71](https://archiwum.pe.org.pl/articles/2022/10/12.pdf#page=5).
- **h.71, Fig.7 P, Fig.8 PI, Fig.9 PID, Conclusion (DOI: 10.15199/48.2022.10.12):** pada kasus ini P menyisakan offset, PI mencapai target dengan overshoot lebih kecil dari PID. Penggalan Conclusion: “the one with the 'PI' controller type as compared to those with the 'P' and 'PID' controller types.”
- **Anchor:** B300 h.10; slide 34.
- **Batas:** simulasi satu HX, pemilihan tuning penulis; bukan uji hardware LNG.

<a id="pi-04"></a>
### PI-04 — Vasickaninová, Bakošová & Mészáros (2021): energi versus error [V/R]

*Fuzzy Control Design for Energy Efficient Heat Exchanger Network*, Chemical Engineering Transactions 88, 529–534.
- [Artikel](https://www.cetjournal.it/index.php/cet/article/view/CET2188088) | [PDF h.532](https://www.cetjournal.it/cet/21/88/088.pdf#page=4).
- **h.532, Table 2 dan Fig.5:** PI min-ITAE menggunakan 77,22 m³ cooling water vs PID CHR 78,81 m³. IAE masing-masing 31,8 dan 23,1 °C·min; ISE 41,8 dan 30,2 °C²·min.
- **Anchor:** B100 tujuan ekonomi; B300 h.10.
- **Bela:** PI dapat lebih hemat untuk satu metrik sementara PID lebih baik pada tracking. Fuzzy type-2 paling baik pada ketiga metrik dalam studi tersebut.
- **Batas:** bukan pembuktian PI unggul universal.

<a id="pi-05"></a>
### PI-05 — dasar feedback, bandwidth, dan sampling [R]

- Åström & Murray, *Feedback Systems: An Introduction for Scientists and Engineers*, ed.2, 2021, **Bab 11 (PID control)**. [Buku daring](https://fbsbook.org/). Integral memungkinkan pengurangan steady-state error terhadap gangguan tetap apabila target feasible dan loop stabil; derivatif berkaitan dengan noise/filtering.
- Skogestad & Postlethwaite, *Multivariable Feedback Control*, ed.2, **h.183** (delay membatasi bandwidth, perkiraan ωc < 1/θ), **h.393** (loss dan implementation error). Lokasi dari catatan belajar, periksa edisinya.
- **Anchor:** B100 [29]; B300 [9] h.10; B200 S01–S06; slide 26, 34, 46.
- **Bela:** pilih PI sebagai baseline sesuai dinamika loop, lalu uji settling time, overshoot, tracking error dan ketahanan noise—jangan mengklaim eksperimen perbandingan PI/PID dilakukan jika belum.

---

## 4. Ground truth LNG, termodinamika, ekonomi, dan pengguna

<a id="lng-01"></a>
### LNG-01 — Equinor: fakta fasilitas Hammerfest [V]

[Snøhvit and Hammerfest LNG](https://www.equinor.com/energy/snohvit).
- **Bagian Snøhvit/Melkøya:** well stream dikirim 143 km melalui pipeline ke fasilitas onshore; CO₂ dipisahkan dan dikirim kembali ke reservoir untuk penyimpanan, LNG/LPG/condensates dikirim ke pasar.
- **Anchor:** B100 [1], h.9–10; slide 2, 4, 55.
- **Batas:** CO₂ yang dipisahkan dari feed untuk CCS berbeda dari emisi CO₂ akibat bahan bakar yang dihitung dalam J. Data proses dan DCS rinci tidak diberikan di halaman ini.
- Rujukan konteks [R]: Equinor *Snøhvit Future* dan annual reports 2023/2024 ([arsip 2024](https://github.com/sundaysiagian/830102726/blob/main/papers/equinor-2024-arsrapport-hammerfest-lng.pdf)). Untuk klaim kondisi aktual, periksa bagian emissions/energy dan tahun laporan; jangan menggabungkan kondisi sebelum dan setelah elektrifikasi.

<a id="lng-02"></a>
### LNG-02 — Siemens Energy (2020): rating motor refrigeration Hammerfest [V/N]

Artikel teknis tentang electric LNG drive trains, Gas Processing, Mar/Apr 2020.
- [PDF Siemens Energy, h.1](https://assets.siemens-energy.com/dam/85ceb677-afae-4a6b-8644-b082017c915d/GP-Mar-Apr2020-Electric-LNG-Article-pdf_Original%20file.pdf#page=1).
- **Paragraf konfigurasi drive:** tiga drive refrigerasi 2 × 65 MW + 32 MW, drive nitrogen removal 16 MW. Ini mendukung kapasitas nominal motor yang dipakai sebagai acuan.
- **Anchor:** B100 h.9–11, slide 42, 55; B200 h.14.
- **Batas:** rating ≠ daya operasi aktual ≠ kapasitas input listrik. IEC 60034-1 clause 5.5.3 (rating motor sebagai output; edisi 2004 dirujuk pada desain, standar penuh belum diverifikasi ulang) perlu diperiksa untuk interpretasi. Artikel tidak membuktikan efisiensi 97% motor aktual.

<a id="lng-03"></a>
### LNG-03 — motor efficiency vs thermal efficiency [V/N]

[ABB, High voltage induction motors technical catalog, 9AKK103508 Rev N](https://library.e.abb.com/public/d397757e482a4cc3a256c512c9c0c105/High%20voltage%20induction%20motors%20Technical%20catalog%209AKK103508_RevN_EN.pdf#page=6).
- **h.6:** efisiensi motor diklasifikasikan menurut IEC/EN 60034-30-3 dan ditentukan memakai metode IEC 60034-2-1. **h.89, tabel Technical data, Modular induction motors type AMI, 3000 V/50 Hz, 2 poles:** baris motor AMI 560L2W B, product ID 10522, output 5800 kW mencatat full-load efficiency 97,5% dan 75%-load efficiency 97,7%. Ini contoh konkret bahwa efisiensi motor listrik di atas 97% memang dapat dicapai.
- Efisiensi motor listrik = daya mekanis poros / daya listrik masukan. Bukan efisiensi mesin kalor; tidak ada hukum yang membatasi semua mesin mekanis pada 40%.
- **Anchor:** B200 h.14, slide 23, 42.
- **Batas:** model memakai 97% sebagai parameter, tidak ada datasheet/nameplate motor Hammerfest yang membuktikan angka persis. Katalog motor induksi juga tidak otomatis mewakili motor synchronous 65 MW.

<a id="lng-04"></a>
### LNG-04 — Norwegia: mengapa ada biaya CO₂ [V/N]

[Norwegian Petroleum, Emissions to air](https://www.norskpetroleum.no/en/environment-and-technology/emissions-to-air/) — bagian *Instruments to reduce greenhouse gas emissions*, *The carbon tax*, *Greenhouse Gas Emission Trading*. Menjelaskan CO₂ tax dan EU ETS (cap-and-trade); untuk 2025, rata-rata allowance sekitar EUR 75/t dan gabungan harga di sektor shelf sekitar NOK 1.825/t.
- [Miljødirektoratet, Klimatiltak i Norge 2026, PDF h.79](https://kudos.dfo.no/dokument/a14753d4-bf56-4000-99fa-88b7d6103e37/filer/a14753d7-a43c-4620-b783-b68c846849b8.pdf#page=79): bagian petroleumssektoren secara eksplisit menyebut Hammerfest LNG juga dikenai CO₂ tax selain cakupan ETS untuk pembakaran; gabungan harga sekitar NOK 1.800/t pada 2025 dan estimasi 2.010/t pada 2026 dalam laporan.
- **Anchor:** B100 h.13, 31; B200 h.14; slide 23, 42.
- **Bela:** biaya emisi adalah penalti ekonomi yang relevan terhadap pembakaran bahan bakar. Bukan biaya membeli gas CO₂.
- **Cek angka:** parameter model = 86,69 × 1,10 = **95,359 USD/t CO₂**. Itu parameter harga model, bukan harga aktual yang terbukti. Angka input 86,69 dan kurs 1,10 belum berhasil ditelusuri ke sumber tanggal spesifik; jangan mengklaim mencakup semua pajak Norway. Carbon price gabungan, free allowances, periode, dan kurs perlu dibedakan. Model bahkan mungkin meremehkan harga marginal gabungan; belum ada bukti bahwa telah mencakup mayoritas *biaya aktual* Hammerfest.

<a id="lng-05"></a>
### LNG-05 — EPA: emission factor pembakaran natural gas [V/N]

US EPA, *Emission Factors for Greenhouse Gas Inventories*, 2021.
- [PDF h.1, Table 1 Stationary Combustion](https://www.epa.gov/sites/default/files/2021-04/documents/emission-factors_apr2021.pdf#page=1).
- **Baris Natural Gas:** 53,06 kg CO₂/MMBtu = 0,05306 t/MMBtu. Angka ini konsisten dengan faktor yang dipakai dalam model; bukan bukti bahwa paper ini adalah asal historis kode.
- **Anchor:** B200 h.14; slide 23, 42.
- **Bela:** emisi CO₂ dapat dihitung dari konsumsi energi bahan bakar dikalikan faktor emisi. Dengan biaya per ton, diperoleh biaya emisi.
- **Batas:** faktor default referensi, bukan komposisi bahan bakar aktual Hammerfest; J belum memodelkan semua methane leak, CCS, atau biaya emisi lain.

**Catatan [R]:** B200 [20] dan slide 61 [21] juga mencantumkan thinkstep AG, *Greenhouse Gas Intensity of Natural Gas* (2017), h.51. Halaman sumber asli belum berhasil diperiksa ulang; jangan mengaitkan spesifik faktor 1,109 atau 53,06 ke dokumen itu tanpa melihatnya.

<a id="lng-06"></a>
### LNG-06 — komposisi refrigeran dan kondisi operasi [V/R]

- Xu, Liu, Jiang & Cao (2013), *The correlation between mixed refrigerant composition and ambient conditions in the PRICO LNG process*, Applied Energy 102, 1127–1136. [Artikel](https://www.sciencedirect.com/science/article/pii/S030626191200476X). **Abstrak:** hubungan optimum komposisi MR dengan kondisi ambient. Konteksnya PRICO, bukan MFC Hammerfest.
- Xu, Liu, Cao & Pang (2014), *Automatically varying the composition of a mixed refrigerant solution for single mixed refrigerant LNG process at changing working conditions*, Energy 64, 931–941. **Abstrak/hasil:** penyesuaian komposisi untuk changing conditions; angka/figure belum dicek ulang.
- Nemov (2018/2019), *Optimal control of mixed refrigerant composition at Sakhalin LNG plant*. [Artikel industri](https://www.hydrocarbonprocessing.com/magazine/2019/january-2019/lng-technology/optimal-control-of-mixed-refrigerant-composition-at-sakhalin-lng-plant/). **Pembuka:** teknik optimasi komposisi MR dikembangkan dan berhasil diterapkan di Sakhalin.
- Jensen (2008), *Optimal Operation of Refrigeration Cycles*, PhD thesis, NTNU. [PDF](https://github.com/sundaysiagian/830102726/blob/main/papers/jensen-2008-phd-optimal-operation-refrigeration-cycles.pdf). **h.3:** struktur SOC untuk MFC masih perlu dicari; **h.144:** komposisi biasanya tetap tetapi dapat diubah pada timescale lebih panjang memakai make-up system (lokasi dari modul).
- **Anchor:** B100 [13–15], h.10–17; B300 h.8–10, 14; slide 5, 32, 35, 42.
- **Bela:** perubahan komposisi memiliki preseden sebagai keputusan optimasi, dan perubahan relatif lambat masuk akal. Ratio control untuk aliran make-up merupakan kandidat implementasi.
- **Batas:** feed NG composition adalah disturbance jika berubah dari luar batas kontrol; refrigerant composition adalah kandidat manipulated variable hanya jika inventory, make-up/purge, jalur aktuasi, dan constraint mendukung. Sakhalin bukan Hammerfest, tidak menentukan apakah make-up di Hammerfest dapat memberi rentang yang diinginkan.

<a id="lng-07"></a>
### LNG-07 — hidrokarbon, HX, model matematika, air laut [R/V]

| Sumber eksternal | Lokasi dan kegunaan | Batas dan anchor |
|---|---|---|
| [Peng & Robinson (1976), *A New Two-Constant Equation of State*](https://doi.org/10.1021/i160057a011) | Jurnal I&EC Fundamentals 15(1), 59–64; persamaan keadaan dan contoh perhitungan equilibrium. | Dasar property model; tidak membuktikan parameter UA, komposisi atau prediksi Hammerfest. B200 h.4, 14; slide 42. |
| [Jensen & Skogestad 2007, refrigeration Part I](https://github.com/sundaysiagian/830102726/blob/main/papers/jensen-skogestad-2007-refrigeration-part1-cce.pdf) dan [Part II](https://github.com/sundaysiagian/830102726/blob/main/papers/jensen-skogestad-2007-refrigeration-part2-cce.pdf) | Landasan analisis operasi siklus refrigerasi, constraints & CV; lokasi detail belum diperiksa ulang. | B100 h.9–11, slide 2, 42; acuan refrigerasi, bukan kesetaraan plant. |
| [US6253574B1, Linde–Statoil MFC patent](https://patents.google.com/patent/US6253574B1/en) | Drawings dan detailed description untuk tahapan mixed refrigerant cascade. | Topologi referensi; bukan P&ID as-built Hammerfest. B100 h.9–10, slide 55. |
| [Linde, coil wound heat exchanger brochure](https://github.com/sundaysiagian/830102726/blob/main/papers/linde-coil-wound-heat-exchangers-brochure.pdf), [plate fin brochure](https://github.com/sundaysiagian/830102726/blob/main/papers/linde-plate-fin-heat-exchangers-brochure.pdf) | Diagram konstruksi dan multi-stream heat exchange; nomor gambar belum diperiksa ulang. | HX multi-stream memungkinkan perpindahan panas tanpa pencampuran aliran. B100 h.9–10, slide 55. |
| [Rian, Lie & Ertesvåg (2006), ECOS Snøhvit exergy](https://github.com/sundaysiagian/830102726/blob/main/papers/rian-lie-ertesvag-2006-ecos-snohvit-exergy.pdf) | h.4 menurut modul: cooling seawater dari sekitar 80 m. | B100 h.9, 27. Surface temperature bukan otomatis intake temperature. |
| [Laporan OED Barentshavet sørøst](https://github.com/sundaysiagian/830102726/blob/main/papers/oed-barentshavet-so-andre-miljokonsekvenser.pdf) | PDF h.31 menurut modul: pada kedalaman 50–100 m temperatur tipikal stabil sekitar 4 °C. | Lokasi geografis dan tahun berbeda harus diperiksa. B100 h.9, 27. |
| [Zhang dkk. (2019), review LNG](https://github.com/sundaysiagian/830102726/blob/main/papers/zhang-2019-ng-liquefaction-review.pdf) | PDF h.10 menurut modul: kontrol yang ditinjau terutama SMR; perlunya dynamic simulation. | Gap literatur hingga 2019, bukan klaim kebaruan mutlak. Slide 2, 5, 55. |
| [CasADi: Andersson et al. (2019)](https://github.com/sundaysiagian/830102726/blob/main/papers/andersson-2019-casadi-preprint.pdf) dan [IPOPT: Wächter & Biegler (2006)](https://github.com/sundaysiagian/830102726/blob/main/papers/waechter-biegler-2006-ipopt-preprint.pdf) | Abstrak dan metode optimasi numerik/automatic differentiation dan interior-point algorithm. | Menjelaskan metode/software, bukan validitas fisik, optimalitas global, atau kecepatan Jetson. B200 h.4, B300 h.10. |

**Prinsip termodinamika untuk Q&A:** compressor menaikkan tekanan dan entalpi serta biasanya temperatur; temperatur aktual relatif terhadap cooling medium menentukan arah perpindahan panas. Pada komposisi tetap, titik dew/bubble merupakan batas kesetimbangan fungsi tekanan (dalam domain operasi tertentu). JT expansion kira-kira isenthalpic dan menurunkan tekanan; hasil vapor fraction tergantung entalpi masuk, tekanan keluar, komposisi, bukan tekanan masuk saja. Tidak otomatis semua refrigeran harus mayoritas cair di tiap HX; tergantung desain dan duty. Gunakan diagram Figure 1 Jensen [SOC-02] untuk topologi acuan dan jangan menyatakan urutan LR/SR aktual di luar desain yang terverifikasi.

<a id="lng-08"></a>
### LNG-08 — kredibilitas pembimbing industri [V]

- [Profil akademik Risvan Dirza](https://risvandirza.github.io/) — bagian *About me*: PhD research di NTNU tentang field-wide production optimization dalam SFI SUBPRO, supervisi Sigurd Skogestad.
- [Daftar publikasi](https://risvandirza.github.io/publications/) — dengan paper DFRTO gas lift 2022 dan primal-dual override 2024 serta SOC recirculated gas lift. Paper [HIL-03] adalah bukti kompetensi yang paling relevan.
- **Anchor:** B100 h.12–14; slide 3, 43, 58.
- **Bela:** pembimbing industri memiliki pengalaman riset optimization/control yang relevan. Ini memperkuat elicitation kebutuhan dan expert feedback.
- **Batas:** website akademik tersebut tidak membuktikan job title terbaru Principal Process Technology; konfirmasi dengan sumber jabatan resmi atau langsung dengan beliau. Persetujuan beliau tidak otomatis merupakan validasi kuantitatif seluruh spesifikasi atau model/digital twin.

---

## 5. Datasheet, standar industri, dan justifikasi elektrikal

<a id="hw-01"></a>
### HW-01 — Jetson Orin Nano Super [V]

[NVIDIA official product](https://marketplace.nvidia.com/en-us/enterprise/robotics-edge/jetson-orin-nano-super-developer-kit/) | [User Guide](https://docs.nvidia.com/jetson/orin-nano-devkit/user-guide/index.html).
- **Technical specifications:** power 7–25 W, GPU 1024 CUDA cores/32 tensor cores. Intro User Guide: 67 INT8 TOPS.
- **Anchor:** B200 [16] S01/S30; B300 [12], h.12–13; slide 16, 17, 36.
- **Batas:** 67 TOPS adalah AI inference metric, bukan waktu solving termodinamika/ODE. S01 ≤5 ms harus diukur pada model aktual, software stack, I/O, suhu, dan beban target. Power 7–25 W bukan total catu alat. Benchmark cloud bukan benchmark Jetson.

<a id="hw-02"></a>
### HW-02 — ESP32 [R]

[ESP32 Series Datasheet](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf) | [DevKitC V4 guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/hw-reference/esp32/get-started-devkitc.html) | [ESP-IDF UART](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/uart.html).
- **Lokasi acuan B300 [13]:** datasheet subbab 4.9, Tabel 4-3, 4-4, 4-6, Tabel 5-4 (nomor sesuai edisi yang dipakai tim; cek edisi pdf). UART guide: bagian overview/configuration/driver.
- **Anchor:** B100 [28]; B300 h.9, 12–15; slide 16, 34, 35, 57.
- **Bela:** MCU menyediakan peripheral komunikasi dan lingkungan embedded yang sesuai. Baud rate, CRC, frame format, timeout dan mode fallback adalah keputusan implementasi.
- **Batas:** FreeRTOS/ESP32 tidak menjamin period 100 ms atau jitter p99 ≤10 ms; uji timing aktual diperlukan.

<a id="hw-03"></a>
### HW-03 — TI ADS1115, ADC [V]

Texas Instruments, *ADS111x*, SBAS444E (revisi Desember 2024).
- [Datasheet](https://www.ti.com/lit/ds/symlink/ads1115.pdf#page=1).
- **h.1 Features:** 16-bit, programmable 8–860 SPS; 4 single-ended atau 2 differential ADS1115. Bagian electrical characteristics dan analog input/PGA: input impedance common-mode 6 MΩ pada range ±4,096 V (cek tabel edisi).
- **Anchor:** B200 [15], S07/S08; B300 [14], h.12–13, 15; slide 16, 17, 53.
- **Bela:** pada ±4,096 V, ukuran LSB ideal = 8,192 V/65536 = 0,125 mV. 860 SPS ≈ 1,16 ms/conversion; multi-channel sequential dan overhead I2C menambah waktu.
- **Batas:** resolusi bukan akurasi. PGA range tidak menghapus batas tegangan input terhadap supply. Nilai aktual jalur perlu kalibrasi dan pengukuran.

<a id="hw-04"></a>
### HW-04 — Microchip MCP4725, DAC [V/R]

Microchip, *12-Bit DAC with EEPROM Memory in SOT-23-6*, DS22039D.
- [Datasheet](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/DataSheets/22039d.pdf#page=16).
- **Electrical Characteristics:** gain error ±2% FSR max, offset 0,75% FSR max, INL ±14,5 LSB max, DNL ±0,75 LSB max (nilai dirujuk dokumen B300; periksa kondisi uji di tabel).
- **PDF h.16, Fig.4-4:** definisi gain error dan rekomendasi pemakaian code 100–4000 bila diperlukan gain error lebih kecil. Referensi dari VDD.
- **Anchor:** B200 [14], S07–S08; B300 [15], h.12–13; slide 16–17, 53.
- **Bela:** resolusi nominal 3,3/4096 = 0,806 mV. Datasheet justru menunjukkan pentingnya kalibrasi gain/offset karena error default dapat melampaui target.
- **Batas:** kalibrasi 11 titik, residual INL/DNL, dan error budget 3,24 mV masih perlu bukti pengukuran. Jangan menganggap kalibrasi otomatis menghapus seluruh INL.

<a id="hw-05"></a>
### HW-05 — Emerson Rosemount 3051: benchmark sensor industri [V]

*Rosemount 3051 Pressure Transmitter Product Data Sheet*, dokumen 00813-0105-4001.
- [Salinan datasheet, PDF h.72](https://www.nexinstrument.com/assets/images/pdf/rosemount-3051-pressure-datasheet.pdf#page=72).
- **h.72 Reference accuracy:** tabel 3051C range 5 mencantumkan ±0,04% span pada kondisi acuan tertentu; tipe/range/turndown lain punya spesifikasi berbeda.
- **Anchor:** B200 [13] S07 dan alasan h.12–13; slide 27, 46, 61.
- **Bela:** contoh industri menunjukkan pengukuran tekanan dapat mempunyai error sangat kecil sehingga error testbench perlu dikarakterisasi.
- **Batas:** bukan standar semua transmitter, bukan bukti instrumentasi aktual Hammerfest, bukan langsung setara total error saluran ADC-DAC. Jangan menyebut 0,04% sebagai batas wajib perangkat HIL.

<a id="hw-06"></a>
### HW-06 — grounding, thermal, enclosure dan standar keselamatan [R]

- J. Lienig, H. Brümmer (2017), *Fundamentals of Electronic Systems Design*, Springer, [buku](https://link.springer.com/book/10.1007/978-3-319-55840-6). Bab 5, **h.120**: estimasi thermal enclosure; Bab 6, **h.151** single-point ground dan **h.155** twisted pair untuk gangguan magnetik (nomor dari modul, periksa edisi). B200 [18], B300 [16], h.13; slide 36, 53.
- **IEC 61140:2016**, Protection against electric shock; **IEC 60364-4-41**, protection against electric shock, pembahasan extra-low voltage; **IEC 60529**, IP classification (kode IP20). [IEC standards catalogue](https://webstore.iec.ch/). B200 [17], B300 [17], h.13; slide 4, 37, 54, 61.
- **Batas:** standar isi lengkap belum dibuka ulang; angka 120 V DC ripple-free adalah batas kategori ELV dalam konteks tertentu, bukan sertifikasi safety. Target internal ≤20 V DC dan desain fan/ground/enclosure perlu diverifikasi. IP20 bukan label yang boleh ditempel tanpa dasar penilaian.

<a id="hw-07"></a>
### HW-07 — pilihan alternatif board dan komunikasi [R]

- [Raspberry Pi 3 Model B official](https://www.raspberrypi.com/products/raspberry-pi-3-model-b/) — technical specifications (quad-core 1,2 GHz, RAM 1 GB; berbeda dari Jetson/ESP32).
- [NVIDIA Quick Start](https://docs.nvidia.com/jetson/orin-nano-devkit/user-guide/index.html), [ESP-IDF UART](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/uart.html) sebagai spesifikasi antarmuka.
- **Anchor:** B300 h.12, slide 16, 44; B100 h.19.
- **Batas:** perbandingan kemampuan board adalah input keputusan, bukan validasi matriks AHP, latency atau kecukupan memori. Diperlukan profiling dan uji end-to-end.

---

## 6. Metode engineering design, verifikasi, dan batas proyek

<a id="eng-01"></a>
### ENG-01 — Dieter & Schmidt (2009): iterasi, pemilihan konsep dan PoC [R]

G. E. Dieter, L. C. Schmidt, *Engineering Design*, ed.4, McGraw-Hill, 2009.
- **h.13:** proses design iteratif antara solusi parsial dan definisi masalah.
- **h.283, 292:** AHP sebagai metode pemberian bobot dan sensitivity analysis terhadap asumsi penilai.
- **h.371–372:** PoC untuk membuktikan fungsi, tidak harus menyerupai produk akhir; prototipe fisik dan simulasi saling melengkapi.
- **h.412:** uji fisik ketika analisis tidak cukup menggambarkan perilaku. **h.891:** break-even untuk menangani ketidakpastian.
- **Anchor:** B100 [21], h.15–18, 28, 31; B300 [6], h.7, 11; slide 12, 19, 43, 44.
- **Batas:** metode AHP membantu transparansi pengambilan keputusan, tidak menetapkan bobot/kebenaran A3 atau SOC. Revisi model boleh selama kebutuhan dan interface tetap atau perubahan ditelusurkan dan diuji ulang.

<a id="eng-02"></a>
### ENG-02 — Ford & Coulston, *Design for Electrical and Computer Engineers* [R]

- **h.33–34:** spesifikasi sebaiknya measurable/verifiable, tidak ambigu, traceable, realistis; target awal dapat didasarkan pada model. **h.122:** stub sebagai pengganti subsistem yang belum ada/berisiko saat pengujian (lokasi catatan belajar; edisi harus dicek: slide 61 menyebut 2008, modul menyebut 2024).
- **Anchor:** B200 h.6–15; B300 h.6–9; slide 8–10, 22, 46–51, 63.
- **Bela:** spesifikasi proposal boleh merupakan target engineering yang rasional, tetapi harus memiliki cara verifikasi.
- **Batas:** tidak membuktikan Sxx sudah valid atau bisa langsung diterapkan ke DCS.

<a id="eng-03"></a>
### ENG-03 — Pedoman TA dan kuliah EL4090 [R]

Sumber eksternal terhadap tim: Prodi Teknik Elektro ITB, *Pedoman Pelaksanaan Tugas Akhir Capstone Design*, versi Oktober 2026. [PDF pedoman](https://github.com/sundaysiagian/830102726/blob/main/course/pedoman-ta-capstone-2026-10.pdf).
- §2, §3.3.1, §3.3.4–3.3.6, §4.2, §5.4, §6.1, §7.2 sebagaimana dicantumkan B200/B300 dan slide; modul menunjuk h.4, 8–12, 19 untuk pertimbangan kebutuhan, produk dan evaluasi ahli.
- Bahan kuliah EL4090: PPA02 Problem Formulation slide 24–25 (B200), PPA03a/b Solution Determination & AHP, PPA05 Engineering Specification and Verification. [Folder materi](https://github.com/sundaysiagian/830102726/tree/main/course/ppa).
- **Anchor:** B100 h.12–18, 26–30; B200 h.6–15; B300 h.6–7, 11; slide 3–10, 20, 22, 39, 63.
- **Batas:** periksa teks resmi sebelum mengatakan peraturan kampus membolehkan perubahan tertentu; persetujuan pembimbing dan penelusuran perubahan tetap diperlukan.

<a id="eng-04"></a>
### ENG-04 — Cara menilai representativitas (sintesis metode, bukan skor dari paper)

Dasar: teknik HIL/virtual commissioning [HIL-01](#hil-01), [HIL-06](#hil-06), data DCS [HIL-07](#hil-07), prinsip specification/verification [ENG-02](#eng-02).
- Tetapkan dua dimensi terpisah: **fidelity plant** (steady-state, transient, constraint/optimum) dan **fidelity implementasi** (I/O type, resolution/accuracy, timing, transport, fault behavior, controller logic).
- Untuk setiap dimensi, definisikan metrik (RMSE/MAE, time constant, step response, latency p99, jitter p99, packet loss, repeatability, constraint violations) dan batas penerimaan bersama pengguna.
- Bandingkan dengan data aktual atau spesifikasi industri yang benar-benar sesuai. Jangan menggabungkan metrik menjadi satu persentase tanpa metode normalisasi dan bobot eksplisit.
- **Anchor:** B200 S01–S45; B300 h.12–17; slide 10, 17, 22, 39, 46–51.
- **Batas:** B500 yang lulus menunjukkan verifikasi terhadap spesifikasi dan, apabila evaluasi pengguna berhasil, validasi untuk ruang lingkup lab. Tidak membuktikan TRL 7, digital twin, keamanan deployment plant, atau penghematan aktual.

---

## 7. Daftar ekstra pustaka B100 yang relevan tetapi belum dibuka ulang

Tujuan bagian ini untuk menghindari referensi penting tertinggal tanpa berpura-pura sudah membaca full text. Gunakan nomor B100 ketika menelusuri daftar pustaka h.6–7.

| Referensi eksternal | Lokasi yang dicari | Anchor |
|---|---|---|
| Krishnamoorthy, Jahanshahi & Skogestad (2019), *Feedback real-time optimization strategy using a novel steady-state gradient estimate and transient measurements*, IECR 58, 207–216 | Abstrak, metodologi gradient estimation, hasil studi kasus | B100 [16], h.17; slide 5, 44 |
| Zhou et al. (2024), *Dynamic controlled variables based dynamic self-optimizing control*, JPC 138, 103228 | Abstrak, metode CV dinamik, studi kasus | B100 [19], alternatif SOC |
| Dirza & Skogestad (2024), *Self-Optimizing Control for Recirculated Gas lifted Subsea Oil Well Production* | [Artikel IFAC](https://www.sciencedirect.com/science/article/pii/S2405896324011455), abstrak: SOC sebagai alternatif RTO saat sensors/model terbatas dan disturbances sering | B100 h.17–18, slide 5–7 |
| Linde / Statoil, Hydrocarbon Processing, *Joint Arctic LNG plant exceeding performance expectations* (2011) | Artikel industri, rincian kapasitas dan performa yang memang dilaporkan | B100 [2], h.9 |
| Energifakta Norge, *Electricity production* | [Website resmi](https://energifaktanorge.no/en/), bagian electricity production; penjelasan sumber listrik nasional bukan daya aktual Hammerfest | B100 [5], h.9–10 |
| Linde Engineering, *World-scale LNG plants* | Informasi teknologi pemasok, bagian MFC | B100 [8], h.9–10 |
| Skogestad (2004), *Control structure design for complete chemical plants* | [PDF](https://github.com/sundaysiagian/830102726/blob/main/papers/skogestad-2004-control-structure-design-cce.pdf), top-down/bottom-up structure | B100 h.15–19, B300 h.8–10 |

## 8. Klaim yang harus dihindari saat sidang

| Jangan katakan | Katakan |
|---|---|
| “SOC belum pernah diuji secara fisik.” | “Studi LNG yang kami pakai terutama simulasi; ada preseden eksperimen SOC/optimasi feedback di refrigerasi dan oil & gas.” |
| “Belum pernah ada HIL di Hammerfest.” | “Virtual commissioning dengan 800xA telah tercatat pada proyek Hammerfest 2007; ruang lingkup kita adalah testbench lab untuk SOC.” |
| “Paper membuktikan PI selalu lebih baik dari PID.” | “PI sesuai FOPDT/SIMC sebagai baseline; paper menunjukkan trade-off derivative dengan noise dan contoh kasus PI unggul pada metrik tertentu.” |
| “17 pengukuran dipilih karena paper menyebut angka 17.” | “Literatur mendukung metode seleksi; jumlah dan kandidat kita harus dijelaskan dari model, analisis sensitivitas, serta kebutuhan pengukuran.” |
| “Jitter 10 ms mengikuti standar DCS Hammerfest.” | “Batas tersebut target desain; referensi industri memberi pembanding, dan kelayakannya diuji. Konfigurasi aktual belum diperoleh.” |
| “Model sudah 100% benar karena disetujui Pak Risvan.” | “Simplifikasi dinilai dapat diterima untuk ruang lingkup pengguna; validasi kuantitatif masih diperlukan.” |
| “Biaya CO₂ 95,359 USD/t adalah tarif aktual.” | “Angka adalah parameter skenario; pajak dan ETS aktual memiliki aturan, tahun, kurs, alokasi berbeda.” |
| “Efisiensi motor Hammerfest pasti 97%.” | “Motor listrik dapat sangat efisien; 97% masih input asumsi model sampai data aktual tersedia.” |
| “Semua pengujian dan spesifikasi sudah lulus.” | “Pada proposal, hasil desain dan simulasi belum menggantikan uji prototipe. B500 akan menguji spesifikasi dan kebutuhan.” |

**Kesimpulan pembelaan utama:** literatur membuktikan bahwa SOC, HIL, disturbance/fault injection, dan virtual commissioning mempunyai preseden; datasheet mendasari kemampuan komponen. Kontribusi TA ialah integrasi testbench yang dapat dikonfigurasi untuk mengukur dampak implementasi SOC pada model MFC LNG dalam kondisi yang dikontrol dan diulang. Keberhasilan integrasi, fidelity model, dan kinerja ekonomi adalah hipotesis/target yang harus diuji sendiri, bukan fakta yang dapat dipinjam dari paper.
