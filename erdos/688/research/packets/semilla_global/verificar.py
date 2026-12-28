#!/usr/bin/env python3
"""B-345. Momentos de dos muestras y presupuesto de listas, con racionales."""

from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product
from math import factorial, isqrt

N = 2500
P = (19, 23, 29, 31, 37, 41, 43, 47)
S = sum(F(1, p) for p in P)
PROB = {p: 1 / (p * S) for p in P}


class Fallo(Exception):
    """Fallo reproducible de una igualdad o condición."""


def exigir(condicion, mensaje):
    if not condicion:
        raise Fallo(mensaje)


def parametros():
    u, v = F(36788, 100000), F(36789, 100000)
    exigir(u * sum(F(1, factorial(i)) for i in range(10)) > 1, "corte")
    exigir((3 * v - 1) / 2 == F(10367, 200000), "exponente de la muestra")
    primos = tuple(p for p in range(2, isqrt(N) + 1)
                   if p**100 > N**37 and p**200 <= N**99
                   and all(p % j for j in range(2, isqrt(p) + 1)))
    exigir(P == primos and sum(PROB.values()) == 1, "ley de la banda de prueba")
    exigir(max(P)**2 < N < min(P)**3 and S < 1, "escalas de la prueba")


def datos(z):
    filas = {p: set(range(z[p] or p, N + 1, p)) for p in P}
    grado = [0] * (N + 1)
    for p in P:
        for x in filas[p]:
            grado[x] += 1
    return filas, grado


def muestras(filas, grado, q, fallo):
    # Dos muestras de dos elementos. Se enumeran las 8^4 posibilidades.
    # Es una prueba de las identidades de momentos, sin inferir un límite.
    k = 4
    h = {x for x in filas[q] if grado[x] >= k + 2}
    exigir(h == {137}, "el cruce de grado ocho debe aparecer una sola vez")
    b = {}
    a = {}
    for p, r in product(P, repeat=2):
        comun = h & filas[p] & filas[r] if len({q, p, r}) == 3 else set()
        c = S**2 * F(q * p * r, N)
        b[p, r] = c * sum(F(1, grado[x] - 2) for x in comun)
        a[p, r] = c * len(comun)
    media = {p: sum(PROB[r] * b[p, r] for r in P) for p in P}
    for p in P:
        esperado = S * F(q * p * len(h & filas[p]), N) if p != q else 0
        exigir(media[p] == esperado <= 2 * S, "media condicionada")
    alpha = sum(PROB[p] * media[p] for p in P)
    exigir(alpha == F(q * sum(grado[x] - 1 for x in h), N), "primer momento")
    m2 = sum(PROB[p] * PROB[r] * b[p, r]**2 for p, r in product(P, repeat=2))
    parcial = sum(PROB[p] * media[p]**2 for p in P)
    exigir(parcial > alpha**2, "falta un término de dependencia discriminante")
    e, e2, pago = F(0), F(0), F(0)
    for p, s, r, t in product(P, repeat=4):
        peso = PROB[p] * PROB[s] * PROB[r] * PROB[t]
        cruces = ((p, r), (p, t), (s, r), (s, t))
        trim = sum(b[ij] for ij in cruces) / 4
        bruto = sum(a[ij] for ij in cruces) / 4
        exigir(trim <= bruto / k, "cota por el pago bruto")
        e += peso * trim
        e2 += peso * trim**2
        pago += peso * min(1, bruto / k)
    exigir(e == alpha and pago >= alpha / 8, "pago de la clase verdadera")
    conjunto = (m2 + 2 * parcial + alpha**2) / 4
    independiente = (m2 + 3 * alpha**2) / 4
    exigir(e2 > independiente, "se perdió la covarianza positiva")
    exigir(e2 == (independiente if fallo else conjunto),
           f"ignorar el índice común resta {(e2 - independiente)} al segundo momento")
    return str(alpha), str(e2 - independiente)


