"""Conditional R3 routing. Same area and temperatures. No secondary withdrawal actuator.
Proposed HP makeup enters the common header. Hypothetical passive phase losses are after B letdowns.
"""
from cascade import *
from envelope6 import proj,value,Fixed,replay,profiles,header,save_csv,threadpool_limits
from hardware import gapmean
from scipy.optimize import root as system_root
from copy import deepcopy
keys=('ANG','AMR','BNG','BMR')
def wt(x):return x*M/(x@M)
def grade(w):return mol([0.,w,1.-w,0.])
def phase_data(st,level):
    a=st[level+'NG.LP'];t=a['T_C']+C;p=a['p_bar']
    h,s,b,Z,x,y,*_=flash(t,p,pr)
    assert 0<b<1
    f=b*(y@M)/(pr@M)
    l=wt(x)[1];v=wt(y)[1]
    assert abs((1-f)*l+f*v-.65)<1.e-9
    return dict(t=t,p=p,x=x,y=y,liquid=l,vapour=v,beta_mass=f,beta_mole=b)
def fraction(a,grade):return (grade-a['liquid'])/(a['vapour']-a['liquid'])
def setup(n,env,records):
    d=env[n][-1];v=d['tests']['0.2']
    kw=proj(records[n]['inputs']);kw['F']=v['feed_kg_s'];kw['X']=np.array(kw['X'])
    m=Fixed('nominal',kw=kw);a=v['candidate']
    r=replay(m,dict(u=np.array(a['u']),net_MW=a['net_MW']),True)
    assert r['accepted']
    return r,m
