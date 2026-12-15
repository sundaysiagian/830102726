"""Two-pass helper: headings of a built docx + their pages in its PDF -> toc.json.
usage: python3 toc.py built.docx built.pdf out.json [extra-front-entries-json]
"""
import json
import re
import subprocess
import sys

import docx

dpath, ppath, out = sys.argv[1:4]
front = json.loads(sys.argv[4]) if len(sys.argv) > 4 else []
d = docx.Document(dpath)
cnt = [0, 0, 0]
heads = []
for p in d.paragraphs:
    s = p.style.name
    if s in ('Heading 1', 'Heading 2', 'Heading 3') and p.text.strip() and p.text.strip().lower() not in [k.lower() for _, k in front]:
        lvl = int(s[-1])
        cnt[lvl - 1] += 1
        for k in range(lvl, 3):
            cnt[k] = 0
        num = '.'.join(str(c) for c in cnt[:lvl])
        heads.append((lvl, num, p.text.strip()))
n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', ppath], capture_output=True, text=True).stdout).group(1))
pages = []
for i in range(1, n + 1):
    t = subprocess.run(['pdftotext', '-layout', '-f', str(i), '-l', str(i), ppath, '-'], capture_output=True, text=True).stdout
    pages.append([re.sub(r'\s+', ' ', ln).strip() for ln in t.splitlines()])


def find(label, start):
    lab = re.sub(r'\s+', ' ', label).strip().lower()
    for i in range(start, n):
        for ln in pages[i]:
            if ln.lower().startswith(lab) and '....' not in ln:
                return i
    return None


entries = []
cur = 0
for title, key in front:
    pg = find(key, 0)
    entries.append((1, '', title, (pg + 1) if pg is not None else '?'))
cur = 2
for lvl, num, title in heads:
    pg = find(f'{num} {title}', cur)
    if pg is None:
        pg = find(title, cur)
    if pg is None:
        print('NOT FOUND', num, title)
        entries.append((lvl, num, title, '?'))
        continue
    cur = pg
    entries.append((lvl, num, title, pg + 1))
json.dump(entries, open(out, 'w'), ensure_ascii=False)
print('pages', n)
for e in entries:
    print(e)
