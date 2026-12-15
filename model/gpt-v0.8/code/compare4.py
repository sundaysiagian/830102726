"""Out-of-model diagnostics for uncalibrated binary interactions and dispatch volumes."""
from density4 import *
from calibrate import bubble
from feedcool import plt
def binaries():
    out={}
    for key,i,xs,ts in [('C2_C3',1,[.1,.3,.5,float(pr[1]),.9],[220.,240.,260.,285.15]),('N2_C3',3,[.005,.01,.025,.05,.10],[180.,200.,220.,250.])]:
        st=cp.AbstractState('HEOS',species[i]+'&Propane');rows=[]
        for x in xs:
            for t in ts:
                v=dict(mole_fraction_first=x,T_K=t);rows.append(v)
                try:
                    st.set_mole_fractions([x,1.-x]);st.update(cp.QT_INPUTS,0.,t)
                    p=st.p()*1.e-5;y=st.mole_fractions_vapor()[0]
                    if not (p>0 and y>x+1e-6 and st.saturated_liquid_keyed_output(cp.iDmolar)>st.saturated_vapor_keyed_output(cp.iDmolar)):raise ValueError('degenerate reference state')
                    v.update(Pbar_ref=p,y_ref=y)
                    pp,yy=bubble(dict(T_K=t,x=x,ids=[i,2]),0.)
                    v.update(Pbar_PR=pp,y_PR=yy,P_error_pct=100*(pp/p-1.),dy=yy-y)
                except (ArithmeticError,ValueError,RuntimeError,np.linalg.LinAlgError) as err:v['failure']=str(err)[:150]
        ok=[s for s in rows if 'dy' in s]
        assert ok
        out[key]=dict(rows=rows,n=len(rows),success=len(ok),AARD_pct=np.mean([abs(v['P_error_pct']) for v in ok]),max_pct=max(abs(v['P_error_pct']) for v in ok),mean_abs_y=np.mean([abs(v['dy']) for v in ok]))
        print(key,len(ok),out[key]['AARD_pct'],flush=True)
    dump('propane_comparison',out)
def plant():
    ref=json.loads((ROOT/'results/reviewed.json').read_text(encoding='utf8'))
    rec={}
    for n,v in ref.items():
        s=v['opt']['replay']['ledger']['streams'];states={}
        for k in ['NG.S','S.HP','S.exp','PR.0','LR.B','L.HP','ANG.HP','BNG.HP']:
            h=s[k]
            x=np.array(h['x']);t=h['T_C']+C;p=h['p_bar']
            if h['indicator']!=0.:
                states[k]=dict(skipped='not liquid by PR indicator');continue
            r=assess(t,p,x,True)
            assert abs(r['PR']-h['kg_s']/h['V_m3_s'])<1.e-4
            a=dict(density_kg_m3=r,volume_m3_s={key:h['kg_s']/q for key,q in r.items() if key in ['PR','HEOS','shifted']})
            try:
                ids=tuple(np.where(x>0.)[0]);ab=state(ids)
                ab.unspecify_phase();ab.set_mole_fractions(x[list(ids)])
                ab.update(cp.PT_INPUTS,p*1e5,t)
                a['unforced_quality']=ab.Q()
                a['unforced_density']=ab.rhomass()
                a['agrees_dense_root']=bool('HEOS' in r and abs(ab.rhomass()/r['HEOS']-1)<1.e-5)
            except (RuntimeError,ValueError) as err:a['unforced_failure']=str(err)[:90]
            states[k]=a
        rec[n]=states
    dump('volume_comparison',rec)
    for k,v in rec['nominal'].items():print(k,v.get('volume_m3_s'),v.get('agrees_dense_root'),flush=True)
    # Relative differences from the same liquid branch in the reference EOS.
    fig,ax=plt.subplots(figsize=(10.1,4.55),layout='constrained')
    labels=list(rec['nominal']);idx=np.arange(len(labels))
    for i,key in enumerate(['PR','shifted']):
        y=[]
        for k in labels:
            r=rec['nominal'][k].get('volume_m3_s',{})
            y.append(100*(r[key]/r['HEOS']-1) if 'HEOS' in r and key in r else np.nan)
        ax.bar(idx+(i-.5)*.35,y,.34,label=['Original PR76','Pure-volume check'][i],color=['#316682','#098269'][i])
        for j,dy in enumerate(y):
            if np.isfinite(dy):ax.annotate(f'{dy:+.2f}',(j+(i-.5)*.35,dy),xytext=(0,3 if dy>=0 else -4),textcoords='offset points',va='bottom' if dy>=0 else 'top',ha='center',fontsize=8)
    ax.axhline(0,c='#2b3951',lw=.75);ax.set_xticks(idx,labels)
    ax.set(ylabel='Volume difference from liquid HEOS (%)',title='Nominal stream volume check   /   Same mass flow, temperature, pressure and composition')
    ax.margins(y=.25);ax.grid(axis='y',alpha=.18);ax.legend(loc='lower right',ncol=2,frameon=True,fontsize=9)
    fig.supxlabel('Missing bars indicate unavailable calculations. HEOS supplies a calculated reference.',fontsize=9)
    fig.savefig(ROOT/'figures/volumes.png',dpi=150);plt.close(fig)
if __name__=='__main__':binaries();plant()
