"""Independent finite checks for the three ternary notes, Python 3.10+.

Run with assertions enabled. All character sums use integer multiplicities of
the three cube roots of unity. No code or data is imported from the experiments.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod
from random import Random

F = range(3)
SIGNS = (1, -1)
WORDS = tuple(product(F, repeat=2))
CELLS = tuple(product(WORDS, repeat=2))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y)) % 3


def add(x, y):
    return tuple((a + b) % 3 for a, b in zip(x, y))


def times(x, y):
    return tuple(a * b for a, b in zip(x, y))


def norm2(hist):
    """Squared modulus of hist[0] + hist[1]*omega + hist[2]*omega**2."""
    a, b, c = hist
    return (a - c) ** 2 + (b - c) ** 2 - (a - c) * (b - c)


def translation_checks():
    subsets = lines = 0
    for p, k in ((2, 3), (3, 2), (5, 1)):
        V = tuple(product(range(p), repeat=k))
        n = len(V)
        cap = max(len(U) for r in range(p + 1) for U in combinations(range(p), r)
                  if not any((x + h) % p in U and (x - h) % p in U
                             for x in U for h in range(1, p)))
        embeddings = [tuple(V.index(tuple((a + t * b) % p for a, b in zip(x, h)))
                            for t in range(p)) for x in V for h in V if any(h)]
        assert len(embeddings) == n * (n - 1)
        for mask in range(1 << n):
            patterns = [[(mask >> i) & 1 for i in emb] for emb in embeddings]
            good = sum(r[0] * r[1] * r[-1] for r in patterns)
            any_ap = sum(any(r[t] and r[(t + h) % p] and r[(t - h) % p]
                             for t in range(p) for h in range(1, p)) for r in patterns)
            assert sum(map(sum, patterns)) == mask.bit_count() * p * (n - 1)
            assert any_ap <= p * (p - 1) * good
            assert p * any_ap >= (mask.bit_count() * p - n * cap) * (n - 1)
            if p == 2:
                assert good == mask.bit_count() * (mask.bit_count() - 1)
            subsets += 1
        # The nonstandard basis h_i=e_i+e_{i+1} (h_last=e_last)
        # prevents checking just the coordinate cube in its given coordinates.
        def embed(bits, shift):
            return tuple((i + shift + bits[i] + (bits[i - 1] if i else 0)) % p
                         for i in range(3))

        for pattern in product(range(5), repeat=3):
            if 4 not in pattern:
                continue
            marks = []
            for t in range(4):
                word = [t if x == 4 else x for x in pattern]
                x = embed([a // 2 for a in word], 0)
                y = embed([a % 2 for a in word], 1)
                marks.append((x, y, tuple((b - a) % p for a, b in zip(x, y))))
            rows = {x for x, _, _ in marks}
            cols = {y for _, y, _ in marks}
            assert len(rows) == len(cols) == 2
            assert {(x, y) for x, y, _ in marks} == set(product(rows, cols))
            assert marks[0][2] == marks[3][2]
            assert (marks[1][2] == marks[2][2]) == (p == 2)
            lines += 1
    print("affine line samples: subsets", subsets, "pair-alphabet lines", lines)


def group_checks():
    local = tuple(permutations(F))
    signs = {p: (1 if (p[1] - p[0]) % 3 == 1 else -1) for p in local}
    inverse = {p: tuple(p.index(i) for i in F) for p in local}
    supports = defaultdict(set)
    pulls = 0
    for freq in product(F, repeat=4):
        u, v = sum(freq[:2]) % 3, sum(freq[2:]) % 3
        for p in local:
            a = signs[p]
            t = ((v - a * u) * p[0]) % 3
            if u or v:
                supports[u, v].add((a, t))
            for z in product(F, repeat=4):
                # Apply the original swap to the already interchanged input.
                w = tuple(inverse[p][c] for c in z[:2]) + tuple(p[c] for c in z[2:])
                assert dot(freq, w) == (a * dot(freq, z) + t) % 3
                pulls += 1
    sizes = Counter(map(len, supports.values()))
    assert sizes == {4: 4, 6: 4}

    G = tuple(product(local, repeat=2))
    basis = tuple(product(SIGNS, repeat=2))
    A = {g: tuple(signs[p] for p in g) for g in G}
    H = {g: tuple(p[0] for p in g) for g in G}
    mul = {(g, h): tuple(tuple(p[j] for j in q) for p, q in zip(g, h))
           for g, h in product(G, repeat=2)}
    inv = {g: tuple(inverse[p] for p in g) for g in G}
    # Columns of the tensor action, as (output basis word, exponent).
    act = {(g, i): (times(A[g], i), dot(times(A[g], i), H[g]))
           for g in G for i in basis}
    for g, h in product(G, repeat=2):
        for i in basis:
            j, a = act[h, i]
            k, b = act[g, j]
            assert act[mul[g, h], i] == (k, (a + b) % 3)
    for i, j, k, l in product(basis, repeat=4):
        hist = [0, 0, 0]
        for g in G:
            out, a = act[g, i]
            other, b = act[g, k]
            if (out, other) == (j, l):
                hist[(a - b) % 3] += 1
        assert hist[1] == hist[2]
        assert hist[0] - hist[1] == (len(G) // 4 if i == k and j == l else 0)

    # Generate the entire family of two-letter test events. Check its
    # closure as subsets of the group, independent of the pullback formula.
    tests = {frozenset(g for g in G
                       if A[g] in (c, times(c, (-1, -1)))
                       and dot(w, H[g]) == targets[int(A[g] != c)])
             for c in basis for w in WORDS if any(w) for targets in WORDS}
    translated = 0
    for test, h in product(tests, G):
        assert frozenset(mul[h, g] for g in test) in tests
        assert frozenset(mul[g, h] for g in test) in tests
        translated += 2
    # Use a nonuniform law and every right translate of its difference law.
    weights = {g: (7 * j * j + j + 2) % 11 for j, g in enumerate(G)}
    mass = sum(weights.values())
    diff = Counter()
    comm = 0
    for g, h in product(G, repeat=2):
        diff[mul[inv[g], h]] += weights[g] * weights[h]
        k = mul[mul[g, h], inv[mul[h, g]]]
        assert A[k] == (1, 1)
        assert H[k] == tuple(((1 - b) * v + (a - 1) * u) % 3
                             for a, b, v, u in zip(A[g], A[h], H[g], H[h]))
        if A[g] == (-1, -1) and len(set(A[h])) == 1:
            for w in WORDS[1:]:
                recovered = (dot(w, H[k]) - (1 - A[h][0]) * dot(w, H[g])) % 3
                assert recovered == dot(w, H[h])  # -2 = 1 in F_3
                comm += 1
    worst = max(sum(weights[g] for g in test) for test in tests)
    assert sum(diff.values()) == mass * mass
    for test, h in product(tests, G):
        assert sum(diff[mul[g, h]] for g in test) <= worst * mass
    print("permutation pullbacks", pulls, "active supports of size 4 or 6", sizes[4], sizes[6])
    print("two-letter action products", len(G) ** 2 * len(basis),
          "Schur pairs", len(basis) ** 4, "test translates", translated,
          "commutator recoveries", comm)


def branch_checks():
    # The first and last blocks force opposite choices of branch.
    groups = ((0,), (1, 2, 3), (4,))
    c = (1, -1, 1, -1, -1)
    u, v = (1, 0, 1, 2, 2), (1, 1, 0, 2, 2)
    lam = (1, 2, 1, 0, 2)
    choices = tuple(product(SIGNS, repeat=len(groups)))
    indices = [next(j for j, I in enumerate(groups) if i in I) for i in range(5)]
    V = tuple(product(F, repeat=5))

    def slopes(alpha):
        return tuple(c[i] * alpha[indices[i]] for i in range(5))

    def coeff(a):
        return tuple(t * (d * y - x) % 3 for t, d, x, y in zip(lam, a, u, v))

    selected = next(alpha for alpha in choices
                    if all(any(coeff(slopes(alpha))[i] for i in I) for I in groups))
    d = slopes(selected)
    w = coeff(d)
    assert selected[0] != selected[-1]

    def values(x, y):
        return tuple(sum(w[i] * (y[i] - d[i] * x[i]) for i in I) % 3 for I in groups)

    board = Counter(values(x, y) for x in V for y in V)
    assert len(board) == 27 and set(board.values()) == {3 ** 7}
    graphs = 0
    for alpha in choices:
        a = slopes(alpha)
        wt = coeff(a)
        for b in V:
            target = tuple(sum(wt[i] * b[i] for i in I) % 3 for I in groups)
            law = Counter(values(x, add(times(a, x), b)) for x in V)
            fixed = tuple(j for j in range(len(groups)) if alpha[j] == selected[j])
            assert len(law) == 3 ** (len(groups) - len(fixed))
            assert all(all(z[j] == target[j] for j in fixed) for z in law)
            assert set(law.values()) == {len(V) // len(law)}
            graphs += 1
    print("disjoint tests: uniform cells", len(V) ** 2,
          "graphs", graphs, "row samples", graphs * len(V))


def rank(A):
    rows = [list(r) for r in A]
    pivot = 0
    for j in range(len(rows[0]) if rows else 0):
        i = next((i for i in range(pivot, len(rows)) if rows[i][j] % 3), None)
        if i is None:
            continue
        rows[pivot], rows[i] = rows[i], rows[pivot]
        v = rows[pivot]
        for i in range(pivot + 1, len(rows)):
            w = rows[i]
            factor = w[j] * v[j] % 3
            if factor:
                for t in range(j, len(v)):
                    w[t] = (w[t] - factor * v[t]) % 3
        pivot += 1
    return pivot


def sign_stability():
    bits = tuple(product(SIGNS, repeat=3))
    mult = {(x, y): times(x, y) for x, y in product(bits, repeat=2)}
    dist = {(x, y): sum(a != b for a, b in zip(x, y)) for x, y in mult}
    # Rank when the two diagonals have opposite signs, block by block.
    by_sign = {x: [[j for j in range(3) if x[j] == a] for a in SIGNS] for x in bits}
    invertible = exact = violations = 0
    for T in product(product(F, repeat=3), repeat=3):
        if rank(T) != 3:
            continue
        invertible += 1
        f, defect = {}, {}
        for x in bits:
            def discrepancy(y):
                return sum(rank([[T[i][j] for j in J] for i in I])
                           for I, J in zip(by_sign[x], reversed(by_sign[y])) if I and J)

            defect[x], f[x] = min((discrepancy(y), y) for y in bits)
            assert abs(f[x].count(-1) - x.count(-1)) <= defect[x]
        for (x, y), z in mult.items():
            error = dist[mult[f[x], f[y]], f[z]]
            assert error <= defect[x] + defect[y] + defect[z]
            violations += bool(error)
        if max(defect.values()) == 0:
            assert any(all(f[x] == tuple(x[i] for i in perm) for x in bits)
                       for perm in permutations(range(3)))
            exact += 1
    assert (invertible, exact) == (11232, 48)
    print("GL(3,3) minors", invertible, "exact sign normalizers", exact,
          "nonzero Hamming errors", violations)


def submatrix(A, I, J):
    return tuple(tuple(A[i][j] for j in J) for i in I)


def defect(A):
    return min(rank([[v if i != j else d[i] for j, v in enumerate(row)]
                     for i, row in enumerate(A)]) for d in product(F, repeat=len(A)))


def completion_and_shattering():
    rng = Random(81731)
    cases = completions = linked = nontrivial = 0

    def matrices():
        for data in product(F, repeat=6):
            it = iter(data)
            yield tuple(tuple(0 if i == j else next(it) for j in range(3))
                        for i in range(3))
        for n in (4, 5, 6):
            yield tuple(tuple(int(j == (i ^ 1)) for j in range(n)) for i in range(n))
            yield tuple(tuple(int(i != j) for j in range(n)) for i in range(n))
            for _ in range(6):
                yield tuple(tuple(rng.choice(F) for _ in range(n)) for _ in range(n))

    for R in matrices():
        n = len(R)
        S = tuple(product(SIGNS, repeat=n))
        coords = tuple(range(n))
        sets = [tuple(i for i, x in enumerate(a) if x == 1) for a in S]
        d = {I: defect(submatrix(R, I, I)) for I in sets}
        D = d[coords]
        assert max(d.values()) == D
        b = max(rank(submatrix(R, I, [i for i in coords if i not in I])) for I in sets)
        assert b <= D <= 3 * b
        assert max(rank([[(a[j] - a[i]) * R[i][j] for j in coords]
                         for i in coords]) for a in S) <= 2 * b
        # A zero diagonal completion can have much higher rank than optimal.
        nontrivial += rank(R) > D
        M = tuple(zip(*R))
        for limit in (0, 1):
            good = [a for a in S if rank([[(a[j] - a[i]) * M[i][j] for j in coords]
                                          for i in coords]) <= limit]
            for I in sets:
                if len({tuple(a[i] for i in I) for a in good}) == 2 ** len(I):
                    assert d[I] <= 6 * limit
                    completions += 1
                    linked += bool(I) and D > 6 * limit
        cases += 1
    assert linked and nontrivial
    print("diagonal completion cases", cases, "rank improved", nontrivial,
          "shattered sets", completions, "ambient failures on nonempty sets", linked)


def detection():
    boards = 0
    for alphabet in ((0, 1), (-1, 1)):
        for B in product(product(alphabet, repeat=3), repeat=3):
            c = {}
            for d, h in WORDS:
                c[d, h] = 0
                for x in F:
                    hist = [0, 0, 0]
                    for y in F:
                        hist[-h * y % 3] += B[x][y] * B[(x + d) % 3][y]
                    c[d, h] += norm2(hist)
                assert c[d, h] >= 0
            assert all(sum(c[d, h] for h in F) <= 27 for d in F)
            H = {(d, h): sum(B[x][y] * B[(x + d) % 3][y] * B[x][(y + h) % 3]
                              * B[(x + d) % 3][(y + h) % 3] for x, y in WORDS)
                 for d, h in WORDS}
            assert 3 * sum(t * t for t in H.values()) == sum(t * t for t in c.values())
            for w in WORDS:
                hist = [0, 0, 0]
                for z in WORDS:
                    hist[dot(w, z)] += c[z]
                assert hist[0] >= hist[1] == hist[2]  # Fourier positivity
            for r in F:
                energy = sum(c[d, (r * d) % 3] for d in F)
                fixed = []
                for i, j in WORDS:
                    hist = [0, 0, 0]
                    for x, y in WORDS:
                        hist[r * (x - i) * (y - j) % 3] += B[x][y] * B[x][j] * B[i][y]
                    fixed.append(norm2(hist))
                assert energy ** 2 <= 81 * max(fixed)
            boards += 1
    print("detection boards", boards, "positive Fourier coefficients tested", 9 * boards,
          "linear graph bounds", 3 * boards)


def energy_checks():
    # Orbit transforms in both simultaneous translation variables.
    sums = {(i, j): add(i, j) for i in WORDS for j in WORDS}
    chars = [([dot(a, x) for x in WORDS], [dot(b, y) for y in WORDS],
              int(bool(a[0] or b[0])) + 2 * int(bool(a[1] or b[1]))) for a, b in CELLS]
    cubes = [tuple(((x + i * d + k * v) % 3, (y + j * h + k * w) % 3)
                   for k in range(2) for i in range(2) for j in range(2))
             for x, y, d, h, v, w in product(F, repeat=6)]
    rng = Random(18104)
    checks = strict = strict_support = 0
    for trial in range(14):
        B = {z: (1 if trial == 0 else
                 int(z[0][0] == z[1][0]) if trial == 1 else
                 rng.choice((-1, 0, 1) if trial % 2 else (-1, 1))) for z in CELLS}
        by_support = [0] * 4
        for d, h in CELLS:
            box = [[B[x, y] * B[sums[x, d], y] * B[x, sums[y, h]]
                    * B[sums[x, d], sums[y, h]] for y in WORDS] for x in WORDS]
            for a, b, support in chars:
                hist = [0, 0, 0]
                for row, i in zip(box, a):
                    for value, j in zip(row, b):
                        hist[(i + j) % 3] += value
                by_support[support] += norm2(hist)
        # Common denominator of these squared norms is 81**3 = 3**12.
        assert sum(by_support) == 81 * sum(
            (B[x, y] * B[x, v] * B[u, y] * B[u, v]) ** 2
            for (x, y), (u, v) in product(CELLS, repeat=2))
        local_mean = []
        for active in range(2):
            def word(i, a):
                return (i, a) if active == 0 else (a, i)

            tile = {(a, b): {(i, j): B[word(i, a), word(j, b)] for i, j in WORDS}
                    for a, b in WORDS}

            def cube_sum(pairs):
                f = [tile[z] for z in pairs] * 2
                return sum(prod(g[v] for g, v in zip(f, corners)) for corners in cubes)

            pure = {z: cube_sum([z] * 4) for z in WORDS}
            partial = 0
            for a, b, u, v in product(F, repeat=4):
                pairs = ((a, b), (a, v), (u, b), (u, v))
                mixed = cube_sum(pairs)
                rhs = prod(pure[z] for z in pairs)
                assert mixed ** 4 <= rhs
                strict += mixed ** 4 < rhs
                checks += 1
                partial += mixed
            local = 81 * sum(pure.values())
            assert partial * 9 == by_support[0] + by_support[2 - active]
            assert by_support[0] <= partial * 9 <= local
            local_mean.append(local)
        bound = 2 * by_support[0] + by_support[1] + by_support[2]
        assert bound <= sum(local_mean)
        strict_support += bound < sum(local_mean)
    print("mixed cube inequalities", checks, "strict", strict,
          "support energy bounds", trial + 1, "strict", strict_support)


def frozen_checks():
    # Each board is a list of (row, column) points in the original coordinates.
    rng = Random(71003)

    def partition_mean(board, labels):
        counts, totals = Counter(), Counter()
        for z in board:
            k = labels[z]
            counts[k] += 1
            totals[k] += B[z]
        return {z: Fraction(totals[labels[z]], counts[labels[z]]) for z in board}

    def squared_error(board, f, g):
        return sum((f[z] - g[z]) ** 2 for z in board) / len(board)

    trials = improvements = 0
    for values in product(F, repeat=4):
        R = (values[:2], values[2:])
        B = {z: rng.randrange(2) for z in CELLS}
        f, g = ({x: rng.choice(F) for x in WORDS} for _ in range(2))
        phase = {(x, y): (dot(tuple(dot(r, x) for r in R), y) + f[x] + g[y]) % 3
                 for x, y in CELLS}
        W = partition_mean(CELLS, phase)
        err = squared_error(CELLS, B, W)
        for pos in range(2):
            frozen = refreshed = 0
            for a, b in WORDS:
                board = [(x, y) for x, y in CELLS if x[1 - pos] == a and y[1 - pos] == b]
                x0, y0 = board[0]
                for x, y in board:
                    assert (phase[x, y] - phase[x, y0] - phase[x0, y] + phase[x0, y0]
                            - R[pos][pos] * x[pos] * y[pos]) % 3 == 0
                V = partition_mean(board, phase)
                refined = {z: (phase[z], z[0][pos] == 0, z[1][pos] == 1) for z in board}
                U = partition_mean(board, refined)
                e = squared_error(board, B, W)
                assert e == squared_error(board, B, U) + squared_error(board, U, W)
                frozen += e
                refreshed += squared_error(board, B, V)
            assert frozen == 9 * err and refreshed <= frozen
            improvements += refreshed < frozen
            trials += 1
    print("frozen error identities", 9 * trials, "averaged restrictions", trials,
          "strict energy gains on refitting", improvements)


def crossing_checks():
    matrices = tuple(product(WORDS, repeat=2))
    bilinear = {R: {(x, y): dot(tuple(dot(row, x) for row in R), y) for x, y in CELLS}
                for R in matrices}
    diagonal = [R for R in matrices if not (R[0][1] or R[1][0])]
    wrong = tests = corrected = uncorrected = 0
    for a in product(SIGNS, repeat=2):
        actions = {b: {x: add(times(a, x), b) for x in WORDS} for b in WORDS}
        for j, (R, M) in enumerate(product(matrices, repeat=2)):
            b = WORDS[(j + j // 9 + j // 81) % 9]
            p = actions[b]
            G = [[R[t][i] * a[t] + a[i] * M[i][t] for t in range(2)] for i in range(2)]
            bad = [[R[i][t] * a[t] + a[i] * M[i][t] for t in range(2)] for i in range(2)]
            hist = [0, 0, 0]
            r, m = bilinear[R], bilinear[M]
            for x, u in CELLS:
                h = (r[x, p[u]] + m[u, p[x]] - r[x, b] - m[u, b]) % 3
                hist[h] += 1
            assert hist[1] == hist[2]
            assert hist[0] - hist[1] == 3 ** (4 - rank(G))
            wrong += rank(G) != rank(bad)
            tests += 1
        # A tuple of phases, rather than a single character.
        for b, p in actions.items():
            for D, E in combinations(diagonal, 2):
                f, g = bilinear[D], bilinear[E]
                center = {x: (f[x, p[x]], g[x, p[x]]) for x in WORDS}
                shift = {x: (f[x, b], g[x, b]) for x in WORDS}
                for x, u in CELLS:
                    if x == u or center[x] != center[u]:
                        continue
                    v = (f[u, p[x]], g[u, p[x]])
                    w = (f[x, p[u]], g[x, p[u]])
                    agrees = (v == center[x]) == (w == center[u])
                    if shift[x] == shift[u]:
                        assert agrees and v == w
                        corrected += 1
                    elif not agrees:
                        uncorrected += 1
    assert wrong and uncorrected
    print("crossed character sums", tests, "wrong sums omitting transpose", wrong)
    print("distinct pairs of equal corrected type", corrected,
          "distance failures without intercept type", uncorrected)


def restrictions_and_lists():
    n = 27
    V = tuple(product(F, repeat=3))
    direct, chain = Counter(), Counter()
    for i in range(3):
        others = [j for j in range(3) if j != i]
        for x, y in CELLS:
            direct[i, x, y] += 1
        for outside in others:
            for a, b, c, d in product(F, repeat=4):
                x = tuple(a if j == outside else c for j in others)
                y = tuple(b if j == outside else d for j in others)
                chain[i, x, y] += 1
    assert all(chain[z] == 2 * t for z, t in direct.items()) and len(chain) == len(direct)
    # A nonconstant selection with identical supporting permutations split
    # according to parity of the row sum. No rainbow hypothesis is needed here.
    permutations_seen = Counter()
    marks = {(x, y): (tuple((v - u) % 3 for u, v in zip(x, y)), sum(x) % 2)
             for x, y in product(V, repeat=2) if (dot(x, y) + y[0]) % 3}
    assert len(set(marks.values())) == 2 * n
    total_marks = 0
    for i, x, y in direct:
        def embed(w, a):
            return w[:i] + (a,) + w[i:]

        shift = tuple((v - u) % 3 for u, v in zip(x, y))
        symbols = {(embed(shift, a), b) for a in F for b in range(2)}
        permutations_seen.update(symbols)
        listed = Counter(marks[cell] for a, b in WORDS
                         if (cell := (embed(x, a), embed(y, b))) in marks)
        assert set(listed) <= symbols and all(v <= 3 for v in listed.values())
        total_marks += sum(listed.values())
    assert total_marks * n * n == len(marks) * 9 * len(direct)
    assert set(permutations_seen.values()) == {len(direct) * 3 // n}
    print("restriction laws: direct", len(direct), "chains", sum(chain.values()),
          "supported symbols with repeats", len(permutations_seen), "marks", len(marks))


def marked_boards():
    # Every partial injection on three letters extends to a permutation.
    # Four colors allow a full rainbow rectangle. Zero denotes an empty cell.
    rows = {r for r in product(range(5), repeat=3) if len(set(r) - {0}) == 3 - r.count(0)}
    info = {r: {a: i for i, a in enumerate(r) if a} for r in rows}
    counts = {}
    for r, s in product(rows, repeat=2):
        hits = sum(bool(r[info[s][a]] and s[info[r][a]]) for a in info[r].keys() & info[s].keys())
        rects = [(r[i], r[j], s[i], s[j]) for i, j in combinations(F, 2)
                 if r[i] and r[j] and s[i] and s[j]]
        counts[r, s] = hits, sum((a == d) + (b == c) for a, b, c, d in rects), len(rects)
    boards = rainbow = full = 0
    for board in product(rows, repeat=3):
        if not all(c in rows for c in zip(*board)):
            continue
        occupied = sum(len(info[r]) for r in board)
        crosses, diagonals, rectangles = map(sum, zip(*(counts[p] for p in combinations(board, 2))))
        assert crosses == diagonals
        boards += 1
        if diagonals == 0:
            assert occupied + 2 * crosses <= 4 * 3
            rainbow += 1
            full += bool(rectangles)
    print("partial colored boards", boards, "rainbow", rainbow, "rainbow with a rectangle", full)


def swap_inequalities():
    rng = Random(18121)
    n = len(WORDS)
    quads = tuple(product(WORDS, repeat=4))
    for trial in range(8):
        def board():
            return {z: (1 if trial == 0 else rng.choice((-1, 0, 1))) for z in CELLS}

        def box(B):
            return {(x, u, y, v): B[x, y] * B[u, y] * B[x, v] * B[u, v]
                    for x, u, y, v in quads}

        B, C = board(), board()
        f, g = box(B), box(C)
        L = pairing = mass = 0
        Tf = Counter()
        for weight in (1, 2, 4, 7):
            a, b = tuple(rng.choice(SIGNS) for _ in range(2)), rng.choice(WORDS)
            p = {x: add(times(a, x), b) for x in WORDS}
            D = [x for x in WORDS if trial == 0 or rng.randrange(3)]
            L += weight * sum(B[x, p[u]] * C[u, p[x]] for x, u in product(D, repeat=2))
            for x, u, y, v in quads:
                # y and v here are the preimages of the two columns.
                cell = (x, u, p[y], p[v])
                swapped = (y, v, p[x], p[u])
                pairing += weight * f[cell] * g[swapped]
                Tf[cell] += weight * f[swapped]
            mass += weight
        assert L ** 4 <= pairing * n ** 4 * mass ** 3
        assert pairing ** 2 <= n ** 4 * sum(v * v for v in Tf.values())
    print("weighted swap inequalities", 2 * (trial + 1))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    translation_checks()
    restrictions_and_lists()
    marked_boards()
    swap_inequalities()
    group_checks()
    branch_checks()
    sign_stability()
    completion_and_shattering()
    detection()
    energy_checks()
    frozen_checks()
    crossing_checks()
