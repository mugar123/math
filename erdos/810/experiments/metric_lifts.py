"""Exact finite tests for the ordinary-octahedron and fixed-scale arguments."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from random import Random


def prolong(n):
    assert n % 2 == 1
    return [[(n if i == j else
              2 * min(i, j) % n if n in (i, j) else (i + j) % n)
             for i in range(n + 1)] for j in range(n + 1)]


def rectangles(square):
    n = len(square)
    assert all(len(set(line)) == n for line in [*square, *zip(*square)])
    indices = range(n)
    return Counter((square[i][a], square[i][b], square[j][a], square[j][b])
                   for i, j, a, b in product(indices, repeat=4))


def ordinary_and_transposed(square):
    n = len(square)
    counts = rectangles(square)
    assert sum(counts.values()) == n**4
    first_three = Counter()
    for (a, b, c, _), v in counts.items():
        first_three[a, b, c] += v
    assert len(first_three) == n**3
    assert set(first_three.values()) == {n}
    ordinary = sum(v*v for v in counts.values())
    transposed = sum(v*counts[a, c, b, d] for (a, b, c, d), v in counts.items())
    assert transposed <= ordinary <= n**5
    return ordinary, transposed


def direct_product(a, b):
    n, m = len(a), len(b)
    pairs = list(product(range(n), range(m)))
    return [[a[i][j]*m + b[k][l] for j, l in pairs] for i, k in pairs]


def test_counts():
    six = prolong(5)
    assert [six[i][j] for i in (0, 1) for j in (0, 2)] == [5, 2, 1, 3]
    assert [six[i][j] for i in (4, 0) for j in (1, 3)] == [0, 2, 1, 3]
    a, t = ordinary_and_transposed(six)
    assert a == 4296
    print("order 6, ordinary and transposed:", a, t)
    print("ordinary / n^5 =", Fraction(a, 6**5))
    for k in (2, 3, 5):
        cyclic = [[(i+j) % k for i in range(k)] for j in range(k)]
        ac, tc = ordinary_and_transposed(cyclic)
        assert ac == tc == k**5
        acs, tcs = ordinary_and_transposed(direct_product(cyclic, six))
        assert (acs, tcs) == (a * ac, t * tc)
        print("cyclic product of order", 6*k, "counts", acs, tcs)
    p, q = ordinary_and_transposed(direct_product(six, six))
    assert (p, q) == (a*a, t*t)
    print("square product of order 36, counts", p, q)


def circular(x, y, period):
    return min((x-y) % period, (y-x) % period)


def test_lifts():
    # In F_2^(2m) x Z/17, choose lifts of two one-hot blocks.
    # Distinct first coordinates are at distance one. For equal first
    # coordinates the metric is circular distance times 10^(-12).
    rng = Random(810412)
    m, period = 3, 17
    choices = list(combinations(range(m), 2))
    hits = 0
    exact = 0
    for _ in range(120):
        lift = {(i, j): rng.randrange(period) for i in range(m) for j in range(m)}
        valid = []
        for i, j in product(choices, repeat=2):
            # Indexed by differing positions and the two values there.
            lists = {}
            rows = list(product(i, j))
            for a, b in product(rows, repeat=2):
                key = tuple((q, x, y) for q, (x, y) in enumerate(zip(a, b)) if x != y)
                lists.setdefault(key, []).append((lift[a] - lift[b]) % period)
            error = max(circular(x, y, period)
                        for values in lists.values() for x, y in product(values, repeat=2))
            if error <= 4:
                valid.append(error)
            # The only nonconstant comparisons are the two directions of
            # the same alternating sum around this rectangle.
            u, v = i
            w, x = j
            d = lift[u, w] + lift[v, x] - lift[u, x] - lift[v, w]
            assert circular(0, d, period) == error
        hits += bool(valid)
        exact += 0 in valid
    print("trials with successful 2-by-2 restriction:", hits, "of 120")
    print("of which exactly constant on difference data:", exact)


if __name__ == "__main__":
    test_counts()
    test_lifts()
