"""Exact arithmetic for the witnesses, coefficient bounds and determinant comparison."""
from fractions import Fraction
from math import comb, floor


def L(m):
    return comb(m - 1, 2)**2 + m*(m - 2)**2 + comb(m, 2)


def printed(m, s, t, r=Fraction(1)):
    return s**m * t**comb(m, 2) * (
        comb(m - 1, 2)**2 + r*m*(m - 2)**2/s + r*comb(m, 2)/t
    )


def check_witnesses():
    s, t = Fraction(9, 25), Fraction(499, 500)
    expected = [-835435207304, -81076462279430029351,
                129662285363223896338318283566889]
    for m, diff in zip(range(3, 6), expected):
        denominator = 25**m * 500**comb(m, 2)
        assert (printed(m, s, t) - 1)*denominator == diff
    assert printed(3, s, t) < 1 and printed(4, s, t) < 1 < printed(5, s, t)
    assert [floor(10**6 * printed(m, s, t)) for m in range(3, 6)] == [
        572257, 986716, 1013596
    ]
    r, s, t = Fraction(1, 1000), Fraction(480, 1000), Fraction(990, 1000)
    assert all(printed(m, s, t, r) < 1 for m in (3, 4, 5))
    assert printed(6, s, t, r) > 1
    s, t = Fraction(464, 1000), Fraction(999, 1000)
    values = [printed(m, s, t, r) for m in range(3, 8)]
    assert [floor(10**6 * value) for value in values] == [
        100540, 416540, 768840, 985264, 1022001
    ]
    assert max(values[:-1]) < 1 < values[-1]


def check_bounds():
    assert [L(m) for m in range(4, 8)] == [31, 91, 211, 421]
    assert Fraction(12, 5)**5 < L(5)
    assert Fraction(7, 3)**4 < L(4)
    assert -Fraction(68, 5) + 6*2 + 15*Fraction(5, 9) == Fraction(101, 15) > 0
    assert Fraction(3, 2)**12 < L(6)
    assert 81*Fraction(7, 5)**4 < L(7)
    assert Fraction(7, 5)**14 < comb(6, 2)**2 == 225
    assert L(4) > 9

    # In the ratio proof the negative constant is offset by both nonempty layers.
    for m, expected in [(4, (-12, 2, 2)), (5, (-15, 21, 4))]:
        a = 3*m*comb(m-2, 2)**2 + 3*comb(m, 3) - m*comb(m-1, 2)**2
        b = 3*(m-1)*(m-3)**2 + 3*comb(m-1, 2) - m*(m-2)**2
        d = 3*(m-2) - m
        assert (a, b, d) == expected
        assert a + b*m + d*comb(m, 2) > 0


def fisher_det(weights):
    """Three predictors, unit intercept and all six nonempty factors equal to 2/3."""
    assert len(weights) == 8 and min(weights) >= 0 and sum(weights) == 1
    # Bit masks 0 through 6 index the empty, singleton and pair features.
    matrix = [[Fraction(0) for _ in range(7)] for _ in range(7)]
    for setting, weight in enumerate(weights):
        features = [a for a in range(7) if (a & setting) == a]
        intensity = Fraction(2, 3)**(len(features) - 1)
        for i in features:
            for j in features:
                matrix[i][j] += weight * intensity

    # Both designs charge all seven corner points, so all pivots are positive.
    det = Fraction(1)
    for i, row in enumerate(matrix):
        assert row[i] > 0
        det *= row[i]
        for other in matrix[i+1:]:
            factor = other[i] / row[i]
            for j in range(i, 7):
                other[j] -= factor * row[j]
    return det


def check_counterexample():
    s = t = Fraction(2, 3)
    assert printed(3, s, t) == Fraction(640, 729)
    corrected = s**3*t**3*(1 + 3/s + 3/(s*s*t))
    assert corrected == Fraction(1000, 729)
    corner = fisher_det([Fraction(1, 7)] * 7 + [0])
    improved = fisher_det([Fraction(19, 140)] * 7 + [Fraction(1, 20)])
    assert improved / corner == Fraction(980953664731, 933120000000) > 1


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so the arithmetic assertions are enabled.")
    check_witnesses()
    check_bounds()
    check_counterexample()
    print("PASS: exact cutoff witnesses, coefficient bounds and determinant counterexample.")


if __name__ == "__main__":
    main()