def dynamics(r,m,ratio=.0001,src=.90,trim=False,external_loss=None,override_pressures=None,grid=96):
    """Solve four UA equations at unchanged pressures and downstream flow targets."""
    st=r['ledger']['streams'];p=st['PR.0']['p_bar'];tc=st['PR.0']['T_C']+C
    A=phase_data(st,'A');B=phase_data(st,'B');f=fraction(B,src)
    if not 0.<=f<=1.:return dict(possible=False,reason='outside coexisting phase grades',f=f)
    def temp(k):return st[k]['T_C']+C
    tin=temp('PR.Bin');tout=temp('BNG.HP')
    def part(tag,to):return (tag,np.array(st[tag]['x']),st[tag]['p_bar'],temp(tag),to,st[tag]['kg_s'])
    hots=[[part('NG.0',tin)],[part('LR.0',tin),part('SR.0',tin)],[part('NG.scrub',tout)],[part('LR.A',tout),part('SR.A',tout)]]
    kg0=np.array([st[k+'.in']['kg_s'] for k in keys]);ua=np.array([m.areas[k] for k in keys])
    mu=grade(src)
    def pressure_change(pa,pb):
        nonlocal A,B,f
        b={}
        for k,y,h in [('A',pa,tin),('B',pb,tout)]:
            b[k+'NG.LP']=dict(p_bar=y,T_C=Th(pr,y,H(pr,p,h))-C)
        A=phase_data(b,'A');B=phase_data(b,'B');f=fraction(B,src)
        assert 0<=f<=1
    def evaluate(mass,N=grid):
        F=mass.sum();mb=sum(mass[2:]);loss=F*ratio/(1+ratio) if external_loss is None else external_loss;pre=F-loss
        if loss>.15+1.e-9:raise ValueError('make-up flow exceeds 0.15 kg/s')
        assert min(mass)>0. and loss*f<=mb*B['beta_mass'] and loss*(1.-f)<=mb*(1-B['beta_mass'])
        xr=grade((.65*F-src*loss)/pre);xb=grade((.65*mb-src*loss)/(mb-loss))
        hmix=(H(xr,p,tc)*pre+H(mu,p,tc)*loss)/F
        mixT=Th(pr,p,hmix)
        out=[];u=[]
        for j,k in enumerate(keys):
            a=A if j<2 else B
            z0=pr if j<2 else xb
            pin=a['p'];t0,t1=(mixT,tin) if j<2 else (tin,tout)
            flow=mass[j];mc=flow if j<2 else flow*(mb-loss)/mb
            hot=hots[j]+[('self',pr,p,t0,t1,flow)]
            if j==1:hot.append(('B feed',pr,p,t0,t1,mb))
            q=sum(v*(H(y,h,i)-H(y,h,o)) for _,y,h,i,o,v in hot)
            h0=H(z0,pin,a['t'])
            tr=Th(z0,pin,h0+q/mc)
            res=profile(hot,z0,pin,h0,tr,mc,N,False)
            if res['UA_MW_K'] is None:raise ValueError('temperature cross')
            out.append(dict(tag=k,hot=flow,cold=mc,T=tr,gap=res['min_K'],UA=res['UA_MW_K']))
            u.append(res['UA_MW_K'])
        return np.array(u)-ua,dict(F=F,mb=mb,loss=loss,pre=pre,xr=xr,xb=xb,mixT=mixT,branches=out)
    # Two adjustable manifold pressures with the same bounds as the parent model.
    initial=np.array([A['p'],B['p']])
    if override_pressures is not None:
        assert not trim
        pressure_change(*override_pressures)
    def eq(x):
        if trim:pressure_change(*(x[4:]*initial))
        err,part0=evaluate(kg0*x[:4])
        if not trim:return err/ua
        cuts=[]
        for j,lvl,xx in [(0,A,pr),(2,B,part0['xb'])]:
            b=part0['branches'][j:j+2]
            margin=min(min(i['T'] for i in b)-dew(lvl['p'],xx),min(i['gap'] for i in b))
            cuts.append(min(margin-2.20,(m.max[6+j//2]-lvl['p'])*10.))
        return np.r_[err/ua,cuts]
    sol=system_root(eq,np.ones(6 if trim else 4),method='hybr',options={'xtol':2.e-10,'maxfev':55})
    final_res=max(abs(eq(sol.x)))
    mass=kg0*sol.x[:4];e,d=evaluate(mass)
    assert final_res<1.e-6 and all(m.min[6:8]-1.e-7<=np.array([A['p'],B['p']])) and all(m.max[6:8]+1.e-7>=np.array([A['p'],B['p']]))
    assert max(abs(e))<1.e-7 and min(mass-m.min[:4])>=0 and min(m.max[:4]-mass)>=0,(e,sol.message)
    fine,df=evaluate(mass,384)
    pre=d['pre'];loss=d['loss'];mb=d['mb'];xr=d['xr'];xb=d['xb']
    fresh={};u=deepcopy(r['ledger']['units'])
    def put(k,q,x,p,t):
        h,s,v,Z,*_=flash(t,p,x);den=x@M
        fresh[k]=dict(kg_s=q,mol_s=q/den,x=x,p_bar=p,T_C=t-C,h_kJ_kg=h/(1000*den),dotH_MW=q*h/(1.e6*den),indicator=v,V_m3_s=q*Z*R*t/(den*1.e5*p))
    def new(name,ins,outs,W=0.,Q=0.):u[name]=dict(inputs=ins,outputs=outs,W_in_MW=W,Q_out_MW=Q)
    put('MU',loss,mu,p,tc);put('PR.0',pre,xr,p,tc);put('PR.add',d['F'],pr,p,d['mixT'])
    put('A.B',mb,pr,p,d['mixT']);put('PR.Bin',mb,pr,p,tin)
    new('R3 mixer',['PR.0','MU'],['PR.add'])
    new('PR split A',['PR.add'],['ANG.in','AMR.in','A.B'])
    lost=[]
    for j,b in enumerate(d['branches']):
        k=keys[j];a=A if j<2 else B;z0=pr if j<2 else xb
        put(k+'.in',b['hot'],pr,p,d['mixT'] if j<2 else tin)
        put(k+'.HP',b['hot'],pr,p,tin if j<2 else tout)
        put(k+'.LP',b['hot'],pr,a['p'],a['t'])
        put(k+'.ret',b['cold'],z0,a['p'],b['T'])
        if j>=2:
            put(k+'.remaining',b['cold'],xb,a['p'],a['t'])
            for name,c,wx in [('vap',f,B['y']),('liq',1-f,B['x'])]:
                label=k+'.loss_'+name;lost.append(label)
                put(label,loss*b['hot']/mb*c,wx,a['p'],a['t'])
            new(k+' assumed losses',[k+'.LP'],[k+'.remaining',*lost[-2:]])
            u['HX '+k]['inputs']=[k+'.remaining' if i==k+'.LP' else i for i in u['HX '+k]['inputs']]
        b.update(superheat=b['T']-dew(a['p'],z0),fine_gap=df['branches'][j]['gap'])
    def combine(tags,x,p):
        total=sum(fresh[i]['kg_s'] for i in tags)
        return Th(x,p,sum(fresh[i]['dotH_MW'] for i in tags)*1000./total)
    ta=combine(['ANG.ret','AMR.ret'],pr,A['p']);tb=combine(['BNG.ret','BMR.ret'],xb,B['p'])
    put('A.ret',sum(mass[:2]),pr,A['p'],ta)
    for tag in ['B.ret','B.dry']:put(tag,mb-loss,xb,B['p'],tb)
    w1,t1=compressor(xb,B['p'],tb,A['p']);w1*=.001*(mb-loss)
    put('PR.side',mb-loss,xb,A['p'],t1)
    th=combine(['PR.side','A.ret'],xr,A['p'])
    put('PR.mix',pre,xr,A['p'],th)
    w2,t2=compressor(xr,A['p'],th,p);w2*=.001*pre
    put('PR.H',pre,xr,p,t2)
    u['C7 PR1']['W_in_MW']=w1;u['C7 PR2']['W_in_MW']=w2
    swheat=fresh['PR.H']['dotH_MW']-fresh['PR.0']['dotH_MW']
    u['C6 PR.H']['Q_out_MW']=swheat
    states={**st,**fresh}
    def terms(tags):
        arr=np.zeros(6)
        for k in tags:
            b=states[k];mi=b['kg_s'];x=np.array(b['x'])
            arr+=np.r_[mi,mi*x/(x@M),mi*b['h_kJ_kg']*.001]
        return arr
    res={};Q=W=0.
    for k,b in u.items():
        diff=terms(b['inputs'])-terms(b['outputs'])
        Q+=b['Q_out_MW'];W+=b['W_in_MW']
        diff[-1]+=b['W_in_MW']-b['Q_out_MW'];res[k]=diff
    outer=terms(['NG.in','MU'])-terms(['NG.S','NG.NGL',*lost]);outer[-1]+=W-Q
    assert max(abs(sum(res.values())-outer))<1.e-8
    for k in states:
        a=sum(k in b['inputs'] for b in u.values());b=sum(k in b['outputs'] for b in u.values())
        assert (a,b)==((1,0) if k in ['NG.in','MU'] else (0,1) if k in ['NG.NGL','NG.S',*lost] else (1,1)),k
    maxres=np.max(np.abs(list(res.values())),axis=0)
    assert max(max(maxres),max(abs(outer)))<1.e-6,(maxres,outer)
    sea,ls=profiles('guarded',r)
    ts=np.linspace(tc,t2,385);qs=np.array([(H(xr,p,i)-H(xr,p,tc))*pre/1000. for i in ts])
    assert abs(qs[-1]-swheat)<1.e-6
    ls['C6 PR.H']=(ts-C,qs,*ls['C6 PR.H'][2:])
    water=header(sea,ls,quick=True)['teos']
    motor=np.array(r['motor_MW']);motor[0]=(w1+w2)/.97
    assert abs(W-(sum(motor)*.97-r['recovered_MW']))<1.e-6
    gap=min([r['branches'][k]['fine_min_K'] for k in ['L','S']]+[b['fine_gap'] for b in d['branches']])
    sh=min([r['branches'][k]['superheat'] for k in ['L','S']]+[b['superheat'] for b in d['branches']])
    assert fresh['PR.0']['indicator']<1e-6 and fresh['PR.add']['indicator']<1e-6
    passed=bool(min(gap,sh)>=2.-2.e-5 and min(np.array([65,32,65])-motor)>-1.e-6 and water['available'] and water['all_hardware'] and water['header_within_limits'])
    return dict(possible=True,passed=passed,passes_extra_0p2=bool(passed and min(gap,sh)>=2.2-2.e-5),ratio=loss/pre,src=src,
        residual=final_res,trim=trim,initial_pressure=initial,
        V_fraction=f,grade_A=A,grade_B=B,solution=d,maxres=maxres,outer=outer,intervals384=fine,stage_replacements=fresh,
        **({'intervals96':e} if grid==96 else {'solver_grid':grid,'area_error':e}),
        connections={k:{j:x[j] for j in ['inputs','outputs','Q_out_MW','W_in_MW']} for k,x in u.items()},
        residuals=res,water=water,net_MW=W,change_kW=1000*(W-r['net_MW']),min_gap=gap,min_sh=sh,motor_MW=motor,
        status=sol.message,nfev=sol.nfev)
def main():
 with threadpool_limits(limits=1):
    q=value('control_laws');env=value('envelope')
    result={};rows=[]
    for n in value('reviewed'):
        r,m=setup(n,env,q);result[n]={}
        vals=[('proposed',.0001,.9)]
        if n=='nominal':vals+=[('sealed',0.,.9),('matched',.0001,.65),('rate_low',.00009,.9),('rate_high',.00011,.9),('grade_low',.0001,.81),('grade_high',.0001,.99)]
        for name,rate,src in vals:
            a=dynamics(r,m,rate,src)
            result[n][name]=a
            print('R3',n,name,a.get('change_kW'),a.get('min_sh'),a.get('passed'),a.get('passes_extra_0p2'),flush=True)
            if name=='sealed':assert abs(a['change_kW'])<1.e-4
            if not a['possible']:
                rows.append([n,name,rate,src,False,None,a['f']]+[None]*14)
                continue
            d=a['solution'];V=a['V_fraction']
            rows.append([n,name,rate,src,True,a['passed'],V,d['pre'],d['loss'],d['loss']*V,d['loss']*(1.-V),a['net_MW'],a['change_kW'],a['min_gap'],a['min_sh'],a['passes_extra_0p2'],
                a['water'].get('m3_h'),a['maxres'][0],max(a['maxres'][1:5]),a['maxres'][5],a['outer'][5]])
        dump('routing7',result)
    save_csv('routing7','case test R3 source_C2_w possible pass_base vapour_share PR_ref_kg_s MU_kg_s loss_v_kg_s loss_l_kg_s net_MW delta_kW min_K min_SH_K pass_extra TEOS_m3_h max_unit_mass_kg_s max_unit_component_mol_s max_unit_MW outer_MW',rows)
if __name__=='__main__':main()
