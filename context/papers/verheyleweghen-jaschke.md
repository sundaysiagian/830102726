# Verheyleweghen & Jäschke (NTNU): SOC on refrigeration and LNG
Recommended in supervision 1 as the simple model to start from ("ambil model, lalu
bikin CV, MV, constraint berdasarkan punya mereka").

## Verheyleweghen, A. & Jäschke, J. Self-optimizing control of an LNG liquefaction plant. Author preprint (37 pp.).
PDF: papers/verheyleweghen-jaschke-lng-soc-preprint.pdf
- SOC applied to a cascaded LNG liquefaction plant. Objective: minimum compressor
  energy subject to operational constraints.
- At the nominal optimum the minimum outlet-temperature spec and the maximum condenser
  duties are active, leaving **2 unconstrained DOF** after level and active-constraint
  control.
- Four structures compared: (1) constant LNG temperatures at evaporator outlets
  ("standard"), large loss; (2) linear combination of 2 measurements, H from the
  exact local method, much lower loss; (3) 8 measurements in H, lower still;
  (4) adding disturbance measurements, slightly lower (insignificant here).
- With (3) the steady-state loss is low enough that **no supervisory RTO layer is
  needed**. Closed-loop step responses shown.
- **Use:** template for our SOC step (measurement combinations, exact local method,
  loss comparison against a "standard" temperature structure).

## Verheyleweghen, A. & Jäschke, J. (2016). Self-optimizing control of a two-stage refrigeration cycle. IFAC DYCOPS 2016, Trondheim.
PDF: papers/verheyleweghen-jaschke-2016-refrigeration-soc.pdf
- J = economic trade-off between power and evaporator outlet temperatures; optimum
  leaves 2 unconstrained DOF (compressor speed, a valve opening).
- Loss reduction from SOC is small for physical disturbances because the cost surface
  is flat; SOC that includes **price measurements** keeps operation near-optimal under
  price changes, so RTO becomes unnecessary.
- **Use:** our J contains prices (gas, CO2, LNG); relevant if prices are treated as
  disturbances.

## Verheyleweghen, A. (2015). Modelling and simulation of a two-stage refrigeration cycle. MSc thesis, NTNU.
PDF: papers/verheyleweghen-2015-msc-refrigeration-model.pdf
- Full model derivation for the two-stage cycle used in the 2016 paper. **Use:**
  equation reference when building the CasADi model one cycle at a time
  (supervision 1: start with one cycle, then two).
