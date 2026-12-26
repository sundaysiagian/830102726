# Decisions and research log, drafts 9–22 (18 Dec 2026)

AI tools: Claude Opus 5.5 (main session: data, generator, decisions, gap closure); Claude subagents (13 audit digests;
4 mapping sessions that checked every finding against the draft-21 text). These are in-project AI readings, not an outside review.

## Decisions

| Decision | Reason |
|---|---|
| Cost rows removed from the specs; cash is a project constraint | 17 Dec notes: specs describe the device, no price specs |
| TA targets loosened (S10 1 %, S17 15 %, S32 120 s, S37 15 min); Ideal column kept | 17 Dec notes: TA is not industry grade |
| S24 test range seawater 8–9 °C, S28 6–9 °C | v10 and the Hammerfest data are valid only up to 9 °C [9] |
| Title and near-ideal plant model kept | Bennaya decision 18 Dec; S04 with the Pi 3B fallback covers the timing risk |
| Criteria weights from the B100 AHP via an HoQ-style sum over spec rows | avoids freely chosen weights; checked with ±20 %, halved and zeroed weights |
| Gate-failed options not scored | a failed gate is not a trade-off |
| Contingency 10 % (not 15 %) | 15 % breaks the Rp1,5 juta cap |
| R 1 kΩ, C 10 µF at the ADC; S11 as smallest step ≤ 0,05 % | 10 kΩ would load the ADS1115 by 0,17 %; 12-bit DAC over 3,0 V gives ≈ 11,6 bits |
| Timeout check every 10 ms (BACKUP ≤ 220 ms); BACKUP limited to 10 s then FAULT | S09 margin; holding the last command is not shown safe for long |
| Bias by 5-position rotary switch; vented ABS box; feet 10 mm | repeatable bias; Wi-Fi through ABS; height ≤ 120 mm |
| WBS items 3.4 and 4.1 split; weight % column; S-curve | Pedoman audit F23/F24 |
| One timing slide added (slide 23) | Pak Rahardian: behaviour modelling; 01 F18d |
| Register stays on main slides at ≥ 10 pt | 17 Dec notes centre the review on the specs |
| PoC stated as "belum diukur"; no novelty claim | nothing has been measured; searches cannot show novelty |

## Claims (status, access)

- Jetson Orin Nano Super: 19 V 45 W adapter, 100 × 79 × 21 mm, 7–25 W — cited, search-summary/retailer page (Core Electronics); US$249 launch price — cited.
- ADS1115 8–860 SPS, 6 MΩ common-mode at ±4,096 V; MCP4728 gain ±1,25 %, offset 20 mV, INL ±13 LSB — cited, datasheet values as recorded in the digests.
- IEC 61140 / 60364-4-41 ELV ≤ 120 V DC — cited, not read in full.
- Pedoman: ≥ 15 h/week, ≥ 3 meetings per document, Monev B400 W7, Monev B500 W14, B-series W16 — repository (`course/notes/09_Pedoman_TA_Capstone.md`).
- Model numbers (τ, θ, 0,65 / 147,9 / 281,4 / 417,2 USD/h, J*) — repository (`model/v10` results), read only.
- Idulfitri ≈ 9 Mar 2027 (KHGT) — cited, news page (metrotvnews).
- CasADi LGPL-3.0+, cyipopt EPL-2.0 — repository metadata (PyPI); IPOPT EPL-2.0 — [ASUMSI].
- MCP6002 as the buffer op-amp — reasoning (rail-to-rail I/O at 3,3 V); marked "atau setara".
- Reuse 75 %, 2-year cost, maintenance 100 h, derating 50 %, storage −10–50 °C — reasoning / [ASUMSI] on the slides.

## Searches

```
Query: patent "hardware-in-the-loop test bench controller fault injection" (Google Patents)   Date: 2026-12-18
Opened: result list only
Blocked: US 10,331,804 PDF had no readable text
Stopped: no
Conclusion: one related patent found and not read; no novelty is claimed.
```
```
Query: Idulfitri 2027 KHGT   Date: 2026-12-18
Opened: metrotvnews article
Blocked: antaranews (fetch failed)
Conclusion: Idulfitri ≈ 9 Mar 2027 under KHGT; used for the W8 holiday.
```
```
Query: CasADi / IPOPT licence   Date: 2026-12-18
Opened: PyPI pages for casadi and cyipopt
Blocked: gh api to casadi and coin-or repositories (out of the session's GitHub scope)
Conclusion: CasADi LGPL-3.0+, cyipopt EPL-2.0; IPOPT EPL-2.0 left as [ASUMSI].
```
```
Query: ADS1115 / MCP4728 module prices (Tokopedia)   Date: 2026-12-18
Opened: search summaries only
Blocked: listing pages not opened
Conclusion: prices stay [ASUMSI]; shop and date are recorded at ordering.
```

## Open points (not closable by editing)

- Validation answer from the industrial supervisor (sent 18 Dec) has not arrived.
- No PoC measurement exists; S04, S10, S15, S32 are first measured in L2–W1.
- The 20 Dec submission date has no archived announcement in the repo.
- Logbook entries are the team's to complete before Monev.
