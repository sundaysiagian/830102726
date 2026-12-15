# MFC-25 v0.8 | Phase G

Review sequence so far • A → B → C1 → C2 → C3 → C4 → C5 → C6 → C7 → C8 → C9 → C10 → C11 → C → D → E → F → G

The cumulative model, offline report, figures and updated 150-row register include the new integrated dynamics. All 18 review snapshots are assembled from computed files. Current review checkpoint is G.

This is a cumulative review of the verified v0.7 G checkpoint, SHA-256 350b11efc1c7cb0d66a8412b50132f0f44623881aa6f0b21ff61db6bfef15331. Existing calculations are included in every checkpoint. The snapshots group new results by their engineering phase. They are assembled from completed calculations. They do not imply independent new solves for unchanged equipment. Source records and runnable code are synchronized across all checkpoints. Earlier snapshots retain the previous HTML and register until the integrated G review.

## Reproduce

Extract into a writable folder and work there. From PowerShell 7 or cmd with Python 3.11 the full command is

    python -m pip install -r requirements.txt && python code/run.py

If the dependencies are already installed, run

    python code/run.py

The numerical workflow uses the packaged inputs offline. A complete rerun includes the original design and constrained optimization. Leave time for compilation and nonlinear solves. Historical retrieval logs, package hashes and intermediate archives are separate delivery records. The Python modules and pinned requirements are supplied. No installed packages or third-party papers are bundled.

To check an untouched G package before modifying or recomputing it, run

    python code/audit7.py --archive

After a recomputation omit --archive to verify the updated tables independently of the original byte hashes. Keep assertions enabled. Restore the last verified archive if anything is missing and recompute from inputs.

To repeat only the v0.8 study from the supplied earlier results, run python code/refresh8.py. It recalculates the dynamic model before regenerating the report. The full command above also includes prior phases.

The nominal model assumes sealed PR, uncertain efficiencies and fixed conductances. A nonzero R3, actual pressure and flow resolution, verified compressor maps, field assays, site cooling-water allocation, valve data and full transient verification remain open. Do not apply this study as plant operating instructions.

## Revision 0.8 | 15 December 2026

Start with RESULTS.html for the self-contained review and MODEL.md for equations. Search for the section headed v0.8. The nominal economic solution remains 123.546 MW net shaft and 127.992 MWe motor input. The guarded starting point uses 123.552 MW net shaft, R1 = 0.905608 and R2 = 0.779538 kg/kg and R3 = 0 for sealed precooling. Neither sealing nor the alternative System 27 route has been established at the site.

Dynamic test results are model predictions. An abrupt 1% feed increase gives 1.233 K minimum B-stage MR return superheat in a 12 s nonlinear run. A 180 s ramp gives 2.184 K minimum across the constraints in the local model. The 0.5% reduction changes thermal verdict when the nonlinear time step is halved, so treat it as inconclusive. The final thermal values in twelve separate nonlinear stationary solves are all above 2.19 K. Endpoint checks alone miss transient failures.

The equipment studies, plant balances, economic design, disturbance dispatch, SOC calculations and make-up alternatives in v0.7 remain intact. The v0.8 additions comprise 96 local trajectories, 38 robustness scenarios, 72 ramp tests, 36 time-grid comparisons, 432 frozen linear branch checks, 81 nonlinear event replays, 12 nonlinear endpoints and three short nonlinear integrations counting the time-step repeat. The 150-row assumption register includes 12 Confirmed, 29 Partial, 106 Unconfirmed and 3 FITTED. The first search batch was reconstructed from notes after interruption. The source log identifies that limitation. The installation and operating times remain unverified.

The new calculations ran twice using the checked v0.7 G archive. All 145 result files, 43 figures, the HTML, MODEL.md and assumptions.csv matched byte for byte across these folders. This comparison includes unchanged earlier files copied from the same archive. The original A–G optimizations were not rerun in this incremental release. The 89 model and verification modules plus a short refresh driver are supplied. No prior numerical output was rebuilt from memory.

Useful entry points are results/trials8.csv, tuning8.csv, gain8.csv, march8.csv, refine8.csv, ramp8.csv, replay8.csv, endpoint8.csv, robust8.csv, time8.csv and water8.csv. For older work see nominal_streams.csv, nominal_units.csv, dispatch_table.csv, reopt7.csv and trim7_balances.csv in results. The cumulative model and source register contain the design comparisons and open issues.

Outstanding tasks include identifying actual actuator and measurement dynamics, obtaining plant compressor and valve maps, validating the seawater share and System 26/27 losses, testing the controller beyond its local region, modelling distributed fluid inventory, and independently varying parameters still grouped in the assumption register. Coupled units are assessed jointly where they share an objective. The study does not provide commissioning instructions or prove global optimality.
