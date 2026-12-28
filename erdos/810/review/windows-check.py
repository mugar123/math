"""Independent finite tests for the two window notes. No project imports or randomness."""

from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb


def parity(value):
    return value.bit_count() & 1


@cache
def rank3(rows, p):
    """Rank by minors of a three-by-three matrix."""
    (a, b, c), (d, e, f), (g, h, i) = rows
    if (a * (e*i-f*h) - b * (d*i-f*g) + c * (d*h-e*g)) % p:
        return 3
    if any((u[j]*v[k] - u[k]*v[j]) % p
           for u, v in combinations(rows, 2) for j, k in combinations(range(3), 2)):
        return 2
    return int(any(any(row) for row in rows))


@cache
def inspect(rows, p):
    square = tuple(tuple(rows[i][j]*rows[j][i] % p for j in range(3)) for i in range(3))
    rw, rb = rank3(rows, p), rank3(square, p)
    diagonal = sum(square[j][j] != 0 for j in range(3))
    above = sum(square[j][k] != 0 for j, k in combinations(range(3), 2))
    assert diagonal - 2*above <= rb <= rw*rw
    return rw, rb


def small_tables():
    # Colour 0 denotes an empty cell. Colour labels appear in order of first use.
    for flat in product(range(5), repeat=6):
        if any(z > 1+max((0,)+flat[:i]) for i, z in enumerate(flat)):
            continue
        columns = list(zip(flat[:3], flat[3:]))
        if any(not any(col) for col in columns):
            continue
        if any(len(set(line)-{0}) != sum(bool(v) for v in line)
               for line in columns + [flat[:3], flat[3:]]):
            continue
        if any(all(u+v) and len(set(u+v)) < 4 for u, v in combinations(columns, 2)):
            continue
        yield columns


def product_check():
    # Properness alone permits two colours on a biclique of area four.
    chess = ((1, 2), (2, 1))
    assert all(len(set(line)) == 2 for line in chess + tuple(zip(*chess)))
    assert len(set(chess[0]+chess[1])) == 2
    tables = list(small_tables())
    assert len(tables) == 80
    zero = (0, 0, 0)
    for p in (2, 3):
        checked = 0
        for flat in product(range(p), repeat=6):
            f = (flat[:3], flat[3:], zero)
            r = rank3(f, p)
            pairs = [[tuple(x*y % p for x, y in zip(u, v)) for v in f] for u in f]
            for cols in tables:
                # Four available colours, including unused ones. Index 2 gives the zero row.
                idx = [tuple(col.index(z) if z in col else 2 for col in cols)
                       for z in range(1, 5)]
                errors = [sum(f[i][j] != bool(col[i]) for i in range(2))
                          for j, col in enumerate(cols)]
                h = min(sum(map(bool, col)) for col in cols)
                for j, k in combinations(range(3), 2):
                    hits = sum(bool(f[a[j]][k] and f[a[k]][j]) for a in idx)
                    assert hits <= errors[j]+errors[k]
                assert all(sum(f[a[j]][j] != 0 for a in idx) >= h-errors[j]
                           for j in range(3))
                for t in (1, 2):
                    total = 0
                    for a in idx:
                        for b in (idx if t == 2 else [None]):
                            w = tuple(f[u] for u in a) if b is None else tuple(
                                pairs[u][v] for u, v in zip(a, b))
                            rw, rb = inspect(w, p)
                            assert rw <= comb(r+t-1, t)
                            total += rb
                            checked += 1
                    # (3) after clearing denominators, with n=2, C=2 and delta=h/2.
                    if 2*max(errors) <= h:
                        assert total*(2*h)**t >= 3*h**(2*t)-9*(16*max(errors))**t
        print(f"products F{p} tables={len(tables)} matrices_per_table={p**6} words={checked}")


