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
- Seksi MP: NG: S02 → S03, 10.327,5 mol/s × (−1,782 − (−3,283)) kJ/mol = 15,507 MW
-   sisi dingin PR MP: 1.097,7 mol/s × (−2,253 − (−16,379)) = 15,507 MW
- Seksi LP: NG: S03 → S04, 10.327,5 mol/s × (−3,283 − (−5,198)) kJ/mol = 19,779 MW
-   sisi dingin PR LP: 1.247,3 mol/s × (−3,346 − (−19,203)) = 19,779 MW
- UA v10: MP 1,137 MW/K, LP 1,784 MW/K (aktif pada batas UA). Approach minimum MP 6,88 K, LP 5,18 K

Cek:
- ✓ Gas tetap uap di S03 dan S04
- ✓ Approach minimum MP 6,88 K dan LP 5,18 K ≥ 2 K
- • UA MP dan LP pada batasnya (aktif); harga bayangan 1,239,6 dan 581,1 USD/jam per MW/K: luas NG precooler adalah batas paling bernilai di kilang
- ✓ Suhu NG setelah precooling −52,4 °C; Statoil −50 °C [OGJ07]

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
| UA RPC-MP (hasil / batas) | 10,879 / 11,418 MW/K | hasil | mode_I.json |
| UA RPC-LP (hasil / batas) | 5,283 / 6,182 MW/K | hasil | mode_I.json |

Hasil:
- Seksi MP, PR cair: S14 → S15, 15.030,8 mol/s × (−13,019 − (−16,379)) kJ/mol = 50,507 MW
- Seksi MP, LR: S40 → S41, 5.568,6 mol/s × (−1,972 − (−11,926)) kJ/mol = 55,426 MW
- Seksi MP, SR: S52 → S53, 6.177,5 mol/s × (−2,334 − (−4,229)) kJ/mol = 11,707 MW
-   total panas MP = 117,639 MW; sisi dingin PR MP: 8.327,8 × (−2,253 − (−16,379)) = 117,639 MW
- Seksi LP, PR cair: S18 → S19, 5.605,3 mol/s × (−16,379 − (−19,203)) kJ/mol = 15,827 MW
- Seksi LP, LR: S41 → S42, 5.568,6 mol/s × (−11,926 − (−16,684)) kJ/mol = 26,494 MW
- Seksi LP, SR: S53 → S54, 6.177,5 mol/s × (−4,229 − (−8,565)) kJ/mol = 26,785 MW
-   total panas LP = 69,106 MW; sisi dingin PR LP: 4.358,0 × (−3,346 − (−19,203)) = 69,106 MW
- UA v10: MP 10,879 MW/K, LP 5,283 MW/K. Approach minimum MP 6,88 K, LP 5,18 K

Cek:
- ✓ LR keluar seksi LP sebagai cair (S42 L), tidak ada uap ke tube lchx
- ✓ Approach minimum MP 6,88 K, LP 5,18 K ≥ 2 K
- • UA MP dan LP di bawah batas (tidak aktif). Aktif: penjaga fasa LR dan SR di node 5 seksi LP (RPC-LP.lr5.valid, .sr5.valid): keadaan berada tepat di titik gelembung
- • SR masuk lchx dua fasa (39,2 % uap): butuh distributor dua fasa atau separator HP di kilang nyata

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
- Massa: 1.097,7 mol/s masuk = 1.097,7 mol/s uap keluar (cairan bersirkulasi di loop thermosiphon, tidak keluar)
- Masuk dua fasa: β = 5,2 % uap pada −26,81 °C, 8,687 bar
- Panas penguapan diambil dari kanal pc-ng (MP): 1.097,7 × (−2,253 − (−16,379)) = 15,507 MW

Cek:
- ✓ Masuk dua fasa β = 5,2 % pada −26,81 °C
- • Uap keluar −1,61 °C, superheat 10,0 K (asumsi J&S); drum nyata memberi uap hampir jenuh (D3)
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
- Massa: 1.247,3 mol/s masuk = 1.247,3 mol/s uap keluar (cairan bersirkulasi di loop thermosiphon, tidak keluar)
- Masuk dua fasa: β = 3,4 % uap pada −57,55 °C, 3,102 bar
- Panas penguapan diambil dari kanal pc-ng (LP): 1.247,3 × (−3,346 − (−19,203)) = 19,779 MW

