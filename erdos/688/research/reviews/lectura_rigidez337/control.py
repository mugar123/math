#!/usr/bin/env python3
"""B-337. Contrastes en progresiones, núcleos y evaluaciones de monomios."""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations, permutations
from math import gcd, isqrt, prod


class Fallo(Exception):
    """Una igualdad o un testigo exacto han fallado."""


def exigir(prueba, causa, *datos):
    if not prueba:
        raise Fallo(causa, *datos)


def exterior(filas):
    """Todos los menores que usan cada fila, por el producto exterior en orden."""
    estados = {0: 1}
    for fila in filas:
        activos = [(1 << j, z) for j, z in enumerate(fila) if z]
        nuevos = {}
        for mascara, valor in estados.items():
            for bit, z in activos:
                if bit & mascara:
                    continue
                clave = mascara | bit
                signo = -1 if (mascara // bit).bit_count() % 2 else 1
                nuevos[clave] = nuevos.get(clave, 0) + signo * valor * z
        estados = {k: v for k, v in nuevos.items() if v}
    return estados


def base(filas, q=0):
    """Vectores de una base del núcleo en Q o F_q, por eliminación completa."""
    datos = [[u % q if q else Fraction(u) for u in fila] for fila in filas]
    n = len(datos[0])
    pivotes = []
    for j in range(n):
        k = len(pivotes)
        t = next((h for h in range(k, len(datos)) if datos[h][j]), None)
        if t is None:
            continue
        datos[k], datos[t] = datos[t], datos[k]
        a = datos[k][j]
        if q:
            inv = pow(a, -1, q)
            datos[k] = [u * inv % q for u in datos[k]]
        else:
            datos[k] = [u / a for u in datos[k]]
        for h, fila in enumerate(datos):
            if h != k and fila[j]:
                r = [u - fila[j] * v for u, v in zip(fila, datos[k])]
                datos[h] = [u % q for u in r] if q else r
        pivotes.append(j)
    salida = []
    for j in range(n):
        if j in pivotes:
            continue
        v = [0] * n
        v[j] = 1
        for h, p in enumerate(pivotes):
            v[p] = -datos[h][j] % q if q else -datos[h][j]
        salida.append(v)
    return salida


M = 1000
P = (59, 41, 73, 47, 71, 61, 83, 37)
C = (43, 23, 63, 26, 2, 22, 83, 25)
N = len(P)
X = tuple(range(c, M + 1, p) for p, c in zip(P, C))
T = {(i, j) for i, j in combinations(range(N), 2) if j - i <= 2}
A, B = (0, 7), (2, 7)


def sitio(i, j):
    comun = set(X[i]).intersection(X[j])
    exigir(len(comun) == 1, "intersección", i, j)
    return comun.pop()


def ecuaciones(aristas, abscisa=False):
    filas = []
    for i, j in sorted(aristas):
        x = sitio(i, j)
        fila = [0] * (2 * N)
        fila[2*i:2*i+2] = [1, x if abscisa else X[i].index(x)]
        fila[2*j:2*j+2] = [-1, -x if abscisa else -X[j].index(x)]
        filas.append(fila)
    return filas


def caminos(cambio):
    # De la arista central salen dos caminos de triángulos. La fila 4 vale cero.
    datos = {4: (0, 0), 5: (-X[5].index(sitio(4, 5)), 1)}

    def evaluar(i, x):
        u, v = datos[i]
        return u + X[i].index(x) * v

    for k in (3, 6, 2, 7, 1, 0):
        vecinos = [i for i in datos if 0 < abs(i-k) <= 2]
        exigir(len(vecinos) == 2, "padres", k)
        i, j = vecinos
        x, y = sitio(i, k), sitio(j, k)
        t, w = X[k].index(x), X[k].index(y)
        exigir(0 < abs(t-w) < min(P), "índices", k)
        v = Fraction(evaluar(i, x) - evaluar(j, y), t-w)
        datos[k] = evaluar(i, x) - v*t, v
    for i, j in T:
        x = sitio(i, j)
        exigir(evaluar(i, x) == evaluar(j, x), "propagación", i, j)
    residuos = []
    for i, j in (A, B):
        x = sitio(i, j)
        residuos.append(evaluar(i, x) - evaluar(j, x))
    exigir(residuos == [Fraction(119351, 528), Fraction(-2627, 11)],
           "residuos", residuos)
    # La igualdad de las pendientes 4 y 5 detecta el plano afín en este par.
    objetivo = [0] * (2*N)
    objetivo[9], objetivo[11] = P[5], -P[4]
    for ausente in (None, (0, 2), (5, 7)):
        grafo = (T | {A}) - {ausente}
        if cambio == "camino" and ausente is None:
            grafo.remove((0, 2))
        nucleo = base(ecuaciones(grafo))
        libre = any(sum(a*b for a, b in zip(v, objetivo)) for v in nucleo)
        exigir(libre == (ausente is not None), "camino", ausente)
    return tuple(map(str, residuos))


def contenidos(cambio):
    # Al omitir un sitio quedan catorce ecuaciones. También recorremos las
    # quince elecciones de filas para el contenido de la matriz sin borrado.
    total = T | {A, B}
    exigir(len({sitio(*e) for e in total}) == len(total) == 15, "sitios")
    g = gx = 0
    riesgos = {}
    valores = {}
    for e in sorted(total):
        sub = total - {e}
        mat = ecuaciones(sub)
        m = exterior(mat)
        mx = exterior(ecuaciones(sub, True))
        d, dx = gcd(*m.values()), gcd(*mx.values())
        exigir(d > 0 and dx == prod(P)*d, "contenido en abscisa", e, d, dx)
        g, gx = gcd(g, d), gcd(gx, dx)
        valores[e] = d
        for i, p in enumerate(P):
            mascara = (1 << (2*N)) - 2 - (1 << (2*i+1))
            exigir(abs(m.get(mascara, 0)) == d*p, "cofactor", e, p)
            orden = len(base(mat, p))
            exigir(orden == 2 + (d % p == 0), "rango propio", e, p)
            if orden > 2:
                riesgos.setdefault(p, []).append(sitio(*e))
    exigir((g, gx, valores[A], valores[B]) == (1, prod(P), 1776, 1681),
           "máximos comunes", g, gx, valores)
    # Una sola lista debe tener en cuenta todos los borrados.
    lista = set(riesgos) if cambio != "borrado" else {p for p in P if g % p == 0}
    exigir(lista == {37, 41, 71}, "borrado", lista)
    exigir((len(riesgos[37]), riesgos[41], riesgos[71]) == (5, [136], [73]),
           "testigos", riesgos)
    return g, valores[A], valores[B], tuple(sorted(lista))


def verticalidad(cambio):
    # La última variante prueba que el recíproco sobre las pendientes es falso.
    sistemas = (T, (T - {(4, 6)}) | {(1, 4)},
                (T - {(0, 1), (2, 3)}) | {A, (1, 7)})
    tabla = []
    for s in sistemas:
        mat = ecuaciones(s)
        mx = ecuaciones(s, True)
        racional = base(mat)
        exigir(len(racional) == 3, "rango sobre Q")
        pendientes = [tuple(Fraction(v[2*i+1], p) for v in racional)
                      for i, p in enumerate(P)]
        iguales = {(i, j) for i, j in combinations(range(N), 2)
                   if pendientes[i] == pendientes[j]}
        propias = set()
        for i, q in enumerate(P):
            vq = base(mat, q)
            exigir(len(vq) == 3, "rango constante", q)
            w = max(vq, key=lambda v: v[2*i+1])
            vertical = bool(w[2*i+1])
            if vertical:
                propias.add(i)
            exigir(len(base(mx, q)) == 4 - vertical, "cambio de coordenadas", q)
            contactos = [e[0] + e[1] - i for e in s if i in e]
            rectas = set()
            for j in contactos:
                bj = w[2*j+1] * pow(P[j], -1, q) % q
                y = (w[2*j] + (C[i] - C[j])*bj) % q
                t = X[i].index(sitio(i, j))
                if cambio == "vertical" and vertical:
                    t = 0
                exigir(y == (w[2*i] + w[2*i+1]*t) % q, "vertical", i, j)
                rectas.add(y)
            exigir(len(rectas) == (len(contactos) if vertical else 1),
                   "valores en contactos", i, q)
        exigir(not any(i in propias or j in propias for i, j in iguales),
               "implicación de pendientes")
        tabla.append((tuple(sorted(propias)), len(iguales)))
    esperado = [(tuple(range(N)), 0), ((6, 7), 15), (tuple(range(1, N)), 0)]
    exigir(tabla == esperado, "distinción", tabla)
    return tuple((len(a), b) for a, b in tabla)


def orden_p(filas, p):
    coef = exterior(filas)
    exigir(len(coef) == 1, "determinante nulo")
    d = abs(next(iter(coef.values())))
    k = 0
    while d % p == 0:
        k += 1
        d //= p
    return k


def valoraciones(cambio):
    p = 13
    # En el plano se usa la rejilla triangular trasladada a Y-X = 0 módulo p.
    pot = [(i, j) for i in range(4) for j in range(4-i)]
    plana = [[x**i * (x+p*y)**j for i, j in pot] for x, y in pot]
    ordenes = [orden_p(plana, p)]
    exigir(ordenes[0] == 10 >= sum(j // 4 for j in range(10)), "plano")

    # En grado cinco una cónica aporta once columnas. Cada par (i,j)
    # designa X^i Y^j Z^(5-i-j).
    def medir(pts, mon):
        return orden_p([[x**i * y**j * z**(5-i-j) for i, j in mon]
                        for x, y, z in pts], p)

    bajo = [(k//2, k % 2) for k in range(11)]
    alto = [(max(0, k-5), k-2*max(0, k-5)) for k in range(11)]
    pts = [(t*t, t, 1) for t in (p*(k//2) + k % 2 for k in range(11))]
    exigir(all((y-x) % p == 0 for x, y, z in pts), "secante")
    ordenes.append(medir(pts, bajo))
    pts = [(p*t*t, p*t, 1) for t in range(1, 12)]
    exigir(all(y*y == p*x*z and (y-x) % p == 0 for x, y, z in pts), "doble")
    ordenes += [medir(pts, bajo), medir(pts, alto)]
    pts = [(t*t, p, t) for t in range(1, 12)]
    mon = [(j, 0) for j in range(6)] + [(0, j) for j in range(1, 6)]
    exigir(all(x*y == p*z*z and y % p == 0 for x, y, z in pts), "componente")
    ordenes.append(medir(pts, mon))
    umbral = sum(j // 2 for j in range(11))
    admitidos = ordenes[1:] if cambio == "factor" else ordenes[1:-1]
    exigir(min(admitidos) >= umbral, "factor", admitidos)
    exigir(ordenes == [10, 25, 30, 40, 15] and 4*ordenes[-1] < 11**2 - 4*11,
           "niveles", ordenes)
    return tuple(ordenes)


def visitas(cambio):
    # Añadimos una concurrencia real en 515 para separar los dos recuentos.
    sitios = [set(fila) for fila in X]
    sitios[2] = set(range(515 % P[2], M+1, P[2]))
    pesos = [0, 0]
    directo = media = contraste = 0
    for r, p in enumerate(P):
        ajenas = [s for i, s in enumerate(sitios) if i != r]
        elegidos = [len(x & sitios[r]) for x in ajenas]
        exigir(max(elegidos) <= 1, "visitas únicas")
        grados = [sum(x in y for y in ajenas) for x in sitios[r]]
        directo += p*p * sum(a*b*c for a, b, c in permutations(grados, 3))
        residuos = [{x % p for x in y} for y in ajenas]
        for z in range(p):
            k = sum(z in rs for rs in residuos)
            media += p*k*(k-1)*(k-2)
        for i, j, k in permutations(range(N-1), 3):
            contraste += p*len(residuos[i] & residuos[j] & residuos[k])
            puntos = [sitios[r] & ajenas[h] for h in (i, j, k)]
            if all(puntos):
                pesos[0] += p*p
                if cambio == "repetición" or len(set.union(*puntos)) == 3:
                    pesos[1] += p*p
    exigir(directo == pesos[1] and pesos[1] < pesos[0], "repetición", directo, pesos)
    exigir(media == contraste and media != pesos[0], "media", media, pesos)
    return pesos[1], pesos[0], media


PRUEBAS = {"camino": caminos, "borrado": contenidos, "vertical": verticalidad,
           "factor": valoraciones, "repetición": visitas}


def principal():
    opciones = ArgumentParser()
    opciones.add_argument("--self-test", action="store_true")
    args = opciones.parse_args()
    exigir(all(p > 1 and all(p % j for j in range(2, isqrt(p)+1)) for p in P)
           and len(set(P)) == N and min(P)**2 > M
           and all(1 <= c <= p for c, p in zip(C, P))
           and max(map(len, X)) < min(P), "datos de las filas")
    valores = [ejecutar(None) for ejecutar in PRUEBAS.values()]
    if not args.self_test:
        print("CONTROL_OK", *valores)
        return 0
    for nombre, ejecutar in PRUEBAS.items():
        try:
            ejecutar(nombre)
        except Fallo as error:
            exigir(error.args[0] == nombre, "otra causa", nombre, error)
        else:
            raise RuntimeError(f"No se detectó la mutación {nombre}")
    print("VIOLATION:", ", ".join(PRUEBAS))
    return 10


if __name__ == "__main__":
    try:
        raise SystemExit(principal())
    except Fallo as fallo:
        print("VIOLATION:", *fallo.args)
        raise SystemExit(10) from fallo
