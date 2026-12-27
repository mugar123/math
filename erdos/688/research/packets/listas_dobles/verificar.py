"""B-239. Aritmética de los rectángulos, las listas y el cambio común de origen."""
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd, isqrt


def check(ok, *data):
    if not ok:
        print("VIOLATION:", *data)
        raise SystemExit(10)


def primes(lo, hi):
    return tuple(p for p in range(lo + 1, hi + 1)
                 if all(p % j for j in range(2, isqrt(p) + 1)))


def exponents():
    # Márgenes afines en u. El extremo inferior racional engloba 1/e.
    low = sum(F(1, factorial(i)) for i in range(8))
    high = low + F(9, 8 * factorial(8))
    check(F(11, 30) < 1 / high < 1 / low < F(37, 100), "corte")
    a = F(1, 50)
    check(6 - 16 * a > max(5 + a, F(11, 2) + F(7, 2) * a),
          "exponentes del rectángulo")
    out = []
    for u in (F(11, 30), F(37, 100)):
        k, d = 1 - 2 * u, (3 * u - 1) / 2
        B, J, v = k + d, F(6, 5) * d, (1 - a) * (d + d / 1000)
        b = d / 1000
        check(B == u - d and k + 2 * d == u, "escalas")
        margins = (
            u - J / 2 - 8 * b - (B + b),  # grado grande respecto de la media
            J / 2 - d / 2 - F(9, 2) * b,  # puntos cercanos
            d - v - 3 * b - 8 * b,        # auxiliares grandes
            (B - 3 * b) / 2 - (d + b) - v / 2 - J - 8 * b,
            k - J,
            d / 2 - 8 * b,
            (B - 3 * b) - (d / 2 - 8 * b) - u / 2 - 6 * b,
            1 - 2 * u - 2 * (d + b),
            u + k - 2 * (d + b),
            2 * u - (2 * B + 12 * b) - 20 * b,
            k + 4 * u - (u + 4 * B + 24 * b),
            2 * u - 172 * b,
            2 * u - F(39, 100) - u / 2 - 2 * d,
            2 * u - (3 + a) * (d + b),
        )
        check(min(margins) > 0, "márgenes", u, margins)
        out.append(str(min(margins)))
    return out


def products(A):
    return {p * q: (p, q) for p, q in combinations(A, 2)}


def popular(A, M, r):
    # En los ejemplos finitos se piden dos representaciones, no d^(49/50).
    counts = Counter(m % r for m in M if m % r)
    for residue in counts:
        labels = [p for m in M if m % r == residue for p in M[m]]
        check(len(labels) == len(set(labels)), "emparejamiento", r, residue)
    return {m for m in M if counts[m % r] >= 2}


def rectangles(widen):
    P = 128
    A = primes(P, 2 * P - 1)
    M = products(A)
    rich = {r: popular(A, M, r) for r in A}
    f = Counter(m for x in rich.values() for m in x)
    triple = sum(len(x & y & z)
                 for x, y, z in product(rich.values(), repeat=3))
    check(triple == sum(v ** 3 for v in f.values()), "tercer momento")
    total = distinct = 0
    for r0 in A:
        seen = set()
        for r, s in combinations((p for p in A if p != r0), 2):
            grids = defaultdict(dict)
            for x in sorted(rich[r0] & rich[r] & rich[s]):
                cell = 0 if widen else 2 * x // (P * P)
                row = grids[cell, x % r]
                check(x % s not in row, "inyección CRT", r, s, x)
                row[x % s] = x
            for (c, a), (d, b) in combinations(grids, 2):
                if c != d:
                    continue
                left, right = grids[c, a], grids[d, b]
                for i, j in combinations(sorted(left.keys() & right.keys()), 2):
                    quad = left[i], left[j], right[i], right[j]
                    x, y, z, w = quad
                    check(x + w == y + z, "suma entera", r0, r, s, quad,
                          "diferencia", x + w - y - z)
                    check([p for p in A if (x - y) % p == 0] == [r]
                          and [p for p in A if (x - z) % p == 0] == [s],
                          "recuperación", r, s, quad)
                    check(quad not in seen, "rectángulo repetido", quad)
                    seen.add(quad)
                    total += 1
        distinct += bool(seen)
    check(total > 0 and distinct > 0, "sin rectángulos", total)
    return len(A), triple, total, distinct


