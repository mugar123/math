"""Small exact checks of the finite simple group and row restriction arguments."""

from collections import Counter
from functools import reduce
from itertools import combinations, permutations, product
from operator import or_


def even(p):
    return sum(a > b for j, a in enumerate(p) for b in p[j + 1:]) % 2 == 0


S = list(permutations(range(5)))
G = [p for p in S if even(p)]
one = tuple(range(5))
assert len(G) == 60 and G[0] == one


def mul(p, q):
    return tuple(p[i] for i in q)


def inv(p):
    return tuple(p.index(i) for i in range(len(p)))


def twisted(p, g):
    return mul(mul(p, g), inv(p))


def comm(g, h):
    # R'(g,h) = h^{-1}g^{-1}hg in the note.
    return mul(inv(mul(g, h)), mul(h, g))


def closure(gens):
    found, fringe = {one}, [one]
    while fringe:
        g = fringe.pop()
        for h in gens:
            k = mul(g, h)
            if k not in found:
                found.add(k)
                fringe.append(k)
    return found


def letters():
    for a, b, c in combinations(G[1:], 3):
        q = (one, a, b, c)
        if len(closure({comm(x, y) for x in q for y in q})) == 60:
            return q
    raise AssertionError


def groups():
    # Normal closure of every nonidentity element, and every two
    # marginals of the product-one block used in the example.
    for x in G[1:]:
        assert len(closure({twisted(p, x) for p in G})) == 60
    words = [(x, y, inv(mul(x, y))) for x, y in product(G, repeat=2)]
    for i, j in combinations(range(3), 2):
        pairs = Counter((w[i], w[j]) for w in words)
        assert len(pairs) == 3600 and max(pairs.values()) == 1
    print("A5 normal closures", len(G) - 1, "product-one triples", len(words))
    q = letters()
    checked = 0
    for g, h in product(q, repeat=2):
        for x in range(5):
            old = mul(inv(g), h)[g[x]]
            assert inv(h)[old] == comm(g, h)[x]
            checked += 1
    print("A5 letter indices", [G.index(t) for t in q], "gauge checks", checked)
    return q


def links(q):
    # Two label coordinates. Test every automorphism from conjugation
    # in S5, a second letter table with and without relabelling,
    # and samples which cover all letters in both projections.
    size = range(4)
    pairs = list(product(size, repeat=2))
    labels = [q, (q[0], q[2], q[3], q[1]), (q[0], q[1], q[2], G[-1])]
    anchors = [list(enumerate(p)) for p in permutations(size)]
    # Minimal covers without a perfect matching.
    for u, v in product(combinations(size, 2), repeat=2):
        r, s = sorted(set(size) - set(u))
        t, w = sorted(set(size) - set(v))
        anchors.append([(u[0], t), (u[1], t), (r, v[0]), (r, v[1]), (s, w)])
    total = valid = missed_base = possible = 0
    a = [[comm(x, y) for y in q] for x in q]
    for q2 in labels:
        b = [[comm(x, y) for y in q2] for x in q2]
        for p in S:
            bp = [[twisted(p, z) for z in row] for row in b]
            # For a fixed column J, successive ratios agree precisely
            # when the right factor is independent of the anchor.
            factors = {(x, y): {(u, v): mul(inv(bp[y][v]), a[x][u])
                                for u, v in pairs} for x, y in pairs}
            for data in anchors:
                total += 1
                relation = [j for j in pairs if len({factors[h][j] for h in data}) == 1]
                if not set(data) <= set(relation):
                    continue
                valid += 1
                missed_base += (0, 0) not in data
                assert (0, 0) in relation
                for i, j in product(relation, repeat=2):
                    assert factors[i][j] == one
                    possible += 1
    # Repeat the base type. A set of anchors can then cover both
    # alphabets without using the base pair.
    q3 = q + (one,)
    for copies in [(4, 0), (0, 4)]:
        data = [copies, copies[::-1], (1, 1), (2, 2), (3, 3)]
        relation = []
        for u, v in product(range(5), repeat=2):
            values = {mul(inv(comm(q3[y], q3[v])), comm(q3[x], q3[u])) for x, y in data}
            if len(values) == 1:
                relation.append((u, v))
        assert set(data) <= set(relation) and (0, 0) in relation
        total += 1
        valid += 1
        missed_base += 1
        for (x, y), (u, v) in product(relation, repeat=2):
            assert comm(q3[x], q3[u]) == comm(q3[y], q3[v])
            possible += 1
    print("anchor arrays", total, "consistent", valid,
          "consistent without base row", missed_base, "pairs on full relations", possible)
    assert valid > 0


