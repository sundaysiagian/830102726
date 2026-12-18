#!/usr/bin/env python3
"""Valve and expander models for the let-down devices 25-31 (unit level, Peng-Robinson through the site thermo).

Valve: isenthalpic, h(T2, P2) = h(T1, P1). Characteristic equal percentage f(x) = R^(x - 1), x the opening (0-1),
rangeability R = 50 [ASUMSI]. Flow equation for a liquid with flashing (IEC 60534-2-1:2011, eqs. 1 and 3, as quoted
in many vendor handbooks): Q = Kv f(x) sqrt(dP_eff / (rho / rho_w)), dP_eff = min(P1 - P2, FL^2 (P1 - FF Pv)),
FF = 0.96 - 0.28 sqrt(Pv / Pc), Q in m3/h, dP in bar, rho_w = 999 kg/m3. Pressure recovery factor FL = 0.90
[ASUMSI, globe valve]. Pv = bubble pressure of the inlet liquid at T1, Pc = Kay's pseudo-critical pressure of the
mixture [ASUMSI]. Kv is sized so that the mode I flow passes at x = 0.60 [ASUMSI].

Expander: h2s = h(P2, s1), h2 = h1 - eta (h1 - h2s), W = F (h1 - h2).
"""
import sys, pathlib, math
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'model' / 'v10'))
from optim.mfc import site

site.call('eos', name='PR')
MWc = [28.0134, 16.0428, 30.069, 44.0956]
PCc = [33.958, 45.992, 48.722, 42.512]              # bar, src/thermo.js
R_EQ = 50.0                                          # [ASUMSI] rangeability of the equal-percentage trim
FL = 0.90                                            # [ASUMSI] liquid pressure recovery factor, globe valve
X0 = 0.60                                            # [ASUMSI] opening at the mode I flow
RHO_W = 999.0


def mw(z): return sum(a * b for a, b in zip(z, MWc))
def pc_mix(z): return sum(a * b for a, b in zip(z, PCc))


def bubP(z, T):
    """Bubble pressure (bar) of liquid z at T (K): bisection on the site's bubble temperature."""
    lo, hi = 0.05, 80.0
    for _ in range(60):
        m = 0.5 * (lo + hi)
        Tb = site.bub([(z, m * 1e5)])[0]
        lo, hi = (m, hi) if Tb < T else (lo, m)
    return 0.5 * (lo + hi)


def liquid(z, T, P):
    """Inlet liquid: density, bubble point at P, bubble pressure at T, subcooling."""
    v = site.call('volume', pts=[[list(z), T, P * 1e5, 'L']])[0]
    rho = mw(z) / 1000 / v
    Tb = site.bub([(z, P * 1e5)])[0]
    Pv = bubP(z, T)
    fl = site.flash([(z, T, P * 1e5)])[0]
    return dict(rho=rho, Tbub=Tb, subcool=Tb - T, Pv=Pv, phase=fl['phase'], H=fl['H'], S=fl['S'])


def outlet(z, H, P2):
    o = site.ph([(z, P2 * 1e5, H)])[0]
    return dict(T=o['T'], beta=o['beta'], phase=o['phase'])


def dp_eff(P1, P2, Pv, z):
    FF = 0.96 - 0.28 * math.sqrt(Pv / pc_mix(z))
    ch = FL ** 2 * (P1 - FF * Pv)
    return min(P1 - P2, ch), ch, FF


def frac(x): return R_EQ ** (x - 1.0)


def qvol(F, z, rho): return F * mw(z) / 1000 / rho * 3600        # m3/h


def kv_size(F, z, T1, P1, P2, x0=X0):
    L = liquid(z, T1, P1)
    d, ch, FF = dp_eff(P1, P2, L['Pv'], z)
    Q = qvol(F, z, L['rho'])
    Kv = Q / (frac(x0) * math.sqrt(d / (L['rho'] / RHO_W)))
    return dict(Kv=Kv, Cv=1.156 * Kv, Q_m3h=Q, dP=P1 - P2, dP_choked=ch, dP_eff=d, choked=bool(ch < P1 - P2), FF=FF,
                **L)


def opening(F, Kv, z, T1, P1, P2):
    L = liquid(z, T1, P1)
    d, ch, FF = dp_eff(P1, P2, L['Pv'], z)
    f = qvol(F, z, L['rho']) / (Kv * math.sqrt(d / (L['rho'] / RHO_W)))
    x = 1.0 + math.log(f) / math.log(R_EQ) if f > 0 else float('nan')
    return dict(x=x, f=f, dP_eff=d, choked=bool(ch < P1 - P2), **L)


def flow_at(x, Kv, z, rho, d): return Kv * frac(x) * math.sqrt(d / (rho / RHO_W)) / 3600 * rho / (mw(z) / 1000)


def expand(z, T1, P1, P2, eta):
    e = site.call('expand', pts=[[list(z), T1, P1 * 1e5, P2 * 1e5, eta]])[0]
    return dict(w=e['w'], T2=e['out']['T'], beta=e['out']['beta'], phase=e['out']['phase'], H2=e['out']['H'])
