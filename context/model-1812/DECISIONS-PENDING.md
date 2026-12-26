# Decisions taken without Bennaya (model-1812), for Bennaya to confirm

Format: decision · choice · why · what changes otherwise.

- **D1 Seawater range.** · 3 / 6 / 9 °C seawater, entering v10 as cooler outlet Tsw = 9 / 12 / 15 °C. · Only
  sourced Hammerfest range (thinkstep 2020 p. 51, "Seawater (3-9°C)"); B100 Tabel A4's 4 / 7 / 11 °C has no
  seawater source (11 °C is the J&S cooler outlet). · With 4 / 7 / 11 the hot case is 2 K warmer and the motor
  limits bind earlier; B100 Tabel A4 should cite the range used.
- **D2 Emulator target board.** · Jetson Orin Nano (Super Developer Kit) is the plant board running the dynamic
  emulator (Bennaya 18 Dec, 08:20 UTC, through the deck session; supersedes `hardware/desain.md`'s Pi 3B + tables).
  The emulator is still benchmarked so that the Pi 3B margin can be stated as the alternative. · Bennaya's
  instruction. · If the emulator met the speed spec on the Pi 3B, the Pi 3B stays an alternative in the matrix.
- **D3 Signal list.** · The emulator's I/O follows `hardware/desain.md` §6 (AI1–AI4, AO1–AO2, D1–D4). · The
  deck session owns that list; the emulator adds rows only in `model/emulator/interface.md` and flags them. ·
  A changed list means remapping the emulator's output table, not the model.
- **D4 STATUS.md mechanics.** · Each agent writes its section through `bin/status.py` (one file per WS under
  `status/`, STATUS.md rebuilt under a lock). · Parallel agents on one working tree. · None.

## Decisions for Bennaya from the workstreams (detail under "Decisions" in each WS file)

- **D5 C2/C3/N2 make-up exists (WS1, WS6).** · Case B assumes C2 and C3 from System 26 and N2 from the air
  separation unit can feed the loops [ASUMSI] (on-site production: Bellona 2020 p. 18, Havtil 2020 p. 13). ·
  With only the P&ID sources (FF-1/2/3, all methane-rich) every make-up raises J; the composition gain
  (−163.25 USD/h held, −31.3 USD/h with continuous make-up) needs them. · If they do not exist, composition stays
  at the base and FF-1/2/3 run at minimum make-up (case A, ΔJ = 0). Ask Pak Risvan.
- **D6 Loop outlet and loss rate (WS1, WS2a).** · Withdrawal at the loop composition, nominal loss = plant vent
  emissions split by inventory mass, inventories from ratios.json [ASUMSI]. · No public outlet data. · Every
  make-up flow and composition time scales linearly with these.
- **D7 FF-1/2/3 control (WS2a).** · Inventory (level) sets the ratio setpoint, SIMC tuning; composition rate
  limiter below inventory priority. · Lowest loss (84/84 feasible, worst 0.15–1.66 USD/h). · Constant R alone is
  feasible in 32/84 cases.
- **D8 T_LNG accuracy 0.4 K (WS4).** · Recommended SOC: base region controller, measured active constraints held
  at limit ∓ error, T_LNG measured to ≤ 0.4 K, small margins on RPC-MP.UA, SCHX.dTN, lr.Pl (0.76 USD/h): 33/33
  feasible, mean 140.1, worst 283.5 USD/h. · Margins and selectors on their own do worse (5/33, 4/33). · No
  catalogue sensor gives 0.4 K at −155 °C (Rosemount class B ±1.28 K); the requirement needs a source or a
  matched-pair calibration argument.
- **D9 Emulator time constants (WS5).** · The distributed emulator responds 5–40× faster than the lumped lags in
  `model/v10/results/dynamics.json`; the emulator's own responses are taken as the reference for S03. · Same
  capacities, finer distribution. · If the bench must match dynamics.json, slow the exchanger wall masses.
- **D10 Emulator step 0.1 s (WS5).** · dt = 0.1 s (= scan period), not the 10 ms in desain.md §5. · A 10 ms step
  gives only about 10× real time on the Jetson. · desain.md §5 and the spec tables should say 0.1 s.
- **D11 SR flow (WS6).** · v10's 457.9 t/h (Statoil design 463.6 t/h, Jensen 2003 Table E.5); 632 t/h retired. ·
  Matches the compressor's 42 m³/s. · Fixing 463.6 t/h costs +1.67 USD/h.
- **D12 pr-aux1/2 (WS6, WS2e).** · Read as PR chillers serving Systems 26/27 [ASUMSI], not in v10's load. · No
  public source. · As a service load: about +3.96 MW, +517 USD/h, PR motor binds at Tsw 15–17 °C.
- **D13 Expander in line (WS2d).** · v10's basis lets SR down through the bypass; routing it through 25-CT-101
  (ηs 0.80 [ASUMSI]) lowers J by 511.7 USD/h (480–543 for ηs 0.75–0.85). · A different let-down device, so a
  design change, not a loss. · Decide whether the base case should carry the expander in line.
- **D14 Warm-case start rule (WS6).** · Raise the start's PR discharge to the condensing limit + 0.02 bar when a case
  lifts it. · Without it v10 stops at the iteration limit for Tsw > 12 °C (WS7 confirmed both ways).
