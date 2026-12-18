# Search prompts for the numbers WS6 could not settle (18 Dec 2026)

Each block is paste-ready for GPT, Gemini or another assistant with web browsing. Send each prompt to two assistants and
compare. Save each answer as `context/research/model-1812/<item>-<assistant>-<date>.tex`. No number enters the model until its
quote has been checked in the source itself (CONTEXT.md §12). The common header and rules are repeated in every block so
that each block can be pasted alone.

What each prompt decides (WS6.md has the numbers):

| Prompt | Item | Why it matters |
|---|---|---|
| P1 | Seawater intake temperature range at Melkøya (seasonal) | Sets the disturbance range 3/6/9 °C (DECISIONS-PENDING D1); J* moves about 200 USD/h per K |
| P2 | Function of the two PR flash drums with side exchangers; PR refrigeration supplied to other systems | A PR service load of about 132 t/h (Jensen 2003 Table E.5 imbalance) costs about 4 MW and brings the PR motor limit into the active set at warm seawater |
| P3 | Refrigerant make-up sources and tie-ins (C2/C3 from fractionation, N2), and the stream "from System 27" into the precooling cycle | Decides which refrigerant compositions are reachable (composition optimum about −163 USD/h needs a C2/C3 source) |
| P4 | SR (subcooling) compressor suction pressure and temperature, design SR circulation | Reconciles the SR flow (Statoil 464 t/h; compressor inlet volume 42 m3/s) with the SR low pressure (v10 2.13 bar a; Jensen 2003 "about 3 bar"; receiver 3.1 barg) |
| P5 | Whether the 2 × 65 + 32 MW motor ratings are shaft output or electrical input | Electrical reading raises J* by 34.7 USD/h (LR motor is an active constraint) |

---

## P1. Seawater temperature at the Hammerfest LNG intake

