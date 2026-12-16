"""Steps 1-3 card for every P&ID position of System 25 (Bahasa Indonesia), from stream_map.json.
Step 1 = inlet streams with numbers, step 2 = outlet streams, step 3 = model: equations, parameters
with source and status, results written with numbers, checks (phase, approach, superheat, limits,
plausibility against public plant data). For full-12 units the candidate DV/MV/CV for steps 4-6.
Run from the repository root after stream_map.py:  python3 -I equipment/00-plant-map/cards.py
Output: kartu-alat-system25.pdf (xelatex) and cards.md, cards.json."""
import json, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
V10 = ROOT / 'model' / 'v10'
sys.path.insert(0, str(V10)); sys.path.insert(0, str(HERE))
from basis import choose, site  # noqa: E402
from make_doc import idn, idn_text, tex, comp  # noqa: E402

choose('PR')
sm = json.loads((HERE / 'stream_map.json').read_text(encoding='utf8'))
mode = json.loads((V10 / 'results' / 'mode_I.json').read_text())
R = {s['id']: s for s in sm['streams']}
U = {u['id']: u for u in sm['units']}
K0 = 273.15

# shadow prices of the active constraints (STATUS.md table, USD/h per unit of the limit)
price = {}
for line in (V10 / 'STATUS.md').read_text(encoding='utf8').splitlines():
    m = re.match(r'\|\s*([A-Za-z0-9.\-]+)\s*\|\s*([0-9.]+)\s*\|', line)
    if m and m.group(1) not in ('Constraint',): price[m.group(1)] = float(m.group(2))

def vol(sid):
    s = R[sid]
    v = site.call('volume', pts=[[s['z'], s['T'] + K0, s['P'] * 1e5, s['phase']]])[0]
    return v * s['F']

def sh(sid):
    s = R[sid]
    td = site.dew([(s['z'], s['P'] * 1e5)])[0]
    return s['T'] + K0 - td

ua, ual, dtm = mode['UA'], mode['ua_limits'], mode['dTmin']
SRC = {
    'JS06': 'Jensen, J.B. & Skogestad, S. (2006). Optimal operation of a mixed fluid cascade LNG plant. ESCAPE-16, Computer Aided Chemical Engineering 21, 1569–1574. https://skoge.folk.ntnu.no/publications/2006/jensen_pse06_lng/1455.pdf',
    'JS09': 'Jensen, J.B. & Skogestad, S. (2009). Steady-state operational degrees of freedom with application to refrigeration cycles. Ind. Eng. Chem. Res. 48, 6652–6659. papers/jensen-skogestad-2009-dof-iecr.pdf',
    'J03': 'Jensen, J.B. (2003). Tesis MSc NTNU (basis desain Statoil), hlm. 10, 18, Lampiran E (Tabel E.1, E.4, E.5). https://skoge.folk.ntnu.no/diplom/diplom03/jensen/1_Rapporten/Rapporten.pdf',
    'ST02': 'Statoil (2002). Hammerfest LNG Energianlegg, konsekvensutredning, §2.3 hlm. 18 Tabel 2.1: beban kompresor 57/32/55 MW.',
    'SATE07': 'Simulating Snøhvit compressors (2007), SATE, Tabel 1: inlet volume flow 36/42/42 m3/s, driver rating 65/32/65 MWe. https://sate-italy.com/new/wp-content/uploads/2023/04/Paper_30_LNGInd_2007_Aut_SATE_copyright_paid.pdf',
    'OGJ07': 'Oil & Gas Journal (2007). Special report: Statoil to begin Snøhvit LNG operations: 127 000 kW untuk 4,3 Mtpa; precooling −50 °C, liquefaction −80 °C, subcooling −155 °C, SWHE sekitar 60 bar; air laut dari kedalaman 80 m.',
    'TS20': 'thinkstep, LNG study, hlm. 51 (Hammerfest): "Seawater (3-9°C) is used for cooling of the process".',
    'DTU': 'Nguyen, T.-V. & Elmegaard, B., DTU (ECOS, makalah LNG), hlm. 10: beda suhu 1–2 K untuk heat exchanger modern skala besar.',
    'TEP10': 'Snøhvit main power supply (TEP10), data turbin: efisiensi termal 42 %.',
    'EPA24': 'US EPA (2024). GHG Emission Factors Hub, Tabel 1: gas alam 53,06 kg CO2/MMBtu (HHV).',
    'SFT04': 'SFT (2004). Izin pembuangan Hammerfest LNG, kondisi 3.4: suhu air laut keluar maksimum 15 °C (lewat equipment 01).',
    'SH10': 'Sharqawy, M.H. dkk. (2010). Thermophysical properties of seawater (c_p 3995 J/kg K, lewat CoolProp; equipment 01).',
    'HAV23': 'Havtil (2023). Laporan investigasi kebocoran gas Hammerfest LNG, hlm. 9 dan 25: rangkaian tertutup "53% methane, 35% ethane and 11% nitrogen"; tag 25-HX-102, 25-VD-114, 25-CT-101, 25-PV-1282B.',
    'EQ01': 'equipment/01-seawater-cooler (basis cooler umpan: suhu masuk 40 °C [ASUMSI], kenaikan air laut, UA).',
    'V10': 'model/v10 (pilihan parameter model; sumber per angka di model/v10/REPORT-handover.md).',
    'P27': 'Pak Risvan, 27 Nov 2026 (context/feedback/2026-11-27-risvan-progress-report.md) dan 28 Nov 2026 (2026-11-28-risvan-answers.md).',
}
# common parameters
P_ETA = ('Efisiensi isentropik ηs', '0,82', 'Belum', 'Asumsi v10. Jensen (2003) memakai 0,75 [J03], J&S memakai 0,90 [JS06]. Pada 0,90 kilang butuh 127,1 MW, sama dengan 127 MW [OGJ07].')
P_MOT = ('Efisiensi motor', '0,97', 'Belum', 'Asumsi v10 [V10].')
P_DPSW = ('Pressure drop seawater cooler', '0,5 bar', 'Sebagian', '[JS06] hlm. 1570, untuk model mereka.')
P_TSW = ('Suhu keluar sisi proses', '12 °C', 'Sebagian', 'Basis Statoil: gas dan refrigeran 12 °C di seksi dingin [J03]. Air laut 3–9 °C [TS20], titik tengah 6 °C [ASUMSI].')
P_SWOUT = ('Suhu air laut keluar maksimum', '15 °C', 'Terkonfirmasi', '[SFT04]')
P_CP = ('c_p air laut', '3995 J/(kg K)', 'Terkonfirmasi', '[SH10]')
P_DPH = ('Pressure drop sisi panas per seksi', '0,5 bar', 'Sebagian', '[JS06] hlm. 1570.')
P_DPC = ('Pressure drop sisi dingin', '0,2 bar', 'Sebagian', '[JS06] hlm. 1570.')
P_DTM = ('Approach minimum di setiap node', '2 K', 'Sebagian', '1–2 K untuk exchanger modern [DTU]; 2 K dipilih di v10.')
P_N = ('Jumlah interval duty sama', '8', 'Belum', 'Pilihan numerik v10; pinch diperiksa di setiap node.')
P_UA = ('Batas UA (ukuran alat tetap)', '1,08 × UA titik desain', 'Belum', 'Asumsi v10 (area.json): luas alat tidak diketahui.')
P_SH = ('Superheat minimum di suction', '10 K', 'Sebagian', 'Kendala model [JS06]; nilai kilang tidak diketahui.')
P_PR = ('Persamaan keadaan', 'Peng–Robinson', 'Terkonfirmasi', 'Pilihan pembimbing [P27]; benchmark SRK hanya untuk [JS06].')

