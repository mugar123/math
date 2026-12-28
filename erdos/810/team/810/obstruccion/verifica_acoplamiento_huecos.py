"""Comprobaciones numéricas de las estimaciones en acoplamiento_huecos.md."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import log, sqrt
from random import Random

SEED = 8102853
rng = Random(SEED)
tol = 2.e-10


def independent_size(G):
    S = list(G)
    for k in range(len(G),0,-1):
        for choices in combinations(S,k):
            if all(y not in G[x] for x,y in combinations(choices,2)):
                return k
    return 0


def scale(G,mu):
    d = {x:sqrt(mu[x]/len(G[x])) for x in G}
    for _ in range(5000):
        ratio = {x:mu[x]/(d[x]*sum(d[y] for y in G[x])) for x in G}
        if max((abs(z-1.) for z in ratio.values()),default=0.)<tol/100:
            break
        for x in d:
            d[x] *= sqrt(ratio[x])
    W = {(x,y):d[x]*d[y] for x in d for y in G[x]}
    for x in G:
        assert abs(sum(W[x,y] for y in G[x])-mu[x])<tol
    alpha = independent_size(G)
    assert sum(d[x]**2/mu[x] for x in d)<alpha+tol
    assert sum(z*z/(mu[x]*mu[y]) for (x,y),z in W.items())<alpha+tol
    return W,d,alpha


def experiment(n, density):
    S = list(range(n))
    G = {x:{x} for x in S}
    for x,y in combinations(S,2):
        if rng.random()<density:
            G[x].add(y)
            G[y].add(x)
    mu = {x:rng.uniform(.25,2.) for x in S}
    return scale(G,mu)[2]


def test(prob):
    n = 7
    pairs = list(product(range(n),repeat=2))
    A = {(x,y) for x,y in pairs if (y-x)%n in (0,1,2,4)}
    B = {e for e in pairs if rng.random() < (prob if e not in A else .8)}
    H = B-A
    L = len(A & B)
    assert L>0
    M = defaultdict(list)
    for x,y in A & B:
        M[(y-2*x)%n].append((x,y))
    b = 0
    for S in M.values():
        G = {e:{f for f in S if (e[0],f[1]) in B and (f[0],e[1]) in B} for e in S}
        W,d,alpha = scale(G,{e:1 for e in S})
        b = max(b,alpha)
    # This maximum may be smaller than b of the statement. It suffices in the proof.
    m = len(M)
    P = Counter()
    Q = Counter()
    row = Counter()
    col = Counter()
    k = Counter()
    R = Counter()
    C = Counter()
    diag = entropy = 0.
    for S in M.values():
        G = {e:{f for f in S if (e[0],f[1]) in B and (f[0],e[1]) in B} for e in S}
        W,d,alpha = scale(G,{e:1 for e in S})
        for ((x,y),(u,z)),w in W.items():
            if x==u:
                diag += w/L
                R[x] += w
                C[y] += w
            P[x,z] += w/L
            Q[u,y] += w/L
            row[x,u] += w/L
            col[y,z] += w/L
            k[x,z] += 1
            entropy -= w*log(w)/L
    assert abs(sum(P.values())-1)<tol
    assert all(abs(P[e]-Q[e])<tol for e in pairs)
    assert diag<m*b/L+tol
    assert entropy>log(L/(m*b))-tol
    assert sum(P[e] for e in H)>(1-m*b/L)/2-tol
    assert sum(p*p for p in P.values())<(m/L)**2*b+tol
    assert sum(P[e]**2/t for e,t in k.items())<m*b/L**2+tol
    assert sum(R.values())<m*b+tol and sum(C.values())<m*b+tol
    for x,z in pairs:
        assert P[x,z] < sqrt(R[x]*C[z])/L+tol
        if x!=z:
            assert row[x,z] < sum(u in (x,z) for u,y in H)/L+tol
            assert col[x,z] < sum(y in (x,z) for u,y in H)/L+tol
    return diag,sum(P[e] for e in H),entropy


if __name__=="__main__":
    print(f"Semilla {SEED}. Tolerancia {tol:g}.")
    a = [experiment(k,rng.random()) for k in range(1,12) for _ in range(40)]
    print(f"Escalados con pesos no uniformes {len(a)}, suma de independencias {sum(a)}.")
    for p in (0,.25,.5,.75,1.):
        T = [test(p) for _ in range(80)]
        print("p",p,"pruebas",len(T),"medias diagonal, huecos, entropía",
              *[round(sum(v)/len(T),6) for v in zip(*T)])
    print("Suma de filas, trazas, colisiones y proyecciones verificadas.")
