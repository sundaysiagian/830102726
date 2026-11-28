# Skogestad: self-optimizing control (core method papers)

## Skogestad (2000a). Plantwide control: the search for the self-optimizing control structure. J. Process Control 10, 487–507.
PDF: papers/skogestad-2000-self-optimizing-jpc.pdf
- Self-optimizing control: find CVs c that, at constant setpoints, give acceptable loss
  L = J(u,d) − J_opt(d) without re-optimising when disturbances occur.
- Procedure: **Step 1** DOF analysis; **Step 2** cost function and constraints;
  **Step 3** most important disturbances (uncertainty); **Step 4** optimisation
  (nominal and for disturbances); **Step 5** candidate CVs (active constraints first,
  then variables whose optimal value depends weakly on d, are sensitive to u, easy to
  measure); **Step 6** evaluate loss for the expected disturbance set d ∈ D and
  implementation error n ∈ D_c, with c = c_s fixed; **Step 7** further analysis
  (controllability, dynamics).
- **Use:** this is where a finite disturbance set legitimately appears: in step 6, to
  evaluate loss of fixed CV choices. Not to find the optimum (step 4 is optimisation).

## Skogestad (2000b). Self-optimizing control: the missing link between steady-state optimization and control. Comput. Chem. Eng. 24, 569–575.
PDF: papers/skogestad-2000-soc-missing-link-cce.pdf
- RTO computes optimal setpoints; the question is which variables c to hand to the
  control layer. Hierarchy: scheduling (weeks) → site-wide RTO (day) → local
  optimisation (h) → supervisory/MPC (min) → regulatory (s), linked through c.
- Design vs operation differ: in design feed is fixed (maximise P/F), in operation
  feed may be a DOF (∂P/∂F = 0 at optimum), which changes which constraints are active.

## Skogestad (2004a). Near-optimal operation by self-optimizing control: from process control to marathon running and business systems. Comput. Chem. Eng. 29, 127–137.
PDF: papers/skogestad-2004-near-optimal-soc.pdf
(The file "W13/Intro to self optimizing control.pdf" is the same paper.)
- Three classes: (A) hard to model → CVs by trial and error; (B) modellable but online
  optimisation impractical → CVs from a model (**our case**); (C) easy to model and
  optimise → use online optimisation.
- Systematic route for class B: scalar J → optimise over u₀ → identify active
  constraints and control them → choose self-optimizing CVs for the remaining
  unconstrained DOF.

## Course slides (Skogestad): APC1 introduction, APC2 plantwide control, Course 1.
PDFs: papers/skogestad-apc1-introduction.pdf, skogestad-apc2-plantwide-control.pdf,
skogestad-course1-plantwide-intro.pdf
- Plantwide procedure S1–S7: top-down S1 objective/constraints, S2 DOF and optimal
  operation (active-constraint regions), S3 primary CVs (SOC), S4 throughput
  manipulator; bottom-up S5 regulatory, S6 supervisory (switching between regions,
  selectors), S7 RTO only if needed.
- Used directly on the Method page (S1–S7 stepper).
