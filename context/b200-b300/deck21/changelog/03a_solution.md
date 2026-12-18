## Draft 11: audit 03a_solution (25 findings + 3 optional)
| ID | Sev | Finding (short) | Disposition | Draft-21 evidence / reason |
|---|---|---|---|---|
| F1 | Violation | Specs name chosen design before selection | implemented | S9 S01 "Galat nilai tunak CV dan MV model kilang terhadap v10" (fidelity quantity, % rentang, not J); S03 "Langkah waktu model kilang"; S11 S19 "Galat tunak CV (nilai sebenarnya di model)"; S14 S42 "Jumlah masukan catu DC dari luar kotak" |
| F2 | Violation | S4 "only 5 V and 3,3 V" vs 19 V inside | implemented | S4 "Di dalam kotak hanya 19 V, 5 V, 3,3 V DC"; S28 same line; S43 "≤ 20 V DC" |
| F3 | Gap | Constraint rows unlabelled | implemented | S14 N column "bts" for S39–S43; S32 row "Batasan B100 (kas, tegangan, ukuran) \| S39–S43". "bts" is not defined on S14 or in the abbreviation list S55 |
| F4 | Gap | No business/usage model | implemented | S29 "Model pemakaian: Satu unit per laboratorium riset kendali; rancangan terbuka (BOM + berkas)"; "B2B bila dikembangkan". Placed in B300 4.2 economics, not in the spec block |
| F5 | Gap | Ambiguous spec wording | implemented | S12 S25 "≥ 4 \| ≥ 6", "(bias, derau, putus, katup macet)"; S28 "Rentang suhu air laut yang dapat dijalankan"; S9 S05 "Periode pindai nominal"; S13 S34 "5 dari 5"; S35 "Keterulangan CV tunak … ≤ 1 % rentang" (device quantity, not USD/jam) |
| F6 | Gap | [ASUMSI] rows without replacement basis/date; Jetson "diperkirakan lulus" | different | Lampiran E (S43–45) gives a written reason for each [ASUMSI] row ("[ASUMSI] = ditetapkan tim, alasannya tertulis"). Per the 17 Dec notes the TA values are deliberately loose team-set targets to be verified in B500, not placeholders to be replaced. Only the board-dependent values are measured early: S30 PoC (S04, S10, S15, S32, dated L2–L4); S23 "bersyarat: diukur di PoC" |
| F7 | Gap | No N column / justification column | implemented | S9–S14 header "ID \| Besaran \| TA \| Ideal \| N \| Instrumen uji"; "alasan dan sumber tiap baris di Lampiran E" |
| F8 | Gap | Only IEC 61140 cited | implemented | S28 "Standar dan hukum": "IEC 61140 (ELV, kelas III) dan IEC 60529 (IP20)", "RS-485 (TIA/EIA-485-A), I2C (NXP UM10204), IEEE 802.11". TIA-485-A, UM10204 and 802.11 are not in the reference list S56–57 |
| F9 | Gap | No economic spec (kas) | different | 17 Dec notes: "spesifikasi harga itu udah salah". Kas is a project constraint, not a register row: S4 "≤ Rp1,5 juta (batasan proyek, bukan spesifikasi)", S8 sasaran awal, S27 BOM total Rp1.453.500. S32 row label "Batasan B100 (kas, …)" lists S39–S43, none of which is kas (minor mismatch) |
| F10 | Gap | Environmental reuse not measurable | GAP | Only qualitative: S29 "Akhir pakai: modul dilepas dan dipakai ulang"; S4 "papan dipakai ulang; tanpa baterai". No number |
| F11 | Gap | Manufacturability has no spec | different | Kept as a design constraint with numbers instead of a register row, so the register stays on device properties (17 Dec notes): S4 "hanya 2 PCB dirancang tim"; S27 "PCB … 2 × 100 cm²"; S29 "2 PCB dua lapis" |
| F12 | Gap | Operating environment missing | implemented | S14 S44 "Rentang suhu ruang operasi … 20–30 °C \| 15–35 °C"; S45 "Kenaikan suhu udara di dalam kotak … ≤ 15 K" |
| F13 | Gap | 8 h endurance test without spec | implemented | S13 S38 "Operasi kontinu tanpa FAULT, reset, atau kehilangan log \| ≥ 8 jam \| ≥ 24 jam"; S31 "rendam 24 jam, lalu S38 8 jam" |
| F14 | Gap | UI language unspecified | GAP | No mention of display or instruction-card language (grep "bahasa": none) |
| F15 | Gap | No tradeoff matrix | implemented | S42 Lampiran D "Matriks tradeoff spesifikasi", e.g. "S03 langkah ↓ ↔ S39 daya ↑ \| −" |
| F16 | Gap | No HoQ strengths/roof/priorities | implemented | S40 "House of Quality ringkas, hubungan 1/0" with Σ bobot N per K; S42 notes "ini juga atap House of Quality ringkas". Strengths are 1/0, not 9/3/1 |
| F17 | Gap | Origin of 5 architectures not shown | implemented | S41 "Alt. \| Asal (SCAMPER)": "A1 \| Eliminate perangkat keras", "A2 \| Combine …"; morphology table |
| F18 | Gap | Discarded ideas not recorded | implemented | S41 "Ide yang dicatat \| Alasan gugur": FPGA, PC + kartu DAQ, MATLAB/Simulink Real-Time, server awan, 4–20 mA |
| F19 | Gap | No patent review | implemented | S41 "Penelusuran paten (Google Patents, 18 Des. 2026 …)": one hit, "isi belum terbaca", "alat ini tidak diklaim baru" |
| F20 | Gap | No product benchmarking | implemented | S51 "Rig HIL komersial (mis. dSPACE, Speedgoat, OPAL-RT) \| … \| harga tidak dipublikasikan"; "PLC + simulator FAT"; notes "kolom TA tidak ditarik ke kelas industri". Typhoon HIL and named OTS products absent; no price orders (avoids price comparison) |
| F21 | Gap | No strengths/weaknesses table | implemented | S41 "Alt. \| … \| Kekuatan \| Kelemahan", e.g. A5 "tanpa galat konversi analog" |
| F22 | Gap | Controller-board weights missing | implemented | S23 "Bobot \| 0,38 \| 0,08 \| 0,05 \| 0,10 \| 0,31 \| 0,08 \| 1,00"; 4,49/3,26/3,05 recompute from data.py BW |
| F23 | Gap | S14 weights sum 0,99; scores, speaker text | implemented | S17 weights sum "1,000"; "Terpilih A3 (4,20)"; sensitivity "A3 4,11, A5 3,78"; A1/A4 "gugur", no score. (03b digest showed the audit's own recomputation was wrong; moot now that weights are re-derived) |
| F24 | Gap | Weights = row share, mapping not shown | implemented | S40 "K1 Efek sinyal nyata … \| 10 baris \| 1,840 \| 0,198" etc.; "Bobot kriteria = jumlah bobot kebutuhan (AHP B100)". Board criteria (B0–B6) → S rows are in data.py BCRIT but not printed on a slide |
| F25 | Gap | 1–5 ratings without rubric | implemented | S17 "Skala: 5 = memenuhi kolom Ideal; 4 = memenuhi TA dengan cadangan; …"; S23 numeric rubric for B2, B3, B6 only |
| O24 | Optional | State "tanpa sertifikasi, prototipe luring" in limits | implemented | S36 "Batas produk: … luring, tanpa sambungan dan data kilang; … tanpa sertifikasi" |
| O28 | Optional | Learning-time row | GAP | S38 lists "Yang harus dipelajari tim: pinmux …, reduksi model …, kalibrasi …" without time |
| O37 | Optional | Report industry advisor answer | GAP | S31/S38 "menunggu jawaban" (external dependency; see 02 F1/F16) |

**Gaps:**
- F10: no new register row (keeps S01–S45 intact). Add on S29 under "Kemudahan produksi": "Dapat dipakai ulang: ≥ 80 % butir BOM (semua modul di soket header), diperiksa dari daftar BOM saat B500."
- F14: add to S13 under the table, or to the S37 row in Lampiran F (S48): "Bahasa tampilan status dan kartu petunjuk: Indonesia (diperiksa dengan inspeksi saat T-S37)." This avoids a new S46 that would change "S01–S45" across about ten slides.
- O28 (optional): S38, append "(perkiraan 2 minggu, dijalankan bersamaan dengan PoC L2–L4)" to the learning line, or drop the item. Use only the team's real estimate.
- O37: same as 02 F1/F16. Write in the reply when it arrives.
- Small consistency items (not separate findings): define "bts = batasan B100" in the S14 footer and S55; add TIA/EIA-485-A, NXP UM10204 and IEEE 802.11 to S56–57 or drop them from S28; on S32 change "Batasan B100 (kas, tegangan, ukuran)" to "(tegangan, ukuran, daya; kas di salindia 4)".
