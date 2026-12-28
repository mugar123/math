"""Revisión independiente de giros y prismas, sin leer datos ni importar las notas.

Desde la raíz, python3 -B review/turns-check.py
Sólo biblioteca estándar. Se usan índices de celda xn+y, con n columnas.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt


if not __debug__:
    raise SystemExit("Ejecutar sin -O para habilitar las aserciones.")


# Datos de notes/probe-matchings.md y el ejemplo cíclico.
PERM = ("0123456789", "1876532904", "2754109368", "3249680571")
T10 = {10*x + int(y): i for i, p in enumerate(PERM) for x, y in enumerate(p)}
T7 = {7*x + (x+d) % 7: (d-x) % 7 for x, d in product(range(7), (0, 1, 2, 4))}
DIGON = {0: 0, 1: 1, 3: 1, 7: 0}
TRANSPOSE = {3*(p % 3)+p//3: c for p, c in DIGON.items()}


def proper(n, H):
    return (len({(p//n, c) for p, c in H.items()}) ==
            len({(p % n, c) for p, c in H.items()}) == len(H))


def mask(items):
    return sum(1 << x for x in items)


def bits(S):
    while S:
        b = S & -S
        yield b.bit_length()-1
        S ^= b


def norm2(values):
    return sum(v*v for v in values)


def linear(edges):
    for i, j in combinations(range(4), 2):
        assert len({(e[i], e[j]) for e in edges}) == len(edges)


def turns(m, n, H):
    """Recorrer la diagonal opuesta a las dos marcas, empezando por h."""
    E = []
    for h in sorted(H):
        x, y = divmod(h, n)
        for z in range(m*n):
            if z in H:
                continue
            u, v = divmod(z, n)
            e, f = x*n+v, u*n+y
            if e in H and H[e] == H.get(f):
                E.append((h, e, f, z))
    linear(E)
    return E


def analyze(m, n, H):
    """Calcular L por igualdad cruzada, tr(L^4) por vecinos comunes y patrones."""
    assert proper(n, H)
    cells = range(m*n)
    patterns, tags = Counter(), defaultdict(int)
    for h, i in H.items():
        tags[i] |= 1 << h
    L = [0]*(m*n)
    rainbow = True
    for p, q in product(cells, repeat=2):
        x, y = divmod(p, n)
        u, v = divmod(q, n)
        e, f = x*n+v, u*n+y
        if e not in H or f not in H:
            continue
        if H[e] == H[f]:
            L[p] |= 1 << q
        if p in H and q in H:
            a = H[p], H[e], H[f], H[q]
            patterns[a] += 1
            if x != u and y != v and len(set(a)) < 4:
                rainbow = False
    # Verificación directa de todos los operadores parciales, con colores cualesquiera.
    by_permutation = [0]*(m*n)
    for label in tags.values():
        perm = dict(divmod(i, n) for i in bits(label))
        inv = {y: x for x, y in perm.items()}
        for p in cells:
            x, y = divmod(p, n)
            if x in perm and y in inv:
                by_permutation[p] += 1 << (inv[y]*n+perm[x])
    assert L == by_permutation
    assert sum(v.bit_count() for v in L) == norm2(Counter(H.values()).values())
    tr = norm2((a & b).bit_count() for a, b in product(L, repeat=2))
    octa = norm2(patterns.values())
    assert tr == sum(v*patterns[a, c, b, d] for (a, b, c, d), v in patterns.items())
    assert tr <= octa
    A = mask(H)
    triangle = sum(len({c for q, c in H.items() if q//n == p//n} &
                       {c for q, c in H.items() if q % n == p % n}) for p in H)
    assert triangle == sum((v & A).bit_count() for v in L)
    prism = norm2((v & label).bit_count() for v in L for label in tags.values())
    assert prism**2 <= tr*norm2(Counter(H.values()).values())
    if rainbow:
        assert all((L[p] & A) == 1 << p for p in H)
        E = turns(m, n, H)
        assert triangle == len(H)+len(E)
        assert {(z, h) for h, e, f, z in E} == {
            (p, q) for p in cells if p not in H for q in bits(L[p] & A)}
        assert len(E) == len({(z, H[e]) for h, e, f, z in E})
        P = Counter((z, H[h]) for h, e, f, z in E)
        assert len(H) + norm2(P.values()) == prism
    return L, rainbow, tr, octa, prism


def prism_tests():
    # Cada G parcial con dos etiquetas es un par ordenado de máscaras disjuntas.
    G = [(a, b, a.bit_count()**2 + b.bit_count()**2)
         for a, b in product(range(64), repeat=2) if not a & b]
    assert len(G) == 3**6
    proper_count = rainbow_count = strict = checks = 0
    for labels in product(range(-1, 3), repeat=6):
        H = {p: c for p, c in enumerate(labels) if c >= 0}
        if not proper(3, H):
            continue
        L, rainbow, tr, octa, _ = analyze(2, 3, H)
        proper_count += 1
        rainbow_count += rainbow
        strict += tr < octa
        vectors = [tuple((a & S).bit_count() for a in L) for S in range(64)]
        square = [norm2(v) for v in vectors]
        # Escoger a posteriori la mejor lista de una etiqueta por celda.
        # Probar también el traslado a parejas filtrando G a las fuentes activas.
        if rainbow:
            E = turns(2, 3, H)
            for S in range(64):
                for z in range(6):
                    if z not in H:
                        assert vectors[S & mask(H)][z] == sum(
                            z == hole and (S >> h) & 1 for h, _, _, hole in E)
        for a, b, D in G:
            collisions = square[a]+square[b]
            assert collisions**2 <= tr*D
            captured = sum(max(x, y) for x, y in zip(vectors[a], vectors[b]))
            assert captured**2 <= 6*collisions
            checks += 1
    print("Tablas 2×3 propias, arcoíris, traza estricta, pares con G libre de dos etiquetas")
    print(proper_count, rainbow_count, strict, checks)
    for n, H in [(3, DIGON), (3, TRANSPOSE), (7, T7), (10, T10)]:
        _, rainbow, tr, octa, prism = analyze(n, n, H)
        assert rainbow
        if n == 7:
            assert (tr, octa, prism) == (448, 532, 70)
        print("Orden, marcas, giros, traza, octaedros, prismas", n, len(H),
              len(turns(n, n, H)), tr, octa, prism)


def check_family(n, H, family):
    assert set(family) <= set(turns(n, n, H))
    assert all(len({q[i] for q in family}) == len(family) for i in range(4))
    changed = {h: H[e] for h, e, f, z in family}
    assert proper(n, changed) and all(changed[h] != H[h] for h in changed)
    for proj, slot in [(lambda p: p//n, 2), (lambda p: p % n, 1)]:
        holes = Counter(proj(q[-1]) for q in family)
        assert holes == Counter(proj(q[slot]) for q in family)
        assert holes <= Counter(proj(p) for p in H)
        assert sum((Counter(proj(p) for p in H)-holes).values()) == len(H)-len(family)
    for i, j in [(0, 1), (0, 2), (1, 2)]:
        arrows = {q[i]: q[j] for q in family}
        assert len(arrows) == len(set(arrows.values())) == len(family)
        assert all(x != y for x, y in arrows.items())
        if i == 1:
            assert not any(arrows.get(y) == x for x, y in arrows.items())
    return tuple(any((q[i], q[0]) in {(t[0], t[i]) for t in family} for q in family)
                 for i in (1, 2))


def incidence(n, H):
    # Numeración por papel, incluidos todos los vértices aislados.
    return [[i*n*n + x for x in range(n*n) if (x in H) == (i < 3)]
            for i in range(4)]


def numbered(n, edges):
    return [tuple(i*n*n + x for i, x in enumerate(e)) for e in edges]


def regularize(n, H, omit):
    vertices = sum(incidence(n, H), [])
    edges = [e for j, e in enumerate(numbered(n, turns(n, n, H))) if j % omit]
    deg = Counter(v for e in edges for v in e)
    delta = max(deg.values(), default=0)+1
    prime = next(p for p in (13, 17, 19, 23, 29, 31) if p > 3*delta+3)
    lifted = [tuple((a, b, v) for v in e)
              for a, b in product(range(4), range(prime)) for e in edges]
    for v in vertices:
        for j, b in product(range(delta-deg[v]), range(prime)):
            slope = (j+v) % prime
            lifted.append(tuple((a, (a*slope+b) % prime, v) for a in range(4)))
    loads = Counter(v for e in lifted for v in e)
    assert len(loads) == 4*prime*len(vertices) and set(loads.values()) == {delta}
    assert len({tuple(sorted(pair)) for e in lifted for pair in combinations(e, 2)}) == 6*len(lifted)
    return len(lifted), len(vertices)-len(deg)


def simplex(vertices, edges):
    """Símplex exacto con regla de Bland y pivote de Bareiss, sin certificado previo."""
    d = len(edges)
    rows = [[int(v in e) for e in edges]+[1] for v in vertices]
    basic, free = list(range(d, d+len(rows))), list(range(d))
    rows.append([-1]*d+[0])
    den = 1
    pivots = 0
    while True:
        j = min((h for h in range(d) if rows[-1][h] < 0),
                key=lambda h: free[h], default=None)
        if j is None:
            break
        r = min((i for i in range(len(basic)) if rows[i][j] > 0),
                key=lambda i: (Q(rows[i][-1], rows[i][j]), basic[i]))
        pivot = rows[r]
        p = pivot[j]
        for i, old in enumerate(rows):
            if i == r or (old[j] == 0 and p == den):
                continue
            c = old[j]
            new = []
            for u, v in zip(old, pivot):
                q, mod = divmod(p*u-c*v, den)
                assert mod == 0
                new.append(q)
            new[j] = -c
            rows[i] = new
        pivot[j], den = den, p
        free[j], basic[r] = basic[r], free[j]
        pivots += 1
    # Sólo este par de testigos, validado sobre la incidencia inicial, acredita el valor.
    var = dict(zip(basic, (row[-1] for row in rows)))
    price = dict(zip(free, rows[-1]))
    x = [var.get(j, 0) for j in range(d)]
    y = {v: price.get(d+i, 0) for i, v in enumerate(vertices)}
    assert den > 0 and min(x) >= 0 and min(y.values()) >= 0
    assert max(sum(w for e, w in zip(edges, x) if v in e) for v in vertices) <= den
    assert all(sum(y[v] for v in e) >= den for e in edges)
    assert rows[-1][-1] == sum(x) == sum(y.values())
    return Q(sum(x), den), pivots


def exclude38(parts, edges):
    """Bifurcar en todas las aristas de un vértice o dejarlo sin cubrir."""
    incident = {v: mask(j for j, e in enumerate(edges) if v in e)
                for v in sum(parts, [])}
    conflicts = []
    for h, e, f, z in edges:
        conflicts.append(incident[h] | incident[e] | incident[f] | incident[z])
    used = list(map(mask, edges))
    role = list(map(mask, parts))
    nodes = 0

    def search(vertices, available, target):
        nonlocal nodes
        nodes += 1
        if not target:
            return True
        sizes = []
        best = len(edges)+1
        for i, subset in enumerate(role):
            current = vertices & subset
            for v in bits(current):
                options = available & incident[v]
                if not options:
                    current ^= 1 << v
                    vertices ^= 1 << v
                elif i < 3 and options.bit_count() < best:
                    best = options.bit_count()
                    chosen = (v, i, options)
            sizes.append(current.bit_count())
            if sizes[-1] < target:
                return False
        v, i, options = chosen
        for j in bits(options):
            assert (used[j] & vertices) == used[j]
            if search(vertices ^ used[j], available & ~conflicts[j], target-1):
                return True
        return (sizes[i] > target and
                search(vertices ^ (1 << v), available ^ options, target))

    assert not search(sum(role), (1 << len(edges))-1, 38)
    return nodes


def matching_tests():
    for H, digons in [(DIGON, (True, False)), (TRANSPOSE, (False, True))]:
        E = turns(3, 3, H)
        assert len(E) == 2 and check_family(3, H, E) == digons
    print("Digones de fila y de columna comprobados, sin digón de color.")
    runs = [regularize(n, H, omit) for n, H in ((7, T7), (10, T10)) for omit in (1, 2, 5)]
    print("Regularizaciones, aristas totales, aislados originales",
          len(runs), sum(t for t, _ in runs), sum(v for _, v in runs))
    assert len(T10) == 40
    turns10 = turns(10, 10, T10)
    E = numbered(10, turns10)
    parts = incidence(10, T10)
    V = sum(parts, [])
    assert len(E) == 120 and len(V) == 180
    assert set(V).difference(*E) == {365}
    optimum, iterations = simplex(V, E)
    assert optimum == Q(49201, 1231) < 40
    print("Óptimo fraccionario, pivotes", optimum, iterations)
    # Testigo hallado recorriendo las ramas para 37. Se identifican h y su hueco.
    witness = [
        (0, 63), (1, 42), (2, 20), (3, 51), (11, 92), (12, 7), (17, 28),
        (18, 81), (22, 67), (25, 52), (27, 84), (33, 74), (34, 96), (36, 49),
        (39, 93), (41, 5), (44, 31), (45, 76), (46, 64), (50, 83), (53, 8),
        (58, 90), (60, 6), (62, 10), (66, 89), (69, 72), (73, 37), (75, 23),
        (79, 35), (80, 56), (86, 30), (87, 78), (88, 57), (91, 19), (94, 21),
        (98, 14), (99, 68)]
    family = [t for t in turns10 if (t[0], t[3]) in witness]
    assert len(family) == 37
    check_family(10, T10, family)
    print("Óptimo entero, nodos para excluir 38", len(family), exclude38(parts, E))


def project(n, partition, F):
    avg = [0]*(n*n)
    for S, y in product(partition, range(n)):
        value = sum((F[x*n+y] for x in S), Q(0))/len(S)
        for x in S:
            avg[x*n+y] = value
    return avg


def energy(n, H, k, r, seed, totals):
    """Cinco pruebas simultáneas. r es el inverso de nu y tau, con C=1."""
    N, nu, L = n*n, Q(1, r), r*r-r
    rho = nu/(L*k)
    board = range(N)
    A = [int(p in H) for p in board]
    ones = [1]*N
    chi = {p: (p//n + 3*(p % n)+seed*(p//n)*(p % n)) % k for p in H}

    def prices(j):
        return [Q((p*p + (seed+j+1)*(p+3*j)+31) % 211, 1055) *
                (A[p] if j < 3 else Q(len(H)*(1-A[p]), N)) for p in board]

    a, b, c, g = map(prices, range(4))
    B = sum(map(sum, (a, b, c, g)))
    assert B <= len(H)
    tests = [(A, ones, ones), (a, ones, ones), (A, b, ones),
             (A, ones, c), (g, ones, ones)]
    pairs = {(e, f): (h, z) for h, e, f, z in turns(n, n, H) if chi[e] == chi[f]}
    xi = {(e, f): max(0, 1-a[h]-b[e]-c[f]-g[z]) for (e, f), (h, z) in pairs.items()}
    partition = [tuple(range(n))]
    while True:
        totals["tests"] += 5
        K = len(partition)
        owner = {x: S for S in partition for x in S}
        averages = [project(n, partition, F) for F, _, _ in tests]
        d = averages[0]
        groups = defaultdict(list)
        for p in H:
            if d[p] < nu:
                totals["low"] += 1
                continue
            beta = Q(min(int(d[p]*r*r), r*r-1), r*r)
            assert nu <= beta <= d[p] <= (1+nu)*beta
            groups[owner[p//n], H[p], chi[p], beta].append(p)
        weights, keep = [], {}
        for group, M in groups.items():
            S, colour, _, beta = group
            if len(M) < rho*len(S):
                continue
            w = 1/(len(M)*beta)
            for e in M:
                keep[colour, e//n] = (group, e)
                for f in M:
                    h, z = (e//n)*n + f % n, (f//n)*n + e % n
                    assert A[h] <= (a[h]+A[h]*(b[e]+c[f])+g[z] +
                                    xi.get((e, f), 0)+(e == f))
                    assert w*nu*rho*len(S) <= 1
                    weights.append((h, e, f, z, w))
        assert len(H)-len(keep) <= 2*nu*N
        assert sum(g[z]*w for h, e, f, z, w in weights) == sum(
            g[h]*w for h, e, f, z, w in weights)
        # Ensayar todo umbral posible, incluidos los que suprimen clases no vacías.
        for t in range(1, n+2):
            lost = sum(w for _, e, _, _, w in weights if len(owner[e//n]) < t)
            assert lost <= K*t*n/nu
        failed = None
        for j, (F, left, right) in enumerate(tests):
            matrices = defaultdict(Counter)
            W = Counter()
            for h, e, f, z, w in weights:
                amount = w*left[e]*right[f]
                W[h] += amount
                matrices[H[e]][h] += amount
            assert max(W.values(), default=0) <= 1/(rho*nu)
            assert all(norm2(V.values()) <= K*L*k/nu**2 for V in matrices.values())
            projected = sum(v*averages[j][p] for p, v in W.items())
            if j == 0:
                assert projected >= len(keep)
            else:
                assert projected <= (1+nu)*sum((a, b, c, g)[j-1])
            actual = sum(v*F[p] for p, v in W.items())
            if abs(projected-actual) > nu*N:
                failed = (j, matrices)
        if failed is None:
            sigma = nu**2/K  # K actual en esta instancia, sólo para los controles finitos.
            D = 1/(nu*rho*sigma)
            good = [(h, e, f, z, w) for h, e, f, z, w in weights
                    if len(owner[e//n]) >= sigma*n]
            lhs = sum(w*A[h] for h, _, _, _, w in good)
            assert all(w <= D/n for _, _, _, _, w in good)
            assert len(H)-4*nu*N <= lhs
            assert lhs <= (1+nu)*B + 4*nu*N + D*n + D*sum(xi.values())/n
            return
        j, fixed = failed
        F, left, _ = tests[j]
        threshold = (nu*rho*nu/2)**2*N
        Qpart, Fq = partition, averages[j]
        while norm2(u-v for u, v in zip(Fq, averages[j])) <= threshold:
            # La matriz sigue siendo la de la partición de partida.
            totals["refinements"] += 1
            correlations = {i: abs(sum((F[p]-Fq[p])*w for p, w in V.items()))
                            for i, V in fixed.items()}
            i = max(correlations, key=correlations.get)
            assert correlations[i] > nu*n/2
            nextpart = []
            for R in Qpart:
                pieces = defaultdict(list)
                for x in R:
                    key = None
                    if (i, x) in keep:
                        group, e = keep[i, x]
                        # floor(b/lambda) sin formar radicales de punto flotante.
                        square = (4*left[e]/nu**2)**2*K*L*k
                        level = isqrt(int(square))
                        assert level**2 <= square < (level+1)**2
                        key = group, level
                    pieces[key].append(x)
                nextpart.extend(tuple(piece) for piece in pieces.values())
            nextF = project(n, nextpart, F)
            gain = norm2(nextF)-norm2(Fq)
            assert gain == norm2(u-v for u, v in zip(nextF, Fq))
            assert gain >= nu**4*N/(16*K*L*k) and len(nextpart) > len(Qpart)
            Qpart, Fq = nextpart, nextF
        assert norm2(Fq)-norm2(averages[j]) > threshold
        partition = Qpart


def energy_tests():
    totals = Counter()
    cases = [(3, DIGON), (3, TRANSPOSE), (7, T7), (10, T10), (7, {}),
             (17, {17*(p//7)+p % 7: c for p, c in T7.items() if p in (0, 1, 2, 4)})]
    for (n, H), k, seed in product(cases, (1, 2), range(6)):
        sub = {p: t for p, t in H.items() if seed < 2 or (p*seed + t + seed) % 7}
        energy(n, sub, k, (12, 31)[seed % 2], seed, totals)
        totals["cases"] += 1
    assert totals["refinements"] > 0 and totals["low"] > 0
    print("Tablas con tipos y precios, pruebas de energía, refinamientos, omisiones por densidad")
    print(totals["cases"], totals["tests"], totals["refinements"], totals["low"])


def reduction_tests():
    # Simetrizar ambas orientaciones de cada arista. El 4-ciclo admite cuerdas.
    links = list(combinations(range(4), 2))
    cycles = [(0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3)]
    passed = improper = 0
    for colours in product(range(-1, 4), repeat=6):
        T = {4*x+y: j for (a, b), j in zip(links, colours) if j >= 0
             for x, y in [(a, b), (b, a)]}
        for cycle in cycles:
            pattern = [T.get(4*x+y) for x, y in zip(cycle, cycle[1:]+cycle[:1])]
            if None not in pattern and len(set(pattern)) < 4:
                break
        else:
            passed += 1
            improper += not proper(4, T)
            conflicts = {p: {q for q in T if p != q and T[p] == T[q] and
                             (p//4 == q//4 or p % 4 == q % 4)} for p in T}
            degree = sum(map(len, conflicts.values()))
            assert degree <= 24
            unvisited, H = set(T), {}
            while unvisited:
                p = min(unvisited, key=lambda x: (len(conflicts[x] & unvisited), x))
                H[p] = T[p]
                unvisited -= conflicts[p] | {p}
            assert len(H)*(len(T)+degree) >= len(T)**2
            assert proper(4, H)
            for x, u in combinations(range(4), 2):
                for y, v in combinations(range(4), 2):
                    a = [H.get(4*i+j) for i in (x, u) for j in (y, v)]
                    assert None in a or len(set(a)) == 4
    print("Grafos de cuatro vértices admisibles, de ellos impropios", passed, improper)


if __name__ == "__main__":
    reduction_tests()
    prism_tests()
    energy_tests()
    matching_tests()
