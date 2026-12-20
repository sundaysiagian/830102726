"""Shared helpers for B200-003 and B300-002 (alat uji HIL, deck draft 26 state).
Data: hardware/build/data.py (single source of the deck). Template filling: ../build/lib.py."""
import copy
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent / 'build'))
sys.path.insert(0, str(ROOT / 'hardware' / 'build'))

import docx  # noqa: E402
from docx.oxml import OxmlElement  # noqa: E402
from docx.oxml.ns import qn  # noqa: E402
from docx.shared import Cm  # noqa: E402
from lib import Builder, add_runs  # noqa: E402,F401
import data as D  # noqa: E402

TITLE = ('Alat Uji Hardware-in-the-Loop untuk Sistem Kendali Self-Optimizing '
         'Kilang LNG Hammerfest (Snøhvit)')
DATE = '20 Desember 2026'
DATE_NUM = '20/12/2026'
WIDTH = 15.4  # usable text width, cm

STUDENTS = [('Gregorius Yoga Robianto', 'Mahasiswa / 13223010'),
            ('Bennaya Jonathan Raja Partogi Siagian', 'Mahasiswa / 13223099')]
APPROVERS = [('Nur Ahmadi, Ph.D.', 'Pembimbing'),            # campus supervisors first, then industry
             ('Anggera Bayuwindra, Ph.D.', 'Pembimbing'),
             ('Risvan Dirza, Ph.D.', 'Pembimbing')]
SIGNATURE = HERE / 'fig' / 'ttd_bennaya.png'   # Bennaya's own signature, used with his permission (20 Des. 2026)
SIGN_CM = 1.5

# ---------------------------------------------------------------- references
REFS = {}
for line in D.REFS:
    m = re.match(r'\[(\d+)\]\s*(.*)', line)
    REFS['r' + m.group(1)] = m.group(2)
REFS['r3'] = ('Tim TA TA2627.01.038, “Keputusan desain: produk berupa alat uji hardware-in-the-loop,” catatan proyek, '
              '18 Des. 2026.')
REFS['r9'] = ('Tim TA TA2627.01.038, “Model kilang v10 (Peng–Robinson, CasADi + IPOPT): hasil dinamika, batas daerah, '
              'dan SOC robust,” repositori proyek, 16 Des. 2026.')
REFS['r10'] = ('Tim TA TA2627.01.038, Dokumen B200-TA2627.01.038 rev. 002 dan B300-TA2627.01.038 rev. 001, Prodi Teknik '
               'Elektro ITB, 16 Des. 2026.')
REFS['r1'] = ('Tim TA TA2627.01.038, “Variabel kendali untuk operasi optimal pada kilang LNG berjenjang dengan fluida '
              'campuran,” Dokumen B100-TA2627.01.038 rev. 2, Prodi Teknik Elektro ITB, 30 Okt. 2026.')
REFS.pop('r2', None)
for k in list(REFS):
    REFS[k] = REFS[k].replace('(context/decisions-2026-12-18-testbench.md)', '').strip()

_REF = re.compile(r'\[(\d+)(?:[ ,][^\]]*)?\]')
_RANGE = re.compile(r'\[(\d+)\]–\[(\d+)\]')


def R(s):
    """Turn the deck's [n] citations into [@rn] markers that lib.cite renumbers by first appearance."""
    s = s.replace(' sesuai catatan bimbingan 17 Des. [2]', '').replace('Field wajib', 'Isian wajib').replace('field wajib', 'isian wajib')
    s = _RANGE.sub(lambda m: '[@' + ','.join(f'r{i}' for i in range(int(m.group(1)), int(m.group(2)) + 1)) + ']', s)
    s = _REF.sub(lambda m: f'[@r{m.group(1)}]', s)
    s = s.replace('keputusan tim 18 Des. [@r3]', 'keputusan desain [@r3]').replace('keputusan 18 Des. [@r3]', 'keputusan desain [@r3]')
    return s


def f(x, n=1):
    s = f'{x:,.{n}f}'
    return s.replace(',', 'X').replace('.', ',').replace('X', '.')


SPEC = {s[0]: s for s in D.SPECS}
MUST = set(D.MUST)


