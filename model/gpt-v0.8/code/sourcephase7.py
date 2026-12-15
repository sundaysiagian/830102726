"""PR76 and GERG flash of hypothetical injected supply, upstream PR and mixed header."""
from grade7 import *
def main():
    cases=value('trim7');data={};rows=[]
    for n,x in cases.items():
        data[n]={};st=x['scaled']['stage_replacements']
        for name in ['MU','PR.0','PR.add']:
            a=st[name];T=a['T_C']+C;p=a['p_bar'];z0=np.array(a['x']);z=z0[1:3]
            h,s,q,Z,xl,yv,tp,err=flash(T,p,z0)
            assert abs(a['indicator']-q)<1.e-8
            g=cp.AbstractState('GERG2008','Ethane&Propane')
            assert g.backend_name()=='GERG2008Backend'
            g.set_mole_fractions(z.tolist())
            g.update(cp.PT_INPUTS,p*1.e5,T)
            beta=g.Q();gs='split' if 0.<beta<1. else str(g.phase()).split('.')[-1]
            b=dict(T_C=T-C,p_bara=p,C2_mass=wt(z0)[1],C2_mole=z[0],PR_indicator=q,PR_kg_m3=a['kg_s']/a['V_m3_s'],
                   GERG_phase=gs,GERG_beta=beta if 0.<beta<1. else None,GERG_kg_m3=g.rhomass())
            data[n][name]=b;rows.append([n,name,*b.values()])
            if name=='MU':print(n,b,flush=True)
    dump('sourcephase7',data)
    save_csv('sourcephase7','case stream '+' '.join(b),rows)
if __name__=='__main__':main()
