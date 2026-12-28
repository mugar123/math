"""Independent integer checks for the review of the tournament and probe notes.

Run python3 -B review/cycles-check.py from the repository root.
Only the stored six-vertex witness and the standard library are used.
"""
from collections import Counter
from itertools import combinations, product
import json
from math import comb, factorial, gcd
from pathlib import Path


def layouts(m):
    n = 2*m
    # Forbidden edges are a 2m-cycle. Inclusion-exclusion over its j-matchings
    # counts all partial bijections, including ones with adjacent crossings.
    total = sum((-1)**j * (n * comb(n-j, j) // (n-j)) *
                sum(comb(m-j, u)**2 * factorial(u) for u in range(m-j+1))
                for j in range(m+1))
    # Distances to partners in cyclic order must strictly decrease on
    # adjacent paired positions. Unpaired positions reset this test.
    distance = [-1]*n
    counts = Counter()

    def visit(i, pairs):
        while i < n and distance[i] != -1:
            i += 1
        if i == n:
            counts[m-pairs] += 1
            return
        distance[i] = 0
        visit(i+1, pairs)
        for j in range(i+3, min(n, i+n-2), 2):
            if distance[j] != -1:
                continue
            distance[i], distance[j] = j-i, n-(j-i)
            if all((distance[k-1] <= 0 or distance[k-1] > distance[k])
                   and distance[(k+1) % n] < distance[k] for k in (i, j)):
                visit(i+1, pairs+1)
            distance[j] = -1
        distance[i] = -1

    visit(0, 0)
    assert min(counts) == 2 and counts.total() <= total
    print("length", n, "all", total, "admissible", counts.total(), "sharp", counts[2])


def dot(u, v):
    return sum(a*b for a, b in zip(u, v, strict=True))


def above(a, threshold_squared=0):
    """Positive inertia of A A^T - threshold_squared I by integer congruence."""
    g = [[dot(x, y) - (i == j)*threshold_squared for j, y in enumerate(a)]
         for i, x in enumerate(a)]
    positive = 0
    while any(map(any, g)):
        e = range(len(g))
        p = next((i for i in e if g[i][i]), None)
        if p is None:  # change one basis vector to a sum to obtain a pivot
            p, q = next((i, j) for i in e for j in e if g[i][j])
            for i in e:
                g[p][i] += g[q][i]
            for i in e:
                g[i][p] += g[i][q]
        d = g[p][p]
        assert d
        positive += d > 0
        rest = [i for i in e if i != p]
        g = [[abs(d)*g[i][j] - (1 if d > 0 else -1)*g[i][p]*g[p][j]
              for j in rest] for i in rest]
        scale = gcd(*(x for row in g for x in row))
        if scale > 1:
            g = [[x//scale for x in row] for row in g]
    return positive


def spectrum(h, rounds):
    # These witnesses have mutually orthogonal directions up to sign.
    # The left and right spectral projections therefore have rational entries.
    r, n = len(h), len(h[0])
    groups = {}
    for i, row in enumerate(h):
        u = tuple(x*row[0] for x in row)
        groups.setdefault(u, []).append(i)
    assert all(dot(u, v) == 0 for u, v in combinations(groups, 2))
    for t4 in (2, 4, 7, 8, 9, 12, 16, 20):  # M=t4/4, also test exact equality at 2
        p = [[0]*r for _ in range(r)]  # n times the left projection
        q = [[0]*n for _ in range(n)]  # n times the right projection
        rank = 0
        for u, ids in groups.items():
            if 16*n*len(ids) <= t4**2:
                continue
            rank += 1
            assert n % len(ids) == 0
            for i, j in product(ids, repeat=2):
                p[i][j] = h[i][0]*h[j][0]*(n//len(ids))
            for y, z in product(range(n), repeat=2):
                q[y][z] += u[y]*u[z]
        assert rank == above([[4*x for x in row] for row in h], t4*t4)
        gap = diag = trace = 0
        for t in rounds:
            # B12 and B21 in ambient coordinates, scaled by n^2.
            x2 = y2 = 0
            for y in range(n):
                qw = [q[y][z] for z in t]
                for j in range(r):
                    wp = sum(p[j][i] for i in range(r) if t[i] == y)
                    qwp = dot(qw, p[j])
                    x2 += (n*qw[j]-qwp)**2
                    y2 += (n*wp-qwp)**2
            # sqrt(x2) <= sqrt(y2) + 2 n^2 sqrt(rank)/M
            z = 64*n**4*rank
            assert max(0, t4*t4*(x2-y2)-z)**2 <= 4*t4*t4*y2*z
            gap += x2-y2
            trace += sum(p[i][j] for i in range(r) for j in range(r)
                         if i != j and t[i] == t[j])
            f = [[h[i][t[j]]*bool(p[i][i]) + h[j][t[i]]*bool(p[j][j])
                  for j in range(r)] for i in range(r)]  # twice F
            assert above(f) <= 2*rank
            assert above([[10*x for x in row] for row in f], (20+7*t4)**2) == 0
            diag += sum(h[i][t[i]]*f[i][i] for i in range(r))
        assert gap == n**3*((r-n)*rank*len(rounds)-trace)
        assert diag == 2*len(rounds)*sum(bool(p[i][i]) for i in range(r))
        assert 8*diag >= len(rounds)*(16*r-t4*t4)
    return 8*len(rounds)


def audit_law(name, h, rounds):
    r, n, k = len(h), len(h[0]), len(rounds)
    assert all(n*col.count(y) == k for col in zip(*rounds) for y in range(n))
    joint = Counter()
    matches = {}
    for t in rounds:
        assert max(Counter(t).values()) <= 2
        assert all(h[i][t[j]] == -h[j][t[i]] for i, j in combinations(range(r), 2))
        matches[t] = {}
        for i, j in combinations(range(r), 2):
            if t[i] == t[j]:
                assert {y for y in t if h[i][y] != h[j][y]} == {t[i]}
                matches[t][i], matches[t][j] = j, i
                joint[i, j] += 1
            d = sum(x != y for x, y in zip(h[i], h[j]))
            assert sum(row[t[i]] != row[t[j]] for row in h) <= 2*d+2
    counts = Counter()
    left, right = Counter(), Counter()
    for t, s in product(rounds, repeat=2):
        diff = len(set(range(n)) - set(t) - set(s))
        counts["BB"] += diff
        counts["RB"] += sum(t.count(y) == 2 and y not in s for y in range(n))
        zset = set(t) & set(s)
        free = set(range(r))
        parts, cycles = [], 0
        # Alternate partner maps, starting at an end of a path if available.
        while free:
            i = min(free, key=lambda x: (int(x in matches[t])+int(x in matches[s]), x))
            a, b = (s, t) if i not in matches[t] else (t, s)
            path, marks = [], []
            while i in free:
                free.remove(i)
                path.append(i)
                if i not in matches[a]:
                    break
                marks.append(a[i])
                i = matches[a][i]
                a, b = b, a
            parts.append(path)
            if len(marks) < len(path):
                assert len(marks)+1 == len(path)
                continue
            assert i == path[0] and len(path) % 2 == 0
            cycles += 1
            counts[len(path)] += 1
            if len(path) == 2:
                continue
            chords = set(marks) & zset
            assert all(marks[::2].count(y) == marks[1::2].count(y) == 1 for y in chords)
            adjacent = any(marks[j] == marks[j-1] for j in range(len(path)))
            bad = False
            for y in chords:
                j, u = 2*marks[::2].index(y), 2*marks[1::2].index(y)+1
                ix, iy = min(path[j], path[j+1]), min(path[u], path[(u+1) % len(path)])
                opposite = {z for z in zset if h[ix][z] != h[iy][z]} - {y}
                lo, hi = sorted((j, u))
                assert opposite == {z for z in chords if marks[lo+1:hi].count(z) == 1}
                assert len(opposite) <= len(path)
                candidates = opposite & {marks[j-1], marks[j+1]}
                if candidates:
                    z = min(candidates)
                    assert any(t[v] == y and s[v] == z for v in range(r))
                    left[t, y, z] += 1
                    right[s, y, z] += 1
                    bad = True
            if not adjacent and len(path)//2-len(chords) < 2:
                assert bad
                counts["forced"] += 1
        assert len(parts) == r-(len(matches[t])+len(matches[s]))//2+cycles
        for width in range(1, r+1):
            pieces = [p[j:j+width] for p in parts for j in range(0, len(p), width)]
            low = [row[:] for row in h]
            for piece in pieces:
                # Last row as representative, as a check of direction independence.
                for i, y in product(piece, zset):
                    low[i][y] = h[piece[-1]][y]
            error = [[v-w for v, w in zip(row, copy)] for row, copy in zip(h, low)]
            assert above(error, 8*width**2) == 0
            assert above(h, 16*width**2) <= above(low) <= len(pieces)+n-len(zset)
            assert width*(r-above(h, 16*width**2)-diff+cycles+2*(n-r)) >= -r
            counts["pieces"] += 1
    assert all(n*v <= 2*k for v in (*left.values(), *right.values()))
    assert counts[2] == sum(p*p for p in joint.values())
    omissions = [sum(y not in t for t in rounds) for y in range(n)]
    assert counts["BB"] == sum(b*b for b in omissions)
    assert n*(counts["RB"]-counts["BB"]) == (r-n)*k*sum(omissions)
    print(name, "round pairs", k*k, "spectrum", spectrum(h, rounds),
          "pieces", counts["pieces"], "cycles 2/6", counts[2], counts[6],
          "forced", counts["forced"], "triangles", left.total(),
          "BB/RB", counts["BB"], counts["RB"])


def laws():
    data = json.loads((Path(__file__).resolve().parents[1]/"outputs/tournament6.json").read_text())
    masks = sorted({y for t in data["rounds"] for y in t})
    for r in range(3, 7):
        h = [[1 if mask & (1 << i) else -1 for mask in masks] for i in range(r)]
        rounds = [tuple(masks.index(y) for y in t[:r]) for t in data["rounds"]]
        audit_law(f"witness-{r}", h, rounds)
    # Distinct labels with identical columns. Now some singular values exceed 4.
    audit_law("tripled-6", [row*3 for row in h],
              [tuple(y+4*j for y in t) for t in rounds for j in range(3)])
    h = [[1 if y & (1 << i) else -1 for y in range(8)] for i in range(3)]
    rounds = [t for t in product(range(8), repeat=3)
              if len({h[i][t[i]] for i in range(3)}) == 1
              and all(h[i][t[j]] != h[j][t[i]] for i, j in combinations(range(3), 2))]
    assert len(rounds) == 16
    audit_law("all-3", h, rounds)


def probes(perms, a, b, delete=False):
    n = len(perms[0])
    assert all(set(p) == set(range(n)) for p in perms)
    tab = {(x, y): i for i, p in enumerate(perms) for x, y in enumerate(p)
           if not delete or (x+y+i) % 3}
    if not delete:
        assert len(tab) == n*len(perms)
    for (x, y), i in tab.items():
        for j, p in enumerate(perms):
            assert ((p.index(y), p[x]) in tab) == (i == j)
    if n == 10 and not delete:
        for k, (rows, cols) in enumerate([((0, 3), (5, 8)), ((2, 3), (5, 9))]):
            quad = []
            for i, y in product(rows, cols):
                u = perms[i].index(y)
                assert (0, y) not in tab and u != 0
                quad.append((u, tab[u, perms[i][0]])[k])
            assert quad[0] == quad[3]
            print("derived", k, quad)

    # Work with unordered subsets and restore the ordering only at the end.
    points = 0
    for xx in combinations(range(n), a):
        for yy in combinations(range(n), b):
            active = {(x, y): tab[x, y] for x, y in product(xx, yy) if (x, y) in tab}
            colors = Counter(active.values())
            for root, i in active.items():
                if colors[i] != 1:
                    continue
                p = perms[i]
                after = {(x, y): tab[p.index(y), p[x]] for x, y in product(xx, yy)
                         if (p.index(y), p[x]) in tab}
                assert active.keys() & after.keys() == {root}
                assert after[root] == i and list(after.values()).count(i) == 1
                points += 1
    # First sample extra rows, then explicitly avoid their forbidden columns.
    # This hypergeometric count avoids alternating sums.
    predicted = sum(s*comb(s-1, j)*comb(n-s, a-1-j)*comb(n-1-j, b-1)
                    for s in Counter(tab.values()).values() for j in range(a))
    assert points == predicted
    print("probe", n, len(tab), (a, b), "subset marks", points,
          "per slot", points*factorial(a-1)*factorial(b-1))


if __name__ == "__main__":
    for size in range(2, 10):
        layouts(size)
    laws()
    board = [tuple(map(int, row)) for row in
             ("0123456789", "1876532904", "2754109368", "3249680571")]
    probes(board, 2, 3)
    probes(board, 3, 2, delete=True)
    probes([tuple((i+t) % 7 for i in range(7)) for t in (0, 1, 3)], 3, 3)
