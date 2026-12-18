# Equipment 22 · lr-c · LR seawater cooler

Seawater cooler on the LR compressor discharge (lr-k, S39); the LR leaves as vapour (S40) to the refrigerant precooler pc-ref (MP section). In v10 its outlet is Tsw (12 C) and the LR enters the precooler there.

Files: `results/steps.json` (every number below), `results/fig_step3.png` (design profile), `results/fig_step9.png` (steps 9-11). Code: `equipment/tools/ws2c/` (`v10price.py` plant price of each cooler outlet on model v10, `cooler.py` unit model and IPOPT problem, `steps.py` the twelve steps, `readme.py` this page); plant runs in `equipment/tools/ws2c/runs/`. Basis: model v10 mode I, corrected base (`model/v10/results/mode_I_released.json`, J* = 18,219.95 USD/h), Peng-Robinson.

## 1. Inputs

| Stream | Name | From | T (C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | z N2/C1/C2/C3 |
|---|---|---|---|---|---|---|---|---|
| S39 | Discharge kompresor LR | lr-k | 70.42 | 20.439 | 5,605.2 | 164.0 | V | 0.0000 / 0.0912 / 0.8756 / 0.0332 |
| seawater in | intake | seawater system | 6.0 | — | — | 618.5 | L | — |

## 2. Outputs

| Stream | Name | To | T (C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | vapour fraction |
|---|---|---|---|---|---|---|---|---|
| S40 | LR setelah seawater cooler | pc-ref (MP) | 12.00 | 19.939 | 5,605.2 | 164.0 | V | 1.000 |
| seawater out | outfall | sea | 14.0 | — | — | 618.5 | L | — |

Duty 19.766 MW; closure on the stream map: mass 0.000 kg/s, refrigerant duty 19.766 MW = seawater duty 19.766 MW. Seawater at mode I: 6 -> 14 C (design rise 8 K, [ASUMSI] from the plant-wide 8 K of the OED impact assessment), 618.5 kg/s = 2,172 m3/h, pump 0.445 MW shaft (58.1 USD/h). Seawater-side pressure drop is inside the 55 m pump head.

## 3. Model

Counter-current exchanger in N equal-duty segments (`cooler.py`):

- refrigerant: h_j = h_in - (j/N)(h_in - h_out), T_j from the Peng-Robinson enthalpy h(T, P) of the v10 site flash (condensation and the phase boundaries on the table, pressure linear between inlet and outlet);
- seawater: T_w,j = T_si + ((N - j)/N) Q / (m c_p), entering at the refrigerant outlet end;
- UA = Σ (Q/N) / LMTD_j (exact log mean in the rating model; Chen (1987) mean in the IPOPT model, each calibrated at the same design point);
- pump: W = g H m / η, H = 55 m, η = 0.75 [ASUMSI]; cost c_pump = W · CE, CE = 130.59 USD/h per MW shaft (v10).

| Quantity | Value |
|---|---|
| UA at mode I (N = 40) | 874.4 kW/K (N = 200: 874.4) |
| Mean temperature difference Q/UA | 22.60 K |
| Smallest ΔT (pinch) | 6.00 K at 100 % of the duty from the refrigerant inlet |
| ΔT hot end / cold end | 56.42 / 6.00 K |
| Seawater flow range (tube velocity 1.5-4.9 m/s, design 2.5 m/s) | 371.1 - 1,212.2 kg/s (design 618.5) |
| Pump cost c_pump | 0.0939 USD/h per kg/s |

![step 3](results/fig_step3.png)

## 4. Disturbances

Seawater 3 / 6 / 9 C (v10 Tsw 9 / 12 / 15 C, warm-case start rule of WS6 at 15 C), feed ±10 % (v10 re-optimised, the cooler inlet from that plant optimum), fouling UA -10 % (unit only). "Fixed valve" = seawater flow held at its design value.

| Case | T_si (C) | Inlet T (C) | Inlet P (bar a) | F (mol/s) | Plant T_out (C) | Plant J* (USD/h) | Fixed valve: T_out / T_so (C) | Fixed valve feasible |
|---|---|---|---|---|---|---|---|---|
| nominal (seawater 6 C) | 6.0 | 70.42 | 20.439 | 5,605.2 | 12.0 | 18,219.95 | 12.00 / 14.00 | yes |
| seawater 3 C | 3.0 | 68.89 | 19.888 | 5,667.4 | 9.0 | 17,640.77 | 9.22 / 11.22 | yes |
| seawater 9 C | 9.0 | 72.05 | 21.036 | 5,540.3 | 15.0 | 18,832.06 | 14.79 / 16.80 | no |
| feed -10 % | 6.0 | 75.34 | 22.603 | 5,447.0 | 12.0 | 15,907.56 | 12.43 / 14.57 | yes |
| feed +10 % | 6.0 | 67.29 | 19.937 | 5,813.7 | 12.0 | 20,833.41 | 12.14 / 13.78 | yes |
| fouling, UA -10 % | 6.0 | 70.42 | 20.439 | 5,605.2 | 12.0 | 18,219.95 | 13.54 / 13.79 | yes |

## 5. Manipulated variable

Seawater flow m (control valve on the seawater outlet). At the nominal unit optimum +1 % of the design flow moves T_out by -0.0168 K and T_so by -0.0990 K. In v10 the outlet is fixed at Tsw (no DOF); physically the seawater flow sets it.

## 6. Controlled variables

| Candidate CV | Value at the nominal unit optimum |
|---|---|
| Refrigerant outlet T_out (C) | 12.168 |
| Seawater outlet T_so (C) | 15.000 |
| Seawater flow m (kg/s) | 548.2 |

## 7. Objective

J_u(m) = c_pump m + price(T_out). The price of the outlet temperature is read from v10 with a per-cooler outlet: v10 has one Tsw for every cooler, so `v10price.py` adds an offset dT_i to this cooler's outlet only (state block where its outlet enters v10), every other plant variable re-optimised. Slope from the IPOPT bound multiplier of dT_i (envelope theorem) and from finite differences at dT_i = -2..+2 K; curvature from the quadratic fit.

| Quantity | Value |
|---|---|
| Slope, multiplier (USD/h per K) | 10.722 |
| Slope, quadratic fit (USD/h per K) | 10.722 |
| Curvature (USD/h per K²) | -0.031 (rms of the fit 0.000 USD/h) |
| Plant ΔJ* at dT = +0, +1, +2, -1, -2 K | 0.00, 10.71, 21.38, -10.74, -21.51 USD/h |
| Slope per case (multiplier) | sw3 10.11, sw9 11.34, feed-10 9.49, feed+10 15.79, nominal 10.72 |

Check: the four per-cooler slopes at nominal (pr-c2, lr-c, sr-ac, sr-ic) add up to 198.34 USD/h per K, against the all-cooler Tsw slope of v10 (WS6: 194.8 below, 200.2 above 12 C). The extra (or missing) enthalpy enters the warm-end interval of the precooler section RPC-MP, whose UA and ΔT limits are not active at mode I, so the slope is exact to first order.

## 8. Constraints

| Constraint | Value at the nominal unit optimum | Limit | Margin |
|---|---|---|---|
| Seawater outlet T_so <= 15 C (SFT 2004, condition 3.4) | 15.00 | 15.0 | -0.00 |
| Tube velocity 1.5-4.9 m/s (IOGP S-614) -> m_min..m_max | 548.18 | 371.1 - 1,212.2 | 177.10 |

## 9. Contour and cost curve

![steps 9-11](results/fig_step9.png)

Left: unit cost over the seawater flow at nominal, with the pump and price parts, the T_so = 15 C line (m = 548.2 kg/s; smaller flows break the permit) and the velocity limits. Right: unit cost over seawater flow and seawater temperature 3-9 C (nominal inlet), the 15 C line and the feasible optimum at each seawater temperature.

## 10. Optimum (IPOPT)

| Case | m* (kg/s) | T_out* (C) | T_so* (C) | J_u* (USD/h) | Pump (USD/h) | Active |
|---|---|---|---|---|---|---|
| nominal (seawater 6 C) | 548.2 | 12.168 | 15.000 | 53.30 | 51.50 | T_so = 15 C (SFT 2004) |
| seawater 3 C | 418.8 | 9.881 | 15.000 | 48.24 | 39.34 | T_so = 15 C (SFT 2004) |
| seawater 9 C | 807.6 | 14.508 | 15.000 | 70.29 | 75.87 | T_so = 15 C (SFT 2004) |
| feed -10 % | 587.9 | 12.499 | 15.000 | 59.97 | 55.23 | T_so = 15 C (SFT 2004) |
| feed +10 % | 532.8 | 12.355 | 15.000 | 55.65 | 50.05 | T_so = 15 C (SFT 2004) |
| fouling, UA -10 % | 533.3 | 13.762 | 15.000 | 68.94 | 50.10 | T_so = 15 C (SFT 2004) |

The optimum sits on the seawater outlet limit (T_so = 15 C) in the cases where it is reachable: the plant price of this outlet (10.7 USD/h per K) is small against the pump work, so the cheapest cooling uses as little seawater as the permit allows. Not maximum cooling (Jensen & Skogestad 2006): the pump work and the 15 C limit decide. At seawater 9 C the limit forces more flow (6 K rise).

## 11. Verification

| Case | Grid best m (kg/s) | Grid step (kg/s) | IPOPT - grid m (kg/s) | J grid - IPOPT (USD/h) | Starts converged | Spread of the optima (kg/s) |
|---|---|---|---|---|---|---|
| nominal (seawater 6 C) | 549.4 | 1.40 | 1.23 | 0.080 | 4/4 | 0.0000 |
| seawater 3 C | 418.8 | 1.40 | 0.06 | 0.003 | 4/4 | 0.0000 |
| seawater 9 C | 807.8 | 1.40 | 0.19 | 0.016 | 4/4 | 0.0000 |
| feed -10 % | 588.7 | 1.40 | 0.83 | 0.059 | 4/4 | 0.0000 |
| feed +10 % | 534.0 | 1.40 | 1.19 | 0.057 | 4/4 | 0.0000 |
| fouling, UA -10 % | 534.0 | 1.40 | 0.72 | 0.044 | 4/4 | 0.0000 |

The grid uses the exact-LMTD rating model; IPOPT uses the equation model with Chen's mean, both calibrated at the same design point.

## 12. Self-optimising control

Each candidate CV is held at its nominal optimal value (or backed off from the 15 C limit), with noise ±1 K on temperatures and ±1 % on flow, in every case of step 4; loss = J_u - J_u*(case). The valve saturates at the flow limits. Back-off moves the setpoint away from the seawater limit (temperatures down, flow up) until no case crosses 15 C.

| CV | Nominal setpoint | Back-off chosen | Setpoint used | Worst loss, no noise (USD/h) | Worst loss with noise (USD/h) | Mean (USD/h) | Worst per case: nominal (seawater 6 C) / seawater 3 C / seawater 9 C / feed -10 % / feed +10 % / fouling, UA -10 % |
|---|---|---|---|---|---|---|---|
| T_out (C) | 12.168 | 3.50 K | 8.668 | 54.31 | 61.53 | 51.21 | 54.12 / 61.53 / 34.62 / 51.86 / 50.82 / 54.31 |
| T_so (C) | 15.000 | 1.00 K | 14.000 | 13.68 | 34.62 | 13.97 | 11.56 / 4.54 / 34.62 / 13.09 / 9.24 / 10.79 |
| m (kg/s) | 548.181 | +50 % | 822.272 | 27.95 | 28.40 | 18.43 | 21.07 / 28.40 / 1.64 / 18.63 / 19.26 / 21.56 |

Ranked by worst loss after back-off: m, Tso, Tout. Best: **m**.

**Control loop and tuning** (FOPTD from the valve, k from the unit model at the optimum; τ and θ [ASUMSI]: exchanger and seawater holdup lag, valve stroke 3 s + transmitter 3 s; SIMC τ_c = θ against Ziegler-Nichols, `equipment/tools/tuning.py`):

| Loop | k (K per % flow) | τ (s) | θ (s) | SIMC K_c / τ_I (s) | SIMC M_s | ZN K_c / τ_I (s) | ZN M_s |
|---|---|---|---|---|---|---|---|
| Seawater valve -> T_out | -0.0168 | 40 | 6 | -198.228 / 40.0 | 1.59 | -297.514 / 18.9 | 2.49 |
| Seawater valve -> T_so | -0.0990 | 40 | 6 | -33.682 / 40.0 | 1.59 | -50.552 / 18.9 | 2.49 |

By worst loss the best CV is m; by mean loss over the cases it is Tso. Recommended loop: FC on the seawater flow (setpoint in the table), with a high-limit override on the seawater outlet (15 C) through a selector.

## Summary of numbers and their status

Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).

| No | Quantity | Value | Status | Source |
|---|---|---|---|---|
| 1 | Inlet S39: T, P, F | 70.42 C, 20.439 bar a, 5,605.2 mol/s | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json |
| 2 | Outlet S40: T, P | 12.00 C, 19.939 bar a | Partial | v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json |
| 3 | Duty | 19.766 MW | Partial | computed from the stream map (Peng-Robinson) |
| 4 | Equation of state | Peng-Robinson | Confirmed | CONTEXT section 8; v10 choose("PR") |
| 5 | Seawater range | 3 / 6 / 9 C (nominal 6 C) | Partial | thinkstep (2017) p. 51 "Seawater (3-9°C)"; Jensen (2003) Table E.5 design seawater 6 C (WS6.md section 4) |
| 6 | Seawater rise at mode I | 8 K (6 -> 14 C) | Not yet | [ASUMSI] per cooler; Ministry of Petroleum and Energy, impact assessment Barents Sea south-east, p. 31 (papers/oed-barentshavet-so-andre-miljokonsekvenser.pdf): cooling water heated by about 8 C before discharge; Jensen (2003) Table E.5: 10 K (SW1), 6 K (SW2) |
| 7 | Seawater cp | 3,995 J/kg K | Confirmed | Sharqawy et al. (2010) via CoolProp MITSW, 3,995 J/kg K (equipment 01, no. 9) |
| 8 | UA at mode I | 874.4 kW/K | Partial | computed from nos. 1-3 and 6; constant in operation [ASUMSI] |
| 9 | Seawater outlet limit | 15 C | Confirmed | SFT (2004), Tillatelse til Snøhvit LNG etter forurensningsloven, condition 3.4: cooling water "skal ha en maksimal temperatur på 15 ºC" (as equipment 01, C1); applied per cooler [ASUMSI] (the permit is on the discharge) |
| 10 | Tube velocity range | 1.5-4.9 m/s -> 371-1,212 kg/s | Partial | IOGP S-614 (clause/table to confirm), 1.5-4.9 m/s for titanium tubes (equipment 01, no. 24); design velocity 2.5 m/s [ASUMSI] |
| 11 | Pump head, efficiency | 55 m, 0.75 [ASUMSI] | Partial | Coyle & Patel (2005, page to confirm) 50-60 m head for LNG plants; efficiency 0.75 [ASUMSI] (no pump curve; the Hammerfest 43,000 m3/h with five 2.7 MW pumps of equipment 01, nos. 18-19, gives 0.49 at 55 m) |
| 12 | Cost of electricity | 130.59 USD/h per MW shaft | Partial | v10 plant.costs: fuel 9 USD/MMBtu [ASUMSI], CO2 86.69 EUR/t, eta_GT 0.42, motor 0.97 |
| 13 | Plant price of T_out: slope, curvature | 10.72 USD/h/K, -0.03 USD/h/K² | Partial | v10 with a per-cooler outlet offset (equipment/tools/ws2c/runs/price_nominal.json) |
| 14 | Unit optimum (nominal) | m 548.2 kg/s, T_out 12.168 C, T_so 15.000 C | Partial | IPOPT, grid- and multistart-checked |
| 15 | Measurement noise for SOC | T 1 K, flow 1 % | Partial | Verheyleweghen & Jäschke (undated author preprint; year and page to confirm) benchmark levels: T 1 K, flow 1 % (CONTEXT section 5) |
| 16 | Best CV (step 12) | m: worst loss 28.40 USD/h | Partial | unit model, 6 cases × 3 noise levels |
| 17 | Loop dynamics τ, θ | 40 s, 6 s | Not yet | [ASUMSI] |
| 18 | Disturbance fouling | UA -10 % | Not yet | [ASUMSI], as equipment 01 |