def energy(X, mod=None):
    counts = Counter((x + y) % mod if mod else x + y for x in X for y in X)
    return sum(t * t for t in counts.values())


def incidence():
    # Incluye el rectángulo de productos 31897, 28757, 30523 y 27383.
    A = (131, 137, 139, 149, 151, 157, 167, 181, 191, 193, 197, 223, 227, 229, 233)
    r = 151
    check(set(A) <= set(primes(128, 255)), "primos locales")
    M = products(A)
    X = popular(A, M, r)
    Y = sorted({m % r for m in X})
    C = [p % r for p in A if p != r]
    check({31897, 28757, 30523, 27383} <= X, "productos elegidos")
    representations = Counter(x * y % r for x in C for y in C)
    h = min(representations[y] for y in Y)
    check(h >= 4, "orientaciones", h)
    sets = list(product(C, C, Y))
    check(len(sets) <= r ** 2, "característica", len(sets))
    # Puntos (q,p',y), planos pX-q'Y+Z=y'.
    inc = sum((p * q - b * a + y - z) % r == 0
              for q, a, y in sets for p, b, z in sets)
    direct = Counter((p * q + y) % r for p, q, y in sets)
    check(inc == sum(t * t for t in direct.values()), "incidencias", inc)
    E = energy(Y, r)
    check(inc >= h * h * E, "elevaciones", inc, E, h)
    check(energy(X) <= len(A) ** 3 * E, "pérdida de tres factores")
    return len(X), len(Y), len(sets), h, E, inc


def origin(e, classes):
    p, q = e
    z = classes[p] + p * (((classes[q] - classes[p]) * pow(p, -1, q)) % q)
    return z or p * q


def hits(y, classes):
    return {p for p in classes if y % p == classes[p]}


