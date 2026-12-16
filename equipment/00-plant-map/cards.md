# Kartu langkah 1–3 untuk setiap posisi P&ID System 25

PDF: `kartu-alat-system25.pdf`. Angka: model v10 (Peng–Robinson), peta aliran `stream_map.md`.

## feed-sw · Seawater cooler gas umpan

*Lingkup: full 12 (equipment/01).* Mendinginkan gas umpan kering dari pretreatment sebelum masuk precooler. Gas tetap satu fasa uap (cricondentherm sekitar −46 °C [EQ01]). Panas dibuang ke air laut. Alat ini berada di hulu batas model v10, yang mulai dari gas 12 °C.

Masuk: S01. Keluar: S02.

Model:
- $Q = F\,(h_{\mathrm{S01}} - h_{\mathrm{S02}})$
- $P_{\mathrm{S02}} = P_{\mathrm{S01}} - \Delta P$
- $Q = \dot m_{\mathrm{sw}}\, c_p\,(T_{\mathrm{sw,out}} - T_{\mathrm{sw,in}})$
- $Q = UA\cdot \mathrm{LMTD}\ \text{(rancangan; di equipment 01)}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Suhu gas masuk | 40 °C | Belum | [EQ01] no. 5; diuji 35–45 °C. |
| Suhu keluar sisi proses | 12 °C | Sebagian | Basis Statoil: gas dan refrigeran 12 °C di seksi dingin [J03]. Air laut 3–9 °C [TS20], titik tengah 6 °C [ASUMSI]. |
| Pressure drop seawater cooler | 0,5 bar | Sebagian | [JS06] hlm. 1570, untuk model mereka. |
| Suhu air laut masuk | 6 °C | Belum | Titik tengah 3–9 °C [TS20]. |
| Suhu air laut keluar maksimum | 15 °C | Terkonfirmasi | [SFT04] |
| c_p air laut | 3995 J/(kg K) | Terkonfirmasi | [SH10] |

Hasil:
- Q ke air laut = F(h_S01 − h_S02) = 10.327,5 × (−0,548 − (−1,782)) / 1000 = 12,737 MW
- Air laut minimum (6 → 15 °C): 354 kg/s = 1244 m3/jam

Cek:
- ✓ Gas tetap uap di keluaran (S02 V)
- • Air laut minimum 354 kg/s pada batas 15 °C

Kandidat langkah 4–6: DV suhu dan laju gas umpan, suhu air laut masuk; MV laju air laut; CV suhu air laut keluar (batas 15 °C aktif di equipment 01) atau suhu gas keluar.

*Model 12 langkah penuh sudah ada di equipment/01 pada basis lain (J&S, 1000 mol/s); di sini diskalakan ke laju v10.*

## pc-ng · NG precooler (plate-fin, PR pada level MP dan LP)

*Lingkup: full 12 (subsistem PR; equipment/02).* Plate-fin heat exchanger yang mendinginkan gas alam dalam dua tahap. Di tahap MP, gas didinginkan oleh PR yang mendidih pada tekanan menengah; di tahap LP, oleh PR yang mendidih pada tekanan rendah. Gas tetap uap di kedua tahap. PR masuk dari katup level (lv1, lv2) sebagai campuran dua fasa, mendidih di kanal exchanger lewat loop thermosiphon drum td1/td2, dan keluar sebagai uap.

Masuk: S02, S03, S22, S23. Keluar: S03, S04, S26, S29.

Model:
- $\text{Seksi }k\in\{\mathrm{MP},\mathrm{LP}\}:\ F_{\mathrm{NG}}\,(h_{\mathrm{NG},in}-h_{\mathrm{NG},out}) = Q_k = F_{\mathrm{PR},k}\,(h_{\mathrm{PR},out}-h_{\mathrm{PR},in})$
- $\text{Interval } j=1..N:\ \sum_{\mathrm{panas}} F\,(h(T_{h,j})-h_{out}) = \tfrac{j}{N}Q_k,\quad F_{\mathrm{PR},k}\,(h(T_{c,j})-h_{\mathrm{PR},in}) = \tfrac{j}{N}Q_k$
- $T_{h,j}-T_{c,j} \ge \Delta T_{\min}\ \text{di setiap node},\qquad UA_k = \sum_j \frac{Q_k/N}{\mathrm{LMTD}_j} \le UA_{k,\max}$
- $T_{\mathrm{PR},out} \ge T_{\mathrm{dew}}(z_{\mathrm{PR}},P_{\mathrm{PR}}) + 10\ \mathrm{K}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Pressure drop sisi panas per seksi | 0,5 bar | Sebagian | [JS06] hlm. 1570. |
| Pressure drop sisi dingin | 0,2 bar | Sebagian | [JS06] hlm. 1570. |
| Approach minimum di setiap node | 2 K | Sebagian | 1–2 K untuk exchanger modern [DTU]; 2 K dipilih di v10. |
| Jumlah interval duty sama | 8 | Belum | Pilihan numerik v10; pinch diperiksa di setiap node. |
| Batas UA (ukuran alat tetap) | 1,08 × UA titik desain | Belum | Asumsi v10 (area.json): luas alat tidak diketahui. |
| UA NGPC-MP (hasil / batas) | 1,137 / 1,137 MW/K | hasil | mode_I.json |
| UA NGPC-LP (hasil / batas) | 1,784 / 1,784 MW/K | hasil | mode_I.json |

Hasil:
- Seksi MP: NG: S02 → S03, 10.327,5 mol/s × (−1,782 − (−3,270)) kJ/mol = 15,371 MW
-   sisi dingin PR MP: 1.089,3 mol/s × (−2,244 − (−16,355)) = 15,371 MW
- Seksi LP: NG: S03 → S04, 10.327,5 mol/s × (−3,270 − (−5,195)) kJ/mol = 19,881 MW
-   sisi dingin PR LP: 1.253,9 mol/s × (−3,343 − (−19,200)) = 19,881 MW
- UA v10: MP 1,137 MW/K, LP 1,784 MW/K (aktif pada batas UA). Approach minimum MP 6,85 K, LP 5,17 K

Cek:
- ✓ Gas tetap uap di S03 dan S04
- ✓ Approach minimum MP 6,85 K dan LP 5,17 K ≥ 2 K
- • UA MP dan LP pada batasnya (aktif); harga bayangan 1,239,9 dan 565,4 USD/jam per MW/K: luas NG precooler adalah batas paling bernilai di kilang
- ✓ Suhu NG setelah precooling −52,3 °C; Statoil −50 °C [OGJ07]

Kandidat langkah 4–6: DV laju dan suhu gas, suhu air laut (lewat kondensor PR); MV tekanan PR MP dan LP (kecepatan pr-k1/pr-k2), katup lv1/lv2; CV suhu NG setelah MP dan LP (usulan J&S: T_NG1A, T_NG1B), superheat PR.

*Satu subsistem dengan pc-ref: keduanya mendidihkan PR pada tekanan yang sama, jadi biayanya tidak bisa dipisah (equipment/02).*

## pc-ref · Refrigerant precooler (plate-fin): LR, SR, dan PR cair di v10

*Lingkup: full 12 (subsistem PR; equipment/02).* Plate-fin heat exchanger yang mendinginkan LR, SR dan (di model) PR cair dalam dua tahap yang sama dengan pc-ng. LR mulai mengembun di tahap MP (β = 0,218 di S41) dan keluar sebagai cairan subcooled di tahap LP. SR tetap uap di MP dan menjadi dua fasa di LP (β = 0,392 di S54). PR cair didinginkan dari 12 °C ke −19,9 °C lalu −52,4 °C sebelum katup (D1).

Masuk: S14, S40, S52, S18, S41, S53, S24, S25. Keluar: S15, S41, S53, S19, S42, S54, S27, S30.

Model:
- $\text{Seksi }k:\ \sum_{s\in\{\mathrm{PR},\mathrm{LR},\mathrm{SR}\}} F_s\,(h_{s,in}-h_{s,out}) = Q_k = F_{\mathrm{PR},k}\,(h_{\mathrm{PR},out}-h_{\mathrm{PR},in})$
- $\text{Node }j:\ T_{h,j}-T_{c,j}\ge \Delta T_{\min},\quad UA_k\le UA_{k,\max}$
- $\text{Blok fasa: setiap keadaan diberi jenis V, L atau 2P; batas fasa dijaga dengan } T \le T_{\mathrm{bub}} \text{ (cair) atau } T \ge T_{\mathrm{dew}} \text{ (uap)}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Pressure drop sisi panas per seksi | 0,5 bar | Sebagian | [JS06] hlm. 1570. |
| Pressure drop sisi dingin | 0,2 bar | Sebagian | [JS06] hlm. 1570. |
| Approach minimum di setiap node | 2 K | Sebagian | 1–2 K untuk exchanger modern [DTU]; 2 K dipilih di v10. |
| Jumlah interval duty sama | 8 | Belum | Pilihan numerik v10; pinch diperiksa di setiap node. |
| Batas UA (ukuran alat tetap) | 1,08 × UA titik desain | Belum | Asumsi v10 (area.json): luas alat tidak diketahui. |
| UA RPC-MP (hasil / batas) | 10,830 / 11,418 MW/K | hasil | mode_I.json |
| UA RPC-LP (hasil / batas) | 5,156 / 6,182 MW/K | hasil | mode_I.json |

