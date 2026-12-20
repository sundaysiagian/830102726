# Council transcript, 19 Dec. 2026: plan viability (draft 24 → 25)

FRAMED QUESTION FOR THE COUNCIL

Is the B200–B300 plan (ITB EE capstone TA2627.01.038) actually viable for TWO electrical-engineering undergraduates
based in Bandung (ITB) with Jakarta within reach? They have 32 weeks (EL4090 + EL4091, Jan.–Jun. 2027, including Monev
deadlines at W7 and W14 and the semester break), and a cash cap of Rp1.500.000. The owner insists that every
part be buyable in Indonesia without importing: no rare TI or Microchip parts that only DigiKey, LCSC or element14
stock. Each part needs a real shop link, and "Jaya Plaza" (the Bandung electronics market) is the fallback.

THE PRODUCT: a hardware-in-the-loop (HIL) test rig for self-optimizing control (SOC) of the Hammerfest LNG plant.
- M2 "board kilang" (plant board): an NVIDIA Jetson Orin Nano Super Dev Kit (team-owned) runs a fixed-step dynamic
  model of the plant reduced from their CasADi/IPOPT v10 model. Δt is 10 ms. The board's compute time must be
  ≤ 10 % of Δt, and this is unverified; the PoC is planned for Jan. 2027. Fallback: a Raspberry Pi 3B, or a 20 ms Δt.
- M4 signal chain: 4 analog plant measurements through a 12-bit DAC, an op-amp buffer, 1 m of twisted pair, an RC
  filter, and a 16-bit ADS1115 ADC. 2 analog commands come back the same way. An RS-485 link carries 27 further
  signals at 10 Hz.
- M3 "board pengendali" (controller): an ESP32-DevKitC (team-owned) runs c = Hy, 5 PI loops, selectors and the
  FF-1/2/3 ratio controls, with a 100 ms scan.
- M5 fault-injection panel: open-wire switches, a ±5 % bias rotary, noise and stuck-valve switches.
- M6 power: 19 V for the Jetson, 5 V for the ESP32. M1 is an ABS enclosure of 250×190×80 mm with OLEDs, LEDs and
  buttons.
- The spec register has 45 specs: S01–S36 hardware, S37–S45 plant model. There are 2 custom PCBs (JLCPCB).
- WBS work is split between B (controls, HW, firmware) and Y (process model, plant board software).

THE BOM CHECK, done today against Indonesian shops (summary of /tmp/agents/bom-links.md):
- MCP4728 4-channel DAC: NO Indonesian shop. MCP4725 single-channel modules are common, at Rp21.000 on Tokopedia,
  with only 2 I2C addresses per bus. The Jetson has 2 I2C buses and the ESP32 has 2 I2C controllers.
- MCP6002 rail-to-rail op-amp: no Indonesian shop listing. LM358 is NOT acceptable at 3,3 V. LMV358 or MCP6002 may
  be at Jaya Plaza.
- MAX3485 RS-485 module: available, but at Rp75.000–93.000, against Rp15.000 in the BOM.
- ABS box 250×190×80: that size isn't listed (the largest found is 200×120×75). Jaya Plaza or a junction box.
- ADS1115 (TI) modules: widely stocked locally at Rp25.000. OLED, ESP32 spare, microSD, the 24 MHz logic analyzer
  (Rp105.000), GX16 connectors and the DC jack are all available, with links.
- Budget: the BOM gives Rp1.453.500 including 10 % contingency, but real prices push it to ≈ Rp1,70 juta, over the
  cap. Suggested cuts: borrow the lab's logic analyzer, defer the spare ESP32, use a cheaper RS-485 module.

STAKES: the supervisors sign B200/B300 on 20 Dec 2026. If the plan can't be built by two undergrads with local parts
and the cash, the capstone fails at B400/B500 (prototype and tests). The owner wants an honest verdict, and the
specific changes to make: part swaps, scope cuts, and schedule risks.

