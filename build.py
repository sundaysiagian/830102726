import json, base64, io, subprocess, re
from latex2mathml.converter import convert
from PIL import Image

import os
ROOT = os.path.dirname(os.path.abspath(__file__)) + '/'
SRC = ROOT + 'src/'
DAT = ROOT + 'data/'
OUT = ROOT + 'site/index.html'

# ---------- equations ----------
EQ = {
 'J': [r"J = p_{\mathrm{gas}}\,\dot{Q}_{\mathrm{fuel}} + p_{\mathrm{CO_2}}\,\dot{m}_{\mathrm{CO_2}} - p_{\mathrm{LNG}}\,\dot{E}_{\mathrm{LNG}}",
       r"\dot{Q}_{\mathrm{fuel}}\,[\mathrm{MMBtu/h}] = 3.412\cdot\frac{\mathrm{HHV}}{\mathrm{LHV}}\cdot\frac{1}{\eta_{GT}}\left(\frac{\sum_c W_c}{\eta_{\mathrm{drive}}} - \sum_x W_x - P_{\mathrm{grid}}\right),\quad P_{\mathrm{grid}} = 0",
       r"\dot{m}_{\mathrm{CO_2}} = EF\cdot\dot{Q}_{\mathrm{fuel}},\quad EF = 53.06\ \mathrm{kg/MMBtu},\quad p_{\mathrm{gas}} = 9\ \mathrm{USD/MMBtu}"],
 'srk': [r"P = \frac{RT}{v-b} - \frac{a(T)}{v\,(v+b)}",
         r"a = \sum_i\sum_j x_i x_j \sqrt{a_i a_j}\,(1-k_{ij}),\qquad b = \sum_i x_i b_i",
         r"a_i = 0.42748\,\frac{R^2T_{c,i}^2}{P_{c,i}}\left[1+m_i\left(1-\sqrt{T/T_{c,i}}\right)\right]^2,\quad m_i = 0.480+1.574\,\omega_i-0.176\,\omega_i^2,\quad b_i = 0.08664\,\frac{RT_{c,i}}{P_{c,i}}"],
 'vle': [r"y_i\,\hat{\varphi}_i^{V}(T,P,y) = x_i\,\hat{\varphi}_i^{L}(T,P,x),\qquad K_i = y_i/x_i",
         r"\sum_i \frac{z_i\,(K_i-1)}{1+\beta\,(K_i-1)} = 0",
         r"T_{\mathrm{bub}}(P,z):\ \beta = 0,\qquad T_{\mathrm{dew}}(P,z):\ \beta = 1"],
 'h': [r"h = \sum_i z_i\int_{T_0}^{T} c_{p,i}^{ig}\,dT + RT(Z-1) + \frac{T\,a' - a}{b}\,\ln\left(1+\frac{B}{Z}\right)",
       r"s = \sum_i z_i\int_{T_0}^{T}\frac{c_{p,i}^{ig}}{T}\,dT - R\ln\frac{P}{P_0} - R\sum_i z_i\ln z_i + R\ln(Z-B) + \frac{a'}{b}\,\ln\left(1+\frac{B}{Z}\right)",
       r"B = \frac{bP}{RT},\quad a' = \frac{da}{dT},\quad T_0 = 298.15\ \mathrm{K}"],
 'hx': [r"\sum_{s\in\mathrm{hot}} F_s\,(h_{s,\mathrm{in}}-h_{s,\mathrm{out}}) = \sum_{s\in\mathrm{cold}} F_s\,(h_{s,\mathrm{out}}-h_{s,\mathrm{in}})",
        r"P_{s,\mathrm{out}} = P_{s,\mathrm{in}} - \Delta P_s\quad(0.5\ \mathrm{bar\ panas},\ 0.2\ \mathrm{bar\ dingin})",
        r"T_{\mathrm{hot}}(Q_n) - T_{\mathrm{cold}}(Q_n) \ge \Delta T_{\min},\qquad n = 1,\dots,N",
        r"Q_n = UA_n\,\Delta T_{\mathrm{lm},n}\quad(\mathrm{model\ desain})"],
 'comp': [r"s(T_{2s},P_2,z) = s(T_1,P_1,z)",
          r"h_2 = h_1 + \frac{h_{2s}-h_1}{\eta_c},\qquad W_c = F\,(h_2-h_1)",
          r"T_1 - T_{\mathrm{dew}}(P_1,z) \ge \Delta T_{\mathrm{sup}} = 10\ \mathrm{K}",
          r"W_c \le W_{c,\max},\qquad F \ge F_{\mathrm{surge}}(P_2/P_1)"],
 'valve': [r"h_{\mathrm{out}} = h_{\mathrm{in}}\qquad(\mathrm{katup\ JT})",
           r"h_{\mathrm{out}} = h_{\mathrm{in}} - \eta_x\,(h_{\mathrm{in}}-h_{\mathrm{out},s}),\qquad W_x = F\,(h_{\mathrm{in}}-h_{\mathrm{out}})\qquad(\mathrm{expander})"],
 'sw': [r"Q_{\mathrm{sw}} = F\,(h_{\mathrm{in}}-h_{\mathrm{out}}),\qquad T_{\mathrm{out}} = T_{\mathrm{sw}} + \Delta T_{\mathrm{app}}",
        r"P_{\mathrm{PR}} \ge P_{\mathrm{bub}}(T_{\mathrm{out}},z_{\mathrm{PR}})\qquad(\mathrm{PR\ mengembun\ penuh})"],
 'mix': [r"F_{\mathrm{PR}} = F_{\mathrm{PR,MP}} + F_{\mathrm{PR,LP}}",
         r"F\,z = L\,x + V\,y\qquad(\mathrm{drum})",
         r"z_{\mathrm{new}} = (1-r)\,z_{\mathrm{ref}} + r\,z_{\mathrm{gas}}\qquad(\mathrm{rasio\ take\text{-}off})",
         r"\left|z_{k,j} - z_{k,j}^{\mathrm{nom}}\right| \le 0.1"],
 'gt': [r"W_{\mathrm{el}} = \frac{\sum_c W_c}{\eta_{\mathrm{drive}}} - \eta_{\mathrm{gen}}\sum_x W_x - P_{\mathrm{grid}}",
        r"\dot{Q}_{\mathrm{fuel,LHV}} = W_{\mathrm{el}}/\eta_{GT},\qquad \dot{Q}_{\mathrm{fuel,HHV}} = 1.109\,\dot{Q}_{\mathrm{fuel,LHV}}",
        r"\dot{E}_{\mathrm{LNG}} = F_{\mathrm{LNG}}\sum_i x_i\,\mathrm{HHV}_i"],
 'opt': [r"\min_{u}\ J(x,u,d)",
         r"\mathrm{s.t.}\quad h(x,u,d) = 0\qquad(\mathrm{semua\ persamaan\ model})",
         r"g(x,u,d) \le 0\qquad(\Delta T_{\min},\ \Delta T_{\mathrm{sup}},\ T_{\mathrm{LNG}} \le -155\,^{\circ}\mathrm{C},\ W \le W_{\max},\ P \le P_{\max})",
         r"u_{\min} \le u \le u_{\max},\qquad \left|z - z^{\mathrm{nom}}\right| \le 0.1"],
 'loss': [r"L(u,d) = J(u,d) - J^{*}(d),\qquad J^{*}(d) = \min_{u} J(u,d)",
          r"L \ge 0,\quad L = 0\ \mathrm{hanya\ di\ optimum}"]
}
def mathml(key):
    out = []
    for tex in EQ[key]:
        m = convert(tex)
        m = m.replace('<math ', '<math display="block" ', 1) if 'display=' not in m else m
        out.append(m)
    return '<div class="eqs">' + ''.join(out) + '</div>'

