# WS2e · Drums, separators and accumulator (equipment 40–52)

Moves the 3 Oct goal through Pak Risvan's 12 steps per equipment by ID/tag: the thirteen vessels of System 25 on the
redrawn P&ID, each as its own unit on the v10 basis (Peng–Robinson, composition fixed at the v10 mode I values), with the
check that they carry no steady-state degree of freedom and with their level or pressure loops. Also records where a
drum holdup touches the composition layer (Jensen & Skogestad 2007, Remark 3).

## Scope and files

| Equipment | P&ID id | Kind | v10 representation | Folder |
|---|---|---|---|---|
| 40–43 | td1–td4 | PR drum after the level valves lv1–lv4 | merged with the exchanger cold side (stream map D3) | `equipment/40-td1/` … `43-td4/` |
| 44 | pr-acc | PR receiver after the condensers | mass balance only; pr.cond active | `equipment/44-pr-acc/` |
| 45–46 | pr-aux1/2 | PR drum with side exchanger | not in v10 (reading R2 [ASUMSI], WS6) | `equipment/45-pr-aux1/`, `46-pr-aux2/` |
| 47–48 | pr-sd-mp/lp | PR suction knock-out drums | no equations | `equipment/47-pr-sd-mp/`, `48-pr-sd-lp/` |
| 49 | lr-sd | LR suction knock-out drum | no equations | `equipment/49-lr-sd/` |
| 50 | lr-drum | LR separator after lr-jt | two-phase stream to the shell (D6) | `equipment/50-lr-drum/` |
| 51 | sr-sd | SR suction knock-out drum | no equations | `equipment/51-sr-sd/` |
| 52 | sr-drum | SR receiver 25-VD-114 (Havtil 2024 p. 9) | two-phase stream to the shell (D6) | `equipment/52-sr-drum/` |

Each folder: `README.md` (12 steps, closing table No | Quantity | Value | Status | Source), `code/run.py`,
`results/steps.json`. Shared code `equipment/tools/ws2e/`:

- `cases.py`: plant states of the base and six disturbance cases (seawater 3/9 °C = Tsw 9/15 °C, feed ±5/±10 %), v10
  optimum from `loops.start()` + `loops.solve_free` at `composition.at_d`, warm-case start rule (WS6), each re-evaluated
  with `site.run`; stores the drum streams (prLiq, prSub1/2, prJT1/2, prMPv, prLPv, lrJT, lrRet, srJT, srRet), flows and
  core split. Output `equipment/tools/ws2e/runs/cases.json`.
- `drum.py`: the drum model (flash, closures, holdup and vessel, feasibility, DOF check, composition shift, SIMC loops);
  `readme.py`: the README from `steps.json`.

Nothing is written to `model/v10/results`.

## Method

- Steps 1–2: inlet = the neighbour's outlet in v10 mode I (stream map ids S13–S63); all inlets agree with
  `stream_map.json` to the printed digits (README §11).
- Step 3: adiabatic Peng–Robinson flash at the drum state with each outlet phase re-evaluated on its own (closure is a
  test). td1–td4 carry two readings: (a) separator after the level valve with once-through boiling in the core (US
  6,253,574 as quoted in WS6.md §2; identical to v10), closing on its own; (b) thermosiphon drum + channel (the unit card),
  closing only with the section duty booked to it (VERIFY.md 2b). Holdup V_N = 5 min of liquid inflow [ASUMSI]; horizontal
  drums L/D 3, diameter from the liquid or from 80 % of the Souders–Brown velocity (K 0.12 m/s horizontal, 0.07 m/s
  vertical knock-out [ASUMSI]); 2 m static head for the no-flash check of liquid outlets [ASUMSI].
- Steps 4–8: every drum has J_unit = 0 and zero steady-state DOF (valve MVs − holdups without steady-state effect;
  Jensen & Skogestad 2009); check: the level model taken to steady state at 40 % and 60 % setpoints gives outlet flows equal
  to ~1e-11 mol/s, ΔJ = 0.
- Steps 9–11: feasibility over Tsw 9/12/15 °C and feed ±10 % with the vessel fixed at its base size: phase at entry,
  residence time ≥ 3 min [ASUMSI], vapour velocity ≤ Souders–Brown, head subcooling > 0, suction superheat ≥ 10 K.
  J* of every re-solved case equals the stored case results (ws6/sens.json, ws2b/runs/dist.json) to < 1e-6 USD/h, except
  feed −10 % (+0.149 USD/h, solved directly instead of by continuation; same active set as stored).
