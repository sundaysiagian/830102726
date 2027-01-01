<!-- Working note from an earlier research chat, 30 December 2026. Extracted copy: some source titles, links, formulas and the paper list at the end were lost. Reopen every source before relying on it. Where it differs from the current 120-slide deck, the deck wins. Its slide numbers belong to the 118-slide deck of 30 December 2026; `peta-nomor-slide.md` converts them. Section 6 is earlier wording advice, not the text on the slides. In the 120-slide numbering, the analysis it calls additional is on slides 18 and 79, the DAC calibration question is on slide 110, and the composition cases are on slide 75. Section 5.6 is left out of this copy. -->

# 1. Formulation A — Dua sumber economic loss

## 1.1. Landasan teori masalah TA

Formulasi ini kuat karena menyatukan B100 dan B200 menggunakan teori yang sama, bukan karena mengubah masalah TA menjadi masalah baru.

**Tujuan: operasi MFC sedekat mungkin dengan optimum**

(L=J(u,d)-J^*(d))

## Sumber loss 1

**Process disturbances**

- Laju gas umpan
- Suhu pendingin
- Batas daya

---

Kondisi optimum berubah.

(e_s=c_s-c_{opt}(d))

(Fokus B100)

## Sumber loss 2

**Implementation error**

- Noise dan bias
- Delay dan jitter
- Sensor atau komunikasi gagal

---

Target kendali tidak tercapai secara sempurna.

(e_i=c-c_s)

(Fokus B200–B300)

**Self-optimizing control**

Memilih variabel kendali yang dapat memperkecil pengaruh kedua sumber error.

**Produk TA: Hardware-in-the-Loop test bench**

Menguji kinerja SOC pada pengendali fisik untuk berbagai kondisi proses dan gangguan sinyal.

### Sumber utama: Skogestad (2000)

**Judul:** *Plantwide control: the search for the self-optimizing control structure.*

Journal of Process Control 10, 487–507.

- **Halaman 489:** Figure 2 dan Figure 3, loss akibat disturbance dan implementation error.
- **Halaman 495–496, §5.2:** dua sumber penyimpangan dari optimum.
- **Halaman 496, Persamaan (13):** penjumlahan kedua error.

Kutipan kunci:

> “the implementation error is caused by measurement error (noise) and poor control.”

. **OPENED.** 

Persamaannya:

[
underbrace{c-c_{opt}(d)}_{text{total error}}
=
underbrace{c_s-c_{opt}(d)}_{text{setpoint error}}
+
underbrace{c-c_s}_{text{implementation error}}
]

Perhatikan bahwa **yang dijumlahkan secara langsung adalah error, bukan economic loss**. Hubungan error dengan biaya operasi dapat bersifat nonlinear dan kedua error dapat saling berinteraksi.

Ini penting supaya penguji tidak menyerang formulasi dua loss kalian karena menjumlahkan besaran yang salah.

### Sumber pendamping

| Sumber | Lokasi tepat | Dukungan terhadap TA |
|--------|--------|--------|
|  | H. 3276, pembahasan setpoint error dan implementation error | Implementation error mencakup measurement error dan control error. |
|  | H. 1573, §5 | Kedua error harus diperhitungkan secara khusus dalam evaluasi loss pada MFC LNG. |
|  | H. 2208, §2.5.1–2.5.2 | Implementation error juga terjadi pada pengukuran batas proses dan respons dinamik, sekalipun pengendali memiliki aksi integral. |

Ketiganya telah dibuka dan diperiksa. 

Jensen &amp; Skogestad (2006) merupakan sumber yang paling langsung menghubungkan teori tersebut dengan topologi MFC yang kalian teliti.

---

## 1.2. Apakah kedua masalah sudah ada dalam B100?

**Ya.** Saya telah memeriksa empat halaman yang kamu sebutkan.

| Dokumen | Lokasi | Fungsi dalam argumentasi |
|--------|--------|--------|
| B100 | H. 10, Pernyataan Masalah | Operasi menjauh dari optimum ketika kondisi berubah. |
| B100 | H. 13, Tabel 3, P5 | Belum ada uji pada perangkat kendali fisik. |
| B100 | H. 20, lanjutan Tabel 8 | Risiko perintah salah akibat data sensor yang bising, bias, atau terlambat. |
| B100 | H. 21, paragraf terakhir | Pengujian galat sensor, ketidakpastian UA, dan respons aktuator untuk mengetahui apakah penghematan bertahan. |
| B200 | H. 14, Tabel E1 | Ketertelusuran masalah B100 menuju spesifikasi dan modul desain alat uji. |
| B300 | M2–M5 | Realisasi model, pengendali, rantai sinyal, dan panel gangguan. |
| PPT | Slide 43 | Eksperimen untuk mengukur perubahan kinerja ketika gangguan sinyal diberikan. |

B100 h. 21 bahkan sudah menyatakan:

> “Uji ketidakpastian UA, galat sensor, dan respons aktuator lalu menunjukkan apakah selisih itu tetap ada ketika pengukuran tidak sempurna.”

