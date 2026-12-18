"""Compressor casing model for equipment 13-17 (steps 3, 8-11): the v10 equations for one casing, a dimensionless
compressor map, and the unit problem solved with IPOPT.

Model (same equations and numbers as model/v10, optim/mfc/mfc.py `comp`): Peng-Robinson; isentropic outlet
s(T2s, P2, z) = s(T1, P1, z); actual outlet h2 = h1 + (h2s - h1) / eta_s; shaft power W = F (h2 - h1);
motor electric power Pe = W / 0.97 (plant.MOTOR). Cost of electricity: plant.costs (fuel 9 USD/MMBtu, CO2
86.69 EUR/t, gas-turbine efficiency 0.42): 130.59 USD/h per MW shaft.

Volume flow at suction Q1 = F Z R T1 / P1. Polytropic head (Schultz 1962 with the correction factor f = 1):
n = ln(P2/P1) / ln(v1/v2), Hp = n/(n-1) (P2 v2 - P1 v1) per mole, divided by the molar mass for kJ/kg.

Map [ASUMSI]. No Snohvit compressor curve is public (CONTEXT section 6). A typical constant-speed curve of a
multistage centrifugal compressor is written in flow and head coefficients relative to the design point,
q = (Q1/Qd) / n, n = N/Nd (fan laws Q ~ N, H ~ N^2):
    H / (Hd n^2) = h(q) = 1 + A (1 - q) - B (1 - q)^2,   A = 0.35, B = 0.55
so the head rises 5.5 % from q = 1 to the surge point and falls 15 % at the stonewall point.
    surge at q_s = 0.70, stonewall (choke) at q_c = 1.30, both at every speed (lines H ~ Q^2 on the map).
Anchors: Qd = SATE 2007 Table 1 inlet volume flow of the train (36 / 42 / 42 m3/s for PR / LR / SR, applied
to the first casing of each train; the second casing of a train (PR HP section, SR2) has Qd scaled by the
v10 ratio of its suction volume to the train's first suction volume); the v10 mode I point sits at
N = 3600 rpm (inside SATE's "normal operating speed 3300-3800 rpm"), which sets Hd from h(q) at that point.
Surge control line at 10 % margin [ASUMSI, common practice]; speed range 3300-3800 rpm (SATE 2007).
The isentropic efficiency is kept at the v10 value along the map (no efficiency curve is public), so the
map adds speed, surge and stonewall limits but does not change W.
"""
import os, sys, pathlib, json
ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'model' / 'v10'))
import numpy as np
import casadi as ca
from basis import choose
choose('PR')
from optim.mfc import site, srk, eo
import plant

R = srk.R
MWc = np.array(srk.MW)
K0 = 273.15
CE = plant.costs(1.0, 0, [0, 1, 0, 0])['I']        # USD/h per MW shaft (130.59)
A_MAP, B_MAP, QS, QC, SM_MIN = 0.35, 0.55, 0.70, 1.30, 0.10
N_V10, N_MIN, N_MAX = 3600., 3300., 3800.
T2_MAX = 150. + K0                                   # [ASUMSI] discharge temperature limit
RUNS = pathlib.Path(__file__).resolve().parent / 'runs'


def hq(q):
    return 1 + A_MAP * (1 - q) - B_MAP * (1 - q) ** 2


def Zv(z, T, P):
    return float(eo.root_num(z, T, P * 1e5, 'V')[0])


def evaluate(z, T1, P1, F, P2, eta=plant.ETA):
    """Numeric casing state (site PR thermodynamics, same as v10). T in K, P in bar, F mol/s."""
    z = list(map(float, z))
    c = site.compress([(z, T1, P1 * 1e5, P2 * 1e5, eta)])[0]
    MW = float(MWc @ np.array(z))
    Z1, Z2 = Zv(z, T1, P1), Zv(z, c['T2'], P2)
    v1, v2 = Z1 * R * T1 / (P1 * 1e5), Z2 * R * c['T2'] / (P2 * 1e5)
    n = np.log(P2 / P1) / np.log(v1 / v2)
    Hp = n / (n - 1) * (P2 * 1e5 * v2 - P1 * 1e5 * v1) / MW          # kJ/kg (J/mol / g/mol)
    W = F * c['w'] / 1e6
    return dict(T1=T1, P1=P1, P2=P2, F=F, T2=c['T2'], T2s=c['T2s'], w_J_mol=c['w'], W_MW=W, Pe_MWe=W / plant.MOTOR,
                cost_USD_h=W * CE, Q1_m3_s=F * v1, Q2_m3_s=F * v2, m_kg_s=F * MW / 1000, MW=MW, Z1=Z1, Z2=Z2,
                n_poly=float(n), Hp_kJ_kg=float(Hp), eta_p=float(Hp * MW / c['w']), ratio=P2 / P1)


