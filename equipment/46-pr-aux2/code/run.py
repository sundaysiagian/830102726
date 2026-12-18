#!/usr/bin/env python3
"""Steps 1-12 of drum pr-aux2 (equipment 46-pr-aux2). Shared code: equipment/tools/ws2e/ (cases.py plant states on v10,
drum.py drum model, holdup, feasibility and control; readme.py this folder's README).

    cd <repo> && python3 -I equipment/46-pr-aux2/code/run.py            # steps from the stored plant states
    plant states first (base + 6 disturbance cases, about 6 min on one core):
        OMP_NUM_THREADS=1 python3 -I equipment/tools/ws2e/cases.py
"""
import sys, pathlib
TOOLS = pathlib.Path(__file__).resolve().parents[2] / 'tools' / 'ws2e'
sys.path.insert(0, str(TOOLS))
import drum
drum.run('pr-aux2')
