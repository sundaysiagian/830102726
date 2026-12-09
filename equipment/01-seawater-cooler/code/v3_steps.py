"""Feed gas seawater cooler v3, steps 4-12, on the Jensen (2003) / Statoil basis with two MVs.

MVs u = (m, beta): seawater flow and bypass fraction of the feed gas.
J = pump power + V0(T_mix), V0 = full-plant cost of the gas temperature into NG1A (v3.py).
Constraints: C1 T_so <= 15 C; C2 cold-end approach of the cooled stream >= 3 K; C3 m within the tube-velocity
limits; C4 T_mix above the precooler's warm-end requirement; bypass range 0 <= beta <= BETA_MAX.
Step 9 : grid over (m, beta), and J against the CV T_so with every constraint line (results/v3_grid.json)
Step 10: IPOPT, Peng-Robinson in equation form (as v2) plus the adiabatic mixing balance, multistart
Step 11: rigorous model at the IPOPT point; grid optimum
Step 12: 27 disturbance cases (T_si x T_in x throughput); optimum per case (active set), then policies:
         T_so held by m (beta closed), with back-off; m constant; T_mix held by m; and the structure of
         Risvan's point 4: m fixed at design, T_mix held at 12 C by the bypass.
Run: python3 v3_steps.py   -> ../results/v3_*.json, ../v3_step9_contour.png, ../v3_cost_vs_Tso.png
"""
import json, os, sys
import numpy as np
import casadi as ca
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import v3 as M
from eos import Tc, Pc, w, KIJ, CP0, R, T0, EOS

K = M.K
RES = M.RES
z = M.z
SENSOR = 0.5            # K, measurement error for the back-off test            [ASUMSI]


# ---------------------------------------------------------------- IPOPT model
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


def ipopt(d=M.NOM, starts=((1.0, 0.0), (0.7, 0.3), (1.6, 0.1), (0.62, 0.0), (1.9, 0.5))):
    Tcx, Tso, Qm, Zc, m, beta, Tmix, Zm = (ca.SX.sym(n) for n in ('Tc', 'Tso', 'Qm', 'Zc', 'm', 'beta', 'Tmix', 'Zm'))
    hc, cub_c = pr_h_cas(Tcx, M.P_out, Zc)
    hm, cub_m = pr_h_cas(Tmix, M.P_out, Zm)
    hin = M.h_in(d['Tin'])
    F = M.F0 * d['scale']; UA = M.UA_D * d['ua']
    Q = Qm * 1e6
    d1, d2 = d['Tin'] - Tso, Tcx - d['Tsi']
    v0 = ca.polyval(ca.DM(M.load_v0()), Tmix - K - 12.0) if hasattr(ca, 'polyval') else None
    if v0 is None:
        c = M.load_v0(); v0 = 0
        for ci in c:
            v0 = v0 * (Tmix - K - 12.0) + float(ci)
    g = ca.vertcat(cub_c, cub_m,
                   (Q - (1 - beta) * F * (hin - hc)) / 1e6,             # gas balance, cooled stream
                   (Q - m * M.CP_W * (Tso - d['Tsi'])) / 1e6,          # seawater balance
                   (Q - UA * (d1 - d2) / ca.log(d1 / d2)) / 1e6,      # rate law
                   ((1 - beta) * hc + beta * hin - hm) / 1e3,          # adiabatic mixing
                   M.TSO_MAX - Tso,                                     # C1 >= 0
                   Tcx - d['Tsi'] - M.DT_APP,                           # C2 >= 0
                   Tmix - M.TMIX_MIN)                                   # C4 >= 0
    f = M.CP_PUMP * m + v0
    S = ca.nlpsol('S', 'ipopt', {'x': ca.vertcat(Tcx, Tso, Qm, Zc, m, beta, Tmix, Zm), 'f': f, 'g': g},
                  {'ipopt.print_level': 0, 'print_time': 0, 'ipopt.tol': 1e-10})
    sols = []
    for fm, b0 in starts:
        m0 = min(max(fm * M.M_D, M.M_MIN), M.M_MAX)
        r0 = M.operate(m0, b0, d)
        x0 = [r0['Tc'], r0['Tso'], r0['Q'] / 1e6, 0.88, m0, b0, r0['Tmix'], 0.88]
        r = S(x0=x0, lbx=[d['Tsi'] + 0.01, d['Tsi'], 0, 0.6, M.M_MIN, 0.0, d['Tsi'], 0.6],
              ubx=[d['Tin'] - 0.01, d['Tin'] - 0.01, 50, 1.2, M.M_MAX, M.BETA_MAX, d['Tin'], 1.2],
              lbg=[0] * 6 + [0] * 3, ubg=[0] * 6 + [ca.inf] * 3)
        x = np.array(r['x']).ravel(); lg = np.array(r['lam_g']).ravel(); lx = np.array(r['lam_x']).ravel()
        act = [n for n, l in zip(('C1', 'C2', 'C4'), lg[6:]) if abs(l) > 1e-7]
        if abs(lx[4]) > 1e-7: act.append('C3 ' + ('min' if x[4] < M.M_D else 'max'))
        if abs(lx[5]) > 1e-7: act.append('beta ' + ('closed' if x[5] < 0.5 * M.BETA_MAX else 'max'))
        sols.append(dict(start=[fm, b0], m=x[4], beta=x[5], Tc=x[0], Tso=x[1], Tmix=x[6], Q=x[2] * 1e6,
                         J=float(r['f']), ok=S.stats()['success'], active=act,
                         lam_C1=float(lg[6]), lam_m=float(lx[4]), lam_beta=float(lx[5])))
    ok = [s for s in sols if s['ok']]
    return min(ok, key=lambda s: s['J']) if ok else None, sols


