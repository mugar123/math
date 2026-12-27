"""B-139. Traslación, pesos de las diferencias y coste de una reparación."""
from itertools import product, combinations
from fractions import Fraction as F
from collections import Counter
import sys
from math import gcd,prod,isqrt


def exigir(c,*exp):
    if not c:
        print("VIOLATION:",*exp)
        raise SystemExit(10)


def logdoble(x):
    r=(x-1)/(x+1)
    exigir(0<=r<=F(1,3),"dominio")
    a=sum(2*r**j/j for j in range(1,33,2))
    return a,a+2*r**33/(33*(1-r*r))


def logreal(x):
    k=0
    while x<1:
        x*=2
        k+=1
    a,b=logdoble(x)
    u,v=logdoble(F(2))
    return a-k*v,b-k*u


def certificado():
    a,b=logdoble(F(4,3))
    def p(l):
        return F(2,3)*(1-l+l*l/2-l**3/6)
    x,y=p(b),p(a)
    exigir(F(49982018,10**8)<x<y<F(49982019,10**8),'s')
    menor=1/y-1+logreal(y)[0]
    mayor=1/x-1+logreal(x)[1]
    exigir(F(30721264,10**8)<menor<mayor<F(30721266,10**8),'phi')
    exigir(menor-(1-logdoble(F(2))[0])>F(35982,10**8),'ganancia')
    exigir(sum((1-y)**(k+1)/(k*(k+1)) for k in range(1,19))>y*F(307212,10**6),'reserva finita')
    print("0.49982018<s<0.49982019 0.30721264<Phi(s)<0.30721266 K=18")


def primo(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def prueba(negativa):
    n=72
    N=12*n
    banda=(5,7,11)
    I=range(3*N+1,6*N+1)
    T=[t for t in range(1,N//n+1) if gcd(t,prod(banda))==1]
    Q=[q for q in range(n//4+1,n//2+1) if primo(q)]
    datos={q:(q*5//7+1, 1 if q%4==1 else -1) for q in Q}
    f=[int(all(z%p for p in banda)) for z in range(9*N+1)]
    prefix=[0]
    for x in f:
        prefix.append(prefix[-1]+x)
    def suma(s):
        return prefix[I.stop+s]-prefix[I.start+s]
    filas=0
    for t in T:
        for z in I[::127]:
            clases={p:-z*pow(t,-1,p)%p for p in banda}
            if negativa:
                clases[5]=(clases[5]+1)%5
            for x in range(1,n+1):
                exigir(all((x-a)%p for p,a in clases.items())==bool(f[z+t*x]),'clase',z,t,x)
    for k in (2,3):
        qk=[q for q in Q if n//q==k]
        # El intervalo de la traslación se puede mover en t*x_q.
        frecuencias=Counter()
        for q,t in product(qk,T):
            x,e=datos[q]
            exigir(abs(suma(t*x)-suma(0))<=t*x,'borde',q,t)
            frecuencias[t*q]+=e
        peso=Counter()
        for d in range(1,N+1):
            peso[d]=sum(datos[q][1] for q in qk if d%q==0 and d//q in T)
            c=sum(d%q==0 for q in qk)
            exigir((n//(k+1)+1)**c<=max(1,d),'multiplicidad')
        exigir(all(peso[d]==frecuencias[d] for d in range(1,N+1)),'peso')
        total=libres=0
        for q,t in product(qk,T):
            x,e=datos[q]
            d=q*t
            patron=[0]*(1<<(k+1))
            texto=[0]*(1<<(k+1))
            for z in I:
                patron[sum(f[z+j*d]<<j for j in range(k+1))]+=1
                texto[sum(f[z+t*x+j*d]<<j for j in range(k+1))]+=1
            total+=e*patron[0]
            libres+=texto[0]
            filas+=len(I)
            inc=0
            for J in range(1<<(k+1)):
                filtrado=sum(a for mask,a in enumerate(texto) if mask&J==J)
                crudo=sum(a for mask,a in enumerate(patron) if mask&J==J)
                exigir(abs(filtrado-crudo)<=t*x,'traslado de tupla',d,J)
                inc+=(-1)**J.bit_count()*filtrado
            exigir(inc==texto[0],'inclusión y exclusión')
        reconstruido=sum(w*sum(all(not f[z+j*d] for j in range(k+1)) for z in I)
                        for d,w in frecuencias.items())
        exigir(total==reconstruido,'suma por diferencias')
        print('k',k,'primos',len(qk),'libres',libres,'suma con signos',total)
    print('filas',filas,'multiplicadores',len(T))


if __name__=="__main__":
    if sys.argv[1:] not in ([],["--self-test"]):
        raise SystemExit(2)
    prueba(bool(sys.argv[1:]))
    certificado()
    print("CONTROL_OK")
