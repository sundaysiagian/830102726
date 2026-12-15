"""Helpers to fill the ITB B-series Word templates with python-docx.

Mini markup inside text: **bold**, *italic*, _{sub}, ^{sup}. Paragraph text is inserted with the template's
own styles (Body Text, Heading 1-3, Caption, Table Grid) so numbering and fonts follow the template.
"""
import copy
import re
import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Cm, RGBColor

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
TOKEN = re.compile(r'(\*\*.+?\*\*|\*.+?\*|_\{.+?\}|\^\{.+?\})')


def add_runs(par, text, size=None, bold=None, color=None):
    for part in TOKEN.split(text):
        if not part:
            continue
        r = par.add_run()
        if part.startswith('**') and part.endswith('**'):
            r.text = part[2:-2]
            r.bold = True
        elif part.startswith('*') and part.endswith('*') and len(part) > 2:
            r.text = part[1:-1]
            r.italic = True
        elif part.startswith('_{'):
            r.text = part[2:-1]
            r.font.subscript = True
        elif part.startswith('^{'):
            r.text = part[2:-1]
            r.font.superscript = True
        else:
            r.text = part
        if size:
            r.font.size = Pt(size)
        if bold is not None and not part.startswith('**'):
            r.bold = bold if bold else r.bold
        if color:
            r.font.color.rgb = RGBColor(*color)
    return par


