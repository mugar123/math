#!/usr/bin/env python3
"""B-264. Controles finitos independientes de los límites, con aritmética exacta."""

import sys
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, prod


def check(ok, *msg):
    if not ok:
        print("VIOLATION:", *msg)
        raise SystemExit(10)


N = 4096
A = (17, 19)
B = (23, 29)
C = (31, 37, 41, 43, 47, 53, 59)
MODULOS = tuple(p * q for p in A for q in B)


def fila(m, z):
    return range(z or m, N + 1, m)


def tramo(x):
    return (6 * (x - 1)) // N


def pares_y_recorte():
    # Un producto lleva seis focos. El de 37 recibe dos etiquetas.
    origen = (37, 1210, 1992, 2383, 2774, 3947, 37)
    g = Counter(origen)
    for r, y in zip(C, origen):
        # Otras incidencias de la MISMA clase, sin repetir la pareja (r,x).
        for t in (1, 2, 3, 4):
            x = y + (t * r if y + t * r <= N else -t * r)
            g[x] += 1
    d = Counter()
    for r, y in zip(C, origen):
        d.update(range((y - 1) % r + 1, N + 1, r))
    check(all(0 < g[x] <= d[x] for x in g), "etiqueta inválida")
    masa = sum(g.values())
    pares = 0
    por_diferencias = 0
    for x, y in combinations(g, 2):
        candidatos = [m for m in MODULOS if (x - y) % m == 0]
        check(len(candidatos) <= 1, "producto doble", x, y)
        if candidatos:
            pares += 1
            por_diferencias += 2 * g[x] * g[y] * candidatos[0]
    por_filas = 0
    ocupados = []
    seis = 0
    for m in MODULOS:
        for z in range(m):
            xs = [x for x in fila(m, z) if x in g]
            if not xs:
                continue
            total = sum(g[x] for x in xs)
            distintos = total**2 - sum(g[x]**2 for x in xs)
            diagonal = sum(g[x]**6 for x in xs)
            check(total**6 <= diagonal + 5 * total**4 * distintos, "sexto", m, z)
            partes = sorted(sum(g[x] for x in xs if tramo(x) == j) for j in range(6))
            check(partes[-2]**2 <= distintos, "segunda", m, z)
            seis += int(partes[0] > 0)
            por_filas += m * distintos
            ocupados.append((m, z, total))
    check(por_filas == por_diferencias and pares and seis, "coste de dos sitios")
    q = 24
    pendientes = [(m, z) for m, z, v in ocupados if q * v > masa]
    inicial = len(pendientes)
    lista = []
    while pendientes:
        hits = {x: sum((x - z) % m == 0 for m, z in pendientes) for x in g}
        x = max(hits, key=hits.get)
        check(q * hits[x] > len(pendientes), "promedio de cobertura", x)
        lista.append(x)
        pendientes = [(m, z) for m, z in pendientes if (x - z) % m]
    for m, z, v in ocupados:
        check(q * v <= masa or any((x - z) % m == 0 for x in lista), "se escapó", m, z)
    check(inicial and lista, "no hubo recorte")
    return len(g), pares, len(ocupados), seis, inicial, len(lista)


def anclajes():
    ys = (1, 37, 1210, 1992, 2383, 2774, 3947)
    casos = pruebas = ausentes = 0
    for y in (1, 37, 1024, 2383, 3900, N):
        for r, b in zip(C, ys):
            for js in (range(-11, 0), range(1, 12)):
                residuos = [((b-y)*pow(t, -1, r)) % r for t in js] if (b-y) % r else []
                a = len(residuos)
                check(len(set(residuos)) == a, "inversos repetidos", y, r)
                var = sum((r*residuos.count(i) - a)**2 for i in range(r))
                check(var == r*a*(r-a), "energía modular", y, r)
                ausentes += int(a == 0)
                casos += 1
                for m in MODULOS:
                    directos = [t for t in js if (y + t*m - b) % r == 0]
                    check(len(directos) == residuos.count(m % r), "ancla", y, r, m)
                    pruebas += 1
    check(0 < ausentes < casos, "falta un centro alineado")
    return casos, pruebas, ausentes


def raices():
    # Las cuadráticas cuentan también los residuos con raíces distintas en p y q.
    formulas = [lambda x, y=y: x - y for y in (37, 1210, 2774, 3947)]
    formulas += [lambda x, d=d: x*x - d for d in (-1, 2, 3, 5, 6, 7, 13, 17)]
    controles = maximo = 0
    for p, q in product(A, B):
        m = p * q
        conjuntos = []
        for i, f in enumerate(formulas):
            rp = [x for x in range(p) if f(x) % p == 0]
            rq = [x for x in range(q) if f(x) % q == 0]
            reconstruidos = {a + p * (((b - a) * pow(p, -1, q)) % q)
                              for a, b in product(rp, rq)}
            reales = {x for x in range(m) if f(x) % m == 0}
            grado = 1 if i < 4 else 2
            check(reales == reconstruidos and len(reales) <= grado**2, "raíces", p, q, i)
            maximo = max(maximo, len(reales))
            conjuntos.append(reales)
        for indices in combinations(range(len(formulas)), 3):
            mascara = set.union(*(conjuntos[i] for i in indices))
            check(len(mascara) <= sum(1 if i < 4 else 4 for i in indices), "lista", m)
            controles += 1
    check(maximo == 4, "falta el caso de cuatro raíces")
    return controles, maximo


