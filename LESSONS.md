# LESSONS.md: read this before doing any work in this repository

Written 15 Dec 2026 after an honest review of the project with Bennaya. Every agent (Claude,
GPT, Gemini or any other) reads this file first, then `CONTEXT.md`. If what you are about to do
matches anything under "Where we strayed" or "Where resources were wasted", stop and ask Bennaya first.

## The goal every piece of work is checked against

Pak Risvan Dirza, WhatsApp, 3 Oct 2026 (verbatim, `context/feedback/whatsapp-group-chat.txt` l.178–197):

> Studi SOC LNG 3 cycle sudah ada tapi asumsinya masih dengan komposisi refrigerant yang konstan -
> Studi ini belum realistis karena keuntungan MFC justru pada flexibilitas untuk mengontrol komposisi
> refrigerantnya. [...] Jadi, pertanyaan umumnya adalah bagaimana mengoptimalkan kilang LNG 3 cycles
> tanpa menggunakan RTO. Salah satu solusinya adalah dengan SOC. Untuk SOC, sub questionnnya adalah
> apa optimal controlled variablenya? [...] Pendekatan dengan loss yang paling sedikit adalah
> pendekatan terbaik.

In one line: **the refrigerant composition is an operating variable, moved through the three ratio
controls (FF-1, FF-2, FF-3)**. Find the controlled variables that keep the plant near its optimum
with composition free. Success means the least loss against the true optimum.

Follow-ups that define the method:
- 14 Nov: "Bagaimana melakukan optimasi komposisi kalau ratio kontrolnya belum ditentukan?"
- 28 Nov: the 12 steps, "Setiap equipment per ID/tag nya", and Peng-Robinson rather than SRK.
- 4 Dec: costs of two systems may be added only if the second system's variables do not enter the
  first. If they do, build a new cost function for the merged subsystem.
- 8 Dec: "ratio kontrolnya dimasukkan sebagai bagian dari subsistem yang relevan."

## Where we strayed

1. **Composition was held fixed in every model from October to 15 Dec.** That covers the site model
   (`src/model.js`), `optim/mfc` ("composition support fixed"), GPT's v0.8, v0.9 and v10. This is the
   Jensen & Skogestad (2006) assumption that Pak Risvan said makes the study unrealistic. The make-up
   ratio was set to zero "until the outlet is identified", and that temporary choice became the basis.
   Nobody checked the work against the 3 Oct goal, and the 14 Nov question stayed unanswered.
   The submitted B100 rev 2 itself promises it: "composition changed via add/remove ratio", with a
   rate limit on composition, and Tabel A5 shows a 2.22 % gain from re-optimised composition
   (`course/notes/00_B100_digest.md`).
2. **The per-equipment work stopped after 4 of the 35 process units on the P&ID** (seawater cooler,
   precooler, liquefaction SWHE, subcooling SWHE). The work then jumped to whole-plant models, although
   Pak Risvan asked for every equipment by ID/tag.
3. **Progress was measured against the work done, not against the goal.** "75 %" on 15 Dec was about
   45–50 % once checked against the 3 Oct goal.
4. **Feedback was answered point by point** (the 27 Nov list, the 4 Dec list) while the questions
   that define the thesis (3 Oct, 14 Nov) stayed open.
5. **SRK stayed in places after Pak Risvan said Peng-Robinson is the usual choice (28 Nov).** Some
   files still describe v10 as SRK although it runs Peng-Robinson for Hammerfest.

## Where resources were wasted

- **The scenario-based method** in B100 and B200 rev 001 was rejected, and the whole specification
  chain had to be redone.
- **The November website build-out** (more pages, P&ID drawing passes, cutaways, several Bahasa
  editing passes) helped the reviews, but little of it feeds the model or the documents.
- **Five plant-model generations were rebuilt rather than extended**: site JS (SRK), `optim/mfc`,
  GPT v0.8, v0.9, v10. None of them had composition free.
- **Units closed on different bases**, so the interfaces did not match. Examples: seawater 5 °C vs
  6 °C, J&S vs Jensen (2003) feed composition, SR flow 464 vs 632 t/h between NG2 and NG3. The outlet
  of one equipment must equal the inlet of the next.
- **Work handed to other LLMs without the P&ID context** had to be audited and partly thrown away.
  For example, v0.9's "R1/R2/R3" ratio design is not the reviewed FF-1/2/3 design.
- **On the night of 15 Dec**, three things went to waste:
  - a long chain of fixed-composition detail (region sweeps, LNG-temperature sensor error 0.4–0.8 K),
    done before the basis was checked;
  - three study-guide sections written on the wrong framing;
  - a composition test with a bookkeeping bug, which reused the 3 °C result at 9 °C.

## Rules that follow from this

1. Before any task, write one line saying which part of the 3 Oct goal it moves. If it moves none,
   do not do it without Bennaya's agreement.
2. **Extend, do not rebuild.** The code base is `model/v10`, which carries its own copy of `optim/mfc`. The per-equipment
   models are split out of it, with the same equations and the same numbers.
3. **Composition is free, through the ratio controls**, unless Bennaya decides otherwise for a stated reason.
4. **Peng-Robinson** for all Hammerfest work. SRK is used only to replay the Jensen & Skogestad 2006
   benchmark.
5. **One stream table for the whole plant.** Every unit's outlet is the next unit's inlet.
6. Every number has a source (author, year, page, quote) or is marked **[ASUMSI]**.
7. Measure progress against the deliverable (B200–B300 with composition free) and state the number
   honestly.
8. Nothing is "done" until it has been checked: arithmetic by running it, a document by opening it,
   a figure by looking at it.
9. Ask Bennaya before any step that is expensive or cannot be undone; otherwise proceed without stopping.
10. When Bennaya's words and an agent's assumption disagree, Bennaya's and Pak Risvan's words win, unless a
    source shows they are physically impossible. In that case, say so plainly.
11. Every new v10 module calls `choose('PR')` before it builds a model. The basis default is SRK: the
    same build without it gave 19,264 USD/h instead of 18,259 (16 Dec).
12. A margin on an active constraint is not free: 0.3 K on the PR condenser guard cost ~22 USD/h
    (pr.cond shadow price ~219 USD/h per bar). Check the shadow price before adding a margin.

13. A phase-regime guard that binds at an optimum is a model artefact until shown otherwise: release it
    to two-phase, re-solve, and keep the result if the site flash agrees and J drops. On 16 Dec the stored
    guard RPC-LP.sr5 = V! held mode I at the SR dew point (4.5 USD/h, and 2 false active constraints).14. A rating means what its standard says. Motor ratings are shaft power (IEC 60034-1, clause 5.5.3); v10
    first read the 2 x 65 + 32 MW ratings as electrical power, which cut the active LR limit by 3 % and
    cost ~35 USD/h (16 Dec). `plant.RATING_AT_SHAFT` now holds the reading.
15. Once a phase guard is released (lesson 13), every build of the plant model must start from the regime's
    optimum (results/regime.json 'point'), not from design(): the released regime does not converge from
    the design seed. control.resume(), study.nominal(), composition_run.base_point() and loops.start() do this.