class Builder:
    def __init__(self, path):
        self.doc = docx.Document(path)
        self.body = self.doc.element.body

    # ------------------------------------------------------------------ lookup
    def par(self, text, style=None, nth=0):
        hits = [p for p in self.doc.paragraphs if p.text.strip().startswith(text) and (style is None or p.style.name == style)]
        return hits[nth]

    # ------------------------------------------------------------------ insert
    def _new_par(self, text, style, align=None, size=None, keep_next=False, space_after=None, indent_cm=None):
        p = self.doc.add_paragraph(style=style)
        add_runs(p, text, size=size)
        if align == 'center':
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif align == 'justify':
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if keep_next:
            p.paragraph_format.keep_with_next = True
        if space_after is not None:
            p.paragraph_format.space_after = Pt(space_after)
        if indent_cm is not None:
            p.paragraph_format.left_indent = Cm(indent_cm)
        return p

    def after(self, anchor, text, style='Body Text', **kw):
        """Insert a paragraph after anchor (paragraph or element); returns the new paragraph."""
        p = self._new_par(text, style, **kw)
        el = anchor._p if hasattr(anchor, '_p') else (anchor._tbl if hasattr(anchor, '_tbl') else anchor)
        el.addnext(p._p)
        return p

    def bullets(self, anchor, items, size=None):
        last = anchor
        for it in items:
            last = self.after(last, '• ' + it, size=size, indent_cm=0.6, space_after=2)
            last.paragraph_format.first_line_indent = Cm(-0.4)
        return last

    def table(self, anchor, rows, widths, header=True, size=10, first_col_bold=False, align_center_cols=(),
              shade_header='D9E2F3', keep=False):
        t = self.doc.add_table(rows=len(rows), cols=len(rows[0]))
        t.style = self.doc.styles['Table Grid']
        t.autofit = False
        for i, row in enumerate(rows):
            for j, val in enumerate(row):
                c = t.cell(i, j)
                c.width = Cm(widths[j])
                c.paragraphs[0].text = ''
                lines = str(val).split('\n')
                for k, line in enumerate(lines):
                    pp = c.paragraphs[0] if k == 0 else c.add_paragraph()
                    pp.paragraph_format.space_after = Pt(0)
                    pp.paragraph_format.space_before = Pt(0)
                    add_runs(pp, line, size=size)
                    if (header and i == 0) or (first_col_bold and j == 0):
                        for r in pp.runs:
                            r.bold = True
                    pp.alignment = WD_ALIGN_PARAGRAPH.CENTER if j in align_center_cols else WD_ALIGN_PARAGRAPH.LEFT
                if header and i == 0 and shade_header:
                    tcPr = c._tc.get_or_add_tcPr()
                    shd = OxmlElement('w:shd')
                    shd.set(qn('w:val'), 'clear')
                    shd.set(qn('w:color'), 'auto')
                    shd.set(qn('w:fill'), shade_header)
                    tcPr.append(shd)
        # fixed layout + widths on grid
        tblPr = t._tbl.tblPr
        grid = t._tbl.tblGrid
        for gc, wcm in zip(grid.findall(qn('w:gridCol')), widths):
            gc.set(qn('w:w'), str(int(wcm * 567)))
        for old in tblPr.findall(qn('w:tblW')):
            tblPr.remove(old)
        tw = OxmlElement('w:tblW')
        tw.set(qn('w:w'), str(int(sum(widths) * 567)))
        tw.set(qn('w:type'), 'dxa')
        tblPr.append(tw)
        lay = OxmlElement('w:tblLayout')
        lay.set(qn('w:type'), 'fixed')
        tblPr.append(lay)
        if header:
            tr = t.rows[0]._tr
            trPr = tr.get_or_add_trPr()
            h = OxmlElement('w:tblHeader')
            h.set(qn('w:val'), 'true')
            trPr.append(h)
        for r in t.rows:
            trPr = r._tr.get_or_add_trPr()
            cs = OxmlElement('w:cantSplit')
            cs.set(qn('w:val'), 'true')
            trPr.append(cs)
        if keep:
            for r in t.rows[:-1]:
                for c in r.cells:
                    for pp in c.paragraphs:
                        pp.paragraph_format.keep_with_next = True
        el = anchor._p if hasattr(anchor, '_p') else (anchor._tbl if hasattr(anchor, '_tbl') else anchor)
        el.addnext(t._tbl)
        return t

    def picture(self, anchor, path, width_cm):
        p = self.doc.add_paragraph(style='Body Text')
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.space_after = Pt(0)
        p.add_run().add_picture(path, width=Cm(width_cm))
        el = anchor._p if hasattr(anchor, '_p') else (anchor._tbl if hasattr(anchor, '_tbl') else anchor)
        el.addnext(p._p)
        return p

    def caption(self, anchor, text, keep_next=False):
        return self.after(anchor, text, style='Caption', keep_next=keep_next)

    def page_break_after(self, anchor):
        p = self.doc.add_paragraph(style='Body Text')
        p.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
        el = anchor._p if hasattr(anchor, '_p') else anchor
        el.addnext(p._p)
        return p

    # ------------------------------------------------------------------ remove
    @staticmethod
    def drop(obj):
        el = obj._p if hasattr(obj, '_p') else (obj._tbl if hasattr(obj, '_tbl') else obj)
        if el.find('.//' + W + 'sectPr') is not None:
            return
        el.getparent().remove(el)

    def drop_between(self, start, end):
        """Remove every body element strictly between start and end (paragraphs/tables), keeping section breaks."""
        s = start._p if hasattr(start, '_p') else start
        e = end._p if hasattr(end, '_p') else end
        cur = s.getnext()
        while cur is not None and cur is not e:
            nxt = cur.getnext()
            if cur.tag in (W + 'p', W + 'tbl') and cur.find('.//' + W + 'sectPr') is None:
                cur.getparent().remove(cur)
            cur = nxt

    # ------------------------------------------------------------------ cells
    @staticmethod
    def set_cell(cell, text, size=None, bold=None):
        ps = cell.paragraphs
        p = ps[0]
        runs = p.runs
        rpr = copy.deepcopy(runs[0]._r.find(W + 'rPr')) if runs and runs[0]._r.find(W + 'rPr') is not None else None
        for child in list(p._p):
            if child.tag != W + 'pPr':
                p._p.remove(child)
        for extra in ps[1:]:
            extra._p.getparent().remove(extra._p)
        keep = p.add_run()
        if rpr is not None:
            keep._r.insert(0, rpr)
        keep.text = text
        if size:
            keep.font.size = Pt(size)
        if bold is not None:
            keep.bold = bold

    # ------------------------------------------------------------------ toc
    def set_toc(self, entries):
        """Replace the cached TOC lines with entries [(level, number, title, page)] inside the existing field."""
        tocs = [p for p in self.doc.paragraphs if p.style.name.startswith('toc ')]
        first, last = tocs[0], tocs[-1]
        # keep field begin (in first) and end (in last); rebuild lines in between using copies of first's pPr
        protos = {lvl: next((t for t in tocs if t.style.name == f'toc {lvl}' and t.text.count('\t') >= 2),
                            next((t for t in tocs if t.style.name == f'toc {lvl}'), first)) for lvl in (1, 2, 3)}
        plain1 = next((t for t in tocs if t.style.name == 'toc 1' and t.text.count('\t') == 1), first)
        new = []
        for lvl, num, title, page in entries:
            proto = protos[lvl] if num else plain1
            p = copy.deepcopy(proto._p)
            for child in list(p):
                if child.tag != W + 'pPr':
                    p.remove(child)
            para = docx.text.paragraph.Paragraph(p, proto._parent)
            txt = (f'{num}\t' if num else '') + f'{title}\t{page}'
            para.add_run(txt)
            new.append(p)
        # field begin lives in first toc paragraph: keep its runs up to 'separate'
        fb = copy.deepcopy(first._p)
        runs = list(fb)
        keep = True
        for child in runs:
            if child.tag == W + 'pPr':
                continue
            if keep:
                if child.tag == W + 'r' and child.find(W + 'fldChar') is not None and child.find(W + 'fldChar').get(W + 'fldCharType') == 'separate':
                    keep = False
                continue
            fb.remove(child)
        fe = copy.deepcopy(last._p)
        endrun = None
        for child in list(fe):
            if child.tag == W + 'r' and child.find(W + 'fldChar') is not None and child.find(W + 'fldChar').get(W + 'fldCharType') == 'end':
                endrun = child
        for child in list(fe):
            if child.tag != W + 'pPr':
                fe.remove(child)
        # first entry joins field begin; last entry gets field end
        first_entry = new[0]
        for child in list(fb):
            if child.tag != W + 'pPr':
                first_entry.insert(1, child) if False else None
        # simpler: put begin runs at the start of the first entry
        begin_runs = [c for c in fb if c.tag != W + 'pPr']
        pPr = first_entry.find(W + 'pPr')
        idx = list(first_entry).index(pPr) + 1 if pPr is not None else 0
        for k, r in enumerate(begin_runs):
            first_entry.insert(idx + k, r)
        if endrun is not None:
            new[-1].append(endrun)
        anchor = first._p
        for p in new:
            anchor.addprevious(p)
        for t in tocs:
            t._p.getparent().remove(t._p)

    def cite(self, refs, anchor, size=9):
        """Number [@k1,k2] markers by first appearance in body order (paragraphs and table cells),
        write the IEEE list after anchor, drop anchor. Unknown keys raise."""
        body = self.doc.element.body
        order = []
        pat = re.compile(r'\[@([a-z0-9,]+)\]')
        ts = list(body.iter(W + 't'))
        for t in ts:
            for m in pat.finditer(t.text or ''):
                for k in m.group(1).split(','):
                    if k not in refs:
                        raise KeyError(k)
                    if k not in order:
                        order.append(k)
        num = {k: i + 1 for i, k in enumerate(order)}

        def fmt(m):
            ns = sorted(num[k] for k in m.group(1).split(','))
            if len(ns) >= 3 and ns == list(range(ns[0], ns[-1] + 1)):
                return f'[{ns[0]}]–[{ns[-1]}]'
            return ', '.join(f'[{n}]' for n in ns)
        for t in ts:
            if t.text and '[@' in t.text:
                t.text = pat.sub(fmt, t.text)
        last = anchor
        for k in order:
            last = self.after(last, f'[{num[k]}] ' + refs[k], size=size, space_after=0)
        self.drop(anchor)
        return order

    def fix_footer(self, number, rev, date):
        """number like B200-TA2627.01.038; replace placeholders and freeze the DATE field."""
        W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
        for rel in self.doc.part.rels.values():
            if 'footer' not in rel.reltype:
                continue
            root = rel.target_part._element
            ts = [t for t in root.iter(W + 't')]
            # collapse 'Nomor Dokumen' pieces
            for i, t in enumerate(ts):
                if t.text and t.text.startswith('Nomor Dokumen:'):
                    t.text = 'Nomor Dokumen: ' + number
                    j = i + 1
                    while j < len(ts) and not (ts[j].text or '').startswith('Nomor Revisi'):
                        ts[j].text = ''
                        j += 1
                    if j < len(ts):
                        ts[j].text = '   Nomor Revisi: ' + rev + '   '
                    break
            # freeze DATE fields (not the yyyy one: freeze to year)
            runs = list(root.iter(W + 'r'))
            k = 0
            while k < len(runs):
                r = runs[k]
                fc = r.find(W + 'fldChar')
                if fc is not None and fc.get(W + 'fldCharType') == 'begin':
                    grp = [r]; instr = ''; k += 1
                    while k < len(runs):
                        rr = runs[k]; grp.append(rr)
                        it = rr.find(W + 'instrText')
                        if it is not None:
                            instr += it.text or ''
                        f2 = rr.find(W + 'fldChar')
                        if f2 is not None and f2.get(W + 'fldCharType') == 'end':
                            break
                        k += 1
                    if instr.strip().startswith('DATE'):
                        val = date[-4:] if 'yyyy' in instr else date
                        keep = grp[0]
                        for x in list(keep):
                            if x.tag != W + 'rPr':
                                keep.remove(x)
                        tt = OxmlElement('w:t'); tt.text = val
                        tt.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
                        keep.append(tt)
                        for rr in grp[1:]:
                            rr.getparent().remove(rr)
                k += 1

    def update_fields_on_open(self):
        settings = self.doc.settings.element
        el = settings.find(qn('w:updateFields'))
        if el is None:
            el = OxmlElement('w:updateFields')
            settings.append(el)
        el.set(qn('w:val'), 'true')

    def save(self, path):
        self.doc.save(path)
