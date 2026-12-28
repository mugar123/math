"""Adversarial checks for color-potential.md. Python 3.10+, standard library.

Run with assertions enabled. Inputs are generated here. Matrices are flat,
in row-major order. Color zero denotes an empty cell. All comparisons use
integers or rational intervals, including the ones involving logarithms.
"""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, permutations, product
from math import isqrt, lcm


UNIT = 1 << 192


def reduced_log(x):
    """Bounds in units of 2^-192 for 1 <= x <= 2 by the atanh series."""
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    z2 = z * z
    term = 2 * UNIT * z
    lower = upper = 0
    for k in range(65):
        summand = term / (2 * k + 1)
        lower += summand // 1
        upper -= (-summand) // 1
        term *= z2
    upper -= (-term / (131 * (1 - z2))) // 1
    return lower, upper


LOG2 = reduced_log(F(2))


@cache
def log_bounds(x):
    """Enclose UNIT*ln(x) for rational x >= 1."""
    x = F(x)
    assert x >= 1
    d = x.numerator.bit_length() - x.denominator.bit_length()
    if x < 1 << d:
        d -= 1
    a, b = reduced_log(x / (1 << d))
    return a + d * LOG2[0], b + d * LOG2[1]


def scalar_checks():
    trials = reciprocal = 0
    for r in (8, 24, 128, 100000, 1 << 76, 8 * (1 << 120) - 8):
        tau = F(1, r)
        tiny = F(1, 1 << 63)
        points = {F(0), tau / 2, tau, tau * 2, tiny, 1 - tiny,
                  F(1, 2), F(1, 2) - tiny, F(1, 2) + tiny, F(1)}
        for p, q in product(points, repeat=2):
            u, v = p + tau, q + tau
            t = v / u
            log_hi = log_bounds(1 + r*q)[1] - log_bounds(1 + r*p)[0] if p != q else 0
            # 2 + ln(t) <= 2*sqrt(t) and (sqrt(u) + sqrt(v))^2 <= 8.
            assert max(0, 2 * UNIT + log_hi)**2 <= 4 * t * UNIT**2
            assert 8 >= u + v and (8 - u - v)**2 >= 4 * u * v
            assert t - 1 - F(log_hi, UNIT) >= (q - p)**2 / (8 * u)
            trials += 1
    for j in (1, 2, 8, 40, 100):
        e = F(1, 1 << j)
        for ratio in (e, 1-e, F(1), 1+e, 1/e):
            h = 1 / (2 * (1 + ratio))
            dh = h * ratio
            drop = h**2 / (1024 * dh)
            assert (1/h - 1/(h+dh)) * (dh+drop) >= F(1, 2048)
            reciprocal += 1
    print(f"Logarithmic inequalities: {trials} scalar cases. Reciprocal bound: {reciprocal} cases.")


def words(length, prefix=(), peak=0):
    """Enumerate colored masks up to bijection of the nonzero colors."""
    if not length:
        yield prefix
        return
    for z in range(peak + 2):
        yield from words(length - 1, prefix + (z,), max(peak, z))


def canonical(t):
    labels = {0: 0}
    return tuple(labels.setdefault(z, len(labels)) for z in t)


@cache
def rectangles(n):
    pairs = tuple(combinations(range(n), 2))
    return [(n*i+a, n*i+b, n*j+a, n*j+b) for (i, j), (a, b) in product(pairs, repeat=2)]


def rainbow_count(t, n):
    count = 0
    for i, j, k, l in rectangles(n):
        if t[i] and t[j] and t[k] and t[l]:
            if len({t[i], t[j], t[k], t[l]}) != 4:
                return -1
            count += 1
    return count


