"""Regenerate document graphics from the numeric ledgers. Indonesian labels."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
import numpy as np
from control import load,ROOT
DARK='#122c40';BLUE='#116e91';ORANGE='#c46622';GREEN='#b9e2c9';RED='#f4c7c0';GOLD='#f5d475'
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,
   'axes.edgecolor':'#708392','axes.labelcolor':DARK,'axes.titlecolor':DARK,
   'text.color':DARK,'axes.titleweight':'bold','axes.titlelocation':'left','axes.titlepad':10,
   'axes.formatter.useoffset':False,'legend.frameon':False})
def finish(f,name):
    f.savefig(ROOT/'figures'/(name+'.png'),dpi=155,bbox_inches='tight',pad_inches=.2)
    plt.close(f)
def slices():
    names={'SR1.T2':'Suhu srDis1 (°C)','LR.T2':'Suhu lrDis (°C)','F.pr2':'Laju prLPv (mol/s)',
           'pr.cond':'Tekanan prDis (bar a)','pr.motor':'Motor PR (MWe)','lr.motor':'Motor LR (MWe)',
           'lr.superheat':'Superheat LR (K)','sr.superheat':'Superheat SR (K)','Tng4':'Suhu ng4 (°C)',
           'pr1.superheat':'Superheat PR MP (K)','pr2.superheat':'Superheat PR LP (K)'}
    labs=['Kilang • dua suhu keluaran kompresor','Kilang • laju PR dan suhu srDis1','06   Kondensasi dan batas motor PR',
          '07   Daya motor PR dan LR','08   Superheat LR dan SR','09   NG3 dengan bypass JT','10   Uap balik pada dua tekanan PR']
    keys=['plant','prflow','06','07','08','09','10']
    for label,key,s in zip(labs,keys,load('slices')):
        a,b=s['axes']
        centre=np.array(s['centre'])-[273.15 if 'T' in k else 0. for k in [a,b]]
        x,y=centre[:,None]+np.array(s['width'])[:,None]*np.linspace(-1,1,21)
        u=np.full((21,21,8),np.nan)
        for i,j,*v in s['points']:u[j+10,i+10]=v
        f=plt.figure(figsize=(12,5.6))
        gs=f.add_gridspec(2,2,width_ratios=[1.1,1],height_ratios=[1.45,1],hspace=.25,wspace=.28,left=.09,right=.98,bottom=.2,top=.79)
        ax=f.add_subplot(gs[:,0]);p=f.add_subplot(gs[0,1]);q=f.add_subplot(gs[1,1],sharex=p)
        ax.pcolormesh(x,y,u[:,:,1],shading='nearest',cmap=ListedColormap([RED,GREEN]),vmin=0,vmax=1)
        cs=ax.contour(x,y,u[:,:,0],levels=5,colors=BLUE,linewidths=.85)
        lbl=ax.clabel(cs,fmt='%.1f',fontsize=8,inline=False)
        for t in lbl:
            xx,yy=np.abs((np.array(t.get_position())-centre)/s['width'])
            if (xx<.22 and yy<.24) or xx>.93 or yy>.93:t.remove()
            else:t.set_bbox(dict(pad=.25,facecolor='white',alpha=.86,edgecolor='none'))
        tones=['#962e31','#235047','#8c4087','#a85a00','#46348c','#333333']
        for row in s['limits']:
            if row['state']!='edge':continue
            field=np.full((21,21),np.nan)
            for (i,j,*_),w in zip(s['points'],row['margin']):field[j+10,i+10]=w
            if np.nanmin(field)<0<np.nanmax(field):
                ax.contour(x,y,field,levels=[0],colors=tones[row['group']-1],linewidths=1.35)
            for k,(v,w) in enumerate(zip(field[10],field[10,1:])):
                if (v<0<=w or v>=0>w):
                    xc=x[k]-v*(x[k+1]-x[k])/(w-v)
                    p.axvline(xc,ls='--',color=tones[row['group']-1],lw=1.25)
        ax.axhline(centre[1],color=DARK,ls=':',lw=1)
        ax.scatter(*centre,marker='*',s=200,c=DARK,edgecolor='white',zorder=10)
        ax.set(xlabel=names[a],ylabel=names[b],title='Kontur J  (USD/jam)')
        p.set_title('Irisan pada garis putus-putus')
        p.plot(x,u[10,:,0],color=BLUE,lw=2)
        p.scatter(*[centre[0],u[10,10,0]],c=DARK,s=120,marker='*',zorder=5)
        p.set_ylabel('J  (USD/jam)')
        p.tick_params(labelbottom=False);p.grid(axis='y',alpha=.23)
        gr=u[10,:,2:].T
        c=np.where(gr< -1e-7,0,np.where(gr<1e-7,1,2)).astype(float)
        c[np.isnan(gr)]=np.nan
        q.pcolormesh(x,range(6),c,shading='nearest',cmap=ListedColormap([RED,GOLD,GREEN]),vmin=0,vmax=2,
                     linewidth=.3,edgecolors='white')
        q.set_yticks(range(6),['C1 motor','C2 UA','C3 SH, LNG','C4 pinch','C5 tekanan','C6 internal'],fontsize=8)
        q.invert_yaxis();q.set_xlabel(names[a])
        for t,color in zip(q.get_yticklabels(),tones):t.set_color(color)
        for ax2 in (q,):
            ax2.axvline(centre[0],color=DARK,ls=':',lw=1)
            for i in np.where((c[:,1:]!=c[:,:-1]).any(axis=0))[0]:
                ax2.axvline(.5*(x[i]+x[i+1]),ls='--',color=ORANGE,lw=.8)
        f.text(.065,.935,label,fontsize=16,fontweight='bold')
        f.text(.065,.875,'Mode I   /   batas UA tetap   /   ★ IPOPT   /   warna C1–C6 menandai batas yang memotong bidang',fontsize=10)
        f.legend(handles=[Patch(facecolor=h,label=t) for h,t in [(GREEN,'Layak atau longgar'),(GOLD,'Aktif pada irisan'),(RED,'Melanggar batas')]],
                 loc='lower center',ncol=3,fontsize=9)
        finish(f,key)
def extra():
    s=load('starts')['runs']
    a=load('mode_I')
    f,(p,q)=plt.subplots(1,2,figsize=(11,4.2),layout='constrained')
    for i in s:
        x=i['n'];y=i['start'][11];z=i['end'][11]
        p.plot([x,x],[y,z],color='#9eafb3')
        p.scatter(x,y,color=BLUE,s=14)
        p.scatter(x,z,color=ORANGE,s=14)
    p.set(title='Tekanan isap SR • awal (biru) dan akhir (jingga)',xlabel='Nomor inisialisasi',ylabel='Tekanan (bar a)')
    q.scatter([v['n'] for v in s],[(v['J']-a['cost']['I']) for v in s],s=16,color=BLUE)
    q.axhline(0,ls=':',color=DARK);q.set_ylim(-.01,.01)
    q.set(title='Selisih terhadap solusi nominal',xlabel='Nomor inisialisasi',ylabel='ΔJ (USD/jam)')
    finish(f,'starts')
    f,p=plt.subplots(figsize=(8,4.5),layout='constrained')
    for label,artist in [('lr.Pl','o'),('pr.motor','s'),('sr.superheat','^'),('no solution','x')]:
        xx=[];yy=[]
        for row in load('borders'):
            for i,j in row['borders']:
                sw=set(i['active'])^set(j['active'])
                if ('no solution' in sw and label=='no solution') or ('no solution' not in sw and label in sw and (label!='lr.Pl' or 'pr.motor' not in sw)):
                    xx.append(row['sw']);yy.append(50*(i['feed']+j['feed']))
        p.scatter(xx,yy,marker=artist,s=55,label={'lr.Pl':'Tekanan LR','pr.motor':'Motor PR','sr.superheat':'Superheat SR','no solution':'Gagal konvergen'}[label])
    p.grid(alpha=.2);p.legend(bbox_to_anchor=(1,.95))
    p.set(title='Perubahan himpunan aktif • hasil biseksi',xlabel='Suhu masuk air laut (°C)',ylabel='Laju umpan (% nominal)')
    finish(f,'border')
    ff=load('ratios')
    f,(p,q)=plt.subplots(1,2,figsize=(11,4.5),layout='constrained')
    for i,k in enumerate(['FF-1','FF-2','FF-3']):
        u=ff[k]
        p.bar(np.arange(4)+(i-1)*.23,u['net_mol_s'],.22,label=k)
        q.plot([0,.01,.1,1],[v.get('delta_MW',np.nan) for v in u['drift'][:4]],marker='o',label=k)
    p.set_xticks(range(4),['N₂','C1','C2','C3']);p.axhline(0,color=DARK,lw=.7)
    p.set(title='Neraca awal • rasio 0,1%',ylabel='Akumulasi (mol/s)')
    q.set(xlabel='Make-up / sirkulasi (%)',ylabel='Δ daya poros (MW)',title='Setelah satu jam • kondisi tetap')
    q.set_xscale('symlog',linthresh=.01);q.set_xticks([0,.01,.1,1],['0','0,01','0,1','1'])
    for ax in p,q:ax.legend();ax.grid(axis='y',alpha=.2)
    finish(f,'11')
    v=load('soc')
    f,(p,q)=plt.subplots(1,2,figsize=(11,4.3),layout='constrained')
    for i,(k,l) in enumerate([('H','H ideal'),('single','CV tunggal'),('benchmark','H acuan'),('instrument','H instrumen'),('reserve','H cadangan')]):
        rows=[r['policies'][k] for r in v['cases']]
        losses=[r['loss'] for r in rows if r.get('loss') is not None]
        p.barh(i,len(losses),color=BLUE)
        p.text(len(losses)+.4,i,str(len(losses)),va='center')
        q.scatter(losses,i+np.linspace(-.18,.18,len(losses)),color=BLUE,s=19,alpha=.7)
    for ax in p,q:
        ax.set_yticks(range(5),['H ideal','CV tunggal','H acuan','H instrumen','H cadangan'])
        ax.invert_yaxis();ax.grid(axis='x',alpha=.2)
    p.set(xlim=(0,len(v['cases'])),title='Kasus yang dapat dibandingkan',xlabel='Jumlah kasus dari 33 uji')
    q.set(title='Loss pada kasus yang lolos',xlabel='J − J optimum (USD/jam)')
    finish(f,'soc')
    d=load('dynamics')['loops']
    for h,keys in enumerate([['sh1','sh2','sh3','sh4'],['tc1','pc1','pc2','pc3']]):
        f,axs=plt.subplots(4,2,figsize=(10,9.3),layout='constrained')
        for row,k in enumerate(keys):
            for j in range(2):
                ax=axs[row,j];u=d[k]
                for col,(name,r) in zip([BLUE,ORANGE],u['curves'].items()):
                    ax.plot(r['time_s'],np.array(r['out'])[:,j],label=name,color=col,lw=1.65)
                ax.axhline(0,ls=':',lw=.65,color=DARK)
                ax.set_xlim(0,u['theta']*20);ax.grid(alpha=.18)
                ax.ticklabel_format(axis='y',style='sci',scilimits=(-2,2))
                if not row:ax.set_title(['Kenaikan umpan 1%','Kenaikan suhu laut 1 K'][j])
                if not row and not j:ax.legend(loc='lower right',bbox_to_anchor=(1,1.02),borderaxespad=0,ncol=2,fontsize=8)
                if row==3:ax.set_xlabel('Waktu (s)')
                ax.set_ylabel(k+('  (bar)' if k.startswith('pc') else '  (K)'))
        finish(f,['response_SH','response_PC'][h])
def draw():
    slices()
    extra()
if __name__=='__main__':draw()
