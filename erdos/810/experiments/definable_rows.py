"""Integer walk kernels in two polynomial families and one piecewise family."""
from collections import Counter
from itertools import product
from random import Random


def square(a):
    # Each input here is symmetric.
    return [[sum(x * y for x, y in zip(v, w)) for w in a] for v in a]


def example(q, family):
    # q prime. Every row below is injective.
    rows = range(1, q)
    S = list(product(rows, range(q)))
    n = len(S)

    def slope(i):
        if family == "mixed":
            return 1 if pow(i, (q-1)//2, q) == 1 else i
        return i if family == "curves" else 1

    def P(i, x):
        return (slope(i)*x + i*i) % q

    # As a function of j with i,x fixed, y=(slope(j)x+j^2-i^2)/slope(i).
    N = [{b for b, (j, y) in enumerate(S) if P(i, y) == P(j, x)} for i, x in S]
    for a in range(n):
        assert len(N[a]) == q-1 and a in N[a]
        assert all(a in N[b] for b in N[a])
    R = [[int(b in N[a]) for b in range(n)] for a in range(n)]
    common = [[len(U & V) for V in N] for U in N]
    assert common == square(R)
    for a, (i, x) in enumerate(S):
        for b, (j, y) in enumerate(S):
            if family == "curves" and a != b:
                # The two quadratics in the running row index are different.
                assert common[a][b] <= 2
            if family == "cliques":
                same = (x - i*i - y + j*j) % q == 0
                assert (a in N[b]) == same
                assert common[a][b] == (q-1 if same else 0)

    # Truncate except in the heavy-curve example treated as a dense graph on
    # a single fibre. Here 4 is just a test threshold in the piecewise case.
    cutoff = {"curves": 2, "mixed": 4, "cliques": q}[family]
    if family == "cliques":
        r = 1
        ids = sorted(N[0])
        mat = [[common[a][b] for b in ids] for a in ids]
    else:
        r = 2
        mat = [[x if x <= cutoff else 0 for x in line] for line in common]
    m = len(mat)
    B = square(mat)
    C = square(B)
    # Ordinary matrix W=mat/q^2. The kernel of W^4 has denominator q^(8-r).
    distances = set()
    for a, b in product(range(m), repeat=2):
        numerator = sum((x-y)**2 for x, y in zip(B[a], B[b]))
        assert numerator == C[a][a] + C[b][b] - 2*C[a][b]
        distances.add(numerator)

    # Independently enumerate the final step of each of eight walks via
    # binary adjacency, with truncation at the end of each two-step segment.
    universe = ids if family == "cliques" else list(range(n))
    for a in range(m):
        dp = [int(i == a) for i in range(m)]
        for _ in range(4):
            new = [0] * m
            for src, ways in enumerate(dp):
                if not ways:
                    continue
                u = universe[src]
                for via in N[u]:
                    for target, v in enumerate(universe):
                        if v in N[via] and common[u][v] <= cutoff:
                            new[target] += ways
            dp = new
        assert dp == C[a]
    rng = Random(810+q)
    tally = 0
    for _ in range(60):
        chosen = {a for a in range(n) if rng.randrange(3) == 0}
        D = {i: {x for a, (k, x) in enumerate(S) if i == k and a in chosen} for i in rows}
        images = {(i, j): {P(i, x) for x in D[j]} for i in rows for j in rows}
        e = sum(len(images[i, j] & images[j, i]) for i in rows for j in rows)
        assert e == sum(len(N[a] & chosen) for a in chosen)
        tally += e
    print(q, family, "codegrees", sorted(Counter(v for row in common for v in row).items()))
    print("  walk mass", sum(map(sum, C)), "kernel denominator", q**(8-r),
          "distance levels", len(distances), "crossings in 60 tests", tally)


if __name__ == "__main__":
    for p in (5, 7, 11):
        for tag in ("curves", "cliques", "mixed"):
            example(p, tag)

