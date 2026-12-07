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
