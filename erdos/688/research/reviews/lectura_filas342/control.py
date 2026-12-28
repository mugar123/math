#!/usr/bin/env python3
"""B-342. Cotejos exactos de las dos reglas, caminos realizados y centro común."""

import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod


class Infraccion(Exception):
    """Fallo de una propiedad contrastada."""


def exigir(condicion, *datos):
    if not condicion:
        raise Infraccion(" ".join(map(str, datos)))


def primo(q):
    return q > 1 and all(q % i for i in range(2, isqrt(q) + 1))


def etiquetas(n, grupos):
    primos = sum(grupos, ())
    exigir(len(primos) == len(set(primos)) and all(map(primo, primos)), "etiquetas")
    # e > 1957/720. Se comprueba el corte aun en los modelos de bandas anchas.
    exigir(min(primos)**1957 > n**720 and max(primos)**2 < n, "corte", n)


def potencias():
    p, P = F(".495"), F(".49501")
    a, A = F(".36817"), F(".36821")
    b, B = F(".4899"), F(".4902")
    d, D, c, C = map(F, (".729", ".7292", ".970", ".971"))
    m, t, l = F(".036"), F(".0185"), F(".010")
    j, J = 1 - C, 1 - c
    e, s = F(".005"), F("1.35322")
    paso = F(".020")
    ventana = F(".0001") / 4
    inc = (a - d*(1-p), D*(1-P) - A, b - c*(1-p), C*(1-P) - B)
    exigir(inc == (F(".000025"), F(".000028708"), F(".00005"), F(".00014529")),
           "cambio de escala", inc)
    exigir(1-P-A == F(".13678") and 1-p-b == F(".0151"), "trayectoria")
    # k <= 2 + paso/epsilon. Para 0 < epsilon <= e, el peor divisor
    # de la ganancia relativa a epsilon ocurre en e.
    diferencia = (j + paso - m) / (2*e + paso)
    valores = (
        1957*a - 720, 1 - 2*P, 1-P-B, 3*d - 2, 5*d - 3,
        1-D-4*(m+J), 2*t-m-(D-d), 1-D-m,
        (j-t-l)*(1-P) - F(".0002"), (m-J)*(1-P) - F(".001"),
        a - (F(".341") + 1-p-b), m*(1-P) - (F(".001") + 1-p-b),
        j-t-e/10, 1-D-e-4*paso, d-J-paso-(1+C-c-d),
        diferencia - F(".4"), j-m/2-e/10-(C-c),
        4*a-s, m*(1-P)-(A+1-s), s-P-A-ventana-b, B-s+p+a, 1-P-F(1, 4)
    )
    exigir(min(valores) > 0, "márgenes de exponentes", valores)
    return len(valores), str(min(inc)), str(diferencia)


def mascara(n, q, r):
    return sum(1 << (x-1) for x in range(r, n+1, q))


def perfiles(n, p, r, grupo, fila, M):
    opciones = []
    for q in grupo:
        registros = []
        for z in range(1, q+1):
            X = mascara(n, q, z)
            inicio = 1 + (z-r)*pow(p, -1, q) % q
            indices = range(inicio, M+1, q)
            visita = sum(1 << (r-1+(i-1)*p) for i in indices)
            exigir(X & fila == visita and abs(q*len(indices)-M) < q, "fila", q, z)
            registros.append((z, X, visita))
        opciones.append(registros)
    for (z, X, x), (y, Y, u) in product(*opciones):
        yield ((z, y), X | Y, X & Y, x, u, x ^ u, x & u,
               x.bit_count()+u.bit_count(), X.bit_count()+Y.bit_count())


