**05_specs** · PPA05 "Engineering Specification & Verification" (EL4090 W5, 23 pp.) · A (rules): 12 compliant, 16 gap, 2 violation, 3 N/A · B (S01–S42): 20 compliant, 20 gap, 2 violation · total 36 gap + 4 violation.

## Findings
**A. Rules** (where a rule is fixed by a spec row in B, see that row)
F1 [gap] S8,S22,S7,S15: vague words "gangguan sinyal yang realistis", "model dinamik mendekati ideal", "Cukup cepat" → FIX: S8 "gangguan sinyal sesuai S23–S25"; S22 "Kecepatan: ≥ 10× waktu nyata (S42)"; others point to their spec ID (R1, F8; p.2–3,6–7)
F2 [gap] S12: S39 has no number → see F31 (R2; p.8,22)
F3 [gap] S9–12,S24: S29 cannot be verified inside S27 range; S42 "lulus*" is an estimate → see F25/F26, F21 (R3; p.8)
F4 [VIOLATION] S4 vs S23/S41: "Hanya 5 V dan 3,3 V di dalam kotak" but 19 V is inside; J* basis, S15 step size, S33 "kelengkapan" undefined → FIX S4: "Hanya tegangan ekstra-rendah DC (≤ 20 V: 19 V, 5 V, 3,3 V) di dalam kotak"; others F18, F23, F28 (R4, F4; p.8) ? CHECK: "ekstra-rendah" per IEC 61140 [27] (ELV limit is 120 V DC; ≤ 20 V is the team's own bound)
F5 [gap] S9–12: 7 specs cite only [ASUMSI] (S04,S14,S16,S24,S35,S38,S40) → FIX: add column "Alasan" next to "Sumber" (R5, R21, F5; p.8,17–18)
F6 [gap] S18,S20,S28: realism unproven for S42 and S31; S29 conflicts S27 → early Jetson measurement of S42/S31 or relax S31 (R6; p.8)
F7 [VIOLATION] S12: S39 names HOW ("adaptor DC bawaan papan kilang") → see F31; move adaptor choice to S20 (B300 3.4) (R7; p.8–9)
F8 [gap] S24: verification labelled "B500 (pratinjau)" → FIX: "B200, Subbab 3: Verifikasi (prosedur dijalankan di B500)" (R9, F1; p.5)
F9 [gap] S9–12,S24: no per-spec procedure; table is Kelompok/Instrumen/Ulangan per group; not 1-to-1 → FIX: appendix table "No | Spesifikasi | Metode (alat) | Prosedur | Kondisi | Ulangan", one row per S01–S43. Example rows: *S09 | ≤ 0,5 % rentang | multimeter 4½ digit | DAC diatur 11 titik 0–3,0 V, baca ADC dan multimeter, hitung galat maks | setelah kalibrasi 2 titik, suhu ruang 20–30 °C, pemanasan 15 menit | 6 saluran × 11 titik*; *S15 | ≤ 10 % | log CV 10 Hz + skrip | ubah setpoint 5 % rentang, ukur puncak terhadap nilai akhir | mode AUTO, tanpa injeksi gangguan, air laut 7,5 °C | 5 loop × 3* (R13, R24, R26, R28, F1; p.11,19–20,22) ⚠ CONFLICT: exact "7,5 °C" vs notes (use ranges, not exact values) → write "air laut 6–9 °C (S26)" or "7–8 °C"
F10 [gap] S9: S07 no tolerance → see F15 (R15; p.11–12)
F11 [gap] S24: no reliability/availability spec; "Uji ketahanan 8 jam [ASUMSI]" has no spec → FIX: add **S43 "Operasi kontinu tanpa reset atau FAULT: TA ≥ 8 jam, Ideal ≥ 24 jam, stopwatch + log"** (R18, R28, F7; p.14)
F12 [gap] S12,S23: no ambient operating condition; manufacturability qualitative → FIX: condition "suhu ruang 20–30 °C, catu nominal" on every verification row; optional **S44 "Waktu rakit ulang dari BOM dan berkas ≤ 4 jam"** (alt. "≥ 90 % komponen tersedia di Indonesia") (R19, F7; p.15)
F13 [gap] S9–12: method "log" only (S10,S13,S14,S23,S27,S28,S29) or "daftar periksa" (S33) → FIX: name data source + check, e.g. "log papan kilang 10 Hz + skrip analisis" (R23; p.19)
F14 [gap] S24,S25: "Uji sistem S01–S42", "uji mode, uji pasang", "audit log" = bad examples of p.21; "F–H 3–10 kali" not exact → FIX: "Uji sistem: tiap baris tabel verifikasi"; S25 lists S-ID per test row; give exact repetitions per spec (R25, R27; p.19–21)

**B. Spec by spec** (slide S9–S12)
F15 S07 [gap]: no tolerance, TA=Ideal → "1 s, jitter p99 ≤ 10 ms" ⚠ CONFLICT (mild): notes say focus on control system, not SOC → rename "Periode lapisan optimasi (setpoint)"; keep loose
F16 S01 [gap]: 1 % J ≈ 182 USD/jam vs S02 20 USD/jam, relation unclear → state S01 = absolute cost offset, S02 = loss error, both on same disturbance set (10 points, S24 A) ⚠ CONFLICT: specs in USD/jam are plant cost, notes say cost only as discussion → express as model accuracy (% galat J relatif v10), move USD/jam to discussion. ? CHECK: 1 % of 18.219,95 = 182 USD/jam
F17 S02 [gap]: J* basis ambiguous → add "terhadap J* v10 pada gangguan yang sama" ⚠ CONFLICT: same as F16 (USD/jam) → e.g. "galat kerugian relatif ≤ x % J*"
F18 S04 [gap]: [ASUMSI] only → Alasan "θ terkecil 0,28 s; langkah ≤ θ/28" (alt. "≥ 10× lebih cepat dari θ terkecil / cukup untuk 10× waktu nyata") ? CHECK: θmin 0,28 s
F19 S10 [gap]: method only "log" → "langkah kode DAC 1 LSB terdeteksi di ADC, multimeter + log"
F20 S14 [gap]: [ASUMSI]; no frame count → "dihitung dari ≥ 36.000 bingkai (1 jam, 10 Hz)"; Alasan "≤ 1 bingkai hilang per 100 ms × 1.000"
F21 S42 [gap]: "lulus*" estimate; ID out of sequence → measured result by Jan 2027 (S29); renumber or note ⚠ CONFLICT: note "S42 ditambahkan di draf 8" is change framing → renumber instead
F22 S23 [gap]: 4 types unnamed; Ideal 6 unnamed → Besaran "putus, bias, derau, katup macet"; name Ideal's 2 extra
F23 S24 [gap]: [ASUMSI] → Alasan "sama dengan S09 agar bias terukur terhadap galat saluran" ("setara S09")
F24 S15 [gap]: step size / loops not given → "perubahan setpoint 5 % rentang, 5 loop, 3 ulangan"
F25 S16 [gap]: [ASUMSI]; reference sim unnamed → "acuan = model loop acuan (S22), langkah sama dengan S15"; Alasan "alat uji tidak boleh memperlambat loop > 20 %"
F26 S18 [gap]: scenarios/duration undefined → "selama 3 skenario F (S24), masing-masing ≥ 30 menit"
F27 S20 [gap]: per-hour rate needs window → "diamati ≥ 8 jam (uji ketahanan)"
F28 S27 [gap]: lacks 110 % overload for S29 → TA "100–103 % (operasi); 110 % pada uji beban lebih (S29)", Ideal keep "90–110 %" ⚠ CONFLICT: notes say one number per row and gas rate/seawater are disturbances not CVs → keep S27 as one range; put 110 % as the test condition of S29 only
F29 S29 [VIOLATION]: needs demand ≈ 107,8 % > S27 max 103 % → Besaran "Laju gas tercapai pada permintaan 110 %, per kapasitas (≈ 107,8 % pada 9 °C)" ⚠ CONFLICT: notes asked "sanggup apa? siapa minta 110 %?" → say "laju gas tertinggi yang memenuhi semua batas" and "110 % = kondisi uji beban lebih yang ditetapkan tim"; use range "air laut 8–10 °C" not "9 °C". ? CHECK: 107,8 % (borders.json)
F30 S31 [gap]: "siap uji" undefined; Jetson Linux boot ≤ 60 s unproven → "siap uji = kedua OLED menampilkan INIT selesai"; measure on Jetson before B400 or relax to ≤ 120 s (relaxing agrees with notes) ? CHECK: Jetson boot time
F31 S39 [VIOLATION]: not numeric, HOW, DC power meter doesn't test it → Besaran "Jumlah masukan catu luar", TA "≤ 2 (19 V DC dan 5 V DC)", Ideal "1", Instrumen "inspeksi + multimeter"; adaptor → S20
F32 S33 [gap]: "Kelengkapan" ambiguous → "100 % dari 5 medan wajib: hash konfigurasi, skenario, CV/MV 10 Hz, peristiwa, kerugian"
F33 S35 [gap]: [ASUMSI] → Alasan "≤ 1/5 dari S34 agar tidak mendominasi keterulangan" ⚠ CONFLICT: USD/jam spec (also S34) → keep as computation accuracy of the device ("galat hitung ≤ x % terhadap hitung ulang dari log"), cost in discussion
F34 S38 [gap]: [ASUMSI] → Alasan "dapat dibawa satu orang ke ruang sidang/lab"
F35 S40 [gap]: [ASUMSI] → Alasan "pemasangan di awal sidang/lab" + end event "uji berjalan = mode AUTO tampil"
F36 S41 [gap]: consistent with S23 (19 V) but contradicts S4 → fix S4 (F4)

## Already satisfied / no action
Rules: R8, R10, R11 (opt. sentence S8 "Dokumen B200 menetapkan…"), R12, R16, R17, R20, R22, R27, R29, R30; N/A: R31 (opt. cite Ford & Coulston ch.3), R32, R33.
Specs: S03 (opt. step size), S05 (opt. "100 ms (jitter S06)"), S06, S08, S09 (add cond. after S23 calib, room temp), S11, S12, S13, S17, S19, S21, S22, S25 (keep S13/S15 consistent), S26, S28, S30 (opt. "hash cocok di OLED"), S32, S34 (but see F33 USD/jam), S36 (cond. Jetson 25 W mode, 1 h; ? CHECK budget 26,2 W), S37.
