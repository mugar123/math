#!/usr/bin/env python3
"""B-367. Revisión independiente con polinomios racionales y pruebas de frontera."""
from argparse import ArgumentParser
from bisect import bisect_right
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, gcd, isqrt, prod


class Fallo(ValueError):
    pass


def exigir(condicion, causa):
    if not condicion:
        raise Fallo(causa)


@cache
def logaritmo(x):
    """Para x racional en [1,3], usar -log(1-z) con z=1-1/x."""
    exigir(1 <= x <= 3, "rango logarítmico")
    z = 1 - Q(1) / x
    n = 96
    bajo = sum(z**i / i for i in range(1, n + 1))
    return bajo, bajo + x * z**(n+1) / (n+1)


E0 = Q("0.561459")
A0 = Q("0.582")
H0 = Q(8, 3)


def euler():
    n = 256
    h = sum(Q(1, j) for j in range(1, n+1)) - Q(1, 2*n)
    l, u = logaritmo(2)
    inferior = h - 8*u + Q(1, 12*(n+1)**2)
    superior = h - 8*l + Q(1, 12*n*n)
    exigir(0 < inferior < superior < Q("0.5772157"), "constante de Euler")
    exigir(logaritmo(1 / E0)[0] > superior, "producto inferior")
    exigir(logaritmo(1 / Q("0.5614595"))[1] < inferior, "producto superior")
    exigir(logaritmo(1 + 1/A0)[1] < 1, "exponente inicial")


def integrar(p, m, inicio, grado):
    """Para k hasta grado, integrar (m-v)^k P(v) de inicio a 1."""
    pot = [(1-inicio**j) / j for j in range(1, len(p)+grado+1)]
    s = [sum(a*b for a, b in zip(p, pot[j:])) for j in range(grado+1)]
    return [sum(comb(k, j)*(-1)**j*m**(k-j)*s[j] for j in range(k+1))
            for k in range(grado+1)]


@cache
def momentos(h):
    """Construir rho sobre [1,2], luego integrar la derivada sobre [2,h]."""
    n = 40
    l, u = logaritmo(2)
    error = Q(1, 2**n)
    e1 = (u-l) + error/(n+1)
    e2 = (u-l) + e1/2 + (1+e1) / (2*3**(n+1))
    exigir(max(e1, e2) < error and 2 <= h <= 3, "error uniforme de rho")
    p = [1-l] + [Q(1, j*2**j) for j in range(1, n+1)]
    # P(0) - integral de v a 1 de P(w) por la serie geométrica truncada.
    q = [Q(0)] * (2*n+2)
    for i, a in enumerate(p):
        for j in range(n+1):
            q[i+j+1] += a / ((i+j+1)*3**(j+1))
    q[0] = p[0] - sum(q)
    v = integrar(p, 2, Q(0), 12)
    w = integrar(q, 3, 3-h, 12)
    j = [Q(1, k+1)+v[k]+w[k] for k in range(13)]
    d = [error*h**(k+1)/(k+1) for k in range(13)]
    exigir(all(a > b for a, b in zip(j, d)), "momentos positivos")
    return [a-b for a, b in zip(j, d)], [a+b for a, b in zip(j, d)]


def cifras(x):
    return (10**9*x) // 1


def escalas(fallo=""):
    filas = [("0.582", "1.16125", "0.8612", "0"),
             ("0.6", "1.1508", "0.869", "3/100"),
             ("0.65", "1.1235", "0.891", "34/325"),
             ("0.75", "1.0743", "0.931", "28/125"),
             ("0.9", "1.0113", "0.989", "53/150")]
    l, u = momentos(H0)
    salida = []
    for fila in filas:
        a, meta, r, ancho = map(Q, fila)
        c = (1-a)/H0
        bajo = E0 * sum(c**j*l[j] for j in range(12))
        alto = Q("0.5614595") * (sum(c**j*u[j] for j in range(12)) + c**12*u[12]/a)
        if a == A0:
            exigir(alto < Q("1.162"), "techo de D")
            if fallo == "densidad":
                meta = Q("1.162")
            exigir(meta*c > Q("0.182") and 2*meta*Q("0.43058") > 1, "cuadrática")
        exigir(meta < bajo < alto, "densidad")
        exigir(1-A0/a == ancho and r*meta > 1, "diámetro")
        salida.append((cifras(bajo), cifras(alto)+1))
    return salida


