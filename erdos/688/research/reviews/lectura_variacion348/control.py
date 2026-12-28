#!/usr/bin/env python3
"""Pruebas finitas independientes de la lectura de B-348."""

import argparse
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations, product
from math import comb, factorial, gcd, isqrt, lcm, prod
from pathlib import Path


class Fallo(ValueError):
    """Se ha violado una condición matemática o la versión fijada."""


def exigir(condicion, *datos):
    if not condicion:
        raise Fallo(" ".join(map(str, datos)))


def fuentes():
    carpeta = Path(__file__).resolve().parents[2] / "packets" / "variacion_filas"
    for nombre, huella in (
        ("informe.md", "f4fb3bece1bc3449cab4d7edd16dfe15ac269ec590b54ab0f202569e121cc7ff"),
        ("verificar.py", "ef4ed53859e0cea1f2a1d3d4ce77598c6d99a25d7ab0be74c7961bdf4a532936"),
    ):
        exigir(sha256((carpeta / nombre).read_bytes()).hexdigest() == huella,
               "cambió la fuente", nombre)


def intervalos(n, *bandas):
    # La serie hasta 6 prueba 1/e < 46/125.
    exigir(46 * sum(F(1, factorial(j)) for j in range(7)) > 125, "extremo inferior")
    for banda in bandas:
        primero, ultimo = banda[0], banda[-1]
        exigir(primero**125 > n**46 and ultimo**2 < n, "potencias", n, banda)
        primos = tuple(p for p in range(primero, ultimo + 1)
                       if all(p % j for j in range(2, isqrt(p) + 1)))
        exigir(banda == primos, "primos intermedios", banda)


def enteros():
    # Comparar (7c) con B-210 usando las mismas dos familias.
    valores = (F(1, 3), F(1, 2), F(7, 10), F(3, 4), F(1), F(5, 4), F(2))
    mejores = []
    for a in valores:
        r = 1 / a
        viejo = (r*r+r+1 if r <= 1 else max(3, 1+r)) / min(1, r*r)
        c = max(1, 1/(2*a*a))
        if c*(1+a)**2 < viejo:
            mejores.append(a)
        for d, y in product(range(27), repeat=2):
            h = d if y else 0
            w = max(0, d+y-1)
            z = (a*d-y)**2 - a*a*d - y
            exigir(h <= w <= c*((1+a)**2*h+z), "comparación (7c)", a, d, y)
            if a == 1:
                exigir(2*w <= 6*h+z, "residuo entero (7d)", d, y)
    exigir(mejores == [F(7, 10)], "comparación con B-210", mejores)
    # En los convergentes de raíz de dos el entero de (7f) vale ±1.
    x, y = 1, 1
    for j in range(30):
        exigir(x*x-2*y*y == (-1)**(j+1), "frontera entera (7f)", x, y)
        x, y = x+2*y, x+y

    # Dos visitas solitarias en filas abstractas. Se proyecta el impulso
    # inicial sobre k modos. Incluso en el máximo el recorte es cero.
    for t in (5, 7, 11, 13):
        m, k = t*t, t
        exigir(2*F(k, m)-F(1, 2) <= 0, "visitas solitarias", m)
        exigir((8+m)*t*F(2, m) > 1, "lectura sin masas de (7b)", m)
    return len(valores)*27**2


