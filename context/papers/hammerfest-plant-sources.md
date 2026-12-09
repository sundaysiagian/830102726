# Hammerfest / Snøhvit plant-side sources for the cold end (NG2, NG3)

Collected 7 Dec 2026 for equipment 4 (liquefaction SWHE). These are the plant-side
sources that exist **because Jensen (2003) Table E.5 stops at NG1B**: there is no plant
stream table for NG2 or NG3. Quotes below were checked at the source by us, not taken
from the research answers (`research/04-liquefaction-swhe/`).

## Bernocchi, A. et al. (2007). Simulating Snøhvit Compressors: Part One. LNG Industry, Autumn 2007, pp. 47-52.
Co-authored by Statoil ASA (operator), Linde (licensor), GE Oil & Gas (compressor OEM)
and SATE. The strongest plant-side source we have for the refrigerant compressors.
PDF: https://sate-italy.com/new/wp-content/uploads/2023/04/Paper_30_LNGInd_2007_Aut_SATE_copyright_paid.pdf

- "The main electrical consumers on the plant are the three refrigerant compressors
  supplied by GE Oil & Gas, these being the:" — "Precooling cycle, a 65 MW side stream
  compressor train"; "Liquefaction cycle, a 32 MW inline compressor train.";
  "Subcooling cycle, a 65 MW tandem casings compressor train (Table 1)."
- Table 1, **liquefaction train**: inlet volume flow **42 m3/s**; inlet nozzle diameter
  1400 mm; number of casings **1**; total number of impellers **6**; total polytropic
  head **170 kJ/kg**; driver rating **32 MWe**; speed 3300-3800 rpm (merged cell, all
  three trains).
- Checked at source 7 Dec 2026 (both quotes above).

**Why this matters.** The inlet volume flow is an independent plant datum for the LR
stream, from the machine itself rather than from a stream table. With the Table E.1
composition it fixes a mass flow once the suction state is chosen, so it cross-checks
both the Table E.5 LR flow and the LR low pressure. See HANDOFF section 11.

## Heiersted, R. S. (2002). Snøhvit LNG Project Concept Selection for Hammerfest LNG Plant. Gastech 2002, Statoil ASA.
Settles the structural question of whether the subcooling refrigerant is cooled inside
the liquefaction exchanger.

- "The sub-cooling cycle is compressed in compressor C3, cooled in sea water coolers
  CW3A and CW3B, further cooled in heat exchangers E1A, E1B, E2 and E3, expanded in
  liquid turbine X1 and used as refrigerant in subcooler E3."
  (E1A/E1B = NG1A/NG1B, E2 = NG2, E3 = NG3.)
- So **SR is cooled inside NG2** before it is expanded into NG3. Independently corroborated
  by Jensen & Skogestad (2006) Figure 2(c) "NG2", which plots four curves: NG, LIQ, SUB,
  LIQcold.
- Quoted via the research answers; the accessible copy is a transcription, not the
  original Statoil file, so treat the wording as reported rather than verified by us.

## Mosbergvik, O. A. (2007). Statoil to begin Snøhvit LNG operations by yearend 2007. Oil & Gas Journal 105(14).
Already used in the precooler document for the plate-fin quote. Further cold-end content:

- "It consists of three cooling stages, each with its own composition of refrigerants:
  Precooling to -50° C. Liquefaction to -80° C. at 60 bar. Subcooling to -155° C., also
  at 60 bar."
- "Both the SWHE units have a diameter of almost 5 m." ... "The liquefaction heat
  exchanger is somewhat smaller, standing 22 m high." (subcooling unit 27 m high)
- "The power requirement of the three-cycle compressors for LNG production of 4.3 million
  tpy is 127 000 kw".
- Scope: plant design description, rounded to 5-10 K. Not an instrument measurement.

## Other cold-end numbers seen, not yet needed
- Steensen, A. J. (2008), Teknisk Ukeblad: liquefaction stage "ned til minus 90 °C";
  LNG leaving at -155 °C. Industry reporting, no equipment tag.
