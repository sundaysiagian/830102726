"""Shared model of the three ratio-control units FF-1 + rv-1, FF-2 + rv-2, FF-3 + rv-27 (equipment 10, 11, 12).

Each unit: one make-up valve from a source stream into a refrigerant loop; the loop circulation is the wild flow.
Steps 1-2 take every stream from the plant stream map (equipment/00-plant-map/stream_map.json, v10 mode I, PR),
so the inlet of each unit is its neighbour's outlet. Step 3 is three sub-models:
  valve      IEC 60534-2-1 sizing equations (liquid: choked-flow limit FL, FF; gas: expansion factor Y, xT),
             equal-percentage installed characteristic Kv(u) = Kv_max Rv^(u-1);
  mixing     component and enthalpy balance at the injection point, PH flash (Peng-Robinson, the v10 site
             flash): outlet T and phase;
  inventory  dM/dt = m - L - b,  M dx/dt = m (z - x)  (loss L and withdrawal b at the loop composition), so at
             constant M:  x(t) = z + (x0 - z) exp(-R F t / M),  theta(t) = 1 - exp(-R F t / M).
The unit cost (step 7) is the plant cost change of v10 with the loop composition moved by the make-up,
dJ*(theta), every other operating DOF re-optimised (equipment/06 make-up runs, plus the seawater points of
v10_seawater.py), averaged over the composition cycle T_c, plus (FF-3 only) the price of the superheat taken
from the PR LP suction by the injected liquid.
All units: mol/s, bar a, degC unless stated; costs USD/h. Peng-Robinson only (choose('PR'))."""
import json, math, pathlib, sys
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[3]
V10 = ROOT / 'model' / 'v10'
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(V10)); sys.path.insert(0, str(ROOT / 'equipment' / 'tools'))
from basis import site, srk, choose  # noqa: E402
choose('PR')
MWc = np.array(srk.MW)                      # g/mol, N2 C1 C2 C3
PCc = np.array(srk.Pc)                      # Pa
COMP = ['N2', 'C1', 'C2', 'C3']
K0 = 273.15


def rjson(name):
    return json.loads((V10 / 'results' / f'{name}.json').read_text())


SM = json.loads((ROOT / 'equipment' / '00-plant-map' / 'stream_map.json').read_text())
ST = {s['id']: s for s in SM['streams']}
REL = rjson('mode_I_released')
MAKEUP = rjson('composition_makeup')
DIST = rjson('composition_dist_0')['rows'] + rjson('composition_dist_1')['rows']
RAT = rjson('ratios')
DYN = rjson('dynamics')['loops']
SHADOW = rjson('loop_pr_base')['shadow']
SWF = HERE / 'results' / 'v10_seawater.json'
SW = json.loads(SWF.read_text()) if SWF.exists() else None
SWFF = HERE / 'results' / 'v10_seawater_fill.json'
SWFILL = json.loads(SWFF.read_text()) if SWFF.exists() else None
J0 = REL['r']['J']
F0 = REL['r']['F']

