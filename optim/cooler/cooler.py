"""Feed gas seawater cooler: Pak Risvan's 12 steps, end to end.

Run:  python3 cooler.py            (needs numpy, matplotlib, casadi; figures go to out/)
Every number marked [asumsi] in the printout is an assumption waiting for plant data.
"""
import os
import numpy as np
import casadi as ca
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from eos import Cubic, Tc, Pc, w, KIJ, CP0, R, T0, EOS

K = 273.15
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
os.makedirs(OUT, exist_ok=True)
srk = Cubic('SRK')

# ---------------------------------------------------------------- step 1: inputs
z = np.array([0.0275, 0.888, 0.057, 0.0275])  # N2 C1 C2 C3, feed gas [1]
F0 = 1000.0          # mol/s, model scale (1 kmol/s) [1]
Tin0 = 40.0 + K      # gas inlet temperature [asumsi, after pretreatment; ask plant data]
Pin = 62.0e5         # Pa, = 61.5 bar + cooler pressure drop
dPgas = 0.5e5        # Pa, pressure drop of a seawater cooler [1]
Tsw0 = 6.0 + K       # seawater inlet temperature, nominal [asumsi]

# ---------------------------------------------------------------- step 2: outputs (design point)
Pout = Pin - dPgas   # 61.5 bar, the model's feed pressure [1]
Tout_design = 11.0 + K   # gas outlet = the plant model's feed temperature [1]
dTsw_design = 5.0        # seawater temperature rise at design [asumsi]

# fixed equipment and utility data
cp_sw = 3990.0       # J/(kg K), seawater [asumsi]
g, H, eta_p = 9.81, 30.0, 0.75   # m/s2, pump head m, pump efficiency [asumsi]
k_plant = 7.04e3     # W per K: compressor power change per K of feed temperature, from the plant model
                     # (src/model.js, feed 8 -> 20 C at 1 kmol/s: 10.839 -> 10.924 MW; see plant_sensitivity())
T_PRMP = 7.37 + K    # PR vapour leaving the NG precooler MP section = dew point (6.45 bar) + 10 K, plant model
dTmin = 0.9          # K, minimum approach in the plant model [asumsi, site]
Tout_min = T_PRMP + dTmin        # warm-end pinch of the NG precooler -> lower limit on the cooler outlet
dTsw_max = 10.0      # K, seawater discharge temperature rise limit [asumsi]


def plant_sensitivity():
    """Recompute k_plant with the site model (needs node). Not needed to run this file."""
    import json, subprocess
    js = os.path.join(os.path.dirname(OUT), '..', 'mfc', 'js', 'bridge.js')
    W = []
    for T in (8.0, 20.0):
        q = {'cmd': 'run', 'params': {'ng': {'z': list(z), 'F': 1000, 'T': T, 'P': 61.5}}}
        r = json.loads(subprocess.run(['node', js], input=json.dumps(q), capture_output=True, text=True).stdout)
        W.append(r['Wcomp'])
    return (W[1] - W[0]) / 12.0


# ---------------------------------------------------------------- step 3: model (steady state)
def h_gas(T, P):
    return srk.h(z, T, P, 'V')       # SRK, gas phase (single phase checked below)


# The outlet pressure is fixed, so h(T, P_out) is tabulated once (0.005 K steps) for the many grid and SOC
# evaluations. Linear interpolation error < 0.001 J/mol. IPOPT (step 10) uses the full SRK equations instead.
_TT = np.arange(270.0, 330.0, 0.005)
_HH = np.array([h_gas(t, Pout) for t in _TT])
_hin = {}


def h_out(T):
    return np.interp(T, _TT, _HH)


def h_in(Tin):
    if Tin not in _hin:
        _hin[Tin] = h_gas(Tin, Pin)
    return _hin[Tin]


def lmtd(a, b):
    return (a - b) / np.log(a / b) if abs(a - b) > 1e-9 else a


# size the exchanger from the design point: UA = Q / LMTD
Q_design = F0 * (h_gas(Tin0, Pin) - h_gas(Tout_design, Pout))
m_design = Q_design / (cp_sw * dTsw_design)
UA = Q_design / lmtd(Tin0 - (Tsw0 + dTsw_design), Tout_design - Tsw0)
m_max = 2.0 * m_design           # pump capacity [asumsi]
m_min = 0.2 * m_design           # minimum stable pump flow [asumsi]


