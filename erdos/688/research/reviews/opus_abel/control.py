"""Orquestador. Contraste de los bordes de Abel propuestos por opus_abel.

Compara coeficientes en la base formal T_p/L_q, con L_t = log t y
T_p = L_p/p. No identifica potencias, ni necesita aproximar logaritmos.
"""
from collections import Counter
from fractions import Fraction as Q
from math import isqrt
import sys


def require(ok, msg):
    if not ok:
        print("VIOLATION:", msg)
        sys.exit(10)


def primes(x):
    return [p for p in range(2, int(x)+1) if all(p % k for k in range(2, isqrt(p)+1))]


def check(x, y, sign=1):
    lhs, rhs = Counter(), Counter()
    for p in primes(y):
        if x < p:
            lhs[p, p] += 1
        rhs[p, y] += 1
    for p in primes(x):
        rhs[p, x] -= 1
    grid = [x] + [p for p in primes(y) if x < p < y] + [y]
    for a, b in zip(grid, grid[1:]):
        for p in primes(a):
            rhs[p, a] += sign
            rhs[p, b] -= sign
    require(lhs == rhs, f"signo o extremo de Abel en ({x},{y}]")
    return sum(Q(count, p) for (p, _), count in lhs.items())


def main():
    altered = sys.argv[1:] == ["--self-test"]
    require(altered or not sys.argv[1:], "opción desconocida")
    require(check(2, 3, -1 if altered else 1) == Q(1, 3), "primos en ambos extremos")
    require(check(8, 10) == 0, "intervalo vacío")
    xs = [Q(t, 2) for t in range(3, 62)]
    total = sum(check(x, y) >= 0 for x in xs for y in xs if x <= y)
    require(total == 1770, "malla")
    print("CONTROL_OK coeficientes de Abel en 1770 intervalos, con 59 degenerados")


if __name__ == "__main__":
    main()
