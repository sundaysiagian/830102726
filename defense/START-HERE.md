# Start here: studying for the TA2627.01.038 defense

> **Current material: [`current/README.md`](current/README.md).** The slide numbers and open points below refer to the 63-slide deck as submitted; the current deck (`TA262701038_D-Day.pptx`) has 120 slides. To rewrite the spoken script, start with [`current/TUGAS-GPT-naskah.md`](current/TUGAS-GPT-naskah.md).
>
> Points from sections 5 and 6 that the current deck answers (slide numbers of the current deck):
>
> | Point | Slide |
> |---|---|
> | Outputs in FAULT mode (6.1) | 109, a proposal for B400 |
> | What starts a scan (6.2) | 40, 111: the arriving D1 frame |
> | One corrupted frame (6.3) | 63: it is discarded; BACKUP starts when the last valid data is older than 200 ms |
> | Which command each c moves (6.4) | 82, to be verified in B400 |
> | Switching from R1 to R2 (6.5) | 85; the position of the boundary line is still to be found in B400 |
> | How the error for 281,4 USD/h was set (6.10) | 48: accuracy limits with one sign pattern per case, not Monte Carlo |
> | Broken analog wire, 1,8 s against 300 ms (5) | 107–108: proposed change for B400, 238 ms nominal |
> | Op-amp choice (5) | 22: MCP6002 only |
> | MPC (5) | 86, 88 |
>
> Still open: the correction formula for the calibration (6.6; slide 110 gives the check), the rate-of-change limit (6.7), the source of extra ethane and propane (6.8; slide 75 treats it as an assumption), and the full signal list (6.9; slides 41 and 79 give part of it).

State of 27 December 2026. Written for GPT, or any other assistant, that helps Bennaya Jonathan study.
Where an older file in this repository disagrees with this one about the product, the dates or the
numbers, this file and the submitted documents win.

## 1. Your job

Bennaya presents and defends this project on **Monday 4 January 2027, 08.00–10.00**: 30 minutes of
presentation, 65 minutes of questions, 15 minutes of PoC demo, in Bahasa Indonesia. The table from the
organisers prints "04-Dec-26", most likely a typo. Bennaya prepares alone, so they must also be able to answer for
the parts of their teammate, Gregorius Yoga Robianto. The work was finished in a rush, and they are now learning it from
the basics.

How to teach:
0. Call them **Bennaya**.
1. Explain in simple, intuitive **Bahasa Indonesia first**, even when the question is in English. Go
   deeper only when asked.
2. Explain each term the first time it appears. Write natural Indonesian, not translated English. Keep
   the usual lab words: error, noise, board, setpoint, overshoot, stakeholders.
3. Correct a wrong idea directly and say which part was right.
4. Say what kind of number each number is: simulation, design calculation, team score, decision or
   [ASUMSI]. **Nothing has been measured on the prototype hardware.** Never call a number "measured".
5. Do not invent answers to the ten open points in section 6.
6. Help Bennaya argue for the design with reasons and sources, without claiming a test, a source or a
   result that does not exist.
7. B100, B200 and B300 are signed and the seminar slides are final. Explain them; do not propose edits to them.
   Slide 6 is the bridge from B100 to B200: B100 chose SOC and noted that it had not been tested on physical
   control hardware (P5); B200 and B300 design the test bench.

## 2. What to read

| For | File |
|---|---|
| Everything, taught from zero (main study text) | `defense/text/modul-sidang.md`; with pictures: `defense/Modul-sidang-4-Jan.pdf` (88 pages) |
| Shorter module, 40 pages, by GPT: skips basic LNG processing, focuses on B100–B300, practice questions and slide scripts. Its "modul lama" is the 88-page module above | `defense/text/modul-sidang-versi-gpt.md`; PDF: `defense/Modul-sidang-4-Jan-versi-GPT.pdf` |
| B100, proposal, rev 002 | `defense/text/b100.md`; `submissions/b100-002.pdf` |
| B200, specifications, rev 003 | `defense/text/b200.md`; `defense/submitted/B200-TA2627.01.038-003.pdf` |
| B300, design, rev 002 | `defense/text/b300.md`; `defense/submitted/B300-TA2627.01.038-002.pdf` |
| Seminar slides, 63 (talk = 1–24, the rest is appendix) | `defense/text/slides.md`; `submissions/TA262701038_Seminar.pdf`; the `.pptx` has the speaker notes |
| Why PI and not P or PID, with literature and a short spoken answer | `defense/pemilihan-p-pi-pid.md` |
| PoC demo run sheet | `defense/text/poc-guide.md`; code in `poc/` |
| Plant model results and the Jetson emulator | `context/model-1812/MODEL-REPORT.md`, `model/emulator/interface.md` |
| Supervisors' own words | `context/feedback/`, `context/decisions.md` |

