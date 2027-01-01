# Calculation and result files behind the team's own numbers

All numbers are simulation results, design calculations or shop prices. None is a hardware measurement.

| Slides | What | File |
|---|---|---|
| 18, 79 | Loss against number of measurements | `kerugian_jumlah_pengukuran.json` |
| 22, 69, 118 | Parts cost and system value (separator `;`) | `biaya.csv` |
| 27, 48 | SOC loss with measurement noise only | `model/v10/results/soc.json` |
| 27, 48 | Loss with back-off and 0.4 K LNG temperature error | `model/v10/results/soc_robust_tlng0.4.json` |
| 27 | The same at 0.6 K | `model/v10/results/soc_robust_tlng0.6.json` |
| 48, 117 | Nominal optimum, shaft power 139.52 MW | `model/v10/results/mode_I.json` |
| 75 | Composition: P&ID streams and light-ends purge | `model/v10/results/ws1/sectionsA.json` |
| 75 | Composition: extra sources, filled once | `model/v10/results/ws1/opt_Bhold.json` |
| 75 | Composition: extra sources, filled continuously | `model/v10/results/ws1/multistart_B.json` |
| 82 | Relative gain array of the pairing. `gain` also gives the Niederlinski index 1.93 for c; the gains behind 1.67 for the PI loops are not stored | `rga.json` |
| 90 | LNG temperature response in simulation | `respons_suhu_lng.json` |
| 113 | Model computing time on an x86 computer | `model/emulator/results/bench_vm.json` |
| 114–116 | Half and double the target values, S27, S29, airflow, UART | `angka_spesifikasi.py` |
| 116 | Overshoot when τ and θ shift by ±20% | `s14_overshoot.py` |
| 117 | Cost formula and price parameters | `model/v10/plant.py` |
| 117, 118 | J* from shaft power, break-even, cost scope | `daya_ke_biaya.py` |

Names without a folder are in this folder; the others are paths from the repository root. `angka_spesifikasi.py` needs NumPy; the other two scripts need only Python 3.
