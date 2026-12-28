"""Finite checks for the clipping and two-rectangle notes.

From the project root run python3 -B review/clipping-check.py.
Deterministic, standard library only. All comparisons use exact arithmetic.
"""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod

# All five partitions of three rows, represented by nonempty blocks.
PARTS = (((0, 1, 2),), ((0, 1), (2,)), ((0, 2), (1,)), ((1, 2), (0,)),
         ((0,), (1,), (2,)))
FINE = {p: [q for q in PARTS if all(any(set(j) <= set(i) for i in p)
                                    for j in q)] for p in PARTS}
BITS = tuple(range(512))
CELLS = {s: [i for i in range(9) if s >> i & 1] for s in BITS}


def projections():
    # 6*A_P-3 on each cell. Scores squared are scaled by 36*9.
    count = maximizers = pairs = 0
    unions = {}
    for p in PARTS:
        blocks = [sum(1 << (3*x+y) for x in i) for i in p for y in range(3)]
        unions[p] = [f for f in BITS if all((f & b) in (0, b) for b in blocks)]
    for support in BITS:
        scores, means = {}, {}
        A = [support >> j & 1 for j in range(9)]
        for p in PARTS:
            row = {x: i for i in p for x in i}
            s = [sum(6*A[3*r+y]-3 for r in row[x]) // len(row[x])
                 for x, y in product(range(3), repeat=2)]
            means[p] = s
            sums = [sum(s[i] for i in CELLS[f]) for f in BITS]
            value = max(Fraction(max(0, sums[f])**2, len(CELLS[f]))
                        for f in unions[p] if f)
            for f in BITS:
                assert max(0, sums[f])**2 * value.denominator <= (
                    value.numerator * len(CELLS[f]))
                count += 1
            scores[p] = value
        for p0 in PARTS:
            if not scores[p0]:
                continue
            for mask in unions[p0]:
                E = CELLS[mask]
                u = sum(means[p0][i] for i in E)
                if u <= 0 or u*u != scores[p0]*len(E):
                    continue
                maximizers += 1
                for p in FINE[p0]:
                    assert scores[p] >= scores[p0]
                    if scores[p] >= 4*scores[p0]:
                        continue
                    s = means[p]
                    assert sum(s[i] for i in E) == u
                    assert sum(abs(s[i]) for i in E) <= 4*u
                    assert sum(6*A[i]*s[i]-s[i]**2 for i in E) == 3*u
                    for q in FINE[p]:
                        if scores[q] >= 4*scores[p0]:
                            continue
                        t = means[q]
                        # Weighted Cauchy in the occupancy potential.
                        a = len(E)
                        loss = sum(Fraction(a*(s[i]-t[i])**2,
                                            u+a*(abs(s[i])+abs(t[i]))) for i in E)
                        assert 9*u*loss >= sum(abs(s[i]-t[i]) for i in E)**2
                        pairs += 1
    print("Order 3, (support, partition, test set)", count)
    print("Positive maximizing sets, nested potential tests", maximizers, pairs)


def profiles(n, lo=(1, 0)):
    # Up to relabelling, a refinement of a block of n rows with incidence
    # bits is a multiset of pairs (size of child, marks in child).
    if n == 0:
        yield ()
    for size in range(lo[0], n+1):
        for h in range(size+1):
            if (size, h) >= lo:
                for rest in profiles(n-size, (size, h)):
                    yield ((size, h),) + rest


def clipping():
    count = ties = half = extra = 0
    cap = Fraction(0)
    for n in range(1, 13):
        for parts in profiles(n):
            total = sum(h for size, h in parts)
            bad = sum(h for size, h in parts if n*h > 2*size*total)
            ties += any(n*h == 2*size*total for size, h in parts if h)
            half += 0 < 2*bad == total
            extra += total > bad and 2*bad > total
            kept = [h if n*h <= 2*size*total and 2*bad <= total else 0
                    for size, h in parts]
            m = sum(kept)
            assert total-m <= 2*bad
            if m:
                assert 2*m >= total
                cap = max(cap, *(Fraction(n*g, size*m)
                                 for (size, h), g in zip(parts, kept)))
            # Exponentiate the entropy drop, omitting zero frequencies.
            # log(8/7) >= 1/8, so this is slightly stronger than required.
            num = prod((n*h)**h for size, h in parts if h)
            den = prod((size*total)**h for size, h in parts if h)
            assert num*7**bad >= den*8**bad
            count += 1
    assert cap == 4 and min(ties, half, extra) > 0
    print("Incidence profiles through size 12, peak frequency multiplier", count, cap)
    print("Threshold ties, half dropped, extra block losses", ties, half, extra)


