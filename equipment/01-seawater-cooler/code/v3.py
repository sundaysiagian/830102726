"""Feed gas seawater cooler, version 3: one data basis with the precooler, two MVs.

Data basis: Jensen (2003) / Statoil, the same as equipment 2+3, so that this unit's outlet is the
precooler's inlet (composition, flow, temperature, pressure). Jensen & Skogestad (2006) stays as the
benchmark.
MVs: seawater flow m (valve) and the fraction beta of feed gas sent round the cooler (bypass).
DVs: seawater inlet temperature, gas inlet temperature, gas flow (throughput), fouling (UA).
Objective: seawater pump power + the plant's cost of the gas temperature handed to the precooler.
That cost is not a linear price: it is the full MFC model's re-optimised power at each feed
temperature (optim/mfc/downstream.py --k 0), scaled from the model's 1 kmol/s to the plant flow.

Run from this folder:  python3 v3.py   (needs ../results/v0_plant.json from fit_v0.py)
"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eos import Cubic, MW as MWC

K = 273.15
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, '..', 'results')
pr = Cubic('PR')


def wt2mol(wt):
    n = np.array(wt, float) / MWC
    return n / n.sum()


# ---- steps 1-2: inputs and outputs, Jensen (2003) / Statoil basis
z = wt2mol([3, 90, 5, 2])            # N2 C1 C2 C3, Jensen 2003 Table E.1 (wt %), as in the precooler
MW = float(z @ MWC) / 1e3            # kg/mol
M_GAS = 627101 / 3600                # kg/s, Jensen 2003 Table E.5: NG into NG1A
F0 = M_GAS / MW                      # mol/s
P_out = 62.0e5                       # Pa, precooler NG inlet pressure (equipment 2+3)
dP = 0.5e5                           # Pa, J&S 2006 p.1570, seawater coolers  [by analogy]
P_in = P_out + dP
T_IN = 40.0 + K                      # gas inlet                              [ASUMSI, no source]
T_OUT_D = 12.0 + K                   # gas outlet = NG into NG1A, Jensen 2003 Table E.5
T_SI = 6.0 + K                       # seawater inlet, Jensen 2003 Table E.5 (SW1, SW2: 6 C in)
CP_W = 3995.0                        # J/(kg K), seawater, CoolProp MITSW (Sharqawy 2010)
DT_SW_D = 8.6                        # K, design seawater rise                 [ASUMSI]

# ---- step 7: pump
G, HEAD, ETA = 9.81, 55.0, 0.75      # m, -                    [Coyle & Patel 2005; ASUMSI]
CP_PUMP = G * HEAD / ETA / 1e3       # kW per kg/s

# ---- step 8: constraints
TSO_MAX = 15.0 + K                   # C1, SFT (2004) permit condition 3.4
DT_APP = 3.0                         # C2, cold-end approach of the cooled stream, Brodal 2019 Table 4
T_PR_MP_OUT = -9.0 + K               # PR leaves NG1A at -9 C, Jensen 2003 Table E.5
TMIX_MIN = T_PR_MP_OUT + 3.0         # C4, precooler warm end needs the gas above this
BETA_MAX = 0.6                       # bypass valve range                        [ASUMSI]

NOM = dict(Tsi=T_SI, Tin=T_IN, scale=1.0, ua=1.0)

# ---- fast enthalpy at P_out (tabulated; IPOPT uses the full PR in equation form)
_TT = np.arange(255.0, 335.0, 0.01)
_HH = np.array([pr.h(z, t, P_out, 'V') for t in _TT])
_hin = {}


def h_out(T): return np.interp(T, _TT, _HH)
def T_of_h(hv): return np.interp(hv, _HH, _TT)


def h_in(Tin):
    if Tin not in _hin:
        _hin[Tin] = pr.h(z, Tin, P_in, 'V')
    return _hin[Tin]


def lmtd(d1, d2):
    return (d1 - d2) / np.log(d1 / d2) if abs(d1 - d2) > 1e-9 else d1


# ---- step 3: design point -> UA, then operation
def design(dT=DT_SW_D):
    Q = F0 * (h_in(T_IN) - h_out(T_OUT_D))
    m = Q / (CP_W * dT)
    UA = Q / lmtd(T_IN - (T_SI + dT), T_OUT_D - T_SI)
    return dict(Q=Q, m=m, Tso=T_SI + dT, UA=UA)


D = design()
M_D, UA_D = D['m'], D['UA']
M_MIN, M_MAX = M_D * 1.5 / 2.5, M_D * 4.9 / 2.5     # C3, IOGP S-614 velocity 1.5-4.9 m/s at design 2.5 m/s


def operate(m, beta, d=NOM):
    """UA fixed. Cooled stream (1-beta)F leaves at Tc; mixes adiabatically with the bypass."""
    Fc = (1 - beta) * F0 * d['scale']
    UA = UA_D * d['ua']
    hi = h_in(d['Tin'])
    Tsi, Tin = d['Tsi'], d['Tin']
    lo, up = Tsi + 1e-6, Tin - 1e-6
    for _ in range(60):
        Tc = 0.5 * (lo + up)
        Q = Fc * (hi - h_out(Tc))
        Tso = Tsi + Q / (m * CP_W)
        d1, d2 = Tin - Tso, Tc - Tsi
        r = -1.0 if d1 <= 0 else Q - UA * lmtd(d1, d2)
        lo, up = (Tc, up) if r > 0 else (lo, Tc)
    Tc = 0.5 * (lo + up)
    Q = Fc * (hi - h_out(Tc))
    Tmix = T_of_h((1 - beta) * h_out(Tc) + beta * hi)
    return dict(Tc=Tc, Tmix=Tmix, Tso=Tsi + Q / (m * CP_W), Q=Q, m=m, beta=beta)


# ---- step 7: downstream cost of the delivered gas temperature (full plant, plant scale)
def load_v0():
    v = json.load(open(os.path.join(RES, 'v0_plant.json')))
    return np.array(v['coef_kW'])      # polynomial in (T_C - 12), highest power first


V0C = None


def v0_coef():
    """Price polynomial in use (set V0C to override it, e.g. for a sensitivity run)."""
    global V0C
    if V0C is None:
        V0C = load_v0()
    return V0C


def V0(Tmix):
    return float(np.polyval(v0_coef(), Tmix - K - 12.0))


def J(r):
    return CP_PUMP * r['m'] + V0(r['Tmix'])


def cons(r, d=NOM):
    """Margins, >= 0 when satisfied."""
    return dict(C1=TSO_MAX - r['Tso'], C2=r['Tc'] - d['Tsi'] - DT_APP,
                C3lo=r['m'] - M_MIN, C3hi=M_MAX - r['m'], C4=r['Tmix'] - TMIX_MIN)


def feasible(r, d=NOM, tol=1e-6):
    return all(v >= -tol for v in cons(r, d).values())


if __name__ == '__main__':
    print(f'NG: z = {np.round(z * 100, 2)} mol%, MW {MW*1e3:.2f} g/mol, {M_GAS:.1f} kg/s = {F0:.0f} mol/s '
          f'({F0/1000:.3f} x the 1 kmol/s of J&S 2006)')
    print(f'Design: Q {D["Q"]/1e6:.3f} MW, m {M_D:.1f} kg/s, Tso {D["Tso"]-K:.1f} C, UA {UA_D/1e3:.1f} kW/K')
    print(f'C3 limits: m {M_MIN:.1f} - {M_MAX:.1f} kg/s')
    r = operate(M_D, 0.0)
    print(f'Closure (operate at design m, no bypass): Tc {r["Tc"]-K:.4f} C, Tso {r["Tso"]-K:.4f} C, Q {r["Q"]/1e6:.4f} MW')
