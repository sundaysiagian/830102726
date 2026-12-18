# WS3 · Plant cost as a sum of subsystem costs (model v10)

Question: on model v10 (Peng-Robinson, regime optimum `results/mode_I_released.json`), can the plant cost J be
written as a sum of the PR, LR and SR loop costs, what does it cost to optimise the loops separately, and do
price-coordinated loop optimisations reproduce the plant optimum J*? Rule applied (context/decisions.md, 4 Dec):
costs add only where, once the interface values are given, one system's variables do not enter the other;
ratio controls belong to the loop they feed (8 Dec: FF-1 → LR, FF-2 → SR, FF-3 → PR).

Code: `model/v10/ws3_core.py` (decomposition), `ws3_run.py` (cases, held interfaces, groupings),
`ws3_diag.py` (why a held subsystem is infeasible), `ws3_admm.py` (price coordination), `ws3_prices.py`
(interface prices). Results: `model/v10/results/ws3/*.json` (each file carries `_method` and `_command`).

## Method

1. **Interface set.** Incidence graph of the v10 NLP (variables, constraints, Jacobian sparsity). Removing
   Y = {Tng2, Tng3, F.lr, F.sr, lr.Ph, sr.Ph} and the state blocks fully set by Y (NG, LR and SR states at section
   boundaries 2 and 3) leaves exactly three connected components: the PR, LR and SR loops (465–473, 169, 124
   variables). Tng2 / Tng3: NG temperature leaving the PR / LR exchangers (the refrigerants in the same exchanger
   leave at the same temperature); F.lr, F.sr: LR / SR refrigerant flows; lr.Ph, sr.Ph: LR / SR discharge pressures.
2. **Cost.** J = c·ΣW_k (v10 `plant.costs`: fuel + CO2 of the gas-turbine-equivalent shaft power, linear in W),
   so J = J_PR + J_LR + J_SR exactly at any point.
3. **Separate optima.** Each loop solved alone with its interface copies held at given values. Held at the
   case's own optimum interfaces they must return J*; held at the mode I interfaces (flows scaled with the feed)
   they show the coupling cost J_sep − J* of optimising each loop with fixed interfaces.
   Groupings tested: PR | LR | SR, PR | LR+SR, PR+LR | SR.
4. **Price coordination.** Consensus ADMM (Boyd et al. 2011, Foundations and Trends in Machine Learning 3(1),
   §3.4.1 residual balancing, §7 consensus): each loop minimises J_k + λ_k'(y_k − ȳ)/s + ρ/2·|(y_k − ȳ)/s|²,
   coordinator averages, prices updated; converged when copies agree to 1e-6 (scaled) and |ΣJ_k − J*| < 0.01 USD/h.
5. **Interface prices.** Coupled problem with copies y_k = ȳ: KKT multiplier of each copy constraint (USD/h per
   unit) and a central finite difference of the coupled optimum with copy k offset by ±e (steps: 0.01 K,
   0.5 mol/s, 0.005 bar). The plant price of y (all users) by a finite difference of the plant optimum with y held.

Cases (seawater is a disturbance, AGENT-BRIEF / PLAN §0): mode I (Tsw 12 °C), Tsw 9 and 15 °C, feed ±5 % (size of the
feed step [ASUMSI], chosen as a moderate throughput disturbance; no published feed-variation range is used).

## Results

### Step 1 · ΣJ_k = J* (`cases.json`)

