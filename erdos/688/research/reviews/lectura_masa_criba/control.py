#!/usr/bin/env python3
"""B-247. Contraste racional de la masa, la raíz, el intervalo y la transferencia."""

from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import cache
from math import gcd, isqrt


class Fallo(Exception):
    pass


def check(condicion, *datos):
    if not condicion:
        raise Fallo(" ".join(map(str, datos)))


@cache
def serie(y):
    """Encierra -log(1-y) entre el polinomio de grado 40 y éste más una cola."""
    check(0 <= y <= Q(1, 2), "dominio de la serie", y)
    bajo = sum(y**i / i for i in range(1, 41))
    return bajo, bajo + y**41 / (41 * (1 - y))


@cache
def logaritmo(n):
    check(n >= 1, "dominio del logaritmo", n)
    k = n.bit_length() - 1
    a, b = serie(Q(n - 2**k, n))
    c, d = serie(Q(1, 2))
    return a + k * c, b + k * d


def masas(N, exigir_coprimos):
    # Inversión de la suma sobre divisores. Los pares se generan por otra vía.
    mu = [0] * (N + 1)
    mu[1] = 1
    pesos = [Q()] * (N + 1)
    for d in range(1, N + 1):
        for k in range(2 * d, N + 1, d):
            mu[k] -= mu[d]
        libre = all(d % (r * r) for r in range(2, isqrt(d) + 1))
        check(mu[d]**2 == int(libre), "Möbius", d)
        if libre:
            for t in range(1, isqrt(N // d) + 1):
                if exigir_coprimos and gcd(d, t) != 1:
                    continue
                pesos[d * t**2] += Q(1, d) * Q(1, t)**2

    B = [Q()]
    S = T = Q()
    for D in range(N + 1):
        if D:
            check(pesos[D] == Q(1, D), f"m={D}", "peso", pesos[D], "esperado", Q(1, D))
            B.append(B[-1] + Q(mu[D]**2, D))
            S += Q(1, D)
            T += Q(1, D**2)
        restringida = sum(B[D // (t*t)] / (t*t) for t in range(1, isqrt(D) + 1))
        inf, sup = logaritmo(D + 1)
        check(restringida == S <= B[D] * T, "suma armónica", D)
        check(T <= 2 - Q(2, D + 1) and sup <= S <= 2 * B[D], "cota de masa", D)
        if D < 12:
            check(sup <= B[D], "fallo prematuro del factor uno", D)
        if D == 12:
            G = sum(Q(mu[d]**2, sum(gcd(k, d) == 1 for k in range(1, d + 1)))
                    for d in range(1, D + 1))
            check(B[D] == Q(1951, 770) < Q(64, 25) < inf <= sup < G == Q(113, 30),
                  "denominadores d y φ(d)", D)
    check(B[0] == 0 and B[1] == 1 and B[7] == B[8] == Q(82, 35), "masas de frontera")
    return B


def raiz(H):
    return isqrt(isqrt(H))


def bloques(B):
    # Para cada D se mayoran H^{-1} D^4 y log H en extremos opuestos.
    for D in range(7, len(B)):
        bajo, alto = D**4, (D + 1)**4 - 1
        check(raiz(bajo - 1) == D - 1 and raiz(bajo) == raiz(alto) == D,
              "cambio de bloque", D)
        L = 4 * logaritmo(D + 1)[1]
        b = B[D]
        check(b >= 1 and (b + 1) * L <= 16 * b**2, "transferencia en bloque", D)
    for H in range(65537):
        d = raiz(H)
        check(d**4 <= H < (d + 1)**4, "raíz entera", H)
    for k in (2**53 + 1, 10**80 - 1):
        for salto in (-1, 0, 1):
            check(raiz(k**4 + salto) == k - int(salto < 0), "raíz grande", k, salto)
    for H, nivel in ((2981, 8), (8886111, 16)):
        check(logaritmo(H - 1)[1] < nivel < logaritmo(H)[0], "umbral", H, nivel)


def contar(A, H):
    """El índice i representa A+1+i. Se tachan múltiplos desde el cuadrado."""
    check(A >= 1 and H >= 0, "dominio del recuento", A, H)
    lista = bytearray([1]) * H
    for r in range(2, isqrt(A + H) + 1):
        inicio = max(r*r, (A // r + 1) * r)
        if inicio <= A + H:
            lista[inicio - A - 1::r] = bytes(1 + (A + H - inicio) // r)
    return lista.count(1)


def intervalos(B):
    # Dos extremos primos. Desplazar solo uno permite detectar ambos errores.
    x, y = 2999, 5981
    for p in (x, y, 4099):
        check(all(p % d for d in range(2, isqrt(p) + 1)), "primo de frontera", p)
    check(contar(x, y - x - 1) + 1 == contar(x, y - x) == contar(x + 1, y - x - 1) == 352,
          "extremos de (2999,5981]")
    check(contar(x - 1, y - x + 1) == 353, "incluir el extremo izquierdo")
    for A, H, D, esperado in ((1, 0, 1, 0), (1, 1, 1, 1), (2, 3, 2, 2)):
        P = contar(A, H)
        check(P == esperado and P * B[D]**2 <= H*B[D] + D**4, "premisa con H corto", A, H)
    check(contar(4096, 4096) == 464 and contar(4096, 3) == 1, "banda sin cortar en n")

    casos = [(H, H) for H in (2981, 2982, 4095, 4096, 4097, 65536, 8886110, 8886111)]
    casos += [(2999, 2981), (3000, 2981), (2999, 2982), (4096, 4095), (4099, 4097)]
    recuentos = {}
    for A, H in casos:
        D = raiz(H)
        P, b = contar(A, H), B[D]
        recuentos[A, H] = P
        inf, L = logaritmo(H)
        check(1 <= D <= H <= A and 8 <= inf <= L <= 8*b, "dominio", A, H)
        margenes = (H*b + D**4 - P*b**2, H - D**4, H*(b - 1), P*b*(8*b - L))
        check(min(margenes) >= 0, "premisa o signo", A, H)
        check(b*(16*H - P*L) == 8*sum(margenes[:3]) + margenes[3] >= 0,
              "identidad de transferencia", A, H)
    H = 8886111
    bajo, alto = logaritmo(H)
    check(16*H // alto == 16*H // bajo == H - 1, "primer ahorro", H)
    return len(recuentos), recuentos[H, H]


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--self-test", action="store_true", help="exigir coprimalidad de d y t")
    args = cli.parse_args()
    try:
        B = masas(256, args.self_test)
        bloques(B)
        casos, primos = intervalos(B)
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK masas", len(B), "bloques", len(B) - 7,
          "intervalos", casos, "P(8886111,8886111)", primos)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
