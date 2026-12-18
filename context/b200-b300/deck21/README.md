# deck21: generator for B200–B300 drafts 21 and 22

- `python3 context/b200-b300/deck21/gen.py 21` → `submissions/b200-b300-draf-21.pptx` (all 13 audits applied).
- `python3 context/b200-b300/deck21/gen.py 22` → `submissions/b200-b300-draf-22.pptx` (draft 21 + meeting-note check). The PDF
  `submissions/b200-b300-draf-22.pdf` is the offline copy (`soffice --headless --convert-to pdf`).
- Content: `p1.py` (slides 1–15), `p2.py` (16–31), `p3.py` (32–58). Helpers from `../deck18/lib.py`; all numbers from
  `hardware/build/data.py` (spec register S01–S45, weights, BOM, WBS/CPM, budgets).
- `CHANGELOG.md`: every audit finding mapped (drafts 9–21) and the draft-22 meeting-note check. `digests/` and `changelog/`
  hold the per-audit digests and mapping tables. `DECISIONS.md`: decisions and the research log.
- `draft21-mapped.txt` is the slide text that the mapping was checked against; `draft22.txt` is the final slide text.
- `context/b200-b300/deck18/gen.py` (draft 8) no longer runs against the current `data.py`.