| case | J* USD/h | J_PR | J_LR | J_SR | ΣJ_k − J* | separate optima at the case's own optimum Y |
|---|---|---|---|---|---|---|
| mode I | 18,219.95 | 7,246.30 | 4,178.93 | 6,794.72 | 4e-12 | 18,219.95 (gap −2e-9) |
| Tsw 9 °C | 17,640.77 | 6,721.70 | 4,178.93 | 6,740.14 | 4e-12 | 17,640.77 (5e-8) |
| Tsw 15 °C | 18,832.06 | 7,802.71 | 4,178.93 | 6,850.42 | 7e-12 | assembled 18,832.06; LR subsystem solver stops "Error_In_Step_Computation" at the optimum it starts from |
| feed +5 % | 19,461.70 | 8,053.90 | 4,178.93 | 7,228.87 | 0 | 19,461.70 (7e-9) |
| feed −5 % | 17,035.15 | 6,476.98 | 4,178.93 | 6,379.24 | 4e-12 | 17,035.15 (2e-9) |

J_LR is the same in every case: the LR motor (32 MW) is at its limit in all five (same active set, 12 constraints).

### Step 2 · coupling cost of separate optimisation, interfaces held at mode I (USD/h, J_sep − J*)

| case | PR \| LR \| SR | PR \| LR+SR | PR+LR \| SR |
|---|---|---|---|
| Tsw 9 °C | +2.38 | +2.38 | +0.55 |
| Tsw 15 °C | +2.81 | +2.81 | +0.60 |
| feed +5 % | infeasible | not solved (max. iterations) | +12.65 |
| feed −5 % | +112.43 | +93.21 | +25.16 |

- No coupling cost is negative. Where the subsystem solves held at mode I succeed, the plant solved with the same
  Y held gives the same J to 1e-6 USD/h (e.g. Tsw 9 °C: 17,643.150 both ways), the check that the held problem
  separates.
