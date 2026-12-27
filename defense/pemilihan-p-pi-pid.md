# B300 — Mengapa menggunakan PI, bukan P atau PID?

Catatan pendukung sidang TA2627.01.038 | 4 Januari 2027

## 1. Perbedaan P, PI, dan PID

| Pengendali | Cara kerja | Kelebihan | Keterbatasan |
|---|---|---|---|
| P | Koreksi berdasarkan error saat ini. | Sederhana, respons langsung. | Pada banyak proses dapat menyisakan steady-state error. |
| PI | P + akumulasi error (integral). | Menghilangkan error menetap terhadap gangguan konstan jika loop stabil dan target dapat dicapai. | Respons dinamik bergantung pada tuning; integral dapat menyebabkan windup ketika aktuator jenuh. |
| PID | PI + koreksi berdasarkan laju perubahan (derivatif). | Dapat memperbaiki respons dan robustness untuk dinamika tertentu. | Derivatif dapat memperbesar pengaruh noise pada perintah aktuator; memerlukan tuning dan filtering yang tepat. |

**Keputusan B300:** PI dengan tuning SIMC sebagai pengendali dasar. Model acuan loop menggunakan pendekatan orde satu dengan time delay (FOPDT). ESP32 menjalankan lima loop suhu (sh1–sh4 dan T_LNG), dengan scan nominal 100 ms. Model dan parameter ini merupakan hasil desain/pemodelan, bukan pengukuran kilang aktual. SOC menentukan apa yang perlu dikendalikan agar operasi mendekati optimum; PI menjalankan tindakan kendalinya.

## 2. Bukti dari literatur

Nomor halaman berikut adalah halaman tercetak jurnal. Tautan PDF langsung mengarah ke halaman yang relevan.

### [1] Grimholt & Skogestad (2018) — rujukan utama: PI vs PID dengan SIMC

