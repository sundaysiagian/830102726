# Ground truth TA2627.01.038 — implementasi SOC, 17 pengukuran, dan dasar pembelaan seminar

**Bennaya Jonathan Raja Partogi Siagian | Seminar proposal, 4 Januari 2027**  
**Disusun 30 Desember 2026.**

## Cara memakai dokumen ini

Dokumen ini merupakan *evidence map* untuk pembelaan, bukan revisi B100/B200/B300. Sumber utama adalah publikasi ilmiah, model yang dipublikasikan, dokumen industri dan datasheet pabrikan. Kode, angka simulasi, modul belajar, dan dokumen tim hanya dipakai sebagai **anchor penerapan di TA038**, bukan bukti independen bahwa rancangan kita telah benar.

Cakupan utama adalah diskusi Prioritas 1 yang terjadi di chat ini: asal-usul 17 pengukuran, metode pemilihan H, pengukuran yang berada di luar H, R1/R2, serta hubungannya dengan kanal HIL. Sumber tambahan yang sangat relevan untuk mempertahankan bagian tersebut (DOF, PI, instrumentasi, dan komposisi) dipisahkan secara eksplisit. Ini bukan inventaris semua referensi dari seluruh percakapan lain yang tidak tersedia secara verbatim.

**Kode status bukti:**
- **LITERATUR:** mendukung prinsip/metode, tidak otomatis mendukung angka model tim.
- **HASIL MODEL:** perhitungan atau simulasi internal, bukan pengukuran kilang/hardware.
- **KEPUTUSAN DESAIN:** pilihan tim, tidak otomatis merupakan standar industri.
- **ASUMSI/BELUM VALIDASI:** masih perlu data, uji, atau justifikasi.
- **KONFIRMASI TERBATAS:** bukti eksternal yang dapat dibaca berupa abstrak atau bagian tertentu, tidak mengklaim membaca tabel yang belum dapat diakses.