def hx_params(sid_list):
    rows = [P_PR, P_DPH, P_DPC, P_DTM, P_N, P_UA]
    for s in sid_list:
        rows.append((f'UA {s} (hasil / batas)', f'{idn(ua[s],3)} / {idn(ual[s],3)} MW/K', 'hasil', 'mode_I.json'))
    return rows

CARDS = {}
def card(uid, fungsi, model, params, cek, var=None, note=''):
    CARDS[uid] = dict(fungsi=fungsi, model=model, params=params, cek=cek, var=var, note=note)

# ----------------------------------------------------------------- NG train
q = U['feed-sw']['Q_MW']
card('feed-sw', 'Mendinginkan gas umpan kering dari pretreatment sebelum masuk precooler. Gas tetap satu fasa uap (cricondentherm sekitar −46 °C [EQ01]). Panas dibuang ke air laut. Alat ini berada di hulu batas model v10, yang mulai dari gas 12 °C.',
     [r'Q = F\,(h_{\mathrm{S01}} - h_{\mathrm{S02}})', r'P_{\mathrm{S02}} = P_{\mathrm{S01}} - \Delta P', r'Q = \dot m_{\mathrm{sw}}\, c_p\,(T_{\mathrm{sw,out}} - T_{\mathrm{sw,in}})', r'Q = UA\cdot \mathrm{LMTD}\ \text{(rancangan; di equipment 01)}'],
     [P_PR, ('Suhu gas masuk', '40 °C', 'Belum', '[EQ01] no. 5; diuji 35–45 °C.'), P_TSW, P_DPSW, ('Suhu air laut masuk', '6 °C', 'Belum', 'Titik tengah 3–9 °C [TS20].'), P_SWOUT, P_CP],
     [('Gas tetap uap di keluaran (S02 V)', R['S02']['phase'] == 'V'), (f'Air laut minimum {idn(U["feed-sw"]["sw_kg_s"],0)} kg/s pada batas 15 °C', None)],
     dict(DV='suhu dan laju gas umpan, suhu air laut masuk', MV='laju air laut', CV='suhu air laut keluar (batas 15 °C aktif di equipment 01) atau suhu gas keluar'),
     'Model 12 langkah penuh sudah ada di equipment/01 pada basis lain (J&S, 1000 mol/s); di sini diskalakan ke laju v10.')
card('pc-ng', 'Plate-fin heat exchanger yang mendinginkan gas alam dalam dua tahap. Di tahap MP, gas didinginkan oleh PR yang mendidih pada tekanan menengah; di tahap LP, oleh PR yang mendidih pada tekanan rendah. Gas tetap uap di kedua tahap. PR masuk dari katup level (lv1, lv2) sebagai campuran dua fasa, mendidih di kanal exchanger lewat loop thermosiphon drum td1/td2, dan keluar sebagai uap.',
     [r'\text{Seksi }k\in\{\mathrm{MP},\mathrm{LP}\}:\ F_{\mathrm{NG}}\,(h_{\mathrm{NG},in}-h_{\mathrm{NG},out}) = Q_k = F_{\mathrm{PR},k}\,(h_{\mathrm{PR},out}-h_{\mathrm{PR},in})',
      r'\text{Interval } j=1..N:\ \sum_{\mathrm{panas}} F\,(h(T_{h,j})-h_{out}) = \tfrac{j}{N}Q_k,\quad F_{\mathrm{PR},k}\,(h(T_{c,j})-h_{\mathrm{PR},in}) = \tfrac{j}{N}Q_k',
      r'T_{h,j}-T_{c,j} \ge \Delta T_{\min}\ \text{di setiap node},\qquad UA_k = \sum_j \frac{Q_k/N}{\mathrm{LMTD}_j} \le UA_{k,\max}',
      r'T_{\mathrm{PR},out} \ge T_{\mathrm{dew}}(z_{\mathrm{PR}},P_{\mathrm{PR}}) + 10\ \mathrm{K}'],
     hx_params(['NGPC-MP', 'NGPC-LP']),
     [('Gas tetap uap di S03 dan S04', R['S03']['phase'] == 'V' and R['S04']['phase'] == 'V'),
      (f'Approach minimum MP {idn(dtm["NGPC-MP"],2)} K dan LP {idn(dtm["NGPC-LP"],2)} K ≥ 2 K', dtm['NGPC-MP'] >= 2 and dtm['NGPC-LP'] >= 2),
      (f'UA MP dan LP pada batasnya (aktif); harga bayangan {idn(price.get("NGPC-MP.UA",0),1)} dan {idn(price.get("NGPC-LP.UA",0),1)} USD/jam per MW/K: luas NG precooler adalah batas paling bernilai di kilang', None),
      (f'Suhu NG setelah precooling {idn(R["S04"]["T"],1)} °C; Statoil −50 °C [OGJ07]', abs(R['S04']['T'] + 50) < 5)],
     dict(DV='laju dan suhu gas, suhu air laut (lewat kondensor PR)', MV='tekanan PR MP dan LP (kecepatan pr-k1/pr-k2), katup lv1/lv2', CV='suhu NG setelah MP dan LP (usulan J&S: T_NG1A, T_NG1B), superheat PR'),
     'Satu subsistem dengan pc-ref: keduanya mendidihkan PR pada tekanan yang sama, jadi biayanya tidak bisa dipisah (equipment/02).')
