# B100 → B200 → B300 traceability (basis for B200 revisi 002 and B300 revisi 001)

**Update 16 Dec 2026, evening (cluster F, rebuilt at the new mode I; numbers read by `build/angka.py` from model/v10/results):**
J_opt 18.219,95 USD/h (139,52 MW shaft), motor ratings read as shaft power (IEC 60034-1, Siemens 2020; SATE 2007 writes MWe,
flagged). Valid cases 23 of 33 (10 without a valid reference optimum: all seawater 3 °C cases and feed −3 % alone). Two regions:
R1 (20 cases, 12 active, 4 free) and R2 (3 cases, + SR stream leaving the LP refrigerant precooler at its dew point, 3 free).
SP1a: L_SOC max 4,76 USD/h (0,026 %) at E1, 0,65 at E2. SP1b/c (E2, T_LNG 0,4 K): back-off max 147,9 USD/h (0,81 %), random
sign mean 131,6 (0,72 %), max 281,4 (1,54 %); 0,6 K random max 417,2 (2,29 %); 1,28 K back-off 432,4 (2,37 %); E1 back-off
537,2 (2,95 %) with 5 cases infeasible. SP1d/e (composition): FF-1/2/3 at minimum make-up (FF-3 +10,34, FF-1 +0,83, FF-2
+1,15 USD/h per 0,1 % inventory), composition held at x*(0) by component make-up and vent/drain if the C2/C3/N2 sources are
confirmed [ASUMSI]: target ≤ 0,2 % J_opt above J*(x*(d)); model 2,0–25,2 USD/h (≤ 0,14 %); joint composition optimum
−163,25 USD/h (−0,90 %). B300: E1 overrides on SR suction pressure (0,21 bar), SCHX approach (1,25 K), PR motor (12,6 MW);
RGA pairing 0,94/0,85/0,90/0,64/0,69; SIMC vs ZN on T_LNG: IAE_d 1,89 vs 0,61 K·s, MV peak +66 %, Ms 1,67 vs 2,74;
I2 80 B (92 B with three component make-up rates). Text rewritten in plain Indonesian (B100 style), read through three times.
Build: `bash context/b200-b300/build/make.sh b200|b300` (outputs in build/out, not committed). The lines below are the
15 Dec record and carry the numbers of that point; `angka.py` holds the current ones.

**Earlier update, 16 Dec 2026 (morning point):** the "Superseded in part" note below is resolved.
B200-002 and B300-001 now state Peng–Robinson; E2 uses T_LNG 0,4 K (back-off max 180,0 USD/h, 0,99 %; random sign max
309,5 USD/h, 1,69 %); the composition layer is in: B200 SP1(d) J*(x) ≤ J*(x_cap) + 0,1 % J_opt with x_cap = base composition at
minimum make-up (all P&ID make-ups raise J), T-SP1d; B300 M1 composition analysis, M2.1 inventory/composition balances, M2.2
R0 pairing (sh1←pr1, sh2←pr2, sh3←lr, sh4←sr, T_LNG←W_SR1, RGA 0,94/0,84/0,91/0,69/0,73) and ratio PI FF-1/2/3, M3.7
composition layer, I2 80 B with 3 ratio slots, I6 slow frame. Numbers: equipment/06-ratio-control-composition/summary.json.
Build: `bash context/b200-b300/build/make.sh b200|b300` (outputs in build/out, not committed).


Written 15 Dec 2026. **Superseded in part on 15 Dec (night)**: this chain is built on the fixed-composition v10
basis and says "EO SRK" for the model (it is Peng-Robinson). Composition through ratio control must enter F1/SP1, the
model description and the M1/M3 outputs (CONTEXT.md §13, §15). Use it as the structure, not as final numbers. Numbers come from `model/v10/STATUS.md` and `model/v10/results/*.json` (rebuild:
`python -I model/v10/run_all.py`). Templates: `course/templates/B200-2026.docx` and `B300-2026.docx`. Page limits: B200 Bab 1–2 ≤ 6 pages; B300 Bab 1–4 ≤ 8 pages. Appendices are not counted.
Documents in Bahasa Indonesia; this file is the reference any later session uses to continue.

## 0. Fixed inputs from B100 Rev. 2 (29 Okt 2026), not changed

- Problem: when feed gas, seawater temperature and the power limit change, MFC operation drifts from the
  optimum; existing studies fix refrigerant composition; no way yet to adjust it without crossing limits.
