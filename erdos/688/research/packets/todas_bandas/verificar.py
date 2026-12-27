"""B-220. Recuento de clases, centros y particiones en testigos."""
from fractions import Fraction as F
from math import isqrt
import sys

def need(ok,*args):
    if not ok:
        print("VIOLATION:",*args)
        raise SystemExit(10)

def primes(n):
    return [p for p in range(2,n+1)
            if not any(p%d==0 for d in range(2,isqrt(p)+1))]

def constants():
    # log 2 by 2 atanh(1/3), H_8192 by exact rationals
    lower=sum(F(2,i*3**i) for i in range(1,29,2))
    upper=lower+F(2,29*3**29)*F(9,8)
    need(F(69314,100000)<lower<upper<F(69315,100000),"log")
    N=8192
    H=sum(F(1,j) for j in range(1,N+1))
    need(H-13*upper-F(1,2*N)>F(5772,10000),"Euler inferior")
    need(H-13*lower<F(5773,10000),"Euler superior")

def test(n,P,a,Z):
    points={}
    found=set()
    excess=0
    common=0
    low=set()
    high=set()
    for p,r in zip(P,a):
        fibre=set(range(r or p,n+1,p))
        points[p]=fibre
        common+=len(found&fibre)
        found.update(fibre)
        excess+=int(0<r<=n%p)
        (high if p*p>n else low).update(fibre)
    holes=n-len(found)
    budget=n-sum(n//p for p in P)
    need(common-holes==excess-budget,"capacidad",n,P,a)
    m=sum(F(1,p) for p in P)
    phase=excess-sum(F(n%p,p) for p in P)
    need(common-holes==n*(m-1)+phase,"racional",n)
    wt=sum(len(points[p]) for p in P if p*p>n)-len(high)
    wa=sum(len(points[p]) for p in P if p*p<=n)-len(low)
    need(wt+wa+len(high&low)==common,"intersección")
    fee=sum(len(points[p]&low) for p in P if p*p>n)
    need(fee+wa<=common,"coste")
    for order in P,list(reversed(P)):
        seen=set()
        complete=deficit=outside=0
        for p in order:
            k=len(points[p]-seen)
            q=n//p
            deficit+=max(0,q-k)
            need(k<=q+1,"capacidad de testigo")
            if k==q+1:
                complete+=1
                outside+=int(p*p>n and not points[p]&Z)
            seen.update(points[p])
        need(complete==budget-holes+deficit,"reparto")
        need(outside>=budget-holes-len(Z)-sum(p*p<=n for p in P),"centros")
    return common,holes

def main():
    altered="--self-test" in sys.argv
    cells=cases=0
    for n in list(range(2,94))+[127,210,256,511,997,4096,10000]:
        P=primes(n)
        if n<300:
            for p in P:
                q,r=divmod(n,p)
                for a in range(p):
                    k=sum(i%p==a for i in range(1,n+1))
                    pred=q+int(0<a<r if altered else 0<a<=r)
                    need(k==pred,"cierre de clase larga",n,p,a,k,pred)
                    cells+=1
        Z={1,n,(n+1)//2}
        for cut in {1,isqrt(n),n//2}:
            S=[p for p in P if p>cut]
            for a in ([0]*len(S),[1]*len(S),[n%p for p in S],
                      [(n%p+1)%p for p in S],
                      [(n*n+17*i+31*p)%p for i,p in enumerate(S)],
                      [(1,n,(n+1)//2,0)[i%4]%p for i,p in enumerate(S)]):
                w,h=test(n,S,a,Z)
                if cut>=isqrt(n) and not any(a):
                    need(w==0,"cero",n,cut)
                cases+=1
    constants()
    print("CONTROL_OK",cells,"clases",cases,"asignaciones",2*cases,"repartos")

if __name__=="__main__":
    main()
