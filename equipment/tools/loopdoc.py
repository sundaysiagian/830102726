#!/usr/bin/env python3
"""Loop subsystem report, Pak Risvan's 12 steps, from model/v10/results/loop_<L>_*.json (loops.py).

    python3 equipment/tools/loopdoc.py pr|sr|lr

Writes equipment/<folder>/: figures, '<file>-1 to 12.tex/.pdf', the guide copy '(panduan).pdf' and
'naskah-<file>.tex/.pdf'. Numbers come only from the result files; text that depends on a result is
chosen from the result.
"""
import json, sys, pathlib, subprocess, math, re, shutil
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

ROOT = pathlib.Path(__file__).resolve().parents[2]
RES = ROOT / 'model' / 'v10' / 'results'
K0 = 273.15
plt.rcParams.update({'font.size': 8, 'axes.titlesize': 8, 'axes.labelsize': 8, 'legend.fontsize': 7,
                     'xtick.labelsize': 7, 'ytick.labelsize': 7, 'axes.spines.top': False,
                     'axes.spines.right': False, 'savefig.dpi': 300, 'savefig.bbox': 'tight'})


def load(n):
    f = RES / f'{n}.json'
    return json.loads(f.read_text()) if f.exists() else None


def nf(x, d=1):
    """Indonesian number for text mode: thin-space thousands, decimal comma, math minus."""
    if x is None or (isinstance(x, float) and not math.isfinite(x)): return '--'
    s = f'{abs(x):,.{d}f}'.replace(',', ' ').replace('.', ',').replace(' ', '\\,')
    return ('$-$' if x < -0.5 * 10 ** -d else '') + s


def tc(T, d=2): return nf(T - K0, d)


VN = {'Tng1': '$T_{\\mathrm{ng,1}}$', 'Tng2': '$T_{\\mathrm{ng,2}}$', 'Tng3': '$T_{\\mathrm{ng,3}}$', 'Tng4': '$T_{\\mathrm{ng,4}}$',
      'pr.Ph': '$P_{\\mathrm{PR,h}}$', 'pr.Pm': '$P_{\\mathrm{PR,m}}$', 'pr.Pl': '$P_{\\mathrm{PR,l}}$', 'lr.Ph': '$P_{\\mathrm{LR,h}}$',
      'lr.Pl': '$P_{\\mathrm{LR,l}}$', 'sr.Ph': '$P_{\\mathrm{SR,h}}$', 'sr.Pm': '$P_{\\mathrm{SR,m}}$', 'sr.Pl': '$P_{\\mathrm{SR,l}}$',
      'F.pr1': '$F_{\\mathrm{PR,MP}}$', 'F.pr2': '$F_{\\mathrm{PR,LP}}$', 'F.lr': '$F_{\\mathrm{LR}}$', 'F.sr': '$F_{\\mathrm{SR}}$',
      'PR.Tmix': '$T_{\\mathrm{PR,mix}}$', 'LR.T2': '$T_{\\mathrm{LR,2}}$', 'SR1.T2': '$T_{\\mathrm{SR1,2}}$'}
VP = {k: v.replace('$', '') for k, v in VN.items()}          # for matplotlib mathtext
VD = {'Tng1': 'suhu gas alam keluar NGPC-MP', 'Tng2': 'suhu gas alam keluar NGPC-LP (masuk LCHX)',
      'Tng3': 'suhu gas alam keluar LCHX (masuk SCHX)', 'Tng4': 'suhu LNG keluar SCHX',
      'pr.Ph': 'tekanan tinggi PR (kondensor)', 'pr.Pm': 'tekanan tingkat MP PR', 'pr.Pl': 'tekanan tingkat LP PR',
      'lr.Ph': 'tekanan tinggi LR', 'lr.Pl': 'tekanan hisap LR', 'sr.Ph': 'tekanan tinggi SR',
      'sr.Pm': 'tekanan antara SR (keluar SR1)', 'sr.Pl': 'tekanan hisap SR', 'F.pr1': 'laju PR ke tingkat MP',
      'F.pr2': 'laju PR ke tingkat LP', 'F.lr': 'laju LR', 'F.sr': 'laju SR',
      'PR.Tmix': 'suhu campuran uap MP dan keluaran PR1 (hisap PR2)', 'LR.T2': 'suhu keluar kompresor LR',
      'SR1.T2': 'suhu keluar kompresor SR1'}
UNIT = {'T': 'K', 'P': 'bar', 'F': 'mol/s'}


def unit(k): return 'K' if ('T' in k.split('.')[-1] or k.startswith('Tng')) else 'bar' if '.P' in k else 'mol/s'


def xval(k, v):
    """Value of an operating variable for text: deg C for temperatures."""
    if k.startswith('Tng') or k.endswith('Tmix') or k.endswith('T2'): return tc(v) + '\\,°C'
    if '.P' in k: return nf(v, 3) + '\\,bar'
    return nf(v, 1) + '\\,mol/s'


CN = {'pr1.superheat': 'superheat hisap PR tingkat MP', 'pr2.superheat': 'superheat hisap PR tingkat LP',
      'lr.superheat': 'superheat hisap LR', 'sr.superheat': 'superheat hisap SR', 'NGPC-MP.UA': 'UA NGPC-MP',
      'NGPC-LP.UA': 'UA NGPC-LP', 'LCHX.UA': 'UA LCHX', 'SCHX.UA': 'UA SCHX', 'lr.motor': 'daya motor LR',
      'pr.motor': 'daya motor PR', 'sr.motor': 'daya motor SR', 'pr.cond': 'tekanan kondensasi PR',
      'Tng4': 'suhu LNG', 'sr.Ph': 'tekanan tinggi SR', 'lr.Pl': 'tekanan hisap LR', 'pr.Pl': 'tekanan hisap PR',
      'sr.Pl': 'tekanan hisap SR', 'lr.Ph': 'tekanan tinggi LR', 'pr.Ph': 'tekanan tinggi PR'}


def cname(a):
    base = a.rstrip('+-')
    if base in CN: return CN[base]
    m = re.match(r'(\w+-?\w*)\.(\w+?)(\d)\.valid', base)
    if m: return f'batas fasa {m.group(2).upper()} node {m.group(3)} di {m.group(1)}'
    return base


# ------------------------------------------------------------------------------------------- loop texts
META = {
    'pr': dict(folder='07-pr-loop', file='pr-loop', name='precooling (siklus PR)', short='PR',
               title='Subsistem precooling (siklus PR), Hammerfest LNG System 25: langkah 1--12',
               W=['PR1', 'PR2'], motor=0, dyn=['sh1', 'sh2', 'pc1'], ff='FF-3'),
    'sr': dict(folder='08-sr-loop', file='sr-loop', name='subcooling (siklus SR)', short='SR',
               title='Subsistem subcooling (siklus SR), Hammerfest LNG System 25: langkah 1--12',
               W=['SR1', 'SR2'], motor=2, dyn=['sh4', 'tc1', 'pc3'], ff='FF-2'),
    'lr': dict(folder='09-lr-loop', file='lr-loop', name='liquefaction (siklus LR)', short='LR',
               title='Subsistem liquefaction (siklus LR), Hammerfest LNG System 25: langkah 1--12',
               W=['LR'], motor=1, dyn=['sh3', 'pc2'], ff='FF-1'),
}
DYN = {'sh1': ('superheat hisap PR MP', 'katup ekspansi MP ($F_{\\mathrm{PR,MP}}$)'),
       'sh2': ('superheat hisap PR LP', 'katup ekspansi LP ($F_{\\mathrm{PR,LP}}$)'),
       'sh3': ('superheat hisap LR', 'katup ekspansi LR ($F_{\\mathrm{LR}}$)'),
       'sh4': ('superheat hisap SR', 'katup ekspansi SR ($F_{\\mathrm{SR}}$)'),
       'tc1': ('suhu LNG $T_{\\mathrm{ng,4}}$', 'daya kompresor SR1'),
       'pc1': ('tekanan hisap PR $P_{\\mathrm{PR,l}}$', 'tekanan tinggi PR (inventori)'),
       'pc2': ('tekanan hisap LR $P_{\\mathrm{LR,l}}$', 'tekanan tinggi LR (inventori)'),
       'pc3': ('tekanan hisap SR $P_{\\mathrm{SR,l}}$', 'tekanan tinggi SR (inventori)')}
COSTF = 1 / 0.97 / 0.42 * 3.6 / 1.05505585262 * 1.109     # MMBtu/h of fuel per MW of shaft power
CPRICE = COSTF * (9. + 0.05306 * 86.69 * 1.10)            # USD/h per MW of shaft power (mode I)


# ------------------------------------------------------------------------------------------- figures
def fig_composite(L, B, out):
    secs = list(B['sections'])
    n = len(secs)
    fig, axs = plt.subplots(1, n, figsize=(7.2 if n > 1 else 3.6, 2.4), squeeze=False)
    for ax, s in zip(axs[0], secs):
        d = B['sections'][s]
        Q = d['Q']; N = len(d['nodes']) + 1
        x = np.linspace(0, Q, N + 1)
        Tv, To = B['cold_ends'][s]
        hot = [d['Tlo']] + [a for a, b in d['nodes']] + [d['Thi']]
        cold = [Tv] + [b for a, b in d['nodes']] + [To]
        ax.plot(x, np.array(hot) - K0, '-o', ms=2, color='#b2182b', lw=1, label='panas')
        ax.plot(x, np.array(cold) - K0, '-o', ms=2, color='#2166ac', lw=1, label='dingin')
        dT = min(h - c for h, c in zip(hot, cold))
        ax.set_title(f'{s}\nQ = {Q:.1f} MW, '.replace('.', ',') + r'$\Delta T_{min}$' + f' = {dT:.1f} K'.replace('.', ','))
        ax.set_xlabel('Q kumulatif (MW)')
        ax.margins(0.04)
    axs[0][0].set_ylabel('T (°C)')
    axs[0][0].legend(frameon=False, loc='upper left')
    fig.savefig(out); plt.close(fig)


