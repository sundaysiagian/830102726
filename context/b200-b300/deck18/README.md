# 18 Dec deck generator
`python3 context/b200-b300/deck18/gen.py` writes `submissions/b200-b300-slides-18des.pptx`, starting from the 17 Dec deck
(cover slide and theme). Content numbers come from `hardware/build/data.py`; regenerate the hardware md files with
`python3 hardware/build/make_{spec,sel,design,test}.py`. Figures in `hardware/fig/` are slides 13, 15, 16, 17, 20 rendered at 150 dpi.