def graph_checks():
    n = 4
    edges = list(combinations(range(n), 2))
    sets = [tuple(i for i in range(n) if m >> i & 1) for m in range(1 << n)]
    graphs = valid = chorded = cases = premise = 0
    for word in words(len(edges)):
        graphs += 1
        t = [0] * n**2
        for z, (i, j) in zip(word, edges):
            t[i*n+j] = t[j*n+i] = z
        cycles = []
        for a, b, c, d in permutations(range(n)):
            colors = (t[n*a+b], t[n*b+c], t[n*c+d], t[n*d+a])
            if all(colors):
                cycles.append(len(set(colors)) == 4)
        count = rainbow_count(t, n)
        assert all(cycles) == (count >= 0)
        if count < 0:
            continue
        valid += 1
        # An undirected cycle gives two transposed rectangles and eight walks.
        assert 4 * count == len(cycles)
        chorded += bool(cycles) and all(word)
        assert sum(bool(z) for z in t) == 2 * sum(bool(z) for z in word)
        for rows, cols in product(sets, repeat=2):
            a = len(rows) * len(cols)
            col_counts = [sum(bool(t[i*n+j]) for i in rows) for j in cols]
            e = sum(col_counts)
            cases += 1
            if not a:
                assert e == 0
                continue
            # Normalize only by the row class size. This is n^2*h after erasure.
            h = F(sum(b*b for b in col_counts), len(rows)) - F(e, 2)
            assert h >= F(e*e, a) - F(e, 2)
            if 2*e > a:
                k = -((-4*n*n) // (2*e - a))
                assert k * (2*e-a) >= 4*n*n and (k-1) * (2*e-a) < 4*n*n
                assert h * k >= n*n
                premise += 1
    assert graphs == 877 and chorded and premise
    print(f"Order 4: {graphs} graph colorings up to relabeling, {valid} rainbow, "
          f"{chorded} valid with complete support. Restricted pairs: {cases}, above half: {premise}.")


def partitions(xs):
    if not xs:
        yield ()
        return
    for part in partitions(xs[1:]):
        yield ((xs[0],),) + part
        for a, block in enumerate(part):
            yield part[:a] + ((xs[0],) + block,) + part[a+1:]


def owners(part):
    return {i: block for block in part for i in block}


def split(part, bit):
    return tuple(group for block in part for flag in (0, 1)
                 if (group := tuple(i for i in block if bit[i] == flag)))


def means(mat, w, part, scale):
    out = [0] * len(mat)
    for block in part:
        for j in range(w):
            total = scale * sum(mat[i*w+j] for i in block)
            value, rem = divmod(total, len(block))
            assert not rem
            for i in block:
                out[i*w+j] = value
    return out


def dot(u, v):
    assert len(u) == len(v)
    return sum(a*b for a, b in zip(u, v))


def diff(u, v):
    return [a-b for a, b in zip(u, v)]


def kept_entries(t, n, k):
    rows = Counter((i//n, z) for i, z in enumerate(t) if z)
    cols = Counter((i%n, z) for i, z in enumerate(t) if z)
    assert sum(m*m for m in cols.values()) <= sum(rows.values()) + n*(n-1)
    repeated, heavy, kept = [], [], []
    for i, z in enumerate(t):
        if not z:
            continue
        if rows[i//n, z] > 1:
            repeated.append(i)
        elif cols[i%n, z] > 4*k:
            heavy.append(i)
        else:
            kept.append(i)
    assert 2*k*len(heavy) <= n*n
    return repeated, heavy, kept


def weights(t, n, part, kept, c, k, scale, stats):
    """Construct W by actually crossing all ordered pairs, including ties."""
    w = max(t)
    by_color = [[0] * (n*n) for _ in range(w)]
    light = [0] * (n*n)
    frequent = [0] * (n*n)
    blocks = []
    for block in part:
        groups = {}
        for cell in kept:
            if cell//n in block:
                groups.setdefault(t[cell]-1, []).append(cell)
        for z, cells in groups.items():
            m = len(cells)
            assert len({i//n for i in cells}) == m
            b = Counter(i%n for i in cells)
            tied = sum(a*a for a in b.values())
            assert tied <= 4*k*m
            stats["vertical"] += tied > m
            stats["cutoff"] += 8*c*k*m == len(block)
            low = 8*c*k*m < len(block)
            stats["rare"] += low
            side = light if low else frequent
            if not low:
                blocks.append((block, z, b, m))
            hits = 0
            for a, d in product(cells, repeat=2):
                pos = (a//n)*n + d%n
                hits += bool(t[pos])
                by_color[z][pos] += scale // m
                side[pos] += scale // m
            assert 2*hits <= m*m + tied
            norm = sum(by_color[z][i*n+j]**2 for i in block for j in range(n))
            assert m * norm == scale**2 * tied
    assert all(dot(v, v) <= 4*len(part)*k*scale**2 for v in by_color)
    total = [x+y for x, y in zip(light, frequent)]
    assert sum(total) == len(kept)*scale and dot(total, total) <= c*(n*scale)**2
    assert 8*k*sum(light) <= n*n*scale
    return by_color, light, frequent, total, blocks


@cache
def log_cell(p, r, s):
    return log_bounds(F(s + r*p, s))


def potential_drop(bp, bq, s, c, k, n):
    r = 8*c*k
    lo = hi = top = bottom = 0
    cost = F(0)
    for (p, q), a in Counter(zip(bp, bq)).items():
        pl, ph = log_cell(p, r, s)
        ql, qh = log_cell(q, r, s)
        top += a * ph
        bottom += a * ql
        if p != q:
            lo += a * (pl - qh)
            hi += a * (ph - ql)
            cost += F(a*r*(q-p)**2, s*(s+r*p))
    assert 0 <= lo <= hi and 0 <= bottom <= top
    assert top <= n*n*c * (UNIT + log_bounds(1+8*k)[0])
    assert cost * UNIT <= 8 * lo
    return lo, hi, cost


def check_pair(t, n, p, q, stats, k=None, c=None, chosen=None):
    """Audit P -> Q and every bit split needed if the product is too small.

    The scale s clears both a block denominator and an averaging denominator.
    h and dh are stored in units of 1/M, M = n^2*s^2. The potential drop
    is enclosed in units of 1/(n^2*UNIT).
    """
    stats["pairs"] += 1
    w = max(t)
    c = c or max(1, (w+n-1)//n)
    assert w <= c*n
    s = lcm(2, *range(1, n+1))**2
    M = (n*s)**2
    a = [int(bool(z)) for z in t]
    ap, aq = (means(a, n, part, s) for part in (p, q))
    h = dot(ap, ap) - sum(a) * s**2 // 2
    assert h == sum(s * (ap[i]-s//2) for i in range(n*n) if a[i])
    if k is None:
        k = (M + h - 1) // h if h > 0 else 1
    da = diff(aq, ap)
    dh = dot(da, da)
    assert dh == dot(aq, aq) - dot(ap, ap) and 2*(h+dh) <= M
    old, new = owners(p), owners(q)
    assert set(old) == set(new) == set(range(n))
    assert all(len({old[i] for i in block}) == 1 for block in q)
    repeated, heavy, kept = kept_entries(t, n, k)
    stats["row_discard"] += len(repeated)
    stats["col_discard"] += len(heavy)
    assert sum(2*ap[i]-s for i in repeated) <= 2*s*len(p)*n
    assert 2*k*sum(2*ap[i]-s for i in heavy) <= s*n*n
    for x, z in {(i//n, t[i]) for i in repeated}:
        cols = [y for y in range(n) if t[x*n+y] == z]
        assert all(sum(a[u*n+y] for y in cols) <= 1 for u in range(n) if u != x)
        assert len(old[x])*sum(2*ap[x*n+y]-s for y in cols) <= 2*s*len(cols)
    by_z, light, frequent, total, blocks = weights(t, n, p, kept, c, k, s, stats)
    assert dot(ap, total) == s*sum(ap[i] for i in kept)
    scaled_a = [s*v for v in a]
    corr = dot(diff(ap, scaled_a), total)
    error = F(n*n, 4*k) + len(p)*n + 2*k*c*n*len(p)
    assert corr >= h - error*s**2
    if n >= 16*c*len(p)*k*k and k*h >= M:
        assert error*s*s <= F(h, 2) and 2*corr >= h
    b = [0] * (n*w)
    for i in kept:
        b[(i//n)*w+t[i]-1] += 1
    assert sum(b) == len(kept) and all(v in (0, 1) for v in b)
    bp, bq = (means(b, w, part, s) for part in (p, q))
    assert sum(bp) == sum(bq) == s*len(kept)
    for block in p:
        for z in range(w):
            assert sum(bq[x*w+z] for x in block) == len(block)*bp[block[0]*w+z]
    lo, hi, cost = potential_drop(bp, bq, s, c, k, n)
    dw = diff(means(frequent, n, q, 1), means(frequent, n, p, 1))
    assert dot(da, dw) == dot(da, frequent)
    direct = [0] * (n*n)
    row_bound = [F(0)] * n
    for block, z, multiplicities, m in blocks:
        for x in block:
            index = x*w+z
            db = bq[index]-bp[index]
            row_bound[x] += F(s*db*db, bp[index])
            for y, count in multiplicities.items():
                value, rem = divmod(count*db, m)
                assert rem == 0
                direct[x*n+y] += value
    assert direct == dw
    assert all(sum(u*u for u in dw[x*n:x*n+n]) <= row_bound[x] for x in range(n))
    assert sum(row_bound) <= 2*s*s*cost
    assert dot(dw, dw) * UNIT <= 16*s*s*lo
    light_pair, full_pair = dot(da, light), dot(da, total)
    assert 8*k*abs(light_pair) <= M
    assert max(0, 8*k*abs(full_pair)-M)**2 * UNIT <= 16*(8*k*s)**2 * dh * lo
    stats["both_change"] += bool(dh and lo)
    stats["light_pair"] += bool(light_pair)
    stats["negative"] += full_pair < 0
    stats["positive"] += full_pair > 0
    if dh:
        # A deliberate mutation: rebuild W after refining and compare.
        rebuilt = weights(t, n, q, kept, c, k, s, Counter())[3]
        stats["stale"] += dot(da, rebuilt) != full_pair

    # Tiny boards need not meet the size hypothesis. Test the split only
    # under the actual input inequalities, checked above rather than assumed.
    if k*h < M or 2*corr < h:
        assert chosen is None
        return None
    stats["corr"] += 1
    if 1024*dh*lo*s*s >= h*h*UNIT:
        assert 2048*dh*(dh*UNIT + s*s*lo) >= h*(h+dh)*UNIT
        stats["product"] += 1
        return F(h, M), F(h+dh, M), F(lo, UNIT*n*n)
    assert 1024*dh*hi*s*s < h*h*UNIT
    assert 4*abs(full_pair) <= h
    gaps = [dot(diff(aq, scaled_a), v) for v in by_z]
    assert sum(gaps) == corr + full_pair and 4*sum(gaps) >= h
    candidates = [z for z, gap in enumerate(gaps) if 4*c*n*gap >= h]
    assert candidates and (chosen is None or chosen in candidates)
    for z in candidates:
        finer = split(q, b[z::w])
        assert len(q) < len(finer) <= 2*len(q)
        ar = means(a, n, finer, s)
        assert means(by_z[z], n, finer, 1) == by_z[z]
        assert dot(diff(aq, ar), by_z[z]) == gaps[z]
        increase = dot(ar, ar)-dot(aq, aq)
        assert 64*c*c*len(p)*k*M*increase >= h*h
        assert 64*c*c*len(p)*k**3*increase >= M
        stats["splits"] += 1
    return None


def exhaustive_tables():
    stats = Counter()
    valid = improper = full = seen_words = reps = 0
    seen = set()
    perms = list(permutations(range(3)))
    maps = [tuple(3*i+j for i in u for j in v) for u, v in product(perms, repeat=2)]
    parts = list(partitions(tuple(range(3))))
    pairs = [(p, q) for p, q in product(parts, repeat=2)
             if all(len({owners(p)[i] for i in block}) == 1 for block in q)]
    assert len(parts) == 5 and len(pairs) == 12
    for t in words(9):
        seen_words += 1
        count = rainbow_count(t, 3)
        if count < 0:
            continue
        valid += 1
        full += count > 0
        improper += any(len(set(line) - {0}) < sum(map(bool, line))
                        for i in range(3) for line in (t[3*i:3*i+3], t[i::3]))
        if t in seen:
            continue
        reps += 1
        seen.update(canonical(t[i] for i in m) for m in maps)
        for p, q in pairs:
            check_pair(t, 3, p, q, stats)
    assert seen_words == 115975 and len(seen) == valid
    assert stats["splits"] and stats["product"] and stats["stale"]
    print(f"Order 3: {seen_words} tables up to color relabeling, {valid} rainbow, "
          f"{improper} improper, {full} with a full rectangle among rainbow tables.")
    print(f"After row and column permutations: {reps} representatives, {stats['pairs']} "
          f"nested pairs, {stats['both_change']} with both potentials changing.")
    print(f"Pairing signs: {stats['negative']} negative, {stats['positive']} positive. "
          f"Recomputing weights at Q changes {stats['stale']} pairings.")
    print(f"Measured correlation and h threshold: {stats['corr']} pairs, "
          f"{stats['product']} meeting (7), {stats['splits']} admissible bit splits tested.")


def targeted_checks():
    for n, k in ((16, 1), (2, 4)):
        t = [int(i%n == 0) for i in range(n*n)]
        p = (tuple(range(n)),)
        assert rainbow_count(t, n) == 0 and means(t, n, p, 1) == t
        h = F(dot(t, t), n*n) - F(sum(t), 2*n*n)
        assert h == F(1, 2*n) > 0
        assert (n >= 16*k*k) != (k*h >= 1)
        check_pair(t, n, p, tuple((x,) for x in range(n)), Counter(), k=k)
    print("Stationary one-column boards: n=16, K=1 fails the h premise. "
          "n=2, K=4 fails the size premise.")

    n = 17
    t = [0] * (n*n)
    for i in range(5):
        t[n*i] = 1
    t[1] = 1
    for i in range(5, 9):
        t[n*i+2] = 2
    for triple in [(7, 3, 3), (8, 4, 3), (9, 5, 4), (10, 5, 4), (11, 5, 4),
                   (12, 6, 5), (13, 7, 5), (10, 8, 6), (13, 8, 6), (11, 9, 7),
                   (12, 9, 7), (1, 10, 8), (1, 11, 9), (5, 10, 10), (5, 11, 11),
                   (14, 15, 12), (15, 14, 12), (14, 16, 13), (16, 14, 13),
                   (15, 16, 14), (16, 15, 14)]:
        x, y, z = triple
        t[n*x+y] = z
    assert rainbow_count(t, n) == 1
    repeated, heavy, kept = kept_entries(t, n, 1)
    assert repeated == [0, 1] and heavy == [n*i for i in range(1, 5)]
    assert all(n*i+2 in kept for i in range(5, 9))
    # A row-first deletion followed by fresh column counts wrongly keeps four.
    erasure = [0 if i in repeated else z for i, z in enumerate(t)]
    assert set(kept_entries(erasure, n, 1)[2]) - set(kept) == set(heavy)
    stats = Counter()
    xs = tuple(range(n))
    for p in [(xs,), (xs[:8], xs[8:]), (xs[:1], xs[1:]), (xs[:-1], xs[-1:]),
              (xs[::2], xs[1::2]), (xs[:4], xs[4:12], xs[12:])]:
        qs = {p, tuple((x,) for x in xs)}
        for i in range(n):
            qs.add(split(p, [x == i for x in xs]))
        for z in range(1, max(t)+1):
            qs.add(split(p, [z in t[x*n:x*n+n] for x in xs]))
        for i in range(5):
            qs.add(split(p, [x >> i & 1 for x in xs]))
        for q, (c, k) in product(sorted(qs), ((1, 1), (2, 1), (1, 2), (3, 7))):
            check_pair(t, n, p, q, stats, k, c)
    for key in ("light_pair", "cutoff", "vertical", "rare", "col_discard"):
        assert stats[key]
    print(f"Order 17: {stats['pairs']} partition and parameter choices, "
          f"{stats['rare']} nonempty blocks below tau, {stats['cutoff']} at tau, "
          f"{stats['light_pair']} nonzero light contributions.")
    print("Original column frequencies discard four further cells after the repeated row group.")


def round_checks():
    # A triangle of transposed colors has two different blank crosses for
    # every color. Add either an improper row or a kept vertical pair.
    triangle = (0, 1, 2, 1, 0, 3, 2, 3, 0)
    for n in (4, 5):
        t = [0] * (n*n)
        for x, y in product(range(3), repeat=2):
            t[n*x+y] = triangle[3*x+y]
        t[3*n+3] = 1
        t[3*n if n == 4 else 4*n+3] = 1
        assert rainbow_count(t, n) == 0
        p = ((0, 1, 2), tuple(range(3, n)))
        q = split(p, [x in (0, 1) or n == 5 and x >= 3 for x in range(n)])
        check_pair(t, n, p, p, Counter(), n*n, chosen=0)
        assert check_pair(t, n, p, q, Counter(), n*n)

    # Exercise multiple consecutive rounds under measured (4). These tiny
    # boards do not have the size needed to force (4) from its hypotheses.
    n, k = 18, 54
    p = tuple(tuple(range(i, i+3)) for i in range(0, n, 3))
    t = [0] * (n*n)
    for x, y in product(range(n), repeat=2):
        if x//3 == y//3 and x != y:
            t[x*n+y] = 3*(x//3) + triangle[3*(x%3)+y%3]
    assert rainbow_count(t, n) == 0
    chain = []
    for r in range(3):
        z = 3*r
        check_pair(t, n, p, p, Counter(), k, chosen=z)
        q = split(p, [z+1 in t[x*n:x*n+n] for x in range(n)])
        h, hp, psi = check_pair(t, n, p, q, Counter(), k)
        assert h*n*n == 6+r and hp*n*n == 7+r
        chain.append((h, hp, psi))
        p = q
    left = sum(1/h-1/hp for h, hp, _ in chain)
    right = sum(hp-h+psi for h, hp, psi in chain)
    assert left == 1/chain[0][0] - 1/chain[-1][1] <= k
    assert 2048*left*right >= len(chain)**2
    assert right <= 2 + F(log_bounds(1+8*k)[0], UNIT)
    print("Measured (4) drives a split on each of two improper boards and "
          "three successive rounds at n=18, K=54, with n^2*h = 6, 7, 8, 9.")

    # One longer round, by direct sums of identical 3x3 blocks on disjoint
    # rows, columns and palettes. Every quantity below is unnormalized.
    blocks = 4096
    n, k = 3*blocks, 9*blocks
    s = 36
    a = [int(bool(z)) for z in triangle]
    b = [int(z in triangle[3*i:3*i+3]) for i in range(3) for z in range(1, 4)]
    p = ((0, 1, 2),)
    q = split(p, b[::3])
    by_z, _, _, total, _ = weights(triangle, 3, p, kept_entries(triangle, 3, k)[2],
                                    1, k, s, Counter())
    ap, aq = (means(a, 3, part, s) for part in (p, q))
    bp, bq = (means(b, 3, part, s) for part in (p, q))
    lo, hi, _ = potential_drop(bp, bq, s, 1, k, 3)
    h0 = F(dot(ap, ap), s*s) - F(sum(a), 2)
    dh = F(dot(aq, aq)-dot(ap, ap), s*s)
    old = diff(ap, [s*x for x in a])
    current = diff(aq, [s*x for x in a])
    assert h0 == dh == 1 and h0*blocks*k == n*n
    assert dot(old, total) == s*s and 2*dot(current, total) == s*s
    assert dot(current, by_z[0]) == 0
    assert all(3*dot(old, v) == s*s for v in by_z)
    h = h0*blocks
    for t in range(blocks+1):
        # t blocks have already been split using their first color.
        if 1024*t*t*dh*lo >= h*h*UNIT:
            assert 2048*t*t*dh*(dh*UNIT+lo) >= h*(h+t*dh)*UNIT
            break
        assert 1024*t*t*dh*hi < h*h*UNIT
        frozen = F(t*dot(current, total) + (blocks-t)*dot(old, total), s*s)
        assert 4*abs(frozen-h) <= h and 4*frozen >= h and t < blocks
        assert 4*n*dot(old, by_z[0]) >= h*s*s
        assert 64*blocks*k*n*n*dh >= h*h
    assert 1 < t < blocks
    print(f"One direct sum with {blocks} blocks: (7) first holds after {t} "
          "successive splits on previously untouched blocks.")


def log_star(n):
    """Exact for integers because all tower thresholds T_j(1) are integers."""
    count = 0
    while n > 1:
        n = (n-1).bit_length()
        count += 1
    return count


def minimal_height(c, k):
    a, b = log_bounds(1+8*k)
    lo, hi = (2048*c*k*(2*UNIT+x) for x in (a, b))
    j = isqrt(lo // UNIT)+1
    assert (j-1)**2 * UNIT <= lo <= hi < j*j*UNIT
    return j


def tower_checks():
    t = 1
    for j in range(1, 6):
        t = 1 << t
        assert log_star(t) == j and log_star(t+1) == j+1
    ties = 0
    for b in (3, 5, 23, 512, 2048, 65536):
        n = 1 << b
        assert log_star(n) == log_star(b)+1
        ties += log_star(n-1) == log_star(n)
    assert ties == 6
    heights = Counter()
    grid = tuple(range(1, 17)) + (64, 128, 1024, 1 << 20, 1 << 48)
    for c, k in product(grid, repeat=2):
        j = minimal_height(c, k)
        old = 17*c*k
        heights[(j > old) - (j < old)] += 1
        start = 512*c*c*k**3
        old_start = 32*c*k*k
        assert old_start < start <= old_start**2 and start.bit_length() <= old_start
        for parts in (1, 2, 3, 5, 42, 2**64+1):
            n = 16*c*parts*k*k
            error = parts*n + F(n*n, 4*k) + 2*k*c*n*parts
            assert 16*k*error <= 7*n*n
            v = 256*c*c*parts*k**3
            splits = 128*c*c*parts*k**3
            assert n <= v and (parts > 2 or v <= start)
            assert v == 2*splits and v.bit_length() <= v//2
            assert splits * F(1, 64*c*c*parts*k**3) == 2
    assert heights[-1] and heights[1]
    print(f"Tower check: {6*len(grid)**2} round budgets, {ties} strict-comparison "
          f"examples. Heights lower/equal/higher than 17CK: {heights[-1]}/{heights[0]}/{heights[1]}.")
    for c, k in ((1, 4), (1, 1024), (1024, 4)):
        print(f"  C={c}, K={k}: least J={minimal_height(c,k)}, previous height={17*c*k}.")


def floor_ratio(num, den_lo, den_hi):
    low, high = num // den_hi, num // den_lo
    assert low == high
    return low


def asymptotic_checks():
    # L is the symbolic value of log-star, never a floating-point estimate.
    # Both sufficient choices used here are also justified in the report.
    used = trivial = fixed = 0
    for j, offset in product((10, 11, 12, 13, 16, 20, 30, 40, 50), (-1, 0, 1)):
        L = 2**j + offset
        J = L//2
        assert log_star(512*L**10) + J < L
        lo, hi = log_bounds(2*L)
        r = 1 << 18
        last = floor_ratio(L*L*UNIT, r*lo, r*hi)
        for c in sorted({1, 2, 3, max(1, last-1), max(1, last), last+1, L, L*L}):
            k = floor_ratio(L*L*UNIT, r*c*lo, r*c*hi)
            if not k:
                assert r*c*lo > L*L*UNIT
                trivial += 1
                continue
            assert max(c, k) <= L*L
            assert J >= minimal_height(c, k) and J + log_star(512*c*c*k**3) < L
            assert 2*L*L*UNIT <= 4*k*r*c*lo
            used += 1
        for k in (6, 11, 101, 1001, 65537):
            lo, hi = log_bounds(1+8*k)
            r = (1 << 16) * k
            c = floor_ratio(L*L*UNIT, r*(2*UNIT+lo), r*(2*UNIT+hi))
            if c > 0:
                assert J >= minimal_height(c, k) and J + log_star(512*c*c*k**3) < L
                assert 2*c*r*(2*UNIT+lo) >= L*L*UNIT
                fixed += 1
    print(f"Asymptotic choices: {used} positive K, {trivial} trivial K=0, "
          f"{fixed} positive palette factors for fixed edge excess.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    scalar_checks()
    graph_checks()
    exhaustive_tables()
    targeted_checks()
    round_checks()
    tower_checks()
    asymptotic_checks()
