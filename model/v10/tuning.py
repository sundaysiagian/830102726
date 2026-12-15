"""PI tuning for a first-order-plus-time-delay (FOPTD) model: SIMC and Ziegler-Nichols.

Model:  y(s)/u(s) = k exp(-theta s) / (tau s + 1)
SIMC (Skogestad 2003, J. Process Control 13, 291-309):
    Kc = tau / (k (tauc + theta)),  tauI = min(tau, 4 (tauc + theta)),  tauc = theta for tight control.
Ziegler-Nichols (1942), closed-loop (ultimate gain) rule for PI:
    Kc = 0.45 Ku,  tauI = Pu / 1.2,
    with Ku, Pu the gain and period at which the loop under P control oscillates (phase -180 deg).
Robustness: maximum sensitivity Ms = max |1/(1+L)|, gain and phase margin, on a frequency grid.
Simulation: Euler, the delay as a buffer; setpoint step at t = 0, input disturbance step later.
"""
import numpy as np


def simc_pi(k, tau, theta, tauc=None):
    tauc = theta if tauc is None else tauc
    return tau / (k * (tauc + theta)), min(tau, 4 * (tauc + theta))


def ultimate(k, tau, theta):
    """Ku and Pu of a FOPTD under P control: phase(L) = -pi at w180."""
    lo, hi = 1e-6, np.pi / theta
    for _ in range(200):
        w = 0.5 * (lo + hi)
        ph = np.arctan(w * tau) + w * theta
        lo, hi = (w, hi) if ph < np.pi else (lo, w)
    w = 0.5 * (lo + hi)
    return np.sqrt(1 + (w * tau) ** 2) / abs(k), 2 * np.pi / w


def zn_pi(k, tau, theta):
    Ku, Pu = ultimate(k, tau, theta)
    return 0.45 * Ku * np.sign(k), Pu / 1.2          # controller gain carries the process gain's sign


def margins(k, tau, theta, Kc, tauI):
    w = np.logspace(-6, 3, 200000) / theta
    s = 1j * w
    L = k * np.exp(-theta * s) / (tau * s + 1) * Kc * (1 + 1 / (tauI * s))
    Ms = float(np.max(np.abs(1 / (1 + L))))
    ph = np.unwrap(np.angle(L))
    i180 = np.argmax(ph <= -np.pi)
    GM = float(1 / abs(L[i180])) if i180 > 0 else np.inf
    ic = np.argmax(np.abs(L) <= 1)
    PM = float(np.degrees(np.pi + ph[ic])) if ic > 0 else np.nan
    return dict(Ms=Ms, GM=GM, PM=PM)


def simulate(k, tau, theta, Kc, tauI, t_end, d_at=None, d_size=1.0, sp=1.0, dt=None):
    """Setpoint step sp at t=0; input disturbance d_size (in u units) at d_at. Returns t, y, u."""
    dt = min(theta, tau) / 200 if dt is None else dt
    n = int(t_end / dt) + 1
    nd = max(int(round(theta / dt)), 0)
    t = np.arange(n) * dt
    y = np.zeros(n); u = np.zeros(n); buf = np.zeros(nd + 1); I = 0.0
    d_at = 0.5 * t_end if d_at is None else d_at
    for i in range(1, n):
        e = sp - y[i - 1]
        I += e * dt
        u[i] = Kc * (e + I / tauI)
        uin = u[i] + (d_size if t[i] >= d_at else 0.0)
        buf = np.roll(buf, -1); buf[-1] = uin
        ud = buf[0] if nd > 0 else uin
        y[i] = y[i - 1] + dt * (k * ud - y[i - 1]) / tau
    return t, y, u


def score(t, y, sp, d_at):
    e = sp - y
    dt = t[1] - t[0]
    a, b = t < d_at, t >= d_at
    over = float(max(0.0, (y[a].max() - sp) / sp * 100)) if sp else 0.0
    return dict(IAE_sp=float(np.sum(np.abs(e[a])) * dt), IAE_d=float(np.sum(np.abs(e[b])) * dt), overshoot_pct=over)


def compare(k, tau, theta, t_end=None):
    """Both tunings on one model: settings, robustness, and closed-loop scores."""
    t_end = t_end or 40 * theta + 8 * tau
    out = {}
    for name, (Kc, tI) in (('SIMC', simc_pi(k, tau, theta)), ('ZN', zn_pi(k, tau, theta))):
        t, y, u = simulate(k, tau, theta, Kc, tI, t_end, d_at=t_end / 2, d_size=-1.0 / k)
        out[name] = dict(Kc=Kc, tauI=tI, **margins(k, tau, theta, Kc, tI), **score(t, y, 1.0, t_end / 2),
                         t=t, y=y, u=u)
    return out


if __name__ == '__main__':
    for k, tau, theta in ((1.0, 1.0, 0.1), (1.0, 1.0, 1.0), (2.0, 20.0, 2.0)):
        r = compare(k, tau, theta)
        print(f'k {k}, tau {tau}, theta {theta}')
        for n, v in r.items():
            print(f'  {n:4s} Kc {v["Kc"]:.3f} tauI {v["tauI"]:.3f}  Ms {v["Ms"]:.2f} GM {v["GM"]:.2f} PM {v["PM"]:.0f}  '
                  f'IAE sp {v["IAE_sp"]:.3f} d {v["IAE_d"]:.3f}  overshoot {v["overshoot_pct"]:.0f} %')