```
You are an independent research assistant for a final-year engineering project. Your job is to find and verify numbers from primary sources. You are not here to agree with us: a contradiction or a NOT FOUND is as useful to us as a confirmation.

First line of your answer: your model name and version, today's date, and whether web browsing was on.

STEP 0. Context.
The project repository is a PRIVATE GitHub repository, sundaysiagian/830102726. If you have access to it, read LESSONS.md and then CONTEXT.md in its root before anything else, then context/papers/README.md and context/papers/hammerfest-plant-sources.md, and note which numbers are already sourced so you do not repeat that work. If you cannot open it, say so in the header and work from this summary instead:
"Capstone study (ITB, Indonesia) on optimal operation and self-optimising control of Hammerfest LNG (Snøhvit, Melkøya island, Norway), System 25: the Statoil-Linde mixed fluid cascade with three refrigerant cycles (precooling PR, liquefaction LR, subcooling SR), all-electric drives, direct seawater cooling of every compressor cooler and condenser. Our steady-state model (Peng-Robinson, CasADi/IPOPT) treats seawater temperature as a disturbance. Already sourced: intake from about 80 m depth at about 5 °C (Oil & Gas Journal, Mosbergvik 2007); cooling water assumed 4 °C, 'a typical and close to constant year-round temperature at 50-100 m sea depth in the area' (Rian, Lie & Ertesvåg, ECOS 2006, p. 4); discharge about 8 °C above intake, 36 000 m3/h (Norwegian Ministry of Petroleum and Energy impact assessment, Barents Sea south-east, 'Andre miljøkonsekvenser', p. 31); Statoil stream data in Jensen (2003, NTNU MSc, Table E.5) show seawater 6 °C in. Claimed but not re-verified by us: thinkstep AG (Schuller et al. 2017, 'Greenhouse Gas Intensity of Natural Gas', for NGVA Europe), p. 51: 'Seawater (3-9°C) is used for cooling of the process'. We use 3/6/9 °C as min/nominal/max; an older document of ours used 4/7/11 °C without a source."
Use only public sources. Do not look for, request or reconstruct any restricted Statoil/Equinor drawing or internal document.

STEP 1. The task.
(a) Verify the thinkstep 2017 quote on p. 51 word for word (the PDF is mirrored at https://www.ceare.org/tallerenargas/2020/taller118.pdf and possibly on the NGVA Europe site); give the exact sentence and the page. (b) Find the seasonal range (minimum, mean, maximum, and if possible monthly values) of seawater temperature at the Melkøya cooling-water intake depth (about 80 m) or at 50-100 m depth off Hammerfest / Sørøya / Hammerfest fjord. (c) Find any design value used for the Hammerfest LNG seawater system (System 55, "sjøvannssystem"): design seawater inlet temperature, maximum outlet temperature, and the permit condition on discharge temperature. (d) If found, the design approach temperature of the seawater coolers (process outlet minus seawater inlet).

STEP 2. Search in at least four separate rounds, each with a different technique. Do not reuse the same query.
Round A, direct English: Hammerfest LNG / Melkøya seawater temperature, cooling water intake depth, design seawater temperature.
Round B, Norwegian: "sjøvannstemperatur Melkøya", "kjølevann inntak 80 meter", "utslippstillatelse Hammerfest LNG kjølevann temperatur", "konsekvensutredning Snøhvit LNG kjølevann", Miljødirektoratet / SFT permits, Equinor annual reports to Miljødirektoratet (årsrapport), Havtil / Petroleumstilsynet documents, Stortinget (St.prp. nr. 35 (2001-2002) PUD Snøhvit).
Round C, oceanographic data: Norwegian Institute of Marine Research (Havforskningsinstituttet) fixed hydrographic stations (e.g. Ingøy, Fugløykalven), NorKyst800 / Copernicus Marine reanalysis at 80 m near 70.68 N 23.6 E; give the temperatures at 50-100 m by month.
Round D, academic and industry: NTNU theses on Snøhvit (Skogestad, Gundersen, Ertesvåg groups), Linde publications on the MFC process at Hammerfest, Gastech / LNG conference papers, Oil & Gas Journal, LNG Journal. Follow citations backward and forward.
After each round, write what you found and what is still missing, then change your terms. If a round finds the answer, still run the others to cross-check it.

STEP 3. Verify every number in the source itself (not a snippet or another AI's answer). For each: exact sentence as written (original language plus English translation), author, year, title, publisher, page/table, URL or DOI, scope (Hammerfest specific / regional / generic), type (measured / design / model).

STEP 4. Rules. Never estimate or interpolate a value and present it as found; write NOT FOUND. Never cite a source you did not open ("cited in X, not seen"). Treat our numbers as claims to check. No preferred answer.

STEP 5. Output: one complete LaTeX file in ONE code block, compilable with pdflatex, packages only inputenc (utf8), fontenc (T1), lmodern, geometry, booktabs, longtable, array, hyperref, xurl; escape % & _ # $; URLs in \url{}. Sections: 1 Header (model name and version, date, browsing, task); 2 Results longtable (Quantity | Value | Exact quote | English translation | Citation with page | URL | Scope | Type | Confidence and why), one row per value per source; 3 Contradictions with our numbers; 4 NOT FOUND with the queries tried; 5 Search log, every query word for word per round; 6 Every source opened; 7 Other observations, separated from the results.
```

---

## P2. The two PR flash drums with side exchangers, and PR refrigeration to other systems

