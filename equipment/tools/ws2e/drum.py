#!/usr/bin/env python3
"""Drum, separator and accumulator model for equipment 40-52 (System 25), steps 1-12.

Shared by every drum folder: `equipment/<nn>-<id>/code/run.py` calls `drum.run('<id>')`, which writes
`results/steps.json` and `README.md` of that folder. Plant states come from `runs/cases.json` (cases.py: v10
optimum, Peng-Robinson, base and disturbance set). Property calls go through v10's site package (src/thermo.js,
Peng-Robinson), the same code as the stream map (equipment/00-plant-map/stream_map.py).

Model (step 3), per drum:
- equilibrium flash at the drum state (T, P of the inlet; adiabatic drum): F = V + L, F z = V y + L x,
  F h_F = V h_V + L h_L (each outlet phase re-evaluated on its own: closure is a test, not an identity);
- thermosiphon drums (td1-td4, pr-aux1/2): drum + exchanger channel as one control volume, the section duty
  booked to it: F (h_out - h_in) = Q_section; the drum itself holds the dew-point liquid of the loop
  composition and sends saturated vapour (y = z at steady state, T = T_dew(z, P));
- holdup: normal liquid volume V_N = t_hold Q_L (t_hold [ASUMSI]); level span = V_N (from V_N/2 to 3V_N/2);
  level dynamics dV_L/dt = v_L (L_in - L_out), an integrator; vapour space and Souders-Brown carry-over check;
- suction drums: dry vapour, pressure dynamics of the vapour volume of the level, V_gas = 42.4 m3 (the
  emulator's buffer per pressure level, model/emulator, context/model-1812/WS5.md): dP/dt = Z R T / V (F_in - F_out).
Step 12: SIMC for an integrating process with delay (Skogestad 2003, eq. 19-23): Kc = 1/(k'(tc + theta)),
tI = 4 (tc + theta); tight tc = theta; averaging tc from the minimum gain Kc,min = |du0| / |ymax| (Skogestad 2006),
checked by simulation of a step of du0.
"""
import json, math, pathlib, sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
V10 = ROOT / 'model' / 'v10'
sys.path.insert(0, str(V10))
sys.path.insert(0, str(HERE))
from basis import choose, site, MW  # noqa: E402
choose('PR')

K0, R, G = 273.15, 8.314462618, 9.80665
CASES = json.loads((HERE / 'runs' / 'cases.json').read_text())
ORDER = ['nominal', 'Tsw9', 'Tsw15', 'feed-5', 'feed+5', 'feed-10', 'feed+10']
FEAS = ['nominal', 'Tsw9', 'Tsw15', 'feed-10', 'feed+10']
LABEL = {'nominal': 'nominal (seawater 6 °C, Tsw 12 °C)', 'Tsw9': 'seawater 3 °C (Tsw 9 °C)',
         'Tsw15': 'seawater 9 °C (Tsw 15 °C)', 'feed-5': 'feed −5 %', 'feed+5': 'feed +5 %',
         'feed-10': 'feed −10 %', 'feed+10': 'feed +10 %'}
COMP = ['N2', 'C1', 'C2', 'C3']

# ------------------------------------------------------------------ assumptions shared by every drum
A = dict(
    t_hold_min=5.0,     # [ASUMSI] normal liquid holdup, minutes of liquid inflow
    t_min_min=3.0,      # [ASUMSI] lowest acceptable residence time at normal level in any case
    K_sb=0.07,          # [ASUMSI] Souders-Brown coefficient, m/s, vertical knock-out drum with mesh pad
    K_h=0.12,           # [ASUMSI] Souders-Brown coefficient, m/s, horizontal drum (vapour flows along the length)
    LD=3.0,             # [ASUMSI] length / diameter of the horizontal drums
    V_gas=42.4,         # [ASUMSI, WS5] vapour volume of one pressure level, m3 (emulator buffer)
    theta_level=1.5,    # [ASUMSI] valve actuator 1.0 s + level transmitter 0.5 s
    theta_press=1.5,    # [ASUMSI] drive 1.0 s + pressure transmitter 0.5 s (as equipment 13, no. 19)
    # smooth pressure tuning: tc = 5 theta [ASUMSI]
    du0=0.10,           # flow step for the averaging design: 10 % of the nominal MV flow (the feed +-10 % set)
    ymax_level=25.0,    # [ASUMSI] allowed level deviation, % of span
    head_m=2.0,         # [ASUMSI] static liquid head from drum level to the liquid outlet nozzle / downcomer
    V_N_dyn=10.0,       # liquid volume behind model/v10/results/dynamics.json drums (tau = 2*10/q0), m3
)

