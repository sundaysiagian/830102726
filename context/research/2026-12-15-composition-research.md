# Research note, 15 Dec 2026: refrigerant composition as an operating variable, make-up practice, Hammerfest facts, EOS

Condensed from a web research run done for this project on 15 Dec 2026 (four topics chosen by Bennaya).
Each claim names its source; the numbered links are at the end. **Nothing here has been checked
page by page yet**: before a number goes into a document, open the source and quote it (CONTEXT.md §12).

## 1. Composition in the literature

- **Jensen & Skogestad 2006 [1] fix composition in operation.** Their model has 26 MVs: 5 compressor
  powers, 4 valves, 4 seawater flows, NG flow, 9 compositions and 3 active charges. 12 constraints
  are active (4 superheats = 10 °C, T_LNG = −155 °C, P_low = 2 bar in all three cycles, 4 seawater
  coolers at maximum). That leaves 13 unconstrained DOF in optimisation, 9 of them compositions, and
  4 in operation once composition is fixed. Proposed CVs for those 4: NG temperatures after NG1A,
  NG1B and NG2, and the SR intermediate pressure. No losses were reported.
- Their optimum compositions, mole fractions, as read from a poorly rendered PDF (**verify against the
  ScienceDirect version**):
  - PR: C2 0.377 / C3 0.623
  - LR: C1 0.0402 / C2 0.8296 / C3 0.1302
  - SR: N2 0.0455 / C1 0.5299 / C2 0.4245

  They note: "Nitrogen is present in SUB only to satisfy the minimum pressure of 2 bar."
- **Jensen & Skogestad 2009 [3]** (IECR 48, 6652–6659; PDF in `papers/jensen-skogestad-2009-dof-iecr.pdf`):
  each closed cycle has NC−1 potential composition DOFs plus one active charge. They state that
  adjusting composition through liquid levels "is usually not a practical solution for refrigerants
  with more than two compositions… So in practice, one will instead rely on a constant composition
  that may be changed on a longer time scale by utilizing the makeup system." This is the primary
  source for treating composition as a **slow layer**.
- **Jensen 2008 PhD thesis** (`papers/jensen-2008-phd-optimal-operation-refrigeration-cycles.pdf`):
  covers the MFC and PRICO studies; composition is "assumed constant during operation".
- **No study found does SOC with composition as an operating DOF of an MFC plant.** That gap is this
  thesis's contribution.
- Size of the effect: re-optimising MR inventory and composition changes specific power by about
  0–3 % near design (Honeywell C3MR, Gastech 2025 [4]). At turndown the change is large: at 60 %
  production, a fixed design inventory gave 144 % specific power against 116 % when the inventory was
  re-optimised. Optimal composition also shifts with ambient temperature: Xu et al. 2013 for PRICO [5][7];
  Moein et al. 2015 for an SMR.
- SOC studies of MR processes use CVs that act on composition-like effects:
  - warm-end temperature difference for C3MR;
  - warm/cold MR flow ratio for DMR and MSMR (Husnil & Lee);
  - measurement combinations (Michelsen, Lund & Halvorsen 2010 [13]);
  - Verheyleweghen & Jäschke 2019 [12] on a pure-refrigerant cascade.

## 2. How composition is moved in practice

- There is "no MR composition controller" (Honeywell [4]). Composition follows from the inventory
  and the operating point. Make-up of heavy components mostly raises separator level; light
  components mostly raise loop pressures.
- Patents describe:
  - one make-up valve per component, plus vent valves to fuel gas (US 12,253,306 [32]; US 4,809,154 [33]);
  - make-up and purge rates as MPC manipulated variables (US 12,188,718 [34]);
  - an analyser at the compressor suction that requests components (US 10,584,918 [39]).
- A ratio controller is known in two roles. First, a pressure master cascading a make-up flow
  (US 10,393,429 [40]). Second, MR-to-LNG flow ratio as a production or temperature handle
  (US 5,791,160 [41]).
- **No public source describes a "50-50" design or the Hammerfest ratio-control layout.** The
  supervisor's description of the reviewed P&ID is the authority.
- Time scales:
  - gas-chromatograph lag about 10–15 min [34];
  - loop turnover about 12 min (AP-C3MR example [4]);
  - composition changes take hours to days (inventory divided by net make-up or bleed rate).
- Safety during transitions: keep vapour at the compressor suction (superheat ≥ 10 °C in J&S [1]).
  Heavy make-up accumulates as liquid. Warm-end temperature difference alone cannot tell too much C3
  from too little [4].

## 3. Hammerfest LNG, public facts

| Item | Value | Source |
|---|---|---|
| Capacity | 4.3 Mtpa design; Equinor quotes 4.65 Mt LNG per year | OGJ 2007 [16]; NS Energy [14] |
| Process | PR (two pressure levels, plate-fin) to −50 °C; LR (SWHE) to −80 °C at 60 bar; SR (SWHE) to −155 °C at 60 bar | OGJ 2007 [16] |
| SWHEs | both about 5 m diameter; subcooling 27 m high, liquefaction 22 m | OGJ 2007 [16] |
| Compressor power | 127 000 kW for 4.3 Mtpa; 234 kWh/t (Statoil) vs 243 kWh/t (Linde) | [16], [38] |
| Drives | Siemens synchronous motors 2 × 65 MW + 32 MW for refrigeration, 16 MW for N2 removal | Siemens Energy [15] (does not say which cycle has the 32 MW motor) |
| Power plant | 5 × GE LM6000 | OGJ 2007 [16] |
| Seawater | intake at 80 m depth, about 5 °C | OGJ 2007 [16] |
| NRU | 53 000 Nm3/h, N2 99.99 vol% | Linde [36][37] |
| Refrigerant compositions | **not published** | — |
| System 25 / 27 numbering | not public (Equinor internal) | — |