# ------------------------------------------------------------------ assumptions and sourced constants
# value, status (Confirmed / Partial / Not yet), source
A = {
    'M_over_F_s': (600.0, 'Not yet', '[ASUMSI] loop inventory = 600 s of circulation (model/v10/ratios.py); no public inventory for Hammerfest (context/research/2026-12-16-hammerfest-assumptions.md, notes)'),
    'emis_kg_h': ((164.64 + 22.92) * 1000 / 8760, 'Partial', 'Equinor, Årsrapport 2024 til Miljødirektoratet, Hammerfest LNG, ch. 7, p. 7 (papers/equinor-2024-arsrapport-hammerfest-lng.pdf): cold vent + diffuse 164.64 t/y CH4 and 22.92 t/y nmVOC for the whole plant; used as an upper bound of the refrigerant losses'),
    'loss_share': ('by inventory mass', 'Not yet', '[ASUMSI] whole-plant cold vent and diffuse emissions split over the three loops in proportion to their inventory mass'),
    'leak_kg': (9278.0, 'Confirmed', 'Havtil (2024), report 2023/809, p. 27: "Estimert total lekkasjemengde: 9278 kg" (SR circuit, 31 May 2023)'),
    'leak_rate_kg_s': (0.88, 'Confirmed', 'Havtil (2024), report 2023/809, p. 27: initial rate 0.77 kg/s, maximum 0.88 kg/s'),
    'm_max_kg_s': (1.0, 'Not yet', '[ASUMSI] valve sized to pass 1 kg/s fully open: covers the largest sourced loss rate (0.88 kg/s, Havtil 2024 p. 27)'),
    'Rv': (50.0, 'Not yet', '[ASUMSI] inherent rangeability 50 of an equal-percentage globe valve (typical value, no plant source)'),
    'FL': (0.9, 'Not yet', '[ASUMSI] liquid pressure-recovery factor (model/v10/ratios.py)'),
    'xT': (0.7, 'Not yet', '[ASUMSI] pressure-differential ratio factor (model/v10/ratios.py)'),
    'gamma': (1.3, 'Not yet', '[ASUMSI] isentropic exponent of the NG make-up for the gas sizing (model/v10/ratios.py)'),
    'T_c_h': (168.0, 'Not yet', '[ASUMSI] composition cycle: the loop composition is brought back by component make-up and vent/drain once a week (CONTEXT 9; context/research/2026-12-16-hammerfest-assumptions.md A4)'),
    'dM_tol': (0.005, 'Not yet', '[ASUMSI] inventory band at the end of a cycle: +-0.5 % of the loop inventory, read on the receiver/accumulator level'),
    'dz_max': (0.1, 'Partial', 'Composition bound +-0.1 mole fraction around the base (CONTEXT 14.5; PLAN 0)'),
    'r_max_h': (0.005, 'Not yet', '[ASUMSI] composition rate limit 0.005 mol/mol per hour: over the fast-layer settling time (about 10 min) the composition moves < 0.001; B100 rev 2 promises a rate limit without a value (course/notes/00_B100_digest.md)'),
    'src_frac': (0.01, 'Not yet', '[ASUMSI] source availability: make-up at most 1 % of the source stream flow'),
    'noise_flow': (0.01, 'Partial', 'Flow measurement error 1 % (Verheyleweghen & Jaeschke level, CONTEXT 5)'),
    'noise_x': (0.001, 'Not yet', '[ASUMSI] process GC error 0.001 mol/mol on the key component'),
    'noise_level': (0.01, 'Not yet', '[ASUMSI] level error 1 % of span; span = 2 x the inventory band'),
    'gc_delay_s': (600.0, 'Not yet', '[ASUMSI] analyser dead time: 5 min GC cycle + 5 min sample line'),
    'tau_valve_s': (3.0, 'Not yet', '[ASUMSI] valve actuator + flow transmitter lag'),
    'theta_valve_s': (1.0, 'Not yet', '[ASUMSI] flow-loop dead time'),
    'S27_state': ((118.15, 10.0), 'Not yet', '[ASUMSI] System 27 source: liquid at -155 degC, 10 bar (model/v10/ratios.py: "Hypothetical source ONLY"); stream map S33 has no state'),
}
AV = {k: v[0] for k, v in A.items()}

UNITS = {
    'FF-1': dict(folder='10-ff1', valve='rv-1', loop='lr', take='S04', src='S05', after='S06', inj='S42', wild='S47',
                 nxt='lchx (tube LR)', key='C1', title='FF-1 + rv-1: NG make-up into the LR loop at the liquefaction SWHE'),
    'FF-2': dict(folder='11-ff2', valve='rv-2', loop='sr', take='S07', src='S08', after='S09', inj='S55', wild='S62',
                 nxt='schx (tube SR)', key='C1', title='FF-2 + rv-2: liquefied NG make-up into the SR loop at the subcooling SWHE'),
    'FF-3': dict(folder='12-ff3', valve='rv-27', loop='pr', take=None, src='S33', after='S34', inj='S31', wild='S11',
                 nxt='pr-sd-lp -> pr-k1', key='C1', title='FF-3 + rv-27: make-up "from System 27" into the PR loop (LP vapour header)'),
}


