"""SR phase diagnosis. Compare a second cubic implementation, HEOS and held-out data."""
from thermo import *
import CoolProp.CoolProp as cp
from feedcool import plt
from itertools import product
from scipy.optimize import minimize
PREF=4.11325
def ext(back,x,p):
    ref=cp.AbstractState(back,'Methane&Ethane&Nitrogen')
    ref.set_mole_fractions(x[[0,1,3]])
    def get(t):
        ref.update(cp.PT_INPUTS,p*1e5,float(t))
        q=ref.Q()
        return dict(q=None if q<0 or q>1 else q,rho=ref.rhomolar())
    sat=[]
    for q in (0.,1.):
        ref.update(cp.PQ_INPUTS,p*1e5,q)
        sat.append(ref.T())
    return dict(bubble_K=sat[0],dew_K=sat[1],at119=get(119.)),get
def fluid(x,p,k):
    def get(t):
        h,s,q,Z,L,V,tp,err=flash_k(float(t),p,x,k)
        return dict(q=q if 0<q<1 else None,indicator=q,rho=p*1e5/(Z*R*t),V=V,L=L,tpd=tp,err=err)
    # Extrapolation unnecessary. Bisection on negative TPD onset to a 1e-10 floor.
    def edge(a,b,dewside):
        for _ in range(45):
            m=(a+b)*.5
            split=stability(m,p,x,k)[0]<-1.e-10
            if split==dewside:a=m
            else:b=m
        return .5*(a+b)
    return dict(bubble_K=edge(85.,140.,False),dew_K=edge(140.,230.,True),at119=get(119.)),get
def check_tpd(k):
    # Independent grid/multistart vapor search. Bound on the trial point is not a phase fraction.
    from calibrate import phi
    x=sr[[0,1,3]];ii=[0,1,3];K=k[np.ix_(ii,ii)]
    l=phi(119.,PREF,x,ii,K,False)[0]+np.log(x)
    def obj(t):
        logits=np.r_[t,0.]
        lv=logits-np.logaddexp.reduce(logits)
        v=np.exp(lv)
        f,Z=phi(119.,PREF,v,ii,K,True)
        return v@(lv+f-l)
    trials=[minimize(obj,v,method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-12,maxiter=600)) for v in [[-1.,-8.],[0.,-3.],[1.,1.],[-3.,1.],[4.,-7.],[-4.,-4.]]]
    return [dict(tpd=q.fun,success=bool(q.success),log_odds=q.x) for q in trials]
def main():
    zero=np.zeros((4,4))
    kk=fitted()
    out={}
    for label,x in [('J03_mass',sr),('HAV_mass_hypothesis',mol([53,35,0,11])),('HAV_molar_hypothesis',np.array([53.,35.,0.,11.])/99),('HAV_simulation_mass',mol([53,36,0,11])),('HAV_simulation_molar',np.array([.53,.36,0.,.11]))]:
        data=dict(x=x)
        for mode in ['zero','new','PR','HEOS']:
            details,get=(fluid(x,PREF,zero if mode=='zero' else kk) if mode in ['zero','new'] else ext(mode,x,PREF))
            details['at_receiver']=get(C-157.)
            data[mode]=details
        out[label]=data
    for mode,mat in [('zero',zero),('new',kk)]:
        out['J03_mass'][mode]['independent_tpd']=check_tpd(mat)
    summary=json.loads((ROOT/'results/binary_regression.json').read_text())['summary']
    ranges=[(min(v['leave_one_out']),max(v['leave_one_out'])) for v in summary.values()]
    ranges_out=[]
    for corner in product(*ranges):
        k=zero.copy()
        for (i,j),v in zip([(3,0),(3,1),(0,1)],corner):k[i,j]=k[j,i]=v
        d,_=fluid(sr,PREF,k)
        ranges_out.append(dict(k=corner,Tb=d['bubble_K'],Q119=d['at119']['q']))
    out['leave_one_out_corners']=ranges_out
    a=out['J03_mass']
    assert a['zero']['at119']['q']==None and a['new']['at119']['q']!=None
    assert all(t['success'] for key in ['new','zero'] for t in a[key]['independent_tpd'])
    fig,axes=plt.subplots(1,2,figsize=(10.8,4.5),layout='constrained')
    t=np.linspace(111.,126.,101)
    curve={}
    for tag,lab,color in [('zero','PR, zero interactions','#a14c1d'),('new','PR, binary fits','#096b69'),('HEOS','HEOS reference','#24364d')]:
        d,get=fluid(sr,PREF,zero if tag=='zero' else kk) if tag!='HEOS' else ext(tag,sr,PREF)
        points=[get(float(v)) for v in t]
        q=np.array([u['q'] or 0. for u in points]);rho=np.array([u['rho'] for u in points])
        curve[tag]=dict(T_K=t,quality=q,density_mol_m3=rho)
        for ax,values in zip(axes,[q*100,rho/1000]):
            ax.plot(t-C,values,color=color,lw=2,label=lab,ls='--' if tag=='HEOS' else '-')
            ax.set_xlabel('Temperature (°C)')
    for ax in axes:
        ax.axvline(119.-C,ls=':',color='#555555')
        ax.grid(alpha=.18)
    axes[0].set(ylabel='Vapour (mol%)',title='First bubble and vapour fraction')
    axes[1].set(ylabel='Bulk molar density (kmol/m³)',title='Effect on storage density')
    axes[0].legend(loc='upper left',fontsize=8)
    fig.suptitle('SR at 4.11325 bar absolute   |   Dotted line marks 119 K',fontweight='bold')
    fig.savefig(ROOT/'figures/SR_phase_check.png',dpi=165);plt.close(fig)
    out['curves']=curve
    dump('SR_diagnosis',out)
    for key,v in a.items():
        if key!='x': print(key,v['bubble_K'],v['dew_K'],v['at119']['q'],v['at119']['rho'])
if __name__=='__main__':main()
