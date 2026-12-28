"""Verificaciones pequeñas del argumento de defecto_hereditario.md."""

from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random


SEED = 810281


def factorization(m):
    assert m >= 2 and m % 2 == 0
    pairs = {}
    for j in range(m - 1):
        for u in range(m // 2):
            a = (j + u) % (m - 1)
            b = (j - u) % (m - 1) if u else m - 1
            assert a != b and (a, b) not in pairs
            pairs[a, b] = pairs[b, a] = j
    assert len(pairs) == m * (m - 1)
    return pairs


def construct(m, q, rng):
    lam = factorization(m)
    k = 1 << m
    table = {}
    for x, r, i, v in product(range(m), range(k), range(m), range(k // 2)):
        t = 0
        for u in range(m):
            d = int(x > u) ^ ((v >> lam[x, u]) & 1) if x != u else 0
            t |= (((r >> ((u + i) % m)) & 1) ^ d) << u
        y = (x + i) % m
        assert (r >> y) & 1 == (t >> x) & 1
        rows, cols = [set() for _ in range(q)], [set() for _ in range(q)]
        for a, b in product(range(q), repeat=2):
            free = sorted(set(range(3 * q)) - rows[a] - cols[b])
            assert len(free) > q
            j = rng.choice(free)
            rows[a].add(j)
            cols[b].add(j)
            cell = ((x * k + r) * q + a, (y * k + t) * q + b)
            assert cell not in table
            table[cell] = (i, v, j)
    return table


def examine(table, m, q):
    k = 1 << m
    n = m * k * q
    assert 2 * len(table) == n**2
    labels = defaultdict(list)
    for (x, y), z in table.items():
        labels[z].append((x, y))
    assert 2 * len(labels) <= 3 * n
    failures = 0
    for matching in labels.values():
        for (x, y), (u, v) in permutations(matching, 2):
            assert x != u and y != v
            crosses = int((x, v) in table) + int((u, y) in table)
            if x // (k * q) != u // (k * q):
                assert crosses == 1
            failures += int(crosses == 2)
    assert 2 * m * failures <= 3 * n**3
    return n, len(labels), failures


def rectangles(table):
    rows = defaultdict(set)
    for x, y in table:
        rows[x].add(y)
    patterns = Counter()
    occurrences = defaultdict(list)
    for x, u in product(rows, repeat=2):
        for y, v in product(rows[x] & rows[u], repeat=2):
            cells = ((x, y), (x, v), (u, y), (u, v))
            pattern = tuple(table[c] for c in cells)
            patterns[pattern] += 1
            if x != u and y != v:
                occurrences[pattern].append(cells)
    for rects in occurrences.values():
        used = set()
        mult = Counter()
        for rect in rects:
            mult.update(rect)
            if used.isdisjoint(rect):
                used.update(rect)
        assert max(mult.values()) <= 4
        assert len(rects) <= 16 * (len(used) // 4)
    return sum(v**2 for v in patterns.values()), max(map(len, occurrences.values()), default=0)


def main():
    rng = Random(SEED)
    print("semilla", SEED)
    for m, q in [(2, 1), (2, 2), (2, 3), (4, 1), (4, 2), (4, 3)]:
        table = construct(m, q, rng)
        n, colors, failures = examine(table, m, q)
        print("m", m, "q", q, "N", n, "colores", colors, "fallos ordenados", failures)
        if n <= 24:
            count, largest = rectangles(table)
            assert count == rectangles({(x, z): y for (x, y), z in table.items()})[0]
            assert count == rectangles({(y, z): x for (x, y), z in table.items()})[0]
            print("  octaedros", count, "máxima multiplicidad no degenerada", largest)


if __name__ == "__main__":
    main()
