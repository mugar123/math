"""Finite checks for notes/tournament-cycles.md. NumPy via tournament_spectrum.
Run python3 -B experiments/tournament_cycles.py from the root of the project.
"""
from collections import Counter
from itertools import product, combinations
import numpy as np
from tournament_spectrum import data


def chord_layouts(m):
    # Partial bijections of even positions to odd positions, ignoring adjacent ends.
    def visit(i, available, pairs):
        if i == 2*m:
            yield pairs
            return
        yield from visit(i+2, available, pairs)
        for j in sorted(available):
            if (i-j) % (2*m) not in [1, 2*m-1]:
                yield from visit(i+2, available-{j}, pairs+[(i, j)])
    yield from visit(0, set(range(1, 2*m, 2)), [])


def cross(e, f):
    a, b = sorted(e)
    u, v = f
    return (a < u < b) != (a < v < b)


def enumerate_chords():
    for m in range(2, 9):
        counts = Counter()
        for pairs in chord_layouts(m):
            counts["total"] += 1
            if any(cross(e, f) and any((x-y) % (2*m) in [1, 2*m-1]
                                      for x, y in product(e, f))
                   for e, f in combinations(pairs, 2)):
                counts["exception"] += 1
                continue
            assert m - len(pairs) >= 2
            counts["remaining"] += 1
            counts["sharp"] += (m-len(pairs) == 2)
        print("cycle length", 2*m, *[f"{a}={counts[a]}" for a in
                                    ("total", "exception", "remaining", "sharp")])


def edges(ys):
    return [(x, y, ys[x]) for x, y in combinations(range(len(ys)), 2)
            if ys[x] == ys[y]]


def components(r, es):
    # The edge index distinguishes parallel edges.
    inc = [[] for _ in range(r)]
    for k, (a, b, z) in enumerate(es):
        inc[a].append(k)
        inc[b].append(k)
    rem = set(range(r))
    while rem:
        u = min(rem, key=lambda x: (len(inc[x]), x))
        order, trail = [], []
        while u in rem:
            order.append(u)
            rem.remove(u)
            opts = [e for e in inc[u] if e not in trail]
            if not opts:
                break
            j = opts[0]
            trail.append(j)
            a, b, _ = es[j]
            u = a + b - u
        yield order, trail


def samples(name, h, choices):
    h = np.array(h, dtype=int)
    r, n = h.shape
    d = len(choices)
    counts = Counter()
    b = Counter()
    rep = Counter()
    for t in choices:
        b.update(set(range(n)) - set(t))
        rep.update(z for _, _, z in edges(t))
        assert np.all(h[:, t]+h[:, t].T == 2*np.diag(h[:, t].diagonal()))
    for y in range(n):
        assert (rep[y]-b[y])*n == d*(r-n)
    # Check the distribution of every ordered pair of rounds.
    for t, s in product(choices, repeat=2):
        te, se = edges(t), edges(s)
        es = te + se
        zset = sorted(set(t) & set(s))
        counts["R_t_and_B_s"] += len({z for _, _, z in te} - set(s))
        counts["B_t_and_B_s"] += n - len(set(t) | set(s))
        comps = list(components(r, es))
        cycles = 0
        for a, b1, label in es:
            assert [z for z in zset if h[a, z] != h[b1, z]] == (
                [label] if label in zset else [])
        for order, trail in comps:
            if len(trail) != len(order):
                assert len(trail)+1 == len(order)
                continue
            cycles += 1
            counts[f"cycles{len(order)}"] += 1
            pairs = {}
            for k, edge in enumerate(trail):
                label = es[edge][2]
                if label in zset:
                    pairs.setdefault(label, []).append(k)
            for y, p in pairs.items():
                assert len(p) == 2 and p[0] % 2 != p[1] % 2
                x, u = (min(es[trail[k]][:2]) for k in p)
                for z in zset:
                    if z != y:
                        assert (h[x, z] != h[u, z]) == (
                            z in pairs and cross(p, pairs[z]))
            if len(order) > 2 and all((p[0]-p[1]) % len(order)
                                      not in [1, len(order)-1] for p in pairs.values()):
                if len(order)//2-len(pairs) < 2:
                    assert any(cross(p, g) and any((x-y) % len(order) in [1,len(order)-1]
                                                   for x, y in product(p, g))
                               for p, g in combinations(pairs.values(), 2))
                    counts["required_crossing"] += 1
        assert len(comps) == r-len(es)+cycles
        # The comparison with the singular values is numerical only.
        if len(es) and zset:
            mat = np.array([h[a,zset]-h[b1,zset] for a,b1,z in es])
            assert np.max(np.sum(abs(mat), axis=0)) <= 4
            assert np.max(np.sum(abs(mat), axis=1)) <= 2
        for L in range(1, r+1):
            low = h.copy()
            pieces = 0
            for order, _ in comps:
                for j in range(0, len(order), L):
                    pieces += 1
                    for x in order[j:j+L]:
                        low[x,zset] = h[order[j],zset]
            assert L*(pieces - len(comps)) <= r
            assert np.linalg.norm(h-low, ord=2) <= np.sqrt(8)*L+1e-8
            assert np.linalg.matrix_rank(low, tol=1e-8) <= pieces+n-len(zset)
            assert sum(sv > 4*L+1e-8 for sv in np.linalg.svd(h, compute_uv=False)) <= (
                pieces+n-len(zset))
            counts["piece_tests"] += 1
    assert counts["B_t_and_B_s"] == sum(b[z]**2 for z in range(n))
    assert counts["R_t_and_B_s"] == sum(rep[z]*b[z] for z in range(n))
    print(name, "round pairs", d*d, *[f"{k}={counts[k]}" for k in sorted(counts)])


if __name__ == "__main__":
    enumerate_chords()
    for row in data():
        samples(*row)

