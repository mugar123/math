"""Verifica solo las desigualdades numéricas. No requiere paquetes externos."""
from fractions import Fraction as F
from math import factorial


def ln(x):
    z = (x - 1) / (x + 1)
    lo = 2 * sum(z**i / i for i in range(1, 24, 2))
    return lo, lo + 2 * z**25 / (25 * (1 - z*z))


_, lam = ln(F(16, 9))
assert F(221, 1000) * lam < F("0.1272") < F("0.1296")
assert ln(F(2))[0] > F("0.69") and ln(F(2))[1] < F("0.7")
assert F("0.54") * F(6, 25) == F("0.1296")
assert 1 - F(1, 300) - F(4, 9) * (2 + F(6, 25)) == F(1, 900)
beta = F("0.59696")
assert (1 / beta)**3 - 4 / beta + 2 > 0
assert F(1, 4) + F(3, 4) * beta == F("0.69772")
err = 2 * F(21, 10)**16 / factorial(16) / (1 - F(21, 170))
assert err / (1 - err) < F("1e-7")
assert F(34, 40) + F(1, 10) < 1
print("Cotas numéricas verificadas con fracciones exactas.")
