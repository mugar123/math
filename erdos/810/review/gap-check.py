"""Exact independent checks for notes/tournament-gap.md.
From the repository root run python3 -B review/gap-check.py.
Standard library only.  The only data input is outputs/tournament6.json.
"""
from functools import cache
from itertools import product
import json
from pathlib import Path


def forms():
    # Clear the denominators of the identities. Each variable has degree at
    # most two, hence a product of three-point sets is a determining grid.
    for x, y, u, v in product(range(3), range(3), range(-1, 2), range(-1, 2)):
        a, b = x*u + y*v, y*u + x*v
        scaled = (2*a*(x*(1+y)*u + y*(1+x)*v)
                  - (x*x*(1+y)-y*y*(1+x))*(u*u-v*v))
        assert scaled == a*a + b*b + x*y*(x+y)*(u+v)**2
        assert a*a - b*b == (y*y-x*x)*(v*v-u*u)
    for x, m, y in product(range(3), repeat=3):
        assert m*m*(1+x) - x*x*(1+m) == (m-x)*((1+m)*(1+x)-1)
        assert y*y-x*x - m*(m-x) == (y-m)*(y+m)+x*(m-x)
    print("polynomial identities", 4, "grid sizes", 81, 81, 27, 27)


def component(n, cycle):
    # The involutions act as the identity on the unmatched vertices.
    # This includes the 2-cycle with two parallel edges.
    ids = tuple(range(n))
    swaps = [list(ids), list(ids)]
    for i in range(n if cycle else n-1):
        j = (i+1) % n
        swaps[i % 2][i], swaps[i % 2][j] = j, i
    group = {ids}
    todo = [ids]
    while todo:
        g = todo.pop()
        for a in swaps:
            h = tuple(a[u] for u in g)
            if h not in group:
                group.add(h)
                todo.append(h)
    # Check that the group average of 2n(E_t+E_s-T-C) vanishes,
    # entry by entry. This tests the trace formula on the full commutant.
    error = [[2*(1-cycle*(-1)**(i+j))-n*sum(a[i] == j for a in swaps)
              for j in ids] for i in ids]
    for i, j in product(ids, repeat=2):
        assert sum(error[g[i]][g[j]] for g in group) == 0
    return group


def diagrams(k, group):
    n = 2*k
    partners = [-1]*n
    choices = [[j for j in range(1, n, 2) if (j-i) % n not in (1, n-1)]
               for i in range(0, n, 2)]

    # Count all matchings avoiding adjacent paired ends by a subset recursion
    # which knows nothing about crossings or the four-run description.
    @cache
    def total(i, odds, holes):
        if i == n:
            return int(holes == 0)
        size = total(i+2, odds, holes-1) if holes else 0
        return size + sum(total(i+2, odds | 1 << j, holes)
                          for j in choices[i//2] if not (odds >> j) & 1)

    def crosses(i, j, a, b):
        return ((a-i) % n < (j-i) % n) != ((b-i) % n < (j-i) % n)

    orbits = {frozenset((g[i], g[j]) for g in group)
              for i, j in product(range(n), repeat=2) if i != j}

    def audit():
        holes = [i for i in range(n) if partners[i] < 0]
        assert len(holes) == 4 and sum(i % 2 for i in holes) == 2
        lengths = [(i-j-1) % n for i, j in zip(holes, holes[-1:]+holes[:-1])]
        assert lengths[:2] == lengths[2:]
        forced = {(i, j) for i in range(n) for j in range(n)
                  if (i-j) % n in (1, 2, n-1, n-2)}
        offsets = set()
        for i in range(0, n, 2):
            if partners[i] < 0:
                continue
            inside = [u for u in holes if (u-i) % n < (partners[i]-i) % n]
            assert sorted(u % 2 for u in inside) == [0, 1]
            for j in range(1, n, 2):
                if partners[j] < 0:
                    continue
                if partners[i] != j and not crosses(i, partners[i], j, partners[j]):
                    continue
                offsets.add(min(abs(i-j), n-abs(i-j)))
                for a, b in product((i, i+1), (j, (j+1) % n)):
                    assert a != b
                    forced.update([(a, b), (b, a)])
        assert offsets == set(range(3, k+1, 2))
        assert all(not orbit.isdisjoint(forced) for orbit in orbits)

    def visit(i, holes):
        if n-i < 2*holes:
            return 0
        if i == n:
            audit()
            return 1
        count = visit(i+2, holes-1) if holes else 0
        for j in choices[i//2]:
            if partners[j] >= 0:
                continue
            # A newly forbidden crossing must touch a neighbour of i or j.
            if any(partners[a] >= 0 and crosses(i, j, a, partners[a])
                   for a in ((i-1) % n, i+1, j-1, (j+1) % n)):
                continue
            partners[i], partners[j] = j, i
            count += visit(i+2, holes)
            partners[i] = partners[j] = -1
        return count

    sharp = visit(0, 2)
    assert sharp == (k if k % 2 else k*k//4)
    print("cycle", n, "before crossing test", total(0, 0, 2),
          "admissible", sharp, "covered ordered orbits", len(orbits))


def multiply(a, b):
    cols = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col, strict=True))
             for col in cols] for row in a]


