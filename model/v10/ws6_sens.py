"""WS6 sensitivity runs on v10 (open data items), every case started from the regime optimum.

    cd model/v10 && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I ws6_sens.py [case ...]

Cases (default: all, in this order):
  base      corrected mode I (results/mode_I_released.json): J*, active set, flows in t/h, compressor suction
            volume flows (against Bernocchi et al. 2007, Table 1: 36 / 42 / 42 m3/s for PR / LR / SR)
  sr464     SR circulation fixed at 463.642 t/h (Jensen 2003, Table E.5, NG1A(5) and NG1B(5))
  sr632     SR circulation fixed at 632.176 t/h (equipment 5 closure, equipment/05-subcooling-swhe/results/s4.json)
  tsw9 tsw10 tsw13 tsw15 tsw17   cooler outlet Tsw (deg C) = seawater + approach: 3/6/9 C seawater with a 6 K
            approach gives 9/12/15; 10 = 6 C seawater with Jensen 2003's 4 K PR condenser approach;
            13/17 = B100 Tabel A4's 7/11 C seawater with a 6 K approach
  elec      motor ratings 65/32/65 read as electrical input (plant.RATING_AT_SHAFT = False)
  mk_*      make-up directions, theta = 0.0025 (0.25 % of the loop inventory replaced by the source):
            mk_pr_s27 (FF-3, System 27 = N2-free product), mk_pr_c1 (pure methane), mk_pr_c2, mk_pr_c3 (System 26 products),
            mk_lr_c3, mk_lr_c2, mk_sr_n2 (air separation N2), mk_sr_c1
Results: results/ws6/sens.json (rewritten after every case; earlier cases kept).
"""
import sys, json, pathlib, functools, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
from copy import deepcopy
import loops
from loops import solve_free, plant_active, xval, OPV
from composition import at_d, with_z, mix, restrict, srk, reconstruction
from basis import choose, ROOT
import plant
print = functools.partial(print, flush=True)

OUT = ROOT / 'results' / 'ws6'
OUT.mkdir(parents=True, exist_ok=True)
FILE = OUT / 'sens.json'
MW = np.array(srk.MW)          # g/mol, N2/C1/C2/C3
B07 = {'pr2': 36.0, 'lr': 42.0, 'sr': 42.0}   # Bernocchi et al. (2007), LNG Industry, Table 1, inlet volume flow m3/s
THETA = 0.0025


def tph_to_mols(tph, z):
    return tph * 1e6 / 3600.0 / float(MW @ np.asarray(z))


def describe(m, r, p):
    """Plain numbers of one solved point."""
    if not r.get('ok'):
        return dict(ok=False, status=r.get('status'))
    out = dict(ok=True, valid=bool(r.get('valid')), accepted=bool(loops.good(r)), prLiq=r.get('prLiq'), J=r['J'], W_MW=r['W_MW'], motors=r['motors'],
               P=r['P'], Tng=r['Tng'], minDT=r.get('minDT'), released=r.get('released'),
               x={k: xval(m, k) for k in OPV}, active=plant_active(m))
    z = r['z']
    out['flow_tph'] = {k: float(v) * float(MW @ np.asarray(z['pr' if k.startswith('pr') else k])) * 3.6e-3
                       for k, v in r['F'].items()}
    out['flow_tph']['pr'] = out['flow_tph']['pr1'] + out['flow_tph']['pr2']
    vol = {}
    for c in ('pr1', 'pr2', 'lr', 'sr'):
        s = m.cold[c]
        vol[c] = float(m.val(m.F[c] * s['so']['Z'] * srk.R * s['Tout'] / s['Pc']))
        vol[c + '_T_C'] = float(m.val(s['Tout'])) - 273.15
        vol[c + '_P_bar'] = float(m.val(s['Pc'])) / 1e5
    out['suction_m3_s'] = vol
    out['Tsw'] = p['Tsw']
    return out


def load_out():
    return json.loads(FILE.read_text()) if FILE.exists() else {}


