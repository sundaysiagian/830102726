"""Cross-EOS check of the phase grades available after isenthalpic A and B letdowns."""
from routing7 import *
import CoolProp as cp
from scipy.optimize import brentq
from functools import lru_cache
def calc7(a,upstream):
    p=a['p'];t=a['t']
    @lru_cache(None)
    def state(pbar,T):
        g=cp.AbstractState('GERG2008','Ethane&Propane')
        assert g.backend_name()=='GERG2008Backend'
        g.set_mole_fractions(pr[1:3].tolist())
        g.update(cp.PT_INPUTS,pbar*1.e5,T)
        return g
    h=state(26.,upstream+C).hmolar()
    def res(T):return state(p,T).hmolar()-h
    tg=brentq(res,t-4,t+4,xtol=1.e-9)
    model=state(p,tg)
    assert abs(res(tg))<1.e-4
    q=model.Q()
    b=dict(T_C=tg-C,Q=q,T_PR_C=t-C,Q_PR=a['beta_mole'],liquid_PR=a['liquid'],vapour_PR=a['vapour'],
      share_PR=fraction(a,.90),PH_residual_J_mol=res(tg),upstream_C=upstream,pbar=p)
    if 0.<q<1.:
        x=np.array([0.,*model.mole_fractions_liquid(),0.]);y=np.array([0.,*model.mole_fractions_vapor(),0.])
        assert max(abs((1-q)*x+q*y-pr))<1.e-6
        l=wt(x)[1];v=wt(y)[1];f=(.9-l)/(v-l)
        b.update(x=x,y=y,liquid=l,vapour=v,share=f,possible=bool(0<=f<=1),beta_mass=q*(y@M)/(pr@M),
          C2_error_per_kg_at_PR_share=.9-(l+(v-l)*b['share_PR']))
    return b
def main():
    result={};rows=[]
    for n,d in value('trim7').items():
        a=d['scaled'];result[n]={}
        for k,t in [('A',-21.),('B',-53.)]:
            try:
                b=calc7(a['grade_'+k],t)
                if 'share' in b:
                    if 0<=b['share_PR']<=1:
                        b['C2_drift_kg_h']=a['solution']['loss']*3600*b['C2_error_per_kg_at_PR_share']
                    else:
                        b.pop('C2_error_per_kg_at_PR_share')
            except (RuntimeError,ValueError,OverflowError) as err:b={'failed':str(err)[:180]}
            result[n][k]=b
            names='upstream_C pbar T_PR_C T_C Q_PR Q liquid_PR liquid vapour_PR vapour share_PR share possible C2_drift_kg_h PH_residual_J_mol failed'
            rows.append([n,k,*[b.get(x) for x in names.split()]])
            print(n,k,b.get('share'),b.get('failed'),flush=True)
    dump('grade7',dict(version=cp.__version__,cases=result))
    save_csv('grade7','case level '+names,rows)
if __name__=='__main__':main()
