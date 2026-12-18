"""Pak Risvan's 12 steps for one ratio-control unit (FF-1, FF-2 or FF-3), shared by equipment 10, 11, 12.
    python3 -I equipment/tools/ws2a/steps.py FF-1      (from the repository root)
Writes equipment/<unit folder>/results/steps.json and fig_steps.png. Needs results/v10_seawater.json
(v10_seawater.py) for the seawater cases; without it those cases are reported as not computed."""
import sys, json, math, pathlib, time
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ff
from ff import AV, UNITS
import casadi as ca
import tuning

H_S = 3600.0


def jsonable(o):
    if isinstance(o, dict): return {str(k): jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [jsonable(v) for v in o]
    if isinstance(o, np.generic): return o.item()
    if isinstance(o, np.ndarray): return o.tolist()
    if isinstance(o, float) and not math.isfinite(o): return None
    return o


# ------------------------------------------------------------------ steps 1-3
def steps_1_3(u):
    U = UNITS[u]; c = U['loop']
    src = ff.source_state(u); L = ff.loop_state(u)
    inv = ff.inventory(u)
    vp, Kvmax = ff.valve_design(u)
    av = ff.after_valve(u)
    s1 = dict(source=src, source_stream=ff.stream_row(U['src']) if U['src'] in ff.ST else None,
              takeoff_stream=ff.stream_row(U['take']) if U['take'] else None,
              loop_at_injection=ff.stream_row(U['inj']), wild=ff.stream_row(U['wild']))
    chk = []
    if U['take']:
        a, b = ff.ST[U['take']], ff.ST[U['src']]
        chk.append(dict(check=f'{U["src"]} (valve inlet) = {U["take"]} (take-off) in T, P, z',
                        ok=abs(a['T'] - b['T']) < 1e-9 and abs(a['P'] - b['P']) < 1e-9 and np.allclose(a['z'], b['z'])))
    chk.append(dict(check=f'wild flow {U["wild"]} = v10 mode I circulation', value=ff.ST[U['wild']]['F'], v10=ff.Floop(c, ff.F0),
                    ok=abs(ff.ST[U['wild']]['F'] - ff.Floop(c, ff.F0)) < 1e-3 * ff.Floop(c, ff.F0)))
    sm_after = ff.ST[U['after']]
    if sm_after['T'] is not None:
        chk.append(dict(check=f'after-valve state recomputed (PH flash) = stream map {U["after"]}', T_here=av['T'], T_map=sm_after['T'],
                        phase_here=av['phase'], phase_map=sm_after['phase'], ok=abs(av['T'] - sm_after['T']) < 0.05 and av['phase'] == sm_after['phase']))
    fl = ff.flash(L['z'], L['T'], L['P'])
    chk.append(dict(check=f'loop stream {U["inj"]} phase by PR flash = stream map', here=fl['phase'], map=L['phase'], ok=fl['phase'] == L['phase']))
    # mixing at a set of ratios, closure of the balances
    Rs = [0.0, 1e-5, 1e-4, 1e-3, AV['m_max_kg_s'] / (vp['MW'] / 1000) / inv['F']]
    mixes = []
    for R in Rs:
        m = R * inv['F']
        r = ff.mix_at(u, m)
        zin = (L['F'] * np.asarray(L['z']) + m * np.asarray(av['z']))
        r['component_closure_mol_s'] = float(np.max(np.abs(zin - (L['F'] + m) * np.asarray(r['z']))))
        mixes.append(r)
    s2 = dict(after_valve=av, after_valve_map=ff.stream_row(U['after']), mixed=mixes, outlet_to=U['nxt'])
    # valve: flow vs opening at the design dP, flow vs dP fully open
    w1 = ff.valve_flow(1.0, vp)[0]
    tab_u = []
    for uo in np.linspace(0.1, 1.0, 10):
        Kv = ff.Kv_of_u(Kvmax, uo)
        w, info = ff.valve_flow(Kv, vp)
        tab_u.append(dict(u=float(uo), Kv=Kv, kg_s=w, mol_s=w / (vp['MW'] / 1000), R=w / (vp['MW'] / 1000) / inv['F'], choked=info['choked']))
    tab_dp = []
    for frac in (0.1, 0.25, 0.5, 0.75, 1.0, 1.25):
        P2 = vp['P1'] - frac * (vp['P1'] - vp['P2'])
        if P2 <= 0: continue
        w, info = ff.valve_flow(Kvmax, vp, P2=P2)
        tab_dp.append(dict(dP=vp['P1'] - P2, kg_s=w, choked=info['choked']))
    rat = ff.RAT[u]
    Kv_r = ff.RAT[u]['sizing'].get('Kv')
    m_r = rat['diagnostic_mol_s']
    w_r = m_r * vp['MW'] / 1000
    Kv_here = w_r / w1
    R_lo = AV['m_max_kg_s'] / AV['Rv'] / (vp['MW'] / 1000) / inv['F']
    valve = dict(props=vp, Kv_max=Kvmax, m_max_kg_s=AV['m_max_kg_s'], m_max_mol_s=AV['m_max_kg_s'] / (vp['MW'] / 1000),
                 R_max=AV['m_max_kg_s'] / (vp['MW'] / 1000) / inv['F'], R_min_controllable=R_lo, flow_vs_opening=tab_u, flow_vs_dP=tab_dp,
                 info_design=ff.valve_flow(Kvmax, vp)[1],
                 ratios_json_check=dict(R=0.001, m_mol_s=m_r, Kv_ratios_json=Kv_r, P2_ratios_json=rat['sizing']['P2'],
                                        Kv_here_at_injection_dP=Kv_here,
                                        note='ratios.json sizes to the loop low pressure + 0.2 bar; this unit injects at the stream-map point'))
    tau = {f'R={R:g}': inv['M'] / (R * inv['F']) / H_S for R in (1e-5, 1e-4, 1e-3, 1e-2)}
    s3 = dict(valve=valve, inventory=dict(**inv, tau_h=tau, transit_s=ff.DYN[u]['theta'], dynamics_json=ff.DYN[u]),
              equations=['W = N6 Kv Y sqrt(x P1 rho1), N6 = 27.3, Y = 1 - x/(3 Fg xT), x <= Fg xT (gas, IEC 60534-2-1)',
                         'Q = Kv sqrt(dP_eff/(rho/rho0)), dP_eff = min(dP, FL^2 (P1 - FF pv)), FF = 0.96 - 0.28 sqrt(pv/pc) (liquid)',
                         'Kv(u) = Kv_max Rv^(u-1) (equal percentage)',
                         'F_out = F_loop + m;  F_out z_out = F_loop x + m z;  F_out h_out = F_loop h_loop + m h_mk;  (T, phase) = PH flash(z_out, P_inj, h_out)',
                         'dM/dt = m - L - b;  M dx/dt = m (z - x);  x(t) = z + (x0 - z) exp(-R F t/M) at constant M'])
    return dict(step1=s1, step2=s2, step3=s3, checks=chk)


# ------------------------------------------------------------------ steps 4-8
def problem(u, S):
    U = UNITS[u]; inv = S['step3']['inventory']; valve = S['step3']['valve']
    L0 = ff.loss_rates()[u]
    D = ff.disturbances(u)
    T = AV['T_c_h'] * H_S
    leak_mol = AV['leak_kg'] / (inv['MW'] / 1000)          # the lost refrigerant has the loop composition
    losses = dict(L0=L0['mol_s'], zero=0.0, ten=10 * L0['mol_s'], leak=L0['mol_s'] + leak_mol / T)
    direct = 0.0
    sh = None
    if u == 'FF-3':
        # superheat taken from the PR LP suction per mol/s of injected liquid, priced at the pr2 superheat shadow price
        a = ff.mix_at(u, 0.0)['superheat']; b = ff.mix_at(u, 10.0)['superheat']
        dTdm = (a - b) / 10.0
        lam = ff.SHADOW['pr2.superheat-']['dJ_dlimit']
        direct = lam * dTdm * inv['F']          # USD/h per unit R
        sh = dict(superheat_base=a, dT_per_mol_s=dTdm, shadow_USD_h_per_K=lam, direct_USD_h_per_R=direct)
    # phase limit: largest R at which the mixed stream keeps the line phase (bisection on m up to the valve max)
    mmax = valve['m_max_mol_s']
    end = ff.mix_at(u, mmax)
    want = ff.loop_state(u)['phase']
    Rphase = None
    if u == 'FF-3':
        Rphase = None if end['superheat'] > 0 else 0.0
    elif end['phase'] != want:
        lo, hi = 0.0, mmax
        for _ in range(30):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if ff.mix_at(u, mid)['phase'] == want else (lo, mid)
        Rphase = lo / inv['F']
    msrc = AV['src_frac'] * (ff.ST['S04']['F'] if u != 'FF-3' else ff.ST['S04']['F'])
    s4 = dict(disturbances=[{k: v for k, v in d.items()} for d in D], losses_mol_s=losses, loss_basis=L0,
              leak=dict(kg=AV['leak_kg'], mol=leak_mol, spread_over_cycle_h=AV['T_c_h']))
    s5 = dict(MV='valve opening u of ' + U['valve'] + ' (0-1)', maps_to='m = W(Kv(u), dP)/MW;  R = m / F_wild',
              R_range_controllable=[valve['R_min_controllable'], valve['R_max']],
              note='below R_min_controllable the valve works intermittently (time-average R)')
    s6 = dict(candidates=['R = m/F_wild (ratio station, FFIC)', 'm (make-up flow, FIC)',
                          f'loop key composition x_{U["key"]} (process GC on the {U["loop"].upper()} loop)',
                          'loop inventory (receiver/accumulator level), with the ratio station as the inner loop'],
              monitored=['phase and subcooling/superheat of the mixed stream', 'valve opening', 'composition rate dx/dt'])
    s7 = dict(objective='J_unit(R) = (1/T_c) int_0^T_c dJ*(theta(t)) dt + c_direct R,  theta(t) = 1 - exp(-R F t/M)',
              T_c_h=AV['T_c_h'], fits={d['tag']: dict(c=d['c'], F=d['F'], res=d.get('fit_res')) for d in D},
              nominal_points=ff.nominal_points(u),
              per_0p1pct_here=ff.dJ(D[0]['c'], 0.001), per_0p1pct_equipment06=json.loads((ff.ROOT / 'equipment/06-ratio-control-composition/summary.json').read_text())['makeup_per_0p1pct'][u],
              direct=sh, excluded='value of the make-up gas and of any withdrawn refrigerant (outlet not known, CONTEXT 14.1)')
    lim = ff.limits(u, inv['F'], inv['M'], losses['L0'], T, Rphase=Rphase, mmax=mmax, msrc=msrc)
    s8 = dict(limits_R_nominal=lim, dz_max=ff.dzmax(u), theta_max=AV['dz_max'] / ff.dzmax(u),
              list=['inventory at the end of the cycle within +-0.5 % (R >= inv_low, R <= inv_high)', 'valve 0 <= u <= 1 (R <= valve)',
                    'source availability (R <= source)', 'composition |x - x0| <= 0.1 at the end of the cycle (R <= comp)',
                    'composition rate |dx/dt| <= 0.005 /h (R <= rate)', 'phase at the injection (R <= phase)'],
              mixed_at_valve_max=end)
    return dict(step4=s4, step5=s5, step6=s6, step7=s7, step8=s8), dict(D=D, losses=losses, direct=direct, Rphase=Rphase, mmax=mmax, msrc=msrc, T=T)


def unit_opt(u, d, L, P, inv, multistart=True):
    """Step 10: IPOPT on min_R J_unit(R) s.t. the step-8 constraints; R scaled by R_max."""
    F = d['F']; M = inv['M']             # the loop inventory is a holdup: fixed under every disturbance
    lim = ff.limits(u, F, M, L, P['T'], Rphase=P['Rphase'], mmax=P['mmax'], msrc=P['msrc'])
    Rs = P['mmax'] / F
    r = ca.SX.sym('r')
    R = r * Rs
    t = 0.5 * P['T'] * (ff.GL_X + 1)
    th = [1 - ca.exp(-R * F * ti / M) for ti in t]
    J = sum(0.5 * w * ff.dJ_ca(d['c'], thi, d['thf']) for w, thi in zip(ff.GL_W, th)) + P['direct'] * R
    g, lbg, ubg, names = [], [], [], []
    for k, v in lim.items():
        if v is None: continue
        if k == 'inv_low': g.append(R / Rs - v / Rs); lbg.append(0); ubg.append(ca.inf)
        else: g.append(v / Rs - R / Rs); lbg.append(0); ubg.append(ca.inf)
        names.append(k)
    S = ca.nlpsol('S', 'ipopt', dict(x=r, f=J, g=ca.vertcat(*g)), {'ipopt.print_level': 0, 'print_time': 0, 'ipopt.sb': 'yes', 'ipopt.tol': 1e-12, 'ipopt.bound_relax_factor': 0.0, 'ipopt.constr_viol_tol': 1e-12})
    best = None
    starts = [0.0, 0.01, 0.1, 0.5, 1.0] if multistart else [0.1]
    sols = []
    for x0 in starts:
        sol = S(x0=x0, lbx=0, ubx=2, lbg=lbg, ubg=ubg)
        st = S.stats()['return_status']
        x = float(sol['x'])
        sols.append(dict(x0=x0, R=x * Rs, J=float(sol['f']), status=st))
        if st in ('Solve_Succeeded', 'Solved_To_Acceptable_Level') and (best is None or float(sol['f']) < best['J'] - 1e-12):
            gv = np.asarray(sol['g']).ravel()
            act = [n for n, v in zip(names, gv) if abs(v) < 1e-6]
            lam = dict(zip(names, (-np.asarray(sol['lam_g']).ravel() / Rs).tolist()))
            best = dict(R=x * Rs, m=x * Rs * F, J=float(sol['f']), status=st, active=act, lam_USD_h_per_R=lam, lower_bound_R0=x < 1e-9)
    feas = lim['inv_low'] <= min(v for k, v in lim.items() if v is not None and k != 'inv_low')
    return dict(best=best, starts=sols, limits=lim, feasible=bool(feas))


def grid_check(u, d, L, P, best, n=4001):
    inv = ff.inventory(u)
    F = d['F']; M = inv['M']             # the loop inventory is a holdup: fixed under every disturbance
    lim = ff.limits(u, F, M, L, P['T'], Rphase=P['Rphase'], mmax=P['mmax'], msrc=P['msrc'])
    up = min(v for k, v in lim.items() if v is not None and k != 'inv_low')
    lo = max(0.0, lim['inv_low'])
    Rg = np.linspace(0, P['mmax'] / F, n)
    Jg = np.array([ff.Jbar(d['c'], R, F, M, P['T'], P['direct'], d['thf']) for R in Rg])
    ok = (Rg >= lo - 1e-15) & (Rg <= up + 1e-15)
    if not ok.any(): return dict(feasible_points=0)
    i = np.argmin(np.where(ok, Jg, np.inf))
    # refine near the lower feasible bound
    Rf = np.linspace(lo, min(up, lo + 5 * (Rg[1] - Rg[0])), 2001)
    Jf = np.array([ff.Jbar(d['c'], R, F, M, P['T'], P['direct'], d['thf']) for R in Rf])
    j = np.argmin(Jf)
    return dict(feasible_points=int(ok.sum()), R_grid=float(Rg[i]), J_grid=float(Jg[i]), R_fine=float(Rf[j]), J_fine=float(Jf[j]),
                dR_ipopt_fine=(best['R'] - float(Rf[j])) if best else None, dJ_ipopt_fine=(best['J'] - float(Jf[j])) if best else None,
                monotone=bool(np.all(np.diff(Jg) >= -1e-9)))


def steps_9_11(u, S, P):
    inv = S['step3']['inventory']
    d0 = P['D'][0]
    F, M = d0['F'], inv['M']
    # step 9: contour of J_unit over (R, L) at the nominal disturbance, with every constraint line
    Rmax = P['mmax'] / F
    Rs = np.concatenate([[0.0], np.logspace(-7, math.log10(Rmax), 120)])
    Ls = np.concatenate([[0.0], np.logspace(-3, math.log10(max(P['losses']['leak'] * 3, 1.0)), 80)])
    Z = np.array([[ff.Jbar(d0['c'], R, F, M, P['T'], P['direct'], d0['thf']) for R in Rs] for _ in Ls[:1]])
    Z = np.repeat(Z, len(Ls), axis=0)        # J_unit does not depend on L; the constraints do
    lines = {k: [ff.limits(u, F, M, L, P['T'], Rphase=P['Rphase'], mmax=P['mmax'], msrc=P['msrc'])[k] for L in Ls]
             for k in ('inv_low', 'inv_high', 'valve', 'source', 'comp', 'rate', 'phase')}
    th_fit = d0['thf']
    th_end = 1 - np.exp(-Rs * F * P['T'] / M)
    th_show = max(th_fit, AV['dz_max'] / ff.dzmax(u))
    Z[:, th_end > th_show] = np.nan                     # beyond the composition bound and the v10 points: not shown
    curve = [dict(R=float(R), J=float(z), theta_end=float(t_)) for R, z, t_ in zip(Rs, Z[0], th_end)]
    # steps 10-11 for every loss case and every disturbance
    opt = []
    for d in P['D']:
        if d['c'] is None or d['F'] is None: opt.append(dict(tag=d['tag'], computed=False)); continue
        for lt, L in P['losses'].items():
            o = unit_opt(u, d, L, P, inv)
            g = grid_check(u, d, L, P, o['best'])
            opt.append(dict(tag=d['tag'], loss_case=lt, L=L, **o, grid=g))
    return dict(step9=dict(R=Rs.tolist(), L=Ls.tolist(), J=Z[0].tolist(), lines=lines, curve=curve,
                           theta_fit_max=th_fit,
                           note='J_unit depends on R only (loss at the loop composition does not move x); L moves the inventory lines; J not shown where theta at the end of the cycle exceeds both the composition bound and the largest v10 point; between the largest v10 point and the bound the cost curve is continued along its tangent'),
                step10_11=opt)


# ------------------------------------------------------------------ step 12
def policies(u, S, P):
    """Self-optimising candidates. Each sets the cycle-average make-up m; cost and constraints from steps 7-8.
    Errors (CONTEXT 5): flow 1 % of reading (bias over a cycle), GC 0.001 mol/mol, level 1 % of span."""
    inv = S['step3']['inventory']; U = UNITS[u]
    d0 = P['D'][0]; F0 = d0['F']; M0 = inv['M']; T = P['T']
    L0 = P['losses']['L0']
    o0 = unit_opt(u, d0, L0, P, inv, multistart=False)['best']
    R_sp, m_sp = o0['R'], o0['R'] * F0
    zdir = np.asarray(ff.makeup_dir(u)['direction']); x0 = np.asarray(inv['x0'])
    ik = ff.COMP.index(U['key'])
    dzk = zdir[ik] - x0[ik]
    th_sp = 1 - math.exp(-m_sp * T / M0)                     # analyser: end-of-cycle key composition setpoint
    band = AV['dM_tol'] * M0
    lev_err = AV['noise_level'] * 2 * band                    # mol
    backoff = lev_err
    rows = []
    cases = [(d, lt, L) for d in P['D'] if d['c'] is not None and d['F'] is not None for lt, L in P['losses'].items()]
    for d, lt, L in cases:
        F = d['F']; M = inv['M']             # the loop inventory is a holdup: fixed under every disturbance
        ref = unit_opt(u, d, L, P, inv, multistart=False)
        Jref = ref['best']['J'] if ref['best'] else None
        lim = ref['limits']
        Rup = min(v for k, v in lim.items() if v is not None and k != 'inv_low')
        for e in (-1, 0, 1):
            ef, ex, el = e * AV['noise_flow'], e * AV['noise_x'], e * lev_err
            pol = {
                'constant R': R_sp * F * (1 + ef) * (1 + ef),            # ratio of two measured flows
                'constant m': m_sp * (1 + ef),
                'analyser x_key': max(0.0, -math.log(max(1e-300, 1 - max(0.0, th_sp + ex / dzk))) * M / T),
                'inventory (level) + ratio inner loop': max(0.0, (L * T - band + backoff + el) / T),
            }
            for name, m in pol.items():
                R = m / F
                J = ff.Jbar(d['c'], R, F, M, T, P['direct'], d['thf'])
                dM_end = (m - L) * T / M
                viol = []
                if R < lim['inv_low'] - 1e-15: viol.append(f'inventory end {100 * dM_end:.2f} % < -{100 * AV["dM_tol"]:.1f} %')
                if R > Rup + 1e-15:
                    viol += [k for k, v in lim.items() if v is not None and k != 'inv_low' and R > v + 1e-15]
                loss = (J - Jref) if Jref is not None and not viol else None
                rows.append(dict(d=d['tag'], loss_case=lt, err=e, policy=name, m=m, R=R, J=J, J_ref=Jref, loss=loss, dM_end_pct=100 * dM_end, violations=viol))
    summ = {}
    for name in ('constant R', 'constant m', 'analyser x_key', 'inventory (level) + ratio inner loop'):
        q = [r for r in rows if r['policy'] == name]
        feas = [r for r in q if not r['violations']]
        neg = [r for r in feas if r['loss'] is not None and r['loss'] < -1e-6]
        summ[name] = dict(cases=len(q), feasible=len(feas), worst_loss=max((r['loss'] for r in feas if r['loss'] is not None), default=None),
                          mean_loss=float(np.mean([r['loss'] for r in feas if r['loss'] is not None])) if feas else None, negative_losses=len(neg))
    return dict(setpoints=dict(R_sp=R_sp, m_sp=m_sp, theta_sp=th_sp, key=U['key'], dz_key=float(dzk), backoff_mol=backoff, level_error_mol=lev_err),
                rows=rows, summary=summ)


def control_loops(u, S, P):
    """Inner ratio/flow loop (FOPTD of the valve and transmitter), outer inventory loop (integrator) and the
    composition loop (time constant M/m); SIMC (Skogestad 2003) and ZN closed-loop tuning."""
    import tuning as tn
    inv = S['step3']['inventory']; valve = S['step3']['valve']
    vp = valve['props']; Kvmax = valve['Kv_max']
    F, M = inv['F'], inv['M']
    # inner loop: gain dm/du at u = 0.5 (equal percentage: dm/du = m ln Rv)
    m_half = ff.valve_flow(ff.Kv_of_u(Kvmax, 0.5), vp)[0] / (vp['MW'] / 1000)
    k_in = m_half * math.log(AV['Rv'])           # mol/s per unit opening
    tau_in, th_in = AV['tau_valve_s'], AV['theta_valve_s']
    inner = tn.compare(k_in, tau_in, th_in)
    inner = {k: {a: b for a, b in v.items() if a not in ('t', 'y', 'u')} for k, v in inner.items()}
    # composition loop: dx_key/dm at R = 0.001 (the v10 dynamics.json point): k = (z - x0)/m0, tau = M/m0
    U = UNITS[u]; ik = ff.COMP.index(U['key'])
    zdir = np.asarray(ff.makeup_dir(u)['direction']); x0 = np.asarray(inv['x0'])
    m0 = 0.001 * F
    kx, taux = (zdir[ik] - x0[ik]) / m0, M / m0
    thx = AV['gc_delay_s'] + ff.DYN[u]['theta'] + AV['M_over_F_s']    # analyser + line transit + one loop circulation
    tauc_x = max(thx, 0.01 / (AV['r_max_h'] / H_S))                     # a 0.01 step at the rate limit
    Kc_x, tI_x = tn.simc_pi(kx, taux, thx, tauc_x)
    Kc_zn, tI_zn = tn.zn_pi(kx, taux, thx)
    comp = dict(k=kx, tau_s=taux, theta_s=thx, tauc_s=tauc_x, SIMC=dict(Kc=Kc_x, tauI=tI_x, **tn.margins(kx, taux, thx, Kc_x, tI_x)),
                ZN=dict(Kc=Kc_zn, tauI=tI_zn, **tn.margins(kx, taux, thx, Kc_zn, tI_zn)), note='integrating in practice (tau >> theta)')
    # inventory loop: dM/dt = m - L, integrator k' = 1; SIMC for integrating processes: Kc = 1/(k'(tauc+theta)), tauI = 4(tauc+theta)
    th_M = th_in + tau_in + ff.DYN[u]['theta']
    tauc_M = 600.0
    invl = dict(kprime=1.0, theta_s=th_M, tauc_s=tauc_M, Kc_per_s=1 / (tauc_M + th_M), tauI_s=4 * (tauc_M + th_M),
                note='level/inventory controller sets the ratio setpoint; rate limiter on the make-up from the composition rate bound')
    return dict(inner_flow=dict(k=k_in, tau_s=tau_in, theta_s=th_in, **inner), composition=comp, inventory=invl)


def leak_sim(u, S, P, ctrl):
    """Dynamic test: the Havtil (2024) leak (0.77 kg/s for 9278 kg) on this loop; inventory controller (SIMC,
    integrating) -> make-up flow, clipped by the valve range and by the composition rate limit."""
    inv = S['step3']['inventory']; valve = S['step3']['valve']
    F, M = inv['F'], inv['M']; MWl = inv['MW'] / 1000; MWs = valve['props']['MW'] / 1000
    leak = 0.77 / MWl; t_leak = AV['leak_kg'] / 0.77
    mmax = valve['m_max_mol_s']
    dz = ff.dzmax(u)
    m_rate = AV['r_max_h'] / H_S * M / dz
    dt = 5.0; n = int(24 * H_S / dt)
    out = {}
    for name, cap in (('valve limit only', mmax), ('valve + composition rate limit', min(mmax, m_rate))):
        Mv, th, I = M, 0.0, 0.0
        tr = []
        Kc, tI = ctrl['inventory']['Kc_per_s'], ctrl['inventory']['tauI_s']
        for i in range(n):
            t = i * dt
            L = leak if t < t_leak else 0.0
            e = M - Mv
            I += e * dt
            m = min(cap, max(0.0, Kc * (e + I / tI)))
            if (m == cap and e > 0) or (m == 0 and e < 0): I -= e * dt     # anti-windup
            Mv += (m - L) * dt
            th = 1 - (1 - th) * math.exp(-m * dt / Mv)
            if i % 120 == 0: tr.append((t / H_S, 100 * (Mv / M - 1), th, m * MWs))
        out[name] = dict(min_inventory_pct=min(r[1] for r in tr), theta_24h=tr[-1][2], cap_kg_s=cap * MWs, trace=tr)
    return dict(leak_kg_s=0.77, leak_s=t_leak, rate_cap_kg_s=m_rate * MWs, valve_max_kg_s=mmax * MWs, cases=out)


def figure(u, S, R9, P, R12):
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    s9 = R9['step9']
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.4))
    R = np.array(s9['R']); L = np.array(s9['L']); J = np.array(s9['J'])
    RR, LL = np.meshgrid(R[1:], L[1:])
    JJ = np.repeat(J[None, 1:], len(L) - 1, 0)
    lev = [0.01, 0.03, 0.1, 0.3, 1, 3, 10, 30, 100, 300]
    cs = ax[0].contour(RR, LL, np.ma.masked_invalid(JJ), levels=lev, colors='0.6', linewidths=0.7)
    ax[0].clabel(cs, fmt='%g', fontsize=6)
    sty = dict(inv_low=('k', '-'), inv_high=('k', '--'), valve=('C0', '-'), source=('C1', '-'), comp=('C2', '-'), rate=('C3', '-'), phase=('C4', '-'))
    for k, v in s9['lines'].items():
        v = np.array([np.nan if x is None else x for x in v], float)
        if np.all(np.isnan(v)): continue
        ax[0].plot(v[1:], L[1:], color=sty[k][0], ls=sty[k][1], label=k)
    for lt, mk in (('L0', 'o'), ('ten', 's'), ('leak', '^')):
        q = [o for o in R9['step10_11'] if o.get('tag') == 'nominal' and o.get('loss_case') == lt]
        if q and q[0]['best'] and q[0]['best']['R'] > 0: ax[0].plot(q[0]['best']['R'], q[0]['L'], mk, color='r', label=f'IPOPT, {lt}')
    ax[0].set_xscale('log'); ax[0].set_yscale('log'); ax[0].set_xlabel('R = m / F_wild'); ax[0].set_ylabel('inventory loss L (mol/s)')
    ax[0].set_title(f'{u}: J_unit (USD/h, grey) and constraint lines'); ax[0].legend(fontsize=6, loc='upper left')
    ax[1].plot(R[1:], J[1:], 'k-')
    ax[1].set_xscale('log'); ax[1].set_yscale('log'); ax[1].set_xlabel('R'); ax[1].set_ylabel('J_unit (USD/h), cycle 7 d')
    ax[1].set_title('cost vs R (nominal)')
    ax2 = ax[2]
    for name, c in R12['leak']['cases'].items():
        tr = np.array(c['trace'])
        ax2.plot(tr[:, 0], tr[:, 1], label=f'{name}: inventory %')
    ax2.set_xlabel('t (h)'); ax2.set_ylabel('inventory deviation (%)'); ax2.set_title('leak 0.77 kg/s, 9278 kg (Havtil 2024)')
    ax3 = ax2.twinx()
    for name, c in R12['leak']['cases'].items():
        tr = np.array(c['trace'])
        ax3.plot(tr[:, 0], 100 * tr[:, 2], ':', label=f'{name}: theta %')
    ax3.set_ylabel('theta (%)')
    ax2.legend(fontsize=6, loc='lower right'); ax3.legend(fontsize=6, loc='center right')
    fig.tight_layout()
    f = ff.ROOT / 'equipment' / UNITS[u]['folder'] / 'results' / 'fig_steps.png'
    fig.savefig(f, dpi=110)
    return str(f.relative_to(ff.ROOT))


