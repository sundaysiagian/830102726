# Audit brief: TA2627.01.038 "LNG Control" — B200-002, B300-001 and the slides for 17 Dec 2026

## What is audited (read all three, every page)
- **B200-002 Spesifikasi** (14 pages): `/home/claude/audit/inputs/B200-TA2627.01.038-002.pdf`
  (plain text: `/home/claude/audit/inputs/B200.txt`). Look at the PDF pages (Read with `pages`) for tables and figures.
- **B300-001 Desain Sistem** (17 pages): `/home/claude/audit/inputs/B300-TA2627.01.038-001.pdf`
  (plain text: `/home/claude/audit/inputs/B300.txt`).
- **Slides** for the presentation on Thursday 17 Dec 2026, 10:00 WIB (37 slides, 1920×1080):
  `/home/claude/audit/inputs/slides.md` (text of every slide in order, with speaker notes marked "Catatan pembicara").
  The figures on the slides are the PNGs in `/home/claude/830102726/context/b200-b300/build/fig/`
  (`l0.png` level-0 block diagram, `l1.png` level-1 block diagram, `state.png` state machine, `flow.png` control-cycle
  flowchart, `dfd.png` level-1 DFD, `gantt.png`, `scurve.png`).
- For traceability back to the earlier stage: B100 rev. 2 `/home/claude/830102726/submissions/b100-002.pdf` and the
  Monev slides `/home/claude/830102726/submissions/b100-monev-slides.pdf`.

## The project in one paragraph
ITB Electrical Engineering capstone (EL4090 now, EL4091 next semester), team of two: Bennaya Siagian (controls,
optimisation; GOY) and Gregorius Yoga Robianto (process side). Plant: Hammerfest LNG (Snøhvit), a three-loop mixed fluid
cascade (precooling PR, liquefaction LR, subcooling SR). The product is a setpoint-layer controller ("pengendali lapisan
setpoint") that keeps the plant near its economic optimum when disturbances change, using self-optimising control
(measurement combinations c = H·y per active-constraint region, back-off from active constraints, override selectors),
plus a slow composition layer through the three ratio controls FF-1/2/3. B400/B500 build and test it as
hardware-in-the-loop: ESP32 controller board (M3, M4) against a virtual plant on a Jetson (M2), parameters computed
offline (M1). Course stages: B100 proposal, B200 specification, B300 system design, B400 implementation, B500 testing.

## Audience and how the slides are judged
The academic supervisors, Pak Nur Ahmadi and Pak Anggera Bayuwindra, question the team from what is written on the
slides; they do not rely on the spoken words. A slide that cannot be understood or defended from its own text is a
defect. Industrial supervisor: Pak Risvan Dirza (Equinor).

## House rules for the documents (a fix must not break these)
- Documents and slides are in Bahasa Indonesia: plain, no calque, terms defined at first use.
- Every number is sourced or marked [ASUMSI]. No mention of AI or software assistants.
- The restricted Statoil P&ID is not reproduced or reconstructed.
- The scenario-based method of the rejected B200 rev. 001 is not reused.
- The model numbers come from the team's model v10; do not change numbers, only flag inconsistencies.

## Your output
Write one Markdown file (path given in your task) in English, with any proposed replacement text in Indonesian:

1. **Header**: source id and title; exactly which chapters/pages you read; anything you could not read.
2. **Requirements from the source** (R1, R2, ...): every rule, required element, recommended practice, checklist
   item or method step that applies to a specification document (B200), a system-design document (B300) or a design
   presentation. Give the page or section and a short paraphrase (quote at most a short phrase). Mark each as
   REQUIRED (the source says it must be there) or RECOMMENDED (good practice).
3. **Compliance matrix**: R# | where it is met or should be in B200 (section) / B300 (section) / slides (slide
   number) | status: MET, PARTLY, MISSING, CONFLICT | evidence (section/slide and what it says).
4. **Issues**, ranked CRITICAL (a reviewer would reject or the content is wrong), MAJOR (clearly incomplete against the
   source), MINOR (polish). For each: what is wrong, exactly where (B200 §x / B300 §x / slide n), which source page
   says so, and a concrete fix. When wording is needed, give the Indonesian text to insert or replace.
5. **Do not change**: things that already satisfy the source well, so the fixer does not over-correct.
6. **Questions a supervisor could ask** from what is on the slides, given this source, and whether the slide or the
   documents answer them.

Rules for you: do not edit any file except your own output. Do not invent page numbers, figures or requirements; if
you are unsure, say so. Cover the whole assigned scope, not only the first chapters. Prefer specific, checkable
statements over general advice. Aim for 1,500–4,000 words.
