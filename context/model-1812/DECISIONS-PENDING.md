# Decisions taken without GOY (model-1812), for GOY to confirm

Format: decision · choice · why · what changes otherwise.

- **D1 Seawater range.** · 3 / 6 / 9 °C seawater, entering v10 as cooler outlet Tsw = 9 / 12 / 15 °C. · Only
  sourced Hammerfest range (thinkstep 2020 p. 51, "Seawater (3-9°C)"); B100 Tabel A4's 4 / 7 / 11 °C has no
  seawater source (11 °C is the J&S cooler outlet). · With 4 / 7 / 11 the hot case is 2 K warmer and the motor
  limits bind earlier; B100 Tabel A4 should cite the range used.
- **D2 Emulator target board.** · Jetson Orin Nano (Super Developer Kit) is the plant board running the dynamic
  emulator (GOY 18 Dec, 08:20 UTC, through the deck session; supersedes `hardware/desain.md`'s Pi 3B + tables).
  The emulator is still benchmarked so that the Pi 3B margin can be stated as the alternative. · GOY's
  instruction. · If the emulator met the speed spec on the Pi 3B, the Pi 3B stays an alternative in the matrix.
- **D3 Signal list.** · The emulator's I/O follows `hardware/desain.md` §6 (AI1–AI4, AO1–AO2, D1–D4). · The
  deck session owns that list; the emulator adds rows only in `model/emulator/interface.md` and flags them. ·
  A changed list means remapping the emulator's output table, not the model.
- **D4 STATUS.md mechanics.** · Each agent writes its section through `bin/status.py` (one file per WS under
  `status/`, STATUS.md rebuilt under a lock). · Parallel agents on one working tree. · None.
