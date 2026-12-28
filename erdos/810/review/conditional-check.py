"""Independent finite tests for affine-rank, conditional-return and affine-limits.

Run with Python 3.10+ and assertions enabled. No external modules, randomness
or floating point. The tests concern finite identities and possible pitfalls.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product


def dot(x, y):
    return (x & y).bit_count() & 1


def subspaces(n):
    """Enumerate spans in F_2^n by adjoining one vector at a time."""
    spaces = {frozenset([0])}
    for v in range(1, 1 << n):
        spaces |= {s | frozenset(u ^ v for u in s) for s in spaces}
    return sorted(map(sorted, spaces))


def twisted_derivatives():
    n = 4
    q = 1 << n
    V = range(q)
    Ds = subspaces(n)
    assert len(Ds) == 67
    # For real signs, multiplying by an affine sign fixes 0 and the basis
    # without affecting absolute correlations. This enumerates all orbits.
    free = [x for x in V if x.bit_count() >= 2]
    forms = [
        [((d & 5) << 1) for d in V],
        [((d & 1) << 1) ^ ((d & 2) << 1) ^ ((d & 3) * 5) for d in V],
        [((d & 3) << 2) ^ ((d & 12) >> 2) ^ d for d in V],
    ]
    tested, tight = Counter(), Counter()
    for B in forms:
        assert all(B[x ^ y] == B[x] ^ B[y] for x in V for y in V)
        # Compute the radical on each D directly. Rank on V alone will
        # give a wrong bound on some of the proper subspaces.
        ranks = []
        for D in Ds:
            nr = sum(all(dot(B[d], x) == dot(B[x], d) for x in D) for d in D)
            t = (len(D) // nr).bit_length() - 1
            assert nr << t == len(D) and t % 2 == 0
            ranks.append(t)
        signs = [[1 - 2*dot(B[d], x) for x in V] for d in V]
        for values in product([-1, 1], repeat=len(free)):
            f = [1] * q
            for x, val in zip(free, values):
                f[x] = val
            sq = [sum(f[x ^ d]*f[x]*signs[d][x] for x in V)**2 for d in V]
            for D, t in zip(Ds, ranks):
                left = sum(sq[d] for d in D) << (t // 2)
                right = len(D) * q*q
                assert left <= right
                tested[t] += 1
                tight[t] += left == right
    assert all(tight[t] for t in (0, 2, 4))
    print("Twisted derivatives, all binary signs modulo affine signs on F2^4")
    print("  (rank on D, comparisons, equalities)", sorted((t, tested[t], tight[t]) for t in tested))

    # Scores are exponents of i. Check every symmetric form, even those
    # whose diagonal forces values outside {1,-1}.
    pairs = [(i, j) for i in range(n) for j in range(i, n)]
    cases = 0
    for bits in product([0, 1], repeat=len(pairs)):
        S = [0]*n
        for bit, (i, j) in zip(bits, pairs):
            S[i] |= (bit << j)
            S[j] |= (bit << i)
        Sd = [sum(dot(row, d) << i for i, row in enumerate(S)) for d in V]
        score = [sum((1 if i == j else 2) * bit * ((x >> i) & (x >> j) & 1)
                     for bit, (i, j) in zip(bits, pairs)) % 4 for x in V]
        for x, d in product(V, repeat=2):
            assert (score[x ^ d] - score[x] - score[d]) % 4 == 2*dot(Sd[d], x)
        for k in V:
            hist = Counter((score[x] + 2*dot(k, x)) % 4 for x in V)
            sq = (hist[0]-hist[2])**2 + (hist[1]-hist[3])**2
            assert sq * len(set(Sd)) in (0, q*q)
            cases += 1
    print("  symmetric binary forms and linear twists", cases)


class Field:
    """Polynomial basis from a monic polynomial, lower coefficients first."""
    def __init__(self, p, poly):
        self.p = p
        n = len(poly)
        q = self.q = p**n
        V = self.V = range(q)
        coords = [[(x // p**i) % p for i in range(n)] for x in V]

        def number(c):
            return sum((c[i] % p)*p**i for i in range(n))

        def multiply(x, y):
            c = [0]*(2*n-1)
            for i, a in enumerate(coords[x]):
                for j, b in enumerate(coords[y]):
                    c[i+j] += a*b
            for i in range(2*n-2, n-1, -1):
                for j, a in enumerate(poly):
                    c[i-n+j] -= a*c[i]
            return number(c)
        self.add = [[number([a+b for a, b in zip(coords[x], coords[y])]) for y in V] for x in V]
        self.sub = [[number([a-b for a, b in zip(coords[x], coords[y])]) for y in V] for x in V]
        self.mul = [[multiply(x, y) for y in V] for x in V]
        assert all(set(row) == set(V) for row in self.mul[1:])
        self.inv = [None] + [row.index(1) for row in self.mul[1:]]
        tr = []
        for x in V:
            t, u = 0, x
            for _ in range(n):
                t = self.add[t][u]
                v = 1
                for _ in range(p):
                    v = self.mul[v][u]
                u = v
            assert t < p and u == x
            tr.append(t)
        self.pair = [[tr[y] for y in row] for row in self.mul]
        assert len(set(map(tuple, self.pair))) == q
        self.coords = coords

    def linear(self):
        for images in product(self.V, repeat=len(self.coords[0])):
            values = []
            for coords in self.coords:
                y = 0
                for v, c in zip(images, coords):
                    y = self.add[y][self.mul[v][c]]
                values.append(y)
            yield tuple(values)

    def adjoint(self, L):
        by_trace = {tuple(col): i for i, col in enumerate(self.pair)}
        return tuple(by_trace[tuple(self.pair[L[x]][y] for x in self.V)] for y in self.V)


def norm_sq(hist, p):
    """Exact squared modulus of a sum of pth roots, p=2,3."""
    if p == 2:
        return (hist[0] - hist[1])**2
    assert p == 3
    return sum(hist[i]**2 - hist[i]*hist[(i+1) % 3] for i in range(p))


def affine_tests(F):
    V, q, p = F.V, F.q, F.p
    m, sub, add, pair = F.mul, F.sub, F.add, F.pair
    maps = list(F.linear())
    adj = {L: F.adjoint(L) for L in maps}
    assert all(adj[adj[L]] == L for L in maps)
    count, varying, graphs, max_var, odd = 0, 0, 0, 0, 0
    for L in maps:
        if p == 3 and L == adj[L]:
            s = [(2*pair[L[x]][x]) % p for x in V]
            assert all((s[add[x][u]] - s[x] - s[u] - pair[L[x]][u]) % p == 0
                       for x in V for u in V)
            for k in V:
                hist = Counter((s[x] + pair[k][x]) % p for x in V)
                assert norm_sq(hist, p)*len(set(L)) in (0, q*q)
                odd += 1
        partners = set()
        for a in range(1, q):
            def partner(U):
                return tuple(m[F.inv[a]][adj[U][y]] for y in m[a])
            P = partner(L)
            assert partner(P) == L
            partners.add(P)
            # Tilt both weights toward a single line, then compare the exact
            # histogram of the b-averaged square with its factored expansion.
            f = [(-pair[L[x]][m[a][x]] - pair[1][x]) % p for x in V]
            g = [pair[F.inv[a]][y] for y in V]
            left, right = Counter(), Counter()
            for b in V:
                c = [(f[x]+g[add[m[a][x]][b]]+pair[L[x]][add[m[a][x]][b]]) % p for x in V]
                if b == 0:
                    assert not any(c)
                left.update((i-j) % p for i in c for j in c)
            for d in V:
                ad = m[a][d]
                xpart = [(f[add[x][d]] - f[x] + pair[adj[L][ad]][x]) % p for x in V]
                ypart = [(g[add[y][ad]] - g[y] + pair[L[d]][y] + pair[L[d]][ad]) % p for y in V]
                right.update((i+j) % p for i in xpart for j in ypart)
            assert left == right
            graphs += 1

            # Use every defect, testing the correction on each endpoint pair.
            # The intercept cycles with the endpoints to expose missing terms.
            for M in maps:
                defect = [sub[adj[L][m[a][u]]][m[a][M[u]]] for u in V]
                assert (max(defect) == 0) == (P == M)
                assert defect.count(0)*len(set(defect)) == q
                for x in V:
                    for u in V:
                        b = (x + 2*u + a) % q
                        lhs = pair[L[x]][add[m[a][u]][b]] - pair[M[u]][add[m[a][x]][b]]
                        rhs = pair[x][defect[u]] + pair[L[x]][b] - pair[M[u]][b]
                        assert (lhs-rhs) % p == 0
                        count += 1
        varying += len(partners) > 1
        max_var = max(max_var, len(partners))
    assert varying == len(maps)-q
    print(f"F{q}: {graphs} graph expansions, {count} crossed corrections, {odd} odd twists")
    print(f"  maps with varying partner {varying}/{len(maps)}, max partners {max_var}")


def translated_rows(F):
    # Identity after translation averaging in (7). The intercept is
    # then uniform. Use a deliberately nonuniform distribution of slopes.
    q, p, V = F.q, F.p, F.V
    A = range(1, q)
    m, add = F.mul, F.add
    weights = [0] + [1+(a*a+2*a) % 5 for a in A]
    tests = 0

    def spectrum(values):
        ans = []
        for k in V:
            hist = Counter()
            for x in V:
                hist[F.pair[k][x]] += values[x]
            ans.append(norm_sq(hist, p))
        return ans

    for mask in range(1, 1 << (q-1)):
        f = [q*((mask >> i) & 1)-mask.bit_count() for i in V]
        f2 = spectrum(f)
        assert f2[0] == 0
        for seed in range(1, 1 << q, 1 if q == 4 else 29):
            g = [1-2*((seed >> x) & 1) for x in V]
            g2 = spectrum(g)
            lhs = q*sum(weights[a]*sum(f[x]*g[add[m[a][x]][b]] for x in V)**2
                        for a in A for b in V)
            rhs = sum(weights[a]*f2[m[a][k]]*g2[k] for a in A for k in V)
            assert lhs == rhs <= max(weights)*q*q*sum(t*t for t in f)*sum(t*t for t in g)
            tests += 1
    print(f"F{q}: {tests} centered row tests after averaging translations")


def scalar_growth():
    F = Field(2, [1, 1, 0, 0])
    V, m = F.V, F.mul
    div = [[None] + [m[u][F.inv[v]] for v in range(1, F.q)] for u in V]
    # Every candidate starting set containing 0 and 1, including a proper
    # subfield and very small sets not contained in any proper subfield.
    outcomes = Counter()
    for mask in range(1 << (F.q-2)):
        D = {0, 1} | {i+2 for i in range(F.q-2) if mask >> i & 1}
        k = 0
        while True:
            diffs = {x ^ y for x in D for y in D}
            P = {div[u][v] for u in diffs for v in diffs if v}
            assert D <= P and all(F.inv[x] in P for x in P if x)
            more = {x ^ y for x in P for y in P} | {m[x][y] for x in P for y in P}
            if more == P:
                outcomes[(k, len(P))] += 1
                break
            assert P < more
            w = min(more-P)
            E = {x ^ m[w][y] for x in D for y in D}
            assert D <= E and len(E) == len(D)**2
            D = E
            k += 1
    print("F16 field growth (squaring steps, final field size) and counts", sorted(outcomes.items()))
    # Subfield slopes can support exact matching, with maximal defect outside.
    L = tuple(m[m[x][x]][m[x][x]] for x in V)
    assert F.adjoint(L) == L
    image_sizes = Counter(len({L[m[a][x]] ^ m[a][L[x]] for x in V})
                          for a in range(1, F.q))
    assert image_sizes == {1: 3, 16: 12}
    print("  x^4 self-partner (defect rank, number of slopes)", sorted(
        (i.bit_length()-1, n) for i, n in image_sizes.items()))


def coefficients(F, B):
    assert F.p == 2
    V, q = F.V, F.q
    char = [[1-2*v for v in row] for row in F.pair]
    # N=q^3*c and H=q^2*Pi F_B are computed from separate sums.
    N, H = [], []
    for d in V:
        U = [[B[x][y]*B[x ^ d][y] for y in V] for x in V]
        N.append([sum(sum(U[x][y]*char[k][y] for y in V)**2 for x in V) for k in V])
        H.append([sum(U[x][y]*U[x][y ^ s] for x in V for y in V) for s in V])
    assert all(sum(row) <= q**3 for row in N)
    assert q*sum(t*t for row in H for t in row) == sum(t*t for row in N for t in row)
    # Positivity of every Fourier coefficient in two variables.
    for a, b in product(V, repeat=2):
        assert sum(N[d][k]*char[a][d]*char[b][k] for d in V for k in V) >= 0
    return N


def detection():
    F = Field(2, [1, 1])
    V, q = F.V, F.q
    tests = 0
    # All sign boards up to signs on rows and columns. Try every affine
    # translate of every additive graph as a large-coefficient subset.
    for signs in product([-1, 1], repeat=9):
        B = [[1 if not x*y else signs[3*(x-1)+(y-1)] for y in V] for x in V]
        N = coefficients(F, B)
        for L in F.linear():
            for offset in V:
                D = [d for d in V if N[d][L[d] ^ offset]*4 >= q**3]
                total = sum(N[x ^ y][L[x] ^ L[y]] for x in D for y in D)
                assert len(D)**2*q**3 <= 16*total <= 16*len(D)*sum(N[d][L[d]] for d in V)
                tests += 1
    print(f"F4 large coefficients: {tests} sign-board and translated graph pairs")

    F = Field(2, [1, 1, 0])
    V, q = F.V, F.q
    L = [F.mul[x][x] for x in V]
    B = [[1-2*F.pair[L[x]][y] for y in V] for x in V]
    N = coefficients(F, B)
    assert all(N[d][k] == q**3*(k == L[d]) for d in V for k in V)
    hits = max(sum(int(N[d][row[d]] > 0) for d in V) for row in F.mul)
    assert hits == 2
    print(f"F8 Frobenius graph: best scalar hits {hits}/{q}, additive hits {q}/{q}")


def average_by(values, keys):
    sums, sizes = Counter(), Counter(keys)
    for k, v in zip(keys, values):
        sums[k] += v
    return [Q(sums[k], sizes[k]) for k in keys]


def projections():
    # The known coordinates are a suffix, the martingale reads a prefix.
    # A complement uses both, and may vary with the value of the suffix.
    n = 7
    V = range(1 << n)
    prefix = [[x & ((1 << j)-1) for x in V] for j in range(n+1)]
    suffix = [[x >> (n-k) for x in V] for k in range(n+1)]
    cuts = [(k, ell, [u & (v >> (n-k)) for u, v in zip(suffix[k], prefix[ell])])
            for k in range(n+1) for ell in range(n+1)]
    # Keys for K intersect Gamma_ell are precisely the overlap of the two.
    Ws = [
        [int(x & 65 == 0) for x in V],
        [int((x & 3) == 0 and (x >> 5) != 0) for x in V],
        [int((x*x+7*x+1) % 17 < 3) for x in V],
        [Q((x ^ (x >> 3)) % 5, 4) for x in V],
    ]
    tested, need, failures, worst = 0, 0, 0, Q(0)
    for W in Ws:
        for j in range(n+1):
            Wj = average_by(W, prefix[j])
            h = [abs(w - v) for w, v in zip(W, Wj)]
            bounds = {(k, ell): average_by(h, keys) for k, ell, keys in cuts}
            D = list(map(max, zip(*bounds.values())))
            denom = sum(v*v for v in h)
            if denom:
                worst = max(worst, sum(v*v for v in D) / denom)
            assert sum(v*v for v in D) <= 16*denom
            for k in range(1, n):
                # Given alpha=(k,s) the suffix is s, and the rest is Haar.
                # All suffixes have the same weight. The mixture is Haar.
                for twist in range(k):
                    J = [sum((((x >> i) ^ (x >> (n-1-(i+twist) % k))) & 1) << i
                             for i in range(n-k)) for x in V]
                    assert len(set(zip(J, suffix[k]))) == len(V)
                    W0 = average_by(W, J)
                    Z = [int(not v) for v in W0]
                    vals = [v*z for v, z in zip(Wj, Z)]
                    expected = average_by(vals, suffix[k])
                    early = average_by(vals, [x & (y >> (n-k)) for x, y in zip(suffix[k], prefix[j])])
                    need += expected != early
                    # Project each low basis element onto K along J. It may
                    # need a coordinate beyond the original prefix.
                    ks = [n-1-(i+twist) % k if i < n-k else i for i in range(j)]
                    ell = max(ks, default=-1)+1
                    truncated = average_by(vals, [x & (y >> (n-k))
                                                   for x, y in zip(suffix[k], prefix[ell])])
                    assert expected == truncated
                    for x in V:
                        if suffix[k][x] % k != twist:
                            continue
                        assert W[x] == 0 or W0[x] > 0
                        assert expected[x] <= bounds[k, ell][x] <= D[x]
                        failures += expected[x] > bounds[k, j][x]
                        tested += 1
    assert need and failures
    print("Conditional projections: labels tested", tested, "premature identities failing", need)
    print("  premature pointwise inequalities failing", failures, "max squared norm ratio", worst)


def reweighting():
    # The row and column have 3 bits each. H has 2 bits with a flag
    # preserved by an invertible, nonidentity triangular linear map.
    mu = Counter()
    laws = []
    S = range(4)
    for s in S:
        law = {(x, x ^ s, (x + s + 2*t) % 4): Q((x+3*s+2*t) % 5, 64)
               for x in range(8) for t in range(2) if (x+3*s+2*t) % 5}
        law = Counter(law)
        for x in range(8):
            assert sum(v for d, v in law.items() if d[0] == x) <= Q(1, 8)
        laws.append(law)
        for d, v in law.items():
            mu[d] += v/len(S)
    masses = [sum(law.values()) for law in laws]
    assert len(set(masses)) > 1
    original = sum(t*t for t in masses)/len(S)
    final = sum(mu.values())
    assert original < final
    atom_bound = max(mu.values())  # C times the common mass of a board atom

    def phase_shift(t):
        return t ^ (2*(t & 1))

    def pair_labels(d, e, t1):
        t2 = phase_shift(t1 ^ d[2]) ^ e[2]
        return (d[0], e[1], t1), (e[0], d[1], t2)

    # Count both crosses in the occupied support before any reweighting.
    before, off_diag = Q(0), Q(0)
    for law in laws:
        for d, e in product(law, repeat=2):
            for t1 in range(4):
                x, y = pair_labels(d, e, t1)
                if mu[x] and mu[y]:
                    value = law[d]*law[e]/(4*len(S))
                    before += value
                    if d[0] != e[0]:
                        off_diag += value
    assert 0 < off_diag <= before <= original
    b = Q(1, 16)
    discarded_total = 0
    for j in range(3):
        J = 1 << j
        for ell in range(4):
            R = 1 << ell
            # The first ell row bits are the low-order bits.
            def coarse(d):
                return d[0] % R, d[1], d[2]

            def part(d):
                return d[0] % R, d[2] % J

            target = Counter()
            for d, v in mu.items():
                for h in range(d[2] % J, 4, J):
                    target[d[0] % R, d[1], h] += v*Q(J, 4)
            assert sum(target.values()) == final
            crossed = [Counter(), Counter()]
            remaining = [Counter(), Counter()]
            discarded = Q(0)
            for law in laws:
                parts = Counter()
                for d, v in law.items():
                    parts[part(d)] += v
                ends = [Counter(), Counter()]
                for d, e in product(law, repeat=2):
                    if part(d) != part(e):
                        continue
                    size = parts[part(d)]
                    for t1 in range(4):
                        x, y = pair_labels(d, e, t1)
                        assert (x[2] % J == d[2] % J) == (y[2] % J == e[2] % J)
                        if t1 % J != d[2] % J:
                            continue
                        value = law[d]*law[e]*Q(J, 4)/size
                        ends[0][d] += value
                        ends[1][e] += value
                        if size < b/R:
                            discarded += value/len(S)
                        for i, cell in enumerate((x, y)):
                            crossed[i][coarse(cell)] += value/len(S)
                            if size >= b/R:
                                remaining[i][cell] += value/len(S)
                assert ends[0] == ends[1] == law
            assert crossed[0] == crossed[1] == target
            assert discarded <= b*J
            discarded_total += discarded
            for cut in remaining:
                assert sum(cut.values()) == final - discarded
                assert all(v <= J*atom_bound/b for v in cut.values())
    assert discarded_total > 0
    # Haar marginals alone are insufficient: one bit, all endpoints at
    # phase 0, and a crossed pair of complementary bits.
    assert sum((t == 0)*(1-t == 0) for t in range(2)) == 0
    print("Subprobabilities: conditional masses", ", ".join(map(str, masses)))
    print("  pair mass", original, "weighted mass", final, "both occupied", before,
          "distinct rows", off_diag)
    print("  12 type/row levels: both marginals, Haar extensions and truncation checks passed")


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    twisted_derivatives()
    for F in (Field(2, [1, 1]), Field(3, [1, 0])):
        affine_tests(F)
        translated_rows(F)
    scalar_growth()
    detection()
    projections()
    reweighting()
    print("All finite tests passed. No inference to an asymptotic claim by enumeration.")


if __name__ == "__main__":
    main()
