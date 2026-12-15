"""Fixed-geometry cost map, price tests and uncertain equipment parameters."""
from nlp3 import *
def shares(m,u):
    a=economics(u,*m.pars)
    powers=(np.array([65,32,65])-a[1:4])*m.motor
    hb=m.pars[2]+(m.pars[0]+m.pars[1]@u[:6])/u[:6]
    w1=train((hb[2:4]@u[2:4])/sum(u[2:4]),u[7],u[6],pr,fitted(),242.,m.eta)[0]
    high=(1000*powers[0]-sum(u[2:4])*w1)/sum(u[:4])
    out=np.r_[u[:2]*high/1000,u[2:4]*(high+w1)/1000,powers[1],powers[2]-m.wx*u[5]/1000]
    assert abs(sum(out)-a[0])<1e-7
    return out
def price_test(m,x,ix):
    steps=np.arange(-6,7)*[.0015,.0015,.001,.001,.0006,.00038][ix]
    rows=[]
    for rel in steps:
        v=x[ix]*(1.+rel)
        r=m.solve(x,{ix:v},ftol=1e-7)
        if r['ok']:
            u=r['u']
            pieces=shares(m,u)
            rows.append(dict(flow=u[ix],local=pieces[ix],external=sum(pieces)-pieces[ix],MW=sum(pieces),active=list(r['active']),u=u))
    if len(rows)<2:return dict(rows=rows,status='insufficient feasible range')
    j=min(range(len(rows)),key=lambda j:abs(rows[j]['flow']-x[ix]))
    li=rows[max(0,j-1)];ri=rows[min(len(rows)-1,j+1)]
    slope=(ri['external']-li['external'])/(ri['flow']-li['flow'])
    trials=[]
    for factor in [.7,1,1.3]:
        v=min(rows,key=lambda d:d['local']+d['flow']*slope*factor)
        trials.append(dict(scale=factor,active=v['active'],flow=v['flow'],MW=v['MW'],change_flow_pct=(v['flow']/x[ix]-1)*100,change_MW_pct=(v['MW']/rows[j]['MW']-1)*100,switch=set(rows[j]['active'])!=set(v['active'])))
    return dict(rows=rows,slope=slope,trials=trials,base_active=rows[j]['active'])
