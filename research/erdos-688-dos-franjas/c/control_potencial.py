"""C5 y C6. Cotas racionales y contraste finito de incrementos."""

from fractions import Fraction as R
from math import factorial
from sys import argv


def exigir(ok, motivo):
    if not ok:
        print("VIOLATION:", motivo)
        raise SystemExit(10)


def log_uno_mas(x, orden):
    return sum((-1)**(j+1) * x**j / j for j in range(1, orden+1))


def exp_menos(x, orden):
    return sum((-x)**j / factorial(j) for j in range(orden+1))


def revisar_constantes():
    v0, v1 = R("1.236067977499"), R("1.236067977500")
    exigir((1+v0)**2 < 5 < (1+v1)**2, "extremo del déficit")
    c0 = v0 * (v0+4) * exp_menos(v1, 21) / 3
    c1 = v1 * (v1+4) * exp_menos(v0, 22) / 3
    exigir(R(".62677097") < c0 < c1 < R(".62677098"), "constante c")
    a1 = log_uno_mas(R(1, 368), 5)
    exigir((R(4, 3) - a1 - R(".75")) / c1 > R(".92636"), "umbral .75")
    exigir((R(4, 3) - a1 - R("1.33")) / c1 > R(".00098"), "umbral 1.33")


def revisar_incrementos(mutante):
    # Para t=i*log(4/3), dividir C6 por log(4/3) da una función afín
    # de ese logaritmo. Basta cotejarla en los extremos racionales.
    r = R(3, 4)
    cuenta = 0
    for orden in (24, 25):
        a = log_uno_mas(R(1, 3), orden)
        f = [j * (4 - (4+j*a) * r**j) / (2 if mutante else 3)
             for j in range(65)]
        for i in range(1, 33):
            for j in range(1, i+1):
                incremento = (f[i+j] + f[i-j])/2 - f[i]
                exigir(incremento <= r**i * j*j*a, "excede la energía local")
                cuenta += 1
    return cuenta


revisar_constantes()
print("CONTROL_OK", revisar_incrementos("--self-test" in argv), "extremos")
