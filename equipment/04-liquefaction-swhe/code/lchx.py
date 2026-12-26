"""Liquefaction SWHE NG2 (equipment 4, LCHX): multistream model, steps 1-3.

Structure (optim/mfc/mfc.py SECTIONS, validated against Jensen & Skogestad 2006):
  LCHX hot streams: NG, LR (high pressure, liquid), SR (high pressure)
  LCHX cold stream: LR evaporating at the liquefaction cycle's low pressure
  PR has already left the hot side after NG1B; SR continues into NG3 (SCHX).

Basis. Jensen (2003) Table E.5 stops at NG1B: there is NO plant stream table for NG2.
  flows        NG 613 706 and SR 463 642 kg/h from Table E.5, continuing past NG1B.
               The LR flow is NOT taken from Table E.5 (see below).
  inlet T      -53 C, the NG1B outlet of Table E.5 (chains to the precooler document)
  compositions Table E.1 (wt%) -> mol%, the same as the precooler document.
               Checked at source 7 Dec 2026: Jensen (2003) 3.1 gives the liquefaction
               refrigerant as 90/5/5 wt% ethane/methane/propane.
  LR pressures high side about 20 bar (Jensen 2003 3.1). Low side 2 bar nominal, the MV
               of this unit; see the note on "ca. 4 bar" below.
  outlet T     NOT sourced for NG2. Oil & Gas Journal (2007) reports the plant liquefies
               to -80 C; Jensen & Skogestad (2006) optimise to 196.1 K. Here it is COMPUTED.

What closes the model (decided 7 Dec 2026, Bennaya). LR is a closed cycle, so the evaporating
flow equals the circulating flow; the question is which plant datum fixes that flow.
Two independent ones exist and they disagree:

  (a) COMPRESSOR, the nominal basis. Bernocchi et al. (2007), co-authored by Statoil,
      Linde and GE Oil & Gas, give the liquefaction compressor an inlet volume flow of
      42 m3/s and a 32 MWe driver. With the Table E.1 composition and the suction state,
      that fixes the LR mass flow, and the energy balance then fixes the common hot
      outlet temperature. At 2 bar this gives 523 t/h and -78.6 C, within 1.4 K of the
      plant's stated -80 C, and loads the driver at 82-96 %.
  (b) TABLE E.5, kept as a cross-check. Its LR row is 434 260 kg/h, 20 % below (a), and
      closing on it gives -74.0 C and only 63 % driver loading. The precooler document
      already found Table E.5 short of the PR its hot streams need by 25-35 %; this is
      the same defect, found again from an independent source.

Note on the LR low pressure. Jensen (2003) 3.1 says the liquid "trykkavspennes (til ca.
4 bar)" before evaporating in NG2 (checked at source). At 4 bar the Table E.1 mixture
dews at -55.5 C, so with any superheat the cold stream leaves NG2 warmer than the -53 C
hot inlet and the exchanger cannot work; 4 bar also needs 2.3 x the Table E.5 LR flow to
fill the compressor. The same section's other approximate pressure (PR "ca. 21 bar") was
already shown impossible in the precooler document. We therefore use 2 bar, which is
Jensen & Skogestad's active lower bound, and flag the disagreement.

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
P_LOW0 = 2.0e5                                       # nominal LR low pressure (J&S active bound)
V_SUCT = 42.0                                        # m3/s, LIQ compressor inlet volume flow (Bernocchi 2007)
P_DIS_LR = 20e5 + DP                                 # LR discharge: 20 bar + the SW cooler drop
ETA = 0.75                                           # adiabatic, Jensen 2003 p.18 (one data basis with eq. 2)
ETA_JS = 0.90                                        # J&S 2006 / optim/mfc; costs from that model scale by ETA_JS / ETA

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
P_KEY = 10.0                                       # Pa: cold tables at the pressure itself, cached to 10 Pa


def _cold_raw(Pg):
    key = int(round(Pg / P_KEY))
    if key not in _COLD:
        _COLD[key] = table(Z['LR'], key * P_KEY)
    return _COLD[key]


def cold_table(Pc):
    """LR mass enthalpy and vapour fraction on TG at Pc, computed at Pc itself.

    No interpolation between tables at neighbouring pressures: the interpolated vapour fraction only
    reaches 1 where both tables do, which turns the dew point into a step function of pressure."""
    return _cold_raw(Pc)


_DEW, _BUB = {}, {}


def _bisect_beta(Pc, dew):
    """Dew (dew=True) or bubble temperature (K) of the LR mixture at Pc: bisection on T with the same
    flash the tables use, cached per pressure (10 Pa)."""
    key = int(round(Pc / P_KEY)); cache = _DEW if dew else _BUB
    if key not in cache:
        Pk, lo, hi = key * P_KEY, 120.0, 320.0
        for _ in range(48):
            m = 0.5 * (lo + hi)
            b = flash(Z['LR'], m, Pk)[0]
            above = b >= 1.0 - 1e-12 if dew else b > 1e-12
            lo, hi = (lo, m) if above else (m, hi)
        cache[key] = 0.5 * (lo + hi)
    return cache[key]


def dew_T(Pc):
    return _bisect_beta(Pc, True)


def bubble_T(Pc):
    return _bisect_beta(Pc, False)


class LCHX:
    """NG2: hot NG + LR + SR, cold LR evaporating at P_low."""

    def __init__(self, P_low=P_LOW0):
        self.hot = {s: table(Z[s], P_HOT[s]) for s in HOT}
        self.P_low = P_low
        self.fscale = {}                              # per-stream flow multiplier (disturbances)

    @property
    def cold(self):
        return cold_table(self.P_low)

    def m(self, s, scale=1.0):
        return KGH[s] / 3600 * scale * self.fscale.get(s, 1.0)      # kg/s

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

    def suction_state(self):
        """LR compressor suction: temperature (K), density (kg/m3) at the cold outlet."""
        T = dew_T(self.P_low) + SH_OUT
        st = pr.state(Z['LR'], T, self.P_low, 'V')
        rho = self.P_low * (Z['LR'] @ MW / 1000.0) / (st['Z'] * eos.R * T)
        return T, rho

    def m_compressor(self, V=V_SUCT):
        """LR mass flow (kg/s) that fills the compressor's inlet volume flow [Bernocchi 2007]."""
        return V * self.suction_state()[1]

    def close(self, target, N=400, scale=1.0, T_in=T_IN, lo=-95.0, hi=-55.0):
        """Common hot outlet temperature (C) at which the LR evaporating flow equals target."""
        for _ in range(60):
            m = (lo + hi) / 2
            d = self.design(m, N=N, scale=scale, T_in=T_in)
            lo, hi = (m, hi) if d['mc'] > target else (lo, m)
        return (lo + hi) / 2

    def close_on_compressor(self, **kw):
        """Nominal basis: close on the compressor inlet volume flow (Bernocchi 2007)."""
        return self.close(self.m_compressor(), **kw)

    def close_cycle(self, **kw):
        """Cross-check: close on the Table E.5 LR circulating flow."""
        return self.close(self.m('LR', kw.get('scale', 1.0)), **kw)

    def stream_duties(self, Tout, T_in=T_IN):
        d = {}
        for s in HOT:
            hi_, ho = np.interp(T_in + K, TG, self.hot[s][0]), np.interp(Tout + K, TG, self.hot[s][0])
            bi, bo = np.interp(T_in + K, TG, self.hot[s][1]), np.interp(Tout + K, TG, self.hot[s][1])
            d[s] = (self.m(s) * (hi_ - ho), bi, bo)
        return d


