# Draft 26 structure: a 30-minute main section, then the appendix (slide cadangan C1… and Lampiran A–O).
# Nothing is deleted: slides only move. Main slides carry links to every appendix slide; appendix slides link back.
import re as _re
from lib import _run
MAIN = ["Masalah", "Kebutuhan dan stakeholder", "Analisis batasan", "Alternatif solusi", "Mengapa alat uji hardware-in-the-loop", "Riset dan produk TA",
        "Kebutuhan, tujuan, dan sasaran awal", "Spesifikasi wajib lulus", "Rencana verifikasi spesifikasi", "Diagram level 0",
        "Alternatif arsitektur dan pilihan akhir", "Diagram level 1", "Kebutuhan fungsional tiap modul", "State diagram pengelola mode (M3.5)",
        "Pemilihan board dan konverter", "Verifikasi desain: anggaran error dan latensi", "Daftar komponen (BOM) dan biaya", "Proof of Concept (PoC): rencana",
        "Gantt sampai B500", "Risiko proyek dan batas produk", "Matriks ketertelusuran", "Perkiraan dampak", "Kesimpulan dan rencana berikutnya"]
MINUTES = [2, 1.5, 1, 1, 1, 1, 1, 2.5, 1.5, 1, 1.5, 1.5, 1, 1, 1, 1.5, 1, 1, 1, 1, 1, 0.5, 1.5]
assert len(MINUTES) == len(MAIN) and sum(MINUTES) == 28
REG = ["Waktu alat uji dan sistem kendali", "Saluran sinyal", "Kinerja sistem kendali dan injeksi gangguan sinyal", "Pengoperasian dan rekaman data",
       "Fisik, daya, dan lingkungan", "Model kilang, kinerja di model, dan gangguan proses"]
SHORT = {"REG": "register S01–S45",
         "DFD level 2: board pengendali (M3)": "DFD M3", "Dekomposisi M2, M4, M5, M6 dan diagram alir M2": "dekomposisi M2–M6",
         "Urutan kejadian dalam satu siklus kendali 100 ms": "siklus kendali", "Daftar sinyal dan antarmuka": "daftar sinyal", "Daya, termal, ukuran, massa, dan enclosure": "daya, termal",
         "Keselamatan, keandalan, dan standar": "keselamatan", "Ekonomi dan kemudahan produksi": "ekonomi", "Rencana uji dan validasi": "rencana uji",
         "Struktur rincian kerja (WBS)": "WBS",
         "A": "angka model", "B": "bobot kebutuhan", "C": "asal konsep", "D": "tradeoff", "E": "alasan spesifikasi", "F": "prosedur uji", "G": "DFMEA",
         "H": "blok M4/M5, enclosure", "I": "kilang nyata", "J": "biaya", "K": "ICD", "L": "riwayat", "M": "singkatan", "N": "referensi", "O": "tempat beli"}
LINKS = {  # main slide → appendix groups it points to; every slide of every group gets its own chip somewhere
 "Masalah": ["A", "I"],
 "Kebutuhan dan stakeholder": ["B", "L"],
 "Analisis batasan": ["J", "A"],
 "Alternatif solusi": ["C", "B"],
 "Mengapa alat uji hardware-in-the-loop": ["C"],
 "Riset dan produk TA": ["A", "I"],
 "Kebutuhan, tujuan, dan sasaran awal": ["B", "D"],
 "Spesifikasi wajib lulus": ["REG", "E"],
 "Rencana verifikasi spesifikasi": ["F", "Rencana uji dan validasi"],
 "Diagram level 0": ["I", "K"],
 "Alternatif arsitektur dan pilihan akhir": ["C", "D", "B"],
 "Diagram level 1": ["DFD level 2: board pengendali (M3)", "Dekomposisi M2, M4, M5, M6 dan diagram alir M2", "K"],
 "Kebutuhan fungsional tiap modul": ["DFD level 2: board pengendali (M3)", "Dekomposisi M2, M4, M5, M6 dan diagram alir M2"],
 "State diagram pengelola mode (M3.5)": ["Urutan kejadian dalam satu siklus kendali 100 ms", "G"],
 "Pemilihan board dan konverter": ["Daftar sinyal dan antarmuka", "H", "O"],
 "Verifikasi desain: anggaran error dan latensi": ["Urutan kejadian dalam satu siklus kendali 100 ms", "Daya, termal, ukuran, massa, dan enclosure", "G"],
 "Daftar komponen (BOM) dan biaya": ["O", "Ekonomi dan kemudahan produksi", "J"],
 "Proof of Concept (PoC): rencana": ["Rencana uji dan validasi", "H"],
 "Gantt sampai B500": ["Struktur rincian kerja (WBS)", "J"],
 "Risiko proyek dan batas produk": ["G", "Keselamatan, keandalan, dan standar"],
 "Matriks ketertelusuran": ["E", "F"],
 "Perkiraan dampak": ["A", "J"],
 "Kesimpulan dan rencana berikutnya": ["L", "M", "N"],
}
EMU = 914400
def _at(sh, x, y): return abs(sh.left - x * EMU) < 2000 and abs(sh.top - y * EMU) < 2000

