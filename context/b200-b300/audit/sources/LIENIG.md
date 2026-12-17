# Audit LIENIG: Lienig & Bruemmer, *Fundamentals of Electronic Systems Design* (Springer, 2017)

Audited: B200-002 (14 p.), B300-001 (17 p.), slides.md (37 slides). Focus: hardware of M3, M4, M5 and interfaces I1-I6, plus the project schedule that B300 itself ties to this book ([21], §2.3.5-2.3.6).

## 1. Header

**Read in the source** (page numbers below are the book's printed page numbers, not PDF page numbers):
- Ch. 2 in full (§2.1-2.6, pp. 5-30): life cycle, design stages, functional specification (§2.3.5), scheduling (§2.3.6), technical drawings (§2.4), circuit diagrams (§2.5).
- Ch. 3 in full (§3.1-3.4, pp. 31-43): system characteristics E/F/S, interface layers, structure levels, design architecture, system levels, protection classes, IP codes.
- Ch. 4 in full (pp. 45-73): reliability terminology, exponential distribution, failure of components (FIT, derating), serial/parallel systems, §4.7 recommendations. Skimmed rather than read line by line: §4.2.1-4.3 (probability and distribution mathematics) and §4.6.4-4.6.5 (redundancy, maintenance).
- Ch. 5: introduction, §5.1.1-5.1.4 and §5.6 recommendations (pp. 75-83 and 145-146). Not read: §5.2-5.5.
- Ch. 6: introduction and §6.1-6.2 (pp. 147-157, coupling), §6.3.1 only of the grounding section, §6.5 ESD and §6.6 recommendations (pp. 181-189). Not read: §6.3.2 onward (the rest of grounding) and §6.4 (shielding), except the §6.6 rules that restate them.
- Ch. 7: introduction and §7.1-7.2 (pp. 193-198), §7.6.6 and §7.7 (pp. 215-217). Not read: §7.3-7.6.5.

**Read in the deliverables:** B200 and B300 text in full, the PNG figures l0, l1, gantt, scurve, and slides.md in full. I did not open state.png, flow.png or dfd.png.

**Caveat:** this book is a textbook, not a rulebook. It says "mandatory/must" in only a few places (marked REQUIRED below). The Pedoman TA and the EL4090 lecture slides decide what B200/B300 formally need; another audit covers them. I did not verify the datasheet values mentioned below (ESP32, Jetson, SSD1306); they are flagged as "check".

## 2. Requirements from the source

| R# | Requirement (section, book page) | Level |
|---|---|---|
| R1 | Functional specification is a prioritised list of requirements: must-have, attractive extras, nice-to-have (§2.3.5, p. 14) | RECOMMENDED |
| R2 | It contains a precise system definition (§2.3.5, p. 14) | RECOMMENDED |
| R3 | It describes the interfaces to the environment: other systems and humans (§2.3.5; §3.1.2 three interface layers: processing, communication, disturbance, p. 32-33) | RECOMMENDED |
| R4 | It gives size, weight and installation conditions (§2.3.5) | RECOMMENDED |
| R5 | It defines operational and environmental conditions (§2.3.5) | RECOMMENDED |
| R6 | It gives standards of precision (§2.3.5) | RECOMMENDED |
| R7 | It addresses functional safety (§2.3.5; security function with three tasks, §3.1.3, p. 34) | RECOMMENDED |
| R8 | It gives service life, maintenance and repair requirements (§2.3.5) | RECOMMENDED |
| R9 | It lists applicable standards and regulations (§2.3.5) | RECOMMENDED |
| R10 | It states storage, transport and packaging conditions; sales volume; costs; deadlines (§2.3.5) | RECOMMENDED |
| R11 | Conceptual stage: several solutions identified and rated with selection criteria (weighted list) before design starts; do not end the concept stage too early (§2.2 p. 7; §2.3.4 p. 13) | RECOMMENDED |
| R12 | After task definition: define reliability data and maintenance intervals; run trials for unproven components; set go/no-go criteria reviewed regularly (§2.3.4, p. 13) | RECOMMENDED |
| R13 | Document reviews and decisions so later readers see why (§2.3.1, p. 10) | RECOMMENDED |
| R14 | Schedule: project structure plan, then network plan, then bar chart; work packages small enough for estimates; account for up to 40% of engineer time lost to meetings and mail; calendar needs start date, holidays, planning unit (§2.3.6, pp. 15-17) | RECOMMENDED |
| R15 | Drawing set: main drawing, detail drawings for every part to be manufactured, and bill of components: all three "mandatory"; each dimension has a tolerance; scale and title block (§2.4, pp. 17-22) | REQUIRED (the three items) |
| R16 | Circuit diagram: symbols, device labels (letter + number), type/rating, connections, frame and title block; bus signals must be named (§2.5, pp. 22-24) | REQUIRED (bus names); RECOMMENDED (rest) |
| R17 | Define system structure by levels: system, module, component; decide granularity, assembly method and integration in the environment early (§3.1.4, §3.2.1-3.2.3, pp. 34-38) | RECOMMENDED |
| R18 | Use system levels 0-5 (die ... wiring between systems) to find modularisation chances (§3.3, pp. 38-39) | RECOMMENDED |
| R19 | Every electronic device must comply with one protection class (I, II or III; III = safety extra-low voltage) (§3.4.2, pp. 40-41) | REQUIRED |
| R20 | State an IP code for the enclosure: first digit contact/solid bodies, second digit water (§3.4.3, Tables 3.2-3.3, pp. 42-43) | RECOMMENDED |
| R21 | Consider protection early: shock, ingress, heat, EMC, fire (§3.4, p. 39-40). CE mark only for products sold in the EU (§3.4.1) | RECOMMENDED (CE: N/A) |
| R22 | Reliability is function over a stated period under stated conditions; for repairable units use MTBF, and do not read MTBF as "life" (§4.1-4.3, pp. 45-56) | RECOMMENDED |
| R23 | Estimate system failure rate from component failure rates: series system, λs = Σλi, MTBF = 1/λs; use FIT and operating conditions (§4.4.3, §4.6.3, pp. 58-66) | RECOMMENDED |
| R24 | Derating: run parts well below nominal ratings; fewer, proven, standard parts; lowest possible ambient temperature; protect against climatic, mechanical and electrical stress; keep wear-prone parts accessible (§4.4.4 p. 60; §4.7 pp. 72-73) | RECOMMENDED |
| R25 | Thermal: define approved ambient range; heat is nearly all electrical power; keep component temperature below limit; strategy: sealed enclosure first, then perforated, then fans (§5.1.3 p. 82; §5.6 pp. 145-146) | RECOMMENDED |
| R26 | EMC: emitter and receiver must both be controlled; countermeasure by source, path or receptor (§6.1-6.2, pp. 148-149) | RECOMMENDED |
| R27 | Grounding: design a low-impedance system ground from the start; single-point connection, separate return lines for high-current and logic circuits, short common paths (§6.2.1 pp. 150-152; §6.3.1 p. 157) | RECOMMENDED |
| R28 | PCB rules: filter supply at connector (Rule 2), ground plane for clocks of 10 MHz or more (Rule 3), small loops and defined return paths (Rules 4-6), bypass capacitor at every load (Rule 7), keep fast lines away from sensitive ones (Rule 10), differential line drivers improve immunity (Rule 16), separate cable categories (Rule 20) (§6.6.2, pp. 184-188) | RECOMMENDED |
| R29 | ESD: voltages far below the 3 kV felt by humans can destroy ICs (typical cut-off 5-30 V); handle in an ESD-protected area; humidity 50% or more; conductive packaging (§6.5, pp. 181-183) | RECOMMENDED |
| R30 | Environmental compliance: designer is responsible for end-of-life; few material types, label materials, easy disassembly, reusable modules (§7.7, pp. 215-217; §7.1, p. 197) | RECOMMENDED |

## 3. Compliance matrix

| R# | B200 | B300 | Slides | Status | Evidence |
|---|---|---|---|---|---|
| R1 | §2.1 (Kano for N2/N3 only) | - | 3, 4 | PARTLY | Only N2, N3 are called "syarat gugur" (slide 4 note). SP4-SP8 have no priority class. |
| R2 | §1.1, §2.1 | §1.1 | 2-5 | MET | Clear definition of the product as a setpoint-layer controller. |
| R3 | no interface list | Fig. 1, Fig. 2, Tab. 3 (I1-I6) | 20, 23 | PARTLY | Processing and communication interfaces yes; disturbance interface (supply, ESD, EMI) absent. Fig. 2 and slide 20 show I1-I5 only; I6 and M3.7 are missing from the figure. |
| R4 | missing | L5 "PCB 10 × 10 cm" only | 32 | MISSING | No size, weight, mounting, enclosure dimensions. |
| R5 | missing | missing | none | MISSING | No ambient range, supply, humidity, location. |
| R6 | L5 (instrument resolution ≤ 10%) | §3.2.4 error budget | 30 | MET | Good: precision of measurement tools stated. |
| R7 | §2.1 constraints (plant protection out of scope), SP5, SP8 | §2.3, L6 | 34 | PARTLY | Data-layer protection is strong. Protection against supply, ESD, connector faults is absent. |
| R8 | missing | L5 lists a spare ESP32 without saying why | 32 | MISSING | No service life, repair, spare policy. |
| R9 | [15] IEC 60034-1 (motor rating only) | none for hardware | none | MISSING | No hardware standard cited (protection class, EMC, IP). |
| R10 | constraints: Rp1,5 juta, 32 weeks | L5, §4 | 31, 32 | PARTLY | Cost and deadline yes. Storage/transport/sales volume not stated (one line would do). |
| R11 | - | §2.1-2.2, Tab. 1, L2 (AHP) | 18, 19 | MET | Three concepts, weighted matrix, sensitivity (C5 ≥ 0,61). |
| R12 | no reliability data | A (Jetson timing trial, week 17) | 31 | PARTLY | A trial exists for the Jetson. No reliability/maintenance data; no breadboard trial before PCB order (D). |
| R13 | - | Tab. 4 (decision + alternative + basis) | 28, 29 | MET | Strong. |
| R14 | - | §4, L7, Fig. 6, Fig. L1 | 31 | CONFLICT | WBS, network, bar chart present, but 38 person-weeks against 32 available (see C1); no holidays, no overhead allowance. |
| R15 | - | L5 purchase list only | 32 | MISSING | No board outline/dimensions, no BOM with designators, no enclosure drawing. |
| R16 | - | none | none | MISSING | No schematic or pin map for M3-M5. |
| R17 | - | §2.1, Tab. 2 (modules M1-M5) | 20-22 | PARTLY | Decomposition exists; granularity (ready module DevKitC + own board), assembly and mounting are not stated. |
| R18 | - | "tingkat 0/1" used for block diagrams | 20 | PARTLY | Different meaning from book's levels; a one-line mapping is missing. |
| R19 | - | missing | none | MISSING | Not stated that M3-M5 run on 5 V/3,3 V only (class III). |
| R20 | - | L5 "Enclosure Rp100.000" | 32 | MISSING | No IP target, no material. |
| R21 | - | missing | none | MISSING | No statement that product is not sold, so CE is not applied. |
| R22 | §2.3 (0,05^(1/n)) | - | 15, 16 | PARTLY | Test-based confidence per trial is correct (checked: n = 3600 gives 99,917%; n = 30 gives 90,5%), but it is a per-demand success rate, not the book's R(t) or MTBF. |
| R23 | - | none | none | MISSING | No failure-rate/MTBF estimate of the board. |
| R24 | - | M5 "≤ 100 mA [ASUMSI]" | 22 | PARTLY | No derating or ambient statement; the 100 mA has no test attached. |
| R25 | - | none | none | MISSING | No power dissipation or ambient range. |
| R26 | - | none | none | MISSING | No EMC statement for UART/SPI/USB wiring. |
| R27 | - | none (I1/I2 need a common ground between Jetson and ESP32) | 23 | MISSING | Not stated anywhere. |
| R28 | - | L5 "FR4 full masking" | 32 | MISSING | No layer count, ground plane, decoupling, connector filtering. |
| R29 | - | none | none | MISSING | Four buttons and USB connectors are touched by outside participants in SP4(b). |
| R30 | - | L5 (header for DevKitC) | 32 | PARTLY | The pluggable DevKitC is good practice but is not stated as such. |

## 4. Issues

### CRITICAL

**C1. The schedule needs more person-weeks than the team has.** B300 L7 and slide 31 state 38 person-weeks. The team has two people for 16 weeks (week 17-32), which is 32 person-weeks at 100% time. From Gantt (Fig. 6) I recomputed the 38: Y-only A+D+E+G+K+L = 11 weeks, B-only B+C+F+J+N = 11, joint H+I+M+O = 8 weeks × 2 = 16. The overlap is visible in the chart: Bennaya has B and C together in weeks 17-18,5 and N and O together in weeks 30,5-31,5; Yoga has D and E together in weeks 18,5-19,5 and E and G together in weeks 19,5-20,5. Lienig §2.3.6 (p. 16) says time estimates must allow for up to 40% of engineer time lost to meetings and mail, and p. 15 says the activities of the people involved must be coordinated. At 60% effective time the capacity is about 19 person-weeks, half of the plan. The critical path (B, E, H, I, J, M, O = 16 weeks) has zero float, so any slip moves the B500 date.
Where: B300 §4, L7, Fig. 6, Fig. L1; slide 31 (and note "38 orang-minggu").
Fix: (a) level the load so no person has two tasks in one week, or state the share of time each task takes; (b) add a time reserve of at least 1-2 weeks before week 32, or shorten scope; (c) rewrite the sentence. Proposed text for B300 §4 and slide 31:
"Kapasitas tim 32 orang-minggu (2 orang × 16 minggu). Beban rencana dihitung dengan ketersediaan 60% per orang [ASUMSI, Lienig §2.3.6], sehingga kapasitas efektif sekitar 19 orang-minggu. Pekerjaan yang tumpang tindih pada satu orang digeser atau dibagi, dan cadangan waktu 2 minggu ditaruh sebelum laporan B500."
(The actual numbers must be re-derived by the team; the reserve figure is a proposal.)

### MAJOR

**M1. B200 omits the usage-condition items a functional specification lists.** Lienig §2.3.5 (p. 14) lists size/weight/installation, operating and environmental conditions, service life, maintenance/repair, standards, storage/transport. B200 §2.1 "Konstrain" has none of these, so B300 has nothing to design the hardware against (no ambient range, no supply, no location).
Fix: add one paragraph to B200 §2.1 after "Konstrain", for a bench prototype:
"Kondisi pakai. Perangkat kendali (M3-M5) dipakai di meja laboratorium, pada suhu ruang 20-30 °C dan kelembapan relatif ≤ 80% tanpa kondensasi [ASUMSI], dengan daya 5 V dari laptop melalui USB. Bagian buatan tim memakai tegangan ≤ 5 V (tegangan ekstra-rendah). Umur pakai yang dituju sama dengan masa pengujian B500 (16 minggu); pemeliharaan berupa penggantian modul ESP32 cadangan. Perangkat tidak dijual, sehingga penandaan CE tidak dipakai. Dimensi papan ≤ 10 × 10 cm."
Source: Lienig §2.3.5, §3.4.1. Slides: none needed except one line on slide 3 or 7 ("Konstrain B100 tetap ...").

**M2. No protection class, IP target, enclosure drawing or ESD handling.** Lienig §3.4.2 says every device must comply with a protection class; §3.4.3 gives the IP code; §6.5 warns that ICs fail at 5-30 V. B300 L5 only has "Enclosure dan dudukan, alokasi tim, Rp100.000". In SP4(b) five outside students press four buttons on an exposed board (slide 11).
Where: B300 §2.3 or new §3.3, L5; slides 22, 32.
Fix: add to B300 a new §3.3 "Perlindungan perangkat" with:
"M3-M5 hanya memakai 5 V dan 3,3 V, sehingga termasuk kelas proteksi III (tegangan ekstra-rendah; Lienig §3.4.2). Enclosure berupa kotak akrilik atau plastik berukuran 12 × 12 × 5 cm [ASUMSI] dengan target IP20 (terlindung dari sentuhan jari, tanpa perlindungan air; Lienig Tabel 3.2), karena dipakai di dalam ruangan kering. Tombol dan konektor USB dapat disentuh peserta uji; jalur tombol diberi resistor seri 1 kΩ dan kapasitor 100 nF ke tanah [ASUMSI, nilai dipastikan pada B400]. Modul ditangani dengan menyentuh tanah lebih dahulu, dan disimpan dalam kantong antistatik bawaan (Lienig §6.5)."
Slide: add one row to slide 22 or a short box on slide 20.

**M3. No EMC or grounding statement for the UART, SPI and USB wiring.** I1 and I2 (460,8 kbaud) connect a mains-powered Jetson to an ESP32 powered from a laptop USB. Lienig §6.2.1 (pp. 150-152) and §6.3.1 (p. 157): a common ground must be designed in from the start; ground and return paths are the usual coupling route. B300 does not say there is a ground wire, how long the cable is, what connectors are used, or whether the 3,3 V logic levels of the two ends are checked (check: I believe the Jetson 40-pin header is 3,3 V; confirm in [8]). The only reason given against differential RS-485 is "perlu transceiver tanpa menambah uji SP" (Tab. 4), which is a test argument; Lienig Rule 16 (p. 187) says differential drivers improve immunity, so a supervisor may press on this. The PCB (L5) has no layer count or ground plane, although the ESP32 module has a clock of 10 MHz or more (Rule 3, p. 184).
Fix: add to B300 §3.2.4 below Tab. 4:
"Kabel dan tanah. Jalur I1/I2 memakai kabel pita pendek ≤ 0,5 m [ASUMSI] dengan satu kawat tanah (GND) yang disatukan pada papan M4, sehingga ada satu titik acuan tanah dan tidak ada simpul tanah (Lienig §6.2.1). Kabel I1/I2 dipisahkan dari kabel daya. Papan memakai dua lapis dengan bidang tanah, kapasitor 100 nF di dekat setiap beban, dan filter pada masukan 5 V (Lienig §6.6.2, aturan 2, 3, 7). Kesalahan akibat derau tertangkap oleh CRC-16 dan ditolak (SP8c). RS-485 tidak dipilih karena jarak kabel pendek dan tidak ada sumber derau besar di meja uji [ASUMSI]."
Slide: add to slide 29 row "Tautan data" the reason "kabel ≤ 0,5 m, satu tanah, CRC-16".

**M4. Power and thermal budget of M5 is a bare assumption.** M5 says "arus papan ≤ 100 mA [ASUMSI]" and nothing else; §1.2 of B300 promises that every [ASUMSI] comes with the test that will confirm it, but no test is named. Lienig §5.1.3 and §4.4.4 ask for a stated ambient range and for operation below nominal ratings. My rough sum (check datasheets, not verified): ESP32 module in active mode, the USB-serial chip and regulator on the DevKitC, the OLED, and up to four LEDs lit can approach or exceed 100 mA depending on LED resistors. There is margin at the USB port (500 mA), so the design is probably fine, but the number should be computed, not assumed. Dissipation is then about 5 V × 0,1 A = 0,5 W; with the book's sealed-enclosure figure of 100 W/m² for ΔT = 20 K (p. 146) the surface needed is 0,5 W ÷ 100 W/m² = 0,005 m² = 50 cm², which a 12 × 12 × 5 cm box exceeds many times, so no cooling is needed. Say this in one sentence.
Fix (B300 Tab. 2 row M5, and L-table): "Arus papan ≤ 100 mA [ASUMSI]; dihitung dari lembar data ESP32, OLED, dan LED dan diukur dengan multimeter pada uji unit G (minggu 20). Disipasi ≤ 0,5 W; enclosure tertutup tanpa pendingin (Lienig §5.6)." Also add to §2.3 for the Jetson: "kriteria persentil ke-99 ≤ 50 ms diukur setelah Jetson berjalan 30 menit pada beban uji, agar throttling termal ikut terukur" (inference from Lienig §5.1.3; the 30 min is a proposal).

**M5. No schematic, pin map, board drawing or bill of components for the one custom board.** The only hardware that the team designs and orders is the interface PCB (D, Y, week 17-19; L5 Rp360.000 for three boards). Lienig §2.4 (p. 17-18) calls the main drawing, detail drawings for manufactured parts, and the bill of components "mandatory"; §2.5 asks for labels, ratings, title block. B300 gives only a purchase list. Nowhere is there a GPIO assignment (UART2 for I1/I2, UART0 for I4, SPI for OLED, 4 LED, 4 buttons, TP1-TP4).
Fix: add a Lampiran L8 "Skematik blok dan peta pin M3-M5" with (a) a schematic at block level with labelled parts (U1 ESP32-DevKitC, U2 OLED, D1-D4, SW1-SW4, TP1-TP4, J1 UART, J2 daya), (b) a pin table, (c) a BOM with designators, value and rating, and (d) a board outline with dimensions. If the detailed design is deliberately left to B400, say so in B300 §3.2.4: "Skematik rinci dan tata letak PCB disusun pada B400 (aktivitas D); B300 menetapkan peta pin dan daftar komponen." Slide: a one-line addition to slide 22 and the figure can be a small diagram.

**M6. The failure table has no hardware failures.** L6 (slide 34) covers data and firmware faults only. Lienig §3.1.3 (p. 34) gives the security function three tasks, including protection against disturbances from the environment and from inside the system. Missing rows: (1) 5 V USB drops or is unplugged (ESP32 brown-out reset); (2) UART or USB connector loose or intermittent; (3) I4 USB link lost while a test runs (the record is lost, SP6); (4) button stuck or bounce (SP4, I3); (5) ESD or noise on the wire (partly covered by CRC-16).
Fix: add rows to B300 L6 and slide 34:
"Daya 5 V turun atau putus | ESP32 reset (pendeteksi brown-out) | Mulai di INIT; M2.2 menahan setpoint terakhir; operator memilih AUTO | T-SP5 (cabut daya 30×)"
"Konektor longgar (UART atau USB) | Umur data > 200 ms; rekaman I4 berhenti | BACKUP; uji ditandai tidak sah | T-SP5, T-SP6"
"Tombol macet | Tombol aktif > 5 s | Abaikan; LED galat | T-SP4"
(The 5 s and the 30 repetitions are proposals.)

**M7. No hardware reliability estimate, and "keandalan" means something different from the book.** Lienig §2.3.4 (p. 13) says to define reliability data and maintenance intervals; §4.1-4.3 and §4.6.3 define reliability as a probability over a stated period, with MTBF = 1/λ for a series system. B200 §2.3 uses "keandalan ≥ 99,9% pada kepercayaan 95%" for n = 3600 trials without a fault; I checked 0,05^(1/3600) = 99,917% and 0,05^(1/30) = 90,5%, so the numbers are right, but they are per-command success rates over a single test. A supervisor who has read Lienig will ask for MTBF or failure rate.
Fix: (a) in B200 §2.3 replace the sentence with: "Untuk n percobaan tanpa kegagalan, batas bawah peluang berhasil per percobaan pada tingkat kepercayaan 95% adalah 0,05^(1/n). Ini ukuran keandalan per perintah, bukan MTBF." (b) in B300 add a short estimate: "Papan M3-M5 adalah sistem seri (ESP32, regulator, OLED, tombol, konektor); laju kegagalan total = jumlah laju tiap bagian (Lienig §4.6.3). Karena umur pakai hanya 16 minggu dan laju kegagalan dari data produsen tidak tersedia, perkiraan MTBF tidak dihitung [ASUMSI]; yang diukur adalah 0 kegagalan pada uji 1 jam dan 8 jam." This is honest: no invented FIT values. Slides 15-16 can keep their notes.

**M8. Figures and tables disagree on the interfaces and modules.** Tab. 3 lists six interfaces and Tab. 2 has M3.7 (composition layer), but Fig. 2 (B300 §2.1) and slide 20 are titled "I1 sampai I5" and show M3.1-M3.6 only. Fig. 1 (level 0) shows "28 nilai" in and "17 nilai" out, while M3.7/I6 add 6 values in (3 key fractions, 3 inventory indicators) and the 92 B variant of I2 adds 3 filling rates out. B300 §2.1 claims "masukan dan luaran ini dipertahankan pada setiap tingkat"; Lienig §3.1.2 asks for all interface categories to be shown. A supervisor can see this from slide 20.
Fix: add M3.7 to Fig. 2 and draw I6 as a dashed arrow on the I1 line; change the captions to "I1-I6"; in Fig. 1 label the inputs "y, z (28 nilai) + 3 fraksi kunci dan 3 indikator inventori (lewat jalur yang sama)" and the outputs "17 setpoint + 3 laju pengisian komponen bila dipakai". Update B300 Gambar 2 caption and slide 20 placeholder text.

### MINOR

**m1. Priority of specifications (R1).** B200 §2.1: add one sentence after "Konstrain": "Menurut kategori Kano, SP2 dan SP3 wajib (syarat gugur); SP1, SP5, SP8 penting; SP4, SP6, SP7 mendukung evaluasi [ASUMSI, dikonfirmasi pembimbing]." The grouping is my proposal; the team must decide.
**m2. Spec text names the implementation.** B200 §2.1 says a specification must say what, not which component, but §2.3.3 specifies "jalur serial", §2.3.4 "sinyal pilih-chip bus tampilan" and §2.3.5 "pin indikator mode cadangan". Test points are fine in verification methods; keep them out of the Rincian line. Source: B200's own §2.1 (the book does not require this).
**m3. Word "tingkat".** B300 uses "tingkat 0/1" for block-diagram levels; Lienig §3.3 uses system levels 0-5 (die, package, PCB, wiring between PCBs...). Add: "Tingkat pada Gambar 1-2 adalah tingkat dekomposisi fungsi, bukan tingkat sistem elektronik (Lienig §3.3); M3 adalah modul siap pakai (ESP32-DevKitC) di atas papan antarmuka buatan sendiri, dan kabel I1/I2 adalah penyambung antarpapan."
**m4. Architecture class (R17).** Add to B300 §2.3 one sentence: "Rancangan modular: modul ESP32-DevKitC dan OLED dibeli jadi dan dipasang pada satu papan buatan sendiri; perangkat berdiri di atas meja (Lienig §3.2.1-3.2.3)."
**m5. Schedule details (R14).** Gantt has no holidays or exam weeks; no spare week; D (PCB design and delivery in 3 weeks) has 1 week float and there is no breadboard trial of the OLED/buttons/UART before ordering (Lienig §2.3.4 trials for unproven parts). Add an activity "uji papan tempel M3-M4" of 1 week at the start of D, which costs nothing.
**m6. Cost lines without a specification.** "Enclosure Rp100.000" and "3 papan PCB" (three copies of one design, not a respin budget): state "3 salinan; 1 untuk uji, 2 cadangan" and give the enclosure dimension (see M2).
**m7. Data rate on I4 not budgeted.** I4 runs at 115,2 kbaud (about 11,5 kB/s). Streaming I1 at 10 Hz (124 B) plus I2 and events is roughly 1,4 kB/s, about 12% [my estimate]; state this next to I4 in Tab. 3 so the question "does the log keep up" is answered.
**m8. ESP32 UART use.** Tab. 3 uses three links on ESP32 (I1/I2 on one UART, I4 on the USB-serial UART). Say which UART number each uses; on a DevKitC the USB-serial UART also carries boot messages (check in [17]), so the I4 parser must ignore them.
**m9. Environmental line (R30).** One sentence in B300 L5: "DevKitC dipasang pada soket header sehingga dapat dicabut dan dipakai ulang; jenis bahan dibatasi pada FR4, plastik enclosure, dan komponen standar (Lienig §7.7)." No other ch. 7 content applies to a bench prototype.
**m10. Citations.** B200 does not cite Lienig. B300 cites it only for §2.3.5-2.3.6 at §4. Once the additions above are made, cite §2.3.5, §3.4, §4.7, §5.6, §6.6 and §7.7 where used. Add the book to slide 36/37 where the schedule slide [34] already cites it.
**m11. M5 assumption without a test.** Covered in M4, listed here because B300 §1.2 states a rule that the text itself breaks.

## 5. Do not change

- Concept selection with AHP, CR = 0,003 and the sensitivity "K-C unggul bila bobot C5 ≥ 0,61" (B300 §2.2, L2; slides 18-19): matches Lienig §2.2 weighted selection and §2.3.4.
- Decision table with alternatives and reasons (Tab. 4; slides 28-29): matches §2.3.1 (document why a decision was made).
- Frame-length arithmetic: I1 124 B = 2,7 ms, I2 80 B = 1,7 ms, I6 32 B = 0,7 ms at 460,8 kbaud (checked, frame field sums also check: 2+2+4+112+2+2 = 124, 2+2+2+1+1+68+2+2 = 80, 2+2+24+2+2 = 32).
- Timing budget ≤ 2,2 ms vs the 100 ms deadline, watchdog design, CRC-16/CRC-32, BACKUP entry ≤ 210 ms (B300 §3.2.1, §3.2.4): good use of the book's "security function".
- Verification counts: 3600 trials → 99,917% and 30 trials → 90,5% are arithmetically right; only the label needs changing (M7).
- Cost sheet arithmetic: 10 × 10 cm × Rp1.200 × 3 = Rp360.000; subtotal Rp1.112.200, reserve 18%, total Rp1.312.200, margin Rp187.800 (checked).
- Critical path length (B-E-H-I-J-M-O = 16 weeks) is correct; only the staffing is wrong (C1).
- Test points TP1-TP4 and logic-analyser measurement from outside: fits the book's emphasis on testing under real conditions (§2.2 end).
- Pluggable DevKitC and a spare module: keep (R24, R30); just state the reason.

## 6. Questions a supervisor could ask, given this source

1. How many person-weeks do you have, and how do you get 38 from two people in 16 weeks? Answered by the documents: no, they contradict (C1).
2. In what room, at what temperature, is the controller used, and for how long? No (M1).
3. What is the protection class and IP rating of the enclosure? No (M2).
4. How is the UART protected from noise, how long is the cable, and what is the ground reference between the Jetson and the ESP32? Only CRC-16 is on the slides (M3).
5. Why not RS-485 if noise is a concern? Only the test argument is given (M3, m3).
6. What is the current drawn by M3-M5, and how is the 100 mA checked? Assumed, not checked (M4).
7. Show me the schematic and pin assignment of the board you are paying Rp360.000 for. Not in B300 or on slides (M5).
8. What happens if the USB power dips during a test? Not in L6 (M6).
9. What is the MTBF of the board? Not given; the answer "0 faults in n trials" needs the wording in M7.
10. Why is I6 not in Fig. 2 and where is M3.7? Fig. 2 and slide 20 omit them (M8).
11. Why does the PCB take only three weeks including delivery, and what if the first board fails? No respin plan (m5, m6).
12. Does the Jetson throttle during the 50 ms timing test? Not addressed (M4).
13. Is CE or EMC certification needed? Not addressed; one sentence answers it (M1).
14. Who does what: the schedule gives hardware, firmware and timing tests all to Y while B does model and control. Slide 31 states the split but does not show the load (C1).
