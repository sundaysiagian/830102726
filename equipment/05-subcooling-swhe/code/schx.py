"""Subcooling SWHE NG3 (equipment 5, SCHX): multistream model, steps 1-3.

Structure (optim/mfc/mfc.py SECTIONS: ('SCHX', 3, ['ng', 'sr'], 'sr')):
  hot  NG (liquid from NG2) and SR (high pressure, partly condensed in NG2)
  cold SR, after the liquid turbine X1, evaporating at the SR low pressure; it leaves at the warm end
       to the subcooling compressor (two stages SR1, SR2 with sea-water coolers CW3A, CW3B).
  Heiersted (2002): "The sub-cooling cycle is compressed in compressor C3, cooled in sea water coolers
  CW3A and CW3B, further cooled in heat exchangers E1A, E1B, E2 and E3, expanded in liquid turbine X1
  and used as refrigerant in subcooler E3."

Basis (one chain with equipment 2 and 4):
  flows        NG 613 706 kg/h, SR 463 642 kg/h (Jensen 2003 Table E.5, continuing past NG1B)
  inlet T      -78.60 C: the NG2 outlet at equipment 4's design point; -71.05 C at its optimum
               is a disturbance case here
  compositions Jensen (2003) Table E.1 (wt% -> mol%)
  pressures    NG 62 bar, SR 38 bar at the precooler inlet (Jensen 2003); inside NG3 inlet - 1.75 bar
               [B1, extended: three full 0.5 bar drops through NG1A, NG1B, NG2 plus half of NG3's]
  LNG outlet   -155 C (Mosbergvik 2007, OGJ: "Subcooling to -155 C"; J&S 2006 active constraint)

Assumptions:
  [B2] NG and SR leave NG3 at one temperature (section structure of the MFC model)
  [B3] one UA on the composite curves, N equal-duty segments, counter-current
  [B4] the cold SR enters after an isenthalpic expansion of the hot SR outlet. X1 is a liquid turbine,
       which removes work and gives a colder inlet; the isenthalpic case is the conservative one.
  [B5] SR compressor: P_low -> Pm, intercooled to 12 C (CW3A, 0.5 bar), Pm -> 38.5 bar (38 bar + CW3B
       drop); Pm at equal pressure ratios; adiabatic 75 % (Jensen 2003, as equipment 2 and 4)
"""
import os, sys
import numpy as np
_here = os.path.dirname(os.path.abspath(__file__))
for _p in (_here, os.path.join(_here, '..', '..', '01-seawater-cooler', 'code'),
           os.path.join(_here, '..', '..', '04-liquefaction-swhe', 'code')):
    sys.path.insert(0, _p)
import eos
import lchx
from lchx import K, pr, MW, wt2mol, flash, compress

Z = {'NG': wt2mol([3, 90, 5, 2]), 'SR': wt2mol([10, 50, 40, 0])}
DP = 0.5e5
P_HOT = {'NG': 62e5 - 3.5 * DP, 'SR': 38e5 - 3.5 * DP}       # [B1]
KGH = {'NG': 613706, 'SR': 463642}                           # Table E.5
HOT = ('NG', 'SR')
T_IN = -78.60                                                # C, NG2 outlet at equipment 4's design
T_LNG = -155.0                                               # C, product
SH_MIN = 10.0                                                # K, J&S 2006
P_LOW_MIN = 2.0e5                                            # J&S 2006
V_SUCT = 42.0                                                # m3/s, subcooling compressor inlet (Brighenti 2007)
P_DIS = 38e5 + DP                                            # [B5]
T_IC = 12.0                                                  # C, intercooler outlet [B5]
ETA = lchx.ETA                                               # 0.75
W_DRIVER = 65e6                                              # W, subcooling driver (Brighenti 2007)

TG = np.arange(100.0, 270.0 + 1e-9, 0.1)                     # K


def table(z, P):
    hs = np.empty_like(TG); bs = np.empty_like(TG); K0 = None
    for i in range(len(TG) - 1, -1, -1):
        b, h, Kv = flash(z, TG[i], P, K0)
        hs[i], bs[i] = h / (z @ MW / 1000), b
        K0 = Kv if 0 < b < 1 else None
    return hs, bs


HOT_T = {s: table(Z[s], P_HOT[s]) for s in HOT}
_COLD, _DEW = {}, {}


P_KEY = 100.0                                                # Pa: cold tables at the pressure itself, cached to 100 Pa


