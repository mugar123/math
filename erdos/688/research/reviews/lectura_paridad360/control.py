#!/usr/bin/env python3
"""Lectura B-360. Comprobaciones exactas, independientes de los programas del autor."""

from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import combinations
from math import comb, factorial, gcd, isqrt, lcm, prod
from random import Random


class Fallo(ValueError):
    pass


def exigir(condicion, causa):
    if not condicion:
        raise Fallo(causa)


def partes(a):
    for j in range(len(a) + 1):
        yield from combinations(a, j)


def primos(m):
    return [p for p in range(2, m + 1) if all(p % i for i in range(2, isqrt(p) + 1))]


def vp(x, p):
    exigir(x != 0, "valuación de cero")
    a, b = x.numerator, x.denominator
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    while b % p == 0:
        b //= p
        e -= 1
    return e


def reducir(x, p):
    exigir(x.denominator % p, "reducción de una fracción no local")
    return x.numerator * pow(x.denominator, -1, p) % p


def h(x):
    return 1 - 2 * (x % 2)


def pesos(a, f=h):
    return [Q(f(x), prod(x - y for y in a if y != x)) for x in a]


def coste(coef):
    return lcm(*(x.denominator for x in coef))


def monico(a):
    v = [1]
    for x in a:
        v = [s - x * t for s, t in zip([0] + v, v + [0])]
    return v


def lagrange(a, f=h):
    """Coeficientes de la solución ordinaria, en orden creciente."""
    c = [0] * len(a)
    for x, w in zip(a, pesos(a, f)):
        for i, t in enumerate(monico([y for y in a if y != x])):
            c[i] += w * t
    return c


def evaluar(c, x):
    y = 0
    for t in reversed(c):
        y = y * x + t
    return y


def tabla(a, m):
    return [[comb(x, j) for j in range(m + 1)] for x in a]


def triangular(filas):
    """Base por operaciones enteras de columnas sin calcular los menores."""
    columnas = list(map(list, zip(*filas)))
    base = []
    for i in range(len(filas)):
        while True:
            k = min((j for j, v in enumerate(columnas) if v[i]),
                    key=lambda j: abs(columnas[j][i]))
            u = columnas.pop(k)
            if u[i] < 0:
                u = [-x for x in u]
            for j, v in enumerate(columnas):
                q = v[i] // u[i]
                if q:
                    columnas[j] = [x - q * y for x, y in zip(v, u)]
            if not any(v[i] for v in columnas):
                break
            columnas.append(u)
        for j, v in enumerate(base):
            q = v[i] // u[i]
            if q:
                base[j] = [x - q * y for x, y in zip(v, u)]
        base.append(u)
    return base


def indice(base):
    return prod(v[i] for i, v in enumerate(base))


def precio(base, f):
    b = []
    for i, x in enumerate(f):
        b.append(Q(x - sum(z * v[i] for z, v in zip(b, base)), base[i][i]))
    return coste(b)


def perfil(a, p, m):
    k = [0] * p
    for x in a:
        k[x % p] += 1
    altura = 0
    while sum(max(x, altura + 1) for x in k) <= m + 1:
        altura += 1
    return k, altura


def cota_local(k, m, e, t):
    exigir(sum(max(min(n, e), e - t) for n in k) <= m, "multiplicidades de (4)")