- P1–P5 → O1–O5 → N1–N5 → F1–F5 (B100 Tabel 4, 5). Kano: N2 and N3 are knock-out (syarat gugur).
- Chosen concept S2 SOC (AHP 0,403). Product form: HIL prototype = computer with the virtual MFC model,
  physical controller (logic + limits), team-built interface board; plant protection independent.
- Constraints (B100 2.1.3, 2.3): 2 people, 32 weeks, cash ≤ Rp1,5 juta (plan Rp1,11 juta), no plant data,
  setpoint layer only, low-voltage prototype, not an industrial safety certification.
- B100 Tabel 8 limitations and treatments: T8.1 transitions (rate limits), T8.2 optimum on the limits
  (back-off sized to measurement error), T8.3 H and c_s local (region status shown, recompute offline),
  T8.4 bad/late data (age > 200 ms → backup), T8.5 auto/manual (bumpless + anti-windup).
- B100 Tabel A3 initial targets SP1–SP7 (kept as codes), Tabel A4 test design (27 conditions).

What changed after B100 (supervisor, 27 Nov–4 Dec; context/feedback/, decisions.md):
- Scenario grids do not find the optimum or the control structure. Method = model → IPOPT optimum →
  contour check → active constraints → SOC; scenarios stay only as the disturbance/test set.
- Objective J = fuel + CO2 cost in USD/h (9 USD/MMBtu, EUA), grid power zero; at fixed production
  ΔJ/J = ΔW/W = Δ(energy per ton)/(energy per ton), so B100 SP1 "energi per ton" maps 1:1.
- Seawater is a disturbance; feed flow is often the MV (capacity); active constraints by PID; SOC loss must
  be predictable; dynamics simple (mass/energy balance), PID by SIMC vs ZN.
- Model boundary: feed → precooling → LCHX → SCHX → LNG; three make-up ratio lines FF-1/2/3 (reviewed P&ID).

## 1. Chain table (the one table that must have no gaps)

| B100 | B200 spec | B300 design element that delivers it | Verification (B500 test) | Evidence now |
|---|---|---|---|---|
| P1→O1→N1→F1 | SP1a SOC loss ≤ 0,1 % J_opt; SP1b back-off cost ≤ 2 % J_opt | M1 offline design (IPOPT, regions, H, c_s, back-off); M3.2 c = Hy; M3.3 PI on c | T-SP1: loss vs re-optimised plant over set D at E1 and E2 | v10: SOC loss max 3,47 USD/h (0,019 %) at E1, 0,40 at E2; back-off max 316 USD/h (1,73 %) at E2 |
| P2→O2→N2→F2 | SP2 0 violations of the true limits | M3.3 selectors/overrides; M3.4 limiter + back-off; base loops in M2 | T-SP2 over D × E2 with random error signs | v10 design level: 29/29 cases, 0 crossings |
| P3→O3→N3→F3 | SP3 command ≤ 100 ms after valid data | M3.1 link + M3 cycle; frame budget | T-SP3 1 h logic-analyser test | frame budget 2,8 + < 1 + 2,0 ms at 460,8 kbaud |
| P4→O4→N4→F4 | SP4 status ≤ 1 s and operator tasks ≤ 30 s, ≤ 3 actions, ≥ 4 of 5 users | M4 interface board; M3.5 mode manager | T-SP4 logic analyser + 5-person task test | design only |
| P4→O4→N4→F4 | SP5 backup ≤ 300 ms after data invalid (age > 200 ms); bumpless |Δu| ≤ 0,1 % range | M3.1 watchdog; M3.5 state machine; PI tracking | T-SP5 fault injection, n = 30 each | design only |
| P5→O5→N5→F5 | SP6 100 % record items; repeat J within 0,5 USD/h | M3.6 + M2 logger; config hash | T-SP6 audit + repeat 3 conditions | v10 clean rebuild identical (rel. 1e-6) |
| P5→O5→N5→F5 | SP7 model gate: mass ≤ 0,1 %, energy ≤ 1 %, phase 100 %, VH2015 ±0,1 %, J&S re-opt ±1 % | M1/M2 model (EO SRK, CasADi + IPOPT) | T-SP7 before any SP1 result | residual 1,3e-6; VH −0,01 %; J&S −0,92 % |
| P2,P5→N2,N5 + B100 Tabel 8, Monev 29 Okt (sensor ±5 %) | SP8 robustness and limit tests | M2 uncertainty/fault injection; M3 overrides incl. capacity (feed) override | T-SP8 typical/boundary/extreme/invalid matrix | capacity 108,4 % feed (mode II), PR-motor border 106,0 % at 6 °C |

