## Draft 20: audit Pedoman (29 findings + 4 optional)
| ID | Sev | Finding (short) | Disposition | Draft-21 evidence / reason |
|---|---|---|---|---|
| F1 | Gap-critical | No early prototype / total simulation | GAP | Sl. 30 is a PoC plan only: every row "belum diukur"; "Hasil yang sudah ada adalah perhitungan desain ... bukan hasil prototipe". Honest, but no measured or simulated closed-loop result exists in the deck. |
| F2 | Violation | Specs name the implementation | implemented | S12 "Jumlah sinyal ukur yang melewati konversi analog fisik ≥ 4", S13 same for perintah, S15 "Data ukur atau perintah hilang atau rusak tanpa injeksi gangguan", S42 "Jumlah masukan catu DC dari luar kotak" (sl. 10, 14); adaptor 19 V moved to sl. 26. Residual: S14 still "(analog + digital)". |
| F3 | Violation | Wrong B400/B500 weeks | implemented | Sl. 33 notes "Monev B400 (W7), Monev B500 (W14), dan tanda tangan B-series (W16)"; "EL4091 W1 = 18 Jan. 2027 [ASUMSI]"; PoC starts L2 in the holiday (sl. 35). Cited as Pedoman 7.2, which matches course/notes/09 (digest said 7.3). |
| F4 | Violation | Problem drifts from B100 | implemented | Option (b) on sl. 5: "Rantai: masalah B100 (operasi menjauh dari optimum) → SOC sebagai jawabannya → belum terbukti di perangkat kendali nyata"; N1 on sl. 3 "kinerja kendali terukur tiap uji"; sl. 54 "B100 rev. 3 diperlukan". |
| F5 | Violation | Level-1 diagram names parts | GAP | Sl. 18 blocks now generic ("konversi D/A → penyangga ... → konversi A/D", "tautan digital"), no bit counts or baud. Still names "Ponsel (luar) / Wi-Fi, hanya baca". |
| F6 | Gap | Problem data only v10; jargon | implemented | Sl. 2 "(hasil model [9])", "MFC (mixed fluid cascade)", "sistem kendali terdistribusi (DCS)", "Sumber: [1], [9], [11]". |
| F7 | Gap | No exact date, revision, signature | implemented | Sl. 1 "20 Desember 2026 ... Draf 21"; sl. 38 "20 Des. (EL4090) \| Pengumpulan B200–B300, tanda tangan pembimbing"; sl. 54 draft history + "Disetujui: ____". B200/B300 rev numbers not on sl. 1 (CHECK). |
| F8 | Gap | No usage scenario | implemented | Sl. 7 "Skenario penggunaan (normal): 1) pasang ≤ 15 menit (S37) ..."; 110 % justified on sl. 11 "kondisi uji beban lebih yang ditetapkan tim di B100 [1]". |
| F9 | Gap | Specs cite only team decisions | implemented | Lampiran E sl. 43–45 "Alasan dan sumber tiap spesifikasi", e.g. S10 "kelas pemancar industri 0,04 % [25]". |
| F10 | Gap | No B400 column; S01/S03 under N5 | implemented | Sl. 32 column "Implementasi (B400)"; S01 under P1, S03 under P3. |
| F11 | Gap | Workload not in hours | implemented | Sl. 4 "2 orang × ≥ 15 jam/minggu × 32 minggu ≈ 960 jam [4]"; sl. 33 "Beban terencana 720 jam-orang"; hours per package sl. 52; PJ column. |
| F12 | Gap | Bare [ASUMSI] values | implemented | Sl. 43–45 each row has Alasan, e.g. S06 "10 % periode: tunda tambahan ≤ 10 ms", S15 "≤ 1 bingkai per 100 s". |
| F13 | Gap | Types, record, supply rows undefined | implemented | S25 "(bias, derau, putus, katup macet) ≥ 4"; S34 "(hash konfigurasi, skenario, CV/MV 10 Hz, peristiwa, indeks kinerja) 5 dari 5"; S42 catu rows (sl. 12–14). |
| F14 | Gap | Plant board passes on unmeasured speed spec | different | Not measured or estimated; the board choice is made conditional instead: sl. 23 "bersyarat: diukur di PoC", sl. 30 fallback "Pi 3B dipakai hanya bila lulus", risk row sl. 36. Depends on F1. |
| F15 | Gap | Only M3 decomposed | implemented | Sl. 21 "M2.1 ... M2.6", "M4.1 ... M4.5", "M5.1 ... M5.4", "M6.1 ... M6.3". |
| F16 | Gap | Behaviour models only M3.5 | implemented | Sl. 21 M2 flowchart and "H(s) = 1/(1 + sRC)"; sl. 20 "anti-windup"; "M4 dan M6 statis". No M5 switch truth table. |
| F17 | Gap | Board chosen with "lulus*"; subbab order | implemented | Sl. 23 "B300, Subbab 3.4", Jetson "bersyarat: diukur di PoC". Residual: sl. 30 is "Subbab 3.9" but sits after sl. 28–29 "Subbab 4.1/4.2". |
| F18 | Gap | Board weights [ASUMSI] | implemented | Sl. 23 "Bobot dari baris spesifikasi tiap kriteria (Lampiran B). B0 dipotong setengah: Jetson tetap teratas"; sl. 40. |
| F19 | Gap | No error/latency budget | implemented | Sl. 24 "Verifikasi desain: anggaran galat dan waktu"; "Jumlah (TA ≤ 100 ms) 11,1"; "S09: ... BACKUP ≤ 220 ms". |
| F20 | Gap | No schematic, enclosure drawing, SW flow | implemented | Sl. 50 block schematic M4/M5; sl. 21 M2 flowchart; source "hardware/desain.md"; enclosure drawing deferred "di B400 (WBS 3.1)". |
| F21 | Gap | BOM types, shops, prices | GAP | Types added (ADS1115, MCP4728, MAX3485, SSD1306) on sl. 27, but op-amp has no part number and 11 rows still "[ASUMSI]" without shop or access date (e.g. "Kotak ABS ... Rp250.000 ... [ASUMSI]"). |
| F22 | Gap | Flat A–L list, no WBS levels | implemented | Sl. 33–34 "1 Dokumen dan validasi ... 5 Penutup" with 1.1–5.2 and Keluaran column. |
| F23 | Gap | No S-curve | GAP | No "Kurva-S" or cumulative weight anywhere. |
| F24 | Gap | Monthly grid, long items, no weights | GAP | Weekly axis L1–W16 on sl. 35 (done), but no weight % per item and items up to 5 weeks (3.4) / 4 weeks (4.1). |
| F25 | Gap | EL4091 deliverables missing | implemented | Sl. 34 "5.1 Makalah, poster, video, salindia EE Days"; "5.2 Revisi dan tanda tangan B-series (W16)". EE Days demo not a separate row. |
| F26 | Gap | Dates without course week; joint submission unsourced | GAP | Sl. 38 "20 Des. (EL4090) \| Pengumpulan B200–B300" has no week number and no announcement source. |
| F27 | Gap | No confidence level for counts | GAP | Sl. 31 "dilaporkan rerata, simpangan baku, min–maks, n" and "> 2× keterulangan"; no confidence level, S35 n = 3 unchanged and unjustified. |
| F28 | Gap | No per-member work split | implemented | Sl. 3 "Pembuat: Bennaya (sistem kendali, perangkat keras, perangkat lunak pengendali); Yoga (model proses ...)"; PJ column sl. 33–34. |
| F29 | Gap | Pedoman misquote and wrong author | implemented | Sl. 6 "Pedoman 3.3.1: setidaknya bukan software murni di PC, terlebih simulasi ..."; [4] "Tim Tugas Akhir STEI ITB, Pedoman Pelaksanaan Tugas Akhir Capstone Design ...". |
| R07 | opt | Name organisation for indirect users | GAP | Sl. 3 "Pengguna lain: pengajar, peneliti lab" names no organisation. |
| R47 | opt | Cite 4–20 mA standard | GAP | 4–20 mA appears on sl. 41, 51 without a standard. |
| R57 | opt | Rehearse 20–25 min | implemented | Sl. 1 notes "Paparan 20 menit: salindia 2–8, 9–14 (sekilas), ...". |
| R67 | opt | Footnote counting bimbingan | GAP | Sl. 54 lists 4 sessions; no count against the Pedoman minimum. |

