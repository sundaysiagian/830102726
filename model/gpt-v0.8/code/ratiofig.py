from feedcool import plt
from matplotlib.patches import FancyBboxPatch,Polygon
from basis import ROOT
def sketch(rl,rs,variant='Fixed cryogenic UA',filename='ratio_control_locations.png'):
    fig,ax=plt.subplots(figsize=(12.8,6.4),layout='constrained')
    ax.set_xlim(0,14);ax.set_ylim(-.2,7.6);ax.axis('off')
    ink='#19354d';grey='#486477';acol='#08776c';bcol='#985106';ccol='#784595'
    def tx(x,y,s,c=ink,sz=9,w='normal',ha='center'):
        ax.text(x,y,s,color=c,size=sz,fontweight=w,ha=ha,va='center')
    def line(x,y,a,b,c=ink,d=False):
        ax.annotate('',xy=(a,b),xytext=(x,y),arrowprops=dict(arrowstyle='->',lw=1.5,color=c,linestyle='--' if d else '-',shrinkA=0,shrinkB=0))
    def valve(x,y,c):
        for d in (-1,1):ax.add_patch(Polygon([[x,y],[x+.135*d,y+.11],[x+.135*d,y-.11]],fc=c,ec=c))
    def box(x,y,w,h,s):
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.03',fc='#eef3f6',ec='#a7bac7'))
        tx(x+w/2,y+h/2,s,sz=9,w='bold')
    tx(.12,7.32,'System 25   /   Proposed flow ratios   /   '+variant,sz=15,w='bold',ha='left')
    tx(.12,6.94,'Mass basis · arrows show net direction · dashed lines carry flow measurements · one valve per ratio',grey,10,ha='left')
    for x,name in [(1.45,'Feed SW'),(3.15,'A'),(4.75,'Scrub¹'),(6.35,'B'),(8.7,'L'),(11.45,'S')]:box(x,5.55,1.08,.64,name)
    tx(.57,5.87,'NG',w='bold')
    for x,a in [(.85,1.45),(2.53,3.15),(4.23,4.75),(5.83,6.35),(7.43,8.7),(9.78,11.45),(12.53,13.22)]:line(x,5.87,a,5.87)
    tx(13.56,5.87,'LNG',w='bold')
    for x,y,c in [(8.14,3.2,bcol),(10.76,1.7,ccol)]:
        tx(x,6.38,'FT · NG',c,8,'bold')
        ax.scatter([x],[5.87],color=c,s=25)
        line(x,5.77,x,y+.16,c,True)
        valve(x,y,c)
    for y,X,n,c in [(3.2,9.24,'LR',bcol),(1.7,11.99,'SR',ccol)]:
        tx(.6,y,n,c,10,'bold')
        box(1.45,y-.25,2.35,.5,'Compression + SW')
        line(3.8,y,X,y,c)
        tx(5.45,y+.21,'via A, B'+(' and L' if n=='SR' else ''),c)
        line(X,y,X,5.52,c)
        line(X+.33,5.52,X+.33,y-.48,c)
        line(X+.33,y-.48,1.05,y-.48,c)
        line(1.05,y-.48,1.05,y,c);line(1.05,y,1.45,y,c)
        tx(5.7,y-.68,'Letdown + evaporation in '+('L' if n=='LR' else 'S'),c,8)
    tx(7.91,3.55,f'R1 · LR / NG = {rl:.4f}',bcol,9,'bold','right')
    tx(10.55,2.02,f'R2 · SR / NG = {rs:.4f}',ccol,9,'bold','right')
    tx(.6,4.57,'PR',acol,10,'bold');box(1.45,4.32,2.35,.5,'Compression + SW')
    line(3.8,4.57,6.72,4.57,acol);line(6.72,4.57,6.72,5.52,acol);line(4.61,4.57,4.61,5.41,acol);line(4.61,5.41,4.02,5.41,acol);line(4.02,5.41,4.02,5.52,acol)
    line(7.17,5.52,7.17,4.,acol);line(7.17,4.,1.05,4.,acol);line(1.05,4.,1.05,4.57,acol);line(1.05,4.57,1.45,4.57,acol)
    line(3.41,5.52,3.41,4.98,acol);line(3.41,4.98,2.65,4.98,acol);line(2.65,4.98,2.65,4.85,acol)
    line(4.45,5.32,4.45,4.57,acol);valve(4.45,4.98,acol)
    tx(4.84,5.24,'27? / 26?',acol,9,'bold','left')
    tx(4.84,4.98,'R3 · MU / PR = 0',acol,8,'bold','left')
    ax.scatter([3.91],[4.57],s=25,color=acol)
    line(3.94,4.63,4.33,4.92,acol,True)
    tx(3.86,4.32,'FT · PR',acol,8,'bold','left')
    tx(.12,.55,'¹ External scrub.   MU = make-up. Supervisor proposes 27. Equinor Fig. 4-2 identifies make-up in 26. Route unverified.',grey,9,ha='left')
    tx(.12,.21,'Keep R3 shut unless losses match component by component. R1 and R2 reference the local upstream NG flow.',grey,9,ha='left')
    fig.savefig(ROOT/'figures'/filename,dpi=160);plt.close(fig)


