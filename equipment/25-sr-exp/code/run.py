#!/usr/bin/env python3
"""Steps 1-12 of unit sr-exp (equipment 25-sr-exp). Shared code: equipment/tools/ws2d/ (valves.py unit models, v10runs.py plant
runs, steps.py the twelve steps, notes.py and readme.py this folder's README).

    cd <repo> && python3 -I equipment/25-sr-exp/code/run.py            # steps from the stored plant runs (about 1 min)
    plant runs first (all seven units share them; about 2 h on 4 shared cores):
        for t in base dist prices wide expander soc socexp; do OMP_NUM_THREADS=1 python3 -I equipment/tools/ws2d/v10runs.py $t; done
"""
import sys, pathlib
TOOLS = pathlib.Path(__file__).resolve().parents[2] / 'tools' / 'ws2d'
sys.path.insert(0, str(TOOLS))
import steps, readme
steps.run('sr-exp')
readme.write('sr-exp')
