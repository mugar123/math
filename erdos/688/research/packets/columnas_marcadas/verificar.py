"""Contrastes finitos de B-263. Solo usa la biblioteca estándar."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, prod


def check(ok, *message):
    if not ok:
        print("VIOLATION:", *message)
        raise SystemExit(10)


def rank(rows, q):
    """Eliminación de filas independientes en el cuerpo primo."""
    basis = {}
    for original in rows:
        row = [x % q for x in original]
        for j in range(len(row)):
            a = row[j]
            if not a:
                continue
            if j not in basis:
                inv = pow(a, -1, q)
                basis[j] = [(x * inv) % q for x in row]
                break
            row = [(x - a * y) % q for x, y in zip(row, basis[j])]
    return len(basis)


def matrix(q, m, b, t, omit_shift):
    """Columnas U, X, Y, en el orden de las cifras que se van liberando."""
    sigma = (m + 3 * b + 1) // 2
    rows = []
    for i in range(m):
        r = [0] * (3 * m)
        r[i], r[m + i], r[2 * m + i] = 1, t * t, t
        if not omit_shift and sigma <= i:
            r[m + i - (m - sigma)] += t
        rows.append(r)
    for j in range(b):
        jet = [0 if i < j else comb(i, j) * pow(t, i - j, q) % q
               for i in range(m)]
        rows.append([0] * m + jet + [0] * m)
    return rows


def projections(omit_shift):
    cases = [(17, 7, 1, 4), (19, 12, 2, 4), (11, 13, 3, 4),
             (7, 26, 8, 3)]
    singles = pairs = triples = duals = overlaps = 0
    for q, m, b, labels in cases:
        sigma = (m + 3 * b + 1) // 2
        length = m + b
        width = m + sigma
        a = {t: matrix(q, m, b, t, omit_shift) for t in range(1, labels + 1)}
        sizes = range(m, length + 1) if b < 8 else [m, m + 1, length - 1, length]
        for t in a:
            for c in sizes:
                check(rank([r[:c] for r in a[t][:c]], q) == c, "fila", q, t, c)
                singles += 1
        for t, u in combinations(a, 2):
            for c, d in product(sizes, repeat=2):
                block = [r[:c + d] for r in a[t][:c] + a[u][:d]]
                check(rank(block, q) == c + d, "pareja", q, t, u, c, d)
                pairs += 1
            base = [r[:width] for r in a[t][:m] + a[u][:m]]
            check(rank(base, q) == width, "dos etiquetas por bloque", q, t, u)
            overlap = 2 * length - rank([r[:width] for r in a[t] + a[u]], q)
            check(overlap == 2 * length - width > 0, "solapamiento", q, t, u)
            overlaps += 1
        for t, u, v in combinations(a, 3):
            check(rank(a[t][:m] + a[u][:m] + a[v][:m], q) == 3 * m,
                  "ternas", q, t, u, v)
            triples += 1
    # También en el mutante han pasado hasta aquí las filas, pares y ternas.
    for q, m, b, labels in cases:
        width = m + (m + 3 * b + 1) // 2
        a = {t: [r[:width] for r in matrix(q, m, b, t, omit_shift)]
             for t in range(1, labels + 1)}
        for t, u, v in combinations(a, 3):
            z = [0] * width
            equations = ([r + r for r in a[t]] + [r + z for r in a[u]]
                         + [z + r for r in a[v]])
            common = 3 * (m + b) - rank(equations, q)
            check(common == 0, "frecuencia triple", (q, m, b, t, u, v),
                  "dimensión", common, "tras", pairs, "rangos de pareja")
            duals += 1
    return singles, pairs, overlaps, triples, duals


def columns():
    """Enumeración en dimensión seis, sin usar el cálculo de rangos."""
    q = 7
    primes = (11, 13, 17)
    weights = [prod(primes) // p for p in primes]
    mass = sum(weights)
    counts, cells, blocks = Counter(), Counter(), defaultdict(list)
    excess = factorial = total = multiple = 0
    for y1, y0, x1, x0, u1, u0 in product(range(q), repeat=6):
        active = []
        for t in (1, 2, 3):
            low = u0 + t * y0 + t * t * x0
            high = u1 + t * (x0 + y1) + t * t * x1
            if low % q == high % q == 0:
                active.append(t - 1)
        d = len(active)
        for t in active:
            counts[y1, y0, x1, x0, t] += 1
        for pair in combinations(active, 2):
            cells[y1, y0, pair] += 1
        if d >= 2:
            excess += d - 1
            factorial += d * (d - 1)
            total += d * d
            multiple += 1
            row = [d * (mass * (i in active) - d * weights[i]) for i in range(3)]
            blocks[y1, y0, x1].append(row)
    check(len(counts) == 3 * q**4 and set(counts.values()) == {1}, "cuentas simples")
    check(len(cells) == 3 * q**2 and set(cells.values()) == {1}, "cuentas dobles")
    check(total == factorial + excess + multiple, "normalización", total)
    check(total != factorial + 2 * excess - multiple, "no discrimina la masa errónea")
    check(factorial == 6 * q**2 and multiple == 3 * q**2 - 2, "triple común")
    marks = signs = maximum = without = 0
    for rows in blocks.values():
        direct = dual = -1
        for mark in product((0, 1), repeat=len(rows)):
            value = sum(abs(sum(r[i] for j, r in enumerate(rows) if mark[j] == z))
                        for i in range(3) for z in range(2))
            direct = max(direct, value)
            marks += 1
        for s in product((-1, 1), repeat=6):
            value = sum(max(sum(r[i] * s[3 * z + i] for i in range(3))
                            for z in range(2)) for r in rows)
            dual = max(dual, value)
            signs += 1
        check(direct == dual, "marca común", rows, direct, dual)
        maximum += direct
        without += sum(abs(sum(r[i] for r in rows)) for i in range(3))
    check(maximum > without, "la marca no cambia ninguna ventana")
    return multiple, total, len(blocks), marks, signs, str(Fraction(maximum, 2 * mass * total))


def kernel(radius, depth):
    c = Counter({0: 1})
    for _ in range(2 * depth):
        nxt = Counter()
        for i, v in c.items():
            for j in range(-radius, radius + 1):
                nxt[i + j] += v
        c = nxt
    return c


def placements():
    """Pesos enteros de una elección doble y reducción de una plaza módulo 8."""
    trials = residues = endpoints = 0
    for a, depth in ((1, 2), (2, 3), (3, 2), (4, 2)):
        c = kernel(a, depth)
        z = sum(c.values())
        check(z == (2 * a + 1)**(2 * depth), "masa del núcleo", a, depth)
        check(max(c.values()) * (2 * a + 1) <= z, "altura del núcleo")
        for r in range(8):
            part = sum(v for i, v in c.items() if i % 8 == r)
            check(abs(8 * part - z) * (2 * a + 1) <= 8 * z, "plaza", r)
            residues += 1
        for p, q in ((37, 41), (43, 53)):
            check(4 * a * depth < p, "ambigüedad de plaza")
            period = 8 * p * q
            for b, d in ((0, 1), (2, q - 1), (p - 2, 0), (17, 8)):
                terms = {}
                for i, j in product(c, repeat=2):
                    y = b + i + p * (((d + j - b - i) * pow(p, -1, q)) % q)
                    x = (y + p * q * (((1 - y) * pow(p * q, -1, 8)) % 8)) % period
                    check(x not in terms, "colisión en la carta", x)
                    terms[x] = c[i] * c[j]
                check(sum(terms.values()) == z * z, "suma en el período")
                for start, size in ((1, period), (0, period - 1),
                                    (13, 2 * period + 1), (period - 2, 491)):
                    value = 0
                    for x in range(start + (1 - start) % 8, start + size, 8):
                        i, j = (x - b + p // 2) % p - p // 2, (x - d + q // 2) % q - q // 2
                        value += c[i] * c[j]
                        if abs(i) == 2 * a * depth and c[j]:
                            endpoints += 1
                    target = sum(v * ((start + size - 1 - x) // period
                                      - (start - 1 - x) // period) for x, v in terms.items())
                    check(value == target, "carta y recorrido", p, q, b, d, start, size)
                    check(abs(period * value - size * z**2) <= period * z**2, "resto")
                    trials += 1
    check(endpoints > 0, "falta un extremo del soporte")
    return residues, trials, endpoints


def conditioning():
    """Cuatro elecciones con colisiones por plaza y por posición."""
    q = 17
    options = tuple(range(q))
    tasks = range(4)
    bad = {}
    for i, j in combinations(tasks, 2):
        bad[i, j] = {(x, y) for x, y in product(options, repeat=2)
                     if (j == i + 1 and (2 * x + 1) % q == y)
                     or (i == 0 and j == 3 and (2 * y + 1) % q == x)
                     or (j == i + 2 and x == y == 0)}
    for i in tasks:
        check(8 * sum(len(v) for pair, v in bad.items() if i in pair) <= q * q,
              "presupuesto de colisiones", i)
    subsets = [s for k in range(1, 5) for s in combinations(tasks, k)]
    laws = {s: Counter() for s in subsets}
    good = moment = 0
    for xs in product(options, repeat=4):
        if any((xs[i], xs[j]) in forbidden for (i, j), forbidden in bad.items()):
            continue
        good += 1
        for s in subsets:
            laws[s][tuple(xs[i] for i in s)] += 1
        moment += prod(1 + ((x + i) % 4) for i, x in enumerate(xs))
    check(0 < good < q**4, "suceso de compatibilidad")
    for s, law in laws.items():
        check(max(law.values()) * (3 * q)**len(s) <= good * 4**len(s),
              "ley condicionada", s)
    bound = prod(q + 2 * sum((x + i) % 4 for x in options) for i in tasks)
    check(moment * q**4 <= good * bound, "momento condicionado")
    return good, len(laws), sum(len(x) for x in laws.values())


def displacement():
    """Un movimiento entero con tres filas, conservando el orden y las parejas."""
    n = 50000
    primes = (101, 103, 107)
    start = 1234
    slots = {p: set(range(start % p, n + 1, p)) for p in primes}
    rows = {p: set() for p in primes}
    degree = Counter(y for p in primes for y in slots[p])
    moved = {}
    used = set()
    for y in sorted(degree):
        residue = 0 if degree[y] == 3 else 1 if degree[y] == 2 else 2
        feasible = [x for x in range(max(1, y - 24), min(n, y + 24) + 1)
                    if x % 8 == residue and x != y and x not in used]
        check(bool(feasible), "sin destino", y)
        x = min(feasible, key=lambda a: (abs(y - a), a))
        moved[y] = x
        used.add(x)
        for p in primes:
            if y in slots[p]:
                rows[p].add(x)
    for p in primes:
        check(sorted(rows[p]) == [moved[y] for y in sorted(slots[p])], "orden", p)
        check(not slots[p].intersection(rows[p]), "acierto conservado", p)
    comparisons = 0
    for p, r in combinations(primes, 2):
        for a in range(1, n + 1, p * r):
            before = sum(a <= y < a + p * r for y in slots[p] & slots[r])
            after = sum(a <= x < a + p * r for x in rows[p] & rows[r])
            check(before == after, "bloque de producto", p, r, a)
            comparisons += 1
    old = sum(y + p in slots[p] for p in primes for y in slots[p])
    new = sum(x + p in rows[p] for p in primes for x in rows[p])
    high = sum(d for d in degree.values() if d >= 2)
    check(old > 2 * high >= new, "pasos", old, new, high)
    return comparisons, max(abs(x - y) for y, x in moved.items()), old, new, high


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    ranks = projections(args.self_test)
    print("CONTROL_OK rangos", ranks, "marcas", columns(), "pesos", placements(),
          "condición", conditioning(), "pasos", displacement())


if __name__ == "__main__":
    main()
