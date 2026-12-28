"""Checks for norm-one rotations and their reflection action in the plane."""
from itertools import product
from collections import Counter


def check(p):
    # K=F_p[t]/(t^2-c*t-d).
    c, d = (1, 1) if p == 2 else (0, next(x for x in range(2, p)
                                        if pow(x, (p-1)//2, p) != 1))
    K, units = range(p*p), range(1, p*p)

    def enc(x, y):
        return x % p + p*(y % p)

    def plus(x, y):
        return enc(x % p + y % p, x//p + y//p)

    def prod(x, y):
        u, v, r, s = x % p, x//p, y % p, y//p
        return enc(u*r + d*v*s, u*s + v*r + c*v*s)

    A = [[plus(x, y) for y in K] for x in K]
    M = [[prod(x, y) for y in K] for x in K]
    bar = [enc(x % p + c*(x//p), -(x//p)) for x in K]
    neg = [A[x].index(0) for x in K]
    inv = [None] + [M[x].index(1) for x in units]
    tr = [A[x][bar[x]] for x in K]
    norm = [M[x][bar[x]] for x in K]
    assert all(t < p for t in tr + norm)
    H = [x for x in K if norm[x] == 1]
    assert len(H) == p+1
    C = {a: [b for b in K if b == M[a][bar[b]]] for a in H}
    L = {a: [t for t in K if bar[t] == neg[M[a][t]]] for a in H}
    nphase = 0
    for a in H:
        assert len(C[a]) == len(L[a]) == p
        assert set(L[a]) == {t for t in K if all(tr[M[b][t]] == 0 for b in C[a])}
        for v in units:
            w = M[bar[v]][inv[a]]
            assert norm[v] == norm[w]
            assert A[v][neg[w]] in L[a]
            for b in K:
                offset = A[b][neg[M[a][bar[b]]]]
                assert offset == neg[M[a][bar[offset]]]
                assert tr[M[A[v][neg[w]]][b]] == tr[M[v][offset]]
                nphase += 1
        for b in C[a]:
            ref = [A[b][neg[M[a][bar[x]]]] for x in K]
            assert all(ref[ref[x]] == x for x in K)
            assert sum(x == ref[x] for x in K) == p
            for x, y in product(K, repeat=2):
                new = A[ref[y]][neg[ref[x]]]
                assert new == M[a][bar[A[x][neg[y]]]]
                # Invariant form Tr(x bar y) after swapping and translating.
                base = M[x][bar[y]]
                extra = A[M[b][bar[b]]][neg[M[M[a][bar[y]]][bar[b]]]]
                extra = A[extra][neg[M[b][bar[M[a][bar[x]]]]]]
                assert M[ref[y]][bar[ref[x]]] == A[base][extra]

    # Reconstruct possible nonzero entries of a hyperbola block.
    sparse = dense = 0
    for h, v in product(units, repeat=2):
        ws = []
        for a in H:
            w = M[h][inv[M[v][a]]]
            if A[v][neg[w]] in L[a]:
                ws.append(w)
        if h == norm[v]:
            assert set(ws) == {x for x in units if norm[x] == h}
            dense += 1
        else:
            assert len(ws) <= 1
            sparse += 1
    for h in range(1, p):
        circle = [x for x in units if norm[x] == h]
        count = Counter(A[x][y] for x, y in product(circle, repeat=2))
        assert count[0] == p+1 and all(count[t] <= 2 for t in units)

    # Joint distribution of shifts for two rotations, with W=K.
    pairs = 0
    for a, b in product(H, repeat=2):
        if a == b:
            continue
        mu = M[a][inv[b]]
        assert len({A[x][neg[M[mu][y]]] for x in C[a] for y in C[b]}) == p*p
        assert len({(M[A[y][neg[x]]][inv[a]], A[x][neg[M[mu][y]]])
                    for x, y in product(K, repeat=2)}) == p**4
        pairs += 1
    print(f"k={p} |K|={p*p} phase identities={nphase} hyperbola columns"
          f" sparse={sparse} circle={dense} slope pairs={pairs}")


if __name__ == "__main__":
    for p in (2, 3, 5, 7, 11):
        check(p)
