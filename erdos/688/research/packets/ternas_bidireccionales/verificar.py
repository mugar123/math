#!/usr/bin/env python3
"""B-344. Cálculos locales por enteros y racionales. Solo biblioteca estándar."""

import sys
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, isqrt, prod


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def primo(q):
    return q >= 2 and all(q % k for k in range(2, isqrt(q) + 1))


def constantes():
    a, b = F(583, 1000), F(590, 1000)
    u, v = F(3679, 10000), F(3682, 10000)
    e0 = sum(F(1, factorial(i)) for i in range(10))
    exigir(1 / e0 < u < v < a / (1 + a), "cobro por índices")
    exigir(2 * a > 1 and 2 * b - 1 == F(18, 100), "consultas lineales")
    exigir(b - (1 - b) / 2 == F(385, 1000), "consultas cuadráticas")
    smax = (b - a) / a
    exigir(F(1, 4) + 2 * smax < 1 and F(1, 2) - smax / 2 > F(1, 3),
           "umbral B-340")
    exigir((600 - 160) ** 2 * 2 > 600 ** 2, "suma geométrica de pesos")
    exigir(48 < 7 ** 2 and 1 + 6 + 2 * 7 < 100, "presupuesto de (11)")
    x = smax
    smin = x - x ** 2 / 2
    smax = smin + x ** 3 / 3
    exigir(F('0.0119') < smin < smax < F('0.012'), "masa de la franja")
    exigir(F('0.012') * F('0.00001') < F('0.000347') ** 2, "elección de lados")
    exigir(log_intervalo(2)[1] < F('0.7'), "pérdida logarítmica")
    presupuesto = 4 * F('0.012001') * (
        F('0.000000024') + F('1.2') * F('0.000348') + F('0.000001'))
    exigir(presupuesto < (F('0.0049') - F('0.000349')) ** 2, "error en (30)")
    exigir(F('0.00001') + 2 * F('0.0049') < F('0.01') and
           F('0.0119') - 2 * F('0.0049') - F('0.0012') - F('0.000001') > F('0.0008'),
           "umbral y masa prevista")
    exigir(b + F('0.409') < 1 and 2 * b - 1 < F('0.19') <= a - F('0.393'),
           "grupos de ofertas")
    exigir(b * (1 - u) < F(3, 8) and F('0.24') < F('0.393') * (1 - v) and
           F('0.258') < F('0.409') * (1 - v) and 3 * v > 1, "transferencia de (34)")
    exigir(12 * (2 * a - 1) > 1 + b and b - F(429, 1000) + 1 - a < F(580, 1000),
           "permutaciones y coincidencias")
    return str(a * (1 - v) - v), str(e0 * u - 1)


def fila(m, q, c):
    return range(c, m + 1, q)


def longitud(m, q):
    return (m + q - 1) // q


def opciones(m, etiquetas):
    exigir(all(primo(q) and 1 < q <= m for q in etiquetas), "primos", etiquetas)
    exigir(all(p * q > m for p, q in combinations(etiquetas, 2)), "dos encuentros")
    return {(q, i, c): fila(m, q, c)
            for q in etiquetas for i in range(2) for c in range(1, q + 1)}


def grados(m, w):
    d = Counter()
    for (q, i, c), peso in w.items():
        for x in fila(m, q, c):
            d[i, x] += peso
    return d


def puntos(m):
    return product((0, 1), range(1, m + 1))


def distancia(m, d, b):
    return sum(abs(d[k] - b[k]) for k in puntos(m))


def delta(m, d):
    return sum(abs(d[0, x] - d[1, x]) for x in range(1, m + 1))


