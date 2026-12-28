#!/usr/bin/env python3
"""Controles exactos de las fórmulas finitas de la nota A. No prueba (A) ni (B)."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product
from math import gcd


class Violacion(Exception):
    pass


def exige(condicion, mensaje):
    if not condicion:
        raise Violacion(mensaje)


def pruebas_puntuales():
    cuentas = 0
    for u, v, t, k, lam in product(range(10), range(10), range(10),
                                   (2, 3, 5), (F(0), F(4, 9), F(1), F(7, 5), F(2))):
        x, w = u + v, max(0, u + v + t - 1)
        g, f = max(0, x - 1), max(0, t - 1)
        izq = 4 * u * v * (t <= k)
        exige(izq <= (g - lam * f)**2 + (3 + 2 * lam * (k - 1)) * g,
              "paso desde el exceso")
        exige(izq <= int(u + v + t >= 2) * (x - lam * t)**2 + 2 * lam * k * w,
              "paso desde el grado")
        cuentas += 1
    return cuentas


def masa(primos):
    return sum((F(1, p) for p in primos), F(0))


def grados(n, clases):
    d = [0] * (n + 1)
    for p, a in clases.items():
        for x in range(a % p or p, n + 1, p):
            d[x] += 1
    return d


def caso(n, largo, P, Q, B, k, mutacion, completo, distinguir=False):
    todos = list(P) + list(Q) + list(B)
    exige(len(todos) == len(set(todos)) and all(gcd(a, b) == 1 for a in todos
                                                for b in todos if a != b),
          "etiquetas repetidas o no coprimas")
    exige(max(P) * max(Q) < largo < min(P) * min(B), "escala de tramos")
    dp, dq = grados(n, P), grados(n, Q)
    jmax, resto = divmod(n, largo)
    pref = jmax * largo
    marcas = [d > k for d in dq]
    h = {}
    for p, ap in P.items():
        for j in range(jmax):
            fila = [x for x in range(j * largo + 1, (j + 1) * largo + 1)
                    if x % p == ap % p]
            h[p, j] = F(sum(marcas[x] for x in fila), len(fila))
            exige(h[p, j] < F(1, 2), "marca demasiado densa")
            exige(h[p, j] <= (F(largo, p) * masa(Q) + len(Q)) /
                  ((k + 1) * (F(largo, p) - 1)), "estimación de marcas")
    rho = max(a / (1 - a) for a in h.values())

    def g(p, x):
        a = h[p, (x - 1) // largo]
        return (int(marcas[x]) - a) / (1 - a)

    def deficits(C, U, faltan, bloque):
        m0 = n * masa(P) * masa(bloque)
        redondeos = len(P) * len(bloque)
        dc, du = m0 - C, m0 - U
        exige(0 <= (1 - rho**2) * dc <= du <= (1 + rho) * dc, "(1)")
        sup = resto * masa(P) * masa(bloque) + 2 * redondeos + 8 * faltan
        exige(faltan - redondeos <= dc <= sup, "(2), marcas")
        exige((1 - rho**2) * faltan - redondeos <= du <= sup, "(2), signos")

    tablas = {}
    enlaces_negativos = 0
    enlaces_positivos = 0
    for r in B:
        filas = []
        columnas = []
        for b in range(r):
            visitas = [x for x in range(b or r, n + 1, r)]
            total = sum(dp[x] for x in visitas)
            sin_marca = sum(dp[x] for x in visitas if not marcas[x])
            t, u = [0] * jmax, [0] * jmax
            for x in visitas:
                if x <= pref:
                    j = (x - 1) // largo
                    t[j] += dp[x]
                    u[j] += dp[x] * int(marcas[x])
            buenos = [a > 0 and 4 * c >= 3 * a for a, c in zip(t, u)]
            C, U = 0, F(0)
            por_origen, por_pareja = 0, F(0)
            por_etiqueta = []
            for p, ap in P.items():
                anterior, signo_anterior = C, U
                cadena = [x for x in visitas if x % p == ap % p]
                por_origen += len(cadena)
                for x, y in zip(cadena, cadena[1:]):
                    exige(y - x == p * r, "paso de la pareja")
                    if y <= pref and buenos[(x-1)//largo] and buenos[(y-1)//largo]:
                        cc = marcas[x] and marcas[y]
                        z = g(p, x) * g(p, y)
                        enlaces_negativos += int(z < 0)
                        enlaces_positivos += int(cc)
                        C += int(cc)
                        U += 0 if mutacion and z < 0 else z
                for x in cadena:
                    y = x + p * r
                    if y > pref or not buenos[(x-1)//largo] or not buenos[(y-1)//largo]:
                        continue
                    a, c = h[p, (x-1)//largo], h[p, (y-1)//largo]
                    por_pareja += ((F(1) if marcas[x] else -a / (1 - a)) *
                                   (F(1) if marcas[y] else -c / (1 - c)))
                por_etiqueta.append((C - anterior, U - signo_anterior))
            columnas.append(por_etiqueta)
            exige(U == por_pareja, "productos negativos omitidos")
            exige(total == por_origen, "multiplicidad")
            exige(abs(total - n * masa(P) / r) <= len(P), "resto chino")
            deficits(C, U, sin_marca, [r])
            filas.append((C, U, sin_marca))
        tablas[r] = filas
        if distinguir:
            for i in (0, 1):
                separado = sum(max(v[j][i] for v in columnas) for j in range(len(P)))
                compartido = max(fila[i] for fila in filas)
                exige(separado > compartido, "no se distinguieron los dos órdenes del máximo")

    elegidos = []
    extremos = []
    for i, decidir in enumerate((max, max, min)):
        bs = tuple(decidir(range(r), key=lambda b: tablas[r][b][i]) for r in B)
        elegidos.append(bs)
        extremos.append(sum(tablas[r][b][i] for r, b in zip(B, bs)))
    deficits(*extremos, B)

    lam = (masa(P) + masa(B)) / masa(Q)
    m = len(P) + len(B) + lam * len(Q)
    A = 2 * lam * k + min(3, 2 * max(1, lam**2))
    vistos = 0
    cohortes = product(*(range(r) for r in B)) if completo else sorted(set(elegidos))
    for bs in cohortes:
        db = grados(n, dict(zip(B, bs)))
        filas = [tablas[r][b] for r, b in zip(B, bs)]
        C, U, faltan = map(sum, zip(*filas))
        deficits(C, U, faltan, B)
        exige(C <= extremos[0] and U <= extremos[1] and faltan >= extremos[2],
              "optimizador")
        W = sum(max(0, p + b + q - 1) for p, q, b in zip(dp, dq, db))
        f = sum(p * b for p, q, b in zip(dp, dq, db) if q <= k)
        exige(f == faltan, "visitas sin marca")
        exige(4 * f <= m**2 + A * W, "(4)")
        # Numeradores enteros de (5) y (6).
        ld, ln = lam.denominator, lam.numerator
        a1 = sum((ld * max(0, p + b - 1) - ln * max(0, q - 1))**2
                 for p, q, b in zip(dp, dq, db))
        a2 = sum((ld * (p + b) - ln * q)**2
                 for p, q, b in zip(dp, dq, db) if p + q + b >= 2)
        exige(a1 <= ld**2 * (m**2 + 2 * lam * W), "(5)")
        exige(a2 <= ld**2 * (m**2 + 2 * max(1, lam**2) * W), "(6)")
        techo = resto * masa(P) * masa(B) + 2 * len(P) * len(B) + 2 * m**2 + 2 * A * W
        exige(all(0 <= n * masa(P) * masa(B) - z <= techo for z in extremos[:2]), "(7)")
        for h0 in (1, 2, 4):
            cuenta = sum(p * b for p, q, b in zip(dp, dq, db) if q > k and p <= h0)
            exige((k+1) * cuenta <= h0 * (n * masa(Q) * masa(B) + len(Q) * len(B)),
                  "(13)")
        vistos += 1
    return (sum(B), vistos, enlaces_negativos, enlaces_positivos)


def principal(mutacion):
    puntos = pruebas_puntuales()
    base = {2: 1, 3: 1, 5: 1, 7: 212}
    marcas = {q: a for a, primos in ((1, [11, 13, 17]), (1689, [19, 23, 29]),
                                     (1900, [31, 37, 41]), (219, [43, 47, 53]))
              for q in primos}
    grande = caso(2243, 400, base, marcas, [211, 223], 2, mutacion, False)
    exige(grande[2] > 0, "no se probó ningún producto negativo")
    pequena = {q: 1 for q in (5, 7, 11)} | {q: 63 for q in (13, 17, 19)}
    completo = caso(348, 58, {2: 1, 3: 0}, pequena, [31, 37], 2, False, True)
    borde = caso(359, 58, {2: 1, 3: 0}, pequena, [31, 37], 2, False, True)
    exige(completo[3] > 0 and borde[3] > 0, "no se probaron enlaces dobles")
    otros = {q: a for a, primos in ((1, [5, 7, 11]), (203, [13, 17, 19]),
                                     (80, [23, 29, 31]), (383, [37, 41, 43]))
             for q in primos}
    orden = caso(540, 180, {2: 1, 3: 2}, otros, [101], 2, False, True, True)
    if mutacion:
        raise RuntimeError("no se detectó la mutación")
    print("CONTROL_OK", "puntuales", puntos, "casos", grande, completo, borde, orden)


if __name__ == "__main__":
    opciones = ArgumentParser()
    opciones.add_argument("--self-test", action="store_true")
    try:
        principal(opciones.parse_args().self_test)
    except Violacion as exc:
        print("VIOLATION", exc)
        raise SystemExit(10)
