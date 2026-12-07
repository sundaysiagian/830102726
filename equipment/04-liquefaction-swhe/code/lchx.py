"""Liquefaction SWHE NG2 (equipment 4, LCHX): multistream model, steps 1-3.

Structure (optim/mfc/mfc.py SECTIONS, validated against Jensen & Skogestad 2006):
  LCHX hot streams: NG, LR (high pressure, liquid), SR (high pressure)
  LCHX cold stream: LR evaporating at the liquefaction cycle's low pressure
  PR has already left the hot side after NG1B; SR continues into NG3 (SCHX).

Basis. Jensen (2003) Table E.5 stops at NG1B: there is NO plant stream table for NG2.
  flows        Table E.5, the same three streams continuing past NG1B
               NG 613 706, LR 434 260, SR 463 642 kg/h
  inlet T      -53 C, the NG1B outlet of Table E.5 (chains to the precooler document)
  compositions Table E.1 (wt%) -> mol%, the same as the precooler document
  LR pressures section 3.1 text: LR about 20 bar high side; low side is the MV of this unit
  outlet T     NOT sourced. Jensen & Skogestad (2006) give 196.1 K as an optimisation
               result, our MFC model 197.3 K. Here it is COMPUTED (see below).

What closes the model. LR is a closed cycle: the LR cooled on the hot side is the same
LR that evaporates on the cold side, so the evaporating flow must equal the circulating
flow (434 260 kg/h). That fixes the common hot outlet temperature instead of assuming it.

Assumptions (flagged in the PDF):
  [B1] Each hot stream at constant pressure = inlet - 1.25 bar (two full 0.5 bar drops
       through NG1A/NG1B plus half of its own, Jensen & Skogestad 2006).
  [B2] All hot streams leave LCHX at the same temperature (the section structure of the
       MFC model; Table E.5 shows this for NG1A/NG1B).
  [B3] One UA on the composite curves (counter-current, N equal-duty segments).
  [B4] The cold LR enters after an isenthalpic valve from the hot LR outlet state, and
       leaves 10 K superheated (Jensen & Skogestad 2006 superheat constraint, active in
       our MFC model). No plant value exists for either.
"""
import os, sys
import numpy as np
_here = os.path.dirname(os.path.abspath(__file__))
for _p in (_here, os.path.join(_here, '..', '..', '01-seawater-cooler', 'code')):
    sys.path.insert(0, _p)
import eos
from eos import Cubic

K = 273.15
pr = Cubic('PR')
MW = eos.MW                                          # g/mol, order N2, C1, C2, C3


def wt2mol(w):
    n = np.array(w, float) / MW
    return n / n.sum()


# Table E.1 (wt%) -> mol%, same conversion as the precooler document
Z = {'NG': wt2mol([3, 90, 5, 2]), 'LR': wt2mol([0, 5, 90, 5]), 'SR': wt2mol([10, 50, 40, 0])}
P_IN = {'NG': 62e5, 'LR': 20e5, 'SR': 38e5}          # pressures at the precooler inlet
DP = 0.5e5
P_HOT = {s: P_IN[s] - 2.5 * DP for s in P_IN}        # [B1] mean pressure inside LCHX
KGH = {'NG': 613706, 'LR': 434260, 'SR': 463642}     # Table E.5, continuing past NG1B
T_IN = -53.0                                         # C, Table E.5 NG1B outlet
HOT = ('NG', 'LR', 'SR')
SH_OUT = 10.0                                        # K superheat at the compressor suction [B4]
P_LOW0 = 2.35e5                                      # nominal LR low pressure (our MFC model)
P_DIS_LR = 20e5 + DP                                 # LR discharge: 20 bar + the SW cooler drop
ETA = 0.90

TG = np.arange(180.0, 245.0 + 1e-9, 0.05)            # K, covers hot and cold sides