def Floop(loop, F):
    return F['pr1'] + F['pr2'] if loop == 'pr' else F[loop]


# ------------------------------------------------------------------ thermodynamics (site flash, PR)
def flash(z, T_C, P_bar):
    r = site.flash([(list(map(float, z)), T_C + K0, P_bar * 1e5)])[0]
    return r


def ph(z, P_bar, H):
    return site.ph([(list(map(float, z)), P_bar * 1e5, float(H))])[0]


def rho(z, T_C, P_bar, phase):
    v = site.call('volume', pts=[[list(map(float, z)), T_C + K0, P_bar * 1e5, phase]])[0]
    return float(MWc @ np.asarray(z) / 1000 / v)


def mw(z):
    return float(MWc @ np.asarray(z))


def dew_C(z, P_bar):
    return site.dew([(list(map(float, z)), P_bar * 1e5)])[0] - K0


def bub_C(z, P_bar):
    b = site.bub([(list(map(float, z)), P_bar * 1e5)])[0]
    return None if b is None else b - K0


def pv_bar(z, T_C, lo=0.05, hi=50.0):
    """Bubble pressure at T (log bisection on the bubble temperature, which rises with P); None if not bracketed."""
    def f(P):
        try:
            b = bub_C(z, P)
        except Exception:
            return None
        return b - T_C if b is not None and np.isfinite(b) else None
    fl, fh = f(lo), f(hi)
    if fl is None or fh is None or fl > 0 or fh < 0: return None
    for _ in range(50):
        mid = math.sqrt(lo * hi); fm = f(mid)
        if fm is None: return None
        if fm < 0: lo = mid
        else: hi = mid
    return math.sqrt(lo * hi)


# ------------------------------------------------------------------ streams (steps 1-2)
def source_state(u):
    U = UNITS[u]
    if u == 'FF-3':
        T_K, P = AV['S27_state']
        return dict(id='S33', z=REL['p']['zS27'], T=T_K - K0, P=P, F=0.0, note='state [ASUMSI]; composition = v10 feed without N2 (basis.S27)')
    s = ST[U['src']]
    return dict(id=s['id'], z=s['z'], T=s['T'], P=s['P'], F=s['F'], phase=s['phase'])


def loop_state(u):
    s = ST[UNITS[u]['inj']]
    return dict(id=s['id'], z=s['z'], T=s['T'], P=s['P'], F=s['F'], phase=s['phase'], vf=s.get('vf'))


def stream_row(sid):
    s = ST[sid]
    return {k: s.get(k) for k in ('id', 'name', 'from_', 'to', 'F', 'T', 'P', 'phase', 'vf', 'z', 'm', 'MW', 'note')}


# ------------------------------------------------------------------ valve (step 3a)
def valve_props(u):
    s = source_state(u)
    f = flash(s['z'], s['T'], s['P'])
    ph_ = f['phase']
    r1 = rho(s['z'], s['T'], s['P'], 'L' if ph_ == 'L' else 'V')
    pv = pv_bar(s['z'], s['T']) if ph_ == 'L' else None
    pc = float(np.asarray(s['z']) @ PCc) / 1e5
    return dict(phase=ph_, rho=r1, pv=pv, pc=pc, H=f['H'], P1=s['P'], P2=loop_state(u)['P'], T1=s['T'], z=s['z'], MW=mw(s['z']))


def valve_flow(Kv, vp, P2=None):
    """Mass flow (kg/s) through Kv (m3/h at 1 bar water) from vp (valve_props). IEC 60534-2-1."""
    P1 = vp['P1']; P2 = vp['P2'] if P2 is None else P2
    dP = max(P1 - P2, 0.0)
    if vp['phase'] == 'L':
        FF = 0.96 - 0.28 * math.sqrt(vp['pv'] / vp['pc']) if vp['pv'] else 0.96
        dPch = AV['FL'] ** 2 * (P1 - FF * (vp['pv'] or 0.0))
        dPe = min(dP, dPch)
        Q = Kv * math.sqrt(dPe / (vp['rho'] / 1000.0))          # m3/h
        return Q * vp['rho'] / 3600.0, dict(dP=dP, dP_choked=dPch, choked=dP >= dPch, FF=FF)
    Fg = AV['gamma'] / 1.4
    x = min(dP / P1, Fg * AV['xT'])
    Y = 1 - x / (3 * Fg * AV['xT'])
    W = 27.3 * Kv * Y * math.sqrt(x * P1 * vp['rho'])           # kg/h, N6 = 27.3 (Kv, bar, kg/m3)
    return W / 3600.0, dict(dP=dP, x=dP / P1, x_choked=Fg * AV['xT'], choked=dP / P1 >= Fg * AV['xT'], Y=Y)


