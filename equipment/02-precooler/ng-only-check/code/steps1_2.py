"""NG precooler (two stages), steps 1-2: inlet/outlet states, duties, phase checks.

Design basis (used in the PDF): Jensen (2003) NTNU MSc thesis with Statoil, Table E.5 and
section 3.1: NG 12 -> -21 C (NG1A), -27 -> -53 C (NG1B, after the separation column, 2.14 %
less mass); PR 65/35 wt% C2/C3 at 8.7 and 3.3 bar; PR -24 -> -9 C (MP), -55 -> -27 C (LP).
The Jensen & Skogestad (2006) values below are kept as the optimisation benchmark.

Peng-Robinson from eos.py (same as the seawater cooler). Benchmark inputs:
  NG composition, flow                      Jensen & Skogestad (2006), p.1569
  NG inlet 13 C                             Statoil (2001) = seawater cooler outlet
  NG inlet 61.5 bar                         Jensen & Skogestad (2006), p.1569
  hot-side dP 0.5 bar per main HX           Jensen & Skogestad (2006), p.1570
  NG out of NG1A / NG1B 255.9 / 221.7 K     Jensen & Skogestad (2006), p.1573 (their optimum, a model result)
  PR composition C2 37.70 / C3 62.30 %      Jensen & Skogestad (2006), Table 1 (optimised, a model result)
  PR pressures 6.45 / 2.00 bar              Jensen & Skogestad (2006), Table 1
  superheat 10 K at compressor inlet        Jensen & Skogestad (2006), p.1570
"""
import os, sys
import numpy as np
_here = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(_here, '..', '..', '..', '01-seawater-cooler', 'code'),   # repo layout
           os.path.join(_here, '..', '..', '..', 'SeawaterCooler', 'code')):      # W15 layout
    sys.path.insert(0, _p)
import eos
from eos import Cubic

K = 273.15
pr = Cubic('PR')
zNG = np.array([0.0275, 0.888, 0.057, 0.0275])   # N2, C1, C2, C3
zPR = np.array([0, 0, 0.377, 0.623])
F = 1000.0                                       # mol/s


def wilson(T, P):
    return eos.Pc / P * np.exp(5.373 * (1 + eos.w) * (1 - eos.Tc / T))


def flash(z, T, P, it=500):
    """PT flash by successive substitution. Returns vapour fraction, x, y."""
    z = np.asarray(z, float)
    Kv = wilson(T, P)
    for _ in range(it):
        Kv = np.where(z > 0, Kv, 1.0)
        f = lambda b: np.sum(z * (Kv - 1) / (1 + b * (Kv - 1)))   # Rachford-Rice
        if f(0) <= 0:
            return 0.0, z, None
        if f(1) >= 0:
            return 1.0, None, z
        lo, hi = 0.0, 1.0
        for _ in range(100):
            b = (lo + hi) / 2
            lo, hi = (b, hi) if f(b) > 0 else (lo, b)
        x = z / (1 + b * (Kv - 1))
        y = Kv * x
        Kn = np.exp(pr.state(x, T, P, 'L')['lnphi'] - pr.state(y, T, P, 'V')['lnphi'])
        done = np.max(np.abs(Kn - Kv)[z > 0]) < 1e-10
        Kv = Kn
        if done:
            break
    return b, x, y


def H(z, T, P):
    """Molar enthalpy (J/mol), two-phase if the flash says so."""
    b, x, y = flash(z, T, P)
    if b >= 1:
        return pr.h(z, T, P, 'V'), b
    if b <= 0:
        return pr.h(z, T, P, 'L'), b
    return b * pr.h(y, T, P, 'V') + (1 - b) * pr.h(x, T, P, 'L'), b


def satT(z, P, kind, Tlo=150, Thi=400):
    """Bubble or dew temperature by bisection on the flash."""
    for _ in range(80):
        Tm = (Tlo + Thi) / 2
        b = flash(z, Tm, P)[0]
        if kind == 'dew':
            Tlo, Thi = (Tlo, Tm) if b >= 1 else (Tm, Thi)
        else:
            Tlo, Thi = (Tm, Thi) if b <= 0 else (Tlo, Tm)
    return (Tlo + Thi) / 2


if __name__ == '__main__':
    w = np.array([0, 0, 65.0, 35.0]) / eos.MW; z03 = w / w.sum()
    print(f"PR 65/35 wt% = {100*z03[2]:.2f}/{100*z03[3]:.2f} mol% C2/C3")
    print("Statoil basis (Jensen 2003):")
    pts = [('NG masuk tahap MP', 12 + K, 61.5e5), ('NG keluar tahap MP', -21 + K, 61.0e5),
           ('NG masuk tahap LP', -27 + K, 61.0e5), ('NG keluar tahap LP', -53 + K, 60.5e5)]
    F = [1000.0, 1000.0, 1000.0 * 613706 / 627101, 1000.0 * 613706 / 627101]
    hs = []
    for (n, T, P), f in zip(pts, F):
        h, b = H(zNG, T, P); hs.append(h)
        print(f"  {n:20s} T={T-K:6.1f} C P={P/1e5:5.1f} bar F={f:7.1f} mol/s fraksi uap={b:.4f}")
    print(f"  Q tahap MP = {F[0]*(hs[0]-hs[1])/1e6:.4f} MW; Q tahap LP = {F[2]*(hs[2]-hs[3])/1e6:.4f} MW")
    for P in (8.7e5, 3.3e5):
        print(f"  PR {P/1e5} bar: titik gelembung {satT(z03, P, 'bubble')-K:.2f} C, titik embun {satT(z03, P, 'dew')-K:.2f} C")
    for T, P in ((-24, 8.7e5), (-9, 8.7e5), (-55, 3.3e5), (-27, 3.3e5)):
        print(f"  PR {T} C {P/1e5} bar: fraksi uap {flash(z03, T + K, P)[0]:.4f}")
    print(f"  NG dew point 61.0 bar: {satT(zNG, 61.0e5, 'dew') - K:.2f} C")
    print("Benchmark (Jensen & Skogestad 2006):")
    pts = [('masuk', 13 + K, 61.5e5), ('keluar MP', 255.9, 61.0e5), ('keluar LP', 221.7, 60.5e5)]
    hs = [H(zNG, T, P)[0] for _, T, P in pts]
    print(f"  Q MP = {1000*(hs[0]-hs[1])/1e6:.4f} MW; Q LP = {1000*(hs[1]-hs[2])/1e6:.4f} MW")
    for P in (6.45e5, 2.0e5):
        print(f"  PR {P/1e5} bar: titik gelembung {satT(zPR, P, 'bubble')-K:.2f} C, titik embun {satT(zPR, P, 'dew')-K:.2f} C")