card('pc-ref', 'Plate-fin heat exchanger yang mendinginkan LR, SR dan (di model) PR cair dalam dua tahap yang sama dengan pc-ng. LR mulai mengembun di tahap MP (β = 0,218 di S41) dan keluar sebagai cairan subcooled di tahap LP. SR tetap uap di MP dan menjadi dua fasa di LP (β = 0,392 di S54). PR cair didinginkan dari 12 °C ke −19,9 °C lalu −52,4 °C sebelum katup (D1).',
     [r'\text{Seksi }k:\ \sum_{s\in\{\mathrm{PR},\mathrm{LR},\mathrm{SR}\}} F_s\,(h_{s,in}-h_{s,out}) = Q_k = F_{\mathrm{PR},k}\,(h_{\mathrm{PR},out}-h_{\mathrm{PR},in})',
      r'\text{Node }j:\ T_{h,j}-T_{c,j}\ge \Delta T_{\min},\quad UA_k\le UA_{k,\max}',
      r'\text{Blok fasa: setiap keadaan diberi jenis V, L atau 2P; batas fasa dijaga dengan } T \le T_{\mathrm{bub}} \text{ (cair) atau } T \ge T_{\mathrm{dew}} \text{ (uap)}'],
     hx_params(['RPC-MP', 'RPC-LP']),
     [('LR keluar seksi LP sebagai cair (S42 L), tidak ada uap ke tube lchx', R['S42']['phase'] == 'L'),
      (f'Approach minimum MP {idn(dtm["RPC-MP"],2)} K, LP {idn(dtm["RPC-LP"],2)} K ≥ 2 K', dtm['RPC-MP'] >= 2 and dtm['RPC-LP'] >= 2),
      ('UA MP dan LP di bawah batas (tidak aktif). Aktif: penjaga fasa LR dan SR di node 5 seksi LP (RPC-LP.lr5.valid, .sr5.valid): keadaan berada tepat di titik gelembung', None),
      (f'SR masuk lchx dua fasa ({idn(R["S54"]["vf"]*100,1)} % uap): butuh distributor dua fasa atau separator HP di kilang nyata', None)],
     dict(DV='suhu LR/SR keluar cooler, laju sirkulasi LR dan SR', MV='tekanan PR (bersama pc-ng), katup lv3/lv4', CV='sama dengan pc-ng (subsistem PR)'),
     'Basis Statoil [J03] Tabel E.5 memperlakukan precooler sebagai satu alat multistream per tahap (NG, PR cair, LR, SR). v10 memisah core NG dan core refrigeran yang berbagi tekanan PR.')
for tid, lvl, hx, s_in, s_out in [('td1', 'MP', 'pc-ng', 'S22', 'S26'), ('td2', 'LP', 'pc-ng', 'S23', 'S29'), ('td3', 'MP', 'pc-ref', 'S24', 'S27'), ('td4', 'LP', 'pc-ref', 'S25', 'S30')]:
    a, b = R[s_in], R[s_out]
    card(tid, f'Drum thermosiphon PR level {lvl} untuk {hx}. Campuran dari katup level masuk ke drum; cairan drum turun ke kanal {hx}, mendidih karena panas dari aliran panas, dan kembali ke drum sebagai dua fasa. Uap keluar dari atas drum ke header uap {lvl}. Level drum dijaga oleh katup level.',
         [r'F_{in} = V_{out}\ \text{(steady, level tetap)}', r'F_{in}\,z_i = V_{out}\,y_i \Rightarrow y = z_{\mathrm{PR}}', r'\text{Model v10: drum + kanal digabung: } F\,(h_{out}-h_{in}) = Q_{\mathrm{kanal}}', r'\text{Drum nyata: } T_{out} = T_{\mathrm{dew}}(z,P)\ \text{(uap jenuh)}'],
         [P_PR, P_DPC, P_SH],
         [(f'Masuk dua fasa β = {idn(a["vf"]*100,1)} % pada {idn(a["T"],2)} °C', a['phase'] == '2P'),
          (f'Uap keluar {idn(b["T"],2)} °C, superheat {idn(sh(s_out),1)} K (asumsi J&S); drum nyata memberi uap hampir jenuh (D3)', None),
          ('Laju sirkulasi thermosiphon (cairan drum ke kanal) tidak dimodelkan', None)],
         None, 'Lingkup langkah 1–3 dan cek: tidak ada biaya sendiri. Variabelnya (level) diatur oleh katup level.')
for lid, s_in, s_out, td in [('lv1', 'S16', 'S22', 'td1'), ('lv2', 'S20', 'S23', 'td2'), ('lv3', 'S17', 'S24', 'td3'), ('lv4', 'S21', 'S25', 'td4')]:
    a, b = R[s_in], R[s_out]
    lvl = 'MP' if lid in ('lv1', 'lv3') else 'LP'
    card(lid, f'Katup level drum {td}; karena menurunkan tekanan PR cair dari tekanan kondensor ke tekanan {lvl}, katup ini juga berfungsi sebagai katup JT. Sebagian cairan menguap (flash) dan suhunya turun.',
         [r'h_{out} = h_{in}\ \text{(isentalpik, tanpa kerja dan panas)}', r'P_{out} = P_{\mathrm{PR},' + lvl + r'} + \Delta P_{\mathrm{cold}}', r'(T_{out},\beta) = \mathrm{flash}_{PH}(z_{\mathrm{PR}}, P_{out}, h_{out})'],
         [P_PR, P_DPC],
         [(f'Masuk cair (S{s_in[1:]} L, {idn(a["T"],2)} °C)', a['phase'] == 'L'), (f'Keluar {idn(b["T"],2)} °C, β = {idn(b["vf"]*100,1)} %', None)],
         dict(DV='tekanan hulu (kondensor), boil-off drum', MV='bukaan katup', CV=f'level drum {td} (regulatori); di struktur J&S: superheat uap PR {lvl} = 10 K (aktif)'),
         'v10 memakai satu katup per level tekanan (pr1 untuk MP, pr2 untuk LP); pembagian ke core NG dan core refrigeran mengikuti duty masing-masing core.')
card('pr-acc', 'Akumulator PR menampung PR yang sudah terkondensasi. Inventori cair di akumulator menentukan muatan aktif (active charge) loop PR, yang ikut menentukan tekanan loop [JS06].',
     [r'\frac{dM}{dt} = F_{in}-F_{out} = 0\ \text{(steady)}', r'M_{\mathrm{loop}} = \sum_{\mathrm{alat}} \rho V \ \text{(menentukan tekanan; tidak dimodelkan di v10)}'],
     [P_PR],
     [('Keluar cair jenuh pada 12 °C (batas kondensasi pr.cond aktif)', R['S13']['phase'] == 'L'),
      (f'Harga bayangan pr.cond {idn(price.get("pr.cond",0),1)} USD/jam per bar: tekanan discharge PR ditentukan oleh syarat kondensasi pada 12 °C', None)],
     None, 'Inventori dan komposisi loop PR berubah di sini bila ada make-up (FF-3) dan outlet.')