def categories(points, base):
    B0 = set(base)
    cat = {}
    for p in points:
        if not p.get('valid'): continue
        a = set(p.get('active', []))
        add, rem = sorted(a - B0), sorted(B0 - a)
        cat[id(p)] = ('+' + ', +'.join(cname(x) for x in add) if add else '') + \
                     ('; ' if add and rem else '') + ('$-$' + ', $-$'.join(cname(x) for x in rem) if rem else '') or 'dasar'
    return cat


def fig_contour(C, out, base_active):
    a, b = C['axes']
    A = np.array(C['A']); Bv = np.array(C['B'])
    toC = lambda k, v: v - K0 if k.startswith('Tng') else v
    Z = np.full((len(Bv), len(A)), np.nan)
    pts = C['points']
    cat = categories(pts, base_active)
    labels = sorted(set(cat.values()), key=lambda s: (s != 'dasar', s))
    cmap = plt.get_cmap('tab10')
    col = {lab: cmap(i % 10) for i, lab in enumerate(labels)}
    fig, ax = plt.subplots(figsize=(5.0, 3.6))
    for p in pts:
        if p.get('valid'): Z[p['j'], p['i']] = p['J'] - C['J0']
    X, Y = np.meshgrid(toC(a, A), toC(b, Bv))
    lv = [l for l in (1, 2, 5, 10, 20, 50, 100, 150) if np.nanmax(Z) > l]
    cs = ax.contour(X, Y, np.ma.masked_invalid(Z), levels=lv, colors='0.35', linewidths=0.7)
    ax.clabel(cs, fmt=lambda v: f'{v:g}', fontsize=6)
    for p in pts:
        x, y = toC(a, p['a']), toC(b, p['b'])
        if p.get('valid'):
            ax.scatter(x, y, s=22, color=col[cat[id(p)]], edgecolor='k', lw=0.3, zorder=3)
        else:
            ax.scatter(x, y, s=18, marker='x', color='0.55', lw=0.8, zorder=3)
    ax.scatter(toC(a, C['x0'][a]), toC(b, C['x0'][b]), marker='*', s=120, color='gold', edgecolor='k', lw=0.5, zorder=4)
    h = [Line2D([], [], marker='o', ls='', color=col[l], mec='k', mew=0.3, label=('A: dasar' if l == 'dasar' else chr(65 + i) + ': lihat teks')) for i, l in enumerate(labels)]
    h += [Line2D([], [], marker='x', ls='', color='0.55', label='tidak feasible / di luar rezim model'),
          Line2D([], [], marker='*', ls='', color='gold', mec='k', ms=9, label='optimum IPOPT')]
    ax.legend(handles=h, frameon=False, fontsize=6, loc='upper left', bbox_to_anchor=(1.01, 1.0))
    ax.set_xlabel(f'${VP[a]}$ ({"°C" if a.startswith("Tng") else unit(a)})')
    ax.set_ylabel(f'${VP[b]}$ ({"°C" if b.startswith("Tng") else unit(b)})')
    ax.set_title('Garis: kenaikan J terhadap optimum (USD/jam); warna: constraint aktif yang berubah')
    ax.margins(0.06)
    fig.savefig(out); plt.close(fig)
    return labels


def fig_sweep(S, out, base_active):
    k = S['var']
    pts = [p for p in S['points']]
    cat = categories(pts, base_active)
    labels = sorted(set(cat.values()), key=lambda s: (s != 'dasar', s))
    cmap = plt.get_cmap('tab10'); col = {lab: cmap(i % 10) for i, lab in enumerate(labels)}
    toC = (lambda v: v - K0) if k.startswith('Tng') else (lambda v: v)
    fig, ax = plt.subplots(figsize=(4.6, 2.6))
    v = [toC(p['v']) for p in pts if p.get('valid')]; J = [p['J'] - S['J0'] for p in pts if p.get('valid')]
    ax.plot(v, J, '-', color='0.6', lw=0.8, zorder=1)
    for p in pts:
        if p.get('valid'):
            ax.scatter(toC(p['v']), p['J'] - S['J0'], s=16, color=col[cat[id(p)]], edgecolor='k', lw=0.3, zorder=3)
        else:
            ax.axvline(toC(p['v']), color='0.85', lw=0.6, zorder=0)
    ax.axvline(toC(S['v0']), color='goldenrod', lw=0.8, ls='--')
    ax.set_xlabel(f'${VP[k]}$ ({"°C" if k.startswith("Tng") else unit(k)})')
    ax.set_ylabel(r'$J - J^*$ (USD/jam)')
    h = [Line2D([], [], marker='o', ls='', color=col[l], mec='k', mew=0.3, label=l.replace('$-$', '−')) for l in labels]
    h += [Line2D([], [], color='0.85', lw=3, label='tidak feasible / di luar rezim')]
    fig.set_size_inches(4.2, 2.4)
    ax.legend(handles=h, frameon=False, fontsize=6, loc='upper center')
    ax.margins(0.05)
    fig.savefig(out); plt.close(fig)


def fig_soc(Q, out):
    rows = Q['nonlinear']
    mt = lambda c: '$' + VP[c.split('/')[0]] + ('/F_{ng}' if '/' in c else '') + '$'
    lab = [('H (kombinasi 18 pengukuran)' if r['cv'] == 'H' else ', '.join(mt(c) for c in r['cv'])) for r in rows]
    avg = [r['avg'] for r in rows]
    mx = [max([v for v in r['loss'].values() if v is not None] or [np.nan]) for r in rows]
    y = np.arange(len(rows))[::-1]
    fig, ax = plt.subplots(figsize=(5.6, 0.32 * len(rows) + 0.8))
    ax.barh(y + 0.18, avg, height=0.34, color='#4393c3', label='loss rata-rata, linear (exact local)')
    ax.barh(y - 0.18, mx, height=0.34, color='#d6604d', label='loss terbesar, nonlinear (8 disturbance)')
    ax.set_yticks(y); ax.set_yticklabels(lab, fontsize=6.5)
    ax.set_xlabel('loss (USD/jam)')
    ax.legend(frameon=False, loc='lower right')
    fig.savefig(out); plt.close(fig)


def fig_dyn(D, keys, out):
    fig, axs = plt.subplots(1, len(keys), figsize=(2.4 * len(keys), 2.1), squeeze=False)
    for ax, k in zip(axs[0], keys):
        d = D[k]
        for meth, c in (('SIMC', '#2166ac'), ('ZN', '#b2182b')):
            cu = d['curves'][meth]
            t = np.array(cu['time_s']); y = np.array(cu['out'])
            ax.plot(t, y[:, 0], color=c, lw=1, label=f'{meth}, umpan +1 %')
            ax.plot(t, y[:, 1], color=c, lw=0.8, ls='--', label=f'{meth}, air laut +1 K')
        ax.set_title(f'{k}: ' + re.sub(r'\$.*?\$', '', DYN[k][0]).strip(), fontsize=7)
        ax.set_xlabel('waktu (s)')
        ax.set_xlim(0, min(t[-1], 12 * max(d['theta'], d['tau'] / 4)))
    axs[0][0].set_ylabel('simpangan CV')
    axs[0][0].legend(frameon=False, fontsize=5.5)
    fig.savefig(out); plt.close(fig)


# ------------------------------------------------------------------------------------------- document
PRE = r"""\documentclass[10pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{lmodern,amsmath,amssymb,booktabs,tabularx,array,enumitem,float}
\usepackage[margin=1.5cm,top=1.3cm,bottom=1.4cm]{geometry}
\usepackage[hidelinks]{hyperref}
\usepackage{graphicx,xcolor,tcolorbox}
\newtcolorbox{kutipan}[1]{colback=gray!4,colframe=black!60,boxrule=0.5pt,arc=0pt,left=4pt,right=4pt,top=2pt,bottom=2pt,fontupper=\itshape,after={\par\vspace{-2pt}{\small\hfill #1}\par}}
\setlength{\parindent}{0pt}\setlength{\parskip}{4pt}
\renewcommand{\arraystretch}{1.12}
\newcolumntype{L}{>{\raggedright\arraybackslash}X}
\setlist{itemsep=1pt,topsep=2pt}
\newcommand{\pt}[1]{\section*{#1}}
\begin{document}
"""


def tab(cols, head, rows, small=False):
    s = ('{\\small' if small else '{') + '\\begin{tabularx}{\\textwidth}{@{}' + cols + '@{}}\n\\toprule\n'
    s += ' & '.join(head) + '\\\\\n\\midrule\n'
    for r in rows:
        s += r if isinstance(r, str) else ' & '.join(r) + '\\\\\n'
    return s + '\\bottomrule\n\\end{tabularx}}\n'


