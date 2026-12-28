"""Small exact checks for alternating-moments, alternating-limits and bilinear-crossings.

No asymptotic conclusion is inferred from these counts. Bit i uses weight 2**i.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb
from random import Random


def parity(v):
    return v.bit_count() & 1


def basis(items):
    pivots = {}
    for value in items:
        while value:
            index = value.bit_length() - 1
            if index not in pivots:
                pivots[index] = value
                break
            value ^= pivots[index]
    return tuple(pivots.values())


def span(vectors):
    values = [0]
    for v in vectors:
        values += [x ^ v for x in values]
    return values


def bilinear(coeff, x, y):
    result = 0
    for (a, b), z in coeff.items():
        if ((x >> a & y >> b) ^ (x >> b & y >> a)) & 1:
            result ^= z
    return result


def supports(d, k, coeff):
    vectors = []
    for c in range(1 << k):
        vectors.append(basis(sum(parity(c & coeff.get((min(i, j), max(i, j)), 0)) << i
                                 for i in range(d)) for j in range(d)))
    return vectors


def walsh(f, x):
    return sum((-1 if parity(x & y) else 1) * a for y, a in enumerate(f))


def exact_restrictions(rng):
    # Every check averages over all common output translates and all row cosets.
    count = kernels = strict = directions = 0
    for d, k, trial in product(range(3, 7), range(1, 4), range(7)):
        del trial
        while True:
            coeff = {e: rng.randrange(1 << k) for e in combinations(range(d), 2)}
            if len(basis(coeff.values())) == k:
                break
        sup = supports(d, k, coeff)
        space = list(range(1 << d))
        out = list(range(1 << k))
        chosen = sorted(rng.sample(space, rng.randrange(2, len(space) + 1)))
        f = {i: [rng.randrange(2) for _ in out] for i in chosen}
        ff = {(i, c): walsh(f[i], c) for i in chosen for c in out}
        # Check the operator identity including its row and output normalizations.
        for i in chosen:
            h = [sum(f[j][x ^ bilinear(coeff, i, j)] for j in chosen) for x in out]
            for c in out:
                direct = sum(ff[j, c] * (-1) ** parity(c & bilinear(coeff, i, j))
                             for j in chosen)
                assert walsh(h, c) == direct
        E = basis(rng.sample(space[1:], rng.randrange(1, d)))
        F = basis([x for x in space if not any(parity(x & v) for v in E)])
        pairs = tuple(combinations(range(len(F)), 2))
        smaller = {e: bilinear(coeff, F[e[0]], F[e[1]]) for e in pairs}
        new_sup = supports(len(F), k, smaller)
        kernel = [c for c in out if not new_sup[c]]
        new_basis = basis(smaller.values())
        assert len(kernel) << len(new_basis) == 1 << k
        if len(kernel) >= 2:
            kernels += 1
        meet = [len(basis(E + sup[c])) < len(E) + len(sup[c]) for c in out]
        assert all((len(new_sup[c]) < len(sup[c])) == meet[c] for c in out)
        # One value of c per character on the new output.
        classes = {}
        for c in out:
            signature = tuple(parity(y & c) for y in new_basis)
            classes.setdefault(signature, []).append(c)
        new_space = span(new_basis)
        after = old = increment = Fraction()
        reps = {}
        for i in chosen:
            key = tuple(parity(i & u) for u in E)
            reps.setdefault(key, i)
            a = reps[key]
            shift = bilinear(coeff, a, i ^ a)
            for j in chosen:
                if not any(parity((i ^ j) & u) for u in E):
                    assert bilinear(coeff, i, j) == (bilinear(coeff, i ^ a, j ^ a)
                                                     ^ shift ^ bilinear(coeff, a, j ^ a))
            for c in out:
                term = Fraction(ff[i, c] ** 2, (1 << len(sup[c])) * len(out) ** 2)
                old += term
                if meet[c]:
                    increment += term
            for chars in classes.values():
                c = chars[0]
                squared = sum(sum(f[i][x ^ z ^ shift] * (-1) ** parity(x & c)
                                  for x in new_space) ** 2 for z in out)
                energy = Fraction(squared, len(new_space) ** 2 * len(out))
                assert energy == Fraction(sum(ff[i, j] ** 2 for j in chars), len(out) ** 2)
                after += energy / (1 << len(new_sup[c]))
                directions += 1
        assert after >= old + increment
        strict += after > old + increment
        count += 1
    print(f"restriction instances={count} nontrivial kernels={kernels}"
          f" restricted Fourier energies={directions} strict improvements={strict}")


def moments():
    # Exhaustive exterior square in dimension four. Rank two forms are planes.
    d = 4
    coeff = {e: 1 << pos for pos, e in enumerate(combinations(range(d), 2))}
    sup = supports(d, 6, coeff)
    counts = Counter(len(u) for u in sup)
    assert counts == {0: 1, 2: 35, 4: 28}
    for x, y in product(range(1 << d), repeat=2):
        xx = sum(t for (a, b), t in coeff.items() if (x >> a & x >> b) & 1)
        yy = sum(t for (a, b), t in coeff.items() if (y >> a & y >> b) & 1)
        z = x ^ y
        zz = sum(t for (a, b), t in coeff.items() if (z >> a & z >> b) & 1)
        assert xx ^ yy ^ zz == bilinear(coeff, x, y)
    planes = [i for i in range(64) if len(sup[i]) == 2]
    sums = Counter()
    for a, b in product(planes, repeat=2):
        direct = len(basis(sup[a] + sup[b])) == 4
        assert direct == (len(sup[a ^ b]) == 4)
        if direct:
            sums[a ^ b] += 1
    assert len(sums) == 28 and set(sums.values()) == {20}
    print("four-bit exterior square: ranks", sorted(counts.items()),
          "ordered direct splits per full rank form", next(iter(sums.values())))
    # The admissible subspace spanned by disjoint coordinate planes has
    # C <= 1 in (1). Its normalized rank-two sum is a sum of independent signs.
    print("blocks  fourth moment  sixth moment  squared norm of star square")
    for m in (1, 2, 4, 8, 16, 64, 256):
        def moment(power):
            return Fraction(sum(comb(m, j) * (m - 2*j)**power for j in range(m + 1)),
                            (1 << m) * m**(power // 2))
        fourth, sixth = moment(4), moment(6)
        assert fourth == 3 - Fraction(2, m)
        assert sixth == 15 - Fraction(30, m) + Fraction(16, m*m)
        star = Fraction(4 * comb(m, 2), m*m)
        assert star == fourth - 1
        print(m, fourth, sixth, star)


def dihedral():
    # The square, acting on four residues by x -> (-1)^b x + a.
    perms = [tuple((a+(-1)**b*x) % 4 for x in range(4))
             for a, b in product(range(4), range(2))]
    total = compatible = 0
    for i, j in product(range(8), repeat=2):
        # Quotient coordinates are (a mod 2,b). Central shifts are 0,2.
        comm = 2 * (((i >> 1) & j & 1) ^ ((j >> 1) & i & 1))
        p, q = perms[i], perms[j]
        for x in range(4):
            assert q[p[(x+comm) % 4]] == p[q[x]]
        images = [[{s[x] for x in range(4) if (u >> x) & 1} for u in range(16)]
                  for s in (p, q)]
        for a, b in product(range(16), repeat=2):
            left = not (images[0][b] & images[1][a])
            right = not any(((a >> p[x]) & (b >> q[(x+comm) % 4])) & 1
                            for x in range(4))
            assert left == right
            total += 1
            compatible += left
    print(f"square symmetries: pairs with domains={total} disjoint={compatible}")


if __name__ == "__main__":
    exact_restrictions(Random(8101228))
    moments()
    dihedral()

