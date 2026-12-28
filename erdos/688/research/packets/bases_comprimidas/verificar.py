#!/usr/bin/env python3
"""B-358. Contrastes enteros de las bases, los pesos y las restricciones."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, prod


class Desacuerdo(ArithmeticError):
    """Una prueba exacta no da el valor requerido."""


def exigir(condicion, causa, *datos):
    if not condicion:
        raise Desacuerdo(causa, *datos)


M = 10**6
SEMILLAS = ((3163, 6), (3167, 12))
# Auxiliares del dictamen de B-353 §10, en orden A,B,C.
ANTERIORES = (
    (6, 6, 1, ((3527, 1160), (3623, 1561), (3331, 1761))),
    (6, 6, 1, ((3313, 697), (3463, 1962), (3673, 649))),
    (6, 6, 2, ((3733, 945), (3719, 3675), (3203, 1592))),
)
# Construcción nueva. El mismo orden A,D_1,...,D_l,B,C en las cinco restricciones.
NUEVAS = (
    (3, 1, 1, ((3623, 1280), (3301, 1839), (3319, 1001))),
    (3, 2, 2, ((3593, 1251), (3209, 2297), (3793, 1051))),
    (3, 3, 1, ((3539, 2555), (3643, 2145), (3257, 3084),
               (3329, 60), (3229, 905))),
    (2, 1, 2, ((3677, 2851), (3391, 2648), (3803, 2932), (3307, 2755))),
    (2, 2, 1, ((3547, 2048), (3533, 363), (3733, 2561),
               (3499, 832), (3463, 1192), (3541, 3464))),
)


SINGULAR = ((3719, 920), (3259, 2861), (3673, 3043))


def franja():
    return tuple(p for p in range(2, 4001)
                 if p**12 > M**7 and p**72 <= M**43
                 and all(p % d for d in range(2, isqrt(p)+1)))


PRIMOS = franja()


def aristas(h, tipo):
    a, b, c = 2, h-2, h-1
    e = [(0, a), (1, a)]
    for k in range(a+1, b):
        e.extend(((1, k), (k-1, k)))
    e.extend(((0, b), (1, b), (b-1, b)))
    e.extend(((0, c), (1, c), (a, c)) if tipo == 1
             else ((1, c), (a, c), (b, c)))
    exigir(len(e) == 2*h-2 and len(set(e)) == len(e), "grafo", h, tipo)
    return tuple(e)


def encuentro(f, g):
    p, c = f
    r, a = g
    x = c+p*((a-c)*pow(p, -1, r) % r)
    return x if x <= M else 0


def menor(matriz):
    """Determinante en enteros mediante divisiones exactas."""
    n = len(matriz)
    exigir(all(len(f) == n for f in matriz), "matriz cuadrada")
    a = [list(f) for f in matriz]
    divisor = signo = 1
    for j in range(n-1):
        k = next((i for i in range(j, n) if a[i][j]), None)
        if k is None:
            return 0
        if k != j:
            a[k], a[j] = a[j], a[k]
            signo *= -1
        for i in range(j+1, n):
            for l in range(j+1, n):
                x = a[i][l]*a[j][j]-a[i][j]*a[j][l]
                a[i][l], resto = divmod(x, divisor)
                exigir(not resto, "división", j, i, l)
        divisor = a[j][j]
    return signo*a[-1][-1]


def rango(matriz):
    """Eliminación racional para los contrastes al omitir una arista."""
    a = [list(map(F, f)) for f in matriz]
    r = 0
    for j in range(len(a[0])):
        k = next((k for k in range(r, len(a)) if a[k][j]), None)
        if k is None:
            continue
        a[r], a[k] = a[k], a[r]
        for k in range(r+1, len(a)):
            if a[k][j]:
                t = a[k][j]/a[r][j]
                a[k] = [x-t*y for x, y in zip(a[k], a[r])]
        r += 1
    return r


def matriz(filas, pares, sitios, origenes, pasos):
    resultado = []
    for (i, j), x in zip(pares, sitios):
        fila = [0]*(2*len(filas))
        for t, signo in ((i, 1), (j, -1)):
            indice, resto = divmod(x-origenes[t], pasos[t])
            exigir(not resto, "índice", t, x)
            fila[2*t:2*t+2] = [signo, signo*indice]
        resultado.append(fila)
    return resultado


def cofactores(a):
    return tuple(abs(menor([f[1:j]+f[j+1:] for f in a]))
                 for j in range(1, len(a[0]), 2))


def verificar_base(filas, pares, sitios, q, z, cambio):
    h = len(filas)
    ps, cs = zip(*filas)
    d = gcd(*(x-sitios[0] for x in sitios))
    exigir(d == q and all(1+(x-1) % q == z for x in sitios), "máxima", d, q, z)
    por_fila = [[x for x, e in zip(sitios, pares) if i in e] for i in range(h)]
    minimos = [min(s) for s in por_fila]
    di = [gcd(*((x-min(s))//p for x in s)) for p, s in zip(ps, por_fila)]
    exigir(gcd(*di) == d and all(gcd(d, p) == 1 for p in ps), "gcd", di)
    largos = [(max(s)-min(s))//p for p, s in zip(ps, por_fila)]
    a = matriz(filas, pares, sitios, cs, ps)
    base = cofactores(a)
    g = gcd(*base)
    exigir(g and base == tuple(p*g for p in ps), "cofactores", base)
    delta = cofactores(matriz(filas, pares, sitios, [0]*h, [1]*h))
    exigir(all(t == g*prod(ps) for t in delta), "abscisas")
    reducidos = cofactores(matriz(filas, pares, sitios, minimos, [p*d for p in ps]))
    factor = d**(h-2 if cambio == "potencia" else h-1)
    exigir(base == tuple(factor*u for u in reducidos), "potencia")
    pasos = [p*t for p, t in zip(ps, di)]
    minimos_locales = cofactores(matriz(filas, pares, sitios, minimos, pasos))
    u = gcd(*minimos_locales)
    e = [t//d for t in di]
    exigir(minimos_locales == tuple(u*p*t for p, t in zip(ps, e)), "contenido")
    exigir(g == factor*u*(1 if cambio == "local" else prod(e)), "local")
    exigir(4**(h-1)*prod(l//t for l, t in zip(largos, di))*d >=
           u*max(p*l for p, l in zip(ps, largos)), "diámetros")
    for j in range(len(a)):
        menos = a[:j]+a[j+1:]
        if cambio == "arista":
            menos = a
        exigir(rango(menos) == 2*h-3, "arista", j)
        exigir(rango([f[4:] for f in menos]) == 2*h-4, "semillas", j)
    return g//factor, u, tuple(e), base[0]


def muestras(cambio):
    exigir(len(PRIMOS) == 85 and 4000**72 > M**43, "franja")
    respuestas = []
    for datos in (ANTERIORES, NUEVAS):
        usados = set()
        vistos = set(p for p, c in SEMILLAS)
        resumen = []
        for q, z, tipo, auxiliares in datos:
            filas = SEMILLAS+auxiliares
            ps = {p for p, c in auxiliares}
            exigir(ps.isdisjoint(vistos) and len(ps) == len(auxiliares), "etiquetas")
            exigir(all(p in PRIMOS and 1 <= c <= p for p, c in filas), "clases")
            vistos.update(ps)
            pares = aristas(len(filas), tipo)
            sitios = [encuentro(filas[i], filas[j]) for i, j in pares]
            for (i, j), x in zip(pares, sitios):
                p, c = filas[i]
                r, b = filas[j]
                exigir(set(range(c, M+1, p)) & set(range(b, M+1, r)) == {x},
                       "intersección", p, r)
            exigir(len(set(sitios)) == len(sitios) and usados.isdisjoint(sitios),
                   "disjunción")
            usados.update(sitios)
            if cambio == "máxima" and q == 6:
                q = z = 3
            if datos is NUEVAS:
                a, b = sitios[0], sitios[1]
                x = sitios[2*(len(filas)-4)]
                exigir(gcd(b-a, x-a) == q, "testigo del gcd", b-a, x-a)
            resumen.append(verificar_base(filas, pares, sitios, q, z, cambio))
        if datos is ANTERIORES:
            exigir([r[0] for r in resumen] == [142, 12, 104], "B-353")
            exigir([r[3] for r in resumen] == [582093216, 49190976, 426321792],
                   "B-353, menor")
        respuestas.append((len(usados), tuple(r[0] for r in resumen),
                            tuple(r[1] for r in resumen)))
    return tuple(respuestas)


def preparar(cambio):
    """Una clase para cada uno de los 85 primos. Testigos distintos en 52 sitios."""
    filas = list(SEMILLAS)
    sitios = {}
    pruebas = {}
    for q, z, tipo, auxiliares in NUEVAS:
        etiquetas = [0, 1]+list(range(len(filas), len(filas)+len(auxiliares)))
        filas.extend(auxiliares)
        for u, v in aristas(len(etiquetas), tipo):
            i, j = etiquetas[u], etiquetas[v]
            x = encuentro(filas[i], filas[j])
            exigir(x and x not in sitios and (x-z) % q == 0, "disjunción", x)
            sitios[x] = [i, j]
            pruebas.setdefault((q, z), []).append(x)
    filas.extend(SINGULAR)
    disponibles = sorted(set(PRIMOS)-{p for p, c in filas})
    for x in sorted(sitios):
        p = next(p for p in disponibles if all((x-y) % p for y in sitios if x != y))
        disponibles.remove(p)
        sitios[x].append(len(filas))
        filas.append((p, (x-1+(cambio == "testigo")) % p+1))
    for j, p in enumerate(disponibles):
        filas.append((p, 1+(j*j+17*j+19) % p))
    exigir(sorted(p for p, c in filas) == list(PRIMOS), "una clase")
    for x, etiquetas in sitios.items():
        exigir(len(set(etiquetas)) == 3 and
               all((x-filas[i][1]) % filas[i][0] == 0 for i in etiquetas), "testigo")
    return filas, sitios, pruebas


def determinante_dos(a, b):
    return a[0]*b[1]-a[1]*b[0]


def resta(a, b):
    return tuple(x-y for x, y in zip(a, b))


def escala(d, a):
    return tuple(d*x for x in a)


def relaciones(xx, tipo, cambio):
    x, y, u, v, s, w, t, z = xx
    def valor(a, b, j):
        return escala(F(j-a, b-a), (1, b))
    ab = resta(valor(x, y, s), valor(u, v, s))
    if tipo == 1:
        ac = resta(valor(x, y, z), valor(w, t, z))
    else:
        fa = resta(valor(x, y, t), (1, w))
        fb = resta(valor(u, v, z), (1, w))
        ac = resta(escala(z-w, fa), escala((w-t if cambio == "signo" else t-w), fb))
    return determinante_dos(ab, ac)


def pesar_cinco(pares, xx, matriz_base, ps, tipo, q):
    """Mayor peso de (4a), multiplicado por M. Se permite cualquier orden de pasos."""
    necesarias = set()
    sitios = dict(zip(pares, xx))
    for k, par in enumerate(pares):
        resto = matriz_base[:k]+matriz_base[k+1:]
        if rango([f[4:] for f in resto]) == 6:
            necesarias.add(par)
    admisibles = []
    for r in range(2, 5 if tipo == 1 else 4):
        if not any((i, r) in necesarias for i in (0, 1)):
            continue
        for v in {2, 3, 4}-{r}:
            u = 9-r-v
            rv, vu = tuple(sorted((r, v))), tuple(sorted((v, u)))
            if rv not in necesarias or vu not in necesarias:
                continue
            w, t = sitios[rv], sitios[vu]
            if all(gcd(w-sitios[i, r], t-w) == q for i in (0, 1)):
                admisibles.append(ps[r])
    return max(admisibles, default=0)


def mejor(validas, k=0, etiquetas=frozenset(), sitios=frozenset()):
    """Máximos separados de cardinalidad y peso con disjunción de soportes."""
    if k == len(validas):
        return 0, 0
    e, s, peso = validas[k]
    disponibles = mejor(validas, k+1, etiquetas, sitios)
    if e.intersection(etiquetas) or s.intersection(sitios):
        return disponibles
    n, w = mejor(validas, k+1, etiquetas | e, sitios | s)
    return max(n+1, disponibles[0]), max(w+peso, disponibles[1])


def cinco(cambio):
    """Conteo por el grafo, contrastado con menores para cada configuración."""
    filas, _, _ = preparar(cambio)
    contactos = {}
    for i, j in combinations(range(len(filas)), 2):
        x = encuentro(filas[i], filas[j])
        if x:
            contactos[i, j] = contactos[j, i] = x
    exigir((0, 1) not in contactos, "semillas sin cruce")
    completos = []
    for q in (1, 2, 3):
        for z in range(1, q+1):
            def en(i, j):
                return (i, j) in contactos and (contactos[i, j]-z) % q == 0
            comunes = [r for r in range(2, len(filas)) if en(0, r) and en(1, r)
                       and contactos[0, r] != contactos[1, r]]
            totales, conjuntas = [], []
            for tipo, i0, i1 in ((1, 0, 1), (2, 0, 1), (2, 1, 0)):
                solas = [r for r in range(2, len(filas)) if en(i1, r)]
                validas, singulares = [], 0
                for a in comunes:
                    for b in comunes:
                        if not en(a, b) or (tipo == 2 and b < a):
                            continue
                        for c in comunes if tipo == 1 else solas:
                            if c in (a, b) or not en(a, c):
                                continue
                            if tipo == 1 and (b > c or contactos[0, c] == contactos[1, c]):
                                continue
                            if tipo == 2 and not en(b, c):
                                continue
                            etiquetas = (i0, i1, a, b, c)
                            pares = aristas(5, tipo)
                            xx = [contactos[etiquetas[i], etiquetas[j]] for i, j in pares]
                            sub = [filas[i] for i in etiquetas]
                            ps, cs = zip(*sub)
                            matriz_base = matriz(sub, pares, xx, cs, ps)
                            det = menor([f[2:] for f in matriz_base])
                            prueba = relaciones(xx, tipo, cambio)
                            if cambio == "grafo":
                                prueba = 1
                            volumen = (xx[1]-xx[0])*(xx[3]-xx[2])
                            if tipo == 1:
                                volumen *= xx[6]-xx[5]
                            exigir(abs(prueba*volumen) == abs(det)*prod(ps[1:]),
                                   cambio or "dos filas", xx)
                            if det:
                                validas.append((frozenset((a, b, c)),
                                                frozenset(xx),
                                                pesar_cinco(pares, xx, matriz_base, ps, tipo, q)))
                            else:
                                singulares += 1
                n, w = mejor(validas)
                exigir(n*(4-tipo) <= len(comunes) and w <= sum(filas[i][0] for i in comunes),
                       "tope de visitas", q, z)
                conjuntas.extend(validas)
                totales.append((len(validas), singulares, n,
                                sum(bool(t[2]) for t in validas), w))
            juntas = mejor(conjuntas)
            n = len(conjuntas) if cambio == "disjunción" else juntas[0]
            exigir(2*n <= len(comunes), "disjunción")
            completos.append((len(comunes), *totales, juntas))
    sing = SEMILLAS+SINGULAR
    pares = aristas(5, 2)
    xx = [encuentro(sing[i], sing[j]) for i, j in pares]
    reducido = matriz(sing, pares, xx, [c for p, c in sing], [p for p, c in sing])
    exigir(rango(reducido) == 7 and len(set(xx)) == 8 and
           gcd(*(x-xx[0] for x in xx)) == 3, "ejemplo singular")
    exigir(tuple(a[-1] for a in completos) == ((6, 18361), (0, 0), (0, 0),
                                              (1, 0), (1, 3593), (1, 3701)),
           "óptimos de los dos patrones")
    return tuple(completos)


def inclusion(cambio):
    """El filtro de coprimalidad aplicado al visitante B."""
    casos = coincidencias = sin_filtro = 0
    for q, z, tipo, aux in NUEVAS:
        base = SEMILLAS+aux
        a, b = [encuentro(base[i], base[2]) for i in (0, 1)]
        h, residuo = divmod(abs(b-a), q*base[2][0])
        exigir(not residuo and 0 < h < min(PRIMOS), "altura del filtro")
        t0 = (a-SEMILLAS[0][1])//SEMILLAS[0][0]
        factores = [p for p in range(2, h+1)
                    if h % p == 0 and all(p % j for j in range(2, isqrt(p)+1))]
        divisores = [(prod(g), (-1)**k) for k in range(len(factores)+1)
                     for g in combinations(factores, k)]
        for r in PRIMOS:
            if r in {p for p, _ in base[:-2]}:
                continue
            aps = []
            for p, c in (base[0], base[1], base[-3]):
                i0 = (z-c)*pow(p, -1, q) % q
                aps.append({x % r: x for x in range(c+i0*p, M+1, p*q)})
            candidatas = set.intersection(*(set(g) for g in aps))
            directas, cuenta = 0, 0
            for y in candidatas:
                delta = (aps[0][y]-a)//(q*SEMILLAS[0][0])
                directas += gcd(abs(delta), h) == 1
                exigir(gcd(b-a, aps[0][y]-a) == q*gcd(abs(delta), h) or delta == 0,
                       "divisor común", y, delta)
                ind = (aps[0][y]-SEMILLAS[0][1])//SEMILLAS[0][0]
                exigir(ind == t0+q*delta, "residuo de índice")
                cuenta += sum((1 if cambio == "inclusión" else signo)
                              for d, signo in divisores if delta % d == 0)
            exigir(directas == cuenta, "inclusión")
            casos += 1
            sin_filtro += len(candidatas)
            coincidencias += directas
    exigir(0 < coincidencias < sin_filtro, "filtro efectivo")
    return casos, sin_filtro, coincidencias


ALTAS = ((3821, 6), (3823, 12))
CON_ORDEN = (
    (3, 1, 1, ((3527, 3247), (3631, 1633), (3331, 125)), (3373, 1171)),
    (3, 2, 2, ((3659, 2341), (3389, 1838), (3413, 67)), (3511, 2500)),
    (3, 3, 1, ((3571, 1506), (3557, 3018), (3623, 2205), (3391, 2069)), (3541, 1983)),
    (2, 1, 2, ((3581, 70), (3617, 716), (3259, 1692), (3673, 3616)), (3229, 1245)),
    (2, 2, 2, ((3539, 2503), (3187, 1619), (3217, 2886),
               (3221, 2470), (3793, 1199)), (3637, 221)),
)


def estrictas(cambio):
    """Una asignación distinta. Orden estricto, caminos y las cinco clases juntas."""
    clases = dict(ALTAS)
    usados = set()
    pesos = []
    conteos = [0, 0]
    for q, z, tipo, aux, extra in CON_ORDEN:
        base = ALTAS+aux
        h = len(base)
        for p, c in aux+(extra,):
            exigir(p in PRIMOS and 1 <= c <= p and p not in clases, "clases altas")
            exigir(p < min(x[0] for x in ALTAS), "orden de pasos")
            clases[p] = c
        pares = aristas(h, tipo)
        xx = [encuentro(base[i], base[j]) for i, j in pares]
        verificar_base(base, pares, xx, q, z, "")
        r, v, u = (3, 2, 4) if h == 5 and tipo == 1 else (2, 3, 4)
        sitios = dict(zip(pares, xx))
        w, t = sitios[min(r, v), max(r, v)], sitios[v, u]
        a, b = [abs(w-sitios[i, r])//(q*base[r][0]) for i in (0, 1)]
        exigir(all(gcd(w-sitios[i, r], t-w) == q for i in (0, 1)), "camino")
        pesos.append(base[r][0])
        p, c = base[v]
        inicio = c+(z-c)*pow(p, -1, q) % q*p
        for y in range(inicio, M+1, q*p):
            if y == w:
                continue
            filtro = gcd((y-w)//(q*p), a if cambio == "doble" else a*b) == 1
            ambos = all(gcd(w-sitios[i, r], y-w) == q for i in (0, 1))
            exigir(filtro == ambos, "doble")
            conteos[int(filtro)] += 1
        nuevas = [encuentro(f, extra) for f in ALTAS]
        e = pares+((0, h), (1, h))
        todos = xx+nuevas
        exigir(min(todos) > 0 and all((x-z) % q == 0 for x in todos), "sitios altos")
        exigir(usados.isdisjoint(todos) and len(set(todos)) == len(todos), "separación")
        usados.update(todos)
        ps, cs = zip(*(base+(extra,)))
        mat = matriz(base+(extra,), e, todos, cs, ps)
        exigir(rango(mat) == 2*h, "rango ampliado")
        for i in (0, 1):
            indices = [f[2*i+1] for f, par in zip(mat, e) if i in par]
            exigir(gcd(*(k-indices[0] for k in indices)) == q and
                   (max(indices)-min(indices))*ps[i]*300 >= M, "máxima local")
        for j in range(len(pares)):
            exigir(rango([f[4:] for k, f in enumerate(mat) if k != j]) == 2*h-2,
                   "indispensabilidad")
    restantes = sorted(set(PRIMOS)-set(clases))
    for x in sorted(usados):
        p = next(p for p in restantes if all((x-y) % p for y in usados if x != y))
        restantes.remove(p)
        clases[p] = 1+(x-1) % p
    for p in restantes:
        clases[p] = 1
    minimo = min(sum((x-c) % p == 0 for p, c in clases.items()) for x in usados)
    exigir(set(clases) == set(PRIMOS) and minimo >= 3, "grado estricto")
    exigir(len(usados) == 58 and len(pesos) == 5, "cinco clases")
    return len(usados), minimo, tuple(pesos), tuple(conteos)


def capas(cambio):
    """Cuatro ampliaciones en la tercera parte. Módulo auxiliar reducido P=2."""
    inicio = ALTAS+((3761, 3505), (3803, 829), (3413, 1700), (3323, 2897),
                    (3257, 2320), (3779, 1078))
    camino = ((3541, 2593), (3709, 590), (3359, 688))
    finales = ((3491, 3085), (3407, 3206), (3347, 2068), (3389, 2636))
    clases = dict(inicio+camino+finales)
    exigir(len(clases) == 15 and set(clases) <= set(PRIMOS), "etiquetas de capas")
    sitios = set()
    prolongaciones = set()
    resultados = []
    for l, ultima in enumerate(finales):
        filas = inicio+camino[:l]+(ultima,)
        h = len(filas)
        pares = [(i, j) for j in (2, 3) for i in (0, 1)]
        pares += [(i, j) for j in (4, 5) for i in (2, 3)]
        pares += [(i, j) for j in (6, 7) for i in (4, 5)]+[(6, 7)]
        anterior = 6
        for j in range(8, h-1):
            pares.extend(((7, j), (anterior, j)))
            anterior = j
        pares.extend((i, h-1) for i in (4, 5, anterior))
        xx = [encuentro(filas[i], filas[j]) for i, j in pares]
        exigir(len(pares) == len(set(xx)) == 2*h-2 and min(xx) > 0, "partes")
        exigir(all(x % 4 == 1 for x in xx[4:8]) and
               all(x % 4 == 3 for x in xx[8:]), "congruencia de capas")
        sitios.update(xx)
        tabla = dict(zip(pares, xx))
        ps, cs = zip(*filas)
        for r, v in product((2, 3), (4, 5)):
            w = tabla[r, v]
            a, b = [abs(w-tabla[i, r])//(2*ps[r]) for i in (0, 1)]
            grandes = [p for p in range(51, max(a, b)+1)
                       if (a*b) % p == 0 and all(p % k for k in range(2, isqrt(p)+1))]
            exigir(sum(F(1, p) for p in grandes) <= F(1, 20), "cola grande")
            for u in (6, 7, h-1):
                t = tabla[v, u]
                exigir(gcd((t-w)//(2*ps[v]), a*b) == 1 and
                       all(gcd(w-tabla[i, r], t-w) == 2 for i in (0, 1)), "tres aristas")
                if r == 2:
                    prolongaciones.add((ps[v], ps[u]))
        resultados.append(verificar_base(filas, pares, xx, 2, 1, "")[1])
    resto = sorted(set(PRIMOS)-set(clases))
    for x in sorted(sitios):
        p = next(p for p in resto if all((x-y) % p for y in sitios if x != y))
        resto.remove(p)
        clases[p] = 1+(x-1) % p
    for p in resto:
        clases[p] = 1
    exigir(all(sum((x-c) % p == 0 for p, c in clases.items()) >= 3 for x in sitios),
           "testigo de capas")
    vertices = sorted(set().union(*prolongaciones))
    theta = F(1, 4)
    probabilidad = 0
    for bits in product((0, 1), repeat=len(vertices)):
        retenidas = {v for v, b in zip(vertices, bits) if b}
        if any(set(e) <= retenidas for e in prolongaciones):
            probabilidad += theta**sum(bits)*(1-theta)**bits.count(0)
    n = len(prolongaciones)
    m = max(j for j in range(len(vertices)//2+1)
            if any(len(set().union(*a)) == 2*j for a in combinations(prolongaciones, j)))
    exigir((n, m) == (12, 2), "prolongaciones")
    exigir(probabilidad <= min(1, 2*m*theta, n*theta**(3 if cambio == "muestreo" else 2)),
           "muestreo")
    return len(sitios), tuple(resultados), n, m, str(probabilidad)


def filtros(cambio):
    """Constantes de los dos primeros niveles y la congruencia comprimida."""
    primos = tuple(p for p in range(2, 51) if all(p % t for t in range(2, isqrt(p)+1)))
    densidad = prod(F(p-1, p) for p in primos)
    exigir(densidad > F(13, 100), "densidad")
    exigir(F(13, 100)-F(1, 10)-F(12, 1000)-F(1, 9000) > F(1, 100), "segundo nivel")
    exigir(F(20*2, 96)+F(12, 1000) < F(1, 2), "primer nivel")
    # Con q=2, dos sitios iguales módulo P pueden diferir en paridad al comprimir.
    p = prod(primos)
    q = 2
    iguales = (p % 2 == 0) if cambio == "comprimida" else (p//q % 2 == 0)
    exigir(not iguales, "comprimida")
    return str(densidad)


def tensores(cambio):
    """Cuatro particiones de un espacio de dimensión cuatro sobre F_3."""
    puntos = list(product(range(3), repeat=4))
    n = len(puntos)
    vecinos = []
    for r in range(4):
        vecinos.append([set(j for j, v in enumerate(puntos)
                            if all((x == y) == (k == r)
                                   for k, (x, y) in enumerate(zip(u, v))))
                        for u in puntos])
    exigir(all(len(a) == 8 for bloque in vecinos for a in bloque), "grado")
    gram, limpios = Counter(), Counter()
    lineas = set()
    for i, u in enumerate(puntos):
        for j, v in enumerate(puntos):
            bruto, limpio = [], []
            for r in range(4):
                candidatos = vecinos[r][i] & vecinos[r][j]
                mismo = 0
                if j in vecinos[r][i]:
                    w = tuple((-x-y) % 3 for x, y in zip(u, v))
                    k = puntos.index(w)
                    exigir(k in candidatos, "línea")
                    lineas.add(tuple(sorted((i, j, k))))
                    mismo = 1
                bruto.append(len(candidatos))
                limpio.append(len(candidatos)-mismo)
            if i != j:
                limpios[tuple(limpio)] += 1
            if i != j or cambio != "diagonal":
                gram[tuple(bruto)] += 1
    exigir(len(lineas) == 4*n*4//3, "líneas", len(lineas))
    totales = {(): n*n}
    compartidos = []
    for t in (1, 2, 3, 4):
        recuento = []
        for inds in combinations(range(4), t):
            z = sum(prod(g[r] for r in inds)*cantidad for g, cantidad in gram.items())
            totales[inds] = F(z*n**t, 64**t)
            exigir(all(totales[inds] >= totales[tuple(l for l in inds if l != r)]
                       for r in inds), "diagonal")
            recuento.append(sum(cantidad for g, cantidad in limpios.items()
                               if all(g[r] for r in inds)))
        exigir(len(set(recuento)) == 1, "simetría")
        compartidos.append(recuento[0])
    exigir(compartidos[-2] > 0 and compartidos[-1] == 0, "cuarta restricción")
    return n, len(lineas), tuple(compartidos)


def ampliaciones(cambio):
    """Una ampliación por plantilla. Se ensayan por separado sobre las 85 clases."""
    filas, _, sitios = preparar("")
    elegidas = []
    for q, z, tipo, aux in NUEVAS:
        origen = SEMILLAS+aux
        aristas_viejas = aristas(len(origen), tipo)
        viejos = sitios[q, z]
        for j in range(2, len(filas)):
            if filas[j] in aux:
                continue
            x, y = (encuentro(filas[j], f) for f in SEMILLAS)
            if not x or not y or x in viejos or y in viejos or x == y:
                continue
            if (x-z) % q or (y-z) % q:
                continue
            ps = [p for p, c in origen]+[filas[j][0]]
            cs = [c for p, c in origen]+[filas[j][1]]
            h = len(ps)
            pares = aristas_viejas+((0, h-1), (1, h-1))
            todos = viejos+[x, y]
            di = []
            for v in (0, 1):
                indices = [(w-cs[v])//ps[v] for e, w in zip(pares, todos) if v in e]
                di.append(gcd(*(t-indices[0] for t in indices)))
            if di != [q, q]:
                continue
            a = matriz(origen+(filas[j],), pares, todos, cs, ps)
            exigir(rango(a) == 2*h-2, "ampliada")
            # Las dos condiciones que identifican la misma función en las semillas.
            condiciones = [
                [0, ps[1], 0, -ps[0]]+[0]*(2*h-4),
                [ps[0], cs[1]-cs[0], -ps[0], 0]+[0]*(2*h-4),
            ]
            necesarias = []
            for k in (0, 1, len(a)-2, len(a)-1):
                resto = a[:k]+a[k+1:]
                necesarias.append(rango(resto+condiciones) > rango(resto))
            exigir(necesarias == [True, True]+[cambio == "añadida"]*2, "añadida")
            elegidas.append(ps[-1])
            break
    exigir(len(elegidas) == len(NUEVAS), "cantidad de ampliaciones")
    return tuple(elegidas)


def prefijos(cambio):
    """Podas de filas y sitios en las incidencias del plano de Fano."""
    etiquetas = frozenset(range(7))
    sitios = tuple(frozenset((i+d) % 7 for d in (0, 1, 3)) for i in etiquetas)
    conjunto = tuple(frozenset(i for i in etiquetas if (n >> i) & 1) for n in range(128))

    def podar(filas):
        while filas:
            activos = [s for s in sitios if len(s & filas) >= 2]
            siguen = frozenset(i for i in filas if
                               100*sum(i in s for s in activos) >= 99*3)
            if siguen == filas:
                return siguen
            filas = siguen
        return filas

    nucleos = {u: podar(u) for u in conjunto}
    viables = [u for u in conjunto if u == nucleos[u]]
    for u in conjunto:
        exigir(nucleos[u] == frozenset().union(*(v for v in viables if v <= u)),
               "máximo por inclusión")
    casos, comunes = 0, 0
    for activas in conjunto:
        for orden in (tuple(range(7)), (6, 1, 3, 5, 0, 4, 2)):
            pref = {i: nucleos[activas & frozenset(orden[:k+1])]
                    for k, i in enumerate(orden) if i in activas}
            buenas = frozenset(i for i in activas if i in pref[i])
            fallidas = activas-buenas
            exigir(not nucleos[fallidas], "poda de las fallidas")
            for i, j in combinations([i for i in orden if i in buenas], 2):
                exigir(pref[i] <= pref[j], "anidación")
                for r in pref[i]-{i, j}:
                    s, = [s for s in sitios if i in s and r in s]
                    t, = [s for s in sitios if j in s and r in s]
                    if s != t:
                        comunes += int(r in fallidas)
                        exigir(r in (buenas if cambio == "prefijo" else pref[i]), "prefijo")
            casos += 1
    exigir(comunes > 0, "testigo de prefijos")
    return len(viables), casos, comunes


def cobros(cambio):
    """Cargas ordenadas y extensión del máximo común divisor en una semilla."""
    cuentas = 0
    for b in range(1, 10):
        for d in range(1, 7):
            pesos = tuple(sorted(PRIMOS[:43], reverse=True))
            indices = list(range(b-1, len(pesos), d))
            pagado = sum(pesos[x] for x in indices)
            exigir((1 if cambio == "cobro" else d)*pagado >= sum(pesos[b:]),
                   "cobro", b, d)
            for tope in range(1, len(indices)+1):
                h = min(d*tope, len(pesos)-b)
                cobrada = sum(pesos[x] for x in indices[:tope])
                exigir(d*cobrada >= sum(pesos[b:b+h]), "primeros pesos")
                exigir((len(pesos)-b)*sum(pesos[b:b+h]) >= h*sum(pesos[b:]),
                       "orden de cobro")
                cuentas += 1
    n = 503
    primos = [p for p in range(2, n) if all(p % j for j in range(2, isqrt(p)+1))]
    minimo = n
    for origen in (0, n//2, n-1):
        totales = []
        for i in range(n):
            if i == origen:
                continue
            suma = sum(F(1, p) for p in primos if (i-origen) % p == 0)
            if suma > F(4, 5):
                continue
            opciones = sum(gcd(i-origen, j-origen) == 1 for j in range(n) if j != origen)
            totales.append(opciones)
        minimo = min(minimo, len(totales), min(totales))
    exigir(minimo > n//8, "adición", minimo)
    return cuentas, minimo


def margenes(cambio):
    a, b, delta = F(7, 12), F(43, 72), F(1, 1000)
    sigma, eps = F(4, 25), F(1, 500)
    t = 4 if cambio == "cuatro" else 3
    exponente = b-t*(2*b-1+delta)
    exigir(exponente > 2*t*delta, "cuatro", exponente)
    lista = (exponente-6*delta, b-a-eps-2*delta, a+b-1-sigma-eps,
             3-5*b-3*delta, a-2*(2-3*b+eps), 3*a-b-1)
    exigir(min(lista) > 0, "márgenes", lista)
    for t in (7, 11, 101):
        dim, codim = 7*t-1, 2*t-2
        exigir(3*codim < dim <= 4*codim and dim-codim == 5*t+1, "espacios")
    exigir(sum(F(1, m*m) for m in range(2, 12))+F(1, 11) < F(2, 3), "cola")
    return tuple(map(str, lista))


ENSAYOS = (
    (muestras, ("máxima", "potencia", "local", "arista")),
    (cinco, ("testigo", "grafo", "signo", "disjunción")),
    (ampliaciones, ("añadida",)),
    (estrictas, ("doble",)),
    (filtros, ("comprimida",)),
    (capas, ("muestreo",)),
    (prefijos, ("prefijo",)),
    (inclusion, ("inclusión",)),
    (tensores, ("diagonal",)),
    (cobros, ("cobro",)),
    (margenes, ("cuatro",)),
)


def principal():
    opciones = ArgumentParser()
    opciones.add_argument("--self-test", action="store_true")
    adverso = opciones.parse_args().self_test
    resultados = [prueba("") for prueba, _ in ENSAYOS]
    if not adverso:
        print("CONTROL_OK", *resultados)
        return 0
    cambios = []
    for prueba, lista in ENSAYOS:
        for cambio in lista:
            try:
                prueba(cambio)
            except Desacuerdo as error:
                exigir(error.args[0] == cambio, "causa inesperada", cambio, error)
                cambios.append(cambio)
            else:
                raise RuntimeError(f"No se detectó el cambio {cambio}")
    print("VIOLATION:", ", ".join(cambios))
    return 10


if __name__ == "__main__":
    try:
        raise SystemExit(principal())
    except Desacuerdo as error:
        raise SystemExit(f"Desacuerdo en la prueba {error}") from error