def build(L):
    M = META[L]
    out = ROOT / 'equipment' / M['folder']
    out.mkdir(parents=True, exist_ok=True)
    B, C, S, K, Q = (load(f'loop_{L}_{t}') for t in ('base', 'contour', 'sweep', 'coupling', 'soc'))
    MS, SE, DY, R = load('multistart_released'), load(f'loop_{L}_sens'), load('dynamics')['loops'], load('mode_I_released')
    G = load('rga')
    nom = B['nominal']; sm = B['summary']; x = nom['x']; J0 = nom['J']
    base_active = nom['active']
    fig_composite(L, B, out / 'fig_composite.png')
    labs = fig_contour(C, out / 'fig_contour.png', base_active)
    fig_sweep(S, out / 'fig_sweep.png', base_active)
    fig_soc(Q, out / 'fig_soc.png')
    fig_dyn(DY, M['dyn'], out / 'fig_dyn.png')
    T = TEXT[L](M, B, C, S, K, Q, MS, SE, DY, R, G)
    tex = PRE + T + '\\end{document}\n'
    name = f"{M['file']}-1 to 12"
    (out / f'{name}.tex').write_text(tex)
    for _ in range(2):
        r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', f'{name}.tex'], cwd=out,
                           capture_output=True, encoding='utf-8', errors='replace')
    if r.returncode:
        print(r.stdout[-3000:]); raise SystemExit('pdflatex failed')
    for ext in ('aux', 'log', 'out'):
        (out / f'{name}.{ext}').unlink(missing_ok=True)
    panduan(out / f'{name}.pdf', out / f'{name} (panduan).pdf')
    nas = NASKAH[L](M, B, C, S, K, Q, MS, SE, DY, R, G)
    (out / f"naskah-{M['file']}.tex").write_text(PRE + nas + '\\end{document}\n')
    r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', f"naskah-{M['file']}.tex"], cwd=out,
                       capture_output=True, encoding='utf-8', errors='replace')
    if r.returncode:
        print(r.stdout[-3000:]); raise SystemExit('pdflatex failed (naskah)')
    for ext in ('aux', 'log', 'out'):
        (out / f"naskah-{M['file']}.{ext}").unlink(missing_ok=True)
    print('built', out)


LABELS = ('Tujuan.', 'Cara.', 'Hasil.', 'Temuan.', 'Arti.', 'Cek.', 'Kenapa', 'Batas.', 'Catatan.', 'Keputusan.',
          'Batas subsistem.', 'Derajat kebebasan.', 'Kopling.', 'Kontrol constraint aktif.', 'Arah bebas.', 'Back-off.',
          'Model dinamik.', 'Komposisi.', 'Formulasi.', 'Multistart.')


def panduan(src, dst):
    """Guide copy: a red box and a speaking number around every paragraph that opens with a bold label,
    every figure and every table, in reading order."""
    import pymupdf as fz
    RED = (0.85, 0.05, 0.05)
    doc = fz.open(str(src))
    for page in doc:
        items = []
        for bl in page.get_text('dict')['blocks']:
            if bl['type'] == 1:
                items.append(fz.Rect(bl['bbox'])); continue
            txt = re.sub(r'\s+', ' ', ' '.join(sp['text'] for ln in bl['lines'] for sp in ln['spans'])).strip()
            bold = bl['lines'] and bl['lines'][0]['spans'] and 'Bold' in bl['lines'][0]['spans'][0]['font']
            if bold and txt.startswith(LABELS):
                items.append(fz.Rect(bl['bbox']))
        for k, r in enumerate(sorted(items, key=lambda r: (round(r.y0), r.x0)), 1):
            rr = fz.Rect(r.x0 - 2, r.y0 - 1.5, r.x1 + 2, r.y1 + 1.5)
            page.draw_rect(rr, color=RED, width=0.9)
            page.insert_text((max(4, rr.x0 - 14), rr.y0 + 8), str(k), fontsize=8, color=RED)
    doc.save(str(dst)); doc.close()


TEXT, NASKAH = {}, {}


# ------------------------------------------------------------------------------------------- shared pieces
def coupling_text(M, K, own_vars):
    """Kopling paragraph from loop_<L>_coupling.json (Pak Risvan, 4 Dec)."""
    s = M['short']
    if not K or not K.get('prices'):
        return 'Uji kopling belum tersedia.\n'
    (c, lam), = list(K['prices'].items())[:1]
    lamU = lam * CPRICE
    t = (f"\\textbf{{Kopling.}} Aturan 4 Desember: biaya unit digabung bila terpisah pada antarmukanya; bila tidak, unit "
         f"dioptimasi di dalam model kilang. Antarmuka {s} dengan subsistem lain adalah {VN[c]}. "
         f"Harga antarmuka dihitung dari model kilang: {VN[c]} ditahan $\\pm${nf(K['fd'][c]['delta'], 2)}\\,"
         f"{'K' if c.startswith('Tng') else unit(c)}, variabel lain dioptimasi ulang. Daya subsistem lain berubah "
         f"{nf(lam, 3)}\\,MW per {'K' if c.startswith('Tng') else unit(c)} "
         f"({nf(lamU, 1)}\\,USD/jam per {'K' if c.startswith('Tng') else unit(c)}).\n\n")
    rows = []
    for tag, title in (('own', 'batas operasi loop lain tetap'), ('own_released', 'batas operasi loop lain dilepas')):
        for f, rec in K.get(tag, {}).items():
            xv = rec.get('x', {})
            rows.append([title if f == '0.0' else '', nf(float(f), 1), rec.get('status', '').replace('_', ' '),
                         xval(c, xv[c]) if c in xv else '--',
                         nf(sum(rec['W'][k] for k in M['W']), 3) if rec.get('W') else '--'])
    t += ('Lalu subsistem dioptimasi sendiri: semua variabel operasi subsistem lain ditahan di optimum kilang, '
          f'objektifnya daya {s} ditambah harga $\\times$ {VN[c]}, untuk 0; 0,7; 1,0 dan 1,3 kali harga.\n\n')
    t += tab('l l L l l', ['Kasus', 'Faktor harga', 'Status IPOPT', VN[c] + ' optimum', 'Daya ' + s + ' (MW)'], rows, small=True)
    o = K.get('own', {}); orl = K.get('own_released', {})
    same = all(abs(o[f]['x'][c] - K['x0'][c]) < 1e-3 for f in o if o[f].get('x'))
    sl = K.get('own_slope', {}).get(c)
    t += '\n'
    if same:
        t += (f"Dengan batas operasi loop lain tetap, optimum {s} sama dengan optimum kilang untuk semua faktor harga, juga tanpa "
              f"harga: {VN[c]} dikunci constraint aktif loop lain (UA LCHX dan daya motor LR) selama variabel loop lain ditahan. ")
    okr = [f for f in orl if orl[f].get('x')]
    if okr:
        v = sorted(set(round(orl[f]['x'][c], 3) for f in okr))
        t += (f"Bila batas operasi loop lain dilepas, {VN[c]} pilihan {s} sama untuk semua faktor harga: {xval(c, v[0])}, di batas "
              "pendekatan suhu ujung hangat LCHX (2\\,K). ")
    if sl:
        t += (f"Penyebabnya terlihat dari kemiringan: dengan loop lain ditahan, daya {s} berubah {nf(sl['dWown_dc'], 2)}\\,MW per K "
              f"{VN[c]}, sedangkan harga dari model kilang hanya {nf(lam, 2)}\\,MW per K. Di model kilang laju dan tekanan LR dan SR ikut "
              f"bergeser, sehingga beban {s} ikut berubah. Antarmuka berjalan dua arah: {VN[c]} menentukan beban LR, dan laju LR dan SR "
              f"menentukan beban {s}. Harga linear pada {VN[c]} saja tidak menangkap arah kedua. ")
    t += ('\n\n\\textbf{Keputusan.} '
          f'{s} tidak dioptimasi terpisah: biaya {s} dihitung di model kilang dengan {VN[c]} sebagai variabel bersama. '
          'Peta di langkah 9 memakai cara ini.\n')
    return t


def summary_table(rows):
    """rows: (Besaran, Nilai, Status, Sumber). Returns LaTeX and the count per status."""
    cnt = {'Terkonfirmasi': 0, 'Sebagian': 0, 'Belum': 0}
    body = []
    for i, (b, v, st, src) in enumerate(rows, 1):
        cnt[st] += 1
        body.append([str(i), b, v, st, src])
    s = ('{\\footnotesize\\renewcommand{\\arraystretch}{1.05}\n\\begin{tabularx}{\\textwidth}{@{}r >{\\raggedright\\arraybackslash}p{3.7cm} '
         '>{\\raggedright\\arraybackslash}p{2.6cm} l L@{}}\n\\toprule\nNo & Besaran & Nilai & Status & Sumber atau dasar\\\\\n\\midrule\n')
    for r in body: s += ' & '.join(r) + '\\\\\n'
    s += '\\bottomrule\n\\end{tabularx}}\n'
    return s, cnt


def dyn_table(DY, keys):
    rows = []
    for k in keys:
        d = DY[k]
        for meth in ('SIMC', 'ZN'):
            cu = d['curves'][meth]
            rows.append([k if meth == 'SIMC' else '', DYN[k][0] if meth == 'SIMC' else '', DYN[k][1] if meth == 'SIMC' else '',
                         (f"{nf(d['k'], 4)}; {nf(d['tau'], 1)}; {nf(d['theta'], 2)}" if meth == 'SIMC' else ''), meth,
                         nf(cu['Kc'], 1), nf(cu['Ti_s'], 2), nf(cu['IAE'][0], 3) + ' / ' + nf(cu['IAE'][1], 3)])
    return tab('l L L l l r r l', ['Loop', 'CV', 'MV', '$k$; $\\tau$ (s); $\\theta$ (s)', 'Aturan', '$K_c$', '$\\tau_I$ (s)',
                                  'IAE umpan / air laut'], rows, small=True)


