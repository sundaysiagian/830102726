"""Equation-oriented steady-state model of the System 25 mixed fluid cascade (PR, LR, SR) in CasADi,
solved and optimised with IPOPT.

Structure and data are those of the site model (src/model.js, validated against Jensen & Skogestad
2006): four main exchanger sections PCHX1, PCHX2 (precooling, PR boiling at MP and LP), LCHX
(liquefaction SWHE), SCHX (subcooling SWHE); refrigerants leave every seawater cooler at Tsw;
pressure drops 0.5 bar (SW coolers, hot side per section) and 0.2 bar (cold side); isentropic
efficiency 0.9; superheat >= 10 K at every compressor suction.

Where the site model computes in sequence, this model writes every relation as an equation:
energy balance of each section, isenthalpic valves, dew points for the superheat, compressors,
the PR mixing point, and each exchanger discretised into N equal-duty intervals with
T_hot - T_cold >= dTmin at every node (the pinch constraint that replaces Jensen's UA model).

Decision variables: NG temperatures after PCHX1, PCHX2, LCHX (and the LNG temperature, bounded by
-155 C); high, middle and low pressures of each cycle; the composition of each refrigerant; the four
refrigerant flows. Each can be fixed (bounds equal) to optimise one cycle at a time.

Phase regime: every state block has a kind (V, L, 2P) taken from the site model at the current
point. After a solve, every state is checked with the site model's flash; if a state changed
regime it is relabelled and the problem re-solved from that point (solve() does this)."""
import numpy as np
import casadi as ca
from . import srk, site
from .eo import NLP, state, root_num, INF

K0 = 273.15
CYC = {'pr': ['Ph', 'Pm', 'Pl'], 'lr': ['Ph', 'Pl'], 'sr': ['Ph', 'Pm', 'Pl']}
# hot streams of each section (boundary k -> k+1), and the cold stream boiling there
SECTIONS = [('PCHX1', 0, ['ng', 'pr', 'lr', 'sr'], 'pr1'), ('PCHX2', 1, ['ng', 'pr2', 'lr', 'sr'], 'pr2'),
            ('LCHX', 2, ['ng', 'lr', 'sr'], 'lr'), ('SCHX', 3, ['ng', 'sr'], 'sr')]
LAST = {'pr': 2, 'lr': 3, 'sr': 4}          # boundary where each refrigerant leaves the hot side
COLD = {'pr1': ('pr', 1, 'Pm'), 'pr2': ('pr', 2, 'Pl'), 'lr': ('lr', 3, 'Pl'), 'sr': ('sr', 4, 'Pl')}


def point_from_site(params=None):
    """Primary variables of a site-model run: the starting point of the EO model."""
    r = site.run(params)
    p = r['p']
    pt = {'Tng': [t for t in r['ngT']], 'z': {k: r['z'][k] for k in ('pr', 'lr', 'sr')},
          'P': {'pr': {'Ph': r['PhPR'], 'Pm': p['pr']['Pm'], 'Pl': p['pr']['Pl']},
                'lr': {'Ph': p['lr']['Ph'], 'Pl': p['lr']['Pl']},
                'sr': {'Ph': p['sr']['Ph'], 'Pm': p['sr']['Pm'], 'Pl': p['sr']['Pl']}},
          'F': {'pr1': r['F']['pr1'], 'pr2': r['F']['pr2'], 'lr': r['F']['lr'], 'sr': r['F']['sr']},
          'Tout': {k: r['cold'][k]['Tout'] for k in COLD}}
    return pt, r


