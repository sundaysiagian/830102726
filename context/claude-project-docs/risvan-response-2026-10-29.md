# Response to Pak Risvan (29–30 Oct 2026) — handoff note

Requests from Pak Risvan: (1) modelled flowsheet, (2) explanation + rationale of the 11 scenarios, illustrated on the flowsheet, (3) profit/revenue/energy-cost table per scenario; then a presentation session.

## Deliverables (laptop: W9\Risvan)
- `Tanggapan Pak Risvan (draft 5).pptx` — current final (12 slides, draft-13 style, native-shape flowsheet, speaker notes). All stage-4 runs are in slide 10. PDF still to be exported in PowerPoint (File → Export → Create PDF/XPS). Drafts 1–4 superseded.
- `Pesan WhatsApp untuk Pak Risvan.txt` — reply text (mentions winter and summer findings).
- `builder\` — deck generator (build.py + px.py + fs.py + econ.py + letdown.py + s4.py + letdown.json + letdown_s4.json + zbox.json). Run in a cloud sandbox at /tmp/rz with `SRC=/tmp/w/d13` (unzipped `PPT Monev (draft 13).pptx`), reading case JSONs from staged `W9/model/results`. To reuse: unzip draft 13 to the SRC path, stage results, fix paths at the top of build.py, run `python3 build.py`.

## Economics used
J = p_W·W_el − (p_LNG − p_feed)·E_LNG, flash gas valued at feed price (Jensen & Skogestad PRICO form). Base: p_LNG €47.4/MWh (TTF Jan–Oct 2026 avg), margin €8/MWh, p_el €25/MWh (NO4), 8000 h/yr. Nominal profit ≈ €6,742/h. Composition-strategy differences €0.2–7.4/h; 97 % power cap production loss €118–121/h. Break-even power price ≈ €323/MWh (≈40 MW LNG per MW electric) → Mode II is the economically relevant mode.

## Stage 4 final results (W9\model\results\stage4_seawater, finished 30 Oct 11:09)
- 4 °C: fixed composition 12.939 MW electric, re-optimised 12.893 MW (−46 kW, +€1.1/h). Both feasible on the 320 grid; both miss only the 640-grid check on superheat P07 (9.96–9.97 K). Colder water itself saves 174 kW vs 5 °C. → constant composition is enough in winter.
- 10 °C, 100 % power cap: not feasible above ~85 % feed with either strategy (fixed: approach 0.1–0.2 K at 85 %; free: smallest violation 0.8 K at 87 %, approach NG1A). With pressures and UA fixed the exchangers pinch → pressure must become a DOF (model limitation, not proof plant cannot run).
- 97 % power cap, 5 °C: free composition PASS at 98.20 % feed; fixed composition reaches 98.06 % with 4 of 5 limits met (superheat L01 slightly below 10 K). 5 active limits for 5 inputs → correction cannot converge (no DOF left). Free composition +0.13 % feed ≈ €9.5/h.
- Crash cause (16:28, 01:16): a worker died at one correction step and the shared pool broke. Fixed in `run_stage4e.py` (own pool per case, pool rebuild, checkpoints, saved search → resume at correction).

## Other
- Laptop: bp work account (Intune MDM) disconnected 30 Oct; only ITB work account left.
- Caveats to disclose: 3 of 5 nominal composition coordinates at ±0.01 box edge; pressures fixed; local SLSQP; steady state; letdown outside boundary (8.4 % flash).
- User prefers running long computations himself via PowerShell with click-by-click instructions rather than Claude driving the laptop.
- Second laptop: user setting up Syncthing (Bill Stewart's syncthing-windows-setup; SyncTrayzor failed with Syncthing 2.x flag error) to sync the EL4090 folder.
