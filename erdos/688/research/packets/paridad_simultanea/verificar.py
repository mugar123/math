#!/usr/bin/env python3
"""B-360. Menores simultáneos, corrección del grado y ejemplos de obstrucción."""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations
from math import comb, factorial, gcd, isqrt, lcm, prod
from random import Random


class Fallo(ValueError):
    pass


def exigir(condicion, causa):
    if not condicion:
        raise Fallo(causa)


def primos(M):
    return [p for p in range(isqrt(M) + 1, M + 1)
            if all(p % q for q in range(2, isqrt(p) + 1))]


def vp(z, p):
    exigir(z != 0, "valuación en cero")
    v = 0
    while z % p == 0:
        v += 1
        z //= p
    return v


def determinante(A):
    """Eliminación de Bareiss, comprobando cada división."""
    n = len(A)
    if n == 0:
        return 1
    B = [list(fila) for fila in A]
    anterior = signo = 1
    for j in range(n - 1):
        if B[j][j] == 0:
            s = next((t for t in range(j+1, n) if B[t][j]), n)
            if s == n:
                return 0
            B[s], B[j] = B[j], B[s]
            signo *= -1
        pivote = B[j][j]
        for i in range(j+1, n):
            for k in range(j+1, n):
                valor, resto = divmod(B[i][k]*pivote-B[i][j]*B[j][k], anterior)
                exigir(not resto, "división de Bareiss")
                B[i][k] = valor
        anterior = pivote
    return signo*B[-1][-1]


def matriz(S, m):
    return [[comb(x, j) for j in range(m+1)] for x in S]


def con_dato(A, j, h):
    return [fila[:j]+[z]+fila[j+1:] for fila, z in zip(A, h)]


def indice(A):
    if not A:
        return 1
    return gcd(*(determinante([[fila[j] for j in C] for fila in A])
                 for C in combinations(range(len(A[0])), len(A))))


def red(A, h):
    J = indice(A)
    H = indice([fila+[z] for fila, z in zip(A, h)])
    U = [indice(A[:i]+A[i+1:]) for i in range(len(h))]
    exigir(J > 0 and H > 0 and J % H == 0 and all(J % u == 0 for u in U),
           "índices")
    return J, J//H, lcm(*(J//u for u in U))


def ordinario(S, h):
    """Diferencias divididas en la base mónica de Newton."""
    fila = list(map(Fraction, h))
    D = 1
    for j in range(1, len(S)+1):
        D = lcm(D, fila[0].denominator)
        fila = [(y-x)/(S[i+j]-S[i]) for i, (x, y) in enumerate(zip(fila, fila[1:]))]
    return D