class MFC:
    def __init__(self, pt, base, N=16, dTmin=0.9, dTsup=10.0, free=None, kinds=None, sup_eq=False, box=None, near=0.0, allcomp=False, ua=None, hold=None):
        """pt: primary point (from point_from_site or a previous solution); base: a site run (fixed data).
        free: set of groups left free: 'Tng1'..'Tng4' (NG after PCHX1, PCHX2, LCHX, SCHX), 'P_pr', 'P_lr', 'P_sr', 'z_pr', 'z_lr', 'z_sr'
        (flows, temperatures inside the cycles and nodes are always free)."""
        self.pt, self.base, self.N, self.dTmin, self.dTsup = pt, base, N, dTmin, dTsup
        self.free = free if free is not None else {'Tng1', 'Tng2', 'Tng3', 'Tng4', 'P_pr', 'P_lr', 'P_sr', 'z_pr', 'z_lr', 'z_sr'}
        self.kinds = kinds or {}
        self.hold = hold or {}     # primary variables held at given values ('Tng1', 'pr.Ph', ...)
        self.ua = ua               # {section: UA limit, MW/K}: the plant's exchanger size (operation problem)
        self.allcomp = allcomp     # every component may enter every refrigerant (support check)
        self.near = near           # guard single-phase states this close (K) to a phase boundary
        self.box = box             # trust region around pt: {'T': K, 'P': bar, 'z': mole fraction}
        self.sup_eq = sup_eq        # superheat fixed at dTsup (reproduces the site model)
        self.dTlb = -INF if dTmin is None else dTmin
        self.blocks = []        # (name, z, T, P, kind, h) for the phase check
        self.guards = {}        # name -> (phase, validity gap) for guarded single-phase states
        p = base['p']
        self.p = p
        self.sw = p['Tsw'] + K0
        self.eta = p['eta']
        self.split = p.get('split',False)
        self.sections = SECTIONS if not self.split else [
            ('NGPC-MP',0,['ng'],'pr1'),('RPC-MP',0,['pr','lr','sr'],'pr1'),
            ('NGPC-LP',1,['ng'],'pr2'),('RPC-LP',1,['pr2','lr','sr'],'pr2')] + SECTIONS[2:]
        self.build()

    # ---------- helpers ----------
    def num(self, e):
        """Value of an expression at the initial point (for initialisation of dependent variables)."""
        v = ca.symvar(e) if isinstance(e,ca.SX) else []
        if not v: return float(e)
        known=dict(zip(self.nlp.xname,self.nlp.x0))
        f=ca.Function('f',[ca.vertcat(*v)],[e])
        return float(f([known[t.name()] for t in v]))

    def blk(self, name, z, T, P, Tn, Pn, zn, kind=None):
        """State block with kind from the site flash at the numeric point (Tn, Pn, zn)."""
        if name in self.kinds: kind = self.kinds[name]
        fl = site_cache(zn, Tn, Pn)
        guard = None
        if kind in ('L!', 'V!'):       # single phase with an explicit validity constraint (bubble / dew point)
            guard, kind = kind[0], kind[0]
        if kind is None:
            if fl['phase'] == '2P': kind = '2P'
            else:
                kind = fl['phase']
                if kind == 'V' and root_num(zn, Tn, Pn, 'V')[0] < 1 / 3: kind = 'L'
                # near a phase boundary (within +-self.near K): guard it from the start
                elif self.near and any(site_cache(zn, Tn + d, Pn)['phase'] == '2P' for d in (-self.near, self.near)):
                    kind = kind + '!'
        if kind in ('L!', 'V!'):
            guard, kind = kind[0], kind[0]
        if kind in ('V', 'L'):
            Zr, ur = root_num(zn, Tn, Pn, kind)
            init = {'u': ur, 'relax': abs(root_num(zn,Tn,Pn,'V')[0]-root_num(zn,Tn,Pn,'L')[0])<1e-9}
        elif kind == 'any':
            Kw = [srk.Pc[i] / Pn * np.exp(5.373 * (1 + srk.w[i]) * (1 - srk.Tc[i] / Tn)) for i in range(4)]
            if fl['phase'] == '2P': init = {'vV': fl['beta'], 'x': fl['x'], 'y': fl['y'], 'beta': 1.0}
            elif fl['phase'] == 'L':
                y0 = np.array([zn[i] * Kw[i] for i in range(4)]); y0 = (y0 / y0.sum()).tolist()
                init = {'vV': 0.0, 'x': list(zn), 'y': y0, 'beta': 1.05, 'sV': 0.05}
            else:
                x0 = np.array([zn[i] / Kw[i] for i in range(4)]); x0 = (x0 / x0.sum()).tolist()
                init = {'vV': 1.0, 'y': list(zn), 'x': x0, 'beta': 0.95, 'sL': 0.05}
            init['uL'] = root_num(init['x'], Tn, Pn, 'L')[1]; init['uV'] = root_num(init['y'], Tn, Pn, 'V')[1]
        else:
            if fl['phase'] == '2P': x0, y0, b0 = fl['x'], fl['y'], fl['beta']
            else: x0, y0, b0 = zn, zn, 0.5
            ZL0, uL0 = root_num(x0, Tn, Pn, 'L'); ZV0, uV0 = root_num(y0, Tn, Pn, 'V')
            init = {'vV': b0, 'x': x0, 'y': y0, 'uL': uL0, 'uV': uV0, 'relaxL': ZL0 > 1 / 3, 'relaxV': ZV0 < 1 / 3}
        st = state(self.nlp, name, z, T, P, kind, init)
        self.blocks.append((name, z, T, P, kind, st))
        if guard:
            Tsn = (site.bub if guard == 'L' else site.dew)([(zn, Pn)])[0]
            if Tsn is None or not np.isfinite(Tsn) or abs(Tsn - Tn) > 30:
                guard = None      # no saturation point nearby (near-critical): plain single-phase block
        if guard:
            nlp = self.nlp
            if guard == 'L':
                ys = site_bub_init(zn, Tsn, Pn)
                Ts = nlp.var(name + '.Tbub', Tsn, 60, 400)
                state(nlp, name + '.bub', z, Ts, P, 'bub', ys)
                gap = Ts - T
            else:
                Ts = nlp.var(name + '.Tdewg', Tsn, 60, 400)
                state(nlp, name + '.dewg', z, Ts, P, 'dew', site_dew_init(zn, Tsn, Pn))
                gap = T - Ts
            nlp.ineq(gap, 0, INF, name + '.valid')
            self.guards[name] = (guard, gap)
        return st

    # ---------- model ----------
    def build(self):
        pt, p, N = self.pt, self.p, self.N
        nlp = self.nlp = NLP()
        V = self.V = {}
        fr = self.free
        # NG temperatures at the five boundaries (feed fixed, LNG bounded)
        def dv(name,value):return nlp.var(name,float(value),float(value),float(value))
        self.cool=dv('TswOut',self.sw)
        self.feed_temp=dv('Tin',p['ng']['T']+K0)
        self.nshift=dv('N2shift',0.)
        Tng = [self.feed_temp]
        for k in (1, 2, 3, 4):
            v = pt['Tng'][k]
            lb, ub = (100, -155 + K0) if k == 4 else (120, 300)
            if self.box: lb, ub = max(lb, v - self.box['T']), min(ub, v + self.box['T'])
            if f'Tng{k}' in self.hold: v = lb = ub = self.hold[f'Tng{k}']
            V[f'Tng{k}'] = nlp.var(f'Tng{k}', v, *((v, v) if f'Tng{k}' not in fr else (lb, ub)))
            Tng.append(V[f'Tng{k}'])
        self.Tng = Tng
        Tngn = [pt['Tng'][0]] + [pt['Tng'][k] for k in (1, 2, 3, 4)]
        # pressures (bar)
        P = {}
        for c, names in CYC.items():
            P[c] = {}
            for n in names:
                v = pt['P'][c][n]
                if f'P_{c}' in fr:
                    lb, ub = (2.0, 60.0)
                    if self.box: lb, ub = max(lb, v - self.box['P']), min(ub, v + self.box['P'])
                else: lb = ub = v
                if f'{c}.{n}' in self.hold: v = lb = ub = self.hold[f'{c}.{n}']
                P[c][n] = V[f'{c}.{n}'] = nlp.var(f'{c}.{n}', v, lb, ub)
        for c in ('pr', 'sr'):
            nlp.ineq(P[c]['Ph'] - P[c]['Pm'], 1.0, INF, c + '.Ph>Pm'); nlp.ineq(P[c]['Pm'] - P[c]['Pl'], 1.0, INF, c + '.Pm>Pl')
        nlp.ineq(P['lr']['Ph'] - P['lr']['Pl'], 1.0, INF, 'lr.Ph>Pl')
        self.P = P
        # compositions
        z, zn = {}, {}
        for c in ('pr', 'lr', 'sr'):
            zn[c] = [float(v) for v in pt['z'][c]]
            if f'z_{c}' in fr:
                d = self.box['z'] if self.box else 1
                # components absent at the current point stay absent within a stage (support of each refrigerant
                # fixed; checked afterwards by adding a small amount, see run.py)
                if self.allcomp: zn[c] = [max(v, 1e-5) for v in zn[c]]; zn[c] = [v / sum(zn[c]) for v in zn[c]]
                z[c] = [nlp.var(f'{c}.z{i}', zn[c][i], max(1e-6, zn[c][i] - d), min(1, zn[c][i] + d)) if zn[c][i] > 0 else 0.0 for i in range(4)]
                nlp.eq(sum(z[c]) - 1, c + '.sumz')
            else: z[c] = zn[c]
        zn['ng']=p['ng']['z']
        z['ng']=[zn['ng'][0]+self.nshift,zn['ng'][1]-self.nshift,*zn['ng'][2:]]
        self.z, self.zn = z, zn
        # flows (mol/s)
        F = {k: nlp.var('F.' + k, pt['F'][k], 1.0, 40000) for k in ('pr1', 'pr2', 'lr', 'sr')}
        self.feed = nlp.var('feed',p['ng']['F'],p['ng']['F'],p['ng']['F'])
        Fh = {'ng': self.feed, 'pr': F['pr1'] + F['pr2'], 'pr2': F['pr2'], 'lr': F['lr'], 'sr': F['sr']}
        self.F = F
        dPsw, dPhot, dPcold = p['dPsw'], p['dPhot'], p['dPcold']
        Pn = {c: {n: pt['P'][c][n] for n in CYC[c]} for c in CYC}

        # hot-side pressures (Pa) and states at the boundaries
        def hotP(key, k, num=False):
            if key == 'ng': return (p['ng']['P'] - dPhot * k) * 1e5
            c = 'pr' if key in ('pr', 'pr2') else key
            Ph = Pn[c]['Ph'] if num else P[c]['Ph']
            return (Ph - dPsw - dPhot * k) * 1e5
        self.hotP = hotP
        H = {}
        for key, last in (('ng', 4), ('pr', 2), ('lr', 3), ('sr', 4)):
            for k in range(last + 1):
                T = Tng[k]; Tn = Tngn[k]
                if k == 0 and key != 'ng': T,Tn = self.cool,self.sw
                if key == 'ng' and k == 0: Tn = Tngn[0]
                H[(key, k)] = self.blk(f'{key}.b{k}', z[key], T, hotP(key, k), Tn, hotP(key, k, True), zn[key])
        H.update({('pr2', k): H[('pr', k)] for k in range(3)})
        self.H = H

        # cold sides: valve (isenthalpic) to Pv, boil to Tout at Pc, superheat >= dTsup above the dew point at Pc
        self.cold = {}
        run = self.base
        for ck, (c, kout, lev) in COLD.items():
            Pc = P[c][lev] * 1e5; Pcn = Pn[c][lev] * 1e5
            Pv = Pc + dPcold * 1e5; Pvn = Pcn + dPcold * 1e5
            hin = H[(c, kout)]['h']
            hin_n = self.num(hin)
            fv = site.ph([(zn[c], Pvn, hin_n)])[0]
            Tv = nlp.var(ck + '.Tv', fv['T'], 60, 350)
            sv = self.blk(ck + '.valve', z[c], Tv, Pv, fv['T'], Pvn, zn[c])
            nlp.eq((sv['h'] - hin) / 1e3, ck + '.valve')
            Tdn = site.dew([(zn[c], Pcn)])[0]
            Td = nlp.var(ck + '.Tdew', Tdn, 60, 350)
            fd = site_dew_init(zn[c], Tdn, Pcn)
            sd = state(nlp, ck + '.dew', z[c], Td, Pc, 'dew', fd)
            Tout = nlp.var(ck + '.Tout', pt['Tout'][ck], 60, 350)
            shmin=p.get('shmin',{}).get(ck,self.dTsup)
            nlp.ineq(Tout - Td, shmin, shmin if self.sup_eq else INF, ck + '.superheat')
            so = self.blk(ck + '.out', z[c], Tout, Pc, pt['Tout'][ck], Pcn, zn[c], kind='V')
            self.cold[ck] = {'Tv': Tv, 'Pv': Pv, 'sv': sv, 'Tdew': Td, 'Tout': Tout, 'so': so, 'Pc': Pc, 'z': z[c], 'zn': zn[c], 'Pvn': Pvn, 'Pcn': Pcn, 'Tvn': fv['T']}

        # exchanger sections: energy balance + N equal-duty intervals with dTmin at every node
        self.sec = {}
        branches={}
        for sid, k, hots, ck in self.sections:
            cs = self.cold[ck]
            Tlo, Thi = Tng[k + 1], (self.cool if k==0 and 'ng' not in hots else Tng[k])
            Qh = sum(Fh[s] * (H[(s, k)]['h'] - H[(s, k + 1)]['h']) for s in hots)
            dhcold=cs['so']['h']-cs['sv']['h']
            fcold=F[ck]
            if self.split and k<2:
                if sid.startswith('NG'):
                    branches[ck]=nlp.var('F.'+sid,self.num(Qh/dhcold),.01,40000)
                    fcold=branches[ck]
                else:
                    fcold=F[ck]-branches[ck]
                    nlp.ineq(fcold,0.01,INF,sid+'.flow')
            Qc=fcold*dhcold
            Qn = self.num(Qh)
            Q = nlp.var(sid + '.Q', Qn / 1e6, 0, 500)    # MW
            nlp.eq(Qh / 1e6 - Q, sid + '.Qhot'); nlp.eq(Qc / 1e6 - Q, sid + '.Qcold')
            nlp.ineq(Tlo - cs['Tv'], self.dTlb, INF, sid + '.dT0'); nlp.ineq(Thi - cs['Tout'], self.dTlb, INF, sid + '.dTN')
            self.initflow=self.num(fcold)
            nodes = self.node_init(sid, k, hots, ck, Fh, Tngn, Pn, Qn)
            rec = []
            Thp, Tcp = Tlo, cs['Tv']
            for j in range(1, N):
                Thn, Tcn = nodes[j]
                Th = nlp.var(f'{sid}.Th{j}', Thn, 60, 350); Tc = nlp.var(f'{sid}.Tc{j}', Tcn, 60, 350)
                nlp.ineq(Th - Thp, 0, INF, f'{sid}.ordh{j}'); nlp.ineq(Tc - Tcp, 0, INF, f'{sid}.ordc{j}')
                Thp, Tcp = Th, Tc
                fh = (Th - Tlo) / (Thi - Tlo)
                hsum = 0
                for s in hots:
                    Pa, Pb = hotP(s, k + 1), hotP(s, k)
                    Pan, Pbn = hotP(s, k + 1, True), hotP(s, k, True)
                    fhn = (Thn - Tngn[k + 1]) / (Tngn[k] - Tngn[k + 1])
                    st = self.blk(f'{sid}.{s}{j}', z[s if s != 'pr2' else 'pr'], Th, Pa + (Pb - Pa) * ((Th-Tlo)/(self.cool-Tlo) if k==0 and s!='ng' else fh), Thn, Pan + (Pbn - Pan) * fhn, zn[s if s != 'pr2' else 'pr'])
                    hsum = hsum + Fh[s] * (st['h'] - H[(s, k + 1)]['h'])
                fc = (Tc - cs['Tv']) / (cs['Tout'] - cs['Tv'])
                fcn = (Tcn - cs['Tvn']) / (pt['Tout'][ck] - cs['Tvn'])
                sc = self.blk(f'{sid}.c{j}', cs['z'], Tc, cs['Pv'] + (cs['Pc'] - cs['Pv']) * fc, Tcn, cs['Pvn'] + (cs['Pcn'] - cs['Pvn']) * fcn, cs['zn'])
                nlp.eq(hsum / 1e6 - Q * j / N, f'{sid}.nh{j}')
                nlp.eq(fcold * (sc['h'] - cs['sv']['h']) / 1e6 - Q * j / N, f'{sid}.nc{j}')
                nlp.ineq(Th - Tc, self.dTlb, INF, f'{sid}.dT{j}')
                rec.append((Th, Tc))
            nlp.ineq(Thi - Thp, 0, INF, f'{sid}.ordhN'); nlp.ineq(cs['Tout'] - Tcp, 0, INF, f'{sid}.ordcN')
            # UA needed: sum over intervals of dQ / LMTD (Chen's smooth approximation of the LMTD)
            if k==0 and 'ng' not in hots:
                Thi=self.cool
            dTs = [Tlo - cs['Tv']] + [a - b for a, b in rec] + [Thi - cs['Tout']]
            pos = lambda a: 0.5 * (a + ca.sqrt(a * a + 1e-4))      # smooth max(a, 0): defined during iterations
            lm = lambda a, b: (pos(a) * pos(b) * (pos(a) + pos(b)) / 2) ** (1 / 3)
            UA = sum((Q / N) / lm(dTs[j], dTs[j + 1]) for j in range(N))
            if self.ua and sid in self.ua: nlp.ineq(UA - self.ua[sid], -INF, 0, sid + '.UA')
            self.sec[sid] = {'Q': Q, 'nodes': rec, 'Tlo': Tlo, 'Thi': Thi, 'cold': ck, 'UA': UA, 'flow':fcold}

        # compressors: isentropic outlet at P2, actual outlet from the efficiency
        W = {}
        def comp(name, zc, zcn, s1, T1n, P1, P1n, P2, P2n, Fl):
            c = site.compress([(zcn, T1n, P1n, P2n, self.eta)])[0]
            T2s = nlp.var(name + '.T2s', c['T2s'], 100, 650); T2 = nlp.var(name + '.T2', c['T2'], 100, 650)
            s2s = self.blk(name + '.is', zc, T2s, P2, c['T2s'], P2n, zcn, kind='V')
            nlp.eq(s2s['s'] - s1['s'], name + '.isentropic')
            s2 = self.blk(name + '.out', zc, T2, P2, c['T2'], P2n, zcn, kind='V')
            nlp.eq((s2['h'] - s1['h'] - (s2s['h'] - s1['h']) / self.eta) / 1e3, name + '.eta')
            W[name] = Fl * (s2['h'] - s1['h'])
            return s2, c
        cpr2, cpr2n = self.cold['pr2'], pt['Tout']['pr2']
        o1, c1 = comp('PR1', z['pr'], zn['pr'], cpr2['so'], cpr2n, cpr2['Pc'], cpr2['Pcn'], P['pr']['Pm'] * 1e5, Pn['pr']['Pm'] * 1e5, F['pr2'])
        # PR mixing at Pm: LP compressor outlet + MP vapour
        hmixn = (pt['F']['pr2'] * (c1['h1'] + c1['w']) + pt['F']['pr1'] * self.num(self.cold['pr1']['so']['h'])) / (pt['F']['pr1'] + pt['F']['pr2'])
        fm = site.ph([(zn['pr'], Pn['pr']['Pm'] * 1e5, hmixn)])[0]
        Tm = nlp.var('PR.Tmix', fm['T'], 150, 450)
        sm = self.blk('PR.mix', z['pr'], Tm, P['pr']['Pm'] * 1e5, fm['T'], Pn['pr']['Pm'] * 1e5, zn['pr'], kind='V')
        nlp.eq(((F['pr1'] + F['pr2']) * sm['h'] - F['pr2'] * o1['h'] - F['pr1'] * self.cold['pr1']['so']['h']) / 1e6, 'PR.mixbal')
        comp('PR2', z['pr'], zn['pr'], sm, fm['T'], P['pr']['Pm'] * 1e5, Pn['pr']['Pm'] * 1e5, P['pr']['Ph'] * 1e5, Pn['pr']['Ph'] * 1e5, F['pr1'] + F['pr2'])
        clr = self.cold['lr']
        comp('LR', z['lr'], zn['lr'], clr['so'], pt['Tout']['lr'], clr['Pc'], clr['Pcn'], P['lr']['Ph'] * 1e5, Pn['lr']['Ph'] * 1e5, F['lr'])
        csr = self.cold['sr']
        comp('SR1', z['sr'], zn['sr'], csr['so'], pt['Tout']['sr'], csr['Pc'], csr['Pcn'], P['sr']['Pm'] * 1e5, Pn['sr']['Pm'] * 1e5, F['sr'])
        Pic = (P['sr']['Pm'] - dPsw) * 1e5; Picn = (Pn['sr']['Pm'] - dPsw) * 1e5
        sic = self.blk('SR.ic', z['sr'], self.cool, Pic, self.sw, Picn, zn['sr'], kind='V')
        comp('SR2', z['sr'], zn['sr'], sic, self.sw, Pic, Picn, P['sr']['Ph'] * 1e5, Pn['sr']['Ph'] * 1e5, F['sr'])
        self.W = W
        self.Wtot = sum(W.values()) / 1e6     # MW
        nlp.f = self.Wtot

    def node_init(self, sid, k, hots, ck, Fh, Tngn, Pn, Qn):
        """Node temperatures at the initial point: invert the hot and cold composite curves (site model)."""
        p, N, cs = self.p, self.N, self.cold[ck]
        G = 60
        Tlo, Thi = Tngn[k + 1], (self.sw if k==0 and 'ng' not in hots else Tngn[k])
        Tg = np.linspace(Tlo, Thi, G)
        Hh = np.zeros(G)
        Fn = {'ng': p['ng']['F'], 'pr': self.pt['F']['pr1'] + self.pt['F']['pr2'], 'pr2': self.pt['F']['pr2'], 'lr': self.pt['F']['lr'], 'sr': self.pt['F']['sr']}
        for s in hots:
            zs = self.zn[s if s != 'pr2' else 'pr']
            Pa, Pb = self.hotP(s, k + 1, True), self.hotP(s, k, True)
            r = site.flash([(zs, T, Pa + (Pb - Pa) * (T - Tlo) / (Thi - Tlo)) for T in Tg])
            Hh += Fn[s] * (np.array([q['H'] for q in r]) - r[0]['H'])
        Tout = self.pt['Tout'][ck]; Tv = cs['Tvn']
        Tc = np.linspace(Tv, Tout, G)
        r = site.flash([(cs['zn'], T, cs['Pvn'] + (cs['Pcn'] - cs['Pvn']) * (T - Tv) / (Tout - Tv)) for T in Tc])
        hv = site.ph([(cs['zn'], cs['Pvn'], self.num(cs['sv']['h']))])[0]['H']
        Hc = self.initflow * (np.array([q['H'] for q in r]) - hv); Hc[0] = 0
        Hh = np.maximum.accumulate(Hh); Hc = np.maximum.accumulate(Hc)
        # refine by bisection on the exact composite curves, so each node's phase label is the true one
        q = np.array([Qn * j / N for j in range(1, N)])
        def bisect(Hfun, lo, hi, t0):
            a = np.maximum(lo, t0 - 2.0); b = np.minimum(hi, t0 + 2.0)
            fa = Hfun(a) - q; fb = Hfun(b) - q
            a = np.where(fa > 0, lo, a); b = np.where(fb < 0, hi, b)
            for _ in range(22):
                mid = 0.5 * (a + b); fm = Hfun(mid) - q
                a = np.where(fm < 0, mid, a); b = np.where(fm >= 0, mid, b)
            return 0.5 * (a + b)
        def Hhot(Ts):
            tot = np.zeros(len(Ts))
            for s in hots:
                zs = self.zn[s if s != 'pr2' else 'pr']
                Pa, Pb = self.hotP(s, k + 1, True), self.hotP(s, k, True)
                h0 = site_cache(zs, Tlo, Pa)['H']
                r = site.flash([(zs, T, Pa + (Pb - Pa) * (T - Tlo) / (Thi - Tlo)) for T in Ts])
                tot += Fn[s] * (np.array([x['H'] for x in r]) - h0)
            return tot
        def Hcold(Ts):
            r = site.flash([(cs['zn'], T, cs['Pvn'] + (cs['Pcn'] - cs['Pvn']) * (T - Tv) / (Tout - Tv)) for T in Ts])
            return self.initflow * (np.array([x['H'] for x in r]) - hv)
        th0 = np.interp(q, Hh, Tg); tc0 = np.interp(q, Hc, Tc)
        th = bisect(Hhot, Tlo, Thi, th0); tc = bisect(Hcold, Tv, Tout, tc0)
        out = {j: (float(th[j - 1]), float(tc[j - 1])) for j in range(1, N)}
        return out

    # ---------- solve and check ----------
    def solve(self, opts=None):
        o = {'ipopt.max_iter': 3000, 'ipopt.print_level': 0}
        o.update(opts or {})
        st = self.nlp.solve(o)
        return st

    def max_violation(self):
        g = ca.Function('g', [ca.vertcat(*self.nlp.x)], [ca.vertcat(*self.nlp.g)])(self.nlp.sol)
        g = np.array(g).ravel()
        return float(np.max(np.maximum(np.array(self.nlp.lbg) - g, 0) + np.maximum(g - np.array(self.nlp.ubg), 0)))

    def infeas_at_init(self):
        g = ca.Function('g', [ca.vertcat(*self.nlp.x)], [ca.vertcat(*self.nlp.g)])(self.nlp.x0)
        g = np.array(g).ravel(); lb = np.array(self.nlp.lbg); ub = np.array(self.nlp.ubg)
        v = np.maximum(lb - g, 0) + np.maximum(g - ub, 0)
        i = int(np.argmax(v))
        return float(v[i]), self.nlp.gname[i]

    def val(self, e):
        if isinstance(e, (int, float)): return float(e)
        if isinstance(e,ca.SX) and e.is_symbolic():return float(self.nlp.sol[self.nlp.xname.index(e.name())])
        return float(self.nlp.value(e)[0])

    def solution_point(self):
        v = self.val
        pt = {'Tng': [v(t) for t in self.Tng],
              'z': {c: [v(x) for x in self.z[c]] for c in ('pr', 'lr', 'sr')},  # absent components stay exactly 0
              'P': {c: {n: v(self.P[c][n]) for n in CYC[c]} for c in CYC},
              'F': {k: v(f) for k, f in self.F.items()},
              'Tout': {k: v(self.cold[k]['Tout']) for k in COLD}}
        return pt

    def phase_check(self):
        """Compare every state block with the site flash at the solution. Returns list of (name, kind, site phase, beta)."""
        pts, meta = [], []
        for name, z, T, P, kind, st in self.blocks:
            zv = [self.val(x) for x in z]; Tv = self.val(T); Pv = self.val(P)
            pts.append((zv, Tv, Pv)); meta.append((name, kind, st))
        res = site.flash(pts)
        bad = []
        for (name, kind, st), r, (zv, Tv, Pv) in zip(meta, res, pts):
            ph = r['phase']
            if kind == 'L' and ph == 'V' and root_num(zv, Tv, Pv, 'V')[0] < 1 / 3: ph = 'L'
            ok = (ph == kind) or (kind in ('V', 'L') and ph in ('V', 'L') and abs(self.val(st['h']) - r['H']) < 1.0)
            if kind == 'any':
                vv = self.val(st['vV']); vs = r['beta']
                ok = abs(vv - vs) < 1e-3 and abs(self.val(st['h']) - r['H']) < 1.0
            elif kind == '2P':
                vv = self.val(st['vV'])
                ok = ph == '2P' or (ph == 'L' and vv < 1e-5) or (ph == 'V' and vv > 1 - 1e-5)
            elif ph == '2P':      # single-phase block on a saturation boundary
                ok = abs(self.val(st['h']) - r['H']) < 1.0
            if not ok: bad.append((name, kind, ph, r['beta'], Tv, Pv / 1e5))
        return bad

    def next_kinds(self, kinds):
        """Regime switches for the next step: a guarded state on its boundary becomes two-phase, a
        two-phase state at vV = 0 or 1 becomes guarded single phase; other guarded states stay guarded."""
        new = {}
        for name, (ph, gap) in self.guards.items():
            new[name] = '2P' if self.val(gap) < 1e-3 else ph + '!'
        for name, z, T, P, kind, st in self.blocks:
            if kind == '2P' and name in kinds:
                vv = self.val(st['vV'])
                new[name] = 'L!' if vv < 1e-6 else 'V!' if vv > 1 - 1e-6 else '2P'
        return new

    def report(self):
        v = self.val
        out = {'W_MW': v(self.Wtot), 'W': {k: v(w) / 1e6 for k, w in self.W.items()},
               'dTmin': {sid: min([v(self.Tng[k + 1]) - v(self.cold[ck]['Tv']), v(self.sec[sid]['Thi']) - v(self.cold[ck]['Tout'])] + [v(a) - v(b) for a, b in self.sec[sid]['nodes']])
                         for sid, k, _, ck in self.sections},
               'superheat': {k: v(c['Tout']) - v(c['Tdew']) for k, c in self.cold.items()},
               'UA': {sid: v(x['UA']) for sid, x in self.sec.items()}, 'Q': {sid: v(x['Q']) for sid, x in self.sec.items()},
               'status': self.nlp.status}
        out.update(self.solution_point())
        return out


