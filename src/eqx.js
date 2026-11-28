/* Per-equipment model equations, parameters with sources, model units for the in/out table, plausibility.
   Tokens in text: [KEY] → numbered citation from the Sources page, [assumed] → assumption marker.
   All equations are steady state: every accumulation term d(·)/dt is zero. */
(function (root) {
  const EQX = {
    compressor: {
      eqs: [
        'Mass: F<sub>in</sub> = F<sub>out</sub> = F (steady state, no accumulation)',
        'Isentropic outlet: s(T<sub>1</sub>, P<sub>1</sub>, z) = s(T<sub>2s</sub>, P<sub>2</sub>, z) → h<sub>2s</sub> (P–S flash) [SVNA]',
        'Real outlet: h<sub>2</sub> = h<sub>1</sub> + (h<sub>2s</sub> − h<sub>1</sub>) / η<sub>s</sub> [SVNA]',
        'Shaft power: W = F · (h<sub>2</sub> − h<sub>1</sub>); outlet temperature from a P–H flash at (P<sub>2</sub>, h<sub>2</sub>)',
        'Suction constraint: T<sub>1</sub> − T<sub>dew</sub>(P<sub>1</sub>, z) ≥ 10 K'
      ],
      params: [
        ['Isentropic efficiency η<sub>s</sub>', '0.90', '[JS2006]'],
        ['Suction superheat', '10 K', '[JS2006]'],
        ['Low pressure, all cycles', '2.0 bar', '[JS2006]'],
        ['PR: medium / high pressure', '6.45 / 15.03 bar', '[JS2006]'],
        ['LR: high pressure', '20.58 bar', '[JS2006]'],
        ['SR: intermediate / high pressure', '28.38 / 56.99 bar', '[JS2006]'],
        ['Motor and drive efficiency', '1.0 (losses not included)', '[assumed]']
      ],
      units: ['pr1', 'pr2', 'lr', 'sr1', 'sr2'],
      plaus: 'Total 10.86 MW at 1 kmol/s against 10.896 MW in the paper [JS2006]. Scaled to Hammerfest (×11.7) this is about 127 MW of compression, the plant figure [OGJ2007]. η<sub>s</sub> = 0.90 is at the optimistic end for large centrifugal machines [assumed]; a lower value raises every power and discharge temperature in proportion.'
    },
    swcooler: {
      eqs: [
        'Energy: Q = F · (h<sub>in</sub> − h<sub>out</sub>), h<sub>out</sub> = h(T<sub>out</sub>, P<sub>in</sub> − ΔP<sub>sw</sub>, z)',
        'Maximum cooling (active): T<sub>out</sub> = T<sub>sw</sub> + approach, seawater flow fully open [JS2006]',
        'PR full condensation: P<sub>h,PR</sub> − ΔP<sub>sw</sub> ≥ P<sub>bubble</sub>(T<sub>out</sub>, z<sub>PR</sub>)',
        'Whole plant: Σ Q<sub>sw</sub> = Σ W + F<sub>NG</sub>(h<sub>feed</sub> − h<sub>LNG</sub>) (checked on the Stream map)'
      ],
      params: [
        ['Refrigerant outlet temperature', '11 °C', '[JS2006]'],
        ['Pressure drop, seawater coolers', '0.5 bar', '[JS2006]'],
        ['Seawater temperature range used on the Method page', '4–18 °C', '[assumed]']
      ],
      units: ['swPR', 'swLR', 'swSRic', 'swSRac'],
      plaus: 'The PR condensers carry 18.7 of the 24.2 MW rejected: the PR loop lifts the heat from both precoolers to seawater. Arctic seawater is the reason the MFC plant can use three mixed refrigerants instead of propane precooling [LINDE].'
    },
    pfhe: {
      eqs: [
        'Per core and level: Σ<sub>hot j</sub> F<sub>j</sub>(h<sub>j,in</sub> − h<sub>j,out</sub>) = F<sub>PR,core</sub>(h<sub>PR,out</sub> − h<sub>PR,valve</sub>)',
        'Valve before the core is isenthalpic: h<sub>PR,valve</sub> = h<sub>PR,liquid in</sub>',
        'PR outlet: T<sub>PR,out</sub> = T<sub>dew</sub>(P<sub>level</sub>, z<sub>PR</sub>) + 10 K',
        'Split by duty: F<sub>PR,NG</sub> = F<sub>PR,level</sub> · Q<sub>NG</sub> / (Q<sub>NG</sub> + Q<sub>refrigerants</sub>)',
        'Feasibility: ΔT(Q) = T<sub>hot</sub>(Q) − T<sub>cold</sub>(Q) > 0 at every Q (composite curves, 60 points)'
      ],
      params: [
        ['NG outlet, MP level', '−17.3 °C (paper: 255.9 K)', '[JS2006]'],
        ['NG outlet, LP level', '−51.5 °C (paper: 221.7 K)', '[JS2006]'],
        ['Pressure drop, hot streams', '0.5 bar per exchanger', '[JS2006]'],
        ['Pressure drop, boiling refrigerant', '0.2 bar', '[JS2006]'],
        ['PR composition C₂ / C₃', '0.377 / 0.623', '[JS2006]'],
        ['Core type', 'Brazed aluminium plate-fin', '[CHART]']
      ],
      units: ['NGPC-MP', 'RPC-MP', 'NGPC-LP', 'RPC-LP'],
      plaus: 'The NG precooler at LP level has a 0.39 K pinch: feasible, but a real core needs a few kelvin for a finite area [assumed]. Moving the LP-level NG outlet temperature up is one of the decisions the optimiser has; this pinch will bind there.'
    },
    lchx: {
      eqs: [
        'Tube side (3 streams cooled): Q = F<sub>NG</sub>Δh<sub>NG</sub> + F<sub>LR</sub>Δh<sub>LR</sub> + F<sub>SR</sub>Δh<sub>SR</sub>, all leaving at the same temperature [JS2006]',
        'Shell side: Q = F<sub>LR</sub>(h<sub>LR,return</sub> − h<sub>LR,after JT</sub>), with h<sub>LR,after JT</sub> = h<sub>LR,tube out</sub>',
        'LR flow follows from this balance: F<sub>LR</sub> = (F<sub>NG</sub>Δh<sub>NG</sub> + F<sub>SR</sub>Δh<sub>SR</sub>) / (Δh<sub>shell</sub> − Δh<sub>LR,tube</sub>)',
        'LR return: T = T<sub>dew</sub>(2 bar, z<sub>LR</sub>) + 10 K; feasibility ΔT(Q) > 0'
      ],
      params: [
        ['NG / tube outlet temperature', '−74.9 °C (paper: 196.1 K = −77.1 °C)', '[JS2006]'],
        ['LR composition C₁ / C₂ / C₃', '0.045 / 0.860 / 0.095 (paper 0.040 / 0.830 / 0.130; within 0.035 of it, every approach positive with SRK)', '[JS2006]'],
        ['LR high / low pressure', '20.58 / 2.0 bar', '[JS2006]'],
        ['Exchanger type', 'Spiral (coil)-wound, Linde, built for Snøhvit', '[OGJ2007]']
      ],
      units: ['LCHX'],
      plaus: 'Coil-wound exchangers do the liquefaction in most LNG plants [AIRPROD]; Linde built the Snøhvit ones [OGJ2007]. Minimum approach 0.97 K is tight for a design but consistent with the paper, which optimises exchanger outlet temperatures freely.'
    },
    schx: {
      eqs: [
        'Tube side (2 streams cooled): Q = F<sub>NG</sub>Δh<sub>NG</sub> + F<sub>SR</sub>Δh<sub>SR</sub>',
        'Shell side: Q = F<sub>SR</sub>(h<sub>SR,return</sub> − h<sub>SR,after expansion</sub>)',
        'Product specification (active): T<sub>LNG</sub> = −155 °C [JS2006]',
        'SR return: T = T<sub>dew</sub>(2 bar, z<sub>SR</sub>) + 10 K; feasibility ΔT(Q) > 0'
      ],
      params: [
        ['LNG outlet', '−155 °C, ≈ 59.5 bar (paper: 55.1 bar)', '[JS2006]'],
        ['SR composition N₂ / C₁ / C₂', '0.062 / 0.506 / 0.432 (paper 0.046 / 0.530 / 0.425)', '[JS2006]'],
        ['SR intermediate / high pressure', '28.38 / 56.99 bar', '[JS2006]']
      ],
      units: ['SCHX'],
      plaus: 'N₂ is in the SR only to keep the low pressure at 2 bar at −157 °C [JS2006]. The SR compressor is the largest consumer (5.1 MW of 10.9): subcooling from −75 to −155 °C is where refrigeration is most expensive.'
    },
    jtvalve: {
      eqs: [
        'Isenthalpic: h<sub>out</sub> = h<sub>in</sub> (no work, no heat) [SVNA]',
        'Outlet pressure: P<sub>out</sub> = P<sub>low</sub> + ΔP<sub>cold</sub>',
        'Outlet state from a P–H flash; vapour fraction β from Rachford–Rice: Σ<sub>i</sub> z<sub>i</sub>(K<sub>i</sub> − 1)/(1 + β(K<sub>i</sub> − 1)) = 0 [RR]',
        'Inlet must be liquid only (checked): β<sub>in</sub> = 0'
      ],
      params: [
        ['Pressure after valve', 'P<sub>low</sub> + 0.2 bar', '[JS2006]'],
        ['K-values', 'SRK fugacity ratios, K<sub>i</sub> = φ<sub>i</sub><sup>L</sup>/φ<sub>i</sub><sup>V</sup>', '[SOAVE]']
      ],
      units: ['lvMP', 'lvLP', 'jtLR', 'jtSR'],
      plaus: 'Vapour fractions after the valves are 1–6 %: every refrigerant is subcooled before it is expanded, so most of it is still liquid and boils in the exchanger. That is the purpose of passing the refrigerants through the colder cores first.'
    },
    drum: {
      eqs: [
        'Total: F = V + L; component: F z<sub>i</sub> = V y<sub>i</sub> + L x<sub>i</sub>',
        'Equilibrium: y<sub>i</sub> = K<sub>i</sub>(T, P, x, y) x<sub>i</sub>, from equal fugacities (SRK) [SOAVE]',
        'Vapour fraction β = V/F from Rachford–Rice [RR]; adiabatic: h<sub>F</sub>F = h<sub>V</sub>V + h<sub>L</sub>L',
        'Steady state: level and pressure constant, dM/dt = F<sub>in</sub> − F<sub>out</sub> = 0. The dynamic version keeps this term and is needed only for tuning the level controllers.'
      ],
      params: [
        ['Separator pressure (LR, SR)', '2.2 bar', '[JS2006]'],
        ['Vessel holdup, level setpoints', 'not needed at steady state', '[assumed]']
      ],
      units: [],
      special: 'separators',
      plaus: 'In a coil-wound exchanger the separated vapour and liquid are fed through separate distributors to the shell so the bundle is wetted evenly; the two phases then boil together [AIRPROD].'
    },
    takeoff: {
      eqs: [
        'Ratio law: F<sub>make-up</sub> = r · F<sub>wild</sub> (wild = refrigerant circulation, measured) [SEBORG]',
        'One valve per ratio, on the make-up line; a flow controller moves it to meet r · F<sub>wild</sub> [SEBORG]',
        'Steady state: make-up = losses. Composition view used in the model: z<sub>loop</sub> = (1 − r) z<sub>loop,0</sub> + r z<sub>source</sub>, r = fraction of the inventory replaced',
        'Every phase limit (superheat, condensation, pinch) is recomputed with the new z<sub>loop</sub>'
      ],
      params: [
        ['FF-1 source: NG at the liquefaction SWHE inlet', 'feed composition N₂ / C₁ / C₂ / C₃ 0.0275 / 0.888 / 0.057 / 0.0275', '[JS2006]'],
        ['FF-2 source: NG at the subcooling SWHE inlet', 'same composition (no separation in the model NG path)', '[JS2006]'],
        ['FF-3 source: System 27 (nitrogen removal), liquefied product without N₂', '0 / 0.913 / 0.059 / 0.028 (feed with N₂ taken out)', '[STATOIL25]'],
        ['Base-case ratios r', '0 / 0 / 0', '[assumed]'],
        ['Outlet that keeps each loop inventory constant (vent / bleed)', 'to be identified on the drawing', '[assumed]']
      ],
      units: [],
      special: 'ratio',
      plaus: 'Composition is one of Jensen &amp; Skogestad’s 13 optimisation degrees of freedom (9 compositions) but is kept fixed in operation [JS2006]. The ratio controllers are the plant’s handle on it.'
    },
    expander: {
      eqs: ['h<sub>out</sub> = h<sub>in</sub> − η(h<sub>in</sub> − h<sub>out,s</sub>); W = F(h<sub>in</sub> − h<sub>out</sub>) [SVNA]'],
      params: [['Expander efficiency', '0.80', '[assumed]'], ['SR expander in the base case', 'off (JT valve takes the full drop)', '[JS2006]']],
      units: [],
      plaus: 'The LNG expander sits after the model boundary. The SR expander is a toggle on the Model page.'
    },
    gtg: {
      eqs: [
        'Electric demand: W<sub>el</sub> = Σ W<sub>comp</sub> / η<sub>drive</sub> − W<sub>expanders</sub> − P<sub>grid</sub>, P<sub>grid</sub> = 0',
        'Fuel: Q<sub>fuel,LHV</sub> = W<sub>el</sub> / η<sub>GT</sub>; Q<sub>fuel,HHV</sub> = 1.109 · Q<sub>fuel,LHV</sub>',
        'CO₂: ṁ<sub>CO₂</sub> = EF · Q<sub>fuel,HHV</sub>'
      ],
      params: [
        ['Gas-turbine efficiency η<sub>GT</sub> (LM6000, simple cycle)', '0.40 (data sheet 39.3–41.3 %)', '[GELM6000]'],
        ['HHV / LHV', '1.109', '[ETB]'],
        ['Emission factor EF', '53.06 kg CO₂ / MMBtu (HHV)', '[EPA]'],
        ['Gas price', '9 USD / MMBtu', '[assumed]'],
        ['EU allowance price', '86.69 EUR / t', '[PLATTS]'],
        ['Exchange rate', '1.10 USD / EUR', '[FX]']
      ],
      units: [],
      plaus: 'Five LM6000PD units of about 43 MW each power the whole plant [GE2004]; our 127 MW compression estimate fits inside that with margin for utilities.'
    }
  };
  root.EQX = EQX;
})(typeof window !== 'undefined' ? window : globalThis);
