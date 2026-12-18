"""Unit-specific text of the README pages of equipment 25-31 (built from results/steps.json)."""
K0 = 273.15
SRC_V10 = 'v10 mode I (corrected base) via equipment/00-plant-map/stream_map.json'
SRC_COMP = {'pr': 'Jensen (2003) Table E.1 p. 54, 65/35 wt % converted to mol % (CONTEXT §9); held fixed in v10',
            'lr': 'Jensen (2003) Table E.1 p. 54, 90/5/5 wt % converted to mol % (CONTEXT §9); held fixed in v10',
            'sr': 'Jensen (2003) §3.1 p. 10, 50/40/10 wt % converted to mol % (CONTEXT §9); Havtil (2024) p. 9 gives 53/35/11 % without a basis'}
HAV = 'Havtil (2024), investigation report 2023/809, §4.1 p. 10 (context/papers/hammerfest-plant-sources.md)'
JEN = 'Jensen (2003) §3.1 p. 10: "Trykkavspenningen ... skjer delvis i turbin og over en ventil"'
SIMC = 'Skogestad (2003), J. Process Control 13, 291–309'
SOC_NOISE = ('benchmark noise as in Verheyleweghen & Jäschke: flow 1 %, temperature 1 K, low-side pressure 0.2 bar, '
             'high-side pressure 1 bar; a flow ratio carries √2 % (two flow transmitters); no candidate here is a low-side pressure')
CASE5 = ('nominal', 'Tsw9', 'Tsw15', 'feed-10', 'feed+10')


def f(x, n=2):
    if x is None: return '—'
    try: return f'{x:,.{n}f}'
    except (TypeError, ValueError): return str(x)


def soc_best(s):
    rows = [r for r in s['soc']['rows'] if r['worst'] is not None]
    full = sorted([r for r in rows if r['n_valid'] == r['n']], key=lambda r: r['worst'])
    return full, rows


def soc_sentence(s, flow_cv, ratio_cv):
    full, rows = soc_best(s)
    if not rows: return 'The ranking of CVs for this unit waits for the SOC test.'
    by = {r['cv']: r for r in rows}
    out = []
    if full:
        out.append('Ranked by worst loss over candidates that are valid in every point: ' + '; '.join(
            f"**{r['cv']}** {f(r['worst'])} USD/h (no noise {f(r['worst_nonoise'])})" for r in full) + '.')
    part = [r for r in rows if r['n_valid'] < r['n']]
    if part:
        out.append('Candidates with points that are not valid (the hold is infeasible there, or IPOPT found no verified optimum): '
                   + ', '.join(f"{r['cv']} ({r['n_valid']}/{r['n']})" for r in part) + '.')
    if flow_cv in by and ratio_cv in by:
        a, b = by[flow_cv], by[ratio_cv]
        out.append(f"Held as a flow the unit cannot follow a ±10 % feed change (feed −10 % {f(a['per_case']['feed-10'], 1)}, feed +10 % "
                   f"{f(a['per_case']['feed+10'], 1)} USD/h); held as a ratio to the feed the worst loss is {f(b['worst'])} USD/h.")
    mn = [r['min_loss'] for r in rows if r['min_loss'] is not None]
    if mn and min(mn) < -0.05:
        out.append(f"The smallest loss in the table is {f(min(mn), 3)} USD/h: a point held at the setpoint found a lower J than the "
                   f"case optimum; that case optimum is a poorer local solution and its loss values are lower bounds.")
    return ' '.join(out)


def common_rows(s, cyc):
    a = s['s123']; i = a['inlet']; o = a['outlet']
    r = [['Inlet ' + i['id'] + ': T, P, F', f"{f(i['T'])} °C, {f(i['P'], 3)} bar a, {f(i['F'], 1)} mol/s", 'Partial', SRC_V10],
         ['Composition N2/C1/C2/C3', ' / '.join(f'{v:.4f}' for v in i['z']), 'Partial', SRC_COMP[cyc]],
         ['Outlet ' + o['id'] + ': T, P, vapour fraction', f"{f(o['T'])} °C, {f(o['P'], 3)} bar a, {f(o['vf'], 4)}", 'Partial', 'v10 mode I; outlet pressure = evaporator pressure + 0.2 bar'],
         ['Subcooling at the inlet', f"{f(a['liquid']['subcool'])} K", 'Partial', 'this unit, PR bubble point at the inlet pressure'],
         ['Equation of state', 'Peng–Robinson', 'Confirmed', 'supervisor choice 28 Nov (CONTEXT §8); v10 choose("PR")'],
         ['Cold-side pressure drop (valve outlet to evaporator)', '0.2 bar', 'Partial', 'Jensen & Skogestad (2006) p. 1570, J&S basis'],
         ['Superheat limit downstream', '≥ 10 K', 'Partial', 'Jensen & Skogestad (2006), v10 dTsup; active in mode I'],
         ['Seawater disturbance', '3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C)', 'Partial', 'thinkstep (2020) p. 51, PLAN §0; 6 K cooler approach [ASUMSI]'],
         ['Feed disturbance', '±5 / ±10 %', 'Not yet', '[ASUMSI] operating range'],
         ['Electricity cost CE', f"{f(s['CE'])} USD/h per MW shaft", 'Partial', 'plant.costs: fuel 9 USD/MMBtu, CO₂ 86.69 EUR/t, η_GT 0.42, η_motor 0.97']]
    return r