def terna_doble(m, p, q, r, s):
    eleccion = ((p, 0, 1), (q, 1, 1 + p - q), (r, 0, 1 + p - q), (s, 1, 1))
    exigir(p + r == q + s and len(set((p, q, r, s))) == 4, "ciclo")
    exigir(all(primo(t) and 1 <= c <= t for t, _, c in eleccion), "clases")
    etiquetas = {t: (i, c) for t, i, c in eleccion}
    exigir(all(a * b > m for a, b in combinations(etiquetas, 2)), "producto")
    usadas = []
    ternas = []
    for lado in range(2):
        visita = set()
        for t, i, c in eleccion:
            if i != lado:
                continue
            extremos = []
            for x in (c, c + t):
                vecinas = [a for a, j, b in eleccion if j != i and x in fila(m, a, b)]
                exigir(x in fila(m, t, c) and len(vecinas) == 1, "compañero", t, x)
                a = vecinas[0]
                extremos.append(a)
                for inciso in ((a, x), (t, x)):
                    exigir(inciso not in visita, "incidencia repetida", inciso)
                    visita.add(inciso)
            izq, der = extremos
            exigir(izq != der, "etiqueta repetida", t)
            # Recuperación de la clase central sin sus posiciones.
            candidatos = [x for x in fila(m, izq, etiquetas[izq][1])
                          if x + t in fila(m, der, etiquetas[der][1])]
            exigir(candidatos == [c], "dirección de la terna", t, candidatos)
            ternas.append((izq, t, der))
        usadas.append(visita)
    exigir(usadas[0] == usadas[1] and len(usadas[0]) == 8,
           "mismo emparejamiento para ambas direcciones")
    return eleccion, ternas


def ciclos():
    m = 2 ** 18
    origen, lista = terna_doble(m, 1451, 1447, 1483, 1487)
    exigir(all(m ** 583 < q ** 1000 <= m ** 590 for q, _, _ in origen),
           "extremos de la franja")
    d = grados(m, dict.fromkeys(origen, 1))
    exigir(delta(m, d) == sum(d.values()) - 8, "déficit con cuatro etiquetas",
           delta(m, d))
    a, _ = terna_doble(20, 13, 11, 17, 19)
    d0 = grados(20, dict.fromkeys(a, 1))
    d1 = grados(20, {(q, 1 - i, c): 1 for q, i, c in a})
    exigir(delta(20, d0) == 0 and d0 == d1 and sum(d0.values()) == 8,
           "ambigüedad de los lados")
    return a, (len(lista), delta(m, d))


def media(valores):
    return sum(valores, F(0)) / len(valores)


def log_intervalo(t):
    # Serie de 2 atanh(r) para t >= 1. Se usa solo con argumentos pequeños.
    t = F(t)
    exigir(t >= 1, "logaritmo", t)
    r = (t - 1) / (t + 1)
    bajo = sum(2 * r ** i / i for i in range(1, 42, 2))
    alto = bajo + 2 * r ** 43 / (43 * (1 - r * r))
    escala = 10 ** 12
    return F(int(escala * bajo), escala), F(1 + int(escala * alto), escala)