C. Grimholt dan S. Skogestad, *Optimal PI and PID control of first-order plus delay processes and evaluation of the original and improved SIMC rules*, Journal of Process Control 70, 36–46. [DOI](https://doi.org/10.1016/j.jprocont.2018.06.011) | [PDF, halaman jurnal 44](https://skoge.folk.ntnu.no/publications/2018/grimholt-skogestad-jpc-2018-Optimal-PI-and-PID-control-of-first-order-plus-delay-processes/grimholt-jpc-pid-2018.pdf#page=9).

**Bukti:** Section 6.1, *Input usage and filtering*, hlm. 44; Eq. (22) dan Fig. 11 (trade-off performance–robustness).

Kutipan asli (hlm. 44):

> The high-frequency input usage may then increase by a factor 4 to 8 compared to PI-control.

Artinya: pada tuning SIMC PI dan iSIMC PID serta asumsi filter yang mereka analisis, pengaruh gangguan frekuensi tinggi terhadap perintah kendali dapat menjadi 4–8 kali lebih besar pada PID. Penulis merekomendasikan PI asli dalam banyak aplikasi proses ketika perbaikan performa PID tidak sebanding dengan peningkatan aktivitas aktuator.

**Batas klaim:** PID dapat menghasilkan IAE (integral absolute error) lebih kecil untuk kondisi tertentu. Angka 4–8 bukan hasil eksperimen Hammerfest atau rasio universal. Ini analisis model dan tuning, bukan uji perangkat fisik.

### [2] Skogestad (2003) — landasan tuning PI

S. Skogestad, *Simple analytic rules for model reduction and PID controller tuning*, Journal of Process Control 13(4), 291–309. [DOI](https://doi.org/10.1016/S0959-1524(02)00062-8) | [PDF, halaman jurnal 291](https://skoge.folk.ntnu.no/publications/2003/tuningPID/finalpaper.pdf#page=1).

Kutipan asli (Section 1, hlm. 291, Step 2; pemenggalan kata akibat tata letak PDF dinormalisasi):

> PI-settings result if we start from a first-order model, whereas PID-settings result from a second-order model.

Lihat juga [Section 6.6, hlm. 306](https://skoge.folk.ntnu.no/publications/2003/tuningPID/finalpaper.pdf#page=16): aturan tuning PI diberikan untuk model orde satu dengan delay, sedangkan tambahan derivatif direkomendasikan untuk model orde dua yang dominan.

**Relevansi B300:** pemilihan PI konsisten dengan basis model FOPDT dan metode SIMC; bukan bukti PI selalu unggul. Jika model orde dua dominan, PID dapat lebih sesuai.

### [3] Cekdin, Juniar & Fadilah (2022) — contoh langsung P vs PI vs PID pada heat exchanger

*A program design to form an oscillation curve and reduction with PID control on a heat exchanger*, Przegląd Elektrotechniczny 98(10), 67–71. [PDF, halaman jurnal 71](https://archiwum.pe.org.pl/articles/2022/10/12.pdf#page=5).

**Bukti persis:** hlm. 71, Fig. 7 (P), Fig. 8 (PI), Fig. 9 (PID), dan bagian Conclusion.

- Fig. 7: P menyisakan offset dari target.
- Fig. 8: PI mencapai target dengan overshoot yang lebih kecil daripada PID pada kasus ini.
- Fig. 9: PID menghasilkan overshoot lebih besar.

Kutipan asli (penggalan kalimat Conclusion, hlm. 71):

> the one with the 'PI' controller type as compared to those with the 'P' and 'PID' controller types.

**Batas klaim:** hasil simulasi satu heat exchanger dengan parameter dan tuning yang dipilih peneliti; tidak membuktikan PI selalu lebih baik untuk semua heat exchanger atau kilang LNG.

### [4] Vasickaninová, Bakošová & Mészáros (2021) — kompromi efisiensi dan error

*Fuzzy Control Design for Energy Efficient Heat Exchanger Network*, Chemical Engineering Transactions 88, 529–534. [Artikel](https://www.cetjournal.it/index.php/cet/article/view/CET2188088) | [PDF, halaman jurnal 532](https://www.cetjournal.it/cet/21/88/088.pdf#page=4).

**Bukti persis:** hlm. 532, Table 2; Fig. 5 memperlihatkan respons suhu kerosene. Nilai hasil simulasi yang dilaporkan:

| Indikator (lebih kecil lebih baik) | PI (minimum ITAE) | PID (Chien–Hrones–Reswick) |
|---|---:|---:|
| Konsumsi cooling water (m³) | 77,22 | 78,81 |
| ISE (°C² min) | 41,8 | 30,2 |
| IAE (°C min) | 31,8 | 23,1 |

PI mengonsumsi cooling water lebih sedikit, tetapi PID memiliki error integral lebih rendah. Fuzzy type-2 merupakan metode terbaik menurut ketiga indikator dalam studi tersebut. Ini memperlihatkan bahwa pemilihan pengendali bergantung pada tujuan dan tuning, bukan semata-mata jumlah komponen P/I/D.

## 3. Jawaban singkat untuk sidang

> Kami menggunakan PI karena model dinamik loop kendali yang digunakan untuk tuning didekati dengan model orde satu dan time delay. Aturan SIMC Skogestad (2003) menghasilkan PI untuk model tersebut. P saja dapat menyisakan steady-state error. Penambahan derivatif pada PID berpotensi memperbaiki respons, tetapi berdasarkan Grimholt dan Skogestad (2018), juga dapat meningkatkan sensitivitas perintah kendali terhadap noise. Oleh karena itu, PI dipilih sebagai pengendali dasar yang sederhana dan sesuai dengan model serta tujuan pengujian test bench kami.

**Jika ditanya apakah sudah dibuktikan PI lebih baik daripada PID pada alat kita:** belum. Literatur memberikan justifikasi pemilihan pengendali; pengujian prototipe dan perbandingan eksperimental PI–PID pada kelima loop kita belum dilakukan. Jangan mengklaim PI selalu lebih unggul.

## 4. Rujukan internal repo

- [hardware/desain.md](../hardware/desain.md) — pembagian loop, periode scan, dan tuning SIMC.
- [model/v10/results/dynamics.json](../model/v10/results/dynamics.json) — parameter gain, time constant, dan delay model acuan.
- [hardware/rencana-uji.md](../hardware/rencana-uji.md) — S14, S15, S38, S40 untuk verifikasi respons kendali dan model.

Tautan relatif di atas mengasumsikan file ini ditempatkan di direktori `defense/`.
