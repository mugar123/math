"""Ensayos exactos de predicción por listas, subfamilias y factorización a dos escalas."""
from fractions import Fraction as R
from itertools import product, permutations
from math import factorial, prod
import sys

def need(ok,msg):
    if not ok:
        print("VIOLATION:",msg)
        raise SystemExit(10)

def root_bounds():
    x=R(8,17)
    m=24
    lo=2*sum(x**(2*k+1)/(2*k+1) for k in range(m))
    hi=lo+2*x**(2*m+1)/((2*m+1)*(1-x*x))
    left,right=R(21908193,10**9),R(21908194,10**9)
    def phi(r,d,S):
        return (1+r)*(sum((-r)**k/factorial(k) for k in range(d+1))-R(1,50000))+r-S
    need(phi(left,10,lo)<0<phi(right,9,hi),'raíz de la masa no predicha')
    return left,right

def allsub(A):
    for bits in product([0,1],repeat=len(A)):
        yield [a for a,t in zip(A,bits) if t]

def counts(T,p):
    ct=[0]*p
    for x in T:
        ct[x%p]+=1
    return ct

def rank(T,p,k,sign=1):
    ct=counts(T,p)
    return sorted(range(p),key=lambda j:(sign*ct[j],j))[:k]

def sequential(plant):
    cases=0
    regular=0
    I=set(range(1,34))
    segments=[set(range(a,34,q)) for q,a in [(11,1),(13,2),(17,1),(19,7)]]
    for ps in ((3,5,7),(7,5,3)):
        for chosen in product(*(range(p) for p in ps)):
            def remove(W,p,z):
                return {x for x in W if x%p!=z}
            V=I.copy()
            for p,z in zip(ps,chosen):
                V=remove(V,p,z)
            for pick in allsub(segments):
                Z=set().union(*pick)
                X=V&Z
                W=I.copy()
                total=0
                for p,z in zip(ps,chosen):
                    W0=(set() if plant else W)&Z
                    seen=counts(W0,p)
                    end=counts(X,p)
                    first=rank(W0,p,2)
                    res=rank(I,p,2,-1)
                    if z not in first and p*seen[z]<len(X)-1:
                        need(all(p*end[r]<len(X)-1 for r in first),
                             f"transferencia de un fallo al conjunto común, p={p}, X={len(X)}, menú={first}")
                        regular+=1
                    if z not in res and p*counts(W,p)[z]>len(I)+1:
                        need(all(p*counts(I,p)[r]>len(I)+1 for r in res),'orden superior')
                    total+=len({x for x in W&Z if x%p==z})
                    W=remove(W,p,z)
                    cases+=1
                need(total==len(Z& (I-V)),'no contar dos veces')
    need(regular>0,'ninguna excepción ensayada')
    return cases,regular

def encoding():
    I=set(range(1,42))
    ps=(3,5,7,11)
    tests=[{x for x in I if x%q in {1,3}} for q in (13,17,19)]
    def menu(p,Z,W):
        return list(dict.fromkeys(rank(I,p,1,-1)+rank(W&Z,p,1)))
    cases=0
    for row in product(*(range(p) for p in ps)):
        sent={}
        for i,Z in enumerate(tests):
            W=I.copy()
            for p,z in zip(ps,row):
                if p in sent:
                    continue
                choices=menu(p,Z,W)
                if z in choices:
                    sent[p]=(i,choices.index(z))
                W={x for x in W if x%p!=z}
        for p,z in zip(ps,row):
            if p not in sent:
                sent[p]=(len(tests),z)
        decoded={}
        for p in ps:
            i,j=sent[p]
            if i==len(tests):
                decoded[p]=j
                continue
            W={x for x in I if all(x%q!=v for q,v in decoded.items() if sent[q][0]>=i)}
            decoded[p]=menu(p,tests[i],W)[j]
        need(tuple(decoded.values())==row,'lectura sin clases posteriores')
        cases+=1
    return cases

def averaging():
    seg=[{1,3,5,7},{3,6,9,12},{1,6,11,16},{2,7,12,17}]
    C=set.union(*seg)
    def g(b,d):
        return sum((1-b)**j for j in range(d))
    nums=0
    for p in (7,11,13):
        for r in range(p):
            row={x for x in C if x%p==r}
            designated=[next(j for j,a in enumerate(seg) if x in a) for x in sorted(row)]
            need(len(designated)==len(set(designated)),'designaciones repetidas')
            for b in (R(1,8),R(1,4),R(1,2),R(1)):
                avg=R(0)
                hit=R(0)
                law=[R(0)]*(len(row)+1)
                for sub in allsub(range(len(seg))):
                    z=set().union(*(seg[j] for j in sub))
                    wt=b**len(sub)*(1-b)**(len(seg)-len(sub))
                    avg+=wt*len(row&z)
                    d=sum(j in sub for j in designated)
                    need(d<=len(row&z),'dominación de la designación')
                    hit+=wt*d
                    law[d]+=wt
                n=len(row)
                for j,u in enumerate(law):
                    need(u==R(factorial(n),factorial(j)*factorial(n-j))*b**j*(1-b)**(n-j),
                         'marginal binomial')
                need(hit==b*n and avg==b*sum(g(b,sum(x in s for s in seg)) for x in row),
                     'esperanza por fila')
                nums+=1
    return nums

def cascade():
    ss=[R(1,9),R(1,8),R(1,6),R(1,5)]
    bs=[R(1,13),R(1,7),R(1,3),R(1,2)]
    cases=0
    for D,dates in product(product(range(4),repeat=2),product(range(5),repeat=2)):
        H=sum(d>0 and j==4 for d,j in zip(D,dates))
        for t in range(5):
            err=R(0)
            for j in range(t):
                used=sum(d for d,k in zip(D,dates) if k==j)
                err+=max(0,ss[j]*H-used)
            mult=R(1)
            for j in range(t,4):
                def T(i):
                    return sum(sum((1-bs[j])**k for k in range(d)) for d,u in zip(D,dates) if u>=i)
                err+=mult*max(0,(1+ss[j])*T(j+1)-T(j))
                mult*=1+ss[j]
            need((sum(ss[:t])+prod(1+s for s in ss[t:]))*H<=sum(D)+err,'suma y producto')
            cases+=1
    return cases

if __name__=="__main__":
    if sys.argv[1:] not in ([],["--self-test"]):
        raise SystemExit(2)
    print("pasos y fallos",sequential(bool(sys.argv[1:])))
    print("raíces",root_bounds(),"lecturas",encoding())
    print("CONTROL_OK medias",averaging(),"cadenas",cascade())
