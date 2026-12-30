# Start here: current state for the seminar of 4 January 2027

State on 30 December 2026. This folder holds the latest material. If another file in the repository disagrees with it, this folder wins, except that the signed documents B200 rev 003 and B300 rev 002 stay as they are.

## The project in brief

TA2627.01.038, LNG Control, ITB Electrical Engineering capstone, by Bennaya Jonathan (control, hardware, controller software) and Gregorius Yoga (process model, plant model on the board). The seminar covers B200 (specifications) and B300 (design).

- **Plant studied:** the three refrigeration cycles (precooling PR, liquefaction LR, subcooling SR) of the Hammerfest LNG plant (Snøhvit), a mixed fluid cascade.
- **Order of the talk:** B100 (slides 2–5), B200 (6–11), B300 (12–22), closing (23–24), the demo title (25) and the closing cover (26). The titles follow the headings of the course guide for the seminar.
- **Problem, formulation A (slide 2):** how close is the refrigeration operation to its cheapest point when plant conditions change and the controller is not perfect? Cause 1 is the changing conditions. Cause 2 is the imperfect controller: noise, bias, delay, sensor failure. The problem slide names no control method. SOC first appears on slide 5 as the result of comparing three methods.
- **Two questions (slide 6):** B100 asks how to stay near the optimum when conditions change, and answers with SOC. B200 and B300 ask how much an imperfect controller affects SOC performance.
- **Control method:** self-optimizing control. A matrix H combines 17 measurements into the variables c = Hy, which are held at setpoints. Five PI loops below it hold superheat and the LNG temperature.
- **Product:** a hardware-in-the-loop test bench. A Jetson Orin Nano runs the plant model, an ESP32 runs the controller, and selected signals cross a real 0–3.0 V analog link where faults can be injected. It works offline and is not connected to a plant.
- **B100 to B200 (slide 6):** in B100 SOC is chosen; in B200 and B300 SOC is the system under test.

## Settled, not open for redesign

- Formulation A of the problem.
- 17 measurements in c = Hy: the team's engineering choice, supported by a loss calculation (slide 75).
- SOC with PI loops, two embedded boards, and the signed documents.

## Status of the evidence

- **Nothing has been measured on the project's hardware.** Prototype (B400) and verification (B500) come after the seminar.
- Plant numbers are results of the team's own steady-state or dynamic simulation. Channel error, latency, power and temperature are design calculations from datasheets.
- Operating data from the plant is not available, so the model is compared with published cases (slides 88–90), not calibrated on field data.
- On the slides, "keputusan perancangan" or "nilai rancangan" marks a value set by the team. "Usulan B400" marks a proposal for the prototype stage; it does not change the signed B300.

## Files in this folder

| File | What it is |
|---|---|
| `slides.md` | text of all 115 slides; use these slide numbers |
| `TA262701038_D-Day.pdf` | the same deck as PDF (115 pages, page = slide number), including the highlighted journal pages |
| `TA262701038_D-Day.pptx` | the editable deck for the day itself |
| `batch-1.1-notes.md` | earlier research on formulation A, implementation error and the 17 measurements; some links were lost |
| `measurements-and-pairing.md` | the team's calculation of loss against number of measurements, and of the pairing |
| `angka/` | calculation and result files behind the team's own numbers, with a table of which slide uses which file |

## What this replaces

- `submissions/TA262701038_Seminar.pptx` and `.pdf`, and `defense/text/slides.md`: the 63-slide deck as submitted, kept as a record. **Its slide numbers do not match the current deck.**
- `defense/START-HERE.md`: still useful for the product, dates and design. Its slide pointers belong to the 63-slide deck. The note at its top lists which of its open points the current deck answers.

## Reading order

1. This file, then `slides.md`, with the PDF for pictures.
2. `batch-1.1-notes.md` and `measurements-and-pairing.md`.
3. `defense/text/b200.md` and `defense/text/b300.md` (signed documents, text copies), then `defense/text/b100.md`.
4. `defense/ground-truth/ground_truth_TA038_1.md` to `_4.md` with their `README.md`: earlier evidence notes. Their slide numbers are the old ones.
5. When a question needs it: `defense/text/modul-sidang.md`, `defense/pemilihan-p-pi-pid.md`, `model/emulator/interface.md` (signals and commands), `model/v10/STATUS.md`, `context/model-1812/WS4.md`, `context/research/2026-12-16-hammerfest-assumptions.md`, `papers/`.

## Slide map

| Topic | Slides |
|---|---|
| Problem, two causes, supporting data, 5W1H | 2, 68–69 |
| Needs, stakeholders, objective | 3 |
| Constraints | 4 |
| B100 to B200; research and product, how the bench is used | 6; 7 |
| Choice of control method; other methods; setpoint table | 5; 82–84; 102 |
| Control structure | 8 |
| Must-pass specifications; all 45; reasons; half and double the target | 10; 28–33; 48–50; 110–112 |
| Architecture choice; HIL rigs elsewhere | 13; 95–98 |
| Diagram level 0; level 1 and interfaces; function of each module and modes | 12; 14; 15 |
| Board and converter choice; plant board price | 16; 109 |
| Error, latency, power, temperature; meaning in kelvin; LNG sensor accuracy | 17; 99; 108 |
| Parts and cost; where to buy; cost scope and break-even | 18; 65; 114 |
| Traceability | 20 |
| Risks and product limits | 22 |
| PoC plan; schedule; work breakdown; 2027 holidays | 19; 21; 42–43; 115 |
| Impact numbers; model numbers; background numbers; how J* is calculated | 23; 44; 93; 113 |
| Signal list; one control cycle | 37; 36 |
| Verification and validation, with the user's reply of 20 December; test plan and procedures | 11; 41, 51–53 |
| Failure analysis; M4/M5 circuit and thermal | 54; 55 |
| Composition and ratio control | 70–72 |
| Broken analog wire; outputs in FAULT mode | 103–104; 105 |
| DAC calibration; computing schedule of both boards | 106; 107 |
| Measurement noise; the 17; SOC method | 73–74; 75; 76–77 |
| Pairing and layers; region switching | 78–79, 100; 80–81, 101 |
| PI tuning; LNG temperature response | 85; 86–87 |
| Model checks; public plant data | 88–90; 91–92 |
| References | 62–64 |
