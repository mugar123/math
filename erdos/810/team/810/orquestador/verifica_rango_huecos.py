"""Comprobaciones finitas exactas de rango_huecos.md, sin dependencias externas."""
from fractions import Fraction as Q
from itertools import product, permutations


def transpose(A):
    return [list(row) for row in zip(*A)]


def plus(A, B):
    return [[x + y for x, y in zip(a, b)] for a, b in zip(A, B)]


def scale(A, t):
    return [[x*t for x in a] for a in A]


def times(A, B):
    return [[sum(x*y for x, y in zip(a, b)) for b in transpose(B)] for a in A]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def inner(A, B):
    return sum(x*y for a, b in zip(A, B) for x, y in zip(a, b))


def reduce(A):
    n = len(A)
    W = [[Q(x) for x in a + b] for a, b in zip(A, eye(n))]
    row = 0
    for j in range(n):
        pos = next((i for i in range(row, n) if W[i][j]), None)
        if pos is None:
            continue
        W[pos], W[row] = W[row], W[pos]
        W[row] = [x / W[row][j] for x in W[row]]
        for k in range(n):
            if k != row:
                W[k] = [x-W[k][j]*y for x, y in zip(W[k], W[row])]
        row += 1
    return row, [a[n:] for a in W]


def transform(A):
    n = len(A)
    G = plus(eye(n), scale(times(transpose(A), A), Q(1, n)))
    rank, inv = reduce(G)
    assert rank == n and times(G, inv) == eye(n)
    return times(A, inv)


def swap(A, p):
    return [[A[p.index(y)][p[x]] for y in range(len(A))] for x in range(len(A))]


def test(n):
    total = valid = 0
    largest = Q()
    for entries in product([0, 1], repeat=n*n):
        A = [list(entries[x*n:(x+1)*n]) for x in range(n)]
        B = transform(A)
        f = [[min(1, max(-1, value)) for value in a] for a in B]
        assert 4*inner(A, f) >= 3*inner(A, B) >= 3*inner(B, B)
        for p in permutations(range(n)):
            total += 1
            X = plus(A, swap(A, p))
            Y = plus(B, swap(B, p))
            value = inner(Y, Y)
            # Dos cotas racionales inmediatas de la desigualdad matricial.
            assert value <= n*reduce(X)[0]
            assert value <= inner(X, X)
            relative = value / inner(X, X) if inner(X, X) else Q()
            largest = max(largest, relative)
            D = [x for x in range(n) if A[x][p[x]]]
            if any(x != u and X[x][p[u]] == 2 for x, u in product(D, repeat=2)):
                continue
            valid += 1
            H = [[int(x in D and u in D and X[x][p[u]] == 0) for u in range(n)]
                 for x in range(n)]
            assert value <= 3*n + 2*min(n*reduce(H)[0], inner(H, H)) + 4*n*(n-len(D))
    print("order", n, "cases", total, "admissible", valid, "max_ratio", largest)


if __name__ == "__main__":
    for N in [1, 2, 3]:
        test(N)