# ---------------------------------------------------------------- cover
def _row_height(row, cm, rule='atLeast'):
    trPr = row._tr.get_or_add_trPr()
    for old in trPr.findall(qn('w:trHeight')):
        trPr.remove(old)
    h = OxmlElement('w:trHeight')
    h.set(qn('w:val'), str(int(cm * 567)))
    h.set(qn('w:hRule'), rule)
    trPr.append(h)


def _cant():
    e = OxmlElement('w:cantSplit'); e.set(qn('w:val'), 'true'); return e


def cover(b, kind, number, rev, fname, pages):
    d = b.doc
    t0 = d.tables[0]
    b.set_cell(t0.cell(0, 1), 'TUGAS AKHIR TEKNIK ELEKTRO:')
    b.set_cell(t0.cell(1, 1), TITLE)
    b.set_cell(t0.cell(2, 1), kind)
    b.set_cell(t0.cell(4, 1), number)
    b.set_cell(t0.cell(6, 1), rev)
    b.set_cell(t0.cell(8, 1), fname)
    b.set_cell(t0.cell(10, 1), DATE)
    b.set_cell(t0.cell(12, 1), 'Prodi Teknik Elektro - ITB')
    b.set_cell(t0.cell(14, 1), str(pages), bold=True)
    b.set_cell(t0.cell(14, 2), '(termasuk lembar sampul ini)')

    t1 = d.tables[1]
    rows = list(t1.rows)
    # template groups: Ditulis 1-3, 4-6, 7-9; Diperiksa 10-12; Disetujui 13-15.
    # Two writers; the third writer slot moves under "Diperiksa" for the second checker.
    third = rows[7:10]
    anchor = rows[12]._tr
    for r in third:
        anchor.addnext(r._tr)
        anchor = r._tr
    rows = list(t1.rows)  # now: 1-3 Y, 4-6 B, 7-9, 10-12, 13-15 the three supervisors (all "Disetujui Oleh")
    groups = [(1, *STUDENTS[0], DATE, 0.8), (4, *STUDENTS[1], DATE, 1.1)] + \
             [(r, n, role, '', SIGN_CM) for r, (n, role) in zip((7, 10, 13), APPROVERS)]
    grid = [1200, 1150, 2850, 1650, 2410]
    for gc, w in zip(t1._tbl.tblGrid.findall(qn('w:gridCol')), grid + [10]):
        gc.set(qn('w:w'), str(w))
    for r in rows[1:]:
        k = 0
        for tc in r._tr.findall(qn('w:tc')):
            span = tc.tcPr.find(qn('w:gridSpan')) if tc.tcPr is not None else None
            n = int(span.get(qn('w:val'))) if span is not None else 1
            w = sum((grid + [10])[k:k + n]); k += n
            tcW = tc.tcPr.find(qn('w:tcW')) if tc.tcPr is not None else None
            if tcW is not None:
                tcW.set(qn('w:w'), str(w)); tcW.set(qn('w:type'), 'dxa')
    for r, name, role, date, h in groups:
        c = rows[r].cells
        b.set_cell(c[2], name, size=10)
        b.set_cell(c[4], role, size=10)
        for cc in (c[2], c[4]):
            cc.paragraphs[0].alignment = 0
        b.set_cell(rows[r + 1].cells[2], date)
        _row_height(rows[r + 1], h)      # signature row: room to sign
        rows[r + 1]._tr.get_or_add_trPr().append(_cant())
        _row_height(rows[r + 2], 0.15, 'exact')
        for cell in rows[r + 2].cells:
            for p in cell.paragraphs:
                p.paragraph_format.space_after = 0
                p.paragraph_format.space_before = 0
    # Bennaya's signature in his "Tanda Tangan" cell
    sc = rows[5].cells[4]
    sp = sc.paragraphs[0]
    for r_ in list(sp.runs):
        r_._r.getparent().remove(r_._r)
    sp.paragraph_format.space_before = 0; sp.paragraph_format.space_after = 0
    sp.add_run().add_picture(str(SIGNATURE), height=Cm(1.0))
    # first column: "Disetujui Oleh" on the first supervisor, no label on the other two
    lab = {7: 'Disetujui', 8: 'Oleh', 10: '', 11: '', 13: '', 14: ''}
    for r, txt in lab.items():
        cell = rows[r].cells[0]
        if cell.text.strip() != txt:
            b.set_cell(cell, txt)
    # the horizontal rules between the three supervisors stay; no rule needed inside a group
    # drop empty paragraphs between the cover table and the approval table (keep one)
    el = t0._tbl.getnext(); empties = []
    while el is not None and el is not t1._tbl:
        if el.tag == qn('w:p') and not text_of(el) and el.find('.//' + qn('w:sectPr')) is None and el.find('.//' + qn('w:drawing')) is None:
            empties.append(el)
        el = el.getnext()
    for e in empties[1:]:
        e.getparent().remove(e)
    # the paragraph right after the approval table would spill onto an empty page: make it 1 pt high
    nx = t1._tbl.getnext()
    while nx is not None and nx.tag == qn('w:p') and not text_of(nx) and nx.find('.//' + qn('w:sectPr')) is None \
            and not is_heading(nx):
        par = docx.text.paragraph.Paragraph(nx, None)
        pf = par.paragraph_format
        pf.space_before = 0; pf.space_after = 0
        from docx.shared import Pt
        from docx.enum.text import WD_LINE_SPACING
        pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY; pf.line_spacing = Pt(1)
        nn = nx.getnext()
        if nn is not None and nn.tag == qn('w:p') and not text_of(nn) and not is_heading(nn) and nn.find('.//' + qn('w:sectPr')) is None:
            nx.getparent().remove(nx); nx = nn; continue
        break
    # tighten the blank spacer rows of the cover table so the page still fits
    for i in (1, 3, 5, 7, 9, 11, 13):
        if i < len(t0.rows):
            _row_height(t0.rows[i], 0.2, 'atLeast')


