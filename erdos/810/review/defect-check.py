"""Independent integer tests for the marked defect note. Standard library only."""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, permutations, product
from math import comb


def image(p, D):
    return {p[x] for x in D}


def compatible(u, v):
    p, D = u
    t, E = v
    return image(p, E).isdisjoint(image(t, D))


def accounting(q, rows, counts):
    """Count absent images by pair, and track each shortfall by its input."""
    n = len(rows)
    alphabet = set(range(q))
    total = sum(len(D) for _, D in rows)
    lost = q*q - total
    missing = [[] for _ in alphabet]
    owner = [{} for _ in alphabet]
    groups = [defaultdict(set) for _ in alphabet]
    domains = [D for _, D in rows]
    scale = [3*len(D) - q for D in domains]  # 4 mu
    delta = [max(0, q-2*len(D)) for D in domains]  # 2 b
    prior = defaultdict(dict)
    for i, (p, D) in enumerate(rows):
        assert set(p) == alphabet and len(p) == q and D <= alphabet
        for x, z in enumerate(p):
            groups[z][x].add(i)
            if x in D:
                assert x not in owner[z]
                owner[z][x] = i
        for j in range(i):
            t, E = rows[j]
            X, Y = image(p, E), image(t, D)
            assert not X & Y
            for z in alphabet - X - Y:
                missing[z].append((i, j))
            for k in range(j):
                r, F = rows[k]
                unions = image(p, E & F) | image(t, D & F) | image(r, D & E)
                assert len(unions) == len(E & F) + len(D & F) + len(D & E)
                for u, v, w in [(i, j, k), (j, i, k), (k, i, j)]:
                    a, b = [len(domains[u] - domains[l]) for l in (v, w)]
                    assert 2*(a + b) >= scale[u]

    assert sum(q - len(O) for O in owner) == lost
    free = sum(map(len, missing))
    assert 2*free == (n-1)*(n*q-2*total)
    for z, O in enumerate(owner):
        owners = set(O.values())
        h = q - len(O)
        unused = [set() for _ in rows]
        for i, j in missing[z]:
            if j in owners:
                unused[i].add(j)
            if i in owners:
                unused[j].add(i)
        e = [len(u) + h + 1 for u in unused]
        double = [2 - (i in owners) for i in range(n)]
        assert sum(w*len(u) for w, u in zip(double, unused)) <= 2*len(missing[z])
        for x, G in groups[z].items():
            for i, j in permutations(G, 2):
                diff = domains[i] - domains[j]
                # Verify the injection underlying (7), not just its cardinality.
                targets = {O[y] for y in diff - {x} if y in O}
                assert targets <= unused[j]
                assert len(targets) + h + (x in O and x in diff) >= len(diff)
            charge = q*(len(G)-1)
            budget = sum(4*double[i]*e[i] + 3*delta[i] for i in G)
            if len(G) == 2:
                if x not in O:
                    continue
                i = O[x]
                j, = G - {i}
                a = len(domains[i] - domains[j])
                assert x in domains[i] - domains[j]
                if scale[i] > 4*a:
                    assert x not in prior[i]
                    prior[i][x] = (j, scale[i] - 4*a)
                    budget += 2*(scale[i] - 4*a)
                    counts["charged letters"] += 1
            if len(G) == 3 and x in O:
                u, v = G - {O[x]}
                p = O[x]
                assert 6*(e[u] + e[v]) + 4*e[p] >= 2*scale[p] + scale[u] + scale[v]
                counts["owner triples"] += 1
            if len(G - owners) >= 3:
                assert sum(4*e[i] - scale[i] for i in G - owners) >= 0
                counts["large groups"] += 1
            assert charge <= budget
    for i, charges in prior.items():
        assert len({j for j, _ in charges.values()}) == 1
        assert 16*sum(v for _, v in charges.values()) <= scale[i]**2
    assert sum(delta) <= n*q - 2*total + q
    assert 4*sum(max(0, s)**2 for s in scale) <= (n+15)*q*q
    gap = (256*(free + n*(lost+q)) + 96*q*(n*q - 2*total + q) +
           (n+15)*q*q - 32*q*(q*(n-q) - lost))
    # Clear q^3 in the normalized inequality, retaining the exact remainder.
    assert gap == ((512*n + 224*q - 256)*lost + 128*n*n*q - 191*n*q*q
                   - 160*q**3 + 128*n*q + 367*q*q)
    assert gap >= 0
    counts["families"] += 1


