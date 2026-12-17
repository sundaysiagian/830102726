# Audit PEDOMAN-WA: Pedoman TA Capstone (Okt 2026) and Washington Accord booklet vs B200-002, B300-001 and the 17 Dec slides

## 1. Header

- Source (1): ITB EE, "Pedoman Pelaksanaan Tugas Akhir Capstone Design", Oct 2026, `/home/claude/830102726/course/pedoman-ta-capstone-2026-10.pdf`. Read all 22 pages (text extraction; no page images). Section numbers below are the guide's own. Note: the cover page footer says "AGUSTUS 2026", all other footers "OKTOBER 2026" (an inconsistency inside the guide, irrelevant to the fix).
- Source (2): "25 Years of the Washington Accord", `/home/claude/830102726/course/washington-accord-25-years.pdf`. Read all 28 pages as text. Only the Graduate Attributes section (booklet pp. 14-17: WA1-WA12, WK1-WK8, WP1-WP7, EA1-EA5) is operative for this audit. The rest is history and signatory lists.
- Deliverables read in full: B200-002 (text, 14 pp.), B300-001 (text, 17 pp.), slides.md (37 slides, notes included), B100 rev. 2 (text search for traceability: it contains 2.1.3.1-2.1.3.4 on economics/manufacturability, HSE, environment, social), Gantt figure `gantt.png` (viewed). Other figures (l0, l1, state, flow, dfd, scurve) were not viewed; judged from the text and captions only.
- Not readable: nothing. Slides 23-24 were only skimmed (interface and mode state machine); they were not decisive here.
- Important framing: the guide is explicit that B200 and B300 are different documents with different jobs (3.3.5, 3.3.6), and that B100 carries the problem, user, constraints and the mandatory aspects (3.3.1, 3.3.4). The Washington Accord booklet does not state document requirements. It defines attributes the programme must evidence. I therefore mark WP/EA evidence as RECOMMENDED unless the guide itself imports it (Tabel 1 no. 6, 8, 10; 3.3.1; CEP wording).

## 2. Requirements from the source

REQUIRED = the text says must (harus, wajib, diperlukan, disyaratkan). RECOMMENDED = disarankan / good practice / "lebih baik".

### Capstone guide (Pedoman)

