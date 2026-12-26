# Slides for the 17 Dec 2026 presentation (B200-002 and B300-001)

The deck is a Slides artifact on claude.ai (owner Bennaya): "B200–B300 TA2627.01.038: Spesifikasi dan Desain Sistem",
37 slides, 1920 × 1080. Design follows W9 "PPT Monev (draft 13)": tab bar, red marker bar, red section number + blue
label (the label is the B200/B300 subsection or appendix, so every slide can be checked against the document),
navy-header tables, "Sumber: [n]" footer. Font Inter (stand-in for bp Sans TF).

- `gen.py` writes `slides/<id>.html` from the batch modules `b1.py` ... `b8.py` (`python3 gen.py b5`).
  ROOT points at the artifact's project folder in the session that built it; change it to regenerate elsewhere.
- `deck.json` (slide order, sections) and `deck.css` (shared styles) are copies of the artifact's files.
- Figures are uploaded artifact assets (`/_blob/...`) made from `../build/fig/*.png`.
- Reference numbers [1]–[42] are the same on every slide; the list is in `b8.py` (`R`).
- Every number comes from B200/B300 (`../build/angka.py`, model/v10/results) or is marked [ASUMSI].
