"""Independent finite tests for notes/unbalanced-octahedra.md.

Run with python3 -B review/unbalanced-check.py. Standard library only.
All weights are integer multiples of one common unit. No floating point.
"""

from collections import Counter, defaultdict
from itertools import permutations, product


def tables(x, y, z):
    """All partial arrays with x labels on a y by z grid, including blanks."""
    for array in product(range(-1, x), repeat=y*z):
        table = [(a, i//z, i % z) for i, a in enumerate(array) if a != -1]
        if (len({(a, b) for a, b, _ in table}) == len(table)
                == len({(a, c) for a, _, c in table})):
            yield table


def cell_id(x, y, z, sizes):
    return (x*sizes[1] + y)*sizes[2] + z


def cube_index(sizes):
    """Brute force over 12 independently assigned positions of the cube.

    Record the support and the value at (0,0,0), independently of any
    pattern, table, Latin condition or constraints on the other corners.
    """
    index = defaultdict(Counter)
    bits = tuple(1 << cell_id(*cell, sizes)
                 for cell in product(*(range(n) for n in sizes)))
    corners = tuple(product(range(2), repeat=3))
    for x, y, z in product(*(product(range(n), repeat=4) for n in sizes)):
        mask = 0
        for i, j, k in corners:
            mask |= bits[cell_id(x[2*j+k], y[2*i+k], z[2*i+j], sizes)]
        index[mask][(x[0], y[0], z[0])] += 1
    assert sum(sum(c.values()) for c in index.values()) == len(bits)**4
    return index


def cube_counts(table, sizes, index):
    sub = mask = sum(1 << cell_id(*e, sizes) for e in table)
    root = Counter()
    while sub:
        if sub in index:
            root.update(index[sub])
        sub = (sub-1) & mask
    degrees = [Counter(e[i] for e in table) for i in range(3)]
    for a, b, c in table:
        assert root[a, b, c] <= degrees[0][a]*degrees[1][b]*degrees[2][c]
    return sum(root.values())


def patterns(table):
    # Row-major order. Opposite and adjacent corners are i^3 and i^1,i^2.
    grid = {(y, z): x for x, y, z in table}
    rows = {y for _, y, _ in table}
    cols = {y: [] for y in rows}
    for _, y, z in table:
        cols[y].append(z)
    out = Counter()
    for y, v in product(rows, repeat=2):
        for z, w in product(cols[y], repeat=2):
            if (v, z) in grid and (v, w) in grid:
                out[grid[y, z], grid[y, w], grid[v, z], grid[v, w]] += 1
    return out


def square_sum(counts):
    return sum(t*t for t in counts.values())


def check_one_part(table, s, exact):
    p = patterns(table)
    assert square_sum(p) == exact
    size = square_sum(Counter(x for x, _, _ in table))
    largest = 0
    for w in {z for _, _, z in table}:
        keep = {y for _, y, z in table if z == w}
        sub = patterns([e for e in table if e[1] in keep])
        o = square_sum(sub)
        assert o <= s*s*len(keep)**3
        largest = max(largest, o)
    # A finite stronger inequality, replacing the supremum B_s by the
    # maximum of O(H_z)/s^5 over the actual neighbourhood restrictions.
    assert exact**9 * s**5 <= largest * (s*s*size)**9
    return all(a == b or a == c or len({a, b, c, d}) == 4 for a, b, c, d in p)


def verify_axes(sizes):
    index = cube_index(sizes)
    stats = Counter()
    for table in tables(*sizes):
        count = cube_counts(table, sizes, index)
        rainbow = []
        for i, j, k in permutations(range(3)):
            permuted = [(e[i], e[j], e[k]) for e in table]
            rainbow.append(check_one_part(permuted, sizes[i], count))
        assert all(rainbow[i] == rainbow[i+1] for i in (0, 2, 4))
        stats[sum(rainbow)//2] += 1
    print("shape", sizes, "tables", sum(stats.values()),
          "rainbow choices 0,1,2,3:", tuple(stats[i] for i in range(4)))


def moments(first, second, w, cross):
    # Sparse matrix in standard bases. Compute both powers by integer
    # arithmetic on entries and inner products, independent of patterns.
    rows = defaultdict(dict)
    for a, y, z in first:
        for b, v, t in second:
            if a == b and w[a]:
                row, col = ((y, t), (v, z)) if cross else ((y, v), (z, t))
                assert col not in rows[row]
                rows[row][col] = w[a]
    gram = Counter()
    for r in rows.values():
        for c, d in product(r, repeat=2):
            gram[c, d] += r[c]*r[d]
    return (sum(value for (u, v), value in gram.items() if u == v),
            square_sum(gram))


def mixed(first, second, w, cross, test_windows=False):
    d = Counter(a for a, _, _ in first)
    e = Counter(a for a, _, _ in second)
    r = patterns(first)
    u = patterns(second)
    if cross:
        u = {(a, c, b, h): n for (a, b, c, h), n in u.items()}
    mass = sum(w)
    energy = [v*v*d[a]*e[a] for a, v in enumerate(w)]
    b2 = sum(energy)
    total = mass*mass*b2
    sums = [0]*8
    values = {}
    kept = set()
    loss = 0
    # Test the cut at tau=1/2, in particular equality at the boundary.
    for p in r.keys() | u.keys():
        a, b, c, h = p
        m, n = r[p], u.get(p, 0)
        v = w[a]*w[b]*w[c]*w[h]*m*n
        values[p] = v
        q = []
        for i, x in enumerate(p):
            z = w[x]**2 * w[p[i ^ 1]] * w[p[i ^ 2]]
            q.extend([z*m*e[x], z*n*d[x]])
        for i, z in enumerate(q):
            sums[i] += z
            assert v*v <= z*q[i ^ 6]
        if v and 2*v >= max(q):
            kept.add(p)
            for i, x in enumerate(p):
                assert w[x] <= 2*w[p[i ^ 3]]
                assert m <= d[x] <= 4*m and n <= e[x] <= 4*n
        else:
            loss += v
    assert 2*loss <= sum(sums)
    assert max(sums) <= total and sum(values.values()) <= total
    assert moments(first, second, w, cross) == (b2, sum(values.values()))
    if test_windows:
        windows = defaultdict(set)
        for a in range(len(w)):
            if d[a] and e[a]:
                for i, j in product(range(-3, 4), repeat=2):
                    windows[d[a].bit_length()-1+i, e[a].bit_length()-1+j].add(a)
        covered = set()
        light = heavy = overlap = 0
        for group in windows.values():
            for deg in (d, e):
                assert max(deg[a] for a in group) < 128*min(deg[a] for a in group)
            part = {p for p in values if group.issuperset(p)}
            covered.update(part)
            m = sum(w[a] for a in group)
            b = sum(energy[a] for a in group)
            overlap += b
            assert sum(values[p] for p in part) <= m*m*b
            if 4*m < mass:
                light += 1
            else:
                heavy += 1
        assert kept <= covered and overlap == 49*b2
        print("degree windows", len(windows), "light", light, "heavy", heavy,
              "positive patterns", sum(v > 0 for v in values.values()),
              "kept", len(kept), "discarded weight", loss)
    return sum(values.values())


def stress():
    # Independent disjoint 2x2 blocks, including labels present on one
    # side only. Both tables are rainbow with X as the symbol part.
    def blocks(scales):
        out = []
        for g, k in enumerate(scales):
            for j in range(k):
                for y, z in product(range(2), repeat=2):
                    out.append((4*g+2*y+z, (g, j, y), (g, j, z)))
        return out
    left = blocks([1, 2, 1, 9, 65, 1, 0])
    right = blocks([1, 2, 70, 5, 1, 0, 3])
    # Vary individual positive degrees within each block.
    left += [(0, "a", "a"), (6, "b", "b")]
    right += [(4, "c", "c"), (4, "d", "d")]
    mixed(left, right, [1, 2, 3, 1, 1, 4, 1, 1]+[1]*20, False, True)


def parabola(q):
    # Translation by the q vectors (a, a^2) over a field of odd prime
    # order gives q complete matchings and no nondegenerate rectangle.
    table = [(a, (u, v), ((u+a) % q, (v+a*a) % q))
             for a, u, v in product(range(q), repeat=3)]
    for i, j in ((0, 1), (0, 2), (1, 2)):
        assert len({(e[i], e[j]) for e in table}) == q**3
    r = patterns(table)
    assert len(r) == 2*q*q-q and set(r.values()) == {q*q}
    assert all(a == b or a == c for a, b, c, _ in r)
    s2, s4 = moments(table, table, [1]*q, False)
    assert s2 == q**5 and s4 == (2*q*q-q)*q**4
    print("parabola", q, "unweighted S2^2", s2, "S4^4", s4)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions")
    for shape in ((3, 2, 2), (4, 2, 2), (3, 3, 3)):
        verify_axes(shape)
    small = list(tables(3, 2, 2))
    weights = [(1, 1, 1), (0, 1, 2), (4, 1, 15)]
    n = positive = 0
    for first, second, w, cross in product(small, small, weights, [False, True]):
        positive += mixed(first, second, w, cross) > 0
        n += 1
    print("mixed tests", n, "positive", positive, "zero", n-positive)
    # The two orientations must differ already for the same rainbow
    # table (all four cells of a 2 by 2 grid carry distinct labels).
    for r in (2, 3):
        table = [(2*y+z, y, z) for y, z in product(range(r), range(2))]
        w = [1]*len(table)
        ordinary = mixed(table, table, w, False)
        transposed = mixed(table, table, w, True)
        assert ordinary == len(table)**2 and transposed == len(table)
        print("distinct labels", len(table), "ordinary", ordinary,
              "transposed", transposed)
    stress()
    for q in (3, 5, 7):
        parabola(q)


if __name__ == "__main__":
    main()