# ---------- logo ----------
im = Image.open(ROOT + 'assets/itb-logo.jpeg').convert('RGBA')
px = im.load()
for y in range(im.height):
    for x in range(im.width):
        r, g, b, a = px[x, y]
        lum = (r + g + b) / 3
        if lum > 235: px[x, y] = (255, 255, 255, 0)
buf = io.BytesIO(); im.save(buf, 'PNG', optimize=True)
logo = 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()

# ---------- model-derived data ----------
node = r"""
require('__SRC__thermo.js'); const M=require('__SRC__model.js');
const js=M.run(); const b=M.run(M.BASE);
const W=r=>['pr1','pr2','lr','sr1','sr2'].map(k=>r.comp[k].W/1e6);
const C=require('__DAT__contours.json');
function cost(key,x,y){const s=C[key];const i=s.xs.findIndex(v=>Math.abs(v-x)<1e-9),j=s.ys.findIndex(v=>Math.abs(v-y)<1e-9);return (i<0||j<0)?null:s.grid[j][i][0];}
console.log(JSON.stringify({js:W(js),jsTot:js.Wcomp/1e6,base:W(b),baseTot:b.Wcomp/1e6,jsF:js.F,bF:b.F,jsdT:js.hx.map(h=>h.dTmin),bdT:b.hx.map(h=>h.dTmin),
 cNomC:cost('C',0.377,6.5)}));
"""
node = node.replace('__SRC__', SRC).replace('__DAT__', DAT)
res = json.loads(subprocess.check_output(['node', '-e', node]).decode())
JS_W = [1.2565, 2.644, 2.128, 3.780, 1.086]
val = {'js': JS_W + [sum(JS_W) / 4], 'ours': [round(v, 4) for v in res['js']] + [res['jsTot'] / 4]}
jsF = {'pr1': 685, 'pr2': 464, 'lr': 390, 'sr': 627}
f = res['jsF']
validationText = f"""
<p>Masukannya sama dengan titik yang dipublikasikan (komposisi, tekanan, suhu NG, efisiensi 90 %, superheat 10 K, cooler 11 °C, penurunan tekanan). Laju refrigeran dihasilkan oleh neraca energi heat exchanger kita, bukan diambil dari makalah.</p>
<div class="readings">
<div class="reading lead"><span class="rl">Daya poros total, model kita vs publikasi</span><span class="rv measured">{res['jsTot']:.3f} vs 10.896</span><span class="ru">MW</span></div>
<div class="reading"><span class="rl">Laju PR MP / LP</span><span class="rv measured">{f['pr1']:.0f} / {f['pr2']:.0f} vs 685 / 464</span><span class="ru">mol/s</span></div>
<div class="reading"><span class="rl">Laju LR</span><span class="rv measured">{f['lr']:.0f} vs 390</span><span class="ru">mol/s</span></div>
<div class="reading"><span class="rl">Laju SR</span><span class="rv measured">{f['sr']:.0f} vs 627</span><span class="ru">mol/s</span></div>
</div>
<p>Daya total berbeda {100*(res['jsTot']/10.896-1):+.1f} % dan setiap laju berada dalam sekitar 3 %. Tabel di makalah mencantumkan laju precooling dengan urutan terbalik. Neraca energi hanya tertutup dengan 685 mol/s di level MP.</p>
<p><b>Temuan.</b> Dengan masukan ini, refrigeran liquefaction keluar dari heat exchanger-nya pada titik embun + 10 K = −49.2 °C, sementara aliran panas masuk pada −51.5 °C. Itu temperature cross sebesar {res['jsdT'][2]:.1f} K di LCHX (dan {res['jsdT'][3]:.2f} K di SCHX). SRK kita dan acuan GERG-2008 sepakat soal titik embunnya (−59.2 °C pada 2 bar), jadi cross itu berasal dari data publikasi, bukan dari persamaan keadaan kita.</p>
<p><b>Kasus dasar kita.</b> Pencarian penalti dari titik publikasi menggeser komposisi LR dan SR (semuanya dalam ±0.1) dan keluaran LCHX ke −74.9 °C. Setiap heat exchanger lalu layak (ΔT minimum {min(res['bdT']):.2f} K) pada {res['baseTot']:.3f} MW, praktis sama dengan 10.896 MW yang dipublikasikan.</p>
"""

vars_html = """
<div class="vars">
<section><h3>Variabel manipulasi u (26 di Jensen dan Skogestad)</h3><ul>
<li>5 kecepatan atau daya kompresor (PR LP, PR HP, LR, SR1, SR2)</li><li>4 bukaan katup JT (PR MP, PR LP, LR, SR)</li><li>4 laju air laut</li><li>1 laju umpan NG</li><li>9 komposisi refrigeran (3 + 3 + 3 independen)</li><li>3 active charge (inventori refrigeran)</li>
<li>Tambahan di kilang nyata: kecepatan dan bukaan bypass 2 expander, 3 rasio take-off</li></ul></section>
<section><h3>Disturbance d</h3><ul><li>Suhu air laut</li><li>Laju, suhu, dan komposisi umpan NG</li><li>Daya yang tersedia (kapasitas turbin gas, kondisi lingkungan)</li><li>Harga gas dan harga CO₂</li></ul></section>
<section><h3>State dan variabel aljabar x</h3><ul><li>T, P, h, s, fraksi uap β, x, y setiap aliran</li><li>Laju refrigeran F</li><li>Suhu sel dan beban Qₙ di setiap heat exchanger</li><li>Level drum (hanya model dinamik)</li></ul></section>
<section><h3>Kandidat yang diukur / dikendalikan y</h3><ul><li>T_LNG dan suhu NG di antara heat exchanger</li><li>Superheat di 5 suction</li><li>Tekanan suction dan discharge</li><li>Daya dan kecepatan kompresor</li><li>Level drum, rasio laju</li></ul></section>
<section><h3>Parameter p</h3><ul><li>T_c, P_c, ω, k_ij, koefisien c_p gas ideal</li><li>η_c = 0.9, η_x, penurunan tekanan</li><li>UA atau ΔT_min per heat exchanger</li><li>Harga, η_GT, HHV/LHV, faktor emisi</li></ul></section>
<section><h3>Active constraint di optimum publikasi (12)</h3><ul><li>Superheat = 10 K di 4 suction</li><li>T_LNG = −155 °C</li><li>P_low = 2 bar di 3 siklus</li><li>Pendinginan maksimum (11 °C) di 4 cooler</li></ul><p>26 − 12 − 1 (umpan dianggap disturbance) menyisakan 13 derajat kebebasan tak terkendala, 9 di antaranya komposisi.</p></section>
</div>
"""

diffs = [
 ['Make-up refrigeran', 'Tiga ratio controller (FF), masing-masing satu katup: NG ke LR di liquefaction SWHE, NG ke SR di subcooling SWHE, produk bebas N₂ dari System 27 (nitrogen removal) ke PR', 'Komposisi tetap', 'Fraksi make-up r per loop. System 27 (nitrogen removal) memasok produk bebas N₂ ke loop PR'],
 ['Precooling', 'Dua core plate-fin (NG, LR + SR), masing-masing dengan thermosiphon drum MP dan LP', 'NG1A dan NG1B, satu per level tekanan', 'Kedua core. PR dibagi menurut beban. Pinch dicek per core'],
 ['Scrub column (hidrokarbon berat)', 'Distilasi di antara tahap precooling', 'Tidak dimasukkan', 'Di hulu batas model: umpan dianggap sudah di-scrub'],
 ['Liquid expander', 'Pada SR subcooled dan pada LNG, menggerakkan generator, dengan bypass JT', 'Hanya katup', 'Expander SR sebagai opsi. Expander LNG di hilir batas model'],
 ['Nitrogen removal dan end flash', 'Kolom NRU pada sekitar 1.3 bar. Gas flash kaya N₂ ke bahan bakar', 'Berakhir di −155 °C, 55 bar', 'Berakhir di keluaran subcooling SWHE, −155 °C'],
 ['Pasokan daya', 'Motor listrik. Lima turbin gas LM6000 membakar gas kilang sendiri', 'Hanya kerja poros', 'Biaya bahan bakar dan CO₂ di J. Listrik daratan 0']
]