def decisiones(mutacion):
    # Dos listas unitarias disjuntas, una para cada b. Se recorren TODOS
    # los restos de las dos largas y de las dos cortas en dos filas de borde.
    n, p, A, B = 563, 23, (11, 13), (17, 19)
    etiquetas(n, ((p,), A, B))
    escala = lcm(sum(A), sum(B))
    ia, ib = (escala*prod(g)//sum(g) for g in (A, B))
    casos = distintos = diferentes = sin_etiquetas = 0
    for r in (1, p):
        fila = mascara(n, p, r)
        M = fila.bit_count()
        cortas = list(perfiles(n, p, r, B, fila, M))
        for za, ua, ga, a1, a2, xa, ya, na, ca in perfiles(n, p, r, A, fila, M):
            exigir(0 < na < M and ya.bit_count() <= 1, "presupuesto y empate")
            for zb, ub, gb, b1, b2, xb, yb, nb, cb in cortas:
                W = M + ca + cb - (fila | ua | ub).bit_count()
                error = (ia*ia*ga.bit_count() + ib*ib*gb.bit_count()
                         - 2*ia*ib*(ga & gb).bit_count())
                exigir(error <= 2*W*ia*ib + 4*(ia+ib)**2, "excesos", za, zb)
                # Norma uno y TV por las cuatro intersecciones de grados positivos.
                bruto, tv = ia*na + ib*nb, na*nb
                for i, ca_i in ((1, xa), (2, ya)):
                    for j, cb_j in ((1, xb), (2, yb)):
                        sitios = (ca_i & cb_j).bit_count()
                        bruto -= 2*min(i*ia, j*ib)*sitios
                        tv -= min(i*nb, j*na)*sitios
                soporte = (xa | xb | ya | yb).bit_count()
                exigir(soporte <= W and max(0, bruto-W*(ia+ib))**2 <= M*error,
                       "Cauchy", za, zb)
                cota = bruto + abs(ia*na-M*escala) + abs(ib*nb-M*escala)
                exigir(0 <= 2*M*escala*tv <= na*nb*cota, "variación", za, zb)
                f, g = a1 & b1, a2 & b2
                adaptable = f.bit_count() + g.bit_count()
                comun = adaptable if mutacion else (f | g).bit_count()
                # En un solo empate como máximo hay dos decisiones deterministas.
                primero = f.bit_count() + (g & ~a1).bit_count()
                segundo = (f & ~a2).bit_count() + g.bit_count()
                exigir(comun == max(primero, segundo), "decisión común",
                       "fila", r, "largas", za, "cortas", zb,
                       "obtenido", comun, "máximo", max(primero, segundo))
                doble = 2*adaptable - (f & a2).bit_count() - (g & a1).bit_count()
                vacios = (b1 & ~ua).bit_count() + (b2 & ~ua).bit_count()
                exigir(doble == primero + segundo <= 2*comun <= 2*adaptable <= 2*nb,
                       "orden de las predicciones")
                exigir(doble + 2*vacios <= 2*nb, "corrección")
                distintos += comun < adaptable
                diferentes += doble < 2*comun
                sin_etiquetas += vacios > 0
                casos += 1
    exigir(casos == 2*prod(A+B) and min(distintos, diferentes, sin_etiquetas) > 0,
           "faltan ejemplos discriminantes")
    return casos, distintos, diferentes, sin_etiquetas


def caminos(aristas, v, J, H, ordenes):
    # Todas las aristas tienen aquí un único vértice derecho, de grado cuatro.
    L = 3
    m = len(aristas)
    exigir(m == 4 and len({a for a, _ in aristas}) == m, "grado")
    exigir(len({(a*t % v, a*t // (J*v)) for a, t in aristas}) == 1, "claves")
    exigir(all(H <= abs(t) < 2*H and gcd(t, v) == 1 for _, t in aristas),
           "etiquetas de arista")
    total = distintos = repeticiones = 0
    for k in ordenes:
        exigir(2*k*J*(2*H)**(k-1) < min(a for a, _ in aristas), "altura", k)
        factorizaciones = Counter(prod(t) for t in product(range(H, 2*H), repeat=k))
        cota = m*H**k*max(factorizaciones.values())*(1+J//H)**(k-1)
        for a0, t0 in aristas:
            productos = {}
            cuenta = 0
            for visitas in product(aristas, repeat=k):
                ak = visitas[-1][0]
                regreso = tuple(t for a, t in visitas)
                ida = (t0,) + regreso[:-1]
                pi = prod(ida)
                diferencia = a0*pi-ak*prod(regreso)
                exigir(diferencia % v == 0 and
                       abs(diferencia) <= k*J*v*(2*H)**(k-1), "telescopio")
                clave = ak, regreso
                repeticiones += clave in productos
                exigir(productos.setdefault(clave, pi) == pi, "producto ambiguo")
                distintos += diferencia != 0
                cuenta += 1
            exigir((m*L)**k <= (8*m)**k*cuenta and cuenta <= cota, "caminos", k)
            # Cada arista tiene tres testigos b. Los caminos con testigos
            # independientes por arista violarían la misma cota superior.
            if k == 2:
                exigir(cuenta * 3**(2*k) > cota, "falta contraste de aristas", k)
            total += cuenta
    exigir(min(distintos, repeticiones) > 0, "caminos triviales")
    return total, distintos, repeticiones


def geometria(u, b0, J, H, A, ordenes):
    # Recta de parámetros y su reflexión en el intervalo entero. Todos los
    # (a,t) del grafo se realizan mediante tres cortas distintas.
    v = 101
    M = J*b0
    B = tuple(b0+i*v for i in (0, 2, 6))
    exigir(all(map(primo, A+B)) and min(A)**3 > 2*M*M and min(A)**2 > M,
           "condiciones del determinante")
    exigir(gcd(u, v) == 1 and min(A).bit_length() == max(A).bit_length(),
           "escala de largas")
    centros, casos_criba = [], []
    for signo in (1, -1):
        d = v-u*b0
        if signo < 0:
            d = v*(M+1)-d
        z = {r: 1+(d*pow(v, -1, r)-1) % r for r in A+B}
        largas = {a: set(range(z[a], M+1, a)) for a in A}
        indices, testigos, usados = {}, Counter(), set()
        for b in B:
            corta = range(z[b], M+1, b)
            exigir(len(corta) == J, "longitud corta", b)
            pares = {}
            for j, x in enumerate(corta):
                for a in A:
                    if x not in largas[a]:
                        continue
                    t, resto = divmod(v*x-d, a*b)
                    exigir(resto == 0 and t*signo > 0 and x not in usados, "sitio", x)
                    exigir(a not in pares and j not in pares.values(), "repetición")
                    pares[a] = j
                    testigos[a, t] += 1
                    usados.add(x)
            exigir(set(pares) == set(A), "corta incompleta")
            indices[b] = pares
        exigir(len(testigos) == 4 and set(testigos.values()) == {3}, "grafo", testigos)
        exigir(len(usados) == 12 and len(usados) <= sum(map(len, largas.values())),
               "contactos")
        for terna in combinations(A, 3):
            exigir(len({tuple(indices[b][a] for a in terna) for b in B}) == 1,
                   "índices")
            for b, c in combinations(B, 2):
                g = gcd(z[c]-z[b], c-b)
                U, V = (z[c]-z[b])//g, (c-b)//g
                exigir(g > 1 and gcd(g, prod(terna)) == 1 and V == v, "factor común")
                exigir(d == V*z[b]-U*b and d*g == c*z[b]-b*z[c], "recta")
                exigir(gcd(d, v) == 1 and abs(d) <= max(B)**2, "altura")
                exigir(all((U + indices[b][a]*V) % a == 0 for a in terna), "dirección")
        for a, t in testigos:
            at = a*t
            extremos = [F(v*x-d, at) for x in (1, M)]
            r = -d*pow(at, -1, v) % v
            casos_criba.append((v, r, min(extremos), max(extremos), B))
        if H == 4:
            exigir(all(abs(t)**200 > 2**200*M for _, t in testigos),
                   "umbral de cocientes grandes")
        centros.append(caminos(sorted(testigos), v, J, H, ordenes))
    exigir(centros[0] == centros[1], "reflexión")
    return centros, casos_criba


def phi(n):
    return sum(gcd(n, i) == 1 for i in range(1, n+1))


def pesos(v, z):
    # Solución directa de Q x = e_1. No se usa la fórmula de inversión
    # de los pesos de la fuente para construir la solución.
    base = [i for i in range(1, z+1) if gcd(i, v) == 1
            and all(i % (r*r) for r in range(2, isqrt(i)+1))]
    matriz = [[F(1, lcm(i, j)) for j in base] + [F(i == 1)] for i in base]
    for k, fila in enumerate(matriz):
        pivote = fila[k]
        exigir(pivote > 0, "pivote de la criba", v, z, k)
        matriz[k] = fila = [x/pivote for x in fila]
        for j, otra in enumerate(matriz):
            if k != j:
                factor = otra[k]
                matriz[j] = [x - factor*y for x, y in zip(otra, fila)]
    G = sum(F(1, phi(i)) for i in base)
    exigir(matriz[0][-1] == G, "mínimo de la criba")
    beta = {d: fila[-1]/G for d, fila in zip(base, matriz)}
    exigir(beta[1] == 1 and all(abs(beta[i]) <= i for i in base), "coeficientes")
    armonica = sum(F(1, i) for i in range(1, z+1))
    coprima = sum(F(1, i) for i in range(1, z+1) if gcd(i, v) == 1)
    euler = prod(F(i, i-1) for i in base if primo(i))
    exigir(armonica*phi(v)/v <= coprima <= min(G, euler), "radicales")
    return G, beta


def criba(casos):
    # Los primeros intervalos se calculan desde el centro y tienen extremos
    # racionales. Añadimos módulos compuestos, v=1 y cotas cortas.
    for v in (1, 6, 30, 42, 210, 2310):
        casos.append((v, 1 % v, F(217, 2), F(217, 2) + 71*v, ()))
    pruebas = 0
    for z in (5, 11, 17, 23):
        cache = {}
        for v, r, lo, hi, esperados in casos:
            if v not in cache:
                cache[v] = pesos(v, z)
            G, beta = cache[v]
            inicio = -((r-lo)//v)
            fin = (hi-r)//v
            progresion = [r+i*v for i in range(inicio, fin+1)]
            exigir(all(lo <= p <= hi for p in progresion) and
                   set(esperados) <= set(progresion), "intervalo")
            ancho = (hi-lo)/v
            valores = {lcm(i, j) for i in beta for j in beta}
            cuentas = {k: sum(p % k == 0 for p in progresion) for k in valores}
            exigir(all(abs(cuentas[k] - ancho/k) <= 1 for k in valores), "redondeo")
            directos = sum(primo(p) and p > z for p in progresion)
            total = sum(sum(c for k, c in beta.items() if p % k == 0)**2
                        for p in progresion)
            expandido = sum(x*y*cuentas[lcm(i, j)]
                            for i, x in beta.items() for j, y in beta.items())
            exigir(directos <= total == expandido <= ancho/G + z**4, "criba", v, z)
            pruebas += 1
    return pruebas


def centro(n, P, A, B):
    etiquetas(n, (P, A, B))
    v = 32
    limite = v*n
    exigir(min(A+B+P)**4 > limite > 0, "cuatro factores")
    grupos = {}
    for a in A:
        grupos.setdefault(a % v, set()).add(a)
    for p in P:
        M = n//p
        exigir(sum((M+1+a-1)//a for a in A) <= M, "coste de partición")
    # Modelo entero de (29) con ventana nV/4 < pab <= nV/2.
    # Se cuentan directamente todos los d impares favorables a cada x.
    esperado = [0]*(limite//2)
    masa, ternas = F(), 0
    for p, a, b in product(P, A, B):
        q = p*a*b
        if not (limite < 4*q and 2*q <= limite):
            continue
        masa += F(1, q)
        ternas += 1
        for x in range(1, n+1):
            origen = (v*x-q) % (2*q)
            exigir(origen % 2, "numerador par")
            for d in range(origen, limite, 2*q):
                esperado[d//2] += 1
    exigir(0 < ternas < len(P)*len(A)*len(B), "ventana")
    exigir(abs(F(sum(esperado), n*len(esperado)) - masa) <= F(2*ternas, limite),
           "error de la media")
    # Segundo recuento por trayectorias completas y una lista fija por p,b.
    # Los extremos de las visitas dependen de d, pero los pasos no cambian.
    datos = []
    for p, b in product(P, B):
        q = p*b
        tablas = []
        for d in range(1, v, 2):
            restos = {-d*pow(q*t, -1, v) % v for t in (-3, -1, 1, 3)}
            tablas.append(set().union(*(grupos.get(r, ()) for r in restos)))
        datos.append((q, pow(v, -1, q), tablas))
    signos = Counter()
    total = ganadas = solo_negativas = 0
    for i, d in enumerate(range(1, limite, 2)):
        cuenta = positivos = 0
        for q, inverso, tablas in datos:
            lista = tablas[i % len(tablas)]
            inicio = 1 + (d*inverso-1) % q
            for x in range(inicio, n+1, q):
                total += 1
                y = v*x-d
                opciones = [a for a in A if y % a == 0]
                if not opciones:
                    continue
                exigir(len(opciones) == 1, "grado de la terna", x)
                a = opciones[0]
                t, resto = divmod(y, a*q)
                exigir(resto == 0 and t % 2, "cociente", x)
                if a in lista:
                    ganadas += 1
                if limite < 4*a*q and 2*a*q <= limite:
                    exigir(a in lista and abs(t) <= 3, "recuperación", t, x)
                    signos[t] += 1
                    cuenta += 1
                    positivos += t > 0
        exigir(cuenta == esperado[i], "doble recuento", n, d)
        solo_negativas += cuenta > 0 and positivos == 0
    exigir(set(signos) == {-3, -1, 1, 3} and solo_negativas > 0, "signos")
    exigir(sum(esperado) <= ganadas <= total and max(esperado)*len(esperado) >= sum(esperado),
           "elección del numerador")
    return (len(esperado), ternas, sum(esperado), ganadas, total, max(esperado),
            solo_negativas, max(map(len, grupos.values())))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="sustituir la etiqueta común por una distinta por corta")
    opciones = parser.parse_args()
    try:
        margenes = potencias()
        reglas = decisiones(opciones.self_test)
        primera, x = geometria(786952, 5509177, 8, 2,
                               (262351, 393577, 393779, 262553), (2, 4, 6))
        segunda, y = geometria(14687890, 102815257, 16, 4,
                               (3672023, 2448049, 2937679, 2937881), (2, 3, 5))
        grafos = primera, segunda
        pruebas = criba(x+y)
        ejemplos = [
            centro(2609, (41, 43), (19, 23, 29), (31, 37)),
            centro(4093, (43, 47), (23, 29, 31, 37, 61), (41, 53)),
        ]
        exigir(ejemplos[-1][-1] > 1, "falta un grupo no unitario")
    except Infraccion as error:
        print("VIOLATION:", error)
        return 10
    print("CONTROL_OK", "potencias", margenes, "reglas", reglas,
          "caminos", grafos, "criba", pruebas, "centros", ejemplos)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
