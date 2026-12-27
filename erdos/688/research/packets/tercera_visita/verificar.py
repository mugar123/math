#!/usr/bin/env python3
"""B-300. Controles exactos del transporte y de las colisiones en una fila."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod


class Violacion(Exception):
    """Desacuerdo entre cuentas o incumplimiento de las hipótesis del testigo."""


def exigir(condicion, *datos):
    if not condicion:
        raise Violacion(" ".join(map(str, datos)))


def primo(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def testigo():
    """Construir brazos sin solape, trabajando en los índices j de 1+jq."""
    k, q, r0 = 131072, 131101, 367
    n = k * q
    exigir(primo(q) and primo(r0) and r0 * r0 > k, "primos de la fila")
    t0 = k // 2
    ultimos = [r0] + [p for p in range(k // 9, k // 8) if primo(p)][:5]
    fondo = [p for p in range(k // 3, k // 9, -1) if primo(p)]
    progresion, ocupados, incidencias = {}, set(), defaultdict(set)

    def linea(i, p):
        return set(range(i % p, k, p))

    def poner(i, p, ampliar=True):
        exigir(p not in progresion, "primo reutilizado", p)
        puntos = linea(i, p)
        exigir((puntos & ocupados) <= {i}, "choque al añadir", i, p)
        progresion[p] = puntos
        if ampliar:
            ocupados.update(puntos)
        for j in puntos:
            incidencias[j].add(p)

    def agregar(i, ampliar=True):
        for p in fondo:
            if p not in progresion and (linea(i, p) & ocupados) <= {i}:
                poner(i, p, ampliar)
                return p
        raise Violacion("reserva de primos agotada")

    for r in ultimos:
        poner(t0, r)
    entradas = sorted(j for j in progresion[r0] if k // 8 <= j <= k // 3)[:21]
    destinos = [(j, r0) for j in entradas] + [(t0 - 2*r, r) for r in ultimos[1:]]
    caminos = []
    for z, r in destinos:
        b = agregar(z)
        y = z + b
        p = agregar(y)
        x = y - p
        exigir(0 <= x < k and 0 <= y < k, "borde", x, y)
        caminos.append((x, p, y, b, z, r))
    primeras = set()
    for x, p, *_ in caminos:
        primeras.update(progresion[p])
        for _ in range(2):
            primeras.update(progresion[agregar(x)])
    for i in sorted(primeras):
        while len(incidencias[i]) < 3:
            agregar(i)
    for i in sorted(ocupados):
        while len(incidencias[i]) < 3:
            agregar(i, False)
    exigir(len(entradas) == 21 and len(ultimos) == 6, "tamaños de construcción")
    exigir(all(len(incidencias[i]) == (6 if i == t0 else 3) for i in ocupados),
           "grado de la zona controlada")
    exigir(all(p*p > k and p < q and primo(p) for p in progresion), "primos bajos")
    # Reconstrucción independiente por el resto chino en los sitios de [1,n].
    clases = {p: (1 + q * min(fila)) % p for p, fila in progresion.items()}
    extremos = [r for r in range(q+1, 2*q) if primo(r)][:2*len(caminos)]
    altas = {r: (1+q*caminos[i//2][0]) % r for i, r in enumerate(extremos)}
    filas, bajas, palabra = {}, defaultdict(set), defaultdict(set)
    for tabla, registro in ((clases, bajas), (altas, palabra)):
        for p, a in tabla.items():
            raiz = 1 + q * ((a-1) * pow(q, -1, p) % p)
            puntos = set(range(raiz, n+1, p*q))
            if tabla is clases:
                exigir(puntos == {1 + q*i for i in progresion[p]}, "CRT", p)
                filas[p] = puntos
            for x in puntos:
                registro[x].add(p)
    visitas = {1+q*cam[0] for cam in caminos}
    exigir(set(palabra) == visitas and len(visitas) == len(caminos)
           and all(len(palabra[x]) == 2 for x in visitas), "dobles exactos")
    exigir(all(p*q > n for p in altas) and len(altas) == 2*len(caminos),
           "unicidad de los compañeros")
    exigir(len(bajas)*10 < k, "ocupación en la banda adelgazada", len(bajas), k)
    return (q, r0, 1+q*t0, caminos, filas, bajas, visitas, palabra, ocupados)


def repeticiones(datos, mutar):
    q, r0, t0, caminos, filas, grados, visitas, palabra, ocupados = datos
    niveles = [defaultdict(set) for _ in range(3)]
    rutas = defaultdict(set)
    for x in visitas:
        for p in grados[x]:
            niveles[0][p].add(x)
            for y in filas[p] - {x}:
                for b in grados[y] - {p}:
                    niveles[1][b].add(x)
                    for z in filas[b] - {y}:
                        for r in grados[z] - {b}:
                            exigir(p != r and z != x, "pretendida unicidad", x, y, z)
                            niveles[2][r].add(x)
                            rutas[r].add((x, p, y, b, z, r))
    maximos = tuple(max(map(len, nivel.values())) for nivel in niveles)
    exigir(maximos[:2] == (1, 1), "primeras dos etapas", maximos)
    # La tercera etiqueta y la llegada se leen también en orden inverso.
    atras = set()
    for z in filas[r0]:
        for b in grados[z] - {r0}:
            for y in filas[b] - {z}:
                for p in grados[y] - {b}:
                    for x in visitas & (filas[p] - {y}):
                        atras.add((x, p, y, b, z, r0))
    exigir(atras == rutas[r0], "recorrido inverso", len(atras), len(rutas[r0]))
    limite = 17 if mutar else len(visitas)
    exigir(len(niveles[2][r0]) <= limite,
           "etiqueta terminal", r0, "visitas", len(niveles[2][r0]), "tope", limite)
    exigir(len(niveles[2][r0]) >= 21, "insuficientes repeticiones genuinas")
    elegidas = []
    for x, p, y, b, z, r in caminos:
        camino = (1+q*x, p, 1+q*y, b, 1+q*z, r)
        exigir(camino in rutas[r] and t0 in filas[r], "trayectoria", camino)
        exigir(t0 - camino[0] == q*(p-b+((t0-camino[4])//(r*q))*r),
               "ecuación de los tres pasos")
        if r != r0 or not elegidas:
            elegidas.append(camino)
    for i, j in combinations(elegidas, 2):
        exigir(set(i[::2]).isdisjoint(j[::2]) and t0 not in i[::2] + j[::2]
               and set(i[1::2]).isdisjoint(j[1::2])
               and palabra[i[0]].isdisjoint(palabra[j[0]]),
               "prefijos en la misma llegada", i, j)
    return len(filas), len(grados), len(ocupados), maximos, len(atras), len(elegidas)


def transporte(datos, vecino):
    """Enumeración de caminos y segunda cuenta por incidencias de entrada."""
    q, r0, _, _, filas, grados, visitas, _, ocupados = datos
    activos = {1+q*j for j in ocupados}
    inicios = visitas | {min(filas[r0]), max(filas[r0])}
    caminos = Counter()
    cuenta = 0
    pesos = Counter()
    for x in inicios:
        for p in grados[x]:
            ys = {x+q*p} if vecino else filas[p] - {x}
            if vecino:
                ys &= filas[p]
            for y in ys & activos:
                for b in grados[y] - {p}:
                    for z in (filas[b] - {y}) & activos:
                        for r in grados[z] - {b}:
                            denominador = ((1 if vecino else len(filas[p])-1)
                                           * (len(grados[y])-1) * (len(filas[b])-1)
                                           * (len(grados[z])-1))
                            exigir(z != x and p != r and r != b, "camino con vuelta")
                            caminos[z, r] += F(1, denominador)
                            pesos[x, p, r] += F(1, denominador)
                            cuenta += 1
    # El segundo algoritmo agrupa las masas antes de elegir la etiqueta siguiente.
    previo = {}
    por_sitio = Counter()
    for y in activos:
        for p in grados[y]:
            if vecino:
                a = int(y-q*p in inicios)
            else:
                a = F(len(inicios & filas[p]) - int(y in inicios), len(filas[p])-1)
            previo[y, p] = a
            por_sitio[y] += a
    permutado = {}
    por_linea = Counter()
    for (y, b), peso in previo.items():
        a = F(por_sitio[y] - peso, len(grados[y])-1)
        permutado[y, b] = a
        por_linea[b] += a
    ultima = {}
    entrada = Counter()
    for (z, b), peso in permutado.items():
        a = F(por_linea[b] - peso, len(filas[b])-1)
        ultima[z, b] = a
        entrada[z] += a
    masa = F()
    for (z, r), peso in ultima.items():
        a = F(entrada[z]-peso, len(grados[z])-1)
        exigir(caminos[z, r] == a and 0 <= a <= 1, "entrada", vecino, z, r,
               caminos[z, r], a)
        masa += a
    exigir(masa == sum(caminos.values()) <= sum(len(grados[x]) for x in inicios),
           "conservación", vecino, masa)
    # La desigualdad por átomo se comprueba por etiqueta y entrada recortada.
    tope = {r: set(sorted(v, key=lambda x: (-len(grados[x]), x))[:(len(v)+2)//3])
            for r, v in filas.items()}
    minimo = min(map(len, filas.values()))
    exigir(minimo >= 3, "longitud mínima")
    pruebas = 0
    con_tope = sin_tope = 0
    for (x, p, r), peso in pesos.items():
        zetas = tope[r]
        umbral = min(len(grados[z]) for z in zetas)
        if umbral < 2:
            continue
        exigir(all(len(grados[t]) <= umbral for t in filas[r]-zetas),
               "orden de las entradas")
        # Acotar solo por la masa con entrada en la parte superior.
        parcial = F()
        for z in zetas & activos:
            for b in grados[z] - {r, p}:
                ys = (filas[b] & filas[p] & activos) - {x, z}
                for y in ys:
                    if vecino and y != x+q*p:
                        continue
                    parcial += F(1, ((1 if vecino else len(filas[p])-1)
                                     * (len(grados[y])-1) * (len(filas[b])-1)
                                     * (len(grados[z])-1)))
        exigir(parcial <= peso and parcial * (minimo-1) * (umbral-1) <= 1,
               "cota por entrada", x, p, r, parcial, peso)
        pruebas += int(parcial > 0)
        if vecino:
            continue
        # (11) por las dos intersecciones. Comprobar también (11a)-(11b)
        # para ramas de longitud a lo sumo 4, lambda = 1/64 y k0 = 1.
        reconstruido = F()
        por_y = Counter()
        automatica = False
        for y in (filas[p] & activos) - {x}:
            for b in grados[y] - {p, r}:
                interseccion = (filas[b] & filas[r] & activos) - {y, x}
                exigir(len(interseccion) <= 1, "intersección de las dos últimas")
                for z in interseccion:
                    elecciones = (len(grados[y])-1) * (len(grados[z])-1)
                    den = elecciones * (len(filas[p])-1) * (len(filas[b])-1)
                    reconstruido += F(1, den)
                    automatica |= den * len(filas[r]) <= 64
                    if max(len(filas[p]), len(filas[b]), len(filas[r])) <= 4:
                        por_y[y] += F(1, elecciones)
        exigir(reconstruido == peso, "código de intersecciones", x, p, r)
        if por_y:
            b_crudo = 64 * peso / len(filas[r])
            # Una elección en cada bifurcación. Dado b, a lo sumo un z da r.
            alcance = 1 - prod(1-a for a in por_y.values())
            if automatica:
                alcance = F(1)
            exigir(0 < alcance <= min(1, b_crudo), "visitas sin pesos", alcance)
            con_tope += int(b_crudo >= 1)
            sin_tope += int(b_crudo < 1)
    exigir(pruebas > 0, "entradas vacías")
    exigir(vecino or min(con_tope, sin_tope) > 0, "recortes", con_tope, sin_tope)
    return cuenta, len(caminos), masa, pruebas, con_tope, sin_tope


def cuadricula():
    """Una llegada de cinco filas y cinco etiquetas, con los otros primos privados."""
    k = 131072
    n, t = k*k, k*k//2
    consultas = [q for q in range(k+1, k+1024) if primo(q)][:5]
    finales = [r for r in range(k//16, k//15) if primo(r)][:5]
    fondo = [p for p in range(k//4, k//6, -1) if primo(p)]
    completar = [p for p in range(k//2, k//4, -1) if primo(p)]
    exigir(len(consultas) == len(finales) == 5, "dimensión de la cuadrícula")

    def fila(i, m):
        return set(range(1+(i-1) % m, n+1, m))

    clases = {r: t % r for r in finales}
    centros = {x for q in consultas for r in finales for x in fila(t, q*r)}
    grados = Counter({x: 1 for x in centros})
    grados[t] = len(finales)

    def extender(i, q):
        for p in fondo:
            if p in clases or any((j-i) % p == 0 for j in centros if i != j):
                continue
            otros = fila(i, q*p) - {i}
            if any(j % b == a for j in otros for b, a in clases.items()):
                continue
            centros.update(otros)
            grados.update(otros | {i})
            clases[p] = i % p
            return p
        raise Violacion("sin primo para la cuadrícula")

    caminos = []
    for q, r in product(consultas, finales):
        z = t-q*r
        b = extender(z, q)
        y = z+q*b
        p = extender(y, q)
        caminos.append((q, r, y-q*p, p, y, b, z))
    for i in sorted(centros):
        while grados[i] < 3:
            for p in completar:
                if p not in clases and all((j-i) % p for j in centros if i != j):
                    grados[i] += 1
                    clases[p] = i % p
                    break
            else:
                raise Violacion("sin primo de relleno")
    aliados = {}
    disponibles = [p for p in range(k+1024, k+4096) if primo(p)]
    for _, _, x, *_ in caminos:
        for _ in range(2):
            for w in disponibles:
                if w not in aliados and all((j-x) % w for j in centros if j != x):
                    aliados[w] = x % w
                    break
            else:
                raise Violacion("sin compañero alto")
    for x in centros:
        grado = sum(x % p == a for p, a in clases.items())
        exigir(grado == (5 if x == t else 3), "grado transversal", x, grado)
    usados, sitios = set(), set()
    for q, r, x, p, y, b, z in caminos:
        altas = {w for w, a in aliados.items() if x % w == a}
        exigir(len(altas) == 2 and not ({p, b} | altas) & usados,
               "primos compartidos en la cuadrícula", q, r)
        usados.update({p, b} | altas)
        exigir(len({x, y, z, t}) == 4 and not sitios & {x, y, z},
               "sitios compartidos en la cuadrícula", q, r)
        sitios.update((x, y, z))
        exigir([v for v in consultas if (x-t) % v == 0] == [q],
               "recuperación del consultado")
        exigir(t-x == q*(p-b+r) and
               all(i % a == j % a == clases[a] and i % q == j % q == t % q
                   for i, j, a in ((x, y, p), (y, z, b), (z, t, r))),
               "congruencias transversales")
    pares = Counter((r, s) for q, r, *_ in caminos for v, s, *_ in caminos
                    if q == v and r != s)
    exigir(len(pares) == 20 and set(pares.values()) == {5}, "reutilización", pares)
    return len(centros), len(clases), len(caminos), len(pares), sum(pares.values())


def palabras():
    """Listas completas en un caso pequeño. Comprimir solo las opciones invisibles."""
    n, q = 939, 43
    clases = {5: 2, 7: 0, 11: 5, 13: 9, 17: 11, 19: 0}
    altas = (47, 53, 59, 61, 67, 71, 73)
    zona = {x for x in range(1, n+1) if any(x % p == a for p, a in clases.items())}
    listas = {}
    for r in altas + (q,):
        listas[r] = [z for z in range(1, r+1)
                     if len(set(range(z, n+1, r)) & zona)*100*r <= 49*n]
        hist = Counter(1+(x-1) % r for x in zona)
        exigir(listas[r] == [z for z in range(1, r+1) if hist[z]*r*100 <= 49*n],
               "lista", r)
    exigir(1 in listas[q], "consulta fuera de las listas")
    sitios = (130, 302, 517)
    exigir(all(x in zona and (x-1) % q == 0 for x in sitios), "sitios")
    opciones = []
    for r in altas:
        pesos = {z: (1 + z % 5) for z in listas[r]}
        # Probabilidad de inclusión 1/2 y una clase de probabilidad proporcional
        # al peso en la lista. El resultado -1 agrega todas las ausencias.
        grupos = Counter({-1: sum(pesos.values())})
        for z, valor in pesos.items():
            lugares = [i for i, x in enumerate(sitios) if (x-z) % r == 0]
            exigir(len(lugares) <= 1, "un compañero en dos sitios", r, z)
            grupos[lugares[0] if lugares else -1] += valor
        opciones.append(tuple(grupos.items()))
    total = prod(sum(m for _, m in op) for op in opciones)
    sucesos = Counter()
    exactos = Counter()
    enumeradas = 0
    for config in product(*opciones):
        multiplicidad = prod(peso for _, peso in config)
        recuento = Counter(i for i, _ in config)
        mayor = tuple(int(recuento[i] >= 2) for i in range(3))
        exceso = tuple(int(mayor[i] and recuento[i] >= 3) for i in range(3))
        real = tuple(int(recuento[i] == 2) for i in range(3))
        exigir(real == tuple(a-b for a, b in zip(mayor, exceso)),
               "control de terceros")
        sucesos[mayor] += multiplicidad
        exactos[real] += multiplicidad
        enumeradas += 1
    exigir(sum(sucesos.values()) == total == sum(exactos.values()), "normalización")
    marginales = tuple(sum(m for vec, m in sucesos.items() if vec[i]) for i in range(3))
    exigir(all(sum(m for v, m in exactos.items() if v[i]) < marginales[i]
               for i in range(3)), "faltan terceros")
    independientes = {v: prod(m if activo else total-m
                               for m, activo in zip(marginales, v))
                      for v in product((0,1), repeat=3)}
    coef = ((3, 5, 1), (2, 1, 4), (5, 2, 3))

    def cruzada(v, color=None):
        return sum(v[i]*v[j]*sum(x*y for x, y in zip(coef[i], coef[j]))
                   for i in range(3) for j in range(3)
                   if i != j and (color is None or color[i] and not color[j]))

    for v in independientes:
        exigir(2 * cruzada(v) == sum(cruzada(v, c) for c in independientes),
               "promedio de colores", v)
    for m in (1, 2, 3, 4, 8, 12):
        real = sum(masa * cruzada(v)**m for v, masa in sucesos.items())
        libre = sum(masa * cruzada(v)**m for v, masa in independientes.items())
        exigir(0 < real*total**2 < libre, "momento de orígenes diferentes", m)
    return enumeradas, tuple(map(len, listas.values())), len(sucesos)


def redondeos():
    """Recorrer toda la ley de redondeo sin reposición y las cuotas de parejas."""
    def seguir(t):
        activos = [i for i, a in enumerate(t) if 0 < a < 1]
        if not activos:
            yield t, F(1)
            return
        i, j = activos[:2]
        s = t[i] + t[j]
        a, b = max(0, s-1), min(1, s)
        for extremo, prob in ((a, F(b-t[i], b-a)), (b, F(t[i]-a, b-a))):
            nuevo = list(t)
            nuevo[i], nuevo[j] = extremo, s-extremo
            for puntos, peso in seguir(tuple(nuevo)):
                yield puntos, prob * peso

    cuentas = 0
    for numeradores in product(range(1, 6), repeat=5):
        if sum(numeradores) % 6:
            continue
        inicial = tuple(F(x, 6) for x in numeradores)
        hojas = tuple(seguir(inicial))
        exigir(sum(p for _, p in hojas) == 1, "masa del redondeo")
        exigir(all(sum(v) == sum(inicial) for v, _ in hojas), "cuota")
        for i, m in enumerate(inicial):
            exigir(sum(p*v[i] for v, p in hojas) == m, "marginal", i)
            for j in range(i):
                exigir(sum(p*v[i]*v[j] for v, p in hojas) <= m*inicial[j],
                       "inclusión de parejas", i, j)
        cuentas += len(hojas)
    return cuentas


def potencias():
    """Cuentas en diezmilésimas del exponente, sin redondeo de potencias."""
    a, b, u, v, d, l = 5010, 5020, 3680, 3690, 576, 640
    k, h = 10000-b-v, 10000-a-u
    controles = [
        k == 1290, h == 1310, h * 3 + d * 2 == 5082,
        h * 3 + l + b-a == 4580,
        (3*v-10000) + 2*(2*b-10000) < 2*d,
        3*v-10000 + 3*(2*b-10000) < 1200,
        2*2490-l-3*h == 410, 700+2*h == 3320 < u, 700+3*h == 4630 < 10000-b,
    ]
    controles.extend((2*965-h-d-(2*b-10000) == 4,
                      2*k-2*965-l == 10, 2*250+h == 1810))
    for beta in (2490, 1290, 965):
        m = beta if beta == 2490 else 2*beta
        controles.extend((3*(b-beta) < 2*(10000-2*beta),
                          l < beta, 2*beta < b,
                          m <= 2*k, -m+h+d+2*b-10000 < 0))
    exigir(all(controles), "exponentes", controles)
    return len(controles)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        datos = testigo()
        ramas = repeticiones(datos, args.self_test)
        completa = transporte(datos, False)
        vecina = transporte(datos, True)
        red = cuadricula()
        muestras = palabras()
        redondeadas = redondeos()
        cotas = potencias()
    except Violacion as fallo:
        print("VIOLATION:", fallo)
        return 10
    print("CONTROL_OK B-300")
    print("filas", ramas, "transporte", completa, vecina)
    print("cuadrícula", red)
    print("palabras", muestras, "hojas", redondeadas, "exponentes", cotas)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
