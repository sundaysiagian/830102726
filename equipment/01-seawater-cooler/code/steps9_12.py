"""Feed gas seawater cooler, points 9-12 with the data agreed on 4 Dec 2026.

Run: python3 steps9_12.py      (numpy, matplotlib, casadi; figures in out/)
Model and data: model_v2.py (PR, UA from design point). Objective and constraints: points 7-8.
"""
import os
import numpy as np
import casadi as ca
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import model_v2 as M
from eos import Tc, Pc, w, KIJ, CP0, R, T0, EOS

K = 273.15
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
os.makedirs(OUT, exist_ok=True)

# ---- data from points 3, 7, 8
Q_d, m_d, Tso_d, _, _, UA = M.design(8.6)
cpw, Pin, Pout, z = M.cp_w, M.P_in, M.P_out, np.array(M.z)
cP = 9.81 * 55.0 / 0.75 / 1e3          # kW per kg/s       [H 55 m Coyle & Patel 2005; eta 0.75 assumption]
k_pl = 6.99                            # kW/K              [PR plant model]
T_REF = 13.0 + K
TSO_MAX = 15.0 + K                     # C1               [SFT 2004]
TOUT_MIN = 7.59 + 3.0 + K              # C2               [plant model + Brodal 2019]
M_MIN, M_MAX = m_d * 1.5 / 2.5, m_d * 4.9 / 2.5    # C3 [IOGP S-614; design velocity 2.5 m/s assumed]
NOM = dict(Tsi=5.0 + K, Tin=40.0 + K, F=1000.0)

# ---- fast model evaluation: h(T, P_out) tabulated once (interpolation error < 0.01 J/mol); IPOPT uses full PR
_TT = np.arange(270.0, 325.0, 0.01)
_HH = np.array([M.h(t, Pout) for t in _TT])
_hin = {}


def hout(T):
    return np.interp(T, _TT, _HH)


def hin(Tin):
    if Tin not in _hin:
        _hin[Tin] = M.h(Tin, Pin)
    return _hin[Tin]


def solve(m, Tsi, Tin, F):
    """Model equations (1)-(3), given m. Returns Tout, Tso, Q."""
    hi = hin(Tin)
    lo, hi_T = Tsi + 1e-6, Tin - 1e-6
    for _ in range(60):
        T = 0.5 * (lo + hi_T)
        Q = F * (hi - hout(T))
        Tso = Tsi + Q / (m * cpw)
        d1, d2 = Tin - Tso, T - Tsi
        r = -1.0 if d1 <= 0 else Q - UA * M.lmtd(d1, d2)
        if r > 0:
            lo = T
        else:
            hi_T = T
    T = 0.5 * (lo + hi_T)
    Q = F * (hi - hout(T))
    return T, Tsi + Q / (m * cpw), Q


def J(m, Tout):
    return cP * m + k_pl * (Tout - T_REF)


def feasible(m, Tout, Tso, tol=1e-6):
    return Tso <= TSO_MAX + tol and Tout >= TOUT_MIN - tol and M_MIN - tol <= m <= M_MAX + tol