- Step 12: SIMC (Skogestad 2003). Levels: integrator k' = 100 v_L/V_N, θ 1.5 s [ASUMSI]; tight τc = θ; averaging from
  Kc,min = Δu0/Δymax (Skogestad 2006; 10 % flow step, ±25 % span [ASUMSI]) gives τc ≈ 750 s for every drum (the 5-min
  holdup basis makes it the same). Suction pressures: first order (fixed suction volume flow at fixed speed [ASUMSI]),
  τ = V_gas/Q_V with the emulator's V_gas = 42.4 m³.

## Results

| Unit | Inlet (base) | Vessel [ASUMSI] | Feasibility 5 cases | Loop |
|---|---|---|---|---|
| td1 | S22 −26.52 °C, 8.761 bar a, 1,089 mol/s, β 5.19 % | D 3.29 m (vapour), V_N 22 m³ | pass; t_res 4.5–5.9 min, u/u_max ≤ 0.92 | level → lv1, tight |
| td2 | S23 −57.50 °C, 3.109 bar a, 1,254 mol/s, β 3.39 % | D 4.40 m, V_N 24 m³ | pass | level → lv2, tight |
| td3 | S24 −26.52 °C, 8.761 bar a, 8,440 mol/s | D 9.15 m equivalent (parallel drums), V_N 173 m³ | pass | level → lv3, tight |
| td4 | S25 −57.50 °C, 3.109 bar a, 4,193 mol/s | D 8.04 m equivalent, V_N 82 m³ | pass | level → lv4, tight |
| pr-acc | S13 12.00 °C, 23.479 bar a, 14,976 mol/s, saturated | D 6.71 m, V_N 355 m³ | pass (saturated liquid at Tsw 9) | floating; slow inventory loop on FF-3 |
| pr-aux1/2 | 707.2 / 375.5 mol/s (Table E.5 via WS6), MP / LP | D 2.65 / 2.41 m | pass | level → drum valve, tight |
| pr-sd-mp | S28 −1.33 °C, 8.561 bar a, 9,529 mol/s, 10 K superheat | D 9.17 m vertical | dry, 10 K in every case, u/u_max ≤ 0.90 | suction pressure via pr-k2 speed |
| pr-sd-lp | S31 −31.22 °C, 2.909 bar a, 5,447 mol/s | D 8.71 m | pass | via pr-k1 speed |
| lr-sd | S47 −60.37 °C, 2.063 bar a, 5,605 mol/s | D 9.02 m | pass | via lr-k speed |
| lr-drum | S44 −93.48 °C, 2.263 bar a, β 6.59 %; V 369.1 / L 5,236.1 mol/s | D 4.06 m (liquid), V_N 79 m³ | pass; t_res 4.8–5.1 min | floating; inventory via FF-1 |
| sr-sd | S62 −88.21 °C, 2.126 bar a, 6,110 mol/s | D 8.31 m | pass (u/u_max ≤ 0.96) | via sr-k1 speed |
| sr-drum | S58 −158.97 °C, 2.326 bar a, β 6.54 %; V 399.7 / L 5,710.6 mol/s, y_N2 0.614 | D 3.76 m, V_N 63 m³ | pass; t_res 4.2–5.5 min | floating; inventory via FF-2 |

Closures: separators (a) and lr-drum, sr-drum: mass ≤ 4e-8 kg/s, energy ≤ 7e-8 MW; td1–td4 with the section duty booked
(15.371 / 19.881 / 119.094 / 66.488 MW): 0 by construction of the v10 cold side, as VERIFY.md 2b says.

Findings:
1. **Thermosiphon reading of td1–td4 is inconsistent with v10's profile.** With drum liquid recirculated into the channel
   inlet (reading b), the cold-end approach of the section falls from 6.85 K (MP) / 5.17 K (LP) to zero at a recirculation
   of R/F ≈ 0.90 (MP) and 0.54 (LP). The v10 duties need once-through boiling (reading a), which is what the MFC patent
   describes. In reading (b) the drum vapour leaves saturated (−10.60 °C at MP vs v10 −1.33 °C); the 10 K superheat is
   0.62 / 0.58 / 4.83 / 1.93 MW of the four section duties.
