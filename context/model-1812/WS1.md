# WS1 · Ratio controls FF-1/2/3 and refrigerant composition in the plant optimum

Moves the 3 Oct goal directly: the refrigerant composition is an operating variable of the plant optimisation, moved
by the three ratio controls, and the self-optimising CVs are chosen with composition free.

Code: `model/v10/ws1_core.py` (formulation, staged optimiser), `model/v10/ws1_run.py` (cases, sections, multistart,
grid, disturbances, composition states), `model/v10/ws1_soc.py` (exact local method). Results: `model/v10/results/ws1/`
(every file has `method` and `command`). Peng-Robinson throughout (`choose('PR')` in `composition.py`, imported first).
Every build starts from the regime optimum `results/mode_I_released.json` (J 18,219.95 USD/h, W 139.519 MW).

## 1. Method

### 1.1 The ratio controls as make-up flows

Each loop k (PR, LR, SR) holds an inventory M_k of composition x_k and circulates F_k (the wild flow). Make-up
enters through one valve per source j, flow m_kj ≥ 0, ratio R_kj = m_kj / F_k:

| Ratio control | Source (take-off) | Source state (stream map) | Enters | Composition N2/C1/C2/C3 |
|---|---|---|---|---|
| FF-1 | precooled NG at the LCHX inlet (S04 → S05) | −52.33 °C, 61.0 bar, V | LR before the LCHX (S42) | 0.0181/0.9462/0.0280/0.0077 (v10 feed `basis.JZ`, 3/90/5/2 wt %, attributed to Jensen 2003; table/page to confirm) |
| FF-2 | liquefied NG at the SCHX inlet (S07 → S08) | −85.40 °C, 60.5 bar, L | SR before the SCHX (S55) | as FF-1 |
| FF-3 | System 27 stream (S33) | not known (stream map D7) | PR LP vapour header (S31) | 0/0.9636/0.0286/0.0078 (`basis.S27`: v10 feed without N2 [ASUMSI: N2 removal takes N2 only]; no published composition) |
| case B | pure C2, C3 (fractionation, System 26) to PR and LR; pure C2 and N2 to SR | — | — | **[ASUMSI]** (source and purity open, WS6) |

Outflows: an equal withdrawal b_k at the loop composition (vapour from a compressor discharge to the fuel-gas header,
**[ASUMSI]**) and the inventory loss L_k at the loop composition (compressor seals, vents, **[ASUMSI]**). With constant
inventory, Σ_j m_kj = b_k + L_k, and the component balance is

    M_k dx_k/dt = Σ_j m_kj (z_j − x_k).

Two holding modes follow from it:

- **steady** (make-up runs continuously against the loss, L_k > 0): x_k = Σ_j w_kj z_j, w_kj = m_kj / Σ_j m_kj ≥ 0,
  Σ w = 1. The loop composition lies in the convex hull of its sources, independent of L_k and b_k. The ratios set
  where x sits. Their sum only sets the speed (t63 = M / Σ m). With one source per loop (case A) the only steady state
  with make-up is x = z: the loop becomes NG (LR C1 0.946 against at most 0.191 in the ±0.1 box). **Case A has no
  steady state with R > 0 inside the box.**
- **hold** (composition moved by a dosing campaign, then held with R = 0; the loss over the horizon neglected):
  x_k = x0_k + Σ_j θ_kj (z_j − x0_k), θ ≥ 0, Σ θ ≤ 1, θ = fraction of the inventory exchanged. This is the reachable
  set from the base inventory. With the loss replaced afterwards, x drifts toward the source hull with t63 = M/L.

Light-end vent (case A, as asked): make-up z against vapour drawn at the loop's two-phase valve outlet (PR: `pr1.valve`
MP drum, LR: `lr.valve` LR drum, SR: `sr.valve` SR separator) gives M dx = b (z − y_vent(x)) dt. It enters the
optimisation as one more column x0 + (z − y_vent0), linearised at the base vapour composition (**[ASUMSI]**: vent
position and linearisation, valid for small exchanges).

### 1.2 Built into the v10 NLP

