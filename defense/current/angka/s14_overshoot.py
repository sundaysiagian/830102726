"""Overshoot satu loop FOPDT + PI SIMC ketika tau dan theta bergeser +-20% (contoh satu loop, bukan model LNG)."""
import math
def sim(tau,th,h=0.001,T=60,Kp=2.0,Ti=4.0):
    n=round(T/h); d=round(th/h); a=math.exp(-h/tau); u=[0.0]*(n+1); y=0; I=0; m=0
    for k in range(n):
        e=1-y; u[k]=Kp*(e+I/Ti); I+=h*e
        y=a*y+(1-a)*(u[k-d] if k>=d else 0.0); m=max(m,y)
    return 100*max(0,m-1)
for th in (0.8,1.0,1.2): print('theta %.1f'%th,['%.2f %%'%sim(t,th) for t in (3.2,4.0,4.8)])
print('h=0,002:', '%.2f'%sim(3.2,1.2,0.002))
