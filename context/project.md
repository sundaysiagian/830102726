# Project definition

## Plant
Hammerfest LNG (Snøhvit, Melkøya), System 25 liquefaction: mixed fluid cascade.
- Gas path: seawater cooler → NG precooler (plate-fin, PR at MP and LP) → scrub
  column (heavy-hydrocarbon removal, not in scope) → LCHX (spiral-wound, LR) →
  SCHX (spiral-wound, SR, LNG to about −155 °C) → LNG liquid expander → NRU
  (N2-rich end-flash to fuel gas) → storage.
- Refrigerant precooler (plate-fin) precools LR and SR with PR.
- Three ratio take-offs (refrigerant make-up from process gas): light gas → PR,
  NG2 → LR, NG3 → SR. Locations on our P&ID are approximate.
- Compressors are electric; power comes from 5 GE LM6000PD gas turbines on site
  burning plant gas. Grid power from the mainland is set to zero in the base case.

## Model
SRK EoS, components N2, C1, C2, C3. Superheat ≥ 10 K at compressor suction, PR
condenses at bubble pressure, ΔT_min pinch constraints on every exchanger.
Model scaled 1 kmol/s feed; Hammerfest 127 MW scale factor ×11.7.

## Objective
J = p_gas·Q_fuel + p_CO2·m_CO2 − p_LNG·E_LNG
- p_gas 9 USD/MMBtu, η_GT 0.40, HHV/LHV 1.109, EF 53.06 kg/MMBtu,
  EUA 86.69 EUR/t, 1.10 USD/EUR.

## Method (Skogestad plantwide procedure)
Top-down S1–S4 (objective and constraints, degrees of freedom and optimal operation,
CVs via self-optimizing control, throughput manipulator), bottom-up S5–S7
(regulatory, supervisory, RTO only if needed).
Active-constraint regions found by border search (Jacobsen & Skogestad 2011),
not by scenario grids. Scenario sets are used only as the disturbance set D for loss
evaluation and as the B500 test set.

## Key results so far
- Warm/cold-end PCHX1 border at 9.41 °C seawater (bisection, 8 optimisations).
- Pm* = 5.78 / 6.35 / 6.85 bar at 4 / 7 / 11 °C.
- W* = 10.33 / 10.75 / 11.53 MW at 4 / 11 / 18 °C (1 kmol/s).
- The 27-point test grid only brackets the border between 7 and 11 °C.
- Limitation: map covers 2 disturbances and 1 decision; full map needs CasADi, 13 DOF.

## Calendar assumption
EL4090 W1 = 24 Aug 2026, EL4091 W1 = 18 Jan 2027 (to confirm).
