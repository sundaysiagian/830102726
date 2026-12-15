"""Draw the reviewed P&ID (src/pid.js) with the stream numbers of stream_map.json on its lines.
Run from the repository root after stream_map.py:  python3 -I equipment/00-plant-map/draw_pid.py
Output: equipment/00-plant-map/pid_streams.png (and .pdf)."""
import json, math, pathlib, subprocess
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyBboxPatch

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
pid = json.loads(subprocess.run(['node', '-e', "require('./src/pid.js');process.stdout.write(JSON.stringify(globalThis.PID))"],
                                cwd=ROOT, capture_output=True, text=True, check=True).stdout)
sm = json.loads((HERE / 'stream_map.json').read_text(encoding='utf8'))
COL = {'feed': '#b5ad00', 'lng': '#c98a12', 'pr': '#2238b8', 'lr': '#8b2c95', 'sr': '#cf2b2b', 's27': '#1d8f99', 'sig': '#888888'}
W, H = pid['W'], pid['H']
fig = plt.figure(figsize=(16.5, 16.5 * H / W))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis('off')

# lines
for i, l in enumerate(pid['L']):
    xs, ys = zip(*l['pts'])
    c = COL.get(l['cls'], '#555')
    ax.plot(xs, ys, color=c, lw=0.9 if l.get('thin') or l['cls'] == 'sig' else 1.8, ls='--' if l['cls'] == 'sig' else '-', solid_capstyle='round', zorder=2)
    if l.get('arrow'):
        (x0, y0), (x1, y1) = l['pts'][-2], l['pts'][-1]
        ax.annotate('', xy=(x1, y1), xytext=(x0 + 0.85 * (x1 - x0), y0 + 0.85 * (y1 - y0)) if math.hypot(x1 - x0, y1 - y0) > 20 else (x0, y0),
                    arrowprops=dict(arrowstyle='-|>', color=c, lw=1.0, mutation_scale=9), zorder=3)

# scope of every P&ID id (from the unit list)
SCOPE = {}
for u in sm['units']:
    for part in u['id'].split(' + '):
        SCOPE[part] = u['scope']
for m in ('pr-m', 'lr-m', 'sr-m'): SCOPE[m] = 'full 12'
# equipment
for e in pid['E']:
    x, y, t = e['x'], e['y'], e['type']
    w, h = e.get('w', 36), e.get('h', 36)
    kw = dict(fc='white', ec='#222', lw=1.0, zorder=4)
    if t in ('pfhe', 'swhe', 'gtgbox', 'auxhx'):
        ww, hh = (w, h) if t in ('pfhe', 'swhe') else ((120, 50) if t == 'gtgbox' else (60, 40))
        ax.add_patch(Rectangle((x - ww / 2 if t != 'swhe' else x, y - hh / 2 if t != 'swhe' else y), ww, hh, **kw))
        cx, cy = (x, y) if t != 'swhe' else (x + ww / 2, y + hh / 2)
    elif t == 'drumV':
        hh = e.get('h', 50); ax.add_patch(FancyBboxPatch((x - 10, y - hh / 2), 20, hh, boxstyle='round,pad=0,rounding_size=9', **kw)); cx, cy = x, y
    elif t == 'drumH':
        ax.add_patch(FancyBboxPatch((x - 26, y - 14), 52, 28, boxstyle='round,pad=0,rounding_size=12', **kw)); cx, cy = x, y
    elif t == 'valve':
        if e.get('v'):
            ax.add_patch(Polygon([(x - 7, y - 10), (x + 7, y - 10), (x - 7, y + 10), (x + 7, y + 10)], closed=True, **kw))
        else:
            ax.add_patch(Polygon([(x - 10, y - 7), (x - 10, y + 7), (x + 10, y - 7), (x + 10, y + 7)], closed=True, **kw))
        cx, cy = x, y
    elif t == 'comp':
        ax.add_patch(Polygon([(x - 14, y - 16), (x + 14, y - 9), (x + 14, y + 9), (x - 14, y + 16)], closed=True, **kw)); cx, cy = x, y
    elif t == 'turb':
        ax.add_patch(Polygon([(x - 14, y - 9), (x + 14, y - 16), (x + 14, y + 16), (x - 14, y + 9)], closed=True, **kw)); cx, cy = x, y
    elif t in ('cooler', 'motor', 'takeoff'):
        ax.add_patch(Circle((x, y), 16 if t == 'cooler' else 13, **kw)); cx, cy = x, y
        if t == 'cooler': ax.plot([x - 10, x - 4, x + 4, x + 10], [y + 6, y - 6, y + 6, y - 6], color='#1a8f4a', lw=0.9, zorder=5)
        if t == 'motor': ax.text(x, y, 'M', ha='center', va='center', fontsize=6.5, zorder=5)
        if t == 'takeoff': ax.text(x, y, 'FF', ha='center', va='center', fontsize=5.5, zorder=5)
    elif t == 'boundary':
        ax.add_patch(Polygon([(x - 14, y - 10), (x + 14, y - 10), (x, y + 12)], closed=True, **kw)); cx, cy = x, y
    else:
        ax.add_patch(Rectangle((x - 12, y - 12), 24, 24, **kw)); cx, cy = x, y
    dy = -(h / 2 + 9) if t in ('pfhe',) else (h / 2 + 11 if t in ('swhe',) else -24)
    sc = SCOPE.get(e['id'], '')
    fc = '#cfe3ff' if sc.startswith('full 12') else '#e6e6e6' if sc.startswith('1-3') else '#ffd9a8' if sc.startswith('terbuka') else '#f6f6f6'
    if t == 'gtgbox': dy = 0
    ax.text(cx, (y + h + 11) if t == 'swhe' else cy + dy, e['id'] if t != 'gtgbox' else 'gtg (power island)', ha='center', va='center', fontsize=6.3, color='#111', zorder=6,
            bbox=dict(boxstyle='round,pad=0.15', fc=fc, ec='none'))

