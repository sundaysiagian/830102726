# WS2a: ratio controls FF-1, FF-2, FF-3 as units (12 steps each)

Moves the 3 Oct goal: the refrigerant composition is an operating variable, and FF-1/2/3 are the valves that move it.
Units: `equipment/10-ff1/` (FF-1 + rv-1, NG -> LR at the LCHX inlet), `equipment/11-ff2/` (FF-2 + rv-2, liquefied NG ->
SR at the SCHX inlet), `equipment/12-ff3/` (FF-3 + rv-27, "from System 27" -> PR LP vapour header). Each has
`README.md` (steps 1-12, closing table No | Quantity | Value | Status | Source), `code/run.py`, `results/steps.json`,
`results/fig_steps.png`. Shared code: `equipment/tools/ws2a/` (`ff.py` model, `steps.py` steps, `readme.py`,
`v10_seawater.py`, `v10_seawater_fill.py`, `v10_extend.py`; v10 points in `results/`).

## Method

- Steps 1-2: streams from `equipment/00-plant-map/stream_map.json` (v10 mode I, PR): source at the take-off
  (S04 = S05, S07 = S08; S33 for FF-3 with state [ASUMSI]), loop stream at the injection (S42, S55, S31), wild flow
  (S47, S62, S11). After-valve state recomputed by PH flash and checked against the map (S06, S09); mixed stream
  at R = 0 ... R_max by component and enthalpy balance + PH flash.
- Step 3: valve by the IEC 60534-2-1 sizing equations (gas: Y, xT; liquid: FL, FF, pv), equal-percentage
  characteristic, sized for 1 kg/s fully open [ASUMSI] (covers the Havtil 2024 leak rate 0.88 kg/s); mixing balance;
  inventory dynamics dM/dt = m - L - b, M dx/dt = m (z - x), theta(t) = 1 - exp(-R F t/M), M = 600 s of circulation
  (ratios.py [ASUMSI]).
- Step 7: J_unit(R) = cycle average over T_c = 7 d of dJ*(theta(t)), dJ*(theta) = v10 plant cost change with the
  loop composition moved along the make-up direction and every other DOF re-optimised (equipment/06 make-up runs to
  theta 0.04, `v10_extend.py` beyond, up to the ±0.1 composition bound); FF-3 adds the price of the PR LP superheat
  taken by the injected liquid (pr2 superheat shadow price 7.59 USD/h per K).
- Step 8: inventory band at the end of the cycle (±0.5 % [ASUMSI]), valve range, source availability (1 %
  [ASUMSI]), composition bound ±0.1, composition rate 0.005 /h [ASUMSI], phase at the injection.
- Disturbances: seawater 3 / 9 degC (Tsw 9 / 15, own v10 runs by continuation), feed flow ±5 % and feed N2
  ±0.5 %-point (equipment/06 composition_dist slopes, curve scaled), inventory loss (0; L0 from the whole-plant
  cold vent + diffuse emissions, Equinor Årsrapport 2024 p. 7, split by inventory mass [ASUMSI]; 10 L0; L0 + the
  9,278 kg leak of Havtil 2024 p. 27 refilled within the cycle).
- Steps 9-11: J_unit over (R, L) with every constraint line; IPOPT (CasADi) on min_R J_unit with five starts;
  4,001 + 2,001-point grid check.
- Step 12: four CV candidates (constant R, constant m, GC key composition, inventory level with the ratio station
  as inner loop) under every disturbance x loss case x measurement error (-1/0/+1: flow 1 % (Verheyleweghen & Jäschke benchmark level), GC 0.001 [ASUMSI], level 1 % of
  span [ASUMSI]); loss against the unit optimum for the feasible cases; control loops tuned by SIMC vs ZN
  (equipment/tools/tuning.py): make-up flow loop, composition loop from tau = M/m, inventory loop (integrating);
  dynamic leak test with and without the composition rate limiter.

## Results