No need without a spec (N1–N5 all covered), no spec without a need. F4 feeds two specs (SP4, SP5), F5 two
(SP6, SP7); SP8 is the robustness side of N2 and N5 asked for by B100 Tabel 8 and the Monev.

## 2. Spec definitions, numbers and why (B200 §2.1)

Definitions shared by all specs:
- J = fuel + CO2 cost, USD/h, mode I (fixed LNG production). J_opt(d) = IPOPT optimum of the same model at the
  same disturbance, multistart-checked. Nominal J_opt = 18.259,21 USD/h (139,82 MW).
- Disturbance set D (design/verification of SOC): feed ±3 % (±309,8 mol/s), seawater ±3 K (3–9 °C), feed
  temperature ±2 K, N2 ±0,002 mol fraction, singly, in corners and at 2 % size: 33 cases (soc.json).
- Error set E1 (benchmark, Verheyleweghen & Jäschke 2019): flow 1 %, temperature 1 K, low-side pressure 0,2 bar,
  high-side pressure 1 bar; same on active-constraint measurements, motor power 1 %.
- Error set E2 (instrument accuracy allocated in B300): superheat 0,5 K (two 0,35 K elements, RSS),
  LNG temperature 0,8 K, other temperatures 0,25–0,35 K, low-side pressure 0,004 bar, high-side 0,024 bar,
  flow 0,8 %, motor power 0,5 %.
- Test conditions T27 (B500 acceptance, from B100 Tabel A4 with updated values): seawater 3/6/9 °C
  (Hammerfest 3–9 °C, thinkstep p.51; model nominal 6 °C), feed demand 90/100/110 %, available driver power
  90/95/100 % of rating (65/32/65 MWe). 110 % is above capacity on purpose (stress: capacity override).

SP1 Kinerja ekonomi (F1/N1). (a) L_SOC = J − J_opt,same limits ≤ 0,1 % J_opt (≈ 18 USD/h) in every case of D at E1.
Reason: SOC must behave like the solver (supervisor 4 Dec: "SOC so far sangat bagus ... loss yang bisa diprediksi");
0,1 % is 5× the observed maximum 0,019 % and far below SP1b. (b) L_backoff ≤ 2 % J_opt (B100 2 %) in every case of D
at E2. Reason: B100 target; the cost of margins is λ·e and is the dominant loss; at E1 it would be 3,2 % (fails), so the
target forces the instrument accuracy budget in B300.

SP2 Batas proses (F2/N2, knock-out). 0 crossings of the true (simulated) limits, steady and transient, in D × E2 with
random error signs, and in T27: superheat at 4 compressor suctions ≥ 10 K [J&S]; T_LNG ≤ −155 °C [J&S]; motor power ≤
65/32/65 MWe [B07]; suction pressure ≥ 2 bar and discharge ≤ 60 bar [J&S]; PR fully condensed at the condenser
outlet; exchanger approach ≥ 2 K [DTU ECOS]. Margin M of B100 = back-off = measurement error of that constraint (E2).

SP3 Tenggat perintah (F3/N3, knock-out). ≤ 100 ms from the last byte of a valid data frame to the first byte of the
command frame, every command in 1 h at the maximum frame rate. Reason: supervisory loops have τ_c ≥ 10 s (time-scale
separation ≥ 5 above the base loops, base τ ≈ 1–133 s, θ 0,3–4 s from dynamics.json); sampling Ts = 1 s = τ_c/10;
computational delay ≤ 0,1·Ts adds ≤ 0,1 s to the effective delay (SIMC: sampling adds Ts/2), negligible against
τ_c. Keeps B100's 100 ms with a derivation.

SP4 Status dan kemudahan (F4/N4). (a) status display changes ≤ 1 s (= Ts) after the source data change; (b) ≥ 4 of 5
EE students outside the team, given a one-page card, complete each task ≤ 30 s with ≤ 3 button actions: T1 read mode,
region and the limit with least margin; T2 switch AUTO→MANUAL; T3 return MANUAL→AUTO. Reason: "mudah" defined by
time, actions and success rate (Pedoman example "8 dari 10"); 30 s < 0,25·τ of the slowest product loop (T_LNG, 133 s),
so take-over finishes before the LNG temperature moves 21 % of a disturbance step.