Ini adalah amunisi internal terbaik untuk menjelaskan kesinambungan produk.

**Pertanyaan penguji:**

> “Kenapa proposal awalnya optimasi LNG, sekarang malah bikin alat uji?”

**Jawab (20 detik):**

> “Masalah utamanya tetap sama, Pak, yaitu bagaimana operasi tetap dekat optimum. B100 memilih SOC untuk menghadapi perubahan kondisi proses, tetapi B100 juga mencatat bahwa manfaatnya belum dibuktikan pada pengendali fisik. B200 dan B300 merancang alat untuk menguji bagian yang belum terbukti tersebut.”

**Tunjuk:** Slide 8; B100 h. 13 P5 sebagai cadangan.

---

# 2. Seberapa besar kedua loss menurut literatur?

## 2.1. Loss akibat perubahan kondisi proses

### Bukti paling relevan: Verheyleweghen &amp; Jäschke (2019)

**Judul:** *Self-optimizing control of an LNG liquefaction plant.*

 &#124; 

Saya telah membuka PDF 37 halaman tersebut dari repository, termasuk Figure 9 secara visual.

Pada **preprint h. 27–28, §6.1, Figure 9**, penulis menguji loss pada model nonlinear akibat perubahan empat disturbance.

Grafik perubahan laju gas umpan memperlihatkan bahwa pada ujung rentang gangguan yang diuji, temperature control konvensional dapat mengalami loss sekitar **3,2 MW**, sedangkan SOC dengan kombinasi delapan pengukuran berada sekitar **0,3 MW**.

Kedua angka ini merupakan pembacaan perkiraan dari grafik simulasi publikasi, bukan hasil pengukuran kilang.

## Economic loss akibat gangguan laju umpan

Verheyleweghen &amp; Jäschke (2019), preprint h. 28, Figure 9

Temperature control

≈ 3.200 kW

SOC, 8 pengukuran

≈ 300 kW

Pembacaan ujung kurva, bukan nilai rata-rata maupun hasil eksperimen fisik.

Pada bagian lain, penulis memberikan angka yang lebih presisi untuk **average local loss dengan asumsi disturbance dan measurement noise**:

| Struktur kendali | Average local loss |
|--------|--------|
| Temperature control | 1.710,4 kW |
| SOC, 2 pengukuran | 781,3 kW |
| SOC, 8 pengukuran | 3,438 kW |
| SOC termasuk pengukuran disturbance | 3,158 kW |

**Lokasi:** preprint h. 22, Persamaan (55); h. 24, Persamaan (60), (65); h. 26, Persamaan (70). **OPENED.**

Ini mendukung pemilihan SOC dalam B100, tetapi konfigurasi tersebut menggunakan cascade dengan refrigeran murni, bukan model MFC kalian. 

### Apakah disturbance yang kalian pakai relevan dengan Hammerfest?

| Disturbance | Bukti eksternal | Batas klaim |
|--------|--------|--------|
| Gas umpan | , bagian *About the development solution*. Penurunan tekanan reservoir menjadi alasan pembangunan onshore compression. | Membuktikan kondisi suplai gas berubah sepanjang usia fasilitas, bukan bahwa feed selalu berfluktuasi ±3%. |
| Suhu pendingin | , h. 350, abstrak. Suhu water cooler merupakan salah satu disturbance model mixed-refrigerant LNG yang diteliti. **ABSTRACT ONLY.** | Mendukung jenis disturbance, bukan amplitudo yang terjadi di Hammerfest. |
| Ketersediaan daya | Equinor, bagian *About the development solution*, menjelaskan kebutuhan daya tambahan dan elektrifikasi. | Perubahan batas daya kompresor merupakan skenario teknik tim, bukan rekaman pembatasan daya harian Equinor. |



**Koreksi penting tentang air laut:** laporan Norwegian Tunnelling Society, Publication No. 16, PDF h. 109, §8.3.1, menyatakan intake air pendingin Melkøya berada pada kedalaman sekitar 80 meter. 

 — **OPENED.**

Jadi, sebut rentang 6–9 °C di slide 13 sebagai **rentang skenario uji yang ditetapkan tim**, bukan rentang terukur pada intake Hammerfest.

---

## 2.2. Loss akibat implementation error

Ada preseden kuantitatif yang sangat berguna dalam paper Skogestad (2000) sendiri.

Pada **h. 501, Tabel 2**, penulis memisahkan loss akibat disturbance proses dan implementation error pada beberapa alternatif controlled variable.

| Controlled variable pada contoh reaktor | Gangguan laju umpan | Implementation error |
|--------|--------|--------|
| M | 0,62 | 0,05 |
| M/F | 0 | 0,17 |

Besaran implementation error yang diasumsikan masing-masing adalah 10% dan 20%. Angka loss mengikuti satuan fungsi objektif pada contoh reaktor tersebut, bukan USD/jam.

. **OPENED.** 

