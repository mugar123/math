"""B-305. Contrastes enteros de estrellas, centros y multiplicadores comunes."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, gcd, isqrt, prod
import sys


class Violation(Exception):
    pass


def require(ok, *message):
    if not ok:
        raise Violation(" ".join(map(str, message)))


def pair(u, v):
    return min(u, v), max(u, v)


def star_table(d, k):
    """Filas entrantes, columnas salientes. Un diccionario por emparejamiento."""
    tables = [dict() for _ in range(k)]
    m = d // 2
    for i in range(d):
        h = m if d % 2 or i < m else m - 1
        require(h >= k + 3, "estrella corta", i, h)
        for a in range(1, h + 1):
            incoming = pair(i, (i + a) % d)
            for shift, table in enumerate(tables, start=2):
                b = 1 + (a - 1 + shift) % h
                outgoing = pair((i - 1) % d, (i - 1 - b) % d)
                require(incoming not in table, "fila repetida", i, a)
                require(set(incoming).isdisjoint(outgoing), "paso no disjunto", d, i, a, b)
                table[incoming] = outgoing
    return tables


def test_stars():
    cases = edges = 0
    for d in range(12, 57):
        pairs = set(combinations(range(d), 2))
        for k in sorted({2, min(5, (d - 1) // 2 - 3), (d - 1) // 2 - 3}):
            tables = star_table(d, k)
            rev = []
            for t in tables:
                require(set(t) == set(t.values()) == pairs, "permutación", d, k)
                rev.append({v: u for u, v in t.items()})
            for side in (tables, rev):
                for e in pairs:
                    options = [side[j][e] for j in range(k)]
                    require(len(set(options)) == k, "opciones repetidas", d, k, e)
                    require(len(set.intersection(*map(set, options))) == 1, "centro", d, e)
            cases += 1
            edges += k * len(pairs)
    # La media en las imágenes de las cuatro letras de una transición.
    d = 13
    marked = {(1, 5), (2, 6), (4, 9), (3, 10)}
    total = hit = occurrences = 0
    for p, q, r, s in permutations(range(d), 4):
        count = sum(pair(x, y) in marked for x in (p, q) for y in (r, s))
        total += 1
        hit += count > 0
        occurrences += count
    require(occurrences * comb(d, 2) == total * 4 * len(marked), "media de marcas")
    require(hit < occurrences, "solapamiento de marcas")
    return cases, edges, hit


def center(t, e, u, f):
    m, h = prod(e), prod(f)
    require(m != h, "productos iguales")
    return Fraction(m * u - h * t, m - h)


def incident(y, p, a):
    return (y.numerator - a * y.denominator) % p == 0


def test_centers(mutant):
    # La etiqueta compartida 13 se pierde al simplificar la fracción.
    t, u, e, f = 1, 14, (13, 17), (13, 43)
    y = center(t, e, u, f)
    x, z = t + 2 * prod(e), u + 2 * prod(f)
    require(y == Fraction(-15, 2) and (z - x) % 53 == 0, "caso de cancelación")
    require(incident(y, 53, x) and incident(y, 43, u), "pérdida del primo nuevo")
    for p in (e if mutant else set(e).difference(f)):
        require(incident(y, p, t), "etiqueta", p, "perdida al reducir", y)
    require(not incident(y, 13, t), "etiqueta común conservada")
    # Se contrastan las dos ramas de la disyunción de divisibilidad.
    primes = (11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
    states = [(1 + k * prod(e), e) for e in combinations(primes, 2) for k in range(3)]
    exceptional = regular = overlap = 0
    for (t, e), (u, f) in combinations(states, 2):
        if e == f:
            continue
        a, b = prod(e), prod(f)
        y = center(t, e, u, f)
        for q in set(e).difference(f):
            require(incident(y, q, t), "etiqueta entrante", t, e, u, f, q)
        overlap += not set(e).isdisjoint(f)
        for p in set(primes).difference(e, f):
            vals = [j for j in range(1, 11) if (t - u + j * (a - b)) % p == 0]
            if (a - b) % p == 0:
                exceptional += len(vals)
            else:
                require(len(vals) <= 1, "dos pendientes por primo")
                for j in vals:
                    require(incident(y, p, t + j * a), "centro reducido", p, t, u, j)
                regular += len(vals)
    require(exceptional > 0 and regular > 0 and overlap > 0, "cobertura de casos")
    return regular, exceptional, overlap


def test_grouping():
    # Cada pendiente se ensaya con varios factores k. Hay signos y denominadores distintos.
    # El segundo recuento elimina repeticiones por centro antes de cobrar b.
    primes = (101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157)
    t, A = 5, 37 * 41
    leaves = {i + 1: set(primes[2*i:2*i+2]) for i in range(len(primes)//2)}
    residues = {p: t + a * A for a, pair_set in leaves.items() for p in pair_set}
    slopes = {Fraction(d * a - p, d) for a, pair_set in leaves.items()
              for p in pair_set for d in range(1, 25)}
    slopes.update((Fraction(-3, 2), Fraction(23, 7)))
    centers = {t + A * h: h for h in slopes}
    known = {y: {p for p in primes if incident(y, p, residues[p])} for y in centers}
    total = sum(map(len, known.values()))
    load = Counter(p for labels in known.values() for p in labels)
    square = sum(c*c for c in load.values())
    require(total**2 <= len(primes) * square, "Cauchy de centros")
    max_common = max(len(i & j) for i, j in combinations(known.values(), 2))
    require(square <= total + max_common * len(centers) * (len(centers)-1),
            "suma de intersecciones")
    # Se proyectan datos de (11) sin exigir que el segundo producto sea semiprimo.
    primitive = large = repetitions = equal_centers = 0
    for y, h in centers.items():
        C, d = h.numerator, h.denominator
        for a, labels in leaves.items():
            if not labels.intersection(known[y]) or C == a*d:
                continue
            seen = set()
            count = 0
            for k in range(1, 22):
                other_t, other_A = t + C*k, A - d*k
                require(gcd(abs(other_t - t), abs(A - other_A)) == k, "factor común")
                require(center(t, (A,), other_t, (other_A,)) == y, "centro repetido")
                diff = other_t + a * other_A - t - a * A
                for b in range(1, 30):
                    if diff % b:
                        continue
                    g = gcd(b, k)
                    require((C - a*d) % (b//g) == 0, "divisor reducido")
                    if g <= 2:
                        primitive += 1
                        count += 1
                        seen.add(b)
                    else:
                        large += 1
            base = abs(C - a*d)
            divisors = sum(base % j == 0 for j in range(1, base + 1))
            require(len(seen) <= 2*divisors, "coste común de b")
            repetitions += count - len(seen)
            equal_centers += 1
    require(primitive and large and repetitions and equal_centers <= total,
            "centros activados", primitive, large, repetitions, equal_centers)
    return len(centers), total, max_common, primitive, large, repetitions


def test_query():
    # Masa por estado y media sobre j en una caja reducida.
    n, H, Y = 77, 3, 2
    atoms = Counter()
    coordinates = list(permutations(range(6), 2))
    for j in range(1 - 4*H*Y, n + 4*H*Y + 1):
        for p, q in coordinates:
            y = (p%2 - q%2, (p//2)%2 - (q//2)%2, int(p > 3) - int(q > 3), 0)
            for x0 in range(H):
                for x1 in range(H):
                    for x2 in range(H):
                        t = j + x0*y[0] + x1*y[1] + x2*y[2]
                        if 1 <= t <= n:
                            atoms[t] += H
    require(set(atoms) == set(range(1, n+1)), "extremos de consulta")
    require(set(atoms.values()) == {len(coordinates) * H**4}, "multiplicidad en j")
    return len(atoms), atoms[1]


def test_lists():
    # Bordes de bloques de tamaños 1,2,2 sobre listas sin repetición.
    values = range(1, 10)
    count = Counter()
    for c, a1, a2, b1, b2 in permutations(values, 5):
        count[c, a1 + a2, b1 + b2] += 1
    mass = prod(range(5, 10))
    require(sum(count.values()) == mass, "masa de listas")
    for (c, a, b), n in count.items():
        first = sum(x + y == a for x, y in permutations(set(values) - {c}, 2))
        require(first <= 8 and n <= 6 * first, "átomos", c, a, b)
        require(n * 9 * 7 * 5 <= mass, "cota por dos exposiciones", c, a, b)
    return len(count), max(count.values())


def prime(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p) + 1))


def integer_example():
    n = 10**19
    s, c, C = 10**18 + 1, 15048, 10019983
    b = 2 * c
    B = 3 * c
    require(n**369 < B**2000 < n**524 and B**4 <= n, "ventana")
    e, f = (9900113, 9908299), (9900091, 9908321)
    A, F = prod(e), prod(f)
    r, R = 9940027, 9940039
    ps = [10019909, 10019923, 10019929, 10019939, 10019941,
          10019951, 10019957, 10019963, 10019969]
    qs = [9960029, 9960059, 9960107, 9960163, 9960217,
          9960239, 9960347, 9960479, 9960673]
    t, u = s + c * C * r, s + c * C * R
    Y = center(t, e, u, f)
    require(Y == t + C * A and Y == u + C * F and Y > n, "centro exterior")
    require(A - F == c * (R - r) == 6 * b, "energía de las diferencias")
    positions = {s, t, u}
    assigned = {C: s, r: s, R: s, e[0]: t, e[1]: t, f[0]: u, f[1]: u}
    data = []
    for p, q in zip(ps, qs, strict=True):
        a = C - p
        x, z = t + a * A, u + a * F
        v = x + b * p * q
        require(x != z and z - x == p * (A - F), "desplazamiento", a)
        require(v == z + b * p * (q - 6), "cierre", a)
        require(gcd(A - F, p) == 1 and incident(Y, p, x), "primo regular", p)
        require(positions.isdisjoint([x, z, v]), "sitios repetidos", a)
        positions.update((x, z, v))
        for key, site in ((p, x), (q, x), (q - 6, z)):
            require(key not in assigned, "etiqueta repetida", key)
            assigned[key] = site
        data.append((a, x, z, v, p, q))
    # Dos primos para el primer salto y dos para la salida de cada cierre.
    extras = (p for p in range(10030001, 10100000, 2) if prime(p))
    start = pair(next(extras), next(extras))
    t0 = s - prod(start)
    positions.add(t0)
    for p in start:
        assigned[p] = s

    def hits(site):
        return {p for p, x in assigned.items() if (site - x) % p == 0}
    require(hits(t0) == set(start), "origen", hits(t0))
    require(all(1 <= x <= n for x in positions), "extremos del intervalo")
    d = 26
    fill = {}
    for site in sorted(positions - {t0}):
        new = []
        while len(hits(site)) < d:
            p = next(extras)
            if all((site - u) % p for u in positions - {site}):
                assigned[p] = site
                new.append(p)
        fill[site] = new
    require(all(prime(p) and n**368 < p**1000 <= n**369 for p in assigned), "banda")
    require(min(assigned) > len(positions) and min(assigned)**3 > n, "completar clases")
    tables = star_table(d, 2)
    orders = {}

    def place(site, labels):
        order = dict(labels)
        require(len(set(order.values())) == len(order), "índices", site)
        pool = sorted(hits(site).difference(order.values()))
        for i in range(d):
            if i not in order:
                order[i] = pool.pop()
        require(set(order.values()) == hits(site), "permutación incompleta", site)
        orders[site] = order

    def single(site, before, after):
        # i=0, hoja entrante 1 y hoja saliente 3, giro 2.
        place(site, {0: before[0], 1: before[1], d-1: after[0], d-4: after[1]})
    place(s, {0: start[0], 1: start[1], d-1: C, d-4: r, d-5: R})
    single(t, (C, r), e)
    single(u, (C, R), f)
    for a, x, z, v, p, q in data:
        single(x, e, (p, q))
        single(z, f, (p, q - 6))
        # Columna de hoja 4, dos preimágenes de hojas 1 y 2.
        place(v, {0: p, 1: q, 2: q-6, d-1: fill[v][0], d-5: fill[v][1]})

    def step(site, before, index):
        order = orders[site]
        inv = {p: i for i, p in order.items()}
        coded = pair(*(inv[p] for p in before))
        out = pair(*(order[j] for j in tables[index][coded]))
        require(set(before + out) <= hits(site), "cambio inválido")
        return out

    def walk(a, bits):
        site, current = t0, start
        path, seen = [], set(hits(site))
        bs = (1, c, a, b)
        require(len(set(bs)) == 4 and max(bs) <= 3*c and min(bs) > 0, "lista común")
        for multiplier, idx in zip(bs, bits, strict=True):
            site += multiplier * prod(current)
            labels = hits(site)
            require(seen & labels == set(current), "reaparición", a, site, seen & labels)
            seen.update(labels)
            current = step(site, current, idx)
            path.append((site, current))
        return path
    for a, x, z, v, p, q in data:
        left, right = walk(a, (0, 0, 0, 1)), walk(a, (1, 0, 0, 0))
        require(left[-1] == right[-1] and left[-1][0] == v, "estados distintos")
        require(all(l != h for l, h in zip(left[:-1], right[:-1], strict=True)), "fusión previa")
        require(left[2][0] == x and right[2][0] == z, "sitio previo")
        require((z - x) % b == 0, "divisibilidad final")
        require(gcd(b, gcd(abs(u-t), abs(A-F))) == b, "factor heredado")
    return len(data), len(positions), len(assigned), Y.numerator


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit(2)
    try:
        centers = test_centers(len(sys.argv) > 1)
        grouping = test_grouping()
        query = test_query()
        stars = test_stars()
        lists = test_lists()
        example = integer_example()
    except Violation as err:
        print("VIOLATION:", err)
        return 10
    print("CONTROL_OK", centers, stars, grouping, query, lists, example)
    return 0


if __name__ == "__main__":
    sys.exit(main())
