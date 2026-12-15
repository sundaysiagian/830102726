from cascade import *
from scipy.optimize import brentq
from feedcool import plt
DES=[26.,8.7,3.3,20.,2.6,44.01325,2.5,15.]
K='ABLS'
def blocks(r):
    d=r['input']
    a,b1,l,s=np.array(d['ends_C'])+C
    pa,am,al,pl,ll,ps,sl,sm=d['P']
    ta=d['feedcooled_C']+C
    tc=d['water_C']+C+6.
    F,X=d['F'],d['x']
    f2,z2=scrub(F,X)
    ma,mb,ml,ms=r['flows']
    ca,cb,cl,cs=np.array(d['returns_C'])+C
    hotA=[('NG',X,62.,ta,a,F),('SR',sr,ps,tc,a,ms),('LR',lr,pl,tc,a,ml),('PR to B',pr,pa,tc,a,mb)]
    hotB=[('NG',z2,62.,a-6.,b1,f2),('SR',sr,ps,a,b1,ms),('LR',lr,pl,a,b1,ml)]
    hotL=[('NG',z2,62.,b1,l,f2),('SR',sr,ps,b1,l,ms)]
    hotS=[('NG',z2,62.,l,s,f2)]
    return {'A':(hotA,pr,pa,am,tc,a,ca,0.),'B':(hotB,pr,pa,al,a,b1,cb,0.),
            'L':(hotL,lr,pl,ll,b1,l,cl,0.),'S':(hotS,sr,ps,sl,l,s,cs,r['recovery_MW']*1000/ms)}
def segment(block,n=32,m=None,offset=0.,full=False,part=None):
    hot,x,ph,p,ti,to,ret,w=block
    if part!=None:hot=hot[:1] if part=='NG' else hot[1:]
    to+=offset
    hot=[(label,y,h,t,u+offset,f) for label,y,h,t,u,f in hot]
    ext=sum(f*(H(y,h,t)-H(y,h,u)) for label,y,h,t,u,f in hot)
    hin=H(x,ph,ti)
    if m==None:m=ext/(H(x,p,ret)-hin+w)
    else:ret=Th(x,p,hin+ext/m-w)
    h0=H(x,ph,to)-w
    res=profile(hot+[('Self',x,ph,ti,to,m)],x,p,h0,ret,m,n,full)
    res.update(m_kg_s=m,m_mol_s=m/(M@x),ret_C=ret-C,out_C=to-C)
    return res
def view(rows,name,title):
    fig,axs=plt.subplots(2,len(rows),figsize=(5*len(rows)+1,5.4),squeeze=False,height_ratios=[2,1],layout='constrained')
    for j,(k,r) in enumerate(rows.items()):
        ax,bx=axs[:,j]
        q=r['q_MW']
        for label,t in r['hot_C'].items():ax.plot(q,t,label=label,lw=1.8)
        ax.plot(q,r['cold_C'],color='#112f40',ls='--',label='Return')
        ax.set(title=k,ylabel='Temperature (°C)')
        ax.legend(fontsize=7,ncol=2)
        bx.plot(q,r['gap_K'],color='#116e73',lw=2)
        bx.axhline(2,ls=':',color='#be5232')
        i=np.argmin(r['gap_K'])
        bx.scatter(q[i],r['gap_K'][i],color='#be5232',zorder=5)
        bx.set(xlabel='Heat from cold end (MW)',ylabel='Minimum gap (K)',title=f"Pinch {r['min_K']:.3f} K at {q[i]:.2f} MW")
    fig.suptitle(title,fontweight='bold')
    fig.savefig(ROOT/'figures'/name);plt.close(fig)
def study(item):
    r=calc(DES,N=0)
    bl=blocks(r)
    title,ids,part={2:('NG precooling','AB','NG'),3:('Refrigerant precooling','AB','MR'),4:('Liquefaction','L',None),5:('Subcooling','S',None)}[item]
    rows={}
    for k in ids:
        root=bl[k]
        row=segment(root,96,part=part,full=True)
        row['mesh']={}
        for n in [24,48,192]:
            a=segment(root,n,part=part)
            row['mesh'][n]=[a['min_K'],a['UA_MW_K']]
        m=row['m_kg_s']
        if row['UA_MW_K']!=None:
            U=row['UA_MW_K']
            def resid(dt):
                y=segment(root,96,m=m,offset=dt,part=part)
                return (y['UA_MW_K'] or 1e6)-U
            try:
                shift=brentq(resid,-.01,.012,xtol=1e-7)
                row.update(fixed_UA_shift_K=shift,fixed_UA_residual=resid(shift))
            except ValueError as e:row['closure_failure']=str(e)
        rows[k]=row
        print(item,k,[row.get(t) for t in ('m_kg_s','Q_MW','min_K','UA_MW_K','fixed_UA_shift_K')],row['mesh'],flush=True)
    dump(f'C{item}',rows)
    view(rows,f'C{item}_profiles.png',title)
if __name__=='__main__':
    for i in range(2,6):study(i)