def families():
    # Unordered cliques of compatible rows, including repeated permutations
    # and every possible nonempty domain. No quotient by relabeling.
    counts = Counter()
    for q in (1, 2, 3):
        options = [(p, set(D)) for p in permutations(range(q))
                   for size in range(1, q+1) for D in combinations(range(q), size)]
        population = Counter()
        def visit(sofar, choices):
            accounting(q, sofar, counts)
            population[len(sofar)] += 1
            for j, row in enumerate(choices):
                visit(sofar + [row], [v for v in choices[j+1:] if compatible(row, v)])
        visit([], options)
        print("all families q", q, "by row count", sorted(population.items()))

    # All pairs of nonempty rows on four letters up to output relabeling.
    subsets = [set(D) for k in range(1, 5) for D in combinations(range(4), k)]
    for p, D, E in product(permutations(range(4)), subsets, subsets):
        pair = [(tuple(range(4)), D), (p, E)]
        if compatible(*pair):
            accounting(4, pair, counts)
    # Force many different positive charges for the same owner across z.
    for q in range(8, 65, 8):
        d = q//2
        for a in range(d + 1):
            t = tuple(list(range(a)) + list(range(a+d, q)) + list(range(a, a+d)))
            rows = [(tuple(range(q)), set(range(d))), (t, set(range(a, a+d)))]
            accounting(q, rows, counts)
        accounting(q, [(tuple(range(q)), set(range(q)))] +
                   [(tuple(range(q)), set())]*4, counts)
    assert all(counts[k] for k in ("large groups", "owner triples", "charged letters"))
    assert 191**2 + 4*128*160 == 118401
    assert 128*209**2 - 191*209*100 - 160*100**2 < 0
    assert 30*208 == 1248*5
    print("accounting", sorted(counts.items()))


TYPES = range(9)
STEP = (0, 8, 7, 3, 4, 5, 6, 2, 1)
TARGETS = {(a, b): {(a + STEP[(b-a) % 9] + j) % 9 for j in range(3)}
           for a, b in permutations(TYPES, 2)}


def hall():
    # Bound Hall's margin simultaneously for every choice in [n-1,n+1].
    # A size variable appearing on both sides cancels from the difference.
    minima = [1000]*8
    for a in TYPES:
        for b in set(TYPES) - {a}:
            assert not TARGETS[a, b] & TARGETS[b, a]
        for s in range(1, 9):
            for B in combinations(sorted(set(TYPES) - {a}), s):
                U = set().union(*(TARGETS[a, b] for b in B))
                F = {a, *B}
                assert len(U) >= min(9, s+2)
                slope = len(U) - len(F)
                intercept = -len(U ^ F)
                assert slope >= 0 and 7*slope + intercept >= 0
                minima[s-1] = min(minima[s-1], 17*slope + intercept)
    print("Hall margins for all size choices at n=17 by subset size", minima)


@cache
def matching(source, sizes, capacity):
    """Match individual letters to individual free slots by alternating paths."""
    right = [c for c in TYPES for _ in range(capacity[c])]
    left = [b for i in range(max(sizes)) for b in TYPES if b != source and i < sizes[b]]
    assert len(left) == len(right)
    masks = {b: sum(1 << j for j, c in enumerate(right) if c in TARGETS[source, b])
             for b in TYPES if b != source}
    assigned = [-1]*len(right)
    free = (1 << len(right)) - 1

    def augment(i):
        nonlocal free, visited
        options = masks[left[i]] & ~visited
        if options & free:
            bit = (options & free) & -(options & free)
            assigned[bit.bit_length()-1] = i
            free ^= bit
            return True
        while options:
            bit = options & -options
            j = bit.bit_length()-1
            visited |= bit
            if augment(assigned[j]):
                assigned[j] = i
                return True
            options &= ~visited
        return False

    for u in range(len(left)):
        visited = 0
        assert augment(u)
    assert not free and sorted(assigned) == list(range(len(left)))
    assert all(c in TARGETS[source, left[i]] for c, i in zip(right, assigned))
    return tuple(left[i] for i in assigned)


