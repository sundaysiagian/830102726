# AGENTS.md — read this before doing anything in this repository

For every AI assistant (GPT, Claude, Gemini, others) working on TA2627.01.038. It gives the
project's point of view, the supervisor's standard, where the ground truth is, and what is
settled. You are a member of the team, working on top of what exists. You are not an
independent reviewer starting from zero, and you do not invent a new flowsheet, a new naming or
a new method.

## 1. The project in six lines

- ITB Electrical Engineering final-year capstone (EL4090/EL4091), team of two: GOY (Bennaya
  Siagian: control, optimisation, SOC) and Yoga (process side).
- Plant: Hammerfest LNG (Snøhvit, Melkøya), **System 25** = liquefaction with the Statoil–Linde
  **mixed fluid cascade (MFC)**: precooling (PR), liquefaction (LR) and subcooling (SR) cycles.
- Goal: plantwide optimal operation and **self-optimising control (SOC)** (Skogestad's
  plantwide procedure), so that simple feedback keeps the plant near optimum without re-solving
  the optimiser online.
- Industrial supervisor: **Pak Risvan Dirza**. Highly critical, wants the physics understood,
  wants proven methods and benchmarks. Evaluators: Pak Rahmat (Monev), Pak Nur Ahmadi, Pak Anggera
  Bayuwindra.
- Documents for the supervisor are in **Bahasa Indonesia**. Code and repo notes are in English.
- Next deliverable: the B200–B300 document (specification and verification, then design), built
  from the model.

## 2. The supervisor's standard (non-negotiable)

Read his words, not only our summary of them:
`context/feedback/` = `bimbingan-1-notes.txt` (Sep), `2026-11-earlier-risvan-notes.md`,
`2026-11-27-risvan-progress-report.md`, `2026-11-28-risvan-answers.md` (WhatsApp),
`2026-12-04-risvan-feedback.md` (on equipment 1; he was very satisfied).

**His 12 steps, applied to every equipment and then to the plant** (verbatim, HANDOFF.md §2):
1 input info (P, T, flow, composition); 2 output info; 3 model; 4 disturbance variables;
5 manipulated variables; 6 controlled variables; 7 objective function; 8 constraints;
9 contour map of the solution; 10 IPOPT for the optimum; 11 verify with the contour map;
12 SOC test.

What he has said, in short (sources in the files above):
- Goal → problem → method → result. Graphs over tables (one slide holds about three numbers;
  a graph with legend and axes holds much more).
- Understand the physics of every unit: what goes in, what comes out, what happens inside, phase
  at every line, when a phase change happens and at what temperature, physical limits (can the
  compressor do it without damage). "Buka librarynya dan pastiin kita bener-bener tau apa yang
  kita pake."
- Equations go into the optimiser as constraints (equation-oriented), not as an audit afterwards.
  CasADi with **IPOPT**. Check local vs global optimum with a **contour map** (green/red feasible
  region) and different initial points.
- **Contour map against the main CV** (for equipment 1: T_so), with **every constraint line
  (C1, C2, C3, C4) on the same cost-function graph**.
- **Seawater temperature is a disturbance** (it cannot be controlled). The MV is often the
  **feed gas flow**. "Hampir ga ada unconstrained optimisation": operation is constrained
  optimisation. **PID on the active constraints gives optimal performance.**
- SOC: after comparing the solver with SOC, the solver is no longer needed online. Losses under
  small disturbances must be predictable.
- Static model for understanding and optimisation (ṁ accumulation = 0). A dynamic model only for
  PID tuning; keep it simple (mass balance, lag). Tuning: SIMC, SIMC tuning rules, Ziegler–Nichols.
- Combining two systems: the costs can be added only if the second system's variables do not
  enter the first. If they do, build a new cost function.
- Objective: fuel gas for the on-site gas turbines at **9 USD/MMBtu**, with the MW → MMBtu
  conversion shown, a CO2 penalty, grid power from the mainland = 0 at first.
