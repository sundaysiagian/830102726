# Audit PPA04: EL4090 W4 "From Prototype to Product: Cost Planning & Business Model Foundations"

## 1. Header
- Source id: PPA04. Course slides (EdUnex) `/home/claude/830102726/course/ppa/ppa-04_financialaspects.pdf` (27 slides, Mar-26) plus lecture transcription `.../Markdown transcription/4.md`.
- Read: the transcription in full (it is a page-by-page text of all 27 slides, including formulas, tables and diagram labels). PDF pages 1-10 looked at as images (title, proposal map, cost categories, direct/indirect, BOM method, BOM table, ABC table). PDF pages 11-27 (BEP, NPV, CVCA, B2B/B2C) read via the transcription only, not as images. Not read: nothing else. The transcription is a slide transcript, not a recording of the lecturer's speech, so verbal remarks are not available.
- Deliverables read: B200-002 (text), B300-001 (text, incl. L4-L7), slides.md (37 slides + notes), B100 rev. 2 (§1.1, §2.1.3.1, §2.3.1-2.3.3). I did not re-look at the PDF page renderings of B200/B300 tables; arithmetic is checked on the text.
- Important framing: the PPA04 deck sits under "Project Proposal -> Market Planning" (slide 2 of the deck). It is the B100 content (cost estimation, financial analysis, business model). B100 rev. 2 already answers it (§2.3.1 cost estimate with NRE Rp37,41 juta and unit cost Rp5,082 juta, §2.3.2 NPV/payback/break-even, §2.3.3 CVCA/B2B). The deck does not say what B200/B300 must repeat. So the requirements below are split: those that clearly apply to the BOM/budget in B300 (execution costs) versus those that are only B100-level and need consistency, not repetition.

## 2. Requirements from the source
Deck slide numbers (not document pages).

