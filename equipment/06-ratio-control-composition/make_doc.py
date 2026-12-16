"""Checkpoint-2 document (Bahasa Indonesia): refrigerant composition as an operating variable, ratio
controls FF-1, FF-2, FF-3, Pak Risvan's steps 1-12 for the three loop subsystems.
Run from the repository root after model/v10/composition_run.py and plots.py:
    python3 -I equipment/06-ratio-control-composition/make_doc.py
Output: komposisi-refrigeran.pdf (xelatex) and summary.json in this folder."""
import json, pathlib, subprocess
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
RES = HERE.parents[1] / 'model' / 'v10' / 'results'
def load(k):
    f = RES / f'composition_{k}.json'
    return json.loads(f.read_text()) if f.exists() else None

COMP = ['N2', 'C1', 'C2', 'C3']
LOOPS = ('pr', 'lr', 'sr')
NM = {'pr': 'PR', 'lr': 'LR', 'sr': 'SR'}

def idn(v, n=2, sign=False):
    s = f'{abs(v):,.{n}f}'.replace(',', '_').replace('.', ',').replace('_', '.')
    neg = v < 0 and float(f'{abs(v):.{n}f}') != 0
    return ('−' if neg else ('+' if sign and float(f'{abs(v):.{n}f}') != 0 else '')) + s

def zs(z, c):
    return '/'.join(idn(v, 4) for v in z if v > 0) if c else '/'.join(idn(v, 4) for v in z)

def good(p):
    if not p or not p.get('ok'): return False
    if p.get('valid'): return True
    return not p.get('mismatch') and abs(p.get('dW_kW', 9)) < 1 and p.get('prLiq') == '2P'

# ------------------------------------------------------------------ numbers
G, MK = load('grid'), load('makeup')
CL, CS, CP = load('contour_lr'), load('contour_sr'), load('curve_pr')
OPT = {k: load(f'opt_{k}') for k in ('pr', 'lr', 'sr', 'all')}
DI = [load('dist_0'), load('dist_1')]
J0 = G['nominal']['J']; W0 = G['nominal']['W_MW']; z0 = G['z0']
best = {k: (o['hist'][-1] if o and o['hist'] else None) for k, o in OPT.items()}
dJ = {k: b['J'] - J0 for k, b in best.items() if b}
dW = {k: b['W_MW'] - W0 for k, b in best.items() if b}

def swaprow(c, up):
    r = [r for r in G['swaps'] if r['loop'] == c and r['up'] == up][0]
    P = r['points']
    v = {float(k): p['J'] - J0 for k, p in P.items() if good(p)}
    return r['down'], v
def cpt(d, a, b):
    q = [p for p in d['points'] if abs(p['a'] - a) < 1e-9 and abs(p['b'] - b) < 1e-9 and good(p)]
    return q[0]['J'] - d['J0'] if q else None
def ppt(a):
    q = [p for p in CP['points'] if abs(p['a'] - a) < 1e-9 and good(p)]
    return q[0]['J'] - CP['J0'] if q else None
# +-1 %-point from the continuation grids (contours, PR curve), +-0.5 %-point from the direct runs
ONE = {('pr', 'C3'): (ppt(-0.01), ppt(0.01)), ('lr', 'C1'): (cpt(CL, -0.01, 0), cpt(CL, 0.01, 0)),
       ('lr', 'C3'): (cpt(CL, 0, -0.01), cpt(CL, 0, 0.01)), ('sr', 'N2'): (cpt(CS, -0.01, 0), cpt(CS, 0.01, 0)),
       ('sr', 'C2'): (cpt(CS, 0, -0.01), cpt(CS, 0, 0.01))}
grad = []
for c, up in (('pr', 'C3'), ('lr', 'C1'), ('lr', 'C3'), ('sr', 'N2'), ('sr', 'C2')):
    down, v = swaprow(c, up)
    m1, p1 = ONE[(c, up)]
    grad.append((c, up, down, m1, v.get(-0.005), v.get(0.005), p1))

mk = {}
for r in MK['directions']:
    pts = {p['theta']: p for p in r['points'] if good(p)}
    mk[r['tag']] = dict(loop=r['loop'], source=r['source'], direction=r['direction'], pts=pts)

def contour_best(d):
    P = [p for p in d['points'] if good(p)]
    b = min(P, key=lambda p: p['J'])
    return b['a'], b['b'], b['J'] - d['J0'], len(P), len(d['points'])
cbl, cbs = contour_best(CL), contour_best(CS)
Pp = [p for p in CP['points'] if good(p)]
cbp = min(Pp, key=lambda p: p['J'])

rows = []
for D in DI:
    if D: rows += D['rows']