```
You are an independent research assistant for a final-year engineering project. Your job is to find and verify facts from primary sources. You are not here to agree with us: a contradiction or a NOT FOUND is as useful to us as a confirmation.

First line of your answer: your model name and version, today's date, and whether web browsing was on.

STEP 0. Context.
The project repository is a PRIVATE GitHub repository, sundaysiagian/830102726. If you have access, read LESSONS.md and CONTEXT.md in its root first (CONTEXT.md §6, §7 and §9 matter here), then context/research/2026-12-16-hammerfest-assumptions.md and context/model-1812/WS6.md. If you cannot open it, say so in the header and work from this summary:
"Capstone study on Hammerfest LNG (Snøhvit), System 25, the Statoil-Linde mixed fluid cascade (MFC). The precooling cycle (PR, ethane/propane, 65/35 wt% in the Statoil design basis) condenses against seawater into an accumulator; the liquid is subcooled and let down through level-control valves to thermosiphon drums at two pressure levels (about 8.7 and 3.3 bar) on two plate-fin precoolers (one cooling natural gas, one cooling the liquefaction and subcooling refrigerants). Our simplified process sketch also shows two PR 'flash drums with a side exchanger' between the accumulator and the level valves, and a thin PR line 'to systems 26/27' (System 26 = production of ethane, propane, LPG and condensate; System 27 = nitrogen removal). Statoil stream data (Jensen 2003, NTNU MSc, Table E.5, kg/h) show 1 606 918 kg/h PR liquid entering the first precooler but only 969 466 (MP level) + 505 572 (LP level) kg/h evaporating in the precoolers: about 132 t/h (8.2 %) is unaccounted for, 86 t/h at the MP temperature level and 46 t/h at the LP level. US 6,253,574 (Linde/Statoil) describes separator/storage vessels downstream of each expansion valve whose liquid and flash gas are fed together to the plate-fin exchangers (col. 5, l. 1-12)."
Use only public sources. Do not look for, request or reconstruct any restricted Statoil/Equinor drawing or internal document; if a search result is such a document, do not open or quote it.

STEP 1. The task.
(a) What is the function of flash drums with side exchangers in the precooling cycle of an MFC (or comparable mixed-refrigerant or propane precooling) plant: PR liquid subcooler / economiser, liquid-vapour distributor for plate-fin cores, refrigerant chiller (kettle) for another unit such as a scrub column or fractionation reflux condenser, or something else? Find descriptions specific to Hammerfest/Snøhvit first, then the Linde MFC literature, then general practice. (b) Does the Hammerfest precooling cycle supply refrigeration to other systems (scrub/NGL extraction column, fractionation in System 26, the nitrogen rejection unit, CO2 or other)? At which temperature/pressure level, and how much duty or refrigerant flow? (c) Any public flow sheet of the Hammerfest MFC precooling cycle (Linde Reports on Science and Technology, Gastech papers, AIChE Spring Meeting papers by Bauer, Förg, Stockmann, Heiersted, Fredheim).

STEP 2. Search in at least four separate rounds, each with a different technique. Do not reuse the same query.
Round A, direct English: "mixed fluid cascade" precooling flowsheet, "Snøhvit" precooling cycle drums, "precooling refrigerant" side exchanger economiser plate-fin.
Round B, patents: Linde AG and Statoil (Den norske stats oljeselskap) patents 1996-2010 on the MFC process and its precooling cycle (US 6,253,574 and its family, DE 197 16 415, WO 98/48227, later Linde MFC patents); Google Patents / Espacenet full text, figures and their descriptions.
Round C, Norwegian and conference sources: "forkjøling" "kjølekrets" "Snøhvit" "flashtank", NTNU theses (Jensen 2003, Jensen 2008 PhD, Fredheim, Marmolejo-Correa & Gundersen), Linde Technology magazine, Gastech 2002/2005/2008 papers, AIChE Spring Meeting 2006-2012 papers on Snøhvit.
Round D, industry practice: GPSA / Kidnay & Parrish level of description of precooling economisers and refrigerant chillers in LNG plants; Linde plate-fin brochure (block-in-shell, core-in-kettle), Chart / Fives on PFHE with separators.
After each round, write what you found and what is still missing, then change your terms.

STEP 3. Verify every statement in the source itself. For each: exact sentence (original language plus translation), author, year, title, publisher, page/figure/column-line, URL or DOI, scope (Hammerfest / MFC general / LNG general), type (description / design value / model).

STEP 4. Rules. Never present an inference as found; write NOT FOUND. Never cite a source you did not open. Treat our summary as claims to check. No preferred answer.

STEP 5. Output: one complete LaTeX file in ONE code block, compilable with pdflatex, packages only inputenc (utf8), fontenc (T1), lmodern, geometry, booktabs, longtable, array, hyperref, xurl; escape % & _ # $; URLs in \url{}. Sections: 1 Header; 2 Results longtable (Item | Finding | Exact quote | Translation | Citation with page/figure | URL | Scope | Type | Confidence and why); 3 Contradictions with our summary; 4 NOT FOUND with queries tried; 5 Search log per round, every query word for word; 6 Every source opened; 7 Other observations.
```

---

## P3. Refrigerant make-up sources and the stream "from System 27"

