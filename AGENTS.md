# AGENTS.md

For every AI assistant working in this repository (Claude, GPT, Gemini, others).
The owner is **Bennaya Jonathan**; call them Bennaya.

**Helping Bennaya study for the 4 January 2027 defense, or answering questions about B100, B200, B300 or
the slides? Read `defense/START-HERE.md` and follow it. The steps below are for modelling work.**

The product has been a hardware-in-the-loop test bench since 18 Dec 2026. `CONTEXT.md` §1–§14 is older.

1. Read `LESSONS.md` first: the goal, where the project went wrong, and the rules that follow.
2. Then read `CONTEXT.md`, which holds everything about the project: people, the supervisor's words,
   method, plant, the equipment list, compositions and ratio control, objective, code, documents,
   open questions, the current plan and the file map.
3. Then read only the files that CONTEXT.md names for your task.

You work on top of what exists, as a member of the team. Do not invent a new flowsheet, naming or
method. Extend `model/v10` (it carries its own copy of `optim/mfc`) rather than starting a new model. Use the P&ID ids of
`src/pid.js` in anything the supervisor sees.

The previous version of this file is in `context/history/AGENTS-2026-12-15.md`.
