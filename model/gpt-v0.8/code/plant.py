"""Closed network constructed with shared stream IDs. Machine and heat residuals use stream states."""
from cores import *
from feedcool import opt
def ledger(r,branch=None,water_rise=10.):
    d=r['input'];pa,am,al,pl,ll,ps,sl,sm=d['P']
    a,b1,l,s=np.array(d['ends_C'])+C
    ca,cb,cl,cs=np.array(d['returns_C'])+C
    f=d['F'];x=d['x'];f2,y=scrub(f,x)
    ma,mb,ml,ms=r['flows']
    tt=np.array(r['discharge_C'])+C
    tm=r['interstage_mix_C']+C
    tw=d['water_C'];tc=tw+6+C
    streams={};units={};water={};valves={};drums={}
    def st(key,m,z,p,t):
        h,ss,v,Z,xl,yv,tp,err=flash(float(t),float(p),z)
        streams[key]=dict(kg_s=m,mol_s=m/(M@z),x=z,p_bar=p,T_C=t-C,h_kJ_kg=h/(M@z)/1000,dotH_MW=h*m/(M@z)/1e6,indicator=v,V_m3_s=Z*R*t*m/(M@z)/(1e5*p))
    def copy(key,ref,m=None):
        v=streams[ref];st(key,v['kg_s'] if m is None else m,v['x'],v['p_bar'],v['T_C']+C)
    def unit(key,ins,outs,W=0.,Q=0.):
        def bal(prop):
            return sum(streams[k][prop] for k in ins)-sum(streams[k][prop] for k in outs)
        comp=sum((streams[k]['mol_s']*streams[k]['x'] for k in ins))-sum((streams[k]['mol_s']*streams[k]['x'] for k in outs))
        units[key]=dict(inputs=ins,outputs=outs,W_in_MW=W,Q_out_MW=Q,mass_kg_s=bal('kg_s'),components_mol_s=comp,residual_MW=bal('dotH_MW')+W-Q)
    def cool(label,hi,lo,rise=6.):
        D,E=streams[hi],streams[lo]
        q=D['dotH_MW']-E['dotH_MW']
        mw=q*250/rise
        t=np.linspace(E['T_C'],D['T_C'],97)
        dh=np.array([H(D['x'],D['p_bar'],u+C)-E['h_kJ_kg'] for u in t])
        qx=dh*D['kg_s']/1000
        gaps=t-(tw+250*qx/mw)
        assert min(gaps)>1e-5
        U=sum(dq*(log(b/a)/(b-a) if abs(b-a)>1e-8 else 1/a) for dq,a,b in zip(np.diff(qx),gaps,gaps[1:]))
        water[label]=dict(water_kg_s=mw,water_mol_s_H2O_equiv=mw/.01801528,inlet_C=tw,outlet_C=tw+rise,duty_MW=q,min_gap_K=min(gaps),pinch_fraction=qx[gaps.argmin()]/q,profile_UA_MW_K=U,hot_C=t,q_MW=qx,water_C=t-gaps)
        unit(label,[hi],[lo],Q=mw*4*rise/1000)
    st('NG.in',f,x,62.,d['feed_C']+C)
    st('NG.0',f,x,62.,d['feedcooled_C']+C)
    st('NG.A',f,x,62.,a)
    st('NG.scrub',f2,y,62.,a-6.)
    st('NG.NGL',f-f2,np.array([0.,0.,1.,0.]),62.,a-6.)
    for k,t in zip('BLS',[b1,l,s]):st('NG.'+k,f2,y,62.,t)
    cool('C1','NG.in','NG.0',water_rise)
    Qexternal=streams['NG.A']['dotH_MW']-streams['NG.scrub']['dotH_MW']-streams['NG.NGL']['dotH_MW']
    unit('external_scrub',['NG.A'],['NG.scrub','NG.NGL'],Q=Qexternal)
    st('PR.0',ma+mb,pr,pa,tc)
    st('LR.0',ml,lr,pl,tc)
    st('SR.0',ms,sr,ps,tc)
    for k,t in zip('ABL',[a,b1,l]):
        st('SR.'+k,ms,sr,ps,t)
        if k!='L':st('LR.'+k,ml,lr,pl,t)
    st('PR.Bin',mb,pr,pa,a)
    branches={}
    for k,block in blocks(r).items():
        hot,z0,ph,p,ti,to,tr,w=block
        for part in (['NG','MR'] if k in 'AB' else [None]):
            key=k+(part or '')
            if part:
                if branch is not None:tr=branch[key]['ret_C']+C
                h=hot[:1] if part=='NG' else hot[1:]
                m=sum(m0*(H(y0,p0,t0)-H(y0,p0,t1)) for _,y0,p0,t0,t1,m0 in h)/(H(pr,p,tr)-H(pr,ph,ti))
                st(key+'.in',m,pr,ph,ti)
            else:m=r[k]['kg_s']
            branches[key]=m
            st(key+'.HP',m,z0,ph,to)
            st(key+'.LP',m,z0,p,C+r[k]['letdown_C'])
            st(key+'.ret',m,z0,p,tr)
            up=key+'.HP'
            if k=='S':
                st('S.exp',m,z0,10.,Th(z0,10.,H(z0,ph,to)-w))
                unit('C9 SR turbine',[up],['S.exp'],-r['recovery_MW'])
                up='S.exp'
            unit('C8 '+key,[up],[key+'.LP'])
            valves[key]=dict(delta_p_bar=streams[up]['p_bar']-p,molar_quality=r[k]['letdown_beta'],dh_kJ_kg=streams[up]['h_kJ_kg']-streams[key+'.LP']['h_kJ_kg'])
            ii,oo={
                'ANG':(['NG.0','ANG.in'],['NG.A']),
                'AMR':(['LR.0','SR.0','A.B','AMR.in'],['LR.A','SR.A','PR.Bin']),
                'BNG':(['NG.scrub','BNG.in'],['NG.B']),
                'BMR':(['LR.A','SR.A','BMR.in'],['LR.B','SR.B']),
                'L':(['NG.B','LR.B','SR.B'],['NG.L','SR.L']),
                'S':(['NG.L','SR.L'],['NG.S'])}[key]
            if key=='AMR':copy('A.B','PR.0',mb)
            unit('HX '+key,ii+[key+'.LP'],oo+[key+'.HP',key+'.ret'])
    unit('PR split A',['PR.0'],['ANG.in','AMR.in','A.B'])
    unit('PR split B',['PR.Bin'],['BNG.in','BMR.in'])
    for k,p,t,m in [('A',am,ca,ma),('B',al,cb,mb)]:
        st(k+'.ret',m,pr,p,t)
        unit('mix '+k,[k+'NG.ret',k+'MR.ret'],[k+'.ret'])
    for k,p,t,m,zc in [('B',al,cb,mb,pr),('L',ll,cl,ml,lr),('S',sl,cs,ms,sr)]:
        copy(k+'.dry',k+'.ret')
        assert streams[k+'.dry']['indicator']==1
        unit('C10 '+k,[k+'.ret'],[k+'.dry'])
        drums[k]=dict(liquid_kg_s=0.,superheat_K=r[k]['superheat_K'])
    st('PR.side',mb,pr,am,tt[0])
    st('PR.mix',ma+mb,pr,am,tm)
    unit('side mixer',['PR.side','A.ret'],['PR.mix'])
    st('PR.H',ma+mb,pr,pa,tt[1])
    st('LR.H',ml,lr,pl,tt[2])
    st('SR.M',ms,sr,sm,tt[3])
    st('SR.I',ms,sr,sm,tc)
    st('SR.H',ms,sr,ps,tt[4])
    for k,lo,hi in [('PR1','B.dry','PR.side'),('PR2','PR.mix','PR.H'),('LR','L.dry','LR.H'),('SR1','S.dry','SR.M'),('SR2','SR.I','SR.H')]:
        u=streams[lo]
        assert u['indicator']==1
        w=compressor(u['x'],u['p_bar'],u['T_C']+C,streams[hi]['p_bar'],d.get('eta',.82))[0]
        unit('C7 '+k,[lo],[hi],W=w*u['kg_s']/1000)
    for hi,lo in [('PR.H','PR.0'),('LR.H','LR.0'),('SR.M','SR.I'),('SR.H','SR.0')]:
        cool('C6 '+hi,hi,lo)
    # Equilibrium receiver bookkeeping, both phases to the cold path at steady state.
    v=streams['S.LP']
    _,_,frac,_,xl,yv,_,_=flash(v['T_C']+C,sl,sr)
    drums['SR receiver']=dict(liquid_kg_s=v['mol_s']*(1-frac)*(xl@M),vapour_kg_s=v['mol_s']*frac*(yv@M),xl=xl,yv=yv,components_error_mol_s=v['mol_s']*(sr-xl*(1-frac)-yv*frac))
    counts={k:[sum(k in u['outputs'] for u in units.values()),sum(k in u['inputs'] for u in units.values())] for k in streams}
    assert all(c==([0,1] if k=='NG.in' else [1,0] if k in ('NG.S','NG.NGL') else [1,1]) for k,c in counts.items())
    loops={}
    for k,spec in [('PR',pr),('LR',lr),('SR',sr),('NG',None)]:
        def terms(keys):
            return [streams[j] for j in keys if (j.startswith('NG.') if spec is None else np.array_equal(streams[j]['x'],spec))]
        mass=0.;energy=0.;ext=0.;heat=0.
        for name,u in units.items():
            ii,oo=terms(u['inputs']),terms(u['outputs'])
            if not ii and not oo:continue
            mass+=sum(v['kg_s'] for v in ii)-sum(v['kg_s'] for v in oo)
            delta=sum(v['dotH_MW'] for v in oo)-sum(v['dotH_MW'] for v in ii)
            if name.startswith('HX'):heat+=delta
            else:ext+=u['W_in_MW']-u['Q_out_MW']
        boundary=0. if spec is not None else streams['NG.S']['dotH_MW']+streams['NG.NGL']['dotH_MW']-streams['NG.in']['dotH_MW']
        loops[k]=dict(residual_MW=heat+ext-boundary,mass_kg_s=mass,net_HX_gain_MW=heat,external_net_MW=ext)
    qsw=sum(v['duty_MW'] for v in water.values())
    global_res=streams['NG.in']['dotH_MW']-streams['NG.S']['dotH_MW']-streams['NG.NGL']['dotH_MW']+r['net_MW']-qsw-Qexternal
    return dict(streams=streams,units=units,connections=counts,cycles=loops,valves=valves,drums=drums,water=water,total_seawater_kg_s=sum(v['water_kg_s'] for v in water.values()),outside_scrub_net_export_MW=Qexternal,global_residual_MW=global_res,global_mass_kg_s=f-f2-streams['NG.NGL']['kg_s'],max_unit_residual_MW=max(abs(v['residual_MW']) for v in units.values()),max_unit_mass_kg_s=max(abs(v['mass_kg_s']) for v in units.values()),continuous_HP_Mt_y=f2*31536000/1e9)
def main():
    r=calc(DES,N=96,full=True)
    result=ledger(r)
    dump('integrated',r)
    dump('balances',result)
    from ratiofig import sketch
    lr0,sr0=r['flows'][2:]/coldfeed
    dump('ratios',dict(R1=lr0,R2=sr0,R3=0.,kg_s_reference=[coldfeed,coldfeed,sum(r['flows'][:2])]))
    sketch(lr0,sr0)
    print('Integrated',r['net_MW'],r['motor_MW'],{k:v for k,v in result.items() if not isinstance(v,dict)},result['cycles'])
    print([(k,row['min_gap_K']) for k,row in result['water'].items()])
    print([result['streams'][k]['V_m3_s'] for k in ['B.dry','L.dry','S.dry']])
if __name__=='__main__':main()
