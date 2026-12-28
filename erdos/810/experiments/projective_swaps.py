"""Integer identities in affine and projective swap counts. Python 3."""
from collections import Counter
from itertools import permutations, product
from random import Random


def affine(p, rng):
    F = range(p)
    units = range(1, p)
    inv = {a: pow(a, -1, p) for a in units}
    samples = 0
    for a, b in product(units, F):
        for u, v in product(F, repeat=2):
            new_u, new_v = a*v % p, inv[a]*u % p
            assert u*v % p == new_u*new_v % p
            s = (v-new_v)*b % p
            # Verify the full phase on three affinely independent inputs.
            for x, y in [(0, 0), (0, 1), (1, 0)]:
                rx, ry = (y-b)*inv[a], a*x+b
                assert (u*rx + v*ry - s - new_u*x - new_v*y) % p == 0
            if u*v:
                assert a == u*v*inv[new_v]*inv[v] % p
            if not v and u:
                assert a == u*inv[new_v] % p
            samples += 1
        for x, w in product(F, repeat=2):
            y, t = a*x+b, a*w+b
            # Equal frequencies in the two phase weights.
            Q = lambda h: a*h*h + 2*b*h
            assert (w-x)*(y+t) == Q(w)-Q(x)

    def coefficients():
        B = {(x, y): rng.choice([-1, 0, 1]) for x, y in product(F, repeat=2)}
        # p^2 times the translation average.
        H = {(d, s): sum(B[x, y]*B[(x+d)%p, y]*B[x, (y+s)%p]*B[(x+d)%p, (y+s)%p]
                         for x, y in product(F, repeat=2))
             for d, s in product(F, repeat=2)}
        # p^3 times c(d,k), as a polynomial at a primitive p-th root.
        c = {}
        for d, k in product(F, repeat=2):
            z = [0]*p
            for x, y, w in product(F, repeat=3):
                z[k*(y-w) % p] += B[x, y]*B[(x+d)%p, y]*B[x, w]*B[(x+d)%p, w]
            c[d, k] = z
        return H, c

    H, C = coefficients()
    G, D = coefficients()
    for a in units:
        # Equality at a primitive p-th root by reduction modulo 1 + T + ... + T^(p-1).
        z = [0]*p
        z[0] -= p*sum(H[d, s]*G[a*d % p, s*inv[a] % p] for d, s in product(F, repeat=2))
        for d, k in product(F, repeat=2):
            f, g = C[d, k], D[a*d % p, a*k % p]
            for i, j in product(F, repeat=2):
                z[(i+j) % p] += f[i]*g[j]
        assert len(set(z)) == 1
    return samples, p-1


def involutions(p):
    F = range(p)
    units = range(1, p)
    inv = {a: pow(a, -1, p) for a in units}
    checked = 0
    polys = []
    for a, b, c in product(F, repeat=3):
        if (a*a+b*c) % p == 0 or (a or b or c) != 1:
            continue
        Q = lambda x: (c*x*x-2*a*x-b) % p
        factors = {x for x in F if not Q(x)}
        # For split forms record the actual two fixed points.
        if not c:
            factors.add(p)
        assert len(factors) in (0, 2)
        polys.append((c, -2*a % p, -b % p))
        P = {x: (a*x+b)*inv[(c*x-a) % p] % p for x in F if (c*x-a) % p}
        good = {x: v for x, v in P.items() if v != x}
        for x, y in good.items():
            assert P[y] == x
            for u, v in good.items():
                H = (c*x*u - a*(x+u)-b) % p
                assert H*inv[Q(x)] % p == (u-y)*inv[(x-y) % p] % p
                assert H*inv[Q(u)] % p == (x-v)*inv[(u-v) % p] % p
                assert (u == y) == (x == v)
                checked += 1
    assert len(set(polys)) == len(polys) == p*p
    return checked


def projective(p, rng):
    n = p+1
    F = range(p)
    units = range(1, p)
    P = range(n)
    inv = {a: pow(a, -1, p) for a in units}
    generator = next(g for g in units if len({pow(g, k, p) for k in range(p-1)}) == p-1)
    log = {pow(generator, k, p): k for k in range(p-1)}

    def det(x, y):
        return 1 if x == p else -1 if y == p else x-y

    labels = Counter()
    for x, w, y, v in permutations(P, 4):
        t = det(x, y)*det(w, v)*inv[det(x, v)*det(w, y) % p] % p
        eps = pow(det(x, w)*det(x, y)*det(w, y), (p-1)//2, p)
        labels[t, eps] += 1
    assert len(labels) == 2*(p-2)
    assert set(labels.values()) == {p*(p*p-1)//2}

    # Logarithms give all multiplicative characters simultaneously.
    B = {(x, y): rng.choice([-1, 0, 1]) for x, y in product(F, repeat=2)}
    direct = [Counter(), Counter()]
    separated = [Counter(), Counter()]
    for x, w, y, v in product(F, repeat=4):
        if x == y or w == v or x == v or w == y:
            continue
        t = (x-y)*(w-v)*inv[(x-v)*(w-y) % p] % p
        r = (x-w)*(x-y)*(w-y) % p
        sgn = 0 if not r else (-1)**log[r]
        score = B[x, y]*B[w, v]*B[x, v]*B[w, y]
        direct[0][log[t]] += score
        direct[1][log[t]] += sgn*score
        if t == 1:
            assert x == w or y == v
    for x, w in product(F, repeat=2):
        f = Counter()
        for y in F:
            if y != x and y != w:
                f[log[(x-y)*inv[(w-y) % p] % p]] += B[x, y]*B[w, y]
        for i, j in product(f, repeat=2):
            k = (i-j) % (p-1)
            separated[0][k] += f[i]*f[j]
            if x != w:
                separated[1][k] += (-1)**(log[(x-w) % p]+i)*f[i]*f[j]
    assert all(f[k] == g[k] for f, g in zip(direct, separated) for k in range(p-1))
    assert 0 <= (p-1)*direct[0][0] <= 2*p**4
    return len(labels), direct[0][0], direct[1][0]


if __name__ == "__main__":
    rng = Random(8102840)
    print("p affine_frequencies slope_identities involution_pairs orbit_labels t1_sum t1_signed")
    for p in (3, 5, 7, 11, 13, 17, 19):
        print(p, *affine(p, rng), involutions(p), *projective(p, rng))
    print("All identities verified using integer arithmetic.")