class Map:
    """Dimensionless map anchored at a v10 point (Q1, Hp) and a design flow Qd."""

    def __init__(self, Qd, Q0, H0, N0=N_V10):
        self.Qd = Qd
        q0 = Q0 / Qd                                 # at n = 1 (N0 = Nd)
        self.Nd = N0
        self.Hd = H0 / hq(q0)
        self.q0 = q0

    def speed(self, Q, H):
        """n = N/Nd with H = Hd n^2 h(Q / (Qd n)); bisection on n in [0.5, 1.5]."""
        f = lambda n: self.Hd * n * n * hq(Q / (self.Qd * n)) - H
        a, b = 0.5, 1.6
        if f(a) * f(b) > 0: return float('nan')
        for _ in range(80):
            m = 0.5 * (a + b)
            if f(a) * f(m) <= 0: b = m
            else: a = m
        return 0.5 * (a + b)

    def point(self, Q, H):
        n = self.speed(Q, H)
        q = Q / (self.Qd * n)
        return dict(n=n, N_rpm=n * self.Nd, q=q, surge_margin=1 - QS / q, choke_margin=QC / q - 1,
                    Q_surge=QS * self.Qd * n, Q_choke=QC * self.Qd * n)

    def lines(self, nmin=0.85, nmax=1.1, k=40):
        """Speed lines, surge and choke lines in (Q, H) for plotting."""
        ns = [N_MIN / self.Nd, 0.95, 1.0, 1.025, N_MAX / self.Nd]
        out = dict(speed={}, surge=[], choke=[], control=[])
        for n in ns:
            qs = np.linspace(QS, QC, k)
            out['speed'][f'{n * self.Nd:.0f}'] = [[float(q * self.Qd * n), float(self.Hd * n * n * hq(q))] for q in qs]
        for n in np.linspace(nmin, nmax, k):
            out['surge'].append([float(QS * self.Qd * n), float(self.Hd * n * n * hq(QS))])
            out['choke'].append([float(QC * self.Qd * n), float(self.Hd * n * n * hq(QC))])
            qc = QS / (1 - SM_MIN)
            out['control'].append([float(qc * self.Qd * n), float(self.Hd * n * n * hq(qc))])
        return out

    def to_json(self):
        return dict(Qd_m3_s=self.Qd, Hd_kJ_kg=self.Hd, Nd_rpm=self.Nd, q_v10=self.q0, A=A_MAP, B=B_MAP, q_surge=QS, q_choke=QC,
                    surge_margin_min=SM_MIN, N_range_rpm=[N_MIN, N_MAX], status='ASUMSI')


def flow_at_speed(mp, z, T1, P1, P2, n, eta=plant.ETA):
    """Molar flow the casing passes at speed n between P1 and P2 (head fixed by the pressures)."""
    e = evaluate(z, T1, P1, 1.0, P2, eta)
    H = e['Hp_kJ_kg']
    # H = Hd n^2 h(q): solve for q on the stable branch q in [QS, QC]
    a, b = QS * 0.8, QC * 1.2
    f = lambda q: mp.Hd * n * n * hq(q) - H
    if f(a) * f(b) > 0: return float('nan')
    for _ in range(80):
        m = 0.5 * (a + b)
        if f(a) * f(m) <= 0: b = m
        else: a = m
    q = 0.5 * (a + b)
    Q = q * mp.Qd * n
    v1 = e['Q1_m3_s']                                 # per mol/s
    return Q / v1


