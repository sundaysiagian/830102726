# TA038 — Ground truth & evidence map for the proposal defense
**Bennaya Jonathan | TA2627.01.038 | Seminar: 4 January 2027 | Compiled 30 December 2026**

## How to use this document

This is a **defense reference**, not a new thesis or a list of our own models as evidence. Every numbered external reference below is a paper, technical article, industry report, patent, textbook, standard, or manufacturer document. Our B100/B200/B300/slides/code are listed separately as the **project anchor**: where the team applies the external evidence.

**Provenance:** The previous day's full chat transcript was not accessible. This is a reconstruction from the visible study session, the repository's literature index, the defense module's documented reading log (§12.1), and targeted checks of primary/publisher sources performed today. It cannot certify that every source opened yesterday is included, or that every listed source was opened yesterday. Locations marked **R** were recovered from the project's reading log/index and should be opened in the original before quoting; **W** means the external abstract/text or manufacturer source was independently retrieved today (not necessarily the full PDF). Numerical project anchors were checked against the repository's text copies; figures themselves were not visually reviewed. Page = printed document page unless marked PDF page. Slide = one-based slide number. Short quotations preserve the source language; other descriptions are paraphrases.

### Final project records (anchors only; not independent evidence)

- **B100 rev 002:** [submitted PDF](https://github.com/sundaysiagian/830102726/blob/main/submissions/b100-002.pdf) · [searchable transcript](https://github.com/sundaysiagian/830102726/blob/main/defense/text/b100.md)
- **B200 rev 003:** [submitted PDF](https://github.com/sundaysiagian/830102726/blob/main/defense/submitted/B200-TA2627.01.038-003.pdf) · [transcript](https://github.com/sundaysiagian/830102726/blob/main/defense/text/b200.md)
- **B300 rev 002:** [submitted PDF](https://github.com/sundaysiagian/830102726/blob/main/defense/submitted/B300-TA2627.01.038-002.pdf) · [transcript](https://github.com/sundaysiagian/830102726/blob/main/defense/text/b300.md)
- **Seminar deck:** [PDF](https://github.com/sundaysiagian/830102726/blob/main/submissions/TA262701038_Seminar.pdf) · [PowerPoint](https://github.com/sundaysiagian/830102726/blob/main/submissions/TA262701038_Seminar.pptx) · [transcript](https://github.com/sundaysiagian/830102726/blob/main/defense/text/slides.md)
- **Study module:** [PDF](https://github.com/sundaysiagian/830102726/blob/main/defense/Modul-sidang-4-Jan.pdf) · [text](https://github.com/sundaysiagian/830102726/blob/main/defense/text/modul-sidang.md). This is a navigation aid, not independent validation.

Repository inspected at tree SHA `232c7656e2e04d009412f4ffb7a54f47c82acf49`. Older B200 rev 002 and B300 rev 001 are superseded for the product definition.

---

## 1. Priority A — SOC, economic loss, CV selection and constraints

### A1 — Why SOC exists; why a constant setpoint can be economic
**Skogestad, S. (2000).** “Plantwide control: the search for the self-optimizing control structure.” *Journal of Process Control*, 10, 487–507. [DOI](https://doi.org/10.1016/S0959-1524(00)00023-8) · [author PDF](https://skoge.folk.ntnu.no/publications/2000/self1/self1.pdf). **W/R.**

**Locate:** Abstract; pp. 488, 493, 496 (the module's reading log); systematic seven-step procedure. Abstract defines the goal: “near-optimal operation with acceptable loss.” p. 496 identifies implementation error arising from measurement error and imperfect control.

**What it supports:** Choose CVs that, held at constant targets, maintain acceptable steady-state loss despite disturbances; distinguish optimal operation from perfect tracking of arbitrary setpoints. Offline optimization determines candidate targets; the controller does not need to solve a full nonlinear optimization at every scan.

**Project anchor:** B100 p.5 Executive Summary and p.18 AHP comparison; p.19 limitation table (local H and c_s, safety margin). B200 p.4 §1.1. B300 p.6 algorithm. Slides 5–7, 32. The AHP scores 0.403/0.353/0.243 are our team's concept scores, not this paper's results.

**Defense line:** “SOC bukan pengganti PI. SOC memilih apa yang dijaga dan target ekonominya; PI membantu merealisasikan target tersebut.”

### A2 — Degrees of freedom and controlling active constraints first
**Skogestad (2004).** “Control structure design for complete chemical plants.” *Computers & Chemical Engineering*, 28, 219–234. [Author PDF](https://skoge.folk.ntnu.no/publications/2004/control_structure_design_cce/cce04_skogestad.pdf). **R.**

**Locate:** PDF pp.4–5, top-down plantwide design steps; S1 objective/constraints, S2 optimal operation/DOF, S3 primary CV selection. Related paper: Skogestad (2000), “Self-optimizing control: the missing link between steady-state optimization and control,” *CCE* 24, 569–575; [repository copy](https://github.com/sundaysiagian/830102726/blob/main/papers/skogestad-2000-soc-missing-link-cce.pdf).

**What it supports:** If an independent constraint remains active at optimum, allocate a DOF to enforcing it. Remaining independent free directions are handled by SOC. Inactive constraints still have to be respected; a disturbance may change their active status.

**Project anchor:** B300 p.6 algorithm (R1: 4 CVs, R2: 3 CVs); slide 7 and slide 32. v10 STATUS §3 lists nominal constraints and four free directions. Do not substitute the count in Jensen's paper (A8 below) for the actual v10 count.

### A3 — Mathematical basis for economic loss and sensitivity
**Halvorsen, I. J., Skogestad, S., Morud, J. C., & Alstad, V. (2003).** “Optimal selection of controlled variables.” *Industrial & Engineering Chemistry Research*, 42, 3273–3284. [Author PDF](https://skoge.folk.ntnu.no/publications/2003/self2/ie020833t.pdf). **R.**

**Locate:** PDF pp.4–7 (local quadratic loss analysis, gain and sensitivity). Near an unconstrained optimum, loss is approximated by a quadratic form involving the Hessian with respect to free inputs. The approximation is local and assumes feasible operation and suitable regularity.

**Project anchor:** B100 p.19 limitations; B200 p.14 Table C1; slide 42. Our economic objective and disturbance-dependent reference are model values. In TA038, compare J at a feasible controlled operating point with the newly optimized J*(d), not always with nominal J*.

### A4 — Null-space method: HF = 0
**Alstad, V. & Skogestad, S. (2007).** “Null space method for selecting optimal measurement combinations as controlled variables.” *IECR*, 46, 846–853. [Author page](https://skoge.folk.ntnu.no/publications/2007/alstad_iecr_nullspace/) · [PDF in repository](https://github.com/sundaysiagian/830102726/blob/main/papers/alstad-skogestad-2007-null-space-iecr.pdf). **R.**

**Locate:** PDF p.3, Theorem 1. For independent measurements, sufficient rank and no implementation error, combinations can eliminate first-order disturbance-induced loss when the measurement count is sufficient.

- y = measurable process vector, F = derivative of the **optimal** measurement vector with respect to disturbances, H = weighting matrix, c = Hy.
- HF = 0 means the optimal value of c is locally insensitive to d. It does not mean the uncontrolled plant is insensitive to disturbances.
- HG_y must be nonsingular for a square local input-to-CV mapping; noise and dynamic controllability still matter.

**Project anchor:** B300 p.6; slide 32 (H and c_s). Treat this as mathematical background, not a claim that TA038 uses a noise-free null-space algorithm.

### A5 — Exact local method with measurement error: the direct basis of our H
**Alstad, V., Skogestad, S., & Hori, E. S. (2009).** “Optimal measurement combinations as controlled variables.” *Journal of Process Control*, 19, 138–148. [Author PDF](https://skoge.folk.ntnu.no/publications/2009/alstad_extended_nullspace_jpc/JJPC852.pdf). **W/R.**

**Locate:** Abstract; Fig. 1 (RTO/control context); PDF p.4 loss formulation; p.5 Theorem 1 (optimal H); p.6 Theorem 2/extended null-space. Section 4 addresses disturbance minimization and implementation error. The paper explicitly treats steady-state control error and measurement error as separate contributions.

**What it supports:** The H matrix should balance optimal disturbance sensitivity against noise amplification. Sensor count alone is not sufficient; adding an independent useful measurement may improve the attainable loss but redundancy/noise/cost require evaluation. It does **not** prescribe seventeen sensors.

**Project anchor:** B300 p.4 ref [3], p.6 algorithm; B200 p.13 S11 and p.14 Table C1; slides 7, 32, 35, 42. Actual implementation: [soc_robust.py L27–32](https://github.com/sundaysiagian/830102726/blob/main/model/v10/soc_robust.py#L27-L32) builds A = F Fᵀ + diag(σ²) and normalizes H so HG_y = I (when the solves are well-conditioned). [WS4 report](https://github.com/sundaysiagian/830102726/blob/main/context/model-1812/WS4.md#method) documents regional design and error levels. This is the team's particular implementation, not a theorem that the sensor list is optimal.

**The actual 17 (internal mapping only):** [emulator interface lines 71–87](https://github.com/sundaysiagian/830102726/blob/main/model/emulator/interface.md#L71-L87): 3 gas temperatures (Tng1/2/3), 7 refrigerant pressures (pr.Pm, pr.Pl, lr.Ph, lr.Pl, sr.Ph, sr.Pm, sr.Pl), 4 flows (F.pr1, F.pr2, F.lr, F.sr), 3 compressor-related temperatures (PR.Tmix, LR.T2, SR1.T2). The WS4 prose says “six pressures” but the actual interface lists seven; count against code/result measurement names. The first 17 are digital in that interface. No external source demonstrates that this is the minimal or best subset for our plant; a sensor-subset sensitivity study is needed to establish that. The four analog channels are separate choices.

### A6 — Active constraint regions and switching
**Jacobsen, M. G. & Skogestad, S. (2011).** “Active constraint regions for optimal operation of chemical processes.” *IECR*, 50, 11226–11236. [DOI](https://doi.org/10.1021/ie2012196) · [author PDF](https://skoge.folk.ntnu.no/publications/2011/jacobsen_active-constraints-part1/ie2012196.pdf). **W/R.**

**Locate:** Abstract, pp.11226–11228 / PDF pp.1–3; case-study region identification on PDF pp.6–7. The paper discusses how disturbances change the active set and how process knowledge can reduce the required optimizations.

**Project anchor:** B200 p.7 §2.1.4 explains an operating region; B300 p.6 R1/R2; slide 32. v10 uses two regions (WS4 lists R0/R13: 4/3 free directions), not a single H for all operation. Project naming differs; exact transition measurement/threshold was not finalized in B300. Don't invent one.

### A7 — Back-off is a robust setpoint problem, not an arbitrary safety number
**Govatsmark, M. S. & Skogestad, S. (2005).** “Selection of Controlled Variables and Robust Setpoints.” *IECR*. [DOI](https://doi.org/10.1021/ie049750y) · [author PDF](https://skoge.folk.ntnu.no/publications/2005/govatsmark_robust_setpoints/ie049750y.pdf). **W — additional primary reference confirmed today; WS4 cites this method.**

**Locate:** Abstract and PDF p.1 (robust setpoints, constraint backoff versus setpoint adjustment); [Govatsmark thesis](https://skoge.folk.ntnu.no/publications/thesis/2003_govatsmark/phd_thesis_govatsmark.pdf#page=44), Ch.3, Eq. 3.15 gives a worked pressure-limit example with ±0.2 bar measurement error.

**What it supports:** Infeasibility arising from disturbances and implementation errors can be reduced by moving active-constraint setpoints inward and adjusting other CV targets. Lower limit: target ≥ limit + tolerated downward deviation; upper limit: target ≤ limit − tolerated upward deviation. A guaranteed bound requires a justified uncertainty set, including tracking/transient errors where relevant. A finite scenario exercise supplies empirical evidence only within its tested scope.

**Project anchor:** B100 p.19 limitation row (superheat: minimum 10 K; margin above 10 K to prevent liquid entering compressor). B200 p.14 Table C1, B300 p.8 M3.4; slides 23, 32, 42. [WS4 Method, Results and back-off table](https://github.com/sundaysiagian/830102726/blob/main/context/model-1812/WS4.md#method). Example 10.5 K teaches the arithmetic, **not** a universally safe plant setpoint. Actual v10 loss scenarios: noise alone 0.65, margin alone 147.9, both 281.4 USD/h at T_LNG ±0.4 K; ±0.6 K combined 417.2 USD/h (all model results). WS4 additionally tests fresh error patterns and finds crossings; no absolute guarantee. Shadow price for T_LNG ≈242.1 USD/h/K is from our v10, not Govatsmark.

### A8 — MFC baseline, constraints, and DOFs
**Jensen, J. B. & Skogestad, S. (2006).** “Optimal operation of a mixed fluid cascade LNG plant.” *Computer Aided Chemical Engineering* 21 (ESCAPE-16/PSE-9), 1569–1574. [DOI](https://doi.org/10.1016/S1570-7946(06)80271-3) · [author PDF](https://skoge.folk.ntnu.no/publications/2006/jensen_pse06_lng/1455.pdf). **W/R.**

**Locate:** Abstract; §3 and especially §3.4 / p.1571 for DOFs and operating constraints; Table 1 for compressor power; p.1574 concluding discussion. See also repository [OCR](https://github.com/sundaysiagian/830102726/blob/main/papers/jensen-skogestad-2006-mfc-escape16.ocr.txt) because the PDF's text layer is unreliable.

- 3 refrigeration cycles, first with two pressure levels; 26 MVs including 9 composition DOFs; 12 active constraints. Subtract one feed direction treated as disturbance: 13 free optimization DOFs; fixing 9 composition DOFs leaves 4 in operation. p.1571: “we will not consider manipulating refrigerant composition in operation”.
- Constraints in their case: superheat ≥10 K, LNG outlet ≤−155 °C, pressures 2–60 bar. Table 1 optimum shaft work 10.896 MW. The paper leaves systematic CV selection for the four remaining directions as further work.
- This is a published MFC model, **not an as-built Hammerfest digital twin**.

**Project anchor:** B100 pp.9–11 MFC/problem background; B200 p.4 ref [1]; slide 7 and 42. v10 STATUS §2–4 compares its replay and optimized benchmark against the 10.896 MW reference; strict published-state replay violates a temperature approach, so do not present matching power as validation of all model physics. TA038 operates with different scale, equipment limits, EOS and objective.

### A9 — Closest LNG SOC precedent and why multiple measurements are useful
**Verheyleweghen, A. & Jäschke, J. (2019).** “Self-optimizing control of an LNG liquefaction plant.” *JPC*, 74, 63–75. [DOI](https://doi.org/10.1016/j.jprocont.2018.01.007) · [37-page author preprint](https://github.com/sundaysiagian/830102726/blob/main/papers/verheyleweghen-jaschke-lng-soc-preprint.pdf). **W/R.**

**Locate:** Abstract (exact local method; branch-and-bound for optimal measurement subsets); preprint PDF p.20 assumed 1 °C temperature noise; pp.22, 24 comparison of structures. Reading log reports mean losses 1,710.4 kW (ordinary LNG temperature control), 781.3 kW (2 measurements), 3.438 kW (8 measurements). The abstract concludes there is “no need for a supervisory real-time optimization layer” for the cases considered. Check the preprint pages/figure labels before showing the graphs.

**Project anchor:** B100 p.10 literature discussion and p.18 AHP; B200 p.4 refs [1]–[3]; slides 2, 5–7, 42, 61 ref [28]. This supplies a **methodological** precedent: compare ordinary CVs vs combinations across disturbances/noise. It uses pure-refrigerant cascade, not the mixed-refrigerant Hammerfest model. Its results are simulation, not validation of TA038 or evidence that exactly 17 measurements are required.

### A10 — Wider refrigeration models, RTO and alternatives
| External source | Exact place / result | Our anchor / boundary |
|---|---|---|
| Verheyleweghen (2015), MSc, *Modelling and simulation of a two-stage refrigeration cycle*. [PDF](https://github.com/sundaysiagian/830102726/blob/main/papers/verheyleweghen-2015-msc-refrigeration-model.pdf) **R** | Model derivation and second reference case: COP 1.342 per reading log. | v10 STATUS §2 benchmark COP 1.341870; no plant-level validation. |
| Verheyleweghen & Jäschke (2016), *Self-optimizing control of a two-stage refrigeration cycle*, IFAC DYCOPS. [PDF](https://github.com/sundaysiagian/830102726/blob/main/papers/verheyleweghen-jaschke-2016-refrigeration-soc.pdf) **R** | Study treats compressor energy vs evaporator temperatures; SOC with price measurements helps under price disturbances. | Economic objective and CV rationale; no assumption that input prices are measured by current H. |
| Dirza & Skogestad (2024), “Primal–dual feedback-optimizing control with override for real-time optimization,” JPC 138, 103208. [PDF](https://skoge.folk.ntnu.no/publications/2024/dirza-primal-dual-with-override-JPC-2024/dirza-JPC-2024.pdf) **R** | p.1 introduction: limited industrial RTO use, model-building/updating costs; PDF pp.1–4 feedback optimization and override. | B100 p.7 ref [24], p.18 RTO alternative, s5; RTO can outperform SOC on economic loss, not automatically on cost/complexity. |
| Zhang et al. (2019), quantitative review of natural-gas liquefaction processes. [PDF](https://github.com/sundaysiagian/830102726/blob/main/papers/zhang-2019-ng-liquefaction-review.pdf) **R** | PDF p.10: reviewed control improvements mainly in SMR and need for dynamic analysis. | B100 pp.9–11; motivates research scope, not proof nobody has studied MFC since 2019. |
| Jäschke, Cao & Kariwala (2017), *Self-optimizing control: A survey*, Annual Reviews in Control 43, 199–223; Darby et al. (2011), RTO overview, JPC 21, 874–884; Krishnamoorthy & Skogestad (2022), RTO as feedback, CCE 161, 107723. **R: bibliography only** | Listed B100 refs [23], [18], [17]; no verified page-level passage recovered for this session. | Supporting bibliography, not a source for a numerical claim until opened. |

---

## 2. Priority A — Refrigeration physics, composition and actual plant context

### B1 — Why refrigerant composition is a slow operating layer
**Jensen & Skogestad (2009).** Steady-state operational degrees of freedom of refrigeration cycles, *IECR*, 48, 6652–6659. [Author PDF](https://skoge.folk.ntnu.no/publications/2009/jensen_dof_iec/ie800565z.pdf). **R.**
**Jensen (2008).** *Optimal operation of refrigeration cycles*, PhD thesis, NTNU. [PDF](https://github.com/sundaysiagian/830102726/blob/main/papers/jensen-2008-phd-optimal-operation-refrigeration-cycles.pdf). **R.**

**Locate:** Thesis p.3 (MFC SOC work remains), p.144 (composition generally fixed and changed on a larger timescale through make-up). 2009 paper discussion of composition DOFs/active charge (find “makeup system”); the reading note reports NC−1 composition DOFs for an NC-component mixture and practical difficulty of directly regulating all components.

**Project anchor:** B100 p.10; B300 p.4 and p.6 FF-1/2/3; slide 7, 32, 35. [Ratio-control design](https://github.com/sundaysiagian/830102726/blob/main/model/v10/docs/ratio.md) and [emulator interface](https://github.com/sundaysiagian/830102726/blob/main/model/emulator/interface.md). The model's three make-up directions are **our engineering assumption**; they do not mean all 9 composition directions are available independently. The exact mass balance, attainable mixtures and sources/sinks need confirmation.

**Related:** Jensen & Skogestad (2007), *Optimal operation of simple refrigeration cycles*, Part I DOF and subcooling, CCE 31, 712–721 ([PDF](https://skoge.folk.ntnu.no/publications/2007/jensen_refrig-oper-part1_cce/jensen1-cce.pdf), PDF pp.1–3); Part II CV selection, 1590–1601 ([PDF](https://skoge.folk.ntnu.no/publications/2007/jensen_refrig-oper-part2_cce/jensen_cycle2.pdf), PDF pp.1–6). **R.** Supports operational degrees of freedom and superheat-control concepts; does not mandate a universal 10 K margin for every compressor.

### B2 — Industry precedent for component make-up, inventory, and ratio control
| External evidence | Exact location / significance | Project use and limit |
|---|---|---|
| US 10,215,487 B2, Sakhalin Energy, *Method of control of the natural gas liquefaction process*. [Patent PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10215487) **R** | PDF p.6 make-up/drain; pp.1–2,5–6,9 vent; component inventory management. | B300 p.6 ratio loops; precedent for adjusting refrigerant inventory, not our valve layout. |
| US 12,253,306, Chiyoda, *Determining operating conditions of an LNG plant*. [PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12253306) **R** | PDF pp.13–14,16 make-up and vent of components. | External industry mechanism, not proof of Hammerfest practice. |
| US 12,050,057, Shell, *Controlling refrigerant composition in case of gas tube leaks*. [PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12050057) **R** | PDF pp.7,9–14 make-up and leakage context. | Model composition uncertainty / inventory. |
| Nemov (2018), *Optimal control of mixed refrigerant composition at Sakhalin LNG plant*, Gas Processing & LNG (1 Oct). **R: bibliography** | B100 ref [15]; page/paragraph not recovered; retrieve before claiming performance. | Composition as an industrially relevant problem, not direct evidence of Hammerfest. |
| Honeywell, Jonathan Berg, Gastech 2025 C3MR study. [PDF](https://www.gastechevent.com/media/frajtqpe/jonathan-berg-honeywell-lng-22042.pdf) **R: research-note lead, no verified page** | Previous research note reports inventory re-optimization under turndown; specific figures require original table verification. | Context for composition and inventory; don't transfer C3MR savings to MFC. |
| US 10,393,429 and US 5,791,160. [First](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10393429) · [second](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5791160) **R: leads** | Previous research note describes pressure-master/make-up flow cascade and MR/LNG flow ratio respectively; exact claims not verified. | Industry analogues, not proof of FF-1/2/3's specific 50–50 design. |

**Critical defense point:** The internal reading log states no public source confirms the particular Hammerfest 50–50 scheme or FF-1/2/3 layout. Those details come from supervisor guidance and the project's model interpretation. B200 p.14 Table C1's 163.25 USD/h composition saving is conditional on assumed extra ethane/propane sources; the defense module states it becomes zero with presently represented P&ID source constraints. Never claim a demonstrated saving.

### B3 — Industrial MFC process and plant-scale plausibility
| External source | Exact location from literature index | TA038 anchor |
|---|---|---|
| Linde/Statoil patent US 6,253,574 B1, *Method for liquefying a stream rich in hydrocarbons*. [PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6253574) **R** | PDF pp.7–9: PR liquid subcooled at two levels (around −35/−50 °C). | B100 pp.9–10; slide 7, MFC flow diagram; validates general cascade concept, not exact modeled boundaries. |
| Mosbergvik (Statoil), *Statoil to begin Snøhvit LNG operations by yearend 2007*, Oil & Gas Journal, 9 April 2007. [Article](https://www.ogj.com/general-interest/hse/article/17228683/special-report-statoil-to-begin-snhvit-lng-operations-by-yearend-2007) **R** | Local article copy pp.9,13,16: 127,000 kW, 234 kWh/t, seawater roughly 5 °C from 80 m, expansion turbine. | v10 STATUS §2 plausibility check: 139.52 MW shaft at assumed efficiency; not measured current plant power. |
| Siemens Energy (2020), *All-electric LNG maximizes process control in the Arctic*. [Technical article](https://assets.siemens-energy.com/dam/85ceb677-afae-4a6b-8644-b082017c915d/GP-Mar-Apr2020-Electric-LNG-Article-pdf_Original%20file.pdf) **R** | PDF p.1: drive sizes 2×65 MW + 32 MW and 16 MW nitrogen removal. | Motor limits v10. Distinguish shaft vs electric labels; see IEC 60034-1 §5.5.3 and SATE's conflicting labels. |
| SATE, *Simulating Snøhvit compressors*, LNG Industry, Autumn 2007. [Article](https://sate-italy.com/new/wp-content/uploads/2023/04/Paper_30_LNGInd_2007_Aut_SATE_copyright_paid.pdf) **R** | Table 1, pp.1–2: driver ratings PR/LR/SR and inlet flows; labels MWe. | v10 motor basis. Don't silently conflate MWe and MW shaft. |
| Rian, Lie & Ertesvåg (2006), ECOS energy/exergy analysis of Snøhvit. [PDF](https://ivarse.folk.ntnu.no/ECOS%202006_rian_lie_ertesvag.pdf) **R** | p.4: feed/LNG nitrogen and seawater intake-depth context. | B100 p.9, feed disturbance assumptions. |
| Norwegian Ministry of Petroleum and Energy, *Andre miljøkonsekvenser* (Barents Sea South-East). [PDF](https://www.regjeringen.no/globalassets/upload/oed/pdf_filer/barentshavet_s/barentshavet/undermapper/17_andre_miljokonsekvenser.pdf) **R** | PDF p.31: cooling water use; relatively constant ~4 °C at depth 50–100 m. | B200 p.7: 6–9 °C is **tested model range**, not observed daily intake temperature. B100 p.9 surface data ≠ intake. |
| Linde, LNG technology brochure and heat-exchanger brochures. [LNG](https://github.com/sundaysiagian/830102726/blob/main/papers/linde-lng-technology-brochure.pdf), [coil-wound](https://github.com/sundaysiagian/830102726/blob/main/papers/linde-coil-wound-heat-exchangers-brochure.pdf), [plate-fin](https://github.com/sundaysiagian/830102726/blob/main/papers/linde-plate-fin-heat-exchangers-brochure.pdf) **R** | LNG brochure pp.4,9; exchanger brochures for design principles, no exact page recovered. | Slide 7; P&ID equipment concepts. Not proof of dimensions or UA of our plant. |
| Havtil, report 2023_809, Hammerfest LNG gas leak investigation. [PDF copy](https://github.com/sundaysiagian/830102726/blob/main/papers/havtil-2023-809-hammerfest-lng-gasslekkasje.pdf) **R** | PDF pp.3,9 SR approximate composition (53% C1/35% C2/11% N2); pp.10,24–25 expander/bypass and receiver. | v10 composition hypotheses. A specific documented composition is not all loops' current inventory. |
| Equinor, Hammerfest LNG environmental annual report 2024. [PDF](https://www.offshorenorge.no/contentassets/39dda802fe004804bdfd32121e6a7c4b/hammerfest-lng-2024.pdf) **R** | Ch.7 / PDF pp.5–7 emissions. | Background for environmental context; plant-wide emissions do not identify direct refrigerant leak rates. |
| Norwegian Environment Agency M-650 (2016), *Cold venting and diffuse emissions*. [PDF](https://www.miljodirektoratet.no/globalassets/publikasjoner/m650/m650.pdf) **R** | PDF p.24 Table 4, seal gas recirculation/recovery; p.19 identifies facilities. | Background to closed-inventory assumption. |
| Equinor investigation report, 2020, published via Bellona. [PDF](https://network.bellona.org/content/uploads/sites/2/2020/11/Granskningsrapport-Equinor-Hammerfest-LNG-18.11.pdf) **R** | PDF p.18 system list (24, 25, 26, 27). | Public corroboration of system boundary; not detailed P&ID. |

### B4 — Thermodynamic modelling, optimizer and independent benchmark
- **Peng & Robinson (1976)**, “A new two-constant equation of state,” *I&EC Fundamentals*, 15, 59–64. Original EOS reference; paper was not held/opened in reading log. Nguyen & Elmegaard (2016), LNG thermodynamic-model assessment [author postprint](https://backend.orbit.dtu.dk/ws/files/127842617/Post_print_applied_energy_LNG.pdf): research note suggests PR is widely used and comparisons with SRK/GERG matter; exact figure/location still requires checking. **R.**
- **Wächter & Biegler (2006)**, *On the implementation of an interior-point filter line-search algorithm for large-scale nonlinear programming*, Mathematical Programming 106, 25–57. [Preprint](https://optimization-online.org/wp-content/uploads/2004/03/836.pdf), PDF pp.1–9, supports IPOPT algorithm. **R.**
- **Andersson et al. (2019)**, *CasADi – A software framework for nonlinear optimization and optimal control*, Mathematical Programming Computation 11, 1–36. [Preprint](https://optimization-online.org/wp-content/uploads/2018/01/6420.pdf), PDF pp.19,21–22, symbolic modeling/NLP interface. **R.**

**Project anchor:** B300 p.6 Peng–Robinson; B200 p.4 model reference; v10 STATUS §2 (benchmark), §3 nominal J*, §4 multistart/grid/audit; slide 7 and 42. Optimization convergence, grid agreement, and mass balance are numerical verification. They do not demonstrate true-plant fidelity, nor do they prove global optimality. The full v10 is a design/reference model, the smaller dynamic emulator is for real-time HIL.

---

## 3. Priority A — Hardware-in-the-loop, PI implementation & test methodology

### C1 — Actual accepted precedent for HIL in process control
**Fakir, Brunini & Godoy (2014).** *Hardware in the Loop Simulation for Industrial Process Control*. [Technical paper](https://www.emersonautomationexperts.com/wp-content/uploads/2014/11/Hardware-in-the-Loop-Simulation-for-Industrial-Process-Control.pdf) · [Emerson article](https://www.emersonautomationexperts.com/2014/technologies/simulation/hardware-in-the-loop-simulation-for-process-control/). **W/R.**

**Locate:** Abstract and Section 1: real-time simulation of the process connected to real control equipment. The reported application uses a virtual process and real distributed control system. Benefits include safety, repeatability, and reduced development time/cost.

**Project anchor:** B100 p.5 and p.15 §2.2.1 minimum HIL product; p.13 P5 (physical-controller evidence missing); B200 p.4–7; B300 p.4 and p.6–8; slides 2, 6, 8, 12–14, 55 (industry analogues). TA038 uses Jetson (virtual plant) + ESP32 (real controller) + physical signal path. Not a pilot plant; no actual LNG instrumentation nor connectivity to Hammerfest.

**Defense line:** “Kami menguji interaksi perangkat kendali dan rantai sinyal fisik pada proses emulasi, bukan memvalidasi performa produksi LNG nyata.”

### C2 — Scaled laboratory validation is an existing practice
**Dirza, R., Matias, J., Skogestad, S., & Krishnamoorthy, D. (2022).** “Experimental validation of distributed feedback-based real-time optimization in a gas-lifted oil well rig.” *Control Engineering Practice*, 126, 105253. [Author PDF](https://folk.ntnu.no/skoge/publications/2022/dirza_cep_experimental/dirza_primal-dual-rto_experimental-rig_cep_2022.pdf). **W/R.**

**Locate:** Abstract: laboratory rig emulates subsea oil production network; §3.1 uses air/water instead of gas/oil per module reading log; §3.3 SIMC tuning. Benchmark against numerical-optimization RTO. This is physical experimental validation of feedback optimization, not a Hammerfest HIL installation.

**Project anchor:** B100 p.7 ref [25]; B200 p.7 comparative test reasoning; slide 55 context. Do not say “SOC has never been tested on hardware anywhere.” Scope the gap to the particular MFC/SOC studies under discussion.

### C3 — Why PI and SIMC are defensible (not just convenient)

| External source | Exact evidence | Anchor |
|---|---|---|
| Skogestad (2003), “Simple analytic rules for model reduction and PID controller tuning,” JPC 13, 291–309. [DOI](https://doi.org/10.1016/S0959-1524(02)00062-8) · [PDF](https://skoge.folk.ntnu.no/publications/2003/tuningPID/finalpaper.pdf) · [erratum](https://skoge.folk.ntnu.no/publications/2003/tuningPID/correction.pdf) **R** | p.291 §1 Step 2: first-order model yields PI; p.293 sampling contributes approximately h/2 effective delay; p.296 and Table 1 SIMC; p.306 §6.6 discussion. | B300 p.10; B200 p.13 S14–S15, S38; slide 14 and 47–48. Five loops (sh1–sh4, T_LNG), 100 ms scan; use FOPDT, τc=θ design. |
| Grimholt & Skogestad (2018), “Optimal PI and PID control of first-order plus delay processes and evaluation of the original and improved SIMC rules,” JPC 70, 36–46. [DOI](https://doi.org/10.1016/j.jprocont.2018.06.011) · [PDF p.44](https://skoge.folk.ntnu.no/publications/2018/grimholt-skogestad-jpc-2018-Optimal-PI-and-PID-control-of-first-order-plus-delay-processes/grimholt-jpc-pid-2018.pdf#page=9) **R** | §6.1, p.44, Eq.22 and Fig.11 trade-off: in analyzed settings, high-frequency input use can increase by factor 4–8 with PID vs PI. | B300 p.4/p.10; noise and actuator activity rationale; not universally true. |
| Cekdin, Juniar & Fadilah (2022), P/PI/PID heat-exchanger study, Przegląd Elektrotechniczny 98(10), 67–71. [PDF p.71](https://archiwum.pe.org.pl/articles/2022/10/12.pdf#page=5) **R** | p.71 Figs.7,8,9 (P,PI,PID) and conclusion: P offset; PI lower overshoot than PID in that simulation. | B300 five loop control rationale; example only, not v10 tuning validation. |
| Vasickaninová, Bakošová & Mészáros (2021), “Fuzzy Control Design for Energy Efficient Heat Exchanger Network,” CET 88, 529–534. [PDF p.532](https://www.cetjournal.it/cet/21/88/088.pdf#page=4) **R** | p.532 Table 2, Fig.5: PI cooling water 77.22 m³ vs PID 78.81 m³, but PID lower integral errors. | Shows trade-off; fuzzy type-2 wins in that study. Does not prove PI universally superior. |
| Skogestad & Postlethwaite, *Multivariable Feedback Control*, 2nd ed. **R** | p.183 delay limits bandwidth (approx. ωc < 1/θ); p.393 implementation error and disturbances contribute to loss. | B300 p.10; slide 17/34 timing. |

### C4 — What HIL should demonstrate and how representative it is
The external sources C1–C3 justify the method, not the team's performance. Project **anchors**:
- B200 p.7 §2.1.4: controller/model performance tests report results even if they fail; difference between paired runs on same model. S37 endpoint ±5% range and S38 time constant ±20%, pp.9,12–13; slides 31, 48, 51.
- B200 p.8 and p.10 S06 data-invalid/back-up ≤300 ms; B300 p.9 electrical/communications design; slides 17,34. Module §8.4 estimates analog broken-wire detection ~1.8 s, not compliant according to the current calculation. Hardware not yet tested.
- Same starting point, process disturbance, controller and configuration in baseline and injected-fault runs. Compare constraint violations (number, duration, magnitude), economic loss J−J*(d) when feasible, overshoot, settling, backup behavior and timing. A common model error may cancel approximately in a local paired comparison; different dynamics/nonlinearity or saturation can invalidate that cancellation.
- Current emulator time constants are roughly 6–67× faster than reference in module §8.4. S38 not yet satisfied. Do not say HIL makes the plant model inherently more accurate than SIL.
- Laptop PoC demonstrated software behavior only. Actual analog chain, latency, MCU behavior, and calibration have not yet been measured. A failed performance test is valuable evidence about limitations; a pass does not certify industrial safety or economic savings.

---

## 4. Priority B — Design methodology, instrumentation, datasheets and standards

### D1 — Engineering design and AHP
**Dieter & Schmidt (2009), Engineering Design, 4th ed.** **R.** Exact printed page locators from module: p.13 design iteration; p.283 AHP weighting; p.292 sensitivity of selection; pp.371–372 PoC and simulation/prototype roles; p.412 physical prototype when analytical modelling is inadequate; p.891 break-even under uncertainty.
**Anchor:** B100 p.18 AHP matrix (K1–K5), sensitivity tipping point K1>0.4885; p.23 conclusion. B300 p.7 Tables 1–2 A3 weighted decision (4.20, A5 3.60); slides 5,12. Scores are team judgments, not measurements or externally prescribed preferences.

**Ford & Coulston (2024), Design for Electrical and Computer Engineers.** [Open textbook copy](https://github.com/sundaysiagian/830102726/blob/main/course/textbooks/ford-coulston-2024-design-for-ece-cc-by-nc-sa.pdf). **R.** pp.33–34 verifiable, unambiguous, realistic, traceable specifications; p.122 stub substitute for unavailable/at-risk component. Anchor B200 §1.2 and Annex A/B; slide 9. Note slide 61 ref [32] lists 2008 edition; confirm edition before using the 2024 page numbers.

**ITB Capstone Design guide, October 2026.** [PDF](https://github.com/sundaysiagian/830102726/blob/main/course/pedoman-ta-capstone-2026-10.pdf). **R.** h.6 hardware content; h.10 document traceability and literature/expert support; h.12 iterative design (module locators). EL4090 PPA02 slide 24–25; PPA05 Engineering Specification and Verification; PPA03a/b AHP. Anchor: B100 p.15 minimum product; B200 p.4 and specifications; B300 p.4–7. These are course sources, independent of the team, not technical proof of build performance.

### D2 — External instruments: process error vs bench error
| Source | Exact place / support | TA038 anchor / caveat |
|---|---|---|
| Emerson Rosemount 214C RTD [manufacturer product family](https://www.emerson.com/en/measurement-instrumentation/products/rosemount-214c-temperature-sensor-family) **W/R** | Datasheet Table 6, class-B tolerance at −196 °C reportedly 1.28 K; verify actual element and rating. | WS4 Method error levels; B200 p.14 and s42. ±0.4 K is derived design requirement, not a sourced cryogenic sensor already meeting it. |
| Emerson Rosemount 3051 pressure transmitter, datasheet 00813-0105-4001 **R** | Reference accuracy 0.04% span as stated in B200 [13]; model/range conditions must be checked in original table. | B200 p.5 ref [13], p.13 error basis; s61 [25]. Not complete installed uncertainty. |
| TI **ADS1115** datasheet SBAS444E. [Manufacturer PDF](https://www.ti.com/lit/ds/symlink/ads1115.pdf) **W/R** | Electrical Characteristics p.5 in retrieved Rev E; 16 bits, 8–860 SPS, common-mode input impedance dependent on FSR. At ±4.096 V, LSB = 0.125 mV. | B200 p.5 ref [15], p.13 S08; B300 pp.10,12–13; s16–17. Resolution is not accuracy; analog absolute input limits are still determined by supply rails. |
| Microchip **MCP4725** DS22039D. [Legacy datasheet](https://ww1.microchip.com/downloads/en/DeviceDoc/22039d.pdf), [product](https://www.microchip.com/en-us/product/mcp4725) **W/R** | Electrical characteristics; p.15 resolution, DNL; p.16 Figs.4-2–4-4 offset/gain; nominal 12 bits, external VDD reference, max INL 14.5 LSB. B300 cites ±2% FSR gain max. | B300 p.12–13 (11-point calibration), s16–17. At 3.3 V DAC step ≈0.806 mV; 3.24 mV channel error is calculated, not datasheet guarantee. |
| Microchip MCP6001/2/4 [datasheet copy](https://ece-classes.usc.edu/ee459/library/datasheets/MCP6004.pdf) and TI LMV358 [datasheet](https://www.ti.com/lit/gpn/lmv358) **R** | Input common-mode and rail limits tables; exact table page not recovered. | B300 p.17; module §8.4 flags LMV358 as not equivalent at 3.0 V on 3.3 V supply. Verify before B400; don't promise it meets range. |
| Espressif ESP32 Series Datasheet [PDF](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf) **R** | B300 ref [13] specifies §4.9 tables 4-3,4-4,4-6 and table 5-4 (check revision); [DevKitC V4 guide](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/hw-reference/esp32/get-started-devkitc.html). | B300 pp.4–5, s35, s60–61; capabilities support selection; not proof of end-to-end deadlines. |
| NVIDIA Jetson Orin Nano [developer kit guide](https://developer.nvidia.com/embedded/learn/jetson-orin-nano-devkit-user-guide/index.html) and December 2024 Super boost technical blog. **R** | User guide power modes 7–25 W cited in B300 [12]. | B300 p.4 architecture and p.13 power budget; slide 12/18. Timing at 50 ms step still conditional on target-board measurement. |
| Lienig & Brümmer (2017), *Fundamentals of Electronic Systems Design*, chs.5–6. **R** | pp.120 (thermal enclosure rules of thumb), 151 (grounding), 155 (twisted-pair magnetic-interference reduction). | B300 pp.13–17; s17/35. 18 K passive estimate vs 15 K requirement is calculation; fan required and must be tested. |
| IEC 61140:2016 and IEC 60364-4-41; IEC 60529. **R: bibliography** | Electrical shock protection / extra-low-voltage basis and enclosure IP code. Exact clauses/editions not independently inspected. | B200 p.5 and B300 p.5; s61. Do not claim formal compliance or certification. |
| IS/IEC 60034-1:2004 [PDF](https://law.resource.org/pub/in/bis/S05/is.iec.60034.1.2004.pdf) **R** | Clause 5.5.3 PDF p.27: motor rated output refers to mechanical power at shaft. | v10 motor assumptions; contrast SATE Table 1 MWe label. |
| thinkstep AG (2017), *Greenhouse Gas Intensity of Natural Gas*. **R** | p.51 cited B200 [20]; verify fuel basis and emission factors before quoting. | B200 p.14 Table C1; slide 42, component of J. Not measured emissions. |

---

## 5. Rapid evidence retrieval during questions

| Examiner asks | Open external evidence | Open the project evidence |
|---|---|---|
| Why SOC, not PI alone or RTO/MPC? | A1 abstract/p.488; A9 abstract/pp.22,24; A10 Dirza 2024 p.1 | B100 p.18, slide 5 |
| Why 17 measurements, not fewer? | A5 Theorem 1; A9 abstract (measurement subset selection) | B300 p.6; s32; interface L71–87. Admit actual subset selection not independently justified. |
| Why active constraints, 4/3 remaining CVs? | A2 top-down procedure; A6 abstract; A8 p.1571 | B300 p.6; s7,32; v10 STATUS §3 |
| How choose backoff? | A7 abstract/PDF p.1; thesis Eq.3.15 | B100 p.19; B200 p.14 Table C1; s42 |
| Why LNG temperature −155 °C / SH ≥10 K? | A8 §3.4; B1 Jensen refrigeration Part II | B100 p.19 (SH); s7,42 |
| Why regulate composition with make-up? | B1 thesis p.144; B2 patent make-up/vent pages | B300 p.6; s32,35 |
| Are we representing Hammerfest precisely? | A8 model limitations; B3 industry context; B4 EOS comparison | B200 p.7 S37–38; s55; v10 STATUS §2 |
| Why HIL rather than simulation? | C1 abstract/§1; C2 abstract/§3.1; A9 assumed noise p.20 | B100 p.13–15; B200 p.4,7; slide 6,8 |
| Why PI, not PID? | C3 Skogestad p.291,296; Grimholt Fig.11 | B300 p.10; slide 14 |
| Where did 281.4 USD/h come from? | A7 robust setpoint concept, A5 implementation error, D2 instruments | B200 Table C1 p.14; slide 42; WS4 table. **Own simulation, not paper.** |
| Why ADC/DAC, calibrate, and use real wires? | D2 manufacturer electrical characteristics, C1 | B300 pp.10,12–13, slide 16–17,35 |
| What is the actual product / what's been proven? | C1 HIL; D1 prototype/verification | B100 pp.5,13,15; B200 p.4–7; B300 pp.4,6,7; slides 6,24. Hardware results not yet available. |

### Non-negotiable distinctions for the seminar

1. Literature can justify method and design direction; it cannot validate our own numerical results.
2. Refer to T_LNG −155 °C and SH 10 K as **model/published-study constraints**; no source here certifies the real compressor's operating envelope.
3. B100 is choice of SOC; B200 specifies the HIL instrument; B300 designs it. Neither HIL nor the laptop PoC is a physical LNG plant.
4. No external reference fixes H, the 17 sensors, R1/R2 switching threshold, exact FF make-up source, or tested backoff for TA038. The team's selection, simulation and future verification are separate evidence.
5. Don't add the loss scenarios or label them savings. The error realization behind the 281.4 USD/h result differs between slide 42 explanation and the program, so report it as modeled and check the specific script before defending the sampling.
6. As of the final proposal records, no measurements exist from the completed hardware; no validation against actual Hammerfest operating data. Do not claim a TRL achieved that has not been demonstrated.

### Source-recovery note

The original prior-chat source list could not be retrieved. To finish a strictly verbatim audit of yesterday's citations, provide the prior chat transcript. To turn all R entries into fully verified primary-source evidence, open the indicated original PDF page(s), confirm citation/figure/table number against that edition, and replace any remaining unspecific locator. This document intentionally leaves unverified page details blank rather than inventing them.