```
You are an independent research assistant for a final-year engineering project. Your job is to find and verify facts from primary sources. You are not here to agree with us: a contradiction or a NOT FOUND is as useful to us as a confirmation.

First line of your answer: your model name and version, today's date, and whether web browsing was on.

STEP 0. Context.
The project repository is a PRIVATE GitHub repository, sundaysiagian/830102726. If you have access, read LESSONS.md and CONTEXT.md in its root first (§9 and §14 matter here), then context/research/2026-12-16-hammerfest-assumptions.md (items A1-A4, A13) and context/model-1812/WS6.md. If you cannot open it, say so in the header and work from this summary:
"Capstone study on Hammerfest LNG (Snøhvit), System 25, the Statoil-Linde mixed fluid cascade: precooling refrigerant ethane/propane, liquefaction refrigerant mainly ethane with some methane and propane, subcooling refrigerant methane/ethane/nitrogen (Havtil 2024 investigation report: about 53 % methane, 35 % ethane, 11 % nitrogen). Our supervisor's process sketch shows three ratio-controlled make-up lines: natural gas into the liquefaction loop, liquefied natural gas into the subcooling loop, and a stream 'from System 27' into the precooling line; our supervisor says System 27 is nitrogen removal and its stream is the liquefied product without nitrogen. Public sources we hold: Equinor system list (reproduced by Bellona 2020, p. 18): System 26 'Produksjon av etan, propan, LPG og kondensatprodukter', System 27 'Gassbehandling'; Havtil 2020_1862 report p. 13: methane, ethane and propane column boilers 26-HA-101/102/104; Oil & Gas Journal 2007: an air separation unit was the first system commissioned; Linde: nitrogen (99.99 vol%) rejected from end-flash gas, NRU 53 000 Nm3/h; Siemens 2020: a 16 MW drive for N2 removal. Nothing public found on how the refrigerant loops are topped up."
Use only public sources. Do not look for, request or reconstruct any restricted Statoil/Equinor drawing or internal document.

STEP 1. The task.
(a) At Hammerfest LNG, where do the refrigerant make-up components come from: ethane and propane from the System 26 fractionation (or imported/trucked), nitrogen from the air separation unit or the NRU; is there refrigerant make-up storage (ethane, propane tanks or bullets)? (b) What is System 27 at Hammerfest LNG (nitrogen rejection, end-flash gas treatment, fuel gas, other), what streams leave it (LNG without N2, methane-rich gas, nitrogen vent), at what state (pressure, temperature, phase), and is any of them sent to the precooling refrigerant cycle? (c) In MFC or C3MR plants in general, how is mixed-refrigerant composition corrected in operation: component make-up from fractionation, vent of light ends, drain of heavy liquid; typical make-up and loss rates. (d) Typical nitrogen content of LNG after the Hammerfest NRU.

STEP 2. Search in at least four separate rounds, each with a different technique. Do not reuse the same query.
Round A, direct English: Hammerfest LNG refrigerant make-up ethane propane storage, Snøhvit nitrogen rejection unit end flash, "System 27" Hammerfest.
Round B, Norwegian: "kjølemedium påfylling etan propan Melkøya", "nitrogenfjerning Hammerfest LNG", "luftseparasjon Melkøya", "Snøhvit PUD St.prp. nr. 35", Equinor/Statoil konsekvensutredning Snøhvit LNG, Havtil/Petroleumstilsynet audit and investigation reports (tilsynsrapport, granskingsrapport), Miljødirektoratet emission permits (utslippstillatelse) and annual reports.
Round C, patents: Linde and Statoil patents on nitrogen rejection integrated with MFC (end-flash, NRU with LNG as heating medium), on refrigerant make-up in MFC plants; Air Products / Shell / Chiyoda patents on mixed-refrigerant make-up control.
Round D, academic and trade press: Linde Reports on Science and Technology, Linde Technology magazine, Gastech and LNG conference papers on Snøhvit (Heiersted 2002, Bauer 2012), Oil & Gas Journal, LNG Journal, Hydrocarbon Processing; NTNU theses.
After each round, write what you found and what is still missing, then change your terms.

STEP 3. Verify every statement in the source itself. For each: exact sentence (original language plus translation), author, year, title, publisher, page, URL or DOI, scope (Hammerfest / MFC general / LNG general), type.

STEP 4. Rules. Never present an inference as found; write NOT FOUND. Never cite a source you did not open. Treat our summary as claims to check. No preferred answer.

STEP 5. Output: one complete LaTeX file in ONE code block, compilable with pdflatex, packages only inputenc (utf8), fontenc (T1), lmodern, geometry, booktabs, longtable, array, hyperref, xurl; escape % & _ # $; URLs in \url{}. Sections: 1 Header; 2 Results longtable (Item | Finding | Exact quote | Translation | Citation with page | URL | Scope | Type | Confidence and why); 3 Contradictions with our summary; 4 NOT FOUND with queries tried; 5 Search log per round, every query word for word; 6 Every source opened; 7 Other observations.
```