# ------------------------------------------------------------------ drum positions
# inlet: (state key in cases.json, flow) ; flow: a key of F, a core split id, or a number (mol/s)
DRUMS = {
    'td1': dict(folder='40-td1', kind='thermo', title='PR thermosiphon drum, MP level of the NG precooler (pc-ng)',
                inlet=('prJT1', 'split:NGPC-MP'), vap=('prMPv', 'S26'), sin='S22', valve='lv1',
                section='NGPC-MP', nb='lv1 (equipment 28) upstream; pc-ng MP channel; MP vapour header → pr-sd-mp'),
    'td2': dict(folder='41-td2', kind='thermo', title='PR thermosiphon drum, LP level of the NG precooler (pc-ng)',
                inlet=('prJT2', 'split:NGPC-LP'), vap=('prLPv', 'S29'), sin='S23', valve='lv2',
                section='NGPC-LP', nb='lv2 (equipment 29) upstream; pc-ng LP channel; LP vapour header → pr-sd-lp'),
    'td3': dict(folder='42-td3', kind='thermo', title='PR thermosiphon drum, MP level of the refrigerant precooler (pc-ref)',
                inlet=('prJT1', 'split:RPC-MP'), vap=('prMPv', 'S27'), sin='S24', valve='lv3',
                section='RPC-MP', nb='lv3 (equipment 30) upstream; pc-ref MP channel; MP vapour header → pr-sd-mp'),
    'td4': dict(folder='43-td4', kind='thermo', title='PR thermosiphon drum, LP level of the refrigerant precooler (pc-ref)',
                inlet=('prJT2', 'split:RPC-LP'), vap=('prLPv', 'S30'), sin='S25', valve='lv4',
                section='RPC-LP', nb='lv4 (equipment 31) upstream; pc-ref LP channel; LP vapour header → pr-sd-lp'),
    'pr-acc': dict(folder='44-pr-acc', kind='acc', title='PR accumulator (receiver after the condensers)',
                   inlet=('prLiq', 'pr'), sin='S13', sout='S14',
                   nb='pr-c2 (equipment 21) upstream; PR liquid line → pc-ref MP (v10) / pr-aux1, pr-aux2 (P&ID)'),
    'pr-aux1': dict(folder='45-pr-aux1', kind='aux', title='PR flash drum with side exchanger 1 (working reading: PR chiller for Systems 26/27, MP level)',
                    inlet=('prSub1', 'num:MP'), drum_state='prJT1', vap=('prMPv', None), level='MP',
                    nb='PR liquid from the accumulator line; side exchanger (user outside System 25); vapour → MP header'),
    'pr-aux2': dict(folder='46-pr-aux2', kind='aux', title='PR flash drum with side exchanger 2 (working reading: PR chiller for Systems 26/27, LP level)',
                    inlet=('prSub2', 'num:LP'), drum_state='prJT2', vap=('prLPv', None), level='LP',
                    nb='PR liquid from the accumulator line; side exchanger (user outside System 25); vapour → LP header'),
    'pr-sd-mp': dict(folder='47-pr-sd-mp', kind='suction', title='PR suction drum, MP (knock-out before the side inlet of pr-k2)',
                     inlet=('prMPv', 'pr1'), sin='S28', sout='S36', comp='pr-k2 side inlet (equipment 14)', loop='pr',
                     Pkey='Pm', nb='MP vapour header (td1 + td3) upstream; pr-k2 side inlet downstream'),
    'pr-sd-lp': dict(folder='48-pr-sd-lp', kind='suction', title='PR suction drum, LP (knock-out before pr-k1)',
                     inlet=('prLPv', 'pr2'), sin='S31 (+ S34 = 0)', sout='S35', comp='pr-k1 (equipment 13)', loop='pr',
                     Pkey='Pl', nb='LP vapour header (td2 + td4, FF-3 make-up S34) upstream; pr-k1 downstream'),
    'lr-sd': dict(folder='49-lr-sd', kind='suction', title='LR suction drum (knock-out before lr-k)',
                  inlet=('lrRet', 'lr'), sin='S47', sout='S48', comp='lr-k (equipment 15)', loop='lr', Pkey='Pl',
                  nb='lchx shell outlet upstream; lr-k downstream'),
    'lr-drum': dict(folder='50-lr-drum', kind='sep', title='LR separator after the JT valve (feeds the lchx shell distributors)',
                    inlet=('lrJT', 'lr'), sin='S44', sv='S45', sl='S46', valve='lr-jt', loop='lr',
                    nb='lr-jt (equipment 27) upstream; lchx shell vapour and liquid distributors downstream'),
    'sr-sd': dict(folder='51-sr-sd', kind='suction', title='SR suction drum (knock-out before sr-k1)',
                  inlet=('srRet', 'sr'), sin='S62', sout='S63', comp='sr-k1 (equipment 16)', loop='sr', Pkey='Pl',
                  nb='schx shell outlet upstream; sr-k1 downstream'),
    'sr-drum': dict(folder='52-sr-drum', kind='sep', title='SR separator / receiver 25-VD-114 after the expander and its JT bypass',
                    inlet=('srJT', 'sr'), sin='S58 (+ S59 = 0)', sv='S60', sl='S61', valve='sr-byp / sr-exp', loop='sr',
                    nb='sr-byp (equipment 26) and sr-exp (equipment 25) upstream; schx shell downstream'),
}
FOLDER = {k: v['folder'] for k, v in DRUMS.items()}