def sensitivity(u, S, P):
    """R* and J_unit* at L0 (nominal disturbance) when one assumption is changed at a time."""
    inv = S['step3']['inventory']; d0 = P['D'][0]; L0 = P['losses']['L0']
    out = []
    def one(name, val, **chg):
        keep = {k: AV[k] for k in chg}
        P2 = dict(P)
        try:
            for k, v in chg.items(): AV[k] = v
            P2['T'] = AV['T_c_h'] * H_S
            inv2 = dict(inv, M=AV['M_over_F_s'] * inv['F'])
            L = L0        # the loss is the emissions-based mass rate: unchanged when every inventory scales together
            F = d0['F']; M = inv2['M']
            lim = ff.limits(u, F, M, L, P2['T'], Rphase=P['Rphase'], mmax=P['mmax'], msrc=P['msrc'])
            R = max(0.0, lim['inv_low'])
            J = ff.Jbar(d0['c'], R, F, M, P2['T'], P['direct'], d0['thf'])
            out.append(dict(case=name, value=val, R=R, J=J, note='all three inventories scaled together; L0 unchanged' if 'M_over_F_s' in chg else ''))
        finally:
            for k, v in keep.items(): AV[k] = v
    one('base', None)
    for v in (24.0, 720.0): one('T_c_h', v, T_c_h=v)
    for v in (300.0, 1200.0): one('M_over_F_s', v, M_over_F_s=v)
    for v in (0.002, 0.02): one('dM_tol', v, dM_tol=v)
    return out


def run(u):
    t0 = time.perf_counter()
    S = steps_1_3(u)
    S48, P = problem(u, S)
    S.update(S48)
    P['S7'] = S['step7']
    R9 = steps_9_11(u, S, P)
    S.update(R9)
    pol = policies(u, S, P)
    ctrl = control_loops(u, S, P)
    leak = leak_sim(u, S, P, ctrl)
    S['step12'] = dict(soc=pol, control=ctrl, leak=leak)
    S['sensitivity'] = sensitivity(u, S, P)
    S['figure'] = figure(u, S, R9, P, dict(leak=leak))
    S['assumptions'] = {k: dict(value=v[0], status=v[1], source=v[2]) for k, v in ff.A.items()}
    S['seconds'] = time.perf_counter() - t0
    out = ff.ROOT / 'equipment' / UNITS[u]['folder'] / 'results' / 'steps.json'
    out.write_text(json.dumps(jsonable(S), indent=1))
    return S


if __name__ == '__main__':
    for u in sys.argv[1:] or list(UNITS):
        S = run(u)
        print(u, 'done', round(S['seconds'], 1), 's')