**Dokumen acuan TA:** [B100 rev. 002](https://github.com/sundaysiagian/830102726/blob/main/submissions/b100-002.pdf), [B200 rev. 003](https://github.com/sundaysiagian/830102726/blob/main/defense/submitted/B200-TA2627.01.038-003.pdf), [B300 rev. 002](https://github.com/sundaysiagian/830102726/blob/main/defense/submitted/B300-TA2627.01.038-002.pdf), [slide seminar 63 halaman](https://github.com/sundaysiagian/830102726/blob/main/submissions/TA262701038_Seminar.pdf), [PowerPoint](https://github.com/sundaysiagian/830102726/blob/main/submissions/TA262701038_Seminar.pptx), dan [START-HERE](https://github.com/sundaysiagian/830102726/blob/main/defense/START-HERE.md). Nomor halaman/slide di bawah diperiksa melalui salinan teks dokumen final di repo; gambar asli dirujuk berdasarkan caption dan nomor, bukan inspeksi visual PDF. Gunakan PDF final jika susunan tabel pada salinan teks bergeser.

---

# 1. Sumber inti: yang harus dapat dijelaskan saat seminar

## E01 — Skogestad (2000): pemilihan CV yang sistematis, bukan angka 17

**Publikasi:** S. Skogestad, “Plantwide control: the search for the self-optimizing control structure,” *Journal of Process Control*, 10(5), 487–507, 2000.  
[DOI: 10.1016/S0959-1524(00)00023-8](https://doi.org/10.1016/S0959-1524(00)00023-8) | [PDF penulis](https://skoge.folk.ntnu.no/publications/2000/self1/self1.pdf)

**Buka:**
- Abstrak, h. 487: tujuan pemilihan CV adalah memperoleh operasi ekonomis yang mendekati optimum dengan setpoint konstan.
- Gambar 1 dan pendahuluan: hierarki optimasi, supervisory, dan regulatory control serta perbedaan skala waktunya.
- **§5.4, h. 497 (PDF halaman 11), Steps 4–6:** optimasi nominal dan gangguan, identifikasi kandidat setelah menangani active constraints, dan evaluasi loss.
- Persamaan (17) pada Step 6: (L=J(u,d)-J_{opt}(d)), dievaluasi dengan setpoint tetap dan implementation error.
- Kalimat singkat Step 5: “We normally implement the constraints that are active for all disturbances”.

**Implikasi:** Pengukuran yang optimalnya tidak berubah terlalu banyak saat gangguan, cukup sensitif terhadap MV, dan dapat dikontrol/diukur secara akurat merupakan kandidat yang masuk akal. Penting untuk melihat keseluruhan sistem, bukan hanya satu exchanger. Literatur memberikan prosedur; tidak menetapkan jumlah sensor tertentu.

**Anchor di TA038:**
- [B100 h. 10, “Dasar keilmuan”](https://github.com/sundaysiagian/830102726/blob/main/defense/text/b100.md#L378-L393): definisi cost, disturbance, constraint dan loss.
- [B100 h. 16, §2.2.2.2, Gambar 3](https://github.com/sundaysiagian/830102726/blob/main/defense/text/b100.md#L667-L681): batas aktif dahulu; sisanya dipakai untuk c=Hy.
- B100 h. 6 [11]; h. 19 Gambar 5 menjembatani optimasi offline dan perangkat kendali.
- [B300 h. 6, “Algoritma utama”](https://github.com/sundaysiagian/830102726/blob/main/defense/text/b300.md#L222-L230); slide 32 (diagram M3.2–M3.4).
- [control.py L113–164](https://github.com/sundaysiagian/830102726/blob/main/model/v10/control.py#L113-L164) mengidentifikasi kendala aktif, dimensi kebebasan lokal, sensitivitas, dan kandidat.

**Batas pembelaan:** Jangan mengutip prosedur ini untuk membuktikan 17 optimal. Jangan pula menyatakan “12 langkah dari Skogestad 2000”; prosedur §5.4 paper ini memiliki tujuh langkah. Dua belas langkah yang dipakai dalam proyek merupakan urutan kerja yang dirumuskan dalam bimbingan, bukan salinan langsung tujuh langkah tersebut.

## E02 — Alstad, Skogestad & Hori (2009): asal metode perhitungan H

**Publikasi:** V. Alstad, S. Skogestad, E. S. Hori, “Optimal measurement combinations as controlled variables,” *Journal of Process Control*, 19(1), 138–148, 2009.  
[PDF penulis](https://skoge.folk.ntnu.no/publications/2009/alstad_extended_nullspace_jpc/JJPC852.pdf) | [Halaman jurnal](https://www.sciencedirect.com/science/article/abs/pii/S0959152408000073)

**Buka:**
- Abstrak, h. 138 (PDF 1): optimasi kombinasi linear untuk mengurangi loss akibat disturbance dan measurement error.
- **§3, h. 141–142 (PDF 4–5), Theorem 1, Pers. (31):** bentuk eksplisit H untuk disturbance dan measurement error bersamaan. Ini rujukan metodologis paling langsung bagi kode v10.
- §3, pembahasan *Choice of norm*: perbedaan kriteria worst-case dan rata-rata.
- §4, *Extended nullspace method*: manfaat pengukuran ekstra untuk mengurangi pengaruh error dalam kondisi tertentu.
- §7.1, h. 146 (PDF 9), *Local method*: pendekatan bersifat lokal, bukan jaminan optimal global untuk proses nonlinear.
- Gambar 3, h. 146: contoh struktur kendali siklus refrigerasi dengan kombinasi pengukuran.
- Kesimpulan, h. 147 (PDF 10): merujuk kembali Pers. (31).

**Poin pembelaan:**
Metode menghitung kombinasi linear dengan kandidat pengukuran, sensitivitas optimal terhadap gangguan dan bobot noise yang telah ditentukan. Untuk k DOF bebas dan 17 kandidat, H berukuran k×17. Paper tidak menyatakan perlunya tepat 17 sensor, dan tidak menyelesaikan pemetaan pengendali fisik dari setiap c ke aktuator.

**Anchor:**
- B100 [12], h. 6; h. 10 dan §2.2.2.2 h. 16, Gambar 3.
- B200 [19], h. 5.
- B300 [3], h. 4; h. 6, §2.1 “Algoritma utama”; h. 8, Gambar 3 (DFD board pengendali).
- Slide 32 (M3.2, kalkulasi c=Hy setiap 1 s, R1/R2); slide 60 [12].
- [control.py L165–183](https://github.com/sundaysiagian/830102726/blob/main/model/v10/control.py#L165-L183), fungsi `designH`: A=FFᵀ+diag(noise²), kemudian H dinormalisasi sehingga HGy=I. Normalisasi baris/koordinat kode tidak harus identik dengan normalisasi Pers. (31); transformasi nonsingular pada CV tidak mengubah kebijakan setpoint apabila setpoint ikut ditransformasikan.
- [soc_region.py L49–103](https://github.com/sundaysiagian/830102726/blob/main/model/v10/soc_region.py#L49-L103): desain lokal pada titik referensi per region.
- [REPORT-handover.md L105](https://github.com/sundaysiagian/830102726/blob/main/model/v10/REPORT-handover.md#L105): laporan tim sendiri menunjuk §3 Theorem 1.

**Batas:** penerapan metodologi ilmiah pada v10 adalah klaim yang didukung; kualitas H hanya sebaik model, set disturbance, error, active set dan keterlaksanaan kontrol yang digunakan.

## E03 — Jensen & Skogestad (2006): dasar fisik proses MFC dan DOF

**Publikasi:** J. B. Jensen dan S. Skogestad, “Optimal operation of a mixed fluid cascade LNG plant,” *Computer Aided Chemical Engineering*, vol. 21, 1569–1574, 2006 (ESCAPE-16/PSE).  
[DOI: 10.1016/S1570-7946(06)80271-3](https://doi.org/10.1016/S1570-7946(06)80271-3) | [PDF penulis](https://skoge.folk.ntnu.no/publications/2006/jensen_pse06_lng/1455.pdf)

**Buka:**
- §2, h. 1569–1570, **Gambar 1 — Simplified flowsheet of the MFC process**. Tiga siklus, PRE dua tingkat, LIQ dan SUB. Empat exchanger utama NG1A, NG1B, NG2 dan NG3. Ini basis untuk memetakan Tng1–Tng4, tekanan dan aliran refrigeran; bukan P&ID aktual Hammerfest.
- §2, h. 1570: parameter model referensi antara lain LNG keluar −155 °C pada 55,1 bar, superheat 10 °C, cooling outlet 11 °C. Itu kondisi/asumsi studi, bukan batas universal setiap kilang.
- **§3.1–3.4, h. 1571:** 26 MV termasuk 5 daya kompresor, 4 bukaan katup, 4 aliran seawater, 1 aliran NG, 9 koordinat komposisi, dan 3 active charge. Setelah 12 constraint aktif, feed diperlakukan sebagai disturbance dan komposisi tetap ketika beroperasi: 4 DOF bebas.
- **§4, Gambar 2, h. 1572:** profil temperatur di empat exchanger memperlihatkan pembagian beban pendinginan.
- **Tabel 1, h. 1573:** contoh besaran optimum model referensi: tekanan, komposisi, aliran dan kerja poros. Jangan menyalin angka tersebut sebagai hasil v10 atau hasil ukur.
- **§5, Gambar 3, h. 1573:** struktur kendali yang diusulkan: superheat dikendalikan lewat choke valve, outlet LNG lewat kompresor SUB, serta empat CV tambahan. Empat kandidat berbasis pemahaman fisik: tiga temperatur NG antartahap dan tekanan menengah SUB.
- §6, h. 1574: kesimpulan empat DOF tidak termasuk perubahan komposisi selama operasi.

**Relevansi khusus untuk 17 pengukuran:** Tng1, Tng2, Tng3 dan sr.Pm mempunyai preseden sangat langsung. Berbagai tekanan dan aliran refrigeran ditunjukkan sebagai variabel proses. Temperatur kompresor adalah informasi kondisi termodinamika. Tetapi paper tidak menetapkan daftar 17 milik TA038, bahkan menyatakan pilihan kandidat berbasis physical insight masih perlu dibandingkan dengan prosedur sistematis.

**Anchor:**
- B100 h. 6 [6], [h. 10, Dasar keilmuan/Bukti awal dari model](https://github.com/sundaysiagian/830102726/blob/main/defense/text/b100.md#L388-L397), h. 16 kandidat pengukuran.
- B200 h. 4 [1]; slide 60 [11]. Slide 7 membedakan model v10 dengan produk HIL.
- [units.csv](https://github.com/sundaysiagian/830102726/blob/main/equipment/00-plant-map/units.csv) dan [interface.md L65–87](https://github.com/sundaysiagian/830102726/blob/main/model/emulator/interface.md#L65-L87).
- [soc_base_design.json](https://github.com/sundaysiagian/830102726/blob/main/model/v10/results/ws4/soc_base_design.json), `regions[].active` dan `regions[].free`: 12/4 dan 13/3 merupakan hasil model tim, dengan active set yang **berbeda** dari J&S. Jangan menyalin active set paper sebagai active set v10.

## E04 — Verheyleweghen & Jäschke (2019): preseden paling dekat dengan masalah “kenapa 17?”

**Publikasi:** A. Verheyleweghen dan J. Jäschke, “Self-optimizing control of an LNG liquefaction plant,” *Journal of Process Control*, 74, 63–75, 2019.  
[DOI: 10.1016/j.jprocont.2018.01.007](https://doi.org/10.1016/j.jprocont.2018.01.007) | [Halaman artikel](https://www.sciencedirect.com/science/article/pii/S0959152418300192) | [Salinan preprint karya penulis yang tersimpan di repo](https://github.com/sundaysiagian/830102726/blob/main/papers/verheyleweghen-jaschke-lng-soc-preprint.pdf)

**Buka:**
- *Highlights*, poin 3–4. Verbatim poin 4: “The optimal subset of n measurements is selected using a branch and bound method.”
- Abstrak/pendahuluan: studi LNG cascade, minimalisasi konsumsi energi dengan constraints, pilihan temperature control, SOC individual, kombinasi pengukuran, serta tambahan pengukuran disturbance.
- §3 model; §4 masalah operasi dan solusi nominal; §5 pembandingan struktur kendali; §6 evaluasi steady-state loss dan respons closed-loop; §7 kesimpulan. Bagian ini ditunjukkan oleh peta isi di pendahuluan; full text penerbit tidak terbuka pada penelusuran saat penyusunan. **Tidak mengklaim nomor tabel/gambar atau nilai kuantitatif paper yang belum dibuka.**

**Apa yang benar-benar mendukung TA:** penggunaan SOC pada model LNG, metode exact local, perbandingan struktur kontrol, dan perlunya memilih subset yang praktis. Disturbance yang dapat diukur juga secara prinsip bisa dimasukkan dalam CV. Maka F.ng atau temperatur air laut tidak otomatis salah bila suatu saat ditambahkan ke y.

**Anchor:**
- B100 h. 6 [10]; B200 h. 4 [2]; slide 61 [28].
- [Slide 7](https://github.com/sundaysiagian/830102726/blob/main/defense/text/slides.md#L212-L229) menghubungkan “SOC robust: 2 daerah, 17 pengukuran, matriks H [28]”. Sitasi [28] mendukung metode/konteks LNG, **bukan** angka 17 dan dua daerah yang khusus berasal dari simulasi tim.
- [control.py L175–183](https://github.com/sundaysiagian/830102726/blob/main/model/v10/control.py#L175-L183): kode memilih set pengukuran individual terbaik dari 17 kandidat, bukan menyeleksi ukuran optimal kombinasi H dari seluruh kandidat sensor.
- [WS4.md L18–25](https://github.com/sundaysiagian/830102726/blob/main/context/model-1812/WS4.md#L18-L25): benchmark noise yang diadopsi tim. Catatan itu menyebut preprint dengan halaman/tahun yang belum dikonfirmasi; jangan mengklaim semua nilai noise sebagai fakta sensor lapangan.

## E05 — Jäschke, Cao & Kariwala (2017): survey SOC dan pemilihan subset

**Publikasi:** J. Jäschke, Y. Cao, V. Kariwala, “Self-optimizing control – A survey,” *Annual Reviews in Control*, 43, 199–223, 2017.  
[DOI: 10.1016/j.arcontrol.2017.03.001](https://doi.org/10.1016/j.arcontrol.2017.03.001) | [PDF author manuscript](https://dspace.lib.cranfield.ac.uk/bitstream/1826/11735/3/Self_optimizing_control-2017.pdf)

**Buka:**
- Abstrak: pemilihan CV berdasarkan economic objective, metode brute-force/local/data-driven, dan perubahan active constraints.
- PDF halaman 20, pembahasan pemilihan jumlah pengukuran: kombinasi seluruh pengukuran sering tidak efisien untuk diterapkan; subset dapat mempertahankan performa yang mendekati kombinasi penuh.
- **PDF halaman 22, Gambar 3:** pohon branch-and-bound pemilihan 2 dari 6 pengukuran; contoh konkret cara memangkas pencarian subset. Nomor halaman PDF adalah untuk manuscript, bukan halaman terbit jurnal.
- Sumber lanjutan yang relevan: V. Kariwala dan Y. Cao, “Bidirectional branch and bound for controlled variable selection. Part II: Exact local method for self-optimizing control,” *Computers & Chemical Engineering* (2009), [halaman artikel dan abstrak](https://www.sciencedirect.com/science/article/pii/S0098135409000350). Mendukung pencarian subset berdasarkan kriteria loss exact local; bukan algoritma yang terbukti telah dipakai di v10.

**Anchor:** B100 h. 6 [23], §2.2.2.2 h. 16. Menjadi metodologi yang dapat diterapkan jika penguji meminta justifikasi lebih ketat terhadap 17, bukan klaim bahwa pemilihan tersebut sudah dikerjakan.

## E06 — Jacobsen & Skogestad (2011): mengapa H perlu berubah menurut region?

**Publikasi:** M. G. Jacobsen dan S. Skogestad, “Active Constraint Regions for Optimal Operation of Chemical Processes,” *Industrial & Engineering Chemistry Research*, 50, 2011.  
[DOI: 10.1021/ie2012196](https://doi.org/10.1021/ie2012196) | [Naskah submitted, Part I (NTNU)](https://skoge.folk.ntnu.no/publications/2011/jacobsen_active-constraints-part1/old-submitted/Reactor_submitted.pdf)

**Buka:** Abstrak versi jurnal dan naskah Part I halaman 1. Studi memetakan perubahan active set terhadap gangguan dengan gabungan pengetahuan proses dan penyelesaian problem optimasi nonlinear. Contohnya reactor–separator–recycle, bukan LNG.

**Anchor:**
- B200 h. 4 [9]; h. 8 S16 (pindah region ≤3 s), S17 (salah pindah karena noise ≤1/jam); h. 11 metode verifikasi; h. 13 alasan spesifikasi.
- B300 h. 4 [4], h. 6 §2.1; slide 60 [13]; slide 42 tabel daerah operasi; slide 32 DFD M3.2.
- [soc_region.py L49–103](https://github.com/sundaysiagian/830102726/blob/main/model/v10/soc_region.py#L49-L103) dan [WS4.md L9–21](https://github.com/sundaysiagian/830102726/blob/main/context/model-1812/WS4.md#L9-L21).
- Di v10, active set kedua menambah `RPC-LP.sr5.vV` (batas fasa SR keluar refrigerant precooler LP), DOF turun dari 4 ke 3. Itu hasil simulasi/model, bukan hasil Jacobsen pada kilang ini.

**Batas:** keberadaan dua region teridentifikasi secara offline; sinyal, ambang, hysteresis dan logika pemilihan region online belum ditetapkan secara lengkap. Paper bukan bukti S16/S17 lulus.

---

# 2. Sumber tambahan: instrumentasi, kontrol dasar, dan implementasi

Sumber E07–E12 mendukung konteks penerapan yang berhubungan dengan pembahasan ini; tidak semuanya telah dirujuk secara eksplisit pada jawaban belajar sebelumnya. Disertakan agar pembelaan lebih kuat, terutama jika penguji beralih dari daftar kandidat ke kelayakan sensor atau arsitektur.

## E07 — Skogestad (2003): penalaan PI

S. Skogestad, “Simple analytic rules for model reduction and PID controller tuning,” *Journal of Process Control*, 13(4), 291–309, 2003.  
[DOI: 10.1016/S0959-1524(02)00062-8](https://doi.org/10.1016/S0959-1524(02)00062-8) | [PDF](https://skoge.folk.ntnu.no/publications/2003/tuningPID/finalpaper.pdf)

**Buka:** abstrak (model reduction, first-/second-order plus delay), Pers. (23)–(24) untuk SIMC; §6, diskusi filter dan noise. Ini mendukung penalaan loop lokal berbasis model. Bukan alasan bahwa satu set PI sudah pasti stabil pada semua kondisi v10.

**Anchor:** B200 h.5 [11], h.13 S14/S15/S38; B300 h.4 [10], h.6 lima PI; slide 60 [14], slide 28 persyaratan overshoot/settling time; [model/v10/docs/dynamics.md §Aturan dan uji](https://github.com/sundaysiagian/830102726/blob/main/model/v10/docs/dynamics.md#L15-L36). Tuning berupa perhitungan/simulasi, belum uji closed-loop multivariabel pada ESP32.

## E08 — Emerson Rosemount 214C: ketelitian temperatur

**Rosemount 214C Temperature Sensors**, product datasheet 00813-0500-2654.  
[Datasheet resmi, PDF h. 44](https://www.emerson.com/is/content/emerson/en/measurement-instrumentation/technical/products/temperature/documents/doc-rosemount-00813-0500-2654.pdf#page=44) | [Salinan datasheet 2025](https://www.instrumart.com/assets/rosemount-214c-rtd-Datasheet.pdf#page=44)

**Buka:** tabel sensor accuracy (Table 6 menurut laporan proyek), baris −50, −100, −196 °C, dan Figure 10, *Sensor Accuracy Curve*. Pada opsi RW, tabel mencantumkan Class A ±0,25 K pada −50 °C, ±0,35 K pada −100 °C; Class B ±1,28 K pada −196 °C. Pada −196 °C Class A tidak dicantumkan.

**Anchor:** [REPORT-handover.md L100](https://github.com/sundaysiagian/830102726/blob/main/model/v10/REPORT-handover.md#L100), [WS4.md L22–25](https://github.com/sundaysiagian/830102726/blob/main/context/model-1812/WS4.md#L22-L25), B200 h.14 Tabel C1, slide 42. ±0,4 K pada T_LNG merupakan **requirement desain studi tim**, bukan angka yang dibuktikan datasheet ini pada −155 °C. Tidak ada bukti elemen, transmitter, pemasangan dan kalibrasi lapangan yang memenuhi total error tersebut.

## E09 — Emerson Rosemount 3051: ketelitian tekanan

**Rosemount 3051 Pressure Transmitter**, product data sheet.  
[Datasheet resmi, bagian Reference accuracy](https://www.emerson.com/is/content/emerson/en/measurement-instrumentation/technical/products/pressure/documents/doc-rosemount-3051-00813-0105-4001.pdf#page=76) | [Salinan April 2023, h. 74](https://core.instrumart.com/assets/Rosemount-3051C-Pressure-Transmitter-datasheet.pdf#page=74)

**Buka:** tabel *Reference accuracy*, Rosemount 3051C ranges 2–4: ±0,04% span dengan syarat konfigurasi dan rangedown. Itu bukan total installed uncertainty. Sebagai ilustrasi perhitungan, 0,04% × 10 bar = 0,004 bar; 0,04% × 60 bar = 0,024 bar. Span aktual sensor belum divalidasi.

**Anchor:** B200 h.5 [13], h.13 S07 (pembanding ketelitian), slide 61 [25]; [REPORT-handover.md L102](https://github.com/sundaysiagian/830102726/blob/main/model/v10/REPORT-handover.md#L102); [WS4.md L22–25](https://github.com/sundaysiagian/830102726/blob/main/context/model-1812/WS4.md#L22-L25). Jangan menyamakan error transmitter kilang dengan error DAC/ADC bench.

## E10 — Micro Motion ELITE: pengukuran laju alir refrigeran

**Micro Motion ELITE Coriolis Flow and Density Meters**, PS-00374 Rev AO, Desember 2024.  
[Datasheet Emerson](https://www.emerson.com/is/content/emerson/en/measurement-instrumentation/technical/products/flow-coriolis/documents/doc-micro-motion-mmelite-pds-ps00374an.pdf#page=4)

**Buka:** h. 4, tabel spesifikasi performa cairan, catatan (2): untuk kondisi kriogenik di bawah −100 °C, akurasi liquid mass flow ±0,35% rate dalam kondisi yang disebut. Ini contoh bahwa laju alir dapat diinstrumentasi, bukan jaminan untuk gas/two-phase atau mol/s. Konversi mass flow → molar flow juga bergantung pada komposisi.

**Anchor:** [REPORT-handover.md L101](https://github.com/sundaysiagian/830102726/blob/main/model/v10/REPORT-handover.md#L101), `F.pr1,F.pr2,F.lr,F.sr` dalam [interface.md L81–84](https://github.com/sundaysiagian/830102726/blob/main/model/emulator/interface.md#L81-L84). Tidak ada BOM instrumen fisik kilang atau bukti empat flow meter terpasang di Hammerfest. B300 hanya membuat emulator yang menghasilkan sinyal tersebut.

## E11 — Instrumentasi bench: TI ADS1115 dan Microchip MCP4725

- **Texas Instruments ADS111x**, SBAS444 Rev E, [datasheet](https://www.ti.com/lit/ds/symlink/ads1115.pdf), [produk resmi](https://www.ti.com/product/ADS1115). Bagian Features/Device comparison: ADS1115 16 bit, 4 single-ended inputs (multiplexed), programmable 8–860 SPS. Perhatikan bahwa sample rate maksimum bukan empat kanal independen pada 860 SPS masing-masing.
- **Microchip MCP4725**, [datasheet DS20002039E](https://ww1.microchip.com/downloads/aemDocuments/documents/MSLD/ProductDocuments/DataSheets/MCP4725-Data-Sheet-20002039E.pdf), §4.5–4.6 dan h.16 (grafik/uraian error offset dan gain): DAC 12 bit, kesalahan gain tidak dikalibrasi pabrik; saturasi dekat ujung kode dapat memperbesar error. Versi E yang tersedia merupakan versi berbeda dari DS22039D yang tercantum di B200/B300. Periksa revisi datasheet jika membela angka error persis.

**Anchor:** B200 h.5 [14–15], h.13 S07–S08; B300 h.5 [14–15], h.14 Tabel C1 AI/AO; slide 60 [15–16]. Datasheet mendukung kemampuan nominal komponen dan kebutuhan kalibrasi, bukan bukti error keseluruhan 0,11%, latensi 11,1 ms, atau lulus spesifikasi. Angka tersebut di proyek masih perhitungan desain.

## E12 — Nemov (2018): pengendalian komposisi dalam praktik industri

I. Nemov, “Optimal control of mixed refrigerant composition at Sakhalin LNG plant,” *Gas Processing & LNG*, Oktober 2018.  
[Artikel industri](https://www.gasprocessingnews.com/articles/2018/10/optimal-control-of-mixed-refrigerant-composition-at-sakhalin-lng-plant/)

**Buka:** Tabel 1–2 tentang jumlah variabel, decoupling dan inventory; **Gambar 7**, skema base-layer inventory control untuk dua komponen; Pers. (9), kesulitan memperkirakan inventory online ketika komposisi tidak seragam dan terdapat dua fasa.

**Anchor:** B100 h.6 [15], h.16 §2.2.2.2 kendali komposisi melalui rasio penambahan/pembuangan; B300 h.6 FF-1/2/3; slide 7 dan 32 M3.7; [ws1_soc.py L35–54](https://github.com/sundaysiagian/830102726/blob/main/model/v10/ws1_soc.py#L35-L54). Mendukung bahwa komposisi bisa dikendalikan melalui inventory/make-up dalam praktik, tetapi Sakhalin bukan Hammerfest. Tidak menetapkan sumber etana/propana, lokasi pembuangan refrigeran, atau kelayakan tiga FF di model kita.

---

# 3. Crosswalk pembelaan: 17 pengukuran, apa bukti eksternalnya?

Urutan berikut harus sama dengan kolom H. Alasan fisik adalah interpretasi engineering berdasarkan E03 dan prinsip termodinamika, **bukan rekaman historis proses pemilihan sensor**.

| No | Kandidat y | Lokasi/peralatan v10 | Hubungan fisik dengan operasi | Landasan eksternal |
|---:|---|---|---|---|
| 1 | Tng1 | NGPC-MP, pc-ng | Beban pendinginan PR tahap MP | E03 Fig. 1, 2(a), §5 |
| 2 | Tng2 | NGPC-LP, pc-ng | Pembagian beban sebelum LIQ | E03 Fig. 1, 2(b), §5 |
| 3 | Tng3 | LCHX, lchx | Beban yang tersisa bagi SR | E03 Fig. 1, 2(c), §5 |
| 4 | pr.Pm | suction MP PR, pr-sd-mp/pr-k2 | Tingkat tekanan evaporasi dan kompresi | E03 Fig. 1, Table 1; E09 |
| 5 | pr.Pl | suction LP PR, pr-sd-lp/pr-k1 | Tekanan evaporasi/rasio kompresi | E03 Fig. 1, Table 1; E09 |
| 6 | lr.Ph | discharge lr-k | Tekanan tinggi, kerja kompresi/kondensasi | E03 Fig. 1, Table 1; E09 |
| 7 | lr.Pl | suction lr-k | Tekanan sisi rendah dan evaporasi | E03 Fig. 1, Table 1; E09 |
| 8 | sr.Ph | discharge sr-k2 | Tekanan tinggi SR; active constraint v10 | E03 Fig. 1, Table 1; E09 |
| 9 | sr.Pm | tekanan antartingkat SR | Pembagian kerja dua tingkat kompresi | E03 §3.4, §5; E09 |
| 10 | sr.Pl | suction sr-k1 | Tekanan evaporasi SR | E03 Fig. 1, Table 1; E09 |
| 11 | F.pr1 | aliran valve MP PR, lv1/lv3 digabung | Kapasitas pemindahan kalor MP | E03 §3.1, Table 1; E10 |
| 12 | F.pr2 | aliran valve LP PR, lv2/lv4 digabung | Kapasitas pemindahan kalor LP | E03 §3.1, Table 1; E10 |
| 13 | F.lr | lr-jt | Laju sirkulasi LR | E03 §3.1, Table 1; E10 |
| 14 | F.sr | sr-byp, katup JT dalam model | Laju sirkulasi SR | E03 §3.1, Table 1; E10 |
| 15 | PR.Tmix | inlet pr-k2 setelah mixing | Keadaan termal inlet tingkat kedua | E03 Fig. 1, §4; E08 |
| 16 | LR.T2 | discharge lr-k | Keadaan termal keluaran kompresor | E03 §3.2; E08 |
| 17 | SR1.T2 | discharge sr-k1 | Keadaan termal sebelum intercooling | E03 §4 (dua tingkat SR); E08 |

**Bukti internal lokasi & urutan:** [interface.md L71–87](https://github.com/sundaysiagian/830102726/blob/main/model/emulator/interface.md#L71-L87), [units.csv](https://github.com/sundaysiagian/830102726/blob/main/equipment/00-plant-map/units.csv), [control.py L124–129](https://github.com/sundaysiagian/830102726/blob/main/model/v10/control.py#L124-L129). Rincian P&ID internal di atas bukan klaim bahwa paper J&S mempunyai sensor pada lokasi persis tersebut. Kelompok 3 suhu NG + 7 tekanan + 4 laju alir + 3 suhu sekitar kompresor = 17. Menurut siklus: PR 7, LR 5, SR 5.

**Bukti historis keterbatasan:** commit [b00e7d8, 15 Desember 2026](https://github.com/sundaysiagian/830102726/blob/b00e7d8ee27f1d2d0796cc205ccab428e3a9ab72/model/v10/control.py#L121) sudah berisi daftar yang sama secara hardcoded. Tidak ditemukan dokumen yang menjustifikasi 17 sebagai minimum/optimum. B100 h.16 bahkan menyebut kandidat termasuk daya kompresor tanpa menetapkan jumlah 17.

**Yang diuji:** [control.py `designH()`](https://github.com/sundaysiagian/830102726/blob/main/model/v10/control.py#L165-L183) membandingkan kombinasi penuh dan set individual dari kandidat yang telah dipilih. Dalam [soc.json](https://github.com/sundaysiagian/830102726/blob/main/model/v10/results/soc.json), `benchmark.metrics[0]` ≈2,16 dan `benchmark.individual_metrics[0]` ≈18,85 USD/jam adalah estimasi loss rata-rata lokal berdasarkan model/noise benchmark, bukan nilai uji hardware. Jangan mencampurkan angka ini dengan maksimum nonlinear atau loss 281,4.

**Redundansi:** dalam [WS4 soc_base_design.json](https://github.com/sundaysiagian/830102726/blob/main/model/v10/results/ws4/soc_base_design.json), kolom ke-8 `sr.Ph` adalah nol untuk semua row pada kedua region. Pada model tersebut `sr.Ph` sudah active constraint. Maka ia tidak berkontribusi pada c=Hy walaupun tetap relevan untuk pengawasan/kendala tekanan. Ini bukti 17 belum dapat diklaim semuanya wajib untuk kombinasi H; bukan alasan menghapus pengukuran tekanan dari keseluruhan sistem.

**Alternatif yang belum dieliminasi sistematis:**
- Temperatur LNG (Tng4), superheat, daya motor, tekanan discharge PR: ada peran pengendalian constraint/monitoring di luar H.
- Feed NG dan temperatur seawater: disturbance; E04 menunjukkan measured disturbance dapat dipertimbangkan sebagai tambahan CV, sehingga mereka tidak dilarang sebagai input H.
- Approach temperature, komposisi dan make-up ratios: [ws1_soc.py L35–54, L243–303](https://github.com/sundaysiagian/830102726/blob/main/model/v10/ws1_soc.py#L35-L54), [soc_Bhold.json](https://github.com/sundaysiagian/830102726/blob/main/model/v10/results/ws1/soc_Bhold.json) menggunakan kandidat tambahan pada model komposisi bebas. Itu studi berbeda, bukan validasi untuk y=17.
- [loops.py L350–396](https://github.com/sundaysiagian/830102726/blob/main/model/v10/loops.py#L350-L396) memasukkan F.ng sebagai kandidat pembanding rasio alir. Tidak cukup untuk membuktikan F.ng harus ditolak pada desain final.

**Pekerjaan lanjut yang didukung E04/E05:** bentuk daftar sensor yang benar-benar feasible; lakukan seleksi subset kombinasi H dengan k DOF tetap dan jumlah pengukuran bervariasi, misalnya branch-and-bound atau exhaustive jika kecil; cek rank HGᵧ, condition number, loss, ketidakpastian sensor, biaya/beban, validasi nonlinear dan lintas region, lalu uji kontrol dinamik. Pilih jumlah minimum yang memenuhi batas performa yang disepakati. Sensitivitas besar saja tidak mencukupi.

---

# 4. Indeks cepat B100–B300–PowerPoint

| Pertanyaan penguji | B100 | B200 | B300 | PowerPoint | Sumber eksternal |
|---|---|---|---|---|---|
| Mengapa SOC, bukan sekadar optimasi online? | h.10 dasar keilmuan; h.16 Gbr 3; h.18 tabel AHP | h.4 masalah | h.6 algoritma | 5–7 | E01, E02, E04, E05 |
| Mengapa ada temperatur, tekanan, aliran dalam y? | h.16 kandidat | h.13 S11 | h.6 | 7, 32, 42 | E03, E08–E10 |
| Dari mana tepat 17? | Tidak ada angka tersebut ketika metode dipilih | h.13 S11: 17+14 | h.6: 17 | 7, 32, 42, 46 | **Tidak ada bukti eksternal angka 17.** E04/E05 metode validasi |
| Apa dasar H dan 3/4 CV? | h.16 Gbr 3 | h.8 S16–S17, h.13 alasan | h.6, h.8 Gbr 3 | 32, 42, 47 | E02, E03, E06 |
| Mengapa T_LNG bukan anggota y? | h.10 batas proses; h.16 aktif dahulu | h.14 Tabel C1 | h.6 sh1–4/T_LNG | 28, 32, 42 | E01, E03 §5 |
| Mengapa 4 dari 31 analog? | h.19 Gbr 5 prototipe | h.8 S09–S11, h.13 alasan | h.8–9 antarmuka; h.14 Tabel C1 | 46, 57 | E08–E11 konteks instrumen; penentuan 4 adalah desain tim |
| Kenapa PI dan rasio? | h.16 | h.13 S14/S15 | h.6, h.8 pembagian loop | 28, 32 | E07, E12 |
| Apakah loss sudah terbukti pada hardware? | h.13 P5, h.23 kesimpulan | h.14 Tabel C1: bukan spesifikasi | desain dan rencana uji | 2, 6, 23–24, 42 | E04 konteks metode; angka tim belum hasil hardware |

Slide 6 adalah jembatan naratif: B100 memilih SOC dan mencatat belum adanya bukti pada perangkat fisik (P5); B200 dan B300 merancang alat uji HIL. [Slide 6](https://github.com/sundaysiagian/830102726/blob/main/defense/text/slides.md#L177-L197). Referensi paper tentang SOC tidak membuktikan keunggulan hardware kita.

## Perbedaan 17 anggota y dan 31 kanal HIL

B200 h.13, S11: 17 pengukuran SOC + 14 sinyal batas/tambahan. B300 h.14, Tabel C1: 4 analog dan 27 digital. Rincian di [interface.md L60–97](https://github.com/sundaysiagian/830102726/blob/main/model/emulator/interface.md#L60-L97) menyatakan 17 anggota y digital serta 10 digital tambahan. Empat analog: T_LNG, sh4, pr.Ph, motor.lr. B300 tidak merinci satu per satu 27 sinyal digital; rinciannya berada di interface notes. B200 S09 menyatakan pemilihan sinyal kritis melalui dampak shadow price × 1% span. Bukti internal, bukan anjuran datasheet jumlah kanal.

**Audit tambahan:** kode model menggunakan Tng1–3 dalam K, sementara [emu.py L707](https://github.com/sundaysiagian/830102726/blob/main/model/emulator/emu.py#L707) mengeluarkan °C. Pastikan konversi dan skala, urutan kolom, H dan c_s sesuai. Konversi satuan dapat ditangani dengan transformasi H/setpoint atau mengubah pembacaan ke satuan desain sebelum dikalikan; belum bukti implementasi hardware.

---

# 5. Hal yang tidak boleh diklaim

| Klaim | Status yang tepat |
|---|---|
| 17 adalah angka yang diturunkan oleh Alstad | Salah; daftar adalah kandidat awal. |
| Semua 17 harus digunakan agar SOC berhasil | Belum dibuktikan; kolom sr.Ph nol pada hasil dua region. |
| Empat CV adalah hasil paper Jensen yang berlaku persis untuk plant kita | Paper mendukung analogi DOF operasi; angka dan constraint v10 harus dicek dari hasil v10. |
| R1 dan R2 sudah dapat dipilih otomatis di ESP32 | Desain konseptual; sinyal/ambang dan pairing c→setpoint masih terbuka. |
| Simulasi loss 0,65 atau 281,4 USD/jam adalah penghematan riil | Salah; loss model relatif terhadap optimum acuan, dalam kondisi noise/back-off tertentu. |
| 281,4 USD/jam adalah kerugian akibat DAC/ADC alat kita | Salah; berasal dari model error ukur instrumen proses dan back-off, bukan hardware. |
| 23 dari 33 titik membuktikan 10 lainnya secara fisik infeasible | Tidak tepat; pada analisis awal 10 tidak mempunyai referensi optimum valid. WS4 kemudian memperoleh referensi 33/33 dengan metode sendiri; hasil generasi dan domain harus dipisahkan. |
| Model valid karena mengikuti paper LNG | Tidak otomatis; studi berbeda, parameter dan dinamika perlu validasi. |
| 4 analog berarti empat sensor industri yang sebenarnya | Salah; sinyal analog adalah representasi variabel emulator pada bench. |
| Produk telah bekerja pada fisik | Belum: proposal, model/simulasi, desain, dan PoC laptop; prototipe penuh B400–B500 belum diuji. |

**Catatan angka:** lihat B200 h.14 Tabel C1 dan slide 42. J* = 18.219,95 USD/jam nominal; 0,65 noise saja; 147,9 back-off saja; 281,4 keduanya pada desain T_LNG ±0,4 K. Tiga loss itu tidak untuk dijumlahkan. Terdapat ketidaksesuaian narasi sampling error slide 42 dengan kode; modul sidang §8.5 mencatat sebagai pertanyaan terbuka. [WS4.md L44–65](https://github.com/sundaysiagian/830102726/blob/main/context/model-1812/WS4.md#L44-L65) memperlihatkan hasil pengujian tambahan (bukan otomatis angka resmi slide).

# 6. Jawaban singkat yang dapat dibawa ke ruang seminar

**“Mengapa tepat 17 pengukuran?”**  
“Angka 17 adalah jumlah kandidat awal yang kami gunakan dalam model v10, bukan hasil optimasi jumlah sensor. Jensen dan Skogestad 2006 memberikan preseden struktur fisik MFC dan empat kandidat utama; Alstad dkk. 2009 memberi metode menghitung kombinasi H. Hasil kami menunjukkan kombinasi mengurangi loss pada model, tetapi belum membuktikan 17 merupakan subset minimum. Verheyleweghen dan Jäschke 2019 sendiri memakai branch-and-bound untuk pemilihan subset. Itu pendekatan yang dapat kami gunakan pada tahap pengembangan.”

**“Mengapa produk LNG tidak berada di dalam y?”**  
“Suhu produk merupakan constraint yang dijaga secara terpisah. Prinsip SOC mengendalikan batas aktif terlebih dahulu dan memakai DOF tersisa untuk CV ekonomis. Jensen dan Skogestad §5, Gambar 3 memberi preseden pengendalian suhu LNG melalui kompresor SUB. Ini bukan berarti suhu LNG tidak penting: B300 menempatkannya di loop PI dan menjadikannya kanal analog AI1.”

**“Apakah metode itu dapat langsung dijalankan di hardware?”**  
“Perhitungan H dan c_s dilakukan sebelum operasi; ESP32 dirancang menghitung c=Hy dan menjalankan kontrol, Jetson mensimulasikan plant. Namun daftar 17, satuan input, pemetaan c ke setpoint PI/aktuator, dan aturan switching perlu dipastikan. Model serta PI belum memperoleh validasi HIL fisik. Produk TA038 adalah alat uji untuk mengetahui performa pada perangkat nyata, bukan controller industri tersertifikasi.”

**“Kalau saya minta mengurangi jumlah pengukuran?”**  
“Kami harus menghitung ulang H untuk setiap subset feasible; membandingkan loss lokal/nonlinear, rank, noise, biaya instrumentasi serta kemampuan kontrol pada R1 dan R2. Menghapus sensor hanya berdasarkan kecilnya koefisien H mentah tidak tepat karena satuan dan sensitivitas berbeda. Jika hasil set yang lebih kecil memenuhi kebutuhan, kami dapat mengubah daftar kanal dan konfigurasi; bukan berarti desain awal 17 telah secara ilmiah dibuktikan optimum.”

---

**Prioritas membaca jika waktu terbatas:** E04 highlights dan pendahuluan → E03 §3.4, §5, Fig. 3 → E02 §3 Theorem 1 dan §7.1 → E05 PDF h.20 & 22 Fig.3 → E01 §5.4. Lima sumber itu paling langsung menjawab pertanyaan tentang asal kandidat, pemilihan CV, matriks H, dan minimalisasi jumlah sensor.