def wilson(T, P):
    return eos.Pc / P * np.exp(5.373 * (1 + eos.w) * (1 - eos.Tc / T))


def flash(z, T, P, K0=None, it=300, tol=1e-9):
    """PT flash, successive substitution, warm start from K0. Returns (vapour fraction, h J/mol, K)."""
    z = np.asarray(z, float); nz = z > 0
    Kv = wilson(T, P) if K0 is None else K0.copy()
    for _ in range(it):
        Kv = np.where(nz, Kv, 1.0)
        if np.sum(z * (Kv - 1)) <= 0:
            return 0.0, pr.h(z, T, P, 'L'), Kv
        if np.sum(z * (Kv - 1) / Kv) >= 0:
            return 1.0, pr.h(z, T, P, 'V'), Kv
        lo, hi = 0.0, 1.0
        for _ in range(60):
            b = (lo + hi) / 2
            lo, hi = (b, hi) if np.sum(z * (Kv - 1) / (1 + b * (Kv - 1))) > 0 else (lo, b)
        x = z / (1 + b * (Kv - 1)); y = Kv * x; x /= x.sum(); y /= y.sum()
        Kn = np.where(nz, np.exp(pr.state(x, T, P, 'L')['lnphi'] - pr.state(y, T, P, 'V')['lnphi']), 1.0)
        done = np.max(np.abs(np.log(Kn[nz]) - np.log(Kv[nz]))) < tol
        Kv = Kn
        if done:
            break
    return b, b * pr.h(y, T, P, 'V') + (1 - b) * pr.h(x, T, P, 'L'), Kv


def table(z, P, Tg=None):
    """Mass enthalpy (J/kg) and vapour fraction on a T grid at fixed P."""
    Tg = TG if Tg is None else Tg
    hs = np.empty_like(Tg); bs = np.empty_like(Tg); K0 = None
    for i in range(len(Tg) - 1, -1, -1):
        b, h, Kv = flash(z, Tg[i], P, K0)
        hs[i], bs[i] = h / (z @ MW / 1000), b
        K0 = Kv if 0 < b < 1 else None
    return hs, bs


_COLD = {}
P_STEP = 0.05e5


def _cold_raw(Pg):
    key = int(round(Pg / 1e3))
    if key not in _COLD:
        _COLD[key] = table(Z['LR'], key * 1e3)
    return _COLD[key]


def cold_table(Pc):
    """LR mass enthalpy and vapour fraction on TG at Pc (interpolated on a 0.05 bar grid)."""
    lo = np.floor(Pc / P_STEP + 1e-9) * P_STEP
    w = (Pc - lo) / P_STEP
    h0, b0 = _cold_raw(lo)
    if w < 1e-9:
        return h0, b0
    h1, b1 = _cold_raw(lo + P_STEP)
    return (1 - w) * h0 + w * h1, (1 - w) * b0 + w * b1


def dew_T(Pc):
    hb = cold_table(Pc)[1]
    i = int(np.argmax(hb >= 1.0 - 1e-9))
    return TG[i]


def bubble_T(Pc):
    hb = cold_table(Pc)[1]
    i = int(np.argmax(hb > 1e-9))
    return TG[i]