for aid in ('pr-aux1', 'pr-aux2'):
    card(aid, 'Flash drum PR dengan side exchanger pada jalur PR cair dari akumulator ke drum thermosiphon. Fungsinya belum dikonfirmasi (D1); kemungkinan subcooler/economizer PR cair. Tidak dimodelkan di v10.',
         [r'\text{belum ada model}'], [], [(U[aid]['calc'][0], None)], None, 'Pertanyaan terbuka ke Pak Risvan.')
for cid, s_in, s_out, nm in [('pr-c1', 'S11', 'S12', 'desuperheater'), ('pr-c2', 'S12', 'S13', 'kondensor')]:
    a, b = R[s_in], R[s_out]
    card(cid, ('Mendinginkan uap PR panas dari discharge kompresor sampai titik embunnya (desuperheating). Uap tetap uap.' if cid == 'pr-c1' else 'Mengondensasikan PR dari uap jenuh menjadi cair jenuh pada 12 °C. Panas laten dibuang ke air laut; ini cooler dengan beban terbesar di kilang.'),
         [r'Q = F_{\mathrm{PR}}\,(h_{in}-h_{out})', r'Q = \dot m_{\mathrm{sw}}\,c_p\,(T_{\mathrm{sw,out}}-T_{\mathrm{sw,in}})', (r'T_{out} = T_{\mathrm{dew}}(z_{\mathrm{PR}},P)\ \text{[ASUMSI batas pr-c1/pr-c2]}' if cid == 'pr-c1' else r'T_{out} = 12\ ^\circ\mathrm{C},\quad \beta_{out} = 0\ \text{(terkondensasi penuh)}')],
         [P_PR, P_TSW, P_DPSW, ('Batas pr-c1/pr-c2', 'titik embun', 'Belum', 'Asumsi peta ini (D4).'), P_SWOUT, P_CP],
         [(f'{idn(a["T"],2)} → {idn(b["T"],2)} °C, Q = {idn(U[cid]["Q_MW"],3)} MW', None), (f'Air laut minimum {idn(U[cid]["sw_kg_s"],0)} kg/s', None)] + ([('PR keluar cair (S13 L)', b['phase'] == 'L')] if cid == 'pr-c2' else []),
         dict(DV='suhu air laut', MV='laju air laut', CV='suhu PR keluar (sw1: pendinginan maksimum, aktif [JS06])'), 'v10 menggabungkan kedua cooler (D4).')
for sid_, s_in, s_out, lvl in [('pr-sd-mp', 'S28', 'S36', 'MP'), ('pr-sd-lp', 'S31', 'S35', 'LP')]:
    a = R[s_in]
    card(sid_, f'Suction drum (knock-out) PR {lvl}: menahan tetesan cairan agar tidak masuk kompresor. Pada titik desain tidak ada cairan.' + (' Make-up dari System 27 (FF-3) masuk di header sebelum drum ini.' if lvl == 'LP' else ''),
         [r'F_{out} = F_{in}' + (r' + F_{\mathrm{S34}}' if lvl == 'LP' else '') + r',\quad L_{\mathrm{drain}} = 0'],
         [P_SH],
         [(f'Uap kering, superheat {idn(sh(s_out),1)} K ≥ 10 K', sh(s_out) >= 10 - 1e-6)], None, '')
def comp_card(cid, s_in, s_out, key, txt, extra_cek, var, extra_model=None):
    c = mode['W'][key]
    a, b = R[s_in], R[s_out]
    card(cid, txt,
         (extra_model or []) + [r's(T_{2s},P_2,z) = s(T_1,P_1,z)', r'h_2 = h_1 + \frac{h_{2s}-h_1}{\eta_s}', r'W = F\,(h_2-h_1)'],
         [P_PR, P_ETA],
         [(f'P2/P1 = {idn(b["P"]/a["P"],2)}; W = {idn(c,3)} MW; {idn(a["T"],2)} → {idn(b["T"],2)} °C', None),
          (f'Suction uap kering, superheat {idn(sh(s_in),1)} K', sh(s_in) >= 10 - 1e-6)] + extra_cek, var)
comp_card('pr-k1', 'S35', 'S37', 'PR1', 'Casing LP kompresor PR: menaikkan uap PR LP ke tekanan MP.',
          [(f'Volume suction {idn(vol("S35"),1)} m3/s; SATE 2007: 36 m3/s untuk kompresor PR [SATE07]', abs(vol('S35') - 36) / 36 < 0.15)],
          dict(DV='beban precooler, suhu air laut', MV='kecepatan motor pr-m (bersama casing HP)', CV='tekanan PR LP atau suhu NG setelah LP (kandidat SOC)'))
comp_card('pr-k2', 'S38', 'S11', 'PR2', 'Casing MP/HP kompresor PR. Discharge casing LP bercampur dengan uap MP (side stream) di dalam casing, lalu dinaikkan ke tekanan kondensor.',
          [(f'Volume suction tahap HP {idn(vol("S38"),1)} m3/s', None)],
          dict(DV='sama dengan pr-k1', MV='kecepatan motor pr-m', CV='tekanan PR MP atau suhu NG setelah MP (kandidat SOC)'),
          [r'F_{\mathrm{S38}}\,h_{\mathrm{S38}} = F_{\mathrm{S37}}\,h_{\mathrm{S37}} + F_{\mathrm{S36}}\,h_{\mathrm{S36}}\ \text{(campur di side inlet)}'])
for mid, key, i in [('pr-m', ['PR1', 'PR2'], 0), ('lr-m', ['LR'], 1), ('sr-m', ['SR1', 'SR2'], 2)]:
    mw_ = mode['motors'][i]; shaft = sum(mode['W'][k] for k in key)
    st02 = [57, 32, 55][i]
    card(mid, f'Motor listrik sinkron berkecepatan variabel yang memutar kompresor {"PR" if i == 0 else "LR" if i == 1 else "SR"}; dikendalikan kecepatan (SC) dan daya (JC). Listrik dari power island.',
         [r'W_{\mathrm{poros}} \le P_{\mathrm{rating}},\qquad P_e = \frac{W_{\mathrm{poros}}}{\eta_m}'],
         [P_MOT, ('Rating (daya poros)', f'{[65,32,65][i]} MW', 'Sebagian', 'Siemens (2020): motor "with an output of 65 MW", 2 × 65 + 32 MW; IEC 60034-1 (5.5.3): rated output motor = daya mekanis di poros. [SATE07] Tabel 1 menulis "Driver rating (MWe)": cara baca dikonfirmasi ke pembimbing.')],
         [(f'Poros {idn(shaft,3)} MW dari {[65,32,65][i]} MW (listrik {idn(mw_,3)} MWe)', shaft <= [65, 32, 65][i] + 1e-6),
          (f'Statoil 2002: beban {st02} MW [ST02]; model {idn(shaft,1)} MW', abs(shaft - st02) / st02 < 0.1)] + ([(f'Batas motor LR aktif; harga bayangan {idn(price.get("lr.motor",0),1)} USD/jam per MWe listrik', None)] if i == 1 else []),
         dict(DV='—', MV='setpoint kecepatan', CV='lihat kompresor'), '')
