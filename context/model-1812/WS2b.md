# WS2b · Compressor casings and motors (equipment 13–17)

Moves the 3 Oct goal through Pak Risvan's 12 steps per equipment by ID/tag: the five compressor casings of System 25,
each as its own unit with its motor, on the v10 basis (composition fixed at the Jensen 2003 values, as in v10 mode I).

## Scope and files

| Equipment | P&ID id | v10 element | Motor | Folder |
|---|---|---|---|---|
| 13 | pr-k1 | PR1 (LP section) | pr-m, shared with 14 | `equipment/13-pr-k1/` |
| 14 | pr-k2 | PR.mix + PR2 (MP/HP section with the side-stream mixing point) | pr-m, shared with 13 | `equipment/14-pr-k2/` |
| 15 | lr-k | LR | lr-m | `equipment/15-lr-k/` |
| 16 | sr-k1 | SR1 | sr-m, shared with 17 | `equipment/16-sr-k1/` |
| 17 | sr-k2 | SR2 | sr-m, shared with 16 | `equipment/17-sr-k2/` |

Each folder: `README.md` (12 steps, closing table No | Quantity | Value | Status | Source), `code/run.py`,
`results/steps.json`, `results/fig_step9.png`. Shared code `equipment/tools/ws2b/`:

- `comp.py`: casing model (the v10 equations: PR state blocks, isentropic outlet, ηₛ, W = F Δh, P_e = W/0.97, η_motor 0.97 [ASUMSI]), polytropic
  head (Schultz, f = 1), dimensionless map [ASUMSI], the unit NLP (IPOPT), quadratic price fit;
- `v10runs.py`: plant runs on v10 from the corrected base (`loops.Fast`, Peng–Robinson, site-flash check on every point):
  `base`, `prices` (12 interface variables held at x* + kδ, rest re-optimised), `dist` (seawater 3/9 °C, feed ±5/±10 %),
  `eta` (ηₛ 0.75 and 0.90 by continuation), `soc` (candidate CVs held with noise under the disturbances), `socfix` and
  `recheck` (rebuilt passes over SOC points, Decision 13);
- `steps.py` (twelve steps per casing), `readme.py` + `notes.py` (README text, every number read from `steps.json`).

Outputs of the plant runs: `equipment/tools/ws2b/runs/{base,prices,dist,eta,soc_*,socfix_*}.json`. Nothing in `model/v10/results` is written.

## Method

