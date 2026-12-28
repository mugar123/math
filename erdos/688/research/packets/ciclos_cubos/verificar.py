#!/usr/bin/env python3
"""B-340. Controles exactos de ciclos, orígenes, trazas y clases independientes."""

import sys
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import factorial, isqrt, prod


class ErrorDeControl(Exception):
    """Una igualdad o condición necesaria ha fallado."""


def exigir(condicion, *datos):
    if not condicion:
        raise ErrorDeControl(" ".join(map(str, datos)))


def log_uno_mas(u):
    # Serie alternada. Las sumas pares e impares encierran log(1+u).
    exigir(0 < u < 1, "dominio de la serie", u)
    bajo = sum((-1) ** (k + 1) * u ** k / k for k in range(1, 25))
    return bajo, bajo + u ** 25 / 25


def comparar_constantes():
    s, techo = log_uno_mas(F(1, 5))
    exigir(s - F(1, 7) > F("0.03946441") > 16 * F("0.0024665"), "margen del cubo")
    exigir(s * F(9, 10) - F(1, 7) > 16 * F("0.00132"), "margen por bloques")
    exigir(techo / 5 < F(1, 16), "camino del apéndice B")
    exigir(techo - F(11, 72) < F("0.02955"), "paridad con clases independientes")
    # Se divide por delta en las pendientes de los exponentes.
    margen = 4 * (F(-1, 8) - F(1, 100)) + 1
    exigir(margen / 3 > F(1, 8), "potencia de los caminos", margen)
    coste = F(5, 4) / (1 - F(5, 4) / 28)
    exigir(coste < F(3, 2), "recorte del extremo", coste)
    # Milésimas de exponente. Se opera con fracciones al tomar la raíz.
    a, b, j, t = 583, 590, 320, 10
    longitud = b + j
    aumento = b - a
    prohibidas = max(aumento + 2 * t, aumento + t + t, t)
    resto = max(b + aumento + t, F(3 * b + t + prohibidas, 2))
    exigir(resto < longitud < 1000, "resto de las ventanas", resto)
    exigir(1000 - longitud + b + t < 1000, "extremos perdidos")
    e0 = sum(F(1, factorial(i)) for i in range(9))
    exigir(F(a, 1000) * (e0 - 1) > 1, "transferencia al 688")
    franja, superior = log_uno_mas(F(b - a, a))
    exigir(F(1, 4) + 2 * superior < 1 and F(1, 2) - superior / 2 > F(1, 3),
           "cuota y recuperación")
    azar = franja ** 3 * F(a, b) ** 2 / 16
    exigir(azar > F(1, 10 ** 7), "masa de los saltos aislados", azar)
    return int(10 ** 9 * (s - F(1, 7))), int(10 ** 9 * franja), int(2 * resto)


def primo(q):
    return q >= 2 and all(q % k for k in range(2, isqrt(q) + 1))