order = ['nominal', 'Tsw-3', 'Tsw+3', 'feed-5', 'feed+5', 'Tin-5', 'Tin+5', 'N2+0.5', 'N2-0.5']
rows.sort(key=lambda r: order.index(r['tag']) if r['tag'] in order else 99)
FIX = load('zfix')
fixJ = {r['tag']: r['J'] for r in FIX['rows'] if r.get('ok')} if FIX else {}

summary = dict(J0=J0, W0=W0, dJ=dJ, dW=dW, z_opt={k: b['z'] for k, b in best.items() if b},
               makeup_per_0p1pct={t: (v['pts'][0.001]['J'] - J0) if 0.001 in v['pts'] else None for t, v in mk.items()},
               contour_best=dict(lr=cbl, sr=cbs, pr=(cbp['a'], cbp['J'] - J0)))
(HERE / 'summary.json').write_text(json.dumps(summary, indent=1))

# ------------------------------------------------------------------ text
DLAB = {'nominal': 'nominal', 'Tsw-3': 'air laut −3 K', 'Tsw+3': 'air laut +3 K', 'feed-5': 'umpan −5 \\%',
        'feed+5': 'umpan +5 \\%', 'Tin-5': 'suhu umpan −5 K', 'Tin+5': 'suhu umpan +5 K',
        'N2+0.5': 'N2 umpan +0,5 \\%-poin', 'N2-0.5': 'N2 umpan −0,5 \\%-poin'}

L = []
w = L.append
w(r'''\documentclass[10pt,a4paper]{extarticle}
\usepackage{fontspec}
\setmainfont{DejaVu Serif}\setsansfont{DejaVu Sans}
\newfontfamily\tabfont{DejaVu Sans Condensed}
\usepackage[margin=1.8cm,top=1.6cm,bottom=1.8cm]{geometry}
\usepackage{booktabs,array,xcolor,graphicx,enumitem,amsmath,caption,float}
\renewcommand{\figurename}{Gambar}\renewcommand{\tablename}{Tabel}
\usepackage[hidelinks]{hyperref}
\captionsetup{font=small,labelfont=bf}
\setlist{itemsep=1pt,topsep=2pt,leftmargin=14pt}
\setlength{\parskip}{3pt}\setlength{\parindent}{0pt}
\renewcommand{\arraystretch}{1.12}
\begin{document}
{\Large\bfseries Komposisi refrigeran sebagai variabel operasi: ratio control FF-1, FF-2 dan FF-3}\\[2pt]
{\small TA2627.01.038 · LNG Control — System 25 Hammerfest LNG, model v10 (Peng–Robinson, mode I, UA tetap) — 16 Desember 2026}
\vspace{4pt}\hrule\vspace{6pt}
''')

w(r'\section*{1. Ringkasan}')
w(r'Dokumen ini menjawab tiga pertanyaan. Pertama, ke arah mana komposisi tiap refrigeran (PR, LR, SR) harus bergerak '
  r'agar biaya operasi $J$ (bahan bakar dan CO\textsubscript{2}, USD/jam) turun, bila variabel operasi cepat dioptimalkan ulang '
  r'di setiap komposisi. Kedua, berapa besar penurunannya. Ketiga, apakah arah itu dapat dicapai dengan tiga ratio control '
  r'make-up pada P\&ID (FF-1, FF-2, FF-3). Setiap titik dihitung dengan model v10 yang dibangun ulang pada komposisi titik itu, '
  r'lalu dicek terhadap flash situs dengan paket sifat fisik yang sama.')
w(r'\begin{itemize}')
w(rf'\item \textbf{{Basis}} (komposisi Jensen 2003, basis Statoil): $J^*$ = {idn(J0)} USD/jam, $W$ = {idn(W0, 3)} MW.')
w(rf'\item \textbf{{Arah turun: refrigeran lebih berat di ketiga loop}} — PR lebih banyak C3, LR lebih sedikit C1 dan lebih banyak C3, '
  rf'SR lebih sedikit N2 dan lebih banyak C2 (Tabel \ref{{t:swap}}, Gambar \ref{{f:pr}} dan \ref{{f:cont}}). Arah ini sama dengan optimum Jensen \& Skogestad (2006).')
