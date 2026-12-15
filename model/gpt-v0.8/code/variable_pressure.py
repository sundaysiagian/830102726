"""Feasibility test: restore six UA equations with adjustable evaporation pressure.
This policy preserves targets. It is not a compressor map or a global optimizer."""
from operation import *
from functools import lru_cache
from scipy.optimize import brentq
def restore(name,kw,hold=None):
    if hold is None:hold={}
    F=kw.get('F',feed);X=kw.get('X',z);ti=kw.get('feedT',30.);sw=kw.get('water',6.)
    c=supply(F,ti,sw,X)
    if not c['feasible']:return dict(status='C1 infeasible',C1=c,end_LMTD_out_at_max_C=operating(1200.,1.,F,ti,sw,X)[0])
    targets=design()
    pressure=DES.copy();pressure[7]=24.
    ret=np.array([-7.,-32.,-56.,-83.])
    rows={};diagnosis={}
    def plant(pm=24.):
        pressure[7]=float(pm)
        return calc(pressure,returns=ret,N=0,swout=12.,**kw)
    for k in 'SLBA':
        b=blocks(plant())[k]
        ix=K.index(k);idx=[1,2,4,6][ix]
        chosen=ret[ix]+C
        parts=['NG','MR'] if k in 'AB' else [None]
        lower,upper={'S':(2.0,3.0),'L':(2.1,2.7),'A':(7.0,9.1),'B':(2.7,3.41)}[k]
        diag={'search_bar':[lower,upper]}
        diagnosis[k]=diag
        def trial(p,t):
            return (b[0],b[1],b[2],p,b[4],b[5],t,b[7])
        def val(p,t,part):
            state=segment(trial(p,t),96,part=part)
            return (state['UA_MW_K'] if state['UA_MW_K'] is not None else 1.e4)-targets[k+(part or '')]
        if k in hold:
            mf=hold[k]*scrub(F,X)[0]
            def equality(p):
                s=segment(trial(p,chosen),96,m=mf)
                return (s['UA_MW_K'] if s['UA_MW_K'] is not None else 1e4)-targets[k]
            if equality(lower)*equality(upper)>0:
                return dict(status='held flow gives no pressure bracket at '+k,details=diagnosis)
            pick=brentq(equality,lower,upper,xtol=1e-8)
            check=segment(trial(pick,chosen),96,m=mf)
            diag['fixed_kg_s']=mf
            diag['pinch_K']=check['min_K']
            diag['superheat_K']=check['ret_C']+C-sat(ix,pick)
            if min(diag['pinch_K'],diag['superheat_K'])<2-1e-6:
                return dict(status='held flow violates approach or superheat at '+k,details=diagnosis)
            diag['criterion']='fixed mass flow ratio'
        elif k in 'SL':
            # Restore the design return by adjusting the evaporation pressure.
            if val(lower,chosen,None)*val(upper,chosen,None)>0:
                return dict(status='no pressure bracket at '+k,details=diagnosis)
            pick=brentq(lambda p:val(p,chosen,None),lower,upper,xtol=1e-8)
            diag['criterion']='reference return'
        else:
            # For each parallel branch find a pressure interval bounding its dry root.
            intervals=[]
            for part in parts:
                ext=b[0][:1] if part=='NG' else b[0][1:]
                bound=min(b[4],min(t[3] for t in ext))-2
                def edge(p,which):
                    t=sat(ix,p)+2 if which==0 else bound
                    return val(p,t,part)
                # At these fixed targets, the pressure that closes UA at either
                # return limit bounds the feasible interval. Confirm actual roots below.
                def boundp(which):
                    if edge(lower,which)>=0:return lower
                    if edge(upper,which)<=0:return upper
                    return brentq(lambda p:edge(p,which),lower,upper,xtol=2e-8)
                band=sorted([boundp(0),boundp(1)])
                diag[part]=band;intervals.append(band)
            lo=max(a[0] for a in intervals);hi=min(a[1] for a in intervals)
            if hi<lo:
                return dict(status='no common pressure interval at '+k,details=diagnosis)
            pick=np.clip(pressure[idx],lo+.1*(hi-lo),hi-.1*(hi-lo))
            diag['criterion']='nominal pressure clipped inside common band'
        pressure[idx]=float(pick)
        diag['pick']=pick
        for part in parts:
            key=k+(part or '')
            if k in hold:
                rows[key]=dict(**check,UA_residual=check['UA_MW_K']-targets[key],superheat_K=diag['superheat_K'],status='closed')
            else:
                rows[key]=single(trial(pick,b[6]),part,targets[key],k)
        if any(rows[k+(part or '')]['status']!='closed' for part in parts):
            return dict(status='root or pinch rejection at '+k,bundles=rows,details=diagnosis)
        if not parts[0]:
            ret[ix]=rows[k]['ret_C']
        else:
            h=sum(rows[k+j]['m_kg_s']*H(pr,pick,C+rows[k+j]['ret_C']) for j in parts)
            m=sum(rows[k+j]['m_kg_s'] for j in parts)
            ret[ix]=Th(pr,pick,h/m)-C
    def J(pm):
        try:
            r=plant(pm)
            if r['discharge_C'][3]<sw+8 or min(r['driver_margin_MW'])<0:return 1.e5
            return r['net_MW']
        except ValueError:return 1.e5
    sol=minimize_scalar(J,method='bounded',bounds=(12.,26.),options={'xatol':1e-7})
    pm=min([12.,26.,sol.x,24.],key=J)
    if J(pm)>=1.e5:return dict(status='pressure or driver cap',details=diagnosis)
    r=plant(pm)
    bal=ledger(r,rows,c['operation_C'][1]-sw)
    assert bal['max_unit_residual_MW']<1e-6 and bal['max_unit_mass_kg_s']<1e-6 and abs(bal['global_residual_MW'])<1e-6
    assert max(abs(o['UA_residual']) for o in rows.values())<1e-6
    fine={}
    for k,b in blocks(r).items():
        for part in (['NG','MR'] if k in 'AB' else [None]):
            key=k+(part or '')
            d=segment((*b[:6],rows[key]['ret_C']+C,b[7]),192,part=part)
            fine[key]=dict(min_K=d['min_K'],UA_mesh_difference=d['UA_MW_K']-targets[key])
    ok=all(d['min_K']>=2-1e-6 for d in fine.values()) and 100<=r['flows'][2]<=200 and 85<=r['flows'][3]<=175
    return dict(status='closed' if ok else 'fine grid or flow rejection',net_MW=r['net_MW'],driver_margins_MW=r['driver_margin_MW'],mid_bar=pm,returns_C=ret,pressures=pressure,details=diagnosis,
        flows=r['flows'],ratios=r['flows'][2:]/scrub(F,X)[0],bundles=rows,check192=fine,C1_water_kg_s=c['water_kg_s'],C1=c,water_checks={k:{j:u[j] for j in ['min_gap_K','profile_UA_MW_K','water_kg_s','duty_MW']} for k,u in bal['water'].items()},PR_aftercooler_indicator=r['PR_aftercooler_indicator'],
        balance={n:v for n,v in bal.items() if n not in ['streams','water','connections']})
def main():
    out={}
    fixed=value('operation')
    for name,kw in cases().items():
        if fixed[name]['status']=='closed':
            out[name]={**fixed[name],'pressures':DES[:-1]+[fixed[name]['mid_bar']],'policy':'fixed pressures feasible'}
        else:
            out[name]=restore(name,kw)
        print('recovery',name,out[name]['status'],out[name].get('pressures'),out[name].get('net_MW'),out[name].get('ratios'),flush=True)
    dump('restoration',out)
if __name__=='__main__':main()
