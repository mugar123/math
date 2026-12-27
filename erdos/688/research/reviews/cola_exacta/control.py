"""B-209. Controles finitos independientes. Python 3, biblioteca estándar."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm, prod
import sys


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION", *datos, file=sys.stderr)
        raise SystemExit(10)


def primos(n):
    return [p for p in range(2, n + 1) if all(p % i for i in range(2, isqrt(p) + 1))]


def clases(xs, p):
    filas = [0] * p
    for i, x in enumerate(xs):
        filas[x % p] |= 1 << i
    return filas


def histograma(xs, ps):
    # La clave es el conjunto aún sin tocar. Agrupar también las clases vacías.
    estados = Counter({(1 << len(xs)) - 1: 1})
    for p in ps:
        opc = Counter(clases(xs, p))
        sig = Counter()
        for h, n in estados.items():
            for e, v in opc.items():
                sig[h & ~e] += n * v
        estados = sig
    hist = Counter()
    for h, n in estados.items():
        hist[h.bit_count()] += n
    exigir(sum(hist.values()) == prod(ps), "faltan palabras", xs, ps)
    return hist


def bloques(xs, ps, centro=None):
    # Puntos ya atribuidos. Se retiene el máximo beneficio con ese conjunto.
    estados = {0: 0}
    for p in ps:
        sig = estados.copy()
        for a, e in enumerate(clases(xs, p)):
            b = e
            while b:
                gan = b.bit_count() - 1
                if gan > 0:
                    for m, g in estados.items():
                        if not (b & m):
                            sig[m | b] = max(sig.get(m | b, 0), g + gan)
                if centro is not None and (centro - a) % p == 0:
                    break
                b = (b - 1) & e
        estados = sig
    return max(estados.values())


def contrastar(xs, ps, centro=None):
    hist = histograma(xs, ps)
    libre = bloques(xs, ps)
    exigir(min(hist) == max(0, len(xs) - len(ps) - libre), "beneficio", xs, ps)
    if centro is not None:
        exigir(libre == bloques(xs, ps, centro), "extensión del centro", xs, ps, centro)
    # Promedios sobre subconjuntos, luego inversión triangular por grados.
    evitan = [0] * (len(xs) + 1)
    for k in range(len(evitan)):
        evitan[k] = sum(prod(p - len({x % p for x in t}) for p in ps)
                        for t in combinations(xs, k))
    for k in reversed(range(len(evitan))):
        exigir(evitan[k] == hist[k], "histograma", xs, ps, k)
        for j in range(k):
            evitan[j] -= comb(k, j) * evitan[k]
    return hist


def decisiones():
    casos = 0
    for n in range(2, 14):
        for y in range(1, n + 1):
            xs = tuple(range(1, n + 1))
            contrastar(xs, [p for p in primos(n) if p > y])
            casos += 1
    for n in (25, 27, 35, 49):
        for r, s in ((0, 1), (1, 2), (2, 3), (1, 1)):
            ps = [p for p in primos(n) if p**s > n**r]
            xs = sorted({1, 2, n // 2, n - 1, n} | {1 + p for p in ps if p < n // 2})
            contrastar(xs, ps)
            casos += 1
    xs = (1, 2, 7, 20, 23, 24, 25, 26, 29, 30, 63, 74, 80, 81)
    hist = contrastar(xs, [p for p in primos(81) if 2 * p > 81])
    exigir(hist[0] == 0 and hist[1] == 221760, "ejemplo 81", hist[0], hist[1])
    print("histogramas", casos + 1, "n81", hist[1])


def vand(xs):
    return prod((v - u)**2 for u, v in combinations(xs, 2))


def polarizacion(mutacion):
    # (6) en un solo monomio. Nodos simétricos, signo y factores por separado.
    casos = 0
    for d in range(2, 6):
        nodos = tuple(range(1 - d, d - int(mutacion)))
        acumulado = Counter()
        for base in combinations(nodos, d):
            for k in range(1, d + 1):
                for sub in combinations(base, k):
                    acumulado[sub] += (-1)**(d - k) * vand(base)
        for xs in (tuple(range(15, 15 + d)), (17,) * d,
                   tuple((-7)**i for i in range(d)), tuple(range(d))):
            cardinal = {(x, i): prod(F(x - j, i - j) for j in nodos if i != j)
                        for x in xs for i in nodos}
            resultado = sum(c * prod(sum(cardinal[x, i] for i in sub) for x in xs)
                            for sub, c in acumulado.items())
            exigir(resultado == vand(xs), "nodos", len(nodos), "grado", d, xs,
                   "obtenido", resultado, "esperado", vand(xs))
            casos += 1
    print("polarizaciones", casos)


def colisiones():
    total = 0
    for n in (8, 24, 35, 44, 49, 56, 83, 91, 126, 181, 232):
        xs = tuple(range(1, n + 1))
        ps = [p for p in primos(n - 1) if p > isqrt(n)]
        filas = {p: clases(xs, p) for p in ps}
        largas = {p: [e for e in f if e.bit_count() == (n - 1) // p + 1]
                  for p, f in filas.items()}
        for p in ps:
            k = (n - 1) // p
            r = len(largas[p])
            exigir(r == n - k * p, "inicios", n, p)
            union = sum(largas[p])
            for q in ps:
                if q == p or len(largas[q]) > r:
                    continue
                j = (n - 1) // q
                for e in filas[q]:
                    # Dos intersecciones en una misma fila son imposibles sobre la raíz.
                    impactos = (e & union).bit_count()
                    exigir(impactos * p <= 4 * j * r + 2 * gcd(k, j) * p, "(15)", n, p, q)
                    total += 1
    exigir(min(histograma(range(1, 9), (3, 7))) == 4, "pérdida en 8")
    print("bloqueos", total)


def reponderar():
    # Dos transiciones. Se conserva una rama de la primera para observar S_p != 1.
    n = 29
    activos = [7, 11, 13, 17]
    pendientes = [19]
    etiquetas = activos + pendientes
    filas = {p: clases(range(1, n + 1), p) for p in etiquetas}
    pesos = {(p, e): F(2 * i + 1, p * p)
             for p in etiquetas for i, e in enumerate(filas[p])}
    ocupados = 0
    cuentas = 0
    for paso in range(2):
        m = len(activos)
        suma = {p: sum(v for (q, _), v in pesos.items() if q == p) for p in etiquetas}
        exigir((paso == 0) == all(v == 1 for v in suma.values()), "normalización", paso)
        prob = {(p, e): w / (m * suma[p]) for (p, e), w in pesos.items() if p in activos}
        nuevos = {}
        for (q, f), w in pesos.items():
            denom = m - int(q in activos)
            # Calcular el riesgo por puntos y comprobar por ramas sin usar la partición.
            riesgo = sum((x & f).bit_count() * v for (p, x), v in prob.items()
                         if p != q) * m / denom
            vivo = sum(v for (p, x), v in prob.items() if p != q and x & f == 0)
            exigir(riesgo < 1 and vivo == F(denom, m) * (1 - riesgo), "riesgo", q, f)
            nuevos[q, f] = F((w / (1 - riesgo)) * n**6 // 1, n**6)
        for grupo in (activos, pendientes):
            escala = F(m, m - 1) if grupo == activos else 1
            for i in range(n):
                b = 1 << i
                if b & ocupados:
                    continue
                actuales = [(q, f) for q, f in nuevos if q in grupo and b & f]
                z = sum(pesos[e] for e in actuales)
                golpe = sum(v for (p, x), v in prob.items() if x & b)
                media = sum(v * (z if x & b else escala * sum(
                    nuevos[q, f] for q, f in actuales if p != q and not x & f))
                            for (p, x), v in prob.items())
                exigir(0 <= z * (1 + golpe) - media <= F(len(grupo), n**6),
                       "congelación", paso, b)
                cuentas += 1
        a, t = max(prob, key=prob.get)
        activos.remove(a)
        etiquetas.remove(a)
        pesos = {(p, e): w for (p, e), w in nuevos.items() if p != a and not t & e}
        ocupados |= t
    print("grados tras redondeo", cuentas)


def mayor_factor(d):
    ultimo = 1
    while d > 1:
        ultimo = next(k for k in range(2, d + 1) if d % k == 0)
        d //= ultimo
    return ultimo


def centros():
    casos = pruebas = especiales = 0
    for n in (8, 11, 12, 16, 25, 30, 43, 61):
        ps = primos(n)
        factor = [mayor_factor(d) for d in range(n + 1)]
        for y in range(1, n + 1):
            for j in (1, F(3, 2), 2, F(7, 3), 3, F(9, 2), 5, F(n, y)):
                if j > y or j * y > n:
                    continue
                pre = [p for p in ps if y < p and p * j <= n]
                libres = [p for p in ps if p * j > n]
                for b in range(n + 1):
                    hp = [x for x in range(1, n + 1) if all((x-b) % p for p in pre)]
                    esperados = [x for x in range(1, n + 1)
                                 if x != b and factor[abs(x-b)] <= y]
                    for p in libres:
                        esperados.extend(range(b - p, 0, -p))
                        esperados.extend(range(b + p, n + 1, p))
                    if b > 0 and not pre:
                        esperados.append(b)
                    exigir(sorted(esperados) == hp, "partición", n, b, j, y)
                    casos += 1
    for n in (161, 202, 389, 400):
        b = (n + 1) // 2
        for m in (4, 6, 12):
            d = n // (4 * m)
            ventana = ((1 << (2 * d + 1)) - 1) << (b - d - 1)
            for p in primos(n):
                filas = clases(range(1, n + 1), p)
                c = max(f.bit_count() for f in filas)
                esp = 3 <= c < m and c % 2 == 1 and n - (c - 1) * p <= 2 * d - 2
                especiales += esp
                tope = c - 2 * (d // p) - int(esp)
                exigir(max((f & ~ventana).bit_count() for f in filas) <= tope,
                       "fuera de la ventana", n, p, m)
                pruebas += 1
    exigir(especiales > 0, "ningún caso especial")
    print("centros", casos, "cotas de ventana", pruebas, "especiales", especiales)


def perfil():
    tests = 0
    for n in (71, 84, 191):
        for j in (2, 4, 7):
            for union in (((0, n),), ((0, 7), (15, 21), (40, n)), ((2, 18), (18, 30))):
                def admite(x):
                    return any(a < x < b for a, b in union)
                xs = [x for x in range(1, n + 1) if admite(x)]
                for p in primos(n):
                    if p * j <= n:
                        continue
                    # Extremos enteros. Cada celda abierta contiene un semientero.
                    geom = max(sum(admite(F(2 * (z + i * p) + 1, 2)) for i in range(j))
                               for z in range(p))
                    real = max(e.bit_count() for e in clases(xs, p))
                    exigir(real <= geom, "soporte", n, p, j, union)
                    exigir(real == geom or len(union) > 1 or n % p in (0, 1),
                           "fila completa", n, p)
                    tests += 1
    n = 3011
    banda = [p for p in primos(n) if 4 * p > 3 * n]
    ancho = 2 * len(banda) + 1
    usados = set()
    for p in reversed(banda):
        if p > n - ancho:
            continue
        x = next((t for t in range(n, n - ancho, -1) if {t, t - p}.isdisjoint(usados)), 0)
        exigir(1 <= x - p <= n // 2 and x > n - ancho, "doble impacto", p, x)
        usados.update([x, x-p])
    print("perfiles", tests, "parejas exteriores", len(usados) // 2)


def certificado_16():
    xs = tuple(x for x in range(1, 17) if x % 5)
    ps = (7, 11, 13)
    # Certificados primal y dual en unidades de 1/3.
    masas = {(7, (2, 9, 16)): 2, (7, (4, 11)): 1, (11, (1, 12)): 1,
             (11, (2, 13)): 1, (11, (3, 14)): 1, (13, (1, 14)): 2, (13, (3, 16)): 1}
    vx = Counter({1: 1, 2: 1, 14: 1, 16: 2})
    tp = {7: 3, 11: 2, 13: 1}
    for p, fila in masas:
        exigir(p in ps and set(fila) <= set(xs) and len({x % p for x in fila}) == 1,
               "primal", p, fila)
    for p in ps:
        exigir(sum(z for (q, f), z in masas.items() if q == p) == 3, "etiqueta", p)
        for a in range(p):
            # Con v_x <= 1 el caso más exigente incluye toda la fila.
            exigir(sum(3 - vx[x] for x in xs if x % p == a) <= tp[p] + 3, "dual", a, p)
    for x in xs:
        exigir(sum(z for (q, f), z in masas.items() if x in f) <= 3, "punto", x)
    exigir(sum(z * (len(f)-1) for (q, f), z in masas.items())
           == sum(vx.values()) + sum(tp.values()) == 11, "dualidad")
    falta = len(xs) - len(ps) - F(11, 3)
    entero = min(contrastar(xs, ps, 0))
    exigir(falta == F(19, 3) and entero == 7, "frontera 16")
    print("n16 déficit", falta, "entero", entero)


def retiros():
    n, b, j = 59, 30, 5
    primas = primos(n)
    pre = [p for p in primas if j < p and p * j <= n]
    t = [p for p in primas if p * j > n]
    h = [x for x in range(1, n + 1) if all((x-b) % p for p in pre)]
    op = {p: [x for x in h if (x-b) % p == 0] for p in t}
    # Representar el vértice del activo p por -p.
    dueno = {x: p for p in t for x in [-p] + op[p]}
    a = {13: F(1, 2), 17: F(1, 3), 19: F(2, 3), 23: F(1, 2), 29: F(2, 5)}
    exigir(set(a) == {p for p in t if len(op[p]) >= 2}, "titulares")
    elecciones = {13: [1, 7], 17: [4, 5, 11], 19: [4, 17, 13],
                  23: [1, 3, 10], 29: [11, 14, 20]}
    filas = [(-p,) + tuple(x for x in h if x % p == r) for p in elecciones for r in elecciones[p]]
    tags = {f: {dueno[x] for x in f if x in dueno} for f in filas}
    vertices = sorted(set().union(*filas))
    w = F(1, 10)
    for f in filas:
        exigir(len(f) >= 3 and len(tags[f]) == sum(x in dueno for x in f), "etiqueta doble", f)
    d = {v: w * sum(v in f for f in filas) for v in vertices}
    exigir(all(d[v] <= a.get(dueno.get(v), 1) for v in vertices), "cargas antes del retiro")
    esperado = sum((1-a[p]) * (len(op[p])-1) for p in a) + w * sum(len(f)-2 for f in filas)
    eta = F(1, 36)
    datos = {}
    promedio = F(0)
    extremos = 0
    for bits in product((0, 1), repeat=len(a)):
        activos = set(t) - {p for p, z in zip(a, bits) if not z}
        prob = prod(a[p] if p in activos else 1-a[p] for p in a)
        centro = sum(len(op[p])-1 for p in a if p not in activos)
        tabla = {f: w / prod(a.get(q, 1) for q in tags[f]) for f in filas if tags[f] <= activos}
        valor = centro + sum(z * (len(f)-2) for f, z in tabla.items())
        promedio += prob * valor
        grados = {x: sum(z for f, z in tabla.items() if x in f) for x in vertices}
        var = 0
        for v in vertices:
            q = dueno.get(v)
            mu = d[v] / a.get(q, 1) if q is None or q in activos else 0
            var += (grados[v] - mu)**2
            extremos += grados[v] > 1
        potencial = valor - j * (len(vertices) * eta + var / (4 * eta))
        for v in vertices:
            excede = max(0, sum(z for f, z in tabla.items() if v in f) - 1)
            for f in tabla:
                if excede and v in f:
                    quita = min(excede, tabla[f])
                    tabla[f] -= quita
                    excede -= quita
        exigir(all(sum(z for f, z in tabla.items() if v in f) <= 1 for v in vertices), "recorte")
        final = centro + sum(z * (len(f)-2) for f, z in tabla.items())
        exigir(final >= potencial, "penalización", bits)
        datos[bits] = (prob, potencial, grados)
    exigir(esperado == promedio and extremos > 0, "beneficio o prueba sin excesos")
    for v in vertices:
        q = dueno.get(v)
        indice = list(a).index(q) if q in a else None
        for z in ((0, 1) if indice is not None else (1,)):
            muestra = [val for bits, val in datos.items() if indice is None or bits[indice] == z]
            media = sum(p * g[v] for p, _, g in muestra) / sum(p for p, _, _ in muestra)
            exigir(media == z * d[v] / a.get(q, 1), "media condicional", v, z)

    def media(sub):
        return sum(p * signo for p, signo, _ in sub.values()) / sum(p for p, _, _ in sub.values())
    for i in range(len(a)):
        hijos = [{b: x for b, x in datos.items() if b[i] == z} for z in (0, 1)]
        nuevo = max(hijos, key=media)
        exigir(media(nuevo) >= media(datos), "rama determinista", i)
        datos = nuevo
    print("retiros", 2**len(a), "beneficio medio", esperado, "excesos positivos", extremos)


def celda_j2():
    # R=4, celdas de ancho 1/64, beta=1/2, kappa=2/3, M=4.
    # (i,j,z) denota z/(51*64) en una pareja de distancias, antes de orientar.
    plan = [(6,30,8),(7,26,40),(7,29,9),(7,31,19),(8,27,19),(8,29,49),
            (9,21,13),(9,25,51),(9,29,4),(10,20,38),(10,26,28),(10,27,2),
            (11,24,32),(11,28,6),(11,31,30),(12,19,22),(12,24,6),(12,28,36),
            (12,29,4),(13,18,17),(13,19,16),(13,30,16),(13,31,19),(14,27,47),
            (14,28,21),(15,16,12),(15,17,35),(15,25,15),(15,30,6),(16,17,11),
            (16,28,5),(16,29,2),(16,30,38),(17,22,22),(18,20,28),(18,21,23),
            (19,24,30),(20,25,2),(21,22,5),(21,23,27),(22,23,41)]
    activos = Counter()
    lisos = Counter()
    for i, j, z in plan:
        k = i + j - 30
        exigir(0 <= i <= j < 32 and 0 <= k < 32 and z > 0, "dominio de celda", i, j, z)
        exigir((i+1) + (j+1) == 32 + k, "testigo de borde")
        w = F(z, 51 * 64)
        activos[k] += w
        for izq, der in ((i, j), (j, i)):
            for s in range(4):
                lisos[-1, izq, gcd(s, 4)] += w / 8
                lisos[1, der, gcd(s+1, 4)] += w / 8
    for (_, _, g), v in lisos.items():
        exigir(v <= F(2, 3 * 64) * F(2 if g == 1 else 1, 4), "capacidad lisa", g, v)
    exigir(max(activos.values()) <= F(1, 64), "capacidad activa")
    # Para cualquier pareja válida t <= x+y, incluso en la clausura con signo común.
    h = [max(0, i - 6) for i in range(32)]
    w = [max(0, 16 - k) for k in range(32)]
    for i, j, k in product(range(32), repeat=3):
        if i + j + 2 >= 32 + k:
            exigir(h[i] + h[j] + w[k] >= 34, "precio insuficiente", i, j, k)
    dual = (F(4, 3) * sum(h) + sum(w)) / (34 * 64)
    exigir(dual == sum(activos.values()) == F(427, 1632), "óptimo por celdas", dual)
    print("R4 J2 beta=1/2 kappa=2/3 U_R", dual)


def residuos():
    # (36) por componentes primarias. h es s+i módulo la potencia de M.
    casos = pruebas = fallos_sin_levantar = 0
    for ell, m in ((2, 4), (2, 8), (2, 16), (3, 9), (3, 27), (5, 25), (7, 49), (11, 121)):
        unidades = {p for p in range(m) if p % ell}
        d0 = 1
        while d0 < m:
            for h in range(m):
                d = gcd(h, d0)
                c = h % d0
                lisos = Counter()
                oblig = Counter()
                sin = set()
                # Basta P mod m, pues (S-c)/D0 es entero.
                for p in unidades:
                    for z in range(d0):
                        v = (((h + z * m - c) // d0) * p) % m
                        x = (c * p + d0 * v) % (m * d)
                        exigir(x % d == 0, "retículo", h, d0)
                        lisos[x] += 1
                        if not z:
                            sin.add(x)
                        if gcd(h, m) == d:
                            oblig[x // d] += 1
                        pruebas += 1
                esperados = {r for r in range(m * d) if gcd(r, m) == gcd(h, m)}
                exigir(set(lisos) == esperados and len(set(lisos.values())) == 1, "liso", m, d0, h)
                if oblig:
                    exigir(set(oblig) == unidades and len(set(oblig.values())) == 1,
                           "obligación", m, d0, h)
                fallos_sin_levantar += sin != esperados
                casos += 1
            d0 *= ell
    exigir(fallos_sin_levantar > 0, "control sin levantamiento inerte")
    print("fibras", casos, "pares", pruebas, "fallos sin levantar", fallos_sin_levantar)


def correccion_local():
    cuentas = 0
    for ell in (3, 5, 7, 11, 13):
        for r in range(3, ell + 1):
            # Direcciones distintas en F_ell. Se prueban incluso r=ell y s=0.
            for k in range(1, r + 1):
                s = r - k
                u, v = ell - s, ell + 1 - r
                masa = [Counter() for _ in range(r)]
                for x, y in product(range(ell), repeat=2):
                    formas = [x, y] + [(x + a*y) % ell for a in range(1, r - 1)]
                    if 0 in formas[:k]:
                        continue
                    # Peso local con denominador común (ell-1)*v.
                    exigir(formas[k:].count(0) <= 1, "raíces lisas coincidentes")
                    z = ell * (v if 0 in formas[k:] else u)
                    for tabla, f in zip(masa, formas):
                        tabla[f] += z
                for i, tabla in enumerate(masa):
                    for a in range(ell):
                        meta = ell * v * ((ell if a else 0) if i < k else (ell - 1))
                        exigir(tabla[a] == meta, "factor local", ell, r, k, i, a)
                        cuentas += 1
    print("medias locales", cuentas)


def paso_casi_lleno():
    # Un paso algebraico del §11.2 con opciones vacías y solapamientos intraclase.
    # No se aplica el umbral asintótico al tamaño de este ensayo.
    n, m, total = 67, 4, 6
    eps = F(1, n.bit_length().bit_length())
    ps = (13, 17, 19, 23)
    w = {}
    masa = {}
    for i, p in enumerate(ps):
        opciones = [frozenset(c) for r in (1, 2) for l in (2, 3)
                    for c in combinations(range(r, n+1, p), l)]
        for e in opciones:
            w[p, e] = F(1, 6 * len(opciones))
        masa[p] = 1 + (-1)**i * eps / 8
        w[p, frozenset()] = masa[p] - F(1, 6)
    prob = {(p, e): t / (m * masa[p]) for (p, e), t in w.items()}
    exigir(sum(prob.values()) == 1, "probabilidad con opción vacía")
    antes = sum(max(0, len(e)-1) * z for (p, e), z in w.items())
    grado = {x: sum(t for (_, e), t in w.items() if x in e) * F(total, m)
             for x in set().union(*(e for _, e in w))}
    u0 = 1 - eps/2

    def cota(restan):
        return u0 / (1 - (1 + eps/4) * u0 * (total-restan)/total)
    exigir(max(grado.values()) <= cota(m), "trayectoria inicial")
    nuevos = {}
    for (q, f), t in w.items():
        h = sum(z for (p, e), z in prob.items() if q != p and e & f) * F(m, m-1)
        exigir(0 <= h < 1 and (bool(f) or h == 0), "probabilidad de choque")
        nuevos[q, f] = F((t / (1-h)) * n**6 // 1, n**6)
    delta = F(0)
    media = Counter()
    for (p, e), z in prob.items():
        vivos = {(q, f): v for (q, f), v in nuevos.items() if p != q and not e & f}
        despues = max(0, len(e)-1) + sum(max(0, len(f)-1)*v for (_, f), v in vivos.items())
        delta += z * (antes-despues) / n
        for x in grado:
            g = grado[x] if x in e else sum(v for (_, f), v in vivos.items() if x in f) * F(total, m-1)
            media[x] += z * g
    exigir(delta <= 6 * eps / n + F(1, n**4), "deriva del beneficio")
    for x, g in grado.items():
        exigir(media[x] - g <= cota(m)**2 / ((1-eps/8)*total) <= cota(m-1) - cota(m),
               "deriva de grado", x)
    print("opciones con solapamiento", len(w), "grados", len(grado))


def distancias():
    casos = saltos = 0
    for r in (4, 7, 9, 15, 20):
        e = F(1, r)
        for i in range(2*r*r, r**3 - 2*r*r + 1):
            x = F(i, r**3)
            for y in (x - e**3, x + e**3):
                a, b = min(x, y), max(x, y)
                # Integrar el valor absoluto en las dos alas y la parte común.
                aa, ab, ba, bb = a*(1-e), a*(1+e), b*(1-e), b*(1+e)
                exigir(aa < ba < ab < bb, "intervalos", a, b)
                d = ((ba-aa)/a + (bb-ab)/b + (ab-ba)*(1/a-1/b)) / (2*e)
                exigir(0 <= d <= abs(x-y) * (1/(e*x) + 2/a) <= 4*e, "distancia", x, y)
                casos += 1
        for beta in (F(0), F(2, 7), F(1, 2), F(7, 8), F(1)):
            for j in (F(2), F(5, 2), F(9), F(19, 2)):
                k = -(-j // 1)
                # Función C(t) del centro, incluida la entrada al dominio.
                cortes = sorted({F(0), 1/j, F(1)} | {v/u for u in range(1, k+1)
                                 for v in (beta, 1-beta)})
                def costo(t):
                    return max(0, beta//t + (1-beta)//t - 1) if 1/j < t <= 1 else 0
                valores = [0] + [costo((x+y)/2) for x, y in zip(cortes, cortes[1:])] + [0]
                exigir(sum(abs(x-y) for x, y in zip(valores, valores[1:])) <= 2*k,
                       "variación de C", beta, j)
                for lam in (1-e, 1+e):
                    lados = sorted(set(cortes) | {c/lam for c in cortes if c <= lam})
                    area = sum((y-x)*abs(costo(lam*(x+y)/2)-costo((x+y)/2))
                               for x, y in zip(lados, lados[1:]))
                    exigir(area <= 4*k*e, "desplazamiento de centros", beta, j, lam)
                    saltos += 1
    print("distancias", casos, "áreas", saltos)


def reticulos():
    casos = singulares = 0
    for n, b, k in ((86, 47, 7), (115, 0, 7), (143, 117, 9), (200, 72, 10)):
        ps = primos(n)
        pre = [p for p in ps if k < p and p*k <= n]
        t = [p for p in ps if p*k > n]
        m = prod(p * max(p**i for i in range(k.bit_length()) if p**i <= k) for p in primos(k))
        exigir(pre and min(t) > k, "región del centro")
        for p in t:
            for a in range(1, p):
                fila = [x for x in range(1-b, n-b+1) if x % p == a and all(x % q for q in pre)]
                # Incluir subconjuntos que no comienzan en el origen de la clase.
                for xs in list(combinations(fila, 2)) + list(combinations(fila, 3)):
                    u = xs[0]
                    s = u * pow(p, -1, m) % m
                    roles = {x: mayor_factor(abs(x)) for x in xs}
                    primos_rol = [q for q in roles.values() if q > k]
                    exigir(set(primos_rol) <= set(t) and len({p, *primos_rol}) == 1+len(primos_rol),
                           "factorización de las marcas")
                    d0 = lcm(*(abs(x)//q for x, q in roles.items() if q > k))
                    c = s % d0
                    v = (u-c*p)//d0
                    exigir(u == c*p+d0*v, "retículo")
                    formas = [(1, 0)]
                    for x, q in roles.items():
                        i = (x-u)//p
                        g = gcd(abs(x), m)
                        d = gcd(c+i, d0)
                        signo = 1 if x > 0 else -1
                        f, h = signo*(c+i)//d, signo*d0//d
                        exigir(g == gcd(s+i, m) and gcd(f, h) == 1 and (f*p+h*v)*d == abs(x),
                               "tipo y forma")
                        if q > k:
                            exigir(d == g and f*p+h*v == q, "multiplicador de obligación")
                        formas.append((f, h))
                    det = [abs(e*h-f*g) for (e, f), (g, h) in combinations(formas, 2)]
                    exigir(min(det) > 0 and max(map(mayor_factor, det)) <= k, "determinantes")
                    if n == 86 and p == 17 and xs == (-46, 39):
                        exigir((d0, c, v, sorted(det)) == (6, 4, -19, [2, 3, 5]), "sin base")
                    singulares += min(det) > 1
                    casos += 1
    exigir(singulares, "no se probó ningún caso sin base de dos formas")
    print("retículos", casos, "sin base entre las formas", singulares)


def extremos():
    casos = 0
    for n in (33, 72, 101, 173):
        for p in primos(n)[1:]:
            k = n // p
            filas = clases(range(1, n+1), p)
            for b in range(n+1):
                paridad = sum(1 << (x-1) for x in range(1, n+1) if (x-b) % 2)
                libres = max((e & paridad).bit_count() for e in filas)
                cargadas = (filas[b % p] & paridad).bit_count()
                perdida = k - max(b-1, n-b)//p
                exigir(libres-cargadas <= int(k % 2 == 0) + perdida, "paridad", n, b, p)
                casos += 1
    exigir(1-F(2, 3)-F(2, 81)+F(1, 64) < F(1, 3), "margen de los extremos")
    masa = F(4, 5) * (F(3, 4) - F(1, 2))
    exigir(F(2, 3) - F(1, 2) - masa == -F(1, 30) and F(4, 5) * F(3, 4) < F(2, 3),
           "margen de las parejas")
    print("paridad", casos, "margen central", F(1, 30))


def main():
    if sys.argv[1:] not in ([], ["--self-test"]):
        raise SystemExit("Uso: control.py [--self-test]")
    polarizacion(len(sys.argv) > 1)
    if len(sys.argv) > 1:
        raise SystemExit("La mutación pasó inadvertida")
    decisiones()
    colisiones()
    reponderar()
    centros()
    perfil()
    certificado_16()
    retiros()
    paso_casi_lleno()
    reticulos()
    residuos()
    celda_j2()
    distancias()
    correccion_local()
    extremos()
    print("CONTROL_OK")


if __name__ == "__main__":
    main()