`ws1_core.build`: v10 (`plant.system`) is built with `z_pr`, `z_lr`, `z_sr` free and `allcomp=True` (every component a
variable, so a make-up can bring a component the loop does not hold, e.g. N2 into LR, C3 into SR, C1 into PR). The
weights w_kj (or θ) are new variables in [0, 1], and the balance x_k = Σ_j w_kj s_kj is one equation per component
that some column brings, less one (Σ z = 1 and Σ w = 1 give the last). A component no column brings is held at
exactly 0; one that a column brings has a floor of 1e-9 (keeps x ln x of the mixing entropy defined while IPOPT
relaxes bounds; costs < 1e-4 USD/h). Compositions are bounded to ±0.1 mole fraction of the base (CONTEXT §14.5).

Choice of parametrisation (Decision D1): the weights are the physical content of the ratio controls (make-up
proportions in steady mode, exchanged fractions in hold mode). The `allcomp`/z variables carry the thermodynamics. The
weights alone would force a fixed support, and free z alone would allow compositions no source can reach.

The PR condensation limit `pr.cond` is a pressure computed for one composition. With the PR composition free it is
replaced by the in-model guard "PR condenser outlet liquid" (`pr.b0 = L!`, margin 0.001 K, as `composition.optimise`).
At the base composition this costs 0.11 USD/h (18,220.06 against 18,219.95). Every ΔJ below is given against both.

Optimiser (`ws1_core.optimise`): trust-region stages. At each stage v10 is rebuilt at the current point (phase kinds
from the site flash plus the stored regime, guards by the rules of `regime.py`), with the compositions in ±0.02
(growing to 0.04 while on the boundary) and every operating DOF free. A stage is accepted only if the site flash
agrees, the PR is liquid at the condenser, and the model power equals the site power within 1 kW. Then a binding
guard is tried released to two-phase (from the guarded solution and from the stage start). The release is kept if it
is valid and cheaper (LESSONS 13). The optimiser stops at |ΔJ| < 0.02 USD/h with no composition on the trust region.

## 2. Results

### 2.1 Plant optimum, composition fixed against free

| Case | Sources, mode | J* (USD/h) | ΔJ vs v10 18,219.95 | ΔJ vs fixed, same guard 18,220.06 | File |
|---|---|---|---|---|---|
| fixed | base composition | 18,220.06 | +0.11 | 0 | `opt_A.json` `fixed_with_guard` |
| A | FF-1/2/3 only, hold (withdrawal at the loop composition) | 18,220.06 | +0.11 | 0.000 | `opt_A.json` |
| A + vent | FF-k against a light-end vent | 18,186.39 | −33.56 | −33.67 | `sectionsA.json` `optimum_with_vent` |
| B hold | + C2, C3, N2 [ASUMSI], hold | 18,056.70 | **−163.25** | −163.37 | `opt_Bhold.json` |
| B steady | + C2, C3, N2 [ASUMSI], continuous make-up | 18,188.69 | −31.26 | −31.37 | `multistart_B.json` best (`opt_B.json` from the base: 18,189.28) |

**Case A.** Every P&ID make-up direction raises J (`sectionsA.json`, every point valid). Per 0.1 % of the inventory
exchanged: FF-3 → PR +10.34 USD/h, FF-1 → LR +0.93, FF-2 → SR +1.29. J rises monotonically to θ = 0.04 (+557, +43.7,
+55.5). The optimum is θ = 0 for all three: composition free gives no gain, and the ratio controls hold R = 0 apart
from the loss make-up.

**Case A with a light-end vent.** The vapour at the valve outlets is PR 0/0/0.923/0.077 (−26.5 °C, 8.76 bar), LR
0/0.669/0.330/0.001 (−93.5 °C, 2.26 bar), and SR 0.614/0.386/0.0003/0 (−159.0 °C, 2.33 bar). PR and LR vents still
raise J (+10.2 and +0.38 per 0.1 %). The SR vent removes mostly N2 (61 % of the vapour) and lowers J by about 1.7 USD/h
per 0.1 % up to φ ≈ 0.02 (−29.4 USD/h). The optimum with the vent column free is SR vent exchange 2.55 % of the
inventory. SR goes from 0.0743/0.6488/0.2769/0 to 0.0591/0.6631/0.2776/0.0002, ΔJ −33.7 USD/h, and SR low pressure
reaches its 2 bar limit (new active constraint). The 16 Dec reading "no outlet reverses the direction" holds for C1,
which still rises. The gain comes from removing N2. So the SR outlet decides part of the case-A gain (CONTEXT §14.1).

