"""Helpers in the look of the 17 Dec deck (Inter, navy 153752, red marker E4003B, tab navigation)."""
import copy, re
from pptx import Presentation
from pptx.util import Inches as I, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

NAVY = RGBColor(0x15, 0x37, 0x52); TAB = RGBColor(0x24, 0x37, 0x46); RED = RGBColor(0xE4, 0x00, 0x3B)
INK = RGBColor(0x21, 0x37, 0x44); MUTED = RGBColor(0x46, 0x5E, 0x6B); GREY = RGBColor(0x87, 0x94, 0xA0)
ROW = RGBColor(0xEA, 0xF0, 0xF3); RULE = RGBColor(0xD5, 0xDD, 0xE3); WHITE = RGBColor(255, 255, 255)
HI = RGBColor(0xFB, 0xE3, 0xE6); BLUE = RGBColor(0x95, 0xBF, 0xD5); OK = RGBColor(0x2E, 0x7D, 0x32)
FONT = "Inter"
SECTIONS = ["B100", "Produk", "Spesifikasi", "Desain", "Uji", "Jadwal", "Dampak", "Lampiran"]

def _run(p, text, size, bold=False, color=INK, italic=False):
    r = p.add_run(); r.text = text; f = r.font
    f.name = FONT; f.size = Pt(size); f.bold = bold; f.italic = italic; f.color.rgb = color
    return r

def text(slide, x, y, w, h, paras, size=14, color=INK, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
         margin=0.0, spacing=4, fill=None, line=None):
    """paras: str or list of str / (str, dict) / list of runs [(text, dict), ...]"""
    tb = slide.shapes.add_textbox(I(x), I(y), I(w), I(h)); tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = I(margin); tf.margin_top = tf.margin_bottom = I(margin * 0.6)
    tf.vertical_anchor = anchor
    if fill is not None:
        tb.fill.solid(); tb.fill.fore_color.rgb = fill
    if line is not None:
        tb.line.color.rgb = line; tb.line.width = Pt(0.75)
    if isinstance(paras, str): paras = [paras]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align; p.space_after = Pt(spacing)
        runs = para if isinstance(para, list) else [para]
        for r in runs:
            if isinstance(r, tuple):
                t, o = r
                _run(p, t, o.get('size', size), o.get('bold', bold), o.get('color', color), o.get('italic', False))
            else:
                _run(p, r, size, bold, color)
    return tb

def bullets(slide, x, y, w, h, items, size=14, color=INK, spacing=6):
    tb = text(slide, x, y, w, h, [], size=size)
    tf = tb.text_frame
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(spacing)
        pPr = p._p.get_or_add_pPr(); pPr.set('marL', str(int(I(0.2)))); pPr.set('indent', str(-int(I(0.2))))
        bu = etree.SubElement(pPr, qn('a:buChar')); bu.set('char', '•')
        runs = it if isinstance(it, list) else [it]
        for r in runs:
            if isinstance(r, tuple): _run(p, r[0], r[1].get('size', size), r[1].get('bold', False), r[1].get('color', color))
            else: _run(p, r, size, False, color)
    return tb

def frame(prs, layout, section, label, title, sources, num):
    s = prs.slides.add_slide(layout)
    for ph in list(s.placeholders): ph._element.getparent().remove(ph._element)
    # navigation tabs
    x0, dx = 0.78, 1.49
    for i, name in enumerate(SECTIONS):
        if name == section:
            text(s, x0 + i * dx, 0.24, 1.42, 0.31, name, size=12, bold=True, color=WHITE, align=PP_ALIGN.CENTER,
                 anchor=MSO_ANCHOR.MIDDLE, fill=TAB)
        else:
            text(s, x0 + i * dx, 0.29, 1.42, 0.22, name, size=12, color=GREY, align=PP_ALIGN.CENTER)
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(0.78), I(0.6), I(12.73), I(0.6)); ln.line.color.rgb = RULE; ln.line.width = Pt(0.75)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, I(0.6), I(0.81), I(0.06), I(0.78)); bar.fill.solid(); bar.fill.fore_color.rgb = RED; bar.line.fill.background()
    text(s, 0.78, 0.8, 11.95, 0.25, label, size=13, bold=True, color=NAVY)
    text(s, 0.78, 1.06, 11.95, 0.55, title, size=28, bold=True, color=NAVY)
    if sources: text(s, 0.78, 7.07, 11.0, 0.24, "Sumber: " + sources, size=11, color=MUTED)
    text(s, 11.88, 7.07, 0.85, 0.24, str(num), size=11, color=MUTED, align=PP_ALIGN.RIGHT)
    return s

