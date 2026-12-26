# WS6: open data items (SR flow, pr-aux1/2, motor basis, seawater range, make-up sources, System 27 stream)

Moves the 3 Oct goal by fixing the data the composition-free optimum and its active set rest on: which compositions
are reachable (make-up sources, System 27), which limits bind (motor basis, seawater range, PR service load), and one
SR flow for the cold end (one stream table, LESSONS rule 5).

Method. Each item: public sources first (files in `papers/` with page numbers, quotes checked in the file or on the
page; restricted Statoil material never sought), then a sensitivity on v10 started from the regime optimum
(`loops.start()`, J* 18,219.95 USD/h, 12 active constraints), Peng-Robinson (`choose('PR')`). Runs:

| Script | What | Results |
|---|---|---|
| `model/v10/ws6_sens.py` | base flows and suction volumes; SR flow fixed at 463.642 / 632.176 t/h; Tsw 9/10/13/15/17; motor ratings read as electrical; seven make-up directions at θ = 0.25 % | `model/v10/results/ws6/sens.json` |
| `model/v10/ws6_srscan.py` | SR flow held at 470 … 632 t/h by continuation | `model/v10/results/ws6/srscan.json` |
| `model/v10/ws6_praux.py` | first-order cost of the PR service load to Systems 26/27 | `model/v10/results/ws6/praux.json` |

Every case is a full plant re-optimisation (all 16 operating variables free except the one held). "Accepted" =
phases agree with the site flash, PR condensed at the condenser outlet (liquid or at its bubble point), power within
1 kW (`loops.good`). ΔJ is against J* = 18,219.95 USD/h. Active set of the base: Tng4+, sr.Ph+, four superheats,
NGPC-MP/NGPC-LP/LCHX/SCHX UA, lr.motor+, pr.cond−.

## 1. SR flow: 464 vs 632 t/h

**Finding.** The SR circulation of the Statoil design basis is **463.642 t/h** (Jensen 2003, NTNU MSc with Statoil,
Table E.5: NG1A(5) "463 642" kg/h, 12 → −21 °C and NG1B(5) 463 642 kg/h, −21 → −53 °C). v10 mode I gives
**457.90 t/h** (6,110.3 mol/s × 20.82 g/mol), 1.2 % below it, and the stream map (`equipment/00-plant-map/stream_map.md`
S49–S63, 127.19 kg/s) carries the same number: v10 and the stream map are one basis. 632 t/h is not a source value:
it is the stand-alone NG3 closure of equipment 5 (`equipment/05-subcooling-swhe/code/schx.py`, `design_closure`), which
imposed the SR compressor's 42 m3/s at a suction of 3.08 bar a and −81.9 °C (`results/s4.json`, nominal). At 3.08 bar the
suction gas is about 1.4 times denser than at v10's 2.13 bar, so the same volume carries 1.38 times the mass.

