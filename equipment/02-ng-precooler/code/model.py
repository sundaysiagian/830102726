"""NG precooler (two stages), step 3: steady-state segmented counter-current model.

Per stage:
  hot side  : NG, h from Peng-Robinson with a PT flash (two-phase where the flash says so),
              pressure falls linearly with duty (0.5 bar per stage, Jensen & Skogestad 2006)
  cold side : precooling refrigerant (PR), enters as saturated liquid at the stage pressure,
              leaves as vapour at dew point + 10 K (superheat, Jensen & Skogestad 2006)
  equations : NG energy balance, PR energy balance, and N segments with dQ = UA_i * LMTD_i
  design    : NG outlet T given -> PR flow and UA
  operation : UA given -> NG outlet T and PR flow

Run:  python model.py         (prints design, closure check, responses; saves ngp_step3_TQ.png)
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps1_2 import pr, zNG, zPR, K, wilson, satT, H

N_SEG = 200


def flash_ws(z, T, P, K0=None, it=300, tol=1e-9):
    """PT flash, successive substitution, warm start from K0. Returns vapour fraction, h, K."""
    z = np.asarray(z, float)
    Kv = wilson(T, P) if K0 is None else K0.copy()
    nz = z > 0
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
        x = z / (1 + b * (Kv - 1)); y = Kv * x
        x /= x.sum(); y /= y.sum()
        Kn = np.where(nz, np.exp(pr.state(x, T, P, 'L')['lnphi'] - pr.state(y, T, P, 'V')['lnphi']), 1.0)
        done = np.max(np.abs(np.log(Kn[nz]) - np.log(Kv[nz]))) < tol
        Kv = Kn
        if done:
            break
    return b, b * pr.h(y, T, P, 'V') + (1 - b) * pr.h(x, T, P, 'L'), Kv


def table(z, P, Tgrid):
    """h and vapour fraction on a T grid at fixed P (warm-started from hot to cold)."""
    hs = np.empty_like(Tgrid); bs = np.empty_like(Tgrid); K0 = None
    for i in range(len(Tgrid) - 1, -1, -1):
        b, h, Kv = flash_ws(z, Tgrid[i], P, K0)
        hs[i], bs[i] = h, b
        K0 = Kv if 0 < b < 1 else None
    return hs, bs


# --- enthalpy tables ---------------------------------------------------------
TgNG = np.arange(205.0, 300.01, 0.1)
tabNG = {P: table(zNG, P, TgNG) for P in (61.5e5, 61.0e5, 60.5e5)}
PNG = np.array(sorted(tabNG))
TgPR, tabPR, satPR = {}, {}, {}


def hNG_curve(P):
    i = min(max(np.searchsorted(PNG, P), 1), len(PNG) - 1)
    P0, P1 = PNG[i - 1], PNG[i]; w = (P - P0) / (P1 - P0)
    return (1 - w) * tabNG[P0][0] + w * tabNG[P1][0]


def hNG(T, P):
    return np.interp(T, TgNG, hNG_curve(P))


def TNG(h, P):
    return np.interp(h, hNG_curve(P), TgNG)


def prside(Pc):
    if Pc not in satPR:
        satPR[Pc] = (satT(zPR, Pc, 'bubble'), satT(zPR, Pc, 'dew'))
        Tb, Td = satPR[Pc]
        TgPR[Pc] = np.arange(Tb - 3, Td + 15, 0.05)
        tabPR[Pc] = table(zPR, Pc, TgPR[Pc])
    return TgPR[Pc], tabPR[Pc][0], satPR[Pc]


# --- one stage -----------------------------------------------------------------
def stage(Thi, Pin, Tho, dP, Pc, N=N_SEG, F=1000.0, sh=10.0):
    """Design form: NG Thi -> Tho. Returns profiles, Q, PR flow Fc, UA and pinch."""
    Tg, hg, (Tb, Td) = prside(Pc)
    Tco = Td + sh
    hhi, hho = hNG(Thi, Pin), hNG(Tho, Pin - dP)
    Q = F * (hhi - hho)
    hci, hco = np.interp(Tb, Tg, hg), np.interp(Tco, Tg, hg)
    Fc = Q / (hco - hci)
    f = np.linspace(0, 1, N + 1)
    Th = np.array([TNG(hhi - x * (hhi - hho), Pin - x * dP) for x in f]); Th[0], Th[-1] = Thi, Tho
    Tc = np.interp(hco - f * (hco - hci), hg, Tg); Tc[0], Tc[-1] = Tco, Tb
    dT = Th - Tc
    out = dict(Th=Th, Tc=Tc, q=f * Q, Q=Q, Fc=Fc, dT=dT, Tb=Tb, Td=Td, Tco=Tco)
    if np.any(dT <= 0):
        return dict(out, feasible=False)
    a, b = dT[:-1], dT[1:]
    lm = np.where(np.abs(a - b) < 1e-9, a, (a - b) / np.log(a / b))
    k = np.argmin(dT)
    return dict(out, feasible=True, UA=np.sum(Q / N / lm), pinch=dT[k], pinch_at=f[k],
                UA1=Q / ((dT[0] - dT[-1]) / np.log(dT[0] / dT[-1])))


def operate(Thi, Pin, dP, Pc, UA, N=N_SEG, F=1000.0):
    """Operation form: UA fixed, find the NG outlet temperature by bisection."""
    lo, hi = prside(Pc)[2][0] + 1e-3, Thi - 1e-3
    for _ in range(60):
        m = (lo + hi) / 2
        s = stage(Thi, Pin, m, dP, Pc, N, F)
        lo, hi = (m, hi) if (not s['feasible']) or s['UA'] > UA else (lo, m)
    return stage(Thi, Pin, (lo + hi) / 2, dP, Pc, N, F)


if __name__ == '__main__':
    S1 = stage(13 + K, 61.5e5, 255.9, 0.5e5, 6.45e5)
    S2 = stage(255.9, 61.0e5, 221.7, 0.5e5, 2.0e5)
    for n, S in (('MP', S1), ('LP', S2)):
        print(f"{n}: Q={S['Q']/1e6:.4f} MW F_PR={S['Fc']:.1f} mol/s UA={S['UA']/1e3:.2f} kW/K "
              f"pinch={S['pinch']:.2f} K at {S['pinch_at']*100:.0f}% duty; ends warm {S['dT'][0]:.2f} / cold {S['dT'][-1]:.2f} K; "
              f"one-LMTD UA {S['UA1']/1e3:.2f} kW/K")
    UA1, UA2 = S1['UA'], S2['UA']
    o1 = operate(13 + K, 61.5e5, 0.5e5, 6.45e5, UA1)
    o2 = operate(o1['Th'][-1], 61.0e5, 0.5e5, 2.0e5, UA2)
    print(f"closure: T1={o1['Th'][-1]-K:.4f} C, T2={o2['Th'][-1]-K:.4f} C")
    for Pm in (5.5, 6.0, 6.45, 7.0, 7.5):
        a = operate(13 + K, 61.5e5, 0.5e5, Pm * 1e5, UA1)
        b = operate(a['Th'][-1], 61.0e5, 0.5e5, 2.0e5, UA2)
        print(f"P_MP={Pm:4.2f} bar: T1={a['Th'][-1]-K:7.2f} C Q1={a['Q']/1e6:.3f} MW | T2={b['Th'][-1]-K:7.2f} C Q2={b['Q']/1e6:.3f} MW")
    for Pl in (2.0, 2.3, 2.6):
        b = operate(o1['Th'][-1], 61.0e5, 0.5e5, Pl * 1e5, UA2)
        print(f"P_LP={Pl:4.2f} bar: T2={b['Th'][-1]-K:7.2f} C Q2={b['Q']/1e6:.3f} MW")

    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 2, figsize=(7.1, 2.9))
    for ax, S, ttl in ((axs[0], S1, 'Tahap MP (PR 6,45 bar)'), (axs[1], S2, 'Tahap LP (PR 2,00 bar)')):
        q = S['q'] / 1e6
        ax.plot(q, S['Th'] - K, color='#c0392b', label='NG')
        ax.plot(q, S['Tc'] - K, color='#1f5fa8', label='PR')
        k = int(np.argmin(S['dT']))
        ax.annotate(f"pinch {S['dT'][k]:.1f} K", xy=(q[k], (S['Th'][k] + S['Tc'][k]) / 2 - K))
        ax.set_title(ttl, loc='left'); ax.set_xlabel('Panas dipindahkan dari ujung hangat (MW)')
    axs[0].set_ylabel('Suhu (°C)'); axs[0].legend(frameon=False)
    fig.tight_layout(); fig.savefig('ngp_step3_TQ.png', dpi=200)