---

## P4. SR compressor suction state and SR circulation

```
You are an independent research assistant for a final-year engineering project. Your job is to find and verify numbers from primary sources. You are not here to agree with us: a contradiction or a NOT FOUND is as useful to us as a confirmation.

First line of your answer: your model name and version, today's date, and whether web browsing was on.

STEP 0. Context.
The project repository is a PRIVATE GitHub repository, sundaysiagian/830102726. If you have access, read LESSONS.md and CONTEXT.md in its root first, then context/papers/hammerfest-plant-sources.md and context/model-1812/WS6.md (item 1). If you cannot open it, say so in the header and work from this summary:
"Capstone study on Hammerfest LNG (Snøhvit), System 25, Statoil-Linde mixed fluid cascade. Subcooling refrigerant (SR) cycle: two-stage intercooled compressor (one MCL 1406 and one BCL 1007 casing, GE Nuovo Pignone), 65 MW motor, discharge about 60 bar; SR cooled by seawater, precooled, cooled in the liquefaction SWHE (25-HX-101), subcooled in the subcooling SWHE (25-HX-102), let down via liquid turbine 25-CT-101 or valve 25-PV-1282B to receiver 25-VD-114 at about 3.1 barg and -157 °C, then evaporated in the shell of 25-HX-102 (Havtil 2024 investigation report 2023/809). Already sourced: SR circulation 463 642 kg/h in the Statoil stream table (Jensen 2003, NTNU MSc, Table E.5); SR compressor inlet volume flow 42 m3/s, 13 impellers, polytropic head 320 kJ/kg (Brighenti et al. 2007, LNG Industry, Table 1); Jensen 2003 text: SR let down between 'about 38 and 3 bar'. Our plant model gives 458 t/h at a suction of 2.13 bar a and -88 °C (43 m3/s); a separate single-exchanger model of ours needed 632 t/h at 3.08 bar a to fill 42 m3/s."
Use only public sources. Do not look for, request or reconstruct any restricted Statoil/Equinor drawing or internal document.

STEP 1. The task.
Find for the Hammerfest SR compressor: (a) design suction pressure and temperature of stage 1, (b) intermediate and discharge pressure, (c) design mass or molar flow of SR, (d) the shell-side pressure of the subcooling SWHE, (e) any second source for the inlet volume flow or the head; and for the liquid turbine 25-CT-101: design flow, inlet/outlet pressure, power.

STEP 2. Search in at least four separate rounds, each with a different technique. Do not reuse the same query.
Round A, direct English: "Snøhvit" subcooling compressor suction pressure, BCL 1007 MCL 1406 Snøhvit, "Simulating Snøhvit compressors" Part Two, SATE / GE Nuovo Pignone papers on the Snøhvit trains, Ebara cryodynamics Snøhvit liquid expander.
Round B, Norwegian: "underkjølingskrets" "kompressor" "sugetrykk" Hammerfest LNG, Havtil/Petroleumstilsynet reports, NTNU TEP10 course material "Rotating equipment Snøhvit LNG".
Round C, academic: NTNU theses and papers on the Snøhvit compressor dynamics (anti-surge, start-up), Turbomachinery Symposium proceedings (Texas A&M), ASME Turbo Expo papers on the Snøhvit trains; follow citations backward and forward from Brighenti et al. 2007.
Round D, trade press and vendor: GE Oil & Gas / Baker Hughes reference lists, Siemens Energy, LNG Industry, Hydrocarbon Processing, Oil & Gas Journal.
After each round, write what you found and what is still missing, then change your terms.

STEP 3. Verify every number in the source itself. For each: exact sentence (original language plus translation), author, year, title, publisher, page/table, URL or DOI, scope, type (measured / design / model).

STEP 4. Rules. Never estimate a value and present it as found; write NOT FOUND. Never cite a source you did not open. Treat our numbers as claims to check. No preferred answer.

STEP 5. Output: one complete LaTeX file in ONE code block, compilable with pdflatex, packages only inputenc (utf8), fontenc (T1), lmodern, geometry, booktabs, longtable, array, hyperref, xurl; escape % & _ # $; URLs in \url{}. Sections: 1 Header; 2 Results longtable (Quantity | Value | Exact quote | Translation | Citation with page | URL | Scope | Type | Confidence and why); 3 Contradictions with our numbers; 4 NOT FOUND with queries tried; 5 Search log per round, every query word for word; 6 Every source opened; 7 Other observations.
```

