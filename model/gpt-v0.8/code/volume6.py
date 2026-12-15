"""Sensitivity only. The manufacturer's inlet design volumes are not certified limits."""
from envelope6 import *
design=np.array([36.,42.,42.])
def check(s):
    if not s['passed']:return False,None
    mx=np.max([t['inlet_m3_s'] for t in s['tests'].values()],axis=0)
    return bool(max(mx/design)<=1.),mx
def main():
 with threadpool_limits(limits=1):
    q=value('control_laws');d=value('envelope');out={};rows=[]
    for n,z in d.items():
        if not z[-1]['passed']:continue
        kw=proj(q[n]['inputs']);kw['X']=np.array(kw['X'])
        start=z[-1]['fraction'];s=z[-1]
        score,v=check(s)
        if score:continue
        out[n]=[]
        for j in range(16):
            if j:
                s=evaluate(n,dict(kw,F=(start-.01*j)*feed),None)
                score,v=check(s)
            out[n].append(dict(volume_pass=score,max_m3_s=v,record=s))
            rows.append([n,j,s['fraction'],s['passed'],*(v if v is not None else [None]*3),score,s['tests']['0.2'].get('net_MW')])
            if score:break
        print('volume',n,s['fraction'],score,flush=True)
    dump('volume_screen',out)
    save_csv('volume_screen','case step fraction balances_water_thermal PR_max_m3_s LR_max_m3_s SR_max_m3_s volume_pass net_MW_at_0.2',rows)
if __name__=='__main__':main()