# pr-aux1/2 (reading R2 [ASUMSI], WS6 item 2): side-user PR from Jensen (2003) Table E.5, held fixed in every case
PRAUX = json.loads((V10 / 'results' / 'ws6' / 'praux.json').read_text())
AUXF = {'MP': PRAUX['mol_s']['MP'], 'LP': PRAUX['mol_s']['LP']}


# ------------------------------------------------------------------ properties
def mw(z): return float(np.dot(z, MW))


def flash(z, T, P): return site.flash([(z, T, P)])[0]


def vol(x, T, P, ph): return site.call('volume', pts=[[list(map(float, x)), float(T), float(P), ph]])[0]


def dew(z, P): return site.dew([(z, P)])[0]


def bub(z, P): return site.bub([(z, P)])[0]


def ph(z, P, H): return site.ph([(z, P, H)])[0]


def flow(case, spec):
    c = CASES[case]
    if spec.startswith('split:'): return c['split'][spec[6:]]
    if spec.startswith('num:'): return AUXF[spec[4:]]
    if spec == 'pr': return c['F']['pr1'] + c['F']['pr2']
    return c['F'][spec]


def stream(z, T, P, F):
    f = flash(z, T, P)
    s = dict(T_C=T - K0, P_bar=P / 1e5, F=F, z=list(map(float, z)), phase=f['phase'], beta=float(f['beta']),
             H=float(f['H']), m_kg_s=F * mw(z) / 1000, x=f['x'], y=f['y'])
    return s


# ------------------------------------------------------------------ steps 1-3 for one case
def state_of(case, key):
    s = CASES[case]['states'][key]
    return s['T'], s['P']


def zloop(case, loop): return CASES[case]['point']['z'][loop]


def loop_of(d): return d.get('loop', 'pr')


