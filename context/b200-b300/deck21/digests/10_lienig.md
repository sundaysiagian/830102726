# 10_lienig: Lienig & Bruemmer, *Fundamentals of Electronic Systems Design* (Springer 2017), 61 req.: 25 Compliant, 31 Gap, 1 Violation, 4 N/A
Scope: physical bench S12–S15, S18–S26 only (SOC/model/timing out of book scope).

## Numeric checks (audit §3)
- Power (S20): typ 10.62 W, max 26.22 W (match S20); S36 TA ≤ 30 W met, margin 3.8 W (12.7 %). 5 V rail 1.22 W ≤ 1.3 W (only if all small peripherals on 5 V). Derating 19 V 25/45 W = 56 %, 5 V 1.22/10 W = 12 %. S36 Ideal 15 + 1.22 = 16.2 W, needs measurement point = sum of both DC inputs. S41: 19 V × 1.05 = 19.95 V vs ≤ 20 V (5 % margin).
- Thermal (250×190×80 mm): A 0.165 m², V 3.8 dm³; 6.9 W/dm³ max / 2.8 typ; 158 W/m² max / 64 typ. Sealed limits at ΔT 20 K: bare metal 100 W/m² (16.5 W), painted 200 (33 W), 3 mm plastic 180 (29.8 W). Sealed: surface +16 K, inner air +16 K → ≈ 32 K (≈ 62 °C at 30 °C room) → vented box needed. Vents (Eq. 5.31): w 4 % → 33 cm²/side (≈170 Ø5 holes), w 8 % → 66 cm² (≈340). Fan flow (Eq. 5.38a, ΔT 10 K): 2.2·10⁻³ m³/s ≈ 7.9 m³/h; Bandung ≈ 8.7 m³/h.
- Wiring/link: D1 2.60 ms, D2 1.48 ms, bus load ≈ 4.2 %; λ at 460.8 kHz ≈ 650 m (1 m short, no termination). ADC 125 µV/LSB, ≈ 24 000 codes on 3.0 V ≈ 14.6 bit ✓. Bias ±300 mV = ±10 % ✓. S09 budget 0.5 % × 3.0 V = 15 mV. Ground drop 24 AWG 84 mΩ/m, 1 m: 0.10 A → 8.4 mV (0.28 %); 0.26 A → 22 mV (0.73 % > 0.5 %). Height: 80 − 21 mm = 59 mm free.

