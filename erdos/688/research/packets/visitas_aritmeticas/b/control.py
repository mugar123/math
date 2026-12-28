"""Control exacto de (B1), (B3), (B5) y la independencia en cada progresión."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
import sys


def exigir(condicion, detalle):
    if not condicion:
        raise ValueError(detalle)


def binom(d, h, t):
    return comb(d, h) * t ** h * (1 - t) ** (d - h)


def identidad(mutacion):
    # Las parejas representan val + exp(-u)*coef sin redondear.
    t, u, K = F(1, 3), F(5), 2
    v = (1 - t) / t
    pruebas = 0
    for d in range(19):
        for j in range(K + 1):
            val = coef = 0
            for h in range(j, d + 1):
                k = h - j
                a = v if mutacion else -v
                peso = binom(d, h, t) * comb(h, j) * t ** (-j) * a ** k
                val += peso
                coef -= peso * sum(u ** l / factorial(l) for l in range(k))
            teorico = 0
            if d > j:
                lag = sum(comb(d - j - 1, l) * (-u) ** l / factorial(l)
                          for l in range(d - j))
                teorico = comb(d, j) * (1 - t) ** (d - j) * lag
            exigir((val, coef) == (int(d == j), teorico), "signo de la criba en (B3)")
            pruebas += 1
    for k in range(2, 8):
        valores = []
        for h in range(k + 2):
            a = (int(h <= k) - sum(binom(h, j, t) * z for j, z in enumerate(valores)))
            valores.append(a / t ** h)
        exigir(valores[-1] * t ** (k + 1) == t ** (k + 1) - 1,
               "coeficiente forzoso de (B5)")
    return pruebas, 6


def trayectorias():
    n = 420
    T = ((7, 12), (11, 12), (13, 12), (17, 81), (19, 150))
    total = sitios = 0
    monedas = list(product((0, 1), repeat=len(T)))
    for p, r in product((3, 5), (23, 29)):
        for a, b in product(range(p), range(r)):
            fila = [x for x in range(1, n + 1) if x % p == a and x % r == b]
            soportes = [[i for i, (q, u) in enumerate(T) if (x - u) % q == 0]
                        for x in fila]
            d = [len(c) for c in soportes]
            conjunta = Counter()
            for ley in monedas:
                vector = tuple(sum(ley[i] for i in c) for c in soportes)
                conjunta[vector] += 2 ** (len(T) - sum(ley))
            for vector in product(*(range(v + 1) for v in d)):
                esperado = 3 ** (len(T) - sum(d))
                for v, h in zip(d, vector):
                    esperado *= comb(v, h) * 2 ** (v - h)
                exigir(conjunta[vector] == esperado, "ley conjunta en una trayectoria")
            total += 1
            sitios += len(fila)
    return total, sitios


if __name__ == "__main__":
    try:
        datos = identidad("--self-test" in sys.argv)
        print("CONTROL_OK", "identidades", datos, "trayectorias", trayectorias())
    except ValueError as exc:
        print("VIOLATION:", exc)
        raise SystemExit(10)