**Independent check (machine datum).** Bernocchi/Brighenti et al. (2007), "Simulating Snøhvit compressors", LNG
Industry, Autumn 2007, Table 1: "Inlet volume flow (m3/s) 36 42 42" (precooling, liquefaction, subcooling; checked at
source 7 and 9 Dec, `context/papers/hammerfest-plant-sources.md`). v10's suction volume flows (PR equation of state,
F·Z·R·T/P at the compressor inlet, `sens.json` base): SR **42.97 m3/s at 2.126 bar a, −88.2 °C (+2.3 %)**; PR LP casing
35.62 m3/s (−1.1 %); LR 46.08 m3/s (+9.7 %). So the v10 SR state satisfies both Statoil numbers at once (mass flow from
Table E.5 and inlet volume from the machine), which the 632 t/h closure does not (it would need about 59 m3/s at
v10's suction state). The Table E.5 mass and the 42 m3/s fit together only at a suction density of 3.07 kg/m3, i.e.
about 2.2–2.3 bar a at −88 °C, which is where v10 sits.

**Sensitivity (v10, SR mass flow held, rest re-optimised).**

| SR flow t/h | J* USD/h | ΔJ USD/h | SR P_low bar a | SR motor MWe | Active set change |
|---|---|---|---|---|---|
| 457.90 (free, optimum) | 18,219.95 | 0 | 2.126 | 53.64 | — |
| 463.642 (Table E.5) | 18,221.62 | +1.67 | 2.152 | 54.09 | none |
| 480 | 18,243.37 | +23.42 | 2.218 | 55.43 | none |
| 500 | 18,300.51 | +80.56 | 2.283 | 57.17 | none |
| 540 | 18,491.22 | +271.27 | 2.377 | 60.89 | + RPC-MP.UA |
| 580 | 18,759.65 | +539.70 | 2.435 | 64.85 | + LCHX.sr4 guard |
| 600 | 18,918.81 | +698.86 | 2.461 | 65.84 | − sr.Ph (57.57 bar), + RPC-MP.UA, RPC-LP.UA, LCHX.sr3 guard |
| 632.176 (equipment 5) | — | not solved | — | — | continuation stops between 600 and 632; the SR motor (limit 67.01 MWe) is 0.85 MWe from its limit at 600 t/h and rises about 0.05–0.1 MWe per t/h |

The Table E.5 flow costs 1.67 USD/h against the free optimum and leaves the active set unchanged. Forcing the
equipment 5 flow is not reachable within the SR motor at fixed composition.

**Decision.** One SR flow for the cold end = v10's (457.9 t/h at the regime optimum, a result of the plant model, not a
parameter), with Table E.5's 463.642 t/h as the sourced design value it is checked against (−1.2 %). The NG3 closure of
equipment 5 (632 t/h at 3.08 bar a) is superseded by v10, as `model/v10/docs/benchmark.md` already tabulates
("Ganti SR sekitar 632 t/jam menjadi 491,581 t/jam" there refers to the pre-regime point; the current value is 457.9).

**Open.** The SR suction pressure: v10 sits at 2.13 bar a (bound 2 bar, J&S 2006); Jensen 2003 p. 10 writes the SR
let-down "omlag 38 og 3 bar", Havtil 2024 p. 9 the receiver 25-VD-114 at "about 3.1 barg" (4.1 bar a, upstream of the
shell and the suction line). A suction at 3–4 bar a with 42 m3/s would need more SR mass than Table E.5. Prompt P4 in
`SEARCH-PROMPTS.md`. Also noted (not settled here): v10's PR circulation 1,824 t/h is 13.5 % above Table E.5's
1,606.9 t/h and its LR circulation 590 t/h is 36 % above Table E.5's 434.3 t/h (LR suction volume +9.7 % vs 42 m3/s).

## 2. Function of pr-aux1 / pr-aux2

**What the redrawn P&ID shows** (`src/pid.js` l. 31–32, 36–41, 65). Two drums with a side exchanger between the PR
accumulator and the level valves: pr-aux1 feeds the MP/LP thermosiphon drums of the NG precooler (td1, td2), pr-aux2
those of the refrigerant precooler (td3, td4). A thin PR line "PR ke sistem lain (refrigeran ke heat exchanger
26-/27-)" leaves the LP side.

**Public literature.**
- US 6,253,574 B1 (Stockmann, Förg et al., Linde AG / Den norske stats oljeselskap, 2001), the MFC patent, col. 4
  l. 64 – col. 5 l. 12 (PDF p. 8–9): "Each of the three mixed-refrigerant cycles has … a separator/storage vessel P11,
  L7 or S8 downstream of the respective expansion valve … The liquid fraction is taken off via lines P16, L12 or S13
  from these separators/storage vessels … and fed to the respective vaporous top fraction (flash gas) of the mixed
  refrigerant. This procedure ensures a good distribution of liquid and gas and thus good heat transfer in the heat
  exchangers E1, E2 and E3, in particular if these are what are known as plate-fin-type heat exchangers." and "Control
  valves P15, L11 and S12 … serve for regulating the liquid level within the separators/storage vessels". It also
  states they can "store the total volume of mixed refrigerant of a mixed-refrigerant cycle" at shutdown. This matches
  the thermosiphon drums with level valves (td1–td4, lv1–lv4), not drums upstream of the level valves.
