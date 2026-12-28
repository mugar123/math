"""Finite tests over F_4 and F_8 for the conditional return estimates."""
from itertools import product
from random import Random


def check(d, mod):
    q = 1 << d
    F = range(q)
    rng = Random(8102808 + d)
    basis = [1 << i for i in range(d)]

    def mul(x, y):
        z = 0
        while y:
            if y & 1:
                z ^= x
            x <<= 1
            if x >= q:
                x ^= mod
            y >>= 1
        return z

    def trace(x):
        y = 0
        for _ in basis:
            y ^= x
            x = mul(x, x)
        assert y in (0, 1)
        return y

    pr = [[trace(mul(x, y)) for y in F] for x in F]
    dual = {tuple(pr[x][b] for b in basis): x for x in F}
    assert len(dual) == q

    def lin(v, x):
        y = 0
        for b, t in zip(basis, v):
            if b & x:
                y ^= t
        return y

    maps = [tuple(lin(v, x) for x in F) for v in product(F, repeat=d)]

    def adj(L):
        return tuple(dual[tuple(pr[L[b]][x] for b in basis)] for x in F)

    def verify_symmetric(S):
        # Exponents are in quarter turns, no complex floating point.
        Q = []
        for x in F:
            e = [b for b in basis if x & b]
            Q.append((sum(pr[S[b]][b] for b in e)
                      + 2*sum(pr[S[b]][c] for b in e for c in e if b < c)) % 4)
        for x, y in product(F, repeat=2):
            assert (Q[x ^ y]-Q[x]-Q[y]-2*pr[S[x]][y]) % 4 == 0
        for w in F:
            ns = [0]*4
            for x in F:
                ns[(Q[x]+2*pr[w][x]) % 4] += 1
            assert ((ns[0]-ns[2])**2+(ns[1]-ns[3])**2)*len(set(S)) <= q*q

    def verify_shift(S, f):
        t = len({S[x] ^ adj(S)[x] for x in F})
        v = sum(sum(f[x]*f[x ^ h]*(-1)**pr[S[h]][x] for x in F)**2 for h in F)
        assert t*v*v <= (q*sum(a*a for a in f)**2)**2

    total = sym = matched = 0
    for L in maps:
        LT = adj(L)
        assert adj(LT) == L
        assert all(pr[L[x]][y] == pr[x][LT[y]] for x, y in product(F, repeat=2))
        if L == LT:
            verify_symmetric(L)
            sym += 1
        f = [rng.randrange(-2, 3) for _ in F]
        g = [rng.randrange(-1, 2) for _ in F]
        verify_shift(L, f)
        for a in range(1, q):
            ax = [mul(a, x) for x in F]
            ai = ax.index(1)
            M = [mul(ai, LT[t]) for t in ax]
            MT = adj(M)
            assert all(MT[ax[x]] == ax[L[x]] for x in F)
            matched += 1
            # Mean square over intercepts before dropping the g factor.
            lhs = sum(sum(f[x]*g[ax[x]^b]*(-1)**pr[L[x]][ax[x]^b]
                          for x in F)**2 for b in F)
            rhs = 0
            for h in F:
                u = sum(f[x^h]*f[x]*(-1)**pr[LT[ax[h]]][x] for x in F)
                v = sum(g[y^ax[h]]*g[y]*(-1)**pr[L[h]][y] for y in F)
                rhs += u*v*(-1)**pr[L[h]][ax[h]]
            assert lhs == rhs
            for N in [M, rng.choice(maps)]:
                b = rng.choice(F)
                for x, u in product(F, repeat=2):
                    diff = pr[L[x]][ax[u]^b] ^ pr[N[u]][ax[x]^b]
                    mixed = pr[x][LT[ax[u]] ^ ax[N[u]]]
                    assert diff == mixed ^ pr[L[x]][b] ^ pr[N[u]][b]
                    if N == M:
                        assert mixed == 0
                    total += 1
    print(f"q={q} seed={8102808+d} operators={len(maps)} symmetric={sym}"
          f" matched={matched} defect_identities={total}")


def check_projections():
    # The low component of a frequency need not be among the first labels.
    # Work in the three-dimensional dual space with all subsets as indicators.
    G = range(8)
    cosets = {}

    def s(x, y):
        return (x & y).bit_count() & 1

    def P(A, f):
        if A not in cosets:
            cosets[A] = [[y for y in G if not any(s(x ^ y, a) for a in A)] for x in G]
        # All numbers have power-of-two denominators and are exactly representable.
        return [sum(f[y] for y in c)/len(c) for c in cosets[A]]

    flag = [frozenset(range(1 << d)) for d in range(4)]
    chain = [frozenset([0]), frozenset([0, 4]), frozenset([0, 2, 4, 6]), frozenset(G)]
    checks = strict = 0
    for mask in range(256):
        W = [(mask >> x) & 1 for x in G]
        for V in flag:
            Wj = P(V, W)
            err = [abs(a-b) for a, b in zip(W, Wj)]
            D = [max(col) for col in zip(*(P(K & T, err) for K in chain for T in flag))]
            assert sum(v*v for v in D) <= 16*sum(v*v for v in err)
            for K in chain:
                for a in G:
                    if a in K:
                        continue
                    J = frozenset([0, a])
                    zero = [t == 0 for t in P(J, W)]
                    B = P(K, [v*z for v, z in zip(Wj, zero)])
                    assert all(b <= m for b, m in zip(B, D))
                    strict += P(V, B) != B
                    checks += 1
    assert strict
    print(f"binary projection tests={checks} larger final phase space needed={strict}")


if __name__ == "__main__":
    check(2, 0b111)
    check(3, 0b1011)
    check_projections()
