"""Cubic equation of state (SRK and Peng-Robinson) from scratch, numpy only.

Every function maps to one equation of the derivation (E1..E9 in the study doc).
Constants are the same as the site engine src/thermo.js, so the two can be cross-checked.

    P = RT/(v - b) - a(T) / ((v + d1 b)(v + d2 b))          (E1)  general two-parameter cubic
    SRK: d1 = 1, d2 = 0            PR: d1 = 1 + sqrt2, d2 = 1 - sqrt2
"""
import numpy as np

R = 8.314462618                                   # J/(mol K)
COMP = ['N2', 'C1', 'C2', 'C3']
Tc = np.array([126.192, 190.564, 305.322, 369.89])  # K   (CoolProp reference fluids)
Pc = np.array([33.958e5, 45.992e5, 48.722e5, 42.512e5])  # Pa
w = np.array([0.0372, 0.01142, 0.099, 0.1521])    # acentric factor
MW = np.array([28.0134, 16.0428, 30.069, 44.0956])  # g/mol
# ideal-gas heat capacity cp0/R = c0 + c1 T + c2 T^2 + c3 T^3 + c4 T^4  (fit to CoolProp, 70-520 K)
CP0 = np.array([[3.493808, 1.254076e-4, -6.994369e-7, 1.089926e-9, 6.370622e-13],
                [3.932405, 2.441908e-3, -2.681012e-5, 1.042929e-7, -9.430338e-11],
                [3.803278, 4.02889e-3, 2.395079e-6, 6.702239e-8, -8.679936e-11],
                [2.893675, 2.486669e-2, -6.177873e-5, 2.127129e-7, -2.077503e-10]])
KIJ = np.array([[0, 0.0311, 0.0515, 0.0852],      # binary interaction, N2-hydrocarbon only
                [0.0311, 0, 0, 0], [0.0515, 0, 0, 0], [0.0852, 0, 0, 0]])
T0 = 298.15                                       # reference temperature for h_ig

EOS = {  # Omega_a, Omega_b from the critical point (E2), m(omega) from fits to vapour pressure (E3)
    'SRK': dict(Oa=0.42748, Ob=0.08664, d1=1.0, d2=0.0, m=lambda x: 0.480 + 1.574 * x - 0.176 * x**2),
    'PR':  dict(Oa=0.45724, Ob=0.07780, d1=1 + 2**0.5, d2=1 - 2**0.5, m=lambda x: 0.37464 + 1.54226 * x - 0.26992 * x**2),
}


