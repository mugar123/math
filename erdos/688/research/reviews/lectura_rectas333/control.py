#!/usr/bin/env python3
"""B-333. Pruebas independientes de los argumentos locales, en aritmética exacta."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, gcd, isqrt, prod
from sys import argv


class Fallo(Exception):
    pass


def exigir(condicion, causa):
    if not condicion:
        raise Fallo(causa)


def primo(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def incorporar(base, vector, q=0):
    """Base escalonada por orden de entrada sobre Q o el cuerpo primo."""
    v = [x % q for x in vector] if q else list(map(F, vector))
    for j, fila in base.items():
        if v[j]:
            v = [x - v[j] * y for x, y in zip(v, fila, strict=True)]
            if q:
                v = [x % q for x in v]
    for j, pivote in enumerate(v):
        if pivote:
            base[j] = ([x * pow(pivote, -1, q) % q for x in v] if q
                       else [x / pivote for x in v])
            return True
    return False


def nucleo(matriz, ancho, q=0):
    base = {}
    for fila in matriz:
        exigir(len(fila) == ancho, "ancho")
        incorporar(base, fila, q)
    for k in range(ancho):
        if k not in base:
            v = [0] * ancho
            v[k] = 1
            for j, fila in reversed(base.items()):
                z = -sum(x * y for x, y in zip(v, fila, strict=True))
                v[j] = z % q if q else z
            yield v


def traslado(error):
    # Banda del ejemplo de §1. Se usan todas las filas auxiliares de cada anclaje.
    n = 32768
    anclas = [r for r in range(2, 100) if primo(r) and n**37 < r**100 <= n**42]
    listas = {}
    for r in anclas:
        s = r if r % 4 == 1 else 1
        fila = range(s, n + 1, r)
        m = len(fila)
        banda = [p for p in range(2, m + 1)
                 if primo(p) and p**4 > m**3 and p**100 <= m**99]
        exigir(banda and min(banda) > max(anclas), "orden de anclas")
        listas[r] = fila, banda
    clases = {p: (p // 2 if p % 3 == 1 else 0)
              for _, banda in listas.values() for p in banda}
    previos = {x for p, z in clases.items() for x in range(z or p, n + 1, p)}
    total = sum(len(range(z or p, n + 1, p)) for p, z in clases.items())
    ocupados = set(previos)
    perdida = total - len(ocupados)
    descuento = 0
    for r, (fila, banda) in listas.items():
        aciertos = {i for i, x in enumerate(fila, 1)
                    if any((x - clases[p]) % p == 0 for p in banda)}
        origen = 0 if error == "índice" else 1
        calculo = {i for p in banda for i in
                   range(1 + ((clases[p] - fila.start) * pow(r, -1, p) + origen - 1) % p,
                         len(fila) + 1, p)}
        exigir(aciertos == calculo, "índice")
        descuento += len(calculo)
        perdida += len(ocupados.intersection(fila))
        ocupados.update(fila)
        total += len(fila)
    exigir(0 < descuento <= perdida == total - len(ocupados), "exceso")
    serie = lambda x: sum(F(x)**j / factorial(j) for j in range(6))
    exigir(37 * serie(1) > 100 and serie(F(43, 42)) > F(25, 9), "margen")
    exigir((serie(1) + F(7, 6 * factorial(6))) * F(60, 59) < F(25, 9), "franja")
    return len(anclas), descuento, perdida


M = 149
P = (19, 23, 37, 53, 29, 31)
C = (1, 20, 1, 43, 10, 10)
X = [set(range(c, M + 1, p)) for p, c in zip(P, C)]
E = [(i, j, x) for i, j in combinations(range(len(P)), 2) for x in X[i] & X[j]]


def cartas(error):
    # V_2 por fibras de diferencias. El segundo mapa hace excepcional al 19.
    datos = []
    for u in (1, pow(19, -1, 169)):
        phi = {x: divmod(u * (x - 1) % 169, 13) for x in range(1, M + 1)}
        fibras = defaultdict(set)
        for x, (a, b) in phi.items():
            for y, (c, d) in phi.items():
                fibras[(a - c) % 13, (b - d) % 13].add(x - y)
        v = {i - j for l in fibras.values() for i in l for j in l}
        exigir(len(v) <= 25 and all(t % 13 == 0 for t in v), "errores de cifras")
        pruebas = 0
        for p in range(2, M):
            if not primo(p) or p**12 <= M**7 or p**5 > M**4:
                continue
            radio = M if error == "excepción" else 2*M
            excepcional = any(t % p == 0 and 0 < abs(t) <= radio for t in v)
            for z in range(1, p + 1):
                a, b = phi[z]
                s = {((phi[x][0] - a) % 13, (phi[x][1] - b) % 13)
                     for x in range(z, M + 1, p)}
                if any((i or j) and (-i % 13, -j % 13) in s for i, j in s):
                    exigir(excepcional, "excepción")
                    pruebas += 1
        datos.append((len(v), pruebas))
    exigir(datos == [(9, 0), (11, 7)], "dos mapas")

    # En F_25^4, H=F_5^3 x {0}, A=H sin el origen. L=625/124 por (3).
    h = list(product(range(5), repeat=3))
    a = h[1:]
    r = Counter(tuple((x - y) % 5 for x, y in zip(u, v)) for u in a for v in a)
    fuertes = {d for d in r if r[d] > 3 * 25}
    exigir(fuertes == set(h) and min(r.values()) == 123, "solapamientos")
    # El tamaño cambia si se toman combinaciones sobre todo el cuerpo.
    escala = 25 if error == "escalares" else 5
    exigir(len(fuertes) == escala**3, "escalares")
    bajos = [e for e in product(range(4), repeat=4) if sum(e) <= 3]
    base = {}
    for p in a:
        incorporar(base, [prod(x**j for x, j in zip(p + (0,), e)) for e in bajos], 5)
    exigir(len(base) == 20 and not incorporar(base, [int(not sum(e)) for e in bajos], 5),
           "propagación en la extensión")
    return datos, len(fuertes), len(base)


def divisores(error):
    z = F(5, 4)
    log_inf = sum((-1)**(j - 1) * (z - 1)**j / j for j in range(1, 5))
    exigir(z * log_inf - z + 1 > F(1, 40), "cola multiplicativa")
    exigir(sum(F(7, 10)**j / factorial(j) for j in range(5)) > 2
           and F(9, 10) - z * F(7, 10) == F(1, 40), "potencia de la ventana")
    # Solo el paso local de §5.2, con M^theta=32 y M^s=2.
    cuentas = 0
    for n in (64, 117, 200, 409, 1024):
        for k in range(16, 65):
            for r in range(1, (n - 1) // (k - 1) + 1):
                for l in range(1, k):
                    m = r * l
                    if 2 * m >= n:
                        d = r if error == "divisor" else l
                        exigir(m % d == 0 and k <= 4 * d and 4 <= d <= 256, "divisor")
                        cuentas += 1
    return cuentas


def bloques(error):
    # Dos bloques del 31 tienen las mismas diferencias enteras en M=3^5.
    q = 3
    nu = 1 if error == "cuadrado" else 2
    puntos, direccion = set(), {}
    for u in product(range(q), repeat=4):
        a, b, c, d = u
        imagen = (nu*b, a, nu*d, c)
        linea = [(t,) + tuple((y + t*x) % q for x, y in zip(u, imagen))
                 for t in range(q)]
        exigir(puntos.isdisjoint(linea), "cuadrado")
        puntos.update(linea)
        for v, w in product(linea, repeat=2):
            if v != w:
                h = tuple((x-y) % q for x, y in zip(v, w))
                exigir(direccion.setdefault(h, u) == u, "direcciones de bloques")
    fila = list(range(31, q**5 + 1, 31))
    diferencias = [{x-y for x in b for y in b if x != y} for b in (fila[:q], fila[q:2*q])]
    exigir(diferencias[0] == diferencias[1] and len(diferencias[0]) == 2*(q-1),
           "diferencias enteras")
    exigir(len(puntos) == q**5 and len(direccion) == (q-1)*q**4, "partición")
    return len(puntos), len(direccion), len(diferencias[0])


def matriz(aristas, indices, ancho=12):
    for i, j, x in aristas:
        fila = [0] * ancho
        for k, signo in ((i, 1), (j, -1)):
            t = x
            if indices:
                t, resto = divmod(x - C[k], P[k])
                exigir(resto == 0 and 0 <= t < len(X[k]), "sitio entero")
            fila[2*k:2*k + 2] = [signo, signo * t]
        yield fila


def menores(filas):
    # Todos los menores máximos por producto exterior de las filas.
    coef = {(): 1}
    for fila in filas:
        nuevos = Counter()
        for j, a in enumerate(fila):
            if a:
                for s, d in coef.items():
                    if d and j not in s:
                        signo = (-1)**sum(i > j for i in s)
                        nuevos[tuple(sorted(s + (j,)))] += signo * a * d
        coef = nuevos
    return coef


def determinantes(error):
    exigir(all(primo(p) and p**12 > M**7 and p**5 <= M**4 for p in P), "primos")
    exigir(len(E) == len(set(x for _, _, x in E)) == 9, "aristas")
    exigir(P[0]**2 > 16 * len(X) and P[0] > max(map(len, X)), "umbral modular")
    filas = list(matriz(E, error != "abscisa"))
    divisores = [gcd(*menores(a).values()) for a in (filas, matriz(E, False))]
    exigir(divisores == [1, prod(P[:4])], "abscisa")
    for q in P:
        exigir(len(list(nucleo(filas, 12, q))) == 3, "rango por etiqueta")
    # Subfamilia rígida de cuatro filas. Se quita el primer intercepto.
    k4 = [r[1:8] for r in matriz([e for e in E if e[1] < 4], True)]
    menores_k4 = menores(k4)
    v = [(-1)**j * menores_k4[tuple(i for i in range(7) if i != j)] for j in range(7)]
    esperado = [P[0]] + [x for i in range(1, 4) for x in (C[i] - C[0], P[i])]
    exigir(v == esperado or v == [-x for x in esperado], "primitividad")
    for i in range(4):
        exigir(all(d % P[i] == 0 for s, d in menores_k4.items() if 2*i not in s),
               "división del menor")
    # Certificado de igualdad B_0 = B_1 en las filas 0 a 3, escrito por aristas.
    d = [r[:8] for r in matriz([e for e in E if e[1] < 4], False)]
    d.append([0, -1, 0, 1, 0, 0, 0, 0])
    pesos, = nucleo(zip(*d), 7)
    exigir(pesos[-1] == 1 and all(pesos), "certificado")
    exigir(all(sum(a * b for a, b in zip(pesos, col)) == 0 for col in zip(*d)),
           "momentos del certificado")
    residual, = nucleo(zip(*d), 7, P[0])
    exigir(residual[-1] == 0, "certificado en característica propia")
    return divisores, tuple(v)


def proyecciones(error):
    q = P[0]
    resultados = []
    for z in (10, 112):
        aristas = [e for e in E if e[2] != z]
        filas = list(matriz(aristas, True))
        base = {}
        soluciones = [[1, 0] * len(P), [x for par in zip(C, P) for x in par]]
        for v in soluciones:
            exigir(incorporar(base, v, q), "coordenadas iniciales")
        for v in nucleo(filas, 12, q):
            if incorporar(base, v, q):
                soluciones.append(v)
        exigir(len(soluciones) == 4, "dimensión después del borrado")

        def punto(i, t):
            return tuple((v[2*i] + t * v[2*i+1]) % q for v in soluciones[1:])

        lineas = [frozenset(punto(i, t) for t in range(q)) for i in range(len(P))]
        exigir(len(lineas[0]) == (1 if z == 10 else q)
               and len({p[0] for p in lineas[0]}) == 1, "característica propia")
        marcas = set()
        for i, j, x in aristas:
            a = punto(i, (x - C[i]) // P[i])
            b = punto(j, (x - C[j]) // P[j])
            exigir(a == b, "compatibilidad")
            marcas.update(((i, x, a), (j, x, b)))
        restantes = [(lineas[i], x, a) for i, x, a in marcas if len(lineas[i]) > 1]
        coste = len(marcas) - len(restantes)
        exigir(coste <= len(P) - 1, "fila puntual")
        limite = sum(comb(r, 2) for r in Counter(lineas).values())
        locales = len({(l, a if error == "fusión" else x) for l, x, a in restantes})
        globales = len({(l, a) for l, x, a in restantes})
        exigir(len(restantes) - locales <= limite, "fusión")
        if z == 10:
            exigir(lineas[1] == lineas[2] == lineas[3] and
                   len(restantes) - globales > limite, "choques entre sitios")
        resultados.append((len(lineas[0]), coste, len(restantes), locales, globales))
    return resultados


def productos(error):
    # La fila del 53, por sí sola, tiene exactamente tres sitios.
    evaluar_productos(error, [X[3]], [])
    return evaluar_productos(error, X, E)


def evaluar_productos(error, filas, contactos):
    union = sorted(set.union(*filas))
    # Elección de productos independientes por sus pendientes. Segunda prueba en U.
    evaluaciones = {}
    incorporar(evaluaciones, [1] * len(union))
    rangos = []
    for l in range(1, 1 + max(map(len, filas))):
        activas = {i for i, x in enumerate(filas) if len(x) > l - int(error == "longitud")}
        aristas = [e for e in contactos if e[0] in activas and e[1] in activas]
        formas = []
        ancho = 2 * len(filas)
        for v in nucleo(matriz(aristas, False, ancho), ancho):
            b = tuple(v[2*i + 1] if i in activas else 0 for i in range(len(filas)))
            valores = {x: v[2*i] + x * v[2*i+1] for i in activas for x in filas[i]}
            if any(b):
                formas.append((b, [valores.get(x, 0) for x in union]))
        nivel = [([1] * len(filas), [1] * len(union))]
        for _ in range(l):
            base, nuevos = {}, []
            for (p, f), (r, g) in product(nivel, formas):
                br = [a * b for a, b in zip(p, r)]
                if incorporar(base, br):
                    nuevos.append((br, [a * b for a, b in zip(f, g)]))
            nivel = nuevos
        rangos.append(len(nivel))
        for _, vector in nivel:
            exigir(incorporar(evaluaciones, vector), "longitud")
    exigir(1 + sum(rangos) == len(evaluaciones) <= len(union), "triangularidad")
    return rangos, len(evaluaciones), len(union)


def poda(error):
    # A las cuatro primeras filas se añaden tres etiquetas de una marca.
    sitios = {x: [i, j] for i, j, x in E if j < 4}
    sitios[20].append(4)
    sitios[112] += [5, 6]

    def pendientes(marcas):
        filas = []
        for x, grupo in marcas.items():
            i = grupo[0]
            for j in grupo[1:]:
                v = [0] * 14
                v[2*i:2*i+2] = [1, x]
                v[2*j:2*j+2] = [-1, -x]
                filas.append(v)
        soluciones = list(nucleo(filas, 14))
        return [[v[2*i+1] for v in soluciones] for i in range(7)]

    def rango(formas, grupo):
        base = {}
        for i in grupo:
            incorporar(base, formas[i])
        return len(base)

    inicial = pendientes(sitios)
    exigir(rango(inicial, sitios[20]) == 2 and rango(inicial, sitios[112]) == 3,
           "rango inicial")
    for i in (1, 2):
        exigir(rango(inicial, sitios[112]) == 3, "rango de la cola")
        sitios[112].remove(i)
    final = pendientes(sitios)
    usar = final if error == "espacio" else inicial
    exigir(max(rango(usar, grupo) for grupo in sitios.values()) == 2, "espacio")
    exigir(rango(final, sitios[20]) == 3, "ampliación del núcleo")
    return rango(inicial, sitios[20]), rango(final, sitios[20])


def hessiano(error):
    # F_5. G=(1,2,0) es isótropo. Su plano ortogonal tiene base G, (0,0,1).
    q = 5
    hist = Counter()
    for a, b, c, d, e, f in product(range(q), repeat=6):
        # Matriz simétrica por triángulo superior. Se calcula H G.
        u, v, w = (a + 2*b) % q, (b + 2*d) % q, (c + 2*e) % q
        a0 = (u + 2*v) % q
        ceros = int(f == 0) + sum((a0 + 2*t*w + t*t*f) % q == 0 for t in range(q))
        hist[ceros] += 1
        if a0 == 0 and ceros >= (2 if error == "dos rectas" else 3):
            exigir((v - 2*u) % q == 0 and w == 0, "dos rectas")
    exigir(hist[6] == q**3 and hist[2] == 15 * (q-1) * q**3, "formas binarias")
    return tuple(sorted(hist.items()))


def cocientes(error):
    # Una sola representación de cada clase proyectiva de polinomios de grado <=3.
    pols = [a for a in product(range(5), repeat=4) if next((x for x in a if x), 0) == 1]
    if error == "grado":
        pols.append((0, 0, 0, 0, 0, 1))  # t^5
    pares = 0
    for a, b in combinations(pols, 2):
        w = [0] * (len(a) + len(b))
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                w[i+j] += (j-i) * x * y
        exigir(any(x % 5 for x in w), "grado")
        pares += 1
    return pares


def cortes(error):
    cuentas = 0
    for n in range(2, 201):
        d = 1 + isqrt(9*n - 1)
        exigir(comb(d+3, 3) > n*(d+1) and 9*d*d <= 169*n, "interpolación")
        for h in range(1, n):
            m, r = n-h, min(h, n-h)
            # Dos cuadrados con signo para (29).
            a = 2*n - r * (2 if error == "corte" else 1)
            resto = a*a*n - 4*(h**3 + m**3)
            exigir(resto > 0 and resto**2 > 64*(h*m)**3, "corte")
            if h*h >= n:
                exigir((20*r-1)**2*n > m*m, "exterior")
            cuentas += 1
    for n in range(2, 25):
        longitudes = [3 + (i*i % 7) for i in range(n)]
        t = sum(longitudes)
        k = min(longitudes)
        for s in range(k, t-k+1):
            # La mutación cobra dos veces la ganancia de entropía.
            exponente = k * (2 if error == "entropía" else 1)
            exigir(t**t >= n**exponente * s**s * (t-s)**(t-s), "entropía")
    return cuentas


PRUEBAS = ((traslado, ("índice",)), (cartas, ("excepción", "escalares")),
           (divisores, ("divisor",)), (bloques, ("cuadrado",)),
           (determinantes, ("abscisa",)),
           (proyecciones, ("fusión",)), (productos, ("longitud",)),
           (poda, ("espacio",)), (hessiano, ("dos rectas",)), (cocientes, ("grado",)),
           (cortes, ("corte", "entropía")))


def main():
    if argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("Uso: control.py [--self-test]")
    try:
        datos = [f("") for f, _ in PRUEBAS]
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    if len(argv) == 1:
        print("CONTROL_OK", *datos)
        return 0
    detectadas = []
    for prueba, cambios in PRUEBAS:
        for cambio in cambios:
            try:
                prueba(cambio)
            except Fallo as error:
                if str(error) != cambio:
                    raise
                detectadas.append(cambio)
            else:
                raise RuntimeError("Mutación no detectada: " + cambio)
    print("VIOLATION:", ", ".join(detectadas))
    return 10


if __name__ == "__main__":
    raise SystemExit(main())
