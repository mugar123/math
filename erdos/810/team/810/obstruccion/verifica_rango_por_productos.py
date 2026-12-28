"""Verificación exacta de los productos y rangos en rango_por_productos.md."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from random import Random

SEED = 81028236
rng = Random(SEED)
n = 7
X = range(n)
xx = list(product(X, repeat=2))


def rank(M):
    rows = [[F(M[x,u]) for u in X] for x in X]
    pivots = {}
    for row in rows:
        for j in X:
            if row[j] and j in pivots:
                row = [a-row[j]*b for a,b in zip(row, pivots[j])]
            if row[j]:
                pivots[j] = [a/row[j] for a in row]
                break
    return len(pivots)


def sample(bound):
    # Eliminación de entradas en el ejemplo cíclico y reetiquetado.
    r,c,k = [rng.sample(X,n) for _ in range(3)]
    p = [{} for _ in X]
    A = {(x,u): 0 for x,u in xx}
    for x,y in xx:
        if (y-x)%n in (0,1,2,4) and rng.random() < 0.9:
            p[k[(y-2*x)%n]][r[x]] = c[y]
            A[r[x],c[y]] = 1
    # Aproximante de filas repetidas, con pequeñas perturbaciones.
    perm = rng.sample(X,n)
    f = {x: x for x in X}
    for x in perm[:2]:
        f[x] = perm[-1]
    B = {(x,y): F(30*A[f[x],y] + rngs,32)
         for y in X for v in set(f.values())
         for rngs in [rng.randrange(3)] for x in X if f[x]==v}
    if not bound:
        B[perm[-2],perm[-3]] += 5
    return p,A,B


def check(bound):
    p,A,B = sample(bound)
    rg = rank(B)
    z = 2 if bound else 1
    assert rg <= n-2
    assert not bound or all(abs(a)<=1 for a in B.values())
    err = {x: sum((A[x,y]-B[x,y])**2 for y in X)/n for x in X}
    mats = [{(x,u): B.get((x,q.get(u)),F(0)) for x,u in xx} for q in p]
    for x,u in xx:
        if x != u:
            assert all(not A.get((x,q.get(u)),0)*A.get((u,q.get(x)),0) for q in p)
            avg = sum(abs(T[x,u]*T[u,x])**z for T in mats)/n
            a,b = err[x],err[u]
            if bound:
                assert avg <= a+b
            else:
                # Dos aplicaciones de Cauchy con suma cuadrática.
                assert avg**2 <= 3*(a+b+a*b)
    good = {x: sum(abs(T[x,x])>=F(1,2) for T in mats) for x in X}
    pairs = {(x,u): sum(abs(T[x,u]*T[u,x])**z for T in mats)
             for x,u in xx if x!=u}
    passes = 0
    for t in (1,2,3):
        mass = loss = 0
        for seq in product(mats,repeat=t):
            W = {(x,u): prod(T[x,u] for T in seq) for x,u in xx}
            V = {(x,u): W[x,u]*W[u,x] for x,u in xx}
            G = {x for x in X if all(abs(T[x,x])>=F(1,2) for T in seq)}
            assert all(V[x,x] >= F(1,4**t) for x in G)
            off = sum(abs(V[x,u])**z for x,u in pairs)
            assert len(G) - 4**(z*t)*off <= rank(V) <= rank(W)**2 <= comb(rg+t-1,t)**2
            mass += len(G)
            loss += off
            passes += 1
        assert mass == sum(v**t for v in good.values())
        assert loss == sum(v**t for v in pairs.values())
    return passes


if __name__ == "__main__":
    print(f"Semilla {SEED}. Orden {n}.")
    for bound in (False,True):
        passed = sum(check(bound) for _ in range(2))
        print(f"p = {1+int(bound)}. {passed} productos de colores, cálculo racional exacto.")
    print("Cotas de error, masas, rangos y desigualdades diagonales comprobadas.")
