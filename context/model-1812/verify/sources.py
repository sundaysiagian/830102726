"""Item 5 of VERIFY.md: sample of the stored v10 constants and of the 12-step table of equipment/01, checked for a
source (author, year, page) or an [ASUMSI] mark, and the cost arithmetic of J* redone from W with those constants.

    cd /home/user/830102726 && python3 -I context/model-1812/verify/sources.py

The constant -> source map below is the verifier's reading of plant.py, basis.py, model/v10/docs/plant.md,
docs/benchmark.md and the source table of model/v10/REPORT-handover.md ([n] = row n there). 'external' = a
document outside the repository with a page or table; 'repo' = the only citation is another repository file;
'asumsi' = marked [ASUMSI] in docs/plant.md or docs/benchmark.md; 'none' = neither.
Writes out/sources.json. No model build.
"""
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *   # noqa: F401,F403

CONST = [
    # file, name, value, citation found, kind
    ('plant.py', 'RATED (motor ratings, MW shaft)', '65 / 32 / 65', 'Siemens Energy 2020 (S15, page 1 of the copy); IEC 60034-1 cl. 5.5.3 for the shaft reading', 'external'),
    ('plant.py', 'MOTOR (motor efficiency)', '0.97', '[41] = HANDOFF.md / model/v09 (repo); docs/plant.md l.66 "[41, ASUMSI]"', 'asumsi'),
    ('plant.py', 'ETA (isentropic efficiency)', '0.82', 'docs/07.md "[ASUMSI agar konsisten dengan 39]"; [39] = model/v09 README (repo)', 'asumsi'),
    ('plant.py', 'GT (gas-turbine efficiency, LHV)', '0.42', '[23] TEP10 Snøhvit power-supply slides, scribd mirror, quote "Thermal efficiency - 42%"; docs/plant.md "[23, ASUMSI]"; context/project.md still says 0.40', 'external'),
    ('plant.py', 'FUEL (fuel gas price)', '9 USD/MMBtu', '[35] = context/project.md (repo, no external source); not marked [ASUMSI] in docs/plant.md l.66', 'repo'),
    ('plant.py', 'CO2 price: EUA x USD/EUR', '86.69 EUR/t x 1.10', '[35] = context/project.md (repo); docs/plant.md: "Harga EUA merupakan skenario proyek" (no [ASUMSI], no market source/date)', 'repo'),
    ('plant.py', 'HHV/LHV ratio in costs()', '1.109', '[35] = context/project.md (repo); no external source', 'repo'),
    ('plant.py', 'CO2 emission factor', '0.05306 t/MMBtu HHV', '[24] US EPA GHG Emission Factors Hub 2024, Table 1 ("Natural Gas 0.001026 53.06")', 'external'),
    ('plant.py', 'HHV per component', '890.6 / 1560.7 / 2219.2 kJ/mol', '[38] = src/thermo.js (repo); REPORT-handover: "Inherited provenance is incomplete"', 'repo'),
    ('plant.py', 'PRICE (LNG product price, mode II)', '9 USD/MMBtu', 'docs/plant.md l.68 "[ASUMSI paritas]"', 'asumsi'),
    ('plant.py', 'FLOOR (minimum approach)', '2 K', '[21] DTU ECOS LNG paper p.10; docs/plant.md C4 "[21, ASUMSI]"', 'external'),
    ('plant.py / mfc', 'superheat at every evaporator outlet', '10 K', '[1] Jensen & Skogestad 2006 §2 (J&S assumption, used for Hammerfest)', 'external'),
    ('plant.py', 'pr.cond: PR liquid at Tsw and Ph - 0.5 bar', '0.5 bar', '[1] J&S 2006 p.1570 seawater-cooler drop; REPORT-handover "inherited ... drops"', 'external'),
    ('study.py', 'UA limits = 1.08 x restoration point', '1.08', 'docs/plant.md l.27 "[ASUMSI cadangan]"', 'asumsi'),
    ('basis.py', 'JS case (J&S 2006 states)', 'Table 1 values', '[1] J&S 2006 Table 1; docs/benchmark.md l.28', 'external'),
    ('basis.py', 'JZ mass compositions NG/PR/LR/SR', '3/90/5/2; 0/0/65/35; 0/5/90/5; 10/50/40/0', '[2] Jensen 2003 App. E Table E.1; four-component projection [ASUMSI] (docs/benchmark.md l.72)', 'external'),
    ('basis.py', 'FN feed', '627,101 kg/h', '[2] Jensen 2003 App. E', 'external'),
    ('basis.py', 'S27 = feed without N2', '-', 'comment "[ASUMSI: NRU removes N2 only]"', 'asumsi'),
    ('basis.py', 'j03()/design() pressures and temperatures (seed)', 'PR 26/8.2/3, LR 20/2.3, SR 44/15/2.35 bar; -20/-51/-78 C', 'docs/benchmark.md l.72 "[2,5,39, ASUMSI untuk nilai penghubung]" for j03; design() values: no citation (numerical seed only)', 'asumsi'),
    ('basis.py / mode I', 'Tsw = 12 C (refrigerant outlet of every seawater cooler)', '12 C', 'docs/plant.md: Statoil 12 C basis [J03]; "air laut ... enam kelvin lebih rendah [ASUMSI]"', 'asumsi'),
]