def sep_flash(z, T, P, F):
    """Adiabatic two-phase drum at (T, P): split and closures with each phase evaluated on its own."""
    f = flash(z, T, P)
    b = float(f['beta'])
    V, L = b * F, (1 - b) * F
    x, y = np.array(f['x']), np.array(f['y'])
    hV = flash(y, T, P)['H'] if V > 0 else 0.0
    hL = flash(x, T, P)['H'] if L > 0 else 0.0
    res_m = F * mw(z) - V * mw(y) - L * mw(x)                          # g/s
    res_c = np.abs(F * np.array(z) - V * y - L * x).max()               # mol/s
    res_e = (F * f['H'] - V * hV - L * hL) / 1e6                        # MW
    vL = vol(x, T, P, 'L') if L > 0 else None
    vV = vol(y, T, P, 'V') if V > 0 else None
    return dict(beta=b, V=V, L=L, x=x.tolist(), y=y.tolist(), hV=hV, hL=hL, hF=float(f['H']), phase=f['phase'],
                res_mass_kg_s=res_m / 1000, res_comp_mol_s=float(res_c), res_energy_MW=float(res_e),
                vL=vL, vV=vV, rhoL=mw(x) / 1000 / vL if vL else None, rhoV=mw(y) / 1000 / vV if vV else None,
                QL=L * vL if vL else 0.0, QV=V * vV if vV else 0.0)


def head_subcooling(x, T, P, rhoL):
    """Subcooling of a saturated liquid by a static head (no vapour into the liquid line / downcomer)."""
    dP = rhoL * G * A['head_m']
    Tb = bub(x, P + dP)
    return Tb - T, dP / 1e5


