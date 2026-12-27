"""B-134. Comprobaciones finitas de omisión, probabilidades y criba por pesos."""
from fractions import Fraction as F
from itertools import product, combinations
from math import isqrt, prod
import sys


def verificar(condicion, *datos):
    if not condicion:
        print("VIOLATION:",*datos)
        raise SystemExit(10)


def primo(k):
    return k>=2 and all(k%p for p in range(2,isqrt(k)+1))


def lista(negativo):
    n=213
    P=[p for p in range(n//2+1,n+1) if primo(p)]
    H=[17,21,29,63,94,96,97,98,100,104,106,107,108,110,111,112,113,115,117,118,170,196,208,212]
    modulos=[p for p in range(6,n//2+1) if primo(p)]
    clases={}
    for p in modulos:
        restos={x%p for x in H}
        verificar(len(restos)<p,'omisión',p)
        clases[p]=min(set(range(p))-restos)
    if negativo:
        clases[7]=H[0]%7
    H0=[x for x in range(1,n+1) if all(x%p!=a for p,a in clases.items())]
    verificar(set(H)<set(H0),'contenida estrictamente',sorted(set(H)-set(H0)))
    E=[(i,j,j-i) for i,j in combinations(H,2) if j-i in P]
    previstos={(i,j,j-i) for x,h in [(17,12),(21,42)] for i,j in
               product((x,x+h),(x+191-h,x+191))}
    verificar(set(E)==previstos and len(E)==8,'ciclos',E)
    verificar(len(P)==20 and len(H)==len(P)+4,'cardinal')
    for eje in range(3):
        verificar(all(sum(e[eje]==v for e in E)<=2 for v in {e[eje] for e in E}),'medios',eje)
    opt=max(k for k in range(9) for A in combinations(E,k)
            if all(len({e[eje] for e in A})==k for eje in range(3)))
    verificar(opt==3,'entero')
    print('n',n,'corte',5,'residuos omitidos',len(clases),'H0',len(H0),'H',len(H),'F',24,'I',23)


def criba():
    # Criba superior en un intervalo trasladado. Damos dos prohibiciones a 5 y 7.
    P=(2,3,5,7,11)
    R0=43
    D=[frozenset(c) for i in range(len(P)+1) for c in combinations(P,i) if prod(c)<=R0]
    A={p:({0,2} if p in (5,7) else {0}) for p in P}
    def g(d):
        return prod((F(len(A[p]),p) for p in d),start=F(1))
    h={d:prod((F(len(A[p]),p-len(A[p])) for p in d),start=F(1)) for d in D}
    G=sum(h.values())
    w={d:sum(h[k] for k in D if d<=k)*(-1)**len(d)/(G*g(d)) for d in D}
    verificar(w[frozenset()]==1,'normalización')
    for k in D:
        verificar(sum(w[d]*g(d) for d in D if k<=d)==(-1)**len(k)*h[k]/G,'inversión',k)
    total=sum(w[d]*w[e]*g(d|e) for d in D for e in D)
    verificar(total==1/G,'forma cuadrática')
    masa=F(0)
    for x in range(13,13+prod(P)):
        c={p for p in P if x%p in A[p]}
        b=sum(w[d] for d in D if d<=c)**2
        verificar(b>=int(not c),'mayorante',x)
        masa+=b
    verificar(masa==prod(P)/G,'suma',masa)
    print('pesos',len(D),'periodo',prod(P),'media',total)


def varianza():
    P=(7,11,13,17)
    cuentas=[(i,i+7,i+12,i+13) for i in range(1,19)]
    def prob(W):
        return prod(F(p-len({x%p for x in W}),p) for p in P)
    esperada=sum(prob(t) for t in cuentas)
    segundo=sum(prob(t+u) for t,u in product(cuentas,repeat=2))
    indicadores={p:[sum(1<<j for j,t in enumerate(cuentas) if all(x%p!=a for x in t))
                    for a in range(p)] for p in P}
    suma=cuadrados=0
    for a,b,c,d in product(*(indicadores[p] for p in P)):
        z=(a&b&c&d).bit_count()
        suma+=z
        cuadrados+=z*z
    verificar(F(suma,prod(P))==esperada and F(cuadrados,prod(P))==segundo,'segundo momento')
    for t,u in product(cuentas,repeat=2):
        W=sorted(set(t+u))
        base=prod(F(p-1,p) for p in P)**len(W)
        err=sum(abs(F(p-len({x%p for x in W}),p)-F(p-1,p)**len(W)) for p in P)
        verificar(abs(prob(W)-base)<=err,'colisiones')
    print('elecciones',prod(P),'media',esperada,'varianza',segundo-esperada**2)


def main():
    if sys.argv[1:] not in ([],["--self-test"]):
        raise SystemExit(2)
    lista(bool(sys.argv[1:]))
    criba()
    varianza()
    print('CONTROL_OK')


if __name__=="__main__":
    main()
