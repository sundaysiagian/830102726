# Peta aliran dan unit System 25 (P&ID yang sudah ditinjau, angka model v10)

PDF: `peta-aliran-system25.pdf`. Gambar: `pid_streams.png`. Data: `stream_map.json`, `streams.csv`, `units.csv`. Dihasilkan oleh `stream_map.py`, `draw_pid.py`, `make_doc.py` (jalankan dari root repo dengan `python3 -I`).

Dokumen ini memetakan setiap garis pada P&ID System 25 yang sudah ditinjau menjadi satu aliran bernomor (S01–S63), lengkap dengan unit asal dan unit tujuan (id P&ID), tekanan, suhu, fasa, fraksi uap, laju molar dan massa, komposisi, dan entalpi. Setiap posisi P&ID mendapat aliran masuk dan keluarnya beserta neraca yang ditulis dengan angka. Angka berasal dari titik optimum mode I model v10 (Peng–Robinson, skala Hammerfest, komposisi refrigeran tetap), dihitung ulang dengan paket sifat fisik yang sama. Peta ini menjadi langkah 1–2 (informasi masukan dan keluaran) untuk setiap alat, dan dasar untuk menambahkan komposisi lewat ratio control.

## Aliran

| ID | Nama | Dari → Ke | P bar | T °C | Fasa (β) | F mol/s | m kg/s | N2/C1/C2/C3 | h kJ/mol | Catatan |
|---|---|---|---|---|---|---|---|---|---|---|
| S01 | Gas umpan kering ke seawater cooler | pretreatment (hulu, di luar model) → feed-sw | 62,500 | 40,00 | V | 10.327,5 | 174,19 | 0,0181 / 0,9462 / 0,0280 / 0,0077 | −0,548 | D8 |
| S02 | Gas umpan keluar seawater cooler | feed-sw → pc-ng (MP) | 62,000 | 12,00 | V | 10.327,5 | 174,19 | 0,0181 / 0,9462 / 0,0280 / 0,0077 | −1,782 |  |
| S03 | NG di antara level MP dan LP | pc-ng (MP) → pc-ng (LP) | 61,500 | −19,93 | V | 10.327,5 | 174,19 | 0,0181 / 0,9462 / 0,0280 / 0,0077 | −3,283 | Di dalam blok pc-ng (tidak digambar terpisah). |
| S04 | NG hasil precooling | pc-ng (LP) → lchx (tube NG) | 61,000 | −52,37 | V | 10.327,5 | 174,19 | 0,0181 / 0,9462 / 0,0280 / 0,0077 | −5,198 | Take-off FF-1 di jalur ini. |
| S05 | Take-off NG untuk make-up LR | S04 (take-off) → rv-1 | 61,000 | −52,37 | V | 0,0 | 0,00 | 0,0181 / 0,9462 / 0,0280 / 0,0077 | −5,198 | D7: aliran nol pada basis tunak v10. |
| S06 | Make-up NG ke loop LR | rv-1 → S42 (jalur LR sebelum lchx) | 18,205 | −92,22 | 2P (0,972) | 0,0 | 0,00 | 0,0181 / 0,9462 / 0,0280 / 0,0077 | −5,198 | D7. Setelah katup (isentalpik) pada tekanan jalur LR. |
| S07 | NG cair | lchx (tube NG) → schx (tube NG) | 60,500 | −85,02 | L | 10.327,5 | 174,19 | 0,0181 / 0,9462 / 0,0280 / 0,0077 | −9,767 | Take-off FF-2 di jalur ini. |
| S08 | Take-off NG cair untuk make-up SR | S07 (take-off) → rv-2 | 60,500 | −85,02 | L | 0,0 | 0,00 | 0,0181 / 0,9462 / 0,0280 / 0,0077 | −9,767 | D7. |
| S09 | Make-up NG ke loop SR | rv-2 → S55 (jalur SR sebelum schx) | 58,000 | −85,34 | L | 0,0 | 0,00 | 0,0181 / 0,9462 / 0,0280 / 0,0077 | −9,767 | D7. Setelah katup (isentalpik) pada tekanan jalur SR. |
| S10 | Produk LNG | schx (tube NG) → lng-out (batas model) | 60,000 | −155,00 | L | 10.327,5 | 174,19 | 0,0181 / 0,9462 / 0,0280 / 0,0077 | −14,461 | N2 masih di dalam produk. |
| S11 | Discharge kompresor PR | pr-k2 → pr-c1 | 23,979 | 68,59 | V | 15.030,8 | 508,58 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | 1,089 |  |
| S12 | PR di antara seawater cooler (uap jenuh) | pr-c1 → pr-c2 | 23,729 | 24,85 | V | 15.030,8 | 508,58 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −2,197 | D4: v10 menggabungkan pr-c1 dan pr-c2; titik antara [ASUMSI]. |
| S13 | PR terkondensasi ke akumulator | pr-c2 → pr-acc | 23,479 | 12,00 | L | 15.030,8 | 508,58 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −13,019 |  |
| S14 | PR cair dari akumulator | pr-acc → pc-ref (MP, lintasan panas PR) | 23,479 | 12,00 | L | 15.030,8 | 508,58 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −13,019 | D1: di P&ID lewat pr-aux1/pr-aux2; di v10 lewat pc-ref. |
| S15 | PR cair setelah subcooling MP | pc-ref (MP) → titik bagi MP | 22,979 | −19,93 | L | 15.030,8 | 508,58 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −16,379 | D1. |
| S16 | PR cair ke katup lv1 | titik bagi MP → lv1 | 22,979 | −19,93 | L | 1.097,7 | 37,14 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −16,379 | D1: P&ID lewat pr-aux1. |
| S17 | PR cair ke katup lv3 | titik bagi MP → lv3 | 22,979 | −19,93 | L | 8.327,8 | 281,78 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −16,379 | D1: P&ID lewat pr-aux2. |
| S18 | PR cair ke subcooling LP | titik bagi MP → pc-ref (LP, lintasan panas PR) | 22,979 | −19,93 | L | 5.605,3 | 189,66 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −16,379 | D1. |
| S19 | PR cair setelah subcooling LP | pc-ref (LP) → titik bagi LP | 22,479 | −52,37 | L | 5.605,3 | 189,66 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −19,203 | D1. |
| S20 | PR cair ke katup lv2 | titik bagi LP → lv2 | 22,479 | −52,37 | L | 1.247,3 | 42,20 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −19,203 | D2: di P&ID cabang dari jalur MP (keadaan S16). |
| S21 | PR cair ke katup lv4 | titik bagi LP → lv4 | 22,479 | −52,37 | L | 4.358,0 | 147,46 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −19,203 |  |
| S22 | PR setelah lv1 ke drum td1 | lv1 → td1 | 8,687 | −26,81 | 2P (0,052) | 1.097,7 | 37,14 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −16,379 |  |
| S23 | PR setelah lv2 ke drum td2 | lv2 → td2 | 3,102 | −57,55 | 2P (0,034) | 1.247,3 | 42,20 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −19,203 |  |
| S24 | PR setelah lv3 ke drum td3 | lv3 → td3 | 8,687 | −26,81 | 2P (0,052) | 8.327,8 | 281,78 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −16,379 |  |
| S25 | PR setelah lv4 ke drum td4 | lv4 → td4 | 3,102 | −57,55 | 2P (0,034) | 4.358,0 | 147,46 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −19,203 |  |
| S26 | Uap PR MP dari td1 | td1 (+ kanal MP pc-ng) → header uap MP | 8,487 | −1,61 | V | 1.097,7 | 37,14 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −2,253 | D3. |
| S27 | Uap PR MP dari td3 | td3 (+ kanal MP pc-ref) → header uap MP | 8,487 | −1,61 | V | 8.327,8 | 281,78 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −2,253 | D3. |
| S28 | Header uap PR MP | header uap MP → pr-sd-mp | 8,487 | −1,61 | V | 9.425,5 | 318,92 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −2,253 |  |
| S29 | Uap PR LP dari td2 | td2 (+ kanal LP pc-ng) → header uap LP | 2,902 | −31,27 | V | 1.247,3 | 42,20 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −3,346 | D3. |
| S30 | Uap PR LP dari td4 | td4 (+ kanal LP pc-ref) → header uap LP | 2,902 | −31,27 | V | 4.358,0 | 147,46 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −3,346 | D3. |
| S31 | Header uap PR LP | header uap LP → pr-sd-lp | 2,902 | −31,27 | V | 5.605,3 | 189,66 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −3,346 | Titik masuk FF-3 (S34) di header ini. |
| S32 | PR ke sistem 26/27 | header uap LP → System 26/27 (di luar model) | 2,902 | −31,27 | V | 0,0 | 0,00 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −3,346 | D7: tidak dimodelkan; kandidat outlet PR. |
| S33 | Dari System 27 (produk cair tanpa N2) | System 27 (di luar model) → rv-27 |  |  |  | 0,0 | 0,00 | 0,0000 / 0,9130 / 0,0590 / 0,0280 |  | D7: keadaan sumber belum diketahui. |
| S34 | Make-up System 27 ke header PR LP | rv-27 → S31 (header uap LP) |  |  |  | 0,0 | 0,00 | 0,0000 / 0,9130 / 0,0590 / 0,0280 |  | D7. |
| S35 | Uap PR LP ke casing LP | pr-sd-lp → pr-k1 | 2,902 | −31,27 | V | 5.605,3 | 189,66 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −3,346 |  |
| S36 | Uap PR MP ke side inlet casing HP | pr-sd-mp → pr-k2 (side inlet) | 8,487 | −1,61 | V | 9.425,5 | 318,92 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −2,253 |  |
| S37 | Discharge casing LP | pr-k1 → pr-k2 (titik campur) | 8,487 | 24,43 | V | 5.605,3 | 189,66 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −0,677 |  |
| S38 | Suction casing HP (campuran) | titik campur di pr-k2 → pr-k2 (tahap HP) | 8,487 | 8,21 | V | 15.030,8 | 508,58 | 0,0000 / 0,0000 / 0,7314 / 0,2686 | −1,665 | Pencampuran di dalam pr-k2. |
| S39 | Discharge kompresor LR | lr-k → lr-c | 19,705 | 67,77 | V | 5.568,6 | 162,91 | 0,0000 / 0,0912 / 0,8756 / 0,0332 | 1,366 |  |
| S40 | LR setelah seawater cooler | lr-c → pc-ref (MP) | 19,205 | 12,00 | V | 5.568,6 | 162,91 | 0,0000 / 0,0912 / 0,8756 / 0,0332 | −1,972 |  |
| S41 | LR di antara level MP dan LP | pc-ref (MP) → pc-ref (LP) | 18,705 | −19,93 | 2P (0,218) | 5.568,6 | 162,91 | 0,0000 / 0,0912 / 0,8756 / 0,0332 | −11,926 | Di dalam blok pc-ref. |
| S42 | LR hasil precooling | pc-ref (LP) → lchx (tube LR) | 18,205 | −52,37 | L | 5.568,6 | 162,91 | 0,0000 / 0,0912 / 0,8756 / 0,0332 | −16,684 | Titik masuk FF-1 (S06). |
| S43 | LR subcooled ke katup JT | lchx (tube LR) → lr-jt | 17,705 | −85,02 | L | 5.568,6 | 162,91 | 0,0000 / 0,0912 / 0,8756 / 0,0332 | −19,125 |  |
| S44 | LR setelah katup JT | lr-jt → lr-drum | 2,286 | −93,18 | 2P (0,066) | 5.568,6 | 162,91 | 0,0000 / 0,0912 / 0,8756 / 0,0332 | −19,125 |  |
| S45 | Uap LR dari separator | lr-drum → lchx (shell, distributor uap) | 2,286 | −93,18 | V | 368,6 | 7,64 | 0,0000 / 0,6669 / 0,3321 / 0,0009 | −4,660 | D6. |
| S46 | Cairan LR dari separator | lr-drum → lchx (shell, distributor cair) | 2,286 | −93,18 | L | 5.199,9 | 155,27 | 0,0000 / 0,0504 / 0,9142 / 0,0355 | −20,151 | D6. |
| S47 | LR menguap, superheated | lchx (shell) → lr-sd | 2,086 | −60,15 | V | 5.568,6 | 162,91 | 0,0000 / 0,0912 / 0,8756 / 0,0332 | −4,208 |  |
| S48 | Uap LR ke kompresor | lr-sd → lr-k | 2,086 | −60,15 | V | 5.568,6 | 162,91 | 0,0000 / 0,0912 / 0,8756 / 0,0332 | −4,208 |  |
| S49 | Discharge SR tingkat 1 | sr-k1 → sr-ic | 30,905 | 93,15 | V | 6.177,5 | 128,59 | 0,0743 / 0,6488 / 0,2769 / 0,0000 | 2,288 |  |
| S50 | SR setelah intercooler | sr-ic → sr-k2 | 30,405 | 12,00 | V | 6.177,5 | 128,59 | 0,0743 / 0,6488 / 0,2769 / 0,0000 | −1,400 |  |
| S51 | Discharge SR tingkat 2 | sr-k2 → sr-ac | 60,000 | 67,14 | V | 6.177,5 | 128,59 | 0,0743 / 0,6488 / 0,2769 / 0,0000 | 0,471 |  |
| S52 | SR setelah aftercooler | sr-ac → pc-ref (MP) | 59,500 | 12,00 | V | 6.177,5 | 128,59 | 0,0743 / 0,6488 / 0,2769 / 0,0000 | −2,334 |  |
| S53 | SR di antara level MP dan LP | pc-ref (MP) → pc-ref (LP) | 59,000 | −19,93 | V | 6.177,5 | 128,59 | 0,0743 / 0,6488 / 0,2769 / 0,0000 | −4,229 | Di dalam blok pc-ref. |
| S54 | SR hasil precooling | pc-ref (LP) → lchx (tube SR) | 58,500 | −52,37 | 2P (0,392) | 6.177,5 | 128,59 | 0,0743 / 0,6488 / 0,2769 / 0,0000 | −8,565 | Dua fasa masuk lchx. |
| S55 | SR keluar lchx | lchx (tube SR) → schx (tube SR) | 58,000 | −85,02 | L | 6.177,5 | 128,59 | 0,0743 / 0,6488 / 0,2769 / 0,0000 | −12,173 | Titik masuk FF-2 (S09). |
| S56 | SR subcooled ke katup bypass | schx (tube SR) → sr-byp | 57,500 | −155,00 | L | 6.177,5 | 128,59 | 0,0743 / 0,6488 / 0,2769 / 0,0000 | −16,543 | D5: seluruh aliran lewat bypass pada basis v10. |
| S57 | SR subcooled ke expander | schx (tube SR) → sr-exp | 57,500 | −155,00 | L | 0,0 | 0,00 | 0,0743 / 0,6488 / 0,2769 / 0,0000 | −16,543 | D5. |
| S58 | SR setelah bypass JT | sr-byp → sr-drum | 2,349 | −158,89 | 2P (0,065) | 6.177,5 | 128,59 | 0,0743 / 0,6488 / 0,2769 / 0,0000 | −16,543 |  |
| S59 | SR setelah expander | sr-exp → sr-drum | 2,349 | −158,89 | 2P (0,065) | 0,0 | 0,00 | 0,0743 / 0,6488 / 0,2769 / 0,0000 | −16,543 | D5. |
| S60 | Uap SR dari separator | sr-drum → schx (shell) | 2,349 | −158,89 | V | 399,7 | 9,36 | 0,6155 / 0,3842 / 0,0003 / 0,0000 | −5,807 | D6. |
| S61 | Cairan SR dari separator | sr-drum → schx (shell) | 2,349 | −158,89 | L | 5.777,8 | 119,23 | 0,0369 / 0,6671 / 0,2960 / 0,0000 | −17,285 | D6. |
| S62 | SR menguap, superheated | schx (shell) → sr-sd | 2,149 | −88,03 | V | 6.177,5 | 128,59 | 0,0743 / 0,6488 / 0,2769 / 0,0000 | −4,325 |  |
| S63 | Uap SR ke tingkat 1 | sr-sd → sr-k1 | 2,149 | −88,03 | V | 6.177,5 | 128,59 | 0,0743 / 0,6488 / 0,2769 / 0,0000 | −4,325 |  |

