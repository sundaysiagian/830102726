"""Independent limiting cases and pressure-only fixed-core operation."""
from studies import *
def main():
    ref=np.array([-7.,-32.,-56.,-83.])
    m=Model()
    fixed=m.solve(eq=m.x[:4]-ref)
    assert fixed['ok']
    op,blocks0=m.replay(fixed['u'],96)
    check={}
    for label in ['ANG','AMR','BNG','BMR','L','S']:
        ix={'NG':2,'MR':3,'L':4,'S':5}.get(label[-2:])
        orig=json.loads((ROOT/'results'/f'C{ix}.json').read_text())[label[0]]
        check[label]=blocks0[label]['UA_MW_K']-orig['UA_MW_K']
    # Direct source pressure comparison at fixed hot targets without assuming dry recompression.
    p0={}
    for k,x,ph,p,t,ret in [('A',pr,21.,8.7,-21.,-7.),('B',pr,21.,3.3,-53.,-32.),('L',lr,20.,4.,-80.,-56.),('S',sr,44.01325,4.11325,-155.,-83.)]:
        w=0.
        if k=='S':
            ex=TS(x,10.,flash(t+C,ph,x)[1])
            w=.76*(H(x,ph,t+C)-H(x,10.,ex))
        cold=Th(x,p,H(x,ph,t+C)-w)-C
        p0[k]=dict(letdown_C=cold,cold_gap_K=t-cold,dew_C=dew(p,x)-C,return_indicator=flash(ret+C,p,x)[2],superheat_K=ret+C-dew(p,x))
    # Each separate bundle's fixed-UA response to small flow or load changes
    trial={}
    for k,b in blocks(op).items():
        for part in (['NG','MR'] if k in 'AB' else [None]):
            name=k+(part or '')
            base=segment(b,24,part=part)
            u=base['UA_MW_K']
            local={}
            for what in ['load','cold_flow']:
                for sign in [-1,1]:
                    q=1+.002*sign
                    hots=[(lab,x,p,t1,t2,m0*(q if what=='load' else 1.)) for lab,x,p,t1,t2,m0 in b[0]]
                    block=(hots,*b[1:])
                    mf=base['m_kg_s']*(q if what=='cold_flow' else 1.)
                    def test(dt):return segment(block,24,mf,dt,part=part)
                    def err(dt):return (test(dt)['UA_MW_K'] or 1e5)-u
                    try:
                        root=brentq(err,-.16,.16,xtol=1e-7)
                        a=test(root)
                        local[what+str(sign)]=dict(outlet_change_K=root,return_C=a['ret_C'],pinch=a['min_K'],residual_UA=err(root))
                    except Exception as e:local[what+str(sign)]=dict(failed=str(e))
            trial[name]=local
            print(name,[(k,v.get('outlet_change_K')) for k,v in local.items()],flush=True)
    dump('fixed_cores',dict(solution=fixed,design_UA_errors=check,exact_MW=op['net_MW'],ratios=op['flows'][2:]/coldfeed,source_pressure_screen=p0,local_responses=trial))
    print(fixed['u'],op['net_MW'],check,p0,flush=True)
if __name__=='__main__':main()