def valve_rows(s):
    a = s['s123']; z = a['sizing']; b = s['s48']
    r = [['Characteristic', 'equal percentage, R = 50', 'Not yet', '[ASUMSI] no vendor data public'],
         ['Opening at the mode I flow', '60 %', 'Not yet', '[ASUMSI] sizing choice'],
         ['Kv (Cv)', f"{f(z['Kv'], 1)} m³/h ({f(z['Cv'], 1)} US gpm)", 'Not yet', 'sized here from the two rows above'],
         ['FL, FF', f"0.90, {f(z['FF'], 3)}", 'Not yet', '[ASUMSI] FL of a globe valve; FF from the IEC 60534-2-1 form with Kay pseudo-critical pressure'],
         ['Choked ΔP / actual ΔP', f"{f(z['dP_choked'], 2)} / {f(z['dP'], 2)} bar", 'Partial', 'this unit'],
         ['Opening range over the disturbance cases',
          f"{f(min(c['x'] for c in b['cases'].values() if 'x' in c) * 100, 1)}–{f(max(c['x'] for c in b['cases'].values() if 'x' in c) * 100, 1)} %",
          'Partial', 'this unit, step 4'],
         ['Opening limits', '10–90 %', 'Not yet', '[ASUMSI] usual control range']]
    pc = s.get('price')
    if pc:
        fl = pc['fit']['both']
        r.append(['Price curvature of the unit flow', f"{fl['a']:.3e} USD/h per (mol/s)²", 'Partial', 'this unit, step 7 (v10 re-optimised)'])
        r.append(['Unit optimum F* (IPOPT) vs plant x*', f"{f(s['opt']['ipopt']['F'], 2)} vs {f(pc['x0'], 2)} mol/s", 'Partial', 'this unit, steps 10–11'])
    return r


def soc_rows(s):
    full, rows = soc_best(s)
    if not full: return []
    r = full[0]
    return [['Best single CV of the unit (worst loss with noise)', f"{r['cv']}: {f(r['worst'])} USD/h", 'Partial', 'this unit, step 12 (v10 re-optimised, 5 cases × 3 noise points)']]


def wide_txt(s):
    w = s.get('wide')
    if not w: return ''
    v = [p for p in w if p['valid']]
    lo, hi = min(p['f'] for p in v), max(p['f'] for p in v)
    inv = [p for p in w if not p['valid']]
    t = (f"Wide sweep (the flow held at x*(1 ± 2 … 35 %), outward from the optimum with warm starts): valid from {f(lo * 100, 0)} % to "
         f"{f(hi * 100, 0)} %")
    if inv: t += '; ' + ', '.join(f"{f(p['f'] * 100, 0)} % ({p.get('status') or 'no verified optimum'})" for p in inv) + ' not valid (end of the feasible range found)'
    return t + '.'