def main():
 with threadpool_limits(limits=1):
    m=Fixed('nominal');best=value('economic')['nominal']['opt'];x=np.array(best['sol']['u'])
    ref=m.solve(x)
    assert ref['ok']
    inputs={}
    for tag in ['eta_compressor','eta_motor']+['UA_'+s for s in tags]:
        vals=[]
        for mult in [.9,1.1]:
            opts={}
            if tag=='eta_motor':
                if .97*mult>1.:
                    vals.append(dict(ok=False,reason='efficiency above unity'));continue
                opts['motor']=.97*mult
            elif tag=='eta_compressor':opts['eta']=.82*mult
            else:
                areas=design();areas[tag[3:]]*=mult;opts['ua']=areas
            mm=Fixed('nominal',**opts)
            ip=Ip(mm)
            runs=[mm.solve(x),ip.solve()]
            good=[v for v in runs if v['ok']]
            if not good:vals.append(dict(ok=False,reason='no converged trial',status=[q['msg'] for q in runs]));continue
            s=min(good,key=lambda q:q['net_MW'])
            vals.append(dict(ok=True,change_MW=s['net_MW']-ref['net_MW'],u=s['u'],objective=s['net_MW'],slacks=s['margins']))
        inputs[tag]=vals
        print(tag,[q.get('change_MW') for q in vals],flush=True)
    dump('equipment_sensitivity',inputs)
    p={}
    for i,k in enumerate(tags):
        p[k]=price_test(m,ref['u'],i)
        print(k,len(p[k]['rows']),[v['switch'] for v in p[k].get('trials',[])],flush=True)
    dump('price_profiles',p)
    # Each column holds the SR flow fixed. Other four thermal balances and
    # flow choices are optimized at that flow. SR split changes compression only.
    rates=ref['u'][5]+np.arange(-13,26)*.018
    pm=np.linspace(23.,26.,56)
    grid=np.full((len(pm),len(rates)),np.nan)
    rows=[]
    for j,ms in enumerate(rates):
        r=m.solve(ref['u'],{5:ms},ftol=1e-7)
        if not r['ok']:continue
        y=r['u'].copy()
        for i,pp in enumerate(pm):
            y[10]=pp
            obj=economics(y,*m.pars)
            if min(obj[1:])>=-1.e-6:grid[i,j]=obj[0]
        rows.append(dict(index=j,u=r['u'],MW=r['net_MW'],g=r['margins']))
    i,j=np.unravel_index(np.nanargmin(grid),grid.shape)
    assert grid[i,j]>=ref['net_MW']-.0001
    dump('thermal_grid',dict(column=rows,p_bar=pm,mass_rates=rates,NLP_MW=ref['net_MW'],best_grid_MW=grid[i,j],best_P=pm[i],best_kg_s=rates[j],feasible_nodes=int(np.isfinite(grid).sum()),grid=[[float(v) if np.isfinite(v) else None for v in row] for row in grid]))
    fig,(ax,bx)=plt.subplots(1,2,figsize=(11.5,4.8),layout='constrained')
    ax.set_facecolor('#e4e9eb')
    cs=ax.contourf(rates/m.f2,pm,1000*(grid-ref['net_MW']),levels=16,cmap='viridis')
    fig.colorbar(cs,ax=ax,label='Extra shaft power (kW)')
    ax.scatter(x[5]/m.f2,x[10],s=60,c='#da5025',edgecolors='white',label='Replayed solution')
    ax.scatter(rates[j]/m.f2,pm[i],marker='+',c='white',s=70,label='Grid minimum')
    ax.set(title='SR ratio and split pressure',xlabel='R2 (kg/kg)',ylabel='SR intermediate pressure (bar absolute)')
    ax.legend(fontsize=8)
    fx=[rates[q['index']]/m.f2 for q in rows]
    bx.plot(fx,[1000*(q['MW']-ref['net_MW']) for q in rows],c='#03574c',lw=2)
    bx.axvline(x[5]/m.f2,ls='--',color='#b34c1c',label='Selected setpoint')
    bx.legend();bx.set(title='Cost with split pressure reoptimised',xlabel='R2 (kg/kg)',ylabel='Extra shaft power (kW)')
    fig.supxlabel('Smooth pressure–enthalpy map. Grey regions have no accepted grid solution.',size=9)
    fig.savefig(ROOT/'figures/fixed_contour.png',dpi=155);plt.close(fig)
    fig,(ax,bx)=plt.subplots(2,1,figsize=(9.5,7.4),layout='constrained',sharex=True)
    ax.plot(fx,[q['MW'] for q in rows],c='#126759',lw=2)
    ax.set(title='Conditional fixed-area cost and feasibility margins',ylabel='Shaft demand (MW)')
    g=np.array([q['g'] for q in rows])
    us=np.array([q['u'] for q in rows])
    for i,k in enumerate(m.labels):
        bx.plot(fx,g[:,i]/max(np.max(abs(g[:,i])),.005),lw=1.,label=k)
    for jj in range(11):
        bx.plot(fx,(us[:,jj]-m.min[jj])/(m.max[jj]-m.min[jj]),color='grey',alpha=.35,lw=.75,label='Variable lower bounds' if jj==0 else None)
        bx.plot(fx,(m.max[jj]-us[:,jj])/(m.max[jj]-m.min[jj]),color='grey',alpha=.35,ls='--',lw=.75,label='Variable upper bounds' if jj==0 else None)
    bx.axhline(0,c='k',lw=.7);bx.set(ylabel='Scaled slack',xlabel='R2 (kg/kg)',ylim=(-.1,1.1))
    for a in [ax,bx]:a.axvline(x[5]/m.f2,ls=':',c='#bb4416')
    bx.legend(fontsize=7,ncols=4,loc='upper center',bbox_to_anchor=(.5,-.21))
    fig.savefig(ROOT/'figures/fixed_cost.png',dpi=155);plt.close(fig)
if __name__=='__main__':main()