2. **Receiver 25-VD-114:** the v10 SR composition boils at −156.63 °C at the Havtil 3.1 barg (4.11 bar a), 0.4 K from
   the plant's −157 °C; v10 lets down to 2.326 bar a because the SR suction sits at the 2 bar bound (WS6 open item).
3. **Accumulator:** a receiver after the condenser without a valve makes the condenser outlet saturated (J&S 2007 §2.2.2),
   i.e. it holds v10's active constraint pr.cond by itself. Margin against flashing in the outlet line is only the static
   head (0.16 K for 2 m).
4. **Suction dynamics:** with the emulator's 42.4 m³ per level, τ = 0.9–1.9 s and a 10 % flow step gives 0.18–0.56 bar
   peaks under tight SIMC; adding a knock-out drum of the computed size gives τ 32–84 s and peaks 0.015–0.03 bar. The
   emulator buffer is a fast reading of the suction dynamics.
5. **Composition caveat:** drums whose liquid differs from the loop composition shift the circulating composition when
   their holdup moves (Remark 3). Per 1 % of the loop charge moved into the drum: td1–td4 reading (a) |Δz| ≈ 1e-4
   (flash liquid close to z), reading (b) Δz_C2 +0.0033 (MP) / +0.0042 (LP) with the dew-point liquid;
   lr-drum Δz_C1 +0.0004; sr-drum Δz_N2 +0.0004. The SR receiver vapour is 61 % N2: a vapour bleed there removes N2
   first. Not a steady-state DOF at fixed composition; relevant to WS1's slow layer.
6. Level loop choice: tight for td1–td4 and pr-aux1/2 (head and wetted height set the duty); floating with a slow
   inventory loop for pr-acc, lr-drum, sr-drum (largest holdup of each loop, Rule 2; no valve of their own on the P&ID);
   suction drums have no level loop (alarm/trip), pressure is the compressor's loop.

## Reproduce

```
cd /home/user/830102726
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I equipment/tools/ws2e/cases.py     # ~6 min, runs/cases.json
python3 -I equipment/tools/ws2e/drum.py                                                 # all 13 folders (~1 min)
python3 -I equipment/40-td1/code/run.py                                                 # one folder
```

## Open

- Holdup times, vessel sizes, Souders–Brown coefficients, head, loop delays: all [ASUMSI]; the separator-design holdup
  table (Svrcek & Monnery 1993) was not opened at source.
- The real arrangement of td1–td4 (once-through vs thermosiphon, and the circulation ratio) needs the core layout, which
  is not public; reading (a) is the one consistent with v10.
- pr-aux1/2 rest on WS6's reading R2; their level assignment (aux1 MP, aux2 LP) is [ASUMSI].
- The emulator has no liquid holdups; if it gets them, take V_N from `results/steps.json` (vessel.V_N_m3).

## Decisions

| Decision | Choice | Why | What changes otherwise |
|---|---|---|---|
| Plant states per case | re-solve the 7 cases on v10 (cases.py) and check J* against the stored results | the stored case files hold no stream states | none: J* matches (feed −10 % +0.15 USD/h) |
| td1–td4 base reading | (a) separator, once-through boiling; (b) thermosiphon shown with the recirculation check | (a) equals v10 and the patent text; (b) breaks the v10 cold-end approach at R/F ≈ 0.5–0.9 | with (b) as base, the precooler duties and v10's PR optimum would need revisiting |
| Holdup basis | 5 min of liquid inflow, min 3 min in any case | typical separator holdup of a few minutes | volumes scale linearly; averaging τc scales with it |
| Vessel diameter | max(liquid, 80 % of Souders–Brown) | both checks must hold at the base | vapour-sized drums above ~5 m are equivalent parallel drums |
| Suction pressure dynamics | first order with V_gas = 42.4 m³ (emulator), sensitivity with the drum volume | consistency with WS5 | real suction volume likely larger: slower, smaller peaks |
| pr-aux1/2 | reading R2, aux1 at MP (707.2 mol/s), aux2 at LP (375.5 mol/s) | WS6 flows per level; P&ID does not show which level | swap of the two cards only |
| Separator/receiver levels | floating with a slow inventory loop (FF-1/FF-2/FF-3) | J&S 2007 Rule 2; no valve of their own on the redrawn P&ID | tight control would take the let-down valve away from the superheat loop |
