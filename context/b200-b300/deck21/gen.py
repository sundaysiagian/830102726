"""Builds the B200–B300 deck, drafts 21 and 22.
Run: python3 context/b200-b300/deck21/gen.py 21   (or 22)
Numbers come from hardware/build/data.py and model/v10 results named on each slide. Parts: p1 (B100, product, B200),
p2 (B300), p3 (plan, impact, appendix). Speaker notes in Bahasa Indonesia on every slide."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'context', 'b200-b300', 'deck18')); sys.path.insert(0, os.path.join(ROOT, 'hardware', 'build'))
from lib import *
from data import *
DRAFT = int(sys.argv[1]) if len(sys.argv) > 1 else 26

prs = Presentation(os.path.join(ROOT, 'submissions', 'b200-b300-draf-06.pptx'))
ids_ = prs.slides._sldIdLst
for sid in list(ids_)[1:]:
    prs.part.drop_rel(sid.rId); ids_.remove(sid)
LAY = prs.slide_layouts[0]
n = [1]
MOVED = {"Analisis batasan", "Alternatif solusi", "Waktu alat uji dan sistem kendali", "Saluran sinyal", "Kinerja sistem kendali dan injeksi gangguan sinyal",
         "Pengoperasian dan rekaman data", "Fisik, daya, dan lingkungan", "Model kilang, kinerja di model, dan gangguan proses", "Kebutuhan fungsional tiap modul",
         "DFD level 2: board pengendali (M3)", "Dekomposisi M2, M4, M5, M6 dan diagram alir M2", "State diagram pengelola mode (M3.5)",
         "Urutan kejadian dalam satu siklus kendali 100 ms", "Daftar sinyal dan antarmuka", "Daya, termal, ukuran, massa, dan enclosure",
         "Keselamatan, keandalan, dan standar", "Ekonomi dan kemudahan produksi", "Rencana uji dan validasi", "Matriks ketertelusuran", "Struktur rincian kerja (WBS)"}
META = []   # (slide, original number, label, title, moved)
def F(section, label, title, sources):
    n[0] += 1; mv = title in MOVED
    s_ = frame(prs, LAY, "Lampiran" if mv else section, ("Cadangan · " + label) if mv else label, title, sources, n[0])
    META.append((s_, n[0], label, title, mv)); return s_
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

for part in ('diag.py', 'p1.py', 'p2.py', 'p3.py', 'post.py'):
    exec(open(os.path.join(HERE, part), encoding='utf-8').read())

out = os.environ.get('OUT') or os.path.join(ROOT, 'submissions', f'b200-b300-draf-{DRAFT}.pptx')
prs.save(out); print('saved', out, len(prs.slides))
