"""Verificación entera pequeña de recurrencia_intercambios.md, sin librerías externas."""
from collections import Counter
from fractions import Fraction
from itertools import product


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def cut_numerator(matrix, n):
    return max(sum(abs(dot(row, signs)) for row in matrix)
               for signs in product([-1, 1], repeat=n))


def test(labels, active, B, precision, length):
    n = len(B)
    zcount = len(labels)
    points = tuple(product(range(n), repeat=2))
    board = tuple(product(points, repeat=2))
    dim = n ** 4
    assert len(board) == dim
    assert max(abs(value) for row in B for value in row) <= precision
    assert all(len(set(y for y in p if y is not None)) ==
               sum(y is not None for y in p) for p in labels)
    assert all(p[x] is not None for p, d in zip(labels, active) for x in d)
    swap = []
    for p in labels:
        inv = {y: x for x, y in enumerate(p) if y is not None}
        single = {(x, y): (inv[y], p[x]) for x, y in points
                  if y in inv and p[x] is not None}
        swap.append({(a, b): (single[a], single[b])
                     for a in single for b in single})
    lam = Fraction(sum(B[x][p[u]] * B[u][p[x]]
                       for p, d in zip(labels, active) for x in d for u in d),
                   zcount * n**2 * precision**2)

    F = {((x, y), (a, b)): B[x][y] * B[x][b] * B[a][y] * B[a][b]
         for (x, y), (a, b) in board}
    one = Fraction(sum(F[key] * F[value] for s in swap for key, value in s.items()),
                   dim * zcount * precision**8)
    assert lam**4 <= one
    paths = {v: Counter({v: 1}) for v in board}
    for _ in range(2 * length):
        step = {v: Counter() for v in board}
        for v, ends in paths.items():
            for u, count in ends.items():
                for s in swap:
                    if u in s:
                        step[v][s[u]] += count
        paths = step
    assert all(count == paths[u][v] for v, ends in paths.items() for u, count in ends.items())
    even = Fraction(sum(F[v] * F[u] * c for v, row in paths.items() for u, c in row.items()),
                    dim * zcount**(2 * length) * precision**8)
    assert one ** (2 * length) <= even
    assert lam ** (8 * length) <= even

    maxentry = max(max(row.values(), default=0) for row in paths.values())
    assert maxentry > 0
    C0 = Fraction(dim * maxentry, zcount**(2 * length))
    cut = Fraction(cut_numerator(B, n), n**2 * precision)
    for m in [1, 2]:
        counts = Counter()
        numerator = 0
        den = maxentry * (n**2 * maxentry**2)**m
        for anchor, target in product(points, board):
            K = [[paths[((x, y), anchor)][target] for y in range(n)] for x in range(n)]
            cols = list(zip(*K))
            grad = [[int(x == y) * n**2 * maxentry**2 - dot(cols[x], cols[y])
                     for y in range(n)] for x in range(n)]
            U = K
            for _ in range(m):
                U = [[dot(row, col) for col in grad] for row in U]
            counts[tuple(map(tuple, U))] += 1
            numerator += sum(F[((x, y), anchor)] * F[target] * U[x][y] for x, y in points)
            assert cut_numerator(U, n)**2 * (2 * m + 1) <= (den * n**2)**2

        value = Fraction(numerator, dim**2 * den * precision**8)
        assert abs(even - C0 * value) <= cut * C0 * (2**m - 1)
        total = 0
        for U, a in counts.items():
            for V, b in counts.items():
                W = [[U[x][y] * V[x][y] for y in range(n)] for x in range(n)]
                total += a * b * cut_numerator(W, n)
        avcut = Fraction(total, n**14 * den**2)
        assert value**2 <= avcut
        print(f"n={n} labels={zcount} l={length} m={m} Lambda={lam} one={one} "
              f"even={even} C0={C0} filtered={value} product_cut={avcut}")


if __name__ == "__main__":
    for power in (1, 2):
        test([(0, 1, 2), (1, 2, 0)], [range(3), range(3)],
             [[1, 1, -2], [-2, 1, 1], [1, -2, 1]], 3, power)
        test([(0, 1, 2), (1, 2, None), (2, 1, 0), (1, 2, 0)],
             [range(3), (0,), (1, 2), (1, 2)],
             [[1, 1, -2], [-2, 1, 1], [1, -2, 1]], 3, power)