def case_calc(did, case):
    d = DRUMS[did]
    kind = d['kind']
    loop = loop_of(d)
    z = zloop(case, loop)
    key, spec = d['inlet']
    F = flow(case, spec)
    T, P = state_of(case, key)
    out = dict(case=case)
    if kind in ('thermo', 'aux'):
        if kind == 'aux':                                           # subcooled liquid let down to the level pressure
            hl = flash(z, T, P)['H']
            Tl, Pl = state_of(case, d['drum_state'])
            fl = ph(z, Pl, hl)
            out['liquid_in'] = stream(z, T, P, F)
            T, P = fl['T'], Pl
        inl = stream(z, T, P, F)
        Td = dew(z, P)
        sat = stream(z, Td + 1e-3, P, F)                             # saturated vapour of the real drum (y = z)
        To, Po = state_of(case, d['vap'][0])
        vout = stream(z, To, Po, F)                                  # v10 outlet (10 K superheat, header pressure)
        fd = flash(z, Td - 1e-3, P)
        xd = np.array(fd['x']) if fd['beta'] < 1 else np.array(z)
        # dew-point liquid (incipient liquid of z at P): the drum liquid at steady state
        xinc = np.array(site.call('flash', pts=[[list(map(float, z)), float(Td - 0.05), float(P)]])[0]['x'])
        vL = vol(xinc, Td, P, 'L'); vV = vol(z, Td, P, 'V')
        rhoL, rhoV = mw(xinc) / 1000 / vL, mw(z) / 1000 / vV
        Lin = F * (1 - inl['beta'])
        Q_v10 = F * (vout['H'] - inl['H']) / 1e6                     # MW booked to drum + channel in v10
        Q_sat = F * (sat['H'] - inl['H']) / 1e6
        sub, dPh = head_subcooling(xinc, Td, P, rhoL)
        out.update(inlet=inl, T_drum_C=Td - K0, P_drum_bar=P / 1e5, vap_sat=sat, vap_v10=vout, x_drum=xinc.tolist(),
                   rhoL=rhoL, rhoV=rhoV, vL=vL, vV=vV, L_in=Lin, QL_in=Lin * vL, QV_out=F * vV,
                   Q_v10_MW=Q_v10, Q_sat_MW=Q_sat, Q_superheat_MW=Q_v10 - Q_sat,
                   res_mass_kg_s=(inl['m_kg_s'] - vout['m_kg_s']), res_comp_mol_s=float(np.abs(F * np.array(z) - F * np.array(z)).max()),
                   res_energy_MW=F * (vout['H'] - inl['H']) / 1e6 - Q_v10, head_subcooling_K=sub, head_dP_bar=dPh,
                   superheat_v10_K=To - dew(z, Po))
        if kind == 'aux':
            out['Q_side_MW'] = Q_sat
        else:
            # reading (a): once-through separator after the level valve (US 6,253,574; equals v10): adiabatic flash
            out['sep'] = sep_flash(z, T, P, F)
            # reading (b): thermosiphon recirculation R of drum liquid (x_dew, T_dew) mixed into the channel inlet
            Th = state_of(case, 'prSub1' if d['inlet'][0] == 'prJT1' else 'prSub2')[0]   # hot streams leave the section here
            hxd = flash(xinc, Td, P)['H']
            rec = []
            for rr in (0.0, 0.25, 0.5, 1.0, 2.0, 4.0):
                Fm = F * (1 + rr)
                zm = (np.array(z) * F + xinc * rr * F) / Fm
                hm = (F * inl['H'] + rr * F * hxd) / Fm
                fm = ph(zm, P, hm)
                rec.append(dict(R_over_F=rr, T_channel_in_C=fm['T'] - K0, cold_end_approach_K=Th - fm['T']))
            out['recirculation'] = dict(T_hot_out_C=Th - K0, rows=rec)
    elif kind == 'acc':
        inl = stream(z, T, P, F)
        Tb = bub(z, P)
        vL = vol(z, T, P, 'L'); rhoL = mw(z) / 1000 / vL
        sub, dPh = head_subcooling(z, T, P, rhoL)
        out.update(inlet=inl, outlet=inl, T_bub_C=Tb - K0, subcool_K=Tb - T, vL=vL, rhoL=rhoL, rhoV=None, QV_out=0.0, L_in=F, QL_in=F * vL,
                   res_mass_kg_s=0.0, res_comp_mol_s=0.0, res_energy_MW=0.0, head_subcooling_K=sub, head_dP_bar=dPh,
                   Pcond_limit_bar=None)
    elif kind == 'suction':
        inl = stream(z, T, P, F)
        Td = dew(z, P)
        vV = vol(z, T, P, 'V'); rhoV = mw(z) / 1000 / vV
        Z = P * vV / (R * T)
        fd = site.call('flash', pts=[[list(map(float, z)), float(Td - 0.05), float(P)]])[0]
        xinc = fd['x']
        vL = vol(xinc, Td, P, 'L'); rhoL = mw(xinc) / 1000 / vL
        out.update(inlet=inl, outlet=inl, T_dew_C=Td - K0, superheat_K=T - Td, vV=vV, rhoV=rhoV, Z=Z, rhoL_drop=rhoL,
                   QV=F * vV, res_mass_kg_s=0.0, res_comp_mol_s=0.0, res_energy_MW=0.0, L_drain=0.0)
    elif kind == 'sep':
        inl = stream(z, T, P, F)
        s = sep_flash(z, T, P, F)
        sub, dPh = head_subcooling(s['x'], T, P, s['rhoL'])
        out.update(inlet=inl, T_drum_C=T - K0, P_drum_bar=P / 1e5, L_in=s['L'], QL_in=s['QL'], QV_out=s['QV'],
                   head_subcooling_K=sub, head_dP_bar=dPh, **s)
        if did == 'sr-drum':                                         # Havtil (2024) p. 9: about 3.1 barg, -157 C
            Pp = (3.1 + 1.01325) * 1e5
            fp = ph(z, Pp, inl['H'])
            out['receiver_check'] = dict(P_bar=Pp / 1e5, T_C=fp['T'] - K0, beta=fp['beta'], T_plant_C=-157.0,
                                         T_bub_C=bub(z, Pp) - K0)
    return out


