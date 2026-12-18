# WS2c: seawater coolers (equipment 20-24)

Units: pr-c1 (PR desuperheater, equipment 20), pr-c2 (PR condenser, 21), lr-c (LR cooler, 22), sr-ic (SR
intercooler, 23), sr-ac (SR aftercooler, 24). Twelve steps each, on model v10 mode I (corrected base, J* = 18,219.95
USD/h), Peng-Robinson. Write-ups: `equipment/2x-*/README.md`; numbers in `equipment/2x-*/results/steps.json`.

## Method
1. **Plant price of each cooler outlet** (`equipment/tools/ws2c/v10price.py`). v10 has one Tsw for every cooler, so
   an offset dT_i is added to one cooler's outlet only (state block where that outlet enters v10; for pr-c2 the
   condensing limit pr.cond is shifted along the PR bubble line, Ph >= pr_limit(Tsw) + s_cond dT), every other plant
   variable re-optimised. Slope from the IPOPT multiplier of dT_i (envelope theorem) and from finite differences at
   dT_i = -2..+2 K; curvature from the quadratic fit. Six cases: nominal, seawater 3 / 9 C (v10 Tsw 9 / 15 C, with the
   WS6 warm-case start rule), feed ±10 %, fouling (UA -10 %).
2. **Unit model** (`cooler.py`). Counter-current exchanger on a Peng-Robinson enthalpy profile of the refrigerant
   (N = 40 segments, checked against N = 200), UA from the stream-map duty and an 8 K seawater rise at mode I
   [ASUMSI], constant in operation. Cost J_u = c_pump m + price(T_out), pump 55 m head, efficiency 0.75 [ASUMSI] (no pump
   curve; the cited Hammerfest flow and installed pump power give 0.49 at 55 m), electricity 130.59 USD/h per MW shaft
   (v10 `plant.costs`; motor efficiency 0.97 [ASUMSI]). Constraints: seawater outlet <= 15 C (SFT 2004, condition 3.4, applied per cooler
   [ASUMSI]), tube velocity 1.5-4.9 m/s (IOGP S-614, clause/table to confirm), for pr-c2 the PR fully liquid at its outlet (pr.cond).
3. **Steps 9-12** (`steps.py`): grid over the seawater flow, IPOPT on the equation model (Chen mean), four starts;
   SOC with candidates T_out, T_so, m held at their nominal optimum or backed off from the 15 C limit, noise T 1 K,
   flow 1 %; FOPTD loop with SIMC and Ziegler-Nichols tuning (`equipment/tools/tuning.py`). README generator
   `readme.py`.
4. **PR split.** v10 lumps pr-c1 and pr-c2 (outlet at Tsw, 0.5 bar). Split at the PR dew point with 0.25 bar on each
   cooler (stream map D4) [ASUMSI]: duty 48.8 / 162.1 MW (23 / 77 %), against 20 / 80 % in Jensen (2003) Table E.5
   (SW1 44.4 MW, SW2 173.1 MW). pr-c1 has no plant interface of its own, so its cost is the pump work of both PR
   coolers with pr-c2 re-optimised for each pr-c1 flow (the two are not separable).

## Numbers (nominal, seawater 6 C)

| Unit | Duty (MW) | UA (kW/K) | Price of T_out (USD/h per K) | m* (kg/s) | T_out* (C) | T_so* (C) | J_u* (USD/h) | Active | Best CV (worst / mean loss, USD/h) |
|---|---|---|---|---|---|---|---|---|---|
| pr-c1 | 48.8 | 1,469.8 | via pr-c2 | 1,349.5 | 25.08 | 15.00 | 602.57 (both PR pumps + price) | T_so = 15 C | T_so (77.5 / 38.6) |
| pr-c2 | 162.1 | 21,431.6 | 169.76 | 5,362.2 | 11.84 | 13.58 | 475.79 | none (interior) | m +30 % (97.2 / 39.4) |
| lr-c | 19.8 | 874.4 | 10.72 | 548.2 | 12.17 | 15.00 | 53.30 | T_so = 15 C | m (28.4); T_so lowest mean (14.0) |
| sr-ic | 22.6 | 788.6 | 7.46 | 628.0 | 12.14 | 15.00 | 60.04 | T_so = 15 C | m (39.4); T_so lowest mean (17.9) |
| sr-ac | 17.2 | 808.3 | 10.40 | 477.1 | 12.17 | 15.00 | 46.59 | T_so = 15 C | m (23.9); T_so lowest mean (11.6) |