def cold(P):
    k = int(round(P / P_KEY))
    if k not in _COLD:
        _COLD[k] = table(Z['SR'], k * P_KEY)
    return _COLD[k]


def dew_T(P):
    k = int(round(P / P_KEY))
    if k not in _DEW:
        lo, hi = 90.0, 300.0
        for _ in range(48):
            m = 0.5 * (lo + hi)
            lo, hi = (lo, m) if flash(Z['SR'], m, k * P_KEY)[0] >= 1 - 1e-12 else (m, hi)
        _DEW[k] = 0.5 * (lo + hi)
    return _DEW[k]


def h_hot(s, T):
    return np.interp(T, TG, HOT_T[s][0])


def evaluate(P_low, m_sr, T_out, T_in=T_IN, scale=1.0, N=400):
    """Composite curves for a given SR low pressure, SR mass flow (kg/s) and common hot outlet (C).
    The cold SR enters at h_hot(SR, T_out) [B4] and leaves where the energy balance puts it."""
    Ti, To = T_in + K, T_out + K
    m = {'NG': KGH['NG'] / 3600 * scale, 'SR': m_sr}
    Q = sum(m[s] * (h_hot(s, Ti) - h_hot(s, To)) for s in HOT)
    hc, bc = cold(P_low)
    hci = h_hot('SR', To)
    hco = hci + Q / m_sr
    if hco > hc[-1] or hci < hc[0]:
        return None
    tci, tco = np.interp(hci, hc, TG), np.interp(hco, hc, TG)
    Tg = np.linspace(To, Ti, 4001)
    Hh = sum(m[s] * np.interp(Tg, TG, HOT_T[s][0]) for s in HOT)
    q = np.linspace(0, Q, N + 1)
    Th = np.interp(Hh[-1] - q, Hh, Tg)
    Tc = np.interp(hco - q / m_sr, hc, TG)
    dT = Th - Tc
    out = dict(P_low=P_low, m_sr=m_sr, Q=Q, Tout=T_out, Tin=T_in, tci=tci - K, tco=tco - K,
               SH=tco - dew_T(P_low), dT=dT, q=q, Th=Th, Tc=Tc, beta_in=float(np.interp(hci, hc, bc)))
    if np.any(dT <= 0):
        return dict(out, feasible=False)
    a, b = dT[:-1], dT[1:]
    lm = np.where(np.abs(a - b) < 1e-9, a, (a - b) / np.log(a / b))
    k = int(np.argmin(dT))
    # q runs from the warm end (q = 0: hot inlet, cold outlet) to the cold end (q = Q)
    return dict(out, feasible=True, UA=float(np.sum((Q / N) / lm)), pinch=float(dT[k]), pinch_at=float(q[k] / Q),
                dTw=float(dT[0]), dTc=float(dT[-1]))


def suction_density(P_low, tco_C):
    st = pr.state(Z['SR'], tco_C + K, P_low, 'V')
    return P_low * (Z['SR'] @ MW / 1000.0) / (st['Z'] * eos.R * (tco_C + K))


def sr_power(d, Pm=None, eta=ETA):
    """Two-stage intercooled SR compressor [B5]. Returns W and details."""
    z = Z['SR']; M = z @ MW / 1000; n = d['m_sr'] / M
    P1 = d['P_low']
    Pm = np.sqrt(P1 * P_DIS) if Pm is None else Pm
    w1, T2 = compress(z, d['tco'] + K, P1, Pm, eta)
    w2, T3 = compress(z, T_IC + K, Pm - DP, P_DIS, eta)
    return n * (w1 + w2), dict(Pm=Pm, W1=n * w1, W2=n * w2, T_dis1=T2 - K, T_dis2=T3 - K)


def flow_for_superheat(P_low, sh=SH_MIN, T_out=T_LNG):
    """SR flow (kg/s) at which the cold SR leaves with superheat sh, for a given hot outlet."""
    lo, hi = 20.0, 900.0
    for _ in range(50):
        m = 0.5 * (lo + hi)
        d = evaluate(P_low, m, T_out)
        lo, hi = (m, hi) if (d is None or d['SH'] > sh) else (lo, m)     # None: outlet beyond the grid
    return 0.5 * (lo + hi)


