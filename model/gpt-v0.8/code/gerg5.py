"""Independent GERG-2008 cross-check at the nominal model state points. No parameter fitting."""
from validate5 import read,save_csv
from thermo import *
import CoolProp as cp
def main():
    r=read('reviewed')['nominal']['opt']['replay']
    st=r['ledger']['streams']
    d={};rows=[]
    for tag,names in [('LR','LR.0 LR.A LR.B L.HP L.LP L.ret LR.H'),('SR','SR.0 SR.A SR.B SR.L S.HP S.exp S.LP S.ret SR.M SR.I SR.H')]:
        z0=np.array(st[tag+'.0']['x']);ids=np.where(z0>0)[0];z=z0[ids]
        gas='&'.join(species[i] for i in ids)
        result=dict(components=gas,x=z,states={},deltas={});d[tag]=result
        for k in names.split():
            x=st[k]
            assert np.max(abs(np.array(x['x'])-z0))<1.e-8
            p=x['p_bar'];t=x['T_C']+C
            a,_,q,Z,xx,yy,_,_=flash(t,p,z0)
            den=p*1.e5*(z0@M)/(R*t*Z)
            assert abs(den/(x['kg_s']/x['V_m3_s'])-1)<1.e-6 and abs(q-x['indicator'])<1.e-6
            assert abs(a/(1000*(z0@M))-x['h_kJ_kg'])<1.e-5
            row=dict(p_bar=p,T_C=x['T_C'],PR_density=den,PR_q=q if 0.<q<1. else None,PR_h=x['h_kJ_kg'])
            result['states'][k]=row
            try:
                model=cp.AbstractState('GERG2008',gas)
                assert model.backend_name()=='GERG2008Backend'
                model.set_mole_fractions(z.tolist());model.update(cp.PT_INPUTS,p*1.e5,t)
                Q=model.Q();rho=model.rhomass();hg=model.hmass()/1000
                if not np.isfinite([Q,rho,hg]).all() or rho<=0:raise ValueError('Bad GERG value')
                two=0.<Q<1.;pq=0.<q<1.
                row.update(backend=model.backend_name(),GERG_density=rho,GERG_q=Q if two else None,
                    GERG_phase=str(model.phase()).split('.')[-1],GERG_h=hg,delta_density_pct=100*(den/rho-1.),
                    disagree_on_split=bool(two!=pq),dq=q-Q if two and pq else None)
                if two:
                    X=np.array(model.mole_fractions_liquid());Y=np.array(model.mole_fractions_vapor())
                    rerr=max(abs((1.-Q)*X+Q*Y-z))
                    assert rerr<1.e-6 and min(X.min(),Y.min())>=-1.e-8
                    row.update(GERG_x=X,GERG_y=Y,material_residual=rerr)
                if pq:
                    row.update(PR_x=xx[ids],PR_y=yy[ids]);assert max(abs((1-q)*xx+q*yy-z0))<1.e-6
            except (ValueError,RuntimeError,OverflowError) as exc:
                row['failed']=str(exc)[:250]
            rows.append([tag,k,x['T_C'],p,row['PR_q'],row.get('GERG_q'),row.get('dq'),den,row.get('GERG_density'),row.get('delta_density_pct'),row.get('GERG_phase'),row.get('failed')])
            print(k,round(q,5),row.get('GERG_q'),row.get('delta_density_pct'),row.get('failed'),flush=True)
        keys=names.split()
        for k,b in zip(keys,keys[1:]+[keys[0]]):
            v,w=[result['states'][a] for a in (k,b)]
            if 'GERG_h' not in v or 'GERG_h' not in w:continue
            hp=w['PR_h']-v['PR_h'];hg=w['GERG_h']-v['GERG_h']
            result['deltas'][k+' to '+b]=dict(PR_kJ_kg=hp,GERG_kJ_kg=hg,delta_kJ_kg=hp-hg,
                duty_difference_MW=(hp-hg)*st[k]['kg_s']/1000.)
    data=[s for item in d.values() for s in item['states'].values() if 'GERG_density' in s]
    assert len(data)>0
    summary=dict(N=len(data),total=len(rows),density_AARD_pct=np.mean([abs(a['delta_density_pct']) for a in data]),
        disagreement_count=sum(int(a['disagree_on_split']) for a in data),both_split=sum(a['dq'] is not None for a in data))
    dump('gerg_compare',dict(version=cp.__version__,summary=summary,loops=d))
    save_csv('flash_comparison','loop stream T_C P_bara PR_beta GERG_beta PR_minus_GERG_beta PR_rho_kg_m3 GERG_rho_kg_m3 error_pct GERG_phase error',rows)
    print(summary)
if __name__=='__main__':main()
