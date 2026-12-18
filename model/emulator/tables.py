"""Offline generator of the Peng-Robinson property tables used by the plant emulator.

    python3 -I model/emulator/tables.py            (about 1 min; writes data/tables.npz and data/tables_fit.json)

Every value comes from the site flash (src/thermo.js through model/v10/optim/mfc/site.py) after choose('PR'),
the same Peng-Robinson constants as the v10 residual model (model/v10/optim/mfc/srk.py); v10 checks each of
its solutions against this flash (dW < 1 kW, LESSONS 11-15).

Tables (common temperature grid for the exchanger tables so that hot composites are sums of rows):
  hot.<f>   h(T, P) of a hot stream f in the tubes      T 100-310 K step 0.5 K, P window of f
  cold.<k>  h(T, P) of a boiling refrigerant (shell)    same T grid, P window of the shell level k
            plus the dew temperature Tdew(P)
  vap.<c>   h(T, lnP), s(T, lnP) of compressor vapour   T 170-470 K step 1 K, P 1.2-65 bar (log grid)
Refrigerant tables are made at three compositions on the make-up line x(theta) = x0 + theta*(zsrc - x0)/max|zsrc - x0|,
theta = 0, 0.025, 0.05, 0.075, 0.10 (largest mole-fraction change); NG tables at N2 shift -0.01, 0, +0.01.
The fit error (bilinear interpolation, composition interpolation) is measured against fresh flashes at random
off-grid points and written to data/tables_fit.json.
"""
import sys, json, time, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
V10 = HERE.parent / 'v10'
sys.path.insert(0, str(V10))
from basis import choose            # noqa: E402
from optim.mfc import site         # noqa: E402

TG = dict(T0=100.0, dT=0.5, nT=421)                      # 100 ... 310 K
VG = dict(T0=170.0, dT=1.0, nT=301, lnP0=np.log(1.2e5), lnP1=np.log(65e5), nP=80)
PWIN = {   # bar a, step
    'hot.ng': (59.0, 63.0, 0.5), 'hot.pr': (17.0, 30.0, 0.5), 'hot.lr': (14.0, 26.0, 0.5), 'hot.sr': (45.0, 62.0, 0.5),
    'cold.prMP': (5.0, 12.0, 0.1), 'cold.prLP': (1.5, 5.0, 0.1), 'cold.lr': (1.2, 4.5, 0.1), 'cold.sr': (1.2, 4.5, 0.1)}
FLUID = {'hot.ng': 'ng', 'hot.pr': 'pr', 'hot.lr': 'lr', 'hot.sr': 'sr', 'cold.prMP': 'pr', 'cold.prLP': 'pr',
         'cold.lr': 'lr', 'cold.sr': 'sr', 'vap.pr': 'pr', 'vap.lr': 'lr', 'vap.sr': 'sr'}
THETA = [0.0, 0.025, 0.05, 0.075, 0.10]
NSHIFT = [-0.01, 0.0, 0.01]


def base():
    B = json.loads((V10 / 'results' / 'mode_I_released.json').read_text())
    p = B['p']
    x0 = {c: np.array(p[c]['z'], float) for c in ('pr', 'lr', 'sr')}
    zng = np.array(p['ng']['z'], float)
    src = {'lr': zng, 'sr': zng, 'pr': np.array(p['zS27'], float)}     # FF-1 NG, FF-2 LNG (feed composition), FF-3 System 27
    dirn = {c: (src[c] - x0[c]) / np.max(np.abs(src[c] - x0[c])) for c in x0}
    return p, x0, zng, src, dirn


def comp_of(fluid, k, x0, zng, dirn):
    if fluid == 'ng':
        s = NSHIFT[k]
        return np.array([zng[0] + s, zng[1] - s, zng[2], zng[3]])
    z = x0[fluid] + THETA[k] * dirn[fluid]
    z = np.clip(z, 0.0, 1.0)
    return z / z.sum()


