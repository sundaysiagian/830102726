<!-- Where this note differs from the current deck (slides 73, 76 and 79), the deck wins. In particular, slide 79 gives the present R1/R2 trigger and explains the R2 limit. -->

# Extra evidence: the 17 measurements and the pairing of c

Calculated on 30 December 2026 from the project's own v10 model files. **Model results, not plant data and not hardware measurements.** None of it is in B200, B300 or the slides, so in the seminar call it "analisis tambahan kami setelah dokumen dikumpulkan".

## 1. Loss against number of measurements (region R1, nominal point)

Method: exact local method, Alstad, Skogestad & Hori 2009. For each subset, H is redesigned and the average local loss is
L = ½ tr[ Juu (Gyᵀ (F Fᵀ + N²)⁻¹ Gy)⁻¹ ]. Every subset of 4 to 17 measurements was enumerated. Input: `Gy`, `F`, `Juu` and `noise` in `model/v10/results/soc.json`. The calculation returns the stored values for all 17 (2.160 and 0.178), which checks it.

| Measurements | Best loss, benchmark noise (USD/h) | Best loss, vendor-level noise (USD/h) |
|---|---|---|
| 4 (minimum, equals the free degrees of freedom) | 18.85 | 6.19 |
| 5 | 7.99 | 2.45 |
| 6 | 4.36 | 0.245 |
| 7 | 3.43 | 0.211 |
| 8 | 2.96 | 0.199 |
| 10 | 2.45 | 0.184 |
| 12 | 2.24 | 0.180 |
| 14 | 2.19 | 0.178 |
| **17 (used)** | **2.16** | **0.178** |

Benchmark noise = the levels of Verheyleweghen & Jäschke (1 K, 0.2 bar low side, 1 bar elsewhere, 1 % flow). Vendor-level = the `spec_screen` set in the same file.

What it supports:
- Four measurements are the mathematical minimum in R1. Combining all 17 cuts the local loss from 18.85 to 2.16 USD/h, about 89 %.
- 17 is the full candidate pool. It has the lowest loss in the pool, and most of the gain is already there at 8.
- Redundancy, benchmark noise: remove any one sensor and redesign H, and the loss stays at or below 2.90 USD/h, except for three flows: F.pr2 (5.13), F.pr1 (5.93) and F.sr (7.61).
- `sr.Ph` has zero weight in H, because it is held at its limit. Without it the loss is the same. It is measured as a limit.

What it does not support: that 17 is the minimum or the only right number, or anything about R2 or large disturbances.

Do not mix these with 0.65, 147.9 or 281.4 USD/h, which come from nonlinear cases with other error levels.

## 2. Degrees of freedom of the bench add up

The controller has 12 commands apart from the three ratio valves (`model/emulator/interface.md`): 5 compressor powers, 4 expansion valves and 3 pressure setpoints.

| Used by | Count |
|---|---|
| 5 PI loops in B300: T_LNG → W.SR1; superheat sh1, sh2, sh3, sh4 → valves pr1, pr2, lr, sr | 5 |
| Limits held: LR motor (W.LR), PR condensing (PR pressure setpoint), SR discharge pressure (SR pressure setpoint) | 3 |
| **Left for c = Hy** | **4** |

Four handles left and four c in R1. The four exchanger areas make up the rest of the 12 active constraints, and they are equipment, not actuators. In the model basis the last three commands are discharge pressures. The bench reaches them through suction-pressure loops pc1–pc3.

## 3. Candidate pairing from the steady-state relative gain array (RGA)

Nominal point, R1, linearised v10, areas fixed. A value near 1 means a clean pair; a negative one should be avoided.

**The five B300 loops, with the three limits held.** Diagonal: T_LNG–W.SR1 0.69; sh1–pr1 0.94; sh2–pr2 0.85; sh3–lr 0.90; sh4–sr 0.64. All are positive and are the largest in their row.

**The four c, with those eight loops closed:**

| | W.PR1 | W.PR2 | W.SR2 | LR pressure setpoint |
|---|---|---|---|---|
| c1 (normalised to SR1.T2) | 0 | 0 | **1.00** | 0 |
| c2 (normalised to F.pr2) | **0.52** | 0.48 | 0 | 0 |
| c3 (normalised to F.sr) | 0.20 | **0.80** | 0 | 0 |
| c4 (normalised to LR.T2) | 0.28 | −0.28 | 0 | **1.00** |

Candidate: **c1 → W.SR2, c2 → W.PR1, c3 → W.PR2, c4 → LR pressure setpoint.** H is scaled so that H·Gy = I, so each c moves one free direction (`control.py`, `designH`). `interface.md` independently labels W.PR1 "SOC handle".

Limits: c2 and c3 share the two PR compressor powers and interact, since 0.52 is only just above one half. The result is steady state at one point. It says nothing about speed or stability, and it has not been run on the emulator. The full 12 × 12 RGA with no loops closed is much less tidy (sh3–lr is −0.27), so state that the loops are closed in layers: fast PI first, c second.

**R2.** The model's free directions become SR1.T2, F.pr2 and F.sr, so c4 drops out. The new active limit is SR refrigerant reaching its dew point in the LP refrigerant precooler (`RPC-LP.sr5.vV`). Hypothesis to check: on switching, the LR pressure handle goes from c4 to that limit. A possible trigger is the margin between a measured temperature near that point (Tng2 is a candidate) and the dew point calculated from sr.Ph. Neither has been tested.

R2 appears only in cases 13, 15 and 16: feed −3 % with seawater +3 K. S44 covers 100–103 % feed, so R2 lies outside the TA range and inside the Ideal range (90–110 %).