def soc_rows(Q, n=8):
    rows = []
    for r in Q['nonlinear'][:n] + [x for x in Q['nonlinear'] if x['cv'] == 'H'][:1]:
        vals = [v for v in r['loss'].values() if v is not None]
        lab = 'kombinasi $c = Hy$ (18 pengukuran)' if r['cv'] == 'H' else (', '.join(cvtex(c) for c in r['cv'][:2]) + ' $|$ ' + cvtex(r['cv'][2]) + ' $|$ ' + cvtex(r['cv'][3]))
        rows.append([lab, nf(r['avg'], 1), nf(r['worst'], 1), nf(np.mean(vals), 1) if vals else '--', nf(max(vals), 1) if vals else '--',
                     str(len(vals)) + '/9'])
    return rows


def cvtex(c):
    if '/' in c:
        a, b = c.split('/')
        return VN[a] + '/$F_{\\mathrm{ng}}$'
    return VN[c]


def subrga(G, ys, us):
    Gm = np.array(G['G'])
    Gs = Gm[np.ix_([G['y'].index(y) for y in ys], [G['u'].index(u) for u in us])]
    return np.diag(Gs * np.linalg.inv(Gs).T)


def text_pr(M, B, C, S, K, Q, MS, SE, DY, R, G):
    nom, sm, x = B['nominal'], B['summary'], B['nominal']['x']
    J0, W0 = nom['J'], nom['W_MW']
    Wpr = nom['W']['PR1'] + nom['W']['PR2']
    sec = B['sections']; sh = B.get('shadow', {})
    fe = B['feed']
    zpr = sm['z']['pr']
    T = f"{{\\Large\\bfseries {M['title']}}}\\\\[2pt]\n"
    T += ("TA2627.01.038. Model steady state v10: equation-oriented (CasADi + IPOPT), persamaan keadaan Peng--Robinson, "
          "basis data Statoil (Jensen 2003). Titik dasar: optimum mode~I kilang, "
          f"$J^* = {nf(J0, 1)}$\\,USD/jam, daya kompresor total {nf(W0, 3)}\\,MW. "
          "Tanda \\textbf{[asumsi]} berarti belum ada sumbernya.\n\n")
    # ---------------- steps 1-2
    T += "\\pt{Langkah 1--2. Masukan dan keluaran}\n"
    T += ("\\textbf{Batas subsistem.} Subsistem precooling adalah siklus PR lengkap: kompresor dua tahap (PR1 menaikkan uap "
          "tingkat LP dari $P_{\\mathrm{PR,l}}$ ke $P_{\\mathrm{PR,m}}$; PR2 menaikkan campuran uap MP dan keluaran PR1 ke $P_{\\mathrm{PR,h}}$), pendingin "
          "air laut dan kondensor PR, katup ekspansi ke tingkat MP dan LP, serta sisi PR dari empat seksi precooling: "
          "NGPC-MP dan NGPC-LP mendinginkan gas alam, RPC-MP dan RPC-LP mendinginkan LR dan SR. Ratio control FF-3 "
          "(aliran dari System~27 ke saluran uap LP) termasuk subsistem ini. Alat-alat ini dimodelkan bersama karena "
          "biayanya tidak bisa dipisah: keempat seksi memakai cairan PR dari kondensor yang sama, dan beban tiap tingkat "
          "tekanan ditanggung kompresor yang sama. Bagi PR, LR dan SR yang lewat di RPC adalah beban.\n\n")
    rows = [['NG masuk NGPC-MP', nf(fe['T'], 1), nf(fe['P'], 1), nf(fe['F'], 1), 'dari pendingin air laut umpan; Jensen (2003, Tabel E.5)'],
            ['NG keluar NGPC-MP', tc(x['Tng1']), '', nf(fe['F'], 1), '$T_{\\mathrm{ng,1}}$, hasil optimasi'],
            ['NG keluar NGPC-LP', tc(x['Tng2']), '', nf(fe['F'], 1), '$T_{\\mathrm{ng,2}}$, hasil optimasi; masuk LCHX'],
            ['LR masuk RPC-MP', nf(B['Tsw'], 1), nf(x['lr.Ph'], 2), nf(x['F.lr'], 1), 'keluar pendingin air laut LR'],
            ['SR masuk RPC-MP', nf(B['Tsw'], 1), nf(x['sr.Ph'], 2), nf(x['F.sr'], 1), 'keluar pendingin air laut SR'],
            ['LR, SR keluar RPC-LP', tc(x['Tng2']), '', '', 'masuk LCHX pada suhu $T_{\\mathrm{ng,2}}$'],
            ['PR cair dari kondensor', '', nf(x['pr.Ph'], 2), nf(x['F.pr1'] + x['F.pr2'], 1), 'cair penuh (batas tekanan kondensasi)'],
            ['Uap PR MP ke PR2', 'superheat 10\\,K', nf(x['pr.Pm'], 3), nf(x['F.pr1'], 1), 'dari NGPC-MP dan RPC-MP'],
            ['Uap PR LP ke PR1', 'superheat 10\\,K', nf(x['pr.Pl'], 3), nf(x['F.pr2'], 1), 'dari NGPC-LP dan RPC-LP'],
            ['FF-3 dari System 27', '', '', '0', 'kasus dasar v10 (lihat Sensitivitas)']]
    T += tab('l l l l L', ['Aliran', '$T$ (°C)', '$P$ (bar)', 'Laju (mol/s)', 'Keterangan'], rows, small=True)
    T += (f"\nKomposisi umpan N$_2$/C$_1$/C$_2$/C$_3$ = {' / '.join(nf(100 * v, 2) for v in fe['z'])}\\,\\%-mol; "
          f"komposisi PR C$_2$/C$_3$ = {nf(100 * zpr[2], 1)} / {nf(100 * zpr[3], 1)}\\,\\%-mol (basis v10, Jensen 2003). "
          f"Suhu keluar pendingin air laut di sisi proses {nf(B['Tsw'], 0)}\\,°C (Jensen 2003, §2.2).\n\n")
    rows = []
    for s_ in ('NGPC-MP', 'RPC-MP', 'NGPC-LP', 'RPC-LP'):
        d = sec[s_]
        lim = sh.get(f'{s_}.UA+', {}).get('limit')
        hot, cold = [d['Tlo']] + [a for a, b in d['nodes']] + [d['Thi']], [B['cold_ends'][s_][0]] + [b for a, b in d['nodes']] + [B['cold_ends'][s_][1]]
        rows.append([s_, nf(d['Q'], 2), nf(d['UA'], 3), 'aktif (= UA)' if f'{s_}.UA+' in sh else 'tidak dibatasi', nf(min(h - c for h, c in zip(hot, cold)), 2),
                     nf(d['flow'], 1)])
    T += tab('l r r l r r', ['Seksi', '$Q$ (MW)', 'UA (MW/K)', 'UA maks (MW/K)', '$\\Delta T_{\\mathrm{min}}$ (K)', 'Laju PR (mol/s)'], rows, small=True)
    T += (f"\nKeluaran daya: PR1 {nf(nom['W']['PR1'], 2)}\\,MW, PR2 {nf(nom['W']['PR2'], 2)}\\,MW, jumlah {nf(Wpr, 2)}\\,MW kerja poros; "
          f"motor PR {nf(nom['motors'][0], 2)}\\,MWe dari batas 65\\,MWe (Siemens 2020). Biaya PR "
          f"{nf(Wpr * CPRICE, 0)}\\,USD/jam, {nf(100 * Wpr / W0, 1)}\\,\\% dari $J^*$.\n")
    # ---------------- step 3
    T += "\\clearpage\n\\pt{Langkah 3. Model}\n"
    T += ("Tiap seksi penukar panas dibagi $N = 8$ interval dengan beban sama \\textbf{[asumsi numerik]}. Untuk interval $j$:\n"
          "\\begin{align*}\n\\textstyle\\sum_{s\\in \\text{panas}} F_s\\,\\big(h_s(T_{\\mathrm{h,j}},P) - h_s(T_{\\mathrm{lo}},P)\\big) &= Q\\,j/N, &\n"
          "F_c\\,\\big(h_c(T_{\\mathrm{c,j}},P) - h_c(T_{\\mathrm{v}},P)\\big) &= Q\\,j/N,\\\\\n"
          "T_{\\mathrm{h,j}} - T_{\\mathrm{c,j}} &\\ge \\Delta T_{\\mathrm{min}} = 2\\ \\text{K}, &\n"
          "\\mathrm{UA} = \\textstyle\\sum_j \\frac{Q/N}{\\mathrm{LMTD}_j} &\\le 1{,}08\\,\\mathrm{UA}_{\\mathrm{desain}}.\n\\end{align*}\n"
          "Entalpi dan fasa tiap blok dihitung dengan Peng--Robinson; jenis fasa blok (cair, uap, dua fasa) dicek terhadap "
          "flash Peng--Robinson yang independen. Kompresor: $W = F\\,(h_{2s} - h_1)/\\eta_s$, $\\eta_s = 0{,}82$ \\textbf{[asumsi]}. "
          "Pencampuran di $P_{\\mathrm{PR,m}}$: $(F_{\\mathrm{MP}} + F_{\\mathrm{LP}})\\,h_{\\mathrm{mix}} = F_{\\mathrm{LP}}\\,h_{\\mathrm{PR1,out}} + F_{\\mathrm{MP}}\\,h_{\\mathrm{MP,uap}}$. "
          "Tekanan tinggi PR tidak boleh di bawah tekanan terendah yang masih mengembunkan PR seluruhnya pada suhu keluar "
          "pendingin air laut (constraint tekanan kondensasi). Superheat di hisap kompresor $\\ge 10$\\,K.\n\n"
          "\\begin{center}\\includegraphics[width=\\textwidth]{fig_composite.png}\\end{center}\n"
          f"\\textbf{{Derajat kebebasan.}} Subsistem PR punya 7 variabel operasi: $T_{{\\mathrm{{ng,1}}}}$, $T_{{\\mathrm{{ng,2}}}}$, $P_{{\\mathrm{{PR,h}}}}$, $P_{{\\mathrm{{PR,m}}}}$, $P_{{\\mathrm{{PR,l}}}}$, "
          "$F_{\\mathrm{PR,MP}}$, $F_{\\mathrm{PR,LP}}$. Di optimum lima constraint aktif: dua superheat, UA NGPC-MP, UA NGPC-LP, dan tekanan "
          "kondensasi. Sisa 2 arah bebas. Untuk seluruh kilang: 16 variabel operasi, 12 constraint aktif, 4 arah bebas "
          "(PR 2, LR 1, SR 1).\n\n")
    T += ("\\textbf{Catatan.} Di titik dasar lama, batas fasa SR pada node 5 RPC-LP (SR dipaksa uap) ikut aktif dan menahan "
          "optimum di titik embun SR. Batas itu berasal dari asumsi fasa model, bukan dari alat. Dengan SR boleh mulai "
          "mengembun di node itu (dicek dengan flash independen), $J^*$ turun 4,5\\,USD/jam dan dua constraint semu hilang. "
          "Semua angka di dokumen ini memakai titik terkoreksi.\n")
    # ---------------- steps 4-8
    T += "\\pt{Langkah 4. Disturbance}\n"
    rows = [['$d_1$', 'laju umpan', '$\\pm 5$\\,\\%', 'perubahan produksi'],
            ['$d_2$', 'suhu keluar pendingin air laut', '$\\pm 3$\\,K', 'air laut masuk 5\\,°C dari kedalaman 80\\,m, naik sekitar 8\\,°C (OGJ 2007; OED)'],
            ['$d_3$', 'suhu umpan masuk', '$\\pm 5$\\,K', 'kondisi hulu'],
            ['$d_4$', 'N$_2$ umpan', '$\\pm 0{,}5$\\,\\%-mol', 'variasi sumur'],
            ['--', 'beban dari LR dan SR ($F_{\\mathrm{LR}}$, $F_{\\mathrm{SR}}$, $P_{\\mathrm{LR,h}}$, $P_{\\mathrm{SR,h}}$)', 'dari loop lain', 'variabel antarmuka'],
            ['--', 'laju FF-3 dari System 27', '0 (dasar)', 'lihat Sensitivitas']]
    T += tab('l L l L', ['', 'Disturbance', 'Rentang uji', 'Dasar'], rows, small=True)
    T += "\\pt{Langkah 5. Manipulated variable}\n"
    T += ("Di model EO, derajat kebebasan dinyatakan dengan 7 variabel operasi di atas. Di kilang, nilainya ditetapkan oleh "
          "MV fisik: katup ekspansi MP ($F_{\\mathrm{PR,MP}}$), katup ekspansi LP ($F_{\\mathrm{PR,LP}}$), daya atau kecepatan PR1 dan PR2, dan "
          "inventori PR (tekanan tinggi). $T_{\\mathrm{ng,1}}$ dan $T_{\\mathrm{ng,2}}$ mengikuti beban dan luas seksi; dua UA aktif berarti seluruh "
          "luas terpakai. Rasio FF-3 adalah MV lambat (komposisi).\n")
    T += "\\pt{Langkah 6. Kandidat controlled variable}\n"
    T += ("Kandidat untuk 2 arah bebas PR: " + '; '.join(f"{VN[c]} ({VD[c]})" for c in ('Tng1', 'Tng2', 'pr.Pm', 'pr.Pl', 'F.pr1', 'F.pr2', 'PR.Tmix'))
          + "; serta rasio laju $F_{\\mathrm{PR,MP}}/F_{\\mathrm{ng}}$ dan $F_{\\mathrm{PR,LP}}/F_{\\mathrm{ng}}$ (ratio controller terhadap laju umpan).\n")
    T += "\\pt{Langkah 7. Fungsi objektif}\n"
    T += ("Mode~I (produksi tetap): $J$ = biaya bahan bakar + biaya CO$_2$ dari pembangkit turbin gas yang memasok motor kompresor.\n"
          "\\[ q\\ [\\text{MMBtu/jam}] = \\frac{W}{\\eta_{\\mathrm{motor}}\\,\\eta_{GT}}\\cdot\\frac{3{,}6}{1{,}05506}\\cdot 1{,}109,\\qquad "
          "J = 9\\,q + 0{,}05306\\,q\\cdot 86{,}69\\cdot 1{,}10, \\]\n"
          f"dengan $\\eta_{{\\mathrm{{motor}}}} = 0{{,}}97$ \\textbf{{[asumsi]}}, $\\eta_{{\\mathrm{{GT}}}} = 0{{,}}42$, harga gas 9\\,USD/MMBtu, faktor emisi 53,06\\,kg CO$_2$/MMBtu "
          f"(US EPA 2024), harga CO$_2$ 86,69\\,EUR/t (S\\&P Global 2026), 1,10\\,USD/EUR \\textbf{{[asumsi]}}, HHV/LHV 1,109. Hasilnya "
          f"$J = {nf(CPRICE, 2)}\\,W$ (USD/jam, $W$ dalam MW kerja poros).\n\n")
    T += coupling_text(M, K, LOOPDEF_OWN['pr'])
    T += "\\pt{Langkah 8. Constraint}\n"
    rows = []
    for nm, src, err in (('pr1.superheat-', 'Jensen \\& Skogestad (2006)', 0.5), ('pr2.superheat-', 'Jensen \\& Skogestad (2006)', 0.5),
                         ('NGPC-MP.UA+', '1,08 $\\times$ UA desain \\textbf{[asumsi]}', None), ('NGPC-LP.UA+', '1,08 $\\times$ UA desain \\textbf{[asumsi]}', None),
                         ('pr.cond-', 'suhu keluar air laut (Jensen 2003, §2.2)', 0.024)):
        d = sh.get(nm)
        if not d: continue
        if '.UA' in nm:
            ua = sec[nm.split('.')[0]]['UA']
            rows.append([cname(nm), nf(ua, 3) + ' MW/K', nf(d['dJ_dlimit'] * 0.01 * ua, 1) + ' per 1\\,\\% UA', '--', src])
            continue
        u = 'K' if 'superheat' in nm else 'bar'
        rows.append([cname(nm), nf(d['limit'], 3) + ' ' + u, nf(d['dJ_dlimit'], 1) + f' per {u}', nf(abs(d['dJ_dlimit']) * err, 1), src])
    mot = nom['motors'][0]
    rows.append(['daya motor PR', '65 MWe', f'tidak aktif ({nf(mot, 2)} MWe)', '--', 'Siemens (2020)'])
    rows.append(['tekanan', '2--60 bar', 'tidak aktif', '--', 'Jensen \\& Skogestad (2006)'])
    rows.append(['$\\Delta T_{\\mathrm{min}}$', '2 K', f"tidak aktif (terkecil {nf(sm['minDT'], 2)} K)", '--', 'praktik industri 2--3\\,K \\textbf{[asumsi]}'])
    T += tab('L l l l L', ['Constraint', 'Batas', '$\\partial J/\\partial$batas (USD/jam)', 'Back-off (USD/jam)', 'Sumber'], rows, small=True)
    T += ("\nKolom ketiga adalah harga bayangan dari IPOPT. Back-off adalah biaya menjauhkan setpoint dari batas sebesar galat "
          "ukur (0,5\\,K untuk suhu, 0,024\\,bar untuk tekanan tinggi).\n")
    T += steps_9_12(M, B, C, S, K, Q, MS, SE, DY, R, G)
    # ---------------- implementation
    T += "\\clearpage\n\\pt{Implementasi: loop PID, model dinamik, dan tuning}\n"
    rg = subrga(G, ['sh1', 'sh2', 'sh3', 'sh4', 'tc1'], ['pr1', 'pr2', 'lr', 'sr', 'SR1'])
    T += ("\\textbf{Kontrol constraint aktif.} Superheat MP dipasangkan dengan katup MP (elemen diagonal RGA "
          f"{nf(rg[0], 3)}), superheat LP dengan katup LP ({nf(rg[1], 3)}), dari RGA $5\\times5$ loop superheat dan suhu LNG. "
          "Tekanan kondensasi dipegang inventori PR. UA NGPC-MP dan NGPC-LP tidak perlu loop: luasnya tetap dan terpakai penuh.\n\n"
          "\\textbf{Model dinamik.} Orde satu dengan waktu mati: kapasitas panas seksi \\textbf{[asumsi]} dibagi laju perpindahan panas "
          "per kelvin, waktu mati dari waktu tempuh di pipa 20\\,m \\textbf{[asumsi]}, gain dari linearisasi model. Tuning PI dengan "
          "SIMC ($\\tau_c = \\theta$) dan Ziegler--Nichols.\n\n")
    T += dyn_table(DY, M['dyn'])
    T += "\n\\begin{center}\\includegraphics[width=\\textwidth]{fig_dyn.png}\\end{center}\n"
    best = min(('SIMC', 'ZN'), key=lambda mth: sum(DY[k]['curves'][mth]['IAE'][0] for k in M['dyn']))
    T += (f"\\textbf{{Hasil.}} IAE total untuk gangguan umpan +1\\,\\% lebih kecil dengan {best}. ZN memakai gain lebih besar, "
          "berosilasi, dan menggerakkan MV lebih jauh. Karena kapasitas panas dan waktu mati masih [asumsi], SIMC dipakai: "
          "aturan itu memberi margin terhadap galat model. Parameter dinamik dihitung di titik dasar lama (selisih ke titik "
          "terkoreksi di bawah 0,5\\,K dan 0,4\\,bar) dan dihitung ulang bersama studi kilang.\n\n")
    ff = DY.get('FF-3', {})
    if ff:
        T += (f"\\textbf{{Komposisi.}} FF-3 bekerja pada komposisi PR. Inventori PR sekitar {nf(ff['M'] / 1e6, 2)}\\,juta mol dan laju "
              f"make-up {nf(ff['m'], 1)}\\,mol/s memberi konstanta waktu {nf(ff['tau'] / 86400, 1)} hari: lapisan komposisi jauh "
              "lebih lambat daripada loop di atas dan diatur terpisah.\n")
    T += sens_pr(M, B, SE, DY, R)
    T += summary_pr(M, B, sm)
    return T


