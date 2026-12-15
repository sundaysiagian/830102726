"""Pinned input cases. Units mol/s, bar absolute and deg C unless indicated."""
import numpy as np
from optim.mfc import site,srk,mfc
from copy import deepcopy
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent
MW=np.array(srk.MW)
def mol(w):
    z=np.array(w)/MW
    return (z/z.sum()).tolist()
def norm(z):return (np.array(z)/sum(z)).tolist()
def choose(eos):
    srk.configure(eos)
    mfc._cache.clear()
    assert site.call('eos',name=eos)==eos
def save(key,obj):
    def scalar(x):
        if isinstance(x,(np.ndarray,np.generic)):return x.tolist()
        raise TypeError(type(x))
    (ROOT/'results'/f'{key}.json').write_text(json.dumps(obj,indent=2,default=scalar,allow_nan=False)+'\n',encoding='utf8')
JS=dict(ng=dict(z=[.0275,.888,.057,.0275],F=1000.,T=11.,P=61.5),Tsw=11.,eta=.9,
    Tng=[255.9-273.15,221.7-273.15,196.1-273.15,-155.],
    pr=dict(z=[0.,0.,.377,.623],Ph=15.03,Pm=6.45,Pl=2.),
    lr=dict(z=[0.,.0402,.8296,.1302],Ph=20.58,Pl=2.),
    sr=dict(z=norm([.0455,.5299,.4245,0.]),Ph=56.99,Pm=28.38,Pl=2.))
JZ={c:mol(w) for c,w in dict(ng=[3,90,5,2],pr=[0,0,65,35],lr=[0,5,90,5],sr=[10,50,40,0]).items()}
FN=627101/3.6/(MW@JZ['ng'])
# System 27 = nitrogen removal; its stream is the liquefied product without N2 (Pak Risvan, 28 Nov). Inside the
# model boundary the product has the feed composition, so: feed without N2 [ASUMSI: NRU removes N2 only].
S27=[0.]+[v/sum(JZ['ng'][1:]) for v in JZ['ng'][1:]]
def j03():
    p=deepcopy(JS)
    for c,z in JZ.items():p[c]['z']=z[:]
    p['ng'].update(F=FN,P=62.,T=12.)
    p.update(Tng=[-21.,-53.,-80.,-155.],Tsw=12.,split=True,zS27=S27)
    p['pr'].update(Ph=21.,Pm=8.7,Pl=3.3)
    p['lr'].update(Ph=20.,Pl=4.)
    p['sr'].update(Ph=38.,Pm=15.,Pl=3.)
    return p
def design():
    p=j03()
    p['pr'].update(Ph=26.,Pm=8.2,Pl=3.)
    p['lr'].update(Ph=20.,Pl=2.3)
    p['sr'].update(Ph=44.,Pm=15.,Pl=2.35)
    p['Tng']=[-20.,-51.,-78.,-155.]
    p['eta']=.82
    return p
def gaps(b,split):
    return {h['id']:h['dTmin'] for h in (b['split']+b['hx'][2:] if split else b['hx'])}
def trains(b):
    t=b['comp']
    return np.array([sum(t[i]['W'] for i in row)*1e-6 for row in [('pr1','pr2'),('lr',),('sr1','sr2')]])
if __name__=='__main__':
    for eos,p in [('SRK',JS),('SRK',{}),('PR',JS),('PR',j03()),('PR',design())]:
        choose(eos)
        pt,b=mfc.point_from_site(p)
        print(eos,trains(b),trains(b).sum(),gaps(b,p.get('split')),pt['F'],[(i,b['pts'][i]['phase']) for i in ['ng2','ng3','prLiq','lr3','sr4']],flush=True)
        if p in (JS,design()):
            m=mfc.MFC(pt,b,N=4,free=set(),sup_eq=True,dTmin=None)
            print(m.infeas_at_init(),m.solve(),m.report()['W_MW'],m.max_violation(),m.phase_check(),flush=True)
