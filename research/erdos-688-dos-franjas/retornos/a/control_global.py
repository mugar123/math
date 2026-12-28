#!/usr/bin/env python3
"""Cálculo exacto de márgenes y pequeños ejemplos de (G1) a (G9)."""

import argparse
from fractions import Fraction as Q
from itertools import product
from math import gcd


def require(condition, message):
    if not condition:
        raise ValueError(message)


def powers():
    # Unidades de 10^(-6).
    a, f = 127000, 129000
    t, u = 872400, 736400
    for v in (436000, 368000):
        require((2*v+200)*Q(5001, 5000) < 2*v+400, "extremos de las bandas")
    require(f + u < t - 200, "separación de frecuencias")
    require(a-f < -1000, "aproximación por Fejér")
    require((t - 10**6 + a) == -600 and (u - 10**6 + 2*f) == -5600,
            "márgenes de (G1)")
    for z in (368300, 436300):
        require(max(400+f-Q(z, 2), 400+Q(a, 2)-Q(z, 4),
                    400+Q(3*a, 4)-Q(z, 2)) < -20000, "cuarta traza")
    require(739000 + 2*f == 997000, "bloques bajos")
    require(100000 < a and 10**6 - t - a == 600, "conflictos y segmentos")
    require(t - 200 - a - 4000 > 741000 > u, "primo de (G9)")
    require(2*360000 + 4000 < t - 200 - a, "formas enteras")
    require(u + 4000 < t - 200, "factores distintos")


def relations(u, v, w):
    f = range(-3, 4)
    return {(a, b, c) for a, b, c in product(f, repeat=3)
            if (a or b or c) and a*u + b*v + c*w == 0}


def frequencies(self_test):
    t, other = 13*43, 23*31
    u, low = 7*11, 5*11
    require(not relations(t, u, low), "resonancia en la fila alta")
    first = t
    second = other if self_test else 13*31
    require(not relations(u, first, second), "resonancia al cambiar el factor común")
    require(relations(u, t, other) == {(2, 1, -1), (-2, -1, 1)},
            "la resonancia baja debe contarse")
    checked = {}
    for p, q in ((13, 23), (23, 13)):
        for r, s in ((17, 19), (19, 17)):
            for a, b, c, d in product((1, -1, 2, -2, 3, -3), repeat=4):
                if r*(a*p + b*q) + s*(c*p + d*q) == 0:
                    key = (p, q, a, b, c, d)
                    require(checked.setdefault(key, (r, s)) == (r, s),
                            "razón de primos repetida")
    require(checked, "faltan relaciones de cuatro")
    return len(checked)


def matching():
    shifts = 5
    m = 11
    edges = [((i, j), (i, (j+h) % m)) for i, j, h in product(
        range(m), range(m), range(shifts))]
    require(len(set(edges)) == m*m*shifts, "repetición en el marcado")
    for x in product(range(m), repeat=2):
        for side in (0, 1):
            links = [e[1-side] for e in edges if e[side] == x]
            require(len(links) == shifts and {v[0] for v in links} == {x[0]},
                    "no se conserva el índice i del sitio")
    return len(edges)


def intercepts():
    t, u, d = 101*103, 7*11, 83
    beta = Q(1, 10)
    require(u < d <= beta*t/8 and gcd(d, t*u) == 1, "caso d mayor que U")
    h = d*pow(u, -1, t) % t
    g, remainder = divmod(u*h-d, t)
    require(remainder == 0 and 1 <= h < t and 1 <= g < u, "altura positiva")
    for a, c in product(range(-3, 4), repeat=2):
        if a or c:
            require((a*t+c*u) % d, "forma excluida")
    for alpha in (Q(h, t) - beta/(8*t), Q(h, t) + beta/(8*t)):
        require(abs(alpha*t-h) <= beta/2 and abs(alpha*u-g) <= beta/2,
                "ventana de selección")
        for x in (1, 2309, 87321):
            y = int(alpha*x)
            w, z = x*h-t*y, x*g-u*y
            require(u*w-t*z == d*x, "términos del encuentro")
            for p in (101, 103):
                require((w - h*(x % p)) % p == 0, "clases altas")
            for q in (7, 11):
                require((z - g*(x % q)) % q == 0, "clases bajas")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        powers()
        found = frequencies(args.self_test)
        edges = matching()
        intercepts()
    except ValueError as exc:
        print("VIOLATION", exc)
        return 10
    print(f"CONTROL_OK aristas={edges} relaciones_de_cuatro={found}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
