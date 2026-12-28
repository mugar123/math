"""Independent checks for notes/swap-lists.md. Python 3, standard library.

The last check uses a small model with a *test* clipping threshold. It tests
the list, the information identities and data processing, not the asymptotic
probability bounds. All arithmetic, including entropy comparisons, is exact.
"""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from math import comb, perm, prod


def small_signs():
    n = 3
    r = range(n)
    matchings = [tuple((i, j) for i, j in enumerate(row) if j >= 0)
                 for row in product(range(-1, n), repeat=n)
                 if all(row.count(y) <= 1 for y in r)]
    checked = valid = mixed = exact = one_order_only = 0
    for bits in product((0, 1), repeat=n*n):
        h = tuple(bits[n*i:n*i+n] for i in r)
        t = tuple(zip(*h))
        for m in matchings:
            checked += 1
            pairs = list(combinations(m, 2))
            if any(h[i][v] == h[u][y] == h[i][y] for (i, y), (u, v) in pairs):
                continue
            if any(h[i][v] == h[u][y] == h[u][v] for (i, y), (u, v) in pairs):
                one_order_only += 1
                continue
            valid += 1
            mixed += len({h[i][y] for i, y in m}) == 2
            for a, b, matching in ((h, t, m), (t, h, [(j, i) for i, j in m])):
                defects = Counter()
                for (i, y), (u, v) in product(matching, repeat=2):
                    if a[i][v] == a[u][y]:
                        defects[i] += 1
                        assert i == u or a[i][v] != a[i][y]
                for (i, y), (u, v) in combinations(matching, 2):
                    rows = sum(a[i][w] != a[u][w] for w in r)
                    cols = sum(b[y][w] != b[v][w] for w in r)
                    assert cols <= rows + n - len(m) + defects[i] + defects[u]
            exact += sum(defects.values()) == len(m)
    print("order 3 sign/matching pairs", checked, "satisfying (4)", valid,
          "mixed marks", mixed, "exact off diagonal", exact,
          "false positives from one order", one_order_only)


def boards(n, m):
    """Normalize the first row by permutations of columns and colours."""
    rows = [r for r in product(range(m+1), repeat=n)
            if all(r.count(c) <= 1 for c in range(1, m+1))]

    def extend(table):
        if len(table) == n:
            yield table
            return
        for row in rows:
            for old in table:
                common = [j for j in range(n) if old[j] and row[j]]
                if any(old[j] == row[j] for j in common):
                    break
                if any(len({old[i], old[j], row[i], row[j]}) != 4
                       for i, j in combinations(common, 2)):
                    break
            else:
                yield from extend(table + (row,))

    for k in range(min(n, m)+1):
        first = tuple(range(1, k+1)) + (0,)*(n-k)
        multiplicity = comb(n, k)*perm(m, k)
        for a in extend((first,)):
            yield a, multiplicity


def palette(n, m):
    representatives = count = half = 0
    for a, copies in boards(n, m):
        representatives += 1
        count += copies
        total = sum(bool(x) for row in a for x in row)
        selected = misses = errors = 0
        for c in range(1, m+1):
            edges = [(i, row.index(c)) for i, row in enumerate(a) if c in row]
            s = len(edges)
            holes = n-s
            misses += holes
            crosses = [(bool(a[i][v]), bool(a[u][y]))
                       for (i, y), (u, v) in product(edges, repeat=2)]
            err = sum(x == y for x, y in crosses)
            occupied = sum(x for x, _ in crosses)
            assert err == s*s - 2*occupied + 2*s
            errors += err
            if 2*total >= n*n:
                gap = 2*m-n
                assert gap >= 0
                assert 2*occupied >= n*n - 4*holes*m
                assert err <= holes**2 + 2*gap*holes + 2*n
                if holes <= 2*gap:
                    selected += 1
                    assert err <= 8*gap**2 + 2*n
        if 2*m <= n:
            delta = n*n - 2*total
            assert delta >= 0 and misses*n <= m*delta
            assert errors <= m*(delta+2*n) + 4*misses*n
        if 2*total >= n*n:
            half += copies
            assert 2*selected >= m
    print("order", n, "palette", m, "representatives", representatives,
          "proper rainbow boards", count, "at least half full", half)