| Unit | dJ* per 0.1 % theta, Step-7 fit slope (USD/h) | v10 point at theta = 0.001 (eq. 06) | Seawater 3 / 9 degC (USD/h per 0.1 %) | R* at L0 | J_unit* L0 / 10 L0 / leak (USD/h) | Kv_max (m3/h) | Inventory CV feasible, worst loss | Constant R / m / GC feasible |
|---|---|---|---|---|---|---|---|---|
| FF-1 | 0.821 | 0.825 | 0.626 / 1.036 | 2.49e-06 | 1.04 / 34.6 / 49.8 | 3.238 | 84/84, 0.15 USD/h | 32 / 35 / 35 of 84 |
| FF-2 | 1.153 | 1.153 | 1.043 / 1.271 | 2.49e-06 | 1.45 / 42.6 / 75.2 | 4.157 | 84/84, 0.14 USD/h | 32 / 35 / 28 of 84 |
| FF-3 | 10.443 (+4.50 per 0.001 R, superheat) | 10.343 | 11.065 / 9.911 | 2.49e-06 | 13.26 / 478.9 / 210.3 | 1.981 | 84/84, 1.66 USD/h | 32 / 35 / 35 of 84 |

The fit slope is the derivative of the Step-7 polynomial at theta = 0; the v10 value is the solved point at
theta = 0.001 (FF-3: 10.443 fit, 10.343 v10). WS1's case-A slopes (full feed components in the make-up
direction: FF-1 0.93, FF-2 1.29 USD/h per 0.1 %) are about 12 % higher than the v10 points here (0.825 / 1.153);
the units here restrict the make-up direction to the loop's support (N2 dropped for FF-1, C3 for FF-2; Decisions).

In every case (7 disturbances x 4 loss cases per unit) IPOPT finds R* on the inventory bound (or R = 0 without a
loss), the grid check agrees within 1e-11 USD/h, and no negative loss occurs. Every source on the P&ID is
methane-rich, so J_unit rises monotonically with R: the economic optimum of each ratio control is "replace the loss,
no more". The make-up for the loss is below the valve's controllable range (Kv_max/50), so the valve works
intermittently, which the level-based inventory CV does by itself. Leak test (0.77 kg/s for 3.35 h, Havtil 2024):
the 1 kg/s valve holds the inventory within 0.12-0.46 %; with the composition rate limiter the inventory dips by
1.3-7.5 % (PR, SR, LR), so the selector must give the inventory priority during a leak. Cross-check with WS1's
`composition_states.json` (case A, P&ID sources only): plant optimum weight on FF-1/2/3 of 5e-8 / 1e-7 / 9e-10,
the same result; WS1's assumed loss (1 % of M per day) is close to the 10 L0 case here.

## Open

- Loop inventories and the loss split are [ASUMSI]; R* and J_unit scale with them.
- Loop outlets unknown (CONTEXT 14.1); the upper inventory line assumes none.
- System 27 stream state (S33) unknown; FF-3 uses -155 degC, 10 bar [ASUMSI] (WS6 item). Under the second reading
  of "from System 27" (PR returning from System 26/27, research note A1) FF-3 moves no composition.
- FF-2: v10 points beyond theta 0.03 fail the site-flash check (RPC-LP.sr5 labelled 2P in the model, V by the site);
  J_unit continues the fit along its tangent there, which lies up to 24 % below those points at theta <= 0.16, so the
  SR leak case (theta about 0.12) is an underestimate. A guard rule for "model 2P, site V" in composition.solve_at
  would fix it (v10 code, not owned here).
- Seawater curves come from two v10 points each (theta 0.0025, 0.01), the nominal shape scaled.

## Decisions

- **Unit objective as a cycle average.** · J_unit = time average of dJ*(theta(t)) over a 7-day composition cycle. ·
  With a methane-rich source and a loss at the loop composition, any sustained R > 0 drives x towards z; there is no
  steady state with make-up, so a horizon is needed; one week matches a periodic correction by component make-up
  and vent/drain (research note A4). · A 1-day cycle gives R* = 0 (the band carries a day of loss); a 30-day cycle gives J_unit 12.3 / 16.1 / 169 USD/h
  (FF-1 / FF-2 / FF-3) instead of 1.04 / 1.45 / 13.3.