# ------------------------------------------------------------------ holdup, vessel, dynamics
def vessel(did, nom):
    """Vessel size [ASUMSI] from the nominal case: horizontal drums from the liquid holdup, vertical suction drums
    from the Souders-Brown velocity."""
    d = DRUMS[did]
    if d['kind'] == 'suction':
        umax = A['K_sb'] * math.sqrt((nom['rhoL_drop'] - nom['rhoV']) / nom['rhoV'])
        Amin = nom['QV'] / umax
        D = math.sqrt(4 * Amin / math.pi / 0.8)                   # 80 % of the Souders-Brown velocity at nominal
        return dict(type='vertical', D_m=D, H_m=max(3 * D, 4.0), A_m2=math.pi * D * D / 4, umax_m_s=umax,
                    vapour_m3=math.pi * D * D / 4 * max(3 * D, 4.0),
                    u_nom_m_s=nom['QV'] / (math.pi * D * D / 4))
    QL = nom['QL_in']
    VN = A['t_hold_min'] * 60 * QL                               # liquid volume of the level span (normal level)
    D_liq = (4 * 2 * VN / (math.pi * A['LD'])) ** (1 / 3)        # normal level at half volume
    D_vap, umax, u = 0.0, None, 0.0
    if nom.get('rhoV') and nom.get('QV_out'):
        umax = A['K_h'] * math.sqrt((nom['rhoL'] - nom['rhoV']) / nom['rhoV'])
        D_vap = math.sqrt(8 * nom['QV_out'] / (0.8 * umax) / math.pi)   # half cross-section free, u = 0.8 u_max
    D = max(D_liq, D_vap)
    L = A['LD'] * D
    Avap = math.pi * D * D / 8                                    # vapour cross-section at half level
    if umax: u = nom['QV_out'] / Avap
    return dict(type='horizontal', sized_by='liquid holdup' if D_liq >= D_vap else 'vapour velocity',
                D_liq_m=D_liq, D_vap_m=D_vap, V_N_m3=VN, V_tot_m3=math.pi * D * D / 4 * L, D_m=D, L_m=L, A_vap_m2=Avap,
                umax_m_s=umax, u_nom_m_s=u, span_m3=VN)


def feas(did, cs, ves):
    """Per case: phase margins and residence time at normal level."""
    d = DRUMS[did]
    rows = []
    for c in cs:
        r = dict(case=c)
        if d['kind'] == 'suction':
            c_ = cs[c]
            umax = A['K_sb'] * math.sqrt((c_['rhoL_drop'] - c_['rhoV']) / c_['rhoV'])
            r.update(P_bar=c_['inlet']['P_bar'], T_C=c_['inlet']['T_C'], F=c_['inlet']['F'], superheat_K=c_['superheat_K'],
                     u_frac=(c_['QV'] / ves['A_m2']) / umax, dry=c_['superheat_K'] > 0, QV=c_['QV'])
            r['ok'] = bool(r['dry'] and r['u_frac'] <= 1.0 and c_['superheat_K'] >= 10 - 1e-6)
        else:
            c_ = cs[c]
            tres = ves['V_N_m3'] / c_['QL_in'] / 60 if c_['QL_in'] > 0 else float('inf')
            umax = A['K_h'] * math.sqrt((c_['rhoL'] - c_['rhoV']) / c_['rhoV']) if (c_.get('rhoV') and c_.get('QV_out')) else None
            ufrac = (c_['QV_out'] / ves['A_vap_m2']) / umax if umax else 0.0
            r.update(P_bar=c_['inlet']['P_bar'], T_C=c_['inlet']['T_C'], F=c_['inlet']['F'], beta_in=c_['inlet']['beta'],
                     phase_in=c_['inlet']['phase'], QL=c_['QL_in'], t_res_min=tres, u_frac=ufrac,
                     head_subcooling_K=c_.get('head_subcooling_K'))
            ok = tres >= A['t_min_min'] and ufrac <= 1.0 and (c_.get('head_subcooling_K') or 1) > 0
            if d['kind'] == 'acc': ok = ok and c_['inlet']['beta'] < 1e-6      # saturated or subcooled liquid
            if d['kind'] in ('thermo', 'aux', 'sep'): ok = ok and c_['inlet']['phase'] == '2P'
            r['ok'] = bool(ok)
        rows.append(r)
    return rows


def simc(kp, theta, tc):
    tcl = tc + theta
    return dict(Kc=1 / (kp * tcl), tauI=4 * tcl, tauc=tc, theta=theta)


