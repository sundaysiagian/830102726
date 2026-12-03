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
        r"P_{s,\mathrm{out}} = P_{s,\mathrm{in}} - \Delta P_s\quad(0.5\ \mathrm{bar\ hot},\ 0.2\ \mathrm{bar\ cold})",
        r"T_{\mathrm{hot}}(Q_n) - T_{\mathrm{cold}}(Q_n) \ge \Delta T_{\min},\qquad n = 1,\dots,N",
        r"Q_n = UA_n\,\Delta T_{\mathrm{lm},n}\quad(\mathrm{design\ model,\ next\ step})"],
 'comp': [r"s(T_{2s},P_2,z) = s(T_1,P_1,z)",
          r"h_2 = h_1 + \frac{h_{2s}-h_1}{\eta_c},\qquad W_c = F\,(h_2-h_1)",
          r"T_1 - T_{\mathrm{dew}}(P_1,z) \ge \Delta T_{\mathrm{sup}} = 10\ \mathrm{K}",
          r"W_c \le W_{c,\max},\qquad F \ge F_{\mathrm{surge}}(P_2/P_1)"],
 'valve': [r"h_{\mathrm{out}} = h_{\mathrm{in}}\qquad(\mathrm{JT\ valve})",
           r"h_{\mathrm{out}} = h_{\mathrm{in}} - \eta_x\,(h_{\mathrm{in}}-h_{\mathrm{out},s}),\qquad W_x = F\,(h_{\mathrm{in}}-h_{\mathrm{out}})\qquad(\mathrm{expander})"],
 'sw': [r"Q_{\mathrm{sw}} = F\,(h_{\mathrm{in}}-h_{\mathrm{out}}),\qquad T_{\mathrm{out}} = T_{\mathrm{sw}} + \Delta T_{\mathrm{app}}",
        r"P_{\mathrm{PR}} \ge P_{\mathrm{bub}}(T_{\mathrm{out}},z_{\mathrm{PR}})\qquad(\mathrm{PR\ fully\ condensed})"],
 'mix': [r"F_{\mathrm{PR}} = F_{\mathrm{PR,MP}} + F_{\mathrm{PR,LP}}",
         r"F\,z = L\,x + V\,y\qquad(\mathrm{drum})",
         r"z_{\mathrm{new}} = (1-r)\,z_{\mathrm{ref}} + r\,z_{\mathrm{gas}}\qquad(\mathrm{ratio\ take\text{-}off})",
         r"\left|z_{k,j} - z_{k,j}^{\mathrm{nom}}\right| \le 0.1"],
 'gt': [r"W_{\mathrm{el}} = \frac{\sum_c W_c}{\eta_{\mathrm{drive}}} - \eta_{\mathrm{gen}}\sum_x W_x - P_{\mathrm{grid}}",
        r"\dot{Q}_{\mathrm{fuel,LHV}} = W_{\mathrm{el}}/\eta_{GT},\qquad \dot{Q}_{\mathrm{fuel,HHV}} = 1.109\,\dot{Q}_{\mathrm{fuel,LHV}}",
        r"\dot{E}_{\mathrm{LNG}} = F_{\mathrm{LNG}}\sum_i x_i\,\mathrm{HHV}_i"],
 'opt': [r"\min_{u}\ J(x,u,d)",
         r"\mathrm{s.t.}\quad h(x,u,d) = 0\qquad(\mathrm{all\ model\ equations})",
         r"g(x,u,d) \le 0\qquad(\Delta T_{\min},\ \Delta T_{\mathrm{sup}},\ T_{\mathrm{LNG}} \le -155\,^{\circ}\mathrm{C},\ W \le W_{\max},\ P \le P_{\max})",
         r"u_{\min} \le u \le u_{\max},\qquad \left|z - z^{\mathrm{nom}}\right| \le 0.1"],
 'loss': [r"L(u,d) = J(u,d) - J^{*}(d),\qquad J^{*}(d) = \min_{u} J(u,d)",
          r"L \ge 0,\quad L = 0\ \mathrm{only\ at\ the\ optimum}"]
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
<p>Same inputs as the published point (compositions, pressures, NG temperatures, 90 % efficiency, 10 K superheat, 11 °C coolers, pressure drops). Refrigerant flows come out of our exchanger energy balances, not from the paper.</p>
<div class="readings">
<div class="reading lead"><span class="rl">Total shaft power, ours vs published</span><span class="rv measured">{res['jsTot']:.3f} vs 10.896</span><span class="ru">MW</span></div>
<div class="reading"><span class="rl">PR flow MP / LP</span><span class="rv measured">{f['pr1']:.0f} / {f['pr2']:.0f} vs 685 / 464</span><span class="ru">mol/s</span></div>
<div class="reading"><span class="rl">LR flow</span><span class="rv measured">{f['lr']:.0f} vs 390</span><span class="ru">mol/s</span></div>
<div class="reading"><span class="rl">SR flow</span><span class="rv measured">{f['sr']:.0f} vs 627</span><span class="ru">mol/s</span></div>
</div>
<p>Total power is {100*(res['jsTot']/10.896-1):+.1f} % off and every flow within about 3 %. The published table lists the precooling flows in the opposite order; the energy balance only closes with 685 mol/s at the MP level.</p>
<p><b>Finding.</b> With these inputs the liquefaction refrigerant leaves its exchanger at its dew point + 10 K = −49.2 °C, while the hot streams enter at −51.5 °C. That is a temperature cross of {res['jsdT'][2]:.1f} K in LCHX (and {res['jsdT'][3]:.2f} K in SCHX). Our SRK and the GERG-2008 reference agree on the dew point (−59.2 °C at 2 bar), so the cross comes from the published data, not from our equation of state.</p>
<p><b>Our base case.</b> A penalty search from the published point moved the LR and SR compositions (all within ±0.1) and the LCHX outlet to −74.9 °C. Every exchanger is then feasible (min ΔT {min(res['bdT']):.2f} K) at {res['baseTot']:.3f} MW, essentially the published 10.896 MW.</p>
"""

vars_html = """
<div class="vars">
<section><h3>Manipulated variables u (26 in Jensen &amp; Skogestad)</h3><ul>
<li>5 compressor speeds or powers (PR LP, PR HP, LR, SR1, SR2)</li><li>4 JT valve openings (PR MP, PR LP, LR, SR)</li><li>4 seawater flows</li><li>1 NG feed flow</li><li>9 refrigerant compositions (3 + 3 + 3 independent)</li><li>3 active charges (refrigerant inventory)</li>
<li>Real plant adds: 2 expander speeds and bypass openings, 3 take-off ratios</li></ul></section>
<section><h3>Disturbances d</h3><ul><li>Seawater temperature</li><li>NG feed rate, temperature and composition</li><li>Available power (gas-turbine capacity, ambient)</li><li>Gas price and CO₂ price</li></ul></section>
<section><h3>States and algebraic variables x</h3><ul><li>T, P, h, s, vapour fraction β, x, y of every stream</li><li>Refrigerant flows F</li><li>Cell temperatures and duties Qₙ in each exchanger</li><li>Drum levels (dynamic model only)</li></ul></section>
<section><h3>Measured / controlled candidates y</h3><ul><li>T_LNG and NG temperatures between exchangers</li><li>Superheat at the 5 suctions</li><li>Suction and discharge pressures</li><li>Compressor powers and speeds</li><li>Drum levels, flow ratios</li></ul></section>
<section><h3>Parameters p</h3><ul><li>T_c, P_c, ω, k_ij, ideal-gas c_p coefficients</li><li>η_c = 0.9, η_x, pressure drops</li><li>UA or ΔT_min per exchanger</li><li>Prices, η_GT, HHV/LHV, emission factor</li></ul></section>
<section><h3>Active constraints at the published optimum (12)</h3><ul><li>Superheat = 10 K at 4 suctions</li><li>T_LNG = −155 °C</li><li>P_low = 2 bar in 3 cycles</li><li>Maximum cooling (11 °C) at 4 coolers</li></ul><p>26 − 12 − 1 (feed treated as a disturbance) leaves 13 unconstrained degrees of freedom, 9 of them compositions.</p></section>
</div>
"""

diffs = [
 ['Refrigerant make-up', 'Three ratio controllers (FF), one valve each: NG into LR at the liquefaction SWHE, NG into SR at the subcooling SWHE, N₂-free product from System 27 (nitrogen removal) into PR', 'Compositions fixed', 'Make-up fraction r per loop; System 27 (nitrogen removal) supplies N₂-free product to the PR loop'],
 ['Precooling', 'Two plate-fin cores (NG; LR + SR), each with MP and LP thermosiphon drums', 'NG1A and NG1B, one per pressure level', 'Both cores; PR split by duty; pinch checked per core'],
 ['Heavy-hydrocarbon (scrub) column', 'Distillation between the precooling passes', 'Not included', 'Upstream of the boundary: feed taken as already scrubbed'],
 ['Liquid expanders', 'On the subcooled SR and on the LNG, generator driven, JT bypass', 'Valves only', 'SR expander as an option; LNG expander downstream of the boundary'],
 ['Nitrogen removal and end flash', 'NRU column at about 1.3 bar; N₂-rich flash gas to fuel', 'Ends at −155 °C, 55 bar', 'Ends at the subcooling SWHE outlet, −155 °C'],
 ['Power supply', 'Electric motors; five LM6000 gas turbines burn the plant’s own gas', 'Shaft work only', 'Fuel and CO₂ cost in J; grid power 0']
]

sliceText = {
 'A': 'Colder NG between the cycles moves duty into the cheaper warm cycles, so cost falls toward the lower left until the exchangers pinch. The optimum sits on that boundary: ΔT_min is an active constraint. All six searches end at the same point, so this slice has one optimum.',
 'B': 'Composition matters: the published LR composition (black square) is infeasible in our model, and the feasible band is narrow. The best point needs less propane than published. All six searches agree, again on the pinch boundary.',
 'C': 'The published PR ethane fraction (37.7 %) is already the best in this slice. Only the medium pressure moves a little (about 6.75 bar instead of 6.45 bar). All searches end together.'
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
 {'name': 'Scheduling', 'time': 'weeks', 'short': 'production plan, maintenance, cargoes', 'what': 'Plans what to produce and when, and when units stop for maintenance. Time scales from {S2000}.', 'lng': 'LNG carriers call at Melkøya about every five days {EQSHIP}; turbine and compressor maintenance windows.', 'us': 'Out of scope.'},
 {'name': 'Site-wide optimisation', 'time': 'day', 'short': 'plant-wide targets and energy balance', 'what': 'Sets plant-wide targets: feed rate, which units run, energy and fuel balance.', 'lng': 'How much gas to liquefy given gas-turbine power, fuel gas balance and the cargo plan.', 'us': 'Outside this project; it sets disturbances such as feed rate and the power cap.'},
 {'name': 'Local optimisation (RTO)', 'time': 'hour', 'short': 'recompute setpoints from a model', 'what': 'Re-solves a steady-state plant model with current disturbance estimates and sends new setpoints c_s {DARBY}.', 'lng': 'Would recompute refrigerant pressures, compositions and inter-cycle temperatures from a model like ours.', 'us': 'The model and optimiser here are the offline version of this layer. Skogestad: add RTO only if necessary {APC2}.'},
 {'name': 'Supervisory control', 'time': 'minutes', 'short': 'keep economic CVs at setpoints', 'what': 'Keeps the economic controlled variables CV1 (active constraints and self-optimising variables) at their setpoints, switches between active constraints, and stops the layer below from saturating {APC2}.', 'lng': 'T_LNG = −155 °C, approach temperatures, superheat, power cap handling; selectors or MPC.', 'us': 'The layer this project builds: setpoints from self-optimising control. Safety and stabilisation stay below.', 'ours': True},
 {'name': 'Regulatory control', 'time': 'seconds', 'short': 'PID loops that stabilise (CV2)', 'what': 'PID loops for stabilisation: levels, pressures, flows, anti-surge {APC2}.', 'lng': 'The level controllers on the P&ID drums, compressor speed (SC) and power (JC) controllers, anti-surge recycles.', 'us': 'Assumed to exist; the supervisory layer gives it setpoints.'}
]
compare = [
 {'name': 'Offline optimisation', 'q': 'Where is the optimum for each expected disturbance, and which constraints are active?', 'rows': [['Runs', 'Once, at design time (the maps on this site).'], ['Model online', 'No.'], ['Disturbance measured', 'No, disturbances are chosen.'], ['Handles an unmeasured disturbance', 'No. It is a study, not a controller.'], ['Typical failure', 'Taking a local optimum for the global one; it gives no control structure by itself.']]},
 {'name': 'Real-time optimisation (RTO)', 'q': 'Given today’s disturbances, which setpoints are optimal now?', 'rows': [['Runs', 'About every hour, after steady state is detected {DARBY}.'], ['Model online', 'Yes, updated from plant data.'], ['Disturbance measured', 'Yes, estimated from data.'], ['Handles an unmeasured disturbance', 'Only after the next model update.'], ['Typical failure', 'A model mismatch or biased measurement gives wrong or infeasible setpoints (see the policies above).']]},
 {'name': 'Self-optimising control (SOC)', 'q': 'What should we keep constant so that operation stays near-optimal without re-optimising?', 'rows': [['Runs', 'CVs chosen offline; feedback runs continuously.'], ['Model online', 'No.'], ['Disturbance measured', 'No; feedback on the CVs rejects it.'], ['Handles an unmeasured disturbance', 'Yes, through the CVs.'], ['Typical failure', 'A poor CV gives a large loss; needs an offline loss analysis {S2000}{HALV}{ALSTAD}.']]}
]
steps = [
 {'n': 'S1', 't': 'Cost J and constraints', 'd': 'J = fuel gas + CO₂ − LNG value, grid power 0 (page 1). Constraints: approach ΔT in every exchanger, suction superheat, T_LNG = −155 °C, compressor power.'},
 {'n': 'S2', 't': 'Degrees of freedom and optimisation', 'd': '26 steady-state degrees of freedom in Jensen &amp; Skogestad {JS2009}; the real plant adds expanders and take-off ratios. Optimise for the expected disturbances: seawater, feed, available power {CASADI}{IPOPT}.'},
 {'n': 'S3', 't': 'What to control (CV1)', 'd': 'Active constraints first: the PCHX1 approach is active in every season, with a switch between warm and cold end near 9 °C. Then self-optimising variables for the unconstrained degrees of freedom, by the exact local or null-space method {HALV}{ALSTAD}.'},
 {'n': 'S4', 't': 'Where to set the production rate', 'd': 'Feed flow in normal operation; the power cap when the gas turbines limit (maximum production).'},
 {'n': 'S5', 't': 'Regulatory layer (CV2)', 'd': 'Levels, pressures, flows and anti-surge loops that stabilise the plant.'},
 {'n': 'S6', 't': 'Supervisory layer', 'd': 'Keeps CV1 at its setpoints and uses selectors to switch between active constraints.'},
 {'n': 'S7', 't': 'Real-time optimisation', 'd': 'Only if the loss with self-optimising control is too large {APC2}.'}
]


plan = {
 'w1a': '2026-08-24', 'w1b': '2027-01-18',
 'tasks': [
  {'n': 'Process engineering', 'grp': True, 's': [1, 14], 'e': [1, 14], 'c': 'g-proc', 'ms': False, 'hide': True},
  {'n': 'System 25 flowsheet', 's': [1, 14], 'e': [1, 14], 'c': 'g-proc', 'done': True},
  {'n': 'Equipment physics, inputs, outputs, limits', 's': [1, 14], 'e': [1, 14], 'c': 'g-proc', 'done': True},
  {'n': 'Objective: fuel gas, CO₂, grid = 0', 's': [1, 14], 'e': [1, 15], 'c': 'g-proc'},
  {'n': 'Phase behaviour vs composition, seawater', 's': [1, 14], 'e': [1, 15], 'c': 'g-proc'},
  {'n': 'Design review', 's': [1, 15], 'e': [1, 15], 'c': 'g-proc', 'ms': True},
  {'n': 'Equation-oriented model in CasADi (SRK, HX cells)', 's': [1, 15], 'e': [1, 19], 'c': 'g-proc'},
  {'n': 'Add real-plant units: ratio controls, separators, two precooling cores', 's': [1, 17], 'e': [1, 20], 'c': 'g-proc'},
  {'n': 'Validate vs Jensen & Skogestad and plant facts', 's': [1, 18], 'e': [1, 20], 'c': 'g-proc'},
  {'n': 'IPOPT multi-start, loss contour maps, active sets', 's': [1, 19], 'e': [2, 2], 'c': 'g-proc'},
  {'n': 'Control', 'grp': True, 's': [2, 2], 'e': [2, 2], 'c': 'g-ctrl', 'hide': True},
  {'n': 'SOC: select CVs (exact local, null space)', 's': [2, 2], 'e': [2, 5], 'c': 'g-ctrl'},
  {'n': 'Compare with RTO; control structure', 's': [2, 4], 'e': [2, 6], 'c': 'g-ctrl'},
  {'n': 'Dynamic check and PI tuning (SIMC)', 's': [2, 5], 'e': [2, 7], 'c': 'g-ctrl'},
  {'n': 'Hardware and documents', 'grp': True, 's': [1, 14], 'e': [1, 14], 'c': 'g-doc', 'hide': True},
  {'n': 'B300: architecture alternatives, design', 's': [1, 14], 'e': [1, 16], 'c': 'g-doc'},
  {'n': 'B-series signed by supervisors (week 16)', 's': [1, 16], 'e': [1, 16], 'c': 'g-doc', 'ms': True},
  {'n': 'B400: HIL bench and controller firmware', 's': [2, 1], 'e': [2, 7], 'c': 'g-doc'},
  {'n': 'Monev B400 (week 7)', 's': [2, 7], 'e': [2, 7], 'c': 'g-doc', 'ms': True},
  {'n': 'B500: 27-condition tests and statistics', 's': [2, 8], 'e': [2, 13], 'c': 'g-doc'},
  {'n': 'Monev B500 (week 14)', 's': [2, 14], 'e': [2, 14], 'c': 'g-doc', 'ms': True}
 ]
}


method = {
 'steps': [
  {'n': 'S1', 't': 'Cost and constraints', 'q': 'What is optimal operation?', 'how': 'Write one scalar cost J and every operational limit as g ≤ 0 {APC2}{S2000}.', 'plant': 'J = fuel gas burnt + CO₂ paid − LNG sold, grid power 0. Limits: approach ΔT in every exchanger cell, suction superheat ≥ 10 K, T<sub>LNG</sub> ≤ −155 °C, PR fully condensed after the seawater condenser, compressor power ≤ available.', 'out': 'J(x, u, d) and g(x, u, d) ≤ 0', 'go': [['goal', 'Goal'], ['equipment', 'Equipment']]},
  {'n': 'S2a', 't': 'Degrees of freedom', 'q': 'What can be adjusted at steady state?', 'how': 'Count the manipulated variables that change the steady state {JS2009}.', 'plant': '26 in Jensen &amp; Skogestad: 5 compressors, 4 JT valves, 4 seawater flows, feed, 9 compositions, 3 active charges. The real plant adds 2 expanders and 3 take-off ratios.', 'out': 'The input vector u', 'go': [['model', 'Mathematical model']]},
  {'n': 'S2b', 't': 'Optimise for the disturbances', 'q': 'Which constraints are active, and where does that set change?', 'how': 'List the disturbances d with their expected ranges, and the implementation error n of each candidate measurement {S2000}. Solve min J subject to h = 0 and g ≤ 0, with every limit inside the optimiser, from several starts {IPOPT}{CASADI}. Then locate the borders between active-constraint regions directly, by solving for the disturbance value at which a constraint becomes active, instead of gridding or sampling {JAC2011}.', 'plant': 'd: seawater 2–18 °C, feed 90–110 %, available power 90–100 %, feed composition. The PCHX1 approach is active everywhere, with a switch from the warm to the cold end at 9.4 °C, and a power border that slopes with seawater (map below).', 'out': 'Region map; u*(d) and J*(d) in each region', 'go': [['optimize', 'Optimisation'], ['method', 'region map below']]},
  {'n': 'S3', 't': 'What to control (CV1)', 'q': 'Which variables, held at constant setpoints, keep the loss small?', 'how': 'In each region, control the active constraints tightly, with a back-off at least as large as the measurement error {C1}. For each remaining unconstrained degree of freedom, choose a self-optimising variable: evaluate the loss L = J(u, d) − J*(d) with c = c<sub>s</sub> + n over the disturbance set, or use the exact local and null-space methods {S2000}{HALV}{ALSTAD}.', 'plant': 'Active: PCHX1 approach (warm or cold end), superheat at the suctions, T<sub>LNG</sub>. Unconstrained: 13 degrees of freedom, 9 of them compositions. Candidate variables for refrigeration cycles: Jensen &amp; Skogestad {JS2007}.', 'out': 'CV1 for each region', 'go': [['control', 'Control']]},
  {'n': 'S4', 't': 'Throughput manipulator', 'q': 'Where is the production rate set?', 'how': 'Mode 1, given feed: at the feed. Mode 2, maximum production: at the bottleneck {APC2}.', 'plant': 'Feed flow in normal operation; compressor power when the gas turbines limit (regions III and IV on the map).', 'out': 'TPM location and the mode switch', 'go': [['method', 'region map below']]},
  {'n': 'S5', 't': 'Regulatory layer (CV2)', 'q': 'What must be controlled to keep the plant stable?', 'how': 'Stabilise levels, pressures and flows with PID loops that do not saturate {APC2}.', 'plant': 'Drum and separator levels, suction pressures, anti-surge recycles, compressor speed (SC) and power (JC) loops on the P&amp;ID.', 'out': 'PID loops and their setpoints', 'go': [['plant', 'P&amp;ID']]},
  {'n': 'S6', 't': 'Supervisory layer', 'q': 'How is CV1 kept at its setpoints when the active set changes?', 'how': 'Control CV1 by moving the CV2 setpoints. Switch between active constraints with selectors {APC2}, or handle the switching with one fixed structure by primal–dual feedback-optimising control with override {DIRZA}.', 'plant': 'Two approach controllers (warm end, cold end) acting on P<sub>m</sub> through a min-selector; a power override that takes over the feed when the gas turbines limit.', 'out': 'Supervisory structure with its switching logic', 'go': [['control', 'Control']]},
  {'n': 'S7', 't': 'Real-time optimisation', 'q': 'Is the remaining loss large enough to justify RTO?', 'how': 'Add RTO on top only if the loss with self-optimising control is too large {APC2}{DARBY}.', 'plant': 'Decided once the loss of the S3 structure is known.', 'out': 'RTO or not', 'go': [['control', 'Control']]}
 ],
 'regionText': [
  {'name': 'warm end pinches, power free', 'active': 'PCHX1 warm-end approach: the MP refrigerant vapour, at dew point + 10 K, must stay below the incoming gas.', 'cv': 'Warm-end ΔT of PCHX1 at its setpoint (with back-off), by moving P<sub>m</sub>.', 'tpm': 'Feed flow (mode 1, given feed).'},
  {'name': 'cold end pinches, power free', 'active': 'PCHX1 cold-end approach: the boiling MP refrigerant must stay below the gas leaving at −17.3 °C.', 'cv': 'Cold-end ΔT of PCHX1, by moving P<sub>m</sub>. A min-selector between the two ΔT controllers moves between regions I and II by itself.', 'tpm': 'Feed flow (mode 1, given feed).'},
  {'name': 'warm end pinches, power limited', 'active': 'As region I, plus compressor power at the available maximum.', 'cv': 'Warm-end ΔT by P<sub>m</sub>; compressor power held at its limit.', 'tpm': 'The bottleneck: feed is reduced until the power fits (mode 2, maximum production).'},
  {'name': 'cold end pinches, power limited', 'active': 'As region II, plus compressor power at the available maximum.', 'cv': 'Cold-end ΔT by P<sub>m</sub>; compressor power held at its limit.', 'tpm': 'The bottleneck: feed is reduced until the power fits (mode 2, maximum production).'}
 ],
 'roles': [
  ['S2', 'Where is the optimum, and which constraints are active?', 'Constrained optimisation with the limits inside, several starts, and a root search for each region border {JAC2011}', 'None. Re-optimising a few chosen points gives local answers at those points only.'],
  ['S3', 'Which controlled variables keep the loss small?', 'Loss with fixed setpoints, L = J(c<sub>s</sub> + n, d) − J*(d), over the disturbance set, or the exact local method {S2000}{HALV}', 'Defines the disturbance set D: a finite set of disturbance combinations, often the extremes {S2000}.'],
  ['S6–S7', 'Does the structure switch correctly between regions?', 'Simulate the control structure across the borders found in S2', 'Points on both sides of each border, chosen from the region map.'],
  ['B500', 'Does the finished product meet its specifications?', 'Run the control structure, not the optimiser, over the test conditions', 'The test set: 27 conditions, seawater × feed × available power.']
 ],
 'regions': json.load(open(DAT + 'regions.json'))
}

contours = json.load(open(DAT + 'contours.json'))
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
js = ''.join(open(SRC + f).read() + '\n' for f in ['thermo.js', 'model.js', 'flowsheet.js', 'charts.js', 'pid.js', 'content.js', 'eqx.js', 'cutaway.js', 'methods.js', 'method.js', 'streams.js', 'app.js'])
html = html.replace('/*{{CSS}}*/', css_all).replace('{{LOGO}}', logo)
html = html.replace('/*{{DATA}}*/', 'window.APPDATA = ' + json.dumps(DATA, ensure_ascii=False) + ';')
html = html.replace('/*{{JS}}*/', js)
for k in EQ:
    html = html.replace('{{EQ:' + k + '}}', mathml(k))
import os as _os
_vr = ROOT + 'optim/vh2015/result.json'; _vm = ROOT + 'optim/vh2015/multistart.json'
if _os.path.exists(_vr):
    _r = json.load(open(_vr)); _m = json.load(open(_vm)) if _os.path.exists(_vm) else []
    th = {'economic': {'N': '1 (code: 1.003)', 'XV1': '0.5 (code: 0.5041)', 'Q1': 1044.2, 'Q2': 74.5, 'PTH1': 288.5, 'PTH2': 545.2, 'COP': 1.342, 'act': 'FCP3 ↑'},
          'cop': {'N': '0.9 (lower bound)', 'XV1': '1 (upper bound)', 'Q1': 524.8, 'Q2': 89.8, 'PTH1': 134.0, 'PTH2': 243.3, 'COP': 1.629, 'act': 'N ↓, XV1 ↑, FCP3 ↑'}}
    lab = {'N': 'Compressor speed N (–)', 'XV1': 'Valve opening XV1 (–)', 'Q1': 'Heat load, LP evaporator Q1 (kW)', 'Q2': 'Heat load, IP evaporator Q2 (kW)', 'PTH1': 'Power, compressor 1 (kW)', 'PTH2': 'Power, compressor 2 (kW)', 'COP': 'COP = (Q1 + Q2)/(W1 + W2)'}
    def cell(c, k):
        v = _r[c]['COP'] if k == 'COP' else _r[c]['y'][k]
        return f'{v:.4g}'
    rows = ''.join(f'<tr><td>{lab[k]}</td><td class="num">{cell("economic", k)}</td><td class="num">{th["economic"][k]}</td><td class="num">{cell("cop", k)}</td><td class="num">{th["cop"][k]}</td></tr>' for k in lab)
    arrow = lambda c: ', '.join(a + (' ↓' if (a == 'N' and _r[c]['y']['N'] < 0.95) else ' ↑') for a in _r[c]['active'])
    rows += f'<tr><td>Active bounds</td><td>{arrow("economic")}</td><td>{th["economic"]["act"]}</td><td>{arrow("cop")}</td><td>{th["cop"]["act"]}</td></tr>'
    ms = [x for x in _m if x.get('case')]; ok = lambda c: [x for x in ms if x['case'] == c and x['ok']]
    nfail = sum(1 for x in _m if 'case' not in x)
    msg = (f'<p class="caption">Multi-start: {len(_m) and (len(ms)//2 + nfail)} random starting inputs. '
           f'{len(ok("economic"))} economic and {len(ok("cop"))} COP runs converge, every one to the same optimum: no second local optimum appears in the sampled range. '
           f'For {nfail} starts no initial steady state exists: a solver started far from a working point fails before it optimises, which is why the MFC model is built up from a point that solves.</p>') if _m else ''
    vh = f'<table class="tbl"><thead><tr><th></th><th class="num">Economic cost, α = 125, β = 1: this model</th><th class="num">thesis</th><th class="num">Maximum COP: this model</th><th class="num">thesis</th></tr></thead><tbody>{rows}</tbody></table>{msg}'
    html = html.replace('<!--VH-->', vh)
_ec = ROOT + 'data/eos_compare.json'
if __import__('os').path.exists(_ec):
    E = json.load(open(_ec)); ci = lambda k: f'<a class="cite" href="#sources">[{_keys.index(k) + 1}]</a>'
    mx = lambda q, e: max(abs(x[e][q]) for x in E['pure'])
    rng = lambda q, e: f"{min(x[e][q] for x in E['pure']):+.1f} to {max(x[e][q] for x in E['pure']):+.1f} %"
    pc = lambda a, b: 100 * (a - b) / b
    R = []
    R.append(('Vapour pressure, pure N₂, C₁, C₂, C₃, T<sub>r</sub> 0.6–0.9', 'reference EoS', f"within {mx('Psat', 'SRK'):.1f} %", f"within {mx('Psat', 'PR'):.1f} %"))
    R.append(('Saturated liquid density, same points', 'reference EoS', rng('rhoL', 'SRK'), rng('rhoL', 'PR')))
    R.append(('Heat of vaporisation, same points', 'reference EoS', f"within {mx('dHvap', 'SRK'):.1f} %", f"within {mx('dHvap', 'PR'):.1f} %"))
    for x in E['sat']:
        R.append((x['label'], f"{x['ref'] - 273.15:.1f} °C", f"{x['SRK'] - x['ref']:+.2f} K", f"{x['PR'] - x['ref']:+.2f} K"))
    for x in E['dh']:
        if x['label'].startswith('NG'): R.append(('Δh ' + x['label'], f"{x['ref'] / 1000:.2f} kJ/mol", f"{pc(x['SRK'], x['ref']):+.1f} %", f"{pc(x['PR'], x['ref']):+.1f} %"))
    for x in E['rho']:
        R.append((x['label'], f"{x['ref']:.0f} kg/m³", f"{pc(x['SRK'], x['ref']):+.1f} %", f"{pc(x['PR'], x['ref']):+.1f} %"))
    ps, pp = E['plant']['SRK'], E['plant']['PR']
    R.append(('<b>Base case: total shaft power</b>', 'Jensen &amp; Skogestad 10.896 MW (SRK)', f"{ps['W']:.3f} MW", f"{pp['W']:.3f} MW ({pc(pp['W'], ps['W']):+.1f} %)"))
    R.append(('Base case: minimum approach PCHX1 / PCHX2 / LCHX / SCHX', '', ' / '.join(f"{v:.2f}" for v in ps['dTmin'].values()) + ' K', ' / '.join(f"{v:.2f}" for v in pp['dTmin'].values()) + ' K'))
    rows = ''.join(f'<tr><td>{a}</td><td class="num">{b}</td><td class="num">{c}</td><td class="num">{d}</td></tr>' for a, b, c, d in R)
    eos = (f'<h2>SRK or Peng-Robinson</h2><p>Both are two-parameter cubic equations of state, P = RT/(v − b) − a(T)/[(v + δ₁b)(v + δ₂b)]: SRK has δ = (1, 0), Peng-Robinson δ = (1 + √2, 1 − √2), each with its own Ω<sub>a</sub>, Ω<sub>b</sub> and α(T) {ci("SOAVE")}{ci("PR1976")}. '
           f'The thermodynamics code (thermo.js) runs with either. The table compares both with the reference equations in CoolProp: the pure-fluid reference equations, and the GERG-2008 model for the mixtures {ci("COOLPROP")}{ci("GERG2008")}. Both use the same critical constants, ideal-gas heat capacities and k<sub>ij</sub> <span class="cite">[assumed for PR]</span>.</p>'
           f'<table class="tbl"><thead><tr><th></th><th class="num">Reference</th><th class="num">SRK</th><th class="num">Peng-Robinson</th></tr></thead><tbody>{rows}</tbody></table>'
           f'<p>Neither is better everywhere. The dew and bubble points that set the superheat and the pinch agree with the reference within about 1 K for both (2.3 K for Peng-Robinson at the SR bubble point). Peng-Robinson follows the pure vapour pressures more closely ({mx("Psat", "PR"):.1f} % against {mx("Psat", "SRK"):.1f} %) and the dense NG at −75 °C far better, but over-predicts the density of the methane-rich LNG by about 12 %, where SRK is within 1 %. '
           f'For the NG duty, which sets the compressor power, both are within about 1.5 % in total and 2–8 % section by section: Peng-Robinson is closer in subcooling, SRK in precooling and liquefaction. On the plant, Peng-Robinson gives {pc(pp["W"], ps["W"]):+.1f} % shaft power at the base case. '
           f'The base case and the optimisation use SRK, the equation of state of the Jensen &amp; Skogestad model they are validated against {ci("JS2006")}; the Peng-Robinson column is the size of the change if the plant\'s own fluid package is used instead.</p>')
    html = html.replace('<!--EOS-->', eos)
assert '{{' not in html, re.findall(r'\{\{[^}]+\}\}', html)
open(OUT, 'w').write(html)
print('wrote', OUT, len(html) // 1024, 'KB', res['jsTot'], res['baseTot'])
