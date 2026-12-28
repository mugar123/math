"""Comprobaciones exactas de los papeles y de los segundos momentos."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import factorial
from random import Random

LETTERS = "xyuvijl"
ROLES = "xy xv uy uv xu vy uj vj ij xl yl il jl".split()
TRIPLES = "xyj xvi uyi uvl".split()
FREE = {"xu":"y","vy":"x","uj":"y","vj":"x","ij":"x","xl":"v","yl":"u","il":"u"}


def closure(known):
    known = set(known)
    while True:
        extended = known | set().union(*(set(c) for c in TRIPLES if len(known & set(c)) >= 2))
        if extended == known:
            return "".join(sorted(known))
        known = extended


def projection(turn, keys):
    return tuple(turn[c] for c in keys)


def verify_roles():
    assert len(ROLES)==13
    for pair in combinations(LETTERS,2):
        assert any(set(pair)<=set(closure(role)) for role in ROLES)
    assert all(len(closure(role+c))==7 for role,c in FREE.items())
    incomplete=Counter(closure(a+b) for a,b in combinations(ROLES,2) if len(closure(a+b))<7)
    assert incomplete=={"jlxy":6,"jluv":6,"ijl":3}
    print("Cierres de los 78 pares de papeles. Incompletos:",dict(incomplete))


def verify_variance(B):
    n=len(B)
    sums=[sum(B[u][p[u]] for u in range(n)) for p in permutations(range(n))]
    total=sum(map(sum,B))
    assert n*sum(sums)==factorial(n)*total
    norm=sum((n*n*B[u][v] - n*sum(B[u]) - n*sum(r[v] for r in B)+total)**2
             for u,v in product(range(n),repeat=2))
    assert (n-1)*n*n*sum((n*s-total)**2 for s in sums)==factorial(n)*norm


def turns(T,n,perm):
    out=[]
    by_color=defaultdict(list)
    for (x,y),i in T.items():
        by_color[i].append((x,y))
    for i,edges in by_color.items():
        for (x,v),(u,y) in permutations(edges,2):
            assert x!=u and y!=v
            if (x,y) not in T:
                continue
            assert (u,v) not in T
            j=T[x,y]
            assert j!=i
            out.append(dict(zip(LETTERS,(x,y,u,v,i,j,(perm[u]+v)%n))))
    return out


def check_table(T,n,perm):
    all_turns=turns(T,n,perm)
    marg={role:Counter(projection(t,role) for t in all_turns) for role in ROLES}
    for role in FREE:
        assert max(marg[role].values(),default=0)<=n
    for a,b in combinations(ROLES,2):
        multiplicity=Counter(projection(t,a+b) for t in all_turns)
        if len(closure(a+b))==7:
            assert max(multiplicity.values(),default=0)<=1
        else:
            minimal={"jlxy":"xyl","jluv":"uvj","ijl":"ijl"}[closure(a+b)]
            assert sorted(multiplicity.values())==sorted(Counter(projection(t,minimal) for t in all_turns).values())
    for i in set(T.values()):
        for j in set(T.values()):
            assert sum(t["i"]==i and t["j"]==j for t in all_turns)<=n
    return len(all_turns)


rng=Random(8104283)
verify_roles()
for n in range(2,8):
    for _ in range(10):
        verify_variance([[rng.randrange(n+1) for _ in range(n)] for _ in range(n)])
print("Varianza exacta sobre todas las permutaciones de 60 matrices, órdenes dos a siete.")
T={(x,y):(y-2*x)%7 for x,y in product(range(7),repeat=2) if (y-x)%7 in {0,1,2,4}}
total=0
for i in range(150):
    U=T if i==0 else {e:j for e,j in T.items() if rng.randrange(5)}
    perm=list(range(7))
    rng.shuffle(perm)
    total+=check_table(U,7,perm)
print("Giros totales comprobados en 150 tablas de orden siete:",total)
print("Semilla 8104283. Pruebas superadas.")
