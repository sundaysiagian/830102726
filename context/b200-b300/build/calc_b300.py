import numpy as np, json
# AHP pairwise (row i vs column j)
C=['C1','C2','C3','C4','C5']
up={(0,1):1,(0,2):2,(0,3):2,(0,4):3,(1,2):2,(1,3):2,(1,4):3,(2,3):1,(2,4):2,(3,4):2}
A=np.ones((5,5))
for (i,j),v in up.items(): A[i,j]=v; A[j,i]=1/v
ev,V=np.linalg.eig(A); k=np.argmax(ev.real); w=np.abs(V[:,k].real); w/=w.sum()
lam=ev.real[k]; CI=(lam-5)/4; CR=CI/1.12
S={'K-A':[5,5,4,4,4],'K-B':[3,2,3,3,2],'K-C':[3,4,3,2,5]}
tot={k:float(np.dot(w,v)) for k,v in S.items()}
print('w',np.round(w,3),'lam',round(lam,4),'CR',round(CR,4)); print({k:round(v,2) for k,v in tot.items()})
# sensitivity: weight of C5 needed for K-C to beat K-A (scale others proportionally)
for w5 in np.linspace(0,1,101):
    ww=w*(1-w5)/(1-w[4]); ww[4]=w5
    if np.dot(ww,S['K-C'])>np.dot(ww,S['K-A']): print('K-C wins at w5>=',round(w5,2)); break
else: print('K-C never wins on w5')
# CPM
T=[('A','Uji waktu hitung model pada Jetson',1,[],'Y'),
   ('B','Format dan ekspor berkas parameter (M1)',2,[],'B'),
   ('C','Model kilang virtual 10 Hz dan lapisan dasar (M2)',3,[],'B'),
   ('D','Desain dan fabrikasi PCB papan antarmuka (M4)',3,[],'Y'),
   ('E','Firmware pengendali M3.1–M3.6',3,['B'],'Y'),
   ('F','Pemilihan ulang pasangan MV dan penalaan PI',2,['C'],'B'),
   ('G','Perakitan dan uji papan (M4, M5)',1,['D'],'Y'),
   ('H','Integrasi HIL; milestone B400',1,['A','C','E','F','G'],'B+Y'),
   ('I','Uji unit dan integrasi',2,['H'],'B+Y'),
   ('J','Uji SP1, SP2, SP7 pada model',3,['I'],'B'),
   ('K','Uji SP3, SP4a, SP5 (penganalisis logika)',2,['I'],'Y'),
   ('L','Uji kemudahan SP4b (5 peserta)',1,['K'],'Y'),
   ('M','Uji ketahanan dan uji batas SP8',3,['J','K'],'B+Y'),
   ('N','Uji keterulangan SP6',1,['M'],'B'),
   ('O','Laporan B500; milestone akhir TA II',2,['M'],'B+Y')]
es={};ef={}
for t,_,d,pre,_ in T:
    es[t]=max([ef[p] for p in pre],default=0); ef[t]=es[t]+d
end=max(ef.values())
lf={};ls={}
for t,_,d,pre,_ in reversed(T):
    succ=[s for s,_,_,pp,_ in T if t in pp]
    lf[t]=min([ls[s] for s in succ],default=end); ls[t]=lf[t]-d
out=[]
for t,n,d,pre,who in T:
    out.append(dict(id=t,name=n,dur=d,pre=pre,who=who,es=es[t],ef=ef[t],ls=ls[t],lf=lf[t],float=ls[t]-es[t]))
    print(t,n[:40],d,pre,'ES',es[t]+17,'EF',ef[t]+16,'float',ls[t]-es[t])
print('total weeks',end)
json.dump(dict(w=w.tolist(),CR=CR,lam=lam,A=A.tolist(),S=S,tot=tot,tasks=out,end=end),open('fig/calc.json','w'),indent=1)
