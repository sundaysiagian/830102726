"""Independent density checks. The translation is diagnostic and never enters a flash or balance."""
from thermo import *
import CoolProp.CoolProp as cp, csv
from functools import lru_cache
from feedcool import plt
@lru_cache(None)
def state(ids):
    return cp.AbstractState("HEOS","&".join(species[i] for i in ids))
def heos(t,p,x,liq):
    ids=tuple(np.where(x>0.)[0]);s=state(ids)
    s.set_mole_fractions(x[list(ids)])
    s.specify_phase(cp.iphase_liquid if liq else cp.iphase_gas)
    s.update(cp.PT_INPUTS,p*1e5,t)
    if not (s.rhomolar()>0 and abs(s.p()-p*1e5)<max(.1,p*.01) and s.first_partial_deriv(cp.iP,cp.iDmolar,cp.iT)>0):
        raise ValueError('reference root did not meet pressure and slope checks')
    return 1./s.rhomolar()
def rawvol(t,p,x,liq=True,k=None):
    z=phase(t,p,x,-1 if liq else 1,fitted() if k is None else k)[1]
    return z*R*t/(p*1e5)
@lru_cache(None)
def dv(i,t,p):
    # Use saturated liquid if the pure fluid would vaporise at the mixture pressure.
    if t>=Tc[i]:raise ValueError('above pure critical temperature')
    a=state((i,));a.unspecify_phase();a.update(cp.QT_INPUTS,0.,t)
    pa=max(p,a.p()/1.e5)
    if pa==p: v=heos(t,p,np.eye(4)[i],True)
    else:v=1./a.rhomolar()
    base=rawvol(t,pa,np.eye(4)[i])
    return v-base,pa
def assess(t,p,x,liq):
    Mmix=x@M
    vm=rawvol(t,p,x,liq);out={'PR':Mmix/vm,'k0':Mmix/rawvol(t,p,x,liq,np.zeros((4,4)))}
    try:
        out['HEOS']=Mmix/heos(t,p,x,liq)
    except (ValueError,RuntimeError) as err:out['reference_failure']=str(err)[:130]
    if liq:
        try:
            delta=[dv(i,t,p) if x[i]>0 else (0.,None) for i in range(4)]
            vi=vm+sum(x[i]*q[0] for i,q in enumerate(delta))
            assert vi>0
            out.update(shifted=Mmix/vi,component_shift_m3_mol=[q[0] for q in delta],anchor_bar=[q[1] for q in delta])
        except (ValueError,RuntimeError) as e:out['shift_unavailable']=str(e)[:120]
    return out
def summarize(v,model):
    rows=[q for q in v if model in q['estimates']]
    if not rows:return dict(n=0,total=len(v))
    err=np.array([q['estimates'][model]-q['rho'] for q in rows])
    pct=100*err/np.array([q['rho'] for q in rows])
    return dict(n=len(rows),total=len(v),bias_pct=np.mean(pct),AARD_pct=np.mean(abs(pct)),worst_pct=max(abs(pct)),
                within_U95=int(sum(abs(e)<=r['U95'] for e,r in zip(err,rows))))
def main():
    rows=[];groups={}
    with (ROOT/'data/densities.csv').open() as f:
        for line in csv.DictReader(f):
            tag=line['source']+'-'+line['density_set'];k=int(line['row'])
            vals=[line[l] for l in ['xCH4','xC2','xC3','xN2']]
            x=np.array([float(v) if v!='balance' else 0. for v in vals])
            x[vals.index('balance')]=1-x.sum()
            assert min(x)>=0. and abs(x.sum()-1)<1.e-12
            t=float(line['T_K']);p=float(line['p_kPa'])/100.
            scale=x@M if line['unit']=='mol/m3' else 1.
            rho=float(line['density'])*scale;unc=float(line['U95'])*scale
            v=assess(t,p,x,line['phase']=='Liquid')
            record=dict(group=tag,row=k,x=x,T_K=t,p_bar=p,rho=rho,U95=unc,estimates=v)
            rows.append(record)
            groups.setdefault(tag,[]).append(record)
    assert len(rows)==436
    for v,a in zip(groups['T18-1'],json.loads((ROOT/'results/independent.json').read_text())['T18']['rows'],strict=True):
        assert abs(a['rho_kg_m3']-v['estimates']['PR'])<1.e-7
    # A common subset is essential for comparisons when the pure-shift rule does not apply.
    common={k:[q for q in v if 'HEOS' in q['estimates'] and 'shifted' in q['estimates']] for k,v in groups.items()}
    models=['PR','k0','HEOS','shifted']
    def summary(q):return {k:{m:summarize(v,m) for m in models} for k,v in q.items()}
    d=summary(groups)
    for k,q in d.items():print(k,[(s.get('n'),round(s.get('AARD_pct',0),4),s.get('within_U95')) for s in q.values()],flush=True)
    dump('density_review',dict(summary=d,common=summary(common),rows=rows))
    with (ROOT/'results/density_errors.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['set','row','T K','p bar(a)','measured kg/m3','U95 kg/m3']+[k+' signed %' for k in models])
        for a in rows:w.writerow([a['group'],a['row'],a['T_K'],a['p_bar'],a['rho'],a['U95']]+[100*(a['estimates'][k]/a['rho']-1) if k in a['estimates'] else '' for k in models])
    fig,axs=plt.subplots(1,2,figsize=(11.7,4.7),layout='constrained')
    for ax,tag,title in zip(axs,['T18-1','D16-1'],['Ternary liquid   /   92.1–96 K','Pure methane   /   cryogenic liquid']):
        r=groups[tag];ix=np.arange(1,len(r)+1)
        b=np.array([100*v['U95']/v['rho'] for v in r])
        ax.fill_between(ix,-b,b,color='#cadbe5',alpha=.7,label='Reported density U95')
        for m,shape,col,lbl in [('PR','o','#b44519','Cubic EOS'),('shifted','s','#09706a','Pure-volume correction'),('HEOS','+','#24385d','HEOS liquid')]:
            ax.scatter(ix,[100*(v['estimates'].get(m,np.nan)/v['rho']-1.) for v in r],s=36 if m=='HEOS' else 18,marker=shape,color=col,label=lbl)
        ax.axhline(0,color='#323840',lw=.8,ls='--');ax.grid(alpha=.14)
        ax.set(title=title,xlabel='ThermoML row',ylabel='Signed density error (%)',xticks=ix[::2])
    handles,labels=axs[0].get_legend_handles_labels()
    fig.legend(handles,labels,loc='outside lower center',ncol=4,frameon=False,fontsize=9)
    fig.suptitle('Liquid density checks   /   No mixture density used for fitting')
    fig.savefig(ROOT/'figures/density_review.png',dpi=155);plt.close(fig)
if __name__=='__main__':main()