_cache = {}
def site_cache(z, T, P):
    key = (tuple(round(float(x), 12) for x in z), round(float(T), 9), round(float(P), 6))
    if key not in _cache: _cache[key] = site.flash([(z, T, P)])[0]
    return _cache[key]


def _sat_init(x, y, T, P, d):
    ZL, uL = root_num(x, T, P, 'L'); ZV, uV = root_num(y, T, P, 'V')
    d.update({'uL': uL, 'uV': uV, 'relaxL': ZL > 1 / 3, 'relaxV': ZV < 1 / 3})
    return d


def site_dew_init(z, Td, P):
    """Incipient liquid at the dew point: the liquid of a flash just below the dew temperature."""
    for dT in (0.05, 0.2, 1.0, 3.0):
        f = site.flash([(z, Td - dT, P)])[0]
        if f['phase'] == '2P':
            x = f['x']
            return _sat_init(x, z, Td, P, {'x': x})
    return {'x': z, 'uL': 0.01, 'uV': 0.8}


def solve_stage(pt, base, free, N=16, dTmin=0.9, dTsup=10.0, log=print, box0=None, max_iter=60, tolW=2e-4, near=0.0, allcomp=False, ua=None, hold=None, max_fail=99):
    """Trust-region continuation. Each step optimises inside a box around the current point. Phase
    kinds come from the site model at the current point; a state that crossed a phase boundary in a
    rejected step gets a validity constraint (T <= bubble point for liquid, T >= dew point for vapour),
    so the next try stops on the boundary; on the boundary the state switches regime for the next step.
    A step is accepted only if every state agrees with the site flash. Stops when W changes by less than
    tolW (MW) inside a box that does not bind, or three accepted steps in a row change W by less than tolW."""
    box = dict(box0 or {'T': 4.0, 'P': 1.0, 'z': 0.02})
    Wc = None; hist = []; m = None; small = 0; kinds = {}; nfail = 0
    for it in range(max_iter):
        mi = MFC(pt, base, N=N, dTmin=dTmin, dTsup=dTsup, free=free, box=box, kinds=dict(kinds), near=near, allcomp=allcomp, ua=ua, hold=hold)
        st = mi.solve()
        for _ in range(2):   # restoration sometimes ends on a feasible point but reports failure: restart from it
            if st in ('Solve_Succeeded', 'Solved_To_Acceptable_Level') or not np.all(np.isfinite(mi.nlp.sol)) or mi.max_violation() > 1e-6: break
            mi.nlp.x0 = list(mi.nlp.sol); st = mi.solve()
        okst = st in ('Solve_Succeeded', 'Solved_To_Acceptable_Level')
        bad = mi.phase_check() if okst else ['not solved']
        if okst and not bad:
            W = mi.val(mi.Wtot)
            npt = mi.solution_point()
            binding = box_binding(pt, npt, free, box)
            dW = (Wc - W) if Wc is not None else None
            kinds = mi.next_kinds(kinds)
            sw = {k: v for k, v in kinds.items() if v == '2P' or k in mi.guards}
            hist.append({'it': it, 'W': W, 'box': dict(box), 'binding': binding, 'regimes': sw})
            log(f'  it {it}: W = {W:.4f} MW, box {box}, binding {binding}, regimes {sw}')
            m, pt = mi, npt
            small = small + 1 if (dW is not None and abs(dW) < tolW) else 0
            if Wc is not None and abs(dW) < tolW and not binding: return m, st, [], hist
            if small >= 3: return m, 'converged_on_boundary', [], hist
            Wc = W
            if binding: box = {k: min(v * 1.5, b0) for (k, v), b0 in zip(box.items(), (8.0, 2.0, 0.04))}
        else:
            if not okst:
                inf = mi.infeas_at_init()
                log(f'    not solved; largest violation at the start point: {inf[0]:.3g} in {inf[1]}')
                globals()['LAST_FAIL'] = (pt, dict(kinds), dict(box))
            new = [b for b in bad if isinstance(b, tuple) and b[1] in ('L', 'V') and kinds.get(b[0]) not in ('L!', 'V!')]
            if new:
                for b in new: kinds[b[0]] = b[1] + '!'
                log(f'  it {it}: {st}, {len(bad)} states crossed a phase boundary {[b[0] for b in new]}; guarded, retry')
                continue
            nfail += 1
            if nfail >= max_fail: break
            log(f'  it {it}: {st}, {len(bad)} states left their phase {bad[:3]}; box halved')
            box = {k: v / 2 for k, v in box.items()}
            if box['T'] < 0.02: break
    if m is None: m = mi
    return m, 'stopped', [], hist


