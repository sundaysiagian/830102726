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

Magazine articles (publisher copyright): not in this public repo. Copies on Bennaya's PC in
`W15\Sources\`; open from the link.

| Copy in W15\Sources | Document | Supports | Page of the copy |
|---|---|---|---|
| ogj-2007-statoil-snohvit-lng-operations-special-report.pdf | Mosbergvik, "Statoil to begin Snøhvit LNG operations by yearend 2007", Oil & Gas Journal, 9 Apr 2007, https://www.ogj.com/general-interest/hse/article/17228683 | S9: 127,000 kW and 234 kWh/t; seawater 5 °C from 80 m; expansion turbine; air separation unit | 9; 13; 16 |
| ogj-snohvit-compressors-ready-to-go-finally.pdf | "Snøhvit compressors ready to go—finally", Oil & Gas Journal, https://www.ogj.com/pipelines-transportation/lng/article/17232160 | 65 MW compressor drives | 5 |
| offshore-magazine-snohvit-gas-supply-routes.pdf | "Gas supply routes to determine future phases of Snøhvit development", Offshore Magazine, https://www.offshore-mag.com/home/article/16760328 | S10: ethane and propane stripped on site | 3 |
| siemens-energy-2020-all-electric-lng-arctic.pdf | "All-electric LNG maximizes process control in the Arctic", Gas Processing & LNG, Mar/Apr 2020 (reprint hosted by Siemens Energy, link S15) | S15: drives 2 × 65 MW + 32 MW, 16 MW nitrogen removal | 1 |
| sate-2007-simulating-snohvit-compressors-lng-industry.pdf | SATE, "Simulating Snøhvit compressors", LNG Industry, Autumn 2007, https://sate-italy.com/new/wp-content/uploads/2023/04/Paper_30_LNGInd_2007_Aut_SATE_copyright_paid.pdf | Table 1: driver rating 65 / 32 / 65 "MWe", inlet volume flows; text: 65 MW precooling, 32 MW liquefaction, 65 MW subcooling trains | 1–2 |
| saxena-2003-dry-gas-seals-hydrocarbon-processing.pdf | Saxena, dry gas seals, Hydrocarbon Processing, Nov 2003 (reprint, link S20) | S20: seal leakage rates | 1–4 |

Not retrieved: Bauer (2012), "Mixed Fluid Cascade, Experience and Outlook", AIChE Spring Meeting
(S12; ResearchGate refuses scripted downloads: https://www.researchgate.net/publication/277191472).
The Air Products 2022 reprint link is dead; its claim (N2 below 1 mol % in LNG) is covered by S18.

## Method and software papers (author copies from NTNU and Optimization Online, 16 Dec 2026)
Downloaded from the authors' own pages; the link is the copy that was downloaded. Pages are PDF pages.

| File (papers/) | Document | Supports | Page | Downloaded from |
|---|---|---|---|---|
| alstad-skogestad-hori-2009-measurement-combinations-jpc.pdf | Alstad, Skogestad & Hori (2009), Optimal measurement combinations as controlled variables, J. Process Control 19, 138–148 | Exact local method: loss variables and worst-case loss; optimal H (Theorem 1), extended nullspace (Theorem 2). Used for the SOC ranking in the loop studies | 4 (loss), 5 (Theorem 1), 6 (Theorem 2) | https://skoge.folk.ntnu.no/publications/2009/alstad_extended_nullspace_jpc/JJPC852.pdf |
| halvorsen-skogestad-morud-alstad-2003-cv-selection-iecr.pdf | Halvorsen, Skogestad, Morud & Alstad (2003), Optimal selection of controlled variables, Ind. Eng. Chem. Res. 42, 3273–3284 | Origin of the exact local method; loss as a quadratic form in J_uu | 4–7 | https://skoge.folk.ntnu.no/publications/2003/self2/ie020833t.pdf |
| alstad-skogestad-2007-null-space-iecr.pdf | Alstad & Skogestad (2007), Null space method for selecting optimal measurement combinations as controlled variables, IECR 46, 846–853 | Null space method (zero loss for disturbances when noise is zero) | 3 (Theorem 1) | https://skoge.folk.ntnu.no/publications/2007/alstad_iecr_nullspace/ |
| jacobsen-skogestad-2011-active-constraint-regions-iecr.pdf | Jacobsen & Skogestad (2011), Active constraint regions for optimal operation of chemical processes, IECR 50 | Active-constraint regions; switching of the active set with disturbances | 1–3, 6–7 | https://skoge.folk.ntnu.no/publications/2011/jacobsen_active-constraints-part1/ie2012196.pdf |
| skogestad-2004-control-structure-design-cce.pdf | Skogestad (2004), Control structure design for complete chemical plants, Comput. Chem. Eng. 28, 219–234 | Plantwide procedure (top-down steps, active constraints first, self-optimizing CVs) | 4–5 | https://skoge.folk.ntnu.no/publications/2004/control_structure_design_cce/cce04_skogestad.pdf |
| skogestad-2003-simc-pid-tuning-jpc.pdf | Skogestad (2003), Simple analytic rules for model reduction and PID controller tuning, J. Process Control 13, 291–309 | SIMC rules used for the PI tuning (τc = θ); comparison with Ziegler–Nichols | 5–6 (Table 1), 11 | https://skoge.folk.ntnu.no/publications/2003/tuningPID/finalpaper.pdf |
| skogestad-2003-simc-pid-tuning-correction.pdf | Erratum to the SIMC paper, J. Process Control 14 (2004) 465 | Correction to the paper above | 1 | https://skoge.folk.ntnu.no/publications/2003/tuningPID/correction.pdf |
| jensen-skogestad-2007-refrigeration-part1-cce.pdf | Jensen & Skogestad (2007), Optimal operation of simple refrigeration cycles, Part I: Degrees of freedom and optimality of sub-cooling, CCE 31, 712–721 | Operational degrees of freedom of a refrigeration cycle; active charge | 1–3 | https://skoge.folk.ntnu.no/publications/2007/jensen_refrig-oper-part1_cce/jensen1-cce.pdf |
| jensen-skogestad-2007-refrigeration-part2-cce.pdf | Jensen & Skogestad (2007), Part II: Selection of controlled variables, CCE 31, 1590–1601 | CV selection in refrigeration cycles; superheat control | 1–6 | https://skoge.folk.ntnu.no/publications/2007/jensen_refrig-oper-part2_cce/jensen_cycle2.pdf |
| dirza-skogestad-2024-primal-dual-override-jpc.pdf | Dirza & Skogestad (2024), Primal–dual feedback-optimizing control with override for real-time optimization, J. Process Control 138, 103208 | Feedback-optimizing control with override for constraint switching (Method page) | 1–4 | https://skoge.folk.ntnu.no/publications/2024/dirza-primal-dual-with-override-JPC-2024/dirza-JPC-2024.pdf |
| dirza-2024-soc-recirculated-gas-lift-adchem.pdf | Dirza, Altamiranda & Skogestad (2024), Self-optimizing control for recirculated gas lifted subsea oil well production, ADCHEM 2024 | SOC applied to an industrial production system | 1–6 | https://skoge.folk.ntnu.no/publications/2024/dirza-SOC_gaslift-adchem2024/ |
| waechter-biegler-2006-ipopt-preprint.pdf | Wächter & Biegler, On the implementation of an interior-point filter line-search algorithm for large-scale nonlinear programming (preprint, March 2004; published in Math. Program. 106, 25–57, 2006) | IPOPT: barrier method with filter line search, the NLP solver of model v10 | 1–9 | https://optimization-online.org/wp-content/uploads/2004/03/836.pdf |
| andersson-2019-casadi-preprint.pdf | Andersson, Gillis, Horn, Rawlings & Diehl, CasADi – A software framework for nonlinear optimization and optimal control (preprint; published in Math. Program. Comput. 11, 1–36, 2019) | CasADi: symbolic modelling and the IPOPT interface used by model v10 | 19, 21–22 | https://optimization-online.org/wp-content/uploads/2018/01/6420.pdf |

Standard (copy in W15\Sources, not in this public repo): IS/IEC 60034-1:2004 (identical to IEC 60034-1:2004), Rotating
electrical machines, Part 1: Rating and performance, published by Public.Resource.Org,
https://law.resource.org/pub/in/bis/S05/is.iec.60034.1.2004.pdf. Clause 5.5.3 (Motors), PDF page 27: "The rated output is the
mechanical power available at the shaft". Used for the reading of the 32 MW LR motor rating (assumption A15).

Not held (publisher copyright, no author copy found): Peng & Robinson (1976), Ind. Eng. Chem. Fundam. 15, 59–64
(the equation of state is also given in every thermodynamics textbook indexed in `course/textbooks/`); Darby et al. (2011),
J. Process Control 21 (RTO overview).

- jensen-2003-thesis.md — Jensen (2003) NTNU MSc with Statoil: Hammerfest precooling stream table, PR 65/35 wt%, 8.7/3.3 bar.
