"""Finite audit of the variational rainbow-table argument, using Python 3.10+.

Run python3 -B review/variational-check.py. No solver or external inputs.
All comparisons use integers or fractions, including the optimizer examples.
"""

from collections import Counter, defaultdict
from fractions import Fraction as R
from itertools import combinations, permutations, product
from math import isqrt

if not __debug__:
    raise RuntimeError("Enable assertions for this check")

stats = Counter()
half = R(1, 2)


def colourings(k, palette=0):
    """0 is blank. Positive entries name colours in order of first use."""
    if k == 0:
        yield ()
    else:
        for i in range(palette + 2):
            for rest in colourings(k - 1, max(palette, i)):
                yield (i,) + rest


def legal(cells):
    return not all(cells) or len(set(cells)) == 4


def graphs():
    edges = list(combinations(range(4), 2))
    for labels in colourings(6):
        a = dict(zip(edges, labels))
        a.update({(y, x): v for (x, y), v in zip(edges, labels)})
        a.update({(x, x): 0 for x in range(4)})
        cyclic = all(legal((a[w, x], a[x, y], a[y, z], a[z, w]))
                     for w, x, y, z in permutations(range(4)))
        rect = all(legal((a[w, y], a[w, z], a[x, y], a[x, z]))
                   for (w, x), (y, z) in product(edges, repeat=2))
        assert cyclic == rect
        assert sum(bool(v) for v in a.values()) == 2 * sum(map(bool, labels))
        stats['K4 masks and edge partitions with at most 4 colours'] += int(max(labels) <= 4)
        stats['K4 masks and edge partitions with any palette'] += 1
        if cyclic and max(labels) <= 4 and labels.count(0) == 1:
            stats['legal 4-coloured cycles with a chord'] += 1
        if cyclic and all(labels):
            assert max(labels) == 6
            stats['legal full K4 colourings'] += 1