Hasil:
- Seksi MP, PR cair: S14 → S15, 14.976,4 mol/s × (−13,019 − (−16,355)) kJ/mol = 49,958 MW
- Seksi MP, LR: S40 → S41, 5.605,2 mol/s × (−2,033 − (−12,322)) kJ/mol = 57,669 MW
- Seksi MP, SR: S52 → S53, 6.110,3 mol/s × (−2,334 − (−4,210)) kJ/mol = 11,467 MW
-   total panas MP = 119,094 MW; sisi dingin PR MP: 8.440,1 × (−2,244 − (−16,355)) = 119,094 MW
- Seksi LP, PR cair: S18 → S19, 5.447,0 mol/s × (−16,355 − (−19,200)) kJ/mol = 15,495 MW
- Seksi LP, LR: S41 → S42, 5.605,2 mol/s × (−12,322 − (−16,680)) kJ/mol = 24,427 MW
- Seksi LP, SR: S53 → S54, 6.110,3 mol/s × (−4,210 − (−8,558)) kJ/mol = 26,565 MW
-   total panas LP = 66,488 MW; sisi dingin PR LP: 4.193,2 × (−3,343 − (−19,200)) = 66,488 MW
- UA v10: MP 10,830 MW/K, LP 5,156 MW/K. Approach minimum MP 6,85 K, LP 5,17 K

Cek:
- ✓ LR keluar seksi LP sebagai cair (S42 L), tidak ada uap ke tube lchx
- ✓ Approach minimum MP 6,85 K, LP 5,17 K ≥ 2 K
- • UA MP dan LP di bawah batas (tidak aktif). Aktif: penjaga fasa LR dan SR di node 5 seksi LP (RPC-LP.lr5.valid, .sr5.valid): keadaan berada tepat di titik gelembung
- • SR masuk lchx dua fasa (39,4 % uap): butuh distributor dua fasa atau separator HP di kilang nyata

Kandidat langkah 4–6: DV suhu LR/SR keluar cooler, laju sirkulasi LR dan SR; MV tekanan PR (bersama pc-ng), katup lv3/lv4; CV sama dengan pc-ng (subsistem PR).

*Basis Statoil [J03] Tabel E.5 memperlakukan precooler sebagai satu alat multistream per tahap (NG, PR cair, LR, SR). v10 memisah core NG dan core refrigeran yang berbagi tekanan PR.*

## td1 · Thermosiphon drum PR, level MP (pc-ng)

*Lingkup: 1-3 + cek.* Drum thermosiphon PR level MP untuk pc-ng. Campuran dari katup level masuk ke drum; cairan drum turun ke kanal pc-ng, mendidih karena panas dari aliran panas, dan kembali ke drum sebagai dua fasa. Uap keluar dari atas drum ke header uap MP. Level drum dijaga oleh katup level.

Masuk: S22. Keluar: S26.

Model:
- $F_{in} = V_{out}\ \text{(steady, level tetap)}$
- $F_{in}\,z_i = V_{out}\,y_i \Rightarrow y = z_{\mathrm{PR}}$
- $\text{Model v10: drum + kanal digabung: } F\,(h_{out}-h_{in}) = Q_{\mathrm{kanal}}$
- $\text{Drum nyata: } T_{out} = T_{\mathrm{dew}}(z,P)\ \text{(uap jenuh)}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Pressure drop sisi dingin | 0,2 bar | Sebagian | [JS06] hlm. 1570. |
| Superheat minimum di suction | 10 K | Sebagian | Kendala model [JS06]; nilai kilang tidak diketahui. |

Hasil:
- Massa: 1.089,3 mol/s masuk = 1.089,3 mol/s uap keluar (cairan bersirkulasi di loop thermosiphon, tidak keluar)
- Masuk dua fasa: β = 5,2 % uap pada −26,52 °C, 8,761 bar
- Panas penguapan diambil dari kanal pc-ng (MP): 1.089,3 × (−2,244 − (−16,355)) = 15,371 MW

Cek:
- ✓ Masuk dua fasa β = 5,2 % pada −26,52 °C
- • Uap keluar −1,33 °C, superheat 10,0 K (asumsi J&S); drum nyata memberi uap hampir jenuh (D3)
- • Laju sirkulasi thermosiphon (cairan drum ke kanal) tidak dimodelkan

*Lingkup langkah 1–3 dan cek: tidak ada biaya sendiri. Variabelnya (level) diatur oleh katup level.*

## td2 · Thermosiphon drum PR, level LP (pc-ng)

*Lingkup: 1-3 + cek.* Drum thermosiphon PR level LP untuk pc-ng. Campuran dari katup level masuk ke drum; cairan drum turun ke kanal pc-ng, mendidih karena panas dari aliran panas, dan kembali ke drum sebagai dua fasa. Uap keluar dari atas drum ke header uap LP. Level drum dijaga oleh katup level.

Masuk: S23. Keluar: S29.

Model:
- $F_{in} = V_{out}\ \text{(steady, level tetap)}$
- $F_{in}\,z_i = V_{out}\,y_i \Rightarrow y = z_{\mathrm{PR}}$
- $\text{Model v10: drum + kanal digabung: } F\,(h_{out}-h_{in}) = Q_{\mathrm{kanal}}$
- $\text{Drum nyata: } T_{out} = T_{\mathrm{dew}}(z,P)\ \text{(uap jenuh)}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Pressure drop sisi dingin | 0,2 bar | Sebagian | [JS06] hlm. 1570. |
| Superheat minimum di suction | 10 K | Sebagian | Kendala model [JS06]; nilai kilang tidak diketahui. |

Hasil:
- Massa: 1.253,9 mol/s masuk = 1.253,9 mol/s uap keluar (cairan bersirkulasi di loop thermosiphon, tidak keluar)
- Masuk dua fasa: β = 3,4 % uap pada −57,50 °C, 3,109 bar
- Panas penguapan diambil dari kanal pc-ng (LP): 1.253,9 × (−3,343 − (−19,200)) = 19,881 MW

Cek:
- ✓ Masuk dua fasa β = 3,4 % pada −57,50 °C
- • Uap keluar −31,22 °C, superheat 10,0 K (asumsi J&S); drum nyata memberi uap hampir jenuh (D3)
- • Laju sirkulasi thermosiphon (cairan drum ke kanal) tidak dimodelkan

*Lingkup langkah 1–3 dan cek: tidak ada biaya sendiri. Variabelnya (level) diatur oleh katup level.*

## td3 · Thermosiphon drum PR, level MP (pc-ref)

*Lingkup: 1-3 + cek.* Drum thermosiphon PR level MP untuk pc-ref. Campuran dari katup level masuk ke drum; cairan drum turun ke kanal pc-ref, mendidih karena panas dari aliran panas, dan kembali ke drum sebagai dua fasa. Uap keluar dari atas drum ke header uap MP. Level drum dijaga oleh katup level.

Masuk: S24. Keluar: S27.

Model:
- $F_{in} = V_{out}\ \text{(steady, level tetap)}$
- $F_{in}\,z_i = V_{out}\,y_i \Rightarrow y = z_{\mathrm{PR}}$
- $\text{Model v10: drum + kanal digabung: } F\,(h_{out}-h_{in}) = Q_{\mathrm{kanal}}$
- $\text{Drum nyata: } T_{out} = T_{\mathrm{dew}}(z,P)\ \text{(uap jenuh)}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Pressure drop sisi dingin | 0,2 bar | Sebagian | [JS06] hlm. 1570. |
| Superheat minimum di suction | 10 K | Sebagian | Kendala model [JS06]; nilai kilang tidak diketahui. |

Hasil:
- Massa: 8.440,1 mol/s masuk = 8.440,1 mol/s uap keluar (cairan bersirkulasi di loop thermosiphon, tidak keluar)
- Masuk dua fasa: β = 5,2 % uap pada −26,52 °C, 8,761 bar
- Panas penguapan diambil dari kanal pc-ref (MP): 8.440,1 × (−2,244 − (−16,355)) = 119,094 MW

Cek:
- ✓ Masuk dua fasa β = 5,2 % pada −26,52 °C
- • Uap keluar −1,33 °C, superheat 10,0 K (asumsi J&S); drum nyata memberi uap hampir jenuh (D3)
- • Laju sirkulasi thermosiphon (cairan drum ke kanal) tidak dimodelkan

*Lingkup langkah 1–3 dan cek: tidak ada biaya sendiri. Variabelnya (level) diatur oleh katup level.*

## td4 · Thermosiphon drum PR, level LP (pc-ref)

*Lingkup: 1-3 + cek.* Drum thermosiphon PR level LP untuk pc-ref. Campuran dari katup level masuk ke drum; cairan drum turun ke kanal pc-ref, mendidih karena panas dari aliran panas, dan kembali ke drum sebagai dua fasa. Uap keluar dari atas drum ke header uap LP. Level drum dijaga oleh katup level.

