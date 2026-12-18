"""README.md of one drum folder (equipment 40-52) from its results/steps.json (written by drum.run)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2].parent
K0 = 273.15
SM = {s['id']: s for s in json.loads((ROOT / 'equipment/00-plant-map/stream_map.json').read_text())['streams']}

SRC = dict(
    v10='v10 mode I, corrected base (model/v10/results/mode_I_released.json, J* = 18,219.95 USD/h), re-evaluated with the site Peng–Robinson package (equipment/tools/ws2e/runs/cases.json)',
    JS07='Jensen & Skogestad (2007), Optimal operation of simple refrigeration cycles, Part I, Comput. Chem. Eng. 31, 712–721, pp. 714–716 (Rules 1–2, Remark 3, Figs. 2–4)',
    JS06='Jensen & Skogestad (2006), ESCAPE-16, pp. 1569–1574 (superheat 10 K, cold-side pressure drop 0.2 bar)',
    SIMC='Skogestad (2003), Simple analytic rules for model reduction and PID controller tuning, J. Process Control 13, 291–309, §3, eqs. (19)–(23)',
    SK06='Skogestad (2006), Tuning for smooth PID control with acceptable disturbance rejection, Ind. Eng. Chem. Res. 45, 7817–7822 (minimum controller gain |Δu0|/|Δymax|; not opened here)',
    HAV='Havtil (2024), investigation report 2023/809 (English), p. 9–10: "subcooling cycle refrigerant receiver (25-VD-114)", "about 3.1 barg and a temperature of -157°C"; let-down "via either valve 25-PV-1282B or turbine 25-CT-101"',
    PAT='US 6,253,574 B1 (Linde / Den norske stats oljeselskap, 2001), col. 4 l. 64 – col. 5 l. 12, as quoted in context/model-1812/WS6.md §2: separator/storage vessels downstream of the expansion valves, liquid and flash gas fed together to the exchangers, level control valves, vessels able to store the cycle charge at shutdown',
    J03='Jensen (2003), NTNU MSc thesis, Table E.5 (Statoil stream data)',
    WS5='context/model-1812/WS5.md: emulator vapour buffer 42.4 m³ per pressure level (3 m × 6 m) [ASUMSI]; liquid holdups are not emulator states',
    WS6='context/model-1812/WS6.md §2 and model/v10/results/ws6/praux.json',
    DOF='Jensen & Skogestad (2009), Steady-state operational degrees of freedom with application to refrigeration cycles, Ind. Eng. Chem. Res. 48, 6652–6659 (holdups with no steady-state effect are not steady-state DOF)',
)


def f(x, n=2):
    if x is None: return '—'
    if isinstance(x, str): return x
    if abs(x) >= 1000: return f'{x:,.{max(0, n - 2)}f}' if n > 2 else f'{x:,.1f}'
    return f'{x:.{n}f}'


def zs(z): return ' / '.join(f'{v:.4f}' for v in z)


def stream_row(sid, name, s, to):
    return (f"| {sid} | {name} | {to} | {f(s['T_C'])} | {f(s['P_bar'], 3)} | {f(s['F'], 1)} | {f(s['m_kg_s'], 1)} | "
            f"{s['phase']} | {f(100 * s['beta'], 2)} | {zs(s['z'])} |")


HDR = '| Stream | Name | From / to | T (°C) | P (bar a) | F (mol/s) | m (kg/s) | Phase | Vapour fraction (%) | z N2/C1/C2/C3 |\n|---|---|---|---|---|---|---|---|---|---|'


def write(did, r):
    d = r['definition']; k = d['kind']; c = r['cases']; n = c['nominal']; v = r['vessel']; ctl = r['control']
    A = r['assumptions']
    L = []
    w = L.append
    w(f"# Equipment {d['folder'][:2]} · {did} · {d['title']}\n")
    w(INTRO[k](did, d, n) + '\n')
    w("Files: `code/run.py` (runs the steps for this drum), shared code in `equipment/tools/ws2e/` (`cases.py` plant "
      "states of the base and the disturbance cases on v10; `drum.py` drum model, holdup, feasibility and control; "
      "`readme.py` this page), `results/steps.json` (every number below). Basis: " + SRC['v10'] + "; stream ids from "
      "`equipment/00-plant-map/stream_map.json`. Neighbours: " + d['nb'] + ".\n")
    # ---- steps 1-2
    w('## 1. Inputs\n'); w(HDR)
    if k in ('thermo',):
        w(stream_row(d['sin'], 'PR after the level valve ' + d['valve'], n['inlet'], d['valve']))
    elif k == 'aux':
        w(stream_row('—', 'PR liquid (subcooled) to the drum valve', n['liquid_in'], 'PR liquid line'))
        w(stream_row('—', 'PR after the drum valve', n['inlet'], 'valve'))
    elif k == 'acc':
        w(stream_row(d['sin'], 'Condensed PR', n['inlet'], 'pr-c2'))
    elif k == 'suction':
        w(stream_row(d['sin'], 'Vapour to the suction drum', n['inlet'], d['nb'].split(' upstream')[0]))
    elif k == 'sep':
        w(stream_row(d['sin'], 'Two-phase refrigerant after the let-down', n['inlet'], d['valve']))
    w('')
    w(STEP1[k](n) + '\n')
    w('## 2. Outputs\n')
    if k == 'thermo':
        sp = n['sep']; z = n['inlet']['z']; MWc = [28.0134, 16.0428, 30.069, 44.0956]
        sv = dict(n['inlet'], F=sp['V'], z=sp['y'], phase='V', beta=1.0, m_kg_s=sp['V'] * sum(a * b for a, b in zip(sp['y'], MWc)) / 1000)
        sl = dict(n['inlet'], F=sp['L'], z=sp['x'], phase='L', beta=0.0, m_kg_s=sp['L'] * sum(a * b for a, b in zip(sp['x'], MWc)) / 1000)
        w('Reading (a), drum outlets to the core, and the core outlet of v10:\n'); w(HDR)
        w(stream_row('—', 'Flash gas to the core', sv, d['section'] + ' boiling passages'))
        w(stream_row('—', 'Liquid to the core', sl, d['section'] + ' boiling passages'))
        w(stream_row(d['vap'][1], 'Vapour from the core (v10: 10 K superheat, header pressure)', n['vap_v10'], 'vapour header'))
        w('')
        w('Reading (b), vapour from a thermosiphon drum:\n'); w(HDR)
        w(stream_row(d['vap'][1], 'Saturated vapour (y = z, T = T_dew)', n['vap_sat'], 'vapour header')); w('')
        w(f"In reading (b) the drum liquid is the dew-point liquid of z at {f(n['P_drum_bar'], 3)} bar a, x = {zs(n['x_drum'])}, "
          f"{f(n['T_drum_C'])} °C, ρ_L = {f(n['rhoL'], 1)} kg/m³; it circulates and does not leave at steady state.\n")
    elif k == 'aux':
        w(HDR)
        w(stream_row(d['vap'][1] or '—', 'Vapour of the drum (saturated, y = z)', n['vap_sat'], 'vapour header'))
        w('')
        w(f"Drum liquid (circulates through the side exchanger): dew-point liquid of z at {f(n['P_drum_bar'], 3)} bar a, "
          f"x = {zs(n['x_drum'])}, {f(n['T_drum_C'])} °C, ρ_L = {f(n['rhoL'], 1)} kg/m³.\n")
    elif k == 'acc':
        w(HDR); w(stream_row(d['sout'], 'PR liquid from the accumulator', n['outlet'], 'PR liquid line')); w('')
    elif k == 'suction':
        w(HDR); w(stream_row(d['sout'], 'Dry vapour to the compressor', n['outlet'], d['comp'])); w('')
        w('Liquid drain: 0 mol/s at every case (vapour superheated at the inlet).\n')
    elif k == 'sep':
        z = n['inlet']['z']
        sv = dict(n['inlet'], F=n['V'], z=n['y'], phase='V', beta=1.0, m_kg_s=n['V'] * sum(a * b for a, b in zip(n['y'], [28.0134, 16.0428, 30.069, 44.0956])) / 1000)
        sl = dict(n['inlet'], F=n['L'], z=n['x'], phase='L', beta=0.0, m_kg_s=n['L'] * sum(a * b for a, b in zip(n['x'], [28.0134, 16.0428, 30.069, 44.0956])) / 1000)
        w(HDR); w(stream_row(d['sv'], 'Vapour to the shell vapour distributor', sv, 'shell')); w(stream_row(d['sl'], 'Liquid to the shell liquid distributor', sl, 'shell')); w('')
    w(CLOSURE[k](r) + '\n')
    # ---- step 3
    w('## 3. Model\n'); w(MODEL[k](r) + '\n')
    w(VESSEL[k](r) + '\n')
    # ---- steps 4-8
    w('## 4. Disturbances\n'); w(DIST[k](r) + '\n')
    w('## 5. Manipulated variable\n'); w(MV[k](r) + '\n')
    w('## 6. Controlled variables\n'); w(CV[k](r) + '\n')
    w('## 7. Objective\n'); w(OBJ(r) + '\n')
    w('## 8. Constraints\n'); w(CON[k](r) + '\n')
    # ---- steps 9-11
    w('## 9. Contour: replaced by the feasibility check\n'); w(FEAS(r) + '\n')
    w('## 10. Optimum\n'); w(OPT(r) + '\n')
    w('## 11. Verification\n'); w(VER(r) + '\n')
    # ---- step 12
    w('## 12. Control loop\n'); w(CTL[k](r) + '\n')
    # ---- summary
    w('## Summary of numbers and their status\n')
    w('Status: **Confirmed** = a source quote matches the number and its use; **Partial** = a source exists for another unit, '
      'plant or context, or the number is computed from an unconfirmed one; **Not yet** = no source, our choice ([ASUMSI]).\n')
    w('| No | Quantity | Value | Status | Source |\n|---|---|---|---|---|')
    for i, row in enumerate(SUMMARY[k](r), 1):
        w(f'| {i} | ' + ' | '.join(row) + ' |')
    w('')
    (ROOT / 'equipment' / d['folder'] / 'README.md').write_text('\n'.join(L))


# ======================================================================= text per kind
def _intro_thermo(did, d, n):
    lvl = 'MP' if d['inlet'][0] == 'prJT1' else 'LP'
    core = 'NG precooler pc-ng' if d['section'].startswith('NG') else 'refrigerant precooler pc-ref'
    return (f"PR drum at the {lvl} level of the {core}, after the level valve {d['valve']} (equipment "
            + {'lv1': '28', 'lv2': '29', 'lv3': '30', 'lv4': '31'}[d['valve']] + "), which holds its level. "
            "Two readings of its function are carried. **(a) Separator, once-through boiling (base):** the drum splits the "
            "flashed PR into liquid and flash gas, both are fed to the boiling passages of the plate-fin core, which return "
            "superheated vapour to the header. This is the arrangement of the MFC patent (US 6,253,574 B1, quoted in "
            "context/model-1812/WS6.md §2: a separator/storage vessel downstream of each expansion valve, liquid and flash gas "
            "fed together to the exchanger, level control valves) and it is what v10 computes (drum and channel as one cold "
            f"side from the valve outlet to 10 K superheat, stream map D3). **(b) Thermosiphon (unit card reading):** drum liquid "
            f"circulates through the {lvl} channel and returns two-phase; vapour leaves the drum saturated. §3 shows that (b) "
            "with appreciable recirculation does not reproduce the v10 temperature profile. The drum has no cost of its own.")


def _intro_acc(did, d, n):
    return ("Receiver of the PR loop after the seawater condensers pr-c1/pr-c2. It holds the condensed PR at its bubble point and "
            "feeds the PR liquid line to the precoolers. As a high-pressure tank without a valve before it, it makes the condenser "
            "outlet saturated liquid (Jensen & Skogestad 2007, §2.2.2 and Fig. 3), and it is the largest liquid holdup of the PR "
            "loop: its level floats with the loop inventory (Rule 2, same paper). It has no equations in v10 beyond the mass balance.")


def _intro_aux(did, d, n):
    return ("Flash drum with a side exchanger on the PR liquid side of the redrawn P&ID. Its function is not public. Working reading "
            "[ASUMSI] (context/model-1812/WS6.md §2, reading R2): a PR chiller for users outside System 25 (Systems 26/27, the line "
            "drawn \"refrigeran ke heat exchanger 26-/27-\"): subcooled PR liquid is let down to the " + d['level'] + " pressure, "
            "boils in the side exchanger as a thermosiphon and returns to the " + d['level'] + " vapour header. Its flow is the PR "
            "that leaves the precoolers at the " + d['level'] + " level in the Statoil data (Jensen 2003, Table E.5, through WS6). "
            "It is not in v10: the load is an offset on J outside the System 25 boundary (WS6: +3.96 MW shaft, +517 USD/h for "
            "both drums at the base).")


def _intro_suction(did, d, n):
    return (f"Knock-out drum before {d['comp']}: it stops liquid droplets or slugs from reaching the compressor. At every v10 point the "
            "vapour is superheated (v10 holds 10 K at the evaporator outlets, Jensen & Skogestad 2006), so the drum carries no "
            "normal liquid. It has no equations in v10; its vapour volume is part of the suction volume whose pressure the compressor "
            "holds.")


def _intro_sep(did, d, n):
    if did == 'sr-drum':
        s = ("Receiver of the SR loop after the let-down (liquid expander 25-CT-101 or its JT bypass 25-PV-1282B): Havtil (2024) p. 9 "
             "names it \"subcooling cycle refrigerant receiver (25-VD-114)\" at \"about 3.1 barg and a temperature of -157°C\", from "
             "which the liquid flows to the shell of the subcooler 25-HX-102 (schx). ")
    else:
        s = "Separator of the LR loop after the JT valve lr-jt, upstream of the shell of the liquefaction SWHE lchx (25-HX-101). "
    return (s + "It splits the flashed refrigerant into vapour and liquid so that both can be spread evenly over the tube bundle through "
            "their own distributors (US 6,253,574 B1, as quoted in WS6.md: liquid and flash gas fed together for good distribution). "
            "In v10 the two-phase stream goes to the shell as one stream (stream map D6); the split below is the flash at the drum "
            "state. It is the only liquid holdup of its loop besides the shell itself, so its level floats with the loop inventory "
            "(Jensen & Skogestad 2007, Rule 2).")


INTRO = dict(thermo=_intro_thermo, acc=_intro_acc, aux=_intro_aux, suction=_intro_suction, sep=_intro_sep)


def _s1_thermo(n):
    return (f"Entry state: two-phase, vapour fraction {f(100 * n['inlet']['beta'], 2)} % (flash after the level valve). "
            f"Liquid entering: {f(n['L_in'], 1)} mol/s = {f(n['QL_in'], 4)} m³/s.")


def _s1_aux(n):
    return (f"The liquid arrives subcooled ({f(n['liquid_in']['T_C'])} °C at {f(n['liquid_in']['P_bar'], 3)} bar a, phase "
            f"{n['liquid_in']['phase']}); after the drum valve it is two-phase with vapour fraction {f(100 * n['inlet']['beta'], 2)} %. "
            f"Flow {f(n['inlet']['F'], 1)} mol/s held at the Table E.5 value in every case.")


def _s1_acc(n):
    return (f"Entry state: liquid at {f(n['inlet']['T_C'])} °C = the condenser outlet Tsw; bubble point at this pressure "
            f"{f(n['T_bub_C'])} °C, subcooling {f(n['subcool_K'], 3)} K: saturated liquid (v10 pr.cond active). "
            f"Liquid volume flow {f(n['QL_in'], 4)} m³/s (ρ_L {f(n['rhoL'], 1)} kg/m³).")


def _s1_suction(n):
    return (f"Entry state: vapour, dew point {f(n['T_dew_C'])} °C, superheat {f(n['superheat_K'], 2)} K; Z = {f(n['Z'], 4)}, "
            f"ρ_V = {f(n['rhoV'], 3)} kg/m³, volume flow {f(n['QV'], 2)} m³/s.")


def _s1_sep(n):
    t = f"Entry state: two-phase, vapour fraction {f(100 * n['inlet']['beta'], 2)} % (isenthalpic let-down in v10)."
    rc = n.get('receiver_check')
    if rc:
        t += (f" Check against the plant: Havtil (2024) p. 9 gives the receiver at about 3.1 barg (≈ {f(rc['P_bar'], 2)} bar a) and "
              f"−157 °C. The v10 SR composition boils at {f(rc['T_bub_C'])} °C at {f(rc['P_bar'], 2)} bar a, "
              f"{f(abs(rc['T_bub_C'] + 157.0), 1)} K from the plant value for a receiver holding saturated liquid. The same "
              f"isenthalpic let-down to {f(rc['P_bar'], 2)} bar a gives {f(rc['T_C'])} °C with vapour fraction {f(100 * rc['beta'], 2)} %. "
              f"v10 lets down to {f(n['P_drum_bar'], 3)} bar a because its SR suction pressure is at the 2 bar bound of "
              "Jensen & Skogestad (2006) (open item in WS6.md §1).")
    return t


STEP1 = dict(thermo=_s1_thermo, aux=_s1_aux, acc=_s1_acc, suction=_s1_suction, sep=_s1_sep)


def _cl_aux(r):
    n = r['cases']['nominal']
    return (f"Closure (drum + side exchanger as one control volume, the side duty booked to it): mass "
            f"{n['res_mass_kg_s']:.1e} kg/s; components {n['res_comp_mol_s']:.1e} mol/s; side duty to saturated vapour "
            f"{f(n['Q_sat_MW'], 3)} MW (reading R2).")


def _cl_thermo(r):
    n = r['cases']['nominal']; sp = n['sep']
    return (f"Closure, reading (a) (adiabatic separator, each outlet phase re-evaluated on its own): mass {sp['res_mass_kg_s']:.1e} kg/s, "
            f"components {sp['res_comp_mol_s']:.1e} mol/s, energy F h_F − V h_V − L h_L = {sp['res_energy_MW']:.1e} MW. "
            f"Closure of drum + channel (the section duty booked to it, VERIFY.md item 2b): mass {n['res_mass_kg_s']:.1e} kg/s, "
            f"energy F (h_out − h_in) − Q_section = {n['res_energy_MW']:.1e} MW with Q_section = {f(n['Q_v10_MW'], 3)} MW (v10); "
            "the drum alone without that duty does not close in reading (b), since its inlet is 94–97 % liquid and its outlet "
            f"all vapour. Of the section duty, {f(n['Q_sat_MW'], 3)} MW brings the PR to saturated vapour and "
            f"{f(n['Q_superheat_MW'], 3)} MW is the 10 K superheat of the v10 outlet.")


def _cl_acc(r):
    return ("Closure: mass in = out (level constant at steady state, dM/dt = 0); the state does not change through the drum, so "
            "components and energy close identically. The liquid inventory itself is not a v10 variable.")


def _cl_suction(r):
    return "Closure: in = out, no drain, no heat exchange: mass, components and energy close identically (state unchanged)."


def _cl_sep(r):
    n = r['cases']['nominal']
    return (f"Closure (each outlet phase re-evaluated on its own at the drum T, P): mass {n['res_mass_kg_s']:.1e} kg/s, "
            f"components {n['res_comp_mol_s']:.1e} mol/s, energy F h_F − V h_V − L h_L = {n['res_energy_MW']:.1e} MW "
            "(adiabatic drum). Stream map check: F = V + L as on the unit card.")


CLOSURE = dict(thermo=_cl_thermo, aux=_cl_aux,
               acc=_cl_acc, suction=_cl_suction, sep=_cl_sep)


def _m_aux(r):
    n = r['cases']['nominal']
    return ("- Drum + side exchanger: F (h_out − h_in) = Q_side; F_in = V_out at steady state (no liquid leaves).\n"
            "- One equilibrium stage between the drum liquid and the vapour leaving; at steady state everything that enters "
            "leaves as vapour, so y = z and T_drum = T_dew(z, P) (Peng–Robinson); the drum liquid is the dew-point liquid x(z, P) "
            f"(x_C3 {f(n['x_drum'][3], 4)} vs z_C3 {f(n['inlet']['z'][3], 4)}).\n"
            "- Holdup: dV_L/dt = v_L (L_in − L_boil): an integrator in the level; the drum valve upstream closes the balance.\n"
            f"- Phase checks: vapour free of liquid (Souders–Brown); liquid to the side exchanger subcooled by a {r['assumptions']['head_m']} m "
            f"head [ASUMSI]: {f(n['head_subcooling_K'], 2)} K ({f(n['head_dP_bar'], 3)} bar).")


def _cross(rows):
    for a, b in zip(rows, rows[1:]):
        if a['cold_end_approach_K'] > 0 >= b['cold_end_approach_K']:
            t = a['cold_end_approach_K'] / (a['cold_end_approach_K'] - b['cold_end_approach_K'])
            return a['R_over_F'] + t * (b['R_over_F'] - a['R_over_F'])
    return None


def _m_thermo(r):
    n = r['cases']['nominal']; sp = n['sep']; rc = n['recirculation']
    rows = '\n'.join(f"| {f(x['R_over_F'], 2)} | {f(x['T_channel_in_C'])} | {f(x['cold_end_approach_K'], 2)} |" for x in rc['rows'])
    return ("Reading (a), base:\n\n"
            "- F = V + L; F z_i = V y_i + L x_i; y_i = K_i(T, P, x, y) x_i (Peng–Robinson); F h_F = V h_V + L h_L (adiabatic, at the "
            f"valve-outlet state). Flash gas y = {zs(sp['y'])}, liquid x = {zs(sp['x'])}.\n"
            "- Core passages (exchanger, not the drum): F (h_out − h_in) = Q_section, outlet 10 K superheated (v10).\n"
            "- Holdup: dV_L/dt = v_L (L_in − L_out); L_in = (1 − β) F through the level valve, L_out = the liquid drawn by the core. "
            "At steady state L_out = L_in; the level is an integrator, closed by the level valve.\n"
            f"- Phase checks: flash gas free of liquid (Souders–Brown); liquid to the core distributor subcooled by a "
            f"{r['assumptions']['head_m']} m static head [ASUMSI] (no flashing before the distributor).\n\n"
            "Reading (b), thermosiphon:\n\n"
            "- Drum + channel: F (h_out − h_in) = Q_section; one equilibrium stage between the drum liquid and the vapour leaving, so "
            "at steady state y = z and T_drum = T_dew(z, P); the drum liquid is the dew-point liquid, richer in propane "
            f"(x_C3 {f(n['x_drum'][3], 4)} vs z_C3 {f(n['inlet']['z'][3], 4)}).\n"
            "- Recirculation check: drum liquid R (at T_dew) mixed adiabatically with the valve outlet F at the channel inlet. The "
            f"hot streams leave this section at {f(rc['T_hot_out_C'])} °C (v10), so the cold-end approach is that minus the channel "
            "inlet temperature:\n\n"
            "| R/F | Channel inlet T (°C) | Cold-end approach (K) |\n|---|---|---|\n" + rows + "\n\n"
            "R = 0 is the v10 profile. With recirculation the channel inlet warms towards the drum temperature and the cold-end "
            f"approach shrinks; it reaches zero at R/F ≈ {f(_cross(rc['rows']), 2)}. Beyond that the v10 duties and outlet "
            "temperatures are not reachable: the v10 profile needs once-through boiling (reading a) or a small circulation. "
            "The circulation rate itself needs the core geometry, which is not public. The vessel below is sized for reading (b), "
            "where the whole flow leaves through the vapour space (conservative for reading a, where only the flash gas does).")


def _m_acc(r):
    n = r['cases']['nominal']
    return ("- dM_L/dt = F_cond − F_liq (no level valve before it: high-pressure receiver of Jensen & Skogestad 2007, Fig. 3).\n"
            "- With a liquid level present, the condenser outlet is saturated liquid: P_cond = P_bub(z, Tsw). This is the state that "
            "v10's active constraint pr.cond holds (shadow price about 218 USD/h per bar, unit card); the receiver therefore "
            "keeps that constraint active by itself, without a controller.\n"
            "- Liquid line: a static head of " f"{r['assumptions']['head_m']} m [ASUMSI] subcools the outlet liquid by "
            f"{f(n['head_subcooling_K'], 2)} K before the subcooling in pc-ref (no vapour into the liquid line).\n"
            "- Inventory: M_tot = M_active + M_acc is fixed in a closed loop; the accumulator level is the measure of the loop "
            "charge (Jensen & Skogestad 2007, Rule 1–2).")


def _m_suction(r):
    n = r['cases']['nominal']
    return ("- In = out; liquid drain L = 0 when the inlet is superheated (checked in every case).\n"
            f"- Pressure dynamics of the vapour volume of this level: dP/dt = Z R T / V_gas (F_in − F_out), V_gas = {r['assumptions']['V_gas']} m³ "
            "(the emulator's buffer per pressure level, WS5) [ASUMSI], gain "
            f"{r['control']['kp_bar_s_per_mol_s']:.3e} bar/s per mol/s at the base; the compressor flow rises with P at a fixed speed, "
            "so the pressure is self-regulating (first order, §12).\n"
            "- Carry-over: vapour velocity below the Souders–Brown limit u_max = K √((ρ_L − ρ_V)/ρ_V), ρ_L of the dew-point liquid "
            f"({f(n['rhoL_drop'], 1)} kg/m³).")


def _m_sep(r):
    n = r['cases']['nominal']
    return ("- F = V + L; F z_i = V y_i + L x_i; y_i = K_i(T, P, x, y) x_i (Peng–Robinson fugacity equality); F h_F = V h_V + L h_L "
            "(adiabatic).\n"
            f"- Vapour y = {zs(n['y'])}; liquid x = {zs(n['x'])} (N2/C1/C2/C3).\n"
            "- Holdup: dV_L/dt = v_L (L_in − L_out); L_out goes to the shell liquid distributor without a valve of its own on the "
            "redrawn P&ID, so the level is set by the loop inventory (integrating, Rule 2 of Jensen & Skogestad 2007).\n"
            f"- Phase checks: vapour line free of liquid (Souders–Brown), liquid line not flashing: a {r['assumptions']['head_m']} m "
            f"head [ASUMSI] subcools the drum liquid by {f(n['head_subcooling_K'], 2)} K at the distributor inlet.")


MODEL = dict(thermo=_m_thermo, aux=_m_aux, acc=_m_acc, suction=_m_suction, sep=_m_sep)


def _ves_liquid(r):
    v = r['vessel']; n = r['cases']['nominal']; A = r['assumptions']
    vap = (f"| Vapour velocity / Souders–Brown limit (K = {A['K_h']} m/s, horizontal) | {f(v['u_nom_m_s'], 3)} / {f(v['umax_m_s'], 3)} m/s |\n"
           if v['umax_m_s'] else "| Vapour velocity | no vapour outlet (vent only) |\n")
    return ("Holdup and vessel [ASUMSI]. Liquid volume of the level span V_N = t_hold × Q_L with t_hold = "
            f"{A['t_hold_min']:.0f} min of liquid inflow (a common separator-design holdup of a few minutes; separator design guides "
            "such as Svrcek & Monnery 1993 tabulate holdup times by service, not checked at source here). Horizontal drum, L/D = "
            f"{A['LD']:.0f}, diameter the larger of the one that puts V_N below half height and the one that keeps the vapour at "
            "80 % of the Souders–Brown velocity over the half cross-section at the base:\n\n"
            "| Quantity | Value |\n|---|---|\n"
            f"| Liquid inflow Q_L (m³/s) | {f(n['QL_in'], 4)} |\n"
            f"| Liquid volume of the level span V_N (m³) | {f(v['V_N_m3'], 1)} |\n"
            f"| Diameter from the liquid / from the vapour (m) | {f(v['D_liq_m'], 2)} / {f(v['D_vap_m'], 2)} (sized by the {v['sized_by']}) |\n"
            f"| Vessel D × L (m), volume (m³) | {f(v['D_m'], 2)} × {f(v['L_m'], 2)}, {f(v['V_tot_m3'], 1)} |\n" + vap +
            f"| Time for the full liquid flow to empty the span (s) | {f(r['control']['span_empty_time_s'], 0)} |\n"
            f"| Self-regulating outflow time constant 2V/q (s): this volume / model/v10/results/dynamics.json (10 m³) | "
            f"{f(r['control']['tau_selfreg_this_volume_s'], 0)} / {f(r['control']['tau_selfreg_dynamics_json_s'], 1)} |\n\n"
            "A vapour-sized diameter above about 5 m means parallel drums in a real plant (one per core or core bank); the core "
            "arrangement is not public, so the size is given as one equivalent drum. The emulator (model/emulator, WS5) has no "
            "liquid holdup states: V_N is the value to use if drum levels are added there; dynamics.json used 10 m³, which gives "
            "the 34–96 s time constants stored there.")


def _ves_suction(r):
    v = r['vessel']; A = r['assumptions']
    return ("Vessel [ASUMSI]: vertical knock-out drum sized so that the base vapour velocity is 80 % of the Souders–Brown limit "
            f"(K = {A['K_sb']} m/s): D = {f(v['D_m'], 2)} m, cross-section {f(v['A_m2'], 2)} m², u = {f(v['u_nom_m_s'], 3)} m/s vs "
            f"u_max = {f(v['umax_m_s'], 3)} m/s, height 3D [ASUMSI]. The pressure dynamics use the emulator's {A['V_gas']} m³ for the "
            "level; §12 also gives them with this drum's vapour volume added.")


VESSEL = dict(thermo=_ves_liquid, aux=_ves_liquid, acc=_ves_liquid, sep=_ves_liquid, suction=_ves_suction)


def _case_table(r, cols):
    c = r['cases']
    out = ['| Case | J* (USD/h) | ' + ' | '.join(h for h, _ in cols) + ' |', '|---|---|' + '---|' * len(cols)]
    for k in ['nominal', 'Tsw9', 'Tsw15', 'feed-5', 'feed+5', 'feed-10', 'feed+10']:
        if k not in c: continue
        out.append(f"| {k} | {f(r['J_cases'][k], 1)} | " + ' | '.join(fn(c[k]) for _, fn in cols) + ' |')
    return '\n'.join(out)


def _dist_common(r, cols, text):
    return (text + "\n\nPlant disturbances (seawater 3 / 9 °C = v10 Tsw 9 / 15 °C, feed ±5 / ±10 %), every operating variable of "
            "the plant re-optimised (v10, valid = site flash agrees; J* equals the stored case results of "
            "model/v10/results/ws6/sens.json and equipment/tools/ws2b/runs/dist.json, see §11):\n\n" + _case_table(r, cols))


def _d_thermo(r):
    return _dist_common(r, [('P drum (bar a)', lambda c: f(c['P_drum_bar'], 3)), ('T drum (°C)', lambda c: f(c['T_drum_C'])),
                            ('F (mol/s)', lambda c: f(c['inlet']['F'], 1)), ('β in (%)', lambda c: f(100 * c['inlet']['beta'], 2)),
                            ('Q_section (MW)', lambda c: f(c['Q_v10_MW'], 3)), ('Q_L in (m³/s)', lambda c: f(c['QL_in'], 4))],
                        "Disturbances of the drum: its inlet flow (set by the duty of its channel), the inlet vapour fraction (set by the "
                        "subcooling of the PR liquid upstream) and the drum pressure (set by the PR compressor through the header).")


def _d_aux(r):
    return _dist_common(r, [('P drum (bar a)', lambda c: f(c['P_drum_bar'], 3)), ('T drum (°C)', lambda c: f(c['T_drum_C'])),
                            ('T liquid in (°C)', lambda c: f(c['liquid_in']['T_C'])), ('β in (%)', lambda c: f(100 * c['inlet']['beta'], 2)),
                            ('Side duty (MW)', lambda c: f(c['Q_side_MW'], 3))],
                        "Disturbances: the load of the users outside System 25 (held at the Table E.5 flow here), the PR liquid "
                        "temperature and the level pressure (set by the PR loop).")


def _d_acc(r):
    return _dist_common(r, [('P (bar a)', lambda c: f(c['inlet']['P_bar'], 3)), ('T (°C)', lambda c: f(c['inlet']['T_C'])),
                            ('F (mol/s)', lambda c: f(c['inlet']['F'], 1)), ('Subcooling (K)', lambda c: f(c['subcool_K'], 3)),
                            ('Q_L (m³/s)', lambda c: f(c['QL_in'], 4))],
                        "Disturbances: the condensed flow (PR circulation), the condenser outlet temperature (seawater) and the "
                        "PR inventory (make-up through FF-3, leaks, the PR sent to Systems 26/27).")


def _d_suction(r):
    return _dist_common(r, [('P (bar a)', lambda c: f(c['inlet']['P_bar'], 3)), ('T (°C)', lambda c: f(c['inlet']['T_C'])),
                            ('F (mol/s)', lambda c: f(c['inlet']['F'], 1)), ('Superheat (K)', lambda c: f(c['superheat_K'], 2)),
                            ('Q_V (m³/s)', lambda c: f(c['QV'], 2))],
                        "Disturbances: the vapour flow and its superheat from the evaporator, liquid carry-over in an upset.")


def _d_sep(r):
    return _dist_common(r, [('P (bar a)', lambda c: f(c['P_drum_bar'], 3)), ('T (°C)', lambda c: f(c['T_drum_C'])),
                            ('F (mol/s)', lambda c: f(c['inlet']['F'], 1)), ('β in (%)', lambda c: f(100 * c['beta'], 2)),
                            ('y_N2 / y_C1', lambda c: f(c['y'][0], 3) + ' / ' + f(c['y'][1], 3)), ('Q_L (m³/s)', lambda c: f(c['QL_in'], 4))],
                        "Disturbances: the loop flow and the let-down inlet state (set by the exchanger upstream), the drum pressure "
                        "(set by the loop compressor) and the loop inventory.")


DIST = dict(thermo=_d_thermo, aux=_d_aux, acc=_d_acc, suction=_d_suction, sep=_d_sep)


MV = dict(
    thermo=lambda r: (f"The level valve {r['definition']['valve']} upstream (equipment 28–31, WS2d) is the only handle on the drum. "
                      "In steady state its flow is fixed by the channel duty (all liquid that enters boils), so its opening is "
                      "used by the level loop and is not a steady-state degree of freedom."),
    aux=lambda r: ("The drum valve on its PR liquid feed (not drawn as a separate position on the redrawn P&ID; [ASUMSI] as for "
                   "td1–td4). In steady state its flow equals the side load, so it is used by the level loop only."),
    acc=lambda r: ("None of its own: no valve between the condenser and the receiver, and the liquid leaves through the level valves of "
                   "the thermosiphon drums. Inventory moves only through make-up (FF-3, equipment 12) and the PR outlets."),
    suction=lambda r: ("None of its own. The suction pressure is moved by the compressor (speed, WS2b); the drain valve is closed in "
                       "normal operation."),
    sep=lambda r: ("None of its own on the redrawn P&ID: the let-down valve upstream (" + r['definition']['valve'] + ") is used for "
                   "the loop (superheat or flow in Jensen & Skogestad 2006); the liquid leaves by gravity to the shell distributor. "
                   "The level moves only with the loop inventory (make-up through FF-1/FF-2, outlets)."),
)


def _cv_level(r):
    return ("Level of the drum (% of span) for the holdup; drum pressure and temperature as measurements for the loops around it "
            "(the PR level pressures are the CVs of the PR compressor, equipment 13–14).")


CV = dict(thermo=_cv_level, aux=_cv_level,
          acc=lambda r: "Accumulator level: the measure of the PR loop charge (slow inventory loop). Condenser outlet subcooling as a check (zero with a level present).",
          suction=lambda r: "Suction pressure (shared with the compressor loop), high liquid level as an alarm and trip, superheat at the inlet as a check.",
          sep=lambda r: "Level of the drum (loop charge); vapour fraction and vapour composition as measurements (the vapour carries the light component first).")


def OBJ(r):
    d = r['dof']
    return ("J_unit = 0: the drum has no cost of its own. Its steady state is set by its neighbours, and the holdup does not enter J "
            "(v10 has no holdup variable; Jensen & Skogestad 2009: a level with no steady-state effect is not a steady-state DOF). "
            "Check: the level model integrated to steady state at two level setpoints (40 % and 60 %) gives outlet flows that differ "
            f"by {d.get('d_flow_mol_s', 0.0):.1e} mol/s and ΔJ = 0. Steady-state DOF count: valve MVs {d['mv']} − holdups without "
            f"steady-state effect {d['holdup_without_ss_effect']} = {d['ss_dof']}"
            + (". Without a valve of its own the level is not even an independent variable: it follows the loop charge, which "
               "is fixed in a closed loop (Jensen & Skogestad 2007, Rules 1–2); the 40/60 % check stands for filling or draining "
               "this drum at constant active charge, which does not change operation (same paper, §2.2)." if d['mv'] == 0 and r['definition']['kind'] != 'suction' else '.')
            + "\n\n" + COMPTEXT(r))


def COMPTEXT(r):
    cs = r.get('composition_shift')
    if not cs: return ('The vapour has the loop composition, so the drum holdup does not shift the circulating composition either.')
    dz = cs['dz_per_pct_charge']
    big = max(range(4), key=lambda i: abs(dz[i]))
    return ("One caveat for the composition layer: the drum liquid differs from the loop composition (x = " + zs(cs['x_drum']) +
            " vs z = " + zs(cs['z_loop']) + "), so moving 1 % of the loop charge into this drum shifts the circulating composition "
            f"by Δz = {zs(dz)} (largest {['N2', 'C1', 'C2', 'C3'][big]}, {dz[big]:+.5f}). This is the mechanism of Jensen & Skogestad "
            "(2007), Remark 3 (two tanks of different composition), and it is a slow composition handle, not a steady-state DOF of "
            "the plant at fixed composition. The loop charge itself is not public." +
            (f" In reading (b) the drum holds the dew-point liquid ({zs(cs['x_drum_b'])}) and the shift is larger: "
             f"Δz = {zs(cs['dz_per_pct_charge_b'])} per 1 % of the charge." if cs.get('x_drum_b') else ''))


def _con_liq(r):
    A = r['assumptions']; v = r['vessel']
    return ("| Constraint | Value at the base | Limit | Margin |\n|---|---|---|---|\n"
            f"| Liquid residence time at normal level | {f(A['t_hold_min'], 1)} min | ≥ {A['t_min_min']} min [ASUMSI] | {f(A['t_hold_min'] - A['t_min_min'], 1)} min |\n"
            + (f"| Vapour velocity / Souders–Brown limit | {f(v['u_nom_m_s'] / v['umax_m_s'], 3)} | ≤ 1 | {f(1 - v['u_nom_m_s'] / v['umax_m_s'], 3)} |\n" if v['umax_m_s'] else '')
            + f"| Subcooling of the liquid outlet by the static head | {f(r['cases']['nominal']['head_subcooling_K'], 2)} K | > 0 | — |\n"
            "| Level within the span (25–75 % of volume) | 50 % | 0–100 % of span | 50 % of span |\n\n"
            "None of these enters the plant optimum: none is a constraint of v10, and none is active at any case of §9.")


def _con_suction(r):
    v = r['vessel']; n = r['cases']['nominal']
    return ("| Constraint | Value at the base | Limit | Margin |\n|---|---|---|---|\n"
            f"| Superheat at the inlet (no liquid into the compressor) | {f(n['superheat_K'], 2)} K | > 0 K (v10: ≥ 10 K) | {f(n['superheat_K'], 2)} K (0 K against the v10 bound) |\n"
            f"| Vapour velocity / Souders–Brown limit | {f(v['u_nom_m_s'] / v['umax_m_s'], 3)} | ≤ 1 | {f(1 - v['u_nom_m_s'] / v['umax_m_s'], 3)} |\n"
            "| Liquid level | 0 (dry) | below the high-level trip | — |\n\n"
            "The 10 K superheat is a v10 constraint (Jensen & Skogestad 2006) and is active at the evaporator outlet upstream; the drum "
            "itself adds no constraint to the plant optimum.")


CON = dict(thermo=_con_liq, aux=_con_liq, acc=_con_liq, sep=_con_liq, suction=_con_suction)


def FEAS(r):
    k = r['definition']['kind']
    if k == 'suction':
        cols = '| Case | P (bar a) | T (°C) | Superheat (K) | u / u_max | Dry | Pass |\n|---|---|---|---|---|---|---|'
        rows = [f"| {x['case']} | {f(x['P_bar'], 3)} | {f(x['T_C'])} | {f(x['superheat_K'], 2)} | {f(x['u_frac'], 3)} | "
                f"{'yes' if x['dry'] else 'no'} | {'yes' if x['ok'] else 'no'} |" for x in r['feasibility']]
    else:
        cols = '| Case | P (bar a) | T in (°C) | Phase in | β in (%) | Q_L (m³/s) | Residence time (min) | u / u_max | Head subcooling (K) | Pass |\n|---|---|---|---|---|---|---|---|---|---|'
        rows = [f"| {x['case']} | {f(x['P_bar'], 3)} | {f(x['T_C'])} | {x['phase_in']} | {f(100 * x['beta_in'], 2)} | {f(x['QL'], 4)} | "
                f"{f(x['t_res_min'], 2)} | {f(x['u_frac'], 3)} | {f(x['head_subcooling_K'], 2)} | {'yes' if x['ok'] else 'no'} |"
                for x in r['feasibility']]
    npass = sum(x['ok'] for x in r['feasibility'])
    return ("The drum has no steady-state DOF (§7), so there is no cost surface to draw. In its place: the feasibility of the drum "
            "over the disturbance set (seawater 3 / 6 / 9 °C as Tsw 9 / 12 / 15 °C, feed ±10 %), with the vessel fixed at its "
            f"base size. {npass}/{len(r['feasibility'])} cases pass.\n\n" + cols + '\n' + '\n'.join(rows))


def OPT(r):
    return ("No unit optimisation: with zero steady-state DOF the drum state at each case is the plant optimum of v10 (IPOPT on the "
            "whole plant, cases of §4). The drum adds no term to J and no active constraint.")


def VER(r):
    rows = []
    for c in ['nominal', 'Tsw9', 'Tsw15', 'feed-5', 'feed+5', 'feed-10', 'feed+10']:
        if c in r['J_cases']:
            js = r['stored_J'].get(c)
            rows.append(f"| {c} | {f(r['J_cases'][c], 2)} | {f(js, 2) if js is not None else '—'} | "
                        f"{(r['J_cases'][c] - js):+.3f} |" if js is not None else f"| {c} | {f(r['J_cases'][c], 2)} | — | — |")
    n = r['cases']['nominal']
    sid = r['definition'].get('sin', '').split(' ')[0]
    sm = SM.get(sid)
    extra = ''
    if sm and 'inlet' in n:
        extra = (f"\n\nInlet against the stream map ({sid}): T {f(n['inlet']['T_C'], 3)} vs {f(sm['T'], 3)} °C, P {f(n['inlet']['P_bar'], 4)} vs "
                 f"{f(sm['P'], 4)} bar a, F {f(n['inlet']['F'], 2)} vs {f(sm['F'], 2)} mol/s, vapour fraction "
                 f"{f(100 * n['inlet']['beta'], 3)} vs {f(100 * sm['vf'], 3)} %.")
    return ("The case states are re-solved v10 optima; J* agrees with the stored case results:\n\n"
            "| Case | J* here (USD/h) | J* stored | Difference |\n|---|---|---|---|\n" + '\n'.join(rows) + extra)


def _ctl_level(r, mode):
    c = r['control']; t, a = c['tight'], c['averaging']
    head = ("Level loop. Process seen by the controller: an integrator with delay, level' = k' (q_MV − q_load)(t − θ), "
            f"k' = 100 v_L / V_span = {c['kp_pct_s_per_mol_s']:.3e} % per s per mol/s of liquid, θ = {t['theta']} s [ASUMSI] (valve "
            "1.0 s + transmitter 0.5 s). SIMC for an integrating process (Skogestad 2003): Kc = 1/(k'(τc + θ)), τI = 4(τc + θ). "
            f"Tight: τc = θ. Averaging: the smallest gain that keeps the level within ±{c['ymax_pct']:.0f} % of span for a step of "
            f"10 % of the liquid flow (Δu0 = {f(c['du0_mol_s'], 1)} mol/s): Kc,min = |Δu0|/|Δymax| (Skogestad 2006), τc from it. "
            "Both were simulated for that step:\n\n"
            "| Tuning | τc (s) | Kc (mol/s per %) | τI (s) | Peak level deviation (% of span) | Time to peak (s) | Peak MV move / Δu0 | Settling to 5 % (s) |\n|---|---|---|---|---|---|---|---|\n"
            f"| Tight | {f(t['tauc'], 1)} | {f(t['Kc'], 2)} | {f(t['tauI'], 1)} | {f(t['sim']['y_peak'], 3)} | {f(t['sim']['t_peak_s'], 1)} | {f(t['sim']['u_peak_over_du'], 2)} | {f(t['sim']['t_settle_s'], 0)} |\n"
            f"| Averaging | {f(a['tauc'], 1)} | {f(a['Kc'], 2)} | {f(a['tauI'], 1)} | {f(a['sim']['y_peak'], 2)} | {f(a['sim']['t_peak_s'], 1)} | {f(a['sim']['u_peak_over_du'], 2)} | {f(a['sim']['t_settle_s'], 0)} |\n\n")
    return head + mode


def _ctl_thermo(r):
    return _ctl_level(r, "Choice: **tight** level control through " + r['definition'].get('valve', 'the drum valve') + ". The level sets the "
                      "static head that drives the thermosiphon circulation and the wetted height of the boiling channel, so a "
                      "steady level keeps the channel duty steady. The flow swings are passed upstream to the PR liquid line, where "
                      "the accumulator (equipment 44) absorbs them (Jensen & Skogestad 2007, Rule 2: the remaining levels must be "
                      "controlled). Averaging control would let the head drift by up to ±25 % of span and move the duty with it.")


def _ctl_acc(r):
    return _ctl_level(r, "Choice: **no fast level loop** (Jensen & Skogestad 2007, Rule 2: the largest liquid holdup of a closed cycle "
                      "need not be controlled, the total mass is fixed). The level floats and shows the PR charge. A slow "
                      "**averaging** inventory loop acts on the FF-3 make-up (equipment 12) or the PR outlet, with τc of hours rather "
                      "than the averaging τc above, because make-up also changes composition (CONTEXT §5: composition is a slow layer "
                      "above the SOC layer). The averaging row above is the fastest that the holdup volume needs; it is a bound, "
                      "not the recommended speed.")


def _ctl_aux(r):
    return _ctl_level(r, "Choice: **tight**, as for the thermosiphon drums td1–td4 (same equipment type under reading R2).")


def _ctl_sep(r):
    who = 'FF-2 (equipment 11)' if r['drum'] == 'sr-drum' else 'FF-1 (equipment 10)'
    return _ctl_level(r, "Choice: **averaging / floating level**. On the redrawn P&ID the drum has no valve of its own; the let-down "
                      "upstream serves the loop (superheat or flow), and this drum is the loop's largest free liquid holdup, so its "
                      "level shows the loop charge (Jensen & Skogestad 2007, Rule 2). The inventory loop acts slowly on the make-up "
                      f"{who} or a bleed. Tight control of this level with the let-down valve would take that valve from the loop "
                      "and pass every level move into the loop flow. The vapour of this drum is the light end of the loop "
                      f"(y_N2 {f(r['cases']['nominal']['y'][0], 3)}, y_C1 {f(r['cases']['nominal']['y'][1], 3)}): a vapour bleed here "
                      "removes the lightest component first, which is relevant for the composition layer (WS1).")


def _ctl_suction(r):
    c = r['control']; t, s = c['tight'], c['smooth']
    return ("Pressure loop (shared with the compressor, WS2b). Process: P' = k' (F_in − F_comp(t − θ)), k' = Z R T / V_gas = "
            f"{c['kp_bar_s_per_mol_s']:.3e} bar/s per mol/s (V_gas {r['assumptions']['V_gas']} m³, the emulator's buffer of this "
            "level). At a fixed speed the compressor draws a fixed suction volume [ASUMSI], so its molar flow rises with P: the "
            f"pressure is self-regulating, first order with τ = V_gas/Q_V = {f(c['tau_s'], 2)} s and gain K = P0/F0 = "
            f"{c['K_bar_per_mol_s']:.3e} bar per mol/s; a 10 % flow step ({f(c['du0_mol_s'], 1)} mol/s) moves P by "
            f"{f(c['open_loop_dP_bar'], 3)} bar without control. With the drum's own vapour volume added (vessel of §3) τ is "
            f"{f(c['tau_with_drum_s'], 1)} s. θ = {t['theta']} s [ASUMSI] (drive 1.0 s + transmitter 0.5 s). SIMC (Skogestad 2003): "
            "Kc = τ/(K(τc + θ)), τI = min(τ, 4(τc + θ)); tight τc = θ, smooth τc = 5θ [ASUMSI]. Simulated for the 10 % flow step:\n\n"
            "| Tuning | τc (s) | Kc (mol/s per bar) | τI (s) | Peak pressure deviation (bar) | Time to peak (s) | Peak MV move / Δu0 |\n|---|---|---|---|---|---|---|\n"
            f"| Tight | {f(t['tauc'], 1)} | {f(t['Kc'], 1)} | {f(t['tauI'], 2)} | {f(t['sim']['y_peak'], 4)} | {f(t['sim']['t_peak_s'], 1)} | {f(t['sim']['u_peak_over_du'], 2)} |\n"
            f"| Smooth | {f(s['tauc'], 1)} | {f(s['Kc'], 1)} | {f(s['tauI'], 2)} | {f(s['sim']['y_peak'], 4)} | {f(s['sim']['t_peak_s'], 1)} | {f(s['sim']['u_peak_over_du'], 2)} |\n"
            f"| Tight, drum volume added | {f(c['tight_with_drum']['tauc'], 1)} | {f(c['tight_with_drum']['Kc'], 1)} | {f(c['tight_with_drum']['tauI'], 2)} | {f(c['tight_with_drum']['sim']['y_peak'], 4)} | {f(c['tight_with_drum']['sim']['t_peak_s'], 1)} | {f(c['tight_with_drum']['sim']['u_peak_over_du'], 2)} |\n\n"
            "With the emulator's volume alone the suction volume is small against the flow (τ of a few seconds): the drive delay "
            "limits the loop and a flow upset shows in the pressure within seconds, with peaks above the 0.2 bar low-side noise of "
            "the SOC study. A knock-out drum of the size in §3 adds most of the vapour volume of the level and cuts the peak by an "
            "order of magnitude; the emulator's 42.4 m³ is therefore a fast (conservative) reading of the suction dynamics. The setpoint of the suction pressure is chosen in the compressor work (equipment 13–17); this "
            "drum adds the vapour volume and the liquid trip. The level has no loop: a high level alarm and a high-high trip of "
            "the compressor, with a manual drain.")


CTL = dict(thermo=_ctl_thermo, aux=_ctl_aux, acc=_ctl_acc, sep=_ctl_sep, suction=_ctl_suction)


# ======================================================================= summary tables
def _sum_common(r):
    A = r['assumptions']
    return [
        ['Equation of state', 'Peng–Robinson', 'Confirmed', 'Pak Risvan 28 Nov (CONTEXT §8); v10 choose("PR")'],
        ['Seawater range', '3 / 6 / 9 °C (v10 Tsw 9 / 12 / 15 °C)', 'Partial', 'thinkstep (2020) p. 51; 6 K cooler approach [ASUMSI] (PLAN §0)'],
        ['Feed disturbance', '±5 / ±10 %', 'Not yet', '[ASUMSI] disturbance set of the project (PLAN §0, equipment 13)'],
        ['Steady-state DOF of the drum', '0 (J_unit = 0)', 'Partial', SRC['DOF'] + '; check in §7'],
    ]


def _sum_liquid(r):
    A = r['assumptions']; v = r['vessel']; c = r['control']
    return [
        ['Normal liquid holdup time', f"{A['t_hold_min']:.0f} min of liquid inflow", 'Not yet', '[ASUMSI] separator-design practice (Svrcek & Monnery 1993, holdup by service; not checked at source)'],
        ['Normal liquid volume, vessel D × L', f"{f(v['V_N_m3'], 1)} m³, {f(v['D_m'], 2)} × {f(v['L_m'], 2)} m", 'Not yet', '[ASUMSI] computed from no. above, L/D 3'],
        ['Minimum residence time in any case', f"{A['t_min_min']} min", 'Not yet', '[ASUMSI]'],
        ['Souders–Brown coefficient, horizontal drum', f"{A['K_h']} m/s (vapour at ≤ 80 % of the limit at the base)", 'Not yet', '[ASUMSI] typical value for horizontal drums with a mesh pad'],
        ['Static head at the liquid outlet', f"{A['head_m']} m", 'Not yet', '[ASUMSI]'],
        ['Level-loop delay θ', f"{A['theta_level']} s", 'Not yet', '[ASUMSI] valve 1.0 s + transmitter 0.5 s'],
        ['SIMC tight tuning', f"Kc {f(c['tight']['Kc'], 2)} mol/s per %, τI {f(c['tight']['tauI'], 1)} s", 'Partial', SRC['SIMC']],
        ['Averaging tuning (±25 % span for a 10 % step)', f"Kc {f(c['averaging']['Kc'], 2)} mol/s per %, τI {f(c['averaging']['tauI'], 0)} s", 'Partial', SRC['SK06'] + '; ±25 % [ASUMSI]'],
        ['Feasibility over the disturbance set', f"{sum(x['ok'] for x in r['feasibility'])}/{len(r['feasibility'])} cases pass", 'Partial', 'v10 cases (equipment/tools/ws2e/runs/cases.json)'],
    ]


def _s_thermo(r):
    n = r['cases']['nominal']
    return ([['Inlet ' + r['definition']['sin'] + ': T, P, F, vapour fraction',
              f"{f(n['inlet']['T_C'])} °C, {f(n['inlet']['P_bar'], 3)} bar a, {f(n['inlet']['F'], 1)} mol/s, {f(100 * n['inlet']['beta'], 2)} %", 'Partial', SRC['v10']],
             ['Composition N2/C1/C2/C3', zs(n['inlet']['z']), 'Partial', 'Jensen (2003) Table E.1 converted (CONTEXT §9); fixed in v10'],
             ['Section duty booked to drum + channel', f"{f(n['Q_v10_MW'], 3)} MW", 'Partial', SRC['v10'] + '; VERIFY.md 2b'],
             ['Drum temperature (dew point of z)', f"{f(n['T_drum_C'])} °C", 'Partial', 'Peng–Robinson; drum gives saturated vapour (' + SRC['JS07'] + ')'],
             ['v10 outlet superheat', f"{f(n['superheat_v10_K'], 2)} K ({f(n['Q_superheat_MW'], 3)} MW of the duty)", 'Partial', SRC['JS06']],
             ['Drum liquid composition', zs(n['x_drum']), 'Partial', 'Peng–Robinson dew-point liquid'],
             ['Level loop MV', r['definition']['valve'] + ' (P&ID: level control valve)', 'Confirmed', 'redrawn P&ID src/pid.js ("Katup level control PR")']]
            + _sum_common(r) + _sum_liquid(r))


def _s_aux(r):
    n = r['cases']['nominal']
    return ([['Function', 'PR chiller for Systems 26/27 (reading R2)', 'Not yet', '[ASUMSI] ' + SRC['WS6']],
             ['Flow', f"{f(n['inlet']['F'], 1)} mol/s", 'Partial', SRC['J03'] + ' via ' + SRC['WS6']],
             ['Drum pressure, temperature', f"{f(n['P_drum_bar'], 3)} bar a, {f(n['T_drum_C'])} °C", 'Not yet', '[ASUMSI] level pressure of v10 ' + r['definition']['level']],
             ['Side duty (to saturated vapour)', f"{f(n['Q_side_MW'], 3)} MW", 'Not yet', 'computed under R2'],
             ['Cost of the load (both drums)', '+3.96 MW shaft, +517 USD/h (offset on J)', 'Partial', SRC['WS6']]]
            + _sum_common(r) + _sum_liquid(r))


def _s_acc(r):
    n = r['cases']['nominal']
    return ([['Inlet S13: T, P, F', f"{f(n['inlet']['T_C'])} °C, {f(n['inlet']['P_bar'], 3)} bar a, {f(n['inlet']['F'], 1)} mol/s", 'Partial', SRC['v10']],
             ['Subcooling at the condenser outlet', f"{f(n['subcool_K'], 3)} K (saturated)", 'Partial', SRC['JS07'] + ' §2.2.2; v10 pr.cond active'],
             ['Liquid density', f"{f(n['rhoL'], 1)} kg/m³", 'Partial', 'Peng–Robinson (site volume)'],
             ['Level control', 'floating; slow inventory loop on FF-3', 'Partial', SRC['JS07'] + ' Rule 2']]
            + _sum_common(r) + _sum_liquid(r))


def _s_suction(r):
    n = r['cases']['nominal']; v = r['vessel']; c = r['control']; A = r['assumptions']
    return ([['Inlet: T, P, F', f"{f(n['inlet']['T_C'])} °C, {f(n['inlet']['P_bar'], 3)} bar a, {f(n['inlet']['F'], 1)} mol/s", 'Partial', SRC['v10']],
             ['Superheat at the inlet', f"{f(n['superheat_K'], 2)} K", 'Partial', SRC['JS06'] + ' (v10 bound 10 K)'],
             ['Composition N2/C1/C2/C3', zs(n['inlet']['z']), 'Partial', 'CONTEXT §9; fixed in v10'],
             ['Vessel diameter', f"{f(v['D_m'], 2)} m (80 % of the Souders–Brown limit at the base)", 'Not yet', f"[ASUMSI] K = {A['K_sb']} m/s"],
             ['Vapour volume of the level', f"{A['V_gas']} m³", 'Not yet', SRC['WS5']],
             ['Pressure-loop delay θ', f"{A['theta_press']} s", 'Not yet', '[ASUMSI] as equipment 13, no. 19'],
             ['Pressure dynamics', f"first order, τ {f(c['tau_s'], 2)} s, K {c['K_bar_per_mol_s']:.3e} bar per mol/s", 'Not yet', '[ASUMSI] fixed suction volume flow at fixed speed; V_gas from WS5'],
             ['SIMC tight tuning', f"Kc {f(c['tight']['Kc'], 1)} mol/s per bar, τI {f(c['tight']['tauI'], 2)} s", 'Partial', SRC['SIMC']],
             ['Feasibility over the disturbance set', f"{sum(x['ok'] for x in r['feasibility'])}/{len(r['feasibility'])} cases dry with superheat ≥ 10 K", 'Partial', 'v10 cases']]
            + _sum_common(r))


def _s_sep(r):
    n = r['cases']['nominal']
    rows = [['Inlet ' + r['definition']['sin'].split(' ')[0] + ': T, P, F, vapour fraction',
             f"{f(n['inlet']['T_C'])} °C, {f(n['inlet']['P_bar'], 3)} bar a, {f(n['inlet']['F'], 1)} mol/s, {f(100 * n['beta'], 2)} %", 'Partial', SRC['v10']],
            ['Vapour / liquid flow', f"{f(n['V'], 1)} / {f(n['L'], 1)} mol/s", 'Partial', 'Peng–Robinson flash at the drum state'],
            ['Vapour y, liquid x (N2/C1/C2/C3)', zs(n['y']) + '; ' + zs(n['x']), 'Partial', 'Peng–Robinson flash'],
            ['Function of the drum', 'separator feeding the shell distributors', 'Partial', SRC['PAT']]]
    if r['drum'] == 'sr-drum':
        rows.append(['Receiver 25-VD-114 operating point', f"plant: about 3.1 barg (4.1 bar a), −157 °C; v10: {f(n['P_drum_bar'], 3)} bar a, {f(n['T_drum_C'])} °C",
                     'Partial', SRC['HAV'] + '; v10 sits at the 2 bar suction bound of Jensen & Skogestad (2006) (WS6 open item)'])
    return rows + _sum_common(r) + _sum_liquid(r)


SUMMARY = dict(thermo=_s_thermo, aux=_s_aux, acc=_s_acc, suction=_s_suction, sep=_s_sep)