Cek:
- ✓ Masuk dua fasa β = 3,4 % pada −57,55 °C
- • Uap keluar −31,27 °C, superheat 10,0 K (asumsi J&S); drum nyata memberi uap hampir jenuh (D3)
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
- Massa: 8.327,8 mol/s masuk = 8.327,8 mol/s uap keluar (cairan bersirkulasi di loop thermosiphon, tidak keluar)
- Masuk dua fasa: β = 5,2 % uap pada −26,81 °C, 8,687 bar
- Panas penguapan diambil dari kanal pc-ref (MP): 8.327,8 × (−2,253 − (−16,379)) = 117,639 MW

Cek:
- ✓ Masuk dua fasa β = 5,2 % pada −26,81 °C
- • Uap keluar −1,61 °C, superheat 10,0 K (asumsi J&S); drum nyata memberi uap hampir jenuh (D3)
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
- Massa: 4.358,0 mol/s masuk = 4.358,0 mol/s uap keluar (cairan bersirkulasi di loop thermosiphon, tidak keluar)
- Masuk dua fasa: β = 3,4 % uap pada −57,55 °C, 3,102 bar
- Panas penguapan diambil dari kanal pc-ref (LP): 4.358,0 × (−3,346 − (−19,203)) = 69,106 MW

Cek:
- ✓ Masuk dua fasa β = 3,4 % pada −57,55 °C
- • Uap keluar −31,27 °C, superheat 10,0 K (asumsi J&S); drum nyata memberi uap hampir jenuh (D3)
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
- Isentalpik: h = −16,379 kJ/mol; P 22,979 → 8,687 bar; T −19,93 → −26,81 °C; uap keluar 5,2 %

Cek:
- ✓ Masuk cair (S16 L, −19,93 °C)
- • Keluar −26,81 °C, β = 5,2 %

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
- Isentalpik: h = −19,203 kJ/mol; P 22,479 → 3,102 bar; T −52,37 → −57,55 °C; uap keluar 3,4 %

Cek:
- ✓ Masuk cair (S20 L, −52,37 °C)
- • Keluar −57,55 °C, β = 3,4 %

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
- Isentalpik: h = −16,379 kJ/mol; P 22,979 → 8,687 bar; T −19,93 → −26,81 °C; uap keluar 5,2 %

Cek:
- ✓ Masuk cair (S17 L, −19,93 °C)
- • Keluar −26,81 °C, β = 5,2 %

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
- Isentalpik: h = −19,203 kJ/mol; P 22,479 → 3,102 bar; T −52,37 → −57,55 °C; uap keluar 3,4 %

Cek:
- ✓ Masuk cair (S21 L, −52,37 °C)
- • Keluar −57,55 °C, β = 3,4 %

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
- Massa: 508,6 kg/s masuk = keluar (level tetap, dM/dt = 0)
- Cair jenuh pada 12,00 °C, 23,479 bar (batas kondensasi pr.cond aktif)

Cek:
- ✓ Keluar cair jenuh pada 12 °C (batas kondensasi pr.cond aktif)
- • Harga bayangan pr.cond 219,4 USD/jam per bar: tekanan discharge PR ditentukan oleh syarat kondensasi pada 12 °C

*Inventori dan komposisi loop PR berubah di sini bila ada make-up (FF-3) dan outlet.*

## pr-aux1 · Flash drum PR dengan side exchanger (fungsi belum dikonfirmasi)

*Lingkup: terbuka.* Flash drum PR dengan side exchanger pada jalur PR cair dari akumulator ke drum thermosiphon. Fungsinya belum dikonfirmasi (D1); kemungkinan subcooler/economizer PR cair. Tidak dimodelkan di v10.

Masuk: -. Keluar: -.

Model:
- $\text{belum ada model}$

Hasil:
- Aliran yang lewat di P&ID: 2.345,0 mol/s PR cair (ke td1/td2)

Cek:
- • Aliran yang lewat di P&ID: 2.345,0 mol/s PR cair (ke td1/td2)

*Pertanyaan terbuka ke Pak Risvan.*

## pr-aux2 · Flash drum PR dengan side exchanger (fungsi belum dikonfirmasi)

*Lingkup: terbuka.* Flash drum PR dengan side exchanger pada jalur PR cair dari akumulator ke drum thermosiphon. Fungsinya belum dikonfirmasi (D1); kemungkinan subcooler/economizer PR cair. Tidak dimodelkan di v10.

Masuk: -. Keluar: -.

Model:
- $\text{belum ada model}$

Hasil:
- Aliran yang lewat di P&ID: 12.685,8 mol/s PR cair (ke td3/td4)

Cek:
- • Aliran yang lewat di P&ID: 12.685,8 mol/s PR cair (ke td3/td4)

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
- Q = 15.030,8 × (1,089 − (−2,197)) / 1000 = 49,403 MW
- Air laut minimum: 1374 kg/s = 4826 m3/jam

