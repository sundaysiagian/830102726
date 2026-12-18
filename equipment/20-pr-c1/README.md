# Equipment 20 · pr-c1 · PR desuperheater (seawater cooler 1)

First of the two seawater coolers on the PR discharge. It takes the PR vapour from the compressor discharge (pr-k2, S11) down to its dew point (S12) and hands it to the condenser pr-c2. Model v10 lumps pr-c1 and pr-c2 into one condenser (outlet at Tsw, 0.5 bar); here the split is at the dew point with 0.25 bar on each cooler (stream map D4, [ASUMSI]). Jensen (2003), Table E.5 (Statoil data, context/papers/jensen-2003-thesis.md): SW1(1) PR 1,606,918 kg/h 76 -> 33 C with SW1(2) seawater 4,000,000 kg/h 6 -> 16 C (44.4 MW at cp 3,995 J/kg K); SW2(1) PR 33 -> 10 C with SW2(2) seawater 26,000,000 kg/h 6 -> 12 C (173.1 MW). Duty split there 20 / 80 %; here 23 / 77 % (48.8 / 162.1 MW). pr-c1 has no plant interface of its own: its outlet is pr-c2's inlet, so its cost is the pump work of both PR coolers with pr-c2's outlet held where the plant puts it (the two are not separable, 4 Dec rule).

Files: `results/steps.json` (every number below), `results/fig_step3.png` (design profile), `results/fig_step9.png` (steps 9-11). Code: `equipment/tools/ws2c/` (`v10price.py` plant price of each cooler outlet on model v10, `cooler.py` unit model and IPOPT problem, `steps.py` the twelve steps, `readme.py` this page); plant runs in `equipment/tools/ws2c/runs/`. Basis: model v10 mode I, corrected base (`model/v10/results/mode_I_released.json`, J* = 18,219.95 USD/h), Peng-Robinson.

## 1. Inputs

