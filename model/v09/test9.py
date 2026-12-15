"""Check that Fixed9 with v0.8 settings reproduces the v0.8 nominal economic optimum."""
import time
import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from core9 import *
with threadpool_limits(limits=1):
    t=time.time()
    m=Fixed9('nominal')
    print('built %.1f s'%(time.time()-t),flush=True)
    d=solve9(m)
    ref=load8('economic')['nominal']['opt']['sol']
    print('success',d['success'],'net %.9f vs v0.8 %.9f'%(d['sol']['net_MW'],ref['net_MW']),'ratios',d['sol']['ratios'],'active',list(d['sol']['active']),'%.1f s'%(time.time()-t))
    assert abs(d['sol']['net_MW']-ref['net_MW'])<1e-6
    assert max(abs(np.array(d['sol']['u'])-np.array(ref['u'])))<1e-3
    print('replay accepted',d['replay']['accepted'],'audit',{k:float(v) for k,v in d['replay']['audit'].items()})
