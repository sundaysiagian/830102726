"""Figures for the integrated control study. All lines use exported trial data."""
from review7 import rows,read,plt,ROOT,np,green,blue,ink,clay,g0
def main():
    plt.rcParams.update({'font.size':10,'axes.titleweight':'bold','axes.titlecolor':ink,'axes.labelcolor':ink,
      'axes.spines.top':False,'axes.spines.right':False,'xtick.color':ink,'ytick.color':ink,'font.family':'DejaVu Sans'})
    def chart():
        fig,axs=plt.subplots(1,2,figsize=(12,4.7),layout='constrained')
        for x in axs:
            x.grid(axis='y',color=g0,lw=.7);x.set_axisbelow(True)
        return fig,*axs
    fig,x,y=chart()
    a=rows('march8')
    for i,(key,clr,name) in enumerate([('feed1+',clay,'+1% feed'),('feed-',blue,'−0.5% feed')]):
        for tag in [0,1]:
            z=[r for r in a if r['case']==key and int(r['nonlinear'])==tag]
            x.plot([float(r['t_s']) for r in z],[float(r['min_K']) for r in z],color=clr,
              ls='-' if tag else 'None',marker=None if tag else 'o',markevery=14,ms=4.5,mfc='white',lw=2,label=name if tag else None,zorder=4-tag)
    for ax in [x,y]:ax.axhline(2.,c=ink,lw=1.1,ls='--')
    x.set(xlim=(0,12),ylim=(1.1,2.45),ylabel='Lowest approach or superheat (K)',xlabel='Time after feed step (s)',title='SIMC response to a sudden feed change')
    x.legend(frameon=False,loc='lower right')
    b=read('robust8')['sweep']
    spec=[('SIMC','SIMC',green),('slow','Slower SIMC',blue),('ZN','Ziegler–Nichols',clay)]
    for model,display,clr in spec:
        z=[r for r in b if r['method']==model and r['case']=='feed1+']
        y.plot([r['ramp_s'] for r in z],[r['min_K'] for r in z],lw=2,color=clr,marker='o',ms=4,label=display)
    y.set(xlabel='Duration of 1% feed increase (s)',ylabel='Lowest value in 600 s (K)',ylim=(.48,2.34),
          xscale='symlog',xlim=(-.08,210),title='Longer ramps reduce the initial dip')
    vals=[0,2,5,10,20,45,90,180];y.set_xticks(vals,labels=vals)
    y.legend(loc='lower right',frameon=False)
    fig.supxlabel('Left   •   Nonlinear simulation in solid lines and local model in circles.        Right   •   Local model, compressed time axis.        Dashed   •   2 K screen.',fontsize=9,color=ink)
    fig.savefig(ROOT/'figures/transient8.png',dpi=175);plt.close(fig)
    fig,x,y=chart()
    d=read('dynamic8')['tests']
    for met,display,clr in spec:
        a=[v for v in d.values() if v['method']==met and v['ramp_s']==0]
        x.scatter([v['command_TV_span'] for v in a],[v['product_IAE_Ks'] for v in a],s=38,c=clr,label=display,alpha=.85,edgecolor='white',lw=.55)
    x.set(xscale='log',yscale='log',ylabel='Integrated absolute product error (K s)',xlabel='Total command movement (summed spans)',title='Temperature recovery and actuator movement')
    x.legend(frameon=False,fontsize=9)
    a=rows('trace8')
    w=[v for v in a if v['label']=='joint+_180_SIMC' and float(v['t_s'])<=250]
    tt=[float(v['t_s']) for v in w]
    m=read('dynamic8')['model']['x']
    for i,color in [(1,blue),(2,green)]:
        for key in ['SP','PV']:
            vs=[1e3*(float(r['R'+str(i)+'_'+key])-m[14+i]*3600/613706) for r in w]
            y.plot(tt,vs,color=color,lw=1.8,ls='--' if key=='SP' else '-',label='R'+str(i)+(' target' if key=='SP' else ' measured'))
    y.set(xlabel='Time (s)',ylabel='Change from starting ratio (g/kg NG)',title='Ratios during the combined upward ramp',xlim=(0,250))
    y.legend(frameon=False,fontsize=9,ncol=2)
    fig.supxlabel('Left   •   Twelve step cases per tuning, logarithmic axes.        Right   •   SIMC with measured feedforward. R3 stays shut throughout.',fontsize=9,color=ink)
    fig.savefig(ROOT/'figures/tracking8.png',dpi=175);plt.close(fig)
if __name__=='__main__':main()
