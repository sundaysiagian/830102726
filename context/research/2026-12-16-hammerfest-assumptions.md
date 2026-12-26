# Open assumptions settled from public sources (16 Dec 2026, cluster A)

Deep-research report (claude.ai research task, 16 Dec 06:05 WIB) plus web searches in the same session.
Pak Risvan is not available before 14:00 WIB; Bennaya asked for the most defensible values, not for questions.
Rule: the model basis stays Statoil design data (Jensen 2003). Public as-operated facts are used to validate,
or as sensitivity cases, and every deviation is listed (D-numbers as in the plant map).

Status: **K** = Hammerfest-specific, confirmed in a public document; **M** = MFC/Linde-Statoil generic;
**I** = industry-generic; **Inf** = inference from the above.

| # | Item | Decision for the model | Status | Main sources (S-ids below) |
|---|---|---|---|---|
| A1 | FF-3 "from System 27" | Base case: zero flow (v10, D7); both readings give the same base point. Two readings kept: (i) Pak Risvan 28 Nov: System 27 = nitrogen removal, stream = liquefied product without N2 (composition effect computed in komposisi-refrigeran.pdf); (ii) public sources: System 27 = "Gassbehandling" (gas treatment); the stream entering the PR LP vapour header is most consistent with PR returning from System 26/27 users (line 24), PR composition, no composition effect. Confirm at 14:00. | K (system list, second-hand) / Inf | S1, S2, S3, Jensen 2003 Table E.5 |
| A2 | Line 24 (PR to HX 26-/27-) | Closed PR service loop, about 132 t/h (8.2 % of PR liquid, Jensen 2003 E.5 imbalance), outside the System 25 optimisation boundary (as in Jensen & Skogestad). Not in v10. Sensitivity in the PR loop study: extra LP-stage load. | Inf | Jensen 2003 Table E.5, S1 |
| A3 | Refrigerant losses / outlets | Steady state: losses = 0 (closed loops). Whole-plant cold vent + diffuse 2024: 164.64 t/y CH4 and 22.92 t/y nmVOC (about 21 kg/h), far below loop circulation (about 10^3 t/h); seal gas recirculated and recovered at Melkøya (M-650 Table 4, plant A = Melkøya by its CO2 reinjection). Composition correction in practice: vent valves (vapour, light-rich) and drain valves (liquid, heavy-rich). | K (emissions) / I (valves) | S4, S5, S6, S7, S8 |
| A4 | Make-up supply | Ethane and propane produced on site (System 26: ethane, propane, LPG, condensate); ethane is not sold, so its use for refrigerant make-up is the plausible reading; N2 from the on-site air separation unit. Composition is therefore movable in every direction inside each loop's components: the composition optimum (−112.1 USD/h, komposisi-refrigeran.pdf) is reachable by component make-up plus vent/drain. FF-1/FF-2 (NG) add C1 and a little N2. | K (C2/C3, ASU) / Inf (make-up use) / I (practice) | S1, S9, S10, S6, S7, S8 |
| A5 | SR liquid expander (D5) | Exists: SR liquid about 43 barg and −151 °C let down to receiver 25-VD-114 at about 3.1 barg via turbine 25-CT-101 with generator, or via valve 25-PV-1282B (Havtil 2023). v10 has the valve only. Sensitivity in the SR loop study with η_is = 0.85 (range 0.81–0.89). LNG expansion turbine after subcooling/NRU also exists (outside System 25 model). | K (existence) / I (η) | S2, S9 |
| A6 | SR composition as operated | Havtil 2023: SR about 53 % C1, 35 % C2, 11 % N2, against the design basis 64.88/27.69/7.43 (Jensen 2003). Kept as a validation case: J* evaluated at the as-operated SR. Check: PR flash of the as-operated SR from 43 barg, -151 C to 4.1 bara gives -156.7 to -156.8 C (expander), against -157 C reported at receiver 25-VD-114; design composition 3-5 K warmer (`model/v10/results/loop_sr_opcheck.json`). | K | S2 (pp. 3, 9, 10, 11, 14, 25) |
| A7 | SR low pressure | As operated: receiver about 3.1 barg (4.1 bara); v10 optimum 2.15 bar (bound 2 bar, Jensen & Skogestad). Sensitivity: sr.Pl ≥ 4.1 bara. | K / M | S2, S11 |
| A8 | Compressor efficiency | Keep η_s = 0.82 [ASUMSI]: v10 gives 223 kWh/t against 234 kWh/t design (OGJ 2007) and 243 kWh/t measured in the August 2011 performance test (Bauer 2012, 5.4 % below guarantee). η_s = 0.90 (Jensen & Skogestad) gives 127.1 MW, the OGJ design power, but at the Jensen 2003 feed (627 t/h) its specific energy (203 kWh/t) is far below both plant values. | K (power, SEC) / M (0.90) | S9, S12, S11 |
| A9 | Seawater | Intake 5 °C from 80 m depth (OGJ 2007); discharge about 8 °C warmer; 36,000 m3/h at full operation (government impact study), maximum 51,000 m3/h (Equinor reporting). v10 minimum seawater 27,693 m3/h at the 15 °C limit: same order. | K | S9, S13, S14 |
| A10 | Motors | 2 × 65 MW + 32 MW for refrigeration plus 16 MW for N2 removal (Siemens 2020): v10 limits 65/32/65 MWe confirmed; the 16 MW drive is outside System 25. | K | S15 |
| A11 | PR liquid path (D1, D2) | Linde/Statoil patent: PR condensate subcooled in the precooler (−35 to −50 °C); MP and LP levels fed in parallel by side-draws at two temperature levels, not in series. Consistent with v10 (keep D1 and D2 as in v10). | M | S16 |
| A12 | ΔTmin | Not public. v10 floor 2 K; industry 2–3 K. Sensitivity 1–5 K where an exchanger is pinched. | I | — |
| A13 | N2 in LNG after NRU | 0.64 mol % (Snøhvit energy/exergy model, feed 2.40 %); specification ≤ 1 mol %. Taking 0 in the System 27 composition changes the FF-3 results by well under 1 %. | K (model) / M (spec) | S17, S18 |
| A15 | Reading of the motor ratings (2 x 65 + 32 MW) | Shaft power (Bennaya, 16 Dec): Siemens 2020 (motor supplier) writes motors "with an output of 65 MW" and IEC 60034-1 clause 5.5.3 defines a motor's rated output as mechanical power at the shaft. Conflict: SATE 2007 (LNG Industry, Snøhvit compressor dynamic study) Table 1 labels them "Driver rating (MWe)". Electrical reading (v10 before 16 Dec) raises J* by about 32-35 USD/h. Confirm with Pak Risvan. | K (ratings) / conflicting labels | S15; SATE 2007; IS/IEC 60034-1:2004 |
| A14 | Superheat, pressure bounds | Superheat ≥ 10 K; 2 ≤ P ≤ 60 bar (Jensen & Skogestad 2006); SR discharge 35–60 bar (patent). Kept. | M | S11, S16 |

