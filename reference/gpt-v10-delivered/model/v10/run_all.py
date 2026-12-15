"""Execute from the delivered root with python -I model/v10/run_all.py."""
import os,sys,time
from pathlib import Path
T=time.perf_counter()
for k in ['MKL_NUM_THREADS','OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','NUMEXPR_NUM_THREADS']:os.environ[k]='1'
sys.dont_write_bytecode=True
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
for d in ['figures','results']:(root/d).mkdir(exist_ok=True)
from study import continuation,nominal,save
from ratios import ratios,gerg
from validation import run,load
from dynamic import dynamics
import numpy,casadi,scipy,matplotlib,CoolProp,subprocess
def stamp(name):print('%7.1fs'%(time.perf_counter()-T),name,flush=True)
if __name__=='__main__':
    stamp('VH and J&S reproduction')
    continuation()
    stamp('Fixed conductance and two production modes')
    m=nominal()
    stamp('Component balances and independent EOS')
    a=load('mode_I')
    ratios(a)
    gerg(a)
    stamp('RGA, closed-loop validation, multistart and borders')
    run(m)
    stamp('Transient tests')
    dynamics()
    from audit import verify
    verify()
    from volume_check import volume_check
    volume_check()
    stamp('Figures')
    from plots import draw
    draw()
    assert len(load('starts')['runs'])==30
    assert not a['mismatch'] and abs(a['W_MW']-a['Wsite'])<.001
    assert min(a['site_dT'].values())>=2.
    assert all(abs(v['best'][2]-a['cost']['I'])<.01 for v in load('slices'))
    runtime=time.perf_counter()-T
    save('execution',dict(seconds=runtime,python=sys.version,node=subprocess.check_output(['node','--version'],text=True).strip(),
         packages={s.__name__:s.__version__ for s in (numpy,casadi,scipy,matplotlib,CoolProp)},
         images=sorted(p.name for p in (root/'figures').glob('*.png'))))
    stamp('Complete')
