#!/usr/bin/env python3
"""B-366. Controles exactos de las dos colas, los modelos y los márgenes."""

from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import ceil, factorial, gcd, isqrt, lcm, prod


class Fallo(ValueError):
    """Una identidad o una cota del ensayo no se cumple."""


def exigir(condicion, motivo):
    if not condicion:
        raise Fallo(motivo)


@lru_cache(maxsize=None)
def primos(m):
    return tuple(p for p in range(2, m + 1)
                 if all(p % j for j in range(2, isqrt(p) + 1)))


def partes(lista):
    for k in range(len(lista) + 1):
        for x in combinations(lista, k):
            yield frozenset(x)


def minimo_clase(T, p):
    ocupacion = [0] * p
    for x in T:
        ocupacion[x % p] += 1
    return min(ocupacion)


def dualidad(error=None):
    """Dos minimizaciones distintas. El coste se compara en producto."""
    nt = nz = estrictos = 0
    for m in range(2, 12):
        sitios = range(1, m + 1)
        P = primos(m)
        cotas = [factorial(m) + 1] * (m + 1)
        por_sitios, por_clases, divisor = (cotas.copy() for _ in range(3))
        defecto = factorial(m) // prod(p ** (m // p) for p in P)
        for T in partes(sitios):
            nt += 1
            r = len(T)
            N = gcd(*(prod(z - x for x in T) for z in range(r + 1)))
            D = prod(p ** minimo_clase(T, p) for p in P)
            exigir(N > 0 and factorial(r) % N == 0, "factorial")
            exigir(N % D == 0 and defecto % (N // D) == 0, "potencias")
            estrictos += D < N
            if error == "potencias":
                exigir(D == N, "potencias")
            por_sitios[r] = min(por_sitios[r], D)
            divisor[r] = min(divisor[r], N)
        for z in product(*(range(p) for p in P)):
            nz += 1
            radicales = sorted(prod(p for p, a in zip(P, z) if x % p == a)
                                for x in sitios)
            for d in range(1, m + 1):
                if all(d % (p*p) != 0 for p in P):
                    cuenta = sum(r % d == 0 for r in radicales)
                    exigir(m // d <= cuenta <= (m+d-1) // d, "restos")
            d = 1
            for k in range(m + 1):
                por_clases[k] = min(por_clases[k], d)
                if k < m:
                    d *= radicales[k]
        exigir(por_clases == por_sitios, "mínimos")
        exigir(all(d <= N <= defecto*d for d, N in zip(por_clases, divisor)), "cotas")
    exigir(estrictos > 0, "potencias")
    return nt, nz, estrictos


@lru_cache(maxsize=None)
def aritmetica(n):
    P = [p for p in primos(n) if n % p == 0]
    mu = 0 if any(n % (p*p) == 0 for p in P) else (-1)**len(P)
    phi = sum(gcd(j, n) == 1 for j in range(1, n+1))
    return mu, phi


def criba(error=None):
    """Cuadrados de Selberg con los divisores de d excluidos."""
    ensayos = 0
    for m in (35, 81, 225, 625):
        P = primos(m)
        sitios = range(1, m+1)
        for z in (0, -m*m+7, m**3+1234):
            r = [prod(p for p in P if (x-z) % p == 0) for x in sitios]
            for d in range(1, isqrt(m)+1):
                mu, phi = aritmetica(d)
                if not mu:
                    continue
                ensayos += 1
                Z = isqrt(m//d)
                J = [j for j in range(1, Z+1) if gcd(j, d) == 1 and aritmetica(j)[0]]
                G = sum(Q(1, aritmetica(j)[1]) for j in J)
                exigir(G*d >= phi*sum(Q(1, j) for j in range(1, Z+1)), "armónica")
                y = {j: Q(*aritmetica(j))/G for j in J}
                b = {j: j*sum(aritmetica(k//j)[0]*y[k] for k in J if k % j == 0)
                     for j in J}
                if error == "cuadrado" and 2 in b:
                    b[2] *= -1
                exigir(b[1] == 1, "unidad")
                media = sum(b[j]*b[k]/lcm(j, k) for j in J for k in J)
                exigir(media == 1/G, "cuadrado")
                masa = sum(sum(b[j] for j in J if v % j == 0)**2
                           for v in r if v % d == 0)
                cota = sum(abs(v) for v in b.values())**2
                exigir(r.count(d) <= masa and abs(masa - m*media/d) <= cota, "criba")
    return ensayos


def nucleo(error=None):
    """Ortogonalidad, descomposición por divisores y polinomio de (20a)."""
    Z, D = 15, 9
    J = [j for j in range(1, Z+1) if aritmetica(j)[0]]
    A = [j for j in J if j <= D]
    P = primos(Z)
    W = independiente(P)

    def U(j, d):
        return prod(1-p for p in P if j % p == d % p == 0)

    def K(a, b):
        return sum(Q(U(j, a)*U(j, b), aritmetica(j)[1]) for j in J)

    for a, b in product(A, repeat=2):
        g = gcd(a, b)
        r = (a*b)//g**2
        suma = sum(Q(aritmetica(d)[1]*aritmetica(e)[0], aritmetica(j)[1])
                   for d in J if g % d == 0 for e in J if r % e == 0
                   for j in J if d*e*j <= Z and gcd(j, g*r) == 1)
        exigir(suma == K(a, b), "descomposición")
    coef = {a: Q(D+1-a, aritmetica(a)[1]) for a in A}
    norma = sum(w*sum(coef[a]*K(a, prod(S)) for a in A)**2 for S, w in W.items())
    exigir(norma == sum(coef[a]*coef[b]*K(a, b) for a, b in product(A, repeat=2)),
           "ortogonalidad")
    pol = [Q(0)]*8
    c = [Q(2), -Q(8, 3), Q(32, 15)]
    if error == "núcleo":
        c[1] *= -1
    for i, j in product(range(3), repeat=2):
        k = i+j
        pol[k+2] += c[i]*c[j]/(2*(k+2))
        pol[k+3] += c[i]*c[j]*(Q(1, k+3)-Q(1, k+2)+Q(4, (3+2*i)*(3+2*j)))
    exigir(pol == [0, 0, 1, -Q(2, 3), 0, Q(1328, 1575), -Q(512, 945),
                   Q(8704, 33075)], "núcleo")
    exigir(pol[5]+pol[7]/16 < 1 and c[2]*Q(2, 7) == Q(64, 105), "polinomio")
    return len(A)**2, len(W)


def franjas(error=None):
    """Partición exacta de cada producto y lectura en los índices de (40)."""
    total = 0
    for m in (50, 81, 200):
        P = primos(m)
        for corte in (2, 3, 5):
            bajos = [p for p in P if p <= corte]
            altos = [p for p in P if p > corte]
            partes_bajas = []
            partes_altas = []
            for n in range(1, m+1):
                if all(n % p for p in altos):
                    partes_bajas.append(n)
                if all(n % p for p in bajos):
                    partes_altas.append(n)
            exigir(sorted(x*y for x in partes_bajas for y in partes_altas if x*y <= m)
                   == list(range(1, m+1)), "armónica complementaria")
            for z in (0, 3, -211):
                clases = defaultdict(list)
                for x in range(1, m+1):
                    d = prod(p for p in altos if (x-z) % p == 0)
                    if d <= m:
                        clases[d].append(x)
                for d, G in clases.items():
                    total += 1
                    r = (z-1) % d+1
                    H = 1+(m-r)//d
                    J = [(x-r)//d+1 for x in G]
                    exigir(all(1 <= i <= H for i in J), "índices")
                    for p in altos:
                        if p <= H and d % p:
                            exigir(all((r+d*(i-1)-z) % p for i in J), "omisión")
                        if p <= H and d % p == 0 and error == "excepción":
                            exigir(all((r+d*(i-1)-z) % p for i in J), "excepción")
    return total


def exteriores(error=None):
    """Agrupación n = d p, p > M. También se ensayan cocientes admisibles."""
    npares = nfilas = 0
    for m, k, D in ((256, 4, 3), (625, 5, 4), (1296, 6, 5)):
        X = k*m
        intervalo = range(X, X+m)
        lista = set(primos(X+m))
        c = {}
        for d in range(1, D+1):
            for p in lista:
                if p > m and d*p in intervalo:
                    exigir(d*p not in c, "unicidad")
                    c[d*p] = d
        npares += len(c)
        filas = {}
        bajos = set()
        for x in range(1, m+1):
            n = x + X-1
            rad = prod(p for p in primos(m) if (x+X-1) % p == 0)
            q = n
            for p in primos(m):
                while q % p == 0:
                    q //= p
            d = n // q
            if d <= D:
                bajos.add(n)
                exigir(q in lista and q > m and rad <= d and c[n] == d, "exterior")
            if d <= isqrt(m):
                filas.setdefault(d, []).append(q)
        exigir(bajos == set(c), "exterior")
        for d, A in filas.items():
            nfilas += 1
            if error == "cocientes" and d > 1:
                A = [d*j for j in A]
            exigir(all(gcd(prod(A), p) == 1 for p in primos(m)), "cocientes")
            exigir(max(A)-min(A) < ceil(Q(m, d)), "longitud")
    exigir(nfilas > 0 and npares > nfilas, "muestra")
    return npares, nfilas


def independiente(P, factor=Q(1)):
    return {S: prod(factor/p if p in S else 1-factor/p for p in P) for S in partes(P)}


def momento(W, S):
    return sum(w for A, w in W.items() if A >= S)


def corregir(paridad, error=None):
    """Análogo finito de la proyección armónica. Se normaliza por la suma armónica."""
    P, D = (5, 7, 11), 40
    base = independiente(P)
    bruto = dict.fromkeys(base, Q(0))
    total = sum(Q(1, n) for n in range(200, 500))
    for n in range(200, 500):
        A = frozenset(p for p in P if n % p == 0)
        grandes = [p for p in primos(500) if p >= 5 and n % p == 0]
        signo = (-1)**len(grandes)
        exigir(signo == sum((-2)**len(S) for S in partes(grandes)), "paridad")
        bruto[A] += Q(1 - paridad*signo, n)/total
    mezcla = {S: (base[S]+bruto[S])/2 for S in base}
    r = {S: Q(1, prod(S))-momento(mezcla, S) for S in base if prod(S) <= D}
    W = {}
    for S in base:
        ajuste = sum((-1)**len(A-S)*v for A, v in r.items() if S <= A)
        W[S] = mezcla[S] + (-ajuste if error == "inversión" else ajuste)
        if error is None:
            exigir(W[S] >= bruto[S]/2, "masa reservada")
    exigir(all(momento(W, S) == Q(1, prod(S)) for S in r), "inversión")
    return W


def multiplicar(W, V):
    exigir(not set.union(set(), *W) & set.union(set(), *V), "solapamiento")
    return {S|T: w*v for S, w in W.items() for T, v in V.items()}


def racimo(P, inv):
    W = {S: w/inv for S, w in independiente(P, Q(inv)).items()}
    W[frozenset()] += 1-Q(1, inv)
    return W


def restos(W, m, D):
    """Aciertos, fallos con resto concreto y primos sin consultar."""
    exigir(sum(W.values()) == 1 and min(W.values()) >= 0, "probabilidades")
    P = sorted(set.union(set(), *W))
    M = {A: momento(W, A) for A in partes(P)}
    contador = 0
    for R in partes(P):
        d = prod(R)
        for A in partes(R):
            prob = sum((-1)**len(S)*M[A|S] for S in partes(R-A))
            prob /= prod(p-1 for p in R-A)
            exigir(prob == Q(1, d) if d <= D else 0 <= prob <= Q(1, m), "residuos")
            contador += 1
    return contador


def modelos(error=None):
    contador = 0
    for paridad in (0, 1):
        W = corregir(paridad, error)
        V = multiplicar(independiente((2, 3)), W)
        contador += restos(multiplicar(V, racimo((13, 17, 19), 2)), 20, 40)
    # Truncación por el producto, con una terna que cruza la frontera.
    P = (7, 11, 13, 17)
    m = 350
    W = {S: sum(Q((-1)**len(A-S), prod(A)) for A in partes(P)
                if A >= S and prod(A) <= m) for S in partes(P)}
    contador += restos(W, m, m)
    # Modelo con masa excepcional de 1/16 y ocupación simple fuera.
    P = (13, 17, 19)
    W = {S: w/16 for S, w in independiente(P, Q(4)).items()}
    for p in P:
        exigir(momento(W, {p}) == Q(1, 4*p), "raíz")
        W[frozenset((p,))] += Q(3, 4*p)
    W[frozenset()] += 1 - sum(W.values())
    if error == "pareja":
        par = frozenset(P[:2])
        W[par] += Q(1, 100000)
        W[frozenset()] -= Q(1, 100000)
    exigir(all(momento(W, S) == Q(1, prod(S)) for S in partes(P) if len(S) == 2),
           "pareja")
    contador += restos(multiplicar(W, racimo((43, 47), 3)), 400, 500)
    return contador


def filas_enteras(error=None):
    """Prueba de la asignación de rectas con perfiles de valuaciones prescritos."""
    m, B, k = 4000, 800, 23
    altos = [p for p in primos(m) if p > B]
    H = m//altos[0]
    reservas = [p for p in altos if p*H <= m][:k]
    exigir(len(reservas) == k and len(altos) <= k*k and k in primos(k) and H < k,
           "reservas")
    # Con centro bajo cero, i*r con r>B primo tiene exactamente el perfil de i.
    bloques = {(i, j): i*r for i in range(1, H+1) for j, r in enumerate(reservas)}
    exigir(len(set(bloques.values())) == H*k, "disjunción")
    for (i, j), x in bloques.items():
        exigir(1 <= x <= m and x == i*reservas[j], "dentro")
        for p in primos(B):
            e = p
            while e <= m:
                exigir((x % e == 0) == (i % e == 0), "perfiles")
                e *= p
    filas = []
    distintos = 0
    for indice, p in enumerate(altos):
        a, b = divmod(indice, k)
        if error == "rectas" and indice == 1:
            a = b = 0
        A = [bloques[i, (a*i+b) % k] for i in range(1, m//p+1)]
        exigir(len(set(A)) == m//p, "cardinal")
        for d in range(1, H+2):
            exigir(sum(x % d == 0 for x in A) == m//(d*p), "mixtos")
        exigir(all(len(F.intersection(A)) <= 1 for F in filas), "rectas")
        distintos += int(len(A) >= 2 and (A[1]-A[0]) % p != 0)
        filas.append(set(A))
    exigir(distintos > 0, "fallo de congruencia")
    return len(filas), len(set.union(*filas)), distintos


def visitas(error=None):
    """Conservar cada perfil auténtico y los intervalos desde tres cortes."""
    m, B, ancho, W, tam = 4000, 800, 100, 4, 4
    altos = [p for p in primos(m) if p > B]
    cortes = (0, 1600, m)

    @lru_cache(maxsize=None)
    def perfil(x):
        exigir(x > 1, "dominio")
        d = 1
        for q in primos(B):
            y = x-1 if q == 2 else x
            while y % q == 0:
                d *= q
                y //= q
        return d

    celdas, pares = defaultdict(list), defaultdict(list)
    filas = {p: [i*p for i in range(1, m//p+1)] for p in altos}
    for p, A in filas.items():
        if all(p-e % p > ancho for e in cortes):
            for x in A:
                d = perfil(x)
                if d <= 4:
                    celdas[(x-1)//ancho, d, x % W].append((p, x))
    grupos = [C[j:j+tam] for C in celdas.values() for j in range(0, len(C), tam)]
    for k, G in enumerate(grupos):
        for (p, x), (q, y) in combinations(G, 2):
            exigir(p < q and (x-y) % perfil(x) == 0, "celda")
            for _, anterior in pares[p, q]:
                exigir((x//p-anterior//p) % gcd(perfil(x), perfil(anterior)) == 0,
                       "divisor común")
            pares[p, q].append((k, x))
    reparar = {k for A in pares.values() if len(A) > 1 for k, _ in A}
    exigir(len(reparar) > 0, "reparación")
    mover = {}
    for k, G in enumerate(grupos):
        if k not in reparar or error == "repetición":
            y = min(x for _, x in G)
            for _, x in G:
                mover[x] = y
    if error == "perfil":
        x = next(x for x in mover if x % 2 == 0)
        mover[x] = x-1
    previas = []
    pruebas = 0
    for p, A in filas.items():
        C = [mover.get(x, x) for x in A]
        for x, y in zip(A, C):
            exigir(perfil(x) == perfil(y), "perfil")
            exigir(0 <= x-y < ancho and (x-y) % W == 0, "desplazamiento")
        exigir(C == sorted(set(C)), "orden")
        exigir(all(len(F.intersection(C)) <= 1 for F in previas), "repetición")
        previas.append(set(C))
        # Los productos p*d mayores que m solo requieren unicidad.
        for x, y in combinations(C, 2):
            exigir(p*gcd(perfil(x), perfil(y)) <= m, "unicidad mixta")
        for d in range(1, m//p+1):
            S = [y for y in C if perfil(y) % d == 0]
            for e in cortes:
                lados = [(m-e, [y-e for y in S if y > e]),
                         (e, [e-y+1 for y in S if y <= e])]
                for limite, saltos in lados:
                    for j in {0, limite, *saltos, *(r-1 for r in saltos)}:
                        n = sum(r <= j for r in saltos)
                        exigir(j//(p*d) <= n <= (j+p*d-1)//(p*d), "intervalo")
                        pruebas += 1
    ahorro = sum(map(len, previas))-len(set.union(*previas))
    exigir(ahorro > 0, "concentración")
    return len(reparar), ahorro, pruebas


def log_intervalo(x):
    y = (x-1)/(x+1)
    exigir(0 <= y < 1, "logaritmo")
    a = 2*sum(y**(2*i+1)/(2*i+1) for i in range(25))
    return a, a + 2*y**51/(51*(1-y*y))


def exp_intervalo(x):
    exigir(0 <= x <= 1, "exponencial")
    a = sum(x**j/factorial(j) for j in range(21))
    return a, a + 2*x**21/factorial(21)


def constantes(error=None):
    l, L = log_intervalo(Q(2))
    E = exp_intervalo(Q(1))[1]
    t = Q(9, 40)
    r = (1+(t-1)*exp_intervalo(t)[0])/t**2
    exigir(r*(E-1) < 1, "primer umbral")
    t = Q(1, 20)
    g = sum(Q(1, k) for k in range(1, 513)) - 9*L - log_intervalo(Q(513, 512))[1]
    exigir(g > Q(576, 1000), "Euler")
    exigir((1+(t-1)*exp_intervalo(t)[0])*2*(E-1)
           < t**2 * exp_intervalo(Q(576, 1000))[0], "segundo umbral")
    a = Q(43, 50)
    b = (a-Q(431, 1000))*(1-a/200)/a - Q(23, 20)*a/2
    exigir(b > Q(1, 1000), "filas abundantes")
    K = Q(179, 100)
    exigir((Q(17, 2)-Q(9, 2)*log_intervalo(Q(3))[0]+Q(1, 48))/2 < K, "producto")
    w, u = Q(53, 100), Q(306, 1000)
    exigir(1-L+l*l/2-(L-Q(1, 2))/12 > w and 1-L > u, "truncación")
    nodos = [(Q(0), Q(0)), (Q(1, 4), Q(296, 1000)),
             (Q(3, 8), Q(43, 100)), (Q(1, 2), Q(543, 1000))]
    for x, y in nodos[1:]:
        d = x*log_intervalo(4*x)[1]-x+Q(1, 4)
        exigir(4*(w*x-(w-u)*d) > K*y, "nodos")
    T = Q(47, 100)
    suma = Q(0)
    pendientes = []
    for (x, y), (v, z) in zip(nodos, nodos[1:]):
        p = (v-x)/(z-y)
        pendientes.append(p)
        h = min(T, z)-y
        suma += x*h+p*h*h/2
    exigir(pendientes == sorted(pendientes), "convexidad")
    c = Q(428 if error == "margen" else 429, 1000)
    exigir(suma < c*T*T, "margen")
    q = (T+1/exp_intervalo(T)[0]-1)/T**2
    exigir(q < Q(431, 1000) and T < l, "comparación")
    pendiente = 4*w/(K*Q(101, 100))
    exigir(pendiente > Q(117, 100) and Q(117, 100)/4 > Q(29, 100), "cola entera")
    exigir(Q(50, 117) < 1/(2*Q(116125, 100000)), "umbral más bajo")
    return tuple(int(10**9*x) for x in (r, suma/T**2, q))


def principal():
    analizador = ArgumentParser(description=__doc__)
    analizador.add_argument("--self-test", action="store_true")
    opciones = analizador.parse_args()
    if opciones.self_test:
        detectados = []
        for funcion, nombre in ((dualidad, "potencias"), (criba, "cuadrado"),
                                 (nucleo, "núcleo"), (franjas, "excepción"),
                                 (exteriores, "cocientes"), (modelos, "inversión"),
                                 (modelos, "pareja"), (filas_enteras, "rectas"),
                                 (visitas, "perfil"), (visitas, "repetición"),
                                 (constantes, "margen")):
            try:
                funcion(nombre)
            except Fallo as problema:
                if str(problema) != nombre:
                    raise
                detectados.append(nombre)
            else:
                raise Fallo("mutación inadvertida de " + nombre)
        print("VIOLATION:", ", ".join(detectados))
        return 10
    print("CONTROL_OK", dualidad(), criba(), nucleo(), franjas(), exteriores(),
          modelos(), filas_enteras(), visitas(), constantes())
    return 0


if __name__ == "__main__":
    raise SystemExit(principal())