# ---------------------------------------------------------------------------------------------------- per unit
def lv(u, s):
    mp = u in ('lv1', 'lv3'); ng = u in ('lv1', 'lv2')
    lev = 'MP' if mp else 'LP'; core = 'NG precooler core (pc-ng, section NGPC-' + lev + ')' if ng else 'refrigerant precooler core (pc-ref, section RPC-' + lev + ')'
    drum = {'lv1': 'td1', 'lv2': 'td2', 'lv3': 'td3', 'lv4': 'td4'}[u]
    other = {'lv1': 'lv3', 'lv3': 'lv1', 'lv2': 'lv4', 'lv4': 'lv2'}[u]
    v10v = 'pr1' if mp else 'pr2'
    a = s['s123']; b = s['s48']; pc = s.get('price'); o = s.get('opt')
    Fv = a['F']; Ftot = (s['s123']['F'] if False else None)
    dutyshare = None
    pt = s.get('_pt')
    sh = s['superheat_loop']
    full, rows = soc_best(s)
    intro = (f"Level-control valve of the thermosiphon drum {drum} of the {core}. It lets the PR liquid down from the condenser pressure "
             f"(after the liquid subcooling in pc-ref) to the {lev} evaporation pressure, so it is also a JT valve: part of the liquid flashes "
             f"and the two-phase PR enters {drum}, whose liquid boils in the core and leaves as {lev} vapour to the PR compressor "
             f"({'pr-k2 side inlet via pr-sd-mp' if mp else 'pr-k1 via pr-sd-lp'}). v10 has one valve per PR level (valve `{v10v}`, "
             f"flow F.{v10v}); the flow is split between the NG core and the refrigerant core by duty: the branch variable "
             f"F.NGPC-{lev} = Q(NGPC-{lev}) / Δh_cold, and both cores have the same cold-side states (same valve outlet, same superheated "
             f"exit), so the flow ratio equals the duty ratio. This unit carries "
             + ('F.NGPC-' + lev if ng else f'F.{v10v} − F.NGPC-{lev}') + f"; its twin at the same pressure level is {other}.")
    share = s.get('share')
    summary = (f"{f(Fv, 1)} mol/s of PR liquid, subcooled by {f(a['liquid']['subcool'], 1)} K, let down from {f(a['P1'], 3)} to "
               f"{f(a['P2'], 3)} bar a: {f(a['valve_out']['T'] - K0)} °C, vapour fraction {f(a['valve_out']['beta'], 4)}, choked "
               f"(flashing) flow. Sized at 60 % opening (Kv {f(a['sizing']['Kv'], 0)} m³/h), the valve stays at "
               f"{f(min(c['x'] for c in b['cases'].values() if 'x' in c) * 100, 1)}–{f(max(c['x'] for c in b['cases'].values() if 'x' in c) * 100, 1)} % "
               f"over seawater 3–9 °C and feed ±10 %. Its own DOF (the flow) costs ΔJ ≈ {pc['fit']['both']['a']:.2e}·ΔF² USD/h when held off "
               f"the plant optimum (v10 re-optimised; +{f(pc['dJ'][-1], 2)} USD/h at +1.5 %); the unit optimum by IPOPT is "
               f"{f(o['ipopt']['F'], 1)} mol/s against x* = {f(pc['x0'], 1)} mol/s, confirmed by a grid and four starts. "
               + (f"Best single CV of this valve: {full[0]['cv']} (worst loss {f(full[0]['worst'])} USD/h with noise). " if full else '')
               + f"Regulatory loop: opening → level of {drum} (SIMC).")
    model = ('Isenthalpic let-down, h(T₂, P₂, z) = h(T₁, P₁, z), the phase split at P₂ from the PR flash (as v10 `valve` row '
             f'`{v10v}.valve`). Flow through the valve (unit model, `valves.py`): Q = Kv·f(x)·√(ΔP_eff/(ρ/ρ_w)), '
             'ΔP_eff = min(P₁ − P₂, FL²(P₁ − FF·Pv)), FF = 0.96 − 0.28·√(Pv/Pc); f(x) = R^(x−1). '
             'Drum: the thermosiphon drum holds the liquid that feeds the core; at steady state the valve liquid equals the boil-off '
             '(vapour fraction of the valve outlet goes straight to the vapour outlet).')
    cs = b['cases']
    dist = (f"The branch flow moves from {f(cs['Tsw9']['F'], 0)} mol/s (seawater 3 °C) to {f(cs['Tsw15']['F'], 0)} mol/s (seawater 9 °C) "
            f"and from {f(cs['feed-10']['F'], 0)} to {f(cs['feed+10']['F'], 0)} mol/s over feed ±10 %; the opening follows. The inlet stays "
            f"subcooled by at least {f(min(c['subcool'] for c in cs.values() if 'subcool' in c), 1)} K in every case, and the outlet is "
            "two-phase. At fixed opening a higher upstream pressure passes more flow (choked flow follows P₁ − FF·Pv); a warmer inlet passes "
            "less (Pv rises) and flashes more; the back pressure P₂ does not move the flow while the valve is choked.")
    mv = (f"Opening x of {u} (equivalently its flow, through the characteristic). Equal-percentage gain: d ln F / dx = ln R = 3.91, so "
          f"+1 % opening passes +3.9 % flow at fixed inlet state. In v10 the MV is the branch flow; the two valves of one pressure level "
          f"({u} and {other}) together set F.{v10v}, and their split sets the NG precooler outlet temperature Tng1 (MP) or Tng2 (LP).")
    cv = (f"Candidates: level of {drum} (regulatory, no steady-state cost of its own); the superheat of the {lev} vapour at the PR compressor "
          f"suction ({v10v}.superheat, active at 10 K in mode I: shadow price {f(7.11 if mp else 7.59)} USD/h per K, base.json shadow); "
          f"the branch flow; the branch flow as a ratio to the feed.")
    obj = ("A valve does no work and has no cost of its own: J_unit(F) is the interface cost of its flow, read from v10 by holding the "
           "flow at x* + kδ (δ = 0.5 % of x*) and re-optimising every other operating variable of the plant (as `optim/mfc/lossmap.py`).")
    con = (f"Opening 10–90 % [ASUMSI] (flow {f(b['flow_limits']['x10'], 0)}–{f(b['flow_limits']['x90'], 0)} mol/s at the mode I inlet state); "
           f"liquid at the inlet (subcooling > 0, {f(a['liquid']['subcool'], 1)} K at mode I); two-phase outlet; superheat ≥ 10 K at the "
           f"exit of the core it feeds (held in every v10 point); P₁ > P₂. The superheat limit is active in mode I and in every disturbance "
           "case; the opening limits are far from the operating range.")
    fig = ("Left: plant cost of holding this valve's flow (v10 points, re-optimised, every limit held) with the piecewise-quadratic "
           "interface price and the IPOPT optimum; the valid v10 range bounds the unit problem. Right: the valve characteristic with "
           "the 10 / 90 % opening lines and the plant optima of the disturbance cases.")
    soc_intro = ("Each candidate CV is held at its setpoint (a superheat at the limit + 1 K back-off), shifted by its measurement error ("
                 + SOC_NOISE + "), while every other operating variable of the plant is re-optimised, for the nominal case and four "
                 "disturbances (seawater 3 and 9 °C, feed ±10 %); loss = J − J*(d). Every point is checked with the site flash.")
    soc = soc_sentence(s, U_FLOW[u], 'R:' + U_FLOW[u]) + (
        f" The superheat at the limit is the active constraint of this pressure level: held at 11 K (back-off for 1 K noise) it costs "
        f"about {f(7.11 if mp else 7.59)} USD/h per K, the shadow price. The plant-level CV set for the four free directions "
        f"is chosen together (WS4).")
    loop = (f"Regulatory layer: LC on {drum} → {u} opening (the level is integrating, so the level loop is needed for stability and is "
            f"the first loop to close). The steady-state flow then follows the boil-off of the core; the superheat at the {lev} "
            f"compressor suction is held at its limit by the level setpoint of {drum} and {other.replace('lv', 'td')} (wetted area of the "
            "core), cascade on the level loops [ASUMSI structure; J&S 2006 control the superheat with the valve directly, model/v10/docs/08.md]. "
            "Two loops must not drive one valve: the superheat controller writes the level setpoint, not the opening.")
    open_ = ("Drum geometry (liquid surface, hold-up) and the valve data (Cv, characteristic, FL) are not public; the level tuning and the "
             "openings scale with them. Whether the plant controls the PR superheat by level setpoint or directly by the valve is not "
             "known from public sources.")
    table = common_rows(s, 'pr') + valve_rows(s) + [
        ['Branch flow (split by duty)', f"{f(Fv, 1)} mol/s", 'Partial', 'v10 branch variable F.NGPC-MP / F.NGPC-LP = Q_core / Δh_cold'],
        ['Drum liquid surface A', f"{f(s['level']['A'], 1)} m²", 'Not yet', '[ASUMSI] no public drum data'],
        ['Level loop delay', '3 s', 'Not yet', '[ASUMSI] actuator 2 s + transmitter 1 s'],
        ['Level loop SIMC K_c / τ_I', f"{f(s['level']['tunings']['SIMC tight']['Kc'], 1)} %/m / {f(s['level']['tunings']['SIMC tight']['tauI'], 1)} s", 'Partial', SIMC + ', with the two [ASUMSI] above']] + soc_rows(s)
    return dict(intro=intro, summary=summary, model=model, dist=dist, mv=mv, cv=cv, obj=obj, con=con, fig=fig,
                soc_intro=soc_intro, soc=soc, loop=loop, open=open_, table=table, drum=drum,
                shloop=f'J&S superheat loop of the {lev} level', wide_txt=wide_txt(s))


