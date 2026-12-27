"""Verificación racional de los argumentos con la gran criba multiplicativa."""

from itertools import combinations_with_replacement
from math import comb

from margenes import C, F, HALF, log_bounds, lower_integral


def casos_trece() -> None:
    # Tipos de color inactivo, singleton L/M/R, y pares LL/LM/MM/LR/MR.
    for seq in combinations_with_replacement(range(9), 13):
        _, a, b, c, i, l, m, u, v = (seq.count(t) for t in range(9))
        j = a + 2 * i + l + u
        k = b + 2 * m + l + v
        r = c + u + v
        lhs = (
            50 * (j * (k + r) - comb(j, 2))
            + (425 - 125 * j) * i
            + (125 - 50 * j) * (l + m)
            + (58 - 50 * j) * u
            + (8 - 50 * j) * v
        )
        assert lhs <= 125 * max(0, j + k + r - 1), seq


def margen_trece() -> F:
    x = F("0.422")
    l0, l1 = log_bounds(x / C)
    h0, _ = log_bounds(HALF / x)
    assert l1 < F(4, 25)
    a, b, d = F(7, 5) - l1, F(3, 5) - F(2, 5) * l1, 1 - F(2, 5) * l1
    assert a > 0 and b > 0 and d > 0 and a * d - b * b > 0
    cross = lower_integral(F(1), x, steps=4096, base=x)
    value = F(2, 5) * (cross - l1**2 / 2)
    value += (a * l0**2 + 2 * b * l0 * h0 + d * h0**2) / 26
    return value - (log_bounds(1 / C, 22)[1] - 1)


def casos_siete() -> None:
    for j in range(15):
        for s in range(max(j - 7, 0), j // 2 + 1):
            lhs = 4 * comb(j, 2) + (10 - 4 * (j - 2)) * s
            assert lhs <= 14 * max(j - 1, 0)
            assert j <= 14  # Multiplicador del grado alto sin restricción.


def margen_siete() -> F:
    x = F("0.495")
    l0, l1 = log_bounds(x / C)
    cross = lower_integral(F(1), x, base=HALF)
    value = l0**2 / 7 + cross / 14 + (5 - 2 * l1) * l0**2 / 98
    return value - (log_bounds(1 / C, 22)[1] - 1)


if __name__ == "__main__":
    casos_trece()
    casos_siete()
    m13, m7 = margen_trece(), margen_siete()
    print("Margen de trece centros", float(m13))
    print("Margen de siete centros pequeños", float(m7))
    assert m13 > F("0.0000239")
    assert m7 > F("0.000518")