Cek:
- • 68,59 → 24,85 °C, Q = 49,403 MW
- • Air laut minimum 1,374 kg/s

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
- Q = 15.030,8 × (−2,197 − (−13,019)) / 1000 = 162,660 MW
- Air laut minimum: 4524 kg/s = 15889 m3/jam
- Total pr-c1 + pr-c2 = 212,063 MW (v10 swDuty.pr = 212,063 MW)

Cek:
- • 24,85 → 12,00 °C, Q = 162,660 MW
- • Air laut minimum 4,524 kg/s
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
- Uap kering 9.425,5 mol/s pada −1,61 °C, 8,487 bar; cairan dikeluarkan = 0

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
- Uap kering 5.605,3 mol/s pada −31,27 °C, 2,902 bar; cairan dikeluarkan = 0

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
- P2/P1 = 8,487 / 2,902 = 2,924
- W = F (h2 − h1) = 5.605,3 × (−0,677 − (−3,346)) / 1000 = 14,958 MW (ηs = 0,82)
- Suhu −31,27 → 24,43 °C

Cek:
- • P2/P1 = 2,92; W = 14,959 MW; −31,27 → 24,43 °C
- ✓ Suction uap kering, superheat 10,0 K
- ✓ Volume suction 36,7 m3/s; SATE 2007: 36 m3/s untuk kompresor PR [SATE07]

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
- Campur: (5.605,3 × −0,677 + 9.425,5 × −2,253) / 15.030,8 = −1,665 kJ/mol → 8,21 °C (S38)
- P2/P1 = 23,979 / 8,487 = 2,825
- W = F (h2 − h1) = 15.030,8 × (1,089 − (−1,665)) / 1000 = 41,408 MW (ηs = 0,82)
- Suhu 8,21 → 68,59 °C

Cek:
- • P2/P1 = 2,83; W = 41,408 MW; 8,21 → 68,59 °C
- ✓ Suction uap kering, superheat 19,8 K
- • Volume suction tahap HP 36,9 m3/s

Kandidat langkah 4–6: DV sama dengan pr-k1; MV kecepatan motor pr-m; CV tekanan PR MP atau suhu NG setelah MP (kandidat SOC).

## pr-m · Motor listrik (SC, JC)

*Lingkup: di dalam subsistem kompresor.* Motor listrik sinkron berkecepatan variabel yang memutar kompresor PR; dikendalikan kecepatan (SC) dan daya (JC). Listrik dari power island.

Masuk: -. Keluar: -.

Model:
- $P_e = \frac{W_{\mathrm{poros}}}{\eta_m} \le P_{e,\mathrm{rating}}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Efisiensi motor | 0,97 | Belum | Asumsi v10 [V10]. |
| Rating | 65 MWe | Terkonfirmasi | [SATE07]; total 2 × 65 + 32 MW (Siemens 2020). Siklus mana yang 32 MW belum dipastikan. |

Hasil:
- Daya poros = 14,958 + 41,408 = 56,366 MW; listrik = poros / 0,97 = 58,110 MWe; rating 65 MWe; sisa 6,890 MWe

Cek:
- ✓ Poros 56,366 MW, listrik 58,110 MWe dari 65 MWe
- ✓ Statoil 2002: beban 57 MW [ST02]; model 56,4 MW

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
- P2/P1 = 19,705 / 2,086 = 9,448
- W = F (h2 − h1) = 5.568,6 × (1,366 − (−4,208)) / 1000 = 31,040 MW (ηs = 0,82)
- Suhu −60,15 → 67,77 °C

Cek:
- • P2/P1 = 9,45; W = 31,040 MW; −60,15 → 67,77 °C
- ✓ Suction uap kering, superheat 10,0 K
- ✓ Volume suction 45,3 m3/s; SATE 2007: 42 m3/s [SATE07]
- • Rasio tekanan 9,45 dalam satu casing: tinggi; susunan tahap aktual belum diketahui

Kandidat langkah 4–6: DV beban lchx, suhu air laut; MV kecepatan lr-m (pada batas 32 MWe); CV daya motor LR = maksimum (aktif) atau suhu NG setelah lchx.

## lr-m · Motor listrik (SC, JC)

*Lingkup: di dalam subsistem kompresor.* Motor listrik sinkron berkecepatan variabel yang memutar kompresor LR; dikendalikan kecepatan (SC) dan daya (JC). Listrik dari power island.

Masuk: -. Keluar: -.

