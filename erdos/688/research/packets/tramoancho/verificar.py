"""Cálculo exacto con todas las asignaciones inferiores de una criba pequeña."""
from fractions import Fraction as F
from itertools import product,combinations
from math import prod
import sys

def need(ok,*why):
    if not ok:
        print("VIOLATION:",*why)
        raise SystemExit(10)

def subsets(A):
    for k in range(len(A)+1):
        for s in combinations(A,k):
            yield frozenset(s)

def control(n=17):
    X=set(range(1,n+1))
    low=[3,5]
    high=[7,11,13,17]
    rows=[(p,frozenset(i for i in X if i%p==j),F(1,p)) for p in high for j in range(p)]
    R=max(len(s) for p,s,w in rows)
    need(R<=3 and all(p*q>n for p,q in combinations(high,2)),"rango")
    for p,s,w in rows:
        for q in low:need(len({i%q for i in s})==len(s),"incidencia",p,q)
    V=prod(1-F(1,q) for q in low)
    r0=sum(F(1,p) for p in high)
    r=r0/V
    need(0<r<1,"probabilidad")
    avoid={a:{x for x in X if all(x%q!=v for q,v in zip(low,a))}
           for a in product(*(range(q) for q in low))}
    m=len(avoid)
    for S in {t for p,s,w in rows for t in subsets(s)}:
        h=F(sum(S<=D for D in avoid.values()),m)
        if "--self-test" in sys.argv:
            target=V**len(S)
        else:
            target=prod(1-F(len(S),q) for q in low)
        need(h==target,"supervivencia",sorted(S),h,target)
    vals={}
    for a,D in avoid.items():
        P={p:0 for p in high}
        Y={x:0 for x in X}
        for p,S,w in rows:
            k=len(S)
            P[p]+=w*int(S<=D)/V**k
            first=0
            second={x:0 for x in S}
            for U in subsets(S):
                prob=r**len(U)*(1-r)**(k-len(U))
                if S<=D and U==S:
                    first+=prob*w/r0**k
                for x in S:
                    if x in U and S-{x}<=D and U==S:
                        second[x]+=prob*w/r0**k/r
            need(first==w*int(S<=D)/V**k,"grado por clase")
            for x in S:
                part=w/(r0*V**(k-1))*int(S-{x}<=D)
                if "--punto" in sys.argv:
                    part*=int(x in D)
                need(part==second[x],"se debe ignorar el propio punto",x,p,a)
                Y[x]+=part
        vals[a]=[P[p] for p in high]+[Y[x] for x in sorted(X)]
    for j in range(len(high)+len(X)):
        mean=sum(v[j] for v in vals.values())/m
        exact=F(0)
        for p,S,w in rows:
            k=len(S)
            if j<len(high):
                if p!=high[j]:continue
                factor=w
            else:
                if j-len(high)+1 not in S:continue
                k-=1
                factor=w/r0
            exact+=factor*prod(1-F(k,q) for q in low)/V**k
        need(mean==exact,"media",j)
    for j,q in enumerate(low):
        bound=2*((n+q-1)//q)*max(w for p,S,w in rows)*V**(-R)/r0
        for a,b in combinations(vals,2):
            if a[1-j]==b[1-j]:
                need(len(avoid[a]^avoid[b])<=2*((n+q-1)//q),"posiciones afectadas")
                need(all(abs(x-y)<=bound for x,y in zip(vals[a],vals[b])),"oscilación")
    print("CONTROL_OK",len(rows),m,len(vals[(0,0)]),V,r0,r)

if __name__=="__main__":
    control()

