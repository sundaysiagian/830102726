#!/usr/bin/env python3
"""README of each let-down unit (equipment 25-31) from its results/steps.json and the plant runs.

    cd <repo> && python3 -I equipment/tools/ws2d/readme.py [unit ...]
"""
import sys, json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import notes

K0 = 273.15
CASES = ['nominal', 'Tsw9', 'Tsw15', 'feed-5', 'feed+5', 'feed-10', 'feed+10']
CT = {'nominal': 'nominal (sw 6 °C)', 'Tsw9': 'seawater 3 °C', 'Tsw15': 'seawater 9 °C', 'feed-5': 'feed −5 %',
      'feed+5': 'feed +5 %', 'feed-10': 'feed −10 %', 'feed+10': 'feed +10 %'}
FOLD = {'lv1': '28-lv1', 'lv2': '29-lv2', 'lv3': '30-lv3', 'lv4': '31-lv4', 'lr-jt': '27-lr-jt', 'sr-byp': '26-sr-byp',
        'sr-exp': '25-sr-exp'}
BASIS = ('Basis: model v10 mode I, corrected base (`model/v10/results/mode_I_released.json`, J* = 18,219.95 USD/h, '
         'W = 139.519 MW), Peng–Robinson, stream map `equipment/00-plant-map/stream_map.json`.')


def f(x, n=2):
    if x is None: return '—'
    try: return f'{x:,.{n}f}'
    except (TypeError, ValueError): return str(x)


def zt(z): return ' / '.join(f'{v:.4f}' for v in z)


def stream_table(rows):
    t = ['| Stream | Name | From | To | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction | z N2/C1/C2/C3 |',
         '|---|---|---|---|---|---|---|---|---|---|---|']
    for s in rows:
        t.append(f"| {s['id']} | {s['name']} | {s['frm']} | {s['to']} | {f(s['T'])} | {f(s['P'], 3)} | {f(s['F'], 1)} | "
                 f"{f(s['m'], 1)} | {s['phase']} | {f(s['vf'], 4)} | {zt(s['z'])} |")
    return '\n'.join(t)


def soc_md(soc, exp=False):
    if not soc['rows']: return ('**The SOC test of this unit is open.** No candidate has a complete set of plant runs '
                                 '(5 cases × 3 noise points); the partial log `equipment/tools/ws2d/runs/socexp.log` is not evaluated.')
    t = ['| CV | Setpoint | Noise | Valid points | Worst loss, no noise (USD/h) | Worst loss with noise (USD/h) | '
         'Worst per case: nominal / sw 3 °C / sw 9 °C / feed −10 % / feed +10 % | Mean (USD/h) | Not valid |',
         '|---|---|---|---|---|---|---|---|---|']
    for r in sorted(soc['rows'], key=lambda r: (r['n_valid'] < r['n'], r['worst'] if r['worst'] is not None else 1e9)):
        pc = ' / '.join(f(r['per_case'][c], 1) for c in ('nominal', 'Tsw9', 'Tsw15', 'feed-10', 'feed+10'))
        inv = ', '.join(r['invalid'][:4]) + (' …' if len(r['invalid']) > 4 else '') if r['invalid'] else '—'
        t.append(f"| {r['cv']} | {f(r['setpoint'], 3)} | {f(r['sigma'], 3)} | {r['n_valid']}/{r['n']} | {f(r['worst_nonoise'])} | "
                 f"{f(r['worst'])} | {pc} | {f(r['mean'])} | {inv} |")
    if soc.get('not_run'):
        t.append(f"\nCandidates of this unit not yet run in the plant (SOC test open for them): {', '.join(soc['not_run'])}.")
    return '\n'.join(t)


