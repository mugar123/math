"""Contrastes finitos de B-324, independientes de los verificadores anteriores."""

import sys
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, gcd, isqrt, lcm, prod


def exige(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def primos(n):
    return [p for p in range(2, n + 1)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def divisores(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def phi(n):
    return sum(gcd(i, n) == 1 for i in range(n))


def filas():
    casos = desc = cambios = 0
    base = (5, 7, 11, 13)
    for n in (71, 77, 91, 143):
        for restos in product(*[(0, 1, p - 1) for p in base]):
            a = dict(zip(base, restos))
            marcas = [{p for p in base if x % p == a[p]} for x in range(1, n + 1)]
            exceso = sum(max(0, len(m) - 1) for m in marcas)
            for orden in permutations(base):
                previos = []
                suma = 0
                for p in orden:
                    r = a[p] or p
                    longitud = (n - r) // p + 1
                    borrados = set()
                    for q in previos:
                        j = 1 + ((a[q] - r) * pow(p, -1, q) % q)
                        borrados.update(range(j, longitud + 1, q))
                        cambios += q > p
                    directos = {i + 1 for i in range(longitud)
                                if marcas[r + i * p - 1].intersection(previos)}
                    exige(directos == borrados, "descuento", n, a, orden, p)
                    suma += len(borrados)
                    previos.append(p)
                exige(suma == exceso, "orden", n, a, orden, suma, exceso)
                casos += 1
                desc += suma
    return casos, desc, cambios


def theta(G, L, C, g, H, mutacion):
    return F(sum((g * z + C) % G == 0 and
                 (mutacion or gcd(z, z - H, L) == 1)
                 for z in range(L)), L)


def locales(mutacion):
    casos = identidades = no_unidades = 0
    for G in (1, 2, 3, 4, 6, 8, 9, 12):
        for C in (-7, 0, 1, G):
            for h in (1, -2, 3, 4, -6, 12, 24, 45, -72, 90):
                for L in (G, 2 * G, 3 * G):
                    total = F()
                    for g in divisores(abs(h)):
                        H = h // g
                        n = abs(H)
                        while gcd(n, L) > 1:
                            n //= gcd(n, L)
                        total += theta(G, L, C, g, H, mutacion) * F(phi(n), g * n)
                    exige(total == F(1, G), "masa local", G, L, C, h, total, F(1, G))
                    casos += 1
    # El cálculo directo no parametriza las soluciones por z.
    for G, r, s in ((1, 1, 1), (2, 4, 3), (3, 2, 3), (4, 2, 1),
                    (6, 2, 3), (8, 4, 8), (9, 3, 1)):
        L = lcm(G, r, s)
        for U, V in ((1, 1), (-1, 1), (1, -1)):
            ps = [p for p in range(L) if gcd(p, L) == 1 and (p - U) % r == 0]
            qs = [q for q in range(L) if gcd(q, L) == 1 and (q - V) % s == 0]
            for C, g, H in product((-1, 0, G), (1, 2, 3, 6), (-6, -1, 1, 8)):
                suma = 0
                for A, B in product(range(L), repeat=2):
                    if gcd(A, B, L) > 1:
                        no_unidades += 1
                        continue
                    suma += sum((A * p - B * q - H) % L == 0 and
                                 (g * A * p + C) % G == 0 for p in ps for q in qs)
                esperado = F(phi(L)**2, L**2 * phi(r) * phi(s)) * theta(G, L, C, g, H, False)
                exige(F(suma, L**3) == esperado, "residuos", G, r, s, C, g, H)
                identidades += 1
    return casos, identidades, no_unidades


def criba():
    casos = pesos = 0
    for A, B, H in ((2, 3, 1), (5, -4, 3), (1, 1, 2), (-3, 7, -10),
                    (1, 1, 1), (5, 7, 6)):
        q0 = next(q for q in range(abs(A)) if (B * q + H) % A == 0)
        p0 = (B * q0 + H) // A
        for L in (1, 2, 3, 4, 6):
            for a in range(L):
                p, q = p0 + a * B, q0 + a * A
                if gcd(p * q, L) != 1:
                    continue
                factores = []
                for t in primos(13):
                    if L % t == 0:
                        continue
                    nu = sum((p + j * B * L) * (q + j * A * L) % t == 0
                             for j in range(t))
                    exige(nu == 1 + int((A * B * H) % t != 0), "raíces", A, B, H, L, t)
                    if nu == t:
                        break
                    factores.append((t, F(nu, t)))
                else:
                    D = 50
                    datos = {}
                    for bits in product((0, 1), repeat=len(factores)):
                        activos = [z for z, bit in zip(factores, bits) if bit]
                        d = prod(t for t, _ in activos)
                        if d <= D:
                            w = prod((x for _, x in activos), start=F(1))
                            h = prod((x / (1 - x) for _, x in activos), start=F(1))
                            datos[d] = w, h, (-1)**sum(bits)
                    J = sum(h for _, h, _ in datos.values())
                    lam = {}
                    for d, (w, _, signo) in datos.items():
                        lam[d] = signo * sum(h for m, (_, h, _) in datos.items()
                                             if m % d == 0) / J / w
                    exige(lam[1] == 1 and all(abs(v) <= d for d, v in lam.items()), "pesos")
                    cuadrado = sum(lam[d] * lam[e] * datos[d][0] * datos[e][0] /
                                   datos[gcd(d, e)][0] for d in lam for e in lam)
                    exige(cuadrado == 1 / J, "Selberg", A, B, H, L)
                    casos += 1
                    pesos += len(datos)
    return casos, pesos


def coordenadas():
    total = negativos = excluidos = 0
    M = 3109
    ps = [p for p in primos(191) if p > 64]
    centros = (F(-4, 3), F(7, 3), F(100), F(189), F(M, 2), F(7 * M, 4), F(-M, 5))
    for c, d in combinations(centros, 2):
        G = lcm(c.denominator, d.denominator)
        C, D = int(G * c), int(G * d)
        for p, q in permutations(ps, 2):
            r = C * pow(G, -1, p) % p
            s = D * pow(G, -1, q) % q
            cruce = [x for x in range(r or p, M + 1, p) if x % q == s]
            # Contraste por la solución simultánea con representante en 1..pq.
            x0 = r + p * ((s - r) * pow(p, -1, q) % q)
            exige(cruce == list(range(x0 or p * q, M + 1, p * q)), "CRT", c, d, p, q)
            for x in cruce:
                u, v = (G * x - C) // p, (G * x - D) // q
                if not u * v:
                    excluidos += 1
                    continue
                g = gcd(u, v)
                A, B, H = u // g, v // g, (D - C) // g
                exige(A * p - B * q == H and (C + g * A * p) % G == 0, "ecuación")
                exige(gcd(A, B) == 1 and (D - C) % g == 0, "primitivos")
                # El periodo de las soluciones en los parámetros es L.
                L = lcm(G, 5, 4)
                pares = {((p + B * j) % L, (q + A * j) % L) for j in range(L)}
                exige(len(pares) == L, "parámetro", p, q, G)
                negativos += u < 0 or v < 0
                total += 1
    return total, negativos, excluidos


def parejas():
    # Un recorrido por los sitios y otro por los cofactores, independientes.
    M, P, Q = 211, 23, 61
    prim = set(primos(Q))
    centros = (F(31), F(-7, 2), F(211, 2), F(189, 4), F(100), F(101, 3))
    casos = incidencias = gmayor = ceros = 0
    for c, d in permutations(centros, 2):
        G = lcm(c.denominator, d.denominator)
        C, D = int(G * c), int(G * d)
        s, r = 3, 4
        lado_p = {p for p in prim if P <= p and p % r == 1}
        lado_q = {q for q in prim if P <= q and q % s == 2}
        esperado = set()
        for x in range(1, M + 1):
            if G * x in (C, D):
                ceros += 1
                continue
            for p0 in lado_p:
                if (G * x - C) % p0 == 0:
                    esperado.update((p0, q0, x) for q0 in lado_q
                                    if q0 != p0 and (G * x - D) % q0 == 0)
        obtenido = []
        U, V = [max(abs(G - a), abs(G * M - a)) // P for a in (C, D)]
        for u, v in product(range(-U, U + 1), range(-V, V + 1)):
            if u * v == 0:
                continue
            g = gcd(u, v)
            if (D - C) % g:
                continue
            A, B, H = u // g, v // g, (D - C) // g
            inicio = H * pow(A, -1, abs(B)) % abs(B)
            for p0 in range(inicio, Q + 1, abs(B)):
                q0 = (A * p0 - H) // B
                if p0 == q0 or p0 not in lado_p or q0 not in lado_q:
                    continue
                gx = u * p0 + C
                if gx % G == 0 and G <= gx <= G * M:
                    obtenido.append((p0, q0, gx // G))
                    gmayor += g > 1
        exige(sorted(obtenido) == sorted(esperado), "cofactores", c, d)
        casos += 1
        incidencias += len(obtenido)
    return casos, incidencias, gmayor, ceros


def reparto():
    M = 1729
    prim = [p for p in primos(179) if p > 50]
    opciones = ((F(-7, 2), F(3, 4), 5, 1),
                (F(-7, 2), F(2, 3), 3, 1),
                (F(100), F(2), 1, 0),
                (F(5, 3), F(1, 3), 2, 1))
    coef = {}
    cuenta = plena = parcial = noexplicada = 0
    for i, p in enumerate(prim):
        def resto(c):
            return c.numerator * pow(c.denominator, -1, p) % p
        a = resto((F(-7, 2), F(100), F(5, 3), F(17))[i % 4])
        admitidas = [(c, w) for c, w, m, r in opciones if p % m == r and resto(c) == a]
        carga = sum((w for _, w in admitidas), start=F())
        peso = min(F(1), carga)
        cuenta += len(admitidas)
        plena += carga >= 1
        parcial += 0 < carga < 1
        noexplicada += carga == 0
        coef[p] = {}
        for x in range(a or p, M + 1, p):
            coef[p][x] = sum((w * peso / carga for c, w in admitidas
                              if abs(x - c) >= 100), start=F())
            exige(0 <= coef[p][x] <= peso, "carga truncada", p, x)
        exige(sum(coef[p].values()) >= peso * (F(M - 200, p) - 2), "bordes", p)
    grados = [sum(col.get(x, F()) for col in coef.values()) for x in range(1, M + 1)]
    diagonal = sum(v**2 for col in coef.values() for v in col.values())
    pares = sum(col[x] * otra[x] for col, otra in permutations(coef.values(), 2)
                for x in col.keys() & otra.keys())
    exige(sum(v**2 for v in grados) == diagonal + pares, "segundo momento")
    exige(sum(grados)**2 <= sum(v > 0 for v in grados) * (diagonal + pares), "unión")
    return cuenta, plena, parcial, noexplicada


def maximos():
    casos = 0
    for p in (3, 5, 7):
        for bits in product((0, 1), repeat=p):
            s = sum(bits)
            for h in range(1, p + 1):
                cubos = cuadrados = 0
                for d in range(1, p):
                    valores = [p * sum(bits[(z + t * d) % p] for t in range(h)) - h * s
                               for z in range(p)]
                    m = max(map(abs, valores))
                    cubos += m**3
                    cuadrados += sum(v**2 for v in valores)
                    exige(m**3 <= 16 * p * sum(v**2 for v in valores), "máximo", p, h, d)
                exige(cuadrados == p * h * (p - h) * s * (p - s), "varianza", p, h)
                exige(cubos <= 16 * p**5 * h, "cubo", p, h)
                casos += 1
    return casos


def intervalos():
    casos = coberturas = 0
    for M, d in ((16, 8), (19, 7), (21, 6)):
        for k in (-3, -1, 1, 2):
            for bits in product((0, 1), repeat=d):
                if not any(bits):
                    continue
                for lado in (0, 1):
                    puntos = [((i + lado) * M // d + 1 - lado)
                              for i, b in enumerate(bits) if b]
                    origenes = sorted(k * y for y in puntos)
                    union = set().union(*(set(range(y + 1, y + M + 1)) for y in origenes))
                    cota = M + abs(k) * (sum(bits) * F(M, d) - 2 * (F(M, d) + 1))
                    exige(len(union) >= cota, "longitud", M, d, k, bits, lado)
                    # Se quitan intervalos enteros que ya están cubiertos por sus vecinos.
                    usados = []
                    for y in origenes:
                        while len(usados) >= 2 and y <= usados[-2] + M:
                            usados.pop()
                        usados.append(y)
                    otra = set().union(*(set(range(y + 1, y + M + 1)) for y in usados))
                    exige(union == otra and len(usados) <= 2 * (1 + abs(k)), "subfamilia")
                    casos += 1
                    coberturas += len(origenes) - len(usados)
    return casos, coberturas


def recorte():
    M, p, longitud = 2401, 83, 9
    xs = list(range(23, M + 1, p))
    qs = [q for q in primos(251) if q > p][:len(xs)]
    exige(len(qs) == len(xs), "faltan pasos")
    y = [list(range(x % q or q, M + 1, q)) for x, q in zip(xs, qs)]
    elegidos = []
    for fila in y:
        for i in range(0, len(fila) - longitud + 1, longitud):
            admisibles = [u for u in fila[i:i + longitud] if (2 * u) % p >= p // 2]
            if not admisibles:
                return None
            elegidos.append(admisibles[0])
    sumas = {x + u for x in xs for u in elegidos}
    exige(all(2 * (z - 23) % p >= p // 2 for z in sumas), "residuos prohibidos")
    return M, p, longitud, len(qs), len(elegidos), len(sumas)


def franjas():
    # Cuenta directa del área, la malla y la variación de §7.1.
    pruebas = sin_error = errores = 0
    for A, B, r, s in ((F(5), F(3), 3, 5), (F(31, 7), F(13, 5), 4, 7),
                       (F(7, 3), F(5, 2), 5, 4), (F(129, 41), F(47, 13), 7, 6)):
        E = A * r - B * s
        P, C = 37, 3
        area = F(2 * C * P) / B
        ancho = (abs(E) * P + 2 * C * r) / B
        vertical = min(F(P, r), 2 * C / abs(E)) if E else F(P, r)
        xs = []
        for p in range(P, 2 * P + 1):
            inf, sup = (A * p - C) / B, (A * p + C) / B
            for q in range(-(-inf // 1), sup // 1 + 1):
                m = r * q - s * p
                exige(E * p - B * m == r * (A * p - B * q), "franja", E, m)
                xs.append((p, q))
        sin_error += E == 0
        for d in range(1, 10):
            cuenta = [[0] * d for _ in range(d)]
            for p, q in xs:
                cuenta[p % d][q % d] += 1
            for fila in cuenta:
                for n in fila:
                    t = abs(d * d * n - area)
                    exige(t <= (2 * vertical + ancho) * d + d * d, "área", d, t)
                    pruebas += 1
                    errores += t != 0
    return pruebas, sin_error, errores


def reales():
    M, P, Q = 997, 53, 79
    prim = primos(2 * Q)
    n = bloques = signos = 0
    for alfa in (F(1, 2), F(7, 19), F(135, 427), F(0)):
        for beta in (F(1, 3), F(13, 23), F(59, 202), F(0)):
            for p in [d for d in prim if P <= d <= 2 * P]:
                for q in [d for d in prim if Q <= d <= 2 * Q and d != p]:
                    zi = int(alfa * p)
                    zj = int(beta * q)
                    for x in range(zi or p, M + 1, p):
                        if x * 2 < M or x % q != zj:
                            continue
                        A = (x - zi) // p + alfa
                        B = (x - zj) // q + beta
                        exige(abs(A * p - B * q) < 1, "redondeo", p, q, x)
                        K = 16
                        r, s = min(((i, round(A * i / B)) for i in range(1, K + 1)),
                                   key=lambda par: abs(A * par[0] - B * par[1]))
                        g = gcd(r, s)
                        r, s = r // g, s // g
                        E, m = A * r - B * s, r * q - s * p
                        exige(abs(E) <= B / K and m and gcd(m, r * s) == 1, "dirección", p, q)
                        exige(abs(E * p - B * m) < r, "recta", p, q)
                        bloques += r > F(M, Q)
                        signos += m < 0
                        n += 1
    return n, bloques, signos


def racionales():
    casos = grandes = comunes = 0
    for d, e in product(range(1, 13), repeat=2):
        a, b = d - 1, (e // 2 + 1) % e
        if gcd(b, e) != 1:
            b = 1 % e
        for u, v in product(range(3, 16), repeat=2):
            x, y = u * d + a, v * e + b
            g, h = gcd(x, y), gcd(d, e)
            t = F(y * d, x * e)
            r, s = t.numerator, t.denominator
            exige((r, s) == (d // h * (y // g), e // h * (x // g)), "reducción")
            exige(gcd(g, d * e) == 1 and (r * s) % (d * e // (h * h)) == 0,
                  "divisores del paso", d, e, r, s)
            casos += 1
            grandes += g * g > lcm(d, e)
            comunes += h > 1
    return casos, grandes, comunes


def traslacion():
    # Rectángulos cortados con ambas orientaciones y distintas traslaciones.
    casos = pruebas = ceros = 0
    for A, B, r, s in ((F(5), F(3), 3, 5), (F(-31, 7), F(13, 5), 4, -7),
                       (F(7, 3), F(-5, 2), 5, -4), (F(-129, 41), F(-47, 13), 7, 6)):
        E = A * r - B * s
        for centro in (-170, -15, 0, 7, 193):
            for p, q in product(range(41, 52), range(67, 87)):
                m = r * q - s * p
                exige(E * p - B * m - centro * r == r * (A * p - B * q - centro), "signo")
                if abs(A * p - B * q - centro) <= 3:
                    exige(abs(m + r * centro / B) <= (abs(E * p) + 3 * r) / abs(B), "desplazamiento")
                    casos += 1
                pruebas += 1
                ceros += E == 0
    return casos, pruebas, ceros


def hiperbola():
    ternas = pruebas = alineadas = 0
    for h, alfa in product((-12103, -174, 241, 7241, 15718), (F(-5, 3), F(3, 5))):
        for j0 in (-57, -31, 22, 38):
            valores = {j: -h / (j + alfa) for j in range(j0, j0 + 11)}
            for i, j, k in combinations(valores, 3):
                xi, xj, xk = valores[i], valores[j], valores[k]
                linea = ((k - j) * xi + (j - i) * xk) / (k - i)
                numer = abs(h) * (j - i) * (k - j)
                exige(abs(xj - linea) == numer / abs((i + alfa) * (j + alfa) * (k + alfa)),
                      "cuerda", i, j, k)
                ternas += 1
                a, b, c = round(xi), round(xj), round(xk)
                W = max(abs(a - xi), abs(b - xj), abs(c - xk))
                doble = abs((k - j) * a + (j - i) * c - (k - i) * b)
                limite = (k - i) * (2 * W + abs(xj - linea))
                exige(doble <= limite, "área del triángulo")
                if limite < 1:
                    exige(doble == 0, "colinealidad")
                    pruebas += 1
                if doble == 0:
                    exige(abs(xj - linea) <= 2 * W, "curvatura")
                    alineadas += 1
    return ternas, pruebas, alineadas


def aproximacion():
    pasos = levan = 0
    for t, d in product(range(1, 13), repeat=2):
        L = lcm(t, d)
        for u in range(t):
            if gcd(t, u) == 1:
                n = sum(gcd(j, L) == 1 and j % t == u for j in range(L))
                exige(n * phi(t) == phi(L), "levantamientos", L, t, u)
                levan += 1
    for c, a, d, desvio in product((F(-73, 8), F(35, 3)), (-17, 7), (3, 5, 8),
                                   (F(-3, 71), F(1, 79))):
        theta = F(a, d) + desvio
        for p in primos(253):
            if p < 37:
                continue
            r = (a * p) % d
            centro = F((c + F(r, d) + desvio * p) // 1) - F(r, d)
            resto = centro.numerator * pow(centro.denominator, -1, p) % p
            exige((c + theta * p) // 1 % p == resto, "centro racional", c, a, d, p)
            pasos += 1
    return pasos, levan


def diferencias():
    # Determinantes de §8.4 calculados también por eliminación racional.
    casos = ceros = 0
    for k in range(1, 10):
        A = 5
        for i in range(1, k + 1):
            B = A + 20
            siguiente = (i + 1) ** 2 * B + 1
            exige(siguiente > (i * (i + 1) * B) // 2, "elección del grado")
            exige((B - 15) * i >= A + 5, "separación")
            A = siguiente
        for h, alfa, p, salto in product((31, -7891), (F(3, 5), F(-7, 4)),
                                          (-191, 55), (1, 4)):
            js = [p + salto * i + i * i for i in range(k + 1)]
            y = [-h / (j + alfa) for j in js]
            m = [round(x) for x in y]
            pesos = [F(1, prod(j - l for l in js if l != j)) for j in js]
            exige(abs(sum(w * x for w, x in zip(pesos, y)))
                  == abs(h / prod(j + alfa for j in js)), "diferencia dividida", k)
            V = prod(j - i for i, j in combinations(js, 2))
            T = [[F(j ** i) for i in range(k)] + [F(u)] for j, u in zip(js, m)]
            for i in range(k):
                for l in range(i + 1, k + 1):
                    f = T[l][i] / T[i][i]
                    for r in range(i, k + 1):
                        T[l][r] -= f * T[i][r]
            det = prod(T[i][i] for i in range(k + 1))
            exige(det == V * sum(w * u for w, u in zip(pesos, m)), "determinante", k)
            W = max(abs(x - u) for x, u in zip(y, m))
            if det == 0:
                exige(abs(h / prod(j + alfa for j in js)) <= W * sum(map(abs, pesos)),
                      "separación en el bloque", k)
                ceros += 1
            casos += 1
    return casos, ceros


def exponentes():
    e0 = sum(F(1, factorial(i)) for i in range(8))
    a, b = F(584, 1000), F(590, 1000)
    c, d = F(368, 1000), F(3685, 10000)
    exige(1/e0 < c < d < (1 - d) * a, "orden de franjas")
    margenes = []
    for eta, ga, la, xi, ka in ((167, 0, 0, 0, 10), (0, 0, 167, 0, 10),
                              (40, 40, 80, 5, 10), (20, 70, 70, 5, 10)):
        m = 1000 * (2 * a - 1) - max(2 * xi, eta + xi) - ga - la
        r = 1000 * (1 - b) - 2 * (eta + (b - a) * 1000 + la) - ka
        exige(m > 0 and r > 0, "márgenes", m, r)
        margenes.append((int(m), int(r)))
    exige(4*b - 2 + F(40, 1000) < 1 - b, "raíz")
    sigma = F(1, 10000)
    exige(1000 * sigma < min(2*a - 1, 1-b, 2-3*b, 1-b-2*(b-a)), "sigma")
    exige(36*sigma < 2*a-1 and 2*(b-a)+49*sigma < 1-b, "cambios de escala")
    return margenes


def main():
    exige(sys.argv[1:] in ([], ["--self-test"]), "argumentos")
    pruebas = locales(sys.argv[1:] == ["--self-test"])
    corte = recorte()
    exige(corte is not None, "no se encontró el recorte")
    print("CONTROL_OK filas", filas(), "locales", pruebas, "criba", criba(),
          "cambios", coordenadas(), "parejas", parejas(), "reparto", reparto(),
          "máximos", maximos(), "intervalos", intervalos(),
          "recorte", corte, "márgenes", exponentes(),
          "franjas", franjas(), "reales", reales(), "racionales", racionales(),
          "traslación", traslacion(), "hipérbola", hiperbola(), "aproximación", aproximacion(),
          "diferencias", diferencias())


if __name__ == "__main__":
    main()
