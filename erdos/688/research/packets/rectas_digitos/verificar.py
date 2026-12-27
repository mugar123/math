#!/usr/bin/env python3
"""B-333. Controles de identidades. Solo biblioteca estándar de Python."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, isqrt, prod
from sys import argv


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def margenes():
    a, b, c, d = F(3, 4), F(99, 100), F(37, 100), F(42, 100)
    exigir((1 - d) * a > d > c, "franja")
    exigir((b - a) / b > F(1, 5), "capacidad")
    omega = (d - c) / (5 * d)
    serie = lambda t: sum(t ** i / factorial(i) for i in range(6))
    exigir(c * serie(F(1)) > 1, "anclaje")
    holgura = serie(1 + omega) - F(25, 9)
    exigir(holgura > 0, "objetivo")
    z = F(5, 4)
    log_z_inf = sum((-1) ** (i + 1) * (z - 1) ** i / i for i in range(1, 5))
    exigir(z * log_z_inf - z + 1 > F(1, 40), "momento de Omega")
    exigir(serie(F(7, 10)) > 2 and F(9, 10) - z * F(7, 10) == F(1, 40),
           "exponente de divisores")
    exigir(3 * (b - a) / (2 * (b + a)) > F(1, 5), "pendientes, margen de (23)")
    exigir(serie(F(1)) + F(7, 6 * factorial(6)) < F(68, 25), "cota superior de e")
    exigir(F(68, 25) * F(60, 59) < F(25, 9), "límite de la franja corta")
    return omega, holgura


def suma(u, v, q):
    return tuple((x + y) % q for x, y in zip(u, v))


def resta(u, v, q):
    return tuple((x - y) % q for x, y in zip(u, v))


def cifras(M, q, d, u, v, mutar):
    Q = q ** d
    I = range(1, M + 1)
    phi = {x: tuple(((u * x + v) % Q // q ** j) % q for j in range(d))
           for x in I}
    exigir(len(set(phi.values())) == M, "permutación")
    diferencias = defaultdict(set)
    for x, y in product(I, repeat=2):
        diferencias[resta(phi[x], phi[y], q)].add(x - y)
    exigir(max(map(len, diferencias.values())) <= 2 ** d, "lista de diferencias")

    cero = (0,) * d
    niveles = {(0, cero)}
    totales = []
    for m in range(1, 4):
        niveles = {(s + x, suma(h, y, q)) for s, h in niveles
                   for x, y in phi.items()}
        por_vector = defaultdict(list)
        for t, h in niveles:
            por_vector[h].append(t)
        V = {a - b for grupo in por_vector.values() for a, b in product(grupo, repeat=2)}
        # La inyección adversa olvida el primer acarreo al reconstruir (9).
        inicio = 1 if mutar else 0
        candidatas = {(q * sum(c * q ** j for j, c in enumerate(e, inicio))) % Q
                      for e in product(range(-m, m + 1), repeat=d - 1 - inicio)}
        for t in sorted(V):
            exigir((u * t) % Q in candidatas, "acarreo", q, d, m, t, (u * t) % Q)
        exigir(len(V) <= (2 * m + 1) ** d, "demasiados errores")
        if m > 1:
            totales.append(len(V))

    buenos = 0
    pruebas = 0
    if d == 2:
        for p in (29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71):
            if any(t != 0 and t % p == 0 for t in V):
                continue
            buenos += 1
            for z in (1, p // 2, p):
                fila = list(range(z, M + 1, p))
                S = {resta(phi[x], phi[z], q) for x in fila}
                pares = [suma(x, y, q) for x, y in product(S, repeat=2)]
                s = next(h for h in S if h != cero)
                omitido = resta(cero, s, q)
                exigir(omitido not in pares, "inverso en 2S", p, z)
                # Ortogonalidad de caracteres de F_q^2 en el punto omitido.
                cuentas = Counter()
                for w in pares:
                    dx, dy = resta(w, omitido, q)
                    cuentas.update((a * dx + b * dy) % q
                                   for a, b in product(range(q), repeat=2))
                exigir(len(cuentas) == q and set(cuentas.values()) == {q * len(pares)},
                       "ortogonalidad", p, z)
                pruebas += 1
        exigir(buenos > 0, "sin ensayos de (7)")
    return tuple(totales), buenos, pruebas


def rango(matriz, q):
    filas = [list(f) for f in matriz]
    pivote = 0
    for j in range(len(filas[0])):
        pos = next((k for k in range(pivote, len(filas)) if filas[k][j] % q), None)
        if pos is None:
            continue
        filas[pos], filas[pivote] = filas[pivote], filas[pos]
        mult = pow(filas[pivote][j], -1, q)
        filas[pivote] = [(x * mult) % q for x in filas[pivote]]
        for k in range(pivote + 1, len(filas)):
            factor = filas[k][j] % q
            if factor:
                filas[k] = [(x - factor * y) % q for x, y
                            in zip(filas[k], filas[pivote])]
        pivote += 1
        if pivote == len(filas):
            break
    return pivote


def propagacion():
    q = 7
    plano = {(x, y, (x + 2 * y) % q) for x, y in product(range(q), repeat=2)}
    A = {(x, y, z) for x, y, z in plano if x != y}
    r = Counter(resta(y, x, q) for x, y in product(A, repeat=2))
    fuertes = {h for h, n in r.items() if q * n > 2 * 2 * len(A)}
    exigir(fuertes == plano and A < plano, "traslados")
    exigir(sum(r.values()) == len(A) ** 2, "masa de intersecciones")

    def evaluacion(puntos, exponentes):
        return [[pow(x, a, q) * pow(y, b, q) * pow(z, c, q) % q
                 for a, b, c in exponentes] for x, y, z in puntos]

    s = 2
    pol = [ab for ab in product(range(s + 1), repeat=3) if sum(ab) <= s]
    base = rango(evaluacion(A, pol), q)
    exigir(base == rango(evaluacion(plano, pol), q), "propagación del núcleo")
    exigir(base == (s + 1) * (s + 2) // 2, "rango de plano")
    grados = list(product(range(q), repeat=3))
    total = rango(evaluacion(plano, grados), q)
    exigir(total == len(plano), "interpolación completa")
    for grado in (2, 4, 7):
        ancho = grado // 3 + 1
        cajas = defaultdict(list)
        for mon in grados:
            cajas[tuple(k // ancho for k in mon)].append(mon)
        bajo = rango(evaluacion(plano, [m for m in grados if sum(m) <= grado]), q)
        rangos = [rango(evaluacion(plano, mons), q) for mons in cajas.values()]
        exigir(max(rangos) <= bajo and sum(rangos) >= total, "rango por cajas", grado)
    return len(A), len(fuertes), base, total


def factores(n):
    resultado = Counter()
    d = 2
    while d * d <= n:
        while n % d == 0:
            resultado[d] += 1
            n //= d
        d += 1
    if n > 1:
        resultado[n] += 1
    return resultado


def divisores():
    N = 480
    fact = [Counter()] + [factores(j) for j in range(1, N + 1)]
    primos = [j for j in range(2, N + 1) if fact[j] == {j: 1}]
    z = F(5, 4)
    cuentas = 0
    for y in (3, 5, 11):
        omega = [sum(e for p, e in f.items() if p > y) for f in fact]
        liso = [all(p > y for p in f) for f in fact]
        g = [F(1, 2 ** t) for t in omega]
        g1 = [v if b else F(0) for v, b in zip(g, liso)]
        desarrollo = [F(0)] * (N + 1)
        for d in range(1, N + 1):
            if not liso[d]:
                continue
            coef = F(1)
            for e in fact[d].values():
                coef *= z ** e - z ** (e - 1)
            for j in range(d, N + 1, d):
                desarrollo[j] += coef
        exigir(desarrollo[1:] == [z ** t for t in omega[1:]], "expansión del momento", y)

        for v in (g, g1):
            # Igualdad previa a (19) coeficiente a coeficiente de log p.
            for p in primos:
                directo = sum(v[j] * fact[j][p] for j in range(p, N + 1, p))
                pesos = F(0)
                h = p
                while h <= N:
                    pesos += v[h] * sum(v[1:N // h + 1])
                    h *= p
                exigir(pesos == directo, "peso logarítmico", y, p)
                cuentas += 1
        # Dos órdenes de la suma sobre el divisor grande y el cofactor.
        for lo, hi in ((3, 11), (23, 47), (55, 85)):
            por_entero = sum(g[n] * sum(liso[e] for e in range(lo, hi + 1)
                                       if n % e == 0) for n in range(1, N + 1))
            por_factor = sum(g1[e] * sum(g[1:N // e + 1]) for e in range(lo, hi + 1))
            exigir(por_entero == por_factor, "ventana de divisores", y, lo, hi)
            exigir((por_factor > 0) == any(liso[lo:hi + 1]), "soporte de divisores", y)
    return cuentas


def rectas():
    q = 5
    nu = 2
    espacio = list(product(range(q), repeat=4))
    usados = set()
    direccion = {}
    for u in espacio:
        a, b, c, d = u
        imagen = (nu * b, a, nu * d, c)
        linea = [(t,) + tuple((s + t * y) % q for s, y in zip(imagen, u))
                 for t in range(q)]
        exigir(usados.isdisjoint(linea), "rectas secantes", u)
        usados.update(linea)
        for x, y in combinations(linea, 2):
            h = resta(y, x, q)
            v = tuple(k * pow(h[0], -1, q) % q for k in h[1:])
            exigir(v == u, "dirección", u, v)
        direccion[u] = linea
    exigir(len(usados) == q ** 5, "partición")

    etiquetas = iter(espacio)
    mapa = {}
    de_entero = defaultdict(set)
    pares = 0
    for p in (113, 127, 131, 137, 139, 149):
        fila = range(p, q ** 5 + 1, p)
        for j in range(len(fila) // q):
            u = next(etiquetas)
            bloque = fila[j * q:(j + 1) * q]
            for x, y in zip(bloque, direccion[u]):
                exigir(x not in mapa, "reutilización de entero", x)
                mapa[x] = y
            for x, y in product(bloque, repeat=2):
                if x != y:
                    de_entero[y - x].add(u)
                    h = resta(mapa[y], mapa[x], q)
                    exigir(h[0] and tuple(v * pow(h[0], -1, q) % q for v in h[1:]) == u,
                           "recuperación del bloque")
                    pares += 1
    exigir(pares == (q - 1) * len(mapa), "normalización", pares)
    exigir(len(set(mapa.values())) == len(mapa), "inyectividad")
    multiplicidad = max(map(len, de_entero.values()))
    exigir(multiplicidad > 1, "sin conflicto en las diferencias enteras")
    return len(usados), len(mapa), pares, multiplicidad


def pendientes(q):
    datos = ((226, 31), (226, 37), (1, 41), (1, 43))
    bloques = [{b + p * t: t for t in range(q)} for b, p in datos]
    ecuaciones = []
    indices = []
    sitios = []
    for i, j in combinations(range(len(bloques)), 2):
        for x in bloques[i].keys() & bloques[j].keys():
            f = [0] * 8
            f[2 * i:2 * i + 2] = [1, x]
            f[2 * j:2 * j + 2] = [-1, -x]
            ecuaciones.append(f)
            sitios.append(x)
            h = f.copy()
            h[2 * i + 1] = bloques[i][x]
            h[2 * j + 1] = -bloques[j][x]
            exigir(sum(h[2 * k] * b + h[2 * k + 1] * p for k, (b, p) in enumerate(datos))
                   == 0, "realización entera")
            indices.append(h)
    r = rango(ecuaciones, q)
    exigir(r == rango(indices, q), "cambio de coordenadas")
    iguales = 0
    for i, j in combinations(range(4), 2):
        fila = [0] * 8
        fila[2 * i + 1], fila[2 * j + 1] = 1, -1
        if rango(ecuaciones + [fila], q) == r:
            iguales += 1
    if q == 23:
        exigir(r == 6 and iguales == 6, "coincidencia completa", sitios)
        # Reducir en los índices conserva los parámetros distintos
        # incluso en la etiqueta cuya primera coordenada se hace constante.
        for b, p in datos:
            exigir(len({(b + p * t) % p for t in range(q)}) == 1, "abscisa fija")
            exigir(len({(b % p, t % p) for t in range(q)}) == q, "recta vertical")
            exigir(rango(indices, p) >= 5, "menores sobre el primo de la fila", p)
        # Menores de la matriz tras suprimir el primer intercepto.
        def det(a):
            if len(a) == 1:
                return a[0][0]
            return sum((-1) ** i * v * det([f[:i] + f[i + 1:] for f in a[1:]])
                       for i, v in enumerate(a[0]) if v)
        reducido = [f[1:] for f in indices]
        menores = [(-1) ** i * det([f[:i] + f[i + 1:] for f in reducido])
                   for i in range(7)]
        c, resto = divmod(menores[0], datos[0][1])
        exigir(c != 0 and resto == 0, "primitividad", menores)
        exigir(menores[::2] == [c * p for _, p in datos], "pendientes de menores", menores)
        exigir(max(map(abs, menores[::2])) <= factorial(6) * q ** 3, "cota de menores")
    else:
        exigir(r == 5 and iguales < 6, "deben quedar pendientes libres", sitios)
    return q, r, iguales


def grados():
    # Pendientes de dos funciones lineales por trozo y la identidad en (23).
    primos = (113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181)
    curvas = [(j, j * j) for j in range(11)] + [(0, 1), (1, 3)]
    sitios = [(p * t, u, v) for p, (u, v) in zip(primos, curvas)
              for t in range(1, 7)]
    exigir(len(sitios) == len({x for x, u, v in sitios}), "trozos no disjuntos")
    q = 1019
    monomios = [(0, 0, 0)]
    rangos = []
    for l in range(1, 6):
        exps = [(i, j) for i in range(l + 1) for j in range(l + 1 - i)]
        monomios.extend((l, i, j) for i, j in exps)
        r = rango([[u ** i * v ** j for i, j in exps] for u, v in curvas], q)
        # En la parábola aparecen todas las potencias hasta 2l.
        # Fuera de ella se multiplica por y-x^2.
        exigir(r == 2 * l + 1 + min(2, l * (l - 1) // 2), "rango de pendientes", l)
        rangos.append(r)
    matriz = [[x ** l * u ** i * v ** j for l, i, j in monomios]
              for x, u, v in sitios]
    total = rango(matriz, q)
    exigir(total == 1 + sum(rangos), "triangularidad de (23)", total)
    return tuple(rangos), total


def tangentes():
    # Triple aislado en F=z-y(x²-y²) y triples coplanarios en F=(x+1)z.
    puntos = range(-3, 5)
    direcciones = [(1, 0, 0), (1, 1, 0), (-1, 1, 0)]
    for a, b, c in direcciones:
        for t in puntos:
            x, y, z = t * a, t * b, t * c
            exigir(z == y * (x * x - y * y), "triple en cúbica")
    exigir(rango([[a * a, 2 * a * b, b * b] for a, b, _ in direcciones], 1019) == 3,
           "polarización en dos variables")

    def paralelos(a, b):
        return all(a[i] * b[j] == a[j] * b[i] for i, j in combinations(range(3), 2))

    for t in puntos:
        exigir(paralelos((0, -t * t, 1), (0, -2 * t, 0)) == (t == 0),
               "tangente variable", t)
        exigir(paralelos((0, 0, 1 + t), (0, 0, 1)), "tangente fija", t)
        # El gradiente del producto (x+1)z en (t,0,0) se obtiene
        # por las diferencias centradas exactas en estas direcciones.
        muestra = lambda x, y, z: (1 + x) * z
        base = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
        grad = tuple(F(muestra(t + i, j, k) - muestra(t - i, -j, -k), 2)
                     for i, j, k in base)
        exigir(grad == (0, 0, 1 + t) and (not any(grad)) == (t == -1), "singular")
        for a, b, c in direcciones:
            for w in puntos:
                exigir((1 + t + w * a) * (w * c) == 0, "triple en plano")

    # En la cuadrícula, cada terna de rectas con direcciones de los ejes
    # obliga a que se anule el gradiente de P(x)P(y), P(T)=prod(T-j).
    red = range(1, 6)
    pol = lambda t: prod(t - j for j in red)
    der = lambda t: sum(prod(t - j for j in red if j != i) for i in red)
    for x, y, z in product(red, repeat=3):
        exigir(pol(x) * der(y) == pol(y) * der(x) == 0, "gradiente del cruce")
        exigir(pol(0) * der(y) != 0, "recta no crítica")
    return len(puntos), len(red) ** 3


def cortes():
    # Cota de la partición de (29) con dos cuadrados y comprobación de signos.
    for h, m in ((1, 1), (2, 1), (3, 5), (11, 37), (100, 9900), (9999, 1)):
        n = h + m
        aux = (2 * n - min(h, m)) ** 2 * n - 4 * (h ** 3 + m ** 3)
        exigir(aux > 0 and aux * aux > 64 * (h * m) ** 3, "potencial de la partición")
        if h * h >= n:
            exigir((20 * min(h, m) - 1) ** 2 * n > m ** 2, "intersección con plano")
    for N in (1, 5, 144, 10 ** 6):
        D = isqrt(9 * N - 1) + 1
        exigir(comb(D + 3, 3) > N * (D + 1), "conteo de coeficientes")
        exigir(9 * D * D <= 169 * N, "coste de puntos triples")
    # Identidad aditiva de Phi, con marcas sobre sitios comunes a varias filas.
    clases = [[226, 288, 474], [226, 411, 818], [1, 288, 411], [1, 474, 818]]
    def union(indices):
        return set().union(*(set(clases[i]) for i in indices))
    def phi_sin_potencia(indices):
        return sum(len(clases[i]) - F(3, 4) * 5 for i in indices) - 7 * len(union(indices))
    for izq in ({0}, {0, 1}, {0, 2, 3}):
        der = set(range(4)) - izq
        coste = 7 * len(union(izq) & union(der))
        exigir(phi_sin_potencia(range(4)) == phi_sin_potencia(izq)
               + phi_sin_potencia(der) + coste, "signo del solapamiento")
    # Coste adicional de (31), elevado a la exponencial para evitar redondear.
    longitudes = (7, 9, 15, 11)
    total = sum(longitudes)
    for indices in ({0}, {2}, {0, 3}, {0, 1, 3}):
        a = sum(longitudes[i] for i in indices)
        b = total - a
        exigir(total ** total >= a ** a * b ** b * len(longitudes) ** min(longitudes),
               "bonificación del corte", indices)
    return "OK"


def main():
    exigir(argv[1:] in ([], ["--self-test"]), "argumentos")
    mutar = bool(argv[1:])
    a = margenes()
    b = cifras(113, 5, 3, 37, -11, mutar)
    c = cifras(283, 17, 2, 53, -11, mutar)
    print("CONTROL_OK", "márgenes", *a, "acarreos", b, c,
          "rango", propagacion(), "pesos", divisores(), "rectas", rectas(),
          "pendientes", pendientes(17), pendientes(23), "grados", grados(),
          "tangentes", tangentes(), "cortes", cortes())


if __name__ == "__main__":
    main()