| # | § / page | Requirement (paraphrase) | Type |
|---|---|---|---|
| R1 | 1, p.2; 2, p.3-4 | Main outcome is a design document proven usable to build a product; EDP done completely and correctly; decisions systematic, rational, documented from strategic to detail level. | REQUIRED |
| R2 | 2, p.3 | Problem clear, real, in short jargon-free sentence, shows who owns it. Many constraints and standards apply; trade-offs shown for optimum within constraints (user education, environment, economics, existing conditions). | REQUIRED |
| R3 | 2, p.4; 3.3.1, p.6 | The product must contain hardware design, not only software on a PC, "terlebih simulasi dengan software yang sudah ada". Not everything must be designed from scratch. A topic that "hanya menghasilkan model untuk disimulasi" is listed as unsuitable. | REQUIRED |
| R4 | 2, p.4 | PPA (B100-B300) must yield an early prototype or at least a total simulation; less means PPA failed. | REQUIRED |
| R5 | 2, p.4 | B500 tests (1) function/performance against B200 and (2) how far the B100 problem is solved. B200 must therefore define how to test. | REQUIRED |
| R6 | 3.3.1, p.6-7 | Topic must allow at least 3 aspects, of which HSE, economics and manufacturability are "wajib ada"; others: ethics, sustainability, social, culture, global. | REQUIRED (stage: B100 onward; guide does not say which document must restate them) |
| R7 | 3.3.4, p.8-10 | (B100 items that B200 must stay traceable to): need vs solution, user/stakeholder, context, evidence, constraints and measurable success criteria linked to B200, assumptions separated from facts, requirement traceability B100→B200→B300→B400→B500. Items 5 and 7 on p.9. | REQUIRED |
| R8 | 3.3.4, p.10-11 | Validation levels (problem / stakeholder / prototype / field). Where direct user validation is not done, state it as a limitation and give the alternative evidence and claim limit. Verification and validation kept distinct. | RECOMMENDED (framework "disarankan"; the limitation statement is REQUIRED if validation is skipped) |
| R9 | 3.3.5, p.11 | B200 shows a realistic solution as a product with function, performance, characteristics. | REQUIRED |
| R10 | 3.3.5, p.11 | B200 shows the work and test plan, and workload and cost feasibility. | REQUIRED |
| R11 | 3.3.5, p.11 | B200 shows how each promised specification is tested or measured. | REQUIRED |
| R12 | 3.3.5, p.11 | Each specification is traceable (reason traced up to the problem), unambiguous, measurable/verifiable, realistic, abstract (states the function, not the implementation; e.g. "300 RPM" good, "DC motor 35 W" bad). Technology choice belongs to B300 "dengan mempertimbangkan beberapa pilihan, bukan di tahap ini". | REQUIRED |
| R13 | 3.3.5, p.11 | B100 and B200 are submitted together this year and get evaluation/feedback. | REQUIRED (process) |
| R14 | 3.3.6, p.11 | B300: top-down, no jumping. Clear system concept and architecture. Hierarchical functional decomposition with clear interfaces. | REQUIRED |
| R15 | 3.3.6, p.11 | Behaviour model for every smallest subsystem from the decomposition. | REQUIRED |
| R16 | 3.3.6, p.11 | Only after that: choose technology/components, with verification of that decision. At least a simulation verifies the designed system; an early prototype is "jauh lebih baik". | REQUIRED (simulation) / RECOMMENDED (prototype) |
| R17 | 3.3.6, p.12 | B300 records every important decision so that a technician or programmer could build the product from it; decisions optimise parameters and constraints, with simulation, calculation and comparison of alternatives; includes a component list (brand, type, price, where bought). | REQUIRED |
| R18 | 3.3.6, p.12 | Alternatives from the very start (architecture, main algorithm, full hardware / analog / partly PC software). Alternatives limited to choosing a component, processor or sensor "tidak dapat diterima". Selection factors come from the B100 specs/constraints/criteria; methods such as AHP, HoQ; verification at each stage (calculation, simulation). | REQUIRED |
| R19 | 3.3.6, p.12 | B300 contains WBS; Gantt for next semester with critical path and S-curve. | REQUIRED (WBS), RECOMMENDED wording "dapat" for Gantt/CP/S-curve |
| R20 | 6.1, p.17 | B100-B500 are signed by the supervisor, dated, carry a revision record, and are living documents. | REQUIRED |
| R21 | 6.2, p.17 | Separate Gantt/implementation and test plan from week 1 of EL4091: each item < 1 week/5 working days, each stage weighted and scheduled so progress can be evaluated at B400/B500. | REQUIRED (as a deliverable; B300 L7 is the natural place) |
| R22 | 6.6, p.18 | Presentation must (1) explain each stage: problem, specification, design, implementation, testing; (2) explain each member's work. Extra attention to trade-offs and constraints. 20-25 min for all members in turn; 25-50 slides suggested; reserve slides for expected questions; rehearse with supervisor. | REQUIRED (1, 2) / RECOMMENDED (counts, backups) |
| R23 | 4.1-4.2, 4.3, p.14 | At least 3 supervisor meetings per document, recorded in a logbook; logbook weekly, with date and place, so decisions can be traced. | REQUIRED |
| R24 | 5.3, p.15 | Dosen monev guides the B-series writing and examines at monev. | context |
| R25 | 5.4, p.15-16 | Distinguish user, stakeholder, customer, operator, maintainer; document stakeholder identification and requirement traceability in B100-B200. For a subsystem product, explain the context of integration. | REQUIRED (B100-B200) |
| R26 | 7.2, p.19-20 | Schedule: Monev B100 wk 8, B200 wk 9-10 (Monev wk 10), B300 concept wk 11-12 (Monev wk 13), component selection wk 14, WBS/Gantt and PoC preparation wk 15, deadline wk 16 with supervisor-signed B-series. | REQUIRED (deadlines) |
| R27 | 7.3, p.20 | EL4091: Monev B400 wk 7, Monev B500 wk 14, full B-series wk 16, then paper/poster/video/presentation 2-3 weeks before EE Days. | REQUIRED (plan should respect) |
| R28 | 3.3.8, p.13 | Tests need method, procedure, results, analysis, statistical statement of number and confidence; also stress tests; and a demo for EE Days. Form, size, weight are listed among the characteristics to test. | REQUIRED for B500; B200 must make them verifiable |
| R29 | Tabel 1 no. 6, p.5 | Design complex projects with attention to economic, environmental, sustainability, manufacturability, ethical, health and safety, social, political aspects. | REQUIRED (course aim) |
| R30 | Tabel 1 no. 8, 10; 3.3.1, p.6 | Students are introduced to the effect of engineering standards on requirement specifications; use modern engineering practice and techniques. | REQUIRED (course aim) |
| R31 | 3.3.1, p.7; 3.3.4 | Teams of 3 (min. 2 if the batch cannot supply 3), and 12 h/week/person limit for topic sizing; multidisciplinary involvement preferred. | context / RECOMMENDED |

### Washington Accord booklet (pp. 14-17)

| # | Attribute | Requirement for evidence |
|---|---|---|
| W1 | WP1 | Needs in-depth knowledge (WK3-WK6, WK8), first-principles approach. |
| W2 | WP2 | Wide-ranging or conflicting technical/engineering/other issues. |
| W3 | WP3 | No obvious solution; abstract thinking and originality to formulate models. |
| W4 | WP4 | Infrequently encountered issues. |
| W5 | WP5 | Outside what standards and codes cover. |
| W6 | WP6 | Diverse stakeholders with widely varying needs. |
| W7 | WP7 | High-level problem with many component parts/sub-problems. |
| W8 | EA1-EA5 | Diverse resources; resolve interactions; creative use of principles; significant, hard-to-predict consequences; extend beyond prior experience. |
| W9 | WA3, WA6, WA7, WA8 | Design considers public health and safety, cultural, societal, environmental aspects (WK5, WK7); sustainability; ethics. |
| W10 | WA5, WA9, WA10, WA11, WA12 | Modern tools with their limitations; teamwork; communication (reports, design documentation, presentations); project management and economic decision-making; life-long learning. |

The booklet says WP attributes "at least some" are encountered, and EA "some of which might reasonably be encountered" in capstone design (p.17). So full coverage of all seven WP is not demanded; the audit asks for explicit, defensible evidence of several.

## 3. Compliance matrix

Status: MET, PARTLY, MISSING, CONFLICT. "B200 §" and "B300 §" use the documents' own numbering; "S" = slide.