class Cubic:
    def __init__(self, kind='SRK'):
        e = EOS[kind]
        self.kind, self.d1, self.d2 = kind, e['d1'], e['d2']
        self.m = e['m'](w)
        self.ac = e['Oa'] * R**2 * Tc**2 / Pc     # a at T = Tc        (E2)
        self.b = e['Ob'] * R * Tc / Pc            # co-volume b        (E2)

    def pure_a(self, T):                          # (E3) a_i(T) = ac_i alpha_i(T),  alpha = [1 + m (1 - sqrt(T/Tc))]^2
        s = np.sqrt(T / Tc)
        al = 1 + self.m * (1 - s)
        a = self.ac * al**2
        da = -self.ac * self.m * al / np.sqrt(T * Tc)   # da_i/dT
        return a, da

    def mix(self, x, T):                          # (E4) van der Waals mixing: a = sum x_i x_j sqrt(a_i a_j)(1 - k_ij), b = sum x_i b_i
        a, da = self.pure_a(T)
        aij = np.sqrt(np.outer(a, a)) * (1 - KIJ)
        am = x @ aij @ x
        S = np.sqrt(np.outer(1 / a, a))           # S[i, j] = sqrt(a_j / a_i)
        daij = 0.5 * (1 - KIJ) * (S * da[:, None] + S.T * da[None, :])   # d a_ij / dT
        dam = x @ daij @ x
        bm = x @ self.b
        return am, dam, bm, aij

    def Z_roots(self, A, B):                      # (E5) cubic in Z, from E1 with v = ZRT/P
        d1, d2 = self.d1, self.d2
        c2 = (d1 + d2 - 1) * B - 1
        c1 = A + d1 * d2 * B**2 - (d1 + d2) * B * (B + 1)
        c0 = -(A * B + d1 * d2 * B**2 * (B + 1))
        r = np.roots([1, c2, c1, c0])
        r = np.real(r[np.abs(np.imag(r)) < 1e-9])
        return np.sort(r[r > B])                  # physical roots need v > b

    def state(self, x, T, P, phase='V'):
        """Z, ln(phi_i), h_dep for one phase. phase 'V' = largest root, 'L' = smallest."""
        x = np.asarray(x, float) / np.sum(x)
        am, dam, bm, aij = self.mix(x, T)
        A, B = am * P / (R * T)**2, bm * P / (R * T)
        roots = self.Z_roots(A, B)
        Z = roots[-1] if phase == 'V' else roots[0]
        d1, d2 = self.d1, self.d2
        L = np.log((Z + d1 * B) / (Z + d2 * B)) / (d1 - d2)          # SRK: ln(1 + B/Z)
        bi = self.b
        # (E6) fugacity coefficient of component i
        lnphi = bi / bm * (Z - 1) - np.log(Z - B) - A / B * (2 * (aij @ x) / am - bi / bm) * L
        # (E7) enthalpy departure h - h_ig = RT(Z - 1) + (T da/dT - a)/b * L
        hdep = R * T * (Z - 1) + (T * dam - am) / bm * L
        return dict(Z=Z, lnphi=lnphi, hdep=hdep, v=Z * R * T / P, nroots=len(roots))

    def h(self, x, T, P, phase='V'):              # (E8) h = h_ig(T) + h_dep(T, P), J/mol, relative to ideal gas at 298.15 K
        x = np.asarray(x, float) / np.sum(x)
        F = lambda t: CP0[:, 0] * t + CP0[:, 1] * t**2 / 2 + CP0[:, 2] * t**3 / 3 + CP0[:, 3] * t**4 / 4 + CP0[:, 4] * t**5 / 5
        hig = R * x @ (F(T) - F(T0))
        return hig + self.state(x, T, P, phase)['hdep']

    def rho(self, x, T, P, phase='V'):            # kg/m3
        x = np.asarray(x, float) / np.sum(x)
        return (x @ MW) * 1e-3 / self.state(x, T, P, phase)['v']

    def psat(self, i, T):                         # (E9) pure component: find P where phi_L = phi_V (equal fugacity)
        x = np.eye(4)[i]
        P = Pc[i] * np.exp(5.373 * (1 + w[i]) * (1 - Tc[i] / T))      # Wilson estimate as the start
        for _ in range(100):
            L, V = self.state(x, T, P, 'L'), self.state(x, T, P, 'V')
            f = L['lnphi'][i] - V['lnphi'][i]
            if abs(f) < 1e-10:
                break
            P *= np.exp(f)                        # successive substitution: P_new = P * phi_L/phi_V
        return P


if __name__ == '__main__':
    ng = [0.0275, 0.888, 0.057, 0.0275]           # feed gas (Jensen & Skogestad 2006)
    for k in ('SRK', 'PR'):
        e = Cubic(k)
        print(f'{k}: propane Psat at 300 K = {e.psat(3, 300.0)/1e5:.3f} bar,'
              f' NG h(40 C, 62 bar) - h(11 C, 61.5 bar) = {(e.h(ng, 313.15, 62e5) - e.h(ng, 284.15, 61.5e5))/1e3:.3f} kJ/mol,'
              f' LNG rho(-155 C, 59.5 bar) = {e.rho(ng, 118.15, 59.5e5, "L"):.1f} kg/m3')
