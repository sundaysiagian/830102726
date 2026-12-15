"""Checkpoint document for the stream and unit map (Bahasa Indonesia), from stream_map.json.
Run from the repository root after stream_map.py and draw_pid.py:
    python3 -I equipment/00-plant-map/make_doc.py
Output: equipment/00-plant-map/peta-aliran-system25.pdf (xelatex) and stream_map.md."""
import json, pathlib, re, subprocess

HERE = pathlib.Path(__file__).resolve().parent
sm = json.loads((HERE / 'stream_map.json').read_text(encoding='utf8'))
ST, UN = sm['streams'], sm['units']

def idn(v, n=2):
    """Indonesian number format: thousands '.', decimals ','."""
    s = f'{abs(v):,.{n}f}'.replace(',', '_').replace('.', ',').replace('_', '.')
    return ('−' if v < 0 and float(f'{abs(v):.{n}f}') != 0 else '') + s

def idn_text(t):
    def rep(m):
        a, b = m.group(1), m.group(2)
        neg = a.startswith('-')
        a = a.lstrip('-')
        zero = int(a) == 0 and int(b) == 0
        a = f'{int(a):,}'.replace(',', '.')
        return ('−' if neg and not zero else '') + a + ',' + b
    t = re.sub(r'(?<![\w.,])(-?\d+)\.(\d+)', rep, t)
    return t.replace('-(', '−(').replace('(-', '(−')

def tex(t):
    t = str(t)
    for a, b in [('\\', r'\textbackslash{}'), ('&', r'\&'), ('%', r'\%'), ('$', r'\$'), ('#', r'\#'), ('_', r'\_'), ('{', r'\{'), ('}', r'\}'), ('~', r'\textasciitilde{}'), ('^', r'\textasciicircum{}')]:
        t = t.replace(a, b)
    return t

def comp(z): return ' / '.join(idn(v, 4) for v in z)

# ------------------------------------------------------------------ text blocks
EVID = {
    'D1': 'Basis Statoil (Jensen 2003, Tabel E.5) mencantumkan PR cair sebagai aliran panas di tahap NG1A, 1.606.918 kg/jam dari 12 ke −21 °C, dan di NG1B, 551.308 kg/jam dari −21 ke −53 °C. Data ini mendukung jalur v10. Fungsi pr-aux1/pr-aux2 tetap perlu dikonfirmasi.',
}
FIND = ('Tabel E.5 (Jensen 2003, basis Statoil) tidak menutup neraca massa PR. Di NG1A masuk 1.606.918 kg/jam PR cair dan 969.466 kg/jam menguap, '
        'jadi tersisa 637.452 kg/jam; yang masuk NG1B hanya 551.308 kg/jam (selisih 86.144 kg/jam). Di NG1B 551.308 kg/jam masuk dan 505.572 kg/jam menguap '
        '(selisih 45.736 kg/jam). Total sekitar 131.880 kg/jam, kira-kira 8,2 % sirkulasi PR, keluar dari rangkaian precooler. Selisih ini cocok dengan garis P&ID '
        '"PR ke sistem lain (refrigeran ke heat exchanger 26-/27-)" (S32). Ini interpretasi, belum dikonfirmasi; relevan untuk pertanyaan outlet loop PR.')
QUEST = [
    'Garis P&ID: apakah setiap aliran S01–S63 sudah keluar dari unit dan masuk ke unit yang benar? Terutama distribusi PR cair (S14–S25), titik masuk make-up System 27 (S34, di header uap LP sebelum pr-sd-lp) dan garis PR ke sistem 26/27 (S32).',
    'D1: jalur PR cair. Usul: ikuti v10 (PR cair didinginkan di pc-ref), karena didukung Tabel E.5 basis Statoil. pr-aux1/pr-aux2 ditanyakan ke Pak Risvan.',
    'D2: umpan td2. Usul: tetap seperti v10 (cairan dari seksi LP) sampai ada konfirmasi; dampak alternatif dihitung di kartu td2.',
    'D3: superheat 10 K di keluaran PR (asumsi Jensen & Skogestad 2006) dipertahankan di model; drum thermosiphon nyata memberi uap mendekati jenuh. Ini dicatat di kartu td1–td4 dan pr-sd.',
    'D5: expander SR di luar basis terpadu (semua lewat bypass), seperti v10. Bila expander dimasukkan, daya kompresi SR turun dan suhu SR setelah ekspansi lebih rendah.',
    'Suhu gas umpan masuk 40 °C (asumsi equipment 01) untuk feed-sw.',
]
INTRO = ('Dokumen ini memetakan setiap garis pada P&ID System 25 yang sudah ditinjau menjadi satu aliran bernomor (S01–S63), '
         'lengkap dengan unit asal dan unit tujuan (id P&ID), tekanan, suhu, fasa, fraksi uap, laju molar dan massa, komposisi, dan entalpi. '
         'Setiap posisi P&ID mendapat aliran masuk dan keluarnya beserta neraca yang ditulis dengan angka. '
         'Angka berasal dari titik optimum mode I model v10 (Peng–Robinson, skala Hammerfest, komposisi refrigeran tetap), '
         'dihitung ulang dengan paket sifat fisik yang sama. Peta ini menjadi langkah 1–2 (informasi masukan dan keluaran) untuk setiap alat, '
         'dan dasar untuk menambahkan komposisi lewat ratio control.')