The module's chapters: 1 the story, 2 concepts, 3 B100, 4 B200, 5 B300, 6 Yoga's parts, 7 how the documents were made, 8 defending
the design, 9 questions and answers, 10 script per slide, 11 number sheet and glossary, 12 sources.

References: "h.8" is a page and "s17" a slide. **S17 with a capital S is specification 17.** In the
text copies, headings give the page or slide number. The copies are automatic, so tables can shift and
figures are missing; the PDF decides.

The B200 and B300 PDFs here are the final versions without the supervisors' signatures. Their text is the
same as the signed scans.

**Do not open** `context/feedback/img/` (annotated screenshots of a restricted plant drawing) or
`context/anchor-penulisan/` (personal essays). Neither is needed for studying.

**Out of date for the defense:** `LESSONS.md`, `CONTEXT.md` §1–§14, `context/project.md`, everything in
`context/history/`, and the B200 rev 002 and B300 rev 001 files in `context/b200-b300/`. They describe the project before the product became a test bench on 18 December.
They stay useful for the plant and the model. Model numbers there, such as J* = 18.259 USD/h, are older
than the submitted 18.219,95.

## 3. The project in one page

**Plant.** Hammerfest LNG (Snøhvit) on Melkøya, Norway, cools natural gas from 12 °C to −155 °C at high
pressure with three refrigeration cycles in cascade, a mixed fluid cascade (MFC). The final drop to about
−162 °C happens when the pressure is let down, outside our model.

**Problem.** The cheapest operating point moves when seawater temperature or gas flow changes. The
control studies the project cites keep the refrigerant composition fixed during operation.

**Method, B100.** Three control concepts were compared: setpoint scheduling 0,243; self-optimizing
control (SOC) **0,403**; feedback real-time optimization 0,353. SOC keeps a combination of measurements,
c = Hy, at a constant target, so the plant stays near its cheapest point without optimizing online.
"SOC" here never means state of charge.

**Product, B200 and B300.** A hardware-in-the-loop (HIL) test bench on a lab table. It does not control
Hammerfest and uses no plant data. A Jetson Orin Nano runs a dynamic emulator of the plant, an ESP32 runs
the controller, and part of the signals crosses real wires as 0–3,0 V, where the user can inject bias,
noise, a broken wire or a stuck valve. It answers: how much does control performance change when the
signals are imperfect?

**Why a test bench?** For LNG plants, the SOC studies cited were assessed in simulation with assumed
noise. The team has no plant access, and a specification must describe something the team can build and
measure. B100 already named a HIL prototype (h.5, h.15) and listed the missing hardware test as P5 (h.13).

**Status.** B100, B200 and B300 are signed. The emulator program and a one-loop laptop demo exist.
The hardware is not built, and B400 (build) and B500 (test) have not started. Pak Risvan replied on
20 December that the bench is interesting and in line with earlier discussions, and that he has more
input for later. That supports the product; it does not approve the specification numbers.

## 4. Numbers that come up most

| Quantity | Value | Kind |
|---|---|---|
| Specifications; must-pass | 45; 19 (5 + 8 + 6) | decision |
| Architecture score, A3 two boards with analog and digital | 4,20 of 5 (A5 3,60; A2 3,24) | team score |
| Update periods: SOC / PI scan / model step | 1 s / 100 ms / 50 ms | decision |
| Signals | 31 measurements (4 analog), 16 commands (2 analog) | decision |
| Measurement channel error | 3,24 mV = 0,11 %; limit 1 % | calculation |
| Latency, data frame to command | 11,1 ms; limit 100 ms | calculation |
| Average age of a reading | about 133 ms (not the same thing as latency) | calculation |
| Maximum power | 26,0 W; limit 30 W | calculation |
| Air temperature rise in the box | 18 K with vents alone; limit 15 K, so fan airflow is needed | calculation |
| Cash cost | Rp1.247.500; cap Rp1,5 million | calculation, partly [ASUMSI] |
| Best nominal operating cost J* | 18.219,95 USD/h (fuel and CO₂ only) | simulation |
| Compressor shaft power | 139,52 MW | simulation |
| Worst loss: noise only / margins only / both, at ±0,4 K | 0,65 / 147,9 / 281,4 USD/h | simulation |

