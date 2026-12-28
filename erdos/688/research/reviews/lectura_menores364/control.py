#!/usr/bin/env python3
"""B-364. Contraste independiente con enteros y racionales."""
import sys
from fractions import Fraction as F
from itertools import combinations as elegir
from math import factorial, gcd, lcm, prod


class Fallo(Exception):
    """El cálculo no satisface la propiedad indicada."""


def exigir(condicion, propiedad):
    if not condicion:
        raise Fallo(propiedad)


def val(x, p):
    if isinstance(x, F):
        return val(x.numerator, p) - val(x.denominator, p)
    exigir(x != 0, "valuación finita")
    e = 0
    while x % p == 0:
        e += 1
        x //= p
    return e


def por_lineal(coef, raiz):
    return [u - raiz*v for u, v in zip([0]+coef, coef+[0])]


def polinomio(raices):
    coef = [1]
    for x in raices:
        coef = por_lineal(coef, x)
    return coef


def interpolar(a, cambiar=False):
    # Coeficientes de Lagrange del dato, denominador por denominador.
    coef = [F(0)]*len(a)
    for x in a:
        raices = [t for t in a if t != x]
        signo = (-1)**x
        if cambiar and x == a[0]:
            signo = -signo
        factor = F(signo, prod(x-t for t in raices))
        coef = [u+factor*v for u, v in zip(coef, polinomio(raices))]
    return lcm(*(t.denominator for t in coef))


