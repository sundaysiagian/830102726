# Plant emulator interface

`Emulator(dt=0.1, h=0.05, calib=None, config=None)` in `emu.py`; `reset(state=None, u=None, d=None) -> y`,
`step(u=None, d=None, faults=None) -> y`, `get_state() -> dict` (JSON-able), `set_state(s)`. `u`, `d` and `faults`
are dicts; a missing key holds its last value. `step` returns the measured signals (transport delay, sensor lag,
noise and faults applied); the true values are in `em.y_true`, the robustness counters in `em.flags`.

Units are engineering units. The bench I/O layer scales them to the channel ranges of `hardware/desain.md` §6
(column "Bench"). Codes AI/AO/D refer to desain §6. Entries marked **addition** are not in the §6 list yet and are
proposed for it.

Time base: fixed step `dt` (default 0.1 s, the controller scan and the D1/D2 frame rate), split into explicit
substeps of at most `h` = 0.05 s with adaptive halving. desain §5 names a 10 ms model step: the emulator also runs
at `dt` = 0.01 s (see `bench.py`), but a 0.1 s step adds at most 0.1 s of hold delay, below the smallest loop
delay closed by the controller (sh3, θ 0.28 s, `model/v10/results/dynamics.json`), and leaves 10x more margin on the
board; the I/O layer holds each output between steps.

## Inputs from the controller (`u`)

| Key | Unit | Range | Mode I | Code | Bench | Meaning |
|---|---|---|---|---|---|---|
| `W.SR1` | MW shaft | 0–65 | 40.54 | AO1 | 0–100 % = 0–65 MW | SR LP casing power, MV of the T_LNG loop (tc1) |
| `ff.FF-1` | % | 0–100 | 0 | AO2 | 0–100 % | FF-1 ratio valve (NG make-up into LR) |
| `W.PR1` | MW shaft | 0–65 | 14.63 | D2 | float32 | PR casing 1 power (SOC handle) |
| `W.PR2` | MW shaft | 0–65 | 40.86 | D2 | float32 | PR casing 2 power |
| `W.LR` | MW shaft | 0–32 | 32.00 | D2 | float32 | LR compressor power |
| `W.SR2` | MW shaft | 0–65 | 11.49 | D2 | float32 | SR HP casing power |
| `v.pr1` | % | 0–100 | 50 | D2 | float32 | PR MP expansion valve (MV of sh1) |
| `v.pr2` | % | 0–100 | 50 | D2 | float32 | PR LP expansion valve (sh2) |
| `v.lr` | % | 0–100 | 50 | D2 | float32 | LR expansion valve (sh3) |
| `v.sr` | % | 0–100 | 50 | D2 | float32 | SR expansion valve (sh4) |
| `sp.pc1` | bar | 1.6–4.9 | 2.914 | D2 | float32 | set point of field loop pc1 (PR suction pressure) |
| `sp.pc2` | bar | 1.3–4.4 | 2.064 | D2 | float32 | set point of pc2 (LR suction pressure) |
| `sp.pc3` | bar | 1.3–4.4 | 2.126 | D2 | float32 | set point of pc3 (SR suction pressure) |
| `ff.FF-2` | % | 0–100 | 0 | D2 | float32 | FF-2 ratio valve (LNG make-up into SR) |
| `ff.FF-3` | % | 0–100 | 0 | D2 | float32 | FF-3 ratio valve (System 27 make-up into PR) |
| `Ph.pr` | bar | 15–30 | 23.98 | — | — | discharge pressure set point, used only with `pc_cv='Ph'` |
| `Ph.lr` | bar | 12–26 | 20.44 | — | — | idem LR |
| `Ph.sr` | bar | 40–62 | 60.00 | — | — | idem SR |

D2 carries 13 of its 14 floats with the commands above; the 14th is free (proposed: controller heartbeat counter).
Power commands above a train rating are scaled down together (PR 65, LR 32, SR 65 MW shaft; /0.97 electric).
A NaN or None command is ignored (the last valid one holds), out-of-range values are clipped; both count in
`flags['input_clipped']`.

Valves: `config valve_mode='opening'` (default) gives F = Cv · opening · sqrt(ΔP) with 50 % = mode I flow at mode I
ΔP **[ASUMSI]**; `'flow'` makes the opening a flow command (50 % = mode I flow, the v10 MV; ideal flow controller).
Make-up: 100 % = 1 % of the loop circulation **[ASUMSI]**, from the sources of
`model/v10/results/ws1/composition_states.json` (FF-1, FF-2: feed gas composition; FF-3: System 27 stream).