# appendix groups, in slide order
title_slide = prs.slides[0]
groups = {}; gorder = []
for s_, n_, lab, tit, mv in META:
    if mv: k = "REG" if tit in REG else tit
    elif lab.startswith("Lampiran "): k = lab.split()[1]
    else: continue
    if k not in groups: groups[k] = []; gorder.append(k)
    groups[k].append(s_)
mains = {tit: s_ for s_, n_, lab, tit, mv in META if not mv and not lab.startswith("Lampiran ")}
assert set(mains) == set(MAIN), (set(mains) ^ set(MAIN))
used = {k for v in LINKS.values() for k in v}
assert used == set(groups), ("coverage", set(groups) - used, used - set(groups))

# index slide
idx = frame(prs, LAY, "Lampiran", "Lampiran", "Daftar lampiran dan slide cadangan", None, 0)
cad = [g for g in gorder if g not in SHORT or len(g) > 1]
order = [title_slide] + [mains[t] for t in MAIN] + [idx]
code = {}
c = 0
for g in gorder:
    if len(g) > 1:
        for s_ in groups[g]:
            c += 1; code[id(s_)] = f"C{c}"
            order.append(s_)
for g in gorder:
    if len(g) == 1:
        for s_ in groups[g]: code[id(s_)] = g; order.append(s_)
assert len(order) == len(prs.slides), (len(order), len(prs.slides))
gcode = {g: (code[id(groups[g][0])] if len(groups[g]) == 1 or len(g) == 1 else f"{code[id(groups[g][0])]}–{code[id(groups[g][-1])][1:]}") for g in gorder}
gcode = {g: (g if len(g) == 1 else v) for g, v in gcode.items()}

# reorder
lst = prs.slides._sldIdLst; ids = list(lst); by = {id(s_): e for s_, e in zip(prs.slides, ids)}
el = {id(s_): ids[i] for i, s_ in enumerate(list(prs.slides))}
for e in ids: lst.remove(e)
for s_ in order: lst.append(el[id(s_)])
num = {id(s_): i + 1 for i, s_ in enumerate(order)}

# old (draft 25) number → new number, for "slide N" in text
must_n = next(n_ for s_, n_, lab, tit, mv in META if tit == "Spesifikasi wajib lulus")
old2new = {1: 1}
for s_, n_, lab, tit, mv in META:
    if s_ is mains.get("Spesifikasi wajib lulus"): continue
    old2new[n_ if n_ < must_n else n_ - 1] = num[id(s_)]
def _sub(m):
    a = int(m.group(2)); r = m.group(1) + str(old2new.get(a, a))
    if m.group(4): r += m.group(3).replace(m.group(4), str(old2new.get(int(m.group(4)), int(m.group(4)))))
    return r
PAT = _re.compile(r'([Ss]lide )(\d+)((?:\s*[–-]\s*)(\d+))?')
def _fix_tf(tf):
    for p in tf.paragraphs:
        for r in p.runs:
            if PAT.search(r.text): r.text = PAT.sub(_sub, r.text)
def _shapes(sh_list):
    for sh in sh_list:
        if sh.shape_type == 6: yield from _shapes(sh.shapes)
        else: yield sh
for s_ in order:
    for sh in _shapes(s_.shapes):
        if sh.has_text_frame: _fix_tf(sh.text_frame)
        if getattr(sh, 'has_table', False) and sh.has_table:
            for row in sh.table.rows:
                for cell in row.cells: _fix_tf(cell.text_frame)
    if s_.has_notes_slide: _fix_tf(s_.notes_slide.notes_text_frame)

# page numbers and labels
for s_ in order[1:]:
    for sh in s_.shapes:
        if sh.has_text_frame and _at(sh, 11.88, 7.07): sh.text_frame.paragraphs[0].runs[0].text = str(num[id(s_)])
        if sh.has_text_frame and _at(sh, 0.78, 0.8) and id(s_) in code and code[id(s_)].startswith("C"):
            r0 = sh.text_frame.paragraphs[0].runs[0]; r0.text = r0.text.replace("Cadangan · ", f"Cadangan {code[id(s_)]} · ")

# chips
def _chip(s_, x, txt, target, w=None, fill=WHITE, col=NAVY, y=0.79):
    w = w or (0.066 * len(txt) + 0.2)
    b = s_.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, I(x), I(y), I(w), I(0.25)); b.adjustments[0] = 0.3
    b.fill.solid(); b.fill.fore_color.rgb = fill; b.line.color.rgb = col; b.line.width = Pt(0.75); b.shadow.inherit = False
    tf = b.text_frame; tf.margin_left = tf.margin_right = I(0.03); tf.margin_top = tf.margin_bottom = I(0); tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; _run(p, txt, 8, False, col)
    b.click_action.target_slide = target; b.name = "link " + txt
    return w