PERFILES = [(Q(1, 8), Q("0.6458"), Q("0.37645")),
            (Q(1, 20), Q("0.6698"), Q("0.34372"))]


def perfiles(fallo=""):
    l, u = momentos(Q(3))
    salida = []
    for v, a, b in PERFILES:
        w2 = [min(i+1, 7-i)*v**i for i in range(7)]
        den = E0 * sum(v**i*l[i] for i in range(4))**2
        aa = sum(w2[i]*(u[i]-l[i+1]/3) for i in range(7))/den
        bb = sum(w2[i]*u[i+1] for i in range(7))/(3*den)
        if fallo == "pendiente":
            b -= Q("0.00001")
        exigir(0 < aa < a, "ordenada")
        exigir(0 < bb < b, "pendiente")
        salida.append((cifras(aa)+1, cifras(bb)+1))
    return salida


def margenes(fallo=""):
    filas = [("0.35998", "1.009", "0.483", "1", 43),
             ("0.35895", "1", "0.489", "1", 79),
             ("0.36", "1.009", "0.483", "1", 91),
             # Dos controles del anexo del revisor.
             ("0.35998", "1.009", "0.483", "0.9995", 4),
             ("0.35998", "1.001", "0.482", "0.973", 69)]
    medio = Q("0.423")
    salida = []
    for inicio, coste, fin, escala, meta in filas:
        c, C, r, theta = map(Q, (inicio, coste, fin, escala))
        exigir(Q(1, 3) < c < medio < r < Q(1, 2) and r/(1-r) < theta <= 1, "franjas")
        if theta == 1:
            exigir(C*(1-r/(1-r))/3 > Q("0.014"), "tamaño pequeño")
        if fallo == "margen":
            C += Q("0.001")
        # (9)+(10) en la forma 1+log r menos dos integrales de coste.
        l, u = logaritmo(1/r)
        bajo, alto = 1-u, 1-l
        for (_, a, b), x, y in zip(PERFILES, (c, medio), (medio, r)):
            for precio, z in ((a, y/x), (b/theta, (1-x)/(1-y))):
                l, u = logaritmo(z)
                bajo -= C*precio*u
                alto -= C*precio*l
        exigir(bajo > Q(meta, 10**6) and cifras(bajo) == cifras(alto), "margen")
        salida.append(cifras(bajo))
    return salida


def primos(m):
    return [p for p in range(2, m+1) if all(p % j for j in range(2, isqrt(p)+1))]


@cache
def clase(m, p, r):
    return sum(1 << (x-1) for x in range(r % p or p, m+1, p))


def union(m, ps, restos):
    puntos = 0
    for p, r in zip(ps, restos, strict=True):
        puntos |= clase(m, p, r)
    return puntos