Masuk: S25. Keluar: S30.

Model:
- $F_{in} = V_{out}\ \text{(steady, level tetap)}$
- $F_{in}\,z_i = V_{out}\,y_i \Rightarrow y = z_{\mathrm{PR}}$
- $\text{Model v10: drum + kanal digabung: } F\,(h_{out}-h_{in}) = Q_{\mathrm{kanal}}$
- $\text{Drum nyata: } T_{out} = T_{\mathrm{dew}}(z,P)\ \text{(uap jenuh)}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Pressure drop sisi dingin | 0,2 bar | Sebagian | [JS06] hlm. 1570. |
| Superheat minimum di suction | 10 K | Sebagian | Kendala model [JS06]; nilai kilang tidak diketahui. |

Hasil:
- Massa: 4.193,2 mol/s masuk = 4.193,2 mol/s uap keluar (cairan bersirkulasi di loop thermosiphon, tidak keluar)
- Masuk dua fasa: β = 3,4 % uap pada −57,50 °C, 3,109 bar
- Panas penguapan diambil dari kanal pc-ref (LP): 4.193,2 × (−3,343 − (−19,200)) = 66,488 MW

Cek:
- ✓ Masuk dua fasa β = 3,4 % pada −57,50 °C
- • Uap keluar −31,22 °C, superheat 10,0 K (asumsi J&S); drum nyata memberi uap hampir jenuh (D3)
- • Laju sirkulasi thermosiphon (cairan drum ke kanal) tidak dimodelkan

*Lingkup langkah 1–3 dan cek: tidak ada biaya sendiri. Variabelnya (level) diatur oleh katup level.*

## lv1 · Katup level PR (MP), berfungsi sebagai katup JT

*Lingkup: full 12 (MV; subsistem PR).* Katup level drum td1; karena menurunkan tekanan PR cair dari tekanan kondensor ke tekanan MP, katup ini juga berfungsi sebagai katup JT. Sebagian cairan menguap (flash) dan suhunya turun.

Masuk: S16. Keluar: S22.

Model:
- $h_{out} = h_{in}\ \text{(isentalpik, tanpa kerja dan panas)}$
- $P_{out} = P_{\mathrm{PR},MP} + \Delta P_{\mathrm{cold}}$
- $(T_{out},\beta) = \mathrm{flash}_{PH}(z_{\mathrm{PR}}, P_{out}, h_{out})$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Pressure drop sisi dingin | 0,2 bar | Sebagian | [JS06] hlm. 1570. |

Hasil:
- Isentalpik: h = −16,355 kJ/mol; P 22,979 → 8,761 bar; T −19,67 → −26,52 °C; uap keluar 5,2 %

Cek:
- ✓ Masuk cair (S16 L, −19,67 °C)
- • Keluar −26,52 °C, β = 5,2 %

Kandidat langkah 4–6: DV tekanan hulu (kondensor), boil-off drum; MV bukaan katup; CV level drum td1 (regulatori); di struktur J&S: superheat uap PR MP = 10 K (aktif).

*v10 memakai satu katup per level tekanan (pr1 untuk MP, pr2 untuk LP); pembagian ke core NG dan core refrigeran mengikuti duty masing-masing core.*

## lv2 · Katup level PR (LP), berfungsi sebagai katup JT

*Lingkup: full 12 (MV; subsistem PR).* Katup level drum td2; karena menurunkan tekanan PR cair dari tekanan kondensor ke tekanan LP, katup ini juga berfungsi sebagai katup JT. Sebagian cairan menguap (flash) dan suhunya turun.

Masuk: S20. Keluar: S23.

Model:
- $h_{out} = h_{in}\ \text{(isentalpik, tanpa kerja dan panas)}$
- $P_{out} = P_{\mathrm{PR},LP} + \Delta P_{\mathrm{cold}}$
- $(T_{out},\beta) = \mathrm{flash}_{PH}(z_{\mathrm{PR}}, P_{out}, h_{out})$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Pressure drop sisi dingin | 0,2 bar | Sebagian | [JS06] hlm. 1570. |

Hasil:
- Isentalpik: h = −19,200 kJ/mol; P 22,479 → 3,109 bar; T −52,33 → −57,50 °C; uap keluar 3,4 %

Cek:
- ✓ Masuk cair (S20 L, −52,33 °C)
- • Keluar −57,50 °C, β = 3,4 %

Kandidat langkah 4–6: DV tekanan hulu (kondensor), boil-off drum; MV bukaan katup; CV level drum td2 (regulatori); di struktur J&S: superheat uap PR LP = 10 K (aktif).

*v10 memakai satu katup per level tekanan (pr1 untuk MP, pr2 untuk LP); pembagian ke core NG dan core refrigeran mengikuti duty masing-masing core.*

## lv3 · Katup level PR (MP), berfungsi sebagai katup JT

*Lingkup: full 12 (MV; subsistem PR).* Katup level drum td3; karena menurunkan tekanan PR cair dari tekanan kondensor ke tekanan MP, katup ini juga berfungsi sebagai katup JT. Sebagian cairan menguap (flash) dan suhunya turun.

Masuk: S17. Keluar: S24.

Model:
- $h_{out} = h_{in}\ \text{(isentalpik, tanpa kerja dan panas)}$
- $P_{out} = P_{\mathrm{PR},MP} + \Delta P_{\mathrm{cold}}$
- $(T_{out},\beta) = \mathrm{flash}_{PH}(z_{\mathrm{PR}}, P_{out}, h_{out})$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Pressure drop sisi dingin | 0,2 bar | Sebagian | [JS06] hlm. 1570. |

Hasil:
- Isentalpik: h = −16,355 kJ/mol; P 22,979 → 8,761 bar; T −19,67 → −26,52 °C; uap keluar 5,2 %

Cek:
- ✓ Masuk cair (S17 L, −19,67 °C)
- • Keluar −26,52 °C, β = 5,2 %

Kandidat langkah 4–6: DV tekanan hulu (kondensor), boil-off drum; MV bukaan katup; CV level drum td3 (regulatori); di struktur J&S: superheat uap PR MP = 10 K (aktif).

*v10 memakai satu katup per level tekanan (pr1 untuk MP, pr2 untuk LP); pembagian ke core NG dan core refrigeran mengikuti duty masing-masing core.*

## lv4 · Katup level PR (LP), berfungsi sebagai katup JT

*Lingkup: full 12 (MV; subsistem PR).* Katup level drum td4; karena menurunkan tekanan PR cair dari tekanan kondensor ke tekanan LP, katup ini juga berfungsi sebagai katup JT. Sebagian cairan menguap (flash) dan suhunya turun.

Masuk: S21. Keluar: S25.

Model:
- $h_{out} = h_{in}\ \text{(isentalpik, tanpa kerja dan panas)}$
- $P_{out} = P_{\mathrm{PR},LP} + \Delta P_{\mathrm{cold}}$
- $(T_{out},\beta) = \mathrm{flash}_{PH}(z_{\mathrm{PR}}, P_{out}, h_{out})$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Pressure drop sisi dingin | 0,2 bar | Sebagian | [JS06] hlm. 1570. |

Hasil:
- Isentalpik: h = −19,200 kJ/mol; P 22,479 → 3,109 bar; T −52,33 → −57,50 °C; uap keluar 3,4 %

Cek:
- ✓ Masuk cair (S21 L, −52,33 °C)
- • Keluar −57,50 °C, β = 3,4 %

Kandidat langkah 4–6: DV tekanan hulu (kondensor), boil-off drum; MV bukaan katup; CV level drum td4 (regulatori); di struktur J&S: superheat uap PR LP = 10 K (aktif).

*v10 memakai satu katup per level tekanan (pr1 untuk MP, pr2 untuk LP); pembagian ke core NG dan core refrigeran mengikuti duty masing-masing core.*

## pr-acc · Akumulator PR

*Lingkup: 1-3 + cek.* Akumulator PR menampung PR yang sudah terkondensasi. Inventori cair di akumulator menentukan muatan aktif (active charge) loop PR, yang ikut menentukan tekanan loop [JS06].

Masuk: S13. Keluar: S14.

Model:
- $\frac{dM}{dt} = F_{in}-F_{out} = 0\ \text{(steady)}$
- $M_{\mathrm{loop}} = \sum_{\mathrm{alat}} \rho V \ \text{(menentukan tekanan; tidak dimodelkan di v10)}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |

Hasil:
- Massa: 506,7 kg/s masuk = keluar (level tetap, dM/dt = 0)
- Cair jenuh pada 12,00 °C, 23,479 bar (batas kondensasi pr.cond aktif)

Cek:
- ✓ Keluar cair jenuh pada 12 °C (batas kondensasi pr.cond aktif)
- • Harga bayangan pr.cond 218,3 USD/jam per bar: tekanan discharge PR ditentukan oleh syarat kondensasi pada 12 °C

*Inventori dan komposisi loop PR berubah di sini bila ada make-up (FF-3) dan outlet.*

## pr-aux1 · Flash drum PR dengan side exchanger (fungsi belum dikonfirmasi)

