# Open questions

To confirm with Pak Risvan or from plant data. Remove when answered and log the answer
in decisions.md.

- **Outlet of each refrigerant loop** that balances the ratio-control make-up (vent / bleed /
  inventory change): identify on the System 25 drawing / recording. (Risvan: "perlu
  identifikasi outletnya".) **Decisive since 15 Dec**: all three make-up sources on the P&ID
  are methane-rich (NG, liquefied NG, N2-free product from System 27), so a loop can move only
  toward methane through its make-up. Moving back needs a bleed/vent of the light end or a
  second source. The outlet decides which compositions are reachable (CONTEXT.md §9).
- Meaning of "50-50" in the 27 Nov ratio-control remark (flow split, or mixture fraction).
- System 27 stream composition in v10 is the J&S feed without N2 while v10's feed is Jensen 2003;
  put both on one basis (Phase 2).
- Where exactly the System 27 stream enters the PR loop (our drawing: drum at the PR
  compressor).
- "0.1": Risvan did not recall which optimizer it referred to. Our working choice: ±0.1
  mole-fraction bounds on refrigerant composition. Was: What does "0.1" mean ("untuk standar pake 0.1 aja dulu")? Read as either a 0.1 K
  ΔT margin or ±0.1 bounds on refrigerant composition.
- Exact ratio take-off points on System 25 (ours are approximate).
- Function of the two PR flash drums with side exchangers (pr-aux1, pr-aux2).
- Which cycle has the 32 MW motor (public: 2 × 65 + 32 MW refrigeration; our allocation PR/LR/SR 65/32/65).
- Plant data not in the literature (design ΔT_min, superheat setpoint, Melkøya seawater
  range, gas-turbine limit): Risvan has them, but wants us to reach them gradually from a
  model that runs (continuation), not start from them.
- ITB calendar: EL4090 W1 = 24 Aug 2026, EL4091 W1 = 18 Jan 2027?

## From the EO optimisation (28 Nov evening)
- With the plant's UA held, the operation optimum has PR low pressure at 2 bar but LR
  (2.35 bar) and SR (2.11 bar) above it; Jensen & Skogestad report all three at 2 bar.
  Likely from our base compositions (±0.1 from the paper) and the LMTD-based UA model;
  worth checking against the plant data once we have them.
- The feasible window in NG temperature after PCHX1 is narrow (about −3 to +3 K around the
  optimum at fixed UA): warmer pushes load into PCHX2, where PR already boils at 2 bar.
- Composition support is fixed (PR without N2/C1, LR without N2, SR without C3); the
  `allcomp` check has not been run yet. (15 Dec: composition is the thesis core; Phase 2 frees it
  through make-up directions, CONTEXT.md §5, §9.)
