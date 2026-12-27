"""Exact finite checks of the overlap chain in anclas.md."""
from fractions import Fraction
from itertools import combinations
from math import comb


def ratio(a, b, j):
    return Fraction(comb(a, j), comb(b, j))


def coefficient(n, s, d, overlap):
    return sum((-1)**j * comb(d, j) * ratio(overlap, s, d-j)
               * ratio(s-overlap, n-s, j) for j in range(d+1))


def chain(n, s, block):
    assert s % block == 0 and n % block == 0
    m = min(s, n-s)
    weights = [(block*i, Fraction(comb(s//block, i)
                                  * comb((n-s)//block, s//block-i),
                                  comb(n//block, s//block)))
               for i in range(s//block+1)]
    values = [sum(w*coefficient(n, s, d, t) for t, w in weights if w)
              for d in range(m+1)]
    assert sum(w for _, w in weights) == 1
    assert values[0] == 1 and values[1] == 0 and min(values) >= 0
    assert sum((comb(n, d)-comb(n, d-1))*values[d]
               for d in range(1, m+1)) + 1 == Fraction(comb(n, s),
                                                        comb(n//block, s//block))
    if n <= 16:
        labels = list(combinations(range(n//block), s//block))
        weights2 = [sum(len(set(a).intersection(b))*block == t
                        for a in labels for b in labels)
                    for t, _ in weights]
        assert [Fraction(v, len(labels)**2) for v in weights2] == [w for _, w in weights]
        u = frozenset(range(s))
        pairs = [(j, j+s) for j in range(m)]
        numerators = [[0] * (s+1) for _ in range(m+1)]
        denoms = [0] * (s+1)
        for T in combinations(range(n), s):
            overlap = len(u.intersection(T))
            denoms[overlap] += 1
            v = 1
            numerators[0][overlap] += v
            for d, (x, y) in enumerate(pairs, 1):
                v *= (x in T)-(y in T)
                numerators[d][overlap] += v
        for d in range(m+1):
            for t, count in enumerate(denoms):
                if count:
                    assert coefficient(n, s, d, t) == Fraction(numerators[d][t], count)
    print(f'N={n}, s={s}, b={block}. Largest nonconstant eigenvalue {max(values[1:])}.')


if __name__ == '__main__':
    print('Deterministic exact rational checks.')
    for params in [(8, 4, 2), (12, 4, 2), (12, 6, 3), (16, 8, 2),
                   (16, 4, 4), (32, 16, 2), (48, 12, 3), (96, 24, 6)]:
        chain(*params)