sliceText = {
 'A': 'NG yang lebih dingin di antara siklus memindahkan beban ke siklus hangat yang lebih murah. Oleh karena itu, biaya turun ke arah kiri bawah sampai heat exchanger terjepit (pinch). Optimumnya berada di batas itu: ΔT_min adalah active constraint. Keenam pencarian berakhir di titik yang sama, jadi irisan ini punya satu optimum.',
 'B': 'Komposisi berpengaruh. Komposisi LR publikasi (kotak hitam) tidak layak di model kita, dan pita yang layak sempit. Titik terbaik butuh propana lebih sedikit daripada publikasi. Keenam pencarian sepakat, lagi-lagi di batas pinch.',
 'C': 'Fraksi etana PR publikasi (37.7 %) sudah yang terbaik di irisan ini. Hanya tekanan menengah yang bergeser sedikit (sekitar 6.75 bar, bukan 6.45 bar). Semua pencarian berakhir bersama.'
}

sources = [
 'Jensen, J. B. &amp; Skogestad, S. (2006). Optimal operation of a mixed fluid cascade LNG plant. ESCAPE-16, pp. 1568–1574; reprinted as Appendix A of Jensen, PhD thesis, NTNU 2008. <a href="https://skoge.folk.ntnu.no/publications/thesis/2008_jensen/jensen-phdthesis-2008.pdf">PDF</a>',
 'Oil &amp; Gas Journal (2007). Statoil to begin Snøhvit LNG operations by yearend 2007: precooling to −50 °C, liquefaction to −80 °C and subcooling to −155 °C at 60 bar; 127 MW for 4.3 Mt/y; 234 kWh/t; SWHE for liquefaction and subcooling, plate-fin for precooling. <a href="https://www.ogj.com/articles/print/volume-105/issue-14/processing/special-report-statoil-to-begin-snoslashhvit-lng-operations-by-yearend-2007.html">Article</a>',
 'Linde Engineering. World-scale LNG plants: MFC process, three refrigeration cycles, Hammerfest. <a href="https://www.linde-engineering.com/en/process-plants/lng-and-natural-gas-processing-plants/world-scale-lng-plants/">Page</a>',
 'Equinor. Snøhvit Future: onshore compression from 2029, electric operation from 2030; about 850,000 t CO₂ per year avoided. <a href="https://equinor.com/energy/snohvit-future">Page</a>',
 'GE (2004). Tests completed on GE compressors for Europe’s first LNG plant: five LM6000PD gas turbines, 43 MW each at ISO. <a href="https://www.ge.com/news/press-releases/expanding-lng-technology-frontiers-tests-completed-ge-compressors-europes-first-lng">Press release</a>',
 'GE. LM6000 fact sheet: simple-cycle net efficiency 39.3–41.3 % (LHV). <a href="https://www.ge.com/content/dam/gepower-pgdp/global/en_US/documents/product/lm6000-pf-plus-fact-sheet.pdf">PDF</a>',
 'Mechademy. Snøhvit LNG plant: 4.3 MMTPA; tube failures in the seawater exchangers from flow-induced vibration. <a href="https://www.mechademy.com/lng_plant/snohvit-lng-plant/">Page</a>',
 'Engineering ToolBox. Fossil fuels energy content: natural gas 54.0 MJ/kg gross, 48.7 MJ/kg net (HHV/LHV = 1.109). <a href="https://www.engineeringtoolbox.com/fossil-fuels-energy-content-d_1298.html">Page</a>',
 'US EPA. GHG emission factors hub: natural gas 53.06 kg CO₂ per MMBtu (HHV). <a href="https://www.epa.gov/system/files/documents/2024-02/ghg-emission-factors-hub-2024.pdf">PDF</a>',
 'S&amp;P Global (9 Nov 2026). Platts assessed Dec-2026 EU allowances at €86.69/t CO₂ on 6 Nov 2026. <a href="https://www.spglobal.com/energy/en/news-research/latest-news/energy-transition/110926-eu-cuts-ets-emissions-2-in-2025-as-revenues-hit-432-billion">Article</a>',
 'Exchange rate, mid-November 2026: about 1.10 USD per EUR. <a href="https://moneyexchangerate.org/currencyexchange/eur/usd/1">Rate page</a>',
 'KPMG (Apr 2026). Norway: CO₂ tax exemption for EU ETS-covered entities from March 2026. <a href="https://kpmg.com/us/en/taxnewsflash/news/2026/04/tnf-norway-new-co2-tax-exemptions-for-emissions-trading-system-covered-entities.html">Article</a>',
 'Bell, I. H. et al. CoolProp 8.1: critical constants, ideal-gas heat capacities, and the GERG-2008 reference used to check our SRK bubble and dew points. <a href="http://www.coolprop.org">coolprop.org</a>',
 'NIST Chemistry WebBook: standard enthalpies of combustion of methane, ethane and propane (used for the LNG heating value).',
 'Soave, G. (1972). Equilibrium constants from a modified Redlich-Kwong equation of state. Chem. Eng. Sci. 27, 1197–1203.',
 'Skogestad, S. (2000). Plantwide control: the search for the self-optimizing control structure. J. Process Control 10, 487–507. Loss definition; control layers by time scale (scheduling weeks, site-wide optimisation day, local optimisation hour, supervisory minutes, regulatory seconds). <a href="https://skoge.folk.ntnu.no/publications/2000/self1/self1.pdf">PDF</a>',
 'Skogestad, S. (2004). Near-optimal operation by self-optimizing control: from process control to marathon running and business systems. Comput. Chem. Eng. 29, 127–137. <a href="https://skoge.folk.ntnu.no/publications/2004/self_economy_cce_special-issue/sdarticle.pdf">PDF</a>',
 'Verheyleweghen, A. (2015). MSc thesis, NTNU (two-stage propylene refrigeration cycle; exact local method for SOC; MATLAB fmincon). <a href="https://jaschke.folk.ntnu.no/Masters/MasterTheses/2015/Verheyleweghen/">Folder</a>',
 'Statoil. Snøhvit, System 25, simplified flowsheet LNG (SAT a.s, rev 0). Not distributed.',
 'Statoil (2010). Hammerfest LNG plant block flow diagram (fractionation supplies C1/C2/C3 refrigerant make-up), conference slides hosted on Scribd.',
 'Prodi Teknik Elektro ITB. Pedoman Pelaksanaan Tugas Akhir Capstone Design, v. Oktober 2026 (Monev weeks).',
 'Skogestad, S. (2025). APC1 Introduction and APC2 Plantwide control, lecture slides, NTNU: procedure steps S1–S7; “control active constraints tightly”; “only if necessary consider RTO on top”; supervisory layer switches between active constraints; combining layers into one economic MPC is generally not a good idea. <a href="https://skoge.folk.ntnu.no/vgprosessregulering/lectures-slides-2025/APC2%20-%20Plantwide%20control.pdf">APC2 PDF</a>',
 'Skogestad, S. (2019). Course 1: Introduction to plantwide control (Thailand): back-off for active output constraints, “squeeze and shift”; properties of good self-optimising variables. <a href="https://skoge.folk.ntnu.no/presentation/thailand-jan19-economic-plantwide-control/Course%201%20-%20Introduction%20to%20plantwide%20control.pdf">PDF</a>',
 'Wächter, A. &amp; Biegler, L. T. (2006). On the implementation of an interior-point filter line-search algorithm for large-scale nonlinear programming. Math. Program. 106, 25–57 (IPOPT).',
 'Andersson, J. A. E., Gillis, J., Horn, G., Rawlings, J. B. &amp; Diehl, M. (2019). CasADi: a software framework for nonlinear optimization and optimal control. Math. Program. Comput. 11, 1–36. <a href="https://web.casadi.org/docs/">Docs</a>',
 'Kraft, D. (1988). A software package for sequential quadratic programming. DFVLR-FB 88-28 (SLSQP, the method behind scipy.optimize SLSQP).',
 'Darby, M. L., Nikolaou, M., Jones, J. &amp; Nicholson, D. (2011). RTO: an overview and assessment of current practice. J. Process Control 21, 874–884.',
 'Halvorsen, I. J., Skogestad, S., Morud, J. C. &amp; Alstad, V. (2003). Optimal selection of controlled variables. Ind. Eng. Chem. Res. 42, 3273–3284 (exact local method).',
 'Alstad, V. &amp; Skogestad, S. (2007). Null space method for selecting optimal measurement combinations as controlled variables. Ind. Eng. Chem. Res. 46, 846–853.',
 'Jensen, J. B. &amp; Skogestad, S. (2009). Steady-state operational degrees of freedom with application to refrigeration cycles. Ind. Eng. Chem. Res. 48, 6652–6659. <a href="https://skoge.folk.ntnu.no/publications/2009/jensen_dof_iec/ie800565z.pdf">PDF</a>',
 'Equinor. Snøhvit, Melkøya and Hammerfest LNG: LNG ships call at Melkøya every 5 days. <a href="https://www.equinor.com/en/what-we-do/norwegian-continental-shelf-platforms/snohvit.html">Page</a>',
 'Jacobsen, M. G. &amp; Skogestad, S. (2011). Active constraint regions for optimal operation of chemical processes. Ind. Eng. Chem. Res. 50, 11226–11236: locate region borders by solving for the disturbance at which a constraint becomes active, with few optimisations. <a href="https://skoge.folk.ntnu.no/publications/2011/jacobsen_active-constraints-part1/ie2012196.pdf">PDF</a>',
 'Jacobsen, M. G. &amp; Skogestad, S. (2011). Active constraint regions for optimal operation of a simple LNG process (PRICO): five regions over feed rate and ambient temperature, two control structures. 2nd Trondheim Gas Technology Conference. <a href="https://www.sintef.no/globalassets/project/trondheim_gts/presentasjoner/active-constraint-regions-for-a-simple-lng-process.pdf">Slides</a>',
 'Skogestad, S. (2004). Control structure design for complete chemical plants. Comput. Chem. Eng. 28, 219–234: the top-down and bottom-up plantwide procedure. <a href="https://skoge.folk.ntnu.no/publications/2004/control_structure_design_cce/">Page</a>',
 'Dirza, R. &amp; Skogestad, S. (2024). Primal–dual feedback-optimizing control with override for real-time optimization. J. Process Control 138, 103208. <a href="https://folk.ntnu.no/skoge/publications/2024/dirza-primal-dual-with-override-JPC-2024/dirza-JPC-2024.pdf">PDF</a>',
 'Jensen, J. B. &amp; Skogestad, S. (2007). Optimal operation of simple refrigeration cycles, Part II: Selection of controlled variables. Comput. Chem. Eng. 31, 1590–1601.',
 'Seborg, D. E., Edgar, T. F., Mellichamp, D. A. &amp; Doyle, F. J. (2011). Process Dynamics and Control, 3rd ed. Wiley: feedforward and ratio control (ratio station on the manipulated stream, wild stream measured).',
 'Rachford, H. H. &amp; Rice, J. D. (1952). Procedure for use of electronic digital computers in calculating flash vaporization hydrocarbon equilibrium. J. Petroleum Technology 4(10) (the Rachford–Rice equation for the vapour fraction).',
 'Schmidt, W. P., Vujcich, D. &amp; Butler, C. R. (2023). LNG: built to perform. Air Products, reprinted from LNG Industry: coil-wound vs brazed aluminium heat exchangers in LNG liquefaction. <a href="https://www.airproducts.co.uk/-/media/files/en/lng/lng-built-to-perform-jan2023.pdf">PDF</a>',
 'Chart Industries. Brazed aluminium heat exchangers in LNG processes (BAHX: plate-fin cores, surface area per volume 6–10× a coil-wound exchanger). <a href="https://files.chartindustries.com/BAHX-LNG-process.pdf">PDF</a>',
 'Smith, J. M., Van Ness, H. C. &amp; Abbott, M. M. (2005). Introduction to Chemical Engineering Thermodynamics, 7th ed. McGraw-Hill: steady-flow energy balance, throttling (isenthalpic), isentropic compressor and turbine efficiency.',
 'Peng, D.-Y. &amp; Robinson, D. B. (1976). A new two-constant equation of state. Ind. Eng. Chem. Fundam. 15(1), 59–64.',
 'Kunz, O. &amp; Wagner, W. (2012). The GERG-2008 wide-range equation of state for natural gases and other mixtures. J. Chem. Eng. Data 57(11), 3032–3091.'
]
critSrc = {'S2000': 16, 'S2004': 17, 'APC2': 22, 'C1': 23, 'IPOPT': 24, 'CASADI': 25, 'SLSQP': 26, 'DARBY': 27, 'HALV': 28, 'ALSTAD': 29, 'JS2009': 30, 'EQSHIP': 31, 'JAC2011': 32, 'JACLNG': 33, 'S2004b': 34, 'DIRZA': 35, 'JS2007': 36}
_keys = ['JS2006','OGJ2007','LINDE','EQSF','GE2004','GELM6000','MECH','ETB','EPA','PLATTS','FX','KPMG','COOLPROP','NIST','SOAVE','S2000','S2004','VERH2015','STATOIL25','HLNG2010','PEDOMAN','APC','C1','IPOPT','CASADI','SLSQP','DARBY','HALV','ALSTAD','JS2009','EQSHIP','JAC2011','JACLNG','S2004b','DIRZA','JS2007','SEBORG','RR','AIRPROD','CHART','SVNA','PR1976','GERG2008']
assert len(_keys) == len(sources), (len(_keys), len(sources))
critSrc.update({k: n + 1 for n, k in enumerate(_keys)})
layers = [
 {'name': 'Scheduling', 'time': 'minggu', 'short': 'rencana produksi, perawatan, kargo', 'what': 'Merencanakan apa yang diproduksi dan kapan, serta kapan alat berhenti untuk perawatan. Skala waktu dari {S2000}.', 'lng': 'Kapal LNG singgah di Melkøya sekitar setiap lima hari {EQSHIP}. Jadwal perawatan turbin dan kompresor.', 'us': 'Di luar lingkup.'},
 {'name': 'Optimasi tingkat situs', 'time': 'hari', 'short': 'target seluruh kilang dan neraca energi', 'what': 'Menetapkan target seluruh kilang: laju umpan, alat mana yang berjalan, neraca energi dan bahan bakar.', 'lng': 'Berapa banyak gas yang dicairkan, mengingat daya turbin gas, neraca fuel gas, dan rencana kargo.', 'us': 'Di luar proyek ini. Lapisan ini menetapkan disturbance seperti laju umpan dan batas daya.'},
 {'name': 'Optimasi lokal (RTO)', 'time': 'jam', 'short': 'menghitung ulang setpoint dari model', 'what': 'Menyelesaikan ulang model steady state kilang dengan perkiraan disturbance terbaru, lalu mengirim setpoint baru c_s {DARBY}.', 'lng': 'Akan menghitung ulang tekanan refrigeran, komposisi, dan suhu antar-siklus dari model seperti milik kita.', 'us': 'Model dan optimizer di sini adalah versi offline lapisan ini. Skogestad: tambahkan RTO hanya bila perlu {APC2}.'},
 {'name': 'Kendali supervisori', 'time': 'menit', 'short': 'menjaga CV ekonomi di setpoint', 'what': 'Menjaga variabel terkendali ekonomi CV1 (active constraint dan variabel self-optimizing) di setpoint-nya, berpindah antar-active constraint, dan mencegah lapisan di bawahnya jenuh {APC2}.', 'lng': 'T_LNG = −155 °C, approach temperature, superheat, penanganan batas daya. Selector atau MPC.', 'us': 'Lapisan yang dibangun proyek ini: setpoint dari self-optimizing control. Keselamatan dan stabilisasi tetap di bawahnya.', 'ours': True},
 {'name': 'Kendali regulatori', 'time': 'detik', 'short': 'loop PID yang menstabilkan (CV2)', 'what': 'Loop PID untuk stabilisasi: level, tekanan, laju, anti-surge {APC2}.', 'lng': 'Pengendali level di drum pada P&ID, pengendali kecepatan (SC) dan daya (JC) kompresor, recycle anti-surge.', 'us': 'Dianggap sudah ada. Lapisan supervisori memberinya setpoint.'}
]
compare = [
 {'name': 'Optimasi offline', 'q': 'Di mana optimum untuk setiap disturbance yang diperkirakan, dan constraint mana yang aktif?', 'rows': [['Dijalankan', 'Sekali, saat desain (peta-peta di situs ini).'], ['Model online', 'Tidak.'], ['Disturbance diukur', 'Tidak, disturbance dipilih.'], ['Menangani disturbance yang tidak diukur', 'Tidak. Ini studi, bukan pengendali.'], ['Kegagalan umum', 'Mengira optimum lokal sebagai optimum global. Tidak menghasilkan struktur kendali dengan sendirinya.']]},
 {'name': 'Real-time optimisation (RTO)', 'q': 'Dengan disturbance hari ini, setpoint mana yang optimal sekarang?', 'rows': [['Dijalankan', 'Sekitar setiap jam, setelah steady state terdeteksi {DARBY}.'], ['Model online', 'Ya, diperbarui dari data kilang.'], ['Disturbance diukur', 'Ya, diperkirakan dari data.'], ['Menangani disturbance yang tidak diukur', 'Baru setelah model diperbarui berikutnya.'], ['Kegagalan umum', 'Model yang tidak cocok atau pengukuran yang bias memberi setpoint yang salah atau tidak layak (lihat kebijakan di atas).']]},
 {'name': 'Self-optimizing control (SOC)', 'q': 'Apa yang harus ditahan konstan supaya operasi tetap dekat optimum tanpa optimasi ulang?', 'rows': [['Dijalankan', 'CV dipilih saat desain. Umpan balik berjalan terus.'], ['Model online', 'Tidak.'], ['Disturbance diukur', 'Tidak. Umpan balik pada CV yang menolaknya.'], ['Menangani disturbance yang tidak diukur', 'Ya, lewat CV.'], ['Kegagalan umum', 'CV yang buruk memberi loss besar. Butuh analisis loss saat desain {S2000}{HALV}{ALSTAD}.']]}
]
steps = [
 {'n': 'S1', 't': 'Biaya J dan constraint', 'd': 'J = gas bahan bakar + CO₂ − nilai LNG, listrik daratan 0 (halaman pertama). Constraint: approach ΔT di setiap heat exchanger, superheat suction, T_LNG = −155 °C, daya kompresor.'},
 {'n': 'S2', 't': 'Derajat kebebasan dan optimasi', 'd': '26 derajat kebebasan steady state di Jensen dan Skogestad {JS2009}. Kilang nyata menambah expander dan rasio take-off. Optimasi untuk disturbance yang diperkirakan: air laut, umpan, daya yang tersedia {CASADI}{IPOPT}.'},
 {'n': 'S3', 't': 'Apa yang dikendalikan (CV1)', 'd': 'Active constraint dulu: approach PCHX1 aktif di semua musim, dengan perpindahan antara ujung hangat dan ujung dingin dekat 9 °C. Lalu variabel self-optimizing untuk derajat kebebasan tak terkendala, dengan metode exact local atau null-space {HALV}{ALSTAD}.'},
 {'n': 'S4', 't': 'Di mana laju produksi diatur', 'd': 'Laju umpan saat operasi normal. Batas daya saat turbin gas membatasi (produksi maksimum).'},
 {'n': 'S5', 't': 'Lapisan regulatori (CV2)', 'd': 'Loop level, tekanan, laju, dan anti-surge yang menstabilkan kilang.'},
 {'n': 'S6', 't': 'Lapisan supervisori', 'd': 'Menjaga CV1 di setpoint-nya dan memakai selector untuk berpindah antar-active constraint.'},
 {'n': 'S7', 't': 'Real-time optimisation', 'd': 'Hanya bila loss dengan self-optimizing control terlalu besar {APC2}.'}
]