**Mengapa tabel kecil ini sangat berharga?**

Karena M/F berhasil menghilangkan loss akibat gangguan laju umpan pada contoh tersebut, tetapi masih menghasilkan loss akibat implementation error.

Artinya:

> Struktur kendali yang sangat baik dalam menolak disturbance belum tentu kebal terhadap ketidaksempurnaan pengukuran.

Alstad, Skogestad &amp; Hori (2009) menunjukkan hal yang sama lebih sistematis:

- **H. 145, Tabel 2:** kombinasi pengukuran dengan disturbance loss nol masih mempunyai worst-case loss akibat measurement error.
- Salah satu pasangan menghasilkan loss 0,0425, sedangkan pasangan lain mencapai 100.
- **Tabel 3:** pemilihan kombinasi dengan mempertimbangkan disturbance dan error secara bersamaan dapat memperbaiki hasilnya.

. **OPENED.** 

### Bagaimana posisi angka model kita?

Noise ukur saja

# $0,65/jam

Worst case model v10

Back-off saja

# $147,9/jam

Worst case model v10

Back-off + error, 0,4 K

# $281,4/jam

Worst case model v10

Back-off + error, 0,6 K

# $417,2/jam

Worst case model v10

Sumber internal: B200 h. 14 Tabel C1, slide 25 dan 46.

Keempat angka adalah **hasil simulasi tim**, bukan hasil literatur atau eksperimen hardware. Back-off merupakan cara menangani ketidakpastian implementasi, bukan sumber loss independen ketiga dalam Formulation A.

Belum ditemukan publikasi yang memberikan angka USD/jam implementation loss yang terisolasi dan terukur secara fisik khusus untuk MFC Hammerfest. Jangan mengisi kekosongan itu dengan angka dari reaktor, refrigeration cycle lain, atau hasil simulasi kita seolah-olah semuanya merupakan ukuran yang setara.

---

# 3. Preseden pengujian implementation error pada HIL

Saya menemukan tiga penelitian yang saling melengkapi. Ketiganya lebih berguna daripada referensi umum yang hanya menjelaskan definisi HIL.

## HIL-01 — Pengujian sistem kendali refrigerasi kriogenik

**Li et al. (2025).** *Development of a Hardware-In-the-Loop (HIL) simulation system for a large-scale helium refrigerator.*



**Preseden arsitektur paling dekat dengan TA kita.**

Sistem refrigerasi kriogenik dimodelkan secara virtual, sementara perangkat kendali PLC dan antarmuka I/O merupakan perangkat fisik.

- **H. 2:** alasan penggunaan PLC fisik dibandingkan PLC simulator.
- **H. 4, Figure 2:** arsitektur HIL.
- **H. 5, Figure 3:** foto test rig yang dibangun.
- **H. 6:** hasil dan pembahasan.

Kutipan:

> “The real PLCs collect standard electrical signals.”

 &#124; . **OPENED.** 

**Hubungan dengan TA:**

| Li et al. | TA038 |
|--------|--------|
| EcosimPro, model refrigerasi | Emulator MFC pada Jetson |
| Siemens PLC | ESP32 |
| NI I/O hardware | ADC, DAC, UART |
| HMI WINCC | OLED dan dashboard |
| Virtual commissioning | Pengujian struktur kendali sebelum penerapan |

**Catatan:** karena kecepatan simulasi mereka tidak konstan, loop PID dipindahkan ke dalam model. Maka paper ini mendukung arsitektur HIL refrigerasi kriogenik, tetapi tidak secara langsung membuktikan metode pengukuran loss SOC kalian.

---

## HIL-02 — Mengukur penurunan kinerja akibat kegagalan komunikasi

**Short, Abugchem &amp; Abrar (2015).** *Dependable Control for Wireless Distributed Control Systems.*

Ini adalah preseden eksperimen yang paling langsung mendukung metode penelitian implementation error kita.

Mereka menjalankan dua kondisi:

1. Pengendali fisik bekerja tanpa injeksi kegagalan komunikasi.
2. Eksperimen diulang dengan injeksi packet loss pada jalur sensor–controller dan controller–actuator.

Kinerjanya dibandingkan menggunakan Integral of Squared Error (ISE), yaitu akumulasi kuadrat tracking error sepanjang pengujian.

**Hasil — h. 873, Tabel 1:**

| Metode | ISE ratio (%) | Execution time |
|--------|--------|--------|
| RC | 677,024% | 61,345 ms |
| PC | 319,087% | 0,268 ms |

Angka tersebut merupakan hasil eksperimen HIL yang dilaporkan penulis. ISE bukan economic loss, tetapi metodologi pengukurannya dapat kita jadikan acuan.

**Lokasi:** §6.2–6.3, h. 872–875, Tabel 1 dan Figure 5.

. **OPENED.** 

**Dasar untuk TA038:** menjalankan skenario identik sebelum dan sesudah fault injection, lalu melihat perubahan metrik kinerja pengendali fisik.

Ini sudah sejalan dengan slide 43.

