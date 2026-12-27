"""Comprobación autónoma del lema local de ternarias.md. Sólo Python 3."""
from collections import Counter
from itertools import product, permutations
from time import monotonic,process_time,sleep

t0,c0=monotonic(),process_time()
def regular():
    d=(process_time()-c0)/0.49-(monotonic()-t0)
    if d>0:sleep(d)

# Un vector sobre F_3 se representa por las dos máscaras disjuntas de 1 y -1.
def sumar(X,Y):
    a,b=X
    c,d=Y
    return ((a&~(c|d)) | (c&~(a|b)) | (b&d),
            (b&~(c|d)) | (d&~(a|b)) | (a&c))

def indice(X):
    return (X[0]|X[1]).bit_length()-1

def signo(X,j):
    return ((X[0]>>j)&1)-((X[1]>>j)&1)

def insertar(B,X):
    while X!=(0,0):
        j=indice(X)
        if signo(X,j)==-1:X=X[::-1]
        if j not in B:
            B[j]=X
            return
        X=sumar(X,B[j][::-1])

def reducir(B,X):
    for j in sorted(B,reverse=True):
        t=signo(X,j)
        if t:X=sumar(X,B[j][::-1] if t==1 else B[j])
    return X

def normal(X):
    if X==(0,0):return X
    return X if signo(X,indice(X))==1 else X[::-1]

def sistema(L):
    n=len(L)
    V=range(n)
    B={}
    def bit(i,x):
        return 0 if i==0 or x==0 else 1<<((n-1)*(i-1)+x-1)
    def restricciones(A,tr):
        marca=lambda i,x:bit(x,i) if tr else bit(i,x)
        neq=[]
        for j in V:
            assert sorted(A[j])==list(V)
            inv={A[j][x]:x for x in V}
            for i in range(j):
                P=[inv[A[i][x]] for x in V]
                for x in V:
                    y,z=P[x],P[P[x]]
                    assert y!=x and P[z]==x
                    if min(x,y,z)!=x:continue
                    E=(sum(marca(i,a) for a in (x,y,z)),sum(marca(j,a) for a in (x,y,z)))
                    insertar(B,E)
                    if not tr:
                        neq.append((marca(i,x)|marca(j,y),marca(i,y)|marca(j,x)))
            regular()
        return neq
    formas=restricciones(L,False)
    restricciones(list(zip(*L)),True)
    base=[i for i in range((n-1)**2) if i not in B]
    C=set()
    # Reducción directa de ecuaciones usando los pivotes, de mayor a menor.
    for i,X in enumerate(formas):
        C.add(normal(reducir(B,X)))
        if not i%200:regular()
    assert (0,0) not in C
    return B,base,sorted(C)

def completa(B,libres,valores,n):
    X=sum(1<<j for j,t in zip(libres,valores) if t==1),sum(1<<j for j,t in zip(libres,valores) if t==2)
    for j in sorted(B):
        if escalar(X,B[j])==1:X=X[0],X[1]|1<<j
        elif escalar(X,B[j])==2:X=X[0]|1<<j,X[1]
    assert all(escalar(X,f)==0 for f in B.values())
    return tuple(tuple(0 if i==0 or x==0 else signo(X,(i-1)*(n-1)+x-1)%3
                       for x in range(n)) for i in range(n))

def escalar(X,Y):
    a,b=X;c,d=Y
    return ((a&c).bit_count()+(b&d).bit_count()-(a&d).bit_count()-(b&c).bit_count())%3

def directo(L,H):
    for j,row in enumerate(L):
        inv={z:t for t,z in enumerate(row)}
        for i in range(j):
            for x in range(len(L)):
                y=inv[L[i][x]]
                assert (H[i][x]+H[j][y]-H[i][y]-H[j][x])%3

