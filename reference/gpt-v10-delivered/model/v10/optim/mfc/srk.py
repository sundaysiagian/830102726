"""SRK equation of state for N2/C1/C2/C3, written for CasADi (equation-oriented).

Constants are identical to src/thermo.js (the site's model), so both models describe the
same fluid. Phase handling follows the complementarity formulation for equation-oriented
flashes: per mole of mixture, liquid and vapour fractions vL, vV with compositions x, y,
equilibrium y_i = beta * K_i * x_i, and beta - 1 = sV - sL with 0 <= vL _|_ sL >= 0 and
0 <= vV _|_ sV >= 0. Two-phase: beta = 1 (true equilibrium). One phase: the absent phase has
zero amount and a fictitious composition, so the same equations hold across phase changes.
Cubic root selection: f'(Z) >= 0 for both roots, f''(Z) <= 0 for liquid, >= 0 for vapour.
"""
import casadi as ca
import numpy as np

R = 8.314462618
Tc = [126.192, 190.564, 305.322, 369.89]
Pc = [33.958e5, 45.992e5, 48.722e5, 42.512e5]
w = [0.0372, 0.01142, 0.099, 0.1521]
MW = [28.0134, 16.0428, 30.069, 44.0956]
CP0 = [[3.493808, 1.254076e-4, -6.994369e-7, 1.089926e-9, 6.370622e-13],
       [3.932405, 2.441908e-3, -2.681012e-5, 1.042929e-7, -9.430338e-11],
       [3.803278, 4.02889e-3, 2.395079e-6, 6.702239e-8, -8.679936e-11],
       [2.893675, 2.486669e-2, -6.177873e-5, 2.127129e-7, -2.077503e-10]]
KIJ = [[0, 0.0311, 0.0515, 0.0852], [0.0311, 0, 0, 0], [0.0515, 0, 0, 0], [0.0852, 0, 0, 0]]
T0 = 298.15
NC = 4
m = [0.480 + 1.574 * x - 0.176 * x * x for x in w]
ac = [0.42748 * R * R * t * t / Pc[i] for i, t in enumerate(Tc)]
bi = [0.08664 * R * t / Pc[i] for i, t in enumerate(Tc)]


def configure(eos):
    # Same cubic constants and binary parameters as src/thermo.js.
    global ac,bi,m,PR
    PR=eos=='PR'
    ac=[(.45724 if PR else .42748)*R*R*t*t/Pc[i] for i,t in enumerate(Tc)]
    bi=[(.07780 if PR else .08664)*R*t/Pc[i] for i,t in enumerate(Tc)]
    m=[.37464+1.54226*x-.26992*x*x if PR else .480+1.574*x-.176*x*x for x in w]
configure('SRK')
def phi_log(Z,B):
    if PR:
        a=np.sqrt(2.)
        return ca.log((Z+(1+a)*B)/(Z+(1-a)*B))/(2*a)
    return ca.log(1+B/Z)

def pure(T):
    a, da = [], []
    for i in range(NC):
        sq = ca.sqrt(T / Tc[i]); al = 1 + m[i] * (1 - sq)
        a.append(ac[i] * al * al)
        da.append(-ac[i] * m[i] * al / ca.sqrt(T * Tc[i]))
    return a, da


def mix(x, T):
    a, da = pure(T)
    am = 0; dam = 0; bm = 0; sa = [0] * NC
    for i in range(NC):
        bm = bm + x[i] * bi[i]
        for j in range(NC):
            aij = ca.sqrt(a[i] * a[j]) * (1 - KIJ[i][j])
            am = am + x[i] * x[j] * aij
            sa[i] = sa[i] + x[j] * aij
            daij = 0.5 * (1 - KIJ[i][j]) * (ca.sqrt(a[j] / a[i]) * da[i] + ca.sqrt(a[i] / a[j]) * da[j])
            dam = dam + x[i] * x[j] * daij
    return am, dam, bm, sa


def AB(x, T, P):
    am, dam, bm, sa = mix(x, T)
    return am * P / (R * R * T * T), bm * P / (R * T), am, dam, bm, sa


def cubic(Z, A, B):
    """f(Z), f'(Z), f''(Z) of Z^3 - Z^2 + (A - B - B^2) Z - A B."""
    if PR:
        a,b,c = B-1,A-2*B-3*B**2,B**3+B**2-A*B
        return Z**3+a*Z**2+b*Z+c, 3*Z**2+2*a*Z+b, 6*Z+2*a
    c1 = A - B - B * B
    return Z**3 - Z**2 + c1 * Z - A * B, 3 * Z**2 - 2 * Z + c1, 6 * Z - 2


def lnphi(x, T, P, Z):
    A, B, am, dam, bm, sa = AB(x, T, P)
    return [bi[i] / bm * (Z - 1) - ca.log(Z - B) - A / B * (2 * sa[i] / am - bi[i] / bm) * phi_log(Z,B) for i in range(NC)]


def hdep(x, T, P, Z):
    A, B, am, dam, bm, sa = AB(x, T, P)
    return R * T * (Z - 1) + (T * dam - am) / bm * phi_log(Z,B)


def sdep(x, T, P, Z):
    A, B, am, dam, bm, sa = AB(x, T, P)
    return R * ca.log(Z - B) + dam / bm * phi_log(Z,B)


def hig(x, T):
    h = 0
    for i in range(NC):
        c = CP0[i]
        F = lambda t: c[0] * t + c[1] * t**2 / 2 + c[2] * t**3 / 3 + c[3] * t**4 / 4 + c[4] * t**5 / 5
        h = h + x[i] * R * (F(T) - F(T0))
    return h


def sig_noMix(x, T, P):
    """Ideal-gas entropy without the -R sum x ln x mixing term. Only used for entropy
    differences of one stream at constant composition (compressors), where it cancels."""
    s = 0
    for i in range(NC):
        c = CP0[i]
        F = lambda t: c[0] * ca.log(t) + c[1] * t + c[2] * t**2 / 2 + c[3] * t**3 / 3 + c[4] * t**4 / 4
        s = s + x[i] * R * (F(T) - F(T0))
    return s - R * ca.log(P / 1e5)


def sig(x, T, P):
    """Ideal-gas mixture entropy including the mixing term (matches thermo.js sig)."""
    s = sig_noMix(x, T, P)
    for i in range(NC):
        if isinstance(x[i], (int, float)):
            if x[i] > 1e-12: s = s - R * x[i] * np.log(x[i])
        else:
            s = s - R * x[i] * ca.log(x[i] + 1e-30)
    return s


def molar_mass(z):
    return sum(z[i] * MW[i] for i in range(NC))
