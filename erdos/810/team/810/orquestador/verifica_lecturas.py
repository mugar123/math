"""Finite integer checks for triangular readings. Run with python3 -B."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random


def direct_rectangles(table):
    rows = {x for x, _ in table}
    cols = {y for _, y in table}
    counts = Counter()
    for x0, x1, y0, y1 in product(rows, rows, cols, cols):
        cells = ((x0, y0), (x0, y1), (x1, y0), (x1, y1))
        if all(e in table for e in cells):
            counts[tuple(table[e] for e in cells)] += 1
    return sum(k*k for k in counts.values())


def verify_anchor(table):
    by_row = {(x, z): y for (x, y), z in table.items()}
    by_col = {(y, z): x for (x, y), z in table.items()}
    assert len(by_row) == len(by_col) == len(table)
    by_anchor = Counter()
    for (x00, y00), z00 in table.items():
        a = [(y, z) for (x, y), z in table.items() if x == x00]
        b = [(x, z) for (x, y), z in table.items() if y == y00]
        c = [(x, y) for (x, y), z in table.items() if z == z00]
        for (u, v, op) in ((b, c, lambda i, j: by_col.get((j[1], i[1]))),
                           (a, c, lambda i, j: by_row.get((j[0], i[1]))),
                           (a, b, lambda i, j: table.get((j[0], i[0])))):
            mat = [[op(i, j) for j in v] for i in u]
            for row in mat + list(zip(*mat)):
                values = [entry for entry in row if entry is not None]
                assert len(set(values)) == len(values)
        for (y10, z10), (x10, z01), (x01, y01) in product(a, b, c):
            x11 = by_col.get((y01, z01))
            y11 = by_row.get((x01, z10))
            z11 = table.get((x10, y10))
            if z11 is not None and table.get((x11, y11)) == z11:
                by_anchor[x00, y00] += 1
    assert sum(by_anchor.values()) == direct_rectangles(table)
    return sum(by_anchor.values()), max(by_anchor.values(), default=0)


def verify_cube(table, n, readers):
    """The three readers use independent coins in [k]."""
    k = len(readers[0])
    assert all(len(r) == k for r in readers)
    for reader in readers:
        for i in range(n):
            for args in ([(i, j) for j in range(n)], [(j, i) for j in range(n)]):
                counts = Counter(r[edge] for r in reader for edge in args)
                assert all(counts[v] <= k for v in range(n))
    singles = 0
    for a, b, c in product(range(n), repeat=3):
        for f, g, h in product(*readers):
            singles += table.get((f[b, c], g[a, c]), -2) == h[a, b]
    examples = Counter()
    total = n**6 * k**12
    ix = list(product(range(2), repeat=2))
    triples = list(product(range(2), repeat=3))
    def outputs(reader, v, w):
        return list(product(*[[r[v[i], w[j]] for r in reader] for i, j in ix]))
    for a0, a1, b0, b1, c0, c1 in product(range(n), repeat=6):
        a, b, c = (a0, a1), (b0, b1), (c0, c1)
        for x, y, z in product(outputs(readers[0], b, c),
                               outputs(readers[1], a, c),
                               outputs(readers[2], a, b)):
            if all(table.get((x[2*j+l], y[2*i+l]), -2) == z[2*i+j]
                   for i, j, l in triples):
                examples[x, y, z] += 1
    success = Fraction(singles, n**3*k**3)
    cubes = Fraction(sum(examples.values()), total)
    assert success**8 <= cubes
    assert max(examples.values(), default=0) * n**5 <= total
    assert cubes <= Fraction(direct_rectangles(table), n**5)
    print("readers", n, k, "prob", success, "cube", cubes,
          "octahedra hit", len(examples))


def main():
    seed = 810280901
    rnd = Random(seed)
    print("seed", seed)
    for n in (1, 2, 3):
        cells = list(product(range(n), repeat=2))
        tests = 0
        for mask in range(1 << (n*n)):
            table = {(x, y): (x+y) % n for i, (x, y) in enumerate(cells)
                     if mask >> i & 1}
            verify_anchor(table)
            tests += 1
        print("cyclic restrictions", n, "tested", tests)
    for n in (4, 5, 6, 7):
        board = {(x, y): (x+y) % n for x, y in product(range(n), repeat=2)}
        # Replace a 2 by 2 intercalate when n is even.
        if n % 2 == 0:
            for x, y in product((0, n // 2), repeat=2):
                board[x, y] = (board[x, y] + n // 2) % n
        sub = {e: z for e, z in board.items() if rnd.randrange(5) != 0}
        print("anchors", n, "full", verify_anchor(board), "sub", verify_anchor(sub))
    n = 2
    table = {(x, y): x ^ y for x, y in product(range(n), repeat=2)}
    readers = [[{(x, y): x ^ y ^ shift for x, y in table} for shift in range(2)]
               for _ in range(3)]
    verify_cube(table, n, readers)
    readers[0][1][0, 0] = -1
    readers[1][1][0, 1] = -1
    verify_cube(table, n, readers)
    for n in (3, 4):
        board = {(x, y): (x+y) % n for x, y in product(range(n), repeat=2)}
        readers = [[{(u, v): (u+s*v) % n for u, v in board}] for s in (1, -1, 1)]
        verify_cube(board, n, readers)
        sub = {e: z for e, z in board.items() if rnd.randrange(5) != 0}
        verify_cube(sub, n, readers)


if __name__ == "__main__":
    main()
