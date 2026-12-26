# 18 Dec 2026: the capstone product becomes an SOC test bench

This file records what Bennaya decided on 18 Dec 2026, after the 17 Dec B200–B300 presentation, and why. Read it together with `context/feedback/2026-12-17-presentasi-b200-b300-catatan.md` (the supervisors' notes, verbatim).

## 1. The decision in one paragraph

The capstone product is a **hardware test bench for self-optimizing control (SOC)**. Two embedded boards are wired together with real electrical signals:
- one board runs a reduced model of Hammerfest System 25 (the plant);
- the other board is the controller, running the SOC structure, including the three ratio controls FF-1/2/3.

The bench measures how much of the SOC saving survives once the structure runs on real controller hardware, with noise, resolution, delay and failed sensors. It reports that loss in USD/h against the optimum.

**One-sentence hook (as sent to Pak Risvan):** a test bench that shows how much an SOC design saves when it runs on a real controller, not only in simulation.

## 2. What the model and SOC work become

- The plant model (v10, Peng-Robinson, CasADi/IPOPT), the 12-step equipment work and the robust SOC (2 regions, 17 setpoints, H matrices, FF-1/2/3) are **not the capstone product**.
- They are the rigorous route that makes the chosen variables defensible. They are Pak Risvan's research side.
- In the product they are **inputs**:
  - the reduced plant model on board 1 is derived from v10;
  - the controller configuration (H, setpoints, region rules, ratio targets, tuning) is loaded into board 2 from a file;
  - J* = 18.219,95 USD/h is the reference for every loss.
- The model will be reviewed with Pak Risvan step by step later. It is not changed for the B200–B300 deliverable.
- Bennaya's position: the model must be defensible, not perfect. Do not simplify it harshly, and do not pick CVs by hand. The CVs on the controller are the ones the SOC selected.

## 3. Why this form: the 17 Dec supervisors' notes

| Note (line in the notes file) | How the bench answers it |
|---|---|
| #25 the TA must have real hardware, not software only | The product is a physical device: two boards, signal wiring, a fault panel and an enclosure |
| #26 the plant is modelled; the hardware is the controller | Board 1 is the modelled plant; board 2 is the controller |
| #32 an embedded device, not an ordinary computer, sends the plant data | The plant model runs on an embedded board. There is no laptop anywhere in the design (Bennaya, 18 Dec) |
| #31 simplify the plant model | Board 1 runs a reduced model derived from v10; the full model stays offline as the basis |
| #29 focus on building the control system, not on SOC; #28 the title says "sistem kendali" | The designed and tested object is the control-system device; SOC is the payload |
| #24, #27 device specs: accuracy, sampling rate, error, overshoot, size, weight, power, portable | The bench's specs are exactly these |
| #14–15 separate Pak Risvan's research (simulation) from the team's prototype | Model and SOC = research; the bench = prototype |
| #2–8 SP1 (economic loss) is not a spec; no price specs | Economic loss is a measured output and an estimated impact, not a spec |
| #9–13, #17–18 prototype-achievable targets; the number written is exactly what is tested; use ranges | TA column (tested on the bench) versus Ideal column |
| #20 one spec, one number, one row; #21–22 quantitative wording; clarify "sanggup 107,8 %" and who asks 110 % | Applied in the spec register |
| #30 seawater temperature is a disturbance | It is a disturbance scenario input |
| #1 B100 recap in at most 5 slides; #33 data on arrows, systems in boxes | Applied in the deck |

## 4. Why this form: the course rules

**Pedoman TA Capstone 2026** (`course/`, uploaded 18 Dec):
- §2 and §3.3.1 require hardware design: "at minimum not pure software executed on a PC, let alone a simulation with existing software".
- §3.3.1 lists unsuitable topics: hypothetical or research problems; a solution fixed 100 % from the start; a product that cannot be implemented and tested, "e.g. only producing a model for simulation"; a scope too large.
- §3.3.1 makes HSE, economics and manufacturability compulsory.
- **§5.4: a user can be a researcher (including S2/S3); "a researcher can be the user of a testbed or experiment platform".** Pak Risvan is that user.
- §3.3.5: specs must be traceable, unambiguous, measurable/verifiable, realistic and abstract (no implementation named).
- §3.3.6: alternatives must include architecture and main algorithm, not only component, processor or sensor choices. Decide with AHP or HOQ, from top level to bottom.
- §3.3.4 item 7: every need traces to a B200 spec, a B300 decision, the B400 implementation and the B500 test.
- Validation levels: problem, stakeholder/expert, prototype, field.

**PPA01 (introduction):**
- Slide 10: a topic must be a complete design problem with system integration, preferably hardware and software, and cover the 3 compulsory aspects.
- Slide 11: unsuitable topics, as above.
- Slides 28–29, common mistakes:
  - one solution only;
  - specs mixed with implementation;
  - an architecture copied without justification;
  - unclear interfaces;
  - testing only whether it "works".

**PPA02 (problem formulation):**
- The needs statement must not contain a solution.
- Use 5W1H and the constraint list.
- **Slide 25 is the precedent:** an industry sponsor investigates how a harsh environment affects commercial equipment. The project objective is to "design the experimental equipment and test procedures to determine the effects". The bench has the same shape: sponsor (Pak Risvan), unknown effect (real controller hardware on the SOC saving), product (test equipment plus procedures).

## 5. Problem, need and objective (solution-free wording)

- **Problem:** a control-structure designer (Pak Risvan) designs and scores SOC structures on an ideal computer. SOC loss theory includes measurement and implementation error, but in simulation its size is only assumed. Our own B200 assumed it as error levels E1/E2, with T_LNG at 0,4 K. Nobody measures how much of the predicted saving survives on real controller hardware.
- **Need:** a way to measure, before a structure goes to a plant control system, the economic loss of a given control structure when it runs on physical controller hardware with realistic signal faults.
- **Objective (PPA02 slide 25 wording):** design the test equipment and test procedures that quantify the loss caused by the controller hardware and its signal chain.

## 6. Level 0 architecture (solution-neutral)

One box, "SOC test bench".

**Inputs and how they go in:**

| Input | Content | How it goes in |
|---|---|---|
| SOC configuration | H matrix, setpoints, region and selector rules, ratio targets FF-1/2/3, tuning | A file, on an SD card or uploaded from a phone through the bench's own Wi-Fi page |
| Plant model data | Reduced System 25 model derived from v10 | A file, loaded the same way; changes rarely |
| Disturbance scenario | Seawater over its sourced range, feed flow, feed composition | Buttons and an OLED menu (presets), or listed in the config file for batch runs |
| Fault injection | Sensor bias, extra noise, signal cut, valve stuck | Physical toggle switches and a knob, live during a run |
| User commands | Start, stop, mode (auto, manual, backup) | Buttons |
| Power | — | — |

**Outputs and where they show:**

| Output | Content | Where it shows |
|---|---|---|
| Loss report | USD/h against the optimum | Summary on the OLED; full file (CSV/PDF) on the SD card |
| CV/MV time logs | For overshoot and settling | CSV on the SD card; live trends on the phone page |
| Limit events | Limit hits and region switches | OLED alert and the log |
| Measured signal error | Noise, resolution, delay per signal | In the report |
| Status display | Running, fault, mode | OLED and LEDs |

Level 1 splits the box into:
- the plant board;
- the signal chain (real wires: analog DAC→ADC, plus RS-485);
- the controller board;
- the fault panel;
- power.

The data goes on the arrows.

## 7. Why a reduced plant model on the board, not the full one

1. v10 is steady state (all mdot = 0): it gives the optimum, not the time response. The dynamics come from the loop models in `model/v10/results/dynamics.json`.
2. Each v10 point is a full nonlinear solve that takes seconds or more, and the pipeline takes about 10 min. The bench needs a plant step every 0,1–1 s, every time.
3. A solver that fails mid-run breaks the test.

**The compromise:** run v10 offline across the operating range and store the results as tables (costs, gains, region borders), then add the loop dynamics. The board reads the tables. The full model's accuracy is kept; only the solving is moved offline.

A spec must bound the reduced model's error against v10, and that bound must be smaller than the losses being measured. A stretch goal is to run v10 live at a slow rate on the Jetson, as a cross-check.

## 8. Why the model and the hardware can be developed independently

- The controller runs a fixed structure (PI loops, c = Hy, selectors, limits, ratio controls).
- What crosses from model to hardware is only parameters (H, setpoints, gains, limits, ratio targets), loaded as data.
- The model runs offline, so its complexity does not drive the board specs.
- The interface is the signal list. Each side can change freely while it holds. A new measured signal adds one row on both sides.

## 9. How real plants handle the data (for the defence)

- Field transmitters send 4–20 mA, HART or fieldbus signals to the I/O cards of the DCS controllers (e.g. ABB, Yokogawa, Emerson). The DCS runs the PID loops itself.
- Operator stations, the historian (e.g. PI) and advanced-control servers sit above it.

The bench mirrors this:

| Plant | Bench |
|---|---|
| Field and instruments | Plant board |
| DCS controller | Controller board |
| Screens and historian | OLED, phone page, logs |

Operator-training simulators and factory acceptance tests (FAT) use the same virtual-plant-against-real-controller principle. Instrument faults are simulated on the plant board; real conversion effects come from the wiring.

## 10. Hardware Bennaya owns

These are outside the budget and listed in the BOM at Rp0, marked "milik tim":
- ESP32-DevKitC V4 WROOM-32D (the B300 controller);
- Raspberry Pi 3 Model B (1 GB);
- a small Raspberry Pi board (model unknown; ask Bennaya);
- Jetson Orin Nano (about 8 GB).

The cash cap is Rp1,5 juta.

**Board choice must be derived from the specs, not picked first** (Bennaya, 18 Dec): a weighted matrix like B300's K-A/K-B/K-C, at architecture level first.
- **Architecture alternatives:**
  - software-in-the-loop on one computer;
  - one board doing plant and controller;
  - two boards with a real analog link;
  - a PLC;
  - a digital-only link.
- **Then the boards.**
- **Likely result:** Jetson or Pi 3B as the plant (Jetson if region switching or the full model is required), ESP32 as the controller. Jetson's draw is about 7–25 W.

## 11. Specs (examples to be derived and sourced; TA column = tested on the bench)

- Controller scan time 1 s (or 100 ms), jitter ≤ 5 ms.
- Analog channel error ≤ 0,5 % of span, ≥ 12-bit.
- Bench steady-state cost within ±1 % of CasADi for the same disturbance.
- Reduced model error against v10 below the measured losses.
- Region switch within ≤ 3 scans; CV overshoot ≤ 5 %.
- A new config runs in ≤ 5 min without reflashing; boots without a laptop in ≤ 60 s.
- Power ≤ 15 W; shoebox size; mass stated; parts ≤ Rp1,5 juta.

Realistic scope:
- about 4 channels go over real analog wires; the rest over RS-485, with impairments emulated;
- 0–3,3 V signals as baseline, 4–20 mA as a stretch goal.

## 12. What is given up compared with the earlier framing

- **The headline changes.** It moves from "SOC runs the LNG plant optimally" to "the bench measures how much SOC saving survives on real hardware". Hammerfest is the test case loaded into the bench.
- **Composition control becomes a supporting part.** It is no longer the book's main claim; it appears as three ratio loops in the configuration.
- **The 12-step sheets and the model go to background or an appendix.**
- **No full model live on the board; no absolute plant numbers; no plant connection; no certification.** About TRL 4, far below TRL 7.

## 13. What examiners will attack, and the answers

| Attack | Answer |
|---|---|
| "Add noise in software instead" | Specs only real hardware can show: ADC nonlinearity, timing jitter, ground offset, real wire faults. Software noise is a guess; the bench measures it |
| "Predetermined solution" | Compare architectures, not just boards (§3.3.6) |
| "Is the reduced model accurate?" | A spec on its error against v10 |
| "Did Pak Risvan really need this?" | His written answer (pending, section 14) is the problem validation |
| "SOC means state of charge?" | Spell out self-optimizing control on slide 1; no jargon before the need is clear |
| "Two dev boards is integration, not design" | Show the designed parts: analog front end, fault-injection board, wiring, enclosure |

## 14. Validation status

Bennaya sent Pak Risvan a WhatsApp message in the group on 18 Dec, 14:34–14:44 WIB. It contained:
- the reframing;
- the level 0 diagram;
- the inputs and outputs;
- the Pedoman §5.4 and PPA02 precedent.

It asked whether such a test bench would be useful to his work, "misalnya untuk menguji struktur kendali sebelum diterapkan ke DCS atau diajukan ke tim operator". His answer is the stakeholder/expert validation for B100–B200.

**Status: pending. Do not write or imply an answer until he replies.**

## 15. How the bench could be used without touching the plant

Always offline, and always labelled "concept only, not plant data":
- a logic test bench for control engineers;
- a "predict, then flip" operator workshop led by Pak Risvan;
- a teaching kit for ITB or NTNU;
- a desk demo.

Operators must never use it alone or for plant decisions. Pak Risvan's rule: the project must not be described as solving Equinor's problems.

## 16. Title

The current title, *Variabel Kendali untuk Operasi Optimal pada Kilang LNG Berjenjang dengan Fluida Campuran*, must change to "sistem kendali" (note #28). Candidates for Bennaya to choose:
- *Sistem Kendali untuk Operasi Optimal pada Kilang LNG Berjenjang dengan Fluida Campuran*;
- a title naming the test bench, e.g. *Test Bench Sistem Kendali Self-Optimizing untuk Kilang LNG Berjenjang dengan Fluida Campuran*.

## 17. Work split (18 Dec)

- **Today:** the B200–B300 PowerPoint only, built in Bennaya's own Claude account, which has the repo.
- **19 Dec:** supervisor review.
- **20 Dec:** submission.
- **Deferred until after 20 Dec, to be done with Pak Risvan step by step:**
  - 12-step runs for every smaller unit;
  - ratio controls and composition inside the plant optimisation;
  - plant cost as a sum of subsystem costs;
  - SOC under noise and back-off together.
- `PROMPT-MALAM-18DES.md` (written earlier on 18 Dec) is superseded by this plan.