# An order different from lexicographic truncation.
GRID = sorted(product(range(3), repeat=3), key=lambda x: (sum(x), x))[:18]


@cache
def pieces(size, width, split):
    # For fixed difference v, the squared-norm increment is 2 u + |v|^2.
    blocks = defaultdict(dict)
    for i, x in enumerate(GRID[:size]):
        for j, y in enumerate(GRID):
            c = (j+6) % 18 if split else j
            if c < width:
                diff = tuple(a-b for a, b in zip(y, x))
                inc = sum(a*a-b*b for a, b in zip(y, x))
                assert inc == 2*sum(a*b for a, b in zip(diff, x)) + sum(a*a for a in diff)
                blocks[diff, inc][i] = c
    result = []
    thirds = 0
    for row in blocks.values():
        assert len(row) == len(set(row.values()))
        if not split:
            result.append(row)
            continue
        graph = {x: {y for y in row if y != x and (row[x] == y or row[y] == x)}
                 for x in row}
        color = {}
        for x in sorted(graph, reverse=True):
            assert len(graph[x]) <= 2
            color[x] = min({0, 1, 2} - {color.get(y) for y in graph[x]})
        thirds += len(set(color.values())) == 3
        for t in sorted(set(color.values())):
            part = {x: row[x] for x in row if color[x] == t}
            assert all(y == x or y not in part for x, y in part.items())
            result.append(part)
    return result, thirds


def construct(q, split=False):
    # Put the exceptional sizes in a different cyclic pattern.
    n, rem = divmod(q, 9)
    assert n == 17
    sizes = [n]*9
    for b in range(2 if rem == 1 else rem):
        sizes[(4*b+1) % 9] += 1
    if rem == 1:
        sizes[0] -= 1
    sizes = tuple(sizes)
    assert sum(sizes) == q and sizes.count(max(sizes)) >= 2
    offsets = [sum(sizes[:i]) for i in TYPES]
    rows = marks = three = 0
    for a, size in enumerate(sizes):
        # Each target symbol gives a relation on this source type. For one
        # input, aggregate all domains of rows sending that input to the symbol.
        rel = [[0]*size for _ in range(q)]
        for c, width in enumerate(sizes):
            d = max(b for b in TYPES if b != c and sizes[b] == max(sizes))
            parts, third = pieces(size, width, split)
            three += third
            for block in parts:
                used = [offsets[c]+block[i] if i in block else offsets[d]+i
                        for i in range(size)]
                assert len(set(used)) == size
                capacity = list(sizes)
                capacity[c] -= len(block)
                capacity[d] -= size - len(block)
                # Reindex each type's free slots in increasing order. The
                # cached matching gives the source types in that exact order.
                plan = matching(a, sizes, tuple(capacity))
                assert len(plan) + len(used) == q
                rows += 1
                marks += len(block)
                mask = sum(1 << i for i in block)
                for i, z in enumerate(used):
                    if i in block:
                        assert not (rel[z][i] >> i) & 1
                    rel[z][i] |= mask
        for adj in rel:
            for i, bits in enumerate(adj):
                # Each loop is owned exactly once. No two opposite arcs.
                assert bits >> i & 1
                assert all(not (bits >> j & 1 and adj[j] >> i & 1) for j in range(i))
    assert marks == q*q
    assert (three > 0) == split
    if split:
        assert rows <= 243*len(pieces(18, 18, False)[0])
    else:
        assert rows <= 81*5**3*25
    print("lift", q, "marks", marks, "rows", rows, "three-piece splits", three)


