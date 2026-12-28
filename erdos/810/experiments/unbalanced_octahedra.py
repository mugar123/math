"""Integer checks for unbalanced and weighted octahedron estimates in 810."""

from collections import Counter, defaultdict
from itertools import permutations, product
from random import Random

import numpy as np


def pattern_counts(edges):
    # Input triples (a,y,z), with a the label on the two other parts.
    neigh = defaultdict(dict)
    for a, y, z in edges:
        assert z not in neigh[y]
        neigh[y][z] = a
    counts = Counter()
    for y, v in product(neigh, repeat=2):
        s = neigh[y].keys() & neigh[v].keys()
        for z, w in product(s, repeat=2):
            counts[(neigh[y][z], neigh[v][z], neigh[v][w], neigh[y][w])] += 1
    return counts


def verify_table(edges):
    edges = list(edges)
    n = len(edges)
    assert all(len(set((e[i], e[j]) for e in edges)) == n
               for i, j in ((0, 1), (0, 2), (1, 2)))
    counts = pattern_counts(edges)
    octa = sum(c*c for c in counts.values())
    degrees = [Counter(e[i] for e in edges) for i in range(3)]
    d, _, dz = degrees
    s = len(d)
    s2 = sum(v*v for v in d.values())
    assert octa <= sum(d[a]*degrees[1][y]*dz[z] for a, y, z in edges)
    assert octa <= s*s*s2
    neighbours = defaultdict(set)
    labels = {}
    for a, y, z in edges:
        neighbours[y].add(z)
        labels[y, z] = a
    one = two = 0
    for y, v in product(neighbours, repeat=2):
        common = neighbours[y] & neighbours[v]
        # w/c is summed over z' before taking a bound, so use integers
        # after scaling by the product of all possible denominators.
        for z, w in product(common, repeat=2):
            p = (labels[y, z], labels[v, z], labels[v, w], labels[y, w])
            assert counts[p] <= d[p[0]]
            one += counts[p] * scale(s) // len(common)
            two += counts[p] * len(common)
    assert one <= scale(s) * s * s2
    assert scale(s) * octa**2 <= one*two
    anchored = 0
    for z in dz:
        keep = {y for y in neighbours if z in neighbours[y]}
        sub = pattern_counts(e for e in edges if e[1] in keep)
        anc = sum(k*counts[p] for p, k in sub.items())
        anchored += anc
        o1 = sum(k*k for k in sub.values())
        assert o1 <= s*s*dz[z]**3
        assert anc**2 <= o1*octa
    assert two == anchored
    return counts, octa


def scale(s):
    v = 1
    for i in range(2, s+1):
        v *= i
    return v


def matrices(edges, labels):
    yy = sorted(set(y for _, y, _ in edges))
    zz = sorted(set(z for _, _, z in edges))
    m = {a: np.zeros((len(yy), len(zz)), dtype=np.int64) for a in labels}
    for a, y, z in edges:
        m[a][yy.index(y), zz.index(z)] = 1
    return m


def verify_mixed(first, second, w):
    r, _ = verify_table(first)
    u = pattern_counts(second)
    da = Counter(a for a, _, _ in first)
    db = Counter(a for a, _, _ in second)
    b2 = sum(v*v * da[a] * db[a] for a, v in w.items())
    mass = sum(w.values())
    sums = [0]*8
    weighted = 0
    for p in r.keys() | u.keys():
        a, b, c, d = p
        wp = w[a]*w[b]*w[c]*w[d]*r[p]*u[p]
        weighted += wp
        terms = []
        for i in range(4):
            q = p[i]
            w0 = w[q]**2 * w[p[(i+1) % 4]] * w[p[(i-1) % 4]]
            terms.extend((w0*r[p]*db[q], w0*u[p]*da[q]))
        for i in range(8):
            assert wp**2 <= terms[i] * terms[(i+4) % 8]
            sums[i] += terms[i]
        if wp and all(5*wp >= z for z in terms):
            assert all(25*r[p] >= da[t] and 25*u[p] >= db[t] for t in p)
    assert max(sums) <= mass**2 * b2
    assert weighted <= mass**2 * b2
    m, k = matrices(first, w), matrices(second, w)
    t = sum(v*np.kron(m[a], k[a]) for a, v in w.items())
    # Small matrices and prescribed weights give entries below 10^4
    # in the Gram matrices. Cast each entry before squaring.
    assert sum(int(x)**2 for x in t.flat) == b2
    assert sum(int(x)**2 for x in (t @ t.T).flat) == weighted
    return weighted


def random_table(rng):
    # A proper table need not be rainbow for the finite identities.
    s, m = rng.randint(2, 6), rng.randint(2, 7)
    edges = []
    used = set()
    for a in range(s):
        perm = list(range(m))
        rng.shuffle(perm)
        for y, z in enumerate(perm):
            if (y, z) not in used and rng.randrange(3):
                edges.append((a, y, z))
                used.add((y, z))
    return edges or [(0, 0, 0)]


def main():
    rng = Random(8101228)
    positives = 0
    for _ in range(60):
        edges = random_table(rng)
        second = random_table(rng)
        values = set()
        for perm in permutations(range(3)):
            order = [tuple(e[i] for i in perm) for e in edges]
            values.add(verify_table(order)[1])
            w = {i: rng.randrange(5) for i in range(7)}
            positives += bool(verify_mixed(order, second, w))
        assert len(values) == 1
    print("60 paired tables, all six axis orders")
    print("positive weighted mixed counts:", positives, "of 360")
    for q in range(2, 7):
        triples = [((j,k), (i,j), (i,k)) for i,j,k in product(range(q), repeat=3)]
        _, total = verify_table(triples)
        assert total == q**6
        print("degree", q, "labels", q*q, "octahedra", total)


if __name__ == "__main__":
    main()