## Plant-side inputs (`d`, scenario on the plant board)

| Key | Unit | Range | Mode I | Meaning |
|---|---|---|---|---|
| `Tsea` | °C | 0–12 | 6 | seawater; cooler outlet = Tsea + 6 K with a 20 s lag **[ASUMSI]** (3/6/9 °C = Tsw 9/12/15 °C) |
| `feed` | – | 0.7–1.2 | 1 | feed flow / mode I feed (10327.5 mol/s) |
| `Tfeed` | °C | 5–20 | 12 | feed gas temperature at the NGPC-MP inlet |
| `N2shift` | mole fraction | ±0.01 | 0 | feed N2 up, C1 down by the same amount |

## Outputs (`y`)

Codes: AI1–AI4 analog, D1 = the 27 floats of the RS-485 frame. D1 holds the 17 SOC measurements and 10 limit and
cost signals. Everything else is for the plant-board log and phone page (**addition**, not sent to the controller).

| Key | Unit | Mode I | Code | Meaning |
|---|---|---|---|---|
| `T_LNG` | °C | −155.00 | AI1 | LNG at the SCHX outlet (delay 3.97 s) |
| `sh4` | K | 10.01 | AI2 | SR suction superheat (delay 0.30 s) |
| `pr.Ph` | bar | 23.98 | AI3 | PR discharge pressure |
| `motor.lr` | MW electric | 32.99 | AI4 | LR motor power |
| `Tng1` | °C | −19.67 | D1 (SOC) | NG after the MP precooler |
| `Tng2` | °C | −52.33 | D1 (SOC) | NG after the LP precooler |
| `Tng3` | °C | −85.40 | D1 (SOC) | NG after the LCHX |
| `pr.Pm` | bar | 8.56 | D1 (SOC) | PR MP suction (MP drum) |
| `pr.Pl` | bar | 2.914 | D1 (SOC) | PR LP suction (delay 0.36 s) |
| `lr.Ph` | bar | 20.44 | D1 (SOC) | LR discharge |
| `lr.Pl` | bar | 2.064 | D1 (SOC) | LR suction (delay 0.28 s) |
| `sr.Ph` | bar | 60.00 | D1 (SOC) | SR discharge |
| `sr.Pm` | bar | 30.82 | D1 (SOC) | SR interstage |
| `sr.Pl` | bar | 2.126 | D1 (SOC) | SR suction (delay 0.30 s) |
| `F.pr1` | mol/s | 9528 | D1 (SOC) | PR MP valve flow |
| `F.pr2` | mol/s | 5446 | D1 (SOC) | PR LP valve flow |
| `F.lr` | mol/s | 5605 | D1 (SOC) | LR valve flow |
| `F.sr` | mol/s | 6110 | D1 (SOC) | SR valve flow |
| `PR.Tmix` | K | 281.57 | D1 (SOC) | PR casing 2 inlet after mixing |
| `LR.T2` | K | 343.62 | D1 (SOC) | LR discharge temperature |
| `SR1.T2` | K | 366.62 | D1 (SOC) | SR LP casing discharge temperature |
| `sh1` | K | 10.02 | D1 | PR MP superheat (delay 0.58 s) |
| `sh2` | K | 10.30 | D1 | PR LP superheat (delay 0.36 s) |
| `sh3` | K | 10.06 | D1 | LR superheat (delay 0.28 s) |
| `motor.pr` | MW electric | 57.20 | D1 | PR motor (rating 65/0.97) |
| `motor.sr` | MW electric | 53.64 | D1 | SR motor (rating 65/0.97) |
| `pr.cond_margin` | K | 0.00 | D1 | PR bubble point at Ph minus cooler outlet (≥ 0: total condensation) |
| `minDT` | K | 2.79 | D1 | smallest hot–cold node difference over the six exchangers |
| `W_total` | MW shaft | 139.52 | D1 | total shaft power |
| `J` | USD/h | 18219.95 | D1 | operating cost, v10 `plant.costs` |
| `Tsw` | °C | 12.0 | D1 | cooler outlet temperature |
| `SCHX.dTN` | K | 2.79 | addition | warm-end difference of the SCHX |
| `F.ng` | mol/s | 10327.5 | addition | feed flow |
| `T.sea` | °C | 6 | addition | seawater (scenario) |
| `T.feed` | °C | 12 | addition | feed temperature (scenario) |
| `F.FF-1` | mol/s | 0 | addition | FF-1 make-up flow |
| `F.FF-2` | mol/s | 0 | addition | FF-2 make-up flow |
| `F.FF-3` | mol/s | 0 | addition | FF-3 make-up flow |
| `x.pr.C1` | mole fraction | 0.000 | addition | PR methane |
| `x.lr.C1` | mole fraction | 0.091 | addition | LR methane |
| `x.sr.C1` | mole fraction | 0.649 | addition | SR methane |
| `x.sr.N2` | mole fraction | 0.074 | addition | SR nitrogen |
| `Q.pr.cond` | MW | 210.96 | addition | PR desuperheater + condenser duty |
| `Q.lr.cool` | MW | 19.78 | addition | LR aftercooler |
| `Q.sr.ic` | MW | 22.62 | addition | SR intercooler |
| `Q.sr.ac` | MW | 17.21 | addition | SR aftercooler |
| `Tv.pr1` | °C | −26.52 | addition | PR MP valve outlet |
| `Tv.pr2` | °C | −57.54 | addition | PR LP valve outlet |
| `Tv.lr` | °C | −93.51 | addition | LR valve outlet |
| `Tv.sr` | °C | −158.99 | addition | SR valve outlet |
| `F.PR1` | mol/s | 5446 | addition | PR casing 1 flow |
| `F.PR2` | mol/s | 14975 | addition | PR casing 2 flow |
| `F.LR` | mol/s | 5605 | addition | LR compressor flow |
| `F.SR1` | mol/s | 6110 | addition | SR LP casing flow |
| `F.SR2` | mol/s | 6110 | addition | SR HP casing flow |
| `PR1.T2` | K | 298.29 | addition | PR casing 1 discharge |
| `PR2.T2` | K | 341.46 | addition | PR casing 2 discharge |
| `SR2.T2` | K | 340.53 | addition | SR HP casing discharge |
| `m_inv.pr` | mol/s | 0 | addition | inventory flow of the PR pressure loop (+ in) |
| `m_inv.lr` | mol/s | 0 | addition | idem LR |
| `m_inv.sr` | mol/s | 0 | addition | idem SR |
| `pc1.out` | bar | 23.98 | addition | output of field loop pc1 (PR discharge set point) |
| `pc2.out` | bar | 20.44 | addition | idem pc2 |
| `pc3.out` | bar | 60.00 | addition | idem pc3 |