**Case B hold** reproduces the separate composition study (equipment/06, joint −163.253 USD/h) to 0.01 USD/h, with the
same composition (PR 0/0/0.6423/0.3577; LR 0/0.0667/0.8829/0.0504; SR 0.0747/0.6138/0.3116/0). Here it is solved
simultaneously in one NLP, with the make-up balance as constraints. W 138.269 MW (−1.250 MW). Exchanged fractions θ:
LR C2 0.242, C3 0.026; SR C2 0.050, N2 0.004. PR is on the C2–C3 line: 0.13 inventories of pure C3. No NG make-up
is used (FF-1/2/3 weights at zero).

**Case B steady** is the long-run state with continuous make-up. The loop composition must lie in the hull of the
sources. Every methane source carries C3 (0.0077) and FF-1/FF-2 carry N2 (0.018), so LR must hold N2 = 0.019·x_C1
(0.0011) and SR must hold C3 = 0.0081·x_C1 (0.0050). These traces raise the SR dew point and the LR bubble point.
The steady optimum is −31.26 USD/h (best multistart point; −30.67 from the base). The trace-free hold optimum is −163. So the long-run make-up through FF-1/FF-2
gives up about 130 USD/h of the composition gain. From the base, the staged run stopped at 18,189.28 with two binding
guards (RPC-LP.sr6 V!, RPC-LP.lr7 L!); their release converged to a worse point (18,263.6). The best multistart point
(18,188.69) has no binding guard: PR 0/0/0.6639/0.3361, LR 0.0011/0.0584/0.8738/0.0667, SR 0.0779/0.6115/0.3057/0.0049.

### 2.2 Active sets

- Fixed / case A: Tng4 (LNG −155 °C), sr.Ph (60 bar), 4 superheats, NGPC-MP.UA, NGPC-LP.UA, LCHX.UA, SCHX.UA, lr.motor,
  PR condenser (pr.b0 guard ≡ pr.cond): 12, as v10. Plus the make-up weights FF-1/2/3 at zero.
- Case B hold: the 12 plus lr.Pl (2 bar), sr.Pl (2 bar), RPC-MP.UA = 15 plant constraints. Plus FF-1/2/3 weights at zero
  (the trace floors of N2 in LR, C1 in PR, C3 in SR are the same constraints). Heavier refrigerants pull the suction
  pressures to the 2 bar floor.
- Case B steady (best point): the same 15; FF-3 at zero, FF-1 and FF-2 in use.
- Case A + vent: the 12 plus sr.Pl.

### 2.3 What each ratio control holds (`composition_states.json`)

Inventory M = 600 s × F (ratios.py, **[ASUMSI]**). Loss 1 % of M per day at the loop composition (**[ASUMSI]**, all
loss flows scale linearly with it). Move at total R = 0.001 (ratios.py diagnostic, **[ASUMSI]**). The fastest move uses
a constant make-up mix on the ray from x0 through x* (linear programme, `move_plan`).

| Loop | Case | Held at steady state | Move from the base |
|---|---|---|---|
| PR (F 14,976 mol/s, M 9.0e6 mol) | A | R_FF-3 = 0 | none |
| | B hold | R = 0 after the move | pure C3 at 13.9 mol/s (2,200 kg/h), equal withdrawal, 0.13 inventories, 21.7 h |
| | B steady | C2 0.641 mol/s (69.4 kg/h, R 4.6e-5), C3 0.325 mol/s (51.5 kg/h, R 2.3e-5), FF-3 0 | C3, 16.2 h |
| LR (F 5,605, M 3.4e6) | A | R_FF-1 = 0 | none |
| | B hold | R = 0 after the move | C2 4.93 mol/s (533 kg/h) + C3 0.53 mol/s (84 kg/h), 0.31 inventories, 52 h |
| | B steady | FF-1 0.023 mol/s (1.4 kg/h, R 4e-6), C2 0.328 (35.5 kg/h, 6.1e-5), C3 0.024 (3.8 kg/h, 4e-6) | asymptotic, 768 h to 99 % at R 0.001 |
| SR (F 6,110, M 3.7e6) | A | R_FF-2 = 0 | none |
| | A + vent | R = 0 after the move (vent closed) | FF-2 6.11 mol/s (371 kg/h, R 0.001) against an equal SR-separator vapour vent (MW 23.4, 515 kg/h to fuel gas), 0.0255 M = 93,500 mol, 4.3 h |
| | B hold | R = 0 after the move | C2 5.89 mol/s (638 kg/h) + N2 0.52 mol/s (52 kg/h), 0.055 inventories, 9.2 h |
| | B steady | FF-2 0.301 mol/s (18.3 kg/h, R 4.5e-5), C2 0.133 (14.4 kg/h), N2 0.030 (3.1 kg/h) | asymptotic |

