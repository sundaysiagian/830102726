# LNG Control interactive HTML (27 Nov 2026), handoff note

Deliverable: `LNG_Control_Hammerfest_System25.html` (single file, offline, ~520 KB). Header title "TA2627.01.038", subtitle "LNG Control". Presentation version: no meeting-notes checklist, no supervisor names, no response/revision framing. Spoken script (Indonesian, 60-minute progress report, menus 1–7 + Gantt): Docs artifact "Naskah Presentasi LNG Control untuk Pak Risvan".

## Pages
1 Goal (J) → 2 Problem → 3 Method (Skogestad S1–S7, active-constraint region map, where scenarios belong) → 4 P&ID (System 25) → 5 Equipment (12 types: physics, I/O, constraints, phase, live calc) → 6 Phase behaviour → 7 Mathematical model (equations, live SRK model, validation) → 8 Optimisation (formulation, loss, contour maps, local vs global demo, limits inside the optimiser) → 9 Control (decision layers, operating policies on System 25) → 10 Plan (Gantt B300–B500) → 11 Sources.

## Method page (answers the scenario-based criticism)
- Procedure: S1 cost/constraints, S2a DOF, S2b optimise for disturbances (limits inside, multi-start, locate region borders by root search, Jacobsen & Skogestad 2011), S3 CV1 (active constraints + self-optimising variables via loss with implementation error, exact local / null space), S4 TPM, S5 regulatory, S6 supervisory (selectors, or primal–dual with override, Dirza & Skogestad 2024), S7 RTO only if needed.
- Region map over seawater 2–18 °C × feed 85–115 %, power cap slider: warm/cold-end PCHX1 border at 9.41 °C (8 optimisations, ±0.01 K; vertical because flows scale with feed); power border feed_max = cap·W*(11 °C)/W*(T). Pm* 5.78 / 6.35 / 6.85 bar at 4 / 7 / 11 °C; W* 10.33 / 10.75 / 11.53 MW at 4 / 11 / 18 °C (1 kmol/s). The 27-condition test grid (4/7/11 °C × 90/100/110 % × 90/95/100 % power) only brackets the border between 7 and 11 °C.
- Scenario role: none in S2 optimisation; defines disturbance set D in S3 loss evaluation (Skogestad 2000); border-straddling points for S6–S7 tests; B500 test set.

## Objective
J = p_gas·Q_fuel + p_CO2·m_CO2 − p_LNG·E_LNG; fuel = own gas burnt in 5 LM6000PD GTGs; P_grid = 0.
p_gas $9/MMBtu; η_GT 0.40 LHV (GE LM6000 39–41 %); HHV/LHV 1.109; EF 53.06 kg/MMBtu HHV (EPA); EUA €86.69/t (Platts 6 Nov 2026); 1.10 USD/EUR; 1 MWh = 3.412 MMBtu. Norway exempted ETS installations from domestic CO2 tax from Mar 2026 (KPMG).
Scaled to Hammerfest 127 MW (OGJ 2007): ≈1,201 MMBtu/h fuel, ≈63.7 t CO2/h, ≈135 M USD/y fuel + CO2 (8000 h), ≈510 kt CO2/y vs Equinor's ~850 kt/y whole-plant electrification saving.

## Model (in-page JS, SRK, N2/C1/C2/C3)
- SRK bubble/dew points within ~1 K of CoolProp GERG-2008.
- Jensen & Skogestad published inputs: 10.54 vs 10.896 MW, flows within ~3 %. Published PC1/PC2 flows swapped in the table.
- Published point has a temperature cross in LCHX (−2.3 K) and SCHX (−0.26 K).
- Base case (feasible): LR z = [0, 0.045, 0.860, 0.095], SR z = [0.062, 0.506, 0.432, 0], NG after LCHX −74.9 °C → 10.860 MW, min ΔT 0.93 K, all within ±0.1 composition bounds.
- Seawater 2 → 18 °C (Pm fixed 6.45 bar, PR at bubble pressure): 10.0 → 11.6 MW.
- Contour slices: each has a single optimum on the pinch boundary; PR ethane 37.7 % optimal, Pm ≈ 6.75 bar.

## Optimisation and control findings
- Local vs global (illustrative 2-D landscape, log-barrier like IPOPT): 39.2 % of starts reach the global optimum; 5 random starts → 91.7 %.
- Point checks vs constraint inside (real SCHX data): 3 check points pick −78 °C with true ΔT −1.32 K (fake saving 27.5 USD/h); constraint inside picks −76 °C, 0.11 K.
- Loss map (PR medium pressure × seawater 2–18 °C): PCHX1 approach is active in every season; warm-end/cold-end switch at 9.4 °C; Pm* 5.78 → 6.85 bar. Constant safe Pm loses 37.2 USD/h at model scale; constant Pm at 11 °C optimum violates 6 of 8 seasons. Bias 1 K: feedback violates 8/8, RTO 6/8; back-off 1 K restores both (RTO 2.6 USD/h).

## Open questions
1. "0.1" in the notes: 0.1 K ΔT margin or ±0.1 composition bounds (both used now).
2. Exact ratio take-off points; is PR make-up from LNG product or light gas?
3. Confirm the temperature cross in the Jensen & Skogestad data.
4. ITB 2026/27 calendar: Gantt assumes EL4090 W1 = 24 Aug 2026, EL4091 W1 = 18 Jan 2027.
5. Plant data not in literature: design ΔTmin, superheat setpoint, Melkøya seawater range, LNG N2 spec, gas-turbine power limit.
6. The P&ID derives from a drawing that cannot be distributed — keep the HTML private, do not host publicly.

## Next
CasADi/IPOPT equation-oriented model (same equations), add take-offs/expanders/NRU, multi-start in 13-D, region map with more disturbances, then SOC.
