"""Comprobaciones racionales del criterio de 14 centros y del modelo agregado."""
from itertools import combinations_with_replacement
from math import comb

from margenes import C, F, HALF, log_bounds, lower_integral


def criterio() -> None:
    # j primos de L, y primos de M o R, i pares LL, s pares de los demás tipos.
    # No hace falta distinguir M de R localmente.
    for seq in combinations_with_replacement(range(6), 14):
        _, a, b, i, l, m = (seq.count(t) for t in range(6))
        j = a + 2 * i + l
        y = b + 2 * m + l
        lhs = 15 * j * y - 9 * comb(j, 2) + (110 - 28 * j) * i + (45 - 15 * j) * (l + m)
        assert lhs <= 45 * max(j + y - 1, 0), seq

    x = F("0.43")
    low, low_hi = log_bounds(x / C)
    mid, _ = log_bounds(HALF / x)
    a = F(6, 5) - F(28, 45) * low_hi
    b = F(2, 3) - low_hi / 3
    d = 1 - low_hi / 3
    assert a > 0 and d > b > 0 and a * d > b * b
    omega = log_bounds(1 / C, 22)[1] - 1
    cross = lower_integral(F(1), x, steps=4096, base=x)
    value = cross / 3 - low_hi**2 / 10 + (a * low**2 + 2 * b * low * mid + d * mid**2) / 28
    margin = value + b * F("0.00225") - omega
    assert margin > F("0.000002")
    print("Margen con peso mixto ≥ 0,00225", float(margin))
    full = lower_integral(F(1), HALF, base=HALF)
    assert full / 19 > F("0.00225")
    assert value + b * full / 19 - omega > F("0.00005")


def extremos_integral(left: F, right: F) -> tuple[F, F]:
    # Se suma el salto total por la anchura de celda para pasar a suma superior.
    steps = 4096
    lo = lower_integral(F(1), right, steps=steps, left=left, base=HALF)
    f_left = log_bounds((1 - left) / HALF)[1] / left
    f_right = log_bounds((1 - right) / HALF)[0] / right
    # El límite de 6 términos de log tiene error < 1e-10 en [1,1.28].
    assert log_bounds((1 - left) / HALF, 6)[1] - log_bounds((1 - left) / HALF, 6)[0] < F("1e-10")
    hi = lo + (right - left) * (f_left - f_right) / steps + F(steps, 10**12) + F("1e-10")
    return lo, hi


def modelo() -> None:
    # El modelo usa el corte del certificado para 13, distinto del criterio anterior.
    x = F("0.422")
    low, low_hi = log_bounds(x / C)
    mid, mid_hi = log_bounds(HALF / x)
    mass, mass_hi = low + mid, low_hi + mid_hi
    factor = F(13, 14) * (1 - mass_hi / 7)
    factor_hi = F(13, 14) * (1 - mass / 7)
    targets = [
        (low**2 * factor / 2, low_hi**2 * factor_hi / 2),
        (low * mid * factor, low_hi * mid_hi * factor_hi),
        (mid**2 * factor / 2, mid_hi**2 * factor_hi / 2),
        extremos_integral(C, x),
        extremos_integral(x, HALF),
    ]
    states = [(4, 0, 10), (4, 2, 8), (5, 2, 7), (5, 5, 4), (5, 8, 1)]
    columns = [[comb(j, 2), j * k, comb(k, 2), j * r, k * r] for j, k, r in states]
    inverse = [
        list(map(F, row.split())) for row in [
            "-9/26 5/13 -5/13 1/13 -5/26",
            "0 -4/13 5/13 0 5/26",
            "80/117 -62/117 56/117 -4/39 43/234",
            "-64/117 413/585 -88/117 16/195 -31/117",
            "20/117 -2/9 32/117 -1/39 19/234",
        ]
    ]
    for i, row in enumerate(inverse):
        for j, col in enumerate(columns):
            assert sum(a * b for a, b in zip(row, col)) == int(i == j)
    upper = []
    for row in inverse:
        lo = sum(min(a * u, a * v) for a, (u, v) in zip(row, targets))
        hi = sum(max(a * u, a * v) for a, (u, v) in zip(row, targets))
        assert lo > 0
        upper.append(hi)
    small_hi = mass_hi**2 / 28
    joint = [sum(col) for col in zip(*inverse)]
    total_hi = sum(max(a * u, a * v) for a, (u, v) in zip(joint, targets))
    w_hi = small_hi * (1 + F(13, 14) * mass_hi) + 13 * total_hi
    assert w_hi < F("0.02162") < log_bounds(1 / C, 22)[0] - 1
    # Hay masa suficiente en cada banda para completar los primeros momentos.
    large = log_bounds(F("0.64") / HALF)[0]
    assert 3 * small_hi + 14 * sum(upper) < min(low, mid, large)
    assert 2 * (log_bounds(1 / C, 22)[1] - 1) < log_bounds(1 / F("0.64"))[0]
    print("Cota de redundancia del modelo antes de completar", float(w_hi))


if __name__ == "__main__":
    criterio()
    modelo()
