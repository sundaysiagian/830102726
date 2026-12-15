"""Replay accepted cases. Cross-check the design LMTD treatment of C1 with many gas flashes."""
from variable_pressure import *
from feedcool import U
def summarize(r):
    b=r['balance']
    out=dict(max_component_mol_s=max(abs(e) for u in b['units'].values() for e in u['components_mol_s']),
        max_unit_MW=b['max_unit_residual_MW'],max_unit_kg_s=b['max_unit_mass_kg_s'],
        max_cycle_MW=max(abs(u['residual_MW']) for u in b['cycles'].values()),
        abs_global_MW=abs(b['global_residual_MW']),abs_global_kg_s=abs(b['global_mass_kg_s']),
        min_driver_margin_MW=min(r['driver_margins_MW']),
        min_192_gap_K=min(u['min_K'] for u in r['check192'].values()),
        min_superheat_K=min(u['superheat_K'] for u in r['bundles'].values()),
        max_abs_mesh_UA_MW_K=max(abs(u['UA_mesh_difference']) for u in r['check192'].values()),
        max_abs_UA_MW_K=max(abs(u['UA_residual']) for u in r['bundles'].values()))
    assert max(out[k] for k in out if not k.startswith('min_') and 'mesh' not in k)<1.e-6,out
    assert out['min_driver_margin_MW']>=0 and min(out['min_192_gap_K'],out['min_superheat_K'])>=2.-1e-6
    assert 100<=r['flows'][2]<=200 and 85<=r['flows'][3]<=175
    assert r['PR_aftercooler_indicator']<=1.e-8
    assert all(a['min_gap_K']>0 for a in r['water_checks'].values())
    return out
def main():
    comp=value('restoration');held=value('fixed_holds')
    fixed=value('operation')
    out={n:summarize(r) for n,r in comp.items() if r['status']=='closed'}
    for n,v in held['tests'].items():
        for mode,u in v.items():
            if not isinstance(u,dict) or u['status']!='closed':continue
            r=u['trial']
            out[n+' hold '+mode]=summarize(r)
            for j,k in enumerate(['R1','R2']):
                if mode in [k,'both']:assert abs(r['ratios'][j]-comp['nominal']['ratios'][j])<1e-7
    if held['summer_trial']['status']=='closed':out['Sea+ limited']=summarize(held['summer_trial'])
    summer_cap={}
    for N in [96,192,384]:
        summer_cap[str(N)]=brentq(lambda f:cooler(water=9.,F=feed*f,N=N)['at_max']-U,.85,1.,xtol=1e-11)
    segment_cases={n:cooler(**v) for n,v in cases().items()}
    segment_cases['Sea+ limited']=cooler(water=9.,F=feed*held['summer_trial_fraction'])
    for name,r in segment_cases.items():
        trial=held['summer_trial'] if name=='Sea+ limited' else comp[name]
        if 'C1_water_kg_s' in trial:r['end_LMTD_water_kg_s']=trial['C1']['end_LMTD_water_kg_s']
        if trial['status']=='closed':
            assert r['feasible'] and abs(trial['C1_water_kg_s']-r['water_kg_s'])<1.e-6
            assert .5<=r['fraction']<=1.+1e-8
    dump('operating_audit',dict(checks=out,segmented_C1=segment_cases,segmented_summer_fraction=summer_cap))
    print('Independent checks',len(out),summer_cap,segment_cases['Sea+ limited'],flush=True)
    labels=['Base','Flow −10%','Flow +10%','Feed 27°C','Feed 33°C','Water 3°C','Water 9°C','Lean C₂','Rich C₂','Water 9°C ¹']
    fig,axs=plt.subplots(1,3,figsize=(12.5,5.35),layout='constrained',width_ratios=[1.05,1.05,1.05],sharey=True)
    names=list(comp)+['Sea+ limited']
    for i,n in enumerate(names):
        r=held['summer_trial'] if i==9 else comp[n]
        for j in range(3):
            ax=axs[j]
            if r['status']!='closed':
                ax.text(.05,i,'Feed cooler limit',va='center',transform=ax.get_yaxis_transform(),c='#a54331',fontsize=9)
                continue
            if j==0:
                col='#17665d' if n in fixed and fixed[n]['status']=='closed' else '#305f92'
                ax.barh(i,r['net_MW'],height=.55,color=col)
                ax.text(r['net_MW']+1.3,i,'%.2f'%r['net_MW'],va='center',size=8)
            if j==1:
                for k,col in [(1,'#bb5e16'),(0,'#155952')]:
                    val=r['ratios'][k]
                    ax.scatter(val,i,color=col,s=22)
                    ax.text(val+.006,i,f'{val:.4f}',va='center',size=8,c=col)
            if j==2:
                val=min(r['driver_margins_MW'])
                ax.barh(i,val,height=.55,color='#b45b26' if val<2. else '#6587a1')
                ax.text(val+.12,i,'%.2f'%val,va='center',size=8)
    for a,title,lim in zip(axs,['Net shaft power (MW)','R2 and R1 (kg/kg)','Smallest motor margin (MW)'],[(0,167),(.76,.97),(0,9.25)]):
        a.set(xlim=lim,title=title,yticks=range(10),yticklabels=labels,ylim=(9.75,-.75))
        a.set_axisbelow(True);a.grid(axis='x',alpha=.12)
    fig.suptitle('Six fixed cryogenic conductances   /   Target recovery policy',weight='bold',fontsize=14)
    fig.supxlabel('Green power bars keep evaporation pressures fixed. Blue bars allow pressure adjustment.   ¹ Feed limited by C1 at %.3f%%.'%(100*held['summer_trial_fraction']),fontsize=9)
    fig.savefig(ROOT/'figures/operating_cases.png',dpi=170);plt.close(fig)
if __name__=='__main__':main()

