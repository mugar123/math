"""Finite checks for the identities in mezcla.md and energia.md. No external packages."""
from collections import Counter
from itertools import permutations, product
from random import Random

SEED = 810271226
rng = Random(SEED)


def compose(a, b):
    return tuple(a[i] for i in b)


def inverse(a):
    t = [0] * len(a)
    for i, j in enumerate(a):
        t[j] = i
    return tuple(t)


def alternating(m):
    return [p for p in permutations(range(m)) if
            sum(x > y for i, x in enumerate(p) for y in p[i+1:]) % 2 == 0]


def tables(group):
    index = {x: i for i, x in enumerate(group)}
    inv = [index[inverse(a)] for a in group]
    mul = [[index[compose(a, b)] for b in group] for a in group]
    return mul, inv


def check_schur():
    # The standard representation of A5 on the four-dimensional sum-zero space.
    # In a nonorthonormal permutation-coordinate frame, test matrix coefficients
    # directly using the orthogonal projection I-J/5. Everything is integral.
    G = alternating(5)
    mul, inv = tables(G)
    assert len(G) == 60

    def scaled_coeff(g, i, j):
        return 5 * (G[g][j] == i) - 1

    for _ in range(1200):
        i, j, k, l = [rng.randrange(5) for _ in range(4)]
        p, q = rng.randrange(60), rng.randrange(60)
        lhs = sum(scaled_coeff(mul[inv[z]][q], i, j)
                  * scaled_coeff(mul[z][p], k, l) for z in range(60))
        rhs = 15 * scaled_coeff(p, i, l) * scaled_coeff(q, k, j)
        assert lhs == rhs
    print("A5: 1200 exact Schur coefficient identities.")


def box4(A):
    return sum(sum(x*y for x, y in zip(a, b)) ** 2 for a in A for b in A)


def box_factor(A, i, j, k, l):
    return A[i][k] * A[i][l] * A[j][k] * A[j][l]


def check_box():
    m = 5
    R = range(m)
    for _ in range(60):
        B = [[rng.randrange(-2, 3) for _ in R] for _ in R]
        C = [[rng.randrange(-2, 3) for _ in R] for _ in R]
        pi = tuple(rng.sample(list(R), m))
        inv = inverse(pi)
        K = [[B[i][pi[j]] * C[j][pi[i]] for j in R] for i in R]
        left = box4(K)
        right = sum(box_factor(B, i, j, k, l)
                    * box_factor(C, inv[k], inv[l], pi[i], pi[j])
                    for i, j, k, l in product(R, repeat=4))
        assert left == right
        # The regularized positive inequality is tested on integral square roots.
        U = [[rng.randrange(4) for _ in R] for _ in R]
        V = [[rng.randrange(4) for _ in R] for _ in R]
        lhs = sum((U[i][j]*U[k][l]*V[i][l]*V[k][j])**2
                  for i, j, k, l in product(R, repeat=4))
        rhs = box4([[U[i][j] * V[i][j] for j in R] for i in R])
        assert lhs >= rhs
    print("Box: 60 exact changes of variables and 60 positive inequalities.")


def check_multipliers():
    # Directed action convention: s = t q p^{-1}. H = S3 is noncommutative.
    G = list(permutations(range(3)))
    mul, inv = tables(G)
    R = range(len(G))
    # A subgroup of order two and a three-element progression.
    for S, B in [([0, 3, 5], [0, 1]), ([1, 2, 4], [0, 3, 4])]:
        D = {s: {i for i in R if rng.randrange(3)} for s in S}
        marks = Counter()
        for t, x in product(R, repeat=2):
            for p, q in product(B, repeat=2):
                s = mul[mul[t][q]][inv[p]]
                if s in S and mul[p][x] in D[s]:
                    assert t == mul[mul[s][p]][inv[q]]
                    assert mul[s][mul[p][x]] == mul[t][mul[q][x]]
                    marks[t, x] += 1
        assert sum(marks.values()) == len(B)**2 * sum(map(len, D.values()))
    print("S3: the two chart-counting identities.")


def check_rectangles():
    # Compare the direct count with the diagonal parameterization.
    G = alternating(4)
    mul, inv = tables(G)
    R = range(len(G))
    ratios = []
    for _ in range(18):
        A = [[int(rng.random() < 0.52) for y in R] for x in R]
        def f(x, y):
            return A[x][y]
        count = sum(f(x, mul[z][x])*f(y, mul[z][y])*
                    f(x, mul[z][y])*f(y, mul[z][x])
                    for x, y, z in product(R, repeat=3))
        second = sum(f(x, a)*f(x, b)*f(y, a)*f(y, b)
                     for x, y, a, b in product(R, repeat=4)
                     if mul[a][inv[x]] == mul[b][inv[y]])
        assert count == second
        ratios.append(count / len(G)**3)
    print(f"A4: 18 exact rectangle counts; observed range {min(ratios):.6f}–{max(ratios):.6f}.")


if __name__ == "__main__":
    print(f"Seed: {SEED}. Finite checks, not a proof of the asymptotic statements.")
    check_schur()
    check_box()
    check_multipliers()
    check_rectangles()