Energy and product effect of the make-up flows: the steady flows are 0.02–1 mol/s against circulations of
5,600–15,000 mol/s and a feed of 10,328 mol/s (< 1e-4). They are not added to the energy balance (Decision D4).

### 2.4 Verification

- Reproduction: B hold equals the equipment/06 joint optimum (−163.253) to 0.01 USD/h. The FF-3 derivative is +10.343
  per 0.1 % (06: 10.343). FF-1 is +0.93 (06: 0.825) and FF-2 +1.29 (06: 1.153). equipment/06 dropped the components
  the loop does not hold (`composition.restrict`: no N2 into LR, no C3 into SR); here they enter, and they cost the
  difference.
- Multistart, case B hold (`multistart_Bhold.json`): starts at the base, the equipment/06 joint and SR optima, the
  steady optimum and random compositions ±0.04 (seed 1812). 6 of 7 starts end valid at 18,056.6989 USD/h; they spread by
  less than 1e-6 USD/h, all at the same composition. One random start found no accepted first stage.
- Grid sections through the B-hold optimum: the weights of each loop are moved in pairs (one source
  up, the largest weight down), with the other loops held at their optimum weights and every operating DOF free.
  Steps are ±0.01 and ±0.02 (`grid_Bhold.json`), and ±0.0025 and ±0.005 (`gridfine_Bhold.json`). 29 of 49 points
  are valid.
  Every one lies above the optimum: the smallest rise is +0.007 USD/h (PR C3 +0.0025; the PR C2/C3 direction is the
  flattest, +0.12 at ±0.01). The steepest is PR toward FF-3 (+38 USD/h per 0.0025). 20 points ended at the IPOPT
  iteration limit or found no accepted stage. Those failures sit mostly at the larger steps toward a heavier LR and in
  the SR C2 and N2 directions; none of them is valid, so none is evidence against the optimum.
- Multistart, case B steady (`multistart_B.json`, same starts): 6 of 7 valid. Two (e06 SR, random 3) end at 18,188.693,
  four at 18,189.279 (the guarded point), and one random start found no accepted stage. Reported: 18,188.69.
- No negative loss anywhere (§3).

### 2.5 Comparison with equipment/06 (−163.25 USD/h joint)

- Simultaneous against per-loop: equipment/06 reached −163.25 by trust-region continuation in composition with the
  operating DOF free, starting from the per-loop optima combined. From the base the joint continuation there stopped
  at −135.7 (16 Dec note in `composition_run.opt`). Here one NLP with the make-up balance reaches the same point from the
  base in 4 stages, and from every multistart point.
- The pr.cond guard: both runs replace pr.cond by `pr.b0 = L!` with a 0.001 K margin. The margin costs 0.11 USD/h, which
  is why ΔJ is −163.37 against the same-guard fixed point and −163.25 against v10.
- The stored regime: equipment/06 ended with `pr.b0 = L!`, `RPC-LP.sr6 = V!`. Here the optimum ends with `pr.b0 = L!`,
  `RPC-LP.lr6 = L!`, and `RPC-MP.lr5` released to 2P. J is the same to 0.01 USD/h, and no guard binds except the PR
  condenser one. The regime is therefore not what sets the optimum.
- What equipment/06 could not show: which sources reach the optimum (C2, C3, N2; no NG), how much must be exchanged
  (§2.3), and the long-run steady state (−31.26 with NG make-up traces).

## 3. Self-optimising control with composition free (`soc_Bhold.json`)

