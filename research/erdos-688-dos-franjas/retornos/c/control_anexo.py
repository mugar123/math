"""Pruebas exactas de la máscara cuadrática y sus momentos de orden bajo."""

from fractions import Fraction as R
from itertools import product
from math import factorial, prod
from sys import argv


def exigir(hecho, fallo):
    if not hecho:
        print("VIOLATION:", fallo)
        raise SystemExit(10)


def mascara(mutante):
    primos = (5, 7, 11, 13)
    f = prod(primos)
    t, a = 3, 4
    c = 2*a
    unidad = pow(4*c, -1, f)
    columnas = {(unidad*w*w - c*j*j + h) % f for w in range(f)
                for j in range(t) for h in range(a if mutante else a+t)}
    cuenta = 0
    for d, j, h in product(range(f), range(t), range(a)):
        for acarreo in range(j+1):
            final = (unidad*d*d + d*j + h + acarreo) % f
            exigir(final in columnas, "ignorar el acarreo deja un retorno sin marca")
            cuenta += 1
    return cuenta


def intersecciones():
    total = 0
    for primos in [(3, 5), (7, 11), (3, 5, 7)]:
        f = prod(primos)
        ds = [0]*f
        for u, v in product(range(f), repeat=2):
            ds[(u*u-v*v) % f] += 1
        for t, n in enumerate(ds):
            exacto = prod(2*q-1 if t % q == 0 else q-1 for q in primos)
            exigir(n == exacto, "intersección de las dos pendientes")
            total += 1
    return total


def ternas():
    cuenta = 0
    for q in (3, 5, 7, 11, 13):
        for a, b in product(range(1, q), repeat=2):
            soluciones = [0]*q
            for x, y, z in product(range(q), repeat=3):
                soluciones[(x*x+a*y*y+b*z*z) % q] += 1
            exigir(max(abs(v-q*q) for v in soluciones) <= q,
                   "conteo de ternas cuadráticas")
            cuenta += q
    return cuenta


def margen():
    inferior = R(0)
    for j in range(-5, 13):
        v = R(2)**(-j-1)
        z = R("1.0055")*v/32
        e = sum((-z)**k / factorial(k) for k in range(8))**32
        inferior += R(".9972") * R("1.0054") * v * e
    inferior -= 9*R(1, 368)**2
    exigir(inferior > R("1.4383"), "coste de las ternas")
    return int(10**6*inferior)


if __name__ == "__main__":
    exigir(argv[1:] in ([], ["--self-test"]), "argumentos")
    print("CONTROL_OK", mascara("--self-test" in argv), intersecciones(),
          ternas(), margen())