plan = {
 'w1a': '2026-08-24', 'w1b': '2027-01-18',
 'tasks': [
  {'n': 'Rekayasa proses', 'grp': True, 's': [1, 14], 'e': [1, 14], 'c': 'g-proc', 'ms': False, 'hide': True},
  {'n': 'Flowsheet System 25', 's': [1, 14], 'e': [1, 14], 'c': 'g-proc', 'done': True},
  {'n': 'Fisika alat, masukan, keluaran, batas', 's': [1, 14], 'e': [1, 14], 'c': 'g-proc', 'done': True},
  {'n': 'Fungsi objektif: gas bahan bakar, CO₂, listrik daratan = 0', 's': [1, 14], 'e': [1, 15], 'c': 'g-proc'},
  {'n': 'Perilaku fasa terhadap komposisi dan air laut', 's': [1, 14], 'e': [1, 15], 'c': 'g-proc'},
  {'n': 'Design review', 's': [1, 15], 'e': [1, 15], 'c': 'g-proc', 'ms': True},
  {'n': 'Model equation-oriented di CasADi (SRK, sel HX)', 's': [1, 15], 'e': [1, 19], 'c': 'g-proc'},
  {'n': 'Tambah alat kilang nyata: ratio control, separator, dua core precooling', 's': [1, 17], 'e': [1, 20], 'c': 'g-proc'},
  {'n': 'Validasi terhadap Jensen dan Skogestad dan fakta kilang', 's': [1, 18], 'e': [1, 20], 'c': 'g-proc'},
  {'n': 'IPOPT multi-start, loss contour map, active set', 's': [1, 19], 'e': [2, 2], 'c': 'g-proc'},
  {'n': 'Kendali', 'grp': True, 's': [2, 2], 'e': [2, 2], 'c': 'g-ctrl', 'hide': True},
  {'n': 'SOC: memilih CV (exact local, null space)', 's': [2, 2], 'e': [2, 5], 'c': 'g-ctrl'},
  {'n': 'Bandingkan dengan RTO. Struktur kendali', 's': [2, 4], 'e': [2, 6], 'c': 'g-ctrl'},
  {'n': 'Cek dinamik dan tuning PI (SIMC)', 's': [2, 5], 'e': [2, 7], 'c': 'g-ctrl'},
  {'n': 'Hardware dan dokumen', 'grp': True, 's': [1, 14], 'e': [1, 14], 'c': 'g-doc', 'hide': True},
  {'n': 'B300: alternatif arsitektur, desain', 's': [1, 14], 'e': [1, 16], 'c': 'g-doc'},
  {'n': 'Seri B ditandatangani pembimbing (minggu 16)', 's': [1, 16], 'e': [1, 16], 'c': 'g-doc', 'ms': True},
  {'n': 'B400: bangku uji HIL dan firmware pengendali', 's': [2, 1], 'e': [2, 7], 'c': 'g-doc'},
  {'n': 'Monev B400 (minggu 7)', 's': [2, 7], 'e': [2, 7], 'c': 'g-doc', 'ms': True},
  {'n': 'B500: uji 27 kondisi dan statistik', 's': [2, 8], 'e': [2, 13], 'c': 'g-doc'},
  {'n': 'Monev B500 (minggu 14)', 's': [2, 14], 'e': [2, 14], 'c': 'g-doc', 'ms': True}
 ]
}


