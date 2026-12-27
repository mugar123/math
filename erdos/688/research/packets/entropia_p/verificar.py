#!/usr/bin/env python3
"""B-292. Identidades finitas de la ley condicional y ensayo en una fila."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from math import gcd, isqrt


class Fallo(Exception):
    pass


def check(ok, *data):
    if not ok:
        raise Fallo(" ".join(map(str, data)))


def primes(a, b):
    return [p for p in range(max(a, 2), b + 1)
            if all(p % j for j in range(2, isqrt(p) + 1))]


@lru_cache(maxsize=None)
def powers(n):
    check(n > 0, "logaritmo", n)
    terms = []
    for p in range(2, isqrt(n) + 1):
        k = 0
        while n % p == 0:
            k += 1
            n //= p
        if k:
            terms.append((p, k))
    if n > 1:
        terms.append((n, 1))
    return terms


def add_log(counts, n, weight):
    for p, k in powers(n):
        counts[p] += k * weight


def entropy(masses):
    # Masa entera por entropía, en la base formal {log p}.
    c = Counter()
    add_log(c, sum(masses), sum(masses))
    for k in masses:
        if k:
            add_log(c, k, -k)
    return c


def divergence(masses, total, modulus):
    # total * J_r, admite subprobabilidades.
    c = Counter()
    for k in masses:
        if k:
            add_log(c, k * modulus, k)
            add_log(c, total, -k)
    return c


def projected(n, p, a, r, d, k, deg, hits):
    buckets = defaultdict(list)
    by_label = Counter()
    # Segundo recuento por progresiones de paso pq.
    for q, b in hits.items():
        if q == p:
            continue
        start = a + p * (((b - a) * pow(p, -1, q)) % q)
        if start == 0:
            start = p * q
        for x in range(start, n + 1, p * q):
            by_label[x % r] += 1
    for x, w in d.items():
        if w:
            buckets[x % r].append(x)
    counts = {z: sum(d[x] for x in xs) for z, xs in buckets.items()}
    check(by_label == counts, "proyección", p, r)
    hc = Counter()
    mixed = Counter()
    pieces = [Counter() for _ in range(3)]
    fail, ambiguous, alt_cost = 0, 0, 0
    ov1, ov2 = 0, 0
    for z, xs in buckets.items():
        mass = counts[z]
        labels = [0, 0, 0]
        fail += mass - max(d[x] for x in xs)
        ambiguous += mass * (len(xs) > 1)
        ov1 += min(mass * r, k)
        step = p * r
        for x in xs:
            # Coste total sin el sitio de partida.
            others = [x + step * j for j in range(-n // step - 1, n // step + 2)
                      if j and 1 <= x + step * j <= n]
            residual = sum(deg[y] - 1 for y in others)
            check(residual == mass - d[x], "sin diagonal", p, r, x)
            alt_cost += residual
            add_log(hc, mass, d[x])
            add_log(hc, d[x], -d[x])
            kind = (d[x] * r > k // 2) + (d[x] * r >= 2 * k)
            labels[kind] += d[x]
            pieces[kind][z] += d[x]
        ov2 += sum(d[x] * min(mass * r, k) for x in xs) // mass
        mixed.update(entropy(labels))
    check(fail <= ambiguous <= alt_cost, "ambigüedad", p, r)
    check(ov1 == ov2, "solapamiento", p, r)
    hc.update(entropy(list(counts.values())))
    check(hc == entropy(list(d.values())), "entropía condicional", p, r)
    for part in pieces:
        mixed.update(divergence(part.values(), k, r))
    check(mixed == divergence(counts.values(), k, r), "mezcla", p, r)
    return fail, ambiguous, alt_cost


def rows(bad):
    n = 4789
    ps = (17, 19, 23, 29)
    channels = strict = total = 0
    for aa in [(0, 0, 0, 0), (1, 1, 1, 1), (12, 3, 10, 4), (0, 13, 11, 5)]:
        hits = dict(zip(ps, aa))
        deg = [0] + [sum(x % p == hits[p] for p in ps) for x in range(1, n + 1)]
        nz = sum(x * (x - 1) for x in deg)
        nw = sum(max(0, x - 1) for x in deg)
        check(sum(max(0, x - 1) ** 2 for x in deg) == nz - nw, "Z-W")
        numerator = weighted = 0
        for p, a in hits.items():
            row = list(range(a or p, n + 1, p))
            d = {x: deg[x] - 1 for x in row}
            k = sum(d.values())
            ids = [x for x in row if d[x]]
            check(k == sum(len(set(row).intersection(range(b or q, n + 1, q)))
                           for q, b in hits.items() if q != p), "CRT", p)
            numerator += sum((d[x] + int(bad)) for x in ids)
            weighted += len(ids)
            for length in (2, 3, 4, 5):
                mods = primes(n // (p * length) + 1, 2 * n // (p * length))
                check(mods and min(mods) > max(ps), "segundo primo", p, length)
                for r in mods:
                    fail, ambiguous, alt = projected(n, p, a, r, d, k, deg, hits)
                    check(fail >= max(0, len(ids) - r), "recuperación", p, r)
                    strict += (fail < ambiguous < alt)
                    channels += 1
                    total += ambiguous
        check(nz == numerator, "muestreo de parejas", nz, numerator)
        check(nw <= weighted <= 2 * nw, "soporte")
    check(strict > 0, "separación estricta")
    return channels, strict, total


def changed_row():
    m, period, sections = 4200, 30, 4
    qs = primes(67, 839)
    old = [set() for _ in range(m)]
    for q in qs:
        for i in range((q * 11 + 37) % q, m, q):
            old[i].add(q)
    new = [set() for _ in range(m)]
    seen = defaultdict(set)
    core = [i for i in range(m) if not i % period]
    for b in range(sections):
        block = range(m * b // sections, m * (b + 1) // sections)
        before = Counter(q for i in block for q in old[i])
        left = before.copy()
        slots = [i for i in block if i in core]
        others = [i for i in block if gcd(i, period) == 1]
        free = [i for i in block if i not in slots and i not in others]
        # Aquí la capacidad se comprueba directamente en vez de usar F.
        width = 4
        for i in others + slots:
            for _ in range(width if i in slots else 1):
                avail = [q for q in qs if left[q] and q not in new[i]
                         and new[i].isdisjoint(seen[q])]
                check(avail, "etiquetas disponibles", b, i)
                q = max(avail, key=lambda x: left[x])
                for t in new[i]:
                    seen[t].add(q)
                    seen[q].add(t)
                left[q] -= 1
                new[i].add(q)
        rest = list(left.elements())
        check(len(rest) <= len(free), "huecos", b)
        for i, q in zip(free, rest):
            new[i].add(q)
        check(Counter(q for i in block for q in new[i]) == before, "bloque", b)
    pairs = Counter(t for labels in new for t in combinations(sorted(labels), 2))
    check(pairs and max(pairs.values()) == 1, "ternas con p")
    mods = primes(m // 5 + 1, 2 * m // 5)
    alt, old_alt = 0, 0
    for r in mods:
        check(len({i % r for i in core}) == len(core), "unicidad del núcleo", r)
        for i in core:
            candidates = [i + j for j in (-r, r) if 0 <= i + j < m]
            check(candidates and all(new[y] for y in candidates), "segundo sitio", i, r)
            alt += len(new[i])
            old_alt += len(old[i]) * any(old[y] for y in candidates)
    check(alt > old_alt, "contraste")
    return len(core), len(pairs), len(mods), alt, old_alt


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        actual = rows(args.self_test)
        modified = changed_row()
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK canales", actual, "fila", modified)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
