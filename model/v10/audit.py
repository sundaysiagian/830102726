"""Report mass basis, suction volume, and thermal and control residuals."""
from control import load
from basis import *
def verify():
    choose('PR')
    out={}
    for key in ('mode_I','mode_II'):
        a=load(key)
        s=a['streams']
        f=a['F']
        fs={'feed':a['point']['ng']['F'],**f,'pr':f['pr1']+f['pr2']}
        maps={'prLPv':'pr2','prMix':'pr','lrRet':'lr','srRet':'sr','srIC':'sr'}
        volumes={}
        for tag,c in maps.items():
            v=s[tag]
            volumes[tag]=fs[c]*site.call('volume',pts=[[a['z'][c[:2]],v['T'],v['P'],v['phase']]])[0]
        mass={c:F*(MW@JZ['ng' if c=='feed' else c[:2]])*3.6/1000 for c,F in fs.items()}
        h=[site.flash([(JZ['ng'],s[t]['T'],s[t]['P'])])[0]['H'] for t in ['feed','ng4']]
        sw=sum(a['swDuty_W'].values())*1e-6
        residual=(h[0]-h[1])*fs['feed']*1e-6+a['Wsite']-sw
        out[key]=dict(mass_t_h=mass,suction_m3_s=volumes,sw_MW=sw,thermal_residual_MW=residual,
                      sr_minus_reference_m3_s=volumes['srRet']-42,LR_minus_reference_m3_s=volumes['lrRet']-42,
                      phase_pass=not a['mismatch'],W_diff_MW=a['W_MW']-a['Wsite'])
    h=load('soc')
    out['references_passed']=sum(c['optimum']['ok'] for c in h['cases'])
    out['benchmark_small']=[dict(disturbance=c['d'],loss=c['policies']['benchmark'].get('loss'),
        predicted=c['policies']['benchmark'].get('local')) for c in h['cases'][-8:]]
    out['starts_spread_USD_h']=np.ptp([v['J'] for v in load('starts')['runs'] if v['ok']])
    out['VH_max_error']=max(abs(row[2]) for v in load('vh2015').values() for row in v['difference'].values())
    out['strict_delta_pct']=100*(load('continuation')[0]['W_MW']/10.896-1)
    save('verification',out)
if __name__=='__main__': verify()
