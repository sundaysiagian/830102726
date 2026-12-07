# Jensen, J. B. (2003). Overordnet reguleringsstruktur for LNG anlegg. Hovedoppgave (MSc), NTNU, with Statoil.
PDF: https://skoge.folk.ntnu.no/diplom/diplom03/jensen/1_Rapporten/Rapporten.pdf (dated 10.06.2003; supervisor Skogestad).
Stream tables come from Statoil (supervisors H. Nordhus, I. L. Sperle, O. Jørstad). Checked 7 Dec 2026.

## What it says (precooling, Hammerfest design basis)
- Precooling refrigerant: "etan og propan (henholdsvis 65 og 35 vekt%)", p.10 §3.1; Table E.1 p.54 agrees.
  = 73.14 / 26.86 mol% (our conversion).
- PR compressed to 21 bar; let down after NG1A to 8,7 bar; the other part to 3,3 bar (p.10 §3.1).
- NG1A and NG1B are plate-fin exchangers (§4.6.1-4.6.2, p.23-24). Parallel parts merged into two units in the thesis model (§3.2).
- Separation column between NG1A and NG1B (removed in the thesis model, §3.2 p.12); heavier hydrocarbons removed after NG1A (§2.2.4 p.7).
- Table E.5 (kg/h, Tin -> Tout °C), no pressure column:
  NG1A(1) 969 466, -24 -> -9 (PR evaporating, MP); NG1A(2) 627 101, 12 -> -21 (NG); NG1A(3) 1 606 918, 12 -> -21;
  NG1A(4) 434 260, 12 -> -21; NG1A(5) 463 642, 12 -> -21;
  NG1B(1) 505 572, -55 -> -27 (PR evaporating, LP); NG1B(2) 613 706, -27 -> -53 (NG); NG1B(3) 551 308, -21 -> -53;
  NG1B(4) 434 260, -21 -> -53; NG1B(5) 463 642, -21 -> -53;
  SW1(1) 1 606 918, 76 -> 33; SW1(2) 4 000 000, 6 -> 16; SW2(1) 1 606 918, 33 -> 10; SW2(2) 26 000 000, 6 -> 12.
- Table E.4: NG1A volumes 14/7/7/5/5 m3, mass 90 t; NG1B 14/10/6/4/4 m3, mass 70 t. Volumes, not areas.

## Our checks (Peng-Robinson, equipment/02-ng-precooler/code)
- 65/35 wt% at 8.7 bar: bubble -27.2, dew -10.8 °C -> plant PR stream -24 -> -9 °C: enters two-phase, leaves ~2 K superheated.
- At 3.3 bar: bubble -56.2, dew -38.1 °C -> plant -55 -> -27 °C: leaves ~11 K superheated.
- So the plant data are consistent with PR thermodynamics; J&S's 10 K superheat fits LP, not MP.
- NG mass flow 174 kg/s = about 10x Jensen & Skogestad's 1 kmol/s (17.9 kg/s). NG loses 2.14 % of its mass in the column between NG1A and NG1B, and enters NG1B at -27 °C (not -21).
- Seawater: 6 °C in, 16 / 12 °C out in the refrigerant SW coolers.

## How we use it
- Plant-derived design basis for the NG precooler (stage temperatures, PR pressures and composition). J&S 2006 stays as the optimisation benchmark.
- Cross-check for the seawater cooler (6 °C seawater; outlets 12-16 °C).