bal = sm['balance']

# ------------------------------------------------------------------ LaTeX
L = []
w = L.append
w(r'''\documentclass[9pt,a4paper,landscape]{extarticle}
\usepackage{fontspec}
\setmainfont{DejaVu Serif}\setsansfont{DejaVu Sans}
\newfontfamily\tabfont{DejaVu Sans Condensed}
\usepackage[margin=1.3cm,top=1.2cm,bottom=1.3cm]{geometry}
\usepackage{longtable,booktabs,array,xcolor,colortbl,graphicx,enumitem}
\usepackage[hidelinks]{hyperref}
\setlength{\parindent}{0pt}\setlength{\parskip}{4pt}
\setlist{itemsep=1pt,topsep=2pt}
\renewcommand{\arraystretch}{1.08}
\setlength{\LTpre}{2pt}\setlength{\LTpost}{2pt}
\definecolor{ng}{HTML}{8F8800}\definecolor{pr}{HTML}{2238B8}\definecolor{lr}{HTML}{8B2C95}\definecolor{sr}{HTML}{CF2B2B}\definecolor{st}{HTML}{1D8F99}
\begin{document}
{\Large\bfseries Peta aliran dan unit System 25: P\&ID yang sudah ditinjau, angka model v10}\\[2pt]
TA2627.01.038 · LNG Control · basis: \texttt{model/v10/results/mode\_I.json} (Peng--Robinson) · dihasilkan oleh \texttt{equipment/00-plant-map/}
\par\medskip
''')
w(tex(INTRO) + '\n\n')
w(r'\textbf{Hasil utama.} ' + tex(
    f'Neraca energi seluruh kilang menutup: panas ke air laut dari cooler refrigeran {idn(bal["Q_sea_refrigerant_coolers_MW"],3)} MW = daya kompresor '
    f'{idn(bal["W_MW"],3)} MW + panas yang diambil dari gas (12 °C ke −155 °C) {idn(bal["Q_from_NG_MW"],3)} MW; sisa {idn(bal["residual_MW"],4)} MW. '
    f'Setiap neraca unit menutup dan sama dengan duty v10. Biaya J = {idn(sm["cost"]["I"],2)} USD/jam pada daya {idn(bal["W_MW"],3)} MW. '
    'Ada sembilan perbedaan antara P&ID dan model v10 (D1–D9); semuanya ditulis di bagian 5, tidak disembunyikan.') + '\n\n')
w(r'\textbf{Cara membaca.} Fasa: V uap, L cair, 2P dua fasa (β = fraksi uap molar). Komposisi dalam fraksi mol N$_2$/C$_1$/C$_2$/C$_3$. '
  r'Entalpi relatif terhadap gas ideal pada 298,15 K (acuan model); hanya selisihnya yang bermakna. Tekanan absolut. '
  r'Warna id unit di gambar: biru = 12 langkah penuh, abu = langkah 1--3 dan cek, jingga = fungsi belum dikonfirmasi.' + '\n')
w(r'\section*{Yang perlu dicek (checkpoint 1)}' + '\n')
w(r'\begin{enumerate}[leftmargin=14pt]' + '\n')
for q in QUEST:
    w(r'\item ' + tex(q) + '\n')
