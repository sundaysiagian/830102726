"""Precooler NG1A + NG1B, steps 4-8: responses to the MVs and disturbances, objective, constraints.

Objective (step 7), plant scale:
  J = W_PR(P_MP, P_LP) + k_down * (T2 - T2_ref)        [W]
  W_PR   precooling compressor: LP vapour P_LP -> P_MP, mixed with MP vapour, -> 25 bar, isentropic 90 %
  k_down price of the NG1B outlet temperature for liquefaction + subcooling:
         (heat per K carried DOWNSTREAM out of NG1B) / (COP of the LR + SR cycles)
         = 2.103 MW/K / 2.254 = 933 kW/K   [first-order Taylor term, as k_plant for the seawater cooler]
         Corrected 8 Dec 2026. The numerator counts only the streams that cross into NG2
         (NG, LR, SR): PR's hot side ends at NG1B (LAST['pr'] = 2 in optim/mfc/mfc.py), so it
         carries nothing downstream. The divisor counts the same streams: the duty the
         downstream exchangers actually handle, (Q_LCHX + Q_SCHX) / (W_LR + W_SR), not an
         NG-only duty. The earlier 1782 kW/K paired an all-streams numerator (PR included)
         with an NG-only divisor; no self-consistent pairing reaches it (all/all 933,
         NG-only/NG-only 575).
Run: python steps4_8.py
"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import precooler as P

K = 273.15
HERE = os.path.dirname(os.path.abspath(__file__))
T2_REF = -53.0
K_DOWN = 933e3 * 0.90 / 0.75   # 933 kW/K at the J&S 90 % efficiency; at Jensen 2003's 75 %: 1120 kW/K
PLANT_JSON = os.path.join(HERE, '..', 'results', 'downstream_Tng2_plant.json')


def cost_T2(T2):
    """W. Full-plant cost of T2 (optim/mfc, fitted), zero at T2_REF; linear K_DOWN if the fit is missing."""
    if os.path.exists(PLANT_JSON):
        v = json.load(open(PLANT_JSON))
        return float(np.polyval(v['coef_MW'], T2 - v['T_ref_C'])) * 1e6
    return K_DOWN * (T2 - T2_REF)


def k_down_from_full_model(SB):
    """k_down from optim/mfc/results/op.json, numerator and divisor over the same streams.

    Only NG, LR and SR cross from NG1B into NG2; PR's hot side ends at NG1B. The divisor is
    the duty those downstream exchangers actually handle per unit of downstream work."""
    op_file = os.path.join(HERE, '..', '..', '..', 'optim', 'mfc', 'results', 'op.json')
    op = json.load(open(op_file))
    W_down = op['W']['LR'] + op['W']['SR1'] + op['W']['SR2']
    Q_down = op['Q']['LCHX'] + op['Q']['SCHX']
    cop = Q_down / (W_down * P.ETA_JS / P.ETA)      # optim/mfc works at 90 %; the basis is 75 %
    Tin = {'NG': -27 + K, 'PR': -21 + K, 'LR': -21 + K, 'SR': -21 + K}
    carried = ('NG', 'LR', 'SR')                      # PR does not continue past NG1B
    mcp = (SB.H_hot(-52.5 + K, Tin, only=carried) - SB.H_hot(-53.5 + K, Tin, only=carried))
    return mcp / cop, cop, mcp


def evaluate(SA, SB, UA_A, UA_B, Pm, Pl, **kw):
    a, b = P.operate(SA, SB, Pm, Pl, UA_A, UA_B, **kw)
    if a is None or b is None:
        return None
    W, info = P.pr_power(a, b, Pm, Pl)
    T1, T2 = a['Tout'] - K, b['Tout'] - K
    return dict(T1=T1, T2=T2, W=W / 1e6, J=(W + cost_T2(T2)) / 1e6, J_lin=(W + K_DOWN * (T2 - T2_REF)) / 1e6,
                F_MP=a['mc'] * 3.6, F_LP=b['mc'] * 3.6, T_dis=info['T_dis'])


def fmt(r):
    return 'infeasible' if r is None else (f"T1 {r['T1']:7.2f} C  T2 {r['T2']:7.2f} C  W {r['W']:6.2f} MW  J {r['J']:6.2f} MW (linear {r['J_lin']:6.2f})  "
                                          f"PR MP {r['F_MP']:5.0f} t/h  PR LP {r['F_LP']:4.0f} t/h")


if __name__ == '__main__':
    SA, SB = P.Stage('A'), P.Stage('B')
    UA_A, UA_B = SA.design()['UA'], SB.design()['UA']
    kd, cop, mcp = k_down_from_full_model(SB)
    print(f"UA: NG1A {UA_A/1e6:.3f}, NG1B {UA_B/1e6:.3f} MW/K;  k_down = {mcp/1e6:.3f} MW/K / COP {cop:.3f} = {kd/1e3:.0f} kW/K")
    print("Nominal:", fmt(evaluate(SA, SB, UA_A, UA_B, 8.7e5, 3.3e5)))
    for eta in (0.90, 0.75, 0.70):
        a, b = P.operate(SA, SB, 8.7e5, 3.3e5, UA_A, UA_B)
        W, info = P.pr_power(a, b, 8.7e5, 3.3e5, eta)
        print(f"  compressor efficiency {eta}: W {W/1e6:.2f} MW, discharge {info['T_dis']:.1f} C (Table E.5: 76 C)")
    print("MV 1, P_MP (P_LP 3.3 bar):")
    for Pm in (7.7, 8.2, 8.7, 9.2, 9.7):
        print(f"  {Pm:4.1f} bar: " + fmt(evaluate(SA, SB, UA_A, UA_B, Pm * 1e5, 3.3e5)))
    print("MV 2, P_LP (P_MP 8.7 bar):")
    for Pl in (2.0, 2.5, 2.9, 3.3, 3.7, 4.1):
        print(f"  {Pl:4.1f} bar: " + fmt(evaluate(SA, SB, UA_A, UA_B, 8.7e5, Pl * 1e5)))
    print("Disturbances (pressures nominal):")
    for lab, kw in (('throughput 90 %', dict(scale=0.9)), ('throughput 110 %', dict(scale=1.1)),
                    ('all hot inlets 10 C', dict(T_in=10.0)), ('all hot inlets 14 C', dict(T_in=14.0)),
                    ('PR liquid in 10 C', dict(T_in_pr=10.0)), ('PR liquid in 16 C', dict(T_in_pr=16.0))):
        print(f"  {lab:20s}: " + fmt(evaluate(SA, SB, UA_A, UA_B, 8.7e5, 3.3e5, **kw)))