w(rf'\item \textbf{{Optimum komposisi}} (tiga loop bebas, hanya komponen yang sudah ada di tiap loop): $J^*$ = {idn(best["all"]["J"])} USD/jam, '
  rf'yaitu {idn(dJ["all"], 1, True)} USD/jam ({idn(100 * dJ["all"] / J0, 2, True)} \%), $W$ = {idn(best["all"]["W_MW"], 3)} MW '
  rf'({idn(dW["all"], 3, True)} MW). Per loop: PR {idn(dJ["pr"], 1, True)}, LR {idn(dJ["lr"], 1, True)}, SR {idn(dJ["sr"], 1, True)} USD/jam; '
  rf'jumlahnya {idn(dJ["pr"] + dJ["lr"] + dJ["sr"], 1, True)} USD/jam. '
  + (r'Jumlah itu dekat dengan optimum gabungan, jadi biaya ketiga loop hampir terpisah terhadap komposisi.'
     if abs(dJ["pr"] + dJ["lr"] + dJ["sr"] - dJ["all"]) < 0.1 * abs(dJ["all"]) else
     rf'Optimum gabungan lebih kecil daripada jumlah per loop (selisih {idn(abs(dJ["pr"] + dJ["lr"] + dJ["sr"] - dJ["all"]), 1)} USD/jam): '
     r'komposisi ketiga loop saling memengaruhi, jadi komposisi dioptimasi bersama, bukan per loop.'))
w(rf'\item \textbf{{Ketiga sumber make-up pada P\&ID kaya metana}}: NG untuk FF-1 dan FF-2, produk cair tanpa N2 dari System 27 untuk FF-3. '
  rf'Dengan outlet yang mengeluarkan refrigeran berkomposisi loop, setiap make-up menggeser loop ke arah metana dan menaikkan $J$: '
  rf'per 0,1 \% inventori yang diganti, FF-3 {idn(mk["FF-3"]["pts"][0.001]["J"] - J0, 2, True)}, FF-1 {idn(mk["FF-1"]["pts"][0.001]["J"] - J0, 2, True)}, '
  rf'FF-2 {idn(mk["FF-2"]["pts"][0.001]["J"] - J0, 2, True)} USD/jam (Gambar \ref{{f:mk}}).')
w(r'\item \textbf{Konsekuensi untuk ratio control}: setpoint optimal ketiganya adalah make-up minimum, cukup untuk mengganti kehilangan '
  r'refrigeran (batasan $\theta \ge 0$ aktif). Komposisi optimum yang lebih berat dicapai lewat jalur lain: etana dan propana '
  r'diproduksi di lokasi (System 26; Bellona 2020, Offshore Magazine), nitrogen dari unit pemisah udara (OGJ 2007), dan loop '
  r'refrigeran campuran lazim punya katup make-up komponen serta katup vent dan drain (paten US 10\,215\,487, US 12\,253\,306, '
  r'US 12\,050\,057). Pemakaian C2/C3 System 26 untuk make-up refrigeran adalah inferensi {[ASUMSI]}.')
vals = [v for r in rows for v in (r.get('dJdtheta_per_0p1pct') or {}).values()]
nnone = sum(v is None for v in vals); allpos = all(v > 0 for v in vals if v is not None)
assert allpos, 'a make-up direction lowers J under some disturbance: rewrite the summary'
w(rf'\item \textbf{{Gangguan}} ({len(rows)} kasus, Tabel \ref{{t:dist}}): kenaikan $J$ akibat make-up positif di semua {len(vals) - nnone} titik yang konvergen '
  + (rf'({nnone} titik tidak konvergen)' if nnone else '') + r', jadi make-up minimum tetap optimal. Lapisan SOC cepat v10 dirancang pada komposisi basis; '
  r'bila komposisi digeser ke optimum, lapisan itu dihitung ulang pada komposisi baru.')
w(r'\end{itemize}')

# ---------------- section 2: model
w(r'\section*{2. Model komposisi (langkah 1–3)}')
w(r'\textbf{Neraca inventori satu loop.} Untuk inventori $M$ (mol), make-up $m$ dari sumber berkomposisi $z$ dan outlet $b$ berkomposisi $w$:')
w(r'\[ \frac{dM}{dt} = m - b, \qquad \frac{d(Mx)}{dt} = m\,z - b\,w. \]')
w(r'Bila outlet berkomposisi loop ($w = x$) dan $m = b$, komposisi bergerak lurus ke arah sumber: '
  r'$x(t) = z + (x_0 - z)\,e^{-m t / M}$. Pergeseran ini ditulis dengan satu bilangan per ratio control,')
w(r'\[ x = x_0 + \theta\,(z - x_0), \qquad \theta = 1 - e^{-m t/M} \in [0, 1], \]')
w(r'dengan $\theta$ bagian inventori loop yang sudah digantikan oleh make-up. Ratio control mengatur $m$ terhadap sirkulasi loop; '
  r'$\theta$ adalah akibat kumulatifnya. Pada keadaan tunak tanpa make-up ($\theta = 0$) komposisi tetap $x_0$.')