## Field loops on the plant board

pc1–pc3 (desain §2): with `pc_cv='Pl'` (default) each loop is a PI on the suction pressure (v10 pairing Pl ← Ph)
that writes the discharge pressure set point; an inner PI holds Ph by inventory transfer to or from storage
(|m| ≤ 3 % of circulation **[ASUMSI]**, SIMC τc 2 s). The LR and SR steady gains dPl/dPh are near zero and change
sign with the slow thermal response, so pc2/pc3 are tuned on the 10 s response (gains in `data/calibration.json`,
`pc_tuning`). With `pc_cv='Ph'` the inner loop alone runs and `Ph.*` are the set points.

## Faults (`faults`, plant-board panel F1/F2 and scenarios)

| Key | Value | Effect |
|---|---|---|
| `<signal>` | `{'bias': b}` | measured value + b (signal units) |
| `<signal>` | `{'noise': s}` | added Gaussian noise, standard deviation s |
| `<signal>` | `{'freeze': True}` | measured value held at the value it had when the fault started |
| `<signal>` | `{'cut': True}` or `{'cut': v}` | open channel: bottom of the channel range (or v) |
| `stuck.<input>` | `True` | actuator holds its position, e.g. `stuck.v.sr`, `stuck.W.SR1`, `stuck.ff.FF-1` |

`config`: `noise` (per-signal standard deviation, always on), `sensor_tau` (per-signal first-order lag, s),
`actuator_tau` (`valve`, `motor`, `ff`, s), `valve_rate`, `motor_rate` (units/s), `delays` (True),
`comp_speedup` (time scale of the composition states, 1 = real), `tau_cool` (20 s), `seed`.

## Robustness counters (`em.flags`)

`input_clipped`, `state_clipped` (temperatures kept inside the table window, buffers inside 0.5–80 bar, θ inside
the table span), `adaptive_splits` (substeps halved), `nan_restores` (non-finite step: state restored to the last
good one, outputs of the last good step), `fallback_steps` (after `fail_limit` = 5 failed steps in a row the
fallback model of `fallback.py` takes over, bumpless from the last outputs).