- Steps 1–2: streams from `equipment/00-plant-map/stream_map.json` (v10 mode I corrected base; each inlet = the neighbour's outlet),
  plus suction volume, density, superheat and dew point from Peng–Robinson. Closure: mass 0, energy < 0.05 kW per casing.
- Step 3: the v10 compressor equations for one casing; reproduces v10 W and T₂ to < 0.03 kW and < 0.001 K. Checks against
  Bernocchi et al. (2007, SATE) Table 1: polytropic head PR 133.1 vs 135 kJ/kg (−1.4 %), LR 164.0 vs 170 (−3.5 %), SR 347.7 vs 320
  (+8.7 %); suction volume PR 35.6 vs 36 m³/s, LR 46.1 vs 42 (+9.7 %), SR 43.0 vs 42 (+2.3 %). Motor loads (electric) 57.2 / 33.0 /
  53.6 MWe vs Statoil (2002) Table 2.1 57 / 32 / 55 MW. ηₛ sensitivity: plant 153.85 MW at 0.75, 139.52 at 0.82, 126.29 at 0.90
  (OGJ 2007: 127 MW). Map [ASUMSI]: H/(H_d n²) = 1 + 0.35(1 − q) − 0.55(1 − q)², surge q = 0.70, stonewall 1.30, 10 % surge
  control margin, Q_d from SATE, v10 point at 3,600 rpm (SATE 3,300–3,800 rpm).
- Steps 4–8: disturbances as above plus suction T ±5 K and P ±0.2 bar on the casing alone; MV = train speed; CVs = suction
  and discharge pressure, flow, surge margin; objective J_unit = 130.59 USD/h per MW shaft (v10 `plant.costs`: fuel 9 USD/MMBtu [ASUMSI], CO₂ 86.69 EUR/t × 1.10, η_GT 0.42 NTNU TEP10 slides, η_motor 0.97 [ASUMSI]) × W + price of the outlet pressure;
  constraints: motor at shaft rating (shared within a train), surge margin, stonewall, speed range, T₂ ≤ 150 °C [ASUMSI],
  suction superheat ≥ 10 K, SR discharge ≤ 60 bar.
- Interface price: J_rest(x) = J*(x) − CE·W_casing(x) along the held-x v10 points, quadratic through the 5 points with |k| ≤ 2;
  slope = price, curvature reported. A linear price alone gives a stationary maximum because W(P₂) is concave at a fixed inlet.
- Steps 9–11: unit problem in IPOPT (4 starts) on the casing's DOF (P₂, one-to-one with speed through the map), two forms:
  fixed inlet (separable form) and inlet response (the inlet follows P₂ with the v10 slopes dF/dP₂, dP₁/dP₂, dT₁/dP₂);
  verified on a 61-point grid of the same objective; contour over P₂ and the loop flow with every constraint line.
- Step 12: each candidate CV of the casing held at its nominal value ± noise (flow 1 %, temperature 1 K, low-side pressure
  0.2 bar, high-side 1 bar, power 1 % [ASUMSI]) with every other plant variable re-optimised, for nominal, seawater 3/9 °C
  and feed ±10 %; loss = J − J*(d). Loops: speed → suction pressure (FOPTD from the map and the suction volume), anti-surge,
  motor power limiter (low-select override); SIMC vs ZN (`equipment/tools/tuning.py`).

## Results

| Casing | W (MW) | H_p (kJ/kg) | Q₁ (m³/s) | N (rpm) / surge margin (%) [map ASUMSI] | Plant J*(P₂): slope / curvature | Unit optimum, fixed inlet (active, plant cost) | Unit optimum with inlet response vs plant (bar a) | Best CV: worst loss over the cases (USD/h) |
|---|---|---|---|---|---|---|---|---|
| 13 pr-k1 | 14.632 | 66.1 | 35.62 | 3,600 / 29.3 | -1.22 / 124.5 | 9.311 (P2_ub, 34.1 USD/h) | 8.5711 vs 8.5612 | PR1.T2: 25.33 |
| 14 pr-k2 | 40.856 | 67.0 | 36.42 | 3,600 / 29.3 | 218.26 / -9.0 | 23.979 (P2_lb, 0.0 USD/h) | 23.9787 vs 23.9787 (P2_lb) | PR.Tmix: 36.57; at a limit, backed off one noise step: pr.Ph 532.7 (base 213.8) |
| 15 lr-k | 32.000 | 164.0 | 46.08 | 3,600 / 36.2 | -0.13 / 15.2 | 19.689 (P2_lb, 4.4 USD/h) | 20.4654 vs 20.4394 (motor) | LR.T2: 35.20; at a limit, backed off one noise step: W:LR 36.2 (base 11.0) |
| 16 sr-k1 | 40.544 | 272.5 | 42.97 | 3,600 / 31.6 | -0.02 / 1.5 | 31.815 (interior, 0.7 USD/h) | 30.8368 vs 30.8183 | SR1.T2: 0.65 |
| 17 sr-k2 | 11.487 | 75.3 | 4.23 | 3,600 / 31.6 | -7.58 / 0.0 | 58.000 (P2_lb, 15.2 USD/h) | 60.0000 vs 60.0000 (Pmax) | SR2.T2: 0.60; at a limit, backed off one noise step: sr.Ph 143.0 (base 7.6) |

- Motors (shaft / electric at the base): PR 55.49 / 57.20 MWe (85 % of 67.01), LR 32.00 / 32.99 MWe (at its limit in all
  seven cases; shadow price 32.7 USD/h per MWe), SR 52.03 / 53.64 MWe (80 %). PR motor reaches its limit at feed +10 %.
- Interface prices (J* along held-variable v10 runs): P_PR,h one-sided 218.3 USD/h per bar (= pr.cond shadow price), P_SR,h
  −7.6 USD/h per bar (= sr.Ph shadow price), P_PR,m, P_LR,h, P_SR,m free (slope ≈ 0, curvature 124.5 / 15.2 / 1.5 USD/h per bar²);
  suction pressures pinned (curvature 840 / 6,849 / 10,185 USD/h per bar² for PR / LR / SR).
- Unit optimum: with a fixed inlet the casing goes to a bound (PR1 upper, LR and SR2 lower) or an interior point (SR1),
  costing the plant 0.7–34 USD/h; with the inlet response from v10 it lands on the plant value within 0.03 bar
  (P_PR,h at pr.cond, P_LR,h at the LR motor limit, P_SR,h at 60 bar). Grid and 4/4 IPOPT starts agree.
- Disturbances: PR LP-section surge margin 8.2 % at feed −10 % on the assumed map (below the 10 % control line, anti-surge
  recycle would open); PR section speed mismatch up to 122 rpm (feed −10 %), SR up to ~50 rpm.
- SOC (one casing CV held, rest of plant optimal, 15 points each): discharge temperatures are the best casing CVs for the
  free directions (SR1.T2 0.65, SR2.T2 0.60, PR1.T2 25.3, PR.Tmix 36.6 USD/h, worst at feed −10 % for PR); absolute flows fail
  at feed ±10 % while flow ratios to the feed stay cheap (R:F.pr2 14.9, R:F.sr 5.2, R:F.lr 8.8 USD/h); suction pressures
  cost 147–247 USD/h. Active constraints are the CVs where they bind: LR shaft power (back-off 11.0 USD/h at the base, 36.2 at
  feed +10 %), SR discharge at 60 bar (7.6 at the base, 143.0 at feed +10 % where PR and LR motors are both at their limits),
  PR condensation margin rather than P_PR,h (a fixed P_PR,h is infeasible at seawater 9 °C and loses 533 USD/h at 3 °C).
- Loops: speed → suction pressure FOPTD from the map (PR1 τ 0.98 s, θ 1.5 s, SIMC K_c −6.87 % per bar, τ_I 0.98 s), anti-surge
  and power limiter (low-select override on the speed setpoint); SIMC M_s 1.59 on every loop against ZN 1.96–2.37.

## Sources

Bernocchi, Brighenti et al. (2007), Simulating Snøhvit Compressors: Part One, LNG Industry, Autumn 2007, Table 1
(inlet volume flow 36/42/42 m³/s, casings 1/1/2, impellers 4/6/13, total polytropic head 135/170/320 kJ/kg, driver rating
65/32/65 MWe, normal operating speed 3,300–3,800 rpm; "65 MW side stream compressor train", "32 MW inline", "65 MW tandem
casings"). Statoil (2002) konsekvensutredning p. 18 Table 2.1 (57/32/55 MW). Siemens Energy (2020) p. 1 (2 × 65 + 32 MW).
IEC 60034-1:2004 clause 5.5.3 (rated output = shaft power). Mosbergvik (2007) OGJ (127,000 kW). Jensen (2003) pp. 17–18
(ηₛ 0.75); Jensen & Skogestad (2006) (ηₛ 0.90, superheat 10 K). Havtil (2024) p. 10 (two-stage SR recompression).
Schultz (1962) polytropic head; Skogestad (2003) SIMC. All in `context/papers/hammerfest-plant-sources.md` and
`context/papers/README.md`.

## Open

- The compressor map is [ASUMSI]: speeds, surge margins and the PR LP-section surge at feed −10 % depend on it. A vendor map
  (GE Oil & Gas, per SATE 2007) would replace it.
- ηₛ 0.82 [ASUMSI]; at 0.90 the plant matches OGJ's 127 MW. No efficiency curve along the map.
- One shaft per train: v10 treats W_PR1/W_PR2 and W_SR1/W_SR2 as independent; on the assumed maps the sections need speeds
  that differ by up to ~120 rpm (PR, feed −10 %) and ~50 rpm (SR, seawater cases). A shared-speed constraint is not in v10.
- Suction volumes, drive delays, recycle-valve and power dynamics in the tuning are [ASUMSI].
- Held expressions (flow ratios, train powers, pressure ratios) are solved on the fast path only; their points that are not
  valid there (e.g. R:F.pr2 12/15, W:PR1+PR2 8/15) are not rebuilt, so their worst loss covers the valid points only.
- The casing SOC holds one casing CV with the rest of the plant optimal; the joint CV set for the plant's free directions
  (and the speed-mismatch constraint per shaft) belongs to the plant-level SOC.
- The SR polytropic head is 8.7 % above SATE's 320 kJ/kg; the LR suction volume 9.7 % above SATE's 42 m³/s (CONTEXT §14 item 7,
  SR flow and LR low pressure).

## Decisions

1. **Unit DOF** · the casing's discharge pressure P₂ at the inlet the rest of the plant gives it (one-to-one with the train
   speed through the map) · it is the variable a casing moves in v10, and speed has no v10 counterpart · with a full map and
   loop model the DOF would be the speed itself; the optimum would not change while ηₛ is constant.
2. **Interface price** · J_rest = J* − CE·W_casing along held-variable v10 runs, quadratic through 5 points (|k| ≤ 2) · the
   brief asks for ≥ 3 points; a linear price alone gives a stationary maximum because W(P₂) is concave at a fixed inlet · a
   linear price would send every unit problem to a bound.
3. **Two unit problems** · fixed inlet (the separable form) and inlet response (inlet follows P₂ with the v10 slopes) ·
   shows plainly whether the casing separates from the plant (4 Dec rule) · if only the fixed-inlet form were reported, the
   casing optimum would look 0.7–34 USD/h worse than the plant without saying why.
4. **Map** · dimensionless typical centrifugal curve [ASUMSI] (A 0.35, B 0.55, surge q 0.70, stonewall 1.30, 10 % margin),
   Q_d = SATE 2007 flow, v10 point at 3,600 rpm; second casing of a train scaled by the v10 suction-volume ratio · no public map;
   SATE gives flows and speeds only · a vendor map changes speeds and surge margins (feed −10 % PR LP section below the
   control line on this map), not W.
5. **ηₛ constant along the map** · keeps the casing equal to v10 · an efficiency curve would make W depend on speed.
6. **PR1/PR2 = two sections of one side-stream casing; SR1/SR2 = tandem casings on one motor** · SATE 2007 Table 1
   (1 casing / 4 impellers PR; 2 casings SR) · shared speed and shared motor limit; v10's independent section powers kept,
   the speed mismatch on the maps reported.
7. **Motor limit in the unit problem** · the train limit (65 / 32 / 65 MW shaft) with the other casing's power held at its base
   value · the motor drives both casings · the casing sees only the remaining margin.
8. **Noise classes** · P_PR,m treated as a low-side pressure (0.2 bar), P_SR,m as high side (1 bar); power 1 % [ASUMSI] ·
   8.6 bar vs 31 bar · changes only the noise column of PR1/PR2 and SR1/SR2.
9. **SOC points** · solved on the fast path of the plant NLP of each disturbed optimum (the rebuilt model at seawater 3 °C and
   feed −10 % gives its own NLP); points not valid there are rebuilt once for held plain variables (`socfix`); held expressions
   are not rebuilt · time · those points are listed as not valid in the READMEs.
10. **Limits [ASUMSI]** · T₂ ≤ 150 °C, speed 3,300–3,800 rpm (SATE normal range used as limits), suction volumes 150/150/300/300/50 m³,
    drive delay 1.0 s + 0.5 s transmitter, recycle valve τ 1 s θ 0.3 s, power τ 2 s θ 0.5 s · not binding / tuning only.
11. **CV candidates** · casing power dropped as a CV for PR1 and SR1 (one shaft: only the train power is a measured drive
    quantity); kept for LR and for the PR and SR trains (on 14 and 17).
12. **Which SOC points count** · a point is not counted when the held pressure lies outside the v10 bounds (2–60 bar; the
    hold would override the SR discharge limit), when IPOPT stops at its acceptable tolerance, or when the LNG temperature
    is not at its bound (Tng4 at −155 °C is active at every plant optimum, so a point without it is a poor local solution) ·
    a held value beyond a limit gives a negative "loss" that is a broken constraint, not a gain · counting them would
    report losses of −8 to −34 USD/h for SR discharge holds above 60 bar and 1,000–3,600 USD/h for poor local points.
    Points not counted by this rule, per CV (of 15 rows each; held outside 2–60 bar / IPOPT acceptable / Tng4 off its
    bound): PR1 pr.Pm/pr.Pl 0/2/0; PR2 pr.Ph/pr.Pm 0/1/0, PR2.T2 0/1/0, R:F.pr1+F.pr2 0/0/2; LR lr.Pl 5/0/0 (held at
    1.863 bar); SR1 R:F.sr 0/1/0, sr.Pl 5/0/0 (1.926 bar), sr.Pm/sr.Pl 0/2/1; SR2 sr.Ph 5/0/0 (61.0 bar),
    W:SR1+SR2 0/1/0; every other CV 0/0/0 (27 rows in all). The raw run files carry `valid: false` and
    `outside_bounds` on the 15 held rows outside the bounds. Rows without a converged point (no optimum at the held
    value) are not counted either; `steps.json` `step12.candidates[].invalid` lists every row not counted.
13. **Rebuilt second and third passes** · `socfix` rebuilds held plain-variable points that are not valid on the fast path;
    `recheck` rebuilds valid points whose loss exceeds 3× the mirror point (same case, opposite noise) + 5 USD/h and keeps
    the lower objective · the fast path starts from the case optimum and can stop in a poorer local optimum · without them
    the worst-case losses of PR1/PR2/SR1 would carry first-pass local solutions.
14. **Flow CV as flow ratio** · the loop flow divided by the feed flow (`R:F.x`, noise 1.41 % = flow and feed each 1 %) is a
    candidate next to the absolute flow · an absolute flow held at its nominal value is infeasible or very costly at
    feed ±10 % · the absolute flow would rank last for every casing.
