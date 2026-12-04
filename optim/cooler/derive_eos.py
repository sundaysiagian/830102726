"""Derive the SRK and PR constants and the enthalpy departure symbolically (sympy), so nothing is copied blindly.

1. Omega_a, Omega_b, Z_c: at the critical point the isotherm has an inflection, dP/dv = 0 and d2P/dv2 = 0.
   Equivalent statement: the cubic in Z has one triple root Z_c, so  Z^3 + c2 Z^2 + c1 Z + c0 = (Z - Z_c)^3.
2. Enthalpy departure: h - h_ig = integral_{inf}^{v} [T (dP/dT)_v - P] dv + Pv - RT.
Run: python3 derive_eos.py
"""
import sympy as sp

Z, A, B, Zc = sp.symbols('Z A B Z_c', positive=True)


def cubic_coeffs(d1, d2):
    c2 = (d1 + d2 - 1) * B - 1
    c1 = A + d1 * d2 * B**2 - (d1 + d2) * B * (B + 1)
    c0 = -(A * B + d1 * d2 * B**2 * (B + 1))
    return c2, c1, c0


for name, d1, d2 in [('SRK', 1, 0), ('PR', 1 + sp.sqrt(2), 1 - sp.sqrt(2))]:
    c2, c1, c0 = cubic_coeffs(d1, d2)
    # (Z - Zc)^3 = Z^3 - 3 Zc Z^2 + 3 Zc^2 Z - Zc^3  -> three equations, three unknowns (A, B, Zc) at the critical point
    eqs = [sp.Eq(c2, -3 * Zc), sp.Eq(c1, 3 * Zc**2), sp.Eq(c0, -Zc**3)]
    sols = sp.solve(eqs, [A, B, Zc], dict=True)
    s = [s for s in sols if abs(complex(s[B]).imag) < 1e-12 and complex(s[B]).real > 0][0]   # the one real, positive solution
    print(f'{name}: Omega_a = {float(s[A]):.5f}, Omega_b = {float(s[B]):.5f}, Z_c = {float(s[Zc]):.4f}')
    if name == 'SRK':
        print('      exact: Omega_b =', sp.nsimplify(sp.simplify(s[B])), ', Omega_a =', sp.simplify(s[A]))

# Enthalpy departure for the general cubic, a = a(T)
T, v, b, R, d1, d2 = sp.symbols('T v b R delta1 delta2', positive=True)
a = sp.Function('a')(T)
P = R * T / (v - b) - a / ((v + d1 * b) * (v + d2 * b))
integrand = sp.simplify(T * sp.diff(P, T) - P)
I = sp.integrate(sp.apart(sp.simplify(integrand), v), (v, sp.oo, v), conds='none')
hdep = sp.simplify(I + P * v - R * T)
print('\nh - h_ig =', hdep)
# compare with the closed form used in eos.py:  RT(Z-1) + (T a' - a)/(b (d1 - d2)) ln((v + d1 b)/(v + d2 b))
closed = (P * v - R * T) + (T * sp.diff(a, T) - a) / (b * (d1 - d2)) * sp.log((v + d1 * b) / (v + d2 * b))
num = {T: 300, v: 3e-4, b: 3e-5, R: 8.314, d1: 1, d2: 0}
f = sp.Function('a')
check = [(hdep - closed).subs(sp.Derivative(a, T), -0.002).subs(a, 0.25).subs(num).evalf(),
         (hdep - closed).subs(sp.Derivative(a, T), -0.002).subs(a, 0.25).subs({**num, d1: 1 + 2**0.5, d2: 1 - 2**0.5}).evalf()]
print('symbolic integral minus closed form (SRK, PR), should be 0:', [float(c) for c in check])
