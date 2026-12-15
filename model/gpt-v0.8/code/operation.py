"""Fixed cryogenic conductance, fixed hot targets, independent PR branch returns."""
from control import cases
from supply import cooler,supply
from plant import *
from scipy.optimize import minimize_scalar
from feedcool import operating
from functools import lru_cache

def value(n):
    return json.loads((ROOT/'results'/(n+'.json')).read_text())
def design():
    return {k+suffix:v['UA_MW_K'] for n,suffix in [(2,'NG'),(3,'MR'),(4,''),(5,'')] for k,v in value('C'+str(n)).items()}

def single(b,part,target,stage):
    # Identify admissible dry-return range independently per core.
    hot,x,ph,p,ti,to,_,rec=b
    ext=hot if not part else hot[:1] if part=='NG' else hot[1:]
    tmin=sat(K.index(stage),p)+2
    tmax=min(ti,min(t[3] for t in ext))-2
    if tmax<=tmin:return dict(status='incompatible return bounds')
    @lru_cache(None)
    def state(t):
        return segment((*b[:6],t,rec),96,part=part)
    def res(t):
        row=state(t)
        return (row['UA_MW_K']-target) if row['UA_MW_K'] is not None else np.nan
    # Only the non-PR multistream paths can have a relevant interior pinch here.
    if state(tmin)['min_K']<2-1e-6:return dict(status='interior pinch at coolest admissible return')
    if state(tmax)['min_K']<2-1e-6:
        tmax=brentq(lambda t:state(t)['min_K']-2,tmin,tmax,xtol=1e-8)
    ts=np.linspace(tmin,tmax,11)
    ds=[res(t) for t in ts];rr=[]
    for t,v in zip(ts,ds):
        if abs(v)<1e-9:rr.append(t)
    for a,b0,u,v in zip(ts,ts[1:],ds,ds[1:]):
        if u*v<0:rr.append(brentq(res,a,b0,xtol=1.e-8))
    candidates=[]
    for t in sorted(rr):
        if candidates and abs(t-C-candidates[-1]['ret_C'])<1.e-6:continue
        trial=state(t)
        if trial['min_K']<2-1e-6:continue
        candidates.append(dict(**trial,UA_residual=res(t),superheat_K=t-tmin+2))
    d=dict(target=target,range_C=[tmin-C,tmax-C],sampled_UA=np.array(ds)+target,roots=candidates)
    if not candidates:return dict(d,status='no dry fixed-UA root bracketed')
    # Select the reference-continuous solution if several brackets close.
    r=min(candidates,key=lambda v:abs(v['ret_C']+C-b[6]))
    return dict(d,**r,status='closed')
def case(name,kw):
    F=kw.get('F',feed);X=kw.get('X',z);ti=kw.get('feedT',30.);sw=kw.get('water',6.)
    c=supply(F,ti,sw,X)
    if not c['feasible']:return dict(status='C1 infeasible',C1=c,end_LMTD_out_at_max_C=operating(1200.,1.,F,ti,sw,X)[0])
    targets=design()
    pressure=DES.copy();pressure[7]=24.
    ret=np.array([-7.,-32.,-56.,-83.])
    rows={}
    def plant(pm=24.):
        pressure[7]=float(pm)
        return calc(pressure,returns=ret,N=0,swout=12.,**kw)
    for k in 'SLBA':
        b=blocks(plant())[k]
        parts=['NG','MR'] if k in 'AB' else [None]
        for j in parts:
            id=k+(j or '')
            rows[id]=single(b,j,targets[id],k)
        if any(rows[k+(j or '')]['status']!='closed' for j in parts):
            return dict(status='no accepted root at '+k,bundles=rows)
        if len(parts)==1:ret[K.index(k)]=rows[k]['ret_C']
        else:
            h=sum(rows[k+j]['m_kg_s']*H(pr,b[3],C+rows[k+j]['ret_C']) for j in parts)
            m=sum(rows[k+j]['m_kg_s'] for j in parts)
            ret[K.index(k)]=Th(pr,b[3],h/m)-C
    # With fixed terminal states, the SR split pressure affects only compression
    # and intercooling. Verify the exact 1-D minimum independently of the NLP.
    def J(pm):
        try:
            r=plant(pm)
            if r['discharge_C'][3]<sw+8 or min(r['driver_margin_MW'])<0:return 1.e5
            return r['net_MW']
        except ValueError:return 1.e5
    sol=minimize_scalar(J,method='bounded',bounds=(12.,26.),options={'xatol':1e-7})
    pm=min([12.,26.,sol.x,24.],key=J)
    if J(pm)>=1.e5:return dict(status='no pressure solution',bundles=rows)
    r=plant(pm)
    if not 100<=r['flows'][2]<=200 or not 85<=r['flows'][3]<=175:return dict(status='valve flow outside range',bundles=rows)
    bal=ledger(r,rows,c['operation_C'][1]-sw)
    assert bal['max_unit_residual_MW']<1e-6 and bal['max_unit_mass_kg_s']<1e-6
    assert abs(bal['global_residual_MW'])<1e-6
    assert max(abs(o['UA_residual']) for o in rows.values())<1e-6
    # Check altered PR split returns explicitly at 192 nodes.
    fine={}
    for k,b in blocks(r).items():
        for part in (['NG','MR'] if k in 'AB' else [None]):
            key=k+(part or '')
            d=segment((*b[:6],rows[key]['ret_C']+C,b[7]),192,part=part)
            fine[key]=dict(min_K=d['min_K'],UA_mesh_difference=d['UA_MW_K']-targets[key])
    ok=all(d['min_K']>=2-1e-6 for d in fine.values())
    return dict(status='closed' if ok else 'fine grid rejected',net_MW=r['net_MW'],driver_margins_MW=r['driver_margin_MW'],mid_bar=pm,returns_C=ret,
        flows=r['flows'],ratios=r['flows'][2:]/scrub(F,X)[0],bundles=rows,check192=fine,C1_water_kg_s=c['water_kg_s'],C1=c,water_checks={k:{j:u[j] for j in ['min_gap_K','profile_UA_MW_K','water_kg_s','duty_MW']} for k,u in bal['water'].items()},PR_aftercooler_indicator=r['PR_aftercooler_indicator'],
        balance={n:v for n,v in bal.items() if n not in ['streams','water','connections']},fixed_mid_loss_kW=(J(value('fixed_cores')['solution']['u'][4])-r['net_MW'])*1000)
def main():
    allcases={}
    for n,kw in cases().items():
        result=case(n,kw)
        allcases[n]=result
        print('Fixed UA',n,result['status'],result.get('net_MW'),result.get('ratios'),flush=True)
    assert abs(allcases['nominal']['net_MW']-value('fixed_cores')['exact_MW'])<1e-5
    dump('operation',allcases)
if __name__=='__main__':main()
