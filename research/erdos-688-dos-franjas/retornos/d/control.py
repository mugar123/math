"""Pruebas finitas de D8, la reducción de D9 y el sumatorio de D11."""

from fractions import Fraction as F
from itertools import product
from math import factorial
from sys import argv


def check(ok, msg):
    if not ok:
        print("VIOLATION:", msg)
        raise SystemExit(10)


def tabla():
    for m, f, u in ((1, 100, 737), (1, 99, 750), (1, 46, 1420),
                    (2, 67, 1422), (3, 92, 1419)):
        c = 1 - 1/sum(F(m**j, factorial(j)) for j in range(21))
        bound = 2 - F(f, 100*m)*(2*c-c*c/368)
        check(bound < F(u, 1000), (m, f, u))


def parejas(mutante):
    # Esta parte sólo usa las ecuaciones para k, no una cota asintótica.
    n, r = 407, 17
    primos = (5, 7, 11, 13)
    tests = 0
    for a, b in ((0, 1), (-1, 2), (97, 3), (-735, 4), (2501, 2)):
        for z in range(r):
            cuenta = 0
            por_k = 0
            for x in range(z or r, n+1, r):
                if b*x != a:
                    g = sum((b*x-a) % p == 0 for p in primos)
                    cuenta += g*(g-1)
            for p, q in product(primos, repeat=2):
                if p == q:
                    continue
                pq = p*q
                for k in range(-((a-b)//pq), (b*n-a)//pq+1):
                    por_k += (k != 0 and (mutante or (k*pq+a) % b == 0)
                              and (k*pq+a-b*z) % r == 0)
            check(cuenta == por_k, ("parejas", a, b, z, cuenta, por_k))
            tests += 1
    return tests


def inicios():
    # Identidad exacta de multiplicidades en los dos recortes de una escala.
    tests = 0
    for n in range(2, 58):
        for h in range(1, n//2+1):
            c = [0]*(n-h+1)
            for i in range(n-2*h+1):
                c[i] += 1
                c[i+h] += 1
            check(max(c) <= 2 and sum(c) == 2*(n-2*h+1), (n, h))
            tests += 1
    return tests


if __name__ == "__main__":
    check(argv[1:] in ([], ["--self-test"]), "argumentos")
    tabla()
    print("CONTROL_OK", parejas("--self-test" in argv), inicios())
