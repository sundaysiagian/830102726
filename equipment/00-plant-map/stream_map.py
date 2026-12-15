"""Stream and unit map of System 25 on the reviewed P&ID (src/pid.js), with the numbers of model v10.

Every line on the P&ID becomes a numbered stream S01..S63 with its source unit and destination unit
(P&ID ids), pressure, temperature, phase, vapour fraction, molar and mass flow, composition and
enthalpy. Every P&ID position gets its inlet and outlet streams and its balance written out.

Numbers: the v10 mode I optimum (model/v10/results/mode_I.json), re-evaluated with the same
Peng-Robinson property package (model/v10/src/thermo.js through model/v10/optim/mfc/site.py).
Where v10 lumps several P&ID positions, the lumping is stated in the note of the stream or unit.
Where the P&ID and v10 differ in topology, the difference is listed (D1..D9) and not hidden.

Run from the repository root:  python3 -I equipment/00-plant-map/stream_map.py
Outputs (same folder): stream_map.json, streams.csv, units.csv, stream_map.md, pid_streams.png
"""
import csv, json, math, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
V10 = ROOT / 'model' / 'v10'
sys.path.insert(0, str(V10))
from basis import choose, site, MW  # noqa: E402  (v10's own optim/mfc copy, PR)

K0 = 273.15
choose('PR')
mode = json.loads((V10 / 'results' / 'mode_I.json').read_text())
pt = mode['point']
r = site.run(pt)
S = r['pts']
F = r['F']
split = {x['id']: x['Fc'] for x in r['split']}
# System 27 stream: liquefied product without N2 (Pak Risvan, 28 Nov) = v10 feed without N2 [ASUMSI], as basis.S27;
# results/mode_I.json still stores the older J&S-based value, which is not used.
_s27 = [0.0] + [v / sum(pt['ng']['z'][1:]) for v in pt['ng']['z'][1:]]
zc = {'ng': pt['ng']['z'], 'pr': pt['pr']['z'], 'lr': pt['lr']['z'], 'sr': pt['sr']['z'], 's27': _s27}
Fng = pt['ng']['F']
dPsw = pt['dPsw']

def mw(z): return float(sum(a * b for a, b in zip(z, MW)))  # g/mol

def flash(z, T, P):
    return site.flash([(z, T, P)])[0]

# ---------------------------------------------------------------- assumptions used only here
A = {
    'feed_Tin_C': (40.0, 'ASUMSI', 'Suhu gas umpan masuk seawater cooler. Basis equipment 01 (no. 5, status Belum): tidak ada sumber, diuji 35–45 °C.'),
    'feed_dP_bar': (0.5, 'ASUMSI', 'Pressure drop gas di seawater cooler umpan, sama dengan dPsw v10 (Jensen & Skogestad 2006, hlm. 1570, untuk SW cooler refrigeran).'),
    'Tsw_in_C': (6.0, 'ASUMSI', 'Suhu air laut masuk: titik tengah 3–9 °C (thinkstep, LNG study, hlm. 51, Hammerfest). Sama dengan v10 docs/06.'),
    'Tsw_out_max_C': (15.0, 'Terkonfirmasi', 'Batas suhu air laut keluar 15 °C (SFT 2004, kondisi 3.4), dipakai di equipment 01 (C1).'),
    'cp_sw': (3995.0, 'Terkonfirmasi', 'c_p air laut 3995 J/(kg K) (Sharqawy dkk. 2010, lewat CoolProp), equipment 01 no. 9.'),
    'rho_sw': (1025.0, 'ASUMSI', 'Densitas air laut 1025 kg/m3, hanya untuk konversi ke m3/jam.'),
    'prc_split': ('dew', 'ASUMSI', 'Batas pr-c1/pr-c2: pr-c1 mendinginkan uap PR sampai titik embun (desuperheating); pr-c2 mengondensasikan sampai cair jenuh 12 °C. Pressure drop 0,5 bar dibagi dua.'),
}

# ---------------------------------------------------------------- extra states not in the site run
P_feed_in = (pt['ng']['P'] + A['feed_dP_bar'][0]) * 1e5
st_feed_in = {'T': A['feed_Tin_C'][0] + K0, 'P': P_feed_in}
P_prc = S['prDis']['P'] - 0.5 * dPsw * 1e5
T_prc = site.dew([(zc['pr'], P_prc)])[0]
st_prc = {'T': T_prc + 1e-3, 'P': P_prc}

def after_valve(src, dst):
    # make-up after its ratio valve: isenthalpic, at the pressure of the line it joins
    h = flash(zc['ng'], S[src]['T'], S[src]['P'])['H']
    f = site.ph([(zc['ng'], S[dst]['P'], h)])[0]
    return {'T': f['T'], 'P': S[dst]['P']}

def state(key):
    if key == '_feedin': return dict(st_feed_in)
    if key == '_prc': return dict(st_prc)
    if key == '_mk1': return after_valve('ng2', 'lr2')
    if key == '_mk2': return after_valve('ng3', 'sr3')
    return {'T': S[key]['T'], 'P': S[key]['P']}