def pruebas_potencial(m, real, eta):
    opciones_q = {q: (i, c) for q, i, c in real}
    r = len(real)
    tabla = opciones(m, opciones_q)
    w = {j: F(1, 2 * j[0]) for j in tabla}
    b = grados(m, w)
    d = grados(m, dict.fromkeys(real, 1))
    l = {q: longitud(m, q) for q in opciones_q}
    h = sum(l.values())
    cota = r / (eta * min(l.values()))
    lotes = list(product(opciones_q, repeat=2))
    normas = {q: [F(1)] * len(lotes) for q in opciones_q}
    ganancias = F(0)
    var_no_nula = 0
    for j, sitios in tabla.items():
        q, i, c = j
        y = {}
        for p, (lado, clase) in opciones_q.items():
            comun = set(sitios).intersection(fila(m, p, clase))
            y[p] = F(0) if p == q or lado == i else (
                F(r, l[q]) * sum(1 / (eta + b[i, x]) for x in comun))
            exigir(0 <= y[p] <= cota, "rango de la muestra", j, p)
        z = sum((d[1 - i, x] - int((q, 1 - i, c) in real)) / (eta + b[i, x])
                for x in sitios) / l[q]
        medias = [(y[p] + y[t]) / 2 for p, t in lotes]
        exigir(media(medias) == z, "media sin el primo propio", j)
        varianza = media([(a - z) ** 2 for a in medias])
        exigir(varianza <= cota * z / 2, "varianza de la tanda", j)
        var_no_nula += int(varianza > 0)
        for t, a in enumerate(medias):
            normas[q][t] += w[j] * a
        if j in real:
            prom = media([log_intervalo(1 + a)[0] for a in medias])
            exigir(prom >= log_intervalo(1 + z)[1] - cota / 2, "logaritmo medio", j)
            ganancias += l[q] * prom
    coste = sum(l[q] * media([log_intervalo(x)[1] for x in normas[q]])
                for q in opciones_q)
    log2inf, log2sup = log_intervalo(2)
    exigir(coste <= h * log2inf, "normalización", coste)
    v = sum(abs(min(d[0, x], d[1, x]) - eta - b[i, x]) for i, x in puntos(m))
    base = h * log2sup - (log2inf + F(1, 2)) * (r + delta(m, d)) - eta * m
    exigir(ganancias + h * cota / 2 >= base + v ** 2 / (4 * (h + eta * m)),
           "potencial de la clase verdadera")
    exigir(var_no_nula > 0, "ninguna tanda aleatoria")
    return len(tabla), len(lotes), var_no_nula


def actualizar(m, real, vueltas):
    # Cada tanda contiene una vez cada primo. Es un resultado posible del sorteo.
    r = len(real)
    eta = F(1, 10)
    tabla = opciones(m, [q for q, _, _ in real])
    w = {j: F(1, 2 * j[0]) for j in tabla}
    d = grados(m, dict.fromkeys(real, 1))
    b = grados(m, w)
    antes = distancia(m, b, d)
    suma = Counter()
    n0 = 4 * m ** 3 * (2 * (1 + 10 * r)) ** vueltas
    for _ in range(vueltas):
        for k in puntos(m):
            suma[k] += b[k] / vueltas
        numeros = {}
        for j, sitios in tabla.items():
            q, i, c = j
            z = sum((d[1 - i, x] - int((q, 1 - i, c) in real)) / (eta + b[i, x])
                    for x in sitios) / longitud(m, q)
            numeros[j] = w[j] * (1 + z)
        for p, _, _ in real:
            js = [j for j in tabla if j[0] == p]
            normalizador = sum(numeros[j] for j in js)
            exactos = [numeros[j] / normalizador for j in js]
            enteros = [int(x * n0) for x in exactos]
            resto = n0 - sum(enteros)
            exigir(0 <= resto < len(js), "restos de la normalización", p)
            for t, j in enumerate(js):
                w[j] = F(enteros[t] + int(t < resto), n0)
                exigir(w[j] > 0 and abs(exactos[t] - w[j]) <= F(1, n0),
                       "redondeo positivo", j)
            exigir(sum(w[j] for j in js) == 1, "normalización por primo", p)
        b = grados(m, w)
    despues = distancia(m, suma, d)
    exigir(despues < antes, "descenso de la media", antes, despues)
    mascara = {x for x in range(1, m + 1) if suma[0, x] + suma[1, x] >= F(1, 2)}
    union = set()
    for p, _, _ in real:
        c = min(range(1, p + 1),
                key=lambda a: len(set(fila(m, p, a)).difference(mascara)))
        union.update(fila(m, p, c))
    u = {x for i, x in d if d[i, x]}
    exigir(len(union) <= len(u) + 2 * despues, "reconstrucción por umbral")
    return suma, (int(1000 * antes), int(1000 * despues), len(mascara), len(union))


