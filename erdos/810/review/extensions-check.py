"""Independent integer tests for projective-extensions.md. Standard Python 3.10+."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import isqrt


class Field:
    """Encode the ith power of a primitive element by i+1. Infinity has code q."""

    def __init__(self, p, degree):
        q = self.q = p**degree
        self.points = range(q + 1)
        self.elements = range(q)
        self.square = set(range(1, q, 1 if p == 2 else 2))

        # A companion matrix with one cycle through all nonzero vectors
        # equips the vector space with multiplication by a primitive element.
        zero = (0,) * degree
        one = (1,) + zero[1:]
        for coeff in product(range(p), repeat=degree):
            if coeff[0] == 0:
                continue
            vector, v = [zero], one
            while v not in vector:
                vector.append(v)
                shift = (0,) + v[:-1]
                v = tuple((x + c*v[-1]) % p for x, c in zip(shift, coeff))
            if len(vector) == q and v == one:
                break
        else:
            raise AssertionError("no primitive companion")
        self.coeff = coeff
        code = {u: i for i, u in enumerate(vector)}
        self.add = [[code[tuple((a+b) % p for a, b in zip(u, v))]
                     for v in vector] for u in vector]
        self.neg = [row.index(0) for row in self.add]
        self.sub = [[row[i] for i in self.neg] for row in self.add]
        self.mul = [[1 + (a+b-2) % (q-1) if a*b else 0
                     for b in range(q)] for a in range(q)]
        self.inv = [None] + [1 + (1-a) % (q-1) for a in range(1, q)]
        for a in self.elements:
            for b in self.elements:
                for c in self.elements:
                    assert self.mul[a][self.add[b][c]] == self.add[self.mul[a][b]][self.mul[a][c]]

    def sigma(self, t):
        return (0,) + tuple(1 + i*t % (self.q-1) for i in range(self.q-1)) + (self.q,)

    def matrices(self, order):
        # x -> a*x+b or x -> b+a/(x-d), parametrized by the pole.
        base = [x for x in self.elements if self.sigma(order)[x] == x]
        assert len(base) == order
        for a, b in product(base[1:], base):
            yield a, b, 0, 1
            for d in base:
                yield b, self.sub[a][self.mul[b][d]], 1, self.neg[d]

    def act(self, mat):
        a, b, c, d = mat
        plus, times, inv = self.add, self.mul, self.inv
        def divide(x, y):
            return times[x][inv[y]] if y else self.q
        return tuple(divide(plus[times[a][x]][b], plus[times[c][x]][d])
                     for x in self.elements) + (divide(a, c),)

    def det(self, mat):
        a, b, c, d = mat
        return self.sub[self.mul[a][d]][self.mul[b][c]]

    def adj(self, mat):
        a, b, c, d = mat
        return d, self.neg[b], self.neg[c], a

    def times(self, mat, other):
        a, b, c, d = mat
        e, f, g, h = other
        m, p = self.mul, self.add
        return (p[m[a][e]][m[b][g]], p[m[a][f]][m[b][h]],
                p[m[c][e]][m[d][g]], p[m[c][f]][m[d][h]])

    def ratio(self, x, y):
        return self.mul[x][self.inv[y]]

    def bracket(self, x, y):
        assert x != y
        return 1 if x == self.q else self.neg[1] if y == self.q else self.sub[x][y]


def compose(g, h):
    return tuple(g[x] for x in h)


def triple_representatives(F):
    # Sublines over GF(2) are precisely the unordered triples. The two
    # columns below send infinity, 0, 1 to i, j, k respectively.
    for i, j, k in combinations(F.points, 3):
        a = F.bracket(k, j)
        b = F.bracket(i, k)
        m = F.mul[i][a], F.mul[j][b], a, b
        g = F.act(m)
        assert (g[F.q], g[0], g[1]) == (i, j, k)
        yield g, m


def sublines(F, G, s):
    # By conjugacy, compare the ordinary subfield group against each conjugate.
    q, fr = F.q, F.sigma(s)
    small = frozenset(x for x in F.points if fr[x] == x)
    big = set(F.points) - small
    subgroup = {F.act(m): m for m in F.matrices(s)}
    assert len(subgroup) == s**3 - s
    in_special = {h: m for h, m in subgroup.items() if F.det(m) in F.square}
    if G is None:
        assert s == 2
        elements = triple_representatives(F)
    else:
        assert in_special.keys() == {g for g, m in G.items() if F.det(m) in F.square
                                    and all(g[x] in small for x in small)}
        elements = G.items()

    zs, intersections, two = {}, Counter(), 0
    for g, m in elements:
        line = frozenset(g[x] for x in small)
        zm = F.times(m, F.adj(tuple(fr[a] for a in m)))
        z = F.act(zm)
        if line in zs:
            assert zs[line] == z
            continue
        zs[line] = z
        if line == small:
            assert z == tuple(F.points)
            continue
        # Intersect via the subline's setwise stabilizer, then check
        # centralization on the nose or up to the factor -1.
        signs = set()
        size = 0
        for h, a in in_special.items():
            in_both = all(h[x] in line for x in line)
            assert in_both == (compose(h, z) == compose(z, h))
            if in_both:
                left, right = F.times(a, zm), F.times(zm, a)
                if left == right:
                    signs.add(1)
                else:
                    assert left == tuple(F.neg[c] for c in right)
                    signs.add(-1)
                size += 1
        intersections[size] += 1
        two += len(signs) == 2
    assert len(zs) == len(set(zs.values())) == (q**3-q)//len(subgroup)
    print(f"q={q} s={s} sublines={len(zs)} intersection sizes:counts={sorted(intersections.items())} both signs={two}")
    if q == s**3:
        # Identify x with the unique group element sending a fixed point to x.
        point = min(big)
        lifts = {g[point]: g for g in subgroup}
        assert len(lifts) == len(subgroup) and lifts.keys() == big
        inverses = {x: F.act(F.adj(subgroup[g])) for x, g in lifts.items()}
        wrong = 0
        for x, y in product(big, repeat=2):
            assert compose(lifts[y], inverses[x])[x] == y
            wrong += compose(inverses[x], lifts[y])[x] != y
        print(f"  cubic group cells={len(big)**2} wrong product order failures={wrong}")
    if q == s**2:
        # All E* elements are squares in its quadratic extension.
        # Here we need PSL2(E), which uses squares taken inside E.
        small_squares = {F.mul[x][x] for x in small - {q, 0}}
        psl = {h for h, m in subgroup.items() if F.det(m) in small_squares}
        assert all({g[x] for g in psl} == big for x in big)
        assert all({F.det(m) in small_squares for g, m in subgroup.items() if g[x] == x}
                   == ({True, False} if s % 2 else {True}) for x in big)
        schur(s, sorted(big), psl)


def schur(s, points, group):
    # Exhaust all signs for n<=12, and signs of weight <=2 for n=20.
    n, size = len(points), len(group)
    perms = [tuple(points.index(h[x]) for x in points) for h in group]
    orbits = set()
    for i, j in product(range(n), repeat=2):
        orbits.add(frozenset((h[i], h[j]) for h in perms))
    count = 0
    for mask in range(1 << n):
        if n > 12 and mask.bit_count() > 2:
            continue
        c = [1 if mask & (1 << i) else -1 for i in range(n)]
        square = sum(c)**2
        moment = sum(sum(c[i]*c[j] for i, j in enumerate(h))**2 for h in perms)
        projection = sum((size//len(o))*sum(c[i]*c[j] for i, j in o)**2 for o in orbits)
        assert projection == moment
        assert (s-1)*n*n*moment <= size*((s-1)*square**2 + 2*(n*n-square)**2)
        count += 1
    print(f"  quadratic action n={n} pair orbits={len(orbits)} Schur tests={count}")


def cross_ratios(F, G):
    q = F.q
    bracket, times = F.bracket, F.mul
    def parity(x):
        return 1 if x in F.square else -1

    # Start at (infinity,0,1,t) and act by every projectivity. The
    # stabilizer of an ordered triple is trivial. Include infinite entries.
    assert len({(g[q], g[0], g[1]) for g in G}) == len(G) == (q+1)*q*(q-1)
    sizes = Counter()
    for g, m in G.items():
        x, u, y = g[q], g[0], g[1]
        xy, uy = bracket(x, y), bracket(u, y)
        sign = parity(bracket(x, u))*parity(xy)*parity(uy)
        assert sign == parity(F.neg[1])*parity(F.det(m))
        for t in range(2, q):
            v = g[t]
            r = F.ratio(times[xy][bracket(u, v)], times[bracket(x, v)][uy])
            assert r == t
            sizes[t, sign] += 1
    assert set(sizes.values()) == {len(G)//(1 if q % 2 == 0 else 2)}
    print(f"q={q} ordered quadruples={sum(sizes.values())} special-group orbits={len(sizes)}")


def characters(F, board):
    # Work in the integral group ring of F*. Compare direct coefficients
    # of each cross ratio to cyclic autocorrelations of row products.
    q, d, m, sub = F.q, F.q-1, F.mul, F.sub
    direct, signed = Counter(), Counter()
    conv, mixed = Counter(), Counter()
    for x, u in product(F.elements, repeat=2):
        weights = {y: board[x][y]*board[u][y] for y in F.elements if y not in (x, u)}
        first = Counter()
        for y, wy in weights.items():
            first[F.ratio(sub[x][y], sub[u][y])-1] += wy
            for v, wv in weights.items():
                top = m[sub[x][y]][sub[u][v]]
                bottom = m[sub[x][v]][sub[u][y]]
                i = F.ratio(top, bottom)-1
                direct[i] += wy*wv
                if q % 2 and x != u:
                    triple = m[sub[x][u]][m[sub[x][y]][sub[u][y]]]
                    signed[i] += (1 if triple in F.square else -1)*wy*wv
        for i, wi in first.items():
            for j, wj in first.items():
                conv[(i-j) % d] += wi*wj
                if q % 2 and x != u:
                    eps = 1 if sub[x][u] in F.square else -1
                    mixed[(i-j) % d] += eps*(-1)**i*wi*wj
    assert conv == direct and mixed == signed
    assert 0 <= d*direct[0] <= 2*q**4


def involutions(F, G, t):
    q = F.q
    fr = F.sigma(t)
    m, sub, plus, neg = F.mul, F.sub, F.add, F.neg
    identity = tuple(F.points)
    pairs, sample, invs = Counter(), {}, []
    checked = 0
    for g, mat in G.items():
        dual = tuple(fr[x] for x in mat)
        k, b0, c0, l = F.times(mat, dual)
        perm = compose(g, fr)
        scalar = b0 == c0 == 0 and k == l
        assert scalar == (compose(perm, perm) == identity)
        if not scalar:
            continue
        invs.append(perm)
        if perm == identity:
            continue
        lam = F.ratio(k, F.det(mat))
        assert tuple(m[lam][v] for v in F.adj(mat)) == dual
        a, b, c, d = mat
        num = [plus[m[a][fr[x]]][b] for x in F.elements]
        den = [plus[m[c][fr[x]]][d] for x in F.elements]
        H = [[sub[m[u][den[x]]][num[x]] for x in F.elements] for u in F.elements]
        assert sum(x == perm[x] for x in F.points) <= (2 if t == 1 else t+1)
        for x, u in product(F.elements, repeat=2):
            assert fr[H[u][x]] == m[neg[lam]][H[x][u]]
            checked += 1
            y, v = perm[x], perm[u]
            if y in (x, u, q) or v in (x, u, q):
                continue
            assert H[u][x] and H[x][u] and H[x][x] and H[u][u]
            left = F.ratio(sub[u][y], sub[x][y])-1
            right = F.ratio(sub[x][v], sub[u][v])-1
            center = F.ratio(H[x][x], H[u][u])-1
            triple = left, right, center
            pairs[triple] += 1
            if (q, t) == (9, 3):
                sample.setdefault(triple, (mat, x, u))

    def length(i):
        j = i % (q-1)
        return min(j, q-1-j)

    def closed(i):
        return max(length(i), length(t*i))

    total = failures = equal_fail = 0
    witness = None
    for triple, count in pairs.items():
        for r in range(1, q-1):
            a, b, c = (i*r for i in triple)
            assert abs(closed(a)-closed(b)) <= closed(c)
            total += count
            if abs(length(a)-length(b)) > length(c):
                failures += count
                if not length(c):
                    equal_fail += count
                    if sample and witness is None:
                        witness = sample[triple], r, (length(a), length(b), length(c)), (closed(a), closed(b), closed(c))
    if t == 1:
        assert failures == 0
    if (q, t) == (9, 3):
        assert (total, failures) == (4032, 1152)
    print(f"q={q} twist={t} nonidentity={checked//(q*q)} H identities={checked} closed tests={total} unclosed failures={failures} at equal centers={equal_fail}")
    if witness:
        print("  witness (matrix,x,u), character index, two lengths and center distance before/after closure", witness)
    return invs


def second_image(F, G, t, invs):
    # Test every possible w and p=w h of square one with the same field
    # component. Check the original graph equation after a noncentral shift.
    q = F.q
    special = {g for g, a in G.items() if F.det(a) in F.square}
    p0 = F.act((1, 1, 0, 1))
    p0_inv = F.act((1, F.neg[1], 0, 1))
    charts = {(a, b): {x: F.ratio(F.bracket(x, a), F.bracket(x, b))-1
                       for x in F.points if x not in (a, b)}
              for a, b in product(F.points, repeat=2) if a != b}
    tests = max_size = without_shift = 0
    for w in invs:
        slopes = defaultdict(set)
        for p in invs:
            h = compose(w, p)
            if h not in special:
                continue
            h_inv = compose(p, w)
            assert compose(h, h_inv) == tuple(F.points)
            assert compose(w, compose(h, w)) == h_inv
            z = compose(h, p0)
            z_inv = compose(p0_inv, h_inv)
            lhs = compose(p0_inv, z)
            beta = compose(w, compose(compose(p0, z_inv), w))
            assert lhs == compose(p0_inv, compose(beta, p0))
            without_shift += lhs != beta
            for a, b in enumerate(h):
                if b == w[a]:
                    continue
                tests += 1
                assert h[w[b]] == w[a]
                source, target = charts[a, w[b]], charts[b, w[a]]
                values = {(target[h[x]]-v) % (q-1) for x, v in source.items()}
                assert len(values) == 1 and not (values & slopes[a, b])
                slopes[a, b].update(values)
        max_size = max([max_size] + [len(values) for values in slopes.values()])
    assert 0 < max_size <= q-1
    print(f"  second images={tests} max distinct slopes={max_size} missing conjugation errors={without_shift}")


def main():
    for prime, degree in ((2, 2), (2, 3), (3, 2), (2, 4), (5, 2), (3, 3)):
        F = Field(prime, degree)
        q = F.q
        print(f"GF({q}) companion={F.coeff}")
        G = {F.act(m): m for m in F.matrices(q)}
        for j in range(1, degree):
            if degree % j == 0:
                sublines(F, G, prime**j)
        cross_ratios(F, G)
        boards = [[[1 for _ in F.elements] for _ in F.elements]]
        boards += [[[(x*y + x**2 + r*y**2 + r*x + 3*y) % 7 % 3 - 1
                     for y in F.elements] for x in F.elements] for r in (1, 2, 3)]
        for board in boards:
            characters(F, board)
        print(f"  ordinary and applicable signed Fourier coefficient arrays checked for {len(boards)} boards")
        for t in ((1, isqrt(q)) if degree % 2 == 0 else (1,)):
            invs = involutions(F, G, t)
            if q <= 16:
                second_image(F, G, t, invs)
    for degree in (5, 6):
        F = Field(2, degree)
        print(f"GF({F.q}) companion={F.coeff}")
        sublines(F, None, 2)


if __name__ == "__main__":
    main()