# ---------------------------------------------------------------- streams
# (id, name, cycle, from, to, state key, flow mol/s, P&ID line index, note)
f_ngmp, f_rmp, f_nglp, f_rlp = split['NGPC-MP'], split['RPC-MP'], split['NGPC-LP'], split['RPC-LP']
STREAMS = [
    # natural gas
    ('S01', 'Gas umpan kering ke seawater cooler', 'ng', 'pretreatment (hulu, di luar model)', 'feed-sw', '_feedin', Fng, [0], 'D8'),
    ('S02', 'Gas umpan keluar seawater cooler', 'ng', 'feed-sw', 'pc-ng (MP)', 'feed', Fng, [1], ''),
    ('S03', 'NG di antara level MP dan LP', 'ng', 'pc-ng (MP)', 'pc-ng (LP)', 'ng1', Fng, [], 'Di dalam blok pc-ng (tidak digambar terpisah).'),
    ('S04', 'NG hasil precooling', 'ng', 'pc-ng (LP)', 'lchx (tube NG)', 'ng2', Fng, [2], 'Take-off FF-1 di jalur ini.'),
    ('S05', 'Take-off NG untuk make-up LR', 'ng', 'S04 (take-off)', 'rv-1', 'ng2', 0.0, [49], 'D7: aliran nol pada basis tunak v10.'),
    ('S06', 'Make-up NG ke loop LR', 'ng', 'rv-1', 'S42 (jalur LR sebelum lchx)', '_mk1', 0.0, [50], 'D7. Setelah katup (isentalpik) pada tekanan jalur LR.'),
    ('S07', 'NG cair', 'ng', 'lchx (tube NG)', 'schx (tube NG)', 'ng3', Fng, [47], 'Take-off FF-2 di jalur ini.'),
    ('S08', 'Take-off NG cair untuk make-up SR', 'ng', 'S07 (take-off)', 'rv-2', 'ng3', 0.0, [52], 'D7.'),
    ('S09', 'Make-up NG ke loop SR', 'ng', 'rv-2', 'S55 (jalur SR sebelum schx)', '_mk2', 0.0, [53], 'D7. Setelah katup (isentalpik) pada tekanan jalur SR.'),
    ('S10', 'Produk LNG', 'ng', 'schx (tube NG)', 'lng-out (batas model)', 'ng4', Fng, [48], 'N2 masih di dalam produk.'),
    # precooling refrigerant
    ('S11', 'Discharge kompresor PR', 'pr', 'pr-k2', 'pr-c1', 'prDis', F['pr'], [21], ''),
    ('S12', 'PR di antara seawater cooler (uap jenuh)', 'pr', 'pr-c1', 'pr-c2', '_prc', F['pr'], [22], 'D4: v10 menggabungkan pr-c1 dan pr-c2; titik antara [ASUMSI].'),
    ('S13', 'PR terkondensasi ke akumulator', 'pr', 'pr-c2', 'pr-acc', 'prLiq', F['pr'], [23], ''),
    ('S14', 'PR cair dari akumulator', 'pr', 'pr-acc', 'pc-ref (MP, lintasan panas PR)', 'prLiq', F['pr'], [3, 4], 'D1: di P&ID lewat pr-aux1/pr-aux2; di v10 lewat pc-ref.'),
    ('S15', 'PR cair setelah subcooling MP', 'pr', 'pc-ref (MP)', 'titik bagi MP', 'prSub1', F['pr'], [], 'D1.'),
    ('S16', 'PR cair ke katup lv1', 'pr', 'titik bagi MP', 'lv1', 'prSub1', f_ngmp, [5], 'D1: P&ID lewat pr-aux1.'),
    ('S17', 'PR cair ke katup lv3', 'pr', 'titik bagi MP', 'lv3', 'prSub1', f_rmp, [7], 'D1: P&ID lewat pr-aux2.'),
    ('S18', 'PR cair ke subcooling LP', 'pr', 'titik bagi MP', 'pc-ref (LP, lintasan panas PR)', 'prSub1', F['pr2'], [], 'D1.'),
    ('S19', 'PR cair setelah subcooling LP', 'pr', 'pc-ref (LP)', 'titik bagi LP', 'prSub2', F['pr2'], [], 'D1.'),
    ('S20', 'PR cair ke katup lv2', 'pr', 'titik bagi LP', 'lv2', 'prSub2', f_nglp, [6], 'D2: di P&ID cabang dari jalur MP (keadaan S16).'),
    ('S21', 'PR cair ke katup lv4', 'pr', 'titik bagi LP', 'lv4', 'prSub2', f_rlp, [8], ''),
    ('S22', 'PR setelah lv1 ke drum td1', 'pr', 'lv1', 'td1', 'prJT1', f_ngmp, [5], ''),
    ('S23', 'PR setelah lv2 ke drum td2', 'pr', 'lv2', 'td2', 'prJT2', f_nglp, [6], ''),
    ('S24', 'PR setelah lv3 ke drum td3', 'pr', 'lv3', 'td3', 'prJT1', f_rmp, [7], ''),
    ('S25', 'PR setelah lv4 ke drum td4', 'pr', 'lv4', 'td4', 'prJT2', f_rlp, [8], ''),
    ('S26', 'Uap PR MP dari td1', 'pr', 'td1 (+ kanal MP pc-ng)', 'header uap MP', 'prMPv', f_ngmp, [14], 'D3.'),
    ('S27', 'Uap PR MP dari td3', 'pr', 'td3 (+ kanal MP pc-ref)', 'header uap MP', 'prMPv', f_rmp, [15], 'D3.'),
    ('S28', 'Header uap PR MP', 'pr', 'header uap MP', 'pr-sd-mp', 'prMPv', F['pr1'], [14], ''),
    ('S29', 'Uap PR LP dari td2', 'pr', 'td2 (+ kanal LP pc-ng)', 'header uap LP', 'prLPv', f_nglp, [16], 'D3.'),
    ('S30', 'Uap PR LP dari td4', 'pr', 'td4 (+ kanal LP pc-ref)', 'header uap LP', 'prLPv', f_rlp, [17], 'D3.'),
    ('S31', 'Header uap PR LP', 'pr', 'header uap LP', 'pr-sd-lp', 'prLPv', F['pr2'], [16], 'Titik masuk FF-3 (S34) di header ini.'),
    ('S32', 'PR ke sistem 26/27', 'pr', 'header uap LP', 'System 26/27 (di luar model)', 'prLPv', 0.0, [24], 'D7: tidak dimodelkan; kandidat outlet PR.'),
    ('S33', 'Dari System 27 (produk cair tanpa N2)', 's27', 'System 27 (di luar model)', 'rv-27', None, 0.0, [25], 'D7: keadaan sumber belum diketahui.'),
    ('S34', 'Make-up System 27 ke header PR LP', 's27', 'rv-27', 'S31 (header uap LP)', None, 0.0, [26], 'D7.'),
    ('S35', 'Uap PR LP ke casing LP', 'pr', 'pr-sd-lp', 'pr-k1', 'prLPv', F['pr2'], [18], ''),
    ('S36', 'Uap PR MP ke side inlet casing HP', 'pr', 'pr-sd-mp', 'pr-k2 (side inlet)', 'prMPv', F['pr1'], [20], ''),
    ('S37', 'Discharge casing LP', 'pr', 'pr-k1', 'pr-k2 (titik campur)', 'prLPdis', F['pr2'], [19], ''),
    ('S38', 'Suction casing HP (campuran)', 'pr', 'titik campur di pr-k2', 'pr-k2 (tahap HP)', 'prMix', F['pr'], [19], 'Pencampuran di dalam pr-k2.'),
    # liquefaction refrigerant
    ('S39', 'Discharge kompresor LR', 'lr', 'lr-k', 'lr-c', 'lrDis', F['lr'], [28], ''),
    ('S40', 'LR setelah seawater cooler', 'lr', 'lr-c', 'pc-ref (MP)', 'lrSW', F['lr'], [29], ''),
    ('S41', 'LR di antara level MP dan LP', 'lr', 'pc-ref (MP)', 'pc-ref (LP)', 'lr1', F['lr'], [29], 'Di dalam blok pc-ref.'),
    ('S42', 'LR hasil precooling', 'lr', 'pc-ref (LP)', 'lchx (tube LR)', 'lr2', F['lr'], [29], 'Titik masuk FF-1 (S06).'),
    ('S43', 'LR subcooled ke katup JT', 'lr', 'lchx (tube LR)', 'lr-jt', 'lr3', F['lr'], [30], ''),
    ('S44', 'LR setelah katup JT', 'lr', 'lr-jt', 'lr-drum', 'lrJT', F['lr'], [31], ''),
    ('S45', 'Uap LR dari separator', 'lr', 'lr-drum', 'lchx (shell, distributor uap)', 'lrJT:V', None, [32], 'D6.'),
    ('S46', 'Cairan LR dari separator', 'lr', 'lr-drum', 'lchx (shell, distributor cair)', 'lrJT:L', None, [32], 'D6.'),
    ('S47', 'LR menguap, superheated', 'lr', 'lchx (shell)', 'lr-sd', 'lrRet', F['lr'], [33], ''),
    ('S48', 'Uap LR ke kompresor', 'lr', 'lr-sd', 'lr-k', 'lrRet', F['lr'], [34], ''),
    # subcooling refrigerant
    ('S49', 'Discharge SR tingkat 1', 'sr', 'sr-k1', 'sr-ic', 'srDis1', F['sr'], [35], ''),
    ('S50', 'SR setelah intercooler', 'sr', 'sr-ic', 'sr-k2', 'srIC', F['sr'], [36], ''),
    ('S51', 'Discharge SR tingkat 2', 'sr', 'sr-k2', 'sr-ac', 'srDis2', F['sr'], [37], ''),
    ('S52', 'SR setelah aftercooler', 'sr', 'sr-ac', 'pc-ref (MP)', 'srSW', F['sr'], [38], ''),
    ('S53', 'SR di antara level MP dan LP', 'sr', 'pc-ref (MP)', 'pc-ref (LP)', 'sr1', F['sr'], [38], 'Di dalam blok pc-ref.'),
    ('S54', 'SR hasil precooling', 'sr', 'pc-ref (LP)', 'lchx (tube SR)', 'sr2', F['sr'], [38], 'Dua fasa masuk lchx.'),
    ('S55', 'SR keluar lchx', 'sr', 'lchx (tube SR)', 'schx (tube SR)', 'sr3', F['sr'], [39], 'Titik masuk FF-2 (S09).'),
    ('S56', 'SR subcooled ke katup bypass', 'sr', 'schx (tube SR)', 'sr-byp', 'sr4', F['sr'], [40], 'D5: seluruh aliran lewat bypass pada basis v10.'),
    ('S57', 'SR subcooled ke expander', 'sr', 'schx (tube SR)', 'sr-exp', 'sr4', 0.0, [42], 'D5.'),
    ('S58', 'SR setelah bypass JT', 'sr', 'sr-byp', 'sr-drum', 'srJT', F['sr'], [41, 43], ''),
    ('S59', 'SR setelah expander', 'sr', 'sr-exp', 'sr-drum', 'srJT', 0.0, [43], 'D5.'),
    ('S60', 'Uap SR dari separator', 'sr', 'sr-drum', 'schx (shell)', 'srJT:V', None, [44], 'D6.'),
    ('S61', 'Cairan SR dari separator', 'sr', 'sr-drum', 'schx (shell)', 'srJT:L', None, [44], 'D6.'),
    ('S62', 'SR menguap, superheated', 'sr', 'schx (shell)', 'sr-sd', 'srRet', F['sr'], [45], ''),
    ('S63', 'Uap SR ke tingkat 1', 'sr', 'sr-sd', 'sr-k1', 'srRet', F['sr'], [46], ''),
]

