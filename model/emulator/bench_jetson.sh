#!/usr/bin/env bash
# Speed check of the plant emulator on the plant board (Jetson Orin Nano Super; also runs on a Pi or a PC).
# Prints the real-time factor per step size and PASS/FAIL against 10x (TA) and 20x (Ideal).
#   bash model/emulator/bench_jetson.sh [reps] [simulated seconds per run]
# Best results in the MAXN SUPER power mode (list the modes with nvpmodel -q --verbose, then sudo jetson_clocks)
# and nothing else running. Single-threaded on purpose: the bench uses one core, the other cores serve I/O.
set -e
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
REPS=${1:-5}; SIM=${2:-60}
python3 -c "import numpy, sys; print('python', sys.version.split()[0], 'numpy', numpy.__version__)"
command -v nvpmodel >/dev/null 2>&1 && (nvpmodel -q 2>/dev/null | head -2 || true)
python3 -I bench.py --reps "$REPS" --sim "$SIM" --dts 0.01,0.05,0.1,0.2,0.5 --out "results/bench_$(hostname).json"
echo "# substep 0.1 s (accuracy: superheats within 0.1 K of a 0.01 s substep)"
python3 -I bench.py --reps "$REPS" --sim "$SIM" --dts 0.1,0.2 --h 0.1 --out "results/bench_$(hostname)_h01.json"