U_FLOW = {'lv1': 'F.NGPC-MP', 'lv2': 'F.NGPC-LP', 'lv3': 'D:F.pr1|F.NGPC-MP', 'lv4': 'D:F.pr2|F.NGPC-LP', 'lr-jt': 'F.lr', 'sr-byp': 'F.sr',
          'sr-exp': 'F.sr'}


def jt(u, s):
    lr = u == 'lr-jt'
    a = s['s123']; b = s['s48']; pc = s.get('price'); o = s.get('opt')
    full, rows = soc_best(s)
    if lr:
        intro = ("JT valve of the liquefaction refrigerant (LR). It lets the subcooled LR liquid from the tube side of the liquefaction "
                 "SWHE (lchx) down to the shell pressure; the two-phase LR goes to the LR drum (lr-drum) and is distributed over the shell, "
                 "where it boils and leaves superheated to the LR compressor (lr-k). v10: valve `lr`, flow F.lr (an operating variable). "
                 "In v10's basis F.lr is not a free direction: at fixed values of the four free directions (SR1.T2, F.pr2, F.sr, LR.T2) "
                 "the active constraints fix it, mainly lr.superheat ≥ 10 K together with the LR motor limit and LCHX.UA.")
    else:
        intro = ("JT bypass valve of the subcooling refrigerant (SR), tag 25-PV-1282B, parallel to the liquid expander 25-CT-101 ("
                 + HAV + ': the SR pressure is reduced "to 3.1 barg, via either valve 25-PV-1282B or turbine 25-CT-101"; ' + JEN
                 + "). It lets the subcooled SR liquid from the tube side of the subcooling SWHE (schx) down to the shell pressure; the "
                 "two-phase SR goes to the SR drum and boils on the shell side. In the integrated v10 basis the whole SR flow passes this "
                 "valve (valve `sr`, flow F.sr, a free direction of v10); the expander is unit 25. The tag letters PV (ISA-5.1: pressure, "
                 "valve) read as a pressure-control valve [ASUMSI reading].")
    summary = (f"{f(a['F'], 1)} mol/s of {'LR' if lr else 'SR'} liquid, subcooled by {f(a['liquid']['subcool'], 1)} K, let down from "
               f"{f(a['P1'], 3)} to {f(a['P2'], 3)} bar a: {f(a['valve_out']['T'] - K0)} °C, vapour fraction {f(a['valve_out']['beta'], 4)}, "
               f"choked (flashing) flow. Sized at 60 % opening (Kv {f(a['sizing']['Kv'], 0)} m³/h), the valve stays at "
               f"{f(min(c['x'] for c in b['cases'].values() if 'x' in c) * 100, 1)}–{f(max(c['x'] for c in b['cases'].values() if 'x' in c) * 100, 1)} % "
               f"over seawater 3–9 °C and feed ±10 %. Its flow off the plant optimum costs ΔJ ≈ {pc['fit']['both']['a']:.2e}·ΔF² USD/h "
               f"(+{f(pc['dJ'][-1], 2)} USD/h at +1.5 %); IPOPT on the unit DOF returns {f(o['ipopt']['F'], 1)} mol/s against x* = "
               f"{f(pc['x0'], 1)} mol/s (grid and four starts agree). "
               + (f"Best single CV: {full[0]['cv']} (worst loss {f(full[0]['worst'])} USD/h with noise). " if full else '')
               + ("Loop: superheat of the LR return → lr-jt flow (SIMC)." if lr else
                  "Loop: superheat of the SR return or the SR high pressure → valve (SIMC); see step 12."))
    model = ('Isenthalpic let-down, h(T₂, P₂, z) = h(T₁, P₁, z), phase split at P₂ from the PR flash (v10 row `'
             + ('lr' if lr else 'sr') + '.valve`). Flow through the valve (unit model, `valves.py`): Q = Kv·f(x)·√(ΔP_eff/(ρ/ρ_w)), '
             'ΔP_eff = min(P₁ − P₂, FL²(P₁ − FF·Pv)), FF = 0.96 − 0.28·√(Pv/Pc); f(x) = R^(x−1).')
    dist = ("The inlet stays strongly subcooled in every case and the outlet two-phase; the opening follows the flow the plant needs. "
            + ("The LR flow is pinned by the LR motor (lr.motor active): it moves little with seawater and follows the feed."
               if lr else "The SR high pressure sits at its 60 bar limit (sr.Ph active) in every case, so P₁ is fixed by the limit and the "
                          "opening follows F.sr."))
    mv = (f"Opening of {'lr-jt' if lr else '25-PV-1282B'} (equivalently F.{'lr' if lr else 'sr'} through the characteristic; d ln F / dx = "
          "ln R = 3.91).")
    cv = ("Candidates: the superheat of the " + ('LR' if lr else 'SR') + " vapour leaving the shell (" + ('lr' if lr else 'sr')
          + ".superheat, active at 10 K; shadow price " + (f"{f(5.61)}" if lr else f"{f(27.95)}") + " USD/h per K); the flow; the flow as "
          "a ratio to the feed" + ('' if lr else '; the SR high pressure (sr.Ph, active at 60 bar, shadow price 7.58 USD/h per bar)') + '.')
    obj = ("A valve does no work: J_unit(F) is the interface cost of its flow from v10 (flow held at x* + kδ, δ = 0.5 % of x*, every "
           "other operating variable re-optimised, as `optim/mfc/lossmap.py`).")
    con = (f"Opening 10–90 % [ASUMSI] (flow {f(b['flow_limits']['x10'], 0)}–{f(b['flow_limits']['x90'], 0)} mol/s at the mode I inlet state); "
           f"liquid at the inlet ({f(a['liquid']['subcool'], 1)} K subcooled); two-phase outlet; superheat ≥ 10 K at the shell exit (active, "
           "held in every v10 point)" + ('; LR motor 32 MW shaft (active in v10).' if lr else '; SR high pressure ≤ 60 bar (active).'))
    fig = ("Left: plant cost of holding this valve's flow (v10 points, re-optimised, every limit held) with the interface price and the "
           "IPOPT optimum. Right: the valve characteristic with the 10 / 90 % opening lines and the plant optima of the disturbance cases.")
    soc_intro = ("Each candidate CV is held at its setpoint (an active limit with a back-off equal to its noise), shifted by its "
                 "measurement error (" + SOC_NOISE + "), every other operating variable of the plant re-optimised, for the nominal "
                 "case and four disturbances; loss = J − J*(d), every point checked with the site flash.")
    soc = soc_sentence(s, U_FLOW[u], 'R:' + U_FLOW[u])
    sh = s['superheat_loop']
    if lr:
        loop = ("Loop: TC on the LR shell exit superheat → lr-jt (sh3 in model/v10/results/dynamics.json). The superheat is an active "
                "constraint: control it with a back-off equal to the measurement noise (1 K). RGA of the pairing superheat LR ↔ jtLR "
                "0.764 (model/v10/docs/08.md, older base).")
        open_ = "Valve data (Cv, characteristic, FL) are not public; the openings scale with them."
    else:
        loop = ("Two readings of the loop. (a) J&S structure: TC on the SR shell exit superheat → 25-PV-1282B (sh4 in "
                "model/v10/results/dynamics.json); the superheat is active (shadow price 27.95 USD/h per K, the largest of the four). "
                "(b) The tag reading: PC on the SR high pressure (sr.Ph active at 60 bar) → 25-PV-1282B, the superheat then held by the "
                "SR compressor speed. Both are active-constraint controls; step 12 gives the loss of each held alone. RGA of superheat SR ↔ "
                "jtSR −1.995 (model/v10/docs/08.md, older base): a negative RGA rules out closing the superheat loop on this valve while "
                "the other loops are closed in that structure, which supports reading (b). With the expander in line (unit 25) the valve "
                "becomes the split-range partner of the expander: the expander takes the base flow, the bypass trims.")
        open_ = ("Valve data are not public. Which variable the plant's PV-1282B controller holds (SR high pressure or the receiver "
                 "pressure 25-VD-114 at about 3.1 barg, Havtil 2024 p. 9) is not stated in the public sources.")
    table = common_rows(s, 'lr' if lr else 'sr') + valve_rows(s) + soc_rows(s)
    if not lr:
        table.append(['Tag and function', '25-PV-1282B, let-down to 3.1 barg, parallel to 25-CT-101', 'Confirmed', HAV])
        table.append(['SR high pressure', '60 bar a (limit, active)', 'Partial', 'v10 sr.Ph upper bound; Havtil (2024) p. 11: about 43 barg upstream of 25-CT-101 in a May 2023 snapshot'])
    return dict(intro=intro, summary=summary, model=model, dist=dist, mv=mv, cv=cv, obj=obj, con=con, fig=fig,
                soc_intro=soc_intro, soc=soc, loop=loop, open=open_, table=table, drum='—',
                shloop='sh3' if lr else 'sh4', wide_txt=wide_txt(s))