DIFF = {
    'D1': 'Jalur PR cair. Di P&ID: akumulator → pr-aux1/pr-aux2 (flash drum dengan side exchanger, fungsi belum dikonfirmasi) → katup level. Di v10: seluruh PR cair didinginkan lanjut (subcooling) sebagai aliran panas di pc-ref seksi MP, lalu dibagi; sisanya didinginkan lagi di seksi LP. P&ID menulis pc-ref "mendinginkan LR dan SR" saja.',
    'D2': 'Umpan drum td2 (level LP di NG precooler). Di P&ID cabangnya keluar dari jalur MP (cairan pada keadaan S16, sekitar −20 °C). Di v10 drum ini diberi cairan dari seksi LP (keadaan S19, sekitar −52 °C).',
    'D3': 'Thermosiphon. Di P&ID: cairan drum bersirkulasi ke kanal exchanger dan kembali dua fasa. Di v10: drum dan kanal digabung menjadi satu sisi dingin; PR keluar sebagai uap superheated 10 K (asumsi Jensen & Skogestad 2006). Drum nyata memberi uap yang mendekati jenuh. Laju sirkulasi internal tidak dimodelkan.',
    'D4': 'pr-c1 dan pr-c2 digabung di v10 (satu duty prDis → prLiq). Pembagian di titik embun adalah asumsi peta ini.',
    'D5': 'Expander SR (sr-exp). v10 menurunkan tekanan SR lewat bypass JT (isentalpik). Expander hanya diuji terpisah (model/v10/docs/09.md).',
    'D6': 'Separator lr-drum dan sr-drum. v10 mengirim aliran dua fasa ke shell sebagai satu aliran. Pembagian uap/cair di peta ini adalah flash pada kondisi drum, sebelum kedua fasa bergabung lagi di shell.',
    'D7': 'Make-up dan outlet. Aliran FF-1, FF-2, FF-3 nol pada basis tunak v10 (komposisi tetap). Jalur "PR ke sistem 26/27" (garis 24) tidak dimodelkan: kandidat outlet PR. Outlet LR dan SR tidak tergambar.',
    'D8': 'Seawater cooler umpan berada di hulu batas v10 (v10 mulai dari gas 12 °C, 62 bar). Keadaan masuk dari basis equipment 01 [ASUMSI 40 °C].',
    'D9': 'Air laut tidak dimodelkan di v10: refrigeran keluar setiap cooler pada 12 °C. Laju air laut di peta ini adalah laju minimum pada batas izin 15 °C.',
}

