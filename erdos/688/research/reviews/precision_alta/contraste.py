"""Pruebas suplementarias del orquestador a petición de la revisión de B-206."""
from fractions import Fraction as R
from itertools import combinations
from math import comb
import sys


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


def single(wrong=False):
    # Punto cubierto por un solo primo. Su propuesta no lo toca.
    a = R(1, 7)
    loss = a
    linear = 0 if wrong else 1
    return loss <= a*linear+a*a/2


def cut(wrong=False):
    # k=2, beta=3/4, V=2, theta=1/16.
    k, beta, V, theta = 2, R(3, 4), 2, R(1, 16)
    def W(y):
        if (not wrong) and y > V:
            return 0
        return 1-y*(1-(1-beta)**k)/theta+comb(y, 2)*beta**k/theta**2
    B = (k+1)*(V/theta)**k
    return all(abs(W(y)) <= B for y in range(50))


def count():
    checked = 0
    for m in (1, 2, 4):
        for N in range(2, 9):
            b = (m+1)*N
            for r in range(1, min(5, b//2)+1):
                for M in (1, 2, 5, 11):
                    actual = sum(comb(b, i)*M**i for i in range(r+1))
                    check(actual*r**r <= (r+1)*(3*b*M)**r, "conteo", m, N, r)
                    checked += 1
    # Codificación de posiciones de listas sin tabla de longitud N por lista.
    collected = 0
    for b in range(1, 13):
        for r in range(b+1):
            ranks = {sum(comb(x, j+1) for j, x in enumerate(t))
                     for t in combinations(range(b), r)}
            check(ranks == set(range(comb(b, r))), "rangos", b, r)
            collected += len(ranks)
    return checked, collected


def conditional():
    # Minimización completa y por etapas. Los pesos de la segunda etapa
    # se obtienen del prefijo de clases y de la cola libre. Se usan
    # longitudes distintas para ensayar los redondeos.
    ct = fails = 0
    for n in range(7, 42):
        for a in range(7):
            H = set(range(1, n+1)) - set(range(a or 7, n+1, 7))
            def el(p, z):
                return set(range(z or p, n+1, p))
            direct = min(len(H - (el(3, r) | el(5, s))) for r in range(3) for s in range(5))
            staged = min(min(len((H-el(3, r))-el(5, s)) for s in range(5)) for r in range(3))
            best3 = min(range(3), key=lambda r: len(H-el(3, r)))
            greedy = min(len((H-el(3, best3))-el(5, s)) for s in range(5))
            check(direct == staged <= greedy, "prefijo", n, a)
            ct += 1
            fails += greedy > direct
    check(fails > 0, "ensayo sin separación")
    return ct, fails


def main():
    if "--self-test" in sys.argv:
        check(single(True) or cut(True), "fallan la etiqueta propia y el tope")
        raise SystemExit(11)
    check(single() and not single(True), "etiqueta")
    check(cut() and not cut(True), "muestra truncada")
    print("CONTROL_OK", count(), conditional())


if __name__ == "__main__":
    main()
