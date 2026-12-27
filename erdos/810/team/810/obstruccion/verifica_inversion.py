"""Finite exact checks for inversion.md. No external dependencies."""
from collections import Counter
from itertools import product
from random import Random

SEED = 810271229
rng = Random(SEED)


def check(p):
    def omega(a, d):
        return (a[0]*d[1] - a[1]*d[0]) % p

    def times(a, d):
        return (a[0]*d[1] + a[1]*d[0]) % p

    def solve(a, b):
        return ((b[0]-a[0])*inv[a[1]] % p, (b[1]-a[1])*inv[a[0]] % p)

    def L(i, a):
        return ((a[0]+i[0]*a[1]) % p, (a[1]+i[1]*a[0]) % p)

    def phase(a, d, i):
        return ((d[0]-a[0])*i[0]+(d[1]-a[1])*i[1]) % p

    def lin(a, d):
        return ((d[0]-a[0])*inv[a[1]]*inv[d[1]]
                - (d[1]-a[1])*inv[a[0]]*inv[d[0]]) % p

    def add(a, d):
        return ((a[0]+d[0]) % p, (a[1]+d[1]) % p)

    def f(i, x):
        return ((i[0]+x[0]+i[1]*x[1]) % p, (i[1]+x[1]+i[0]*x[0]) % p)

    inv = {i: pow(i, -1, p) for i in range(1, p)}
    V = list(product(range(p), repeat=2))
    G = list(product(range(1, p), repeat=2))
    I = [i for i in V if i[0]*i[1] % p != 1]
    bad = [i for i in V if i not in I]
    assert len(I) == p**2-p+1
    signs = {(i, j): rng.choice((-1, 1)) for i in V for j in V if i <= j}

    def sign(i, j):
        return signs[i, j] if i <= j else -signs[j, i]

    def h(i, x):
        return f(i, x[0]), sign(i, x[0])*x[1]

    for i in I:
        assert len({h(i, x) for x in product(V, (-1, 1))}) == 2*p*p
        for j in I:
            if i != j:
                for s in (-1, 1):
                    assert h(i, (j, s)) == h(j, (i, -s))
    # Each bad argument contributes p preimages on its image line.
    cnt = Counter(f(i, x) for i in V for x in bad)
    assert max(cnt.values()) <= 3*p
    top = 0
    for a in G:
        for d in G:
            for i in V:
                b, c = L(i, a), L(i, d)
                assert solve(a, b) == i and solve(d, c) == i
                assert times(a, c) == times(b, d)
                u, v = a[1]*c[0] % p, b[0]*d[1] % p
                assert (v-u-omega(a, d)) % p == 0
                intercept = phase(a, d, solve(a, (omega(a, d)*inv[d[1]] % p,
                                                   (times(a, c)-omega(a, d))*inv[d[0]] % p)))
                assert (phase(a, d, i)-lin(a, d)*u-intercept) % p == 0
        for e in G:
            if e == a:
                continue
            labels = Counter(((omega(a, d)-omega(e, d)) % p,
                              (lin(a, d)-lin(e, d)) % p) for d in G)
            collisions = sum(n*n for n in labels.values())
            assert collisions <= 4*p*p
            top = max(top, collisions)
    print(f'p={p}, r={len(I)}, N={2*p*p}. Negative test {2-len(I)}/{len(I)}.')
    print(f'  Fourier identities {len(G)**2*p*p}. Max Weyl collisions {top} <= {4*p*p}.')


if __name__ == '__main__':
    print(f'Seed {SEED}. Finite checks only.')
    for prime in [3, 5, 7]:
        check(prime)
