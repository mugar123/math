#!/usr/bin/env python3
"""B-338. Identidades en enteros y racionales. Solo biblioteca estándar."""

from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import gcd, isqrt, lcm, prod
from sys import argv


def exigir(condicion, *datos):
    if not condicion:
        print("VIOLATION:", *datos)
        raise SystemExit(10)


def primo(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def logaritmo(x):
    z = (x - 1) / (x + 1)
    k = 34
    centro = 2 * sum(z ** (2 * j + 1) / (2 * j + 1) for j in range(k))
    resto = 2 * abs(z) ** (2 * k + 1) / ((2 * k + 1) * (1 - z * z))
    return centro - resto, centro + resto


def constantes():
    margen = (logaritmo(F(10, 9))[0] / 7 + logaritmo(F(35, 32))[0]
              + F(9, 7) * logaritmo(F(15, 16))[0])
    coste = -1 - logaritmo(F(35999, 100000))[0]
    exigir(margen > F(2168556, 10**8), "filas", margen)
    exigir(coste < F(2168, 10**5), "coste", coste)
    kappa = F(1, 10**6)
    d = F(1, 50000)
    ahorro = F(1, 100000)
    exigir(2 * F(1, 40000) - d - kappa > ahorro, "divisores menores")
    exigir(d - kappa > ahorro, "divisores mayores")
    beta = F(1, 40)
    delta = F(1, 2500)
    eta = F(1, 50)
    ganancia = ((F(11, 10) - 1 - eta) * beta - 2 * delta) / 4
    exigir(ganancia == F(3, 10000) and min(beta * eta, ganancia) > F(1, 5000),
           "amplificacion", ganancia)
    exigir(1 + 2 * delta - beta * (1 + eta) < 1, "intervalo de productos")
    exigir(1 - F(1, 20000) > 2 * (F(1, 2) - delta), "conductor")
    exigir(4 - F(24, 6) + F(3, 2) < F(29, 10), "potencias")
    exigir(40 - 24 - 6 > 4, "razones")
    return int(10**12 * margen), int(10**12 * coste)


def colision(h, k, p, a, q, b, mutar=False):
    fila_p = {(a + i * p) % h: i for i in range(k)}
    fila_q = {(b + i * q) % h: i for i in range(k)}
    exigir(len(fila_p) == k and len(fila_q) == k, "indices", h, k, p, q)
    comunes = sorted((fila_p[x], fila_q[x]) for x in fila_p if x in fila_q)
    signos = (1,) if mutar else (1, -1)
    diferencias = {(u, r * v) for u in range(1, k) for v in range(1, k)
                   for r in signos if (u * p - r * v * q) % h == 0}
    exigir(len(comunes) <= 1 + len(diferencias),
           "primer indice", h, k, p, q, len(comunes), len(diferencias))
    if comunes:
        i, j = comunes[0]
        testigos = {(s - i, t - j) for s, t in comunes[1:]}
        exigir(testigos <= diferencias and len(testigos) == len(comunes) - 1,
               "testigos", h, k, comunes)
    return len(comunes), len(diferencias)


def cuadrado(cuenta):
    return sum(v * v for v in cuenta.values())


def estratos(h, pasos, pesos, nu):
    total = sum(pesos.values()) * len(pasos)
    aporte = F(0)
    for d in range(1, h + 1):
        if h % d:
            continue
        m = h // d
        pmod = Counter(p % m for p in pasos)
        wmod = Counter()
        for t, w in pesos.items():
            if gcd(t, h) == d:
                wmod[t // d % m] += w
        unidades = [i for i in range(m) if gcd(i, m) == 1]
        valores = Counter({x: 0 for x in unidades})
        for x, u in pmod.items():
            for y, v in wmod.items():
                valores[x * y % m] += u * v
        exigir(all(valores[x] == nu[x * d] for x in unidades),
               "producto", h, d, pmod, wmod)
        masa = sum(valores.values())
        phi = len(unidades)
        no_principal = phi * cuadrado(valores) - masa**2
        exigir(no_principal >= 0, "energia", h, d)
        aporte += F(h, phi) * ((F(masa, total) - F(phi, h))**2
                               + F(no_principal, total**2))
    exigir(aporte == F(h * cuadrado(nu), total**2) - 1,
           "estratos", h, pesos, aporte)


def proyeccion(n, h):
    m = n**3
    k = n // 2
    pasos = [p for p in range(n*n + 1, 2*n*n + 1) if primo(p) and gcd(p, h) == 1]
    a = {p: 1 + (m + (p // 3) ** 2) % p for p in pasos}
    exigir(h > k and len(pasos) > 1, "parametros", n, h)
    for p in pasos:
        exigir(a[p] + (k - 1) * p <= m, "longitud", p)
    sitios = Counter((a[p] + i * p) % h for p in pasos for i in range(k))
    suma = 0
    mayores = 0
    for p in pasos:
        for q in pasos:
            encuentros, cota = colision(h, k, p, a[p], q, a[q])
            suma += encuentros
            mayores += cota
    positivos = Counter(i * p % h for p in pasos for i in range(1, k))
    estratos(h, pasos, {i: 1 for i in range(1, k)}, positivos)
    reflejo = sum(positivos[x] * positivos[-x % h] for x in positivos)
    exigir(suma == cuadrado(sitios), "diagonal", n, h)
    exigir(mayores == cuadrado(positivos) + reflejo <= 2 * cuadrado(positivos),
           "signos", n, h)
    exigir(suma <= len(pasos)**2 + mayores, "cota con ancla", n, h)
    r = (k + 1) // 2
    pesos = {i: r - i for i in range(1, r)}
    triangulo = Counter()
    centro = Counter()
    no_nulos = Counter()
    for p in pasos:
        for j, l in product(range(r), repeat=2):
            z = (j - l) * p
            triangulo[(a[p] + (r - 1) * p + z) % h] += 1
            centro[z % h] += 1
            if j > l:
                no_nulos[z % h] += 1
    estratos(h, pasos, pesos, no_nulos)
    exigir(set(triangulo) <= set(sitios), "indices triangulares", n, h)
    exigir(centro[0] == r * len(pasos), "atomo", n, h)
    exigir(cuadrado(triangulo) <= cuadrado(centro)
           <= centro[0]**2 + 4 * cuadrado(no_nulos), "mayorante", n, h)
    return suma, mayores, len(sitios), centro[0]


def dos_periodos():
    m, h, k = 420, 28, 42
    g = gcd(h, k)
    cantidad = Counter((x % h, x % k) for x in range(m))
    exigir(all(cantidad[a, b] == (m // lcm(h, k) if (a - b) % g == 0 else 0)
                for a in range(h) for b in range(k)), "fibras", g)
    peso = {x: 1 + (x * 7) % 13 for x in range(m)
            if (x % h) % 5 <= 1 and (x % k) % 7 <= 2}
    total = sum(peso.values())

    def marginal(d):
        c = Counter()
        for x, v in peso.items():
            c[x % d] += v
        return c

    p, q, r = marginal(h), marginal(k), marginal(g)
    cobertura = sum(x % h in p and x % k in q for x in range(m))
    energias = []
    producto = F(0)
    for z in range(g):
        u = F(sum(a % g == z for a in p), h // g)
        v = F(sum(b % g == z for b in q), k // g)
        producto += u * v / g
    for d, c in ((h, p), (k, q)):
        e = F(d * cuadrado(c), total**2)
        coste = sum(F(d * r[z]**2, total**2 * sum(b % g == z for b in c)) for z in r)
        exigir(coste <= e, "Cauchy en fibras", d)
        energias.append(e)
    exigir(producto == F(cobertura, m) and producto * prod(energias) >= 1,
           "interseccion", producto, energias)
    return cobertura, total


def fases():
    bloques = (8, 9, 5)
    l = prod(bloques)
    coef = [l // b * pow(l // b, -1, b) for b in bloques]
    pruebas = 0
    for x in (17, 91, 123, 191, 232):
        trozos = [F(x % b * c % l, l) for b, c in zip(bloques, coef)]
        exigir(sum(trozos) % 1 == F(x, l), "fase", x)
        for indices in ((0,), (0, 1), (1, 2)):
            d = prod(bloques[i] for i in indices)
            y = sum(int(trozos[i] * l) for i in indices) % d
            exigir(y == x % d, "cifras", d, x)
            pruebas += 1
    return pruebas


def particion():
    puntos = list(product(range(3), repeat=3))
    f = {x: int((x[0] + x[1] + x[2]) % 3 == 0) for x in puntos}
    etiquetas = {x: () for x in puntos}

    def media():
        cuenta = Counter(etiquetas.values())
        nivel = Counter()
        for x in puntos:
            nivel[etiquetas[x]] += f[x]
        return {x: F(nivel[etiquetas[x]], cuenta[etiquetas[x]]) for x in puntos}

    g = media()
    for j in range(3):
        caras = {x: tuple(int(x[(i + 1) % 3] == j and x[(i + 2) % 3] == j)
                          for i in range(3)) for x in puntos}
        correlacion = sum((f[x] - g[x]) * prod(caras[x]) for x in puntos)
        etiquetas = {x: etiquetas[x] + caras[x] for x in puntos}
        nuevo = media()
        incremento = sum(nuevo[x]**2 - g[x]**2 for x in puntos)
        exigir(incremento == sum((nuevo[x] - g[x])**2 for x in puntos)
               and incremento * len(puntos) >= correlacion**2, "energia de las caras", j)
        g = nuevo
    return len(set(etiquetas.values()))


def cortas():
    m, k = 12**3, 4
    modulos = (5, 7, 11)
    h = prod(modulos)
    exigir(k * h <= m, "tamano del ciclo")
    longitudes = []
    for p in (433, 449, 461, 503, 641, 929):
        exigir(primo(p) and m < k * p <= k * m, "primo corto", p)
        a = 0
        for d in modulos:
            prohibidos = {-i * p % d for i in range(k)}
            v = next(z for z in range(d) if z not in prohibidos)
            a += v * (h // d) * pow(h // d, -1, d)
        a = (a - 1) % h + 1
        fila = range(a, m + 1, p)
        exigir(a <= p and len(fila) <= k and all(gcd(x, h) == 1 for x in fila),
               "fila corta completa", p, a)
        longitudes.append(len(fila))
    return tuple(longitudes)


def razones():
    repeticiones = Counter()
    p = 101
    for i, j, s, t in permutations(range(1, 9), 4):
        u, v, w = j - i, s - i, t - i
        c, d = v * (u - w), w * (u - v)
        razon = F(c, d)
        repeticiones[razon] += 1
        a, b = razon.numerator, razon.denominator
        exigir(((a - b)*v - a*u) * ((a - b)*w + b*u) == -a*b*u*u,
               "factorizacion", u, v, w)
        paquete = prod(gcd(x, y) for x in (v, u - w) for y in (w, u - v))
        exigir(paquete % gcd(c, d) == 0, "producto de divisores", c, d)
        imagen = (t - i) * (j - s) * pow((t - s) * (j - i), -1, p) % p
        exigir((b - a) * imagen % p == b % p, "polo", u, v, w)
        cocientes = set()
        for z in (0, 9, 10, 11):
            y = (z - i) * (j - s) * pow((z - s) * (j - i), -1, p) % p
            r = (z - i) * (z - j) * pow((z - t) * (z - s), -1, p)
            cocientes.add(r * (y - imagen) * pow(y * (y - 1), -1, p) % p)
        exigir(len(cocientes) == 1 and 0 not in cocientes, "razon doble", i, j, s, t)
    return len(repeticiones), cuadrado(repeticiones)


def caracteres():
    cuentas = []
    for p in (5, 7, 13, 17):
        signo = {x: (0 if x == 0 else 1 if pow(x, (p - 1) // 2, p) == 1 else -1)
                 for x in range(p)}
        valores = [sum(signo[(y * (y - 1)) % p] * signo[(y - t) % p] for y in range(p))
                   for t in range(p)]
        jacobi = sum(signo[y] * signo[(1 - y) % p] for y in range(p))
        esperado = p * (p - 2) - jacobi**2
        exigir(sum(x*x for x in valores) == esperado and jacobi**2 == 1,
               "segundo momento", p, valores)
        cuentas.append(esperado)
    return tuple(cuentas)


def derivada():
    cantidad = 0
    for p, l in ((2, 6), (3, 4), (5, 3), (7, 2)):
        m, r = p**l, l // 2
        paso = p**(l - r)
        for b in ((1, 3, 5, 7), (0, 0, 2, 3), (0, 3, 6, 3), (1, 2, 4, 8)):
            def valor(x):
                return (x + b[0]) * (x + b[1]) * pow((x + b[2]) * (x + b[3]), -1, m) % m

            for x in range(paso):
                if any((x + c) % p == 0 for c in b):
                    continue
                deriv = sum(s * pow(x + c, -1, m) for s, c in zip((1, 1, -1, -1), b))
                for z in range(p**r):
                    exigir(valor(x + z*paso) == valor(x) * (1 + z*paso*deriv) % m,
                           "derivada", m, b, x, z)
                    cantidad += 1
    return cantidad


def principal():
    prueba = colision(12, 3, 37, 1, 47, 3, "--self-test" in argv)
    exigir(prueba == (3, 2), "signos de la segunda fila", prueba)
    ejemplos = [proyeccion(n, h) for n, h in ((8, 25), (8, 64), (17, 240), (17, 289))]
    print("CONTROL_OK", constantes(), ejemplos, dos_periodos(), fases(), particion(),
          cortas(), razones(), caracteres(), derivada())


if __name__ == "__main__":
    principal()