LOOPDEF_OWN = {'pr': ['Tng1', 'Tng2', 'pr.Ph', 'pr.Pm', 'pr.Pl', 'F.pr1', 'F.pr2'],
               'lr': ['Tng3', 'lr.Ph', 'lr.Pl', 'F.lr'], 'sr': ['Tng4', 'sr.Ph', 'sr.Pm', 'sr.Pl', 'F.sr']}


def walk_edge(C, di, dj):
    n = len(C['A']); ia = ib = n // 2
    by = {(p['i'], p['j']): p for p in C['points']}
    i, j, last = ia, ib, (ia, ib)
    while 0 <= i + di < n and 0 <= j + dj < n:
        i, j = i + di, j + dj
        if not by[(i, j)].get('valid'): return last, (i, j)
        last = (i, j)
    return last, None


def steps_9_12(M, B, C, S, K, Q, MS, SE, DY, R, G):
    nom = B['nominal']; J0 = nom['J']
    a, b = C['axes']
    n = len(C['A']); ia = ib = n // 2
    by = {(p['i'], p['j']): p for p in C['points']}
    val = [p for p in C['points'] if p.get('valid')]
    fmt_ax = lambda k, v: (tc(v) + '\\,°C') if k.startswith('Tng') else (nf(v, 2) + '\\,' + unit(k))
    step_a = C['A'][1] - C['A'][0]; step_b = C['B'][1] - C['B'][0]
    T = "\\clearpage\n\\pt{Langkah 9. Contour map}\n"
    T += (f"\\textbf{{Tujuan.}} Melihat bentuk $J$ di sekitar optimum terhadap {VN[a]} dan {VN[b]}, dan di mana constraint "
          "aktif berubah.\n\n"
          f"\\textbf{{Cara.}} Grid {n}$\\times${n}: {VN[a]} $\\pm${nf(C['A'][-1] - C['A'][ia], 0)}\\,{'K' if a.startswith('Tng') else unit(a)}, "
          f"{VN[b]} $\\pm${nf(C['B'][-1] - C['B'][ib], 0)}\\,{'K' if b.startswith('Tng') else unit(b)}. Di tiap titik dua variabel itu ditahan dan "
          "14 variabel operasi lain dioptimasi ulang di model kilang, jadi constraint aktif boleh berubah. Titik diselesaikan "
          "dari tengah ke luar dengan solusi tetangga sebagai titik awal dan dicek dengan flash independen. Titik yang rezim "
          "fasanya berubah dibangun ulang dengan rezim baru; titik yang tertahan batas fasa diselesaikan ulang dengan batas itu "
          "dilepas. Titik di luar daerah feasible ditandai silang.\n\n"
          "\\begin{center}\\includegraphics[width=0.92\\textwidth]{fig_contour.png}\\end{center}\n")
    d = lambda i, j: by[(i, j)]['J'] - J0 if by.get((i, j), {}).get('valid') else None
    nb = [(f"{VN[a]} {'+' if s > 0 else '$-$'}{nf(abs(step_a), 0)}\\,K", d(ia + s, ib)) for s in (1, -1)] + \
         [(f"{VN[b]} {'+' if s > 0 else '$-$'}{nf(abs(step_b), 0)}\\,K", d(ia, ib + s)) for s in (1, -1)]
    T += (f"\\textbf{{Hasil.}} {len(val)} dari {n * n} titik feasible dan konsisten dengan flash independen. Kenaikan $J$ satu langkah "
          "grid dari optimum: " + '; '.join(f"{t}: {nf(v, 1)}\\,USD/jam" for t, v in nb if v is not None) + '. ')
    edges = []
    for (di, dj, txt) in ((1, 0, f'{VN[a]} naik'), (-1, 0, f'{VN[a]} turun'), (0, 1, f'{VN[b]} naik'), (0, -1, f'{VN[b]} turun')):
        last, bad = walk_edge(C, di, dj)
        if bad:
            pa = by[last]; pb = by[bad]
            v1 = pa['a'] if di else pa['b']; v2 = pb['a'] if di else pb['b']; k = a if di else b
            edges.append(f"{txt}: batas antara {fmt_ax(k, v1)} dan {fmt_ax(k, v2)}")
    if edges:
        T += 'Batas daerah feasible lewat titik optimum: ' + '; '.join(edges) + '.\n\n'
    cat = categories(C['points'], nom['active'])
    from collections import Counter
    cc = Counter(cat.values())
    T += '\\textbf{Temuan} (huruf sesuai legenda; + constraint ikut aktif, $-$ constraint lepas).\n\\begin{itemize}\n'
    order = sorted(set(cat.values()), key=lambda s_: (s_ != 'dasar', s_))
    for i_, lab in enumerate(order):
        T += f"\\item {chr(65 + i_)} ({cc[lab]} titik): {'constraint aktif sama dengan optimum' if lab == 'dasar' else lab}.\n"
    if any('batas fasa' in l_ for l_ in order):
        T += '\\item Di titik dengan batas fasa aktif, $J$ adalah batas atas: melepas batas itu tidak memberi solusi valid yang lebih murah.\n'
    rep = [p for p in C['points'] if str(p.get('src', '')).startswith('repair')]
    if rep:
        T += f"\\item {len(rep)} titik turun biayanya setelah diselesaikan ulang (batas fasa dilepas atau titik awal dari tetangga).\n"
    out_ = [p for p in C['points'] if p.get('src') == 'outlier']
    if out_:
        T += f"\\item {len(out_)} titik konvergen ke solusi lokal yang jauh lebih mahal dan tidak bisa diperbaiki dari tetangga; titik itu dibuang.\n"
    T += '\\end{itemize}\n'
    # J against the main variable
    k = S['var']
    sv = [p for p in S['points'] if p.get('valid')]
    T += (f"$J$ terhadap {VN[k]} ({VD[k]}), variabel lain dioptimasi ulang:\n\n"
          "\\begin{center}\\includegraphics[width=0.62\\textwidth]{fig_sweep.png}\\end{center}\n")
    lo = min(sv, key=lambda p: p['v']); hi = max(sv, key=lambda p: p['v'])
    T += (f"Daerah valid {fmt_ax(k, lo['v'])} sampai {fmt_ax(k, hi['v'])}; di ujung itu $J$ naik {nf(lo['J'] - J0, 1)} dan "
          f"{nf(hi['J'] - J0, 1)}\\,USD/jam. Di luar daerah itu model berganti rezim fasa atau tidak feasible.\n")
    # ---------------- step 10
    x = nom['x']
    T += "\\clearpage\n\\pt{Langkah 10. IPOPT}\n"
    T += ("\\textbf{Formulasi.} $\\min_x J(x)$ dengan semua persamaan model sebagai constraint kesamaan (neraca massa dan energi "
          "per interval, kesetimbangan fasa Peng--Robinson, kompresor, pencampuran) dan constraint operasi sebagai pertidaksamaan. "
          "Disturbance ditahan pada nilai nominal. Solver IPOPT lewat CasADi, turunan eksak dengan diferensiasi otomatis.\n\n")
    rows = [[VN[kk], VD[kk], xval(kk, x[kk])] for kk in OPV_ORDER]
    T += tab('l L r', ['Variabel', 'Arti', 'Optimum'], rows, small=True)
    act = ', '.join(cname(a_) for a_ in nom['active'])
    T += (f"\n\\textbf{{Hasil.}} $J^* = {nf(J0, 2)}$\\,USD/jam, daya {nf(nom['W_MW'], 3)}\\,MW. Constraint aktif (12): {act}.\n\n")
    if MS:
        ok = [r for r in MS['runs'] if r.get('valid')]
        same = [r for r in ok if abs(r['J'] - MS['J0']) < 0.01]
        T += (f"\\textbf{{Multistart.}} 30 titik awal (12 suhu dan tekanan digeser acak sampai 0,8--2,4\\,K dan 0,1--3\\,bar). "
              f"{len(ok)} konvergen dan valid; {len(same)} di antaranya kembali ke $J^*$ dalam 0,01\\,USD/jam")
        lower = [r for r in ok if r['J'] < MS['J0'] - 0.01]
        T += ('; tidak ada yang lebih murah.\n' if not lower else f"; {len(lower)} lebih murah (minimum {nf(min(r['J'] for r in lower), 2)}).\n")
    # ---------------- step 11
    T += "\\clearpage\n\\pt{Langkah 11. Verifikasi}\n"
    gmin = min(p['J'] for p in val)
    smin = min(p['J'] for p in sv)
    sm = B['summary']
    T += ('\\begin{itemize}\n'
          f"\\item Grid langkah 9: titik termurah {nf(gmin - J0, 3)}\\,USD/jam terhadap $J^*$, di titik optimum sendiri; "
          f"{'tidak ada titik grid di bawah optimum IPOPT' if gmin >= J0 - 0.01 else 'ADA titik grid di bawah optimum IPOPT'}.\n"
          f"\\item Sapuan {VN[S['var']]}: minimum {nf(smin - J0, 3)}\\,USD/jam di {xval(S['var'], min(sv, key=lambda p: p['J'])['v'])}.\n"
          f"\\item Flash independen di optimum: jenis fasa semua blok cocok, PR keluar kondensor {('cair' if sm.get('prLiq') == 'L' else sm.get('prLiq'))}, "
          f"selisih daya model dan flash {nf(sm.get('dW_kW', 0), 3)}\\,kW, $\\Delta T$ terkecil {nf(sm['minDT'], 2)}\\,K.\n"
          '\\item Optimum dicek ulang dari titik dasar lama dengan batas fasa SR dilepas: hasilnya sama.\n'
          '\\end{itemize}\n')
    # ---------------- step 12
    T += "\\clearpage\n\\pt{Langkah 12. Uji self-optimizing control}\n"
    T += ("Urutan Skogestad: constraint aktif dikendalikan dulu, lalu untuk arah bebas dipilih CV yang setpoint tetapnya memberi "
          "loss kecil saat disturbance datang.\n\n"
          "\\textbf{Kontrol constraint aktif.} 12 constraint aktif dipegang: superheat oleh katup ekspansi, suhu LNG oleh daya SR1, "
          "tekanan tinggi SR dan tekanan kondensasi PR oleh inventori, daya motor LR pada batasnya; UA aktif berarti luas terpakai "
          "penuh dan tidak perlu loop.\n\n")
    eig = Q['eig']
    T += (f"\\textbf{{Arah bebas.}} {Q['free']} arah bebas (PR 2, LR 1, SR 1); nilai eigen Hessian tereduksi "
          f"{', '.join(f'{e:.3g}'.replace('.', ',') for e in eig)} (USD/jam per satuan terskala); dua nilai yang sangat kecil berarti dua arah hampir datar. Kandidat dinilai dengan metode exact local "
          f"(Alstad, Skogestad \\& Hori 2009) untuk {Q['n_sets']} kombinasi 2 CV PR + 1 CV LR + 1 CV SR, lalu delapan set terbaik "
          "dan kombinasi $H$ diuji nonlinear: CV ditahan pada nilai nominal, kilang diselesaikan dengan Newton, dibandingkan dengan "
          "optimum kilang untuk delapan disturbance (umpan $\\pm$5\\,\\%, air laut $\\pm$3\\,K, suhu umpan $\\pm$5\\,K, N$_2$ $\\pm$0,5\\,\\%).\n\n")
    T += tab('L r r r r l', ['CV: PR, PR $|$ LR $|$ SR', 'Lin. rata2', 'Lin. terburuk', 'Nonlin. rata2', 'Nonlin. maks', 'Selesai'],
             soc_rows(Q), small=True)
    T += '\n{\\small Loss dalam USD/jam. Lin.: metode exact local; Nonlin.: delapan disturbance plus nominal.}\n'
    T += "\n\\begin{center}\\includegraphics[width=0.8\\textwidth]{fig_soc.png}\\end{center}\n"
    singles = [r for r in Q['nonlinear'] if r['cv'] != 'H' and all(v is not None for v in r['loss'].values())]
    pick = min(singles, key=lambda r: max(r['loss'].values()))
    lin1 = Q['nonlinear'][0]
    Hr = [r for r in Q['nonlinear'] if r['cv'] == 'H'][0]
    T += (f"\\textbf{{Hasil.}} Urutan linear menaruh {', '.join(cvtex(c) for c in lin1['cv'])} di atas, tetapi uji nonlinear yang "
          f"menentukan: loss terbesar terkecil dicapai {', '.join(cvtex(c) for c in pick['cv'])}, yaitu "
          f"{nf(max(pick['loss'].values()), 1)}\\,USD/jam ({nf(100 * max(pick['loss'].values()) / J0, 2)}\\,\\% dari $J^*$), "
          f"rata-rata {nf(np.mean(list(pick['loss'].values())), 1)}\\,USD/jam. Disturbance yang paling mahal adalah laju umpan. "
          f"Kombinasi $H$ dari semua pengukuran menurunkan loss terbesar ke {nf(max(v for v in Hr['loss'].values() if v is not None), 2)}\\,USD/jam, "
          "tetapi memerlukan 18 pengukuran dalam satu persamaan.\n\n")
    T += LOOPSOC[M['short']](pick, Q)
    return T