Model:
- $P_e = \frac{W_{\mathrm{poros}}}{\eta_m} \le P_{e,\mathrm{rating}}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Efisiensi motor | 0,97 | Belum | Asumsi v10 [V10]. |
| Rating | 32 MWe | Terkonfirmasi | [SATE07]; total 2 × 65 + 32 MW (Siemens 2020). Siklus mana yang 32 MW belum dipastikan. |

Hasil:
- Daya poros = 31,040 = 31,040 MW; listrik = poros / 0,97 = 32,000 MWe; rating 32 MWe; sisa 0,000 MWe

Cek:
- ✓ Poros 31,040 MW, listrik 32,000 MWe dari 32 MWe
- ✓ Statoil 2002: beban 32 MW [ST02]; model 31,0 MW
- • Batas motor LR aktif; harga bayangan 41,8 USD/jam per MWe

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
- Q = 5.568,6 × (1,366 − (−1,972)) / 1000 = 18,592 MW
- Air laut minimum: 517 kg/s = 1816 m3/jam

Cek:
- • 67,77 → 12,00 °C, Q = 18,592 MW, air laut minimum 517 kg/s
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
- Uap kering 5.568,6 mol/s pada −60,15 °C, 2,086 bar; cairan = 0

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
- Tube NG: S04 → S07, 10.327,5 mol/s × (−5,198 − (−9,767)) kJ/mol = 47,180 MW
- Tube LR: S42 → S43, 5.568,6 mol/s × (−16,684 − (−19,125)) kJ/mol = 13,596 MW
- Tube SR: S54 → S55, 6.177,5 mol/s × (−8,565 − (−12,173)) kJ/mol = 22,292 MW
- Total tube = 83,068 MW; shell: 5.568,6 × −4,208 − (368,6 × −4,660 + 5.199,9 × −20,151) = 83,068 MW
- UA v10 12,282 MW/K (aktif), approach minimum 3,75 K

Cek:
- ✓ NG keluar cair (S07 L)
- ✓ LR keluar tube cair (S43 L)
- ✓ SR keluar tube cair (S55 L)
- ✓ Approach minimum 3,75 K ≥ 2 K
- • UA pada batas; harga bayangan 82,0 USD/jam per MW/K
- ✓ Suhu NG keluar −85,0 °C; Statoil −80 °C [OGJ07]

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
- F = V + L: 5.568,6 = 368,6 + 5.199,9 mol/s (β = 6,62 %)
- Uap y (N2/C1/C2/C3) = 0,0000 / 0,6669 / 0,3321 / 0,0009
- Cair x = 0,0000 / 0,0504 / 0,9142 / 0,0355

Cek:
- • F = V + L: 5.568,6 = 368,6 + 5.199,9 mol/s (β = 6,62 %)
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
- Isentalpik: h = −19,125 kJ/mol; P 17,705 → 2,286 bar; T −85,02 → −93,18 °C; uap 6,6 %

Cek:
- • 17,705 → 2,286 bar, −85,02 → −93,18 °C, β = 6,6 %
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
- P2/P1 = 30,905 / 2,149 = 14,382
- W = F (h2 − h1) = 6.177,5 × (2,288 − (−4,325)) / 1000 = 40,856 MW (ηs = 0,82)
- Suhu −88,03 → 93,15 °C

Cek:
- • P2/P1 = 14,38; W = 40,856 MW; −88,03 → 93,15 °C
- ✓ Suction uap kering, superheat 10,0 K
- ✓ Volume suction 43,0 m3/s; SATE 2007: 42 m3/s [SATE07]
- • Rasio tekanan 14,38 pada satu tingkat: sangat tinggi; susunan aktual belum diketahui (tekanan menengah adalah variabel optimasi)
- • Suhu discharge 93,1 °C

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
- P2/P1 = 60,000 / 30,405 = 1,973
- W = F (h2 − h1) = 6.177,5 × (0,471 − (−1,400)) / 1000 = 11,557 MW (ηs = 0,82)
- Suhu 12,00 → 67,14 °C

Cek:
- • P2/P1 = 1,97; W = 11,557 MW; 12,00 → 67,14 °C
- ✓ Suction uap kering, superheat 54,8 K
- ✓ Tekanan tinggi SR = 60 bar (batas atas aktif; harga bayangan 8,5 USD/jam per bar). SWHE sekitar 60 bar [OGJ07]

Kandidat langkah 4–6: DV —; MV kecepatan sr-m (satu poros dengan tingkat 1); CV tekanan menengah SR (usulan J&S: P_SUB,m; kandidat SOC).

## sr-m · Motor listrik (SC, JC)

