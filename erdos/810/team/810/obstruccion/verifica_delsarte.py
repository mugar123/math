"""Exact finite checks for the compatible coupling in delsarte.md."""
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial


def random_overlap(n, a, b):
    return [Fraction(comb(a, k)*comb(n-a, b-k), comb(n, b))
            for k in range(min(a, b)+1)]


def probability_good(n, s):
    weights = random_overlap(n, s, s)
    total = Fraction()
    for p, left in enumerate(weights):
        for q, right in enumerate(weights):
            probs = random_overlap(s, p, q)
            total += left*right*sum(a*b for i, a in enumerate(probs)
                                     for j, b in enumerate(probs) if i+j <= min(p, q))
    return total


def weight(M, N):
    U = {y for y, z in M} & {y for y, z in N}
    V = {z for y, z in M} & {z for y, z in N}
    inside = lambda T: [(y, z) for y, z in T if y in U and z in V]
    E, F = inside(M), inside(N)
    if any(y == u or z == v for y, z in E for u, v in F):
        return 0
    p, q, h, k = len(U), len(V), len(E), len(F)
    assert h+k <= min(p, q)
    return Fraction(comb(p, k)*comb(q, k), comb(p-h, k)*comb(q-h, k))


def component_test(M, N):
    if set(M).intersection(N):
        return False
    neighbours = {}
    for y, z in M+N:
        neighbours.setdefault(y, []).append(-z-1)
        neighbours.setdefault(-z-1, []).append(y)
    for start in neighbours:
        stack = [(start, start, 0)]
        while stack:
            x, last, length = stack.pop()
            if length >= 4:
                return False
            for y in neighbours[x]:
                if y != last:
                    stack.append((y, x, length+1))
    return True


def check(n, s):
    M = tuple((x, x) for x in range(s))
    total, valid = Fraction(), 0
    for D in combinations(range(n), s):
        for C in permutations(range(n), s):
            N = tuple(zip(D, C))
            w = weight(M, N)
            assert w == weight(N, M)
            assert bool(w) == component_test(M, N)
            total += w
            valid += bool(w)
    v = comb(n, s)**2 * factorial(s)
    prob = probability_good(n, s)
    assert total == v * prob
    print(f'n={n}, s={s}. Verified {v} pairs up to transitivity, {valid} compatible. Pr(good)={prob}.')


if __name__ == '__main__':
    print('Exact finite checks. No random choices.')
    for pair in [(3, 1), (5, 2), (6, 2), (7, 3)]:
        check(*pair)
