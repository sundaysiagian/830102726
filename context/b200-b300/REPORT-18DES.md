# Report, 18 Dec 2026: B200–B300 deck for the SOC test bench

## What was made
- **Deck (goes out tonight):** `submissions/b200-b300-slides-18des.pptx`, 32 slides in the 17 Dec look (B100 recap 4,
  why a test bench, research vs product, B200 need + spec register over 4 slides, B300 level 0, architecture selection,
  level 1, controller decomposition, state diagram, boards and converters, signals and pins, power/size/mass/enclosure,
  BOM, reduced model and interface, HSE/economics/manufacturability, test plan, traceability, Gantt, estimated impact,
  limits/risks/examiner questions, next steps, 3 backup slides). Generator: `context/b200-b300/deck18/gen.py`.
  Every slide rendered and inspected; `validate.py` passes.
- **Working files** (all generated from `hardware/build/data.py`): `hardware/spesifikasi.md` + `.csv` (S01–S41, TA | Ideal,
  test method, source or [ASUMSI], B100 origin; estimated impact at the end), `hardware/pemilihan.md` (5 architectures with
  weights = share of spec rows, then boards and converters), `hardware/desain.md` (+ `hardware/fig/*.png` exported from the
  deck), `hardware/rencana-uji.md` (verification separate from validation), `hardware/traceability.md` (P→O→N→F→spec→design→test).
- Brief committed as `context/decisions-2026-12-18-testbench.md`; entries in `context/decisions.md` and CONTEXT §15.

## Decisions GOY must confirm
1. **Title:** first candidate of §16, *Sistem kendali untuk operasi optimal pada kilang LNG berjenjang dengan fluida campuran*
   (slide 1). The test-bench title is the alternative.
2. **Boards:** architecture A3 (two boards, real analog + RS-485; 4,22 vs PLC 4,00 which fails the cash cap). Plant board
   Raspberry Pi 3B (4,15); the small Pi scored 4,05 on guessed data: **which model is it?** Controller ESP32-DevKitC V4 (4,55).
   Jetson stays off the bench as the v10 cross-check (7–25 W). External 16-bit ADC and 12-bit DAC because the ESP32 ADC
   (±60 mV after calibration, ≈ 2,6 %) fails S09.
3. **Signal type:** 0–3,0 V inside the 3,3 V system (headroom for +10 % bias); 4–20 mA as stretch. 4 analog measurements
   (T_LNG, SR superheat, PR discharge pressure, LR motor power) + 2 analog commands; the rest over RS-485.
4. **Loop split:** pressure loops pc1–pc3 run on the plant board as part of the field; the controller closes the 5 temperature
   loops at 100 ms and the SOC/ratio layer at 1 s.
5. **Spec targets marked [ASUMSI]:** S02 TA 20 USD/h, S03 ±20 %, S04 10 ms, S12 ≥ 2, S14 0,1 %, S15 TA 10 %, S16 1,2×,
   S20, S21 TA 0,5 %, S24–S25 ideal, S27 TA 100–103 % (−3 % has no valid reference in v10), S29 95 %/99 %, S34 TA ±5,
   S35, S37–S40, and all BOM prices except PCB [22] and ESP32 [23]. Pi 3B power 2,5/5,0 W is an assumption to measure in B400.
6. **Schedule:** EL4091 W1 = 18 Jan 2027, B400 at W8 and B500 at W16 are assumptions.

## Partial or open
- Pak Risvan's validation is shown as "menunggu konfirmasi" only (slides 24, 29).
- Datasheet hosts are blocked from the container; figures for ADS1115, MCP4728, ESP32 and Pi 3B were read through web fetch
  of the vendor pages and are cited, but the PDFs are not in `papers/`.
- No speaker notes or Bahasa talk script yet. The B200/B300 Word documents are not started (out of scope today).
- `tools/verify.py` (website check) shows errors: 0; the site was not touched.
