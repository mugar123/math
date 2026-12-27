"""C-23. Controles de signo, soporte, productos y asignación de las posiciones."""
from itertools import product,combinations
from fractions import Fraction as F
from math import comb,isqrt,prod
import sys

def need(ok,*parts):
    if not ok:
        print("VIOLATION:",*parts)
        raise SystemExit(10)

def prime(x):
    return x>=2 and all(x%k for k in range(2,isqrt(x)+1))

def signed(bad):
    records=0
    orders=(1 if bad else 2,4,6)
    for ns in product(range(10),repeat=3):
        part=[sum((-1)**i*comb(v,i) for i in range(ll+1)) for v,ll in zip(ns,orders)]
        errs=[comb(v,ll+1) for v,ll in zip(ns,orders)]
        zero=[int(v==0) for v in ns]
        U=prod(part)
        I=prod(zero)
        for actual,Y in ((0,-2),(0,0),(1,-1),(1,0),(1,1)):
            need(Y<=actual and actual*I>=Y*U-actual*(U-I),"comparación con signo",orders,ns,Y,U)
            records+=1
        tail=sum(prod(errs[j] if j in s else zero[j] for j in range(3))
                 for k in (1,2,3) for s in combinations(range(3),k))
        need(0<=U-I<=tail,"cota del coste",ns,orders)
        for v,ll,w in zip(ns,orders,part):
            need(w==(comb(v-1,ll) if v else 1),"Pascal",v,ll,w)
    return records

def support(bad):
    theta=F(21,40)
    for eta in [F(1,1000000),F(1,5),F(9,20)]:
        need((1-theta)*eta/2+theta*(1/theta-eta)<1,"altura",eta)
    for m in range(2,120,2):
        ll=sum(F(m+2*j,2**j) for j in range(32))
        rr=sum(F(m+2*j+1,2**j) for j in range(32))
        need(ll<2*m+4 and rr<2*m+6,"soporte",m)
        need((2*m+22)<(4*m+(0 if bad else 40)),"error de redondeos",m)
    for q in (2,3,5,7,11,101):
        h=1 if q==2 else 2
        need(3*h<=2*q,"fracción local",q)
        if q>2:
            need(1-F(1,q-1)==(1-F(1,q))*(1-F(1,(q-1)**2)),"corrección local",q)
    bands=((3,5,7,11),(13,17,19),(23,29))
    # Enumerar módulos de un ejemplo con órdenes reducidos 2, 0, 0.
    seen=set()
    for spec in product((0,1),repeat=3):
        if not any(spec):
            continue
        pools=[list(combinations(b,ll+1)) if flag else [()] for flag,b,ll in zip(spec,bands,(2,0,0))]
        for sets in product(*pools):
            d=prod(prod(t) for t in sets)
            need(d not in seen and tuple(int(any(d%p==0 for p in b)) for b in bands)==spec,"soporte de J",d)
            seen.add(d)
    return len(seen)

def local(which):
    primes=(2,3,5,7,11,13,17)
    odd=primes[1:]
    V=lambda ps:prod((1-F(1,p) for p in ps),start=F(1))
    count=0
    for flags in product(range(3),repeat=len(odd)):
        D={p for p,f in zip(odd,flags) if f==1}
        S={p for p,f in zip(odd,flags) if f==2}
        G=set(odd)-D
        if which=="--sin-movidos":
            G-=S
        need(V(S)/V(G)==V(D|S)/V(odd),"producto",D,S)
        for d in [1,3,5*11,3*7*13]:
            T={p for p in S if d%p}
            lhs=prod(1-F(1+(p in T),p) for p in primes if d%p)
            rhs=V(primes)/V({p for p in primes if d%p==0})*prod(1-F(1,p-1) for p in T)
            need(lhs==rhs,"producto de clases",d,T)
        count+=1
    return count

def sample(which):
    n,K,Z=64,11,13
    ps=[p for p in range(2,n+1) if prime(p)]
    lows=[p for p in ps if p<=Z]
    count=total=repeat=0
    for a in (n*K,n*K+39):
        for side in (-1,1):
            b=-a if side==1 else a+n+1
            locate=lambda d:b+side*d
            need({locate(d) for d in range(a+1,a+n+1)}==set(range(1,n+1)),"extremos")
            for flags in product(range(3),repeat=len(lows)):
                r={p:(p-1 if f==2 else 0) for p,f in zip(lows,flags) if f}
                e=2 if r.get(2)==1 else 1
                if which=="--paridad":
                    e=1
                made=set()
                for k in range(1,K+1):
                    if k%e or (k//e)%2==0 or any(k%p==0 and r.get(p)==0 for p in lows if p!=2):
                        continue
                    forb={p:c*pow(k,-1,p)%p for p,c in r.items() if p>2 and c!=0 and k%p}
                    for ell in range(a//k+1,(a+n)//k+1):
                        if not prime(ell) or any(ell%p==c for p,c in forb.items()):
                            continue
                        x=locate(k*ell)
                        need(1<=x<=n and ell>n and x not in made,"unicidad",k,ell,x)
                        need(all((x-b-side*c)%p for p,c in r.items()),"clase baja",k,ell,r)
                        need(all((x-b)%p for p in ps if p>Z),"clase alta",k,ell)
                        made.add(x)
                        repeat+=int(any(k%(p*p)==0 for p in lows))
                count+=1
                total+=len(made)
    need(repeat>0,"faltan potencias repetidas")
    return count,total,repeat

if __name__=="__main__":
    mode=sys.argv[1] if len(sys.argv)>1 else ""
    print("comparaciones",signed(mode=="--self-test"))
    print("módulos",support(mode=="--nivel"))
    print("productos",local(mode))
    print("asignaciones, posiciones y repeticiones",*sample(mode))
    print("CONTROL_OK")