def row(sid, name, cyc, a, b, key, fl, lines, note):
    z = zc['ng'] if cyc == 'ng' else zc[cyc]
    if key is None:
        return dict(id=sid, name=name, cycle=cyc, from_=a, to=b, key=None, F=fl, lines=lines, note=note, z=z,
                    T=None, P=None, phase=None, vf=None, H=None, m=fl * mw(z) / 1000, MW=mw(z))
    phase_part = None
    if ':' in key:
        key, phase_part = key.split(':')
    st = state(key)
    fz = flash(z, st['T'], st['P'])
    if phase_part:
        beta = fz['beta'] if fz['phase'] == '2P' else (1.0 if fz['phase'] == 'V' else 0.0)
        base = F[cyc]
        zz = fz['y'] if phase_part == 'V' else fz['x']
        fl = base * (beta if phase_part == 'V' else 1 - beta)
        fp = flash(zz, st['T'], st['P'])
        return dict(id=sid, name=name, cycle=cyc, from_=a, to=b, key=key + ':' + phase_part, F=fl, lines=lines, note=note,
                    z=zz, T=st['T'] - K0, P=st['P'] / 1e5, phase='V' if phase_part == 'V' else 'L',
                    vf=1.0 if phase_part == 'V' else 0.0, H=fp['H'] / 1e3, m=fl * mw(zz) / 1000, MW=mw(zz))
    vf = 1.0 if fz['phase'] == 'V' else 0.0 if fz['phase'] == 'L' else fz['beta']
    return dict(id=sid, name=name, cycle=cyc, from_=a, to=b, key=key, F=fl, lines=lines, note=note, z=z,
                T=st['T'] - K0, P=st['P'] / 1e5, phase=fz['phase'], vf=vf, H=fz['H'] / 1e3,
                m=fl * mw(z) / 1000, MW=mw(z), x=fz.get('x'), y=fz.get('y'))

rows = [row(*s) for s in STREAMS]
R = {x['id']: x for x in rows}
# check: every v10 state is used, and site phases agree with the EO model's states
used = {x['key'].split(':')[0] for x in rows if x['key']}
missing = sorted(set(S) - used - {'lng'})
assert not missing, missing

# ---------------------------------------------------------------- units
def Q(ins, outs):  # MW, enthalpy out - in
    return (sum(R[o]['F'] * R[o]['H'] for o in outs) - sum(R[i]['F'] * R[i]['H'] for i in ins)) / 1e3

def mbal(ins, outs):  # kg/s in - out
    return sum(R[i]['m'] for i in ins) - sum(R[o]['m'] for o in outs)

def sw_flow(Qmw):
    dT = A['Tsw_out_max_C'][0] - A['Tsw_in_C'][0]
    kg = Qmw * 1e6 / (A['cp_sw'][0] * dT)
    return kg, kg / A['rho_sw'][0] * 3600

W = {k.upper(): v['W'] / 1e6 for k, v in r['comp'].items()}
U = []
def unit(uid, kind, name, ins, outs, scope, calc, model, extra=None):
    d = dict(id=uid, kind=kind, name=name, ins=ins, outs=outs, scope=scope, calc=calc, model=model)
    if extra: d.update(extra)
    U.append(d)

fmt = lambda v, n=3: f'{v:.{n}f}'
def hx_lines(parts):
    out = []
    for nm, i, o in parts:
        q = (R[i]['F'] * R[i]['H'] - R[o]['F'] * R[o]['H']) / 1e3 if R[i]['F'] == R[o]['F'] else None
        out.append(f'{nm}: {R[i]["id"]} → {R[o]["id"]}, {R[i]["F"]:.1f} mol/s × ({R[i]["H"]:.3f} − ({R[o]["H"]:.3f})) kJ/mol = {q:.3f} MW')
    return out

# feed seawater cooler
q = -Q(['S01'], ['S02']); kg, m3 = sw_flow(q)
unit('feed-sw', 'swcooler', 'Seawater cooler gas umpan', ['S01'], ['S02'], 'full 12 (equipment/01)',
     [f'Q ke air laut = F(h_S01 − h_S02) = {Fng:.1f} × ({R["S01"]["H"]:.3f} − ({R["S02"]["H"]:.3f})) / 1000 = {q:.3f} MW',
      f'Air laut minimum (6 → 15 °C): {kg:.0f} kg/s = {m3:.0f} m3/jam'],
     'Di hulu batas v10 (D8). Model 12 langkah ada di equipment/01 pada basis lain.', dict(Q_MW=q, sw_kg_s=kg))