## Unit

**feed-sw**, Seawater cooler gas umpan. Masuk S01; keluar S02. Lingkup: full 12 (equipment/01). Di hulu batas v10 (D8). Model 12 langkah ada di equipment/01 pada basis lain.
- Q ke air laut = F(h_S01 − h_S02) = 10.327,5 × (−0,548 − (−1,782)) / 1000 = 12,737 MW
- Air laut minimum (6 → 15 °C): 354 kg/s = 1244 m3/jam

**pc-ng**, NG precooler (plate-fin, PR pada level MP dan LP). Masuk S02, S03, S22, S23; keluar S03, S04, S26, S29. Lingkup: full 12 (subsistem PR; equipment/02). v10: NGPC-MP dan NGPC-LP. Sisi dingin = drum td1/td2 + kanal (D3).
- Seksi MP: NG: S02 → S03, 10.327,5 mol/s × (−1,782 − (−3,283)) kJ/mol = 15,507 MW
-   sisi dingin PR MP: 1.097,7 mol/s × (−2,253 − (−16,379)) = 15,507 MW
- Seksi LP: NG: S03 → S04, 10.327,5 mol/s × (−3,283 − (−5,198)) kJ/mol = 19,779 MW
-   sisi dingin PR LP: 1.247,3 mol/s × (−3,346 − (−19,203)) = 19,779 MW
- UA v10: MP 1,137 MW/K, LP 1,784 MW/K (aktif pada batas UA). Approach minimum MP 6,88 K, LP 5,18 K

