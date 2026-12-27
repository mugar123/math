#!/usr/bin/env python3
"""Controles exactos de las valoraciones, los índices y la separación de B-218."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, gcd, isqrt, prod


def check(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def det(rows):
    """Eliminación de Bareiss, con intercambio de filas y divisiones comprobadas."""
    matrix = [list(row) for row in rows]
    n = len(matrix)
    last = sign = 1
    for i in range(n - 1):
        pivot = next((k for k in range(i, n) if matrix[k][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            matrix[pivot], matrix[i] = matrix[i], matrix[pivot]
            sign *= -1
        a = matrix[i]
        for j in range(i + 1, n):
            b = matrix[j]
            for k in range(i + 1, n):
                b[k], rem = divmod(a[i]*b[k] - a[k]*b[i], last)
                check(rem == 0, "división de Bareiss", i, j, k, rem)
        last = a[i]
    return sign*matrix[-1][-1]


def monomials(R, lead):
    return [(i, t-i) for t in range(R+1) for i in range(t+1)
            if lead is None or i < lead[0] or t-i < lead[1]]


def matrix_for(R, lead, points):
    mons = monomials(R, lead)
    rows = [[x**i * y**j * z**(R-i-j) for i, j in mons]
            for x, y, z in points]
    check(len(rows) == len(mons), "dimensión", R, len(rows), lead)
    return rows, prod(factorial(i)*factorial(j) for i, j in mons)


def valuation(number, p):
    check(number != 0, "valoración indefinida")
    count = 0
    while number % p == 0:
        number //= p
        count += 1
    return count


def groups_for(points, p, a):
    groups = defaultdict(list)
    for i, (x, y, z) in enumerate(points):
        if x*z % p:
            groups[(a*z-y)*pow(x, -1, p) % p].append(i)
    return list(groups.values())


def verify_group_bound(delta, p, groups, D, merge):
    # La mutación trata dos rectas diferentes como si fueran una sola.
    if merge:
        groups = [sum(groups, [])]
    lower = sum(i//D for group in groups for i in range(len(group)))
    measured = valuation(delta, p)
    check(measured >= lower, "valoración por pendiente", p, D, measured, lower)
    check(2*D*lower >= sum(len(g)**2 - 2*D*len(g) for g in groups),
          "cota cuadrática", p, D)
    return lower


def all_minors(rows, groups, p, D):
    tested = 0
    for group in groups:
        lower = sum(i//D for i in range(len(group)))
        for cols in combinations(range(len(rows)), len(group)):
            minor = det([[rows[i][j] for j in cols] for i in group])
            check(minor % (p**lower) == 0, "menor", group, cols, p, lower)
            tested += 1
    return tested


def determinant_tests(merge, full):
    tested = minors = positive = equal = 0
    # En Y Z = X² las dos parejas de raíces de la prueba dan rectas distintas.
    for R in range(3, 10):
        xs = [(2, 6, 3, 4)[i % 4] + 11*(i//4) for i in range(2*R+1)]
        pts = [(x, x*x, 1) for x in xs]
        rows, divisor = matrix_for(R, (2, 0), pts)
        delta = det(rows)
        check(abs(delta) == abs(prod(b-a for a, b in combinations(xs, 2))),
              "Vandermonde", R)
        check(delta % divisor == 0, "factoriales de la curva", R)
        groups = groups_for(pts, 11, -1)
        check(len(groups) == 2, "raíces separadas", groups)
        lower = verify_group_bound(delta, 11, groups, 2, merge)
        tested += 1
        positive += lower > 0
        equal += lower == valuation(delta, 11)
        if R <= 5:
            minors += all_minors(rows, groups, 11, 2)
    # En el plano imponemos pendientes de dos primos, y algunas marcas parciales.
    for R in range(2, 7):
        size = comb(R+2, 2)
        for offset in range(1, 5):
            pts = []
            for i in range(size):
                x = 1 + 11*13*i
                y = 11*pow(11, -1, 13)*(i % 2 + offset)
                y += 13*pow(13, -1, 11)*(i % 3 + offset)
                pts.append((x, y + 11*13*(i+1)**(R+1), 1))
            rows, divisor = matrix_for(R, None, pts)
            delta = det(rows)
            check(delta != 0 and delta % divisor == 0, "plano y factoriales", R, offset)
            for p in (11, 13):
                groups = [g[1:] if j % 2 else g
                          for j, g in enumerate(groups_for(pts, p, 2*offset))]
                lower = verify_group_bound(delta, p, groups, R+1, False)
                tested += 1
                positive += lower > 0
                equal += lower == valuation(delta, p)
                if R == (4 if full else 3) and offset == 1:
                    minors += all_minors(rows, groups, p, R+1)
    # XY - 11 Z² se descompone módulo 11. La recta Y=0 es excepcional.
    for R in (3, 4, 5):
        xs = [1+i*11+(i % 2) for i in range(2*R+1)]
        pts = [(x*x, 11, x) for x in xs]
        check(all(x*y == 11*z*z for x, y, z in pts), "cónica proyectiva")
        rows, _ = matrix_for(R, (1, 1), pts)
        delta = det(rows)
        check(delta != 0, "menor proyectivo", R)
        for p, a in ((11, 1), (13, 0), (17, -3)):
            # XY = 11 Z² no contiene la recta Y=a Z-l X en estos casos.
            groups = groups_for(pts, p, a)
            lower = verify_group_bound(delta, p, groups, 2, False)
            tested += 1
            positive += lower > 0
        check(len(groups_for(pts, 11, 0)) == 1, "factor lineal en la reducción")
    # Si se admiten las marcas con recta idéntica, (3) puede fallar.
    xs = list(range(1, 10))
    pts = [(x, 13-2*x, 1) for x in xs]
    rows, _ = matrix_for(8, (0, 1), pts)
    delta = det(rows)
    check(valuation(delta, 11) < comb(len(xs), 2)
          and len(groups_for(pts, 11, 13)) == 1, "poda de la recta")
    check(positive > 0 and equal > 0 and minors > 0, "valoraciones no triviales")
    return tested, minors, positive, equal


def first(p, q, a):
    z = a[p] + p * (((a[q]-a[p])*pow(p, -1, q)) % q)
    return (z-1) % (p*q)+1


def integer_profile(primes, a, n):
    hits = defaultdict(list)
    for p in primes:
        for i in range((a[p]-1) % p + 1, n+1, p):
            hits[i].append(p)
    s = len(primes)
    degrees = {y: len(values) for y, values in hits.items()}
    extreme = [d for d in degrees.values() if d*d > 4*s]
    check(sum(extreme) <= 2*s and sum(d*d for d in extreme) <= 2*s*s,
          "coste de la cola", n, a)
    clipped = [d for d in degrees.values() if d*d <= 4*s]
    loss = sum(max(0, d-1) for d in degrees.values())
    marks = total = 0
    charts = [Counter() for _ in range(3)]
    lists = []
    inv = {}
    for p, q in combinations(primes, 2):
        m = p*q
        z = first(p, q, a)
        seen = set()
        row = list(range(z, n+1, m))
        shift = next((j for j, y in enumerate(row) if len(hits[y]) == 3), 0)
        tags = set()
        for t, y in enumerate(row):
            check(p in hits[y] and q in hits[y], "clase conjunta", n, a, y)
            if degrees[y]**2 > 4*s:
                continue
            total += 1
            for r in hits[y]:
                if r in (p, q):
                    continue
                check(r not in seen, "tercero repetido", p, q, r, a)
                seen.add(r)
                marks += 1
                if (m, r) not in inv:
                    inv[m, r] = pow(m, -1, r)
                for j, (c, b) in enumerate(((1, 0), (1, -shift), (-2, p-q))):
                    slope = (c*a[r]-(c*z-b*m))*inv[m, r] % r
                    check(slope == (c*t+b) % r, "cambio de índice", p, q, r)
                    charts[j][r, slope] += 1
                    if j == 1:
                        tags.add((r, slope))
        lists.append(tags)
    check(2*marks == sum(d*(d-1)*(d-2) for d in clipped), "tercer momento", n, a)
    check(2*total == sum(d*(d-1) for d in clipped), "segundo momento", n, a)
    check(2*total*total <= loss*(marks+2*total), "transferencia a W", n, a)
    check(sum(len(x & y) for x in lists for y in lists) ==
          sum(h*h for h in charts[1].values()), "choques alineados", n, a)
    weights = {p: (2 if i % 2 else -1) for i, p in enumerate(primes)}
    mu = sum(weights.values())
    coeff = {p: p*(s*weights[p]-mu) for p in primes}
    error = sum(sum(coeff[p] for p in values)**2 for values in hits.values() if len(values) >= 2)
    check(error <= 2*loss*max(map(abs, coeff.values()))**2 + sum(map(abs, coeff.values()))**2,
          "equilibrio", n, a)
    return marks, len(extreme), total


def all_profiles(full):
    count = marks = extreme = pairs = 0
    for primes, sizes in (((5, 7, 11), (119, 124)), ((7, 11, 13, 17), (213,))):
        domains = [range(p) for p in primes]
        if len(primes) == 4 and not full:
            domains[0] = range(1)
        for residues in product(*domains):
            a = dict(zip(primes, residues))
            for n in sizes:
                m, h, v = integer_profile(primes, a, n)
                count += 1
                marks += m
                extreme += h
                pairs += v
    primes = (23, 29, 31, 37, 41, 43)
    determinants = 0
    for n in (9103, 10001, 10643):
        for j in range(10):
            a = {p: (n//2 + (j*j+i*j if i % 3 else 0)) % p
                 for i, p in enumerate(primes)}
            m, h, v = integer_profile(primes, a, n)
            count += 1
            marks += m
            extreme += h
            pairs += v
            pts = [(p*q, first(p, q, a), 1) for p, q in combinations(primes, 2)]
            rows, divisor = matrix_for(4, None, pts)
            delta = det(rows)
            if delta:
                determinants += 1
                check(delta % divisor == 0, "factoriales en filas CRT")
                for r in primes:
                    groups = groups_for(pts, r, a[r])
                    verify_group_bound(delta, r, groups, 5, False)
    check(extreme > 0 and determinants > 0, "extremos o bases ausentes")
    return count, marks, extreme, pairs, determinants


def primes_between(left, right):
    return [p for p in range(left+1, right+1)
            if all(p % j for j in range(2, isqrt(p)+1))]


def best_center(primes, P, n):
    # Integramos exactamente todos los intervalos de longitud n.
    start, stop = P**3, 9*P**3
    events = Counter({start: 0, stop+1: 0})
    for pqr in combinations(primes, 3):
        value = prod(pqr)
        check(start <= value+1 <= value+n <= stop, "ventana", pqr)
        events[value+1] += 1
        events[value+n+1] -= 1
    mass = height = maximum = 0
    best = previous = start
    for where, jump in sorted(events.items()):
        mass += (where-previous)*height
        previous = where
        height += jump
        if height > maximum:
            maximum = height
            best = where
    check(mass == n*comb(len(primes), 3) and height == 0, "integral de centros")
    check(maximum*(stop-start+1) >= mass > 0, "promedio de centros")
    return best, maximum


def centers():
    P, n = 2**7, 2**19
    K = n//(P*P)
    primes = primes_between(P, 2*P)
    s = len(primes)
    row_count = comb(s, 2)
    inner = 3*n//7
    a = {p: inner % p for p in primes}
    marks, extreme, _ = integer_profile(primes, a, n)
    check(marks == 0 and extreme == 1, "centro interior")
    raw = Counter()
    for p, q in combinations(primes, 2):
        j, rem = divmod(inner-first(p, q, a), p*q)
        check(0 <= j < K and rem == 0, "índice del centro")
        raw.update(r for r in primes if r not in (p, q))
    check(Q(sum(v*v for v in raw.values()), row_count**2) == s*(1-Q(2, s))**2,
          "energía bruta del centro")
    output = []
    for blocks in (1, 2):
        group = primes if blocks == 1 else primes[:(s+1)//2]
        c, maximum = best_center(group, P, n)
        a = {p: (c if p in group else 8*P**3) % p for p in primes}
        hits = Counter()
        for p in primes:
            hits.update(range((a[p]-1) % p + 1, n+1, p))
        D = max(hits.values())
        check(D <= 3*blocks and D*D <= 4*s, "grado exterior", D)
        freq = Counter()
        for p, q in combinations(group, 2):
            z, m = first(p, q, a), p*q
            h, rem = divmod(c-z, m)
            check(rem == 0, "índice exterior", c, p, q)
            for r in group:
                if r in (p, q):
                    continue
                y = c-r*m
                if 1 <= y <= n:
                    t, rem = divmod(y-z, m)
                    k = t-h % K
                    check(rem == 0 and 0 <= t < K and y % r == a[r] and hits[y] >= 3,
                          "marca exterior", y, p, q, r)
                    check(-K < k < K and (k+r) % K == 0, "residuo relativo", k, r)
                    freq[r, k] += 1
        total = sum(freq.values())
        check(total == 3*maximum and max(Counter(r for r, k in freq).values()) <= 2,
              "dos índices por tercero", blocks)
        energy = sum(h*h for h in freq.values())
        check(2*len(group)*energy >= total**2, "energía exterior")
        output.append((c, D, total, len(freq), energy))
    return s, output


def label(t, U, V, W, v, w, q):
    return (t, (U+t*V+t*t*W) % q, (t*v+t*t*(w+(t > q//2)*W)) % q)


def small_field(q):
    # Una coordenada cuadrática en lugar de cinco. Comprobación exhaustiva.
    A, B = range(1, q//2+1), range(q//2+1, q)
    labels = Counter()
    pairs = defaultdict(set)
    triples = set()
    rows = defaultdict(set)
    tagged = Counter()
    for U, V, W, v, w in product(range(q), repeat=5):
        high = [label(t, U, V, W, v, w, q) for t in range(1, q)]
        labels.update(high)
        for e in combinations(high, 2):
            check(W not in pairs[e], "repetición de W", e)
            pairs[e].add(W)
            if v == 0 and e[1][0] in A:
                k = (W+w) % q
                check(k not in rows[e], "repetición de índice", e, k)
                rows[e].add(k)
                for r in high[len(A):]:
                    t = r[0]
                    check(r[2] == t*t*k % q and t in B, "predicción del índice", r, k)
                    tagged[r, k] += 1
        for triple in combinations(high, 3):
            check(triple not in triples, "terna repetida", triple)
            triples.add(triple)
    s, K = (q-1)*q*q, q
    check(len(labels) == s and set(labels.values()) == {q**3}, "etiquetas")
    check(len(pairs) == comb(q-1, 2)*q**4 and all(len(x) == K for x in pairs.values()),
          "fibras de parejas")
    check(len(triples) == comb(q-1, 3)*q**5, "ternas")
    simple = q**4 - 2*q**3 + q
    check(q**3 + (q*q-1)*K + simple == q**4 and simple >= 0, "reparación simple")
    check(q**5 + s*(q*q-1)*K//2 + s*simple <= q**7, "espacio finito")
    N = len(rows)
    check(N == comb(len(A), 2)*q**3 and all(len(x) == K for x in rows.values()),
          "filas del modelo")
    check(sum(v*v for v in tagged.values()) == len(B)*N*N and
          len(tagged) == len(B)*q*q and set(tagged.values()) == {N//q},
          "energía del modelo")
    return q, N, len(triples), len(B)


def field_lines(q):
    # Proyectamos a las coordenadas u_1 y u_6. Cada fila representa q^8,
    # cada etiqueta q^4. Verificamos las multiplicidades exactas de cada recta.
    A, B = range(1, q//2+1), range(q//2+1, q)
    lines = Counter()
    count = 0
    for t1, t2 in combinations(A, 2):
        inv = pow(t2-t1, -1, q)
        for a1, a2, w in product(range(q), repeat=3):
            count += 1
            for t in B:
                h = (t-t1)*(t-t2) % q
                mid = (a1*(t2-t) + a2*(t-t1))*inv % q
                slope = h*pow(t*t, -1, q) % q
                intercept = (mid-h*w) % q
                lines[t, slope, intercept] += q**8
                for W in (0, 1, q-1):
                    V = ((a2-a1)*inv-(t1+t2)*W) % q
                    U = (a1-t1*V-t1*t1*W) % q
                    _, first_value, last = label(t, U, V, W, 0, w, q)
                    check(first_value == (intercept+slope*last) % q,
                          "predicción de recta", q, t, t1, t2)
    N, K, s = count*q**8, q**5, (q-1)*q**6
    double = s*(q**6-1)*K//2
    single = q**12-2*q**11+q**5
    check(q**11 + (q**6-1)*K + single == q**12 and single >= 0, "tamaño de clase")
    check(q**17 + double + s*single <= q**19 and (q-2)*q**17 + double <= 2*q**18,
          "tamaño y exceso")
    check(N == comb(len(A), 2)*q**11 and sum(lines.values()) == len(B)*N
          and max(lines.values()) <= q**11, "cupo por recta")
    tags = Counter()
    for (t, slope, intercept), v in lines.items():
        for last in range(q):
            tags[t, (intercept+slope*last) % q, last] += v
    check(len(tags) == len(B)*q**2 and set(tags.values()) == {N//q}, "cupo por etiqueta")
    scalar = Q(q**4*sum(v*v for v in tags.values()), K*N*N)
    support = len(B)*q**6*q**4
    minimum = Q((N*len(B)*K)**2, support*N*N)
    check(scalar == Q(len(B), q) and minimum == len(B), "separación por índice")
    check(len(B)*(q**4*q**12 + q**5*max(lines.values())) <= 2*K*q**12,
          "tope uniforme para subfamilias")
    return q, N, max(lines.values()), str(scalar), int(minimum)


def five_coordinates(q):
    # Filas completas de longitud q^5, con índices y marcas sin proyectar.
    A, B = range(1, q//2+1), range(q//2+1, q)
    tested = 0
    for t1, t2 in combinations(A, 2):
        inv = pow(t2-t1, -1, q)
        a = [(i**2+t1*i+t2) % q for i in range(1, 6)]
        b = [(i**3+t2*i+t1) % q for i in range(1, 6)]
        w = (t1+t2) % q
        seen = set()
        indices = set()
        for W in product(range(q), repeat=5):
            V = [((y-x)*inv-(t1+t2)*z) % q for x, y, z in zip(a, b, W)]
            U = [(x-t1*y-t1*t1*z) % q for x, y, z in zip(a, V, W)]
            k = ((W[0]+w) % q,) + W[1:]
            indices.add(k)
            for t in range(1, q):
                values = tuple((x+t*y+t*t*z) % q for x, y, z in zip(U, V, W))
                if t == t1 or t == t2:
                    check(list(values) == (a if t == t1 else b), "extremos del arco")
                if t in B:
                    u6 = t*t*(w+W[0]) % q
                    check(k[0] == u6*pow(t*t, -1, q) % q, "predicción base q")
                    seen.add((t, values, u6))
            tested += 1
        check(len(indices) == q**5 and len(seen) == q**5*len(B),
              "índices o marcas de la fila completa")
    return q, tested


def mixed_determinants():
    # Dos primos simultáneos. Los tres grupos de cada primo usan bases distintas.
    tests = minors = point_gain = curve_gain = 0
    for R in range(3, 8):
        size = comb(R+2, 2)
        ordered = sorted(i+j for i, j in monomials(R, None))
        for seed in range(3):
            pts = []
            groups = {11: [[], [], []], 13: [[], [], []]}
            for i in range(size):
                x = 11*13*(i+1)
                y = 11*13*(i+1)**(R+1)
                for p, q in ((11, 13), (13, 11)):
                    where = (i if p == 11 else size-i-1)
                    if where < size//4:
                        j, a, b = 0, 3+seed, seed-7
                    elif where < size//2:
                        j, a, b = 1, i+seed, 2*(i+seed)-4
                    else:
                        j, a = 2, i+seed
                        b = a*a+3
                    groups[p][j].append(i)
                    lift = q*pow(q, -1, p)
                    x += lift*(a % p)
                    y += lift*(b % p)
                pts.append((x, y, 1))
            rows, divisor = matrix_for(R, None, pts)
            delta = det(rows)
            check(delta != 0 and delta % divisor == 0, "determinante mixto", seed, R)
            for p in (11, 13):
                lower = 0
                for degree, group in enumerate(groups[p]):
                    count = len(group)
                    for i in group:
                        x, y, _ = pts[i]
                        if degree == 0:
                            check((x-3-seed) % p == (y+7-seed) % p == 0, "punto CRT")
                        elif degree == 1:
                            check((y-2*x+4) % p == 0, "recta CRT")
                        else:
                            check((y-x*x-3) % p == 0, "cónica CRT")
                    if degree == 0:
                        gain = sum(ordered[:count])
                        check(9*(gain+2*count)**2 >= 8*count**3, "potencia de puntos")
                        point_gain += gain
                    else:
                        gain = sum(max(0, count - size + comb(R-k+2, 2))
                                   for k in range(degree, R+1, degree))
                        check(2*degree*(R+1)*(gain+count) >= count**2, "cota por grado")
                        curve_gain += gain
                    lower += gain
                    if R == 3:
                        for cols in combinations(range(size), count):
                            minor = det([[rows[i][j] for j in cols] for i in group])
                            check(minor % (p**gain) == 0, "menor mixto", p, degree, gain)
                            minors += 1
                check(valuation(delta, p) >= lower, "suma mixta", p, R, lower)
                tests += 1
    check(point_gain > 0 and curve_gain > 0, "grupos mixtos sin ahorro")
    return tests, minors, point_gain, curve_gain


def horizontal_center():
    P, n = 2**7, 2**19
    primes = primes_between(P, 2*P)
    A, B = primes[:12], primes[12:]
    c, length = P**2//4, P**2
    sites = [y for p, q in combinations(A, 2)
             for y in range(c+p*q, n+1, p*q)]
    values = Counter()
    for r in B:
        for y in sites:
            values.update(range((y-1) % r + 1, length+1, r))
    center, maximum = max(values.items(), key=lambda pair: pair[1])
    check(sum(values.values()) >= len(sites)*sum(length//r for r in B)
          and maximum*length >= sum(values.values()), "media del segundo centro")
    check(center != c, "centros distintos")
    groups = Counter()
    for y in sites:
        left = [p for p in A if (y-c) % p == 0]
        right = [r for r in B if (y-center) % r == 0]
        check(len(left) == 2 and len(right) <= 2 and y > max(c, center),
              "grado en los dos bloques")
        for r in right:
            groups[r, c % r] += 1
    energy = sum(v*v for v in groups.values())
    check(sum(groups.values()) == maximum and energy*len(B) >= maximum**2,
          "energía horizontal")
    return c, center, maximum, energy


def repeated_layers():
    # Todas las particiones en bloques consecutivos de un conjunto de 13 filas.
    N = 13
    total = 0
    for mask in range(1 << (N-1)):
        positions = [0]+[i for i in range(1, N) if mask & (1 << (i-1))]+[N]
        sizes = [b-a for a, b in zip(positions, positions[1:])]
        layers = [sum(d >= i for d in sizes) for i in range(1, max(sizes)+1)]
        square = sum(d*d for d in sizes)
        moments = sum(i*m for i, m in enumerate(layers, 1))
        check(sum(layers) == N and 2*moments == square+N and moments <= square,
              "reparto por capas", sizes, layers)
        # Cauchy con raíces acotadas por abajo en una rejilla racional.
        grid = 10**4
        low = sum(isqrt(grid*grid*x) for x in layers)
        harmonic = sum(Q(1, i) for i in range(1, len(layers)+1))
        check(low**2 <= grid**2*harmonic*square, "segundo momento de multiplicidad")
        total += 1
    return total


def exponents():
    # Todas las comparaciones de exponentes son afines en u.
    partial = sum(Q(1, factorial(i)) for i in range(9))
    upper = partial + Q(10, 9*factorial(9))
    left, right = Q(367, 1000), Q(37, 100)
    check(left < 1/upper < 1/partial < Q(7, 19) < right, "intervalo para 1/e")
    for u in (left, right):
        k, b, delta = 1-2*u, (1-u)/2, (3*u-1)/2
        check(u/2 < k < b < u and b-k == u-b == delta, "escalas", u)
        check(Q(39, 100)+u/2 < 1-u and 3*u/2 < 1-u, "restos", u)
        check(22-4/u > 0 and (22-4/u)**2 > 32/u, "constante angular", u)
        eps = Q(1, 200)
        check(u-eps > b and b-eps/2 > 0 and
              min(2*u-2*eps/3, u+b-eps/8) > 1-u+Q(1, 100),
              "tamaños del segundo paso", u)
        check(2*u+2*k-b == 1-delta == 3*(1-u)/2, "transferencia", u)
        check(3*b == u+2*k+delta and 2-5*u > 0, "separación", u)
        check(2*u+3*delta < 1 and 3*delta < u, "cercanía y rango de grados", u)
        check(2*u < Q(97, 100) and 1-delta < Q(97, 100), "corte de W", u)
    return str(left), str(right)


def rank_mod(rows, p):
    echelon = {}
    for raw in rows:
        row = [x % p for x in raw]
        for j in range(len(row)):
            if not row[j]:
                continue
            if j in echelon:
                row = [(x-row[j]*y) % p for x, y in zip(row, echelon[j])]
            else:
                inv = pow(row[j], -1, p)
                echelon[j] = [x*inv % p for x in row]
                break
    return len(echelon)


def pencils():
    tests = 0
    for p in (7, 11, 13):
        for k in range(1, min(p-1, 7)):
            for a in (0, 2):
                points = [(x, (a-t*x) % p) for x in range(1, p) for t in range(k)]
                for degree in (k-1, k):
                    mons = monomials(degree, None)
                    matrix = [[pow(x, i, p)*pow(y, j, p) % p for i, j in mons]
                              for x, y in points]
                    rank = rank_mod(matrix, p)
                    check(rank == len(mons)-(degree == k), "rango del haz", p, k, degree)
                    tests += 1
                check(all(prod(y+t*x-a for t in range(k)) % p == 0 for x, y in points),
                      "polinomio del haz")
    return tests


def lift_examples():
    # Una curva de peso bajo permite reconstruir un centro único, incluso
    # cuando se cambia de representante y se hacen visibles cónicas distintas.
    primes = primes_between(128, 256)
    n = 2**19
    count = 0
    for start in (129**2, 161**2, 202**2, 232**2):
        c = start**2
        a = {p: c % p for p in primes}
        for p, q in combinations(primes, 2):
            x = p*q
            y = (x-start)**2
            if y > n:
                continue
            z = first(p, q, a)
            shift, rem = divmod(y-z, x)
            check(rem == 0 and y == z+shift*x, "representante de la cónica")
            check(all((y-c) % p0 == 0 for p0 in (p, q)), "centro recuperado")
            for r in primes:
                if r in (p, q):
                    continue
                t = (a[r]-z)*pow(x, -1, r) % r
                check((t-shift)*x % r == (a[r]-y) % r, "punto trasladado")
                if z+t*x <= n:
                    check(0 <= t < 32, "longitud del índice")
            count += 1
    check(count > 0, "ninguna curva con un representante")
    return count


def distinct_sites():
    # Mismo índice y mismo producto reducido. Una elección planta un solo
    # sitio, la otra planta dos sitios distintos de la misma clase de r.
    P, n, K = 2**14, 2**38, 2**10
    e, f, r = (21419, 31567), (24407, 27611), 16411
    available = primes_between(P, 2*P)
    core = [*e, *f, r]
    check(set(core).issubset(available), "primos del ejemplo de sitios")
    primes = sorted(core + [p for p in available if p not in core][:2])
    s = len(primes)
    t = n//(2*min(prod(e), prod(f)))+1
    y = t*max(prod(e), prod(f))+1
    gap = 128*P//K
    check((prod(e)-prod(f)) % r == 0 and
          all(abs(p-q) > gap for p, q in combinations(core, 2)),
          "productos y espaciado", core)
    evidence = []
    for offset in (0, r):
        a = {p: (y+(offset if p in f else 0)) % p if p in core else 0 for p in primes}
        sites = defaultdict(set)
        for p, q in combinations(primes, 2):
            z, m = first(p, q, a), p*q
            low = max(0, (n//2-z+m-1)//m)
            for x in range(z+low*m, n+1, m):
                sites[x].update((p, q))
        groups = defaultdict(list)
        count = 0
        for x, hits in sites.items():
            d = len(hits)
            if d < 3 or d*d > 4*s or any(abs(p-q) <= gap for p, q in combinations(hits, 2)):
                continue
            count += d*(d-1)*(d-2)//2
            for p, q in combinations(sorted(hits), 2):
                m = p*q
                i = (x-1)//m
                check(i > 0 and (n-1) <= gap*P*i*(i+1), "ventana del producto")
                for u in hits-{p, q}:
                    groups[u, m % u, i, m//P**2].append(((p, q), x))
        chosen = groups[r, prod(e) % r, t, prod(e)//P**2]
        check((e, y) in chosen and (f, y+offset) in chosen, "plantación incompleta")
        diagonal = separate = total = 0
        recorded = set()
        for (u, h, i, cell), members in groups.items():
            total += len(members)**2
            for (A, x), (B, z) in combinations(members, 2):
                check(set(A).isdisjoint(B), "separación de aristas diádicas")
                check((first(*A, a)-first(*B, a)) % u == 0,
                      "congruencia de los dos orígenes")
                if x == z:
                    diagonal += 2
                    for a1, a2 in ((A, B), (B, A)):
                        key = x, a1[0], a1[1], a2[0]
                        check(key not in recorded and 0 < abs(prod(a1)-prod(a2)) < P**2,
                              "unicidad en la diagonal", key)
                        recorded.add(key)
                else:
                    separate += 2
        check(diagonal <= 2*count and total == count+diagonal+separate
              and count**2 <= 6*s*P*K*(3*count+separate), "reducción a dos sitios")
        check((diagonal if not offset else separate) >= 2, "falta un testigo")
        # Recuento independiente por máximo común divisor. No se recorre el intervalo.
        accept = {x for x, hits in sites.items() if 3 <= len(hits) and len(hits)**2 <= 4*s
                  and min(abs(p-q) for p, q in combinations(hits, 2)) > gap}
        same_gcd = other_gcd = 0
        for A, B in combinations(combinations(primes, 2), 2):
            if not set(A).isdisjoint(B):
                continue
            ma, mb = prod(A), prod(B)
            if ma//P**2 != mb//P**2:
                continue
            za, zb = first(*A, a), first(*B, a)
            divisor = gcd(abs(ma-mb), abs(za-zb))
            candidates = [u for u in primes if u not in A+B and divisor % u == 0]
            check(len(candidates) <= 1, "candidatos por divisor", A, B)
            for u in candidates:
                i = (a[u]-za)*pow(ma, -1, u) % u
                x, z = za+i*ma, zb+i*mb
                if x in accept and z in accept:
                    h, k = (ma-mb)//u, (za-zb)//u
                    check(x % u == z % u == a[u] and x-z == u*(i*h+k)
                          and 0 < abs(h) < P and abs(k) < 4*P, "llegadas por divisor")
                    if x == z:
                        same_gcd += 2
                    else:
                        other_gcd += 2
        check((same_gcd, other_gcd) == (diagonal, separate), "dos recuentos de llegadas")
        evidence.append((t, count, diagonal, separate))
    return evidence


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="fusionar dos rectas")
    parser.add_argument("--extenso", action="store_true", help="ampliar los recorridos finitos")
    args = parser.parse_args()
    full = args.extenso
    valuations = determinant_tests(args.self_test, full)
    mixed = mixed_determinants()
    profiles = all_profiles(full)
    external = centers()
    horizontal = horizontal_center()
    fields = [small_field(q) for q in ((5, 7) if full else (5,))]
    lines = [field_lines(q) for q in ((5, 7, 11, 13) if full else (5, 7))]
    coordinates = [five_coordinates(q) for q in ((5, 7) if full else (5,))]
    layers = repeated_layers()
    different = distinct_sites()
    ranks = pencils()
    lifts = lift_examples()
    endpoints = exponents()
    print("CONTROL_OK", "valoraciones", valuations, "mixtas", mixed,
          "perfiles", profiles, "centros", external, "horizontal", horizontal,
          "cuerpos", fields, "rectas", lines, "filas", coordinates,
          "capas", layers, "rangos", ranks, "traslados", lifts,
          "sitios", different, "extremos", endpoints)


if __name__ == "__main__":
    main()
