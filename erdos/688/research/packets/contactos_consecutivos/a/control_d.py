#!/usr/bin/env python3
"""Lectura D. Aritmética de umbrales y control combinatorio de las visitas."""
from argparse import ArgumentParser
from fractions import Fraction as F
from math import factorial


def exige(test, mensaje):
    if not test:
        print("VIOLATION", mensaje)
        raise SystemExit(10)


def racionales():
    beta, alto, t = F(9998, 10000), F(9999, 10000), F(199, 400)
    e_inf = sum(F(1, factorial(k)) for k in range(9))
    exige(beta * F(368, 1000) * e_inf > 1, "mínimo de P+")
    exige(F(490, 1000) < F(493, 1000) * beta, "T común vacía")
    exige(F(496, 1000) < beta * t < alto * t < F(499, 1000), "franja de S")
    exige(5**t.numerator > 2**t.denominator, "bloques solapados")
    exige(2 * F(499, 1000) == F(998, 1000) < 1, "término de redondeo")


def comprobar(duplicar):
    # Las familias finitas prueban inclusión e inyección, no las franjas asintóticas.
    N, K = 1703, 2
    P = ((2,), (2, 3), (3, 5))
    T = ((7, 11, 13, 17), (7, 11, 13, 19), (7, 11, 13, 23))
    S = (29, 29 if duplicar else 31, 37)
    Pt = set().union(*P)
    Tc = set.intersection(*map(set, T))
    Tg = set().union(*T)
    Q = set(S)
    A = Pt | Tg | Q
    a = {p: int(p not in (13, 17, 19)) for p in A}

    def grado(x, B, clases):
        return sum(x % p == clases[p] for p in B)

    def W(m, B, clases):
        return sum(max(0, grado(x, B, clases) - 1) for x in range(1, m + 1))

    w = W(N, A, a)
    Fglob = sum(grado(y, Pt, a) * grado(y, Q, a)
                for y in range(1, N + 1) if grado(y, Tc, a) <= K)
    registrados, rechazos, falta, tramos = set(), 0, 0, 0
    for j in range(3):
        m = 5**(j+2)
        perdida, malas = 0, 0
        tau = F(1, 5)
        for h in range(0, N-m+1, m):
            tramos += 1
            r = S[j]
            local = {p: (a[p]-h) % p for p in A}
            w0 = W(m, P[j] + T[j], local)
            perdida += w0
            if w0 > tau * m:
                malas += m
            # Probar la inyección incluso en las ventanas malas.
            for x in range(1, m+1):
                y = h+x
                if x % r != local[r] or grado(x, T[j], local) > K:
                    continue
                for p in P[j]:
                    if x % p != local[p]:
                        continue
                    exige(y % r == a[r] and y % p == a[p], "traslado")
                    exige(grado(y, Tc, a) <= K, "sentido de la inclusión")
                    exige((p, r, y) not in registrados, "se repite la terna")
                    registrados.add((p, r, y))
                    rechazos += int(grado(y, Tg, a) > K)
                    falta += int(y != x and y % r != local[r])
        exige(perdida <= w and tau * malas <= w, "presupuesto repetido")
    exige(len(registrados) <= Fglob, "masa global")
    exige(rechazos > 0 and falta > 0, "control degenerado")
    print("CONTROL_OK", tramos, len(registrados), Fglob, rechazos, falta)


if __name__ == "__main__":
    opciones = ArgumentParser()
    opciones.add_argument("--self-test", action="store_true")
    racionales()
    comprobar(opciones.parse_args().self_test)
