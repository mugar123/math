"""C-28. Presupuestos racionales y comparación mediante la compleción aleatoria."""
from fractions import Fraction as F
from itertools import product,combinations
from math import comb,prod,isqrt
import sys
def need(test,*parts):
    if not test:
        print("VIOLATION:",*parts)
        raise SystemExit(10)

def levels(bad):
    total=0
    for A in [F(101,100),F(6,5),F(3,2),F(8,5),F(5,3),F(17,10),F(171,100)]:
        c,b=(F(1,2),F(2,5)) if A<F(5,3) else (F(9,20),F(5,12))
        target=1-(1-c)*A
        for frac in [F(3,5),F(9,10),F(99,100)]:
            s=target*frac/2
            H=(2*s+target)/2; H0=(2*s+H)/2
            d=min((b-1+1/A)/3,(target-H)/7)
            xi=min(s,d/2)*F(3,4)
            if bad:xi=d*2
            need(2*s<H0<H<target and d>0 and 0<xi<s,"presupuesto de criba")
            need(H+A/2<1-xi,"potencias")
            # Las condiciones restantes son afines o monótonas en el extremo B.
            for B in (F(1),A):
                delta=1-1/B+d
                theta=c-delta-d
                need(0<delta<b and 0<theta<c-delta,"nivel",delta,theta)
                need((B-d)*theta>H,"módulo",A,s,B,theta)
                need(B*(1-delta)<1-xi,"intervalo",A,B,xi)
            total+=1
    return total

def bands(bad):
    count=0
    for ns in product(range(9),repeat=3):
        orders=(2,4,6)
        U=[sum((-1)**i*comb(v,i) for i in range(ll+1)) for v,ll in zip(ns,orders)]
        I=int(not any(ns))
        cost=sum(comb(v,ll+1)*prod(U[i] for i in range(3) if i!=j) for j,(v,ll) in enumerate(zip(ns,orders)))
        if bad:cost=0
        need(0<=prod(U)-I<=cost,"coste por bandas",ns)
        for large in [0,1]:
            for lower in (-3,-1,0,large):
                need(prod(U)*lower-cost<=I*large,"combinación",ns,large,lower)
                count+=1
    return count

def completions(bad):
    primes=(3,5,7)
    candidates=[l for l in range(121,499) if all(l%p for p in range(2,isqrt(l)+1))]
    total=0
    for mask in product((False,True),repeat=3):
        gone=[p for p,b in zip(primes,mask) if not b]
        keep=[p for p,b in zip(primes,mask) if b]
        for given in product(*(range(1,p) for p in keep)):
            A=[l for l in candidates if all(l%p!=a for p,a in zip(keep,given))]
            counts=[sum(all(l%p!=a for p,a in zip(gone,res)) for l in A)
                    for res in product(*(range(1,p) for p in gone))]
            rate=prod(1-F(1,(p if bad else p-1)) for p in gone)
            need(sum(counts)==len(counts)*len(A)*rate,"probabilidad de compleción",mask,given)
            need(rate<=prod(1-F(1,p) for p in gone),"cota del producto",mask)
            total+=1
    return total

def ownership():
    # Cada monomio del error en una banda identifica la banda y los factores exteriores.
    bands=((3,5,7),(11,13,17,19),(23,29,31))
    orders=(0,2,2)
    seen=set()
    for j in range(len(bands)):
        pieces=[]
        for i,(b,ll) in enumerate(zip(bands,orders)):
            sizes=[ll+1] if i==j else range(ll+1)
            pieces.append([c for w in sizes for c in combinations(b,w)])
        for example in product(*pieces):
            d=prod(prod(t) for t in example)
            need(d not in seen and [i for i,b in enumerate(bands) if sum(d%p==0 for p in b)>orders[i]]==[j],"incidencia",j,d)
            seen.add(d)
    return len(seen)

if __name__=="__main__":
    what=sys.argv[1] if len(sys.argv)>1 else ""
    print("niveles",levels(what=="--self-test"))
    print("bandas",bands(what=="--sin-coste"))
    print("compleciones",completions(what=="--probabilidad"))
    print("módulos",ownership())
    print("CONTROL_OK")

