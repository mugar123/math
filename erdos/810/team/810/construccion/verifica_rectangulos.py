"""Finite tests for the two complementary rectangles argument. Python stdlib."""

from fractions import Fraction
from itertools import combinations, product
from random import Random


def local():
    valid = forbidden = missing = no_second = 0
    # In a 2 by 2 grid all four marks of the same colour are present.
    # Renumber their inner coordinates so that mark i,j has r=j and t=i.
    # The eight remaining bits are free.
    for values in product([0, 1], repeat=8):
        def row(i, r, j):
            return r == j or values[2 * i + j]
        def col(j, i, t):
            return i == t or values[4 + 2 * j + i]
        def filled(a, b, both):
            i, r = a
            t, j = b
            u, v = row(i, r, j), col(j, i, t)
            return u == v if both else u and v
        cells = list(product(range(2), repeat=2))
        def acceptable(both):
            return not any(filled(a, b, both) and filled(b, a, both)
                           for a, b in combinations(cells, 2))

        aligned = any(col(0, j, i) and col(1, j, i) and row(i, r, 1-r)
                      and row(j, r, 1-r)
                      for i, j in [(0,1), (1,0)] for r in range(2))
        if acceptable(True):
            valid += 1
            assert not aligned
        if acceptable(False):
            no_second += 1
            if aligned:
                missing += 1
                assert not acceptable(True)
        elif aligned:
            forbidden += 1
    assert missing > 0
    return valid, no_second, missing, forbidden


def averaging(seed=8102811):
    g = Random(seed)
    trials = checks = 0
    # Complete cyclic row injections, repeated m times in a palette of mn.
    # Y_z and W labels may be arbitrary and the error matrix is nonnegative.
    for n in range(2, 13):
        for m in [2, 7, 11]:
            for _ in range(7):
                symbols = list(range(n))
                g.shuffle(symbols)
                maps = []
                for rep in range(m):
                    rows = list(range(n))
                    g.shuffle(rows)
                    maps.extend([[rows[(y + j) % n] for y in symbols]
                                 for j in range(n)])
                labels = [g.randrange(1 + n // 2) for _ in range(n)]
                parts = [[y for y in range(n) if labels[y] == l]
                         for l in set(labels)]
                errors = [[g.randrange(20) for _ in range(n)] for _ in range(n)]
                scale = g.randrange(1, 100)
                tests = [[y for y in range(n) if g.randrange(100) < scale]
                         for _ in maps]
                weight = deviation = diagonal = Fraction(0)
                for perm, keep in zip(maps, tests):
                    for cells in parts:
                        sub = [v for v in cells if v in keep]
                        w = Fraction(1, len(cells) * len(maps) * n)
                        weight += w * len(sub)**2
                        diagonal += w * len(sub)
                        deviation += w * sum(errors[perm[y]][z]
                                             for y in sub for z in sub)
                        checks += 1
                mean = Fraction(sum(map(len, tests)), len(maps) * n)
                assert mean**2 <= weight <= mean
                assert diagonal <= Fraction(len(parts), n)
                assert deviation <= Fraction(sum(map(sum, errors)), n*n)
                trials += 1
    return trials, checks


def direct():
    n = 7
    rows = list(product(range(n), repeat=2))
    def mark(p, q):
        x, r = p
        y, t = q
        a, b = (y-r) % n, (t-x) % n
        if a in {1, 2, 4} and b in {1, 2, 4}:
            return ((y-2*r) % n, (t-2*x) % n)
        return None
    palette = {}
    for p, q in product(rows, repeat=2):
        c = mark(p, q)
        if c is not None:
            palette.setdefault(c, []).append((p,q))
    full = lambda a, b: (mark(a, b) is not None or (
          (b[0]-a[1]) % n not in {1,2,4} and
          (b[1]-a[0]) % n not in {1,2,4}))
    conflicts = 0
    for marks in palette.values():
        for (u,v),(x,y) in combinations(marks, 2):
            assert u != x and v != y
            assert mark(u,y) is None or mark(x,v) is None
            conflicts += full(u,y) and full(x,v)
    assert conflicts > 0
    return len(palette), sum(map(len, palette.values())), conflicts


if __name__ == "__main__":
    print("Both rectangles, single, aligned counterexamples, other aligned:", local())
    print("Averaging trials and summands:", averaging())
    print("Product palette, marks and new conflicts:", direct())