def momentos(a, orden):
    b = factorial(a[-1]-1)
    pesos = [b // prod(abs(x-y) for y in a if x != y) for x in a]
    return b, [sum(w*x**i for x, w in zip(a, pesos)) for i in range(orden)]


def todos(g):
    # Menores de todos los órdenes de una matriz cuadrada entera por Laplace.
    n = len(g)
    anterior = {((), ()): 1}
    indices, principales = [1], [1]
    for j in range(1, n+1):
        filas = list(elegir(range(n), j))
        columnas = [(c, [(v, (-1)**(j-1+t), c[:t]+c[t+1:])
                         for t, v in enumerate(c)]) for c in filas]
        actual = {}
        for f in filas:
            pref, fila = f[:-1], g[f[-1]]
            for c, datos in columnas:
                actual[f, c] = sum(signo*fila[v]*anterior[pref, corta]
                                   for v, signo, corta in datos)
        indices.append(gcd(*actual.values()))
        principales.append(actual[filas[0], filas[0]])
        anterior = actual
    return indices, principales


def centro(a, d, h, x):
    m = len(x)
    y = [z for z in a if z not in x]
    exigir(d[m] == prod(abs(s-t) for s in x for t in y), "índice entre paridades")
    # Multiplicar por F_Y y reducir por F_X. La matriz dual de los momentos
    # se obtiene extrayendo el coeficiente de grado m-1 tras cada nueva X.
    if not m:
        return
    fx, f = polinomio(x), polinomio(y)
    while len(f) > m:
        z = f.pop()
        for i in range(m):
            f[len(f)-m+i] -= z*fx[i]
    columnas, mu = [], []
    for i in range(2*m-1):
        if i < m:
            columnas.append(f)
        mu.append(f[-1])
        f = [u-f[-1]*t for u, t in zip([0]+f[:-1], fx)]
    if mu[0] < 0:
        mu = [-v for v in mu]
    indices, _ = todos(columnas)
    _, r = todos([mu[i:i+m] for i in range(m)])
    for j in range(m+1):
        exigir(indices[j]*d[m-j] == d[m], "factores del conúcleo")
        exigir(r[j]*h[m] == 2**j*h[m-j], "menores desde el centro")
        exigir(0 < r[j] <= a[-1]**(j*(j+len(a)-2*m)), "tamaño central")


def intervalos(h, d):
    m = (len(h)-1)//2
    q = [h[j-1]/h[j] for j in range(1, m+1)]
    casos = distintos = 0
    for t in range(1, m):
        prefijo = gcd(*(x.numerator for x in q[:t]))
        if prefijo == 1:
            continue
        def parte(z):
            # Solo los primos del máximo común divisor del prefijo.
            v = z
            while (g := gcd(v, prefijo)) > 1:
                v //= g
            return z//v

        for u in range(t+1, m+1):
            z = gcd(*(prod(x/y for y in q[t:u]).numerator for x in q[:t]))
            g = [parte(gcd(*((x/y).numerator for x in q[:t]))) for y in q[t:u]]
            tope = F(prefijo**(u-t), d[u]).numerator
            exigir(z % tope == 0 and prod(g) % parte(z) == 0
                   and max(g)**(u-t) >= tope, "promedio con extremo común")
            casos += 1
            distintos += lcm(*g) != max(g)
    return casos, distintos


def perfil(a, cambiar=False):
    n = len(a)
    b, mu = momentos(a, 2*n-1)
    indices, enteros = todos([mu[i:i+n] for i in range(n)])
    h = [F(v, b**j) for j, v in enumerate(enteros)]
    d = [F(t, b**j).denominator for j, t in enumerate(indices)]
    c = [int(u*v) for u, v in zip(d, h)]
    exigir(h == h[::-1] and d == d[::-1] and h[n] == 1, "simetría")
    exigir(d[1] == interpolar(a, cambiar), "signo de la interpolación")
    centro(a, d, h, a[1::2])
    if n % 2 == 0:
        centro(a, d, h, a[::2])
    beta = [h[j-1]*h[j+1]/h[j]**2 for j in range(1, n)]
    exigir(prod(z.numerator for z in beta) % d[1]**2 == 0, "divisibilidad R1")
    exigir(prod(z.denominator for z in beta) >= (d[1]*h[1])**2, "cota R3")
    for j in range(1, n):
        delta = F(d[j]**2, d[j-1]*d[j+1])
        u = beta[j-1].numerator
        exigir(delta == u//gcd(u, c[j-1]*c[j+1]) and gcd(c[j], delta.numerator) == 1,
               "cancelación de los menores contiguos")
    saltos = cancelados = completos = 0
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23):
        s = [val(d[i], p)-val(d[i-1], p) for i in range(1, n+1)]
        exigir(s == sorted(s, reverse=True) == [-x for x in s[::-1]], "orden local")
        e = s[0]
        exigir(e == max([0]+[F(-val(h[j], p), j) for j in range(1, n//2+1)]),
               "máximo de R1")
        for j in range(1, n):
            defecto = val(h[j], p)+sum(s[:j])
            exigir(defecto >= 0 and (s[j-1] == s[j] or defecto == 0), "vértice local")
            saltos += s[j-1] != s[j]
            cancelados += defecto > 0
        if e:
            j = s.count(e)
            exigir(2*j <= n and prod(beta[j-1:n-j]) == (h[j-1]/h[j])**2
                   and val(h[j-1]/h[j], p) >= e, "extremos de R2")
        if p > 2 and a[-1] < p*p and p <= a[-1]:
            copia = s[:]
            for x in range(1, p+1):
                clase = set(range(x, a[-1]+1, p))
                if clase.issubset(a):
                    completos += 1
                    k = len(clase)
                    for i in range(k):
                        t = k-1-2*i
                        exigir(t in copia, "bloque de la clase completa")
                        copia.remove(t)
    return saltos, cancelados, completos, *intervalos(h, d)


def alternantes():
    familias = [a for n in range(1, 8) for a in elegir(range(1, 10), n)
                if all((t-u) % 2 for u, t in zip(a, a[1:]))]
    familias.extend([(1, 6, 11, 16, 21), (1, 8, 15, 22, 29, 36, 43),
                     (1, 2, 3, 6, 7, 10), (1, 2, 5, 8, 13, 14, 17, 18)])
    cifras = list(zip(*(perfil(a) for a in familias)))
    # Incluso con clases completas, Q_1 puede tener exponente negativo.
    a = (1, 4, 5, 6, 7, 8, 11, 12, 13, 16)
    b, (u, t, w) = momentos(a, 3)
    h1, h2 = F(u, b), F(u*w-t*t, b*b)
    exigir((val(interpolar(a), 7), val(1/h1, 7), val(h1/h2, 7)) == (1, -1, 3),
           "tres clases completas empatadas")
    exigir(val(F(1, 2), 2) < 0 and interpolar((1, 2)) == 1, "R2 exige e positivo")
    return len(familias), tuple(map(sum, cifras)), str(h1), str(h2)


def det(g):
    # Eliminación exacta, permitiendo matrices singulares y permutar filas.
    matriz = [list(f) for f in g]
    n = len(matriz)
    previo = signo = 1
    for i in range(n):
        k = next((t for t in range(i, n) if matriz[t][i]), None)
        if k is None:
            return 0
        if k != i:
            signo = -signo
            matriz[i], matriz[k] = matriz[k], matriz[i]
        fila = matriz[i]
        for otra in matriz[i+1:]:
            for l in range(i+1, n):
                otra[l], r = divmod(fila[i]*otra[l]-otra[i]*fila[l], previo)
                exigir(r == 0, "división exacta")
        previo = fila[i]
    return signo*previo


def principal(mu, j):
    return det([mu[i:i+j] for i in range(j)])


def rectangular(mu, j, ancho):
    return gcd(*(det([mu[t:t+j] for t in columnas])
                 for columnas in elegir(range(ancho), j)))


def retirada(a, j, m=1, cambiar=False):
    # Cauchy–Binet en los nodos. Una o dos parejas formales, sin malla.
    grado = 2*j+1
    h = [0]*grado**m
    b = factorial(a[-1]-1)
    for u in elegir(a, j):
        den = prod(abs(x-y) for x in u for y in a if y not in u)
        peso, resto = divmod(b**j, den)
        exigir(resto == 0, "escala entera de los cortes")
        f = polinomio(t for x in u for t in (x, x+1 if cambiar else x-1))
        for i, t in enumerate(f):
            if m == 1:
                h[i] += peso*t
            else:
                for k, v in enumerate(f):
                    h[i*grado+k] += peso*t*v
    return h


def evaluar(f, t):
    return sum(z*t**i for i, z in enumerate(f))


def contenidos(cambiar=False):
    # En (18) las cuatro columnas rebasan el primo 3 en el primer conjunto.
    a = (1, 4, 5, 8, 9, 12)
    b, mu = momentos(a, 12)
    contenido = gcd(*retirada(a, 2))
    menor = rectangular(mu, 2, 4)
    exigir((val(F(menor, b*b), 3), val(F(contenido, b*b), 3)) == (-2, -1),
           "grado por debajo de la característica")
    if cambiar:
        exigir(val(menor, 3) == val(contenido, 3), "grado sin recorte")
    casos = bordes = 0
    b0 = (1, 2, 3, 4, 7, 8, 13, 16, 17, 18)
    b1 = (1, 2, 5, 6, 7, 8, 11, 12, 15, 16, 17, 18, 21)
    for conjunto in (a, b0, b1, tuple(range(1, 10)), (1, 6, 7, 8, 13, 16, 17, 22)):
        b, mu = momentos(conjunto, 14)
        for j in (1, 2, 3):
            for m in (1, 2):
                ancho = j+2*m
                extremo = rectangular(mu, j, ancho)
                coef = gcd(*retirada(conjunto, j, m))
                for p in (3, 5, 7, 11, 13, 17, 23):
                    if p >= ancho:
                        exigir(val(extremo, p) == val(coef, p), "contenido de (18)")
                        casos += 1
                        bordes += p == ancho
    perfil_corto = []
    for conjunto, p in ((b0, 7), (b1, 23)):
        b, mu = momentos(conjunto, 8)
        perfil_corto.append(tuple(val(F(rectangular(mu, 2, t), b*b), p)
                                  for t in (4, 5, 6)))
    exigir(perfil_corto == [(0, -1, -1), (1, 0, 0)], "alcance de las columnas")
    return casos, bordes, perfil_corto


def quitar(a, ys):
    return tuple(x for x in a if all(x not in (y, y+1) for y in ys))


def grande(z, b):
    # b=M!. Filtra todos los factores primos hasta M.
    exigir(z != 0, "producto finito no nulo")
    z = abs(z)
    while (d := gcd(z, b)) > 1:
        z //= d
    return z


def resultante(f, g):
    return abs(det([[0]*i+h+[0]*(k-i-1)
                    for h, k in ((f, len(g)-1), (g, len(f)-1)) for i in range(k)]))


def vecinos(cambiar=False):
    a0 = (1, 2, 5, 6, 7, 8, 11, 12, 15, 16, 17, 18, 21)
    familias = (a0, tuple(sorted(a0+(3, 4))), tuple(range(1, 14))+(16, 17, 20),
                tuple(range(1, 12)), (1, 2, 3, 4, 7, 8, 13, 16, 17, 18),
                (1, 2, 3, 4, 5, 6, 9, 10, 11, 18, 19, 20))
    casos = saltos = adyacentes = grandes = 0
    for a in familias:
        M = a[-1]
        fac = factorial(M)
        b, mu = momentos(a, 16)
        comienzos = [y for y in a if y+1 in a]
        nuevos = []
        pol = [retirada(a, j, cambiar=cambiar) for j in range(1, 5)]
        for y in comienzos:
            c, nu = momentos(quitar(a, [y]), 14)
            # Mismo escalado b antes y después, incluso al retirar el extremo.
            nu = [z*(b//c) for z in nu]
            exigir(all(evaluar(p, y) == principal(nu, j)
                       for j, p in enumerate(pol, 1)), "orientación de la retirada")
            exigir(all(t == (y*y+y)*u-(2*y+1)*v+w
                       for t, u, v, w in zip(nu, mu, mu[1:], mu[2:])), "momentos P_i")
            nuevos.append(nu)
        p0, p1 = ([w-v, u-2*v, u] for u, v, w in zip(mu[:2], mu[1:3], mu[2:4]))
        res = resultante(p0, p1)
        exigir(res > 0, "resultante de los momentos")
        for r in range(2, 9):
            j = (r+3)//2
            g = grande(gcd(*mu[:r+2]), fac)
            tope = res if r == 2 else principal(mu, j)
            producto = 1
            for nu in nuevos:
                f = grande(gcd(*nu[:r]), fac)
                exigir(f % g == 0 and tope % f**max(j-2, 1) == 0,
                       "divisibilidad de (24j)")
                producto *= f//g
            exigir(tope**2 % producto**max(j-2, 1) == 0, "dos comienzos en (24j)")
        for j in (1, 2, 3):
            for m in (1, 2):
                k = j+m+1
                lotes = (k-2)//j
                anterior = grande(rectangular(mu, j, j+2*m+2), fac)
                hk = principal(mu, k)
                producto = 1
                for y, nu in zip(comienzos, nuevos):
                    w = grande(rectangular(nu, j, j+2*m), fac)
                    exigir(w % anterior == 0 and hk % w**lotes == 0, "grupos de filas")
                    if M == 21 and 3 in a and y == 3 and j == 2 and m == 1:
                        exigir((anterior, w) == (1, 23), "aumento en el primo 23")
                    producto *= w//anterior
                    casos += 1
                    saltos += w > anterior
                exigir(hk**(2*j) % producto**lotes == 0, "excepciones de (24k)")
            res = resultante(pol[j-1], pol[j])
            exigir(res > 0, "resultante de órdenes vecinos")
            w = grande(gcd(*pol[j-1]), fac)
            producto = 1
            for y, nu in zip(comienzos, nuevos):
                comun = grande(gcd(principal(nu, j), principal(nu, j+1)), fac)
                exigir(res % comun == 0, "divisor del resultante")
                if M == 20 and y == 12 and j == 2:
                    exigir((w, comun) == (1, 43), "excepción en el primo 43")
                producto *= comun//gcd(w, comun)
                adyacentes += 1
                grandes += comun > 1
            exigir(res**(2*j) % producto == 0, "exceso de factores compartidos")
    return casos, saltos, adyacentes, grandes


def muestra(cambiar=False):
    # Tres clases máximas en M=49. Se evita también q=53 en H_1 y H_2.
    p, q = 23, 53
    a = tuple(range(1, 27))+(47, 48, 49)
    opciones = tuple(range(4, 23, 2))
    grupos = [tuple(x for x in a if x % p == r) for r in (1, 2, 3)]

    def masa(x):
        return pow(prod(abs(x-t)//(p if (x-t) % p == 0 else 1)
                        for t in a if t != x), -1, p)

    pesos = [sum(map(masa, g)) % p for g in grupos]

    def reduccion(ys):
        u, v, w = [z*prod((r-y)*(r-y-1) for y in ys) % p
                   for r, z in enumerate(pesos, 1)]
        return (u+v+w) % p, (u*v+4*u*w+v*w) % p

    aptos, histograma = set(), [0]*3
    activos = 0
    for ys in elegir(opciones, 4):
        b, (u, t, w) = momentos(quitar(a, ys), 3)
        h = (F(u, b), F(u*w-t*t, b*b))
        normal = [z*p**(2*j) for j, z in enumerate(h, 1)]
        reducidos = tuple(z.numerator*pow(z.denominator, -1, p) % p for z in normal)
        exigir(reducidos == reduccion(ys), "bloque residual de las clases máximas")
        e = val(normal[1], p)
        histograma[min(2, e)] += 1
        if e:
            # Una posición antigua libre. El grado en la nueva es como máximo cuatro.
            cuenta = 0
            for y in ys:
                resto = tuple(v for v in ys if v != y)
                cuenta += any(reduccion(resto+(z,))[1] for z in range(5))
            exigir(cuenta >= 4-2*(3-2), "proporción de sublistas activas")
            activos += cuenta
        if all(val(z, q) == 0 for z in h):
            aptos.add(ys)
        if ys == (4, 14, 16, 20):
            exigir((val(h[0], p), val(h[1], p)) == (-2, -2), "empate y potencia segunda")
            if cambiar:
                exigir(val(h[0]/h[1], p) == 2, "cancelación omitida")
    fibras = [sum(tuple(sorted(zs+(y,))) in aptos for y in opciones if y not in zs)
              for zs in elegir(opciones, 3)]
    exigir(min(fibras) >= len(opciones)-3-2-4 and max(fibras) > min(fibras),
           "ley condicionada por el primo exterior")
    exigir(histograma == [199, 9, 2], "valuaciones simultáneas")
    return histograma, activos, len(aptos), (min(fibras), max(fibras))


def altas():
    # La contribución de cada diferencia puede ser dos si se sale del intervalo.
    for p in (5, 7, 11, 13):
        def malas(M):
            return [x for x in range(1, M+1) if (x-1)*(x-p-1) % (p**3) == 0]
        exigir(malas(p*p-1) == [1, p+1] and malas(p*p+1) == [1, p+1, p*p+1],
               "frontera de la interpolación")


def signos(cambiar=False):
    # Se calcula (29) para las dos elecciones de paridad de los sitios añadidos.
    b = (0, 1, 3, 4, 5, 6, 7, 9)
    j = 3
    cuenta = []
    for p in (17, 19):
        for paridad in (0, 1):
            delta = (-1)**paridad
            e = [x for x in b if x % 2 != paridad]
            coef = {x: -2*delta*pow(prod(x-u for u in b if u != x), -1, p) for x in e}
            perfil = [0]*4
            for ys in elegir([x for x in range(paridad, p, 2) if x not in b], j):
                t = sorted(b+ys)
                sitios = [1+p*x for x in t]
                a = tuple(sorted(sitios+[x+1 for x, y in zip(sitios, sitios[1:])
                                          if (x-y) % 2 == 0]))
                exigir(a[-1] < p*p and len(a)-len(t) <= len(t)-2*j,
                       "clase dominante separada")
                escala, mu = momentos(a, 2*j-1)
                pivotes = [(-1)**x*pow(prod(x-z for z in t if z != x), -1, p)
                           for x in t]
                interno = [sum(w*x**i for w, x in zip(pivotes, t)) % p
                           for i in range(2*j-1)]
                bastan = 0
                for i in (j-1, j):
                    directos = principal(interno, i) % p
                    den = prod(x-y for x in e for y in ys)
                    pol = sum(prod((x-y)**2 for x, y in elegir(u, 2))
                              *prod(coef[x] for x in u)
                              *prod(x-y for x in e if x not in u for y in ys)
                              for u in elegir(e, i))
                    exigir((directos*den-(-pol if cambiar else pol)) % p == 0,
                           "signo de la resta en (29)")
                    v = val(principal(mu, i), p)-i*val(escala, p)
                    exigir(v >= -i*(len(t)-i) and
                           (v == -i*(len(t)-i)) == bool(directos), "valuación en (25)")
                    bastan = 2*bastan+bool(directos)
                perfil[bastan] += 1
            exigir(perfil[3] > 0, "dos menores simultáneos")
            cuenta.append(perfil)
    return cuenta


def estaciones():
    # Promedio por traslación en el periodo de los restos por primo.
    primos = (3, 5, 7, 11)
    M = prod(primos)
    s = [x for x in range(M) if any(x % p == 0 for p in primos)]
    pasos = {x: y-x for x, y in zip(s, s[1:]+[M])}
    suma_pares = 0
    for p in primos:
        clases = [pasos[x] for x in range(0, M, p)]
        pares = sum(t % 2 == 0 for t in clases)
        suma_pares += pares
        exigir(2*pares <= len(clases), "mínimo truncado en primo impar")
        for t in range(1, p):
            prob = prod(F(max(0, q-t), q) for q in primos if q != p)
            exigir(prob == F(sum(k > t for k in clases), len(clases)), "colas del mínimo")
    inserciones = sum(t % 2 == 0 for t in pasos.values())
    pares = sum((t-1)//2 for t in pasos.values())
    exigir(len(s)+inserciones+2*pares == M and inserciones <= suma_pares,
           "orientaciones y recorte")
    exigir(2*(len(s)+inserciones) <= 3*sum(M//p for p in primos), "coste de (27)")
    return M, len(s), inserciones, pares


def potencias(cambiar=False):
    a, b, t = F(7, 12), F(59, 100), F(9, 50)
    l, r, u = F(3, 8), F(19, 100), F(49, 50)
    d = 25 if cambiar else 36
    margenes = [t+r-l, 2*l-u, 2*b-1-r, b+10*l-9*a, b+2*t-u, b+t+(d+1)*(l+t-a)]
    exigir(max(margenes) < 0 and t == 2*b-1, "unión sobre las sublistas")
    for nu, k in ((F(4, 5), F(21, 50)), (u, F(3, 5))):
        exigir(2*l < nu and max(k+2*t-nu, k+t+37*(l+t-a)) == -F(1, 50),
               "variaciones por pares")
    exigir(F(4, 5) < 2-2*a and 2*t < 1-b and F(61, 100)+2*t < u,
           "longitud, centro y lista")
    exigir(sum(F(1, factorial(i)) for i in range(6)) > 1+1/a, "franja del traslado")
    rho, w, j, cima = F(1, 1000), F(2, 1000), F(1, 100), F(95, 100)
    margen = cima-F(51, 100)+F(9, 10)*F(2, 3)-1
    exigir(w > rho and rho+3*w < 1-cima and rho+2*j < 1-cima
           and j > rho and margen == F(1, 25), "ventanas y obstrucción")
    return tuple(map(str, margenes)), str(margen)


def negativas():
    pruebas = [(lambda: perfil((1, 2, 3, 6, 7, 10), True), "signo de la interpolación"),
               (lambda: contenidos(True), "grado sin recorte"),
               (lambda: vecinos(True), "orientación de la retirada"),
               (lambda: muestra(True), "cancelación omitida"),
               (lambda: signos(True), "signo de la resta en (29)"),
               (lambda: potencias(True), "unión sobre las sublistas")]
    fallos = []
    for prueba, esperado in pruebas:
        try:
            prueba()
        except Fallo as error:
            exigir(str(error) == esperado, "fallo inesperado")
            fallos.append(esperado)
        else:
            raise Fallo("no se detectó una alteración")
    print("VIOLATION:", ", ".join(fallos))
    return 10


def main():
    if sys.argv[1:] == ["--self-test"]:
        return negativas()
    if sys.argv[1:]:
        raise SystemExit("Uso: control.py [--self-test]")
    altas()
    print("CONTROL_OK", alternantes(), contenidos(), muestra(), vecinos(),
          signos(), estaciones(), potencias())
    return 0


if __name__ == "__main__":
    sys.exit(main())
