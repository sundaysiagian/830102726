/* Equipment knowledge base: physics, inputs/outputs, constraints, phase behaviour. */
(function (root) {
  const EQ = {
    compressor: {
      title: 'Refrigerant compressors',
      count: '5 casings: PR (LP + HP casing), LR (1), SR (2 stages with intercooler)',
      what: 'A centrifugal compressor raises the pressure of the refrigerant vapour that left the exchangers, so the refrigerant can later reject heat to seawater at a temperature above the seawater temperature. It is where almost all of the plant\'s purchased energy goes in.',
      physics: [
        'Steady-flow energy balance: shaft power W = F·(h₂ − h₁). For an ideal (isentropic) machine s₂ = s₁; the real machine needs more work: h₂ = h₁ + (h₂ₛ − h₁)/η, with η the isentropic efficiency (90 % in Jensen & Skogestad).',
        'Work grows with the pressure ratio P₂/P₁ and with the suction temperature. A lower suction pressure (colder evaporation) or a higher discharge pressure (warmer seawater) both cost power.',
        'The impeller only tolerates vapour. Liquid droplets erode the blades, which is why every suction has a knock-out drum and why the vapour must arrive superheated.',
        'At Hammerfest the compressors are driven by electric motors (an all-electric LNG plant). The P&ID shows a speed controller (SC) and a power controller (JC) on every motor.'
      ],
      inputs: ['Superheated vapour from the suction drum (T₁, P₁, flow F, composition z)', 'Shaft power from the electric motor (speed is the manipulated input)'],
      outputs: ['Hot, high-pressure vapour (T₂, P₂) to the seawater cooler', 'Electrical power demand → fuel burnt in the gas turbines → cost and CO₂ in J'],
      constraints: [
        ['Superheat at suction ≥ 10 K (+ margin)', 'Keeps the suction vapour away from its dew point so no liquid forms on the impeller. In Jensen & Skogestad this is active in all 4 suctions.'],
        ['Surge limit (minimum flow at a given head)', 'Below it the flow reverses periodically and damages the machine; anti-surge recycle valves protect it. Not in our steady-state model yet.'],
        ['Stonewall / choke (maximum flow)', 'Flow cannot exceed the sonic limit in the impeller.'],
        ['Maximum speed and motor power rating', 'Mechanical limit and the power island capacity (5 × ~43 MW ISO gas turbines for the whole plant).'],
        ['Maximum discharge pressure and temperature', 'Design pressure of the casing and the seawater cooler.']
      ],
      phase: 'Vapour in and vapour out. The discharge is far above its dew point, so cooling it first removes superheat (desuperheating) and only then can it condense.',
      calc: 'compressor'
    },
    swcooler: {
      title: 'Seawater coolers and condensers',
      count: '6 on the sheet: feed gas cooler, PR condenser (2 in series), LR cooler, SR intercooler and aftercooler',
      what: 'Shell-and-tube exchangers that reject the heat pumped by the refrigeration cycles into seawater. Seawater temperature at Melkøya is the heat sink of the whole plant, so it decides how hard the compressors must work.',
      physics: [
        'Energy balance: Q = F·(h_in − h_out), and h_out is fixed by the outlet temperature T_out ≈ T_sw + approach.',
        'The precooling refrigerant (ethane/propane) is condensed here. A mixture condenses over a temperature range from its dew point to its bubble point at the given pressure.',
        'To leave fully liquid at T_out, the PR pressure must be at least its bubble pressure at T_out. That is why the condensing pressure follows the seawater temperature.',
        'LR and SR only cool here and stay vapour. They are far too light to condense at seawater temperature; they condense later in the precooling and liquefaction exchangers.'
      ],
      inputs: ['Hot compressor discharge (vapour)', 'Seawater at T_sw (a disturbance: Barents Sea temperature changes with season)'],
      outputs: ['PR: saturated or subcooled liquid at T_sw + approach', 'LR, SR: cooled vapour at T_sw + approach', 'Heat to the sea'],
      constraints: [
        ['T_out ≥ T_sw + minimum approach', 'Heat can only flow from hot to cold.'],
        ['PR leaves fully condensed (h_out ≤ h_bubble)', 'Two-phase PR at the exchanger inlet would starve the thermosiphon drums. This ties PR high pressure to seawater temperature.'],
        ['Maximum seawater flow (pump capacity)', 'Jensen & Skogestad treat “maximum cooling” as active at 4 locations.'],
        ['Tube vibration and fouling', 'Hammerfest had many shutdowns from tube failures in the novel seawater exchangers (flow-induced vibration).']
      ],
      phase: 'PR: superheated vapour → dew point → two-phase → bubble point → liquid. LR/SR: vapour → cooler vapour.',
      calc: 'seawater'
    },
    pfhe: {
      title: 'Precooling heat exchangers (brazed aluminium plate-fin)',
      count: '2 cores on the sheet: NG precooler and refrigerant precooler (LR + SR), each served by an MP and an LP thermosiphon drum',
      what: 'Cools the feed gas and the two colder refrigerants from seawater temperature to about −50 °C, using the precooling refrigerant boiling at two pressure levels.',
      physics: [
        'Each hot stream releases Q = F·(h_in − h_out). The boiling PR absorbs the same Q (energy balance per exchanger).',
        'Two separate cores at Hammerfest: the NG precooler (NG only) and the refrigerant precooler (LR, SR and PR liquid). The model splits the PR flow between them by duty and checks each pinch separately.',
        'Two pressure levels (MP ≈ 6.5 bar, LP ≈ 2 bar in Jensen & Skogestad) give two boiling temperature ranges. This follows the cooling curve of the gas more closely than one level, so less temperature difference is wasted.',
        'Thermosiphon drums: liquid PR flows by gravity from the drum into the core, partly boils, and the two-phase mixture rises back to the drum. The level-control valve that fills the drum is where the pressure drops: it works as the JT valve.',
        'Temperature difference along the exchanger: ΔT(Q) = T_hot(Q) − T_cold(Q). Its minimum (the pinch) must stay positive everywhere, not only at the ends.'
      ],
      inputs: ['Hot: feed gas, PR liquid, LR vapour, SR vapour (all at ≈ T_sw)', 'Cold: PR from the MP and LP drums'],
      outputs: ['NG at ≈ −50 °C to the liquefaction SWHE', 'LR partly or fully condensed, SR partly condensed', 'MP and LP PR vapour to the compressor suction drums'],
      constraints: [
        ['Minimum approach ΔT_min > 0 along the whole exchanger', 'A temperature cross makes the specified duty impossible. In practice a few kelvin are needed for a finite area.'],
        ['PR vapour superheat ≥ 10 K at the exchanger outlet', 'Protects the compressor (see compressors).'],
        ['Maximum temperature difference between streams', 'Brazed aluminium cores crack under large local thermal stress.'],
        ['Drum levels between limits', 'Too low: dry core; too high: liquid carried to the compressor.']
      ],
      phase: 'NG: gas cools; at about −50 °C and 60 bar its heaviest components start to condense (our SRK model gives ≈ 4 % liquid at −51.5 °C). In the plant the scrub column removes them here; in our model the feed is taken as already scrubbed. LR condenses, SR partly condenses, PR boils.',
      calc: 'hx:PCHX1|PCHX2'
    },
    lchx: {
      title: 'Liquefaction SWHE (spiral-wound)',
      count: '1 on the sheet (left box with purple, red and yellow coils)',
      what: 'Liquefies the precooled gas from about −50 °C to about −80 °C at about 60 bar. The liquefaction refrigerant (LR) boils on the shell side; NG, LR and SR flow in the tube bundles.',
      physics: [
        'Spiral-wound exchanger: many tubes wound around a core, shell-side refrigerant falls as a film and evaporates.',
        'LR loop inside the exchanger: LR is subcooled in its own tube bundle, flashed in the JT valve, separated in the drum, and both phases are fed to the top of the shell where they boil while flowing down. This is a self-refrigerating loop.',
        'At 60 bar the gas is above its cricondenbar, so it does not boil or condense at one temperature; its enthalpy drops continuously and its density rises from gas-like to liquid-like.'
      ],
      inputs: ['Precooled NG (yellow) at ≈ −52 °C, 96 % vapour', 'LR liquid and SR (two-phase/liquid) from precooling', 'LR after the JT valve to the shell side'],
      outputs: ['Liquefied NG at ≈ −75 °C (gold) to the subcooling SWHE', 'SR subcooled to ≈ −80 °C', 'Evaporated LR to the LR suction drum'],
      constraints: [
        ['ΔT_min > 0 along the exchanger', 'Published Jensen & Skogestad compositions give a −2.3 K cross with our SRK model; the base case moves LR/SR compositions within ±0.1 so every approach is positive (0.97 K here).'],
        ['LR superheat ≥ 10 K at the shell outlet', 'Compressor protection.'],
        ['Separator level', 'Feeds liquid and vapour to the shell distributor in the right ratio.']
      ],
      phase: 'LR: liquid → (JT) two-phase ≈ 4 % vapour → boils → superheated vapour. NG: dense gas → dense liquid.',
      calc: 'hx:LCHX'
    },
    schx: {
      title: 'Subcooling SWHE (spiral-wound)',
      count: '1 on the sheet (right box with red and yellow coils)',
      what: 'Subcools the liquefied gas from about −80 °C to −155 °C so that very little flashes when the pressure is let down to storage.',
      physics: [
        'Same construction as the liquefaction exchanger. The subcooling refrigerant (N₂/methane/ethane) is subcooled in its tube bundle, expanded in the liquid expander (and JT bypass), separated, and boils on the shell side.',
        'The colder the LNG leaves, the less gas flashes later (end flash, outside our boundary), but the more work the SR compressor needs.'
      ],
      inputs: ['NG2 at ≈ −80 °C', 'SR from the liquefaction exchanger', 'SR after expander/JT to the shell side'],
      outputs: ['LNG product: subcooled liquid at −155 °C, the model boundary', 'Evaporated SR to the SR suction drum'],
      constraints: [
        ['T_LNG ≤ −155 °C', 'Product specification at the outlet (active constraint: colder costs power, warmer gives too much flash).'],
        ['ΔT_min > 0', 'Feasibility of the exchanger.'],
        ['SR superheat ≥ 10 K', 'Compressor protection.']
      ],
      phase: 'SR: liquid → two-phase after expansion → boils from about −156 °C → superheated vapour at about −81 °C.',
      calc: 'hx:SCHX'
    },
    jtvalve: {
      title: 'JT (choke) valves and level-control valves',
      count: '4 JT functions in the model (MP PR, LP PR, LR, SR) + bypass valves around both expanders',
      what: 'A valve drops the refrigerant pressure without taking work out. The liquid partly flashes to vapour and its temperature falls to the boiling temperature at the new pressure. This is where the refrigeration effect is created.',
      physics: [
        'Isenthalpic: h_out = h_in (no work, negligible heat loss).',
        'The outlet is found by a P–h flash: at the lower pressure, solve for T and vapour fraction β so that the enthalpy equals the inlet enthalpy.',
        'The more subcooled the liquid entering, the smaller β after the valve and the more liquid is left to boil in the exchanger.'
      ],
      inputs: ['Subcooled refrigerant liquid (T, P_high)', 'Valve opening (a degree of freedom)'],
      outputs: ['Cold two-phase refrigerant at P_low (T falls to the bubble/boiling temperature)'],
      constraints: [
        ['Opening 0–100 %', 'Saturates; at Hammerfest the drum level controllers move these valves.'],
        ['Liquid at the inlet', 'Vapour at the inlet gives a poor refrigeration effect and unstable flow.']
      ],
      phase: 'Liquid → two-phase. Example from the nominal point: LR from −77.1 °C, 18.6 bar to 2.2 bar gives −82.1 °C and 4 % vapour.',
      calc: 'valve'
    },
    expander: {
      title: 'Liquid expanders with generators (SR and LNG)',
      count: '2 on the sheet: SR expander (red) and LNG expander (gold), each with a generator (G) and a parallel JT bypass valve',
      what: 'A hydraulic turbine replaces part of the pressure drop of a valve. It takes work out of the liquid, so the liquid leaves colder and with less flash than after a valve, and the generator returns electricity.',
      physics: [
        'Isentropic expansion with efficiency η: h_out = h_in − η·(h_in − h_out,s). Recovered power W = F·(h_in − h_out).',
        'Compared with a valve (h_out = h_in), lower outlet enthalpy means a lower vapour fraction after expansion.',
        'This is one of the practical differences from the academic MFC model of Jensen & Skogestad, which uses valves only.'
      ],
      inputs: ['Subcooled liquid at high pressure', 'Speed / load set by the generator'],
      outputs: ['Liquid (little flash) at lower pressure', 'Electrical power to the plant grid'],
      constraints: [
        ['Outlet stays mostly liquid', 'Vapour inside the turbine reduces efficiency and can damage it; the bypass valve takes the rest of the pressure drop.'],
        ['Speed limits', 'Generator and bearing limits.']
      ],
      phase: 'Liquid → liquid with a small vapour fraction. The LNG expander sits after our model boundary; the SR expander is a toggle (off in the base case, the JT valve takes the full drop).',
      calc: 'expander'
    },
    drum: {
      title: 'Drums: accumulator, thermosiphon drums, separators, suction drums',
      count: 'PR accumulator, 4 PR thermosiphon drums, 2 PR side units, 3 compressor suction drums, LR and SR separators',
      what: 'Vessels where vapour and liquid separate by gravity. They hold inventory, set the phase that leaves each nozzle and protect equipment.',
      physics: [
        'Material balance: F·z = L·x + V·y, and vapour and liquid leave in equilibrium (same T, P, equal fugacities).',
        'The liquid level is an integrating variable: inflow − outflow changes the level. It must be controlled (the level controllers on the P&ID).',
        'The refrigerant inventory (charge) sits mostly in these drums. Jensen & Skogestad count 3 “active charge” degrees of freedom.'
      ],
      inputs: ['Two-phase or liquid refrigerant'],
      outputs: ['Saturated vapour (top)', 'Saturated liquid (bottom)'],
      constraints: [
        ['Level between low and high alarms', 'Low: gas blow-by; high: liquid carry-over to compressors.'],
        ['Suction drums: no liquid to compressor', 'Last protection before the impeller.']
      ],
      phase: 'Splits a two-phase stream into its equilibrium vapour and liquid.',
      calc: null
    },
    nru: {
      title: 'Nitrogen removal column (NRU) and end flash',
      count: 'Packed column at about 1.3 bar and −158 °C (readout on the P&ID), reboiler heated by LNG, end-flash gas exchanger',
      what: 'After the expander the LNG is at low pressure. Nitrogen is the most volatile component, so it flashes off first. The column strips nitrogen from the LNG so that the product meets the sales specification, and the nitrogen-rich gas goes to fuel.',
      physics: [
        'Low-pressure flash: at 1.3 bar the LNG boils at about −160 °C; the vapour is rich in N₂ and methane.',
        'The reboiler uses the warmer incoming LNG as heat source (heat integration) to boil the bottom liquid and strip more N₂.',
        'The end-flash gas is warmed against itself (cold recovery) and sent to the fuel gas system. This connects the cold end of the plant to the gas turbines: flash gas that is burnt is not sold.',
        'Our model treats this as a single equilibrium flash (simplification).'
      ],
      inputs: ['Subcooled LNG from the expander'],
      outputs: ['LNG product to storage', 'N₂-rich end-flash gas to fuel gas / compression (system 27)'],
      constraints: [
        ['N₂ content of the LNG within the sales specification', 'Exact limit not on the drawing; to confirm.'],
        ['End-flash gas ≤ fuel gas demand', 'Excess flash gas has to be recompressed or flared.']
      ],
      phase: 'Subcooled liquid → boiling liquid at 1.3 bar; vapour rich in N₂.',
      calc: 'expander'
    },
    scrub: {
      title: 'Scrub column (heavy-hydrocarbon removal)',
      count: 'Column with reboiler, reflux drum and pumps (brown lines)',
      what: 'Removes the heavier hydrocarbons that would freeze or that are sold as condensate/LPG. It lies outside the System 25 scope modelled here and is shown greyed for orientation.',
      physics: ['Distillation at about 60 bar between the two precooling passes. The overhead is the light gas (yellow) that enters liquefaction.'],
      inputs: ['Partly condensed precooled feed'],
      outputs: ['Light gas to liquefaction', 'Condensate to fractionation (system 26/27)'],
      constraints: [['Outside the modelled scope', 'The feed to System 25 is taken as already scrubbed.']],
      phase: 'Two-phase distillation.',
      calc: null
    },
    takeoff: {
      title: 'Ratio controls: refrigerant make-up',
      count: '3 ratio controllers (FF), one valve each: NG → LR at the liquefaction SWHE, NG → SR at the subcooling SWHE, System 27 → PR on the precooling line',
      what: 'A flow-fraction (ratio) controller keeps the make-up flow proportional to the refrigerant circulation: setpoint F_make-up = r · F_refrigerant. The measured flow is the “wild” flow; the controller moves one valve, on the make-up line. Make-up replaces refrigerant lost through seals and vents and is how operations move the loop composition, which the academic model treats as a fixed design choice.',
      physics: [
        'Mixing: the new loop composition is z_new = (1 − r)·z_ref + r·z_gas, where r is the fraction of the loop inventory replaced.',
        'The gas is methane-rich, so adding it lowers the bubble and dew temperatures of the refrigerant at a given pressure (a lighter mixture).',
        'A lighter refrigerant boils colder at the same pressure but needs a higher pressure to condense: every phase limit (superheat, full condensation, approach temperature) moves with r.'
      ],
      inputs: ['FF-1: NG at the liquefaction SWHE inlet; FF-2: NG at the subcooling SWHE inlet; FF-3: System 27 make-up (C₂/C₃ from fractionation, composition to confirm)', 'Ratio setpoint r', 'Measured refrigerant circulation (wild flow)'],
      outputs: ['Refrigerant loop with a shifted composition'],
      constraints: [
        ['Composition bounds', 'Each mole fraction may move within ±0.1 of its base value. A ±0.01 box is too tight: 3 of 5 coordinates end on its edge.'],
        ['Phase limits move with composition', 'Recompute superheat, condensing pressure and pinch every time r changes.']
      ],
      phase: 'Shifts the whole phase envelope of the refrigerant. Try it on the Phase behaviour page.',
      calc: 'takeoff'
    },
    gtg: {
      title: 'Power island: gas-turbine generators and motors',
      count: '5 GE LM6000PD gas turbines, 43 MW each at ISO (outside System 25); electric motors on every compressor',
      what: 'The compressors are driven by electric motors. Today the electricity comes from five gas turbines on Melkøya that burn the plant\'s own gas. Grid power from the mainland (Snøhvit Future, electric operation from 2030) is set to zero in the base case.',
      physics: [
        'Fuel needed: Q_fuel,LHV = W_el / η_GT. LM6000-class turbines reach about 39–41 % (LHV) in simple cycle at ISO conditions.',
        'Gas is bought and sold on a higher-heating-value (HHV) basis in MMBtu: Q_fuel,HHV = 1.109·Q_fuel,LHV, and 1 MWh = 3.412 MMBtu.',
        'CO₂ from burning natural gas: 53.06 kg per MMBtu (HHV). This is paid through the EU ETS (Norway exempted ETS installations from its domestic CO₂ tax from March 2026).',
        'Expander generators return power, which reduces the fuel burnt.'
      ],
      inputs: ['Own fuel gas (including end-flash gas)', 'Air'],
      outputs: ['Electricity to motors', 'CO₂ in the exhaust', 'Hot-oil heat recovery for process heat'],
      constraints: [
        ['Available power (5 units, ambient-dependent)', 'Jensen & Skogestad test a power cap of 90–100 %.'],
        ['Grid import = 0 in the base case', 'Mainland supply is limited.']
      ],
      phase: '—',
      calc: 'econ'
    }
  };
  const ORDER = ['compressor', 'swcooler', 'pfhe', 'lchx', 'schx', 'jtvalve', 'drum', 'takeoff', 'expander', 'gtg'];
  root.CONTENT = { EQ, ORDER };
})(typeof window !== 'undefined' ? window : globalThis);
