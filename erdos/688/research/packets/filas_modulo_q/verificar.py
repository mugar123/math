#!/usr/bin/env python3
"""B-371. Contrastes enteros de las fórmulas, sin extrapolación asintótica."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd, isqrt, prod


class Desviacion(Exception):
    """Fallo de una comprobación identificable."""


def exigir(condicion, nombre):
    if not condicion:
        raise Desviacion(nombre)


def primo(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def margenes():
    a, b = F(".582"), F(".5821")
    u, v = F(".367880"), F(".367882")
    k, h = 1 - b, 2 * a - 1
    m, w = 2 * b - 1, F(".0012")
    z, t = F(".05"), F(".072")
    coste = b - a
    var = lambda d: b - h + F(d - 1, d) * (coste - k)
    lista = [
        u * sum(F(1, factorial(j)) for j in range(10)) > 1,
        u < v < a / (1 + a),
        k > F(7, 10) * b,
        3 * k - 2 * b > F(".089"),
        2 * (1 - a) + coste - a == F(".2541"),
        F(".2541") - k == -F(".1638"),
        b - 4 * h == -F(".0739"),
        3 * h < a,
        7 * h < 2 * b,
        var(3) + F(2, 3) * w < F(".141"),
        var(3) < F(".1399"),
        var(7) < F(".060"),
        2 * coste + F(".0004") < 7 * F(".0001"),
        w - F(".02") + 2 * F(".006") < 0,
        w - F(".1627") + 2 * F(".075") < 0,
        (2 * w + 2 * F(".075")) * F(101, 100) < F(".16") < a / 3,
        (w + 2 * F(".006")) * F(101, 100) - 4 * F(".006") < 0,
        F(".141") + w / 3 < 2 * F(".075"),
        m / 3 + t < h,
        m / 6 < z,
        3 * z * F(101, 100) < F(".155") < min(a / 3, F(".1638")),
        1 - a - k + coste == F(".0002"),
        b * F(".0001") < F(".0001"),
        4 * F(".0003") - a == -F(".5808"),
        8 * t - F(".5808") < -F(".004"),
        F(".1399") - 2 * t < -F(".004"),
        m * F(5, 6) - 2 * t < 0,
        m * F(7, 2) - F(".5808") < 0,
        m / 6 + F(".0003") - z < 0,
        F(".0601") - 2 * z < 0,
        F(".9") - 4 * F(".2") > 0,
        F(".9") * F(".2") > F(".17"),
        F(".01") + k + F(".145") < a,
        F(".01") + 4 * F(".145") > b,
    ]
    for j, valor in enumerate(lista, 1):
        exigir(valor, f"margen racional {j}")
    return len(lista)


def altura(q, razon):
    for h in range(1, q):
        for v in range(1, h + 1):
            u = (v * razon + q // 2) % q - q // 2
            if u and abs(u) <= h:
                exigir(gcd(u, v) == 1, "vector mínimo no primitivo")
                return h, u, v
    raise Desviacion("altura ausente")


def caminos():
    q = 11
    universo = tuple(range(1, q))
    razon = {(x, y): y * pow(x, -1, q) % q for x in universo for y in universo}
    alturas = {z: altura(q, z)[0] for z in universo}
    pruebas = 0
    for b in range(1, max(alturas.values()) + 1):
        pares = [i for i in range(-b, b + 1) if i]
        fact = Counter(i * j for i in pares for j in pares)
        dos = Counter()
        for u, v in product(fact, repeat=2):
            dos[u * pow(v, -1, q) % q] += fact[u] * fact[v]
        for mascara in range(1, 1 << (q - 1)):
            grupo = [x for x in universo if mascara & (1 << (x - 1))]
            grados = [sum(alturas[razon[x, y]] <= b for y in grupo)
                      for x in grupo]
            izq = sum(z * z for z in grados)
            der = sum(dos[razon[x, y]] for x in grupo for y in grupo)
            exigir(sum(grados) ** 2 <= len(grupo) * izq, "Cauchy de caminos")
            exigir(izq <= der, "productos de dos aristas")
            pruebas += 1
    return pruebas


def reticulas():
    pruebas = 0
    for q in (13, 29, 53, 101):
        for z in range(1, q):
            h, u, v = altura(q, z)
            exigir(h <= isqrt(q) + 1, "altura de Dirichlet")
            for k in (isqrt(q) + 1, q // 3):
                pos = [i for i in range(-k, k + 1) if i]
                traza = Counter()
                for i, j in product(pos, repeat=2):
                    if (z * i - j) % q == 0:
                        num = v * j - u * i
                        exigir(num % q == 0, "recta incongruente")
                        traza[num // q] += 1
                exigir(traza[0] == 2 * (k // h), "multiplicadores alineados")
                exigir(all(abs(l) * q <= 2 * h * k for l in traza),
                       "recta fuera de caja")
                comun = sum(all((d * pow(r, -1, q) % q) in {x % q for x in pos}
                                for d in (1, z)) for r in range(1, q))
                exigir(comun == sum(traza.values()), "intersección por direcciones")
                exigir(abs(F(4 * k * k, q - 1) - comun) <= F(10 * k, h),
                       "área corregida en caja finita")
                pruebas += 1
    return pruebas


def fila(m, p, a):
    return range(a % p or p, m + 1, p)


def listas():
    q, m = 101, 2500
    ps = [p for p in range(67, 196) if p != q and primo(p)]
    series = {p: tuple(fila(m, p, (p * p // 17) % p)) for p in ps}
    proy = {p: {x % q for x in xs} for p, xs in series.items()}
    for p, ys in proy.items():
        exigir(len(ys) == len(series[p]), "proyección no inyectiva")
    etiquetas = {r: {p for p in ps if r in proy[p]} for r in range(q)}
    cuentas = []
    for j in (1, 2, 3, 5, 8, 11, 40):
        directa = defaultdict(set)
        for z in range(-m, m + 1):
            if z and abs(z) * j < m and z % q:
                for p in ps:
                    if z % p == 0:
                        directa[z % q].add(p)
        testigos = defaultdict(dict)
        for p in ps:
            limite = (m - 1) // (j * p)
            for t in range(-limite, limite + 1):
                if t:
                    testigos[t * p % q][p] = t
        for z in range(1, q):
            exigir(directa[z] == set(testigos[z]), "lista estricta")
            exigir((len(directa[z]) - 1) * q * j <= 2 * m,
                   "cardinal de lista corta")
        cuentas.append(testigos)
    f = cuentas[0]
    lineales = externos = suprimidos = 0
    for x, y in product(range(1, q), repeat=2):
        h, u, v = altura(q, y * pow(x, -1, q) % q)
        for p in set(f[x]) & set(f[y]):
            t, s = f[x][p], f[y][p]
            if v * s == u * t:
                exigir(t % v == 0 and s % u == 0, "divisibilidad en la recta")
                w = p * (t // v)
                exigir(w * v % q == x and 0 < abs(w) * h < m, "lista reducida")
                if 2 < h <= 8:
                    pasa = lambda valor: all(valor % d != 0 for d in range(3, 9))
                    exigir(not (pasa(t) and pasa(s)), "no se excluyó el divisor medio")
                    suprimidos += 1
                lineales += 1
            else:
                exigir((v * s - u * t) % q == 0, "múltiplo externo")
                externos += 1
    exigir(lineales * externos * suprimidos > 0, "falta una rama aritmética")
    for x, y in combinations(range(q), 2):
        exigir(etiquetas[x] & etiquetas[y] <= set(f[(y - x) % q]),
               "dos restos en una progresión")
    pesos = {p: 1 + p % 5 for p in ps}
    masas = [sum(pesos[p] for p in etiquetas[r]) for r in range(q)]
    for t in (1, 4, 8, 16, 32, 64):
        zona = {r for r in range(q) if t <= masas[r] < 2 * t}
        s = {p: len(proy[p] & zona) for p in ps}
        segundo = sum(pesos[p] * s[p] ** 2 for p in ps)
        expandido = sum(masas[r] for r in zona)
        expandido += sum(pesos[p] for r in zona for v in zona - {r}
                         for p in etiquetas[r] & etiquetas[v])
        exigir(expandido == segundo, "expansión del segundo momento local")
        exigir((t * len(zona)) ** 2 <= sum(pesos.values()) * segundo,
               "Cauchy de las progresiones")
    return lineales, externos, suprimidos


def momentos():
    total = 0
    for q, h in ((11, 2), (43, 3), (101, 4), (173, 5)):
        for potencia in (3, 7):
            coef = Counter(prod(tupla) for tupla in product(range(1, h + 1),
                                                              repeat=potencia))
            por_resto = Counter()
            for n, valor in coef.items():
                por_resto[n % q] += valor
            mod = sum(x * x for x in por_resto.values())
            entero = sum(x * x for x in coef.values())
            exigir(mod >= entero and (h ** potencia >= q or mod == entero),
                   "ortogonalidad multiplicativa")
            aditivo = q * mod - h ** (2 * potencia)
            sin_principal = (q - 1) * mod - h ** (2 * potencia)
            exigir(0 <= sin_principal <= aditivo, "retirada del principal")
            exigir(aditivo - sin_principal == mod, "normalización de medias")
            total += sum(coef.values())
    return total


def compresion():
    q, m = 1009, 290000
    ps = [p for p in range(701, 1820) if primo(p) and p != q]
    factores = [2, 3, 5, 7]
    divisores = [i for i in range(1, 211) if 210 % i == 0]
    total = retenidos = 0
    for h in (1, 2):
        cajas = defaultdict(lambda: defaultdict(dict))
        minimo = prod(factores[:h])
        for p in ps:
            n = m // (10 * p)
            cotas = {p * s * pow(j, -1, q) % q for s in range(1, n // minimo + 1)
                     for j in divisores}
            for i in divisores:
                for t in range(1, n + 1):
                    comunes = [l for l in factores if gcd(i, t) % l == 0]
                    if len(comunes) < h:
                        continue
                    d = prod(comunes[:h])
                    beta = p * t * pow(i, -1, q) % q
                    exigir(i // d in divisores and t // d <= n // minimo,
                           "reducción del denominador")
                    exigir(beta in cotas and beta * i % q == p * t % q,
                           "cociente no representado")
                    cajas[beta][i][p] = t
                    total += 1
        exigir(cajas, "ninguna familia comprimida")
        beta, bloques = max(cajas.items(), key=lambda par: sum(map(len, par[1].values())))
        elegidos = sorted({p for grupo in bloques.values() for p in grupo})
        central = tuple(fila(m, q, 53))
        centros = {p: central[(j + len(central) // 3) % len(central)] for j, p in enumerate(elegidos)}
        for i, grupo in bloques.items():
            yy = Counter()
            xx = Counter()
            for p, t in grupo.items():
                x = centros[p]
                y = x + p * t
                exigir(y % q == (53 + beta * i) % q, "residuo alternativo")
                if m <= 4 * x <= 2 * m:
                    exigir(y in fila(m, p, x) and y <= m, "salida del intervalo")
                    xx[x] += 1
                    yy[y] += 1
            retenidos += sum(xx[centros[p]] == yy[centros[p] + t * p] == 1
                             for p, t in grupo.items())
    exigir(retenidos > 0, "visitas disjuntas vacías")
    return total, retenidos


def cuatro(alterar):
    q, n = 1000003, 22500
    m = q * n
    ps = (976009, 1015039, 1034729, 950527)
    exigir(all(primo(j) for j in (q,) + ps), "primos del ejemplo")
    z = 10001
    exigir((z - 1) ** 3 < q ** 2 <= z ** 3, "umbral del cajón")
    listas_q = []
    cortas = []
    proy = []
    for j, p in enumerate(ps):
        c = (n // 2 + j) * q
        exigir(1 <= c - z * p and c + z * p <= m, "margen central")
        k = (m - 1) // p
        listas_q.append({p * t % q for t in range(-k, k + 1) if t})
        cortas.append({p * t % q for t in range(-z, z + 1) if t})
        proy.append({x % q for x in fila(m, p, c)})
    ternas = []
    for indices in combinations(range(4), 3):
        amb = set.intersection(*(cortas[i] for i in indices))
        reales = set.intersection(*(proy[i] for i in indices))
        exigir(amb and 0 not in amb and amb <= reales, "terna sin alternativa")
        ternas.append(len(amb))
    if alterar:
        listas_q[-1] = listas_q[-2].copy()
    exigir(not set.intersection(*listas_q), "la cuarta consulta deja una diferencia")
    exigir(set.intersection(*proy) == {0}, "la cuaterna no determina la clase")
    return tuple(ternas)


def principal():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", help="repetir el tercer vecino")
    argumentos = parser.parse_args()
    try:
        datos = (margenes(), caminos(), reticulas(), listas(), momentos(),
                 compresion(), cuatro(argumentos.self_test))
    except Desviacion as error:
        print(f"VIOLATION: {error}")
        return 10
    print("CONTROL_OK margenes=%d caminos=%d cajas=%d intersecciones=%s "
          "productos=%d compresion=%s ternas=%s" % datos)
    return 0


if __name__ == "__main__":
    raise SystemExit(principal())