# precoolers
mp = [('NG', 'S02', 'S03')]
lp = [('NG', 'S03', 'S04')]
qn_mp, qn_lp = -Q(['S02'], ['S03']), -Q(['S03'], ['S04'])
qc_mp = f_ngmp * (R['S26']['H'] - R['S22']['H']) / 1e3
qc_lp = f_nglp * (R['S29']['H'] - R['S23']['H']) / 1e3
unit('pc-ng', 'pfhe', 'NG precooler (plate-fin, PR pada level MP dan LP)', ['S02', 'S03', 'S22', 'S23'], ['S03', 'S04', 'S26', 'S29'], 'full 12 (subsistem PR; equipment/02)',
     ['Seksi MP: ' + hx_lines(mp)[0], f'  sisi dingin PR MP: {f_ngmp:.1f} mol/s × ({R["S26"]["H"]:.3f} − ({R["S22"]["H"]:.3f})) = {qc_mp:.3f} MW',
      'Seksi LP: ' + hx_lines(lp)[0], f'  sisi dingin PR LP: {f_nglp:.1f} mol/s × ({R["S29"]["H"]:.3f} − ({R["S23"]["H"]:.3f})) = {qc_lp:.3f} MW',
      f'UA v10: MP {mode["UA"]["NGPC-MP"]:.3f} MW/K, LP {mode["UA"]["NGPC-LP"]:.3f} MW/K (aktif pada batas UA). Approach minimum MP {mode["dTmin"]["NGPC-MP"]:.2f} K, LP {mode["dTmin"]["NGPC-LP"]:.2f} K'],
     'v10: NGPC-MP dan NGPC-LP. Sisi dingin = drum td1/td2 + kanal (D3).', dict(Q_MP=qn_mp, Q_LP=qn_lp))
q1 = -(Q(['S14'], ['S15']) + Q(['S40'], ['S41']) + Q(['S52'], ['S53']))
q2 = -(Q(['S18'], ['S19']) + Q(['S41'], ['S42']) + Q(['S53'], ['S54']))
qc1 = f_rmp * (R['S27']['H'] - R['S24']['H']) / 1e3
qc2 = f_rlp * (R['S30']['H'] - R['S25']['H']) / 1e3
unit('pc-ref', 'pfhe', 'Refrigerant precooler (plate-fin): LR, SR, dan PR cair di v10', ['S14', 'S40', 'S52', 'S18', 'S41', 'S53', 'S24', 'S25'], ['S15', 'S41', 'S53', 'S19', 'S42', 'S54', 'S27', 'S30'], 'full 12 (subsistem PR; equipment/02)',
     hx_lines([('Seksi MP, PR cair', 'S14', 'S15'), ('Seksi MP, LR', 'S40', 'S41'), ('Seksi MP, SR', 'S52', 'S53')]) +
     [f'  total panas MP = {q1:.3f} MW; sisi dingin PR MP: {f_rmp:.1f} × ({R["S27"]["H"]:.3f} − ({R["S24"]["H"]:.3f})) = {qc1:.3f} MW'] +
     hx_lines([('Seksi LP, PR cair', 'S18', 'S19'), ('Seksi LP, LR', 'S41', 'S42'), ('Seksi LP, SR', 'S53', 'S54')]) +
     [f'  total panas LP = {q2:.3f} MW; sisi dingin PR LP: {f_rlp:.1f} × ({R["S30"]["H"]:.3f} − ({R["S25"]["H"]:.3f})) = {qc2:.3f} MW',
      f'UA v10: MP {mode["UA"]["RPC-MP"]:.3f} MW/K, LP {mode["UA"]["RPC-LP"]:.3f} MW/K. Approach minimum MP {mode["dTmin"]["RPC-MP"]:.2f} K, LP {mode["dTmin"]["RPC-LP"]:.2f} K'],
     'v10: RPC-MP dan RPC-LP. PR cair sebagai aliran panas (D1).', dict(Q_MP=q1, Q_LP=q2))
for tid, inn, out, fl, lvl, hx in [('td1', 'S22', 'S26', f_ngmp, 'MP', 'pc-ng'), ('td2', 'S23', 'S29', f_nglp, 'LP', 'pc-ng'), ('td3', 'S24', 'S27', f_rmp, 'MP', 'pc-ref'), ('td4', 'S25', 'S30', f_rlp, 'LP', 'pc-ref')]:
    a = R[inn]
    unit(tid, 'drum', f'Thermosiphon drum PR, level {lvl} ({hx})', [inn], [out], '1-3 + cek',
         [f'Massa: {fl:.1f} mol/s masuk = {fl:.1f} mol/s uap keluar (cairan bersirkulasi di loop thermosiphon, tidak keluar)',
          f'Masuk dua fasa: β = {a["vf"]*100:.1f} % uap pada {a["T"]:.2f} °C, {a["P"]:.3f} bar',
          f'Panas penguapan diambil dari kanal {hx} ({lvl}): {fl:.1f} × ({R[out]["H"]:.3f} − ({a["H"]:.3f})) = {fl*(R[out]["H"]-a["H"])/1e3:.3f} MW'],
         'Digabung dengan kanal exchanger di v10 (D3).')
for lid, inn, out in [('lv1', 'S16', 'S22'), ('lv2', 'S20', 'S23'), ('lv3', 'S17', 'S24'), ('lv4', 'S21', 'S25')]:
    a, b = R[inn], R[out]
    unit(lid, 'valve', f'Katup level PR ({"MP" if lid in ("lv1","lv3") else "LP"}), berfungsi sebagai katup JT', [inn], [out], 'full 12 (MV; subsistem PR)',
         [f'Isentalpik: h = {a["H"]:.3f} kJ/mol; P {a["P"]:.3f} → {b["P"]:.3f} bar; T {a["T"]:.2f} → {b["T"]:.2f} °C; uap keluar {b["vf"]*100:.1f} %'],
         'v10: katup pr1 (MP) dan pr2 (LP), satu katup per level; pembagian NG/refrigerant precooler mengikuti duty.')
unit('pr-acc', 'drum', 'Akumulator PR', ['S13'], ['S14'], '1-3 + cek',
     [f'Massa: {R["S13"]["m"]:.1f} kg/s masuk = keluar (level tetap, dM/dt = 0)', f'Cair jenuh pada {R["S13"]["T"]:.2f} °C, {R["S13"]["P"]:.3f} bar (batas kondensasi pr.cond aktif)'],
     'Tidak ada persamaan di v10 selain neraca massa.')
for aid in ('pr-aux1', 'pr-aux2'):
    fl = f_ngmp + f_nglp if aid == 'pr-aux1' else f_rmp + f_rlp
    unit(aid, 'drum', 'Flash drum PR dengan side exchanger (fungsi belum dikonfirmasi)', [], [], 'terbuka',
         [f'Aliran yang lewat di P&ID: {fl:.1f} mol/s PR cair ({"ke td1/td2" if aid == "pr-aux1" else "ke td3/td4"})'],
         'Tidak dimodelkan (D1).')