comp_card('lr-k', 'S48', 'S39', 'LR', 'Kompresor LR: menaikkan uap LR dari tekanan shell lchx ke tekanan tinggi LR.',
          [(f'Volume suction {idn(vol("S48"),1)} m3/s; SATE 2007: 42 m3/s [SATE07]', abs(vol('S48') - 42) / 42 < 0.15),
           (f'Rasio tekanan {idn(R["S39"]["P"]/R["S48"]["P"],2)} dalam satu casing: tinggi; susunan tahap aktual belum diketahui', None)],
          dict(DV='beban lchx, suhu air laut', MV='kecepatan lr-m (pada batas 32 MW daya poros)', CV='daya motor LR = maksimum (aktif) atau suhu NG setelah lchx'))
a, b = R['S39'], R['S40']
card('lr-c', 'Seawater cooler LR: mendinginkan LR panas dari discharge kompresor ke 12 °C. LR tetap uap (mengembun baru di precooler).',
     [r'Q = F_{\mathrm{LR}}\,(h_{in}-h_{out})', r'T_{out} = 12\ ^\circ\mathrm{C}'], [P_PR, P_TSW, P_DPSW, P_SWOUT, P_CP],
     [(f'{idn(a["T"],2)} → {idn(b["T"],2)} °C, Q = {idn(U["lr-c"]["Q_MW"],3)} MW, air laut minimum {idn(U["lr-c"]["sw_kg_s"],0)} kg/s', None), ('Keluar uap (S40 V)', b['phase'] == 'V')],
     dict(DV='suhu air laut', MV='laju air laut', CV='suhu LR keluar (sw2, aktif)'), '')
card('lr-sd', 'Suction drum LR: knock-out sebelum kompresor LR.', [r'F_{out}=F_{in},\quad L_{\mathrm{drain}} = 0'], [P_SH],
     [(f'Uap kering, superheat {idn(sh("S48"),1)} K', sh('S48') >= 10 - 1e-6)], None, '')
card('lchx', 'Spiral-wound heat exchanger (SWHE) liquefaction. Tiga aliran di sisi tube didinginkan: gas alam mengembun menjadi cair, LR cair didinginkan lanjut (subcooled), dan SR yang dua fasa menjadi cair. Di sisi shell, LR setelah katup JT menguap dan keluar superheated ke kompresor LR. Tekanan NG di tube sekitar 60 bar.',
     [r'\sum_{s\in\{\mathrm{NG},\mathrm{LR},\mathrm{SR}\}} F_s\,(h_{s,in}-h_{s,out}) = Q = F_{\mathrm{LR}}\,h_{\mathrm{S47}} - V h_{\mathrm{S45}} - L h_{\mathrm{S46}}',
      r'\text{Node }j:\ T_{h,j}-T_{c,j}\ge\Delta T_{\min},\quad UA = \sum_j \frac{Q/N}{\mathrm{LMTD}_j}\le UA_{\max}', r'T_{\mathrm{S47}} \ge T_{\mathrm{dew}} + 10\ \mathrm{K}'],
     hx_params(['LCHX']),
     [('NG keluar cair (S07 L)', R['S07']['phase'] == 'L'), ('LR keluar tube cair (S43 L)', R['S43']['phase'] == 'L'), ('SR keluar tube cair (S55 L)', R['S55']['phase'] == 'L'),
      (f'Approach minimum {idn(dtm["LCHX"],2)} K ≥ 2 K', dtm['LCHX'] >= 2), (f'UA pada batas; harga bayangan {idn(price.get("LCHX.UA",0),1)} USD/jam per MW/K', None),
      (f'Suhu NG keluar {idn(R["S07"]["T"],1)} °C; Statoil −80 °C [OGJ07]', abs(R['S07']['T'] + 80) < 8)],
     dict(DV='suhu NG masuk, laju gas', MV='kecepatan lr-k, katup lr-jt, (FF-1)', CV='suhu NG setelah lchx (usulan J&S: T_NG2), superheat LR'),
     'Model 12 langkah penuh pada basis lain ada di equipment/04.')
a, b = R['S44'], R['S45']
card('lr-drum', 'Separator LR setelah katup JT: memisahkan uap dan cairan supaya keduanya bisa disebar merata ke bundel tube lchx lewat distributor masing-masing. Kedua fasa bergabung lagi di shell.',
     [r'F = V + L', r'F z_i = V y_i + L x_i', r'y_i = K_i(T,P,x,y)\, x_i\ \text{(kesetimbangan fugasitas PR)}', r'h_F = \beta h_V + (1-\beta) h_L\ \text{(adiabatik)}'],
     [P_PR],
     [(U['lr-drum']['calc'][0], None), ('Uap kaya C1, cairan kaya C2: pembagian komponen di drum ini relevan untuk outlet atau make-up selektif', None)], None, 'D6.')
a, b = R['S43'], R['S44']
card('lr-jt', 'Katup JT LR: menurunkan tekanan LR cair subcooled ke tekanan shell lchx. Suhu turun karena flash sebagian.',
     [r'h_{out}=h_{in}', r'P_{out} = P_{\mathrm{LR,low}} + \Delta P_{\mathrm{cold}}', r'(T_{out},\beta) = \mathrm{flash}_{PH}'], [P_PR, P_DPC],
     [(f'{idn(a["P"],3)} → {idn(b["P"],3)} bar, {idn(a["T"],2)} → {idn(b["T"],2)} °C, β = {idn(b["vf"]*100,1)} %', None), ('Masuk cair (S43 L)', a['phase'] == 'L')],
     dict(DV='laju LR, suhu tube', MV='bukaan katup', CV='superheat LR keluar shell = 10 K (sh3, aktif)'), 'v10: katup lr.')
