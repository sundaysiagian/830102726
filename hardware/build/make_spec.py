import csv, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import SPECS, GROUPS, REFS
root = os.path.join(os.path.dirname(__file__), '..')
H = ["ID","Kelompok","Besaran","TA","Ideal","Prosedur uji","Instrumen uji","Syarat lulus","Sumber atau [ASUMSI]","Asal di B100"]
with open(os.path.join(root,'spesifikasi.csv'),'w',newline='',encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(H)
    for s in SPECS: w.writerow([s[0], GROUPS[s[1]]] + list(s[2:]))
md = open(os.path.join(root,'build','spec_head.md'),encoding='utf-8').read()
cur = None
for s in SPECS:
    if s[1] != cur:
        cur = s[1]
        md += f"\n### {cur}. {GROUPS[cur]}\n\n| ID | Besaran | TA | Ideal | Cara uji (prosedur; alat; lulus) | Sumber | Asal B100 |\n|---|---|---|---|---|---|---|\n"
    md += f"| {s[0]} | {s[2]} | {s[3]} | {s[4]} | {s[5]}; {s[6]}; lulus bila {s[7]} | {s[8]} | {s[9]} |\n"
md += open(os.path.join(root,'build','spec_tail.md'),encoding='utf-8').read()
md += "\n## Referensi\n\n" + "\n".join(f"- {r}" for r in REFS) + "\n"
open(os.path.join(root,'spesifikasi.md'),'w',encoding='utf-8').write(md)
print('ok', len(SPECS))