*Lingkup: terbuka.* Flash drum PR dengan side exchanger pada jalur PR cair dari akumulator ke drum thermosiphon. Fungsinya belum dikonfirmasi (D1); kemungkinan subcooler/economizer PR cair. Tidak dimodelkan di v10.

Masuk: -. Keluar: -.

Model:
- $\text{belum ada model}$

Hasil:
- Aliran yang lewat di P&ID: 2.343,2 mol/s PR cair (ke td1/td2)

Cek:
- • Aliran yang lewat di P&ID: 2.343,2 mol/s PR cair (ke td1/td2)

*Pertanyaan terbuka ke Pak Risvan.*

## pr-aux2 · Flash drum PR dengan side exchanger (fungsi belum dikonfirmasi)

*Lingkup: terbuka.* Flash drum PR dengan side exchanger pada jalur PR cair dari akumulator ke drum thermosiphon. Fungsinya belum dikonfirmasi (D1); kemungkinan subcooler/economizer PR cair. Tidak dimodelkan di v10.

Masuk: -. Keluar: -.

Model:
- $\text{belum ada model}$

Hasil:
- Aliran yang lewat di P&ID: 12.633,3 mol/s PR cair (ke td3/td4)

Cek:
- • Aliran yang lewat di P&ID: 12.633,3 mol/s PR cair (ke td3/td4)

*Pertanyaan terbuka ke Pak Risvan.*

## pr-c1 · Desuperheater/kondensor air laut PR (1)

*Lingkup: full 12 (subsistem PR).* Mendinginkan uap PR panas dari discharge kompresor sampai titik embunnya (desuperheating). Uap tetap uap.

Masuk: S11. Keluar: S12.

Model:
- $Q = F_{\mathrm{PR}}\,(h_{in}-h_{out})$
- $Q = \dot m_{\mathrm{sw}}\,c_p\,(T_{\mathrm{sw,out}}-T_{\mathrm{sw,in}})$
- $T_{out} = T_{\mathrm{dew}}(z_{\mathrm{PR}},P)\ \text{[ASUMSI batas pr-c1/pr-c2]}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Suhu keluar sisi proses | 12 °C | Sebagian | Basis Statoil: gas dan refrigeran 12 °C di seksi dingin [J03]. Air laut 3–9 °C [TS20], titik tengah 6 °C [ASUMSI]. |
| Pressure drop seawater cooler | 0,5 bar | Sebagian | [JS06] hlm. 1570, untuk model mereka. |
| Batas pr-c1/pr-c2 | titik embun | Belum | Asumsi peta ini (D4). |
| Suhu air laut keluar maksimum | 15 °C | Terkonfirmasi | [SFT04] |
| c_p air laut | 3995 J/(kg K) | Terkonfirmasi | [SH10] |

Hasil:
- Q = 14.976,4 × (1,061 − (−2,197)) / 1000 = 48,797 MW
- Air laut minimum: 1357 kg/s = 4767 m3/jam

Cek:
- • 68,20 → 24,85 °C, Q = 48,797 MW
- • Air laut minimum 1,357 kg/s

Kandidat langkah 4–6: DV suhu air laut; MV laju air laut; CV suhu PR keluar (sw1: pendinginan maksimum, aktif [JS06]).

*v10 menggabungkan kedua cooler (D4).*

## pr-c2 · Kondensor air laut PR (2)

*Lingkup: full 12 (subsistem PR).* Mengondensasikan PR dari uap jenuh menjadi cair jenuh pada 12 °C. Panas laten dibuang ke air laut; ini cooler dengan beban terbesar di kilang.

Masuk: S12. Keluar: S13.

Model:
- $Q = F_{\mathrm{PR}}\,(h_{in}-h_{out})$
- $Q = \dot m_{\mathrm{sw}}\,c_p\,(T_{\mathrm{sw,out}}-T_{\mathrm{sw,in}})$
- $T_{out} = 12\ ^\circ\mathrm{C},\quad \beta_{out} = 0\ \text{(terkondensasi penuh)}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Suhu keluar sisi proses | 12 °C | Sebagian | Basis Statoil: gas dan refrigeran 12 °C di seksi dingin [J03]. Air laut 3–9 °C [TS20], titik tengah 6 °C [ASUMSI]. |
| Pressure drop seawater cooler | 0,5 bar | Sebagian | [JS06] hlm. 1570, untuk model mereka. |
| Batas pr-c1/pr-c2 | titik embun | Belum | Asumsi peta ini (D4). |
| Suhu air laut keluar maksimum | 15 °C | Terkonfirmasi | [SFT04] |
| c_p air laut | 3995 J/(kg K) | Terkonfirmasi | [SH10] |

Hasil:
- Q = 14.976,4 × (−2,197 − (−13,019)) / 1000 = 162,071 MW
- Air laut minimum: 4508 kg/s = 15832 m3/jam
- Total pr-c1 + pr-c2 = 210,869 MW (v10 swDuty.pr = 210,869 MW)

Cek:
- • 24,85 → 12,00 °C, Q = 162,071 MW
- • Air laut minimum 4,508 kg/s
- ✓ PR keluar cair (S13 L)

Kandidat langkah 4–6: DV suhu air laut; MV laju air laut; CV suhu PR keluar (sw1: pendinginan maksimum, aktif [JS06]).

*v10 menggabungkan kedua cooler (D4).*

## pr-sd-mp · Suction drum PR, MP

*Lingkup: 1-3 + cek.* Suction drum (knock-out) PR MP: menahan tetesan cairan agar tidak masuk kompresor. Pada titik desain tidak ada cairan.

Masuk: S28. Keluar: S36.

Model:
- $F_{out} = F_{in},\quad L_{\mathrm{drain}} = 0$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Superheat minimum di suction | 10 K | Sebagian | Kendala model [JS06]; nilai kilang tidak diketahui. |

Hasil:
- Uap kering 9.529,4 mol/s pada −1,33 °C, 8,561 bar; cairan dikeluarkan = 0

Cek:
- ✓ Uap kering, superheat 10,0 K ≥ 10 K

## pr-sd-lp · Suction drum PR, LP

*Lingkup: 1-3 + cek.* Suction drum (knock-out) PR LP: menahan tetesan cairan agar tidak masuk kompresor. Pada titik desain tidak ada cairan. Make-up dari System 27 (FF-3) masuk di header sebelum drum ini.

Masuk: S31, S34. Keluar: S35.

Model:
- $F_{out} = F_{in} + F_{\mathrm{S34}},\quad L_{\mathrm{drain}} = 0$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Superheat minimum di suction | 10 K | Sebagian | Kendala model [JS06]; nilai kilang tidak diketahui. |

Hasil:
- Uap kering 5.447,0 mol/s pada −31,22 °C, 2,909 bar; cairan dikeluarkan = 0

Cek:
- ✓ Uap kering, superheat 10,0 K ≥ 10 K

## pr-k1 · Kompresor PR, casing LP

*Lingkup: full 12 (subsistem PR).* Casing LP kompresor PR: menaikkan uap PR LP ke tekanan MP.

Masuk: S35. Keluar: S37.

Model:
- $s(T_{2s},P_2,z) = s(T_1,P_1,z)$
- $h_2 = h_1 + \frac{h_{2s}-h_1}{\eta_s}$
- $W = F\,(h_2-h_1)$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Efisiensi isentropik ηs | 0,82 | Belum | Asumsi v10. Jensen (2003) memakai 0,75 [J03], J&S memakai 0,90 [JS06]. Pada 0,90 kilang butuh 127,1 MW, sama dengan 127 MW [OGJ07]. |

Hasil:
- P2/P1 = 8,561 / 2,909 = 2,943
- W = F (h2 − h1) = 5.447,0 × (−0,657 − (−3,343)) / 1000 = 14,632 MW (ηs = 0,82)
- Suhu −31,22 → 24,85 °C

Cek:
- • P2/P1 = 2,94; W = 14,632 MW; −31,22 → 24,85 °C
- ✓ Suction uap kering, superheat 10,0 K
- ✓ Volume suction 35,6 m3/s; SATE 2007: 36 m3/s untuk kompresor PR [SATE07]

Kandidat langkah 4–6: DV beban precooler, suhu air laut; MV kecepatan motor pr-m (bersama casing HP); CV tekanan PR LP atau suhu NG setelah LP (kandidat SOC).

## pr-k2 · Kompresor PR, casing MP/HP (dengan titik campur)

*Lingkup: full 12 (subsistem PR).* Casing MP/HP kompresor PR. Discharge casing LP bercampur dengan uap MP (side stream) di dalam casing, lalu dinaikkan ke tekanan kondensor.

Masuk: S37, S36. Keluar: S11.

Model:
- $F_{\mathrm{S38}}\,h_{\mathrm{S38}} = F_{\mathrm{S37}}\,h_{\mathrm{S37}} + F_{\mathrm{S36}}\,h_{\mathrm{S36}}\ \text{(campur di side inlet)}$
- $s(T_{2s},P_2,z) = s(T_1,P_1,z)$
- $h_2 = h_1 + \frac{h_{2s}-h_1}{\eta_s}$
- $W = F\,(h_2-h_1)$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Efisiensi isentropik ηs | 0,82 | Belum | Asumsi v10. Jensen (2003) memakai 0,75 [J03], J&S memakai 0,90 [JS06]. Pada 0,90 kilang butuh 127,1 MW, sama dengan 127 MW [OGJ07]. |

