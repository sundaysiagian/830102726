import numpy as np, math
J=18219.95
print('S27 1% J* =',J*.01,'0,5%',J*.005,'2%',J*.02)
for n in (36000,288000):
    s=np.float32(0); v=np.float32(J)
    for _ in range(n): s=np.float32(s+v)
    m=float(s)/n; print('float32 rerata',n,round(m,2),'error %',round(abs(m-J)/J*100,4))
for T in (4,8,16): print('MTBF batas bawah 95%',T,round(T/-math.log(.05),2))
V=(250*190*80-244*184*74)/1000; print('ABS cm3',V,'g',V*1.04,'+kit',V*1.04+175)
for P in (26,60): print('Q m3/jam',P,round(P/(1.09*1005*10)*3600,2))
print('DNL->INL', 3.24-.60+11.68, 3.24-.60+11.68+1.70)
print('S22 s',4096*10/460800)
print('S03/theta',10/280,'S14 LNG K',.15*.05*20,'% rentang',.15*5)
print('frame/jam',36000,'S12',36)
