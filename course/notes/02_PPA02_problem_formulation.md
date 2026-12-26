# 02 — PPA_02 Problem Formulation (EL4090) — digest for B200

Source: `PPT Edunex\1771805770286_EL4090_PPA_02_ProblemFormulation.pdf` (29 slides, dated Feb-26; read in full via `pdftotext -layout`, all slides are text/diagram-light so no image viewing was needed). Slide numbers = footer numbers. Slides 1, 4, 29 are title/divider/end.

## 1. Structure of a project proposal (s.2–3)

- Engineering design (s.2): "an iterative process in which the design team employs creativity and technical knowledge to develop a solution that best meets the end-users' needs within the constraints applied to the problem." No single design process fits all situations.
- Proposal = three blocks (s.3):
  - **Problem Formulation**: Background, Supporting Research, Problem Analysis, Needs Identification, Objective Statement.
  - **Solution Determination**: Solution Characteristics, Solution Development, Solution Analysis, Solution Selection.
  - **Market Planning**: Cost Estimation, Financial Analysis, Business Model.
  This deck covers only the first block (B100-A). B200 is not mentioned; it builds on the Needs/Objective outputs.

## 2. Problem Formulation steps — rules and definitions

**Background (s.5).** Prove "the problem exists and is worth solving from a human perspective". Methods: stakeholder interviews (problem owners, key users – pain points), focus groups (multiple stakeholders; clarifies bias), direct observation (watch the system in use in its environment).

**Supporting Research (s.7).** Survey to avoid "reinventing the wheel": what others know, current state and existing solutions, limitations of current solutions, relevant technologies. Sources: books, credible internet sites, manufacturer datasheets, journals/conference papers, technical libraries.

**Problem Analysis by 5W1H (s.9–11).**
- What (technical core / boundaries): existing problems, scenarios, constraints of existing problems, affected systems.
- Who: stakeholders, end-user, others affected, who maintains, who is responsible for each subsystem.
- Where: environmental context ("the environment dictates the design"), points of stress/failure.
- When: when the problem occurs (continuous, intermittent, specific loads) and **"When must the system respond? (Latency and real-time processing requirements.)"** (s.10).
- Why: root cause — "the most critical for analysis"; includes "Why are these specific tolerances required?" (s.11).
- How: ideal state, current handling, resource/power consumption.

**Constraint/aspect analysis (s.12).** "Constraints or aspects that may influence the solution and be affected by the solution": Health, Security, Safety, Welfare, Social, Culture, Environment, Economy, Global, Manufacturability, Sustainability, plus Time and Resources (related to the Final Project).

**Needs Identification (s.19–21).** Five-step sequence: (1) gather raw data directly from users; (2) interpret raw data into specific needs; (3) organize a hierarchy (primary and secondary needs); (4) determine importance (rank by relative priority); (5) review.
- Hierarchy = **objective tree**, "from general to specific based on functional similarity" (example: portability → lightweight, ergonomic) (s.20).
- Importance via **pairwise comparison** of needs at the same level; "weighted rankings are essential for making informed trade-offs when comparing different design alternatives later" (s.21) → this is the bridge to the AHP in Solution Determination (PPA03).

**Needs statement (s.22) — rules:** "Briefly and clearly state the need to be met; **Do not provide a solution to the problem**; Provide supporting statistics or anecdotes; Describe current limitations; Describe any supporting processes."

**Objective statement (s.23) — rules:** "Summarize what is being proposed to meet the need; Provide some preliminary design objectives; Provide a preliminary description of the technical solution, **avoiding a detailed description of the implementation**."

## 3. Worked examples

- Need/Objective pairs (s.24–25, from past design reports): iPod hands-free device (need quantified with crash statistics; objective: "design and prototype a device that will … spoken English commands …"); Intel Pro1000 XF fiber test (need: effects of military environment unknown; objective: design experimental equipment and test procedures to determine effects of temperature and vibration on optical power margin).
- Running case study: underground sewer inspection (s.6, 8, 13–18, 26–28) shown through every step. Useful formatting patterns:
  - Raw user statements (s.26) include **quantified wishes** ("early detection … not less than 1 month", "less than 20 million Rupiah", structured PDF documentation) — these are the seeds of measurable specifications.
  - Interpreted needs: primary (improve worker safety, structured documentation, reduce operational cost, data-driven maintenance) vs secondary (non-human inspection, operation in dark/wet, digital storage, damage classification, easy deployment) (s.27); relative importance ranking, e.g. worker safety very high, data reliability high, cost efficiency high, ease of operation medium.
  - Objective statement (s.28): one sentence "To design and develop a … system capable of … without …, while operating safely in …, and providing …", followed by "additional preliminary technical objectives" (operate in dark/humid, visual data suitable for assessment, consider cost/resource constraints, deployable within a final-year project).
  - Operational conditions given numerically in 5W1H (pipe 30–100 cm, length 10–100 m, inspection every 6–12 months) (s.13, 16) — numbers are stated as context facts, not yet as specs.

## 4. Assessment criteria / common mistakes
No explicit rubric in this deck. Implicit quality rules: needs state a problem not a solution; objectives summarise the proposal without implementation detail; root cause is the most critical analysis; constraints (esp. economy, safety, manufacturability, time, resources) must be analysed; needs are ranked, not just listed. (PPA_01 s.28 lists the corresponding B100 mistakes: weak problem statement, non-measurable objectives, one solution only.)

## 5. Links to later documents
Needs (ranked) → Objectives → (B100-B) product characteristics & alternatives → (PPA03) AHP selection using need weights → B200 specs (measurable versions of the characteristics) → B300. The 5W1H "When must the system respond" and "tolerances" prompts directly anticipate response-time and tolerance specs in B200.

## Implications for Bennaya's B200 (LNG Control)

1. **Trace spec ← characteristic ← objective ← need.** The B100 chain N1–N5 → O1–O5 → F1–F5 → SP1–SP7 is exactly what this deck prescribes; B200 should show it explicitly (e.g., "Asal B100" column or a one-line mapping under Tabel 2) so the Mistake "no link between objectives and specifications" (PPA01 s.28) cannot be raised.
2. **Specs are the quantified form of the needs' raw statements.** Where a need in B100 has no number (SP2 limits), the 5W1H "tolerances / response time" prompts justify asking supervisors for numeric limits; do not invent them — mark `[PERLU KONFIRMASI]`.
3. **Needs must not contain solutions (s.22); objectives must avoid implementation (s.23).** B200 spec text should likewise omit Self-Optimizing Control, Jetson/ESP32/UART, CoolProp/SRK; these belong to B300 and to the test setup description only.
4. **Constraint list for the spec set (s.12):** cover Safety (operating limits, backup mode), Economy (energy per ton, budget ≤ Rp1,5 juta), Manufacturability and Time/Resources (2 people, 32 weeks) — keep these as "batasan/constraints" in 2.1 text or non-functional rows, consistent with B100's constraints.
5. **Importance ranking** from B100 (AHP weights, need priorities) can be used to order the rows of Tabel 1/Tabel 2 (most important first) and to flag which specs are critical for acceptance.
6. **Use the objective-statement style** ("sistem kendali yang mampu … tanpa … sambil …") for the Ringkasan/Tujuan in sections 1.1–1.2 (each ≤0.5 page), restating B100's objective and what B200 defines, without implementation detail.
7. Quantities quoted by stakeholders (supervisor/mentor requirements, e.g. Risvan's response notes in the project) should be tagged with their source in the spec's rationale so each number is defensible.