def quotient_check():
    # A noisy set with additive dependencies in the top bits.
    # Integer weights encode an ordinary Hamming metric by coordinate repetition.
    xi, kappa = 1, 10**11
    e = 4*(32*5+16*6)*xi

    def norm(a):
        return (a & 7).bit_count() + 2_000_000*((a >> 3) & 1) + (kappa+1)*(a >> 4).bit_count()

    def sums(a, b):
        return {x ^ y for x in a for y in b}

    def pack(a, radius):
        net = []
        for x in sorted(a):
            if all(norm(x ^ y) > radius for y in net):
                net.append(x)
        return net

    X = {(i << 4) + (8 if i in (3, 12, 24) else 0) + (i*i % 11 & 7)
         for i in (0, 1, 2, 3, 4, 8, 12, 16, 24)}
    R = sums(X, X)
    twice = sums(R, R)
    fourth = sums(twice, twice)
    fifth = sums(fourth, R)
    Q = []
    for q in sorted(fourth):
        if all(norm(q ^ p ^ r) > e for p in Q for r in R):
            Q.append(q)
    cover = sums(Q, twice)
    assert all(any(norm(x ^ y) <= e for y in cover) for x in fourth)
    assert len(Q)*len(X) <= len(pack(fifth, e//2))
    S = twice.copy()
    for q in Q:
        S.update([x ^ q for x in S])
    near = pack((x for x in S if norm(x) <= kappa//4), 6*e)
    b = (len(near)-1).bit_length()+2
    tau = 100*b*e
    assert 100*b*tau < kappa
    # Branch over every maximal greedy span, including all choices at ties.
    spans = set()

    def grow(L):
        possible = [x for x in S if norm(x) <= 10*tau and
                    all(norm(x ^ y) > tau for y in L)]
        if not possible:
            spans.add(L)
        for x in possible:
            grow(L | frozenset(x ^ y for y in L))

    grow(frozenset({0}))
    full = sums(S, S)
    assert len(full) > len(S)
    choices = {v: [x for x in S if norm(x ^ v) <= e] for v in full}
    assert all(choices.values()) and max(map(len, choices.values())) > 1
    for L in spans:
        assert len(L) < 2**b and max(map(norm, L)) <= 10*b*tau
        for v in full:
            dist = min(norm(v ^ x) for x in L)
            assert dist > 5*tau or 10*dist <= 11*tau
            assert (dist <= 5*tau) == (v >> 4 == 0)
            assert all(x >> 4 == v >> 4 for x in choices[v])
    # The class operation must now agree with binary addition of the upper bits.
    assert {x >> 4 for x in S} == set(range(32))
    assert len({x >> 4 for x in X}) == len(X)
    print(f"cover X={len(X)} R={len(R)} Q={len(Q)} S={len(S)} "
          f"maximal_spans={len(spans)} classes=32 sum_inputs={len(full)}")


def linearity_check():
    # Every pair of Boolean functions on the binary cube of dimension three.
    # Use integer Walsh sums and weights 1 and 3 for the two output bits.
    domain = range(8)
    records = []
    for mask in range(256):
        f = [(mask >> i) & 1 for i in domain]
        fourier = [sum(1-2*(f[i] ^ parity(i & a)) for i in domain) for a in domain]
        best = fourier.index(max(fourier))
        bad = [f[i] ^ f[j] ^ f[i ^ j] for i, j in product(domain, repeat=2)]
        mismatch = [f[i] ^ parity(i & best) for i in domain]
        assert sum(c**3 for c in fourier) == 8*(64-2*sum(bad))
        assert 8*sum(mismatch) <= sum(bad)
        records.append((bad, mismatch))
    for (a, u), (b, v) in product(records, repeat=2):
        defect = max(x + 3*y for x, y in zip(a, b))
        assert max(x + 3*y for x, y in zip(u, v)) <= 3*defect
    print(f"linearity Boolean_functions=256 weighted_pairs={len(records)**2}")


def lifts(d):
    # Set g_i to the i-th standard basis vector. Choose each coordinate
    # functional by brute force, then backtrack over tuples of maps.
    V = range(1 << d)
    I = V[1:]
    pools = []
    for i in I:
        choices = [[v for v in V if not parity(v & i) and parity(v & k)]
                   if i != k else [0] for k in I]
        candidates = [tuple(sum(parity(x & v) << j for j, v in enumerate(w)) for x in V)
                      for w in product(*choices)]
        for x in I:
            if x != i:
                required = (1 << (x-1)) | (1 << ((x ^ i)-1))
                expected = {a for a in range(1 << len(I))
                            if not a & (1 << (i-1)) and a & required == required}
                counts = Counter(h[x] for h in candidates)
                assert set(counts) == expected and len(set(counts.values())) == 1
        pools.append(candidates)

    def extend(prefix):
        if len(prefix) == len(I):
            return dict(zip(I, prefix))
        for h in pools[len(prefix)]:
            if all(h[x] ^ a[x] ^ b[x] ^ c[x]
                   for a, b, c in combinations(prefix, 3) for x in I):
                result = extend(prefix + [h])
                if result:
                    return result
        return None

    return extend([])


def rectangle_count(table):
    # Direct count of equal ordered colour patterns, allowing repeated indices.
    patterns = Counter()
    for first, second in product(table, repeat=2):
        common = set(first) & set(second)
        for u, v in product(common, repeat=2):
            patterns[first[u], second[u], first[v], second[v]] += 1
    return sum(c*c for c in patterns.values())


def conditional_rank():
    # Independent erasures with probability 1/3 within an arbitrary support.
    # Modulo 5 also gives rational rank for binary matrices of order <= 3,
    # as a 3-by-3 binary determinant is bounded by 3 via its signed expansion.
    vectors = list(product(range(2), repeat=3))
    cases = 0
    for p, a, b, support in product((2, 3, 5), vectors, vectors, vectors):
        rank = rank3((a, b, (0, 0, 0)), p)
        t = sum(support)
        hits = 0
        for x in vectors:
            if all(u <= v for u, v in zip(x, support)) and rank3((a, b, x), p) == rank:
                hits += 2**sum(x)
        exponent = max(0, t-rank)
        assert hits*3**exponent <= (2**exponent)*(3**t)
        cases += 1
    print(f"conditional_rank p=2,3,5 supports_and_spans={cases} deletion=1/3")


def symmetry_check(d):
    m = 1 << d
    ell = m-1
    K, n = 1 << ell, m << ell
    H = lifts(d)
    assert H is not None
    shifts = {i: [a for a in range(K) if not a & (1 << (i-1))] for i in H}
    table = [{} for _ in range(n)]
    for i, h in H.items():
        for x, y in product(range(m), repeat=2):
            assert h[x] ^ h[y] == h[x ^ y]
            if y:
                assert bool(h[y] & (1 << (y-1))) == (y != i)
        for c in shifts[i]:
            for u in range(n):
                x, a = divmod(u, K)
                v = (x ^ i)*K + (a ^ h[x] ^ c)
                assert v != u and v not in table[u]
                table[u][v] = i, c
    masks = []
    for u, row in enumerate(table):
        assert len(row) == (m-1)*K//2
        assert all(table[v][u] == z for v, z in row.items())
        masks.append(sum(1 << v for v in row))
    for x in range(m):
        subset = masks[x*K:(x+1)*K]
        assert all(row ^ subset[0] == subset[a & -a] ^ subset[a ^ (a & -a)]
                   for a, row in enumerate(subset))
        pairs = Counter(a ^ b for a, b in product(subset, repeat=2))
        assert len(pairs) == K and set(pairs.values()) == {K}
    for u, v in combinations(range(n), 2):
        k = (u ^ v) // K
        assert bool(masks[u] & (1 << v)) == bool(k and not (u ^ v) & (1 << (k-1)))
        expected = 0 if k else K*(m-2*(u ^ v).bit_count())
        assert n - 2*(masks[u] ^ masks[v]).bit_count() == expected

    pair_xor = {(i, j): Counter(a ^ b for a in shifts[i] for b in shifts[j])
                for i, j in product(H, repeat=2)}
    total = distinct = 0
    for i, j, k in product(H, repeat=3):
        r = i ^ j ^ k
        if not r:
            continue
        offsets = Counter(H[i][x] ^ H[j][x ^ i] ^ H[k][x ^ i ^ j] ^ H[r][x ^ r]
                          for x in range(m))
        contribution = sum((K*size)**2 * sum(count*pair_xor[k, r][t ^ s]
                                              for t, count in pair_xor[i, j].items())
                           for s, size in offsets.items())
        if len({i, j, k, r}) == 4:
            assert len(offsets) == m
            distinct += 1
        kernel = sum((H[i][x] ^ H[j][x] ^ H[k][x] ^ H[r][x]) == 0 for x in range(m))
        expected = (K//2)**3 if i == j == k else K**3//16
        assert contribution == m*kernel*K*K*expected
        total += contribution
    assert total*m <= 4*n**5
    print(f"symmetry d={d} ell={ell} n={n} distinct_index_words={distinct} "
          f"octahedra={total} quadruples_per_fibre={K**3}")
    if d == 2:
        assert rectangle_count(table) == total
        reduced = [{v: z for v, z in row.items() if (min(u, v)+3*max(u, v)) % 7}
                   for u, row in enumerate(table)]
        loss = [len(t)-len(s) for t, s in zip(table, reduced)]
        for u, row in enumerate(table):
            for w, z in row.items():
                mates = [next(b for b, c in group.items() if c == z) for group in table]
                for graph, extra in ((table, 0), (reduced, loss[u]+loss[w])):
                    exceptions = sum((v in graph[u]) == (mates[v] in graph[w])
                                     for v in range(n))
                    assert exceptions <= 2*K + extra
        remaining = rectangle_count(reduced)
        assert remaining < total
        print(f"deletion n={n} erased_edges={sum(loss)//2} remaining_octahedra={remaining}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active")
    product_check()
    quotient_check()
    linearity_check()
    conditional_rank()
    symmetry_check(2)
    symmetry_check(3)