def indices():
    """Contraste de (1) a (5) y (20) hasta M=8, con todas las ampliaciones en I."""
    grados = casos = diferencias = discordancias = 0
    for M in range(1, 9):
        I = tuple(range(1, M + 1))
        ps = [p for p in primos(M) if p * p > M]
        vand = {}
        for u in partes(I):
            v = prod(y - x for x, y in combinations(u, 2))
            z, r = divmod(v, prod(factorial(i) for i in range(len(u))))
            exigir(r == 0, "entereza de V")
            vand[u] = z
        for a in partes(I):
            d = len(a)
            f = list(map(h, a))
            ordinario = coste(lagrange(a))
            libres = [x for x in I if x not in a]
            for m in range(max(0, d - 1), M):
                base = triangular(tabla(a, m))
                J, Dm = indice(base), precio(base, f)
                Dmx = [precio(base, [int(y == x) for y in a]) for x in a]
                J0 = J1 = 0
                for extra in combinations(libres, m + 1 - d):
                    J0 = gcd(J0, vand[tuple(sorted(a + extra))])
                for extra in combinations(libres, m + 2 - d):
                    u = tuple(sorted(a + extra))
                    G = sum(h(i + x) * vand[u[:i] + u[i+1:]]
                            for i, x in enumerate(u) if x in a)
                    J1 = gcd(J1, G)
                exigir((J, J // Dm) == (J0, gcd(J0, J1)) and J % Dm == 0, "índices de (1)")
                grados += 1
                for p in ps:
                    k, altura = perfil(a, p, m)
                    q = m // p
                    e, t = vp(ordinario, p), vp(Dm, p)
                    b = max(0, max(k) - 1)
                    bx = [max(0, k[x % p] - 1 - altura) for x in a]
                    exigir([vp(z, p) for z in Dmx] == bx, "precio unitario de (3)")
                    exigir(max(0, e-q) <= t <= max(0, e-altura), "truncación de (4)")
                    cota_local(k, m, e, t)
                    if p != 2:
                        g = min(len(range(r or p, M+1, p)) - n for r, n in enumerate(k))
                        exigir(max(0, M//p - 1 - 2*g - q) <= t
                               <= max(0, M//p - g - (m+1-d)//p), "signos de (5)")
                    delta = max(0, b-altura) - max(0, b-q)
                    exigir(0 <= t - max(0, e-q) <= delta, "máximo de (20)")
                    exigir(max([0] + [v - max(0, k[x % p] - 1 - q)
                                        for x, v in zip(a, bx)]) == delta, "igualdad de (20)")
                    casos += 1
                    diferencias += int(delta > 0)
                    discordancias += int(t < max(0, b-altura))
    exigir(diferencias and discordancias, "muestra de costes")
    return grados, casos, diferencias, discordancias


def ventana():
    """Prueba de (9) en una pareja con nodos de [-93,93], incluso tras una supresión."""
    M, p, q, m = 93, 17, 19, 67
    B = [z for z in range(-M, M+1) if z % p == 0]
    T = {z % q for z in B}
    S = [x for x in range(1, M+1) if x not in B and x % q in T]
    k, a = perfil(S, p, m)
    l, b = perfil(S, q, m)
    exigir((len(B), len(S), k[0], a, b) == (11, 49, 0, 3, 2), "ventana de (11)")
    # Hasta un nodo en B. El posible nodo ausente de S está fuera del resto 0.
    def phi(z, h0):
        return comb(z, 2) - h0 * z

    defecto = min(phi(v, a) - phi(a, a) for v in (0, 1))
    perdida = max(phi(max(n, a), a) - phi(max(n-1, a), a) for n in k)
    # Desde dos nuevos en B. Se permite en cada clase una rebaja de una unidad
    # y se cobra la peor rebaja en una sola clase, aun si también recibe nodos.
    aumento = min(l[r] - b for r in T)
    rebaja = max(l) - b
    for r in T:
        for u in range(len(B) + 1):
            for falta in (0, 1):
                exigir(phi(l[r]+u-falta, b)-phi(l[r], b) >= aumento*u-rebaja*falta,
                       "incrementos de (2)")
    exigir(defecto > perdida and 2*aumento > rebaja, "primo común de (9)")
    return defecto - perdida, 2*aumento - rebaja


def det(matriz):
    """Eliminación sobre los racionales con pivote de fila."""
    a = [list(map(Q, fila)) for fila in matriz]
    n = len(a)
    valor = Q(1)
    for j in range(n):
        k = next((i for i in range(j, n) if a[i][j]), None)
        if k is None:
            return 0
        if k != j:
            valor = -valor
            a[j], a[k] = a[k], a[j]
        b = a[j][j]
        valor *= b
        for i in range(j+1, n):
            if a[i][j]:
                q = a[i][j] / b
                for l in range(j+1, n):
                    a[i][l] -= q * a[j][l]
    exigir(valor.denominator == 1, "determinante entero")
    return valor.numerator


def cramer(C, f):
    N = det(C)
    numeradores = [det([fila[:i] + [z] + fila[i+1:] for fila, z in zip(C, f)])
                   for i in range(len(C))]
    return N, numeradores


def columnas():
    azar = Random(271)
    registros = []
    for M, a, m in [(8, (1, 3, 4, 6), 3), (23, (1, 2, 6, 7, 11, 12, 16, 17), 9),
                    (129, tuple(range(64, 71)), 64)]:
        E, f = tabla(a, m), list(map(h, a))
        ps = [p for p in primos(M) if p*p > M]
        base = triangular(E)
        J, Dm, d = indice(base), precio(base, f), len(a)
        for intento in range(300):
            if M == 129:
                V = [[azar.randrange(M) for _ in a] if j < d
                     else [int(j == M//4+i and i < d-1) for i in range(d)]
                     for j in range(m+1)]
            else:
                V = [[azar.randrange(M) for _ in a] for _ in range(m+1)]
            C = [[sum(x*y for x, y in zip(fila, v)) for v in zip(*V)] for fila in E]
            N = det(C)
            H = det([fila[:-1]+[z] for fila, z in zip(C, f)])
            if N and H and gcd(N//J, prod(ps)) == gcd(H//(J//Dm), prod(ps)) == 1:
                break
        else:
            raise Fallo("búsqueda de (8)")
        for dato in [f] + [[int(x == z) for x in a] for z in a]:
            N, num = cramer(C, dato)
            T = coste([Q(sum(t * z for t, z in zip(v, num)), N) for v in V])
            D = precio(base, dato)
            exigir(all(vp(T, p) == vp(D, p) for p in ps), "base común de (8)")
            if dato == f:
                exigir(all(vp(N, p) == vp(J, p) and vp(Q(N, H), p) == vp(Dm, p)
                           for p in ps), "cociente de (8)")
                if M == 129:
                    a0 = Q(N, H)
                    exigir(Dm == 1 and a0.denominator > 2**250
                           and abs(a0.numerator) <= M*T and N % T == 0, "exterior de (19)")
                registros.append((M, intento+1, abs(N).bit_length(), abs(H).bit_length(), T.bit_length()))
    return registros


def arcos():
    """Criba de progresiones, índices de recta y suma de dos inversos."""
    z = 11
    ps = primos(z)
    mu = {d: 0 if any(d % (p*p) == 0 for p in ps)
          else h(sum(d % p == 0 for p in ps)) for d in range(1, z+1)}
    phi = {d: sum(gcd(i, d) == 1 for i in range(d)) for d in mu}
    for s in (1, 6, 35, 210):
        G = sum(Q(mu[d]**2, phi[d]) for d in mu if gcd(d, s) == 1)
        y = {d: Q(mu[d], phi[d]) / G if gcd(d, s) == 1 else Q(0) for d in mu}
        b = {d: d * sum(mu[v//d]*y[v] for v in range(d, z+1, d)) for d in mu}
        exigir(b[1] == 1 and sum(b[d]*b[e]/lcm(d, e) for d in b for e in b) == 1/G,
               "coeficiente de (24)")
        for v in mu:
            exigir(sum(b[d]/d for d in b if d % v == 0) == y[v], "inversión de (24)")
    total = inversos = 0
    for M, P in ((113, 29), (359, 59)):
        vectores = []
        for i in range(M):
            B, s, u = min((s*s+(s*i-M*u)**2, s, u) for s in range(1, P)
                          for u in [(2*i*s+M)//(2*M)])
            exigir(B < P*P and gcd(s, u) == 1, "vector mínimo")
            vectores.append((B, s, u))
        for p in primos(2*P):
            if p <= P:
                continue
            for r in range(1, p):
                i = (2*r*M+p)//(2*p)
                B, s, u = vectores[i]
                j = p*u - s*r
                exigir(j and gcd(j, s) == 1 and (j*M)**2 <= 9*B*P*P
                       and r == -j*pow(s, -1, p) % p, "recta de (25) y (27)")
                total += 1
            Y = 2*(M//P)
            L = 1 + isqrt((p-1)//Y)
            exigir(2*Y < p, "tamaño de los inversos")
            for s in range(1, Y+1):
                for t in range(1, Y+1):
                    v = (pow(s, -1, p) + pow(t, -1, p)) % p
                    a = pow(v, -1, p)
                    _, r, d = min((abs(r), r, d) for d in range(1, L+1)
                                  for r in [(d*a+p//2) % p-p//2])
                    n, resto = divmod(d*s*t-r*(s+t), p)
                    exigir(0 < abs(r)*L <= p and not resto
                           and (d*s-r)*(d*t-r) == r*r + n*d*p != 0,
                           "factorización de los inversos")
                    inversos += 1
    return total, inversos


def periodico():
    M, s, m = 89, 24, 44
    a = [x for x in range(1, M+1) if 1 <= (x*pow(17, -1, s)) % s <= 12]
    exigir(len(a) == m+1, "interpolación cuadrada")
    H = lagrange(a)
    D = coste(H)
    # En el caso cuadrado el polinomio es único. Bastan m+1 valores consecutivos.
    Dm = coste([evaluar(H, x) for x in range(-m, 1)])
    datos = []
    for p in (17, 41):
        k, altura = perfil(a, p, m)
        e, t = vp(D, p), vp(Dm, p)
        cota_local(k, m, e, t)
        delta = t - max(0, e - m//p)
        exigir(0 < delta <= max(0, max(k)-1-altura) - max(0, max(k)-1-m//p),
               "periodicidad de (30)")
        datos.append((p, e, t, delta))
    exigir(datos == [(17, 5, 5, 2), (41, 2, 2, 1)], "dos correcciones simultáneas")
    return datos


def datos_libres():
    """Datos enteros sin patrón de signos, ecuaciones (4), (32) a (39)."""
    rng = Random(688)
    casos = detecciones = anadidos = perdidos = excesos = 0
    for M in (13, 17, 24, 35):
        I = list(range(1, M+1))
        ps = [p for p in primos(M) if p*p > M]
        for _ in range(24):
            d = rng.randrange(1, min(12, M))
            S = tuple(sorted(rng.sample(I, d)))
            vals = {x: rng.randrange(-8, 9) for x in I}
            f = vals.__getitem__
            m = rng.randrange(d-1, M)
            H = lagrange(S, f)
            D = coste(H)
            Dm = precio(triangular(tabla(S, m)), list(map(f, S)))
            w = pesos(S, f)
            mu = [sum(z*x**i for x, z in zip(S, w)) for i in range(d)]
            exigir(D == coste(mu), "momentos con datos libres")
            W = {}
            for u in I:
                if u not in S:
                    W[u] = sum(pesos(S+(u,), f))
                    exigir(W[u]*prod(u-x for x in S) == f(u)-evaluar(H, u), "Newton de (37)")
            objetivos = {}
            for p in ps:
                k, a = perfil(S, p, m)
                e, t = vp(D, p), vp(Dm, p)
                exigir(max(0, e-m//p) <= t <= max(0, e-a), "datos libres en (4)")
                cota_local(k, m, e, t)
                casos += 1
                if e:
                    j = d - 1 - max(i for i, v in enumerate(H) if reducir(p**e*v, p))
                    exigir(j == next(i for i, t0 in enumerate(mu) if reducir(p**e*t0, p))
                           and j < sum(max(0, z-e) for z in k), "dato libre de (33)")
                    objetivos[p] = e
                    detecciones += 1
                malos = set()
                unidades = set()
                for u, valor in W.items():
                    r = u % p
                    ex = vp(valor.denominator, p)
                    exigir(ex <= max(k[r], e), "exceso de (38)")
                    excesos += int(ex > e)
                    anadidos += 1
                    if k[r] < e:
                        (malos if ex < e else unidades).add(r)
                exigir(not (malos & unidades) and
                       (e == 0 or len(malos) < sum(max(0, z-e) for z in k)),
                       "defecto de (39)")
                perdidos += len(malos)
            if objetivos:
                for _ in range(400):
                    A = sum(rng.randrange(M)*z for z in mu)
                    if all(vp(A.denominator, p) == e for p, e in objetivos.items()):
                        break
                else:
                    raise Fallo("polinomio común de (31)")
                C = (factorial(m)*A).denominator
                exigir(all(vp(C, p) == max(0, e-m//p) for p, e in objetivos.items()),
                       "truncación simultánea de (32)")
    exigir(detecciones and excesos and perdidos, "muestra de datos arbitrarios")
    return casos, detecciones, anadidos, perdidos, excesos


def dividir(a, b, p=0):
    """División por un mónico, opcionalmente sobre el cuerpo primo."""
    a = list(a)
    cociente = []
    while len(a) >= len(b):
        t = a[-1]
        cociente.append(t)
        for j in range(1, len(b)+1):
            a[-j] -= t*b[-j]
            if p:
                a[-j] %= p
        exigir(not a.pop(), "división por un mónico")
    return cociente[::-1], a


def sumar(a, b, factor, p):
    z = [0] * max(len(a), len(b))
    for i, t in enumerate(a):
        z[i] = t % p
    for i, t in enumerate(b):
        z[i] = (z[i]+factor*t) % p
    while z and not z[-1]:
        z.pop()
    return z


def producto(a, b, p):
    z = [0] * (len(a)+len(b)-1)
    for i, t in enumerate(a):
        for j, u in enumerate(b):
            z[i+j] = (z[i+j]+t*u) % p
    return z


def trasladar(a, j, p):
    z = []
    for t in reversed(a):
        z = sumar(producto(z, [j, 1], p), [t], 1, p)
    return z


def datos_locales(S, p, m):
    H = lagrange(S)
    e = vp(coste(H), p)
    k, _ = perfil(S, p, m)
    P = [reducir(p**e*c, p) for c in H]
    R = monico([i for i, v in enumerate(k) for _ in range(min(v, e))])
    A0, resto = dividir(P, R, p)
    exigir(not any(resto), "divisibilidad de (33)")
    A0 = sumar(A0, [], 0, p)
    A1 = [z % p for z in monico([i for i, v in enumerate(k) for _ in range(v-e)])]
    exigir(e > m//p and 0 < len(A0) < len(A1), "fracción propia de (39)")
    j = len(P) - 1 - max(i for i, z in enumerate(P) if z)
    w = pesos(S)
    primero = next(i for i in range(len(P))
                   if reducir(sum(p**e*c*x**i for x, c in zip(S, w)), p))
    exigir(j == primero < len(A1)-1, "primer momento de (33)")
    return e, k, A0, A1


def coeficientes(U, V):
    P, _ = dividir(monico(U), monico(V))
    c = {j: Q(prod(j-i for i in U), prod(j-i for i in V if i != j)) for j in V}
    return P, c


def numerador(S, p, datos, U, V):
    """Construye (43) como polinomio, sin deducirlo de la lista de sus valores."""
    e, k, A0, A1 = datos
    P, c = coeficientes(U, V)
    pol = [Q(0)] * len(P)
    for x, w in zip(S, pesos(S)):
        for i, z in enumerate(P):
            for r in range(i+1):
                pol[r] += p**e*w*z*comb(i, r)*x**(i-r)*h(r)
    N = [reducir(z, p) for z in pol]
    D = [1]
    for j in V:
        B0, B1 = trasladar(A0, j, p), trasladar(A1, j, p)
        N = sumar(producto(N, B1, p), producto(D, B0, p), -reducir(c[j], p), p)
        D = producto(D, B1, p)
    exigir(N and len(N)-1 <= len(V)*(len(A1)-1)+max(0, len(U)-len(V)),
           "numerador de (43)")
    raices = {r for r in range(p) if evaluar(N, r) % p == 0}
    exigir(len(raices) < len(N), "raíces de (43)")
    comprobar_polo(A0, A1, N, D, p)
    return N, D, raices


def comprobar_polo(A0, A1, N, D, p):
    """Compara el polo de mayor orden por desarrollos locales antes y después."""
    def orden(a, b):
        return max(next(i for i, x in enumerate(trasladar(b, r, p)) if x)
                   - next(i for i, x in enumerate(trasladar(a, r, p)) if x) for r in range(p))

    exigir(orden(N, D) == orden(A0, A1) > 0, "polo de (43)")


def comparar_modificacion(W, esperado):
    exigir(W == esperado, "modificación de (42)")


def elegido(S, u, U, V):
    return tuple(sorted((set(S) - {u+i for i in U}) | {u+i for i in V}))


def cambios():
    M, m, ps = 151, 34, (31, 37)
    I = tuple(range(1, M+1))
    S = tuple(x for x in I if any((x-76) % p in (1, p-1) for p in ps))
    locales = {p: datos_locales(S, p, m) for p in ps}
    Dm = precio(triangular(tabla(S, m)), list(map(h, S)))
    w0 = pesos(S)
    anadidos = {u: sum(pesos(S+(u,))) for u in I if u not in S}
    fac = factorial(m)
    Qm = factorial(M-1)//fac
    elige = comparados = quitados = excepciones = distintos = omitidos = 0
    casos = {}
    for B in ((0, 1, 2, 4, 7), (0, 1, 31, 34)):
        admisibles = [p for p in ps if len({x % p for x in B}) == len(B)]
        omitidos += len(ps) - len(admisibles)
        for u in range(1, M-max(B)+1):
            if u in S:
                continue
            den = []
            residuos = []
            for t in partes(B[1:]):
                T = (0,) + t
                U = tuple(i for i in B if u+i in S and i not in T)
                V = tuple(i for i in T if u+i not in S)
                A = elegido(S, u, U, V)
                W = sum(pesos(A))
                P, c = coeficientes(U, V)
                esperado = sum(z*evaluar(P, x-u) for x, z in zip(S, w0))
                esperado += sum(c[j]*anadidos[u+j] for j in V)
                comparar_modificacion(W, esperado)
                elige += 1
                quitados += int(bool(U))
                C = (fac*W).denominator
                den.append(C)
                Y = h(M)*factorial(M-1)*W
                exigir(Y.denominator == 1 and Y.numerator % 2**(len(A)-1) == 0,
                       "potencia de dos de (44)")
                residuos.append(gcd(Qm, Y.numerator))
                for p in admisibles:
                    clave = p, U, V
                    e, k, _, _ = locales[p]
                    if clave not in casos:
                        casos[clave] = numerador(S, p, locales[p], U, V)
                    N, D, raices = casos[clave]
                    if all(k[(u+i) % p] < e for i in V):
                        residuo = reducir(p**e*W, p)
                        exigir(evaluar(D, u) % p and
                               (residuo*evaluar(D, u)-evaluar(N, u)) % p == 0,
                               "reducción de (42)")
                        exigir((u % p in raices) == (residuo == 0), "raíces locales")
                        comparados += 1
                        excepciones += int(not residuo)
                        if residuo:
                            exigir(vp(C, p) == e-m//p, "coste del nodo en (41)")
            exigir(gcd(*den) * lcm(*residuos) == Qm, "divisores de (45)")
            if u == 16 and len(B) == 5:
                perfiles = {tuple(vp(C, p) for p in ps) for C in den}
                exigir(tuple(vp(Dm, p) for p in ps) == (4, 4)
                       and perfiles == {(2, 4), (3, 3), (3, 4)},
                       "orden del máximo de (41)")

            def absoluto(p, x):
                return abs(vp(Dm, p) - vp(x, p))

            antes = prod(p**max(absoluto(p, C) for C in den) for p in ps)
            despues = max(prod(p**absoluto(p, C) for p in ps) for C in den)
            distintos += int(antes > despues)
    exigir(quitados and excepciones and distintos and omitidos == 1, "muestra de (41)")
    return elige, quitados, len(casos), comparados, excepciones, distintos, omitidos


def alterna(A):
    return all((y-x) % 2 for x, y in zip(A, A[1:]))


def insertar():
    M = 11
    I = tuple(range(1, M+1))
    total = 0
    for A in partes(I):
        if not A:
            continue
        extras = [x+1 for x, y in zip(A, A[1:]) if (y-x) % 2 == 0]
        S = sorted(A+tuple(extras))
        exigir(alterna(S) and len(S) <= 2*len(A), "completado alternante")
        pares = sum(alterna(sorted(S+[u, u+1])) for u in range(1, M)
                    if u not in S and u+1 not in S)
        exigir(2*pares >= M-len(S)-2, "pares libres de §8.5")
        total += pares
    return total


def gram(A):
    """Determinantes de momentos por complementos de Schur sucesivos."""
    n = len(A)
    w = list(map(abs, pesos(A)))
    mu = [sum(v*x**i for v, x in zip(w, A)) for i in range(2*n-1)]
    H = [Q(1)]
    G = [[mu[i+j] for i in range(n)] for j in range(n)]
    for k in range(n):
        pivote = G[k][k]
        exigir(pivote > 0, "positividad de (47)")
        H.append(H[-1]*pivote)
        for i in range(k+1, n):
            q = G[i][k]/pivote
            for j in range(k+1, n):
                G[i][j] -= q*G[k][j]
    return mu, H


def cotas(H, p, k, segundo):
    for j in range((k-segundo)//2+1):
        exigir(vp(H[j], p) == -j*(k-j), "clase separada de (50)")
    for j in range(1, (k-segundo)//2):
        exigir(vp(H[j+1]*H[j-1]/H[j]**2, p) == 2, "segunda diferencia de (50)")


def perfil_momentos(A, H, M, p):
    n = len(A)
    k, _ = perfil(A, p, M-1)
    completos = [z == len(range(r or p, M+1, p)) for r, z in enumerate(k)]
    ganancias = sorted(((z-1-2*j, r) for r, z in enumerate(k) for j in range(z)),
                       reverse=True)
    total = unicos = estrictas = 0
    for j in range(1, n+1):
        total += ganancias[j-1][0]
        v = vp(H[j], p)
        exigir(v >= -total, "cota por cortes de (49)")
        estrictas += int(v > -total)
        if (j == n or ganancias[j-1][0] > ganancias[j][0]) and all(
                completos[r] for _, r in ganancias[:j]):
            exigir(v == -total, "vector óptimo único de (49)")
            unicos += 1
    s, t = sorted(k, reverse=True)[:2]
    if s > t and completos[k.index(s)]:
        cotas(H, p, s, t)
    return unicos, estrictas


def divisibilidad(D, beta):
    exigir(prod(b.numerator for b in beta) % (D*D) == 0, "divisibilidad del anexo")


def momentos():
    M = 11
    ps = primos(M)
    total = unicos = estrictas = ocultos = minimos = 0
    for A in partes(tuple(range(1, M+1))):
        if not A or not alterna(A):
            continue
        n = len(A)
        mu, H = gram(A)
        cortes = [Q(0)] * (n+1)
        for T in partes(A):
            cortes[len(T)] += Q(1, prod(abs(x-y) for x in T for y in A if y not in T))
        exigir(cortes == H == H[::-1] and H[1] == abs(sum(pesos(A))), "identidad de (47)")
        beta = [a*c/b**2 for a, b, c in zip(H, H[1:], H[2:])]
        exigir(prod(beta)*H[1]**2 == 1 and all(0 < 4*b <= (M-1)**2 for b in beta),
               "telescopio de (48)")
        D = coste(lagrange(A))
        exigir(D == coste(mu[:n]), "denominador de los momentos")
        divisibilidad(D, beta)
        total += 1
        ocultos += int(D > H[1].denominator)
        for p in ps:
            if p*p > M:
                u, e0 = perfil_momentos(A, H, M, p)
                unicos += u
                estrictas += e0
            e = vp(D, p)
            if not e:
                continue
            j = 1 + next(i for i, t in enumerate(mu) if vp(t, p) == -e)
            v = [vp(x, p) for x in H]
            exigir(2*j <= n and v[j] == -j*e and
                   min(Q(v[i], i) for i in range(1, n//2+1)) == -e,
                   "primer determinante mínimo")
            central = prod(beta[j-1:n-j])
            exigir(central == (H[j-1]/H[j])**2 and vp(central, p) >= 2*e,
                   "producto central del anexo")
            if p*p > M:
                k, _ = perfil(A, p, M-1)
                if any(z == len(range(r or p, M+1, p)) for r, z in enumerate(k)):
                    exigir(e == max(k)-1 and j <= k.count(max(k)), "empates del anexo")
            minimos += 1
    A = (1, 2, 3, 6, 7, 10)
    mu, H = gram(A)
    exigir((mu[:2], [vp(x, 5) for x in H]) ==
           ([Q(4, 189), Q(74, 945)], [0, 0, -2, -2, -2, 0, 0]), "empate en 5")
    M, p = 157, 13
    A = tuple(sorted([2, 3] + list(range(1, M+1, p))))
    exigir(alterna(A) and p*p > M, "ejemplo de (50)")
    _, H = gram(A)
    cotas(H, p, 13, 1)
    beta = [a*c/b**2 for a, b, c in zip(H, H[1:], H[2:])]
    for j in (1, 2, 3):
        bloque = prod(beta[j-1:2*j-1])
        exigir(bloque == H[2*j]*H[j-1]/(H[2*j-1]*H[j]) and vp(bloque, p) == 2*j,
               "producto en bloque de §9")
    exigir(ocultos and estrictas, "muestra de cancelaciones")
    return total, unicos, estrictas, ocultos, minimos, [vp(z, p) for z in H[:7]]


def negativo():
    # Cada mutación debe producir el fallo previsto. La última traslada el valor
    # de la clase separada a un empate con una clase incompleta.
    A = (1, 2, 3, 6, 7, 10)
    _, H = gram(A)
    S = (3, 5, 8, 10, 13, 15)
    W = sum(pesos(S+(9,)))
    exigir(W == Q(2, 525) and not sum(pesos(S)), "reflexión de §8.1")
    beta = [a*c/b**2 for a, b, c in zip(H, H[1:], H[2:])]
    D = coste(lagrange(A))
    divisibilidad(D, beta)
    beta[1] /= 25
    beta[3] /= 25
    _, _, A0, A1 = datos_locales(S, 5, 8)
    comprobar_polo(A0, A1, A0, A1, 5)
    pruebas = [
        ("multiplicidades de (4)", lambda: cota_local([3, 0, 0], 3, 2, 1)),
        ("modificación de (42)", lambda: comparar_modificacion(W, -W)),
        ("polo de (43)", lambda: comprobar_polo(A0, A1, A1, A1, 5)),
        ("divisibilidad del anexo", lambda: divisibilidad(D, beta)),
        ("clase separada de (50)", lambda: cotas(H, 5, 2, 0)),
    ]
    fallos = []
    for causa, prueba in pruebas:
        try:
            prueba()
        except Fallo as error:
            exigir(str(error) == causa, "mutación inesperada")
            fallos.append(causa)
        else:
            raise RuntimeError("no se detectó " + causa)
    raise Fallo(", ".join(fallos))


def principal():
    cli = ArgumentParser()
    cli.add_argument("--self-test", action="store_true")
    if cli.parse_args().self_test:
        negativo()
    print("CONTROL_OK", indices(), ventana(), columnas(), arcos(), periodico(),
          datos_libres(), cambios(), insertar(), momentos())


if __name__ == "__main__":
    try:
        principal()
    except Fallo as error:
        print("VIOLATION:", error)
        raise SystemExit(10) from error
