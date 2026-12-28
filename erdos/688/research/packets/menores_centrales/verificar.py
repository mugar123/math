#!/usr/bin/env python3
"""B-364. Pruebas exactas de menores, saturación, variaciones y clases."""
import sys
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod


class Desacuerdo(Exception):
    """Una igualdad o desigualdad contrastada ha fallado."""


def check(condicion, mensaje):
    if not condicion:
        raise Desacuerdo(mensaje)


def primos(m):
    return [p for p in range(2, m + 1)
            if all(p % q for q in range(2, isqrt(p) + 1))]


def val(z, p):
    if not z:
        raise Desacuerdo("valuación de cero")
    if isinstance(z, Q):
        return val(z.numerator, p) - val(z.denominator, p)
    e = 0
    while z % p == 0:
        z //= p
        e += 1
    return e


def coste(a):
    # Coeficientes de Newton en la base mónica entera, sin usar momentos.
    v = [Q((-1)**x) for x in a]
    d = 1
    for t in range(1, len(a)):
        v = [(v[i + 1] - v[i]) / (a[i + t] - a[i])
             for i in range(len(v) - 1)]
        d = lcm(d, v[0].denominator)
    return d


def masas(a):
    return [prod(abs(x-y) for y in a if y != x) for x in a]


def gram(a):
    den = masas(a)
    b = lcm(*den)
    mu = [sum((b // w)*x**i for x, w in zip(a, den))
          for i in range(2*len(a)-1)]
    return b, [mu[i:i+len(a)] for i in range(len(a))]


def principales(b, matriz):
    # Bareiss sin intercambio. Los menores principales son positivos.
    g = [fila[:] for fila in matriz]
    h, previo = [Q(1)], 1
    for i, fila in enumerate(g):
        pivote = fila[i]
        check(pivote > 0, "positividad")
        h.append(Q(pivote, b**(i+1)))
        for k in range(i+1, len(g)):
            for l in range(i+1, len(g)):
                v, resto = divmod(pivote*g[k][l] - g[k][i]*fila[l], previo)
                check(resto == 0, "división exacta de Bareiss")
                g[k][l] = v
        previo = pivote
    return h


def cortes(a):
    # La suma de B-360 (47), con todos los cortes.
    return [sum((Q(1, prod(abs(x-y) for x in u for y in a if y not in u))
                 for u in combinations(a, j)), Q(0)) for j in range(len(a)+1)]


def smith(b, matriz, p):
    # Diagonalización por filas y columnas invertibles en Z_(p).
    # Todos los exponentes de G tienen módulo <= v_p(b).
    e = val(b, p)
    modulo = p**(2*e+1)
    g = [[x % modulo for x in fila] for fila in matriz]
    s = []
    for i in range(len(g)):
        candidatos = [(val(g[u][v], p), u, v)
                       for u in range(i, len(g)) for v in range(i, len(g)) if g[u][v]]
        check(candidatos, "rango de Smith")
        t, u, v = min(candidatos)
        s.append(e-t)
        g[i], g[u] = g[u], g[i]
        for fila in g:
            fila[i], fila[v] = fila[v], fila[i]
        potencia = p**t
        inv = pow(g[i][i] // potencia, -1, modulo)
        for k in range(i+1, len(g)):
            factor = inv * (g[k][i] // potencia)
            for l in range(i+1, len(g)):
                g[k][l] = (g[k][l] - factor*g[i][l]) % modulo
    return s


def envolvente(alturas):
    esquinas = []
    for i, y in enumerate(alturas):
        while len(esquinas) >= 2:
            x0, y0 = esquinas[-2]
            x1, y1 = esquinas[-1]
            if (y1-y0)*(i-x1) < (y-y1)*(x1-x0):
                break
            esquinas.pop()
        esquinas.append((i, y))
    pendientes = []
    for (x0, y0), (x1, y1) in zip(esquinas, esquinas[1:]):
        s, error = divmod(y0-y1, x1-x0)
        check(error == 0, "pendientes enteras")
        pendientes.extend([s]*(x1-x0))
    return pendientes


def contrasta_intervalos(v, s):
    m = len(s)//2
    q = [v[i]-v[i+1] for i in range(m)]
    cuenta = 0
    for u in range(2, m+1):
        for t in range(1, u):
            hueco = s[t-1]-s[u-1]
            check(hueco == min(sum(s[j]-s[j+1] for j in range(i, u-1))
                               for i in range(t)), "intervalo de divisores")
            base = min(q[:t])
            if base <= 0:
                continue
            g = [max(0, min(q[i]-q[k] for i in range(t))) for k in range(t, u)]
            amortizado = max(0, min(sum(q[i]-q[k] for k in range(t, u))
                                    for i in range(t)))
            check(sum(g) >= amortizado >= (u-t)*base-sum(s[:u]),
                  "cobro en el intervalo")
            check(max(g) * len(g) >= amortizado, "un extremo común")
            cuenta += 1
    return cuenta


def contrasta_perfil(h, p, e, s):
    n = len(s)
    v = [val(t, p) for t in h]
    check(s == envolvente(v), "polígono de los menores")
    check(s == [-t for t in s[::-1]] and s[0] == e, "simetría de Smith")
    maximo = max([Q(0)] + [Q(-v[j], j) for j in range(1, n//2+1)])
    check(maximo == e, "máximo de R1")
    if e:
        j = next(i for i in range(1, n//2+1) if v[i] == -i*e)
        check(v[j-1]-v[j] >= e, "cociente de R2")
        centro = sum(v[i+1]+v[i-1]-2*v[i] for i in range(j, n-j+1))
        check(centro == 2*(v[j-1]-v[j]), "producto de R2")
    return sum(v[i]+sum(s[:i]) > 0 for i in range(n+1))


def verifica_divisores(h, d, coste_signos):
    n = len(h)-1
    c = [x*y for x, y in zip(h, d)]
    check(all(v.denominator == 1 for v in c), "saturación entera")
    beta = [h[j-1]*h[j+1]/h[j]**2 for j in range(1, n)]
    breve = gcd(*[(h[i-1]/h[i]).numerator for i in range(1, n//2+1)]) if n >= 2 else 1
    check(coste_signos % breve == 0, "máximo común divisor inicial")
    deltas = []
    for j in range(1, n):
        w, resto = divmod(d[j]**2, d[j-1]*d[j+1])
        check(resto == 0, "divisores sucesivos")
        check(gcd(w, c[j].numerator) == 1, "complementariedad")
        u = beta[j-1].numerator
        check(u // gcd(u, (c[j-1]*c[j+1]).numerator) == w, "parte exacta de beta")
        deltas.append(w)
    check(prod(deltas) == coste_signos**2, "divisibilidad de R1")
    check(Q(prod(z.denominator for z in beta), 1) >= (coste_signos*h[1])**2,
          "coste inferior de R3")
    return breve


def calculo(a):
    b, g = gram(a)
    h = principales(b, g)
    d = [1]*len(h)
    perfiles = {}
    for p in primos(max(a)):
        if b % p:
            continue
        s = smith(b, g, p)
        perfiles[p] = s
        exponente = 0
        for i, t in enumerate(s, 1):
            exponente += t
            d[i] *= p**exponente
    return h, d, perfiles


def verifica_centro(a, h, d):
    m = len(a)//2
    x = a[1::2]
    y = a[::2]
    w = [Q(prod(abs(t-z) for z in y), u) for t, u in zip(x, masas(x))]
    mu = [sum(v*t**i for v, t in zip(w, x)) for i in range(2*m-1)]
    check(all(v.denominator == 1 for v in mu), "momentos del centro")
    g = [[v.numerator for v in mu[i:i+m]] for i in range(m)]
    r = principales(1, g)
    check(h[m]*d[m] == 2**m and r[m] == d[m], "menor central")
    if len(a) % 2:
        suma = (sum(t*t for t in y)-sum(t*t for t in x)-(sum(y)-sum(x))**2)//2
    else:
        suma = abs(sum(x)-sum(y))
    check(sum(w) == suma, "masa del centro")
    for j in range(m+1):
        check(r[j] == 2**j*h[m-j]/h[m], "lectura en sentido inverso")
        check(r[j] <= max(a)**(j*(j+len(a)-2*m)), "altura desde el centro")
    b, principal = gram(a)
    filas_iniciales = {(): 1}
    for j in range(1, m+1):
        siguientes = {}
        for columnas in combinations(range(m), j):
            siguientes[columnas] = sum(
                (-1)**(j+t+1)*principal[j-1][v]*filas_iniciales[columnas[:t]+columnas[t+1:]]
                for t, v in enumerate(columnas))
        potencia, resto = divmod(gcd(*siguientes.values())*d[j], b**j)
        check(resto == 0 and potencia > 0 and potencia & (potencia-1) == 0,
              "contenido de las primeras filas hasta el centro")
        filas_iniciales = siguientes
    # Todos los menores enteros de la matriz dual, por expansión de la última fila.
    menores = {((), ()): 1}
    for j in range(1, m+1):
        siguientes = {}
        subconjuntos = list(combinations(range(m), j))
        for filas in subconjuntos:
            for columnas in subconjuntos:
                valor = sum((-1)**(j+t+1)*g[filas[-1]][v]
                            * menores[(filas[:-1], columnas[:t]+columnas[t+1:])]
                            for t, v in enumerate(columnas))
                siguientes[(filas, columnas)] = valor
        check(gcd(*siguientes.values())*d[m-j] == d[m], "menores del centro")
        menores = siguientes


def contenido_grande(a, h, signo, primos_chicos):
    # La desigualdad de (24j) antes de tomar logaritmos, para todos los pares.
    if len(a) < 6:
        return 0, 0, 0
    pesos = [Q(signo, z) for z in masas(a)]
    momentos = [sum(w*x**i for x, w in zip(a, pesos)) for i in range(7)]
    check(all(z.denominator == 1 for z in momentos), "momentos escalados")
    t = [z.numerator for z in momentos]
    pares = [x for x in a if x+1 in a]

    def grande(k):
        check(k > 0, "contenido positivo")
        for p in primos_chicos:
            while k % p == 0:
                k //= p
        return k

    nuevos = [[y*(y+1)*v - (2*y+1)*w + z for v, w, z in zip(t, t[1:], t[2:])]
              for y in pares]
    u, v, w = t[0], t[0]-2*t[1], t[2]-t[1]
    d, e, f = t[1], t[1]-2*t[2], t[3]-t[2]
    resultante = (u*f-w*d)**2-(u*e-v*d)*(v*f-w*e)
    check(resultante != 0, "resultante de los momentos contiguos")
    total = extras = activos = 0
    for r in range(2, 6):
        base = grande(gcd(*t[:r+2]))
        j = (r+3)//2
        objetivo = abs(resultante) if r == 2 else h[j].numerator
        potencia = max(1, j-2)
        conjunto = 1
        for pol in nuevos:
            nuevo = grande(gcd(*pol[:r]))
            check(nuevo % base == 0 and objetivo % nuevo**potencia == 0,
                  "divisibilidad tras una retirada")
            conjunto *= nuevo//base
            total += 1
            extras += nuevo > base
            activos += nuevo > 1
        check(objetivo**2 % conjunto**potencia == 0, "dos comienzos por primo")
    return total, extras, activos


def recorre(m):
    total = [0]*12
    for mascara in range(1, 1 << m):
        a = tuple(x for x in range(1, m+1) if mascara >> (x-1) & 1)
        if any((x-y) % 2 == 0 for x, y in zip(a, a[1:])):
            continue
        total[0] += 1
        n = len(a)
        h, d, perfiles = calculo(a)
        if max(a) <= 10:
            check(h == cortes(a), "cortes por subconjuntos")
            total[1] += n+1
        signo = coste(a)
        for i, t in enumerate(contenido_grande(a, h, signo, primos(m)), 9):
            total[i] += t
        check(h == h[::-1] and d == d[::-1] and d[1] == signo, "extremos")
        check(d[n//2] == prod(abs(x-y) for x in a if x % 2 for y in a if y % 2 == 0),
              "resultante central")
        verifica_centro(a, h, d)
        breve = verifica_divisores(h, d, signo)
        total[2] += breve != signo
        for p in primos(m):
            s = perfiles.get(p, [0]*n)
            total[3] += 1
            total[4] += contrasta_perfil(h, p, val(signo, p), s)
            total[8] += contrasta_intervalos([val(x, p) for x in h], s)
            if p*p <= m or p == 2:
                continue
            k = max(sum(x % p == r for x in a) for r in range(p))
            completas = [u for u in (tuple(range(y, m+1, p)) for y in range(1, p+1))
                         if set(u).issubset(a)]
            if not completas:
                continue
            total[5] += 1
            check(s[0] == k-1 and s[0] >= m//p-1, "clase completa")
            copia = s[:]
            for u in completas:
                for t in range(len(u)):
                    valor = len(u)-1-2*t
                    check(valor in copia, "bloque de la progresión")
                    copia.remove(valor)
            if k > 1:
                total[6] += 1
                check(max(x-y for x, y in zip(s, s[1:])) <= 2, "salto de dos")
                total[7] += val(h[1], p) != -s[0]
    return total


def prueba_empate():
    a = (1, 2, 3, 6, 7, 10)
    h, d, perfiles = calculo(a)
    check(h[1] == Q(4, 189) and h[1]/h[2] == Q(75, 7), "empate de 5")
    check(perfiles[5] == [1, 1, 0, 0, -1, -1], "repetición en el empate")
    return [val(x, 5) for x in h], [val(x*y, 5) for x, y in zip(h, d)]


def vandermonde(u):
    return prod((x-y)**2 for x, y in combinations(u, 2))


def determinante_pares(filas, ys):
    # Dos filas y dos columnas tras multiplicar por los pares indicados.
    g = [1]
    for y in ys:
        h = [0]*(len(g)+2)
        for i, t in enumerate(g):
            h[i] += t*y*(y+1)
            h[i+1] -= t*(2*y+1)
            h[i+2] += t
        g = h
    (a, b), (c, d) = [[sum(x*t for x, t in zip(f[k:], g)) for k in range(2)]
                      for f in filas]
    return a*d-b*c


def prueba_generacion():
    # Todas las formas reducidas de rango dos en cuatro columnas sobre F_5.
    total = 0
    p = 5
    for pivotes in combinations(range(4), 2):
        libres = [(i, j) for i in range(2) for j in range(pivotes[i]+1, 4)
                  if j not in pivotes]
        for valores in product(range(p), repeat=len(libres)):
            filas = [[int(j == pivotes[i]) for j in range(4)] for i in range(2)]
            for (i, j), t in zip(libres, valores):
                filas[i][j] = t
            check(any(determinante_pares(filas, (y,)) % p for y in range(p)),
                  "dos condiciones de evaluación independientes")
            total += 1
    # En característica tres, el núcleo generado por 1 y X^3-X impide la conclusión.
    fuera = [[0, 0, 1, 0], [0, 1, 0, 1]]
    check(all(determinante_pares(fuera, (y,)) % 3 == 0 for y in range(6)),
          "necesidad del límite de grado")
    comparaciones = positivos = 0
    for mascara in range(1, 1 << 10):
        a = tuple(x for x in range(1, 11) if mascara >> (x-1) & 1)
        if len(a) < 6 or any((x-y) % 2 == 0 for x, y in zip(a, a[1:])):
            continue
        _, g = gram(a)
        for m in (1, 2):
            # El contenido se recupera evaluando en una malla de cinco puntos,
            # pues el grado individual es cuatro y los primos son >=5.
            u, v = g[:2]
            menores = gcd(*(u[i]*v[j]-u[j]*v[i]
                            for i, j in combinations(range(2+2*m), 2)))
            valores = gcd(*(determinante_pares(g[:2], ys)
                            for ys in product(range(5), repeat=m)))
            for p in (5, 7, 11, 13):
                if 2+2*m > p:
                    continue
                check(val(menores, p) == val(valores, p), "contenido rectangular")
                comparaciones += 1
                positivos += menores % p == 0
    check(positivos > 0 and total == 806, "casos del contenido")
    return total, comparaciones, positivos


def prueba_variacion():
    p = 29
    c = tuple(range(1, p+1)) + (30, 31, 32, 59, 60, 61)
    seleccion = (4, 6, 8, 10, 12, 14, 16, 24, 26, 28)
    den = masas(c)
    pesos = [sum(Q(p*p, d) for x, d in zip(c, den) if (x-r) % p == 0)
             for r in (1, 2, 3)]
    u = [v.numerator*pow(v.denominator, -1, p) % p for v in pesos]
    check(u == [14, 2, 14], "masas de las tres clases")

    def residuo(ys):
        w = [v*prod((x-y)*(x-y-1) for y in ys) % p
             for x, v in enumerate(u, 1)]
        return (w[0]*w[1] + 4*w[0]*w[2] + w[1]*w[2]) % p

    check(residuo(seleccion) == 0, "cancelación en orden dos")
    total = ceros = simultaneos = interiores = 0
    b_c, matriz_c = gram(c)
    altos = smith(b_c, matriz_c, 31)[:2]
    check(altos == [1, 1], "dos exponentes del segundo primo")
    for ys in combinations(range(4, p, 2), 10):
        retirados = {t for y in ys for t in (y, y+1)}
        a = tuple(x for x in c if x not in retirados)
        v = masas(a)
        h = sum(Q(p**4*(x-y)**2, v[i]*v[j]) for i, x in enumerate(a)
                for j, y in enumerate(a) if i < j)
        check(h.numerator * pow(h.denominator, -1, p) % p == residuo(ys),
              "retirada y multiplicación de masas")
        total += 1
        ceros += residuo(ys) == 0
        h1 = sum(Q(1, z) for z in v)
        if val(h1, p) == -2 and val(h, p) == 0:
            externos = all(val(z, q) == 0 for z in (h1, h) for q in (67, 71, 73))
            simultaneos += externos
            interiores += externos and [val(1/h1, 31), val(h1/h, 31)] == altos
    check(0 < interiores <= simultaneos < total-ceros, "lista de primos dentro y fuera")
    activos = []
    for t in (1, 2):
        cuenta = 0
        for inds in combinations(range(len(seleccion)), t):
            otros = tuple(y for i, y in enumerate(seleccion) if i not in inds)
            cuenta += any(residuo(otros+ys) for ys in product(range(5), repeat=t))
        check(cuenta >= (1-2*(3-2)*Q(t, 10))*len(list(combinations(seleccion, t))),
              "extensión de las variaciones")
        activos.append(cuenta)
    # Las cuatro configuraciones comparten siete retiradas aleatorias.
    conjuntas = totales = 0
    for ys in combinations(range(8, p, 2), 7):
        totales += 1
        buena = True
        for mascara in ((), (4,), (6,), (4, 6)):
            zs = ys+mascara
            primero = sum(v*prod((x-y)*(x-y-1) for y in zs)
                          for x, v in enumerate(u, 1)) % p
            buena = buena and primero != 0 and residuo(zs) != 0
        conjuntas += buena
    check(0 < conjuntas < totales, "configuraciones simultáneas")
    return total, ceros, activos, (conjuntas, totales), simultaneos, interiores


def prueba_potencias():
    total = 0
    for p in (5, 7, 11, 13):
        for d in range(1, 7):
            raices = [p*i+1 for i in range(d)]
            malos = [y for y in range(1, p*p)
                     if prod(y-x for x in raices) % (p**(d+1)) == 0]
            check(len(malos) <= d, "interpolación módulo una potencia")
            total += len(malos)
    return total


def seleccion_local(p, k, j, ys, alterar=False):
    # Único resto. Comparación de la fórmula de polos con el determinante directo.
    t = k+ys
    e = tuple(x for x in k if x % 2)
    w = {x: pow(prod(x-z for z in t if z != x), -1, p)*(-1)**x for x in t}
    base = {x: -2*pow(prod(x-z for z in k if z != x), -1, p) for x in e}
    perfil = []
    for s in (j, j-1):
        bruto = sum(vandermonde(u)*prod(w[x] for x in u)
                    for u in combinations(t, s)) % p
        den = prod(x-y for x in e for y in ys)
        numerador = sum(vandermonde(u)*prod(base[x] for x in u)
                        * prod(x-y for x in e if x not in u for y in ys)
                        for u in combinations(e, s))
        check((bruto*den-numerador-int(alterar)) % p == 0, "polos de una clase")
        perfil.append(bruto)
    return perfil


def prueba_seleccion():
    buenos = malos = 0
    casos = [(11, (0, 1, 2, 5), 2), (13, (0, 1, 2, 3, 5), 3),
             (17, (0, 1, 2, 3, 5, 7), 3), (19, (0, 1, 3, 5, 7, 9), 4)]
    for p, k, j in casos:
        candidatos = [x for x in range(0, p, 2) if x not in k]
        resultados = [seleccion_local(p, k, j, u) for u in combinations(candidatos, j)]
        total = sum(0 not in v for v in resultados)
        check(total > 0, "selección conjunta de dos órdenes")
        buenos += total
        malos += len(resultados)-total
    check(malos > 0, "caso con cancelación en un orden")
    return buenos, malos


def prueba_dos_ordenes():
    res = []
    p = 13
    for extra in ((4, 6, 8), (4, 8, 10)):
        base = tuple(sorted(2+p*t for t in (0, 1, 2, 3, 5)+extra))
        a = tuple(sorted(set(base) | {x+1 for x, y in zip(base, base[1:])
                                      if (y-x) % 2 == 0}))
        h, _, s = calculo(a)
        local = seleccion_local(p, (0, 1, 2, 3, 5), 3, extra)
        for t, i in enumerate((3, 2)):
            check((val(h[i], p) == -i*(len(base)-i)) == bool(local[t]),
                  "paso a los nodos enteros")
        res.append(([val(h[i], p) for i in (2, 3)], s[p][:3]))
    check(res[0][0] != res[1][0], "pérdida de un solo orden")
    return res


def prueba_pares_libres():
    # Promedio por traslación en el periodo de los restos por primo.
    qs = (5, 7, 11)
    largo = prod(qs)
    hits = {x for x in range(largo) if any(x % p == 0 for p in qs)}
    pares = 0
    for x in hits:
        siguiente = next(i for i in range(1, max(qs)+1) if (x+i) % largo in hits)
        pares += int(siguiente % 2 == 0)
    rho = sum(Q(1, p) for p in qs)
    check(Q(len(hits)+pares, largo) <= 3*rho/2, "coste de alternar")
    tasas = []
    for p in qs:
        pasos = [next(i for i in range(1, p+1) if (x+i) % largo in hits)
                 for x in range(0, largo, p)]
        cuenta = sum(d % 2 == 0 for d in pasos)
        check(2*cuenta <= len(pasos), "paridad del siguiente salto")
        for t in range(1, p):
            cola = prod(Q(max(0, q-t), q) for q in qs if q != p)
            check(Q(sum(d > t for d in pasos), len(pasos)) == cola,
                  "cola de la distancia permitida")
        tasas.append((cuenta, len(pasos)))
    return len(hits), pares, tasas


def polinomio_par(filas, j):
    # Coeficientes en orden creciente de Y, mediante expansión por filas.
    previo = {(): [1]}
    for i in range(j):
        nuevos = {}
        for columnas in combinations(range(j), i+1):
            z = [0]*(2*i+3)
            for k, v in enumerate(columnas):
                a, b, c = filas[i][v:v+3]
                for h, t in enumerate(previo[columnas[:k]+columnas[k+1:]]):
                    signo = (-1)**(i+k)
                    for u, w in enumerate((c-b, a-2*b, a)):
                        z[u+h] += signo*t*w
            nuevos[columnas] = z
        previo = nuevos
    return previo[tuple(range(j))]


def grado_gcd(a, b):
    a, b = [Q(x) for x in a], [Q(x) for x in b]
    while b:
        while len(a) >= len(b):
            q = a[-1]/b[-1]
            k = len(a)-len(b)
            for i, t in enumerate(b):
                a[k+i] -= q*t
            while a and not a[-1]:
                a.pop()
        a, b = b, a
    return len(a)-1


def prueba_vecinos():
    familias = [tuple(range(1, 13)), tuple(range(1, 9))+(13, 14, 15, 16),
                (1, 2, 5, 6, 9, 10, 11, 12, 15, 16, 23, 24),
                tuple(range(1, 9))+(11, 12, 15, 16, 17, 18)]
    cuentas = casos = 0
    for a in familias:
        b, g = gram(a)
        pols = [polinomio_par(g, j) for j in range(1, 6)]
        for t, u in zip(pols, pols[1:]):
            check(grado_gcd(t, u) == 0, "resultante de órdenes vecinos")
            cuentas += 1
        for y in a:
            if y+1 not in a:
                continue
            resto = tuple(x for x in a if x not in (y, y+1))
            den, filas = gram(resto)
            h = principales(den, filas)
            for j, pol in enumerate(pols, 1):
                check(sum(t*y**k for k, t in enumerate(pol)) == b**j*h[j],
                      "polinomio de la retirada contigua")
                casos += 1
    # Ensayo exploratorio a distancia dos, sin presumir la conclusión general.
    intentos = comunes = 0
    for m in range(8, 18):
        for mascara in range(1 << (m-2)):
            a = (1,)+tuple(x for x in range(2, m) if mascara >> (x-2) & 1)+(m,)
            if len(a) < 8 or any((x-y) % 2 == 0 for x, y in zip(a, a[1:])):
                continue
            _, g = gram(a)
            for j in range(1, min(3, (len(a)-6)//2)+1):
                intentos += 1
                comunes += grado_gcd(polinomio_par(g, j), polinomio_par(g, j+2)) > 0
    return cuentas, casos, intentos, comunes


def bandas():
    # Potencias en las uniones de sucesos y en el ejemplo de altura.
    a, b, t = Q(7, 12), Q(59, 100), Q(9, 50)
    l, r, u = Q(3, 8), Q(19, 100), Q(49, 50)
    cotas = [t+r-l, 2*l-u, b+2*t-u, b+t+37*(l+t-a), b+10*l-9*a, 2*b-1-r]
    for nu, k in ((Q(4, 5), Q(21, 50)), (u, Q(3, 5))):
        cotas.extend([2*l-nu, k+2*t-nu, k+t+37*(l+t-a)])
        check(max(cotas[-2:]) == -Q(1, 50), "margen de las variaciones")
    cotas.extend([Q(4, 5)-(2-2*a), b-Q(3, 5), 2*t+b-1])
    cotas.extend([Q(61, 100)+2*t-u, l-a])
    check(max(cotas) < 0 and 2*b-1 == t, "margen de las potencias")
    ventaja = Q(95-51, 100)+Q(9, 10)*Q(2, 3)-1
    check(ventaja > 0 and Q(1, 100)+Q(999, 1000)>1, "margen de la altura")
    return [str(v) for v in cotas], str(ventaja)


def negativas():
    a = (1, 2, 3, 6, 7, 10)
    h, d, perfiles = calculo(a)
    alterado = h[:]
    alterado[1] /= 5
    malos = d[:]
    malos[2] *= 5
    centro_falso = h[:]
    centro_falso[3] *= 3
    pruebas = [
        (verifica_centro, (a, centro_falso, d), "menor central"),
        (contrasta_perfil, (h, 5, 1, [1, 0, 0, 0, 0, -1]), "polígono de los menores"),
        (contrasta_perfil, (alterado, 5, 1, perfiles[5]), "producto de R2"),
        (contrasta_perfil, (h, 5, 2, perfiles[5]), "simetría de Smith"),
        (verifica_divisores, (h, malos, coste(a)), "divisores sucesivos"),
        (seleccion_local, (11, (0, 1, 2, 5), 2, (4, 6), True), "polos de una clase"),
    ]
    detectadas = []
    for metodo, args, esperado in pruebas:
        try:
            metodo(*args)
        except Desacuerdo as fallo:
            if str(fallo) != esperado:
                raise
            detectadas.append(esperado)
        else:
            raise Desacuerdo("no se detectó una alteración")
    print("VIOLATION:", ", ".join(detectadas))
    return 10


def main():
    if sys.argv[1:] == ["--self-test"]:
        return negativas()
    if sys.argv[1:]:
        raise SystemExit("Uso: verificar.py [--self-test]")
    print("CONTROL_OK", recorre(12), prueba_empate(), prueba_generacion(), prueba_variacion(),
          prueba_potencias(), prueba_seleccion(), prueba_dos_ordenes(),
          prueba_pares_libres(), prueba_vecinos(), bandas())
    return 0


if __name__ == "__main__":
    sys.exit(main())
