"""B-145. Cubos enteros y cíclicos, convoluciones y las dos desigualdades finitas."""
from collections import Counter
from itertools import product
from math import factorial, prod
import sys


def exigir(c,*msg):
    if not c:
        print("VIOLATION:",*msg)
        raise SystemExit(10)


def conv(a,b,m):
    r=Counter()
    for x,s in a.items():
        for y,t in b.items():
            r[(x+y)%m]+=s*t
    return r


def diferencia(a,m):
    return conv(a,{(-x)%m:t for x,t in a.items()},m)


def potencia(a,j,m):
    b=Counter({0:1})
    for _ in range(j):
        b=conv(b,a,m)
    return b


def mezcla(m,T,R,D,sabotaje):
    lista=[]
    total=Counter()
    for t in range(1,T+1):
        a=Counter((D*t*h)%m for h in range(-R,R+1))
        lista.append(a)
        total.update(diferencia(a,m))
    ncasos=0
    for j in (1,2,4):
        izq=0
        for indices in product(range(T),repeat=j):
            mu=Counter({0:1})
            for i in indices:
                mu=conv(mu,lista[i],m)
            if sabotaje and j==2:
                mu=Counter(set(mu))
            izq+=sum(x*x for x in mu.values())
            ncasos+=1
        der=potencia(total,j,m)[0]
        exigir(izq==der,"colisión de sumas",m,T,R,D,j,izq,der)
    return ncasos


def vertices(x,h):
    v=[x]
    for y in h:
        v.extend([z+y for z in v])
    return v


def cubo(v,m,d,u):
    return sum(prod(u[i] for i in h)*sum(prod(v[z%m] for z in vertices(x,h))
        for x in range(m)) for h in product(u,repeat=d))


def cubo_z(w,d):
    n=len(w)
    return sum(prod(w[z] if 0<=z<n else 0 for z in vertices(x,h))
        for x in range(n) for h in product(range(1-n,n),repeat=d))


def probar_cubos():
    total=0
    for m in [5,7]:
        for v in product((-1,1),repeat=m):
            for t in (1,2):
                pts=[h*t %m for h in (-1,0,1)]
                dif=diferencia(Counter(pts),m)
                directo=sum(sum(v[x]*v[(x+a-b)%m]*v[(x+c-d)%m]*v[(x+a-b+c-d)%m]
                    for x in range(m)) for a,b,c,d in product(pts,repeat=4))
                medido=cubo(v,m,2,dif)
                exigir(medido==directo and medido>=0,"cubo local",m,v,t)
                global_=cubo(v,m,2,Counter(range(m)))
                exigir(medido<=dif[0]**2*global_,"dominio global",m,v,t)
                total+=1
    return total


def dos_cauchy():
    total1=total2=0
    for m,n in ((5,2),(7,3),(11,4)):
        for k in (1,2):
            d=k+1
            r=2**d
            D=factorial(k)
            L=(1+2*D*k)*n+1
            pesos=[(w,cubo_z(w,d)) for w in product((-1,0,1),repeat=n)]
            for t in (1,2,3):
                pts=Counter(h*D*t %m for h in range(-n,n+1))
                u=diferencia(pts,m)
                for i in (0,1,2):
                    B=[[((x*x+ell*x+i+ell+2*x)%5)%3-1 for x in range(m)]
                           for ell in range(d)]
                    A=[sum(prod(B[ell][(x+ell*t*q)%m] for ell in range(d))
                       for x in range(m)) for q in range(1,n+1)]
                    for w,Z in pesos:
                        lhs=sum(a*b for a,b in zip(w,A))**r
                        rhs=m**r*(2*n+1)**(r-d-1)*Z
                        exigir(lhs<=rhs,"Cauchy en q",m,n,d,t,i,w,lhs,rhs)
                        total1+=1
                    for j in range(d):
                        V=cubo(B[j],m,d,u)
                        lhs=sum(abs(a) for a in A)**r*m*(2*n+1)**(2*d)
                        rhs=(m*L)**r*V
                        exigir(lhs<=rhs,"Cauchy local",m,n,d,t,i,j,lhs,rhs)
                        total2+=1
    return total1,total2


if __name__=="__main__":
    if sys.argv[1:] not in ([],["--self-test"]):
        raise SystemExit(2)
    s=sum(mezcla(m,T,R,D,bool(sys.argv[1:]))
          for m,T,R,D in ((11,3,2,2),(13,4,1,1),(29,5,4,6)))
    print("mezclas",s,"cubos",probar_cubos())
    a,b=dos_cauchy()
    print("desigualdades finitas en q",a,"locales",b)
    print("CONTROL_OK")

