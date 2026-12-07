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
from steps1_2 import pr, zNG, zPR, K, wilson, satT, H, eos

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

# --- design bases ---------------------------------------------------------------
_w = np.array([0, 0, 65.0, 35.0]) / eos.MW
zPR03 = _w / _w.sum()                                   # 65/35 wt% -> 73.14/26.86 mol%
BASES = {
    # Jensen (2003), Table E.5 (Statoil stream data) and section 3.1: plant design basis
    'statoil': dict(zc=zPR03, F1=1000.0, F2=1000.0 * 613706 / 627101,
                    MP=dict(Thi=12 + K, Pin=61.5e5, Tho=-21 + K, Pc=8.7e5, Tci=-24 + K, Tco=-9 + K),
                    LP=dict(Thi=-27 + K, Pin=61.0e5, Tho=-53 + K, Pc=3.3e5, Tci=-55 + K, Tco=None)),
    # Jensen & Skogestad (2006): optimisation benchmark
    'js2006': dict(zc=zPR, F1=1000.0, F2=1000.0,
                   MP=dict(Thi=13 + K, Pin=61.5e5, Tho=255.9, Pc=6.45e5, Tci=None, Tco=None),
                   LP=dict(Thi=255.9, Pin=61.0e5, Tho=221.7, Pc=2.0e5, Tci=None, Tco=None)),
}


def hNG_curve(P):
    i = min(max(np.searchsorted(PNG, P), 1), len(PNG) - 1)
    P0, P1 = PNG[i - 1], PNG[i]; w = (P - P0) / (P1 - P0)
    return (1 - w) * tabNG[P0][0] + w * tabNG[P1][0]


def hNG(T, P):
    return np.interp(T, TgNG, hNG_curve(P))


def TNG(h, P):
    return np.interp(h, hNG_curve(P), TgNG)


def prside(Pc, zc=zPR):
    key = (Pc, tuple(np.round(zc, 6)))
    if key not in satPR:
        satPR[key] = (satT(zc, Pc, 'bubble'), satT(zc, Pc, 'dew'))
        Tb, Td = satPR[key]
        TgPR[key] = np.arange(Tb - 3, Td + 25, 0.05)
        tabPR[key] = table(zc, Pc, TgPR[key])
    return TgPR[key], tabPR[key][0], satPR[key]


# --- one stage -----------------------------------------------------------------
def stage(Thi, Pin, Tho, dP, Pc, N=N_SEG, F=1000.0, sh=10.0, zc=zPR, Tci=None, Tco=None):
    """Design form: NG Thi -> Tho. PR enters at Tci (default: bubble point) and leaves at Tco
    (default: dew point + sh). Returns profiles, Q, PR flow Fc, UA and pinch."""
    Tg, hg, (Tb, Td) = prside(Pc, zc)
    Tco = Td + sh if Tco is None else Tco
    Tci = Tb if Tci is None else Tci
    hhi, hho = hNG(Thi, Pin), hNG(Tho, Pin - dP)
    Q = F * (hhi - hho)
    hci, hco = np.interp(Tci, Tg, hg), np.interp(Tco, Tg, hg)
    Fc = Q / (hco - hci)
    f = np.linspace(0, 1, N + 1)
    Th = np.array([TNG(hhi - x * (hhi - hho), Pin - x * dP) for x in f]); Th[0], Th[-1] = Thi, Tho
    Tc = np.interp(hco - f * (hco - hci), hg, Tg); Tc[0], Tc[-1] = Tco, Tci
    dT = Th - Tc
    out = dict(Th=Th, Tc=Tc, q=f * Q, Q=Q, Fc=Fc, dT=dT, Tb=Tb, Td=Td, Tco=Tco, Tci=Tci)
    if np.any(dT <= 0):
        return dict(out, feasible=False)
    a, b = dT[:-1], dT[1:]
    lm = np.where(np.abs(a - b) < 1e-9, a, (a - b) / np.log(a / b))
    k = np.argmin(dT)
    return dict(out, feasible=True, UA=np.sum(Q / N / lm), pinch=dT[k], pinch_at=f[k],
                UA1=Q / ((dT[0] - dT[-1]) / np.log(dT[0] / dT[-1])))


