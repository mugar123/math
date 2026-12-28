#!/usr/bin/env python3
"""Controles finitos de B-350. Las potencias y las masas se comparan exactamente."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt, prod
import sys


def check(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def primo(k):
    return k > 1 and all(k % i for i in range(2, isqrt(k) + 1))


def constantes():
    u, v, a, b = map(F, (".3679", ".3682", ".583", ".590"))
    el, h = a * (1 - v), b * (1 - u)
    gama = (b - F(1, 2)) * (1 - u)
    infimo = (1 + el - v - h) / 2
    supremo = (1 - u) * (1 + b - a) / 2
    rho = 1 - 3 * supremo
    theta = F(".190")
    om = (2 - 3 * b) * (1 - v)
    k = 1 - u - el
    cajas = h + (v + 2 * h) / 2
    borrado = k + (3 * h + om) / 2
    cifras = [
        (el, ".3683394"), (h, ".372939"), (a * (1 - u), ".3685143"),
        (b * (1 - v), ".372762"), (k, ".2637606"),
        (2 * (h - theta) - u, "-.002022"),
        (infimo, ".3136002"), (supremo, ".31826235"),
        (3 * supremo, ".95478705"), (rho, ".04521295"),
        (gama, ".056889"), (cajas, ".929978"), (cajas + rho, ".97519095"),
        ((1 - v) * (1 - b), ".259038"), ((1 - u) * (1 - b), ".259161"),
        ((1 - u) * (1 - b) - rho, ".21394805"),
        ((a + b - 1) / 2, ".0865"), ((3 * u - 1) / 2, ".05185"),
        (u - gama, ".311011"), (om, ".145314"), (borrado, ".8958261"),
        (borrado + rho, ".94103905"), ((om - F(".02")) / 2, ".062657"),
        (u + el + om, ".8815534"), ((el + F(".02")) / 2, ".1941697"),
    ]
    for valor, anuncio in cifras:
        check(valor == F(anuncio), "potencia", valor, anuncio)
    check(3 * u > 1 and v < el and h < F(3, 8), "separación de bandas")
    check(a * (1 - u) < F(".3686") < F(".3726") < b * (1 - v), "banda interior")
    check(infimo - (b - a) * (1 - u) / 2 > k > theta, "cambio de umbral")
    check(h - u / 2 < theta < (el + F(".020")) / 2, "corte de centros")
    check(om < 1 - v - h and rho + max(cajas, borrado) < 1, "colas")
    check(F(".393") * (1 - v) > F(".24") and F(".409") * (1 - v) > F(".258"),
          "ofertas")
    x = b / a - 1
    check(x - x**2 / 2 > F(".0119") and x - x**2 / 2 + x**3 / 3 < F(".012"),
          "masa de visitantes")
    check(4 * (h / el - 1) < F(1, 20), "coste de centros")
    check(1 / sum(F(1, prod(range(1, j + 1))) for j in range(10)) < u, "corte")
    for j in range(1, 101):
        eps = F(j, 100)
        delta = eps / 16
        for mu in (F(0), F(1)):
            check((1 - delta) * (mu + eps) - delta > mu + eps / 2, "umbral de ida")
            check((1 + delta) * (mu + eps / 4) + delta < mu - delta + eps / 2,
                  "umbral de vuelta")
    return len(cifras)


def potencia_entera(n, a, b):
    """Parte entera de n elevado a a/b, sin logaritmos."""
    x = n**a
    lo, hi = 0, 1 << ((x.bit_length() + b - 1) // b)
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m**b <= x:
            lo = m
        else:
            hi = m
    check(lo**b <= x < (lo + 1)**b, "raíz", n, a, b, lo)
    return lo


def franja(n, a, b, d):
    lo, hi = potencia_entera(n, a, d), potencia_entera(n, b, d)
    return tuple(q for q in range(lo + 1, hi + 1) if primo(q))


def clase(n, p, z):
    return set(range(1 + (z - 1) % p, n + 1, p))


def seleccionar(m, visitantes, sitios, distintos):
    grado = Counter()
    auxiliares = []
    while True:
        for q in visitantes:
            if q in auxiliares:
                continue
            if distintos:
                pago = sum(x in grado for x in sitios[q])
                pasa = 2 * q * pago <= m
            else:
                pago = sum(grado[x] for x in sitios[q])
                pasa = 16 * q * pago <= 16 * sum(grado.values()) + m
            if pasa:
                auxiliares.append(q)
                grado.update(sitios[q])
                break
        else:
            return auxiliares, grado


def centros_reales(alterar):
    """Las bandas exactas, dos filas y todos los restos locales de cada visitante."""
    n = 1_005_000_000
    filas = franja(n, 3679, 3682, 10000)
    comunes = franja(n, 3686, 3726, 10000)
    check(filas == (2053, 2063) and len(comunes) == 23, "franjas exactas")
    centro = n // 3 + 41
    recuperados = {}
    resumen = []
    for p in filas:
        origen = 1 + (centro - 1) % p
        m = 1 + (n - origen) // p
        visitantes = franja(m, 583, 590, 1000)
        check(set(comunes) <= set(visitantes), "inclusión", p)
        # En la prueba negativa la segunda fila entera sigue teniendo un centro.
        local = centro + (p if alterar and p == filas[-1] else 0)
        indice = 1 + (local - origen) // p
        sitios = {}
        for q in visitantes:
            c = 1 + ((local - origen) * pow(p, -1, q)) % q
            sitios[q] = clase(m, q, c)
            check(sitios[q] == clase(m, q, indice), "índice del centro", p, q)
            check(all((origen + p * (i - 1) - local) % q == 0 for i in sitios[q]),
                  "resto inducido", p, q)
        for q, r in combinations(visitantes, 2):
            check(sitios[q] & sitios[r] == {indice}, "intersección", p, q, r)
        a, da = seleccionar(m, visitantes, sitios, False)
        b, db = seleccionar(m, visitantes, sitios, True)
        check(len(db) == 1 + sum(len(s) - 1 for s in sitios.values()), "unión", p)
        check(len(a) < len(b) == len(visitantes), "dos paradas", p)
        check(sum(i * i for i in da.values()) <= m, "segundo momento", p)
        nivel = (256 * sum(da.values()) // m) * F(1, 256)
        recuperados[p] = {}
        for q in visitantes:
            y, v = Counter(), Counter()
            for i, d in da.items():
                y[i % q] += d - int(q in a and i in sitios[q])
            for i, d in db.items():
                v[i % q] += int(d > int(i in sitios[q]))
            correcto = indice % q
            check(y[correcto] == len(a) - int(q in a), "omisión propia", p, q)
            check(v[correcto] == 1 and 4 * q <= m, "sitio único", p, q)
            if q in a:
                continue
            check(F(q * y[correcto], m) > nivel + F(1, 32), "lista", p, q)
            maximo = max(y.values())
            ganadores = [c for c in range(q) if y[c] == maximo]
            check(ganadores == [correcto], "máximo local estricto", p, q, ganadores)
            recuperados[p][q] = (origen + p * (ganadores[0] - 1)) % q
            check(recuperados[p][q] == local % q, "inversión local", p, q)
        resumen.append((m, len(visitantes), len(a), len(db)))
    elegidos = set(comunes).intersection(*(set(r) for r in recuperados.values()))
    check(len(elegidos) >= 6, "faltan consultas comunes", len(elegidos))
    for q in sorted(elegidos):
        restos = tuple(recuperados[p][q] for p in filas)
        check(len(set(restos)) == 1, "orígenes incompatibles", filas, q, restos)
    return tuple(resumen), len(elegidos)



def determinante(matriz):
    """Eliminación con divisiones exactas y cambio de signo al intercambiar."""
    a = [list(fila) for fila in matriz]
    n, signo, divisor = len(a), 1, 1
    for j in range(n - 1):
        pivote = next((i for i in range(j, n) if a[i][j]), None)
        if pivote is None:
            return 0
        if pivote != j:
            a[pivote], a[j] = a[j], a[pivote]
            signo *= -1
        for i in range(j + 1, n):
            for k in range(j + 1, n):
                valor = a[i][k] * a[j][j] - a[i][j] * a[j][k]
                check(valor % divisor == 0, "división del menor", i, j, k)
                a[i][k] = valor // divisor
        divisor = a[j][j]
    return signo * a[-1][-1]


def marcas_y_menor(puntos, monomios, d0, rectas):
    det = determinante([[x**a * y**b for a, b in monomios] for x, y in puntos])
    check(det != 0, "rango insuficiente", puntos)
    datos = []
    for q, w, indices in rectas:
        check(len(indices) == len(puntos), "rectas incompletas")
        for (x, y), t in zip(puntos, indices):
            check((y + t * x - w) % q == 0, "recta modular", q, x, y, t)
        grupos = Counter(indices)
        minimo = sum(j // d0 for v in grupos.values() for j in range(v))
        val, resto = 0, det
        while resto % q == 0:
            val += 1
            resto //= q
        check(val >= minimo > 0, "divisibilidad del determinante", q, val, minimo)
        datos.append((q, minimo, val))
    return det, datos


def algebra():
    def rango(l, d):
        return comb(l + 2, 2) - (comb(l - d + 2, 2) if 0 < d <= l else 0)

    ensayos = 0
    for l in range(1, 17):
        for d in range(l + 1):
            j = rango(l, d)
            d0 = d or l + 1
            check(d0 * l <= 2 * j, "cociente de dimensiones", l, d)
            check(max(rango(i, d) - rango(i - 1, d) for i in range(l + 1)) <= d0,
                  "incrementos de rango", l, d)
            coste = 0
            for v in range(1, j + 1):
                coste += (v - 1) // d0
                check(2 * d0 * coste >= v * (v - d0), "suma de suelos", d0, v)
                ensayos += 1
    # Plano con diez pasos distintos pr y dos rectas para un mismo primo.
    ps = [p for p in range(53, 100) if primo(p)][:10]
    rs = [p for p in range(101, 151) if primo(p)][:10]
    pasos = [p * r for p, r in zip(ps, rs)]
    puntos = []
    ts = [i % 2 for i in range(10)]
    for i, (x, t) in enumerate(zip(pasos, ts)):
        y = 11 + 19 * (((5 - t * x - 11) * pow(19, -1, 17)) % 17)
        y += 17 * 19 * (i**2 % 11)
        check(1 <= y <= x and y + t * x <= 30000 < 17 * x, "punto entero", x, y)
        puntos.append((x, y))
    mono = [(a, b) for a in range(4) for b in range(4 - a)]
    _, plano = marcas_y_menor(puntos, mono, 4, [(17, 5, ts), (19, 11, [0] * 10)])
    # Curva X=Y². Las columnas forman una matriz de Vandermonde.
    ys = [2 + 7 * i for i in range(9)]
    mono = [(k // 2, k % 2) for k in range(9)]
    det, curva = marcas_y_menor([(y * y, y) for y in ys], mono, 2, [(7, 2, [0] * 9)])
    check(det == prod(y - x for x, y in combinations(ys, 2)), "Vandermonde")
    # Reducciones singulares de (Y+tX-w)²-mX y el entero de curvatura.
    m = 17 * 19
    for t, i in product(range(5), range(1, 8)):
        x, w = m * i * i, 11
        y = w - t * x + m * i
        c = y + t * x - w
        gx, gy = 2 * t * c - m, 2 * c
        curvatura = gy**2 * 2 * t**2 - 2 * gx * gy * 2 * t + gx**2 * 2
        check(c**2 == m * x and curvatura == 2 * m**2, "numerador de curvatura")
        for q in (17, 19):
            check(c % q == gx % q == gy % q == curvatura % q == 0,
                  "factor doble reducido", q, t, i)
    return ensayos, tuple(plano + curva)



def cajas(n, filas, visitantes, centros, sitios, restos):
    """Recuento directo y separación multiplicativa exacta de cada caja ampliada."""
    pruebas = aciertos = 0
    for x in centros:
        s = [p for p in filas if x in sitios[p]]
        for r in visitantes:
            t = [q for q in visitantes if q != r and x in sitios[q]]
            d = (restos[r] - x) % r
            directo = sum(len((sitios[p] & sitios[q] & sitios[r]) - {x})
                          for p, q in product(s, t))
            real = sum((k * p * q - d) % r == 0
                       for p, q in product(s, t)
                       for k in range(-((x - 1) // (p * q)), (n - x) // (p * q) + 1)
                       if k != 0)
            check(directo == real, "origen de una caja", x, r, real, directo)
            aciertos += real
            ampliada = 0
            for signo, largo in ((-1, x - 1), (1, n - x)):
                tope = largo // (min(s) * min(t))
                check(tope < r, "intervalo contiene el cero", r, tope)
                if not tope:
                    continue
                ks = [(signo * j) % r for j in range(1, tope + 1)]
                hist = Counter(p * q * k % r for p, q, k in product(s, t, ks))
                ampliada += hist[d]
                check(hist[0] == 0, "producto nulo en unidades", r)
                # Para un carácter no principal |suma(K)|² se acota por la norma
                # uno de la autocorrelación multiplicativa una vez centrada.
                cocientes = Counter(k * pow(j, -1, r) % r for k, j in product(ks, ks))
                cota = sum(abs((r - 1) * cocientes[u] - len(ks)**2) for u in range(1, r))
                pares = sum((i - j) % r == 0 for i, j in product(t, t))
                principal = len(s) * len(t) * len(ks)
                for u in range(1, r):
                    error = (r - 1) * hist[u] - principal
                    check(error**2 <= (r - 1) * cota * len(s) * pares,
                          "error de la caja multiplicativa", x, r, u)
                    pruebas += 1
            check(real <= ampliada and (d or real == 0), "caja ampliada", x, r)
    check(aciertos > 0, "faltan cruces fuera del centro")
    return pruebas, aciertos


def lotes(filas, visitantes, sitios):
    """Todos los sorteos de dos colores con una clase por etiqueta."""
    pruebas = estrictas = 0
    total = 1 << len(visitantes)
    for p, q in product(filas, visitantes):
        mascaras = []
        usados = 0
        for x in sorted(sitios[p] & sitios[q]):
            mascara = sum(1 << i for i, r in enumerate(visitantes) if r != q and x in sitios[r])
            if mascara:
                check(not (usados & mascara), "testigo repetido", p, q, x)
                usados |= mascara
                mascaras.append(mascara)
        primeros = sum(m & -m for m in mascaras)
        sy = sv = sf = 0
        for lote in range(total):
            y = (usados & lote).bit_count()
            v = sum(bool(lote & m) for m in mascaras)
            f = (primeros & lote).bit_count()
            check(f <= v <= y, "testigo, sitios y grado", p, q, lote)
            sy += 2 * y
            sv += 2 * v
            sf += 2 * f
            estrictas += f < v
            pruebas += 1
        check(sy == total * usados.bit_count(), "media con multiplicidad", p, q)
        check(sv >= sf == total * len(mascaras), "media con un testigo", p, q)
    check(estrictas > 0, "faltan sitios con varios testigos")
    return pruebas, estrictas


def podas_y_ventanas(n, filas, visitantes, sitios, restos, centros):
    marcas, cargas, ventana = {}, {}, {}
    comparaciones = activos = 0
    for p, r in product(filas, visitantes):
        paso = p * r
        z = 1 + (restos[p] - 1) % p
        z += p * (((restos[r] - z) * pow(p, -1, r)) % r)
        xs = list(range(z, n + 1, paso))
        check(set(xs) == sitios[p] & sitios[r], "progresión común", p, r)
        marcas[p, r] = {}
        por_t = Counter()
        for q in visitantes:
            if q == r:
                continue
            reales = (sitios[p] & sitios[r] & sitios[q]) - centros
            ts = [t for t, x in enumerate(xs)
                  if x not in centros and (z + t * paso - restos[q]) % q == 0]
            check(reales == {xs[t] for t in ts} and len(ts) <= 1, "marca", p, r, q)
            por_t.update(ts)
            if ts:
                marcas[p, r][q] = xs[ts[0]]
        cargas[p, r] = sum(por_t.values())
        for largo in range(1, len(xs) + 1):
            posibles = [sum(por_t[t] for t in range(a, a + largo))
                        for a in range(len(xs) - largo + 1)]
            partes = [sum(por_t[t] for t in range(a, a + largo))
                      for a in range(0, len(xs), largo)]
            check(sum(partes) == cargas[p, r], "partición incompleta", p, r, largo)
            for a, valor in enumerate(posibles):
                bloques = set(t // largo for t in range(a, a + largo))
                check(len(bloques) <= 2 and valor <= sum(partes[i] for i in bloques),
                      "ventana entre dos partes", p, r, largo, a)
                comparaciones += 1
            # Se elige después la ventana de dos pasos más cargada de cada pareja.
            if largo == 2:
                a = posibles.index(max(posibles))
                ventana[p, r] = set(xs[a:a + largo])
                activos += max(posibles) > 0
    check(activos > 0 and len(ventana) == len(cargas), "no hay ventanas activas")
    pesos = {p: F(2, p * len(sitios[p])) for p in filas}

    def cuentas(grafo, borrar):
        y = v = directo = F(0)
        for p in filas:
            for q in visitantes:
                tocados = []
                for i, r in grafo:
                    if i != p or r == q:
                        continue
                    x = marcas[i, r].get(q)
                    if x is not None and (not borrar or x not in ventana[i, r]):
                        tocados.append(x)
                factor = F(2 * q, len(sitios[p])) / (p * q)
                y += factor * len(tocados)
                v += factor * len(set(tocados))
        for p, r in grafo:
            b = sum(x in ventana[p, r] for x in marcas[p, r].values()) if borrar else 0
            directo += pesos[p] * (cargas[p, r] - b)
        check(y == directo and v <= y, "doble cuenta de la puntuación", grafo)
        return y, v

    indices = ((0, 2, 4, 6), (0, 2, 4, 6), (0, 2, 8), (0, 8))
    inicial = frozenset((p, visitantes[k]) for p, js in zip(filas, indices) for k in js)
    pendientes = [inicial]
    vistos = set()
    finales = set()
    while pendientes:
        g = pendientes.pop()
        if g in vistos:
            continue
        vistos.add(g)
        y, v = cuentas(g, False)
        y1, v1 = cuentas(g, True)
        check(0 <= v - v1 <= y - y1, "coste del borrado", len(g))
        hojas = []
        for lado, umbral in ((0, 2), (1, 1)):
            for u, d in Counter(e[lado] for e in g).items():
                if d <= umbral:
                    hojas.append(frozenset(e for e in g if e[lado] == u))
        if not hojas:
            finales.add(g)
        for recorte in hojas:
            h = g - recorte
            y2, v2 = cuentas(h, False)
            coste = sum(pesos[p] * cargas[p, r] for p, r in recorte)
            check(0 <= v - v2 <= y - y2 == coste, "coste de la poda", recorte)
            pendientes.append(h)
    check(len(finales) == 1 and len(next(iter(finales))) == 8,
          "supervivientes según el orden", len(finales))
    return comparaciones, activos, len(vistos)


def pagos_distantes(n, filas, visitantes, centros, sitios, restos):
    """Versión pequeña de (29)–(33) con cupo M/(4q), corte K/8 y radio uno."""
    candidatos = {(p, q): [] for p, q in product(filas, visitantes)}
    detalles = {}
    total = 0
    for p, r in product(filas, visitantes):
        xs = sorted(sitios[p] & sitios[r])
        k = F(len(sitios[p]), r)
        marcas = [(q, t) for t, x in enumerate(xs) for q in visitantes
                  if q != r and x not in centros and x in sitios[q]]
        if not k / 8 < len(marcas) <= 5:
            continue
        detalles[p, r] = k, marcas, len(xs)
        for q, t in marcas:
            x = xs[t]
            segundos = sum(abs(u - t) > 1 for _, u in marcas)
            saltos = [u - t for u, y in enumerate(xs) if abs(u - t) > 1 and y not in centros]
            principal = discrepancia = F(0)
            for s in visitantes:
                if s in (r, q):
                    continue
                resto = (restos[s] - x) * pow(p * r, -1, s) % s
                aciertos = sum(d % s == resto for d in saltos)
                principal += F(len(saltos), s)
                discrepancia += aciertos - F(len(saltos), s)
            check(principal + discrepancia == segundos, "pago por saltos", p, r, q, t)
            candidatos[p, q].append((segundos / k, r, t))
            total += 1
    elegidos = {e: set() for e in detalles}
    pago = F(0)
    for (p, q), lista in candidatos.items():
        cupo = len(sitios[p]) // (4 * q)
        optimos = sorted(lista, reverse=True)[:cupo]
        mejor = max(sum(x[0] for x in seleccion) for j in range(min(cupo, len(lista)) + 1)
                    for seleccion in combinations(lista, j))
        check(sum(x[0] for x in optimos) == mejor, "máximo por consulta", p, q)
        pago += mejor
        for _, r, t in optimos:
            elegidos[p, r].add((q, t))
    suma_b = suma_k = parcial = F(0)
    for e, marcas in elegidos.items():
        if not marcas:
            continue
        k, todas, largo = detalles[e]
        b = min(sum(not (a <= t < a + 3) for _, t in marcas) for a in range(largo))
        contribucion = sum(abs(u - t) > 1 for _, t in marcas for _, u in todas)
        check(contribucion >= b * len(marcas) >= b * b, "dos marcas separadas", e)
        parcial += contribucion / k
        suma_b += b
        suma_k += k
    check(parcial == pago and 0 < suma_b**2 <= suma_k * pago,
          "Cauchy en las parejas", parcial, pago, suma_b)
    return total, int(suma_b), str(pago / n)


def modelo():
    n = 6901
    filas = (17, 19, 23, 29)
    visitantes = (31, 37, 41, 43, 47, 53, 59, 61, 67, 71)
    etiquetas = filas + visitantes
    check(all(primo(p) for p in etiquetas) and prod(etiquetas[:3]) > n,
          "primos del modelo")
    anclas = (37, 37, 140, 140, 37, 37, 37, 37, 140, 140, 140, 140, 351, 782)
    restos = {p: x % p for p, x in zip(etiquetas, anclas)}
    sitios = {p: clase(n, p, restos[p]) for p in etiquetas}
    grado = Counter(x for q in visitantes for x in sitios[q])
    centros = {x for x in grado if grado[x] > 3}
    check(centros == {37, 140}, "centros del modelo", centros)
    d = sum(grado[x] for x in centros)
    check(d**2 <= len(visitantes) * (d + 2 * len(centros)**2), "repeticiones")
    check(all(len(sitios[p] & centros) <= 1 for p in etiquetas), "rectángulos solapados")
    return (cajas(n, filas, visitantes, centros, sitios, restos),
            lotes(filas, visitantes, sitios),
            podas_y_ventanas(n, filas, visitantes, sitios, restos, centros),
            pagos_distantes(n, filas, visitantes, centros, sitios, restos))


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("uso: python3 verificar.py [--self-test]")
    cifras = constantes()
    menores = algebra()
    finito = modelo()
    real = centros_reales(bool(sys.argv[1:]))
    print("CONTROL_OK", "potencias", cifras, "determinantes", menores,
          "cajas_lotes_podas_saltos", finito, "filas", real)


if __name__ == "__main__":
    main()
