"""Exact finite checks for notes/clipped-frequencies.md.

No log or tower is evaluated in the structural tests. Entropy estimates
are checked separately with certified rational enclosures for natural logs.
Python 3.10+ and the standard library suffice.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from random import Random

from color_potential import log_interval

rng = Random(810281045)
tot = Counter()


@lru_cache(None)
def log_bounds(v):
    assert isinstance(v, F) and v > 0
    if v < 1:
        a, b = log_bounds(1/v)
        return -b, -a
    j = v.numerator.bit_length() - v.denominator.bit_length()
    if v < 2**j:
        j -= 1
    a, b = log_interval(F(2))
    t, u = log_interval(v / 2**j)
    return j*a+t, j*b+u


def scalar_tests():
    for m in range(1, 21):
        for j in range(2*m, 6*m+1):
            t = F(j, m)
            a, b = log_bounds(t)
            assert a - 1 + 1/t >= F(1, 8)
            tot['large jumps'] += 1
    for t in (F(1, 128), F(1, 5), F(1, 2)):
        for i, j in product(range(-8, 9), repeat=2):
            x, y = F(i, 16), F(j, 16)
            if x == y:
                continue
            # phi_t(y) - phi_t(x) - phi'_t(x) (y-x)
            a, b = log_bounds(1+abs(y)/t)
            c, d = log_bounds(1+abs(x)/t)
            p, q = (c, d) if x >= 0 else (-d, -c)
            B = (t+abs(y))*a-abs(y) - ((t+abs(x))*d-abs(x))
            B -= max(p*(y-x), q*(y-x))
            assert 2*B*(t+abs(x)+abs(y)) >= (y-x)**2
            tot['convexity tests'] += 1


def means(I, A):
    n = len(A)
    return [F(sum(A[i][y] != 0 for i in I), len(I)) for y in range(n)]


def check(A, root, E, P, Q, D):
    """E is a set of (row,column) pairs measurable at the root partition."""
    n = len(A)
    p = {}
    q = {}
    for R, arr in ((P, p), (Q, q)):
        for I in R:
            u = means(I, A)
            for x in I:
                arr[x] = u
    assert all(any(set(J) <= set(I) for I in root) for J in P)
    assert all(any(set(J) <= set(I) for I in P) for J in Q)
    xq = {x:J for J in Q for x in J}
    assert all((x,y) in E for I in root for v in I for y in range(n)
               if (v,y) in E for x in I)

    occupied = {(x,y) for x,y in E if A[x][y]}
    rows = Counter((x,A[x][y]) for x,y in occupied)
    cols = Counter((y,A[x][y]) for x,y in occupied)
    assert sum(m*m for m in cols.values()) <= 2*n*n
    double = {(x,y) for x,y in occupied if rows[x,A[x][y]] >= 2}
    assert sum(p[x][y]-F(1,2) for x,y in double) <= n*len(P)
    tall = {(x,y) for x,y in occupied-double if cols[y,A[x][y]] > D}
    assert len(tall)*D <= 2*n*n
    marks = occupied - double - tall
    tot['row removals'] += len(double)
    tot['column removals'] += len(tall)
    W = defaultdict(F)
    bad = set()
    drop = set()
    num = 0
    for I in P:
        groups = defaultdict(list)
        for x,y in marks:
            if x in I:
                groups[A[x][y]].append((x,y))
        for z, M in groups.items():
            f = Counter(xq[x] for x,y in M)
            B = {(x,y) for x,y in M if
                 f[xq[x]]*len(I) > 2*len(M)*len(xq[x])}
            bad.update(B)
            if 2*len(B) > len(M):
                drop.update(M)
                continue
            drop.update(B)
            G = set(M)-B
            loads = Counter(y for x,y in G)
            assert sum(b*b for b in loads.values()) <= D*len(G)
            assert len({x for x,y in G}) == len(G)
            value = F(0)
            for x,_ in G:
                for y,b in loads.items():
                    assert (x,y) in E
                    W[x,y] += F(b, len(G))
                    value += F(b, len(G))*(A[x][y] != 0)
            assert 2*value <= len(G)+D
            num += 1
    assert len(drop) <= 2*len(bad)
    assert sum(W.values()) == len(marks-drop)
    assert sum((p[x][y]-(A[x][y] != 0))*v for (x,y),v in W.items()) >= (
        sum(p[x][y]-F(1,2) for x,y in marks-drop) - F(D*num,2))
    for J in Q:
        for y in range(n):
            assert sum(W.get((x,y),0) for x in J) <= 4*len(J)
    assert abs(sum((q[x][y]-p[x][y])*v for (x,y),v in W.items())) <= (
        4*sum(abs(q[x][y]-p[x][y]) for x,y in E))
    tot['test cases'] += 1
    tot['large-jump removals'] += len(bad)
    tot['extra block removals'] += len(drop-bad)
    tot['retained blocks'] += num


def refine(P):
    parts = []
    for I in P:
        d = rng.randint(1, len(I))
        blocks = defaultdict(list)
        for x in I:
            blocks[rng.randrange(d)].append(x)
        parts += [tuple(B) for B in blocks.values()]
    return parts


def random_table(n):
    T = [[0]*n for _ in range(n)]
    pairs = list(product(range(n),repeat=2))
    rng.shuffle(pairs)
    for x,y in pairs:
        if rng.random() < 0.18:
            continue
        z = rng.randint(1,n)
        if all(len({z,T[x][v],T[u][v],T[u][y]}) == 4
               for u in range(n) if T[u][y]
               for v in range(n) if T[x][v] and T[u][v]):
            T[x][y] = z
    return T


def run():
    scalar_tests()
    for n in range(2, 14):
        T = [[1]*n]+[[0]*n for _ in range(1,n)]
        # Keep a single marked column in this row. Testing before restricting
        # to E would erase it because of repetitions outside the test set.
        root = [tuple(range(n))]
        fine = [(x,) for x in range(n)]
        check(T, root, {(x,0) for x in range(n)}, root, root, 8)
        check(list(zip(*T)), root, set(product(range(n),repeat=2)), root, fine, 8)
        for _ in range(180):
            A = random_table(n)
            start = rng.choice([root, refine(root)])
            P = rng.choice([start, refine(start)])
            Q = rng.choice([P, refine(P), fine])
            E = {(x,y) for I in start for y in range(n) if rng.random() < .72 for x in I}
            check(A, start, E, P, Q, rng.choice([1, 2, 8]))
    for j in ('row removals', 'column removals', 'extra block removals'):
        assert tot[j] > 0
    print('Seed 810281045')
    for key in sorted(tot):
        print(f'{key}: {tot[key]}')
    print('All checks passed with rational arithmetic.')


if __name__ == '__main__':
    run()