| R | B200 | B300 | Slides | Status | Evidence |
|---|---|---|---|---|---|
| R1 | §1.2, §2.1 "Alasan" | §2.2, Tabel 4 | S19, S28-30 | MET | Each target has number, unit, origin, reason. Decisions are documented with alternatives in B300 Tabel 4. |
| R2 | §2.1 Konstrain paragraph | §2.2.1 C4 | S7 | PARTLY | Constraints repeated only as "dua orang, 32 minggu, Rp1,5 juta, tanpa data kilang". No constraints on user environment, safety, standards. See issue M1. |
| R3 | none | §1.1, §2.3, Tabel 2 M3-M5, L5 | S18-S22, S32 | PARTLY | Hardware = ESP32 firmware (M3), interface board (M4), power (M5). No schematic, pin map, PCB spec or enclosure design anywhere, yet 3 PCBs are budgeted (L5 Rp360.000). The plant (M2) is a model on a Jetson. See C1. |
| R4 | §2.3 | §2.3 (Jetson fallback), §4 | S33 | PARTLY | Total simulation exists (model v10, L4 results). Early prototype (PoC) not shown; guide says PoC preparation is wk 15 (7.2). Controller itself (M3) has not been simulated closed-loop in the documents; SIMC vs ZN is the only closed-loop result (Tabel 4). See M6. |
| R5 | §2.3 | L1, L6 | S4, S15-S16 | MET | Every SP has instrument, procedure, pass criterion, n and confidence statement (§2.3). B500 test names T-SP1..T-SP8 in L1. Test (2), "how far the B100 problem is solved", is covered only through SP1 loss and N-chain; no explicit validation statement (see R8). |
| R6 | none; the word "keselamatan" and "lingkungan" never appear | none (L6 failure modes only) | none | MISSING | B100 §2.1.3.1-2.1.3.4 has all three mandatory aspects; B200, B300 and the slides do not carry them forward. Only economics is carried (as operating cost). See M1. |
| R7 | §2 intro, L1 | L1 | S3-S4 | MET (B100 chain), PARTLY (B100 items 2, 6) | Traceability P→O→N→F→SP→M→T is explicit and consistent. User/stakeholder roles and the evidence-versus-assumption split are not restated; [ASUMSI] marking is applied (§1.2) which meets item 6 for numbers. |
| R8 | §2.1.4 SP4 | none | S11, S33 | PARTLY | No statement of what level of validation is possible (no plant access, virtual plant) or what claim is therefore not made. B100 has it ("operator Hammerfest tidak dapat diakses langsung"). See M3. |
| R9 | §2.1-2.2 | – | S14 | MET | Eight SP with function, performance, characteristics. |
| R10 | none (cost and plan are in B300 §4, L5, L7) | §4, L5, L7 | S31-S32 | PARTLY | Guide places "rencana pengerjaan dan pengujian" and "kelayakan beban kerja dan biaya" in B200 (3.3.5). B200 only states "kas Rp1,5 juta, 32 minggu" and refers nowhere to the plan. See M2. |
| R11 | §2.3 (Tabel 3-10), L5 | – | S15-S16 | MET | Strong. Measuring-instrument resolution rule in L5 and "kriteria lulus ditetapkan sebelum uji". |
| R12 | §2.1 intro, targets | C3 criterion | S4 | PARTLY | Traceable, measurable: yes. Abstract: SP3/SP5/SP6/SP8 embed an implementation (serial frames, "bingkai", CRC, "bit henti", "jalur serial", "pin indikator mode cadangan"). See M4. |
| R13 | cover, revision history | cover, revision history | S5 | MET | Both submitted 16 Dec 2026. |
| R14 | – | §2.1 Gbr 1-2, §3.1 Tabel 2-3, §3.2.3 DFD | S18, S20-S22, S27 | MET | Level 0 → level 1 → submodules, I1-I6 interfaces with formats (L3). |
| R15 | – | §3.2.1 state machine (M3.5), §3.2.2 flow chart (M3), §3.2.3 DFD (M3) | S24-S27 | PARTLY | Behaviour models exist for M3 only. M1, M2.1-M2.4, M4, M5 have none (only a text function line). See M5. |
| R16 | – | §3.2.4 Tabel 4, L4 | S28-S30 | MET (selection, verification by model numbers), PARTLY (simulation of the designed controller) | Component choices carry numbers. Prototype: absent. |
| R17 | – | Tabel 4, L3, L5 | S28-S32 | PARTLY | L5 component list complete with brand, type, price, shop. Firmware/PCB reproduction detail missing (C1). Many B300 numbers are [ASUMSI] "diukur di B400" (2.2 ms budget, 100 mA), which is allowed but visible. |
| R18 | – | §2.1-2.2 (K-A/B/C, AHP CR = 0,003), Tabel 4 | S18-S19, S28-S29 | PARTLY | Architecture alternatives exist and AHP is used. K-B is a straw man (both layers on one MCU); the main algorithm alternatives (RTO, MPC, setpoint scheduling) were decided in B100 but are not mentioned in B300/S19; the other alternatives in Tabel 4 are mostly component-level (MCU, display, link). See M7. |
| R19 | – | §4, L7, Gbr 6, Gbr L1 | S31 | MET | WBS level 1, network with predecessors, critical path, float, S-curve (38 person-weeks). |
| R20 | cover signature cells empty; revision history present; dated | same | none | PARTLY | Supervisor signature and date cells for Nur Ahmadi and Anggera Bayuwindra are empty on both covers; the "Disetujui/Diperiksa" blocks do not list Pak Risvan (industrial supervisor), consistent with the guide, which only asks for the academic supervisor. See M8. |
| R21 | – | §4, L7, Gbr 6 | S31 | PARTLY | Items last 1-3 weeks (A 1, B 2, C 3, D 3, E 3, F 2, I 2, J 3, K 2, M 3, O 2). No stage weights. No Monev B400/B500 markers; no paper/poster/video/EE-Days tasks. See M2. |
| R22 | – | – | S2-S34 | PARTLY | Problem → specification → design is covered; individual member work only as "B = Bennaya… Y = Yoga…" in S31 text, no slide per member; 37 slides at 20-25 min is about 35-40 s per slide; no reserve/backup block except FMEA and references. See M9, N3. |
| R23 | – | – | – | MISSING (not evidenced) | Logbook and the three meetings per document are not stated in documents or on the slides. Must be ready for questions; not a document element. See N5. |
| R25 | – | §2.1 ("operator", "insinyur") | S20 | PARTLY | Operator and engineer roles are described for the product. Customer, maintainer, plant owner, Pak Risvan's role are not tied to the design in B200/B300. See N4. |
| R26 | – | §4 | S31 | PARTLY | B200 is revision 002 dated 16 Dec 2026; the guide's calendar places B200 and B300 Monev in weeks 10 and 13 and the deadline in week 16 (7.2). Dates are fine if 17 Dec is within week 16; this cannot be checked from the files (no week-to-date mapping in the guide). |
| R27 | – | §4 Gbr 6 | S31 | PARTLY | B400 milestone end of project week 22 (EL4091 wk 6) precedes Monev B400 (wk 7), good. B500 report at end of wk 32 (= EL4091 wk 16); Monev B500 at EL4091 wk 14 (= project wk 30) is not shown, and tests M, N, O still run in weeks 30-32. |
| R28 | §2.3 | L6 | S15-S16 | MET (statistics, stress tests SP8) / PARTLY (form, size, weight) | No physical characteristics (size, mass, power draw) in B200. M5 current ≤ 100 mA is a design number in B300 only. See M4. |
| R29 | §2.1 constraints | – | – | PARTLY | See R6. |
| R30 | refs [6] IEEE 1233, [15] IEC 60034-1 | L5 references | S2 | PARTLY | Standards used for requirement form (IEEE 1233) and a rating (IEC 60034-1). No statement on what applicable plant standards (IEC 61511/ISA-84 safety functions, IEC 61131-3 appears only as K-C) constrain the supervisory layer, or why the product is "outside" them. See M1. |
| W1 | §2.1 SP1, L2-L4 | §2.1, §3.2.2 | S8-S9, S26, S30 | MET | First-principles model (Peng-Robinson, EO), SOC theory, region identification. |
| W2 | §2.1 SP1 vs SP2 vs SP3 | Tabel 4, L4 | S30 | MET | Conflicts shown explicitly: economic optimum vs measurement error (back-off), memory budget vs timing, composition cost vs refill. |
| W3 | §2.1 composition layer | §3.2.2 | S9 | MET | Composition as slow operating variable is a non-obvious formulation. |
| W4 | – | – | – | not stated | See N1. |
| W5 | §2.1.2 SP2 (limits from literature), 2.1.8 | L6 "diproteksi kilang" | S10 | PARTLY | Where standards or codes do not govern a supervisory MFC layer is not argued. |
| W6 | – | – | – | MISSING | No statement of stakeholder diversity in B200/B300 (operator, control engineer, plant owner, safety function, utility). B100 has "Who" row only. |
| W7 | §1.1 | §3.1 | S21-S22 | MET | Many sub-problems (eight SP, 5 modules, 17 submodules). |
| W8 | – | L5 | S32 | PARTLY | EA1 (resources: people, money, equipment): L5 and L7 show. EA2 (interactions): RGA, region switching. EA4 (consequences): FMEA L6 and bias ±5% reported. No text names these. |
| W9 | – | – | – | MISSING | No mention of health, safety, environmental, societal or cultural consideration in B200/B300/S. (WA3, WA6, WA7). |
| W10 | §2.3 | L7 | S31 | PARTLY | WA9 teamwork: see R22. WA11: budget, WBS, S-curve are good. WA8 ethics: the SP4 five-participant usability test uses outside students and video recording (S15), with no consent or data statement. |