def weights():
    # An arbitrary distinguished colour on a legal support, with every other
    # occupied cell assigned its own colour. Use an already restricted table.
    # Average within the single old block of size 3. W is scaled by 6.
    count = splits = 0
    rectangles = [sum(1 << (3*x+y) for x in xx for y in yy)
                  for xx in combinations(range(3), 2)
                  for yy in combinations(range(3), 2)]
    for support in BITS:
        full = [b for b in rectangles if b & support == b]
        a = [support >> i & 1 for i in range(9)]
        old = [2*sum(a[y::3]) for y in range(3)] * 3
        marks = support
        while marks:
            if all((marks & b).bit_count() <= 1 for b in full):
                M = CELLS[marks]
                row = [sum(j//3 == x for j in M) for x in range(3)]
                col = [sum(j%3 == y for j in M) for y in range(3)]
                repeated = [i for i in M if row[i//3] > 1]
                assert sum(old[i]-3 for i in repeated) <= 2*len(repeated)
                for D in (1, 2, 3):
                    B = [i for i in M if row[i//3] == 1 and col[i%3] <= D]
                    count += 1
                    for q in PARTS:
                        J = {x: j for j in q for x in j}
                        X = {i//3 for i in B}
                        bad = {x for x in X if 3*len(X.intersection(J[x])) >
                               2*len(B)*len(J[x])}
                        if 2*len(bad) > len(B):
                            continue
                        X -= bad
                        good = [i for i in B if i//3 in X]
                        m = len(good)
                        if not m:
                            continue
                        load = [sum(j%3 == y for j in good) for y in range(3)]
                        w = [6*load[i%3]//m if i//3 in X else 0 for i in range(9)]
                        assert sum(v*v for v in w) <= 36*D
                        assert sum(v*t for v, t in zip(w, old)) == 6*sum(old[i] for i in good)
                        assert sum(v*t for v, t in zip(w, a)) <= 3*(m+D)
                        # Project after splitting each child by the incidence bit.
                        residual = gain = 0
                        for j in q:
                            for y in range(3):
                                avg = 6*sum(a[3*x+y] for x in j)//len(j)
                                for sub in (X.intersection(j), set(j)-X):
                                    if not sub:
                                        continue
                                    new = 6*sum(a[3*x+y] for x in sub)//len(sub)
                                    gain += len(sub)*(new-avg)**2
                                    assert sum((new-6*a[3*x+y])*w[3*x+y] for x in sub) == 0
                                    residual += sum((avg-6*a[3*x+y])*w[3*x+y] for x in sub)
                        assert residual**2 <= 36*D*gain
                        splits += 1
            marks = (marks-1) & support
    print("Legal distinguished-colour tests, surviving splits", count, splits)


def orientations(m):
    # Every block carries one positive mark of the chosen colour. For a
    # marked pair in a common coarse row or column, admissibility already
    # rules out a digon. Enumerate the remaining ternary choices directly.
    X, Y = range(m), range(2)
    positions = list(product(X, Y))
    pairs = list(combinations(positions, 2))
    choices = [(p, q, i) for p, q in combinations(Y, 2) for i in X]
    choices += [(i, j, m+y) for i, j in combinations(X, 2) for y in Y]
    both = one = failures = transitive = 0
    for states in product(range(3), repeat=len(choices)):
        arcs = {(p, p, i) for i in X for p in Y}
        arcs.update((i, i, m+y) for y in Y for i in X)
        for (i, j, side), direction in zip(choices, states):
            if direction:
                arcs.add((i, j, side) if direction == 1 else (j, i, side))
        def crosses(a, b):
            i, y = a
            j, t = b
            return ((y, t, i) in arcs, (j, i, m+t) in arcs)
        par = [(crosses(a, b), crosses(b, a)) for a, b in pairs]
        if any(all(u) and all(v) for u, v in par):
            continue
        one += 1
        exact = all(u[0] != u[1] or v[0] != v[1] for u, v in par)
        both += exact
        violation = False
        for k in range(2, m+1):
            for rows in permutations(X, k):
                if all((i, j, m+y) in arcs for i, j in combinations(rows, 2) for y in Y):
                    transitive += exact and k == m
                    for y in Y:
                        violation |= sum((y, 1-y, i) in arcs for i in rows) > 1
        assert not (exact and violation)
        failures += violation
    assert transitive and failures
    if m == 2:
        assert (both, one, failures) == (38, 79, 4)
    print(f"{m} by 2 blocks, two rectangles, one, one with violations, "
          "exact full ordered tournaments", both, one, failures, transitive)


def averages():
    # m=2, n=3, palette 12 with six unused colours. The other six
    # permutations saturate the multiplicity constraint for each cell.
    # Weights below are multiplied by 6 to clear all class denominators.
    perms = list(permutations(range(3)))
    sets = [set(j) for size in range(4) for j in combinations(range(3), size)]
    count = tests = 0
    for partition in PARTS:
        # Keep all attainable triples (selected mass, paired mass, diagonal)
        # after each colour, identifying equal triples. This covers 8^6 lists.
        values = {(0, 0, 0)}
        for perm in perms:
            terms = set()
            for Y in sets:
                a = [len(Y.intersection(w)) for w in partition]
                terms.add((len(Y), sum(6*h*h//len(w) for h, w in zip(a, partition)),
                           sum(6*h//len(w) for h, w in zip(a, partition))))
            values = {(a+i, b+j, c+k) for a, b, c in values for i, j, k in terms}
        for mass, pairs, diag in values:
            assert 36*pairs >= 6*mass**2 and pairs <= 6*mass
            assert diag <= 6*12*len(partition)
        count += len(values)
        # Worst error on each basis cell over independently chosen Y_z.
        for r, t in product(range(3), repeat=2):
            w = next(w for w in partition if t in w)
            bound = sum(max((6//len(w))*sum(perm[y] == r for y in Y.intersection(w))
                            if t in Y else 0 for Y in sets) for perm in perms)
            assert bound == 12  # 12/(6 * 3 * 12) = 1/(C*n^2).
        # Test all signed cut errors of a fixed two-sided averaging, using
        # this partition on columns and every partition on inner rows.
        for rows in PARTS:
            for support in BITS:
                data = [36*(support >> j & 1) for j in range(9)]
                for i, w in product(rows, partition):
                    cells = [3*x+y for x in i for y in w]
                    avg = sum(data[j] for j in cells)//len(cells)
                    for j in cells:
                        data[j] -= avg
                cut = max(abs(sum(data[3*x+y] for x in s for y in t))
                          for s, t in product(sets, repeat=2))
                for perm in perms:
                    for Y in sets:
                        numer = sum((6//len(w))*sum(data[3*perm[y]+t]
                                    for y, t in product(Y.intersection(w), repeat=2))
                                    for w in partition)
                        # lambda = 1/2. All classes here are large.
                        assert abs(numer)*3 <= 12*len(partition)**2*cut
                        tests += 1
    print("Attainable mass triples, signed cut comparisons", count, tests)


def direct_products():
    # Every nonfull monochromatic support in a 2 by 2 table is legal.
    # Enumerate full rectangles of its square, allowing adjacent repetitions.
    failures = 0
    xy = list(product(range(2), repeat=2))
    for mask in range(15):
        A = {p for j, p in enumerate(xy) if mask >> j & 1}
        B = {((x, r), (y, t)) for (r, y), (x, t) in product(A, repeat=2)}
        fails = any(all((u, v) in B for u in rows for v in cols)
                    for rows in combinations(xy, 2) for cols in combinations(xy, 2))
        assert fails == (len(A) == 3)
        failures += fails
    # Order 7. A residue pair determines a unique mark for each colour
    # pair. Compute cross membership entirely from the differences.
    S = {1, 2, 4}
    forbidden = 0
    for (a, b), (c, d) in combinations(product(sorted(S), repeat=2), 2):
        u = ((2*c-a) % 7 in S, (2*d-b) % 7 in S)
        v = ((2*a-c) % 7 in S, (2*b-d) % 7 in S)
        assert not (all(u) and all(v))
        forbidden += u[0] == u[1] and v[0] == v[1]
    assert 49*forbidden == 882
    print("Monochromatic L counterexamples, order-7 added conflicts", failures, 49*forbidden)


if __name__ == "__main__":
    projections()
    clipping()
    weights()
    orientations(2)
    orientations(3)
    averages()
    direct_products()
    print("All finite checks passed.")