Hasil:
- Campur: (5.447,0 × −0,657 + 9.529,4 × −2,244) / 14.976,4 = −1,667 kJ/mol → 8,30 °C (S38)
- P2/P1 = 23,979 / 8,561 = 2,801
- W = F (h2 − h1) = 14.976,4 × (1,061 − (−1,667)) / 1000 = 40,856 MW (ηs = 0,82)
- Suhu 8,30 → 68,20 °C

Cek:
- • P2/P1 = 2,80; W = 40,856 MW; 8,30 → 68,20 °C
- ✓ Suction uap kering, superheat 19,6 K
- • Volume suction tahap HP 36,4 m3/s

Kandidat langkah 4–6: DV sama dengan pr-k1; MV kecepatan motor pr-m; CV tekanan PR MP atau suhu NG setelah MP (kandidat SOC).

## pr-m · Motor listrik (SC, JC)

*Lingkup: di dalam subsistem kompresor.* Motor listrik sinkron berkecepatan variabel yang memutar kompresor PR; dikendalikan kecepatan (SC) dan daya (JC). Listrik dari power island.

Masuk: -. Keluar: -.

Model:
- $W_{\mathrm{poros}} \le P_{\mathrm{rating}},\qquad P_e = \frac{W_{\mathrm{poros}}}{\eta_m}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Efisiensi motor | 0,97 | Belum | Asumsi v10 [V10]. |
| Rating (daya poros) | 65 MW | Sebagian | Siemens (2020): motor "with an output of 65 MW", 2 × 65 + 32 MW; IEC 60034-1 (5.5.3): rated output motor = daya mekanis di poros. [SATE07] Tabel 1 menulis "Driver rating (MWe)": cara baca dikonfirmasi ke pembimbing. |

Hasil:
- Daya poros = 14,632 + 40,856 = 55,488 MW; listrik = poros / 0,97 = 57,204 MWe; rating 65 MWe; sisa 7,796 MWe

Cek:
- ✓ Poros 55,488 MW dari 65 MW (listrik 57,204 MWe)
- ✓ Statoil 2002: beban 57 MW [ST02]; model 55,5 MW

Kandidat langkah 4–6: DV —; MV setpoint kecepatan; CV lihat kompresor.

## lr-k · Kompresor LR

*Lingkup: full 12 (subsistem LR).* Kompresor LR: menaikkan uap LR dari tekanan shell lchx ke tekanan tinggi LR.

Masuk: S48. Keluar: S39.

Model:
- $s(T_{2s},P_2,z) = s(T_1,P_1,z)$
- $h_2 = h_1 + \frac{h_{2s}-h_1}{\eta_s}$
- $W = F\,(h_2-h_1)$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Efisiensi isentropik ηs | 0,82 | Belum | Asumsi v10. Jensen (2003) memakai 0,75 [J03], J&S memakai 0,90 [JS06]. Pada 0,90 kilang butuh 127,1 MW, sama dengan 127 MW [OGJ07]. |

Hasil:
- P2/P1 = 20,439 / 2,063 = 9,908
- W = F (h2 − h1) = 5.605,2 × (1,493 − (−4,216)) / 1000 = 32,000 MW (ηs = 0,82)
- Suhu −60,37 → 70,42 °C

Cek:
- • P2/P1 = 9,91; W = 32,000 MW; −60,37 → 70,42 °C
- ✓ Suction uap kering, superheat 10,0 K
- ✓ Volume suction 46,1 m3/s; SATE 2007: 42 m3/s [SATE07]
- • Rasio tekanan 9,91 dalam satu casing: tinggi; susunan tahap aktual belum diketahui

Kandidat langkah 4–6: DV beban lchx, suhu air laut; MV kecepatan lr-m (pada batas 32 MW daya poros); CV daya motor LR = maksimum (aktif) atau suhu NG setelah lchx.

## lr-m · Motor listrik (SC, JC)

*Lingkup: di dalam subsistem kompresor.* Motor listrik sinkron berkecepatan variabel yang memutar kompresor LR; dikendalikan kecepatan (SC) dan daya (JC). Listrik dari power island.

Masuk: -. Keluar: -.

Model:
- $W_{\mathrm{poros}} \le P_{\mathrm{rating}},\qquad P_e = \frac{W_{\mathrm{poros}}}{\eta_m}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Efisiensi motor | 0,97 | Belum | Asumsi v10 [V10]. |
| Rating (daya poros) | 32 MW | Sebagian | Siemens (2020): motor "with an output of 65 MW", 2 × 65 + 32 MW; IEC 60034-1 (5.5.3): rated output motor = daya mekanis di poros. [SATE07] Tabel 1 menulis "Driver rating (MWe)": cara baca dikonfirmasi ke pembimbing. |

Hasil:
- Daya poros = 32,000 = 32,000 MW; listrik = poros / 0,97 = 32,990 MWe; rating 32 MWe; sisa −0,990 MWe

Cek:
- ✓ Poros 32,000 MW dari 32 MW (listrik 32,990 MWe)
- ✓ Statoil 2002: beban 32 MW [ST02]; model 32,0 MW
- • Batas motor LR aktif; harga bayangan 32,7 USD/jam per MWe listrik

Kandidat langkah 4–6: DV —; MV setpoint kecepatan; CV lihat kompresor.

## lr-c · Seawater cooler LR

*Lingkup: full 12 (subsistem LR).* Seawater cooler LR: mendinginkan LR panas dari discharge kompresor ke 12 °C. LR tetap uap (mengembun baru di precooler).

Masuk: S39. Keluar: S40.

Model:
- $Q = F_{\mathrm{LR}}\,(h_{in}-h_{out})$
- $T_{out} = 12\ ^\circ\mathrm{C}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Suhu keluar sisi proses | 12 °C | Sebagian | Basis Statoil: gas dan refrigeran 12 °C di seksi dingin [J03]. Air laut 3–9 °C [TS20], titik tengah 6 °C [ASUMSI]. |
| Pressure drop seawater cooler | 0,5 bar | Sebagian | [JS06] hlm. 1570, untuk model mereka. |
| Suhu air laut keluar maksimum | 15 °C | Terkonfirmasi | [SFT04] |
| c_p air laut | 3995 J/(kg K) | Terkonfirmasi | [SH10] |

Hasil:
- Q = 5.605,2 × (1,493 − (−2,033)) / 1000 = 19,766 MW
- Air laut minimum: 550 kg/s = 1931 m3/jam

Cek:
- • 70,42 → 12,00 °C, Q = 19,766 MW, air laut minimum 550 kg/s
- ✓ Keluar uap (S40 V)

Kandidat langkah 4–6: DV suhu air laut; MV laju air laut; CV suhu LR keluar (sw2, aktif).

## lr-sd · Suction drum LR

*Lingkup: 1-3 + cek.* Suction drum LR: knock-out sebelum kompresor LR.

Masuk: S47. Keluar: S48.

Model:
- $F_{out}=F_{in},\quad L_{\mathrm{drain}} = 0$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Superheat minimum di suction | 10 K | Sebagian | Kendala model [JS06]; nilai kilang tidak diketahui. |

Hasil:
- Uap kering 5.605,2 mol/s pada −60,37 °C, 2,063 bar; cairan = 0

Cek:
- ✓ Uap kering, superheat 10,0 K

## lchx · Liquefaction SWHE (tube NG, LR, SR; LR menguap di shell)

*Lingkup: full 12 (equipment/04).* Spiral-wound heat exchanger (SWHE) liquefaction. Tiga aliran di sisi tube didinginkan: gas alam mengembun menjadi cair, LR cair didinginkan lanjut (subcooled), dan SR yang dua fasa menjadi cair. Di sisi shell, LR setelah katup JT menguap dan keluar superheated ke kompresor LR. Tekanan NG di tube sekitar 60 bar.

Masuk: S04, S42, S54, S45, S46. Keluar: S07, S43, S55, S47.

Model:
- $\sum_{s\in\{\mathrm{NG},\mathrm{LR},\mathrm{SR}\}} F_s\,(h_{s,in}-h_{s,out}) = Q = F_{\mathrm{LR}}\,h_{\mathrm{S47}} - V h_{\mathrm{S45}} - L h_{\mathrm{S46}}$
- $\text{Node }j:\ T_{h,j}-T_{c,j}\ge\Delta T_{\min},\quad UA = \sum_j \frac{Q/N}{\mathrm{LMTD}_j}\le UA_{\max}$
- $T_{\mathrm{S47}} \ge T_{\mathrm{dew}} + 10\ \mathrm{K}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Pressure drop sisi panas per seksi | 0,5 bar | Sebagian | [JS06] hlm. 1570. |
| Pressure drop sisi dingin | 0,2 bar | Sebagian | [JS06] hlm. 1570. |
| Approach minimum di setiap node | 2 K | Sebagian | 1–2 K untuk exchanger modern [DTU]; 2 K dipilih di v10. |
| Jumlah interval duty sama | 8 | Belum | Pilihan numerik v10; pinch diperiksa di setiap node. |
| Batas UA (ukuran alat tetap) | 1,08 × UA titik desain | Belum | Asumsi v10 (area.json): luas alat tidak diketahui. |
| UA LCHX (hasil / batas) | 12,282 / 12,282 MW/K | hasil | mode_I.json |