| Stream | Name | From | T (C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|
| S11 | Discharge kompresor PR | pr-k2 | 68.20 | 23.979 | 14,976.4 | 506.7 | V | 0.0000 / 0.0000 / 0.7314 / 0.2686 |
| seawater in | intake | seawater system | 6.0 | — | — | 1,526.8 | L | — |

## 2. Outputs

| Stream | Name | To | T (C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | vapour fraction |
|---|---|---|---|---|---|---|---|---|
| S12 | PR di antara seawater cooler (uap jenuh) | pr-c2 | 24.85 | 23.729 | 14,976.4 | 506.7 | V | 1.000 |
| seawater out | outfall | sea | 14.0 | — | — | 1,526.8 | L | — |

Duty 48.797 MW; closure on the stream map: mass 0.000 kg/s, refrigerant duty 48.797 MW = seawater duty 48.797 MW. Seawater at mode I: 6 -> 14 C (design rise 8 K, [ASUMSI] from the plant-wide 8 K of the OED impact assessment), 1,526.8 kg/s = 5,363 m3/h, pump 1.098 MW shaft (143.4 USD/h). Seawater-side pressure drop is inside the 55 m pump head.

## 3. Model

Counter-current exchanger in N equal-duty segments (`cooler.py`):

- refrigerant: h_j = h_in - (j/N)(h_in - h_out), T_j from the Peng-Robinson enthalpy h(T, P) of the v10 site flash (condensation and the phase boundaries on the table, pressure linear between inlet and outlet);
- seawater: T_w,j = T_si + ((N - j)/N) Q / (m c_p), entering at the refrigerant outlet end;
- UA = Σ (Q/N) / LMTD_j (exact log mean in the rating model; Chen (1987) mean in the IPOPT model, each calibrated at the same design point);
- pump: W = g H m / η, H = 55 m, η = 0.75 [ASUMSI]; cost c_pump = W · CE, CE = 130.59 USD/h per MW shaft (v10).

| Quantity | Value |
|---|---|
| UA at mode I (N = 40) | 1,469.8 kW/K (N = 200: 1,469.8) |
| Mean temperature difference Q/UA | 33.20 K |
| Smallest ΔT (pinch) | 18.85 K at 100 % of the duty from the refrigerant inlet |
| ΔT hot end / cold end | 54.20 / 18.85 K |
| Seawater flow range (tube velocity 1.5-4.9 m/s, design 2.5 m/s) | 916.1 - 2,992.6 kg/s (design 1,526.8) |
| Pump cost c_pump | 0.0939 USD/h per kg/s |
| PR bubble point at the outlet pressure / dew point at the inlet pressure | 12.49 / 25.26 C |

![step 3](results/fig_step3.png)

## 4. Disturbances

Seawater 3 / 6 / 9 C (v10 Tsw 9 / 12 / 15 C, warm-case start rule of WS6 at 15 C), feed ±10 % (v10 re-optimised, the cooler inlet from that plant optimum), fouling UA -10 % (unit only). "Fixed valve" = seawater flow held at its design value.

| Case | T_si (C) | Inlet T (C) | Inlet P (bar a) | F (mol/s) | Plant T_out (C) | Plant J* (USD/h) | Fixed valve: T_out / T_so (C) | Fixed valve feasible |
|---|---|---|---|---|---|---|---|---|
| nominal (seawater 6 C) | 6.0 | 68.20 | 23.979 | 14,976.5 | 24.8 | 18,219.95 | 24.85 / 14.00 | yes |
| seawater 3 C | 3.0 | 64.70 | 22.474 | 14,364.0 | 22.3 | 17,640.77 | 22.04 / 10.72 | yes |
| seawater 9 C | 9.0 | 71.65 | 25.551 | 15,638.6 | 27.4 | 18,832.06 | 29.45 / 17.29 | no |
| feed -10 % | 6.0 | 64.83 | 23.979 | 13,250.7 | 24.8 | 15,907.56 | 24.43 / 13.19 | yes |
| feed +10 % | 6.0 | 69.95 | 23.979 | 16,631.4 | 24.8 | 20,833.41 | 27.74 / 14.61 | yes |
| fouling, UA -10 % | 6.0 | 68.20 | 23.979 | 14,976.5 | 24.8 | 18,219.95 | 27.00 / 13.58 | yes |

## 5. Manipulated variable

Seawater flow m (control valve on the seawater outlet). At the nominal unit optimum +1 % of the design flow moves T_out by -0.0226 K and T_so by -0.0968 K. pr-c1's flow sets how much of the PR heat leaves in pr-c1; pr-c2's flow then sets the PR outlet.

## 6. Controlled variables

| Candidate CV | Value at the nominal unit optimum |
|---|---|
| Refrigerant outlet T_out (C) | 25.077 |
| Seawater outlet T_so (C) | 15.000 |
| Seawater flow m (kg/s) | 1,349.5 |

## 7. Objective

J_u(m1) = c_pump (m1 + m2), where m2 is the pr-c2 flow that brings the PR to the outlet the plant asks for (its bubble point at the plant T_out). The PR plant sees only pr-c2's outlet, so pr-c1 has no price term; more duty in pr-c1 means less in pr-c2.

## 8. Constraints

| Constraint | Value at the nominal unit optimum | Limit | Margin |
|---|---|---|---|
| Seawater outlet T_so <= 15 C (SFT 2004, condition 3.4) | 15.00 | 15.0 | -0.00 |
| Tube velocity 1.5-4.9 m/s (IOGP S-614) -> m_min..m_max | 1,349.50 | 916.1 - 2,992.6 | 433.41 |
| pr-c2 flow and outlet inside their limits (T_so,2 <= 15 C, 1.5-4.9 m/s) | 5,362.23 | 3,042.6 - 9,939.3 | 2,319.59 |

**Key constraint pr.cond.** The PR must leave pr-c2 fully liquid (v10 pr.cond: Ph >= bubble pressure of the PR at the pr-c2 outlet temperature + 0.5 bar). It is active at mode I, with shadow price 218.3 USD/h per bar (the same number as the price slope of the PR discharge pressure in equipment/14-pr-k2). The limit moves 0.513 bar per K of pr-c2 outlet temperature, so the pressure route alone is worth 112.0 USD/h per K, 66 % of the 169.76 USD/h per K price of T_out; the rest (57.8 USD/h per K) is the warmer PR liquid entering the precooler. A margin on this limit costs the same rate: 0.3 K of back-off on the pr-c2 outlet is about 51 USD/h at the plant price, or about 34 USD/h through the pressure alone (LESSONS 12: check the shadow price before adding a margin). pr-c1 does not touch this limit: its outlet is pr-c2's inlet.

## 9. Contour and cost curve

![steps 9-11](results/fig_step9.png)

Left: unit cost over the seawater flow at nominal, with the pump and price parts, the T_so = 15 C line (m = 1,349.5 kg/s; smaller flows break the permit) and the velocity limits. Right: unit cost over seawater flow and seawater temperature 3-9 C (nominal inlet), the 15 C line and the feasible optimum at each seawater temperature.

## 10. Optimum (IPOPT)

| Case | m* (kg/s) | T_out* (C) | T_so* (C) | J_u* (USD/h) | Pump (USD/h) | Active | m2 (kg/s) |
|---|---|---|---|---|---|---|---|
| nominal (seawater 6 C) | 1,349.5 | 25.077 | 15.000 | 602.57 | 126.78 | T_so = 15 C (SFT 2004) | 5,362.2 |
| seawater 3 C | 957.6 | 22.159 | 15.000 | 524.30 | 89.96 | T_so = 15 C (SFT 2004) | 5,135.1 |
| seawater 9 C | 2,136.6 | 28.933 | 15.000 | 749.38 | 200.73 | T_so = 15 C (SFT 2004); pr-c2 T_so = 15 C | 6,906.7 |
| feed -10 % | 1,204.4 | 24.486 | 15.000 | 401.04 | 113.15 | T_so = 15 C (SFT 2004) | 4,514.5 |
| feed +10 % | 1,458.2 | 27.826 | 15.000 | 871.87 | 137.00 | T_so = 15 C (SFT 2004) | 6,978.0 |
| fouling, UA -10 % | 1,275.4 | 27.329 | 15.000 | 748.44 | 119.82 | T_so = 15 C (SFT 2004) | 5,476.7 |

pr-c1's optimum puts its seawater outlet on the 15 C limit: the cheapest way to remove the desuperheat is the hot end of the PR train, where little seawater takes up much heat; pr-c2 then needs less duty. Not maximum cooling: pump work and the 15 C limit decide. With pr-c1 at its optimum the PR leaves it 25.08 C (dew point 24.85 C).

## 11. Verification

| Case | Grid best m (kg/s) | Grid step (kg/s) | IPOPT - grid m (kg/s) | J grid - IPOPT (USD/h) | Starts converged | Spread of the optima (kg/s) |
|---|---|---|---|---|---|---|
| nominal (seawater 6 C) | 1,362.1 | 13.94 | 12.55 | 1.066 | 4/4 | 0.0000 |
| seawater 3 C | 957.9 | 13.94 | 0.33 | 0.008 | 4/4 | 0.0000 |
| seawater 9 C | 2,142.5 | 13.94 | 5.91 | 0.512 | 4/4 | 0.0000 |
| feed -10 % | 1,208.8 | 13.94 | 4.31 | 0.357 | 4/4 | 0.0000 |
| feed +10 % | 1,459.6 | 13.94 | 1.36 | 0.086 | 4/4 | 0.0000 |
| fouling, UA -10 % | 1,278.4 | 13.94 | 3.07 | 0.242 | 4/4 | 0.0000 |

The grid uses the exact-LMTD rating model; IPOPT uses the equation model with Chen's mean, both calibrated at the same design point.

## 12. Self-optimising control

Each candidate CV is held at its nominal optimal value (or backed off from the 15 C limit), with noise ±1 K on temperatures and ±1 % on flow, in every case of step 4; loss = J_u - J_u*(case). The valve saturates at the flow limits. Back-off moves the setpoint away from the seawater limit (temperatures down, flow up) until no case crosses 15 C.

| CV | Nominal setpoint | Back-off chosen | Setpoint used | Worst loss, no noise (USD/h) | Worst loss with noise (USD/h) | Mean (USD/h) | Worst per case: nominal (seawater 6 C) / seawater 3 C / seawater 9 C / feed -10 % / feed +10 % / fouling, UA -10 % |
|---|---|---|---|---|---|---|---|
| T_out (C) | 25.077 | 4.00 K | 21.077 | 180.38 | 180.38 | 142.67 | 147.67 / 180.38 / 77.54 / 161.57 / 134.78 / 154.06 |
| T_so (C) | 15.000 | 1.00 K | 14.000 | 39.74 | 77.54 | 38.56 | 35.39 / 16.58 / 77.54 / 31.82 / 36.92 / 33.11 |
| m (kg/s) | 1,349.503 | +60 % | 2,159.204 | 104.10 | 105.33 | 67.95 | 72.78 / 105.33 / 3.21 / 86.23 / 61.09 / 79.06 |

Ranked by worst loss after back-off: Tso, m, Tout. Best: **Tso**.

**Control loop and tuning** (FOPTD from the valve, k from the unit model at the optimum; τ and θ [ASUMSI]: exchanger and seawater holdup lag, valve stroke 3 s + transmitter 3 s; SIMC τ_c = θ against Ziegler-Nichols, `equipment/tools/tuning.py`):

| Loop | k (K per % flow) | τ (s) | θ (s) | SIMC K_c / τ_I (s) | SIMC M_s | ZN K_c / τ_I (s) | ZN M_s |
|---|---|---|---|---|---|---|---|
| Seawater valve -> T_out | -0.0226 | 40 | 6 | -147.479 / 40.0 | 1.59 | -221.345 / 18.9 | 2.49 |
| Seawater valve -> T_so | -0.0968 | 40 | 6 | -34.420 / 40.0 | 1.59 | -51.660 / 18.9 | 2.49 |

Recommended loop: TC on the seawater outlet temperature moving the seawater valve, setpoint 15 C minus the back-off in the table; the refrigerant outlet then floats with the seawater temperature and duty. A low-select on the valve keeps the flow within the velocity range.

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Inlet S11: T, P, F | 68.20 C, 23.979 bar a, 14,976.4 mol/s | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json |
| 2 | Outlet S12: T, P | 24.85 C, 23.729 bar a | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json; pr-c1/pr-c2 split at the dew point and 0.25 bar each: stream map D4 [ASUMSI] |
| 3 | Duty | 48.797 MW | Partial | computed from the stream map (Peng-Robinson) |
| 4 | Equation of state | Peng-Robinson | Confirmed | CONTEXT section 8; v10 choose("PR") |
| 5 | Seawater range | 3 / 6 / 9 C (nominal 6 C) | Partial | thinkstep (2017) p. 51 "Seawater (3-9°C)"; Jensen (2003) Table E.5 design seawater 6 C (WS6.md section 4) |
| 6 | Seawater rise at mode I | 8 K (6 -> 14 C) | Not yet | [ASUMSI] per cooler; Ministry of Petroleum and Energy, impact assessment Barents Sea south-east, p. 31 (papers/oed-barentshavet-so-andre-miljokonsekvenser.pdf): cooling water heated by about 8 C before discharge; Jensen (2003) Table E.5: 10 K (SW1), 6 K (SW2) |
| 7 | Seawater cp | 3,995 J/kg K | Confirmed | Sharqawy et al. (2010) via CoolProp MITSW, 3,995 J/kg K (equipment 01, no. 9) |
| 8 | UA at mode I | 1,469.8 kW/K | Partial | computed from nos. 1-3 and 6; constant in operation [ASUMSI] |
| 9 | Seawater outlet limit | 15 C | Confirmed | SFT (2004), Tillatelse til Snøhvit LNG etter forurensningsloven, condition 3.4: cooling water "skal ha en maksimal temperatur på 15 ºC" (as equipment 01, C1); applied per cooler [ASUMSI] (the permit is on the discharge) |
| 10 | Tube velocity range | 1.5-4.9 m/s -> 916-2,993 kg/s | Partial | IOGP S-614 (clause/table to confirm), 1.5-4.9 m/s for titanium tubes (equipment 01, no. 24); design velocity 2.5 m/s [ASUMSI] |
| 11 | Pump head, efficiency | 55 m, 0.75 [ASUMSI] | Partial | Coyle & Patel (2005, page to confirm) 50-60 m head for LNG plants; efficiency 0.75 [ASUMSI] (no pump curve; the Hammerfest 43,000 m3/h with five 2.7 MW pumps of equipment 01, nos. 18-19, gives 0.49 at 55 m) |
| 12 | Cost of electricity | 130.59 USD/h per MW shaft | Partial | v10 plant.costs: fuel 9 USD/MMBtu [ASUMSI], CO2 86.69 EUR/t, eta_GT 0.42, motor 0.97 |
| 13 | Unit optimum (nominal) | m 1,349.5 kg/s, T_out 25.077 C, T_so 15.000 C | Partial | IPOPT, grid- and multistart-checked |
| 14 | Measurement noise for SOC | T 1 K, flow 1 % | Partial | Verheyleweghen & Jäschke (undated author preprint; year and page to confirm) benchmark levels: T 1 K, flow 1 % (CONTEXT section 5) |
| 15 | Best CV (step 12) | Tso: worst loss 77.54 USD/h | Partial | unit model, 6 cases × 3 noise levels |
| 16 | Loop dynamics τ, θ | 40 s, 6 s | Not yet | [ASUMSI] |
| 17 | Disturbance fouling | UA -10 % | Not yet | [ASUMSI], as equipment 01 |
| 18 | pr.cond shadow price; slope of the condensing limit | 218.3 USD/h per bar; 0.513 bar/K | Partial | v10 multiplier (equipment/14-pr-k2, step 7; LESSONS 12); slope from plant.pr_limit at Tsw 12 +- 0.5 C |
| 19 | Statoil cooler data | SW1 44.4 MW, 6 -> 16 C; SW2 173.1 MW, 6 -> 12 C | Partial | Jensen (2003), Table E.5 (Statoil data, context/papers/jensen-2003-thesis.md) (pre-permit design data) |