| # | Slide | Requirement | Level |
|---|---|---|---|
| R1 | 3 | Move from "how does it work" to "how can it be sustained/sold": cost estimation, financial analysis (pricing), business model/market viability | RECOMMENDED for B200/B300; REQUIRED at B100 (done) |
| R2 | 5 | Separate NRE/development cost (fixed, one-time: R&D, software, prototypes) from product cost/COGS (variable, per unit: BOM, assembly labour, packaging) | REQUIRED (the slide frames it as the way to categorise costs) |
| R3 | 6 | Classify direct vs indirect (overhead) cost; selling-price build-up (prime, factory, manufacturing, total cost, profit), refer Dieter & Schmidt ch. 16 | RECOMMENDED |
| R4 | 7 | Execution costs of a capstone: BOM components, installation (travel, mounting, calibration), activity-based labour (e.g. 5 h soldering at a rate), overhead share (lab rent, electricity, admin), each labelled direct/variable or indirect/fixed | REQUIRED as a cost list; labelling RECOMMENDED |
| R5 | 8 | Name the estimating method (bottom-up most accurate for capstone; analogous; parametric) | RECOMMENDED |
| R6 | 8 | "What if" scenarios (primary sensor price doubles, shipping 4 weeks instead of 1) and mitigation (alternative components, stockpile long-lead items) | RECOMMENDED |
| R7 | 8-9 | BOM is the "source of truth", spreadsheet form; columns: category, item, specification/model, source/supplier, qty, unit price, total, lead time; subtotal, contingency (example 15%), total | RECOMMENDED (format shown as example); BOM itself REQUIRED |
| R8 | 10 | Activity-based costing: activity, cost driver, unit cost, total (e.g. hardware prototyping 10 h at Rp100k/h) | RECOMMENDED |
| R9 | 12 | Unit COGS = BOM + ABC labour + installation; gross profit = price - COGS; gross margin; price must consider market/competitor price and willingness to pay; justify that price reflects value to the stakeholder | RECOMMENDED (B100 level) |
| R10 | 13-14 | Break-even: BEP units = (NRE + fixed overhead)/(price - COGS), worked example | RECOMMENDED (B100 level) |
| R11 | 15-16 | NPV with discount rate tied to BI-rate, worked example | RECOMMENDED (B100 level) |
| R12 | 18-25 | CVCA 5 steps: business model, stakeholders, relationships, flows ($, information, product, service), critical customers; output must feed the problem statement; "your user is not always your customer" | REQUIRED at B100 (done, Table 12) |
| R13 | 26 | State sales model B2B or B2C | RECOMMENDED (B100 states B2B service) |
| R14 | 12 (justification) | The numbers are justified: is the price competitive, does it reflect the value provided to the stakeholder | RECOMMENDED |
| R15 | 9 and 10 (internal consistency, implied) | Totals must add up (the deck's own ABC table has an error: "Rp. 60 (3 visits)" should be Rp900k; do not copy that pattern) | n/a, check |

## 3. Compliance matrix

| R# | Where it should be (B200 / B300 / slides) | Status | Evidence |
|---|---|---|---|
| R1 | B200: no cost-benefit section; B300 L5 + §1.1; slides 6, 32, 33 | PARTLY | B200 §1.1 says each MW saved means less fuel and CO2; B200 L2 prices it (130,59 USD/jam per MW). Nothing converts it to a value per year or to the owner's benefit, and nothing recalls the B100 break-even (36,38 MWh/tahun). |
| R2 | B300 L5 / slide 32 | PARTLY | L5 is a prototype cash list only. The Rp37,41 juta NRE (640 jam x Rp50.000 + Rp4,00 juta shadow value of owned equipment + Rp0,30 juta) of B100 Tabel 9 text is not carried or referred to. The words NRE, COGS, product cost do not occur in B200, B300 or slides. |
| R3 | none | MISSING | Acceptable at B300 (B100 §2.3.1 separates kas, NRE, unit cost). |
| R4 | B300 L5 | PARTLY | BOM components, shipping, solder, enclosure present. No labour/ABC, no overhead, no installation. B300 §4 gives 38 orang-minggu (L7) but no cost. |
| R5 | B300 L5 | MISSING | Method not named. Prices are catalogue prices (bottom-up) but "Komponen pasif dan konektor 1 paket Rp150.000" and "Solder dan perakitan 1 paket" are lump sums, enclosure/shipping/contingency are "alokasi tim". |
| R6 | B300 L5 / L6 | PARTLY | Spare ESP32 (Rp81.500) and a Rp200.000 contingency act as mitigation, but there is no what-if (PCB price, shipping time) and no statement that the spare ESP32 is the cross-reference for a long-lead item. |
| R7 | B300 L5, slide 32 | PARTLY | Has item, brand/type, qty, price, supplier, total, remaining cash. Missing: lead time, unit price vs line total distinction, access date per line, subtotal row (Rp1.112.200 appears only in the speaker note of slide 32), percent contingency in the table. |
| R8 | none | MISSING | No labour rate/hours anywhere in B200/B300/slides (only B100). |
| R9 | none | MISSING (B100 only gave unit cost Rp5,082 juta, no price) | OK to leave out of B200/B300. |
| R10 | none | MISSING in B200/B300; B100 has it as NPV break-even 36,38 MWh/tahun | The B100 number is not re-tested against the new model (see issue M2). |
| R11 | none | MISSING in B200/B300; B100 Tabel 11 has NPV 10%, 5 years | Deck example uses 4,75% BI-rate and 3 years; B100 uses 10% and 5 years (B100 choice is a legitimate sensitivity, but not tied to BI-rate). Not a B200/B300 matter. |
| R12 | B200 §1.1/§2.1 (user), slide 3 | MET at B100 | B100 Tabel 12 has stakeholders. B200/B300 refer to operator and engineer in SP4. Fine. |
| R13 | none | MET at B100 (B2B jasa), absent in B200/B300; acceptable. |
| R14 | slides 6, 9, 33 | PARTLY | "Justification" of value is the weakest point: losses are given against J_opt (never reachable) and not against the status quo (see M1). |
| R15 | L5 sum | MET | Rp81.500+31.000+360.000+150.000+89.700+100.000+150.000+150.000 = Rp1.112.200; +Rp200.000 = Rp1.312.200; remaining Rp1.500.000-1.312.200 = Rp187.800. PCB 3 x 100 cm2 x Rp1.200 = Rp360.000. Contingency 200.000/1.112.200 = 17,98% (stated "approx 18%"), correct. |

## 4. Issues

No CRITICAL issue found: the cost table adds up, the cash limit is respected, and the economic numbers recompute. Reasons for MAJOR below are consistency and defensibility, not arithmetic.

### CRITICAL
None.

### MAJOR

**M1. The economic benefit is stated only as a gap to J_opt, never against what the plant does today; no annual value or value to the owner.** Where: B200 §2.1 (Biaya operasi dan kerugian), SP1 target and Alasan, L2, L4; B300 L4; slides 6, 8, 9, 17, 33. Source: PPA04 slides 3, 12 ("Does it reflect the value provided to the stakeholder?"), 18-19 (value flow, who pays and for what). A supervisor will ask "so how much does the owner save?". J_opt is a bound that no controller reaches. The saving of the product is J(baseline) - J(with product); the documents contain the baseline numbers but do not say so: fixed single structure vs per-region H_r (B300 Tabel 4: 2,16 vs 18,85 USD/jam at E1, 0,18 vs 6,19 at E2), design composition vs held x*(0) (B200 SP1: 122,2-190,0 vs 2,0-25,2 USD/jam), and J_opt vs combined composition optimum (-163,25 USD/jam). Also L_BO (up to 147,9 USD/jam) is the same order as the composition gain (163,25 USD/jam), which a reviewer can read as "the safety margin eats the benefit". Fix: add a short para to B200 §2.1 or L2 (and one line on slide 6 or 33), e.g.:
"Nilai bagi pemilik. Selisih terhadap J_opt adalah batas bawah yang tidak dapat dicapai, bukan penghematan. Penghematan produk adalah selisih terhadap operasi tanpa produk: struktur tetap tanpa pemilihan daerah (rugi 18,85 USD/jam pada E1) dan komposisi desain (122,2–190,0 USD/jam). Pada 8.760 jam/tahun [ASUMSI: operasi kontinu], 1 USD/jam = 8.760 USD/tahun; 163,25 USD/jam setara kira-kira 1,43 juta USD/tahun."
(163,25 x 8.760 = 1.430.070; check the operating-hours assumption with the industrial supervisor.) Also state in one sentence that L_BO is the price of keeping limits under measurement error and is not removed by the product.

**M2. Break-even in B100 uses a different energy basis from B200/B300 and is not reconciled.** Where: B100 §2.3.2 (p = Rp1 juta/MWh, 10,896 MW reference, 36,38 MWh/tahun break-even, 0,038% of 95.449 MWh) vs B200 L2 (130,59 USD/jam per MW shaft = USD 130,59/MWh; 139,52 MW at Hammerfest scale). B100 reference size is the 1 kmol/s Jensen-Skogestad cycle; B200 is the Hammerfest scale. At an exchange rate that neither document gives, USD 130,59/MWh is about Rp2 juta/MWh (e.g. 16.000 Rp/USD gives Rp2,09 juta; assumption), about twice the B100 price, so the B100 break-even would halve to about 17 MWh/tahun. Also 36,38 MWh/tahun is 0,003% of 139,52 MW x 8.760 h = 1.222.195 MWh (0,038% was relative to the small cycle). Source: PPA04 slides 13-16 (BEP and NPV must be consistent with the unit cost and price used). Fix: add to B200 L2 or B300 L5 a 2-3 line note "Pembanding B100": which price is used, the exchange rate [ASUMSI], and that the B100 break-even remains far below the modelled saving. If no change is wanted, at least add the exchange rate and state "harga energi B100 (Rp1 juta/MWh) adalah ilustrasi investasi; J pada B200 memakai harga bahan bakar dan CO2".

**M3. Gas price 9 USD/MMBtu is neither sourced nor marked [ASUMSI]; CO2 price 86,69 EUR/t and HHV factor 1,109 have no reference.** Where: B200 L2 (J formula); slide 6 speaker note and Sumber line ([3],[26],[27],[31]). House rule: every number sourced or [ASUMSI]. Only ηm is tagged; the CO2 price is tagged "[ASUMSI skenario]" but with no origin (EU ETS? Norwegian tax?). All USD/jam figures in the documents scale with these three numbers (130,59 = (9 + 0,05306 x 95,36) x 9,289 MMBtu per MW). Verified: (9+5,0600) x 9,289 = 130,6; 139,52 MW -> 18.219,9 USD/jam; fuel 11.663 + CO2 6.557 = 18.220. Fix: append to L2 "harga gas 9 USD/MMBtu [ASUMSI: harga pasar acuan, belum bersumber]" or add the real reference, add the source of 86,69 EUR/t and of 1,109 (HHV/LHV), and add the sensitivity sentence "Persen kerugian tidak bergantung pada harga; hanya USD/jam yang berskala dengan harga." (true because J is proportional to shaft power at fixed production, so percent targets are price-independent; this makes the SP1 targets robust and is worth saying).

**M4. B300 L5 cash (Rp1.312.200) differs from B100 (Rp1,11 juta) with no reconciliation on the document or slide.** Where: B300 §1.1, L5; slide 32; B100 Tabel 9. The difference is exactly Rp202.200 = spare ESP32 81.500 + OLED 31.000 + logic analyser 89.700 (B100 total 1.110.000 + 202.200 = 1.312.200 verified). Supervisors who saw Rp1,11 juta in B100 and the Monev will ask why it rose. Slide 5 ("Yang berubah sejak Monev") lists everything except the budget. Fix: add one row to slide 5 and one sentence to L5: "Kas naik dari Rp1.110.000 (B100) menjadi Rp1.312.200 karena penambahan ESP32 cadangan, layar OLED, dan penganalisis logika (Rp202.200); sisa tetap Rp187.800 dari batas Rp1.500.000."

**M5. Development cost (NRE) and labour are absent after B100; the cost slide shows cash only, so "total cost of the project" is not visible.** Where: B300 L5, slide 32; B100 Tabel 9 text (Rp37,41 juta, 640 jam x Rp50.000). Source: PPA04 slides 5, 7, 10 (NRE vs product cost; ABC labour). B300 L7 plans 38 orang-minggu for EL4091; using B100's 10 jam/minggu this is 380 jam = Rp19,0 juta at Rp50.000/jam (derived here, assumption). Fix: under L5 add "Biaya pengembangan (NRE) EL4091: 38 orang-minggu x 10 jam x Rp50.000 = Rp19,0 juta (nilai bayangan, tidak dibelanjakan) [ASUMSI: 10 jam/minggu, tarif B100]; perangkat milik tim Rp4,00 juta (B100). Kas yang dibelanjakan tetap Rp1.312.200." Keep it as a note so the cash limit message stays clear. If the team prefers not to add, state explicitly "NRE dan biaya satuan tetap seperti B100 Tabel 9-10".

**M6. Cost table lacks BOM fields the course shows and is partly lump-sum, so it cannot be audited line by line.** Where: B300 L5 / slide 32. Source: PPA04 slides 8-9 (bottom-up, specification, supplier, unit price, lead time, contingency %). Gaps: (a) column "Harga (Rp)" mixes unit and line total (PCB: Jml 3, Rp360.000 is the line total, unit Rp120.000); (b) no lead time (PCB print and shipping are on the critical path to HIL at week 22: no ordering activity in the L7 network); (c) "Komponen pasif dan konektor 1 paket Rp150.000" and "Solder dan perakitan 1 paket Rp150.000" are lumps, same as B100 where the text calls them "batas belanja ... bukan daftar komponen final". Fix: rename the column "Total (Rp)", add "Harga satuan" and "Waktu tunggu" for PCB, display, logic analyser, ESP32 spare; add a subtotal row "Subtotal Rp1.112.200"; for the two lump rows add a one-line itemisation or the label "[ASUMSI: batas belanja]". Add to B300 §4 one sentence: "Pemesanan PCB dilakukan sebelum minggu 17 agar papan tiba sebelum aktivitas D."

### MINOR

**m1.** B300 L4: the LR motor row gives λe = 5,4 USD/jam, but 32,7 per MW x 0,16 MW = 5,23. The total 131,8 uses 5,4. (With 5,23 the sum is 131,6.) The other rows recompute correctly (242,1 x 0,4 = 96,8; 218,3 x 0,024 = 5,24; 27,9 x 0,5 = 13,95, etc.). Likely rounding of λ or e (0,5% of 32 MW = 0,16). Fix: state λ with 3 digits (33,8 per MW) or change 5,4 to 5,2 and the sum to 131,6/0,72%; keep 131,8 only if the λ is corrected. Also slide 30.

**m2.** Contingency 18% in L5 vs the 15% sample in PPA04 slide 9 and 10% in B100 Tabel 10. Not an error; add one phrase "dibulatkan Rp200.000; setara 18%" and the reason (largest uncertainty is shipping and PCB re-spin). The Rp200.000 is carried over from B100 (then 22% of Rp910.000).

**m3.** Mixed currencies: BOM in Rp, benefit in USD/jam with no exchange rate anywhere in B200/B300/slides. Add the rate with date [ASUMSI] once (B200 L2) and use it only where a Rp comparison is made.

**m4.** B300 L5 lists owned equipment (ESP32, Jetson, laptop) as "milik tim" without value. PPA04 does not require it, but B100 valued it at Rp4,00 juta as NRE. Add the same figure in a note (same fix as M5).

**m5.** B300 L5 source of the display price [23] and others: slide 32 "harga katalog daring per tanggal akses" but the table has no date column; B300 references show access dates (29 Okt. / 15 Des. 2026). Fine; add "Diakses" or note "tanggal akses pada daftar pustaka".

**m6.** B200 1.1 states "setiap megawatt yang dihemat ... berarti bahan bakar dan emisi CO2 yang berkurang" without a number; add "130,59 USD/jam per MW, 0,49 t CO2/jam per MW" (6.556,90/95,36 = 68,76 t at 139,52 MW -> 0,493 t/MW; check: 0,05306 x 9,289 = 0,4929 t/h per MW). Derived here, not stated in the documents.

## 5. Do not change
- The cost table total (Rp1.312.200), the 18% note, remaining Rp187.800 and PCB computation: correct.
- J formula and numbers: 130,59 USD/jam per MW; J_opt 18.219,95 = 11.663,05 + 6.556,90; 68,8 t/jam; -163,25 USD/jam and -0,90%; L_BO 147,9/0,81%, 281,4/1,54%, 537,2/2,95%; 269,1/1,48%; 417,2/2,29%; 432,4/2,37%; the "0,1% = one-twentieth", "0,2% = one-tenth" and "0,5 USD/jam < 4,76/9" statements: all recompute.
- Defining the economic criterion in USD/jam with fuel and CO2 separated (slide 6): clear and defensible. Keep it and add the baseline (M1) rather than replace it.
- Stating that percent targets equal percent energy per tonne LNG (B200 §2.1, slide 6 note): keep; add the price-independence remark (M3).
- The spare ESP32 and "perangkat milik tim tidak menambah kas" principle: good risk mitigation and consistent with PPA04 slide 8 (alternatives, spares).
- B2B service and stakeholder analysis stay in B100; do not copy the whole CVCA into B200/B300.
- Do not reuse the PPA04 deck's example numbers (BOM of an acoustic node, 36 units BEP): they are examples of another project and the deck's ABC table has an arithmetic slip.

## 6. Questions a supervisor could ask (from slides) and whether answered

| Question | Answered? |
|---|---|
| "How much money does this save per year?" (slides 6, 8, 9, 17) | NO. Only USD/jam vs J_opt. Fix via M1. |
| "Savings against what: current plant operation?" | NO. Baseline numbers exist (slide 28 row 1, slide 9 table) but are not framed as the saving. |
| "The composition gain is 163 USD/jam but back-off costs up to 148 USD/jam; is the net positive?" | NOT ANSWERED. They are different layers (L_BO is a cost on top of J_opt in both cases), so the gain is not netted; say so in one line. |
| "Where does 9 USD/MMBtu and 86,69 EUR/t come from? What if prices change?" (slide 6 note) | NO. Sensitivity is trivial for percent targets, but not said (M3). |
| "B100 said Rp1,11 juta, now Rp1,31 juta; why?" (slide 32) | NO (M4). |
| "What is the total project cost including your time?" | NO on the slides; B100 only (M5). |
| "What if the PCB or the Jetson lead time slips?" | PARTLY: float and spare exist (slides 31, 34 FMEA), no cost/lead-time statement (M6). |
| "Does the B100 break-even still hold on the Hammerfest-scale model?" | NO (M2). |
| "Why 18% contingency?" | Answered only numerically in the note (m2). |
| "Is the Rp1,5 juta limit respected?" | YES: slide 32, Rp187.800 remaining. |
