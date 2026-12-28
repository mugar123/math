"""Revisión independiente de B-380 C. Aritmética racional en dos ejemplos."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
import sys


def exigir(hecho, fallo):
    if not hecho:
        raise ValueError(fallo)


def testigos():
    # Clases iniciales de P y S con centro 1. Los seis destinos tienen D_T >= 3.
    P, S, n = (11, 13, 17), (37, 41, 43), 5000
    T = (19, 23, 29, 31, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107)
    destinos = (1, 408, 815, 1222, 482, 452)
    # Todo destino admite y=1. Los tres primeros retornos de 11,37 admiten y=408.
    alternativa = (1, 408, 408, 408, 482, 452)
    a = {q: destinos[i // 3] for i, q in enumerate(T)}
    c = {q: alternativa[i // 3] if i % 3 == 2 else 1 for i, q in enumerate(T)}
    hits = {x: [q for q in T if (x - a[q]) % q == 0] for x in range(1, n + 1)}
    marcados = {(r, x) for r in S for x in range(1, n + 1, r) if len(hits[x]) > 2}
    for x in destinos:
        exigir(len(hits[x]) >= 3, "falta un testigo genuino")
    grupos = descartes = distintos = 0
    for bits in product(range(2), repeat=5):
        f = {x: y if b else 1 for x, y, b in zip(destinos, alternativa, (0,) + bits)}
        for m in ((2, 2, 2), (3, 2, 2), (2, 3, 4)):
            largos = {}
            for r, p in product(S, P):
                for x in range(1, n + 1, p * r):
                    if x not in f:
                        continue
                    y = f[x]
                    exigir((y - 1) % (p * r) == 0, "segunda clase")
                    exigir(any((y - c[q]) % q == 0 for q in hits[x]), "testigo simultáneo")
                    largos.setdefault((r, y, p), set()).add(x)
            umbral = dict(zip(P, m))
            largos = {k: v for k, v in largos.items() if len(v) >= umbral[k[2]]}
            l = Counter((r, y) for r, y, _ in largos)
            for e in (F(1, 4), F(3, 4)):
                B = Counter()
                for (r, y, p), fila in largos.items():
                    if l[r, y] < e * umbral[p]:
                        B.update((r, x) for x in fila)
                exigir(sum(v * v for v in B.values()) <= (1 + e) * sum(B.values()),
                       "segundo momento del descarte simultáneo")
                exigir(sum(B.values()) <= (1 + e) * len(marcados), "coste de los grupos")
                descartes += bool(B)
            for r, y in l:
                filas = [fila for (s, z, p), fila in largos.items() if (s, z) == (r, y)]
                U = set().union(*filas)
                N = sum(map(len, filas))
                exigir(len(U) * (N + l[r, y] * (l[r, y] - 1)) >= N * N, "unión")
                activos = [q for q in T if (y - c[q]) % q == 0]
                exigir(len(U) <= sum(1 + n // (q * r) for q in activos), "capacidad")
                grupos += 1
                distintos += y != 1
    exigir(distintos and descartes, "faltan grupos de prueba")
    return grupos, distintos, descartes


def pesos(familia):
    base = sum(F(1, v) for v in familia)
    return {v: F(1, v) / base for v in familia}


def concentracion(mutante):
    P, S, n = (5, 7, 11), (13, 17, 19), 400
    mu, nu = pesos(P), pesos(S)
    claves = tuple(product(P, S))
    filas = {(p, r): tuple(range(1, n + 1, p * r)) for p, r in claves}
    V = sum(map(len, filas.values()))
    tv = sum(abs(mu[p] * nu[r] - F(len(filas[p, r]), V)) for p, r in claves) / 2
    casos = comunes = 0
    for bits in product(range(2), repeat=len(claves)):
        # Clases secundarias cero. El sitio 1, compartido por los p, recibe y=0.
        A, reales, Y = {r: Counter() for r in S}, Counter(), {p: set() for p in P}
        for (p, r), bit in zip(claves, bits):
            for x in filas[p, r]:
                y = p * r if bit and x != 1 else 0
                A[r][y] += mu[p] / len(filas[p, r])
                reales[y] += F(1, V)
                Y[p].add(y)
        discordia = sum(nu[r] * (1 - sum(h * h for h in A[r].values())) for r in S)
        cota = 0
        for p, pp in product(P, repeat=2):
            R = {r for y, z in product(Y[p], Y[pp]) for r in S
                 if y != z and y % r == z % r == 0}
            exigir(len(R) <= len(Y[p]) * len(Y[pp]), "lista de primos por diferencia")
            cota += mu[p] * mu[pp] * sum(nu[r] for r in R)
        exigir(discordia <= cota, "masa discordante")
        b, finales = Counter(), Counter()
        for r in S:
            y = max(A[r], key=A[r].get)
            b[y] += nu[r]
            finales[y] += nu[r] * A[r][y]
        masa = sum(finales.values())
        exigir((1 - masa) ** 2 <= discordia, "pérdida al fijar un valor")
        exigir(max(finales.values()) <= max(reales.values()) + tv, "variación total")
        u = {y: sum(mu[p] for p in P if y % p == 0) for y in b}
        pares = sum(mu[p] for y, z in combinations(b, 2) for p in P if y % p == z % p == 0)
        comunes += pares > 0
        exigir(sum(u.values()) <= 1 + (0 if mutante else pares),
               "omitir solapamientos de los valores finales")
        exigir(masa ** 2 <= max(finales.values()) * (1 + pares), "Cauchy final")
        casos += 1
    exigir(comunes > 0, "faltan solapamientos")
    return casos, comunes


if __name__ == "__main__":
    try:
        datos = concentracion("--self-test" in sys.argv)
        print("CONTROL_OK", "testigos", testigos(), "concentración", datos)
    except ValueError as exc:
        print("VIOLATION:", exc)
        raise SystemExit(10)