method = {
 'steps': [
  {'n': 'S1', 't': 'Biaya dan constraint', 'q': 'Apa yang dimaksud operasi optimal?', 'how': 'Tulis satu fungsi biaya skalar J dan setiap batas operasi sebagai g ≤ 0 {APC2}{S2000}.', 'plant': 'J = gas bahan bakar yang dibakar + CO₂ yang dibayar − LNG yang dijual, listrik daratan 0. Batas: approach ΔT di setiap sel heat exchanger, superheat suction ≥ 10 K, T<sub>LNG</sub> ≤ −155 °C, PR mengembun penuh setelah kondensor air laut, daya kompresor ≤ yang tersedia.', 'out': 'J(x, u, d) dan g(x, u, d) ≤ 0', 'go': [['goal', 'Tujuan'], ['equipment', 'Alat']]},
  {'n': 'S2a', 't': 'Derajat kebebasan', 'q': 'Apa yang bisa diubah pada steady state?', 'how': 'Hitung variabel manipulasi yang mengubah steady state {JS2009}.', 'plant': '26 di Jensen dan Skogestad: 5 kompresor, 4 katup JT, 4 laju air laut, umpan, 9 komposisi, 3 active charge. Kilang nyata menambah 2 expander dan 3 rasio take-off.', 'out': 'Vektor masukan u', 'go': [['model', 'Model matematis']]},
  {'n': 'S2b', 't': 'Optimasi untuk disturbance', 'q': 'Constraint mana yang aktif, dan di mana himpunan itu berubah?', 'how': 'Daftar disturbance d dengan rentang yang diperkirakan, dan implementation error n setiap kandidat pengukuran {S2000}. Selesaikan min J dengan h = 0 dan g ≤ 0, dengan setiap batas di dalam optimizer, dari beberapa titik awal {IPOPT}{CASADI}. Lalu cari batas antardaerah active constraint secara langsung, dengan menyelesaikan nilai disturbance saat sebuah constraint mulai aktif, bukan dengan grid atau sampling {JAC2011}.', 'plant': 'd: air laut 2–18 °C, umpan 90–110 %, daya yang tersedia 90–100 %, komposisi umpan. Approach PCHX1 aktif di mana-mana, dengan perpindahan dari ujung hangat ke ujung dingin pada 9.4 °C, dan batas daya yang miring mengikuti air laut (peta di bawah).', 'out': 'Peta daerah. u*(d) dan J*(d) di setiap daerah', 'go': [['optimize', 'Optimasi'], ['method', 'peta daerah di bawah']]},
  {'n': 'S3', 't': 'Apa yang dikendalikan (CV1)', 'q': 'Variabel mana yang, bila ditahan di setpoint konstan, menjaga loss tetap kecil?', 'how': 'Di setiap daerah, kendalikan active constraint dengan ketat, dengan back-off minimal sebesar error pengukurannya {C1}. Untuk setiap derajat kebebasan tak terkendala yang tersisa, pilih variabel self-optimizing: evaluasi loss L = J(u, d) − J*(d) dengan c = c<sub>s</sub> + n pada himpunan disturbance, atau pakai metode exact local dan null-space {S2000}{HALV}{ALSTAD}.', 'plant': 'Aktif: approach PCHX1 (ujung hangat atau dingin), superheat di suction, T<sub>LNG</sub>. Tak terkendala: 13 derajat kebebasan, 9 di antaranya komposisi. Kandidat variabel untuk siklus refrigerasi: Jensen dan Skogestad {JS2007}.', 'out': 'CV1 untuk setiap daerah', 'go': [['control', 'Kendali']]},
  {'n': 'S4', 't': 'Throughput manipulator', 'q': 'Di mana laju produksi diatur?', 'how': 'Mode 1, umpan tertentu: di umpan. Mode 2, produksi maksimum: di bottleneck {APC2}.', 'plant': 'Laju umpan saat operasi normal. Daya kompresor saat turbin gas membatasi (daerah III dan IV di peta).', 'out': 'Lokasi TPM dan perpindahan mode', 'go': [['method', 'peta daerah di bawah']]},
  {'n': 'S5', 't': 'Lapisan regulatori (CV2)', 'q': 'Apa yang harus dikendalikan supaya kilang stabil?', 'how': 'Stabilkan level, tekanan, dan laju dengan loop PID yang tidak jenuh {APC2}.', 'plant': 'Level drum dan separator, tekanan suction, recycle anti-surge, loop kecepatan (SC) dan daya (JC) kompresor di P&amp;ID.', 'out': 'Loop PID dan setpoint-nya', 'go': [['plant', 'P&amp;ID']]},
  {'n': 'S6', 't': 'Lapisan supervisori', 'q': 'Bagaimana CV1 dijaga di setpoint-nya saat active set berubah?', 'how': 'Kendalikan CV1 dengan menggerakkan setpoint CV2. Berpindah antar-active constraint dengan selector {APC2}, atau tangani perpindahan dengan satu struktur tetap lewat primal–dual feedback-optimizing control dengan override {DIRZA}.', 'plant': 'Dua pengendali approach (ujung hangat, ujung dingin) yang bekerja pada P<sub>m</sub> lewat min-selector. Override daya yang mengambil alih umpan saat turbin gas membatasi.', 'out': 'Struktur supervisori dengan logika perpindahannya', 'go': [['control', 'Kendali']]},
  {'n': 'S7', 't': 'Real-time optimisation', 'q': 'Apakah loss yang tersisa cukup besar untuk membenarkan RTO?', 'how': 'Tambahkan RTO di atasnya hanya bila loss dengan self-optimizing control terlalu besar {APC2}{DARBY}.', 'plant': 'Diputuskan setelah loss struktur S3 diketahui.', 'out': 'RTO atau tidak', 'go': [['control', 'Kendali']]}
 ],
 'regionText': [
  {'name': 'ujung hangat terjepit, daya bebas', 'active': 'Approach ujung hangat PCHX1: uap refrigeran MP, pada titik embun + 10 K, harus tetap di bawah gas yang masuk.', 'cv': 'ΔT ujung hangat PCHX1 di setpoint-nya (dengan back-off), dengan menggerakkan P<sub>m</sub>.', 'tpm': 'Laju umpan (mode 1, umpan tertentu).'},
  {'name': 'ujung dingin terjepit, daya bebas', 'active': 'Approach ujung dingin PCHX1: refrigeran MP yang mendidih harus tetap di bawah gas yang keluar pada −17.3 °C.', 'cv': 'ΔT ujung dingin PCHX1, dengan menggerakkan P<sub>m</sub>. Min-selector di antara kedua pengendali ΔT berpindah antara daerah I dan II dengan sendirinya.', 'tpm': 'Laju umpan (mode 1, umpan tertentu).'},
  {'name': 'ujung hangat terjepit, daya terbatas', 'active': 'Seperti daerah I, ditambah daya kompresor di batas maksimum yang tersedia.', 'cv': 'ΔT ujung hangat dengan P<sub>m</sub>. Daya kompresor ditahan di batasnya.', 'tpm': 'Bottleneck: umpan dikurangi sampai dayanya cukup (mode 2, produksi maksimum).'},
  {'name': 'ujung dingin terjepit, daya terbatas', 'active': 'Seperti daerah II, ditambah daya kompresor di batas maksimum yang tersedia.', 'cv': 'ΔT ujung dingin dengan P<sub>m</sub>. Daya kompresor ditahan di batasnya.', 'tpm': 'Bottleneck: umpan dikurangi sampai dayanya cukup (mode 2, produksi maksimum).'}
 ],
 'roles': [
  ['S2', 'Di mana optimumnya, dan constraint mana yang aktif?', 'Optimasi berkendala dengan batas di dalamnya, beberapa titik awal, dan pencarian akar untuk setiap batas daerah {JAC2011}', 'Tidak ada. Optimasi ulang di beberapa titik pilihan hanya memberi jawaban lokal di titik-titik itu.'],
  ['S3', 'Variabel terkendali mana yang menjaga loss tetap kecil?', 'Loss dengan setpoint tetap, L = J(c<sub>s</sub> + n, d) − J*(d), pada himpunan disturbance, atau metode exact local {S2000}{HALV}', 'Menentukan himpunan disturbance D: kombinasi disturbance yang terbatas, sering kali nilai ekstremnya {S2000}.'],
  ['S6–S7', 'Apakah struktur berpindah dengan benar antardaerah?', 'Simulasikan struktur kendali melewati batas yang ditemukan di S2', 'Titik di kedua sisi setiap batas, dipilih dari peta daerah.'],
  ['B500', 'Apakah produk jadi memenuhi spesifikasinya?', 'Jalankan struktur kendali, bukan optimizer, pada kondisi uji', 'Himpunan uji: 27 kondisi, air laut × umpan × daya yang tersedia.']
 ],
 'regions': json.load(open(DAT + 'regions.json'))
}