Exact local method (Alstad, Skogestad & Hori 2009, J. Process Control 19(1), 138–148) at the case-B hold optimum, on
the composition-free NLP (`ws1_soc.LocalW`, the `control.Local` machinery extended to measurement expressions,
dependent-row removal and trace-component handling). Disturbances as `control.Local`: feed ±3 % [ASUMSI], TswOut ±3 K (the
seawater range 3/6/9 °C, PLAN §0), feed temperature ±2 K [ASUMSI], feed N2 ±0.002 [ASUMSI]. Noise at benchmark level (Verheyleweghen & Jäschke, undated author preprint, 37 pp.; year and page to confirm; as
`soc_region.py`): 1 K, 0.2 bar low side, 1 bar high side, 1 % flow; warm-end ΔT √2 K. Composition analyser 0.002 mole
fraction and make-up flow ratio 1 % of each make-up flow **[ASUMSI]**. L_avg = ½‖M‖²_F (unit normal d', n'),
L_worst = ½σ_max(M)² (‖[d'; n']‖ ≤ 1), USD/h, as `control.Local.designH`.

- Free DOF k = 6 (1018 variables, 994 equalities and fixed variables, 18 active constraints after removing the 3 that
  depend on others). 5 free composition directions (PR 1, LR 2, SR 2), 1 free fast DOF. With the composition fixed,
  v10 has 4 free fast DOF. Here three of them become the new active constraints (lr.Pl, sr.Pl, RPC-MP.UA).
- Juu eigenvalues 1.68 … 26,869 (positive definite). Reduced gradient at the optimum 4e-6.
- Case A: the make-up weights are all at zero, so there is no free composition direction. The SOC structure is v10's
  fast layer at fixed composition (4 free DOF), with R_FF-k = 0. With the SR vent, one composition direction is free
  (the SR vent exchange). Its CV is the SR N2 fraction or the vent ratio, and sr.Pl joins the active set.

| Structure (slow layer + fast layer) | Slow-layer CVs | L_avg | L_worst | L_avg from d: feed / Tsw / Tin / N2 |
|---|---|---|---|---|
| H over all 42 candidates (exact local) | combination | 0.87 | 0.46 | 0.00 / 0.01 / 0.02 / 0.05 |
| H over fast + warm-end ΔT only (20) | none | 326.8 | 323.9 | 0.69 / 0.18 / 0.08 / 0.02 (rest: noise) |
| constant make-up ratios + H(fast) | pr.w.C3, lr.w.C2, lr.w.C3, sr.w.C2, sr.w.N2 | 356.7 | 342.5 | 325.7 / 14.3 / 0.66 / 5.1 |
| analyser compositions + H(fast) | pr.xC3, lr.xC1, lr.xC3, sr.xN2, sr.xC2 | 831.0 | 814.2 | 325.7 / 14.3 / 0.66 / 5.1 |
| pressure + analysers + H(fast) | sr.Pm, pr.xC2, lr.xC1, lr.xC3, sr.xC1 | 19.0 | 14.3 | 2.43 / 13.6 / 0.37 / 0.09 |
| warm-end ΔT + analysers + H(fast) | NGPC-LP.dTwarm, pr.xC2, lr.xC1, lr.xC3, sr.xC1 | 26.3 | 18.0 | 2.64 / 15.7 / 0.73 / 0.09 |
| best 6 single measurements (exhaustive, 1.95e6 sets) | F.pr1, PR.Tmix, SR1.T2, lr.w.C2, lr.w.C3, sr.w.C2 | 9.70 | 5.00 | 3.73 / 2.97 / 0.36 / 0.11 |
| second best | F.pr1, PR.Tmix, SR1.T2, lr.w.inventory, lr.w.C3, sr.w.C2 | 9.83 | 5.00 | 3.73 / 2.97 / 0.36 / 0.11 |
| third best | F.pr1, PR.Tmix, SR1.T2, lr.w.C2, lr.w.C3, sr.xC1 | 9.95 | 5.02 | 3.76 / 2.97 / 0.36 / 0.09 |

Every loss is ≥ 0 (Juu positive definite; the losses are quadratic forms). The candidates are 17 fast measurements
(as `control.Local`), 6 warm-end ΔT, 11 analyser mole fractions (pr C1/C2/C3, lr N2/C1/C2/C3, sr N2/C1/C2/C3) and
8 make-up weights. A ratio setpoint R_kj fixes w_kj = R_kj / Σ_j R_kj. An analyser fraction held at a constant
value is the same as an analyser key ratio held at a constant value: locally they span the same subspace.

