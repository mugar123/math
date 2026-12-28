"""Comprobaciones finitas de energia_ventanas.md. Python 3, biblioteca estándar."""
from itertools import product
from math import comb, prod
from random import Random

SEED = 810281026
rng = Random(SEED)


def rank(rows, p):
    basis = {}
    for row in rows:
        v = list(row)
        for j in range(len(v)):
            if v[j] % p == 0:
                continue
            if j in basis:
                a = v[j]
                v = [(x - a * y) % p for x, y in zip(v, basis[j])]
            else:
                q = pow(v[j], -1, p)
                basis[j] = [(x * q) % p for x in v]
                break
    return len(basis)


def colors():
    n = rng.randrange(3, 10)
    m = rng.randrange(n, n + 4)
    s = rng.randrange(2, n + 1)
    A = [[0] * s for _ in range(n)]
    marks = [[None] * s for _ in range(m)]
    cells = list(product(range(n), range(s)))
    rng.shuffle(cells)
    chosen = []
    for x, j in cells:
        i = rng.randrange(m)
        if x in marks[i] or marks[i][j] is not None:
            continue
        A[x][j] = 1
        marks[i][j] = x
        chosen.append((x, j, i))
        if any(A[u][v] * A[y][k]
               for (u, k, z), (y, v, w) in product(chosen, repeat=2)
               if z == w and k != v):
            chosen.pop()
            A[x][j] = 0
            marks[i][j] = None
    return n, m, s, A, marks


def products():
    n, m, s, A, marks = colors()
    p = rng.choice((2, 3, 5))
    F = [[(rng.randrange(p) if rng.random() < 0.13 else a) for a in row] for row in A]
    r = rank(F, p)
    t = rng.randrange(1, 4)
    count = 0
    candidate = [[0] * s for _ in range(s)]
    for i in marks:
        for j, k in product(range(s), repeat=2):
            x, y = i[j], i[k]
            if x is not None and y is not None and F[x][k] and F[y][j]:
                candidate[j][k] += 1
    errors = [sum(row[j] != a[j] for row, a in zip(F, A)) for j in range(s)]
    for j in range(s):
        for k in range(s):
            if j != k:
                assert candidate[j][k] <= errors[j] + errors[k]
            else:
                assert candidate[j][k] >= sum(row[j] for row in A) - errors[j]
    nonzero = [[0] * s for _ in range(s)]
    for indices in product(range(m), repeat=t):
        count += 1
        W = [[prod(F[marks[i][j]][k] if marks[i][j] is not None else 0
                   for i in indices) % p for k in range(s)] for j in range(s)]
        B = [[(W[j][k] * W[k][j]) % p for k in range(s)] for j in range(s)]
        rw, rb = rank(W, p), rank(B, p)
        assert rw <= comb(r + t - 1, t)
        assert rb <= rw * rw
        assert rb >= sum((1 if j == k else -1) * int(bool(B[j][k]))
                         for j, k in product(range(s), repeat=2))
        for j, k in product(range(s), repeat=2):
            nonzero[j][k] += int(bool(B[j][k]))
    assert all(nonzero[j][k] == candidate[j][k]**t
               for j, k in product(range(s), repeat=2))
    return count


def quotient():
    dimension = rng.randrange(2, 5)
    extra = rng.randrange(1, 4)
    noise = rng.randrange(4, 10)
    e = noise
    b = extra + 2
    tau = 100 * b * e
    kappa = 1000 * b * tau
    lo = (1 << noise) - 1
    mid = (1 << extra) - 1
    labels = range(1 << dimension)
    small = range(1 << extra)

    def norm(a):
        return ((a & lo).bit_count()
                + 2 * tau * ((a >> noise) & mid).bit_count()
                + (kappa + 1) * (a >> (noise + extra)).bit_count())

    def high(a):
        return a >> (noise + extra)

    S = {((h << extra | l) << noise) | (rng.randrange(1 << noise) if h or l else 0)
         for h in labels for l in small}
    rounded = {a >> noise: a for a in S}
    L = {0}

    def distance(a):
        return min(norm(a ^ q) for q in L)

    for x in sorted(S):
        if norm(x) <= 10 * tau and distance(x) > tau:
            L |= {y ^ x for y in L}
    assert len(L) < 1 << b
    assert max(map(norm, L)) <= 10 * b * tau
    for x, y in product(S, repeat=2):
        z = rounded[(x ^ y) >> noise]
        assert norm(x ^ y ^ z) <= e
        assert high(z) == high(x) ^ high(y)
        d = distance(x ^ y)
        assert d > 5 * tau or 10 * d <= 11 * tau
        assert (d <= 5 * tau) == (high(x) == high(y))
    w = {h: rounded[(h << extra) | rng.choice(small)] for h in labels}
    defect = max(norm(w[h] ^ w[k] ^ w[h ^ k]) for h, k in product(labels, repeat=2))
    assert defect <= e + 5 * tau + 10 * b * tau
    linear = {h: 0 for h in labels}
    for j in range(noise + extra + dimension):
        def failures(mask):
            return sum((((w[h] >> j) & 1) ^ ((h & mask).bit_count() & 1))
                       for h in labels)
        coeff = min(labels, key=failures)
        for h in labels:
            linear[h] |= ((h & coeff).bit_count() & 1) << j
    assert max(norm(w[h] ^ linear[h]) for h in labels) <= 3 * defect
    return len(S) ** 2


if __name__ == "__main__":
    print(f"semilla={SEED}")
    print("productos_comprobados", sum(products() for _ in range(60)))
    print("pares_cociente", sum(quotient() for _ in range(40)))