def perfil(S, p, m):
    k = [0]*p
    for x in S:
        k[x % p] += 1
    a = max(j for j in range((m+1)//p+1) if sum(max(z, j) for z in k) <= m+1)
    return k, a


def comprobar_grado(M, S, m, p, e, t, comun):
    k, a = perfil(S, p, m)
    q = m//p
    b = max(0, max(k)-1)
    exigir(comun == max(0, b-a), "multiplicador común")
    exigir(max(0, e-q) <= t <= max(0, e-a), "truncación")
    exigir(sum(max(min(z, e), e-t) for z in k) <= m, "multiplicidades")
    delta = comun - max(0, b-q)
    exigir(0 <= t-max(0, e-q) <= delta, "máximo de las correcciones")
    exceso = sum(max(0, z-q) for z in k)
    exigir(not delta or (m % p)+1 < exceso, "resto del grado")
    if p != 2:
        for i, z in enumerate(k):
            L = len(range(i or p, M+1, p))
            exigir(e >= L-1-2*(L-z), "paridad en índices consecutivos")
    return int(delta > 0)


def menores():
    totales = [0, 0, 0, 0]
    for M in range(1, 8):
        for d in range(M+1):
            for S in combinations(range(1, M+1), d):
                h = [(-1)**x for x in S]
                D = ordinario(S, h)
                for m in range(max(d-1, 0), M):
                    _, Dm, Bm = red(matriz(S, m), h)
                    totales[0] += 1
                    for p in primos(M):
                        e, t, c = vp(D, p), vp(Dm, p), vp(Bm, p)
                        totales[1] += 1
                        totales[2] += comprobar_grado(M, S, m, p, e, t, c)
                        totales[3] += int(c > t)
    exigir(all(totales), "muestra de menores")
    return totales


def multiplicar(A, V):
    columnas = list(zip(*V))
    return [[sum(x*y for x, y in zip(fila, col)) for col in columnas] for fila in A]


def comprobar_par(N, H, J, D, ps):
    exigir(N != 0 and H != 0, "par degenerado")
    for p in ps:
        exigir(vp(N, p) == vp(J, p), "índice simultáneo")
        exigir(vp(N, p) - vp(H, p) == vp(D, p), "coste de los signos")


def cuadros():
    azar = Random(360)
    salida = []
    for M, S, m in [(8, (1, 3, 4, 6), 3),
                    (23, (1, 2, 3, 4, 5, 6, 11, 16), 9),
                    (23, (1, 2, 6, 7, 11, 12, 16, 17), 9),
                    (35, (1, 5, 8, 15, 16, 22, 27, 29), 10)]:
        A = matriz(S, m)
        h = [(-1)**x for x in S]
        J, D, B = red(A, h)
        ps = primos(M)
        for _ in range(500):
            V = [[azar.randrange(M) for _ in S] for _ in range(m+1)]
            C = multiplicar(A, V)
            N, H = determinante(C), determinante(con_dato(C, len(S)-1, h))
            if N and H and gcd(N//J, prod(ps)) == gcd(H//(J//D), prod(ps)) == 1:
                break
        comprobar_par(N, H, J, D, ps)
        _, Dc, Bc = red(C, h)
        exigir(all(vp(Bc, p) == vp(B, p) and vp(Dc, p) == vp(D, p) for p in ps),
               "base de la imagen local")
        salida.append((vp(D, ps[0]), vp(B, ps[0])))
    exigir(salida[0] == (0, 1) and [b for _, b in salida[1:3]] == [2, 3],
           "perfiles de B-357")
    return salida


def momentos(S, f):
    pesos = [Fraction(z, prod(x-y for y in S if y != x)) for x, z in zip(S, f)]
    return [sum(v*x**j for x, v in zip(S, pesos)) for j in range(len(S))]


def grado_reducido(S, f, p, e):
    """Newton ordinario convertido a monomios antes de reducir."""
    fila = list(map(Fraction, f))
    coefs = []
    for j in range(1, len(S)+1):
        coefs.append(fila[0]*p**e)
        fila = [(y-x)/(S[i+j]-S[i]) for i, (x, y) in enumerate(zip(fila, fila[1:]))]
    pol = [coefs[-1]]
    for x, c in reversed(list(zip(S[:-1], coefs[:-1]))):
        pol = [a-x*b for a, b in zip([c]+pol, pol+[0])]
    exigir(all(c.denominator % p != 0 for c in pol), "integridad local")
    return max(i for i, c in enumerate(pol) if c.numerator % p)


def comprobar_momento(A, p, e, j, limite):
    primero = next((i for i, x in enumerate(A) if vp(x.denominator, p) == e), None)
    exigir(primero == j and j < limite, "primer momento")


def ampliaciones(M, S, h):
    """Contrasta Lagrange en la ampliación con Newton en los nodos iniciales."""
    coef = []
    fila = list(map(Fraction, h))
    for j in range(1, len(S)+1):
        coef.append(fila[0])
        fila = [(y-x)/(S[i+j]-S[i]) for i, (x, y) in enumerate(zip(fila, fila[1:]))]
    W = {}
    for u in range(1, M+1):
        if u in S:
            continue
        T = S+(u,)
        W[u] = sum(Fraction((-1)**x, prod(x-y for y in T if y != x)) for x in T)
        valor = coef[-1]
        for x, c in reversed(list(zip(S[:-1], coef[:-1]))):
            valor = c+(u-x)*valor
        exigir(W[u]*prod(u-x for x in S) == (-1)**u-valor, "nodo de Newton")
    return W


def comprobar_nodo(k, e, W, p):
    raices, unidades = set(), set()
    for u, valor in W.items():
        r = u % p
        exponente = vp(valor.denominator, p)
        exigir(exponente <= max(e, k[r]), "exceso en un nodo")
        if k[r] < e:
            (raices if exponente < e else unidades).add(r)
    exigir(raices.isdisjoint(unidades), "reducción por restos")
    exigir(not e or len(raices) < sum(max(0, z-e) for z in k), "raíces excepcionales")
    return len(raices)


def contraste_momentos():
    cuenta = nodos_extra = excepciones = 0
    azar = Random(31)
    for M in range(3, 10):
        for d in range(1, M+1):
            for S in combinations(range(1, M+1), d):
                h = [(-1)**x for x in S]
                A = momentos(S, h)
                D = ordinario(S, h)
                W = ampliaciones(M, S, h)
                objetivos = []
                for p in primos(M):
                    e = vp(D, p)
                    k, _ = perfil(S, p, M-1)
                    excepciones += comprobar_nodo(k, e, W, p)
                    nodos_extra += len(W)
                    if e:
                        j = d-1-grado_reducido(S, h, p, e)
                        comprobar_momento(A, p, e, j, sum(max(0, z-e) for z in k))
                        objetivos.append((p, e))
                        cuenta += 1
                for _ in range(500):
                    valor = sum(azar.randrange(M)*a for a in A)
                    if all(vp(valor.denominator, p) == e for p, e in objetivos):
                        break
                else:
                    raise RuntimeError("no se halló un polinomio simultáneo")
                for m in range(d-1, M):
                    C = (factorial(m)*valor).denominator
                    exigir(all(vp(C, p) == max(0, e-m//p) for p, e in objetivos),
                           "factorial y momentos")
    S = (3, 5, 8, 10, 13, 15)
    h = [(-1)**x for x in S]
    A = momentos(S, h)
    exigir(A[:2] == [0, Fraction(2, 525)] and vp(red(matriz(S, 8), h)[1], 5) == 1,
           "reflexión")
    exigir(ampliaciones(17, S, h)[9] == Fraction(2, 525), "centro de la reflexión")
    exigir(excepciones > 0, "muestra de raíces")
    return cuenta, nodos_extra, excepciones


def polinomio(nodos):
    A = [1]
    for x in nodos:
        A = [a-x*b for a, b in zip([0]+A, A+[0])]
    return A


def cociente(U, V):
    """Parte polinómica en la identidad de modificación."""
    A, B = polinomio(U), polinomio(V)
    Q = []
    while len(A) >= len(B):
        c = A[-1]
        Q.append(c)
        for i, b in enumerate(reversed(B), 1):
            A[-i] -= c*b
        exigir(A.pop() == 0, "división mónica")
    return Q[::-1]


def comprobar_cambio(S, u, U, V, W, A):
    Q = cociente(U, V)
    valor = sum(Fraction((-1)**x*sum(c*(x-u)**i for i, c in enumerate(Q)),
                         prod(x-y for y in S if y != x)) for x in S)
    for j in V:
        c = Fraction(prod(j-i for i in U), prod(j-i for i in V if i != j))
        valor += c*W[u+j]
    exigir(valor == A, "cambio de nodos")


def cambios():
    total = borrados = raices = 0
    casos = [
        (95, 31, (1, 4), (0, 1, 2, 3)),
        (180, 43, (1, 3), (0, 2, 45, 70)),
        (180, 43, (1, 3), (0, 2, 46, 70)),
    ]
    descartados = 0
    for M, p, clases, B in casos:
        if len({x % p for x in B}) != len(B):
            descartados += 1
            continue
        S = tuple(x for x in range(1, M+1) if x % p in clases)
        h = [(-1)**x for x in S]
        W = ampliaciones(M, S, h)
        e = vp(ordinario(S, h), p)
        k, _ = perfil(S, p, M-1)
        grado = sum(max(0, z-e) for z in k)
        exigir(e and grado, "polos")
        fallos = {}
        for u in W:
            if u+max(B) > M:
                continue
            for t in range(len(B)):
                for resto in combinations(B[1:], t):
                    T = (0,)+resto
                    U = tuple(i for i in B if i not in T and u+i in S)
                    V = tuple(i for i in T if u+i not in S)
                    A = sorted((set(S)-{u+i for i in U}) | {u+i for i in V})
                    valor = sum(Fraction((-1)**x, prod(x-y for y in A if y != x))
                                for x in A)
                    comprobar_cambio(S, u, U, V, W, valor)
                    total += 1
                    borrados += int(bool(U))
                    if all(k[(u+i) % p] < e for i in V) and vp(valor.denominator, p) != e:
                        fallos.setdefault((U, V), set()).add(u % p)
        for (U, V), malos in fallos.items():
            exigir(len(malos) <= grado*len(V)+max(0, len(U)-len(V)),
                   "ceros de los polos trasladados")
            raices += len(malos)
    exigir(descartados == 1 and borrados and raices, "muestra de modificaciones")
    return total, borrados, raices


def binomiales():
    cuenta = 0
    for M in range(1, 10):
        I = list(range(1, M+1))
        for d in range(M+1):
            for S in combinations(I, d):
                F = [prod(x-y for y in I if y not in S) for x in I]
                Y = sum(comb(M-1, i)*v for i, v in enumerate(F))
                W = sum(Fraction((-1)**x, prod(x-y for y in S if y != x)) for x in S)
                exigir(Y == (-1)**M*factorial(M-1)*W, "suma de binomiales")
                if d:
                    exigir(Y % (2**(d-1)) == 0, "traslación unitaria")
                for m in range(max(0, d-1), M):
                    Q = factorial(M-1)//factorial(m)
                    exigir(Q//gcd(Q, Y) == (factorial(m)*W).denominator,
                           "denominador de la suma")
                    cuenta += 1
    return cuenta


def determinantes_positivos():
    M = 10
    alternantes = menores = 0
    for d in range(1, M+1):
        for S in combinations(range(1, M+1), d):
            if any((x-y) % 2 == 0 for x, y in zip(S, S[1:])):
                continue
            alternantes += 1
            base = factorial(M-1)
            pesos = [base//abs(prod(x-y for y in S if y != x)) for x in S]
            momentos = [sum(w*x**j for x, w in zip(S, pesos)) for j in range(2*d-1)]
            H = []
            for j in range(d+1):
                m = [[momentos[r+s] for r in range(j)] for s in range(j)]
                cruce = sum(Fraction(1, prod(abs(x-y) for x in T for y in S if y not in T))
                            for T in combinations(S, j))
                exigir(cruce > 0 and determinante(m) == cruce*base**j, "menores positivos")
                H.append(cruce)
                menores += 1
            W = sum(Fraction((-1)**x, prod(x-y for y in S if y != x)) for x in S)
            exigir(H == H[::-1] and H[1] == abs(W), "alternancia")
            beta = [H[j+1]*H[j-1]/H[j]**2 for j in range(1, d)]
            exigir(all(0 < 4*b <= (M-1)**2 for b in beta)
                   and prod(beta)*H[1]**2 == 1, "cocientes de momentos")
    return alternantes, menores


def clase_separada():
    registros = []
    for M, p in ((80, 11), (239, 17)):
        S = sorted([2, 3, *range(1, M+1, p)])
        k, k2 = sorted(perfil(S, p, M-1)[0], reverse=True)[:2]
        grado = (k-k2)//2
        divisores = [abs(prod(x-y for y in S if y != x)) for x in S]
        base = lcm(*divisores)
        momentos = [sum((base//b)*x**j for x, b in zip(S, divisores))
                    for j in range(2*grado-1)]
        valores = []
        for j in range(grado+1):
            H = determinante([[momentos[r+s] for r in range(j)] for s in range(j)])
            v = vp(H, p)-j*vp(base, p)
            exigir(v == -j*(k-j), "clase separada")
            valores.append(v)
        exigir(all(c-2*b+a == 2 for a, b, c in zip(valores, valores[1:], valores[2:])),
               "segunda diferencia")
        registros.append((p, valores))
    return registros


def exigir_incompatibilidad(valores, p, q):
    exigir(all(z % p == 0 for z in valores) or all(z % q == 0 for z in valores),
           "completar con nodos")


def nodos():
    M, m, p, q = 18, 9, 5, 11
    I = set(range(1, M+1))
    objetivo = set(range(2, M+1, p))
    S = {x for x in I if x % q in {z % q for z in objetivo}} - objetivo
    exigir(S == {1, 6, 13, 18}, "construcción de dos primos")
    libres = sorted(I-S)
    base = prod(factorial(i) for i in range(m+1))

    def valor(U):
        n = prod(y-x for x, y in combinations(U, 2))
        d, resto = divmod(n, base)
        exigir(d > 0 and not resto, "determinante de Vandermonde")
        return d

    totales = []
    for extra in (0, 1):
        registros = []
        for T in combinations(libres, m+1+extra-len(S)):
            U = sorted(S.union(T))
            if extra:
                terminos = [(-1)**(x+i)*valor(U[:i]+U[i+1:])
                            for i, x in enumerate(U) if x in S]
            else:
                terminos = [valor(U)]
            exigir_incompatibilidad(terminos, p, q)
            registros.append(sum(terminos))
        exigir(gcd(p*q, *registros) == 1, "mínimos separados")
        totales.append((len(registros), sum(z % p != 0 for z in registros),
                        sum(z % q != 0 for z in registros)))
    return totales


def periodico():
    M, P, s, u, m = 89, 16, 24, 17, 44
    K = (M+P-1)//P
    t = pow(u, -1, s)
    S = tuple(x for x in range(1, M+1) if 1 <= (x*t) % s <= 2*K)
    exigir(len(S) == m+1, "caso cuadrado")
    h = [(-1)**x for x in S]
    D = ordinario(S, h)
    A = matriz(S, m)
    J = abs(determinante(A))
    Dm = J//gcd(J, *(determinante(con_dato(A, j, h)) for j in range(m+1)))
    salida = []
    for p in (17, 41):
        exigir(p % s == u, "paso modular")
        R = [c for c in range(1, p+1) if 1 <= c*t % s <= K]
        exigir(all(x in S for c in R for x in range(c, M+1, p)), "clases completas")
        e, v = vp(D, p), vp(Dm, p)
        k, a = perfil(S, p, m)
        comprobar_grado(M, S, m, p, e, v, max(k)-1-a)
        exigir((p-len(R))*v >= p*e-m, "precio de las clases simultáneas")
        salida.append((p, len(R), e, v, v-max(0, e-m//p)))
    exigir(all(fila[-1] > 0 for fila in salida), "dos correcciones positivas")
    return salida


def comprobar_altura(M, d, N, H):
    factor = gcd(N, H)
    exigir(factor > 0 and abs(H)//factor > 2**(M*d//8), "denominador exterior")
    exigir(factor < 2**(6*d*d), "cancelación de los menores")
    exigir(0 < abs(N) <= abs(H) * 2**(3*d*d) and abs(H) <= abs(N)*2**(3*d*d),
           "cociente real")


def pares_altura():
    azar = Random(266)
    for M in (128, 256, 512):
        d, s, r = M.bit_length()-1, M//2, M//4
        S = tuple(range(s, s+d))
        h = [(-1)**x for x in S]
        L = matriz(S, d-1)
        exigir(determinante(L) == 1, "base consecutiva")
        ps = primos(M)
        for _ in range(500):
            U = [[azar.randrange(M) for _ in S] for _ in S]
            C = multiplicar(L, U)
            for x, fila in zip(S, C):
                for j in range(d-1):
                    fila[j] += comb(x, r+j)
            N, H = determinante(C), determinante(con_dato(C, d-1, h))
            if gcd(N*H, prod(ps)) == 1:
                break
        comprobar_par(N, H, 1, 1, ps)
        yield M, d, N, H


def alturas():
    salida = []
    for M, d, N, H in pares_altura():
        comprobar_altura(M, d, N, H)
        salida.append((M, abs(N).bit_length(), abs(H).bit_length(),
                       gcd(N, H).bit_length(), (abs(H)//gcd(N, H)).bit_length()))
    return salida


def arcos():
    cuenta = 0
    for M, P in ((83, 25), (257, 53), (587, 103)):
        ps = [p for p in primos(M) if P < p <= 2*P]
        for i in range(M):
            # Longitud al cuadrado por P² para el centro i/M.
            b, s, u = min((s*s+(i*s-M*u)**2, s, u)
                          for s in range(1, P) for u in [(2*i*s+M)//(2*M)])
            exigir(b < P*P and gcd(s, u) == 1, "vector primitivo")
            for p in ps:
                h = (2*i*p+M)//(2*M)
                if h == 0 or h == p or abs(i*p-h*M) > p:
                    continue
                j = p*u-s*h
                exigir(j != 0 and gcd(j, s) == 1 and j*j*M*M <= 9*P*P*b,
                       "índice de recta")
                exigir(h == -j*pow(s, -1, p) % p, "inverso corto")
                cuenta += 1
    exigir(cuenta > 0, "muestra de arcos")
    return cuenta


def negativo():
    S = (1, 4, 7)
    m, p = 3, 3
    h = [(-1)**x for x in S]
    J, Dm, Bm = red(matriz(S, m), h)
    e = vp(ordinario(S, h), p)
    M, d, N, H = next(pares_altura())
    comprobar_altura(M, d, N, H)
    simetrico = (3, 5, 8, 10, 13, 15)
    A = momentos(simetrico, [(-1)**x for x in simetrico])
    k, _ = perfil(S, p, m)
    W = ampliaciones(7, S, h)
    pruebas = [
        ("cambio de nodos", lambda: comprobar_cambio(S, 2, (), (0,), W, W[2]+1)),
        ("exceso en un nodo", lambda: comprobar_nodo(k, e, {2: Fraction(1, p**(e+1))}, p)),
        ("primer momento", lambda: comprobar_momento(A, 5, 2, 0, 2)),
        ("completar con nodos", lambda: exigir_incompatibilidad([5, 11], 5, 11)),
        ("multiplicidades", lambda: comprobar_grado(7, S, m, p, e,
                                                     max(0, e-m//p), vp(Bm, p))),
        ("coste de los signos", lambda: comprobar_par(J, J//Dm*p, J, Dm, [p])),
        ("denominador exterior", lambda: comprobar_altura(M, d, N, N)),
    ]
    fallos = []
    for causa, ensayo in pruebas:
        try:
            ensayo()
        except Fallo as error:
            exigir(str(error) == causa, "control inesperado")
            fallos.append(causa)
        else:
            raise RuntimeError("no se detectó " + causa)
    raise Fallo(", ".join(fallos))


def principal():
    cli = ArgumentParser()
    cli.add_argument("--self-test", action="store_true")
    if cli.parse_args().self_test:
        negativo()
    print("CONTROL_OK", menores(), cuadros(), nodos(), periodico(), alturas(), arcos(),
          contraste_momentos(), cambios(), binomiales(), determinantes_positivos(),
          clase_separada())


if __name__ == "__main__":
    try:
        principal()
    except Fallo as exc:
        print("VIOLATION:", exc)
        raise SystemExit(10) from exc