## 4. Issues

### CRITICAL

**C1. Hardware design is asserted but not documented; the B300 does not meet "dokumen yang dapat diberikan kepada teknisi" for the part that makes this an EE capstone.**
- Where: B300 §2.3, Tabel 2 (M4, M5), Tabel 3 (I3), L5; slides 20, 22, 29, 32; B200 §2.1 Konstrain.
- Source: Pedoman 2 (p.4) "harus mengandung perancangan hardware"; 3.3.1 (p.6) product must have hardware, "bukan software murni yang dieksekusi di PC, terlebih simulasi"; same page lists "hanya menghasilkan model untuk disimulasi" as an unsuitable topic; 3.3.6 (p.12) B300 must let a technician or programmer build the product; R4 (PPA ends with a prototype or at least a total simulation).
- Why this is critical: the plant (M2), the optimisation (M1), all of SP1, SP2, SP7 and SP8a are model/simulation. The hardware is an ESP32 DevKitC, an OLED, four LEDs and four buttons on a 10x10 cm board, and the product is described only as modules and frame formats. A monev examiner who reads 3.3.1 can say the hardware portion is not designed (no schematic, no pin allocation, no power or board layout, no enclosure drawing; the 3-board PCB cost Rp360.000 and Gantt task D "Desain dan fabrikasi PCB" have nothing to design from).
- Fix: add to B300 (new §3.3 "Rancangan perangkat keras M4-M5" or Lampiran L8) and one slide: (1) a board-level block diagram with each ESP32 GPIO/UART/SPI pin number assigned to I1 (UART RX/TX), I2, I3 (SPI to OLED, 4 LED, 4 buttons, TP1-TP4), I4 (USB-serial); (2) a power budget (3,3 V, ≤ 100 mA is [ASUMSI]; show how it is to be measured); (3) a board size/mass/connector list so SP4 "kemudahan" has a physical basis; (4) which parts are bought or reused vs designed (R3 "tidak semua dari scratch"). Also state in B200 §2.1 Konstrain, in one sentence, the hardware deliverable: "Produk berupa perangkat kendali fisik (papan ESP32 dan papan antarmuka) yang berjalan terhadap model kilang virtual." Proposed Indonesian slide line: "Bagian perangkat keras yang dirancang tim: papan antarmuka M4-M5 (PCB 10 × 10 cm), firmware M3 pada ESP32, dan antarmuka serial I1-I6; kilang diwakili model virtual."
- Do not claim more than exists: if the schematic is not drawn yet, add it as Gantt task D deliverable and say "skema akan selesai minggu 19" rather than leaving the PCB cost unsupported.