- Havtil (2023/2024) investigation report: SR circuit 53 % methane, 35 % ethane, 11 %
  nitrogen; 43 barg and -151 °C at the leak point; two-stage SR recompression; tags
  25-HX-101 (SR recondensed against the liquefaction circuit), 25-HX-102, 25-VD-114.
  Already cited in the precooler document for the SR composition.
- St.prp. nr. 35 (2001-2002): 152 MW total for the three refrigeration compressors
  (early PDO basis, vs 127 MW in OGJ 2007).
- Schier, M. (2014), Linde Engineering presentation: "2 units for Snøhvit LNG"
  (spool-wound exchangers); Fabricom cold box 3 100 tons (whole module, not NG2).

## What is still NOT FOUND for NG2
Heat-transfer area or UA; minimum temperature approach; shell/core count; measured NG2
pressure drop or outlet pressure; plant LR mass or molar circulation flow; actual LIQ
compressor shaft power at design load. Both research answers agree on these gaps.

## Verified 9 Dec 2026 (precooler decisive limits; answers in research/02-ng-precooler/*-2026-12-09*.tex)

**Jensen (2003), NTNU thesis** — https://skoge.folk.ntnu.no/diplom/diplom03/jensen/1_Rapporten/Rapporten.pdf (opened)
- §2.2, p.7: "føres gassen gjennom NG1A og inn på en kolonne hvor tyngre hydrokarboner tas ut i væskefasen"; NG enters "med trykk og temperatur på omlag 62 bar og 12 °C". -> equipment 1 outlet / precooler inlet 62 bar, 12 C: **Terkonfirmasi**.
- §3.2, pp.11-12: "Separasjonskolonnen mellom NG1A og NG1B er fjernet." (in his simplified model; confirms the column sits between NG1A and NG1B).
- §3.3.4, p.15 (constraint list): "Temperatur på naturgass etter NG1A og NG1B." / "Må få lav nok temperatur slik at tyngre komponenter kondenserer." No number. -> C1 direction (upper bound on T1) **sourced**; the value is not.
- §4.6.1, p.23: "fra temperaturen etter varmeveksling med sjøvann (omlag 12 °C) til omtrent -21 °C"; §4.6.2, p.24: "...ned i temperatur til omlag -53 °C". -> -21 C is the NG1A outlet target (same as Table E.5), not a stated limit: C1 value **Sebagian**.
- §4.1-4.2, pp.17-18: "Kompressorene ble beregnet som adiabatiske med en konstant adiabatisk virkningsgrad." / "Det brukes en virkningsgrad på 75 %." (MATLAB model, `d.eff = [0.75, 0.75]`). Jensen's modelling value, not Statoil data; J&S 2006 use 90 % isentropic.
- No minimum delta-T / pinch value in the text (App. I only discusses the cost trade-off).
- Figure 2.5 exchanger labels ("Plate-finne v.v.", "Spiral v.v.") are in the image, not in the extracted text: not confirmed by this fetch. Plate-fin precooling is confirmed by Mosbergvik (2007, OGJ) above.

**Brighenti, Bernocchi, Martini, Duffy, Eierle, Stockmann, Samnøy, Skofteland (2007)**, "Simulating Snøhvit Compressors: Part One", LNG Industry, Autumn 2007 (opened, Table 1, columns Precooling | Liquefaction | Subcooling):
"Inlet volume flow (m3/s) 36 42 42"; "Number of casings 1 1 2"; "Total number of impellers 4 6 13"; "Total polytropic head (kJ/kg) 135 170 320"; "Driver rating (MWe) 65 32 65"; "Normal operating speed 3300 - 3800 rpm"; text: "Precooling cycle, a 65 MW side stream compressor train". No pressures, efficiency or discharge temperature. -> PR train checks: **Terkonfirmasi**.