def write(u):
    folder = ROOT / 'equipment' / FOLD[u]
    s = json.loads((folder / 'results' / 'steps.json').read_text())
    N = notes.build(u, s)
    a, b = s['s123'], s['s48']
    L = []
    L.append(f"# Equipment {FOLD[u][:2]} · {s['title']}\n")
    L.append(N['intro'] + '\n')
    L.append('Files: `code/run.py` (runs the steps for this unit), shared code in `equipment/tools/ws2d/` (`valves.py` valve and '
             'expander model, `v10runs.py` plant runs on model v10, `steps.py` the twelve steps, `notes.py` and `readme.py` this page), '
             '`results/steps.json` (every number below), `results/fig_step9.png` (steps 9–11). Plant runs: '
             '`equipment/tools/ws2d/runs/*.json`. ' + BASIS + '\n')
    L.append('## Results in one paragraph\n\n' + N['summary'] + '\n')
    # ---- 1, 2
    L.append('## 1. Inputs\n')
    L.append(stream_table([a['inlet']]) + '\n')
    lq = a['liquid']
    L.append(f"Inlet state at the valve (v10 mode I): {f(a['T1'] - K0)} °C, {f(a['P1'], 3)} bar a. Phase check: "
             f"{lq['phase']} (site flash); bubble point at the inlet pressure {f(lq['Tbub'] - K0)} °C, so the liquid is subcooled by "
             f"**{f(lq['subcool'])} K**; bubble pressure at the inlet temperature {f(lq['Pv'], 3)} bar a. No vapour enters the "
             f"{'expander' if u == 'sr-exp' else 'valve'}. Liquid density {f(lq['rho'], 1)} kg/m³ (PR).\n")
    L.append('## 2. Outputs\n')
    L.append(stream_table([a['outlet']]) + '\n')
    vo = a['valve_out']
    L.append(f"Isenthalpic flash at {f(a['P2'], 3)} bar a (unit model): {f(vo['T'] - K0)} °C, vapour fraction {f(vo['beta'], 4)} "
             f"(v10: {f(a['v10']['T2'] - K0)} °C). Closure on the stream map: mass {a['closure']['dm']:.1e} kg/s, energy "
             f"{f(a['closure']['dH_kW'], 3)} kW. Superheat of the vapour leaving the evaporator this valve feeds: "
             f"{f(a['v10']['superheat'])} K (limit 10 K, active).\n")
    if N.get('after2'): L.append(N['after2'] + '\n')
    # ---- 3
    L.append('## 3. Model\n')
    L.append(N['model'] + '\n')
    if 'sizing' in a:
        z = a['sizing']
        L.append('| Quantity | Value | Source |\n|---|---|---|')
        L.append(f"| Volume flow at the inlet | {f(z['Q_m3h'], 1)} m³/h | v10 flow, PR density |")
        L.append(f"| ΔP across the valve | {f(z['dP'], 3)} bar | v10 mode I |")
        L.append(f"| Choked ΔP, FL²(P₁ − FF·Pv) | {f(z['dP_choked'], 3)} bar (FF {f(z['FF'], 3)}) | IEC 60534-2-1 form; FL 0.90 [ASUMSI] |")
        L.append(f"| Flow regime | {'choked (flashing)' if z['choked'] else 'not choked'} | ΔP > choked ΔP |")
        L.append(f"| Kv at 60 % opening [ASUMSI] | {f(z['Kv'], 1)} m³/h (Cv {f(z['Cv'], 1)} US gpm) | sized here |")
        L.append(f"| Characteristic | equal percentage, R = 50 [ASUMSI] | textbook default for JT/level service |")
        L.append(f"| Flow at 10 % / 90 % opening (same inlet) | {f(b['flow_limits']['x10'], 1)} / {f(b['flow_limits']['x90'], 1)} mol/s | f(x) = R^(x−1) |")
        L.append('')
    if N.get('model_after'): L.append(N['model_after'] + '\n')
    # ---- 4
    L.append('## 4. Disturbances\n')
    L.append('Plant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C, warm-case start rule; feed ±5 / ±10 %), every operating '
             'variable of the plant re-optimised (v10, valid = site flash agrees):\n')
    if u != 'sr-exp':
        t = ['| Case | J* (USD/h) | F (mol/s) | T₁ (°C) | P₁ (bar a) | P₂ (bar a) | Subcooling (K) | Opening (%) | T₂ (°C) | Vapour out | Superheat downstream (K) |',
             '|---|---|---|---|---|---|---|---|---|---|---|']
        for c in CASES:
            r = b['cases'].get(c, {})
            if 'x' not in r: t.append(f'| {CT[c]} | no valid optimum |||||||||'); continue
            t.append(f"| {CT[c]} | {f(r['J'], 1)} | {f(r['F'], 1)} | {f(r['T1'] - K0)} | {f(r['P1'], 3)} | {f(r['P2'], 3)} | "
                     f"{f(r['subcool'], 1)} | {f(r['x'] * 100, 1)} | {f(r['T2'] - K0)} | {f(r['beta'], 4)} | {f(r['superheat'])} |")
        L.append('\n'.join(t) + '\n')
        t = ['| Local disturbance (opening held at 60 %) | ΔF (%) | Vapour out | T₂ (°C) | Choked |', '|---|---|---|---|---|']
        for k, r in b['local'].items():
            t.append(f"| {k} | {f(r['dF_pct'])} | {f(r['beta'], 4)} | {f(r['T2'] - K0)} | {'yes' if r['choked'] else 'no'} |")
        L.append('\n'.join(t) + '\n')
    if N.get('dist'): L.append(N['dist'] + '\n')
    # ---- 5-8
    L.append('## 5. Manipulated variable\n\n' + N['mv'] + '\n')
    L.append('## 6. Controlled variables\n\n' + N['cv'] + '\n')
    L.append('## 7. Objective\n\n' + N['obj'] + '\n')
    pc = s.get('price')
    if pc:
        fl, fr = pc['fit'].get('left', {}), pc['fit'].get('right', {})
        L.append(f"Price of the unit's flow `{pc['var']}` (x* = {f(pc['x0'], 1)} mol/s, step δ = {f(pc['delta'], 2)} mol/s, "
                 f"points k = −3 … 3, {len(pc['x'])} valid): left branch ΔJ = {fl.get('a', 0):.3e}·e² + {fl.get('b', 0):.3e}·e, right branch "
                 f"{fr.get('a', 0):.3e}·e² + {fr.get('b', 0):.3e}·e (e = F − x*, USD/h, rms {f(fl.get('rms'), 4)} / {f(fr.get('rms'), 4)} USD/h).\n")
        t = ['| k | F (mol/s) | J (USD/h) | J − J* (USD/h) | Solve path |', '|---|---|---|---|---|']
        for p in pc['points']:
            t.append(f"| {p['k']} | {f(p['v'], 1)} | {f(p['J'], 3)} | {f(p['J'] - s['J0'], 3)} | {p.get('src') or 'base'} |")
        L.append('\n'.join(t) + '\n')
    if s.get('wide'):
        L.append(N.get('wide_txt', '') + '\n')
        t = ['| Flow / x* − 1 | F (mol/s) | Valid | J − J* (USD/h) | Opening (%) | Limits that change |', '|---|---|---|---|---|---|']
        for p in s['wide']:
            t.append(f"| {f(p['f'] * 100, 0)} % | {f(p['v'], 1)} | {'yes' if p['valid'] else 'no'} | {f(p.get('dJ'))} | "
                     f"{f(p.get('x_pct'), 1)} | {p.get('dact') or '—'} |")
        L.append('\n'.join(t) + '\n')
    L.append('## 8. Constraints\n\n' + N['con'] + '\n')
    # ---- 9-11
    L.append('## 9. Contour and cost curve\n\n![steps 9-11](results/fig_step9.png)\n\n' + N['fig'] + '\n')
    o = s.get('opt')
    L.append('## 10. Optimum (IPOPT)\n')
    if o and u == 'sr-exp':
        L.append(f"Unit problem: min over φ ∈ [0, 1] of J_net(φ) − J*, quadratic fit through the v10 points φ = {', '.join(f(v, 2) for v in o['phi'])} "
                 f"({o['fit']['a']:.2f}·φ² {('%+.2f' % o['fit']['b']).replace('-', '− ').replace('+', '+ ')}·φ USD/h, rms {f(o['fit']['rms'], 2)}). IPOPT: φ* = **{f(o['ipopt']['F'], 3)}**, "
                 f"J_net − J* = {f(o['ipopt']['J'], 1)} USD/h: the plant with the expander is a different design from the v10 basis, so this "
                 f"difference is the design benefit of the expander ({f(-o['ipopt']['J'], 1)} USD/h), not a loss.\n")
    elif o:
        xo = o.get('x_opt')
        L.append(f"Unit problem: min over the unit's flow of the interface price (step 7), bounded by the valid v10 range "
                 f"[{f(o['lo'], 1)}, {f(o['hi'], 1)}] mol/s" + (' and the opening limits 10–90 %' if xo is not None else '') +
                 f". IPOPT: F* = **{f(o['ipopt']['F'], 2)} mol/s** (plant x* = {f(pc['x0'], 2)}), ΔJ = {o['ipopt']['J']:.2e} USD/h"
                 + (f", opening {f(xo * 100, 1)} %" if xo is not None else '') + '.\n')
    if N.get('opt'): L.append(N['opt'] + '\n')
    L.append('## 11. Verification\n')
    if o:
        un = 'φ' if u == 'sr-exp' else 'F (mol/s)'
        L.append(f"| Grid best {un} | Grid step | IPOPT − grid | Starts converged | Spread of the optima |\n|---|---|---|---|---|\n"
                 f"| {f(o['grid']['F'], 2)} | {f(o['grid']['step'], 3)} | {f(abs(o['ipopt']['F'] - o['grid']['F']), 3)} | {o['converged']}/4 | {o['spread']:.1e} |\n")
    if N.get('ver'): L.append(N['ver'] + '\n')
    # ---- 12
    L.append('## 12. Self-optimising control\n')
    L.append(N['soc_intro'] + '\n')
    L.append(soc_md(s['soc'], u == 'sr-exp') + '\n')
    L.append(N['soc'] + '\n')
    L.append('**Control loops and tuning** (SIMC τ_c = θ against Ziegler–Nichols; `equipment/tools/tuning.py` for the FOPTD loops):\n')
    t = ['| Loop | Model | SIMC K_c / τ_I (s) | SIMC M_s | ZN K_c / τ_I (s) | ZN M_s |', '|---|---|---|---|---|---|']
    sh = s['superheat_loop']
    if 'level' in s:
        lv = s['level']; tt = lv['tunings']
        t.append(f"| Level {N['drum']}: opening → level (integrating) | k′ = {lv['kprime']:.3e} m/s per %, θ = {f(lv['theta'], 1)} s | "
                 f"{f(tt['SIMC tight']['Kc'], 1)} %/m / {f(tt['SIMC tight']['tauI'], 1)} | {f(tt['SIMC tight']['Ms'])} | "
                 f"{f(tt['ZN']['Kc'], 1)} %/m / {f(tt['ZN']['tauI'], 1)} | {f(tt['ZN']['Ms'])} |")
        t.append(f"| Level {N['drum']}, averaging (SIMC τ_c = {f(tt['SIMC smooth']['tauc'], 0)} s) | same | {f(tt['SIMC smooth']['Kc'], 1)} %/m / "
                 f"{f(tt['SIMC smooth']['tauI'], 1)} | {f(tt['SIMC smooth']['Ms'])} | — | — |")
    t.append(f"| Superheat {sh['stream']} (model/v10/results/dynamics.json, {N['shloop']}) | k = {sh['k']:.4f} K per (mol/s), τ = {f(sh['tau'], 1)} s, θ = {f(sh['theta'], 2)} s | "
             f"{f(sh['SIMC']['Kc'], 1)} / {f(sh['SIMC']['tauI'], 2)} | {f(sh['SIMC']['Ms'])} | {f(sh['ZN']['Kc'], 1)} / {f(sh['ZN']['tauI'], 2)} | {f(sh['ZN']['Ms'])} |")
    L.append('\n'.join(t) + '\n')
    if 'level' in s:
        tt = s['level']['tunings']
        L.append(f"Level model: A dh/dt = q_in − q_out, A = {f(s['level']['A'], 1)} m² [ASUMSI: no public drum data], liquid inflow after "
                 f"the flash {f(s['level']['q_liq'], 4)} m³/s, equal-percentage gain ln R · q / 100 per % opening, delay 3 s "
                 f"[ASUMSI: actuator 2 s + transmitter 1 s]. SIMC for an integrating process (Skogestad 2003): K_c = 1/(k′(τ_c + θ)), "
                 f"τ_I = 4(τ_c + θ). Setpoint step 0.1 m: overshoot {f(tt['SIMC tight']['overshoot_pct'], 0)} % (SIMC tight) / "
                 f"{f(tt['ZN']['overshoot_pct'], 0)} % (ZN); a 10 % inflow disturbance moves the level by "
                 f"{f(tt['SIMC tight']['max_dev_d_m'] * 100, 1)} / {f(tt['ZN']['max_dev_d_m'] * 100, 1)} cm "
                 f"(averaging SIMC: {f(tt['SIMC smooth']['max_dev_d_m'] * 100, 1)} cm, valve move {f(tt['SIMC smooth']['peak_u_pct'], 1)} % of opening).\n")
    L.append(N['loop'] + '\n')
    if N.get('extra'): L.append(N['extra'] + '\n')
    L.append('## Open\n\n' + N['open'] + '\n')
    L.append('## Summary of numbers and their status\n\nStatus: **Confirmed** = a source quote matches the number and its use; '
             '**Partial** = a source exists for another unit, plant or context, or the number is computed from an unconfirmed one; '
             '**Not yet** = no source, our choice ([ASUMSI]).\n')
    t = ['| No | Quantity | Value | Status | Source |', '|---|---|---|---|---|']
    for i, r in enumerate(N['table'], 1):
        t.append(f'| {i} | ' + ' | '.join(r) + ' |')
    L.append('\n'.join(t) + '\n')
    (folder / 'README.md').write_text('\n'.join(L))
    print('readme', u)


if __name__ == '__main__':
    for u in (sys.argv[1:] or list(FOLD)):
        write(u)
