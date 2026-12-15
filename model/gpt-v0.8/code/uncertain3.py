"""One-at-a-time fixed-area sensitivity, with flow and geometry perturbations isolated from the baseline."""
from nlp3 import *
from utilities3 import c1case
def perturb(key,f):
    mix={}
    if key.startswith('PR_wt'):mix['PR']=mol([0.,65*f,100-65*f,0.])
    if key.startswith('LR_wt'):mix['LR']=mol([(100-90*f)/2,90*f,(100-90*f)/2,0.])
    if key.startswith('SR_wt'):mix['SR']=mol([50*f,(100-50*f)*.8,0.,(100-50*f)*.2])
    def change(m,bl):
        m.tables=list(m.tables)
        for i,n in enumerate(['PR','PR','LR','SR']):
            if n in mix:m.tables[i]=Map(i,mix[n])
        if key=='scrub_out':
            er=feed-coldfeed*f
            if er<0 or er>feed*z[2]*M[2]/(z@M):raise ValueError('net external cut outside feed propane inventory')
        feedp=62*f if key=='feed_P' else 62.
        a,b,l,s=np.array([v*(f if key=='target_'+nm else 1) for nm,v in zip('ABLS',[-21.,-53.,-80.,-155.])])+C
        scrubt=a-6.*(f if key=='scrub_temperature_drop' else 1.)
        tc=C+6.+6.*(f if key=='water_approach' else 1.)
        ngin=C+12.*(f if key=='target_feed' else 1.)
        m.tc=tc
        xpr=m.tables[0].x
        if flash(tc,26.,xpr)[2]>1.e-7:raise ValueError('PR supply not fully liquid')
        out={}
        for i,k in enumerate('ABLS'):
            hot,zz,ph,p,ti,to,tr,wx=bl[k]
            ti=[tc,a,b,l][i];to=[a,b,l,s][i]
            zz=m.tables[i].x
            if k=='S':
                pe=10*f if key=='expander_out' else 10.
                ts=TS(zz,pe,flash(to,ph,zz)[1])
                wx=.76*(H(zz,ph,to)-H(zz,pe,ts))
                if wx<0:raise ValueError('negative turbine work')
            ext=[]
            for tag,x0,pa,t0,t1,mass in hot:
                if tag=='NG':
                    pa=feedp
                    t0=[ngin,scrubt,b,l][i]
                    if k=='A':
                        ts=np.linspace(ngin,303.15,97)
                        h=np.array([H(x0,pa,t) for t in ts]);q=mass*(h-h[0])/1000
                        delta=ts-279.15-250*q/1200.
                        if min(delta)<2 or np.diff(q)@gapmean(delta)[0]>.88:raise ValueError('insufficient C1 conductance')
                else:
                    x0=mix.get(tag.split()[0],x0);t0=ti
                ext.append((tag,x0,pa,t0,to,mass))
            out[k]=ext,zz,ph,p,ti,to,tr,wx
        m.altered=out
        return out
    return change
def run_one(k,f,base):
    try:
        m=Fixed('nominal',alter=perturb(k,f))
        ip=Ip(m)
        a=ip.solve(base['u']);b=m.solve(base['u'])
        good=[d for d in [a,b] if d['ok']]
        bad=dict(ok=False,reason='no converged feasible trial',attempts=[compact(a),compact(b)])
        if not good:return bad
        sel=min(good,key=lambda r:r['net_MW'])
        u=sel['u']
        # Direct flash replay of thermal states, no use of nominal compressor ledger for a variant.
        flows=u[:6];left,coef,hp=m.pars[:3]
        ret=hp+(left+coef@flows)/flows
        checks={}
        for i,tag in enumerate(tags):
            block=m.altered[tag[0]];p=u[6+levels[i]];x=block[1]
            hots=[]
            for label,zz,pp,t1,t2,flow in block[0]:
                rate=flow if label=='NG' else {'PR to B':sum(flows[2:4]),'LR':flows[4],'SR':flows[5]}[label]
                hots.append((label,zz,pp,t1,t2,rate))
            tb=Th(x,p,ret[i]);b=(hots,x,block[2],p,block[4],block[5],tb,block[7])
            q=segment(b,96,part=tag[1:] or None)
            if q['UA_MW_K'] is None:return dict(ok=False,reason='temperature cross on replay')
            checks[tag]=dict(gap=q['min_K'],superheat=tb-dew(p,x),relative_UA=q['UA_MW_K']/m.areas[tag]-1)
        accepted=all(min(k['gap'],k['superheat'])>=1.9999 and abs(k['relative_UA'])<=.001 for k in checks.values())
        return dict(ok=accepted,reason='screen only' if accepted else 'failed EOS replay',change_MW=sel['net_MW']-base['net_MW'],sol=compact(sel),checks=checks)
    except (ArithmeticError,ValueError,AssertionError,RuntimeError) as e:return dict(ok=False,reason=type(e).__name__+' '+str(e)[:88])
def main():
    with threadpool_limits(limits=1):
        m=Fixed('nominal');base=m.solve()
        assert base['ok']
        results={}
        for k in ['scrub_out','feed_P','target_feed','target_A','target_B','target_L','target_S','expander_out','water_approach','scrub_temperature_drop','PR_wt','LR_wt','SR_wt']:
            vals=[]
            for f in [.9,1.1]:
                q=run_one(k,f,base)
                vals.append(q)
                print(k,f,q.get('change_MW'),q.get('reason'),flush=True)
            results[k]=vals
            dump('input_screens',results)
if __name__=='__main__':main()