Two-layer rows: the slow layer holds n_c = 5 individual composition CVs, and the fast layer is the exact-local
combination of the fast measurements for the remaining DOF. It is designed on the reduced problem with the slow CVs
closed: u = A δ + N v, v* = K δ, Ỹ = G_v K + G_δ, H_f' = (Ỹ Ỹ')⁻¹ G_v. Each slow set is the best by exhaustive search
over the candidates.

Nonlinear check (`seawater_Bhold.json`): J with the composition held at x*(0) against J* re-optimised at d. The
re-optimised composition must be reachable from x*(0), i.e. from the inventory that is in the loops after the move.
| Disturbance | J*(d), composition re-optimised | J, composition at x*(0) (constant R) | loss of constant R | J, base composition | loss of the base composition |
|---|---|---|---|---|---|
| seawater 3 °C (Tsw 9) | 17,519.30 | 17,530.14 | 10.84 | 17,640.88 | 121.6 |
| seawater 9 °C (Tsw 15) | 18,609.53 | 18,614.53 | 5.00 | 18,832.17 | 222.6 |
| feed −3 % | 17,338.03 | 17,347.67 | 9.64 | 17,502.45 | 164.4 |
| feed +3 % | 18,798.56 | no valid point (`feed3_Bhold.json`) | ≥ 5 (see below) | 18,958.18 | 159.6 |

All losses are ≥ 0. Re-optimised at d, the PR moves back toward C2 at 3 °C (C3 0.286) and further to C3 at 9 °C (C3
0.369, on the +0.1 box). At feed +3 % the LR gets lighter through FF-1 (w 0.005, NG): the P&ID ratio control has an
economic role when the feed rises with the LR motor at its limit. The earlier separate study (composition_dist) gave
11.4 and 25.2 USD/h for seawater ±3 K with the composition held. It moved in both directions inside a box, whereas
here the moves are reachable from x*(0).

Feed +3 % with the composition held is reached by continuation from the re-optimised composition toward x*(0)
(`ws1_run.py feed3`). At 25 % of the way J is +1.17 USD/h, at 50 % +2.90, both valid. At 75 % J is +5.10 with a phase
mismatch, and at 100 % IPOPT finds no step. These continuation points use pr.cond for the fixed composition, so they
can differ from the guard by about 0.1 USD/h. Holding the composition at x*(0) thus costs at least 5 USD/h at feed
+3 %, and may leave no valid operating point there.

Reading:
- Composition held constant (constant R, or the analysers held) is the textbook choice. Against seawater it costs
  about 11 USD/h (nonlinear, 3 °C) and 5 USD/h (9 °C), close to the linear 14.3. Against feed changes the linear loss
  is large (326), because with lr.motor, lr.Pl, sr.Pl and five UA limits active, only one fast DOF is left. A feed
  increase is then absorbed by the composition or not at all. Nonlinearly, feed −3 % costs only 9.6: the active set
  changes, so the linear number does not apply on that side. Feed +3 % costs at least 5 and may have no valid point.
  The re-optimised plant takes the extra feed by making the LR lighter with FF-1. The linear feed figure is therefore
  a fixed-active-set bound. The feed direction needs region switching (as `soc_region.py`, WS4), not one H.
- The best structure found, six single measurements [F.pr1, PR.Tmix, SR1.T2, lr.w.C2, lr.w.C3, sr.w.C2], holds the LR
  make-up ratios and the SR C2 ratio constant. The PR composition and the SR N2 then follow from three fast
  measurements (PR flow at MP, PR mixing temperature, SR LP-stage discharge temperature), with the make-up ratios as
  slow MVs. L_avg 9.7 USD/h, L_worst 5.0 USD/h, against 0.87 for the full combination.
- Composition moves are one-sided with the case-B sources. C2 and C3 make-up make a loop heavier. A lighter loop needs
  FF-k (NG, which brings N2 and C3) or a light-end vent, i.e. a change of active set (an FF weight leaving zero). The
  linear analysis treats the composition directions as two-sided. A disturbance that asks for a lighter refrigerant is
  served only through that region change.
- Dynamics: a composition move takes 9–52 h at R = 0.001 (§2.3), against minutes for the fast layer. The composition
  CVs belong to a slow layer, with their setpoints changed on the seawater (seasonal) time scale.