- Same patent, col. 3 l. 31–35: the PR "is subsequently fed via line P10 to the heat exchanger E1 and subcooled in this
  against itself to a temperature between −35 and −50° C." The PR liquid is subcooled inside the precooler (v10's D1).
- Jensen 2003 Table E.5 (Statoil data, kg/h): PR liquid 1,606,918 through NG1A and 551,308 through NG1B, but only
  969,466 (MP) + 505,572 (LP) evaporate in the precoolers. **131,880 kg/h (8.2 %) leave the precoolers elsewhere:
  86,144 kg/h at the MP temperature level and 45,736 kg/h at the LP level.** Two draws at two levels, as two drums.
- Linde LNG brochure p. 12 (Hammerfest): "Direct sea water cooling for all compressor coolers and the main refrigerant
  condenser"; nothing on the drums. Havtil 2020 report p. 13: System 26 runs "Methane column boiler (26-HA-101)",
  "Ethane column boiler (26-HA-102)", "Propane column boiler (26-HA-104)": a fractionation train whose overhead
  condensers need refrigeration below seawater temperature.
- No public document names the two drums. Linde's other standard precooling item, the propane/MR chiller of kettle or
  block-in-shell type (Linde LNG brochure p. 14, on the MFC1/C3MR pre-cooling: "conventional shell and tube kettle-type heat exchangers or
  block-in-shell heat exchangers consisting of a large PFHE installed in of a vessel"), is the public form of a "drum
  with a side exchanger".

**Reading [ASUMSI].** pr-aux1/pr-aux2 are PR chillers for users outside System 25 (Systems 26/27, on the line drawn
"refrigeran ke heat exchanger 26-/27-"): each takes subcooled PR liquid, flashes it in a drum and boils it in a side
exchanger serving another system, the vapour returning to the PR suction headers. Reading R1 (an economiser/subcooler
of the PR liquid inside System 25) is the alternative; v10 already represents the subcooling of the PR liquid in pc-ref
(D1, Table E.5 and the patent support that), so R1 adds no cost by construction.

**Sensitivity (R2, `ws6_praux.py`, first order).** The 131.9 t/h boiled at MP (707.2 mol/s) and LP (375.5 mol/s) and
returned as suction vapour costs the v10 specific work of its level (w_HP 2.728 kJ/mol, w_LP 2.686 kJ/mol):
**ΔW ≈ +3.96 MW shaft, ΔJ ≈ +517 USD/h** (130.6 USD/h per MW at fixed production). The PR motor goes from 57.20 to
about 61.29 MWe (limit 67.01 MWe): not active at Tsw 12 °C, but with the Tsw = 15 °C point (61.60 MWe, item 4) it reaches
about 65.7 MWe, and at Tsw = 17 °C (64.68 MWe) it would exceed the limit: **the PR motor would enter the active set
between Tsw 15 and 17 °C**. The load is outside the System 25 boundary as in Jensen & Skogestad (2006), so it is an
offset on J, not a decision variable; its effect on the active set is what matters.

**Open.** Confirmation of the function (Pak Risvan, or a public flowsheet): prompt P2. If R2 holds, the PR service load
should become a fixed duty in v10 at both levels (WS2e owns the drum cards 45/46).

## 3. Motor ratings 65/32/65: shaft or electrical; which cycle has 32 MW

**Allocation (settled).** Liquefaction has the 32 MW motor:
- Bernocchi/Brighenti et al. (2007), LNG Industry, Autumn 2007, pp. 47–52: "Precooling cycle, a 65 MW side stream
  compressor train"; "Liquefaction cycle, a 32 MW inline compressor train."; "Subcooling cycle, a 65 MW tandem casings
  compressor train (Table 1)." (checked at source 7 Dec, `hammerfest-plant-sources.md`).
- Siemens drive article (archived at pressflex, "Mega-motors will liquefy Norway's natural gas", undated, about 2006):
  "The first 65MW compressor will pre-cool the gas before it is liquefied by a 32MW compressor"; "The liquefied gas will
  then pass through the second 65MW "sub-cooling" system" (https://cdn765.pressflex.net/news/archivestory.php/aid/999/.html,
  read 18 Dec).