w(r'\end{enumerate}' + '\n')
w(r'\textbf{Temuan untuk outlet PR (rincian di bagian 5).} ' + tex(FIND) + '\n')
w(r'\section*{Apakah angkanya wajar untuk kilang nyata?}' + '\n')
w(r'{\small\begin{longtable}{@{}>{\raggedright\arraybackslash}p{7cm}>{\raggedright\arraybackslash}p{6.5cm}>{\raggedright\arraybackslash}p{10cm}@{}}\toprule Besaran & Model (peta ini) & Data publik\\\midrule' + '\n')
for a_, b_, c_ in sm['plausibility']:
    w(' & '.join(tex(idn_text(x)) for x in (a_, b_, c_)) + r'\\' + '\n')
w(r'\bottomrule\end{longtable}}' + '\n')
w(tex('Produksi model 627 t/jam setara 5,49 Mt per tahun pada 8760 jam; 4,3 Mtpa tercapai pada sekitar 6857 jam operasi. Laju umpan 627.101 kg/jam berasal dari basis desain Statoil (Jensen 2003).') + '\n')
# figure
w(r'\newpage\section*{1. P\&ID dengan nomor aliran}' + '\n')
w(r'\begin{center}\includegraphics[width=\linewidth,height=0.86\textheight,keepaspectratio]{pid_streams.pdf}\end{center}' + '\n')
# stream table
w(r'\newpage\section*{2. Tabel aliran}' + '\n')
w(r'{\tabfont\scriptsize' + '\n')
w(r'\begin{longtable}{@{}l>{\raggedright\arraybackslash}p{4.3cm}>{\raggedright\arraybackslash}p{5.1cm}rrlrrlr>{\raggedright\arraybackslash}p{3.0cm}@{}}' + '\n')
head = r'\toprule ID & Nama & Dari → Ke & P (bar) & T (°C) & Fasa (β) & F (mol/s) & m (kg/s) & N$_2$ / C$_1$ / C$_2$ / C$_3$ & h (kJ/mol) & Catatan\\\midrule'
w(head + r'\endfirsthead' + head + r'\endhead\bottomrule\endfoot' + '\n')
COL = {'ng': 'ng', 'pr': 'pr', 'lr': 'lr', 'sr': 'sr', 's27': 'st'}
for s in ST:
    c = COL[s['cycle']]
    ph = '' if s['phase'] is None else (s['phase'] if s['phase'] != '2P' else f'2P ({idn(s["vf"],3)})')
    row = [r'\textcolor{' + c + r'}{\textbf{' + s['id'] + '}}', tex(s['name']), tex(f'{s["from_"]} → {s["to"]}'),
           '' if s['P'] is None else idn(s['P'], 3), '' if s['T'] is None else idn(s['T'], 2), ph,
           idn(s['F'], 1), idn(s['m'], 2), comp(s['z']), '' if s['H'] is None else idn(s['H'], 3), tex(s['note'])]
    w(' & '.join(row) + r'\\' + '\n')
w(r'\end{longtable}}' + '\n')
# unit table
w(r'\newpage\section*{3. Tabel unit (posisi P\&ID)}' + '\n')
w(r'{\tabfont\scriptsize' + '\n')
w(r'\begin{longtable}{@{}>{\raggedright\arraybackslash}p{1.9cm}>{\raggedright\arraybackslash}p{5.0cm}>{\raggedright\arraybackslash}p{3.4cm}>{\raggedright\arraybackslash}p{2.6cm}>{\raggedright\arraybackslash}p{3.0cm}>{\raggedright\arraybackslash}p{8.0cm}@{}}' + '\n')
head = r'\toprule Id & Unit & Masuk & Keluar & Lingkup & Model v10\\\midrule'
w(head + r'\endfirsthead' + head + r'\endhead\bottomrule\endfoot' + '\n')
for u in UN:
    w(' & '.join([r'\textbf{' + tex(u['id']) + '}', tex(u['name']), tex(', '.join(u['ins'])), tex(', '.join(u['outs'])), tex(u['scope']), tex(u['model'])]) + r'\\' + '\n')
w(r'\end{longtable}}' + '\n')
# unit balances
w(r'\newpage\section*{4. Neraca setiap unit, ditulis dengan angka}' + '\n')
w(r'{\small' + '\n')
for u in UN:
    w(r'\textbf{' + tex(u['id']) + '} · ' + tex(u['name']) + r'\\' + '\n')
    w(r'\begin{itemize}[leftmargin=12pt]' + '\n')
    for cl in u['calc']:
        w(r'\item ' + tex(idn_text(cl)) + '\n')
    w(r'\end{itemize}' + '\n')