def rank(rows):
    basis = {}
    for x in rows:
        while x:
            t = x.bit_length() - 1
            if t not in basis:
                basis[t] = x
                break
            x ^= basis[t]
    return len(basis)


def diagonals():
    # Verify both directions at zero error and the rank-distance
    # inequalities on every size-three invertible binary matrix.
    n = 3
    points = range(1 << n)
    hist = Counter()
    changes = tests = 0
    for matrix in product(points, repeat=n):
        if rank(matrix) < n:
            continue

        def cost(x, y):
            return rank([(row if (x >> i) & 1 else 0) ^ (row & y)
                         for i, row in enumerate(matrix)])

        error = {(x, y): cost(x, y) for x, y in product(points, repeat=2)}
        f = {x: min(points, key=lambda y: error[x, y]) for x in points}
        bound = max(error[x, f[x]] for x in points)
        hist[bound] += 1
        if not bound:
            assert all(row.bit_count() == 1 for row in matrix)
        for x, y in product(points, repeat=2):
            assert abs(f[x].bit_count() - x.bit_count()) <= error[x, f[x]]
            assert (f[x] ^ f[y] ^ f[x ^ y]).bit_count() <= 3 * bound
            assert (f[x] ^ y).bit_count() <= error[x, y] + bound
            tests += 1
            changes += f[x] ^ f[y] != f[x ^ y]
    print("GL(3,2) max rank errors", sorted(hist.items()), "tests", tests,
          "nonadditive triples at positive error", changes)
    assert hist[0] == 6 and sum(hist.values()) == 168


def restrictions():
    # All row supports on three binary letters. Include equality of
    # functions into a 4-point range, enough for every equality test.
    words = list(product(range(2), repeat=3))
    full = (1 << len(words)) - 1
    masks = [sum(w[i] << j for j, w in enumerate(words)) for i in range(3)]
    functions = list(product(range(4), repeat=2))
    alltests = set()
    for i in range(3):
        for a in [masks[i], full ^ masks[i]]:
            alltests.add((1 << i, a))
    for i, j in combinations(range(3), 2):
        for f, g in product(functions, repeat=2):
            a = sum((f[w[i]] == g[w[j]]) << t for t, w in enumerate(words))
            if a not in {0, full}:
                alltests.add(((1 << i) | (1 << j), a))
    testlists = []
    for m in range(1, 4):
        for group in combinations(sorted(alltests), m):
            if sum(t[0] for t in group) == reduce(or_, (t[0] for t in group)):
                testlists.append(tuple(t[1] for t in group))

    def counts(rows):
        bits = [x for t in masks for x in (rows & t, rows & ~t) if x not in {0, rows}]
        return len(set(bits)), len(bits), max(Counter(bits).values(), default=0)

    counts = [counts(a) for a in range(full + 1)]
    checked = Counter()
    for rows in range(1, full + 1):
        before, incidences, max_occ = counts[rows]
        for tests in testlists:
            if any((rows & test) == rows for test in tests):
                continue
            after = rows
            for test in tests:
                after &= test
            if not after:
                continue
            f, occ, _ = counts[after]
            assert 2 * max_occ * (before - f) >= len(tests) and occ <= incidences
            checked[len(tests)] += 1
    print("nonempty row sets", full, "restriction checks by list size", sorted(checked.items()))


if __name__ == "__main__":
    links(groups())
    diagonals()
    restrictions()

