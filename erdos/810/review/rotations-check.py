"""Independent finite tests for rotation-box and affine-reflections. Python 3."""
from collections import Counter
from fractions import Fraction
from itertools import product


class Field:
    """Find a primitive companion matrix, then multiply by adding exponents."""
    def __init__(self, p, f):
        self.p, self.k, self.q = p, p**f, p**(2*f)
        k, q = self.k, self.q
        self.K = K = range(q)
        self.add = A = [[sum((x//s+y//s) % p*s for s in
                            [p**i for i in range(2*f)]) for y in K] for x in K]
        self.neg = [row.index(0) for row in A]
        self.diff = [[row[y] for y in self.neg] for row in A]
        for c in range(1, q):
            powers, x = [], 1
            while x and x not in powers:
                powers.append(x)
                h, x = divmod(x*p, q)
                for _ in range(h):
                    x = A[x][c]
            if len(powers) == q-1 and x == 1:
                break
        assert len(powers) == q-1 and x == 1
        self.log = log = {x: j for j, x in enumerate(powers)}
        self.mul = M = [[powers[(log[x]+log[y]) % (q-1)] if x*y else 0
                         for y in K] for x in K]
        self.H = powers[::k-1]
        self.bar = [0]+[powers[k*log[x] % (q-1)] for x in range(1, q)]
        assert all(M[a][self.bar[a]] == 1 for a in self.H)
        # Absolute trace for prime-field bilinear test forms.
        self.tr = [0]
        for x in range(1, q):
            t = 0
            for i in range(2*f):
                t = A[t][powers[log[x]*p**i % (q-1)]]
            assert t < p
            self.tr.append(t)


def box_tests(F):
    """Exhaust signs modulo separate row and column signs on F4 x F4."""
    K, A, M = F.K, F.add, F.mul
    G = [[A[M[a][x]][t] for x in K] for a in F.H for t in K]
    rect = list(product(K, repeat=4))

    def rectangle(B, x, u, y, v):
        return B[x][y]*B[x][v]*B[u][y]*B[u][v]

    def fourth(B):
        return sum(sum(x*y for x, y in zip(r, t))**2 for r in B for t in B)

    strict = 0
    for signs in product((-1, 1), repeat=9):
        B = [[signs[3*x+y-4] if x*y else 1 for y in K] for x in K]
        direct = [fourth([[B[x][y]*B[g[x]][g[y]] for y in K] for x in K])
                  for g in G]
        projected = sum(sum(rectangle(B, g[x], g[u], g[y], g[v])
                            for g in G)**2 for x, u, y, v in rect)
        assert projected == len(G)*sum(direct)
        assert sum(direct) <= 3*sum(direct[:4])
        strict += sum(direct) < 3*sum(direct[:4])
    # For rank two the upper bound in (3) is 1/2.
    for a, b in product(K, repeat=2):
        L = [0, a, b, a ^ b]
        dot = [[(L[x] & y).bit_count() % 2 for y in K] for x in K]
        scale = 1 if dot[1][2] == dot[2][1] else 2
        for signs in product((-1, 1), repeat=4):
            B = [[signs[x ^ y]*(-1)**dot[x][y] for y in K] for x in K]
            assert scale*fourth(B) <= 4**4
    print(f'F4 box: signs=512 strict rotation losses={strict} twisted tests=256')

    # A nontrivial H character with arbitrary unit value 1 at zero.
    # Norm squared in Z[omega] of a+b*omega+c*omega^2.
    def abs2(t):
        a, b, c = (t.count(j) for j in range(3))
        return a*a+b*b+c*c-a*b-b*c-a*c
    h = [F.log.get(z, 0) for z in K]
    total = 0
    for mu in F.H:
        b = [h[z]-h[M[mu][z]] for z in K]
        total += sum(abs2([(b[z ^ d]-b[z]) % 3 for z in K]) for d in K)
    value = Fraction(total, 3*4**3)
    assert value == Fraction(17, 32)
    print(f'F4 nontrivial eigenphase: finite eta_G^8={value} (constant phase=1)')


def difference_tests(F):
    """Direct difference autocorrelations versus fourth Fourier moments."""
    K = F.K
    chars = [[(-1)**((j & x).bit_count() % 2) for x in K] for j in K]
    free = [x for x in K if x.bit_count() > 1]
    count = 0
    for signs in product((-1, 1), repeat=len(free)):
        a = [1]*16
        for x, s in zip(free, signs):
            a[x] = s
        for m in F.H:
            b = [a[z]*a[F.mul[m][z]] for z in K]
            corr = sum(sum(b[z]*b[z ^ d] for z in K)**2 for d in K)
            fft = [sum(b[z]*c[z] for z in K) for c in chars]
            assert 16*corr == sum(x**4 for x in fft)
            assert sum(x*x for x in fft) == 16**2
            count += 1
    print(f'F16 differences: {count} sign/rotation tests modulo affine signs')


def span_test(F, step):
    """Test the large-k proviso in the extension from H0 to H."""
    H0, K, M = F.H[::step], F.K, F.mul
    span = {0}
    for a in H0:
        span = {F.add[x][M[t][a]] for t in range(F.p) for x in span}
    # Average alternating basis elements. Check invariance on basis pairs.
    base = [F.p**j for j in range(20) if F.p**j < F.q]
    failures = 0
    for i, j in product(base, repeat=2):
        if i >= j:
            continue

        def form(x, y):
            return sum(M[a][x]//i*(M[a][y]//j) - M[a][x]//j*(M[a][y]//i)
                       for a in H0) % F.p

        def fixed(a):
            return all(form(M[a][x], M[a][y]) == form(x, y)
                       for x, y in product(base, repeat=2))
        assert all(fixed(a) for a in H0)
        failures += not fixed(F.H[1])
    assert (failures == 0) == (len(span) == len(K))
    print(f'k={F.k} subgroup order={len(H0)} span={len(span)}'
          f' H0-averaged alternating generators failing H={failures}')


def graph_test(F):
    """All subspaces of V + V* with V=F4, using the trace pairing."""
    subspaces = {frozenset([0])}
    for v in range(1, 16):
        subspaces |= {U | {u ^ v for u in U} for U in subspaces}
    assert len(subspaces) == 67

    def rotate(U, a):
        return frozenset(F.mul[a][u % 4] + 4*F.mul[F.bar[a]][u//4] for u in U)

    def dist(U, W):
        return len(U).bit_length()+len(W).bit_length()-2*len(U & W).bit_length()

    nongraphs = 0
    for a,b in product(F.K, repeat=2):
        graph = frozenset(x+4*y for x,y in enumerate([0,a,b,a ^ b]))
        orbit = [rotate(graph, h) for h in F.H]
        score = {U: sum(dist(U, W) for W in orbit) for U in subspaces}
        best = min(score.values())
        largest = frozenset().union(*(U for U in subspaces if score[U] == best))
        assert largest in subspaces and score[largest] == best
        assert rotate(largest, F.H[1]) == largest
        assert len(F.H)*dist(graph, largest) <= score[graph]+best
        nongraphs += len(largest) != 4 or len({u % 4 for u in largest}) != 4
    print(f'F4 graph minimization: 67 subspaces x 16 maps, largest nongraphs={nongraphs}')


def column_test(F):
    """Reconstruct columns by starting with w, computing h=a*v*w last."""
    K, k, q, A, M, bar = F.K, F.k, F.q, F.add, F.mul, F.bar
    norm = [M[x][bar[x]] for x in K]
    circles = {t: {x for x in K if norm[x] == t} for t in set(norm) if t}
    assert len(circles) == k-1
    for C in circles.values():
        counts = Counter(A[x][y] for x,y in product(C, repeat=2))
        assert counts[0] == k+1 and max(counts[t] for t in K if t) <= 2
    lines = {}
    for a in F.H:
        C = {A[x][M[a][bar[x]]] for x in K}
        lines[a] = {z for z in K if all(F.tr[M[z][c]] == 0 for c in C)}
        assert len(C) == len(lines[a]) == k
    dense = sparse = 0
    for v in range(1, q):
        col = [set() for _ in K]
        for w in range(1, q):
            for a,L in lines.items():
                if F.diff[v][w] in L:
                    col[M[a][M[v][w]]].add(w)
        assert col[norm[v]] == circles[norm[v]]
        dense += 1
        for t in range(1, q):
            if t != norm[v]:
                assert len(col[t]) <= 1
                sparse += 1
    print(f'k={k} columns: sparse={sparse} circle={dense}')


def residual_test(F):
    """Both unused coordinates, with W=K. All correlations are rational."""
    K, q, A, M = F.K, F.q, F.add, F.mul
    V = list(product(K, repeat=3))
    h = {(0, 0, 0): 0}
    for x, u, v in V:
        if (x, u, v) not in h:
            s = (-1)**((x+3*u+7*v+x*v) % 5)
            for i, a in enumerate(F.H):
                h[M[a][x], M[F.bar[a]][u], M[a][v]] = s*(-1)**(i*(F.p == 3))

    def shift(z, j, a):
        return z[:j]+(A[z[j]][a],)+z[j+1:]

    denom, moments = 1, []
    for j in (2, 1):
        avg = {z: sum(h[shift(z, j, a)] for a in K) for z in V}
        b = {z: q*h[z]-avg[z] for z in V}
        denom *= q
        corr = [sum(b[z]*b[shift(z, j, a)] for z in V) for a in K]
        assert sum(corr) == 0 and corr[0] > 0
        assert all(corr[M[a][z]] == corr[z] for z in K for a in F.H)
        moment = Fraction(sum(x*x for x in corr), q*(len(V)*denom**2)**2)
        assert moment*(F.k+1) <= 1
        moments.append(str(moment))
        h = avg
    assert len({(x, h[x,u,v]) for x,u,v in V}) == q
    print(f'k={F.k} W=K residual second moments={",".join(moments)}')


def models(F, extra):
    """Make row permutations directly. Use their inverse tables for swaps."""
    K, A, M, N, bar = F.K, F.add, F.mul, F.neg, F.bar
    W = K if extra else [0]
    points = list(product(K, W))
    n = len(points)
    maps, inverses = {}, {}
    for a, c, d in product(F.H, K, W):
        if c != M[a][bar[c]]:
            continue
        perm = [A[c][N[M[a][bar[x]]]]*len(W)+A[M[a][u]][d] for x,u in points]
        assert len(set(perm)) == n
        assert sum(points[y][0] == points[x][0] for x,y in enumerate(perm)) == n//F.k
        maps[a,c,d] = perm
        inv = [None]*n
        for x, y in enumerate(perm):
            inv[y] = x
        inverses[a,c,d] = inv
    assert len(maps)*F.k == n*(F.k+1)
    return points, maps, inverses


def two_steps(F, extra, points, maps, inv):
    A, M, bar = F.add, F.mul, F.bar
    n, m = len(points), len(maps)
    hist = Counter()
    for i, j in product(maps, repeat=2):
        mu = M[i[0]][bar[j[0]]]
        # Compose row and column permutations separately.
        P = [inv[i][v] for v in maps[j]]
        Q = [maps[i][v] for v in inv[j]]
        t, d = points[P[0]]
        t2, e = points[Q[0]]
        assert t == t2
        for x, (X, u) in enumerate(points):
            lead = A[t][M[mu][X]]
            assert points[P[x]] == (lead, A[d][M[bar[mu]][u]])
            assert points[Q[x]] == (lead, A[e][M[mu][u]])
        hist[mu,t,d,e] += 1
    size = F.q**(3 if extra else 1)
    assert sum(1 for h in hist if h[0] != 1) == F.k*size
    assert all(v == F.k+1 for h,v in hist.items() if h[0] != 1)
    l1 = Fraction(sum(abs(v-F.k-1) for v in hist.values())
                  + ((F.k+1)*size-len(hist))*(F.k+1), m*m)
    assert l1 <= Fraction(2, F.k+1)
    return l1


def return_test(F, extra):
    """Check both crossed phases in exact units of 1/(p |H|) of a turn."""
    pts, maps, inv = models(F, extra)
    n = len(pts)
    l1 = two_steps(F, extra, pts, maps, inv)
    p, k, A, M, N, bar = F.p, F.k, F.add, F.mul, F.neg, F.bar
    r, mod = k+1, p*(k+1)

    def form(xu, yv):
        x, u = xu
        y, v = yv
        # All four blocks are invariant under (mu,mu^-1) and (mu,mu).
        return r*((F.tr[M[x][bar[y]]] + F.tr[M[u][y]]
                   + F.tr[M[p][M[x][bar[v]]]] + F.tr[M[u][v]]) % p)

    def h(z):
        if not z:
            return 0
        j, i = divmod(F.log[z], k-1)
        return (i*i+3*i+p*j+1) % mod

    def dist(a, b):
        return min(abs(a-b), mod-abs(a-b))

    D = [[form(x, y) for y in pts] for x in pts]
    phi = [[(D[x][y]+h(F.diff[X][Y])) % mod for y,(Y,_) in enumerate(pts)]
           for x,(X,_) in enumerate(pts)]
    S = maps[1, 0, 0]

    def swap(table):
        return [[table[y][x] for y in S] for x in S]

    partner = swap(phi)
    assert swap(partner) == phi
    D2 = swap(D)
    good = coarse = drop_partner = drop_linear = 0
    width = max(2, mod//5)
    X = [x for x, u in pts]
    for (a, c, d), P in maps.items():
        t, b = inv[a,c,d][0], P[0]
        rot = p*F.H.index(a)
        # On B=(x,P[u]), M_z(P[u]) = D(u,b)-D(t,b).
        left = [D[t][y]+rot for y in P]
        right = [row[b]-D[t][b] for row in D]
        left2 = [D2[t][y]-rot for y in P]
        right2 = [row[b]-D2[t][b] for row in D2]
        diag = [(phi[x][y], partner[x][y]) for x,y in enumerate(P)]
        lost = 0
        for x,y in enumerate(P):
            f, g = diag[x]
            for u,v in enumerate(P):
                if X[x] == X[v]:
                    lost += 1
                    continue
                assert X[u] != X[y]
                assert (phi[u][y]-partner[x][v]-left[x]-right[u]) % mod == 0
                assert (partner[u][y]-phi[x][v]-left2[x]-right2[u]) % mod == 0
                if x == u or X[x] == X[y] or X[u] == X[v]:
                    continue
                a1, a2 = diag[u]
                if f//width != a1//width or g//width != a2//width:
                    continue
                s1, s2 = dist(phi[u][y], f), dist(phi[x][v], a1)
                L = max(s1, dist(partner[u][y], g))
                R = max(s2, dist(partner[x][v], a2))
                if (right[x]-right[u]) % mod or (right2[x]-right2[u]) % mod:
                    drop_linear += (f, g) == (a1, a2) and L != R
                    continue
                assert (phi[u][y]-f-partner[x][v]+g) % mod == 0
                assert (partner[u][y]-g-phi[x][v]+f) % mod == 0
                assert abs(L-R) <= max(dist(f, a1), dist(g, a2)) < width
                good += 1
                coarse += L != R
                drop_partner += (f, g) == (a1, a2) and s1 != s2
        assert lost*F.q == n*n
    print(f'k={k} W={"K" if extra else "0"} n={n} maps={len(maps)}'
          f' two-step L1={l1} matched ordered pairs={good} unequal distances={coarse}'
          f' exact-type failures without companion={drop_partner} without M={drop_linear}')
    return coarse, drop_partner, drop_linear


def exhaustive_selection(F):
    """Each off-diagonal cell of the F4 board has exactly one possible map."""
    pts, maps, _ = models(F, False)
    options = [[] for _ in range(16)]
    for j, P in enumerate(maps.values()):
        for x, y in enumerate(P):
            options[4*x+y].append(j)
    assert all(len(L) == (3 if i % 5 == 0 else 1) for i,L in enumerate(options))
    # For each of the 36 ordinary rectangles, a monochromatic diagonal
    # requires all four marks and a match of their two endpoint colours.
    rectangles = []
    for x,u,y,v in product(range(4), repeat=4):
        if x < u and y < v:
            a,b,c,d = 4*x+y,4*x+v,4*u+y,4*u+v
            mask = sum(1 << j for j in (a,b,c,d))
            rectangles.append((mask, a,d,b,c))
    full = [[(a,d,b,c) for m,a,d,b,c in rectangles if i & m == m]
            for i in range(65536)]
    minima = [1000]*17
    total = 0
    for i in range(65536):
        cols = [L[0] for L in options]
        var = [j for j in range(0, 16, 5) if i >> j & 1]
        for choice in product(*(options[j] for j in var)):
            for j, z in zip(var, choice):
                cols[j] = z
            count = 2*sum((cols[a] == cols[d]) + (cols[b] == cols[c])
                          for a,d,b,c in full[i])
            size = i.bit_count()
            minima[size] = min(minima[size], count)
            total += 1
    assert total == 2**12 * 4**4
    print(f'F4 disjoint marked assignments={total} minimum ordered pairs by size 0..16={minima}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    box_tests(Field(2, 1))
    difference_tests(Field(2, 2))
    graph_test(Field(2, 1))
    span_test(Field(2, 3), 3)
    span_test(Field(3, 2), 2)
    for p, f in ((2, 1), (3, 1), (2, 2), (5, 1), (7, 1), (2, 3), (3, 2), (11, 1)):
        column_test(Field(p, f))
    for p, f in ((2, 1), (3, 1), (2, 2)):
        residual_test(Field(p, f))
    cases = ((2, 1, True), (3, 1, True), (2, 2, False),
             (2, 3, False), (3, 2, False))
    counts = [return_test(Field(p, f), extra) for p, f, extra in cases]
    assert all(sum(column) > 0 for column in zip(*counts))
    exhaustive_selection(Field(2, 1))