- Mechademy plant page (secondary, undated): string 1 precooling "Siemens 65 MW Synchronous Motor", string 2
  liquefaction "Siemens 32 MW", string 3 subcooling "Siemens 65 MW".
- GE Energy press release, 21 Sep 2004: "Two of the trains have a rated power of 65 megawatts and the third, 32
  megawatts" (no allocation).
v10's allocation PR/LR/SR = 65/32/65 is therefore sourced (CONTEXT §14.8 closed).

**Basis (shaft output, kept).**
- IS/IEC 60034-1:2004, clause 5.5.3 (Motors), p. 22 of the standard: "The rated output is the mechanical power
  available at the shaft and shall be expressed in watts (W)." (law.resource.org copy, read 18 Dec).
- Skiebe (Siemens Energy), Gas Processing & LNG, Mar/Apr 2020: "synchronous motors with an output of 65 MW and a total
  installed power of approximately 180 MW"; "2 × 65 MW + 32 MW for refrigeration"; "one drive of 16 MW for N2 removal".
  The motor supplier writes "output".
- Against: Brighenti et al. 2007, Table 1, "Driver rating (MWe) 65 32 65" (compressor-side authors; the unit label is
  the only statement of an electrical basis). GE 2004 "rated power" is neutral.
Two motor-side documents (the supplier's "output" and the motor standard) outweigh one unit label in a compressor table.

**Sensitivity.** Ratings read as electrical input (`plant.RATING_AT_SHAFT = False`): J* **18,254.66 USD/h, ΔJ +34.70
USD/h**, the LR motor stays the only active machine limit (32.00 MWe instead of 32.99 MWe), active set unchanged. The PR
and SR motors are not active at Tsw 12 °C in either reading (57.2 and 53.6 MWe).

**Open.** An explicit statement of shaft vs electrical for these motors (prompt P5); Pak Risvan can confirm (CONTEXT
§15b, A15).

## 4. Seawater range and the 12 °C cooler outlet

**Sources.**
- thinkstep AG (Schuller, Reuter, Hengstler, Whitehouse, Zeitzen), "Greenhouse Gas Intensity of Natural Gas", v1.0,
  for NGVA Europe, report dated 5 May 2017, p. 51: "Seawater (3-9°C) is used for cooling of the process"
  (quoted in `model/v10/REPORT-handover.md` [22]). The year is **2017** (the ceare.org URL carries the 2020 workshop
  date). Not re-verified on 18 Dec: the host is blocked for downloads here and the page reader stopped before p. 50.
- Mosbergvik (Statoil), OGJ 9 Apr 2007: cooling water from 80 m depth at about 5 °C (S9).
- Rian, Lie & Ertesvåg (2006), ECOS 2006, p. 4 (`papers/rian-lie-ertesvag-2006-ecos-snohvit-exergy.pdf`): "The cooling
  water is assumed to be available at 4 °C, which is a typical and close to constant year-round temperature at 50–100 m
  sea depth in the area."
- Ministry of Petroleum and Energy, impact assessment Barents Sea south-east, p. 31
  (`papers/oed-barentshavet-so-andre-miljokonsekvenser.pdf`): seawater "tas … inn på ca. 80 meter under havoverflaten, og
  oppvarmes i anlegget til en overtemperatur på ca. 8°C grader før utslipp til sjø, dvs. at utsluppet kjølevann er konstant
  8°C varmere enn inntatt vann." (taken in at about 80 m below the surface and heated by about 8 °C before discharge).
- Jensen 2003 Table E.5 (Statoil data): SW1(2) seawater 6 → 16 °C, SW2(2) 6 → 12 °C; the PR condensed in SW2 to
  10 °C (SW2(1) 33 → 10 °C); NG, PR liquid, LR and SR all enter NG1A at 12 °C; p. 7: NG "med trykk og temperatur på
  omlag 62 bar og 12 °C" after seawater cooling. **Design seawater 6 °C; process side 10–12 °C.**
- B100 Tabel A4 4/7/11 °C: no seawater source found; 11 °C is the J&S 2006 cooler outlet (`basis.JS['Tsw']`).

**Finding.** The 3/6/9 °C range is confirmed as the only sourced Hammerfest range; its nominal 6 °C equals Statoil's
design seawater (Table E.5), and 4–5 °C at intake depth (OGJ, Rian et al.) lies inside it. 4/7/11 °C is overturned (no
source; 11 °C is a cooler outlet in J&S). v10's Tsw = 12 °C is sourced as the process outlet of the seawater coolers
(Table E.5: all four streams enter NG1A at 12 °C). The 6 K approach (12 − 6) is the Statoil value for NG, LR and SR; for
the PR condenser Table E.5 gives 4 K (10 − 6). Holding the approach at 6 K across the range (Tsw = 9/12/15) is
**[ASUMSI]**: with the seawater flow at its maximum the approach would change with the duty.

**Sensitivity (v10, Tsw = cooler outlet, all coolers; start PR discharge raised to the condensing limit when below it).**

| Seawater °C (approach) | Tsw °C | J* USD/h | ΔJ USD/h | PR Ph bar a | Motors PR/LR/SR MWe | Active set |
|---|---|---|---|---|---|---|
| 3 (6 K) | 9 | 17,640.77 | −579.18 | 22.47 | 53.06 / 32.99 / 53.21 | unchanged |
| 6 (4 K, PR condenser of Table E.5) | 10 | 17,830.39 | −389.56 | 22.97 | 54.42 / 32.99 / 53.35 | unchanged |
| 6 (6 K) nominal | 12 | 18,219.95 | 0 | 23.98 | 57.20 / 32.99 / 53.64 | 12 constraints |
| 7 (6 K), B100 mid | 13 | 18,420.14 | +200.19 | 24.50 | 58.64 / 32.99 / 53.78 | unchanged |
| 9 (6 K) | 15 | 18,832.06 | +612.11 | 25.55 | 61.60 / 32.99 / 54.08 | unchanged |
| 11 (6 K), B100 hot | 17 | 19,260.40 | +1,040.45 | 26.64 | 64.68 / 32.99 / 54.38 | unchanged |

About 200 USD/h per K (1.1 % of J* per K). pr.cond stays active (PR discharge follows the condensing limit,
22.5 → 26.6 bar); the PR motor margin shrinks from 9.8 to 2.3 MWe but does not bind up to Tsw 17 °C (it would bind with
the PR service load of item 2). At Tsw 9, 10 and 17 the PR condenser outlet sits exactly at its bubble point (site
flash "2P" at the pr.cond limit; accepted). Treating the PR condenser approach as 4 K (Tsw 10 for PR only) would lower
J* by up to 390 USD/h; not modelled separately since v10 has one Tsw for all coolers.

**Open.** Verification of the thinkstep sentence and a seasonal intake series (prompt P1); the PR condenser's own
approach (4 K in Table E.5) as a separate parameter (WS2c owns the cooler units).

## 5. C2/C3 and N2 make-up sources

**Sources.**
- Equinor system list, reproduced in the Bellona-published investigation report of the turbine fire (18 Nov 2020),
  p. 18 (`papers/bellona-2020-granskningsrapport-hammerfest-lng.pdf`): "System 26 – Produksjon av etan, propan, LPG og
  kondensatprodukter." (production of ethane, propane, LPG and condensate products).
- Havtil, investigation report 2020_1862 (English), p. 13, Table 1: "Methane column boiler (26-HA-101) 6 150 kW",
  "Ethane column boiler (26-HA-102) 7 500 kW", "Propane column boiler (26-HA-104) 8 900 kW". System 26 is a
  demethaniser/deethaniser/depropaniser train: ethane and propane exist on site as column products.
- Offshore Magazine (S10, copy on Bennaya's PC): ethane and propane stripped on site. OGJ 2007 (S9): heavier components
  are removed in a fractionation column and sent to LPG fractionation; an air separation unit was the first system
  commissioned (mid-2006).
- Linde LNG brochure p. 12: "High-purity nitrogen (99.99 vol%) rejection from end-flash gas" (the NRU's N2 is vented).
- Practice: component make-up valves and vent/drain of mixed refrigerant (US 10,215,487 p. 6; US 12,253,306 p. 13–14;
  US 12,050,057 p. 7, 9–14).
- Not public: the make-up tie-ins of System 25. They are not on the redrawn P&ID, which shows only FF-1/2/3.

**Finding.** C2 and C3 are produced on site by System 26 (K, two documents); N2 is produced by the air separation unit
(K, OGJ). Their use as refrigerant make-up is **[ASUMSI]** (standard practice, plausible, not documented for Hammerfest).

**Sensitivity (make-up direction θ = 0.25 % of the loop inventory replaced by the source, full re-optimisation).**

| Loop ← source | ΔJ USD/h | per 0.1 % | Active set |
|---|---|---|---|
| PR ← C3 (System 26) | −1.09 | −0.44 | unchanged |
| PR ← C2 (System 26) | +0.41 | +0.16 | unchanged |
| LR ← C3 (System 26) | −0.80 | −0.32 | unchanged |
| LR ← C2 (System 26) | −0.19 | −0.08 | unchanged |
| SR ← N2 (air separation) | +10.47 | +4.19 | unchanged |
| SR ← C1 | +3.14 | +1.26 | unchanged |
| PR ← System 27 stream (item 6) | +26.63 | +10.65 | unchanged |
| PR ← C1 | +27.68 | +11.07 | unchanged |

Propane is the only source that lowers J* in both PR and LR at the base point; this is the direction of the
composition optimum (equipment/06, −163.3 USD/h jointly), so **a System 26 propane (or C2/C3 mix) make-up is what makes
the composition optimum reachable**. N2 into SR raises J* at the base (J&S 2006: nitrogen is in the SR "only to
satisfy the minimum pressure of 2 bar"); N2 make-up serves to replace SR losses, not to optimise. All methane-rich
sources raise J*, as found before (FF at minimum make-up).

**Open.** Confirmation of the tie-ins (prompt P3; Pak Risvan, CONTEXT §15b open list).

## 6. The System 27 stream into PR (FF-3)

**Content.** Pak Risvan, 28 Nov (`context/feedback/2026-11-28-risvan-answers.md` l. 7): "System 27 adalah Nitrogen
Removal. Artinya, flow dari system 27 adalah product liquifikasi tanpa nitrogen." and 27 Nov
(`2026-11-27-risvan-progress-report.md` l. 21–23): "bukan 'PR from system 27', tp 'from system 27'"; "komposisi yg
berbeda drpd precooling". The public system list labels System 27 "Gassbehandling" (Bellona 2020 p. 18; the same label
as System 21); nitrogen rejection is a gas-treatment step, so the label does not contradict him. Public NRU facts:
Linde LNG brochure p. 12 (N2 99.99 vol% rejected from end-flash gas); Linde NRU brochure (Hammerfest, 2007, NRU
53,000 Nm3/h); Siemens 2020 (16 MW drive for N2 removal); OGJ 2007 (nitrogen removal uses LNG as heating medium);
Rian et al. 2006 p. 4 (0.64 mol % N2 in LNG). The 16 Dec public reading (ii), "PR returning from System 26/27 users,
PR composition", is **overturned** by the 27 Nov remark that the stream has a composition different from PR.

**Decision for the model.** Content = v10 feed without N2 (`basis.S27` / `zS27` = 0 / 0.9636 / 0.0286 / 0.0078),
liquid (N2-free LNG product) at −155 °C and 10 bar [ASUMSI for the state; the same state as the FF-3 unit,
`equipment/tools/ws2a/ff.py` `S27_state`, `equipment/12-ff3`]. The composition sensitivity below does not depend on it. Entry point as drawn:
into the PR LP vapour header just upstream of the LP suction drum pr-sd-lp (`src/pid.js` l. 66–67, point (905, 545) on
the header (900, 560)). At steady state the entry point does not change the loop composition; a small cold liquid flow
into the LP header only lowers the LP suction superheat locally (the drum separates any liquid).

**Sensitivity.** FF-3 make-up θ = 0.25 %: ΔJ **+26.63 USD/h (+10.65 per 0.1 %)**, active set unchanged; methane raises
the PR condensing pressure (PR Ph 23.98 → 24.29 bar a, pr.cond active). Pure methane instead gives +27.68: the C2/C3
traces of the stream matter by 4 %, and 0.64 % N2 instead of 0 would change it by well under that (A13). FF-3 is
optimal at its minimum.

**Open.** The phase/pressure of the stream and the exact tie-in (prompt P3; CONTEXT §14.3).

## Reproduce

From a clean process, repository root:

```
cd model/v10
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -I ws6_sens.py        # about 4 min; results/ws6/sens.json
python3 -I ws6_srscan.py      # about 3 min; results/ws6/srscan.json
python3 -I ws6_praux.py       # about 10 s; results/ws6/praux.json
```

## Decisions

- **SR flow basis** · v10's SR flow (457.9 t/h, a model result) is the one cold-end SR flow; Table E.5's 463.642 t/h is
  the design value it is checked against; equipment 5's 632 t/h is retired · two Statoil numbers (Table E.5 mass, 42 m3/s
  machine inlet volume) are met together only by the v10 state; 632 t/h is a stand-alone closure and is not reachable
  within the SR motor · if a source puts the SR suction at 3–4 bar a, the SR mass and the 42 m3/s no longer agree and
  the SR low-pressure bound must be revisited (prompt P4).
- **pr-aux1/2 reading** · R2 (PR chillers for Systems 26/27) as the working reading, R1 (internal economiser) as the
  alternative; neither added to v10 · the line "refrigeran ke heat exchanger 26-/27-" and the 131.9 t/h imbalance of
  Table E.5 at two levels fit R2; the patent's drums are the thermosiphon drums · if R2 is confirmed, add a fixed PR
  duty (about 4 MW of compression) and recheck the PR motor at warm seawater.
- **Motor allocation and basis** · LR = 32 MW (sourced, three documents); ratings read as shaft output (unchanged) ·
  supplier and IEC 60034-1 · electrical reading +34.70 USD/h, same active set.
- **Seawater** · 3/6/9 °C with Tsw = seawater + 6 K (9/12/15 °C) confirmed; 4/7/11 °C overturned; thinkstep cited as
  2017 (not 2020) · only sourced range; 6 °C and 12 °C are Statoil's design values · a 4 K approach (PR condenser in
  Table E.5) would lower J* by about 390 USD/h at nominal seawater.
- **Make-up sources** · C2/C3 from System 26, N2 from the air separation unit, used as make-up [ASUMSI] · on-site
  production is public; the tie-in is not · without a C2/C3 source only methane-rich make-up exists and the composition
  optimum is unreachable.
- **System 27 stream** · N2-free liquefied product with v10's feed composition without N2, entering the PR LP header
  upstream of pr-sd-lp; public reading (ii) dropped · supervisor's 27–28 Nov words, not contradicted by the public system
  list · if it were PR returning from other users, FF-3 would carry no composition effect.
- **Start-point rule for warm or lighter cases** · when the case makes the PR condensing limit rise above the start's
  PR discharge pressure, the start is raised to the limit + 0.02 bar before solving · without it v10 stops at the
  iteration limit (Tsw ≥ 12.5 °C, PR + C2 make-up); this explains the earlier failed Tsw + 3 case in
  `results/composition_dist_0.json` · none on the optimum (the start only).