def flash_grid(z, Ts, Ps):
    pts = [(z, T, P) for P in Ps for T in Ts]
    out = []
    for i in range(0, len(pts), 20000):
        out += site.flash(pts[i:i + 20000])
    H = np.array([o['H'] if o.get('H') is not None else np.nan for o in out], float).reshape(len(Ps), len(Ts))
    S = np.array([o['S'] if o.get('S') is not None else np.nan for o in out], float).reshape(len(Ps), len(Ts))
    beta = np.array([o['beta'] if o.get('beta') is not None else np.nan for o in out], float).reshape(len(Ps), len(Ts))
    return H, S, beta


def fill(a):
    """Replace failed flashes (NaN) by linear interpolation along T (rare, far from the operating range)."""
    a = a.copy()
    for r in a.reshape(-1, a.shape[-1]):
        bad = ~np.isfinite(r)
        if bad.any() and (~bad).sum() > 1:
            x = np.arange(len(r)); r[bad] = np.interp(x[bad], x[~bad], r[~bad])
    return a


def build():
    choose('PR')
    p, x0, zng, src, dirn = base()
    Tg = TG['T0'] + TG['dT'] * np.arange(TG['nT'])
    out = dict(T0=TG['T0'], dT=TG['dT'], nT=TG['nT'], theta=np.array(THETA), nshift=np.array(NSHIFT))
    meta = {'x0': {c: x0[c].tolist() for c in x0}, 'zng': zng.tolist(), 'src': {c: src[c].tolist() for c in src},
            'dir': {c: dirn[c].tolist() for c in dirn}, 'eos': 'PR', 'source': 'site flash (src/thermo.js), choose("PR")'}
    nfail = 0
    for key, (P0, P1, dP) in PWIN.items():
        f = FLUID[key]
        Ps = np.round(np.arange(P0, P1 + 1e-9, dP), 6)
        nk = len(NSHIFT) if f == 'ng' else len(THETA)
        H = np.zeros((nk, len(Ps), len(Tg)))
        dew = np.zeros((nk, len(Ps))); bub = np.zeros((nk, len(Ps)))
        for k in range(nk):
            z = comp_of(f, k, x0, zng, dirn)
            h, s, b = flash_grid(z, Tg, Ps * 1e5)
            nfail += int((~np.isfinite(h)).sum())
            H[k] = fill(h)
            if key.startswith('cold') or key == 'hot.pr':
                d = site.dew([(z, P * 1e5) for P in Ps]); bb = site.bub([(z, P * 1e5) for P in Ps])
                dew[k] = [np.nan if v is None else v for v in d]; bub[k] = [np.nan if v is None else v for v in bb]
        out[key + '.h'] = H
        out[key + '.P'] = np.array([P0, dP, len(Ps)], float)
        if key.startswith('cold') or key == 'hot.pr':
            out[key + '.dew'] = dew; out[key + '.bub'] = bub
        print(key, H.shape, 'fail', nfail, flush=True)
    Tv = VG['T0'] + VG['dT'] * np.arange(VG['nT'])
    lnP = np.linspace(VG['lnP0'], VG['lnP1'], VG['nP'])
    out['vap.T'] = np.array([VG['T0'], VG['dT'], VG['nT']], float)
    out['vap.lnP'] = np.array([VG['lnP0'], (VG['lnP1'] - VG['lnP0']) / (VG['nP'] - 1), VG['nP']], float)
    for c in ('pr', 'lr', 'sr'):
        H = np.zeros((len(THETA), VG['nP'], VG['nT'])); S = np.zeros_like(H)
        for k in range(len(THETA)):
            z = comp_of(c, k, x0, zng, dirn)
            h, s, b = flash_grid(z, Tv, np.exp(lnP))
            nfail += int((~np.isfinite(h)).sum())
            H[k] = fill(h); S[k] = fill(s)
        out[f'vap.{c}.h'] = H; out[f'vap.{c}.s'] = S
        print('vap', c, flush=True)
    for c in ('pr', 'lr', 'sr'):
        out['comp.' + c] = np.array([comp_of(c, k, x0, zng, dirn) for k in range(len(THETA))])
    out['comp.ng'] = np.array([comp_of('ng', k, x0, zng, dirn) for k in range(len(NSHIFT))])
    meta['failed_flashes_filled'] = nfail
    return out, meta


