"""Integer tests for notes/marked-defect.md. Run from the project root."""

from collections import Counter, defaultdict, deque
from functools import lru_cache
from itertools import combinations, permutations, product


def audit(rows, q, counts):
    """Check all the estimates for one family, using scale 256 for (8)."""
    r = len(rows)
    D = [set(d) for _, d in rows]
    d = list(map(len, D))
    total = sum(d)
    L = q*q - total
    assert L >= 0
    inverse = []
    for p, _ in rows:
        assert sorted(p) == list(range(q))
        inverse.append([p.index(z) for z in range(q)])
    a = [[len(u - v) for v in D] for u in D]
    mu4 = [3*x - q for x in d]
    b2 = [max(q - 2*x, 0) for x in d]
    for i, j in combinations(range(r), 2):
        assert d[i] + d[j] <= q
    for i in range(r):
        near = [j for j in range(r) if j != i and 4*a[i][j] < mu4[i]]
        assert len(near) <= 1
        for j, k in combinations([u for u in range(r) if u != i], 2):
            assert 2*(a[i][j] + a[i][k]) >= mu4[i]
            assert len(D[i] & D[j]) + len(D[i] & D[k]) + len(D[j] & D[k]) <= q
    holes, misses = 0, 0
    losses4 = [0]*r
    for z in range(q):
        y = [inv[z] for inv in inverse]
        groups = [[] for _ in range(q)]
        owners = set()
        for i in range(r):
            groups[y[i]].append(i)
            if y[i] in D[i]:
                owners.add(i)
        h = q - len(owners)
        holes += h
        M, m = 0, [0]*r
        for i, j in combinations(range(r), 2):
            arcs = (y[i] in D[j]) + (y[j] in D[i])
            assert arcs <= 1
            if not arcs:
                M += 1
                m[i] += j in owners
                m[j] += i in owners
        misses += M
        e = [x + h + 1 for x in m]
        w2 = [1 if i in owners else 2 for i in range(r)]
        assert sum(u*v for u, v in zip(w2, e)) <= 2*(M + r*(h + 1))
        discard, extra = 0, 0
        for G in groups:
            if not G:
                continue
            assert len(owners.intersection(G)) <= 1
            t = len(G)
            extra += t - 1
            for i, j in permutations(G, 2):
                assert a[i][j] <= e[j]
            charge8 = q*(t - 1)
            available8 = sum(4*w2[i]*e[i] + 3*b2[i] for i in G)
            if t == 1:
                counts["one"] += 1
            elif t == 2 and not owners.intersection(G):
                counts["two_without_owner"] += 1
                discard += 1
                continue
            elif t == 2:
                counts["two_with_owner"] += 1
                p, j = sorted(G, key=lambda i: w2[i])
                loss4 = max(0, mu4[p] - 4*a[p][j])
                losses4[p] += loss4
                counts["positive_bound"] += int(loss4 > 0)
                available8 += 2*loss4
            elif t == 3 and owners.intersection(G):
                counts["three_with_owner"] += 1
                p, i, j = sorted(G, key=lambda i: w2[i])
                assert 6*(e[i]+e[j])+4*e[p] >= 2*mu4[p]+mu4[i]+mu4[j]
            else:
                counts["three_or_more_others"] += 1
                B = set(G) - owners
                assert len(B) >= 3 and sum(4*e[i] - mu4[i] for i in B) >= 0
            assert charge8 <= available8
        assert discard <= h and extra >= r-q
    assert holes == L
    assert 2*misses == (r-1)*(r*q-2*total)
    for u, v in zip(losses4, mu4):
        assert 16*u <= max(0, v)**2
    assert 64*sum(losses4) <= (r+15)*q*q
    assert sum(b2) <= r*q - 2*total + q
    rhs256 = (256*(misses + r*(L+q)) + 96*q*(r*q-2*total+q) + (r+15)*q*q)
    assert 32*q*(q*(r-q)-L) <= rhs256
    counts["families"] += 1


