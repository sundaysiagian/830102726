# Feed gas seawater cooler (Pak Risvan's 12 steps) and the SRK/PR check

Needs: python3 with numpy, matplotlib, casadi, CoolProp, sympy (`pip install numpy matplotlib casadi CoolProp sympy`).

| File | What it does | Run |
|---|---|---|
| `derive_eos.py` | Derives Omega_a, Omega_b, Z_c of SRK and PR from the critical point, and the enthalpy departure integral, symbolically | `python3 derive_eos.py` |
| `eos.py` | SRK and PR from scratch (numpy): a, b, alpha(T), mixing, Z cubic, ln phi, h departure, h, density, Psat | `python3 eos.py` |
| `eos_check.py` | SRK and PR against CoolProp (pure reference equations, GERG-2008 mixing) | `python3 eos_check.py` |
| `cooler.py` | Steps 1-12: inputs, outputs, model, d, u, CVs, J, constraints, contour map, IPOPT, verification, SOC | `python3 cooler.py` (about 20 s, figures in `out/`) |

`eos.py` uses the same constants as the site engine `src/thermo.js`; both give the same NG enthalpy change
(1347.2 J/mol, 40 C / 62 bar to 11 C / 61.5 bar). Assumptions are printed with [asumsi].
