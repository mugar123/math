#!/usr/bin/env python3
"""Controles finitos de signos, exponentes, direcciones y pesos de criba."""

import argparse
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm


def require(value, message):
    if not value:
        raise ValueError(message)


def prime(x):
    return x > 1 and all(x % t for t in range(2, isqrt(x) + 1))


def bounds():
    # Todas las potencias de n se miden en millonésimas.
    k_min, k_max = 629000 - 369000, 630000 - 369000
    d_min, d_max = 368800 - k_max, 369000 - k_min
    require(d_min == 107800 and d_max == 109000, "rango de d")
    require(d_min - 400 > 107300 and 2 * 107300 > 50000 + d_max,
            "primos y determinantes")
    require(2 * 50000 + 400 < d_min, "formas excluidas")
    require(368200 + 400 < 368800, "distinción en p")
    require(2 * d_max < 368800, "unicidad de la razón")
    require(d_max - 2 * 3000 < d_min, "descartes de α")
    require(d_max // 2 + 3000 < 58000, "cambio de base")
    require(4 * 5000 + max(58000, 2 * 5000) < 368000 - k_max,
            "coste de la criba")
    gap, step, power = 368800 - 368200, 100, F(3, 4)
    cross = 3 * gap - step
    left = step - gap + (1 - power) * cross
    right = (step + cross) * F(2, 3) - power * cross
    require(left == right == -75, "coste de conflictos")


def determinant(u, v):
    return u[0] * v[1] - u[1] * v[0]


def example(self_test):
    p, hp, k = 10007, 74, 3
    x = (p, hp)
    rows = [(947, 7, 29), (4463, 33, 31), (2029, 15, 41)]
    alpha = F(hp, p)
    lim = p // (64 * k)
    require(prime(p) and 2 * lim**2 < p, "escala de la prueba")
    require(len({z for _, _, z in rows}) == len(rows), "factores repetidos")
    for d in range((lim + 1) // 2, lim + 1):
        for q, _, _ in rows:
            h = d * pow(q, -1, p) % p
            g, remainder = divmod(q * h - d, p)
            require(remainder == 0 and 1 <= h < p and 1 <= g < q,
                    "inversión del determinante")
            for sign in (-1, 1):
                slope = F(h, p) + F(sign, 64 * k * p)
                require(0 < slope < 1 and abs(slope * p - h) <= F(1, 16 * k)
                        and abs(slope * q - g) <= F(1, 16 * k),
                        "intervalo apartado de los extremos")
    words = []
    wraps = 0
    m = 12 * p
    for j, (q, hq, d) in enumerate(rows):
        v = (q, hq)
        require(prime(q) and prime(d) and 2 * d >= lim >= d,
                "primos de prueba")
        require(-determinant(x, v) == d, "signo del determinante")
        i = 130 + (1 + 4 * j) * p
        wp = i * hp - p * int(alpha * i)
        wq = i * hq - q * int(alpha * i)
        if self_test and j == 0:
            wq += q  # Se reemplaza el segmento por la fase adyacente.
        require(q * wp - p * wq == i * d, "el cruce no tiene la ordenada indicada")
        indices = list(range(i % q, m, q))
        require([z for z in indices if z % p == 130] == [i],
                "contacto único")
        for a, b in zip(indices, indices[1:]):
            inc = int(alpha * b) - int(alpha * a)
            require(inc in (hq, hq + 1), "paso elevado")
            wraps += int(inc != hq)
            wa, wb = a * hq - q * int(alpha * a), b * hq - q * int(alpha * b)
            require(wa - wb == q * (inc - hq), "segmentos")
        directions = []
        for a, c in product(range(-2, 3), repeat=2):
            if a or c:
                require((a * p + c * q) % d, "forma corta")
            if c:
                directions.append((a * p + c * q, a * hp + c * hq))
        words.append(directions)
    require(wraps > 0, "la prueba no contiene ningún cambio de segmento")
    tests = 0
    for one, two in combinations(words, 2):
        for u, v in product(one, two):
            require(determinant(u, v) != 0, "direcciones paralelas")
            tests += 1
    for (q, _, d), (t, _, e) in combinations(rows, 2):
        fractions = {F(b, a) for a in range(1, lim + 1)
                     for b in range(-lim, lim + 1) if (a * t - b * q) % p == 0}
        require(fractions == {F(e, d)}, "razón de una terna")
    return tests, wraps


def mobius(x):
    val = 1
    for t in range(2, x + 1):
        if x % t == 0:
            x //= t
            if x % t == 0:
                return 0
            val = -val
    return val


def sieve():
    for z in range(1, 40):
        ids = range(1, z + 1)
        mu = {t: mobius(t) for t in ids}
        phi = {t: sum(gcd(t, a) == 1 for a in range(t)) for t in ids}
        g = sum(F(mu[t]**2, phi[t]) for t in ids)
        y = {t: F(mu[t], phi[t]) / g for t in ids}
        lam = {t: t * sum(mu[m // t] * y[m] for m in ids if m % t == 0)
               for t in ids}
        require(lam[1] == 1 and max(map(abs, lam.values())) <= z, "pesos")
        require(sum(lam[j] * lam[k] / lcm(j, k)
                    for j, k in product(ids, repeat=2)) == 1 / g,
                "forma cuadrática de criba")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        bounds()
        count, wraps = example(args.self_test)
        sieve()
    except ValueError as exc:
        print("VIOLATION", exc)
        return 10
    print(f"CONTROL_OK direcciones={count} cambios={wraps} cribas=39")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