class LCHX:
    """NG2: hot NG + LR + SR, cold LR evaporating at P_low."""

    def __init__(self, P_low=P_LOW0):
        self.hot = {s: table(Z[s], P_HOT[s]) for s in HOT}
        self.P_low = P_low

    @property
    def cold(self):
        return cold_table(self.P_low)

    def m(self, s, scale=1.0):
        return KGH[s] / 3600 * scale                 # kg/s

    def H_hot(self, T, scale=1.0):
        return sum(self.m(s, scale) * np.interp(T, TG, self.hot[s][0]) for s in HOT)

    def cold_in_h(self, Tout):
        """Mass enthalpy of the cold LR after the isenthalpic valve [B4] (J/kg)."""
        return np.interp(Tout, TG, self.hot['LR'][0])

    def design(self, Tout, N=400, scale=1.0, T_in=T_IN):
        """Composite curves at a given common hot outlet temperature (C)."""
        Tin, Tout = T_in + K, Tout + K
        Q = self.H_hot(Tin, scale) - self.H_hot(Tout, scale)
        hc, bc = self.cold
        hci = self.cold_in_h(Tout)                                   # isenthalpic valve
        tco = dew_T(self.P_low) + SH_OUT
        hco = np.interp(tco, TG, hc)
        mc = Q / (hco - hci)                                         # kg/s LR evaporating
        tci = np.interp(hci, hc, TG)
        Th_grid = np.linspace(Tout, Tin, 4001)
        Hh = sum(self.m(s, scale) * np.interp(Th_grid, TG, self.hot[s][0]) for s in HOT)
        q = np.linspace(0, Q, N + 1)
        Th = np.interp(self.H_hot(Tin, scale) - q, Hh, Th_grid)
        Tc = np.interp(hco - q / mc, hc, TG)
        dT = Th - Tc
        out = dict(Q=Q, mc=mc, q=q, Th=Th, Tc=Tc, dT=dT, Tin=Tin, Tout=Tout, tci=tci, tco=tco,
                   beta_in=float(np.interp(hci, hc, bc)))
        if np.any(dT <= 0):
            return dict(out, feasible=False)
        a, b = dT[:-1], dT[1:]
        lm = np.where(np.abs(a - b) < 1e-9, a, (a - b) / np.log(a / b))
        k = int(np.argmin(dT))
        return dict(out, feasible=True, UA=np.sum((Q / N) / lm), pinch=dT[k], pinch_at=q[k] / Q)

    def close_cycle(self, N=400, scale=1.0, T_in=T_IN, lo=-95.0, hi=-55.0):
        """Common hot outlet temperature (C) at which the LR evaporating flow equals the
        circulating flow of Table E.5. This is what replaces the missing outlet datum."""
        target = self.m('LR', scale)
        for _ in range(60):
            m = (lo + hi) / 2
            d = self.design(m, N=N, scale=scale, T_in=T_in)
            lo, hi = (m, hi) if d['mc'] > target else (lo, m)
        return (lo + hi) / 2

    def stream_duties(self, Tout, T_in=T_IN):
        d = {}
        for s in HOT:
            hi_, ho = np.interp(T_in + K, TG, self.hot[s][0]), np.interp(Tout + K, TG, self.hot[s][0])
            bi, bo = np.interp(T_in + K, TG, self.hot[s][1]), np.interp(Tout + K, TG, self.hot[s][1])
            d[s] = (self.m(s) * (hi_ - ho), bi, bo)
        return d


# --- liquefaction compressor (isentropic, 90 %, Jensen & Skogestad 2006) ---------------

def s_mol(z, T, P):
    st = pr.state(z, T, P, 'V')
    am, dam, bm, _ = pr.mix(z, T)
    B = bm * P / (eos.R * T)
    L = np.log((st['Z'] + pr.d1 * B) / (st['Z'] + pr.d2 * B)) / (pr.d1 - pr.d2)
    sdep = eos.R * np.log(st['Z'] - B) + dam / bm * L
    c = z @ eos.CP0
    sig = eos.R * (c[0] * np.log(T) + c[1] * T + c[2] * T**2 / 2 + c[3] * T**3 / 3
                   + c[4] * T**4 / 4) - eos.R * np.log(P / 1e5)
    return sig + sdep


def compress(z, T1, P1, P2, eta=ETA):
    h1, s1 = pr.h(z, T1, P1, 'V'), s_mol(z, T1, P1)
    lo, hi = T1, T1 + 300
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if s_mol(z, m, P2) < s1 else (lo, m)
    w = (pr.h(z, (lo + hi) / 2, P2, 'V') - h1) / eta
    h2 = h1 + w
    lo, hi = T1, T1 + 400
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if pr.h(z, m, P2, 'V') < h2 else (lo, m)
    return w, (lo + hi) / 2


