#!/usr/bin/env python3
"""B-236. Control de extremos, huecos y parámetros del ensayo escrito."""
import argparse
from fractions import Fraction as Q
from itertools import product
from math import factorial, isqrt


class Fallo(Exception):
    pass


def exigir(condicion, *datos):
    if not condicion:
        raise Fallo(" ".join(map(str, datos)))


def primos(n):
    return tuple(p for p in range(2, n + 1)
                 if all(p % q for q in range(2, isqrt(p) + 1)))


def fila(n, p, a):
    # La clase cero empieza en p dentro de 1,...,n.
    return set(range(1 + (a - 1) % p, n + 1, p))


def huecos(n, P, a, j=0):
    return {i for i in range(1, n + 1)
            if all((i - a[p] - j) % p for p in P)}


def salto(mutacion):
    n, x, y = 3, Q(7, 4), Q(2)
    a = {2: 1, 3: 2}
    antes = tuple(p for p in primos(n) if x < p)
    despues = tuple(p for p in primos(n) if y < p)
    nuevos = tuple(p for p in primos(n)
                   if x < p and (p < y if mutacion else p <= y))
    G = huecos(n, antes, a)
    H = huecos(n, despues, a)
    exigir(not G and H == {1, 3}, "salto", G, H)
    exigir(huecos(n, antes, a, 1) == {1}, "borde")
    coste = sum(len(fila(n, p, a[p])) for p in nuevos)
    exigir(len(H) <= len(G) + coste, "n=3, extremo superior de la franja,",
           len(H), ">", len(G) + coste)
    exigir(2 * n * (y / x - 1) == Q(6, 7) < len(H) - len(G)
           <= 2 * n * (y / x - 1 + 1 / x), "redondeo de los extremos")
    precio = lambda p: max(len(fila(n, p, a0)) for a0 in range(p))
    exigir(sum(map(precio, despues)) == 1 and sum(map(precio, antes)) == n,
           "estrictez del certificado uniforme")


def pequenos():
    asignaciones = cambios = traslados = balances = 0
    for n in range(2, 9):
        I = range(1, n + 1)
        P = primos(n)
        bandas = {r: tuple(p for p in P if r < p) for r in I}
        pesos = [[1] * n, [i % 3 for i in I]]
        topes = []
        for w in pesos:
            M = {p: max(sum(w[i-1] for i in fila(n, p, z))
                        for z in range(p)) for p in P}
            topes.append({r: sum(M[p] for p in B) for r, B in bandas.items()})
        for residuos in product(*(range(p) for p in P)):
            a = {p: z + 10**20 * p for p, z in zip(P, residuos)}
            asignaciones += 1
            A = {p: fila(n, p, a[p]) for p in P}
            G = {r: huecos(n, B, a) for r, B in bandas.items()}
            for r, B in bandas.items():
                exigir(G[r] == set(I).difference(*(A[p] for p in B)), "filas", n, r)
                for d in range(r, n + 1):
                    coste = sum(len(A[p]) for p in P if r < p <= d)
                    exigir(G[r] <= G[d] and len(G[d]) <= len(G[r]) + coste,
                           "restricción", n, r, d)
                    exigir(coste * r <= 2 * n * (d - r + 1), "coste", n, r, d)
                    cambios += 1
                for j in range(n + 2):
                    H = huecos(n, B, a, j)
                    exigir(H <= set(range(1, j + 1)) | {i + j for i in G[r]},
                           "traslado", n, r, j)
                    traslados += 1
                    D = [sum(i in fila(n, p, a[p] + j) for p in B) for i in I]
                    for w, M in zip(pesos, topes):
                        W = sum(w)
                        if M[r] >= W:
                            continue
                        Y = sum(t * max(d - 1, 0) for t, d in zip(w, D))
                        C = sum(t * d for t, d in zip(w, D))
                        Z = sum(w[i-1] for i in H)
                        exigir(len(B) * max(w) <= M[r] and C <= M[r] < W,
                               "precios", n, r, j)
                        exigir(W + Y == C + Z and Y < Z <= max(w) * (j + len(G[r])),
                               "balance", n, r, j)
                        balances += 1
    return asignaciones, cambios, traslados, balances


def parametros():
    # L0 es una cota para log n. Las comparaciones evitan calcular n o log n.
    L0 = 10**9
    u, v = Q("0.36787950"), Q("0.36787960")
    eta, tau = Q("0.0000002"), Q("0.1036394")
    sigma, rho = Q("0.1036397"), Q("0.10364")
    y = 1 - eta / 2
    kappa = Q(1, 10**14)
    e_inf = sum(Q(1, factorial(i)) for i in range(11))
    e_sup = sum(Q(1, factorial(i)) for i in range(3)) + Q(1, 6) * Q(4, 3)
    e_sup_fino = e_inf + Q(12, 11 * factorial(11))
    exigir(2 < e_inf < e_sup_fino < e_sup < Q(11, 4), "intervalo para e")
    exigir(Q("0.10363") < 3 / e_sup_fino - 1, "redondeo hacia abajo")
    exigir(Q(9, 25) < 1 / e_sup and 1 / e_inf < u < v < y < 1, "bandas")
    exigir(1 - e_sup / 3 > Q(30, L0), "cobertura uniforme en 1/3")
    exigir(1 - 1 / (u * e_inf) > (10 / u + 9) / L0, "precio en u")
    m = Q(2, 10**7)
    cola = Q(8, 10**8)
    exigir((v - u) / v - 10 / (u * L0) >= m, "masa S")
    exigir(1 - y - 10 / (y * L0) >= cola, "masa superior")
    exigir(3 / e_inf - 1 < tau < sigma < rho and 0 < eta < tau < Q(1, 8),
           "exponentes")
    exigir(1 - rho == Q("0.89636"), "exponente de huecos")
    margenes = (eta / 2, u, 1 - tau - 2 * v, tau - (3 * v - 1 + 2 * eta),
                tau - eta, sigma, sigma - tau, Q(1, 4) - tau)
    exigir(min(margenes) * L0 >= 100, "potencia insuficiente", min(margenes))
    # e^(d L) >= 2^100 L/L0 para L >= L0 y d L0 >= 100.
    q = Q(1, 2**100)
    exigir(q < min(cola, Q(1, 12), kappa, Q(1, 16 * L0)), "cola, corte o ventana")
    exigir(q < m and m * (m - q) >= 2 * kappa, "diagonal")
    exigir((3 + 6 * kappa) * q < kappa**2, "momento y borde")
    exigir(Q(1, 8) + 2 * (Q(1, 8) + Q(1, 8)) < 1, "franja añadida")
    return L0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        salto(args.self_test)
        a, c, t, b = pequenos()
        umbral = parametros()
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK asignaciones", a, "cambios", c, "traslados", t,
          "balances", b, "log_n_min", umbral)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