def consulta(m, q, c, selec, g, theta):
    # La misma muestra sirve para probar dos filas y para los dos momentos.
    v1 = v2 = F(0)
    for x in fila(m, q, c):
        j = sum(x in fila(m, p, a) for p, _, a in selec if p != q)
        v1 += g[x] * j / theta
        v2 += g[x] * (j / theta + j * (j - 1) / theta ** 2)
    return v1 / longitud(m, q), v2 / longitud(m, q)


def momentos(m, real):
    theta = F(2, 5)
    v = (1 - theta) / theta
    g = {x: F(1 + x % 4, 4) for x in range(1, m + 1)}
    total = 0
    diagonales = 0
    for q, _, _ in real:
        l = longitud(m, q)
        otras = [j for j in real if j[0] != q]
        for c in sorted({1, q, 2}):
            valor = [F(0), F(0)]
            var = [F(0), F(0)]
            for x in fila(m, q, c):
                d = sum(x in fila(m, p, a) for p, _, a in otras)
                valor[0] += g[x] * d / l
                valor[1] += g[x] * d * d / l
                var[0] += (g[x] / l) ** 2 * d * v
                var[1] += (g[x] / l) ** 2 * (
                    d * (2 * d - 1) ** 2 * v + 2 * d * (d - 1) * v ** 2)
                diagonales += int(d >= 2)
            ley = []
            for t in range(len(otras) + 1):
                peso = theta ** t * (1 - theta) ** (len(otras) - t)
                for sub in combinations(otras, t):
                    ley.append((peso, consulta(m, q, c, sub, g, theta)))
                    total += 1
            for i in range(2):
                exigir(sum(p * w[i] for p, w in ley) == valor[i], "insesgadez", q, c, i)
                exigir(sum(p * (w[i] - valor[i]) ** 2 for p, w in ley) == var[i],
                       "varianza por sitios", q, c, i)
            exigir(var[0] * l <= v * (1 + valor[0]) ** 2, "cota lineal")
            resto = var[1] / (1 + valor[1]) ** 2 - 2 * v * v / l
            exigir(resto <= 0 or l * resto ** 2 <= 16 * v * v, "cota cuadrática")
    exigir(diagonales > 0, "caso sin coincidencias")
    return total, diagonales


def atenuar(m, real, k):
    r = len(real)
    l = {q: longitud(m, q) for q, _, _ in real}
    h = sum(l.values())
    g = {x: F(1) for x in range(1, m + 1)}
    d = Counter(x for p, _, c in real for x in fila(m, p, c))
    candidatos = [(p, c) for p in l for c in range(1, p + 1)]

    def cuadratica(j, peso):
        return consulta(m, *j, real, peso, F(1))[1]

    def z(peso):
        return sum(peso[x] * d[x] ** 2 for x in peso)

    t = k ** 2
    pasos = 0
    while t < r * r:
        t *= 2
    while t >= k * k:
        exigir(z(g) ** 2 <= 25 * t * h ** 2, "momento de entrada")
        lista = [j for j in candidatos if cuadratica(j, g) >= t]
        while lista:
            masa = sum(l[p] for p, _ in lista)
            conteo = Counter(x for p, c in lista for x in fila(m, p, c))
            exigir(max(conteo.values()) <= r, "un resto por primo")
            for num in range(4 * r + 1):
                lam = F(num, 4 * r)
                nuevo = {x: g[x] * (1 - lam) ** conteo[x] for x in g}
                consulta_actual = {j: cuadratica(j, nuevo) for j in lista}
                queda = sum(l[j[0]] for j in lista if 4 * consulta_actual[j] >= t)
                if 2 * queda <= masa:
                    break
            exigir(2 <= num <= 4 * r and 2 * queda <= masa, "elección del paso")
            exigir(sum(g.values()) - sum(nuevo.values()) <= lam * masa, "peso")
            exigir(32 * (z(g) - z(nuevo)) >= lam * masa * t, "descenso del potencial")
            lista = [j for j in lista if consulta_actual[j] >= t]
            exigir(2 * sum(l[p] for p, _ in lista) <= masa, "contracción")
            g = nuevo
            pasos += 1
        exigir(all(cuadratica(j, g) <= 2 * t for j in candidatos), "tope de etapa")
        t //= 2
    exigir(pasos > 0 and k * (m - sum(g.values())) <= 600 * h, "coste de atenuación")
    exigir(sum(g[x] * d[x] ** 3 for x in g) <= (1 + 8 * k ** 2) * h,
           "tercer momento")
    return pasos, str(g[1])


