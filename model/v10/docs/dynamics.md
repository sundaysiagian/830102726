# Dinamika lokal dan penyetelan PI

> **Catatan 15 Des 2026.** Angka di halaman ini berasal dari build sebelum koreksi rezim fasa SR (optimum lama 142,597 MW; 18.621,97 USD/jam). Metode dan struktur tetap berlaku. Angka yang berlaku ada di [STATUS.md](../STATUS.md) dan `results/*.json` (optimum terkoreksi 139,819 MW; 18.259,21 USD/jam).

**Batas penggunaan.** Model ini menguji arah respons dan sensitivitas penyetelan pada satu loop setiap kali. Nilai penguatan memakai [turunan keadaan tunak](../results/rga.json). Ukuran bejana, pipa dan kapasitas panas merupakan [ASUMSI] untuk menghitung orde waktu selama data dimensi belum tersedia. Hasil belum layak dipindahkan ke pengendali lapangan. Lihat [laporan](../REPORT-handover.md) untuk rujukan.

## Neraca dan penurunan FOPTD

Untuk temperatur, gunakan C dT/dt = Q_masuk − Q_keluar. Di sekitar keadaan tunak, perubahan kalor bersih didekati dengan W(k Δu + D Δd − ΔT), dengan W = Q/|ΔT_NG| sebagai konduktansi efektif [ASUMSI pendekatan lokal]. Maka τ = C/W. Pada PR, beban NGPC dan RPC dijumlahkan sesuai tingkat tekanan. Kapasitas termal MP, LP, LCHX dan SCHX masing-masing dihitung dari 90 t × 0,9, 70 t × 0,9, 180 t × 0,8 dan (450 × 27/55) t × 0,65 kJ/(kg K) [ASUMSI skala massa logam dan panas jenis, tanpa sertifikat massa]. SH diperlakukan sebagai respons temperatur pada titik embun lokal. Keterlambatan sensor dan perubahan dinamik titik embun belum dimodelkan.

Untuk tekanan gas pada T, Z dan V lokal tetap, d(PV/ZRT)/dt = F_masuk−F_keluar. Jika F_keluar berbanding lurus dengan P di sekitar nominal, τ = V/(F v̄). Volume gas memakai silinder berdiameter 3 m dan panjang 6 m [ASUMSI]. Waktu tunda θ = πD²L/(4F v̄) menggunakan volume molar pada kondisi nominal. Ambil panjang 20 m dan diameter 0,9 m untuk uap atau 0,3 m untuk LNG [ASUMSI jarak ke pemancar]. Neraca level dan hasil empat drum terdapat di [peralatan 10](10.md).

Untuk komposisi loop, M dx/dt = m(z−x) jika pengeluaran mewakili inventori. Pada uji make-up yang seimbang dengan kehilangan, τ = M/m = 600.000 s [ASUMSI M dan m pada rancangan rasio]. Pipa 15 m berdiameter 0,025 m [ASUMSI] memberi θ = 7,81 / 19,19 / 13,27 s pada laju uji FF-1/2/3. Penguatan tunak terhadap laju penggantian nol. Karena itu tidak ada penyetelan PI komposisi yang bermakna dengan laju itu sebagai satu-satunya MV. Pada m = 0 perubahan inventori bersifat integrasi. Identifikasi kapasitas, karakteristik katup dan waktu GC diperlukan untuk menyetel FIC dan pengendali inventori [rancangan rasio](ratio.md).

## Aturan dan uji

Gunakan G(s) = k exp(−θs)/(τs+1). Untuk SIMC [32], pilih τc = θ untuk uji ketat, Kc = τ/[k(τc+θ)] dan Ti = min[τ,4(τc+θ)]. Untuk Ziegler–Nichols loop tertutup, cari ω sehingga arctan(ωτ)+ωθ = π. Kemudian Ku = √(1+(ωτ)²)/|k| dan Pu = 2π/ω. Gunakan Kc = 0,45 Ku sgn(k) dan Ti = Pu/1,2 sesuai aturan PI peralatan 1 [41]. Tanda Kc berlaku untuk galat setpoint dikurangi pengukuran.

|Loop dan MV|τ, s|θ, s|Kc SIMC|Ti SIMC, s|Kc ZN|Ti ZN, s|
|---|---:|---:|---:|---:|---:|---:|
|sh1, F.pr1|19,555|0,499|−1.346,42|3,988|−1.923,17|1,645|
|sh2, F.pr2|23,125|0,296|−1.218,35|2,371|−1.731,36|0,983|
|sh3, F.lr|48,083|0,268|−3.700,35|2,145|−5.243,08|0,892|
|sh4, F.sr|127,982|0,294|−17.954,62|2,351|−25.406,38|0,979|
|tc1, daya SR1|127,982|3,973|−37,64|31,780|−53,89|13,079|
|pc1, Ph PR|0,988|0,296|19,33|0,988|30,74|0,891|
|pc2, Ph LR|0,894|0,268|71,86|0,894|114,28|0,806|
|pc3, Ph SR|0,980|0,294|121,20|0,980|192,76|0,884|

Kc untuk sh1–sh4 dalam (mol/s)/K, tc1 dalam MW/K, pc1–pc3 dalam bar/bar. Masukan tekanan hanya pengganti perubahan inventori. Sumber seluruh angka adalah [dynamics.json](../results/dynamics.json), bagian loops. Respons terhadap kenaikan feed 1% dan suhu laut 1 K dihitung terpisah [ASUMSI amplitudo lokal]. Langkah waktu θ/30. Grafik menampilkan awal respons hingga 20θ. IAE adalah integral nilai absolut simpangan sepanjang simulasi.

![Respons superheat](../figures/response_SH.png)

![Respons suhu produk dan tekanan](../figures/response_PC.png)

Contoh tc1 untuk gangguan feed memberikan IAE 2,243 K s dengan SIMC dan 0,738 K s dengan ZN. Untuk gangguan laut diperoleh 1,142 dan 0,376 K s. ZN menurunkan IAE dalam uji terpisah dan menghasilkan pembalikan arah simpangan. Periksa pula peakMV dalam berkas hasil. Keluaran pengendali belum diberi batas fisik. Nilai penguatan sangat besar pada sh4 dan tekanan, sementara matriks RGA menunjukkan interaksi kuat. Gunakan SIMC sebagai titik awal pengujian dengan τc lebih panjang setelah dinamika aktuator dikenali. Validasi multivariabel, prioritas level, pembatas motor dan anti-windup masih diperlukan.
