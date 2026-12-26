# 01 — PPA_01 Introduction (EL4090 W1) — digest for B200

Source: `PPT Edunex\1787544378252_EL4090_PPA_01_introduction.pdf` (34 slides, read in full via text extraction; slide numbers below = footer numbers). Slides 5, 17, 27, 32 are section dividers with no content.

## 1. What the lecture establishes

**Purpose of the course (s.6, s.23–24).** EL4090 + EL4091 form a capstone design cycle (ABET definition: "culmination of the undergraduate student experience, creating a blueprint for innovation in engineering design"). EL4090 covers only the *front end*: B100 → B200 → B300. EL4091 does B400 (implementation) and B500 (testing & evaluation). Slide 23: "Implementation comes later — design comes first."

**Where B200 sits (s.23, s.25).**
- B100 = Proposal: problem formulation, objectives & product characteristics, alternative solutions & trade-offs, preliminary cost/business model. Outcome: approved engineering proposal.
- **B200 = Engineering Specifications: "What the system must achieve" / "Measurable and verifiable requirements".** Slide 25 lists its content as: engineering specifications, **verification methods**, clear performance targets. Outcome: **measurable system requirements**. Together B100+B200 = "problem understanding" + "requirement definition".
- B300 = system concept/architecture, subsystem decomposition, behavior modeling, component selection, implementation schedule & PoC plan.
- B400/B500 = realize and then verify/validate "performance against specifications" (s.24–25).
- Quote on s.25: *"If B100 is weak, B200 will be confused. If B200 is unclear, B300 will fall apart."*

**Weekly schedule (s.3).** Wk 8 lecture "B200 – Engineering Specifications & Verification"; Wk 9 UTS (B100 proposal review; B100 final + presentation doc.); **Wk 10 Group Discussion "B200 Finalization" → deliverable "B200 final"**; Wk 11 B300-A; Wk 13 B300-B; Wk 15–16 integration; UAS reviews B100–B300. Progress is "driven by deliverables, not attendance".

## 2. Rules, definitions, formats relevant to B200

