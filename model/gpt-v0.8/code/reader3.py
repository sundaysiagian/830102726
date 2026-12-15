"""Local self-contained technical report. No scripts or externally loaded resources."""
import markdown,sys,html,re,csv,base64,json
from pathlib import Path
from basis import ROOT
def read(k):return json.loads((ROOT/'results'/(k+'.json')).read_text(encoding='utf8'))
def media(filename):
    return 'data:image/png;base64,'+base64.b64encode((ROOT/filename).read_bytes()).decode('ascii')
def csvview(name):
    with (ROOT/name).open(encoding='utf-8-sig') as f:
        a=list(csv.reader(f))
    def row(q,t):
        return '<tr>'+''.join(f'<{t}>'+html.escape(x)+f'</{t}>' for x in q)+'</tr>'
    return '<table><thead>'+row(a[0],'th')+'</thead><tbody>'+''.join(row(r,'td') for r in a[1:])+'</tbody></table>'
def main():
    sections=['MODEL.md','BASE_v02.md','sources.md','decisions.md','assumptions.csv','results/nominal_streams.csv','results/nominal_units.csv','results/dispatch_table.csv']
    contents=[];toc=[]
    for j,file in enumerate(sections):
        if file.endswith('.md'):
            s=(ROOT/file).read_text(encoding='utf8')
            t=markdown.markdown(s,extensions=['tables','sane_lists']+(['toc'] if j==1 else []))
        else:
            t='<h1>'+html.escape(file)+'</h1>'+csvview(file)
        for i,k in enumerate(sections):t=t.replace('href="'+k+'"',f'href="#s{i}"')
        t=re.sub(r'src="(figures/[^"]+)"',lambda v:'loading="lazy" src="'+media(v.group(1))+'"',t)
        if j==0:
            def heading(m):
                label=m.group(1);a='part'+str(len(toc))
                toc.append((a,label))
                return '<h2 id="'+a+'">'+label+'</h2>'
            t=re.sub(r'<h2>(.+?)</h2>',heading,t)
        t=t.replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
        contents.append(f'<section id="s{j}">'+t+'</section>')
    r=read('reviewed')['nominal']['opt']['replay']
    a=read('review_audit')
    c=read('review6')
    k=r['ledger']['streams']['NG.S']
    css="""*{box-sizing:border-box}body{margin:0;background:#f3f6f7;color:#17354a;font:16px/1.6 "Segoe UI",Arial,sans-serif}
    nav{background:#123148;padding:13px 5%;color:white;display:flex;gap:20px;flex-wrap:wrap;font-size:14px}
    nav a{color:#e2f7f5;text-decoration:none}nav strong{margin-right:auto;letter-spacing:1.2px}
    main{width:min(1170px,96vw);margin:26px auto}section,header{background:#fff;margin:16px 0;padding:clamp(18px,4.2vw,55px);border-top:3px solid #165971}
    header{border-top-color:#107661}h1,h2,h3{line-height:1.25;color:#123148}
    h1{font-size:clamp(25px,3vw,37px);margin-top:5px}h2{margin:40px 0 16px;font-size:24px;border-bottom:1px solid #cbdadb;padding-bottom:12px}
    h3{margin-top:30px;color:#087567}p{max-width:92ch}small{font-size:13px;text-transform:uppercase;letter-spacing:1.3px;color:#146e63;font-weight:700}
    a{color:#065a7d;text-underline-offset:3px;overflow-wrap:anywhere}header ul{columns:2;column-gap:36px;padding-left:20px}
    img{width:100%;height:auto}p:has(img){max-width:100%}.scroll{overflow:auto;max-height:75vh;margin:20px 0}
    table{font-size:14px;width:100%;font-variant-numeric:tabular-nums;border-spacing:0;line-height:1.42}
    th{position:sticky;top:0;color:#fff;background:#174258;text-align:left}td,th{padding:9px 11px;vertical-align:top;border-bottom:1px solid #dce5e7}
    td:first-child{font-weight:600}tr:nth-child(even){background:#f0f6f6}pre{padding:13px;background:#eff4f4;overflow:auto}
    .summary{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin:24px 0}
    .summary div{font-size:15px;border-top:2px solid #87b3b3;padding:10px 0}
    b{font-size:27px;display:block;color:#0c635a}aside{border-left:4px solid #b16431;padding:10px 18px;background:#fff5e9;margin:18px 0}
    @media(max-width:700px){header ul{columns:1}.summary{grid-template-columns:1fr;gap:0}nav{gap:12px}nav strong{width:100%}}
    @media print{body{background:white;font-size:10pt}section{break-before:page}nav{display:none}.scroll{max-height:none;overflow:visible}table{font-size:7pt;table-layout:fixed;overflow-wrap:anywhere}th,td{padding:3px}th{color:black;background:white}tr,img,h2,h3{break-inside:avoid}h2,h3{break-after:avoid}}"""
    header=f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
    <title>MFC-25 v0.8 · Hammerfest LNG engineering review</title><style>{css}</style>
    <nav><strong>MFC-25 &nbsp; / &nbsp; v0.8</strong><a href="#s0">Study</a><a href="#s1">Design basis</a><a href="#s2">Sources</a><a href="#s3">Decisions</a><a href="#s4">Assumptions</a><a href="#s5">Streams</a><a href="#s6">Balances</a><a href="#s7">Cases</a></nav>
    <main><header><small>TA2627.01.038 &nbsp; / &nbsp; System 25 &nbsp; / &nbsp; Research model</small>
    <h1>Hammerfest LNG operating study</h1>
    <p>Nominal solution with six fixed exchanger conductances. The boundary ends at high pressure before end flash and nitrogen rejection. Power is compressor shaft demand less the refrigerant expander credit.</p>
    <div class="summary"><div><b>{r['net_MW']:.3f} MW</b>Net shaft demand</div><div><b>{k['kg_s']:.3f} kg/s</b>High-pressure product at {k['T_C']:.0f}°C</div><div><b>{r['specific_kWh_t']:.2f} kWh/t</b>Work per tonne at this boundary</div></div>
    <p><strong>Integrated dynamics</strong> &nbsp; In a short nonlinear simulation, a sudden 1% feed increase lowered B-stage return superheat to {read('review8')['step_K']:.3f} K. The local model gave {read('review8')['ramp_K']:.3f} K for the same increase over 180 seconds. The 0.5% reduction is numerically borderline. These simulated responses depend on unverified time constants.</p>
    <p><strong>Power and make-up</strong> &nbsp; The 75% compressor efficiency scenario draws {read('review7')['low_MWe']:.2f} MWe at nominal feed. Its LR motor reaches its rating at the tested 107% feed. Retain the 82% assumption pending measured loads. Keep R3 closed while the loss route is unknown. A conditional two-phase withdrawal can balance a different make-up grade, but the thermal reserve is sensitive to pressure rounding.</p>
    <p><strong>Controller results</strong> &nbsp; With scheduled subcooling flow and temperature overrides, {c['policy']['All']['selector']['passed']} of 34 base case labels passed. Two fixed circulation ratios passed {c['policy']['All']['fixed']['passed']}. The combined thermal-reserve and seawater check passed {c['water_and_thermal_before']} cases at their starting rates and {c['water_and_thermal_after']} after further feed reductions. Two results depend on a very narrow feed range. The 34 labels include repeated operating conditions.</p>
    <p><strong>Electrical comparison</strong> &nbsp; Modelled motor input is {c['nominal_power'][-1][2]:.3f} MW, {abs(c['nominal_power'][-1][5]):.1f}% below the 144 MW early design total. No matched operating measurements were found. Five cases exceed the published SR inlet design flow. The operating study gives the alternative feed rates and limits of this comparison.</p>
    <aside><strong>Review before use</strong> &nbsp; Raw PR76 has a cold liquid density error of {read('independent')['T18']['AARD_pct']:.2f}% on average. A separate liquid-volume test gives {read("density_review")["summary"]["T18-1"]["shifted"]["AARD_pct"]:.2f}% on the same 18 rows. Permit §4.3 limits site discharge to 51,000 m³/h and a 10 K rise. External water demand, the System 27 connection, plant conductances and dynamic response still need independent evidence.</aside>
    <p>In the line-loss sensitivity, a 1% pressure loss at each section inlet and outlet adds {read('line_losses')['nominal'][2]['change_MW']:.3f} MW. Local flow schedules passed {read('review4')['local_combinations_pass']} of 60 individual branch tests. Fixed flows passed {read('review4')['fixed_rates_pass']}.</p>
    <p><strong>Controller review</strong> &nbsp; R1 uses LR.B / NG.B and R2 uses SR.L / NG.L. Use total mass at FV-S. Two equations of state disagree on phase there. The System 27 route remains a hypothesis. Equinor identifies make-up in System 26. Keep R3 shut without matching losses.</p>
    <p>The original 16 combined disturbances included {read('audit5')['requested']} passing at requested rate. Their initial rate restrictions precede the additional water and thermal checks. See the case tables for the individual changes.</p>
    <ul>"""+''.join(f'<li><a href="#{k}">{v}</a></li>' for k,v in toc)+"""</ul>
    <p>The design basis and its historical optima follow the current study. The current results take precedence. Source links require internet access. Figures and tables are embedded.</p></header>"""
    text=header+'\n'.join(contents)+'</main></html>'
    assert 'src="figures/' not in text and '<script' not in text.lower()
    assert all(('id="'+b+'"') in text for b in re.findall('href="#([^"]+)"',text))
    (ROOT/'RESULTS.html').write_text(text,encoding='utf8')
    print('Offline review',len(text),'characters',text.count('<img'), 'embedded images')
if __name__=='__main__':main()