# ---- point 10: IPOPT on the equation-oriented model (all three equations as constraints, PR in CasADi)
def pr_h_cas(T, P, Zv):
    e = EOS['PR']
    d1, d2 = e['d1'], e['d2']
    m_ = e['m'](w)
    ac = e['Oa'] * R**2 * Tc**2 / Pc
    b = e['Ob'] * R * Tc / Pc
    a = [ac[i] * (1 + m_[i] * (1 - ca.sqrt(T / Tc[i])))**2 for i in range(4)]
    am = sum(z[i] * z[j] * ca.sqrt(a[i] * a[j]) * (1 - KIJ[i, j]) for i in range(4) for j in range(4))
    dam = ca.jacobian(am, T)
    bm = float(z @ b)
    A, B = am * P / (R * T)**2, bm * P / (R * T)
    c2 = (d1 + d2 - 1) * B - 1
    c1 = A + d1 * d2 * B**2 - (d1 + d2) * B * (B + 1)
    c0 = -(A * B + d1 * d2 * B**2 * (B + 1))
    cubic = Zv**3 + c2 * Zv**2 + c1 * Zv + c0
    hdep = R * T * (Zv - 1) + (T * dam - am) / (bm * (d1 - d2)) * ca.log((Zv + d1 * B) / (Zv + d2 * B))
    Fp = lambda t: CP0[:, 0] * t + CP0[:, 1] * t**2 / 2 + CP0[:, 2] * t**3 / 3 + CP0[:, 3] * t**4 / 4 + CP0[:, 4] * t**5 / 5
    hig = R * sum(z[i] * (Fp(T)[i] - Fp(T0)[i]) for i in range(4))
    return hig + hdep, cubic


def ipopt(Tsi, Tin, F, m0=None):
    Tout, Tso, Qm, Zo, m = (ca.SX.sym(n) for n in ('Tout', 'Tso', 'Qm', 'Zo', 'm'))
    ho, cubic = pr_h_cas(Tout, Pout, Zo)
    Q = Qm * 1e6
    d1, d2 = Tin - Tso, Tout - Tsi
    g = ca.vertcat(cubic,
                   (Q - F * (hin(Tin) - ho)) / 1e6,                # (1) gas energy balance
                   (Q - m * cpw * (Tso - Tsi)) / 1e6,              # (2) seawater energy balance
                   (Q - UA * (d1 - d2) / ca.log(d1 / d2)) / 1e6,   # (3) UA * LMTD
                   TSO_MAX - Tso,                                  # C1 >= 0
                   Tout - TOUT_MIN)                                # C2 >= 0
    f = cP * m + k_pl * (Tout - T_REF)
    S = ca.nlpsol('S', 'ipopt', {'x': ca.vertcat(Tout, Tso, Qm, Zo, m), 'f': f, 'g': g},
                  {'ipopt.print_level': 0, 'print_time': 0, 'ipopt.tol': 1e-10})
    m0 = m_d if m0 is None else m0
    T0_, Ts0, Q0 = solve(m0, Tsi, Tin, F)
    r = S(x0=[T0_, Ts0, Q0 / 1e6, 0.88, m0],
          lbx=[Tsi + 0.01, Tsi, 0, 0.6, M_MIN], ubx=[Tin - 0.01, Tin - 0.01, 5, 1.2, M_MAX],   # C3 as bounds on m
          lbg=[0, 0, 0, 0, 0, 0], ubg=[0, 0, 0, 0, ca.inf, ca.inf])
    x = np.array(r['x']).ravel()
    lam = np.array(r['lam_g']).ravel()[4:]
    lamx = np.array(r['lam_x']).ravel()[4]
    act = [n for n, l in zip(('C1 Tso<=15', 'C2 Tout>=10.6'), lam) if abs(l) > 1e-6]
    if abs(lamx) > 1e-6:
        act.append('C3 m=' + ('min' if x[4] < m_d else 'max'))
    return dict(Tout=x[0], Tso=x[1], Q=x[2] * 1e6, m=x[4], J=float(r['f']), ok=S.stats()['success'], active=act)


def grid(Tsi, Tin, F, n=600):
    ms = np.linspace(M_MIN, M_MAX, n)
    best = None
    for mm in ms:
        To, Ts, Q = solve(mm, Tsi, Tin, F)
        if feasible(mm, To, Ts):
            j = J(mm, To)
            if best is None or j < best[1]:
                best = (mm, j, To, Ts)
    return best


