"""Controles finitos independientes de la transferencia de coberturas."""
from fractions import Fraction as F
from itertools import product,combinations
from math import isqrt,prod
import sys
def exigir(test,*why):
    if not test:
        print("VIOLATION:",*why)
        raise SystemExit(10)

def p_hasta(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]

def clase(n,p,a):
    return sum(1<<(x-1) for x in range(1,n+1) if x%p==a)

def listas(n,P):
    return list(product(*[[clase(n,p,a) for a in range(p)] for p in P]))
def union(rows):
    v=0
    for A in rows:v|=A
    return v
def control(n,P):
    V=tuple(map(union,listas(n,P)))
    s=prod(F(p-1,p) for p in P)
    E=sum((F(1,p*p) for p in P),F(0))
    if "--self-test" in sys.argv:E=0
    for U in range(1<<n):
        prob=F(sum(U&W==U for W in V),len(V))
        exigir(prob>=(1-s)**U.bit_count()-E,"sustitución",n,P,U,prob)
        exigir(sum((U&~W).bit_count() for W in V)==len(V)*s*U.bit_count(),"huecos")
    return 1<<n

def reparar(n,z,y):
    low=[p for p in p_hasta(n) if z<p<=y]
    old=[p for p in p_hasta(n) if y<p]
    todos=(1<<n)-1
    V=list(map(union,listas(n,low)))
    s=prod(F(p-1,p) for p in low)
    E=sum((F(1,p*p) for p in low),F(0))
    count=0
    for A in listas(n,old):
        for orden in (tuple(range(len(old))),tuple(reversed(range(len(old))))):
            sets=[0]*len(A)
            H=todos
            for i in orden:
                sets[i]=A[i]&H
                H&=~sets[i]
            exigir(H.bit_count()+sum(U.bit_count() for U in sets)==n,"partición")
            esperado=s*H.bit_count()-sum(max(0,(1-s)**U.bit_count()-E) for U in sets)
            coste=0
            mejor=n
            for W in V:
                R=[i for i,U in enumerate(sets) if U&~W==0]
                B=list(A)
                for i in R:B[i]=0
                libres=todos&~(union(B)|W)
                exigir(libres==H&~W,"borrado")
                coste+=libres.bit_count()-len(R)
                for i in R:
                    x=(libres&-libres).bit_length()
                    B[i]=clase(n,old[i],x%old[i])
                    libres&=~B[i]
                exigir(libres==todos&~(union(B)|W),"reasignación")
                mejor=min(mejor,libres.bit_count())
            exigir(coste<=esperado*len(V) and mejor<=max(0,esperado),"coste")
            count+=1
    return count

def productos():
    total=0
    for d in range(2,34):
        for i in range(1,d+1):
            t=F(i,d)
            v=sum(t**k/(k*(k-1)) for k in range(2,41))
            alt=t-(1-t)*sum(t**k/k for k in range(1,40))
            exigir(alt-v==t**40/40,"serie",t)
            total+=1
    return total

if __name__=="__main__":
    a=sum(control(9,list(s)) for k in range(1,4) for s in combinations((2,3,5,7),k))
    b=sum(reparar(*args) for args in ((8,1,3),(10,2,5),(11,1,5),(13,2,7),(14,3,7),(16,5,7)))
    c=productos()
    print("CONTROL_OK","listas de puntos",a,"atribuciones",b,"series",c)