def actualizacion(filas, grado, z):
    # Una ronda con repeticiones en la entrada y pesos iniciales distintos.
    izquierda, derecha = (19, 19, 31), (23, 31, 43)
    w = {q: [1 + (b + q) % 4 + 4 * q * (b == z[q]) for b in range(q)] for q in P}
    h = {q: [F(c, sum(w[q])) for c in w[q]] for q in P}
    y = [sum(h[q][x % q] for q in P) for x in range(N + 1)]
    libres = {x for x in range(1, N + 1) if y[x] < 2}
    exigir(137 not in libres and 0 < len(libres) < N, "umbral de sitios")
    acumulado, v = F(0), F(0)
    for q in P:
        pago = [F(0)] * q
        for p, r in product(izquierda, derecha):
            if len({p, r, q}) != 3:
                continue
            c = S**2 * F(q * p * r, N * len(izquierda) * len(derecha))
            for x in filas[p] & filas[r] & libres:
                pago[x % q] += c
        bruto = sum(S**2 * F(q * p * r * len(filas[p] & filas[r] & filas[q] & libres),
                              N * len(izquierda) * len(derecha))
                    for p, r in product(izquierda, derecha) if len({p, r, q}) == 3)
        exigir(pago[z[q]] == bruto, "se usó un primo repetido")
        g = [min(1, c / 4) for c in pago]
        actual = sum(h[q][b] * g[b] for b in range(q))
        nuevos = [w[q][b] * (1 + g[b]) for b in range(q)]
        exigir(sum(nuevos) == sum(w[q]) * (1 + actual), "actualización")
        acumulado += actual / q
        v += sum(h[q][x % q] * (grado[x] - int(x in filas[q]))
                 * (grado[x] - int(x in filas[q]) - 1) for x in libres) / (4 * N)
    exigir(0 < acumulado and v <= sum(y[x] * grado[x] * (grado[x] - 1)
                                      for x in libres) / (4 * N), "pago de la predicción")
    return len(libres), sum(map(len, w.values()))

def listas(filas, grado):
    # Para este conjunto H se calculan directamente las puntuaciones exactas.
    sitios = {x for x in range(1, N + 1) if grado[x] >= 2 and x % 2 == 0}
    mu = sum(d * (d - 1) for d in grado)
    validacion = sum(PROB[p] * PROB[r] * S**2 * p * r *
                     F(len((filas[p] & filas[r]) - sitios), N)
                     for p, r in product(P, repeat=2) if p != r)
    exigir(0 < validacion < F(mu, N), "validación no trivial")
    exigir(validacion == F(mu - sum(grado[x] * (grado[x] - 1) for x in sitios), N),
           "error de la validación independiente")
    marcas = {}
    elegidas = set()
    for q in P:
        for b in range(q):
            valores = {x for x in sitios if x % q == b}
            score = F(q * sum(grado[x] - int(x in filas[q]) for x in valores), N)
            directo = sum(PROB[p] * S * p * q * F(len(valores & filas[p]), N)
                          for p in P if p != q)
            exigir(score == directo, "media de la puntuación con la diagonal omitida")
            marcas[q, b] = score
        mejor = max(range(q), key=lambda b: marcas[q, b])
        elegidas.add((q, mejor))
    masa = S
    for q, b in sorted(marcas, key=lambda par: (-marcas[par], par)):
        if (q, b) in elegidas:
            continue
        if masa + F(1, q) > 1:
            break
        elegidas.add((q, b))
        masa += F(1, q)
    exigir(1 - F(1, min(P)) < masa <= 1, "presupuesto de listas")
    k = {q: sum(r == q for r, _ in elegidas) for q in P}
    d0 = sum(F(k[q], q)**2 for q in P)
    exigir(masa == sum(F(k[q], q) for q in P) and d0 > 0, "pesos de las clases")
    v = [0] * (N + 1)
    for q, b in elegidas:
        for x in range(b or q, N + 1, q):
            v[x] += 1
    factorial2 = F(sum(t * (t - 1) for t in v), N)
    exigir(abs(factorial2 - masa**2 + d0) <= F(len(elegidas)**2, N), "resto chino")
    c = masa / S
    izquierda = d0 + factorial2 + F(1, N) * sum(
        (v[x] - c * grado[x])**2 - v[x] * (v[x] - 1) for x in sitios)
    derecha = d0 + factorial2 + F(1, N) * sum(
        v[x] - 2 * c * grado[x] * v[x] + c**2 * grado[x]**2 for x in sitios)
    exigir(izquierda == derecha, "identidad de los términos diagonales")
    return len(sitios), len(elegidas), str(masa)


def main():
    parser = ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        parametros()
        origen = {p: 137 % p for p in P}
        filas, grado = datos(origen)
        doble = muestras(filas, grado, 19, args.self_test)
        ronda = actualizacion(filas, grado, origen)
        presupuesto = listas(filas, grado)
        otro = listas(*datos({p: (p // 2 + 3 * i) % p for i, p in enumerate(P)}))
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK", doble, ronda, presupuesto, otro)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
