"""Certificados por aritmética racional para B-01 y H-01, segunda ronda.

Una suma inferior de Darboux prueba las cotas integrales. Los decimales
solo se usan al presentar los resultados, después de las comprobaciones.
"""

from fractions import Fraction as F

C = F(9, 25)
HALF = F(1, 2)
BETA = F("0.59696")
SCALE = 10**12


def log_bounds(x: F, count: int = 12) -> tuple[F, F]:
    """Extremos por la serie de 2 atanh(z), con z=(x-1)/(x+1)."""
    assert x >= 1
    z = (x - 1) / (x + 1)
    lo = 2 * sum(z**i / i for i in range(1, 2 * count, 2))
    err = 2 * z ** (2 * count + 1) / ((2 * count + 1) * (1 - z * z))
    return lo, lo + err


def lower_integral(cut: F, right: F, steps: int = 2048,
                   left: F = C, base: F = C) -> F:
    """Integral de log((cut-x)/base)/x, con integrando decreciente."""
    assert left < right <= cut - base
    dx = (right - left) / steps
    total = 0
    for i in range(1, steps + 1):
        x = left + i * dx
        log_lo, _ = log_bounds((cut - x) / base, 6)
        total += (SCALE * dx * log_lo / x).__floor__()
    return F(total, SCALE)


def upper_corner(cut: F, steps: int = 1024) -> F:
    """Integral en el rincón x+y>cut del cuadrado [C,1/2]²."""
    assert C + HALF < cut < 1
    dx = (1 - cut) / steps
    total = 0
    for i in range(steps):
        x = cut - HALF + i * dx
        log_hi = log_bounds(HALF / (cut - x - dx), 6)[1]
        total += (SCALE * dx * log_hi / x).__ceil__()
    return F(total, SCALE)


def main() -> None:
    a = 1 / BETA
    assert F(3, 2) < a < 2 and a**3 - 4 * a + 2 > 0
    omega = log_bounds(1 / C, 22)[1] - 1
    assert omega < F("0.021652")
    print("Cota superior para omega", float(omega))
    same = F(3, 35) * log_bounds(HALF / C)[1]**3
    assert same < F("0.00304")
    print("Coeficiente de pares con centro elegido común", float(same))
    for k, cut, target in [
        (4, F("0.897"), F("0.638")),
        (5, F("0.929"), F("0.625")),
        (6, F("0.96255"), F("0.612")),
        (7, F("0.9989"), F("0.597")),
        (9, F("0.9986"), F("0.597")),
    ]:
        right = HALF if k < 9 else cut - C
        integral = lower_integral(cut, right)
        margin = integral - k * omega
        exponent = 1 - cut * (1 - BETA)
        assert margin > F("0.00009") and exponent > target
        print(f"K={k} D={float(cut)} I≥{float(integral):.9f} "
              f"margen≈{float(margin):.9f} exponente={float(exponent)}")
    corner_cut = F("0.907")
    corner = upper_corner(corner_cut)
    assert corner < F("0.01975")
    assert 1 - corner_cut * (1 - BETA) > F("0.634")
    print("Cota del rincón de B-01", float(corner))
    for split, exponent, bound in [
        (F("0.4342"), F("0.650"), F("0.01992")),
        (F("0.435"), F("0.649"), F("0.0194")),
    ]:
        tail = log_bounds(HALF / split)[1]**2
        assert tail < bound
        assert 1 - 2 * split * (1 - BETA) > exponent
        print("Rincón por filas", float(split), float(tail))
    for k0, split, weight_j, weight_cross, exponent in [
        (4, F("0.419"), F(1, 6), F(2, 3), F("0.662")),
        (5, F("0.457"), F(1, 6), F(1, 2), F("0.631")),
        (6, F("0.48"), F(1, 6), F(1, 3), F("0.613")),
    ]:
        for j in range(k0 + 1):
            for k in range(k0 - j + 1):
                lhs = weight_j * j * (j - 1) + weight_cross * j * k
                assert lhs <= max(0, j + k - 1)
        low = log_bounds(split / C)[0]
        high = log_bounds(HALF / split)[0]
        triangle = F(0)
        if 2 * split > HALF + C:
            triangle = lower_integral(2 * split, 2 * split - HALF, base=HALF)
        margin = weight_j * low**2 + weight_cross * low * high + triangle / k0 - omega
        assert margin > F("0.00004")
        if k0 == 4:
            assert margin > F("0.00006")
        assert 1 - 2 * split * (1 - BETA) > exponent
        print("Margen por filas", k0, float(split), float(margin))

    for cut, split, weight, penalty, exponent in [
        (F("0.994"), F("0.445"), F(9, 25), F(0), F("0.599")),
        (F("0.9899"), F("0.436"), F(2, 5), F(1, 20), F("0.601")),
    ]:
        for j in range(11):
            for k in range(11 - j):
                lhs = weight * j * k - penalty * j * (j - 1)
                assert lhs <= max(0, j + k - 1)
        assert 2 * weight <= 1
        mass = lower_integral(cut, split, base=split)
        margin = weight * mass - penalty * log_bounds(split / C)[1]**2 - omega
        assert margin > F("0.00003")
        assert 1 - cut * (1 - BETA) > exponent
        print("Margen de once incidencias", float(cut), float(margin))

    low_pairs = log_bounds(HALF / C)[0]**2 / 2
    cross = lower_integral(F(1), F("0.64"), left=F("0.5001"))
    for a0, b0, denominator in [(1, 5, 21), (3, 20, 80), (13, 89, 354)]:
        for j in range(13):
            for k in range(min(6, 12 - j) + 1):
                s = min(j // 2, 6 - k)
                lhs = a0 * (j * (j - 1) // 2) + b0 * j * k + (denominator - a0) * s
                assert lhs <= denominator * max(0, j + k - 1)
        margin = (a0 * low_pairs + b0 * cross +
                  (denominator - a0) * low_pairs / 6) / denominator - omega
        assert margin > F("0.00003")
        print("Margen de seis centros", denominator, float(margin))


if __name__ == "__main__":
    main()