def small():
    counts = Counter()
    q = 3
    # Include every independent set on three letters. Repeated permutations
    # give distinct singleton rows, which need not be merged in the proof.
    def visit(rows, options):
        audit(rows, q, counts)
        for t, (p, x) in enumerate(options):
            next_options = [(u, y) for u, y in options[t+1:] if u[x] != p[y]]
            visit(rows + [(p, {x})], next_options)
    visit([], [(p, x) for p in permutations(range(q)) for x in range(q)])
    assert counts["families"] == 925
    for q in (4, 5, 6, 7, 8, 9):
        rows = defaultdict(set)
        for x, z in product(range(q), repeat=2):
            if q == 4:
                i, j, k = [(1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1)][x]
                base = {i: j, j: k, k: i, x: x}
                p = tuple({x: z, z: x}.get(base[y], base[y]) for y in range(q))
            else:
                path = [(x + h + 1) % q for h in range(q)]
                root = path.index(z)
                p = [z]*q
                for pos, y in enumerate(path[:-1]):
                    h = {0: q-2, q-2: 0}.get(pos, pos)
                    p[y] = path[h + int(root <= h)]
                p = tuple(p)
            rows[p].add(x)
        items = list(rows.items())
        audit(items, q, counts)
        audit(items[::2], q, counts)
        audit(items[:q] + [(tuple(range(q)), set())]*4, q, counts)
    # A two-element group with a positive (mu_p-a_pj)_+.
    p = tuple(range(16))
    j = (0,) + tuple(range(9, 16)) + tuple(range(1, 9))
    audit([(p, range(8)), (j, range(1, 9))], 16, counts)
    assert counts["positive_bound"] and len(counts) == 7
    print("counting tests", sorted(counts.items()))


def sizes(q):
    n, remainder = divmod(q, 9)
    assert n >= 17
    if remainder == 1:
        return (n+1, n+1, n-1) + (n,)*6
    return (n+1,)*remainder + (n,)*(9-remainder)


def allowed(a, b):
    assert a != b
    u = (b-a) % 9
    start = a + (-u if u in {1, 2, 7, 8} else u)
    return {(start+h) % 9 for h in range(3)}


def hall():
    checks = 0
    for q in range(153, 162):
        ns = sizes(q)
        assert sum(ns) == q and ns.count(max(ns)) >= 2
        for a in range(9):
            bs = [b for b in range(9) if b != a]
            for b in bs:
                assert allowed(a, b).isdisjoint(allowed(b, a))
            for s in range(1, 9):
                for B in combinations(bs, s):
                    union = set().union(*(allowed(a, b) for b in B))
                    assert len(union) >= min(9, s+2)
                    assert sum(ns[u] for u in union) - ns[a] >= sum(ns[b] for b in B)
                    checks += 1
    print("Hall subsets across all remainders at n=17", checks)


@lru_cache(maxsize=None)
def extension(ns, a, remaining):
    """Integral flow on type labels. Source 18, sink 19, colours 9..17."""
    capacity = [[0]*20 for _ in range(20)]
    for b in range(9):
        if b != a:
            capacity[18][b] = ns[b]
            for t in allowed(a, b):
                capacity[b][9+t] = ns[b]
        capacity[9+b][19] = remaining[b]
    while sum(capacity[18]):
        previous = {18: -1}
        queue = deque([18])
        while queue and 19 not in previous:
            u = queue.popleft()
            for v, c in enumerate(capacity[u]):
                if c and v not in previous:
                    previous[v] = u
                    queue.append(v)
        assert 19 in previous
        edges = []
        v = 19
        while v != 18:
            u = previous[v]
            edges.append((u, v))
            v = u
        amount = min(capacity[u][v] for u, v in edges)
        for u, v in edges:
            capacity[u][v] -= amount
            capacity[v][u] += amount
    placement = []
    for b in range(9):
        if b != a:
            targets = tuple(t for t in range(9) for _ in range(capacity[9+t][b]))
            assert len(targets) == ns[b] and set(targets) <= allowed(a, b)
            placement.extend(targets)
    return tuple(placement)