## Findings (32 = 31 Gap + 1 Violation)
F1 [Gap] S12: no operating/storage temp, humidity (L05) → FIX: add S43 "Suhu ruang operasi 15–35 °C" (Ideal 10–40 °C), simpan-angkut −10–50 °C (Ideal −20–60 °C), RH ≤ 80 % tanpa embun; uji termometer + log suhu Jetson (F1; p. 14, 49, 57–58, 82). ⚠ CONFLICT: one row holds 3 numbers; meeting = one spec, one number per row → split into S43a suhu operasi, S43b suhu simpan, S43c RH. ? CHECK: ranges are [ASUMSI].
F2 [Gap] S12, S24: no service life, maintenance, transport (L06) → FIX: S44 "Keandalan dan perawatan: 0 kegagalan selama uji 8 jam pada S43 (Ideal 72 jam); kipas dan microSD diperiksa tiap 100 jam" (p. 13–14, 49, 71–73). ⚠ CONFLICT: merges reliability + maintenance → split S44a (0 kegagalan, 8 jam TA / 72 jam Ideal) and S44b (interval periksa 100 jam).
F3 [Gap] S26: no holidays/buffer (L12) → FIX: arsir minggu Natal–Tahun Baru dan Idulfitri 2027; bar cadangan ≥ 1–2 minggu sebelum B400 (W8) pada jalur kritis E→G→H; catatan "Waktu pesan PCB 2 minggu [ASUMSI] + cadangan 1 minggu" (F11; p. 15–17). ? CHECK: Idulfitri 2027 dates.
F4 [Gap] S15, S19: no schematic (L13) → FIX: "Lampiran E — Skema M4/M5": U1 MCP4728, U2 op-amp penyangga, R1 10 kΩ/C1 1 µF, U3 ADS1115, J1–J3 (F10; p. 22–24, 231–234).
F5 [Gap] S20, S23: no dimensioned internal layout (L15) → FIX: top-view layout with clearances (F6); full drawings B400 (p. 17–29, 219–227).
F6 [Gap] S13: disturbance layer missing (L16) → FIX: S13 panah masuk "Gangguan lingkungan: suhu ruang, EMI, ESD, catu"; keluar "Panas ≤ 26 W, emisi" (F7; p. 32–34). Note: these are environment disturbances, not CVs (consistent with meeting).
F7 [Gap] S23: protection checklist incomplete (fire, fan, temp, EMC) (L18) → FIX: checklist in S23 HSE (F5; p. 39–40).
F8 [Gap] S4, S15, S23, S41: internal-voltage inconsistency (L20) → FIX: S4 "Hanya tegangan ekstra-rendah (SELV): 19 V, 5 V, 3,3 V DC"; S41 "≤ 24 V DC (SELV, kelas proteksi III)" or keep ≤ 20 V + "nominal; terukur ≤ 20 V tanpa beban" (F5; p. 14, 41). ? CHECK: 5 % adaptor tolerance assumed.
F9 [Gap] S12, S20, S23: no IP code (L21) → FIX: "Kelas proteksi III (IEC 61140); kotak IP20 (IEC 60529), lubang Ø ≤ 5 mm"; add IEC 60529 to S32 refs (L07) (p. 42–43, Tab. 3.2–3.3). ? CHECK: IP2X probe 12.5 mm.
F10 [Gap] S12 S39, S20: 19 V/5 V inputs swappable (L22) → FIX: "Masukan 19 V dan 5 V memakai konektor berbeda jenis (mis. barrel 5,5/2,5 mm untuk 19 V, USB-C untuk 5 V) sehingga tidak dapat tertukar" (p. 40). ? CHECK: Jetson barrel size.
F11 [Gap] S24: no reliability target / failure definition (L24) → FIX: target in S44; notes: "kegagalan" = nilai S-spec di luar rentang, reset tak terencana, atau FAULT tak terencana (F1/F2; p. 45–49).
F12 [Gap] none: no reliability estimate (L25) → FIX: S28 "Titik lemah keandalan (model seri, satu sumber laju kegagalan): kipas Jetson, kartu microSD, konektor kabel analog, adaptor." (p. 62–67; SN 29500).
F13 [Gap] S20, S21: potentiometer bias (L28) → FIX: S20 "bias: sakelar putar 5 posisi dengan pembagi resistor tetap (tanpa potensiometer)" (F9; p. 59, 72).
F14 [Gap] S20: fan/SD wear (L31) → FIX: in S44b (F2; p. 71–73).
F15 [Gap] S24, S26: no early-failure screening (L32) → FIX: S24 "Uji ketahanan 8 jam pada S43 (target S44), didahului uji rendam (soak) 24 jam sebelum verifikasi" (p. 56, 72). Book industry burn-in 300–500 h not proposed (OK with meeting).
F16 [Gap] S20, S23: no approved temperatures (L33) → FIX: S43 + thermal criterion in S44 (F1, F3; p. 75, 82, 115).
F17 [Gap] none: no thermal estimate (L36) → FIX: S20 under power table "Beban panas = daya listrik: 10,6 W tipikal, 26,2 W maks. Luas kotak 0,165 m² → 158 W/m² maks.; kotak tertutup ΔT udara dalam ≈ 32 K → dipilih kotak berventilasi." + Lampiran D "Perhitungan termal" (§3.2 table) (p. 84–89, 117–134).
F18 [Gap] S20, S23: vents unjustified (L37) → FIX: show sealed insufficient (§3.2) (p. 119–120 Tab. 5.11, 145–146). ? CHECK: Tab. 5.11 limits.
F19 [VIOLATION] S20, S23: vents/fan holes on rear panel only, no through-flow (L38) → FIX (a) "Masuk udara: sisi bawah/samping-bawah, ≈ 35 cm² (lubang Ø 5 mm); keluar: sisi atas/samping-atas, luas sama; kaki ≥ 30 mm; lubang atas tidak dapat tertutup benda" or (b) "Kipas Jetson menghisap dari kisi samping-bawah dan membuang langsung ke kisi belakang-atas; aliran ≥ 9 m³/jam (PD/(1200·ΔT), ΔT 10 K, koreksi ketinggian Bandung)". S23: "ventilasi masuk bawah – keluar atas sesuai perhitungan termal (Lampiran D)" (F4; p. 121–122, 136, 146).
F20 [Gap] S20: placement/clearances (L39) → FIX: Jetson di sisi buang/atas aliran; PCB ADC/DAC di sisi masuk, rendah, ≥ 20 mm dari heatsink Jetson; ≥ 10–20 mm bebas di atas kipas; kabel di luar jalur udara (F6; p. 95–96, 135–136, 145).
F21 [Gap] S20, S23: no fan flow check (L40) → FIX: flow ≥ 7.9 m³/h (≈ 8.7 Bandung) (F4; p. 110–112, 140–146). ? CHECK: Bandung 0.7 km, −9 % density; Jetson fan rating.
F22 [Gap] S17: no over-temp FAULT (L41) → FIX: S17 "… watchdog berbunyi, atau suhu Jetson melewati batas / terjadi throttling (S42 tidak lagi terjamin)"; log suhu Jetson 1 Hz (D4/log kilang) (F3; p. 145).
F23 [Gap] S15, S19: no grounding concept (L43) → FIX: grounding diagram on S15 (F7; p. 157, 183).
F24 [Gap] S15: no star point; ground drop up to 0.73 % > 0.5 % (L44) → FIX: S15 "Satu titik referensi (star) di PCB rantai sinyal sisi pengendali; GND 19 V dan GND 5 V hanya bertemu di titik ini; tidak ada arus catu yang lewat kabel referensi analog" (F7; p. 150–152, 159, 163–164). ? CHECK: 84 mΩ/m 24 AWG.
F25 [Gap] S15, S20, S39: ground loop, adaptor earthing unstated (L45) → FIX: "kedua adaptor tidak dibumikan ganda (cek tipe colokan)" (F7; p. 162, 164–165).
F26 [Gap] S15, S19, S21: no twisted pairs/pin-out (L46) → FIX: S15 "→ panel → kabel pasangan terpilin 1 m (tiap AI/AO dengan kawat balik sendiri)"; S19 "Konektor analog: 6 sinyal + 6 kawat balik, masing-masing satu pin; RS-485: A, B, GND pada konektor terpisah dari analog." Optional: 3rd ADS1115 (≈ Rp35,000, within Rp158,500 left) for selectable differential AI1–AI4 (F8; p. 154–156, 184, 190). ? CHECK: price.
F27 [Gap] S21, S23: no PCB EMC rules (L50) → FIX: Lampiran E "PCB dua lapis, lapisan bawah bidang GND; analog dan digital dikelompokkan terpisah; kapasitor bypass 100 nF di tiap IC; filter catu di konektor masuk; jalur I²C/UART jauh dari masukan analog"; S23 Kemudahan produksi "aturan tata letak EMC (Lampiran E)" (F10; p. 184–188).
F28 [Gap] S15, S20, S21: box material, Wi-Fi (L51) → FIX: "Kotak plastik ABS 3 mm (atau logam dicat)"; if metal "antena Wi-Fi Jetson di luar/di jendela plastik" (F6; p. 176–181, 188).
F29 [Gap] S20, S23: no ESD measure (L52) → FIX: S23 "Perakitan di meja anti-statik dengan gelang ESD; titik uji TP1–TP4 tersembunyi (recessed)." (F5; p. 181–183).
F30 [Gap] S20, S21: no main switch/LED (L55) → FIX: S23 "Sakelar daya utama dan LED daya di sisi tegangan rendah; sekring/polyfuse pada rel 5 V PCB tim."; "Kipas di dalam kotak, tidak terjangkau jari."; add switch, polyfuse, 2nd connector type to S21 BOM, from contingency Rp100,000 (F5; p. 188, 198–199). Cost line is BOM, not a spec (no conflict).
F31 [Gap] S15: fc 16 Hz without R/C (L59) → FIX: "R = 10 kΩ, C = 1 µF → fc = 15,9 Hz (E12)" (F10; p. 228–230).
F32 [Gap] S20, S24: no temperature logging in 8 h run (L61) → FIX: log suhu selama uji 8 jam (F3; p. 60, 75).

Minor optional on compliant rows: L02 Kano column; L04 "perangkat meja (desktop)"; L19 write "kelas proteksi III (IEC 61140)" on S23; L26 state load ratio on S20; L34 label total "beban panas"; L35 measure at DC input; L48 give R, C; L54 note on S28 (no isolation, deliberate); L58 lead-free solder.

## Already satisfied / no action
Compliant: L01–L04, L07–L11, L14, L17, L19, L26, L27, L29, L30, L34, L35, L47–L49, L56–L58, L60. N/A: L23, L42, L53, L54.