# ------------------------------------------------------------------ fit check against fresh flashes
def lerp2(tab, P0, dP, nP, T0, dT, nT, T, P):
    fi = np.clip((P - P0) / dP, 0, nP - 1 - 1e-9); i = int(fi); a = fi - i
    fj = np.clip((T - T0) / dT, 0, nT - 1 - 1e-9); j = int(fj); b = fj - j
    return ((1 - a) * ((1 - b) * tab[i, j] + b * tab[i, j + 1]) + a * ((1 - b) * tab[i + 1, j] + b * tab[i + 1, j + 1]))


def fit_check(out, meta, n=400, seed=5):
    rng = np.random.default_rng(seed)
    p, x0, zng, src, dirn = base()
    rep = {}
    for key, (P0, P1, dP) in PWIN.items():
        f = FLUID[key]
        nP = int(out[key + '.P'][2])
        # operating sub-window: where the plant runs (+-30 K around the exchanger ranges is covered by 100-310 K)
        Ts = rng.uniform(TG['T0'] + 1, TG['T0'] + TG['dT'] * (TG['nT'] - 2), n)
        Ps = rng.uniform(P0, P1 - dP, n)
        for kk, th in [(0, None), ('mid', 0.5 * THETA[1])]:
            if kk == 0:
                z = comp_of(f, 0, x0, zng, dirn); tab = out[key + '.h'][0]
            else:
                if f == 'ng':
                    z = np.array([zng[0] + 0.005, zng[1] - 0.005, zng[2], zng[3]]); tab = 0.5 * (out[key + '.h'][1] + out[key + '.h'][2])
                else:
                    z = x0[f] + th * dirn[f]; z = z / z.sum(); tab = 0.5 * (out[key + '.h'][0] + out[key + '.h'][1])
            ref = site.flash([(z, T, P * 1e5) for T, P in zip(Ts, Ps)])
            # local cp by central difference, to express the h error as a temperature error
            hp = site.flash([(z, T + 0.25, P * 1e5) for T, P in zip(Ts, Ps)]); hm = site.flash([(z, T - 0.25, P * 1e5) for T, P in zip(Ts, Ps)])
            err, errT = [], []
            for T, P, r, a, b in zip(Ts, Ps, ref, hp, hm):
                if r.get('H') is None: continue
                e = lerp2(tab, P0, dP, nP, TG['T0'], TG['dT'], TG['nT'], T, P) - r['H']
                cp = (a['H'] - b['H']) / 0.5
                err.append(e); errT.append(e / max(cp, 1.0))
            err = np.abs(err); errT = np.abs(errT)
            rep[f'{key}{"" if kk == 0 else ".composition_midpoint"}'] = dict(
                n=len(err), h_rms_J_mol=float(np.sqrt(np.mean(err ** 2))), h_p99_J_mol=float(np.percentile(err, 99)),
                h_max_J_mol=float(err.max()), T_equiv_rms_K=float(np.sqrt(np.mean(errT ** 2))),
                T_equiv_p99_K=float(np.percentile(errT, 99)), T_equiv_median_K=float(np.median(errT)))
        print('fit', key, rep[key]['T_equiv_rms_K'], rep[key]['T_equiv_p99_K'], flush=True)
    return rep


if __name__ == '__main__':
    t = time.time()
    out, meta = build()
    np.savez_compressed(HERE / 'data' / 'tables.npz', **out)
    meta['build_s'] = time.time() - t
    meta['fit'] = fit_check(out, meta)
    (HERE / 'data' / 'tables_fit.json').write_text(json.dumps(meta, indent=1) + '\n')
    print('done', time.time() - t)