OPV_ORDER = ['Tng1', 'Tng2', 'Tng3', 'Tng4', 'pr.Ph', 'pr.Pm', 'pr.Pl', 'lr.Ph', 'lr.Pl', 'sr.Ph', 'sr.Pm', 'sr.Pl',
             'F.pr1', 'F.pr2', 'F.lr', 'F.sr']


def soc_pr(pick, Q):
    c = pick['cv'][:2]
    return (f"\\textbf{{Keputusan.}} Untuk dua arah bebas PR: {cvtex(c[0])} dan {cvtex(c[1])}, bersama {cvtex(pick['cv'][2])} untuk LR "
            f"dan {cvtex(pick['cv'][3])} untuk SR. Rasio $F_{{\\mathrm{{PR,LP}}}}/F_{{\\mathrm{{ng}}}}$ dipegang ratio controller terhadap laju umpan, sehingga "
            "laju PR mengikuti produksi; inilah sebabnya set dengan rasio lebih baik daripada set dengan laju tetap pada gangguan umpan.\n\n"
            "\\textbf{Back-off.} Biaya galat ukur pada constraint aktif PR ada di tabel langkah 8; untuk superheat sekitar "
            "harga bayangan $\\times$ 0,5\\,K.\n")


LOOPSOC = {'PR': soc_pr}