comp_card('sr-k1', 'S63', 'S49', 'SR1', 'Kompresor SR tingkat 1: menaikkan uap SR dari tekanan shell schx ke tekanan menengah SR.',
          [(f'Volume suction {idn(vol("S63"),1)} m3/s; SATE 2007: 42 m3/s [SATE07]', abs(vol('S63') - 42) / 42 < 0.15),
           (f'Rasio tekanan {idn(R["S49"]["P"]/R["S63"]["P"],2)} pada satu tingkat: sangat tinggi; susunan aktual belum diketahui (tekanan menengah adalah variabel optimasi)', None),
           (f'Suhu discharge {idn(R["S49"]["T"],1)} °C', None)],
          dict(DV='beban schx, suhu air laut', MV='kecepatan sr-m', CV='suhu LNG = −155 °C (tc1, aktif)'))
comp_card('sr-k2', 'S50', 'S51', 'SR2', 'Kompresor SR tingkat 2: dari tekanan menengah (setelah intercooler) ke tekanan tinggi SR.',
          [(f'Tekanan tinggi SR = 60 bar (batas atas aktif; harga bayangan {idn(price.get("sr.Ph",0),1)} USD/jam per bar). SWHE sekitar 60 bar [OGJ07]', abs(R['S51']['P'] - 60) < 0.01)],
          dict(DV='—', MV='kecepatan sr-m (satu poros dengan tingkat 1)', CV='tekanan menengah SR (usulan J&S: P_SUB,m; kandidat SOC)'))
for cid, s_in, s_out, nm, tag in [('sr-ic', 'S49', 'S50', 'Intercooler', 'sw3'), ('sr-ac', 'S51', 'S52', 'Aftercooler', 'sw4')]:
    a, b = R[s_in], R[s_out]
    card(cid, f'{nm} air laut SR: mendinginkan SR ke 12 °C {"di antara dua tingkat kompresi" if cid == "sr-ic" else "setelah tingkat 2, sebelum precooler"}. SR tetap uap.',
         [r'Q = F_{\mathrm{SR}}\,(h_{in}-h_{out})', r'T_{out}=12\ ^\circ\mathrm{C}'], [P_PR, P_TSW, P_DPSW, P_SWOUT, P_CP],
         [(f'{idn(a["T"],2)} → {idn(b["T"],2)} °C, Q = {idn(U[cid]["Q_MW"],3)} MW, air laut minimum {idn(U[cid]["sw_kg_s"],0)} kg/s', None), ('Keluar uap', b['phase'] == 'V')] +
         ([('Kendala v10: intercooler tidak boleh memanaskan (T discharge tingkat 1 ≥ suhu air laut)', R['S49']['T'] >= 12)] if cid == 'sr-ic' else []),
         dict(DV='suhu air laut', MV='laju air laut', CV=f'suhu SR keluar ({tag}, aktif)'), '')
card('sr-sd', 'Suction drum SR: knock-out sebelum tingkat 1.', [r'F_{out}=F_{in},\quad L_{\mathrm{drain}}=0'], [P_SH],
     [(f'Uap kering, superheat {idn(sh("S63"),1)} K', sh('S63') >= 10 - 1e-6)], None, '')
card('schx', 'Spiral-wound heat exchanger (SWHE) subcooling. Di sisi tube, LNG cair didinginkan lanjut ke −155 °C dan SR cair juga. Di sisi shell, SR setelah ekspansi menguap dan keluar superheated ke kompresor SR. Produk LNG keluar pada sekitar 60 bar, N2 masih di dalamnya.',
     [r'\sum_{s\in\{\mathrm{NG},\mathrm{SR}\}} F_s\,(h_{s,in}-h_{s,out}) = Q = F_{\mathrm{SR}}\,h_{\mathrm{S62}} - V h_{\mathrm{S60}} - L h_{\mathrm{S61}}',
      r'\text{Node }j:\ T_{h,j}-T_{c,j}\ge\Delta T_{\min},\quad UA\le UA_{\max}', r'T_{\mathrm{S10}}\le -155\ ^\circ\mathrm{C}'],
     hx_params(['SCHX']) + [('Suhu LNG maksimum', '−155 °C', 'Terkonfirmasi', '[JS06], [OGJ07]')],
     [('LNG cair −155 °C (S10 L)', R['S10']['phase'] == 'L' and R['S10']['T'] <= -155 + 1e-6),
      (f'Approach minimum {idn(dtm["SCHX"],2)} K ≥ 2 K', dtm['SCHX'] >= 2),
      (f'Batas suhu LNG aktif; harga bayangan {idn(price.get("Tng4",0),1)} USD/jam per K: setiap 1 K lebih dingin dari perlu memakan biaya sebesar ini', None),
      (f'UA pada batas; harga bayangan {idn(price.get("SCHX.UA",0),1)} USD/jam per MW/K', None)],
     dict(DV='laju gas, suhu NG masuk', MV='kecepatan sr-m, katup sr-byp, (FF-2)', CV='suhu LNG (aktif), superheat SR'), 'Model 12 langkah penuh pada basis lain ada di equipment/05.')
card('sr-drum', 'Separator SR setelah expander/katup JT: memisahkan uap dan cairan sebelum didistribusikan ke shell schx (25-VD-114 [HAV23], tag kemungkinan).',
     [r'F = V + L', r'F z_i = V y_i + L x_i', r'y_i = K_i x_i\ \text{(PR)}'], [P_PR],
     [(U['sr-drum']['calc'][0], None), ('Uap kaya N2 (y_N2 = 0,6155): vent uap di sini akan membuang N2 lebih dulu (relevan untuk outlet SR)', None)], None, 'D6.')
card('sr-exp', 'Liquid expander SR dengan generator (25-CT-101 [HAV23]): menurunkan tekanan SR cair sambil menghasilkan kerja, sehingga cairan keluar lebih dingin dan fraksi uap lebih kecil dibanding katup.',
     [r'h_{2s} = h(P_2, s_1)', r'h_2 = h_1 - \eta_{\mathrm{exp}}\,(h_1-h_{2s})', r'W_{\mathrm{exp}} = F\,(h_1-h_2)'],
     [P_PR, ('Efisiensi expander', '0,76', 'Belum', 'Uji terpisah v10 (docs/09) [ASUMSI].')],
     [('Aliran 0 pada basis terpadu v10 (D5)', None)], dict(DV='—', MV='kecepatan/beban generator', CV='superheat SR (bersama sr-byp)'), 'D5.')
