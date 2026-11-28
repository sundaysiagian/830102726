# Briefing untuk tim: perubahan 28 Nov 2026 (koreksi Pak Risvan 27 Nov)

Baca ini sebelum ketemu Pak Risvan lagi. Yang ditanya nanti kalian, bukan Claude.

## 1. Batas model (scope)
- Scrub column dan NRU **dibuang** dari P&ID dan model. Gas umpan dari NG precooler
  langsung masuk Liquefaction SWHE.
- **Produk = cairan yang keluar Subcooling SWHE** (−155 °C, ±59,5 bar). End flash, NRU,
  LNG expander, storage ada di luar batas model. N₂ (2,75 %) tetap ikut di produk.
  → Konfirmasi ke Bapak: "produk yang kami cari = keluaran subcooling, Pak?"

## 2. Heat exchanger
- **Liquefaction SWHE**: 3 aliran di tube yang didinginkan (NG, LR, SR), didinginkan LR
  yang mendidih di shell. **Subcooling SWHE**: 2 aliran di tube (NG, SR), didinginkan SR
  di shell. Kami baca "3 cold streams" = 3 coil di liquefaction SWHE. → Konfirmasi.
- Precooling sekarang **dua core** seperti di plant: NG precooler (NG saja) dan
  refrigerant precooler (LR, SR, cairan PR). PR mendidih di MP dan LP di masing-masing.
  Aliran PR dibagi sesuai duty tiap core. Pinch paling kecil: NG precooler level LP 0,39 K.

## 3. Flash separator
- Ada 4: LR separator (setelah JT LR), SR separator (setelah JT/expander SR), drum
  thermosiphon PR MP dan LP. Untuk tiap separator: fraksi uap β, aliran uap dan cair,
  dan ke mana masing-masing pergi (lihat menu 5 Stream map, panel kanan).
- "Supaya tidak ada uap": dicek otomatis → semua inlet valve/expander 100 % cair, semua
  suction kompresor 100 % uap, PR keluar kondenser seawater sudah cair (0,1 % uap).

## 4. Tiga ratio control (FF)
- FF-1 di Liquefaction SWHE: NG → loop LR. FF-2 di Subcooling SWHE: NG → loop SR.
  FF-3 di jalur precooling: **"From System 27"** → loop PR (warna sendiri, teal).
- Desain: setpoint F_make-up = r × F_refrigerant (aliran refrigerant = wild flow yang
  diukur). **Satu valve per ratio**, di jalur make-up.
- Steady state: make-up = losses. Rasio r adalah cara operator menggeser komposisi
  refrigerant. Di model: z_loop = (1 − r)·z_awal + r·z_sumber.
- System 27 kami baca sebagai unit refrigerant make-up dari fraksinasi (C₁/C₂/C₃).
  Komposisinya belum tahu → placeholder 50 % C₂ / 50 % C₃. → Tanya Bapak.

## 5. Angka masuk/keluar tiap equipment
- Menu 6 Equipment: tiap unit sekarang punya persamaan (steady state), tabel parameter
  dengan sumber [n], tabel angka masuk → keluar dari model, dan "masuk akal di plant?".
- Menu 5 Stream map: semua aliran (T, P, flow, fasa, entalpi), peta P–T tiap siklus,
  duty/power tiap unit, dan neraca energi seluruh plant:
  **24,24 MW ke laut = 10,86 MW kerja kompresor + 13,38 MW panas dari gas** (selisih 0).

## 6. Validasi
- Total kerja 10,860 MW vs 10,896 MW di Jensen & Skogestad 2006 (−0,3 %).
  Per casing: PR 1,277 + 2,401 (paper 1,257 + 2,644), LR 2,087 (2,128),
  SR 3,950 + 1,146 (3,780 + 1,086). Semua pinch > 0, superheat 10 K di 4 return.

## 7. Control structure di P&ID (Skogestad)
- Toggle "Control structure" di P&ID. 12 active constraint: 4 superheat (SH, MV valve),
  3 tekanan rendah 2 bar (PC, MV active charge), 4 seawater max (SW), T_LNG −155 °C
  (TC, MV kompresor SR stage 1). 4 DOF tak terkendala (garis putus-putus): T NG setelah
  MP, T NG setelah LP, T NG setelah liquefaction, tekanan antara SR. Pairing-nya ilustrasi;
  pilihan CV final lewat self-optimizing control (B300).

## 8. Static vs dynamic (kata Bapak)
- Model kita statis: semua d/dt = 0 (ṁ akumulasi nol). Cukup untuk paham sistem dan untuk
  optimasi (titik optimum = steady state). Model dinamis baru perlu untuk tuning PID.

## 9. Library yang dipakai (harus bisa jelaskan)
- thermo.js: SRK, flash (T,P) / (P,h) / (P,s), dew/bubble, Rachford–Rice.
- model.js: flowsheet sekuensial dari ujung dingin; tiap neraca energi exchanger
  menghasilkan satu laju refrigerant.
- flowsheet.js: tabel aliran, unit, separator, ratio, cek fisik, neraca energi.
- Berikutnya: CasADi + IPOPT (persamaan sama ditulis sebagai residual, constraint di
  dalam optimizer).

## Yang perlu dikonfirmasi ke Bapak
1. Produk = keluaran subcooling SWHE? N₂ ikut di produk?
2. "3 cold streams" = 3 coil di liquefaction SWHE?
3. Komposisi aliran dari System 27?
4. Wild flow ratio control: aliran refrigerant atau aliran NG?
5. Arti "0,1" (margin 0,1 K atau batas komposisi ±0,1)?