def arbitrary_tables():
    pairs = list(combinations(range(3), 2))
    rectangles = [(3*x+y, 3*x+v, 3*u+y, 3*u+v)
                  for (x, u), (y, v) in product(pairs, repeat=2)]
    for table in colourings(9):
        stats['3 by 3 partial tables up to colour relabelling'] += 1
        if not all(legal([table[i] for i in r]) for r in rectangles):
            continue
        stats['legal 3 by 3 tables'] += 1
        marks = [(i//3, i%3, z) for i, z in enumerate(table) if z]
        row = Counter((x, z) for x, y, z in marks)
        col = Counter((y, z) for x, y, z in marks)
        for c in (row, col):
            assert sum(v*(v-1) for v in c.values()) <= 3*2
            assert sum(v*v for v in c.values()) <= 18
        for d in (1, 2, 3):
            new, rr, cc = [0]*9, Counter(), Counter()
            for x, y, z in marks:
                if max(row[x, z], col[y, z]) <= d:
                    rr[x, z] += 1
                    cc[y, z] += 1
                    new[3*x+y] = (z, rr[x, z], cc[y, z])
            assert (len(marks)-sum(map(bool, new)))*d <= 36
            assert len(set(new) - {0}) <= max(table)*d*d
            for i in range(3):
                for line in (new[3*i:3*i+3], new[i::3]):
                    assert len(set(line) - {0}) == sum(map(bool, line))
            assert all(legal([new[i] for i in r]) for r in rectangles)
            stats['multiplicity filters and recolourings'] += 1


def sqroot(r):
    root = R(isqrt(r.numerator), isqrt(r.denominator))
    assert root * root == r
    return root


def example():
    """Disjoint blocks. Only colour 1 repeats, even across blocks.
    Nine diagonal marks support a regular tournament on each first 9-square.
    Later rows fill those columns. Three auxiliary columns vary the excess.
    """
    t, blocks, parts = {}, [], []
    for side in (4, 5, 7):
        start = sum(map(len, blocks))
        I = tuple(range(start, start+side*side))
        blocks.append(I)
        children = [I[:9]]
        j = 9
        while j < len(I):
            w = isqrt(len(I)-j)**2
            children.append(I[j:j+w])
            j += w
        parts.append(children)
        for i, x in enumerate(I):
            for j, y in enumerate(I[:12]):
                full = ((i >= 9 or (j-i) % 9 <= 4) if j < 9
                        else (i < (len(I)//2, len(I), len(I)//2+2)[j-9]))
                if full:
                    t[x, y] = 1 if i == j < 9 else 2+len(t)
    common = [(x, y) for (x, y), z in t.items() if z == 1]
    for (x, y), (u, v) in combinations(common, 2):
        assert x != u and y != v and ((x, v) not in t or (u, y) not in t)
    assert len(set(t.values())) == len(t)-len(common)+1
    return t, blocks, parts


class Block:
    def __init__(self, table, I):
        self.rows = I
        self.n = len(I)
        self.marks = defaultdict(list)
        counts = Counter()
        for (x, y), z in table.items():
            if x in I:
                counts[y] += 1
                self.marks[z].append((x, y))
        self.p = defaultdict(R, {y: R(k, self.n) for y, k in counts.items()})

    def roots(self, q):
        return {z: sqroot(sum(q.get(y, R(0))**4 for x, y in marks)/self.n)
                for z, marks in self.marks.items()}

    def optimize(self, a):
        # On this family all columns hit by one colour have the same q.
        # The cost then agrees with its supporting separable quadratic
        # sum_y q_y^2 sum_z X_zy / sqrt(sum_j X_zj), by Cauchy.
        lam = Counter()
        for marks in self.marks.values():
            for x, y in marks:
                lam[y] += 1 / sqroot(R(len(marks)*self.n))
        self.t = {y: max(p-half-a, R(0)) for y, p in self.p.items()}
        self.q = {y: t*t/lam[y] if t else R(0) for y, t in self.t.items()}
        self.m = {y: t*t*self.q[y] for y, t in self.t.items()}
        self.root = self.roots(self.q)
        self.f = sum(self.m.values())
        assert all(0 <= v <= 1 for v in self.q.values())
        assert self.f == sum(self.root.values())
        self.w = defaultdict(dict)
        mass = Counter()
        for z, marks in self.marks.items():
            if not self.root[z]:
                assert all(self.q[y] == 0 for x, y in marks)
                stats['zero costs at a colour'] += 1
                continue
            for x, y in marks:
                w = self.q[y]**4 / self.root[z]
                self.w[z][x, y] = w
                mass[y] += w
            assert sum(self.w[z].values()) == self.n*self.root[z]
        assert all(mass[y] == self.n*m for y, m in self.m.items())
        stats['exact block optima'] += 1
        return self.n*self.f


def mean(table, part, y):
    return R(sum((x, y) in table for x in part), len(part))


def binary(table, old, Q, eta):
    """Use one global indicator for colour 1. Integrate every interval."""
    data, levels, W = [], {R(0), R(1)}, Counter()
    for I, w in old:
        row = {x: v for (x, y), v in w.items()}
        col = {y: v for (x, y), v in w.items()}
        M = sum(w.values())
        levels.update(eta*r for r in row.values())
        assert max(levels) == 1
        data.append((row, col, M))
        for x, r in row.items():
            for y, c in col.items():
                W[x, y] = r*c/M
    if not W:
        return
    original = {x: J.rows for J in Q for x in J.rows}
    def pairing(V):
        return sum((mean(table, original[x], y)-int((x, y) in table))*v
                   for (x, y), v in V.items())
    combined, best = Counter(), R(0)
    for lo, hi in zip(sorted(levels), sorted(levels)[1:]):
        V, bit = {}, set()
        for row, col, M in data:
            for x, r in row.items():
                if lo < eta*r:
                    bit.add(x)
                    for y, c in col.items():
                        V[x, y] = c/(eta*M)
                        combined[x, y] += (hi-lo)*V[x, y]
        if not V:
            continue
        parts = [tuple(x for x in J.rows if (x in bit) == flag)
                 for J in Q for flag in (True, False)]
        refined = {x: L for L in parts for x in L}
        norm = sum(v*v for v in V.values())
        assert norm <= 64*len(old)/eta**4
        corr = pairing(V)
        assert corr == sum((mean(table, original[x], y)-mean(table, refined[x], y))*v
                           for (x, y), v in V.items())
        gain = dist = R(0)
        for J in Q:
            for x in J.rows:
                for y, p in J.p.items():
                    r = mean(table, refined[x], y)
                    gain += r*r-p*p
                    dist += (p-r)**2
        assert gain == dist and corr*corr <= gain*norm
        stats['binary splits with positive pairing'] += int(corr > 0)
        stats['nonzero binary layers'] += 1
        best = max(best, corr)
    assert W == combined and best >= pairing(W)
    if len(Q) == 3:
        assert pairing(W) > 0


def refinement(table, P, groups, a, F, eta):
    # All totals in this function are unnormalized. F is n^2 F_a(P).
    Q = [J for children in groups for J in children]
    delta = sum(J.optimize(a) for J in Q)-F
    gap = drift = clipped = eligible = retained = tiny = weak = R(0)
    pairing_change = R(0)
    old = []
    for I, children in zip(P, groups):
        active = {y for y, p in I.p.items() if a < p-half < 16*a}
        eligible += I.n*sum(I.m[y] for y in active)
        killed = set()
        trial = 0
        terms = 0
        for J in children:
            roots = J.roots(I.q)
            reward = 0
            for y, p in I.p.items():
                d = J.p.get(y, R(0))-p
                t, q = I.t[y], I.q[y]
                shifted = max(R(0), p+d-half-a)
                reward += 2*q*shifted**2
                D = shifted**2-t*t-2*t*d
                assert D >= 0
                if t:
                    assert D >= abs(d)*min(t, abs(d))
                terms += 2*J.n*q*D
                if y in active:
                    drift += J.n*I.m[y]*abs(d)
            val = reward-sum(roots.values())
            assert val <= J.f
            trial += J.n*val
            for z, r in I.root.items():
                s = roots.get(z, R(0))
                if not r:
                    assert not s
                    continue
                penalty = (s-r)**2/(2*r)
                terms += J.n*penalty
                if s > 2*r:
                    assert s*s/r <= 8*penalty
                    clipped += J.n*s*s/r
                    killed.update(J.marks[z])
                    stats['clipped child colours'] += 1
        assert trial-I.n*I.f == terms
        gap += terms
        W = Counter()
        target = total = R(0)
        for z, original in I.w.items():
            r = I.root[z]
            if r < eta:
                tiny += I.n*r
                stats['positive colours below the tiny threshold'] += 1
                continue
            w = {e: v for e, v in original.items() if e[1] in active and e not in killed}
            M = sum(w.values())
            if M < I.n*r/64:
                weak += M
                continue
            assert M >= I.n*eta/64 and max(w.values()) <= 1/eta
            if z == 1:
                old.append((I, w))
            retained += M
            total += M
            target += sum(I.p[y]*v for (x, y), v in w.items())
            row = {x: v for (x, y), v in w.items()}
            col = {y: v for (x, y), v in w.items()}
            assert len(row) == len(col) == len(w)
            pair = 0
            for x, rx in row.items():
                for y, cy in col.items():
                    W[x, y] += rx*cy/M
                    if (x, y) in table:
                        pair += rx*cy
            assert 2*pair <= M*M+sum(v*v for v in w.values()) <= M*M+M/eta
            for J in children:
                assert sum(row.get(x, 0) for x in J.rows) <= 4*J.n*r
            stats['retained colour blocks'] += 1
        assert sum(W.values()) == total
        assert sum(I.p[y]*v for (x, y), v in W.items()) == target >= (half+a)*total
        pairing_change += abs(sum((J.p.get(y, 0)-I.p[y])*W[x, y]
                                  for J in children for x in J.rows for y in I.p))
        for J in children:
            for y in I.p:
                proj = sum(W[x, y] for x in J.rows)/R(J.n)
                assert 0 <= proj <= 256*I.m[y]
                assert y in active or proj == 0
    assert 0 <= gap <= delta and clipped <= 8*delta
    assert pairing_change <= 256*drift
    assert max(0, drift-8*a*delta)**2 <= 128*a*a*F*delta
    assert 8*eligible >= F and 64*weak <= F and 64*tiny <= F
    assert retained >= eligible-tiny-clipped-weak
    if delta*2**42 < F:
        assert 16*retained >= F
    binary(table, old, Q, eta)
    stats['exact refinement comparisons'] += 1


def variational():
    table, rows, splits = example()
    n = sum(map(len, rows))
    C, K = (len(set(table.values()))+n-1)//n, 64
    eta = R(1, 32*C*K**5*64*C)
    P = [Block(table, I) for I in rows]
    values = {a: sum(I.optimize(a) for I in P) for a in
              [R(2**j, 2*K) for j in range(7)]}
    a = max(values, key=lambda x: x*values[x])
    F = sum(I.optimize(a) for I in P)
    assert F > 0 and 2*values[2*a] <= F
    print(f'Exact test table n={n}, C={C}, K={K}, maximizing scale={a}')
    for split in product((False, True), repeat=len(P)):
        groups = [[Block(table, J) for J in (child if flag else [I])]
                  for flag, I, child in zip(split, rows, splits)]
        refinement(table, P, groups, a, F, eta)


def tiny_example():
    # One column is just over the active threshold. Seven full columns
    # supply a positive initial potential even after the tiny costs are cut.
    n, C, K = 64, 8, 4
    rows = tuple(range(n))
    table = {(x, y): 2+n*y+x for x in rows for y in range(C) if y or x < 41}
    I = Block(table, rows)
    scales = [R(1, 8), R(1, 4), half]
    a = max(scales, key=lambda x: x*I.optimize(x))
    F = I.optimize(a)
    b = R(1, 32*C*K**5)
    assert a == R(1, 8) and a*F >= n*n*b
    refinement(table, [I], [[Block(table, rows)]], a, F, b/(64*C))
    assert stats['positive colours below the tiny threshold'] >= 41


def constants():
    assert 2*R(14, 15)**2*R(7, 8)-1 > half
    assert R(1, 8)-R(3, 64) >= R(1, 16)
    eps = R(1, 2**42)
    assert 8*eps < R(1, 64)
    assert R(1, 64*4096)-eps/2 > 0
    assert (R(1, 64*4096)-eps/2)**2 > eps/2
    assert eps/(1+eps) > R(1, 2**43)
    assert R(15*2**43, 2**52) == R(15, 512) < half
    for C, K in product((1, 3, 99), (1, 2, 3, 5, 8, 1024)):
        B, T = 16*C*K**4, K*K
        b = R(1, 32*B*T**5)
        eta = b/(64*B)
        H = 2**17*B**2/(b*b*eta**4)
        assert 1/b == 512*C*K**14
        assert H.denominator == 1 and 2*H >= 32*B/(eta*b)
        assert 2/H == (b/(32*B))**2/(64/eta**4)
        assert R(1, 16*T**4)**2 >= b*b*B*(2*T)**2
        stats['parameter substitutions'] += 1
    # A local 81-mark block shows why losing an entire residual group
    # is possible. Its rows are partitioned into 64, 16, 4 and 277.
    # Only the single mark in the size-4 child survives clipping.
    left = sum(m for n, m in [(64, 64), (16, 16), (4, 1), (277, 0)]
               if R(m, n) <= 4*R(81, 361))
    assert left == 1 and 64*left < 81


constants()
graphs()
arbitrary_tables()
variational()
tiny_example()
assert stats['binary splits with positive pairing'] > 0
assert stats['clipped child colours'] > 0 and stats['legal full K4 colourings'] == 1
assert stats['legal 4-coloured cycles with a chord'] > 0
for key in sorted(stats):
    print(f'{key}: {stats[key]}')
print('All finite checks passed using exact arithmetic.')
