#!/usr/bin/env python3
"""One-page v10 update for the unit studies made on the earlier plant model (equipment 01, 02, 04, 05).

    python3 equipment/tools/unitv10.py

Each page gives the unit's steps 1-3 numbers at the corrected v10 point (loop_<L>_base.json) and says where steps 4-12
stand: for the exchangers inside a refrigerant loop, in the loop document (the loops are not separable, 4 Dec rule);
for the feed seawater cooler, the downstream price of its outlet temperature recomputed with v10
(feed_temperature.json) and compared with the price the unit study used. Writes '<name>-v10.pdf' in each folder.
"""
import sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from loopdoc import PRE, load, nf, tc, tab, K0, CPRICE

ROOT = pathlib.Path(__file__).resolve().parents[2]
EQ = ROOT / 'equipment'
HEAD = ("Model kilang: v10 (equation-oriented, CasADi + IPOPT, Peng--Robinson, basis data Statoil/Jensen 2003), titik mode~I "
        "terkoreksi, batas motor dibaca sebagai daya poros (IEC 60034-1). Dokumen 1--12 di folder ini dibuat dengan model "
        "kilang sebelumnya (optim/mfc); halaman ini memberi angka v10 untuk alat yang sama.\n\n")


def sec_rows(B, names):
    rows = []
    for s in names:
        d = B['sections'][s]
        hot = [d['Tlo']] + [a for a, b in d['nodes']] + [d['Thi']]
        ce = B['cold_ends'][s]
        cold = [ce[0]] + [b for a, b in d['nodes']] + [ce[1]]
        dtm = min(h - c for h, c in zip(hot, cold))
        act = f'{s}.UA+' in B['nominal']['active']
        rows.append([s, nf(d['Q'], 2), nf(d['UA'], 3) + (' (pada batas)' if act else ''), tc(d['Thi']), tc(d['Tlo']), nf(dtm, 2)])
    return tab('l r l r r r', ['Seksi', '$Q$ (MW)', 'UA (MW/K)', '$T$ panas masuk (°C)', '$T$ panas keluar (°C)', '$\\Delta T$ terkecil (K)'],
               rows, small=True)


def page(folder, name, title, body):
    out = EQ / folder
    tex = PRE + f"{{\\Large\\bfseries {title}}}\\\\[4pt]\n" + HEAD + body + '\\end{document}\n'
    (out / f'{name}-v10.tex').write_text(tex)
    for _ in range(2):
        r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', f'{name}-v10.tex'], cwd=out,
                           capture_output=True, encoding='utf-8', errors='replace')
    if r.returncode:
        print(r.stdout[-2000:]); raise SystemExit('pdflatex failed: ' + name)
    for ext in ('aux', 'log', 'out'):
        (out / f'{name}-v10.{ext}').unlink(missing_ok=True)
    print('built', out / f'{name}-v10.pdf')


def loop_unit(folder, name, title, L, secs, doc):
    B = load(f'loop_{L}_base')
    body = ("\\textbf{Langkah 1--3 pada v10.} Angka seksi penukar panas di titik dasar:\n\n" + sec_rows(B, secs) +
            f"\n\\textbf{{Langkah 4--12.}} Alat ini bagian dari subsistem {L.upper()} (siklus {L.upper()} lengkap). Uji kopling menurut "
            "aturan 4 Desember menunjukkan subsistem itu tidak terpisah dari kilang: harga linear pada antarmukanya tidak menggeser "
            "optimumnya, dan subsistem yang dioptimasi sendiri memilih titik yang lebih mahal bagi kilang. Karena itu disturbance, "
            "MV, CV, constraint, contour, IPOPT, verifikasi, dan SOC alat ini dihitung pada tingkat subsistem, di "
            f"\\texttt{{{doc}}}. Angka di dokumen 1--12 lama tidak dipakai lagi.\n")
    page(folder, name, title, body)


