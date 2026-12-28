"""Verifica con enteros los dos recuentos en el cubo con información lateral."""
from itertools import combinations, product
from random import Random

def graph(n,S,A):
    U=[1<<x for x in range(n)]
    for (x,y),a in zip(combinations(S,2),A):
        if a & 1: U[x] |= 1<<y
        if a & 2: U[y] |= 1<<x
    return U

def verify(n,S,U,pred,B):
    m=len(S)
    indep=max(J.bit_count() for J in range(1<<n)
              if all((J & U[x]) == (1<<x) for x in range(n) if (J>>x)&1))
    T={w:{x for x in S if (w ^ (1<<x)) in B and
          (w & U[x] & ~(1<<x)) == pred[x][w & ~U[x]]}
       for w in B}
    h=sum(len(L) for L in T.values())
    q=sum(len(L)**2 for L in T.values())
    N=len(B)
    assert h*h<= 2*indep*m*N*N and q+indep*h<=2*indep*m*N
    pairs=set()
    for w,L in T.items():
        for x in L:
            for y in L:
                if x!=y and (U[x]>>y)&1:
                    v=w^(1<<y)
                    assert x not in T[v] and (v,x) not in pairs
                    pairs.add((v,x))
    assert len(pairs)<=m*N-h
    if indep!=1: return 0
    charge={}
    steps=0
    for w,L in T.items():
        for y in L:
            if w & (1<<y): continue
            v=w^(1<<y)
            A={x for x in L if x!=y and (U[x]>>y)&1}
            C={z for z in T[v] if z!=y and (U[z]>>y)&1}
            assert A.isdisjoint(C)
            steps+=len(A)*len(C)
            for x,z in product(A,C):
                if (U[x]>>z)&1:
                    key=(v^(1<<z),x)
                else:
                    assert (U[z]>>x)&1
                    key=(w^(1<<x),z)
                charge[key]=1+charge.get(key,0)
                assert charge[key]<=2
    assert steps<=2*m*N
    return steps

def all_pred(n,x,U):
    args=[j for j in range(1<<n) if (j&U[x])==0]
    outs=[j for j in range(1<<n) if (j&~U[x])==0 and (j>>x)&1==0]
    for a in product(outs,repeat=len(args)): yield dict(zip(args,a))

n=3
S=range(n)
total=0
step=0
for A in product((1,2,3),repeat=3):
    U=graph(n,S,A)
    for pred in product(*(all_pred(n,x,U) for x in S)):
        for mask in range(1<<(1<<n)):
            B={w for w in range(1<<n) if (mask>>w)&1}
            step+=verify(n,S,U,pred,B)
            total+=1
print("Grafos completos con uno o dos arcos por pareja sobre tres símbolos")
print("Todos los casos, incluyendo cada predictor y subconjunto:",total)
print("Caminos cobrados:",step)
rng=Random(810428)
for n in range(4,9):
    S=range(n)
    for it in range(120):
        U=graph(n,S,(rng.choice(range(it%2,4)) for _ in range(n*n)))
        pred=[{w:rng.getrandbits(n)&U[x]&~(1<<x) for w in range(1<<n) if not w&U[x]} for x in S]
        B={w for w in range(1<<n) if rng.getrandbits(1)}
        verify(n,S,U,pred,B)
print("600 casos en dimensiones cuatro a ocho, semilla 810428. Pruebas superadas.")