def costes(m, real, b, omitir):
    costes_j = {}
    d = grados(m, dict.fromkeys(real, 1))
    for j, sitios in opciones(m, [q for q, _, _ in real]).items():
        q, i, c = j
        valor = sum(F(1 + d[i, x] - int(omitir and j in real) - b[i, x],
                      1 + b[i, x]) for x in sitios) / longitud(m, q)
        costes_j[j] = min(F(1), max(F(0), valor))
    return costes_j


def verificar_omision(m, real, omitir):
    d = grados(m, dict.fromkeys(real, 1))
    precios = costes(m, real, d, omitir)
    for j in real:
        exigir(precios[j] == 0, "coste de la opción verdadera", j, precios[j])
    malos = [j for j in precios if j not in real]
    exigir(all(precios[j] > 0 for j in malos), "falso cero")
    return len(malos), str(min(precios[j] for j in malos))


def redondear(m, real, b):
    # Distribuciones con el lado invertido o un resto vecino como segunda opción.
    d = grados(m, dict.fromkeys(real, 1))
    e = distancia(m, d, b)
    menu = [[j, (q, 1 - i, c), (q, i, c % q + 1)] for j in real for q, i, c in [j]]
    w = {j: peso for js in menu for j, peso in zip(js, [F(5, 7), F(1, 7), F(1, 7)])}
    centro = grados(m, w)
    p = costes(m, real, b, True)

    def precio(u):
        return sum(p[j] * longitud(m, j[0]) * v for j, v in u.items())

    def verificar_desvio(u):
        c = grados(m, u)
        falsos = grados(m, {j: wj for j, wj in u.items() if j not in real})
        compartido = sum(F(falsos[k], 1 + b[k]) for k in puntos(m))
        borra = sum(F(d[k] - c[k] + falsos[k], 1 + b[k]) for k in puntos(m))
        exigir(compartido <= precio(u) + e + 2 * distancia(m, c, b),
               "peso falso por clase")
        exigir(borra <= compartido + distancia(m, c, d), "incidencias omitidas")
        return compartido + borra

    limite = verificar_desvio(w)
    ley = {}
    for y in product(*menu):
        uy = dict.fromkeys(y, 1)
        verificar_desvio(uy)
        dy = grados(m, uy)
        cuadrado = sum(F((dy[k] - centro[k]) ** 2, 1 + b[k]) for k in puntos(m))
        ley[y] = (prod(w[j] for j in y), cuadrado + precio(uy))
    exigir(sum(peso for peso, _ in ley.values()) == 1, "masa de la ley")
    esperanza = sum(peso * valor for peso, valor in ley.values())
    exigir(esperanza <= limite + precio(w), "varianza en el redondeo")
    prev = esperanza
    fijos = ()
    for js in menu:
        pruebas = []
        for j in js:
            prefijo = fijos + (j,)
            parte = [datos for y, datos in ley.items() if y[:len(prefijo)] == prefijo]
            prom = sum(t * a for t, a in parte) / sum(t for t, _ in parte)
            pruebas.append((prom, prefijo))
        valor, fijos = min(pruebas)
        exigir(valor <= prev, "redondeo por esperanzas condicionadas")
        prev = valor
    exigir(prev == ley[fijos][1], "última elección")
    return len(ley), int(esperanza * 1000), int(prev * 1000), len(set(fijos) & set(real))