---

## HIL-03 — Refrigeration controller: membandingkan simulasi dan HIL

**Demir et al. (2023).** *Hardware-in-the-loop testing of control of a precooled desiccant air-cooling system.*

Penelitian ini membandingkan:

- Simulasi offline MATLAB/Simulink.
- Pengendali fisik dan model real-time pada dua industrial PC menggunakan CODESYS.

Pada bagian hasil, **Figure 5**, respons suhu dari kedua metode hampir sama, tetapi terdapat sedikit perbedaan yang dikaitkan dengan solver dan keterbatasan implementasi.

. **OPENED.** 

**Pelajaran penting:** HIL tidak harus menunjukkan penurunan kinerja yang besar untuk menjadi penelitian yang berguna. Hasil bahwa implementasi fisik mempertahankan kinerja simulasi juga merupakan hasil pengujian yang sah.

---

# 4. Tiga serangan utama penguji

## Serangan 1 — “Noise kan sudah masuk dalam H. Lalu untuk apa membuat alat ini?”

**Jawab (20 detik):**

> “Benar, Pak. Noise sudah diperhitungkan dalam desain H, tetapi nilainya merupakan parameter model. Alat kami menguji apakah struktur yang dirancang berdasarkan parameter tersebut tetap bekerja setelah dijalankan pada pengendali fisik, termasuk ketika ada error rantai sinyal, delay, dan kegagalan komunikasi.”

### Kalau didesak — ronde 1

**Penguji:** “Semua itu bisa saya simulasikan. Apa bedanya?”

> “Dalam simulasi, karakteristik error ditentukan terlebih dahulu. Pada HIL, kami bisa mengukur error dan timing aktual perangkat, kemudian membandingkan respons pengendali pada kondisi gangguan yang sama.”

### Kalau didesak — ronde 2

**Penguji:** “Berarti apa sebenarnya yang Anda ukur?”

> “Error saluran, latensi, respons transien, pelanggaran batas proses, serta perbedaan kinerja sebelum dan sesudah gangguan sinyal. Selanjutnya, log operasi model digunakan untuk memperkirakan economic loss.”

### Mekanisme pengujian yang harus kamu pahami

## Ilustrasi rancangan eksperimen HIL

Perbandingan berpasangan pada kondisi proses yang sama.

Process disturbance

Kondisi nominal

Kondisi proses berubah

Implementation disturbance

Tanpa fault injection

Dengan fault injection

**Jetson**

Model proses

**ESP32**

Pengendali fisik

---

Keluaran eksperimen

- Overshoot dan settling time
- Pelanggaran batas proses
- Latensi dan status pengendali
- Estimasi J dan J − J*

Ilustrasi prosedur, bukan simulasi numerik atau hasil pengujian aktual.

Untuk mengisolasi pengaruh error, gunakan:

[
Delta J_{mathrm{fault}}(d)
=J_{mathrm{fault}}(d)-J_{mathrm{baseline}}(d)
]

Kedua pengujian harus memakai disturbance proses, konfigurasi SOC, dan kondisi awal yang setara. Baseline HIL sendiri masih mempunyai error alami perangkat.

Jika ingin mengisolasi pengaruh implementasi fisik dibandingkan implementasi ideal, tambahkan pembanding SIL dengan model emulator dan kode kendali yang setara.

**Bukti:** Govatsmark &amp; Skogestad (2005), h. 2208; Short et al. (2015), h. 873 Tabel 1.

**Tunjuk:** Slide 43, lalu slide 19 dan 39.

**Jangan bilang:** “Penelitian sebelumnya tidak memasukkan noise.”

**Status:** eksperimen utama sudah direncanakan pada slide 43. Pembanding SIL tambahan merupakan usulan penguatan untuk B400–B500.

---

## Serangan 2 — “Error saluran Anda cuma 0,11%. Lalu apa yang mau dibuktikan?”

Ini pertanyaan yang sangat mungkin muncul.

Jawaban yang kuat justru dimulai dengan menjelaskan bahwa error alat yang kecil merupakan **syarat untuk melakukan eksperimen**, bukan alasan membatalkan eksperimen.

**Jawab (20 detik):**

> “Angka 0,11% adalah anggaran error dasar alat, Pak, bukan besar gangguan yang ingin kami uji. Alat uji justru harus akurat agar gangguan sensor bisa diberikan secara terukur. Dengan begitu, kami bisa mengetahui apakah perubahan kinerja benar-benar disebabkan oleh gangguan yang sengaja diberikan.”

### Contoh konkret pada saluran T_LNG

Slide 39 menggunakan rentang:

- Suhu: −165 sampai −145 °C.
- Tegangan: 0–3 V.
- Span suhu: 20 K.

## Kalkulator hubungan error tegangan dan suhu LNG

Skala linear 3 V untuk span 20 K, sesuai rancangan AI1.

Besarnya error (% span)

## %

> **Slider**
>
> Current value unavailable.
>
> **Range:** 0 to 5
>
> **Step:** 0.01