- **Inventory as the binding constraint.** · Inventory at the end of the cycle within ±0.5 % of M (both sides,
  since no outlet is known). · Without it R* = 0 always (the loop would run down); with it the economic optimum is
  "make up the loss, no more". · A wider band moves R* down proportionally.
- **Loss rate from emissions.** · L0 = whole-plant cold vent + diffuse emissions (21.4 kg/h) split by inventory
  mass. · Only public number of the right kind; an upper bound for refrigerant loss. · With M = 600 F this gives the
  same R*(L0) = 2.49e-6 for every loop (L0/F and M/F are then equal across loops).
- **Make-up direction restricted to the loop support.** · N2 of the NG dropped for FF-1, C3 dropped for FF-2 (as
  equipment/06 and v10, whose loop supports are fixed). · v10 cannot carry a new component in a loop. · N2 entering
  the LR loop at 1.8 % of the make-up is not costed.
- **Injection points from the stream map.** · FF-1 into the LR HP liquid at the LCHX tube inlet (S42), FF-2 into
  the SR liquid at the SCHX tube inlet (S55), FF-3 into the PR LP vapour header (S31). · The plant map is the
  topology basis (brief). · ratios.json sizes FF-1/FF-2 to the loop low pressure; the Kv values differ by that
  outlet pressure only.
- **Valve sized for 1 kg/s.** · Kv_max at 1 kg/s fully open. · Covers the largest sourced loss rate (Havtil 2024,
  0.88 kg/s). · The nominal R* lies below the controllable range (Kv_max/50): the valve works intermittently, which
  the inventory (level) CV does naturally.
- **FF-3 thermal cost by shadow price.** · Superheat taken from the PR LP suction priced at the pr2 superheat shadow
  price of v10 mode I. · The 10 K bound is active at the base; a first-order price is exact for small R. · At large
  R the fast layer re-optimises further; the price would change.
- **Seawater curves.** · At Tsw 9 / 15 the nominal cost curve is scaled by the ratio of the v10 points (theta 0.0025
  and 0.01) to the nominal fit. · Two points per case; the feed cases of equipment/06 are scaled the same way. ·
  A full curve at each Tsw would need ten more solves per direction.
- **Disturbed inventory.** · The loop inventory M is a holdup and stays at its nominal value under every
  disturbance; only F changes. · Physical. · None.
- **FF-3 source state.** · -155 degC, 10 bar liquid (ratios.py's hypothetical state). · S33 has no state on the
  map. · A vapour source would remove the superheat term; a lower pressure would choke the valve harder.
- **Validated points only.** · The cost curve uses only v10 points that pass the site-flash check (as equipment/06's
  `good`); beyond the last one the fit continues along its tangent. · The brief asks for defensible numbers. · Using
  the FF-2 points with a phase-label mismatch would raise the SR leak case by up to about 24 %.
- **FF-1 at seawater 3 degC by a second path.** · The theta points at Tsw 9 were reached by continuation in Tsw at
  fixed composition from Tsw 12 (`v10_seawater_fill.py`); the base on that path equals the stored base
  (17,640.77 USD/h). · The direct path failed in IPOPT. · None if the stored base is the same, which it is.

## Reproduce (from the repository root, clean process)

    export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
    python3 -I equipment/10-ff1/code/run.py      # about 6 s each; read the committed v10 points
    python3 -I equipment/11-ff2/code/run.py
    python3 -I equipment/12-ff3/code/run.py
    # v10 points (only to recompute them; about 40 min in total on this machine):
    python3 -I equipment/tools/ws2a/v10_seawater.py
    python3 -I equipment/tools/ws2a/v10_seawater_fill.py
    python3 -I equipment/tools/ws2a/v10_extend.py
    python3 -I equipment/tools/ws2a/v10_extend.py fine FF-3