def Kv_of_u(Kvmax, uo):
    return 0.0 if uo <= 0 else Kvmax * AV['Rv'] ** (uo - 1.0)


def valve_design(u):
    vp = valve_props(u)
    w1, _ = valve_flow(1.0, vp)
    Kvmax = AV['m_max_kg_s'] / w1
    return vp, Kvmax


def opening_for(m_mol_s, vp, Kvmax):
    """Opening (0-1) that passes m (mol/s) at the design dP; None if below the controllable range or above max."""
    w = m_mol_s * vp['MW'] / 1000
    Kv = w / valve_flow(1.0, vp)[0]
    if Kv > Kvmax * (1 + 1e-12): return None
    if Kv < Kvmax / AV['Rv']: return 0.0
    return 1 + math.log(Kv / Kvmax) / math.log(AV['Rv'])


# ------------------------------------------------------------------ mixing at the injection (step 3b)
def after_valve(u):
    s = source_state(u); L = loop_state(u)
    f = flash(s['z'], s['T'], s['P'])
    o = ph(s['z'], L['P'], f['H'])
    return dict(z=s['z'], P=L['P'], T=o['T'] - K0, phase=o['phase'], beta=o.get('beta'), H=f['H'])


def mix_at(u, m, zsrc=None):
    """Loop stream at the injection plus m mol/s of the throttled make-up; returns T, phase, superheat (vapour)."""
    L = loop_state(u); a = after_valve(u)
    zs = np.asarray(a['z'] if zsrc is None else zsrc)
    fl = flash(L['z'], L['T'], L['P'])
    F = L['F']
    z = (F * np.asarray(L['z']) + m * zs) / (F + m)
    H = (F * fl['H'] + m * a['H']) / (F + m)
    o = ph(z, L['P'], H)
    r = dict(m=m, R=m / Floop(UNITS[u]['loop'], F0), z=z.tolist(), T=o['T'] - K0, phase=o['phase'], beta=o.get('beta'))
    if o['phase'] == 'V':
        r['superheat'] = r['T'] - dew_C(z, L['P'])
    if o['phase'] == 'L':
        r['subcool'] = bub_C(z, L['P']) - r['T']
    return r


# ------------------------------------------------------------------ cost dJ*(theta) (step 7)
def good(p):
    if not p or not p.get('ok'): return False
    if p.get('valid'): return True
    return not p.get('mismatch') and abs(p.get('dW_kW', 9)) < 1 and p.get('prLiq') == '2P'


def makeup_dir(u):
    return [r for r in MAKEUP['directions'] if r['tag'] == u][0]


EXT = [json.loads(f_.read_text()) for f_ in (HERE / 'results' / 'v10_extend.json', HERE / 'results' / 'v10_extend_fine.json') if f_.exists()]


def extend_points(u, rejected=False):
    """v10 points beyond equipment/06 (v10_extend*.json); rejected=True gives the solved points that fail the
    site-flash check (phase mismatch), which are reported but not used."""
    out = []
    for E in EXT:
        for r in E['directions']:
            if r['tag'] != u: continue
            for p in r['points']:
                if p.get('ok') and (good(p) != rejected):
                    out.append((p['theta'], p['J'] - E['nominal']['J']) + ((p.get('mismatch'),) if rejected else ()))
    return sorted(set(out) if not rejected else out, key=lambda x: x[0])


