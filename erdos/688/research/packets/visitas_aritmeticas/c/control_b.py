"""Verificación independiente del estimador y la recolocación de B-380 B."""
import sys

def exigir(condicion, causa):
    if not condicion:
        print("VIOLATION:", causa)
        raise SystemExit(10)

from fractions import Fraction as Z
from math import comb, factorial
from itertools import product

t,u,K=Z(2,7),Z(3,2),2
v=(1-t)/t
n,P,T,S=1300,(5,7),(11,13,17,19,23),(29,31)
centro=137
mp={5:Z(7,12),7:Z(5,12)}
if "--self-test" in sys.argv:
    mp={p:Z(1,2) for p in P}

def G(h,k):
    total=Z(0)
    for j in range(min(K,h)+1):
        alpha=1 if k==0 else -sum(u**l/factorial(l) for l in range(h-j))
        total+=comb(h,j)*t**(-j)*(-v)**(h-j)*alpha
    return total
def esperado(d,k):
    if k==0: return int(d<=K)
    return sum(comb(d,j)*(1-t)**(d-j)*
               sum(comb(d-j-1,l)*(-u)**l/factorial(l) for l in range(d-j))
               for j in range(min(K,d-1)+1))
Gtab={(h,k):G(h,k) for k,h in product(range(2), range(6))}
Et={(h,k):esperado(h,k) for k,h in product(range(2), range(6))}
def grado(x,T):
    return sum((x-centro)%q==0 for q in T)
def trayectoria(p,r,b):
    return [x for x in range(1,n+1) if x%r==b and (x-centro)%p==0]
total=0
for r in S:
    for b in range(r):
        total+=1
        exacta=[Z(0),Z(0)]
        muestreo=[Z(0),Z(0)]
        for p in P:
            sitios=trayectoria(p,r,b)
            for x in sitios:
                for k in range(2):
                    exacta[k]+=Et[grado(x,T),k]
            for z in product(range(2),repeat=len(T)):
                mues=[q for i,q in enumerate(T) if z[i]]
                peso=t**len(mues)*(1-t)**(len(T)-len(mues))*mp[p]*p*sum(Z(1,j) for j in P)
                for k in range(2):
                    muestreo[k]+=peso*sum(Gtab[grado(x,mues),k] for x in sitios)
        exigir(exacta==muestreo,"ley de P para la media por columna")
        if b==centro%r:
            exigir(exacta==[13 if r==29 else 12, Z(-8900625,1075648)],"centro")
exigir(total==60,"número de columnas")


from math import isqrt
n,P,S,d=500000,(101,103),(1009,1013),4
T=[q for q in range(211,1009) if all(q%i for i in range(2,isqrt(q)+1))]
a={p:1 for p in P}
a.update({q:(1000003//q)%q for q in T})
def clase(n,v):
    return range(a[v] or v,n+1,v)
def tabla():
    D=[0]*(n+1)
    for q in T:
        for x in clase(n,q):
            D[x]+=1
    return D
D=tabla()
V=set()
for r in S:
    w=[0]*r
    for p in P:
        for x in clase(n,p):
            w[x%r]+=D[x]
    b=min(j for j in range(r) if 0<w[j]*r<=sum(w))
    exigir(b==(2 if r==1009 else 0),"elección de columna")
    V.update(x for p in P for x in clase(n,p) if x%r==b)
    a[r]=b
antes={q for q in T if any((x-a[q])%q==0 for x in V)}
exigir((len(T),len(V),len(antes))==(122,20,4),"elección de sitios")
restan=set(T)
for x in sorted(V):
    elegidos=sorted(q for q in restan if all((x-y)%q for y in V if y!=x))[:d]
    exigir(len(elegidos)==d,"primos libres")
    for q in elegidos:
        a[q]=x%q
        restan.remove(q)
for q in sorted(restan & antes):
    a[q]=min(set(range(q))-{x%q for x in V})
actual=tabla()
exigir(len(restan & antes)==1,"primo sobrante")
exigir(all(actual[x]==d for x in V),"grado tras la recolocación")
print("CONTROL_OK", "columnas",total,"sitios",len(V),"grado",d)