if __name__ == '__main__':
    n = NOM
    print(f'Data: UA = {UA/1e3:.1f} kW/K, pump {cP:.3f} kW/(kg/s), k_plant {k_pl} kW/K, '
          f'm in [{M_MIN:.1f}, {M_MAX:.1f}] kg/s, Tso <= 15 C, Tout >= {TOUT_MIN-K:.2f} C')

    # ---- point 9: contour map J(m, Tsi), feasible green / infeasible red, plus J(m) at nominal
    ms = np.linspace(M_MIN, M_MAX, 160)
    Ts = np.linspace(3.0, 9.0, 61) + K
    Jg = np.full((len(Ts), len(ms)), np.nan)
    Fe = np.zeros_like(Jg, dtype=bool)
    for i, t in enumerate(Ts):
        for k, mm in enumerate(ms):
            To, Tso, Q = solve(mm, t, n['Tin'], n['F'])
            Jg[i, k] = J(mm, To)
            Fe[i, k] = feasible(mm, To, Tso)
    opt_line = [ipopt(t, n['Tin'], n['F']) for t in Ts]

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.6))
    cs = ax[0].contour(ms, Ts - K, Jg, levels=18, colors='k', linewidths=0.6)
    ax[0].clabel(cs, fontsize=7, fmt='%.0f')
    ax[0].contourf(ms, Ts - K, Fe.astype(float), levels=[-0.5, 0.5, 1.5], colors=['#f4b6b6', '#c8ebc8'], alpha=0.8)
    ax[0].plot([o['m'] for o in opt_line], Ts - K, 'b-', lw=2, label='IPOPT optimum m*(Tsi)')
    ax[0].set_xlabel('seawater flow m (kg/s)'); ax[0].set_ylabel('seawater inlet Tsi (°C)')
    ax[0].set_title('J (kW) over m and Tsi; green = feasible, red = infeasible'); ax[0].legend(loc='upper right', fontsize=8)

    mm1 = np.linspace(M_MIN, M_MAX, 300)
    sol = [solve(mm, n['Tsi'], n['Tin'], n['F']) for mm in mm1]
    J1 = np.array([J(mm, s[0]) for mm, s in zip(mm1, sol)])
    f1 = np.array([feasible(mm, s[0], s[1]) for mm, s in zip(mm1, sol)])
    ax[1].plot(mm1, J1, 'k-', lw=1)
    ax[1].plot(mm1[f1], J1[f1], 'g-', lw=3, label='feasible')
    on = ipopt(n['Tsi'], n['Tin'], n['F'])
    ax[1].plot(on['m'], on['J'], 'bo', ms=9, label=f"IPOPT m* = {on['m']:.2f} kg/s")
    ax[1].set_xlabel('seawater flow m (kg/s)'); ax[1].set_ylabel('J (kW)')
    ax[1].set_title('Nominal (Tsi 5 °C, Tin 40 °C, F 1 kmol/s)'); ax[1].legend(fontsize=8)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, 'v2_step9_contour.png'), dpi=150)

    # ---- points 10-11: IPOPT vs grid at several disturbances
    print('\nPoints 10-11: IPOPT vs grid search (600 points over m)')
    print('  Tsi  Tin    F | IPOPT m*   J*     Tout   Tso  active        | grid m*   J*     | dm      dJ')
    cases = [(5, 40, 1.0), (4, 40, 1.0), (8, 40, 1.0), (5, 35, 1.0), (5, 45, 1.0), (5, 40, 0.9), (5, 40, 1.1)]
    for Tsi, Tin, Ff in cases:
        o = ipopt(Tsi + K, Tin + K, 1000 * Ff)
        gbest = grid(Tsi + K, Tin + K, 1000 * Ff)
        print(f'  {Tsi:3d} {Tin:4d} {Ff:4.1f} | {o["m"]:7.2f} {o["J"]:7.2f} {o["Tout"]-K:6.2f} {o["Tso"]-K:5.2f}  '
              f'{",".join(o["active"]) or "none":13s} | {gbest[0]:7.2f} {gbest[1]:7.2f} | {o["m"]-gbest[0]:+.3f} {o["J"]-gbest[1]:+.4f}')

    # ---- point 12: SOC, each CV held at its nominal-optimal value, under disturbances and measurement error
    meas = {'Tout': lambda m, To, Tso, Tsi, Tin, F: To,
            'Tso': lambda m, To, Tso, Tsi, Tin, F: Tso,
            'dTsw': lambda m, To, Tso, Tsi, Tin, F: Tso - Tsi,
            'dThot': lambda m, To, Tso, Tsi, Tin, F: Tin - Tso,
            'dTcold': lambda m, To, Tso, Tsi, Tin, F: To - Tsi,
            'm': lambda m, To, Tso, Tsi, Tin, F: m,
            'm/F': lambda m, To, Tso, Tsi, Tin, F: m / F}
    noise = {'Tout': 0.5, 'Tso': 0.5, 'dTsw': 0.7, 'dThot': 0.7, 'dTcold': 0.7, 'm': 0.02, 'm/F': 0.03}  # K, or relative
    rel = {'m', 'm/F'}
    c_s = {k: f(on['m'], on['Tout'], on['Tso'], n['Tsi'], n['Tin'], n['F']) for k, f in meas.items()}

    D = [(Tsi + K, Tin + K, 1000 * Ff) for Tsi in (4, 5, 6, 8) for Tin in (35, 40, 45) for Ff in (0.9, 1.0, 1.1)]
    Jstar = {d: ipopt(*d)['J'] for d in D}
    print(f'\nPoint 12: SOC test, {len(D)} disturbance cases x (+noise, -noise) = {2*len(D)} runs per CV')
    print('  CV        setpoint   mean loss  worst loss   violations (C1/C2/C3)')
    res = {}
    for k, f in meas.items():
        L, viol = [], 0
        for d in D:
            for sgn in (+1, -1):
                target = c_s[k] * (1 + sgn * noise[k]) if k in rel else c_s[k] + sgn * noise[k]
                # find m so that the measured CV equals the target (bisection on m over a wide range)
                g = lambda mm: f(mm, *solve(mm, *d)[:2], *d) - target
                lo, hi = 5.0, 200.0
                glo, ghi = g(lo), g(hi)
                if glo * ghi > 0:
                    viol += 1
                    continue
                for _ in range(50):
                    mid = 0.5 * (lo + hi)
                    if g(mid) * glo > 0:
                        lo, glo = mid, g(mid)
                    else:
                        hi = mid
                mm = 0.5 * (lo + hi)
                To, Tso, Q = solve(mm, *d)
                if not feasible(mm, To, Tso, tol=1e-3):
                    viol += 1
                    continue
                L.append(J(mm, To) - Jstar[d])
        res[k] = (np.mean(L) if L else np.nan, np.max(L) if L else np.nan, viol, L)
        unit = '' if k in rel else ' K'
        sp = f'{c_s[k]:.3f}' if k in rel else f'{c_s[k]-K if k in ("Tout","Tso") else c_s[k]:.2f}{unit}'
        print(f'  {k:8s} {sp:>10s}   {res[k][0]:8.3f}   {res[k][1]:8.3f}     {viol:3d}')

    fig, ax = plt.subplots(figsize=(7, 3.8))
    ks = list(res)
    ax.bar(ks, [res[k][0] for k in ks], color='#7aa6d6', label='mean loss')
    ax.plot(ks, [res[k][1] for k in ks], 'kv', label='worst loss')
    for i, k in enumerate(ks):
        ax.text(i, res[k][1] * 1.05 + 0.05, f'{res[k][2]} viol.', ha='center', fontsize=8)
    ax.set_ylabel('loss L = J - J*(d)  (kW)'); ax.set_title('SOC: constant-setpoint loss per CV candidate')
    ax.legend(fontsize=8); fig.tight_layout(); fig.savefig(os.path.join(OUT, 'v2_step12_soc.png'), dpi=150)
    print('\nFigures: out/v2_step9_contour.png, out/v2_step12_soc.png')
