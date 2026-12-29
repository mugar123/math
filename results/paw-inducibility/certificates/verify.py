"""Independent exact verifier for the marked-triangle inequality, Python 3.9+.

Run from any directory. The optional argument is the directory of tri{k}.json.
Uses only the Python standard library. No previously computed flag tables.
"""

import json
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, lcm
from pathlib import Path
import sys


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def psd_rank(matrix):
    """Check det(I + tA) coefficientwise using traces of powers."""
    n = len(matrix)
    require(all(len(row) == n for row in matrix), "matrix is not square")
    require(all(list(row) == list(col) for row, col in zip(matrix, zip(*matrix))),
            "matrix is asymmetric")
    scale = lcm(*(x.denominator for row in matrix for x in row))
    a = [[int(x * scale) for x in row] for row in matrix]
    power = a
    traces = [None]
    elementary = [1]
    for k in range(1, n + 1):
        traces.append(sum(power[i][i] for i in range(n)))
        num = sum((-1)**(i-1) * elementary[k-i] * traces[i] for i in range(1, k+1))
        require(num % k == 0 and num >= 0, f"failed Newton check at {k}")
        elementary.append(num // k)
        if k != n:
            # A is symmetric, so its rows are also its columns.
            power = [[sum(x*y for x, y in zip(row, col)) for col in a] for row in power]
    return max(i for i, coeff in enumerate(elementary) if coeff)


def load(path, k):
    obj = json.loads(path.read_text(), parse_float=Q)
    require(obj["k"] == k and Q(obj["margin"]) == Q(1, 32), "wrong claim")
    matrices = [[[Q(x) for x in row] for row in m] for m in obj["matrices"]]
    dims = [5, 6, 6, 8] + [16]*4
    if k == 13:
        dims = [3, 5, 5, 6, 4, 6, 6, 8] + dims + [16]*4
    require([len(m) for m in matrices] == dims, "wrong dimensions")
    ranks = [psd_rank(m) for m in matrices]
    rows = [[Q(x) for x in row] for row in obj["transport"]]
    require([len(row) for row in rows] == [31]*(8 if k == 13 else 1), "bad transport")
    print(f"k={k} PSD ranks {ranks}")
    return matrices, rows


def encode(g, vertices):
    # Repeated positions are allowed. The diagonal is zero.
    return sum(g[x][y] << i for i, (x, y) in enumerate(combinations(vertices, 2)))


def graphs(n, marked):
    """Build the orbit partition, forcing the first marked vertices to be a clique."""
    inside = tuple(range(marked))
    outside = tuple(range(marked, n))
    orders = [p+q for p in permutations(inside) for q in permutations(outside)]
    pairs = list(combinations(range(n), 2))
    fixed = sum(1 << i for i, (_, y) in enumerate(pairs) if y < marked)
    canon, reps = {}, {}
    for mask in range(1 << len(pairs)):
        if mask & fixed != fixed or mask in canon:
            continue
        g = [[0]*n for _ in range(n)]
        for i, (x, y) in enumerate(pairs):
            g[x][y] = g[y][x] = (mask >> i) & 1
        orbit = {encode(g, order) for order in orders}
        require(min(orbit) == mask and orbit.isdisjoint(canon), "bad orbit")
        reps[mask] = g
        canon.update(dict.fromkeys(orbit, mask))
    require(len(canon) == 2**(comb(n, 2)-comb(marked, 2)), "incomplete enumeration")
    return canon, reps


def degrees(g, subset):
    return sorted(sum(g[x][y] for y in subset) for x in subset)


def ambient_data(g):
    # Count W and J from unlabelled induced subgraphs. Two successful
    # orderings per copy cancel the factor 1/2 in either definition.
    w = Q(sum(degrees(g, s) == [0, 1, 1, 2] for s in combinations(range(5), 4)), 5*24)
    j = Q(sum(degrees(g, s) == [0, 1, 1] for s in combinations(range(5), 3)), 10*6)
    flags = Counter()
    for x, u, v, h, l in permutations(range(5)):
        root = encode(g, (x, u, v))
        flags[0, root, encode(g, (x, h, l))] += 1
        if root in (1, 3, 7):
            flags[root, neighbours(g, h, (x, u, v)), neighbours(g, l, (x, u, v))] += 1
    return w, j, flags


def neighbours(g, x, triple):
    return sum(g[x][v] << i for i, v in enumerate(triple))


def feature(root, mask, block, r):
    if root == 0:
        u, v, w = [(mask >> i) & 1 for i in range(3)]
        b = 2*u*v - Q(u+v, 2) + Q(1, 8)
        a, c, d, f = b-r/4, Q(w, 2)-Q(1, 8)-b, Q((u+v)*w, 2)-u*v, u*v*w
        if block == 0:
            return a-f, c+Q(f, 2), d
        return (a, c, d, f) if block == 1 else (1, a, c, d, f)
    e = [int(i == mask) for i in range(8)]
    if root == 1:
        out = [e[2]-e[1], e[3], e[4]-e[0], e[5], e[6], e[7]]
        if block == 0:
            del out[1]
    elif root == 3:
        out = [e[2], e[3], e[4], e[5], e[6]-e[1], e[7]]
        if block == 0:
            out[0] += out[4]
            out[2] += out[4]
            del out[4]
    else:
        require(root == 7, "unknown root")
        out = e[1:-1] if block == 0 else e
    return out


def bern(i, n, z):
    return comb(n, i)*z**i*(1-z)**(n-i)


def ambient_values(k, z, mats, data):
    r = z/k
    products = Counter()
    for block in (range(3) if k == 13 else [2]):
        start = block*4 if k == 13 else 0
        for a, root in enumerate((0, 1, 3, 7)):
            m = mats[start+a]
            vectors = [feature(root, x, block, r) for x in range(8)]
            require(all(len(v) == len(m) for v in vectors), "wrong flag dimension")
            for i, u in enumerate(vectors):
                for j, v in enumerate(vectors):
                    form = sum(m[h][l]*s*t for h, s in enumerate(u) if s
                               for l, t in enumerate(v) if t)
                    products[root, i, j] += bern(block, 2, z)*form
    answer = {}
    for key, (w, j, flags) in data.items():
        correction = sum(products[f]*num for f, num in flags.items())/120
        answer[key] = (1-2*r)*((1-2*r)**2/64-r*r/32-w+r*j)-correction
    return answer


def marginal(g, subsets, canon):
    counts = Counter(canon[encode(g, s)] for s in subsets)
    return {mask: Q(c, sum(counts.values())) for mask, c in counts.items()}


def prepare(law, g, full, four, rooted):
    """For each placement count store the conditional distribution of the five-graph."""
    d = {}
    signed = [0]*31
    cterms = Counter()
    if law == 0:
        d[0] = {full[encode(g, range(5))]: Q(1)}
        plain = marginal(g, combinations(range(5), 4), four)
        signed[20:] = [-plain.get(t, 0) for t in sorted(set(four.values()))]
    elif law == 1:
        d[1] = {full[encode(g, range(5))]: Q(1)}
        marked = marginal(g, ((0,)+s for s in combinations(range(1, 5), 3)), rooted)
        signed[:20] = [-marked.get(t, 0) for t in sorted(set(rooted.values()))]
        plain = marginal(g, [range(1, 5)], four)
        signed[20:] = [plain.get(t, 0) for t in sorted(set(four.values()))]
    else:
        inside, outside = (0, 1, 2), (3, 4, 5)
        for i in range(2, 6):
            draws = (u+v for u in product(inside, repeat=i)
                     for v in combinations(outside, 5-i))
            d[i] = marginal(g, draws, full)
        marked = marginal(g, ((x,)+outside for x in inside), rooted)
        signed[:20] = [marked.get(t, 0) for t in sorted(set(rooted.values()))]
        for triangle in permutations(inside):
            for x, y, w in permutations(outside):
                a = neighbours(g, x, triangle)
                if a in (0, 1, 3, 7):
                    b = neighbours(g, y, triangle)+8*g[x][y]
                    c = neighbours(g, w, triangle)+8*g[x][w]
                    cterms[(0, 1, 3, 7).index(a), b, c] += 1
    require(all(sum(probs.values()) == 1 for probs in d.values()), "bad conditional law")
    require(sum(signed) == (-1, 0, 1)[law] and len(signed) == 31, "bad transfer")
    return d, signed, cterms


def evaluate(k, z, mats, rows, data, types):
    r = z/k
    ambient = ambient_values(k, z, mats, data)
    weights = [bern(i, 5, 3*r) for i in range(6)]
    vec = [sum(bern(i, len(rows)-1, z)*row[t] for i, row in enumerate(rows))
           for t in range(31)]
    out = {}
    for ident, (d, signed, cterms) in types.items():
        val = sum(weights[i]*sum(prob*ambient[key] for key, prob in probs.items())
                  for i, probs in d.items())
        extra = sum(v*x for v, x in zip(vec, signed))
        for (a, b, c), mult in cterms.items():
            entry = ((1-z)*mats[12+a][b][c]+z*mats[16+a][b][c]
                     if k == 13 else mats[4+a][b][c])
            extra += Q(mult, 36)*entry
        out[ident] = val-r*r*extra
    return out


def lagrange(i):
    """Coefficients of the ith Lagrange basis polynomial on 0,1,...,9."""
    p = [Q(1)]
    for j in range(10):
        if j != i:
            p = [(a-j*b)/(i-j) for a, b in zip([0]+p, p+[0])]
    return p


def verify(k, directory, data, types):
    mats, rows = load(directory/f"tri{k}.json", k)
    end = evaluate(k, Q(1), mats, rows, data, types)
    if k < 13:
        columns = [end]
    else:
        # If D(z) = sum_i c_i b_{i,9}(z), the coefficient of t^i
        # in (1+t)^9 D(t/(1+t)) is binom(9,i) c_i.
        values = [evaluate(k, Q(t, 1+t), mats, rows, data, types) for t in range(11)]
        basis = [lagrange(t) for t in range(10)]
        columns = []
        for j in range(10):
            columns.append({h: sum((1+t)**9*values[t][h]*basis[t][j] for t in range(10))
                            / comb(9, j) for h in types})
        require(columns[9] == end, "leading coefficient did not match z=1")
        for h in types:
            require(sum(comb(9, j)*10**j*columns[j][h] for j in range(10))
                    == 11**9*values[10][h], f"t=10 interpolation mismatch {h}")
    for j, column in enumerate(columns):
        minimum = min(column.values())
        zeros = list(column.values()).count(0)
        arg = min(column, key=column.get)
        require(minimum >= 0 and (minimum > 0 or (k == 13 and j < 2)),
                f"bad residual k={k} j={j} at {arg}: {minimum}")
        print(f"  {'b'+str(j) if k == 13 else 'z=1'} min={minimum} at {arg}, zeros={zeros}")


def main():
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    four, plain_reps = graphs(4, 0)
    rooted, root_reps = graphs(4, 1)
    full, graphs0 = graphs(5, 0)
    _, graphs1 = graphs(5, 1)
    _, graphs2 = graphs(6, 3)
    require(list(map(len, (plain_reps, root_reps, graphs0, graphs1, graphs2)))
            == [11, 20, 34, 90, 220], "wrong type counts")
    data = {key: ambient_data(g) for key, g in graphs0.items()}
    types = {(i, key): prepare(i, g, full, four, rooted)
             for i, reps in enumerate((graphs0, graphs1, graphs2)) for key, g in reps.items()}
    for k in (11, 12, 13):
        verify(k, folder, data, types)
    print("PASS: 36 PSD matrices and 4128 residual entries")


if __name__ == "__main__":
    main()