### MAJOR

**M1. Mandatory aspects HSE, economics, manufacturability, and the standards question vanish after B100.**
- Where: B200 (no occurrence of HSE, keselamatan, lingkungan, etika, sosial, manufaktur); B300 (same; L6 is about failure modes); slides (same). B100 §2.1.3.1-2.1.3.4 contains all four.
- Source: Pedoman 3.3.1 p.6-7 (HSE, ekonomi, manufakturabilitas "wajib ada"); Tabel 1 no. 6 and no. 8; Washington WA3, WA6, WA7, WA8 (p.14-15).
- Fix: do not rewrite B100. Add short, sourced paragraphs:
  - B200 §2.1 Konstrain, add: "Aspek keselamatan: produk tidak menggantikan proteksi kilang (SP2, SP8); superheat isap ≥ 10 K dan batas suhu LNG dijaga sebagai batas mutlak agar cairan tidak masuk ke kompresor. Aspek ekonomi: SP1 dan kas Rp1,5 juta. Aspek manufakturabilitas: papan dirakit dan diperiksa dengan titik uji TP1-TP4 (B300 §3.1). Aspek lingkungan: J memuat emisi CO₂ sebagai harga; klaim penurunan emisi total tidak dibuat (B100 §2.1.3.3)."
  - B300 new short §3.4 "Konstrain dan aspek non-teknis": three lines HSE, ekonomi/manufaktur, lingkungan, pointing to B100 §2.1.3.
  - Slide 7 or 20: one row "Aspek wajib Pedoman 3.3.1: HSE, ekonomi, manufakturabilitas" with page references.
- Consistency flag found while reading: B100 §2.1.3.3 says the project does not claim emission reduction because grid electricity source is unknown after electrification; B200 §1.1 says "setiap megawatt yang dihemat ... berarti bahan bakar dan emisi CO₂ yang berkurang" and L2 puts the CO₂ price into J with grid supply "dianggap nol". Reword B200 §1.1 to "setiap megawatt yang dihemat mengurangi bahan bakar turbin gas dan, pada model ini, emisi CO₂-nya", and keep the B100 non-claim visible in B200 L2. The supervisors will notice this.

**M2. Plan and feasibility of workload/cost are missing in B200, and the Gantt in B300 does not follow the guide's own rules.**
- Where: B200 has no section for plan, cost or workload (only a constraint sentence in §2.1); B300 §4, L7, Gbr 6; S31.
- Source: 3.3.5 p.11 ("rencana pengerjaan dan pengujiannya... kelayakan beban kerja dan biaya"); 6.2 p.17 (items < 1 week, weighted stages, from week 1 of EL4091); 7.3 p.20 (Monev B400 wk 7, Monev B500 wk 14, deliverables before EE Days).
- Problem: durations of 2-3 weeks (A-O above), no weights, no Monev B400/B500 or paper/poster/video/EE-Days tasks (6.3-6.7), week numbering 17-32 differs from the guide's EL4091 weeks 1-16 (a monev reader will translate); B500 report ends wk 32 while Monev B500 is EL4091 wk 14.
- Fix: (a) B200 §2.1 add two sentences: "Rencana pengerjaan dan pengujian ada pada B300 §4 dan L7. Beban kerja terencana adalah [isi] orang-minggu untuk dua orang selama 16 minggu." Check the figure first: B300 L7 plans 38 person-weeks, while capacity is 2 persons × 16 weeks = 32 person-weeks, so the plan exceeds capacity unless the unit is defined differently (see Q8); the guide sizes work at 9-12 h/week/person (3.3.1) and expects at least 15 h/week (4.2). (b) Add Monev B400 (EL4091 wk 7) and Monev B500 (wk 14) as milestones to Gbr 6 and S31, and break tasks to ≤ 1 week or state in L7 that 6.2's sub-week plan is the B400 deliverable. (c) Give each of the six WBS level-1 packages a weight (percent of person-weeks) to meet "diberi bobot". (d) Add a line for paper, poster (after B400), video, EE-Days presentation per 6.3-6.7 so the plan reaches the end of EL4091.