Hasil:
- Tube NG: S04 → S07, 10.327,5 mol/s × (−5,195 − (−9,804)) kJ/mol = 47,600 MW
- Tube LR: S42 → S43, 5.605,2 mol/s × (−16,680 − (−19,150)) kJ/mol = 13,846 MW
- Tube SR: S54 → S55, 6.110,3 mol/s × (−8,558 − (−12,201)) kJ/mol = 22,262 MW
- Total tube = 83,708 MW; shell: 5.605,2 × −4,216 − (369,1 × −4,666 + 5.236,1 × −20,171) = 83,708 MW
- UA v10 12,282 MW/K (aktif), approach minimum 3,71 K

Cek:
- ✓ NG keluar cair (S07 L)
- ✓ LR keluar tube cair (S43 L)
- ✓ SR keluar tube cair (S55 L)
- ✓ Approach minimum 3,71 K ≥ 2 K
- • UA pada batas; harga bayangan 79,4 USD/jam per MW/K
- ✓ Suhu NG keluar −85,4 °C; Statoil −80 °C [OGJ07]

Kandidat langkah 4–6: DV suhu NG masuk, laju gas; MV kecepatan lr-k, katup lr-jt, (FF-1); CV suhu NG setelah lchx (usulan J&S: T_NG2), superheat LR.

*Model 12 langkah penuh pada basis lain ada di equipment/04.*

## lr-drum · Separator LR setelah katup JT

*Lingkup: 1-3 + cek.* Separator LR setelah katup JT: memisahkan uap dan cairan supaya keduanya bisa disebar merata ke bundel tube lchx lewat distributor masing-masing. Kedua fasa bergabung lagi di shell.

Masuk: S44. Keluar: S45, S46.

Model:
- $F = V + L$
- $F z_i = V y_i + L x_i$
- $y_i = K_i(T,P,x,y)\, x_i\ \text{(kesetimbangan fugasitas PR)}$
- $h_F = \beta h_V + (1-\beta) h_L\ \text{(adiabatik)}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |

Hasil:
- F = V + L: 5.605,2 = 369,1 + 5.236,1 mol/s (β = 6,59 %)
- Uap y (N2/C1/C2/C3) = 0,0000 / 0,6693 / 0,3298 / 0,0009
- Cair x = 0,0000 / 0,0504 / 0,9141 / 0,0354

Cek:
- • F = V + L: 5.605,2 = 369,1 + 5.236,1 mol/s (β = 6,59 %)
- • Uap kaya C1, cairan kaya C2: pembagian komponen di drum ini relevan untuk outlet atau make-up selektif

*D6.*

## lr-jt · Katup JT LR

*Lingkup: full 12 (MV; subsistem LR).* Katup JT LR: menurunkan tekanan LR cair subcooled ke tekanan shell lchx. Suhu turun karena flash sebagian.

Masuk: S43. Keluar: S44.

Model:
- $h_{out}=h_{in}$
- $P_{out} = P_{\mathrm{LR,low}} + \Delta P_{\mathrm{cold}}$
- $(T_{out},\beta) = \mathrm{flash}_{PH}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Pressure drop sisi dingin | 0,2 bar | Sebagian | [JS06] hlm. 1570. |

Hasil:
- Isentalpik: h = −19,150 kJ/mol; P 18,439 → 2,263 bar; T −85,40 → −93,48 °C; uap 6,6 %

Cek:
- • 18,439 → 2,263 bar, −85,40 → −93,48 °C, β = 6,6 %
- ✓ Masuk cair (S43 L)

Kandidat langkah 4–6: DV laju LR, suhu tube; MV bukaan katup; CV superheat LR keluar shell = 10 K (sh3, aktif).

*v10: katup lr.*

## sr-k1 · Kompresor SR, tingkat 1

*Lingkup: full 12 (subsistem SR).* Kompresor SR tingkat 1: menaikkan uap SR dari tekanan shell schx ke tekanan menengah SR.

Masuk: S63. Keluar: S49.

Model:
- $s(T_{2s},P_2,z) = s(T_1,P_1,z)$
- $h_2 = h_1 + \frac{h_{2s}-h_1}{\eta_s}$
- $W = F\,(h_2-h_1)$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Efisiensi isentropik ηs | 0,82 | Belum | Asumsi v10. Jensen (2003) memakai 0,75 [J03], J&S memakai 0,90 [JS06]. Pada 0,90 kilang butuh 127,1 MW, sama dengan 127 MW [OGJ07]. |

Hasil:
- P2/P1 = 30,818 / 2,126 = 14,495
- W = F (h2 − h1) = 6.110,3 × (2,305 − (−4,330)) / 1000 = 40,543 MW (ηs = 0,82)
- Suhu −88,21 → 93,46 °C

Cek:
- • P2/P1 = 14,50; W = 40,544 MW; −88,21 → 93,46 °C
- ✓ Suction uap kering, superheat 10,0 K
- ✓ Volume suction 43,0 m3/s; SATE 2007: 42 m3/s [SATE07]
- • Rasio tekanan 14,50 pada satu tingkat: sangat tinggi; susunan aktual belum diketahui (tekanan menengah adalah variabel optimasi)
- • Suhu discharge 93,5 °C

Kandidat langkah 4–6: DV beban schx, suhu air laut; MV kecepatan sr-m; CV suhu LNG = −155 °C (tc1, aktif).

## sr-k2 · Kompresor SR, tingkat 2

*Lingkup: full 12 (subsistem SR).* Kompresor SR tingkat 2: dari tekanan menengah (setelah intercooler) ke tekanan tinggi SR.

Masuk: S50. Keluar: S51.

Model:
- $s(T_{2s},P_2,z) = s(T_1,P_1,z)$
- $h_2 = h_1 + \frac{h_{2s}-h_1}{\eta_s}$
- $W = F\,(h_2-h_1)$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Efisiensi isentropik ηs | 0,82 | Belum | Asumsi v10. Jensen (2003) memakai 0,75 [J03], J&S memakai 0,90 [JS06]. Pada 0,90 kilang butuh 127,1 MW, sama dengan 127 MW [OGJ07]. |

Hasil:
- P2/P1 = 60,000 / 30,318 = 1,979
- W = F (h2 − h1) = 6.110,3 × (0,483 − (−1,397)) / 1000 = 11,487 MW (ηs = 0,82)
- Suhu 12,00 → 67,38 °C

Cek:
- • P2/P1 = 1,98; W = 11,487 MW; 12,00 → 67,38 °C
- ✓ Suction uap kering, superheat 54,8 K
- ✓ Tekanan tinggi SR = 60 bar (batas atas aktif; harga bayangan 7,6 USD/jam per bar). SWHE sekitar 60 bar [OGJ07]

Kandidat langkah 4–6: DV —; MV kecepatan sr-m (satu poros dengan tingkat 1); CV tekanan menengah SR (usulan J&S: P_SUB,m; kandidat SOC).

## sr-m · Motor listrik (SC, JC)

*Lingkup: di dalam subsistem kompresor.* Motor listrik sinkron berkecepatan variabel yang memutar kompresor SR; dikendalikan kecepatan (SC) dan daya (JC). Listrik dari power island.

Masuk: -. Keluar: -.

Model:
- $W_{\mathrm{poros}} \le P_{\mathrm{rating}},\qquad P_e = \frac{W_{\mathrm{poros}}}{\eta_m}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Efisiensi motor | 0,97 | Belum | Asumsi v10 [V10]. |
| Rating (daya poros) | 65 MW | Sebagian | Siemens (2020): motor "with an output of 65 MW", 2 × 65 + 32 MW; IEC 60034-1 (5.5.3): rated output motor = daya mekanis di poros. [SATE07] Tabel 1 menulis "Driver rating (MWe)": cara baca dikonfirmasi ke pembimbing. |

Hasil:
- Daya poros = 40,543 + 11,487 = 52,030 MW; listrik = poros / 0,97 = 53,639 MWe; rating 65 MWe; sisa 11,361 MWe

Cek:
- ✓ Poros 52,030 MW dari 65 MW (listrik 53,639 MWe)
- ✓ Statoil 2002: beban 55 MW [ST02]; model 52,0 MW

Kandidat langkah 4–6: DV —; MV setpoint kecepatan; CV lihat kompresor.

## sr-ic · Intercooler air laut SR

*Lingkup: full 12 (subsistem SR).* Intercooler air laut SR: mendinginkan SR ke 12 °C di antara dua tingkat kompresi. SR tetap uap.

Masuk: S49. Keluar: S50.