def soc12(M, S, best):
    """Step 12 of the cooler study (v3_steps.main) with the price in M.V0C; nothing is written to the old result files."""
    import numpy as np
    K = 273.15
    D = [dict(Tsi=a + K, Tin=b + K, scale=c, ua=1.0) for a in (4.0, 6.0, 8.0) for b in (35.0, 40.0, 45.0) for c in (0.9, 1.0, 1.1)]
    opt = [S.ipopt(d)[0] for d in D]
    sp_Tmix = best['Tmix']
    pol = {'Tso 15.0 (m), beta 0': lambda d: S.m_for(lambda r: r['Tso'], M.TSO_MAX, 0.0, d),
           'Tso 14.5 (m), beta 0': lambda d: S.m_for(lambda r: r['Tso'], M.TSO_MAX - S.SENSOR, 0.0, d),
           f'Tso optimum {best["Tso"] - K:.2f} (m), beta 0': lambda d: S.m_for(lambda r: r['Tso'], best['Tso'], 0.0, d),
           'Tmix nominal (m), beta 0': lambda d: S.m_for(lambda r: r['Tmix'], sp_Tmix, 0.0, d),
           'm constant, beta 0': lambda d: M.operate(best['m'], 0.0, d),
           'm design, Tmix 12 C by bypass': lambda d: S.beta_for(lambda r: r['Tmix'], 12.0 + K, M.M_D, d)}
    out = {}
    for name, f in pol.items():
        L = []; viol = 0; viol_err = 0
        for d, o in zip(D, opt):
            r = f(d)
            if r is None:
                L.append(np.nan); viol += 1; continue
            c = M.cons(r, d)
            bad = any(v < -1e-4 for v in c.values())
            bad_err = c['C1'] < S.SENSOR - 1e-4 if 'Tso' in name else bad
            viol += bad; viol_err += bad_err
            L.append(np.nan if bad else M.J(r) - o['J'])
        L = np.array(L, float)
        out[name] = dict(mean=float(np.nanmean(L)), worst=float(np.nanmax(L)), violations=int(viol), violations_with_sensor_error=int(viol_err))
    return out


def pname(k):
    """Policy names of the cooler study in the document's words."""
    import re
    m = re.match(r'Tso (?:optimum )?([0-9.]+) \(m\), beta 0', k)
    if m:
        v = m.group(1).replace('.', ',')
        return f"$T_{{so}}$ = {v}\\,°C lewat laju air laut" + (" (optimum nominal)" if 'optimum' in k else '') + ", bypass tertutup"
    return {'Tmix nominal (m), beta 0': 'suhu gas ke NGPC nominal lewat laju air laut, bypass tertutup',
            'm constant, beta 0': 'laju air laut tetap, bypass tertutup',
            'm design, Tmix 12 C by bypass': 'laju air laut desain, suhu gas 12\\,°C lewat bypass'}.get(k, k)


def soc_text(soc):
    ok = {k: v for k, v in soc.items() if v['violations'] == 0}
    if not ok: return "Tidak ada kebijakan yang feasible di semua kasus.\n"
    b = min(ok, key=lambda k: ok[k]['worst'])
    return (f"Kebijakan terbaik yang feasible di semua kasus: {pname(b)} (loss terburuk {nf(ok[b]['worst'], 2)}\\,kW, sekitar "
            f"{nf(ok[b]['worst'] / 1000 * CPRICE, 2)}\\,USD/jam).\n")