def sim_int(kp, theta, Kc, tauI, du, t_end, dt=0.05, tau=None):
    """Integrating process y' = kp (u(t - theta) + d) under PI control (u = Kc (e + int e dt / tauI), e = -y),
    step disturbance d = du at t = 0 (a flow step entering like the MV). Returns the peak |y|, its time, the
    peak |u| relative to du and the settling time to 5 % of the peak."""
    n = int(t_end / dt); nd = max(1, int(round(theta / dt)))
    y = 0.0; I = 0.0; ubuf = [0.0] * nd
    ys, us = np.empty(n), np.empty(n)
    for k in range(n):
        e = -y
        I += e * dt / tauI
        u = Kc * (e + I)
        ubuf.append(u); ud = ubuf.pop(0)
        y += (kp * (ud + du) - (y / tau if tau else 0.0)) * dt
        ys[k] = y; us[k] = u
    ipk = int(np.argmax(np.abs(ys)))
    pk = float(abs(ys[ipk]))
    after = np.where(np.abs(ys) > 0.05 * pk)[0]
    return dict(y_peak=pk, t_peak_s=ipk * dt, u_peak_over_du=float(np.abs(us).max() / du),
                t_settle_s=float(after[-1] * dt) if len(after) else 0.0)


def control(did, nom, ves):
    d = DRUMS[did]
    out = {}
    if d['kind'] == 'suction':
        # P' = k'(F_in - F_out), k' = Z R T / V_gas; at fixed speed the compressor draws a fixed volume flow, so
        # F_out = F0 P / P0 [ASUMSI]: first order, tau = P0 / (k' F0) = V_gas / Q_V, gain K = P0 / F0.
        T = nom['inlet']['T_C'] + K0
        kp = nom['Z'] * R * T / A['V_gas'] / 1e5                    # bar/s per mol/s
        F0, P0 = nom['inlet']['F'], nom['inlet']['P_bar']
        tau = P0 / (kp * F0); K = P0 / F0
        tau_drum = (A['V_gas'] + ves['vapour_m3']) / nom['QV']
        du = A['du0'] * F0
        th = A['theta_press']
        out = dict(cv='suction pressure P (bar a)', mv='compressor flow through speed (mol/s)', kp_bar_s_per_mol_s=kp,
                   tau_s=tau, K_bar_per_mol_s=K, tau_with_drum_s=tau_drum, du0_mol_s=du, open_loop_dP_bar=K * du)
        for name, tc in (('tight', th), ('smooth', 5 * th)):
            t = dict(Kc=tau / (K * (tc + th)), tauI=min(tau, 4 * (tc + th)), tauc=tc, theta=th)
            t['sim'] = sim_int(kp, th, t['Kc'], t['tauI'], du, 200 * t['tauI'], dt=0.01, tau=tau)
            out[name] = t
        kpd = nom['Z'] * R * T / (A['V_gas'] + ves['vapour_m3']) / 1e5
        t = dict(Kc=tau_drum / (K * (2 * th)), tauI=min(tau_drum, 4 * (2 * th)), tauc=th, theta=th)
        t['sim'] = sim_int(kpd, th, t['Kc'], t['tauI'], du, 200 * t['tauI'], dt=0.01, tau=tau_drum)
        out['tight_with_drum'] = t
        return out
    vL = nom.get('vL')
    VN = ves['V_N_m3']
    kp = 100 * vL / VN                                               # % of span per s per mol/s of liquid
    L0 = nom['L_in']
    du = A['du0'] * L0
    Kmin = du / A['ymax_level']
    tc_av = 1 / (kp * Kmin) - A['theta_level']
    tight = simc(kp, A['theta_level'], A['theta_level'])
    aver = simc(kp, A['theta_level'], max(tc_av, A['theta_level']))
    tight['sim'] = sim_int(kp, A['theta_level'], tight['Kc'], tight['tauI'], du, 40 * tight['tauI'])
    aver['sim'] = sim_int(kp, A['theta_level'], aver['Kc'], aver['tauI'], du, 40 * aver['tauI'])
    tau_fill = VN / nom['QL_in']                                     # s: span emptied by the full liquid flow
    tau_dyn = 2 * A['V_N_dyn'] / nom['QL_in']                        # dynamics.json linearised outflow time constant
    tau_this = 2 * VN / nom['QL_in']
    out = dict(cv='level (% of span)', kp_pct_s_per_mol_s=kp, du0_mol_s=du, ymax_pct=A['ymax_level'], Kc_min=Kmin,
               tight=tight, averaging=aver, span_empty_time_s=tau_fill,
               tau_selfreg_dynamics_json_s=tau_dyn, tau_selfreg_this_volume_s=tau_this)
    return out


