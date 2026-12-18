# Equipment 21 · pr-c2 · PR condenser (seawater cooler 2)

Second seawater cooler on the PR discharge: condenses the PR from its dew point (S12, from pr-c1) and leaves it at its bubble point (S13) for the accumulator pr-acc. In v10 the PR condensing limit pr.cond (PR fully liquid at Ph - 0.5 bar and Tsw) is active at mode I: the PR discharge pressure follows the condenser outlet temperature. Jensen (2003), Table E.5 (Statoil data, context/papers/jensen-2003-thesis.md): SW1(1) PR 1,606,918 kg/h 76 -> 33 C with SW1(2) seawater 4,000,000 kg/h 6 -> 16 C (44.4 MW at cp 3,995 J/kg K); SW2(1) PR 33 -> 10 C with SW2(2) seawater 26,000,000 kg/h 6 -> 12 C (173.1 MW) (the PR leaves SW2 at 10 C: a 4 K approach, WS6.md section 4).

Files: `results/steps.json` (every number below), `results/fig_step3.png` (design profile), `results/fig_step9.png` (steps 9-11). Code: `equipment/tools/ws2c/` (`v10price.py` plant price of each cooler outlet on model v10, `cooler.py` unit model and IPOPT problem, `steps.py` the twelve steps, `readme.py` this page); plant runs in `equipment/tools/ws2c/runs/`. Basis: model v10 mode I, corrected base (`model/v10/results/mode_I_released.json`, J* = 18,219.95 USD/h), Peng-Robinson.

## 1. Inputs