def multiplicador(p, m, modos):
    # La fila visita a la otra clase de P periódicamente, con periodo q.
    # Todas sus frecuencias no constantes tienen el mismo multiplicador.
    q = 13 if p == 11 else 11
    t = 9
    exigir(m % q == 0 and len(modos) == (m+t-1)//t, "periodo", p)
    pesos = [sum((h+k*(m//q)) % m in modos for h in modos)
             for k in range(q)]
    exigir(len(set(pesos[1:])) == 1, "multiplicadores no constantes", p)
    c = F(pesos[1], pesos[0])
    f0 = t*(1-c)/q
    exigir(0 < f0 < 1 <= f0+t*c, "recorte del detector", p)
    return 1-f0


def detector(mutacion):
    n, P, R = 572, (11, 13), (17, 19)
    intervalos(n, P, R[:1], R[1:])
    # Los dos conjuntos de diferencias dan valores fraccionarios de H.
    l1 = multiplicador(11, n//11, {0, 4, 12, 36, 1, 2})
    l2 = multiplicador(13, n//13, {4, 12, 16, 20, 36})
    escala = lcm(l1.denominator, l2.denominator)
    u, v = int(l1*escala), int(l2*escala)
    exigir((escala, u, v) == (1430, 605, 728), "pesos del detector", escala, u, v)
    # Los sitios de cada clase se guardan en los bits de un entero.
    clases = {p: [sum(1 << x for x in range(z or p, n+1, p)) for z in range(p)]
              for p in P+R}
    ensayos = brechas = 0
    for i, j in product(range(11), range(13)):
        a, b = clases[11][i], clases[13][j]
        puros = a & ~b, b & ~a
        h = escala*(a.bit_count()+b.bit_count()) - sum(
            peso*xs.bit_count() for peso, xs in zip((u, v), puros))
        precios = []
        for q in R:
            tabla = [(u*(x & puros[0]).bit_count(), v*(x & puros[1]).bit_count())
                     for x in clases[q]]
            total = list(map(sum, tabla))
            comun = min(total)
            libre = sum(map(min, zip(*tabla)))
            brechas += comun > libre
            candidato = libre if mutacion else comun
            exigir(candidato in total and candidato == comun,
                   "una sola clase en (7i), P", (i, j), "q", q,
                   "precio", candidato, "mínimo realizable", comun)
            precios.append(total)
        optimo = None
        for z, x in enumerate(clases[17]):
            for zz, y in enumerate(clases[19]):
                partes = (a, b, x, y)
                ocupados = (a | b | x | y).bit_count()
                w = sum(t.bit_count() for t in partes) - ocupados
                h0 = (a & (x | y)).bit_count() + (b & (x | y)).bit_count()
                z1 = 2*((a & b).bit_count()+(x & y).bit_count()
                        -sum((e & f).bit_count() for e in (a, b) for f in (x, y)))
                # Las dobles visitas cuentan dos veces en Phi y una en h0.
                phi = h + sum(peso*((xs & (x | y)).bit_count()
                                    + (xs & x & y).bit_count())
                              for peso, xs in zip((u, v), puros))
                exigir(phi == h+precios[0][z]+precios[1][zz], "linealidad", i, j)
                exigir(escala*h0 <= phi <= 18*escala*w and 2*w <= 6*h0+z1,
                       "detector y resto finito", i, j, z, zz)
                optimo = phi if optimo is None else min(optimo, phi)
                ensayos += 1
        exigir(optimo == h+sum(map(min, precios)), "óptimo global", i, j)
    exigir(ensayos == prod(P+R) and brechas == 22, "barrido incompleto")
    return ensayos, brechas


def aproximaciones():
    # Error cuadrático al aproximar la convolución por traslaciones.
    cuentas = 0
    for t in (3, 5, 7, 11):
        k = 5*t
        for j in range(21):
            objetivo = min(20, t*j)
            numerador = sum(comb(k, s)*j**s*(20-j)**(k-s)
                            * (20*min(k, t*s)-k*objetivo)**2
                            for s in range(k+1))
            exigir(numerador <= t*k*20**(k+2), "aproximación por traslaciones", t, j)
            cuentas += 1
    return cuentas


# Aritmética gaussiana para los productos hermíticos y de Hankel.
I = ((1, 0), (0, 1), (-1, 0), (0, -1))
CERO = (0, 0)


def suma(xs):
    a = b = 0
    for x, y in xs:
        a += x
        b += y
    return a, b


def escala(k, z):
    return k*z[0], k*z[1]


def resta(z, w):
    return z[0]-w[0], z[1]-w[1]


def mult(z, w):
    a, b = z
    x, y = w
    return a*x-b*y, a*y+b*x


def conj(z):
    return z[0], -z[1]


def norma(z):
    return z[0]**2+z[1]**2


def interior(z, w):
    return suma(mult(conj(x), y) for x, y in zip(z, w))


def ejes(m):
    # Base real ortogonal por bloques de clases del 11.
    for r in range(11):
        xs = tuple(range(r, m, 11))
        yield dict.fromkeys(xs, 1)
        for k in range(1, len(xs)):
            yield {**dict.fromkeys(xs[:k], 1), xs[k]: -k}


def energia(perfiles, Q, m):
    # Todos los resultados y todos los ejes. Fase de W distinta en
    # los tres últimos sitios. Las normas se dividen por la longitud.
    e = list(ejes(m))
    exigir(len(e) == m and all(sum(b.get(i, 0)*x for i, x in a.items()) == 0
                               for j, a in enumerate(e) for b in e[:j]), "base")
    D = prod(Q)
    potencias = [sum(x*x for x in a.values()) for a in e]
    escala_ejes = lcm(*potencias)
    unidad = m*D*D*escala_ejes
    casos = len(perfiles)
    v2, vtotal, grandes = F(), F(), F()
    marcas = 0
    acumuladas = [[] for _ in perfiles]
    for a, s in zip(e, potencias):
        fase = {x: escala(c, I[int(x >= m-3)]) for x, c in a.items()}
        todos = suma(fase.values())
        fila = []
        l = 0
        for q in Q:
            tabla = []
            for r in range(q):
                bruto = suma(z for x, z in fase.items() if x % q == r)
                xi = resta(escala(D, bruto), escala(D//q, todos))
                marca = norma(bruto) > 4*s
                l += marca
                if marca:
                    grandes += F(norma(xi), q*m*s*D*D)
                tabla.append((xi, CERO if marca else xi))
            media = escala(D//q, suma(t[1] for t in tabla))
            fila.append([(x, resta(escala(D, y), media)) for x, y in tabla])
        marcas += l
        exigir(3*l*min(Q) <= 2*m, "Gram de las marcas", l)
        cuadrado = cuarto = 0
        for idx, z in enumerate(perfiles):
            a0, a1, a2 = (tab[r] for tab, r in zip(fila, z))
            c = norma(suma((a0[0], a1[0], a2[0])))
            cuadrado += c
            acumuladas[idx].append(c*(escala_ejes//s))
            cuarto += norma(suma((a0[1], a1[1], a2[1])))**2
        v = F(cuadrado, casos*m*s*D*D)
        v2 += v*v
        vtotal += v
        exigir(F(cuarto, casos*(m*s*D**4)**2) <= 36*v/m+3*v*v, "resto de (20)")
    # La covarianza se calcula de nuevo por diferencias, antes de cambiar de base.
    c2 = sum((m if h == 0 else 2*(m-h))
             * sum((D//q if h % q == 0 else 0)*D-(D//q)**2 for q in Q)**2
             for h in range(m))
    exigir(v2 <= F(c2, m*m*D**4) and marcas > 0, "Parseval doble (17)")
    exigir(vtotal == sum(F(q-1, q*q) for q in Q), "traza")
    for k in (1, 3, 5):
        ez2 = F(sum(sum(sorted(t, reverse=True)[:k]) for t in acumuladas), casos*unidad)
        exigir(max(0, ez2-2*grandes)**2 <= 4*k*(36*vtotal/m+3*v2), "energía (16)", k)
    return marcas


def walsh(d):
    h = list(d)
    k = 1
    while k < len(h):
        for j in range(0, len(h), 2*k):
            for i in range(j, j+k):
                h[i], h[i+k] = h[i]+h[i+k], h[i]-h[i+k]
        k *= 2
    return h


def mascaras():
    # 103 bloques de cinco, el último con tres posiciones vacías.
    # Todas las visitas están en índices de la forma j*M/4.
    m, t = 512, 5
    a, b = (64, 1, 7, 0), (0, 0, 9, 65)
    na, nb = sum(a), sum(b)
    dif = [nb*x-na*y for x, y in zip(a, b)]
    g = [min(x+y, t) if d > 0 else 0 for x, y, d in zip(a, b, dif)]
    acumulado = [0]*4
    segundos = [0]*4
    media = [CERO]*4
    cantidad = vacias = 0
    for v, w, y, z in product(range(t), repeat=4):
        modos = [j*t+(v+w*(j % t)+y*((j//t) % t)+z*(j//(t*t))) % t
                 for j in range((m+t-1)//t)]
        if modos[-1] >= m:
            modos.pop()
            vacias += 1
        sumas = [suma(I[(h*j) % 4] for h in modos) for j in range(4)]
        for i, x in enumerate(g):
            valor = suma(escala(r, sumas[(i-j) % 4]) for j, r in enumerate(g))
            error = resta(escala(t, valor), (m*x, 0))
            media[i] = suma((media[i], error))
            segundos[i] += norma(error)
            acumulado[i] += min(2*m, max(0, 4*valor[0]-m))
        cantidad += 1
    exigir(vacias*5 == cantidad*3 and media == [CERO]*4, "último bloque")
    exigir(max(segundos) <= t*m*cantidad*sum(x*x for x in g), "varianza (7a)")
    perdida = F(sum(max(x, 0) for x in dif), na*nb) - F(
        sum(x*y for x, y in zip(acumulado, dif)), na*nb*cantidad*2*m)
    exigir(0 < perdida <= (8+F(m, na))*t*4/m < 1, "pérdida (7b)", perdida)
    return cantidad, vacias, perdida


def recorte_fijo(a, b):
    # Proyección en un octavo de los modos de Walsh y recorte a [-6,6].
    m, na, nb = len(a), sum(a), sum(b)
    g = [m*(nb*x-na*y) for x, y in zip(a, b)]
    c = walsh(g)
    indices = sorted(range(m), key=lambda j: -abs(c[j]))[:m//8]
    d = [0]*m
    for j in indices:
        d[j] = c[j]
    h = walsh(d)
    fg = sum(x*y for x, y in zip(g, h))
    exigir(fg == sum(x*x for x in d) and 8*fg >= m*sum(x*x for x in g),
           "proyección de proporción fija")
    tope = 6*m*na*nb
    salida = [min(tope, max(-tope, y)) for y in h]
    ventaja = F(sum(x*y for x, y in zip(g, salida)), 2*tope*m*na*nb)
    return ventaja, h != salida


def probabilidad():
    m, Q = 64, (11, 13, 17)
    D = prod(Q)
    perfiles = list(product(*(range(q) for q in Q)))
    marcas = energia(perfiles, Q, m)
    medias = [0]*m
    tabla = {}
    restos = [0]*11
    # H es el indicador de grado exactamente uno.
    esperado = sum(prod(t-1 for t in Q if t != q) for q in Q)
    minimo, recortados = 1, 0
    for z in perfiles:
        a = [int(i % 11 == z[0])+int(i % 13 == z[1]) for i in range(m)]
        b = [int(i % 17 == z[2]) for i in range(m)]
        ventaja, activo = recorte_fijo(a, b)
        minimo = min(minimo, ventaja)
        recortados += activo
        total = [x+y for x, y in zip(a, b)]
        h = [int(x == 1) for x in total]
        medias = [x+y for x, y in zip(medias, h)]
        coef = walsh([D*x-esperado for x in h])
        tabla[z] = max(map(abs, coef))
        # Para A=(11,13), B=(17,), se conoce solo el resto del 11.
        # Con denominador 24, la parte alta es
        # 143 X_13 - 11 - 24(17 X_17 - 1).
        restos[z[0]] += sum(143*(i % 13 == z[1])-11-24*(17*(i % 17 == z[2])-1)
                            for i in range(z[0], m, 11))
    exigir(medias == [esperado]*m and not any(restos), "ley puntual y lista previa")
    maximo = 0
    for z, valor in tabla.items():
        bruto = sum((D//q)*sum(max(0, valor-tabla[z[:j]+(r,)+z[j+1:]])**2
                                for r in range(q)) for j, q in enumerate(Q))
        maximo = max(maximo, bruto)
    v = F(maximo, D*(D*m)**2)
    exigir(0 < v <= F(16, min(Q))*(2+sum(F(1, q) for q in Q)), "reemplazos (23)")
    exigir(minimo > 0 and recortados > 0, "recorte sin contraste")
    return len(perfiles), marcas, v, recortados, minimo


def hankel():
    m = 16
    # La señal inicial tiene autocorrelación cíclica nula fuera del origen.
    base = [I[((i//4)*(i % 4)) % 4] for i in range(m)]
    exigir(all(interior(base, base[t:]+base[:t]) == CERO for t in range(1, m)),
           "autocorrelación de partida")
    pruebas = 0
    for cambio in (0, 1, -2):
        g = [suma((base[i], escala(cambio, base[(i+4) % m]))) for i in range(m)]
        corr = [interior(g, g[t:]+g[:t]) for t in range(m)]
        exigir(all(v == CERO for j, v in enumerate(corr) if j % 4), "correlación")
        potencias = [suma(mult(corr[4*t], I[(-h*t) % 4]) for t in range(4))
                     for h in range(m)]
        exigir(all(b == 0 and a >= 0 for a, b in potencias), "energías de Fourier")
        espectro = sorted((a for a, _ in potencias), reverse=True)
        exigir(sum(espectro) == m*corr[0][0], "Parseval")
        for t in (2, 67, 10**6):
            # Nodos (3+4i)/5 y el mismo rotado por (t+i)/(t-i).
            d = 5*(t*t+1)
            z = escala(t*t+1, (3, 4))
            w = mult((3, 4), (t*t-1, 2*t))
            exigir(z != w and norma(z) == norma(w) == d*d, "nodos de las ondas")
            u, v = [], []
            x = y = I[0]
            for i in range(m):
                u.append(escala(d**(m-1-i), x))
                v.append(escala(d**(m-1-i), y))
                x, y = mult(x, z), mult(y, w)
            exigir(x != (d**m, 0) and y != (d**m, 0), "nodo dentro de la malla")
            for k in (1, 2):
                b = u if k == 1 else [resta(x, y) for x, y in zip(u, v)]
                for ancho in range(1, m//2+1):
                    alto = m-ancho+1
                    a = interior(u[:alto], u[:alto])[0]
                    e = a if k == 2 else 1
                    c = interior(u[:alto], v[:alto]) if k == 2 else CERO
                    det = a*e-norma(c)
                    exigir(det > 0, "Gram singular")
                    hs = 0
                    bruto = []
                    for j in range(ancho):
                        columna = g[j:j+alto]
                        bruto.append(interior(columna, b[j:j+alto]))
                        s = interior(u, columna)
                        r = interior(v, columna) if k == 2 else CERO
                        hs += e*norma(s)+a*norma(r)-2*mult(conj(s), mult(c, r))[0]
                    exigir(0 <= hs <= det*sum(espectro[:k]), "Hankel (25)", ancho, t)
                    pesos = [min(i+1, m-i, ancho) for i in range(m)]
                    energ = sum(r*norma(x) for r, x in zip(pesos, b))
                    borde = sum(norma(x) for r, x in zip(pesos, g) if r < ancho)
                    total = suma(bruto)
                    error = resta(escala(ancho, interior(g, b)), total)
                    exigir(det*norma(total) <= hs*energ, "interior (26)", ancho)
                    exigir(norma(error) <= ancho**2*borde*interior(b, b)[0],
                           "bordes (26)", ancho)
                    pruebas += 1
    return pruebas


def por_divisores(n, R, tipos, g):
    # Ternas de sitios crecientes. La caja contiene el valor con todas
    # las permutaciones de tres etiquetas, usando sus grados centrados.
    cajon = {}
    perm = list(permutations(range(len(g)), 3))
    for a, b, c in product(range(len(g)+1), repeat=3):
        cajon[a, b, c] = sum(g[i][a]*g[j][b]*g[k][c] for i, j, k in perm)
    total = dobles = aporte = 0
    for d in range(1, (n-1)//2+1):
        lista = [q for q in R if d % q == 0]
        if not lista:
            continue
        peso = sum(q*q for q in lista)
        parcial = 0
        for k in range(2, (n-1)//d+1):
            for j in range(1, k):
                if gcd(j, k) != 1:
                    continue
                a, b = j*d, k*d
                parcial += sum(cajon[tipos[x], tipos[x+a], tipos[x+b]]
                               for x in range(1, n-b+1))
        if len(lista) == 2:
            dobles += 1
            aporte += 6*lista[1]**2*parcial
        total += 6*peso*parcial
    exigir(dobles > 0 and aporte != 0, "doble divisor sin efecto")
    return total, aporte


def cubos():
    n, P, R = 1013, (19, 23, 29, 31), (13, 17)
    intervalos(n, P, R[:1], R[1:])
    perm = list(permutations(range(len(P)), 3))
    s = sum(F(1, q) for q in R)
    resultados = []
    for origenes in ((0, 0, 0, 0), (1, 2, 3, 5), (10, 5, 6, 7)):
        tipos = [0]
        dp = 0
        for x in range(1, n+1):
            hits = [j for j, p in enumerate(P, 1) if x % p == origenes[j-1]]
            dp += len(hits)
            tipos.append(hits[0] if len(hits) == 1 else 0)
        # Tipo 0 reúne grados cero y múltiples. g representa n G_p.
        g = [[tipos.count(j)-n*(j == i) for i in range(len(P)+1)]
             for j in range(1, len(P)+1)]
        exigir(all(sum(f[i] for i in tipos[1:]) == 0 for f in g), "centrado")
        valor, cambio = por_divisores(n, R, tipos, g)
        completo = distinto = V = maximo = minimo = 0
        elegidos = 0
        for q in R:
            mejor = None
            for z in range(q):
                ix = tipos[z or q::q]
                col = [[f[i] for i in ix] for f in g]
                a = list(map(sum, col))
                C = q*sum(a)
                V += q*sum(a)**2
                maximo = max(maximo, C)
                minimo = min(minimo, C)
                mejor = max(mejor, sum(a)) if mejor is not None else sum(a)
                completo += q*q*sum(a)**3
                sin_etiquetas = sum(a)**3-3*sum(a)*sum(x*x for x in a)+2*sum(x**3 for x in a)
                par = triple = 0
                for i, j, k in perm:
                    par += sum(x*y for x, y in zip(col[i], col[j]))*a[k]
                    triple += sum(x*y*t for x, y, t in zip(col[i], col[j], col[k]))
                distinto += q*q*(sin_etiquetas-3*par+2*triple)
            elegidos += mejor
        exigir(valor == distinto and valor != completo, "expansión de (31)", origenes)
        # En (33) se conserva por separado el coste de todas las
        # frecuencias de P y la cota finita por separación circular.
        senal = [sum(f[i] for f in g) for i in tipos]
        vp = sum(p*sum(sum(senal[z or p::p])**2 for z in range(p)) for p in P)
        masa = n+1-tipos.count(0)
        exigir(vp*sum(F(p-1, p*p) for p in P) >= masa**2*(n-dp)**2, "energía propia")
        cantidad = sum(p-1 for p in P+R)
        resto = F(max(P+R)**2, n)*sum(F(1, j) for j in range(1, cantidad+1))
        exigir(vp+V <= (1+resto)*masa*(n-masa)*n*n, "energía total (33)")
        # Versión finita de la convexidad de §7.3, sin quitar términos o(1).
        exigir(max(elegidos, 0)**3/s**2 + minimo*V <= completo <= maximo*V,
               "desigualdades cúbicas", origenes)
        resultados.append((valor, cambio))
    valores = [v for v, _ in resultados]
    exigir(min(valores) < 0 < max(valores), "no se distinguieron los signos de (31)")
    return resultados


def ejecutar(mutacion):
    fuentes()
    barrido = detector(mutacion)
    grados = enteros()
    errores = aproximaciones()
    recortes = mascaras()
    ley = probabilidad()
    modos = hankel()
    ternas = cubos()
    print("CONTROL_OK lectura B-348")
    print("asignaciones y brechas por primo", *barrido)
    print("residuos enteros y aproximaciones", grados, errores)
    print("máscaras, omisiones finales y pérdida", *recortes)
    print("perfiles, marcas, máximo unilateral, recortes y ventaja mínima", *ley)
    print("rectángulos de Hankel", modos)
    print("numeradores de (31) y aporte del segundo primo", ternas)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="minimizar el resto de un mismo visitante en cada fila por separado")
    args = parser.parse_args()
    try:
        ejecutar(args.self_test)
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
