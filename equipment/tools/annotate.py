"""Version 2: red boxes + speaking order on top of the clean PDF (no LaTeX change)."""
import pymupdf as fz

SRC = '/home/claude/seawatercooler-1 to 12.pdf'
DST = '/home/claude/seawatercooler-1 to 12 (panduan).pdf'
RED = (0.85, 0.05, 0.05)
X0, X1 = 38, 557

ANCHORS = {
    1: ['i1: gas masuk', 'Aliran T', 'Komposisi gas umpan', 'Letak cooler', 'Pilihan angka', 'Air laut 5',
        '0,5 bar. Jensen', 'belum punya sumber', 'Komposisi dan laju keluar'],
    2: ['Model disusun', 'Asumsi', 'Persamaan. Satu', 'Kenapa gas pakai PR', 'Kenapa perlu persamaan',
        'Derajat kebebasan', 'Titik desain', 'Respons model', 'Pada laju desain'],
    3: ['Disturbance adalah', 'Keempatnya', 'Satu MV', 'CV adalah', 'Di sini kandidat',
        'Jensen & Skogestad meminimalkan', 'Pompa menaikkan tekanan', 'Tambahan daya', 'Cek. (a)', 'Kenapa boleh'],
    4: ['ROW:C1', 'ROW:C2', 'ROW:C3', 'ROW:C4', 'Daerah feasible'],
    5: ['Tujuan', 'Cara', 'FIG', 'Temuan', '2. Garis', '3. Pojok', '4. Setiap'],
    6: ['In most cases', 'Formulasi', 'Kenapa begini', 'g = ca.vertcat', 'Hasil.', 'C1 aktif di semua'],
    7: ['Kenapa. IPOPT', '1. Brute', '2. Constraint', '3. Multistart', '4. Peta', 'for mm in', 'Batas. Cek'],
    8: ['Self-optimizing control is when', 'Loss:', 'Identify active', 'In many cases', 'CV. DOF',
        'the possible errors', 'Back-off', 'Uji. 36', 'Its optimal value', 'Kenapa bukan', 'Implementasi', 'Catatan'],
}


def stop_block(t):
    t = t.strip()
    return t.isdigit() or t.startswith('Sumber')


doc = fz.open(SRC)
for pno, anchors in ANCHORS.items():
    page = doc[pno - 1]
    blocks = sorted([b for b in page.get_text('blocks') if b[4].strip()], key=lambda b: (b[1], b[0]))
    blocks = [b for b in blocks if not stop_block(b[4])]
    content_bottom = max(b[3] for b in blocks)
    # start y of every anchor
    starts = []
    for a in anchors:
        if a == 'FIG':
            img = page.get_image_info()[0]['bbox']
            starts.append((a, img[1]))
        elif a.startswith('ROW:'):
            lab = a[4:]
            hits = [r for r in page.search_for(lab) if r.x0 < 60]
            starts.append((a, hits[0].y0))
        else:
            prev = starts[-1][1] if starts else -1
            hit = sorted([h for h in page.search_for(a) if h.y0 > prev + 1], key=lambda h: h.y0)
            if not hit:
                raise SystemExit(f'page {pno}: anchor not found: {a}')
            starts.append((a, hit[0].y0))
    for k, (a, y0) in enumerate(starts):
        y_next = starts[k + 1][1] if k + 1 < len(starts) else None
        if a == 'FIG':
            y1 = page.get_image_info()[0]['bbox'][3]
        elif a.startswith('ROW:'):
            y1 = (y_next if y_next is not None else y0 + 40) - 3
        else:
            inside = [b for b in blocks if b[1] >= y0 - 3 and (y_next is None or b[1] < y_next - 3)]
            y1 = max(b[3] for b in inside) if inside else y0 + 12
        if y_next is not None:
            y1 = min(y1, y_next - 3)
        r = fz.Rect(X0, y0 - 3, X1, y1 + 2)
        page.draw_rect(r, color=RED, width=1.3)
        c = fz.Point(X0 - 14, y0 + 4)
        page.draw_circle(c, 7.5, color=RED, fill=RED)
        n = str(k + 1)
        page.insert_text(fz.Point(c.x - (2.6 if len(n) == 1 else 5.2), c.y + 3.2), n, fontsize=9,
                         fontname='helvetica-bold', color=(1, 1, 1))
    page.insert_text(fz.Point(X1 - 150, 24), 'Urutan bicara: ikuti angka merah', fontsize=8, color=RED)
doc.save(DST)
print('saved', DST)