a, b = R['S56'], R['S58']
card('sr-byp', 'Katup bypass JT SR (25-PV-1282B [HAV23]), paralel dengan expander. Di basis v10 seluruh SR lewat katup ini.',
     [r'h_{out}=h_{in}', r'P_{out}=P_{\mathrm{SR,low}}+\Delta P_{\mathrm{cold}}'], [P_PR, P_DPC],
     [(f'{idn(a["P"],3)} → {idn(b["P"],3)} bar, {idn(a["T"],2)} → {idn(b["T"],2)} °C, β = {idn(b["vf"]*100,1)} %', None), ('Masuk cair (S56 L)', a['phase'] == 'L')],
     dict(DV='laju SR', MV='bukaan katup', CV='superheat SR keluar shell = 10 K (sh4, aktif)'), 'v10: katup sr.')
for fid, src, tgt, wild, loop, at in [('ff-1 + rv-1', 'S05', 'S06', 'S47', 'LR', 'masukan tube LR di lchx'), ('ff-2 + rv-2', 'S08', 'S09', 'S62', 'SR', 'masukan tube SR di schx'), ('ff-3 + rv-27', 'S33', 'S34', 'S11', 'PR', 'header uap PR LP')]:
    card(fid, f'Ratio control make-up loop {loop}: satu katup di jalur make-up, setpoint aliran = rasio × aliran sirkulasi loop (wild). Make-up masuk di {at}. Pada basis v10 rasionya nol, jadi komposisi loop tetap. Inilah jalur yang mengubah komposisi refrigeran (fase 2c).',
         [r'\dot m_{\mathrm{mk}} = R\cdot F_{\mathrm{wild}}', r'\frac{dM}{dt} = \dot m_{\mathrm{mk}} - \dot m_{\mathrm{out}}', r'\frac{d(M x_i)}{dt} = \dot m_{\mathrm{mk}} z_i - \dot m_{\mathrm{out}} y_i', r'\text{Steady: } z_i = y_i \text{ bila make-up kontinu; komposisi loop berpindah ke arah } z'],
         [('Komposisi sumber', comp(R[src]['z']), 'Sebagian' if loop != 'PR' else 'Belum', 'NG umpan [J03]' if loop != 'PR' else 'System 27 = NG tanpa N2 [P27]; komposisi pasti belum diketahui (v10 memakai umpan J&S tanpa N2, perlu diselaraskan).'),
          ('Outlet loop', 'belum diketahui', 'Belum', '"perlu identifikasi outletnya" [P27]')],
         [(f'Aliran wild {idn(R[wild]["F"],1)} mol/s ({wild})', None), ('Aliran make-up 0 pada basis v10', None)] + ([(f'Setelah katup: {idn(R[tgt]["P"],3)} bar, {idn(R[tgt]["T"],2)} °C, fasa {R[tgt]["phase"]}' + (f' (β = {idn(R[tgt]["vf"],3)})' if R[tgt]['phase'] == '2P' else ''), None)] if R[tgt]['T'] is not None else []),
         dict(DV='aliran sirkulasi, kehilangan inventori, komposisi umpan', MV='bukaan katup make-up', CV='rasio make-up / sirkulasi (dasar), atau komposisi atau tekanan suction (lapis lambat; dipilih di fase 2d)'), '')

# ----------------------------------------------------------------- output
ORDER = ['feed-sw', 'pc-ng', 'pc-ref', 'td1', 'td2', 'td3', 'td4', 'lv1', 'lv2', 'lv3', 'lv4', 'pr-acc', 'pr-aux1', 'pr-aux2', 'pr-c1', 'pr-c2', 'pr-sd-mp', 'pr-sd-lp', 'pr-k1', 'pr-k2', 'pr-m',
         'lr-k', 'lr-m', 'lr-c', 'lr-sd', 'lchx', 'lr-drum', 'lr-jt', 'sr-k1', 'sr-k2', 'sr-m', 'sr-ic', 'sr-ac', 'sr-sd', 'schx', 'sr-drum', 'sr-exp', 'sr-byp', 'ff-1 + rv-1', 'ff-2 + rv-2', 'ff-3 + rv-27']
assert set(ORDER) == set(CARDS), set(ORDER) ^ set(CARDS)
used = set()
L = []
w = L.append
w(r'''\documentclass[9pt,a4paper]{extarticle}
\usepackage{fontspec}\setmainfont{DejaVu Serif}\setsansfont{DejaVu Sans}\newfontfamily\tabfont{DejaVu Sans Condensed}
\usepackage[margin=1.4cm,top=1.2cm,bottom=1.3cm]{geometry}
\usepackage{amsmath,longtable,booktabs,array,xcolor,enumitem,needspace}
\usepackage[hidelinks]{hyperref}
\setlength{\parindent}{0pt}\setlength{\parskip}{3pt}\setlist{itemsep=0pt,topsep=1pt}
\renewcommand{\arraystretch}{1.05}\setlength{\LTpre}{1pt}\setlength{\LTpost}{1pt}
\newfontfamily\symfont{DejaVu Sans}\newcommand{\ok}{\textcolor{green!45!black}{\symfont ✓}}\newcommand{\no}{\textcolor{red!70!black}{\symfont ✗}}\newcommand{\nb}{\textcolor{gray}{•}}
\begin{document}
{\Large\bfseries Kartu langkah 1--3 untuk setiap posisi P\&ID System 25}\\[2pt]
TA2627.01.038 · LNG Control · angka dari model v10 (Peng--Robinson), peta aliran S01--S63 (\texttt{peta-aliran-system25.pdf})
\par\smallskip
''')
w(tex('Setiap kartu memuat langkah 1 (informasi masukan), langkah 2 (informasi keluaran) dan langkah 3 (model: persamaan, parameter dengan sumber dan status, hasil, dan cek) dari metode 12 langkah. '
      'Untuk alat dengan biaya atau MV sendiri, kartu juga mencatat kandidat DV, MV dan CV untuk langkah 4–6; langkah 4–12 dikerjakan per subsistem. '
      'Status parameter: Terkonfirmasi (kutipan sumber cocok), Sebagian (sumber ada untuk konteks lain), Belum (pilihan kami, [ASUMSI]). Cek: ✓ lulus, ✗ gagal, • informasi.').replace('✓', r'\ok{}').replace('✗', r'\no{}') + '\n')
def st_rows(ids):
    out = []
    for i in ids:
        if i not in R: continue
        s = R[i]
        ph = '' if s['phase'] is None else (s['phase'] if s['phase'] != '2P' else f'2P ({idn(s["vf"],3)})')
        out.append(' & '.join([i, tex(s['name']), '' if s['P'] is None else idn(s['P'], 3), '' if s['T'] is None else idn(s['T'], 2), ph, idn(s['F'], 1), idn(s['m'], 2), comp(s['z'])]) + r'\\')
    return out