**pc-ref**, Refrigerant precooler (plate-fin): LR, SR, dan PR cair di v10. Masuk S14, S40, S52, S18, S41, S53, S24, S25; keluar S15, S41, S53, S19, S42, S54, S27, S30. Lingkup: full 12 (subsistem PR; equipment/02). v10: RPC-MP dan RPC-LP. PR cair sebagai aliran panas (D1).
- Seksi MP, PR cair: S14 → S15, 15.030,8 mol/s × (−13,019 − (−16,379)) kJ/mol = 50,507 MW
- Seksi MP, LR: S40 → S41, 5.568,6 mol/s × (−1,972 − (−11,926)) kJ/mol = 55,426 MW
- Seksi MP, SR: S52 → S53, 6.177,5 mol/s × (−2,334 − (−4,229)) kJ/mol = 11,707 MW
-   total panas MP = 117,639 MW; sisi dingin PR MP: 8.327,8 × (−2,253 − (−16,379)) = 117,639 MW
- Seksi LP, PR cair: S18 → S19, 5.605,3 mol/s × (−16,379 − (−19,203)) kJ/mol = 15,827 MW
- Seksi LP, LR: S41 → S42, 5.568,6 mol/s × (−11,926 − (−16,684)) kJ/mol = 26,494 MW
- Seksi LP, SR: S53 → S54, 6.177,5 mol/s × (−4,229 − (−8,565)) kJ/mol = 26,785 MW
-   total panas LP = 69,106 MW; sisi dingin PR LP: 4.358,0 × (−3,346 − (−19,203)) = 69,106 MW
- UA v10: MP 10,879 MW/K, LP 5,283 MW/K. Approach minimum MP 6,88 K, LP 5,18 K

