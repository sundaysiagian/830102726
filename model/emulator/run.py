"""Run the plant emulator: a scenario to CSV, or a paced loop driven over stdin/stdout (bench I/O process).

    python3 -I model/emulator/run.py --scenario seawater --t 1800 --dt 0.1 --out /tmp/sw.csv
    python3 -I model/emulator/run.py --stdio --realtime            # one JSON line in -> one JSON line out per step

Scenarios (no controller, open loop at the mode I commands): base, seawater (Tsea 6 -> 3 -> 9 degC), feed
(feed 1.0 -> 1.1 -> 0.9), feedT (Tfeed 12 -> 17), n2 (N2 +0.01), makeup (FF-1 at 50 %, composition 100x faster),
faults (T_LNG bias +2 K, sh4 frozen, PR discharge channel cut, SR valve stuck while commanded to 55 %).
--model fallback runs the light model instead.

stdio mode: each input line is a JSON object {"u": {...}, "d": {...}, "faults": {...}} (all optional, missing keys
hold); the emulator steps once per line (or once per dt with --realtime, using the newest line) and writes
{"t": s, "y": {...}, "flags": {...}} per step.
"""
import argparse
import csv
import json
import select
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import emu as E  # noqa: E402
from fallback import Fallback  # noqa: E402

COLS = ['T_LNG', 'sh1', 'sh2', 'sh3', 'sh4', 'Tng1', 'Tng2', 'Tng3', 'pr.Ph', 'pr.Pl', 'lr.Ph', 'lr.Pl', 'sr.Ph',
        'sr.Pm', 'sr.Pl', 'F.pr1', 'F.pr2', 'F.lr', 'F.sr', 'motor.pr', 'motor.lr', 'motor.sr', 'J', 'Tsw',
        'pr.cond_margin', 'minDT', 'x.lr.C1', 'x.sr.C1']


def scenario(name, t, T):
    u, d, f = {}, {}, {}
    if name == 'seawater':
        d['Tsea'] = 6.0 if t < 60 else (3.0 if t < T / 2 else 9.0)
    elif name == 'feed':
        d['feed'] = 1.0 if t < 60 else (1.1 if t < T / 2 else 0.9)
    elif name == 'feedT':
        d['Tfeed'] = 12.0 if t < 60 else 17.0
    elif name == 'n2':
        d['N2shift'] = 0.0 if t < 60 else 0.01
    elif name == 'makeup':
        u['ff.FF-1'] = 0.0 if t < 60 else 50.0
    elif name == 'faults':
        if t >= 60: f['T_LNG'] = {'bias': 2.0}
        if t >= 120: f['sh4'] = {'freeze': True}
        if t >= 180: f['pr.Ph'] = {'cut': True}
        if t >= 240:
            f['stuck.v.sr'] = True; u['v.sr'] = 55.0
    return u, d, f


def run_scenario(a):
    cfg = {'comp_speedup': 100.0} if a.scenario == 'makeup' else {}
    em = E.Emulator(dt=a.dt, config=cfg)
    fb = None
    if a.model == 'fallback':
        fb = Fallback(dt=a.dt, calib=em.cal)
        fb.reset_from(em.y_true, em.u, em.d, pc_cv=em.cfg['pc_cv'])
    u, d = dict(em.u), dict(em.d)
    rows = []
    t0 = time.perf_counter()
    n = int(round(a.t / a.dt))
    for i in range(n):
        t = i * a.dt
        du, dd, f = scenario(a.scenario, t, a.t)
        u.update(du); d.update(dd)
        if fb is None:
            y = em.step(u, d, f)
        else:
            y = fb.step(u, d)
        if i % max(1, int(round(a.every / a.dt))) == 0:
            rows.append([round(t + a.dt, 6)] + [y.get(c, float('nan')) for c in COLS])
    wall = time.perf_counter() - t0
    out = Path(a.out) if a.out else HERE / 'results' / ('run_%s.csv' % a.scenario)
    out.parent.mkdir(exist_ok=True)
    with open(out, 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['t'] + COLS)
        w.writerows(rows)
    print(json.dumps(dict(scenario=a.scenario, model=a.model, t=a.t, dt=a.dt, wall_s=wall, rtf=a.t / wall,
                          flags=em.flags, out=str(out))))


def run_stdio(a):
    em = E.Emulator(dt=a.dt)
    u, d, f = {}, {}, {}
    nxt = time.perf_counter()
    while True:
        line = None
        if a.realtime:
            while select.select([sys.stdin], [], [], 0)[0]:
                line = sys.stdin.readline()
                if not line:
                    return
        else:
            line = sys.stdin.readline()
            if not line:
                return
        if line and line.strip():
            try:
                m = json.loads(line)
                u, d, f = m.get('u', u), m.get('d', d), m.get('faults', f)
            except ValueError:
                pass                                  # a bad frame is ignored: the last commands hold
        y = em.step(u, d, f)
        sys.stdout.write(json.dumps(dict(t=round(em.t, 6), y=y, flags=em.flags)) + '\n')
        sys.stdout.flush()
        if a.realtime:
            nxt += a.dt
            time.sleep(max(0.0, nxt - time.perf_counter()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--scenario', default='base')
    ap.add_argument('--model', default='emulator', choices=['emulator', 'fallback'])
    ap.add_argument('--t', type=float, default=600.0)
    ap.add_argument('--dt', type=float, default=0.1)
    ap.add_argument('--every', type=float, default=1.0, help='CSV sample period, s')
    ap.add_argument('--out', default=None)
    ap.add_argument('--stdio', action='store_true')
    ap.add_argument('--realtime', action='store_true')
    a = ap.parse_args()
    run_stdio(a) if a.stdio else run_scenario(a)


if __name__ == '__main__':
    main()
