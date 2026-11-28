# Verheyleweghen (2015) MATLAB code: two-stage propylene refrigeration cycle
Shared by Pak Risvan earlier; he asks us to study it first (28 Nov). Copy in
`reference/verheyleweghen-2015-matlab/` (Original and Alternative variants).

- `*_SteadyState/SS_model.m`: one residual function out = f(x, u, p) over 41 variables:
  inputs u = [compressor speed N, valve opening XV1, cooling-air flow×cp FCP3]; states
  include evaporator enthalpies and holdups, pressures P1–P3, temperatures, flows, compressor
  heads, powers, heat loads, level-controller valve openings. Steady state = same equations
  with time derivatives set to zero.
- `SS_init_x.m`, `SS_init_u.m`, `SS_init_params.m`: initial guess, nominal inputs, parameters
  (refrigerant inventory 6500 kg, vessel volumes, compressor performance and efficiency
  curve fits, propylene property fits).
- `SS_opt.m`: fsolve for a consistent initial point, then fmincon (interior point) with
  bounds on inputs and states (e.g. P2 3–6 bar, P3 12–18 bar, TP1O 200–300 K) and
  nonlinear constraints → optimum and active-constraint list (`SS_printactive.m`).
- `getSensMats.m`, `getF.m`, `getGy.m`, `getJuu.m`, `optimal_measurements.m`: SOC matrices
  (F, G_y, J_uu) and measurement selection (exact local method; b3av branch and bound).
- `*_Dynamic_OL/CL`: dynamic model (open and closed loop) and integrators.

How we use it: the template for our equation-oriented model (residual form, initial
point by root finding, then constrained optimisation, then SOC matrices). Port to CasADi +
IPOPT, run it as is first, then move cycle by cycle toward System 25 parameters.

## Reproduced (28 Nov 2026), casadi/vh2015/
- `model.py`: line-by-line port of SS_model.m to CasADi (41 variables, 38 equations).
- `run.py`: Newton root finding at the nominal inputs, then IPOPT for (a) the thesis economic
  cost J = W₁ + W₂ + 125·TP1O + 1·TP2O and (b) maximum COP, with the SS_opt.m bounds.
  (a) N 1.003, XV1 0.5039, FCP3 at its upper bound, COP 1.342: thesis eq. 3.45 gives
  1044.2 + 74.5 kW over 288.5 + 545.2 kW = 1.342, and SS_opt.m comments N = 1.003,
  XV1 = 0.5041. (b) N ↓ 0.9, XV1 ↑ 1, FCP3 ↑ 348, COP 1.629 = thesis eq. 3.46 exactly.
- `multistart.py`: 30 random input starts; all converged runs reach the same optimum;
  8 starts have no initial steady state (Newton fails) → build up from a working point.
- Next: same pipeline for one MFC cycle (PR, two pressure levels) with SRK properties,
  then step toward System 25 parameters (continuation), then LR, then SR.
