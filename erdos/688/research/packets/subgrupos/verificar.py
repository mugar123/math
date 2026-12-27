"""Control exacto de la selección de bases y los ciclos de B-117."""
from itertools import product,combinations
from math import isqrt
import sys

def exigir(test,*why):
    if not test:
        print("VIOLATION:",*why)
        raise SystemExit(10)

def vectores(B,k,U):
    cod=[sum(x*B**j for j,x in enumerate(v)) for v in U]
    return cod

def cubos():
    total=0
    for B,k in ((5,4),(7,3),(21,2),(41,2)):
        balanced=list(product(range(-(B//2),B//2+1),repeat=k))
        t=B**k//2
        exigir(sorted(vectores(B,k,balanced))==list(range(-t,t+1)),"cifras")
        small=max(1,B//20)
        U=list(product(range(-small,small+1),repeat=k))
        D=vectores(B,k,U)
        byD=dict(zip(D,U))
        norm=lambda v:sum(i*i for i in v)
        for i,v in enumerate(U):
            for j,w in enumerate(U):
                u=byD.get(2*D[i]-D[j])
                if u is not None and norm(u)==norm(v)==norm(w):
                    exigir(i==j and v==u,"esfera")
                total+=1
    return total

def caso(n,A,M,h,H):
    def primo(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
    C=[0,h,h*2,H,H*2]
    base=[A-M,A+M]
    if "--self-test" in sys.argv: base[1]=base[0]
    S={p-c for p in base for c in C}
    g=len(base)
    exigir(len(S)==5*g and all(primo(p) and n*3<=p*5 and p*8<=5*n for p in S),"colores disjuntos")
    exigir({p%M for p in S}=={A%M},"residuo")
    pairs=set()
    U=set()
    for p in base:
        for j,hj in enumerate((h,H),1):
            z=n//10+(j-n//10)%M
            x=z+p-A
            X,Y=(x,x+hj),(x+p-hj,x+p)
            pairs.update((x,y,y-x) for x in X for y in Y)
            U.update(X+Y)
    extra={n//2+i for i in range(g)}
    V=U|extra
    actual={(x,y,y-x) for x,y in combinations(sorted(V),2) if y-x in S}
    exigir(len(V)==9*g and min(V)>0 and max(V)<=n and actual==pairs and len(actual)==8*g,"aristas")
    exigir(all(sum(x in ab[:2] for ab in actual)==2 for x in U),"incidencia")
    libres=sum(2-sum(q==p for x,y,q in actual) for p in S)
    exigir(libres==2*g and all(sum(q==p for x,y,q in actual)<=2 for p in S),"masas")
    size=0
    for t in range(1,4*g+1):
        if not any(len({p for x,y,p in E})==t and len({u for x,y,p in E for u in (x,y)})==2*t
                   for E in combinations(actual,t)):break
        size=t
    exigir(size==3*g,"emparejamiento")
    print("n",n,"cardinal",len(V),"primos",len(S),"entero",len(S)+size,"fraccionario",len(V))

if __name__=="__main__":
    print("comparaciones de cifras",cubos())
    caso(1700000,1059041,120,10560,15960)
    caso(2600000,1624519,210,9030,30450)
    caso(3150000,1968403,210,28560,38640)
    print("CONTROL_OK")
