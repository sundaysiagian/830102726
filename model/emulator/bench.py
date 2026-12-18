"""Speed of the emulator (and the fallback) per fixed step dt: real-time factor RTF = dt / wall time per step.

Each run: reset at mode I, then n steps with the inputs moving (valve and power commands on slow sines, seawater
ramp), so the work per step is that of a transient. Repeated R times; best and median are reported with the load
average of the machine, because other processes share the cores. Pass marks: RTF >= 10 (TA) and >= 20 (Ideal).

    python3 -I model/emulator/bench.py [--reps 5] [--sim 60] [--dts 0.01,0.05,0.1,0.2,0.5] [--h 0.05] [--out f]
"""
import argparse
import json
import math
import os
import platform
import statistics
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import emu as E  # noqa: E402
from fallback import Fallback  # noqa: E402


def cpu_name():
    try:
        for line in open('/proc/cpuinfo'):
            if line.lower().startswith(('model name', 'hardware', 'cpu model')):
                return line.split(':', 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or platform.machine()


def board_name():
    for p in ('/proc/device-tree/model', '/sys/firmware/devicetree/base/model'):
        try:
            return Path(p).read_text().strip('\x00\n ')
        except OSError:
            continue
    return platform.node()


def inputs(u0, t):
    u = dict(u0)
    u['v.pr1'] = 50 + 2 * math.sin(t / 30); u['v.sr'] = 50 + 2 * math.sin(t / 45)
    u['W.SR1'] = u0['W.SR1'] + 0.5 * math.sin(t / 60)
    return u, {'Tsea': 6.0 + 2.0 * math.sin(t / 120)}


def run_emu(dt, n, tables, cal, h=0.05):
    em = E.Emulator(dt=dt, h=min(h, dt), calib=cal, tables=tables)
    u0 = dict(em.u)
    t0 = time.perf_counter()
    for i in range(n):
        u, d = inputs(u0, i * dt)
        em.step(u, d)
    w = (time.perf_counter() - t0) / n
    return w, em.flags


def run_fb(dt, n, cal, y0):
    fb = Fallback(dt=dt, calib=cal)
    fb.reset_from(y0, cal['u0'], cal['d0'], pc_cv='Pl')
    u0 = dict(cal['u0'])
    t0 = time.perf_counter()
    for i in range(n):
        u, d = inputs(u0, i * dt)
        fb.step(u, dict(cal['d0'], **d))
    return (time.perf_counter() - t0) / n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--reps', type=int, default=5)
    ap.add_argument('--sim', type=float, default=60.0, help='simulated seconds per run')
    ap.add_argument('--dts', default='0.01,0.05,0.1,0.2,0.5')
    ap.add_argument('--ncell', type=int, default=None)
    ap.add_argument('--h', type=float, default=0.05, help='largest substep, s')
    ap.add_argument('--out', default=None)
    a = ap.parse_args()
    cal = json.loads((E.DATA / 'calibration.json').read_text())
    if a.ncell and a.ncell != cal.get('ncell'):
        sys.exit('calibration.json is for ncell=%s; recalibrate with calibrate.py %d' % (cal.get('ncell'), a.ncell))
    tables = E.Tables()
    y0 = E.Emulator(calib=cal, tables=tables).y_true
    info = dict(cpu=cpu_name(), board=board_name(), machine=platform.machine(), python=platform.python_version(),
                numpy=__import__('numpy').__version__, ncpu=os.cpu_count(), ncell=cal.get('ncell'),
                load_before=os.getloadavg(), h=a.h)
    print('#', json.dumps(info))
    rows = []
    for dt in [float(x) for x in a.dts.split(',')]:
        n = max(50, int(a.sim / dt))
        ws, fl = [], None
        for _ in range(a.reps):
            w, fl = run_emu(dt, n, tables, cal, a.h)
            ws.append(w)
        wf = [run_fb(dt, n, cal, y0) for _ in range(a.reps)]
        best, med = min(ws), statistics.median(ws)
        r = dict(dt=dt, steps=n, substeps=max(1, int(round(dt / min(a.h, dt)))), h=min(a.h, dt), ms_best=best * 1e3,
                 ms_median=med * 1e3, rtf_best=dt / best, rtf_median=dt / med,
                 pass_TA=dt / med >= 10, pass_Ideal=dt / med >= 20,
                 fallback_ms_median=statistics.median(wf) * 1e3, fallback_rtf_median=dt / statistics.median(wf),
                 flags=fl, load=os.getloadavg())
        rows.append(r)
        print('dt %.3f s  step %.3f ms (best %.3f)  RTF median %.1f best %.1f  10x %s  20x %s  | fallback %.3f ms RTF %.0f'
              % (dt, r['ms_median'], r['ms_best'], r['rtf_median'], r['rtf_best'],
                 'PASS' if r['pass_TA'] else 'FAIL', 'PASS' if r['pass_Ideal'] else 'FAIL',
                 r['fallback_ms_median'], r['fallback_rtf_median']), flush=True)
    info['load_after'] = os.getloadavg()
    res = dict(info=info, rows=rows)
    out = Path(a.out) if a.out else HERE / 'results' / ('bench_%s.json' % platform.machine())
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(res, indent=1))
    print('# written', out)


if __name__ == '__main__':
    main()
