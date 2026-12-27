"""Control exacto de la transferencia de emparejamientos aditivos a ciclos."""
import sys
from itertools import product, permutations, combinations
from math import isqrt, comb
from fractions import Fraction


def exigir(ok,*why):
    if not ok:
        print("VIOLATION:",*why)
        raise SystemExit(10)


def es_primo(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def inducido(U,V,W):
    return all((a+b==c)==(i==j==k) for i,a in enumerate(U)
               for j,b in enumerate(V) for k,c in enumerate(W))


def familias():
    cnt=0
    for U in combinations(range(1,9),3):
        for V in permutations(range(1,9),3):
            W=[a+b for a,b in zip(U,V)]
            if max(W)>8 or not inducido(U,V,W):
                continue
            for d in (1,2,3,4):
                cab={(a-1)//d for a in U}
                for A,B in product(cab,range((8+d-1)//d)):
                    ix=[i for i in range(3) if (U[i]-1)//d==A and (V[i]-1)//d==B]
                    if not ix:
                        continue
                    u=[U[i]-A*d for i in ix]
                    v=[V[i]-B*d for i in ix]
                    w=[W[i]-(A+B)*d for i in ix]
                    exigir(inducido(u,v,w) and min(w)>=2 and max(w)<=2*d,"caja",U,V,d)
                    cnt+=1
    return cnt


def optimo(E):
    best=0
    for b in range(1,5):
        for T in combinations(E,b):
            if len({c for x,y,c in T})==b and len({v for x,y,c in T for v in (x,y)})==2*b:
                best=b
                break
    return best


def ejemplo():
    n=6000000
    pasos=(12180,54180)
    A=3736421
    U=(7,14,42,47)
    V=(2,188,302,618)
    W=tuple(a+b for a,b in zip(U,V))
    exigir(inducido(U,V,W) and max(U+V+W)<=n//2000,"triple")
    C={0,-pasos[0],-2*pasos[0],-pasos[1],-2*pasos[1]}
    P={A+v+c for v,c in product(V,C)}
    exigir(len(P)==20 and all(es_primo(p) and n*3<=p*5 and 8*p<=5*n for p in P),"primos")
    exigir(all(n*622<=1000*(A+v)<=n*623 for v in V),"caja de bases")
    exigir(n*2<=1000*pasos[0]<=n*3 and n*9<=1000*pasos[1]<=n*10,"caja de pasos")
    if "--self-test" in sys.argv:
        W=(W[0]+1,)+W[1:]
    extra={n//2+i for i in range(4)}
    todos=set()
    E=set()
    for u,v,w in zip(U,V,W):
        Ei=set()
        for j,h in enumerate(pasos,1):
            z=j*n//10
            X=(z+u,z+u+h)
            Y=(z+A+w-h,z+A+w)
            todos.update(X+Y)
            for x,y in product(X,Y):
                Ei.add((x,y,y-x))
        exigir(all(p in P for x,y,p in Ei),"la diagonal no tiene el primo indicado",w)
        exigir(len(Ei)==8 and optimo(Ei)==3,"optimo por ciclo doble")
        E.update(Ei)
    H=todos|extra
    real={(x,y,y-x) for x,y in combinations(sorted(H),2) if y-x in P}
    exigir(len(H)==36 and real==E and len(E)==32,"cruce",real-E)
    exigir(all(sum(v==x or v==y for x,y,c in E)==2 for v in todos),"vertices")
    usados={p:sum(q==p for x,y,q in E) for p in P}
    exigir(max(usados.values())<=2 and sum(2-v for v in usados.values())==8,"fracciones")
    print("ejemplo",n,"primos",len(P),"posiciones",len(H),"aristas",len(E),"entero",32,"fraccionario",36)


def locales():
    for l in (2,3,5,7,11,13,17,19,23,29,31):
        a=sum(all((p+c)%l!=0 for c in (0,-x,-2*x,-y,-2*y))
              for p,x,y in product(range(l),repeat=3))
        beta=Fraction(a*l**2,(l-1)**5)
        exigir(beta>0 and (l==2 or abs(beta-1)*l*l<=20),"factor local",l,beta)


if __name__=="__main__":
    ejemplo()
    locales()
    print("CONTROL_OK cajas de listas",familias())