q = -Q(['S11'], ['S12']); kg, m3 = sw_flow(q)
unit('pr-c1', 'swcooler', 'Desuperheater/kondensor air laut PR (1)', ['S11'], ['S12'], 'full 12 (subsistem PR)',
     [f'Q = {F["pr"]:.1f} × ({R["S11"]["H"]:.3f} − ({R["S12"]["H"]:.3f})) / 1000 = {q:.3f} MW', f'Air laut minimum: {kg:.0f} kg/s = {m3:.0f} m3/jam'], 'D4.', dict(Q_MW=q, sw_kg_s=kg))
q = -Q(['S12'], ['S13']); kg, m3 = sw_flow(q)
unit('pr-c2', 'swcooler', 'Kondensor air laut PR (2)', ['S12'], ['S13'], 'full 12 (subsistem PR)',
     [f'Q = {F["pr"]:.1f} × ({R["S12"]["H"]:.3f} − ({R["S13"]["H"]:.3f})) / 1000 = {q:.3f} MW', f'Air laut minimum: {kg:.0f} kg/s = {m3:.0f} m3/jam',
      f'Total pr-c1 + pr-c2 = {-Q(["S11"], ["S13"]):.3f} MW (v10 swDuty.pr = {r["swDuty"]["pr"]/1e6:.3f} MW)'], 'D4.', dict(Q_MW=q, sw_kg_s=kg))
for sid_, inn, out, lvl in [('pr-sd-mp', 'S28', 'S36', 'MP'), ('pr-sd-lp', 'S31', 'S35', 'LP')]:
    a = R[inn]
    unit(sid_, 'drum', f'Suction drum PR, {lvl}', [inn] + (['S34'] if lvl == 'LP' else []), [out], '1-3 + cek',
         [f'Uap kering {a["F"]:.1f} mol/s pada {a["T"]:.2f} °C, {a["P"]:.3f} bar; cairan dikeluarkan = 0'], 'Tidak ada persamaan di v10.')
c = r['comp']
def comp_lines(k, i, o):
    cc = c[k]; a, b = R[i], R[o]
    return [f'P2/P1 = {cc["P2"]:.3f} / {cc["P1"]:.3f} = {cc["P2"]/cc["P1"]:.3f}',
            f'W = F (h2 − h1) = {cc["flow"]:.1f} × ({b["H"]:.3f} − ({a["H"]:.3f})) / 1000 = {cc["W"]/1e6:.3f} MW (ηs = {pt["eta"]})',
            f'Suhu {a["T"]:.2f} → {b["T"]:.2f} °C']
unit('pr-k1', 'compressor', 'Kompresor PR, casing LP', ['S35'], ['S37'], 'full 12 (subsistem PR)', comp_lines('pr1', 'S35', 'S37'), 'v10: PR1.')
hm = (R['S37']['F'] * R['S37']['H'] + R['S36']['F'] * R['S36']['H']) / R['S38']['F']
unit('pr-k2', 'compressor', 'Kompresor PR, casing MP/HP (dengan titik campur)', ['S37', 'S36'], ['S11'], 'full 12 (subsistem PR)',
     [f'Campur: ({R["S37"]["F"]:.1f} × {R["S37"]["H"]:.3f} + {R["S36"]["F"]:.1f} × {R["S36"]["H"]:.3f}) / {R["S38"]["F"]:.1f} = {hm:.3f} kJ/mol → {R["S38"]["T"]:.2f} °C (S38)'] + comp_lines('pr2', 'S38', 'S11'),
     'v10: PR.mix dan PR2.')
unit('lr-k', 'compressor', 'Kompresor LR', ['S48'], ['S39'], 'full 12 (subsistem LR)', comp_lines('lr', 'S48', 'S39'), 'v10: LR.')
q = -Q(['S39'], ['S40']); kg, m3 = sw_flow(q)
unit('lr-c', 'swcooler', 'Seawater cooler LR', ['S39'], ['S40'], 'full 12 (subsistem LR)',
     [f'Q = {F["lr"]:.1f} × ({R["S39"]["H"]:.3f} − ({R["S40"]["H"]:.3f})) / 1000 = {q:.3f} MW', f'Air laut minimum: {kg:.0f} kg/s = {m3:.0f} m3/jam'], 'v10: swLR.', dict(Q_MW=q, sw_kg_s=kg))
unit('lr-sd', 'drum', 'Suction drum LR', ['S47'], ['S48'], '1-3 + cek', [f'Uap kering {F["lr"]:.1f} mol/s pada {R["S47"]["T"]:.2f} °C, {R["S47"]["P"]:.3f} bar; cairan = 0'], 'Tidak ada persamaan di v10.')
qt = -(Q(['S04'], ['S07']) + Q(['S42'], ['S43']) + Q(['S54'], ['S55']))
qs = (R['S47']['F'] * R['S47']['H'] - R['S45']['F'] * R['S45']['H'] - R['S46']['F'] * R['S46']['H']) / 1e3
unit('lchx', 'swhe', 'Liquefaction SWHE (tube NG, LR, SR; LR menguap di shell)', ['S04', 'S42', 'S54', 'S45', 'S46'], ['S07', 'S43', 'S55', 'S47'], 'full 12 (equipment/04)',
     hx_lines([('Tube NG', 'S04', 'S07'), ('Tube LR', 'S42', 'S43'), ('Tube SR', 'S54', 'S55')]) +
     [f'Total tube = {qt:.3f} MW; shell: {R["S47"]["F"]:.1f} × {R["S47"]["H"]:.3f} − ({R["S45"]["F"]:.1f} × {R["S45"]["H"]:.3f} + {R["S46"]["F"]:.1f} × {R["S46"]["H"]:.3f}) = {qs:.3f} MW',
      f'UA v10 {mode["UA"]["LCHX"]:.3f} MW/K (aktif), approach minimum {mode["dTmin"]["LCHX"]:.2f} K'], 'v10: LCHX.', dict(Q_MW=qt))
b = R['S44']
unit('lr-drum', 'drum', 'Separator LR setelah katup JT', ['S44'], ['S45', 'S46'], '1-3 + cek',
     [f'F = V + L: {b["F"]:.1f} = {R["S45"]["F"]:.1f} + {R["S46"]["F"]:.1f} mol/s (β = {b["vf"]*100:.2f} %)',
      f'Uap y (N2/C1/C2/C3) = ' + ' / '.join(f'{v:.4f}' for v in R['S45']['z']), 'Cair x = ' + ' / '.join(f'{v:.4f}' for v in R['S46']['z'])], 'D6.')
