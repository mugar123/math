"""Contrastes independientes de B-354 mediante enteros y fracciones."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, gcd, isqrt
import sys


class Desacuerdo(Exception):
    pass


def exigir(condicion, *datos):
    if not condicion:
        raise Desacuerdo(" ".join(map(str, datos)))


def primo(r):
    return r > 1 and all(r % a for a in range(2, isqrt(r) + 1))


def distancia(j, orden):
    return min(j % orden, (-j) % orden)


def representante(z, m):
    return 1 + (z - 1) % m


def dilataciones():
    # A es una traslación en frecuencia del cuadrado del módulo de una suma.
    # Así |A| tiene coeficientes explícitos, incluidos los de signo negativo.
    casos = energia = sin_centro = excesos = 0
    cosenos = ((2,), (2, -2), (2, -1, -1), (2, 0, -2, 0), (2, 1, -1, -2, -1, 1))
    for t in (0, 1, 2, 5, 11, 23, 31):
        L = 2 * t + 2
        # Coeficientes, con denominador L, de Phi_L y 2 Phi_{2L}.
        chico = Counter(i - j for i, j in product(range(L), repeat=2))
        grande = Counter(i - j for i, j in product(range(2 * L), repeat=2))
        exigir(all(grande[j] - chico[j] == L for j in range(1 - L, L)), "reproducción", L)
        for a in ([1] * (t + 1), [(5 * i + t) % 7 - 3 for i in range(t + 1)]):
            b = [sum(x * y for x, y in zip(a, a[j:])) for j in range(t + 1)]
            # |A| lleva denominador L b[0]. V lleva denominador L² b[0].
            v = [(grande[j] + chico[j]) * z for j, z in enumerate(b)]
            norma = 2 * sum(z * z for z in v) - v[0] ** 2
            base = 2 * sum(z * z for z in b) - b[0] ** 2
            exigir(b[0] > 0 and max(map(abs, b)) <= b[0], "amplitud", t)
            exigir(norma <= 9 * L * L * base, "norma del mayorante", t)
            for parte in (range(1, 19), (1, 4, 6, 12, 18, 19), range(2, 33, 2)):
                H = max(parte)
                coef = Counter()
                for h, j in product(parte, range(1, t + 1)):
                    coef[h * j] += v[j]
                e = 2 * sum(z * z for z in coef.values())
                por_pares = 0
                for h, k in product(parte, repeat=2):
                    d = gcd(h, k)
                    por_pares += 2 * sum(
                        x * y for x, y in zip(v[h // d::h // d], v[k // d::k // d]))
                exigir(e == por_pares, "términos cruzados", L, H)
                tau = max(sum(n % h == 0 for h in parte) for n in range(1, 2 * L * H + 1))
                cota = tau * len(parte) * norma
                exigir(e <= cota, "divisores", t, H)
                sin_centro += int(e + (len(parte) * v[0]) ** 2 > cota)
                derivada = 2 * sum((j * z) ** 2 for j, z in coef.items())
                exigir(derivada <= (2 * H * L) ** 2 * e, "derivada", t, H)
                # En estos puntos 2 cos(2 pi j theta) es entero.
                for tabla in cosenos:
                    n = len(tabla)
                    suma = 0
                    for h in parte:
                        va = b[0] + sum(b[j] * tabla[h * j % n] for j in range(1, t + 1))
                        vv = v[0] + sum(v[j] * tabla[h * j % n] for j in range(1, t + 1))
                        exigir(0 <= L * va <= vv, "mayorante", t, h, n)
                        suma += L * va
                    g = sum(z * tabla[j % n] for j, z in coef.items())
                    exigir(suma <= g + len(parte) * v[0], "centrado", t, n)
                    excesos += int(suma ** 2 > 9 * H * H * L * L * base)
                energia += e
                casos += 1
    exigir(sin_centro > 0 and excesos > 0, "ensayos de dilatación insuficientes")
    return casos, sin_centro, excesos, energia


def arcos():
    # Se levanta cada arco al intervalo real que empieza en su primera muestra.
    casos = invertidos = mayor = 0
    M = 1729
    for p, q in ((43, 251), (251, 43), (53, 89), (89, 53)):
        k, L = len(range(7, M + 1, p)), len(range(5, M + 1, q))
        for P in (41, 63, 125, 250):
            primos = [c for c in range(P + 1, 2 * P + 1) if c not in (p, q) and primo(c)]
            angulos = [Q(q * pow(p, -1, c) % c, c) for c in primos]
            for H in ((P + k - 1) // k, P):
                longitud = Q(1, H * L)
                cota = (1 + (p * longitud + Q(q, 2 * P)) // 1) * (1 + P // p)
                for inicio in angulos:
                    lista = [(c, inicio + (a - inicio) % 1) for c, a in zip(primos, angulos)
                             if (a - inicio) % 1 <= longitud]
                    t = [p * a - Q(q, c) for c, a in lista]
                    exigir(all(s.denominator == 1 and (s * c + q) % p == 0
                               for s, (c, a) in zip(t, lista)), "levantamiento", p, q)
                    exigir(max(t) - min(t) <= p * longitud + Q(q, 2 * P), "longitud", p, q)
                    exigir(len(t) <= cota, "multiplicidad", p, q, P)
                    mayor = max(mayor, len(t))
                    invertidos += int(q < p and len(t) > 1)
                    casos += 1
    exigir(invertidos > 0, "faltan arcos múltiples al invertir")
    return casos, invertidos, mayor


def congruencias(omitir_ultima=False):
    # La corrección atribuida a una celda se calcula primero en los enteros.
    # Se compara con las congruencias ampliadas, en ambos órdenes.
    M, C = 64, (11, 17, 19, 29)
    casos = reales = ampliados = 0
    vueltas = Counter()
    for p, q, x0, y0 in ((13, 23, 1, 2), (23, 13, 2, 1)):
        X, Y = range(x0, M + 1, p), range(y0, M + 1, q)
        for u, v, t in product((1, -1), (1, -1), (-211, -17, 2, 19, 41, 277)):
            A = u * x0 + v * y0 + t
            d0 = min((u * x + v * y + t - 1) // M for x, y in product(X, Y))
            for j, c in enumerate(C):
                ip = pow(p, -1, c)
                visibles = [i for i in range(len(Y)) if (i + j // 2 + t) % 3 != 0]
                verdaderas = set()
                for l, m in product(range(len(X)), visibles):
                    bruto = u * X[l] + v * Y[m] + t
                    z = representante(bruto, M)
                    d = (bruto - z) // M
                    if z % c == 7:
                        verdaderas.add((l, m))
                        vueltas[d - d0] += 1
                union = set()
                for d in range(d0, d0 + (2 if omitir_ultima else 3)):
                    rhs = u * ip * (7 - A + d * M) % c
                    r = u * v * q * ip % c
                    cubiertas = {(l, m) for l, m in product(range(len(X)), visibles)
                                 if (l + r * m - rhs) % c == 0}
                    union.update(cubiertas)
                    ampliados += len(cubiertas)
                    # Coeficientes formales de las ondas no constantes de (9).
                    f = [0] * c
                    for h, l, m in product(range(1, c), range(len(X)), visibles):
                        f[h * (l + r * m - rhs) % c] += 1
                    exigir(len(set(f[1:])) == 1 and f[0] - f[1] ==
                           c * len(cubiertas) - len(X) * len(visibles),
                           "caracteres", p, q, c, d)
                    casos += 1
                exigir(verdaderas <= union, "falta una vuelta", p, q, c, u, v, t,
                       sorted(verdaderas - union))
                reales += len(verdaderas)
    exigir(set(vueltas) == {0, 1, 2} and ampliados > reales, "correcciones")
    return casos, reales, ampliados, tuple(vueltas[i] for i in range(3))


def fases():
    # N=10. En las tres instancias hay contactos en las tres vueltas.
    p, c, q = 45000000079, 49000000001, 51234567893
    P, N, G = 30000000000, 10, 1000
    exigir(all(primo(d) for d in (p, c, q)) and P < c <= 2 * P, "primos de fases")
    ip = pow(p, -1, c)
    aciertos = Counter()
    for num in (7, 11, 30):
        r = num * c // 10000
        M = (10 ** 18 // c) * c + (p * r) % c
        k, L = (M - 1) // p + 1, (M - 1) // q + 1
        exigir(p ** 100 > M ** 58 and q ** 1000 < M ** 599 and p < c < q,
               "franja de fases", M)
        exigir(M * ip % c == r and k * G <= c, "índice h=1", M)
        minimo = min(distancia(j * q * ip, c) for j in range(1, 2 * N * P // k + 1))
        exigir(L * minimo > 2 * N * N * c, "resonancia", M, minimo)
        T = G * L
        ondas = [(2 * T * h * q * ip + c) // (2 * c) % T
                 for h in range(1, c // (k * G) + 1)]
        exigir(len(set(ondas)) == len(ondas) >= 2, "colisión en la malla", M)
        exigir(all(L * distancia(j * z, T) >= N * N * T
                   for z, j in product(ondas, range(1, N))), "múltiplos redondeados", M)
        beta = ondas[0]
        exigir((G * distancia(M * ip, c) <= c) == (num == 7), "condición de vuelta", M)
        if num != 30:
            exigir(G * (k - 1 + 2 * r) <= 3 * c, "margen uniforme", M)
        for u, v in product((1, -1), repeat=2):
            A = u + v + M // 2
            d0 = (A + min(0, u * p * (k - 1)) + min(0, v * q * (L - 1)) - 1) // M
            a = (A - d0 * M) % c  # la fase phi es cero
            for b in range(3):
                inicio = 3 * L // 4 if b == 2 else 0
                for i in range(inicio, inicio + 50000):
                    m = i if v == 1 else L - 1 - i
                    l = (u * (b * r - v * q * ip * m)) % c
                    if l >= k:
                        continue
                    w = u * (1 + l * p) + v * (1 + m * q) + M // 2
                    if (w - 1) // M == d0 + b:
                        break
                else:
                    raise Desacuerdo("falta un testigo de la corrección")
                exigir(representante(w, M) % c == a and 0 <= m < L, "contacto", M)
                error = distancia(q * ip * m, c)
                red = distancia(beta * m, T)
                exigir(error == distancia(u * b * r - l, c), "fase exacta", M, b)
                if num != 30:
                    exigir(G * error <= 3 * c and G * red <= 5 * T, "redondeo", M, b)
                if num == 30 and b == 2:
                    exigir(G * error > 3 * c and G * red > 5 * T, "contraste", u, v)
                aciertos[num] += int(G * red <= 5 * T)
    return tuple(aciertos[num] for num in (7, 11, 30))


def mensajes():
    M, X, Y, C = 64, range(1, 65, 13), range(2, 65, 23), (11, 17, 19, 29)
    k, L = len(X), len(Y)
    N, r, J = k * L, 2, 4
    indices = range(len(C))
    B = [[[int((representante(x - y + 2, M) - 7) % c == 0) for c in C]
          for y in Y] for x in X]
    sc = [sum(B[i][j][h] for i, j in product(range(k), range(L))) for h in indices]
    S = sum(sc)
    tablas = list(product(range(J), repeat=len(C)))
    grupos = [tuple(sum(sc[c] for c in indices if g[c] == h) for h in range(J))
              for g in tablas]
    maximos = [0] * len(tablas)
    mejor_previo = mejor_sin_tabla = ambas = solo_y = 0
    d = (k + r - 1) // r
    J0 = min(J, d)
    masa = [sum(x % J0 == h for x in range(J)) for h in range(J0)]
    equilibrada = tuple(i % r for i in range(k))
    ensayos = 0
    for f in product(range(r), repeat=k):
        filas = []
        for m, j in product(range(r), range(L)):
            sitios = [i for i in range(k) if f[i] == m]
            n = tuple(sum(B[i][j][c] for i in sitios) for c in indices)
            exigir(max(n) <= 2, "multiplicidad", f, j)
            filas.append((len(sitios), n, sum(n)))
        base = sum(abs(N * suma - a * S) for a, n, suma in filas)
        mejor_sin_tabla = max(mejor_sin_tabla, base)
        cambios, rechazos = {}, {}
        suma_tv = falsos = 0
        for ix, g in enumerate(tablas):
            w = grupos[ix]
            t0 = sum(abs(J * z - S) for z in w)
            tv = t1 = rechazo = efectivo = 0
            for a, n, suma in filas:
                conteo = [0] * J
                for c in indices:
                    conteo[g[c]] += n[c]
                for h, z in enumerate(conteo):
                    tv += abs(N * z - a * w[h])
                    t1 += abs(J * z - suma)
                if f == equilibrada:
                    ocupados = {h % J0 for h, z in enumerate(conteo) if z}
                    rechazo += a * sum(y for h, y in enumerate(masa) if h not in ocupados)
                    efectivos = sum(w[h] for h in range(J) if h % J0 not in ocupados)
                    efectivo += a * efectivos
                    falsos += a * sum(w[h] for h in range(J) if conteo[h])
            # TV y base se miden en unidades de 1/(2NS), T_f y T_0 de 1/(2JS).
            exigir(base <= tv and J * (tv - base) <= N * (t0 + t1), "triángulo", f, g)
            cambios[g] = t1
            if f == equilibrada:
                rechazos[g] = rechazo
                lejos = sum(abs(J * sum(w[h::J0]) - masa[h] * S) for h in range(J0))
                exigir(2 * abs(J * efectivo - S * rechazo) <= N * lejos, "cambio de ley")
            if not any(f):
                solo_y = max(solo_y, tv)
            maximos[ix] = max(maximos[ix], tv)
            suma_tv += tv
            ensayos += 1
        mejor_previo = max(mejor_previo, suma_tv)
        exigir(sum(cambios.values()) ** 2 <= 2 * r * L * J ** 3 * S * len(tablas) ** 2,
               "desviación media", f)
        frecuencias = [sum(a for a, n, suma in filas if n[c]) for c in indices]
        for c in indices:
            if f == equilibrada:
                exigir(frecuencias[c] <= d * sc[c], "cota por grupo", c)
            for g in tablas:
                for otro in range(g[c]):
                    g0 = g[:c] + (otro,) + g[c+1:]
                    exigir(abs(cambios[g] - cambios[g0]) <= 2 * J * sc[c], "sensibilidad", c)
                    if f == equilibrada:
                        exigir(J0 * abs(rechazos[g] - rechazos[g0]) <= 4 * J * frecuencias[c],
                               "sensibilidad del rechazo", c)
        if f == equilibrada:
            esperado = espurios = cardinal = 0
            for a, n, suma in filas:
                lista = [c for c in indices if n[c]]
                h = len(lista)
                cardinal += a * h
                cuenta = J ** (len(C) - h)
                esperado += a * cuenta * sum(z * (J - z) ** h for z in masa)
                fuera = S - sum(sc[c] for c in lista)
                espurios += a * (S * len(tablas) - fuera * (J - 1) ** h * cuenta)
            exigir(esperado == sum(rechazos.values()) and espurios == falsos, "colisiones")
            exigir(cardinal <= d * S and Q(esperado, J * N * len(tablas)) ** N >=
                   Q(J0 - 2, J0) ** cardinal, "Jensen")
            ambas = esperado
    # Se decide primero para cada mensaje en qué y aceptar, después se optimiza g.
    mascaras = list(product((0, 1), repeat=L))
    ventajas = [[sum(m[j] * (N * sum(B[i][j][h] for i in range(k)) - k * sc[h])
                     for j in range(L)) for m in mascaras] for h in indices]
    dual = max(sum(max(fila[t] for t in regla) for fila in ventajas)
               for regla in product(range(len(mascaras)), repeat=J))
    exigir(2 * dual == solo_y, "optimización dual")
    exigir(mejor_sin_tabla * len(tablas) <= mejor_previo < sum(maximos),
           "elección del primer mensaje tras la tabla")
    exigir(ambas > 0 and min(sc) > 0, "grupos vacíos")
    escala = 2 * S * N
    return (ensayos, str(Q(solo_y, escala)), str(Q(mejor_sin_tabla, escala)),
            str(Q(mejor_previo, escala * len(tablas))), str(Q(sum(maximos), escala * len(tablas))))


def escalas():
    a, b = Q(".582"), Q(".583")
    cortes = (36790, 36792, 36793, 36795, 36800, 36808, 36814, 36820)
    t, T, i, I, u, v, j, J = [Q(z, 100000) for z in cortes]
    exigir(t * sum(Q(1, factorial(k)) for k in range(10)) > 1, "corte")
    exigir(t < T < i < I < u < v < j < J and a * (1 - t) < i and J < b * (1 - T),
           "extremos de las franjas")
    exigir(2 - 2 * t - i - j - u == Q(".16013") < Q(".161") < 1 - T - I == Q(".26413"),
           "mensajes")
    z = Q(".001")
    d = 3 - 5 * b - z
    mu = 3 * b - 2 + d
    exigir(d == Q(".084") > b - Q(".5") and 3 * b - Q(7, 4) < b - Q(".5"),
           "retirada y colas")
    margen = max(mu, (5 * b - 3 + mu) / 2, (3 * b - 2 + d) / 2) + b - Q(".5")
    exigir(margen == -z / 2 < 0, "exponentes de transferencia")
    # Las ocho partes enteras se certifican con potencias enteras.
    pisos = (25989, 26003, 26011, 26025, 26061, 26119, 26162, 26205)
    for h, piso in zip(cortes, pisos):
        e = Q(12 * h, 100000)
        exigir(piso ** e.denominator <= 10 ** e.numerator < (piso + 1) ** e.denominator,
               "piso", h)
    return [tuple(x for x in range(inf + 1, sup + 1) if primo(x))
            for inf, sup in zip(pisos[::2], pisos[1::2])]


def cruces(n, familias, origen):
    # En el intervalo original se visitan solo los sitios de grado >= 2.
    primos = sum(familias, ())
    bits = {p: 1 << j for j, p in enumerate(primos)}
    mascaras = [sum(bits[p] for p in grupo) for grupo in familias]
    sitios = {}
    for p, q in combinations(primos, 2):
        residuo = origen[p] + p * ((origen[q] - origen[p]) * pow(p, -1, q) % q)
        pq = p * q
        par = bits[p] | bits[q]
        visitas = range(representante(residuo, pq), n + 1, pq)
        exigir(abs(pq * len(visitas) - n) < pq, "resto chino", p, q)
        for x in visitas:
            sitios[x] = sitios.get(x, 0) | par
    grados = Counter(tuple((v & m).bit_count() for m in mascaras) for v in sitios.values())
    w = sum(a * (sum(d) - 1) for d, a in grados.items())
    den = 1
    for p in primos:
        den *= p
    P, A, C, B = [sum(den // p for p in grupo) for grupo in familias]
    for j, F in ((1, A), (3, B)):
        error = mixto = var1 = var2 = norma1 = norma2 = 0
        for d, a in grados.items():
            g, h, z = [max(0, d[k] - 1) for k in (0, j, 2)]
            mixto += a * (d[0] * d[j] - g * h)
            error += a * abs(d[0] * d[j] * C ** 2 - z ** 2 * P * F)
            var1 += a * (g * C - z * P) ** 2
            var2 += a * (h * C - z * F) ** 2
            norma1 += a * (h * C) ** 2
            norma2 += a * (z * P) ** 2
        exigir(0 <= mixto <= w and error <= w * C ** 2 + isqrt(var1 * norma1)
               + isqrt(var2 * norma2), "sustitución de grados", j)
    return len(sitios), w


def aciertos(M, p, q, X, Y, u, v, t, restos):
    # Para cada segundo índice se resuelve en la primera progresión.
    salida = set()
    exigir(X.step == p and Y.step == q and len(X) < min(restos), "pasos", p, q)
    for c, a in restos.items():
        ip = pow(p, -1, c)
        for y in Y:
            base = v * y + t
            d = (base + u * X[0] - 1) // M
            fin = (base + u * X[-1] - 1) // M
            for vuelta in range(d, fin + u, u):
                l = (u * (a + vuelta * M - base) - X[0]) * ip % c
                if l >= len(X):
                    continue
                x = X[l]
                bruto = u * x + base
                if (bruto - 1) // M == vuelta:
                    exigir(representante(bruto, M) % c == a, "acierto", c, x, y)
                    salida.add((x, y, c))
    return salida


def filas():
    n, centro = 10 ** 12, 502100604321
    familias = escalas()
    P, A, C, B = familias
    origen = dict.fromkeys(sum(familias, ()), centro)
    origen[C[-1]] += P[0] * A[0]
    sitios, w = cruces(n, familias, origen)
    masas = [sum(Q(1, p) for p in grupo) for grupo in (P, A, B)]
    pares = activas = etiquetas = normal = elegida = una = truncadas = 0
    ley0 = ley1 = numerador = divisor = 0
    for p0, p, q in product(P, A, B):
        z0 = representante(centro, p0)
        M = 1 + (n - z0) // p0
        i0 = 1 + (centro - z0) // p0
        exigir(abs(p0 * M - n) < p0 and 4 ** 250 <= M ** 21 < 5 ** 250, "fila", p0)
        exigir(min(A) ** 500 > M ** 291 and max(B) ** 1000 < M ** 583, "escalas", p0)
        restos = {c: (1 + (origen[c] - z0) * pow(p0, -1, c)) % c for c in C}
        X = range(representante(i0, p), M + 1, p)
        Y = range(representante(i0, q), M + 1, q)
        u, v = 1 - 2 * (p % 3 == 1), 1 - 2 * (q % 3 == 2)
        t = representante(restos[C[-1]], C[-1]) - (u + v) * i0
        if (p0, p, q) == (P[0], A[0], B[0]):
            t = i0 - u * (i0 + p) - v * (i0 + q)
        partes = {c: (j // 2 + p0 + p + q) % 3 for j, c in enumerate(C)}
        # Se calculan las listas propias antes de mirar los aciertos.
        propias = {i: [partes[c] for c in C if (z0 + (i - 1) * p0 - origen[c]) % c == 0]
                   for i in set(X) | set(Y)}
        for i in set(X) | set(Y):
            exigir(propias[i] == [partes[c] for c in C if i % c == restos[c]], "visita", i)
        directos = aciertos(M, p, q, X, Y, u, v, t, restos)
        reversos = aciertos(M, q, p, Y, X, v, u, t, restos)
        exigir(directos and directos == {(x, y, c) for y, x, c in reversos},
               "inversión", p0, p, q)
        S = len(directos)
        celdas = Counter((x, y) for x, y, c in directos)
        exitos = reales = 0
        for x, y in celdas:
            z = representante(u * x + v * y + t, M)
            destinos = [partes[c] for c in C if z % c == restos[c]]
            exigir(len(destinos) == celdas[x, y], "etiquetas de salida", x, y)
            permitidas = set(propias[x] + propias[y])
            coincidencias = sum(h in permitidas for h in destinos)
            elegida += coincidencias
            if coincidencias:
                exitos += 1
                reales += len(destinos)
                una += len(destinos) * bool(set(destinos) & set(propias[x][:1] + propias[y][:1]))
                truncadas += len(destinos) * bool(set(destinos) & set(propias[x][:4] + propias[y][:4]))
        peso = Q(1, p0 * p * q) / (masas[0] * masas[1] * masas[2])
        N = len(X) * len(Y)
        ley0 += peso * Q(exitos, N)
        ley1 += peso * Q(reales, S)
        numerador += peso * Q(reales, N)
        divisor += peso * Q(S, N)
        pares += N
        activas += len(celdas)
        etiquetas += S
        normal += reales
    exigir(activas < etiquetas and 0 < elegida < normal and una <= truncadas < normal,
           "etiquetas, soporte y listas")
    exigir(0 < ley0 < ley1 < 1 and ley1 != numerador / divisor, "normalización por pareja")
    return (sitios, w, pares, activas, etiquetas, normal, elegida, una, truncadas,
            (10 ** 9 * ley0) // 1, (10 ** 9 * ley1) // 1)


def principal():
    if sys.argv[1:] == ["--self-test"]:
        congruencias(True)
        return 1
    if sys.argv[1:]:
        return 2
    print("CONTROL_OK", dilataciones(), arcos(), congruencias(), fases(), mensajes(), filas())
    return 0


if __name__ == "__main__":
    try:
        sys.exit(principal())
    except Desacuerdo as error:
        print("VIOLATION:", error)
        sys.exit(10)
