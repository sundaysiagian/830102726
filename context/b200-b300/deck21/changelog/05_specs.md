## Draft 14: audit 05_specs (36 findings)
| ID | Sev | Finding (short) | Disposition | Draft-21 evidence / reason |
|---|---|---|---|---|
| F1 | gap | Vague words ("realistis", "mendekati ideal", "Cukup cepat") | implemented | S8: "gangguan sinyal yang dapat diatur (S25–S27)"; "mendekati ideal" and "Cukup cepat" no longer in the deck; S36 "galat yang dibatasi S01–S02" |
| F2 | gap | S39 has no number | implemented | S14 S42: "Jumlah masukan catu DC dari luar kotak \| ≤ 2 \| 1" |
| F3 | gap | S29 not verifiable inside S27 range; S42 "lulus*" | implemented | S12 S29 "100–103 %" with overload moved to S24; S23 "bersyarat: diukur di PoC" |
| F4 | VIOLATION | S4 "only 5 V and 3,3 V" vs 19 V inside | implemented | S4: "Di dalam kotak hanya 19 V, 5 V, 3,3 V DC (≤ 20 V, S43)" |
| F5 | gap | 7 specs cite only [ASUMSI]; no Alasan column | implemented | S43–S45 Lampiran E "ID \| TA \| Alasan \| Sumber", one row per S01–S45 |
| F6 | gap | Realism of S42 and S31 unproven | implemented | S30 PoC: "Model dinamik di papan kilang (S04)", "Waktu nyala papan kilang (S32) … ≤ 120 s \| L2" |
| F7 | VIOLATION | S39 names HOW (adaptor) | implemented | S42 numeric "≤ 2"; adaptor choice on S26 "Catu: adaptor 19 V 45 W bawaan papan kilang" |
| F8 | gap | Verification labelled "B500 (pratinjau)" | implemented | S15: "B200, Subbab 3: rencana verifikasi (dijalankan di B500)" |
| F9 | gap | No per-spec verification procedure | implemented | S46–S48 Lampiran F: "ID \| Prosedur \| Alat \| Lulus bila \| Ulangan", S01–S45; S24 row "air laut 8–9 °C" (range, not exact) |
| F10 | gap | S07 has no tolerance | implemented | see F15 |
| F11 | gap | No reliability/availability spec | implemented | S13 S38: "Operasi kontinu tanpa FAULT, reset, atau kehilangan log \| ≥ 8 jam \| ≥ 24 jam" |
| F12 | gap | No ambient condition; manufacturability qualitative | implemented | S9: "Kondisi uji umum: suhu ruang 20–30 °C, catu nominal, pemanasan 15 menit"; S14 S44 "20–30 °C". Optional reassembly-time spec not added |
| F13 | gap | Method "log" only / "daftar periksa" | GAP | Most rows now "log + skrip"; still bare: S11 "log", S25 "log", S28–S30 "log model", S22 "log daerah", S23 "log perintah" (S10 register and Lampiran F) |
| F14 | gap | Bad test-plan examples; "3–10 kali" not exact | GAP | S15 "Uji sistem (T-S01…T-S45)" and exact repeats in Lampiran F done; but S32 traceability still has "penganalisis logika 1 jam" (P3 row) and "meter daya, timbang, ukur" (Batasan row) instead of test IDs |
| F15 | gap | S07 no tolerance; rename | implemented | S9 S07 "Periode lapisan setpoint (c = Hy) dan kendali rasio"; S46 pass: "rerata dalam ±1 %, jitter seperti S06" |
| F16 | gap | S01 vs S02 USD/jam relation unclear | implemented | S9 S01 "Galat nilai tunak CV dan MV … ≤ 5 % rentang"; USD/jam loss spec removed, cost only on S37 |
| F17 | gap | J* basis ambiguous | implemented | S01: "terhadap v10 pada gangguan yang sama" |
| F18 | gap | S04 (step) only [ASUMSI] | implemented | S43 S03: "≤ θ terkecil/28 … turunan dari S05 dan θ terkecil 0,28 s" |
| F19 | gap | S10 (resolution) method only "log" | implemented | S46 S11: "naikkan nilai kirim satu kode; catat perubahan terkecil yang terbaca" |
| F20 | gap | S14 (frame loss) no frame count | implemented | S46 S15: "≥ 36.000 bingkai (1 jam, 10 Hz)"; S43 "≤ 1 bingkai per 100 s" |
| F21 | gap | S42 "lulus*", ID out of sequence | implemented | renumbered to S04; S23 "bersyarat: diukur di PoC" |
| F22 | gap | S23 (fault types) unnamed | implemented | S12 S25 "(bias, derau, putus, katup macet)"; S44 Ideal "+ nilai beku dan tunda" |
| F23 | gap | S24 (bias accuracy) only [ASUMSI] | implemented | S44 S26: "Bias diukur di saluran yang sama, jadi ketelitiannya sama dengan S10" |
| F24 | gap | S15 (overshoot) step size / loops missing | implemented | S11 S17 "langkah setpoint 5 % rentang"; S47 "5 loop × 3" |
| F25 | gap | S16 (settling) reference unnamed, [ASUMSI] | implemented | S11 S18 "terhadap simulasi acuan dengan PI yang sama"; S44 "Perangkat boleh memperlambat loop paling banyak 20 %" |
| F26 | gap | S18 (violations) scenarios/duration undefined | implemented | S47 S20: "3 skenario × 30 menit"; S11 "tanpa injeksi gangguan sinyal" |
| F27 | gap | S20 (spurious region switch) no window | implemented | S11 S22: "per jam, diamati ≥ 8 jam" |
| F28 | gap | S27 (gas range) lacks 110 % overload | implemented | S12 S29 one range "100–103 %"; S44 "uji beban lebih 110 % ada di S24" |
| F29 | VIOLATION | S29 demand 107,8 % > S27 max; wording | implemented | S11 S24 "Laju gas tercapai terhadap laju maksimum layak model"; "Permintaan 110 % adalah kondisi uji beban lebih yang ditetapkan tim"; procedure "air laut 8–9 °C" (footer keeps the v10 fact "≈ 107,8 % … pada air laut 9 °C") |
| F30 | gap | S31 (boot) "siap uji" undefined, 60 s unproven | implemented | S13 S32: "(kedua layar menampilkan INIT selesai) … ≤ 120 s" |
| F31 | VIOLATION | S39 not numeric, HOW | implemented | S14 S42 "≤ 2 \| 1 \| bts \| inspeksi" |
| F32 | gap | S33 "Kelengkapan" ambiguous | implemented | S13 S34: "(hash konfigurasi, skenario, CV/MV 10 Hz, peristiwa, indeks kinerja) \| 5 dari 5" |
| F33 | gap | S35 USD/jam, [ASUMSI] | implemented | S13 S36: "Galat hitung indeks kinerja … ≤ 1 %"; S45 "float32; 1 % cukup untuk membandingkan dua uji" |
| F34 | gap | S38 (mass) [ASUMSI] reason | implemented | S45 S41: "dapat dibawa satu orang ke lab atau ruang sidang" |
| F35 | gap | S40 (setup) reason, end event | implemented | S13 S37 "sampai mode AUTO tampil"; S45 "dipasang di awal sesi lab atau sidang" |
| F36 | gap | S41 contradicts S4 | implemented | S4 and S43 agree: "≤ 20 V DC" |

**Gaps:**
- F13: in the S10–S13 registers and Lampiran F (S46–S48), name the data source and the check. Use "log papan pengendali 10 Hz + skrip" for S11, "log peristiwa + skrip audit" for S25, "log model 10 Hz + skrip" for S28–S30, "log daerah + skrip hitung" for S22, and "log perintah 10 Hz + skrip" for S23.
- F14: S32 traceability, Uji (B500) column. Replace "penganalisis logika 1 jam" with "T-S03–S06, T-S08, T-S13, T-S15–S16" (P3 row) and "meter daya, timbang, ukur" with "T-S39–S43" (Batasan row).

Note: spec IDs were renumbered between draft 8 and draft 21 (e.g. old S09→S10, S22→S09, S42→S04, S29→S24, S39→S42, S41→S43). The Finding column uses the old IDs and the evidence column uses the new ones.
