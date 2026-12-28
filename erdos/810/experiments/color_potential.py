"""Certify a comparison of the two height bounds with rational arithmetic.

No tower is evaluated. The heights have different seeds. For each row
we also compare the inverse towers of the two actual thresholds.
"""
from fractions import Fraction as F
from math import isqrt


def log_interval(r, terms=24):
    """Use log r = 2 atanh((r-1)/(r+1)), with a geometric tail."""
    assert 1 <= r <= 2
    x = (r - 1) / (r + 1)
    a = 2 * sum(x ** (2*i+1) / (2*i+1) for i in range(terms))
    return a, a + 2 * x ** (2*terms+1) / ((2*terms+1) * (1 - x*x))


def log_bounds(n):
    assert isinstance(n, int) and n >= 1
    j = n.bit_length() - 1
    m, M = log_interval(F(2))
    t, T = log_interval(F(n, 2**j))
    return j*m + t, j*M + T


def height(C, K):
    a, b = log_bounds(1 + 8*K)
    lower, upper = [2048*C*K*(2+x) for x in (a, b)]
    J = isqrt(int(upper)) + 1
    assert (J-1)**2 <= lower <= upper < J**2
    return J


def log_star(n):
    """The inverse-tower definition, implemented by exact rounded logs."""
    assert n >= 1
    j = 0
    while n > 1:
        n = (n-1).bit_length()
        j += 1
    return j


def run():
    print("C K old_J new_J logstar(old_threshold) logstar(new_threshold)")
    for C in (1, 5, 64):
        for K in (4, 16, 64, 256, 1024, 4096, 65536, 10**6):
            J = height(C, K)
            old = 17*C*K
            a = old + log_star(32*C*K**2)
            b = J + log_star(512*C**2*K**3)
            assert b <= 2*J+4
            print(C, K, old, J, a, b)
    print("All minimal heights J certified by rational enclosures.")


if __name__ == "__main__":
    run()
