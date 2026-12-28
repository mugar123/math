"""Independent finite tests for the two energy notes. Run with python3 -B."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, isqrt, prod


def subsets(seq):
    for k in range(1, len(seq) + 1):
        yield from combinations(seq, k)


def plus(x, y, p):
    return tuple((a + b) % p for a, b in zip(x, y))


def negative(x, p):
    return tuple(-a % p for a in x)


def eliminate(rows, p):
    """Return original pivot vectors and the linear map reducing modulo them."""
    pivots, chosen = [], []

    def reduce(x):
        for j, v in pivots:
            if x[j]:
                x = tuple((a - x[j] * b) % p for a, b in zip(x, v))
        return x

    for row in rows:
        r = reduce(row)
        if any(r):
            j = next(i for i, t in enumerate(r) if t)
            scale = pow(r[j], -1, p)
            pivots.append((j, tuple(scale * t % p for t in r)))
            chosen.append(row)
    return chosen, reduce


def norm_sq(counts):
    return sum(t * t for t in counts.values())


def entropy_den(counts):
    return prod(t ** t for t in counts.values())


def relations(S, p):
    pairs = defaultdict(list)
    for x, y in product(S, repeat=2):
        pairs[plus(x, y, p)].append((x, y))
    return [(i, a, b, c) for block in pairs.values()
            for (i, c), (a, b) in product(block, repeat=2)]


def separated(R, q, p):
    return [(i, a, b, c) for i, a, b, c in R
            if q[i] != q[a] and q[i] != q[b] and q[i] != negative(q[c], p)]


def codegree(R):
    return max((max(Counter((r[u], r[v]) for r in R).values(), default=0)
                for u, v in combinations(range(4), 2)))


def split_test(X, p):
    """Exhaust all subfamilies, affine dimensions, and frequency thresholds."""
    D = {(): Fraction(1)}
    checks = strict = opposite = 0
    for S in subsets(X):
        m = len(S)
        rank = len(eliminate(((1,) + x for x in S), p)[0])
        D[S] = max(Fraction(m, rank ** 2),
                   max(D[S[:j] + S[j+1:]] for j in range(m)))
        Q = relations(S, p)
        R = [r for r in Q if len(set(r)) == 4]
        assert len(Q) - len(R) <= 6 * m * m
        star = sorted(set(S).union(negative(x, p) for x in S))
        reps = Counter(plus(x, negative(y, p), p) for x in star for y in star)
        for L in range(1, len(star) + 1):
            basis, reduce = eliminate((v for v in reps if reps[v] > L), p)
            h = len(basis)
            assert 2 ** (h * L) <= len(star) ** (2 * len(star))
            q = {x: reduce(x) for x in S}
            groups = defaultdict(list)
            for x in S:
                groups[q[x]].append(x)
            largest = sorted(map(len, groups.values()), reverse=True)[:h+1]
            assert sum(largest) <= D[S] * (2*h + 1) ** 2
            assert sum(t > 5 * D[S] * (h + 1) for t in largest) <= h
            low = separated(R, q, p)
            assert codegree(low) <= L
            for j in range(1, 4):
                assert Counter(r[j] for r in low) == Counter(r[0] for r in low)
            diff = sum(q[i] == q[a] for i, a, b, c in Q)
            add = sum(q[i] == negative(q[c], p) for i, a, b, c in Q)
            E = [len(relations(A, p)) for A in groups.values()]
            # Cauchy after interchanging two columns of the relation.
            assert add <= diff <= sum(isqrt(a*b) for a, b in product(E, repeat=2))
            assert len(R) - len(low) <= 2 * diff + add
            checks += 1
            strict += add < diff
            opposite += any(g != negative(g, p) and negative(g, p) in groups for g in groups)
    print(f"F{p} splits: sets={len(D)-1} thresholds={checks} "
          f"strict_sum_bound={strict} unequal_opposite_classes={opposite}")


def flag_test(X, p):
    """Check every nested pair of samples, allowing repeated quotient labels."""
    maps = {A: eliminate(A, p) for A in subsets(X)}
    total = nonempty = repeated = count = 0
    for S in subsets(X):
        R = [r for r in relations(S, p) if len(set(r)) == 4]
        for B in subsets(S):
            rb, coarse = maps[B]
            before = entropy_den(Counter(map(coarse, S)))
            for A in subsets(B):
                ra, fine = maps[A]
                if len(ra) == len(rb):
                    continue
                chosen = eliminate(A + B, p)[0][len(ra):]
                assert len(chosen) == len(rb) - len(ra)
                total += 1
                arcs = [(i, b, c) for i, a, b, c in R if i in chosen and a in A]
                if not arcs:
                    continue
                nonempty += 1
                labels = Counter(map(fine, S))
                repeated += len(labels) < len(S)
                for i, b, c in arcs:
                    assert fine(b) == plus(fine(c), fine(i), p)
                    assert coarse(b) == coarse(c) and any(fine(i))
                L = max(max(Counter((a[0], a[j]) for a in arcs).values()) for j in (1, 2))
                assert 2 ** len(arcs) * entropy_den(labels) ** (2*L) <= before ** (2*L)
                count += len(arcs)
    print(f"F{p} flags: rank_drops={total} active={nonempty} "
          f"active_with_repetitions={repeated} arcs={count}")


def signed_control(S):
    """Omitting -S breaks the low-codegree claim in odd characteristic."""
    p = 5
    R = [r for r in relations(S, p) if len(set(r)) == 4]
    values = []
    for A in (S, S + tuple(negative(x, p) for x in S)):
        reps = Counter(plus(x, negative(y, p), p) for x in A for y in A)
        _, reduce = eliminate((v for v in reps if reps[v] > 2), p)
        values.append(codegree(separated(R, {x: reduce(x) for x in S}, p)))
    assert values == [4, 0]
    print(f"F5 control at L=2: unsigned_codegree={values[0]} signed_codegree={values[1]}")


def repeated_labels():
    """Maximise each directed matching in the two independent coordinate directions."""
    tested = 0
    for s in range(1, 8):
        for sample in combinations_with_replacement(range(9), s):
            c = Counter(divmod(x, 3) for x in sample)
            for keep in (0, 1, None):
                coarse = Counter()
                arcs = 0
                for (i, j), t in c.items():
                    coarse[(i, j)[keep] if keep is not None else 0] += t
                    if keep != 0:
                        arcs += min(t, c[(i-1) % 3, j])
                    if keep != 1:
                        arcs += min(t, c[i, (j-1) % 3])
                assert 2 ** arcs * entropy_den(c) ** 2 <= entropy_den(coarse) ** 2
                tested += 1
    print(f"F3 repeated labels: extremal matching tests={tested}")


def boards(n, m, palette):
    """Generate up to colour renaming, with a hole coded as zero."""
    cells = []

    def extend(used):
        x, y = divmod(len(cells), m)
        if x == n:
            if all(any(cells[j::m]) for j in range(m)):
                yield tuple(cells)
            return
        for z in range(min(used + 1, palette) + 1):
            if z and (z in cells[x*m:] or z in cells[y::m]):
                continue
            if z and any(all(rect) and len(set(rect)) != 4
                         for i in range(x) for j in range(y)
                         for rect in [(cells[i*m+j], cells[i*m+y], cells[x*m+j], z)]):
                continue
            cells.append(z)
            yield from extend(max(used, z))
            cells.pop()

    yield from extend(0)


@cache
def affine_check(words, M, b):
    for sub in subsets(words):
        rows = [(1,) + tuple((t >> j) & 1 for j in range(max(sub).bit_length())) for t in sub]
        for p in (2, 3):
            rank = len(eliminate(rows, p)[0])
            assert b * len(rows) <= M * rank ** 2


def pairs(A, B, binary):
    # XOR and AND specify the full integer sum of two binary vectors.
    return Counter((u ^ v, 0 if binary else u & v) for u in A for v in B)


@cache
def measure_check(groups, binary):
    for A in groups:
        assert len(set(A)) == len(A)
        affine_check(A, 1, 1)
    E = [norm_sq(pairs(A, A, binary)) for A in groups]
    for i, j in combinations(range(len(groups)), 2):
        assert norm_sq(pairs(groups[i], groups[j], binary)) ** 2 <= E[i] * E[j]
    total = sum(groups, ())
    weighted = norm_sq(pairs(total, total, binary))
    ratio = max((Fraction(e, len(A)**2) for e, A in zip(E, groups) if A), default=0)
    assert weighted <= ratio * (len(groups) * len(total))**2
    return weighted


@cache
def parity_check(words, T):
    # Gaussian integer numerators, with denominator five.
    weights = ((3, 4), (1, -2), (-5, 0), (0, 5))
    re, im = Counter(), Counter()
    for i, j in product(range(len(words)), repeat=2):
        x, y = weights[i]
        u, v = weights[j]
        key = words[i] ^ words[j]
        re[key] += x*u - y*v
        im[key] += x*v + y*u
    moment = 0
    for bits in range(T + 1):
        if bits & ~T:
            continue
        signs = [(-1) ** (bits & w).bit_count() for w in words]
        x, y = (sum(w[j]*s for w, s in zip(weights, signs)) for j in (0, 1))
        moment += (x*x + y*y)**2
    assert moment == 2 ** T.bit_count() * (norm_sq(re) + norm_sq(im))
    assert moment <= 2 ** T.bit_count() * 5**4 * norm_sq(pairs(words, words, True))


def table_test(n, m, palette):
    count = samples = repeats = 0
    N = m * m
    for board in boards(n, m, palette):
        M = max(board)
        cols = tuple(sum(1 << x for x in range(n) if board[m*x+y]) for y in range(m))
        b = min(map(int.bit_count, cols))
        assert b * m <= M * n
        affine_check(tuple(sorted(cols)), M, b)
        count += 1
        for binary in (True, False):
            hist = Counter()
            P = pairs(cols, cols, binary)
            for (u, a), (v, c) in product(P, repeat=2):
                hist[((u ^ v) | (a ^ c)).bit_count()] += P[u, a] * P[v, c]
            assert sum(hist.values()) == N**2
            sums = Counter()
            ent = [1] * (n + 1)
            for T in range(1, 1 << n):
                k = T.bit_count()
                words = tuple(v & T for v in cols)
                groups = tuple(sorted(tuple(sorted(words[j % m] for j, z in enumerate(board)
                                                    if z == i and (T >> (j//m)) & 1))
                                      for i in range(1, M + 1)))
                assert Counter(sum(groups, ())) == Counter(w for w in words for _ in range(w.bit_count()))
                weighted = measure_check(groups, binary)
                good = [w for w in words if 2*n*w.bit_count() >= b*k]
                assert norm_sq(pairs(good, good, binary)) * (b*k)**4 <= weighted * (2*n)**4
                counts = pairs(words, words, binary)
                sums[k] += norm_sq(counts)
                ent[k] *= entropy_den(counts)
                if binary:
                    parity_check(words, T)
                    samples += 1
                    repeats += len(set(words)) < m
            for k, s in sums.items():
                r = comb(n, k)
                assert s == sum(v * comb(n-d, k) for d, v in hist.items())
                # Exponentiate H(sum | T) >= -log(average collision probability).
                assert ent[k] * (r*N) ** (r*N) <= s ** (r*N)
    assert count
    print(f"{n}x{m} palette<={palette}: boards={count} samples={samples} "
          f"repeated_masks={repeats}")


def sampling_test(cap):
    moments = radii = 0
    for n in range(1, cap + 1):
        for k, b in product(range(1, n+1), repeat=2):
            total = comb(n, k)
            law = [comb(b, t) * comb(n-b, k-t) for t in range(k+1)]
            assert sum(law) == total
            moment = sum(c << (k-t) for t, c in enumerate(law))
            assert moment * n**k <= total * (2*n-b)**k
            bad = sum(c for t, c in enumerate(law) if 2*n*t < b*k)
            assert (bad << k) ** (2*n) <= (1 << (b*k)) * moment ** (2*n)
            moments += 1
        for h in range(n+1):
            k = n // (2*(h+1))
            if k:
                assert 2 * comb(n-h, k) >= comb(n, k)
                assert 4*k*(h+1) >= n
            else:
                assert 2*(h+1) > n
            radii += 1
    print(f"n<={cap}: hypergeometric_laws={moments} radii={radii}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that all tests are enabled.")
    cube = tuple(product(range(2), repeat=3))
    shifted = tuple((1,) + tuple(w * (l == j) for l in range(3))
                    for j in range(3) for w in (1, 4))
    odd = shifted + ((4, 4, 0, 0), (0, 0, 0, 0), (0, 1, 4, 0))
    signed_control(shifted)
    split_test(cube, 2)
    split_test(odd, 5)
    split_test(tuple((i, j) for j in range(2) for i in range(5 - 2*j)), 5)
    flag_test(cube, 2)
    flag_test(odd[:8], 5)
    repeated_labels()
    for shape in [(1, 4, 4), (4, 1, 4), (2, 4, 4), (3, 3, 3), (4, 2, 3)]:
        table_test(*shape)
    sampling_test(32)
    print("All checks passed.")