# ---------------------------------------------------------------- policies (rigorous model)
def m_for(cv, sp, beta, d, lo=None, hi=None):
    """Seawater flow that puts a CV at its setpoint (bisection; the CVs are monotone in m)."""
    lo, hi = (M.M_MIN if lo is None else lo), (M.M_MAX if hi is None else hi)
    flo = cv(M.operate(lo, beta, d)) - sp; fhi = cv(M.operate(hi, beta, d)) - sp
    if flo * fhi > 0:
        return None
    for _ in range(50):
        mid = 0.5 * (lo + hi); fm = cv(M.operate(mid, beta, d)) - sp
        lo, hi, flo = (mid, hi, fm) if fm * flo > 0 else (lo, mid, flo)
    return M.operate(0.5 * (lo + hi), beta, d)


def beta_for(cv, sp, m, d):
    """Bypass fraction that puts a CV at its setpoint, beta clipped to its range."""
    lo, hi = 0.0, M.BETA_MAX
    flo = cv(M.operate(m, lo, d)) - sp; fhi = cv(M.operate(m, hi, d)) - sp
    if flo >= 0:
        return M.operate(m, lo, d)            # even fully closed the CV is above setpoint: valve saturates
    if fhi <= 0:
        return M.operate(m, hi, d)
    for _ in range(50):
        mid = 0.5 * (lo + hi); fm = cv(M.operate(m, mid, d)) - sp
        lo, hi = (mid, hi) if fm < 0 else (lo, mid)
    return M.operate(m, 0.5 * (lo + hi), d)


