"""Equipment 10, FF-1 + rv-1: Pak Risvan's 12 steps. Run from the repository root:
    python3 -I equipment/10-ff1/code/run.py
The model and the steps are shared with FF-2 and FF-3 (equipment/tools/ws2a/ff.py, steps.py); this file only
selects the unit. Output: equipment/10-ff1/results/steps.json, fig_steps.png; README.md regenerated."""
import sys, pathlib
T = pathlib.Path(__file__).resolve().parents[2] / 'tools' / 'ws2a'
sys.path.insert(0, str(T))
import steps, readme
steps.run('FF-1')
readme.write('FF-1')
