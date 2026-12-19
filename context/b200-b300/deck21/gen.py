"""Builds the B200–B300 deck, drafts 21 and 22.
Run: python3 context/b200-b300/deck21/gen.py 21   (or 22)
Numbers come from hardware/build/data.py and model/v10 results named on each slide. Parts: p1 (B100, product, B200),
p2 (B300), p3 (plan, impact, appendix). Speaker notes in Bahasa Indonesia on every slide."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'context', 'b200-b300', 'deck18')); sys.path.insert(0, os.path.join(ROOT, 'hardware', 'build'))
from lib import *
from data import *
DRAFT = int(sys.argv[1]) if len(sys.argv) > 1 else 25

prs = Presentation(os.path.join(ROOT, 'submissions', 'b200-b300-draf-06.pptx'))
ids_ = prs.slides._sldIdLst
for sid in list(ids_)[1:]:
    prs.part.drop_rel(sid.rId); ids_.remove(sid)
LAY = prs.slide_layouts[0]
n = [1]
def F(section, label, title, sources):
    n[0] += 1; return frame(prs, LAY, section, label, title, sources, n[0])
def note(s, t):
    s.notes_slide.notes_text_frame.text = t
C = PP_ALIGN.CENTER; L = PP_ALIGN.LEFT; R = PP_ALIGN.RIGHT
pw = lambda x: "< 0,01 W" if x < 0.01 else f"{x:.2f}".replace(".", ",") + " W"
dec = lambda x, d=2: f"{x:.{d}f}".replace('.', ',')
SP = {s[0]: s for s in SPECS}
TA = lambda i: SP[i][3]
W = crit_weights()
SUB, CONT, TOT, UNIT = bom_totals()
CP = cpm()

for part in ('diag.py', 'p1.py', 'p2.py', 'p3.py'):
    exec(open(os.path.join(HERE, part), encoding='utf-8').read())

out = os.environ.get('OUT') or os.path.join(ROOT, 'submissions', f'b200-b300-draf-{DRAFT}.pptx')
prs.save(out); print('saved', out, len(prs.slides))
