# Algorithm core of the 3D bench

Everything here is a model result. Nothing is plant data or a hardware measurement.

## What is computed

| Part | File | Source |
|---|---|---|
| Plant, 0.05 s step | `src/kilang.js` | `model/emulator/emu.py:395` (`rates`), `:521` (`_newton`), `:540` (`_compressors`), `:629` (`_integrate`), `:693` (`outputs`), `:747` (`measure`); wrapper `poc/kilang_model.py:24` (superheat loops), `:33` (gas path), `:74` (`maju`) |
| Property tables | `src/tabel.js` | `model/emulator/data/tables.npz` (Peng-Robinson), `calibration.json`, `v10_opt.json` case feed+5, `poc/data/awal.json`; made by `buat_tabel.py` |
| T_LNG controller | `src/kendali.wasm.js` | `poc/kendali/kendali.c`, compiled unchanged by `buat_wasm.sh` (its SHA-256 is in the file). Same C source as the ESP32 firmware, not the same binary |
| SOC layer, 1 s | `src/soc.js`, `src/soc_data.js` | H (4 x 17), the 17 measurements and y0: `model/v10/results/soc.json` (`benchmark.H`, `y`, `y0`), method `model/v10/control.py:165` (`designH`); pairing: `defense/current/measurements-and-pairing.md` section 3 on `main`; 1 s period: S04, `hardware/spesifikasi.md` |
| Reference optimum | `src/optimum.js` | computed on the emulator by `uji/buat_optimum.mjs` |

Tests: `node uji/mesin-uji.mjs` (port against Python) and `node uji/uji-soc.mjs` (closed loop).

## Port accuracy

Seven input sequences of 20-120 s: steady start (two points), gas +3 % with commands held 60 s, W.SR1 steps, sensor bias,
seawater 6 to 9 C, FF-1 fully open with a feed N2 shift. Largest absolute difference against the Python original:

| Signal | Difference |
|---|---|
| T_LNG | 1.1e-4 K |
| sh1 / sh2 / sh3 / sh4 | 8.3e-4 / 7.3e-4 / 1.9e-4 / 1.8e-4 K |
| pr.Ph | 2.0e-5 bar |
| motor.lr, W_total, J | 0 (functions of the commands) |
| valve and compressor flows | 0.055 mol/s (of 5,400-15,000) |
| Tng1-Tng3 | 2.6e-4 K |

The tables keep every grid point inside the exchanger temperature windows; values are rounded to 0.02 J/mol and
1e-4 J/mol/K, which explains these differences. A step takes about 0.05 ms in node 22.
`kendali.wasm` against `libkendali.so`: 2,943 calls, 21,330 output bytes, 0 different, all five modes visited.

## SOC layer

c = H y with four PI loops. H is scaled so that H Gy = I. Setpoints are c_s = H y0, y0 = the v10 optimum, not retuned.

| Loop | Handle | Gain used | tau, s | tau_c, s |
|---|---|---|---|---|
| c1 | W.SR2 | -4.06 per MW | 15 | 120 |
| c2 | W.PR1 | 100 per MW | 10 | 300 |
| c3 | W.PR2 | -300 per MW | 250 | 1000 |
| c4 | Ph.lr | 4.6 per bar | 60 | 300 |

Kc = tau/(k tau_c), Ti = tau. Gains and time constants come from step tests on the emulator. Closed-loop times had to be
detuned: 60/150/250/150 s oscillates continuously (period about 1000 s, J swinging by hundreds of USD/h).

Relative gains recomputed on the emulator, fast loops closed: c1-W.SR2 1.00, c2-W.PR1 0.45 (c2-W.PR2 0.55), c3-W.PR2 1.20,
c4-Ph.lr 1.40. All four chosen pairs are positive, but c2 is not the dominant choice in its row on the emulator
(v10 gave 0.52 / 0.48).

Active limits are held as in the design: W.LR 32 MW, Ph.sr 60 bar, and Ph.pr at the total-condensation limit (from
`pr.cond_margin`). T_LNG stays with `kendali.c` through W.SR1 (AO1). **The SOC layer writes only digital-link commands. It moves
neither analog output directly; AO1 responds through the T_LNG loop, and FF-1 (AO2) stays at 0.**

### Results

T_LNG setpoint -155.4 C, from rest at the nominal point, step disturbance, 2 h simulated, J averaged over the last 600 s.
The path is the page's own: kilang.js, D1 frame, wasm controller, D2 frame. No noise. USD/h.