def blocks(h, labels):
    # For the witness laws the squared singular spectrum is contained
    # in {0, N, 2N}. Use interpolation on the Gram matrices, then check
    # the projection identities instead of assuming this containment.
    d = 2*labels**2
    ix = range(len(h))
    gram = multiply(h, list(zip(*h)))
    square = multiply(gram, gram)
    high = [[square[i][j]-labels*gram[i][j] for j in ix] for i in ix]
    low = [[2*labels*gram[i][j]-2*high[i][j] for j in ix] for i in ix]
    null = [[d*(i == j)-low[i][j]-high[i][j] for j in ix] for i in ix]
    proj = [null, low, high]
    for a, b in product(range(3), repeat=2):
        ab = multiply(proj[a], proj[b])
        assert all(ab[i][j] == (a == b)*d*proj[a][i][j]
                   for i in ix for j in ix)
    return proj


def law(h, rounds):
    r, n = len(h), len(h[0])
    size = max(r, n)
    d = 2*n*n
    ix = range(size)
    real = range(r)
    axes = range(3)
    pairs = list(product(real, repeat=2))
    h = [row+[0]*(size-n) for row in h] + [[0]*size for _ in range(size-r)]
    p, q = blocks(h, n), blocks(list(zip(*h)), n)
    ph = [multiply(x, h) for x in p]
    assert ph == [multiply(h, x) for x in q]
    assert all(n*col.count(y) == len(rounds) for col in zip(*rounds) for y in range(n))
    forms = [0]*3
    mixed = 0
    for t in rounds:
        diag = [h[i][t[i]] for i in real]
        assert all(i == j or h[i][t[j]] == -h[j][t[i]] for i, j in pairs)
        # M[a,b] and J2[a,b] are the squared norms of the (a,b) blocks
        # of B and J, multiplied by d^2. No singular bases are chosen.
        M = [[sum(q[a][t[i]][t[j]]*p[b][i][j] for i, j in pairs)
              for b in axes] for a in axes]
        J2 = [[sum(diag[i]*diag[j]*p[a][i][j]*p[b][i][j] for i, j in pairs)
               for b in axes] for a in axes]
        assert sum(map(sum, M)) == sum(map(sum, J2)) == r*d*d
        for a in axes:
            # Coefficient of f(sqrt(a*N)) in the sum of all T_ij.
            coeff = sum(n*(a*M[a][b]-b*M[b][a])+4*J2[a][b] for b in axes)
            assert coeff == 4*d*sum(diag[i]*ph[a][i][t[i]] for i in real)
            forms[a] += coeff
            for b in axes:
                if a < b:
                    assert n*(b-a)*(M[b][a]-M[a][b]) <= 4*J2[a][b]
        partner = [next((u for u in real if u != i and t[i] == t[u]), None)
                   for i in real]
        for c in axes:
            def above(projection, i, j):
                return sum(projection[a][i][j] for a in axes if a > c)

            err = sum((sum(above(p, i, j) for i in real if t[i] == y)
                       - above(q, y, t[j]))**2 for y in ix for j in real)
            assert err == sum(M[a][b]+M[b][a] for a, b in product(axes, repeat=2)
                              if a <= c < b)
            comm = sum(((0 if partner[j] is None else above(p, i, partner[j]))
                        -(0 if partner[i] is None else above(p, partner[i], j)))**2
                       for i, j in pairs)
            assert comm <= 8*err
            mixed += bool(comm)
    assert all(forms[a] == 4*a*d*len(rounds)*sum(p[a][i][i] for i in ix)
               for a in axes)
    ranks = tuple(sum(mat[i][i] for i in ix)//d for mat in p)
    print("r,N", (r, n), "ranks (0,N,2N)", ranks, "cuts", 3*len(rounds),
          "nonzero commutators", mixed)


def laws():
    raw = json.loads((Path(__file__).resolve().parents[1]/"outputs/tournament6.json").read_text())
    turns = raw["rounds"]
    marks = sorted({x for t in turns for x in t})
    for r, copies in product(range(3, 7), (1, 2)):
        h = [[1 if (x >> i) & 1 else -1 for x in marks]*copies for i in range(r)]
        # Alternate the copy selected by vertex parity, preserving every
        # individual marginal. Equal columns may be different labels.
        rounds = [[marks.index(x)+len(marks)*((i+j) % copies)
                   for i, x in enumerate(t[:r])] for t in turns for j in range(copies)]
        law(h, rounds)


if __name__ == "__main__":
    forms()
    for size in range(1, 37):
        component(size, False)
        if size % 2 == 0:
            permutations = component(size, True)
            if 4 <= size <= 24:
                diagrams(size//2, permutations)
    print("trace tests on components", "paths", 36, "cycles", 18)
    laws()
