"""Compare A352667 revision 22 against direct unrestricted-part KK counts."""
from math import comb, isqrt
from pathlib import Path
from runpy import run_path


def candidates(n):
    for s in range(n // 2 + 1):
        t = n - s
        for a in range(s // 2 + 1):
            b = s - a
            for c in range(t // 2 + 1):
                d = t - c
                if s == t and a > c:
                    continue
                yield (a, b, c, d)


def count(p):
    a, b, c, d = p
    return ((comb(a, 2) * b + comb(b, 2) * a) * (c + d)
            + (comb(c, 2) * d + comb(d, 2) * c) * (a + b))


def formula(n):
    assert n >= 11
    h = n // 2
    if n % 2:
        m = isqrt(h + 1)
        allowed = [m] if m * m < h else [m - 1, m]
    else:
        k = isqrt(h - 1)
        if k * k == h - 1:
            allowed = [k - 1, k + 1]
        else:
            allowed = [k + ((h - k) % 2)]
    for r in allowed:
        s = h - r
        t = n - s
        yield (s // 2, s - s // 2, t // 2, t - t // 2)


# Values and unordered maximizing splits, compared against the examples and
# predictions of P. von Brömssen, https://oeis.org/history/view?seq=A352667&v=22
REFERENCE = {
    1: (0, []),
    2: (0, []),
    3: (0, []),
    4: (1, [(0, 1, 1, 2)]),
    5: (4, [(0, 1, 2, 2)]),
    6: (9, [(0, 1, 2, 3)]),
    7: (18, [(0, 1, 3, 3), (0, 2, 2, 3), (1, 1, 2, 3)]),
    8: (36, [(0, 2, 3, 3), (1, 1, 3, 3)]),
    9: (60, [(0, 2, 3, 4), (1, 1, 3, 4), (1, 2, 3, 3)]),
    10: (97, [(1, 2, 3, 4)]),
    11: (152, [(1, 2, 4, 4)]),
    12: (224, [(2, 2, 4, 4)]),
    13: (316, [(2, 2, 4, 5)]),
    14: (440, [(2, 2, 5, 5)]),
    15: (590, [(2, 3, 5, 5)]),
    16: (780, [(3, 3, 5, 5)]),
    17: (1008, [(2, 3, 6, 6), (3, 3, 5, 6)]),
    18: (1296, [(3, 3, 6, 6)]),
    19: (1620, [(3, 3, 6, 7), (3, 4, 6, 6)]),
    20: (2016, [(3, 3, 7, 7), (4, 4, 6, 6)]),
    21: (2478, [(3, 4, 7, 7)]),
    22: (3024, [(4, 4, 7, 7)]),
    23: (3632, [(4, 4, 7, 8)]),
    24: (4352, [(4, 4, 8, 8)]),
    25: (5152, [(4, 5, 8, 8)]),
    26: (6080, [(5, 5, 8, 8)]),
    27: (7100, [(5, 5, 8, 9)]),
    28: (8280, [(5, 5, 9, 9)]),
    29: (9558, [(5, 6, 9, 9)]),
    30: (11016, [(6, 6, 9, 9)]),
    31: (12600, [(5, 6, 10, 10), (6, 6, 9, 10)]),
    32: (14400, [(6, 6, 10, 10)]),
    33: (16320, [(6, 6, 10, 11), (6, 7, 10, 10)]),
    34: (18480, [(6, 6, 11, 11), (7, 7, 10, 10)]),
    35: (20812, [(6, 7, 11, 11)]),
    36: (23408, [(7, 7, 11, 11)]),
    37: (26166, [(7, 7, 11, 12)]),
    38: (29232, [(7, 7, 12, 12)]),
    39: (32496, [(7, 8, 12, 12)]),
    40: (36096, [(8, 8, 12, 12)]),
    41: (39904, [(8, 8, 12, 13)]),
    42: (44096, [(8, 8, 13, 13)]),
    43: (48516, [(8, 9, 13, 13)]),
    44: (53352, [(9, 9, 13, 13)]),
    45: (58446, [(9, 9, 13, 14)]),
    46: (64008, [(9, 9, 14, 14)]),
    47: (69832, [(9, 10, 14, 14)]),
    48: (76160, [(10, 10, 14, 14)]),
    49: (82800, [(9, 10, 15, 15), (10, 10, 14, 15)]),
    50: (90000, [(10, 10, 15, 15)]),
}


def require(test, details):
    if not test:
        raise ValueError(details)


def main():
    check = run_path(str(Path(__file__).with_name("small.py")))["check"]
    for n, high, wins in check():
        require((high, sorted(wins)) == REFERENCE[n], ("unrestricted", n, high, wins))
    for n in range(1, 51):
        counts = {p: count(p) for p in candidates(n)}
        best = max(counts.values())
        winners = {p for p in counts if counts[p] == best}
        require(best == REFERENCE[n][0], (n, best))
        if n >= 4:
            require(sorted(winners) == REFERENCE[n][1], (n, winners))
        if n >= 11:
            require(winners == set(formula(n)), (n, winners, set(formula(n))))
    print('A352667 revision 22 agrees with KK maxima for orders 1–50 and complete KK lists for 4–50.')
    print('The exact rule gives every maximizing tuple for 11–50.')


if __name__ == '__main__':
    main()