# ---------------------------------------------------------------------------------------------- unit NLP
def unit_nlp(z, T1, P1, F, P2_0, P2_lb, P2_ub, price, mp, Wmax=None, W_other=0.0, P2_fix_max=None, eta=plant.ETA,
             inlet=None):
    """IPOPT unit problem on the casing's own DOF (discharge pressure P2, equivalently speed through the map):
        min  CE W(P2) + price(P2)      price(P2) = sum_k c_k (P2 - P2*)^k (interface price, from v10)
        s.t. W + W_other <= Wmax (motor at shaft rating), surge margin >= 0.10, choke, 3300 <= N <= 3800 rpm,
             T2 <= T2_MAX, P2 <= P2_fix_max (SR discharge 60 bar).
    inlet: optional linear inlet response {'F': dF/dP2, 'P1': dP1/dP2, 'T1': dT1/dP2} (price-consistent variant:
    the inlet set by the rest of the plant follows P2 as in v10)."""
    nlp = eo.NLP()
    z = list(map(float, z))
    P2 = nlp.var('P2', P2_0, P2_lb, P2_ub)
    d = P2 - price['x0']
    Fx, P1x, T1x = F, P1, T1
    if inlet:
        Fx = F + inlet.get('F', 0.0) * d; P1x = P1 + inlet.get('P1', 0.0) * d; T1x = T1 + inlet.get('T1', 0.0) * d
    e0 = evaluate(z, T1, P1, F, P2_0, eta)
    s1 = eo.state(nlp, 'in', z, T1x, P1x * 1e5, 'V', {'u': eo.root_num(z, T1, P1 * 1e5, 'V')[1]})
    T2s = nlp.var('T2s', e0['T2s'], 100, 700); T2 = nlp.var('T2', e0['T2'], 100, 700)
    s2s = eo.state(nlp, 'is', z, T2s, P2 * 1e5, 'V', {'u': eo.root_num(z, e0['T2s'], P2_0 * 1e5, 'V')[1]})
    s2 = eo.state(nlp, 'out', z, T2, P2 * 1e5, 'V', {'u': eo.root_num(z, e0['T2'], P2_0 * 1e5, 'V')[1]})
    nlp.eq(s2s['s'] - s1['s'], 'isentropic')
    nlp.eq((s2['h'] - s1['h'] - (s2s['h'] - s1['h']) / eta) / 1e3, 'eta')
    W = Fx * (s2['h'] - s1['h']) / 1e6
    MW = float(MWc @ np.array(z))
    v1 = s1['Z'] * R * T1x / (P1x * 1e5); v2 = s2['Z'] * R * T2 / (P2 * 1e5)
    npoly = ca.log(P2 / P1x) / ca.log(v1 / v2)
    Hp = npoly / (npoly - 1) * (P2 * 1e5 * v2 - P1x * 1e5 * v1) / MW
    Q1 = Fx * v1
    n = nlp.var('n', 1.0, 0.5, 1.6)
    q = Q1 / (mp.Qd * n)
    nlp.eq(Hp / mp.Hd - n * n * (1 + A_MAP * (1 - q) - B_MAP * (1 - q) ** 2), 'map')
    g = {}
    nlp.ineq(1 - QS / q, SM_MIN, np.inf, 'surge'); g['surge'] = 1 - QS / q
    nlp.ineq(q, -np.inf, QC, 'choke'); g['choke'] = q
    nlp.ineq(n * mp.Nd, N_MIN, N_MAX, 'speed'); g['speed'] = n * mp.Nd
    nlp.ineq(T2, -np.inf, T2_MAX, 'T2max'); g['T2max'] = T2
    if Wmax is not None:
        nlp.ineq(W + W_other, -np.inf, Wmax, 'motor'); g['motor'] = W + W_other
    if P2_fix_max is not None:
        nlp.ineq(P2, -np.inf, P2_fix_max, 'Pmax'); g['Pmax'] = P2
    pr = sum(c * d ** (k + 1) for k, c in enumerate(price['c']))
    nlp.f = CE * W + pr
    st = nlp.solve({'ipopt.print_level': 0, 'print_time': 0, 'ipopt.sb': 'yes'})
    lam = None
    out = dict(status=st, P2=float(nlp.value(P2)[0]), J=float(nlp.value(nlp.f)[0]), W_MW=float(nlp.value(W)[0]),
               cost_power=float(nlp.value(CE * W)[0]), price=float(nlp.value(pr)[0]), T2=float(nlp.value(T2)[0]),
               n=float(nlp.value(n)[0]), N_rpm=float(nlp.value(n)[0]) * mp.Nd, q=float(nlp.value(q)[0]),
               surge_margin=float(nlp.value(1 - QS / q)[0]), Hp=float(nlp.value(Hp)[0]), Q1=float(nlp.value(Q1)[0]),
               F=float(nlp.value(Fx)[0]) if inlet else float(F))
    # active constraints (within 1e-6 relative)
    act = []
    for i, nm in enumerate(nlp.gname):
        if nm in ('surge', 'choke', 'speed', 'T2max', 'motor', 'Pmax'):
            v = float(nlp.value(nlp.g[i])[0])
            for lim in (nlp.lbg[i], nlp.ubg[i]):
                if np.isfinite(lim) and abs(v - lim) <= 1e-6 * max(1, abs(lim)): act.append(nm)
    if abs(out['P2'] - P2_lb) < 1e-6: act.append('P2_lb')
    if abs(out['P2'] - P2_ub) < 1e-6: act.append('P2_ub')
    out['active'] = act
    return out


def fit(xs, ys, x0, deg=2):
    """Polynomial in (x - x0) through the points; returns coefficients [c1, c2, ...] without the constant and the
    constant itself, plus the slope at x0 (local price) and the rms residual."""
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    c = np.polyfit(xs - x0, ys, deg)[::-1]            # c0, c1, c2
    res = ys - np.polyval(c[::-1], xs - x0)
    return dict(c0=float(c[0]), c=[float(v) for v in c[1:]], slope=float(c[1]), curv=float(2 * c[2]) if deg >= 2 else 0.0,
                rms=float(np.sqrt(np.mean(res ** 2))), n=len(xs))