| Gas | Sea, C | J_opt | Loss, fixed commands | Loss, SOC | Settling with SOC, s | Limits broken with fixed commands |
|---|---|---|---|---|---|---|
| 100 % | 6 | 18196.6 | 166.2 | 132.9 | - | none |
| 101.5 % | 6 | 18553.8 | 481.0 | 120.8 | 1827 | minDT |
| 103 % | 6 | 18914.0 | not comparable (J 19846.7) | 111.7 | 2325 | T_LNG off by 0.6 K, minDT, sr.Pl; W.SR1 at 53 MW |
| 97 % | 6 | 17498.8 | 15.1 | 150.1 | 2483 | lr.Pl, sr.Pl |
| 100 % | 4.5 | 17909.2 | 204.4 | 119.0 | 1798 | lr.Pl |
| 100 % | 3 | 17627.5 | 325.4 | 108.9 | 2439 | minDT, lr.Pl, sr.Pl |
| 100 % | 7.5 | 18494.9 | 751.7 | 146.9 | 2118 | minDT |
| 100 % | 9 | 18804.2 | not comparable (J 19846.7) | 157.9 | 2737 | T_LNG off by 3.3 K, minDT, sr.Pl; W.SR1 at 53 MW |
| 103 % | 9 | 19549.8 | not comparable (J 19846.7) | 138.3 | 4912 | T_LNG off by 8.3 K, minDT, sr.Pl; W.SR1 at 53 MW |

Settling = last time J is more than 0.2 % from its final value or T_LNG more than 0.05 K from the setpoint. With SOC every
case settled inside all limits checked. T_LNG strays by up to 0.17 K on the way, and by 1.5 K for 103 % gas with 9 C seawater.

How to read this:

- SOC keeps the loss between 109 and 158 USD/h (0.6-0.9 % of J). Most of that, 133 USD/h, is there without any disturbance:
  the setpoints come from v10, and the emulator's optimum is not at the v10 optimum. The project's 0.1 % loss target (SP1, `context/b200-b300/TRACE.md:88`) is not met here.
- At 97 % gas the fixed commands look cheaper than SOC only because they break two pressure limits.
- The PoC's gas path (commands follow the v10 optimum with gas flow) gives 126.2 at 101.5 % and 100.1 at 103 %: about the same as SOC.
  It needs the gas flow and a precomputed optimum. It does nothing for seawater, where it equals fixed commands, and at 97 % its loss is 302.9.
- Which loops matter at 103 % gas (setpoint -155.0): c2 and c3 do the work (J 18880.9 with them alone, 18910.3 with all four). c1 alone
  does not hold T_LNG. In this case c4 costs about 30 USD/h.
- With Gaussian noise at the vendor levels in `soc.json` on all 17 measurements (103 % gas) the loops stay stable; J swings by about 100 USD/h and
  is about 30 USD/h higher. The other H (`spec_screen`) gives the same J within 2 USD/h.
- The loop-subset, noise and second-H checks were one-off runs at setpoint -155.0 C with a JavaScript copy of the PI law and a superheat trim range of
  40 % instead of 6 %. They are not part of the shipped tests. The table above uses the shipped path.
- FF-1 fully open for 2 h raises J by 58 USD/h with SOC on and takes LR methane from 0.091 to 0.188. J is still moving at that point.

### Reference optimum

J_opt is the emulator's own steady optimum, not v10's: at the nominal point with setpoint -155.0 C, v10's optimum is 18,220 USD/h and the emulator's is 18,091.
Free: W.PR1, W.PR2, W.SR2, Ph.lr. Held: T_LNG, superheats, W.LR 32 MW, Ph.sr 60 bar, Ph.pr at the condensation limit. Limits: suction
pressures >= 2 bar, temperature differences >= 2 K, motor ratings. Solved by Newton plus BFGS at 75 points: gas 97-105 %, seawater
3-9 C, T_LNG setpoint -155.6 to -154.4 C, linear interpolation between them. Four direct checks agree within 8 USD/h, and repeated
solves within about 5. It is a local optimum; global optimality is not shown. Moving W.LR or Ph.pr off its limit raises J at the nominal point.

`rugi()` returns null outside that range, with a changed feed temperature or feed N2, with any make-up valve open, or after the LR
composition has moved. `langgar` lists broken limits; loss means nothing when it is not empty or while the plant is still moving.

## Simplified or not proven

- The emulator is itself a reduced model fitted to v10 at one point. Its assumptions are in `model/emulator/interface.md` ([ASUMSI]).
- Ported configuration only: valves as flow commands, discharge pressures held by field loops, no actuator or sensor lag. `fallback.py` is not
  ported: after five failed steps `status.gagal` is true and the last valid state is held.
- Sensor noise uses its own random sequence, so noisy runs do not repeat the Python runs sample by sample.
- H holds for region R1 only. Region switching (R2) is not implemented.
- The composition ratio controls are not part of this SOC layer. H was designed at fixed composition, so this does not demonstrate the thesis claim about composition.
- The LR composition line ends at 0.1 in the tables; FF-1 fully open reaches the end after roughly two hours.
- SOC settles in 30-80 minutes of plant time. A page that runs faster than real time must say so and must feed the controller simulated time.
- The four superheat loops run on the plant side and use true values, as in the PoC.
- No test on the ESP32 or on any bench hardware was done here.
