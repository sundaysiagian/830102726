## Draft 19: audit Lienig (32 findings + 9 optional)
| ID | Sev | Finding (short) | Disposition | Draft-21 evidence / reason |
|---|---|---|---|---|
| F1 | Gap | No operating/storage temperature, humidity | GAP | Operating part only: S44 (sl. 14) "Rentang suhu ruang operasi ... (tanpa embun) 20–30 °C" (TA looser than audit's 15–35 °C, per 17 Dec notes). No storage/transport temperature and no RH number anywhere. |
| F2 | Gap | No service life, maintenance, transport | GAP | Reliability part exists as S38 (sl. 13) "Operasi kontinu tanpa FAULT ... ≥ 8 jam / ≥ 24 jam". No maintenance/inspection interval ("perawatan", "100 jam" not found). |
| F3 | Gap | No holidays/buffer in schedule | implemented | Sl. 35 Gantt "Natal / Tahun Baru / Idulfitri ≈ 9 Mar. [34]"; float column sl. 33–34; sl. 27 "2 minggu [ASUMSI]" PCB lead time; sl. 35 "PCB terlambat > 1 minggu: ... papan lubang". |
| F4 | Gap | No schematic of M4/M5 | implemented | Sl. 50 Lampiran H "MCP4728 (0x60 ...) → op-amp rail-to-rail pengikut tegangan → ... R 1 kΩ / C 10 µF → ADS1115"; detailed schematic deferred to B400 (WBS 3.1). |
| F5 | Gap | No dimensioned internal layout | GAP | Only text rules on sl. 26 ("≥ 20 mm dari pendingin papan kilang; ≥ 15 mm bebas di atas kipas"); sl. 50 "gambar pelat berukuran dibuat di B400". No top-view layout sketch in the slide text. |
| F6 | Gap | Disturbance layer missing on level 0 | implemented | Sl. 16 "Gangguan lingkungan / suhu ruang 20–30 °C, EMI, ESD" and output "Panas / ≤ 30 W ke ruang". |
| F7 | Gap | Protection checklist incomplete | implemented | Sl. 28 Keselamatan: "polyfuse 5 V; sakelar dan LED daya", "Kipas di dalam kotak, tidak terjangkau jari"; over-temp FAULT sl. 22/26; EMC layout rules sl. 29/50. |
| F8 | Gap | Internal-voltage inconsistency | implemented | Sl. 4 "Di dalam kotak hanya 19 V, 5 V, 3,3 V DC (≤ 20 V, S43)"; S43 "≤ 20 V DC" with Lampiran E "adaptor 19 V ±5 % = 19,95 V" (sl. 45). |
| F9 | Gap | No IP code / protection class | implemented | Sl. 26 "Kotak ABS 3 mm ..., IP20 [33], kelas proteksi III [27]"; [33] IEC 60529 on sl. 57. |
| F10 | Gap | 19 V / 5 V inputs swappable | implemented | Sl. 25 "19 V ≤ 25 W (konektor barel); ... 5 V ≤ 1,3 W (USB); tidak dapat tertukar"; sl. 21 M6.1 "(konektor beda jenis)". |
| F11 | Gap | No reliability target / failure definition | implemented | Sl. 28 "Kegagalan = nilai di luar spesifikasi, reset atau FAULT tak terencana"; target = S38 ≥ 8 jam (sl. 13). |
| F12 | Gap | No reliability estimate / weak points | implemented | Sl. 28 "Titik lemah: kipas papan kilang, kartu memori, konektor analog, adaptor". |
| F13 | Gap | Potentiometer bias | implemented | Sl. 21 M5.2 "sakelar putar bias 5 posisi (pembagi resistor tetap)"; sl. 50 "(tanpa potensiometer)". |
| F14 | Gap | Fan/SD wear not addressed | GAP | Weak points named (sl. 28) and DFMEA "kartu memori penuh atau rusak" (sl. 49), but no inspection/replacement interval. |
| F15 | Gap | No early-failure screening | implemented | Sl. 28 "Uji rendam 24 jam sebelum verifikasi"; sl. 31 "rendam 24 jam, lalu S38 8 jam". |
| F16 | Gap | No approved temperatures | implemented | S44 "20–30 °C" and S45 "Kenaikan suhu udara di dalam kotak ... ≤ 15 K" (sl. 14). |
| F17 | Gap | No thermal estimate | implemented | Sl. 26 "Termal (beban panas = daya listrik)", "0,165 m²", "158 W/m²"; sl. 50 thermal steps (Lampiran H, not D). Sealed rise stated as ≈ +29 K (audit ≈ 32 K). |
| F18 | Gap | Vents unjustified | implemented | Sl. 26 "Kotak tertutup: kenaikan udara dalam ≈ +29 K → gagal S45". |
| F19 | Violation | Rear-only vents, no through-flow | implemented | Sl. 26 "Ventilasi masuk bawah, keluar atas, ≈ 35 cm² tiap sisi (lubang Ø 5 mm)". Note: feet "≥ 10 mm" vs audit "≥ 30 mm"; "top holes cannot be covered" not stated. |
| F20 | Gap | Placement/clearances | implemented | Sl. 26 "papan kilang di sisi keluar udara (atas); PCB ADC/DAC di sisi masuk, ≥ 20 mm ...; kabel di luar jalur udara". |
| F21 | Gap | No fan flow check | implemented | Sl. 26 "Aliran udara untuk ΔT 10 K, Bandung ≥ 8,6 m³/jam"; sl. 50 V = P/(ρcΔT). Jetson fan rating still not compared. |
| F22 | Gap | No over-temperature FAULT | implemented | Sl. 26 "Suhu papan kilang direkam 1 Hz; melewati batas atau penurunan frekuensi → FAULT"; sl. 22 "hash, watchdog, suhu". |
| F23 | Gap | No grounding concept | implemented | Sl. 18 "Satu titik tanah (bintang) di PCB sisi pengendali"; sl. 50 "Pentanahan: ...". Text, not a separate diagram. |
| F24 | Gap | No star point; ground drop 0.73 % | implemented | Sl. 50 "tanah 19 V dan 5 V hanya bertemu di titik itu"; sl. 18 notes "Arus catu tidak lewat kabel referensi analog"; sl. 24 ground drop "≤ 3 mA × 84 mΩ" = 0,25 mV. |
| F25 | Gap | Ground loop / adaptor earthing | implemented | Sl. 50 "kedua adaptor tidak dibumikan ganda". |
| F26 | Gap | No twisted pairs / pin-out | implemented | Sl. 25 "kabel 1 m pasangan terpilin"; "Analog: 6 sinyal + 6 kawat balik pada satu konektor; RS-485 pada konektor terpisah". Optional 3rd ADS1115 not adopted. |
| F27 | Gap | No PCB EMC rules | implemented | Sl. 50 "PCB dua lapis: lapisan bawah bidang tanah; analog dan digital dipisah; kapasitor 100 nF"; sl. 29 "aturan tata letak EMC". |
| F28 | Gap | Box material, Wi-Fi | implemented | Sl. 26 "Kotak ABS 3 mm (antena Wi-Fi tetap bekerja)". |
| F29 | Gap | No ESD measure | implemented | Sl. 28 "Perakitan di meja anti-statik; titik uji tersembunyi". |
| F30 | Gap | No main switch/LED/fuse | implemented | Sl. 21 M6.3 "sakelar utama, polyfuse 5 V, LED daya"; BOM sl. 27 "Sakelar daya, LED daya, polyfuse 5 V". |
| F31 | Gap | fc 16 Hz without R/C | implemented | Sl. 21 "R = 1 kΩ, C = 10 µF, fc = 15,9 Hz" (different values from audit, same fc). |
| F32 | Gap | No temperature log in 8 h run | implemented | Sl. 48 S38 "log suhu papan 1 Hz"; S45 "termokopel + log suhu papan". |
| L02 | opt | Kano column | implemented | Sl. 3 "Kebutuhan B100 \| Kano \| Bobot". |
| L04 | opt | State desktop device | implemented | Sl. 2 "alat uji dipakai di meja lab". |
| L19 | opt | "kelas proteksi III" on HSE slide | implemented | Sl. 28 "IEC 61140 (ELV, kelas III)". |
| L26 | opt | Load ratio of adaptors | implemented | Sl. 26 "adaptor 19 V 45 W ... (beban 56 %) + adaptor 5 V 2 A (beban 12 %)". |
| L34 | opt | Label total as heat load | implemented | Sl. 26 "beban panas = daya listrik". |
| L35 | opt | Measure at DC input | implemented | Sl. 26 "Daya diukur sebagai jumlah V × I di kedua masukan DC". |
| L48 | opt | Give R, C | implemented | Sl. 21, sl. 50 "R 1 kΩ / C 10 µF". |
| L54 | opt | Note that no isolation is deliberate | GAP | No isolation statement found ("isolasi" absent). |
| L58 | opt | Lead-free solder | GAP | Not mentioned. |

**Gaps:**
- F1: add to sl. 14 under the table (as a design condition, not a tested row, to keep the register at 45): "Simpan dan angkut: −10–50 °C, kelembapan ≤ 80 % tanpa embun [ASUMSI]; tidak diuji di B500." If the team wants it as specs, split into two rows (S46 suhu simpan, S47 RH), one number each, per the 17 Dec notes.
- F2 + F14: add to sl. 28 Keandalan: "Perawatan: kipas papan kilang dan kartu memori diperiksa tiap 100 jam operasi [ASUMSI]; kartu memori cadangan disimpan bersama alat." Not a spec row.
- F5: add a simple top-view layout sketch with the clearances already on sl. 26 (box 250 × 190 mm; papan kilang at the outlet side, PCB ADC/DAC at the inlet ≥ 20 mm away, vent positions) to sl. 50 Lampiran H; full dimensioned drawing stays B400.
- L54 (optional): sl. 28 "Tanpa isolasi galvanik antara kedua papan: disengaja, satu titik bintang (Lampiran H)."
- L58 (optional): sl. 29 "Solder bebas timbal (RoHS)."