w(r'\textbf{Biaya pada komposisi tertentu.} $J^*(x)$ adalah minimum $J$ terhadap variabel operasi cepat v10 (suhu NG di batas '
  r'Tng1–Tng4 dan tekanan siklus PR, LR, SR; laju alir refrigeran mengikuti), dengan komposisi tetap $x$ dan batasan v10: '
  r'UA tiap seksi $\le 1{,}08\times$ UA desain, $\Delta T_\text{min} \ge 2$ K, daya motor $\le 65/32/65$ MWe, PR terkondensasi '
  r'penuh di keluaran kondensor, $T_\text{LNG} \le -155$ °C. Model dibangun ulang di setiap komposisi (fasa tiap blok dari flash situs '
  r'pada titik awal), lalu diselesaikan dengan IPOPT. Bila sebuah blok melewati batas fasa, blok itu dijaga di fasanya (guard) '
  r'dan dicoba dilepas ke dua fasa; hasil yang dipakai adalah yang valid dan termurah. Titik awal setiap komposisi adalah titik '
  r'optimum komposisi tetangganya (kontinuasi).')
w(r'\textbf{Valid} berarti: setiap blok sesuai flash situs, PR cair di keluaran kondensor, dan daya model sama dengan simulasi situs '
  r'(selisih $< 1$ kW). Titik yang hanya ditandai karena PR tepat di titik gelembung (batasan pr.cond aktif) dihitung valid.')

w(r'\begin{table}[H]\centering\small\tabfont')
w(r'\caption{Sumber make-up (langkah 1) dan outlet (langkah 2). Laju make-up di basis v10 nol (D7, peta aliran).}')
w(r'\begin{tabular}{@{}p{1.2cm} p{4.4cm} p{4.4cm} p{3.6cm} p{2.2cm}@{}}\toprule')
w(r'Ratio control & Sumber (aliran) & Komposisi N2/C1/C2/C3 & Masuk ke & Outlet \\ \midrule')
w(rf'FF-1 & NG setelah precooling (S05, −52,4 °C, 61,0 bar) & {zs(MK["directions"][1]["source"], False)} & jalur LR sebelum LCHX (S06) & belum diketahui \\')
w(rf'FF-2 & NG cair sebelum SCHX (S08, −85,0 °C, 60,5 bar) & {zs(MK["directions"][2]["source"], False)} & jalur SR sebelum SCHX (S09) & belum diketahui \\')
w(rf'FF-3 & System 27, produk tanpa N2 (S33) & {zs(MK["directions"][0]["source"], False)} & header uap PR LP (S34) & kandidat S32 \\')
w(r'\bottomrule\end{tabular}')
w(r'\end{table}')
w(r'Komposisi System 27 mengikuti keterangan Pak Risvan (28 Nov): System 27 adalah nitrogen removal, alirannya produk likuifaksi tanpa '
  r'nitrogen. Di dalam batas model produk berkomposisi sama dengan umpan, jadi komposisinya diambil sebagai umpan v10 tanpa N2 '
  r'[ASUMSI: NRU hanya memisahkan N2]. Untuk FF-1 dan FF-2, komponen yang tidak ada di loop (N2 di LR, C3 di SR) tidak dimasukkan; '
  r'bagiannya di NG di bawah 2 \%. FF-3 membawa C1 ke PR, yang semula hanya C2/C3.')

# ---------------- section 3: variables
w(r'\section*{3. Disturbance, MV, CV, fungsi objektif dan batasan (langkah 4–8)}')
w(r'\begin{table}[H]\centering\small\tabfont')
w(r'\caption{Variabel lapisan komposisi (lambat, jam–hari) di atas lapisan SOC cepat v10 (menit).}')
w(r'\begin{tabular}{@{}p{3.1cm} p{12.6cm}@{}}\toprule')
w(r'Disturbance (4) & laju umpan ($\pm$5 \%), suhu air laut ($\pm$3 K), suhu umpan ($\pm$5 K), fraksi N2 umpan ($\pm$0,5 \%-poin) \\')
w(r'MV (5) & $\theta_1,\theta_2,\theta_3$: make-up FF-1, FF-2, FF-3 (satu katup per jalur). Untuk menilai nilai komposisi itu sendiri '
  r'dipakai juga 5 arah bebas di dalam komponen yang ada: PR C3$\leftrightarrow$C2; LR C1$\leftrightarrow$C2, C3$\leftrightarrow$C2; SR N2$\leftrightarrow$C1, C2$\leftrightarrow$C1 \\')
