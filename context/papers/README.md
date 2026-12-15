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

## Cited on the site, PDF not held
Jensen & Skogestad 2007, 2009; Skogestad 2004 (plantwide control, CCE 28);
Jacobsen & Skogestad 2011 (IECR, active-constraint regions); Dirza & Skogestad 2024
(primal–dual feedback-optimizing control with override); Alstad (null space / exact
local method); Halvorsen; Darby; IPOPT; CasADi. Full list in build.py `sources`.
Worth getting as PDF: **Jacobsen & Skogestad 2011** and **Dirza & Skogestad 2024**
(both drive the Method page), and **Alstad, Skogestad & Hori 2009** (exact local method).
- jensen-2003-thesis.md — Jensen (2003) NTNU MSc with Statoil: Hammerfest precooling stream table, PR 65/35 wt%, 8.7/3.3 bar.