| Stream | Name | From | T (C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|
| S12 | PR di antara seawater cooler (uap jenuh) | pr-c1 | 24.85 | 23.729 | 14,976.4 | 506.7 | V | 0.0000 / 0.0000 / 0.7314 / 0.2686 |
| seawater in | intake | seawater system | 6.0 | — | — | 5,071.1 | L | — |

## 2. Outputs

| Stream | Name | To | T (C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | vapour fraction |
|---|---|---|---|---|---|---|---|---|
| S13 | PR terkondensasi ke akumulator | pr-acc | 12.00 | 23.479 | 14,976.4 | 506.7 | L | 0.000 |
| seawater out | outfall | sea | 14.0 | — | — | 5,071.1 | L | — |

Duty 162.072 MW; closure on the stream map: mass 0.000 kg/s, refrigerant duty 162.072 MW = seawater duty 162.072 MW. Seawater at mode I: 6 -> 14 C (design rise 8 K, [ASUMSI] from the plant-wide 8 K of the OED impact assessment), 5,071.1 kg/s = 17,811 m3/h, pump 3.648 MW shaft (476.4 USD/h). Seawater-side pressure drop is inside the 55 m pump head.

## 3. Model

Counter-current exchanger in N equal-duty segments (`cooler.py`):

- refrigerant: h_j = h_in - (j/N)(h_in - h_out), T_j from the Peng-Robinson enthalpy h(T, P) of the v10 site flash (condensation and the phase boundaries on the table, pressure linear between inlet and outlet);
- seawater: T_w,j = T_si + ((N - j)/N) Q / (m c_p), entering at the refrigerant outlet end;
- UA = Σ (Q/N) / LMTD_j (exact log mean in the rating model; Chen (1987) mean in the IPOPT model, each calibrated at the same design point);
- pump: W = g H m / η, H = 55 m, η = 0.75 [ASUMSI]; cost c_pump = W · CE, CE = 130.59 USD/h per MW shaft (v10).

| Quantity | Value |
|---|---|
| UA at mode I (N = 40) | 21,431.6 kW/K (N = 200: 21,432.7) |
| Mean temperature difference Q/UA | 7.56 K |
| Smallest ΔT (pinch) | 6.00 K at 100 % of the duty from the refrigerant inlet |
| ΔT hot end / cold end | 10.85 / 6.00 K |
| Seawater flow range (tube velocity 1.5-4.9 m/s, design 2.5 m/s) | 3,042.6 - 9,939.3 kg/s (design 5,071.1) |
| Pump cost c_pump | 0.0939 USD/h per kg/s |
| PR bubble point at the outlet pressure / dew point at the inlet pressure | 12.00 / 24.84 C |

![step 3](results/fig_step3.png)

## 4. Disturbances

Seawater 3 / 6 / 9 C (v10 Tsw 9 / 12 / 15 C, warm-case start rule of WS6 at 15 C), feed ±10 % (v10 re-optimised, the cooler inlet from that plant optimum), fouling UA -10 % (unit only). "Fixed valve" = seawater flow held at its design value.

| Case | T_si (C) | Inlet T (C) | Inlet P (bar a) | F (mol/s) | Plant T_out (C) | Plant J* (USD/h) | Fixed valve: T_out / T_so (C) | Fixed valve feasible |
|---|---|---|---|---|---|---|---|---|
| nominal (seawater 6 C) | 6.0 | 24.84 | 23.729 | 14,976.5 | 12.0 | 18,219.95 | 12.01 / 14.01 | yes |
| seawater 3 C | 3.0 | 22.26 | 22.224 | 14,364.0 | 9.0 | 17,640.77 | 8.74 / 10.86 | yes |
| seawater 9 C | 9.0 | 27.41 | 25.301 | 15,638.6 | 15.0 | 18,832.06 | 15.29 / 17.17 | no |
| feed -10 % | 6.0 | 24.84 | 23.729 | 13,250.7 | 12.0 | 15,907.56 | 10.71 / 12.91 | yes |
| feed +10 % | 6.0 | 24.84 | 23.729 | 16,631.4 | 12.0 | 20,833.41 | 13.30 / 15.08 | no |
| fouling, UA -10 % | 6.0 | 24.84 | 23.729 | 14,976.5 | 12.0 | 18,219.95 | 12.91 / 14.15 | yes |

## 5. Manipulated variable

Seawater flow m (control valve on the seawater outlet). At the nominal unit optimum +1 % of the design flow moves T_out by -0.0281 K and T_so by -0.0717 K. In v10 the outlet is fixed at Tsw (no DOF); physically the seawater flow sets it.

## 6. Controlled variables

| Candidate CV | Value at the nominal unit optimum |
|---|---|
| Refrigerant outlet T_out (C) | 11.835 |
| Seawater outlet T_so (C) | 13.579 |
| Seawater flow m (kg/s) | 5,362.2 |

## 7. Objective

J_u(m) = c_pump m + price(T_out). The price of the outlet temperature is read from v10 with a per-cooler outlet: v10 has one Tsw for every cooler, so `v10price.py` adds an offset dT_i to this cooler's outlet only (state block where its outlet enters v10, and the condensing limit pr.cond shifted along the PR bubble line), every other plant variable re-optimised. Slope from the IPOPT bound multiplier of dT_i (envelope theorem) and from finite differences at dT_i = -2..+2 K; curvature from the quadratic fit.

| Quantity | Value |
|---|---|
| Slope, multiplier (USD/h per K) | 169.760 |
| Slope, quadratic fit (USD/h per K) | 169.828 |
| Curvature (USD/h per K²) | 2.791 (rms of the fit 0.034 USD/h) |
| Plant ΔJ* at dT = +0, +1, +2, -1, -2 K | 0.00, 171.17, 345.26, -168.39, -334.10 USD/h |
| Slope per case (multiplier) | sw3 160.36, sw9 180.35, feed-10 142.65, feed+10 260.17, nominal 169.76 |

Check: the four per-cooler slopes at nominal (pr-c2, lr-c, sr-ac, sr-ic) add up to 198.34 USD/h per K, against the all-cooler Tsw slope of v10 (WS6: 194.8 below, 200.2 above 12 C). The extra (or missing) enthalpy enters the warm-end interval of the precooler section RPC-MP, whose UA and ΔT limits are not active at mode I, so the slope is exact to first order.

## 8. Constraints

| Constraint | Value at the nominal unit optimum | Limit | Margin |
|---|---|---|---|
| Seawater outlet T_so <= 15 C (SFT 2004, condition 3.4) | 13.58 | 15.0 | 1.42 |
| Tube velocity 1.5-4.9 m/s (IOGP S-614) -> m_min..m_max | 5,362.23 | 3,042.6 - 9,939.3 | 2,319.59 |
| PR fully condensed at the outlet (v10 pr.cond: Ph >= bubble pressure at T_out + 0.5 bar) | outlet at its bubble point; the PR discharge pressure follows T_out | vf = 0 | 0.00 |

**Key constraint pr.cond.** The PR must leave pr-c2 fully liquid (v10 pr.cond: Ph >= bubble pressure of the PR at the pr-c2 outlet temperature + 0.5 bar). It is active at mode I, with shadow price 218.3 USD/h per bar (the same number as the price slope of the PR discharge pressure in equipment/14-pr-k2). The limit moves 0.513 bar per K of pr-c2 outlet temperature, so the pressure route alone is worth 112.0 USD/h per K, 66 % of the 169.76 USD/h per K price of T_out; the rest (57.8 USD/h per K) is the warmer PR liquid entering the precooler. A margin on this limit costs the same rate: 0.3 K of back-off on the pr-c2 outlet is about 51 USD/h at the plant price, or about 34 USD/h through the pressure alone (LESSONS 12: check the shadow price before adding a margin). pr-c1 does not touch this limit: its outlet is pr-c2's inlet.

## 9. Contour and cost curve

![steps 9-11](results/fig_step9.png)

Left: unit cost over the seawater flow at nominal, with the pump and price parts, the T_so = 15 C line (m = 4,515.3 kg/s; smaller flows break the permit) and the velocity limits. Right: unit cost over seawater flow and seawater temperature 3-9 C (nominal inlet), the 15 C line and the feasible optimum at each seawater temperature.

## 10. Optimum (IPOPT)

| Case | m* (kg/s) | T_out* (C) | T_so* (C) | J_u* (USD/h) | Pump (USD/h) | Active |
|---|---|---|---|---|---|---|
| nominal (seawater 6 C) | 5,362.2 | 11.835 | 13.579 | 475.79 | 503.77 | none (pump work against the plant price) |
| seawater 3 C | 5,135.1 | 8.699 | 10.764 | 434.34 | 482.43 | none (pump work against the plant price) |
| seawater 9 C | 6,906.7 | 14.442 | 15.000 | 548.66 | 648.87 | T_so = 15 C (SFT 2004) |
| feed -10 % | 4,514.5 | 11.036 | 13.759 | 287.89 | 424.12 | none (pump work against the plant price) |
| feed +10 % | 6,978.0 | 12.304 | 12.597 | 734.87 | 655.56 | none (pump work against the plant price) |
| fouling, UA -10 % | 5,476.7 | 12.668 | 13.542 | 628.62 | 514.52 | none (pump work against the plant price) |

Interior optimum: the pump work of the next kilogram of seawater equals the plant's gain from a colder outlet (slope 169.8 USD/h per K). Maximum cooling (Jensen & Skogestad 2006) does not hold here: at the maximum flow the pump costs more than the plant gains. The plant point (T_out = Tsw = 12 C) is 0.165 K warmer than the unit optimum.

## 11. Verification

| Case | Grid best m (kg/s) | Grid step (kg/s) | IPOPT - grid m (kg/s) | J grid - IPOPT (USD/h) | Starts converged | Spread of the optima (kg/s) |
|---|---|---|---|---|---|---|
| nominal (seawater 6 C) | 5,356.9 | 11.51 | 5.35 | -0.014 | 4/4 | 0.0000 |
| seawater 3 C | 5,138.1 | 11.51 | 3.07 | -0.016 | 4/4 | 0.0000 |
| seawater 9 C | 6,911.2 | 11.51 | 4.50 | 0.149 | 4/4 | 0.0000 |
| feed -10 % | 4,516.4 | 11.51 | 1.91 | -0.011 | 4/4 | 0.0000 |
| feed +10 % | 6,980.3 | 11.51 | 2.33 | -0.025 | 4/4 | 0.0000 |
| fouling, UA -10 % | 5,472.0 | 11.51 | 4.69 | -0.016 | 4/4 | 0.0000 |

The grid uses the exact-LMTD rating model; IPOPT uses the equation model with Chen's mean, both calibrated at the same design point.

## 12. Self-optimising control

Each candidate CV is held at its nominal optimal value (or backed off from the 15 C limit), with noise ±1 K on temperatures and ±1 % on flow, in every case of step 4; loss = J_u - J_u*(case). The valve saturates at the flow limits. Back-off moves the setpoint away from the seawater limit (temperatures down, flow up) until no case crosses 15 C.

| CV | Nominal setpoint | Back-off chosen | Setpoint used | Worst loss, no noise (USD/h) | Worst loss with noise (USD/h) | Mean (USD/h) | Worst per case: nominal (seawater 6 C) / seawater 3 C / seawater 9 C / feed -10 % / feed +10 % / fouling, UA -10 % |
|---|---|---|---|---|---|---|---|
| T_out (C) | 11.835 | 2.50 K | 9.335 | 307.74 | 307.74 | 183.54 | 219.46 / 105.25 / 170.02 / 307.74 / 91.92 / 206.86 |
| T_so (C) | 13.579 | 0.00 K | 13.579 | 111.22 | 170.02 | 61.08 | 11.90 / 104.45 / 170.02 / 13.96 / 54.98 / 11.15 |
| m (kg/s) | 5,362.234 | +30 % | 6,970.904 | 93.89 | 97.18 | 39.35 | 42.71 / 55.17 / 4.43 / 97.18 / 0.03 / 36.59 |

Ranked by worst loss after back-off: m, Tso, Tout. Best: **m**.

**Control loop and tuning** (FOPTD from the valve, k from the unit model at the optimum; τ and θ [ASUMSI]: exchanger and seawater holdup lag, valve stroke 3 s + transmitter 3 s; SIMC τ_c = θ against Ziegler-Nichols, `equipment/tools/tuning.py`):

| Loop | k (K per % flow) | τ (s) | θ (s) | SIMC K_c / τ_I (s) | SIMC M_s | ZN K_c / τ_I (s) | ZN M_s |
|---|---|---|---|---|---|---|---|
| Seawater valve -> T_out | -0.0281 | 90 | 6 | -266.486 / 48.0 | 1.64 | -386.979 / 19.5 | 2.65 |
| Seawater valve -> T_so | -0.0717 | 90 | 6 | -104.637 / 48.0 | 1.64 | -151.949 / 19.5 | 2.65 |

Recommended loop: FC on the seawater flow (setpoint in the table), with a high-limit override on the seawater outlet (15 C) through a selector.

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Inlet S12: T, P, F | 24.85 C, 23.729 bar a, 14,976.4 mol/s | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json |
| 2 | Outlet S13: T, P | 12.00 C, 23.479 bar a | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json; pr-c1/pr-c2 split at the dew point and 0.25 bar each: stream map D4 [ASUMSI] |
| 3 | Duty | 162.072 MW | Partial | computed from the stream map (Peng-Robinson) |
| 4 | Equation of state | Peng-Robinson | Confirmed | CONTEXT section 8; v10 choose("PR") |
| 5 | Seawater range | 3 / 6 / 9 C (nominal 6 C) | Partial | thinkstep (2017) p. 51 "Seawater (3-9°C)"; Jensen (2003) Table E.5 design seawater 6 C (WS6.md section 4) |
| 6 | Seawater rise at mode I | 8 K (6 -> 14 C) | Not yet | [ASUMSI] per cooler; Ministry of Petroleum and Energy, impact assessment Barents Sea south-east, p. 31 (papers/oed-barentshavet-so-andre-miljokonsekvenser.pdf): cooling water heated by about 8 C before discharge; Jensen (2003) Table E.5: 10 K (SW1), 6 K (SW2) |
| 7 | Seawater cp | 3,995 J/kg K | Confirmed | Sharqawy et al. (2010) via CoolProp MITSW, 3,995 J/kg K (equipment 01, no. 9) |
| 8 | UA at mode I | 21,431.6 kW/K | Partial | computed from nos. 1-3 and 6; constant in operation [ASUMSI] |
| 9 | Seawater outlet limit | 15 C | Confirmed | SFT (2004), Tillatelse til Snøhvit LNG etter forurensningsloven, condition 3.4: cooling water "skal ha en maksimal temperatur på 15 ºC" (as equipment 01, C1); applied per cooler [ASUMSI] (the permit is on the discharge) |
| 10 | Tube velocity range | 1.5-4.9 m/s -> 3,043-9,939 kg/s | Partial | IOGP S-614 (clause/table to confirm), 1.5-4.9 m/s for titanium tubes (equipment 01, no. 24); design velocity 2.5 m/s [ASUMSI] |
| 11 | Pump head, efficiency | 55 m, 0.75 [ASUMSI] | Partial | Coyle & Patel (2005, page to confirm) 50-60 m head for LNG plants; efficiency 0.75 [ASUMSI] (no pump curve; the Hammerfest 43,000 m3/h with five 2.7 MW pumps of equipment 01, nos. 18-19, gives 0.49 at 55 m) |
| 12 | Cost of electricity | 130.59 USD/h per MW shaft | Partial | v10 plant.costs: fuel 9 USD/MMBtu [ASUMSI], CO2 86.69 EUR/t, eta_GT 0.42, motor 0.97 |
| 13 | Plant price of T_out: slope, curvature | 169.76 USD/h/K, 2.79 USD/h/K² | Partial | v10 with a per-cooler outlet offset (equipment/tools/ws2c/runs/price_nominal.json) |
| 14 | Unit optimum (nominal) | m 5,362.2 kg/s, T_out 11.835 C, T_so 13.579 C | Partial | IPOPT, grid- and multistart-checked |
| 15 | Measurement noise for SOC | T 1 K, flow 1 % | Partial | Verheyleweghen & Jäschke (undated author preprint; year and page to confirm) benchmark levels: T 1 K, flow 1 % (CONTEXT section 5) |
| 16 | Best CV (step 12) | m: worst loss 97.18 USD/h | Partial | unit model, 6 cases × 3 noise levels |
| 17 | Loop dynamics τ, θ | 90 s, 6 s | Not yet | [ASUMSI] |
| 18 | Disturbance fouling | UA -10 % | Not yet | [ASUMSI], as equipment 01 |
| 19 | pr.cond shadow price; slope of the condensing limit | 218.3 USD/h per bar; 0.513 bar/K | Partial | v10 multiplier (equipment/14-pr-k2, step 7; LESSONS 12); slope from plant.pr_limit at Tsw 12 +- 0.5 C |
| 20 | Statoil cooler data | SW1 44.4 MW, 6 -> 16 C; SW2 173.1 MW, 6 -> 12 C | Partial | Jensen (2003), Table E.5 (Statoil data, context/papers/jensen-2003-thesis.md) (pre-permit design data) |