def box_binding(pt, npt, free, box, tol=1e-3):
    """Free primary variables that ended on the trust-region boundary."""
    out = []
    for k in (1, 2, 3, 4):
        if f'Tng{k}' in free and abs(abs(npt['Tng'][k] - pt['Tng'][k]) - box['T']) < tol and not (k == 4 and npt['Tng'][4] >= -155 + K0 - 1e-6):
            out.append(f'Tng{k}')
    for c in CYC:
        if f'P_{c}' in free:
            for n in CYC[c]:
                if abs(abs(npt['P'][c][n] - pt['P'][c][n]) - box['P']) < tol * box['P'] and npt['P'][c][n] > 2.0 + 1e-6 and npt['P'][c][n] < 60 - 1e-6: out.append(f'{c}.{n}')
        if f'z_{c}' in free:
            for i in range(4):
                if pt['z'][c][i] == 0: continue
                if abs(abs(npt['z'][c][i] - pt['z'][c][i]) - box['z']) < tol * box['z'] and npt['z'][c][i] > 1e-6: out.append(f'{c}.z{i}')
    return out


def site_bub_init(z, Tb, P):
    """Incipient vapour at the bubble point: the vapour of a flash just above the bubble temperature."""
    for dT in (0.05, 0.2, 1.0, 3.0):
        f = site.flash([(z, Tb + dT, P)])[0]
        if f['phase'] == '2P':
            y = f['y']
            return _sat_init(z, y, Tb, P, {'y': y})
    return {'y': z, 'uL': 0.01, 'uV': 0.8}

