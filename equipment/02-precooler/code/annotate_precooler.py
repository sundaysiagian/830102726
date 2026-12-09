"""Guide copy of the precooler PDF: red boxes and a speaking order, drawn on the clean PDF.

The LaTeX source is untouched; this only overlays. Run after pdflatex:
    python annotate_precooler.py
Anchors are the first words of the block each box should start at, in speaking order
per page. A missing anchor is reported rather than silently skipped, because a box in
the wrong place is worse than no box.
"""
import os
import pymupdf as fz

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'precooler-1 to 12.pdf')
DST = os.path.join(HERE, '..', 'precooler-1 to 12 (panduan).pdf')
RED = (0.85, 0.05, 0.05)
X0, X1 = 38, 557

ANCHORS = {
    1: ['Kenapa equipment 2 dan 3 digabung', 'Di daftar semula', '1. Table E.5',
        '2. Model NG-saja', '3. Biaya terkopel', 'Catatan posisi'],
    2: ['Precooler punya dua tahap', 'Suhu dan laju', 'Komposisi (Tabel E.1',
        'Kolom di antara tahap', 'Fasa keluar', 'Cek neraca energi'],
    3: ['Satu alat multistream per tahap', 'Asumsi', 'Komposit. Entalpi', 'FIG', 'Hasil.',
        'Beban NG1A terbagi', 'Kekurangan refrigerasi'],
    4: ['Variabel yang masuk precooler', 'Langkah 5. Manipulated', 'Dua MV',
        'Langkah 6. Kandidat', 'Besaran terukur'],
    5: ['Hanya bagian yang dipengaruhi', 'Daya kompresor PR. Uap', 'Biaya hilir', 'Pembanding orde satu',
        'Respons ke MV', 'Kenapa ada minimum'],
    6: ['Langkah 8. Constraint', 'Sumber langkah 1'],
    7: ['Tujuan.', 'Cara.', 'FIG', 'Temuan.', '2. Optimum grid', '3. Sepanjang garis C1',
        '4. Titik operasi Statoil'],
    8: ['In most cases', 'Formulasi.', 'Kenapa pakai surrogat', 'Daerah feasible berbentuk',
        'Hasil. Lima titik awal', 'Pengali Lagrange C1'],
    9: ['Kenapa. IPOPT', 'Empat cek.', '2. Potongan sepanjang', '3. Sudut C1', 'FIG', 'Kepekaan terhadap',
        'Titik Statoil.', 'Batas. Cek ini'],
    10: ['Self-optimizing control is when', 'Loss:', 'Identify active', 'Satu batas aktif', 'Uji. 27 kasus',
         'Matriks sensitivitas optimal', 'Nullspace.', 'Kesimpulan.'],
    11: ['Pasangan.', 'Model orde satu', 'Tuning. SIMC', 'FIG', 'Perbandingan.'],
    12: ['Semua angka yang dimasukkan', 'Paling perlu dicek'],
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