## Sources (files in `papers/`, magazine copies in W15\\Sources; pages in context/papers/README.md)

| Id | Document | URL | Used for |
|---|---|---|---|
| S1 | Bellona, preliminary investigation report Hammerfest LNG turbine fire 28.09.2020 (reproduces Equinor system list), 18 Nov 2020 | https://network.bellona.org/content/uploads/sites/2/2020/11/Granskningsrapport-Equinor-Hammerfest-LNG-18.11.pdf | system numbers 24–27 |
| S2 | Havtil (Petroleum Safety Authority Norway), investigation report 2023_809, gas leak Hammerfest LNG 31 May 2023 | https://www.havtil.no/contentassets/dea5a0c400cd4167970b1a4371142307/2023_809-rapport-gransking-equinor-hammerfest-lng-gasslekkasje_skjult-innhold.pdf | SR composition, SR expander 25-CT-101, receiver pressure, leak 9,278 kg |
| S3 | Havtil, investigation report 2020_1862 (English) | https://www.havtil.no/contentassets/3391c6686b2b4265abe8585294151335/2020_1862_rapport-equinor-hammerfest-lng-gransking-eng.pdf | system 81, plant description |
| S4 | Equinor, Årsrapport 2024 til Miljødirektoratet, Hammerfest LNG | https://www.offshorenorge.no/contentassets/39dda802fe004804bdfd32121e6a7c4b/hammerfest-lng-2024.pdf | cold vent and diffuse emissions, flare |
| S5 | Miljødirektoratet M-650 (2016), cold venting and diffuse emissions onshore | https://www.miljodirektoratet.no/globalassets/publikasjoner/m650/m650.pdf | seal gas recovered |
| S6 | US 10,215,487 B2, method of control of the natural gas liquefaction process | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10215487 | make-up, drain and vent valves |
| S7 | US 12,253,306, determining operating conditions of an LNG plant | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12253306 | make-up and vent valves |
| S8 | US 12,050,057, controlling refrigerant composition in case of gas tube leaks | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12050057 | losses via seals, component make-up |
| S9 | Mosbergvik (Statoil), "Statoil to begin Snøhvit LNG operations by yearend 2007", Oil & Gas Journal, 9 Apr 2007 | https://www.ogj.com/general-interest/hse/article/17228683/special-report-statoil-to-begin-snhvit-lng-operations-by-yearend-2007 | 127 MW, 234 kWh/t, seawater 5 °C, ASU, expansion turbine |
| S10 | Offshore Magazine, gas supply routes for Snøhvit (VP plant quote) | https://www.offshore-mag.com/home/article/16760328/gas-supply-routes-to-determine-future-phases-of-snhvit-development | C2/C3 stripped on site |
| S11 | Jensen & Skogestad 2006, ESCAPE-16/PSE-9 | https://skoge.folk.ntnu.no/publications/2006/jensen_pse06_lng/1455.pdf | η 0.90, superheat, pressure bounds |
| S12 | Bauer (Linde) 2012, "Mixed Fluid Cascade, Experience and Outlook", AIChE Spring Meeting paper 25a | https://www.researchgate.net/publication/277191472_Mixed_Fluid_Cascade_Experience_and_Outlook | 243 kWh/t, 5.4 % below guarantee, NRU 99.99 % N2 |
| S13 | Ministry of Petroleum and Energy, impact assessment Barents Sea South-East, ch. "Andre miljøkonsekvenser" | https://www.regjeringen.no/globalassets/upload/oed/pdf_filer/barentshavet_s/barentshavet/undermapper/17_andre_miljokonsekvenser.pdf | seawater +8 °C, 36,000 m3/h |
| S14 | Equinor, Årsrapport Snøhvit 2024 | https://www.offshorenorge.no/contentassets/39dda802fe004804bdfd32121e6a7c4b/snohvit-2024.pdf | seawater max 51,000 m3/h |
| S15 | Siemens Energy, "All-electric LNG maximizes process control in the Arctic", Gas Processing & LNG, Mar/Apr 2020 | https://assets.siemens-energy.com/dam/85ceb677-afae-4a6b-8644-b082017c915d/GP-Mar-Apr2020-Electric-LNG-Article-pdf_Original%20file.pdf | motors 2 × 65 + 32 + 16 MW |
| S16 | US 6,253,574 B1 (Stockmann, Förg et al., Linde / Statoil), method for liquefying a stream rich in hydrocarbons | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6253574 | PR liquid path, pressure ranges |
| S17 | Rian, Lie & Ertesvåg, energy and exergy analysis of Snøhvit, ECOS 2006 | https://ivarse.folk.ntnu.no/ECOS%202006_rian_lie_ertesvag.pdf | N2 0.64 % in LNG |
| S18 | Linde, LNG technology brochure | https://assets.linde.com/-/media/global/engineering/engineering/home/products-and-services/process-plants/sustainable-hydrocarbon-solutions/biolng-plants/lng-technology.pdf | N2 ≤ 1 % spec |
| S19 | Linde, state-of-the-art nitrogen rejection technology brochure | https://assets.linde.com/-/media/global/engineering/engineering/home/products-and-services/process-plants/sustainable-hydrocarbon-solutions/nitrogen-rejection-units/state-of-art-nitrogen-rejection-technology.pdf | NRU at Hammerfest |
| S20 | Saxena, dry gas seals (Hydrocarbon Processing reprint) | https://www.gl-mach.com/wp-content/uploads/2020/08/HP1103-Saxena-eprint.pdf | seal leakage rates |
| S22 | Equinor, Årsrapport 2023 til Miljødirektoratet, Hammerfest LNG | https://www.offshorenorge.no/contentassets/1307ae1b22794dab9073dfbfeacaa78f/hammerfest-lng-2023.pdf | emissions 2023 |

Notes:
- Every Hammerfest claim above was checked in the downloaded file (pages in context/papers/README.md), except S12 (Bauer 2012, not retrieved: the 243 kWh/t test value rests on the research report).
- Jensen & Skogestad 2006 values were read from a PDF with damaged font encoding; verify against the Elsevier version.
- No public source gives Hammerfest refrigerant inventories, make-up rates, compressor efficiencies or ΔTmin.