A longer excerpt of the plan slides (draft 24 text, slides 24–39: component selection, budgets, enclosure, BOM, WBS,
Gantt, risks, impact) is in /tmp/agents/plan-excerpt.txt. Read it if you need detail (it's about 30 kB).

## Advisor responses (anonymised; map below)
**Response A:**
The hardware can be built. The schedule and the plant model are what could sink it. The parts are cheap modules,
and the danger sits on the critical path. What to do Monday morning (L2):
(1) Y runs the S01 timing test on the Jetson with the reduced fixed-step model. Reducing the CasADi/IPOPT steady-state
model to a 10 ms fixed-step dynamic model is the real unknown, not the PoC. If there's no timed step function by
the end of L3, switch to Δt = 20 ms the same day. The Pi 3B fallback is a trap.
(2) B builds the whole signal chain on stripboard with off-the-shelf modules: MCP4725 (Rp21.000), ADS1115 (Rp25.000),
and a MAX485 TTL module (≈Rp10–15k), not the Rp75k MAX3485 board.
Swaps:
- 4×MCP4725 on the Jetson, 2 per I2C bus. The 2 commands use the ESP32's built-in DAC (8-bit); if a spec demands
  12-bit, use MCP4725s on the ESP32's second controller.
- Op-amp: power an LM358 from 5 V so a 0–3,0 V buffer works; LMV358 from Jaya Plaza is better if they have it.
- Box: a junction box, or laser-cut acrylic in Bandung.
Cuts:
- Take the custom PCBs off the critical path: the stripboard build is the B400 prototype, and JLCPCB is an optional
  upgrade after W7.
- Borrow the lab's logic analyzer and drop the spare ESP32.
- 45 specs tested in W7–W11 with Idulfitri in W8 is not credible: pick about 15 must-pass specs and mark the rest
  "if time".
Rule: if the first closed loop isn't running by W2, stop adding features.

**Response B:**
Reading this cold: what does the rig prove to someone who has never seen the plant model? A grader sees two dev
boards, wires and a box, and nothing says which result shows it works: a plot of the CV under a fault, a loss number,
a pass/fail?
The hardest item is marked "unverified" (1 ms on the Jetson), and it's tested after signing. Run a crude timing test
this week, or say plainly that 20 ms on a Pi is acceptable.
The parts problems are self-inflicted. The ESP32 has two 8-bit DACs, and PWM + RC is possible. Do you need a separate
DAC chip at 10 Hz? RS-485 over 1 m inside one box looks like ceremony; use UART unless industrial realism is graded.
45 specs and 2 PCBs in 32 weeks looks like someone who hasn't built hardware yet. Cut to about 20 specs and use one
PCB or perfboard. It can be done, but only cut down to about half.

**Response C:**
The parts list is not the fatal flaw. The plant model is.
(1) v10 is steady-state EO. A fixed-step dynamic model with holdups, valve dynamics and stable integration is a
research task, not a reduction. Y gets 3 weeks over the break. If it slips, the PoC, the PCB order and B400 all slip
together. The risk register treats it as a timing check (S01).
(2) Δt = 10 ms makes no physical sense: the time constants are minutes and the scan is 100 ms. Set Δt = 100 ms; then
the Pi or the ESP32 passes, and the S01/S30 conflict goes away.
(3) "No imports" contradicts JLCPCB (shipping, customs, 2–4 weeks with no float). Use one combined board, perfboard,
or a local fab.
(4) DAC: the ESP32's built-in 8-bit DAC for the 2 commands, and 2×MCP4725 per Jetson I2C bus.
(5) 45 specs plus 8 h endurance in W7–W12 with Idulfitri is unrealistic; cut to about 20.
(6) The plan says 32 weeks but the WBS covers 20.
(7) Already over the cap at today's prices; borrowing a logic analyzer is not a contingency.
Don't sign until the dynamic model has an owner, a method and an earlier deadline.

**Response D:**
Viable, and the squeeze hides a better product.
(1) Make "local parts only" a design rule and a selling point ("built from parts sold in Bandung for under
Rp1,5 juta"). That makes it a copyable teaching testbed for process-control HIL in Indonesia.
(2) Use the MCP4725 limit for modularity: one DAC module per signal, swappable, which gives a cleaner open-wire test.
(3) Make the ESP32 controller plant-agnostic: c = Hy, PI and ratios loaded from a config table, so it becomes a
platform. Add it as a stretch spec.
(4) The compute-time PoC is a short paper in itself; log it carefully.
(5) The fault panel is a ready-made lab practical. Offer it to the EL lab coordinator, which may bring free lab
equipment, including the logic analyzer.

**Response E:**
The BOM argument misses the real problem. The product must show that c = Hy SOC with FF-1/2/3 keeps the MFC plant
near optimum under disturbances and a sensor fault; everything else serves that.
(1) The critical path is the reduced dynamic model. "≈ 2 weeks" to reduce a steady-state EO PR model of a
three-cycle cascade to a 10 ms fixed-step dynamic model is a thesis in itself. Spend the January PoC on this alone:
on a laptop first, then on the Jetson. Ignore the analog chain until the model runs.
(2) The 10 ms step is self-imposed. A 50–100 ms step removes S01 as a failure, removes the Jetson-or-Pi question, and
maybe the 19 V supply too.
(3) Right-size the analog chain: 2 measurements out and 1 command back, with MCP4725, ADS1115 and LMV358 from Jaya
Plaza. Run the 27 other signals over UART/USB and drop the RS-485 modules.
(4) The enclosure is off the critical path: a Jaya Plaza junction box with a printed panel.
Viable once rebuilt around the model; not as currently drawn, hardware first.

## Peer reviews (summary)
Map: A=Executor B=Outsider C=Contrarian D=Expansionist E=First Principles.
All 5 reviewers picked C as the strongest response, and all 5 named D's blind spot as the biggest (it adds scope while over budget and late, and ignores the model risk).

Points that only came up in peer review:
- Signing is 20 Dec, tomorrow. Split the changes into slide edits for now and later work.
- The ESP32's built-in 8-bit DAC was already rejected by the plan's own S08 check (13 mV, 0,43 % of range). A, B and C
  suggest a part that fails S08. Only the classic ESP32 has a DAC at all.
- After swapping to MCP4725/LMV358, the S07 error budget must be worked out again (different INL, offset and gain).
- The ADS1115 at 860 SPS is multiplexed. Conversions of about 1,2 ms each plus I2C use up the 1 ms budget on the Jetson; Linux
  jitter makes this worse. S01 can fail on I/O even with a fast model.
- Δt 50–100 ms would force a recheck of S37–S39 and of the S06 frame-age logic.
- Dropping RS-485 removes the "putus RS-485" fault scenario.
- The common ground between the 19 V and 5 V supplies must be designed.
- Visit Jaya Plaza for physical quotes rather than assuming stock is there.
- Check that tool access (soldering station, oscilloscope) and spare modules are covered.
- Check that the cuts still meet the Pedoman TA / Washington Accord "complex engineering problem" bar.
- After any cut, someone has to renumber the register and trace it again.

## Chairman's verdict
## Where the Council Agrees
- The parts list is not what could sink the project. The reduced dynamic plant model is. v10 is a steady-state EO model. Turning it into a stable fixed-step dynamic model with holdups and valve dynamics is research work, not a "≈ 2 weeks" reduction, and the PoC, PCB order and B400 all depend on it (A, C, E; all five reviewers ranked C strongest).
- 45 specs plus an 8 h endurance test in W7–W12, with Idulfitri in W8, is not credible. About 15–20 must-pass specs, with the rest marked "if time", is realistic.
- Local modules cover the hardware. Only the MCP4728 and the MCP6002 are import-only, and both have local substitutes.
- At today's prices the BOM is over the cap (≈ Rp1,70 juta) and has to be fixed before signing.

## Where the Council Clashes
- **Δt.** C and E: 10 ms has no physical basis, so go to 50–100 ms and S01 disappears. A: keep 10 ms and fall back to 20 ms by L3. It also affects S37–S39 and S06. This is a design decision, not a slide edit.
- **RS-485.** B and E: UART over 1 m is enough. That drops the "putus RS-485" fault scenario.
- **D** wanted to add a platform, a lab practical and a paper. Every reviewer rejected that as scope growth while the plan is over budget and late.

## Blind Spots the Council Caught
- A, B and C proposed the ESP32's internal 8-bit DAC, which the plan itself rejected under S08 (13 mV, 0,43 %). It stays rejected.
- Moving from MCP4728 to MCP4725 changes the S07 error budget. The MCP4725 uses VDD as its reference, so supply tolerance and drift become a gain-error line.
- ADS1115 multiplexing (≈ 1,2 ms per conversion plus I2C time) can break the 1 ms compute budget on the Jetson even with a fast model.
- JLCPCB is itself an import (shipping, customs, 2–4 weeks with no float).
- Any cut means renumbering the spec register and tracing it again.

## The Recommendation
**Sign, with these changes, which are safe to make in the deck today:**
1. **DAC:** replace 2× MCP4728 with **6× MCP4725 modules** (Akhishop, Rp21.000, total Rp126.000): 2 per Jetson I2C bus (pins 3/5 and 27/28, addresses 0x60/0x61) for the 4 measurements, and 2 on the ESP32 bus for the 2 commands. It stays 12-bit, so S08 still passes. Update the S07 budget table with MCP4725 datasheet values and a VDD-reference line, and keep the 11-point calibration.
2. **Op-amp:** "MCP6002 or LMV358 (rail-to-rail), Jaya Plaza". Explicitly not LM358. Rp50.000 unchanged.
3. **ADS1115 ×2:** Rp25.000 → Rp50.000 (Jogjarobotika link).
4. **RS-485:** MAX3485 at the verified price, 2 × Rp74.990 = Rp150.000. A cheaper 3,3 V auto-flow module is an option once its price is checked.
5. **OLED** Rp70.000, **microSD** Rp88.000; other lines unchanged (box Rp250.000, "Jaya Plaza / junction box").
6. **Logic analyzer:** borrowed from the lab (Rp0). **Spare ESP32:** deferred and bought from contingency only if a board fails (Rp0).

**New total:** subtotal ≈ Rp1.284.000 + 10 % contingency Rp128.400 = **Rp1.412.400**, leaving Rp87.600 under the cap. Buying the logic analyzer would exceed the cap, so the lab loan is required, not optional.

7. **Risk register:** add "dynamic model reduction slips" (P4, D5, owner Y; trigger: no timed step function by end of L3; action: Δt 20 ms the same day). Also add "JLCPCB delivery > 4 weeks" (action: stripboard prototype for B400, or one combined M4/M5 PCB) and "ADS1115 I/O breaks S01".
8. **Specs:** tag about 15–20 specs as must-pass for B400/B500 and label the rest "if time". Do not delete or renumber them yet.
9. **Schedule note:** a laptop-first model PoC in January, before any Jetson timing work.

**Needs a team decision (not tomorrow):** Δt 10 ms vs 50–100 ms; RS-485 vs UART; cutting specs for real; dropping one or both PCBs; reducing the analog chain to 2+1 signals.

## The One Thing to Do First
Before the signing, put the dynamic-model reduction on the slide as the critical-path risk, with Y named as owner, the end-of-L3 trigger, and the 20 ms fallback. This item, not the BOM, decides B400.