The three losses are separate calculations. Do not add them, and do not call them savings.
Chapter 11 of the module has the full sheet.

## 5. Weak points to know before the examiners find them

- There is no hardware result yet. The laptop demo is software-in-the-loop: it shows control logic, not analog error or timing.
- A broken analog wire takes about 1,8 s to detect, while S06 allows 300 ms (calculated in the module, 8.4).
- The emulator responds roughly 6 to 67 times faster than the v10 reference, depending on the loop, so S38 is not met yet.
- LMV358, listed beside MCP6002 in B300, is not an equal substitute: its input range is too small for 3,0 V on a 3,3 V supply.
- The 163,25 USD/h composition saving needs an assumed source of extra ethane and propane. With the sources on the P&ID it is zero.
- B100, B200 and B300 do not discuss MPC. The answer is in argument 3 of section 8.2.

Section 8.2 has a rebuttal and a follow-up for seven likely objections. Section 8.3 lists what to concede quickly.

## 6. Open points: do not make up answers

The documents do not settle these (module 8.5):
1. The output values in FAULT mode.
2. What starts a scan: an arriving frame (slide 17) or the 100 ms tick (slide 34).
3. Whether one corrupted frame may send the controller to BACKUP.
4. Which setpoint each combined value c changes.
5. Which measurement and threshold switch the controller from region R1 to R2.
6. The correction formula for the 11-point calibration.
7. The rate-of-change limit for detecting a broken analog wire.
8. Where extra ethane and propane come from, and where surplus refrigerant leaves.
9. The full list of the 27 digital measurements and 14 digital commands. It exists only in the emulator interface notes.
10. How the error was drawn for the 281,4 USD/h figure. Slide 42 and the program differ.

The spoken answer: *"Itu belum kami tetapkan di B300, dan akan diputuskan di awal B400."*
Points 4 and 5 also need Pak Risvan; point 8 is his to answer.

## 7. Where the studying is now

Bennaya is in chapter 1, on how refrigeration works. These ideas have been explained once; check them with a
short question before building on them.

- **Two streams that never mix.** Natural gas goes straight into the heat exchangers and passes once: PR,
  LR, SR. It never enters the refrigerant compressors. The refrigerant circulates.
- **PR, LR and SR are three complete cycles**, each with its own compressor, seawater cooler, expansion
  valve and heat exchanger. PR has two heat exchangers, because its refrigerant boils at two pressures.
- **The warmer cycles pre-cool the colder ones.** SR refrigerant is mostly methane and cannot condense at
  seawater temperature, so after the seawater cooler it passes through the PR and LR exchangers. Heat
  goes from SR to LR to PR and ends in the sea.
- **Compressor.** A spinning wheel throws the vapour outward, and slowing it down turns speed into
  pressure. The vapour gets hot from the motor's work, and that is what lets seawater take its heat.
- **Expansion valve.** A narrow opening. Pressure drops, so the boiling point drops, and part of the
  liquid boils at once. The heat for that comes from the refrigerant itself, so it gets colder.
- **Why "sedikit lebih dingin", not "sedingin mungkin".** The refrigerant should be as liquid as possible,
  but only slightly colder than the gas. A colder refrigerant must boil at a lower pressure, so the
  compressor works harder for the same heat. This is why there are three cycles.

Two details to add when this comes up again:
- The heat exchangers differ. In the plant drawing the precoolers are **plate-fin** (flat channels), and the
  liquefaction and subcooling ones are **spiral-wound**, which look like a tall vessel with bundles of small tubes.
- The drawing also has a liquid expander in SR, parallel to the valve. The team's v10 model uses the valve.

Next: finish sections 1.3–1.7 (composition, SOC, why a test bench), then chapter 2. The nightly schedule is at the start of the module.

## 8. Words to start a chat with

> Baca `defense/START-HERE.md` di repo `sundaysiagian/830102726`, lalu bab yang relevan di
> `defense/text/modul-sidang.md`. Bantu saya belajar untuk sidang 4 Januari. Jelaskan sederhana dalam
> bahasa Indonesia dulu, sebut file dan subbab sumbernya, dan jangan menebak hal yang belum dijawab
> dokumen. Lanjutkan dari bagian 7.
