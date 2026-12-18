"""Equipment 12, FF-3 + rv-27: Pak Risvan's 12 steps. Run from the repository root:
    python3 -I equipment/12-ff3/code/run.py
The model and the steps are shared with FF-1 and FF-2 (equipment/tools/ws2a/ff.py, steps.py); this file only
selects the unit. Output: equipment/12-ff3/results/steps.json, fig_steps.png; README.md regenerated."""
import sys, pathlib
T = pathlib.Path(__file__).resolve().parents[2] / 'tools' / 'ws2a'
sys.path.insert(0, str(T))
import steps, readme
steps.run('FF-3')
readme.write('FF-3')