w(r'CV (6), kandidat & rasio make-up konstan; komposisi loop lewat analyser (fraksi kunci); tekanan isap; selisih suhu ujung hangat; '
  r'kombinasi linear. Dinilai dengan loss (langkah 12) \\')
w(r'Objektif (7) & $J = $ biaya bahan bakar $+$ biaya CO\textsubscript{2} (USD/jam), sama dengan v10: 9 USD/MMBtu, turbin gas 42 \%, motor 97 \%, '
  r'0,05306 t CO\textsubscript{2}/MMBtu, 95,36 USD/t \\')
w(r'Batasan (8) & $\theta_k \ge 0$ (make-up hanya menambah); semua batasan v10 (Bagian 2) \\')
w(r'\bottomrule\end{tabular}\end{table}')

# ---------------- section 4: gradient, contour, IPOPT
w(r'\section*{4. Peta kontur dan optimum IPOPT (langkah 9–11)}')
w(r'Tabel \ref{t:swap} memberi perubahan $J^*$ bila satu komponen ditukar dengan komponen terbesar di loop itu. Untuk setiap arah, '
  r'$J^*$ turun ke sisi yang lebih berat dan naik ke sisi yang lebih ringan. Kenaikan di sisi ringan lebih besar daripada penurunan '
  r'di sisi berat (kurva cembung), terutama untuk C1 di LR dan C2 di SR. Nilai $\pm 1$ \%-poin diambil dari grid kontinuasi '
  r'(Gambar \ref{f:pr}, \ref{f:cont}); nilai $\pm 0{,}5$ \%-poin dari titik yang dihitung langsung dari titik desain.')
w(r'\begin{table}[H]\centering\small\tabfont')
w(r'\caption{$\Delta J^*$ (USD/jam) terhadap basis untuk penukaran komponen (fraksi mol, \%-poin).}\label{t:swap}')
w(r'\begin{tabular}{@{}l l r r r r@{}}\toprule')
w(r'Loop & Komponen naik / turun & $-1$ & $-0{,}5$ & $+0{,}5$ & $+1$ \\ \midrule')
for c, up, down, a, b, cc, d in grad:
    f = lambda v: idn(v, 2, True) if v is not None else '—'
    w(rf'{NM[c]} & {up} / {down} & {f(a)} & {f(b)} & {f(cc)} & {f(d)} \\')
w(r'\bottomrule\end{tabular}\end{table}')

w(r'\begin{figure}[H]\centering\includegraphics[width=0.62\textwidth]{fig_pr_curve.png}'
  r'\caption{PR: $\Delta J^*$ terhadap fraksi C3 (C2 sisanya), LR dan SR tetap pada basis. Bintang: optimum IPOPT dengan komposisi PR bebas.}\label{f:pr}\end{figure}')
w(r'\begin{figure}[H]\centering\includegraphics[width=0.49\textwidth]{fig_contour_lr.png}\hfill\includegraphics[width=0.49\textwidth]{fig_contour_sr.png}'
  r'\caption{Kontur $\Delta J^*$ (USD/jam). Kiri: LR, sumbu perubahan C1 dan C3 (C2 sisanya). Kanan: SR, sumbu perubahan N2 dan C2 (C1 sisanya). '
  r'Loop lain tetap pada basis. Garis hitam: $\Delta J^* = 0$. Panah: arah make-up FF-1 / FF-2 untuk $\theta = 1$ \%.}\label{f:cont}\end{figure}')

