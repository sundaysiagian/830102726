# TA2627.01.038 · LNG Control

ITB EE final-year capstone (EL4090/EL4091). Plantwide optimisation and control of
Hammerfest LNG (Snøhvit) **System 25**, a three-cycle mixed fluid cascade (MFC):
precooling (PR), liquefaction (LR), subcooling (SR).

This repo is the team's project website **and** the project's memory. Start every
session by reading this file, then only the `context/` files the task needs.

## People
- GOY (Bennaya Siagian, GitHub `sundaysiagian`): controls / optimisation / SOC side. Owner of this repo.
- A teammate handles the process / chemical engineering side.
- Pak Risvan Dirza: industrial supervisor. Busy, interrupts with questions, wants
  goal → problem → method → result, graphs over tables, physics understood properly.
  Does not use Claude; views the site through a private link handed to him in person.
- Pak Rahmat: Monev evaluator. Also in the group: Pak Nur Ahmadi, Pak Anggera Bayuwindra.

## Rules for the website
- Presentation style, not a report of "what we did". No "Pak Risvan", no revision or
  response framing, no checklists of corrections on the site itself. Feedback history
  lives in `context/feedback/`, not on the pages.
- Every change is written as the current state, never as a change: no "removed",
  "updated", "revised", "now", "fixed", "previously", status chips like that, or
  before/after framing anywhere on the site. Out-of-scope items are described by the
  model boundary (upstream / downstream / outside the model).
- Navigation is an unnumbered list. Keep pages compact and dense. The top bar holds only
  the logo and title: no status readouts.
- Title "TA2627.01.038", subtitle "LNG Control". ITB logo kept.
- Minimal, functional, no AI-looking styling (no eyebrow labels, no gradient cards).
  Planned redesign: compact three-column workbench for technical pages (SIMPUL-style),
  dense single-column reading pages for explanations.
- The P&ID is redrawn from a restricted Statoil drawing. The repo was renamed to
  sundaysiagian/830102726 and made public on 7 Dec 2026 with supervisor approval.
  Site is `noindex`.
- Presentation scripts for the team are written in Bahasa Indonesia.

## Repo layout
- `src/`      page HTML/CSS/JS (thermo.js SRK EoS, model.js flowsheet model, pid.js
              P&ID, content.js equipment text, method.js S1–S7 + region map,
              methods.js optimisation demos + control, app.js router)
- `data/`     precomputed JSON (regions, contours, SOC grid, audit grid)
- `tools/`    Node scripts that regenerate `data/`
- `build.py`  builds everything into one file: `site/index.html` (needs python3,
              latex2mathml, Pillow, node). Sources list and plan/Gantt live in build.py.
- `site/`     what Vercel serves. Never edit by hand, never read it back.
- `context/`  project memory: project.md, decisions.md, open-questions.md,
              feedback/, papers/ (one note per paper)
- `papers/`   research PDFs. Read once, write a note in `context/papers/`, then use the
              note. Index: `context/papers/README.md`.
- `course/`   ITB rules: CEP050 topic proposal, Pedoman TA Capstone, Washington Accord,
              PPA slides (`course/ppa/`), digests per document (`course/notes/`).
- `optim/`     equation-oriented models (CasADi + IPOPT, Python). `vh2015/` = reference cycle.
- `reference/` third-party code: Verheyleweghen 2015 MATLAB model (note in
              context/papers/verheyleweghen-2015-code.md).
- `submissions/` submitted B100 (002) and B200 (001). Reference only: their method
              (scenario-based) was rejected; do not reuse it.

## Workflow
1. Edit `src/`, `data/` or `build.py` with small edits.
2. `python3 build.py`
   Live site: https://ta2627-01-038.vercel.app (private link, handed to supervisors).
3. Commit as `sundaysiagian <sundaisy742753@gmail.com>` (Vercel Hobby only deploys
   commits authored by the owner) and push to `main`. Vercel redeploys in ~1 min.
4. Log supervisor-driven changes in `context/decisions.md`.

## Current status
- 15 Dec 2026: the model basis is `model/v10/` (start with `model/v10/STATUS.md`; HANDOFF.md §15,
  AGENTS.md §6). The notes below describe the site as of 28 Nov.

## Site status (2026-11-28, after the 27 Nov corrections)
- Six pages (keep it that way, add sections not pages): Goal and problem (#overview);
  Plant: P&ID, stream map, every unit (#plant); Thermodynamics and model (#model);
  Method, optimisation, control (#method); Plan (#plan); Sources (#sources).
  Old hashes (#goal, #streams, #equipment/x, #phase, #optimize, ...) are aliases that
  scroll to the matching section (`PARTS`/`ALIAS` in app.js).
- Model boundary: feed → precooling (NG precooler + refrigerant precooler) → liquefaction
  SWHE → subcooling SWHE → LNG product. Scrub column and NRU removed.
  `src/flowsheet.js` derives streams, units, separators, ratio controls, checks.
  `src/eqx.js` holds per-equipment equations, parameters ([KEY] cites, [assumed]).
- Gate: 10.860 vs 10.896 MW (Jensen & Skogestad 2006); energy balance closes.
- How the corrections were read: context/spec-2026-11-27.md. Team briefing (ID):
  context/briefing-2026-11-28-id.md. Open questions: context/open-questions.md.
- Work branch `work`, merge to `main` only after `python3 tools/verify.py` shows 0 errors.
- Done: Verheyleweghen's code ported to CasADi + IPOPT (`optim/vh2015/`), reproduces the
  thesis. Full MFC as an equation-oriented CasADi model (`optim/mfc/`, see its run.py,
  operation.py, lossmap.py, multistart.py; decisions.md 28 Nov evening). Operation optimum
  (plant UA) 10.708 MW; area-free bound 10.071 MW; both checked by the site model.
  Next: loss maps over the operating DOF, then SOC (CV candidates, loss with fixed setpoints). Identify the outlet that balances each ratio-control make-up.
  Precomputed data/ (regions, contours) were made before the product-boundary change;
  compressor power is unaffected, regenerate when the CasADi model exists.