def exp(u, s):
    import json, pathlib
    BX = json.load(open(pathlib.Path(__file__).resolve().parent / 'runs' / 'base.json'))['point']['x']
    a = s['s123']; E = s.get('expander', {}); anc = a['anchor_ct102']
    ph = E.get('phi', {}); et = E.get('eta', {}); ds = E.get('dist', {})
    J0 = s['J0']
    p1 = ph.get('1.00', {})
    full, rows = soc_best(s)
    e8 = a['exp']['0.80']
    intro = ("Liquid (two-phase outlet) expander of the subcooling refrigerant, tag 25-CT-101, driving a generator, parallel to the JT "
             "bypass 25-PV-1282B (" + HAV + ': "to 3.1 barg, via either valve 25-PV-1282B or turbine 25-CT-101", the turbine drives a '
             'generator; ' + JEN + "). It takes the subcooled SR liquid from the tube side of the subcooling SWHE (schx) down to the shell "
             "pressure while producing work, so the SR leaves colder and with less vapour than through the valve: more refrigeration per "
             "mole of SR. The integrated v10 basis lets the whole SR down through the bypass (stream S57 = 0 in the stream map, D5); this "
             "unit computes what routing the SR through the expander is worth to the plant, with v10 re-optimised.")
    if p1.get('valid'):
        dJ = p1['J'] - J0; dn = p1['J_net'] - J0
        summary = (f"At the mode I inlet (−155.00 °C, 57.5 bar a, {f(a['F_line'], 1)} mol/s) and η = 0.80 [ASUMSI], the expander takes "
                   f"{f(e8['w'], 1)} J/mol out of the SR: {f(a['W_exp_MW_full'], 3)} MW at the mode I flow, outlet "
                   f"{f(e8['T2'] - K0)} °C with vapour fraction {f(e8['beta'], 4)} against {f(a['valve_out']['T'] - K0)} °C / "
                   f"{f(a['valve_out']['beta'], 4)} through the valve. With the whole SR through the expander and v10 re-optimised, the "
                   f"compressors need {f(-dJ, 1)} USD/h less (W {f(p1['W_MW'], 3)} MW vs 139.519 MW) and the generator returns "
                   f"{f(p1['P_gen_MWe'], 3)} MWe ({f(p1['credit_USD_h'], 1)} USD/h): plant benefit **{f(-dn, 1)} USD/h** "
                   f"(J_net {f(p1['J_net'], 1)} USD/h). The benefit is monotone in the expander share and positive in every disturbance "
                   f"case; the expander should take the whole flow, the bypass only trims and covers trips. Implied η of the sister LNG "
                   f"expander 25-CT-102 from its published duty: {f(anc['eta_implied'], 2)}.")
    else:
        summary = 'Expander plant runs not available.'
    model = ("Isentropic expansion with a constant isentropic efficiency, Peng–Robinson (site `Thermo.expand`): h₂ₛ = h(P₂, s₁), "
             "h₂ = h₁ − η(h₁ − h₂ₛ), W = F(h₁ − h₂); generator power P_gen = η_gen·W, η_gen = 0.95 [ASUMSI]. In v10 the SR let-down row "
             "`sr.valve`, (h_out − h_in)/10³ = 0, becomes (h_out − h_in)/10³ = −φ·w/10³ with φ the share of F.sr through the expander and "
             "w the specific work at the solved inlet state (T_ng4, P_SR,h − 2.5 bar) and outlet pressure (P_SR,l + 0.2 bar); w is updated "
             "from the solved state until it moves by less than 0.01 J/mol. The site check runs with the site model's expander at the "
             "effective efficiency φη (mixing the expander and bypass outlets at one pressure is linear in h). The generator power is "
             "credited at the electricity value of the power island, CE·η_motor = " + f(s['CE_e']) + " USD/h per MWe (a MWe from the "
             "generator replaces a MWe the motors draw).")
    t = ['| η | w (J/mol) | T₂ (°C) | Vapour out | W at mode I flow (MW) |', '|---|---|---|---|---|']
    for k, e in sorted(a['exp'].items()):
        t.append(f"| {k} | {f(e['w'], 1)} | {f(e['T2'] - K0)} | {f(e['beta'], 4)} | {f(e['w'] * a['F_line'] / 1e6, 3)} |")
    t.append(f"| valve (η = 0) | 0 | {f(a['valve_out']['T'] - K0)} | {f(a['valve_out']['beta'], 4)} | 0 |")
    model_after = ('\n'.join(t) + '\n\n' +
                   f"Efficiency anchor: the LNG expander 25-CT-102 at the same site (NTNU TEP10 slides, \"Rotating equipment Snøhvit LNG Main "
                   f"Power Supply\", slide 25: Ebara 10 TG153, 1.43 MW shaft, 54.5 bara / −160.4 °C / 531.2 t/h in, 1.2 bara out) gives, with "
                   f"the v10 feed composition for the LNG [ASUMSI] and PR, an isentropic duty of {f(anc['W_s_MW'], 3)} MW and an implied "
                   f"η = {f(anc['eta_implied'], 3)}. Liquid cryogenic expanders are usually quoted at 0.75–0.85 [ASUMSI, no published "
                   "25-CT-101 data]; 0.80 (v10 p['etaExp']) is the base, 0.75 / 0.85 the sensitivity, and the 25-CT-102 value shows the "
                   "base is not optimistic.")
    # step 4: phi and eta and disturbances
    t = ['| Run | J (USD/h) | W comp (MW) | W exp (MW) | P_gen (MWe) | Credit (USD/h) | J_net (USD/h) | Benefit J* − J_net (USD/h) | F.sr (mol/s) | Valid |',
         '|---|---|---|---|---|---|---|---|---|---|']
    t.append(f"| bypass (v10 basis) | {f(J0, 1)} | 139.519 | 0 | 0 | 0 | {f(J0, 1)} | 0 | {f(a['F_line'], 1)} | yes |")
    for k, r in sorted(ph.items()):
        if r.get('valid'):
            t.append(f"| φ = {k}, η 0.80 | {f(r['J'], 1)} | {f(r['W_MW'], 3)} | {f(r['W_exp_MW'], 3)} | {f(r['P_gen_MWe'], 3)} | {f(r['credit_USD_h'], 1)} | "
                     f"{f(r['J_net'], 1)} | {f(J0 - r['J_net'], 1)} | {f(r['x']['F.sr'], 1)} | yes |")
        else: t.append(f"| φ = {k} | not valid ({r.get('status')}) |||||||||")
    for k, r in sorted(et.items()):
        if r.get('valid'):
            t.append(f"| φ = 1, η {k} | {f(r['J'], 1)} | {f(r['W_MW'], 3)} | {f(r['W_exp_MW'], 3)} | {f(r['P_gen_MWe'], 3)} | {f(r['credit_USD_h'], 1)} | "
                     f"{f(r['J_net'], 1)} | {f(J0 - r['J_net'], 1)} | {f(r['x']['F.sr'], 1)} | yes |")
    plant_tab = '\n'.join(t)
    DJ = s.get('_distJ', {})
    t = ['| Case | J* bypass (USD/h) | J_net expander (USD/h) | Benefit (USD/h) | W exp (MW) | P_gen (MWe) | Valid |', '|---|---|---|---|---|---|---|']
    for c, r in ds.items():
        jb = DJ.get(c)
        if r.get('valid') and jb:
            t.append(f"| {c} | {f(jb, 1)} | {f(r['J_net'], 1)} | {f(jb - r['J_net'], 1)} | {f(r['W_exp_MW'], 3)} | {f(r['P_gen_MWe'], 3)} | yes |")
        else:
            t.append(f"| {c} | {f(jb, 1)} | — | — | — | — | no ({r.get('status')}) |")
    dist = ('Expander vs bypass in the plant (v10 re-optimised in every row; the active set is unchanged):\n\n' + plant_tab +
            '\n\nUnder the plant disturbances (φ = 1, η 0.80), against the bypass optimum of the same case:\n\n' + '\n'.join(t))
    mv = ("With the expander in line: the expander load (generator torque / speed set point) sets the flow through the expander; the "
          "bypass opening trims the rest (split range). As a plant DOF this is the share φ (0–1) of F.sr through the expander; F.sr itself "
          "stays the v10 free direction.")
    cv = ("Candidates as for the bypass (the SR let-down is one function): the SR shell exit superheat (sr.superheat, active), F.sr, "
          "F.sr / feed, the SR high pressure (sr.Ph, active at 60 bar). Expander-specific monitored variables: inlet subcooling (no flashing "
          "in the nozzles: inlet subcooled by " + f(a['liquid']['subcool'], 1) + " K), outlet vapour fraction, speed, generator power.")
    obj = ("J_net = J(v10 with the expander row) − CE·η_motor·P_gen: the compressor cost of the re-optimised plant minus the value of the "
           "generator power. Unit DOF: φ. The benefit J* − J_net must be ≥ 0 at φ ≥ 0 (a work-producing let-down can always be run as a "
           "valve); every run below satisfies it.")
    con = ("Inlet liquid (subcooled), outlet two-phase allowed (the plant expander discharges to 3.1 barg, Havtil 2024), φ in 0–1, the "
           "superheat ≥ 10 K at the SR shell exit and every v10 limit (held in every run). Machine limits (speed, minimum flow, cavitation) are "
           "not public: the 10–90 % range of the bypass gives the trim range.")
    fig = ("Left: plant cost of holding F.sr (as the bypass, unit 26). Right: J_net − J* and J − J* (compressors only) against the share φ "
           "of the SR through the expander, η 0.80; the difference between the two curves is the generator credit.")
    opt = None
    if p1.get('valid'):
        opt = (f"On its own DOF φ the plant cost falls monotonically from the bypass (φ = 0) to the full expander (φ = 1): the optimum is the "
               f"upper bound φ = 1 (an active bound, no interior optimum), benefit {f(J0 - p1['J_net'], 1)} USD/h at η 0.80. F.sr at the "
               f"optimum rises from {f(a['F_line'], 1)} to {f(p1['x']['F.sr'], 1)} mol/s and the NG temperatures between the cycles rise "
               f"(T_ng1 / T_ng2 / T_ng3 {f(p1['x']['Tng1'] - BX['Tng1'], 2)} / {f(p1['x']['Tng2'] - BX['Tng2'], 2)} / "
               f"{f(p1['x']['Tng3'] - BX['Tng3'], 2)} K) while F.pr1 / F.pr2 fall and the PR and LR suction pressures rise: the "
               f"cheaper SR refrigeration takes duty from the warmer cycles. J_net lies below J* because the expander is a design change "
               f"(a new machine with its own DOF φ and a generator credit), not an operating point of the v10 plant; it is not a loss, "
               f"and every SOC loss with the expander is measured against J_net*(d) of the plant with the expander in line.")
    soc_intro = ("SOC with the expander in line (φ = 1, η 0.80): each candidate held at its setpoint ± noise (" + SOC_NOISE + "), every "
                 "other operating variable re-optimised in the plant with the expander row; loss = J_net − J_net*(d).")
    soc = soc_sentence(s, 'F.sr', 'R:F.sr')
    loop = ("Loops: the expander runs at maximum flow (φ = 1, the active bound of step 10): speed / generator load at its own limit; the "
            "bypass 25-PV-1282B takes the trim in split range with the same master (SR superheat or SR high pressure, see unit 26). The "
            "superheat loop model is that of the bypass (sh4); with the expander in the path the let-down gain is lower (the expander "
            "outlet temperature responds less to flow than the bypass), so the SIMC settings below are a starting point.")
    first = None
    if p1.get('valid'):
        first = (f"First-order check: the work removed from the SR, {f(p1['W_exp_MW'], 3)} MW, appears as extra refrigeration at the coldest "
                 f"level. The re-optimised plant saves {f(J0 - p1['J'], 1)} USD/h of compressor cost ({f(139.519 - p1['W_MW'], 3)} MW, i.e. "
                 f"{f((139.519 - p1['W_MW']) / p1['W_exp_MW'], 2)} MW of shaft per MW recovered) plus the generator credit.")
    extra = (first or '')
    open_ = ("No 25-CT-101 data are public (rating, efficiency curve, minimum flow); Havtil (2024) p. 11 gives an operating snapshot "
             "\"about 43 barg and −151 °C\" upstream of the turbine (May 2023), lower than the v10 inlet (57.5 bar a, −155 °C, set by the "
             "60 bar SR limit and the LNG target). Whether the plant normally runs on the turbine or on the valve is not stated (\"either\").")
    table = common_rows(s, 'sr') + [
        ['Tag and function', '25-CT-101, SR let-down to 3.1 barg, drives a generator', 'Confirmed', HAV],
        ['Let-down partly in a turbine, partly over a valve', 'parallel arrangement', 'Confirmed', JEN],
        ['Isentropic efficiency', '0.80 (0.75 / 0.85 sensitivity)', 'Not yet', '[ASUMSI] v10 p["etaExp"]; usual range for liquid expanders'],
        ['Implied η of 25-CT-102 (LNG expander, same site)', f(anc['eta_implied'], 3), 'Partial', 'NTNU TEP10 slide 25 duty; LNG composition = v10 feed [ASUMSI]'],
        ['Generator efficiency', '0.95', 'Not yet', '[ASUMSI]'],
        ['Specific work at mode I, η 0.80', f"{f(e8['w'], 1)} J/mol", 'Partial', 'this unit, PR'],
        ['Value of generator power', f"{f(s['CE_e'])} USD/h per MWe", 'Partial', 'plant.costs × η_motor'],
    ]
    if p1.get('valid'):
        table += [['Plant benefit, whole SR through the expander, η 0.80', f"{f(J0 - p1['J_net'], 1)} USD/h", 'Partial', 'this unit, v10 re-optimised (expander row)'],
                  ['Generator power at φ = 1', f"{f(p1['P_gen_MWe'], 3)} MWe", 'Partial', 'this unit']]
        for k, r in sorted(et.items()):
            if r.get('valid'): table.append([f'Plant benefit at η {k}', f"{f(J0 - r['J_net'], 1)} USD/h", 'Partial', 'this unit'])
    table += soc_rows(s)
    return dict(intro=intro, summary=summary, model=model, model_after=model_after, dist=dist, mv=mv, cv=cv, obj=obj, con=con,
                fig=fig, opt=opt, soc_intro=soc_intro, soc=soc, loop=loop, extra=extra, open=open_, table=table, drum='—',
                shloop='sh4', wide_txt=wide_txt(s))


def build(u, s):
    if u.startswith('lv'): return lv(u, s)
    if u == 'sr-exp': return exp(u, s)
    return jt(u, s)
