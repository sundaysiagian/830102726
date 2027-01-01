# Start here: current state for the seminar of 4 January 2027

State on 1 January 2027. This folder holds the latest material. If another file in the repository disagrees with it, this folder wins, except that the signed documents B200 rev 003 and B300 rev 002 stay as they are.

## The project in brief

TA2627.01.038, LNG Control, ITB Electrical Engineering capstone, by Bennaya Jonathan (control, hardware, controller software) and Gregorius Yoga (process model, plant model on the board). The seminar covers B200 (specifications) and B300 (design).

- **Plant studied:** the three refrigeration cycles (precooling PR, liquefaction LR, subcooling SR) of the Hammerfest LNG plant (Snøhvit), a mixed fluid cascade.
- **Order of the talk:** B100 (slides 2–7), B200 (8–13), B300 (14–27), closing (28–29), the demo title (30) and the closing cover (31). The order follows the course rules for B200 (requirements, characteristics, specifications, verification) and B300 (level 0, alternatives, level 1, behaviour, components, design verification, PoC, schedule and risks). The titles follow the headings of the course guide for the seminar.
- **Introduction (slides 2–3):** the plant and its operator Equinor in public numbers, and the user, Risvan Dirza, Ph.D. (ITB alumnus, NTNU doctorate, works at Equinor). TRL 7 is the reference at Equinor before a study may claim to answer its problems; this project aims at TRL 4, tested in the lab. No public document with a written Equinor TRL requirement was found; the source is the supervision note of 25 September 2026.
- **Problem, formulation A (slide 4):** how close is the refrigeration operation to its cheapest point when plant conditions change and the controller is not perfect? Cause 1 is the changing conditions. Cause 2 is the imperfect controller: noise, bias, delay, sensor failure. The problem slide names no control method. SOC first appears on slide 7 as the result of comparing three methods.
- **Two questions (slide 8):** B100 asks how to stay near the optimum when conditions change, and answers with SOC. B200 and B300 ask how much an imperfect controller affects SOC performance.
- **Control method:** self-optimizing control. A matrix H combines 17 measurements into the variables c = Hy, which are held at setpoints. Five PI loops below it hold superheat and the LNG temperature.
- **Product:** a hardware-in-the-loop test bench. A Jetson Orin Nano runs the plant model, an ESP32 runs the controller, and selected signals cross a real 0–3.0 V analog link where faults can be injected. It works offline and is not connected to a plant.
- **B100 to B200 (slide 8):** in B100 SOC is chosen; in B200 and B300 SOC is the system under test.

## Settled, not open for redesign

- Formulation A of the problem.
- 17 measurements in c = Hy: the team's engineering choice, supported by a loss calculation (slide 81).
- SOC with PI loops, two embedded boards, and the signed documents.

## Status of the evidence

- **Nothing has been measured on the project's hardware.** Prototype (B400) and verification (B500) come after the seminar.
- **The PoC is a full simulation** (slides 24–25): the plant model, the same C controller code that is meant for the ESP32, the signal chain, the faults and SOC. The hardware tests S01, S05, S07, S08, S12 and S23 and one closed loop are the first work of B400 (slide 47).
- **Schedule (slide 26):** the team starts on 18 January; lectures start on 1 February (W1, ITB calendar). Monev B400 is planned around the midterm week (W8, 29 March–2 April), Monev B500 in W14 (10–14 May), the B-series in W16 (24–28 May). EE Days 2027 has no published date; 21–25 June is an estimate from 2025 and 2026. The week of 8–12 March (Idulfitri) is not counted.
- Plant numbers are results of the team's own steady-state or dynamic simulation. Channel error, latency, power and temperature are design calculations from datasheets.
- Operating data from the plant is not available, so the model is compared with published cases (slides 94–96), not calibrated on field data.
- On the slides, "keputusan perancangan" or "nilai rancangan" marks a value set by the team. "Usulan B400" marks a proposal for the prototype stage; it does not change the signed B300.

## Files in this folder

| File | What it is |
|---|---|
| `slides.md` | text of all 122 slides; use these slide numbers |
| `TA262701038_D-Day.pdf` | the same deck as PDF (122 pages, page = slide number), including the highlighted journal pages |
| `TA262701038_D-Day.pptx` | the editable deck for the day itself |
| `Panduan-presentasi-D-Day.pdf` | presenting guide: every talk slide with numbered red boxes, the script, timing and Q&A notes |
| `naskah-presentasi.md` | the same script and Q&A as text, with a code for each spoken point (4.2 = slide 4, second point) |
| `TUGAS-GPT-naskah.md` | brief for rewriting that script in more natural spoken Indonesian: what to improve and what must not change |
| `panduan-seminar-dan-cakupan.md` | the seven sections the course guide asks for, and the slides that answer them |
| `kepatuhan-ppa.md` | every rule from the PPA slides, the capstone handbook, the templates and Ford & Coulston, with the slide that answers it |
| `peta-nomor-slide.md` | slide numbers of the 118-slide deck of 30 December and the 120-slide deck of 1 January, with the matching numbers here, and where each item is placed |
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
| Plant and operator, TRL; user profile; sources for both | 2; 3; 122 |
| Problem, two causes, supporting data, 5W1H | 4, 74–75 |
| Needs, stakeholders, objective | 5 |
| Constraints | 6 |
| B100 to B200; needs, objective and product characteristics; research and product, how the bench is used | 8; 9; 10 |
| Choice of control method; other methods; setpoint table | 7; 88–90; 108 |
| Control structure and algorithm | 18 |
| Must-pass specifications and performance examples; all 45; reasons; half and double the target | 11–12; 33–38; 54–56; 116–118 |
| Architecture choice; HIL rigs elsewhere | 15; 101–104 |
| Diagram level 0; level 1 and interfaces; function, input and output of each module; modes | 14; 16; 17; 19 |
| Board and converter choice; plant board price | 20; 115 |
| Error, latency, power, temperature; meaning in kelvin; LNG sensor accuracy | 21; 105; 114 |
| Parts and cost; where to buy; cost scope and break-even | 22; 71; 120 |
| Traceability | 23 |
| Risks and product limits | 27 |
| PoC (simulation) and its features; first hardware tests; schedule; work breakdown; 2027 holidays and milestones | 24–25; 47; 26; 48–49; 121 |
| Impact numbers; model numbers; background numbers; how J* is calculated | 28; 50; 99; 119 |
| Signal list; one control cycle | 42; 41 |
| Verification and validation, with the user's reply of 20 December; test plan and procedures | 13; 46, 57–59 |
| Failure analysis; M4/M5 circuit and thermal | 60; 61 |
| Composition and ratio control | 76–78 |
| Broken analog wire; outputs in FAULT mode | 109–110; 111 |
| DAC calibration; computing schedule of both boards | 112; 113 |
| Measurement noise; the 17; SOC method | 79–80; 81; 82–83 |
| Pairing and layers; region switching | 84–85, 106; 86–87, 107 |
| PI tuning; LNG temperature response | 91; 92–93 |
| Model checks; public plant data | 94–96; 97–98 |
| References | 68–70, 122 |
