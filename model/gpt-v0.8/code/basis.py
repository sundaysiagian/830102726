"""Input data. kg/s, kg/mol, mole fractions, K, bar absolute."""
import numpy as np
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
def dump(name,obj):
    path=ROOT/'results'/f'{name}.json'
    path.write_text(json.dumps(obj,indent=2,allow_nan=False,default=lambda x:x.tolist() if hasattr(x,'tolist') else float(x))+'\n',encoding='utf8')
species=['Methane','Ethane','Propane','Nitrogen']
M=np.array([.0160428,.03006904,.04409562,.02801348])
Tc=np.array([190.564,305.322,369.89,126.192])
Pc=np.array([4599200.,4872200.,4251200.,3395800.])
omega=np.array([.01142,.099,.1521,.0372])
def mol(w):
    a=np.array(w)/M
    return a/a.sum()
feed=627101/3600
coldfeed=613706/3600
z=np.array([.888,.057,.0275,.0275])
pr=mol([0,65,35,0])
lr=mol([5,90,5,0])
sr=mol([50,40,0,10])
C=273.15
def scrub(m=feed,x=z):
    removed=m*(1-coldfeed/feed)
    n=m*x/(M@x)-np.array([0.,0.,removed/M[2],0.])
    assert n.min()>=0
    return m-removed,n/n.sum()
def audit():
    import CoolProp.CoolProp as cp, CoolProp
    fluids={}
    for i,s in enumerate(species):
        d=json.loads(cp.get_fluid_param_string(s,'JSON'))[0]
        e=d['EOS'][0]
        vals=[d['STATES']['critical'][key] for key in ('T','p')]+[e['acentric'],e['molar_mass']]
        assert vals==[Tc[i],Pc[i],omega[i],M[i]]
        fluids[s]=dict(Tc_K=vals[0],Pc_Pa=vals[1],omega=vals[2],kg_mol=vals[3],alpha0=e['alpha0'],ref=e['BibTeX_EOS'])
    dump('properties',dict(version=CoolProp.__version__,revision=cp.get_global_param_string("gitrevision"),data=fluids))
    flows={}
    for name,m,x in [('feed',feed,z),('scrub vapour',*scrub()),('PR high',1606918/3600,pr),('LR',434260/3600,lr),('SR',463642/3600,sr)]:
        flows[name]=dict(kg_s=m,mol_s=m/(M@x),x=x)
    dump('basis',dict(order=species,streams=flows,E5_PR_A_residual_kg_s=(1606918-969466-551308)/3600,E5_PR_B_residual_kg_s=(551308-505572)/3600,E5_PR_full_residual_kg_s=(1606918-969466-505572)/3600,scrub_removed_kg_s=feed-coldfeed,HAV_sum_pct=53+35+11))
if __name__=='__main__':audit()