**Linde Engineering (2019)**, "Aluminium plate-fin heat exchangers", brochure 41283_LCS_0819 (opened): "...temperature differences of less than 1 K" (p.3); "...enabling low-temperature differences down to 1 K" (p.4); block-in-shell "Reduced temperature approach (less than 1 K)" (p.9); design pressure up to approx. 130 bar (p.10). Vendor capability, not a Hammerfest design value: supports that a 1 K approach is physically possible.

**ALPEMA Standard, 2024 addendum** — "A good guideline is 1 to 3 K depending upon the application. Minimum temperature approaches even lower than 1 K are possible..." **Snippet only** (Gemini 9 Dec); https://www.alpema.org/addendum.html returned no text. Not verified.

**IEAGHG / Costain (2019)**, Report 2019-07 (papers/ieaghg-2019-07-co2-capture-lng.pdf, per Gemini 9 Dec; not yet re-checked here): scrub column removes "heavy components such as benzene and aromatics that may freeze up in the downstream cryogenic exchangers" (LNG general, §5.1.4); MFC uses PFHE + CWHE; motor ratings "Three 65 MW" conflicts with Bernocchi (65/32/65 MWe).

## Verified 9 Dec 2026 (night), equipment 5 (NG3); answers in research/05-subcooling-swhe/

**Havtil (2024), investigation report 2023/809 (English), §4.1** — https://www.havtil.no/contentassets/dea5a0c400cd4167970b1a4371142307/2023_809-rapport-eng-gransking-equinor-hammerfest-lng-gasslekkasje_skjult-innhold.pdf (opened)
- p.9: "This is a closed circuit carrying a blend of 53% methane, 35% ethane and 11% nitrogen." Basis (mol or wt) not stated; §5.2 p.27 gives ethane 36 %.
- p.9: "The liquid cooling medium is held in the subcooling cycle refrigerant receiver (25-VD-114)" "under a pressure of about 3.1 barg and a temperature of -157°C." "It flows from there to the shell side of subcooler 25-HX-102, where the process stream (LNG) is subcooled."
- p.10: evaporated SR goes to "a two-stage recompression before being cooled with seawater"; "recondensed via heat exchange against one of the other cooling circuits (which liquefies the process stream) in 25-HX-101." -> **25-HX-101 = NG2, 25-HX-102 = NG3** (function, not the name). "15-HX-102" on p.10 is a typo for 25-HX-102.
- p.10: pressure reduced "to 3.1 barg, via either valve 25-PV-1282B or turbine 25-CT-101", the turbine drives a generator.
- p.11: leak point upstream of 25-CT-101: "about 43 barg and -151°C", liquid. Operating snapshot (May 2023).

**Jensen (2003) §3.1 p.10** (opened): "Gassen er en blanding av metan, etan og nitrogen (50, 40 og 10 vekt%)."; "Trykkavspenningen mellom de to trykknivåene (omlag 38 og 3 bar) skjer delvis i turbin og over en ventil." -> SR low pressure about 3 bar: **Terkonfirmasi** as Jensen's statement.

**NTNU TEP10 slides, "Rotating equipment Snøhvit LNG Main Power Supply"** — https://folk.ntnu.no/cadorao/courses/TEP10/files/Rotating%20equipment%20Sn%C3%B8hvit%20LNG%20Main%20Power%20Supply%20TEP10.pdf (opened), slide 25: LNG expansion turbine 25-CT-102, Ebara 10 TG153, "1.43 MW shaft power"; inlet 54.5 bara, -160.4 C, 531.2 t/h; outlet 1.2 bara, -163.9 C, 514.4 t/h liquid + 16.8 t/h vapour. No data for 25-CT-101 or the compressors in this file.

**Not verified (Gemini 9 Dec, source not found):** subcooling compressor 54.8 / 18.8 bara, 137 000 / 25 000 m3/h, SR turbine 852 kW, TEP10 schematic temperatures -77 / -83 / -158 C. Do not use until the TEP10 process file is found.