def nominal_points(u):
    """v10 points of the make-up direction: equipment/06 (theta <= 0.04) and v10_extend.json beyond 0.04."""
    r = makeup_dir(u)
    pts = [(0.0, 0.0)] + [(p['theta'], p['J'] - MAKEUP['nominal']['J']) for p in r['points'] if good(p)]
    tmax = max(p[0] for p in pts)
    return pts + [p for p in extend_points(u) if p[0] > tmax + 1e-12]


def fit(pts, deg=2):
    """Polynomial through the origin, dJ = sum_k c_k theta^k (k = 1..deg), least squares on the relative error
    (weights 1/|dJ|) so that the small-theta points, where the optimum lies, are kept. Returns c and the largest
    relative residual."""
    th = np.array([p[0] for p in pts if p[0] > 0]); y = np.array([p[1] for p in pts if p[0] > 0])
    w = 1 / np.maximum(np.abs(y), 1e-3)
    X = np.vstack([th ** k for k in range(1, deg + 1)]).T
    c, *_ = np.linalg.lstsq(X * w[:, None], y * w, rcond=None)
    res = (y - X @ c) * w
    return c.tolist(), float(np.max(np.abs(res)))


def dist_row(tag):
    q = [r for r in DIST if r['tag'] == tag]
    return q[0] if q else None


def disturbances(u):
    """Disturbance set of the unit: (tag, label, F_wild, cost coefficients, source composition shift, loss factor)."""
    U = UNITS[u]; c = U['loop']
    pn = nominal_points(u)
    cn, resn = fit(pn, 4 if max(p[0] for p in pn) > 0.05 else 3)
    s0 = dist_row('nominal')['dJdtheta_per_0p1pct'][u]
    thf = max(p[0] for p in nominal_points(u))
    out = [dict(tag='nominal', label='nominal (seawater 6 degC, Tsw 12)', F=Floop(c, F0), c=cn, fit_res=resn, src='make-up runs (equipment/06) and v10_extend.json')]
    if SW:
        for case in SW['cases']:
            b = case['base']
            fill = [r for r in (SWFILL or {}).get('cases', []) if r['Tsw'] == case['Tsw']]
            fill = fill[0] if fill else None
            if not b.get('ok') and fill and fill['base'].get('ok'): b = fill['base']
            lab = f'seawater {case["Tsw"] - 6} degC (Tsw {case["Tsw"]})'
            if not b.get('ok'):
                out.append(dict(tag=f'Tsw{case["Tsw"]}', label=lab, F=None, c=None, src='v10_seawater: base not solved'))
                continue
            pts = [(0.0, 0.0)] + [(p['theta'], p['J'] - b['J']) for p in case.get('points', []) if p['tag'] == u and good(p)]
            src = 'v10_seawater.json (continuation in Tsw at the base composition, then theta)'
            if fill and fill.get('base_walk', {}).get('ok'):
                bw = fill['base_walk']['J']
                q = [(p['theta'], p['J'] - bw) for p in fill['points'] if p['tag'] == u and good(p)]
                if q:
                    pts += q; src = 'v10_seawater_fill.json (theta at Tsw 12, then continuation in Tsw at fixed composition; difference to the base on the same path)'
            if len(pts) < 2:
                out.append(dict(tag=f'Tsw{case["Tsw"]}', label=lab, F=Floop(c, b['F']), c=None, src='theta points not solved'))
                continue
            ratios = [y / dJ(cn, th) for th, y in pts[1:]]
            sc = float(np.mean(ratios)); cc = [v * sc for v in cn]
            src += f'; nominal curve scaled by {sc:.3f} (ratios ' + ', '.join(f'{r_:.3f}' for r_ in ratios) + ')'
            out.append(dict(tag=f'Tsw{case["Tsw"]}', label=lab, F=Floop(c, b['F']), c=cc, pts=pts, scale=sc, src=src))
    for tag, label in (('feed-5', 'feed flow -5 %'), ('feed+5', 'feed flow +5 %'), ('N2-0.5', 'feed N2 -0.5 %-point'), ('N2+0.5', 'feed N2 +0.5 %-point')):
        r = dist_row(tag)
        s = r['dJdtheta_per_0p1pct'][u] if r else None
        if s is None: continue
        out.append(dict(tag=tag, label=label, F=Floop(c, r['base']['F']), c=[v * s / s0 for v in cn], scale=s / s0,
                        src='composition_dist (equipment/06): slope at theta 0.25 %, curve scaled'))
    for d in out: d['thf'] = thf
    return out


