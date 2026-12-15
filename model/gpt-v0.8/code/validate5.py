"""Reconstruct balances from stream rates and specific enthalpies for every accepted dispatch."""
from final3 import *
def save_csv(n,h,items):
    with (ROOT/'results'/(n+'.csv')).open('w',encoding='utf8',newline='') as fp:
        writer=csv.writer(fp);writer.writerow(h.split());writer.writerows(items)
def main():
    d=read('reviewed');new=read('makeup_routes');site=read('site_water')['cases']
    control=[];balances=[];driver=[];checks={}
    for n,t in d.items():
        r=t['opt']['replay'];ledger=r['ledger'];s=ledger['streams'];u=ledger['units']
        assert r['accepted']
        rates=[]
        for i,(label,a,b,low,high) in enumerate([('R1','NG.B','LR.B',100.,200.),('R2','NG.L','SR.L',85.,175.)]):
            ref=s[a]['kg_s'];actual=s[b]['kg_s'];ratio=actual/ref;rates.append(ratio)
            assert abs(ratio-t['opt']['sol']['ratios'][i])<1e-8 and low<=actual<=high
            k=t[label]
            control.append([n,label,a,b,['FV-L','FV-S'][i],ref,actual,ratio,low,high,actual-low,high-actual,k['success'],k.get('loss_kW'),t['both']['success'],t['both'].get('loss_kW')])
        assert abs(s['PR.0']['kg_s']-new[n]['PR_kg_s'])<1e-6
        control.append([n,'R3','PR.0','external_MU','FV-27',s['PR.0']['kg_s'],0.,0.,0.,0.,0.,0.,True,0.,None,None])
        def totals(signals):
            a=np.zeros(6)
            for name in signals:
                st=s[name];rate=st['kg_s'];x=np.array(st['x'])
                assert abs(x.sum()-1.)<1e-8 and abs(rate/(x@M)-st['mol_s'])<1.e-6
                a+=np.r_[rate,rate/(x@M)*x,rate*st['h_kJ_kg']/1000]
            return a
        total=np.zeros(6);work=0.;heat=0.;res=[]
        for unit,q in u.items():
            e=totals(q['inputs'])-totals(q['outputs'])
            e[-1]+=q['W_in_MW']-q['Q_out_MW']
            assert max(abs(e))<1e-6,(n,unit,e)
            total+=e;res.append(e)
            balances.append([n,unit,*e]);work+=q['W_in_MW'];heat+=q['Q_out_MW']
        ex=totals(['NG.in'])-totals(['NG.NGL','NG.S'])
        ex[-1]+=work-heat
        assert max(abs(total-ex))<1e-8 and max(abs(ex))<1e-6 and abs(work-r['net_MW'])<1e-6
        balances.append([n,'total incl external scrub proxy',*ex])
        loops={k:[q['mass_kg_s'],q['residual_MW']] for k,q in ledger['cycles'].items()}
        assert all(max(abs(a),abs(b))<1e-6 for a,b in loops.values())
        kw=np.array(r['shaft_MW']);el=np.array(r['motor_MW']);limits=np.array([65.,32.,65.])
        assert min(limits-el)>-1e-6 and max(abs(el*.97-kw))<1e-6
        assert abs(kw.sum()-r['recovered_MW']-work)<1e-6
        for j,(tag,k) in enumerate(zip(['PR','LR','SR'],['B.dry','L.dry','S.dry'])):
            v=site[n]['design_comparison'][k]
            driver.append([n,tag,kw[j],el[j],limits[j],limits[j]-el[j],el[j]/limits[j],v['m3_s'],v['reference_m3_s'],v['ratio']])
        checks[n]=dict(ratios=rates,unit_max=np.max(abs(np.array(res)),axis=0),n_units=len(res),plant=ex,
           cycles_kg_s_MW=loops,gross_shaft_MW=sum(kw),total_electric_MW=sum(el),rating_margin_MW=limits-el,
           motor_kWh_t=sum(el)*1.e3/(3.6*s['NG.S']['kg_s']),net_shaft_MW=work,
           vs_150MW_pct=[100*(w/150.-1.) for w in [sum(kw),sum(el)]])
    save_csv('ratio_actions','case controller meter commanded valve ref_kg_s target_kg_s ratio min_kg_s max_kg_s low_clearance high_clearance hold_pass hold_loss_kW pair_pass pair_loss_kW',control)
    save_csv('balance_recheck','case boundary mass_kg_s CH4_mol_s C2_mol_s C3_mol_s N2_mol_s energy_MW',balances)
    save_csv('compressors','case loop gross_shaft_MW electrical_MW rating_MWe margin_MWe load_fraction inlet_m3_s design_m3_s volume_ratio',driver)
    dump('integrity',checks)
    print('Independent reconciliation',len(balances),np.max([q['unit_max'] for q in checks.values()],axis=0))
if __name__=='__main__':main()