def history(b, entries):
    th = b.doc.tables[2]
    for i, (who, what) in enumerate(entries):
        r = i + 1
        while r >= len(th.rows):
            th.add_row()
        b.set_cell(th.cell(r, 0), who)
        b.set_cell(th.cell(r, 1), what)
    for r in list(th.rows)[len(entries) + 1:]:
        r._tr.getparent().remove(r._tr)


def abbreviations(b, idx, rows):
    ta = b.doc.tables[idx]
    rows = [('Singkatan', 'Arti')] + rows
    for i, (a, bb) in enumerate(rows):
        if i >= len(ta.rows):
            ta.add_row()
        for j, txt in enumerate((a, bb)):
            cell = ta.cell(i, j)
            for p in cell.paragraphs[1:]:
                p._p.getparent().remove(p._p)
            p = cell.paragraphs[0]
            for r in list(p.runs):
                r._r.getparent().remove(r._r)
            add_runs(p, txt, size=9)
            if i == 0:
                for r in p.runs:
                    r.bold = True
    for r in list(ta.rows)[len(rows):]:
        r._tr.getparent().remove(r._tr)


ABBR = [
    ('ADC, DAC', 'Analog-to-digital converter; digital-to-analog converter'),
    ('AHP, CR', 'Analytic hierarchy process (pembobotan dengan perbandingan berpasangan); consistency ratio'),
    ('AUTO, MANUAL, BACKUP, FAULT, INIT', 'Mode kerja alat uji'),
    ('Back-off', 'Jarak aman setpoint dari batas proses, sebesar error ukur besaran itu'),
    ('BOM', 'Bill of materials, daftar bahan'),
    ('B100–B500', 'Dokumen tugas akhir: proposal, spesifikasi, desain, implementasi, pengujian'),
    ('CRC', 'Cyclic redundancy check, kode pendeteksi data rusak'),
    ('CV, MV', 'Controlled variable (besaran yang dikendalikan); manipulated variable (besaran yang diubah)'),
    ('c = Hy', 'Kombinasi linear pengukuran y dengan matriks H yang dijadikan CV oleh SOC'),
    ('DC', 'Direct current, arus searah'),
    ('DCS', 'Distributed control system, sistem kendali terdistribusi kilang'),
    ('DFMEA', 'Design failure mode and effects analysis, analisis cara gagal desain'),
    ('ELV', 'Extra-low voltage, tegangan ekstra-rendah'),
    ('FF-1, FF-2, FF-3', 'Kendali rasio aliran pengisi (make-up) refrigeran pada siklus LR, SR, dan PR'),
    ('GPIO, I2C', 'Pin serbaguna board; bus serial dua kabel'),
    ('HIL', 'Hardware-in-the-loop: perangkat kendali fisik yang tersambung ke model proses'),
    ('J, J*', 'Biaya operasi (bahan bakar + emisi CO₂, USD/jam); biaya optimum'),
    ('LED, OLED', 'Light-emitting diode (lampu status); organic LED (layar kecil)'),
    ('LNG, MFC', 'Liquefied natural gas; mixed fluid cascade'),
    ('PCB', 'Printed circuit board, papan rangkaian cetak'),
    ('PI', 'Pengendali proporsional-integral'),
    ('PLC', 'Programmable logic controller, pengendali industri'),
    ('PoC', 'Proof of concept, uji awal sebelum prototipe lengkap'),
    ('PR, LR, SR', 'Siklus pendingin: precooling, liquefaction, subcooling'),
    ('RC', 'Filter resistor-kapasitor'),
    ('S01–S45', 'Kode spesifikasi alat uji'),
    ('SIMC', 'Skogestad internal model control, aturan penyetelan PI'),
    ('SOC', 'Self-optimizing control'),
    ('TA, Ideal', 'Kolom target yang diuji di B500; kolom sasaran bila sumber daya tidak dibatasi'),
    ('TRL', 'Technology readiness level, tingkat kesiapan teknologi'),
    ('T_LNG', 'Suhu LNG keluar penukar kalor subcooling'),
    ('UART', 'Universal asynchronous receiver-transmitter, link serial antar-board'),
    ('WBS', 'Work breakdown structure, rincian pekerjaan proyek'),
    ('Δt, Ts', 'Periode hitung model kilang; periode scan pengendali'),
    ('θ, τ', 'Waktu tunda dan konstanta waktu loop'),
]


