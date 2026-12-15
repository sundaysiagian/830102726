"""Perturb selected uncertain inputs and re-solve, retain failed cases and exact EOS checks."""
from studies import *
import feedcool
def main():
    base=json.loads((ROOT/'results/optimum.json').read_text())['replay']['net_MW']
    results={}
    for name in ['feed','feed_T','water_T','gap_min','superheat_min','eta_expander','P_PR_H','P_PR_M','P_PR_L','P_LR_H','P_LR_L','P_SR_H','P_SR_L','feed_xCH4','feed_xC2','feed_xC3','feed_xN2','C1_UA']:
        pair={}
        for sign,f in [('-10',.9),('+10',1.1)]:
            config={}
            if name.startswith('P_'):
                a=DES.copy()
                i=['P_PR_H','P_PR_M','P_PR_L','P_LR_H','P_LR_L','P_SR_H','P_SR_L'].index(name)
                a[i]*=f
                config.update(design=a)
            elif name.startswith('feed_x'):
                i=['feed_xCH4','feed_xC2','feed_xC3','feed_xN2'].index(name)
                x=z.copy()
                x*=(1-z[i]*f)/(1-z[i])
                x[i]=z[i]*f
                config.update(X=x)
            elif name=='C1_UA':
                original=feedcool.U
                try:
                    feedcool.U=original*f
                    r=feedcool.opt()
                    pair[sign]=dict(feasible=r['feasible'],minimum_water_kg_s=r.get('water_kg_s'))
                finally:feedcool.U=original
                continue
            else:
                key,value={'feed':('F',feed),'feed_T':('feedT',30.),'water_T':('water',6.),'gap_min':('gap',2.),'superheat_min':('sh',2.),'eta_expander':('rec',.76)}[name]
                config[key]=value*f
            row={'config':config}
            try:
                m=Model(N=96 if name=='P_SR_L' and f>1 else 36,**config)
                sol=m.solve(multi=False)
                if sol['ok']:
                    d,b=m.replay(sol['u'],96)
                    mg=min(q['min_K'] for q in b.values())
                    good=bool(mg>=config.get('gap',2.)-1e-5 and m.cool_ok and min(d['driver_margin_MW'])>=-1e-5)
                    row.update(ok=good,MW=d['net_MW'],change_MW=d['net_MW']-base,u=sol['u'],min_gap=mg,ratios=sol['ratios'],PR_indicator=d['PR_aftercooler_indicator'])
                else:row.update(ok=False,reason='IPOPT no solution',attempts=sol['attempts'])
            except (ValueError,AssertionError) as e:row.update(ok=False,reason=str(e) or 'input has insufficient propane for assumed scrub')
            pair[sign]=row
        results[name]=pair
        print('Sensitivity',name,[v.get('change_MW',v.get('reason',v.get('minimum_water_kg_s'))) for v in pair.values()],flush=True)
    dump('sensitivity',results)
if __name__=='__main__':main()
