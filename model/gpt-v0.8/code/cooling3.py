"""Economic water use at fixed process setpoints and segmented conductance."""
from utilities3 import *
import casadi as ca
def main():
    data=value('economic')['nominal']['opt']['replay']
    water=data['ledger']['water'];col=value('utility_tests')['nominal']['C6']
    charts,axs=plt.subplots(2,2,figsize=(11,7.4),layout='constrained')
    curves,axs2=plt.subplots(2,2,figsize=(11,7.4),layout='constrained')
    out={}
    for i,(k,row) in enumerate(data['c6'].items()):
        t=np.array(water[k]['hot_C']);q=np.array(water[k]['q_MW'])
        sea=water[k]['inlet_C'];mmax=row['max_water'];umax=row['max_UA']
        lower=max(1.,max(250*q/(t-sea-.2)))
        X=ca.MX.sym('free',2);w=X[0]*mmax
        dt=ca.DM(t-sea)-250*ca.DM(q)/w
        a=dt[:-1];rat=(dt[1:]-a)/a
        flag=ca.fabs(rat)>1.e-6
        scale=ca.if_else(flag,ca.log(1+rat)/ca.if_else(flag,rat,1.),1-rat/2+rat**2/3)
        area=ca.dot(ca.DM(np.diff(q)),scale/a)
        cons=ca.vertcat(X[1]-area/umax,10.-250*q[-1]/w,dt-2.)
        solve=ca.nlpsol('cool','ipopt',dict(x=X,f=X[0],g=cons),{'ipopt.tol':1.e-9,'ipopt.max_iter':120,'ipopt.bound_relax_factor':0.,'print_time':False,'ipopt.print_level':0,'ipopt.sb':'yes'})
        attempts=[]
        for s in [[.5,.7],[.9,.9],[.75,.96]]:
            ans=solve(x0=s,lbx=[lower/mmax,.0],ubx=1.,lbg=0.,ubg=ca.inf)
            g=ans['g'].full().ravel()
            attempts.append(dict(ok=bool(solve.stats()['success'] and min(g)>-1e-6),water_kg_s=mmax*float(ans['x'][0]),available_fraction=float(ans['x'][1]),min_gap=2+min(g[2:]),slacks=g[:2],signed_lam_g=ans['lam_g'].full().ravel()[:2]))
        w0=min(a['water_kg_s'] for a in attempts if a['ok'])
        ref=col[k]['trials']['10.0']
        assert abs(w0-ref['water_kg_s'])<1e-4
        wmin=max(lower,ref['water_kg_s']*.85)
        W=np.linspace(wmin,mmax,101)
        U=np.linspace(.38,1.,71)
        g=np.array([np.diff(q)@gapmean(t-sea-250*q/v)[0] for v in W])
        res=umax*U[:,None]-g
        feasible=(res>=0)&(W[None,:]>=250*q[-1]/(10.))&(W[None,:]>=max(250*q/(t-sea-2)))
        gridbest=W[np.argwhere(feasible.any(axis=0))[0,0]]
        out[k]=dict(attempts=attempts,scalar=ref,difference_kg_s=w0-ref['water_kg_s'],grid_kg_s=gridbest,grid_step=W[1]-W[0])
        ax=axs.ravel()[i]
        plot=ax.contourf(W,U,res,14,cmap='BrBG')
        ax.contour(W,U,res,levels=[0],colors='k',linewidths=1.)
        ax.axvline(250*q[-1]/10.,color='#ba4d23',ls='--')
        ax.scatter(w0,ref['online'],color='red',s=45,edgecolors='white',clip_on=False,zorder=4)
        ax.set(xlim=(W[0],W[-1]),ylim=(U[0],1.),xlabel='Water (kg/s)',ylabel='Online fraction',title=k+'  /  UA reserve (MW/K)')
        charts.colorbar(plot,ax=ax)
        ax=axs2.ravel()[i];tout=sea+250*q[-1]/W
        ax.plot(tout,W,c='#195874',label='Water demand')
        ax.axvline(sea+10,c='#b14925',ls='--',label='Outlet cap')
        ax.axhline(mmax,c='#8a6c3a',ls=':',label='Maximum flow')
        ax.axhline(max(250*q/(t-sea-2)),ls='-.',c='#744579',label='2 K approach')
        ax.axhline(wservice(t,q,sea,max(t)+30.,umax,mmax)['water_kg_s'],ls='--',c='#145a3c',label='Area and gap floor')
        ax.scatter(ref['out_C'],w0,c='red',s=22,zorder=3)
        ax.set(title=k,xlabel='Water outlet (°C)',ylabel='Water (kg/s)')
        ax.legend(fontsize=7)
        print(k,w0,gridbest,flush=True)
    charts.suptitle('C6  /  Water and conductance at fixed refrigerant outlets')
    charts.supxlabel('Solid line = required area. Dashed line = 10 K water rise. Red marker = minimum water.',fontsize=9)
    curves.suptitle('C6  /  Cost and limiting water rates at nominal duties')
    for fig,n in [(charts,'C6_contours'),(curves,'C6_cost')]:
        fig.savefig(ROOT/'figures'/f'{n}.png',dpi=145);plt.close(fig)
    dump('C6_opt',out)
if __name__=='__main__':main()
