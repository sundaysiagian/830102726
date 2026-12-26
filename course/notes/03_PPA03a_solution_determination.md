# 03 — PPA_03a Solution Determination (EL4090) — digest for B200

Source: `PPT Edunex\1772419738691_EL4090_PPA_03a_SolutionDetermination.pdf` (28 slides, Feb-26). Read in full via `pdftotext -layout`; image-heavy slides 15, 16 and 21 were rendered and viewed. Slide numbers = footer numbers. **This deck contains the most explicit definition of what a good requirement/characteristic is — the core of B200 — in slides 5–14.**

## 1. Where it sits
Proposal = Problem Formulation → **Solution Determination** (Solution Characteristics, Solution Development, Solution Analysis, Solution Selection) → Market Planning (s.3). Slides 4–16 = Characteristics; 17–21 = Development/Concept generation; 22–24 = Analysis; 25–27 = Selection (AHP).

## 2. Solution characteristics = requirements specification (s.5–12)

**Definition (s.5):** "The solution characteristics is the requirements specification that must describe what the final solution will be before it exists." **Each characteristic must meet five properties** (exact wording):
- **Abstract:** "Specify what the system does, not how it is implemented. Avoid specifying specific technologies like a particular microcontroller."
- **Verifiable:** "There must be a way to measure or demonstrate that the requirement is met."
- **Unambiguous:** "Use short, complete sentences with a single clear meaning."
- **Traceable:** "Every engineering requirement must map back to a specific user (marketing) need."
- **Realistic:** "Targets must be technically feasible, justified by research, prototyping, or benchmarking."

**Good example (s.6):** "The robot must have an average forward speed of 0.5 feet/sec, a top speed of at least one foot/sec, and the ability to accelerate from standstill to the average speed in under one second." — abstract (no motor type), verifiable (stopwatch), unambiguous (numbers).
**Poor example (s.7):** "The robot must employ IR sensors... and navigate... with a battery life of one hour." Flaws: not abstract (dictates IR sensors/batteries; blocks LiDAR/solar), ambiguous ("one hour" = exactly or at least?), hard to verify ("autonomous navigation" too broad without environment/level of independence). Corrected: "…navigate autonomously, with the aid of only landmarks… for a period of [at] least one hour."

**Realism (s.8):** established by research, creativity, system modeling, or prototypes. *Modeling*: may assume a specific solution (e.g., wheel size, battery type) to predict performance. *Benchmarking*: data from similar well-developed systems gives a baseline. *Tolerance*: "When technical feasibility is difficult to determine upfront, solution should include a degree of tolerance and be updated as the project progresses."

**Constraints (s.9):** "a specific type of requirement imposed by the environment or a stakeholder that limits design choices"; they "often violate the abstractness property because they specify how a system must be implemented" (example: sponsor mandates a particular microcontroller). Sometimes called non-functional requirements; here treated as "design decisions that impact the boundaries of the solution". → Keep constraints separate from abstract characteristics.

**Standards (s.10):** safety & testing (SPEC benchmarks), communication (TCP/IP, USB, RS-232), documentation (ISO 9000), design & languages (UML, HDL, C++, Python), meta-standards. "Following standards is a hallmark of good engineering practice."

**Categories of characteristic with example phrasing (s.11–12):** Performance ("…measure part location to within ± 1mm"), Functionality, Economic ("…cannot exceed $500 per unit"), Energy ("average power consumption of 500mW"), Environmental, Health and Safety (cite a standard, ANSI C95.1), Manufacturability, Operational ("operate in the temperature range of 0°C to 75°C"), Political, Reliability ("95% in five years"), Availability ("operational 99% of the time"), Social and Cultural, Usability ("learn 80% of its functionality within two hours").

## 3. Worked example format — Portable Aerial Surveillance System (s.13–14)
Twelve plain-language **Marketing Requirements** (s.13) are converted to a three-column table **Marketing Req. | Characteristics (Solution) | Justification** (s.14). Each row: references the marketing requirement number(s) it traces to; has one numeric measurable statement ("remain airborne for a minimum of two hours", "usable in at least 14 mph winds", "must not exceed 150 feet AGL… FAA 101.15", "cost less than $3000 per year"); and a justification grounded in interviews, regulation, environment statistics or budget arithmetic. This is the closest template for B200 Tabel 2 (No | Karakteristik | Spesifikasi | Target/Rincian) plus rationale.