**M3. Validation limitation is not stated in B200/B300/slides (verification vs validation).**
- Source: 3.3.4 p.10-11 (levels; "jika validasi langsung ... belum dilakukan, hal tersebut harus dinyatakan sebagai keterbatasan"), 3.3.8 p.13.
- Where: B200 §2.3 verifies SP1-SP8 against a virtual plant; no sentence says that this is prototype/model validation (level 3), that no plant data or operator test exists, and what claim is therefore limited. S33 "Sudah terbukti" and S17 "Target B200 dapat dicapai: bukti dari model v10" overstate.
- Fix: B200 §2.3 first paragraph add: "Verifikasi di sini menilai apakah produk memenuhi SP pada model kilang virtual. Validasi terhadap kebutuhan operator kilang (tingkat 4) tidak dilakukan karena tanpa akses data atau operator Hammerfest; yang dibuktikan adalah kelayakan pada model dan pada perangkat, bukan manfaat di kilang." On S17 and S33 replace "Sudah terbukti" with "Terpenuhi pada model v10 (belum divalidasi pada kilang)".

**M4. Several specifications are not abstract or not complete as characteristics; B200 pre-commits the architecture that B300 then "chooses".**
- Source: 3.3.5 p.11 (abstract; implementation technology belongs to B300 "bukan di tahap ini"); 3.3.1 p.7 (spec 100% fixed including solution = unsuitable); R28 (form, size, weight).
- Where: B200 SP3 target and Tabel 5 ("bingkai data valid", "bit henti terakhir", "jalur serial masuk dan keluar", "dekoder protokol"), SP5 ("integritas bingkai", "pin indikator mode cadangan"), SP6 ("seed"), L5. B300 §2.2 then scores K-C (Ethernet/Modbus TCP) down on C3 because "Ethernet K-C sulit diukur dengan alat yang sama", i.e. the logic analyser on a serial line that B200 already fixed. Result: the architecture alternatives are scored against a criterion derived from a B200 text that already assumes the winner (S19 C3 text).
- Fix: rephrase the targets at function level and move the serial detail to B300 verification: SP3 "Setiap perintah keluar ≤ 100 ms setelah data masukan valid terakhir diterima pada antarmuka produk; diukur pada antarmuka fisik produk" (drop "bingkai", "bit henti", "serial" from B200 Tabel 5; keep it in B300 as the I1/I2 definition). In B300 §2.2.1 write C3 as "dapat diukur pada antarmuka fisik dengan alat ukur yang tersedia", and state explicitly that "pada K-C pengukuran memerlukan penganalisis protokol Ethernet" instead of leaving C3 circular. Add to B200 Tabel 1 or §2.1 one physical-characteristics row: tegangan catu, arus maksimum, dimensi papan; if not decided yet, mark [ASUMSI] and say "ditetapkan pada B300 §3.3".

**M5. Behaviour model is given for one module only.**
- Source: 3.3.6 p.11 ("Model Perilaku ... setiap subsistem terkecil hasil dekomposisi").
- Where: B300 §3.2: mode state machine and cycle flowchart are M3; DFD is M3; M1, M2.1-M2.4, M4, M5 have no behaviour model. M2.2 (base layer with SIMC) and M4 (button/OLED/LED behaviour) are real behaviour.
- Fix: add one row per remaining module in B300 §3.2.1 as a short table "Model tingkah laku modul lain": M1 (offline procedure as a numbered flow: load v10 → solve D → identify regions → compute Hr → export file + CRC-32), M2.1-2.4 (equation: lag τ and delay θ per variable from B200 L3), M4 (event table: button → event → display/LED), M5 (static). Say in one sentence which modules are intentionally trivial. On the slides, a single summary slide after S27 suffices.

**M6. Evidence that the designed controller works is a linearised analysis plus component timing, not a simulation of the designed controller; and no early prototype.**
- Source: 3.3.6 p.11-12 ("Setidaknya ada simulasi yang memverifikasi sistem/produk yang dirancang"; "verifikasi pada setiap tahap"), page 4 (PPA outcome = prototype or at least total simulation).
- Where: B300 Tabel 4 and L4 give loss numbers from model/v10 (analisis linear lokal dan simulasi statis pada 23 kasus) and SIMC vs ZN on the TLNG loop; no closed-loop run of M3 (H_r, selectors, region switching, back-off, FF layer) on M2 is reported, although B200 §1.1 and S14 say the plant model runs at 10 Hz. B300 §2.3 even plans the timing test in week 17.
- Fix: if a closed-loop run of the actual M3 logic against v10 exists, add a half-page "Verifikasi rancangan" (one disturbance step from D, the three selectors active, region switch R1→R2, J versus time) in B300 and one slide. If not, label explicitly in B300 §3.2.4 and S28 "Hasil di atas dari analisis statis dan model linear; simulasi tertutup M3 dilakukan pada B400 minggu 19-21" and do not call it simulation. Prototype: say "PoC: ESP32 + I1 UART loopback test pada minggu 17-18 (tugas A, E)".