def operate(Thi, Pin, dP, Pc, UA, N=N_SEG, F=1000.0, **kw):
    """Operation form: UA fixed, find the NG outlet temperature by bisection.
    kw (zc, Tci, Tco, sh) fix the PR inlet/outlet states as in stage()."""
    Tg, hg, (Tb, Td) = prside(Pc, kw.get('zc', zPR))
    Tci = kw.get('Tci') or Tb
    lo, hi = Tci + 1e-3, Thi - 1e-3
    for _ in range(60):
        m = (lo + hi) / 2
        s = stage(Thi, Pin, m, dP, Pc, N, F, **kw)
        lo, hi = (m, hi) if (not s['feasible']) or s['UA'] > UA else (lo, m)
    return stage(Thi, Pin, (lo + hi) / 2, dP, Pc, N, F, **kw)


def T_at_vapour_fraction(zc, Pc, beta):
    """Temperature at which the PR mixture has vapour fraction beta at Pc (bisection on the flash)."""
    Tb, Td = prside(Pc, zc)[2]
    lo, hi = Tb, Td
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if flash_ws(zc, m, Pc)[0] < beta else (lo, m)
    return (lo + hi) / 2


def pr_states(zc, Pc, beta_in, sh_out):
    """PR inlet temperature (given vapour fraction after the valve) and outlet temperature (dew + superheat)."""
    return T_at_vapour_fraction(zc, Pc, beta_in), prside(Pc, zc)[2][1] + sh_out


# Operating specification of the PR side, taken from the design states (Statoil basis):
#   MP: enters at vapour fraction 0.315 (-24 C at 8.7 bar), leaves 1.83 K above dew (-9 C)
#   LP: enters at vapour fraction 0.147 (-55 C at 3.3 bar), leaves at -30 C = NG inlet - 3 K [assumption, see notes]
LP_TCO_ASSUMED = -30 + K


