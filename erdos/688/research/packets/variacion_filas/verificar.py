#!/usr/bin/env python3
"""B-348. Controles exactos en filas, campos de grados y proyecciones."""

import argparse
from collections import Counter
from fractions import Fraction as F
from functools import cmp_to_key
from itertools import combinations, product
from math import factorial, isqrt


class Fallo(ValueError):
    """Una desigualdad o un requisito del control no se cumple."""


def exigir(condicion, *datos):
    if not condicion:
        raise Fallo(" ".join(map(str, datos)))


def primo(q):
    return q > 1 and all(q % j for j in range(2, isqrt(q) + 1))


def grados(m, etiquetas, restos):
    return [sum(i % q == restos[q] for q in etiquetas) for i in range(m)]


def filas():
    n = 9109
    P, A, B = (41, 43, 47), (29, 31), (53, 59, 61)
    Q = P + A + B
    exigir(46 * sum(F(1, factorial(i)) for i in range(7)) > 125,
           "cota racional de 1/e")
    exigir(min(Q) ** 125 > n ** 46 and max(Q)**2 < n, "franjas")
    for C in (P, A, B):
        exigir(C == tuple(q for q in range(min(C), max(C)+1) if primo(q)),
               "franja incompleta", C)
    sa, sb = (sum(F(1, q) for q in C) for C in (A, B))
    casos, pesos = 0, []
    for tipo in range(5):
        z = {q: (0, 1, n//2, (q-3)**2//7, (n + q**2)//(q % 7 + 1))[tipo] % q
             for q in Q}
        dp, da, db = (grados(n+1, C, z)[1:] for C in (P, A, B))
        tabla = Counter(zip(dp, da, db))
        w = sum(t*max(p+a+b-1, 0) for (p, a, b), t in tabla.items())
        error = sum(t*(max(0, a-1)/sa - max(0, b-1)/sb)**2
                    for (_, a, b), t in tabla.items())
        exigir(error <= 2*w/(sa*sb) + (len(A)/sa + len(B)/sb)**2,
               "exceso global", tipo)
        cubiertos = sum(t*p for (p, a, b), t in tabla.items() if a+b)
        total = sum(t*p*abs(a/sa - b/sb) for (p, a, b), t in tabla.items())
        exigir(cubiertos <= w and
               max(0, total - w*(1/sa + 1/sb))**2 <= sum(p*p for p in dp)*error,
               "Cauchy global", tipo)
        visitas = soporte = 0
        for p in P:
            for r in range(1, p+1):
                m = 1 + (n-r)//p
                rz = {q: (z[q]-r)*pow(p, -1, q) % q for q in A+B}
                a, b = (grados(m, C, rz) for C in (A, B))
                exigir(a == da[r-1::p] and b == db[r-1::p], "origen", p, r)
                na, nb = sum(a), sum(b)
                tv2 = F(sum(abs(nb*x-na*y) for x, y in zip(a, b)), na*nb)
                crudo = sum(t*abs(x/sa-y/sb) for (x, y), t in Counter(zip(a, b)).items())
                exigir(abs(m*tv2-crudo) <= abs(m-na/sa)+abs(m-nb/sb),
                       "normalizaciones", p, r)
                if r % p == z[p]:
                    visitas += crudo
                    soporte += sum(x+y > 0 for x, y in zip(a, b))
                casos += 1
        exigir((visitas, soporte) == (total, cubiertos), "suma de filas", tipo)
        pesos.append(w)
    exigir(len(set(pesos)) >= 2, "pérdida constante en todos los ensayos")
    return casos, pesos


# Un par (a,b) representa a + b*raíz(3). Los numeradores de las
# transformadas complejas usan dos pares, ambos escalados por 2M.
M = 12
DOS_COS = ((2, 0), (0, 1), (1, 0), (0, 0), (-1, 0), (0, -1),
           (-2, 0), (0, -1), (-1, 0), (0, 0), (1, 0), (0, 1))


def sumar(pares):
    a = b = 0
    for x, y in pares:
        a += x
        b += y
    return a, b


def escalar(c, par):
    return c*par[0], c*par[1]


def resta(par, otro):
    return par[0]-otro[0], par[1]-otro[1]


def cuadrado(par):
    a, b = par
    return a*a + 3*b*b, 2*a*b


def signo(par):
    a, b = par
    if a*b >= 0:
        return (a+b > 0) - (a+b < 0)
    return (1 if a > 0 else -1)*(1 if a*a > 3*b*b else -1)


def comparar(par, otro):
    return signo(resta(par, otro))


def techo(par, cota):
    if signo(par) <= 0:
        return 0, 0
    return (cota, 0) if comparar(par, (cota, 0)) > 0 else par


def nucleo(S):
    K = [sumar(DOS_COS[(a-b)*i % M] for a in S for b in S) for i in range(M)]
    exigir(all(signo(k) >= 0 for k in K), "núcleo negativo", S)
    exigir(sumar(K) == (2*len(S)*M, 0) and K[0] == (2*len(S)**2, 0),
           "normalización del núcleo", S)
    return K


def fejer(a, b, T, K):
    # F = f / denominador en (5).
    denominador = sumar(K)[0]
    f = [techo(sumar(escalar(min(x, T), K[i-l]) for l, x in enumerate(a)),
               denominador) for i in range(M)]
    na, nb, u = sum(a), sum(b), sum(x > 0 for x in a)
    tv2 = sum(abs(nb*x-na*y) for x, y in zip(a, b))
    exigir(all(fi == (denominador, 0) for fi, x in zip(f, a) if x >= T),
           "diagonal de (5)")
    exigir(comparar(sumar(f), (T*u*denominador, 0)) <= 0, "uniforme en (6)")
    fa = sumar(escalar(x, fi) for x, fi in zip(a, f))
    fb = sumar(escalar(y, fi) for y, fi in zip(b, f))
    exigir(comparar(fa, ((na-T*u)*denominador, 0)) >= 0, "largas en (6)")
    exigir(comparar(escalar(2*na, fb),
                     ((2*nb*(na-T*u)-tv2)*denominador, 0)) >= 0,
           "cortas en (6)")


def mascaras(mala, bloques=4):
    # T=3, bloques con cifras base 3. La modificación conserva
    # cada marginal, pero hace totalmente dependientes los cuatro bloques.
    if mala:
        return [(b, 3+b, 6+b, 9+b) for b in range(3)]
    d = 0
    while 3**d < bloques:
        d += 1
    return [tuple(3*j + (b+sum(x*(j//3**i % 3) for i, x in enumerate(u))) % 3
                  for j in range(bloques))
            for b, *u in product(range(3), repeat=d+1)]


def modo(g, h, i, parte):
    def fase(l):
        j, resto = divmod(M*h*(i-l), len(g))
        exigir(resto == 0, "fase fuera de las raíces de orden doce")
        return j if parte == 0 else 3-j
    return sumar(escalar(x, DOS_COS[fase(l) % M]) for l, x in enumerate(g) if x)


def recortes(a, b, lista):
    T, n, m = 3, len(lista), len(a)
    na, nb = sum(a), sum(b)
    D = [nb*x-na*y for x, y in zip(a, b)]
    g = [min(T, x+y) if d > 0 else 0 for x, y, d in zip(a, b, D)]
    soporte = sum(x+y > 0 for x, y in zip(a, b))
    cuadrados = sum(x*x for x in g)
    salida = []
    for i, x in enumerate(g):
        if m > M and D[i] == 0:
            salida.append((0, 0))
            continue
        re, im = ([modo(g, h, i, parte) for h in range(m)] for parte in (0, 1))
        us = [sumar(re[h] for h in S) for S in lista]
        vs = [sumar(im[h] for h in S) for S in lista]
        err = [resta(escalar(T, y), (2*m*x, 0)) for y in us]
        exigir(sumar(err) == sumar(vs) == (0, 0), "esperanza de (7a)", i)
        v = sumar([cuadrado(y) for y in err] + [cuadrado(escalar(T, y)) for y in vs])
        cota = 4*m*T*n*cuadrados
        exigir(comparar(v, (cota, 0)) <= 0,
               "varianza de (7a), índice", i, "numerador", v, "cota", cota)
        salida.append(sumar(techo(resta(escalar(2, y), (m, 0)), 2*m) for y in us))
    # Multiplicar (7b) por 2m*n*na*nb.
    ventaja = sumar(escalar(d, fi) for d, fi in zip(D, salida))
    perdida = resta((2*m*n*sum(max(d, 0) for d in D), 0), ventaja)
    limite = 2*n*nb*T*soporte*(8*na+m)
    exigir(0 <= signo(perdida) and comparar(perdida, (limite, 0)) <= 0,
           "pérdida en (7b)")
    return F(limite, 2*m*n*na*nb)


def concentracion():
    # Clases completas, de un solo término en los índices. Se prueban
    # (7a) en los sitios de visita y (7b) con cota estrictamente menor que uno.
    m = 216
    A = tuple(q for q in range(109, 168) if primo(q))
    B = tuple(q for q in range(173, 212) if primo(q))
    a = grados(m, A, {q: 108 for q in A})
    b = grados(m, B, {q: 126 for q in B})
    exigir(sum(a) == a[108] and sum(b) == b[126], "soportes de un sitio")
    cota = recortes(a, b, mascaras(False, m//3))
    exigir(cota < 1, "cota vacía en (7b)")
    return cota


def campos():
    # Una función no lineal, su extensión multilineal y los cuatro
    # primeros ejes de Walsh periódicos. Se visitan TODOS los resultados.
    Q = (5, 7, 11)
    tabla = {}
    perfiles = []
    excesos = Counter()
    total_ext = 0
    colisiones = 0
    signos = [[(-1)**((j & i).bit_count()) for i in range(M)] for j in range(4)]
    for z in product(*(range(q) for q in Q)):
        rz = dict(zip(Q, z))
        a, b = grados(M, (5, 7), rz), grados(M, (11,), rz)
        perfiles.append((a, b))
        H = [int(x > 0 and not y) for x, y in zip(a, b)]
        for x, y, h in zip(a, b, H):
            ext = x*(1-y)
            cota = (1+4*x*(x-1))*(1+4*y*(y-1))
            exigir(ext**2 <= cota and (x >= 2 or ext == h), "extensión", z)
            colisiones += x >= 2
            total_ext += cota
        # F en unidades de 1/(7*M), E H = 2/7.
        tabla[z] = max(abs(sum((7*h-2)*s for h, s in zip(H, v))) for v in signos)
        # Tramo conocido con solo la primera etiqueta. Comprobar la
        # contribución exacta del indicador y acumular el residuo.
        g = [5*(i % 5 == z[0])-1 for i in range(M)]
        exigir(sum(x for x in g if x > 0)*2 == sum(map(abs, g)) + sum(g),
               "indicador óptimo", z)
        excesos[z[0]] += sum(7*(i % 7 == z[1])-11*b[i]
                              for i, x in enumerate(g) if x > 0)
    exigir(all(v == 0 for v in excesos.values()), "media de la parte no leída")
    exigir(colisiones == M*len(tabla)//35 and
           total_ext == M*len(tabla) + 8*colisiones, "factor de colisión")
    cota = F(16, 5)*(3 + sum(F(1, q) for q in Q))
    mayor = 0
    for z, valor in tabla.items():
        variacion = sum(F(sum(max(valor-tabla[z[:j]+(r,)+z[j+1:]], 0)**2
                              for r in range(q)), q*(7*M)**2) for j, q in enumerate(Q))
        exigir(variacion <= cota, "reemplazos unilaterales (23)", z)
        mayor = max(mayor, variacion)
    exigir(mayor > 0, "ensayo sin cambios de valor")
    return perfiles, mayor


def coherencia():
    m, Q = 250, (17, 19, 23, 29, 31)
    Y = min(Q)
    exigir(Y*Y > m and all(primo(q) and q <= m for q in Q), "hipótesis del Gram")
    vectores = [[int(i % 17 == 0) for i in range(m)],
                [int(i % 17 == 0) + int(i % 19 == 3) for i in range(m)],
                [(-1)**(i//17) if i % 17 == 0 else 0 for i in range(m)],
                [1 if i % 3 < 2 else -1 for i in range(m)]]
    salida = []
    for w in vectores:
        norma = sum(x*x for x in w)
        normalizador = m*norma
        marcas = []
        v = var = cuarto = grandes = 0
        for q in Q:
            sumas = [sum(w[z::q]) for z in range(q)]
            cortos = []
            for x in sumas:
                xi = x-F(sum(w), q)
                v += xi**2/(q*normalizador)
                if x*x > 4*norma:
                    marcas.append(x)
                    grandes += xi**2/(q*normalizador)
                    cortos.append(F(0))
                else:
                    cortos.append(xi)
            media = sum(cortos)/q
            varq = sum((x-media)**2 for x in cortos)/(q*normalizador)
            cuarto += sum((x-media)**4 for x in cortos)/(q*normalizador**2) + 6*var*varq
            var += varq
        l = len(marcas)
        exigir(3*l*Y <= 2*m and
               Y*sum(x*x for x in marcas) <= (2*m+l*Y)*norma, "Gram (18)", l)
        exigir(grandes <= F(8, Y**2), "suma marcada (19)", l)
        exigir(var <= v and cuarto <= 36*v/m + 3*v*v, "cuarto momento (20)", l)
        salida.append(l)
    exigir(max(salida) >= 2 and min(salida) == 0, "diversidad de marcas")
    return salida


def producto(x, y):
    return sum(a*b for a, b in zip(x, y))


def hankel(g):
    # (25) y las dos aplicaciones de Cauchy en (26). Usamos
    # rectángulos de todos los tamaños y geométricas reales.
    espectro = [sumar(cuadrado(modo(g, h, 0, parte)) for parte in range(2))
                for h in range(M)]
    espectro.sort(key=cmp_to_key(comparar), reverse=True)
    exigir(sumar(espectro) == (4*M*producto(g, g), 0), "Parseval")
    for m in range(1, M//2+1):
        filas = M-m+1
        columnas = [g[j:j+filas] for j in range(m)]
        for rho, sigma in ((1, None), (1, -1), (2, 3)):
            # Los dos últimos casos usan una proyección sobre el plano
            # generado, incluso si m=1.
            u = [rho**i for i in range(filas)]
            v = [sigma**i if sigma is not None else 0 for i in range(filas)]
            a, b, c = producto(u, u), producto(u, v), producto(v, v) or 1
            det = a*c-b*b
            k = 1 if sigma is None else 2
            exigir(det > 0, "Gram de columnas")
            num = 0
            for col in columnas:
                x, y = producto(u, col), producto(v, col)
                num += c*x*x-2*b*x*y+a*y*y
            exigir(comparar((4*num, 0), escalar(det, sumar(espectro[:k]))) <= 0,
                   "proyección de Hankel (25)", m, rho, sigma)
            h = [rho**i + (sigma**i if sigma is not None else 0) for i in range(M)]
            r = [min(i+1, M-i, m) for i in range(M)]
            interior = sum(t*x*y for t, x, y in zip(r, g, h))
            bordes = sum(x*x for t, x in zip(r, g) if t < m)
            resto = m*producto(g, h)-interior
            exigir(det*interior**2 <= num*m*producto(h, h) and
                   resto**2 <= m*m*bordes*producto(h, h), "Cauchy (26)", m, rho, sigma)


def residuos():
    # Sin término asintótico. Se verifica el coste exacto con Z_a.
    for d, y in product(range(42), repeat=2):
        perdida = max(d+y-1, 0)
        h = d if y else 0
        exigir(h <= perdida, "soporte", d, y)
        for a in (F(1, 3), F(2, 3), F(1), F(2)):
            z = a*a*d*(d-1)+y*(y-1)-2*a*d*y
            c = max(1, 1/(2*a*a))
            exigir(perdida <= c*((1+a)**2*h+z), "cota de (7c)", d, y, a)
            if d*y:
                exigir((1+a)**2*h+z-perdida == (a*d-y+1)**2,
                       "residuo de (7c)", d, y, a)
        z1 = d*(d-1)+y*(y-1)-2*d*y
        u = y-d if d*y else d+y
        resto = (u-1)*(u-2) if d+y else 0
        exigir(6*h+z1-2*perdida == resto >= 0, "residuo de (7d)", d, y)
        exigir(not d+y or abs(d*d-2*y*y) >= 1, "irracionalidad de (7f)", d, y)


def modelo(P, R):
    z = {q: F(1, q) for q in P+R}
    s, b = (sum(z[q] for q in C) for C in (P, R))
    lam = min(F(1), s/b)
    m = {}
    for i, j in combinations(P, 2):
        m[i, j] = z[i]*z[j]
    for j, k in combinations(R, 2):
        m[j, k] = (1-lam)*z[j]*z[k]
        for i in P:
            m[i, j, k] = lam*z[j]*z[k]*z[i]/s
    for i, j in product(P, R):
        m[i, j] = z[i]*z[j]*(1-lam*(b-z[j])/s)
    for i in z:
        m[i,] = z[i] - sum(x for S, x in m.items() if i in S)
    m[()] = 1 - sum(m.values())
    exigir(min(m.values()) >= 0 and sum(m.values()) == 1, "masa del modelo")
    for i in z:
        exigir(sum(x for S, x in m.items() if i in S) == z[i], "marginal", i)
    for i, j in combinations(z, 2):
        exigir(sum(x for S, x in m.items() if i in S and j in S) == z[i]*z[j],
               "pareja", i, j)
    h = sum(x for S, x in m.items() if set(S) & set(P) and set(S) & set(R))
    w = sum(x*max(len(S)-1, 0) for S, x in m.items())
    z1 = (s-b)**2 - sum(x*x for x in z.values())
    mixtas = sum(m[i, j] for i, j in product(P, R))
    exigir(3*h+z1/2-w == mixtas, "coste del modelo de parejas")


def detector():
    # T=3, S subgrupo de los múltiplos de tres, m=M/3. El núcleo
    # de (5) vale m en los múltiplos de m y cero en los demás sitios.
    n, P, R = 2338, (29, 31), (37, 41, 43, 47)
    exigir(min(P)**125 > n**46 and max(R)**2 < n and all(primo(q) for q in P+R),
           "etiquetas de (7i)")
    opciones = [[r for r in range(1, p+1) if (1+(n-r)//p) % 3 == 0] for p in P]
    resultados = []
    for origenes in product(*opciones):
        d = [0]*(n+1)
        H = [0]*(n+1)
        filas_p = [range(r, n+1, p) for p, r in zip(P, origenes)]
        for fila in filas_p:
            for x in fila:
                d[x] += 1
        for fila in filas_p:
            m = len(fila)//3
            activos = {i % m for i, x in enumerate(fila) if d[x] >= 2}
            for i, x in enumerate(fila):
                H[x] += i % m in activos
        unicos = [x for x in range(1, n+1) if d[x]-H[x]]
        exigir(all(d[x] == 1 and not H[x] for x in unicos), "precios de (7i)")
        phi = sum(H)
        y = [0]*(n+1)
        for q in R:
            cuenta = Counter(x % q for x in unicos)
            z = min(range(q), key=lambda r: cuenta[r])
            phi += cuenta[z]
            for x in range(z or q, n+1, q):
                y[x] += 1
        tabla = Counter(zip(d[1:], H[1:], y[1:]))
        w = sum(c*max(u+v-1, 0) for (u, _, v), c in tabla.items())
        z1 = sum(c*((u-v)**2-u-v) for (u, _, v), c in tabla.items())
        h0 = sum(c*u for (u, _, v), c in tabla.items() if v)
        exigir(phi == sum(c*(f+(u-f)*v) for (u, f, v), c in tabla.items()),
               "mínimos separados de (7i)", origenes)
        exigir(h0 <= phi <= 6*w and 2*w <= 6*h0+z1, "detector de (7h)", origenes)
        resultados.append(phi)
    exigir(len(resultados) == 324 and min(resultados) < max(resultados),
           "diversidad del detector")
    return len(resultados), min(resultados), max(resultados)


def ternas():
    # G_p se representa en unidades de 1/n. El coeficiente común
    # de los numeradores de (31) y (35) es q²/n⁶ para cada q.
    n, P, R = 541, (11, 13, 17), (19, 23)
    exigir(min(P)**125 > n**46 and max(R)**2 < n, "franjas de ternas")
    resultados = []
    for z in ({11: 0, 13: 0, 17: 0}, {11: 2, 13: 5, 17: 15}):
        d = grados(n+1, P, z)
        L = [[int(d[x] == 1 and x % p == z[p]) for x in range(n+1)] for p in P]
        g = [[sum(f[1:])-n*y for y in f] for f in L]
        exigir(all(sum(f[1:]) == 0 for f in g), "centrado de ternas")
        total = 0
        for q in R:
            for r in range(q):
                X = range(r or q, n+1, q)
                a, b, c = [[f[x] for x in X] for f in g]
                u, v, w = sum(a), sum(b), sum(c)
                bruto = (u+v+w)**3
                sin_repetir = bruto-3*(u*u+v*v+w*w)*(u+v+w)+2*(u**3+v**3+w**3)
                exigir(sin_repetir == 6*u*v*w, "repetición de etiqueta")
                diagonal = producto(a, b)*w + producto(a, c)*v + producto(b, c)*u
                triple = sum(x*y*z0 for x, y, z0 in zip(a, b, c))
                depurado = sin_repetir-6*(diagonal-2*triple)
                directo = sum(x*y*t for i, x in enumerate(a)
                              for j, y in enumerate(b) if i != j
                              for k, t in enumerate(c) if k != j and k != i)
                exigir(depurado == 6*directo, "ternas distintas (31)", q, r)
                total += q*q*depurado
        resultados.append(total)
    exigir(len(set(resultados)) == 2, "dependencia de orígenes en (31)")
    return resultados


def ejecutar(mala):
    lista = mascaras(mala)
    exigir(all(Counter(s[j] for s in lista) == Counter(
        {3*j+r: len(lista)//3 for r in range(3)}) for j in range(4)), "marginales")
    # Puerta negativa. Hay solo un sitio en el que A supera a B.
    recortes(grados(M, (5,), {5: 4}), grados(M, (7,), {7: 4}), lista)
    residuos()
    modelo((29, 31), (37, 41, 43))
    modelo((29, 31, 37), (41, 43))
    medidos = detector()
    cubos = ternas()
    casos, pesos = filas()
    perfiles, mayor = campos()
    marcas = coherencia()
    pesos_fejer = [(t, nucleo([(h*i) % M for i in range((M+t-1)//t)]))
                   for h in (1, 5) for t in (3, 5)]
    fejer(grados(M, (5, 7, 11), {5: 0, 7: 0, 11: 0}), grados(M, (13,), {13: 3}),
          *pesos_fejer[0])
    cota = concentracion()
    for j, (a, b) in enumerate(perfiles):
        recortes(a, b, lista)
        for t, K in pesos_fejer:
            fejer(a, b, t, K)
        if j % 4 == 0:
            hankel([7*x-11*y for x, y in zip(a, b)])
    print("CONTROL_OK B-348")
    print("filas", casos, "pérdidas", pesos)
    print("detector, casos y extremos de n·Φ", medidos)
    print("numeradores de (31)", cubos)
    print("perfiles", len(perfiles), "máscaras", len(lista), "núcleos", len(pesos_fejer))
    print("cota de pérdida para M=216", cota)
    print("máximo de reemplazos", mayor, "marcas", marcas,
          "señales de Hankel", len(perfiles[::4]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true",
                        help="correlacionar todas las posiciones de los bloques")
    args = parser.parse_args()
    try:
        ejecutar(args.self_test)
    except Fallo as error:
        print("VIOLATION:", error)
        return 10
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