def abbr_used(doc, rows, skip=3):
    """Keep only rows whose first key appears in the document body (outside the abbreviation table itself)."""
    import re as _re
    txt = '\n'.join(p.text for p in doc.paragraphs)
    for i, t in enumerate(doc.tables):
        if i == skip:
            continue
        for row in t.rows:
            for c in row.cells:
                txt += '\n' + c.text
    out = []
    for a, m in rows:
        keys = [k.strip() for k in _re.split(r'[,–]', a) if k.strip()]
        if any(_re.search(r'(?<![A-Za-z])' + _re.escape(k) + r'(?![a-z])', txt) for k in keys):
            out.append((a, m))
    return out


def fix_headers(b, number, rev):
    """Footer: document number, revision, frozen date."""
    b.fix_footer(number, rev, DATE_NUM)


def drop_after_heading_until(b, heading_par, stop_pred):
    el = heading_par._p.getnext()
    while el is not None and not stop_pred(el):
        nxt = el.getnext()
        if el.find('.//' + qn('w:sectPr')) is None:
            el.getparent().remove(el)
        el = nxt


def is_heading(el, level=None):
    sty = el.find('./' + qn('w:pPr') + '/' + qn('w:pStyle'))
    if sty is None:
        return False
    v = sty.get(qn('w:val'))
    if level is None:
        return v.startswith('Heading')
    return v == f'Heading{level}'


def text_of(el):
    return ''.join(t.text or '' for t in el.iter(qn('w:t'))).strip()


def heading(b, text, level):
    return next(p for p in b.doc.paragraphs if p.style.name == f'Heading {level}' and p.text.strip().startswith(text))


def clear_section(b, h):
    """Remove everything after heading h up to the next heading (any level)."""
    drop_after_heading_until(b, h, lambda el: is_heading(el))


def paras(b, anchor, texts, **kw):
    x = anchor
    for t in texts:
        x = b.after(x, R(t), align='justify', **kw)
    return x


def table(b, anchor, caption, rows, widths, size=8.5, **kw):
    assert abs(sum(widths) - WIDTH) < 0.05, (caption, sum(widths))
    cap = b.caption(anchor, caption, keep_next=True)
    rows = [tuple(R(str(c)) for c in r) for r in rows]
    return b.table(cap, rows, widths, size=size, **kw)


def figure(b, anchor, path, caption, width=WIDTH):
    p = b.picture(anchor, str(HERE / 'fig' / path), width)
    return b.caption(p, caption)


def build_pass(script, out, pages, toc):
    pass