def ejemplo_previo():
    m = 101 ** 3
    k = 80
    exigir((k - 1) ** 5 < 5 ** 5 * m <= k ** 5, "redondeo del bloque")
    etiquetas = (11003, 10733, 11273, 11003, 11393, 10613)
    saltos = (1, 40, 40, -1, -40, -40)
    x = 1
    origenes = {}
    bloques = set()
    sitios = set()
    for q, h in zip(etiquetas, saltos):
        exigir(primo(q) and m ** 2 < q ** 3 and q ** 5 <= m ** 4, "etiqueta", q)
        y = x + h * q
        exigir(1 <= y <= m and x not in sitios, "visita", x, y)
        exigir(origenes.setdefault(q, x % q) == y % q, "clase", q)
        b = (x - 1) // (q * k)
        exigir(b == (y - 1) // (q * k) and (q, b) not in bloques, "bloque", q, b)
        bloques.add((q, b))
        sitios.add(x)
        x = y
    exigir(x == 1 and len(origenes) == 5 and len(bloques) == 6, "ciclo previo")
    return k, len(bloques), len(origenes)


def trazas():
    # Grafo irregular. Dos bloques de una etiqueta y varias parejas por sitio.
    color = (0, 1, 2, 3, 0, 4, 5, 6, 7, 8)
    aristas = [(i, (i + 1) % 8, i) for i in range(8)]
    aristas += [(1, 6, 8), (3, 8, 8), (7, 9, 9), (9, 1, 10)]
    n = len(color)
    vecinos = [dict() for _ in range(n)]
    pares = set()
    for x, y, z in aristas:
        par = tuple(sorted((color[x], color[y])))
        exigir(par[0] != par[1] and par not in pares, "pareja repetida", par)
        pares.add(par)
        for u, v in ((x, y), (y, x)):
            exigir(z not in vecinos[u].values(), "sitio repetido en un bloque", u, z)
            vecinos[u][v] = z
    d = min(map(len, vecinos))
    transicion = [[F(int(j in vecinos[i]), len(vecinos[i])) for j in range(n)]
                  for i in range(n)]
    # Tr(P^k) = Tr((D^(-1) A)^k). No se redondean las raíces de los grados.
    pot = [[int(i == j) for j in range(n)] for i in range(n)]
    w = {}
    for k in range(1, 9):
        pot = [[sum(a * b for a, b in zip(fila, col)) for col in zip(*transicion)]
               for fila in pot]
        w[k] = sum(pot[i][i] for i in range(n))
    marca = [F(0)] * 8
    sitio = [F(0)] * 8
    total = F(0)
    sucios = F(0)
    entre_bloques = F(0)

    def paso(vs, zs, peso):
        nonlocal total, sucios, entre_bloques
        if len(zs) < 8:
            u = vs[-1]
            for v, z in vecinos[u].items():
                paso(vs + [v], zs + [z], peso / len(vecinos[u]))
            return
        if vs[-1] != vs[0]:
            return
        total += peso
        cs = [color[u] for u in vs[:-1]]
        if len(set(cs)) < 8 or len(set(zs)) < 8:
            sucios += peso
        for j in range(1, 8):
            if cs[j] == cs[0]:
                marca[j] += peso
                if vs[j] != vs[0]:
                    entre_bloques += peso
            if zs[j] == zs[0]:
                sitio[j] += peso

    for u in range(n):
        paso([u], [], F(1))
    exigir(total == w[8] and entre_bloques > 0, "recorridos cerrados")
    exigir(max(marca) == marca[2] <= w[6] / d, "traza de las etiquetas")
    exigir(max(sitio) == sitio[1] <= w[6] / d, "traza de los sitios")
    exigir(sucios <= 4 * sum(marca + sitio), "cota por unión")
    exigir(w[6] ** 3 <= w[2] * w[8] ** 2 and w[8] >= 1, "interpolación")
    limpio = total - sucios
    # El octógono exterior repite una etiqueta. Se puede evitar
    # pasando por el vértice 9, aunque el recorrido sigue midiendo ocho.
    exigir(limpio > 0 and sitio[1] > 0, "peso de las marcas")
    return str(total), str(marca[2]), str(sitio[1]), str(entre_bloques), str(limpio)


M = 32 ** 3
P, R = 1031, 1033
PRIMERA = ((3, 1601, 1759, 1811), (4, 1607, 1777, 1789), (5, 1609, 1867, 1699))
SEGUNDA = ((8, 1613, 1861, 1907), (9, 1619, 1753, 2011), (10, 1627, 2017, 1741))
COMPATIBLE = ((8, 1613, 1847, 1721), (9, 1619, 1993, 1571), (10, 1621, 1871, 1693))


def plantilla(datos, desplazamiento):
    return [((P, u, v, w, R), (x, x + u, x + u + v, 1 + desplazamiento + (i + 5) * R))
            for i, u, v, w in datos for x in (1 + i * P,)]


def crt(a, p, b, r):
    return (a + p * (((b - a) * pow(p, -1, r)) % r)) % (p * r)


def reconstruir_paso(a, q, b, x, y):
    # Comprueba por las tres parejas y sin proporcionar la coordenada faltante.
    exigir(y == x + q and 1 <= x < y <= M, "salto unitario", a, q, b)
    exigir(min(a * b, a * q, q * b) > M, "unicidad CRT")
    izq = crt(x % a, a, (y % b - q) % b, b)
    del_centro = crt(x % a, a, x % q, q)
    der = crt(y % b, b, x % q, q)
    exigir(izq == del_centro == x == der - q, "recuperación por parejas", a, q, b)


def semillas():
    # Control del lema combinatorio en los vectores no nulos sobre F_2.
    # No representa progresiones enteras.
    n = 63
    universo = set(range(1, n + 1))
    ternas = sorted((i, j, i ^ j) for i in universo for j in universo if i < j < (i ^ j))
    k = (n - 1) // 2
    for v in universo:
        otros = [u for terna in ternas if v in terna for u in terna if u != v]
        exigir(len(otros) == 2 * k and len(set(otros)) == 2 * k, "parejas", v)

    def componentes(s):
        s = set(s)
        while True:
            nuevas = {u for t in ternas if len(s.intersection(t)) == 2 for u in t}
            if nuevas <= s:
                break
            s.update(nuevas)
        libres = universo - s
        ady = {v: set() for v in libres}
        for t in ternas:
            if len(s.intersection(t)) == 1:
                u, v = set(t) - s
                ady[u].add(v)
                ady[v].add(u)
        tamanos = []
        while libres:
            cola = [libres.pop()]
            tam = 0
            while cola:
                v = cola.pop()
                tam += 1
                vecinos = libres.intersection(ady[v])
                cola.extend(vecinos)
                libres.difference_update(vecinos)
            tamanos.append(tam)
        return s, tamanos

    s = set()
    c = [1] * n
    historia = []
    while c:
        actual = len(c)
        historia.append(actual)
        variantes = [componentes(s | {z}) for z in sorted(universo)]
        disminucion = sum(actual - len(t) for _, t in variantes)
        chicas = sum(2 * m <= k for m in c)
        exigir(2 * disminucion >= k * chicas, "descenso medio", actual, disminucion)
        s, c = min(variantes, key=lambda par: len(par[1]))
        exigir(len(c) < actual, "sin avance", actual)
    exigir(s == universo, "cierre incompleto")
    return historia


def verificar_grupo(caminos):
    p, r = caminos[0][0][0], caminos[0][0][-1]
    clases, bloques, pares, todos, internos = {}, {}, set(), set(), set()
    x0 = caminos[0][1][0]
    d0 = caminos[0][1][-1] - x0
    for qs, xs in caminos:
        exigir(len(qs) == len(xs) + 1 and (qs[0], qs[-1]) == (p, r), "extremos")
        exigir(len(set(qs)) == len(qs) and not internos.intersection(qs), "interiores")
        internos.update(qs[1:-1])
        exigir(len(set(xs)) == len(xs) and not todos.intersection(xs), "sitios")
        todos.update(xs)
        for q, v, x in zip(qs, qs[1:], xs):
            par = tuple(sorted((q, v)))
            exigir(1 <= x <= M and par not in pares, "arista", x)
            pares.add(par)
            for u in (q, v):
                exigir(primo(u) and M ** 2 < u ** 3 and u ** 5 <= M ** 4, "primo", u)
                exigir(clases.setdefault(u, x % u) == x % u, "origen local", u, x)
                b = (x - 1) // (8 * u)
                exigir(bloques.setdefault(u, b) == b, "fuera del bloque", u, x)
        exigir(all(y - x == q for x, y, q in zip(xs, xs[1:], qs[1:-1])), "paso +1")
        for j in range(1, len(xs), 2):
            reconstruir_paso(qs[j - 1], qs[j], qs[j + 1], xs[j - 1], xs[j])
        delta = sum(qs[1:-1])
        z = crt(0, p, d0 - delta, r)
        z = min((z, z - p * r), key=abs)
        exigir(x0 + z == xs[0] and x0 + z + delta == xs[-1], "reconstrucción")
    ciclos = 0
    for (qs, xs), (vs, ys) in combinations(caminos, 2):
        visita = xs + ys[::-1]
        filas = qs[1:] + vs[-2::-1]
        suma = 0
        for x, y, q in zip(visita, visita[1:] + visita[:1], filas):
            h, resto = divmod(y - x, q)
            exigir(resto == 0 and 0 < abs(h) < 8, "salto", h, q)
            suma += h * q
        exigir(suma == 0 and len(set(filas)) == len(filas), "cierre")
        ciclos += 1
    return clases, todos, pares, ciclos


def traslacion(primero, segundo, requerir):
    a, xs, _, _ = verificar_grupo(primero)
    b, ys, _, _ = verificar_grupo(segundo)
    exigir(a.keys() & b.keys() == {P, R}, "anclas")
    z = crt(a[P] - b[P], P, a[R] - b[R], R)
    bajo = 1 - min(ys) - (M - max(xs))
    alto = M - max(ys) - (1 - min(xs))
    disponibles = [v for v in (z, z - P * R) if bajo <= v <= alto]
    if requerir:
        exigir(len(disponibles) == 1, "orígenes incompatibles", z, bajo, alto)
    return z, disponibles


def ejemplos():
    a, b, c = plantilla(PRIMERA, 0), plantilla(SEGUNDA, 200), plantilla(COMPATIBLE, 0)
    la, lb, lc = map(verificar_grupo, (a, b, c))
    exigir(not la[2].intersection(lb[2] | lc[2]), "pareja repetida al cruzar")
    exigir(not la[1].intersection(lb[1] | lc[1]), "visita repetida al cruzar")

    def indices(t, q):
        return {(x - 1) // q for filas, xs in t
                for u, v, x in zip(filas, filas[1:], xs) if q in (u, v)}

    for q in (P, R):
        exigir(not indices(a, q).intersection(indices(b, q) | indices(c, q)),
               "índices ocupados")
    z, opciones = traslacion(a, b, False)
    exigir(z == 100 * P and not opciones, "exclusión por dos anclas")
    exigir(traslacion(a, c, True) == (0, [0]), "ejemplo realizable")
    paralelas = [((P, q, R), (1 + i * P, 1 + (i + 3) * R))
                 for i, q in ((10, 3119), (11, 3121))]
    lp = verificar_grupo(paralelas)
    return la[3] + lc[3], lp[3], z


def probabilidad():
    # Un salto de 5, con las otras etiquetas sorteadas módulo su primo.
    x, y = 2, 7
    demas = (7, 11, 13, 17)
    dp = {(0, 0): F(1)}
    for p in demas:
        nuevo = defaultdict(F)
        for z in range(p):
            for (i, j), peso in dp.items():
                nuevo[i + (x % p == z), j + (y % p == z)] += peso / p
        dp = nuevo
    ninguno = prod(1 - F(2, p) for p in demas)
    uno = sum(F(1, p * r) * prod(1 - F(2, u) for u in demas if u not in (p, r))
              for p in demas for r in demas if p != r)
    exigir(dp[1, 1] == uno and dp[0, 0] == ninguno and sum(dp.values()) == 1,
           "ley de los dos sitios")
    utiles = sum((i // 2) * peso for (i, _), peso in dp.items())
    media = sum(F(1, p) for p in demas)
    exigir(2 * utiles == media - (1 - ninguno) / 2, "incidencias pares")
    return str(uno / 8), str(2 * utiles)


def main():
    if sys.argv[1:] == ["--self-test"]:
        traslacion(plantilla(PRIMERA, 0), plantilla(SEGUNDA, 200), True)
        raise RuntimeError("se admitió una traslación imposible")
    exigir(not sys.argv[1:], "argumentos inesperados")
    print("CONTROL_OK", comparar_constantes(), ejemplo_previo(), trazas(), ejemplos(),
          probabilidad(), semillas())


if __name__ == "__main__":
    try:
        main()
    except ErrorDeControl as fallo:
        print("VIOLATION:", fallo)
        raise SystemExit(10)
