"""SRK and PR (eos.py, from scratch) against the reference equations in CoolProp.

Reference used:
  pure fluids  -> each fluid's own multiparameter Helmholtz equation in CoolProp (e.g. Setzmann-Wagner for methane)
  mixtures     -> CoolProp HEOS: those pure-fluid equations combined with GERG-2008 mixing (Kunz-Wagner)
Run: python3 eos_check.py      (needs: pip install CoolProp)
"""
import numpy as np
import CoolProp.CoolProp as CP
from eos import Cubic, Tc, COMP

NAME = ['Nitrogen', 'Methane', 'Ethane', 'n-Propane']
ng = np.array([0.0275, 0.888, 0.057, 0.0275])
mix = 'HEOS::' + '&'.join(f'{n}[{x}]' for n, x in zip(NAME, ng))
E = {k: Cubic(k) for k in ('SRK', 'PR')}
pct = lambda x, ref: 100 * (x - ref) / ref

print('Reference equations inside CoolProp:')
for n in NAME:
    print(f'  {n:10s}', CP.get_fluid_param_string(n, 'BibTeX-EOS'))

print('\n1) Vapour pressure of pure components, error vs reference (%)')
print('   comp   Tr    T (K)   P_ref (bar)    SRK      PR')
worst = {'SRK': 0, 'PR': 0}
for i, n in enumerate(NAME):
    for tr in (0.6, 0.7, 0.8, 0.9):
        T = round(Tc[i] * tr, 3)
        Pref = CP.PropsSI('P', 'T', T, 'Q', 0, n)
        e = {k: pct(E[k].psat(i, T), Pref) for k in E}
        worst = {k: max(worst[k], abs(e[k])) for k in E}
        print(f'   {COMP[i]:4s}  {tr:.1f}  {T:7.2f}  {Pref/1e5:10.4f}  {e["SRK"]:+7.2f}  {e["PR"]:+7.2f}')
print(f'   largest abs(error): SRK {worst["SRK"]:.1f} %, PR {worst["PR"]:.1f} %')

print('\n2) What the feed gas seawater cooler needs: enthalpy change of NG, 40 C / 62 bar -> 11 C / 61.5 bar')
dh_ref = CP.PropsSI('Hmolar', 'T', 313.15, 'P', 62e5, mix) - CP.PropsSI('Hmolar', 'T', 284.15, 'P', 61.5e5, mix)
for k in E:
    dh = E[k].h(ng, 313.15, 62e5) - E[k].h(ng, 284.15, 61.5e5)
    print(f'   {k:3s}: {dh:8.1f} J/mol   ({pct(dh, dh_ref):+.2f} % vs reference {dh_ref:.1f} J/mol)')
for k in E:
    print(f'   {k:3s}: Z(40 C, 62 bar) = {E[k].state(ng, 313.15, 62e5)["Z"]:.4f}', end='')
print(f'   reference Z = {CP.PropsSI("Z", "T", 313.15, "P", 62e5, mix):.4f}')

print('\n3) Whole liquefaction duty, NG 11 C / 61.5 bar -> LNG -155 C / 59.5 bar')
dh_ref = CP.PropsSI('Hmolar', 'T', 284.15, 'P', 61.5e5, mix) - CP.PropsSI('Hmolar', 'T', 118.15, 'P', 59.5e5, mix)
for k in E:
    dh = E[k].h(ng, 284.15, 61.5e5) - E[k].h(ng, 118.15, 59.5e5, 'L')
    print(f'   {k:3s}: {dh:8.1f} J/mol   ({pct(dh, dh_ref):+.2f} %)')

print('\n4) LNG density at -155 C, 59.5 bar (not used by the steady-state energy balances)')
r_ref = CP.PropsSI('Dmass', 'T', 118.15, 'P', 59.5e5, mix)
for k in E:
    r = E[k].rho(ng, 118.15, 59.5e5, 'L')
    print(f'   {k:3s}: {r:6.1f} kg/m3  ({pct(r, r_ref):+.1f} % vs {r_ref:.1f})')
