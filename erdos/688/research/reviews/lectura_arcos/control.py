"""Contrastes independientes de B-303 con enteros y fracciones."""
import sys
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb


class Fallo(Exception):
    pass


def exigir(condicion, *datos):
    if not condicion:
        raise Fallo(" ".join(map(str, datos)))


def techo(a, b):
    return (a + b - 1) // b


class Cuerpo:
    """Base 1,X,...,X^(d-1). La relación X^d se da por sus dígitos bajos."""

    def __init__(self, p, relacion):
        self.p = p
        d = len(relacion)
        n = self.n = p**d
        self.periodo = n - 1
        self.log = [-1] * n
        self.exp = []
        # El ciclo de X certifica el cuerpo al recorrer todas las clases no nulas.
        x = 1
        terminos = [(p**j, c) for j, c in enumerate(relacion) if c]
        for j in range(n - 1):
            exigir(x and self.log[x] == -1, "ciclo corto", p, d, x, j)
            self.log[x] = j
            self.exp.append(x)
            h, x = divmod(x, n // p)
            x *= p
            for m, c in terminos:
                a = x // m % p
                x += m * ((a + c*h) % p - a)
        exigir(x == 1, "ciclo abierto", p, d)
        # Tres franjas de tres dígitos, sin acarreo.
        l = self.l = p**3
        self.s = [[(i+j) % p + p*((i//p+j//p) % p)
                   + p*p*((i//(p*p)+j//(p*p)) % p)
                   for i in range(l)] for j in range(l)]

    def mas(self, a, b):
        l, s = self.l, self.s
        return s[a % l][b % l] + l*(s[a//l % l][b//l % l]
                                     + l*s[a//(l*l)][b//(l*l)])

    def por(self, a, b):
        if not a or not b:
            return 0
        return self.exp[(self.log[a] + self.log[b]) % self.periodo]

    def menos(self, a, b):
        return self.mas(a, self.por(self.p-1, b))

    def dividir(self, a, b):
        exigir(b != 0, "división por cero")
        return self.exp[(self.log[a] - self.log[b]) % self.periodo] if a else 0

    def independientes(self, *vectores):
        base = {}
        for x in vectores:
            while x:
                j = 1
                while j*self.p <= x:
                    j *= self.p
                if j not in base:
                    base[j] = self.dividir(x, x//j)
                    break
                x = self.menos(x, self.por(x//j, base[j]))
            else:
                return False
        return True

    def arco(self, a, t):
        return self.por(t, self.mas(a, t))

    def parametros(self):
        elegidos = []
        for x in reversed(range(self.p, self.n)):
            if not self.independientes(1, x, self.por(x, x)):
                continue
            if all(self.independientes(1, x, y, self.por(x, y)) for y in elegidos):
                elegidos.append(x)
                if len(elegidos) == self.p**3:
                    return elegidos
        raise Fallo("faltan parámetros")


def nucleos(E, T):
    """Resuelvo las dos primeras etiquetas. Ninguna tercera puede repetirse."""
    q = E.p
    i, j = E.n-2, q+1
    ternas = set()
    bloques = set()
    for theta in T:
        f = [E.arco(theta, t) for t in range(q)]
        exigir(len(set(f)) == q, "no inyectiva")
        for t, u in product(range(q), repeat=2):
            dif = E.por((t-u) % q, E.mas(theta, (t+u) % q))
            exigir(E.menos(f[t], f[u]) == dif, "diferencia")
            if t == u:
                continue
            b = E.dividir(E.menos(i, j), dif)
            c = E.menos(i, E.por(b, f[t]))
            etiquetas = [E.mas(c, E.por(b, y)) for y in f]
            exigir(b and etiquetas[t] == i and etiquetas[u] == j, "pareja")
            bloques.add((theta, b, c))
            for z in set(etiquetas) - {i, j}:
                exigir(z not in ternas, "segundo sitio para la terna", i, j, z)
                ternas.add(z)
    exigir(len(bloques) == q**3*q*(q-1) and len(ternas) == (q-2)*len(bloques),
           "cardinales del núcleo")
    return len(bloques), len(ternas)


def componentes(e):
    """Subespacios de dimensión cuatro con base de monomios."""
    return [sum(x*3**j for j, x in zip(e, v))
            for v in product(range(3), repeat=len(e))]


def supresion(E, T, L):
    """El núcleo (15) en todos los incrementos de F_(3^9)."""
    periodo, log = L.periodo, L.log
    # La inyección desplaza la base dos lugares.
    datos = []
    cocientes = Counter()
    for theta in T:
        for b in range(1, E.n):
            B, a = 9*b, 9*E.por(theta, b)
            R = L.dividir(a, B)
            beta = L.por(B, B)
            d = L.menos(L.por(a, L.por(a, a)), L.por(a, beta))
            exigir(R >= 3 and d, "Frobenius", theta, b)
            datos.append((log[R], log[d], theta, b))
            cocientes[log[R]] += 1
    # Doble conteo de w,z con z/w=R en vez de sortear W.
    esperado = Fr(80*78, L.n-3)
    for indices in combinations(range(9), 4):
        W = componentes(indices)
        wlog = {log[w] for w in W if w}
        pares = sum(cocientes[(z-w) % periodo] for w in wlog for z in wlog)
        if 0 < pares <= esperado * len(datos):
            break
    else:
        raise Fallo("ningún subespacio ensayado")
    U = [u for u in range(L.n) if all(L.por(u, 3**j) % 3 == 0 for j in indices)]
    exigir(len(U) == 243 and len(W) == 81 and
           all(L.por(u, w) % 3 == 0 for w in W for u in U), "dualidad")
    # r[log(delta)] = R_U(delta) * 242 |T| (v_0-1)/3.
    r = [0]*periodo
    con_signo = [0]*periodo
    testigo = None
    orden = sorted(wlog)
    for lr, ld, theta, b in datos:
        for w in orden:
            doble = (lr+w) % periodo in wlog
            delta = (w-ld) % periodo
            r[delta] += 243 if doble else 1
            con_signo[delta] += 242 if doble else -1
            if doble:
                testigo = theta, b, lr, ld
    total = sum(r)
    exigir(total == 80*len(datos)+242*pares, "suma de (15)")
    exigir(3*Fr(total, 242*len(datos)) <= 3*(Fr(80, 242)+esperado),
           "media sobre U")
    # Ensayo reducido M=32. Al dilatar una lista inicial por cada escalar
    # no nulo, cada diferencia recorre una vez todo L salvo cero.
    M = 32
    base = list(range(2*M))
    mult = Counter(log[L.menos(y, x)] for x in base for y in base if x != y)
    for e in range(periodo):
        coste = sum(n*r[(z+e) % periodo] for z, n in mult.items())
        if coste*periodo <= 2*M*(2*M-1)*total:
            break
    else:
        raise Fallo("ninguna dilatación sirve")
    X = [L.por(L.exp[e], x) for x in base]

    def costes(lista):
        return {x: sum(r[log[L.menos(y, x)]] for y in lista if y != x)
                for x in lista}

    antes = costes(X)
    elegidos = sorted(X, key=antes.get)[:M]
    despues = costes(elegidos)
    exigir(len(antes) == 2*M and sum(antes.values()) == coste and
           all(despues[x] <= antes[x] for x in elegidos) and
           (M+1)*max(despues.values()) <= coste, "retirada de puntos")
    # Suma de módulos tras promediar en todos los bloques de la fibra.
    P = Fr(3*(E.n-1), 2)
    var = Fr(8, 9)
    prod = [1/P**2 + var*c/(242*len(datos)) for c in con_signo]
    for x in elegidos:
        masa = sum(abs(prod[log[L.menos(y, x)]]) for y in elegidos if y != x)
        exigir(masa <= (M-1)/P**2 + Fr(3*despues[x], 242*len(datos)),
               "error absoluto de (13)", x)
    return (len(datos), pares, total, coste, max(despues.values())), U, wlog, testigo


def recta(E, L, U, wlog, testigo, mutar):
    """Pruebas sobre un bloque de dimensión real, con los tres casos de (15)."""
    theta, b, lr, ld = testigo
    por, mas, menos = L.por, L.mas, L.menos
    R, d = L.exp[lr], L.exp[ld]
    c = 17
    a, B, a0 = 9*E.por(theta, b), 9*b, 9*c
    beta = por(B, B)
    dual = [(3**j, 0) for j in range(9)] + [(0, 3**j) for j in range(9)]

    def grafica(h, x):
        return por(h, x), por(por(h, por(h, h)), x)

    def evaluar(m, Q):
        return (por(m[0], Q[0])+por(m[1], Q[1])) % 3

    def formas(alpha, tau):
        m1 = menos(0, por(alpha, beta)), alpha
        m2 = menos(L.dividir(por(alpha, d), B), por(tau, beta)), tau
        return m1, m2

    def movimiento(m1, m2, x, Q):
        V = tuple(menos(u, v) for u, v in zip(Q, grafica(a0, x)))
        return (evaluar(m1, V)+evaluar(m2, grafica(a, x))) % 3, evaluar(m2, V)

    def segundo(w):
        return (w+lr) % L.periodo in wlog

    casos = (next(x for x in range(L.periodo) if x not in wlog),
             min(x for x in wlog if not segundo(x)),
             min(x for x in wlog if segundo(x)))
    P = Fr(3*(E.n-1), 2)
    f = [2*P-E.n, -E.n, -E.n]  # P(A-s) en la recta.
    corr = [sum(f[x]*f[(x+j) % 3] for x in range(3)) for j in range(3)]
    exigir(sum(corr) == 9, "promedio en la recta")
    exigir(sum(corr[1:]) != 6, "suprimir el desplazamiento cero fue inocuo")
    var = Fr(8, 9)
    comprobaciones = 0
    for indice, lw in enumerate(casos):
        w = L.exp[lw]
        delta = L.dividir(w, d)
        exigir(por(delta, d) == w, "incremento")
        for t in range(3):
            i = E.mas(c, E.por(b, E.arco(theta, t)))
            h = por(w, mas(R, t))
            for alpha, tau in product((U[1], U[-1]), (0, U[1], U[-1], U[7])):
                m1, m2 = formas(alpha, tau)
                imagen = {(evaluar(m1, e), evaluar(m2, e)) for e in dual}
                exigir(any((r*v-s*u) % 3 for (r, s), (u, v) in product(imagen, repeat=2)),
                       "rango menor que dos")
                x, Q = 4, (17, 29)
                Q2 = tuple(mas(u, v) for u, v in zip(Q, grafica(9*i, delta)))
                antes = movimiento(m1, m2, x, Q)
                despues = movimiento(m1, m2, mas(x, delta), Q2)
                dx = (por(tau, w)+por(alpha, h)) % 3
                exigir(despues == ((antes[0]+dx) % 3, (antes[1]+t*dx) % 3),
                       "misma fibra", t, x)
                otros = formas(por(2, alpha), por(2, tau))
                exigir(movimiento(*otros, x, Q) == tuple(2*z % 3 for z in antes),
                       "homogeneidad al mover la posición")
                comprobaciones += 1
            # La mutación admite alpha=0 al calcular la ley principal.
            alphas = U if mutar else U[1:]
            a1 = [por(alpha, h) % 3 for alpha in alphas]
            a2 = [por(tau, w) % 3 for tau in U]
            hist = Counter((x+y) % 3 for x in a1 for y in a2)
            observado = Fr(sum(hist[j]*corr[j] for j in range(3)), 3*sum(hist.values()))/P**2
            esperado = 1/P**2 + var*(0, -Fr(1, 242), 1)[indice]
            exigir(observado == esperado, "ley de (15), caso", indice+1,
                   observado, "!=", esperado)
    return comprobaciones, 3*len(casos)*len(U)*(len(U)-1)


def frecuencias():
    """Miniatura con lote largo o corto, porciones completas y última truncada."""
    E = Cuerpo(5, (2, 0, 1))
    v, q, k = E.n, E.p, 4
    K = (0, 1, 2, 4)
    theta = 5
    exigir(E.independientes(1, theta, E.por(theta, theta)), "theta de miniatura")
    # Un parámetro y L=E, U=F. En la última capa, X=0, alpha=tau=1.
    P = Fr(q*(v-1), k-1)
    lam = k*(k-1)
    bruto = lam*P**2
    n = techo(bruto.numerator, bruto.denominator)
    G, largos = divmod(n, q*q)
    exigir(0 < largos < q*q and G > v*(v-1), "lotes")
    capa = v*q
    N = G*(3*capa+312)+G//2
    bloques = []
    distribucion = {}
    for b in range(1, v):
        a = E.por(b, theta)
        beta = E.dividir(E.exp[E.log[b]*q % (v-1)], b)
        d = E.menos(E.exp[E.log[a]*q % (v-1)], E.por(a, beta))
        m1, m2 = E.menos(0, beta), E.menos(E.dividir(d, b), beta)
        # Tras la primera permutación el punto es (1,2).
        puntos = [((1+E.por(m1, y)+z) % q, (2+E.por(m2, y)+z) % q)
                  for y, z in product(range(v), range(q))]
        exigir(set(Counter(puntos).values()) == {capa//(q*q)}, "imagen de Q")
        for r in (312, 313):
            hist = Counter(puntos[:r])
            conteos = {p: 3*capa//(q*q) + hist[p] for p in set(puntos)}
            centro = conteos[0, 0]
            simples = [sum(conteos[x, t*x % q] for x in range(1, q)) for t in K]
            distribucion[b, r] = centro, simples
        for c in range(v):
            etiquetas = tuple(E.mas(c, E.por(b, E.arco(theta, t))) for t in K)
            bloques.append((b, etiquetas))

    A, B = k*(v-1), k*(k-1)
    # Valor ideal por punto en un grupo, con pesos de todas las filas.
    ref = Fr(N, n)
    exigir(ref*B == N*bruto/n/P**2 and ref*A*q == N*bruto/n/P,
           "referencia de (18)")
    bajo, alto = Fr(3*capa, q*q)/ref, Fr(4*capa, q*q)/ref
    extremos = set()
    for modo in ("corto", "omite hueco", "omite bloque"):
        pares, sencillos, varios = Counter(), Counter(), Counter()
        falta = int(modo == "omite bloque")
        lote = bloques + [None]*(G+int(modo != "corto")-len(bloques))
        # La posición 0 permite omitir un hueco, la 1 el primer bloque.
        activas = Counter()
        juntas = Counter()
        for g in range(G):
            entrada = lote[(g+falta) % len(lote)]
            if entrada is None:
                continue
            b, etiquetas = entrada
            centro, simples = distribucion[b, 312+int(g < G//2)]
            for i, t in zip(etiquetas, simples):
                activas[i] += 1
                sencillos[i] += t
                varios[i] += centro
            for i, j in combinations(etiquetas, 2):
                pareja = min(i, j), max(i, j)
                juntas[pareja] += 1
                pares[pareja] += centro
        exigir(len(pares) == comb(v, 2) and len(sencillos) == len(varios) == v,
               "cobertura de etiquetas y pares")
        s = Fr(v, P)
        t0, t1 = (k-1-s)**2, s**2
        for i in range(v):
            a, b = sencillos[i], varios[i]
            esperado = A-falta*int(i in bloques[0][1])
            exigir(activas[i] == esperado, "activación", i)
            cantidades = ((a+b, q), (a, q-1), (b, 1), (t0*b+t1*a, t0+(q-1)*t1))
            for total, peso in cantidades:
                exigir(esperado*bajo <= total/(peso*ref) <= esperado*alto, "etiqueta", i)
        for pareja, t in pares.items():
            esperado = B-falta*int(all(i in bloques[0][1] for i in pareja))
            exigir(juntas[pareja] == esperado, "activación de pareja")
            exigir(esperado*bajo <= t/ref <= esperado*alto, "frecuencia de pareja")
        extremos.add((min(pares.values()), max(pares.values())))
    return n, G, largos, 3*len(pares), sorted(extremos)


def raiz25(x):
    a, b = 0, 1 << techo(x.bit_length(), 25)
    while b-a > 1:
        m = (a+b)//2
        if m**25 <= x:
            a = m
        else:
            b = m
    return a


def escalas():
    """Pisos, techos, pesos de (8), rangos y unión de fallos de (19)."""
    pruebas = omisiones = sin_espacio = 0
    for q in (3, 5, 7, 11, 23, 101, 1009, 10007, 65537):
        v = q**7
        for k in sorted({3, 4, 6, (q+1)//2, q//369, q-1, q}):
            if k < 3 or k > q:
                continue
            lam = q**3*k*(k-1)
            P = Fr(q*(v-1), k-1)
            bruto = lam*P**2
            n = techo(bruto.numerator, bruto.denominator)
            rho, s = bruto/n, v/P
            B = q**3*v*(v-1)
            centros, simples = B, B*k*(q-1)
            exigir(n >= B*q*q and n-1 < bruto <= n, "techo")
            w = Fr(centros*(k-1), n)
            h = Fr(centros*k, n)
            C = (centros*k*(k-1-s)**2 + simples*s**2)/n
            exigir(h == s*rho/q and w == h*(1-Fr(1, k)), "pérdida")
            exigir(C == rho*s*(1/P**2 + Fr((k-1)**2*(q-1), q*q)), "segundo momento")
            exigir(1-rho*s+w == Fr(n-centros-simples, n), "huecos")
            H = raiz25(n**12)
            N = H**4
            G, resto = divmod(n, q**5)
            M = techo(N, G*q**14)
            exigir(H**25 <= n**12 < (H+1)**25 and G >= v*(v-1), "pisos")
            exigir((M-1)*q**14 <= N//G <= techo(N, G) <= M*q**14, "capas")
            exigir(G*q**14 <= P**4 and v*G*q**14 < N, "dimensiones", q, k)
            # Unión sin reemplazo, ambos tipos de posición.
            f = Fr(k*(k-1), G)
            distintos = n*(n-1)*comb(G, 6)*f**12
            mismo = q**5*G*comb(G+1, 4)*f**8
            exigir(comb(v, 2)*(distintos+mismo) < 1, "unión", q, k)
            pruebas += 1
            omisiones += int(resto != 0)
            sin_espacio += int(2*M > q**9)
    exigir(omisiones and sin_espacio, "no se alcanzaron las fronteras")
    return pruebas, omisiones, sin_espacio


def aristas():
    casos = inversas = 0
    for m in range(10, 15):
        for d in range(1, m):
            for origenes in combinations(range(m), 10):
                ocupados = set()
                for x in origenes:
                    y = (x+d) % m
                    if x not in ocupados and y not in ocupados:
                        ocupados.update((x, y))
                exigir(len(ocupados) >= 8, "emparejamiento", m, d, origenes)
                casos += 1
                inversas += int(2*d == m)
    # Comparación con clases de enteros en una caja interior pequeña.
    primos = (11, 17)
    paso = primos[0]*primos[1]
    filas = tuple(product(range(5), repeat=4))
    total = 0
    for y in ((0, 0, 0, 0), (1, -3, 2, -1), (-1, 2, 3, 0)):
        for j in range(101, 401):
            sitios = [j+sum(a*b for a, b in zip(x, y)) for x in filas]
            exigir(min(sitios) >= 1 and max(sitios)+paso+1 <= 700, "interior")
            inicial = {i for i, x in enumerate(sitios) if x % 11 == 3 and x % 17 == 2}
            for h in (paso, paso+1):
                final = {i for i, x in enumerate(sitios)
                         if (x+h) % 11 == 3 and (x+h) % 17 == 2}
                exigir(inicial == final if h == paso else not inicial & final, "paso")
            total += int(bool(inicial))
    exigir(total, "sin aciertos auténticos")
    return casos, inversas, total


def principal(mutar):
    E = Cuerpo(3, (2, 0, 0, 0, 0, 1, 0))
    L = Cuerpo(3, (2, 0, 0, 0, 0, 0, 1, 1, 1))
    T = E.parametros()
    resumen, U, wlog, testigo = supresion(E, T, L)
    lineas = recta(E, L, U, wlog, testigo, mutar)
    if mutar:
        raise SystemExit("ERROR: la mutación pasó las comprobaciones")
    otro = Cuerpo(5, (2, 0, 0, 0, 0, 0, 1))
    print("CONTROL_OK", nucleos(E, T), nucleos(otro, otro.parametros()),
          resumen, lineas, frecuencias(), escalas(), aristas())


if __name__ == "__main__":
    try:
        principal("--self-test" in sys.argv)
    except Fallo as error:
        print("VIOLATION:", error)
        sys.exit(10)
