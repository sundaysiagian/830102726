"""Equipment 5 figures: step 3 composite curves, step 9 map over (P_low, F_SR) with every constraint line,
and the NG3 cost against its inlet temperature (the cost equipment 4 pays).
Run: python3 fig_eq5.py [3] [9] [cost]
"""
import json, os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

import glob as _glob, pathlib
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
try:
    _hf = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-figure-style/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
    exec(pathlib.Path(max(_hf, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _hf}) == 1 else "/helpers-not-found").read_text(encoding="utf-8"))
except OSError:
    print("figure helpers not loaded")

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
RES = os.path.join(HERE, '..', 'results')
BOX = dict(boxstyle='round,pad=0.2', fc='w', ec='none', alpha=0.85)
plt.rcParams.update({'font.size': 9, 'axes.labelsize': 9, 'xtick.labelsize': 8, 'ytick.labelsize': 8,
                     'axes.titlesize': 9, 'legend.fontsize': 8})


def check(fig, name):
    fig.savefig(os.path.join(HERE, '..', name), dpi=400)
    print('wrote', name)
    try:
        chk = render_check(fig, final_width_in=7.2, min_pt=7)
        print('render_check:', {k: v for k, v in chk.items() if v} or 'nothing found')
    except NameError:
        print('render_check: helpers not loaded')


def fig3():
    import schx as S
    d0 = json.load(open(os.path.join(RES, 'schx_steps1_3.json')))
    k = [k for k in d0 if k.startswith('NOMINAL')][0]
    d = S.evaluate(d0[k]['P_low'], d0[k]['m_sr'], S.T_LNG, N=400)
    q = d['q'] / 1e6
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.2))
    a.plot(q, d['Th'] - S.K, color='#c0392b', lw=1.6, label='NG + SR panas')
    a.plot(q, d['Tc'] - S.K, color='#1f4ea1', lw=1.6, label=f"SR menguap, {d['P_low']/1e5:.2f} bar".replace('.', ','))
    a.set_xlabel('Panas dipindahkan dari ujung hangat (MW)'); a.set_ylabel('Suhu (°C)')
    a.set_title(f"a  NG3: beban {d['Q']/1e6:.1f} MW".replace('.', ','), loc='left')
    a.legend(frameon=False, loc='lower left')
    b.plot(q, d['dT'], color='0.2', lw=1.5)
    b.axhline(1.0, color='#1f4ea1', lw=0.9, ls='--')
    b.text(q[-1] * 0.03, 1.15, 'C4: 1 K', color='#1f4ea1', fontsize=7.5)
    b.set_xlabel('Panas dipindahkan dari ujung hangat (MW)'); b.set_ylabel('Selisih suhu panas - dingin (K)')
    b.set_title(f"b  pinch {d['pinch']:.2f} K dekat ujung dingin".replace('.', ','), loc='left')
    b.set_ylim(0, max(d['dT']) * 1.1)
    fig.tight_layout(); check(fig, 'schx_step3_composite.png')


