"""Guide copy of the seawater cooler PDF: red boxes and a speaking order, drawn on the clean PDF.

The LaTeX source is untouched; this only overlays. Run after pdflatex:
    python annotate_seawater.py
Anchors are the first words of the block each box should start at, in speaking order
per page. A missing anchor is reported rather than silently skipped, because a box in
the wrong place is worse than no box.
"""
import os
import pymupdf as fz

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'seawatercooler-1 to 12.pdf')
DST = os.path.join(HERE, '..', 'seawatercooler-1 to 12 (panduan).pdf')
RED = (0.85, 0.05, 0.05)
X0, X1 = 38, 557

ANCHORS = {
    1: ['Masukan dan keluaran', 'Aliran T', 'med trykk og temperatur', 'Komposisi gas', 'Letak cooler', 'Pilihan angka.'],
    2: ['Asumsi', 'Persamaan. Gas', 'Derajat kebebasan', 'Titik desain', 'Cek penutupan', 'Respons model'],
    3: ['Langkah 4. Disturbance', 'Langkah 5. Manipulated', 'Langkah 6. Kandidat', 'Langkah 7. Fungsi',
        'Biaya suhu gas ke NG1A', 'Kenapa boleh dijumlah'],
    4: ['Langkah 8. Constraint'],
    5: ['Cara. Dua MV', 'FIG', 'Biaya terhadap CV', 'FIG', 'Temuan.'],
    6: ['In most cases', 'Formulasi.', 'Hasil. Lima titik', 'Aktif: C1'],
    7: ['Kenapa. IPOPT', 'Tiga cek.', 'Kepekaan terhadap', 'Kenaikan suhu air laut desain', 'Batas. Cek ini'],
    8: ['Self-optimizing control is when', 'Constraint aktif di 27', 'Pairing.', 'Uji. Setiap kebijakan', 'Kesimpulan.'],
    9: ['Loop.', 'Model orde satu', 'Ziegler', 'FIG', 'Temuan. SIMC'],
    10: ['Semua angka yang dimasukkan', 'Paling perlu dicek'],
}


def stop_block(t):
    t = t.strip()
    return t.isdigit() or t.startswith('Sumber:')


def main():
    doc = fz.open(SRC)
    missing = []
    for pno, anchors in ANCHORS.items():
        page = doc[pno - 1]
        blocks = sorted([b for b in page.get_text('blocks') if b[4].strip()], key=lambda b: (b[1], b[0]))
        blocks = [b for b in blocks if not stop_block(b[4])]
        starts = []
        for a in anchors:
            if a == 'FIG':
                prev = starts[-1][1] if starts else -1
                imgs = sorted([i['bbox'] for i in page.get_image_info() if i['bbox'][1] > prev + 1], key=lambda b: b[1])
                if not imgs:
                    missing.append(f'page {pno}: no image for FIG')
                    continue
                starts.append((a, imgs[0][1], imgs[0][3]))
                continue
            prev = starts[-1][1] if starts else -1
            hit = sorted([h for h in page.search_for(a) if h.y0 > prev + 1], key=lambda h: h.y0)
            if not hit:
                missing.append(f'page {pno}: anchor not found: {a!r}')
                continue
            starts.append((a, hit[0].y0, None))
        for k, (a, y0, yb) in enumerate(starts):
            y_next = starts[k + 1][1] if k + 1 < len(starts) else None
            if a == 'FIG':
                y1 = yb
            else:
                inside = [b for b in blocks if b[1] >= y0 - 3 and (y_next is None or b[1] < y_next - 3)]
                y1 = max(b[3] for b in inside) if inside else y0 + 12
            if y_next is not None:
                y1 = min(y1, y_next - 3)
            page.draw_rect(fz.Rect(X0, y0 - 3, X1, y1 + 2), color=RED, width=1.3)
            c = fz.Point(X0 - 14, y0 + 4)
            page.draw_circle(c, 7.5, color=RED, fill=RED)
            n = str(k + 1)
            page.insert_text(fz.Point(c.x - (2.6 if len(n) == 1 else 5.2), c.y + 3.2), n,
                             fontsize=9, fontname='helvetica-bold', color=(1, 1, 1))
        page.insert_text(fz.Point(X1 - 150, 24), 'Urutan bicara: ikuti angka merah', fontsize=8, color=RED)
    if missing:
        raise SystemExit('anchors not placed:\n  ' + '\n  '.join(missing))
    doc.save(DST)
    print('saved', os.path.normpath(DST))


if __name__ == '__main__':
    main()
