from thermo import *
import CoolProp.CoolProp as cp
from time import perf_counter

def main():
    checks=[]
    ref=[]
    for name,x,states in [('CH4',np.array([1.,0,0,0]),[(112,2),(120,10),(150,30),(170,8),(230,60),(280,62)]),
                         ('NG',z,[(120,62),(150,62),(195,62),(225,62),(260,62),(285,62),(295,2)]),
                         ('PR',pr,[(235,8.7),(252,8.7),(280,21),(285,21)]),
                         ('LR',lr,[(195,4),(220,4),(290,20)]),
                         ('SR',sr,[(119,4.11325),(140,4.11325),(180,4.11325),(285,44.01325)])]:
        ids=np.where(x>0)[0]
        st=cp.AbstractState("HEOS","&".join(species[i] for i in ids))
        st.set_mole_fractions(x[ids])
        def get(T,P):
            st.update(cp.PT_INPUTS,P*1e5,T)
            return np.array([st.hmolar(),st.smolar(),st.rhomolar(),st.Q()])
        base=get(T0,1)
        bh,bs=flash(T0,1,x)[:2]
        for t,p in states:
            h,s,v,Z,l,y,tp,err=flash(float(t),float(p),x)
            row=dict(mixture=name,T_K=t,P_bar=p,vapour_or_indicator=v,TPD=tp,component_error=max(abs(z0) for z0 in (1-v)*l+v*y-x),log_fugacity_error=err)
            try:
                a=get(t,p)
                vals=np.array([h-bh,s-bs,p*1e5/(Z*R*t)])
                expected=a[:3]-base[:3]*[1,1,0]
                for key,f,g in zip(['dh_J_mol','ds_J_molK','rho_mol_m3'],vals,expected):
                    row[key]={'model':f,'HEOS':g,'error':f-g,'percent':100*(f-g)/abs(g) if g else None}
                row.update(HEOS_quality=a[3],quality_error=v-a[3] if 0<=a[3]<=1 else None)
            except Exception as e:row['failure']=str(e)
            ref.append(row)
    for x,p,t in [(z,62.,175.),(pr,8.7,255.),(lr,4.,207.),(sr,4.11325,155.)]:
        h,s=flash(t,p,x)[:2]
        dh=(flash(t+.001,p,x)[0]-flash(t-.001,p,x)[0])/.002
        ds=(flash(t+.001,p,x)[1]-flash(t-.001,p,x)[1])/.002
        checks.append(dict(P=p,T=t,PH_K_error=inv(p,x,h)-t,PS_K_error=inv(p,x,s,1)-t,dh_minus_Tds_J_molK=dh-t*ds))
    summary={}
    for tag in sorted(set(q['mixture'] for q in ref)):
        ok=[q for q in ref if q['mixture']==tag and 'failure' not in q]
        if ok:summary[tag]=dict(n=len(ok),**{k:max(abs(q[k]['percent']) for q in ok) for k in ('dh_J_mol','ds_J_molK','rho_mol_m3')})
    dump('validation',dict(max_abs_percent=summary,cases=ref,internal=checks))
    print(summary,checks,[q['failure'][:90] for q in ref if 'failure' in q],flush=True)
if __name__=='__main__':main()