contours = json.load(open(DAT + 'contours.json'))
for _k, _t in {'A': ('Suhu NG setelah PCHX2 vs setelah LCHX', 'T NG setelah PCHX2 (°C)', 'T NG setelah LCHX (°C)'),
               'B': ('Komposisi LR: metana vs propana (etana sebagai penyeimbang), batas ±0.1 di sekitar nominal', 'Fraksi mol metana LR', 'Fraksi mol propana LR'),
               'C': ('Komposisi PR vs tekanan menengah PR', 'Fraksi mol etana PR', 'Tekanan menengah PR Pm (bar)')}.items():
    if _k in contours: contours[_k]['title'], contours[_k]['xlab'], contours[_k]['ylab'] = _t
socg = json.load(open(DAT + 'soc_grid.json'))
socg = {'Pms': socg['Pms'], 'Tsws': socg['Tsws'], 'rows': socg['rows']}
audit = json.load(open(DAT + 'audit_grid.json'))
_eo = ROOT + 'data/eo.json'
eo = json.load(open(_eo)) if __import__('os').path.exists(_eo) else None
DATA = {'eo': eo, 'diffs': diffs, 'validation': val, 'validationText': validationText, 'vars': vars_html, 'sliceText': sliceText,
        'sources': sources, 'plan': plan, 'contours': contours,
        'critSrc': critSrc, 'method': method, 'layers': layers, 'compare': compare, 'steps': steps, 'soc': socg, 'audit': audit}