---

Error tegangan

# mV

Setara error suhu

# K

| Kondisi | % span | Tegangan | Setara suhu |
|--------|--------|--------|--------|
| Error dasar desain | 0,11% | 3,3 mV | 0,022 K |
| Batas spesifikasi S07 | 1% | 30 mV | 0,2 K |
| Skenario error model | 2% | 60 mV | 0,4 K |
| Skenario error lebih besar | 3% | 90 mV | 0,6 K |
| Batas injeksi S21 | 5% | 150 mV | 1 K |

Angka-angka tersebut adalah konversi engineering unit berdasarkan rentang desain.

### Kalau didesak — ronde 1

**Penguji:** “Kenapa tidak langsung membuat simulasi yang error-nya 0,4 K?”

> “Simulasi tersebut sudah kami lakukan. Sekarang kami ingin menguji respons perangkat saat error diberikan pada rantai kendali fisik dan memastikan kemampuan pengukuran, timing, serta mekanisme penanganan fault-nya.”

### Kalau didesak — ronde 2

**Penguji:** “Tetapi T_LNG bukan termasuk 17 pengukuran H, bukan?”

> “Betul, Pak. T_LNG merupakan variabel batas yang diatur loop PI, bukan masukan langsung matriks H. Kesalahannya tetap dapat memengaruhi economic loss karena pengendali mengubah daya kompresor untuk menjaga suhu LNG yang dibacanya.”

**Ini poin yang sangat penting:** keempat saluran analog pada rancangan kalian bukan bagian langsung dari 17 pengukuran SOC. Oleh karena itu:

- Pengujian analog menguji loop batas proses dan dampaknya terhadap sistem kendali keseluruhan.
- Pengujian gangguan langsung pada 17 masukan H harus dilakukan melalui jalur digital, misalnya dengan injeksi error pada data yang dikirim emulator.
- Jangan mengklaim bahwa prototipe sudah menguji 17 rantai sensor analog.

**Tunjuk:** Slide 19, 39, 50 dan 51.

**Status:** 0,11% adalah hasil perhitungan desain yang belum dikonfirmasi hardware. Anggaran residual INL DAC setelah kalibrasi juga masih memerlukan pemeriksaan lebih lanjut; DNL saja tidak cukup untuk membuktikan akurasi absolut setelah kalibrasi.

---

## Serangan 3 — “Di B100 Anda membahas komposisi. Sekarang komposisinya ke mana?”

**Jawab (20 detik):**

> “Komposisi tetap bagian dari masalah optimasi MFC di B100. Dalam B200 dan B300, produk yang kami bangun adalah alat untuk menguji struktur kendalinya. SOC untuk variabel operasi dan kendali rasio make-up tetap ada dalam rancangan, tetapi manfaat pengubahan komposisi tidak menjadi klaim kinerja hardware yang sudah terbukti.”

### Kalau didesak — ronde 1

**Penguji:** “Kenapa komposisinya tidak masuk ke 17 pengukuran?”

> “Karena 17 pengukuran itu berasal dari struktur SOC untuk derajat kebebasan operasi saat komposisi ditahan pada basis desain. Pengaturan komposisi ditangani melalui jalur ratio control yang terpisah.”

**Bukti:** Jensen &amp; Skogestad (2006), h. 1571, §3.4, membedakan 13 derajat kebebasan optimasi termasuk sembilan koordinat komposisi, dengan empat derajat kebebasan operasi setelah komposisi ditahan tetap. 

### Kalau didesak — ronde 2

**Penguji:** “Apakah mengubah komposisi refrigeran benar-benar dilakukan di industri?”

> “Ada presedennya, Pak, antara lain pada Shell DMR di Sakhalin yang dilaporkan oleh Nemov. Tetapi itu bukan bukti bahwa susunan make-up pada Hammerfest identik atau bahwa potensi penghematannya sama.”

Nemov (2018), *Optimal control of mixed refrigerant composition at Sakhalin LNG plant*, melaporkan pengaturan komposisi secara tidak langsung melalui calculated component inventories. . Kutipan artikel terindeks tersedia, tetapi pembukaan halaman lengkap gagal pada pemeriksaan ini. 

### Posisi angka 163,25 USD/jam

**Jangan menjadikannya angka utama pembelaan Formulation A.**

Angka tersebut adalah hasil skenario optimasi komposisi tim dengan asumsi ketersediaan make-up tambahan. Dengan sumber make-up yang tersedia dalam model P&amp;ID saat ini, manfaat skenario itu belum dapat dipertahankan.

Ini tidak membatalkan tujuan HIL, karena pengujian kinerja SOC dan implementation error tidak bergantung pada terbuktinya klaim penghematan komposisi tersebut.

**Tunjuk:** Slide 9 dan 36.

---

# 5. Batch 1.1 — Pembelaan 17 pengukuran

## 5.1. “Kenapa 17? Angka itu dari mana?”

Ada empat lapis pembelaan yang saling memperkuat:

