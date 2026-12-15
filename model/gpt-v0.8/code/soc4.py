"""Test one measured branch rate at a time under the joint, fixed-area objective."""
from reconcile import *
import csv
def compact_hold(m,ip,nom,ix,setpoint):
    u=np.array(nom['sol']['u'])
    if abs(u[ix]-setpoint)<1.e-7:
        return dict(ok=True,loss_kW=0.,setpoint=setpoint,method='same verified dispatch',u=u)
    s={ix:setpoint}
    a=dict(ok=False,setpoint=setpoint,attempts=[])
    if not (m.min[ix]<=setpoint<=m.max[ix]):
        return dict(**a,reason='violates branch bound')
    for name,solve in [('SLSQP',lambda:m.solve(u,s)),('IPOPT',lambda:ip.solve(u,s))]:
        v=solve()
        a['attempts'].append(dict(method=name,msg=v['msg'],ok=v['ok'],slack=min(v['margins']),equality=max(abs(v['eq']))))
        if v['ok']:
            d=refine(m,v['u'],s,True)
            a['attempts'][-1].update(direct=d['success'],status=d.get('failure',d['sol']['msg']))
            if d['success']:
                t=d['sol'];r=d['replay'];loss=(r['net_MW']-nom['replay']['net_MW'])*1.e3
                assert abs(t['u'][ix]-setpoint)<1.e-6 and loss>-.01
                return dict(ok=True,setpoint=setpoint,loss_kW=loss,method=name+' then corrected SLSQP',attempts=a['attempts'],active=list(t['active']),u=t['u'],audit=r['audit'])
    return dict(**a,reason='no accepted corrected trial')
def main():
  with threadpool_limits(limits=1):
    data=value('economic');data['Water4']=dict(opt=value('water4'))
    old=value('soc_operating')
    mass0=np.array(data['nominal']['opt']['sol']['u'][:6]);D=np.empty((6,4));probes={}
    for col,(lab,delta) in enumerate([('flow',.1),('feedT',1./3.),('sea',1./6.),('ethane',.1)]):
        both=[]
        for sign in [-1,1]:
            label=lab+str(sign);kw=old['probes'][label]['kw'].copy()
            kw['X']=np.array(kw['X'])
            mod=Fixed('nominal',kw);oracle=Ip(mod)
            x=oracle.solve()
            if not x['ok']:x=mod.solve()
            assert x['ok']
            assert abs(x['ratios'][1]-old['probes'][label]['response'][0])<1.e-6
            both.append(x['u'][:6])
            probes[label]=compact(x)
        D[:,col]=(both[1]-both[0])/(2.*delta)
    H=np.c_[np.eye(6),-D];Fmat=np.vstack([D,np.eye(4)])
    assert np.max(abs(H@Fmat))<1.e-8
    out=dict(nominal=mass0,D=D,H=H,F=Fmat,HF=H@Fmat,probes=probes,branches=tags,cases={},sensor={})
    cases=['nominal','Flow-','Flow+','FeedT-','FeedT+','C2-','C2+','Sea-','Water4','Sea+ limited']
    table=[]
    for n in cases:
        m=Fixed('nominal',kw=dict(water=4.)) if n=='Water4' else Fixed(n)
        nom=data[n]['opt'];ip=Ip(m)
        d=np.array(old['cases'][n]['d'])
        set_H=mass0+D@d
        out['cases'][n]={}
        for ix,lab in enumerate(tags):
            cv={}
            for kind,target in [('fixed',mass0[ix]),('Hy',set_H[ix])]:
                q=compact_hold(m,ip,nom,ix,target)
                cv[kind]=q
                table.append([n,lab,kind,nom['sol']['u'][ix],target,q['ok'],q.get('loss_kW'),q.get('reason','')])
            out['cases'][n][lab]=cv
        print('Flow tests',n,[sum(s[key]['ok'] for s in out['cases'][n].values()) for key in ('fixed','Hy')],flush=True)
        if n=='nominal':
            for i in [4,5]:
                for err in [-.005,-.001,.001,.005]:
                    label=tags[i]+str(err)
                    out['sensor'][label]=dict(branch=tags[i],relative_bias=err,**compact_hold(m,ip,nom,i,mass0[i]/(1+err)))
        dump('branch_holds',out)
    summary={}
    for j in tags:
        summary[j]={}
        for key in ['fixed','Hy']:
            vals=[a[j][key]['loss_kW'] for a in out['cases'].values() if a[j][key]['ok']]
            summary[j][key]=dict(count=len(vals),worst_kW=max(vals),mean_feasible_kW=np.mean(vals))
    print('Hold test summaries',[(k,q['fixed']['count'],q['Hy']['count']) for k,q in summary.items()],flush=True)
    out['summary']=summary
    dump('branch_holds',out)
    with (ROOT/'results/branch_holds.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['case','branch','law','optimum kg/s','tested kg/s','accepted','loss kW','failure']);w.writerows(table)
    from matplotlib.colors import LogNorm
    from matplotlib.patches import Rectangle
    fig,axes=plt.subplots(1,2,figsize=(12,5.6),layout='constrained')
    good=[r[6] for r in table if r[5]]
    scale=LogNorm(vmin=.01,vmax=max(1.,max(good)))
    for ax,law in zip(axes,['fixed','Hy']):
        a=np.array([[out['cases'][n][j][law].get('loss_kW',np.nan) for j in tags] for n in cases])
        im=ax.imshow(np.maximum(a,.01),norm=scale,cmap='YlGnBu',aspect='auto')
        for (i,j),item in np.ndenumerate(a):
            if np.isnan(item):
                ax.add_patch(Rectangle((j-.5,i-.5),1,1,facecolor='#f1ded7'))
                ax.text(j,i,'×',ha='center',va='center',color='#872f1a',fontsize=13)
            else:ax.text(j,i,f'{max(0.,item):.2f}',ha='center',va='center',fontsize=8,color='white' if scale(max(.01,item))>.57 else '#11293a')
        ax.set(xticks=range(6),xticklabels=tags,yticks=range(10),yticklabels=cases,title='Fixed nominal kg/s' if law=='fixed' else 'Local measurement combination')
    fig.colorbar(im,ax=axes,label='Extra shaft demand (kW, logarithmic colour scale)')
    fig.suptitle('Economic loss with one branch held at a time')
    fig.supxlabel('× No accepted full replay. Colour floor 0.01 kW. Other controls reoptimised.',fontsize=9)
    fig.savefig(ROOT/'figures/branch_holds.png',dpi=145);plt.close(fig)
if __name__=='__main__':main()