---

## P5. Motor ratings: shaft output or electrical input

```
You are an independent research assistant for a final-year engineering project. Your job is to find and verify facts from primary sources. You are not here to agree with us: a contradiction or a NOT FOUND is as useful to us as a confirmation.

First line of your answer: your model name and version, today's date, and whether web browsing was on.

STEP 0. Context.
The project repository is a PRIVATE GitHub repository, sundaysiagian/830102726. If you have access, read LESSONS.md (lesson 14) and CONTEXT.md in its root first, then context/model-1812/WS6.md (item 3). If you cannot open it, say so in the header and work from this summary:
"Capstone study on Hammerfest LNG (Snøhvit). The three refrigeration compressor trains are driven by Siemens high-speed synchronous motors with variable-speed (frequency converter) drives: precooling 65 MW, liquefaction 32 MW, subcooling 65 MW, plus a 16 MW drive for nitrogen removal. Sources we hold: Skiebe (Siemens Energy), Gas Processing & LNG, Mar/Apr 2020: 'synchronous motors with an output of 65 MW'; Brighenti et al. (2007), LNG Industry, Table 1: 'Driver rating (MWe) 65 32 65'; GE Energy press release 21 Sep 2004: 'Two of the trains have a rated power of 65 megawatts and the third, 32 megawatts'; IEC 60034-1 clause 5.5.3: the rated output of a motor is the mechanical power available at the shaft. Our model reads the ratings as shaft output (electrical limit = rating / 0.97)."
Use only public sources.

STEP 1. The task.
Find any public statement that says explicitly whether the Snøhvit/Hammerfest motor ratings (65/32/65 MW) are shaft output or electrical input, or that gives the motor efficiency, the converter rating (MVA) or the electrical input at rated load; and any statement of the actual operating shaft power of each train (design or measured).

STEP 2. Search in at least four separate rounds, each with a different technique. Do not reuse the same query.
Round A, direct English: Siemens Snøhvit 65 MW motor output, "Snøhvit" LCI converter MVA, Siemens Large Drives Melkøya reference.
Round B, German and Norwegian: "Snøhvit Synchronmotor 65 MW Leistung", Siemens Berlin Dynamowerk Snøhvit, "Melkøya elektromotor 65 MW", Teknisk Ukeblad, Statnett/Statoil power supply documents for Melkøya.
Round C, academic and conference: IEEE PCIC / IAS papers on the Snøhvit all-electric drives (e.g. "all-electric LNG", "variable speed drive" Snøhvit, Kleiner, Rao, Skiebe), Turbomachinery Symposium; NTNU TEP10 "Rotating equipment Snøhvit LNG Main Power Supply".
Round D, vendor and trade press: Siemens Energy reference sheets, GE Oil & Gas / Baker Hughes, Oil & Gas Journal ("Snøhvit compressors ready to go-finally"), Drives & Controls magazine.
After each round, write what you found and what is still missing, then change your terms.

STEP 3. Verify every statement in the source itself. For each: exact sentence (original language plus translation), author, year, title, publisher, page, URL or DOI, type (rating / design / measured).

STEP 4. Rules. Never present an inference as found; write NOT FOUND. Never cite a source you did not open. No preferred answer.

STEP 5. Output: one complete LaTeX file in ONE code block, compilable with pdflatex, packages only inputenc (utf8), fontenc (T1), lmodern, geometry, booktabs, longtable, array, hyperref, xurl; escape % & _ # $; URLs in \url{}. Sections: 1 Header; 2 Results longtable (Item | Finding | Exact quote | Translation | Citation with page | URL | Type | Confidence and why); 3 Contradictions with our summary; 4 NOT FOUND with queries tried; 5 Search log per round, every query word for word; 6 Every source opened; 7 Other observations.
```