1. **Relevansi fisik** — jenis pengukuran mempunyai hubungan dengan operasi siklus refrigerasi.
2. **Landasan matematis** — empat pengukuran merupakan batas minimum untuk empat DOF bebas R1, dengan syarat rank yang cukup.
3. **Bukti kuantitatif** — analisis tambahan model menunjukkan penurunan loss ketika jumlah pengukuran ditambah.
4. **Kelayakan implementasi** — seluruh 17 pengukuran dikirim secara digital, tanpa membutuhkan 17 saluran analog tambahan.

### Jawaban 20 detik

> “Tujuh belas merupakan kumpulan kandidat pengukuran yang kami pilih berdasarkan topologi MFC, Pak. Literatur LNG menggunakan pendekatan yang sama dengan kandidat suhu, tekanan dan aliran. Analisis tambahan model kami menunjukkan bahwa penggunaan seluruh 17 pengukuran menghasilkan local economic loss terendah di antara kandidat yang kami evaluasi, sementara biaya tambahan pada alat uji sangat kecil karena seluruhnya ditransmisikan secara digital.”

---

## 5.2. Bukti eksternal untuk masing-masing pengukuran

# 17

Pengukuran masukan SOC

Daftar berikut telah diperiksa terhadap `model/emulator/interface.md`, bukan hasil tebakan berdasarkan jumlah pengukuran saja.

| Pengukuran | Signifikansi fisik | Bukti eksternal |
|--------|--------|--------|
| Tng1 | Beban tahap precooling MP | E1 |
| Tng2 | Beban tahap precooling LP | E1 |
| Tng3 | Beban tahap liquefaction | E1 |
| pr.Pm | Tekanan suction MP | E1, E2 |
| pr.Pl | Tekanan suction LP | E1, E3 |
| lr.Ph | Tekanan discharge LR | E1, E3 |
| lr.Pl | Tekanan suction LR | E1, E3 |
| sr.Ph | Tekanan discharge SR | E1, E3 |
| sr.Pm | Tekanan interstage SR | E1, E2 |
| sr.Pl | Tekanan suction SR | E1, E3 |
| F.pr1 | Aliran refrigeran PR tahap MP | E1, E2, E4 |
| F.pr2 | Aliran refrigeran PR tahap LP | E1, E2, E4 |
| F.lr | Aliran refrigeran LR | E1, E2, E4 |
| F.sr | Aliran refrigeran SR | E1, E2, E4 |
| PR.Tmix | Suhu masuk casing kedua PR | E3 |
| LR.T2 | Suhu keluar kompresor LR | E3 |
| SR1.T2 | Suhu keluar casing pertama SR | E3 |

### E1 — Jensen &amp; Skogestad (2006)

**MFC LNG, h. 1571–1573.**

- §3.4, h. 1571: tiga suhu gas antartahap dan tekanan interstage subcooling sebagai variabel operasi.
- Tabel 1, h. 1573: tekanan dan aliran refrigeran pada PRE1, PRE2, LIQ, dan SUB.
- Figure 3, h. 1573: struktur kendali suhu, tekanan, dan superheat.

. **OPENED.** 

Rung 3: preseden langsung pada topologi MFC.

### E2 — Verheyleweghen &amp; Jäschke (2019)

**Preprint h. 20, §5.2 dan h. 21, Figure 6.**

Penulis mempertimbangkan **49 kandidat pengukuran**, terutama suhu, tekanan, dan aliran. Kemudian mereka menentukan subset pengukuran yang layak dengan mempertimbangkan loss dan kompleksitas implementasi.

. **OPENED.**

Rung 3: preseden metode penentuan measurement candidate pool SOC untuk LNG.

### E3 — Copeland, manual kompresor refrigerasi industri

*VSG &amp; VSSG Single Screw Compressor Installation, Operation and Service Manual*, dokumen 35391SB.

**H. 3–9 (PDF h. 33), Instrumentation Requirements.**

Secara eksplisit mencakup:

- Suction pressure transducer.
- Discharge pressure transducer.
- Suction temperature RTD.
- Discharge temperature RTD.

. **OPENED.** 

Rung 3: praktik instrumentasi refrigerasi industri. Bukan bukti jenis kompresor atau sensor yang terpasang di Hammerfest.

### E4 — Preseden pengukuran pada instalasi mini-LNG

Nekså et al. (2010), *Development and analysis of a natural gas reliquefaction plant for small gas carriers.*

Hasil pengukuran mereka direproduksi dalam tesis NTNU tahun 2016 oleh Leguizamón, **h. 46, Figure 5.1**, yang menunjukkan suhu, tekanan suction/discharge dan refrigerant mass flow pada instalasi mini-LNG.

- .
- .

Artikel asli dibuka sampai abstrak dan cuplikan bagian, sementara gambar tesis sudah diperiksa. 

Rung 3: bukti penggunaan jenis pengukuran pada instalasi LNG fisik.

