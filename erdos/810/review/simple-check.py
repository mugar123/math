"""Independent, deterministic finite checks for simple-powers and simple-crossings.

Run with OPENBLAS_NUM_THREADS=1 python3 -B review/simple-check.py.
Standard library only. Integer arithmetic, including pairs of integers for
complex weights. No imports from the candidate or use of archived answers.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product


# GL(3,2) acts on nonzero binary triples. A group element is numbered by
# its three independent columns, interpreted as integers in {1,...,7}.
Q = range(1, 8)
actions = []
for a, b, c in permutations(Q, 3):
    if a ^ b != c:
        actions.append((0, a, b, a ^ b, c, a ^ c, b ^ c, a ^ b ^ c))
num = {p: i for i, p in enumerate(actions)}
G = range(len(actions))
one = num[tuple(range(8))]
assert len(num) == 168 and one == 0
M = [[num[tuple(p[x] for x in q)] for q in actions] for p in actions]
inv = [r.index(one) for r in M]


def dot(x, y):
    return (x & y).bit_count() & 1


def dual(g):
    a, b, c = (actions[inv[g]][k] for k in (1, 2, 4))
    return num[tuple(dot(a, i) + 2 * dot(b, i) + 4 * dot(c, i) for i in range(8))]


phi = [dual(g) for g in G]


def conjugate(g, h):
    return M[M[g][h]][inv[g]]


def comm(g, h):
    return M[inv[M[g][h]]][M[h][g]]


def closure(gens):
    reached = {one}
    todo = [one]
    while todo:
        i = todo.pop()
        for g in gens:
            j = M[i][g]
            if j not in reached:
                reached.add(j)
                todo.append(j)
    return reached


def group_checks():
    classes = {frozenset(conjugate(g, h) for g in G) for h in G}
    sizes = sorted(map(len, classes))
    possible = {1}
    for size in sizes[1:]:
        possible |= {n + size for n in possible}
    assert sorted(n for n in possible if len(G) % n == 0) == [1, len(G)]
    assert len({(p[1], p[2]) for p in actions}) == 42
    assert all(phi[phi[g]] == g for g in G)
    assert all(phi[M[g][h]] == M[phi[g]][phi[h]] for g, h in product(G, repeat=2))
    assert all(any(phi[h] != conjugate(g, h) for h in G) for g in G)
    assert len(closure({comm(g, h) for g, h in product(G, repeat=2)})) == len(G)
    print("GL(3,2) conjugacy sizes", sizes, "outer involution, degree 7")

    # Use a nonidentity base and old domains varying by row.
    domains = [{x for x in Q if (11 * x + 3 * g + x * g) % 17 < 8} for g in G]
    base = 41
    change = M[inv[base]]
    new = [{actions[inv[change[g]]][x] for x in domains[g]} for g in G]
    false_without_change = 0
    for g, h in product(G, repeat=2):
        r = M[inv[g]][h]
        t = M[M[inv[change[h]]][r]][change[g]]
        assert t == comm(change[g], change[h])
        expected = len({actions[h][x] for x in domains[g]} &
                       {actions[g][x] for x in domains[h]})
        assert sum(actions[t][x] in new[h] for x in new[g]) == expected
        false_without_change += sum(actions[t][x] in domains[h] for x in domains[g]) != expected
    assert false_without_change
    print("gauge pairs", len(G) ** 2, "wrong counts with unchanged domains", false_without_change)


def translate_checks():
    # A symmetric approximate group under Tao's definition need not contain 1.
    h = set(G) - {one}
    assert {M[x][y] for x in h for y in h} == set(G)
    assert {M[x][y] for x in (one, 1) for y in h} == set(G)
    # Pull back (a X p, b Y q) in the left translate (c,1) Graph(phi).
    a, b, p, q, c = 5, 37, 21, 100, 8
    r = M[phi[q]][inv[p]]
    left = M[M[M[inv[a]][c]][phi[b]]][r]
    original, transformed, naive = set(), set(), set()
    for x, y in product(G, repeat=2):
        if M[M[a][x]][p] == M[c][phi[M[M[b][y]][q]]]:
            original.add((x, y))
        if x == M[left][conjugate(inv[r], phi[y])]:
            transformed.add((x, y))
        if x == M[left][phi[y]]:
            naive.add((x, y))
    assert len(original) == len(G) and original == transformed and naive != original
    print("translated graph pairs", len(original), "lost without conjugation", len(original - naive))


def fourier_checks():
    # The tensor of the centered natural module with its dual twist has
    # a diagonal invariant vector v for H = {(phi(h),h)}. Its coefficient
    # at (g,h) is chi(z)/6 for z = g phi(h)^(-1). The integer law below
    # is bi-invariant by H, and weights of modulus one are 1, i, or -i.
    chi = [sum(p[x] == x for x in Q) - 1 for p in actions]
    assert sum(c * c for c in chi) == len(G) and sum(chi) == 0
    p = [1200 if g == one else 1 + abs(chi[g]) for g in G]
    total = sum(p)
    pts = list(product(Q, repeat=2))
    d = {(x, y): 7 * (x == y) - 1 for x, y in pts}
    eig = []
    for part in (0, 1):
        m = Counter()
        a = b = 0
        for g, h in product(G, repeat=2):
            z = M[g][inv[phi[h]]]
            c = chi[z]
            w = ((1, 0) if c > 0 else (0, 1) if c < 0 else (0, -1))[part]
            if not w:
                continue
            t = w * p[z]
            a += t
            b += t * c
            for x, y in pts:
                m[actions[g][x], actions[phi[h]][y], x, y] += t
        # The full operator has only the constant block and the v line.
        for (u, v), (x, y) in product(pts, repeat=2):
            assert 49 * 36 * m[u, v, x, y] == 36 * a + b * d[u, v] * d[x, y]
        eig.append(Fraction(b, 6 * len(G) * total))
    lam2 = sum(t * t for t in eig)
    assert all(eig) and 0 < lam2 < 1

    # q of an independent difference has the law of z^(-1)z', by centrality.
    nu = [sum(p[z] * p[M[z][q]] for z in G) for q in G]
    mass = total ** 2
    assert sum(nu) == mass
    alpha = lam2 / 2
    s0 = [z for z in G if abs(chi[z]) >= 6 * alpha]
    s1 = [z for z in G if abs(chi[z]) >= 3 * alpha ** 2]
    assert s0 == [one] and 1 < len(s1) < len(G)
    for z in G:
        lhs = sum(nu[q] * abs(chi[M[z][q]]) for q in G)
        assert lhs >= mass * lam2 * abs(chi[z])
    # Here S0 = B = H. Right translates Hh partition the group according
    # to phi(h_2)^(-1) h_1, with the same central law nu.
    overlap = sum(nu[q] for q in s1)
    assert 2 * overlap >= mass * alpha ** 2
    assert sum(t * t for t in nu) * len(s1) >= overlap ** 2
    assert max(nu) * mass >= sum(t * t for t in nu)
    print("weighted tensor dim 36, norm squared", lam2, "level indices", len(s0), len(s1),
          "largest translated mass", Fraction(max(nu), mass))


def mask_checks():
    # A short straight-line construction, evaluated on every input. An
    # iterated commutator removes all values except the one at identity.
    u = next(g for g in G if len(closure([g])) == 7)
    a = [u] * len(G)
    steps = 0
    for h in G[1:]:
        if not a[h]:
            continue
        c = next(g for g in G if comm(a[0], conjugate(g, inv[h])))
        a = [comm(a[x], conjugate(c, M[x][inv[h]])) for x in G]
        steps += 1
        assert a[0] and not any(a[1:h + 1])

    def encode(seed):
        # If z is 1 or seed, a product of conjugates of z sends it to
        # 1 or any prescribed group element. Store both truth values.
        words = {one: (one, one)}
        todo = [one]
        while todo:
            x = todo.pop()
            for g in G:
                y = M[x][conjugate(g, seed)]
                if y not in words:
                    words[y] = tuple(M[w][conjugate(g, z)] for w, z in
                                     zip(words[x], (one, seed)))
                    todo.append(y)
        assert len(words) == len(G) and all(words[g] == (one, g) for g in G)
        return words

    lookup = dict(zip((one, a[0]), encode(a[0])[u]))
    for g, x in product(G, repeat=2):
        assert lookup[a[M[x][inv[g]]]] == (u if g == x else one)
    unary = encode(u)
    v = next(g for g in G if comm(u, g))
    convert = dict(zip((one, u), unary[v]))
    and_map = dict(zip((one, comm(u, v)), encode(comm(u, v))[u]))
    adjust = dict(zip((one, u), unary[inv[M[u][u]]]))
    for x, y in product((one, u), repeat=2):
        both = and_map[comm(x, convert[y])]
        xor = M[M[x][y]][adjust[both]]
        assert both == (u if x and y else one)
        assert xor == (u if x != y else one)

    # Encode ten masks via the output table n -> n mod |G|.
    sizes = Counter(n % len(G) for n in range(1024))
    assert len(sizes) == len(G) and (len(G) * max(sizes.values())) ** 3 <= 2 * 1024 ** 3
    print("singleton words", len(G) ** 2, "commutator stages", steps,
          "mask order 7, ten-bit fibre histogram", sorted(Counter(sizes.values()).items()))


def subspace_checks():
    # All graphs of linear maps from 3 bits to 2 bits, each with every
    # nonempty subset. Count images and fibres by listing points.
    X = range(8)
    subsets = [[x for x in X if (z >> x) & 1] for z in range(1, 256)]
    radii = Counter()
    for d in subsets:
        distances = [min((x ^ a).bit_count() for a in d) for x in X]
        dd = {a ^ b for a, b in product(d, repeat=2)}
        radius = max(min((x ^ t).bit_count() for t in dd) for x in X)
        assert 8 * radius <= 2 * sum(distances)
        radii[radius] += 1
    count = 0
    for p, q in product(X, repeat=2):
        m = [dot(p, x) + 2 * dot(q, x) for x in X]
        v = [x + 8 * m[x] for x in X]
        for b in range(32):
            linear = {m[x & b] ^ (m[x] & (b >> 3)) for x in X}
            plus = Counter(x ^ (b & y) for x, y in product(v, repeat=2))
            assert len(plus) == len(linear) * 8 and len(set(plus.values())) == 1
            for d in subsets:
                image = {v[x] ^ (b & v[y]) for x in d for y in d}
                assert len(image) * 64 >= len(plus) * len(d) ** 2
                count += 1
    print("binary subspace fibre checks", count, "D+D covering radii", sorted(radii.items()))


def diagonal_checks():
    # 4 by 4 matrices represented by 16 bits, four bits per row.
    X = range(16)
    ranks = []
    for rows in product(X, repeat=4):
        span = {0}
        for v in rows:
            span.update([x ^ v for x in span])
        ranks.append(len(span).bit_length() - 1)
    masks = [[sum((15 * ((x >> j) & 1) ^ y) << (4 * j) for j in X[:4])
              for y in X] for x in X]
    characters = [sum(dot(a, x) << x for x in X) for a in X]
    nearest = {}
    hist = Counter()
    for t, rank in enumerate(ranks):
        if rank != 4:
            continue
        f = []
        delta = 0
        for x in X:
            errors = [ranks[t & mask] for mask in masks[x]]
            e = min(errors)
            fx = errors.index(e)
            delta = max(delta, e)
            f.append(fx)
            assert abs(fx.bit_count() - x.bit_count()) <= e
            assert all((fx ^ y).bit_count() <= e + errors[y] for y in X)
        fails = [(f[x] ^ f[y] ^ f[x ^ y]).bit_count() for x in X for y in X]
        assert max(fails) <= 3 * delta
        linear = []
        for j in range(4):
            bit = sum(((f[x] >> j) & 1) << x for x in X)
            if bit not in nearest:
                walsh = [16 - 2 * (bit ^ a).bit_count() for a in characters]
                mismatch = sum(((bit >> x) ^ (bit >> y) ^ (bit >> (x ^ y))) & 1
                               for x in X for y in X)
                assert sum(c ** 3 for c in walsh) == 16 * (256 - 2 * mismatch)
                assert 16 * ((16 - max(walsh)) // 2) <= mismatch
                nearest[bit] = walsh.index(max(walsh))
            linear.append(nearest[bit])
        l0 = [sum(dot(a, x) << i for i, a in enumerate(linear)) for x in X]
        h = [(l0[x] ^ f[x]).bit_count() for x in X]
        assert 16 * sum(h) <= sum(fails)
        assert max(h) <= 3 * delta + Fraction(sum(h), 8)
        error = max(abs(x.bit_count() - l0[x].bit_count()) for x in X)
        z = linear.count(0)
        many = sum(a.bit_count() >= 2 for a in linear)
        quarter = sum(l0[x].bit_count() * 3 ** (4 - x.bit_count()) for x in X)
        assert quarter == sum(128 - (128 >> a.bit_count()) for a in linear)
        assert z <= 2 * error and many <= 8 * error + 2 * z
        perm = [0] * 4
        used = set()
        for j, a in enumerate(linear):
            if a.bit_count() == 1 and a not in used:
                perm[j] = a
                used.add(a)
        missing = 4 - len(used)
        assert missing <= many + error
        unused = iter(sorted({1, 2, 4, 8} - used))
        perm = [x or next(unused) for x in perm]
        assert sorted(perm) == [1, 2, 4, 8]
        assert max((f[x] ^ sum(dot(a, x) << j for j, a in enumerate(perm))).bit_count()
                   for x in X) <= missing + max(h)
        hist[delta] += 1
    assert sum(hist.values()) == 20160 and hist[0] == 24
    print("GL(4,2) max rank errors", sorted(hist.items()), "Walsh truth tables", len(nearest))


def tables():
    x = next(g for g in G if len(closure([g])) == 7)
    z = next(g for g in G if g and M[g][g] == one and len(closure([g, x])) == len(G))
    # Types 0 and 4 have identical base behaviour. The first step can
    # lie in a conjugate of a cyclic group without lying in that group.
    r = [[one] * 5 for _ in range(5)]
    for (i, j), g in zip(combinations(range(1, 4), 2), (x, M[x][x], z)):
        r[i][j], r[j][i] = g, inv[g]
    return r


R = tables()
rows = [(0, 0), (1, 1), (2, 2), (3, 3), (1, 2)]
I = range(len(rows))


def step(i, j):
    return tuple(R[a][b] for a, b in zip(rows[i], rows[j]))


def pair_mul(p, q):
    return M[p[0]][q[0]], M[p[1]][q[1]]


def link_checks():
    types = range(5)
    anchors = [list(enumerate(p)) for p in permutations(types)]
    # Two disjoint stars and a matching on the remaining letters.
    for a, b in product(combinations(types, 2), repeat=2):
        for i, j in product(sorted(set(types) - set(a)), sorted(set(types) - set(b))):
            rest = sorted(set(types) - set(a) - {i})
            for p in permutations(sorted(set(types) - set(b) - {j})):
                anchors.append([(a[0], j), (a[1], j), (i, b[0]), (i, b[1]), *zip(rest, p)])
    assert len(anchors) == 1920
    pairs = list(product(types, repeat=2))
    hits = missing = checks = total = 0
    for altered, twist in product((False, True), repeat=2):
        r2 = [[phi[g] for g in line] for line in R]
        if altered:
            r2[1][2], r2[2][1] = r2[2][1], r2[1][2]

        def entry(i, j):
            g = r2[i[1]][j[1]]
            return R[i[0]][j[0]], phi[g] if twist else g

        # Test successive ratios directly, without solving for a right factor.
        allowed = {}
        for i, k in product(pairs, repeat=2):
            allowed[i, k] = set()
            for j in pairs:
                a, b = entry(i, j)
                c, d = entry(k, j)
                if M[a][inv[c]] == M[b][inv[d]]:
                    allowed[i, k].add(j)
        for path in anchors:
            total += 1
            support = set(pairs)
            for i, k in zip(path, path[1:]):
                support &= allowed[i, k]
            if (0, 0) not in support or not support.issuperset(path):
                continue
            hits += 1
            missing += (0, 0) not in path
            for i, j in product(support, repeat=2):
                a, b = entry(i, j)
                assert a == b
                checks += 1
    assert missing and hits > missing
    print("anchor covers", total, "consistent", hits, "without base pair", missing,
          "linked entries", checks)


def last_step_checks():
    # Enumerate subgroups by adjoining a generator in all possible ways.
    generated = {frozenset([one]): ()}
    todo = list(generated)
    while todo:
        h = todo.pop()
        for g in G:
            if g in h:
                continue
            gens = generated[h] + (g,)
            k = frozenset(closure(gens))
            if k not in generated:
                generated[k] = gens
                todo.append(k)
    cases = []
    for h in generated:
        if len(h) == len(G):
            continue
        index = [min(M[x][y] for y in h) for x in G]
        for j in (0, 1):
            cases.append(lambda p, j=j, index=index: index[p[j]])
    twists = {tuple(conjugate(g, h) for h in auto)
              for g in G for auto in (G, phi)}
    assert len(twists) == 336
    for auto in sorted(twists):
        cases.append(lambda p, auto=auto: M[p[0]][inv[auto[p[1]]]])
    ratios = [[pair_mul(step(h, j), step(j, h + 1)) for j in I] for h in range(3)]

    def products(lists):
        res = {(one, one)}
        for ss in lists:
            res = {pair_mul(p, q) for p in res for q in ss}
        return res

    checks = first_fails = 0
    for coset in cases:
        outside = [h for h, row in enumerate(ratios) if any(map(coset, row))]
        assert outside
        for h in sorted({outside[0], outside[-1]}):
            for p, q in product(products(ratios[:h]), products(ratios[h+1:])):
                middle = [pair_mul(p, x) for x in ratios[h]]
                full = [coset(pair_mul(x, q)) for x in middle]
                if h == outside[-1]:
                    assert full == list(map(coset, middle)) and len(set(full)) > 1
                    checks += 1
                elif len(set(full)) == 1:
                    first_fails += 1
    assert first_fails
    print("proper subgroups", len(generated) - 1, "graph twists", len(twists),
          "last-step checks", checks, "first-step failures", first_fails)


mass = (2, 3, 5, 7, 11)


def phase(i, j):
    return ((i - j) * (1 + i * j)) % 4


def rotate(x, y, z):
    return ((x, y), (-y, x), (-x, -y), (y, -x))[z % 4]


def operator_checks():
    # Real centered tensor inputs, Hermitian fourth-root edge weights.
    # Work with the unnormalised row masses. Integer pairs encode C.
    points = list(product(Q, repeat=2))
    ua = [(i + 1, (2 * i + 1) % 7 + 1) for i in I]
    va = [((3 * i + 1) % 7 + 1, (5 * i + 2) % 7 + 1) for i in I]

    def vectors(sites):
        return {(i, x, y): ((7 * (x == a) - 1) * (7 * (y == b) - 1), 0)
                for i, (a, b) in enumerate(sites) for x, y in points}

    def apply(v):
        out = {}
        for i in I:
            for x, y in points:
                re = im = 0
                for j in I:
                    a, b = step(j, i)
                    u, w = rotate(*v[j, actions[a][x], actions[b][y]], phase(i, j))
                    re += u * mass[j]
                    im += w * mass[j]
                out[i, x, y] = (re, im)
        return out

    def inner(u, v):
        re = im = 0
        for key, (x, y) in u.items():
            a, b = v[key]
            re += mass[key[0]] * (x * a + y * b)
            im += mass[key[0]] * (x * b - y * a)
        return re, im

    u, v = vectors(ua), vectors(va)
    u3, v3 = apply(apply(apply(u))), apply(apply(apply(v)))
    direct = inner(u, apply(apply(apply(v3))))
    assert direct == inner(u3, v3)
    cancels = groups = 0
    re = im = 0
    for anchors in product(I, repeat=4):
        grouped = defaultdict(lambda: [0, 0, 0])
        for free in product(I, repeat=3):
            g = (one, one)
            w, z = 1, 0
            for i, j, k in zip(anchors, free, anchors[1:]):
                g = pair_mul(g, pair_mul(step(i, j), step(j, k)))
                z += phase(i, j) + phase(j, k)
                w *= mass[j]
            x, y = rotate(w, 0, z)
            grouped[g][0] += x
            grouped[g][1] += y
            grouped[g][2] += w
        assert sum(t for _, _, t in grouped.values()) == sum(mass) ** 3
        for g, (x, y, t) in grouped.items():
            assert x * x + y * y <= t * t
            cancels += x * x + y * y < t * t
            groups += 1
            q = 49
            for i in anchors:
                q *= mass[i]
            for a, b, h in zip(ua[anchors[0]], va[anchors[-1]], g):
                q *= 7 * (a == actions[h][b]) - 1
            re += q * x
            im += q * y
    assert (re, im) == direct and re and im and cancels
    print("weighted K^6 row paths", len(I) ** 7, "groups", groups, "cancellations", cancels,
          "unnormalised entry", direct)


def orbit_checks():
    # The first two coordinates are linked by the outer automorphism.
    # Compare exact numerator sums before lifting and on G x G.
    full = set(product(Q, repeat=3))
    f = [{(x, y, z) for x, y, z in full if (5*x + i*y + x*z + y*z) % 13 < i + 3}
         for i in I]
    orbits = []
    remaining = set(full)
    while remaining:
        x, y, z = min(remaining)
        lift = [[(actions[g][x], actions[phi[g]][y], actions[h][z]) for h in G] for g in G]
        freq = Counter(w for line in lift for w in line)
        assert len(set(freq.values())) == 1 and set(freq) <= remaining
        remaining -= set(freq)
        orbits.append(len(freq))
        assert all(dot(u, v) == dot(x, y) for u, v, _ in freq)
        for i, j in product(I, repeat=2):
            a, b = step(i, j)
            expected = sum(w in f[i] and
                           (actions[a][w[0]], actions[phi[a]][w[1]], actions[b][w[2]]) in f[j]
                           for w in freq)
            # h_i uses the left regular representation at R(i,j)^(-1).
            lifted = sum(lift[g][h] in f[i] and lift[M[a][g]][M[b][h]] in f[j]
                         for g, h in product(G, repeat=2))
            assert expected * len(G)**2 == lifted * len(freq)
    assert sorted(orbits) == [147, 196]
    print("twisted orbit products", sorted(orbits), "lifted positions",
          len(orbits) * len(G)**2 * len(I)**2)


def partitions(n):
    if n == 1:
        yield (0,)
    else:
        for p in partitions(n - 1):
            for x in range(max(p) + 2):
                yield p + (x,)


def restriction_checks(dims):
    words = list(product(*(range(n) for n in dims)))
    full = (1 << len(words)) - 1
    unary = {}
    tests = []
    for i, size in enumerate(dims):
        unary[i] = {sum(1 << j for j, w in enumerate(words) if mask >> w[i] & 1)
                    for mask in range(1, (1 << size) - 1)}
        tests.extend((1 << i, x) for x in sorted(unary[i]))
        for k in range(i):
            # Partitions of the disjoint union of both alphabets realise
            # every equality test, even when the target set is very large.
            possible = {sum(1 << j for j, w in enumerate(words)
                            if p[w[i]] == p[size + w[k]]) for p in partitions(size + dims[k])}
            tests.extend(((1 << i) | (1 << k), x) for x in sorted(possible - {0, full}))
    lists = [(0, (), full)]
    for support, event in tests:
        lists += [(s | support, t + (event,), both & event)
                  for s, t, both in lists if not s & support]
    stats = {}

    def counts(a):
        if a not in stats:
            occ = Counter()
            for masks in unary.values():
                occ.update({a & x for x in masks} - {0, a})
            stats[a] = (len(occ), occ.total(), max(occ.values(), default=0), occ)
        return stats[a]

    if len(dims) == 3:
        support_sets = range(1, full + 1)
    else:
        # All graphs of Boolean functions of the first three bits.
        support_sets = [sum(1 << (2*i + ((z >> i) & 1)) for i in range(8)) for z in range(256)]
    popular = 0
    checked = Counter()
    for a in support_sets:
        f, incidences, mx, occ = counts(a)
        for mask, degree in occ.items():
            f2, i2, _, _ = counts(mask)
            assert f2 < f and i2 + degree <= incidences
            popular += 1
        for _, group, keep in lists[1:]:
            b = a & keep
            if not b or any(a & x == a for x in group):
                continue
            f2, i2, _, _ = counts(b)
            assert 2 * mx * (f - f2) >= len(group) and i2 <= incidences
            checked[len(group)] += 1
    print("row alphabets", dims, "supports", len(support_sets), "bit restrictions", popular,
          "test lists by length", sorted(checked.items()))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that all assertions are enabled.")
    group_checks()
    translate_checks()
    fourier_checks()
    mask_checks()
    subspace_checks()
    diagonal_checks()
    link_checks()
    last_step_checks()
    operator_checks()
    orbit_checks()
    restriction_checks((3, 2, 2))
    restriction_checks((2, 2, 2, 2))