**td1**, Thermosiphon drum PR, level MP (pc-ng). Masuk S22; keluar S26. Lingkup: 1-3 + cek. Digabung dengan kanal exchanger di v10 (D3).
- Massa: 1.097,7 mol/s masuk = 1.097,7 mol/s uap keluar (cairan bersirkulasi di loop thermosiphon, tidak keluar)
- Masuk dua fasa: β = 5,2 % uap pada −26,81 °C, 8,687 bar
- Panas penguapan diambil dari kanal pc-ng (MP): 1.097,7 × (−2,253 − (−16,379)) = 15,507 MW

**td2**, Thermosiphon drum PR, level LP (pc-ng). Masuk S23; keluar S29. Lingkup: 1-3 + cek. Digabung dengan kanal exchanger di v10 (D3).
- Massa: 1.247,3 mol/s masuk = 1.247,3 mol/s uap keluar (cairan bersirkulasi di loop thermosiphon, tidak keluar)
- Masuk dua fasa: β = 3,4 % uap pada −57,55 °C, 3,102 bar
- Panas penguapan diambil dari kanal pc-ng (LP): 1.247,3 × (−3,346 − (−19,203)) = 19,779 MW

**td3**, Thermosiphon drum PR, level MP (pc-ref). Masuk S24; keluar S27. Lingkup: 1-3 + cek. Digabung dengan kanal exchanger di v10 (D3).
- Massa: 8.327,8 mol/s masuk = 8.327,8 mol/s uap keluar (cairan bersirkulasi di loop thermosiphon, tidak keluar)
- Masuk dua fasa: β = 5,2 % uap pada −26,81 °C, 8,687 bar
- Panas penguapan diambil dari kanal pc-ref (MP): 8.327,8 × (−2,253 − (−16,379)) = 117,639 MW

