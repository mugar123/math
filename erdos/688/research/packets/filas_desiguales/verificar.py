#!/usr/bin/env python3
"""B-342. Perfiles, ternas de índices, caminos, criba y predicciones exactas."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd, isqrt, lcm, prod


class Violation(ValueError):
    """Una identidad o requisito del control no se cumple."""


def check(condition, *details):
    if not condition:
        raise Violation(" ".join(map(str, details)))


def prime(q):
    return q > 1 and all(q % d for d in range(2, isqrt(q) + 1))


def gaps():
    p, p1, a, a1, b, b1 = 49500, 49501, 36817, 36821, 48990, 49020
    low, high, short, top = 72900, 72920, 97000, 97100
    block, rich, words = 3600, 1850, 1000
    unit = 100000
    j, h = unit - short, unit - high
    values = (
        3 * low - 2 * unit,
        5 * low - 3 * unit,
        h - 4 * (block + j),
        2 * rich - block - (high - low),
        unit - top - rich - words,
        a * unit - low * (unit - p),
        high * (unit - p1) - a1 * unit,
        b * unit - short * (unit - p),
        top * (unit - p1) - b1 * unit,
        (unit - top - rich - words) * (unit - p1) - 20 * unit,
        a - (34000 + unit - p - b + 100),
        (block - j) * (unit - p1) - 100 * unit,
        block * (unit - p1) - (unit - p - b + 100) * unit,
    )
    check(min(values) > 0, "holguras", values)
    check(a * sum(F(1, factorial(i)) for i in range(7)) > unit, "serie de e")
    # En (21) se admite 0 < epsilon <= .005 y lambda = epsilon/10.
    eps = 500
    scale = unit - top
    tmax = unit + top - short - low
    threshold = 2000
    saving = threshold - block + scale
    sigma = 135322
    sharp = (
        scale - rich - eps // 10,
        h - eps - 4 * 2000,
        low - j - threshold - tmax,
        5 * saving - 2 * (2 * eps + threshold),
        2 * scale - block - 2 * (top - short + eps // 10),
        4 * a - sigma,
        block * (unit - p1) - (a1 - sigma + unit) * unit,
        4 * (sigma - p1 - a1 - b) - 10,
        b1 - sigma + p + a,
        4 * (unit - p1) - unit,
    )
    check(min(sharp) > 0, "holguras de caminos y de la ventana", sharp)
    return values, sharp


def counts(n, primes, phases):
    d = [0] * (n + 1)
    for r in primes:
        first = 1 + (phases[r] - 1) % r
        for x in range(first, n + 1, r):
            d[x] += 1
    return d


def rows():
    n = 30047
    P, A, B = (37, 43), (31, 41), (59, 61, 67)
    primes = P + A + B
    check(all(prime(r) for r in primes), "etiquetas")
    sa, sb = [sum(F(1, r) for r in group) for group in (A, B)]
    records = []
    for mode in range(4):
        phases = {r: (0, 1, r // 2, (113 + 11 * r + r // 3) % r)[mode]
                  for r in primes}
        dp, da, db = (counts(n, g, phases) for g in (P, A, B))
        w = sum(max(p + a + b - 1, 0) for p, a, b in zip(dp, da, db))
        profile = Counter(zip(dp, da, db))
        err = sum(t * (max(a - 1, 0) / sa - max(b - 1, 0) / sb) ** 2
                  for (_, a, b), t in profile.items())
        crt_error = (len(A) / sa + len(B) / sb) ** 2
        check(err <= 2 * w / (sa * sb) + crt_error, "excesos", mode)
        marked = sum(t * p for (p, a, b), t in profile.items() if a or b)
        diff = sum(t * p * abs(a / sa - b / sb)
                   for (p, a, b), t in profile.items())
        excess = max(F(), diff - w * (1 / sa + 1 / sb))
        check(marked <= w and excess ** 2 <= sum(p * p for p in dp) * err,
              "Cauchy con multiplicidad", mode)
        spatial = mass = 0
        for p in P:
            first = 1 + (phases[p] - 1) % p
            xlist = list(range(first, n + 1, p))
            m = len(xlist)
            shifted = {q: (1 + (phases[q] - first) * pow(p, -1, q)) % q
                       for q in A + B}
            ua, ub = (counts(m, g, shifted)[1:] for g in (A, B))
            check(ua == [da[x] for x in xlist], "índices largos", p, mode)
            check(ub == [db[x] for x in xlist], "índices cortos", p, mode)
            na, nb = sum(ua), sum(ub)
            tv2 = sum(abs(F(x, na) - F(y, nb)) for x, y in zip(ua, ub))
            raw = sum(abs(x / sa - y / sb) for x, y in zip(ua, ub))
            check(m * tv2 <= raw + abs(na / sa - m) + abs(nb / sb - m),
                  "cambio de masa", p)
            spatial += raw
            mass += sum(x + y > 0 for x, y in zip(ua, ub))
        check(spatial == diff and mass == marked, "filas frente a sitios", mode)
        records.append((w, marked, sum(p * b for p, b in zip(dp, db))))
    check(records[0] != records[1], "centros en el borde")
    return records


def det(b0, b1, b2, B):
    return ((b1 - b0) * (B[b2] - B[b0])
            - (b2 - b0) * (B[b1] - B[b0]))


def data():
    yield (1245, {167: 2, 179: 411, 191: 820, 197: 319, 227: 636},
           {409: 2, 421: 169, 433: 336, 223: 56, 317: 2, 347: 169})
    yield (21042, {491: 1474, 547: 6683, 571: 11892, 563: 17101},
           {5209: 1474, 4091: 3139, 6311: 983, 6359: 1965, 3947: 1})
    yield (410, {83: 1, 107: 140, 131: 279, 89: 1, 101: 140, 113: 279},
           {139: 1, 151: 90, 163: 84})


def audit(m, A, B, drop_indices=False):
    check(not (A.keys() & B.keys()), "franjas comunes")
    check(all(prime(r) and r * r > m for r in (*A, *B)), "longitudes")
    check(min(A) ** 3 > 2 * max(B) ** 2, "cota de determinante")
    check(min(A) * min(B) * min(min(A), min(B)) > 2 * m ** 2,
          "cota de producto en el sitio")
    check(all(1 <= z <= b for b, z in B.items()), "primer término")
    X = {a: set(range(1 + (r - 1) % a, m + 1, a)) for a, r in A.items()}
    Y = {b: list(range(z, m + 1, b)) for b, z in B.items()}
    contacts, tests = {}, defaultdict(list)
    for b in B:
        contacts[b] = {(a, j) for j, x in enumerate(Y[b]) for a in A if x in X[a]}
        check(len(contacts[b]) == sum(len(X[a].intersection(Y[b])) for a in A),
              "contactos", b)
        for tri in combinations(sorted(contacts[b]), 3):
            if len({j for _, j in tri}) < 3:
                continue
            check(len({a for a, _ in tri}) == 3, "repetición larga", b)
            key = tuple((a, 0 if drop_indices else j) for a, j in tri)
            tests[key].append(b)
    lone, conflict = set(), set()
    lines = defaultdict(list)
    high_g = triangles = 0
    for tri, points in tests.items():
        if len(points) < 2:
            lone.update(points)
            continue
        divisor = prod(a for a, _ in tri)
        for triple in combinations(points, 3):
            d = det(*triple, B)
            check(d % divisor == 0 and d == 0, "índices incompatibles", triple,
                  "determinante", d, "producto", divisor)
            triangles += 1
        for b, c in combinations(sorted(points), 2):
            g = gcd(c - b, B[c] - B[b])
            u, v = (B[c] - B[b]) // g, (c - b) // g
            d = v * B[b] - u * b
            check(d * g == c * B[b] - b * B[c] and abs(d) <= max(B) ** 2,
                  "altura del numerador", b, c)
            high_g = max(g, high_g)
            check(gcd(g, divisor) == 1, "dirección con factor largo", b, c)
            check(gcd(d, v) == 1 and gcd(b * c, v) == 1, "fracción", b, c)
            for a, j in tri:
                check((u + j * v) % a == 0 and (v * A[a] - d) % a == 0,
                      "congruencia de centro", b, c, a, j)
        for b in points:
            lines[b].append((set(tri), (u, v, d)))
    for b, labels in lines.items():
        for (t1, l1), (t2, l2) in combinations(labels, 2):
            if l1 != l2 and len(t1 & t2) == 2:
                conflict.add(b)
    support = defaultdict(set)
    used = defaultdict(set)
    kept = []
    for b in B:
        if b in lone or b in conflict or len({j for _, j in contacts[b]}) < 3:
            continue
        choices = {line for _, line in lines[b]}
        check(len(choices) == 1, "unicidad de recta", b)
        _, v, d = choices.pop()
        center = F(d, v)
        for a, j in contacts[b]:
            x = Y[b][j]
            check(0 < abs(v * x - d) <= 2 * m ** 2 and (v * x - d) % (a * b) == 0,
                  "producto de la pareja", a, b, x)
            check(x not in used[center], "repetición en el centro", center, x)
            used[center].add(x)
            support[center].add(a)
            kept.append((a, b, x, center))
    mass = sum(map(len, support.values()))
    total = sum(len(X[a]) for rows_c in support.values() for a in rows_c)
    check(len(kept) <= total, "cuenta sobre los centros")
    for s, t in combinations(support, 2):
        cross = s.numerator * t.denominator - t.numerator * s.denominator
        common = support[s] & support[t]
        check(0 < abs(cross) <= 2 * m ** 3 and
              len(common) <= 4 and cross % prod(common) == 0,
              "centros en común")
    check(mass * mass <= len(A) * (mass + 4 * len(support) ** 2), "soportes")
    owner = {}
    survivors = []
    for a, b, x, c in kept:
        if owner.setdefault(a, c) == c:
            survivors.append((a, b, x))
    repeated = mass - len(owner)
    check(len(kept) - len(survivors) <= repeated * max(map(len, X.values())),
          "coste de asignar un centro a cada larga")
    check(repeated <= 2 * len(support) * (len(support) - 1), "exceso de etiquetas")
    unique = {x for _, _, x in survivors}
    check(2 * (len(survivors) - len(unique)) <= len(A) * (len(A) - 1),
          "sitios comunes tras borrar")
    return (len(tests), triangles, high_g, len(lone), len(conflict), len(support),
            mass, len(kept), len({x for _, _, x, _ in kept}))


def classifications(drop_indices):
    reports = [audit(m, A, B, drop_indices) for m, A, B in data()]
    check(reports[0][1:] == (1, 2, 1, 0, 2, 6, 15, 13), "dos centros", reports)
    check(reports[1][3:6] == (0, 1, 4), "cruce de pruebas adyacentes", reports)
    check(reports[2][3] > 0, "ternas aisladas", reports)
    groups = 0
    for m, A, B in data():
        for k in range(3, len(A) + 1):
            for S in combinations(A, k):
                audit(m, {a: A[a] for a in S}, B)
                groups += 1
    return reports, groups


def sparse_rows():
    n, k = 2_000_000_000, 4
    P = [p for p in range(18000, 19000) if prime(p)][:3]
    B = [b for b in range(17000, 17999) if prime(b)][:8]
    pool = [a for a in range(3400, 14000) if prime(a)]
    check(len(P) == 3 and len(B) == 8 and min(pool) ** 3 > n, "etiquetas")
    check(n ** 500 < min(pool) ** 1359 and
          F(1359, 500) < sum(F(1, factorial(i)) for i in range(10)), "corte")
    Y = {(p, b): list(range(p * b, n + 1, p * b)) for p, b in product(P, B)}
    sites = set().union(*Y.values())
    check(len(sites) == sum(map(len, Y.values())), "sitios comunes")
    check(len(pool) > (k + 2) * len(sites), "número de etiquetas largas")
    assignments = {}
    groups = defaultdict(set)
    skipped = 0
    for pair, row in Y.items():
        for x in row:
            bank = [a for a in pool if a not in assignments]
            taken = 0
            for a in bank:
                if any((x - y) % a == 0 for y in sites if y != x):
                    skipped += 1
                    continue
                groups[pair].add(a)
                assignments[a] = x % a
                taken += 1
                if taken == k:
                    break
            check(taken == k, "elección sin interferencias", pair, x)
    used = len(assignments)
    for a in pool:
        if a not in assignments:
            banned = {x % a for x in sites}
            assignments[a] = next(j for j in range(a) if j not in banned)
    for pair, row in Y.items():
        p, b = pair
        m = n // p
        irow = list(range(b, m + 1, b))
        check([p * i for i in irow] == row, "extremos de la trayectoria", pair)
        forecast = set()
        for i in irow:
            actual = {a for a, z in assignments.items() if (p * i - z) % a == 0}
            check(len(actual) == k and actual <= groups[pair], "predicción", p, b, i)
            forecast.update(actual)
        check(forecast == groups[pair], "grupo", pair)
    for p in P:
        coverage = sum(len(range(1 + (assignments[a] * pow(p, -1, a) - 1) % a,
                                 n // p + 1, a)) for a in assignments)
        check(coverage < n // p, "coste común", p, coverage)
    return n, len(Y), len(sites), used, len(assignments), skipped


def selectors():
    # Ensayo puntual de (15a) tras dejar un solo contacto por grupo y sitio.
    # Tres cortas distintas pueden consultar tres grupos en el mismo sitio.
    labels = (167, 179, 191)
    short = (409, 421, 433)
    groups = tuple(frozenset(s) for j in range(1, len(labels) + 1)
                   for s in combinations(labels, j))
    cases = split = 0
    for selected in combinations(groups, len(short)):
        records = dict(zip(short, selected))
        degree = max(sum(a in s for s in selected) for a in labels)
        for choices in groups:
            successes = sum(bool(choices & records[b]) for b in short)
            check(successes <= degree * len(choices), "decisión común", selected)
            if len(choices) * degree == 1:
                # Una elección distinta para cada corta sí puede acertar en todas.
                adapted = max(sum(a in records[b] for a, b in zip(vector, short))
                              for vector in product(labels, repeat=len(short)))
                check(successes == 1 < adapted == len(short), "elección tras la corta")
                split += 1
            cases += 1
    check(split > 0, "partición sin contraste")
    return cases, split


def sieve():
    cases = 0
    for v in (1, 2, 6, 11, 30, 77):
        phi = lambda t: sum(gcd(i, t) == 1 for i in range(1, t + 1))
        for z in (8, 17, 26):
            small = [r for r in range(2, z + 1) if prime(r)]
            mu = {j: (-1) ** sum(j % r == 0 for r in small)
                  for j in range(1, z + 1)
                  if gcd(j, v) == 1 and all(j % (r * r) for r in small)}
            G = sum(F(1, phi(j)) for j in mu)
            y = {j: F(mu[j], phi(j)) / G for j in mu}
            beta = {i: i * sum(mu[j // i] * y[j] for j in mu if j % i == 0)
                    for i in mu}
            check(beta[1] == 1 and all(abs(beta[i]) <= i for i in mu), "pesos")
            check(all(sum(beta[i] / i for i in mu if i % j == 0) == y[j]
                      for j in mu), "inversión de Möbius")
            main = sum(beta[i] * beta[j] / lcm(i, j) for i in mu for j in mu)
            check(main * G == 1, "identidad de criba")
            coprime = sum(F(1, i) for i in range(1, z + 1) if gcd(i, v) == 1)
            euler = prod(F(r, r - 1) for r in small if v % r)
            check(F(phi(v), v) * sum(F(1, i) for i in range(1, z + 1))
                  <= coprime <= min(G, euler), "suma coprima")
            for start in (1, 47, 98, 307):
                if gcd(start, v) != 1:
                    continue
                progression = range(start, start + 401 * v, v)
                count = sum(prime(x) and x > z for x in progression)
                direct = sum(sum(beta[i] for i in mu if x % i == 0) ** 2
                             for x in progression)
                residue = {}
                for d in {lcm(i, j) for i in mu for j in mu}:
                    residue[d] = sum(x % d == 0 for x in progression)
                    check(abs(d * residue[d] - len(progression)) <= d,
                          "redondeo en la progresión", d)
                expanded = sum(beta[i] * beta[j] * residue[lcm(i, j)]
                               for i in mu for j in mu)
                check(count <= direct == expanded <= len(progression) / G + z ** 4,
                      "cuadrado de criba", v, z, start)
                cases += 1
    return cases


def paths():
    # Se realizan las relaciones de (24) sin imponer la existencia de b.
    # Los dos signos se agrupan con el suelo matemático, también bajo cero.
    v, J, H = 31, 8, 4
    A = [a for a in range(5003, 10000) if prime(a)]
    checked = nontrivial = removed = collisions = 0
    for sign in (-1, 1):
        keys = defaultdict(list)
        for a in A:
            for t in range(H, 2 * H):
                at = sign * a * t
                keys[at % v, at // (J * v)].append((a, sign * t))
        L = 3
        adjacency = defaultdict(list)
        for pairs in keys.values():
            if len(pairs) < L:
                removed += len(pairs)
                continue
            for a, t in pairs:
                for b, r in pairs:
                    diff = a * t - b * r
                    check(diff % v == 0 and abs(diff) < J * v, "arista", a, b)
                    adjacency[a].append((t, b, r))
        E = sum(len(pairs) for pairs in keys.values() if len(pairs) >= L)
        check(0 < E < 4 * len(A), "poda izquierda del ejemplo", E)
        for k in (2, 3):
            check(2 * k * J * (2 * H) ** (k - 1) < min(A), "longitud de camino")
            max_reps = max(Counter(prod(word) for word in
                                   product(range(H, 2 * H), repeat=k)).values())
            for first in adjacency:
                paths_now = [(first, 1, ())]
                for _ in range(k):
                    paths_now = [(b, f * t, word + (r,))
                                 for a, f, word in paths_now
                                 for t, b, r in adjacency[a]]
                found = {}
                for last, f, word in paths_now:
                    diff = first * f - last * prod(word)
                    check(diff % v == 0 and abs(diff) <= k * J * v * (2 * H) ** (k - 1),
                          "producto de camino", first, last)
                    key = last, word
                    collisions += key in found
                    check(found.setdefault(key, f) == f, "producto no único", key)
                    nontrivial += diff != 0
                check((E * L) ** k <= len(paths_now) * (8 * len(A)) ** k,
                      "cota inferior de caminos", first, k)
                check(len(paths_now) <=
                      len(A) * H ** k * max_reps * (1 + F(J, H)) ** (k - 1),
                      "cota superior de caminos", first, k)
                checked += len(paths_now)
    check(min(nontrivial, removed, collisions) > 0, "faltan caminos de contraste")
    return checked, nontrivial, removed, collisions


def common_center():
    n, v = 1_000_000, 128
    A = [a for a in range(167, 458) if prime(a)]
    B, P = (461, 463, 467), (479, 487, 491)
    check(min(A) ** 4 > v * n and n ** 500 < min(A) ** 1359
          and all(prime(r) for r in P + B), "cuaternas y corte")
    groups = defaultdict(set)
    for a in A:
        groups[a % v].add(a)
    check(max(map(len, groups.values())) > 1, "grupos sin compañeros")
    cap = v * n // (min(A) * min(B) * min(P))
    allowed = [t for t in range(-cap, cap + 1) if t % 2]
    check(len(allowed) >= 4, "signos y longitudes")
    first = min(A) * min(B) * min(P)
    seeds = [1, v * n - 1, v * n // 2 + 1, -3 * first % v, v + 3 * first]
    terms, seen = [], set()
    for d in seeds:
        check(1 <= d <= v * n and d % 2, "numerador impar", d)
        visits = predicted = 0
        for p in P:
            start = 1 + (d * pow(v, -1, p) - 1) % p
            row = range(start, n + 1, p)
            cost = 0
            for a in A:
                residue = 1 + ((d - v * start) * pow(v * p, -1, a)) % a
                cost += len(range(residue, len(row) + 1, a))
            check(cost <= len(row), "presupuesto de partición", p, d)
            for b in B:
                permitted = {-d * pow(p * b * t, -1, v) % v for t in allowed}
                forecast = {a for r in permitted for a in groups.get(r, ())}
                origin = 1 + (d * pow(v, -1, p * b) - 1) % (p * b)
                actual = list(range(origin, n + 1, p * b))
                check(actual == [x for x in row if (v * x - d) % b == 0],
                      "trayectoria del centro", p, b)
                visits += len(actual)
                for x in actual:
                    labels = {a for a in A if (v * x - d) % a == 0}
                    check(len(labels) <= 1 and labels <= forecast,
                          "recuperación por resto", x, labels)
                    for a in labels:
                        t = (v * x - d) // (p * a * b)
                        seen.add(t)
                        check(t in allowed and
                              (t + d * pow(p * a * b, -1, v)) % v == 0,
                              "residuo de la opción", t)
                        predicted += 1
        terms.append((predicted, visits))
    check(seen == set(allowed), "cocientes de ambos signos", seen)
    total = 0
    for p, a, b in product(P, A, B):
        w = p * a * b
        # Cada d impar favorable se recupera como v*x-w*t.
        cnt = 0
        for t in allowed:
            left = max(1, (w * t) // v + 1)
            right = min(n, (v * n + w * t) // v)
            cnt += max(0, right - left + 1)
        check(abs(F(2 * cnt, v * n) - F(n, w)) <= F(2, v),
              "media de numeradores", p, a, b)
        total += cnt
    return cap, terms, total


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="omitir los índices al agrupar las ternas")
    opts = parser.parse_args()
    try:
        geometry = classifications(opts.self_test)
        bounds = gaps()
        profiles = rows()
        planted = sparse_rows()
        common_choices = selectors()
        estimates = sieve()
        walks = paths()
        common = common_center()
    except Violation as exc:
        print("VIOLATION:", exc)
        return 10
    print("CONTROL_OK", "holguras", bounds, "perfiles", profiles,
          "geometría", geometry, "señaladas", planted, "selección", common_choices,
          "criba", estimates,
          "caminos", walks, "centro", common)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
