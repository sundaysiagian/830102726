# 14 — EE Days 2025 final check of B200-TA2627.01.038-001

Checked document: `B200-TA2627.01.038-001.docx/.pdf` (11 pages; Bab 1–2 ≈ 5,3 of 6 pages incl. spare room; each verification table ≈ 0,25–0,3 page). Criteria: themes A–J of `00b_EEDays2025_feedback.md`.

| Theme | Where in B200 | Finding | Action |
|---|---|---|---|
| A. Origin and reasoning of every number | 2.1.1–2.1.7 ("Asal", "Alasan") | Origin (F/N/O/P IDs) is on every spec. Reasons for 2 %, 100 ms, 200 ms, 1 s, 0,1 %/1 % are only "usulan tim B100". An examiner will ask "kenapa 100 ms / 2 %?". | Added derivation 300 ms = 200 ms + 100 ms in SP5 (marked `[PERLU KONFIRMASI]`). **Open question 1.** |
| B. Pass/fail defined in advance | 2.3 tables, "Kriteria Lulus" | Every spec has numeric pass criterion, written before testing; SP1 transient limit and uncertainty-case limit not set. | Marked `[PERLU KONFIRMASI]` in Tabel 3. **Open question 2.** |
| C. Data credibility (repeats, SD, CI, sampling, consequence) | 2.3 intro; Tabel 5–7 | Timing tests report n, max, mean, SD, p99; resolution ≤ 10 % of limit; model runs deterministic with fixed seed; "Bila tidak tercapai" per spec. Zero-failure statistics for SP5 added (n = 10 → ≥ 74 % at 95 %). Log sampling period still undefined (B300). | Applied. n = 10 for SP4/SP5 is a proposal. **Open question 3.** |
| D. Simulation realism | 2.1 "Kondisi dan fidelitas model", SP7, Lampiran | Model limits stated plainly (academic, no plant data, deterministic, not claimed valid for a real plant). Model-vs-literature comparison is only "dilaporkan" — no match criterion; the 1,903 K property gap is disclosed. | **Open question 4.** |
| E. Units, terms, citations, formatting | whole document | Units in all numeric cells; captions Tabel 1–10 consistent; abbreviation list complete for terms used; 8 real references (B100 refs, Skogestad 2000, Åström–Murray, Dieter pp. 378–380/419 checked in the book, IEEE Std 1233-1998, Pedoman pp. 4, 9–11). B100 [1] is cited ~10 times (it is the parent document). | Applied. Spot-check DOIs/pages before submission. |
| F. Plain language first, honest limits | 1.1 | First sentence explains product in plain language; limits stated. | Applied. |
| G. Problem clarity (5W1H) | 1.2 | What/why/for whom stated; "where/who" only by reference to B100 (Hammerfest model). | Acceptable. |
| H. Economics, usability, sustainability | 2.1 "Konstrain dan kelayakan", SP4–SP5 | Cost (Rp1,11 juta of Rp1,5 juta), workload (2 people, 32 weeks, ≥ 81 control tests), HSE, operator status/manual transfer covered. B100 does not claim emission cuts, so none claimed. | Applied. |
| I. Banned answers/hedges | whole document | No "mungkin/kemungkinan/sekitar/diharapkan"; unknowns are marked `[PERLU KONFIRMASI]`. | Applied. |
| J. Process (logbook, meetings, signatures) | cover, riwayat | Pedoman: ≥ 3 supervisor meetings per document logged, and signed before week 16. Not visible in B200. Cover "Diperiksa/Disetujui" names are placeholders. | **Open questions 5–6.** |

Forbidden implementation words (Jetson, ESP32, UART, AHP, CoolProp, SOC) do not appear in spec text. Highlighted `[PERLU KONFIRMASI]` count: 13 (search the docx).
