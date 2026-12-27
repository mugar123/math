# Comprobación independiente de (5) y (6) con muestra completa (M=n), asignaciones aleatorias.
import random
from fractions import Fraction as F
def primes(a,b): return [p for p in range(max(2,a),b+1) if all(p%k for k in range(2,int(p**.5)+1))]
random.seed(1); bad=0; tests=0
for it in range(300):
    n=random.randint(60,250); lo=primes(3,int(n**.5)); hi=primes(int(n**.5)+1,n//3)
    val={p:random.randrange(p) for p in lo+hi}
    R={p:{x for x in range(1,n+1) if x%p==val[p]} for p in lo+hi}
    allc=set().union(*R.values()); H=set(range(1,n+1))-allc
    w=F(sum(len(r) for r in R.values())-len(allc),n)
    A=set(random.sample(lo,random.randint(1,len(lo))))
    B=[p for p in lo+hi if p not in A]; Z=set().union(*(R[q] for q in B)) if B else set()
    sA=sum(F(1,p) for p in A)
    T={}
    for p in lo:
        W=set(range(1,n+1)).difference(*(R[q] for q in A if q<p))
        pr=sum(F(1,q) for q in A if q<p)
        for d in range(p):
            Rd={x for x in range(1,n+1) if x%p==d}
            t=F(p*len(W&Rd),n)-F(p*len(W&Z&Rd),n)-(sA-pr); T[p,d]=t
            if d!=val[p]:
                tests+=1
                err=sum(F(p,n) for q in A if q>p)
                if t>F(p*len(H&Rd),n)+err: bad+=1; print("viola (5)",n,p,d)
    Fs=[p for p in A if random.random()<.7]; r=sum(F(1,p) for p in Fs)
    lhs=sum(T[p,val[p]]/p for p in Fs)
    rhs=r-w-r*r/2-r*(sA-r)-sum(F(1,2*p*p) for p in Fs)-F(len(Fs),n)
    tests+=1
    if lhs<rhs: bad+=1; print("viola (6)",n)
print("pruebas",tests,"violaciones",bad)