## 4. Trade-offs and House of Quality (s.15–16)
Engineering–marketing tradeoff matrix: "+/-" shows whether increasing/decreasing a characteristic increases desirability; arrows show positive/negative correlation (↑↑ strong positive … ↓↓ strong negative). Roof of the House of Quality (QFD) shows tradeoffs between engineering characteristics; its bottom row **"Targets for Engineering Requirements"** gives numeric targets with direction/units (e.g., <0.1% THD, 35 W, >40% efficiency, ≤5 minutes, 6×8×3 in, ≤$100). This shows the expected form of a spec: variable + direction (≤, ≥, range) + unit.

## 5. Solution development, analysis, selection (s.18–27) — brief
- Development: questioning attitude, suspend judgment, think like a beginner; SCAMPER-like prompts (substitute, combine, adapt, modify, put to other use, eliminate, rearrange/reverse) (s.18–19); external search first (literature, patents, benchmarking, expert interviews); brainstorming rules (s.20); concept (morphological) table combining options per function (s.21).
- Analysis (s.23–24): strengths/weaknesses table; warns numeric scores are not "infallible".
- Selection (s.26–27): AHP/decision matrix, criteria, weightings ω, ratings α, score S_j = Σ ω_i α_ij; steps: determine criteria → weights → rate alternatives → compute totals → review against engineering judgment and the original problem.

## 6. Assessment criteria / mistakes
No rubric slide, but the five properties are the evaluation yardstick, and the "poor" example enumerates the typical failure modes (technology named, vague wording, "one hour" ambiguity, unbounded scope).

## Implications for Bennaya's B200 (LNG Control)

1. **Adopt the five properties as a checklist for each row of Tabel 2** and verify them before finalising (I will add an internal check table in the writing step): Abstract, Verifiable, Unambiguous, Traceable, Realistic.
2. **Wording rules:** one sentence, "Sistem kendali harus …", always with direction (≥/≤/±/range), unit and condition (e.g., "setelah data valid diterima", "pada kondisi tunak"). Avoid "sekitar", "cepat", "optimal" without a number; state "paling lama/sekurang-kurangnya" explicitly (cf. "one hour" flaw).
3. **Abstract:** B100's chosen solution (self-optimizing control, AHP result, Jetson/ESP32/UART HIL, CoolProp/SRK) is a *solution selection* outcome → B300. Specs must read the same whichever solution wins. HIL test setup may appear only in verification procedure, not in the spec.
4. **Traceable + justified:** use the s.14 pattern — each spec row cites B100 need/function (N#/F#/SP#) and gives a one-line justification (B100 numbers, Risvan's input, literature/benchmark). Put justification in 2.1 subsections or in a Rincian column.
5. **Realistic:** where a number has no B100 basis (e.g., safety margin, superheat margin, sensor delay), justify by model/benchmark or give a tolerance/range and label `[PERLU KONFIRMASI]` (s.8 explicitly allows updating tolerances as the project progresses). SP7 (mass-balance ≤0,1%) must be checked against known model gaps (SRK–CoolProp 1,903 K).
6. **Constraints vs. characteristics:** put project constraints (budget Rp1,5 juta, 2 people, 32 weeks, no plant data, virtual process model) in 2.1 text as constraints; do not mix them into the abstract spec list (s.9). Required standards (e.g., safety/process-control standards) can be referenced as characteristics with a cited standard (s.10–11 Health and Safety example) — only if B100 cites them.
7. **Categories to cover:** performance (SP1, SP3, SP4), functionality (F1–F5), safety/operational (SP2, SP5), reliability/availability-like (SP5 backup), data/traceability (SP6), model fidelity (SP7), economic (energy cost, budget). Use the category list (s.11–12) as a gap check against the five product characteristics 2.1.1–2.1.4.
8. Use the HOQ "Targets for Engineering Requirements" idea to order specs: need → characteristic → numeric target; optionally note tradeoffs (e.g., faster command latency vs. energy-gap) in one sentence.
9. Verifiability links to B500: choose measurable quantities that can be logged in the HIL tests (energy per ton, command latency, refresh time, residuals), and state the pass criterion as target ± tolerance.