def solve(m, Tsw=Tsw0, Tin=Tin0, F=F0):
    """Given u = m (kg/s) and d = (Tsw, Tin, F): solve the 3 balances for T_out, T_sw,out, Q (bisection on T_out)."""
    hin = h_in(Tin)

    def res(T):                  # energy balance gas side = UA * LMTD, with T_sw,out from the seawater balance
        Q = F * (hin - h_out(T))
        Tso = Tsw + Q / (m * cp_sw)
        if Tin - Tso <= 0:
            return -1e12
        return Q - UA * lmtd(Tin - Tso, T - Tsw)
    lo, hi = Tsw + 1e-6, Tin - 1e-6
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if res(mid) > 0 else (lo, mid)
    T = 0.5 * (lo + hi)
    Q = F * (hin - h_out(T))
    return dict(m=m, Tout=T, Tso=Tsw + Q / (m * cp_sw), Q=Q, Tsw=Tsw, Tin=Tin, F=F)


# ---------------------------------------------------------------- step 7: objective
def J(s):
    """Electric power that depends on this cooler, W: compressors (through the feed temperature) + seawater pump."""
    return k_plant * (s['Tout'] - Tout_design) + s['m'] * g * H / eta_p


# ---------------------------------------------------------------- step 8: constraints
def feasible(s):
    return s['Tout'] >= Tout_min - 1e-6 and s['Tso'] - s['Tsw'] <= dTsw_max + 1e-6 and m_min - 1e-9 <= s['m'] <= m_max + 1e-9


# ---------------------------------------------------------------- step 10: IPOPT on the equation-oriented model
def srk_h_cas(T, P, Zv):
    """SRK enthalpy written with CasADi symbols, so IPOPT gets exact derivatives. Same equations as eos.py."""
    e = EOS['SRK']
    m_ = e['m'](w)
    ac = e['Oa'] * R**2 * Tc**2 / Pc
    b = e['Ob'] * R * Tc / Pc
    a = [ac[i] * (1 + m_[i] * (1 - ca.sqrt(T / Tc[i])))**2 for i in range(4)]
    am = sum(z[i] * z[j] * ca.sqrt(a[i] * a[j]) * (1 - KIJ[i, j]) for i in range(4) for j in range(4))
    dam = ca.jacobian(am, T)                       # da/dT by automatic differentiation
    bm = float(z @ b)
    A, B = am * P / (R * T)**2, bm * P / (R * T)
    cubic = Zv**3 - Zv**2 + (A - B - B**2) * Zv - A * B          # SRK cubic (E5)
    hdep = R * T * (Zv - 1) + (T * dam - am) / bm * ca.log(1 + B / Zv)   # (E7)
    Fp = lambda t: CP0[:, 0] * t + CP0[:, 1] * t**2 / 2 + CP0[:, 2] * t**3 / 3 + CP0[:, 3] * t**4 / 4 + CP0[:, 4] * t**5 / 5
    hig = R * sum(z[i] * (Fp(T)[i] - Fp(T0)[i]) for i in range(4))
    return hig + hdep, cubic


def ipopt(Tsw=Tsw0, Tin=Tin0, F=F0, x0=None, fix=None):
    """min J  s.t. model = 0, constraints. fix=(name, value) holds one variable (used for SOC checks)."""
    Tout, Tso, Qm, Zo, m = (ca.SX.sym(n) for n in ('Tout', 'Tso', 'Qm', 'Zo', 'm'))
    hout, cubic = srk_h_cas(Tout, Pout, Zo)
    hin = h_in(Tin)
    Q = Qm * 1e6
    a, b = Tin - Tso, Tout - Tsw
    g_eq = [cubic,
            (Q - F * (hin - hout)) / 1e6,                 # gas energy balance
            (Q - m * cp_sw * (Tso - Tsw)) / 1e6,          # seawater energy balance
            (Q - UA * (a - b) / ca.log(a / b)) / 1e6]     # heat transfer, counter-current LMTD
    g_in = [Tout - Tout_min, dTsw_max - (Tso - Tsw)]      # >= 0
    obj = (k_plant * (Tout - Tout_design) + m * g * H / eta_p) / 1e3   # kW
    x = ca.vertcat(Tout, Tso, Qm, Zo, m)
    lbx = [Tsw + 0.1, Tsw, 0, 0.6, m_min]
    ubx = [Tin - 0.1, Tin - 0.1, 10, 1.2, m_max]
    if fix:
        i = ['Tout', 'Tso', 'Qm', 'Zo', 'm'].index(fix[0]); lbx[i] = ubx[i] = fix[1]
    nlp = {'x': x, 'f': obj, 'g': ca.vertcat(*g_eq, *g_in)}
    S = ca.nlpsol('S', 'ipopt', nlp, {'ipopt.print_level': 0, 'print_time': 0, 'ipopt.tol': 1e-10})
    if x0 is None:
        s0 = solve(m_design, Tsw, Tin, F)
        x0 = [s0['Tout'], s0['Tso'], s0['Q'] / 1e6, 0.9, m_design]
    r = S(x0=x0, lbx=lbx, ubx=ubx, lbg=[0] * 4 + [0] * 2, ubg=[0] * 4 + [ca.inf] * 2)
    xv = np.array(r['x']).ravel()
    lam = np.array(r['lam_g']).ravel()[4:]
    return dict(Tout=xv[0], Tso=xv[1], Q=xv[2] * 1e6, Z=xv[3], m=xv[4], J=float(r['f']) * 1e3,
                ok=S.stats()['success'], active=[n for n, l in zip(('Tout >= Tout_min', 'dTsw <= max'), lam) if abs(l) > 1e-6],
                lam=lam, x=list(xv), Tsw=Tsw, Tin=Tin, F=F)


