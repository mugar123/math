"""Revisión B-320. Solo se leen listas de residuos, sin ejecutar código de autor."""
from bisect import bisect_left, bisect_right
from collections import Counter
from functools import cache
from itertools import accumulate, combinations, pairwise
import json
from math import comb, gcd, isqrt
from pathlib import Path
from struct import iter_unpack
import sys


PAQUETES = Path(__file__).resolve().parents[2] / "packets"
AUTOR = PAQUETES / "buscar_trece"
LIMITE = 3889


def exigir(condicion, causa):
    if not condicion:
        raise ValueError(causa)


def criba(n):
    tabla = bytearray([1]) * (n + 1)
    for p in range(2, isqrt(n) + 1):
        if tabla[p]:
            for x in range(p * p, n + 1, p):
                tabla[x] = 0
    return tuple(x for x in range(2, n + 1) if tabla[x])


P = criba(LIMITE)


def primos(q, n):
    return P[bisect_left(P, q):bisect_right(P, n)]


def objeto(pares):
    fila = {}
    for clave, valor in pares:
        exigir(clave not in fila, "clave duplicada")
        fila[clave] = valor
    return fila


def leer(fichero):
    return json.loads(fichero.read_text(encoding="utf-8"), object_pairs_hook=objeto)


def vector(fila, q, n):
    exigir(type(fila) is dict and fila.keys() == {"n", "q", "residuos"}, "campos")
    exigir(type(fila["n"]) is int and fila["n"] == n, "extremo")
    exigir(type(fila["q"]) is int and fila["q"] == q, "corte")
    ps, rs = primos(q, n), fila["residuos"]
    exigir(type(rs) is list and len(rs) == len(ps), "longitud")
    c = dict(zip(ps, rs, strict=True))
    for p, r in c.items():
        exigir(type(r) is int and 0 <= r < p, f"representante de {p}")
    return c


def referencias(copias):
    exigir(type(copias) is list and len(copias) == 2, "referencias")
    originales = [leer(PAQUETES / "intermedio_siete" / "734.json"),
                  leer(PAQUETES / "testigos_once" / "testigos.json")[0]]
    registros = []
    for copia, fuente, (q, n) in zip(copias, originales, [(7, 734), (11, 1872)], strict=True):
        c = vector(copia, q, n)
        exigir(c == vector(fuente, q, n), f"copia de {n}")
        cubrir(c, n)
        registros.append(c)
    return registros


@cache
def serie(p):
    return sum(1 << i for i in range(0, LIMITE, p))


def cubrir(c, n):
    union = 0
    for p, r in c.items():
        union |= serie(p) << ((r - 1) % p)
    huecos = ((1 << n) - 1) & ~union
    if huecos:
        raise ValueError(f"hueco {(huecos & -huecos).bit_length()} en {n}")
    return union


@cache
def columna(p):
    # Una cifra de 16 bits por sitio. Se desplaza al primer sitio de la clase.
    return sum(1 << (16 * i) for i in range(0, LIMITE, p))


