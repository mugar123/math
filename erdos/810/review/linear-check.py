"""Comprobaciones de arbitraje. Sólo biblioteca estándar, sin archivos de entrada."""

from collections import Counter, defaultdict
from functools import reduce
from itertools import combinations, product
from math import gcd
from operator import or_


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def maskof(points):
    return reduce(or_, (1 << i for i in points), 0)


class Field:
    """Representación por coeficientes en base p, empezando por el constante."""
    moduli = {4: (2, [1, 1]), 8: (2, [1, 1, 0]), 9: (3, [1, 0]),
              16: (2, [1, 1, 0, 0]), 25: (5, [2, 0]), 27: (3, [1, 2, 0]),
              64: (2, [1, 1, 0, 0, 0, 0]), 81: (3, [2, 1, 0, 0])}

    def __init__(self, q):
        p, mod = self.moduli.get(q, (q, [0]))
        m = self.m = len(mod)  # grado de la extensión
        self.p, self.q = p, q
        F = self.F = range(q)
        self.digits = digits = [[x // p**i % p for i in range(m)] for x in F]
        assert q == p**m

        def encode(a):
            return sum(c % p * p**j for j, c in enumerate(a))

        def multiply(a, b):
            c = [0] * (2*m-1)
            for i, x in enumerate(a):
                for j, y in enumerate(b):
                    c[i+j] += x*y
            while len(c) > m:
                v = c.pop()
                for j, z in enumerate(mod):
                    c[len(c)-m+j] -= v*z
            return encode(c)

        self.add = [[encode(x+y for x, y in zip(a, b)) for b in digits] for a in digits]
        self.sub = [[encode(x-y for x, y in zip(a, b)) for b in digits] for a in digits]
        self.mul = [[multiply(a, b) for b in digits] for a in digits]
        self.inv = [None] + [self.mul[a].index(1) for a in F if a]
        self.vec = tuple(product(F, repeat=2))

    def power(self, x, n):
        y = 1
        for _ in range(n):
            y = self.mul[y][x]
        return y

    def scale(self, a, v):
        return tuple(self.mul[a][x] for x in v)

    def norm(self, v):
        return self.scale(self.inv[next(x for x in v if x)], v)

    def area(self, x, y):
        return self.sub[self.mul[x[0]][y[1]]][self.mul[x[1]][y[0]]]

    def det(self, a):
        return self.area(a[:2], a[2:])

    def adj(self, a):
        x, y, z, t = a
        return t, self.sub[0][y], self.sub[0][z], x

    def inverse(self, a):
        return self.scale(self.inv[self.det(a)], self.adj(a))

    def dot(self, a, b):
        return reduce(lambda s, z: self.add[s][z],
                      (self.mul[x][y] for x, y in zip(a, b)), 0)

    def mat(self, a, b):
        u, v, w, t = a
        x, y, z, l = b
        m, s = self.mul, self.add
        return (s[m[u][x]][m[v][z]], s[m[u][y]][m[v][l]],
                s[m[w][x]][m[t][z]], s[m[w][y]][m[t][l]])

    def point(self, a, x):
        n = a[0] if x == self.q else self.add[self.mul[a[0]][x]][a[1]]
        d = a[2] if x == self.q else self.add[self.mul[a[2]][x]][a[3]]
        return self.mul[n][self.inv[d]] if d else self.q


I = (1, 0, 0, 1)


def projective(q, d):
    for k in range(d):
        for v in product(range(q), repeat=d-1-k):
            yield (0,)*k + (1,) + v


class Mobius(Field):
    """El producto de índices se obtiene por composición de permutaciones."""
    def __init__(self, q):
        super().__init__(q)
        self.M = M = [I] + [a for a in projective(q, 4) if a != I and self.det(a)]
        self.index = {a: i for i, a in enumerate(M)}
        self.G = G = range(len(M))
        squares = {self.mul[x][x] for x in self.F}
        self.S = S = frozenset(i for i in G if self.det(M[i]) in squares)
        assert len(M) == q**3-q == len(S)*gcd(2, q-1)
        self.perm = pi = [tuple(self.point(a, x) for x in range(q+1)) for a in M]
        idx = {p: i for i, p in enumerate(pi)}
        assert len(idx) == len(G)
        self.P = P = [[idx[tuple(g[k] for k in h)] for h in pi] for g in pi]
        self.J = [p.index(0) for p in P]
        self.T = []
        for g in G:
            ag = [self.mat(M[g], a) for a in M]
            assert all(self.index[self.norm(x)] == P[g][h] for h, x in enumerate(ag))
            c = frozenset(h for h in G if ag[h] == self.mat(M[h], M[g]))
            assert sum(P[g][h] == P[h][g] for h in G) in (len(c), 2*len(c))
            if g:
                assert len(c) in (q-1, q, q+1)
                assert all(self.T[h] == c for h in c if 0 < h < g)
            self.T.append(c)
        self.tori = sorted(set(self.T[1:]), key=sorted)
        self.borel = [frozenset(i for i in G if pi[i][x] == x) for x in range(q+1)]
        assert all(a & b in self.tori for a, b in combinations(self.borel, 2))
        assert not any(len(a & b) > 1 for a, b in combinations(self.tori, 2))

    def conj(self, g, a):
        return self.P[self.P[g][a]][self.J[g]]

    def conjset(self, g, A):
        return frozenset(self.conj(g, a) for a in A)

    def generate(self, A):
        done, todo = {0}, [0]
        while todo:
            x = todo.pop()
            for a in A:
                y = self.P[x][a]
                if y not in done:
                    done.add(y)
                    todo.append(y)
        return done


def rectangles(gp, test):
    """Conceptos formales, maximizando por inclusión ambos lados del rectángulo."""
    S, P = gp.S, gp.P
    universe = maskof(S)
    ngh = {g: maskof(h for h in S if test(P[g][h], P[h][g])) for g in S}
    assert ngh[0] == universe
    closed = {universe}
    for v in sorted(set(ngh.values())):
        closed |= {u & v for u in closed}
    counts = [0, 0, 0]
    for V in sorted(closed, key=int.bit_count, reverse=True):
        U = reduce(int.__and__, (ngh[h] for h in bits(V)))
        assert U in closed and reduce(int.__and__, (ngh[g] for g in bits(U))) == V
        n = min(U.bit_count(), V.bit_count())
        counts[0] += 1
        counts[1] = max(counts[1], n)
        if n > counts[2] and gp.generate(list(bits(U))) == S and gp.generate(list(bits(V))) == S:
            counts[2] = max(counts[2], n)
    return tuple(counts)


def ratios(gp):
    """Un cuarteto por (g1,w) con w racional y z infinito."""
    z, S, pi = gp.q, sorted(gp.S), gp.perm
    vec = [(a, 1) for a in gp.F] + [(1, 0)]
    hist = Counter()
    for g in S:
        if pi[g][z] == z:
            continue
        for w in gp.F:
            if pi[g][w] != w:
                continue
            quartet = [0, g]
            for h in S:
                if all(pi[h][z] != pi[u][z] and pi[h][w] != pi[u][w] for u in quartet):
                    quartet.append(h)
                    if len(quartet) == 4:
                        break
            assert len(quartet) == 4
            def pair(v):
                a, b, c, d = (vec[pi[u][v]] for u in quartet)
                return (gp.mul[gp.area(a, b)][gp.area(c, d)],
                        gp.mul[gp.area(a, c)][gp.area(b, d)])
            base = pair(z)
            assert all(base) and pair(w)[0] == 0 and pair(w)[1] != 0
            zeros = {v for v in range(z+1) if gp.area(base, pair(v)) == 0}
            actual = {pi[h][z] for h in S
                      if all(pi[u][pi[h][z]] == pi[h][pi[u][z]] for u in quartet)}
            assert z in actual and actual <= zeros and len(zeros) <= 4
            assert all(pair(x)[1] for x in actual)
            hist[len(zeros)] += 1
    print('  cuartetos por número de raíces', sorted(hist.items()))


def quadric(gp, g, cells):
    """Reconstruye una ecuación independiente y cuenta las líneas en cada sección."""
    A, sub, mul, add = gp.M[g], gp.sub, gp.mul, gp.add

    def traceform(v):
        return v[0] == v[3] and v[1] == v[2] == 0

    conjugates = [gp.mat(A, d) for d in cells]
    for L in projective(gp.q, 4):
        if not traceform(L):
            values = {gp.dot(L, C) for C in conjugates}
            if len(values) == 1:
                c = values.pop()
                break
    else:
        raise AssertionError('no hay segunda ecuación')

    def Q(v):
        w = gp.mat(gp.adj(v), gp.mat(A, v))
        return sub[gp.dot(L, w)][mul[c][gp.det(v)]]

    def plus(u, v):
        return tuple(add[x][y] for x, y in zip(u, v))

    basis = [tuple(int(i == k) for i in range(4)) for k in range(4)]
    assert any(Q(plus(u, v)) for u, v in combinations(basis, 2)) or any(map(Q, basis))
    count = Counter()
    for h in (h for domain in cells.values() for h in domain):
        H = gp.M[h]
        k = next(i for i, t in enumerate(H) if t)
        assert Q(H) == 0
        gradient = tuple(sub[Q(plus(e, H))][Q(e)] for e in basis)
        if not any(gradient):
            count['singular'] += 1
            continue
        lines = 0
        for direction in projective(gp.q, 3):
            y = direction[:k] + (0,) + direction[k:]
            if not gp.dot(gradient, y) and not Q(y):
                lines += 1
        assert lines <= 2 or lines == gp.q + 1
        count['plano' if lines > 2 else str(lines)] += 1
    return count


def subfield(gp):
    q, s, P, J, M, S, G = gp.q, gp.p, gp.P, gp.J, gp.M, gp.S, gp.G
    H = frozenset(i for i in G if max(M[i]) < s)
    assert len(H) == s**3 - s
    frob = [gp.index[tuple(gp.power(c, s) for c in m)] for m in M]
    z = [P[g][J[frob[g]]] for g in G]
    groups = {}
    for g in G:
        C = gp.conjset(g, H)
        assert groups.setdefault(z[g], C) == C
        assert {k for k in G if z[k] == z[g]} == {P[g][i] for i in H}
        assert all(z[P[a][g]] == P[P[a][z[g]]][J[frob[a]]] for a in G)
    assert len(set(groups.values())) == len(groups) == len(G)//len(H)
    for (a, A), (b, B) in combinations(groups.items(), 2):
        c = P[b][J[a]]
        assert c and all(P[c][x] == P[x][c] for x in A & B)
    actual = [gp.inverse(x) for x in M]
    done, stats = set(), Counter()
    maxd = maxclasses = doubled = tests = 0
    for g in sorted(S - H):
        cells = defaultdict(lambda: defaultdict(set))
        signs = defaultdict(set)
        trace = gp.add[M[g][0]][M[g][3]]
        for h in S:
            d = P[J[P[h][g]]][P[g][h]]
            if d not in H:
                continue
            D = gp.mat(gp.mat(actual[g], actual[h]), gp.mat(M[g], M[h]))
            tests += 1
            assert gp.det(D) == 1 and gp.norm(D) == M[d]
            C = gp.mat(M[g], D)
            assert gp.add[C[0]][C[3]] == trace
            lam = next(x for x in D if x)
            assert gp.mul[lam][lam] < s
            classes = min(gp.mul[lam][k] for k in range(1, s))
            cells[classes][D].add(h)
            signs[d].add(D)
        doubled += sum(len(v) == 2 for v in signs.values())
        assert len(cells) <= 2 and max(map(len, cells.values())) <= 2*s
        maxclasses = max(maxclasses, len(cells))
        maxd = max(maxd, sum(map(len, cells.values())))
        for group in cells.values():
            for domain in group.values():
                h = min(domain)
                assert domain == {P[x][h] for x in gp.T[g] & S}
            if g not in done:
                stats.update(quadric(gp, g, group))
        done.update(gp.conj(h, g) for h in H)
    assert done == S - H
    print(f'  subcampo s={s} conjugados={len(groups)} incidencias={tests} '
          f'máx. D={maxd} máx. clases={maxclasses} fibras con dos signos={doubled}')
    print('  secciones por órbitas', sorted(stats.items()))
    print('  rectángulos sobre G/H', rectangles(gp, lambda a, b: P[J[b]][a] in H))
    return list(groups.values())


def cosets(gp, family, right):
    """Produce (clase, subgrupo) sin repetir clases."""
    pairs = []
    for C in family:
        unseen = set(gp.G)
        while unseen:
            x = min(unseen)
            orbit = frozenset(gp.P[a][x] if right else gp.P[x][a] for a in C)
            unseen.difference_update(orbit)
            pairs.append((orbit, C))
    return pairs


def heaviest(laws, classes):
    return max(sum(dist.get(g, 0) for g in orbit)
               for dist in laws.values() for orbit, _ in classes)


def paths(gp, rows, weights, stages):
    """Propaga numeradores de subprobabilidades para cada par de extremos."""
    P, J, W = gp.P, gp.J, sum(weights)
    ids = range(len(rows))
    product_rows = list(product(ids, repeat=2))
    edge = {(a, b): P[J[rows[b]]][rows[a]] for a, b in product_rows}
    law = {ab: Counter() for ab in product_rows}
    assert gp.generate(rows) == gp.S
    dropped = [0, 0]
    for a, b in product_rows:
        c = P[rows[a]][J[rows[b]]]
        for x, h in enumerate(rows):
            z = P[edge[a, x]][edge[x, b]]
            assert z == gp.conj(J[h], c)
            if not c:
                dropped[0] += weights[a]*weights[b]*weights[x]
            elif 2*sum(w for g, w in zip(rows, weights) if P[g][J[h]] in gp.T[c]) >= W:
                dropped[1] += weights[a]*weights[b]*weights[x]
            else:
                law[a, b][z] += weights[x]
    denom = W
    mass = lambda: sum(weights[a]*weights[b]*sum(law[a, b].values())
                       for a, b in product_rows)
    assert sum(dropped) + mass() == W**3
    previous = [(cosets(gp, [{0}], False), max(max(m.values(), default=0) for m in law.values()), W)]
    print(f'  l=2 descartes (identidad, recta)={dropped}/{W**3} máx. átomo={previous[0][1]}/{W}')
    for ell, family, n, d in stages:
        right, left = (cosets(gp, family, side) for side in (True, False))
        assert {o for o, _ in right} == {o for o, _ in left}

        def labels(ab, side):
            data = defaultdict(list)
            dist = law[ab]
            for o, C in right if side else left:
                if d*sum(dist.get(g, 0) for g in o) >= n*denom:
                    for g in o & dist.keys():
                        data[g].append(gp.conjset(J[g] if side else g, C))
            return [(g, w, len(data[g]) > 1, data[g][0] if data[g] else None)
                    for g, w in dist.items()]

        X = {ab: labels(ab, True) for ab in product_rows}
        Y = {ab: labels(ab, False) for ab in product_rows}
        out = {ab: Counter() for ab in product_rows}
        hits = coll = 0
        for u, v in product_rows:
            b = edge[u, v]
            eq = {U: {V for V in family if gp.conjset(rows[u], V) == gp.conjset(rows[v], U)}
                  for U in family}
            assert all(eq[U] == {gp.conjset(J[b], U)} for U in family)
            for a, t in product_rows:
                tab = out[a, t]
                ww = weights[u]*weights[v]
                for x, wx, badx, U in X[a, u]:
                    xb = P[x][b]
                    for y, wy, bady, V in Y[v, t]:
                        w = ww * wx * wy
                        if badx or bady:
                            hits += weights[a]*weights[t]*w
                        elif U and V in eq[U]:
                            coll += weights[a]*weights[t]*w
                        else:
                            tab[P[xb][y]] += w
        before = mass()**2
        law, denom = out, denom**2 * W**2
        assert denom == W**(ell-1) and before == hits + coll + mass()
        high = heaviest(law, left)
        assert d*high <= 2*n*denom
        for classes, old, size in previous:
            assert heaviest(law, classes)*size <= old*denom
        previous.append((left, high, denom))
        print(f'  l={ell} t={n}/{d} descartes (solapes, igualdad)=({hits},{coll}) '
              f'retenido={mass()}/{W**(ell+1)} máx. clase={high}/{denom}')


def maximum_rows(perms, t):
    """Óptimo para dominios de tamaño t, admitiendo repeticiones de una fila."""
    size = len(perms[0])
    assert perms[0] == tuple(range(size))
    ds = list(map(maskof, combinations(range(size), t)))
    index = {x: i for i, x in enumerate(ds)}
    w = len(ds)
    # La acción sobre t-conjuntos permite formar toda la vecindad de (i,D).
    act = [[index[maskof(pi[x] for x in bits(d))] for d in ds] for pi in perms]
    inv = [[0]*w for _ in perms]
    for i, p in enumerate(act):
        for j, k in enumerate(p):
            inv[i][k] = j
    avoids = [maskof(k for k, y in enumerate(ds) if not x & y) for x in ds]
    cache = {}

    def neighbors(v):
        if v not in cache:
            i, a = divmod(v, w)
            cache[v] = sum(avoids[inv[i][p[a]]] << (j*w) for j, p in enumerate(act))
        return cache[v]

    best = []
    calls = 0

    def extend(chosen, options):
        nonlocal best, calls
        calls += 1
        if len(chosen) > len(best):
            best = chosen
        if len(chosen) + options.bit_count() <= len(best):
            return
        # Cada bloque extraído es independiente, da una cota por coloreo.
        order, rest, color = [], options, 0
        while rest:
            color += 1
            pool = rest
            while pool:
                v = (pool & -pool).bit_length()-1
                order.append((v, color))
                rest ^= 1 << v
                pool &= rest & ~neighbors(v)
        for v, bound in reversed(order):
            if len(chosen) + bound <= len(best):
                return
            options ^= 1 << v
            extend(chosen + [v], options & neighbors(v))

    # Trasladar a la izquierda fija la primera permutación. Conjugar
    # todas por la misma permutación permite fijar su dominio por órbitas.
    roots = [j for j in range(w) if min(p[j] for p in act) == j]
    for j in roots:
        extend([j], neighbors(j))
    chosen = [divmod(v, w) for v in best]
    for (i, a), (j, b) in combinations(chosen, 2):
        assert not {perms[i][x] for x in bits(ds[b])} & {perms[j][x] for x in bits(ds[a])}
    print(f'  n={size} t={t} vértices={len(perms)*w} raíces={len(roots)} '
          f'nodos={calls} óptimo={len(best)} testigo={chosen}')


def affine(q):
    f = Field(q)
    F, mul, add = f.F, f.mul, f.add
    params = [(a, b) for a, b in f.vec if a]
    perms = [tuple(add[mul[a][x]][b] for x in F) for a, b in params]
    zz = [(f.inv[a], mul[f.inv[a]][b]) for a, b in params]
    tri = []
    for t, b in params:
        di = (t, 0, 0, f.inv[t])
        ai = f.mat((1, b, 0, 1), di)
        u = f.inv[mul[t][t]]
        tri.append((di, ai, (u, mul[b][u])))
    failures = 0
    for i, j in product(range(len(params)), repeat=2):
        a, c = params[i][0], params[j][0]
        area = f.area(zz[i], zz[j])
        for x, y in f.vec:
            u, v = mul[f.inv[a]][x], mul[f.inv[c]][y]
            assert (perms[i][y] == perms[j][x]) == (v == add[u][area])
            failures += (perms[i][y] == perms[j][x]) != (v == f.sub[u][area])
        di, ai, zi = tri[i]
        dj, aj, zj = tri[j]
        lhs = f.mat(f.inverse(f.mat(ai, dj)), f.mat(aj, di))
        assert lhs == (1, f.area(zi, zj), 0, 1)
    print(f'Afines q={q} pares triangulares={len(params)**2} celdas={q*q*len(params)**2} '
          f'fallos al invertir signo={failures}')
    if q <= 9:
        maximum_rows(perms, q//2)


def frank(a, p):
    b = [v[:] for v in a]
    k = 0
    for j in range(len(b[0]) if b else 0):
        i = next((t for t in range(k, len(b)) if b[t][j] % p), None)
        if i is not None:
            b[i], b[k] = b[k], b[i]
            for t in range(k+1, len(b)):
                b[t] = [(x*b[k][j] - y*b[t][j]) % p for x, y in zip(b[t], b[k])]
            k += 1
    return k


def characters(q):
    """Pruebas exactas en las gráficas de Frobenius, con y sin el origen."""
    f = Field(q)
    F, p, m, add, sub, det = f.F, f.p, f.m, f.add, f.sub, f.area
    assert p in (2, 3)
    W = [(x, f.power(x, p)) for x in F]
    B = [W[p**i] for i in range(m)]
    areas = [[det(u, v) for v in W] for u in W]
    for row in areas[1:]:
        assert row.count(0) == p and len(set(row))*p == q
    ranks = defaultdict(list)
    r = q-1
    if q <= 27:
        E = [set()] + [{x for x in F if (x + a*a) % (p+1) <= 1} for a in range(1, q)]
        shifts = Counter(add[d][sub[x][y]]
                         for a, row in enumerate(areas) for b, d in enumerate(row)
                         for x in E[a] for y in E[b])
        direct = sum(add[x][d] in E[b] for a, row in enumerate(areas)
                     for b, d in enumerate(row) for x in E[a])
        assert shifts[0] == direct
        diff = Counter((sub[x][u], sub[y][v]) for x, y in W[1:] for u, v in W[1:])
        norm = sum(w*w for w in diff.values())
        residues = [0]*p
        for t in ((1, 0), (0, 1), (p, p+1)):
            for u, v in product(W, repeat=2):
                moved = [tuple(add[a][b] for a, b in zip(t, w)) for w in (u, v)]
                assert det(*moved) == add[det(u, v)][sub[det(t, v)][det(t, u)]]

    def abs2(values):
        # |sum ζ^e|² en Z, porque las raíces no triviales son -1 o el par cúbico.
        cnt = Counter(values)
        if p == 2:
            return (cnt[0]-cnt[1])**2
        return sum(cnt[i]**2-cnt[i]*cnt[(i+1) % 3] for i in range(3))

    for v in f.digits:
        ell = [sum(a*b for a, b in zip(v, u)) % p for u in f.digits]
        gram = [[ell[det(x, y)] for y in B] for x in B]
        rank = frank(gram, p)
        assert rank % 2 == 0
        ranks[rank].append(v)
        assert rank-2 <= frank([row[1:] for row in gram[1:]], p) <= rank
        # Cada salida de KK* depende sólo de una diferencia del subespacio W.
        lengths = [abs2(ell[u] for u in row) for row in areas]
        assert set(lengths) <= {0, q*q} and lengths.count(q*q)*p**rank == q
        if q <= 27:
            for x, w in shifts.items():
                residues[ell[x]] += w
            if any(v):
                spec = {d: abs2(ell[det(d, x)] for x in W[1:]) for d in f.vec}
                assert sum(spec.values()) == q*q*r
                fourth = sum(n*spec[x] for x, n in diff.items())
                actual = sum(abs2((ell[u]-ell[v]) % p for u, v in zip(a[1:], b[1:]))
                             for a, b in product(areas[1:], repeat=2))
                assert actual == fourth and fourth**2 <= norm*q*q*r**3
    for t in range((m+1)//2):
        assert frank([u for i, rows in ranks.items() if i <= t for u in rows], p) <= 1
    if q <= 27:
        assert all(residues[0]-v == q*direct for v in residues[1:])
        print(f'  q={q} cruces={direct} energía={norm}', end=' ')
    else:
        print(f'  q={q}', end=' ')
    print('rangos y frecuencias', sorted((i, len(v)) for i, v in ranks.items()))


def schur(gp):
    """Prueba con el subespacio de suma cero en la recta proyectiva."""
    q, S, P = gp.q, gp.S, gp.P
    fixed = gp.borel[-1] & S
    assert {gp.perm[g][-1] for g in S} == set(range(q+1))
    assert {gp.perm[g][0] for g in fixed} == set(range(q))
    # Coeficiente de un vector unitario centrado en infinito, multiplicado por q.
    f = {g: q if g in fixed else -1 for g in S}
    assert sum(x*x for x in f.values()) == q*len(S)
    for k in (q, q**3):
        mass = {g: k if g in fixed else 1 for g in S}
        total = sum(mass.values())
        # b = signo de f. En suma cero T tiene rango uno y valor singular
        # (k+1)/(k+q). En las constantes el valor propio es (k-q)/(k+q).
        for i in range(q+1):
            row = Counter()
            for g in S:
                row[gp.perm[g][i]] += k if g in fixed else -1
            for j in range(q+1):
                vi, vj = (q if i == q else -1), (q if j == q else -1)
                assert row[j]*q*(q+1)*(k+q) == total*((k+1)*vi*vj + q*(k-q))
        nu = {h: sum(mass[x]*mass[P[x][h]] for x in S) for h in S}
        assert sum(nu.values()) == total**2
        a, b = (k+1)**2, 2*(k+q)**2
        D = {g for g in S if abs(f[g])*b >= a*q}
        E = {g for g in S if abs(f[g])*2*b*b >= a*a*q}
        for g in S:
            val = sum(v*abs(f[P[g][h]]) for h, v in nu.items())
            assert b*val >= 2*a*abs(f[g])*total**2
            if g in D:
                assert 2*b*b*sum(v for h, v in nu.items() if P[g][h] in E) >= a*a*total**2
        assert 2*b*b*sum(P[gp.J[g]][h] in E for g, h in product(D, repeat=2)) >= a*a*len(D)**2
        print(f'  Schur k={k} |D|={len(D)} |D\u2032|={len(E)}')


def weighted(gp):
    """Potencia quinta en enteros de Gauss, con acción lineal no proyectiva."""
    q = gp.q
    assert q == 5
    R = [I, gp.scale(q-1, I), (1, 1, 0, 1), (1, 0, 1, 1), (0, 1, q-1, 0)]
    weights = [1, 2, 1, 1, 2]
    ids = range(len(R))
    edges = {(a, b): gp.mat(gp.inverse(R[b]), R[a]) for a, b in product(ids, repeat=2)}
    # La fase entera e representa i^e.
    phase = {(a, b): ((a-b)*(a+b+1)//2 + 2*a*b) % 4 for a, b in edges}
    assert all((phase[a, b] + phase[b, a]) % 4 == 0 for a, b in edges)
    units = [(1, 0), (0, 1), (-1, 0), (0, -1)]

    def act(g, x):
        a = gp.inverse(g)
        return gp.dot(a[:2], x), gp.dot(a[2:], x)

    original = {(a, x): (a+2*x[0]-x[1], a*x[0]+x[1]) for a in ids for x in gp.vec}
    value = original
    for _ in range(5):
        nxt = {}
        for a, x in original:
            c = d = 0
            for b in ids:
                u, v = units[phase[a, b]]
                f, h = value[b, act(edges[a, b], x)]
                c += weights[b]*(u*f-v*h)
                d += weights[b]*(u*h+v*f)
            nxt[a, x] = c, d
        value = nxt
    sums, naives = Counter(), Counter()
    for path in product(ids, repeat=6):
        actual = wrong = I
        w, e = 1, 0
        for a, b in zip(path, path[1:]):
            actual = gp.mat(actual, edges[a, b])
            wrong = gp.mat(edges[a, b], wrong)
            e += phase[a, b]
            w *= weights[b]
        u, v = units[e % 4]
        for c, g in ((sums, actual), (naives, wrong)):
            c[path[0], path[-1], g, 0] += w*u
            c[path[0], path[-1], g, 1] += w*v

    def apply(kernel, project=False):
        tab = defaultdict(lambda: [0, 0])
        for (a, b, g, t), w in kernel.items():
            if not w:
                continue
            if project:
                g = min(g, gp.scale(q-1, g))
            for x in gp.vec:
                u, v = original[b, act(g, x)]
                tab[a, x][0] += w*(-v if t else u)
                tab[a, x][1] += w*(u if t else v)
        return sum(tuple(tab[k]) != z for k, z in value.items())

    bad, proj = apply(naives), apply(sums, True)
    assert apply(sums) == 0 and bad > 0 and proj > 0
    print(f'  K^5 caminos={len(R)**6} entradas={len(value)} fallos orden inverso={bad} '
          f'fallos al identificar signos={proj}')


def main():
    if not __debug__:
        raise RuntimeError('Ejecutar sin -O')
    print('Afines y máximos por permutación y dominio')
    for q in (3, 4, 5, 7, 8, 9):
        affine(q)
    print('Caracteres aditivos sobre gráficos de Frobenius')
    for q in (4, 8, 9, 16, 27, 64, 81):
        characters(q)
    print('Clase proyectiva, rectángulos y productos')
    for q in (4, 5, 7, 8, 9):
        gp = Mobius(q)
        print(f'q={q} |S|={len(gp.S)} toros o unipotentes={len(gp.tori)}')
        if q <= 7:
            maximum_rows([gp.perm[i] for i in sorted(gp.S)], (q+1)//2)
        print('  rectángulos sobre la recta',
              rectangles(gp, lambda a, b: gp.perm[a][-1] == gp.perm[b][-1]))
        ratios(gp)
        schur(gp)
        if gp.m > 1:
            conjugates = subfield(gp)
        if q == 4:
            paths(gp, [0, 1, 2, 4, 8, 17], [2, 1, 1, 1, 1, 1],
                  [(5, gp.tori, 4, 9), (11, gp.borel, 1, 11), (23, conjugates, 1, 180)])
        if q == 5:
            weighted(gp)
    print('Comprobaciones finitas superadas.')


if __name__ == '__main__':
    main()
