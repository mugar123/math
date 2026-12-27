"""Produce un obstáculo fraccionario para los pesos del prefijo de tres primos."""
from math import isqrt
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.optimize import linprog
import json,sys

def primes(a,b):
    return [p for p in range(a,b+1) if all(p%d for d in range(2,isqrt(p)+1))]

def trial(q,n,k):
    if n%2==0: raise ValueError("centro")
    c=(n+1)//2
    P=primes(q,k)
    R=primes(k+1,n)
    U=[i for i in range(1,c) if all(i%p for p in P)]
    rows=[];cols=[];coeff=[];indices=[];cost=[]
    m=len(U)
    for it,p in enumerate(R):
        B=[[] for _ in range(p//2+1)]
        for j,i in enumerate(U):
            B[min(i%p,(-i)%p)].append(j)
        for t,b in enumerate(B):
            rep=2 if t else 1
            if len(b)*2<=rep: continue
            rows.extend([m+it]+b)
            cols.extend([len(indices)]*(len(b)+1))
            coeff.extend([rep]+[-1]*len(b))
            indices.append((p,t));cost.append(rep)
    h=len(indices)
    rows.extend(range(m));cols.extend(range(h,h+m));coeff.extend([-1]*m)
    A=coo_matrix((np.array(coeff,dtype=float),(rows,cols)),(m+len(R),h+m)).tocsc()
    obj=np.array(cost+[2]*m,dtype=float)
    print("inicio",q,n,m,len(R),h,flush=True)
    z=linprog(obj,A,[-1.]*m+[1.]*len(R),bounds=(0,None),method='highs-ds')
    if not z.success: raise RuntimeError(z.message)
    print("espacio",q,n,len(R)-z.fun,flush=True)
    if z.fun>=len(R):return
    for d in (1000,10000,100000,1000000,10000000):
        T=[]
        for j,(p,t) in enumerate(indices):
            r=int(z.x[j]*d)
            if r:
                T.append([p,(c+t)%p,r])
                if t:T.append([p,(c-t)%p,r])
        L={p:d for p in R}
        W={c+sgn*x:d for x in U for sgn in [-1,1]}
        for p,a,f in T:
            L[p]-=f
            for x in range(a or p,n+1,p):
                if x in W: W[x]-=f
        v=sum(max(0,x) for x in W.values())
        if v>sum(L.values()) or min(L.values())<0:continue
        print("solución",len(T),d,sum(L.values()),v,min(L.values()),sum(L.values())-v,flush=True)
        return [q,n,k,c,d,T]

if __name__=="__main__":
    for spec in sys.argv[1:]:
        t=trial(*map(int,spec.split(',')))
        if t:Path("mezcla_%d_%d.json"%(t[0],t[1])).write_text(json.dumps(t,separators=(',',':'))+"\n")
