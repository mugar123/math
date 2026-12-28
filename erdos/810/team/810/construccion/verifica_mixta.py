"""Verificador exacto de dispersion_mixta.md, Python 3 sin dependencias.

Las pruebas de particiones y trazas usan matrices enteras escaladas para
evitar redondeos. Los ensayos de alternativas incluyen un caso arcoíris.
"""
from collections import Counter
from itertools import product
from math import lcm
from random import Random


def trp(X):
    return [list(row) for row in zip(*X)]


def mul(X,Y):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*Y)] for row in X]


def trace(X,Y):
    return sum(a*b for row,col in zip(X,zip(*Y)) for a,b in zip(row,col))


def sq(X):
    return sum(a*a for row in X for a in row)


def fourth(X):
    return sq(mul(X,trp(X)))


def rectangles(X):
    n = len(X)
    return sum(X[i][a]*X[j][b]*X[i][b]*X[j][a]
               for i,j,a,b in product(range(n),repeat=4))


def check_instance(n,rng):
    A = [[rng.randrange(2) for _ in range(n)] for _ in range(n)]
    Q = [[a*rng.randrange(5) for a in row] for row in A]
    R = [[a*rng.randrange(5) for a in row] for row in A]
    for q,r in zip(Q,R):
        a,b = sum(q),sum(r)
        q[:] = [x*b for x in q]
        r[:] = [x*a for x in r]
        assert sum(q) == sum(r)
    indices = [rng.randrange(3) for _ in A]
    classes = [[i for i in range(n) if indices[i] == h] for h in sorted(set(indices))]
    m = lcm(*(len(I) for I in classes))
    P = [[0]*n for _ in range(n)]
    lower = upper = 0
    for I in classes:
        p = [sum(A[i][y] for i in I)*(m//len(I)) for y in range(n)]
        for i in I:
            P[i] = p
        a = sum(Q[i][y] for i in I for y in range(n) if 3*p[y] >= m)
        b = sum(R[i][y] for i in I for y in range(n) if 3*p[y] >= m)
        lower += (m//len(I))*a*b
        upper += (m//len(I))*sum(Q[i][y]*R[j][v]*p[y]*p[v] for i,j in product(I,repeat=2)
                                  for y,v in product(range(n),repeat=2))
    assert 9*upper >= m*m*lower
    A = [[m*a for a in row] for row in A]
    D = [[a-p for a,p in zip(row,mid)] for row,mid in zip(A,P)]
    td = trp(D)
    first, second = mul(Q,td),mul(td,Q)
    ra,pr = mul(R,trp(A)),mul(trp(P),R)
    t1,t2 = trace(first,ra),trace(second,pr)
    assert t1 + t2 == trace(mul(Q,trp(A)),ra) - trace(mul(Q,trp(P)),mul(R,trp(P)))
    assert t1*t1 <= sq(first)*sq(ra)
    assert t2*t2 <= sq(second)*sq(pr)
    assert max(sq(first),sq(second))**2 <= fourth(Q)*fourth(D)
    assert fourth(Q) == rectangles(Q)
    return t1 != t2, t1*t2 < 0


def alternatives(n, edges, rainbow):
    A = [[int((x,y) in edges) for y in range(n)] for x in range(n)]
    stats = Counter()
    for z in sorted(set(edges.values())):
        cells = [(x,y) for (x,y),c in edges.items() if c == z]
        assert len({x for x,y in cells}) == len({y for x,y in cells}) == len(cells)
        R = [[int(edges.get((x,y)) == z) for y in range(n)] for x in range(n)]
        D = mul(mul(A,trp(R)),A)
        if rainbow:
            assert all(D[x][y] == 1 for x,y in cells)
        for t in (0,1,2,n):
            Q = [[int(A[x][y] and any(R[x]) and D[x][y] <= t)
                  for y in range(n)] for x in range(n)]
            T = trace(mul(Q,trp(A)),mul(R,trp(A)))
            assert T == sum(Q[x][y]*D[x][y] for x,y in product(range(n),repeat=2))
            assert T <= t*sum(map(sum,Q))
            assert fourth(Q) == rectangles(Q)
            stats[t] += sum(map(sum,Q))
    print("orden",n,"marcas",len(edges),"arcoíris comprobado",rainbow,
          "alternativas por umbral",sorted(stats.items()))


seed = 8102901
rng = Random(seed)
checks = Counter(check_instance(n,rng) for n in range(2,8) for _ in range(80))
print("semilla",seed,"casos",sum(checks.values()),
      "errores distintos",sum(v for (a,b),v in checks.items() if a),
      "signos opuestos",sum(v for (a,b),v in checks.items() if b))
alternatives(7, {(x,y):(y-2*x)%7 for x,y in product(range(7),repeat=2)
                 if (y-x)%7 in {0,1,2,4}}, True)
alternatives(9, {(x,y):(x+y)%9 for x,y in product(range(9),repeat=2)
                 if rng.randrange(3)}, False)