def main():
    out = {}
    # ---- steps 4-6: responses at design
    r0 = M.operate(M.M_D, 0.0)
    print(f'design: m {M.M_D:.1f} kg/s, Tc {r0["Tc"]-K:.3f}, Tso {r0["Tso"]-K:.3f}, Q {r0["Q"]/1e6:.3f} MW, J {M.J(r0):.1f} kW')
    resp = []
    for lab, mm, bb, dd in (('m -20 %', 0.8 * M.M_D, 0, M.NOM), ('m +20 %', 1.2 * M.M_D, 0, M.NOM),
                            ('beta 0.2', M.M_D, 0.2, M.NOM),
                            ('T_si 4 C', M.M_D, 0, dict(M.NOM, Tsi=4 + K)), ('T_si 8 C', M.M_D, 0, dict(M.NOM, Tsi=8 + K)),
                            ('T_in 35 C', M.M_D, 0, dict(M.NOM, Tin=35 + K)), ('T_in 45 C', M.M_D, 0, dict(M.NOM, Tin=45 + K)),
                            ('flow 90 %', M.M_D, 0, dict(M.NOM, scale=0.9)), ('flow 110 %', M.M_D, 0, dict(M.NOM, scale=1.1)),
                            ('UA -10 %', M.M_D, 0, dict(M.NOM, ua=0.9))):
        r = M.operate(mm, bb, dd)
        resp.append(dict(case=lab, Tmix=r['Tmix'] - K, Tso=r['Tso'] - K, J=M.J(r)))
        print(f'  {lab:10s}: Tmix {r["Tmix"]-K:6.2f} C, Tso {r["Tso"]-K:6.2f} C, J {M.J(r):8.1f} kW')
    out['responses'] = resp

    # ---- step 9: grid over (m, beta)
    ms = np.linspace(0.45 * M.M_D, 2.1 * M.M_D, 67)
    bs = np.linspace(0.0, M.BETA_MAX, 31)
    grid = []
    for bb in bs:
        for mm in ms:
            r = M.operate(mm, bb)
            c = M.cons(r)
            grid.append(dict(m=mm, beta=bb, J=M.J(r), Tso=r['Tso'] - K, Tc=r['Tc'] - K, Tmix=r['Tmix'] - K,
                             **{k_: float(v) for k_, v in c.items()}))
    feas = [g for g in grid if all(g[c] >= -1e-6 for c in ('C1', 'C2', 'C3lo', 'C3hi', 'C4'))]
    gb = min(feas, key=lambda g: g['J'])
    print(f'step 9: {len(feas)}/{len(grid)} grid points feasible; best m {gb["m"]:.1f} kg/s, beta {gb["beta"]:.2f}, '
          f'J {gb["J"]:.2f} kW, Tso {gb["Tso"]:.2f}, Tmix {gb["Tmix"]:.2f}')
    json.dump(dict(ms=ms.tolist(), bs=bs.tolist(), grid=grid, best=gb), open(os.path.join(RES, 'v3_grid.json'), 'w'), default=float)

    # ---- step 10: IPOPT
    best, sols = ipopt()
    for s in sols:
        print(f'step 10: start {s["start"]} -> m {s["m"]:.2f} kg/s, beta {s["beta"]:.4f}, J {s["J"]:.3f} kW, Tso {s["Tso"]-K:.3f}, '
              f'Tmix {s["Tmix"]-K:.3f} C, active {s["active"]}, lam C1 {s["lam_C1"]:.3f} [{ "ok" if s["ok"] else "FAIL"}]')
    # ---- step 11: verify
    rv = M.operate(best['m'], best['beta'])
    print(f'step 11: rigorous at the IPOPT point: J {M.J(rv):.3f} kW (IPOPT {best["J"]:.3f}), Tso {rv["Tso"]-K:.4f}, '
          f'Tmix {rv["Tmix"]-K:.4f} C; grid best J {gb["J"]:.3f} kW at m {gb["m"]:.1f}, beta {gb["beta"]:.2f}')
    out.update(ipopt=best, ipopt_all=sols, rigorous=dict(J=M.J(rv), Tso=rv['Tso'] - K, Tmix=rv['Tmix'] - K), grid_best=gb)

    # ---- step 12: SOC
    D = [dict(Tsi=a + K, Tin=b + K, scale=c, ua=1.0) for a in (4.0, 6.0, 8.0) for b in (35.0, 40.0, 45.0) for c in (0.9, 1.0, 1.1)]
    opt = []
    for d in D:
        b_, _ = ipopt(d)
        opt.append(b_)
    nact = {}
    for o in opt:
        key = '+'.join(sorted(o['active'])) or 'none'
        nact[key] = nact.get(key, 0) + 1
    print('step 12: active sets over 27 cases:', nact)
    sp_Tmix = best['Tmix']
    pol = {
        'Tso 15.0 (m), beta 0': lambda d: m_for(lambda r: r['Tso'], M.TSO_MAX, 0.0, d),
        'Tso 14.5 (m), beta 0': lambda d: m_for(lambda r: r['Tso'], M.TSO_MAX - SENSOR, 0.0, d),
        'Tmix nominal (m), beta 0': lambda d: m_for(lambda r: r['Tmix'], sp_Tmix, 0.0, d),
        'm constant, beta 0': lambda d: M.operate(best['m'], 0.0, d),
        'm design, Tmix 12 C by bypass': lambda d: beta_for(lambda r: r['Tmix'], 12.0 + K, M.M_D, d),
    }
    soc = {}
    for name, f in pol.items():
        L = []; viol = 0; viol_err = 0
        for d, o in zip(D, opt):
            r = f(d)
            if r is None:
                L.append(np.nan); viol += 1; continue
            c = M.cons(r, d)
            bad = any(v < -1e-4 for v in c.values())
            bad_err = c['C1'] < SENSOR - 1e-4 if 'Tso 15' in name else bad
            viol += bad; viol_err += bad_err
            # a policy that breaks a constraint has no loss to report: it is infeasible in that case,
            # and its lower J would show up as a negative loss
            L.append(np.nan if bad else M.J(r) - o['J'])
        L = np.array(L)
        if np.nanmin(L) < -0.5:
            print(f'  WARNING {name}: feasible case beats the optimum by {-np.nanmin(L):.2f} kW - the optimiser is wrong there')
        soc[name] = dict(mean=float(np.nanmean(L)), worst=float(np.nanmax(L)), violations=int(viol),
                         violations_with_sensor_error=int(viol_err), loss=L.tolist())
        print(f'  {name:32s}: loss over feasible cases mean {np.nanmean(L):7.2f}  worst {np.nanmax(L):7.2f} kW, infeasible {viol} of 27, '
              f'with +-{SENSOR} K sensor error {viol_err}')
    out.update(D=D, opt=opt, active_sets=nact, soc=soc)
    json.dump(out, open(os.path.join(RES, 'v3_steps.json'), 'w'), indent=1, default=float)
    return out


if __name__ == '__main__':
    main()
