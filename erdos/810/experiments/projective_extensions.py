"""Exact checks for the projective-line argument. Use Python 3.10+."""
from functools import cache
from itertools import product
from math import isqrt


class Field:
    """The base-p digits are coefficients in a polynomial basis."""

    def __init__(self, p, coeffs):
        m = len(coeffs)
        q = self.q = p**m
        F = self.F = range(q)

        def at(x, i):
            return (x // (p**i)) % p

        def code(d):
            return sum((c % p) * p**j for j, c in enumerate(d))

        def mul(x, y):
            a = [0] * (2*m-1)
            for i, j in product(range(m), repeat=2):
                a[i+j] += at(x, i)*at(y, j)
            for i in reversed(range(m, 2*m-1)):
                for j, c in enumerate(coeffs):
                    a[i-m+j] -= c*a[i]
            return code(a[:m])

        self.add = [[code(at(x, i)+at(y, i) for i in range(m))
                     for y in F] for x in F]
        self.neg = [self.add[x].index(0) for x in F]
        self.mul = [[mul(x, y) for y in F] for x in F]
        self.inv = [None] + [self.mul[x].index(1) for x in range(1, q)]
        for gen in range(1, q):
            self.log = {}
            x = 1
            for i in range(q-1):
                self.log[x] = i
                x = self.mul[x][gen]
            if len(self.log) == q-1:
                return
        raise AssertionError("no generator")

    def matrix(self, size):
        # Normalize the first nonzero coefficient.
        same = self.power(size)
        for a, b, c, d in product((x for x in self.F if same[x] == x), repeat=4):
            if (a or b or c or d) == 1 and self.mul[a][d] != self.mul[b][c]:
                yield a, b, c, d

    def project(self, M, x):
        a, b, c, d = M
        if x == self.q:
            num, den = a, c
        else:
            num = self.add[self.mul[a][x]][b]
            den = self.add[self.mul[c][x]][d]
        return self.mul[num][self.inv[den]] if den else self.q

    def power(self, t):
        p = dict(zip(self.log.values(), self.log))
        return [0]+[p[t*self.log[x] % (self.q-1)] for x in range(1, self.q)] + [self.q]


def involutions(K, t):
    q = K.q
    proj = range(q+1)
    frob = K.power(t)
    log, sub = K.log, lambda x, y: K.add[x][K.neg[y]]
    elts = pairs = bad = 0

    def norm(a):
        u = a % (q-1)
        return min(u, q-1-u)

    def closed(a):
        return max(norm(a), norm(t*a))

    @cache
    def failures(left, right, center):
        count = 0
        for k in range(1, q-1):
            assert abs(closed(k*left)-closed(k*right)) <= closed(k*center)
            count += abs(norm(k*left)-norm(k*right)) > norm(k*center)
        return count

    for M in K.matrix(q):
        p = [K.project(M, frob[i]) for i in proj]
        if p == list(proj) or any(p[p[i]] != i for i in proj):
            continue
        elts += 1
        assert sum(p[i] == i for i in proj) <= (2 if t == 1 else t+1)
        good = [i for i in K.F if p[i] != i and p[i] != q]
        den = {x: K.add[K.mul[M[2]][frob[x]]][M[3]] for x in good}

        def h(u, x):
            return K.mul[sub(u, p[x])][den[x]]

        multiplier = set()
        for x, u in product(good, repeat=2):
            assert bool(h(u, x)) == bool(h(x, u))
            if not h(u, x):
                continue
            multiplier.add((log[h(x, u)]-t*log[h(u, x)]) % (q-1))
            L = log[sub(u, p[x])] - log[sub(x, p[x])]
            R = log[sub(x, p[u])] - log[sub(u, p[u])]
            J = log[h(x, x)] - log[h(u, u)]
            bad += failures(L % (q-1), R % (q-1), J % (q-1))
            pairs += q-2
        assert len(multiplier) <= 1

    assert elts == (q*q-1 if t == 1 and q % 2 == 0 else
                    q*q if t == 1 else t*(q+1))
    print("q, twist, involutions, distance tests, failures without companion",
          q, t, elts, pairs, bad)
    return bad


def subfield(K, s):
    q = K.q
    sigma = K.power(s)
    base = [x for x in range(q+1) if sigma[x] == x]
    larger = [x for x in K.F if sigma[x] != x]
    L = list(K.matrix(s))
    assert len(L) == s**3-s
    if q == s**3:
        for x in larger:
            assert {K.project(M, x) for M in L} == set(larger)
        print("degree three regular action", s, q, len(L))
        return
    assert q == s*s
    group = [M for M in L if any(
        K.mul[M[0]][M[3]] == K.add[K.mul[a][a]][K.mul[M[1]][M[2]]]
        for a in base if a not in (0, q))]
    assert len(group) == len(L)//(1 if s % 2 == 0 else 2)
    for x in larger:
        assert {K.project(M, x) for M in group} == set(larger)
    twists = [list(range(q+1))]
    if isqrt(s)**2 == s:
        twists.append(K.power(isqrt(s)))
    checks = 0
    for w in twists:
        good = [M for M in L if all(K.project(M, w[K.project(M, x)]) == w[x]
                                   for x in base)]
        for a, b in product(base, repeat=2):
            if b == w[a]:
                continue
            selected = [M for M in good if K.project(M, a) == b]
            assert all(K.project(M, w[b]) == w[a] for M in selected)
            assert len(selected) <= s-1
            if selected:
                # The ratio between two maps with both images fixed acts on
                # each remaining small-line point with distinct images.
                for u in set(base)-{a, w[b]}:
                    assert len({K.project(M, u) for M in selected}) == len(selected)
            checks += len(selected)
    print("degree two transitive action, two-image tests", s, q, len(group), checks)


if __name__ == "__main__":
    bad_count = 0
    for p, coeffs in [(2, [1, 1]), (2, [1, 1, 0]), (3, [1, 0]),
                      (2, [1, 1, 0, 0]), (5, [2, 0]), (3, [1, 2, 0])]:
        field = Field(p, coeffs)
        subfield(field, p if len(coeffs) == 3 else isqrt(field.q))
        assert not involutions(field, 1)
        if len(coeffs) != 3:
            bad_count += involutions(field, isqrt(field.q))
    assert bad_count > 0

