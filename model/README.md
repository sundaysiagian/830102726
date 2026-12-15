# Integrated MFC-25 model

- `gpt-v0.8/` — the independent build delivered 15 Dec 2026 (archive SHA-256 d7fb9aae…a764), unchanged apart from three omitted files over 10 MB (results/trace8.csv, results/makeup_dynamics.json, RESULTS.html). Rebuild with `python code/run.py` from that folder (23 min).
- `v09/` — superseded by v10 (cross-check). Corrections on top of v0.8 following the 15 Dec audit (sourced superheat floors and re-sized areas, PR discharge as a degree of freedom, GERG-2008 scenario, ratio-control valve locations, self-optimising control with measurement error, regulatory pairing and tuning, 12 steps per equipment). Imports v0.8's thermodynamics and fixed-area model; never edits v0.8 files. Start with `v09/README.md`.
- `v10/` — current basis (15 Dec). Plantwide CasADi + IPOPT model, equipment 6–11, make-up balances, region-based SOC. Start with `v10/STATUS.md`; rebuild with `python -I model/v10/run_all.py` from the repository root.
