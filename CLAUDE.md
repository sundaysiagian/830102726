# TA2627.01.038 · LNG Control

ITB EE final-year capstone (EL4090/EL4091). Plantwide optimisation and control of
Hammerfest LNG (Snøhvit) **System 25**, a three-cycle mixed fluid cascade (MFC):
precooling (PR), liquefaction (LR), subcooling (SR).

This repo is the team's project website **and** the project's memory.

**Start every session by reading `LESSONS.md`, then `CONTEXT.md`.** Then read only the files
CONTEXT.md names for the task. The core of the thesis: refrigerant composition is an operating
variable moved by the three ratio controls (FF-1/2/3), modelled equipment by equipment with Pak
Risvan's 12 steps, Peng-Robinson. This file holds the website rules.

## People
- Bennaya Jonathan (full name Bennaya Jonathan Raja Partogi Siagian, GitHub `sundaysiagian`): controls / optimisation / SOC side. Owner of this repo.
- Gregorius Yoga Robianto (teammate): process / chemical engineering side.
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
  sundaysiagian/830102726 and made public on 7 Dec 2026 with supervisor approval, and private from 17 Dec 2026, and public again since 26 Dec 2026 by the owner's choice.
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
- `context/`  project memory: decisions.md, open-questions.md, feedback/ (incl. the full
              WhatsApp group chat), papers/ (one note per paper), research/, history/
- `papers/`   research PDFs. Read once, write a note in `context/papers/`, then use the
              note. Index: `context/papers/README.md`.
- `course/`   ITB rules: CEP050 topic proposal, Pedoman TA Capstone, Washington Accord,
              PPA slides (`course/ppa/`), digests (`course/notes/`), 2026 templates
              (`course/templates/`), textbook index (`course/textbooks/`).
- `model/v10/` plantwide equation-oriented model (CasADi + IPOPT, Peng-Robinson, Hammerfest scale).
              The base for all further work; it carries its own copy of optim/mfc (model/v10/optim/mfc).
- `optim/`     equation-oriented models (CasADi + IPOPT, Python). `vh2015/` = reference cycle,
              `mfc/` = MFC on the J&S basis (required by the equipment code 01/02).
- `equipment/` Pak Risvan's 12 steps per equipment (01, 02, 04, 05 done).
- `poc/`     seminar PoC demo: plant model and controller as two processes, ESP32 firmware, Windows package (`poc/README.md`).
- `reference/` third-party code: Verheyleweghen 2015 MATLAB model (note in
              context/papers/verheyleweghen-2015-code.md).
- `defense/`  4 Jan 2027 defense: START-HERE.md (current state, read first for anything about B100–B300),
              study module, final B200 003 / B300 002, searchable text copies in `text/`.
- `submissions/` submitted B100 (002), its Monev slides, and the seminar deck (`TA262701038_Seminar.pptx`/`.pdf`). B200 rev 001 (scenario-based,
              rejected) is in git history only (`git show 7fa383f:submissions/b200-001.pdf`).

## Workflow
1. Edit `src/`, `data/` or `build.py` with small edits.
2. `python3 build.py`
   Live site: https://ta2627-01-038.vercel.app (private link, handed to supervisors).
3. Commit as `sundaysiagian <sundaisy742753@gmail.com>` (Vercel Hobby only deploys
   commits authored by the owner) and push to `main`. Vercel redeploys in ~1 min.
4. Log supervisor-driven changes in `context/decisions.md`.

## Current status
See `CONTEXT.md` §15 (plan) and §11 (code base). The site's own model (`src/`) is the older JS
model (SRK default, fixed composition, J&S basis); it is not the thesis basis.

## Site notes (state of 28 Nov, still valid)
- Seven pages (keep it that way, add sections not pages): Goal and problem (#overview);
  Plant: P&ID, stream map, every unit (#plant); Thermodynamics and model (#model);
  Method, optimisation, control (#method);
  HIL test-rig enclosure with a nav submenu: 3D view, drawings, checks (#hil, #hilgambar, #hilcek;
  `src/hil.js`, Three.js r187 loaded from jsdelivr; one geometry table drives all three tabs); Plan (#plan); Sources (#sources).
  Old hashes (#goal, #streams, #equipment/x, #phase, #optimize, ...) are aliases that
  scroll to the matching section (`PARTS`/`ALIAS` in app.js).
- `src/flowsheet.js` derives streams, units, separators, ratio controls, checks.
  `src/eqx.js` holds per-equipment-type equations, parameters ([KEY] cites, [assumed]).
- Work branch `work`, merge to `main` only after `python3 tools/verify.py` shows 0 errors.
- Precomputed `data/` (regions, contours) predate the product-boundary change.