def cyclic(n):
    """Build forbidden rectangles by checking colors. Encode cells as bits."""
    labels = range(n)
    bit = [[1 << (i*n+x) for x in labels] for i in labels]
    hits = defaultdict(set)
    bad = []
    for i, j in combinations(labels, 2):
        for x, y in combinations(labels, 2):
            if (i+x-j-y) % n and (i+y-j-x) % n:
                continue
            cells = (bit[i][x], bit[i][y], bit[j][x], bit[j][y])
            R = sum(cells)
            bad.append(R)
            for cell in cells:
                hits[cell].add(R)
    for i, x in product(labels, repeat=2):
        cell = bit[i][x]
        seen = set()
        for h in (1, -1):
            others = 0
            for j in labels:
                if i == j:
                    continue
                y = (x+h*(j-i)) % n
                triple = bit[i][y] | bit[j][x] | bit[j][y]
                assert triple.bit_count() == 3 and not (triple & others)
                others |= triple
                seen.add(cell | triple)
        assert hits[cell] == seen
    horizontal = {}
    witnesses = {}
    for i in labels:
        for x, y in combinations(labels, 2):
            A, B = bit[i][x], bit[i][y]
            test = A | B
            horizontal[test] = (i, x, y)
            witnesses[test] = tuple(sorted(test | R for R in hits[A] | hits[B]))
            sizes = Counter(w.bit_count() for w in witnesses[test])
            assert set(sizes) <= {4, 5} and sizes[4] <= 2 and sizes[5] <= 4*n
    return bit, bad, horizontal, witnesses


def ordered_tests(bit, f):
    n = len(bit)
    tests = []
    freq = Counter()
    byrow = Counter()
    for x, y in permutations(f, 2):
        i = (f[x]-y) % n
        a, b = bit[i][x], bit[i][y]
        freq.update((a, b))
        byrow[i] += 1
        tests.append((i, a | b))
    assert max(freq.values()) <= 2
    assert max(byrow.values()) <= len(f)
    return tests


def exhaustive():
    n = 4
    bit, bad, pairs, witnesses = cyclic(n)
    candidates = []
    for size in range(2, n+1):
        for domain in combinations(range(n), size):
            candidates.extend(dict(zip(domain, values)) for values in permutations(range(n), size))
    # For each horizontal pair, record exactly the candidate rows it excludes.
    from_tests = {pair: 0 for pair in pairs}
    from_colors = {pair: 0 for pair in pairs}
    repeats = 0
    for index, f in enumerate(candidates):
        tests = ordered_tests(bit, f)
        repeats += len(tests) - len(set(tests))
        for _, pair in tests:
            from_tests[pair] |= 1 << index
        for pair, (i, x, y) in pairs.items():
            if x in f and y in f and (f[x] == (i+y) % n or f[y] == (i+x) % n):
                from_colors[pair] |= 1 << index
    assert from_tests == from_colors
    assert repeats > 0
    cases = failed = 0
    for sample in range(1 << (n*n)):
        survivors = sample
        for R in bad:
            if R & sample == R:
                survivors &= ~R
        assert all(R & survivors != R for R in bad)
        excluded = direct = 0
        for pair, (i, x, y) in pairs.items():
            if pair & sample != pair:
                continue
            if pair & survivors == pair:
                direct |= from_colors[pair]
            if any(w & sample == w for w in witnesses[pair]):
                failed += 1
                assert pair & survivors != pair
            else:
                excluded |= from_tests[pair]
        assert direct == excluded
        cases += len(candidates)
    print("order 4 samples", 1 << (n*n), "injections", len(candidates),
          "joint cases", cases, "deleted pairs", failed, "duplicate tests", repeats)


def cuts():
    count = 0
    total_pairs = 0
    for n in (2, 3, 5, 6, 8, 11, 12, 13, 16, 23, 24, 25):
        bit, bad, pairs, witnesses = cyclic(n)
        total_pairs += len(pairs)
        if n < 12:
            continue
        labels = range(n)
        for values in (list(labels), [(-x) % n for x in labels],
                       sorted(labels, key=lambda x: ((x*x+1) % n, -x))):
            tests = ordered_tests(bit, dict(zip(labels, values)))
            for k in range(n//12+1):
                for lost in combinations(labels, k):
                    used = rem = chosen = 0
                    for i, test in reversed(tests):
                        if i in lost:
                            continue
                        rem += 1
                        if not (test & used):
                            used |= test
                            chosen += 1
                    assert rem >= n*(n-1-k)
                    assert 3*chosen >= rem and 4*chosen >= n*n
                    count += 1
    assert count == 3*sum(comb(n, k) for n in (12, 13, 16, 23, 24, 25)
                          for k in range(n//12+1))
    print("additional horizontal pairs", total_pairs, "injection/discard choices", count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this check.")
    families()
    hall()
    for order in range(153, 162):
        construct(order)
    construct(154, split=True)
    print("individual matchings", matching.cache_info().misses)
    exhaustive()
    cuts()
