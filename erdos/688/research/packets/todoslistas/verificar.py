"""Control finito de B-133 con todos los primos altos y colores inactivos."""
import sys
from math import isqrt
from itertools import product, combinations
from collections import defaultdict
from functools import lru_cache


def exigir(ok,*info):
    if not ok:
        print("VIOLATION:",*info)
        raise SystemExit(10)


def criba(n):
    f=bytearray(b'\1')*(n+1)
    f[:2]=bytes(2)
    for i in range(2,isqrt(n)+1):
        if f[i]:
            f[i*i::i]=bytes((n-i*i)//i+1)
    return f


def potencial():
    num=0
    for m in range(3,11):
        u=tuple(2*i+1 for i in range(m))
        w=tuple(3*i*i+2*i+2 for i in range(m))
        J=set(range(m))
        while len(J)>1:
            R=defaultdict(list)
            for i,k in product(J,repeat=2):
                if i!=k:
                    R[w[k]-u[i]].append((i,k))
            load={j:sum(sum(j in t for t in V)/len(V) for V in R.values()) for j in J}
            j=max(J,key=load.get)
            # 1 - (r+1-d)/(r+1) >= d/(2r), antes de tomar logaritmos.
            for V in R.values():
                d=sum(j in t for t in V)
                r=len(V)
                exigir(2*r*d>=d*(r+1),"carga",r,d)
                num+=1
            J.remove(j)
    return num


def prueba():
    N,K=45,128
    n=2000*N*K
    A=7167969
    pasos=(23808,105984)
    u,v,w=(1,4),(1,31),(2,35)
    g=len(u)
    exigir(all((u[i]+v[j]==w[k])==(i==j==k) for i,j,k in product(range(g),repeat=3)),"lista")
    exigir(all(622*n<=1000*(A+K*b)<=623*n for b in v),"bases")
    exigir(2*n<=1000*pasos[0]<=3*n and 9*n<=1000*pasos[1]<=10*n,"pasos")
    f=criba(n)
    P=[p for p in range(n//2+1,n,2) if f[p]]
    m=len(P)
    C=(0,-pasos[0],-2*pasos[0],-pasos[1],-2*pasos[1])
    S={A+c+K*b for b in v for c in C}
    T={A+c+K*d for c in C for d in range(-N,N+1) if f[A+c+K*d]}
    R={(A+c)%K for c in C}
    exigir(len(R)==1 and len(S)==5*g and S<=T,"familias")
    r=A%K
    rep={}
    for i,j,c in product(range(g),range(g),C):
        q=A+c+K*(w[j]-u[i])
        if i!=j and f[q]:
            rep[q]=(i,j,c)
    U=set(rep)
    V=T-S-U
    exigir(len(U)==4 and not S&U and V,"activos")
    # Una etiqueta por cada ciclo y por cada representante en este ejemplo.
    ocup=bytearray(n+1)
    num=0
    def poner(x):
        nonlocal num
        exigir(1<=x<=n and not ocup[x],"repetido",x)
        ocup[x]=1
        num+=1
    def pareja(p,x):
        exigir(f[p] and 2*p>n,"no alto",p)
        poner(x)
        poner(x+p)
    def base(j):
        return n//10+(j-n//10)%K
    aristas=defaultdict(set)
    for i in range(g):
        Ei=[]
        for j,h in enumerate(pasos,1):
            z=base(j)
            x=z+K*u[i]
            y=z+A+K*w[i]
            X=(x,x+h)
            Y=(y-h,y)
            for t in X+Y:
                poner(t)
            for l,b in product(X,Y):
                p=b-l
                exigir(p in S,"ciclo")
                aristas[p].add(l)
                Ei.append((l,b,p))
        valid=[len(E) for k in range(5) for E in combinations(Ei,k)
               if len({c for x,y,c in E})==k and len({z for x,y,c in E for z in (x,y)})==2*k]
        exigir(max(valid)==3,"máximo",i)
    exigir(all(len(aristas[p])<=2 for p in S) and sum(2-len(aristas[p]) for p in S)==2*g,"masa")
    for j,(q,(i,k,c)) in enumerate(rep.items(),3):
        x=base(j)+K*u[i]
        exigir(x+q==base(j)+A+c+K*w[k],"representante")
        pareja(q,x)
    equiv=[p for p in P if p%K==r]
    malas=set()
    for p in equiv:
        if n//100-2*K<=n-p<=n//50+2*K:
            malas.update(range(n-p-2*K,n-p+2*K+1))
    D0=next(d for d in range(n//100,n//50+1) if d not in malas)
    etiquetas={}
    for q in P:
        d=n-q
        if d<=D0:
            pareja(q,(d+1)//2)
        elif q%K==r and q not in T:
            pos=sum(q>A+c+K*N for c in C)
            t=etiquetas.setdefault((pos,q%(2*K)),len(etiquetas)+3+len(U))
            x=d//2+(t-d//2+K//2)%K-K//2
            exigir(abs(2*x-d)<=K,"redondeo")
            pareja(q,x)
    etiqueta_fin=len(etiquetas)+3+len(U)
    E=set(range(1,etiqueta_fin))
    X={i for i in range(K) if (37*i*i+19*i+17)%211<=101}-E
    Y=set(range(K))-X-E  # Residuos altos tras restar r.
    @lru_cache(None)
    def opciones(h):
        T0=tuple(sorted(x for x in X if (x+h-r)%K in Y))
        exigir(T0,"sin etiquetas",h)
        return T0
    minimo=min(len(opciones(h)) for h in range(K) if h!=r)
    for q in P:
        d=n-q
        if d<=D0 or q%K==r:continue
        etiquetas_q=opciones(q%K)
        z=d//2
        l=len(etiquetas_q)
        for t in range(5*l):
            j=etiquetas_q[(z+t)%l]
            x=z+(j-z)%K+K*(t//l)
            if not ocup[x] and not ocup[x+q]:
                exigir(45*d<=100*x<=55*d,"fuera de la franja",q,t)
                pareja(q,x)
                break
        else:exigir(False,"sin pareja",q)
    for x in range(n//2,n//2+g+len(V)):
        poner(x)
    a=m-len(T)+len(U)
    exigir(num==8*g+2*a+g+len(V),"número de puntos")
    if "--self-test" in sys.argv:
        p=min(V)
        x=next(x for x in range(1,n-p) if not ocup[x] and not ocup[x+p])
        pareja(p,x)
    bits=int.from_bytes(ocup,"little")
    for q in T:
        filas=bits & (bits>>(8*q))
        if q in V:exigir(not filas,"color que debía permanecer inactivo",q)
        if q in S:exigir(filas==sum(1<<(8*x) for x in aristas[q]),"arista adicional",q)
        if q in U:exigir(filas,"color activo sin arista",q)
    entero=m+3*g+a
    exigir(num-entero==g,"brecha")
    print("n",n,"primos",m,"T",len(T),"S",len(S),"U",len(U),"V",len(V))
    print("mínimo de etiquetas",minimo,"entero",entero,"fraccionario",num,"brecha",g)


if __name__=="__main__":
    print("cargas",potencial())
    prueba()
    print("CONTROL_OK")