if __name__ == '__main__':
    B = BASES['statoil']; zc = B['zc']; m, l = B['MP'], B['LP']
    S1 = stage(m['Thi'], m['Pin'], m['Tho'], 0.5e5, m['Pc'], F=B['F1'], zc=zc, Tci=m['Tci'], Tco=m['Tco'])
    S2 = stage(l['Thi'], l['Pin'], l['Tho'], 0.5e5, l['Pc'], F=B['F2'], zc=zc, Tci=l['Tci'], Tco=LP_TCO_ASSUMED)
    for n, S in (('MP', S1), ('LP', S2)):
        print(f"{n}: Q={S['Q']/1e6:.4f} MW F_PR={S['Fc']:.1f} mol/s UA={S['UA']/1e3:.2f} kW/K "
              f"pinch={S['pinch']:.2f} K at {S['pinch_at']*100:.0f}% duty; ends warm {S['dT'][0]:.2f} / cold {S['dT'][-1]:.2f} K; "
              f"one-LMTD UA {S['UA1']/1e3:.2f} kW/K")
    S2plant = stage(l['Thi'], l['Pin'], l['Tho'], 0.5e5, l['Pc'], F=B['F2'], zc=zc, Tci=l['Tci'], Tco=-27 + K)
    print(f"LP with the plant PR outlet (-27 C): feasible={S2plant['feasible']}, warm-end gap {S2plant['dT'][0]:.2f} K")
    for Tco in (-33 + K, None):
        s = stage(l['Thi'], l['Pin'], l['Tho'], 0.5e5, l['Pc'], F=B['F2'], zc=zc, Tci=l['Tci'], Tco=Tco, sh=0.0)
        print(f"  sensitivity, LP PR outlet {'dew' if Tco is None else round(Tco-K,1)} C: UA={s['UA']/1e3:.1f} kW/K")
    # operation: PR states held by vapour fraction in and superheat out
    b1, b2 = flash_ws(zc, m['Tci'], m['Pc'])[0], flash_ws(zc, l['Tci'], l['Pc'])[0]
    sh1, sh2 = m['Tco'] - prside(m['Pc'], zc)[2][1], LP_TCO_ASSUMED - prside(l['Pc'], zc)[2][1]
    print(f"PR spec: MP beta_in={b1:.4f} superheat={sh1:.2f} K; LP beta_in={b2:.4f} superheat={sh2:.2f} K")

    def run(Pm, Pl, F1=B['F1'], F2=B['F2'], Tin=m['Thi'], dT12=-6.0):
        ti, to = pr_states(zc, Pm, b1, sh1)
        a = operate(Tin, m['Pin'], 0.5e5, Pm, S1['UA'], F=F1, zc=zc, Tci=ti, Tco=to)
        ti, to = pr_states(zc, Pl, b2, sh2)
        T2in = a['Th'][-1] + dT12          # column between stages: -21 -> -27 C in the plant data
        b = operate(T2in, l['Pin'], 0.5e5, Pl, S2['UA'], F=F2, zc=zc, Tci=ti, Tco=to)
        return a, b
    a, b = run(m['Pc'], l['Pc'])
    print(f"closure: T1={a['Th'][-1]-K:.3f} C (-21), T2={b['Th'][-1]-K:.3f} C (-53)")
    for Pm in (7.5, 8.1, 8.7, 9.3, 9.9):
        a, b = run(Pm * 1e5, l['Pc'])
        ok2 = b['feasible'] and b['Q'] > 1e3 and b['dT'][0] > 0.05
        tail = (f"T2={b['Th'][-1]-K:7.2f} C Q2={b['Q']/1e6:.3f} MW" if ok2 else
                f"stage 2 infeasible: NG enters at {a['Th'][-1]-6-K:.1f} C, colder than the PR outlet spec {prside(l['Pc'], zc)[2][1]+sh2-K:.1f} C")
        print(f"P_MP={Pm:4.1f} bar: T1={a['Th'][-1]-K:7.2f} C Q1={a['Q']/1e6:.3f} MW | {tail}")
    for Pl in (2.9, 3.3, 3.7):
        a, b = run(m['Pc'], Pl * 1e5)
        print(f"P_LP={Pl:4.1f} bar: T2={b['Th'][-1]-K:7.2f} C Q2={b['Q']/1e6:.3f} MW")
    for f in (0.9, 1.1):
        a, b = run(m['Pc'], l['Pc'], F1=B['F1'] * f, F2=B['F2'] * f)
        print(f"NG flow x{f}: T1={a['Th'][-1]-K:.2f} C, T2={b['Th'][-1]-K:.2f} C")
    for Ti in (10, 14):
        a, b = run(m['Pc'], l['Pc'], Tin=Ti + K)
        print(f"NG inlet {Ti} C: T1={a['Th'][-1]-K:.2f} C, T2={b['Th'][-1]-K:.2f} C")
    # Jensen & Skogestad (2006) benchmark, same model
    J = BASES['js2006']
    j1 = stage(J['MP']['Thi'], J['MP']['Pin'], J['MP']['Tho'], 0.5e5, J['MP']['Pc'], zc=J['zc'])
    j2 = stage(J['LP']['Thi'], J['LP']['Pin'], J['LP']['Tho'], 0.5e5, J['LP']['Pc'], zc=J['zc'])
    print(f"J&S 2006 benchmark: UA_MP={j1['UA']/1e3:.2f}, UA_LP={j2['UA']/1e3:.2f} kW/K; Q {j1['Q']/1e6:.3f} + {j2['Q']/1e6:.3f} MW")
