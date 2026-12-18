# Brief for every model-1812 agent (read fully before starting)

Repo: `/home/user/830102726`, branch `model-1812` (already checked out). The working tree is **shared with up to
five other agents working at the same time**. Capstone of GOY (Bennaya Siagian): plantwide optimisation and
self-optimising control (SOC) of Hammerfest LNG System 25, a three-cycle MFC (PR precooling, LR liquefaction,
SR subcooling). Supervisor Pak Risvan Dirza (Equinor) wants: refrigerant composition as an operating variable
moved by the ratio controls FF-1/2/3; Pak Risvan's 12 steps per equipment by ID/tag; Peng-Robinson; costs add
only where parts are decoupled.

## Read first (in this order, only what you need beyond this)
1. `LESSONS.md` (all; rules 11–15 are hard rules).
2. `CONTEXT.md` §5 (method, 12 steps), §6–§10, §11 (code base), §14.
3. `context/model-1812/PLAN.md` (§0 common basis, §1 inventory, §2 your workstream row).
4. Your workstream's own pointers in your task prompt.

## Hard rules
- Peng-Robinson only: call `choose('PR')` (from `model/v10/basis.py`) before building any v10 model.
- Every v10 build starts from the regime optimum: `loops.start()` or `composition_run.base_point()` /
  `results/mode_I_released.json` (`p`, `extra`). Do not start from `design()`.
- Never overwrite `model/v10/results/mode_I*.json` or any existing results file. Never run `run_all.py`,
  `regime.derive`, `loops.rebase`, `status.py` or any function that `save()`s to an existing name. Write new files
  only in the paths your task owns (e.g. `model/v10/results/<ws>/`). If a v10 helper calls `save(name, …)`,
  wrap it or pass a new name.
- Seawater is a disturbance; range 3 / 6 / 9 °C (= v10 cooler outlet `Tsw` 9 / 12 / 15 °C), PLAN §0.
- Composition bounds ±0.1 mole fraction around the base.
- Every number in your write-up has a source (author, year, page) or is marked **[ASUMSI]**. A negative loss means
  the optimiser is wrong; investigate, never report it as a gain. Never loosen a constraint quietly.
- Do not touch: `hardware/`, `submissions/`, `context/b200-b300/`, `src/`, `site/`, `data/`, `build.py`, and any
  file another workstream owns. Read them freely.
- Never seek or reconstruct the restricted Statoil P&ID; the site's redraw (`src/pid.js`, `src/flowsheet.js`) and
  `equipment/00-plant-map/` are the topology. Never commit commercial textbooks. Never send `context/feedback/img`
  anywhere. Do not send repo content to outside services; web searches for public facts are fine.
- No PDFs, no slides. Markdown, code, JSON.
- Working notes in English. Nothing you write may mention AI, Claude, agents or tools (the documents go to the
  supervisor later). Write as the current state, not as a change log.
- Do not stop to ask anyone. Record each judgement call in your `context/model-1812/<WS>.md` under a heading
  "Decisions" (decision · choice · why · what changes otherwise); the orchestrator collects them.

## Machine
- 4 cores, 15 GB, shared by all agents. One v10 rebuild + solve ≈ 8 s alone. Run your solves sequentially (one
  process, at most two), `export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1`. Python 3.13, CasADi 3.8.2 with IPOPT,
  numpy, scipy, CoolProp, matplotlib installed; Node 22 (v10's site flash bridge).
- Foreground commands time out at 10 min: run long jobs with `nohup … > log 2>&1 &` (or the background option)
  and poll the log; write intermediate JSON so a killed job loses little.
- Typical import from the repo root:
  `cd model/v10 && python3 -I -c "import sys; sys.path.insert(0,'.'); import loops; p,m,r=loops.start(); print(r['J'])"`
  (prints 18219.95…). `composition.solve_at / solve_rel`, `loops.solve_free`, `loops.record`, `composition.at_d`
  (disturbance), `composition.with_z` (composition) are the main helpers.

## Git and status (shared tree: follow exactly)
- Commit + push only your own paths: `bash context/model-1812/bin/commit.sh "WSx: message" <path> [<path> …]`
  (locks, commits as sundaysiagian <sundaisy742753@gmail.com>, pushes `model-1812`). Commit at least every hour
  and whenever a result lands. Never run `git checkout`, `reset`, `stash`, `rebase`, `pull`, `add -A` or `commit -a`.
- After each step: `python3 context/model-1812/bin/status.py <WS> "<one paragraph: done, key numbers, next>"`.
- Your write-up is `context/model-1812/<WS>.md`: method, numbers, sources, what is still open, Decisions.

## Final answer to the orchestrator
≤ 300 words: what is done (key numbers and paths), what is open, decisions taken, and the exact commands that
reproduce your results from a clean process (the verifier will run them).

## Settled in round 1 (use these; details in the WS files)
- Plant board = Jetson Orin Nano Super running `model/emulator/` (numpy, dt 0.1 s); WS5.md.
- Seawater 3/6/9 °C confirmed (thinkstep 2017, OGJ 2007, Rian et al. 2006, Jensen 2003 Table E.5 6 °C design).
  v10 J* at Tsw 9/12/15 °C: 17,640.8 / 18,219.95 / 18,832.1 USD/h, same active set (WS6.md, `results/ws6/sens.json`).
- **Warm-case start rule (WS6):** when a case raises the PR condensing limit (`plant.pr_limit`) above the start's PR
  discharge pressure, raise the start's `p['pr']['Ph']` to that limit + 0.02 bar before solving; without it v10
  stops at the iteration limit for Tsw > 12 °C. Code: `model/v10/ws6_sens.py`.
- SR flow: v10 457.9 t/h (Statoil design 463.6 t/h, Jensen 2003 Table E.5); 632 t/h retired.
- Motors: ratings are shaft output; LR has the 32 MW motor (only active machine limit, ≈ 32.7 USD/h per MWe).
- pr-aux1/2: function unknown in public sources; working reading [ASUMSI] PR chillers serving Systems 26/27, not in v10.
- Composition: P&ID sources only → ΔJ = 0 (all make-up raises J); with C2/C3/N2 make-up [ASUMSI] → −163.25 USD/h
  (held) or −31.3 USD/h (continuous make-up steady state) (WS1.md, `results/ws1/`).
- Format examples for a unit folder: `equipment/10-ff1/README.md`, `equipment/13-pr-k1/README.md`.