**td4**, Thermosiphon drum PR, level LP (pc-ref). Masuk S25; keluar S30. Lingkup: 1-3 + cek. Digabung dengan kanal exchanger di v10 (D3).
- Massa: 4.358,0 mol/s masuk = 4.358,0 mol/s uap keluar (cairan bersirkulasi di loop thermosiphon, tidak keluar)
- Masuk dua fasa: β = 3,4 % uap pada −57,55 °C, 3,102 bar
- Panas penguapan diambil dari kanal pc-ref (LP): 4.358,0 × (−3,346 − (−19,203)) = 69,106 MW

**lv1**, Katup level PR (MP), berfungsi sebagai katup JT. Masuk S16; keluar S22. Lingkup: full 12 (MV; subsistem PR). v10: katup pr1 (MP) dan pr2 (LP), satu katup per level; pembagian NG/refrigerant precooler mengikuti duty.
- Isentalpik: h = −16,379 kJ/mol; P 22,979 → 8,687 bar; T −19,93 → −26,81 °C; uap keluar 5,2 %

**lv2**, Katup level PR (LP), berfungsi sebagai katup JT. Masuk S20; keluar S23. Lingkup: full 12 (MV; subsistem PR). v10: katup pr1 (MP) dan pr2 (LP), satu katup per level; pembagian NG/refrigerant precooler mengikuti duty.
- Isentalpik: h = −19,203 kJ/mol; P 22,479 → 3,102 bar; T −52,37 → −57,55 °C; uap keluar 3,4 %

**lv3**, Katup level PR (MP), berfungsi sebagai katup JT. Masuk S17; keluar S24. Lingkup: full 12 (MV; subsistem PR). v10: katup pr1 (MP) dan pr2 (LP), satu katup per level; pembagian NG/refrigerant precooler mengikuti duty.
- Isentalpik: h = −16,379 kJ/mol; P 22,979 → 8,687 bar; T −19,93 → −26,81 °C; uap keluar 5,2 %

**lv4**, Katup level PR (LP), berfungsi sebagai katup JT. Masuk S21; keluar S25. Lingkup: full 12 (MV; subsistem PR). v10: katup pr1 (MP) dan pr2 (LP), satu katup per level; pembagian NG/refrigerant precooler mengikuti duty.
- Isentalpik: h = −19,203 kJ/mol; P 22,479 → 3,102 bar; T −52,37 → −57,55 °C; uap keluar 3,4 %

**pr-acc**, Akumulator PR. Masuk S13; keluar S14. Lingkup: 1-3 + cek. Tidak ada persamaan di v10 selain neraca massa.
- Massa: 508,6 kg/s masuk = keluar (level tetap, dM/dt = 0)
- Cair jenuh pada 12,00 °C, 23,479 bar (batas kondensasi pr.cond aktif)

**pr-aux1**, Flash drum PR dengan side exchanger (fungsi belum dikonfirmasi). Masuk -; keluar -. Lingkup: terbuka. Tidak dimodelkan (D1).
- Aliran yang lewat di P&ID: 2.345,0 mol/s PR cair (ke td1/td2)

**pr-aux2**, Flash drum PR dengan side exchanger (fungsi belum dikonfirmasi). Masuk -; keluar -. Lingkup: terbuka. Tidak dimodelkan (D1).
- Aliran yang lewat di P&ID: 12.685,8 mol/s PR cair (ke td3/td4)

**pr-c1**, Desuperheater/kondensor air laut PR (1). Masuk S11; keluar S12. Lingkup: full 12 (subsistem PR). D4.
- Q = 15.030,8 × (1,089 − (−2,197)) / 1000 = 49,403 MW
- Air laut minimum: 1374 kg/s = 4826 m3/jam

**pr-c2**, Kondensor air laut PR (2). Masuk S12; keluar S13. Lingkup: full 12 (subsistem PR). D4.
- Q = 15.030,8 × (−2,197 − (−13,019)) / 1000 = 162,660 MW
- Air laut minimum: 4524 kg/s = 15889 m3/jam
- Total pr-c1 + pr-c2 = 212,063 MW (v10 swDuty.pr = 212,063 MW)

**pr-sd-mp**, Suction drum PR, MP. Masuk S28; keluar S36. Lingkup: 1-3 + cek. Tidak ada persamaan di v10.
- Uap kering 9.425,5 mol/s pada −1,61 °C, 8,487 bar; cairan dikeluarkan = 0

**pr-sd-lp**, Suction drum PR, LP. Masuk S31, S34; keluar S35. Lingkup: 1-3 + cek. Tidak ada persamaan di v10.
- Uap kering 5.605,3 mol/s pada −31,27 °C, 2,902 bar; cairan dikeluarkan = 0

**pr-k1**, Kompresor PR, casing LP. Masuk S35; keluar S37. Lingkup: full 12 (subsistem PR). v10: PR1.
- P2/P1 = 8,487 / 2,902 = 2,924
- W = F (h2 − h1) = 5.605,3 × (−0,677 − (−3,346)) / 1000 = 14,958 MW (ηs = 0,82)
- Suhu −31,27 → 24,43 °C

