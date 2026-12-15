"""Conservative case only. B07 inlet data are design points, not proven hard ceilings."""
from control import load
from study import *
def volume_check():
    choose('PR')
    limits={'pr2':36.,'lr':42.,'sr':42.}
    out={}
    for mode in ['I','II']:
        p=load('mode_I')['point']
        rows=[]
        for k in range(3):
            m=system(p,N=N,ua=load('area')['limits'],mode=mode)
            vol={}
            for c,q in limits.items():
                s=m.cold[c]
                vol[c]=m.F[c]*s['so']['Z']*srk.R*s['Tout']/s['Pc']
                m.nlp.ineq(vol[c],0,q,c+'.suction_volume')
            status=solve(m)
            a=dict(status=status,violation=m.max_violation())
            rows.append(a)
            if status not in ACCEPT:break
            a.update(evaluate(m),active=active(m),suction_m3_s={i:m.val(v) for i,v in vol.items()})
            a['passes_replay']=not a['mismatch'] and min(a['site_dT'].values())>=FLOOR-.001 and abs(a['Wsite']-a['W_MW'])<1e-3 and a['violation']<1e-6
            if a['passes_replay']:break
            p=a['point']
        out[mode]=rows
    save('volume_case',dict(B07_m3_s=limits,tests=out))
if __name__=='__main__':volume_check()
