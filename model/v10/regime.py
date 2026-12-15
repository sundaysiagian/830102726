"""Phase regime of the operation model.

Each state block of the equation-oriented model has a fixed phase kind (V, L, 2P), taken from the site
flash at the start point. A two-phase block cannot leave the two-phase region: at vV = 0 it is held at
its bubble point. In the first operation optimum the SR stream at the LCHX outlet (block sr.b3) sat at
vV = 0 with a large multiplier, i.e. the optimum wanted subcooled liquid there and the regime forbade it.
The rules below are those of optim/mfc/mfc.py solve_stage, applied at the optimum until nothing changes:
1. a two-phase block at vV = 0 (or 1) becomes guarded liquid L! (or vapour V!): single phase with an
   explicit validity constraint T <= T_bubble (or T >= T_dew);
2. a single-phase block that the site flash finds two-phase becomes guarded in its model phase.
A guard that binds is kept (releasing it to 2P did not converge from this start). The regime found this
way is checked against an independent, regime-free formulation: every SR hot-side block (RPC-LP, LCHX,
separator and LCHX outlet) is given the complementarity flash of optim/mfc/eo.py (kind 'any'), in which
the phase is a result of the optimisation (Gopal & Biegler 1999; Kamath, Biegler & Grossmann 2010).
"""
import re
import plant
from study import *
from control import Program


def build(ua):
    m = system(design(), N=N, ua=ua)
    solve(m)
    P = Program(m)
    z, o = P.solve()
    m.nlp.sol = z
    return m, P, z, o


def derive(ua, max_it=16):
    plant.REGIME.clear()
    hist = []
    for it in range(max_it):
        m, P, z, o = build(ua)
        au = P.audit(z)
        new = {}
        for name, zz, T, Pp, kind, s in m.blocks:
            if kind == '2P':
                vv = m.val(s['vV'])
                if vv < 1e-6: new[name] = 'L!'
                elif vv > 1 - 1e-6: new[name] = 'V!'
        bad = m.phase_check()
        for b in bad:
            if b[1] in ('L', 'V') and b[2] == '2P': new[b[0]] = b[1] + '!'
        new = {k: v for k, v in new.items() if plant.REGIME.get(k) != v}
        hist.append(dict(step=it, kinds=dict(plant.REGIME), J=o['J'], W=float(m.val(m.Wtot)), ok=o['ok'], active=o['active'],
                         mismatch=[[str(b[0]), str(b[1]), str(b[2]), float(b[3])] for b in bad], minDT=float(au['minDT']),
                         dW_kW=float(au['dW']) * 1000, switch=new))
        print('regime step', it, round(o['J'], 3), round(float(m.val(m.Wtot)), 4), o['ok'], new, flush=True)
        if not new: break
        plant.REGIME.update(new)
    else:
        raise ArithmeticError('regime did not settle')
    assert o['ok'] and not bad, (o, bad)
    keep = dict(plant.REGIME)
    names = [b[0] for b in m.blocks if re.match(r'^(RPC-LP\.sr|LCHX\.sr|sr\.b[23]$)', b[0])]
    plant.REGIME.clear()
    plant.REGIME.update({k: v for k, v in keep.items() if k not in names})
    plant.REGIME.update({k: 'any' for k in names})
    try:
        m2, P2, z2, o2 = build(ua)
        au2 = P2.audit(z2)
        cross = dict(blocks=names, J=o2['J'], W=float(m2.val(m2.Wtot)), ok=o2['ok'], minDT=float(au2['minDT']),
                     dW_kW=float(au2['dW']) * 1000, mismatch=list(map(str, au2['mismatch'])),
                     vV={b[0]: float(m2.val(b[5]['vV'])) for b in m2.blocks if b[0] in names})
    finally:
        plant.REGIME.clear()
        plant.REGIME.update(keep)
    print('regime cross-check', round(cross['J'], 3), round(cross['W'], 4), cross['ok'], flush=True)
    save('regime', dict(method=__doc__, kinds=keep, steps=hist, crosscheck=cross,
                        J_final=hist[-1]['J'], W_final=hist[-1]['W'], J_first=hist[0]['J'], W_first=hist[0]['W']))
    return keep
