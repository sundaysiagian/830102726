## Draft 9: audit 01_introduction (19 findings)
| ID | Sev | Finding (short) | Disposition | Draft-21 evidence / reason |
|---|---|---|---|---|
| F1 | Gap | No effort estimate (people × hours × weeks) | implemented | S4 "2 orang × ≥ 15 jam/minggu × 32 minggu ≈ 960 jam"; S33–34 "Beban terencana 720 jam-orang". Note: 960 (S4, Pedoman minimum over 32 wk) and 720 (S33, 20 wk plan) are two different numbers with no sentence linking them |
| F2 | Gap | Problem phrased as a need; consequence hidden in 5W1H | implemented | S2 box "Masalah yang dijawab produk TA": "dinilai hanya di simulasi ideal"; control system first, 281,4 USD/jam only in the 5W1H "Mengapa (akar)" row |
| F3 | Gap | HIL in title looks pre-decided | implemented | S6 "Masukan pembimbing 17 Des. (diuji di salindia 17)" and "Bentuk HIL adalah hasil pemilihan arsitektur (G1 dari Pedoman 3.3.1)"; S17 G1 row |
| F4 | Gap | No record of ≥ 3 supervisor meetings per document | GAP | S54 has one table "Tanggal \| Dengan \| Hasil" with 4 rows (27 Nov., 28 Nov., 4 Des., 17 Des.); rows are not tied to B200 vs B300, and only one is with the academic supervisor |
| F5 | Gap | No revision history, approval block, exact date | implemented | S54 "Draf \| Tanggal \| Isi" table, "Disetujui: __________ (pembimbing), tanggal"; S1 "20 Desember 2026" |
| F6 | Gap | Gantt monthly, no owners/milestones/slack | implemented | S33–35 weekly L1–L4, W1–W16; PJ column "B = Bennaya, Y = Yoga"; milestones "Monev B400 W7 / Monev B500 W14 / B-series W16" (Pedoman 7.2 weeks, not the audit's W8/W16) |
| F7 | Gap | No individual contributions | implemented | S3 "Pembuat: Bennaya (sistem kendali, perangkat keras, …); Yoga (model proses, …)" |
| F8 | Gap | Spec conflict Jetson 25 W vs power budget not stated | implemented | S24 "Konflik spesifikasi: S04 butuh mode daya tinggi … S39 Ideal ≤ 20 W" (IDs renumbered: S42→S04, S36→S39) |
| F9 | Gap, minor | V-model not named, V&V pairing not shown | implemented | S15 "Model V: tiap tingkat desain punya uji" with N1–N5 ↔ validasi, S01–S45 ↔ uji sistem, M1–M6 ↔ integrasi, M2.x–M6.x ↔ unit |
| F10 | Violation | Specs name implementation ("papan kilang", adaptor) | implemented | S9 S01 "Galat nilai tunak CV dan MV model kilang terhadap v10"; S03/S04 "Langkah waktu model kilang"; S14 S42 "Jumlah masukan catu DC dari luar kotak"; no "papan" in register S9–S14 except S45 instrument "log suhu papan" |
| F11 | Violation | Old S39 has no quantity/unit | implemented | S14 S42 "≤ 2 \| 1 \| bts \| inspeksi"; Lampiran F S48 "inspeksi + multimeter" |
| F12 | Gap | M1 undefined; M2, M4–M6 not decomposed | implemented | S18/S19 "M1 Kotak dan pelat depan" (defined as enclosure/system boundary, not the audit's offline software); S21 M2.1–M2.6, M4.1–M4.5, M5.1–M5.4, M6.1–M6.3. I/O per sub-block (M2.x) still not drawn; I/O is per module on S19 |
| F13 | Gap | Board scores not reproducible; one ADC/DAC candidate | implemented | S23 "Bobot \| 0,24 \| 0,29 …" and "Bobot \| 0,38 \| 0,08 …" (recomputed from data.py PW/BW: 4,38/3,24 and 4,49/3,26/3,05 match); converter table adds ADS1015, ESP32 ADC/DAC, PWM DAC; "bersyarat: diukur di PoC". Prices of alternative converters not given |
| F14 | Gap | Critical path 17 wk with no slack; PCB lead time assumed | implemented | S33–34 Float column; S35 "Merah = jalur kritis (float ≤ 1 minggu)", "PCB terlambat > 1 minggu: rantai sinyal sementara di papan lubang"; S36 PCB risk |
| F15 | Gap | No PoC plan; "lulus*" unsupported | implemented | S30 "Bukti konsep (PoC): rencana dan status", 4 rows (S04, S10/S11, S15/S08, S32), all "belum diukur"; "Hasil yang sudah ada adalah perhitungan desain"; S35 tasks 2.1–2.3 |
| F16 | Violation | S4 says only 5 V/3,3 V in box, but 19 V inside | implemented | S4 "Di dalam kotak hanya 19 V, 5 V, 3,3 V DC (≤ 20 V, S43)"; S54 "B100 rev. 3 diperlukan" |
| F17 | Compliant, minor | S14 weights sum 0,99 | implemented | S17 weight row "0,198 \| 0,158 \| 0,276 \| 0,094 \| 0,135 \| 0,139 \| 1,000"; scores 3,24/4,20/3,60 recompute exactly from data.py |
| F18a | Optional | Move S01 to N1 row, S16 to N2/N3 (R26) | implemented | S32 "P1 → O1 → N1 … S01"; S16 in "P3 → O3 → N3" row |
| F18b | Optional | Name disciplines "proses kimia + kendali + elektronika" on S7 (R03) | GAP | No such line on S7 or elsewhere (grep "proses kimia": none) |
| F18c | Optional | Electrical level of binary panel lines (R32) | implemented | S25 F1 "biner 3,3 V" |
| F18d | Optional | Timing diagram for one 100 ms cycle (R33) | GAP | No timing diagram; S24 has a latency table (11,1 ms) only |
| F19 | Optional | Sustainability (CO₂) line in Dampak only; S30–31 to backup | implemented | S37 "≈ 4.100 t CO₂ per tahun", "Pembahasan (bukan spesifikasi)"; S1 notes "Paparan 20 menit: … sisanya cadangan dan lampiran" |

**Gaps:**
- F4: S54, add a column "Dokumen" to the meeting table and tag each row B200 or B300, with ≥ 3 rows each, and list the real academic-supervisor sessions (only 17 Des. is listed now). Header: "Tanggal \| Dengan \| Dokumen \| Hasil". If fewer than 3 per document exist, say so: "Bimbingan B300 dengan pembimbing akademik: 1 kali (17 Des.); dua sesi berikutnya dijadwalkan L1–L2." Use only real meetings.
- F18b (optional): S7, add under the title "Disiplin: proses kimia (Yoga), kendali dan elektronika (Bennaya)".
- F18d (optional): Lampiran H or S24, add a timing diagram for one 100 ms cycle: "t = 0 bingkai D1 tiba → 2,6 ms terima → 3,1 ms CRC → 8,1 ms c = Hy, PI → 9,6 ms D2 → 10,1 ms DAC; sisa ≈ 90 ms menganggur", with a 1 s tick for the setpoint layer every tenth cycle.
- Consistency note on F1 (not a GAP): S4 "≈ 960 jam" and S33 "720 jam-orang" both appear. Suggest S4 "… ≈ 960 jam (minimum Pedoman); rencana WBS 720 jam-orang dalam 20 minggu (salindia 33)", or align them.