def design_closure(V=V_SUCT, P_lo=1.5e5, P_hi=3.8e5):
    """Nominal basis: P_low at which the SR flow that leaves NG3 with 10 K superheat (J&S 2006; Heiersted
    2002 "slightly superheated") fills the compressor's 42 m3/s (Brighenti 2007). Volume flow falls with P_low."""
    def vol(P):
        m = flow_for_superheat(P)
        d = evaluate(P, m, T_LNG)
        return m / suction_density(P, d['tco']), d
    for _ in range(40):
        P = 0.5 * (P_lo + P_hi)
        v, _ = vol(P)
        P_lo, P_hi = (P, P_hi) if v > V else (P_lo, P)
    return vol(0.5 * (P_lo + P_hi))[1]


def design_on_flow(m_sr, P_low):
    """Cross-check: hot outlet at -155 C with a given SR flow; returns where the cold SR would leave."""
    return evaluate(P_low, m_sr, T_LNG)


def operate(P_low, m_sr, UA, T_in=T_IN, scale=1.0, N=200):
    """Operation mode: UA fixed, the common hot outlet follows from the two MVs (P_low, SR flow)."""
    lo, hi = -175.0, T_in - 0.5
    best = None
    for _ in range(50):
        m = 0.5 * (lo + hi)
        d = evaluate(P_low, m_sr, m, T_in=T_in, scale=scale, N=N)
        if d is None or not d['feasible'] or d['UA'] > UA:
            lo = m
        else:
            hi = m; best = d
    return best


if __name__ == '__main__':
    import json
    for s in HOT:
        print(f"{s}: mol% N2/C1/C2/C3 = {np.round(100*Z[s], 2)}, M = {Z[s] @ MW:.2f} g/mol, P in NG3 {P_HOT[s]/1e5:.2f} bar")
    print(f"SR dew point at 2.0 bar: {dew_T(2e5)-K:.2f} C")
    out = {}
    nom = design_closure()
    cases = (('NOMINAL: 10 K superheat fills the compressor (42 m3/s)', nom),
             ('J&S 2.0 bar with 10 K superheat', evaluate(2e5, flow_for_superheat(2e5), T_LNG)),
             ('CROSS-CHECK: Table E.5 SR flow at the nominal P_low', design_on_flow(KGH['SR'] / 3600, nom['P_low'])))
    for name, d in cases:
        rho = suction_density(d['P_low'], d['tco'])
        print(f"\n--- {name} ---")
        print(f"  SR flow {d['m_sr']*3.6:.0f} t/h ({d['m_sr']*3.6/(KGH['SR']/1000):.2f} x Table E.5), P_low {d['P_low']/1e5:.3f} bar, "
              f"suction volume {d['m_sr']/rho:.1f} m3/s (compressor 42)")
        print(f"  duty {d['Q']/1e6:.2f} MW; cold SR in {d['tci']:.2f} C (vapour {d['beta_in']:.3f}), out {d['tco']:.2f} C, superheat {d['SH']:.2f} K")
        if not d['feasible']:
            print(f"  NOT FEASIBLE: cold SR leaves at {d['tco']:.2f} C, the hot side enters at {T_IN:.2f} C")
            out[name] = dict(m_sr=d['m_sr'], P_low=d['P_low'], tco=d['tco'], feasible=False); continue
        W, info = sr_power(d)
        print(f"  UA {d['UA']/1e6:.3f} MW/K, pinch {d['pinch']:.2f} K at {100*d['pinch_at']:.0f} % of the duty from the warm end (warm {d['dTw']:.2f} / cold {d['dTc']:.2f} K)")
        print(f"  compressor {W/1e6:.2f} MW (SR1 {info['W1']/1e6:.2f} + SR2 {info['W2']/1e6:.2f}), Pm {info['Pm']/1e5:.2f} bar, "
              f"discharge {info['T_dis1']:.1f} / {info['T_dis2']:.1f} C; driver 65 MWe")
        dd = {s_: (KGH[s_] / 3600 if s_ == 'NG' else d['m_sr']) * (h_hot(s_, T_IN + K) - h_hot(s_, T_LNG + K)) / 1e6 for s_ in HOT}
        print(f"  duty split NG {dd['NG']:.2f} MW, SR {dd['SR']:.2f} MW")
        out[name] = {k: float(v) for k, v in d.items() if np.ndim(v) == 0 and not isinstance(v, (bool, np.bool_))}
        out[name].update(W=W / 1e6, **{k: float(v) for k, v in info.items()}, V_suct=float(d['m_sr'] / rho),
                         Q_NG=dd['NG'], Q_SR=dd['SR'], feasible=True)
    json.dump(out, open(os.path.join(_here, '..', 'results', 'schx_steps1_3.json'), 'w'), indent=1)