def multiplicidades(c, n):
    exigir(len(c) < 65536 and n <= LIMITE, "dimensiones de los grados")
    z = sum(columna(p) << (16 * ((r - 1) % p)) for p, r in c.items())
    datos = (z & ((1 << (16 * n)) - 1)).to_bytes(2 * n, "little")
    grados = [d for d, in iter_unpack("<H", datos)]
    if 0 in grados:
        raise ValueError(f"hueco {grados.index(0)+1} en {n}")
    exigir(sum(grados) == sum((n + p - (r or p)) // p for p, r in c.items()),
           f"número de incidencias en {n}")
    return grados


def programa():
    # Cada entrada se identifica por el primer primo de su intervalo.
    pares = list(pairwise(primos(2477, LIMITE)))
    exigir(pares[0] == (2477, 2503) and pares[-1] == (3881, 3889), "fronteras")
    tramos = [(11, b, siguiente - 1) for b, siguiente in pares]
    tramos += [(13, 3727, 3727)] * 2 + [(13, 3733, 3733)]
    tramos += [(13, 3733, 3738), (13, 3739, 3739)]
    tramos += [(13, b, siguiente - 1) for b, siguiente in pares if b >= 3761]
    return tramos


def listas(filas):
    plan = programa()
    exigir(type(filas) is list and len(filas) == len(plan) == 193, "número de listas")
    vistos = {11: Counter(), 13: Counter()}
    sitios = residuos = 0
    registros = []
    for fila, (q, b, fin) in zip(filas, plan, strict=True):
        c = vector(fila, q, fin)
        union = cubrir(c, fin)
        if q == 11:
            exigir(sum(1 for p in c if p <= 409) == 76 and
                   all(1870 % p == c[p] for p in c if p <= 409), "centro del 11")
        for n in range(b, fin + 1):
            exigir(tuple(c) == primos(q, n) and (((1 << n) - 1) & ~union) == 0, f"tamaño {n}")
            vistos[q][n] += 1
            sitios += n
        residuos += len(c)
        registros.append(c)
    once = Counter(range(2477, 3889))
    trece = Counter([3727, 3727, 3733, *range(3733, 3740), *range(3761, 3889)])
    exigir(vistos == {11: once, 13: trece}, "tamaños y repeticiones")
    exigir((len(once), len(trece), sum(once), sum(trece), sitios, residuos) ==
           (1412, 136, 4493690, 519415, 5020565, 88129), "recuentos")
    exigir(sum(min(c) == 11 for c in registros) == 172, "listas del 11")
    a, b, base, trasladada, _, corta, larga = registros[172:179]
    exigir(all(a[p] == base[p] and trasladada[p] == (base[p] + 5) % p
               for p in primos(13, 1630)), "traslados desde 3733")
    exigir(larga == corta | {3767: 0} and
           not any(3767 % p == r for p, r in corta.items()) and
           [p for p, r in corta.items() if 3768 % p == r] == [193], "salto de 3767")
    return registros[0], a, b, base


def perfil(c, n, centro, alto, histograma, exceso, cruces):
    g = multiplicidades(c, n)
    esperado = Counter(dict(enumerate(histograma, 1)))
    esperado[alto] = 1
    exigir(Counter(g) == esperado, f"histograma en {n}")
    exigir(g[centro - 1] == alto == sum(centro % p == r for p, r in c.items()),
           f"centro en {n}")
    exigir((sum(g) - n, sum(comb(d, 2) for d in g)) == (exceso, cruces), "exceso y cruces")
    if n == 3727:
        exigir(next(p for p in c if centro % p != c[p]) == 401 and
               primos(397, 401) == (397, 401) and comb(alto, 2) == 3741, "centro del 13")


def incompatible(aristas, omitida, faltan):
    # Sin una arista del testigo, ¿puede quedar una suma cero?
    suma = 0
    for eje in range(3):
        v = sorted({e[eje] for e in aristas if e != omitida})
        if len(v) < faltan:
            return True
        suma += sum(v[:faltan])
    return suma > 0


def forzar(aristas, elegidas, obligatorias=None):
    # Las coordenadas de las aristas son x, -y, p. Comprobamos la disjunción
    # de los posibles extremos incluso antes del filtro de saldo.
    exigir(not ({e[0] for e in aristas} & {-e[1] for e in aristas}), "extremos solapados")
    pendientes = elegidas.copy()
    rondas = []
    while pendientes:
        if obligatorias is None:
            fijas = {t for t in pendientes if incompatible(aristas, t, len(pendientes))}
        else:
            usos = Counter((j, z) for e in aristas for j, z in enumerate(e))
            fijas = {t for t in pendientes if any((j, z) in obligatorias and
                     usos[j, z] == 1 for j, z in enumerate(t))}
        exigir(fijas, "parejas sin forzar")
        rondas.append(len(fijas))
        prohibidas = {(j, z) for t in fijas for j, z in enumerate(t)}
        aristas = {t for t in aristas if prohibidas.isdisjoint(enumerate(t))}
        pendientes -= fijas
    return tuple(rondas)


def terminaciones(c, n, ultimo, esperado, rondas):
    f = primos(ultimo + 1, n)
    exigir(ultimo in c and f and 2 * f[0] > n, "prefijo o cola con ternas")
    libres = set(range(1, n + 1))
    for p, r in c.items():
        if p <= ultimo:
            libres.difference_update(range(r or p, n + 1, p))
    u = sorted(libres)
    m = len(u) - len(f)
    exigir(0 < m < len(f), "número de parejas")
    vectores = (u, sorted(-x for x in u), f)
    s = -sum(sum(v[:m]) for v in vectores)
    altos = set(f)
    todas = {(x, -y, y - x) for x, y in combinations(u, 2) if y - x in altos}
    elegidas = {(x, y, p) for x, y, p in todas if x % p == c[p]}
    exigir(len(elegidas) == m and all(len({t[j] for t in elegidas}) == m for j in range(3)),
           "selección del testigo")
    exigir(forzar(todas, elegidas) == rondas, "rondas por omisión")
    # Cotejo separado de las reglas 1 a 3 del informe.
    filtradas = {t for t in todas if all(z <= v[m - 1] + s for z, v in zip(t, vectores))}
    obligatorias = {(j, z) for j, v in enumerate(vectores) for z in v if z < v[m] - s}
    exigir(elegidas <= filtradas and
           obligatorias <= {(j, z) for t in elegidas for j, z in enumerate(t)}, "filtro de saldo")
    exigir(sum(forzar(filtradas, elegidas, obligatorias)) == m, "forzado por saldo")
    resto = libres - {z for x, y, _ in elegidas for z in (x, -y)}
    finales = altos - {p for _, _, p in elegidas}
    exigir(len(resto) == len(finales) and {c[p] for p in finales} == resto, "biyección final")
    v, V, t = min(resto), max(resto), min(finales)
    exigir((len(u), len(f), m, s, len(todas), len(filtradas), len(resto), v, V, t)
           == esperado, f"cuadro de {n}")
    exigir(V < t and v + t > n, "clases no unitarias")
    if n == 3727:
        exigir(v + t > n + 1 and all(r != 0 and r != (n + 1) % p
               for p, r in c.items() if p not in finales), "bloque prolongable")


def bloques(a, b, completo):
    prefijos = set()
    inicios = set()
    for c in (a, b):
        for reflejo in (False, True):
            t, modulo = 0, 1
            prefijo = []
            for p, r in c.items():
                s = (3728 - r) % p if reflejo else r
                if p <= 2477:
                    prefijo.append(s)
                t += modulo * ((-t - s) * pow(modulo, -1, p) % p)
                modulo *= p
            exigir(prefijo[0] == (8 if reflejo else 2), "clase del 13")
            exigir(gcd(t, modulo) == gcd(t + 3728, modulo) == 1, "vecinos")
            exigir(all((t + (3728 - r if reflejo else r)) % p == 0 for p, r in c.items()),
                   "signo del desplazamiento")
            if completo:
                exigir(all(gcd(t + x, modulo) > 1 for x in range(1, 3728)), "bloque de Jacobsthal")
            prefijos.add(tuple(prefijo))
            inicios.add(t)
    exigir(len(prefijos) == len(inicios) == 4, "familias repetidas")


def familias(siete, once, primero, a, b, completo):
    perfil(siete, 734, 356, 21, (649, 78, 5, 1), 111, 309)
    perfil(once, 1871, 906, 46, (1666, 196, 8, 0), 257, 1255)
    perfil(primero, 2502, 1870, 79, (2175, 317, 8, 1), 414, 3428)
    for c in (a, b):
        perfil(c, 3727, 1861, 87, (3339, 370, 17, 0), 490, 4162)
    terminaciones(siete, 734, 409, (76, 50, 26, 44, 103, 93, 24, 260, 464, 569),
                  (5, 2, 3, 7, 8, 1))
    terminaciones(once, 1871, 1181, (135, 92, 43, 0, 225, 136, 49, 636, 1217, 1493),
                  (11, 12, 13, 7))
    terminaciones(a, 3727, 2477, (210, 153, 57, 0, 328, 190, 96, 1285, 2520, 2953),
                  (5, 7, 6, 8, 12, 15, 4))
    terminaciones(b, 3727, 2477, (208, 153, 55, 126, 310, 201, 98, 1220, 2492, 2843),
                  (10, 7, 7, 10, 12, 9))
    bloques(a, b, completo)


BASES = (
    (2477, 3, 67682, 979), (3049, 3, 51506, 1206), (3413, 3, 31250, 1350),
    (3607, 3, 15631, 1427), (3691, 3, 6040, 1460), (3727, 5, 12638, 1474),
    (3803, 5, 7320, 1504), (3851, 5, 3645, 1523), (3877, 5, 1318, 1534),
    (3881, 5, 153, 1535),
)


@cache
def mascaras(longitud, anteriores):
    return tuple(tuple(sum(1 << i for i in range(r, longitud, t)) for r in range(t))
                 for t in anteriores if t <= longitud)


def descuento(w, p, anteriores, lo, hi, marca, completo):
    # Primeros sitios r+1 para TODOS los r de [lo,hi). Tienen igual longitud.
    if lo == hi:
        return marca
    longitud = len(range(lo, len(w), p))
    familias = mascaras(longitud, anteriores)
    if not familias:
        if completo:
            return max(marca, max(sum(w[r::p]) for r in range(lo, hi)))
        # Sin borrados, la suma es cóncava y simétrica en cada intervalo.
        return max(marca, sum(w[(lo + hi - 1) // 2::p]))

    # Cada cifra mantiene el peso disponible en una fila. Una máscara separada
    # controla la unión de índices borrados. El bit 19 sirve para comparar.
    ancho = hi - lo
    uno = ((1 << (20 * ancho)) - 1) // ((1 << 20) - 1)
    guarda = uno << 19
    exigir(max(w) * longitud < 1 << 19 and marca < 1 << 19, "acarreo")
    columnas = [sum(x << (20 * j) for j, x in enumerate(w[r:r + ancho]))
                for r in range(lo, len(w), p)]
    importes = {0: 0}

    def peso(m):
        valor = importes.get(m)
        if valor is None:
            a = m
            valor = 0
            while a:
                i = a.bit_length() - 1
                valor += columnas[i]
                a ^= 1 << i
            importes[m] = valor
        return valor

    def cota(z):
        return max((z >> (20 * i)) & ((1 << 20) - 1) for i in range(ancho))

    total = sum(columnas)
    if cota(total) <= marca:
        return marca
    grupos = [sorted(f, key=lambda m: peso(m) & ((1 << 20) - 1)) for f in familias]
    comparar = guarda - uno * (marca + 1)

    def paso(j, usados, restante):
        nonlocal marca, comparar
        if j == len(grupos):
            marca = cota(restante)
            comparar = guarda - uno * (marca + 1)
            return
        nuevos = [m & ~usados for m in grupos[j]]
        if 0 in nuevos:
            nuevos = [0]
        for m in nuevos:
            z = restante - peso(m)
            if (z + comparar) & guarda:
                paso(j + 1, usados | m, z)

    paso(0, 0, total)
    return marca


def cotas(b, s, completo):
    w = [b // 16 + min(i + 1, b - i, b // 3) for i in range(b)]
    ps = primos(17, b)
    topes = []
    for j, p in enumerate(ps):
        anteriores = ps[:min(j, s)]
        v = b % p
        a = descuento(w, p, anteriores, 0, v, 0, completo)
        topes.append(descuento(w, p, anteriores, v, p, a, completo))
    exigir(sum(w) == b * (b // 16) + (b // 3) * (b + 1 - b // 3), "peso total")
    return topes, sum(w) - sum(topes), max(w)


def cruce_del_23(cota):
    # La intersección de las dos clases borradas tiene un sitio de peso 929.
    z = [154 + min(x, 2478 - x, 825) for x in range(16, 2478, 23)]
    queda = sum(v for i, v in enumerate(z) if i % 17 != 16 and i % 19 != 14)
    exigir((sum(z), sum(z[16::17]), sum(z[14::19]), z[33]) == (75924, 4402, 3925, 929),
           "intersección en 775")
    exigir(cota == queda, "descuento duplicado")


def excluir(completo):
    n = 2477
    numero = 0
    for b, s, diferencia, maximo in BASES:
        exigir(b == n and b in P, "salto en la exclusión")
        topes, delta, M = cotas(b, s, completo)
        exigir((delta, M) == (diferencia, maximo), f"descuentos en {b}")
        if b == 2477:
            cruce_del_23(topes[2])
        numero += len(topes)
        while n <= LIMITE and delta > M * len(primos(b + 1, n)):
            n += 1
        exigir(n in P and n > b, "margen del 17")
    exigir(numero == 4901 and n == 3889, "fin del descuento")


def reparto(c, n, k):
    exigir(primos(k, n) == (k, n) and tuple(c) == primos(min(c), n), "primo perdido")
    bajos = primos(min(c), n // 2)
    f = primos(n // 2 + 1, k)
    exigir(f and 2 * min(f) > n and all(p & 1 for p in f), "primos altos")
    # Una máscara por primo. 'varios' distingue los sitios privados.
    union = varios = 0
    clases = {}
    for p in bajos:
        m = sum(1 << x for x in range(c[p] or p, n + 1, p))
        clases[p] = m
        varios |= union & m
        union |= m
    return f, union, {p: m & ~varios for p, m in clases.items()}


def puntos(m):
    while m:
        z = m & -m
        yield z.bit_length() - 1
        m -= z


def ventana(datos, k, i, j):
    f, union, privados = datos
    mascara = (1 << (k + j + 1)) - (1 << (i + 1))
    u = tuple(puntos(mascara & ~union))
    exigir(u and all(j < x <= k + i for x in u), "hueco fuera de la intersección")
    return f, u, {p: tuple(puntos(mascara & m)) for p, m in privados.items()}


def precios(datos, k, i, j, a, d, l):
    f, u, privados = ventana(datos, k, i, j)
    exigir(abs(a[0] - a[1]) <= d, "extremos del precio")
    t = l - d
    w = [t + min(0, x - a[x & 1], a[1 - (x & 1)] + d - x)
         for x in range(k + j + 1)]
    maximo = max(w[i + 1:])
    exigir(0 < min(w[i + 1:]) <= maximo <= t, "signo del precio")
    capacidad = 0
    for p in f:
        # Máximo exacto, incluidas todas las parejas posibles de la unión.
        par = max((w[x] + w[x + p] for x in range(i + 1, k + j - p + 1)), default=0)
        exigir(max(par, maximo) == t + max(0, l - p), f"precio de {p}")
        capacidad += max(par, maximo)
    masa = sum(w[x] for x in u)
    delta = masa - capacidad
    individuales, cargas = {}, {}
    for p, propios in privados.items():
        coste = sum(w[x] for x in propios if j < x <= k + i)
        base = [0] * p
        for x in u:
            base[x % p] += w[x]
        tope = max(base)
        individuales[p] = tope - coste
        cargas[p] = base, coste

    def condicionada(p, q):
        base, coste = cargas[p]
        g = individuales[p]
        for x in privados[q]:
            v = base[x % p] + w[x] - coste
            if v > g:
                g = v
        return g

    # V_q está en una clase de q, por lo que su intersección con una
    # de p tiene paso pq. Los topes negativos no afectan al máximo positivo.
    ancho = k + j - i
    g2, posibles = -1, set()
    for p, q in combinations(privados, 2):
        pq = p * q
        if individuales[p] + individuales[q] + 2 * t * (1 + (ancho - 1) // pq) < 0:
            continue
        exigir(pq >= ancho, "varios puntos privados en una clase")
        g = condicionada(p, q) + condicionada(q, p)
        if g > g2:
            g2 = g
        if g >= delta:
            posibles.add((p, q))
    exigir(g2 >= 0 and delta > 0, "poda de ganancias negativas")
    return (len(u), masa, capacidad, delta, max(individuales.values()), g2), posibles


def coste(a, b, base, once):
    exigir([(p, base[p], b[p]) for p in primos(13, 3733 // 2) if b[p] != base[p]] ==
           [(1307, 629, 400), (1783, 162, 1061)], "dos sustituciones")
    casos = [
        (base, 3733, 3727, 0, 4, (1178, 1285), 1259, 2917, (374, 464572, 464070, 502, 492, 706)),
        (base, 3733, 3727, 5, 6, (1194, 1301), 1243, 2927, (375, 472584, 471586, 998, 214, 428)),
        (a, 3727, 3719, 0, 8, (1244, 1301), 1191, 2953, (376, 493550, 491860, 1690, 114, 228)),
        (b, 3727, 3719, 0, 8, (1220, 1285), 1217, 2927, (374, 477584, 476012, 1572, 130, 260)),
        (once, 1871, 1867, 0, 2, (626, 589), 611, 1487, (205, 133498, 133142, 356, 74, 148)),
        (once, 1871, 1867, 3, 4, (626, 613), 593, 1489, (206, 136426, 135838, 588, 26, 52)),
        # Contraste adicional del lector al retirar h=0 de la primera fila.
        (base, 3733, 3727, 1, 4, (1178, 1285), 1259, 2917, (374, 464572, 464070, 502, 214, 428)),
    ]
    for indice, (c, n, k, i, j, par, d, l, esperado) in enumerate(casos):
        exigir(0 <= i <= j <= n - k, "límites de la ventana")
        datos = reparto(c, n, k)
        obtenido, posibles = precios(datos, k, i, j, par, d, l)
        exigir(obtenido == esperado, f"precios en la fila {indice + 1}")
        delta, g1, g2 = obtenido[-3:]
        exigir(delta > max(0, g1), "un cambio sin descartar")
        if indice == 0:
            socios = (1123, 1201, 1249, 1277, 1307, 1487, 1579, 1609,
                      1613, 1657, 1669, 1709, 1777, 1787, 1801)
            exigir(posibles == {tuple(sorted((1783, q))) for q in socios}, "socios del 1783")
        else:
            exigir(delta > g2 and not posibles, "dos cambios sin descartar")


def saldo_paridad(u, m, minimo):
    # Cada pareja consume un par y un impar. El máximo relajado se calcula
    # para todos los repartos posibles entre las dos orientaciones.
    pares = [x for x in u if not x % 2]
    impares = [x for x in u if x % 2]
    exigir(m <= min(len(pares), len(impares)), "extremos para el contraste de paridad")
    crecientes = [y - x for x, y in zip(pares, reversed(impares))]
    decrecientes = [y - x for x, y in zip(impares, reversed(pares))]
    v = list(accumulate(crecientes, initial=0))
    z = list(accumulate(decrecientes, initial=0))
    return max(v[i] + z[m - i] for i in range(m + 1)) - minimo


def alternativas(u, p, original, privados, prefijo):
    # Al quitar p quedan U y V_p. Cada clase nueva solo puede retirar
    # puntos de U. Todas las clases que no lo tocan dan el mismo saldo.
    f = len(prefijo) - 1
    z = sorted((*u, *privados))
    grupos = {}
    for i, x in enumerate(z):
        if x % p != original:
            grupos.setdefault(x % p, []).append(i)
    if len(grupos) < p - 1:
        grupos[None] = []
    casos = []
    # Con |libres|=f+m, la diferencia de sumas de m extremos
    # es la misma que con f extremos. Solo hay que saltar los borrados.
    diferencia = sum(z[-f:]) - sum(z[:f])
    for r, indices in grupos.items():
        m = len(z) - f - len(indices)
        if not 0 < m <= f:
            continue
        s = diferencia - prefijo[m]
        borde = f
        for i in indices:
            if i >= borde:
                break
            s -= z[borde] - z[i]
            borde += 1
        borde = len(z) - f
        for i in reversed(indices):
            if i < borde:
                break
            borde -= 1
            s -= z[i] - z[borde]
        if s >= 0:
            exigir(r is not None, "saldo no negativo en una clase sin aciertos")
            libres = [x for x in z if x % p != r]
            exigir(s == sum(libres[-m:]) - sum(libres[:m]) - prefijo[m], "saldo de extremos")
            casos.append((p, r, s, saldo_paridad(libres, m, prefijo[m])))
    return casos


def simetrico(base):
    datos = reparto(base, 3733, 3727)
    prefijo = list(accumulate(datos[0], initial=0))
    memoria = {}
    casos = []
    total = 0
    for h in range(7):
        f, u, privados = ventana(datos, 3727, h, h)
        m = len(u) - len(f)
        s = sum(u[-m:]) - sum(u[:m]) - prefijo[m]
        exigir(s == (-332 if h < 5 else -794), "saldo inicial")
        for p, sitios in privados.items():
            total += p - 1
            clave = (u, p, sitios)
            if clave not in memoria:
                memoria[clave] = alternativas(u, p, base[p], sitios, prefijo)
            casos.extend((h, *fila) for fila in memoria[clave])
    regular = (761, 798, 870, 937, 961, 974, 978, 997, 1002, 1038,
               1061, 1069, 1175, 1231)
    valores = [(517, 23, -254), (638, 144, -26), (709, 215, -62), (1220, 215, -62)]
    valores += [(r, 215, -10) for r in regular]
    exigir(total == 1680518 and len(memoria) == 567, "cambios individuales")
    exigir(sorted(casos) == [(0, 1783, *fila) for fila in sorted(valores)],
           "saldos por sustitución")


def adversarios(filas, copias, completo):
    # Si el caso sano falla, se acepta una mutación o cambia su motivo,
    # el proceso no puede dar la señal esperada de rechazo.
    rechazos = []

    def rechazar(motivo, prueba):
        try:
            prueba()
        except ValueError as exc:
            exigir(str(exc) == motivo, f"se esperaba {motivo}, se obtuvo {exc}")
            rechazos.append(motivo)
        else:
            raise RuntimeError(f"se aceptó la alteración de {motivo}")

    siete, once = referencias(copias)
    primero, a, b, base = listas(filas)
    rechazar("número de listas", lambda: listas(filas[:-1]))
    rechazar("clave duplicada", lambda: json.loads('{"n":1,"n":1}', object_pairs_hook=objeto))
    fila = filas[0]
    for cambios, causa in [({"otro": 0}, "campos"), ({"n": 2503}, "extremo"),
                           ({"n": 2502.0}, "extremo"), ({"q": 13}, "corte"),
                           ({"residuos": fila["residuos"][1:]}, "longitud")]:
        rechazar(causa, lambda: vector(fila | cambios, 11, 2502))
    for r in (-1, 11, False, 0.0):
        alterada = fila | {"residuos": [r, *fila["residuos"][1:]]}
        rechazar("representante de 11", lambda: vector(alterada, 11, 2502))

    # Intercambiar estas clases sigue cubriendo. Sí se pierde la procedencia.
    alterada = dict(once)
    alterada[1867], alterada[1871] = once[1871], once[1867]
    cubrir(alterada, 1872)
    ref = copias[1] | {"residuos": list(alterada.values())}
    rechazar("copia de 1872", lambda: referencias([copias[0], ref]))

    rechazar("hueco 2492 en 3727", lambda: cubrir(b | {3727: 0}, 3727))
    rechazar("hueco 2254 en 2502", lambda: cubrir(primero | {2477: 0}, 2502))
    rechazar("hueco 3767 en 3768",
             lambda: cubrir(vector(filas[178], 13, 3768) | {3767: 1}, 3768))
    rechazar("familias repetidas", lambda: bloques(a, a, completo))
    rechazar("dos sustituciones", lambda: coste(a, a, base, once))
    rechazar("primo perdido", lambda: reparto(base, 3733, 3719))
    rechazar("prefijo o cola con ternas", lambda: terminaciones(siete, 734, 359, (), ()))
    datos = reparto(base, 3733, 3727)
    rechazar("hueco fuera de la intersección", lambda: ventana(datos, 3727, 0, 6))
    rechazar("signo del precio", lambda: precios(datos, 3727, 0, 4, (1178, 1285), 1259, 1259))
    rechazar("descuento duplicado", lambda: cruce_del_23(67635))
    exigir(len(rechazos) == 22, "número de adversarios")
    print("VIOLATION:", len(rechazos), "alteraciones rechazadas por su causa")
    return 10


def main():
    args = sys.argv[1:]
    exigir(len(args) == len(set(args)) and set(args) <= {"--completo", "--self-test"}, "opción")
    completo = "--completo" in args
    filas = leer(AUTOR / "testigos.json")
    copias = leer(AUTOR / "referencias.json")
    if "--self-test" in args:
        return adversarios(filas, copias, completo)
    siete, once = referencias(copias)
    primero, a, b, base = listas(filas)
    familias(siete, once, primero, a, b, completo)
    coste(a, b, base, once)
    simetrico(base)
    excluir(completo)
    print("CONTROL_OK B-320 listas=193 tamaños=1412+136 terminaciones=24!,49!,96!,98!",
          "cambios=2 solo h=0 saldos=18 descuento=4901",
          "completo" if completo else "ordinario")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, IndexError, RecursionError, RuntimeError, OSError) as exc:
        if "--self-test" in sys.argv:
            print("Fallo en el control adversario:", exc)
            sys.exit(1)
        print("VIOLATION:", exc)
        sys.exit(10)
