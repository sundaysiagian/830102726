"""Final nominal profiles, active-set ranks, connection audit and report appendix."""
from dispatch import *
from feedcool import plt
from collections import Counter
def profiles(m,r,u):
    p=r['P'];bl=blocks(calc(p,returns=r['returns_C'],swout=12.,N=0,**m.kw))
    fig,axes=plt.subplots(3,2,figsize=(11,10),layout='constrained')
    out={}
    for i,(tag,ax) in enumerate(zip(tags,axes.flat)):
        a=segment(bl[tag[0]],384,m=u[i],part=tag[1:] or None,full=True)
        assert abs(a['min_K']-r['branches'][tag]['fine_min_K'])<1e-5
        out[tag]=a
        q=np.array(a['q_MW']);q=q/q[-1]
        for k,t in a['hot_C'].items():ax.plot(q,t,lw=1.7,label=k)
        ax.plot(q,a['cold_C'],lw=1.6,c='#153552',ls='--',label='Return')
        j=np.argmin(a['gap_K'])
        ax.plot([q[j]]*2,[a['cold_C'][j],a['cold_C'][j]+a['gap_K'][j]],c='#b54719',lw=3,marker='o',ms=3)
        ax.set(title=f"{tag}    /    {a['Q_MW']:.2f} MW    /    minimum {a['min_K']:.3f} K",ylabel='Temperature (°C)',xlabel='Heat fraction from cold end')
        ax.grid(alpha=.18);ax.legend(fontsize=7,ncol=2)
    fig.suptitle('Nominal fixed-area dispatch   /   384 intervals per bundle')
    fig.savefig(ROOT/'figures/dispatch_profiles.png',dpi=150)
    plt.close(fig);dump('dispatch_profiles',out)
def main():
 with threadpool_limits(limits=1):
    d=value('reviewed')
    out={};cases27={}
    ws=value('utility_tests')
    fixed_kg=ws['nominal']['R3']['trials']['matched']['kg_s']
    for n,v in d.items():
        sol=v['opt']['sol'];r=v['opt']['replay'];u=np.array(sol['u'])
        m=Fixed('nominal',kw=dict(water=4.)) if n=='Water4' else Fixed(n)
        m.exact=True
        if n=='nominal':profiles(m,r,u)
        _,_,_,A,g,J=m.evaluate((u-m.ref)/scales)
        ids=np.where(g<1.e-4)[0]
        active=[m.labels[j] for j in ids]
        limits=sol['bound_indices']
        assert set(active)==set(sol['active'])
        K=np.vstack([A,J[ids],np.eye(11)[limits,:]])
        for j in limits:active.append('Pm upper' if j==10 else str(j))
        rank=int(np.linalg.matrix_rank(K));coords=[]
        for j in [5,10,4,6,7,8,9,0,1,2,3]:
            trial=np.vstack([K,np.eye(11)[j]])
            if np.linalg.matrix_rank(trial)>len(K):
                K=trial
                coords.append(['ANG','AMR','BNG','BMR','R1','R2','pA','pB','pL','pS','Pm'][j])
        assert K.shape==(11,11) and np.linalg.matrix_rank(K)==11
        mat=K/np.linalg.norm(K,axis=1)[:,None]
        ledger0=r['ledger']
        src=Counter(t for a in ledger0['units'].values() for t in a['outputs'])
        dst=Counter(t for a in ledger0['units'].values() for t in a['inputs'])
        assert set(src)|set(dst)==set(ledger0['streams'])
        assert src-dst==Counter({'NG.S':1,'NG.NGL':1}) and dst-src==Counter({'NG.in':1})
        assert max(max(src.values()),max(dst.values()))==1
        out[n]=dict(active=active,rank=rank,local_free=11-rank,independent_coordinates=coords,condition_number=float(np.linalg.cond(mat)),
            normalized=mat,shared_internal_streams=len(src&dst),units=len(ledger0['units']),ordered_singular_values=np.linalg.svd(mat,compute_uv=False))
        f=ws[n]['R3']['reference_kg_s']
        cases27[n]=dict(kg_s=f,ratio_for_fixed_loss=fixed_kg/f,flow_at_fixed_ratio=.0001*f,imbalance_kg_h=3600*(.0001*f-fixed_kg))
    dump('connections',out);dump('R3_schedule',cases27)
    print('Verified topology and degrees',[(k,v['local_free'],v['independent_coordinates']) for k,v in out.items()],flush=True)
if __name__=='__main__':main()
