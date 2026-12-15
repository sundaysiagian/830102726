# B200 revisi 002 and B300 revisi 001 builders

Templates: ITB B200-2026 and B300-2026, in `course/templates/` (override with B200_TEMPLATE / B300_TEMPLATE). Earlier builds used copies at
/home/claude/docs/src/t_b200.docx and t_b300.docx by the builder session.

- `calc_b300.py` → fig/calc.json (AHP weights and CR, decision matrix, CPM schedule with float).
- `fig/*.py`, `fig/*.dot` → l0, l1, state, flow, dfd, gantt, scurve PNGs (matplotlib, graphviz dot, 300 dpi).
- `build_b200.py`, `build_b300.py` fill the templates (lib.py: Builder, [@key] citations numbered by first
  appearance, TOC rebuilt from the rendered PDF by toc.py, footer fields frozen).
- `make.sh b200|b300`: two-pass build (page count and TOC), LibreOffice PDF.

Numbers come from model/v10/results (soc_robust_*.json, dynamics.json, regime.json) and
model/v10/diag/timing.txt. Traceability basis: ../TRACE.md.
Delivered to W15/B200-B300 on 15 Dec 2026.