# ---- equipment/01 README table (No | Quantity | Value | Status | Source or basis)
f = REPO / 'equipment' / '01-seawater-cooler' / 'README.md'
rows = []
for line in f.read_text().splitlines():
    c = [x.strip() for x in line.strip().strip('|').split('|')]
    if len(c) == 5 and c[0].isdigit():
        no, q, v, status, src = c
        has_page = bool(re.search(r'hlm\.|p\.\s?\d|Tabel|Table|kondisi|§|cl\.', src))
        has_author_year = bool(re.search(r'[A-Z][\w&. ]+\(?\d{4}', src))
        marked = '[ASUMSI' in src or 'ASUMSI' in v
        no_src = bool(re.search(r'Tidak ada sumber|Pilihan kami|Asumsi model', src))
        kind = ('asumsi-unmarked' if (no_src and not marked) else 'author-year, no page' if (has_author_year and not has_page)
                else 'ok' if (has_page or marked) else 'derived' if re.search(r'Dihitung|Dari model|dari no', src) else 'check')
        rows.append(dict(no=int(no), quantity=q, value=v, status=status, source=src, finding=kind))

# ---- J* arithmetic from W with the plant.py constants
v10_path()
import plant
W = W_STAR
c = plant.costs(W, 0.0, [0, 1, 0, 0])
q = W / 0.97 / 0.42 * 3.6 / 1.05505585262 * 1.109
J = q * 9 + q * 0.05306 * 86.69 * 1.10
arith = dict(W_MW=W, fuel_MMBtu_h=q, tCO2_h=q * 0.05306, J_by_hand=J, J_costs=c['I'], J_star=J_STAR,
             ok=abs(J - J_STAR) < 0.01 and abs(c['I'] - J_STAR) < 0.01,
             sensitivity_USD_h={'fuel price +1 USD/MMBtu': q, 'EUA +1 EUR/t': q * 0.05306 * 1.10,
                                'GT efficiency 0.40 instead of 0.42': J * (0.42 / 0.40 - 1),
                                'motor efficiency 0.96 instead of 0.97': J * (0.97 / 0.96 - 1)})
out = dict(constants=[dict(zip(('file', 'name', 'value', 'citation', 'kind'), r)) for r in CONST],
           equipment01=rows, arithmetic=arith)
out['unsourced_constants'] = [r for r in out['constants'] if r['kind'] in ('repo', 'none')]
out['equipment01_findings'] = [r for r in rows if r['finding'] not in ('ok', 'derived')]
out['pass'] = not out['unsourced_constants'] and not out['equipment01_findings'] and arith['ok']
dump('sources.json', out)
print('J by hand', round(J, 4), 'costs()', round(c['I'], 4), 'J*', J_STAR, arith['ok'])
print('sensitivities', {k: round(v, 1) for k, v in arith['sensitivity_USD_h'].items()})
print('constants without an external source or [ASUMSI]:')
for r in out['unsourced_constants']: print('  ', r['file'], r['name'], r['value'], '|', r['citation'])
print('equipment/01 rows:')
for r in out['equipment01_findings']: print('  ', r['no'], r['quantity'], r['value'], r['status'], '|', r['finding'], '|', r['source'][:70])
print('PASS' if out['pass'] else 'FAIL')