## 4. Open items

- Source of C2, C3 and N2 make-up (System 26 fractionation, purity, pressure): WS6. Case B rests on it.
- A methane make-up without C3 and N2 (e.g. end-flash gas) would remove the trace penalty of the steady case: not on the
  P&ID.
- Vent position and the outlet of the withdrawal (fuel gas or flare): CONTEXT §14.1, still open. The vent here is
  linearised at the base vapour composition.
- Inventory M and loss rate L are [ASUMSI]; every flow and time in §2.3 scales with them.
- B steady is multimodal in the stored phase regime (two local optima 0.59 USD/h apart). `composition_states.json`
  carries the run from the base (18,189.28).
- SOC across active-set regions with composition free (region switching as `soc_region.py`): not done here (WS4).

## Decisions

| # | Decision | Choice | Why | What changes otherwise |
|---|---|---|---|---|
| D1 | Parametrisation | allcomp z variables + make-up weights with the balance as equality constraints | weights are what the ratio controls set; z carries the thermodynamics; neither alone covers reachability and new components | z alone: compositions no source can reach (equipment/06 style); weights alone: fixed support |
| D2 | Withdrawal composition | at the loop composition (compressor discharge vapour) [ASUMSI]; vent case separately at the two-phase valve outlets | the only outlet that keeps the reachable set a convex hull; the vent is the light-end option asked for case A | a phase-selective outlet gives the vent results of §2.1 (SR −33.7) |
| D3 | Two holding modes | hold (move, then R = 0) and steady (continuous make-up against loss) | case A has no steady state with R > 0; the hold mode is the reachable set, the steady mode the long run | reporting only steady would show case A infeasible and case B −31.26 |
| D4 | Make-up flows not in the energy balance | flows < 1e-4 of the circulations | below the closure tolerance of v10 (1 kW) | an explicit stream would add < 0.01 USD/h |
| D5 | pr.cond in the composition-free model | in-model guard pr.b0 = L!, 0.001 K | pr.cond is computed for one composition | 0.11 USD/h offset, stated in every ΔJ |
| D6 | Composition floor | 1e-9 for components a source can bring | x ln x and IPOPT bound relaxation give NaN at 0 | none measurable (< 1e-4 USD/h) |
| D7 | Inventory, loss, move rate | M = 600 s × F, 1 %/day, R_move = 0.001 [ASUMSI] | ratios.py basis; no plant data | flows and times scale linearly |
| D8 | Case-B sources | pure C2 and C3 to PR and LR; pure C2 and N2 to SR [ASUMSI] | the optimum directions (heavier PR, LR; more C2 in SR) need them; SR C3 is not wanted | with C3 to SR as well the hull grows; not used by the optimum |
| D9 | Analyser and ratio noise | 0.002 mole fraction; 1 % of each make-up flow [ASUMSI] | benchmark-level, no vendor data used | the analyser rows of the loss table scale with the noise squared |

## Commands (from a clean process, repo root)

`opt_A`, `opt_B`, `opt_Bhold` and `sectionsA` were written by earlier revisions of `ws1_core.py`. Those revisions
differ only in the guard release from the guarded solution and in the cleaning of held weights below 1e-7. A rerun of
`opt B` can therefore end at either B-steady local optimum (18,188.69 or 18,189.28).

    cd model/v10
    export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
    python3 -I ws1_run.py opt A            # ~3 min
    python3 -I ws1_run.py opt Bhold        # ~3 min
    python3 -I ws1_run.py opt B            # ~10 min
    python3 -I ws1_run.py sectionsA        # ~25 min
    python3 -I ws1_run.py states           # seconds (reads opt_*.json)
    python3 -I ws1_soc.py Bhold            # ~3 min
    python3 -I ws1_run.py multistart Bhold # ~20 min
    python3 -I ws1_run.py grid Bhold       # ~25 min
    python3 -I ws1_run.py gridfine Bhold   # ~12 min
    python3 -I ws1_run.py seawater Bhold   # ~30 min (writes seawater_Bhold.json, needed by feed3)
    python3 -I ws1_run.py feed3 Bhold      # ~6 min
    python3 -I ws1_run.py multistart B     # ~25 min
