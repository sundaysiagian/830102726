"""Verheyleweghen (2015) two-stage propylene refrigeration cycle, steady state.
Line-by-line port of reference/verheyleweghen-2015-matlab/Original/Original_SteadyState/SS_model.m
to CasADi. y = [u (3); x (38)], 41 variables, 38 equations (6 derivatives set to 0 + 32 residuals).
Variable order and names follow the MATLAB file exactly."""
import casadi as ca

U_NAMES = ['N', 'XV1', 'FCP3']
X_NAMES = ['H1', 'H2', 'T3', 'W1', 'W2', 'W4',
           'T1', 'T2', 'PA', 'TA', 'TC', 'TD', 'HH1', 'HH2', 'WV1', 'WV2', 'XV2', 'XV3',
           'L1', 'L2', 'L3', 'P1', 'P2', 'P3', 'TP1O', 'TP2O', 'TP3O', 'FG1', 'FG2', 'FG3',
           'FL2', 'FL3', 'FL4', 'TB', 'PTH1', 'PTH2', 'Q1', 'Q2']
NAMES = U_NAMES + X_NAMES
IDX = {n: i for i, n in enumerate(NAMES)}

U0 = [1.0, 0.355612, 348.0]  # SS_init_u.m
X0 = [1.117982E6, 4.347168E5, 310.842, 1934.69, 630.168, 526.521,   # SS_init_x.m
      222.486, 268.474, 3.84945, 291.760, 359.871, 310.842, 7574.36, 8951.01, 35.0968, 23.4576, 0.66247, 0.73245,
      3.1, 1.1, 7.085, 0.883654987841408, 5.070104271470663, 15.385558898601653,
      2.259140730949896e+02, 2.779674765318184e+02, 3.085006399364720e+02,
      3.027199259360120, 1.335098297645051, 4.362297557005171,
      3.027199259360120, 4.362297557005171, 4.362297557005171,
      2.846334106435063e+02, 2.897784557586991e+02, 5.325813792750275e+02,
      1.034396541656729e+03, 59.158970746175093]

P = dict(  # SS_init_params.m
    W=6500, V1=20, V2=3.393, V3=18.85, VC=4.15,
    C11=1.9928, C12=16791, C13=8756.4, C21=0.45615, C22=10296, C23=2956.2, C24=0.816051, C25=0.27585,
    E11=6.47E-5, E12=0.353, E13=7.101E-4, E14=6.5963, E21=4.098E-5, E22=0.364, E23=1.121E-3, E24=12.445,
    LAM1=(9.802E-9, -1.053E-6, 0.001381), LAM2=(2.223E-8, -7.145E-6, 0.002129), LAM3=(6.736E-8, -3.349E-5, 0.00598),
    PHI1=(-1.115653785185266E-5, 0.003869991483971, 0.659220459377467),
    PHI2=(0.414607511696639, -0.898851421515544, 0.004316778331929, -0.029680863703624, 0.002581535259452, -7.916965454791605E-6),
    PHI3=(-2.437079326095500E-5, 0.011121262139455, -0.344907274735881),
    ZET1=(1.26898, 734.198), ZET2=(1.41275, 698.814), ZET3=(1.75257, 592.804),
    DEL1=(2.18222, 84.2375), DEL2=(2.40251, 29.8187), DEL3=(2.81837, -91.3762), DEL4=(2.81837, -91.3762),
    U1A1=146.066, U2A2=5.5479, U3A3=420.643, CV1=3.39814, CV2=2.233338, CV3=1.85435,
    FCP1=111.394, FCP2=24.32, TP1I=235.2, TP2I=280.4, TP3I=303.0,
    A=9.0825, B=1807.53, C=26.15, R=8.314, MW=42.081, G=9.81,
    C1=18.479424911751948, C2=0.007270343051175, C3=23.438998780670026, C4=0.001429363603578,
    C5=-11.095379346410985, C6=0.019414066400671, L1sp=3.1, L2sp=1.1)


