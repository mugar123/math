"""Integer checks for the five-letter argument. Run from the problem directory."""
from collections import Counter
from itertools import permutations, product


def subgroups():
    def even(g):
        return sum(x > y for i, x in enumerate(g) for y in g[i + 1:]) % 2 == 0

    letters = list(permutations(range(5)))
    index = {x: i for i, x in enumerate(letters)}
    table = [[index[tuple(g[j] for j in h)] for h in letters] for g in letters]
    inv = [row.index(0) for row in table]
    group = frozenset(i for i, perm in enumerate(letters) if even(perm))

    def generate(elements):
        seen, todo = {0}, [0]
        while todo:
            x = todo.pop()
            for g in elements:
                y = table[x][g]
                if y not in seen:
                    todo.append(y)
                    seen.add(y)
        return frozenset(seen)

    def comm(g, h):
        return table[inv[table[h][g]]][table[g][h]]

    def derived(H):
        return generate({comm(g, h) for g in H for h in H})

    comms = Counter(comm(g, h) for g in range(120) for h in range(120))
    assert set(comms) == group
    print("S5 pair commutators", sum(comms.values()), "range", len(comms))
    trivial = frozenset([0])
    todo, seen = [trivial], {trivial}
    while todo:
        H = todo.pop()
        for g in group - H:
            K = generate(H | {g})
            if K not in seen:
                todo.append(K)
                seen.add(K)
    summary = Counter()
    for H in seen:
        N = derived(H)
        summary[len(H), len(N)] += 1
        if H == group:
            assert N == group
            continue
        assert derived(N) == trivial
        if N == trivial:
            if len(H) == 4:
                assert all(table[g][g] == 0 for g in H)
            else:
                assert len(H) in (1, 2, 3, 5)
            continue
        m = len(H) // len(N)
        assert (len(N), m) in ((3, 2), (5, 2), (4, 3))
        for g in H - N:
            assert len(generate([g])) == m
            assert all(comm(g, a) for a in N - {0})
    print("A5 subgroups by order, derived order", sorted(summary.items()))


def field(q):
    if q == 4:
        def mul(x, y):
            v = (x if y & 1 else 0) ^ (x << 1 if y & 2 else 0)
            return v ^ (7 if v & 4 else 0)

        def sub(x, y):
            return x ^ y
    else:
        def mul(x, y):
            return x * y % q

        def sub(x, y):
            return (x - y) % q
    return mul, sub


def diagonal(q):
    # Compare T^-1 D_x T and D_y after multiplying on the left by T.
    mul, sub = field(q)

    def rank(T):
        a, b, c, d = T
        if mul(a, d) != mul(b, c):
            return 2
        return int(any(T))

    def diff(T, x, y):
        return rank([mul(z, sub(x[t // 2], y[t % 2])) for t, z in enumerate(T)])

    def mask(x, a):
        return tuple(int(t == a) for t in x)

    bits = list(product(range(2), repeat=2))
    symbols = [1, 2, 3] if q == 4 else [1, q - 1]
    words = list(product(symbols, repeat=2))
    count, conjugacies, tests = 0, 0, 0
    for T in product(range(q), repeat=4):
        if rank(T) != 2:
            continue
        count += 1
        error = {}
        for x in bits:
            error[x] = min((diff(T, x, y), y) for y in bits)
        if max(z[0] for z in error.values()) == 0:
            conjugacies += 1
            assert any(all(error[x][1] == x[::step] for x in bits) for step in (1, -1))
        for x in words:
            for y in words:
                r = diff(T, x, y)
                for a in symbols:
                    # A zero difference stays zero under polynomial calculus.
                    # In this small dimension every positive error costs at most 2.
                    assert diff(T, mask(x, a), mask(y, a)) <= (len(symbols)-1)*r
                    tests += 1
    assert count == (q*q-1)*(q*q-q)
    assert conjugacies == 2*(q-1)**2
    print("field, GL(2), diagonal normalizers, indicator tests", q, count, conjugacies, tests)


def affine_restriction():
    # The diagonal translations and a common scalar on F4^2.
    # In coordinates (x, x+y), the two orbits use y=0 and y in F4*.
    mul, sub = field(4)
    for x, y, v in product(range(4), repeat=3):
        for j, a in enumerate((1, 2, 3)):
            z1 = sub(mul(a, x), v)
            z2 = sub(mul(a, x ^ y), v)
            assert z1 ^ z2 == mul(a, y)
            assert mul(a, y) == (0 if y == 0 else (1, 2, 3)[(j + y - 1) % 3])
            assert mul(mul(a, y), mul(a, y)) == mul(mul(a, a), mul(y, y))

    # Integer variance components on the two orbits. Scale by 16^2*3^2*2^5.
    # The old mean-zero space costs 5, the new active one 2, the base bit of
    # order three costs 2. Thus all old nonconstant costs drop by at least 1.
    scale = 16**2 * 3**2 * 2**5
    equality = 0
    worst = scale
    for A in range(1 << 16):
        size = A.bit_count()
        mean2 = scale * size * size // 256
        norm2 = scale * size // 16
        old = mean2 + (norm2 - mean2) // 32
        new, total = 0, 0
        for orbit in ((0,), (1, 2, 3)):
            t = len(orbit)
            rows = [sum((A >> (4*x+(x^y))) & 1 for y in orbit) for x in range(4)]
            cols = [sum((A >> (4*x+(x^y))) & 1 for x in range(4)) for y in orbit]
            m = sum(rows)
            assert m == sum(cols)
            c = scale*m*m//((4*t)**2)
            v = scale*m//(4*t)
            main_x = scale*sum(z*z for z in rows)//(4*t*t)-c
            main_y = scale*sum(z*z for z in cols)//(16*t)-c
            interaction = v - c - main_x - main_y
            assert min(main_x, main_y, interaction) >= 0
            weighted = c + (main_x+main_y)//4 + interaction//16
            assert weighted*t % 4 == 0
            new += weighted*t//4
            total += v*t//4
        assert total == norm2
        margin = new - old - (norm2-mean2)//32
        assert margin >= 0
        equality += int(margin == 0)
        if margin:
            worst = min(worst, margin)
    print("F4^2 domains, sharp strict-gain bounds, min positive scaled margin",
          1 << 16, equality, worst)


def mixed_moments():
    # One disjoint coordinate plane at each of three different primes.
    # Pick a nonzero scalar multiple on one plane at a time. At each prime
    # the two indices cancel exactly when the multipliers are opposite.
    symbols = [(p, u) for p in (2, 3, 5) for u in range(1, p)]
    histogram = []
    for m in (2, 3, 4, 5, 6):
        zero = paired = 0
        for terms in product(symbols, repeat=m):
            if any(sum(u for q, u in terms if q == p) % p for p in (2, 3, 5)):
                continue
            zero += 1
            if all(sum(q == p for q, u in terms) in (0, 2) for p in (2, 3, 5)):
                paired += 1
        # The unnormalized sum of all nonzero characters at prime p is
        # p-1 at the origin and -1 elsewhere. This is a separate calculation.
        moment = sum((sum(p * int(u == 0) - 1 for p, u in zip((2, 3, 5), x)))**m
                     for x in product(range(2), range(3), range(5)))
        assert 30*zero == moment
        histogram.append((m, zero, paired))
    assert histogram[0] == (2, 7, 7)
    assert histogram[1][1] > 0 and histogram[1][2] == 0
    print("finite moments (arity, all zero sums, disjoint plane pairs)", histogram)


if __name__ == "__main__":
    subgroups()
    for q in (3, 4, 5):
        diagonal(q)
    affine_restriction()
    mixed_moments()