def table(slide, x, y, w, rows, colw, size=12, head=True, rowh=0.3, hi_rows=(), bold_cols=(), align_cols=None):
    nr, nc = len(rows), len(rows[0])
    gt = slide.shapes.add_table(nr, nc, I(x), I(y), I(w), I(rowh * nr))
    tbl = gt.table
    tblPr = tbl._tbl.tblPr
    for a in ('bandRow', 'firstRow'): tblPr.set(a, '0')
    st = tblPr.find(qn('a:tableStyleId'))
    if st is not None: st.text = '{5940675A-B579-460E-94D1-54222C63F5DA}'  # no style, table grid
    tot = sum(colw)
    for j, cw in enumerate(colw): tbl.columns[j].width = I(w * cw / tot)
    for i, r in enumerate(rows):
        tbl.rows[i].height = I(rowh)
        for j, val in enumerate(r):
            c = tbl.cell(i, j); c.margin_left = c.margin_right = I(0.07); c.margin_top = c.margin_bottom = I(0.035)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            c.fill.solid()
            if head and i == 0: c.fill.fore_color.rgb = NAVY
            elif i in hi_rows: c.fill.fore_color.rgb = HI
            else: c.fill.fore_color.rgb = ROW if (i % 2 == (1 if head else 0)) else WHITE
            tf = c.text_frame; tf.word_wrap = True
            p = tf.paragraphs[0]
            if align_cols and j in align_cols: p.alignment = align_cols[j]
            hb = head and i == 0
            _run(p, str(val), size, bold=hb or (j in bold_cols) or (i in hi_rows and j == 0),
                 color=WHITE if hb else INK)
            # thin white borders
            tcPr = c._tc.get_or_add_tcPr()
            for side in ('a:lnL', 'a:lnR', 'a:lnT', 'a:lnB'):
                l = etree.SubElement(tcPr, qn(side), w='9525'); sf = etree.SubElement(l, qn('a:solidFill'))
                etree.SubElement(sf, qn('a:srgbClr'), val='FFFFFF')
    return gt

def box(slide, x, y, w, h, title, body=None, size=12, tsize=14, fill=ROW, edge=NAVY, tcolor=NAVY, shape=MSO_SHAPE.ROUNDED_RECTANGLE, lw=1.25, align=PP_ALIGN.CENTER):
    b = slide.shapes.add_shape(shape, I(x), I(y), I(w), I(h))
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE: b.adjustments[0] = 0.08
    b.fill.solid(); b.fill.fore_color.rgb = fill; b.line.color.rgb = edge; b.line.width = Pt(lw)
    b.shadow.inherit = False
    tf = b.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for m in ('margin_left', 'margin_right'): setattr(tf, m, I(0.08))
    tf.margin_top = tf.margin_bottom = I(0.04)
    p = tf.paragraphs[0]; p.alignment = align; _run(p, title, tsize, True, tcolor)
    if body:
        for line in (body if isinstance(body, list) else [body]):
            q = tf.add_paragraph(); q.alignment = align; q.space_before = Pt(2); _run(q, line, size, False, INK)
    return b

def arrow(slide, x1, y1, x2, y2, label=None, lx=None, ly=None, lw=None, size=11, both=False, color=NAVY, width=1.5, lalign=PP_ALIGN.CENTER, lh=0.4):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(x1), I(y1), I(x2), I(y2))
    c.line.color.rgb = color; c.line.width = Pt(width)
    ln = c.line._get_or_add_ln()
    if both: etree.SubElement(ln, qn('a:headEnd'), type='triangle', w='med', len='med')
    etree.SubElement(ln, qn('a:tailEnd'), type='triangle', w='med', len='med')
    if label:
        lw = lw or 2.0
        lx = lx if lx is not None else (x1 + x2) / 2 - lw / 2
        ly = ly if ly is not None else (y1 + y2) / 2 - lh - 0.02
        text(slide, lx, ly, lw, lh, label if isinstance(label, list) else [label], size=size, color=INK, align=lalign,
             anchor=MSO_ANCHOR.BOTTOM, spacing=0)
    return c

def refs_in(s):
    t = []
    for m in re.findall(r"\[([^\]]+)\]", s):
        mm = re.match(r"(\d+)", m)
        t.append(f"[{mm.group(1)}]" if mm else f"[{m}]")
    return " ".join(dict.fromkeys(t)) if t else ""