def dJ(c, theta, thf=None):
    """Fitted cost curve; beyond thf (largest v10 point) continued along its tangent (no v10 point there)."""
    def poly(t): return sum(ck * t ** (k + 1) for k, ck in enumerate(c))
    if thf is None: return poly(theta)
    slope = sum((k + 1) * ck * thf ** k for k, ck in enumerate(c))
    th = np.asarray(theta, float)
    out = np.where(th <= thf, poly(np.minimum(th, thf)), poly(thf) + slope * (th - thf))
    return float(out) if out.ndim == 0 else out


def dJ_ca(c, theta, thf):
    import casadi as ca
    poly = lambda t: sum(ck * t ** (k + 1) for k, ck in enumerate(c))
    slope = sum((k + 1) * ck * thf ** k for k, ck in enumerate(c))
    return ca.if_else(theta <= thf, poly(theta), poly(thf) + slope * (theta - thf))


# ------------------------------------------------------------------ inventory and cycle average (steps 3c, 7)
def inventory(u):
    c = UNITS[u]['loop']
    F = Floop(c, F0)
    M = AV['M_over_F_s'] * F
    x0 = np.asarray(REL['p'][c]['z'])
    return dict(F=F, M=M, x0=x0.tolist(), MW=mw(x0), mass_t=M * mw(x0) / 1e6)


def loss_rates():
    """Nominal inventory loss L0 (mol/s) per loop: whole-plant cold vent + diffuse split by inventory mass."""
    inv = {u: inventory(u) for u in UNITS}
    tot = sum(v['mass_t'] for v in inv.values())
    out = {}
    for u, v in inv.items():
        kg_h = AV['emis_kg_h'] * v['mass_t'] / tot
        out[u] = dict(kg_h=kg_h, mol_s=kg_h / 3600 / (v['MW'] / 1000), share=v['mass_t'] / tot)
    return out


GL_X, GL_W = np.polynomial.legendre.leggauss(24)


def theta_t(R, F, M, t):
    return 1 - np.exp(-R * F * t / M)


def Jbar(c, R, F, M, T, direct=0.0, thf=None):
    """Cycle-average cost: (1/T) int_0^T dJ*(theta(t)) dt + direct cost per unit R (USD/h per unit R) * R."""
    t = 0.5 * T * (GL_X + 1)
    th = theta_t(R, F, M, t)
    return float(0.5 * np.sum(GL_W * dJ(c, th, thf))) + direct * R


def dzmax(u, zsrc=None):
    c = UNITS[u]['loop']
    x0 = np.asarray(REL['p'][c]['z']); z = np.asarray(makeup_dir(u)['direction'] if zsrc is None else zsrc)
    return float(np.max(np.abs(z - x0)))


def limits(u, F, M, L, T, Rphase=None, mmax=None, msrc=None, zsrc=None):
    """Constraint lines on R (each a bound R <= or R >=)."""
    dz = dzmax(u, zsrc)
    th_max = AV['dz_max'] / dz
    out = dict(
        inv_low=(L * T - AV['dM_tol'] * M) / (F * T),       # R >= : inventory at the lower band limit at the end of the cycle
        inv_high=(L * T + AV['dM_tol'] * M) / (F * T),      # R <= : no outlet: inventory at most the upper band limit
        valve=mmax / F if mmax else None,                    # R <= : valve fully open
        source=msrc / F if msrc else None,                   # R <= : source availability
        comp=-math.log(1 - th_max) * M / (F * T) if th_max < 1 else None,   # R <= : |x - x0| <= 0.1 at the end of the cycle
        rate=AV['r_max_h'] / 3600 * M / (F * dz),          # R <= : |dx/dt| <= r_max at the start
        phase=Rphase)                                        # R <= : phase at the injection
    return out