SP5 Mode cadangan dan peralihan (F4/N4). Data invalid if age > 200 ms (2 missed 100 ms frames), CRC error, or out of
range; backup (hold last valid setpoints) active ≤ 300 ms after invalid; AUTO↔MANUAL output step |Δu| ≤ 0,1 % of
range. Reason: B100 Tabel 8 / A3 values; 200 ms avoids tripping on one late frame; 300 ms < Ts so no command is ever
built from invalid data; bumpless by tracking means no step beyond command resolution (0,1 % is the test threshold).

SP6 Perekaman dan keterulangan (F5/N5). 100 % of record items for every test (config hash, parameters, condition,
seed, time-stamped signals, commands, mode, verdict); a repeated test reproduces J within 0,5 USD/h. Reason: 0,5 is
≤ 1/5 of the smallest effect it must resolve (SOC loss max 3,47 USD/h); the model rebuild is identical to 1e-6.

SP7 Konsistensi model (F5/N5, gate for SP1). Steady state: mass residual ≤ 0,1 %, energy residual ≤ 1 % (B100);
every phase state agrees with an independent flash (100 %); independent replay power within 1 kW; benchmarks:
Verheyleweghen 2015 COP within 0,1 %, Jensen & Skogestad 2006 re-optimised within 1 %. Evidence: 1,3e-6; 0 mismatches;
0,09 kW; −0,01 %; −0,92 % (strict replay −3,17 % and forced active set +2,44 % reported, cause: unallocated 4,4 bar).

SP8 Ketahanan dan uji batas (N2/N5; B100 Tabel 8; Monev ±5 %). Robustness (model and instrument mismatch): UA ±10 %,
η_s 0,75 and 0,90, actuator time constants 0,5/1/2×, errors E1 → 0 SP2 crossings with the overrides of B300 and L_total
reported. Stress (Pedoman 3.3.8): feed demand 110 % (capacity override keeps motors ≤ rating), seawater 3 and 9 °C,
8 h continuous run (0 missed SP3 deadlines), 10 % frame loss and 1 % corrupted frames (100 % detected, SP5 respected),
sensor bias ±5 % of range on one signal at a time (controller stays in a defined state; process result reported).
Invalid inputs (NaN, out-of-range, wrong length) rejected 100 %.

## 3. B300 plan (Bab 2–4)

Level 0 (one block): inputs = 31 process measurements y (17 SOC measurements + 14 constraint signals) at 10 Hz,
operator commands (mode, manual setpoint steps), parameter file (H, c_s, region table, limits, back-off, PI tuning,
hash), 5 V USB power; outputs = setpoints to the base layer (≈ 16 values) at 1 Hz, status (display, LEDs), event log;
function = SP1–SP8.

Level 1 modules: M1 offline design tool (PC, not real time) · M2 virtual plant + emulated base layer + instrument
error/fault injection (PC, 10 Hz) · M3 controller (MCU): M3.1 link & validation, M3.2 measurement combination and
constraint values, M3.3 PI + min/max selectors (region logic, capacity override), M3.4 limiter (absolute, rate,
back-off), M3.5 mode manager, M3.6 event log · M4 interface board (display, LEDs, buttons, test points) · M5 power.

Architecture alternatives (2.1/2.2): K-A supervisory controller on MCU above the emulated base layer (B100 baseline);
K-B full stack (base + supervisory) on the MCU; K-C soft-PLC (IEC 61131-3) on a single-board computer over Modbus TCP.
Criteria from B200: SP2 independence/safety, SP3 determinism, cost (≤ Rp1,5 juta), development time (B400 6 weeks),
testability/observability (SP6), industrial transferability. Algorithm alternatives inside 3.2: CV = full H vs best
single measurements (local loss 0,65 vs 6,11 USD/h at E1; 0,041 vs 0,59 at E2); plant model = quasi-steady EO + lags
(Newton 10 ms mean, 13 ms max on PC) vs linear state space per region vs full dynamic model.

Behaviour: state diagram of M3.5 (INIT, MANUAL, AUTO, BACKUP, FAULT); flowchart of the 1 s cycle incl. selectors;
DFD level 0/1 (entities: virtual plant, operator, engineer; stores: parameter store, log).

Error budget (B300 appendix): L_max = 2 % J_opt = 365 USD/h; prices λ (USD/h per unit) at nominal: T_LNG 248,3/K,
superheats 6,2–24,7/K, LR motor 41,8/MW, PR condensation 219,4/bar, SR discharge 8,5/bar. Allocation gives
T_LNG ≤ 0,8 K; verified in simulation at E2 (max 316 USD/h, 1,73 %).

Schedule (Bab 4): EL4091 B400 + B500, Gantt with critical path, S-curve in appendix; WBS in appendix.
