/* Snøhvit System 25 (liquefaction) simplified flowsheet (Statoil drawing, SAT a.s, rev 0).
   Layout follows the original sheet (coordinates in a 1820 x 1340 frame).
   Equipment carries descriptive ids.
   Each element: eq = equipment page it opens; st = model state key used for live T/P on hover. */
(function (root) {
  const L = []; // lines
  const E = []; // equipment
  const T = []; // text labels
  const ln = (cls, pts, o = {}) => L.push(Object.assign({ cls, pts }, o));
  const eq = (type, id, x, y, o = {}) => E.push(Object.assign({ type, id, x, y }, o));
  const tx = (x, y, s, o = {}) => T.push(Object.assign({ x, y, s }, o));

  // ---------- Feed (left). Scrub column removed from scope: feed goes straight to liquefaction ----------
  ln('feed', [[60, 268], [235, 268], [235, 300]], { name: 'Dry feed gas from pretreatment', st: 'feed', arrow: true });
  eq('cooler', 'feed-sw', 235, 318, { eq: 'swcooler', name: 'Feed gas seawater cooler' });
  ln('feed', [[235, 336], [235, 572]], { name: 'Feed gas to NG precooler', st: 'feed', arrow: true });
  ln('feed', [[235, 670], [235, 780], [450, 780], [450, 1065], [735, 1065], [735, 1012]], { name: 'Precooled NG to liquefaction SWHE tube side', st: 'ng2', arrow: true, key: 'ng1line' });
  tx(60, 255, 'Dry feed gas');
  // ---------- Precooling cycle (blue) ----------
  eq('pfhe', 'pc-ng', 215, 570, { w: 75, h: 100, eq: 'pfhe', name: 'NG precooler (plate-fin, two PR pressure levels)' });
  eq('pfhe', 'pc-ref', 470, 570, { w: 150, h: 100, eq: 'pfhe', name: 'Refrigerant precooler (plate-fin): cools LR and SR' });
  eq('drumV', 'td1', 312, 555, { eq: 'drum', name: 'PR thermosiphon drum, MP level (NG precooler)', h: 50 });
  eq('drumV', 'td2', 318, 690, { eq: 'drum', name: 'PR thermosiphon drum, LP level (NG precooler)', h: 50 });
  eq('drumV', 'td3', 640, 560, { eq: 'drum', name: 'PR thermosiphon drum, MP level (refrigerant precooler)', h: 50 });
  eq('drumV', 'td4', 628, 690, { eq: 'drum', name: 'PR thermosiphon drum, LP level (refrigerant precooler)', h: 50 });
  eq('valve', 'lv1', 280, 560, { eq: 'jtvalve', name: 'PR level-control valve (MP), acts as JT valve' });
  eq('valve', 'lv2', 282, 700, { eq: 'jtvalve', name: 'PR level-control valve (LP), acts as JT valve' });
  eq('valve', 'lv3', 609, 560, { eq: 'jtvalve', name: 'PR level-control valve (MP), acts as JT valve' });
  eq('valve', 'lv4', 603, 700, { eq: 'jtvalve', name: 'PR level-control valve (LP), acts as JT valve' });
  eq('drumH', 'pr-acc', 665, 215, { eq: 'drum', name: 'PR accumulator (condensed precooling refrigerant)' });
  eq('auxhx', 'pr-aux1', 485, 360, { eq: 'drum', name: 'PR flash drum with side exchanger (function to confirm)' });
  eq('auxhx', 'pr-aux2', 635, 360, { eq: 'drum', name: 'PR flash drum with side exchanger (function to confirm)' });
  eq('cooler', 'pr-c1', 1035, 185, { eq: 'swcooler', name: 'PR seawater desuperheater/condenser (1)' });
  eq('cooler', 'pr-c2', 800, 185, { eq: 'swcooler', name: 'PR seawater condenser (2)' });
  eq('drumV', 'pr-sd-mp', 965, 395, { eq: 'drum', name: 'PR suction drum, MP', h: 60 });
  eq('drumV', 'pr-sd-lp', 965, 555, { eq: 'drum', name: 'PR suction drum, LP', h: 60 });
  eq('comp', 'pr-k1', 1112, 625, { eq: 'compressor', name: 'PR compressor, LP casing', pw: 'pr1', below: true });
  eq('comp', 'pr-k2', 1152, 625, { eq: 'compressor', name: 'PR compressor, MP/HP casing', pw: 'pr2' });
  eq('motor', 'pr-m', 1062, 650, { eq: 'gtg', name: 'Electric motor with speed (SC) and power (JC) control' });
  // liquid distribution
  ln('pr', [[640, 232], [615, 232], [615, 310], [455, 310], [455, 345]], { name: 'Condensed PR from accumulator', st: 'prLiq', arrow: true });
  ln('pr', [[615, 310], [615, 345]], { name: 'Condensed PR', st: 'prLiq', arrow: true });
  ln('pr', [[455, 400], [455, 450], [255, 450], [255, 560], [300, 560]], { name: 'PR liquid to NG precooler MP drum', st: 'prSub1', arrow: true });
  ln('pr', [[255, 560], [255, 700], [306, 700]], { name: 'PR liquid to NG precooler LP drum', st: 'prSub1', arrow: true });
  ln('pr', [[600, 400], [590, 400], [590, 560], [628, 560]], { name: 'PR liquid to refrigerant precooler MP drum', st: 'prSub1', arrow: true });
  ln('pr', [[590, 560], [590, 700], [616, 700]], { name: 'PR liquid to refrigerant precooler LP drum', st: 'prSub2', arrow: true });
  // thermosiphon loops (drum <-> exchanger)
  ln('pr', [[312, 580], [312, 600], [290, 600]], { name: 'PR liquid to exchanger (MP), boils', st: 'prJT1', thin: true, arrow: true });
  ln('pr', [[290, 620], [372, 620], [372, 545], [324, 545]], { name: 'Two-phase PR back to drum (MP)', st: 'prJT1', thin: true, arrow: true });
  ln('pr', [[318, 715], [318, 655], [290, 655]], { name: 'PR liquid to exchanger (LP), boils', st: 'prJT2', thin: true, arrow: true });
  ln('pr', [[640, 585], [640, 610], [620, 610]], { name: 'PR liquid to exchanger (MP), boils', st: 'prJT1', thin: true, arrow: true });
  ln('pr', [[628, 715], [628, 655], [620, 655]], { name: 'PR liquid to exchanger (LP), boils', st: 'prJT2', thin: true, arrow: true });
  // vapour headers
  ln('pr', [[312, 530], [312, 400], [953, 400]], { name: 'MP PR vapour header to MP suction drum', st: 'prMPv', arrow: true });
  ln('pr', [[640, 535], [640, 400]], { name: 'MP PR vapour', st: 'prMPv' });
  ln('pr', [[318, 665], [345, 665], [345, 760], [540, 760], [540, 740], [900, 740], [900, 560], [953, 560]], { name: 'LP PR vapour header to LP suction drum', st: 'prLPv', arrow: true });
  ln('pr', [[628, 665], [655, 665], [655, 740]], { name: 'LP PR vapour', st: 'prLPv' });
  // compressors
  ln('pr', [[977, 560], [1040, 560], [1040, 625], [1096, 625]], { name: 'LP vapour to LP casing', st: 'prLPv', arrow: true });
  ln('pr', [[1128, 625], [1136, 625]], { name: 'LP casing discharge + MP vapour', st: 'prMix' });
  ln('pr', [[977, 395], [1132, 395], [1132, 610]], { name: 'MP vapour to HP casing (side stream)', st: 'prMPv', arrow: true });
  ln('pr', [[1168, 625], [1185, 625], [1185, 185], [1053, 185]], { name: 'PR compressor discharge to seawater coolers', st: 'prDis', arrow: true });
  ln('pr', [[1017, 185], [818, 185]], { name: 'PR between seawater coolers', st: 'prDis', arrow: true });
  ln('pr', [[782, 185], [690, 185], [690, 200]], { name: 'Condensed PR to accumulator', st: 'prLiq', arrow: true });
  ln('pr', [[345, 760], [345, 790], [430, 790]], { name: 'PR to other systems (refrigerant to 26-/27- exchangers)', thin: true, arrow: true });
  ln('s27', [[770, 525], [838, 525]], { name: 'From System 27 (nitrogen removal): liquefied product without N₂, composition different from PR' });
  ln('s27', [[862, 525], [905, 525], [905, 545]], { name: 'From System 27 after ratio valve, into the precooling line', arrow: true });
  eq('valve', 'rv-27', 850, 525, { eq: 'takeoff', name: 'Ratio valve FF-3: System 27 make-up into PR' });
  eq('takeoff', 'ff-3', 850, 488, { eq: 'takeoff', name: 'FF-3 ratio controller: System 27 make-up / PR circulation' });
  ln('sig', [[850, 504], [850, 515]], { name: 'FF-3 output to its valve' });
  tx(430, 805, 'PR to systems 26 / 27', { small: true }); tx(700, 545, 'From System 27', { small: true });

  // ---------- Liquefaction cycle (purple) ----------
  eq('comp', 'lr-k', 1355, 625, { eq: 'compressor', name: 'LR compressor', pw: 'lr' });
  eq('motor', 'lr-m', 1300, 650, { eq: 'gtg', name: 'Electric motor with speed (SC) and power (JC) control' });
  eq('cooler', 'lr-c', 1375, 240, { eq: 'swcooler', name: 'LR seawater cooler' });
  eq('drumV', 'lr-sd', 1345, 770, { eq: 'drum', name: 'LR suction drum', h: 60 });
  eq('swhe', 'lchx', 680, 930, { w: 95, h: 82, eq: 'lchx', name: 'Liquefaction exchanger (spiral-wound)', coils: ['lr', 'sr', 'lng'] });
  eq('drumH', 'lr-drum', 610, 855, { eq: 'drum', name: 'LR separator after JT valve, feeds the shell side' });
  eq('valve', 'lr-jt', 655, 900, { eq: 'jtvalve', name: 'LR JT valve' });
  ln('lr', [[1371, 610], [1375, 610], [1375, 258]], { name: 'LR compressor discharge', st: 'lrDis', arrow: true });
  ln('lr', [[1375, 222], [1375, 125], [512, 125], [512, 1020], [695, 1020], [695, 1012]], { name: 'LR (cooled, then precooled) to liquefaction exchanger tube side', st: 'lr2', arrow: true });
  ln('lr', [[695, 930], [695, 900], [667, 900]], { name: 'Subcooled LR to JT valve', st: 'lr3', arrow: true });
  ln('lr', [[643, 900], [600, 900], [600, 878]], { name: 'LR after JT valve to separator', st: 'lrJT', arrow: true });
  ln('lr', [[640, 840], [700, 840], [700, 930]], { name: 'LR vapour and liquid to shell side (evaporating)', st: 'lrJT', arrow: true, thin: true });
  ln('lr', [[760, 1012], [760, 1085], [1070, 1085], [1070, 765], [1333, 765]], { name: 'Evaporated LR to suction drum', st: 'lrRet', arrow: true });
  ln('lr', [[1345, 740], [1345, 641]], { name: 'LR vapour to compressor', st: 'lrRet', arrow: true });

  // ---------- Subcooling cycle (red) ----------
  eq('comp', 'sr-k1', 1612, 625, { eq: 'compressor', name: 'SR compressor, stage 1', pw: 'sr1', below: true });
  eq('comp', 'sr-k2', 1648, 625, { eq: 'compressor', name: 'SR compressor, stage 2', pw: 'sr2' });
  eq('motor', 'sr-m', 1555, 650, { eq: 'gtg', name: 'Electric motor with speed (SC) and power (JC) control' });
  eq('cooler', 'sr-ic', 1615, 550, { eq: 'swcooler', name: 'SR seawater intercooler' });
  eq('cooler', 'sr-ac', 1665, 300, { eq: 'swcooler', name: 'SR seawater aftercooler' });
  eq('drumV', 'sr-sd', 1592, 725, { eq: 'drum', name: 'SR suction drum', h: 60 });
  eq('swhe', 'schx', 960, 930, { w: 78, h: 82, eq: 'schx', name: 'Subcooling exchanger (spiral-wound)', coils: ['sr', 'lng'] });
  eq('drumH', 'sr-drum', 885, 850, { eq: 'drum', name: 'SR separator after expander/JT, feeds the shell side' });
  eq('turb', 'sr-exp', 880, 1180, { eq: 'expander', name: 'SR liquid expander with generator' });
  eq('valve', 'sr-byp', 960, 1250, { eq: 'jtvalve', name: 'SR JT bypass valve (parallel to expander)' });
  ln('sr', [[1596, 625], [1585, 625], [1585, 550], [1597, 550]], { name: 'Stage 1 discharge to intercooler', st: 'srDis1', thin: true, arrow: true });
  ln('sr', [[1633, 550], [1640, 550], [1640, 610]], { name: 'Intercooled SR to stage 2', st: 'srIC', thin: true, arrow: true });
  ln('sr', [[1664, 625], [1665, 625], [1665, 318]], { name: 'SR stage 2 discharge', st: 'srDis2', arrow: true });
  ln('sr', [[1665, 282], [1665, 100], [482, 100], [482, 1040], [715, 1040], [715, 1012]], { name: 'SR (cooled, precooled) to liquefaction exchanger tube side', st: 'sr2', arrow: true });
  ln('sr', [[715, 930], [715, 885], [825, 885], [825, 1050], [980, 1050], [980, 1012]], { name: 'SR leaving liquefaction exchanger to subcooling exchanger tube side', st: 'sr3', arrow: true });
  ln('sr', [[980, 930], [980, 790], [1057, 790], [1057, 1250], [975, 1250]], { name: 'Subcooled SR to expander/bypass', st: 'sr4', arrow: true });
  ln('sr', [[945, 1250], [868, 1250], [868, 1222]], { name: 'SR through bypass valve', st: 'srJT', thin: true });
  ln('sr', [[1057, 1150], [895, 1150], [890, 1160]], { name: 'Subcooled SR to expander inlet', st: 'sr4', arrow: true, thin: true });
  ln('sr', [[868, 1205], [845, 1205], [845, 820], [885, 820], [885, 835]], { name: 'SR after expander to separator', st: 'srJT', arrow: true });
  ln('sr', [[905, 868], [905, 905], [965, 905], [965, 930]], { name: 'SR to shell side (evaporating)', st: 'srJT', arrow: true, thin: true });
  ln('sr', [[1038, 1000], [1245, 1000], [1245, 825], [1475, 825], [1475, 720], [1580, 720]], { name: 'Evaporated SR to suction drum', st: 'srRet', arrow: true });
  ln('sr', [[1592, 698], [1592, 641], [1596, 641]], { name: 'SR vapour to stage 1', st: 'srRet', arrow: true });

  // ---------- LNG path (gold) ----------
  ln('lng', [[740, 930], [740, 905], [790, 905], [790, 1060], [1018, 1060], [1018, 1012]], { name: 'NG2 (liquefied) to subcooling exchanger', st: 'ng3', arrow: true, key: 'ng2line' });
  ln('lng', [[1018, 930], [1018, 900], [1265, 900], [1265, 1100]], { name: 'LNG product, −155 °C, leaves the model boundary', st: 'ng4', arrow: true, key: 'ng3line' });
  eq('boundary', 'lng-out', 1265, 1125, { eq: 'schx', name: 'Model boundary: LNG product (end flash, NRU and storage are outside the model)' });
  tx(1285, 1130, 'LNG product (to end flash / NRU / storage, outside the model)', { small: true });

  // ---------- Ratio controls (one valve per ratio, on the make-up line) ----------
  // FF-1: NG at the liquefaction SWHE inlet -> LR loop
  ln('feed', [[620, 1065], [620, 1058]], { name: 'NG take-off to LR make-up', thin: true });
  eq('valve', 'rv-1', 620, 1043, { eq: 'takeoff', name: 'Ratio valve FF-1: NG make-up into LR', v: true });
  ln('feed', [[620, 1030], [620, 1021]], { name: 'NG make-up joins the LR line', thin: true, arrow: true });
  eq('takeoff', 'ff-1', 582, 1043, { eq: 'takeoff', name: 'FF-1 ratio controller: NG make-up / LR circulation (liquefaction SWHE)' });
  ln('sig', [[598, 1043], [610, 1043]], { name: 'FF-1 output to its valve' });
  // FF-2: liquefied NG at the subcooling SWHE inlet -> SR loop
  ln('lng', [[790, 990], [797, 990]], { name: 'NG take-off to SR make-up', thin: true });
  eq('valve', 'rv-2', 808, 990, { eq: 'takeoff', name: 'Ratio valve FF-2: NG make-up into SR' });
  ln('lng', [[819, 990], [825, 990]], { name: 'NG make-up joins the SR line', thin: true, arrow: true });
  eq('takeoff', 'ff-2', 808, 953, { eq: 'takeoff', name: 'FF-2 ratio controller: NG make-up / SR circulation (subcooling SWHE)' });
  ln('sig', [[808, 969], [808, 980]], { name: 'FF-2 output to its valve' });

  // ---------- Power island (off-sheet) ----------
  eq('gtgbox', 'gtg', 160, 150, { eq: 'gtg', name: 'Power island: 5 gas-turbine generators (outside System 25)' });

  // ---------- Control structure (Skogestad): CV ↔ MV tags ----------
  // kind: 'act' = active constraint, 'soc' = unconstrained DOF (self-optimizing CV still to select), 'reg' = regulatory
  const G = [];
  const tag = (id, x, y, t, kind, ax, ay, cv, mv, note) => G.push({ id, x, y, t, kind, ax, ay, cv, mv, note });
  tag('sh1', 262, 528, 'SH', 'act', 280, 552, 'Superheat of the MP PR vapour = 10 K', 'PR MP level/choke valve', 'Active: less superheat saves power, but the suction must stay dry [JS2006].');
  tag('sh2', 262, 735, 'SH', 'act', 282, 708, 'Superheat of the LP PR vapour = 10 K', 'PR LP level/choke valve', 'Active, as above.');
  tag('sh3', 628, 930, 'SH', 'act', 650, 905, 'Superheat of LR leaving the liquefaction SWHE = 10 K', 'LR JT valve', 'Active, as above.');
  tag('sh4', 1000, 1282, 'SH', 'act', 970, 1255, 'Superheat of SR leaving the subcooling SWHE = 10 K', 'SR JT valve / expander', 'Active, as above.');
  tag('pc1', 1000, 590, 'PC', 'act', 977, 570, 'PR low pressure = 2 bar', 'Active charge (PR inventory in the accumulator)', 'Active: lowest allowed pressure minimises compression work [JS2006].');
  tag('pc2', 1380, 800, 'PC', 'act', 1357, 785, 'LR low pressure = 2 bar', 'Active charge (LR inventory)', 'Active, as above.');
  tag('pc3', 1555, 760, 'PC', 'act', 1580, 740, 'SR low pressure = 2 bar', 'Active charge (SR inventory)', 'Active, as above.');
  tag('sw1', 1062, 160, 'SW', 'act', 1048, 172, 'PR condenser outlet at minimum temperature', 'Seawater flow (fully open)', 'Active: maximum cooling is always optimal [JS2006].');
  tag('sw2', 1402, 215, 'SW', 'act', 1388, 228, 'LR cooler outlet at minimum temperature', 'Seawater flow (fully open)', 'Active.');
  tag('sw3', 1642, 525, 'SW', 'act', 1628, 538, 'SR intercooler outlet at minimum temperature', 'Seawater flow (fully open)', 'Active.');
  tag('sw4', 1692, 275, 'SW', 'act', 1678, 288, 'SR aftercooler outlet at minimum temperature', 'Seawater flow (fully open)', 'Active.');
  tag('tc1', 1300, 960, 'TC', 'act', 1265, 960, 'LNG temperature = −155 °C', 'SR compressor stage 1 speed', 'Active: colder than needed costs power [JS2006].');
  tag('so1', 182, 600, 'TC', 'soc', 215, 600, 'NG temperature after the MP level (−17 °C)', 'PR compressor (HP casing) speed', 'Unconstrained DOF: the CV must be chosen by self-optimizing control (B300). Pairing illustrative.');
  tag('so2', 182, 655, 'TC', 'soc', 215, 655, 'NG temperature after the LP level (−52 °C)', 'PR compressor (LP casing) speed', 'Unconstrained DOF, as above.');
  tag('so3', 765, 878, 'TC', 'soc', 740, 905, 'NG temperature after the liquefaction SWHE (−75 °C)', 'LR compressor speed', 'Unconstrained DOF, as above.');
  tag('so4', 1580, 515, 'PC', 'soc', 1615, 532, 'SR intermediate pressure (28 bar)', 'SR compressor stage 2 speed', 'Unconstrained DOF, as above.');

  root.PID = { L, E, T, G, W: 1820, H: 1340 };
})(typeof window !== 'undefined' ? window : globalThis);
