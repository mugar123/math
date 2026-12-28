#!/usr/bin/env python3
"""B-372. Pruebas independientes con enteros y fracciones, sin muestreo."""

import sys
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, factorial, gcd, isqrt, prod


class Fallo(ValueError):
    """Etiqueta de la comprobación que falló."""


def exigir(condicion, nombre):
    if not condicion:
        raise Fallo(nombre)


@cache
def primos(n):
    vivos = bytearray([1]) * (n + 1)
    for p in range(2, isqrt(n) + 1):
        if vivos[p]:
            for i in range(p*p, n + 1, p):
                vivos[i] = 0
    return tuple(i for i in range(2, n + 1) if vivos[i])


@cache
def divisores(n):
    return tuple(k for k in range(1, n + 1) if n % k == 0)


@cache
def mu(n):
    return int(n == 1) if n <= 1 else -sum(mu(r) for r in divisores(n)[:-1])


@cache
def criba(w):
    return prod(primos(w)), prod(p - 1 for p in primos(w))


def libres(m, y):
    a = set(range(1, m + 1))
    for p in primos(m):
        if p > y:
            a.difference_update(range(p//3 + p % 7, m + 1, p))
    return sorted(a)


def espectro(error=""):
    """Proyección primitiva de las cuentas, incluido su signo, y energía por q."""
    m, y, k, dmax = 125, 10, 3, 10
    exigir(dmax**25 <= m**12 < (dmax+1)**25 and
           y**100 <= m**49 < (y+1)**100, "suelos")
    a = libres(m, y)
    py, fy = criba(y)
    pk, _ = criba(k)
    poblacion = {}
    primitiva = {}
    energia = {}
    cuentas = {}
    coef = {}
    zonas = [0, 0, 0]
    pares = 0
    veces = Counter()
    for d in range(1, dmax + 1):
        n = d*py
        for q in divisores(n):
            if q not in poblacion:
                h = Counter(-x % q for x in a)
                poblacion[q] = [h[i] for i in range(q)]
                energia[q] = q*sum(v*v for v in h.values()) - sum(
                    energia[r] for r in divisores(q)[:-1])
                exigir(energia[q] >= 0, "energía primitiva")
                primitiva[q] = [sum(mu(q//r)*r*poblacion[r][i % r] for r in divisores(q))
                                 for i in range(q)]
        for w in (k, y):
            pw, fw = criba(w)
            h = [0]*(d*pw)
            for t in range(pw):
                if gcd(t, pw) == 1:
                    for x in a:
                        h[(d*t-x) % len(h)] += d*pw*(fy//fw)
            cuentas[d, w] = h
            for q in divisores(n):
                b = q//d
                c = Q(0)
                if q % d == 0 and pw % b == 0:
                    c = Q(fy*mu(b), prod(p-1 for p in primos(w) if b % p == 0))
                    for p in primos(w):
                        if d % p == 0 and (b % p or error == "solapamiento"):
                            if error != "factor" or p <= k or pk % b:
                                c *= Q(p, p-1)
                coef[d, w, q] = c
        deltas = []
        for w in (k, y):
            v = [0]*n
            for r in divisores(d):
                h = cuentas[r, w]
                for i, t in enumerate(h*(n//len(h))):
                    v[i] += mu(d//r)*t
            deltas.append(v)
        deltas.append([u-v for u, v in zip(deltas[1], deltas[0])])
        for j, v in enumerate(deltas):
            total = 0
            proy = {}
            for q in divisores(n):
                # De la media sobre cada fibra se quitan las proyecciones propias.
                proy[q] = [q*sum(v[i::q]) for i in range(q)]
                for r in divisores(q)[:-1]:
                    for i, t in enumerate(proy[r]*(q//r)):
                        proy[q][i] -= t
                ck, cy = coef[d, k, q], coef[d, y, q]
                c = (ck, cy, cy-ck)[j]
                if c:
                    veces[q] += 1
                    zonas[int(q*q > m) + int(q > m)] += 1
                for h, t in zip(primitiva[q], proy[q]):
                    exigir(t*c.denominator == n*c.numerator*h, "proyección")
                if error != "cola" or q <= m:
                    total += c*c*energia[q]
                pares += 1
            exigir(sum(t*t for t in v) == n*total, "cola")
    exigir(all(zonas) and max(veces.values()) > 3, "rango")
    return len(a), pares, tuple(zonas), max(veces.values())


def ramas(sitios, p, j, escala):
    """Densidades enteras por los primeros i dígitos, hasta i=j."""
    filas = [[0] * p**j]
    for x in sitios:
        filas[0][-x % (p**j)] += 1
    for i in range(j-1, -1, -1):
        filas.append([sum(filas[-1][r::p**i]) for r in range(p**i)])
    return [[v*escala*p**i for v in nivel] for i, nivel in enumerate(reversed(filas))]


def padres(error=""):
    m = 64*81*25
    a = [x for x in range(1, m + 1) if x % 16 and (x-1) % 27 and (x-3) % 25]
    casos = descensos = hijos = 0
    for p, b, j in ((2, 3, 5), (3, 2, 4), (5, 216*7, 2)):
        grupos = [[] for _ in range(b)]
        for x in a:
            grupos[x % b].append(x)
        for grupo in grupos:
            f = ramas(grupo, p, j, b)
            techo = max(map(max, f))
            umbral = 2*len(a)//3
            caidas = 0
            for z in range(p**j):
                caidas += any(n[z % len(n)] < umbral for n in f)
            exigir((techo-umbral)*caidas <= (techo-f[0][0])*p**j, "parada")
            descensos += 0 < caidas < p**j
            casos += 1
            for nivel, sig in zip(f, f[1:]):
                for i, padre in enumerate(nivel):
                    sub = sig[i::len(nivel)]
                    exigir(sum(sub) == p*padre, "media de hijos")
                    if p <= 3:
                        for hijo in sub:
                            media = Q(sum(sub)-hijo, p-1)
                            exigir(media >= (padre if error == "hijo" else
                                   Q(p*padre-techo, p-1)), "hijo")
                            hijos += 1
    exigir(descensos > 0, "descensos")
    return casos, descensos, hijos


def potencias(error=""):
    m, y, k = 2**14, 128, 3
    a = libres(m, y)
    _, fy = criba(y)
    pk, fk = criba(k)
    norma, alpha = m*fy, len(a)*fy
    eps = alpha//40
    pruebas = cov = cortos = largos = mixtos = graves = 0
    conjuntos = []
    for z0 in (0, 7, 51):
        conjuntas = {}
        for p, j in ((2, 6), (3, 3), (5, 2), (7, 2), (11, 1), (61, 1)):
            exigir(p**j <= 64 < p**(j+1), "altura")
            n = p**(j+1)
            valores, arboles = [], []
            for w in (k, y):
                pw, fw = criba(w)
                resto = pw//p if p <= w else pw
                f = ramas([x for x in a if gcd(x+z0, resto) == 1],
                          p, j+1, pw*(fy//fw))
                arboles.append(f)
                valores.append([[nivel[t % len(nivel)] -
                                 (f[i+1][t % len(f[i+1])]//p if p <= w else 0)
                                 for t in range(n)] for i, nivel in enumerate(f[:-1])])
            for tipo in range(3):
                v = valores[tipo] if tipo < 2 else [
                    [x-y for x, y in zip(l, r)] for l, r in zip(valores[1], valores[0])]
                zetas = [[b-a for a, b in zip(l, r)] for l, r in zip(v, v[1:])]
                for i, z in enumerate(zetas):
                    paso = p**(i + (error == "filtración"))
                    exigir(all(sum(z[r::paso]) == 0 for r in range(paso)), "filtración")
                    exigir(z == z[:p**(i+2)] * (n//p**(i+2)), "dependencia")
                    pruebas += paso
                for i, (l, r) in enumerate(zip(zetas, zetas[1:]), 1):
                    cruzado = sum(x*y for x, y in zip(l, r))
                    cov += cruzado != 0
                    if tipo < 2:
                        # f_i representa p X_i/(p-1) si la criba incluye p.
                        f, g = arboles[tipo][i:i+2]
                        cuadrado = sum((g[t % len(g)]-f[t % len(f)])**2 for t in range(n))
                        if p <= (k, y)[tipo]:
                            exigir((p-(error == "covarianza"))*cruzado == -cuadrado,
                                   "covarianza")
                        else:
                            exigir(cruzado == 0, "ortogonalidad")
                energia = sum(t*t for z in zetas for t in z)
                listas = (zetas,) if error == "paridad" else (zetas[::2], zetas[1::2])
                for lista in listas:
                    cuadrados = sum(t*t for z in lista for t in z)
                    suma = [0]*n
                    maximos = [0]*n
                    for z in lista:
                        suma = [a+b for a, b in zip(suma, z)]
                        maximos = [max(a, abs(b)) for a, b in zip(maximos, suma)]
                    exigir(sum(t*t for t in suma) == cuadrados, "paridad")
                    exigir(sum(t*t for t in maximos) <= 4*cuadrados, "Doob")
                exigir(sum(max(abs(t[0]-x) for x in t)**2 for t in zip(*v))
                       <= 8*energia, "máximo completo")
            if p <= k:
                continue
            v = valores[0]
            limite = Q(2*pk*norma, fk)
            for h in range(j+1):
                for r in range(p**h):
                    if any(f[r] < alpha-eps for f in v[:h+1]):
                        continue
                    cortos += h == j
                    largos += h < j
                    hojas = range(r, p**j, p**h)
                    detenidos = [next((f[t] for f in v[h:] if f[t] < alpha-2*eps),
                                      v[-1][t]) for t in hojas]
                    exigir(sum(detenidos) == len(hojas)*v[h][r], "parada larga")
                    bien = sum(u >= alpha-2*eps for u in detenidos)
                    exigir(bien*limite >= eps*len(hojas), "éxito largo")
                    mixtos += 0 < bien < len(hojas)
                    graves += 2*bien < len(hojas)
                    if error == "mitad":
                        exigir(2*bien >= len(hojas), "mitad")
                    if h == int(p <= 8) and p not in conjuntas and p != 61:
                        conjuntas[p] = h, r, bien, v
            if v[0][0] >= alpha-eps//2:
                exitos = sum(u >= alpha-eps for u in v[1][:p])
                exigir(sum(v[1][:p]) == p*v[0][0] and
                       2*exitos*limite >= p*eps, "mínimo simple")
        exigir(len(conjuntas) == 3, "prefijos comunes")
        periodo = pk*prod(p**h for p, (h, _, _, _) in conjuntas.items())
        base = next(z for z in range(z0 % pk, periodo, pk)
                    if all(z % p**h == r for p, (h, r, _, _) in conjuntas.items()))
        paso = periodo*(5 if error == "producto" else 1)
        comunes = sum(all(all(f[z % len(f)] >= alpha-2*eps for f in v)
                          for _, _, _, v in conjuntas.values())
                      for z in range(base, base+paso*385, paso))
        exacto = prod(b for _, _, b, _ in conjuntas.values())
        exigir(comunes == exacto, "producto")
        conjuntos.append(comunes)
    exigir(cov and cortos and largos and mixtos and graves and conjuntos, "testigos")
    return pruebas, cov, cortos, largos, mixtos, graves, tuple(conjuntos)


def eleccion(error=""):
    """Subfamilia de (10) con densidades realizadas por capas periódicas."""
    ps = (3, 5, 7, 11, 13, 17, 19, 23)
    aristas = ((3, 5), (3, 7), (3, 23), (5, 11), (7, 13), (11, 17), (13, 19), (17, 19))
    modulos = [(p,) for p in ps] + list(aristas)
    totales, vivos = Counter(), Counter()
    for estado in product(range(3), repeat=len(ps)):
        r = dict(zip(ps, estado))
        signo = {p: (1, -1, 0)[r[p]] for p in ps}
        multiplicidad = prod(p-2 if r[p] == 2 else 1 for p in ps)
        altura = 128 + (1, 1, -2)[r[3]] + 2*sum(signo[p]*signo[q] for p, q in aristas)
        exigir(0 <= altura <= 256, "altura de capa")
        for s in [()] + modulos:
            clave = s, tuple(r[p] for p in s)
            vivos[clave] += altura*multiplicidad
            totales[clave] += 256*multiplicidad
    v = {clave: Q(u, totales[clave]) for clave, u in vivos.items()}
    alfa = v[(), ()]
    exigir(alfa == Q(1, 2), "densidad total")
    t = Q(3, 512)
    for (s, r), valor in v.items():
        if s:
            delta = valor-alfa if len(s) == 1 else (
                valor - v[(s[0],), (r[0],)] - v[(s[1],), (r[1],)] + alfa)
            prohibido = (s == (3,) and r[0] == 2) or (len(s) == 2 and max(r) < 2)
            exigir((abs(delta) > t) == prohibido, "cilindros")
    sucesos = [(3,)] + list(aristas)
    realizaciones = []
    for bits in product((False, True), repeat=len(ps)):
        r = dict(zip(ps, bits))
        malos = {e for e in sucesos if (not r[3] if e == (3,) else all(r[p] for p in e))}
        peso = prod(2 if r[p] else p-2 for p in ps)
        realizaciones.append((r, malos, peso))

    def medir(f):
        ext = [(m, w) for r, m, w in realizaciones if all(r[p] == b for p, b in f.items())]
        den = sum(w for _, w in ext)
        prob = {e: Q(sum(w for m, w in ext if e in m), den) for e in sucesos}
        soporte = {e: set(e).difference(f) for e in sucesos}
        phi = sum(prob[e]*(1 if error == "potencial" else 2)**len(soporte[e])
                  for e in sucesos)
        carga = {p: sum(prob[e] for e in sucesos if p in soporte[e]) for p in ps}
        return phi, prob, soporte, carga, ext

    f, g = {}, Q(1, 16)
    inicial = medir({})[3]
    vacios = 0
    while True:
        phi, prob, soporte, carga, ext = medir(f)
        exigir(phi <= 4, "techo")
        nuevas = [p for p in ps if carga[p] >= g]
        if not nuevas:
            break
        p = min(nuevas)
        hijos = [medir({**f, p: bit}) for bit in (False, True)]
        pesos = (Q(p-2, p), Q(2, p))
        exigir(sum(h[0]*w for h, w in zip(hijos, pesos)) <= phi-g, "potencial")
        descenso = [i for i in (0, 1) if hijos[i][0] <= phi-g/2]
        exigir(sum(pesos[i] for i in descenso) >= g/8, "descenso")
        adm = [i for i in descenso if not any(hijos[i][1][e] and not hijos[i][2][e]
                                               for e in sucesos)]
        vacios += len(descenso)-len(adm)
        exigir(bool(adm), "rama admisible")
        f[p] = bool((descenso if error == "vacío" else adm)[0])
        exigir(not any(hijos[f[p]][1][e] and not hijos[f[p]][2][e]
                       for e in sucesos), "vacío")
    exigir(tuple(f) == (3, 5, 7, 23) and inicial[23] < g and vacios, "carga adaptativa")
    activos = [e for e in sucesos if prob[e]]
    for e in activos:
        vecinos = [d for d in activos if d != e and soporte[e] & soporte[d]]
        exigir(sum(prob[d] for d in vecinos) <= 2*g, "carga residual")
        otros = set(activos).difference(vecinos, [e])
        for patron in {frozenset(m & otros) for m, w in ext}:
            total = sum(w for m, w in ext if m & otros == patron)
            dentro = sum(w for m, w in ext if e in m and m & otros == patron)
            exigir(dentro == total*prob[e], "independencia conjunta")
        x = prob[e] * (1 if error == "vecinos" else 2)
        exigir(x*prod(1-2*prob[d] for d in vecinos) >= prob[e], "vecinos")
    buenas, total = sum(w for m, w in ext if not m), sum(w for m, w in ext)
    exigir(1 > Q(buenas, total) >= prod(1-2*prob[e] for e in activos), "lema local")
    return tuple(f), vacios, len(activos), buenas, total


def logaritmo(x, n=48):
    exigir(1 <= x <= 3, "rango logarítmico")
    u = 1-Q(1)/x
    suma = sum(u**j/j for j in range(1, n+1))
    return suma, suma + u**(n+1)/((n+1)*(1-u))


def multiplicar(a, b):
    c = [Q(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def integrar(c, pol, a, n):
    """Momentos de (c-x)^j frente al polinomio, de a a 1."""
    pot = [(1-a**k)/k for k in range(1, len(pol)+n)]
    bucle = [sum(x*pot[j+i] for i, x in enumerate(pol)) for j in range(n)]
    return [sum(comb(j, i)*c**(j-i)*(-1)**i*bucle[i] for i in range(j+1))
            for j in range(n)]


@cache
def momentos(h, n=12, grado=32):
    # Primero se encierra rho(2-x). En el tramo siguiente se integra
    # rho(2-x)/(3-x) entre x y 1 con el signo de la ecuación de Dickman.
    lo, hi = logaritmo(Q(2), grado)
    potencias = [Q(1, i*2**i) for i in range(1, grado+1)]
    inferior = [1-hi] + potencias
    superior = [1-lo+(hi-lo)] + potencias
    geom = [Q(1, 3**(i+1)) for i in range(grado+1)]
    mayor = geom.copy()
    mayor[0] += Q(1, 2*3**(grado+1))
    resultado = []
    for p, q, g in ((inferior, superior, mayor), (superior, inferior, geom)):
        producto = multiplicar(q, g)
        primitiva = [v/(i+1) for i, v in enumerate(producto)]
        tramo = [p[0]-sum(primitiva)] + primitiva
        exigir(tramo[0] > 0, "positividad")
        a = integrar(2, p, Q(0), n)
        b = integrar(3, tramo, Q(3)-h, n)
        resultado.append([Q(1, i+1)+a[i]+b[i] for i in range(n)])
    exigir(all(0 < l <= u for l, u in zip(*resultado)), "cotas de momentos")
    return resultado


def cortes(error=""):
    e0, gam = Q(561459, 10**6), Q(577216, 10**6)
    exigir(sum(Q(1, i) for i in range(1, 2049)) - 11*logaritmo(2)[0]
           - Q(1, 4098) < gam, "Euler")
    exigir(sum((-gam)**j/factorial(j) for j in range(10)) > e0, "exponencial")
    u = Q(582, 1000)
    exigir(u*sum(Q(1, factorial(j)) for j in range(1, 10)) > 1, "crítico")
    a = (1-u)*Q(3, 8)
    exigir(a == Q(627, 4000) > Q(3, 20), "franja")
    bajos = momentos(Q(8, 3))[0]
    valor = e0*sum(a**j*b for j, b in enumerate(bajos))
    exigir(valor > Q(116127 if error == "umbral" else 116125, 10**5), "umbral")
    bajo, alto = momentos(3)
    cotas = [(Q(6458, 10**4), Q(37644 if error == "pendiente" else 37645, 10**5)),
             (Q(6698, 10**4), Q(34372, 10**5))]
    for (a0, b0), v in zip(cotas, (Q(1, 8), Q(1, 20))):
        w = [v**i for i in range(4)]
        w2 = multiplicar(w, w)
        den = e0*sum(c*b for c, b in zip(w, bajo))**2
        exigir(sum(c*(alto[i]-bajo[i+1]/3) for i, c in enumerate(w2)) <= a0*den,
               "ordenada")
        exigir(sum(c*alto[i+1]/3 for i, c in enumerate(w2)) <= b0*den, "pendiente")
    margenes = []
    for corte, c, r, minimos in ((35998, 1009, 483, 43), (35895, 1000, 489, 79),
                                 (36000, 1009, 483, 91)):
        t, medio = Q(corte, 10**5), Q(423, 1000)
        fin = Q(491 if error == "extremo" else r, 1000)
        exigir(t > Q(1, 3) and (1-2*fin)/(3*(1-fin)) > Q(1, 80), "extremo")
        h = 1-logaritmo(1/fin)[1]
        for (x, y), (a0, b0) in zip(((t, medio), (medio, fin)), cotas):
            h -= Q(1011 if error == "margen" else c, 1000)*(
                a0*logaritmo(y/x)[1] + b0*logaritmo((1-x)/(1-y))[1])
        exigir(10**6*h > minimos, "margen")
        margenes.append(int(h*10**9))
    return int(valor*10**9), tuple(margenes)


def medias(error=""):
    """Error de V_Y(d) por recuento en todos los traslados y por denominador."""
    m, dmax, y, limite = 2**14, 8, 9, 173
    l, u = (14*b for b in logaritmo(2))
    exigir(limite*u*u <= m < (limite+1)*l*l, "límite ampliado")
    py, fy = criba(y)

    def liso(d):
        for p in primos(dmax):
            while d % p == 0:
                d //= p
        return d == 1

    a = [x for x in range(1, m+1) if liso(x)]
    energia = {}
    grupos = [Q(0)]*4
    largos = suma = num = 0
    for d in range(1, limite+1):
        if not liso(d):
            continue
        n = py*d
        h = [0]*n
        for t in range(py):
            if gcd(t, py) == 1:
                for x in a:
                    h[(t*d-x) % n] += n
        suma += Q(sum((v-fy*len(a))**2 for v in h), n*d)
        num += 1
        largos += d*d > m
        for q in divisores(n):
            if q not in energia:
                hist = Counter(x % q for x in a)
                energia[q] = q*sum(v*v for v in hist.values())-sum(
                    energia[r] for r in divisores(q)[:-1])
            if q == 1:
                continue
            b = q//gcd(q, d)
            if error == "residual" and q % d:
                continue
            factor = fy//prod(p-1 for p in primos(y) if b % p == 0)
            grupos[int(q > dmax) + int(q > limite) + int(q > m)] += Q(
                factor**2*energia[q], d)
        exigir(suma == sum(grupos), "residual")
    exigir(largos and all(grupos), "pesos ampliados")
    return len(a), num, largos, len(energia)


def cambio(error=""):
    """Extinción de dos grupos reales. Se reconstruye el entero con el TCR."""
    m, z, dmax, n = 10000, 898717, 63, 117
    objetivo = (59, 61)
    l, u = (4*(3*a+b) for a, b in zip(logaritmo(2), logaritmo(Q(5, 4))))
    exigir(dmax**20 <= m**9 < (dmax+1)**20 and n*u*u <= m < (n+1)*l*l, "soporte")
    ps = primos(m)
    grandes = [p for p in ps if 2*p > m]
    sitios = [x for x in range(1, m+1) if any((z+x) % p == 0 for p in objetivo)]
    impuestas = dict(zip(grandes, sitios))
    exigir(len(impuestas) == len(sitios), "inventario")
    modulos = {}
    nuevo, periodo = 0, 1
    for p in ps:
        h = p
        while h <= m:
            h *= p
        modulos[p] = h
        r = -impuestas[p] if p in impuestas else z
        if error == "potencia" and p == 2:
            r += 2
        if error == "traslado" and p == grandes[0]:
            r = impuestas[p]
        nuevo += periodo*((r-nuevo)*pow(periodo, -1, h) % h)
        periodo *= h
    exigir(all((nuevo-z) % h == 0 for p, h in modulos.items() if p not in impuestas),
           "potencia")
    exigir(all((nuevo+x) % p == 0 for p, x in impuestas.items()), "traslado")

    def etiquetas(centro):
        d = [1]*(m+1)
        for p, h in modulos.items():
            r = p
            while r <= h:
                for x in range(1+(-centro-1) % r, m+1, r):
                    d[x] *= r if error == "multiplicidad" else p
                r *= p
        return d

    antes, despues = etiquetas(z), etiquetas(nuevo)
    primorial = prod(ps)
    soporte = [d for d in range(1, n+1) if all(d % p for p in ps if dmax < p <= d)]
    grupos = Counter()
    for d in soporte:
        for x in range(1+(-z-1) % d, m+1, d):
            exigir((antes[x] == d) == (gcd((x+z)//d, primorial) == 1), "multiplicidad")
    for p in objetivo:
        grupos[p] = antes.count(p)
        exigir(p*l*grupos[p] > Q(116125, 10**5)*m and despues.count(p) == 0, "extinción")
    tocados = {x for p in impuestas for x in range(1+(-nuevo-1) % p, m+1, p)}
    perdidos = {x for x in range(1, m+1) if antes[x] in soporte and despues[x] != antes[x]}
    exigir(perdidos <= tocados and len(tocados) <= 2*len(sitios), "localización")
    armonica = sum(Q(1, i) for i in range(1, dmax+1))
    cortos = primos(dmax)
    peso = {d: (Q(1, d)+1/armonica+Q(d, dmax)+Q(d*(d in cortos), len(cortos))
                if d <= dmax else Q(0)) for d in soporte}
    maximo = max(peso.values())+1/l
    perdida = sum((u*peso[d]+1)*max(0, antes.count(d)-despues.count(d)) for d in soporte)
    exigir(perdida <= u*maximo*len(perdidos), "coste ponderado")
    return (len(sitios), len(tocados), len(perdidos), len(soporte),
            tuple(grupos.values()), sum(antes[x] > dmax for x in perdidos))


PRUEBAS = (
    (espectro, (("solapamiento", "proyección"), ("factor", "proyección"), ("cola", "cola"))),
    (padres, (("hijo", "hijo"),)),
    (potencias, (("filtración", "filtración"), ("covarianza", "covarianza"),
                 ("paridad", "paridad"),
                 ("mitad", "mitad"), ("producto", "producto"))),
    (eleccion, (("potencial", "potencial"), ("vacío", "vacío"), ("vecinos", "vecinos"))),
    (cortes, (("umbral", "umbral"), ("pendiente", "pendiente"),
              ("extremo", "extremo"), ("margen", "margen"))),
    (medias, (("residual", "residual"),)),
    (cambio, (("potencia", "potencia"), ("traslado", "traslado"),
              ("multiplicidad", "multiplicidad"))),
)


def main(args):
    if args not in ([], ["--self-test"]):
        return 2
    salida = [prueba() for prueba, _ in PRUEBAS]
    if not args:
        print("CONTROL_OK", *salida)
        return 0
    detectadas = []
    for prueba, casos in PRUEBAS:
        for error, esperado in casos:
            try:
                prueba(error)
            except Fallo as fallo:
                if str(fallo) != esperado:
                    raise
                detectadas.append(error)
            else:
                raise Fallo("Perturbación sin detectar en " + error)
    print("VIOLATION:", ", ".join(detectadas))
    return 10


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