w(r'\begin{table}[H]\centering\small\tabfont')
w(r'\caption{Verifikasi IPOPT terhadap grid (langkah 11) dan optimum komposisi.}')
w(r'\begin{tabular}{@{}p{1.5cm} p{2.6cm} r p{6.4cm} r r@{}}\toprule')
w(r'Kasus & Grid terbaik & $\Delta J$ grid & Komposisi optimum IPOPT & $\Delta J^*$ & $\Delta W$ (MW) \\ \midrule')
w(rf'PR saja & C3 {idn(100 * cbp["a"], 0, True)} \%-poin & {idn(cbp["J"] - J0, 1, True)} & PR {zs(best["pr"]["z"]["pr"], True)} & {idn(dJ["pr"], 1, True)} & {idn(dW["pr"], 3, True)} \\')
w(rf'LR saja & C1 {idn(100 * cbl[0], 0, True)}, C3 {idn(100 * cbl[1], 0, True)} & {idn(cbl[2], 1, True)} & LR {zs(best["lr"]["z"]["lr"], True)} & {idn(dJ["lr"], 1, True)} & {idn(dW["lr"], 3, True)} \\')
w(rf'SR saja & N2 {idn(100 * cbs[0], 0, True)}, C2 {idn(100 * cbs[1], 0, True)} & {idn(cbs[2], 1, True)} & SR {zs(best["sr"]["z"]["sr"], True)} & {idn(dJ["sr"], 1, True)} & {idn(dW["sr"], 3, True)} \\')
w(rf'Tiga loop & — & — & PR {zs(best["all"]["z"]["pr"], True)}; LR {zs(best["all"]["z"]["lr"], True)}; SR {zs(best["all"]["z"]["sr"], True)} & {idn(dJ["all"], 1, True)} & {idn(dW["all"], 3, True)} \\')
w(r'\bottomrule\end{tabular}\end{table}')
w(r'Komposisi basis: PR C2/C3 0,7314/0,2686; LR C1/C2/C3 0,0912/0,8756/0,0332; SR N2/C1/C2 0,0743/0,6488/0,2769. '
  r'Optimum Jensen \& Skogestad (2006) untuk model dan batasan mereka: PR 0,377/0,623; LR 0,0402/0,8296/0,1302; SR 0,0455/0,5299/0,4245 '
  r'(nilai dari PDF yang kurang jelas; perlu dicek ke versi penerbit). Arahnya sama; besarnya lebih kecil di v10 karena UA tetap, '
  r'batas motor LR 32 MWe yang aktif, dan batas kondensasi PR. Optimum IPOPT dan titik grid terbaik berada di sel grid yang sama '
  r'untuk ketiga loop; optimum IPOPT sedikit lebih rendah karena tidak terikat jarak grid 1 \%-poin.')

# ---------------- section 5: make-up
w(r'\section*{5. Arah make-up FF-1, FF-2, FF-3}')
w(r'\begin{figure}[H]\centering\includegraphics[width=0.72\textwidth]{fig_makeup.png}'
  r'\caption{$\Delta J^*$ sepanjang arah make-up, outlet berkomposisi loop. Setiap titik dioptimalkan ulang dan dicek valid.}\label{f:mk}\end{figure}')
w(r'\begin{table}[H]\centering\small\tabfont')
w(r'\caption{Perubahan komposisi dan $\Delta J^*$ (USD/jam) per arah make-up.}\label{t:mk}')
w(r'\begin{tabular}{@{}l r l r@{}}\toprule')
w(r'Arah & $\theta$ (\%) & Komposisi loop & $\Delta J^*$ \\ \midrule')
for t in ('FF-3', 'FF-1', 'FF-2'):
    for th in (0.001, 0.005, 0.01, 0.02):
        p = mk[t]['pts'].get(th)
        if not p: continue
        c = mk[t]['loop']
        zz = p['z'][c]
        w(rf'{t} ({NM[c]}) & {idn(100 * th, 1)} & {zs(zz, False)} & {idn(p["J"] - J0, 2, True)} \\')
w(r'\bottomrule\end{tabular}\end{table}')
w(r'FF-3 paling mahal: C1 yang masuk ke PR menaikkan tekanan kondensasi PR, dan batasan pr.cond sudah aktif di basis '
  r'(harga bayangan sekitar 219 USD/jam per bar, STATUS v10). FF-1 dan FF-2 menambah C1 dan mengurangi bagian C2 di kedua loop; '
  r'di SR, N2 ikut turun, tetapi efek C2 lebih besar.')

# ---------------- section 6: outlet
w(r'\section*{6. Outlet dan komposisi yang dapat dicapai}')
w(r'Pada keadaan tunak setiap komponen yang masuk lewat make-up harus keluar lewat outlet: $m\,z = b\,w$. Dengan satu sumber kaya metana, '
  r'rata-rata komposisi yang keluar harus sama dengan komposisi sumber. Akibatnya:')
w(r'\begin{itemize}')
w(r'\item Outlet berkomposisi loop (bocoran seal kompresor, bleed dari header): loop bergerak lurus ke arah sumber; $\theta$ hanya naik. '
  r'Ini asumsi yang dipakai di Bagian 5 {[ASUMSI]}.')
w(r'\item Outlet selektif yang membuang uap dari separator (misalnya uap lr-drum pada basis: C1 0,667, C2 0,332, C3 0,001): '
  r'per mol yang ditukar, NG menambah C1 0,964 dan outlet membuang C1 0,667, jadi C1 di LR tetap naik. Outlet selektif mengubah '
  r'kecepatan dan titik akhir, tidak membalik arah, selama sumbernya NG.')
w(r'\item Arah optimum (lebih berat) memerlukan sumber C2 dan C3. Keduanya diproduksi di lokasi (System 26) dan tidak tergambar pada '
  r'P\&ID System 25 yang ditinjau; jalurnya ke loop refrigeran adalah make-up komponen, dengan vent atau drain sebagai outlet.')
