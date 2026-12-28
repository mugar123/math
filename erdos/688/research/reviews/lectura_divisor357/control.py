#!/usr/bin/env python3
"""B-357. Índices enteros por menores, diferencias divididas y uniones por máscaras."""
from argparse import ArgumentParser
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import factorial, gcd, isqrt, lcm, prod


class Fallo(ValueError):
    pass


def exigir(condicion, causa):
    if not condicion:
        raise Fallo(causa)


def vp(n, p):
    exigir(n > 0, "valuación de entero no positivo")
    j = 0
    while n % p == 0:
        n //= p
        j += 1
    return j


def primos(M):
    return [p for p in range(2, M + 1) if all(p % i for i in range(2, isqrt(p) + 1))]


def partes(I):
    for d in range(len(I) + 1):
        yield from combinations(I, d)


def datos(M, x):
    return (-1)**x, int(2*x > M)


def denominador(S, valores):
    """Newton en los propios nodos. La base mónica conserva el denominador."""
    fila = list(map(Fraction, valores))
    D = 1
    for i in range(len(S)):
        D = lcm(D, fila[0].denominator)
        fila = [(b-a)/(S[j+i+1]-S[j]) for j, (a, b) in enumerate(zip(fila, fila[1:]))]
    return D


def enteros(M, S):
    T = [x for x in range(1, M+1) if x not in S]
    N = gcd(*(prod(z-x for x in T) for z in range(-len(T)-1, 0)))
    V = [prod(abs(x-y) for y in S if y != x) for x in S]
    B = lcm(*V)
    N2 = gcd(*(factorial(x-1)*factorial(M-x)//v for x, v in zip(S, V)))
    exigir(N == (N2 if S else factorial(M)) and factorial(len(T)) % N == 0, "(6) y (7)")
    cociente, resto = divmod(factorial(M), N*B)
    exigir(resto == 0 and lcm(*range(1, M+1)) % cociente == 0, "(20)")
    D = tuple(denominador(S, [datos(M, x)[j] for x in S]) for j in (0, 1))
    exigir(all(B % z == 0 for z in D), "Lagrange")
    return N, B, D


@lru_cache(maxsize=40000)
def determinante(U):
    """Determinante de las evaluaciones de binomiales en U ordenado."""
    n = prod(y-x for x, y in combinations(U, 2))
    q, r = divmod(n, prod(factorial(i) for i in range(len(U))))
    exigir(q > 0 and r == 0, "Vandermonde")
    return q


def completar(S, m, inicio, extra):
    # Las filas de m+1 enteros consecutivos generan el módulo de filas.
    libres = [x for x in range(inicio, inicio+m+1) if x not in S]
    for C in combinations(libres, m+1-len(S)+extra):
        yield tuple(sorted(S+C))


@lru_cache(maxsize=20000)
def indice(S, m, inicio):
    return gcd(*(determinante(U) for U in completar(S, m, inicio, 0)))


def red(M, S, m, inicio=1):
    """Órdenes en Z^S / imagen. Devuelve cada dato unitario y ambos datos fijos."""
    J = indice(S, m, inicio)
    unidades = []
    for i in range(len(S)):
        I = indice(S[:i]+S[i+1:], m, inicio)
        exigir(J % I == 0, "índice de una proyección")
        unidades.append(J//I)
    divisores = [J, J]
    for U in completar(S, m, inicio, 1):
        sumas = [0, 0]
        for i, x in enumerate(U):
            if x in S:
                cofactor = (-1)**i * determinante(U[:i]+U[i+1:])
                for j, z in enumerate(datos(M, x)):
                    sumas[j] += z * cofactor
        divisores = [gcd(g, z) for g, z in zip(divisores, sumas)]
    return unidades, tuple(J//g for g in divisores)


def perfil(M, S, p):
    k = [sum(x % p == r for x in S) for r in range(p)]
    L = [(M + (p-r) % p)//p for r in range(p)]
    return k, L, min(a-b for a, b in zip(L, k))


def verificar_unidades(p, S, m, k, unidades):
    h = max(i for i in range(1+(m+1)//p) if sum(max(t, i) for t in k) <= m+1)
    exigir((m+1-len(S))//p <= h <= (m+1)//p, "(14)")
    ocupacion = [max(j, h) for j in k]
    pares = sum(j*(j-1)//2 for j in ocupacion) + h*(m+1-sum(ocupacion))
    exigir(vp(indice(S, m, 1), p) == pares-sum(j//p for j in range(m+1)), "índice mínimo")
    real = [vp(z, p) for z in unidades]
    exigir(real == [max(0, k[x % p]-1-h) for x in S], "(12) por nodo")
    return h


def verificar_dato(L, g, R):
    exigir(R >= L-1-2*g, "(11)")


def analizar(M, S, P):
    N, B, D = enteros(M, S)
    perfiles = {p: perfil(M, S, p) for p in P}
    for p, (k, L, g) in perfiles.items():
        exigir(vp(N, p) == g and vp(B, p) == max(0, max(k)-1), "(5) y (8)")
        clases = [tuple(x for x in S if x % p == r) for r in range(p)]
        for j, z in enumerate(D):
            e = vp(z, p)
            exigir(e == max(vp(denominador(C, [datos(M, x)[j] for x in C]), p)
                            for C in clases), "interpolación local")
            exigir(e <= M//p-g and p*(e+2) >= M-2*p*g, "(15) y (16) ordinarias")
            if p > 2:
                for a, b in zip(L, k):
                    verificar_dato(a, a-b, e)
    anterior, previos = B, D
    cuenta = 0
    for m in range(max(0, len(S)-1), M):
        U, G = red(M, S, m)
        Bm = lcm(*U)
        exigir(anterior % Bm == 0 and all(Bm % z == 0 and w % z == 0
                                         for w, z in zip(previos, G)), "ideales")
        anterior, previos = Bm, G
        for p, (k, L, g) in perfiles.items():
            cuenta += 1
            h = verificar_unidades(p, S, m, k, U)
            K, d = M//p, len(S)
            exigir(vp(Bm, p) <= max(0, K-g-(m+1-d)//p), "(15) superior")
            # Extremo abierto lambda -> (m+1)/M, con el grado todavía igual a m.
            exigir(p*M*vp(Bm, p) <= (M-m-1)*(M-p*g)+M*(d+p), "(16) superior")
            for z, w in zip(D, G):
                e, t = vp(z, p), vp(w, p)
                exigir(e-m//p <= t <= max(0, e-h), "dato y grado sobrante")
                exigir(sum(max(min(a, e), e-t) for a in k) <= m, "multiplicidades del dato")
                if p > 2:
                    for a, b in zip(L, k):
                        verificar_dato(a, a-b, t+m//p)
                    exigir(t >= K-1-2*g-m//p, "(15) inferior")
                    exigir(p*(t+2) >= M-m-2*p*g, "(16) inferior")
    exigir(anterior == 1, "grado completo")
    return (len(S), N, D), cuenta


def uniones(M, P, tabla):
    mascaras = {p: [sum(1 << (x-1) for x in range(1, M+1) if x % p == r)
                    for r in range(p)] for p in P}
    for A in partes(P):
        posibles = {0}
        for p in A:
            posibles = {u | v for u in posibles for v in mascaras[p]}
        minimo = min(x.bit_count() for x in posibles)
        fijo = min(d+sum(vp(N, p) for p in A) for d, N, D in tabla)
        exigir(fijo == minimo, "(2)")
        for i in (0, 1):
            valor = min(d+sum(max(0, M//p-1-vp(D[i], p)) for p in A)
                        for d, N, D in tabla)
            exigir(minimo-len(A) <= valor <= minimo, "(3)")


def grados_modulares():
    """Grado mínimo por diferencias sobre F_p tras cada posible borrado."""
    total = 0
    for p in (3, 5, 7, 11, 13):
        inversos = [0]+[pow(i, -1, p) for i in range(1, p)]
        for L in range(1, p+1):
            for T in partes(range(L)):
                filas = [[(-1)**t for t in T]]
                filas.extend([int(t >= corte) for t in T] for corte in sorted({L//2, (L+1)//2}))
                for fila in filas:
                    grado = -1
                    for i in range(len(T)):
                        if fila[0] % p:
                            grado = i
                        fila = [(b-a)*inversos[T[j+i+1]-T[j]] % p
                                for j, (a, b) in enumerate(zip(fila, fila[1:]))]
                    verificar_dato(L, L-len(T), max(0, grado))
                    total += 1
    return total


def energia(M, S):
    P = primos(isqrt(M))
    F = sorted(Fraction(j, p) for p in P for j in range(1, p))
    if F:
        exigir(all(M*(b-a) >= 1 for a, b in zip(F, F[1:]+[F[0]+1])), "separación")
    d = len(S)
    c = [M*int(x in S)-d for x in range(1, M+1)]
    E = 0
    for p in P:
        k, L, _ = perfil(M, S, p)
        valor = p*sum((M*j-d*l)**2 for j, l in zip(k, L))
        pares = sum(a*b*(p*((i-j) % p == 0)-1)
                    for i, a in enumerate(c) for j, b in enumerate(c))
        exigir(pares == valor, "(22) ortogonalidad")
        E += valor
    exigir(E <= 13*M*M*d*(M-d), "(22) cota en la muestra")


def ejemplos():
    exigir(enteros(3, (1, 3))[2] == (1, 2), "primo par")
    exigir(vp(enteros(9, ())[0], 3) == 4 != 9//3, "cuadrado")
    exigir(vp(enteros(10, (1, 10))[1], 3) == 2, "distancia cuadrada")
    exigir(enteros(8, (1, 4))[2] == (3, 1), "desfase")
    for j, S in enumerate(((1, 6, 16, 21), (1, 6, 11, 21))):
        exigir(vp(enteros(21, S)[2][j], 5) == 2, "coste de un borrado")
    for j, S in enumerate(((1, 3, 4, 6), (1, 2, 7, 8))):
        U, G = red(8, S, 3)
        exigir(red(8, S, 3, -3) == (U, G), "otra base")
        exigir(vp(enteros(8, S)[2][j], 3) == vp(lcm(*U), 3) == 1
               and vp(G[j], 3) == 0, "cancelación")
    costes = []
    for S in ((1, 2, 3, 4, 5, 6, 11, 16), (1, 2, 6, 7, 11, 12, 16, 17)):
        U, G = red(23, S, 9)
        exigir(red(23, S, 9, -9) == (U, G), "segundo tramo de interpolación")
        verificar_unidades(5, S, 9, perfil(23, S, 5)[0], U)
        costes.append(vp(lcm(*U), 5))
    exigir(costes == [2, 3], "perfiles de §7")
    for M, S, p, m, coste in ((23, (1, 12, 23), 11, 11, 2),
                               (42, tuple(7*i+r for i in range(6) for r in (1, 2, 3)), 7, 17, 5)):
        U, G = red(M, S, m)
        exigir(all(vp(z, p) == coste for z in (*G, lcm(*U))), "correcciones de (16)")
    for S, m, h in (((5, 10, 15, 20), 14, 2),
                    ((1, 6, 11, 16, 21), 14, 2),
                    ((1, 3, 6, 8, 11, 13, 16, 18, 21, 23), 19, 3)):
        U, G = red(24, S, m)
        exigir(verificar_unidades(5, S, m, perfil(24, S, 5)[0], U) == h, "altura")
        longitud = len(range(S[0], 25, 5))
        exigir(all(vp(z, 5) == longitud-1-h for z in G), "coste sobre la clase completa")
    for n in range(2, 30):
        M = n*n
        S = set(range(1, n+1)) | set(range(n, M+1, n))
        B = lcm(*(prod(abs(x-y) for y in S if y != x) for x in S))
        exigir(B % lcm(*range(1, M)) == 0, "distancias del cuadrado")
    for M in (25, 36, 64, 121, 225):
        energia(M, {x for x in range(1, M+1) if x % 11 in (0, 1) or x % 7 == 2})
    return costes


def filas():
    lo = sum(Fraction(1, factorial(i)) for i in range(17))
    hi = lo + Fraction(18, 17*factorial(17))
    exigir(Fraction("0.5819767") < 1/(hi-1) < 1/(lo-1) < Fraction("0.5819768")
           and 1/lo < Fraction(3, 8) < Fraction(2, 5) < Fraction(3, 7), "umbral")
    n = 19**3
    P = [p for p in primos(n) if p**3 > n]
    salida = []
    for comun in (True, False):
        restos = {p: 1 if comun else (17*(n//p)+(p % 11)**3) % p for p in P}
        visitas = [0]*(n+1)
        W = cobro = cruces = 0
        for p in reversed(P):
            x0 = restos[p] or p
            X = range(x0, n+1, p)
            M = len(X)
            W += sum(visitas[x] > 0 for x in X)
            if p**8 > n**3 and p**5 <= n**2:
                Q = [q for q in primos(M) if q**4 > M**3]
                exigir(Q and min(Q) > p, "orden de las filas")
                indices = set()
                for q in Q:
                    r = 1+(restos[q]-x0)*pow(p, -1, q) % q
                    I = set(range(r, M+1, q))
                    exigir(I == {i for i, x in enumerate(X, 1) if x % q == restos[q]}, "índices")
                    indices.update(I)
                    cruces += len(I)
                cobro += len(indices)
            for x in X:
                visitas[x] += 1
        exigir(cobro <= W == sum(max(0, z-1) for z in visitas), "(19) exceso")
        exigir(n+W-sum(visitas) == visitas[1:].count(0), "huecos")
        exigir(0 < cobro <= cruces and (not comun or cobro < cruces), "multiplicidad")
        salida.append((cobro, cruces, W))
    return salida


def negativo():
    S = (1, 2, 6, 7, 11, 12, 16, 17)
    U, _ = red(23, S, 9)
    U[0] //= 5
    v = vp(enteros(21, (1, 6, 16, 21))[2][0], 5)
    pruebas = [("(11)", lambda: verificar_dato(5, 1, v-1)),
               ("(12) por nodo", lambda: verificar_unidades(5, S, 9, perfil(23, S, 5)[0], U))]
    for causa, ensayo in pruebas:
        try:
            ensayo()
        except Fallo as error:
            if str(error) != causa:
                raise
        else:
            raise RuntimeError("Mutación aceptada en " + causa)
    raise Fallo("se detectaron los exponentes alterados de (11) y (12) por nodo")


def principal():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--self-test", action="store_true")
    if cli.parse_args().self_test:
        negativo()
    conjuntos = grados = familias = 0
    for M in range(1, 11):
        P = [p for p in primos(M) if p*p > M]
        tabla = []
        for S in partes(range(1, M+1)):
            fila, cuenta = analizar(M, S, P)
            energia(M, S)
            tabla.append(fila)
            grados += cuenta
        uniones(M, P, tabla)
        conjuntos += len(tabla)
        familias += 2**len(P)
    print("CONTROL_OK", conjuntos, grados, familias, grados_modulares(), ejemplos(), filas())


if __name__ == "__main__":
    try:
        principal()
    except Fallo as error:
        print("VIOLATION:", error)
        raise SystemExit(10) from error