**pr-k2**, Kompresor PR, casing MP/HP (dengan titik campur). Masuk S37, S36; keluar S11. Lingkup: full 12 (subsistem PR). v10: PR.mix dan PR2.
- Campur: (5.605,3 × −0,677 + 9.425,5 × −2,253) / 15.030,8 = −1,665 kJ/mol → 8,21 °C (S38)
- P2/P1 = 23,979 / 8,487 = 2,825
- W = F (h2 − h1) = 15.030,8 × (1,089 − (−1,665)) / 1000 = 41,408 MW (ηs = 0,82)
- Suhu 8,21 → 68,59 °C

**lr-k**, Kompresor LR. Masuk S48; keluar S39. Lingkup: full 12 (subsistem LR). v10: LR.
- P2/P1 = 19,705 / 2,086 = 9,448
- W = F (h2 − h1) = 5.568,6 × (1,366 − (−4,208)) / 1000 = 31,040 MW (ηs = 0,82)
- Suhu −60,15 → 67,77 °C

**lr-c**, Seawater cooler LR. Masuk S39; keluar S40. Lingkup: full 12 (subsistem LR). v10: swLR.
- Q = 5.568,6 × (1,366 − (−1,972)) / 1000 = 18,592 MW
- Air laut minimum: 517 kg/s = 1816 m3/jam

**lr-sd**, Suction drum LR. Masuk S47; keluar S48. Lingkup: 1-3 + cek. Tidak ada persamaan di v10.
- Uap kering 5.568,6 mol/s pada −60,15 °C, 2,086 bar; cairan = 0

**lchx**, Liquefaction SWHE (tube NG, LR, SR; LR menguap di shell). Masuk S04, S42, S54, S45, S46; keluar S07, S43, S55, S47. Lingkup: full 12 (equipment/04). v10: LCHX.
- Tube NG: S04 → S07, 10.327,5 mol/s × (−5,198 − (−9,767)) kJ/mol = 47,180 MW
- Tube LR: S42 → S43, 5.568,6 mol/s × (−16,684 − (−19,125)) kJ/mol = 13,596 MW
- Tube SR: S54 → S55, 6.177,5 mol/s × (−8,565 − (−12,173)) kJ/mol = 22,292 MW
- Total tube = 83,068 MW; shell: 5.568,6 × −4,208 − (368,6 × −4,660 + 5.199,9 × −20,151) = 83,068 MW
- UA v10 12,282 MW/K (aktif), approach minimum 3,75 K

**lr-drum**, Separator LR setelah katup JT. Masuk S44; keluar S45, S46. Lingkup: 1-3 + cek. D6.
- F = V + L: 5.568,6 = 368,6 + 5.199,9 mol/s (β = 6,62 %)
- Uap y (N2/C1/C2/C3) = 0,0000 / 0,6669 / 0,3321 / 0,0009
- Cair x = 0,0000 / 0,0504 / 0,9142 / 0,0355

**lr-jt**, Katup JT LR. Masuk S43; keluar S44. Lingkup: full 12 (MV; subsistem LR). v10: katup lr.
- Isentalpik: h = −19,125 kJ/mol; P 17,705 → 2,286 bar; T −85,02 → −93,18 °C; uap 6,6 %

**sr-k1**, Kompresor SR, tingkat 1. Masuk S63; keluar S49. Lingkup: full 12 (subsistem SR). v10: SR1.
- P2/P1 = 30,905 / 2,149 = 14,382
- W = F (h2 − h1) = 6.177,5 × (2,288 − (−4,325)) / 1000 = 40,856 MW (ηs = 0,82)
- Suhu −88,03 → 93,15 °C

**sr-k2**, Kompresor SR, tingkat 2. Masuk S50; keluar S51. Lingkup: full 12 (subsistem SR). v10: SR2.
- P2/P1 = 60,000 / 30,405 = 1,973
- W = F (h2 − h1) = 6.177,5 × (0,471 − (−1,400)) / 1000 = 11,557 MW (ηs = 0,82)
- Suhu 12,00 → 67,14 °C

**sr-ic**, Intercooler air laut SR. Masuk S49; keluar S50. Lingkup: full 12 (subsistem SR). v10: swSRic.
- Q = 6.177,5 × (2,288 − (−1,400)) / 1000 = 22,783 MW
- Air laut minimum: 634 kg/s = 2226 m3/jam

**sr-ac**, Aftercooler air laut SR. Masuk S51; keluar S52. Lingkup: full 12 (subsistem SR). v10: swSRac.
- Q = 6.177,5 × (0,471 − (−2,334)) / 1000 = 17,327 MW
- Air laut minimum: 482 kg/s = 1693 m3/jam

**sr-sd**, Suction drum SR. Masuk S62; keluar S63. Lingkup: 1-3 + cek. Tidak ada persamaan di v10.
- Uap kering 6.177,5 mol/s pada −88,03 °C, 2,149 bar; cairan = 0