**Kesimpulan:** kita mempunyai dukungan eksternal untuk seluruh kategori pengukuran. Literatur mendukung relevansi jenis dan lokasi pengukuran secara analogi fisik, sedangkan jumlah persis 17 merupakan keputusan desain tim.

---

## 5.3. Bukti kuantitatif terkuat yang kita punya

Analisis tambahan kalian pada 30 Desember 2026 jauh lebih berguna untuk pertanyaan “mengapa 17?” daripada sekadar mengatakan bahwa pembimbing telah menyetujui rancangan.

## Pengaruh jumlah pengukuran terhadap average local loss

Analisis tambahan tim, model v10, R1 pada kondisi nominal

Benchmark noise

Vendor-level noise

---

4 → 17 pengukuran

# −88,5%

Local loss

8 → 17 pengukuran

# −27,0%

Local loss

Hasil tersebut berasal dari enumerasi subset pengukuran pada model kalian, dengan H didesain ulang untuk masing-masing subset.

| Jumlah pengukuran | Benchmark noise (USD/jam) | Vendor-level noise (USD/jam) |
|--------|--------|--------|
| 4 | 18,85 | 6,19 |
| 6 | 4,36 | 0,245 |
| 8 | 2,96 | 0,199 |
| 12 | 2,24 | 0,180 |
| 17 | 2,16 | 0,178 |

### Apa yang sebenarnya terbukti?

- Empat pengukuran adalah batas minimum secara dimensi untuk empat DOF bebas R1, selama gain matrix mempunyai rank yang diperlukan.
- Dengan menambah pengukuran, perancangan H mempunyai lebih banyak pilihan untuk menyeimbangkan disturbance rejection dan sensitivitas terhadap measurement error.
- Penggunaan 17 pengukuran memberikan hasil terbaik dalam kandidat yang diuji dengan metode lokal tersebut.

Landasan teori eksternalnya adalah **Alstad et al. (2009), h. 144, §4.3.3, Extra measurements: use all**. Bagian tersebut membahas penggunaan pengukuran tambahan untuk mengurangi implementation loss. 

**Status:** analisis tambahan setelah penyerahan dokumen. Saya telah membaca perhitungan dan tabel yang kamu lampirkan, tetapi belum menjalankan ulang enumerasinya secara independen.

---

## 5.4. “Paper menggunakan delapan. Kenapa Anda menggunakan 17?”

**Jawab (20 detik):**

> “Delapan merupakan kompromi loss dan biaya instrumentasi untuk plant pada paper tersebut, bukan angka universal SOC. Model MFC kami memiliki kandidat dan derajat kebebasan yang berbeda. Karena seluruh pengukuran disediakan emulator melalui satu jalur digital, menggunakan 17 tidak memerlukan tambahan 17 rangkaian analog.”

Hitung overhead-nya:

[
17times4=68 text{byte}
]

Sebanyak 17 nilai `float32` membutuhkan 68 byte payload. Bahkan seluruh frame D1 dengan 27 pengukuran disediakan dalam anggaran 120 byte.

Pada 460.800 baud dengan format 8N1:

[
t=frac{120times10}{460800}
=2,60 text{ms}
]

Ini sekitar 2,6% dari periode scan 100 ms untuk waktu serialisasi frame tersebut.

**Kesimpulan:** alasan memilih 17 bukan karena biaya instrumentasi fisik telah terbukti ekonomis pada plant sebenarnya, tetapi karena manfaat lokal dan tambahan biaya implementasinya pada **HIL bench** mendukung keputusan tersebut.

### Kalau didesak: “Tetapi sebenarnya delapan sudah cukup, dong?”

> “Delapan memang menangkap sebagian besar penurunan loss, Pak. Namun dalam alat uji kami, mempertahankan seluruh kandidat memungkinkan pengujian struktur dengan informasi lebih lengkap tanpa menambah kanal analog. Jadi 17 bukan minimum matematis, melainkan pilihan desain alat uji.”

### Kalau didesak lagi: “Apakah 17 membuat sistem fault-tolerant?”

> “Analisis tambahan menunjukkan adanya potensi redundansi informasi ketika H didesain ulang tanpa pengukuran tertentu. Tetapi kemampuan pengendali beralih saat sensor gagal masih harus diuji pada hardware.”

Jangan mengatakan bahwa redundansi tersebut sudah menjadi mekanisme fault-tolerant controller yang berfungsi. Pengujian penghapusan sensor secara offline berbeda dari kemampuan mendeteksi dan memulihkan kegagalan secara online.

---

## 5.5. “Kenapa daya kompresor dan superheat tidak masuk H?”

**Jawab:**

> “Daya kompresor dan superheat tetap digunakan sistem kendali kami sebagai sinyal batas dan loop PI. Tujuh belas pengukuran merupakan candidate pool untuk lapisan SOC. Jadi variabel yang tidak masuk H bukan berarti diabaikan oleh sistem kendali secara keseluruhan.”

Ada dua hal yang perlu dibedakan:

