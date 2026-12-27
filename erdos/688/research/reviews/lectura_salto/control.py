#!/usr/bin/env python3
"""B-243. Controles racionales del descuento, del salto y de los extremos."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt


class Fallo(Exception):
    pass


def check(ok, *info):
    if not ok:
        raise Fallo(" ".join(map(str, info)))


def subconjuntos(P):
    for k in range(len(P) + 1):
        yield from combinations(P, k)


def primos(n):
    return tuple(p for p in range(2, n + 1) if all(p % d for d in range(2, isqrt(p) + 1)))


def filas(p, w):
    masas = [0] * p
    for i, wi in enumerate(w, 1):
        masas[i % p] += wi
    return masas


def techo(n, p):
    return (n + p - 1) // p


def envolvente(P):
    """Si P no es vacío, todo certificado estricto implica w_i < u."""
    if not P:
        return F(1)
    u = min((1 - sum((F(1, p) for p in P if p not in K), F(0))) / len(K)
            for K in subconjuntos(P) if K)
    check(sum(max(u, F(1, p)) for p in P) == 1, "envolvente", P, u)
    return u


def familias():
    """Solo se exige la condición necesaria de capacidad, sin presumir factibilidad."""
    modulos = tuple(range(1, 11))
    longitudes = {}
    for n in range(31):
        for p in modulos:
            a = max(filas(p, [1] * n))
            check(a == techo(n, p) and p * a <= n + p, "techo", n, p, a)
            longitudes[n, p] = a

    casos = pruebas = fronteras = refuerzos = etiquetas = 0
    for P in subconjuntos(modulos):
        if sum(F(1, p) for p in P) >= 1:
            continue
        u = envolvente(P)
        b, d = u.numerator, u.denominator
        for n in range(1, 31):
            total = sum(longitudes[n, p] for p in P)
            qmax = sum(3 * p > n for p in P)
            tmax = sum(2 * p > n for p in P)
            extra = sum(4 * p > n and 7 * p <= 2 * n for p in P)
            # 0 fuera de Q, 1 en Q sin T, 2 en T. Contrastar la reducción por tamaños.
            opciones = [range(3) if p > n // 2 else range(2) if p > n // 3 else (0,) for p in P]
            modos = Counter((len(P) - z.count(0), z.count(2)) for z in product(*opciones))
            tallas = {(q, t) for q in range(qmax + 1) for t in range(min(q, tmax) + 1)}
            check(modos.keys() == tallas, "anidamiento", n, P)
            for r in modulos:
                if r in P or total + longitudes[n, r] < n:
                    continue
                casos += 1
                der = (len(P) + longitudes[n, r]) * d
                for (q, t), multiplicidad in modos.items():
                    izq = q * (n * b - 2 * d) + t * d
                    # Con q>0 la expresión en u es una cota que no se alcanza.
                    check(izq <= der if q else izq < der, "descuento", n, P, r, q, t, u)
                    pruebas += 1
                    etiquetas += multiplicidad
                    fronteras += izq == der
                    if extra:
                        margen = 2 * (der - izq) - d * extra
                        check(margen >= 0 if q else margen > 0, "ensayo adicional", n, P, r, q, t)
                        refuerzos += 1
    check(casos > 0 and fronteras > 0 and refuerzos > 0, "cobertura insuficiente")
    return casos, pruebas, fronteras, refuerzos, etiquetas


def uniforme(p):
    return (F(1, p),) * p


def precios(P, w):
    check(min(w) >= 0 and sum(w) == 1, "pesos", w)
    M = {}
    for p in P:
        v = filas(p, w)
        M[p] = max(v)
        check(sum(v) == 1 and p * M[p] >= 1 and M[p] >= max(w), "precio", p, v)
    return M


def salto(n, r, mu, w, omitir=False):
    """Comprueba directamente las dos caras de un salto entre primos."""
    P = {p for p in primos(n) if p > r}
    check(r in primos(n) and set(mu) == P | {r} and len(w) == n, "familia", n, r)
    for p, v in mu.items():
        check(len(v) == p and min(v) >= 0 and sum(v) == 1, "mezcla", p)
    cargas = [sum(v[i % p] for p, v in mu.items()) for i in range(1, n + 1)]
    check(min(cargas) >= 1, "reposición", n, r, min(cargas))
    M = precios(P, w)
    check(sum(M.values()) < 1, "coste estricto", n, M)
    check(1 - sum(M.values()) <= max(filas(r, w)), "déficit del mismo peso", n)
    Q = {p for p in P if p > n // 3}
    T = {p for p in P if p > n // 2}
    check(T <= Q <= P, "inclusión", n)
    der = len(P) + (0 if omitir else techo(n, r))
    for i, wi in enumerate(w, 1):
        izq = len(Q) * (n * wi - 2) + len(T)
        check(izq < der, "descuento en n =", n, "r =", r, "i =", i, izq, ">=", der)
    return set(cargas), sum(M.values()), P, Q, T


def ejemplos(omitir):
    # F=0 en n=2. El certificado existe y no hay primo 2^F.
    check(precios({2}, uniforme(2))[2] < 1 and 1 not in primos(2), "salto sin primo")
    mu3 = {2: (0, 1), 3: (0, 0, 1)}
    c, m, P, Q, T = salto(3, 2, mu3, (F(7, 8), F(1, 8), 0))
    check(c == {1} and m == F(7, 8) and P == Q == T == {3}, "salto en tres")
    check(3 // 2 + techo(3, 3) < 3, "la capacidad falla con el suelo")
    # El coste uno puede coexistir con una cobertura.
    check(sum(precios(mu3, (F(1, 4), F(1, 2), F(1, 4))).values()) == 1, "igualdad")

    mu6 = {p: uniforme(p) for p in primos(6)}
    c, m, P, Q, T = salto(6, 2, mu6, uniforme(6))
    check(c == {F(31, 30)} and m == F(2, 3) and P == Q == {3, 5} and T == {5},
          "tercio y mitad en seis")
    union = [sum(any(i % p == a for p, a in zip(mu6, eleccion)) for i in range(1, 7))
             for eleccion in product(*(range(p) for p in mu6))]
    check(len(union) == 30 and max(union) == 5, "unión entera", union)

    # La mezcla de B-233 en n=23. El residuo cero módulo 23 representa al sitio 23.
    mu23 = {p: uniforme(p) for p in primos(23) if p >= 3}
    mu23[3] = (F(3, 10), F(7, 20), F(7, 20))
    mu23[23] = tuple(F(13 if (a or 23) % 3 else 36, 460) for a in range(23))
    c, m, P, Q, T = salto(23, 3, mu23, uniforme(23))
    check(sum(F(1, p) for p in mu23) < 1 and c == {F(74394429, 74364290)}
          and m == F(19, 23) and 23 in T, "mezcla no uniforme", c, m)

    # Un salto real con el mismo primo r=5 a ambos lados de q=n/k.
    for q, k, falta in [(37, 3, 8), (59, 2, 7)]:
        for delta in (-1, 0, 1):
            n = k * q + delta
            mu = {p: uniforme(p) for p in primos(n) if p >= 5}
            c, m, P, Q, T = salto(n, 5, mu, uniforme(n))
            check(5 ** 2 <= n < 5 ** 3 and min(c) > 1 and m == F(n - falta, n), "rango", n, m)
            grande, cola = (P, Q) if k == 3 else (Q, T)
            check(q in grande and (q in cola) == (delta < 0), "frontera", n, k)
            check(max(filas(q, [1] * n)) == k + (delta > 0), "longitud", q, n)

    # Mismo salto fraccionario en seis, certificado distinto del uniforme.
    w = tuple(F(a, 20) for a in (9, 6, 5, 0, 0, 0))
    _, m, _, _, _ = salto(6, 2, mu6, w, omitir)
    check(m == F(9, 10), "certificado no óptimo", m)


def extremos():
    cuenta = 0
    for n in range(9, 501):
        prim = primos(n)
        for k in (2, 3):
            cola = {p for p in prim if k * p > n}
            check(cola == set(prim) - set(primos(n // k)), "suelo", n, k)
        for r in prim:
            if r ** 2 <= n < r ** 3:
                check(r <= n // 3 and r * techo(n, r) <= 2 * n, "coste del primo", n, r)
                check(all(p > r for p in prim if 3 * p > n), "cola dentro del corte", n, r)
                cuenta += 1
    check(cuenta > 0, "faltan fronteras")
    return cuenta


def constantes():
    def margen(C):
        return F(2, 3) * (C - 2) + F(1, 2) - 1

    check(margen(F(11, 4)) == 0 and margen(3) == F(1, 6) and margen(8) == F(7, 2),
          "margen de las dos franjas")
    c = F(61, 20)
    check((2 - c) * F(921, 1000) + F(557, 1000) + (c - 2) * F(372, 1000)
          == -F(389, 20000) < -F(19, 1000), "margen de B-240")
    ganancia = (F(2, 7) - F(1, 4)) / 2
    check(ganancia == F(1, 56) == -margen(F(305, 112)), "margen adicional")


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--self-test", action="store_true", help="omitir el coste de reponer el dos")
    args = cli.parse_args()
    try:
        constantes()
        ejemplos(args.self_test)
        casos, pruebas, fronteras, refuerzos, etiquetas = familias()
        cuentas = extremos()
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    if args.self_test:
        print("Mutación no detectada")
        return 1
    print("CONTROL_OK familias", casos, "descuentos", pruebas, "igualdades", fronteras,
          "refuerzos", refuerzos, "extremos", cuentas, "etiquetadas", etiquetas)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