html = open(SRC + 'index.html').read()
css = open(SRC + 'style.css').read()
tokens = open(SRC + 'tokens.css').read()
base = open(SRC + 'base.css').read()
# stamp lines must come first; then scale tokens, base, page
stamp_end = css.index('*/', css.index('waive')) + 2
css_all = css[:stamp_end] + '\n' + tokens.replace('color-scheme: dark;', 'color-scheme: light;') + '\n' + base + '\n' + css[stamp_end:]
import re as _re
css_all = _re.sub(r'/\*.*?\*/', '', css_all, flags=_re.S)  # no tool stamps or comments in the delivered file
js = ''.join(open(SRC + f).read() + '\n' for f in ['thermo.js', 'model.js', 'flowsheet.js', 'charts.js', 'pid.js', 'content.js', 'eqx.js', 'cutaway.js', 'methods.js', 'method.js', 'streams.js', 'hil.js', 'app.js'])
html = html.replace('/*{{CSS}}*/', css_all).replace('{{LOGO}}', logo)
html = html.replace('/*{{DATA}}*/', 'window.APPDATA = ' + json.dumps(DATA, ensure_ascii=False) + ';')
html = html.replace('/*{{JS}}*/', js)
for k in EQ:
    html = html.replace('{{EQ:' + k + '}}', mathml(k))
import os as _os
_vr = ROOT + 'optim/vh2015/result.json'; _vm = ROOT + 'optim/vh2015/multistart.json'
if _os.path.exists(_vr):
    _r = json.load(open(_vr)); _m = json.load(open(_vm)) if _os.path.exists(_vm) else []
    th = {'economic': {'N': '1 (kode: 1.003)', 'XV1': '0.5 (kode: 0.5041)', 'Q1': 1044.2, 'Q2': 74.5, 'PTH1': 288.5, 'PTH2': 545.2, 'COP': 1.342, 'act': 'FCP3 ↑'},
          'cop': {'N': '0.9 (batas bawah)', 'XV1': '1 (batas atas)', 'Q1': 524.8, 'Q2': 89.8, 'PTH1': 134.0, 'PTH2': 243.3, 'COP': 1.629, 'act': 'N ↓, XV1 ↑, FCP3 ↑'}}
    lab = {'N': 'Kecepatan kompresor N (–)', 'XV1': 'Bukaan katup XV1 (–)', 'Q1': 'Beban panas, evaporator LP Q1 (kW)', 'Q2': 'Beban panas, evaporator IP Q2 (kW)', 'PTH1': 'Daya, kompresor 1 (kW)', 'PTH2': 'Daya, kompresor 2 (kW)', 'COP': 'COP = (Q1 + Q2)/(W1 + W2)'}
    def cell(c, k):
        v = _r[c]['COP'] if k == 'COP' else _r[c]['y'][k]
        return f'{v:.4g}'
    rows = ''.join(f'<tr><td>{lab[k]}</td><td class="num">{cell("economic", k)}</td><td class="num">{th["economic"][k]}</td><td class="num">{cell("cop", k)}</td><td class="num">{th["cop"][k]}</td></tr>' for k in lab)
    arrow = lambda c: ', '.join(a + (' ↓' if (a == 'N' and _r[c]['y']['N'] < 0.95) else ' ↑') for a in _r[c]['active'])
    rows += f'<tr><td>Batas yang aktif</td><td>{arrow("economic")}</td><td>{th["economic"]["act"]}</td><td>{arrow("cop")}</td><td>{th["cop"]["act"]}</td></tr>'
    ms = [x for x in _m if x.get('case')]; ok = lambda c: [x for x in ms if x['case'] == c and x['ok']]
    nfail = sum(1 for x in _m if 'case' not in x)
    msg = (f'<p class="caption">Multi-start: {len(_m) and (len(ms)//2 + nfail)} masukan awal acak. '
           f'{len(ok("economic"))} run ekonomi dan {len(ok("cop"))} run COP konvergen, semuanya ke optimum yang sama. Tidak ada optimum lokal kedua di rentang yang diambil sampelnya. '
           f'Untuk {nfail} titik awal tidak ada steady state awal. Solver yang mulai jauh dari titik kerja gagal sebelum sempat mengoptimasi. Itulah sebabnya model MFC dibangun dari titik yang bisa diselesaikan.</p>') if _m else ''
    vh = f'<table class="tbl"><thead><tr><th></th><th class="num">Biaya ekonomi, α = 125, β = 1: model ini</th><th class="num">tesis</th><th class="num">COP maksimum: model ini</th><th class="num">tesis</th></tr></thead><tbody>{rows}</tbody></table>{msg}'
    html = html.replace('<!--VH-->', vh)