def insoluble(C):
    # Reexpresar las formas en una base tomada de ellas. Priorizar una
    # forma que deja el mayor número de restricciones ya en el espacio generado.
    R=C[:]
    tres=[]
    while True:
        pesos=Counter(normal(X) for X in R if X!=(0,0))
        if not pesos:break
        X=max(pesos,key=pesos.get)
        t=indice(X)
        tres.append(R.index(X) if X in R else R.index(X[::-1]))
        for j,Y in enumerate(R):
            s=signo(Y,t)
            if s:R[j]=sumar(Y,X[::-1] if s==1 else X)
        regular()
    # Base con rastreo por máscaras. Todos los coeficientes se comprueban.
    k=len(tres)
    B={}
    for i,t in enumerate(tres):
        X=(C[t][0]<<k|1<<i,C[t][1]<<k)
        insertar(B,X)
    assert len(B)==k and min(B)>=k
    filas=[[] for _ in range(k)]
    for j,(a,b) in enumerate(C):
        u,v=reducir(B,(a<<k,b<<k))
        assert indice((u,v))<k
        X=(a,b)
        for h,t in enumerate(tres):
            s=signo((u,v),h)
            if s:X=sumar(X,C[t] if s==1 else C[t][::-1])
        assert X==(0,0)
        filas[indice((u,v))].append((u,v))
    visitas=0
    def rama(i,X):
        nonlocal visitas
        visitas+=1
        if not visitas%1000:regular()
        if i==k:return False
        for Y in ((X[0]|1<<i,X[1]),(X[0],X[1]|1<<i)):
            if all(escalar(Y,f)!=0 for f in filas[i]) and not rama(i+1,Y):
                return False
        return True
    assert rama(0,(0,0))
    return k,visitas

def elevar(L,H):
    n=len(L)
    return tuple(tuple(3*L[i][x]+(a+b+H[i][x])%3 for x in range(n) for b in range(3))
                 for i in range(n) for a in range(3))

def plano():
    return tuple(tuple(3*((i//3+j//3)%3)+(i+j)%3 for j in range(9)) for i in range(9))

def bilineal(L,H):
    return all((H[L[i][j]][t]-H[i][t]-H[j][t])%3==0 and
               (H[t][L[i][j]]-H[t][i]-H[t][j])%3==0
               for i,j,t in product(range(9),repeat=3))

def orbita(L,H):
    V=range(9); O=set()
    for a,b in permutations(V,2):
        if not ((a//3)*(b%3)-(a%3)*(b//3))%3:continue
        P=[3*((i//3*(a//3)+i%3*(b//3))%3)+(i//3*a+i%3*b)%3 for i in V]
        for x,y in product(V,repeat=2):
            h=lambda i,t:H[L[x][P[i]]][L[y][P[t]]]
            for s in (-1,1):
                F=tuple(tuple(s*(h(i,t)-h(i,0)-h(0,t)+h(0,0))%3 for t in V) for i in V)
                O.add(F);O.add(tuple(zip(*F)))
        regular()
    return O

def comprobar():
    L=plano()
    B,F,C=sistema(L)
    print("Plano de orden 9. Dimensión",len(F),"e inecuaciones",len(C))
    soluciones=set()
    for i,v in enumerate(product(range(3),repeat=len(F))):
        if not i%4096:regular()
        X=(sum(1<<j for j,t in zip(F,v) if t==1),sum(1<<j for j,t in zip(F,v) if t==2))
        if all(escalar(X,c) for c in C):
            H=completa(B,F,v,9)
            directo(L,H)
            soluciones.add(H)
    malas={H for H in soluciones if not bilineal(L,H)}
    print("Ganancias normalizadas",len(soluciones),"y no bilineales",len(malas))
    H=min(malas)
    O=orbita(L,H)
    assert malas==O
    print("Órbita del primer representante",len(O))
    for f in H:print(''.join(map(str,f)))
    T=elevar(L,H)
    B,F,C=sistema(T)
    print("Elevación de orden 27. Dimensión",len(F),"e inecuaciones",len(C))
    k,v=insoluble(C)
    print("Sistema sin solución. Rango de las inecuaciones",k,"y nodos visitados",v)
    regular()
if __name__=="__main__":
    comprobar()