- **feed +5 %** (`diag.json`): with Y held at mode I (flows +5 %), the LR loop is infeasible: the LR motor
  constraint would need 34.97 against its bound 32.99 MWe (v10's 32 MW shaft rating / motor efficiency 0.97 [ASUMSI]), found by releasing the binding
  limits one at a time. Only the grouping that lets PR and LR set Tng2, F.lr, lr.Ph together is feasible.
- **feed −5 %**: the PR subsystem solved alone from the mode I phase regime stops infeasible (also on a
  continuation path, at 60 % of the way, `cases.json` `held_at_nominal_path`); rebuilding the model at the held point with the phase
  regime updated (`ws3_run.py rebuilt`, `loops.solve_free` with Y fixed) solves all three groupings, the values
  in the table. The large cost comes from holding Tng2 at 220.82 K and lr.Ph at 20.44 bar while the case's
  optimum has 222.18 K and 21.24 bar.
- Tsw 9 °C, PR+LR | SR: the rebuilt solve flags its end point as outside the phase-regime check (`valid` false);
  the subsystem solve at the same held Y gives the same J (17,641.32) with every check passed.

### Step 3 · price coordination (ADMM) (`admm_*.json`)

| case | schedule | iterations | consensus residual | ΣJ_k − J* USD/h | assembled plant J | status |
|---|---|---|---|---|---|---|
| mode I (start: optimum Y, prices zero) | ρ doubled when the residual has not halved in 5 it. | 120 | 6.4e-7 | −0.0006 (within the 0.01 tolerance) | 18,219.952 | converged |
| mode I | residual balancing, then doubling after it. 150 | 250 | 2.4e-6 | −0.001 | 18,219.951 | tolerance not met |
| Tsw 9 °C (start: mode I Y and prices) | residual balancing, then doubling | 250 | 7e-9 | +0.78 | 17,641.549 | stalled: ρ = 1024 freezes ȳ |
| Tsw 15 °C (same start) | residual balancing, then doubling | 250 | 7e-9 | +0.79 | 18,832.848 | stalled: ρ = 512 freezes ȳ |
| Tsw 9 °C (same start) | residual balancing, ρ ≤ 64 (ρ settles at 0.125) | 1086 | 1.0e-6 | +0.0002 | 17,640.772 | converged |
| Tsw 15 °C (same start) | residual balancing, ρ ≤ 64 (ρ settles at 0.125) | 1050 | 1.0e-6 | +0.0003 | 18,832.060 | converged |
| feed −5 % | residual balancing | 48 (run interrupted) | 8.3e-4 | +20.8 | 17,055.92 | not finished |

The assembled plant point (subsystem parts put together at ȳ) has a constraint violation that falls with the
consensus residual (1e-8 at 7e-9), so every stalled run still ends at a feasible plant point; its cost is above
J*; below J* only within the consensus tolerance (mode I runs −0.0006 and −0.001 USD/h at violation 2–5e-6). With a large ρ the coordinator moves ȳ by about λ/ρ per iteration, which is why the disturbed
runs stop 0.78 USD/h short; keeping ρ small lets ȳ keep moving towards the optimum: both disturbed cases then converge to J* (≈ 650 s each).
At the converged point ȳ is within 0.005 K and 0.004 bar of the optimum interfaces; F.sr is within 1 mol/s
(of 6,100), where the cost is flat (price ≤ 0.9 USD/h per mol/s).

### Step 4 · interface prices (`prices.json`)

Price = ∂J*/∂y_k in USD/h per unit when the user k sees y + e and every other user sees y, all else
re-optimised. Multiplier and finite difference agree to ≤ 0.002 USD/h per unit for every copy except sr.Ph
(mode I values; Tsw 9 / 15 °C and feed ±5 % in the file).

| interface (unit) | set by → used in | price in the user, KKT | finite difference | downstream variable enters the upstream problem? |
|---|---|---|---|---|
| Tng2 (K) | PR → LR | +260.20 | +260.20 | yes: LR's F.lr and lr.Ph enter PR (LR stream precooled in the PR exchangers) |
| Tng2 (K) | PR (own copy) | −260.20 | −260.20 | |
| Tng3 (K) | LR → SR | +277.08 | +277.08 | yes: SR's F.sr and sr.Ph enter LR (SR stream precooled in LCHX) |
| Tng3 (K) | LR (own copy) | −277.08 | −277.08 | |
| F.lr (mol/s) | LR → PR | +0.6057 | +0.6057 | is itself the downstream variable in PR |
| F.lr (mol/s) | LR (own copy) | −0.6057 | −0.6057 | |
| lr.Ph (bar) | LR → PR | −131.55 | −131.55 | is itself the downstream variable in PR |
| lr.Ph (bar) | LR (own copy) | +131.55 | +131.55 | |
| F.sr (mol/s) | SR → PR | +0.3405 | +0.3405 | is itself the downstream variable in PR |
| F.sr (mol/s) | SR → LR | +0.4912 | +0.4912 | is itself the downstream variable in LR |
| F.sr (mol/s) | SR (own copy) | −0.8317 | −0.8317 | |
| sr.Ph (bar) | SR → PR | +15.97 | +17.87 | at its 60 bar limit, see below |
| sr.Ph (bar) | SR → LR | −58.31 | −56.42 | at its 60 bar limit |
| sr.Ph (bar) | SR (own copy) | +40.44 | +42.34 | at its 60 bar limit |

- At an optimum away from bounds the users' prices of an interface sum to zero (Tng2, Tng3, F.lr, F.sr, lr.Ph:
  plant finite difference ≤ 2e-5 USD/h per unit at all five cases).
- sr.Ph sits at its 60 bar upper bound. The plant price of that limit is −7.58 USD/h per bar (mode I; Tsw 9 °C
  −5.77, Tsw 15 °C −9.54, feed +5 % −11.71, feed −5 % −3.96), from the plant optimum with sr.Ph held at 60 ± 0.005
  bar (both sides agree). In the coupled problem ȳ and its three copies all carry the same bound, so IPOPT spreads
  that bound multiplier over four equal shares: Σ copy multipliers = −1.89 = one quarter of −7.58, and each copy's
  finite difference differs from its multiplier by the same +1.89 (its own bound share).
