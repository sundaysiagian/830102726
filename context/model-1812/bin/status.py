#!/usr/bin/env python3
"""Update one workstream's section of context/model-1812/STATUS.md (safe for parallel agents).

    python3 context/model-1812/bin/status.py WS1 "one paragraph: what is done, numbers, what is next"

The section text is also kept in context/model-1812/status/<WS>.md. STATUS.md is rebuilt from those files
under an exclusive file lock, so two agents never overwrite each other."""
import sys, fcntl, pathlib, datetime
D = pathlib.Path(__file__).resolve().parents[1]
ORDER = ['WS1', 'WS2a', 'WS2b', 'WS2c', 'WS2d', 'WS2e', 'WS3', 'WS4', 'WS5', 'WS6', 'WS7']
ws, text = sys.argv[1], sys.argv[2]
with open('/tmp/model1812-status.lock', 'w') as lk:
    fcntl.flock(lk, fcntl.LOCK_EX)
    t = datetime.datetime.now(datetime.timezone.utc).strftime('%d %b %H:%M UTC')
    (D / 'status' / f'{ws}.md').write_text(f'_{t}_ {text.strip()}\n')
    out = ['# model-1812 status', '', 'One section per workstream, written by its agent with `bin/status.py`.', '']
    for w in ORDER + sorted(p.stem for p in (D / 'status').glob('*.md') if p.stem not in ORDER):
        f = D / 'status' / f'{w}.md'
        out += [f'## {w}', '', f.read_text().strip() if f.exists() else 'not started', '']
    (D / 'STATUS.md').write_text('\n'.join(out))