| Variabel | Peran di rancangan TA038 |
|--------|--------|
| Daya kompresor | Pemantauan batas motor dan variabel manipulasi |
| Superheat | Pengendalian batas fasa melalui loop PI |
| 17 pengukuran | Masukan pembentuk controlled variable SOC |
| T_LNG | Pengendalian spesifikasi suhu produk |

Pada **Jensen &amp; Skogestad (2006), h. 1572, §5**, pengendalian active constraints memang dipisahkan dari pemilihan controlled variable bagi empat DOF yang tersisa. 

Namun, jangan berkata bahwa daya kompresor tidak cocok sebagai kandidat SOC secara umum. **Verheyleweghen &amp; Jäschke (2019), preprint h. 24, Persamaan (63)**, justru menggunakan compressor duty dalam kombinasi delapan pengukurannya.

Belum ada pembandingan seluruh kandidat tambahan tersebut dalam analisis 17 pengukuran kalian. Yang terbukti adalah performa dari kumpulan kandidat yang telah dipilih, bukan keunggulannya terhadap semua kumpulan pengukuran yang mungkin.

---

# 6. Rekomendasi wording slide

Tidak ada perubahan terhadap B100, B200, atau B300 yang sudah diserahkan. Berikut usulan wording presentasi.

## Slide 4 — Masalah

**Judul:** Economic loss pada operasi MFC

| Perubahan kondisi proses | Ketidaksempurnaan implementasi kendali |
|--------|--------|
| Gas umpan, suhu pendingin, dan batas daya dapat menggeser kondisi optimum. | Noise, bias, delay, dan kegagalan sinyal dapat menyebabkan pengendali menyimpang dari targetnya. |
| SOC dirancang agar operasi tetap dekat optimum. | Dampak error telah dipertimbangkan dalam simulasi, tetapi belum diuji pada pengendali fisik dalam lingkup studi SOC MFC yang kami telaah. |

**Pertanyaan penelitian:**

> Seberapa dekat operasi dapat dipertahankan terhadap optimum ketika kondisi proses berubah dan sistem kendali diimplementasikan pada perangkat fisik yang tidak sempurna?

Sumber: Skogestad (2000), h. 495–496; Jensen &amp; Skogestad (2006), h. 1573.

## Slide 7 — Alternatif solusi

Ganti kalimat jembatan dengan:

> SOC dipilih pada B100 untuk menjaga operasi dekat optimum ketika kondisi proses berubah. Pengujian pada perangkat kendali fisik diperlukan untuk menilai apakah kinerja tersebut dapat dipertahankan dalam kondisi implementasi yang tidak sempurna.

## Slide 8 — Dari B100 ke B200

| B100 | B200 dan B300 |
|--------|--------|
| Memilih struktur kendali yang menekan economic loss. | Merancang alat untuk menguji kinerja struktur kendali tersebut. |
| Evaluasi berbasis model. | Evaluasi pengendali fisik dengan model proses real-time dan gangguan sinyal terukur. |

## Slide 25 — Perkiraan dampak

Judul yang lebih defensible:

> **Sensitivitas economic loss terhadap implementation error: hasil simulasi v10**

Pertahankan informasi bahwa angka berasal dari model dan bukan merupakan janji penghematan. Jangan menjadikan angka penghematan komposisi 163,25 USD/jam sebagai bukti keberhasilan produk.

---

# 7. Tiga hal yang masih paling lemah

| Titik rawan | Cara memperkuatnya |
|--------|--------|
| Hubungan hardware error dengan economic loss | Siapkan eksperimen pembanding SIL, HIL baseline, dan HIL dengan fault injection; verifikasi kualitas model dinamik. |
| Klaim bahwa 17 merupakan pilihan terbaik | Tampilkan grafik analisis tambahan berikut metode, kumpulan kandidat, dan batas validitas R1. |
| Realisasi pengaturan komposisi | Pisahkan dengan jelas basis SOC komposisi tetap dari pengujian ratio control; jangan menjanjikan saving industri. |

# 8. Daftar paper yang perlu kamu unduh malam ini

---

## Satu jawaban yang wajib kamu hafalkan

Kalau seluruh penelitian di atas harus diringkas menjadi satu pembelaan:

> “Dalam teori SOC Skogestad, operasi menjauh dari optimum karena dua hal: perubahan kondisi proses dan implementation error. B100 kami memilih struktur kendali untuk menekan loss tersebut. B200 dan B300 melanjutkannya dengan merancang alat uji HIL untuk menilai apakah kinerja struktur kendali tetap bertahan saat dijalankan pada perangkat fisik. Dengan demikian, yang kami buktikan pada TA ini bukan penghematan aktual di Hammerfest, melainkan kinerja struktur kendali pada tingkat laboratorium.”

**Checkpoint:** Formulation A dan Batch 1.1 telah dibahas. Saya sengaja berhenti di sini sesuai prioritas update-mu. Bagian pairing, region switching, perbandingan alternatif kendali, dan validasi dinamik yang tersisa dalam Batch 1 belum diselesaikan.