_ec = ROOT + 'data/eos_compare.json'
if __import__('os').path.exists(_ec):
    E = json.load(open(_ec)); ci = lambda k: f'<a class="cite" href="#sources">[{_keys.index(k) + 1}]</a>'
    mx = lambda q, e: max(abs(x[e][q]) for x in E['pure'])
    rng = lambda q, e: f"{min(x[e][q] for x in E['pure']):+.1f} sampai {max(x[e][q] for x in E['pure']):+.1f} %"
    pc = lambda a, b: 100 * (a - b) / b
    R = []
    LBL = {'PR dew point, 2 bar': 'Titik embun PR, 2 bar', 'PR dew point, 6.45 bar': 'Titik embun PR, 6.45 bar', 'LR dew point, 2 bar': 'Titik embun LR, 2 bar', 'SR dew point, 2 bar': 'Titik embun SR, 2 bar',
           'PR bubble point, 14.53 bar (condenser outlet)': 'Titik gelembung PR, 14.53 bar (keluaran kondensor)', 'SR bubble point, 2.2 bar': 'Titik gelembung SR, 2.2 bar',
           'NG feed 11 °C → LNG −155 °C (total duty per mol)': 'umpan NG 11 °C → LNG −155 °C (beban total per mol)', 'NG 11 → −51.5 °C (precooling)': 'NG 11 → −51.5 °C (precooling)',
           'NG −51.5 → −74.9 °C (liquefaction)': 'NG −51.5 → −74.9 °C (liquefaction)', 'NG −74.9 → −155 °C (subcooling)': 'NG −74.9 → −155 °C (subcooling)',
           'LNG density at −155 °C, 59.5 bar': 'Densitas LNG pada −155 °C, 59.5 bar', 'NG density at −74.9 °C, 60 bar': 'Densitas NG pada −74.9 °C, 60 bar'}
    L = lambda t: LBL.get(t, t)
    R.append(('Tekanan uap, N₂, C₁, C₂, C₃ murni, T<sub>r</sub> 0.6–0.9', 'EoS acuan', f"dalam {mx('Psat', 'SRK'):.1f} %", f"dalam {mx('Psat', 'PR'):.1f} %"))
    R.append(('Densitas cairan jenuh, titik yang sama', 'EoS acuan', rng('rhoL', 'SRK'), rng('rhoL', 'PR')))
    R.append(('Kalor penguapan, titik yang sama', 'EoS acuan', f"dalam {mx('dHvap', 'SRK'):.1f} %", f"dalam {mx('dHvap', 'PR'):.1f} %"))
    for x in E['sat']:
        R.append((L(x['label']), f"{x['ref'] - 273.15:.1f} °C", f"{x['SRK'] - x['ref']:+.2f} K", f"{x['PR'] - x['ref']:+.2f} K"))
    for x in E['dh']:
        if x['label'].startswith('NG'): R.append(('Δh ' + L(x['label']), f"{x['ref'] / 1000:.2f} kJ/mol", f"{pc(x['SRK'], x['ref']):+.1f} %", f"{pc(x['PR'], x['ref']):+.1f} %"))
    for x in E['rho']:
        R.append((L(x['label']), f"{x['ref']:.0f} kg/m³", f"{pc(x['SRK'], x['ref']):+.1f} %", f"{pc(x['PR'], x['ref']):+.1f} %"))
    ps, pp = E['plant']['SRK'], E['plant']['PR']
    R.append(('<b>Kasus dasar: daya poros total</b>', 'Jensen dan Skogestad 10.896 MW (SRK)', f"{ps['W']:.3f} MW", f"{pp['W']:.3f} MW ({pc(pp['W'], ps['W']):+.1f} %)"))
    R.append(('Kasus dasar: approach minimum PCHX1 / PCHX2 / LCHX / SCHX', '', ' / '.join(f"{v:.2f}" for v in ps['dTmin'].values()) + ' K', ' / '.join(f"{v:.2f}" for v in pp['dTmin'].values()) + ' K'))
    rows = ''.join(f'<tr><td>{a}</td><td class="num">{b}</td><td class="num">{c}</td><td class="num">{d}</td></tr>' for a, b, c, d in R)
    eos = (f'<h2>SRK atau Peng-Robinson</h2><p>Keduanya adalah persamaan keadaan kubik dua parameter, P = RT/(v − b) − a(T)/[(v + δ₁b)(v + δ₂b)]. SRK punya δ = (1, 0), Peng-Robinson δ = (1 + √2, 1 − √2), masing-masing dengan Ω<sub>a</sub>, Ω<sub>b</sub>, dan α(T) sendiri {ci("SOAVE")}{ci("PR1976")}. '
           f'Kode termodinamika (thermo.js) bisa berjalan dengan keduanya. Tabel ini membandingkan keduanya dengan persamaan acuan di CoolProp: persamaan acuan untuk fluida murni, dan model GERG-2008 untuk campuran {ci("COOLPROP")}{ci("GERG2008")}. Keduanya memakai konstanta kritis, kapasitas panas gas ideal, dan k<sub>ij</sub> yang sama <span class="cite">[asumsi untuk PR]</span>.</p>'
           f'<table class="tbl"><thead><tr><th></th><th class="num">Acuan</th><th class="num">SRK</th><th class="num">Peng-Robinson</th></tr></thead><tbody>{rows}</tbody></table>'
           f'<p>Tidak ada yang lebih baik di semua hal. Titik embun dan titik gelembung yang menentukan superheat dan pinch cocok dengan acuan dalam sekitar 1 K untuk keduanya (2.3 K untuk Peng-Robinson di titik gelembung SR). Peng-Robinson mengikuti tekanan uap murni lebih dekat ({mx("Psat", "PR"):.1f} % dibanding {mx("Psat", "SRK"):.1f} %) dan jauh lebih baik untuk NG rapat (dense) pada −75 °C, tetapi melebihkan densitas LNG yang kaya metana sekitar 12 %, sementara SRK berada dalam 1 %. '
           f'Untuk beban NG, yang menentukan daya kompresor, keduanya berada dalam sekitar 1.5 % secara total dan 2–8 % per seksi. Peng-Robinson lebih dekat di subcooling, SRK di precooling dan liquefaction. Pada kilang, Peng-Robinson memberi daya poros {pc(pp["W"], ps["W"]):+.1f} % di kasus dasar. '
           f'Kasus dasar dan optimasi memakai SRK, persamaan keadaan model Jensen dan Skogestad yang menjadi acuan validasinya {ci("JS2006")}. Kolom Peng-Robinson menunjukkan besar perubahannya bila fluid package kilang sendiri yang dipakai.</p>')
    html = html.replace('<!--EOS-->', eos)
assert '{{' not in html, re.findall(r'\{\{[^}]+\}\}', html)
open(OUT, 'w').write(html)
print('wrote', OUT, len(html) // 1024, 'KB', res['jsTot'], res['baseTot'])