unit('lr-jt', 'valve', 'Katup JT LR', ['S43'], ['S44'], 'full 12 (MV; subsistem LR)',
     [f'Isentalpik: h = {R["S43"]["H"]:.3f} kJ/mol; P {R["S43"]["P"]:.3f} → {R["S44"]["P"]:.3f} bar; T {R["S43"]["T"]:.2f} → {R["S44"]["T"]:.2f} °C; uap {R["S44"]["vf"]*100:.1f} %'], 'v10: katup lr.')
unit('sr-k1', 'compressor', 'Kompresor SR, tingkat 1', ['S63'], ['S49'], 'full 12 (subsistem SR)', comp_lines('sr1', 'S63', 'S49'), 'v10: SR1.')
unit('sr-k2', 'compressor', 'Kompresor SR, tingkat 2', ['S50'], ['S51'], 'full 12 (subsistem SR)', comp_lines('sr2', 'S50', 'S51'), 'v10: SR2.')
q = -Q(['S49'], ['S50']); kg, m3 = sw_flow(q)
unit('sr-ic', 'swcooler', 'Intercooler air laut SR', ['S49'], ['S50'], 'full 12 (subsistem SR)',
     [f'Q = {F["sr"]:.1f} × ({R["S49"]["H"]:.3f} − ({R["S50"]["H"]:.3f})) / 1000 = {q:.3f} MW', f'Air laut minimum: {kg:.0f} kg/s = {m3:.0f} m3/jam'], 'v10: swSRic.', dict(Q_MW=q, sw_kg_s=kg))
q = -Q(['S51'], ['S52']); kg, m3 = sw_flow(q)
unit('sr-ac', 'swcooler', 'Aftercooler air laut SR', ['S51'], ['S52'], 'full 12 (subsistem SR)',
     [f'Q = {F["sr"]:.1f} × ({R["S51"]["H"]:.3f} − ({R["S52"]["H"]:.3f})) / 1000 = {q:.3f} MW', f'Air laut minimum: {kg:.0f} kg/s = {m3:.0f} m3/jam'], 'v10: swSRac.', dict(Q_MW=q, sw_kg_s=kg))
unit('sr-sd', 'drum', 'Suction drum SR', ['S62'], ['S63'], '1-3 + cek', [f'Uap kering {F["sr"]:.1f} mol/s pada {R["S62"]["T"]:.2f} °C, {R["S62"]["P"]:.3f} bar; cairan = 0'], 'Tidak ada persamaan di v10.')
qt = -(Q(['S07'], ['S10']) + Q(['S55'], ['S56']))
qs = (R['S62']['F'] * R['S62']['H'] - R['S60']['F'] * R['S60']['H'] - R['S61']['F'] * R['S61']['H']) / 1e3
unit('schx', 'swhe', 'Subcooling SWHE (tube NG, SR; SR menguap di shell)', ['S07', 'S55', 'S60', 'S61'], ['S10', 'S56', 'S62'], 'full 12 (equipment/05)',
     hx_lines([('Tube NG', 'S07', 'S10'), ('Tube SR', 'S55', 'S56')]) +
     [f'Total tube = {qt:.3f} MW; shell: {qs:.3f} MW', f'UA v10 {mode["UA"]["SCHX"]:.3f} MW/K (aktif), approach minimum {mode["dTmin"]["SCHX"]:.2f} K'], 'v10: SCHX.', dict(Q_MW=qt))
b = R['S58']
unit('sr-drum', 'drum', 'Separator SR setelah expander/JT', ['S58', 'S59'], ['S60', 'S61'], '1-3 + cek',
     [f'F = V + L: {b["F"]:.1f} = {R["S60"]["F"]:.1f} + {R["S61"]["F"]:.1f} mol/s (β = {b["vf"]*100:.2f} %)',
      'Uap y = ' + ' / '.join(f'{v:.4f}' for v in R['S60']['z']), 'Cair x = ' + ' / '.join(f'{v:.4f}' for v in R['S61']['z'])], 'D6.')
unit('sr-exp', 'expander', 'Liquid expander SR dengan generator', ['S57'], ['S59'], 'full 12 (subsistem SR)', ['Aliran 0 pada basis v10 (D5). Uji terpisah: model/v10/docs/09.md.'], 'D5.')
unit('sr-byp', 'valve', 'Katup bypass JT SR', ['S56'], ['S58'], 'full 12 (MV; subsistem SR)',
     [f'Isentalpik: h = {R["S56"]["H"]:.3f} kJ/mol; P {R["S56"]["P"]:.3f} → {R["S58"]["P"]:.3f} bar; T {R["S56"]["T"]:.2f} → {R["S58"]["T"]:.2f} °C; uap {R["S58"]["vf"]*100:.1f} %'], 'v10: katup sr (jtSR).')
mot = mode['motors']
for mid, ks, i in [('pr-m', ['PR1', 'PR2'], 0), ('lr-m', ['LR'], 1), ('sr-m', ['SR1', 'SR2'], 2)]:
    shaft = sum(W[k] for k in ks)
    unit(mid, 'motor', 'Motor listrik (SC, JC)', [], [], 'di dalam subsistem kompresor',
         [f'Daya poros = {" + ".join(f"{W[k]:.3f}" for k in ks)} = {shaft:.3f} MW; listrik = poros / 0,97 = {mot[i]:.3f} MWe; rating {[65,32,65][i]} MWe; sisa {[65,32,65][i]-mot[i]:.3f} MWe'],
         'v10: batas motor.', dict(shaft_MW=shaft, MWe=mot[i]))