def opcion(y, r, xs):
    sucesos = [tramo(x) for x in xs if x != y and (x-y) % r == 0]
    check(len(sucesos) <= 1, "una etiqueta visitó dos puntos", y, r)
    return sucesos[0] if sucesos else -1


def momentos_centro():
    xs = fila(MODULOS[0], 37)
    # Perfil con todas las etiquetas por y y retirada exclusiva de su foco.
    datos = []
    for y in range(1, N + 1):
        vector = tuple(int(opcion(y, r, xs) != -1) for r in C)
        directo = sum(sum((x-y) % r == 0 for r in C) for x in xs if x != y)
        check(sum(vector) == directo <= 2 * len(xs), "resto de centro", y)
        datos.append(vector)
    primero = segundo = 0
    for i, r in enumerate(C):
        simple = sum((x-1)//r + (N-x)//r for x in xs)
        check(simple == sum(d[i] for d in datos), "media", r)
        primero += simple
        segundo += simple
        for j, s in enumerate(C[:i]):
            doble = 0
            for x, xp in product(xs, repeat=2):
                a = x + r * (((xp-x)*pow(r, -1, s)) % s)
                a = (a-1) % (r*s) + 1
                doble += (N-a)//(r*s) + 1
                doble -= sum((y-a) % (r*s) == 0 for y in {x, xp})
            check(doble == sum(d[i]*d[j] for d in datos), "doble", r, s)
            segundo += 2 * doble
    check(segundo == sum(sum(d)**2 for d in datos), "segundo del centro")
    check(primero**2 < N*segundo, "varianza degenerada")
    return len(datos), primero, segundo


def ley_inclinada(mutado):
    ys = (3694, 3597, 2125)
    xs = fila(MODULOS[0], 37)
    m = len(ys)
    opciones = [tuple(opcion(y, r, xs) for y in ys) for r in C]
    ocupacion = [sum(a >= 0 for a in v) for v in opciones]
    nt = m**len(C)
    total = cuadrado = exitos = alterados = 0
    sumas = [0]*6
    sexto = 0
    # Inclinación de cada etiqueta por 1 + (acierto - probabilidad de acierto).
    # El peso entero del producto se ha multiplicado por nt.
    for js in product(range(m), repeat=len(C)):
        tramos = tuple(v[j] for j, v in zip(js, opciones))
        peso = prod(m*(1 + int(t >= 0)) - h for t, h in zip(tramos, ocupacion))
        check(peso >= 0, "peso negativo")
        total += peso
        cuadrado += peso**2
        k = len(C) - tramos.count(-1)
        sexto += (m*k - sum(ocupacion))**6
        for j in range(6):
            sumas[j] += peso * tramos.count(j)
        if all(j in tramos for j in range(6)):
            exitos += 1
            alterados += peso
    check(total == nt**2, "masa inclinada")
    normal = prod(1 + F(h*(m-h), m*m) for h in ocupacion)
    check(F(cuadrado, nt**3) == normal, "norma del peso")
    check(exitos > 0 and F(alterados, total)**2 <= F(exitos, nt)*normal, "Cauchy")
    # Segundo cálculo por convolución de momentos centrados independientes.
    momentos = [F(1)] + [F(0)]*6
    for h in ocupacion:
        nuevos = [F((m-h)*(-h)**k + h*(m-h)**k, m) for k in range(7)]
        momentos = [sum(comb(k, j)*momentos[j]*nuevos[k-j] for j in range(k+1))
                    for k in range(7)]
    check(F(sexto, nt) == momentos[6], "sexto centrado")
    for j in range(6):
        pred = F(0)
        for v, h in zip(opciones, ocupacion):
            p = F(v.count(j), m)
            # La mutación ignora la covarianza negativa con los otros tramos.
            pred += p * (2 - (p if mutado else F(h, m)))
        real = F(sumas[j], total)
        check(pred == real, "media inclinada, tramo", j+1, "predicha", pred, "real", real)
    return nt, exitos, F(alterados, total), momentos[6]


def exponentes():
    controles = 0
    for izq in (3679, 3680, 3720):
        bandas = [(izq + j*7, izq+(j+1)*7) for j in range(3)]
        for a1, a2, a3 in permutations(bandas):
            a = F(a1[0] + a2[0], 20000)
            b = F(a1[1] + a2[1], 10000)
            c = F(a3[1], 10000)
            h, k, l = b + c - 1, 1 - b, min(1 - b, 1 - 2*c)
            beta = F(6, 5)*h
            gamma = 1 + 2*a/3 - 5*b/6
            check(h < beta < a and 3*beta < 2*a, "centros", a, b, c)
            check(6*h - 5*beta == 6*gamma + 5*b - 4*a - 6 == 0, "potencias", a, b)
            check(5*k < 2*b < 6*k and b < l+5*h, "momentos", a, b, c)
            check(3 - 5*b/2 - 3*c > 0 and 4*beta < 1, "picos", b, c)
            controles += 1
    return controles


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("uso: verificar.py [--self-test]")
    medidas = pares_y_recorte(), anclajes(), raices(), momentos_centro(), exponentes()
    ley = ley_inclinada(bool(sys.argv[1:]))
    print("CONTROL_OK B-264", *medidas, *ley)


if __name__ == "__main__":
    main()
