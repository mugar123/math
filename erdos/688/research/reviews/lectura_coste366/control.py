#!/usr/bin/env python3
"""B-366. Contraste independiente con enteros y fracciones, sin importar el paquete."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product
from math import factorial, gcd, isqrt, lcm, prod


class Desacuerdo(ValueError):
    """Se ha refutado la condición indicada."""


def exigir(resultado, nombre):
    if not resultado:
        raise Desacuerdo(nombre)


@cache
def primos(m):
    marca = bytearray([1]) * (m + 1)
    for p in range(2, isqrt(m) + 1):
        if marca[p]:
            for n in range(p*p, m + 1, p):
                marca[n] = 0
    return tuple(p for p in range(2, m + 1) if marca[p])


def partes(lista):
    for j in range(len(lista)+1):
        yield from map(frozenset, combinations(lista, j))


@cache
def libres(h, y):
    """Máximo finito en h índices omitiendo una clase de cada primo mayor que y."""
    periodo = prod(p for p in primos(h) if p > y)
    return max(sum(gcd(x-z, periodo) == 1 for x in range(1, h+1))
               for z in range(periodo))


def intervalos(fallo=""):
    tablas = conjuntos = grupos = excepciones = 0
    for m in range(2, 12):
        sitios, P = range(1, m+1), primos(m)
        periodo = prod(P)
        defecto = factorial(m) // prod(p**(m//p) for p in P)
        minimos = [factorial(m)+1]*(m+1)
        for T in partes(sitios):
            conjuntos += 1
            k = len(T)
            # Diferencias sobre un intervalo de argumentos negativos.
            f = [prod(z-x for x in T) for z in range(-k-1, 0)]
            N = gcd(*f)
            while len(f) > 1:
                f = [b-a for a, b in zip(f, f[1:])]
            exigir(f == [factorial(k)] and f[0] % N == 0, "diferencias")
            D = 1
            for p in P:
                perfiles_p = Counter(x % p for x in T)
                D *= p**min(perfiles_p[r] for r in range(p))
            exigir(N % D == 0 and (D*defecto) % N == 0, "potencias")
            if fallo == "piso":
                exigir(D == N, "piso")
            minimos[k] = min(D, minimos[k])
        costes = [factorial(m)+1]*(m+1)
        umbrales = (2, 3, m)
        maximos = [Q(0)]*len(umbrales)
        for z in range(periodo):
            tablas += 1
            rad = [gcd(x-z, periodo) for x in sitios]
            acumulado = 1
            costes[0] = 1
            for k, r in enumerate(sorted(rad), 1):
                acumulado *= r
                costes[k] = min(costes[k], acumulado)
            for i, b in enumerate(umbrales):
                maximos[i] = max(maximos[i], Q(prod(max(r, b) for r in rad), prod(rad)))
            # (40) con y=2. Quitamos el factor 2 del radical.
            por_producto = Counter(r//gcd(r, 2) for r in rad)
            for d, n in por_producto.items():
                if d > m:
                    continue
                grupos += 1
                H = (m+(d-z) % d)//d
                q = [p for p in primos(H) if p > 2 and d % p == 0]
                v = libres(H, 2)
                excepciones += int(n > v)
                if fallo == "excepción":
                    q = []
                exigir(n*prod(p-1 for p in q) <= v*prod(q), "excepción")
        exigir(costes == minimos, "dos mínimos")
        for b, valor in zip(umbrales, maximos):
            exigir(valor == max(Q(b**j, x) for j, x in enumerate(costes)), "conjugada")
    exigir(excepciones > 0, "frontera")
    return tablas, conjuntos, grupos, excepciones


def ventanas(fallo=""):
    """Ventanas comunes sin redondear las fronteras de cofactor."""
    casos = puntos = 0
    for m, k in ((169, 11), (289, 13), (529, 19)):
        dmax = k-1
        P = set(primos((k+2)*m))
        for origen in range(k*m, (k+1)*m, 7):
            casos += 1
            A = {}
            for d in range(1, dmax+1):
                for p in range((origen-1)//d+1, (origen+m-1)//d+1):
                    if p in P:
                        exigir(p > m and d*p not in A, "primo único")
                        A[d*p] = d
            B = {}
            for n in range(origen, origen+m):
                r = n
                for p in primos(m):
                    while r % p == 0:
                        r //= p
                if n//r <= dmax:
                    B[n] = n//r
            if fallo == "extremo":
                B.pop(origen, None)
            exigir(A == B, "extremo")
            puntos += len(B)
    return casos, puntos


@cache
def divisores(n):
    return tuple(d for d in range(1, n+1) if n % d == 0)


@cache
def mu(n):
    if n == 1:
        return 1
    return -sum(mu(d) for d in divisores(n)[:-1])


@cache
def phi(n):
    return sum(gcd(n, j) == 1 for j in range(1, n+1))


def convoluciones(fallo=""):
    """Relaciones finitas previas a (20b), (24) y (38), con y sin potencias."""
    m = 210
    P = primos(m)
    H = [Q(0)]
    for j in range(1, m+1):
        H.append(H[-1]+Q(1, j))
    for N in (1, 2, 12, 105, 143, m):
        g = [Q(1)]*(m+1)
        for p in P:
            for j in range(p, m+1, p):
                if N % p == 0:
                    g[j] *= -Q(1, p) if j % (p*p) else 0
                elif j % (p*p):
                    g[j] *= Q(1, p*(p-1))
                else:
                    g[j] *= -Q(1, p*(p-1)) if j % (p**3) else 0
        for n in range(1, m+1):
            exigido = Q(mu(n)**2, phi(n)) if gcd(n, N) == 1 else 0
            exigir(sum(g[d]*Q(d, n) for d in divisores(n)) == exigido, "convolución")
    for y in (2, 5, 13, m):
        simples, rugosos = [], []
        suma_lisa = [Q(0)]
        for n in range(1, m+1):
            if all(n % p for p in P if p > y):
                simples.append(n)
                suma_lisa.append(suma_lisa[-1]+Q(1, n))
            else:
                suma_lisa.append(suma_lisa[-1])
            if all(n % p for p in P if p <= y):
                rugosos.append(n)
        for h in (1, min(y, m-1), m):
            exigir(sorted(d*n for d in rugosos for n in simples if d*n <= h)
                   == list(range(1, h+1)), "descomposición")
            inclusiones = sum(mu(d)*H[h//d]/d for d in rugosos if d <= h)
            exigir(inclusiones == suma_lisa[h], "lisos")
            if fallo == "átomo":
                rugosos = rugosos[1:]
            exigir(sum(suma_lisa[h//d]/d for d in rugosos if d <= h) == H[h], "átomo")
    return 6*m, 12


def nucleo(fallo=""):
    """(9), (19), (20b). Se comprueba también el término formal con logaritmos."""
    Z = 19
    J = [j for j in range(1, Z+1) if mu(j)]
    U = {j: {a: mu(gcd(a, j))*phi(gcd(a, j)) for a in J} for j in J}
    for d in (1, 2, 6, 15, 77):
        F = [j for j in J if gcd(j, d) == 1]
        B = sum(Q(1, phi(j)) for j in F)
        b = {i: sum(Q(i*mu(j//i)*mu(j), phi(j)) for j in F if j % i == 0)/B for i in F}
        exigir(b[1] == 1, "Selberg")
        exigir(all(sum(b[j]/lcm(i, j) for j in F) == (1/B if i == 1 else 0)
                   for i in F), "ecuaciones normales")
        exigir(B*d >= phi(d)*sum(Q(1, i) for i in range(1, Z+1)), "radical")
    # Término principal al separar N=[a,b]. Usamos una función aditiva formal.
    def ell(n):
        return sum(p*p for p in primos(n) if n % p == 0)

    X = 1001
    K = {}
    for a, b in product(J, repeat=2):
        G, N = gcd(a, b), lcm(a, b)
        R = N//G
        K[a, b] = sum(Q(U[j][a]*U[j][b], phi(j)) for j in J)
        reducido = 0
        formal = 0
        for j in divisores(N):
            h = gcd(j, G)
            peso = phi(h)*mu(j//h)
            reducido += peso*sum(Q(1, phi(i)) for i in J if j*i <= Z and gcd(i, N) == 1)
            formal += peso*(X-ell(j))
        exigir(reducido == K[a, b], "núcleo exacto")
        formal *= Q(phi(N), N)
        esperado = 0
        if R == 1:
            esperado = phi(b)*(X-ell(b)+sum(p for p in primos(b) if b % p == 0))
        elif R in primos(Z):
            esperado = phi(G)*Q(R-1, R)*ell(R)
            if fallo == "vecino":
                esperado = phi(G)*ell(R)
        exigir(esperado == formal, "vecino")
    # Integración de la ley independiente sobre todos los patrones.
    P = primos(Z)
    c = {a: Q((a+2)**2, phi(a)) for a in J}
    coef = {j: sum(c[a]*U[j][a] for a in J)/phi(j) for j in J}
    norma = 0
    for S in partes(P):
        peso = Q(prod(p-1 for p in P if p not in S), prod(P))
        B = prod(S)
        Y = sum(coef[j]*mu(gcd(j, B))*phi(gcd(j, B)) for j in J)
        norma += peso*Y*Y
    exigir(norma == sum(c[a]*c[b]*K[a, b] for a, b in K), "norma")
    return len(K), 2**len(P)


def cuadratura(fallo=""):
    """Integra sobre [0,1] con los 14 nodos equiespaciados, exacto hasta grado 13."""
    nodos = [Q(k, 13) for k in range(14)]
    pesos = {}
    for x in nodos:
        poli = [Q(1)]
        for y in nodos:
            if x != y:
                poli = [(u-y*v)/(x-y) for u, v in zip([0]+poli, poli+[0])]
        pesos[x] = sum(c/(i+1) for i, c in enumerate(poli))
    for j in range(14):
        exigir(sum(w*x**j for x, w in pesos.items()) == Q(1, j+1), "cuadratura")
    c5, c6, c7 = Q(1328, 1575), -Q(512, 945), Q(8704, 33075)
    if fallo == "séptimo":
        c7 = 0
    for i in range(1, 9):
        a = Q(i, 16)
        s = a*a
        primero = segundo = 0
        for x, w in pesos.items():
            r = s*x*x
            g = 2*a*x*(1-4*r/3+16*r*r/15)
            primero += 2*s*x*w*g
            segundo += 2*s*x*w*g*g*(Q(1, 2)-s+r)
        exigir(primero+a*(1-4*s/3+16*s*s/15) == a+Q(64, 105)*a**7, "obstáculo")
        H = s*s-2*s**3/3+c5*s**5+c6*s**6+c7*s**7
        exigir(segundo+primero**2 == H, "séptimo")
    exigir(c5+c7/16 < 1 and c6 < 0, "quinto")
    t = Q(9, 50)
    exigir(Q(1, 4)+t/12-t**3/32 == Q(26481775, 10**8), "cociente")
    return len(pesos), 8


def producto(P, multiplicador=1):
    return {S: Q(multiplicador**len(S)*prod(p-multiplicador for p in P if p not in S),
                 prod(P)) for S in partes(P)}


def momento(W, S):
    return sum(w for T, w in W.items() if S <= T)


def reconstruir(P, momentos):
    # Resolución triangular del sistema de momentos en orden decreciente.
    W = {}
    for S in reversed(list(partes(P))):
        W[S] = momentos[S]-momento(W, S)
    exigir(min(W.values()) >= 0 and sum(W.values()) == 1, "positividad")
    return W


def proyectar(signo, D):
    P = (5, 7, 11)
    base = producto(P)
    crudo = dict.fromkeys(base, Q(0))
    escala = sum(Q(1, n) for n in range(401, 661))
    for n in range(401, 661):
        T = frozenset(q for q in primos(n) if q > 3 and n % q == 0)
        paridad = (-1)**len(T)
        exigir(sum((-2)**len(S) for S in partes(T)) == paridad, "paridad")
        crudo[T.intersection(P)] += Q(1-signo*paridad, n)/escala
    # El ensayo finito diluye primero la proyección para garantizar la reserva.
    W = {S: (199*base[S]+crudo[S])/200 for S in base}
    K = Q(prod(P), prod(p-1 for p in P))
    xi = max(abs(prod(S)*momento(W, S)-1) for S in base if prod(S) <= D)
    exigir(2*xi*K**2 < 1, "reserva")
    exigir(all(prod(S)*momento(W, S) <= 3 for S in W if prod(S) > D), "productos altos")
    mixto = {S: (base[S]+W[S])/2 for S in base}
    T = reconstruir(P, {S: Q(1, prod(S)) if prod(S) <= D else momento(mixto, S)
                        for S in base})
    exigir(all(T[S] >= W[S]/2 for S in T), "dominación")
    exigir(any(T[S] != mixto[S] for S in T), "corrección nula")
    return T


def completar(media, bajos, altos):
    cola = {S: w/2 for S, w in producto(altos, 2).items()}
    cola[frozenset()] += Q(1, 2)
    return {S | T | U: a*b*c for S, a in media.items()
            for T, b in producto(bajos).items() for U, c in cola.items()}


def leyes(fallo=""):
    M, D = 19, 35
    P = primos(M)
    modelos = [proyectar(s, D) for s in (0, 1)]
    medias = (5, 7, 11)
    modelos.append(reconstruir(medias, {S: Q(1, prod(S)) if prod(S) <= D else 0
                                        for S in partes(medias)}))
    completas = [completar(W, (2, 3), (13, 17, 19)) for W in modelos]
    parejas = (3, 5, 7)
    W = {S: w/4 for S, w in producto(parejas, 2).items()}
    for p in parejas:
        W[frozenset([p])] += Q(1, 2*p)
    W[frozenset()] += 1-sum(W.values())
    if fallo == "pareja":
        W[frozenset([3, 5])] += Q(1, 500)
        W[frozenset()] -= Q(1, 500)
    exigir(all(momento(W, frozenset([p, q])) == Q(1, p*q)
               for p, q in combinations(parejas, 2)), "pareja")
    completas.append(completar(W, (2,), (11, 13, 17, 19)))
    casos = 0
    for W in completas:
        escala = lcm(*(w.denominator for w in W.values()))
        # Agrupa por cero, resto no nulo concreto o sin consulta en cada coordenada.
        masa = {S: int(w*escala) for S, w in W.items()}
        exigir(sum(masa.values()) == escala and min(masa.values()) >= 0, "pesos")
        for A in partes(P):
            d = prod(A)
            cuenta = Counter()
            for T, n in masa.items():
                cuenta[T & A] += n
            for S in partes(A):
                total = escala*prod(q-1 for q in A-S)
                v = cuenta[S]
                if fallo == "restos":
                    total = escala
                exigir((d*v == total) if d <= D else (0 <= M*v <= total), "restos")
                casos += 1
    return len(completas), casos


def perfiles(m, b, r, segundo):
    d = [1]*(m+1)
    for p in primos(b):
        z = segundo if p == 2 else 0 if p <= r else -p*p-1234
        for x in range(z % p or p, m+1, p):
            n = x-z
            if n == 0:  # Marcador de valuación infinita, excluido del depósito.
                d[x] = 0
            else:
                while n % p == 0:
                    n //= p
                    d[x] *= p
    return d


def rectas(fallo=""):
    """Ensayo de §9 con un solo bloque por índice y los impares hasta 13."""
    m, b, k = 10000, 700, 37
    P = [p for p in primos(m) if p > b]
    D = perfiles(m, b, 13, 1)
    H = m//P[0]
    A = {i: [x for x in range(1, m+1) if D[x] == i] for i in range(1, H+1)}
    exigir(H >= 13 and min(map(len, A.values())) >= k and H < k and len(P) <= k*k,
           "depósitos")
    vistos = set()
    union = set()
    irregulares = 0
    for j, p in enumerate(P):
        a, c = divmod(j, k)
        if fallo == "recta" and j == 1:
            c = 0
        X = [A[i][(a*i+c) % k] for i in range(1, m//p+1)]
        exigir(len(set(X)) == len(X) and all(D[x] == i for i, x in enumerate(X, 1)),
               "perfiles")
        for d in range(1, H+2):
            exigir(sum(D[x] % d == 0 for x in X) == m//(d*p), "mixtos")
        # No puede repetirse una pareja de sitios en dos filas.
        for par in combinations(sorted(X), 2):
            exigir(par not in vistos, "recta")
            vistos.add(par)
        union.update(X)
        irregulares += len({x % p for x in X}) > 1
    p = P[0]
    restos = [r for r in range(1, p+1)
              if all((r+(q-1)*p) % q == 0 for q in primos(13) if q > 2)]
    exigir(restos == [p] and all((r+p-1) % 2 != 0 for r in restos), "origen")
    exigir(irregulares > 0, "congruencia")
    return len(P), len(union), irregulares, p


def movimientos(fallo=""):
    """Ensayo de §10 con control de todos los extremos opuestos y de las potencias."""
    m, b, delta, w = 721, 53, 24, 6
    E = (0, 360, m)
    D = perfiles(m, b, b, -1023)
    filas = {p: list(range(p, m+1, p)) for p in primos(m) if p > b}
    etiqueta = {x: p for p, X in filas.items() for x in X}
    exigir(len(etiqueta) == sum(map(len, filas.values())), "inicio")
    celdas = defaultdict(list)
    for x, p in etiqueta.items():
        if D[x] <= 5 and all((e % p)+delta < p for e in E):
            celdas[(x-1)//delta, D[x], x % w].append(x)
    grupos = [sorted(C[i:i+3]) for C in celdas.values() for i in range(0, len(C), 3)]
    uniones = defaultdict(set)
    for k, G in enumerate(grupos):
        for x, y in combinations(G, 2):
            p, q = sorted((etiqueta[x], etiqueta[y]))
            exigir(p < q and (x-y) % D[x] == 0, "divisor")
            uniones[p, q].add(k)
    reparar = {k for A in uniones.values() if len(A) > 1 for k in A}
    Z = 0
    for (p, q), A in uniones.items():
        for i, j in combinations(sorted(A), 2):
            x, y = [next(x for x in grupos[k] if etiqueta[x] == p) for k in (i, j)]
            exigir((x//p-y//p) % gcd(D[x], D[y]) == 0, "factor común")
            Z += 1
    destino = {x: G[0] for k, G in enumerate(grupos)
               if k not in reparar or fallo == "repetición" for x in G}
    if fallo == "perfil":
        destino[59] = 53
    anteriores = set()
    cuentas = 0
    union = set()
    for p, X in filas.items():
        Y = [destino.get(x, x) for x in X]
        union.update(Y)
        exigir(sorted(set(Y)) == Y, "orden")
        for x, y in zip(X, Y):
            exigir(D[y] == D[x], "perfil")
            exigir(0 <= x-y < delta and (x-y) % w == 0, "bloque")
        for x, y in combinations(Y, 2):
            exigir((x, y) not in anteriores, "repetición")
            anteriores.add((x, y))
            exigir(p*gcd(D[x], D[y]) <= m, "producto mayor")
        if p == 59:
            exigir(176 not in E and 235 not in E and sum(176 < y <= 235 for y in Y) == 2,
                   "intervalo no anclado")
        for d in range(1, len(Y)+1):
            marcar = {y for y in Y if D[y] % d == 0}
            prefijos = [0]
            for i in range(1, m+1):
                prefijos.append(prefijos[-1]+(i in marcar))
            for e in E + ((176,) if fallo == "ancla" else ()):
                for j, n in enumerate(prefijos):
                    exigir(abs((n-prefijos[e])*p*d-(j-e)) < p*d, "ancla")
                    cuentas += 1
    exigir(Z and len(union) < len(etiqueta), "ahorro")
    return Z, len(reparar), len(etiqueta)-len(union), cuentas


def logaritmo(x):
    """Serie positiva de -log(1-z) para z=1-1/x, con cola geométrica."""
    z = 1-1/Q(x)
    exigir(0 <= z < 1, "dominio")
    a = sum(z**i/i for i in range(1, 101))
    return a, a+z**101/(101*(1-z))


def exponencial(x):
    """Invierte las cotas alternas de exp(-x)."""
    x = Q(x)
    exigir(0 <= x <= 1, "dominio")
    a = sum((-x)**j/factorial(j) for j in range(22))
    return 1/(a+x**22/factorial(22)), 1/a


def cifras(fallo=""):
    l, L = logaritmo(2)
    _, E = exponencial(1)
    ga = sum(Q(1, i) for i in range(1, 513))-9*L-logaritmo(Q(513, 512))[1]
    exigir(ga > Q(576, 1000), "Euler")
    t = Q(9, 40)
    v = (1-(1-t)*exponencial(t)[0])/t**2
    exigir(v < Q(581727, 10**6) < 1/(E-1), "umbral real")
    exigir(int(10**12*v) == int(10**12*(1-(1-t)*exponencial(t)[1])/t**2), "cifras (17)")
    t = Q(1, 20)
    exigir((1-(1-t)*exponencial(t)[0])/t**2 < Q(517, 1000)
           < exponencial(Q(576, 1000))[0]/(2*(E-1)),
           "umbral real reducido")
    a = Q(43, 50)
    exigir((a-Q(431, 1000))*(1-a/200) > a*(Q(2, 1000)+Q(23, 40)*a), "abundancia")
    w, u, K = Q(53, 100), Q(306, 1000), Q(179, 100)
    exigir(1-L > u and 1-L+l*l/2-(L-Q(1, 2))/12 > w, "Bonferroni")
    exigir(Q(17, 2)-Q(9, 2)*logaritmo(3)[0]+Q(1, 48) < 2*K, "Mertens")
    nodos = [(Q(0), Q(0)), (Q(296, 1000), Q(1, 4)), (Q(430, 1000), Q(3, 8)),
             (Q(543, 1000), Q(1, 2))]
    for y, x in nodos[1:]:
        exigir(4*(w*x-(w-u)*(x*logaritmo(4*x)[1]-x+Q(1, 4))) > K*y, "nodos")
    T = Q(47, 100)
    area = anterior = 0
    for (r, x), (s, y) in zip(nodos, nodos[1:]):
        pendiente = (y-x)/(s-r)
        exigir(pendiente > anterior, "convexa")
        anterior = pendiente
        b = min(s, T)
        area += (b-r)*(x+((s-b)*x+(b-r)*y)/(s-r))/2
    c = area/T**2
    exigir(Q(1, 8)/nodos[1][0] < Q(423, 1000), "primer tramo")
    exigir(c < Q(428 if fallo == "margen" else 429, 1000), "margen")
    h = (T+1/exponencial(T)[0]-1)/T**2
    exigir(T < l and h < Q(431, 1000), "último tramo")
    exigir(int(10**12*h) == int(10**12*(T+1/exponencial(T)[1]-1)/T**2), "cifras (26)")
    umbral = 1/(2*Q(116125, 10**5))
    exigir(4*w/(K*Q(101, 100)) > Q(117, 100) and Q(117, 400) > Q(29, 100), "entera")
    exigir(Q(50, 117) < umbral < Q(43058, 10**5) < Q(1, 2) < 1/(E-1), "comparación")
    return tuple(int(10**12*x) for x in (ga, v, c, h, umbral))


def principal():
    p = ArgumentParser(description=__doc__)
    p.add_argument("--self-test", action="store_true")
    if p.parse_args().self_test:
        detectados = []
        for f, mutacion in ((intervalos, "piso"), (intervalos, "excepción"),
                            (ventanas, "extremo"), (convoluciones, "átomo"),
                            (nucleo, "vecino"),
                            (cuadratura, "séptimo"), (leyes, "pareja"),
                            (leyes, "restos"), (rectas, "recta"),
                            (movimientos, "perfil"), (movimientos, "repetición"),
                            (movimientos, "ancla"), (cifras, "margen")):
            try:
                f(mutacion)
            except Desacuerdo as exc:
                if str(exc) != mutacion:
                    raise
                detectados.append(mutacion)
            else:
                raise Desacuerdo("mutación inadvertida en "+mutacion)
        print("VIOLATION:", ", ".join(detectados))
        return 10
    print("CONTROL_OK", intervalos(), ventanas(), convoluciones(), nucleo(),
          cuadratura(), leyes(), rectas(), movimientos(), cifras())
    return 0


if __name__ == "__main__":
    raise SystemExit(principal())