def residuals(y, p=P):
    v = {n: y[i] for i, n in enumerate(NAMES)}
    N, XV1, FCP3 = v['N'], v['XV1'], v['FCP3']
    H1, H2, T3, W1, W2, W4 = (v[k] for k in ['H1', 'H2', 'T3', 'W1', 'W2', 'W4'])
    T1, T2, PA, TA, TC, TD, HH1, HH2, WV1, WV2, XV2, XV3 = (v[k] for k in ['T1', 'T2', 'PA', 'TA', 'TC', 'TD', 'HH1', 'HH2', 'WV1', 'WV2', 'XV2', 'XV3'])
    L1, L2, L3, P1, P2, P3, TP1O, TP2O, TP3O = (v[k] for k in ['L1', 'L2', 'L3', 'P1', 'P2', 'P3', 'TP1O', 'TP2O', 'TP3O'])
    FG1, FG2, FG3, FL2, FL3, FL4, TB, PTH1, PTH2, Q1, Q2 = (v[k] for k in ['FG1', 'FG2', 'FG3', 'FL2', 'FL3', 'FL4', 'TB', 'PTH1', 'PTH2', 'Q1', 'Q2'])
    R, MW, G = p['R'], p['MW'], p['G']
    # algebraic relations
    Z1 = p['PHI1'][0] * T1**2 + p['PHI1'][1] * T1 + p['PHI1'][2]
    a, b, c, d, e, f = p['PHI2']
    Z2 = a + b * PA / 10 + c * TB + d * (PA / 10)**2 + e * PA / 10 * TB + f * TB**2
    Z3 = p['PHI3'][0] * TD**2 + p['PHI3'][1] * TD + p['PHI3'][2]
    HS1 = HH1 / N**2.19
    FG1S = N**1.56 * (p['C11'] * HS1 - p['C12']) / (HS1 - p['C13'])
    HS2 = HH2 / N**2.11
    TX = p['C21'] / ca.tan((p['C22'] - HS2) / p['C23'])
    FG3S = N**1.79 * (p['C24'] + p['C25'] * ca.log(ca.sqrt(TX**2 + 1) - TX))
    lin = lambda k, T: p[k][0] * T + p[k][1]
    HFG1, HFG2, HFG3 = lin('ZET1', T1), lin('ZET2', T2), lin('ZET3', TC)
    HFL2, HFL3, HFL4 = lin('DEL2', T2), lin('DEL3', T3), lin('DEL4', TD)
    HW1V, HW1L, HW2V, HW2L = lin('ZET1', T1), lin('DEL1', T1), lin('ZET2', T2), lin('DEL2', T2)
    A1, A2, A3 = ca.exp(-p['U1A1'] / p['FCP1']), ca.exp(-p['U2A2'] / p['FCP2']), ca.exp(-p['U3A3'] / FCP3)
    QC = FCP3 * (p['TP3I'] - TP3O)
    cp = lambda T: p['C1'] + p['C2'] * T * (p['C3'] + p['C4'] * T * (p['C5'] + p['C6'] * T))
    ETA1 = p['E11'] * HS1 + p['E12'] - 10**(p['E13'] * HS1 - p['E14'])
    CPI1, CPO1 = cp(T1), cp(TA)
    GAM1 = 0.5 * (CPI1 / (CPI1 - R) + CPO1 / (CPO1 - R)); POL1 = ETA1 * GAM1 / (GAM1 - 1)
    ETA2 = p['E21'] * HS2 + p['E22'] - 10**(p['E23'] * HS2 - p['E24'])
    CPI2, CPO2 = cp(TB), cp(TC)
    GAM2 = 0.5 * (CPI2 / (CPI2 - R) + CPO2 / (CPO2 - R)); POL2 = ETA2 * GAM2 / (GAM2 - 1)
    WL1, WL2 = W1 - WV1, W2 - WV2
    W3 = p['W'] - W1 - W2 - W4
    HL1, HV1, HL2, HV2 = WL1 * HW1L, WV1 * HW1V, WL2 * HW2L, WV2 * HW2V
    q = lambda k, T: p[k][0] * T**2 + p[k][1] * T + p[k][2]
    VF1, VF2, VF3 = q('LAM1', T1), q('LAM2', T2), q('LAM3', TD)
    V1G, V2G, V4G = p['V1'] - WL1 * VF1, p['V2'] - WL2 * VF2, p['V3'] + p['VC'] - W3 * VF3
    VG1, VG2, VG4 = V1G / WV1, V2G / WV2, V4G / W4
    # derivatives (zero at steady state)
    dx = [HFL2 * FL2 - HFG1 * FG1 + Q1,
          HFL3 * FL3 - HFL2 * FL2 - HFG2 * FG2 + Q2,
          FL4 * (TD - T3) / W3,
          FL2 - FG1,
          FL3 - FL2 - FG2,
          FG3 - FL4]
    Ant = lambda T: ca.exp(p['A'] - p['B'] / (T - p['C']))
    res = [H1 - HL1 - HV1, H2 - HL2 - HV2, FG3 - FG1 - FG2,
           TA - T1 * (PA / P1)**(1 / POL1), TC - TB * (P3 / PA)**(1 / POL2),
           P3 - Z3 * R * TD / (MW * VG4 * 100),
           HH1 - POL1 * (R * 1000 / (G * MW)) * (TA - T1), HH2 - POL2 * (R * 1000 / (G * MW)) * (TC - TB),
           P1 - Z1 * R * T1 / (MW * VG1 * 100), P2 - Z2 * R * T2 / (MW * VG2 * 100),
           p['L1sp'] - L1, p['L2sp'] - L2,
           L1 - WL1 * VF1, L2 - WL2 * VF2, L3 - W3 * VF3,
           P1 - Ant(T1), P2 - Ant(T2), P3 - Ant(TD),
           TP1O - ((1 - A1) * T1 + A1 * p['TP1I']), TP2O - ((1 - A2) * T2 + A2 * p['TP2I']), TP3O - ((1 - A3) * TD + A3 * p['TP3I']),
           FG1 - FG1S * MW * P1 * 100 / (T1 * R * Z1), FG2 - XV1 * p['CV1'] * ca.sqrt(P2 - PA),
           FG3 - FG3S * MW * PA * 100 / (TB * R * Z2),
           FL2 - XV2 * p['CV2'] * ca.sqrt(P2 - P1), FL3 - XV3 * p['CV3'] * ca.sqrt(P3 - P2),
           FL4 + QC / (HFG3 - HFL4), TB - (TA * FG1 + T2 * FG2) / (FG1 + FG2),
           PTH1 - 0.5 * FG1 * (CPO1 + CPI1) * (TA - T1) / MW, PTH2 - 0.5 * FG3 * (CPO2 + CPI2) * (TC - TB) / MW,
           Q1 - p['FCP1'] * (p['TP1I'] - TP1O), Q2 - p['FCP2'] * (p['TP2I'] - TP2O)]
    return ca.vertcat(*dx, *res)
