"""Disturbance economics at fixed HP product target. No exogenous temperature is manipulated."""
from studies import *
from scipy.optimize import minimize_scalar
from ratiofig import sketch
from collections import OrderedDict
def cases():
    return OrderedDict([('nominal',{}),('Flow-',dict(F=.9*feed)),('Flow+',dict(F=1.1*feed)),('FeedT-',dict(feedT=27.)),('FeedT+',dict(feedT=33.)),('Sea-',dict(water=3.)),('Sea+',dict(water=9.)),('C2-',dict(X=z+np.array([.005,-.005,0.,0.]))),('C2+',dict(X=z+np.array([-.005,.005,0.,0.])))])
def runall():
    report={}
    for name,kw in cases().items():
        print('running',name,flush=True)
        m=Model(**kw)
        out=m.solve(multi=False)
        if not out['ok']:raise ValueError('unresolved '+name)
        if name=='nominal':
            origin=out['ratios']
            pressure=out['u'][4]
        v=out['u']
        # retain all inequalities when fixing either or both ratios
        gg=ca.vertcat(m.g,m.ratios)
        solver=ca.nlpsol('held','ipopt',dict(x=m.x,f=m.obj,g=gg),{**opts,'ipopt.max_iter':85,'ipopt.tol':1e-8,'ipopt.bound_relax_factor':0.})
        losses={}
        for k,mask in [('R1',[True,False]),('R2',[False,True]),('both',[True,True])]:
            mask=np.array(mask)
            if max(abs(out['ratios'][mask]-origin[mask]))<2e-9:
                losses[k]=dict(feasible=True,MW=0.,basis='optimum already satisfies ratio to 2e-9')
                continue
            lb=np.r_[np.zeros(len(m.names)),np.where(mask,origin,-np.inf)]
            ub=np.r_[np.full(len(m.names),np.inf),np.where(mask,origin,np.inf)]
            r=solver(x0=v,lbx=m.lb,ubx=m.ub,lbg=lb,ubg=ub)
            g=r['g'].full().ravel()
            error=max(0.,max(lb-g),max(g-ub))
            ok=bool(solver.stats()['success'] and error<2e-6)
            losses[k]=dict(feasible=ok,MW=float(r['f'])-out['MW'] if ok else None,violation=error,status=solver.stats()['return_status'],u=r['x'].full().ravel())
        # At fixed cold targets an exact pressure-only replay is independent of return-flow choices.
        rr,bundles=m.replay(v,48)
        report[name]=dict(inputs=m.kw,strict_feed_cooler_feasible=bool(m.cool_ok),solution=out,ratio_losses=losses,active_gap_K={k:a['min_K'] for k,a in bundles.items()},replay_MW=rr['net_MW'],driver_margins=rr['driver_margin_MW'],R3=0.)
        print(name,v,out['MW'],out['ratios'],[(k,b['MW']) for k,b in losses.items()],flush=True)
    # Central optimal sensitivity using dimensionless +/- one disturbance.
    labels=('Flow','FeedT','Sea','C2')
    slope=np.array([(report[k+'+']['solution']['u'][4]-report[k+'-']['solution']['u'][4])/2 for k in labels])
    Hrow=np.r_[1.,-slope]
    F=np.vstack((slope,np.eye(4)))
    for name,item in report.items():
        vec=np.array([1. if name==k+'+' else -1. if name==k+'-' else 0. for k in labels])
        sol=item['solution']
        base=sol['u']
        for rule,pred in [('fixed_mid_bar',pressure),('Hy',pressure+slope@vec)]:
            actual=np.clip(pred,12.,26.)
            p=DES.copy();p[7]=float(actual)
            r=calc(p,returns=base[:4],N=0,**item['inputs'])
            feasible=bool(min(r['driver_margin_MW'])>=0 and r['discharge_C'][3]-item['inputs']['water']-6>=2)
            item[rule]=dict(request_bar=pred,actual_bar=actual,loss_MW=r['net_MW']-item['replay_MW'] if feasible else None,feasible=feasible)
    dump('soc',dict(order=['Pmid','dF','dTin','dSea','dxC2'],H=Hrow,F=F,nullspace_error=Hrow@F,pressure_reference_bar=pressure,scenarios=report))
    print('H',Hrow,flush=True)
    return report
def main():
    r=runall()
    fig,axs=plt.subplots(1,2,figsize=(10,4.7),layout='constrained')
    ax,bx=axs
    names=list(r)[1:]
    for i,k in enumerate(['fixed_mid_bar','Hy']):
        val=[r[n][k]['loss_MW']*1000 for n in names]
        ax.barh(np.arange(len(names))+.35*i,val,height=.33,label=['Fixed pressure','Measurement combination'][i],color=['#1e586e','#c17c32'][i])
    ax.set(yticks=np.arange(len(names))+.17,yticklabels=names,xlabel='Net shaft loss (kW)',title='One remaining pressure choice')
    ax.legend(fontsize=8)
    for i,k in enumerate(['R1','R2']):
        bx.plot([(r[n]['solution']['ratios'][i]/r['nominal']['solution']['ratios'][i]-1)*100 for n in names],np.arange(len(names)),marker='o',label=k)
    bx.set(yticks=np.arange(len(names)),yticklabels=names,xlabel='Change from nominal (%)',title='Economic mass ratios')
    bx.legend()
    fig.suptitle('One-at-a-time disturbances  |  Sea+ relaxes the gas cooler target')
    fig.savefig(ROOT/'figures/SOC.png');plt.close(fig)
if __name__=='__main__':main()
