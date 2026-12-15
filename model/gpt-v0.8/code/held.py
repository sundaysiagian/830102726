"""Paired policy tests under fixed conductance. No claim of optimality."""
from variable_pressure import *
from feedcool import duty,need,U
def main():
    ref=value('restoration')
    caps={}
    nominal=ref['nominal']['ratios']
    for name,kw in cases().items():
        r=ref[name]
        if r['status']!='closed':
            caps[name]=dict(status='unavailable for full-load comparison')
            continue
        block={}
        for mode,keys in [('R1','L'),('R2','S'),('both','LS')]:
            hold={k:nominal['LS'.index(k)] for k in keys}
            if all(abs(r['ratios']['LS'.index(k)]-v)<1.e-8 for k,v in hold.items()):
                block[mode]=dict(status='reference already satisfies',delta_kW=0.)
                continue
            trial=restore(name,kw,hold)
            ok=trial['status']=='closed'
            block[mode]=dict(status=trial['status'],delta_kW=(trial['net_MW']-r['net_MW'])*1000 if ok else None,trial=trial)
        print(name,[(v['status'],v['delta_kW']) for v in block.values()],flush=True)
        caps[name]=block
    # Maximum capacity of C1 in the 9 C case, against its flow and gas outlet limits.
    def req(f):
        q=duty(12.,f*feed,30.)
        return need(q,30.-9.-250*q/1200,3.)-U
    old=brentq(req,.1,1.,xtol=1e-11)
    lim=brentq(lambda f:cooler(water=9.,F=feed*f)['at_max']-U,.85,1.,xtol=1e-11)
    r=restore('Sea+ derated',dict(water=9.,F=(lim-1.e-6)*feed))
    print('warm water',lim,r['status'],r.get('net_MW'),flush=True)
    dump('fixed_holds',dict(tests=caps,end_LMTD_fraction=old,summer_C1_Fmax_fraction=lim,summer_trial_fraction=lim-1.e-6,summer_trial=r))
if __name__=='__main__':main()