Linde describes, qualitatively [42]:
- precooling "typically comprised of propane and ethane";
- liquefaction "methane, ethane, and possibly some nitrogen";
- subcooling "nitrogen and methane with possibly some ethane".

## 4. Equation of state

- Peng-Robinson is "by far the most widely used" for LNG process studies, with SRK second
  (Nguyen & Elmegaard 2016 [17]). GERG-2008 is the accuracy reference.
- Cubic EOSs can deviate by more than 10 % in saturated LNG liquid density (Dauber & Span [18]) and
  by a few percent in exchanger duty, with the largest errors in subcooling exchangers [17][19].
- PR is defensible for this study if results are reported as relative losses, with an SRK benchmark.
  This is the project's choice (Pak Risvan 28 Nov; CONTEXT.md §8).

## 5. Recommendations carried into the plan (modelling choices, not published methods)

1. **Free the make-up directions, not 9 mole fractions.** Prune components that are zero at the
   optimum (PR without C1/N2, LR without N2, SR without C3), then parametrise each loop by its make-up
   lines: x = x0 + Σk θk (zk − x0), θk ≥ 0. That gives one scalar per ratio controller, so 3 DOF.
2. At steady state, make-up and bleed set inventory and composition. Represent this with component
   inventory balances or through the active P_low constraint, not with dynamic flows.
3. IPOPT strategy:
   - warm start from θ = 0 (today's fixed-composition optimum) and widen the bounds by continuation;
   - use component flows as variables, scaled to O(1);
   - add a small penalty on θ to resolve flat directions;
   - keep the suction superheat ≥ 10 K hard.
4. **Two time scales.** The fast layer (minutes) keeps the active constraints and the 4 J&S DOF;
   that is today's v10 SOC. The slow layer (hours to days) holds the composition DOF. Its candidate
   CVs, each judged by brute-force loss over disturbances:
   - (a) constant make-up ratio;
   - (b) analyser key ratios;
   - (c) suction pressure;
   - (d) warm-end ΔT;
   - (e) flow ratios;
   - (f) optimal linear combinations.

   The disturbances: seawater, throughput 60–100 %, feed N2 and C2+, motor limits 65/32/65 MW.

## Sources

[1] https://skoge.folk.ntnu.no/publications/2006/jensen_pse06_lng/1455.pdf
[2] https://skoge.folk.ntnu.no/publications/2009/jensen_dof_iec/old/dof.pdf
[3] https://skoge.folk.ntnu.no/publications/2009/jensen_dof_iec/ie800565z.pdf
[4] https://www.gastechevent.com/media/frajtqpe/jonathan-berg-honeywell-lng-22042.pdf
[5] https://ideas.repec.org/a/eee/appene/v102y2013icp1127-1136.html
[7] https://www.sciencedirect.com/science/article/abs/pii/S030626191200476X
[12] https://www.researchgate.net/publication/253891566_Beauty_of_Simplicity_Phillips_Optimized_Cascade_LNG_Liquefaction_Process (as returned; the Verheyleweghen & Jäschke 2019 paper itself is J. Process Control 74, 63–75)
[13] https://pubs.acs.org/doi/10.1021/ie100081j
[14] https://www.nsenergybusiness.com/projects/hammerfest-lng/
[15] https://assets.siemens-energy.com/dam/85ceb677-afae-4a6b-8644-b082017c915d/GP-Mar-Apr2020-Electric-LNG-Article-pdf_Original%20file.pdf
[16] https://www.ogj.com/general-interest/hse/article/17228683/special-report-statoil-to-begin-snhvit-lng-operations-by-yearend-2007
[17] https://backend.orbit.dtu.dk/ws/files/127842617/Post_print_applied_energy_LNG.pdf
[18] https://www.scribd.com/document/557292863/P4-25-Roland-Span
[19] https://www.researchgate.net/publication/307877085_Assessment_of_thermodynamic_models_for_the_design_analysis_and_optimisation_of_gas_liquefaction_systems
[32] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12253306
[33] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4809154
[34] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12188718
[36] https://assets.linde.com/-/media/global/engineering/engineering/home/about/locations/linde-engineering-hangzhou/lng-technology.pdf
[37] https://assets.linde.com/-/media/global/engineering/engineering/home/products-and-services/process-plants/sustainable-hydrocarbon-solutions/nitrogen-rejection-units/state-of-art-nitrogen-rejection-technology.pdf
[38] https://www.researchgate.net/profile/Heinz_Bauer3/publication/277191472_Mixed_Fluid_Cascade_Experience_and_Outlook/links/55644ee108ae86c06b6988e6/Mixed-Fluid-Cascade-Experience-and-Outlook.pdf
[39] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10584918
[40] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10393429
[41] https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5791160
[42] https://fliphtml5.com/inygn/flsl/LNG:_Basics_of_Liquefied_Natural_Gas/