**M7. Alternatives at the top level are thin in B300 and the slide does not remind the audience that main-algorithm alternatives were already chosen in B100.**
- Source: 3.3.6 p.12 (alternatives from the very start; component/processor/sensor choice alone "tidak dapat diterima").
- Where: B300 §2.2 K-A/K-B/K-C are all "where the base layer runs"; the control-algorithm choice (B100 AHP: setpoint scheduling vs Feedback RTO 0,353 vs 0,243, see B100 §2.2.2.3 and AHP appendix) is not mentioned; Tabel 4 mixes algorithm (SOC) with component choices (OLED I2C vs SPI, UART vs RS-485) and weak alternatives (LCD 16×2).
- Fix: add to B300 §2.2.2 one sentence: "Pilihan algoritma utama (penjadwalan setpoint dengan SOC terhadap Feedback RTO dan alternatif lain) sudah diputuskan dengan AHP di B100 §2.2; K-A/K-B/K-C membandingkan arsitektur pelaksananya." On S19 add the same line in the bottom note and one question on slide 19's speaker note: "Mengapa bukan RTO online?" with the B100 weight and the 395 ms IPOPT time (B300 Tabel 4 already has it).

**M8. Signatures, dating and the logbook/meeting evidence.**
- Source: 6.1 p.17; 4.1-4.3 p.14.
- Where: B200 and B300 covers, "Diperiksa/Disetujui" blocks empty for tanda tangan and tanggal. Only the "Ditulis oleh" dates are filled.
- Fix: obtain the supervisors' signatures and dates before submission on 16-17 Dec. B100's "Jabatan" reads "Mahasiswa / 13223099" on the B200 cover; check that the name "Bennaya Jonathan Raja Partogi Siagian" matches the B100 cover (it does in the text extraction). Prepare the logbook entries for at least three meetings per document and the monev meeting dates; have them on a backup slide ("Riwayat bimbingan") only if the supervisors ask.

**M9. Presentation shape vs 6.6: every stage and each member's work, trade-offs and constraints, time.**
- Source: 6.6 p.18.
- Where: slides 1-37.
  1. Individual contribution appears only in the S31 text ("B = Bennaya... Y = Yoga...") and S1. Add one slide after S31: "Pembagian kerja dan keterkaitan": Bennaya: M1, M2, M3.2-M3.3, M3.7, uji SP1/SP2/SP7/SP8a; Yoga: M3.1, M3.4-M3.6, M4, M5, PCB, uji SP3-SP6/SP8b-c. Align with the Gantt tags [B]/[Y]. Check against the actual split in Tabel L7 before writing.
  2. Trade-offs are shown (S19, S28-S30). Constraints: only one line on S7. Add a constraints slide (see M1).
  3. Stages: problem (S3), spec (S8-S16), design (S18-S31); implementation/testing exist only as plan (S31, S33). Add a closing "Peta jalan B400-B500" line to S33: what will be built and tested, with weeks.
  4. Time: 37 slides for 20-25 min is at the upper end of 25-50 only if most are backups. Mark S2 as agenda, S5-S7 and S17 as short, and S35-S37 as lampiran; if the monev slot is shorter than 25 min, plan about 28 main slides.
  5. Reserve slides: S34 (FMEA) is one. Add backup slides for AHP matrix (B300 L2), error budget, B100 AHP result, and the plan of validation (M3).

### MINOR

**N1. Complex-problem attributes are evidenced but never named.** Add a one-line mapping to the conclusion or to a backup slide, e.g. "Atribut masalah kompleks (Washington Accord WP1-WP7): WP1 model termodinamika Peng-Robinson dan teori SOC; WP2 konflik biaya-batas-waktu-memori (Tabel 4); WP3 komposisi refrigeran sebagai variabel operasi lambat (SP1d-e); WP4 belum ada penelitian S/OC pada MFC skala Hammerfest dengan komposisi berubah (verifikasi dengan B100 sebelum menulis ini); WP5 batas di luar standar pada lapisan setpoint; WP6 pemangku kepentingan beragam; WP7 delapan SP dan 17 submodul". Do not write WP4 unless the B100 literature survey supports the "infrequently encountered" claim; the audit could not confirm it.

**N2. Complex-activity attributes (EA1-EA5)** are partly visible: EA1 (resources: people, money, equipment in L5, L7), EA2 (interactions: RGA 0,64-0,94, region switching), EA3 (novel use: composition layer), EA4 (FMEA L6, ±5% bias reported). Add one line on a backup slide; no document edit required.

**N3. Slide text density.** S8-S17 and S21-S22 carry whole tables. The brief says supervisors judge from the text, so keep, but check the 1920×1080 font floor on the tables (S15, S16, S17 are the densest).

**N4. User and stakeholder roles (5.4).** B200 never says who "operator" and "insinyur" are in the plant context, and Pak Risvan is on the cover of the slides as supervisor, but his role (customer/owner of requirement, system owner) is not named in B200/B300. Add one sentence to B200 §1.2: "Pengguna produk adalah insinyur kendali proses (mengisi berkas parameter) dan operator panel (memakai papan M4); pemberi kebutuhan adalah pembimbing industri (Equinor); pemilik sistem adalah operator kilang." Verify the wording against B100 §2.1.2 "Who".

**N5. Logbook and bimbingan evidence (4.1, 4.2).** Not a content defect, but the monev may ask. Have the logbook available.

