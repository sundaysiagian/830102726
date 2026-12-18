# WS2d · let-down devices: SR expander, SR bypass, LR JT valve, PR level valves lv1–lv4

Units: `equipment/25-sr-exp/`, `26-sr-byp/`, `27-lr-jt/`, `28-lv1/`, `29-lv2/`, `30-lv3/`, `31-lv4/`.
Shared code: `equipment/tools/ws2d/` (`v10runs.py` plant runs on v10, `valves.py` unit models, `steps.py` the twelve
steps, `readme.py` the unit pages). Plant runs: `equipment/tools/ws2d/runs/*.json`.

Work in progress; numbers follow when the plant runs land.

## Decisions

| Decision | Choice | Why | What changes otherwise |
|---|---|---|---|
| Split of the two v10 PR valves into lv1–lv4 | lv1/lv2 carry the v10 branch flows F.NGPC-MP / F.NGPC-LP, lv3/lv4 carry F.pr1 − F.NGPC-MP / F.pr2 − F.NGPC-LP | v10 sets each branch from its core's duty (F_branch = Q_core / Δh_cold, same cold-side states in both cores), so the split by section duty is the v10 split | a different split (e.g. by area) moves only the per-valve flows and openings, not J |
| Valve characteristic and sizing | equal percentage, R = 50, Kv sized for the mode I flow at 60 % opening, IEC 60534-2-1 liquid equation with choked flashing (FL 0.90) | no vendor data public; these are the textbook defaults for control valves in flashing service | openings in steps 4/8 shift; the plant optimum does not |
| Expander model in v10 | the SR let-down row of v10 shifted by φ·w (fixed point on w from the solved state), site check with the site model's expander at effective efficiency φη | v10 has no expander DOF; this keeps every other equation and the active set of v10 | — |