w('}\n')
# differences
w(r'\newpage\section*{5. Perbedaan P\&ID dan model v10}' + '\n')
w(r'\begin{itemize}[leftmargin=14pt]' + '\n')
for k, v in sm['differences'].items():
    extra = (' ' + EVID[k]) if k in EVID else ''
    w(r'\item \textbf{' + k + '.} ' + tex(v + extra) + '\n')
w(r'\end{itemize}' + '\n')
w(r'\textbf{Temuan untuk outlet PR.} ' + tex(FIND) + '\n')
# assumptions
w(r'\section*{6. Asumsi yang hanya dipakai di peta ini}' + '\n')
w(r'{\small\begin{longtable}{@{}l>{\raggedright\arraybackslash}p{2.6cm}l>{\raggedright\arraybackslash}p{16cm}@{}}\toprule Besaran & Nilai & Status & Dasar\\\midrule' + '\n')
for k, a in sm['assumptions'].items():
    w(' & '.join([tex(k), tex(idn_text(str(a['value']))), tex(a['status']), tex(a['basis'])]) + r'\\' + '\n')
w(r'\bottomrule\end{longtable}}' + '\n')
w(tex('Parameter lain (ηs 0,82, pressure drop 0,5/0,5/0,2 bar, superheat 10 K, Tsw keluar 12 °C, batas UA, rating motor 65/32/65 MWe, konstanta biaya) adalah parameter model v10, dengan sumber di model/v10/REPORT-handover.md dan CONTEXT.md §10. Sumbernya diberikan lagi per unit di kartu langkah 1–3.') + '\n')
w(r'\end{document}' + '\n')
(HERE / 'peta-aliran-system25.tex').write_text(''.join(L), encoding='utf8')
for _ in range(2):
    p = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', 'peta-aliran-system25.tex'], cwd=HERE, capture_output=True, text=True)
    if p.returncode:
        print(p.stdout[-3000:]); raise SystemExit('xelatex failed')
for ext in ('aux', 'log', 'out'):
    (HERE / f'peta-aliran-system25.{ext}').unlink(missing_ok=True)

# ------------------------------------------------------------------ markdown (plain text for readers without PDF)
M = ['# Peta aliran dan unit System 25 (P&ID yang sudah ditinjau, angka model v10)', '',
     'PDF: `peta-aliran-system25.pdf`. Gambar: `pid_streams.png`. Data: `stream_map.json`, `streams.csv`, `units.csv`. Dihasilkan oleh `stream_map.py`, `draw_pid.py`, `make_doc.py` (jalankan dari root repo dengan `python3 -I`).', '',
     INTRO, '', '## Aliran', '', '| ID | Nama | Dari → Ke | P bar | T °C | Fasa (β) | F mol/s | m kg/s | N2/C1/C2/C3 | h kJ/mol | Catatan |', '|---|---|---|---|---|---|---|---|---|---|---|']
for s in ST:
    ph = '' if s['phase'] is None else (s['phase'] if s['phase'] != '2P' else f'2P ({idn(s["vf"],3)})')
    M.append(f'| {s["id"]} | {s["name"]} | {s["from_"]} → {s["to"]} | {"" if s["P"] is None else idn(s["P"],3)} | {"" if s["T"] is None else idn(s["T"],2)} | {ph} | {idn(s["F"],1)} | {idn(s["m"],2)} | {comp(s["z"])} | {"" if s["H"] is None else idn(s["H"],3)} | {s["note"]} |')
M += ['', '## Unit', '']
for u in UN:
    M.append(f'**{u["id"]}**, {u["name"]}. Masuk {", ".join(u["ins"]) or "-"}; keluar {", ".join(u["outs"]) or "-"}. Lingkup: {u["scope"]}. {u["model"]}')
    for cl in u['calc']: M.append(f'- {idn_text(cl)}')
    M.append('')
M += ['## Perbedaan P&ID dan model v10', ''] + [f'- **{k}.** {v}' + ((' ' + EVID[k]) if k in EVID else '') for k, v in sm['differences'].items()]
M += ['', '**Temuan untuk outlet PR.** ' + FIND, '', '## Kewajaran', '', '| Besaran | Model | Data publik |', '|---|---|---|'] + [f'| {idn_text(a)} | {idn_text(b)} | {idn_text(c)} |' for a, b, c in sm['plausibility']]
M += ['', '## Yang perlu dicek (checkpoint 1)', ''] + [f'{i+1}. {q}' for i, q in enumerate(QUEST)]
(HERE / 'stream_map.md').write_text('\n'.join(M) + '\n', encoding='utf8')
print('ok')
