"""Prueba entera de los conteos de prismas en tablas rectangulares."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

def random_table(m,n,rng):
    pairs=list(product(range(m),range(n)))
    rng.shuffle(pairs)
    H={}
    U=defaultdict(set)
    V=defaultdict(set)
    colors=list(range(max(m,n)+rng.randrange(3)))
    for x,y in pairs:
        choices=[i for i in colors if i not in U[x] and i not in V[y]]
        if choices and rng.randrange(4):
            i=rng.choice(choices)
            U[x].add(i)
            V[y].add(i)
            H[x,y]=i
    return H

def check(m,n,H,G):
    cells=list(product(range(m),range(n)))
    M=defaultdict(list)
    for e,i in H.items():
        M[i].append(e)
    R=defaultdict(list)
    for L in M.values():
        for (x,a),(u,y) in product(L,repeat=2):
            R[x,y].append((u,a))
    P=Counter((e,G[f]) for e in cells for f in R[e] if f in G)
    Q=Counter(((x,y),j) for (u,a),j in G.items() for x,y in cells
              if (x,a) in H and (u,y) in H and H[x,a]==H[u,y])
    assert P==Q
    if H==G:
        for e,j in H.items():
            assert P[e,j]>=1
        assert sum(P.values())==sum(len({H[x,c] for r,c in H if x==r}
                                         &{H[r,y] for r,c in H if y==c}) for x,y in H)
    r=Counter()
    for x,u in product(range(m),repeat=2):
        for a,b in product(range(n),repeat=2):
            if all(e in H for e in ((x,a),(u,a),(u,b),(x,b))):
                r[H[x,a],H[u,a],H[u,b],H[x,b]]+=1
    tr=sum(k*r[a,d,c,b] for (a,b,c,d),k in r.items())
    L2=Counter((e,g) for e in cells for f in R[e] for g in R[f])
    assert tr==sum(t*t for t in L2.values())
    O=sum(k*k for k in r.values())
    D=sum(k*k for k in Counter(G.values()).values())
    assert sum(q*q for q in P.values())**2<=tr*D<=O*D
    return tr,O,sum(q*q for q in P.values())

rng=Random(8104282)
strict=0
for _ in range(600):
    m,n=rng.randrange(1,9),rng.randrange(1,9)
    H=random_table(m,n,rng)
    G=random_table(m,n,rng)
    for T in (H,G):
        tr,O,q=check(m,n,H,T)
        strict+=int(tr<O)
print("1200 pruebas rectangulares con semilla 8104282, traza estrictamente menor:",strict)
H={(x,y):(y-2*x)%7 for x,y in product(range(7),repeat=2) if (y-x)%7 in (0,1,2,4)}
print("Ejemplo cíclico de siete, traza, octaedros, prismas:",check(7,7,H,H))