def feed_cooler():
    """Downstream price of the delivered gas temperature from v10, and the cooler's optimum with it (01 code, v3_steps.ipopt)."""
    import numpy as np, json
    F = load('feed_temperature')
    pts = sorted([p for p in F['points'] if p.get('valid')], key=lambda p: p['dT'])
    W0 = [p for p in pts if p['dT'] == 0][0]['W_MW']
    x = np.array([p['dT'] for p in pts]); y = np.array([(p['W_MW'] - W0) * 1000 for p in pts])
    c = np.polyfit(x, y, 2); c[-1] = 0.0                      # kW, in (T - 12 C), through zero at 12 C
    slope = c[-2]
    code = EQ / '01-seawater-cooler' / 'code'
    sys.path.insert(0, str(code))
    import v3 as M, v3_steps as S
    old_c = M.load_v0().copy()
    res = {}
    for tag, cc in (('lama', old_c), ('v10', c)):
        M.V0C = np.array(cc, float)
        best, _ = S.ipopt()
        res[tag] = best
    M.V0C = np.array(c, float)
    soc = soc12(M, S, res['v10'])
    M.V0C = None
    (EQ / '01-seawater-cooler' / 'results' / 'v0_plant_v10.json').write_text(json.dumps(dict(
        source='model/v10/results/feed_temperature.json', units='kW', T_ref_C=12.0, degree=2, coef_kW=list(map(float, c)),
        slope_kW_per_K=float(slope), points=pts, soc=soc, optimum={k: {kk: (vv if not isinstance(vv, np.floating) else float(vv))
                                                             for kk, vv in v.items()} for k, v in res.items()}), indent=1, default=float))
    rows = [[nf(F['T0_C'] + p['dT'], 1), nf(p['W_MW'], 3), nf(p['J'], 1)] for p in pts]
    body = ("\\textbf{Harga suhu gas keluar cooler (langkah 7).} Dokumen 1--12 memakai harga hilir dari model kilang sebelumnya: "
            f"{nf(old_c[-2], 0)}\\,kW per K pada 12\\,°C. Dengan v10, suhu gas masuk kotak dingin digeser dan semua variabel operasi kilang "
            "dioptimasi ulang:\n\n" +
            tab('r r r', ['$T$ gas (°C)', 'Daya kompresor (MW)', '$J^*$ (USD/jam)'], rows, small=True) +
            f"\nPolinom kuadrat lewat titik-titik itu: kemiringan di 12\\,°C {nf(slope, 0)}\\,kW per K "
            f"({nf(slope / 1000 * CPRICE, 1)}\\,USD/jam per K), {nf(100 * (slope / old_c[-2] - 1), 0)}\\,\\% di atas harga lama.\n\n")
    AL = {'C1': 'C1 ($T_{so} \\le 15$\\,°C)', 'beta closed': 'bypass tertutup', 'C2': 'C2 (pendekatan suhu)', 'C4': 'C4 ($T$ gas minimum)'}
    lab = lambda a: ', '.join(AL.get(x, x) for x in a) if a else 'tidak ada'
    rr = [[k, nf(v['m'], 0), nf(v['beta'], 3), tc(v['Tso'], 2), tc(v['Tmix'], 2), lab(v['active'])] for k, v in res.items()]
    body += ("\\textbf{Optimum cooler (langkah 10) dengan kedua harga}, model cooler dan constraint dokumen 1--12:\n\n" +
             tab('l r r r r L', ['Harga', 'Air laut (kg/s)', '$\\beta$ bypass', '$T_{so}$ (°C)', '$T$ gas ke NGPC (°C)', 'Constraint aktif'],
                 rr, small=True))
    same = res['lama']['active'] == res['v10']['active']
    srows = [[pname(k), nf(v['mean'], 2), nf(v['worst'], 2), f"{v['violations']} / {v['violations_with_sensor_error']}"] for k, v in soc.items()]
    body += ("\n" + ("Active set sama, jadi struktur kontrol cooler di langkah 12 tetap; setpoint bergeser sesuai tabel. " if same else
                     "Active set berubah dengan harga v10: C1 tidak lagi aktif, jadi struktur kontrol cooler di langkah 12 dihitung ulang (tabel di bawah). ") +
             "Basis data cooler (Jensen 2003, laju 627\\,101\\,kg/jam, komposisi umpan) sama dengan basis v10, jadi langkah 1--6 dan 8 "
             "di dokumen 1--12 tetap.\n\n"
             "\\textbf{Uji SOC (langkah 12) dengan harga v10}, 27 kasus disturbance dokumen 1--12 (air laut 4/6/8\\,°C, gas 35/40/45\\,°C, "
             "laju 90/100/110\\,\\%), loss dalam kW terhadap optimum tiap kasus:\n\n" +
             tab('L r r l', ['Kebijakan', 'Loss rata-rata', 'Loss terburuk', 'Melanggar / bila galat sensor 0,5 K'], srows, small=True) +
             "\n" + soc_text(soc))
    page('01-seawater-cooler', 'seawatercooler', 'Cooler air laut gas umpan: pembaruan v10', body)
    return slope, res


if __name__ == '__main__':
    loop_unit('02-precooler', 'precooler', 'Precooler NG dan refrigeran (NGPC, RPC): pembaruan v10', 'pr',
              ['NGPC-MP', 'RPC-MP', 'NGPC-LP', 'RPC-LP'], 'equipment/07-pr-loop')
    loop_unit('04-liquefaction-swhe', 'lchx', 'Liquefaction SWHE (LCHX): pembaruan v10', 'lr', ['LCHX'], 'equipment/09-lr-loop')
    loop_unit('05-subcooling-swhe', 'schx', 'Subcooling SWHE (SCHX): pembaruan v10', 'sr', ['SCHX'], 'equipment/08-sr-loop')
    print('feed cooler', feed_cooler())
