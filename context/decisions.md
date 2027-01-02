# Decisions log

Newest first. Each entry: date, decision, why, source (feedback file or paper).

## 2026-12-15 (night) — realignment: composition is the core; per-equipment method; PR; repo cleaned

Bennaya, after reading the full WhatsApp group chat (`context/feedback/whatsapp-group-chat.txt`) with Claude.
Read `LESSONS.md` for the why.

- **Core objective restated.** Refrigerant composition is an operating variable, moved through the
  three ratio controls FF-1/FF-2/FF-3. That is the edge over Jensen & Skogestad 2006, who fixed it
  (Pak Risvan 3 Oct and 14 Nov; B100 rev 2 already promised "composition changed via add/remove
  ratio"). Every model so far (site JS, optim/mfc, v0.8, v0.9, v10) held composition fixed. That was
  the main drift.
- **Method.** Pak Risvan's 12 steps for every position on the P&ID, by ID/tag: 35 process units, 3
  motors, 3 ratio-control loops. Per-position cards, not one template per type.
  - **Full 12 steps** where cost is a concern (the unit or subsystem has an MV that moves the cost).
  - **Steps 1–3 plus checks** for drums, separators, the mixing point and the accumulator.
  - Unit costs are added where they separate. Otherwise the units are merged into a subsystem with
    a new cost function (4 Dec).
  - Ratio controls sit inside the subsystem of the loop they feed (8 Dec).
  - Per-position models are split out of model v10's equations, not rebuilt.
- **EOS: Peng-Robinson** for all Hammerfest work (Bennaya confirmed; Pak Risvan 28 Nov). SRK only for the
  J&S 2006 benchmark replay.
  - **Correction**: the 15 Dec (afternoon) entry below and the old AGENTS.md call v10 "SRK". v10's
    plant model runs `choose('PR')`; SRK is used only in its J&S benchmark replays.
- **Entry files.** `LESSONS.md` (must read first) and `CONTEXT.md` (full context) at the root.
  HANDOFF.md and AGENTS.md moved to `context/history/`. AGENTS.md is now a pointer. CLAUDE.md holds
  the site rules and pointers.
- **Deleted** (in git at 7fa383f): `model/gpt-v0.8`, `model/v09`, `reference/gpt-v10-delivered`,
  the B200-002/B300-001 drafts, `submissions/b200-001.pdf`, and the invalid composition test.
  - Kept: v0.8's source lists (`context/sources-gpt-v08/`) and v0.9's 12-step notes
    (`context/history/`).
  - `optim/mfc` stays, because the equipment code uses it (equipment 01: `downstream.py`; 02: `results/op.json`). Correction 16 Dec: v10 itself runs on its own copy, `model/v10/optim/mfc`.
- **Added**:
  - the WhatsApp chat;
  - Jensen & Skogestad 2009 (DOF), the Jensen 2008 PhD thesis, the Linde CWHE and PFHE brochures;
  - the Monev slides;
  - the 2026 B100/B200/B300/logbook templates;
  - Ford & Coulston 2024 (CC BY-NC-SA);
  - the B100 digest;
  - the 15 Dec research note.

  The commercial textbooks are indexed in `course/textbooks/README.md`, not stored.
- **Plan.** Phase 1 tidy-up (done), Phase 2 per-position models with composition, Phase 3
  B200-002/B300-001 rebuild. Details in CONTEXT.md §15.

## 2026-11-28 (afternoon)
- **Step 1 done: Verheyleweghen's model runs in CasADi + IPOPT and reproduces his thesis**
  (economic optimum and COP-max optimum, values and active bounds). Multi-start: single
  optimum in the sampled range. Shown on the Model page. Code: optim/vh2015/.

## 2026-11-28 (Risvan's answers, feedback/2026-11-28-risvan-answers.md)
- Product boundary and the two-SWHE / three-stream reading **confirmed**.
- **System 27 = nitrogen removal.** Its stream into the PR line is liquefied product
  without N₂; model composition = feed with N₂ taken out (C₁ 0.913, C₂ 0.059, C₃ 0.028).
- **Ratio-control outlet still to identify** (where excess refrigerant leaves each loop).
- **Way of working (his advice):** start from a model that runs (Verheyleweghen's
  two-stage refrigeration code, `reference/verheyleweghen-2015-matlab/`), understand it,
  then move parameters step by step toward the actual plant (continuation), instead of
  starting from actual plant parameters.

## 2026-11-28 (27 Nov corrections, see context/spec-2026-11-27.md)
- **Model boundary ends at the subcooling SWHE outlet.** Scrub column, NRU, end flash
  and LNG expander removed from model and P&ID.
- **Precooling split into NG precooler and refrigerant precooler**, PR at MP and LP in
  each, split by duty; pinch checked per core (lowest: NG precooler LP, 0.39 K).
- **Flash separators reported** (β, vapour/liquid flows and destinations) and automatic
  phase checks at valve inlets, compressor suctions and PR condenser outlet.
- **Three ratio controls**: NG → LR at the liquefaction SWHE, NG → SR at the subcooling
  SWHE, System 27 → PR. One valve per ratio, on the make-up line.
- **Stream map page** (P–T loops, heat and power per unit, energy balance closure).
- Gate vs Jensen & Skogestad 2006 passed: 10.860 vs 10.896 MW.
- **Every unit has a balance sheet** (29 units + expander, power island, 3 ratio
  controllers): inlet and outlet streams with T, P, mol/s, kg/s, phase, composition, h,
  and the balance equations with the numbers substituted. Same sheet opens when a unit
  is tapped on the P&ID. Optional stream T/P labels on the P&ID lines.
- Touch devices (iPhone, Android): tap instead of hover, drag to pan, pinch to zoom.

## 2026-12-03: SRK vs Peng-Robinson (Risvan asked why SRK)
- thermo.js has Thermo.setEOS('SRK' | 'PR'); default SRK, site results unchanged.
- tools/eos_compare.py (CoolProp reference EoS; GERG-2008 for mixtures) -> data/eos_compare.json,
  shown on the Model page, "SRK or Peng-Robinson".
- Findings: dew/bubble points within ~1 K both (PR 2.3 K at SR bubble, 2.2 bar); Psat PR 1.4 %,
  SRK 2.3 %; LNG density at -155 C SRK -0.6 %, PR +12 %; NG at -75 C SRK -9.6 %, PR +0.6 %;
  NG duty feed->LNG SRK +1.35 %, PR -0.88 %; base-case power PR 10.535 vs SRK 10.860 MW (-3.0 %).
- Same Tc, Pc, omega, Cp0 and kij for both (kij are SRK values, assumed for PR).
- Reason we use SRK: Jensen & Skogestad's model is SRK and our validation is against it. Not
  because SRK is more accurate. Open: which package the plant (Equinor) uses.

## 2026-12-02: teammate's equipment explainer merged into the Equipment pages
- Source: teammate's standalone HTML "Mesin-mesin kilang MFC Snøhvit" (Indonesian; same thermo/model/flowsheet code).
- Kept (new, not on the site before): cutaway drawing per unit with numbered parts (src/cutaway.js),
  per-unit "inside" steps with live numbers, "for the optimisation" line, path on the phase diagram
  (compressors, seawater coolers, valves), y/x bars for drums, superheat bars for suction drums.
- Dropped as overlap: KPI strip, overview flowsheet (the P&ID does this), in/out tables and worked
  balances (unit sheets), equations (eqx.js), composite curves (live calc widget), expander and
  GTG tables (calc widgets), sliders (Case and model controls).
- Translated to English, site palette and fonts, no drop shadows or grid paper; animations only
  without prefers-reduced-motion; hotspots tap on touch, hover on desktop. Numbers follow the case
  menu (base / optimum / lower bound).

## 2026-11-28 (evening): equation-oriented MFC model and optimisation (optim/mfc/)
- **SRK in CasADi** (optim/mfc/srk.py, eo.py): state blocks V, L, 2P, dew, bub. Checked
  against thermo.js at 240 points (max |dH| 3e-4 J/mol, |dS| 8e-7 J/mol/K):
  `python3 -m optim.mfc.tests.check_states`.
- **Whole MFC as one EO model** (optim/mfc/mfc.py): section energy balances, valves, dew
  points (superheat >= 10 K), compressors (eta 0.9), PR mixing, each section in N = 32
  equal-duty intervals. Reproduces the site model at the base case (10.8604 MW, flows,
  approaches). Every optimum is re-run in the site model at the same decision variables
  (optim/mfc/js/bridge.js) and agrees to 1e-4 MW.
- **Phase regimes**: each state has a fixed kind from the site flash at the current point;
  trust-region steps; a state crossing a dew/bubble point gets a validity constraint
  (T <= T_bub or T >= T_dew), stops on it, and switches regime next step. A step is
  accepted only if every state agrees with the site flash. The general complementarity
  flash ('any') gave spurious single-phase solutions and is not used.
  IPOPT bound_push must be tiny (1e-9), otherwise near-zero vapour fractions are pushed off.
  Root-type (inflection) tests are dropped for dense single roots near the critical region.
- **Two problems**:
  1. Operation of the given plant: UA of each section <= base-case UA (sum dQ/LMTD,
     Chen). Optimum 10.708 MW (-1.4 %). Active: 4 superheats, 4 UA, PR Pl = 2 bar, LNG -155.
     Close to Jensen & Skogestad's active set (they also have LR, SR Pl = 2 bar active).
  2. Area-free bound, dT >= 0.9 K at every node (0.9 = smallest base approach, [assumed]):
     10.071 MW (-7.3 %) but needs ~2.5x the plant's total UA. Cycles released one at a
     time (PR, LR, SR) as continuation.
- **Composition support fixed** within the optimisation (PR has no N2/C1, LR no N2, SR no
  C3), as in the base case. `allcomp=True` exists to test adding them (not yet run).
- **Multi-start** (area-free problem, N = 16): starts that converge reach 10.070-10.071 MW,
  the same optimum as from the base case; two starts stopped early (old code, before the
  dense-root fix).
- Site: Model page, section "MFC model in CasADi + IPOPT"; Case menu has "Optimal operation"
  and "Lower bound" (data/eo.json from `python3 -m optim.mfc.summary`).

## 2026-11-28
- **Website hosted on Vercel from this private repo**, link handed to Pak Risvan in
  person. Why: supervisors can follow changes live without PDFs. He agreed.
- **Repo is the project memory** (CLAUDE.md + context/). Why: avoid rebuilding
  context every session.

## Supervision 1 (Sep 2026, context/feedback/bimbingan-1-notes.txt)
- Understand liquefaction first: why 3 stages (no single cycle reaches −162 °C), the
  limits of each cycle.
- **Model before choosing CVs**; start with one cycle (compressor, cooler, JT/expander),
  then two, then three. Base it on Verheyleweghen & Jäschke's simple model.
- Objective: LNG output valued per MMBtu (9 USD), cost mainly compressor energy.
- Keywords he gave: objective function, estimator, controllability, observability,
  Skogestad's Multivariable Feedback Control.

## 2026-11-27
- **Added Method menu** based on Skogestad (2000, 2004), APC1/APC2/Course 1 slides,
  Jacobsen & Skogestad (2011), Dirza & Skogestad (2024).
  Why: scenario-based methodology was criticised as wrong.
- **Scenarios reframed**: not a way to find the optimum or control structure (they
  miss region borders and local/global optima); valid as disturbance set D for loss
  evaluation (CVs fixed) and as the B500 test set.
- **Active-constraint region map** by border search (bisection on seawater
  temperature) instead of a 27-point grid.
- **Constraints inside the optimiser**, not audited afterwards. Source:
  feedback/2026-11-earlier-risvan-notes.md.
- **Presentation order**: goal → problem → method → result; graphs over tables.
  Same source.
- **Grid power set to zero**, compressors powered by on-site gas turbines burning
  plant gas. Same source.

## 2026-12-07
- **Equipment 4 and 5 kept separate** (Bennaya's decision, in chat). The 2+3 merge rested
  on NG1A and NG1B boiling the same PR into one compressor train at two suction
  pressures, so W_PR(P_MP,P_LP) cannot be split. NG2 and NG3 are distinct exchangers
  with separate refrigerants and separate compressor trains, so W_LR and W_SR are
  additive given the interface temperature. The series coupling (SR cooled inside NG2;
  NG entering NG3 at NG2's outlet) is handled by step 7's k_down price, the same way
  the precooler is coupled to NG2 and was not merged with it.
- **Jensen (2003) Table E.5 stops at NG1B.** There is no plant stream table for NG2 or
  NG3. Equipment 4 therefore keeps from the plant basis only the three hot flows, the
  -53 C inlet and the Table E.1 compositions; its outlet temperature, LR low pressure
  and superheat have no plant source.
- **LCHX outlet temperature is computed, not assumed**, by closing the LR cycle
  (evaporating flow = circulating flow of Table E.5): -74.04 C, against J&S 2006's
  196.1 K and our MFC model's 197.27 K. The liquefaction compressor then comes out at
  1.995 MW per kmol/s of feed against J&S Table 1's 2.128 MW (-6.2 %), with no fitting.
- **Equipment 4 has one MV**, the LR low pressure (the LIQ cycle has a single boiling
  level). Raising it always saves compressor work, so there is no interior optimum: the
  UA of the exchanger is the active constraint. See HANDOFF section 11.

## 2026-12-08 — precooler k_down corrected, and what it exposed

`k_down` was 1782 kW/K from pairing an all-streams numerator with an NG-only divisor. PR's hot
side ends at NG1B, so it carries nothing downstream. Corrected to **933 kW/K** (2.103 MW/K over
COP 2.254). That moved the optimum from the interior onto the C1/C7 corner, which then exposed
three defects in code that had never run at a boundary: C7 absent from the NLP; C7 evaluated at
zero driving force, where the bisection returns a spurious branch; and a golden search on a
J(P_LP) that is not unimodal, because the pinch jumps from the cold end to the warm end between
3.90 and 3.95 bar (confirmed physical: N 200 -> 1600 changes J by < 1e-4 MW).

Optimum is now P_MP 8.6997 / P_LP 4.0000 bar, J 48.558 MW, with C1 and C7 both active. SOC
collapses to active-constraint control: the P_LP row of F is exactly zero, so holding P_LP is
exactly optimal and the nullspace combination reduces to P_LP itself.

**Decision on how to present the Statoil comparison.** Back-off from C7 costs about 1.2 MW/bar,
and Statoil's 3.3 bar corresponds to a warm-end approach near 5 K, a normal margin for a large
SWHE. The 1.17 MW difference is therefore mostly our assumed 1.0 K approach, not recoverable
loss, and the document says so rather than claiming a saving. Establishing the real warm-end
approach is now the open question for this equipment, ahead of any CV selection.


## 9 Dec 2026 — precooler on the full-plant cost and the 75 % basis (audit 8 Dec, fix order b-f)

Replaced the linear k_down by the full-plant downstream cost: T2 held in `optim/mfc` (k = 2), LR + SR
re-optimised, scaled x 10.107 x 1.2, quadratic fit, slope 1409-1450 kW/K. Compressors at Jensen
2003's 75 %. The optimum moves from the C1 + C7 corner to an interior P_LP: P_MP 8.6999 / P_LP
3.5844 bar, J 60.105 MW, only C1 active (0.517 MW/K). Reason: along C1 the compressor saving per K
of T2 falls from 1.83 to 1.30 MW/K while the downstream cost per K stays at 1.41-1.45; they cross
at T2 -50.75 C. The linear price (1120 kW/K at 75 %) lies below the saving everywhere, which is
why the 8 Dec result sat at the corner; the flip is between 1250 and 1300 kW/K.

Consequences. The 1 K warm-end approach no longer decides anything (C7 inactive up to 3 K).
Statoil's 3.3 bar is 0.125 MW above the optimum and corresponds to a ~6 K approach. SOC: F_LP is
the best single CV (worst loss 0.012 MW); structure T1 -> P_MP (C1) and F_LP -> P_LP, SIMC tuning.
The 8 Dec "1.17 MW is the approach, not recoverable loss" statement and the "large SWHE" wording
are withdrawn (NG1A/B are PFHE).

## 9 Dec 2026 (night) — equipment 4 steps 9-12 on the full-plant SR cost

SR cost from `optim/mfc/downstream.py --k 3` (T_out of NG2 held, SR re-optimised), cubic fit; strongly
convex (0.6 -> 2.8 MW/K). With it J(P_low) has a minimum just past the 1 K approach limit, so the
optimum sits on C5' at 2.775 bar (J 25.808 MW vs 31.473 at the 2 bar design). A linear price can only
give a bound (flip 1.70 MW/K), which is why the 8 Dec result sat at the feasibility edge.
The C5' bound moves with the inlet temperature only, so the active set changes across disturbances
(15 of 27 on C5'). Decision: selector structure, T_out controlled with a min-selector override from
the warm-end approach (>= 1 K) on the P_low setpoint; worst loss 0.239 MW, no infeasible case. The
nullspace combination was computed where C5' is active and is not used.

## 10 Dec 2026 — equipment 4 on the NG3 cost; equipment 5 steps 1-12

Decision (Bennaya, 9 Dec, recommended option): equipment 4's downstream cost is the SR compressor power at
NG3's optimum from the equipment 5 model (Jensen 2003 basis), not `optim/mfc` (J&S basis). Reason: the
NG3 model closes on three plant numbers (P_low about 3 bar, receiver -157 C, motor 65 MWe), while
`optim/mfc` carries J&S's SR (47.3 bar, 5.9 % N2). The NG3 slope is 2.4-4.3 MW/K, above the 1.7 MW/K
flip of equipment 4, so NG2's optimum returns to the 2.0 bar design (C1). The 65 MW SR motor becomes a
plant-wide constraint on the NG2 outlet (C7, 0.046 bar above the optimum), and the SR motor limits
throughput to about 1.016. Equipment 4's SOC structure is now active-constraint control: P_low at 2 bar
with a W_LR <= 32 MW override (max-selector); the 9 Dec T_out + dTw selector is withdrawn.

Equipment 5: only C1 (T_LNG -155 C) active at 2.27 MW/K; the free DOF is controlled through the
warm-end approach with a superheat >= 10 K override; worst loss 0.024 MW. Open: NG2 and NG3 do not use
the same SR flow (464 vs 632 t/h); recommended next step is one cold-end closure (HANDOFF section 13).

## 15 Dec 2026 — integrated model v0.9 (model/v09)

Basis taken for the B200–B300 document: the integrated fixed-area model v0.9 on the v0.8 code.
Superheat floors 10 K at B, L, S (sourced) replace v0.8's 2 K; the v0.8 areas are infeasible with them,
so areas were re-sized at a 3 K design pinch. PR discharge pressure is a degree of freedom limited by
the PR condenser. SOC (provisional): Pm + subcooler warm-end approach (2.40 K, back-off), worst loss
20.9 kW. Details: model/v09/README.md.

Correction, same day (re-check against the supervisor's notes and the reviewed P&ID): v0.9's "R1 =
LR/NG, R2 = SR/NG, R3 ethane make-up" is not the reviewed ratio-control design. The reviewed design is
FF-1/FF-2/FF-3 as make-up lines that set loop composition, with outlets still to identify (28 Nov
answers). v0.9 is a cross-check, not the defensible basis, until P1–P12 in AGENTS.md §6 are closed.

## 15 Dec 2026 (afternoon) — model v10 is the basis; phase-regime correction; SOC by regions

- Basis for the B200–B300 document: `model/v10/` (CasADi + IPOPT, SRK, Hammerfest scale), replacing v0.9.
  It follows the supervisor's 12 steps and the method chain VH2015 → J&S 2006 → Hammerfest.
- Correction: the first v10 optimum (142.597 MW) held the SR at its bubble point at the LCHX outlet, an
  artefact of a fixed two-phase state block. With regime switching the optimum is 139.82 MW,
  18,259.21 USD/h; an independent regime-free formulation agrees within 4.6 USD/h (0.025 %).
- SOC structure: active constraints controlled (selectors for region changes); two unconstrained
  directions controlled by measurement combinations H (exact local method) per region. Loss with the
  benchmark noise of Verheyleweghen & Jäschke is at most 3.47 USD/h over 29 disturbance cases. The
  cost of measurement error on the active constraints (back-off) is reported separately with shadow
  prices; the LNG outlet temperature dominates.
- Ratio control: FF-1/FF-2/FF-3 stay the reviewed make-up lines; a constant make-up ratio cannot hold a
  composition other than the source's, so steady demand is zero without losses, and make-up is
  inventory-driven with an analyser trim. Open question for the supervisor: meaning of "50-50".


## 16 Dec 2026 (night) — Phase 2c: refrigerant composition as an operating variable

Code `model/v10/composition.py`, `composition_run.py`; results `model/v10/results/composition_*.json`;
document `equipment/06-ratio-control-composition/komposisi-refrigeran.pdf` (checkpoint 2).

- J*(x) = v10 operation optimum (mode I, fixed UA) with the refrigerant compositions x given. Each point is
  a model rebuilt at that composition, started from the neighbouring optimum (continuation), with guards
  added and released by the rules of regime.py; valid = site flash agrees, PR liquid at the condenser,
  power cross-check < 1 kW. A fixed-kind model with composition moved by bounds failed for LR moves.
- Base (Jensen 2003 compositions): 18,259.21 USD/h, 139.819 MW. All five composition directions inside
  the present components point the same way: heavier refrigerants are cheaper (PR more C3; LR less C1,
  more C3; SR less N2, more C2), the direction of the Jensen & Skogestad (2006) optimum.
- Composition optimum, components of each loop free (5 directions): 18,147.14 USD/h (−112.1 USD/h,
  −0.61 %), 138.961 MW. Per loop: PR −32.3, LR −6.2, SR −70.3; sum −108.8, so the loops are nearly
  separable in composition (4 Dec rule). IPOPT and the grid (contours, steps 9–11) agree per loop.
- System 27 stream = liquefied product without N2 (Pak Risvan 28 Nov) = v10 feed without N2
  (0/0.9636/0.0286/0.0078) [ASUMSI: NRU removes N2 only]; `basis.S27` and the stream map changed from the
  J&S-based 0/0.913/0.059/0.028. No effect on v10 numbers (make-up flows are zero there).
- Make-up directions with an outlet at loop composition: every P&ID source is methane-rich, so J* rises
  along every direction: per 0.1 % of the inventory replaced, FF-3 +10.7, FF-1 +0.6, FF-2 +1.0 USD/h.
  The optimum of the ratio controls is the minimum make-up (θ ≥ 0 active); the heavier optimum needs a
  C2/C3 source or a light-end outlet, neither on the reviewed P&ID. Proposed for B200/B300 pending Bennaya.
- When the PR composition is free inside an optimisation stage, pr.cond (a pressure computed for the
  stage's starting composition) is released and the condenser outlet is guarded liquid (same condition
  at dPsw = 0.5 bar). A 0.3 K guard margin cost about 22 USD/h, so the margin is 0.001 K.

## 16 Dec 2026 (morning, Bennaya away from Pak Risvan until 14:00)
- Open assumptions settled from public sources, most defensible value each, no questions to Pak Risvan
  (Bennaya's instruction): `context/research/2026-12-16-hammerfest-assumptions.md` (A1–A14). Model basis stays
  Statoil design data (Jensen 2003); as-operated Hammerfest facts are validation or sensitivity cases.
  FF-3: base case zero flow as in v10; two readings recorded (Pak Risvan: liquefied product without N2;
  public sources: PR return from System 26/27 users). To confirm at 14:00.
- Composition is movable in practice (component make-up from on-site C2/C3 and the ASU, plus vent and
  drain valves): the composition optimum of komposisi-refrigeran.pdf is reachable. That document's
  conclusion is to be revised (cluster E/F).
- Every source used this session is in `papers/` (public documents) or in W15\Sources (magazine
  articles), indexed with the page of each claim in `context/papers/README.md`.
- Mode I corrected. The stored regime guard RPC-LP.sr5 = V! (SR vapour at node 5 of the LP refrigerant
  precooler) held the optimum at the SR dew point, and RPC-LP.lr5 at the LR bubble point. With SR allowed
  two-phase there (site flash agrees), J* = 18,254.657 USD/h (was 18,259.205), W 139.784 MW,
  12 active constraints (the two guards drop out), 4 unconstrained directions: PR 2, LR 1, SR 1.
  Stored in model/v10/results/mode_I_released.json; loops.py starts from it. soc.json, the robust SOC,
  B200/B300 numbers and the composition study were computed on the old point: redo in cluster E/F.
- Cluster B (PR loop) and C (SR loop) on v10 at the corrected point: `model/v10/loops.py`,
  `equipment/tools/loopdoc.py` → `equipment/07-pr-loop/`, `equipment/08-sr-loop/` (PDF, panduan, naskah).
  Neither loop is separable with a linear interface price: PR through T_ng,2 (two-way interface); SR because
  F_SR is locked by the shared exchangers' heat balances and, with the other loops' limits released, SR alone
  picks P_SR,h = 58.86 bar while the plant keeps the 60 bar bound active (about 9.8 USD/h by its shadow price).
  Both are optimised inside the plant model. SOC (plant-wide, 4 free directions): T_ng,2 and F_PR,LP/F_ng (PR),
  T_ng,3 (LR), P_SR,m (SR; T_SR1,2 equal, pressure measured directly); worst nonlinear loss 22.3 USD/h.
- Plant data check (results/loop_sr_opcheck.json): SR liquid at 43 barg, -151 C expanded to 4.1 bara gives
  -156.7 to -156.8 C (expander, eta 0.81-0.89) with the as-operated SR composition, against -157 C reported for
  receiver 25-VD-114 (Havtil 2023, p. 10); the design composition gives 3-5 K warmer. Peng-Robinson and the
  reported composition agree with the plant data. With the design composition the suction pressure of the plant
  (4.1 bara) is not reachable: SR after the valve is warmer than LNG at -155 C.
- Method and software papers downloaded as author copies (Alstad 2009, Halvorsen 2003, Alstad 2007, Jacobsen 2011,
  Skogestad 2003 SIMC and 2004, Jensen & Skogestad 2007 I/II, Dirza 2024 x2, IPOPT and CasADi preprints).
  Bauer (2012) stays out: ResearchGate refuses scripted downloads.
- Cluster D (LR loop) on v10: `equipment/09-lr-loop/` (PDF, panduan, naskah). Prices on T_ng,3 and F_LR are zero at the plant
  optimum (LR power fixed by its motor limit, the other loops' power stationary); with the other loops' limits released LR alone
  lowers P_LR,h to 19.57 bar and F_LR to 5,478 mol/s and the plant cost rises 22.1 USD/h: LR stays in the plant model. CV for the
  LR direction T_ng,3 (worst nonlinear loss 22.3 USD/h; P_LR,h 40.0). LR motor limit: 37.5 USD/h per MWe (31/33 MWe re-optimised:
  +40.0/-35.0). Open, for E: the 32 MW rating read as shaft power (IEC 60034-1, 5.5.3) instead of electrical power lowers J* by
  about 35 USD/h; changes the base point of every subsystem.

## 16 Dec 2026 (late morning) — cluster E: plant-level redo at the corrected point
- Bennaya (08:46): motor ratings read as shaft power (IEC 60034-1, 5.5.3). `plant.RATING_AT_SHAFT = True`: the motor
  variable stays electrical power, its bound is rating / 0.97.
- regime.derive rule 3 (release a binding guard to 2P from the guarded optimum; keep if converged, flash agrees,
  J lower) and the regime-free cross-check started from the regime optimum. Pipeline (run_all) rerun:
  mode I J* = 18,219.95 USD/h (was 18,254.66 with the electrical reading), W 139.519 MW, same 12 active
  constraints, cross-check 18,219.94 (ok). RPC-LP.sr5 release worth 1.6 USD/h at this point.
- Redone at the new point: validation (RGA, closed loop, multistart, borders), dynamics, robust SOC (benchmark,
  instrument, design), regions, figures, status; composition study; PR/SR/LR loop documents; v10 update pages
  for the unit studies 01, 02, 04, 05 (02/04/05: steps 4-12 live in the loop documents; 01: downstream price
  recomputed with v10).

## 16 Dec 2026 (evening) — cluster F: B200/B300 at the new mode I
- All model numbers in B200/B300 come from `context/b200-b300/build/angka.py`, which reads model/v10/results; the
  composition disturbance ranges (2.0–25.2 and 122.2–190.0 USD/h) are copied from equipment/06 with the file named.
- Error-budget sweep rerun at the new point: T_LNG 0.4 K (= design level) back-off max 147.9 USD/h (0.81 %), random sign
  max 281.4 (1.54 %); 0.6 K random max 417.2 (2.29 %, over 2 %); 1.28 K back-off 432.4 (2.37 %). The 0.4 K requirement stands.
- Robust SOC at the new point has 23 valid cases of 33 (10 without a valid reference optimum: seawater 3 °C and feed −3 %
  alone) and two regions (R1 20 cases, 12 active, 4 free; R2 3 cases, SR stream leaving RPC-LP at its dew point, 3 free).
  B300 names them R1/R2 (were R0/R2/R21 at the old point). The 10 cases are reported in B200 L4 and B300 L6.
- SP1 gains (d) FF-1/2/3 at minimum make-up and (e) composition held within 0.2 % J_opt of J*(x*(d)) when the component
  sources are confirmed [ASUMSI] (0.2 % = one tenth of the B100 budget; model at most 0.14 %). B300 M3.7 holds x*(0) with a
  slow PI on the key fractions; I2 grows to 92 B with three component make-up rates.
- Text: plain Indonesian in the B100 style, terms defined in words at first use, each spec split into lead/target/reason.

## 17 Dec 2026 (early morning) — slides for the 17 Dec presentation
- Bennaya (16 Dec 21:57): slides following the B200/B300 structure and the Monev draft-13 design; every sentence defensible
  from what is on the slide; traceability back to the Monev P/O/N. Built as a Slides artifact (37 slides), generator in
  `context/b200-b300/deck/`.
- SP1 accuracy argument made exact (B300 3.2.4, talk script): by SP1 as defined, (b) L_BO ≤ 2 % and (c) the random-sign
  mean ≤ 2 % hold up to T_LNG 0.8 K (1.48 %; mean 1.34 %); the class-B element at −196 °C (±1.28 K) fails (b) at 2.37 %.
  The design keeps T_LNG ≤ 0.4 K so that the random-sign worst case also stays under 2 % (1.54 %; 2.29 % at 0.6 K).
- Figure labels brought in line with the B300 text: level-0 and level-1 diagrams 17 setpoints (I2), flow chart 3–4
  values of c and the PR motor override, level-1 diagram points to Gambar 3 for the state machine. B300-001 rebuilt (17 pages).

## 17 Dec 2026 — B200–B300 presentation feedback (academic supervisors)
Notes verbatim in `context/feedback/2026-12-17-presentasi-b200-b300-catatan.md`; deck in `submissions/b200-b300-draf-06.pptx`.
- Specs must describe the device (the control system prototype): accuracy, sampling rate, error, overshoot and the other
  control-performance variables, size, weight, power source, portable or not. Operating-cost specs are hard to verify and
  company-dependent: move SP1 (economic loss) to the back as an estimated impact / discussion, not a spec.
- Targets must be achievable by a TA prototype, not industrial/military grade; give ranges (e.g. seawater 8–10 °C, not 9 °C),
  use loose limits where safe (e.g. SP7 mass balance ≤ 5 % rather than ≤ 0.1 %). Make two versions: ideal (for Pak Risvan)
  and the TA version that will be assessed. Every number written must be exactly what is tested.
- One spec per row, one number per row (split SP8b and SP8c; data loss separate). Quantitative wording only
  ("harus mengurangi gas masuk" → by how many %). Clarify what "sanggup 107.8 %" means and who asks for 110 %.
- The capstone needs real hardware: the plant is modelled, the hardware is the controller; an embedded device sends the plant
  data or model (not an ordinary computer).
- Title: "sistem kendali", not "variabel kendali". Focus on building the control system, not on SOC. Seawater temperature is a
  disturbance, not a control variable. Simplify the plant model.
- Separate Pak Risvan's research (simulation) from the team's prototype.
- Slides: B100 recap at most 5 slides (problem formulation, needs, constraint analysis, solution alternatives).
  Diagrams: data on the arrows, systems in the boxes.

## 18 Dec 2026 — the capstone product becomes an SOC test bench
- Bennaya, after the 17 Dec notes: the product is a two-board hardware test bench (plant board with a reduced System 25 model,
  controller board running the SOC structure with FF-1/2/3) that measures how much SOC saving survives on real controller
  hardware. Model v10 and the robust SOC are inputs (Pak Risvan's research side), not the product; not changed for B200–B300.
- Full brief and reasons: `context/decisions-2026-12-18-testbench.md`. Pak Risvan's validation of the reframing: pending.

### 18 Dec 2026 (later): plant board runs the near-ideal dynamic model
- Bennaya: the plant board runs the near-ideal dynamic plant model (`model/emulator/`, WS5), not tables.
- New spec S42: model speed ≥ 10× real time at the S04 step (TA), ≥ 20× (Ideal); knock-out in the plant-board selection.
- Plant-board matrix gets a model-fidelity criterion; Jetson Orin Nano Super Dev Kit (milik tim, Rp0) is the plant board,
  Pi 3B is the alternative only if the emulator meets S42 on it.
- S36 power ≤ 30 W (TA) / ≤ 20 W (Ideal); S39 supply = Jetson's own DC adapter + 5 V for the ESP32. S01–S04 read
  "model dinamik mendekati ideal", accuracy targets against v10 unchanged. BOM Rp1.341.500.

### 18 Dec 2026 (later): title and draft numbers
- Bennaya chose the title *Alat Uji Hardware-in-the-Loop Sistem Kendali Self-Optimizing untuk Kilang LNG Hammerfest (Snøhvit)*.
- Small Raspberry Pi removed from the design; plant board Jetson, Pi 3B alternative only if it meets S42.
- Decks numbered as drafts: `submissions/b200-b300-draf-06.pptx` (17 Dec as presented), `-07` (first 18 Dec deck),
  `-08` (current, title above).

## 18 Dec 2026: B200–B300 drafts 21 and 22 from the 13 audits
- All 13 audits applied one after another (notional drafts 9–20), built as draft 21; checked against the 17 Dec meeting
  notes and Pak Rahardian's notes, built as draft 22 (58 slides, PDF offline copy). Record:
  `context/b200-b300/deck21/CHANGELOG.md`, decisions and research log in `context/b200-b300/deck21/DECISIONS.md`.
- Data in `hardware/build/data.py`: spec register S01–S45 (TA and Ideal), weights from the B100 AHP via HoQ, BOM with 10 %
  contingency (Rp1.453.500), WBS with CPM (3.4 and 4.1 split), budgets. Hardware md/csv regenerated; `hardware/bom.csv` added.

## 27 Dec 2026: seminar deck, module and repository clean-up
- Bennaya: the deck and the defense module read as final work, without draft or correction history. Seminar deck:
  `submissions/TA262701038_Seminar.pptx` and `.pdf`, 63 slides. Slide 6 bridges B100 to B200; Lampiran P (slide 63) holds the
  basis of the product form. B100 rev 2 stays as signed; a formal alignment is up to the supervisors.
- Superseded decks, their generators and audits left the working tree. Any path above that no longer exists is at
  `git show 01a1572:<path>`.

## 1 Jan 2027: schedule and PoC in the seminar deck
- Bennaya: the team starts on 18 January by its own agreement; semester 8 starts on 1 February 2027 (ITB calendar), so W1 = 1 February.
  Monev B400 is planned around the midterm week (W8, 29 March–2 April; the handbook says week 7), Monev B500 in week 14
  (handbook subsection 7.3), the B-series in week 16, and EE Days about 21–25 June (an estimate from 2025 and 2026).
- Bennaya: the PoC is a full simulation. Two slides (24 and 25) explain it and show four features. The hardware tests once
  called PoC (S01, S05, S07, S08, S12, S23, one closed loop) are the first work of B400, slide 47.
- Deck: `defense/current/`, 122 slides. The signed B300 keeps its text; the answers are in `perbedaan-b100-b300.md`.

## 2 Jan 2027: rotary knob, USB socket, slide 28 and scripts
- Bennaya: add a rotary knob (turn to choose, press to confirm) for picking a configuration file and, in MANUAL, a command and its value;
  ignore the Rp1.5 million limit for it. Also openings in the enclosure for the Jetson's power and USB. Both are additions after the
  signed B300. Encoder Rp21.000, panel USB-A cable Rp38.000 before discount; cash budget at current prices Rp1.479.689 (still under the limit).
- Slide 28 answers "Mengapa SOC perlu diuji?": almost no loss in ideal simulation, a large loss with assumed errors, unknown on hardware.
  Of the 281.4 USD/h, the back-off alone is 147.9 (B200 Lampiran C).
- Yoga presents slides 1–7, Bennaya slides 8–31. Bennaya wrote the scripts of slides 8 and 16–20; the others follow that style.

## 2 Jan 2027, evening: backup and appendix slides reworked, 118 slides
- Bennaya: the talk slides stay as they are; backup and appendix slides must be readable at a glance (highlighted source pages, figures,
  short takeaways), and the long explanation moves to the guide. The deck stays at or below 120 slides.
- Cost break-even, the valued working hours and the 2027 holiday table left the deck. New appendix: where the latency numbers come from
  (UART, I2C), the task network, why back-off costs, and the checks at INIT. Slide 31 holds a backup video of the PoC.
- Everyday engineering English stays in English (wet-bulb, data center, input, output).
- Number map from the 122-slide deck: `defense/current/peta-nomor-slide.md`.

## 3 Jan 2027: language audit of slides 33–118 and the guide
- Backup slides, appendices and the guide follow a language audit (`tuning PI`, `delay`, `hardware`, `software`, `cutoff frequency`). Slides 1–32 and the
  scripts Bennaya wrote are untouched. The word `ambang` stays for a switching or detection threshold; `batas` is a process or specification limit.
- Facts checked against B200/B300: S05 counts from the received frame (8.5 ms; 11.1 ms counts from the start of D1); the filter's 0.017% is before
  calibration and 0.05 mV the residue after it; LR motor power loses about 13 USD/h per 1% range, so S09's choice of four analog signals holds;
  15.9 Hz / 10 µF is the B300 filter, 1 µF a B400 proposal; accepting skipped frame numbers is a B400 proposal; the hash shows a changed file, not a wrong one.
- Appendix M lists each abbreviation with its full name and a short meaning.