def fig9():
    g = json.load(open(os.path.join(RES, 's9.json'))); s10 = json.load(open(os.path.join(RES, 's10.json')))
    PL, FL = np.array(g['PL']), np.array(g['FL'])
    Z = {k: np.full((len(FL), len(PL)), np.nan) for k in ('W', 'T_LNG', 'SH', 'pinch')}
    for r in g['rows']:
        if 'W' not in r:
            continue
        i = int(np.argmin(abs(FL - r['F_SR']))); j = int(np.argmin(abs(PL - r['P_low'])))
        for k in Z:
            Z[k][i, j] = r[k]
    fig, ax = plt.subplots(figsize=(7.2, 4.3))
    lv = np.linspace(np.nanmin(Z['W']), np.nanmax(Z['W']), 22)
    cf = ax.contourf(PL, FL, Z['W'], levels=lv, cmap='viridis_r')
    cs = ax.contour(PL, FL, Z['W'], levels=lv[::4], colors='w', linewidths=0.5, alpha=0.8)
    ax.clabel(cs, levels=cs.levels[:-1], fmt='%.0f', fontsize=7)
    cb = fig.colorbar(cf, ax=ax, pad=0.015); cb.set_label('J = daya kompresor SR (MW)')
    c1 = ax.contour(PL, FL, Z['T_LNG'], levels=[-155.0], colors='#c0392b', linewidths=1.6)
    c2 = ax.contour(PL, FL, Z['SH'], levels=[10.0], colors='#1f4ea1', linewidths=1.6)
    ax.contour(PL, FL, Z['pinch'], levels=[1.0], colors='0.25', linewidths=1.0, linestyles='--')
    ax.contour(PL, FL, Z['W'], levels=[65.0], colors='#e67e22', linewidths=1.2, linestyles='-.')
    bad = (Z['T_LNG'] > -155.0) | (Z['SH'] < 10.0) | (Z['pinch'] < 1.0)
    ax.contourf(PL, FL, bad.astype(float), levels=[0.5, 1.5], colors='none', hatches=['//'])
    a = s10['rigorous_C1']; dz = s10['active']
    ax.plot(dz['P_low'], dz['F_SR'], 'o', mfc='w', mec='k', ms=6, zorder=6)
    ax.annotate('desain (superheat 10 K)', xy=(dz['P_low'], dz['F_SR']), xytext=(3.25, 700), fontsize=8, bbox=BOX,
                arrowprops=dict(arrowstyle='-', lw=0.7))
    ax.plot(a['P_low'], a['F_SR'], '*', mfc='w', mec='k', ms=14, zorder=7)
    ax.annotate(f"optimum ({a['P_low']:.2f} bar; {a['F_SR']:.0f} t/h)\nhanya C1 aktif, superheat {a['SH']:.1f} K".replace('.', ','),
                xy=(a['P_low'], a['F_SR']), xytext=(PL[0] + 0.05, FL[-1] - 25), fontsize=8, bbox=BOX,
                arrowprops=dict(arrowstyle='-', lw=0.7))
    ax.text(PL[-1] - 0.02, FL[0] + 8, 'arsir: melanggar C1, C2 atau C4', ha='right', fontsize=7.5, bbox=BOX)
    from matplotlib.lines import Line2D
    h = [Line2D([], [], color='#c0392b', lw=1.6), Line2D([], [], color='#1f4ea1', lw=1.6),
         Line2D([], [], color='0.25', lw=1.0, ls='--'), Line2D([], [], color='#e67e22', lw=1.2, ls='-.')]
    fig.legend(h, ['C1: LNG = -155 °C', 'C2: superheat = 10 K', 'C4: beda suhu = 1 K', 'C5: daya = 65 MW'],
               loc='lower center', ncol=4, frameon=False, bbox_to_anchor=(0.45, 0.0))
    ax.set_xlabel('Tekanan rendah SR, $P_{low}$ (bar)'); ax.set_ylabel('Laju SR, $F_{SR}$ (t/h)')
    ax.set_title('J atas dua MV dengan semua constraint', loc='left')
    fig.tight_layout(rect=(0, 0.06, 1, 1)); check(fig, 'schx_step9_map.png')


def figcost():
    c = json.load(open(os.path.join(RES, 'ng2_cost.json')))['rows']
    c = [r for r in c if 'W' in r]
    T = np.array([r['T_in'] for r in c]); W = np.array([r['W'] for r in c])
    p = json.load(open(os.path.join(RES, 'probe_Tin_Psr44.json')))['44.00']
    fig, ax = plt.subplots(figsize=(7.2, 3.4))
    ax.plot(T, W, 'k-o', ms=3, lw=1.6, label='model NG3, SR 38 bar (Jensen 2003)')
    ax.plot([r['T_in'] for r in p], [r['W'] for r in p], 's--', color='0.45', ms=3, lw=1.2, label='SR 44 bara (Havtil 2024), superheat 10 K')
    mf = json.load(open(os.path.join(HERE, '..', '..', '04-liquefaction-swhe', 'results', 'downstream_Tng3_plant.json')))
    tt = np.linspace(*mf['range_C'], 50)
    f = lambda t: np.polyval(mf['coef_MW'], t - mf['T_ref_C'])
    W0 = float(np.interp(-78.6, T, W))
    ax.plot(tt, W0 + f(tt) - f(-78.6), ':', color='#1f4ea1', lw=1.6, label='optim/mfc (basis J&S 2006), digeser ke 63,6 MW')
    ax.axhline(65.0, color='#e67e22', lw=1.2, ls='-.')
    ax.text(T[0] + 0.1, 65.6, 'motor SR 65 MWe', color='#e67e22', fontsize=7.5)
    ax.axvline(-78.6, color='0.5', lw=0.8, ls=':'); ax.axvline(-71.05, color='0.5', lw=0.8, ls=':')
    ax.text(-78.5, ax.get_ylim()[1] * 0.98, 'desain\nNG2', fontsize=7.5, va='top')
    ax.text(-70.95, ax.get_ylim()[1] * 0.98, 'NG2 dengan\nbiaya optim/mfc', fontsize=7.5, va='top')
    ax.set_xlabel('Suhu masuk NG3 = suhu keluar NG2 (°C)'); ax.set_ylabel('Daya kompresor SR (MW)')
    ax.set_title('Biaya hilir NG2: daya SR di optimum NG3 (LNG -155 °C ditahan)', loc='left')
    ax.legend(frameon=False, loc='lower right')
    fig.tight_layout(); check(fig, 'schx_ng2_cost.png')