def celdas():
    m = 2 ** 15
    n, g = 79, 83
    exigir((n - 1) ** 1000 < m ** 420 <= n ** 1000, "techo de ventanas")
    exigir(400 ** 1000 < m ** 583 < m ** 590 < 500 ** 1000, "rango de búsqueda")
    qs = [q for q in range(400, 501) if m ** 583 < q ** 1000 <= m ** 590 and primo(q)]
    exigir(all(m % q >= 2 for q in qs), "longitudes de las dos primeras")
    exigir(primo(g) and n < g and 2 * g < m // n < min(qs) - 1, "campo auxiliar")
    # Se usan dos pendientes aun con menos etiquetas que elementos del cuerpo.
    exigir(2 * g + 2 * max(longitud(m, q) for q in qs) < m // n, "espacio libre")
    ventanas = [range(1 + m * i // n, 1 + m * (i + 1) // n) for i in range(n)]
    marcadas = {}
    presentes = {}
    for i, q in enumerate(qs):
        for c in (1, 2):
            sitios = []
            for t, tramo in enumerate(ventanas):
                if tramo.start + (c - tramo.start) % q not in tramo:
                    continue
                x = tramo.start + (c - 1) * g + ((i % 2) * t + i // 2) % g
                sitios.append(x)
                presentes.setdefault(x, set()).add((q, c))
            exigir(len(sitios) == len(fila(m, q, c)), "longitud reservada")
            marcadas[q, c] = sitios
    exigir(max(map(len, presentes.values())) == 2, "multiplicidad de las pendientes")
    omisiones = veces = movimiento = 0
    for q in qs:
        resto = {a: [] for a in range(1, q + 1)}
        historial = {a: set() for a in resto}
        fijas = {x: c for c in (1, 2) for x in marcadas[q, c]}
        for tramo in ventanas:
            libres = {1 + (x - 1) % q for x in tramo}
            libres.difference_update((1, 2))
            orden = sorted(libres, reverse=True)
            for x in tramo:
                otras = {par for par in presentes.get(x, ()) if par[0] != q}
                if x in fijas:
                    c = fijas[x]
                else:
                    evitadas = []
                    while orden and historial[orden[-1]].intersection(otras):
                        evitadas.append(orden.pop())
                        omisiones += 1
                    exigir(orden, "celda sin asignación", x)
                    c = orden.pop()
                    orden.extend(reversed(evitadas))
                    libres.remove(c)
                exigir(not historial[c].intersection(otras), "segundo encuentro", q, c)
                historial[c].update(otras)
                resto[c].append(x)
            exigir(not libres, "permutación incompleta")
        for c, sitios in resto.items():
            xs = fila(m, q, c)
            exigir(len(xs) == len(sitios), "longitud de celda", q, c)
            movimiento = max(movimiento, max(abs(x - y) for x, y in zip(xs, sitios)))
            conjunto = set(sitios)
            for (p, _), ys in marcadas.items():
                if p != q:
                    exigir(len(conjunto.intersection(ys)) <= 1, "intersección", q, c, p)
                    veces += 1
    exigir(0 < movimiento <= (m + n - 1) // n and omisiones > 0,
           "movimiento o pruebas de colisión", movimiento, omisiones)
    # Ciclo con coeficientes reales de los índices y cierre falso entre los primos.
    ciclo = [qs[i] for i in (4, 1, 2, 3)]
    saltos = 0
    sitios = []
    for p, q in zip(ciclo[-1:] + ciclo[:-1], ciclo):
        comun = set(marcadas[p, 1]).intersection(marcadas[q, 1])
        exigir(len(comun) == 1, "encuentro del cuadrado", p, q)
        sitios.append(next(iter(comun)))
    exigir(len(set(sitios)) == 4, "cuadrado no simple")
    for p, x, y in zip(ciclo, sitios, sitios[1:] + sitios[:1]):
        h = marcadas[p, 1].index(y) - marcadas[p, 1].index(x)
        exigir(abs(h) == 1, "salto de índice distinto de uno", p)
        saltos += h * p
    exigir(saltos != 0, "cierre accidental entre primos")
    variantes = []
    for bits in product((1, 2), repeat=len(qs)):
        conjunto = set(x for q, c in zip(qs, bits) for x in marcadas[q, c])
        exigir(len(conjunto) <= 2 * n * g, "posición fuera de la reserva")
        variantes.append(len(conjunto))
    return qs, (veces, omisiones, movimiento, saltos, min(variantes), max(variantes))


def deformar(qs):
    m, h = 2 ** 15, 32
    qs = qs + [7001, 8803]
    exigir(all(primo(p) for p in qs), "pasos del ensayo de deformación")
    exigir(m % h == 0, "resto en el contraste")
    aristas = set()
    for p, q in combinations(qs, 2):
        if any(abs(j * q - k * p) <= 2 * h
               for j in range(1, 1 + m // q) for k in range(1, 1 + m // p)):
            aristas.add((p, q))
    ventanas = {}
    distintos = 0
    for i, q in enumerate(qs):
        t = m % q
        a, b = (1, t) if 2 * t >= q else (t + 1, q)
        c = min(a + i * 7, b - 1)
        for z in (c, c + 1):
            for x in fila(m, q, z):
                ventanas.setdefault((x - 1) // h, []).append((q, z, x))
    contactos = Counter()
    comunes = 0
    max_colores = 0
    for t, etiquetas in ventanas.items():
        lugar = {}
        for q, c, x in etiquetas:
            malos = {y for (p, _), y in lugar.items()
                     if q == p or tuple(sorted((q, p))) in aristas}
            y = next(z for z in range(t * h + 1, t * h + 25) if z not in malos)
            exigir(abs(y - x) <= h, "desplazamiento", x, y)
            distintos += int(y != x)
            lugar[q, c] = y
        max_colores = max(max_colores, len(set(lugar.values())))
        for u, v in combinations(lugar, 2):
            par = tuple(sorted((u, v)))
            contactos[par] += 1
            if contactos[par] > 1 and u[0] != v[0]:
                exigir(tuple(sorted((u[0], v[0]))) in aristas, "necesidad de (26)")
            if lugar[u] == lugar[v]:
                exigir(u[0] != v[0] and contactos[par] == 1, "colisión", u, v)
                comunes += 1
    repetidos = sum(v > 1 and a[0] != b[0] for (a, b), v in contactos.items())
    exigir(repetidos and comunes and distintos and max_colores <= 24, "intervalos sin contraste")
    return len(aristas), repetidos, max_colores, distintos, comunes


def frecuencias():
    m, qs = 113, (11, 13, 17, 19)
    bloques = 0
    datos = []
    for semilla in range(14):
        w = {x for x in range(1, m + 1) if (x + semilla) ** 2 % 23 < 7}
        f = {x: m * int(x in w) - len(w) for x in range(1, m + 1)}
        total = 0
        for p in qs:
            total += p * sum(sum(f[x] for x in fila(m, p, a)) ** 2 for a in range(1, p + 1))
        # La suma sobre frecuencias no nulas se evalúa por su núcleo entero.
        por_diferencias = sum(y * z * sum(p * int((i - j) % p == 0) - 1 for p in qs)
                              for i, y in f.items() for j, z in f.items())
        exigir(total == por_diferencias, "identidad de Parseval", semilla)
        gramo = m + max(qs) ** 2 * sum(F(1, j) for j in range(1, sum(qs)))
        exigir(total <= gramo * sum(x * x for x in f.values()), "estimación de (28)")
        datos.append(total)
        bloques += 1
    exigir(len(set(datos)) > 1, "pruebas de frecuencia idénticas")
    # Conjunto W variable, opciones repetidas por traslación y omisiones.
    h = 1
    menus = [[None] + [1 + (c + j - 1) % p for c in (p - 1, p) for j in range(-h, h + 1)]
             for p in qs]
    decisiones = 0
    for elegidas in product(*menus):
        w = set()
        error = F(0)
        libre = F(1)
        for p, a in zip(qs, elegidas):
            if a is None:
                continue
            xs = set(fila(m, p, a))
            dif = len(w & xs) * m - len(w) * len(xs)
            error += F(abs(dif), m * m) + F(1, m)
            libre *= 1 - F(1, p)
            w.update(xs)
        exigir(abs(F(m - len(w), m) - libre) <= error, "presupuesto de (27)", elegidas)
        decisiones += 1
    return bloques, decisiones


def grupos():
    # Dos grupos dependientes. Masa doble en la diagonal de sus índices.
    m, escala = 113, 5
    grupos_q = ((11, 13), (17, 19))
    mascara = {1}
    indices = range(19)
    listas = {p: {c for c in range(1, p + 1)
                  if p * 10 * len(mascara.intersection(fila(m, p, c))) >= m}
              for grupo in grupos_q for p in grupo}
    factores, topes = [], []
    for grupo in grupos_q:
        y = [sum((F(1, p) for p in grupo if 1 + t % p in listas[p]), F(0))
             for t in indices]
        b = sum(F(3 * len(listas[p]), p ** 2) for p in grupo)
        exigir(0 < escala * max(y) <= 1, "masa por grupo")
        for u in indices:
            condicional = [F(1 + int(t == u), 20) for t in indices]
            exigir(sum(condicional) == 1, "ley condicionada")
            for p in grupo:
                ley = Counter()
                for t in indices:
                    ley[1 + t % p] += condicional[t]
                exigir(max(ley.values()) <= F(3, p), "probabilidad puntual")
            exigir(sum(a * v for a, v in zip(condicional, y)) <= b,
                   "cota condicionada de encuentros")
        factores.append([1 + 2 * escala * v for v in y])
        topes.append(1 + 2 * escala * b)
    media_producto = sum(F(1 + int(t == u), 380) * factores[0][t] * factores[1][u]
                         for t, u in product(indices, repeat=2))
    exigir(prod(map(media, factores)) < media_producto <= prod(topes),
           "producto dependiente y eliminación sucesiva")
    return len(indices) ** 2, str(media_producto)


def indices_de_fila():
    n = 2048
    mayores = (17, 19, 23)
    pruebas = 0
    longitudes = set()
    for p in (11, 13):
        for c in range(1, p + 1):
            xs = fila(n, p, c)
            longitudes.add(len(xs))
            for q in mayores:
                imagen = set()
                for b in range(1, q + 1):
                    j = 1 + (b - c) * pow(p, -1, q) % q
                    imagen.add(j)
                    actual = {xs[i - 1] for i in fila(len(xs), q, j)}
                    exigir(actual == set(xs).intersection(fila(n, q, b)),
                           "transferencia a índices", p, q, c, b)
                    pruebas += 1
                exigir(len(imagen) == q, "biyección de ofertas")
    exigir(len(longitudes) == 4, "restos extremos en la transferencia")
    return pruebas, sorted(longitudes)


def main():
    real, saltos = ciclos()
    if sys.argv[1:] == ["--self-test"]:
        verificar_omision(20, real, False)
        raise RuntimeError("se toleró incluir el primo propio")
    exigir(not sys.argv[1:], "argumentos no admitidos", sys.argv[1:])
    acopio = tuple((q, t % 2, 1) for t, q in enumerate((5, 7, 11, 13, 17, 19)))
    b, avance = actualizar(20, real, 24)
    etiquetas, campo = celdas()
    print("CONTROL_OK", constantes(), saltos, pruebas_potencial(20, real, F(1, 2)),
          avance, momentos(20, acopio), atenuar(20, acopio, 2),
          verificar_omision(20, real, True), redondear(20, real, b),
          campo, deformar(etiquetas), frecuencias(), grupos(), indices_de_fila())


if __name__ == "__main__":
    main()
