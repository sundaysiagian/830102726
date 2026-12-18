#!/usr/bin/env python3
"""Steps 1-12 of casing PR2 (equipment 14-pr-k2). Shared code: equipment/tools/ws2b/ (comp.py casing model and map,
v10runs.py plant runs, steps.py the twelve steps, readme.py this folder's README).

    cd <repo> && python3 -I equipment/14-pr-k2/code/run.py          # steps from the stored plant runs
    plant runs first (all five casings: base, prices, dist, eta, soc, socfix, recheck; about 2 h on 4 shared cores):
        OMP_NUM_THREADS=1 python3 -I equipment/tools/ws2b/v10runs.py all
"""
import sys, pathlib
TOOLS = pathlib.Path(__file__).resolve().parents[2] / 'tools' / 'ws2b'
sys.path.insert(0, str(TOOLS))
import steps, readme
steps.run('PR2')
readme.write('PR2')
