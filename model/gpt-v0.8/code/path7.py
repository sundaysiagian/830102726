"""Section-level constant-polytropic-efficiency path through measured-in-model end states.
Use eta_p dh = v dp. Infer eta_p only from model states, never from vendor data.
"""
from hardware import invert,vap,phase,flash,fitted,M,C,R,njit,np,value,dump
from validate5 import save_csv
from scipy.optimize import brentq
from scipy.integrate import simpson
from math import exp,log
@njit(cache=True)
def g(h,p,t,x,k):
    T=invert(h,p,x,k,t,0)
    assert abs(vap(T,p,x,k)[0]-h)<1e-7
    Z=phase(T,p,x,1,k)[1]
    return Z*R*T/(1000*(x@M)),T
@njit(cache=True)
def path(p0,p1,T0,h0,x,eta,N,k):
    step=log(p1/p0)/N
    a=np.empty((N+1,4))
    h=h0;t=T0
    for i in range(N+1):
        p=p0*exp(step*i)
        q,t=g(h,p,t,x,k)
        a[i,0]=p;a[i,1]=h;a[i,2]=t;a[i,3]=q
        if i==N:break
        pm=p*exp(step/2)
        u=step/eta
        q2=g(h+u*q/2,pm,t,x,k)[0];q3=g(h+u*q2/2,pm,t,x,k)[0]
        q4=g(h+u*q3,p*exp(step),t,x,k)[0]
        h=h+u*(q+2*q2+2*q3+q4)/6
    return a
def section(r,tag):
    l=r['ledger'];u=l['units']['C7 '+tag]
    lo=l['streams'][u['inputs'][0]];hi=l['streams'][u['outputs'][0]]
    x=np.array(lo['x']);p=lo['p_bar'];T=C+lo['T_C'];y=hi['p_bar'];h=lo['h_kJ_kg'];dh=hi['h_kJ_kg']-h
    z=fitted();test=[]
    for n in (32,64,128):
        def walk(e):return path(p,y,T,h,x,e,n,z)
        e=brentq(lambda eta:walk(eta)[-1,1]-h-dh,.60,1.,xtol=1.e-12)
        w=walk(e);head=e*dh
        test.append(dict(n=n,eta_p=e,head_kJ_kg=head,endpoint_K=w[-1,2]-C-hi['T_C']))
    # Check the path with full PT stability and an independent integral of T ds.
    entropy=[];sq=[];beta=[]
    for pp,hh,tt,q in w:
        a=flash(tt,pp,x)
        assert abs(hh-a[0]/(1000*(x@M)))<1.e-7
        beta.append(a[2]);entropy.append(a[1]/(1000*(x@M)))
        sq.append(a[3]*R*tt/(1000*(x@M)))
    assert min(beta)>.999999 and min(np.diff(entropy))>0
    hs=simpson(sq,x=np.log(w[:,0]))
    ds=simpson(w[:,2],x=entropy)
    assert max(abs(head-hs),abs(dh-head-ds),abs(test[-2]['head_kJ_kg']-head))<1e-5
    assert max(abs(t['endpoint_K']) for t in test)<1.e-6
    assert abs(u['W_in_MW']-lo['kg_s']*dh/1000)<1.e-6
    return dict(pin=p,pout=y,tin_C=T-C,tout_C=hi['T_C'],mass_kg_s=lo['kg_s'],V_m3_s=lo['V_m3_s'],dh_kJ_kg=dh,
                eta_p=e,head_kJ_kg=head,shaft_MW=u['W_in_MW'],vdp_error=hs-head,gibbs_error=dh-head-ds,
                min_beta=min(beta),refinement=test)
def run(r):
    blocks={tag:section(r,tag) for tag in ['PR1','PR2','LR','SR1','SR2']}
    trains={}
    for j,(name,tags,design,V,early,cap) in enumerate([('PR',['PR1','PR2'],135.,36.,57.,65.),('LR',['LR'],170.,42.,32.,32.),('SR',['SR1','SR2'],320.,42.,55.,65.)]):
        b=[blocks[k] for k in tags];head=sum(i['head_kJ_kg'] for i in b)
        flow=b[0]['V_m3_s']
        cin=r['motor_MW'][j];shaft=sum(i['shaft_MW'] for i in b)
        assert abs(r['shaft_MW'][j]-shaft)<1.e-6
        # Hypothetical proportional changes only. Frozen densities, section efficiencies, mix split.
        hh=design/head;vv=V/flow;power=cin*hh*vv
        trains[name]=dict(sum_head_kJ_kg=head,reference_kJ_kg=design,relative_head_pct=100*(head/design-1),
          V_actual_m3_s=flow,V_design_m3_s=V,relative_V_pct=100*(flow/V-1),shaft_MW=shaft,model_MWe=cin,ST02_MWe=early,
          B07_rating_MWe=cap,delta_MWe=cin-early,head_only_MWe=cin*hh,volume_only_MWe=cin*vv,
          both_MWe=power,both_spare_MWe=cap-power,effective_eta_p=sum(i['head_kJ_kg']*i['mass_kg_s']/1000 for i in b)/shaft)
    return dict(sections=blocks,trains=trains)
def main():
    out={};rows=[];stages=[]
    for name,v in value('reviewed').items():
        r=v['opt']['replay'];d=run(r);out[name]=d
        for tag,t in d['trains'].items():rows.append([name,tag,*t.values()])
        for tag,a in d['sections'].items():stages.append([name,tag,*[x for k,x in a.items() if k!='refinement']])
        print('Head',name,[round(b['sum_head_kJ_kg'],4) for b in d['trains'].values()],flush=True)
    save_csv('head7','case train '+' '.join(t),rows)
    save_csv('sections7','case section '+' '.join(k for k in a if k!='refinement'),stages)
    dump('head7',out)
if __name__=='__main__':main()
