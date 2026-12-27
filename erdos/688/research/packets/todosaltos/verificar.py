"""Ensayos independientes de las parejas protegidas con todos los primos altos.
Para poder trabajar con n pequeño, se permiten más residuos en el tramo general
y se cotejan directamente todas las incidencias de los diez colores protegidos.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import product,combinations
from math import isqrt
import sys
def exigir(test,*why):
    if not test:
        print("VIOLATION:",*why)
        raise SystemExit(10)

def criba(n):
    s=bytearray(b'\1')*(n+1)
    s[:2]=b'\0\0'
    for i in range(2,isqrt(n)+1):
        if s[i]:s[i*i::i]=b'\0'*((n-i*i)//i+1)
    return s

def tipo(v,B,s):
    for j,d in enumerate(v):
        if abs(d)>B//8:
            return ("cifra",j,d<0,30*abs(d)//B)
    r=sum(d*d for d in v)-s
    if r>0:return ("fuera",r.bit_length()-1)
    if r==0:return ("esfera",)
    return ("dentro",sum(v)%2) # B impar

def cifras():
    k=2
    total=0
    presentes=set()
    for B in (21,41,61):
        D=lambda v:v[0]+B*v[1]
        core=list(product(range(-(B//20),B//20+1),repeat=k))
        for s in sorted({sum(d*d for d in v) for v in core}):
            U={D(v) for v in core if sum(d*d for d in v)==s}
            if s==1:U={1,-1}
            grupos=defaultdict(list)
            for v in product(range(-(B//2),B//2+1),repeat=k):
                if D(v) not in U:grupos[tipo(v,B,s)].append(D(v))
            for key,vals in grupos.items():
                presentes.add(key[0])
                for a,b in product(vals,repeat=2):
                    if key[0]=="dentro":
                        exigir((a+b)%2==0 and (a+b)//2 not in U,"media",a,b)
                    else:
                        exigir(2*a-b not in U,"reflexión",key,a,b)
                    total+=1
    exigir(len(presentes)==4,"estratos",presentes)
    # Prueba exhaustiva de la elección binaria de residuos del argumento asintótico.
    for M in range(3,81):
        for K in range(1,(M-1)//2+1):
            for h in range(1,M):
                b=K if h<=K else 0
                exigir((b+h)%M>K,"residuos",M,K,h)
    return total

def caso(n,pr):
    B,M,a,h1,h2=21,210,1624519,9030,30450
    r=a%M
    centros=sorted([a,a-h1,a-2*h1,a-h2,a-2*h2])
    S={c+e*M for c in centros for e in (-1,1)}
    exigir(len(S)==10 and all(pr[p] for p in S),"primos del núcleo")
    P=[p for p in range(n//2+1,n+1) if pr[p]]
    Q=[q for q in P if q<n and q not in S]
    u,m=int(pr[n]),len(P)
    exigir(len(Q)==m-u-len(S),"partición")
    # Solo se necesita separar de la frontera los primos congruentes con r.
    prohibidos={n-q for q in Q if q%M==r and n-q<n//40}
    corte=next(d for d in range(n//100,n//50) if all(abs(t-d)>2*M for t in prohibidos))
    G=defaultdict(list)
    ult=[]
    otros=[]
    for q in Q:
        if n-q<=corte:ult.append(q)
        elif q%M!=r:otros.append(q)
        else:
            c=min(centros,key=lambda c:abs(c-q))
            if abs(q-c)<=M*(B//2):
                v=(q-c)//M
                G["ventana",c,tipo([v],B,1)].append(q)
            else:
                G["hueco",sum(c<q for c in centros),((q-r)//M)%2].append(q)
    K=3+len(G)
    exigir(2*K<M,"etiquetas",K)
    puntos=set()
    aristas=set()
    masa=defaultdict(int)
    usados=set()
    def pareja(q,x):
        y=x+q
        exigir(1<=x and y<=n and q not in usados and x not in puntos and y not in puntos,"pareja",q,x)
        usados.add(q)
        puntos.update((x,y))
    def z(t):return n//10+(t-n//10)%M
    for p in (a-M,a+M):
        local=set()
        for j,h in enumerate((h1,h2),1):
            x=z(j)+p-a
            for i,b in product((x,x+h),(x+p-h,x+p)):
                local.add((i,b,b-i))
                masa[b-i]+=1
        exigir(len(local)==8 and max(t for t in range(5) if any(
                len({c for x,y,c in C})==t and len({u for x,y,c in C for u in (x,y)})==2*t
                for C in combinations(local,t)))==3,"emparejamiento local")
        aristas.update(local)
        puntos.update(u for x,y,c in local for u in (x,y))
    exigir(len(puntos)==16 and set(masa)==S and max(masa.values())==2 and sum(2-masa[p] for p in S)==4,"ciclos")
    for q in ult:
        pareja(q,(n-q+1)//2)
    for t,(key,V) in enumerate(sorted(G.items()),3):
        for q in V:
            if key[0]=="hueco":
                w=(n-q)//2
                x=min((w-(w-t)%M,w-(w-t)%M+M),key=lambda x:(abs(2*x-(n-q)),x))
            else:
                v=(q-key[1])//M
                x=z(t)+M*(-(v//2) if key[2][0]=="dentro" else v)
            exigir(x%M==t,"etiqueta")
            pareja(q,x)
    # Variante finita de la reserva de etiquetas. Un conjunto más ancho A
    # permite no agotar dos residuos cuando M es aún mayor que log n.
    R={i for i in range(K,M) if (37*i*i+19*i+17)%211<=94}|{0}
    A=set(range(1,K))|R
    @lru_cache(None)
    def bajas(h):
        T=sorted(b for b in R if (b+h)%M not in A)
        exigir(len(T)>0,"residuos",h)
        return T
    for q in otros:
        media=(n-q)//2
        V=bajas((q-r)%M)
        j=media%M
        elegido=False
        for vuelta in range(30):
            b=V[(media+vuelta)%len(V)]
            x=media+(b-j)%M+M*(vuelta//len(V))
            if x not in puntos and x+q not in puntos:
                exigir(45*(n-q)<=100*x<=55*(n-q),"tramo exterior")
                pareja(q,x)
                elegido=True
                break
        exigir(elegido,"sin punto libre",q)
    exigir(usados==set(Q),"todos")
    if "--self-test" in sys.argv:
        x=next(x for x in puntos if x<n//4 and x+min(S) not in puntos)
        puntos.add(x+min(S))
    extras=set()
    for x in range(n//2,n//2+200):
        if x not in puntos:extras.add(x)
        if len(extras)==2+u:break
    puntos.update(extras)
    actual={(x,x+p,p) for x in puntos if x<=n//2 for p in S if x+p in puntos}
    exigir(actual==aristas,"arista ajena",len(actual))
    exigir(len(puntos)==2*m-2-u and len(extras)==u+2,"fraccionario")
    exigir(m+len(Q)+6==len(puntos)-2,"entero")
    print("n",n,"primos",m,"extremo",u,"grupos",len(G),"parejas",len(Q),"entero",len(puntos)-2,"fraccionario",len(puntos))

if __name__=="__main__":
    if "--self-test" not in sys.argv:print("pares de vectores",cifras())
    pr=criba(2600011)
    for n in (2600000,2600011):caso(n,pr)
    print("CONTROL_OK")
