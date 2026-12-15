# Literature index

Priority: papers over the team's own earlier work. The W7–W9 models, Progrep decks and
the scenario-based method were judged flawed by the supervisor and are deliberately
not in this repo.

## Notes written (read these, not the PDFs)
| Note | Papers | Role |
|---|---|---|
| jensen-skogestad-2006-mfc.md | Jensen & Skogestad 2006 (ESCAPE-16) | Base model, DOF (26 MV, 12 active, 13 unconstrained), nominal data |
| skogestad-soc-core.md | Skogestad 2000 JPC, 2000 CCE, 2004 CCE, APC1/APC2/Course 1 slides | Method: SOC procedure steps 1–7, plantwide S1–S7, loss |
| verheyleweghen-jaschke.md | V&J LNG SOC preprint, V&J 2016 DYCOPS, Verheyleweghen 2015 MSc | Closest prior work: SOC on LNG/refrigeration, exact local method |

## Held as PDF, background only (no note yet)
- zhang-2019-ng-liquefaction-review.pdf: Zhang, Meerman, Benders, Faaij (2019),
  Applied Thermal Eng. Quantitative technical and economic review of liquefaction
  processes (large-scale onshore, small-scale, offshore), harmonised to primary energy
  and production cost. Use for process context and benchmarks.
- ieaghg-2019-07-co2-capture-lng.pdf: IEAGHG Technical Report 2019-07, CO2 capture in
  LNG plants (produced CO2 and combustion CO2 from power generation and refrigerant
  compressors). Use for the CO2 term in J.
- linde-lng-technology-brochure.pdf: Linde, "LNG Technology" brochure. Process
  descriptions including MFC. Industrial source, not peer-reviewed.

- jensen-skogestad-2009-dof-iecr.pdf: Jensen & Skogestad (2009), IECR 48, 6652–6659,
  steady-state operational DOF of refrigeration cycles: composition DOFs (NC−1 per cycle), active
  charge, and why composition is in practice "changed on a longer time scale by utilizing the makeup
  system". **Primary source for composition as the slow layer.** Note to write.
- jensen-2008-phd-optimal-operation-refrigeration-cycles.pdf: Jensen (2008), NTNU PhD thesis,
  190 pp.: MFC and PRICO operation studies, composition held constant in operation. Note to write.
- linde-coil-wound-heat-exchangers-brochure.pdf, linde-plate-fin-heat-exchangers-brochure.pdf:
  Linde vendor brochures (SWHE / coil-wound for LCHX and SCHX; plate-fin for NG and refrigerant
  precoolers). Industrial source, for equipment descriptions and typical ranges.

Research note (web, 15 Dec 2026, composition / make-up practice / Hammerfest facts / EOS):
`context/research/2026-12-15-composition-research.md`.

## Hammerfest LNG plant facts (sources of 16 Dec 2026)
Used by `context/research/2026-12-16-hammerfest-assumptions.md` (S-ids there). Page numbers are PDF pages.
Patents are image-only PDFs: open the page, the claim text is in the column shown.

