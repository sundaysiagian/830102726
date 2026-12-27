"""LibreOffice drops slide-jump actions when exporting to PDF. This copies every click action of the pptx
onto the PDF as a link annotation (same rectangle, same target page). Usage: python3 pdflinks.py deck.pptx deck.pdf out.pdf"""
import sys
from pptx import Presentation
from pypdf import PdfReader, PdfWriter
from pypdf.generic import ArrayObject, DictionaryObject, FloatObject, NameObject, NumberObject
prs = Presentation(sys.argv[1]); r = PdfReader(sys.argv[2]); w = PdfWriter(); w.append(r)
S = list(prs.slides); pos = {s.slide_id: i for i, s in enumerate(S)}
assert len(S) == len(w.pages), (len(S), len(w.pages))
n = 0
for i, s in enumerate(S):
    pg = w.pages[i]; W, H = float(pg.mediabox.width), float(pg.mediabox.height)
    kx, ky = W / prs.slide_width, H / prs.slide_height
    for sh in s.shapes:
        try: tgt = sh.click_action.target_slide
        except Exception: continue
        if tgt is None: continue
        x0, y0 = sh.left * kx, H - (sh.top + sh.height) * ky; x1, y1 = (sh.left + sh.width) * kx, H - sh.top * ky
        a = DictionaryObject({NameObject('/Type'): NameObject('/Annot'), NameObject('/Subtype'): NameObject('/Link'),
            NameObject('/Rect'): ArrayObject([FloatObject(x0), FloatObject(y0), FloatObject(x1), FloatObject(y1)]),
            NameObject('/Border'): ArrayObject([NumberObject(0), NumberObject(0), NumberObject(0)]),
            NameObject('/Dest'): ArrayObject([w.pages[pos[tgt.slide_id]].indirect_reference, NameObject('/Fit')])})
        if '/Annots' not in pg: pg[NameObject('/Annots')] = ArrayObject()
        pg['/Annots'].append(w._add_object(a)); n += 1
w.write(sys.argv[3]); print("pdf links", n)
