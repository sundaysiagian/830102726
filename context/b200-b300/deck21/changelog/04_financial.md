## Draft 13: audit 04_financial (18 findings)
| ID | Sev | Finding (short) | Disposition | Draft-21 evidence / reason |
|---|---|---|---|---|
| F1 | Gap | NRE vs per-unit cost not labelled; one-time items mixed into cash | implemented | S29: "NRE (sekali): 720 jam-orang"; "Biaya produk per unit (salinan)"; S27 Kategori "Alat uji", "Cadangan" separate one-time items |
| F2 | Gap | No direct/indirect labels, no indirect item | implemented | S29: "Tidak langsung: ruang lab, listrik, alat ukur"; S27 Kategori column |
| F3 | Gap | Lab measuring instruments not costed or declared | implemented | S29: "alat ukur ditanggung lab Prodi (Rp0 kas)"; S15 notes: "Instrumen ukur dipinjam dari lab; hanya penganalisis logika dibeli" (lab loan still [ASUMSI]) |
| F4 | Gap | BOM lacks Kategori and Waktu tunggu columns | implemented | S27 header "Butir \| Kategori \| Jml \| … \| Waktu tunggu \| Sumber"; PCB "2 minggu [ASUMSI]" |
| F5 | Gap | No subtotal row; flat Rp100.000 contingency = 8,1 % | different | S27: "subtotal Rp1.321.500 + dana tak terduga 10 % Rp132.000". 10 %, not 15 %: 15 % of Rp1.321.500 gives Rp1.519.725, above the Rp1,5 juta cap. Subtotal is stated in the footnote, not as a table row |
| F6 | Gap | No BOM spreadsheet referenced | GAP | S27 cites "BOM lengkap di hardware/bom.csv", but that file does not exist in the repo (hardware/ holds desain.md, spesifikasi.csv, traceability.md, build/data.py only) |
| F7 | Gap | No per-unit COGS; Rp0 team boards understate cost | implemented | S29: "komponen Rp1.150.000 + nilai ganti papan Rp4.000.000 [1] + rakit 4 jam × Rp50.000 = Rp5.350.000" (Rp1.150.000 checked against data.py "unit" lines). Board value cited to B100 [1], not a supplier listing; data.py notes Jetson US$249 [20] |
| F8 | Gap | Single NRE figure, no activities/drivers/rates | implemented | S52 Lampiran J: "Aktivitas (WBS) \| Pemicu biaya \| Jam \| Biaya", total "720 \| Rp36.000.000"; S29 keeps one NRE line (Rp37,41 juta replaced by test-bench figure) |
| F9 | Gap | No overhead line | implemented | S29: "Tidak langsung: … ditanggung lab Prodi (Rp0 kas) [ASUMSI]" |
| F10 | Gap | Only 2 of 13 priced lines sourced | GAP | S27: 11 priced lines still "[ASUMSI]"; ADC/DAC "estimasi toko daring [ASUMSI]" with no shop or access date. Only PCB [22], ESP32 [23] sourced; logic analyzer "[24], harga [ASUMSI]" |
| F11 | Gap | No what-if on price / lead time | implemented | S27: "Bila harga ADC + DAC naik 2×: total Rp1.673.500, melewati batas; mitigasi …"; "Bila PCB dikirim 4 minggu … float jalur kritis habis". PCB-price-2× case omitted |
| F12 | Gap | No cost comparison with alternative | implemented | S29: "Alternatif setara: rig HIL komersial atau PLC + simulator FAT, di luar batas kas"; S51: "harga tidak dipublikasikan" (no invented price) |
| F13 | Gap | S3 lacks payer, regulator, partners | implemented | S3: "Pendana: tim dan Prodi (kas ≤ Rp1,5 juta)"; "Regulator/acuan: Pedoman TA [4], IEC 61140 [27]. Mitra: pemasok modul dan PCB" |
| F14 | Gap | No CVCA value-flow map | implemented | S52: "Tim → pengguna peneliti: produk (alat uji) + informasi"; "Kotak = pelaku; isi panah = apa yang mengalir" (appendix, as resolved) |
| F15 | Gap | No business model | implemented | S29: "B2B bila dikembangkan: alat atau layanan uji struktur kendali" |
| F16 | N/A | Pricing/BEP/NPV not addressed | implemented | S29: "Harga jual, BEP, dan NPV tidak dihitung: satu unit instrumen riset"; S37: "tidak didiskonto dan bukan NPV" (BEP formula omitted) |
| F17 | N/A (opt.) | Installation cost note | GAP | No "instalasi" text anywhere in draft 21 (optional) |
| F18 | Compliant (opt.) | Name a second-source ADC/DAC in what-if | GAP | S27 mitigation is cash-side only ("penganalisis logika dipinjam … ESP32 cadangan ditunda"); S36 "DAC cadangan" is a spare, not a second source (optional) |

**Gaps:**
- F6: S27 cites a file that does not exist. Either create `hardware/bom.csv` from `BOM` in `hardware/build/data.py` (butir, kategori, jml, harga, sumber, waktu tunggu) before submission, or change the S27 source line to "BOM lengkap di hardware/build/data.py (BOM)".
- F10: on S27, replace "[ASUMSI]" on each priced line with a real listing reference `[n]` plus "diakses … Des. 2026" (look up actual shops; do not invent). If there is no time for that, write the Sumber cell as "estimasi toko daring, dicek 19 Des. 2026 [ASUMSI]" on every line, so the date of the estimate is visible.
- F17 (optional): add to S29 Biaya: "Tanpa biaya instalasi lapangan: alat dipasang di meja lab (S37)."
- F18 (optional): add to the S27 what-if line or the S36 risk "Harga modul naik": "Pemasok kedua: modul ADS1115/MCP4728 yang sama dari toko lain, dicatat saat memesan." ? CHECK before naming a pin-compatible alternative part.