w(r'\end{itemize}')
w(r'Dengan sumber pada P\&ID, $J^*$ minimum terhadap $\theta_1,\theta_2,\theta_3$ berada pada batas $\theta = 0$: batasan aktif. '
  r'Ratio control menjadi pengganti kehilangan inventori, dengan setpoint serendah mungkin. Komposisi optimum diatur lewat make-up '
  r'komponen dan vent/drain, bukan lewat FF-1/FF-2/FF-3.')

# ---------------- section 7: disturbances
w(r'\section*{7. Gangguan dan uji SOC lapisan komposisi (langkah 12)}')
w(r'Untuk setiap gangguan dihitung: $J^*$ pada komposisi basis; $J^*$ dengan komposisi ditahan pada optimum nominal $x^*(0)$; '
  r'$J^*$ dengan komposisi dioptimalkan ulang $x^*(d)$; dan kenaikan $J$ per 0,1 \% make-up di setiap arah, pada komposisi basis.')
w(r'\begin{table}[H]\centering\small\tabfont')
w(r'\caption{Lapisan komposisi di bawah gangguan (USD/jam). Loss = selisih terhadap $x^*(d)$.}\label{t:dist}')
w(r'\begin{tabular}{@{}l r r r r r r r r@{}}\toprule')
w(r'Gangguan & $J^*$ basis & $J^*(x^*(0))$ & $J^*(x^*(d))$ & loss basis & loss $x^*(0)$ & FF-3 & FF-1 & FF-2 \\ \midrule')
for r in rows:
    jb = r['base'].get('J') if good(r['base']) else None
    jo = r['opt'].get('J')
    cz = [v for v in (fixJ.get(r['tag']), r['zfix'].get('J') if good(r['zfix']) else None) if v is not None]
    jz = min(cz) if cz else None      # best valid value at x*(0): continuation or direct start
    if r['tag'] == 'nominal': jz = jo
    th = r.get('dJdtheta_per_0p1pct') or {}
    f = lambda v, n=1, s=False: idn(v, n, s) if v is not None else '—'
    w(rf'{DLAB.get(r["tag"], r["tag"])} & {f(jb)} & {f(jz)} & {f(jo)} & {f(jb - jo if jb and jo else None)} & {f(jz - jo if jz and jo else None)} & '
      rf'{f(th.get("FF-3"), 2, True)} & {f(th.get("FF-1"), 2, True)} & {f(th.get("FF-2"), 2, True)} \\')
w(r'\bottomrule\end{tabular}\end{table}')
lb = [r['base']['J'] - r['opt']['J'] for r in rows if good(r['base']) and r['opt'].get('J')]
lz = []
for r in rows:
    cz = [v for v in (fixJ.get(r['tag']), r['zfix'].get('J') if good(r['zfix']) else None) if v is not None]
    if cz and r['opt'].get('J') and r['tag'] != 'nominal': lz.append(min(cz) - r['opt']['J'])
w(r'Kolom FF-1/FF-2/FF-3: kenaikan $J^*$ per 0,1 \% inventori yang diganti make-up (kemiringan dari $\theta = 0$ ke $0{,}25$ \%). '
  r'Semua positif berarti make-up minimum tetap optimal di bawah gangguan itu.')
w(rf'Komposisi optimum bergeser dengan gangguan. Bila komposisi ditahan pada $x^*(0)$ lewat make-up komponen, loss terhadap $x^*(d)$ '
  rf'adalah {idn(min(lz), 1)}–{idn(max(lz), 1)} USD/jam; yang terbesar untuk laju umpan dan suhu air laut. Menahan komposisi basis kehilangan '
  rf'{idn(min(lb), 1)}–{idn(max(lb), 1)} USD/jam. Jadi bila komposisi dapat diatur, sebagian besar manfaatnya didapat dengan menahan '
  r'$x^*(0)$, dan sisanya memerlukan CV lambat yang mengikuti air laut dan laju umpan (belum dipilih).')

# ---------------- section 8: consequences + questions
w(r'\section*{8. Konsekuensi untuk struktur kontrol}')
w(r'\begin{itemize}')
w(r'\item Ratio control FF-1/FF-2/FF-3 dijaga pada make-up minimum (batasan aktif): pengganti kehilangan inventori.')
w(r'\item Komposisi adalah MV lambat lewat make-up komponen (C2/C3 dari System 26, N2 dari unit pemisah udara) dan vent/drain, bernilai '
  r'sekitar ' + idn(-dJ["all"], 0) + r' USD/jam pada kondisi nominal. Usulan: tahan komposisi di $x^*(0)$ dengan analyser; kolom loss '
  r'$x^*(0)$ di Tabel \ref{t:dist} menunjukkan berapa yang hilang karena komposisi tidak diikutkan pada gangguan.')