def size_profiles():
    # Test the averaging step even when some colours are discarded, without
    # assuming the size profiles can all come from rainbow boards.
    def deficits(limit, count, budget):
        if not count:
            yield ()
            return
        for d in range(min(limit, budget)+1):
            for tail in deficits(d, count-1, budget-d):
                yield (d,) + tail

    total = strict = 0
    for n, m in ((7, 4), (9, 5), (10, 6), (14, 8), (19, 10), (21, 11)):
        gap = 2*m-n
        for holes in deficits(n, m, n*gap//2):
            total += 1
            assert 2*sum(holes) <= n*gap
            keep = [d for d in holes if d <= 2*gap]
            assert 2*len(keep) >= m and 4*len(keep) >= n
            assert all(d < n and d*d + 2*d*gap <= 8*gap*gap for d in keep)
            strict += len(keep) < m
    assert strict
    print("capacity profiles", total, "strict colour selection", strict)


def list_test():
    # Two translations acting within seven blocks. Off the diagonal blocks,
    # the sum of the two residues is invariant under either swap. Remove a
    # positive cell to give a defect away from all marked cells. Complete
    # one partial map with a transposition crossing two different blocks.
    n = 49
    r = range(n)
    cells = tuple(product(r, range(n, 2*n)))
    h = {}
    for i, j in cells:
        a, b = i//7, (j-n)//7
        if a == b:
            h[i, j] = (j-i) % 7 in (0, 1, 3, 5) and (i, j) != (0, n+3)
        else:
            h[i, j] = ((i+j+a*b) % 7 in (0, 1, 3)) == (a < b)

    def sign(i, j):
        return h[i, j] if i < n else h[j, i]

    weights = (1, 1, 2, 3)
    den = sum(weights)
    cuts = ((), (), (0, 10), (2,))
    swaps, marks, lost, faults = [], [], [], []
    for c, cut in enumerate(cuts):
        perm = [n + 7*(i//7) + (i+c % 2) % 7 for i in r]
        if len(cut) == 2:
            i, j = cut
            perm[i], perm[j] = perm[j], perm[i]
        swap = tuple(perm + [perm.index(i+n) for i in r])
        m = {(i, perm[i]) for i in r if i not in cut}
        holes = set(cut) | {perm[i] for i in cut}
        assert all(sign(i, y) for i, y in m)
        assert all(not (sign(i, v) and sign(u, y))
                   for (i, y), (u, v) in combinations(m, 2))
        errors = sum(sign(i, v) == sign(u, y)
                     for (i, y), (u, v) in product(m, repeat=2))
        swaps.append(swap)
        marks.append(m)
        lost.append(holes)
        faults.append(errors)
    assert any(x > len(m) for x, m in zip(faults, marks))
    peak = max(sum(w for w, m in zip(weights, marks) if e in m) for e in cells)
    indices = range(2*n)

    @cache
    def trace(word):
        if not word:
            return tuple(indices), set(), set()
        p, old, _ = trace(word[:-1])
        c = word[-1]
        q = tuple(swaps[c][i] for i in p)
        holes = old | {i for i in indices if p[i] in lost[c]}
        failures = {(i, j) for i, j in cells if i not in holes and j not in holes
                    and (h[i, j] != sign(q[i], q[j])) != bool(len(word) % 2)}
        assert len(holes) <= sum(len(lost[k]) for k in word)
        assert len(failures) <= sum(faults[k] for k in word)
        return q, holes, failures

    # A finite analogue of sample decoding. Either a full scan on each side
    # or a list with repetitions. Both choices are independent of the word.
    samples = (tuple(indices), tuple(i-i % 2 if i < n else i-(i-n) % 2
                                    for i in indices))

    def signature(i, sample):
        return sum(1 << k for k, j in enumerate(sample) if sign(i, j))

    @cache
    def decode(s, z):
        out = []
        for base in (0, n):
            side = range(base, base+n)
            other = slice(n-base, 2*n-base)
            ref = {i: signature(i, z[other]) for i in side}
            for i in side:
                target = signature(i, samples[s][other])
                out.append(min(side, key=lambda j: (target ^ ref[j]).bit_count()))
        return tuple(out)

    length = 4
    alphabet = range(len(weights))
    # The test cap is 3/7. The asymptotic constants would give a vacuous
    # threshold here. Use the same cap for every possible observation.
    cap = 3
    sz = Counter()
    counts = [defaultdict(Counter) for _ in range(length)]
    actual_hits, fresh_hits, max_hits = Counter(), Counter(), Counter()
    lists = {}
    eligible = large = clipped = tested = 0
    for word in product(alphabet, repeat=length):
        u, _, _ = trace(word)
        mass = prod(weights[c] for c in word)
        for s, sample in enumerate(samples):
            z = tuple(u[i] for i in sample)
            sz[s, z] += mass
            estimate = decode(s, z)
            errors = sum(a != b for a, b in zip(u, estimate))
            budget = errors + sum(len(lost[c]) for c in word)
            for j, actual in enumerate(word):
                prefix = word[:j]
                data = (s, z, prefix)
                counts[j][data][actual] += mass
                p = trace(prefix)[0]
                v, holes, bad = trace(word[j:])
                _, later_holes, later_bad = trace(word[j+1:])
                actual_hits[j] += mass*len(marks[actual] & later_bad)
                fresh_hits[j] += mass*sum(w*len(m & later_bad)
                                          for w, m in zip(weights, marks))
                max_hits[j] += mass*peak*len(later_bad)
                assert all(v[p[i]] == u[i] for i in indices)
                vhat = tuple(estimate[p.index(i)] for i in indices)
                parity = bool((length-j) % 2)
                choices = []
                for c, m in enumerate(marks):
                    tested += 1
                    hits = sum((h[i, y] != sign(vhat[i], vhat[y])) != parity
                               for i, y in m)
                    assert abs(hits-len(m & bad)) <= errors + len(holes)
                    if c == actual:
                        assert hits >= len(m) - errors - len(later_holes) - len(m & later_bad)
                    if 2*hits >= n:
                        choices.append(c)
                        if 8*budget <= n:
                            assert 8*len(m & bad) >= 3*n
                weight = sum(weights[c] for c in choices)
                if 8*budget <= n:
                    eligible += 1
                    large += len(choices)
                    assert 3*n*weight <= 8*peak*len(bad)
                    if 8*len(marks[actual] & later_bad) <= n:
                        assert actual in choices
                if weight > cap:
                    clipped += 1
                    choices = []
                assert lists.setdefault(data, tuple(choices)) == tuple(choices)

    print("weighted word/sample pairs", len(samples)*len(weights)**length,
          "candidate checks", tested, "steps within budget", eligible,
          "large scores there", large, "lists clipped", clipped)
    assert eligible and large and clipped

    # Exponentiate all entropies after multiplying by the common total
    # weight. This avoids numerical comparisons of logarithms.
    total = sum(sz.values())
    assert total == len(samples)*den**length
    num = div = 1
    for step, joint in enumerate(counts, 1):
        j = step-1
        assert den*actual_hits[j] == fresh_hits[j] <= max_hits[j]
        assert max_hits[j]*den <= total*peak*(length-step)*sum(
            w*b for w, b in zip(weights, faults))
        x = y = 1
        success = independent = 0
        for data, dist in joint.items():
            obs = sum(dist.values())
            for c, value in dist.items():
                x *= (value*den)**value
                y *= (obs*weights[c])**value
            success += sum(dist[c] for c in lists[data])
            independent += obs*sum(weights[c] for c in lists[data])
        assert independent <= total*cap
        # Compare full information with the binary event of membership.
        joint_yes = (success*den)**success
        joint_no = ((total-success)*den)**(total-success)
        ref_yes = independent**success
        ref_no = (total*den-independent)**(total-success)
        assert x*ref_yes*ref_no >= y*joint_yes*joint_no
        num *= x
        div *= y
        print("step", step, "joint mass", f"{success}/{total}",
              "product mass", f"{independent}/{total*den}")
    assert num*prod(v**v for v in sz.values()) == div*(den**length)**total
    print("binary data processing and chain rule verified exactly")


if __name__ == "__main__":
    small_signs()
    for size, colours in ((3, 3), (4, 2), (4, 3)):
        palette(size, colours)
    size_profiles()
    list_test()