**schx**, Subcooling SWHE (tube NG, SR; SR menguap di shell). Masuk S07, S55, S60, S61; keluar S10, S56, S62. Lingkup: full 12 (equipment/05). v10: SCHX.
- Tube NG: S07 → S10, 10.327,5 mol/s × (−9,767 − (−14,461)) kJ/mol = 48,481 MW
- Tube SR: S55 → S56, 6.177,5 mol/s × (−12,173 − (−16,543)) kJ/mol = 26,992 MW
- Total tube = 75,473 MW; shell: 75,473 MW
- UA v10 9,614 MW/K (aktif), approach minimum 3,01 K

**sr-drum**, Separator SR setelah expander/JT. Masuk S58, S59; keluar S60, S61. Lingkup: 1-3 + cek. D6.
- F = V + L: 6.177,5 = 399,7 + 5.777,8 mol/s (β = 6,47 %)
- Uap y = 0,6155 / 0,3842 / 0,0003 / 0,0000
- Cair x = 0,0369 / 0,6671 / 0,2960 / 0,0000

**sr-exp**, Liquid expander SR dengan generator. Masuk S57; keluar S59. Lingkup: full 12 (subsistem SR). D5.
- Aliran 0 pada basis v10 (D5). Uji terpisah: model/v10/docs/09.md.

**sr-byp**, Katup bypass JT SR. Masuk S56; keluar S58. Lingkup: full 12 (MV; subsistem SR). v10: katup sr (jtSR).
- Isentalpik: h = −16,543 kJ/mol; P 57,500 → 2,349 bar; T −155,00 → −158,89 °C; uap 6,5 %

**pr-m**, Motor listrik (SC, JC). Masuk -; keluar -. Lingkup: di dalam subsistem kompresor. v10: batas motor.
- Daya poros = 14,958 + 41,408 = 56,366 MW; listrik = poros / 0,97 = 58,110 MWe; rating 65 MWe; sisa 6,890 MWe

**lr-m**, Motor listrik (SC, JC). Masuk -; keluar -. Lingkup: di dalam subsistem kompresor. v10: batas motor.
- Daya poros = 31,040 = 31,040 MW; listrik = poros / 0,97 = 32,000 MWe; rating 32 MWe; sisa −0,000 MWe

**sr-m**, Motor listrik (SC, JC). Masuk -; keluar -. Lingkup: di dalam subsistem kompresor. v10: batas motor.
- Daya poros = 40,856 + 11,557 = 52,413 MW; listrik = poros / 0,97 = 54,034 MWe; rating 65 MWe; sisa 10,966 MWe

**ff-1 + rv-1**, Ratio control FF-1. Masuk S05; keluar S06. Lingkup: full 12 (di subsistem loop). D7.
- Aliran wild (sirkulasi) = 5.568,6 mol/s (S47); rasio make-up = 0 pada basis v10; aliran make-up = 0
- Komposisi sumber (N2/C1/C2/C3) = 0,0181 / 0,9462 / 0,0280 / 0,0077

**ff-2 + rv-2**, Ratio control FF-2. Masuk S08; keluar S09. Lingkup: full 12 (di subsistem loop). D7.
- Aliran wild (sirkulasi) = 6.177,5 mol/s (S62); rasio make-up = 0 pada basis v10; aliran make-up = 0
- Komposisi sumber (N2/C1/C2/C3) = 0,0181 / 0,9462 / 0,0280 / 0,0077

**ff-3 + rv-27**, Ratio control FF-3. Masuk S33; keluar S34. Lingkup: full 12 (di subsistem loop). D7.
- Aliran wild (sirkulasi) = 15.030,8 mol/s (S11); rasio make-up = 0 pada basis v10; aliran make-up = 0
- Komposisi sumber (N2/C1/C2/C3) = 0,0000 / 0,9130 / 0,0590 / 0,0280

**lng-out**, Batas model: produk LNG. Masuk S10; keluar -. Lingkup: -. End flash, NRU, storage di luar model.
- 10.327,5 mol/s = 174,19 kg/s = 627,1 t/jam pada −155,00 °C, 60,000 bar
- Nilai energi produk (HHV) = 31.837,4 MMBtu/jam

**gtg**, Power island (5 GT generator, di luar System 25). Masuk -; keluar -. Lingkup: -. Konstanta di model/v10/plant.py.
- Listrik ke motor = 144,143 MWe; bahan bakar = W/0,97/0,42 × 3,6/1,0551 × 1,109 = 1.298,7 MMBtu/jam
- CO2 = 68,91 t/jam; biaya bahan bakar 11.688,18 + karbon 6.571,03 = J 18.259,21 USD/jam

## Perbedaan P&ID dan model v10

