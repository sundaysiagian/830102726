# Start here: current state for the seminar of 4 January 2027

State on 2 January 2027. This folder holds the latest material. If another file in the repository disagrees with it, this folder wins, except that the signed documents B200 rev 003 and B300 rev 002 stay as they are.

## The project in brief

TA2627.01.038, LNG Control, ITB Electrical Engineering capstone, by Bennaya Jonathan (control, hardware, controller software) and Gregorius Yoga (process model, plant model on the board). The seminar covers B200 (specifications) and B300 (design).

- **Plant studied:** the three refrigeration cycles (precooling PR, liquefaction LR, subcooling SR) of the Hammerfest LNG plant (Snøhvit), a mixed fluid cascade.
- **Order of the talk:** B100 (slides 2–7), B200 (8–13), B300 (14–27), closing (28–29), the demo title (30), a backup video of the PoC (31) and the closing cover (32). The order follows the course rules for B200 (requirements, characteristics, specifications, verification) and B300 (level 0, alternatives, level 1, behaviour, components, design verification, PoC, schedule and risks). The titles follow the headings of the course guide for the seminar.
- **Introduction (slides 2–3):** the plant and its operator Equinor in public numbers, and the user, Risvan Dirza, Ph.D. (ITB alumnus, NTNU doctorate, works at Equinor). TRL 7 is the reference at Equinor before a study may claim to answer its problems; this project aims at TRL 4, tested in the lab. No public document with a written Equinor TRL requirement was found; the source is the supervision note of 25 September 2026.
- **Problem, formulation A (slide 4):** how close is the refrigeration operation to its cheapest point when plant conditions change and the controller is not perfect? Cause 1 is the changing conditions. Cause 2 is the imperfect controller: noise, bias, delay, sensor failure. The problem slide names no control method. SOC first appears on slide 7 as the result of comparing three methods.
- **Two questions (slide 8):** B100 asks how to stay near the optimum when conditions change, and answers with SOC. B200 and B300 ask how much an imperfect controller affects SOC performance.
- **Control method:** self-optimizing control. A matrix H combines 17 measurements into the variables c = Hy, which are held at setpoints. Five PI loops below it hold superheat and the LNG temperature.
- **Product:** a hardware-in-the-loop test bench. A Jetson Orin Nano runs the plant model, an ESP32 runs the controller, and selected signals cross a real 0–3.0 V analog link where faults can be injected. It works offline and is not connected to a plant.
- **B100 to B200 (slide 8):** in B100 SOC is chosen; in B200 and B300 SOC is the system under test.

## Settled, not open for redesign

- Formulation A of the problem.
- 17 measurements in c = Hy: the team's engineering choice, supported by a loss calculation (slide 80).
- SOC with PI loops, two embedded boards, and the signed documents.

## Status of the evidence

- **Nothing has been measured on the project's hardware.** Prototype (B400) and verification (B500) come after the seminar.
- **The PoC is a full simulation** (slides 24–25): the plant model, the same C controller code that is meant for the ESP32, the signal chain, the faults and SOC. The hardware tests S01, S05, S07, S08, S12 and S23 and one closed loop are the first work of B400 (slide 48).
- **Schedule (slide 26):** the team starts on 18 January; lectures start on 1 February (W1, ITB calendar). Monev B400 is planned around the midterm week (W8, 29 March–2 April), Monev B500 in W14 (10–14 May), the B-series in W16 (24–28 May). EE Days 2027 has no published date; 21–25 June is an estimate from 2025 and 2026. The week of 8–12 March (Idulfitri) is not counted.
- Plant numbers are results of the team's own steady-state or dynamic simulation. Channel error, latency, power and temperature are design calculations from datasheets.
- Operating data from the plant is not available, so the model is compared with published cases (slides 91–92), not calibrated on field data.
- On the slides, "keputusan perancangan" or "nilai rancangan" marks a value set by the team. "Usulan B400" marks a proposal for the prototype stage; it does not change the signed B300.

## Files in this folder