def put(key, val):
    d = load_out(); d[key] = val
    FILE.write_text(json.dumps(d, indent=1, default=float) + '\n')


def case(name, p0, base):
    t0 = time.time()
    p = p0
    fix = None
    pre = None
    if name in ('sr464', 'sr632'):
        tph = 463.642 if name == 'sr464' else 632.176
        fix = {'F.sr': tph_to_mols(tph, p0['sr']['z'])}
        pre = dict(F_sr_tph=tph, F_sr_mol_s=fix['F.sr'])
    elif name.startswith('tsw'):
        T = float(name[3:])
        p = at_d(p0, (0, T - p0['Tsw'], 0, 0))
        # The start must condense PR at the new cooler outlet: PR discharge raised to the condensing limit
        # (plant.pr_limit) if it lies below it; otherwise the site flash seeds the wrong phases.
        pre = dict(Tsw=T, seawater_C=T - 6.0)
    elif name == 'elec':
        plant.RATING_AT_SHAFT = False
    elif name.startswith('mk_'):
        _, L, src = name.split('_')
        z0 = {c: list(p0[c]['z']) for c in ('pr', 'lr', 'sr')}
        zs = {'s27': np.asarray(p0['zS27'], float),
              'c1': np.array([0, 1., 0, 0]), 'c2': np.array([0, 0, 1., 0]), 'c3': np.array([0, 0, 0, 1.]),
              'n2': np.array([1., 0, 0, 0])}[src]
        zl = mix(z0[L], zs, THETA)
        p = with_z(p0, {**z0, L: list(zl)})
        pre = dict(loop=L, source=src, theta=THETA, z_new=list(map(float, zl)))
    # Every start must condense PR at the cooler outlet: the PR discharge pressure is raised to the condensing
    # limit (plant.pr_limit, which depends on Tsw and the PR composition) when it lies below it; otherwise the
    # site flash seeds the wrong phases and IPOPT stops at the iteration limit.
    if p is p0: p = deepcopy(p0)
    lim = plant.pr_limit(p)
    if p['pr']['Ph'] < lim - 1e-3: p['pr'] = dict(p['pr'], Ph=lim + 0.02)
    try:
        m, r = solve_free(p, extra=base.get('extra', {}), fix=fix, log=print)
        rec = describe(m, r, p)
    finally:
        plant.RATING_AT_SHAFT = True
    rec['case'] = dict(pre or {}, pr_limit_bar=lim)
    if rec.get('ok') and base.get('J') is not None:
        rec['dJ'] = rec['J'] - base['J']
        rec['dW_MW'] = rec['W_MW'] - base['W_MW']
        b = set(base['active']); a = set(rec['active'])
        rec['active_added'] = sorted(a - b); rec['active_dropped'] = sorted(b - a)
        if name.startswith('mk_'):
            rec['dJ_per_0p1pct'] = rec['dJ'] / THETA * 0.001
    rec['seconds'] = time.time() - t0
    print(name, {k: rec.get(k) for k in ('ok', 'valid', 'accepted', 'J', 'dJ', 'active_added', 'active_dropped', 'seconds')})
    return rec


ALL = ['base', 'sr464', 'sr632', 'tsw9', 'tsw10', 'tsw13', 'tsw15', 'tsw17', 'elec',
       'mk_pr_s27', 'mk_pr_c1', 'mk_pr_c2', 'mk_pr_c3', 'mk_lr_c3', 'mk_lr_c2', 'mk_sr_n2', 'mk_sr_c1']

if __name__ == '__main__':
    choose('PR')
    names = sys.argv[1:] or ALL
    p0, m0, r0 = loops.start()
    base = describe(m0, r0, p0); base['extra'] = r0.get('extra', {})
    base['B07_m3_s'] = B07
    put('base', base)
    print('base', base['J'], base['flow_tph'], base['suction_m3_s'])
    for n in names:
        if n == 'base': continue
        put(n, case(n, p0, base))
