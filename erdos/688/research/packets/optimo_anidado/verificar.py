#!/usr/bin/env python3
"""B-370. Comprobaciones enteras de las extensiones y los cocientes anidados."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, prod


class Fallo(ValueError):
    """Violación de una identidad o de un margen."""


def exigir(valor, nombre):
    if not valor:
        raise Fallo(nombre)


@lru_cache(None)
def primos(n):
    tabla = bytearray(b"\1") * (n + 1)
    for p in range(2, isqrt(n) + 1):
        if tabla[p]:
            tabla[p*p::p] = b"\0" * ((n-p*p)//p + 1)
    return tuple(p for p in range(2, n + 1) if tabla[p])


def pi(P):
    return prod((Q(p-1, p) for p in P), start=Q(1))


def evitar(A, P, z):
    return tuple(x for x in A if all((x-r) % p for p, r in zip(P, z)))


def mejor(A, P):
    return max(len(evitar(A, P, z)) for z in product(*(range(p) for p in P)))


@lru_cache(None)
def maximo(M, b):
    mascaras = {0}
    for p in primos(M):
        if p > b:
            filas = {sum(1 << x for x in range(1, M+1) if x % p == r) for r in range(p)}
            mascaras = {x | y for x in mascaras for y in filas}
    return M - min(x.bit_count() for x in mascaras)


def bloques(error=None):
    """Jensen de (3) exponenciado por el cardinal. Ganancia nodo a nodo."""
    ensayos = cambios = parejas = 0
    for M, b, y in ((9, 1, 5), (11, 1, 7), (15, 2, 7), (17, 3, 11)):
        P = tuple(p for p in primos(y) if p > b)
        H = tuple(p for p in primos(M) if p > y)
        bases = (tuple(range(1, M + 1)),)
        for z in (0, 3, -91, 187):
            A = evitar(bases[0], H, [z]*len(H))
            N = len(A)
            techo = Q(maximo(M, b), N)/pi(P)
            exigir(techo >= 1, "media")
            for particion in ((P,), ((P[0],), P[1:]), tuple((p,) for p in P)):
                valor = Q(1)
                for D in particion:
                    s, q = mejor(A, D), pi(D)
                    exigir(s >= q*N, "media de bloque")
                    valor *= (Q(s, N)/q)**s * (Q(N-s, N)/(1-q))**(N-s)
                exigir(valor <= (1 if error == "entropía" else techo**N), "entropía")
                ensayos += 1
            for orden in (P, P[::-1]):
                R, inc, U = Q(1), Q(0), A
                for p in orden:
                    n = [sum(x % p == i for x in U) for i in range(p)]
                    m = min(n)
                    media = sum(Q(v-min(v, w), len(U)) for v in n for w in n)/(p*p)
                    var = sum(Q(abs(v-w), len(U)) for v in n for w in n)/(2*p*p)
                    exigir(media == var, "ofertas")
                    parejas += p*p
                    inc += R*(Q(1, p)-Q(m, len(U)))/pi((p,))
                    U = tuple(x for x in U if x % p != n.index(m))
                    R *= (1-Q(m, len(U)+m))/(1 if error == "ganancia" else pi((p,)))
                    exigir(1 + inc == R and R <= techo, "ganancia")
                    cambios += m > 0
    exigir(cambios > 0, "extensión")
    return ensayos, cambios, parejas


def prefijos(error=None):
    """Comparación de (5) con la cuenta de todas las clases de reposición."""
    visitas = repuestos = hojas = 0
    for M, b, y in ((13, 2, 7), (17, 3, 11), (19, 3, 11)):
        P = tuple(p for p in primos(y) if p > b)
        altos = tuple(p for p in primos(M) if p > y)
        for z in (0, 1, 123, 4567):
            A = evitar(tuple(range(1, M + 1)), altos, [z]*len(altos))

            def visitar(U, T, F, C, S, clase, paso, real, ideal):
                nonlocal visitas, repuestos, hojas
                d = prod(T)
                exigir(paso == d and all((x-clase) % d == 0 for x in U), "paso")
                exigir(real == Q(len(U), len(A))/pi(C) and ideal == pi(F)/d, "prefijo")
                if d <= M and U:
                    inicio = 1 + (clase-1) % d
                    H = 1 + (M-inicio)//d
                    J = tuple(1+(x-inicio)//d for x in U)
                    R = S if error == "reponer" else S+T
                    cuentas = []
                    for r in product(*(range(p) for p in R)):
                        V = evitar(J, R, r)
                        cuentas.append(len(V))
                        if error is None:
                            for q in primos(H):
                                if q > b:
                                    exigir(len({v % q for v in V}) < q, "clases inducidas")
                    exigir(Q(sum(cuentas), len(cuentas)) == len(U)*pi(S+T), "reponer")
                    exigir(max(cuentas) <= maximo(H, b), "techo local")
                    cota = Q(d*maximo(H, b), len(A))/pi(P)
                    exigir(real <= cota*ideal, "techo del prefijo")
                    visitas += 1
                    repuestos += len(cuentas)
                if not S or not U:
                    hojas += 1
                    return real
                p = S[-1 if T else 0]
                resto = tuple(q for q in S if q != p)
                r = min(range(p), key=lambda i: sum(x % p == i for x in U))
                if len(S) == 1 or len(T) > 0:
                    V = tuple(x for x in U if x % p != r)
                    return visitar(V, T, F, C+(p,), resto, clase, paso,
                                   real*Q(len(V), len(U))/pi((p,)), ideal)
                r = U[0] % p
                V = tuple(x for x in U if x % p != r)
                W = tuple(x for x in U if x % p == r)
                a = clase + d*((r-clase)*pow(d, -1, p) % p)
                t = visitar(V, T, F+(p,), C, resto, clase, paso,
                            real*Q(len(V), len(U)), ideal*pi((p,)))
                return t + visitar(W, T+(p,), F, C, resto, a, paso*p,
                                   real*Q(len(W), len(U)), ideal/p)

            exigir(visitar(A, (), (), (), P, 0, 1, Q(1), Q(1)) >= 1, "deriva")
    return visitas, repuestos, hojas


def menus(error=None):
    """El signo y los factores de (10), incluyendo un menú adaptativo."""
    P = (3, 5, 7)
    n = neg = 0

    def datos(S, t):
        p = S[0] if t % 2 else S[-1]
        k = min(p, 1+(t % 3))
        return p, tuple((t+i) % p for i in range(k)), tuple(q for q in S if p != q)

    def leer(x, S, t):
        if not S:
            return t
        p, B, R = datos(S, t)
        i = 1+B.index(x % p) if x % p in B else 0
        return leer(x, R, t*4+i)

    def virtual(x, S, t, prob, peso):
        nonlocal n, neg
        if not S:
            n += 1
            neg += peso < 0
            return Counter({t: prob*peso}), prob*peso**2
        p, B, R = datos(S, t)
        d = len(B)
        sucesos, segundo = Counter(), Q(0)
        for i, v in enumerate(B, 1):
            if x % p == v:
                signo = 1 if error == "signo" else -1
                ramas = [(i, Q(d, 2*d-1), 2*d-1), (0, Q(d-1, 2*d-1), signo*(2*d-1))]
            else:
                ramas = [(0, Q(1), 1)]
            for j, r, w in ramas:
                if r:
                    a, b = virtual(x, R, 4*t+j, prob*r/d, peso*w)
                    sucesos.update(a)
                    segundo += b
        return sucesos, segundo

    m2 = Q(0)
    for x in range(prod(P)):
        ley, momento = virtual(x, P, 0, Q(1), 1)
        exigir(ley == Counter({leer(x, P, 0): 1}), "signo")
        m2 += momento
    exigir(m2/prod(P) <= prod(1+Q(24, p) for p in P), "segundo momento de los menús")
    exigir(neg > 0, "ramas con signo")
    return n, neg, str(m2/prod(P))


def rescate(error=None):
    """Dos fases de consultas y últimos primos para una trayectoria rara."""
    M, P = 1210, (11, 13, 17)
    arriba = tuple(p for p in primos(73) if p > 17)
    abajo = (5, 7)
    A = [x for x in range(1, M+1) if all((x+97) % p for p in primos(M) if p > 73)]
    resueltos = historial = 0
    for z in (0, 11, 155, 889):
        for aciertos in product((False, True), repeat=len(P)):
            d = prod(p for p, c in zip(P, aciertos) if c)
            if d < 143:
                continue
            candidatos = [x for x in range(1, M+1) if (x-z) % d == 0]
            exigir(len(candidatos) < min(arriba) and len(candidatos) <= len(arriba), "reserva")
            for x in A:
                if tuple((x-z) % p == 0 for p in P) != aciertos:
                    continue
                aciertos2 = [y for y, q in zip(candidatos, arriba) if (x-y) % q == 0]
                exigir(aciertos2 == [x], "identificación")
                clases = tuple(x + (error != "rescate") for _ in abajo)
                exigir(evitar((x,), abajo, clases) == (x,), "rescate")
                resueltos += 1
            historial += 1
    exigir(resueltos > 0, "hay sitios identificados")
    return len(A), historial, resueltos, str(1/pi(abajo))


@lru_cache(None)
def divisores(n):
    return tuple(i for i in range(1, n+1) if n % i == 0)


@lru_cache(None)
def unidades(n):
    return tuple(r for r in range(n) if gcd(n, r) == 1)


@lru_cache(None)
def mu(n):
    P = [p for p in primos(n) if n % p == 0]
    return (-1)**len(P) if prod(P) == n else 0


def digitos(error=None):
    """Levantamientos con un dígito fijado para otro divisor del mismo centro."""
    n = casos = familias = 0
    Y, K = 7, 3
    B = prod(primos(K))
    altos = [p for p in primos(Y) if p > K]
    P = prod(altos)
    for M, D in ((123, 10), (154, 15), (201, 28)):
        A = [x for x in range(1, M+1) if all((x+120) % p for p in primos(M) if p > Y)]
        for d in divisores(D):
            for z0 in range(d*B):
                previo = [(x+z0)//d for x in A if (x+z0) % d == 0 and gcd((x+z0)//d, B) == 1]
                ley = []
                for i in range(P):
                    z = z0+d*B*i
                    R = [x for x in range(1, M+1) if (x+z) % d == 0
                         and gcd((x+z)//d, B*P) == 1 and x in A]
                    t = sum(gcd(v+B*i, P) == 1 for v in previo)
                    exigir(t == len(R), "cociente")
                    ley.append(t)
                prob = pi(altos)
                exigir(sum(ley) == len(previo)*P*prob, "media del dígito")
                var = sum((v/prob-len(previo))**2 for v in ley)/P
                N = Q(M, d)+1
                cota = N/prob+N*N*(prod(1+Q(1, p*(p-1)) for p in altos)-1)
                exigir(0 <= var <= cota, "varianza")
                n += P
                if gcd(D//d, P) > 1:
                    casos += 1
                    if error == "dígito":
                        exigir(sum(ley[(D//d)*i % P] for i in range(P)) == sum(ley), "dígito")
                    for i in range(P):
                        j = i*(D//d) % P
                        t = next(t for t in range(P) if all(
                            (t-j) % p == 0 if D % p else (t-i) % p == 0 for p in altos))
                        exigir(abs(ley[t]-ley[i]) <= 2*sum(
                            1+Q(M, d*p) for p in altos if D % p == 0), "sustitución")
                        familias += 1
    exigir(casos > 0, "divisores no coprimos")
    return n, casos, familias


def frecuencias(error=None):
    """Proyecciones exactas, cubiertas de frecuencias y máximos por cadenas."""
    n = cambios = cotas = 0
    for M, D, B, cadenas in (
            (355, 60, 6, ((1, 2, 4), (1, 3), (1, 5))),
            (231, 72, 6, ((1, 2, 6, 12, 24, 72),)),
            (343, 30, 30, ((1, 2, 6, 30),)),
            (239, 35, 6, ((1, 5, 35),))):
        A = [x for x in range(1, M+1) if (x*x+x//8+3*x) % 17 < 12]
        n0 = len(A)
        lista = tuple(prod(w) for w in product(*cadenas))
        modulos = divisores(D*B)
        f = {m: [-n0]*m for m in modulos}
        for m in modulos:
            for x in A:
                f[m][-x % m] += m
        E = {}
        for q in modulos:
            V = sum(v*v for v in f[q])//q
            E[q] = V - sum(E[r] for r in divisores(q) if r != q)
            exigir(E[q] >= 0, "energía")
            partes = {q//gcd(q, d) for d in lista if B % (q//gcd(q, d)) == 0}
            peso = sum(Q(1, isqrt(k)) for k in partes)
            exigir(peso <= 5**len(cadenas), "cambio de denominador")
            cambios += len(partes)
        g = {}
        for d in lista:
            datos = []
            energia = Counter()
            for z in range(d*B):
                valor = sum(f[d*B][(z-d*t) % (d*B)] for t in unidades(B))
                directo = sum((x+z) % d == 0 and gcd((x+z)//d, B) == 1 for x in A)
                exigir(valor == d*B*directo - n0*len(unidades(B)), "primer recorte")
                rhs = 0
                for k in divisores(B):
                    r = sum(mu(k//l)*f[d*l][z % (d*l)] for l in divisores(k))
                    energia[k] += r*r
                    signo = 1 if error == "proyección" else mu(k)
                    rhs += signo*(len(unidades(B))//len(unidades(k)))*r
                exigir(valor == rhs, "proyección")
                datos.append(valor)
                n += 1
            g[d] = datos
            for k, e in energia.items():
                esperado = sum(E[q] for q in modulos if q//gcd(q, d) == k)
                exigir(e == d*B*esperado, "soporte")
        maximos = sum(max(abs(g[d][z % (d*B)]) for d in lista)**2 for z in range(D*B))
        c = 14**len(cadenas)*prod(1+Q(4*(isqrt(p)+1), (p-1)**2)
                                 for p in primos(B) if B % p == 0)
        exigir(maximos <= c*len(unidades(B))**2*sum(x*x for x in f[D*B]), "maximal")
        cotas += 1
    return n, cambios, cotas


def cadenas(error=None):
    """Selección simultánea de representantes en (21) y prueba de (22)."""
    ensayos = violaciones = nodos = 0
    for M, B, cadena in ((427, 6, (1, 2, 4, 8, 40)),
                          (125, 6, (2, 10, 70)),
                          (637, 30, (1, 2, 14, 28)),
                          (101, 6, (1, 3, 15))):
        D = cadena[-1]
        A = [x for x in range(1, M+1) if (x**3+x//2) % 19 > 4 and x % 8 != 0]
        R = gcd(B, D//cadena[0])
        b = B//R
        omega = Q(len(unidades(R)), R)

        @lru_cache(None)
        def g(d, t):
            h = [0]*(d*t)
            for x in A:
                h[-x % (d*t)] += d*t
            return [Q(sum(h[(z-d*v) % (d*t)] for v in unidades(t)), len(unidades(t)))
                    for z in range(d*t)]

        for d, e in zip(cadena, cadena[1:]):
            for t in {b, B}:
                for z, anterior in enumerate(g(d, t)):
                    posterior = sum(g(e, t)[z::d*t])/(e//d)
                    if gcd(e//d, t) == 1 or error == "salto":
                        exigir(anterior == posterior, "salto")
                        ensayos += 1
                    elif anterior != posterior:
                        violaciones += 1
        z, paso = 0, 1
        for d in cadena:
            z = max(range(z, d*b, paso), key=lambda r: g(d, b)[r])
            paso = d*b
            exigir(g(d, b)[z] >= len(A), "selección")
        for t in range(z, D*B, D*b):
            for d in cadena:
                cap = d*B*max(Counter(x % (d*B) for x in A).values())
                exigir(g(d, b)[t % (d*b)] <= omega*g(d, B)[t % (d*B)]+(1-omega)*cap,
                       "pérdida de la otra mitad")
                nodos += 1
    exigir(violaciones > 0, "saltos compartidos")
    return ensayos, violaciones, nodos


def codigo(error=None):
    """Un primo por bit, clases altas verdaderas y todos los síndromes."""
    k = 3
    P = (3, 5, 7, 11, 13, 17)
    D = prod(P)

    def sindrome(v):
        s = 0
        for i, bit in enumerate(v, 1):
            if bit:
                s ^= i
        return s

    def bits(x):
        return tuple(x % p % 2 for p in P)

    def borrar(v):
        return not sindrome(v[:k]) and not sindrome(v[k:])

    U = [x for x in range(1, D+1) if borrar(bits(x))]
    M = 1024
    prefijo = [x for x in U if x <= M]
    altos = [p for p in primos(M) if 2*p > M]
    exigir(len(altos) >= len(prefijo), "reserva real")
    # Se cambia una sola clase por primo alto, usando primero los mayores.
    clases = {p: 0 for p in altos}
    for x, p in zip(prefijo, reversed(altos)):
        clases[p] = x % p
    if error == "borrado":
        clases[altos[-1]] += 1
    exigir(all((x-clases[p]) % p == 0 for x, p in zip(prefijo, reversed(altos))), "borrado")
    cubiertos = bytearray(M+1)
    for p, r in clases.items():
        for x in range(r if r else p, M+1, p):
            cubiertos[x] = 1
    exigir(all(cubiertos[x] for x in prefijo), "realización")
    # Nueve opciones de d. Cada clase módulo d tiene un período completo en [1,D].
    histogramas = {}
    usados = set()
    for i, j in product(range(k), range(k, 2*k)):
        d = D//(P[i]*P[j])
        h = [0]*d
        for x in U:
            h[x % d] += 1
        histogramas[d] = h
    for z in range(D):
        v = bits(-z)
        i = (sindrome(v[:k]) or 1)-1
        j = k+(sindrome(v[k:]) or 1)-1
        if error == "síndrome":
            i = (i+1) % k
        d = D//(P[i]*P[j])
        usados.add(d)
        exigir(histogramas[d][-z % d] >= (P[i]//2)*(P[j]//2), "síndrome")
    exigir(len(usados) == 9, "lista")
    # Cuatro bloques independientes. El número de configuraciones que dejan
    # como máximo uno con síndrome cero es j+1 para cada patrón de partida.
    pruebas = 0
    for codigos in product(range(4), repeat=4):
        elegidas = [s or 1 for s in codigos]
        resto = sum(sum((s ^ (u*t)) == 0 for s, u, t in zip(codigos, elegidas, giro)) < 2
                    for giro in product((0, 1), repeat=4))
        exigir(resto == 5, "densidad local")
        pruebas += 1
    return D, len(U), len(prefijo), min(altos), M-sum(cubiertos), len(usados), pruebas


def val(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def caracteres(error=None):
    """Logaritmos en primos pequeños, extremos de truncación y fase de grado k."""
    pruebas = conductores = 0
    for k in (2, 3, 5, 7):
        for datos in ({2: 80, 3: 51, 5: 1}, {3: 155, 5: 190, 7: 151}, {2: 91, 11: 103}):
            l = {p: (2*j+2*k)//(2*k+1)+2 for p, j in datos.items()}
            W = prod(p**l[p] for p in datos)
            Q0, fase = 1, Q(0)
            for p, j in datos.items():
                m = p**j

                def termino(z, i):
                    g = p**val(i, p)
                    exigir(z**i % g == 0, "denominador p-ádico")
                    return (-1)**(i+1)*(z**i//g)*pow(i//g, -1, m) % m

                def log(z):
                    return sum(termino(z, i) for i in range(1, k+1)) % m

                for x, y in product((1, 2, 11, 35, 40), repeat=2):
                    a, b = W*x, W*y
                    exigir((log(a)+log(b)-log(a+b+a*b)) % m == 0, "homomorfismo")
                    exigir(all(termino(a, i) == 0 for i in range(k+1, 2*k+4)), "truncación")
                    pruebas += 1
                fase += Q(termino(W*pow(13, -1, m), k), m)
                Q0 *= p**max(0, j-k*l[p]+(0 if error == "fase" else val(k, p)))
            exigir(fase.denominator == Q0, "fase")
            q, rad = prod(p**j for p, j in datos.items()), prod(datos)
            exigir(q <= (Q0*rad**(3*k))**(2*k+1)
                   and Q0**(2*k+1) <= k**(2*k+1)*q, "tamaño de la fase")
            conductores += 1
    return pruebas, conductores


def rectangulos(error=None):
    """Descomposición multiplicativa por el mcd y energía de (39) sin redondeo."""
    sitios = grupos = intervalos = 0
    M = 1728
    P = [p for p in primos(53) if p > 7]
    divis = {1: 1}
    for p in P:
        divis.update({d*p: -v for d, v in divis.items() if d*p <= 2*M})
    for m in (8, 24, 25, 27, 35, 72, 81, 125):
        hist = Counter(t % m for t in range(M+1, 2*M+1) if all(t % p for p in P))
        for g in divisores(m):
            n = m//g
            H = unidades(n)
            cuenta = Counter()
            for d, signo in divis.items():
                factor = d if error == "mcd" else d*g
                for t in range(M//factor+1, 2*M//factor+1):
                    if gcd(t, n) == 1:
                        cuenta[(d*t) % n] += signo
            exigir(all(hist[(g*r) % m] == cuenta[r] for r in H), "mcd")
            sitios += len(H)
            grupos += 1
            for D in (1, 8, 16, 32, 64):
                A, B = Counter(), Counter()
                for d, peso in divis.items():
                    if D <= d < 2*D:
                        A[d % n] += peso
                T = M//(g*D)
                for t in range(T+1, 2*T+1):
                    if gcd(t, n) == 1:
                        B[t % n] += 1
                C = Counter()
                for x, a in A.items():
                    for y, b in B.items():
                        C[(x*y) % n] += a*b
                f = len(H)
                base = sum(A.values())*sum(B.values())
                var = sum((f*C[r]-base)**2 for r in H)
                E = sum(sum(a*A[(t*x) % n] for x, a in A.items())
                        * sum(b*B[(t*y) % n] for y, b in B.items()) for t in H)
                exigir(var == f*f*E-f*base**2, "energía multiplicativa")
                intervalos += 1
    return sitios, grupos, intervalos


def inclinacion(error=None):
    """Cambio exponencial de probabilidad en un modelo con pesos enteros."""
    P = (3, 5, 7, 11, 13)
    pesos = [p.bit_length() for p in P]
    total = Q(0)
    suma = segundo = tercero = Q(0)
    mgf = prod(Q(p-1+2**w, p) for p, w in zip(P, pesos))
    for v in product((0, 1), repeat=len(P)):
        x = sum(b*w for b, w in zip(v, pesos))
        prob = prod(Q(1 if b else p-1, p) for b, p in zip(v, P))
        nueva = prod(Q(2**w if b else p-1, p-1+2**w) for b, p, w in zip(v, P, pesos))
        exigir(nueva == prob*2**x/(1 if error == "inclinación" else mgf), "inclinación")
        total += nueva
        suma += x*prob
        segundo += x*x*prob
        tercero += x**3*prob
    a, b, c = [sum(Q(w**i, p) for p, w in zip(P, pesos)) for i in (1, 2, 3)]
    exigir(total == 1 and suma == a and segundo <= a*a+b and tercero <= a**3+3*a*b+c,
           "momentos de aciertos")
    return 2**len(P), str(mgf)


def productos(error=None):
    """Energías de (45), proyecciones de (46) y suma de (47)."""
    M, D, B = 30503, 4, 6
    m = D*B
    A = [x for x in range(1, M+1) if (x*x+x//23) % 31 < 16 and x % 7 != 2]
    ensayos = cambios = limites = 0

    @lru_cache(None)
    def f(n):
        clases = [0]*n
        for x in A:
            clases[-x % n] += n
        return clases

    @lru_cache(None)
    def g(d, z):
        return sum(f(d*B)[(z-d*t) % (d*B)] for t in unidades(B))

    energia = Q(0)
    for q in (5, 7, 11, 25, 35):
        partes = divisores(q)
        proy = [sum(mu(q//v)*f(m*v)[z % (m*v)] for v in partes
                    if v > 1 or error != "ortogonalidad") for z in range(m*q)]
        energia += Q(sum(a*a for a in proy), m*q)
        for d in divisores(D):
            n, mult = d*B*q, D//d
            for z in range(n):
                anterior = sum(mu(q//v)*g(d*v, z % (d*v*B)) for v in partes)
                nuevo = sum(proy[(z-d*q*t+n*i) % (m*q)] for t in unidades(B) for i in range(mult))
                exigir(anterior*mult == nuevo, "ortogonalidad")
                total = sum(sum(mu(v//r)*g(d*r, z % (d*r*B)) for r in divisores(v))
                            for v in partes)
                exigir(total == g(d*q, z), "inversión de factores")
                ensayos += 1
                cambios += anterior != 0
    exigir(0 < energia <= 14*M*len(A), "gran criba")
    for B, D in ((6, 4), (30, 8), (210, 4)):
        variable = [1]+[p for p in primos(B) if B % p == 0 and D % p]
        for q in divisores(D*B*B):
            r = q//(q & -q)
            ordenes = {r//gcd(r, p) for p in variable}
            # Conjunto de factores nuevos en la demostración de (44).
            exigir(sum(Q(1, isqrt(t)) for t in ordenes) <= 4, "peso variable")
            for h in divisores(B):
                e = h//(h & -h)
                activos = [p for p in variable if p != 1 and (p*e) % r == 0 and e % r]
                exigir(len(activos) <= 1, "coordenadas disjuntas")
                limites += 1
    return ensayos, cambios, limites


def ultimos(error=None):
    """Todas las ramas de potencias, realizadas con un solo traslado verdadero."""
    M, propuesta = 614, 1234567
    P, pasos = prod(primos(M)), {5: 1, 7: 2, 11: 4, 13: 1, 17: 2}
    base = 4*P//prod(pasos)
    z = propuesta % base
    niveles = terminales = distintos = 0
    esperados = {}
    for p, d in pasos.items():
        sitios = [x for x in range(1, M+1) if (x+propuesta) % d == 0
                  and gcd((x+propuesta)//d, P//p) == 1]
        a = p
        # Los otros primos ya usan esta primera cifra en la selección de sitios.
        r = propuesta % p
        if error == "primer dígito":
            r = max(range(p), key=lambda t: sum((x+t) % p == 0 for x in sitios))
        anterior = 0
        while d*a <= M:
            indices = [x for x in sitios if (x+r) % a == 0]
            clases = [sum((x+r+a*j) % (a*p) == 0 for x in indices) for j in range(p)]
            u = d*a*len(indices)
            exigir(u >= anterior and sum(clases)*d*a == u, "media por niveles")
            final = d*a*p > M
            criterio = min if final and error != "último" else max
            j = clases.index(criterio(clases))
            h = d*a*p*clases[j]
            if final:
                exigir(h <= u, "último")
                terminales += 1
            else:
                exigir(h >= u, "alza")
            anterior = u
            r += a*j
            vivos = sum((x+r) % (a*p) != 0 for x in indices)
            exigir(d*a*vivos*p == p*u-h, "descuento del hijo")
            esperados[d*a] = vivos
            distintos += min(clases) < max(clases)
            niveles += 1
            a *= p
        z += base*(((r-z)*pow(base, -1, a)) % a)
        base *= a
    exigir(distintos and sum(esperados.values()), "ramas con variación")

    def contar(d, primorial):
        return sum((x+z) % d == 0 and gcd((x+z)//d, primorial) == 1 for x in range(1, M+1))

    for d, objetivo in esperados.items():
        exigir(contar(d, P) == objetivo, "primer dígito")
    identidades = 0
    for p in (1, 5, 7, 13, 17):
        for j in range(7):
            paso = p*2**j
            impares = contar(paso, P)
            todos = contar(paso, P//2)
            siguiente = contar(paso*2, P//2)
            exigir(todos == impares+siguiente, "paridad de las ventanas")
            identidades += 1
    return niveles, terminales, distintos, sum(esperados.values()), identidades


def constantes(error=None):
    """Márgenes racionales de (23), (28) y (34)."""
    w = Q(1, 100000 if error != "margen" else 80000)
    D = Q("1.1612631")
    meta = Q("1.16125")
    B = 1-w/(1-w)
    exigir(B*D > meta, "margen")
    exigir((1-Q(4, 14))**2 > Q(1, 2), "cadena numérica")
    cota = 14*21*3**7
    exigir(Q(cota, 10**16-1) < (1-B)**2, "cota maximal")
    delta = 1-meta/(B*D)
    exigir(delta > Q(1, 10**6), "fracción ganada")
    exigir(1-meta/D > Q(1, 10**5), "margen del peor primo")
    c = Q("0.15675")
    exigir(Q(2, 3)+2*c < 1 and Q("0.65") < Q("0.66") < Q(2, 3), "escalas")
    exigir(Q(582, 1582)*sum(Q(1, v) for v in (1, 1, 2, 6, 24, 120, 720, 5040, 40320))
           > 1+Q(1, 50000), "franja de filas")
    return cota, str(delta), int(10**10*B*D)


def principal():
    opciones = ArgumentParser(description=__doc__)
    opciones.add_argument("--self-test", action="store_true")
    args = opciones.parse_args()
    if args.self_test:
        rechazadas = []
        for f, motivo in ((bloques, "entropía"), (bloques, "ganancia"),
                          (prefijos, "reponer"), (menus, "signo"),
                          (rescate, "rescate"), (digitos, "dígito"),
                          (frecuencias, "proyección"), (cadenas, "salto"),
                          (codigo, "borrado"), (codigo, "síndrome"),
                          (constantes, "margen"), (caracteres, "fase"),
                          (rectangulos, "mcd"), (inclinacion, "inclinación"),
                          (productos, "ortogonalidad"), (ultimos, "último"),
                          (ultimos, "primer dígito")):
            try:
                f(motivo)
            except Fallo as error:
                if str(error) != motivo:
                    raise
                rechazadas.append(motivo)
            else:
                raise Fallo("mutación inadvertida de " + motivo)
        print("VIOLATION:", ", ".join(rechazadas))
        return 10
    print("CONTROL_OK", bloques(), prefijos(), menus(), rescate(), digitos(),
          frecuencias(), cadenas(), codigo(), constantes(),
          caracteres(), rectangulos(), inclinacion(), productos(), ultimos())
    return 0


if __name__ == "__main__":
    raise SystemExit(principal())
