"""Sensitivity to exact seawater energy increments. The base balance stays on cp=4."""
from site5 import *
from reconcile import Ip,refine
def main():
 with threadpool_limits(limits=1):
    cases=value('economic')
    original=cases['Sea+ limited']['opt']
    sea,ls=profiles('Sea+ limited',original['replay'])
    f0=original['replay']['ledger']['streams']['NG.in']['kg_s']/feed
    t,q,u,cap=ls['C1']
    sa=gsw.SR_from_SP(SP)
    def req(f):
        h=q*(f/f0)*1.e6/cap;tw=sea+h/4000.
        for _ in range(4):
            err=gsw.enthalpy_t_exact(sa,tw,0.)-gsw.enthalpy_t_exact(sa,sea,0.)-h
            tw-=err/gsw.cp_t_exact(sa,tw,0.)
        assert np.max(abs(err))<1.e-7
        dt=t-tw
        assert min(dt)>2.
        return (np.diff(q)@gapmean(dt)[0])*(f/f0)
    fx=brentq(lambda f:req(f)-u,.8,1.,xtol=1.e-12)
    kw=dict(F=fx*.99999*feed,water=sea)
    m=Fixed('nominal',kw=kw)
    start=original['sol']['u']
    r=Ip(m).solve(start)
    if not r['ok']:r=m.solve(start)
    assert r['ok']
    v=refine(m,r['u'],{},True)
    assert v['success']
    sea,ls=profiles('summer sensitivity',v['replay'])
    alt=header(sea,ls)['teos']
    assert alt['available'] and alt['all_hardware'] and alt['header_within_limits']
    # Same suction and process outlet temperatures. The auxiliary water flows replace
    # the water side of the base replay, with exactly the same duty on each hot side.
    result=dict(base_trial=f0,required_at_base_UA_MW_K=req(f0),available=u,limit=fx,operated=kw['F']/feed,
      C1_full_load_required_MW_K=req(1.),initialization=r,base_cp_replay=v,alternate_water=alt)
    dump('summer_water',result)
    print('Water sensitivity',f0,req(f0),fx,kw['F']/feed,v['replay']['net_MW'],alt['m3_h'],flush=True)
def inventory():
    # C2/C3 loop supplied by an unspecified external blend or a hypothetical N2/CH4 source.
    # Compute component accumulation with an equal homogeneous withdrawal. No duty is inferred.
    out={}
    for n,row in value('utility_tests').items():
        if 'R3' not in row:continue
        r=row['R3'];m=r['reference_kg_s'];wb=np.array(r['base_w'])
        target=.0001*m
        scenarios={}
        for label,wi in [('matched_PR',wb),('rich_ethane',np.array([0.,.9,.1,0.])),('rich_propane',np.array([0.,.4,.6,0.])),
                        ('methane_end',np.array([1.,0.,0.,0.])),('nitrogen_end',np.array([0.,0.,0.,1.]))]:
            resid=target*(wi-wb)
            assert abs(sum(resid))<1.e-11
            scenarios[label]=dict(w=wi,x=mol(wi),unbalanced_kg_h=3600*resid,unbalanced_mol_s=resid/M,
                ratio_if_homogeneous_loss=.0001 if max(abs(resid))<1.e-10 else None,
                sum_non_PR_ingress_kg_h=3600*sum(resid[[0,3]]))
        # One preblended make-up valve with two grades blended outside the boundary.
        rich_fraction=(wb[1]-.40)/(.90-.40)
        combined=rich_fraction*np.array([0.,.90,.1,0.])+(1-rich_fraction)*np.array([0.,.4,.6,0.])
        assert max(abs(combined-wb))<1.e-10
        out[n]=dict(PR_kg_s=m,trial_loss_kg_s=target,trial_ratio=.0001,matched_valve_spare=.15-target,
            source_blend_fraction=rich_fraction,component_residual_kg_s=target*(combined-wb),scenarios=scenarios)
    dump('makeup_routes',out)
if __name__=='__main__':main();inventory()
