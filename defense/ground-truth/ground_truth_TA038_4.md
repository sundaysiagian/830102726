# Ground truth eksternal & peta pembelaan TA038
**TA2627.01.038 — Variabel kendali untuk operasi optimal pada kilang LNG berjenjang dengan fluida campuran**  
Judul deck: **Alat Uji Hardware-in-the-Loop untuk Sistem Kendali Self-Optimizing Kilang LNG Hammerfest (Snøhvit)**.

Persiapan seminar 4 Januari 2027 • Audit 30 Desember 2026

## 0. Cara memakai dokumen ini

Dokumen ini **bukan** sumber ilmiah baru. Ground truth berarti sumber **di luar karya tim**: paper, buku, datasheet, standar dan dokumen teknis industri. B100/B200/B300, deck, model v10 dan modul belajar hanya menjadi **anchor**: lokasi penerapan atau klaim tim yang perlu ditunjang/diperiksa.

- **[D]** = isi terkait ditinjau langsung dari paper/PDF/laman penerbit atau industri dalam audit ini; jika hanya abstrak, disebutkan.
- **[I]** = rujukan eksternal di bibliografi/modul yang diberi locator untuk dibuka kembali; isi/halaman belum diperiksa langsung dalam audit ini. Jangan katakan sudah memverifikasinya secara independen.
- **[T]** = bukti internal, angka rancangan atau hasil simulasi tim, bukan ground truth eksternal.
- h. = nomor halaman tercetak; PDF h. = halaman file PDF; s. = slide pada deck 63 slide terbaru.
- Tidak setiap jawaban dalam sesi belajar sebelumnya dapat direkonstruksi: riwayat lengkap chat terpisah 29 Desember tidak tersedia. Daftar ini menggabungkan sumber yang tercatat di modul dan percakapan yang tersedia dengan verifikasi serta tambahan sumber eksternal pada 30 Desember. Ini **bukan log sempurna** seluruh sumber yang pernah dibuka. Kutipan pendek dipilih agar mudah ditemukan, bukan salinan artikel.
- Baca kolom **batas inferensi** sebelum mengutip saat sidang. Tidak ada satu paper yang memvalidasi seluruh produk TA kita.

### Peta dokumen internal (anchor, bukan rujukan ilmiah)

