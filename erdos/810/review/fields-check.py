"""Controles finitos independientes para las tres notas sobre cuerpos.

Ejecutar con python3 -B review/fields-check.py. Sólo biblioteca estándar.
Los controles algebraicos son exactos. No comprueban límites asintóticos.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product


def subsets(seq):
    for k in range(len(seq) + 1):
        yield from combinations(seq, k)


def all_walks():
    """Probar las dos normalizaciones con todas las relaciones en tres puntos."""
    q, points = 3, range(3)
    partitions = [((0, 1, 2),), ((0,), (1,), (2,))]
    partitions += [((i,), tuple(j for j in points if i != j)) for i in points]
    for r, cutoff in ((1, 3), (2, 1), (2, 2)):
        admissible = walks = samples = lost1 = lost2 = 0
        for bits in product(range(2), repeat=9):
            A = [bits[3*i:3*i + 3] for i in points]
            co = [[sum(a*b for a, b in zip(x, y)) for y in A] for x in A]
            admissible += all(sum(c > cutoff for c in row) <= cutoff for row in co)
            F = [[c if c <= cutoff else 0 for c in row] for row in co]
            H = max(sum(a) - sum(b) for a, b in zip(co, F))
            G = [[sum(a*b for a, b in zip(x, y)) for y in F] for x in F]

            # Conservar explícitamente cada testigo, incluso si se repite.
            adj = [[v for z in points for v in points
                    if A[u][z] and A[v][z] and co[u][v] <= cutoff] for u in points]
            paths = [[0]*q for _ in points]
            for u in points:
                for a in adj[u]:
                    for b in adj[a]:
                        for c in adj[b]:
                            for v in adj[c]:
                                paths[u][v] += 1
            walks += sum(map(sum, paths))
            W2 = [[Fraction(t, q**(4-r)) for t in row] for row in G]
            for i, j in product(points, repeat=2):
                inner = sum(x*y for x, y in zip(W2[i], W2[j])) / q**r
                assert inner == Fraction(paths[i][j], q**(8-r))
                sq = sum((x-y)**2 for x, y in zip(W2[i], W2[j])) / q**r
                assert sq == Fraction(paths[i][i] + paths[j][j] - 2*paths[i][j], q**(8-r))

            for partition in partitions:
                # V = ||(1-Pi)F^2||_F^2, con F la matriz de enteros retenida.
                V = sum(Fraction(sum((G[u][z] - G[v][z])**2 for u, v in combinations(J, 2)),
                                 len(J)) for J in partition for z in points)
                for J in partition:
                    m = len(J)
                    J1 = {v for v in J if sum(A[u][v] for u in J) <= 1}
                    J2 = {u for u in J1 if sum(A[u][v] for v in J1) <= 1}
                    assert 2*len(J1 - J2) <= len(J1)
                    assert all(sum(A[u][v] for v in J2) <= 1 for u in J2)
                    lost2 += len(J1 - J2)
                    for D in subsets(J):
                        t = len(D)
                        lost = len(set(D) - J1)
                        a = sum(A[u][v] for u in J for v in D)
                        e = sum(A[u][v] for u in D for v in D)
                        assert 2*lost <= a
                        if all(not A[u][v] for u in D for v in D if u != v):
                            assert e == sum(A[u][u] for u in D) <= t
                        # |t a - m e| <= mt ||(1-Pi)A||, con norma al cuadrado
                        # acotada por H + V^(1/4). Eliminar raíces sin redondeos.
                        gap = max(0, (t*a - m*e)**2 - H*(m*t)**2)
                        assert gap**4 <= (m*t)**8 * V
                        samples += 1
                        lost1 += lost
        print(f"walks r={r} cutoff={cutoff}: graphs=512 admissible={admissible} "
              f"paths={walks} local_tests={samples} loss1={lost1} loss2={lost2}")


def rows(q):
    """Enumerar todas las inyecciones parciales y elecciones de su dominio."""
    for domain in subsets(range(q)):
        for image in permutations(range(q), len(domain)):
            p = dict(zip(domain, image))
            for selected in subsets(domain):
                yield p, selected


def crossing(left, right):
    p, X = left
    r, Y = right
    colors = {p[y] for y in Y if y in p} & {r[x] for x in X if x in r}
    pairs = [(x, y) for x in X for y in Y if y in p and x in r and p[y] == r[x]]
    assert len(pairs) == len(colors)
    assert len({x for x, y in pairs}) == len({y for x, y in pairs}) == len(pairs)
    return len(colors)


def finite_selections():
    for q in (2, 3):
        states = list(rows(q))
        sizes = [len(d) for p, d in states]
        cross = [[crossing(l, r) for r in states] for l in states]
        assert all(cross[i][i] == sizes[i] for i in range(len(states)))
        assert all(list(col) == row for col, row in zip(zip(*cross), cross))
        least_e = [q**3 + 1]*(q*q + 1)
        independent = total = 0
        for indices in product(range(len(states)), repeat=q):
            m = sum(sizes[i] for i in indices)
            e = m + 2*sum(cross[i][j] for i, j in combinations(indices, 2))
            assert m <= e <= m*q
            least_e[m] = min(least_e[m], e)
            independent += e == m
            total += 1
        print(f"selections q={q}: row_states={len(states)} lists={total} "
              f"independent={independent} min_e_by_M={least_e}")

    # Una tabla latina con rectángulo completo y una coincidencia oculta.
    D = ((0, 2), (0, 2), (1,), (3,), (4,))
    P = [{x: (x+i) % 5 for x in range(5)} for i in range(5)]
    rectangles = hidden = 0
    for i, j in combinations(range(5), 2):
        for x, y in combinations(set(D[i]) & set(D[j]), 2):
            assert len({P[h][z] for h in (i, j) for z in (x, y)}) == 4
            rectangles += 1
        hidden += sum(P[i][y] == P[j][x] and y not in D[i] and x not in D[j]
                      for x in D[i] for y in D[j])
    assert rectangles and hidden
    print(f"Latin q=5: rainbow_rectangles={rectangles} hidden_swaps={hidden}")


class Field:
    """Aritmética módulo X^n + sum_j coeff[j] X^j en base p."""
    def __init__(self, p, coeff):
        n = len(coeff)
        self.q = p**n
        elems = self.elems = range(self.q)
        digits = [[x//p**j % p for j in range(n)] for x in elems]

        def encode(a):
            return sum((c % p)*p**j for j, c in enumerate(a))

        def multiply(a, b):
            c = [0]*(2*n-1)
            for i, j in product(range(n), repeat=2):
                c[i+j] += a[i]*b[j]
            for k in range(2*n-2, n-1, -1):
                for j, v in enumerate(coeff):
                    c[k-n+j] -= c[k]*v
            return encode(c[:n])

        self.add = [[encode(x+y for x, y in zip(a, b)) for b in digits] for a in digits]
        self.mul = [[multiply(a, b) for b in digits] for a in digits]
        self.neg = [row.index(0) for row in self.add]
        self.inv = [None] + [row.index(1) for row in self.mul[1:]]
        assert all(len(set(row)) == self.q for row in self.mul[1:])


def lifting():
    """Truncar en s^17 con s^p=t. El segundo test levanta Z^2+Z=y."""
    n = 17
    for p in (2, 3, 7):
        f = Field(p, (1, 1) if p == 2 else (1, 0))
        add, mul, neg = f.add, f.mul, f.neg

        def plus(a, b):
            return [add[x][y] for x, y in zip(a, b)]

        def times(a, b):
            c = [0]*n
            for j, x in enumerate(a):
                for k, y in enumerate(b[:n-j]):
                    c[j+k] = add[c[j+k]][mul[x][y]]
            return c

        def power_p(a):
            b = a
            for _ in range(p-1):
                b = times(b, a)
            return b

        lifted = outside = singular = 0
        for i, x in product(range(p), repeat=2):
            I, X = [i] + [0]*(n-1), [x] + [0]*(n-1)
            J, Y = I.copy(), X.copy()
            J[p] = Y[1] = 1
            assert plus(power_p(Y), I) == plus(power_p(X), J)
            roots = [z for z in f.elems if add[mul[z][z]][z] == x]
            assert roots and (len(roots) == 2 or p != 2)
            for z in roots:
                deriv = add[add[z][z]][1]
                if not deriv:
                    # El coeficiente lineal es 0 para todo candidato y debería ser 1.
                    assert all(mul[deriv][a] != Y[1] for a in f.elems)
                    singular += 1
                    continue
                R = [z] + [0]*(n-1)
                for k in range(1, n):
                    error = add[Y[k]][neg[times(R, R)[k]]]
                    R[k] = mul[error][f.inv[deriv]]
                assert plus(times(R, R), R) == Y
                other = [neg[c] for c in R]
                other[0] = add[other[0]][neg[1]]
                assert times(R, other) == [neg[c] for c in Y]
                assert (z >= p and other[0] >= p) == all(a >= p for a in roots)
                lifted += 1
                outside += z >= p
        print(f"series p={p}: crossings={p*p} simple_roots={lifted} "
              f"outside_base={outside} singular_obstructions={singular}")


def mixed_curves(f):
    """Dos clases de filas. La curva de la diagonal puede ser ligera o pesada."""
    q, K = f.q, f.elems
    add, mul, neg, inv = f.add, f.mul, f.neg, f.inv
    sq = [mul[x][x] for x in K]
    A = {add[sq[x]][x] for x in K}
    slope = [1 if i in A else i for i in K]
    P = [[add[mul[slope[i]][x]][sq[i]] for x in K] for i in K]
    assert all(len(set(row)) == q for row in P)
    inverse = [[row.index(z) for z in K] for row in P]

    def value(c, j):
        a, b, d = c
        return add[add[mul[a][sq[j]]][mul[b][j]]][d]

    vertices = range(q*q)
    N = []
    curves = defaultdict(list)
    names = []
    for u in vertices:
        i, x = divmod(u, q)
        y = [inverse[i][P[j][x]] for j in K]
        N.append(sum(1 << (j*q + y[j]) for j in K))
        a = inv[slope[i]]
        c0 = (a, 0, mul[a][add[x][neg[sq[i]]]])
        c1 = (a, mul[a][x], mul[a][neg[sq[i]]])
        assert all(value(c0 if j in A else c1, j) == y[j] for j in K)
        through = [c for c in sorted({c0, c1}) if value(c, i) == x
                   and sum(value(c, j) == y[j] for j in K) > 16]
        assert through
        names.append(through)
        for c in through:
            curves[c].append(u)
    assert all(N[u] >> u & 1 and N[u].bit_count() == q for u in vertices)
    assert all(N[j*q + inverse[i][P[j][x]]] >> (i*q + x) & 1
               for i, x, j in product(K, repeat=3))
    # Las dos gráficas cuadráticas dan un polinomio de grado cuatro.
    # Para estos ejemplos se usa el umbral b=4, verificado de forma directa.
    light = {c for c, us in curves.items() if len(us) <= 4}
    heavy = set(curves) - light
    assert light and heavy and all(4*len(curves[c]) >= q for c in heavy)
    names = [set(cs) & light for cs in names]
    E0 = []
    for u, cs in enumerate(names):
        mask = 0
        for c in cs:
            mask |= sum(1 << (j*q + value(c, j)) for j in K)
        E0.append(mask & N[u])
    asymmetric = maxco = shared = 0
    for u in vertices:
        if not names[u]:
            continue
        for j in K:
            i, x = divmod(u, q)
            v = j*q + inverse[i][P[j][x]]
            asymmetric += (E0[u] >> v & 1) and not (E0[v] >> u & 1)
        for v in range(u):
            if not names[v]:
                continue
            if not names[u].isdisjoint(names[v]):
                shared += 1
                continue
            co = (E0[u] & E0[v]).bit_count()
            assert co <= 2*len(names[u])*len(names[v])
            maxco = max(maxco, co)
    D = {i*q + x for i, x in product(K, repeat=2) if (17*i + 5*x + 3*i*x) % 11 < 5}

    def edges(U):
        mask = sum(1 << v for v in U)
        return sum((N[u] & mask).bit_count() for u in U)

    e = edges(D)
    inside = sum(edges(D.intersection(curves[c])) for c in heavy)
    assert inside <= 4*e
    # Prueba dependiente de cada lista. (j-a_C)(j-b_C)=0.
    removed = set()
    for c in heavy:
        us = curves[c]
        a, b = us[0]//q, us[-1]//q
        bad = {u for u in us if not mul[add[u//q][neg[a]]][add[u//q][neg[b]]]}
        assert len(bad) == 2
        removed.update(bad)
    assert len(removed) <= 2*len(heavy) and asymmetric > 0
    print(f"curves q={q}: light={len(light)} heavy={len(heavy)} "
          f"asymmetric_E0={asymmetric} shared_light={shared} max_other_codegree={maxco} "
          f"M={len(D)} e={e} sum_eC={inside} excluded={len(removed)}")


def paired_rows(q):
    """En las filas i y -i coincide toda la vecindad de (i,x) y (-i,x)."""
    rows_used = range(1, q)
    points = list(product(rows_used, range(q)))
    perms = {i: [(i*i*x + i**4) % q for x in range(q)] for i in rows_used}
    curves = defaultdict(list)
    N = {}
    for i, x in points:
        a = pow(i*i, -1, q)
        c = (a, a*x % q, -i*i % q)
        curves[c].append((i, x))
        y = [perms[i].index(perms[j][x]) for j in rows_used]
        assert y[i-1] == x and len(y) > 16
        assert all(y[j-1] == (c[0]*j**4 + c[1]*j*j + c[2]) % q for j in rows_used)
        N[i, x] = set(zip(rows_used, y))
    assert all(len(us) == 2 for us in curves.values())
    shared = maxco = 0
    for u, v in combinations(points, 2):
        i, x = u
        co = len(N[u] & N[v])
        if v == (q - i, x):
            assert co == q-1
            shared += 1
        else:
            assert co <= 4
            maxco = max(maxco, co)
    assert shared == len(curves)
    print(f"pairs q={q}: shared_light={shared} shared_codegree={q-1} max_other_codegree={maxco}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Hace falta ejecutar sin -O")
    all_walks()
    finite_selections()
    lifting()
    for field in (Field(37, (0,)), Field(7, (1, 0)), Field(2, (1, 1, 0, 0, 0, 0))):
        mixed_curves(field)
    for prime in (19, 23):
        paired_rows(prime)
