"""Independent finite checks for the counting and projection identities in rainbow.tex.

Run from Python 3.10+ without -O. These checks do not assume the size threshold.
"""

from collections import Counter, defaultdict
from itertools import combinations, permutations
from math import lcm


def words(length, prefix=(), greatest=0):
    """New symbols receive the next positive integer. Zero denotes a blank."""
    if len(prefix) == length:
        yield prefix
        return
    for z in range(greatest + 2):
        yield from words(length, prefix + (z,), max(greatest, z))


def rainbow(a, n):
    for x, u in combinations(range(n), 2):
        for y, v in combinations(range(n), 2):
            colors = {a[x*n+y], a[u*n+y], a[x*n+v], a[u*n+v]}
            if 0 not in colors and len(colors) < 4:
                return False
    return True


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def diff(x, y):
    return [a - b for a, b in zip(x, y)]


def norm(x):
    return dot(x, x)


def audit(a, n, partitions, K=1):
    # All matrices are scaled by L to avoid floating-point operations.
    L = lcm(2, *range(1, n + 1))
    A = [L if z else 0 for z in a]
    occ = [i for i, z in enumerate(a) if z]
    colors = set(a) - {0}
    row = Counter((i//n, a[i]) for i in occ)
    col = Counter((i%n, a[i]) for i in occ)
    assert sum(b*b for b in col.values()) <= len(occ) + n*(n-1)
    repeated = {i for i in occ if row[i//n, a[i]] > 1}
    heavy = {i for i in occ if col[i%n, a[i]] > 4*K} - repeated
    assert 2*K*len(heavy) <= n*n
    kept = set(occ) - repeated - heavy
    projections = {}
    for P in partitions:
        Av = [0]*(n*n)
        for I in P:
            for y in range(n):
                p = sum(A[x*n+y] for x in I)//len(I)
                for x in I:
                    Av[x*n+y] = p
        H = norm(Av) - norm(A)//2
        assert H == L * sum(Av[i] - L//2 for i in occ)
        assert norm(Av) <= norm(A)
        projections[P] = (Av, H)
    for P, (Av, H) in projections.items():
        k = len(P)
        loss = L * sum(Av[i] - L//2 for i in repeated)
        assert loss <= k*n*L*L
        other = L * sum(Av[i] - L//2 for i in heavy)
        assert 4*K*other <= n*n*L*L
        witnesses = defaultdict(lambda: [0]*(n*n))
        for I in P:
            for z in colors:
                indices = [i for i in kept if i//n in I and a[i] == z]
                if not indices:
                    continue
                m = len(indices)
                R = {i//n for i in indices}
                assert len(R) == m
                b = Counter(i%n for i in indices)
                assert max(b.values()) <= 4*K
                B = sum(v*v for v in b.values())
                for x in R:
                    for y in b:
                        witnesses[z][x*n+y] = b[y]*(L//m)
                count = sum(A[i//n*n + j%n] for i in indices for j in indices)
                assert 2*count <= L*(m*m + B)
                assert sum(Av[x*n+y]*witnesses[z][x*n+y]
                           for x in R for y in b) == L*sum(Av[i] for i in indices)
        W = [0]*(n*n)
        for Wz in witnesses.values():
            assert norm(Wz) <= 4*k*K*L*L
            W = [i + j for i, j in zip(W, Wz)]
        assert norm(W) <= n*len(colors)*L*L
        assert dot(diff(Av, A), W) >= H - loss - other - 2*K*k*len(colors)*L*L
        for Q, (Aq, Hq) in projections.items():
            if any(not any(set(J) <= set(I) for I in P) for J in Q):
                continue
            assert norm(diff(Aq, Av)) == Hq - H
            for Wz in witnesses.values():
                # Test the row projection after the split, including cases with no change.
                after = [0]*(n*n)
                for J in Q:
                    pieces = defaultdict(list)
                    for x in J:
                        pieces[tuple(Wz[x*n:x*n+n])].append(x)
                    assert len(pieces) <= 2
                    for part in pieces.values():
                        for y in range(n):
                            p = sum(A[x*n+y] for x in part)//len(part)
                            for x in part:
                                after[x*n+y] = p
                assert dot(diff(Aq, A), Wz) == dot(diff(Aq, after), Wz)
                assert norm(diff(after, Aq)) == norm(after) - norm(Aq)
    return len(repeated), len(heavy)


def check_graphs():
    """Compare full directed rectangles with cyclically ordered four-vertex tuples."""
    seen = 0
    for n in range(1, 7):
        pairs = list(combinations(range(n), 2))
        cycles = list(permutations(range(n), 4))
        for mask in range(1 << len(pairs)):
            A = [[False]*n for _ in range(n)]
            for i, (x, y) in enumerate(pairs):
                if mask >> i & 1:
                    A[x][y] = A[y][x] = True
            via_graph = {(x, y, u, v) for x, y, u, v in cycles
                         if A[x][y] and A[y][u] and A[u][v] and A[v][x]}
            via_table = set()
            for x, u in permutations(range(n), 2):
                common = [y for y in range(n) if A[x][y] and A[u][y]]
                via_table.update((x, y, u, v) for y, v in permutations(common, 2))
            assert via_graph == via_table
            assert sum(map(sum, A)) == 2*mask.bit_count()
            seen += 1
    print(f"Simple labeled graphs of orders 1 through 6: {seen}")


def run():
    parts = [((0, 1, 2),), ((0,), (1, 2)), ((1,), (0, 2)),
             ((2,), (0, 1)), ((0,), (1,), (2,))]
    seen = good = 0
    for a in words(9):
        seen += 1
        if rainbow(a, 3):
            audit(a, 3, parts)
            good += 1
    print(f"3 by 3: {seen} patterns, {good} rainbow, {len(parts)*good} partitions")
    a = [0]*81
    for x in range(5):
        a[x*9] = 1
    for x in range(5, 9):
        a[x*9+1] = 2
    for x, y, z in [(0, 2, 1), (1, 3, 2), (2, 4, 3), (3, 5, 3), (4, 6, 3),
                    (5, 5, 4), (6, 4, 4), (5, 7, 5), (7, 8, 5), (3, 8, 6),
                    (5, 3, 7)]:
        a[x*9+y] = z
    assert rainbow(a, 9)
    parts = [(tuple(range(9)),), ((0,), tuple(range(1, 9))),
             ((0,), (1, 2, 3, 4), (5, 6, 7, 8)), tuple((i,) for i in range(9))]
    for K, expected in [(1, (2, 4)), (2, (2, 0))]:
        losses = audit(a, 9, parts, K)
        assert losses == expected
        print(f"9 by 9: K={K}, repeated and heavy counts {losses}")
    check_graphs()


if __name__ == "__main__":
    run()