*Lingkup: di dalam subsistem kompresor.* Motor listrik sinkron berkecepatan variabel yang memutar kompresor SR; dikendalikan kecepatan (SC) dan daya (JC). Listrik dari power island.

Masuk: -. Keluar: -.

Model:
- $P_e = \frac{W_{\mathrm{poros}}}{\eta_m} \le P_{e,\mathrm{rating}}$

| Parameter | Nilai | Status | Sumber |
|---|---|---|---|
| Efisiensi motor | 0,97 | Belum | Asumsi v10 [V10]. |
| Rating | 65 MWe | Terkonfirmasi | [SATE07]; total 2 × 65 + 32 MW (Siemens 2020). Siklus mana yang 32 MW belum dipastikan. |

Hasil:
- Daya poros = 40,856 + 11,557 = 52,413 MW; listrik = poros / 0,97 = 54,034 MWe; rating 65 MWe; sisa 10,966 MWe

Cek:
- ✓ Poros 52,413 MW, listrik 54,034 MWe dari 65 MWe
- ✓ Statoil 2002: beban 55 MW [ST02]; model 52,4 MW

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
- Q = 6.177,5 × (2,288 − (−1,400)) / 1000 = 22,783 MW
- Air laut minimum: 634 kg/s = 2226 m3/jam

Cek:
- • 93,15 → 12,00 °C, Q = 22,783 MW, air laut minimum 634 kg/s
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
- Q = 6.177,5 × (0,471 − (−2,334)) / 1000 = 17,327 MW
- Air laut minimum: 482 kg/s = 1693 m3/jam

Cek:
- • 67,14 → 12,00 °C, Q = 17,327 MW, air laut minimum 482 kg/s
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
- Uap kering 6.177,5 mol/s pada −88,03 °C, 2,149 bar; cairan = 0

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
- Tube NG: S07 → S10, 10.327,5 mol/s × (−9,767 − (−14,461)) kJ/mol = 48,481 MW
- Tube SR: S55 → S56, 6.177,5 mol/s × (−12,173 − (−16,543)) kJ/mol = 26,992 MW
- Total tube = 75,473 MW; shell: 75,473 MW
- UA v10 9,614 MW/K (aktif), approach minimum 3,01 K

Cek:
- ✓ LNG cair −155 °C (S10 L)
- ✓ Approach minimum 3,01 K ≥ 2 K
- • Batas suhu LNG aktif; harga bayangan 248,3 USD/jam per K: setiap 1 K lebih dingin dari perlu memakan biaya sebesar ini
- • UA pada batas; harga bayangan 168,6 USD/jam per MW/K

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
- F = V + L: 6.177,5 = 399,7 + 5.777,8 mol/s (β = 6,47 %)
- Uap y = 0,6155 / 0,3842 / 0,0003 / 0,0000
- Cair x = 0,0369 / 0,6671 / 0,2960 / 0,0000

Cek:
- • F = V + L: 6.177,5 = 399,7 + 5.777,8 mol/s (β = 6,47 %)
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
- Isentalpik: h = −16,543 kJ/mol; P 57,500 → 2,349 bar; T −155,00 → −158,89 °C; uap 6,5 %

Cek:
- • 57,500 → 2,349 bar, −155,00 → −158,89 °C, β = 6,5 %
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
- Aliran wild (sirkulasi) = 5.568,6 mol/s (S47); rasio make-up = 0 pada basis v10; aliran make-up = 0
- Komposisi sumber (N2/C1/C2/C3) = 0,0181 / 0,9462 / 0,0280 / 0,0077

Cek:
- • Aliran wild 5,568,6 mol/s (S47)
- • Aliran make-up 0 pada basis v10
- • Setelah katup: 18,205 bar, −92,22 °C, fasa 2P (β = 0,972)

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
- Aliran wild (sirkulasi) = 6.177,5 mol/s (S62); rasio make-up = 0 pada basis v10; aliran make-up = 0
- Komposisi sumber (N2/C1/C2/C3) = 0,0181 / 0,9462 / 0,0280 / 0,0077

Cek:
- • Aliran wild 6,177,5 mol/s (S62)
- • Aliran make-up 0 pada basis v10
- • Setelah katup: 58,000 bar, −85,34 °C, fasa L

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
- Aliran wild (sirkulasi) = 15.030,8 mol/s (S11); rasio make-up = 0 pada basis v10; aliran make-up = 0
- Komposisi sumber (N2/C1/C2/C3) = 0,0000 / 0,9636 / 0,0286 / 0,0078

Cek:
- • Aliran wild 15,030,8 mol/s (S11)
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