for uid in ORDER:
    c = CARDS[uid]; u = U[uid]
    w(r'\Needspace{12\baselineskip}\subsection*{' + tex(uid) + ' · ' + tex(u['name']) + r'}' + '\n')
    w(r'{\small\textit{Lingkup: ' + tex(u['scope']) + '.}} ' + tex(c['fungsi']) + '\n\n')
    for title, ids in (('Langkah 1, masukan', u['ins']), ('Langkah 2, keluaran', u['outs'])):
        rows = st_rows(ids)
        if not rows: continue
        w(r'\textbf{' + title + r'}\\[-6pt]' + '\n{\\tabfont\\scriptsize\\begin{longtable}{@{}l>{\\raggedright\\arraybackslash}p{5.4cm}rrlrrl@{}}\\toprule Aliran & Nama & P (bar) & T (°C) & Fasa (β) & F (mol/s) & m (kg/s) & N$_2$/C$_1$/C$_2$/C$_3$\\\\\\midrule\n')
        w('\n'.join(rows) + '\n\\bottomrule\\end{longtable}}\n')
    w(r'\textbf{Langkah 3, model}' + '\n')
    w(r'\begin{itemize}[leftmargin=12pt]' + '\n')
    for eq in c['model']:
        w(r'\item $\displaystyle ' + eq + '$\n')
    w(r'\end{itemize}' + '\n')
    if c['params']:
        w(r'{\tabfont\scriptsize\begin{longtable}{@{}>{\raggedright\arraybackslash}p{4.3cm}>{\raggedright\arraybackslash}p{3.3cm}l>{\raggedright\arraybackslash}p{7.2cm}@{}}\toprule Parameter & Nilai & Status & Sumber atau dasar\\\midrule' + '\n')
        for p in c['params']:
            w(' & '.join(tex(x) for x in p) + r'\\' + '\n')
            used.update(re.findall(r'\[([A-Z0-9]+)\]', p[3]))
        w(r'\bottomrule\end{longtable}}' + '\n')
    w(r'\textbf{Hasil (neraca dengan angka)}' + '\n' + r'\begin{itemize}[leftmargin=12pt]' + '\n')
    for cl in u['calc']:
        w(r'\item ' + tex(idn_text(cl)) + '\n')
    w(r'\end{itemize}' + '\n')
    w(r'\textbf{Cek}' + '\n' + r'\begin{itemize}[leftmargin=12pt]' + '\n')
    for txt, okv in c['cek']:
        mark = r'\nb' if okv is None else (r'\ok' if okv else r'\no')
        w(r'\item[' + mark + '] ' + tex(idn_text(txt)) + '\n')
        used.update(re.findall(r'\[([A-Z0-9]+)\]', txt))
    w(r'\end{itemize}' + '\n')
    if c['var']:
        w(r'{\small\textbf{Kandidat langkah 4--6.} DV: ' + tex(c['var']['DV']) + '. MV: ' + tex(c['var']['MV']) + '. CV: ' + tex(c['var']['CV']) + '.}\n\n')
    if c['note']:
        w(r'{\small\textit{' + tex(c['note']) + '}}\n\n')
        used.update(re.findall(r'\[([A-Z0-9]+)\]', c['note']))
    used.update(re.findall(r'\[([A-Z0-9]+)\]', c['fungsi']))
fails = [(uid, t) for uid in ORDER for t, okv in CARDS[uid]['cek'] if okv is False]
w(r'\section*{Ringkasan cek}' + '\n')
w(tex(f'{sum(1 for uid in ORDER for t, okv in CARDS[uid]["cek"] if okv is True)} cek lulus, {len(fails)} gagal.') + '\n')
if fails:
    w(r'\begin{itemize}' + ''.join(r'\item ' + tex(f'{a}: {b}') + '\n' for a, b in fails) + r'\end{itemize}' + '\n')
w(r'\section*{Sumber}' + '\n' + r'{\small\begin{itemize}[leftmargin=14pt]' + '\n')
for k in sorted(used | {'JS06', 'J03', 'V10'}):
    if k in SRC: w(r'\item[{[' + k + r']}] ' + tex(SRC[k]) + '\n')
w(r'\end{itemize}}' + '\n' + r'\end{document}' + '\n')
(HERE / 'kartu-alat-system25.tex').write_text(''.join(L), encoding='utf8')
for _ in range(2):
    p = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', 'kartu-alat-system25.tex'], cwd=HERE, capture_output=True, text=True)
    if p.returncode:
        print(p.stdout[-4000:]); raise SystemExit('xelatex failed')
for ext in ('aux', 'log', 'out'):
    (HERE / f'kartu-alat-system25.{ext}').unlink(missing_ok=True)
(HERE / 'cards.json').write_text(json.dumps({k: CARDS[k] for k in ORDER}, indent=1, ensure_ascii=False, default=str) + '\n', encoding='utf8')
# markdown
M = ['# Kartu langkah 1–3 untuk setiap posisi P&ID System 25', '', 'PDF: `kartu-alat-system25.pdf`. Angka: model v10 (Peng–Robinson), peta aliran `stream_map.md`.', '']
for uid in ORDER:
    c = CARDS[uid]; u = U[uid]
    M += [f'## {uid} · {u["name"]}', '', f'*Lingkup: {u["scope"]}.* {c["fungsi"]}', '', f'Masuk: {", ".join(u["ins"]) or "-"}. Keluar: {", ".join(u["outs"]) or "-"}.', '', 'Model:']
    M += [f'- ${e}$' for e in c['model']]
    if c['params']:
        M += ['', '| Parameter | Nilai | Status | Sumber |', '|---|---|---|---|'] + [f'| {a} | {b} | {s} | {d} |' for a, b, s, d in c['params']]
    M += ['', 'Hasil:'] + [f'- {idn_text(x)}' for x in u['calc']] + ['', 'Cek:'] + [f'- {"•" if o is None else ("✓" if o else "✗")} {idn_text(t)}' for t, o in c['cek']]
    if c['var']: M += ['', f'Kandidat langkah 4–6: DV {c["var"]["DV"]}; MV {c["var"]["MV"]}; CV {c["var"]["CV"]}.']
    if c['note']: M += ['', f'*{c["note"]}*']
    M.append('')
M += ['## Sumber', ''] + [f'- [{k}] {SRC[k]}' for k in sorted(used | {'JS06', 'J03', 'V10'}) if k in SRC]
(HERE / 'cards.md').write_text('\n'.join(M) + '\n', encoding='utf8')
print('cards', len(ORDER), 'checks failed:', fails)