def figcv():
    sc = [r for r in json.load(open(os.path.join(RES, 'shcurve.json'))) if 'W' in r]
    s10 = json.load(open(os.path.join(RES, 's10.json'))); o = s10['rigorous_C1']; dz = s10['active']
    s11 = json.load(open(os.path.join(RES, 's11.json')))
    sh = np.array([r['SH_held'] for r in sc]); W = np.array([r['W'] for r in sc]); pin = np.array([r['pinch'] for r in sc])
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.6))
    ax = axs[0]
    ok = pin >= 1.0 - 0.02
    ax.plot(sh[ok], W[ok], 'k-', lw=1.8)
    k0 = int(np.argmax(~ok)) - 1
    ax.plot(sh[k0:], W[k0:], 'k:', lw=1.2)
    ax.axvspan(sh.min() - 0.2, 10.0, color='#1f4ea1', alpha=0.10, lw=0); ax.axvline(10.0, color='#1f4ea1', lw=1.4)
    ax.axvspan(o['sh_max'], sh.max() + 0.2, color='0.5', alpha=0.15, lw=0); ax.axvline(o['sh_max'], color='0.3', lw=1.0, ls='--')
    ax.set_xlim(sh.min() - 0.2, sh.max() + 0.2)
    ax.plot(o['SH'], o['W'], '*', mfc='w', mec='k', ms=13, zorder=6)
    ax.plot(dz['SH'], dz['W'], 'o', mfc='w', mec='k', ms=6, zorder=6)
    yl = ax.get_ylim()
    ax.annotate(f"optimum {o['SH']:.2f} K\n{o['W']:.3f} MW".replace('.', ','), xy=(o['SH'], o['W']),
                xytext=(10.4, yl[0] + 0.72 * (yl[1] - yl[0])), fontsize=7.5, bbox=BOX, arrowprops=dict(arrowstyle='-', lw=0.6))
    ax.annotate(f"desain 10 K\n{dz['W']:.3f} MW".replace('.', ','), xy=(dz['SH'], dz['W']),
                xytext=(8.2, yl[0] + 0.25 * (yl[1] - yl[0])), fontsize=7.5, bbox=BOX, arrowprops=dict(arrowstyle='-', lw=0.6))
    ax.text(8.1, yl[1] - 0.02 * (yl[1] - yl[0]), 'C2: superheat < 10 K', color='#1f4ea1', fontsize=7.5, va='top')
    ax.text(o['sh_max'] + 0.08, yl[1] - 0.02 * (yl[1] - yl[0]), 'C4', color='0.25', fontsize=7.5, va='top')
    ax.set_xlabel('Superheat SR di suction (K)'); ax.set_ylabel('J = daya kompresor SR (MW)')
    ax.set_title('a  J sepanjang C1 ($T_{LNG}$ = $-155$ °C)', loc='left')
    ax = axs[1]
    tl = [r for r in s11['T_lng']]
    T = np.array([r['limit'] for r in tl]); Wt = np.array([r['W'] for r in tl])
    ax.plot(T, Wt, 'k-o', lw=1.6, ms=3.5, mfc='w')
    ax.axhline(65.0, color='#e67e22', lw=1.2, ls='-.')
    ax.text(-154.75, 65.25, 'C5: motor SR 65 MWe', color='#a04000', fontsize=7.5)
    ax.axvline(-155.0, color='#c0392b', lw=1.0, ls=':')
    i = int(np.argmin(abs(T + 155)))
    ax.plot(T[i], Wt[i], '*', mfc='w', mec='k', ms=13, zorder=6)
    lam = s10['ipopt'][0]['lam_TLNG']
    ax.text(-154.9, Wt[i] + 3.0, f'kemiringan {lam:.2f} MW/K\n(pengali C1, langkah 10)'.replace('.', ','), fontsize=7.5, bbox=BOX)
    ax.set_xlabel('Batas suhu LNG keluar, C1 (°C)'); ax.set_ylabel('J di optimum (MW)')
    ax.set_title('b  Harga constraint C1', loc='left')
    fig.tight_layout(); check(fig, 'schx_cost_cv.png')


if __name__ == '__main__':
    todo = sys.argv[1:] or ['3', '9', 'cost']
    for t in todo:
        {'3': fig3, '9': fig9, 'cost': figcost, 'cv': figcv}[t]()