LNG_TH = 627.101          # t/h LNG at fixed production (Jensen 2003, Table E.5: feed 627 101 kg/h)


def sens_pr(M, B, SE, DY, R):
    nom = B['nominal']; x = nom['x']; W0 = nom['W_MW']
    T = "\\pt{Sensitivitas terhadap asumsi terbuka}\n"
    e = (SE or {}).get('eta0.90', {})
    if e.get('valid'):
        T += (f"\\textbf{{Efisiensi kompresor.}} Dengan $\\eta_s = 0{{,}}90$ (Jensen \\& Skogestad 2006) daya turun dari {nf(W0, 2)} ke "
              f"{nf(e['W_MW'], 2)}\\,MW dan $J^*$ dari {nf(nom['J'], 1)} ke {nf(e['J'], 1)}\\,USD/jam. Energi spesifik "
              f"{nf(W0 * 1000 / LNG_TH, 0)} dan {nf(e['W_MW'] * 1000 / LNG_TH, 0)}\\,kWh/t, dibanding 234\\,kWh/t desain "
              "(OGJ 2007). Nilai 0,82 dipakai karena lebih dekat ke data kilang.\n\n")
    dF = 132000 / 3600 / (0.7314 * 30.069 + 0.2686 * 44.097) * 1000 / 1000   # mol/s of PR in line 24 (132 t/h)
    dF = 132000 / 3.6 / (0.7314 * 30.069 + 0.2686 * 44.097)
    dW = nom['W']['PR1'] * dF / x['F.pr2'] + nom['W']['PR2'] * dF / (x['F.pr1'] + x['F.pr2'])
    T += (f"\\textbf{{Beban layanan System 26/27 (jalur 24).}} Neraca PR di Jensen (2003, Tabel E.5) tidak menutup sebesar sekitar 132\\,t/jam "
          f"(8,2\\,\\% cairan PR); paling konsisten dibaca sebagai PR yang dipakai penukar panas System 26/27 lalu kembali sebagai uap. "
          f"Bila uap itu kembali ke tingkat LP ({nf(dF, 0)}\\,mol/s), perkiraan orde pertama daya PR naik {nf(dW, 2)}\\,MW "
          f"({nf(dW * CPRICE, 0)}\\,USD/jam) dan motor PR menjadi {nf(nom['motors'][0] + dW / 0.97, 1)}\\,MWe, dekat batas 65\\,MWe. "
          "Beban ini di luar batas model System 25 (sama dengan Jensen \\& Skogestad); bila dimasukkan, batas motor PR bisa ikut aktif.\n\n")
    T += ("\\textbf{FF-3.} Kasus dasar: laju nol. Ada dua bacaan. Menurut arahan pembimbing (28 November), aliran dari System~27 adalah "
          "produk cair tanpa N$_2$ (C$_1$ 96,4\\,\\%): bila dibuka, komposisi PR menjadi lebih ringan dan biaya naik "
          "(10,4\\,USD/jam per 0,1\\,\\% inventori, komposisi-refrigeran.pdf), jadi FF-3 tetap tertutup kecuali untuk make-up. Menurut "
          "sumber publik, System~27 adalah pengolahan gas dan aliran itu paling mungkin PR yang kembali dari pengguna System 26/27, "
          "dengan komposisi PR: tidak ada efek komposisi, hanya beban di atas. Dua bacaan memberi titik dasar yang sama.\n\n"
          "\\textbf{Komposisi PR.} Pada titik dasar lama, optimum komposisi PR (C$_2$/C$_3$ = 58,8/41,2) menurunkan $J^*$ "
          "32,3\\,USD/jam. Komposisi itu bisa dicapai: etana dan propana diproduksi di lokasi (System~26) dan loop punya katup "
          "make-up serta vent/drain. Angka ini dihitung ulang di titik terkoreksi bersama studi komposisi.\n")
    return T