def traslados(fallo=""):
    """M^a es A, entero. Contrastar factorización y fórmula de (5)."""
    elecciones = pares = 0
    for m, A, H in [(13, 5, Q(2)), (32, 8, Q(2)), (81, 11, H0),
                    (243, 27, Q(2)), (256, 32, Q(3))]:
        exigir(m < A*A and A < m, "corte grande")
        ps = primos(3*m)
        bajos = [p for p in ps if p**H.numerator * A**H.denominator <= m**H.denominator]
        medios = [p for p in ps if p <= A and p not in bajos]
        altos = [p for p in ps if A < p <= m]
        ds = [d for d in range(1, m//A+1) if all(d % p for p in medios)]
        buenos = 0
        for z in range(m+1, 3*m):
            q = z
            for p in bajos:
                while q % p == 0:
                    q //= p
            if q in ps and A*(z//q) <= m:
                exigir(q > A, "primo estricto")
                buenos |= 1 << (z-m-1)
        total = (1 << m) - 1
        por_h = [(buenos >> j) & total for j in range(m)]
        por_x = []
        for x in range(1, m+1):
            izq = x+m-1 + (fallo == "extremo")
            suma = sum(bisect_right(ps, (x+2*m-1)//d)-bisect_right(ps, izq//d)
                       for d in ds)
            exigir(suma == sum((s >> (x-1)) & 1 for s in por_h), "extremo")
            por_x.append(suma)
        for h, s in enumerate(por_h, m):
            exigir(all(not s & clase(m, p, -h) for p in medios), "centro común")
        patrones = (product(*map(range, altos)) if m == 13 else
                    [tuple((i*p//4 + i*i) % p for p in altos) for i in range(4)])
        cribas = [union(m, bajos, rs) for rs in product(*map(range, bajos))]
        factor = prod(p-1 for p in bajos)
        for rs in patrones:
            R = total ^ union(m, altos, rs)
            recuento = 0
            elecciones += 1
            for s in por_h:
                n = (s & R).bit_count()
                exigir(sum((s & R & ~u).bit_count() for u in cribas) == n*factor, "criba")
                recuento += n
                pares += 1
            exigir(recuento == sum(z for j, z in enumerate(por_x) if (R >> j) & 1), "media")
    return elecciones, pares


def filas(fallo=""):
    """n=83. Filas 5 y 7 en (7/20,3/8] y (3/8,9/20]."""
    m = 83
    ps = [p for p in primos(m) if p**20 > m**7]
    n = extras = 0
    for primeros in product(range(5), range(7), range(11)):
        for fondo in (0, 1):
            z = dict(zip(ps, primeros + (fondo,)*(len(ps)-3), strict=True))
            w = sum(clase(m, p, z[p]).bit_count() for p in ps) - union(m, ps, z.values()).bit_count()
            cobro = 0
            for p, t in [(5, Q(3, 8)), (7, Q(9, 20))]:
                a = t/(1-t)
                M, r = m//p+1, z[p] or p
                otros = [q for q in primos(M) if q**a.denominator > M**a.numerator]
                exigir(otros and p < min(otros) and p**t.denominator <= m**t.numerator, "orden")
                js = [(1+(z[q]-r)*pow(p, -1, q)) % q for q in otros]
                indices = union(M, otros, js)
                real = (clase(m, p, z[p]) & union(m, otros, [z[q] for q in otros])).bit_count()
                extra = int(r+(M-1)*p > m and (indices >> (M-1)))
                cuenta = (sum(clase(M, q, j).bit_count() for q, j in zip(otros, js))
                          if fallo == "parejas" else indices.bit_count())
                exigir(cuenta == real + extra, "parejas")
                extras += extra
                cobro += real
            exigir(cobro <= w, "pérdida")
            n += 1
    exigir(extras > 0, "índice exterior")
    return n, extras


def divisor(t):
    return gcd(*(prod(z-x for x in t) for z in range(-len(t), 1)))


def dos_medias(fallo=""):
    ps = [7, 11, 13]
    R = [x for x in range(1, 14) if fallo == "cancelación" or all(x % p for p in ps)]
    perfiles = []
    casos = 0
    for h in range(13, 26):
        visitas = {x: q for x in R for q in ps if (x+h) % q == 0}
        perfiles.append(tuple(list(visitas.values()).count(q) for q in ps))
        orden = list(visitas) + [x for x in R if x not in visitas]
        for k in range(len(R)+1):
            T = orden[:k]
            d = prod((x+h)//visitas.get(x, 1) for x in T)
            exigir(d % divisor(T) == 0, "cancelación")
            casos += 1
    exigir(tuple(map(sum, zip(*perfiles))) == (18, 12, 10), "frecuencias")
    exigir([fila for fila in perfiles if 13*sum(fila) >= 40] == [(2, 1, 1)]*5, "dos medias")
    return casos


def valuacion(n, p):
    exigir(n != 0, "valuación infinita")
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def levantamientos(fallo=""):
    muestras = ceros = 0
    diametros = {}
    maximos = {}
    for M in range(1, 10):
        ps = primos(M)
        maximos[M] = 0
        for mascara in range(1 << M):
            T = [x for x in range(1, M+1) if mascara >> (x-1) & 1]
            N = divisor(T)
            admisible = all(len({x % p for x in T}) < p for p in ps)
            exigir((N == 1) == admisible, "admisibilidad")
            if T and admisible:
                maximos[M] = max(maximos[M], len(T))
                diametros[len(T)] = min(diametros.get(len(T), M), T[-1]-T[0])
            for p in ps:
                K = 1+valuacion(N, p)
                for r in range(p):
                    m = sum(x % p == r for x in T)
                    suma = 0
                    for z in range(r, p**K, p):
                        cuenta = sum(min(K, valuacion(z-x, p)) for x in T if z != x)
                        if z in T:
                            ceros += 1
                            cuenta += 0 if fallo == "cero" else K
                        exigir(cuenta >= K-1, "cero")
                        suma += cuenta
                        muestras += 1
                    exigir(suma*(p-1) == m*(p**K-1), "cero")
    for M in maximos:
        for k in range(1, M+1):
            exigir((maximos[M] >= k) == (diametros.get(k, 10) < M), "inversión")
    return muestras, ceros


def costes(fallo=""):
    """M=5^5, a=3/5, H=2, Y=5. Los costes se comparan exponenciados."""
    S = [x for x in range(1, 12) if x != 7]
    ps = [2, 3, 5]
    histogramas = [[] for _ in S]
    casos = 0
    for rs in product(*map(range, ps)):
        ds = [prod(p for p, r in zip(ps, rs) if x % p == r) for x in S]
        for hist, d in zip(histogramas, ds):
            hist.append(d)
        ds.sort()
        for k in range(len(ds)+1):
            optimo = prod(ds[:k])
            dual = max(Q(v**k*prod(d for d in ds if d < v), v**sum(d < v for d in ds))
                       for v in set(ds) | {1})
            exigir(optimo == dual, "tamaño exacto")
            casos += 1
    for hist in histogramas:
        for umbral in (1, 2, 3, 4, 5, 7):
            peso = sum(Q(8, sum(gcd(j, d) == 1 for j in range(1, d+1)))
                       for d in range(1, umbral+1) if d % 4)
            cuenta = sum(d <= umbral for d in hist)
            if umbral <= 5 or fallo == "cola":
                exigir(cuenta == peso, "cola")
            else:
                exigir(cuenta < peso, "cola")
    return casos


def bloques(fallo=""):
    """M=216, a0=3/5, a=9/10. El primer L admisible es 36."""
    M = 216
    ps = [p for p in primos(M) if p**5 > M**3]
    casos = 0
    for i in (0, 1, 2):
        z = {p: (p*i//3+i*i) % p for p in ps}
        tocados = union(M, ps, z.values())
        for L in range(36, M+1):
            exigir(L**3 >= M**2 and (L != 36 or L**3 == M**2), "longitudes")
            franjas = [p for p in primos(L) if p**10 > L**9]
            mascara = (1 << L)-1
            k, b = min((((tocados >> b) & mascara).bit_count(), b)
                       for b in range(0, M-L+1, L))
            corr = 0 if fallo == "bloque" else b
            u = union(L, franjas, [(z[p]-corr) % p for p in franjas])
            exigir(not u & ~(tocados >> b) and k*M <= 2*L*tocados.bit_count(), "bloque")
            casos += 1
    return casos


def principal():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--self-test", action="store_true")
    if cli.parse_args().self_test:
        pruebas = [(escalas, "densidad"), (perfiles, "pendiente"), (margenes, "margen"),
                   (traslados, "extremo"), (filas, "parejas"), (dos_medias, "cancelación"),
                   (levantamientos, "cero"), (costes, "cola"), (bloques, "bloque")]
        for prueba, causa in pruebas:
            try:
                prueba(causa)
            except Fallo as error:
                exigir(str(error) == causa, "otro fallo en " + causa)
            else:
                raise Fallo("no se detectó " + causa)
        print("VIOLATION:", ", ".join(causa for _, causa in pruebas))
        return 10
    euler()
    print("CONTROL_OK", escalas(), perfiles(), margenes(), traslados(), filas(),
          dos_medias(), levantamientos(), costes(), bloques())
    return 0


if __name__ == "__main__":
    raise SystemExit(principal())
