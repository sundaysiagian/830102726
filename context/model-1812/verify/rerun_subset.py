#!/usr/bin/env python3
"""Rerun a subset of a workstream's commands from verify/ws_commands.json (by index) with check_ws.rerun;
original files are put back after each command. Writes out/<WS>/rerun_subset_<tag>.json.
    python3 -I context/model-1812/verify/rerun_subset.py WS1 r3 3 4 7"""
import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import check_ws as c
ws, tag, idx = sys.argv[1], sys.argv[2], [int(i) for i in sys.argv[3:]]
cmds = [c.load(pathlib.Path(__file__).with_name('ws_commands.json'))[ws][i] for i in idx]
for k in cmds:
    if ws == 'WS1' and 'seawater' in k['cmd']: k['timeout'] = 1500
res = []
for k in cmds:                       # one at a time so a killed job keeps the earlier results
    res += c.rerun(ws + '_' + tag, [k], 1e-6, 1e-8, False)
    (c.OUT / ws / f'rerun_subset_{tag}.json').write_text(json.dumps(res, indent=1, default=str))
    print(k['cmd'], res[-1]['rc'], res[-1]['seconds'], [(o['file'], o.get('ndiff'), o['ok']) for o in res[-1]['outputs']], flush=True)