| File | What it is |
|---|---|
| `slides.md` | text of all 118 slides; use these slide numbers |
| `TA262701038_D-Day.pdf` | the same deck as PDF (118 pages, page = slide number), including the highlighted journal pages |
| `TA262701038_D-Day.pptx` | the editable deck for the day itself |
| `Panduan-presentasi-D-Day.pdf` | presenting guide: every talk slide with numbered red boxes, the script, timing, Q&A notes, and a short explanation of every backup and appendix slide |
| `naskah-presentasi.md` | the same script and Q&A as text, with a code for each spoken point (4.2 = slide 4, second point) |
| `TUGAS-GPT-naskah.md` | brief for rewriting that script in more natural spoken Indonesian: what to improve and what must not change |
| `panduan-seminar-dan-cakupan.md` | the seven sections the course guide asks for, and the slides that answer them |
| `kepatuhan-ppa.md` | every rule from the PPA slides, the capstone handbook, the templates and Ford & Coulston, with the slide that answers it |
| `peta-nomor-slide.md` | how the slide numbers of the 122-slide deck map to this one, what was merged or dropped, and where each item is placed |
| `perbedaan-b100-b300.md` | where the deck differs from the signed B100, B200 and B300, with a one-sentence answer for each |
| `komentar-teman.txt` | what another team was asked at its seminar (anonymous) |
| `batch-1.1-notes.md` | earlier research on formulation A, implementation error and the 17 measurements; some links were lost |
| `measurements-and-pairing.md` | the team's calculation of loss against number of measurements, and of the pairing |
| `angka/` | calculation and result files behind the team's own numbers, with a table of which slide uses which file |

## What this replaces

- `submissions/TA262701038_Seminar.pptx` and `.pdf`, and `defense/text/slides.md`: the 63-slide deck as submitted, kept as a record. **Its slide numbers do not match the current deck.**
- `defense/START-HERE.md`: still useful for the product, dates and design. Its slide pointers belong to the 63-slide deck. The note at its top lists which of its open points the current deck answers.

- `defense/text/modul-sidang.md`, `modul-sidang-versi-gpt.md` and `poc-guide.md`: useful for explanations. Their slide numbers belong to the 63-slide deck.

## Reading order

**To work on the spoken script:** start with `TUGAS-GPT-naskah.md`. It has its own reading list.

**To study the project:**

1. This file, then `slides.md`, with the PDF for pictures.
2. `batch-1.1-notes.md` and `measurements-and-pairing.md`.
3. `defense/text/b200.md` and `defense/text/b300.md` (signed documents, text copies), then `defense/text/b100.md`.
4. `defense/ground-truth/ground_truth_TA038_1.md` to `_4.md` with their `README.md`: earlier evidence notes. Their slide numbers are the old ones.
5. When a question needs it: `defense/text/modul-sidang.md`, `defense/pemilihan-p-pi-pid.md`, `model/emulator/interface.md` (signals and commands), `model/v10/STATUS.md`, `context/model-1812/WS4.md`, `context/research/2026-12-16-hammerfest-assumptions.md`, `papers/`.

## Slide map

| Topic | Slides |
|---|---|
| Plant and operator, TRL; user profile; sources for both | 2; 3; 71 (references [68]–[75]) |
| Problem, two causes, supporting data, 5W1H | 4, 75 |
| Needs, stakeholders, objective | 5 |
| Constraints | 6 |
| B100 to B200; needs, objective and product characteristics; research and product, how the bench is used | 8; 9; 10 |
| Choice of control method; other methods; setpoint table | 7; 87–88; 103 |
| Control structure and algorithm | 18 |
| Must-pass specifications and performance examples; all 45; reasons; half and double the target | 11–12; 34–39; 55–57; 111–113 |
| Architecture choice; HIL rigs elsewhere | 15; 97–99 |
| Diagram level 0; level 1 and interfaces; function, input and output of each module; modes | 14; 16; 17; 19 |
| Board and converter choice; plant board price | 20; 110 |
| Error, latency and its sources, power, temperature; meaning in kelvin; LNG sensor accuracy | 21, 107, 114–115; 100; 109 |
| Parts and cost; where to buy; price comparison with B100 | 22; 72; 46 |
| Traceability | 23 |
| Risks and product limits | 27 |
| PoC (simulation) and its features; first hardware tests; schedule; work breakdown; task network | 24–25, video 31; 48; 26; 49–50, 116 |
| Impact numbers; model numbers; background numbers; why back-off costs | 28; 51; 95; 117 |
| Signal list; one control cycle | 43; 42 |
| Verification and validation, with the user's reply of 20 December; test plan and procedures | 13; 47, 58–60 |
| Failure analysis; M4/M5 circuit and thermal | 61; 62 |
| Composition and ratio control | 76–78 |
| Broken analog wire; outputs in FAULT mode | 104–105; 106 |
| DAC calibration; two seconds on both boards | 107; 108 |
| Measurement noise; the 17; SOC method | 79; 80; 81–82 |
| Pairing and layers; region switching | 83–84, 101; 85–86, 102 |
| PI tuning; LNG temperature response | 89; 90 |
| Model checks; public plant data | 91–92; 93–94 |
| References | 69–71 |
| Signal path between modules; configuration and INIT checks | 74; 118 |