def lr_power(d, P_low, eta=ETA):
    """Liquefaction compressor power (W): LR vapour P_low -> P_DIS_LR, single stage."""
    z = Z['LR']; M = z @ MW / 1000
    n = d['mc'] / M
    w, T2 = compress(z, d['tco'], P_low, P_DIS_LR, eta)
    return n * w, dict(T_dis=T2 - K, n=n)


if __name__ == '__main__':
    for s in HOT:
        z = Z[s]
        print(f"{s}: mol% N2/C1/C2/C3 = {np.round(100*z, 2)}, M = {z @ MW:.2f} g/mol, "
              f"P in LCHX = {P_HOT[s]/1e5:.2f} bar, flow = {KGH[s]} kg/h")
    S = LCHX()
    print(f"\nLR at {S.P_low/1e5:.2f} bar: bubble {bubble_T(S.P_low)-K:.2f} C, dew {dew_T(S.P_low)-K:.2f} C, "
          f"outlet {dew_T(S.P_low)+SH_OUT-K:.2f} C ({SH_OUT:.0f} K superheat)")

    Tout = S.close_cycle()
    d = S.design(Tout)
    print(f"\nClosing the LR cycle (evaporating flow = circulating flow {KGH['LR']} kg/h):")
    print(f"  common hot outlet T = {Tout:.2f} C = {Tout+K:.2f} K")
    print(f"  J&S 2006 optimisation 196.1 K ({196.1-K:.2f} C); our MFC model 197.27 K ({197.27-K:.2f} C)")
    print(f"  duty {d['Q']/1e6:.2f} MW; LR evaporating {d['mc']*3.6:.0f} t/h vs {KGH['LR']/1000:.0f} t/h circulating")
    print(f"  cold LR: valve outlet {d['tci']-K:.2f} C, vapour fraction {d['beta_in']:.3f} -> "
          f"{d['tco']-K:.2f} C")
    if d['feasible']:
        print(f"  UA = {d['UA']/1e6:.3f} MW/K, pinch {d['pinch']:.2f} K at {100*d['pinch_at']:.0f} % of duty; "
              f"ends warm {d['dT'][0]:.2f} / cold {d['dT'][-1]:.2f} K")
    else:
        print(f"  INFEASIBLE: min gap {d['dT'].min():.2f} K at {np.argmin(d['dT'])/len(d['dT'])*100:.0f} %")
    for k, (q, bi, bo) in S.stream_duties(Tout).items():
        print(f"  {k}: {T_IN:.0f} -> {Tout:.1f} C, vapour {bi:.3f} -> {bo:.3f}, Q = {q/1e6:6.2f} MW")
    W, info = lr_power(d, S.P_low)
    # Jensen & Skogestad (2006) run 1 kmol/s of feed; Table E.5 is the plant, about 10x that.
    n_ng = KGH['NG'] / 3600 / (Z['NG'] @ MW / 1000)                  # mol/s through LCHX
    scale = n_ng / 1000.0
    print(f"\nLiquefaction compressor: {W/1e6:.3f} MW at plant scale, discharge {info['T_dis']:.1f} C")
    print(f"  NG through LCHX = {n_ng:.0f} mol/s = {scale:.2f} x Jensen & Skogestad's 1 kmol/s basis")
    print(f"  per kmol/s of feed: {W/1e6/scale:.3f} MW  (J&S 2006 Table 1 LIQ 2.128 MW, "
          f"difference {100*(W/1e6/scale-2.128)/2.128:+.1f} %)")
    print(f"  duty per kmol/s: {d['Q']/1e6/scale:.2f} MW; UA per kmol/s: {d['UA']/1e6/scale:.3f} MW/K")
