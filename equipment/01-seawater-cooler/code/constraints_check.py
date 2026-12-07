"""Point 8: which seawater flows are allowed at nominal conditions, and which constraint sets each bound.

Run: python constraints_check.py      (needs numpy; uses model_v2.py and eos.py in this folder)
"""
import model_v2 as M

K = 273.15
Q, m_d, Tso_d, d1, d2, UA = M.design(8.6)
TSO_MAX = 15.0                     # C1: SFT (2004) permit, seawater discharge <= 15 C
TOUT_MIN = 7.59 + 3.0              # C2: PR dew point 6.45 bar + 10 K superheat (J&S 2006) + 3 K pinch (Brodal 2019)
M_MIN, M_MAX = m_d * 1.5 / 2.5, m_d * 4.9 / 2.5   # C3: IOGP S-614 velocity 1.5-4.9 m/s, design velocity 2.5 m/s (assumption)

print(f'C3 velocity bounds: {M_MIN:.1f} <= m <= {M_MAX:.1f} kg/s')

# C1: seawater outlet rises as flow falls -> find the flow where Tso = 15 C (bisection)
lo, hi = 5.0, m_d
for _ in range(60):
    mid = 0.5 * (lo + hi)
    if M.operate(mid, UA)[2] - K > TSO_MAX:
        lo = mid
    else:
        hi = mid
To, Qq, Ts = M.operate(hi, UA)
print(f'C1 seawater out <= 15 C:  m >= {hi:.1f} kg/s  (there: Tso = {Ts-K:.2f} C, gas out = {To-K:.2f} C)')

# C2: lowest gas outlet the exchanger can reach, even with unlimited seawater
To_inf = M.operate(1e5, UA)[0] - K
To_max = M.operate(M_MAX, UA)[0] - K
print(f'C2 gas out >= {TOUT_MIN:.2f} C: lowest reachable gas out = {To_inf:.2f} C (infinite flow), '
      f'{To_max:.2f} C at m_max -> C2 cannot bind at nominal')

print(f'\nFeasible at nominal: {max(hi, M_MIN):.1f} <= m <= {M_MAX:.1f} kg/s (design m = {m_d:.1f} kg/s)')
