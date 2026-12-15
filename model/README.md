# Integrated MFC-25 model

- `gpt-v0.8/` — the independent build delivered 15 Dec 2026 (archive SHA-256 d7fb9aae…a764), unchanged apart from three omitted files over 10 MB (results/trace8.csv, results/makeup_dynamics.json, RESULTS.html). Rebuild with `python code/run.py` from that folder (23 min).
- `v09/` — corrections on top of v0.8 following the 15 Dec audit (sourced base case, EOS check, degrees of freedom, ratio control, 12 steps per equipment). Imports v0.8's thermodynamics and fixed-area model; never edits v0.8 files.
