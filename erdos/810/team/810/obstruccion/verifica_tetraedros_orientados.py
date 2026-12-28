"""Comprobación de las caras y de la proyección en tetraedros_orientados.md."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random

SEED = 81028250
rng = Random(SEED)
n = 7
X = range(n)
xx = list(product(X, repeat=2))


def make(keep):
    r,c,k = [rng.sample(X,n) for _ in range(3)]
    return [(r[x],c[y],k[(y-2*x)%n]) for x,y in xx
            if (y-x)%n in (0,1,2,4) and rng.random()<keep]


def count(H):
    T = {(y,i):x for x,y,i in H}
    Y = {x:{y for v,y,i in H if v==x} for x in X}
    I = {x:{i for v,y,i in H if v==x} for x in X}
    N = {(x,u):sum(y in Y[x] and i in I[x] for v,y,i in H if v==u)
         for x,u in xx}
    faces = [set() for _ in range(4)]
    for x,y,i in H:
        faces[0].update((y,i,z) for z in Y[x])
        faces[1].update((y,i,j) for j in I[x])
        faces[2].update((y,i,z) for z in Y[x])
        faces[3].update((y,i,j) for j in I[x])
    total = diag = 0
    used = [set() for _ in range(4)]
    for y,i,z,j in product(X,repeat=4):
        corners = [(y,i,z),(y,i,j),(z,j,y),(z,j,i)]
        if all(c in f for c,f in zip(corners,faces)):
            total += 1
            if T[y,i]==T[z,j]:
                diag += 1
                for c,past in zip(corners,used):
                    assert c not in past
                    past.add(c)
    assert total == sum(N[x,u]*N[u,x] for x,u in xx)
    assert diag == sum(len(Y[x])**2 for x in X)
    return N,diag,total-diag


def check(H,k):
    A = {(x,y) for x,y,i in H}
    p = {(x,i):y for x,y,i in H}
    chi = {(x,i):(x,i) in p and rng.randrange(1,k+1) for x,i in xx}
    a = max(range(1,k+1),key=Counter(chi.values()).__getitem__)
    Ha = [(x,y,i) for x,y,i in H if chi[x,i]==a]
    N,diag,mixed = count(Ha)
    proj = resid = var = F(0)
    for x,u in xx:
        if x==u:
            continue
        groups = defaultdict(list)
        for i in X:
            U = int((x,i) in p and (x,p.get((u,i))) in A)
            V = int((u,i) in p and (u,p.get((x,i))) in A)
            assert not (U and V)
            groups[chi[x,i],chi[u,i]].append((U,V))
        for key,vals in groups.items():
            f = F(sum(s for s,t in vals),len(vals))
            g = F(sum(t for s,t in vals),len(vals))
            if key==(a,a):
                assert f*len(vals)>=N[x,u]
                assert g*len(vals)>=N[u,x]
            proj += f*g*len(vals)
            resid += sum((s-f)*(t-g) for s,t in vals)
            var += sum((s-f)**2 for s,t in vals)
    assert var>=proj==-resid
    assert n*proj>=mixed
    return diag,mixed,proj/n**3,var/n**3


if __name__ == "__main__":
    print(f"Semilla {SEED}. Orden {n}.")
    for k in (1,2,3,7):
        output = [check(make(keep),k) for keep in (1,.9,.7,.5) for _ in range(4)]
        print(f"{k} clases de incidencias. {len(output)} restricciones.")
        print("  Conteos totales",sum(a for a,b,c,d in output),sum(b for a,b,c,d in output))
        print("  Medias de producto y varianza",
              float(sum(c for a,b,c,d in output)/len(output)),
              float(sum(d for a,b,c,d in output)/len(output)))
    print("Cuentas de caras, disjunción y covarianzas verificadas.")