def construct(q, k, m, relabel=False):
    ns = sizes(q)
    assert m**k >= max(ns)
    grid = list(product(range(m), repeat=k))
    letters = [[(a, x) for x in grid[:ns[a]]] for a in range(9)]
    encode = {u: j for j, u in enumerate(sum(letters, []))}
    types = [[encode[u] for u in group] for group in letters]
    bits = [1 << x for x in range(q)]
    masks = [[0]*q for _ in range(q)]
    all_outputs = set(range(q))
    rows = set()
    sizes_used = Counter()
    for a in range(9):
        rest = [y for b in range(9) if b != a for y in types[b]]
        for c in range(9):
            d = next(t for t in range(9) if t != c and ns[t] == max(ns))
            blocks = defaultdict(dict)
            for u, v in product(letters[a], letters[c]):
                x, z = u[1], v[1]
                if relabel:
                    # The complete internal table is on n+1 labels. Relabel
                    # its colours by a cyclic shift, then restrict each type.
                    z = grid[(grid.index(z)-1) % (q//9+1)]
                delta = tuple(t-s for s, t in zip(x, z))
                level = sum(t*s for t, s in zip(delta, x))
                blocks[delta, level][encode[u]] = encode[v]
            pieces = []
            for block in blocks.values():
                if not relabel:
                    pieces.append(block)
                    continue
                parts = [{}, {}, {}]
                occupied = [{}, {}, {}]
                for x, z in block.items():
                    i, j = types[a].index(x), types[c].index(z)
                    colour = next(t for t, used in enumerate(occupied)
                                  if i not in used.values() and j not in used)
                    parts[colour][x] = z
                    occupied[colour][i] = j
                pieces.extend(part for part in parts if part)
            for D in pieces:
                p = [-1]*q
                for u in letters[a]:
                    x = encode[u]
                    p[x] = D.get(x, encode[d, u[1]])
                used = {p[x] for x in types[a]}
                assert len(used) == ns[a]
                pools = [[z for z in group if z not in used] for group in types]
                plan = extension(ns, a, tuple(map(len, pools)))
                for y, t in zip(rest, plan, strict=True):
                    p[y] = pools[t].pop()
                assert set(p) == all_outputs
                rows.add(bytes(p))
                sizes_used[len(D)] += 1
                for x in D:
                    record = masks[x]
                    assert not record[x] & bits[p[x]]
                    for y, z in enumerate(p):
                        record[y] |= bits[z]
    assert sum(d*n for d, n in sizes_used.items()) == q*q
    assert sum(sizes_used.values()) <= (243 if relabel else 81)*(2*m-1)**k*(2*k*(m-1)**2+1)
    # This checks all crossed pairs simultaneously, including the images
    # of unmarked inputs under the completed permutations.
    assert all(masks[x][x] == (1 << q) - 1 for x in range(q))
    assert all(not masks[x][y] & masks[y][x] for x, y in combinations(range(q), 2))
    print("split" if relabel else "direct", "q k m", q, k, m,
          "marks", q*q, "rows", sum(sizes_used.values()),
          "distinct", len(rows), "largest domain", max(sizes_used))


def sparse_patch():
    """Finite checks of the cyclic tests and their deletion witnesses."""
    for n in (3, 4, 5, 6):
        labels = range(n)
        cells = list(product(labels, repeat=2))
        bad = []
        for i, j in combinations(labels, 2):
            for x, y in combinations(labels, 2):
                if (i+x-j-y) % n == 0 or (i+y-j-x) % n == 0:
                    bad.append(frozenset(product((i, j), (x, y))))
        for u in cells:
            i, x = u
            seen = set()
            for sign in (-1, 1):
                occupied = set()
                for j in labels:
                    if j == i:
                        continue
                    y = (x + sign*(i-j)) % n
                    rect = frozenset(product((i, j), (x, y)))
                    seen.add(rect)
                    triple = rect - {u}
                    assert not occupied & triple
                    occupied |= triple
            assert seen == {b for b in bad if u in b}
        candidates = 0
        cuts = 0
        for t in range(2, n+1):
            for D in combinations(labels, t):
                for colours in permutations(labels, t):
                    f = dict(zip(D, colours))
                    tests = []
                    used = set()
                    packed = []
                    for x, y in permutations(D, 2):
                        i = (f[x]-y) % n
                        test = frozenset(((i, x), (i, y)))
                        tests.append(test)
                        if test & used:
                            continue
                        used |= test
                        packed.append(test)
                        witnesses = [test | b for b in bad if b & test]
                        sizes_seen = Counter(map(len, witnesses))
                        assert set(sizes_seen) <= {4, 5}
                        assert sizes_seen[4] <= 2 and sizes_seen[5] <= 4*n
                    assert 3*len(packed) >= len(tests)
                    assert max(Counter(u for pair in tests for u in pair).values()) <= 2
                    candidates += 1
                    if n == 3:
                        for mask in range(1 << (n*n)):
                            sample = {u for k, u in enumerate(cells) if mask & (1 << k)}
                            survivors = sample.difference(*(b for b in bad if b <= sample))
                            diagonal = any(
                                (i, x) in survivors and (i, y) in survivors and
                                ((i+x) % n == f[y] or (i+y) % n == f[x])
                                for i in labels for x, y in combinations(D, 2))
                            assert diagonal == any(test <= survivors for test in tests)
                            for test in packed:
                                if test <= sample and not test <= survivors:
                                    assert any(test & b and b <= sample for b in bad)
                            cuts += 1
        print("cyclic tests n", n, "candidates", candidates, "selection checks", cuts)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    small()
    hall()
    for parameters in [(153, 2, 5), (154, 3, 3), (161, 5, 2)]:
        construct(*parameters)
    construct(154, 3, 3, relabel=True)
    sparse_patch()
