"""WS6 item 2: size of the PR service load that the redrawn P&ID sends to Systems 26/27 (line "PR ke sistem 26/27",
read as the duty behind pr-aux1/pr-aux2 in reading R2), first-order cost on v10.

Jensen (2003), Table E.5 (Statoil stream data, kg/h): PR liquid through NG1A(3) 1 606 918 and NG1B(3) 551 308;
PR evaporating in NG1A(1) 969 466 (MP level) and NG1B(1) 505 572 (LP level). The PR drawn off at the MP
temperature level is 1 606 918 - 551 308 = 1 055 610 kg/h, of which 969 466 boil in NG1A: 86 144 kg/h leave the
precooler at the MP level; at the LP level 551 308 - 505 572 = 45 736 kg/h. Together 131 880 kg/h (8.2 %).

Estimate [ASUMSI]: that PR boils in the side users at the MP and LP pressure and returns to the matching
suction as vapour in the state of the v10 suction, so it costs the v10 specific compression work of its level:
MP vapour w_HP = W_PR2 / (F_pr1 + F_pr2); LP vapour w_LP + w_HP with w_LP = W_PR1 / F_pr2. Pressures, efficiency and
the rest of the plant stay at the regime optimum; the cost follows J/W of the optimum (fixed production,
CONTEXT 10: dJ/J = dW/W). The subcooling of the extra liquid in pc-ref is not counted.

    cd model/v10 && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -I ws6_praux.py
Results: results/ws6/praux.json.
"""
import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np
import loops, plant
from composition import srk
from basis import choose, ROOT

if __name__ == '__main__':
    choose('PR')
    p0, m0, r0 = loops.start()
    W = {k: float(m0.val(m0.W[k])) / 1e6 for k in m0.W}            # MW (shaft)
    F = r0['F']
    Mpr = float(np.array(srk.MW) @ np.asarray(r0['z']['pr']))      # g/mol
    w_hp = W['PR2'] / (F['pr1'] + F['pr2'])                         # MW per mol/s
    w_lp = W['PR1'] / F['pr2']
    kgh = dict(MP=1606918 - 551308 - 969466, LP=551308 - 505572)
    n = {k: v / 3600 / Mpr * 1000 for k, v in kgh.items()}         # mol/s
    dW = n['MP'] * w_hp + n['LP'] * (w_lp + w_hp)                  # MW shaft
    J_per_MW = r0['J'] / r0['W_MW']
    motor_pr = (W['PR1'] + W['PR2'] + dW) / plant.MOTOR
    out = dict(method=__doc__, W_MW=W, F_mol_s=F, M_pr=Mpr, kg_h=kgh, mol_s=n,
               w_hp_MJ_per_mol=w_hp, w_lp_MJ_per_mol=w_lp, dW_MW=dW, J_per_MW=J_per_MW, dJ=dW * J_per_MW,
               fraction_of_PR_liquid=(kgh['MP'] + kgh['LP']) / 1606918,
               pr_motor_MWe_base=r0['motors'][0], pr_motor_MWe_with_load=motor_pr,
               pr_motor_limit_MWe=float(plant.limit()[0]))
    (ROOT / 'results' / 'ws6').mkdir(parents=True, exist_ok=True)
    (ROOT / 'results' / 'ws6' / 'praux.json').write_text(json.dumps(out, indent=1, default=float) + '\n')
    print({k: v for k, v in out.items() if k != 'method'})
