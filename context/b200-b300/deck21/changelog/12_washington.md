## Draft 21: audit Washington (12 findings + 4 optional)
| ID | Sev | Finding (short) | Disposition | Draft-21 evidence / reason |
|---|---|---|---|---|
| F1 | Violation | S4 says only 5 V and 3,3 V inside box | implemented | Sl. 4 "Di dalam kotak hanya 19 V, 5 V, 3,3 V DC (≤ 20 V, S43); adaptor bersertifikat di luar kotak"; same on sl. 28. |
| F2 | Gap | Core experiment has no DoE | implemented | Sl. 31 "Faktor: jenis gangguan (4, S25) × besar bias (0, ±2,5, ±5 % rentang) × skenario proses"; "Respons utama: galat tunak, lewatan, waktu tunak, pelanggaran batas"; "J − J* (untuk diskusi)"; "> 2× keterulangan (S35)"; "Ulangan 3 per sel". Total run count not stated. |
| F3 | Gap | Stakeholders share one need list | implemented | Sl. 3 table "Pemangku kepentingan \| Kebutuhan utama \| Konflik", e.g. "kesetiaan vs. biaya papan"; "pertanyaan validasi dikirim 18 Des. 2026, jawaban belum diterima". |
| F4 | Gap | Risks without trigger/mitigation/owner | implemented | Sl. 36 "Risiko \| P \| D \| P×D \| Pemicu \| Mitigasi \| PJ"; thresholds match register (S04 "> 10 % langkah", DAC "> 0,5 % setelah kalibrasi"). |
| F5 | Gap | Impact only in USD; no end-of-life | implemented | Sl. 37 "≈ 77.000 MMBtu gas bahan bakar dan ≈ 4.100 t CO₂ per tahun" (consistent with J* split on the same slide); sl. 29 "Akhir pakai: modul dilepas dan dipakai ulang; PCB ke limbah elektronik kampus". |
| F6 | Gap | Legal issues and responsibility missing | implemented | Sl. 28 "Data kilang dari pustaka publik dan model tim; nama Hammerfest hanya studi kasus"; "Hasil alat uji tidak bersertifikat dan bukan dasar keputusan operasi". CHECK: the site's P&ID is redrawn from a restricted Statoil drawing; if the bench model uses that topology, "pustaka publik dan model tim" is not strictly complete. |
| F7 | Gap | Literature claim cites only internal sources | implemented | Sl. 2 "Studi SOC kilang MFC menganggap komposisi refrigeran tetap [11]", "Sumber: [1], [9], [11]" (context/papers/jensen-skogestad-2006-mfc.md: "Compositions fixed in operation"); sl. 7 "SOC robust ... [28]". |
| F8 | Gap | 22 [ASUMSI] rows without basis | implemented | Sl. 9–14 "alasan dan sumber tiap baris di Lampiran E"; sl. 43–45 header "[ASUMSI] = ditetapkan tim, alasannya tertulis". |
| F9 | Gap | No owner per WBS task | implemented | Sl. 33–34 column "PJ" with "B = Bennaya, Y = Yoga"; sl. 3 "Pembuat: Bennaya (...); Yoga (...)". |
| F10 | Gap | Standards argument missing | implemented | Sl. 28 "Standar dan hukum": "IEC 61140 (ELV, kelas III) dan IEC 60529 (IP20): acuan, tidak disertifikasi", "RS-485 (TIA/EIA-485-A), I2C ..., IEEE 802.11"; notes "Standar dipakai sebagai acuan batas, bukan target sertifikasi". The "no standard covers this" line is not included (fits the 17 Dec notes). |
| F11 | Gap, low | No learning needs | implemented | Sl. 38 "Yang harus dipelajari tim: pinmux dan perilaku waktu nyata papan kilang, reduksi model ...". |
| F12 | Violation | Notes only on S1; S42 out of order | implemented | All 57 slides carry [NOTES] with a likely question on key slides (e.g. sl. 26 "Pertanyaan: 'Portabel?'"); register renumbered S01–S45 by group, model-speed row is now S04. |
| F13 | opt | Honest labels as deliberate ethics | GAP | Labels are used ("[ASUMSI]", "bukan hasil prototipe") but no line says this is a deliberate ethical choice. |
| F14 | opt | Why 0–3,0 V not 4–20 mA | implemented | Sl. 41 "Sinyal 4–20 mA \| penerima dan pemancar arus menambah biaya dan kalibrasi; disimpan sebagai pengembangan Ideal". |
| F15 | opt | Name conflicting requirements | implemented | Sl. 42 "Matriks tradeoff spesifikasi"; sl. 24 "Konflik spesifikasi: S04 butuh mode daya tinggi ... S39 Ideal ≤ 20 W". |
| F16 | opt | Strengthen novelty with literature | different | Draft makes no novelty claim: sl. 41 "Prinsip HIL sudah umum (FAT, OTS); alat ini tidak diklaim baru"; gap is stated with [11] on sl. 2. |

**Gaps:**
- F13 (optional): add to sl. 28 notes or the Standar dan hukum block: "Label [ASUMSI], 'belum diukur', dan 'bukan hasil prototipe' dipakai dengan sengaja sebagai pilihan etika pelaporan."