- **D1.** Jalur PR cair. Di P&ID: akumulator → pr-aux1/pr-aux2 (flash drum dengan side exchanger, fungsi belum dikonfirmasi) → katup level. Di v10: seluruh PR cair didinginkan lanjut (subcooling) sebagai aliran panas di pc-ref seksi MP, lalu dibagi; sisanya didinginkan lagi di seksi LP. P&ID menulis pc-ref "mendinginkan LR dan SR" saja. Basis Statoil (Jensen 2003, Tabel E.5) mencantumkan PR cair sebagai aliran panas di tahap NG1A, 1.606.918 kg/jam dari 12 ke −21 °C, dan di NG1B, 551.308 kg/jam dari −21 ke −53 °C. Data ini mendukung jalur v10. Fungsi pr-aux1/pr-aux2 tetap perlu dikonfirmasi.
- **D2.** Umpan drum td2 (level LP di NG precooler). Di P&ID cabangnya keluar dari jalur MP (cairan pada keadaan S16, sekitar −20 °C). Di v10 drum ini diberi cairan dari seksi LP (keadaan S19, sekitar −52 °C).
- **D3.** Thermosiphon. Di P&ID: cairan drum bersirkulasi ke kanal exchanger dan kembali dua fasa. Di v10: drum dan kanal digabung menjadi satu sisi dingin; PR keluar sebagai uap superheated 10 K (asumsi Jensen & Skogestad 2006). Drum nyata memberi uap yang mendekati jenuh. Laju sirkulasi internal tidak dimodelkan.
- **D4.** pr-c1 dan pr-c2 digabung di v10 (satu duty prDis → prLiq). Pembagian di titik embun adalah asumsi peta ini.
- **D5.** Expander SR (sr-exp). v10 menurunkan tekanan SR lewat bypass JT (isentalpik). Expander hanya diuji terpisah (model/v10/docs/09.md).
- **D6.** Separator lr-drum dan sr-drum. v10 mengirim aliran dua fasa ke shell sebagai satu aliran. Pembagian uap/cair di peta ini adalah flash pada kondisi drum, sebelum kedua fasa bergabung lagi di shell.
- **D7.** Make-up dan outlet. Aliran FF-1, FF-2, FF-3 nol pada basis tunak v10 (komposisi tetap). Jalur "PR ke sistem 26/27" (garis 24) tidak dimodelkan: kandidat outlet PR. Outlet LR dan SR tidak tergambar.
- **D8.** Seawater cooler umpan berada di hulu batas v10 (v10 mulai dari gas 12 °C, 62 bar). Keadaan masuk dari basis equipment 01 [ASUMSI 40 °C].
- **D9.** Air laut tidak dimodelkan di v10: refrigeran keluar setiap cooler pada 12 °C. Laju air laut di peta ini adalah laju minimum pada batas izin 15 °C.

**Temuan untuk outlet PR.** Tabel E.5 (Jensen 2003, basis Statoil) tidak menutup neraca massa PR. Di NG1A masuk 1.606.918 kg/jam PR cair dan 969.466 kg/jam menguap, jadi tersisa 637.452 kg/jam; yang masuk NG1B hanya 551.308 kg/jam (selisih 86.144 kg/jam). Di NG1B 551.308 kg/jam masuk dan 505.572 kg/jam menguap (selisih 45.736 kg/jam). Total sekitar 131.880 kg/jam, kira-kira 8,2 % sirkulasi PR, keluar dari rangkaian precooler. Selisih ini cocok dengan garis P&ID "PR ke sistem lain (refrigeran ke heat exchanger 26-/27-)" (S32). Ini interpretasi, belum dikonfirmasi; relevan untuk pertanyaan outlet loop PR.

## Kewajaran

| Besaran | Model | Data publik |
|---|---|---|
| Suhu NG setelah precooling | −52,4 °C | −50 °C (OGJ 2007, Statoil) |
| Suhu NG setelah liquefaction | −85,0 °C | −80 °C (OGJ 2007) |
| Suhu LNG | −155,0 °C | −155 °C (OGJ 2007; J&S 2006) |
| Tekanan NG di SWHE | 61,0 → 60,0 bar | sekitar 60 bar (OGJ 2007) |
| Daya kompresor total | 139,8 MW (ηs 0,82 [ASUMSI]) | 127 MW untuk 4,3 Mtpa (OGJ 2007) |
| Beban motor PR/LR/SR | 58,1 / 32,0 / 54,0 MWe | rating 65 / 32 / 65 MWe (Siemens 2020: 2×65 + 32 MW) |
| Produksi LNG | 627 t/jam | 4,3 Mtpa ≈ 491 t/jam pada 8760 jam |
| Energi spesifik | 223 kWh/t | 234 (Statoil) – 243 (Linde) kWh/t |
| Air laut minimum (semua cooler refrigeran + umpan) | 7885 kg/s = 27693 m3/jam | 43 000 m3/jam (data Hammerfest, equipment 01 no. 19) |

## Yang perlu dicek (checkpoint 1)

1. Garis P&ID: apakah setiap aliran S01–S63 sudah keluar dari unit dan masuk ke unit yang benar? Terutama distribusi PR cair (S14–S25), titik masuk make-up System 27 (S34, di header uap LP sebelum pr-sd-lp) dan garis PR ke sistem 26/27 (S32).
2. D1: jalur PR cair. Usul: ikuti v10 (PR cair didinginkan di pc-ref), karena didukung Tabel E.5 basis Statoil. pr-aux1/pr-aux2 ditanyakan ke Pak Risvan.
3. D2: umpan td2. Usul: tetap seperti v10 (cairan dari seksi LP) sampai ada konfirmasi; dampak alternatif dihitung di kartu td2.
4. D3: superheat 10 K di keluaran PR (asumsi Jensen & Skogestad 2006) dipertahankan di model; drum thermosiphon nyata memberi uap mendekati jenuh. Ini dicatat di kartu td1–td4 dan pr-sd.
5. D5: expander SR di luar basis terpadu (semua lewat bypass), seperti v10. Bila expander dimasukkan, daya kompresi SR turun dan suhu SR setelah ekspansi lebih rendah.
6. Suhu gas umpan masuk 40 °C (asumsi equipment 01) untuk feed-sw.
