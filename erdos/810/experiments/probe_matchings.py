"""Check the two-sample construction and the failed change of coordinates.

All indices start at zero. The order-ten witness was found with a SAT
search. Only this direct check of its entries is needed.
"""
from collections import Counter
from itertools import permutations, product, combinations
from math import comb, perm
from fractions import Fraction

P = (
    (0, 1, 2, 3, 4, 5, 6, 7, 8, 9),
    (1, 8, 7, 6, 5, 3, 2, 9, 0, 4),
    (2, 7, 5, 4, 1, 0, 9, 3, 6, 8),
    (3, 2, 4, 9, 6, 8, 0, 5, 7, 1),
)


def original(p):
    n = len(p[0])
    board = {}
    for i, row in enumerate(p):
        assert sorted(row) == list(range(n))
        for x, y in enumerate(row):
            assert (x, y) not in board
            board[x, y] = i
    for x, u in combinations(range(n), 2):
        for y, v in combinations(range(n), 2):
            cols = [board[t] for t in product((x, u), (y, v)) if t in board]
            assert len(cols) < 4 or len(set(cols)) == 4
    return board


def derived(p, table):
    n, m = len(p[0]), len(p)
    root = 0
    spare = set(range(n)) - {row[root] for row in p}
    w = {}
    for i, row in enumerate(p):
        for u in range(n):
            if u != root and (u, row[root]) in table:
                assert row[u] in spare
                w[i, row[u]] = (u, table[u, row[root]])
    print('order', n, 'colours', m, 'input cells', len(table),
          'derived size', (m, len(spare)), 'derived cells', len(w))
    assert len(w) == m*(m-1)
    for k, (i, j, y, v) in enumerate(((0, 3, 5, 8), (2, 3, 5, 9))):
        quad = [w[t][k] for t in product((i, j), (y, v))]
        assert quad[0] == quad[3]
        print('label', k, 'rows', (i, j), 'columns', (y, v), 'entries', quad)


def samples(p, table, a, b):
    # The right vertex is indexed by the same two lists of slots,
    # but with columns in the first list and rows in the second.
    n = len(p[0])
    ip = tuple(tuple(row.index(j) for j in range(n)) for row in p)
    slots = list(product(range(a), range(b)))

    def marks(x, y, reverse):
        colours = {(i, j): table.get((y[j], x[i]) if reverse else (x[i], y[j]))
                   for i, j in slots}
        cnt = Counter(colours.values())
        return {t: z for t, z in colours.items() if z is not None and cnt[z] == 1}

    sizes = Counter()
    seen = set()
    for x in permutations(range(n), a):
        for y in permutations(range(n), b):
            left = marks(x, y, False)
            for t, z in left.items():
                xp = tuple(p[z][u] for u in x)
                yp = tuple(ip[z][v] for v in y)
                right = marks(xp, yp, True)
                assert right[t] == z and left.keys() & right.keys() == {t}
                assert tuple(ip[z][v] for v in xp) == x
                assert tuple(p[z][u] for u in yp) == y
                assert (t, xp, yp) not in seen
                seen.add((t, xp, yp))
                sizes[t] += 1
    count, m = perm(n, a)*perm(n, b), len(table)
    s = sizes[slots[0]]
    assert len(seen) == a*b*s
    assert all(sizes[t] == s for t in slots)
    # Union bound, taking account of the size of every colour.
    repeats = sum(z*(z-1) for z in Counter(table.values()).values())
    assert s*n*n*(n-1)**2 >= count*(m*(n-1)**2-(a-1)*(b-1)*repeats)
    assert s*n*n <= count*m
    formula = sum(
        Fraction(size * (-1)**h * comb(size-1, h) * perm(a-1, h) * perm(b-1, h),
                 n**2 * perm(n-1, h)**2)
        for size in Counter(table.values()).values()
        for h in range(1+min(a-1, b-1, size-1)))
    assert formula == Fraction(s, count)
    print('side', n, 'cells', m, 'sample', (a, b), 'states per shore', count,
          'induced matchings', a*b, 'edges per matching', s)


def main():
    table = original(P)
    derived(P, table)
    samples(P, table, 2, 3)
    # Delete a deterministic sample of entries without changing the swaps.
    part = {cell: z for cell, z in table.items() if (sum(cell)+z) % 3}
    samples(P, part, 3, 2)
    q = tuple(tuple((i+c) % 7 for i in range(7)) for c in (0, 1, 3))
    samples(q, original(q), 3, 3)


if __name__ == '__main__':
    main()