Model:
- $Q = F_{\mathrm{SR}}\,(h_{in}-h_{out})$
- $T_{out}=12\ ^\circ\mathrm{C}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Suhu keluar sisi proses | 12 °C | Sebagian | Basis Statoil: gas dan refrigeran 12 °C di seksi dingin [J03]. Air laut 3–9 °C [TS20], titik tengah 6 °C [ASUMSI]. |
| Pressure drop seawater cooler | 0,5 bar | Sebagian | [JS06] hlm. 1570, untuk model mereka. |
| Suhu air laut keluar maksimum | 15 °C | Terkonfirmasi | [SFT04] |
| c_p air laut | 3995 J/(kg K) | Terkonfirmasi | [SH10] |

Hasil:
- Q = 6.110,3 × (2,305 − (−1,397)) / 1000 = 22,619 MW
- Air laut minimum: 629 kg/s = 2210 m3/jam

Cek:
- • 93,46 → 12,00 °C, Q = 22,619 MW, air laut minimum 629 kg/s
- ✓ Keluar uap
- ✓ Kendala v10: intercooler tidak boleh memanaskan (T discharge tingkat 1 ≥ suhu air laut)

Kandidat langkah 4–6: DV suhu air laut; MV laju air laut; CV suhu SR keluar (sw3, aktif).

## sr-ac · Aftercooler air laut SR

*Lingkup: full 12 (subsistem SR).* Aftercooler air laut SR: mendinginkan SR ke 12 °C setelah tingkat 2, sebelum precooler. SR tetap uap.

Masuk: S51. Keluar: S52.

Model:
- $Q = F_{\mathrm{SR}}\,(h_{in}-h_{out})$
- $T_{out}=12\ ^\circ\mathrm{C}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Suhu keluar sisi proses | 12 °C | Sebagian | Basis Statoil: gas dan refrigeran 12 °C di seksi dingin [J03]. Air laut 3–9 °C [TS20], titik tengah 6 °C [ASUMSI]. |
| Pressure drop seawater cooler | 0,5 bar | Sebagian | [JS06] hlm. 1570, untuk model mereka. |
| Suhu air laut keluar maksimum | 15 °C | Terkonfirmasi | [SFT04] |
| c_p air laut | 3995 J/(kg K) | Terkonfirmasi | [SH10] |

Hasil:
- Q = 6.110,3 × (0,483 − (−2,334)) / 1000 = 17,211 MW
- Air laut minimum: 479 kg/s = 1681 m3/jam

Cek:
- • 67,38 → 12,00 °C, Q = 17,211 MW, air laut minimum 479 kg/s
- ✓ Keluar uap

Kandidat langkah 4–6: DV suhu air laut; MV laju air laut; CV suhu SR keluar (sw4, aktif).

## sr-sd · Suction drum SR

*Lingkup: 1-3 + cek.* Suction drum SR: knock-out sebelum tingkat 1.

Masuk: S62. Keluar: S63.

Model:
- $F_{out}=F_{in},\quad L_{\mathrm{drain}}=0$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Superheat minimum di suction | 10 K | Sebagian | Kendala model [JS06]; nilai kilang tidak diketahui. |

Hasil:
- Uap kering 6.110,3 mol/s pada −88,21 °C, 2,126 bar; cairan = 0

Cek:
- ✓ Uap kering, superheat 10,0 K

## schx · Subcooling SWHE (tube NG, SR; SR menguap di shell)

*Lingkup: full 12 (equipment/05).* Spiral-wound heat exchanger (SWHE) subcooling. Di sisi tube, LNG cair didinginkan lanjut ke −155 °C dan SR cair juga. Di sisi shell, SR setelah ekspansi menguap dan keluar superheated ke kompresor SR. Produk LNG keluar pada sekitar 60 bar, N2 masih di dalamnya.

Masuk: S07, S55, S60, S61. Keluar: S10, S56, S62.

Model:
- $\sum_{s\in\{\mathrm{NG},\mathrm{SR}\}} F_s\,(h_{s,in}-h_{s,out}) = Q = F_{\mathrm{SR}}\,h_{\mathrm{S62}} - V h_{\mathrm{S60}} - L h_{\mathrm{S61}}$
- $\text{Node }j:\ T_{h,j}-T_{c,j}\ge\Delta T_{\min},\quad UA\le UA_{\max}$
- $T_{\mathrm{S10}}\le -155\ ^\circ\mathrm{C}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Pressure drop sisi panas per seksi | 0,5 bar | Sebagian | [JS06] hlm. 1570. |
| Pressure drop sisi dingin | 0,2 bar | Sebagian | [JS06] hlm. 1570. |
| Approach minimum di setiap node | 2 K | Sebagian | 1–2 K untuk exchanger modern [DTU]; 2 K dipilih di v10. |
| Jumlah interval duty sama | 8 | Belum | Pilihan numerik v10; pinch diperiksa di setiap node. |
| Batas UA (ukuran alat tetap) | 1,08 × UA titik desain | Belum | Asumsi v10 (area.json): luas alat tidak diketahui. |
| UA SCHX (hasil / batas) | 9,614 / 9,614 MW/K | hasil | mode_I.json |
| Suhu LNG maksimum | −155 °C | Terkonfirmasi | [JS06], [OGJ07] |

Hasil:
- Tube NG: S07 → S10, 10.327,5 mol/s × (−9,804 − (−14,461)) kJ/mol = 48,094 MW
- Tube SR: S55 → S56, 6.110,3 mol/s × (−12,201 − (−16,543)) kJ/mol = 26,527 MW
- Total tube = 74,621 MW; shell: 74,621 MW
- UA v10 9,614 MW/K (aktif), approach minimum 2,81 K

Cek:
- ✓ LNG cair −155 °C (S10 L)
- ✓ Approach minimum 2,81 K ≥ 2 K
- • Batas suhu LNG aktif; harga bayangan 242,1 USD/jam per K: setiap 1 K lebih dingin dari perlu memakan biaya sebesar ini
- • UA pada batas; harga bayangan 163,2 USD/jam per MW/K

Kandidat langkah 4–6: DV laju gas, suhu NG masuk; MV kecepatan sr-m, katup sr-byp, (FF-2); CV suhu LNG (aktif), superheat SR.

*Model 12 langkah penuh pada basis lain ada di equipment/05.*

## sr-drum · Separator SR setelah expander/JT

*Lingkup: 1-3 + cek.* Separator SR setelah expander/katup JT: memisahkan uap dan cairan sebelum didistribusikan ke shell schx (25-VD-114 [HAV23], tag kemungkinan).

Masuk: S58, S59. Keluar: S60, S61.

Model:
- $F = V + L$
- $F z_i = V y_i + L x_i$
- $y_i = K_i x_i\ \text{(PR)}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |

Hasil:
- F = V + L: 6.110,3 = 399,7 + 5.710,6 mol/s (β = 6,54 %)
- Uap y = 0,6142 / 0,3855 / 0,0003 / 0,0000
- Cair x = 0,0365 / 0,6672 / 0,2963 / 0,0000

Cek:
- • F = V + L: 6.110,3 = 399,7 + 5.710,6 mol/s (β = 6,54 %)
- • Uap kaya N2 (y_N2 = 0,6155): vent uap di sini akan membuang N2 lebih dulu (relevan untuk outlet SR)

*D6.*

## sr-exp · Liquid expander SR dengan generator

*Lingkup: full 12 (subsistem SR).* Liquid expander SR dengan generator (25-CT-101 [HAV23]): menurunkan tekanan SR cair sambil menghasilkan kerja, sehingga cairan keluar lebih dingin dan fraksi uap lebih kecil dibanding katup.

Masuk: S57. Keluar: S59.

Model:
- $h_{2s} = h(P_2, s_1)$
- $h_2 = h_1 - \eta_{\mathrm{exp}}\,(h_1-h_{2s})$
- $W_{\mathrm{exp}} = F\,(h_1-h_2)$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Efisiensi expander | 0,76 | Belum | Uji terpisah v10 (docs/09) [ASUMSI]. |

Hasil:
- Aliran 0 pada basis v10 (D5). Uji terpisah: model/v10/docs/09.md.

Cek:
- • Aliran 0 pada basis terpadu v10 (D5)

Kandidat langkah 4–6: DV —; MV kecepatan/beban generator; CV superheat SR (bersama sr-byp).

*D5.*

## sr-byp · Katup bypass JT SR

*Lingkup: full 12 (MV; subsistem SR).* Katup bypass JT SR (25-PV-1282B [HAV23]), paralel dengan expander. Di basis v10 seluruh SR lewat katup ini.

Masuk: S56. Keluar: S58.

Model:
- $h_{out}=h_{in}$
- $P_{out}=P_{\mathrm{SR,low}}+\Delta P_{\mathrm{cold}}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Persamaan keadaan | Peng–Robinson | Terkonfirmasi | Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06]. |
| Pressure drop sisi dingin | 0,2 bar | Sebagian | [JS06] hlm. 1570. |

Hasil:
- Isentalpik: h = −16,543 kJ/mol; P 57,500 → 2,326 bar; T −155,00 → −158,97 °C; uap 6,5 %