| ID | Dokumen/versi | Fungsi |
|---|---|---|
| B100 | [Rev. 2, 30 Okt 2026, 31 h.](https://github.com/sundaysiagian/830102726/blob/main/submissions/b100-002.pdf) | Masalah, kebutuhan, alternatif konsep, AHP, nilai produk. |
| B200 | [Rev. 003, spesifikasi dan lampiran pengujian](https://github.com/sundaysiagian/830102726/blob/main/defense/submitted/B200-TA2627.01.038-003.pdf) | Menurunkan needs menjadi spesifikasi yang dapat diverifikasi. |
| B300 | [Rev. 002, 20 Des 2026, 17 h.](https://github.com/sundaysiagian/830102726/blob/main/defense/submitted/B300-TA2627.01.038-002.pdf) | Arsitektur dan desain alat, pengendali, antarmuka, rencana uji. |
| S | [Deck seminar 63 slide](https://github.com/sundaysiagian/830102726/blob/main/submissions/TA262701038_Seminar.pdf) | Presentasi; s.6 menjembatani B100 ke B200. |
| M | [Modul-sidang](https://github.com/sundaysiagian/830102726/blob/main/defense/text/modul-sidang.md), khususnya §12.1 | Indeks literatur dan catatan pembelaan. |
| R | [Repositori proyek](https://github.com/sundaysiagian/830102726) | Model v10, WS1, MODEL-REPORT, konfigurasi kontrol dan hasil komputasi. |

## 1. Prioritas sumber untuk dibuka sebelum sidang

| ID | Sumber eksternal | Buka langsung | Jawaban yang didukung |
|---|---|---|---|
| E01 | Heiersted — desain Snøhvit | Bagian *Process description*, diagram E1A–E3 | Kenapa PR/LR/SR saling mendinginkan; hubungan dengan Hammerfest. |
| E02 | Jensen & Skogestad 2006 | Fig. 1 h.1570; §3 h.1571; kesimpulan h.1574 | MFC, alur, derajat kebebasan, komposisi. |
| E03 | Skogestad 2000 | Abstrak, Fig. 1–3, h.493, h.496 | SOC, economic loss, implementation error. |
| E04 | Alstad et al. 2009 | Abstrak dan bagian exact local method | Mengapa kombinasi pengukuran, matriks H, rank. |
| E05 | Verheyleweghen & Jäschke 2019 | Abstrak dan hasil perbandingan | SOC pada LNG; batas generalisasinya. |
| E06 | Jacobsen & Skogestad 2011 | Abstrak, active constraint regions | R1/R2 dan pergantian jumlah CV. |
| E07 | Fakir et al. 2014 | §1, definisi HIL | Apa yang sungguh fisik, apa yang disimulasikan. |
| E08 | Dirza et al. 2022 | §3.1, Fig. 2 | Contoh eksperimen dengan fidelity terbatas. |
| E09 | Skogestad 2003 | h.293, 296 | PI, delay, sampling. |
| E10–E12 | Studi komposisi refrigeran | Abstrak, bagian make-up | Apa yang baru pada komposisi; batas FF. |
| E13 | Dirza & Skogestad 2024 | Abstrak dan pendahuluan | Alternatif feedback RTO. |
| E14–E22 | Datasheet, buku desain, TRL, industri | Locator di bawah | Mengapa desain hardware, target uji, batas klaim. |

## 2. LNG, Hammerfest, dan fisika pendinginan

### E01 [D] — Heiersted, *Snøhvit LNG Project Concept Selection for Hammerfest LNG Plant* (dokumen desain historis, sekitar 2002)

[Sumber: salinan dokumen teknis, bagian Evaluation and selection of the LNG process dan Process description](https://doczz.net/doc/4637913/sn%C3%B8hvit-lng-project-concept-selection-for-hammerfest-lng-...). Cari label **E1A, E1B, E2, E3, CW1, CW2A/B, CW3A/B, C1–C3, X1**. Ini deskripsi konsep teknologi Statoil–Linde, bukan P&ID aktual terbaru.

**Bukti:** tiga siklus refrigeran campuran. Dalam diagram tersebut:

| Jalur | Urutan (disederhanakan dari deskripsi teknis) |
|---|---|
| NG | Pre-cooling E1A → pre-cooling E1B → liquefaction E2 → sub-cooling E3 → LNG |
| PR | C1 → CW1 → E1A (sisi tekanan tinggi), aliran bercabang: satu diturunkan tekanan ke tingkat menengah dan mendinginkan E1A; satu lebih dahulu didinginkan E1B lalu diturunkan tekanan ke sisi suction C1 dan mendinginkan E1B. |
| LR | C2 → CW2A/B → E1A → E1B → E2 (sisi tekanan tinggi) → throttle → E2 (sisi tekanan rendah) → C2 |
| SR | C3 → CW3A/B → E1A → E1B → E2 → E3 (sisi tekanan tinggi) → ekspansi melalui X1 pada desain tersebut → E3 (sisi tekanan rendah) → C3 |

**Intuisi:** PR mendinginkan NG sekaligus LR dan SR pada lintasan terpisah di penukar panas. LR turut mendinginkan NG dan SR. SR menyelesaikan pendinginan NG. Fluida tidak bercampur. Tidak ada urutan waktu universal “PR menyerap panas SR dahulu baru NG”: operasi tunak berlangsung serentak; yang ada adalah urutan spasial aliran dan driving force temperatur lokal. Sisi tekanan tinggi dan rendah adalah dua bagian dari loop yang dipisahkan kompresor dan perangkat ekspansi, bukan dua refrigeran berbeda. Pada HX utama satu refrigeran dapat melepas panas sebelum ekspansi dan menyerap panas sesudah ekspansi.

**Anchor:** B100 h.5, h.9–11; S s.2; R model MFC dan flowsheet; M bab teori LNG.  
**Batas inferensi:** konfigurasi konseptual X1 dalam dokumen historis tidak membuktikan model v10 memiliki turbine expander, konfigurasi cabang lengkap, atau detail aktual yang sama. Jangan memakai diagram ini sebagai P&ID as-built.

### E02 [D] — J. B. Jensen & S. Skogestad (2006), *Optimal operation of a mixed fluid cascade LNG plant*, Computer Aided Chemical Engineering 21, 1569–1574

[DOI](https://doi.org/10.1016/S1570-7946(06)80271-3) · [PDF penulis](https://skoge.folk.ntnu.no/publications/2006/jensen_pse06_lng/1455.pdf) · [Fig. 1, PDF h.2](https://skoge.folk.ntnu.no/publications/2006/jensen_pse06_lng/1455.pdf#page=2)

- **Fig. 1, h.1570:** flowsheet sederhana MFC: PRE dua tahap, LIQ dan SUB; NG1A–NG3 sebagai HX utama. Asumsi studi meliputi LNG 55,1 bar pada −155 °C, refrigeran N₂/C₁/C₂/C₃, superheat 10 °C, outlet seawater cooler 11 °C, efisiensi kompresor isentropik 90%, EOS SRK dan pressure drop yang ditentukan.
- **§3, h.1571:** 26 variabel; 12 active constraints; satu derajat kebebasan terkait feed; 13 tersisa, sembilan terkait komposisi tidak dipakai untuk operasi, sehingga empat DOF operasi. Kalimat pencarian: “we will not consider manipulating refrigerant composition in operation”.
- **§4, Fig. 2 dan Table 1:** hasil optimasi steady-state dan profil temperatur. Pakai untuk membandingkan tren/struktur, bukan menyamakan output numerik model kita tanpa penyamaan asumsi.
- **Kesimpulan, h.1574:** empat DOF operasi perlu dipakai secara optimal; pemilihan CV merupakan pekerjaan lanjutan.

**Anchor:** B100 [6], h.9–11 & h.25 Tabel A2; B200 [1]; B300 h.6; S s.42; R MODEL-REPORT dan WS1.  
**Batas:** paper adalah model MFC berbasis teknologi Statoil–Linde, bukan data operasi Hammerfest. Tim v10 memakai Peng–Robinson/CasADi/IPOPT, dengan model dan batas berbeda. Angka DOF tim 16−12=4 pada kondisi nominal tidak otomatis berarti representasi identik dengan paper. −155 °C di outlet bertekanan tinggi tidak bertentangan dengan LNG sekitar −162 °C pada tekanan atmosfer; harus menyebut state dan tekanan.

### E14 [D] — Properti fluida dan konteks industri

- [NIST Chemistry WebBook — methane](https://webbook.nist.gov/cgi/cbook.cgi?ID=C74828&Mask=4) dan [NASA, tabel properti fluida kriogenik, Table 13 PDF h.28](https://ntrs.nasa.gov/api/citations/19700006218/downloads/19700006218.pdf#page=28). Titik didih normal kira-kira propana −42, etana −89, metana −162, nitrogen −196 °C. Nilai berlaku untuk zat murni pada sekitar 1 atm, bukan campuran pada tekanan tinggi. Cari data phase change.
- [Linde Engineering — World-Scale LNG Plants](https://www.linde-engineering.com/en/products-and-services/process-plants/natural-gas-processing/world-scale-lng-plants), bagian **Process Innovation**, paragraf terakhir: untuk iklim sedang/dingin digunakan varian Arctic MFC dengan tiga campuran refrigeran sebagaimana di Hammerfest; varian standar dapat memakai propane pre-cooling. Ini sumber vendor langsung untuk nomenklatur plant.
- [Equinor — Snøhvit, Melkøya and Hammerfest LNG](https://www.equinor.com/energy/snohvit), paragraf awal: fasilitas onshore menerima gas Snøhvit, mengolahnya menjadi LNG untuk pengiriman. [Equinor — Snøhvit Future](https://www.equinor.com/energy/snohvit-future), bagian *About the development solution*: onshore compression dan elektrifikasi direncanakan; konteks perubahan pasokan energi, bukan data kendali aktual.
- [Statoil Annual Report 2001, PDF h.26](https://www.statoil.com/content/dam/statoil/documents/annual-reports/2001/statoil-annual-report-2001.pdf#page=26), bagian *Snøhvit – Opening doors to the LNG market*: teknologi bersama Linde dan Statoil; LNG sekitar −163 °C. Dokumen historis, bukan spesifikasi saat ini.

**Anchor:** B100 [1], [3], [4], h.5, 9; S s.2.  
**[I] tambahan:** Rian dkk., ECOS 2006, h.4; laporan dampak Barentshavet sørøst, PDF h.31 (lokasi dari M §12.1 L13). Air masuk pendingin sekitar kedalaman 80 m, temperatur laut dalam lebih stabil daripada permukaan. Jangan mengutip rentang permukaan B100 sebagai rentang aktual seawater cooler di Hammerfest tanpa data inlet.

### E15 [I] — Termodinamika dasar dan praktik pengendalian aliran

- Buku Moran et al., *Fundamentals of Engineering Thermodynamics*, bab vapor-compression refrigeration dan kompresor (locator topik; edisi/nomor halaman belum ditetapkan). Persamaan pembelajaran gas ideal: untuk k, cp, efisiensi dan rasio tekanan tetap, kerja spesifik kompresi ~ cp T₁ [(P₂/P₁)^((k−1)/k)−1]/η. Jika T₁ naik dengan kondisi lain tetap, kerja spesifik naik. Jika suction pressure turun untuk discharge yang sama, rasio naik. Untuk MFC campuran real-fluid gunakan entalpi/EOS, bukan persamaan ini sebagai model validasi. Daya = laju massa × kerja spesifik; tekanan akhir tetap penting bagi kondensasi dan batas alat.
- Joule–Thomson throttling: h_in ≈ h_out untuk valve adiabatik tanpa shaft work. Turun tekanan dapat menyebabkan sebagian cairan flash menjadi uap dan suhu turun; **jangan mengatakan valve selalu mengubah uap menjadi cair.** Pendingin air laut dan HX sisi tinggi melakukan pelepasan kalor, valve melakukan ekspansi. Pure refrigerant pada tekanan tetap mengembun pada suhu hampir tetap, campuran zeotropik memiliki bubble/dew point dan temperature glide; ini membantu mencocokkan kurva NG. Kandungan ringan digunakan untuk tahap lebih dingin, tetapi komposisi tidak bisa ditentukan hanya dari titik didih normal.
- [ISA, Chapter 7 Control, PDF h.17](https://www.isa.org/getmedia/e122051e-8c8c-48be-97ef-5d344c585771/Chapter7_Control#page=17): rujukan tabel/konsep flow dan ratio; **FF pada dokumen proyek adalah tag** FF-1/2/3, didefinisikan sebagai kendali rasio aliran make-up pada B300 h.5; jangan mengarang ekspansi akronim. Feedforward adalah konsep umum yang berbeda dari penamaan tag.

**Anchor:** B300 h.5 daftar singkatan; h.6, h.8 M3.7; R WS1; S s.32. 

## 3. SOC dan optimasi: dasar teori, bukan sekadar scheduling

### E03 [D] — S. Skogestad (2000), *Plantwide control: The search for the self-optimizing control structure*, Journal of Process Control 10, 487–507

[DOI](https://doi.org/10.1016/S0959-1524(00)00023-8)

- **Abstrak:** inti SOC adalah “acceptable loss with constant setpoint values for the controlled variables”.
- **Fig. 1:** hierarki pengendalian; tujuan ekonomi diterjemahkan menjadi target yang dapat ditangani regulatory control.
- **Fig. 2–3:** ilustrasi loss karena menjaga CV konstan ketika disturbance menggeser optimum; bentuk optimum dan implementasi memengaruhi besarnya loss.
- **h.488, 493, 496** (locator M §12.1 L3): motivasi menghindari optimasi dinamik penuh online, pemilihan CV, implementation error.

**Jawaban:** J*(d) = minimum biaya feasible untuk gangguan d. L = J aktual − J*(d). Pada plant yang sama, bandingkan dua controller dengan gangguan dan constraint sama; optimum pada 6 °C bukan baseline yang adil untuk menilai kinerja di 9 °C. Setelan meliputi target CV, batas aktif, serta target loop yang dihasilkan dari desain kontrol, bukan semata satu angka temperatur. SOC mempertahankan CV yang sensitif terhadap keputusan yang salah tetapi relatif tidak sensitif terhadap perubahan optimum akibat gangguan; CV dapat berupa gabungan pengukuran. Penjadwalan setpoint memilih target berdasarkan variabel scheduling; SOC menentukan apa yang dijaga sehingga target dapat tetap secara lokal. Keduanya dapat dikombinasi ketika berpindah region.

**Anchor:** B100 h.16–18 Fig. 2–4, Tabel 6–7; h.25 Tabel A2; B300 h.6; S s.5, 32, 42.  
**Batas:** SOC bukan jaminan optimal global, stabil dinamik, atau aman untuk semua gangguan. Bukti angka biaya 18.220→18.832 USD/jam ialah hasil model tim, bukan hasil paper atau penghematan kilang aktual.

### E04 [D] — V. Alstad, S. Skogestad & E. S. Hori (2009), *Optimal measurement combinations as controlled variables*, JPC 19, 138–148

[Artikel penerbit](https://www.sciencedirect.com/science/article/abs/pii/S0959152408000073) · [PDF penulis](https://skoge.folk.ntnu.no/publications/2009/alstad_extended_nullspace_jpc/JJPC852.pdf)

**Locator:** abstrak dan bagian metode nullspace/exact local method; cari notasi c=Hy, gain G dan implementation error. Pada pendekatan lokal tanpa error implementasi, kondisi nullspace H F≈0 menggunakan sensitivitas pengukuran optimal terhadap gangguan, sedangkan H G_y harus memiliki rank yang diperlukan agar DOF dapat dikendalikan. Metode exact local memperhitungkan disturbance dan measurement error; meminimalkan local loss. Jumlah pengukuran memengaruhi kemungkinan solusi dan kualitasnya.

**Anchor:** B100 [12], h.16, h.25; B300 [3], h.6 dan konfigurasi M3; S s.32, 42; R control.py / soc_robust.py / soc_region.py.  
**Batas:** H, scaling, F, rank/conditioning dan data noise tim harus diverifikasi pada model kita sendiri. Tidak otomatis memperoleh loss nol hanya dengan 17 kandidat atau mempunyai empat CV. H juga bukan empat setpoint temperatur saja.

### E05 [D] — A. Verheyleweghen & J. Jäschke (2019), *Self-optimizing control of an LNG liquefaction plant*, JPC 74, 63–75

[DOI](https://doi.org/10.1016/j.jprocont.2018.01.007)

**Locator langsung:** abstract/highlights, cascade tiga refrigeran, exact local SOC, pemilihan subset pengukuran dan pembandingan strategi kendali. Ini bukti pendekatan SOC pernah diteliti pada LNG bertingkat; bukan bukti HIL kita.
**[I] Locator lebih presisi dari M §12.1 L4:** naskah pracetak Februari 2018 PDF h.20 memasukkan noise 1 °C; PDF h.22 dan 24 mencatat perbandingan mean loss 1.710,4 kW (kendali suhu biasa), 781,3 kW (dua pengukuran), 3,438 kW (delapan pengukuran). Periksa ulang angka/asumsi pada versi PDF sebelum mengutip. Versi jurnal dan pracetak berbeda penomoran halaman.

**Anchor:** B100 [10], h.10–11 Tabel 1; B200 [2]; S s.2, 6, 7, 55.  
**Batas:** studi itu menggunakan refrigeran murni dan simulasi termasuk noise yang diasumsikan. Tidak bisa dikatakan seluruh studi terdahulu hanya ideal tanpa noise, tidak bisa diklaim angka loss tersebut berlaku pada model MFC tim.

### E06 [D] — M. G. Jacobsen & S. Skogestad (2011), *Active Constraint Regions for Optimal Operation of Chemical Processes*, Ind. Eng. Chem. Res. 50, 11226–11236

[DOI](https://doi.org/10.1021/ie2012196) · [PDF](https://skoge.folk.ntnu.no/publications/2011/jacobsen_active-constraints-part1/ie2012196.pdf)

**Locator:** abstrak dan studi kasus reactor-separator-recycle: lima active sets akibat perubahan feed dan biaya energi. Region mengelompokkan kondisi dengan kumpulan batas aktif sama; jika active set berubah, DOF bebas dan kandidat CV dapat berubah.

**Anchor:** B200 S16/S17 h.8; B300 [4] h.6, h.9; S s.32, 42; R region model v10.  
**Batas:** R1 (empat CV) dan R2 (tiga CV) merupakan hasil model tim, bukan region yang ditetapkan paper untuk Hammerfest. Batas region dan switching/hysteresis harus diuji; constraint violation atau titik infeasible jangan ditutupi dengan rata-rata loss.

### E13 [D] — R. Dirza & S. Skogestad (2024), *Primal–dual feedback-optimizing control with override for real-time optimization*, JPC 138, 103208

[Artikel penerbit](https://www.sciencedirect.com/science/article/abs/pii/S0959152424000489)

**Locator:** abstrak serta pendahuluan h.1: implementasi RTO tradisional menghadapi biaya pembangunan/pemeliharaan model, keterbatasan perhitungan online pada PLC; paper mengusulkan optimasi berbasis feedback dan override.

**Anchor:** B100 [24], h.17 Fig. 4, h.18 Tabel 7; S s.5.  
**Batas:** feedback RTO bukan selalu solver NLP online konvensional. Paper tidak menyatakan SOC selalu lebih baik. AHP tim membandingkan setpoint scheduling, SOC, feedback RTO: 0,243; 0,403; 0,353. Ini keputusan desain dengan bobot dan kebutuhan tim, bukan ranking universal. MPC belum dibandingkan terpisah dalam matriks. Persetujuan Pak Risvan mendukung relevansi pengguna, bukan pembuktian optimalitas metode.

## 4. Komposisi refrigeran, make-up dan ratio control

### E10 [I] — Jensen (2008), disertasi NTNU

Locator dari M L11: h.3 membahas struktur SOC MFC sebagai pekerjaan terbuka; h.144 membahas perubahan komposisi pada skala waktu lebih panjang menggunakan make-up system. [Salinan yang terindeks](https://www.scribd.com/document/722725394/jensen-phdthesis-2008). Lampiran A memuat kembali kajian MFC E02; cek versi resmi sebelum mengutip h.144.

### E11 [I/D] — Xu et al., komposisi terhadap working conditions

- [I] X. Xu, J. Liu, C. Jiang & L. Cao (2013), *The correlation between mixed refrigerant composition and ambient conditions in the PRICO LNG process*, Applied Energy 102, 1127–1136. B100 [13]. Locator judul/abstrak; cek grafik korelasi pada full text.
- [D, abstrak] X. Xu, J. Liu, L. Cao & W. Pang (2014), *Automatically varying the composition of a mixed refrigerant solution for single mixed refrigerant LNG process at changing working conditions*, Energy 64, 931–941. [Artikel](https://www.sciencedirect.com/science/article/abs/pii/S036054421300892X). Abstrak menjelaskan variasi komposisi melalui aliran refrigeran terpisah ketika kondisi operasi berubah.

### E12 [I] — E. Nemov (2018), *Optimal control of mixed refrigerant composition at Sakhalin LNG plant*, Gas Processing & LNG, 1 Okt 2018

Rujukan B100 [15] (bibliografi; artikel penuh belum terverifikasi pada audit). Bukti industri yang patut dibaca tentang manajemen komposisi, bukan bukti Hammerfest memakai ratio controller yang sama. Cari judul tepat; jangan kutip hasil numerik sampai artikel ditemukan.

**Apa yang didukung E02, E10–E12:** studi MFC terdahulu membekukan komposisi saat operasi; terdapat penelitian/praktik lain yang mengubah komposisi saat kondisi berubah. Ini membuat perluasan komposisi layak diteliti, dengan neraca massa, inventory, mixing time dan aktuator yang realistis. Studi PRICO/SMR berbeda dari MFC.

**Anchor internal [T]:**
- B100 h.5, h.10–11, h.16: motivasi optimasi komposisi; manfaat 2,22% adalah optimasi pada *model awal tim*.
- B300 h.5 (FF-1/2/3); h.6–8 M3.7; h.10; h.17 Lampiran C: AO2 adalah perintah bukaan valve rasio FF-1 (0–100% dipetakan 0–3 V, 1 Hz), D2 membawa perintah lain termasuk FF-2/FF-3. S s.32 (DFD), s.35 (antarmuka), s.42.
- R WS1 §2.1, tabel hasil: Case A (FF-1/2/3 saja, hold) optimum tidak mengubah komposisi; Case A + vent menghasilkan penurunan biaya 33,56 USD/jam relatif terhadap v10; Case B hold (menambah sumber C2, C3, N2 yang berstatus [ASUMSI]) menurunkan biaya 163,25 USD/jam; Case B steady menurunkan 31,26 USD/jam. Angka 163,25 adalah selisih biaya, bukan laju atau komposisi make-up. §3: analisis perluasan DOF slow/fast **bersyarat**, bukan bukti aktual hardware. Konfigurasi release awal tidak otomatis menjadi implementasi seluruh komposisi SOC.

**Jawaban sidang:** ratio control mengatur perbandingan aliran make-up agar komposisi yang dituju dapat didekati; bukan rasio tekanan kompresor. Loop SOC ekonomi relatif lambat menghasilkan action/target; make-up mengubah inventory/komposisi pada waktu yang lebih panjang. Flow ratio, laju make-up total, pelepasan inventori, pengukuran komposisi, kapasitas valve dan hubungan dengan equilibrium harus dibedakan. Satu ratio tidak menentukan seluruh fraksi mol independen. Tiga tag FF tidak membuktikan tiga perangkat valve fisik atau tiga loop komposisi tervalidasi. 

**Batas inferensi:** jangan menyatakan novelty universal “belum pernah ada kontrol komposisi.” Klaim yang aman adalah perluasan yang dipertimbangkan pada pendekatan MFC proyek, diuji pada alat HIL dengan scope yang disepakati. Persetujuan tingkat simplifikasi oleh Pak Risvan berdasarkan keterangan user bukan validasi numerik terhadap plant.

## 5. Apa yang kita uji secara fisik? Mengapa HIL berguna?

### E07 [D] — Fakir, Brunini & Godoy (2014), *Hardware in the Loop Simulation for Industrial Process Control*

[PDF paper Emerson/UNESP](https://www.emersonautomationexperts.com/wp-content/uploads/2014/11/Hardware-in-the-Loop-Simulation-for-Industrial-Process-Control.pdf)

**Locator:** §1, pembahasan RCP, SIL, HIL; kalimat “a physical controller is connected to a virtual plant executed on a real-time simulator”. Contoh proses tangki virtual dihubungkan ke pengendali industri nyata.
**Anchor:** B100 h.5, h.13 P5, h.19 Fig. 5; B200 h.6–7, h.14 App D; B300 h.6–8 Fig. 1–2, h.9 Fig. 4–5; S s.6–7, 12–17, 55, 63.  
**Batas:** bench menguji pengendali dan antarmuka fisik terhadap proses virtual; tidak menguji transfer kalor fisik, bahan cryogenic, instrumentasi lapangan sesungguhnya atau perilaku compressor aktual. Representativeness bergantung pada model **dan** interface test; hardware bukan peningkatan fidelity termodinamik.

### E08 [D] — Dirza et al. (2022), Control Engineering Practice 126, 105253

[Artikel](https://www.sciencedirect.com/science/article/pii/S0967066122001216) · [PDF penulis](https://folk.ntnu.no/skoge/publications/2022/dirza_cep_experimental/dirza_primal-dual-rto_experimental-rig_cep_2022.pdf)

**Locator:** §3.1, Fig. 2, experimental rig; rig menggunakan “water and air as working fluids instead of oil and gas”. §3.3 merupakan rujukan tuning (locator dari M L10).  
**Anchor:** B100 [25] h.17; B200 App D; S s.55.  
**Batas:** ini rig fluida fisik, **bukan** HIL MFC dan bukan validasi alat kita. Analogi yang sah: eksperimen dapat berguna meski aspek keterwakilan dibatasi dengan tujuan uji yang spesifik.

### E16 [D] — NASA Technology Readiness Levels

[NASA TRL](https://esto.nasa.gov/trl/). Buka tabel/definisi TRL 4: komponen/breadboard divalidasi di lingkungan laboratorium; TRL 7: demonstrasi prototipe sistem di lingkungan operasional.
**Anchor:** B200 h.14 App D, sasaran TRL 4; S s.7, 55, 63.  
**Batas:** TRL 4 adalah target validasi, bukan status telah tercapai. TRL 7 tidak dapat dijanjikan hanya karena model makin lengkap atau riset dilakukan untuk pengguna Equinor. Penilaian TRL harus mengacu pada bukti dan definisi yang organisasi gunakan.

### Skenario penggunaan untuk Pak Risvan [T, usulan pengujian, bukan hasil]

Pak Risvan ingin menilai apakah struktur SOC untuk MFC masih bekerja setelah pengukuran tidak ideal dan timing dibatasi. Sebelum menyentuh operasi kilang:

1. Muat model plant dan kondisi awal identik pada simulator real-time (Jetson). Controller ESP32 membaca y dan mengirim u melalui antarmuka fisik.
2. Jalankan baseline ideal dengan setpoint/controller yang sama; catat J, batas proses, LNG temperature, timing.
3. Ulangi disturbance seawater/feed dalam kondisi komunikasi/ADC nyata; injeksi bias/offset, noise, delay atau fault terukur. Misalnya rentang temperatur 20 K, bias −2,5% full scale = −0,5 K; pada 0–3 V = −75 mV (ilustrasi desain, bukan fault yang sudah diukur).
4. Bandingkan performa baseline dengan hardware/fault, aktifkan pembatas, fallback/manual, cek recovery. Catat loss terhadap optimum model pada gangguan yang sama serta constraint violations, latency, jitter, dan kejadian switching.
5. Simpan rekaman u/y, kondisi awal, parameter, fault dan timestamp agar dapat direproduksi. Perbaiki konfigurasi, ulang uji sebelum studi lebih lanjut.

Nilai untuk pengguna: mengidentifikasi failure mode implementasi, menentukan kebutuhan sensing/actuation dan timing, menguji strategi recovery, membandingkan versi controller secara repeatable **tanpa mengganggu kilang**. Bukan sertifikasi plant. Jika model nanti diperbaiki, fungsi bench tetap sama, tetapi runtime dan I/O compatibility harus diuji ulang.

## 6. Mengapa PI, sampling dan hardware tertentu?

### E09 [D] — S. Skogestad (2003), *Simple analytic rules for model reduction and PID controller tuning*, JPC 13, 291–309

[DOI](https://doi.org/10.1016/S0959-1524(02)00062-8) · [PDF](https://www.nt.ntnu.no/users/skoge/publications/2003/tuningPID/finalpaper.pdf)

**Locator:** h.291 abstrak (PI untuk model orde pertama plus delay; PID untuk orde kedua); h.293, efek sampling sekitar h/2; h.296, pilihan closed-loop time constant τc=θ menurut locator M L8.  
**Anchor:** B300 [10] h.10: loop 100 ms memberi delay ekuivalen 50 ms, rancangan θ_eff = θ + 0,13 s; B200 S02/S39; S s.17.  
**Batas:** tambahan 130 ms merupakan budget proyek, bukan angka dari paper; overshoot/stabilitas masih harus dibuktikan dari model dinamik dan pengukuran hardware.

### E17 [I] — Literatur tambahan P/PI/PID (locator dari catatan pemilihan PI tim)

| Sumber | Bagian tepat | Arti dan batas |
|---|---|---|
| Grimholt & Skogestad (2018), JPC 70, 36–46, [DOI](https://doi.org/10.1016/j.jprocont.2018.06.011), [PDF h.9](https://skoge.folk.ntnu.no/publications/2018/grimholt-skogestad-jpc-2018-Optimal-PI-and-PID-control-of-first-order-plus-delay-processes/grimholt-jpc-pid-2018.pdf#page=9) | h.44 §6.1 Eq.22, Fig.11 | tradeoff derivative, high-frequency input usage/noise; cek asumsi filter dan tunings sebelum mengutip angka. |
| Cekdin, Juniar & Fadilah (2022), Przegląd Elektrotechniczny 98(10), 67–71, [PDF h.5](https://archiwum.pe.org.pl/articles/2022/10/12.pdf#page=5) | h.71 Fig.7–9, kesimpulan | P dapat menyisakan offset; PI vs PID bergantung pada plant/tuning. |
| Vasickaninova et al. (2021), Chemical Engineering Transactions 88, 529–534, [PDF h.4](https://www.cetjournal.it/cet/21/88/088.pdf#page=4) | h.532 Table 2, Fig.5 | studi cooling water: tradeoff energi vs tracking error, bukan pembuktian PI terbaik untuk MFC. |
| Skogestad & Postlethwaite, *Multivariable Feedback Control*, ed.2 | h.183 delay membatasi bandwidth; h.393 loss gangguan/implementation error | Pendukung E03/E09, bukan pengganti stabilitas loop tim. |

**Anchor:** B300 [9], [10], h.6, h.10; R loops.py/dynamics.json; S s.17. Lima PI desain menjaga superheat, bukan semuanya pengendali SOC ekonomi. Strategi P/PI/PID perlu dinilai berdasarkan tracking, sensitivitas noise, saturasi dan bandwidth.

### E18 — Datasheet vendor dan batas klaim komponen

| Sumber vendor | Locator | Apa yang bisa didukung | Anchor |
|---|---|---|---|
| [TI ADS111x SBAS444E](https://www.ti.com/lit/ds/sbas444e/sbas444e.pdf) [D] | Electrical characteristics, h.5; data rate | ADC 16 bit, 8–860 SPS, input characteristics. Resolusi bukan akurasi ujung-ke-ujung. | B300 [14], h.10, h.13 App B; B200 S07–08 |
| [Microchip MCP4725 DS22039D](https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/DataSheets/22039d.pdf) [D/I: produk diperiksa, tabel revisi perlu dicek] | §4, electrical specs: gain, offset, INL/DNL; 12 bit | Error budget DAC perlu kalibrasi. Nilai datasheet bukan hasil ukur PCB. | B300 [15], h.13 App B; s.62 |
| [TI LMV358](https://www.ti.com/lit/ds/symlink/lmv358.pdf) [I] | h.6–7 electrical characteristics, common-mode input range pada tegangan suplai yang disebut | Buffer tidak otomatis rail-to-rail input. Cek headroom pada 3,3 V; jangan generalisasi spesifikasi 5 V. | B300 h.10, h.13; PoC |
| [Microchip MCP6002](https://www.microchip.com/en-us/product/mcp6002) [I] | Product overview dan electrical specifications | RRIO alternatif untuk evaluasi; bukan keputusan BOM yang otomatis berlaku. | PoC / B400 jika diperlukan |
| [Espressif ESP32 Series Datasheet](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf) [I] | §4.9 Tabel 4-3, 4-4, 4-6; Tabel 5-4 sesuai revisi yang dirujuk | Batas GPIO, nilai listrik dan timing. Kemampuan CPU tidak membuktikan deadline software. | B300 [13], h.5, h.10 |
| [NVIDIA Jetson Orin Nano Developer Kit User Guide](https://developer.nvidia.com/embedded/learn/jetson-orin-nano-devkit-user-guide/index.html) [I] | Power modes; kit specifications; pastikan mode yang dipakai | 7–25 W pada referensi kit B300; performa tergantung mode dan beban. | B300 [12], h.4, h.10, h.13; s.12 |
| Emerson Rosemount 3051 data sheet 00813-0105-4001 [I] | Reference accuracy, konfigurasi/jenis transmitter tertentu | Contoh skala akurasi transmitter industri. Bukan bukti akurasi sensor kriogenik semua jenis. | B200 [13], S37/S38 dan App B |

**Batas:** 3,24 mV (0,11% range), 11,1 ms dan 26 W pada B300 merupakan estimasi rancangan; lakukan pengukuran ujung-ke-ujung. Bukan hasil B500. Target plant Δt 50 ms dan kontrol PI 100 ms, SOC 1 s masih bergantung hasil PoC. Peningkatan fidelity model tidak pasti muat Jetson; ukur worst-case runtime, jitter, memori dan deadline sebelum menerima versi model baru. 

### E19 [I] — J. Lienig & H. Brümmer (2017), *Fundamentals of Electronic Systems Design*

[Springer DOI](https://doi.org/10.1007/978-3-319-55840-5). Locator dari M L9: h.120 patokan disipasi termal enclosure; h.151 single-point ground; h.155 twisted pair mengurangi pickup magnetik. B300 [16], h.10, h.13 thermal/electrical budget. Patokan bukan pengukuran suhu casing atau hasil uji EMC.  
IEC 61140:2016, IEC 60364-4-41, IEC 60529 [I] = rujukan prinsip keselamatan listrik/enclosure; cek edisi dan klausul resmi. Jangan klaim kepatuhan/sertifikasi hanya karena tegangan rendah atau casing.

## 7. Mengapa B100, B200, B300 dan desain produk sah?

### E20 [I] — G. E. Dieter & L. C. Schmidt, *Engineering Design*, ed.4, 2009

Locator dari M §12.1 L1: h.13 proses desain iteratif; h.283 AHP; h.292 sensitivity of selection; h.371–372 proof of concept yang menguji fungsi tanpa harus menyerupai produk final; h.412 prototipe fisik untuk perilaku sulit dimodelkan; h.891 break-even dalam ketidakpastian.  
**Anchor:** B100 h.18 Tabel 7, h.28 AHP; B300 h.7 Tabel 1–2; S s.5, 6, 10. AHP dan sensitivity check merupakan metode keputusan yang sah; bobot, skor, eliminasi dan kebutuhan tetap perlu dipertanggungjawabkan.

### E21 [I] — Ford & Coulston, *Design for Electrical and Computer Engineers* (2024)

Locator dari M L2: h.33–34 spesifikasi abstrak, dapat diverifikasi, tidak ambigu, traceable dan realistis; h.122 stub untuk mengganti bagian sistem yang belum tersedia/berisiko.  
**Anchor:** B200 h.6 Tabel 1, h.8–9 spesifikasi, h.10–11 Lampiran A, h.14 Lampiran D/E; B300 h.6–9 arsitektur/pembagian fungsi; S s.6, 9, 10, 12. Stub bukan justifikasi bahwa model sudah akurat; ia memungkinkan pengujian bagian lain sambil menunggu plant atau perangkat.

### E22 [I] — Pedoman Capstone Prodi Teknik Elektro ITB 2026, dan materi pengajaran PPA02/PPA03

Ini dokumen akademik eksternal terhadap karya tim, bukan paper industri. B100 [7], B300 [1]/[5], M serta S s.63 merujuk pedoman Okt. 2026: §3.3.1, §5.4, h.10 validasi ahli, dan contoh pengguna peneliti. PPA02 s.35 dan PPA03 metode pemilihan konsep. Dokumen asli belum dibuka ulang di audit ini; pastikan redaksi dan versi dari LMS/pedoman resmi.  
**Anchor:** S s.63; B100 h.5; B200 h.14 App D; B300 h.4. Produk fisik yang diuji dengan plant virtual berbeda dari solusi perangkat lunak PC-only. Persetujuan dosen/pengguna adalah bukti scope/needs, bukan pengganti uji teknis.

## 8. Traceability praktis: pertanyaan dosen → sumber → lokasi proyek

| Pertanyaan | Eksternal | Internal yang dibuka saat menjawab | Klaim yang aman |
|---|---|---|---|
| Apa plant yang dimodelkan? Mengapa tidak langsung bernama Hammerfest? | E01, E02, E14 | B100 h.5, 9–11; S s.42 | Model MFC LNG terinspirasi konfigurasi Hammerfest/Statoil–Linde, disederhanakan sesuai tujuan kontrol. Bukan digital twin tervalidasi. |
| Mengapa LR/SR butuh pendinginan tambahan sebelum ekspansi? | E01 Fig. E1A–E3, E02 Fig.1 | Model flowsheet, B100 h.9–11 | Sisi tinggi melepas kalor ke refrigeran sisi dingin, kemudian ekspansi; sisi rendah menyerap kalor. |
| Apa sebenarnya biaya terbaik? | E03 Fig.2–3 | B100 h.16–18; S s.42 | J*(d), biaya optimal feasible pada kondisi d. Loss berbeda dari kenaikan biaya optimum antar-d. |
| Kenapa SOC bukan scheduling sederhana? | E03, E04, E05, E13 | B100 h.16–18 Tabel 7; S s.5 | Controlled measurement combinations, offline optimization, active-region logic; AHP scoped comparison. |
| Kenapa R1/R2 dan 4/3 CV? | E02, E06 | B300 h.6; S s.32, 42 | Jumlah CV bebas terkait active constraints dalam model kita, bukan konstanta universal. |
| Komposisi sudah diperhitungkan atau belum? | E02, E10–E12 | B100 h.5/10/16; B300 h.6/8/17; WS1 | Penelitian komposisi dan interface ratio ada; realisasi/validasi loop komposisi lengkap belum dibuktikan. |
| Kenapa hanya hardware controller, bukan mini-plant? | E07–E08, E16, E20–E22 | B100 h.13 P5, h.19 Fig.5; B200 App D; B300 h.6–8; S s.7/55/63 | HIL memakai controller fisik dan plant virtual; fokus implementasi, bukan fenomena LNG fisik. |
| Apa kegunaan nyata alat untuk Risvan? | E07, E08 | B200 h.10–11 App A; B300 h.9/10/17; S s.16/17/55 | Repeatable closed-loop testing, injeksi fault, latency, mode/recovery, loss model. |
| Apakah PI dan periode cukup? | E09, E17 | B300 h.10; S s.17 | Rasional tuning dan budget, kemudian uji empiris setiap loop. |
| Kenapa ESP32/Jetson, ADC/DAC eksternal? | E18–E19 | B300 h.7 Tabel 1–2, h.10/13/17; S s.12/16/62 | Kelayakan rancangan dibanding batas; belum benchmark end-to-end. |
| Bagaimana B100 terhubung ke B200 ke B300? | E20–E22 | B100 h.14 Tabel 4; B200 h.6 Tabel 1, h.14 App E; B300 h.6–9; S s.6/9/12 | Problem → needs → measurable specs/test → architecture/modules → B400/B500. |

## 9. Register angka proyek: jangan dicampur dengan ground truth eksternal [T]

| Angka/status | Anchor internal | Cara membela |
|---|---|---|
| J* nominal sekitar 18.219,95 USD/jam; 139,52 MW | R MODEL-REPORT/v10; S s.42 | Hasil optimasi dengan asumsi biaya bahan bakar/CO₂ dan batas yang dipilih. Bukan tag operasi real. |
| 6→9 °C: biaya terbaik 18.220→18.832 USD/jam (sekitar 3,4%) | M contoh seawater, R hasil optimasi | Pergeseran optimum model; loss karena setelan lama harus dihitung terhadap J* 9 °C. Bukan bukti seawater Hammerfest berubah persis 6–9°C. |
| 16 keputusan, 12 batas aktif, 4 DOF nominal; 17 kandidat pengukuran | R MODEL-REPORT; S s.42 | Definisi/active set model tim. Bandingkan hitungan paper E02 secara terpisah. |
| 20 titik region R1, 3 R2; 10 dari 33 titik infeasible | R hasil region v10 | Laporkan secara terbuka; jangan menyebut seluruh grid feasible atau switching sudah tervalidasi. |
| AHP 0,403/0,353/0,243 | B100 h.5 dan h.18 Tabel 7; S s.5 | Skor keputusan tim, bukan efektivitas lapangan. |
| S01 waktu hitung model ≤10% Δt; S03 jitter p99 ≤10 ms; S39 ≤50 ms; S05 ≤100 ms; S06 ≤300 ms | B200 h.8–9, App A | Tetapkan timestamp awal/akhir, sampling, metode injeksi, dan definisi fail-safe. Khusus failure test, estimasi broken-wire sekitar 1,8 s perlu rekonsiliasi dengan S06; jangan klaim lulus. |
| S07 dan S26 ≤1% rentang; S14 ≤15% overshoot pada step 5% rentang | B200 App A/B; B300 h.13 | Uji rantai sinyal/loop secara kuantitatif, error terhadap range bukan reading. |
| S37 error steady-state CV/MV vs v10 ≤5% rentang, S38 konstanta waktu vs acuan ±20%, S41 nol pelanggaran tanpa injeksi gangguan sinyal | B200 spesifikasi dan prosedur uji | S37–38 adalah kesesuaian model real-time terhadap acuan, bukan terhadap plant aktual; S41 tidak menyatakan nol violation di semua kondisi injeksi. |
| Anggaran 1.247.500 rupiah; estimasi 26 W; estimasi 3,24 mV, 11,1 ms | B300 h.4, h.10/13; S s.18/62 | Rancangan, belum pengukuran hasil. |
| AO2 FF-1; D2 FF-2/3 | B300 App C h.17; S s.32/35 | Bukti interconnection yang dirancang; bukan bukti tiga valve atau analyzer industri dikendalikan. |

## 10. Celah yang harus diakui dan pekerjaan sesudah seminar

1. **Fidelity model:** sebut *simplified Hammerfest-inspired MFC LNG process model* atau *model MFC LNG berbasis konfigurasi Hammerfest*. Bandingkan E01/E02 berdasarkan topology, pressure/temperature range, balances, sensitivitas, compressor/HX dynamics, inventory dan constraint. Tidak ada perhitungan persentase kesamaan plant yang sah tanpa metrik dan data plant independen.
2. **Validasi:** R [STATUS.md §2](https://github.com/sundaysiagian/830102726/blob/main/model/v10/STATUS.md) memberi benchmark E02: acuan daya paper 10,896 MW; replay state 10,551 MW (−3,17%) namun infeasible karena temperature cross −2,23 K; basis J&S 10,860 MW (−0,33%); reoptimasi batas area 10,796 MW (−0,92%); memaksa 12 batas publik 11,161 MW (+2,44%). Ini hasil replay tim, bukan data aktual. Status juga mencatat benchmark siklus dua tahap terhadap Verheyleweghen (2015), *Modelling and Simulation of a Two-Stage Refrigeration Cycle*, NTNU (COP model 1,341870 versus tesis 1,342; sumber tesis [I], judul terindeks dalam [paper terkait](https://www.sciencedirect.com/science/article/abs/pii/S240589631630502X)). Historical design/paper/simulator benchmark dapat memeriksa konsistensi dan tren; data operasi proprietary (jika diberi akses) diperlukan untuk menguji quantitative prediction. Pisahkan verification numerik, validasi plant-model, validasi HIL, dan kualifikasi penggunaan industri. Jangan klaim TRL 7.
3. **Komposisi:** tetapkan manipulasi aktual, hubungan flow ratio–mole fraction, mass balance, slow dynamics, pengukuran langsung/tidak langsung dan batas inventory; audit apakah H dihitung untuk DOF yang diperluas atau baru untuk fast SOC. Uji rancangan ratio, jangan anggap sudah sempurna.
4. **HIL:** ukur deadline worst case, error analog, jitter, kehilangan komunikasi, override/fallback, recovery, repeatability, kemudian loss dan constraint compliance. Model yang lebih berat dapat dimuat jika masih memenuhi budget komputasi atau setelah reduksi model yang divalidasi; tidak ada jaminan otomatis.
5. **Sumber belum langsung diverifikasi:** buka E10–E12, E15, E17–E22 yang bertanda [I] pada edisi yang benar. Lengkapi PDF halaman tepat untuk sitasi formal. Tidak ada dasar dari audit ini untuk mengatribusikan semua keputusan/angka kepada paper yang tidak membahasnya.

### Jawaban pembuka saat ditanya posisi TA ini

> Tujuan kami merancang alat uji HIL untuk mengevaluasi struktur kontrol operasi mendekati optimum pada model MFC LNG yang terinspirasi Hammerfest, termasuk pengaruh gangguan dan nonidealitas antarmuka serta rancangan kendali rasio make-up. Dasar prosesnya adalah literatur MFC, dasar ekonominya teori SOC, dan dasar metode uji fisiknya praktik HIL. B100 menjelaskan kebutuhan dan pilihan solusi, B200 mengubahnya menjadi spesifikasi terukur, dan B300 mendesain alat yang akan menjalani pembuktian di B400/B500. Hasil model dan estimasi desain belum merupakan validasi kilang aktual.

---

**Catatan audit:** E01/E07 adalah rujukan tambahan yang sangat relevan dan tidak harus sudah tercantum pada B100/B200/B300. Dokumen ini tidak mengubah dokumen resmi tim. Penggunaan sebagai bibliografi final memerlukan pengecekan ulang sumber bertanda [I], versi naskah, serta format sitasi ITB.