def quotient(e, f, u, v, r, t, z):
    m, m1 = e[0] * e[1], f[0] * f[1]
    eps = r if (m - m1) % r == 0 else 1
    check(u != v and (u - v) % r == 0 and m != m1, "sitios")
    h, k, nu = (m - m1) // eps, (z[e] - z[f]) // eps, (u - v) // r
    check(eps * (t * h + k) == r * nu and gcd(h, nu) == gcd(h, k),
          "cociente entero", h, k, nu, eps)
    g = gcd(h, nu)
    check(g > 0 and (m - m1) // (eps * g) == h // g, "reducción")
    return (h, k, nu, g)


def examples():
    P, n, r, r2 = 4 ** 7, 4 ** 19, 16411, 16603
    K = (n + P * P - 1) // (P * P)
    S = primes(P, 3 * P // 2)
    check(len(S) == 825 and K == 1024 and P ** 3 > n, "banda")
    E = ((18433, 19763), (19051, 21067), (18839, 22751), (18947, 22481))
    Y = (174859877851, 192646776091, 205730938171, 204454818811)
    E2 = (E[0], (17341, 22549), E[2], (17389, 23869))
    Y2 = (182145705431, 195511120431, 214303059951, 207529035951)

    def complete(data, aux=()):
        a = {}
        for e, y, w in data:
            for p in (*e, w):
                check(a.setdefault(p, y % p) == y % p, "clases", p)
        for p, y in aux:
            check(a.setdefault(p, y % p) == y % p, "auxiliar", p)
        for p in S:
            if p not in a:
                bad = {y % p for _, y, _ in data}
                a[p] = next(j for j in range(len(data) + 1) if j not in bad)
        check(set(a) == set(S), "banda completa")
        return a

    data = [(e, y, w) for rows, sites, w in ((E, Y, r), (E2, Y2, r2))
            for e, y in zip(rows, sites)]
    a = complete(data)
    z = {e: origin(e, a) for e, y, w in data}
    marked = defaultdict(dict)
    heights = []
    for rows, sites, w, t, theta in ((E, Y, r, 480, 411), (E2, Y2, r2, 500, 10568)):
        offsets = set()
        for e, y in zip(rows, sites):
            p, q = e
            labels = hits(y, a)
            check(labels == {p, q, w} and y == z[e] + t * p * q,
                  "marcas de las dos listas", e, y, t)
            check(all(2 * K * abs(x - h) > 81 * P for x, h in combinations(labels, 2)),
                  "separación", labels)
            check(p * q // (P * P) == 1 and n <= 2 * y <= 2 * n, "celda")
            marked[e][w] = t
            if e in (rows[0], rows[2]):
                offsets.add(((p + theta) * (q + theta) % w,
                             (z[e] - t * theta * (p + q)) % w))
        check(len(offsets) == 1, "dirección", offsets)
        reduced = [p * q % w for p, q in rows]
        check(reduced[0] == reduced[1] != reduced[2] == reduced[3], "residuos")
        for i, j in combinations(range(4), 2):
            h, k, nu, g = quotient(rows[i], rows[j], sites[i], sites[j], w, t, z)
            heights.append(max(abs(h), abs(k)) // g)
    repeated = alignment(marked, z, min(n // 4, n - max(Y + Y2)), P, K)
    check(repeated[1] == 2, "la pareja de raíces se repite", repeated)
    aux = 17077
    Y3 = (Y[0], 192795919259)
    data = [(e, y, r) for e, y in zip(E, Y3)]
    a = complete(data, [(aux, y) for y in Y3])
    z = {e: origin(e, a) for e in E[:2]}
    check(all(hits(y, a) == {r, aux, *e} for e, y in zip(E, Y3)),
          "segundo primo común")
    h, k, nu, g = quotient(E[0], E[1], Y3[0], Y3[1], r, 480, z)
    check(nu % aux == 0 and (nu // g) % aux == 0, "auxiliar primitivo")
    center = n // 2
    centered = {p: center % p for p in S}
    check(len(hits(center, centered)) ** 2 > 4 * len(S)
          and all((center + delta) % p != center % p
                  for p in S for delta in (-1, 1)), "recorte del centro")
    return (min(heights), max(heights)), repeated, (h, k, nu, g)


def anchor(marked):
    # Incluye las diagonales e=f, r=s.
    counts = Counter()
    for e, labels in marked.items():
        for r, t in labels.items():
            for s, u in labels.items():
                counts[r, s, u - t] += 1
    left = 0
    for e in marked:
        for f in marked:
            diffs = Counter(marked[e][p] - marked[f][p]
                            for p in marked[e].keys() & marked[f].keys())
            left += sum(h * h for h in diffs.values())
    right = sum(h * h for h in counts.values())
    check(left == right, "identidad de anclaje", left, right)
    return left


def alignment(marked, z, last, P, K):
    # Barrido exacto de todos los enteros, por intervalos de partes enteras.
    breaks = {0, last + 1}
    for e in marked:
        m = e[0] * e[1]
        breaks.update(range(m - z[e] + 1, last + 1, m))
    breaks = sorted(breaks)
    energy_total = repeated = 0
    for e, f in combinations(marked, 2):
        m, l = e[0] * e[1], f[0] * f[1]
        D = Counter(marked[e][p] - marked[f][p]
                    for p in marked[e].keys() & marked[f].keys())
        if not D:
            continue
        direct = Counter()
        for i, j in zip(breaks, breaks[1:]):
            x = (z[e] + i - 1) // m
            y = (z[f] + i - 1) // l
            direct[y - x] += j - i
            c = sum(marked[e][r] + x == marked[f][r] + y
                    for r in marked[e].keys() & marked[f].keys())
            check(c == D[y - x], "diferencia de índices")
            repeated = max(repeated, c)
            energy_total += (j - i) * c * c
        for d, length in direct.items():
            check(length * abs(m - l) <= 2 * m * l + abs(m - l),
                  "longitud de traslado", d, length)
        check(sum(direct.values()) == last + 1 and max(m, l) < 4 * P ** 2,
              "longitud total", last)
        check(abs(m - l) > 0 and P > K, "intervalos distintos")
    return anchor(marked), repeated, energy_total, len(breaks) - 1


def auxiliary():
    """Diez marcas de un grupo real con un segundo primo común inactivo."""
    P, n, r, s = 4 ** 7, 4 ** 19, 16411, 17077
    K, t0 = n // P ** 2, 470
    S = primes(P, 3 * P // 2)
    pairs = ((17807, 21139), (17987, 20599), (18097, 21377), (18199, 20543),
             (18367, 21799), (18433, 20357), (18451, 21191), (18481, 19219),
             (18593, 20549), (19139, 20563))
    sites = {}
    a = {r: 0, s: 0}
    for p, q in pairs:
        m = p * q
        y = (t0 * m // (r * s) + 1) * r * s
        check(m % r == 3066 and p not in a and q not in a, "producto", m)
        check(n <= 2 * y and 4 * y <= 3 * n and y // m == t0, "índice", y)
        a[p], a[q] = y % p, y % q
        sites[m] = y
    check(len(set(sites.values())) == len(pairs), "diagonal")
    for p in S:
        bad = {y % p for y in sites.values()}
        if p not in a:
            a[p] = next(j for j in range(len(bad) + 1) if j not in bad)
    check(set(a) == set(S), "banda auxiliar")
    for e in pairs:
        m = e[0] * e[1]
        y = sites[m]
        labels = hits(y, a)
        check(labels == {r, s, *e} and len(labels) ** 2 <= 4 * len(S), "sitio", e)
        check(all(2 * K * abs(x - z) > 81 * P for x, z in combinations(labels, 2)),
              "espaciado", e)
        check(y == origin(e, a) + t0 * m, "origen", e)
    # Dos cuentas de las alineaciones. Una por índice y otra por cambio de parte entera.
    total = smallest = largest = 0
    for m, m1 in combinations(sites, 2):
        y, z = sites[m], sites[m1]
        h, nu = (m - m1) // r, (y - z) // r
        g = gcd(h, nu)
        check((nu // g) % s == 0 and abs(h) < P, "divisor auxiliar")
        by_index = 0
        for t in range(t0, K):
            lo = max(0, t * m + 1 - y, t * m1 + 1 - z)
            hi = min(n // 4, (t + 1) * m - y, (t + 1) * m1 - z)
            if lo <= hi:
                k = nu - t * h
                check(gcd(h, k) == g and (y - t * m - z + t * m1) == k * r,
                      "identidad primitiva")
                height = max(abs(h), abs(k)) // g
                smallest = min(smallest or height, height)
                largest = max(largest, height)
                by_index += hi - lo + 1
        breaks = {0, n // 4 + 1}
        for size in (m, m1):
            breaks.update(range((t0 + 1) * size - sites[size] + 1, n // 4 + 1, size))
        cuts = sorted(breaks)
        by_cut = sum(j - i for i, j in zip(cuts, cuts[1:])
                     if (y + i - 1) // m == (z + i - 1) // m1)
        check(by_index == by_cut > 0, "traslado de la estrella", m, m1)
        check((by_cut - 1) * abs(m - m1) <= 2 * m * m1, "longitud", by_cut)
        total += by_cut
    return len(pairs), total, smallest, largest


def trial():
    P, K = 47, 32
    n = P * P * K
    S = primes(P, 2 * P - 1)
    tests = []
    for seed in range(12):
        # Incluye dos centros, cada uno por debajo de la poda, si seed=0.
        a = {p: ((1234 if i % 2 else 4567) + seed * (p * i + i ** 3 + 71)) % p
             for i, p in enumerate(S)}
        z = {e: origin(e, a) for e in combinations(S, 2)}
        marked = {}
        for e, b in z.items():
            m = e[0] * e[1]
            marks = {}
            for t, y in enumerate(range(b, 3 * n // 4 + 1, m)):
                labels = hits(y, a)
                if len(labels) ** 2 <= 4 * len(S):
                    for r in labels.difference(e):
                        check(r not in marks, "tercero repetido")
                        marks[r] = t
            if marks:
                marked[e] = marks
        tests.append(alignment(marked, z, n // 4, P, K))
    check(max(t[1] for t in tests) >= 1, "sin alineaciones")
    return sum(t[0] for t in tests), sum(t[2] for t in tests)


def main():
    if sys.argv[1:] == ["--self-test"]:
        rectangles(True)
        check(False, "la mutación escapó")
    check(not sys.argv[1:], "uso", sys.argv[1:])
    print("Márgenes", exponents())
    print("Rectángulos", rectangles(False))
    print("Puntos y planos", incidence())
    print("Dos listas", examples())
    print("Auxiliar común", auxiliary())
    print("Anclajes", trial())
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
