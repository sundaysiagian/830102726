## Draft 17: audit DesignForECE (33 findings)
| ID | Sev | Finding (short) | Disposition | Draft-21 evidence / reason |
|---|---|---|---|---|
| F1 | Gap | N1–N5 flat, no weighted objective tree | implemented | Sl.3 Bobot column "AHP kriteria B100 (CR ≈ 0,002)"; Sl.40 Lampiran B "Kebutuhan bertingkat dan asal bobot" (matrix + tree), kept out of the 4-slide recap |
| F2 | Gap | Spec rows prescribe parts/cabling ("kabel nyata", adaptor) | implemented | Sl.10 S12 "melewati konversi analog fisik" (no "kabel nyata"); Sl.14 S42 "Jumlah masukan catu DC dari luar kotak"; kas moved to Sl.4 "batasan proyek, bukan spesifikasi" |
| F3 | Gap | Bare [ASUMSI] Sumber cells, no reason | implemented | Sl.43–45 Lampiran E "Alasan dan sumber tiap spesifikasi"; e.g. S03 "≥ 10 langkah model per pindai"; no USD in register |
| F4 | Gap | No ambient operating spec | implemented | Sl.14 S44 "Rentang suhu ruang operasi … (tanpa embun) 20–30 °C / 15–35 °C" |
| F5 | Gap | 8 h endurance has no spec row | implemented | Sl.13 S38 "Operasi kontinu tanpa FAULT … ≥ 8 jam / ≥ 24 jam" |
| F6 | Gap | No measurable usability spec (set up new structure) | earlier | Draft 8 Sl.12 S30 "Waktu memuat konfigurasi baru ≤ 5 menit"; draft 21 Sl.13 S31 "konfigurasi struktur kendali baru" (control-system wording) + S37 setup "oleh orang di luar tim ≤ 15 menit" |
| F7 | Gap | No modifiability row (≤ 4 kB config) | earlier | Draft 8 Sl.7 "Berkas konfigurasi ≤ 4 kB"; draft 21 Sl.7 "berkas konfigurasi ≤ 4 kB", Sl.25 D3 "≤ 4 kB, sekali muat", S31 |
| F8 | Gap | No register version/baseline | GAP | No "baseline"/register version anywhere; Sl.54 only has a deck-draft table (draf 06–21), not a spec-register baseline |
| F9 | Gap | Validation only "menunggu/direncanakan" | implemented | Sl.31 "Validasi (pengguna)… Status: menunggu jawaban / setelah jawaban di atas"; Sl.38 "19 Des. Tinjauan pembimbing atas salindia ini" |
| F10 | Gap | No need-mapping / justification columns | implemented | Sl.9–14 column "N" (N1–N5, "bts"); justification in Sl.43–45 "Alasan" column |
| F11 | Gap | No requirement tradeoff matrix | implemented | Sl.42 Lampiran D "Matriks tradeoff spesifikasi": "S03 langkah ↓ ↔ S39 daya ↑", "S10 galat ↓ ↔ S08 latensi ↓" (uses power row S39, as the CHECK asked) |
| F12 | Gap | Precedents not benchmarked numerically | different | Sl.51 Lampiran I comparator table (rig HIL komersial / PLC + FAT / alat ini) is qualitative: "harga tidak dipublikasikan"; kept as context only per 17 Dec notes ("kolom TA tidak ditarik ke kelas industri"); no sample-rate/accuracy/cost numbers |
| F13 | Gap | No alternatives for link, conditioning, power | GAP | Link covered (Sl.41 "digital saja · analog + digital* · 4–20 mA"); conditioning covered (Sl.23 "DAC PWM + filter RC … perlu filter orde 2"); power-supply alternatives (one adapter + regulator vs two adapters) not compared anywhere |
| F14 | Gap | Board weights [ASUMSI], no sensitivity | implemented | Sl.23 board weights "0,24 … 1,00", "Bobot dari baris spesifikasi tiap kriteria", "B0 dipotong setengah: Jetson tetap teratas"; Sl.17 "tiap bobot ±20 % → A3 tetap teratas" |
| F15 | Gap | No FR tables for M2–M6 | implemented | Sl.19 "Kebutuhan fungsional tiap modul": Masukan / Keluaran / Fungsi / Target for M1–M6 |
| F16 | Gap | S09 error only per part, no chain budget | implemented | Sl.24 "Sumber galat (saluran ukur, rentang 3,0 V)… Jumlah terburuk 0,066 % / 0,12 % rentang" (worst-case sum, incl. DMM); TA now S10 ≤ 1 % |
| F17 | Gap | Step/latency/BACKUP time not split | implemented | Sl.24 "Latensi S08 … Jumlah (TA ≤ 100 ms) 11,1"; "S09: umur 200 ms diperiksa tiap 10 ms → BACKUP ≤ 220 ms" |
| F18 | Gap | No initial marker / state output table | implemented | Sl.22 table "Keadaan / Keluaran / Keluar bila" (INIT, MANUAL, AUTO/BACKUP, FAULT); notes "Titik awal adalah lingkaran penuh" |
| F19 | Gap | Unit tests lack stubs | implemented | Sl.31 "Uji unit dengan stub: M3 dengan generator bingkai D1 di PC" |
| F20 | Gap | No test-case format | implemented | Sl.31 "Format kasus uji: ID, tujuan, langkah, lulus/gagal, penguji, tanggal"; Sl.46–48 notes give the T-S10 example |
| F21 | Gap | No pass/fail per group, problem reporting | implemented | Sl.15 column "Lulus bila (TA)"; Sl.31 "dicatat di pelacak isu repo → analisis akar masalah (5 mengapa) → … regresi" |
| F22 | Gap | 26,2 W in closed box, no ΔT | implemented | Sl.14 S45 "Kenaikan suhu udara … ≤ 15 K / ≤ 10 K"; Sl.26 "Kotak tertutup … ≈ +29 K → gagal S45", ventilation; Sl.50 thermal steps |
| F23 | Gap | No task owner | implemented | Sl.33–34 WBS column "PJ" (B, Y, B+Y) |
| F24 | Gap | WBS only letters/durations | implemented | Sl.33–34 "ID / Kegiatan / PJ / Mg / Pendahulu / Mulai–selesai / Float / Keluaran" (no separate "Sumber daya" column; minor) |
| F25 | Gap | No float for non-critical tasks | implemented | Sl.33–34 "Float" column (e.g. 1.2 float 17); Sl.35 "Biru muda = float" |
| F26 | Gap | Labour cost only B100 | implemented | Sl.29 "NRE (sekali): 720 jam-orang × Rp50.000 … = Rp36.000.000"; Sl.52 per WBS activity |
| F27 | Gap | No patent/IP search | implemented | Sl.41 "Penelusuran paten (Google Patents, 18 Des. 2026 …) US 10.331.804 … isi belum terbaca"; DJKI not searched (minor) |
| F28 | Gap | Risks but no FMEA | implemented | Sl.49 Lampiran G "DFMEA ringkas", e.g. "AI putus tetapi terbaca di dalam rentang … 144" |
| F29 | Gap | No time plan for ~58 min deck | implemented | Sl.1 notes "Paparan 20 menit: salindia 2–8, 9–14 (sekilas) … sisanya cadangan dan lampiran" |
| F30 | Gap | No recap | implemented | Sl.38 "Kesimpulan: 1) … 45 spesifikasi terukur … 2) Arsitektur A3 dua papan (4,20) … 3) Kas Rp1.453.500" (numbers updated: 45 specs, 4,20) |
| F31 | Gap | No prototype/bench result | implemented | Sl.30 "Status 20 Des.: belum diukur"; "Hasil yang sudah ada adalah perhitungan desain … bukan hasil prototipe" |
| F32 | Viol | Acronyms undefined, "HIL" unused | implemented | Sl.1 "Hardware-in-the-loop (HIL)"; Sl.2 "MFC (mixed fluid cascade)", "sistem kendali terdistribusi (DCS)"; Sl.5 "RTO = real-time optimization"; Sl.55 Lampiran M "Daftar singkatan" (K3L only in Sl.28 notes, not listed; minor) |
| F33 | Viol | Body text 9–13 pt, full register on main slides | GAP | Register split over 6 slides (Sl.9–14, 7–9 rows each) and marked "sekilas" in Sl.1 notes, but the full S01–S45 register is still on main slides and Sl.27 BOM still has 16 rows; font size cannot be confirmed from the text dump |

**Gaps:**
- F8: add to Sl.9 notes (notes only, no revision framing on the slide): `Register S01–S45, baseline draf 21 (20 Des. 2026); perubahan sesudahnya dicatat di hardware/spesifikasi.md.`
- F13: add one row to Sl.41 Lampiran C morphological table: `Catu daya | satu adaptor 19 V + regulator 5 V · adaptor 19 V + adaptor 5 V* · baterai` and to the idea table: `Satu adaptor + regulator | satu masukan (Ideal S42), tetapi regulator dan panasnya di dalam kotak; disimpan sebagai pengembangan Ideal`.
- F33: check the rendered pptx: main-slide body ≥ 18 pt. If Sl.9–14 or Sl.27 fall below, keep 6–8 key rows (TA + Ideal both) on the main slide with `Register lengkap S01–S45: Lampiran E–F`, and reduce Sl.27 to subtotals per kategori (Elektronik, Mekanik, Daya, Alat uji, Cadangan, tak terduga) with `Total kas Rp1.453.500 ≤ Rp1,5 juta`; full BOM to an appendix slide.
