from studies import *
from scipy.optimize import minimize_scalar
def main():
    m=Model()
    best=json.loads((ROOT/'results/optimum.json').read_text())['solution']
    u=np.array(best['u'])
    # Use dedicated shaft contribution for each block, accounting for expansion at S.
    w1=interp(m.x[1],m.lb[1],m.ub[1],lambda t:compressor(pr,DES[2],t+C,DES[1])[0])
    bpower=m.flow[1]*w1/1000
    pieces=ca.vertcat(m.shaft[0]-bpower,bpower,m.shaft[1],m.obj-m.shaft[0]-m.shaft[1])
    fc=ca.Function('parts',[m.x],[m.obj,pieces,m.flow,m.g])
    def grid(us):
        return tuple(r.full() for r in fc.map(us.shape[1],'serial')(us))
    # Interface price is the marginal change in the other blocks per kg/s of this circuit.
    result={}
    for i,k in [(1,'B to A'),(2,'LR to precooling'),(3,'SR to liquefaction and precooling')]:
        lo=m.lb[i];hi=m.ub[i]
        def get(t):
            a=u.copy();a[i]=t
            J,P,F,G=fc(a)
            return float(J),float(P[i]),float(F[i]),min(G.full().ravel())
        l=get(max(lo,u[i]-.001));r=get(min(hi,u[i]+.001))
        price=(r[0]-l[0]-r[1]+l[1])/(r[2]-l[2])
        row=[]
        for ratio in [.7,1,1.3]:
            def obj(t):
                J,P,F,G=get(t)
                return P+price*ratio*F+1e4*max(-G,0.)
            trial=minimize_scalar(obj,bounds=(lo,hi),method='bounded',options={'xatol':1e-8})
            t=min([lo,hi,trial.x,u[i]],key=obj)
            J,P,F,G=get(t)
            row.append(dict(price_factor=ratio,local_setpoint_C=t,whole_plant_MW=J,local_direct_MW=P,interface_kg_s=F,active_bound='low' if abs(t-lo)<1e-5 else 'high' if abs(t-hi)<1e-5 else 'interior',min_slack=G,flow_change_percent=100*(F/best['flows'][i]-1),global_cost_change_percent=100*(J/best['MW']-1)))
        result[k]=dict(marginal_MW_per_kg_s=price,trials=row)
    dump('coupling',result)
    print('price',[(k,v['marginal_MW_per_kg_s'],[(round(y['flow_change_percent'],4),y['active_bound']) for y in v['trials']]) for k,v in result.items()])
    desc=['A return (°C)','B return (°C)','LR return (°C)','SR return (°C)','SR intermediate pressure (bar abs)']
    tests={}
    for i,j,tag in [(0,1,'C2_C3'),(2,3,'C4_C5'),(3,4,'plant')]:
        xx=np.linspace(m.lb[i],m.ub[i],42)
        yy=np.linspace(m.lb[j],m.ub[j],43)
        X,Y=np.meshgrid(xx,yy)
        U=np.tile(u[:,None],(1,X.size));U[i]=X.ravel();U[j]=Y.ravel()
        J,P,F,G=grid(U)
        V=np.where(G.min(axis=0)>=-1e-7,J.ravel(),np.nan).reshape(X.shape)
        which=np.unravel_index(np.nanargmin(V),X.shape)
        tests[tag]=dict(grid_MW=V[which],x=X[which],y=Y[which],vs_NLP_MW=V[which]-best['MW'])
        fig,ax=plt.subplots(figsize=(6.7,4.6),layout='constrained')
        ax.set_facecolor('#dedddb')
        cs=ax.contourf(X,Y,V,18,cmap='viridis')
        ax.scatter(u[i],u[j],color='#cb471f',edgecolors='white',s=70,zorder=6,clip_on=False,label='IPOPT')
        ax.plot(X[which],Y[which],'+',color='#111111',ms=11,clip_on=False,label='Grid minimum',zorder=7)
        ax.set(xlabel=desc[i],ylabel=desc[j],title='Joint net work  |  Other decisions fixed at optimum')
        ax.legend(loc='best')
        fig.colorbar(cs,ax=ax,label='Net shaft work (MW)')
        fig.savefig(ROOT/'figures'/f'{tag}_contour.png');plt.close(fig)
    dump('grid_checks',tests)
    print(tests)
    for i,tag in enumerate(['C2_C3_A','C2_C3_B','C4','C5','plant']):
        xs=np.linspace(m.lb[i],m.ub[i],90)
        U=np.tile(u[:,None],(1,len(xs)));U[i]=xs
        J,P,F,G=grid(U)
        fig,(ax,bx)=plt.subplots(2,1,figsize=(7.3,5.5),layout='constrained',sharex=True,height_ratios=[1,1])
        ax.plot(xs,J.ravel(),lw=2,color='#0b6e69')
        ax.scatter(u[i],best['MW'],color='#c04c2b',clip_on=False,zorder=5)
        ax.set(ylabel='Net work (MW)',title='Cost and constraint margins  |  Other decisions fixed')
        for a in (ax,bx):
            for x0 in [xs[0],xs[-1]]:a.axvline(x0,color='#a94223',ls='--',lw=1.3,clip_on=False)
        # Each line normalized by its own positive scale. Preserve zero and sign.
        for rr in G[:-8]:bx.plot(xs,rr/max(.01,max(abs(rr))),lw=.5,color='#889eab',alpha=.32)
        bx.plot(xs,np.min(G[:-8]/np.maximum(.01,abs(G[:-8]).max(axis=1))[:,None],axis=0),lw=1.5,color='#163952',label='Internal gap envelope')
        for rr,label in zip(G[-8:],m.names[-8:]):bx.plot(xs,rr/max(.01,max(abs(rr))),lw=1,label=label)
        bx.plot(xs,(xs-xs[0])/(xs[-1]-xs[0]),ls='--',color='#ce5e31',label='Lower bound')
        bx.plot(xs,(xs[-1]-xs)/(xs[-1]-xs[0]),ls=':',color='#ce5e31',label='Upper bound')
        bx.axhline(0,color='k',lw=.6)
        bx.set(xlabel=desc[i],ylabel='Scaled margin',ylim=(-.13,1.1))
        bx.legend(fontsize=7,ncol=3,loc='upper center',bbox_to_anchor=(.5,-.26))
        fig.savefig(ROOT/'figures'/f'{tag}_cost.png');plt.close(fig)
if __name__=='__main__':main()