# stream labels: on the first P&ID line listed for the stream, spread along the line when shared
def point_on(pts, f):
    seg = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]
    L = sum(seg); d = f * L
    for (a, b), s in zip(zip(pts, pts[1:]), seg):
        if d <= s and s > 0:
            t = d / s; return a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])
        d -= s
    return pts[-1]
on_line = {}
for s in sm['streams']:
    if s['lines']: on_line.setdefault(s['lines'][0], []).append(s)
FRAC = {29: [0.06, 0.22, 0.9], 38: [0.06, 0.24, 0.93], 14: [0.5, 0.86], 16: [0.25, 0.85], 5: [0.3, 0.9], 6: [0.4, 0.92], 7: [0.25, 0.9], 8: [0.3, 0.9], 3: [0.5], 19: [0.2, 0.9], 43: [0.5], 32: [0.25, 0.75], 44: [0.25, 0.75], 41: [0.4], 40: [0.6]}
CYC = {'ng': 'feed', 'pr': 'pr', 'lr': 'lr', 'sr': 'sr', 's27': 's27'}
# manual positions (frame units) where the automatic place collides; None = stream lies inside a block
OVR = {'S05': (650, 1061), 'S06': (650, 1029), 'S08': (782, 1004), 'S09': (842, 974), 'S43': (724, 913),
       'S37': (1116, 650), 'S38': (1154, 664), 'S41': None, 'S53': None, 'S40': (1100, 125), 'S52': (1320, 100),
       'S42': (512, 822), 'S54': (482, 884), 'S55': (770, 885), 'S59': (845, 1100)}
for li, ss in on_line.items():
    pts = pid['L'][li]['pts']
    fr = FRAC.get(li, [0.5] if len(ss) == 1 else [(k + 1) / (len(ss) + 1) for k in range(len(ss))])
    for k, s in enumerate(ss):
        if s['id'] in OVR:
            if OVR[s['id']] is None: continue
            x, y = OVR[s['id']]
        else:
            x, y = point_on(pts, fr[min(k, len(fr) - 1)])
        c = COL['lng' if s['id'] in ('S07', 'S08', 'S09', 'S10') else CYC[s['cycle']]]
        ax.text(x, y, s['id'], ha='center', va='center', fontsize=6.4, color=c, fontweight='bold', zorder=8,
                bbox=dict(boxstyle='round,pad=0.18', fc='white', ec=c, lw=0.7))
# streams without a drawn line (inside a block)
inside = {'pc-ng': ['S03'], 'pc-ref': ['S15', 'S18', 'S19', 'S41', 'S53']}
pos = {e['id']: (e['x'], e['y']) for e in pid['E']}
ax.text(60, 1200, 'Aliran di dalam blok (tanpa garis sendiri di P&ID):\n  pc-ng: S03 (NG di antara level MP dan LP)\n  pc-ref: S15, S18, S19 (PR cair, perbedaan D1),\n             S41 (LR), S53 (SR) di antara level MP dan LP\n\nPerbedaan P&ID dan model v10: D1–D9 (lihat tabel aliran).\nLoop thermosiphon drum–exchanger tidak dimodelkan (D3).',
        fontsize=6.8, color='#333', va='top', zorder=8)
# legend and title
items = [('NG (gas umpan / LNG)', 'feed'), ('Precooling refrigerant (PR)', 'pr'), ('Liquefaction refrigerant (LR)', 'lr'), ('Subcooling refrigerant (SR)', 'sr'), ('Dari System 27', 's27'), ('Sinyal ratio control', 'sig')]
for k, (t, c) in enumerate(items):
    ax.plot([1380, 1420], [1142 + 20 * k] * 2, color=COL[c], lw=1.8, ls='--' if c == 'sig' else '-')
    ax.text(1430, 1142 + 20 * k, t, va='center', fontsize=7)
ax.text(1380, 1118, 'System 25, aliran S01–S63 (model v10, Peng-Robinson)', fontsize=8.5, fontweight='bold')
for k, (t, fc) in enumerate([('12 langkah penuh (ada biaya / MV)', '#cfe3ff'), ('Langkah 1–3 + cek (drum, akumulator)', '#e6e6e6'), ('Fungsi belum dikonfirmasi', '#ffd9a8')]):
    ax.text(1400, 1325 - 21 * (2 - k), 'id', fontsize=6.3, va='center', ha='center', bbox=dict(boxstyle='round,pad=0.15', fc=fc, ec='none'))
    ax.text(1430, 1325 - 21 * (2 - k), t, va='center', fontsize=7)
fig.savefig(HERE / 'pid_streams.png', dpi=170)
fig.savefig(HERE / 'pid_streams.pdf')
print('saved')
