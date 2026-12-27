"""Comprobación independiente por vértices del politopo y cuadratura."""
from itertools import product
from math import log
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps=35
P=[360,396,424,450,640]
W=[[-567153,0,817349],[-252470,197416,225646],[-54463,53697,251042],[144239,-48681,216772],[-73749,0,195220],[23917,37113,110428],[114881,8873,88736],[56863,0,74706],[77772,-16044,28240]]
pairs=[(i,j) for i in range(3) for j in range(i,4)]
count=0;worst=None
for T in product(range(14),repeat=4):
    cost=sum(a*b for a,b in zip(T,P))
    if sum(T)<2 or cost>5005:continue
    count+=1
    caps=[T[i]*(P[i+1]-P[i]) for i in range(4)]
    v=0;sl=[0]*4
    L=[i for i in range(4) for _ in range(T[i])]
    for k,i in enumerate(L):
        for j in L[k+1:]:
            if i==3:continue
            a,b,d=W[pairs.index((i,j))]
            v+=2*(1000*a+b*P[i]+d*P[j])
            if i==j:sl[i]+=2*(b+d)
            else:sl[i]+=2*b;sl[j]+=2*d
    sl=[s//t if t else 0 for s,t in zip(sl,T)]
    for j in range(4):
        for u in product(*[(0,cap) if cap and i!=j else (0,) for i,cap in enumerate(caps)]):
            r=5005-cost-sum(u)
            if r<0:continue
            z=v+sum(a*b for a,b in zip(sl,u))+max(0,sl[j])*min(r,caps[j])
            gap=2*10**5*5005*(sum(T)-1)-z
            assert gap>=0
            worst=min(worst,(gap,T)) if worst else (gap,T)
print(count,worst)
total=0
for (i,j),(a,b,d) in zip(pairs,W):
    l,r,s,t=[mp.mpf(P[k])/1000 for k in (i,i+1,j,j+1)]
    total+=mp.quad(lambda u: ((a+b*u)*mp.log(min(t,1-u)/s)+d*(min(t,1-u)-s))/u,[l,r])/(1+(i==j))/100000
print('alta',total,10**6*(total/mp.mpf('5.005')+1+mp.log(mp.mpf('.36'))))
beta=F(59696,100000)
assert (1/beta)**3-4/beta+2>0 and 1/beta>F(3,2)
u=[.36,.36725,.3745,.38175];v=[.51449,.50966,.50483]
a=log(.41699/.36); b=log(.5/.41699)
print('soporte',10**6*(a*a/6+2*a*b/3+sum(log(u[i+1]/u[i])*log(2*v[i])/4 for i in range(3))+1-log(25/9)))
