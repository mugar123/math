"""Cifras equilibradas, selección parcial de la esfera y descarte de acarreos."""
from itertools import product
from collections import defaultdict
import sys


def exigir(cond,*info):
    if not cond:
        print("VIOLATION:",*info)
        raise SystemExit(10)


def clasifica(v,B,k,s):
    for j,d in enumerate(v):
        if abs(d)>b0(B,k):
            return ("cifra",j,d<0,32*k*abs(d)//B)
    r=sum(x*x for x in v)-s
    if r>0:return ("fuera",r.bit_length()-1)
    if r==0:return ("igual",)
    return ("dentro",sum(v)%2)


def a0(B,k):
    return B*(k-1)//(4*k)


def b0(B,k):
    return B*(2*k-1)//(8*k)


def margenes():
    count=0
    for B in range(3,2400,2):
        for k in (5,6,9,20,100):
            a=a0(B,k)
            b=b0(B,k)
            if "--self-test" in sys.argv and B==17:
                b=B//3+1
            exigir(4*a<B and 3*b+a<B and 2*b+2*a<B,"margen",B,k,a,b)
            exigir(32*k*(b+1-a)>B and 32*k*(B//2+a)+B<32*k*B,"cifra grande",B)
            count+=1
    return count


def casos(B,k,t):
    D=lambda v:sum(a*B**j for j,a in enumerate(v))
    U=defaultdict(list)
    a=a0(B,k)
    for v in product(range(-a,a+1),repeat=t):
        U[sum(x*x for x in v)].append(D(v))
    cubo={D(v):v for v in product(range(-(B//2),B//2+1),repeat=t)}
    exigir(len(cubo)==B**t,"inyectividad")
    total=0
    vistas=set()
    for s,en in U.items():
        for subset in (set(en),set(en[::2])):
            grupos=defaultdict(list)
            for x,v in cubo.items():
                if x not in subset:
                    grupos[clasifica(v,B,k,s)].append(x)
            for x,y in product(subset,repeat=2):
                exigir((2*x-y in subset)==(x==y),"ciclo",x,y)
            for grupo,lista in grupos.items():
                vistas.add(grupo[0])
                for x,y in product(lista,repeat=2):
                    if grupo[0]=="dentro":
                        exigir((x+y)%2==0 and (x+y)//2 not in subset,"medio",x,y)
                    else:
                        exigir(2*x-y not in subset,"reflejado",x,y)
                    total+=1
    exigir(vistas=={"dentro","igual","fuera","cifra"},"cobertura",vistas)
    return total


if __name__=="__main__":
    print("márgenes",margenes())
    print("parejas",sum(casos(*d) for d in [(7,6,3),(13,5,2),(17,5,2),(23,11,2)]))
    print("CONTROL_OK")