- **pr.cond is the key constraint** of the PR coolers: active at mode I, shadow price 218.3 USD/h per bar (v10
  multiplier, equipment/14-pr-k2; LESSONS 12). The limit moves 0.513 bar per K of pr-c2 outlet (plant.pr_limit at
  Tsw 12 ± 0.5 C), so the pressure route is 112.0 USD/h per K, 66 % of the 169.76 USD/h per K price of the pr-c2
  outlet; the remaining 57.8 USD/h per K is the warmer PR liquid entering the precooler. A 0.3 K margin on the pr-c2
  outlet costs about 51 USD/h.
- pr-c2 has an **interior optimum**: the pump work of the next kilogram of seawater equals the plant gain of a colder
  outlet; maximum cooling does not hold. The v10 plant point (T_out = 12 C) is 0.165 K warmer than the unit optimum.
  In the seawater 9 C case its seawater outlet reaches 15 C.
- pr-c1, lr-c, sr-ic, sr-ac sit on the 15 C seawater outlet limit in all six cases: their outlet prices (7.5-10.7
  USD/h per K) are small against pump work. pr-c1 takes the desuperheat where little seawater takes up much heat.
- Check: the four per-cooler slopes add to 198.34 USD/h per K against the all-cooler Tsw slope of v10 (WS6: 194.8
  below, 200.2 above 12 C).
- Verification: IPOPT = grid within one grid step in every case (pr-c1 nominal 12.6 kg/s at a 13.9 kg/s step, J
  difference 1.07 USD/h in favour of IPOPT); 4/4 starts converge to the same optimum.
- Recommended loops: pr-c2 FC on seawater flow with a 15 C high-limit override through a selector; the 15 C-active
  coolers TC on the seawater outlet (15 C minus back-off) with a low-select on the valve.

## Sources
SFT (2004) Snøhvit permit condition 3.4 (15 C); Ministry of Petroleum and Energy impact assessment p. 31 (8 K rise);
thinkstep (2017) p. 51 and Jensen (2003) Table E.5 (seawater 3-9 C, 6 C design, SW1/SW2 data); Sharqawy et al. (2010)
via CoolProp (cp 3,995 J/kg K); IOGP S-614 (velocity; clause/table to confirm); Coyle & Patel (2005) (pump head; page to confirm); Verheyleweghen &
Jäschke (noise; undated author preprint, year and page to confirm); v10 plant.costs. Each README closes with a No | Quantity | Value | Status | Source table.

## Open
- Loop dynamics τ = 90 s, θ = 6 s are [ASUMSI]; to be replaced by the emulator (WS5) step responses.
- The pr-c1/pr-c2 split point (dew point, 0.25 bar each) is [ASUMSI]; the 23 / 77 % duty split differs from the
  Statoil 20 / 80 %.
- The 15 C permit is on the combined discharge; applying it per cooler is conservative [ASUMSI]. A mixed-discharge
  limit would let pr-c2's 1.4 K margin carry warmer outlets elsewhere.
- Fouling level (UA -10 %) and 8 K design rise per cooler are [ASUMSI].

## Reproduce
```
cd /home/user/830102726
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 -I equipment/tools/ws2c/v10price.py all          # plant prices -> equipment/tools/ws2c/runs/price_*.json
python3 -I equipment/tools/ws2c/steps.py lr-c sr-ic sr-ac pr-c2 pr-c1   # pr-c2 before pr-c1
python3 -I equipment/tools/ws2c/readme.py                # the five README.md
```

## Decisions
- PR split · dew point, 0.25 bar per cooler · v10 has one lumped condenser, the dew point is the physical boundary
  between desuperheat and condensation · a duty split at Statoil's 20 / 80 % would move about 6.6 MW from pr-c1 to pr-c2.
- pr-c1 cost · pump work of both PR coolers with pr-c2 re-optimised · its outlet has no plant price of its own (it is
  pr-c2's inlet), 4 Dec rule that costs add only where parts are decoupled · a stand-alone pr-c1 would always choose
  minimum flow.
- Price of an outlet · per-cooler offset in v10 with everything else re-optimised, multiplier checked by finite
  differences · v10 has one Tsw for all coolers · a Tsw-wide price would give every cooler the price of all four (198 USD/h per K).
- pr.cond in the pr-c2 price · shifted along the PR bubble line (0.513 bar/K) · keeps the PR fully liquid at the
  pr-c2 outlet as v10 does · without the shift the price would miss 66 % of its value.
- 15 C per cooler · applied to each seawater outlet · conservative reading of the permit · a mixed-discharge limit
  relaxes the four coolers that sit on it.
- SOC ranking · worst loss with noise after back-off, mean reported alongside · worst case is the supervisor's
  criterion · by mean loss T_so wins for every 15 C-active cooler.