def operate(S, P_low, UA, T_in=T_IN, scale=1.0, N=200):
    """Operation mode: UA fixed at the design value, so the common hot outlet temperature
    follows from the MV (the LR low pressure) and the disturbances. Returns the design
    dict at that outlet, or None when the unit cannot run."""
    S.P_low = P_low
    if dew_T(P_low) + SH_OUT >= T_in + K - 1e-6:
        return None                                   # cold outlet warmer than the hot inlet
    lo, hi = -120.0, T_in - 0.5                       # lo colder (more UA), hi warmer (less UA)
    best = None
    for _ in range(60):
        m = (lo + hi) / 2
        d = S.design(m, N=N, scale=scale, T_in=T_in)
        if (not d['feasible']) or d['UA'] > UA:
            lo = m                                    # needs more UA than we have: run warmer
        else:
            hi = m; best = d
    return best


# --- liquefaction compressor (adiabatic, 75 %, Jensen 2003) ---------------------------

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
    for s_ in HOT:
        z = Z[s_]
        print(f"{s_}: mol% N2/C1/C2/C3 = {np.round(100*z, 2)}, M = {z @ MW:.2f} g/mol, "
              f"P in LCHX = {P_HOT[s_]/1e5:.2f} bar")
    S = LCHX()
    Tsuct, rho = S.suction_state()
    print(f"\nLR at {S.P_low/1e5:.2f} bar: bubble {bubble_T(S.P_low)-K:.2f} C, dew {dew_T(S.P_low)-K:.2f} C, "
          f"suction {Tsuct-K:.2f} C ({SH_OUT:.0f} K superheat), density {rho:.3f} kg/m3")

    n_ng = KGH['NG'] / 3600 / (Z['NG'] @ MW / 1000)
    scale = n_ng / 1000.0

    for name, Tout, note in (
            ('NOMINAL: closed on the compressor (42 m3/s, Bernocchi 2007)',
             S.close_on_compressor(), 'plant: OGJ 2007 liquefies to -80 C'),
            ('CROSS-CHECK: closed on the Table E.5 LR flow',
             S.close_cycle(), 'Table E.5 LR row 434 260 kg/h')):
        d = S.design(Tout)
        W, info = lr_power(d, S.P_low)
        print(f"\n--- {name} ---")
        print(f"  LR flow {d['mc']*3.6:.0f} t/h ({d['mc']*3.6/(KGH['LR']/1000):.2f} x Table E.5); {note}")
        print(f"  common hot outlet T = {Tout:.2f} C = {Tout+K:.2f} K; duty {d['Q']/1e6:.2f} MW")
        print(f"  cold LR: valve outlet {d['tci']-K:.2f} C, vapour {d['beta_in']:.3f} -> {d['tco']-K:.2f} C")
        if d['feasible']:
            print(f"  UA = {d['UA']/1e6:.3f} MW/K, pinch {d['pinch']:.2f} K at {100*d['pinch_at']:.0f} % of duty "
                  f"(warm {d['dT'][0]:.2f} / cold {d['dT'][-1]:.2f} K)")
        else:
            print(f"  INFEASIBLE: min gap {d['dT'].min():.2f} K")
        for k, (q, bi, bo) in S.stream_duties(Tout).items():
            print(f"    {k}: {T_IN:.0f} -> {Tout:.1f} C, vapour {bi:.3f} -> {bo:.3f}, Q = {q/1e6:6.2f} MW")
        print(f"  compressor: shaft {W/1e6:.2f} MW (isentropic {ETA:.0%}), discharge {info['T_dis']:.1f} C")
        print(f"    via Bernocchi head 170 kJ/kg at 80 % polytropic: {d['mc']*170/0.8/1000:.1f} MW; driver rated 32 MWe")
        print(f"    per kmol/s of feed: {W/1e6/scale:.3f} MW (J&S 2006 Table 1 LIQ 2.128 MW)")
    print(f"\nNG through LCHX = {n_ng:.0f} mol/s = {scale:.2f} x J&S's 1 kmol/s basis")