**N6. Reference hygiene.** B200 ref [2] cites the Pedoman as "hlm. 9-13"; the B200 content rules are 3.3.5 (p.11) and B300 rules 3.3.6 (p.11-12). Use "§3.3.5, hlm. 11" for B200 and "§3.3.6, hlm. 11-12" for B300 (B300 ref [4] already says §3.3.6). S35 ref [5] repeats "hlm. 9-13 dan §3.3.6".

**N7. Human-subject test (SP4b).** Five outside students, video at 30 fps, stopwatch. Add one sentence in B200 §2.3.4: "Peserta memberi persetujuan lisan; rekaman video hanya mencatat layar dan tangan, bukan wajah, dan dihapus setelah penghitungan." (An ethical consideration, WA8; if not intended, drop the video as cross-check.)

**N8. Language/terminology.** "Capstone Engineering Design" on S1 versus the guide's "Capstone Design" (cover and §1). Use "Capstone Design, EL4090".

## 5. Do not change

- The R1 chain B100 P→O→N→F→SP→module→test is consistent across B200 L1, B300 L1 and S4; this is what 3.3.4 item 7 asks. Leave it.
- Specification form: every SP has number, unit, condition, reason and a measuring method (§2.1, §2.3). SP4's reformulation of "mudah" as time, actions and success rate follows the guide's own example in 3.3.5 almost verbatim. Keep it.
- n and confidence statements (0,051/n, 3.600 commands, 30 trials) satisfy 3.3.8 "secara statistik jumlah dan kepercayaan".
- B300 top-down structure (level 0 → 1 → submodules, interfaces I1-I6 with frame formats in L3), AHP with consistency ratio and sensitivity (K-C only wins at C5 ≥ 0,61), component list with brand, type, price, shop (L5), WBS/network/critical path/S-curve (L7). These match 3.3.6 closely.
- [ASUMSI] marking and the "diukur di B400" convention. The guide separates fact from assumption (3.3.4 item 6); this does.
- SP7 as a gate before SP1 (model verified before it grades the product). A strong verification point; not required by the guide but fits "verifikasi pada setiap tahap".
- The scenario-based method is not reused (house rule); no change.
- Cover pages: structure follows the template (author block, checker block, revision history). Only fill signatures.

## 6. Questions a supervisor could ask, and whether the material answers them

| # | Question (from the Pedoman or Washington Accord) | Answered? |
|---|---|---|
| Q1 | "Di mana perancangan perangkat kerasnya? Apa yang dirancang selain memilih ESP32?" (3.3.1, R3) | NO. B300 gives board components and interfaces but no schematic, pin map or enclosure. See C1. |
| Q2 | "Apa HSE, ekonomi, dan manufakturabilitas dari produk ini?" (3.3.1) | Only in B100. B200/B300/slides silent. See M1. |
| Q3 | "Mengapa spesifikasi menyebut bingkai dan jalur serial? Bukankah itu implementasi?" (3.3.5 abstract) | Partly: B300 defends UART, but the B200 text pre-empts it. See M4. |
| Q4 | "Mengapa bukan RTO online atau MPC?" (3.3.6 alternatives from the start) | B100 answers; B300 and slides do not repeat it. Tabel 4 has the 395 ms IPOPT time that supports the answer. See M7. |
| Q5 | "Apakah pengendali yang dirancang sudah disimulasikan, bukan hanya analisis?" (3.3.6 simulation) | Not clearly. See M6. |
| Q6 | "Siapa mengerjakan apa?" (6.6 each member's work) | Only one line (S31). See M9. |
| Q7 | "Apa yang tidak dapat dibuktikan karena tidak ada data kilang?" (3.3.4 validation limits) | Not stated in B200/B300/slides. S33 says "Sudah terbukti". See M3. |
| Q8 | "Rencana 38 orang-minggu untuk dua orang dalam 16 minggu: apakah muat?" (3.3.5 feasibility; 6.2) | Not answered. 2 × 16 = 32 person-weeks capacity versus 38 planned: explain (parallel tasks, overtime of ≥ 15 h/week, or the number counts differently) or reduce. Confirm the S-curve unit first. |
| Q9 | "Kapan Monev B400 dan B500, dan apa deliverable EE Days?" (7.3, 6.3-6.7) | Gantt does not show them. See M2. |
| Q10 | "Apa dampak emisi? B100 bilang tidak diklaim." | Inconsistent B100/B200 text. See M1. |
| Q11 | "Berapa nilai setiap pemangku kepentingan? Siapa pemilik sistem?" (5.4, WP6) | Not in B200/B300. See N4. |
| Q12 | "Masalah ini kompleks menurut WP1-WP7 bagian mana?" (Washington booklet) | Not named. See N1. Content is there. |
| Q13 | "Apakah pengujian SP4 dengan mahasiswa memerlukan persetujuan?" | Not stated. See N7. |
| Q14 | "Bagaimana model kilang diverifikasi terhadap kenyataan, bukan literatur?" | S17, B200 L4: yes against two published results (COP -0,01%, J&S -0,92%); no plant data, which S33 admits as "masih terbuka". Answerable. |

---

Open points I could not settle from the files: (1) whether 17 Dec falls in EL4090 week 16 of the guide's calendar (no mapping given); (2) whether the 38 person-weeks counted in B300 L7 means person-weeks of effort per person or total (the Gantt shows parallel tasks of two people); (3) whether B100's literature survey supports WP4 (infrequently encountered issues). Quote or number nothing about WP4 until (3) is checked.
