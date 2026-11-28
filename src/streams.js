/* Stream map page: pressure, temperature and heat across the flowsheet, generated from the model. */
(function (root) {
  root.STREAMS = function (X) {
    const { h, $, C, DATA, getR, onChange, f0, f1, f2 } = X;
    const K = 273.15;
    const SRC = DATA.critSrc;
    const cite = (...k) => k.map(x => `<a class="cite" href="#sources">[${SRC[x]}]</a>`).join('');
    const show = { ng: true, pr: true, lr: true, sr: true };
    const loops = {
      ng: [['feed', 'ng1', 'ng2', 'ng3', 'ng4']],
      pr: [['prLiq', 'prSub1', 'prSub2', 'prJT2', 'prLPv', 'prLPdis', 'prMix', 'prDis', 'prLiq'], ['prSub1', 'prJT1', 'prMPv', 'prMix']],
      lr: [['lrSW', 'lr2', 'lr3', 'lrJT', 'lrRet', 'lrDis', 'lrSW']],
      sr: [['srSW', 'sr2', 'sr3', 'sr4', 'srJT', 'srRet', 'srDis1', 'srIC', 'srDis2', 'srSW']]
    };
    const cls = { ng: 's-lng', pr: 's-pr', lr: 's-lr', sr: 's-sr' };
    const cname = { ng: 'Natural gas → LNG', pr: 'Precooling refrigerant', lr: 'Liquefaction refrigerant', sr: 'Subcooling refrigerant' };

    const left = $('#smleft'), mid = $('#smmid'), right = $('#smright');
    left.innerHTML = '<h3 class="ph">Show</h3>';
    Object.keys(show).forEach(k => {
      const lab = h('label', { class: 'chk' }); lab.innerHTML = `<input type="checkbox" checked> <i class="key ${cls[k]}"></i> ${cname[k]}`;
      lab.querySelector('input').addEventListener('change', e => { show[k] = e.target.checked; draw(); });
      left.appendChild(lab);
    });
    left.appendChild(h('div', { id: 'smchecks' }));

    function draw() {
      const r = getR(); if (!r) return;
      const fs = window.FS.build(r);
      const st = fs.stream;
      // ---- P–T map ----
      const series = [];
      for (const k of Object.keys(loops)) if (show[k]) {
        loops[k].forEach((path, i) => series.push({ pts: path.map(id => [st(id).T - K, st(id).P / 1e5]), cls: cls[k], label: i === 0 ? cname[k] : null }));
        const ids = [...new Set(loops[k].flat())];
        series.push({ pts: ids.map(id => [st(id).T - K, st(id).P / 1e5, st(id).name]), type: 'points', cls: cls[k], r: 3.5 });
      }
      const pmap = $('#smpt'); pmap.innerHTML = '';
      C.lines(pmap, { xlim: [-165, 85], ylim: [1.5, 80], logY: true, xlab: 'Temperature (°C)', ylab: 'Pressure (bar, log scale)', series, legend: true, height: 360 });
      // ---- heat and power per unit ----
      const rows = fs.units.filter(u => u.Q || u.W).map(u => ({ name: u.name, v: (u.W || u.Q) / 1e6, kind: u.W ? 'W' : 'Q', dT: u.dTmin }));
      const vmax = Math.max(...rows.map(x => x.v));
      $('#smheat').innerHTML = `<table class="tbl heat"><thead><tr><th>Unit</th><th>MW</th><th class="wbar"></th><th>min ΔT</th></tr></thead><tbody>${rows.map(x => `<tr><td>${x.name}</td><td class="num">${f2(x.v)}</td><td class="wbar"><span class="hbar ${x.kind === 'W' ? 'pw' : 'q'}" style="width:${(x.v / vmax * 100).toFixed(1)}%"></span></td><td class="num">${x.dT != null ? f2(x.dT) + ' K' : ''}</td></tr>`).join('')}</tbody></table>
        <p class="caption"><span class="hbar q inl"></span> heat duty · <span class="hbar pw inl"></span> shaft power. Base case, 1 kmol/s feed; Hammerfest is about 11.7× larger.</p>`;
      // ---- stream table ----
      const visible = fs.streams.filter(s => show[s.cyc]);
      $('#smtable').innerHTML = `<table class="tbl dense"><thead><tr><th>Stream</th><th>From → to</th><th class="num">T (°C)</th><th class="num">P (bar)</th><th class="num">Flow (mol/s)</th><th class="num">Vapour</th><th class="num">h (kJ/mol)</th></tr></thead><tbody>${visible.map(s => `<tr><td><i class="key ${cls[s.cyc]}"></i> ${s.name}</td><td class="muted">${s.from} → ${s.to}</td><td class="num">${f1(s.T - K)}</td><td class="num">${f2(s.P / 1e5)}</td><td class="num">${f0(s.F)}</td><td class="num">${s.phase === 'V' ? 'vapour' : s.phase === 'L' ? 'liquid' : f1(s.vf * 100) + ' %'}</td><td class="num">${f2(s.H / 1e3)}</td></tr>`).join('')}</tbody></table>`;
      // ---- right: balance, separators, ratio ----
      const b = fs.balance;
      right.innerHTML = `<h3 class="ph">Energy balance, whole plant</h3>
        <div class="readings">${X.reading('Heat to seawater', f2(b.Qsw / 1e6), 'MW')}${X.reading('Compressor work', f2(b.W / 1e6), 'MW')}${X.reading('Heat taken from the NG', f2(b.Qng / 1e6), 'MW')}${X.reading('Closure (sea − work − NG)', f2(Math.abs(b.residual) < 1e3 ? 0 : b.residual / 1e6), 'MW', Math.abs(b.residual) < 1e3 ? '' : 'bad')}</div>
        <p class="caption">Steady state: every watt the compressors put in, plus the heat pulled out of the gas, leaves through the seawater coolers.</p>
        <h3 class="ph">Flash separators</h3>
        ${fs.separators.map(sp => `<div class="sep"><b>${sp.name}</b><div class="readings">${X.reading('Feed', `${f1(sp.T - K)} °C, ${f2(sp.P / 1e5)} bar`, '')}${X.reading('Vapour fraction β', f1(sp.beta * 100), '%')}${X.reading('Vapour → ' + sp.vapTo, f0(sp.V), 'mol/s')}${X.reading('Liquid → ' + sp.liqTo, f0(sp.L), 'mol/s')}</div></div>`).join('')}
        <p class="caption">Flash equations: z<sub>i</sub>F = y<sub>i</sub>V + x<sub>i</sub>L, y<sub>i</sub> = K<sub>i</sub>x<sub>i</sub>, Σ z<sub>i</sub>(K<sub>i</sub>−1)/(1+β(K<sub>i</sub>−1)) = 0, h<sub>F</sub> = h after the valve ${cite('SOAVE')}.</p>`;
      $('#smchecks').innerHTML = `<h3 class="ph">Physical checks</h3><ul class="checks">${fs.checks.map(c => `<li class="${c.group === 'Note' ? 'note' : c.ok ? 'ok' : 'bad'}"><span>${c.text}</span><b>${c.val}</b></li>`).join('')}</ul>`;
    }
    draw(); onChange(draw);
  };
})(typeof window !== 'undefined' ? window : globalThis);
