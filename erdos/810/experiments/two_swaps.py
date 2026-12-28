"""Exact checks for the four swaps, the Latin domains and the box identity."""
from collections import Counter
from itertools import product, permutations
from math import prod
from random import Random


def value(track, symbols, forward):
    a, b = track, 1
    for z in symbols:
        if forward:
            a, b = (z * a + (z**3 + 1) * b, a + z**2 * b)
        else:
            a, b = (-z**2 * a + (z**3 + 1) * b, a - z * b)
        forward = not forward
    return a, b


def certificate():
    # Use exact interpolation in one symbol of degree at most three.
    start = (-2, -1, -1, 0)
    symbols = [0, -1, 0, 1]
    matrix = []
    for i, t in enumerate(start):
        row = []
        a, b = value(t, symbols, i % 2 == 0)
        for j in range(4):
            numerator = 0
            for shift, weight in [(-2, 1), (-1, -8), (1, 8), (2, -1)]:
                varied = symbols.copy()
                varied[j] += shift
                f, g = value(t, varied, i % 2 == 0)
                numerator += weight * (b*f - a*g)
            assert numerator % 12 == 0
            row.append(numerator // 12)
        matrix.append(row)
    det = 0
    for p in permutations(range(4)):
        inv = sum(p[i] > p[j] for i in range(4) for j in range(i+1, 4))
        det += (-1)**inv * prod(M[k] for M, k in zip(matrix, p))
    assert det == -1
    print("Integer J by interpolation", matrix)
    print("Determinant", det)


def field(q):
    F = range(q)
    if q in (4, 8):
        poly = {4: 0b111, 8: 0b1011}[q]

        def mul(a, b):
            c = 0
            while b:
                if b & 1:
                    c ^= a
                a <<= 1
                if a & q:
                    a ^= poly
                b >>= 1
            return c

        return (lambda *args: xor_sum(args)), mul, (lambda x: x)
    return (lambda *args: sum(args) % q), (lambda a, b: (a*b) % q), (lambda a: -a % q)


def xor_sum(values):
    out = 0
    for t in values:
        out ^= t
    return out


def latin(q):
    F = range(q)
    add, mul, neg = field(q)
    inv = {a: next(b for b in F if mul(a, b) == 1) for a in range(1, q)}
    cell = {}
    symbols = [[] for _ in F]
    for x, z in product(F, repeat=2):
        a = add(x, mul(z, z))
        if a == 0:
            continue
        if any(add(mul(a, mul(w, w)), neg(w), mul(x, a), neg(z)) == 0 for w in F):
            continue
        y = add(z, inv[a])
        assert (x, y) not in cell
        cell[x, y] = z
        symbols[z].append((x, y))
    for matches in symbols:
        for i in (0, 1):
            assert len({match[i] for match in matches}) == len(matches)
    return symbols


def swap_graph(symbols):
    # We retain parallel edges arising from distinct labels.
    adjacency = {}
    for matches in symbols:
        swaps = [((x, y), (u, t)) for (x, t), (u, y) in product(matches, repeat=2)]
        for (a, b), (c, d) in product(swaps, repeat=2):
            adjacency.setdefault((a, c), []).append((b, d))
    assert all(v in adjacency and u in adjacency[v] for u in adjacency for v in adjacency[u])
    return adjacency


def check_box(q, symbols, graph):
    rng = Random(260004 + q)
    cells = list(product(range(q), repeat=2))

    def F(A, point):
        ((a, b), (c, d)) = point
        return A[a, b] * A[a, d] * A[c, b] * A[c, d]

    for _ in range(12):
        B, C, D, E = [{w: rng.randint(-1, 1) for w in cells} for _ in range(4)]
        lam = 0
        box = 0
        for z, P in enumerate(symbols):
            for (x, t), (u, y) in product(P, repeat=2):
                lam += B[x, y] * C[u, t] * D[x, z] * E[u, z]
            for (x, t), (xp, tp) in product(P, repeat=2):
                r = sum(B[x, y] * C[u, t] * B[xp, y] * C[u, tp] for u, y in P)
                box += r*r
        lhs = sum(F(B, k) * sum(F(C, v) for v in vs) for k, vs in graph.items())
        assert box == lhs
        assert lam**4 <= q**7 * lhs


def count(symbols):
    q = len(symbols)
    adjacency = swap_graph(symbols)
    check_box(q, symbols, adjacency)
    paths = fibres = max_mult = 0
    for u in adjacency:
        data = Counter({u: 1})
        for _ in range(4):
            out = Counter()
            for v, n in data.items():
                for w in adjacency[v]:
                    out[w] += n
            data = out
        paths += sum(data.values())
        fibres += len(data)
        max_mult = max(max_mult, max(data.values()))
    # Count by words instead. The two starting cells are then independent.
    total = 0
    rz = [{(a, d): (c, b) for (a, b), (c, d) in product(P, repeat=2)} for P in symbols]
    for first, second, third, fourth in product(rz, repeat=4):
        size = sum(1 for u in first.values() if u in second and second[u] in third
                   and third[second[u]] in fourth)
        total += size*size
    assert paths == total
    print(q, sum(map(len, symbols)), paths, fibres, max_mult)


if __name__ == "__main__":
    certificate()
    print("q cells four_step_paths nonempty_endpoint_fibres maximum_multiplicity")
    for order in [2, 3, 4, 5, 7, 8, 11, 13]:
        count(latin(order))
    print("12 signed box checks per order and both path counts agree.")

