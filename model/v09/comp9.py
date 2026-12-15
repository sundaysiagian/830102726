"""Equipment 7: compressor trains at the v0.9 nominal optimum against the Brighenti et al. (2007) design
table (B07: inlet volume 36/42/42 m3/s, total polytropic head 135/170/320 kJ/kg, driver 65/32/65 MWe).
Isentropic section heads from the v0.8 PR model; suction densities from GERG-2008."""
import sys, pathlib, csv, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from core9 import *
import CoolProp.CoolProp as CP

NAMES = ['Methane', 'Ethane', 'Propane', 'Nitrogen']
SECTIONS = [('PR1', 'B.dry', 'PR.side'), ('PR2', 'PR.mix', 'PR.H'), ('LR', 'L.dry', 'LR.H'),
            ('SR1', 'S.dry', 'SR.M'), ('SR2', 'SR.I', 'SR.H')]
B07 = {'PR': dict(V=36., head=135., MWe=65.), 'LR': dict(V=42., head=170., MWe=32.), 'SR': dict(V=42., head=320., MWe=65.)}


def rho_gerg(x, p, t):
    nz = [i for i in range(4) if x[i] > 0]
    a = CP.AbstractState('GERG2008', '&'.join(NAMES[i] for i in nz)); a.set_mole_fractions([x[i] for i in nz])
    a.update(CP.PT_INPUTS, p * 1e5, t + C)
    return a.rhomass()


def main(path=OUT / 'nominal_streams9.csv', tag='nominal'):
    S = {}
    with open(path, encoding='utf-8-sig') as f:
        for r in csv.DictReader(f):
            S[r['stream']] = dict(m=float(r['kg/s']), P=float(r['bar absolute']), T=float(r['degC']), h=float(r['kJ/kg']),
                                  x=np.array([float(r[k]) for k in ['xCH4', 'xC2', 'xC3', 'xN2']]))
    st = json.loads((OUT / 'study9.json').read_text())
    sec = {}
    for name, a, b in SECTIONS:
        s, d = S[a], S[b]
        s1 = flash(s['T'] + C, s['P'], s['x'])[1]
        t2s = inv(d['P'], s['x'], s1, 1)
        dhs = H(s['x'], d['P'], t2s) - s['h']
        rho = rho_gerg(s['x'], s['P'], s['T'])
        sec[name] = dict(m_kg_s=s['m'], P_in=s['P'], T_in=s['T'], P_out=d['P'], T_out=d['T'], ratio=d['P'] / s['P'],
                         isentropic_head_kJ_kg=dhs, actual_dh_kJ_kg=d['h'] - s['h'], eta_s=dhs / (d['h'] - s['h']),
                         suction_m3_s=s['m'] / rho, shaft_MW=s['m'] * (d['h'] - s['h']) / 1000)
    motor = dict(zip(['PR', 'LR', 'SR'], st['nominal']['motor_MW']))
    trains = {
        'PR': dict(head_kJ_kg=sec['PR1']['isentropic_head_kJ_kg'] + sec['PR2']['isentropic_head_kJ_kg'],
                   first_suction_m3_s=sec['PR1']['suction_m3_s'], second_suction_m3_s=sec['PR2']['suction_m3_s']),
        'LR': dict(head_kJ_kg=sec['LR']['isentropic_head_kJ_kg'], first_suction_m3_s=sec['LR']['suction_m3_s']),
        'SR': dict(head_kJ_kg=sec['SR1']['isentropic_head_kJ_kg'] + sec['SR2']['isentropic_head_kJ_kg'],
                   first_suction_m3_s=sec['SR1']['suction_m3_s']),
    }
    for k, v in trains.items():
        v.update(B07_inlet_m3_s=B07[k]['V'], B07_polytropic_head_kJ_kg=B07[k]['head'], motor_MWe=motor[k],
                 rating_MWe=B07[k]['MWe'], spare_MWe=B07[k]['MWe'] - motor[k],
                 head_ratio_to_B07=v['head_kJ_kg'] / B07[k]['head'], volume_ratio_to_B07=v['first_suction_m3_s'] / B07[k]['V'])
    out = dict(sections=sec, trains=trains, note='model heads are isentropic; B07 heads are polytropic (a few % higher for the same path)')
    save('compressors9' + ('' if tag == 'nominal' else '_' + tag), out)
    for k, v in trains.items():
        print(k, {q: round(w, 3) for q, w in v.items()})
    return out


if __name__ == '__main__':
    main()
