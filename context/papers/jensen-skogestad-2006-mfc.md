# Jensen, J. B. & Skogestad, S. (2006). Optimal operation of a mixed fluid cascade LNG plant. ESCAPE-16 / PSE-9, pp. 1569–1574.
PDF: papers/jensen-skogestad-2006-mfc-escape16.pdf (Type-3 fonts, text layer is garbage;
OCR text in papers/jensen-skogestad-2006-mfc-escape16.ocr.txt). **Base paper of our model.**

## What it says
- MFC process (Statoil Linde): three mixed-refrigerant cycles, PRE with two pressure
  levels (PRE1, PRE2), LIQ, SUB. Main exchangers NG1A, NG1B, NG2, NG3.
- gPROMS model, ~14 000 equations, SRK for NG and refrigerants, distributed heat
  exchangers with constant U, isentropic compressors at 90 % efficiency.
- Nominal: feed 61.5 bar, 11 °C, 1 kmol/s; 88.8 % C1, 5.7 % C2, 2.75 % C3, 2.75 % N2.
  Product 55.1 bar, −155 °C. Superheat 10 °C at compressor inlets. All SW coolers
  outlet 11 °C. Pressure drops 0.5 bar (SW coolers), 0.5 bar (hot side), 0.2 bar (cold side).
- **DOF:** a vapour-compression cycle has (#compressors + #valves + 1) MVs; the +1 is
  the active charge (needs a tank with variable holdup). MFC total **26 MVs**:
  5 compressor powers, 4 choke valves, 4 SW flows, 1 NG flow, 9 refrigerant
  compositions, 3 active charges.
- **Constraints:** superheat ≥ 10 °C, T_LNG ≤ −155 °C, 2 bar ≤ P ≤ 60 bar
  (NG temps after NG1A/NG1B and compressor outlet T not considered).
- **12 active constraints** at the optimum: 4 superheats = 10 °C, T_LNG = −155 °C,
  P_low = 2 bar in all 3 cycles, max cooling (T = 11 °C) in 4 SW coolers.
- 26 − 12 = 14; NG flow treated as a disturbance → **13 unconstrained DOF in
  optimisation**: 3 NG temperatures (after NG1A, NG1B, NG2), P_m in SUB,
  9 compositions. Compositions fixed in operation → **4 unconstrained DOF in operation**.
- Optimum: total shaft work **10.896 MW**; NG out of NG1A/NG1B/NG2 = 255.9 / 221.7 /
  196.1 K. Table 1 compressor powers: PRE 1.2565 + 2.644, LIQ 2.128, SUB 3.780 + 1.086 MW.
- N2 is in SUB only to satisfy the 2 bar minimum pressure. SUB pressure ratios are far
  from equal because the 1st-stage inlet is about −80 °C.
- Control structure: superheat by choke valves, P_low by active charge, SW at max,
  T_LNG by 1st SUB compressor stage. The 4 remaining DOF go to self-optimizing CVs;
  their choice is left as "future work" with a systematic procedure.

## How we use it
- Model structure, nominal data, constraints and DOF count (Mathematical model,
  Optimisation pages). Our 13-DOF CasADi model follows section 3.4.
- Our objective extends theirs (shaft work only) with fuel, CO2 and LNG value, and
  grid power = 0 (Risvan).

## Where our case differs
- Hammerfest System 25 has separators, ratio take-offs (refrigerant make-up from the
  gas), scrub column, NRU and expanders, which the paper leaves out. The paper itself
  notes real design has HP-side separators.
- SW temperature is a disturbance for us (4–18 °C), fixed at 11 °C in the paper.