def _row(s_, items, lead):
    ws = [0.066 * len(t) + 0.2 for t, _ in items]; gap = 0.06
    right, y = 12.73, 0.79
    x = right - sum(ws) - gap * (len(ws) - 1)
    lw = 0.066 * len(lead) + 0.05
    lab = next(sh for sh in s_.shapes if sh.has_text_frame and _at(sh, 0.78, 0.8))
    lab_end = 0.78 + 0.105 * len(lab.text_frame.text)
    if x - lw < lab_end:   # long label: put the row on the sources line, left of the page number
        right, y = 11.8, 7.06; x = right - sum(ws) - gap * (len(ws) - 1)
        src = [sh for sh in s_.shapes if sh.has_text_frame and _at(sh, 0.78, 7.07)]
        if src:
            src_end = 0.78 + 0.08 * len(src[0].text_frame.text)
            if x - lw < src_end: print("WARN chips overlap sources:", num[id(s_)])
            src[0].width = I(max(1.0, x - lw - 0.1 - 0.78))
    text(s_, x - lw - 0.04, y + 0.01, lw, 0.24, lead, size=8, color=MUTED, align=PP_ALIGN.RIGHT)
    for (t, tg), w in zip(items, ws): _chip(s_, x, t, tg, w, y=y); x += w + gap
backref = {}
for t in MAIN:
    s_ = mains[t]; items = []
    for g in LINKS[t]:
        k = len(groups[g])
        for j, a in enumerate(groups[g]):
            c_ = code[id(a)] if len(g) > 1 else (f"{g} {j + 1}/{k}" if k > 1 else g)
            items.append((f"{c_} {SHORT[g]}" if j == 0 else c_, a))
            backref.setdefault(id(a), s_)
    _row(s_, items, "Lampiran:")
for g in gorder:
    for a in groups[g]:
        m = backref[id(a)]
        _row(a, [(f"← slide {num[id(m)]}", m), ("daftar lampiran", idx)], "Kembali:")
_row(idx, [("← slide utama terakhir", mains[MAIN[-1]])], "Kembali:")

# index slide body: one line per appendix slide, two columns, every line is a link
ents = [(code[id(a)], next(t for s2, n2, l2, t, m2 in META if s2 is a), a) for a in order[len(MAIN) + 2:]]
half = (len(ents) + 1) // 2
for i, (cd, tt, a) in enumerate(ents):
    col_, row_ = divmod(i, half); x = 0.78 + col_ * 6.1; y = 1.8 + row_ * 0.235
    lab = next(l2 for s2, n2, l2, t, m2 in META if s2 is a)
    part = _re.search(r'\((\d/\d)\)', lab)
    tb = text(idx, x, y, 4.75, 0.23, [[(cd + "  ", {'bold': True, 'color': NAVY}), (tt + (f" ({part.group(1)})" if part else ""), {})]], size=9)
    tb.click_action.target_slide = a
    tb2 = text(idx, x + 4.75, y, 1.2, 0.23, f"slide {num[id(a)]} · dari {num[id(backref[id(a)])]}", size=8, color=MUTED, align=PP_ALIGN.RIGHT)
    tb2.click_action.target_slide = a
text(idx, 0.78, 6.85, 11.95, 0.22, "C = slide cadangan (rincian slide utama), A–O = lampiran. Tiap baris bisa diklik; \u201cdari\u201d = slide utama yang menunjuk ke sini.", size=9, color=MUTED)
note(idx, "Daftar ini dipakai saat tanya jawab: penguji bertanya dari slide utama, lalu kami lompat ke cadangan atau lampiran yang ditunjuk. Tiap slide lampiran punya tombol kembali ke slide utama yang menunjuknya.")

# nav tab "Lampiran" → index on every slide
for s_ in order[1:]:
    for sh in s_.shapes:
        if sh.has_text_frame and sh.text_frame.text == "Lampiran" and abs(sh.left - I(0.78 + 7 * 1.49)) < 2000: sh.click_action.target_slide = idx

# talk plan in the title slide notes
plan = "Paparan 28 menit (ada cadangan waktu sebelum batas), tanya jawab 65 menit. Slide utama: " + "; ".join(f"{num[id(mains[t])]} {t} ({str(m).replace('.', ',')} mnt)" for t, m in zip(MAIN, MINUTES)) + \
       f". Total {str(sum(MINUTES)).replace('.', ',')} menit. Slide {num[id(idx)]} = daftar lampiran; slide {num[id(idx)] + 1}–{len(order)} = cadangan dan lampiran, dibuka lewat tombol di pojok kanan atas slide utama."
tf = title_slide.notes_slide.notes_text_frame
for p in tf.paragraphs:
    for r in p.runs:
        if "@@PLAN@@" in r.text: r.text = r.text.replace("@@PLAN@@", plan)
print("main", len(MAIN) + 1, "index", num[id(idx)], "appendix", len(order) - num[id(idx)], "minutes", sum(MINUTES))
