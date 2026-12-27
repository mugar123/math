#!/usr/bin/env python3
"""B-337. Contrastes enteros de interpolación, menores, borrados y ternas."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd, isqrt, prod


class Desacuerdo(ArithmeticError):
    """Una identidad o una comprobación de frontera ha fallado."""


def exigir(condicion, causa, *valores):
    if not condicion:
        raise Desacuerdo(causa, *valores)


def determinante(tabla):
    """Eliminación de Bareiss, con control de las divisiones exactas."""
    n = len(tabla)
    a = [list(fila) for fila in tabla]
    exigir(all(len(fila) == n for fila in a), "matriz cuadrada")
    signo = anterior = 1
    for i in range(n - 1):
        pivote = next((k for k in range(i, n) if a[k][i]), None)
        if pivote is None:
            return 0
        if pivote != i:
            a[i], a[pivote] = a[pivote], a[i]
            signo *= -1
        for k in range(i + 1, n):
            for j in range(i + 1, n):
                valor = a[k][j] * a[i][i] - a[k][i] * a[i][j]
                a[k][j], resto = divmod(valor, anterior)
                exigir(not resto, "Bareiss", i, k, j)
        anterior = a[i][i]
    return signo * a[-1][-1]


def rango(tabla, q=0):
    """Reducción racional si q=0, y sobre F_q en otro caso."""
    a = [[x % q if q else F(x) for x in fila] for fila in tabla]
    h = 0
    for j in range(len(a[0])):
        k = next((i for i in range(h, len(a)) if a[i][j]), None)
        if k is None:
            continue
        a[h], a[k] = a[k], a[h]
        u = a[h][j]
        inverso = pow(u, -1, q) if q else 1 / u
        for i in range(h + 1, len(a)):
            t = a[i][j] * inverso
            if t:
                a[i] = [(x - t * y) % q if q else x - t * y
                        for x, y in zip(a[i], a[h])]
        h += 1
    return h


M = 288
PRIMOS = (17, 19, 23, 29, 31, 37, 41, 43, 47)
ORIGENES = (17, 19, 23, 5, 6, 22, 23, 23, 21)
FILAS = tuple(range(c, M + 1, p) for p, c in zip(PRIMOS, ORIGENES))


def contactos():
    exigir(all(p > 1 and all(p % t for t in range(2, isqrt(p) + 1))
               for p in PRIMOS), "primos")
    exigir(min(PRIMOS) > max(map(len, FILAS)), "índices")
    cruces = {}
    for i, j in combinations(range(len(FILAS)), 2):
        ambos = set(FILAS[i]) & set(FILAS[j])
        exigir(len(ambos) <= 1, "pareja", i, j)
        if i < 3 <= j:
            exigir(len(ambos) == 1, "visita", i, j)
            cruces[i, j] = ambos.pop()
    exigir(all(len({cruces[i, j] for i in range(3)}) == 3
               for j in range(3, len(FILAS))), "tres sitios")
    return cruces


def ecuaciones(visitas, cambiar="", omitir=None):
    lista = (0, 1, 2) + visitas
    matriz = []
    for (i, j), x in contactos().items():
        if j not in visitas or x == omitir:
            continue
        fila = [0] * (2 * len(lista))
        for indice, signo in ((i, 1), (j, -1)):
            t = FILAS[indice].index(x)
            h = lista.index(indice)
            fila[2*h:2*h + 2] = [signo, signo * (x if cambiar == "índice" else t)]
        matriz.append(fila)
    return matriz


def frontera(cambiar):
    a, b = F(584, 1000), F(590, 1000)
    c, d = F(368, 1000), F(3685, 10000)
    e_inf = sum(F(1, factorial(i)) for i in range(9))
    exigir(1 / e_inf < c < d < a / (1 + a), "anclajes")
    # La desigualdad estricta de crecimiento termina tras dos iteraciones.
    for extremo in (b, F(59999, 100000)):
        margen = 3 - 5 * extremo
        e1 = 1 - extremo
        e2 = (e1 + e1) * F(2, 3)
        e3 = (e2 + e1) * F(2, 3)
        exigir(margen > 0 and e3 > extremo, "crecimiento", margen, e3)
        for k in (2, 3):
            ahorro = k * (1 - extremo) + (k - 1) * (1 - extremo) - (k - 1)
            exigir(ahorro == k - (2*k - 1) * extremo and ahorro > 0,
                   "pesos de Fourier", k, ahorro)
    filas = []
    for j, i in product((0, 1), repeat=2):
        x, y, z = (1 + i, 4 + j, 7 + j)
        filas.append((10 * (z-x), (z-x)*y, -10 * (y-x), -(y-x)*z))
    if cambiar == "cajas":
        filas[-1] = filas[-2]
    delta = F(abs(determinante(filas)), 100**4)
    exigir(delta == F(9, 10**6) and delta > F(288, 10**9), "cajas", delta)
    return str(delta)


def menores(cambiar):
    visitas = (3, 4, 5, 6)
    d = ecuaciones(visitas, cambiar)
    n = len(d[0])
    valores = []
    for i, j in combinations(range(n), 2):
        valores.append(determinante([[x for k, x in enumerate(f) if k not in (i, j)]
                                    for f in d]))
    contenido = gcd(*valores)
    cofactores = [(-1)**(j - 1) * valores[j - 1] for j in range(1, n)]
    primitivo = [x for i in range(n // 2)
                 for x in (ORIGENES[i] - ORIGENES[0], PRIMOS[i])][1:]
    exigir(contenido > 0 and gcd(*primitivo) == 1, "primitividad", contenido)
    for x, y in zip(cofactores, primitivo):
        exigir(x * primitivo[0] == y * cofactores[0] and abs(x) == contenido * abs(y),
               "índice", x, y, contenido)
    perdidas = tuple(q for q in PRIMOS if rango(d, q) < len(d))
    exigir(perdidas == tuple(q for q in PRIMOS if contenido % q == 0),
           "factores de los menores", perdidas)
    exigir(perdidas == (31,), "ejemplo en característica propia", perdidas)
    dx = ecuaciones(visitas, "índice")
    exigir(abs(determinante([f[2:] for f in dx])) == contenido * prod(PRIMOS[:7]),
           "contenido en abscisa")
    return contenido, perdidas


def proyeccion(d, par):
    columnas = [j for j in range(len(d[0])) if j // 2 not in par]
    return 4 - rango(d) + rango([[fila[j] for j in columnas] for fila in d])


def enlaces(cambiar):
    # Cada uno de los dos sistemas determina tres dimensiones en el par 0,1.
    izquierda = ecuaciones((3, 4, 5))
    derecha = ecuaciones((3, 4, 6))
    union = ecuaciones((3, 4, 5, 6))
    if cambiar == "enlace":
        union = ecuaciones((3, 4, 5))
    dimensiones = tuple(proyeccion(d, (0, 1)) for d in (izquierda, derecha, union))
    exigir(dimensiones == (3, 3, 2), "enlace", dimensiones)
    # Dos anclas, dos contactos por visitante, dos visitantes para la tercera ancla.
    visitas = (3, 4, 5, 6, 7, 8)
    d = ecuaciones(visitas)
    cruces = contactos()
    probados = 0
    for x in [None] + sorted(set(cruces.values())):
        sub = ecuaciones(visitas, omitir=x)
        if len(sub) < 16:
            continue
        for q in (0,) + PRIMOS:
            r = rango(sub, q)
            exigir(r <= 16, "núcleo afín", x, q, r)
            if r == 16:
                probados += 1
        grupos = (set(), set(), set())
        for (i, j), y in cruces.items():
            if y != x:
                grupos[i].add(j)
        semillas = grupos[0] & grupos[1]
        if len(semillas & grupos[2]) >= 2 and all(sum(k in grupo for grupo in grupos) >= 2
                                                  for k in visitas):
            extra = [[int(j == k) for j in range(18)] for k in range(4)]
            for q in PRIMOS:
                exigir(rango(sub + extra, q) == 18, "propagación en índices", x, q)
    exigir(probados > 10 and rango(d) == 16 and all(rango(d, q) == 16 for q in PRIMOS),
           "refuerzo", probados)
    return dimensiones, probados


def flechas(cambiar):
    # Tres clases de paralelas. El sitio común no determina una recta por sí solo.
    p = 5
    grupos = {(x, y): (x, p + y, 2*p + (x + y) % p)
              for x, y in product(range(p), repeat=2)}
    n = 3*p
    pruebas = diferencia = 0
    for omitido in [None] + list(grupos):
        enviados = defaultdict(dict)
        recibidos = defaultdict(Counter)
        for x, grupo in grupos.items():
            if x == omitido:
                continue
            for i, j in product(grupo, repeat=2):
                if i != j:
                    exigir(j not in enviados[i], "repetición", i, j)
                    enviados[i][j] = x
                    recibidos[j][x] += 1
        exigir(max(max(c.values()) for c in recibidos.values()) <= 2, "ciclo")
        for i, j in combinations(range(n), 2):
            destinos = enviados[i].keys() & enviados[j].keys()
            buenos = [k for k in destinos if enviados[i][k] != enviados[j][k]]
            diferencia += len(destinos) - len(buenos)
            calculados = destinos if cambiar == "sitio" else buenos
            activos = {i, j}
            for paso in range(4):
                nuevos = set()
                for k in range(n):
                    xs = {x for x, g in grupos.items() if x != omitido and k in g
                          and (set(g) - {k}) & activos}
                    if len(xs) >= 2:
                        nuevos.add(k)
                if paso == 0:
                    exigir(nuevos - activos == set(calculados), "sitio", omitido, i, j)
                activos.update(nuevos)
            exigir(len(activos) == n, "cierre", omitido, i, j)
            pruebas += 1
    exigir(diferencia > 0, "caso de centro común")
    return pruebas, diferencia


def pesos(cambiar):
    # Media exacta sobre todas las clases, y acoplamiento por trozos de intervalos.
    fichas = []
    for a in range(3, 9):
        q = PRIMOS[a]
        candidatos = [{x % q: x for x in FILAS[i]} for i in range(3)]
        for k in (2, 3):
            comunes = set.intersection(*(set(c) for c in candidatos[:k]))
            cuentas = []
            for z in range(1, q + 1):
                sitios = set(range(z, M + 1, q))
                if all(sitios.intersection(FILAS[i]) for i in range(k)):
                    cuentas.append(F(1, len(sitios)**(k - 1)))
            referencia = sum((F(1, len(range(1 + (z-1) % q, M + 1, q))**(k - 1))
                              for z in comunes), F(0))
            exigir(sum(cuentas, F(0)) == referencia, "longitud efectiva", q, k)
        fichas.append((a, F(1, len(FILAS[a])**2)))
    piezas = ([fichas[0], fichas[1]], [fichas[2]], [fichas[3]], [fichas[4], fichas[5]])
    cortes = {F(0)}
    lados = []
    for grupo in piezas:
        borde = F(0)
        tramos = []
        for i, peso in grupo:
            tramos.append((borde, borde+peso, i))
            borde += peso
            cortes.add(borde)
        lados.append(tramos)
    limite = min(tramos[-1][1] for tramos in lados)
    cortes = sorted(t for t in cortes if t <= limite)
    gastado = Counter()
    for u, v in zip(cortes, cortes[1:]):
        for tramos in lados:
            i = next(i for a, b, i in tramos if a <= u and v <= b)
            gastado[i] += (v - u if cambiar != "peso" else v)
    for i, peso in fichas:
        exigir(gastado[i] <= peso, "peso", i, gastado[i], peso)
    exigir(sum(gastado.values()) == 4*limite and len(cortes) >= 3, "masa acoplada")
    return str(limite), len(cortes)-1


def verticales(cambiar):
    # Se calcula la existencia de una pendiente no nula añadiendo la fila v_i.
    cantidades = []
    for n in range(6, 10):
        visitas = tuple(range(3, n))
        d = ecuaciones(visitas)
        dx = ecuaciones(visitas, "índice")
        propias = 0
        for i, q in enumerate(PRIMOS[:n]):
            coordenada = [int(j == 2*i + 1) for j in range(2*n)]
            vertical = rango(d+[coordenada], q) - rango(d, q)
            if cambiar == "verticalidad" and i == 0:
                vertical = 0
            exigir(rango(dx, q) == rango(d, q) + vertical - 1,
                   "verticalidad", q, n)
            exigir(rango(dx, q) == 2*n - 3, "rango de abscisa", q)
            propias += vertical
        cantidades.append(propias)
        if n == 6:
            # La solución adicional siempre distingue las pendientes.
            for i, j in combinations(range(n), 2):
                igualdad = [0] * (2*n)
                igualdad[2*i+1], igualdad[2*j+1] = PRIMOS[j], -PRIMOS[i]
                exigir(rango(d+[igualdad]) == 10, "pendientes propias", i, j)
    exigir(cantidades == [6, 1, 0, 0], "casos propios", cantidades)
    return tuple(cantidades)


def factorizacion(cambiar):
    # Las tres visitas del ejemplo de dimensión tres determinan una relación.
    sitios = contactos()
    visitas = [tuple(sitios[i, j] for i in range(3)) for j in range(3, 6)]
    r = [(z-x, (z-x)*y, x-y, (x-y)*z) for x, y, z in visitas]
    a, b, c, d = [(-1)**j * determinante([fila[:j] + fila[j+1:] for fila in r])
                  for j in range(4)]
    exigir(b*d*(b-d) != 0, "tres pendientes")
    for x, y, z in visitas:
        exigir((z-x)*(a+b*y) == (y-x)*(c+d*z), "relación del visitante", x, y, z)
    familias = [(a, b, c, d), (-4, 2, 1, 3), (0, 2, -3, 1)]
    ceros = pruebas = 0
    for a, b, c, d in familias:
        for x, y, z in visitas + list(product(range(5), repeat=3)):
            s, t, u = b-d, -b*x-c, a+d*x
            if cambiar == "factor":
                t = -b*x+c
            f = (z-x)*(a+b*y) - (y-x)*(c+d*z)
            objetivo = -(a+b*x)*(c+d*x)
            exigir((s*y+u)*(s*z+t) - s*f == objetivo, "factor", x, y, z)
            ceros += objetivo == 0
            pruebas += 1
    exigir(ceros > 0, "degeneración")
    return pruebas, ceros


CONTROLES = {"cajas": frontera, "índice": menores, "enlace": enlaces,
             "sitio": flechas, "peso": pesos, "verticalidad": verticales,
             "factor": factorizacion}


def principal():
    lector = ArgumentParser()
    lector.add_argument("--self-test", action="store_true")
    opciones = lector.parse_args()
    base = [fn("") for fn in CONTROLES.values()]
    if not opciones.self_test:
        print("CONTROL_OK", *base)
        return 0
    rechazadas = []
    for causa, fn in CONTROLES.items():
        try:
            fn(causa)
        except Desacuerdo as error:
            exigir(error.args[0] == causa, "rechazo ajeno", causa, error.args)
            rechazadas.append(causa)
        else:
            raise RuntimeError(f"No se detectó el cambio en {causa}")
    print("VIOLATION:", ", ".join(rechazadas))
    return 10


if __name__ == "__main__":
    try:
        raise SystemExit(principal())
    except Desacuerdo as error:
        print("VIOLATION:", *error.args)
        raise SystemExit(10) from error