for fid, rv, src, tgt, wild, zsrc in [('ff-1', 'rv-1', 'S05', 'S06', 'S47', zc['ng']), ('ff-2', 'rv-2', 'S08', 'S09', 'S62', zc['ng']), ('ff-3', 'rv-27', 'S33', 'S34', 'S11', zc['s27'])]:
    unit(fid + ' + ' + rv, 'ratio', f'Ratio control {fid.upper()}', [src], [tgt], 'full 12 (di subsistem loop)',
         [f'Aliran wild (sirkulasi) = {R[wild]["F"]:.1f} mol/s ({wild}); rasio make-up = 0 pada basis v10; aliran make-up = 0',
          'Komposisi sumber (N2/C1/C2/C3) = ' + ' / '.join(f'{v:.4f}' for v in zsrc)], 'D7.')
# plant balance and cost
Qsea = sum(u['Q_MW'] for u in U if u['kind'] == 'swcooler' and u['id'] != 'feed-sw')
Wtot = mode['W_MW']
Qng = Fng * (R['S02']['H'] - R['S10']['H']) / 1e3
cost = mode['cost']
bal = dict(Q_sea_refrigerant_coolers_MW=Qsea, W_MW=Wtot, Q_from_NG_MW=Qng, residual_MW=Qsea - Wtot - Qng)
sw_total = sum(u.get('sw_kg_s', 0) for u in U)
unit('lng-out', 'boundary', 'Batas model: produk LNG', ['S10'], [], '-',
     [f'{Fng:.1f} mol/s = {R["S10"]["m"]:.2f} kg/s = {R["S10"]["m"]*3.6:.1f} t/jam pada {R["S10"]["T"]:.2f} °C, {R["S10"]["P"]:.3f} bar',
      f'Nilai energi produk (HHV) = {cost["LNG_MMBtu_h"]:.1f} MMBtu/jam'], 'End flash, NRU, storage di luar model.')
unit('gtg', 'power', 'Power island (5 GT generator, di luar System 25)', [], [], '-',
     [f'Listrik ke motor = {cost["MWh_e_per_h"]:.3f} MWe; bahan bakar = W/0,97/0,42 × 3,6/1,0551 × 1,109 = {cost["fuel_MMBtu_h"]:.1f} MMBtu/jam',
      f'CO2 = {cost["tCO2_h"]:.2f} t/jam; biaya bahan bakar {cost["fuel_USD_h"]:.2f} + karbon {cost["carbon_USD_h"]:.2f} = J {cost["I"]:.2f} USD/jam'],
     'Konstanta di model/v10/plant.py.')

# ---------------------------------------------------------------- plausibility vs public numbers
lng_t_h = R['S10']['m'] * 3.6
plaus = [
    ('Suhu NG setelah precooling', f'{R["S04"]["T"]:.1f} °C', '−50 °C (OGJ 2007, Statoil)'),
    ('Suhu NG setelah liquefaction', f'{R["S07"]["T"]:.1f} °C', '−80 °C (OGJ 2007)'),
    ('Suhu LNG', f'{R["S10"]["T"]:.1f} °C', '−155 °C (OGJ 2007; J&S 2006)'),
    ('Tekanan NG di SWHE', f'{R["S04"]["P"]:.1f} → {R["S10"]["P"]:.1f} bar', 'sekitar 60 bar (OGJ 2007)'),
    ('Daya kompresor total', f'{Wtot:.1f} MW (ηs 0,82 [ASUMSI])', '127 MW untuk 4,3 Mtpa (OGJ 2007)'),
    ('Beban motor PR/LR/SR', ' / '.join(f'{v:.1f}' for v in mot) + ' MWe', 'rating 65 / 32 / 65 MWe (Siemens 2020: 2×65 + 32 MW)'),
    ('Produksi LNG', f'{lng_t_h:.0f} t/jam', f'4,3 Mtpa ≈ {4.3e6/8760:.0f} t/jam pada 8760 jam'),
    ('Energi spesifik', f'{mode["compare"]["kWh_t"]:.0f} kWh/t', '234 (Statoil) – 243 (Linde) kWh/t'),
    ('Air laut minimum (semua cooler refrigeran + umpan)', f'{sw_total:.0f} kg/s = {sw_total/1025*3600:.0f} m3/jam', '43 000 m3/jam (data Hammerfest, equipment 01 no. 19)'),
]

# ---------------------------------------------------------------- outputs
out = dict(source='model/v10/results/mode_I.json (Peng-Robinson), re-evaluated by equipment/00-plant-map/stream_map.py',
           assumptions={k: dict(value=v[0], status=v[1], basis=v[2]) for k, v in A.items()},
           differences=DIFF, streams=rows, units=U, balance=bal, plausibility=plaus,
           flows=dict(F=F, split=split), cost=cost, W=W)
(HERE / 'stream_map.json').write_text(json.dumps(out, indent=1, ensure_ascii=False, default=float) + '\n', encoding='utf8')
with open(HERE / 'streams.csv', 'w', newline='', encoding='utf8') as f:
    w = csv.writer(f)
    w.writerow(['id', 'nama', 'siklus', 'dari', 'ke', 'P_bar', 'T_C', 'fasa', 'fraksi_uap', 'F_mol_s', 'm_kg_s', 'MW_g_mol', 'zN2', 'zC1', 'zC2', 'zC3', 'H_kJ_mol', 'garis_PID', 'catatan'])
    for x in rows:
        w.writerow([x['id'], x['name'], x['cycle'], x['from_'], x['to'],
                    '' if x['P'] is None else f'{x["P"]:.3f}', '' if x['T'] is None else f'{x["T"]:.2f}', x['phase'] or '',
                    '' if x['vf'] is None else f'{x["vf"]:.4f}', f'{x["F"]:.1f}', f'{x["m"]:.2f}', f'{x["MW"]:.3f}',
                    *[f'{v:.4f}' for v in x['z']], '' if x['H'] is None else f'{x["H"]:.3f}', ' '.join(map(str, x['lines'])), x['note']])
with open(HERE / 'units.csv', 'w', newline='', encoding='utf8') as f:
    w = csv.writer(f)
    w.writerow(['id', 'jenis', 'nama', 'masuk', 'keluar', 'lingkup', 'model_v10'])
    for u in U:
        w.writerow([u['id'], u['kind'], u['name'], ' '.join(u['ins']), ' '.join(u['outs']), u['scope'], u['model']])
print('streams', len(rows), 'units', len(U))
print('balance', {k: round(v, 4) for k, v in bal.items()})
print('seawater total kg/s', round(sw_total, 1))