| File (papers/) | Document | Supports | Page |
|---|---|---|---|
| bellona-2020-granskningsrapport-hammerfest-lng.pdf | Equinor investigation report, turbine fire Hammerfest LNG 28.09.2020, as published by Bellona (18 Nov 2020) | S1: system list 24 CO2, 25 cold box / compression / seawater, 26 ethane-propane-LPG-condensate, 27 gas treatment | 18 |
| havtil-2023-809-hammerfest-lng-gasslekkasje.pdf | Havtil, Rapport etter gransking av gasslekkasje på Hammerfest LNG 31.05.2023 (approved 29.02.2024) | S2: SR about 53 % C1, 35 % C2, 11 % N2; expander-generator 25-CT-101 and bypass 25-PV-1282B to receiver 25-VD-114 | 3, 9 (composition); 10, 24–25 (expander, receiver); 27 (9,278 kg released) |
| havtil-2020-1862-hammerfest-lng-investigation-eng.pdf | Havtil, investigation report 2020_1862 (English) | S3: plant description, system 81 | 2, 4–7, 11 |
| equinor-2024-arsrapport-hammerfest-lng.pdf | Equinor, Årsrapport 2024 til Miljødirektoratet, Hammerfest LNG, ch. 7 emissions to air | S4: cold vent + diffuse CH4 164.64 t, nmVOC 22.92 t (2024) | 7 (also 5–6) |
| equinor-2023-arsrapport-hammerfest-lng.pdf | Same, 2023 | S22: cold vent + diffuse 2023 | 6 |
| equinor-2024-arsrapport-snohvit.pdf | Equinor, Årsrapport 2024, Snøhvit, Albatross og Askeladd | S14: seawater maximum 51,000 m3/h | 8 |
| miljodirektoratet-2016-m650-kaldventilering.pdf | Miljødirektoratet M-650 (2016), cold venting and diffuse emissions onshore | S5: Table 4, plant A: "Tetningsgass resirkulert og gjenvunnet" (seal gas recirculated and recovered). Plant A is Melkøya: the only one of the two plants with CO2 reinjection (same table) | 24 (Table 4); 19 (the two plants) |
| oed-barentshavet-so-andre-miljokonsekvenser.pdf | Ministry of Petroleum and Energy, impact assessment Barents Sea south-east, ch. "Andre miljøkonsekvenser" | S13: cooling water 36,000 m3/h, discharge about 8 °C above intake | 31 |
| linde-nitrogen-rejection-technology-brochure.pdf | Linde, state-of-the-art nitrogen rejection technology | S19: NRU at Hammerfest | 4, 6, 13 |
| rian-lie-ertesvag-2006-ecos-snohvit-exergy.pdf | Rian, Lie & Ertesvåg (2006), energy and exergy analysis of Snøhvit, ECOS 2006 (NTNU author copy) | S17: N2 0.64 mol % in LNG, 2.40 % in feed | 4 |
| us6253574-linde-statoil-mfc-patent.pdf | US 6,253,574 B1, Stockmann, Förg et al., Linde AG and Den Norske Stats Oljeselskap: method for liquefying a stream rich in hydrocarbons | S16: PR liquid subcooled to −35 / −50 °C, side draws at two levels | 7, 8, 9 |
| us10215487-sakhalin-mr-liquefaction-control-patent.pdf | US 10,215,487, Sakhalin Energy: method of control of the natural gas liquefaction process | S6: mixed-refrigerant make-up, drain and vent valves | 6 (make-up, drain); 1–2, 5–6, 9 (vent) |
| us12253306-chiyoda-lng-operating-conditions-patent.pdf | US 12,253,306, Chiyoda: determining operating conditions of an LNG plant | S7: make-up and vent of refrigerant components | 13–14, 16 |
| us12050057-shell-refrigerant-composition-leak-patent.pdf | US 12,050,057, Shell: controlling refrigerant composition in case of gas tube leaks | S8: composition control by component make-up; losses through seals | 7, 9–14 |
| us9816754-airproducts-nitrogen-removal-patent.pdf | US 9,816,754, Air Products: integrated nitrogen removal in LNG production with a dedicated reinjection circuit | Background: NRU integration (outside System 25) | 1, 14–21 |
| jensen-skogestad-2006-mfc-escape16.pdf (held before) | Jensen & Skogestad (2006), ESCAPE-16 | S11: η 90 %, superheat ≥ 10 °C, 2 ≤ P ≤ 60 bar (font damaged: read the .ocr.txt or the note) | note jensen-skogestad-2006-mfc.md |
| linde-lng-technology-brochure.pdf (held before) | Linde, LNG technology | S18: N2 in LNG specification | 4, 9 |

Magazine articles (publisher copyright): not in this public repo. Copies on GOY's PC in
`W15\Sources\`; open from the link.

| Copy in W15\Sources | Document | Supports | Page of the copy |
|---|---|---|---|
| ogj-2007-statoil-snohvit-lng-operations-special-report.pdf | Mosbergvik, "Statoil to begin Snøhvit LNG operations by yearend 2007", Oil & Gas Journal, 9 Apr 2007, https://www.ogj.com/general-interest/hse/article/17228683 | S9: 127,000 kW and 234 kWh/t; seawater 5 °C from 80 m; expansion turbine; air separation unit | 9; 13; 16 |
| ogj-snohvit-compressors-ready-to-go-finally.pdf | "Snøhvit compressors ready to go—finally", Oil & Gas Journal, https://www.ogj.com/pipelines-transportation/lng/article/17232160 | 65 MW compressor drives | 5 |
| offshore-magazine-snohvit-gas-supply-routes.pdf | "Gas supply routes to determine future phases of Snøhvit development", Offshore Magazine, https://www.offshore-mag.com/home/article/16760328 | S10: ethane and propane stripped on site | 3 |
| siemens-energy-2020-all-electric-lng-arctic.pdf | "All-electric LNG maximizes process control in the Arctic", Gas Processing & LNG, Mar/Apr 2020 (reprint hosted by Siemens Energy, link S15) | S15: drives 2 × 65 MW + 32 MW, 16 MW nitrogen removal | 1 |
| saxena-2003-dry-gas-seals-hydrocarbon-processing.pdf | Saxena, dry gas seals, Hydrocarbon Processing, Nov 2003 (reprint, link S20) | S20: seal leakage rates | 1–4 |

Not retrieved: Bauer (2012), "Mixed Fluid Cascade, Experience and Outlook", AIChE Spring Meeting
(S12; ResearchGate refuses scripted downloads: https://www.researchgate.net/publication/277191472).
The Air Products 2022 reprint link is dead; its claim (N2 below 1 mol % in LNG) is covered by S18.

## Cited on the site, PDF not held
Jensen & Skogestad 2007, 2009; Skogestad 2004 (plantwide control, CCE 28);
Jacobsen & Skogestad 2011 (IECR, active-constraint regions); Dirza & Skogestad 2024
(primal–dual feedback-optimizing control with override); Alstad (null space / exact
local method); Halvorsen; Darby; IPOPT; CasADi. Full list in build.py `sources`.
Worth getting as PDF: **Jacobsen & Skogestad 2011** and **Dirza & Skogestad 2024**
(both drive the Method page), and **Alstad, Skogestad & Hori 2009** (exact local method).
- jensen-2003-thesis.md — Jensen (2003) NTNU MSc with Statoil: Hammerfest precooling stream table, PR 65/35 wt%, 8.7/3.3 bar.
