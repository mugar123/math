#!/usr/bin/env python3
"""Revisión independiente del 810. Sólo enteros, fracciones y biblioteca estándar."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, prod


def diamonds():
    # s r s^{-1}=r^{-1}, s²=r^(2b), forma normal r^i s^j.
    def small(b):
        return lambda x, y: (4 * ((x // 4) ^ (y // 4))
                             + (x + (-1)**(x // 4) * y + 2*b*(x//4)*(y//4)) % 4)

    def upper(x, y):
        a, b, c = x % 3, x // 3 % 3, x // 9
        h, k, l = y % 3, y // 3 % 3, y // 9
        return (a+h) % 3 + 3*((b+k) % 3) + 9*((c+l+a*k) % 3)

    for label, n, mul in [('D8', 8, small(0)), ('Q8', 8, small(1)),
                          ('UT3(F3)', 27, upper)]:
        group = range(n)
        inv = [next(j for j in group if mul(i, j) == mul(j, i) == 0) for i in group]
        assert all(mul(i, 0) == mul(0, i) == i for i in group)
        assert all(mul(i, mul(j, k)) == mul(mul(i, j), k)
                   for i, j, k in product(group, repeat=3))

        def diff(i, j):
            return mul(inv[i], j)

        # Despejar y directamente de la primera identidad. Para todo x,u,v
        # existen b=x,c=1,b'=u,c'=x^(-1)v. Contamos además los casos
        # en que la igualdad inversa falla si se permutan sus factores.
        bad = distinct = 0
        for x, u, v in product(group, repeat=3):
            y = mul(u, diff(x, v))
            assert diff(x, y) == mul(diff(x, u), diff(x, v))
            assert diff(y, x) == mul(diff(y, v), diff(y, u))
            distinct += len({x, u, v, y}) == 4
            bad += diff(y, x) != mul(diff(y, u), diff(y, v))
        assert bad > 0
        print('Diamantes', label, 'ternas', n**3, 'no degeneradas', distinct,
              'fallos con factores cambiados', bad)
        if n != 8:
            continue
        # En D=G, buscar el mínimo de parejas recíprocas no ordenadas
        # sobre TODAS las pinturas binarias independientes en los orígenes.
        # Una lista de buenos que contiene otra se puede descartar.
        options = set()
        for colours in product(range(2), repeat=n-1):
            c = (-1,) + colours
            options.add(frozenset(mul(g, h) for g, h in product(range(1, n), repeat=2)
                                  if c[g] == c[h] == c[mul(g, h)]))
        minima = sorted((v for v in options if not any(w < v for w in options)),
                        key=lambda v: (len(v), tuple(sorted(v))))
        targets = [[sum(1 << mul(x, g) for g in v) for v in minima] for x in group]
        best = comb(n, 2) + 1

        def branch(previous, count):
            nonlocal best
            x = len(previous)
            if x == n:
                best = min(best, count)
                return
            incoming = sum(1 << y for y, row in enumerate(previous) if row & (1 << x))
            for row in targets[x]:
                new_count = count + (incoming & row).bit_count()
                if new_count < best:
                    branch(previous + [row], new_count)

        branch([], 0)
        print('Pinturas binarias', label, 'mínimos locales', len(minima),
              'mínimo de parejas recíprocas', best)

    # Las parejas de [6] representan intervalos no vacíos de [5].
    edges = list(combinations(range(6), 2))
    triangles = [sum(1 << edges.index(e) for e in combinations(t, 2))
                 for t in combinations(range(6), 3)]
    hist = Counter(sum((a & b) in (0, b) for b in triangles) for a in range(1 << len(edges)))
    assert min(hist) == 2 and max(hist) == 20
    print('Intervalos, pinturas de K6 por número de triángulos', sorted(hist.items()))


def determinant(matrix):
    """Eliminación de Bareiss con pivote por filas. El menor vacío da 1."""
    m = [row[:] for row in matrix]
    sign = divisor = 1
    for j in range(len(m)):
        row = next((i for i in range(j, len(m)) if m[i][j]), None)
        if row is None:
            return 0
        if row != j:
            m[j], m[row] = m[row], m[j]
            sign *= -1
        pivot = m[j][j]
        for i in range(j+1, len(m)):
            for k in range(j+1, len(m)):
                a = m[i][k] * pivot - m[i][j] * m[j][k]
                m[i][k], rem = divmod(a, divisor)
                assert rem == 0
        divisor = pivot
    return sign * divisor


def cycles(u):
    free = set(range(len(u)))
    blocks = []
    while free:
        i = min(free)
        block = []
        while i in free:
            free.remove(i)
            block.append(i)
            i = u[i]
        blocks.append(frozenset(block))
    return tuple(blocks)


def rank(rows):
    # Eliminación sobre Q usando pivotes enteros primitivos.
    echelon = {}
    for v in rows:
        while any(v):
            j = next(j for j, x in enumerate(v) if x)
            if j not in echelon:
                g = gcd(*v)
                echelon[j] = [x // g for x in v]
                break
            w = echelon[j]
            v = [w[j]*a-v[j]*b for a, b in zip(v, w)]
    return len(echelon)


def cycle_certificates():
    tested = 0
    for n in range(1, 8):
        for u in permutations(range(n)):
            expected = int(len(cycles(u)) == 1)
            for skip in range(n):
                keep = [i for i in range(n) if i != skip]
                minor = [[int(i == j)-int(i == u[j]) for j in keep] for i in keep]
                assert determinant(minor) == expected
                tested += 1
    print('Menores principales comprobados hasta grado 7', tested)
    for n in range(2, 6):
        p = list(permutations(range(n)))
        # Cada pareja (g,h) determina sus bloques y las imágenes de éstos.
        # Normalizamos por el mínimo de cada bloque del dominio.
        lookup = {}
        rectangles = defaultdict(set)
        for g, h in product(p, repeat=2):
            u = tuple(g.index(j) for j in h)
            blocks = cycles(u)
            images = tuple(frozenset(g[i] for i in b) for b in blocks)
            rectangles[blocks, images].add((g, h))
            lookup[g, h] = tuple(sorted(map(len, blocks)))
        maximum = 0
        for (blocks, images), allowed in rectangles.items():
            lines = [g for g in p if all(frozenset(g[i] for i in b) == c
                                         for b, c in zip(blocks, images))]
            wanted = tuple(sorted(map(len, blocks)))
            assert len(lines) == prod(factorial(k) for k in wanted)
            assert len(allowed) == len(lines) * prod(factorial(k-1) for k in wanted)
            mat = [[int((g, h) in allowed) for h in lines] for g in lines]
            for i, j in product(range(len(lines)), repeat=2):
                # El tipo coincide dentro del rectángulo si y sólo si
                # cada uno de los bloques lleva exactamente un ciclo.
                assert mat[i][j] == (lookup[lines[i], lines[j]] == wanted)
            r = rank(mat)
            assert r <= prod(comb(2*k, k-1) for k in wanted)
            maximum = max(maximum, r)
        assert sum(map(len, rectangles.values())) == len(p)**2
        print('Ciclos S'+str(n), 'parejas', len(p)**2,
              'certificados sin reordenar bloques', len(rectangles), 'rango máximo', maximum)


def translate(n, X, Y):
    assert len(set(X)) == len(set(Y)) == len(X) == len(Y)
    lists = [tuple(((x+i) % n, (y+i) % n) for x, y in zip(X, Y)) for i in range(n)]
    table = {e: i for i, marks in enumerate(lists) for e in marks}
    assert len(table) == n * len(X)
    return table, lists


def rainbow(n, table):
    for i in (0, 1):
        if len({(e[i], c) for e, c in table.items()}) != len(table):
            return False
    # Revisar las cuatro esquinas de cada rectángulo completo, sin
    # presuponer la equivalencia con la prohibición de cruces opuestos.
    for x, u in combinations(range(n), 2):
        both = [y for y in range(n) if (x, y) in table and (u, y) in table]
        for v, y in combinations(both, 2):
            if len({table[r, s] for r in (x, u) for s in (v, y)}) != 4:
                return False
    return True


def swap(e, f):
    return e[0], f[1]


def all_turns(table):
    return [(e, f, swap(e, f), swap(f, e)) for e, f in permutations(table, 2)
            if table[e] == table[f] and swap(e, f) in table]


def find_twelve():
    # Resolver el problema de diferencias de la cobertura exacta de orden 12.
    # Trasladar la primera pareja al origen, buscar por orden lexicográfico.
    for rows in permutations(range(1, 12), 3):
        X = (0,) + rows
        for cols in permutations(range(1, 12), 3):
            Y = (0,) + cols
            A = {(y-x) % 12 for x, y in zip(X, Y)}
            if len(A) != 4 or {(Y[(i+1) % 4]-X[i]) % 12 for i in range(4)} != A:
                continue
            if len({(Y[j]-X[i]) % 12 for i, j in permutations(range(4), 2)}) == 12:
                return X, Y
    raise AssertionError('No se encontró un mosaico de orden 12')


def find_seven():
    # La suma nula requiere Y=5X. Recuperamos el testigo de la lista de huecos.
    solutions = []
    for rows in permutations(range(1, 7), 2):
        X = (0,) + rows
        Y = tuple(5*x % 7 for x in X)
        differences = [{(Y[(a+j) % 3]-X[a]) % 7 for a in range(3)} for j in range(3)]
        if differences[0] == differences[1] and differences[2] == {2, 4, 5}:
            solutions.append((X, Y))
    assert len(solutions) == 1
    return solutions[0]


def powers(n, X, Y, modular):
    table, lists = translate(n, X, Y)
    assert rainbow(n, table)
    m = len(X)
    b = (m-1)//2
    marked = set(table)
    successor = {e: f for marks in lists for e, f in zip(marks, marks[1:]+marks[:1])}
    inv = {f: e for e, f in successor.items()}
    assert set(inv) == marked and len(inv) == len(successor)
    acts = [dict(zip(table, table))]
    for _ in range(m):
        acts.append({e: successor[acts[-1][e]] for e in table})
    assert acts[0] == acts[-1]
    assert all(acts[i][acts[j][e]] == acts[(i+j) % m][e] for e in table
               for i, j in product(range(m), repeat=2))
    H = {swap(e, inv[e]) for e in table}
    assert len(H) == len(table) and H.isdisjoint(marked)
    for j in range(1, b+1):
        hor = {e: swap(e, acts[j][e]) for e in table}
        ver = {hor[e]: acts[j][e] for e in table}
        assert set(hor.values()) == set(ver.values()) == set(ver) == marked
        assert all(e[0] == hor[e][0] and e[1] == ver[e][1]
                   and ver[hor[e]] == acts[j][e] for e in table)
        assert {swap(e, acts[-j-1][e]) for e in table} == H
        assert {swap(acts[j][e], e) for e in table} == H
    # Usar cada marca como h_00. Verificar todas las proyecciones de
    # todas las listas en la variante que prescinde de las clases.
    for i, j in product(range(m), repeat=2):
        images = {swap(acts[i][e], acts[j][e]) for e in table}
        assert images == (marked if (j-i) % m <= b else H)
    # En estos ejemplos no hay partición de error cero para phi(i,j)=i.
    # Las filas de cada color son distintas y cubren todas las parejas.
    assert {frozenset((e[0], f[0])) for marks in lists for e, f in combinations(marks, 2)
            } == {frozenset(pair) for pair in combinations(range(n), 2)}
    for row in range(n):
        active = {e for e in table if e[0] == row}
        forced = {(e, swap(e, f)) for e, f in permutations(table, 2) if e in active
                  and table[e] == table[f] and swap(e, f) in active}
        reach = {min(active)}
        for _ in range(m):
            reach |= {u for u, v in forced if v in reach} | {v for u, v in forced if u in reach}
        assert reach == active
    diffs = sorted({(y-x) % n for x, y in H})
    print('Potencias', n, 'X', X, 'Y', Y, 'proyecciones', m*m,
          'tamaño', len(table), 'diferencias de huecos', diffs)
    family = [(e, f, swap(e, f), swap(f, e)) for e, f in successor.items()]
    if modular:
        row = list(range(n))
        col = [((4 if n == 7 else 9)*y) % n for y in range(n)]
        colour = [((2 if n == 7 else 1)*i) % n for i in range(n)]
        sums = {e: row[e[0]] + col[e[1]] + colour[i] for e, i in table.items()}
        assert all(s % n == 0 for s in sums.values())
        counts = Counter()
        equal = 0
        for e, f, h, hole in family:
            dif = {(e[0]-f[0]) % n, (col[f[1]]-col[e[1]]) % n,
                   (colour[table[e]]-colour[table[h]]) % n}
            assert len(dif) == 1 and 0 not in dif
            counts[dif.pop()] += 1
            equal += sums[e] == sums[h] == sums[f]
        assert equal == {7: 8, 11: 26}[n]
        print('Diferencias modulares', n, sorted(counts.items()), 'igualdades reales', equal)
    return table, family


def mosaics(n, X, Y):
    table, lists = translate(n, X, Y)
    assert rainbow(n, table)
    m = len(X)
    B = {tuple(sorted((i, (i+1) % m))) for i in range(m)}
    B |= {(0, 2), (1, 3)} if n == 12 else {(0, 3), (1, 5), (2, 4)}
    used = Counter()
    extra = set() if n == 12 else {(2, 5), (3, 5)}
    family = []
    for marks in lists:
        arcs = {(i, j) for i, j in permutations(range(m), 2) if swap(marks[i], marks[j]) in table}
        assert arcs == {(i, (i+1) % m) for i in range(m)} | extra
        for i, j in B:
            used[swap(marks[i], marks[j])] += 1
            used[swap(marks[j], marks[i])] += 1
        for e, f in zip(marks, marks[1:]+marks[:1]):
            family.append((e, f, swap(e, f), swap(f, e)))
    assert len(used) == n*n and set(used.values()) == {1}
    recoloured = {h: table[e] for e, f, h, hole in family}
    print('Mosaico', n, 'X', X, 'Y', Y, 'cobertura', len(used),
          'arcos adicionales', sorted(extra), 'recoloración arcoíris', rainbow(n, recoloured))
    return table, family


def rooted_counts(s, m, numerator, denominator):
    """Compara el segundo momento en todos los grafos con el pegado de inyecciones."""
    p = F(numerator, denominator)
    weights = {1: numerator, -1: numerator, 0: denominator-2*numerator}
    states = [v for v in weights if weights[v]]
    edges = list(combinations(range(s), 2))
    k = comb(m, 2)
    rules = {}
    for i, j in combinations(range(m), 2):
        rules[i, j] = 1 if j == i+1 else -1 if i == 0 and j == m-1 else int(len(states) == 2)
    PF = prod(F(weights[v], denominator) for v in rules.values())
    maps = []
    for path in permutations(range(s), m):
        req = {}
        for (i, j), v in rules.items():
            a, b = path[i], path[j]
            req[edges.index((min(a, b), max(a, b)))] = v if a < b else -v
        maps.append((path, req))

    def joint(u, v):
        if any(u[i] != v[i] for i in u.keys() & v.keys()):
            return F(0)
        return prod(F(weights[t], denominator) for t in (u | v).values())

    total = denominator**len(edges)
    by_vertex = [0, 0]
    by_pair = [0, 0]
    successes = 0
    for graph in product(states, repeat=len(edges)):
        prob = prod(weights[v] for v in graph)
        hits = [path for path, req in maps if all(graph[i] == v for i, v in req.items())]
        successes += len(hits)
        count = sum(path[0] == 0 for path in hits)
        count2 = sum(path[:2] == (0, 1) for path in hits)
        by_vertex[0] += prob * count
        by_vertex[1] += prob * count**2
        by_pair[0] += prob * count2
        by_pair[1] += prob * count2**2

        # Comprobar además, grafo por grafo, las cuatro sustituciones
        # de patrones que justifican las medidas L² de (6).
        if s == 4:
            ar = {(i, j): v for (i, j), v in zip(edges, graph)}
            ar.update({(j, i): -v for (i, j), v in zip(edges, graph)})
            cut = 0
            for state in states:
                matrix = [[denominator*int(ar.get((i, j)) == state)-weights[state]
                           for j in range(s)] for i in range(s)]
                for mask in range(1, 1 << s):
                    cols = [sum(a for i, a in enumerate(col) if (mask >> i) & 1)
                            for col in zip(*matrix)]
                    cut = max(cut, sum(max(0, v) for v in cols), -sum(min(0, v) for v in cols))
            error = F(cut, denominator*s*s)
            assert abs(F(len(hits), s**m)-PF) <= k * error
            for i in range(m):
                counts = Counter(path[i] for path in hits)
                assert abs(F(sum(r*r for r in counts.values()), s**(2*m-1))-PF**2) <= 2*k*error
            for (i, j), v in rules.items():
                counts = Counter((path[i], path[j]) for path in hits)
                assert all(ar[x] == v for x in counts)
                second = F(sum(r*r for r in counts.values()), s**(2*m-2))
                assert abs(second-PF**2/F(weights[v], denominator)) <= (2*k-1)*error
    for roots, agg in [(1, by_vertex), (2, by_pair)]:
        pinned = [req for path, req in maps if path[:roots] == tuple(range(roots))]
        assert F(agg[0], total) == len(pinned) * PF
        assert F(agg[1], total) == sum(joint(u, v) for u, v in product(pinned, repeat=2))
    print('Patrones', s, m, 'p', p, 'grafos', len(states)**len(edges),
          'inyecciones', successes, 'segundos momentos',
          F(by_vertex[1], total), F(by_pair[1], total))


def class_moments(table):
    # Todas las copias del triángulo cíclico en la tabla de orden once.
    # Agrupar las parejas por el conjunto de sus papeles comunes y
    # condicionar el índice de una casilla con el mismo papel.
    colours = defaultdict(list)
    for cell, colour in table.items():
        colours[colour].append(cell)
    incidences = defaultdict(list)
    for palette in colours.values():
        for choice in permutations(palette, 3):
            if not all(swap(choice[i], choice[(i+1) % 3]) in table for i in range(3)):
                continue
            coords = {swap(a, b): (i, j)
                      for i, a in enumerate(choice) for j, b in enumerate(choice)}
            assert len(coords) == 9
            for h, ij in coords.items():
                incidences[h, ij].append(coords)
    patterns = Counter()
    for (h, ij), choices in incidences.items():
        for left, right in combinations(choices, 2):
            overlap = (left.keys() & right.keys()) - {h}
            patterns[tuple(sorted((left[x], right[x]) for x in overlap))] += 1
    hist = Counter()
    for off_diagonal in product(range(3), repeat=6):
        labels = dict(zip(permutations(range(3), 2), off_diagonal))
        labels.update({(a, a): a for a in range(3)})
        for common, multiplicity in patterns.items():
            # Los restantes índices exclusivos dan 3^(-8+len(common))
            # para cada lista. Enumerar los compartidos aún sin decidir.
            counts = [0, 0, 0]
            for word in product(range(3), repeat=len(common)):
                good_l = all(labels[l] == v for v, (l, r) in zip(word, common))
                good_r = all(labels[r] == v for v, (l, r) in zip(word, common))
                counts[0] += good_l
                counts[1] += good_r
                counts[2] += good_l and good_r
            assert counts[:2] == [1, 1]
            moment = 3**len(common)*counts[2]
            assert moment == (3**len(common) if all(labels[l] == labels[r] for l, r in common) else 0)
            hist[moment] += multiplicity
    print('Etiquetado del torneo, momentos conjuntos condicionales', sorted(hist.items()))


def codegrees(n, t):
    # Relajar el torneo por completo y usar todas las diagonales posibles
    # de la tabla latina y−x. En cada pareja de papeles contar por casillas.
    choices = [(rows, tuple((i+x) % n for x in rows))
               for i in range(n) for rows in permutations(range(n), t)]
    maxima = Counter()
    for (a, b), (c, d) in combinations(product(range(t), repeat=2), 2):
        k = len({a, b, c, d})
        counts = Counter((x[a], y[b], x[c], y[d]) for x, y in choices)
        assert all((u, v) != (j, z) for u, v, j, z in counts)
        largest = max(counts.values())
        assert largest <= n**(t-max(2, k-1))
        maxima[k] = max(maxima[k], largest)
    print('Codegrados, lado', n, 'papeles', t*t, 'listas', len(choices),
          'máximo por número de índices', sorted(maxima.items()))


def common_holes(table, family):
    # Dos ciclos de longitud cinco elegidos por solapamiento máximo.
    # Un mismo hueco puede tener papeles diferentes en los dos ciclos.
    U = {e: f for e, f, h, hole in family}
    H = defaultdict(dict)
    for e in U:
        x = e
        for j in (1, 2):
            x = U[x]
            h = swap(x, e)
            assert h not in table and h not in H[table[e]]
            H[table[e]][h] = j
    left, right = max(combinations(H, 2), key=lambda ij: len(H[ij[0]].keys() & H[ij[1]].keys()))
    L, R = set(H[left]), set(H[right])
    assert len(L) == len(R) == 10 and L & R
    assert all(H[left][z] != H[right][z] for z in L & R)
    z = min(L & R)
    union = sorted(L | R)
    pi = {h: F(1 + i % 4, 4) for i, h in enumerate(union)}
    pi[z] = F(1, 2)
    w = [F(3, 23), F(5, 23)]
    factors = [w[i]/prod(pi[h] for h in hs) for i, hs in enumerate((L, R))]
    masks = [sum(1 << union.index(h) for h in hs) for hs in (L, R, {z})]
    mass = Counter()

    def choices(i, mask, weight):
        if i == len(union):
            mass[tuple((mask & g) == g for g in masks)] += weight
            return
        a = int(4*pi[union[i]])
        if a < 4:
            choices(i+1, mask, weight*(4-a))
        choices(i+1, mask | (1 << i), weight*a)

    choices(0, 0, 1)
    all_mass = 4**len(union)
    assert sum(mass.values()) == all_mass
    for conditional in [False, True]:
        div = pi[z] if conditional else 1
        moments = [F(0), F(0), F(0)]
        for (a, b, keep), frequency in mass.items():
            if conditional and not keep:
                continue
            x, y = a*factors[0], b*factors[1]
            for i, value in enumerate((x, y, x*y)):
                moments[i] += F(frequency, all_mass) * value / div
        assert moments[:2] == [v/div for v in w]
        assert moments[2] == prod(w) / prod(pi[h] for h in L & R) / div
    print('Sorteo de huecos', left, right, 'unión', len(union), 'comunes', len(L & R),
          'resultados equiprobables con multiplicidad', all_mass)


def local_turns(table):
    roles = defaultdict(list)
    pairs = [Counter() for _ in range(3)]
    turns = all_turns(table)
    for e, f, h, hole in turns:
        assert hole not in table
        labels = (frozenset((e[0], f[0])), frozenset((e[1], f[1])),
                  frozenset((table[e], table[h])))
        for i, key in enumerate(labels):
            assert len(key) == 2
            pairs[i][key] += 1
        for role, cell in enumerate((e, f, h, hole)):
            roles[role, cell].append(labels)
    for local in roles.values():
        for i, bound in enumerate([1, 1, 2]):
            assert max(Counter(key[i] for key in local).values()) <= bound
    # Linealidad del hipergrafo de los cuatro papeles.
    for i, j in combinations(range(4), 2):
        assert len({(turn[i], turn[j]) for turn in turns}) == len(turns)
    n = 1 + max((max(e) for e in table), default=-1)
    assert all(max(counts.values(), default=0) <= 2*n for counts in pairs)
    assert len(turns) <= n**3
    repeated = sum(len({v[2] for v in sub}) != len(sub) for sub in roles.values())
    return turns, repeated


def small_tables():
    # Construir tableros propios de tres símbolos por extensión de las
    # casillas y volver a comprobar cada rectángulo al finalizar.
    total = repeated = 0
    hist = Counter()
    table = {}

    def extend(k):
        nonlocal total, repeated
        if k == 9:
            if rainbow(3, table):
                turns, dup = local_turns(table)
                repeated += dup > 0
                hist[len(turns)] += 1
                total += 1
            return
        e = divmod(k, 3)
        extend(k+1)
        used = {c for (x, y), c in table.items() if x == e[0] or y == e[1]}
        for c in range(3):
            if c in used:
                continue
            table[e] = c
            extend(k+1)
            del table[e]
    extend(0)
    assert repeated > 0
    print('Tablas de lado 3 y tres símbolos', total, 'por giros', sorted(hist.items()),
          'con repetición local de pareja de colores', repeated)


def sparse_labels(q):
    # Dos giros en el mismo hueco, con los colores en órdenes opuestos.
    # Se exige la igualdad de las tres diferencias y se excluye el cero.
    table = {(1, 0): 0, (0, 1): 0, (1, 1): 1, (2, 0): 1, (0, 2): 1, (2, 2): 0}
    turns, repeated = local_turns(table)
    assert rainbow(3, table) and repeated and len(turns) == 6
    pair = [turn for turn in turns if turn[3] == (0, 0)]
    assert len(pair) == 2
    # Si basta igualdad de etiquetas de color, los dos giros se activan
    # juntos. Con peso inicial 1/2 en cada uno, theta=1/q y B/n=1/2,
    # Var(lambda')=q-1 frente a la cota q de (4).
    weights = [q if i == j else 0 for i, j in product(range(q), repeat=2)]
    assert sum(weights) == q*q
    assert sum((w-1)**2 for w in weights) == q*q*(q-1)
    # Para la condición diagonal no nula y los seis giros, dar a cada
    # giro peso 1/2. Medir todas las cargas en unidades de 1/(2(q-1)).
    original = Counter((i, z) for turn in turns for i, z in enumerate(turn))
    assert max(original.values()) == 2
    moments = Counter()
    moments2 = Counter()
    classes = Counter()
    values = {}
    for word in product(range(q), repeat=8):
        x, y, c = word[:3], word[3:6], word[6:]
        loads = Counter()
        for turn in turns:
            e, f, h, hole = turn
            a, b = (x[e[0]]-x[f[0]]) % q, (y[f[1]]-y[e[1]]) % q
            d = (c[table[e]]-c[table[h]]) % q
            if a == b == d and d:
                classes[d] += 1
                for position in enumerate(turn):
                    loads[position] += q**3
        phi = 0
        for v, initial in original.items():
            moments[v] += loads[v]
            moments2[v] += loads[v]**2
            phi += abs(loads[v] - (q-1)*initial)
        values[word] = phi
    count = q**8
    for v, initial in original.items():
        assert moments[v] == count * initial * (q-1)
        assert moments2[v]-count*(initial*(q-1))**2 <= 2*q**3*initial*(q-1)*count
    assert all(classes[d] == count*len(turns)//q**3 for d in range(1, q))
    var = F(sum(x*x for x in values.values()), count)-F(sum(values.values()), count)**2
    efron = F(0)
    for j in range(8):
        blocks = Counter()
        for word, x in values.items():
            blocks[word[:j]+word[j+1:]] += x
        efron += F(sum(x*x for x in values.values()), count)-F(sum(x*x for x in blocks.values()), count*q)
    assert 0 < var <= efron
    unit = (2*(q-1))**2
    print('Etiquetas Z/'+str(q), 'asignaciones', count, 'Var(Phi)', var/unit,
          'cota Efron–Stein', efron/unit, 'varianza del hueco con igualdad de colores', q-1)


def test_real(table, family, x, y, c):
    sums = {e: x[e[0]]+y[e[1]]+c[i] for e, i in table.items()}
    good = [turn for turn in family if len({sums[e] for e in turn[:3]}) == 1]
    r = len(table)-len(good)
    limit = max(map(abs, (*x, *y, *c)))
    left = sum((x[h[0]]+y[h[1]]+c[table[e]]-sums[h])**2 for e, f, h, hole in good)
    assert left <= 36*limit**2*r
    assert left <= 3*limit**2*r
    return left, r


def sharp_constant():
    def potential(a, b, c):
        # Doce veces la función usada en la observación independiente.
        return (2*c-a-b)**2-3*(a-b)**2

    grid = range(-5, 6)
    for x, y, z, d in product(grid, repeat=4):
        assert potential(x, y, z) >= -12*25
        assert potential(x, y, z-d)+potential(x, z, y-d)+potential(y, z, x-d) == 12*d*d
        s = x+y+z-d
        assert (x+y-s)**2+2*x*z+z*z-2*s*z+2*y*z == d*d
    print('Identidades de los dos potenciales', len(grid)**4, 'cuádruplas')
    table = {(0, 1): 2, (1, 0): 2, (2, 2): 2, (3, 3): 2,
             (0, 2): 1, (1, 3): 0, (2, 0): 1, (3, 1): 0}
    family, _ = local_turns(table)
    assert len(family) == 6 and rainbow(4, table)
    assert all(len(set(col)) == len(family) for col in zip(*family))
    x = (1, -1, 0, 0)
    c = (1, -1, 0)
    assert all(x[a]+x[b]+c[i] == 0 for (a, b), i in table.items())
    assert all(abs(x[e[0]]-x[f[0]]) == 1 for e, f, h, hole in family)
    assert test_real(table, family, x, x, c) == (6, 2)
    # Enumerar las etiquetas ternarias, admitiendo la retirada automática
    # de los giros donde no se cumplen las tres igualdades.
    hits = 0
    for labels in product((-1, 0, 1), repeat=11):
        left, r = test_real(table, family, labels[:4], labels[4:8], labels[8:])
        hits += left > 0 and left == 3*r
    print('Coeficiente óptimo 3, lado 4, seis giros, ocho marcas, r=2, L=1, suma=6')
    print('Asignaciones ternarias', 3**11, 'igualdad positiva', hits)


def check_regularisation():
    # Añadir pendientes distintas según los déficits de un hipergrafo
    # irregular. Probar también el caso de codegrado inicial mayor que 1.
    for d, p in ((4, 11), (5, 13), (9, 17), (16, 23)):
        base = [tuple(range(i, i+d)) for i in range(4)]
        vertices = list(range(d+4))
        degree = Counter(v for edge in base for v in edge)
        target = 7
        deg = Counter()
        pairs = Counter()

        def add(edge):
            assert len(edge) == len(set(edge)) == d
            deg.update(edge)
            pairs.update(combinations(sorted(edge), 2))
        for i, k in product(range(d), range(p)):
            for edge in base:
                add([(v, i, k) for v in edge])
        for v in vertices:
            for a, b in product(range(p), range(target-degree[v])):
                add([(v, i, (a+b*i) % p) for i in range(d)])
        assert len(deg) == len(vertices)*d*p and set(deg.values()) == {target}
        assert all(w == 1 for (u, v), w in pairs.items() if u[0] == v[0])
        base_pairs = Counter(e for row in base for e in combinations(row, 2))
        assert max(pairs.values()) == max(base_pairs.values())
        print('Regularización', d, 'vértices', len(deg), 'grado', target,
              'codegrado', max(pairs.values()))


def main():
    assert __debug__, 'Los controles requieren las aserciones habilitadas'
    diamonds()
    cycle_certificates()
    for n, u, v in [(7, 2, 5), (11, 9, 6)]:
        X = tuple(pow(u, j, n) for j in range((n-1)//2))
        Y = tuple(v*x % n for x in X)
        table, _ = powers(n, X, Y, False)
        assert all((v*x-y-(v-1)*i) % n == 0 for (x, y), i in table.items())
    for args in [(4, 3, 1, 2), (5, 4, 1, 2), (4, 4, 1, 3), (4, 3, 2, 5)]:
        rooted_counts(*args)
    data = {
        7: powers(7, *find_seven(), True),
        11: powers(11, (0, 9, 2, 5, 10), (0, 10, 1, 8, 5), True),
        12: mosaics(12, *find_twelve()),
        18: mosaics(18, (0, 16, 12, 17, 10, 14), (0, 9, 16, 8, 6, 3)),
    }
    for n, (table, family) in data.items():
        all_omega, repeated = local_turns(table)
        assert set(family) <= set(all_omega)
        assert all(len(set(col)) == len(table) for col in zip(*family))
        print('Giros', n, len(all_omega), 'familia', len(family), 'repeticiones locales', repeated)
    for n, t in [(5, 2), (6, 3), (5, 4), (5, 5)]:
        codegrees(n, t)
    class_moments(data[11][0])
    common_holes(*data[11])
    small_tables()
    for q in (2, 3):
        sparse_labels(q)
    check_regularisation()
    sharp_constant()
    print('Controles terminados sin discrepancias.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('No usar -O')
    main()