**Gaps:**
- F1 (critical): before 20 Dec, run M2 + M3 software closed loop on a PC (or measure S04 on the Jetson) and put one result line on sl. 30: "Hasil awal (simulasi perangkat lunak, 19 Des.): galat tunak … % rentang, lewatan … %, waktu tunak … s pada skenario air laut 8–9 °C; bukan hasil perangkat keras." Use only real numbers; if nothing can be run, keep sl. 30 as is and expect this point at Monev.
- F5: sl. 18 replace "Ponsel (luar) / Wi-Fi, hanya baca" with "Antarmuka pengguna jarak jauh (luar), hanya baca"; name the phone on sl. 23.
- F21: sl. 27 add the op-amp part number (e.g. "MCP6002" if that is the choice) and, for each [ASUMSI] price ≥ Rp50.000, "toko, diakses … Des. 2026"; or one footnote "Harga [ASUMSI] diperiksa di toko daring … pada …".
- F23: add to sl. 35 (or a Lampiran J line chart) "Kurva-S: bobot kumulatif rencana (%) per minggu L1–W16, bobot = jam WBS / 720 jam (Lampiran J)".
- F24: add column "Bobot %" to sl. 33–34 (jam/720) and split 3.4 and 4.1 into ≤ 1–2-week items (e.g. 4.1 per kelompok A–H).
- F26: sl. 38 "20 Des. (EL4090 W…) \| Pengumpulan B200–B300 sesuai pengumuman Tim TA [sumber]"; fill the week and cite the Teams/class announcement (CHECK it exists).
- F27: sl. 31 add "Dasar statistik: n = 3 per sel → rerata ± simpangan baku, selang kepercayaan 95 % (t, n − 1 = 2); n dinaikkan ke 5 bila waktu cukup."
- R07 (optional): sl. 3 "Pengguna lain: pengajar dan peneliti lab kendali, mis. Lab … Prodi Teknik Elektro ITB".
- R47 (optional): sl. 41 cite "IEC 60381-1 (4–20 mA)" (CHECK).
- R67 (optional): sl. 54 footnote "Bimbingan tercatat: … kali (Pedoman 6.1)".