def grid_opt(Tsw, Tin=Tin0, F=F0, n=400):
    """Brute force for verification: J on a fine grid of m, best feasible point, then golden-section refine."""
    ms = np.linspace(m_min, m_max, n)
    ss = [solve(m, Tsw, Tin, F) for m in ms]
    Js = np.array([J(s) if feasible(s) else np.inf for s in ss])
    i = int(np.argmin(Js))
    lo, hi = ms[max(i - 1, 0)], ms[min(i + 1, n - 1)]
    f = lambda m: J(solve(m, Tsw, Tin, F)) if feasible(solve(m, Tsw, Tin, F)) else np.inf
    gr = (5 ** 0.5 - 1) / 2
    for _ in range(60):
        c, d = hi - gr * (hi - lo), lo + gr * (hi - lo)
        lo, hi = (lo, d) if f(c) < f(d) else (c, hi)
    s = solve(0.5 * (lo + hi), Tsw, Tin, F)
    return s, J(s), ms, Js


if __name__ == '__main__':
    P = lambda *a: print(*a)
    P('STEP 1  Inputs')
    P(f'  gas: F = {F0:.0f} mol/s, z (N2/C1/C2/C3) = {z}, T_in = {Tin0-K:.1f} C [asumsi], P_in = {Pin/1e5:.1f} bar')
    P(f'  seawater: T_sw,in = {Tsw0-K:.1f} C nominal [asumsi], cp = {cp_sw:.0f} J/kgK [asumsi]')
    s_d = solve(m_design)
    P('STEP 2  Outputs (design point)')
    P(f'  gas out {s_d["Tout"]-K:.2f} C at {Pout/1e5:.1f} bar, seawater out {s_d["Tso"]-K:.2f} C, Q = {s_d["Q"]/1e6:.4f} MW')
    st_in, st_out = srk.state(z, Tin0, Pin), srk.state(z, s_d['Tout'], Pout)
    P(f'  single phase check: SRK roots at inlet {st_in["nroots"]}, outlet {st_out["nroots"]} (1 root = one phase only); Z_in = {st_in["Z"]:.4f}, Z_out = {st_out["Z"]:.4f}')
    P('STEP 3  Model: Q = F(h_in - h_out) = m cp (T_so - T_sw) = UA LMTD; h from SRK')
    P(f'  sized at design: Q = {Q_design/1e6:.4f} MW, m_design = {m_design:.2f} kg/s, UA = {UA/1e3:.2f} kW/K')
    P('  variables: T_out, T_so, Q, m (4) - equations 3 = 1 degree of freedom')
    P('STEP 4  Disturbances d: T_sw,in (season), T_in (upstream), F (throughput)')
    P('STEP 5  MV u: seawater flow m (pump speed or valve)')
    P('STEP 6  CV candidates: T_out, T_sw,out, dT_sw, approaches, m itself -> chosen in step 12')
    P(f'STEP 7  J = k_plant (T_out - 11 C) + m g H / eta, k_plant = {k_plant/1e3:.2f} kW/K, pump {g*H/eta_p/1e3:.3f} kW per kg/s')
    P(f'STEP 8  Constraints: T_out >= {Tout_min-K:.2f} C (NG precooler warm end), T_so - T_sw <= {dTsw_max:.0f} K, {m_min:.1f} <= m <= {m_max:.1f} kg/s')

    # step 9 contour, step 10 IPOPT, step 11 verify
    Tsws = np.arange(4.0, 16.01, 0.5) + K     # seawater range [asumsi, as the site: 4-18 C]
    ms = np.linspace(m_min, m_max, 120)
    Jg = np.full((len(Tsws), len(ms)), np.nan); feas = np.zeros_like(Jg, bool)
    for i, T in enumerate(Tsws):
        for j, m in enumerate(ms):
            s = solve(m, T); Jg[i, j] = J(s); feas[i, j] = feasible(s)
    opt = [ipopt(T) for T in Tsws]
    Jstar = np.array([o['J'] for o in opt])
    loss = (Jg - Jstar[:, None]) / 1e3
    o0 = ipopt(Tsw0)
    P('STEP 10 IPOPT (CasADi, exact derivatives) at nominal d')
    P(f'  m* = {o0["m"]:.3f} kg/s, T_out* = {o0["Tout"]-K:.3f} C, T_so* = {o0["Tso"]-K:.3f} C, J* = {o0["J"]/1e3:.4f} kW, active: {o0["active"] or "none"}, success {o0["ok"]}')
    P('STEP 11 Verify IPOPT with the grid / contour (independent numpy model + golden section)')
    worst = 0
    for T in (4.0 + K, Tsw0, 10.0 + K, 16.0 + K):
        sg, Jgr, _, _ = grid_opt(T); oi = ipopt(T)
        worst = max(worst, abs(sg['m'] - oi['m']))
        P(f'  T_sw {T-K:4.1f} C: grid m = {sg["m"]:7.3f}, IPOPT m = {oi["m"]:7.3f} kg/s | grid J = {Jgr/1e3:8.4f}, IPOPT J = {oi["J"]/1e3:8.4f} kW | active: {oi["active"] or "none"}')
    P(f'  largest difference in m: {worst:.4f} kg/s')

    fig, ax = plt.subplots(figsize=(7.5, 5))
    L = np.where(feas, loss, np.nan)
    cs = ax.contourf(ms, Tsws - K, L, levels=np.linspace(0, 40, 21), cmap='viridis_r', extend='max')
    ax.contourf(ms, Tsws - K, np.where(feas, np.nan, 1.0), levels=[0.5, 1.5], hatches=['///'], colors='none')
    ax.plot([o['m'] for o in opt], Tsws - K, 'w-', lw=2, label='IPOPT optimum m*(d)')
    gm = [grid_opt(T, n=200)[0]['m'] for T in Tsws[::4]]
    ax.plot(gm, Tsws[::4] - K, 'ro', ms=5, label='grid minimum (verification)')
    ax.axvline(m_design, color='k', ls='--', lw=1, label='design flow')
    ax.set_xlabel('u: seawater flow m (kg/s)'); ax.set_ylabel('d: seawater inlet temperature (C)')
    fig.colorbar(cs, label='loss L = J(u,d) - J*(d)  (kW)'); ax.legend(loc='upper right', fontsize=8)
    ax.set_title('Feed gas seawater cooler: loss map (hatched = constraint violated)')
    fig.tight_layout(); fig.savefig(os.path.join(OUT, 'step9_contour.png'), dpi=150)
    P(f'STEP 9  contour map -> {os.path.join(OUT, "step9_contour.png")}')

    # step 12 SOC
    P('STEP 12 Self-optimizing control: hold each candidate CV at its nominal-optimum value, measure the loss')
    CVS = {'m (constant flow)': lambda s: s['m'], 'T_out': lambda s: s['Tout'], 'T_sw,out': lambda s: s['Tso'],
           'dT_sw = T_so - T_sw': lambda s: s['Tso'] - s['Tsw'], 'cold approach T_out - T_sw': lambda s: s['Tout'] - s['Tsw'],
           'hot approach T_in - T_so': lambda s: s['Tin'] - s['Tso']}
    noise = {'m (constant flow)': 0.02 * o0['m']}          # 2 % flow measurement error, 0.5 K for temperatures [asumsi]
    nom = solve(o0['m'])
    D = [(T + K, Ti + K, Fx) for T in np.arange(4, 16.1, 2) for Ti in (35, 40, 45) for Fx in (900, 1000, 1100)]
    Jopt = {d: ipopt(*d)['J'] for d in D}

    def hold(c, cs, d):
        f = lambda m: c(solve(m, *d)) - cs
        lo, hi = m_min, m_max
        if f(lo) * f(hi) > 0:                     # setpoint not reachable: MV saturates
            m = lo if abs(f(lo)) < abs(f(hi)) else hi
        else:
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
            m = 0.5 * (lo + hi)
        return solve(m, *d)
    rows = []
    for name, c in CVS.items():
        cs = c(nom); n = noise.get(name, 0.5)
        Ls, v_T, v_dT, worst_v = [], 0, 0, 0.0
        for d in D:
            for sgn in (-1, 1):
                s = hold(c, cs + sgn * n, d)
                vT, vdT = Tout_min - s['Tout'], (s['Tso'] - s['Tsw']) - dTsw_max
                if vT > 1e-6: v_T += 1
                if vdT > 1e-6: v_dT += 1
                worst_v = max(worst_v, vT, vdT)
                if vT <= 1e-6 and vdT <= 1e-6:
                    Ls.append((J(s) - Jopt[d]) / 1e3)      # loss counted only where the operation is allowed
        rows.append((name, cs, n, np.mean(Ls), np.max(Ls), v_T, v_dT, worst_v))
    OPT = {d: ipopt(*d) for d in D}
    act = {}
    for d, o in OPT.items():
        for a in o['active']:
            act.setdefault(a, []).append(d)
    for a, ds in act.items():
        P(f'  active at the optimum: {a} in {len(ds)} of {len(D)} cases, T_sw = {sorted(set(round(d[0]-K) for d in ds))} C')
    P('  how far the OPTIMAL value of each candidate moves over the disturbance set (a good CV barely moves):')
    for name, c in CVS.items():
        v = np.array([c(solve(o['m'], *d)) for d, o in OPT.items()])
        off = K if name in ('T_out', 'T_sw,out') else 0.0
        P(f'    {name:30s} {v.min()-off:8.3f} .. {v.max()-off:8.3f}   (spread {np.ptp(v):6.3f})')
    P(f'  IPOPT failures in the set: {sum(1 for o in OPT.values() if not o["ok"])}')
    cold = [(2.0 + K, Ti + K, Fx) for Ti in (35, 40, 45) for Fx in (900, 1000, 1100)]   # outside the set
    nf = [d for d in cold if not ipopt(*d)['ok']]
    P(f'  remark, T_sw = 2 C: no feasible point in {len(nf)} of 9 cases ('
      + ', '.join(f'T_in {d[1]-K:.0f} C, F {d[2]:.0f}' for d in nf) + '): T_out >= min needs little seawater, dT_sw <= max needs much')
    P(f'  disturbance set: T_sw 4..16 C, T_in 35/40/45 C, F 900/1000/1100 mol/s ({len(D)} cases) x measurement error +-n ({2*len(D)} runs)')
    P('  candidate CV                    setpoint     n     mean loss   worst loss  | runs breaking T_out>=min, dT_sw<=max, worst break')
    for name, cs, n, ml, wl, vT, vdT, wv in sorted(rows, key=lambda r: (r[5] + r[6], r[4])):
        unit = 'kg/s' if name.startswith('m ') else 'K' if 'approach' in name or 'dT' in name else 'C'
        val = cs - K if unit == 'C' else cs
        P(f'  {name:30s} {val:8.3f} {unit:4s} {n:5.2f}  {ml:8.3f} kW  {wl:8.3f} kW  | {vT:3d} {vdT:3d}   {wv:.2f} K')

    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    Ts = np.arange(4, 16.01, 0.5) + K
    Jo = [ipopt(T)['J'] for T in Ts]
    for name, c in CVS.items():
        cs = c(nom)
        Lc = [(J(hold(c, cs, (T, Tin0, F0))) - Jo[i]) / 1e3 for i, T in enumerate(Ts)]
        ax.plot(Ts - K, Lc, label=name)
    ax.set_xlabel('seawater inlet temperature (C)'); ax.set_ylabel('loss (kW)'); ax.set_ylim(bottom=0)
    ax.legend(fontsize=8); ax.set_title('Loss with each CV held at its nominal optimum (T_in 40 C, F 1 kmol/s)')
    fig.tight_layout(); fig.savefig(os.path.join(OUT, 'step12_soc.png'), dpi=150)
    P(f'  figure -> {os.path.join(OUT, "step12_soc.png")}')
