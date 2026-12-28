"""Revisión de C. Dos controles por trayectorias y momentos enteros."""
from itertools import permutations, product
from math import prod
from collections import Counter
import sys


def exigir(premisa, motivo):
    if not premisa:
        raise ValueError(motivo)


def representante(a, p, b, q):
    """Primera solución estrictamente positiva de dos congruencias coprimas."""
    t = a + p * ((b - a) * pow(p, -1, q) % q)
    return t % (p * q) or p * q


def cadenas():
    l, m, r = 127, 6, 53
    n = l * m
    clases = ((3, 0), (5, 1))
    etiquetas = ((7, 120), (11, 120), (13, 120),
                 (17, 279), (19, 279), (23, 279))
    filas = {}
    bases = [Counter() for _ in range(r)]
    for b in range(r):
        for p, a in clases:
            primera = representante(a, p, b, r)
            fila = [divmod(x - 1, l) for x in range(primera, n + 1, p * r)]
            filas[b, p] = fila
            bases[b].update(j for j, _ in fila)
            invertida = {(m - 1 - j) * l + t for j, t in fila}
            exigir(all(y + p * r not in invertida for y in invertida),
                   "reaparece un paso al invertir")
    marcas = [[sum((j * l + t + 1 - u) % q == 0 for q, u in etiquetas) >= 3
               for t in range(l)] for j in range(m)]
    hist = Counter()
    masa = 0
    # El orden especifica el tramo de origen de cada posición, sin mover x.
    for origen in permutations(range(m)):
        celdas = [Counter() for _ in range(r)]
        candidatas = []
        for (b, p), fila in filas.items():
            ultimo = None
            for j, t in fila:
                if marcas[origen[j]][t]:
                    celdas[b][j] += 1
                    masa += 1
                    if ultimo is not None:
                        candidatas.append((b, ultimo, j))
                    ultimo = j
                else:
                    ultimo = None
        valor = Counter(b for b, i, j in candidatas
                        if all(4 * celdas[b][h] >= 3 * bases[b][h] for h in (i, j)))
        hist[max(valor.values(), default=0)] += 1
    datos = (sum(map(sum, marcas)), sum(map(len, filas.values())),
             masa, sorted(hist.items()))
    exigir(datos == (7, 407, 2520, [(0, 672), (1, 48)]), "histograma de C")
    return datos


def momentos(mutante):
    # L tiene un divisor de Q. Los otros dos primos no dividen L.
    l, m = 35, 6
    n = l * m
    q1 = ((7, 2), (11, 3), (13, 9))
    den = prod(q for q, _ in q1)
    centro = sum(den // q for q, _ in q1)
    fila = list(range(1, n + 1))
    dp = [int(x % 3 == 1) + int(x % 5 == 1) for x in fila]
    a = dp.count(1)
    tabla = [[sum((x + d * l - u) % q == 0 for q, u in q1)
              for x in fila] for d in range(m)]
    matriz = {}
    for d, e in product(range(m), repeat=2):
        cuenta = 0
        for (q, u), (r, v) in product(q1, repeat=2):
            s, t = u - d * l, v - e * l
            if q == r:
                if (s - t) % q or (mutante and d != e):
                    continue
                primero, paso = s % q or q, q
            else:
                primero, paso = representante(s, q, t, r), q * r
            cuenta += (n - primero) // paso + 1
        matriz[d, e] = cuenta
        exigir(cuenta == sum(x * y for x, y in zip(tabla[d], tabla[e])),
               "falta el primo que divide la longitud del tramo")
    for mascara in range(1, 1 << m):
        indices = [d for d in range(m) if mascara >> d & 1]
        k = len(indices)
        w = sum(max(0, p + z - 1) for d in indices for p, z in zip(dp, tabla[d]))
        suma = sum(sum(tabla[d]) for d in indices)
        segundo = sum(matriz[d, e] for d, e in product(indices, repeat=2))
        norma = den ** 2 * segundo - 2 * den * k * centro * suma + n * (k * centro) ** 2
        exigir(norma == sum((den * sum(tabla[d][x] for d in indices) - k * centro) ** 2
                            for x in range(n)), "centrado de los desplazamientos")
        exigir(max(0, a * k * centro - den * w) ** 2 <= a * norma,
               "desigualdad sin redondear de (C11)")
    return len(matriz), 2 ** m - 1


if __name__ == "__main__":
    try:
        datos = momentos("--self-test" in sys.argv)
        print("CONTROL_OK", "cadenas", cadenas(), "momentos", datos)
    except ValueError as error:
        print("VIOLATION:", error)
        raise SystemExit(10)
