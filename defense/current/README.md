# Start here: current state for the seminar of 4 January 2027

State on 30 December 2026. This folder holds the latest material. If another file in the repository disagrees with it, this folder wins, except that the signed documents B200 rev 003 and B300 rev 002 stay as they are.

## The project in brief

TA2627.01.038, LNG Control, ITB Electrical Engineering capstone, by Bennaya Jonathan (control, hardware, controller software) and Gregorius Yoga (process model, plant model on the board). The seminar covers B200 (specifications) and B300 (design).

- **Plant studied:** the three refrigeration cycles (precooling PR, liquefaction LR, subcooling SR) of the Hammerfest LNG plant (Snøhvit), a mixed fluid cascade.
- **Order of the talk:** B100 (slides 2–6), then B200 (7–11), then B300 (12–22), then the closing (23–24). Nothing from a later document appears in an earlier part.
- **B100 problem (slide 2):** when plant conditions change (feed gas, seawater temperature, power limit), the refrigeration operation moves away from the economic optimum, and existing MFC control studies keep the refrigerant composition fixed. No control method is named here. SOC first appears on slide 6 as the result of comparing three methods.
- **B200 question (slide 7):** how much does an imperfect controller (noise, delay, sensor failure) affect SOC performance? Cause 1 is the changing conditions, answered in B100 by SOC. Cause 2 is the imperfect controller, not yet tested on physical hardware.
- **Control method:** self-optimizing control. A matrix H combines 17 measurements into the variables c = Hy, which are held at setpoints. Five PI loops below it hold superheat and the LNG temperature.
- **Product:** a hardware-in-the-loop test bench. A Jetson Orin Nano runs the plant model, an ESP32 runs the controller, and selected signals cross a real 0–3.0 V analog link where faults can be injected. It works offline and is not connected to a plant.
- **B100 to B200 (slide 7):** in B100 SOC is chosen; in B200 and B300 SOC is the system under test.
- **The talk slides are short on purpose.** They carry the point only; the numbers and reasons behind them are in the appendix, mainly slides 114–122.

## Settled, not open for redesign

- The problem as in the signed B100, with the two causes as the bridge to B200.
- 17 measurements in c = Hy: the team's engineering choice, supported by a loss calculation (slide 73).
- SOC with PI loops, two embedded boards, and the signed documents.

## Status of the evidence

- **Nothing has been measured on the project's hardware.** Prototype (B400) and verification (B500) come after the seminar.
- Plant numbers are results of the team's own steady-state or dynamic simulation. Channel error, latency, power and temperature are design calculations from datasheets.
- Operating data from the plant is not available, so the model is compared with published cases (slides 86–88), not calibrated on field data.
- On the slides, "keputusan perancangan" or "nilai rancangan" marks a value set by the team. "Usulan B400" marks a proposal for the prototype stage; it does not change the signed B300.

## Files in this folder

| File | What it is |
|---|---|
| `slides.md` | text of all 122 slides; use these slide numbers |
| `TA262701038_D-Day.pdf` | the same deck as PDF (122 pages, page = slide number), including the highlighted journal pages |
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
| Problem; 5W1H | 2; 3 |
| Needs and objective; stakeholders | 4; 116 |
| Constraints | 5; 114 |
| B100 to B200; two causes | 7, 66–67 |
| Choice of control method; scoring; other methods; setpoint table | 6; 115; 80–82; 100 |
| Control structure | 8 |
| Must-pass specifications; all 45; reasons; half and double the target | 10; 26–31; 46–48; 108–110 |
| Architecture choice; HIL rigs elsewhere | 13; 93–96 |
| Modes of the bench | 15 |
| Board and converter choice; full scoring | 16; 117 |
| Error, latency, power, temperature; full budget; meaning in kelvin; LNG sensor accuracy | 17; 118; 97; 106 |
| Parts and cost; full parts list; where to buy; plant board price; cost scope and break-even | 18; 119; 63; 107; 112 |
| Traceability; full matrix | 20; 120 |
| Risks; full list | 22; 121 |
| Schedule; per task; work breakdown; 2027 holidays | 21; 122; 40–41; 113 |
| Impact numbers; model numbers; background numbers; how J* is calculated | 23; 42; 91; 111 |
| Signal list; one control cycle | 35; 34 |
| Verification and validation, with the user's reply of 20 December; test plan and procedures | 11; 39, 49–51 |
| Failure analysis; M4/M5 circuit and thermal | 52; 53 |
| Composition and ratio control | 68–70 |
| Broken analog wire; outputs in FAULT mode | 101–102; 103 |
| DAC calibration; computing schedule of both boards | 104; 105 |
| Measurement noise; the 17; SOC method | 71–72; 73; 74–75 |
| Pairing and layers; region switching | 76–77, 98; 78–79, 99 |
| PI tuning; LNG temperature response | 83; 84–85 |
| Model checks; public plant data | 86–88; 89–90 |
| References | 60–62 |
