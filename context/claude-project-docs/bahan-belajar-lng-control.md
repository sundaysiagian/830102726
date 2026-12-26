# Bahan belajar: LNG Control (TA2627.01.038), per 3 Des 2026

Ringkasan isi situs untuk chat belajar. Semua angka dari model steady state, umpan 1 kmol/s, kasus dasar, kecuali disebut lain. Situs: https://ta2627-01-038.vercel.app (privat, jangan disebar: P&ID digambar ulang dari gambar Statoil yang terbatas).

## Tujuan dan batas model
- Kilang: Hammerfest LNG (Melkøya), System 25, proses Mixed Fluid Cascade (MFC). Tiga siklus refrigeran: precooling (PR, etana/propana) sampai ±−50 °C, liquefaction (LR, metana/etana/propana) sampai ±−75 °C, subcooling (SR, N₂/metana/etana) sampai −155 °C. Gas pada ±60 bar.
- Batas model: umpan setelah pretreatment (61.5 bar, 11 °C, N₂/C₁/C₂/C₃ = 2.75/88.8/5.7/2.75 %) sampai LNG −155 °C keluar subcooling SWHE. Scrub column, NRU (System 27), end flash, tangki di luar model.
- Fungsi objektif J (USD/h) = biaya gas bahan bakar + biaya CO₂ − nilai LNG. Laju umpan tetap, jadi J praktis ditentukan daya kompresor. Daya → bahan bakar: Q_fuel,LHV = W_el/η_GT (η_GT = 0.40), HHV = 1.109 × LHV, gas $9/MMBtu, CO₂ 53.06 kg/MMBtu (EU ETS).
- Kasus dasar: 10.860 MW (Jensen dan Skogestad 2006: 10.896 MW). Diskalakan ×11.7 ≈ 127 MW, cocok dengan angka kilang.

## Alat dan persamaannya (steady state, semua d/dt = 0)
- Kompresor (5 casing: PR LP + HP, LR, SR tingkat 1 + 2): W = F(h₂ − h₁), h₂ = h₁ + (h₂ₛ − h₁)/η, η = 0.9, s(T₂ₛ,P₂) = s(T₁,P₁). Constraint: superheat suction T₁ − T_dew(P₁) ≥ 10 K (aktif di 4 suction).
- Seawater cooler / kondensor: Q = F(h_in − h_out), T_out = T_sw + approach (11 °C, aktif), ΔP 0.5 bar. PR harus mengembun penuh: P_PR − ΔP ≥ P_bubble(T_out, z_PR). Inilah jalur air laut → daya: air laut hangat → tekanan gelembung PR naik → tekanan discharge naik → daya naik.
- Feed gas seawater cooler: ada di P&ID, BELUM dimodelkan (model mulai dari umpan 11 °C). Ini tugas Pak Risvan.
- Precooler plate-fin (NG precooler + refrigerant precooler, level MP 6.45 bar dan LP 2 bar): Σ F_j(h_in − h_out) panas = F_PR(h_out − h_valve). Pinch ΔT(Q) = T_hot − T_cold > 0 di semua titik (composite curve).
- Liquefaction SWHE (LCHX) dan subcooling SWHE (SCHX): tube berisi NG + LR + SR (LCHX) atau NG + SR (SCHX), shell berisi refrigeran yang mendidih setelah katup JT. Laju refrigeran mengikuti neraca energi.
- Katup JT: h_out = h_in, keadaan keluar dari flash P–h. Flash separator: F = V + L, F z = V y + L x, y = K x, Rachford–Rice Σ z(K−1)/(1+β(K−1)) = 0.
- Tiga ratio controller (FF): FF-1 NG → LR di liquefaction SWHE, FF-2 NG → SR di subcooling SWHE, FF-3 System 27 (produk tanpa N₂) → PR. Satu katup per rasio, di jalur make-up: F_make-up = r · F_wild.

## Termodinamika
- SRK (Soave 1972), 4 komponen, konstanta dari CoolProp. Dicek terhadap GERG-2008: titik embun/gelembung cocok ±1 K.
- SRK vs Peng-Robinson: bentuk umum kubik P = RT/(v−b) − a/((v+δ₁b)(v+δ₂b)), SRK δ = (1,0), PR δ = (1+√2, 1−√2). PR lebih baik untuk tekanan uap murni (1.4 % vs 2.3 %) dan NG rapat di −75 °C, tetapi densitas LNG meleset +12 % (SRK −0.6 %). Daya kasus dasar dengan PR 10.535 MW (−3 %). SRK dipakai karena model acuan Jensen dan Skogestad memakai SRK.

## Derajat kebebasan (Jensen dan Skogestad)
26 MV (5 kompresor, 4 katup JT, 4 laju air laut, umpan, 9 komposisi, 3 active charge). 12 active constraint. 26 − 12 − 1 = 13 DOF tak terkendala, 9 di antaranya komposisi. Saat komposisi tetap, tersisa 4.

## Optimasi (CasADi + IPOPT, folder optim/mfc)
- Model equation-oriented: semua persamaan sebagai h(x,u,d) = 0, batas sebagai g ≤ 0. Setiap seksi heat exchanger dipotong N = 32 interval, T_hot − T_cold ≥ ΔT_min di setiap node.
- Variabel keputusan: suhu NG antar-seksi, tekanan tiap siklus, komposisi.
- Operasi dengan UA plant (UA ≤ UA kasus dasar): 10.708 MW (−1.4 %).
- Batas bawah luas bebas (ΔT_min = 0.9 K): 10.071 MW (−7.3 %), butuh UA ±2.5× plant.
- Diverifikasi ulang dengan model sekuensial (JS). Multi-start tidak menemukan optimum lebih rendah.
- Loss map: L = J(u,d) − J*(d), dua variabel ditahan, sisanya dioptimasi ulang.

## Kendali (Skogestad)
- Prosedur S1–S7: S1 J dan constraint, S2 DOF dan optimasi untuk disturbance, S3 pilih CV (active constraint dulu, lalu self-optimizing), S4 throughput manipulator, S5 regulatori, S6 supervisori, S7 RTO bila perlu.
- Disturbance: suhu air laut, laju umpan, daya yang tersedia. Peta region: approach PCHX1 aktif, berpindah ujung hangat → dingin pada 9.41 °C.
- Self-optimizing control: pilih c supaya setpoint konstan memberi loss kecil. Back-off ≥ error pengukuran ("squeeze and shift").

## Tugas Pak Risvan (feed gas seawater cooler, dilingkari di P&ID)
Beri tag alat itu, lalu: 1 masukan (P, T, laju, komposisi), 2 keluaran, 3 model, 4 disturbance, 5 MV, 6 CV, 7 fungsi objektif, 8 constraint, 9 contour map solusi, 10 IPOPT untuk optimum, 11 verifikasi IPOPT dengan contour map, 12 uji metode SOC.
Pesan beliau: kurangi ChatGPT sebelum paham konsep. Ditanya: Peng-Robinson lebih umum, kenapa SRK?

## Pembagian kerja
Bennaya (kontrol/optimasi) mengambil alih juga sisi proses. Rapat dengan Pak Risvan Jumat 4 Des 2026, 19.00–20.00 WIB.