w(r'\item Lapisan SOC cepat dirancang pada komposisi basis. Bila komposisi digeser ke $x^*(0)$, CV dan setpoint lapisan cepat dihitung '
  r'ulang pada titik itu.')
w(r'\item Hasil ini untuk model v10 dan asumsinya; ini bukan klaim tentang operasi pabrik Hammerfest.')
w(r'\end{itemize}')

w(r'\section*{9. Pertanyaan untuk checkpoint 2}')
w(r'\begin{enumerate}')
w(r'\item Komposisi aliran System 27 diambil sebagai umpan tanpa N2 (0/0,9636/0,0286/0,0078). Setuju? Peta aliran lama memakai '
  r'0/0,913/0,059/0,028 (umpan Jensen \& Skogestad tanpa N2); peta aliran akan disamakan.')
w(r'\item Outlet tiap loop: asumsi sekarang berkomposisi loop (bocoran/bleed). Apakah ada outlet yang diketahui, misalnya vent uap '
  r'dari drum, atau garis S32 (PR ke sistem 26/27) untuk loop PR?')
w(r'\item C2 dan C3 diproduksi di lokasi (System 26) dan N2 dari unit pemisah udara. Apakah keduanya memang dipakai untuk make-up '
  r'refrigeran di Hammerfest (sumber publik tidak menyebutnya langsung)?')
w(r'\item Untuk B200/B300: ratio control pada make-up minimum (batasan aktif) dan komposisi sebagai MV lambat ke $x^*(0)$ lewat make-up '
  r'komponen dan vent/drain. Setuju?')
w(r'\end{enumerate}')

w(r'\section*{10. Ringkasan angka dan asumsi}')
w(r'\begin{table}[H]\centering\small\tabfont')
w(r'\begin{tabular}{@{}p{7.2cm} p{8.6cm}@{}}\toprule')
for a, b in [
    ('Model', 'v10, Peng–Robinson, mode I, N = 8 interval per seksi, UA $\\le 1{,}08\\times$ desain, $\\Delta T_\\text{min} \\ge 2$ K'),
    ('Basis', f'$J^*$ = {idn(J0)} USD/jam, $W$ = {idn(W0, 3)} MW'),
    ('Optimum tiga loop', f'{idn(dJ["all"], 1, True)} USD/jam ({idn(100 * dJ["all"] / J0, 2, True)} \\%), {idn(dW["all"], 3, True)} MW'),
    ('Optimum per loop', f'PR {idn(dJ["pr"], 1, True)}, LR {idn(dJ["lr"], 1, True)}, SR {idn(dJ["sr"], 1, True)} USD/jam'),
    ('Make-up per 0,1 \\% inventori', f'FF-3 {idn(mk["FF-3"]["pts"][0.001]["J"] - J0, 2, True)}, FF-1 {idn(mk["FF-1"]["pts"][0.001]["J"] - J0, 2, True)}, FF-2 {idn(mk["FF-2"]["pts"][0.001]["J"] - J0, 2, True)} USD/jam'),
    ('{[ASUMSI]} System 27', 'produk tanpa N2 = umpan v10 tanpa N2 (NRU hanya memisahkan N2)'),
    ('{[ASUMSI]} Outlet', 'berkomposisi loop (bocoran seal kompresor atau bleed), $m = b$'),
    ('{[ASUMSI]} Komponen absen', 'N2 di LR dan C3 di SR dari make-up NG diabaikan (< 2 \\% dari NG)'),
    ('Grid', f'LR {cbl[3]}/{cbl[4]} titik valid, SR {cbs[3]}/{cbs[4]}, PR {len(Pp)}/{len(CP["points"])}'),
]:
    w(rf'{a} & {b} \\')
w(r'\bottomrule\end{tabular}\end{table}')
w(r'\small Kode: \texttt{model/v10/composition.py}, \texttt{composition\_run.py}; hasil: \texttt{model/v10/results/composition\_*.json}; '
  r'gambar dan dokumen: \texttt{equipment/06-ratio-control-composition/}.')
w(r'\end{document}')

(HERE / 'komposisi-refrigeran.tex').write_text('\n'.join(L), encoding='utf8')
for _ in range(2):
    p = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', 'komposisi-refrigeran.tex'], cwd=HERE, capture_output=True, text=True)
    if p.returncode:
        print(p.stdout[-3000:]); raise SystemExit('xelatex failed')
print('ok', HERE / 'komposisi-refrigeran.pdf')
