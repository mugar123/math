# Adversario voraz finito: elige A entre primos de (n^c, n/50] maximizando la cobertura nueva relativa a n/p.
import random, math, sys
import numpy as np
n=int(sys.argv[1]); c=float(sys.argv[2]); random.seed(1)
sieve=np.ones(n+1,bool); sieve[:2]=False
for i in range(2,int(n**.5)+1):
    if sieve[i]: sieve[i*i::i]=False
P=[p for p in range(int(n**c)+1,n//50+1) if sieve[p]]
a={p:random.randrange(p) for p in P}
alive=np.ones(n+1,bool); alive[0]=False
def cls(p):
    s=a[p] if a[p]>0 else p
    return np.arange(s,n+1,p)
sA=0; chosen=set()
for step in range(len(P)):
    best=None;bv=0
    for p in random.sample(P,min(400,len(P))):
        if p in chosen: continue
        v=alive[cls(p)].sum()*p/n
        if v>bv: bv,best=v,p
    if best is None: break
    chosen.add(best); sA+=1/best; alive[cls(best)]=False
    if step%max(1,len(P)//8)==0 or sA>0.7:
        print(f"|A|={len(chosen)} sA={sA:.4f} supervivientes/n={alive.sum()/n:.4f} exp(-sA)={math.exp(-sA):.4f}")
    if sA>0.7: break
