#!/usr/bin/env python3
"""B-341. Control exacto del margen, las clases de relleno y el paso logarítmico."""

from argparse import ArgumentParser
from fractions import Fraction as F
from math import factorial, isqrt


class Fallo(Exception):
    """Una desigualdad o una identidad ha fallado."""


def exigir(condicion, razon):
    if not condicion:
        raise Fallo(razon)


def primos(k, m):
    return [p for p in range(max(2, k + 1), m + 1)
            if all(p % i for i in range(2, isqrt(p) + 1))]


def cubiertos(m, p, clases):
    return {i for q in primos(p, m) for i in range(1, m + 1)
            if i % q == clases[q] % q}


def comprobar_bloques():
    casos = 0
    for m in (8, 64):
        for v in (1, 2, 5):
            for p in (2, 5, 17, m + 1):
                for origen in (0, 1, 345):
                    tope = v * m + m // 3
                    clases = {q: origen + q * q + q // 3 for q in primos(0, tope)}
                    union = cubiertos(tope, p, clases)
                    suma = 0
                    for a in range(0, v * m, m):
                        b = {q: r + q - a % q for q, r in clases.items()}
                        locales = cubiertos(m, p, b)
                        exigir({i + a for i in locales} <= union, "traslado de bloque")
                        suma += len(locales)
                    exigir(suma <= len(union), "disjunción de bloques")
                    casos += 1
    return casos


def comprobar_relleno():
    casos = 0
    for m, k in ((8, 4), (64, 16)):
        for p in (2, k, k + 1, 31, 67):
            for r in (0, 1, m, 271):
                b = {q: (r + 3) * q // 7 + r for q in primos(0, max(p, m))}
                inicial = set(range(1, m + 1)) - cubiertos(m, p, b)
                libres = inicial.copy()
                coste = F(1)
                for q in primos(k, p):
                    por_resto = [0] * q
                    for i in libres:
                        por_resto[i % q] += 1
                    b[q] = por_resto.index(min(por_resto))
                    libres = {i for i in libres if i % q != b[q]}
                    coste *= F(q, q - 1)
                    exigir(len(inicial) <= coste * len(libres), "pérdida de huecos")
                final = set(range(1, m + 1)) - cubiertos(m, k, b)
                exigir(libres <= final, "inclusión de los huecos")
                exigir(len(inicial) <= coste * len(final), "coste de completar")
                casos += 1
    # El precio de p no se puede suprimir al completar desde q > p.
    # Para m=8, k=4 y p=5 la unión de q > p solo tiene el 7.
    u = cubiertos(8, 5, {7: 0})
    exigir(u == {7}, "extremo p")
    exigir(min(len(cubiertos(8, 4, {7: 0, 5: b})) for b in range(5)) == 2,
           "la clase de p introduce sitios")
    return casos


def log_inferior(x):
    exigir(x > 1, "argumento del logaritmo")
    t = (x - 1) / (x + 1)
    return sum(2 * t**i / i for i in (1, 3, 5))


def exp_inferior(x, n):
    exigir(x > 0, "argumento de la exponencial")
    return sum(x**i / factorial(i) for i in range(n))


def margen():
    u = 10**8
    eta = F(1, 10**7)
    coste = (F(6, 7) + eta) * (1 + eta)**2
    c = F(6, 7) + F(1, 10**6)
    exigir((c - coste) * 10**7 >= 1, "bloque incompleto")
    a, b = F(10536050, u), F(8961214, u)
    l, h = F(6453853, u), F(102167904, u)
    exigir(a < log_inferior(F(10, 9)), "primer tramo")
    exigir(b < log_inferior(F(35, 32)), "segundo tramo")
    exigir(F(16, 15) < exp_inferior(l, 6), "factor variable")
    exigir(F(100000, 35999) < exp_inferior(h, 14), "capacidad")
    g = (1 - c) * a + b - F(3, 2) * c * (l + F(1, u))
    w = F(2168530, u)
    exigir(g > w, "precio combinado")
    ppm = (1 + w - h) * 10**6
    exigir(ppm > 6, "huecos por millón")
    return str(g), str(ppm)


def comprobar_paso(fallo):
    # log((A+d)/A) se acota por ambos lados sin evaluar ningún logaritmo.
    for a, d in ((F(4), F(1)), (F(13), F(5, 11)), (F(19, 3), F(7, 17))):
        x = (a + d) / a
        fraccion = d / (a if fallo else a + d)
        if exp_inferior(fraccion, 3) > x:
            raise Fallo(f"el término {fraccion} supera log({x}) al omitir el peso propio")
        exigir(fraccion <= log_inferior(x), "paso logarítmico insuficiente")


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        bloques, rellenos = comprobar_bloques(), comprobar_relleno()
        ganancia, huecos = margen()
        comprobar_paso(args.self_test)
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK", bloques, rellenos, ganancia, huecos)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