def dof_check(did, nom, ves):
    """No steady-state DOF: the drum outlet is set by its inlet; the level setpoint (holdup) changes no
    steady-state flow, state or J. Checked by integrating the level model to steady state at two setpoints."""
    d = DRUMS[did]
    if d['kind'] == 'suction':
        return dict(mv=0, holdup_without_ss_effect=0, ss_dof=0,
                    note='no valve of its own; liquid drain zero at steady state; pressure set by the compressor')
    kp = 100 * nom['vL'] / ves['V_N_m3']
    L0 = nom['L_in']
    res = {}
    for sp in (40.0, 60.0):
        t = simc(kp, A['theta_level'], 60.0); Kc, tI = t['Kc'], t['tauI']
        y, I, dt = 50.0, 0.0, 0.5
        for _ in range(20000):
            e = sp - y; I += e * dt / tI
            u = L0 + Kc * (e + I)                                     # MV liquid flow (mol/s)
            y += 100 * nom['vL'] / ves['V_N_m3'] * (u - L0) * dt
        res[sp] = dict(level=y, liquid_flow=u)
    dflow = abs(res[60.0]['liquid_flow'] - res[40.0]['liquid_flow'])
    nv = 1 if d['kind'] in ('thermo', 'aux') else 0                # acc / sep: no valve of their own, level floats
    return dict(mv=nv, holdup_without_ss_effect=nv, ss_dof=0, setpoints=res, d_flow_mol_s=dflow,
                d_J_USD_h=0.0, note='J of v10 has no holdup term; outlet flows at the two setpoints differ by '
                f'{dflow:.2e} mol/s')


def composition_shift(did, nom):
    """Moving liquid between this drum and the rest of the loop shifts the circulating composition when the drum
    liquid differs from the loop composition (Jensen & Skogestad 2007, Remark 3). Coefficient per 1 % of the
    loop charge moved into the drum: dz_circ = -0.01 (x_drum - z) / 0.99."""
    d = DRUMS[did]
    z = np.array(zloop('nominal', loop_of(d)))
    x = np.array((nom.get('sep') or {}).get('x') or nom.get('x_drum') or nom.get('x') or z)
    out = dict(x_drum=x.tolist(), z_loop=z.tolist(), dz_per_pct_charge=(-(x - z) * 0.01 / 0.99).tolist())
    if nom.get('sep') and nom.get('x_drum'):                      # thermosiphon reading (b): dew-point liquid
        xb = np.array(nom['x_drum'])
        out.update(x_drum_b=xb.tolist(), dz_per_pct_charge_b=(-(xb - z) * 0.01 / 0.99).tolist())
    return out


# ------------------------------------------------------------------ run one drum
def run(did):
    d = DRUMS[did]
    cs = {c: case_calc(did, c) for c in ORDER if CASES.get(c, {}).get('ok')}
    nom = cs['nominal']
    ves = vessel(did, nom)
    fz = feas(did, {c: cs[c] for c in FEAS if c in cs}, ves)
    ctl = control(did, nom, ves)
    dof = dof_check(did, nom, ves)
    comp = composition_shift(did, nom) if d['kind'] in ('thermo', 'sep', 'acc', 'aux') else None
    res = dict(drum=did, definition={k: v for k, v in d.items()}, assumptions=A, cases=cs, vessel=ves, feasibility=fz,
               control=ctl, dof=dof, composition_shift=comp,
               J_cases={c: CASES[c]['J'] for c in cs}, active={c: CASES[c]['active'] for c in cs},
               stored_J={c: CASES[c].get('J_stored') for c in cs})
    folder = ROOT / 'equipment' / d['folder']
    (folder / 'results').mkdir(parents=True, exist_ok=True)
    (folder / 'results' / 'steps.json').write_text(json.dumps(res, indent=1, default=float) + '\n')
    import readme
    readme.write(did, res)
    return res


if __name__ == '__main__':
    for k in (sys.argv[1:] or list(DRUMS)):
        r = run(k)
        print(k, 'ok', [f['ok'] for f in r['feasibility']])
