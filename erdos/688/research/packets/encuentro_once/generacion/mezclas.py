"""Producir una mezcla que impide obtener pesos para un prefijo concreto."""
from math import isqrt
from highspy import Highs,HighsModelStatus
from time import monotonic
from scipy.sparse import coo_array
from pathlib import Path
import numpy as np
import sys,json

def primes(a,b):
    return [p for p in range(a,b+1) if all(p%d for d in range(2,isqrt(p)+1))]

def optimize(q,n,center,k):
    t0=monotonic()
    PP=primes(q,k)
    P=primes(k+1,n)
    U=[x for x in range(1,n+1) if all((x-center)%p for p in PP)]
    m=len(U)
    rows=[];cols=[];coeff=[];indices=[]
    for i,p in enumerate(P):
        B=[[]for _ in range(p)]
        for j,x in enumerate(U):B[x%p].append(j)
        for a,b in enumerate(B):
            if len(b)<2:continue
            rows.extend([m+i]+b);cols.extend([len(indices)]*(len(b)+1))
            coeff.extend([1]+[-1]*len(b));indices.append((p,a))
    h=len(indices)
    rows.extend(range(m));cols.extend(range(h,h+m));coeff.extend([-1]*m)
    A=coo_array((np.array(coeff,dtype=float),(np.array(rows,dtype='int32'),np.array(cols,dtype='int32'))),(m+len(P),h+m)).tocsc()
    obj=np.ones(h+m)
    b=np.concatenate([-np.ones(m),np.ones(len(P))])
    model=Highs()
    for key,val in (('output_flag',False),('threads',1),('solver','ipm'),('run_crossover','off'),('presolve','off'),('ipm_optimality_tolerance',1.e-9)):
        model.setOptionValue(key,val)
    model.addRows(len(b),np.full(len(b),-np.inf),b,0,[],[],[])
    model.addCols(len(obj),obj,np.zeros(len(obj)),np.full(len(obj),np.inf),len(A.data),A.indptr,A.indices,A.data)
    model.run()
    if model.getModelStatus()!=HighsModelStatus.kOptimal:
        print(model.getModelStatus(),flush=True)
    z=model.getSolution()
    print(q,n,center,k,len(U),len(P),len(indices),len(P)-model.getObjectiveValue(),round(monotonic()-t0,2),flush=True)
    if model.getObjectiveValue()>len(P):
        for d in (128,512,2048,8192,32768,131072,2**21,2**24,10**9):
            w=[0]*n
            for x,a in zip(U,z.row_dual):
                w[x-1]=round(d*min(1,max(0,-a)))
            c=[]
            for p in P:
                r=[0]*p
                for i,x in enumerate(w):r[i%p]+=x
                c.append(max(r))
            g=sum(w)-sum(c)
            if g>0:
                print("precio",d,g,flush=True)
                name=Path(f"precio_{q}_{n}_{center}_{k}.json")
                name.write_text(json.dumps([q,n,center,k,d,w,c],separators=(',',':'))+"\n")
                return
        raise RuntimeError("margen insuficiente")
    v0=z.col_value
    for d in (1000,10000,100000,1000000,10000000,100000000):
        T=[]
        for j,(p,t) in enumerate(indices):
            r=int(v0[j]*d)
            if r:T.append([p,t,r])
        L={p:d for p in P}
        W={x:d for x in U}
        for p,a,f in T:
            L[p]-=f
            for x in range(a or p,n+1,p):
                if x in W: W[x]-=f
        v=sum(max(0,x) for x in W.values())
        if v>sum(L.values()) or min(L.values())<0:continue
        print("solución",len(T),d,sum(L.values()),v,min(L.values()),sum(L.values())-v,flush=True)
        path=Path(f"mezcla_{q}_{n}_{center}_{k}.json")
        path.write_text(json.dumps([q,n,center,k,d,T],separators=(',',':'))+"\n")
        return
if __name__=="__main__":
    for item in sys.argv[1:]:
        optimize(*map(int,item.split(',')))