Cek:
- • 57,500 → 2,326 bar, −155,00 → −158,97 °C, β = 6,5 %
- ✓ Masuk cair (S56 L)

Kandidat langkah 4–6: DV laju SR; MV bukaan katup; CV superheat SR keluar shell = 10 K (sh4, aktif).

*v10: katup sr.*

## ff-1 + rv-1 · Ratio control FF-1

*Lingkup: full 12 (di subsistem loop).* Ratio control make-up loop LR: satu katup di jalur make-up, setpoint aliran = rasio × aliran sirkulasi loop (wild). Make-up masuk di masukan tube LR di lchx. Pada basis v10 rasionya nol, jadi komposisi loop tetap. Inilah jalur yang mengubah komposisi refrigeran (fase 2c).

Masuk: S05. Keluar: S06.

Model:
- $\dot m_{\mathrm{mk}} = R\cdot F_{\mathrm{wild}}$
- $\frac{dM}{dt} = \dot m_{\mathrm{mk}} - \dot m_{\mathrm{out}}$
- $\frac{d(M x_i)}{dt} = \dot m_{\mathrm{mk}} z_i - \dot m_{\mathrm{out}} y_i$
- $\text{Steady: } z_i = y_i \text{ bila make-up kontinu; komposisi loop berpindah ke arah } z$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Komposisi sumber | 0,0181 / 0,9462 / 0,0280 / 0,0077 | Sebagian | NG umpan [J03] |
| Outlet loop | belum diketahui | Belum | "perlu identifikasi outletnya" [P27] |

Hasil:
- Aliran wild (sirkulasi) = 5.605,2 mol/s (S47); rasio make-up = 0 pada basis v10; aliran make-up = 0
- Komposisi sumber (N2/C1/C2/C3) = 0,0181 / 0,9462 / 0,0280 / 0,0077

Cek:
- • Aliran wild 5,605,2 mol/s (S47)
- • Aliran make-up 0 pada basis v10
- • Setelah katup: 18,939 bar, −91,33 °C, fasa 2P (β = 0,972)

Kandidat langkah 4–6: DV aliran sirkulasi, kehilangan inventori, komposisi umpan; MV bukaan katup make-up; CV rasio make-up / sirkulasi (dasar), atau komposisi atau tekanan suction (lapis lambat; dipilih di fase 2d).

## ff-2 + rv-2 · Ratio control FF-2

*Lingkup: full 12 (di subsistem loop).* Ratio control make-up loop SR: satu katup di jalur make-up, setpoint aliran = rasio × aliran sirkulasi loop (wild). Make-up masuk di masukan tube SR di schx. Pada basis v10 rasionya nol, jadi komposisi loop tetap. Inilah jalur yang mengubah komposisi refrigeran (fase 2c).

Masuk: S08. Keluar: S09.

Model:
- $\dot m_{\mathrm{mk}} = R\cdot F_{\mathrm{wild}}$
- $\frac{dM}{dt} = \dot m_{\mathrm{mk}} - \dot m_{\mathrm{out}}$
- $\frac{d(M x_i)}{dt} = \dot m_{\mathrm{mk}} z_i - \dot m_{\mathrm{out}} y_i$
- $\text{Steady: } z_i = y_i \text{ bila make-up kontinu; komposisi loop berpindah ke arah } z$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Komposisi sumber | 0,0181 / 0,9462 / 0,0280 / 0,0077 | Sebagian | NG umpan [J03] |
| Outlet loop | belum diketahui | Belum | "perlu identifikasi outletnya" [P27] |

Hasil:
- Aliran wild (sirkulasi) = 6.110,3 mol/s (S62); rasio make-up = 0 pada basis v10; aliran make-up = 0
- Komposisi sumber (N2/C1/C2/C3) = 0,0181 / 0,9462 / 0,0280 / 0,0077

Cek:
- • Aliran wild 6,110,3 mol/s (S62)
- • Aliran make-up 0 pada basis v10
- • Setelah katup: 58,000 bar, −85,71 °C, fasa L

Kandidat langkah 4–6: DV aliran sirkulasi, kehilangan inventori, komposisi umpan; MV bukaan katup make-up; CV rasio make-up / sirkulasi (dasar), atau komposisi atau tekanan suction (lapis lambat; dipilih di fase 2d).

## ff-3 + rv-27 · Ratio control FF-3

*Lingkup: full 12 (di subsistem loop).* Ratio control make-up loop PR: satu katup di jalur make-up, setpoint aliran = rasio × aliran sirkulasi loop (wild). Make-up masuk di header uap PR LP. Pada basis v10 rasionya nol, jadi komposisi loop tetap. Inilah jalur yang mengubah komposisi refrigeran (fase 2c).

Masuk: S33. Keluar: S34.

Model:
- $\dot m_{\mathrm{mk}} = R\cdot F_{\mathrm{wild}}$
- $\frac{dM}{dt} = \dot m_{\mathrm{mk}} - \dot m_{\mathrm{out}}$
- $\frac{d(M x_i)}{dt} = \dot m_{\mathrm{mk}} z_i - \dot m_{\mathrm{out}} y_i$
- $\text{Steady: } z_i = y_i \text{ bila make-up kontinu; komposisi loop berpindah ke arah } z$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Komposisi sumber | 0,0000 / 0,9636 / 0,0286 / 0,0078 | Belum | System 27 = NG tanpa N2 [P27]; komposisi pasti belum diketahui (v10 memakai umpan J&S tanpa N2, perlu diselaraskan). |
| Outlet loop | belum diketahui | Belum | "perlu identifikasi outletnya" [P27] |

Hasil:
- Aliran wild (sirkulasi) = 14.976,4 mol/s (S11); rasio make-up = 0 pada basis v10; aliran make-up = 0
- Komposisi sumber (N2/C1/C2/C3) = 0,0000 / 0,9636 / 0,0286 / 0,0078

Cek:
- • Aliran wild 14,976,4 mol/s (S11)
- • Aliran make-up 0 pada basis v10

Kandidat langkah 4–6: DV aliran sirkulasi, kehilangan inventori, komposisi umpan; MV bukaan katup make-up; CV rasio make-up / sirkulasi (dasar), atau komposisi atau tekanan suction (lapis lambat; dipilih di fase 2d).

## Sumber

- [DTU] Nguyen, T.-V. & Elmegaard, B., DTU (ECOS, makalah LNG), hlm. 10: beda suhu 1–2 K untuk heat exchanger modern skala besar.
- [EQ01] equipment/01-seawater-cooler (basis cooler umpan: suhu masuk 40 °C [ASUMSI], kenaikan air laut, UA).
- [HAV23] Havtil (2023). Laporan investigasi kebocoran gas Hammerfest LNG, hlm. 9 dan 25: rangkaian tertutup "53% methane, 35% ethane and 11% nitrogen"; tag 25-HX-102, 25-VD-114, 25-CT-101, 25-PV-1282B.
- [J03] Jensen, J.B. (2003). Tesis MSc NTNU (basis desain Statoil), hlm. 10, 18, Lampiran E (Tabel E.1, E.4, E.5). https://skoge.folk.ntnu.no/diplom/diplom03/jensen/1_Rapporten/Rapporten.pdf
- [JS06] Jensen, J.B. & Skogestad, S. (2006). Optimal operation of a mixed fluid cascade LNG plant. ESCAPE-16, Computer Aided Chemical Engineering 21, 1569–1574. https://skoge.folk.ntnu.no/publications/2006/jensen_pse06_lng/1455.pdf
- [OGJ07] Oil & Gas Journal (2007). Special report: Statoil to begin Snøhvit LNG operations: 127 000 kW untuk 4,3 Mtpa; precooling −50 °C, liquefaction −80 °C, subcooling −155 °C, SWHE sekitar 60 bar; air laut dari kedalaman 80 m.
- [P27] Pak Risvan, 27 Nov 2026 (context/feedback/2026-11-27-risvan-progress-report.md) dan 28 Nov 2026 (2026-11-28-risvan-answers.md).
- [SATE07] Simulating Snøhvit compressors (2007), SATE, Tabel 1: inlet volume flow 36/42/42 m3/s, driver rating 65/32/65 MWe. https://sate-italy.com/new/wp-content/uploads/2023/04/Paper_30_LNGInd_2007_Aut_SATE_copyright_paid.pdf
- [SFT04] SFT (2004). Izin pembuangan Hammerfest LNG, kondisi 3.4: suhu air laut keluar maksimum 15 °C (lewat equipment 01).
- [SH10] Sharqawy, M.H. dkk. (2010). Thermophysical properties of seawater (c_p 3995 J/kg K, lewat CoolProp; equipment 01).
- [ST02] Statoil (2002). Hammerfest LNG Energianlegg, konsekvensutredning, §2.3 hlm. 18 Tabel 2.1: beban kompresor 57/32/55 MW.
- [TS20] thinkstep, LNG study, hlm. 51 (Hammerfest): "Seawater (3-9°C) is used for cooling of the process".
- [V10] model/v10 (pilihan parameter model; sumber per angka di model/v10/REPORT-handover.md).