- Pairs (`prices.json` `verdict`): PR–LR two-way (Tng2 enters LR; F.lr, lr.Ph enter PR) and LR–SR two-way
  (Tng3 enters SR; F.sr, sr.Ph enter LR): neither pair is separable by the 4 Dec rule, so each pair is either
  merged or coordinated by the interface prices. PR–SR one-way (F.sr, sr.Ph enter PR, nothing of PR enters SR
  directly): separable once SR's interface values and prices are passed to PR.

## Reading

- J = J_PR + J_LR + J_SR holds exactly at any point (cost linear in shaft power). What does not hold is that
  optimising the loops separately with fixed interfaces gives J*: the gap is +0.55 to +2.81 USD/h for ±3 °C
  seawater, +12.65 USD/h or infeasible for feed +5 % and +25 to +112 USD/h for feed −5 %. PR+LR | SR is the
  cheapest split in every case, consistent with the two-way PR–LR coupling through Tng2 / F.lr / lr.Ph.
- With the interface prices the loops' separate problems reproduce J*: mode I to 6e-4 USD/h, Tsw 9 and 15 °C to
  3e-4 USD/h: within ±6e-4 USD/h of J* (mode I −0.0006 at violation 2e-6; disturbed cases above J*).

## Open

- ADMM for feed +5 % / −5 % not run to the end.
- Tsw 15 °C: the LR subsystem solver started at the case optimum stops with "Error_In_Step_Computation"
  (the assembled point is the optimum, 18,832.06); not investigated further.

## Decisions

| decision | choice | why | what changes otherwise |
|---|---|---|---|
| interface set | Y = {Tng2, Tng3, F.lr, F.sr, lr.Ph, sr.Ph} + the boundary state blocks they fix | smallest set whose removal splits the v10 incidence graph into exactly the three loops | a larger set splits finer (per exchanger), more prices |
| nominal held interfaces for disturbed cases | mode I values, flows scaled with the feed ratio | what a loop-by-loop operation without coordination would hold | other nominals give other coupling costs; the sign is unchanged (≥ 0) |
| feed −5 % held solve | rebuilt plant model at the held Y (phase regime updated) instead of the subsystem solve from the mode I regime | the subsystem solve fails only because its phase regime is fixed at mode I; with Y held the plant problem separates, so the rebuilt plant optimum is the sum of the separate optima | feed −5 % would be reported infeasible |
| ADMM ρ schedule for disturbed cases | residual balancing with ρ ≤ 64 next to the original schedule | the original schedule drives ρ to 512–1024 and freezes ȳ 0.78 USD/h above J* | stalled result only |
| prices at an active bound | report the plant finite difference as the price of the sr.Ph ≤ 60 bar limit; copy multipliers carry a quarter share | redundant bounds on ȳ and copies split the bound multiplier | a per-copy multiplier read alone understates the price of the limit by a factor 4 |

## Reproduce

```
cd model/v10 && export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -I ws3_run.py cases                       # step 1-2, results/ws3/cases.json (~10 min)
python3 -I ws3_run.py rebuilt feed-5              # feed -5 % held-interface optimum (rebuilt), into cases.json
python3 -I ws3_diag.py feed+5 feed-5              # results/ws3/diag.json
python3 -I ws3_run.py admm modeI monotone 10000 250   # results/ws3/admm_modeI_monotone.json (~2.5 min)
python3 -I ws3_run.py admm tsw9                   # original schedule, results/ws3/admm_tsw9.json (~5 min)
python3 -I ws3_run.py admm tsw9 cap 64 1500       # results/ws3/admm_tsw9_cap64.json (~11 min, 1086 it.)
python3 -I ws3_run.py admm tsw15 cap 64 1500      # results/ws3/admm_tsw15_cap64.json (~11 min, 1050 it.)
python3 -I ws3_run.py prices modeI tsw9 tsw15 feed+5 feed-5   # results/ws3/prices.json (~3 min); skips cases already in the file
```