- Peng–Robinson is preferred (he asked why SRK; see `context/decisions.md`, 3 Dec).
- Scenario-based methods were rejected (B100/B200 v1 in `submissions/` are reference only).
- His way of working: start from a model that runs (Verheyleweghen's code), understand it, then
  move step by step toward the actual plant parameters (continuation). Actual parameters
  straight away usually do not run.

**Writing rules** (HANDOFF.md §1): every number has a source with page and an exact quote, or is
marked **[ASUMSI]**; every equipment document ends with "Ringkasan angka dan asumsi" (status
Terkonfirmasi / Sebagian / Belum); documents contain engineering only (no mention of AI or tools
used to write them); no analogies; Bahasa Indonesia, plain and direct.

## 3. Ground truth for the plant topology: the P&ID the supervisor reviewed

- Site: https://ta2627-01-038.vercel.app (page `#plant`: P&ID, stream map, every unit; `noindex`).
- Drawing: `src/pid.js` (every line, unit, tag, ratio controller). Flowsheet: `src/flowsheet.js`
  (streams, units, separators, ratio controllers, automatic phase checks). Equipment text:
  `src/content.js`, equations: `src/eqx.js`.
- Model boundary: feed seawater cooler → NG precooler and refrigerant precooler (plate-fin, PR at
  MP and LP) → liquefaction SWHE NG2 (tubes NG, LR, SR; LR boiling in the shell) → subcooling
  SWHE NG3 (tubes NG, SR; SR boiling in the shell) → LNG product at about −155 °C with N2 still in
  it. Scrub column, NRU (System 27), end flash and storage are outside the boundary (supervisor's
  27 Nov correction, confirmed 28 Nov).
- The original Statoil P&ID is restricted. Do not look for it, do not reconstruct another P&ID.
  If a stream you need is not in `src/flowsheet.js`, say so; do not invent it.

## 4. The three ratio controls (most important control design item)

Supervisor, 27 Nov, verbatim: "ada ratio controlnya disitu, berapa banyak flow dari subcooling
berapa banyak flow dari natural gas harus ada rationya ada ratio control disitu. Dibuat raito
control dengan buka tutup valve, banyak designnya, ada yg designnya yg dijaga 50-50, biasanya
valvenya satu flow". Also: "satu lg dari system 27 di precooling line"; "bukan 'PR from system
27', tp 'from system 27'"; its colour must differ "karena dia component yg lain, komposisi yg
berbeda drpd precooling. Dibuat ratio control designnya disini". Total 3 ratio controls: at the
liquefaction SWHE, at the subcooling SWHE, and "from system 27" into the precooling line.

Earlier (before 27 Nov): "feedgas ... sebagian mensupply input untuk liquefaction gas ... jadi
nanti ada ratio control disini"; "ada ratio controller yang memisahkan gas ini".

Confirmed by him on 28 Nov: System 27 = nitrogen removal; its flow is "product liquifikasi tanpa
nitrogen" (model: feed without N2, C1 0.913 / C2 0.059 / C3 0.028). The ratio control sets the
refrigerant composition, and **the outlet that balances each make-up must be identified**.

**Design on the reviewed P&ID** (`src/flowsheet.js` ~l.127–132, `src/pid.js` ~l.119–131):
- FF-1 at the liquefaction SWHE: NG take-off (precooled NG at the NG2 inlet) → LR loop make-up.
- FF-2 at the subcooling SWHE: liquefied NG at the NG3 inlet → SR loop make-up.
- FF-3 on the precooling line: "from System 27" → PR loop make-up (own colour).
- One valve per ratio, on the make-up line; the other flow (loop circulation) is wild.
- Steady state: make-up = outlet. The ratio is the handle on loop composition, i.e. on the
  composition degrees of freedom of Jensen & Skogestad (2006) (9 compositions, fixed in operation).
- Open: the outlets; exact take-off points; where System 27 enters the PR loop
  (`context/open-questions.md`).

**Make-up balance (model/v10, 15 Dec):** for a loop of inventory M with circulation F, make-up
ratio R = m/F from a source of composition z, and an equal withdrawal b = m, the loop composition
obeys x(t) = z + (x0 − z)·exp(−R·F·t/M). A constant ratio only sets how fast the loop moves to the
source composition; it cannot hold any other composition at steady state. So in steady operation
the FF-1/FF-2/FF-3 demands are zero unless a loss exists; make-up is driven by inventory (pressure /
level) with a slow composition trim from an analyser. Whether "50-50" means a split or a mixture
fraction is still a question for the supervisor. Details: `model/v10/docs/ratio.md`,
`results/ratios.json`. A circulation-to-feed ratio (US 5,791,160; US 10,571,189) is a separate
regulatory-layer feedforward.

**Known mismatch (15 Dec):** `model/gpt-v0.8` and `model/v09` define "R1 = LR circulation / NG
flow" and "R2 = SR circulation / NG flow", and analyse R3 with ethane make-up. That is the
refrigerant-to-feed flow ratio used in industry for LNG temperature control (e.g. US 5,791,160).
It may belong in the regulatory layer, but **it is not the reviewed FF-1/FF-2/FF-3 design**, and
the R3 composition contradicts the supervisor's System 27 answer. Any final design must start from
the reviewed design and the verbatim words above.

## 5. Method: proven chain, not a new method

1. **Verheyleweghen (2015)** two-stage refrigeration cycle, the supervisor's requested starting
   point. Original MATLAB: `reference/verheyleweghen-2015-matlab/`. Port to CasADi + IPOPT:
   `optim/vh2015/` (reproduces the thesis optimum and COP optimum; multistart, one optimum).
   Pipeline to copy: residual equations → Newton for a consistent point → IPOPT → active set →
   SOC matrices (F, G_y, J_uu; exact local method).
2. **Jensen & Skogestad (2006), the base paper** (`context/papers/jensen-skogestad-2006-mfc.md`):
   MFC, SRK, 1 kmol/s, 26 MVs, 12 active constraints (4 superheats = 10 °C, T_LNG = −155 °C,
   P_low = 2 bar in all three cycles, 4 seawater coolers at max cooling), 4 unconstrained DOF in
   operation (3 NG temperatures + SR intermediate pressure), 10.896 MW. Benchmark gate passed by
   the site model: 10.860 MW (−0.3 %). Equation-oriented MFC in CasADi + IPOPT on that basis:
   `optim/mfc/` (operation optimum at plant UA 10.708 MW; area-free bound 10.071 MW; multistart;
   loss maps).
3. **Verheyleweghen & Jäschke**, SOC of an LNG plant (`context/papers/verheyleweghen-jaschke.md`):
   exact local method with measurement combinations; noise: 1 % of nominal, temperature 1 °C,
   low-side pressure 0.2 bar, high-side pressure 1 bar. Our SOC must be comparable with this.
4. **Equipment by equipment, the supervisor-approved format**: `equipment/01-seawater-cooler/`
   (the reference: PDF, README with the summary table, code `code/v3*.py`), then
   `02-precooler`, `04-liquefaction-swhe`, `05-subcooling-swhe` (steps 1–12 each, contour against
   the main CV with all constraint lines, IPOPT checked against a grid, SOC with back-off, dynamics
   and SIMC vs ZN).
5. **Plantwide**: combine the equipment by the supervisor's rule (§2), resolve the open cold-end
   closure (HANDOFF.md §13: option B, one closure for NG2 + NG3), and move to Hammerfest data by
   continuation.

## 6. What exists and its status

| Path | What | Status |
| --- | --- | --- |
| `src/*.js`, `build.py`, `site/` | Site model (SRK, J&S basis), P&ID, pages | Live; `python3 tools/verify.py` must show 0 errors before `main` |
| `optim/vh2015/` | Verheyleweghen 2015 in CasADi + IPOPT | Reproduces the thesis |
| `optim/mfc/` | EO MFC in CasADi + IPOPT, J&S basis | Benchmarked; used as downstream cost by equipment 2 |
| `equipment/01,02,04,05` | 12-step PDFs, code, results | Done (eq. 1 v3 approved by the supervisor) |
| `model/gpt-v0.8/` | Independent Snøhvit-scale build (PR EOS, SLSQP) | Audited 15 Dec |
| `model/v10/` | Plantwide equation-oriented model, CasADi + IPOPT, SRK, Hammerfest scale (J03 feed); steps 1–12 for the plant and equipment 6–11; make-up mass balances FF-1/2/3; region-based SOC with back-off prices | **Current basis (15 Dec).** Start with `model/v10/STATUS.md` (generated from `results/`). Phase-regime correction of 15 Dec in `regime.py`. `docs/*.md` (Indonesian) predate that correction: use their method text, take numbers from STATUS.md. Handover report of the build: `model/v10/REPORT-handover.md` |
| `model/v09/` | Integrated plant on v0.8 (sourced superheat floors, re-sized areas, sweeps, brute-force SOC) | Superseded by v10; cross-check only. Re-check 15 Dec found: P1 ratio controls not the reviewed design; P2 no DOF mapping to J&S 2006 (HP fixed, NG temperatures fixed, LR/SR discharge never optimised); P3 no benchmark run; P4 SLSQP, not IPOPT; P5 no 2-D contour / multistart; P6 SOC noise tighter than the benchmark, no exact local method; P7 objective in MW only; P8 pairing not reconciled with J&S; P9 PID τ, θ assumed; P10 2 K superheat at precooler A vs 10 °C in J&S; P11 feed basis vs nameplate; P12 GERG-2008 cases unconverged |

Equipment 6–11 (refrigerant seawater coolers and PR condenser; compressors; JT and level valves;
liquid expanders; drums and separators; ratio controls): `model/v10/docs/06.md`–`11.md` (method and
figures; numbers in `model/v10/STATUS.md`).

Key data and sources: `model/gpt-v0.8/sources.md` (with pages), `context/papers/*.md`,
`context/papers/hammerfest-plant-sources.md` (plant-side quotes checked at source),
`research/` (earlier source hunts). Power island: 5 × GE LM6000 PD DLE, 45.83 MW each at +4 °C
site, thermal efficiency 42 % (NTNU TEP10 course slides "Snøhvit LNG, Rotating equipment, Main
power supply"); objective parameters used so far: `context/project.md`.

## 7. How to work here

- Read this file, `CLAUDE.md` (site rules), `HANDOFF.md` (state and history), `context/decisions.md`
  and `context/open-questions.md` before changing anything.
- Build on the existing code and naming. Use the P&ID tags of `src/pid.js` and the stream names of
  `src/flowsheet.js` in anything the supervisor will see; give a mapping table when code uses other
  names.
- Do not edit `main` without the owner's request. Work in a new folder or branch and say what you
  changed. Commits that should deploy are authored `sundaysiagian <sundaisy742753@gmail.com>`.
- Search the literature properly: open the source, cite page and a short quote, say "not found"
  when it is not found. A guessed number is worse than an open question.
- When the supervisor's words and a model's assumption disagree, the supervisor's words win
  unless a source shows they are physically impossible; then say so plainly.