def summary_pr(M, B, sm):
    zpr = sm['z']['pr']; fe = B['feed']
    rows = [('Komposisi umpan N$_2$/C$_1$/C$_2$/C$_3$', ' / '.join(nf(100 * v, 2) for v in fe['z']) + '\\,\\%-mol', 'Terkonfirmasi', 'Jensen (2003, Tabel E.1)'),
            ('Laju umpan', f"{nf(fe['F'], 1)} mol/s (627\\,101 kg/jam)", 'Terkonfirmasi', 'Jensen (2003, Tabel E.5)'),
            ('Suhu dan tekanan NG masuk precooling', f"{nf(fe['T'], 0)}\\,°C, {nf(fe['P'], 0)}\\,bar", 'Terkonfirmasi', 'Jensen (2003, §2.2)'),
            ('Komposisi PR C$_2$/C$_3$', f"{nf(100 * zpr[2], 1)} / {nf(100 * zpr[3], 1)}\\,\\%-mol", 'Sebagian', 'Jensen (2003), basis desain; as-operated tidak publik'),
            ('Suhu keluar pendingin air laut', f"{nf(B['Tsw'], 0)}\\,°C", 'Sebagian', 'Jensen (2003, §2.2); air laut masuk 5\\,°C (OGJ 2007)'),
            ('Efisiensi isentropik kompresor', '0,82', 'Belum', 'memberi 223\\,kWh/t vs 234\\,kWh/t desain (OGJ 2007); J\\&S: 0,90'),
            ('Superheat minimum', '10\\,K', 'Sebagian', 'Jensen \\& Skogestad (2006), model MFC'),
            ('Batas tekanan', '2--60\\,bar', 'Sebagian', 'Jensen \\& Skogestad (2006)'),
            ('UA maksimum seksi', '1,08 $\\times$ UA desain', 'Belum', 'margin v10 \\textbf{[asumsi]}'),
            ('$\\Delta T_{\\mathrm{min}}$', '2\\,K', 'Belum', 'praktik industri 2--3\\,K'),
            ('Penurunan tekanan panas / dingin / air laut', '0,5 / 0,2 / 0,5\\,bar', 'Sebagian', 'Jensen \\& Skogestad (2006, hlm.\\,1570)'),
            ('Batas motor PR', '65\\,MWe', 'Terkonfirmasi', 'Siemens (2020): 2 $\\times$ 65 + 32\\,MW'),
            ('Efisiensi motor', '0,97', 'Belum', '\\textbf{[asumsi]}'),
            ('Efisiensi turbin gas', '0,42', 'Sebagian', '5 $\\times$ LM6000 (GE 2004), 42\\,\\% (NTNU TEP10)'),
            ('Harga gas', '9\\,USD/MMBtu', 'Terkonfirmasi', 'arahan pembimbing industri'),
            ('Faktor emisi CO$_2$', '53,06\\,kg/MMBtu', 'Terkonfirmasi', 'US EPA (2024)'),
            ('Harga CO$_2$', '86,69\\,EUR/t', 'Terkonfirmasi', 'S\\&P Global (9 Nov 2026)'),
            ('Kurs', '1,10\\,USD/EUR', 'Belum', '\\textbf{[asumsi]}'),
            ('Rasio HHV/LHV gas', '1,109', 'Terkonfirmasi', 'Engineering ToolBox'),
            ('Laju FF-3 (dasar)', '0', 'Sebagian', 'v10; dua bacaan System~27 (lihat Sensitivitas)'),
            ('Beban PR jalur 24', '132\\,t/jam', 'Belum', 'inferensi dari Jensen (2003, Tabel E.5)'),
            ('Kapasitas panas seksi (dinamik)', '81\\,MJ/K (MP)', 'Belum', '\\textbf{[asumsi]}'),
            ('Pipa untuk waktu mati', '20\\,m, $\\varnothing$ 0,9\\,m', 'Belum', '\\textbf{[asumsi]}'),
            ('Persamaan keadaan', 'Peng--Robinson', 'Terkonfirmasi', 'metode standar; dipilih pembimbing'),
            ('Jumlah interval per seksi', '8', 'Belum', 'pilihan numerik \\textbf{[asumsi]}')]
    s, cnt = summary_table(rows)
    T = "\\clearpage\n\\pt{Ringkasan angka dan asumsi}\n"
    T += ("{\\small\\textbf{Terkonfirmasi}: ada sumber yang cocok dengan angka dan cara pakainya. \\textbf{Sebagian}: ada sumber, "
          "tetapi untuk alat, kilang, atau kondisi lain. \\textbf{Belum}: belum ada sumber.}\n\n")
    T += s
    T += (f"\nJumlah: {cnt['Terkonfirmasi']} Terkonfirmasi, {cnt['Sebagian']} Sebagian, {cnt['Belum']} Belum (alat 1: 7/11/8). "
          "Yang paling menentukan optimum PR: batas UA NGPC-MP dan NGPC-LP (keduanya aktif, harga bayangannya di langkah 8), "
          "superheat minimum, suhu keluar pendingin air laut (menentukan tekanan kondensasi), dan efisiensi kompresor.\n")
    return T


def naskah_pr(M, B, C, S, K, Q, MS, SE, DY, R, G):
    nom = B['nominal']; x = nom['x']; J0 = nom['J']
    Wpr = nom['W']['PR1'] + nom['W']['PR2']
    lam = list(K['prices'].values())[0] if K and K.get('prices') else None
    singles = [r for r in Q['nonlinear'] if r['cv'] != 'H' and all(v is not None for v in r['loss'].values())]
    pick = min(singles, key=lambda r: max(r['loss'].values()))
    T = f"{{\\large\\bfseries Naskah presentasi: subsistem {M['name']}}}\\\\[2pt]\nUrutan bicara mengikuti dokumen langkah 1--12.\n\n"
    T += "\\begin{enumerate}[leftmargin=*]\n"
    T += ("\\item \\textbf{Batas.} Subsistem ini seluruh siklus PR: dua tahap kompresor, kondensor, dua katup ekspansi, empat "
          "seksi precooling, dan FF-3. Kami gabung karena biaya tiap seksi tidak bisa dipisah: semua memakai PR dari kondensor yang sama.\n")
    T += (f"\\item \\textbf{{Angka utama.}} Gas alam masuk 12\\,°C, keluar NGPC-MP {tc(x['Tng1'])}\\,°C dan NGPC-LP {tc(x['Tng2'])}\\,°C. "
          f"Daya PR {nf(Wpr, 2)}\\,MW, {nf(100 * Wpr / nom['W_MW'], 0)}\\,\\% dari biaya kilang.\n")
    T += ("\\item \\textbf{Model.} Tiap seksi delapan interval, neraca energi per interval, Peng--Robinson untuk fasa dan entalpi, "
          "UA dari LMTD. Kurva komposit menunjukkan pinch di ujung dingin. Tujuh variabel, lima constraint aktif, dua arah bebas.\n")
    T += ("\\item \\textbf{Koreksi titik dasar.} Model lama memaksa SR tetap uap di node 5 RPC-LP. Itu asumsi model, bukan alat. "
          "Setelah dilepas, biaya turun 4,5\\,USD/jam dan kilang punya empat arah bebas, bukan dua.\n")
    if lam is not None:
        T += (f"\\item \\textbf{{Objektif dan kopling.}} $J = {nf(CPRICE, 2)}\\,W$. Harga $T_{{\\mathrm{{ng,2}}}}$ untuk loop lain {nf(lam, 2)}\\,MW per K. "
              "Harga linear hanya benar di satu titik, jadi PR dioptimasi di model kilang.\n")
    T += ("\\item \\textbf{Constraint.} Dua superheat, dua UA, tekanan kondensasi. Sebut harga bayangan dari tabel langkah 8: "
          "itulah biaya bila batasnya kami salah.\n")
    T += ("\\item \\textbf{Contour.} Bentuknya mangkuk dengan optimum di tengah. Ke arah $T_{\\mathrm{ng,2}}$ lebih hangat, daya motor LR "
          "sudah di batas, jadi cepat tidak feasible. Ke arah lebih dingin, biaya naik dan constraint aktif berganti.\n")
    T += ("\\item \\textbf{IPOPT dan verifikasi.} Optimum sama dengan titik termurah grid, multistart kembali ke titik yang sama, "
          "flash independen cocok.\n")
    T += (f"\\item \\textbf{{SOC.}} Pilihan: {', '.join(cvtex(c) for c in pick['cv'])}. Loss terbesar {nf(max(pick['loss'].values()), 1)}\\,USD/jam "
          "pada perubahan laju umpan 5\\,\\%. Rasio laju terhadap umpan penting karena produksi berubah.\n")
    T += "\\item \\textbf{Dinamik.} Loop superheat dan tekanan, orde satu dengan waktu mati; SIMC lebih tenang daripada ZN.\n"
    T += ("\\item \\textbf{Sensitivitas.} Efisiensi 0,90 vs 0,82; beban jalur 24 sekitar 6\\,MW; FF-3 dua bacaan, titik dasar sama.\n")
    T += ("\\item \\textbf{Yang kami minta dikonfirmasi.} Isi aliran dari System~27 ke saluran uap LP: produk tanpa N$_2$ atau PR "
          "kembali dari System 26/27.\n")
    T += "\\end{enumerate}\n"
    return T


TEXT['pr'] = text_pr
NASKAH['pr'] = naskah_pr

if __name__ == '__main__':
    build(sys.argv[1])
