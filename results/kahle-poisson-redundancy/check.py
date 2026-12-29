"""Exact arithmetic for the witnesses and finite constants in the paper."""
from math import comb
from fractions import Fraction


def L(m):
    return comb(m - 1, 2)**2 + m*(m - 2)**2 + comb(m, 2)


def printed(m, s, t, r=Fraction(1)):
    return s**m * t**comb(m, 2) * (
        comb(m - 1, 2)**2 + r*m*(m - 2)**2/s + r*comb(m, 2)/t
    )


def main():
    s, t = Fraction(9, 25), Fraction(499, 500)
    expected = [-835435207304, -81076462279430029351,
                129662285363223896338318283566889]
    for m, diff in zip(range(3, 6), expected):
        denominator = 25**m * 500**comb(m, 2)
        assert (printed(m, s, t) - 1)*denominator == diff
    assert printed(3, s, t) < 1 and printed(4, s, t) < 1 < printed(5, s, t)
    r, s, t = Fraction(1, 1000), Fraction(480, 1000), Fraction(990, 1000)
    assert all(printed(m, s, t, r) < 1 for m in (3, 4, 5))
    assert printed(6, s, t, r) > 1
    assert [L(m) for m in range(4, 8)] == [31, 91, 211, 421]
    assert Fraction(12, 5)**5 < L(5)
    assert Fraction(7, 3)**4 < L(4)
    assert -Fraction(68, 5) + 6*2 + 15*Fraction(5, 9) == Fraction(101, 15) > 0
    assert Fraction(3, 2)**12 < L(6)
    assert 81*Fraction(7, 5)**4 < L(7)
    assert L(4) > 9
    s = t = Fraction(2, 3)
    assert printed(3, s, t) == Fraction(640, 729)
    corrected = s**3*t**3*(1 + 3/s + 3/(s*s*t))
    assert corrected == Fraction(1000, 729)
    print("PASS: exact normalized and unnormalized witnesses, source distinction, finite coefficient bounds.")


if __name__ == "__main__":
    main()