- **Engineering design definition (s.18):** decision-making process, often iterative; fundamental elements = establishment of objectives and criteria, synthesis, analysis, construction, testing, evaluation. → Specs are the "criteria" element; they must be testable.
- **Design process (s.19):** Preliminary Design Review (1 Identify need/problem, 2 Research criteria/constraints) → Critical Design Review (3 Alternatives, 4 Best solution) → Final Design Review (5 Build prototype, **6 Evaluate & test against specs**, 7 Present/redesign). B200's specs are what step 6 tests against.
- **Development models (s.22):** V-Model = requirement-driven, fits safety-critical, hardware-heavy, regulated systems (Airbus, NASA, Siemens). Our LNG Control (safety-relevant, hardware-in-the-loop) fits the V-model philosophy: every requirement paired with a verification.
- **B-series documents (s.16):** "primary deliverables; living documents with supervisor approval, date & revision history" → cover sheet approval table, revision history table and revision number must be filled properly; supervision: minimum 3 meetings per milestone/document, discussions recorded in logbook (s.14).
- **Real-world problems (s.20):** not fully specified, conflicting requirements, technical and non-technical constraints, no single correct solution, trade-offs must be justified. Typical: limited budget/time, multiple stakeholders, uncertain data. → B200 should state assumptions and tolerances explicitly rather than pretend certainty.
- **Required engineering aspects (s.10):** each CEP must address ≥3 aspects, among them the 3 mandatory ones **HSE, Economics, Manufacturability** (others: Ethics, Sustainability, Social/Cultural, Global). The spec set should visibly cover these (HSE ↔ safety/protection specs; Economics ↔ cost/energy-per-ton spec; Manufacturability ↔ implementability/budget of the prototype).
- **Unsuitable topics (s.11):** includes "Cannot be implemented or tested – e.g., producing only a simulation/model without a realizable and testable product." → B200 specs must be about a *testable product* (the controller/prototype), not only about a simulation study.
- **Workload/team (s.8–9, 14):** groups of 3 (min 2 allowed when batch doesn't divide); workload stated as ≤12 h/week/student for topic design and ≥15 h/week/student for project activities (the slides are inconsistent; not B200-relevant). Teams are formed by the Final Project Team (not self-selected).
- **Final deliverables (s.16):** B100–B500 documents, Gantt chart, Final Project Book (<30 pp), video 4–7 min, A0 poster, final presentation 20–25 min (problem → specifications → design → implementation → testing), group paper 6–8 pp IEEE English, individual paper 4–6 pp IEEE. Presentation storyline explicitly includes "specifications", so B200 results must be easy to summarise on one or two slides.

## 3. Assessment-relevant statements / common mistakes

**Common mistakes in B200 (s.28) — the only explicit B200 quality criteria in this deck:**
1. Specifications that are not **measurable or verifiable**.
2. **Mixing specifications with implementation details.**
3. **No clear link between objectives and specifications.**
4. **Forgetting verification methods.**

Related downstream mistakes that depend on B200 quality (s.29, B500): "No clear test procedures or acceptance criteria", "**No direct link between test results and B200 specifications**", "No comparison between target specifications and actual performance". → each B200 spec should carry an acceptance criterion that B500 can reuse verbatim.

B100 mistakes (s.28) that would propagate into B200: vague/non-measurable objectives; only one solution proposed.

How to succeed (s.30): "Keep specifications measurable", "Design the system before implementing anything", "Document decisions, not just results", compare multiple solutions before choosing.

## 4. Examples given
Only CEP topic examples (s.21: autonomous delivery robot, smart traffic intersection, low-power sensor node, smart-building EMS). No example B200 text or numeric spec in this deck — format guidance must come from the template (W10) and PPA_05.

## Implications for Bennaya's B200 (LNG Control)

1. **Every B200 spec must trace to a B100 objective/function** (Mistake #3). Plan: each row in Tabel 2 cites its B100 origin (SP#, F#, N#, O#); build a small traceability line in 2.1 or 2.2.
2. **Measurable + verifiable (Mistake #1, #4).** Every spec gets a numeric target with unit and tolerance/range, and a verification table (hal/rincian, metode ukur, prosedur uji, kriteria lulus). Candidates already numeric in B100: SP1 energy gap ≤2%, SP3 ≤100 ms, SP4 ≤1 s, SP5 ≤300 ms, SP7 residual ≤0,1%/≤1%; SP2 still needs numeric limits (flag `[PERLU KONFIRMASI]`, e.g. LNG ≤ −155 °C, superheat ≥10 K + margin).
3. **Keep specs implementation-independent (Mistake #2).** Do not write "Jetson Orin Nano", "ESP32", "UART", "AHP", "Self-Optimizing Control" or CoolProp/SRK into the spec statements or pass criteria; phrase as "sistem kendali harus…" and keep HIL details in the test-procedure column only where unavoidable as a *test setup*, not as a requirement. Same for the chosen solution S2 — that belongs to B300.
4. **Product must be testable** (s.11): specs should be phrased for the controller/prototype in the HIL test bench (testable product), not for "the simulation".
5. **Cover ≥3 engineering aspects including HSE, Economics, Manufacturability** (s.10): ensure at least one spec each — HSE (operating limits/protective-action independence, SP2/SP5), Economics (energy per ton gap, SP1; budget constraint ≤ Rp1,5 juta as a constraint/spec), Manufacturability (the prototype can be built/integrated within budget and time).
6. **Document control (s.16, s.14):** fill version history table (date, author, change), revision 001, approval table with supervisors; record ≥3 supervisor meetings in logbook; replace the template's "14 September 2026 (Contoh)" date.
7. **Reuse for B500:** write the "Kriteria Lulus" so that B500 can compare "target vs actual" directly (s.29).
8. **Team of two** is permitted (s.8); no consequence for B200 content.
9. The deck gives no page limits or table formats for B200 — use W10 template + PPA_05 for those (next digests).
