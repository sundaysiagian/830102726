"""Interaction sensitivity and pressure scenarios. Direct replay of internal pinches."""
from studies import *
from operation import value

def screen():
    base=value('optimum')['replay']['net_MW']
    k=fitted();saved=k.copy()
    rows={}
    try:
        for i,j in [(3,0),(3,1),(0,1)]:
            key=species[i]+'-'+species[j];rows[key]={}
            for scale in [.9,1.1]:
                k[:]=saved
                k[i,j]=k[j,i]=saved[i,j]*scale
                sat.cache_clear()
                m=Model();v=m.solve(multi=False)
                if not v['ok']:raise ValueError('kij case failed')
                r,a=m.replay(v['u'],192)
                rows[key][str(scale)]=dict(kij=k[i,j],MW=r['net_MW'],change_MW=r['net_MW']-base,ratios=v['ratios'],min_K=min(o['min_K'] for o in a.values()),u=v['u'])
    finally:
        k[:]=saved;sat.cache_clear()
    dump('interaction_sensitivity',rows)
def pressure():
    cases=[]
    for sl in [2.5,2.75,3.,3.3,3.5,3.8,4.11325]:
        P=DES.copy();P[6]=sl;P[7]=24.
        d=calc(P,N=0)
        b=blocks(d)['S']
        r=segment(b,384,full=True)
        # Locate local continuous minima on the heat curve with independent pressure-enthalpy flashes.
        hot,x,ph,p,ti,to,ret,w=b
        m=r['m_kg_s']
        def gap(f):
            t=to+(ti-to)*f
            cold=H(x,ph,t)-w+sum(mh*(H(xx,pp,u+(v-u)*f)-H(xx,pp,u)) for _,xx,pp,v,u,mh in hot)/m
            return min([t]+[u+(v-u)*f for _,xx,pp,v,u,mh in hot])-Th(x,p,cold)
        from scipy.optimize import minimize_scalar
        g=r['gap_K'];candidates=[(0.,gap(0.)),(1.,gap(1.))]
        for i in range(1,384):
            if g[i]<g[i-1] and g[i]<=g[i+1]:
                q=minimize_scalar(gap,bounds=((i-1)/384,(i+1)/384),method='bounded',options={'xatol':1e-9})
                candidates.append((q.x,q.fun))
        fraction,minimum=min(candidates,key=lambda a:a[1])
        cases.append(dict(P_bar=p,feed_C=d['S']['letdown_C'],beta=d['S']['letdown_beta'],cold_terminal_K=d['S']['cold_end_K'],min_K=minimum,temperature_fraction=fraction,profile=r))
    dump('SR_pressure',cases)
    fig,ax=plt.subplots(figsize=(8,4.6),layout='constrained')
    for v,col in zip([cases[i] for i in [0,2,4,6]],['#16786a','#245672','#995d1c','#9c3439']):
        a=v['profile'];xx=100*a['q_MW']/a['Q_MW'];ax.plot(xx,a['gap_K'],label=f"{v['P_bar']:g} bar",color=col,lw=2)
    ax.axhline(0,color='#222222',lw=1.2);ax.axhline(2,color='#818181',ls='--',lw=1,label='2 K limit')
    ax.set(xlim=(0,26),ylim=(-1.8,10),ylabel='Hot minus cold temperature (K)',xlabel='Heat transferred from cold end (%)',title='Subcooler cold end at fixed thermal targets')
    ax.legend(fontsize=8,ncol=3);ax.grid(alpha=.15)
    fig.savefig(ROOT/'figures/SR_pressure.png',dpi=175);plt.close(fig)
def main():
    screen();pressure()
if __name__=='__main__':main()
