#!/usr/bin/env python3
"""B-374. Certificado racional y ensayos independientes de identidades finitas."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, factorial, gcd, isqrt, lcm, prod
import sys


class Fallo(ValueError):
    pass


def exigir(condicion, causa):
    if not condicion:
        raise Fallo(causa)


@cache
def logaritmo(x):
    """Serie de -log(1-z) para z=1-1/x."""
    exigir(1 <= x <= 3, "intervalo del logaritmo")
    z = 1 - Q(1, x)
    inferior = sum(z**i / i for i in range(1, 101))
    return inferior, inferior + z**101 / (101 * (1-z))


def integral_producto(p, q, t):
    """Integral en [0,t] de dos polinomios multiplicados, en orden ascendente."""
    coef = [Q(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            coef[i+j] += a*b
    valor = Q(0)
    for i in reversed(range(len(coef))):
        valor = t*(valor + coef[i]/(i+1))
    return valor


@cache
def integral_truncada(u, a, c):
    """Integra la serie de grado 15 cambiando el orden en la integral de Dickman."""
    R = (u-a)/c
    exigir(Q("1.70") < R <= Q(8, 3), "rango de R")
    # F(y) es la primitiva nula en 0 de los 16 términos. A(y)=F(y)/y.
    A = [(c/u)**i / (u*(i+1)) for i in range(16)]
    F = sum(a_i*R**(i+1) for i, a_i in enumerate(A))
    base = sum(a_i*(R**(i+1)-1)/(i+1) for i, a_i in enumerate(A))
    lo, hi = logaritmo(R)
    cotas = [F*(1-hi)+base, F*(1-lo)+base]
    if R > 2:
        # Con y=2+t, 0 <= t <= 2/3. Ambas series son alternantes.
        despl = [sum(A[i]*comb(i, j)*2**(i-j) for i in range(j, 16))
                 for j in range(16)]
        for lado in (0, 1):
            log1 = [Q(0)] + [Q((-1)**(j+1), j) for j in range(1, 81+lado)]
            inv = [Q((-1)**j, 2**(j+1)) for j in range(80+lado)]
            cotas[lado] += (F*integral_producto(log1, inv, R-2)
                            - integral_producto(log1, despl, R-2))
    return tuple(Q("0.561459")*x for x in cotas)


def cifras(fallo=None):
    a, c, s, q = Q("0.582"), Q("0.15675"), Q(3, 20), Q("0.151")
    h = Q("0.003" if fallo == "escala" else "0.001")
    exigir(a*sum(Q(1, factorial(i)) for i in range(1, 9)) > 1, "umbral crítico")
    exigir(c == (1-a)*Q(3, 8) and 7*c > 1 and s < q and q+2*h < c
           and a+q < 1 and c+2*s < 2, "escala")
    # H_n-log(n+1/2) decrece hacia gamma por convexidad de 1/x.
    x = Q(577216, 10**6)
    y = Q(1, 1024)
    exigir(sum(Q(1, j) for j in range(1, 513)) - 9*logaritmo(2)[0]
           - (y-y*y/2) < x, "Euler")
    exp = sum(x**j/factorial(j) for j in range(13)) + x**13/factorial(13)/(1-x/14)
    exigir(Q("0.561459")*exp < 1, "Mertens")
    potencia = 1 if fallo == "curvatura" else 2
    exigir(Q(3, 8)*(1-logaritmo(Q(5, 3))[1])/(c**potencia*a) > (a**-2-1)/c,
           "curvatura")
    cifras9 = []
    for v in [Q(0), Q("0.08"), Q("0.09"), Q("0.15")]:
        lo, hi = integral_truncada(1-v, a, c)
        exigir(0 < lo <= hi and hi-lo < Q(1, 10**13), "anchura del certificado")
        exigir(int(lo*10**9) == int(hi*10**9), "redondeo")
        cifras9.append(int(lo*10**9))
    exigir(cifras9 == [1161263838, 1203621726, 1204103088, 1168892211], "decimales")
    exigir(min(cifras9[::3]) > (1161300000 if fallo == "general" else 1161250000),
           "general")
    exigir(min(cifras9[1:3]) > (1204000000 if fallo == "banda" else 1203000000),
           "banda")
    return cifras9


@cache
def factores(n):
    resultado = []
    p = 2
    while p*p <= n:
        while n % p == 0:
            resultado.append(p)
            n //= p
        p += 1
    if n > 1:
        resultado.append(n)
    return tuple(resultado)


@cache
def mu(n):
    f = factores(n)
    return (-1)**len(f) if len(set(f)) == len(f) else 0


@cache
def phi(n):
    for p in set(factores(n)):
        n = n//p*(p-1)
    return n


@cache
def divisores(n):
    return tuple(d for d in range(1, n+1) if n % d == 0)


def conductores(fallo=None):
    """Momento con productos acotados y paso a caracteres inducidos."""
    momentos = 0
    for b in range(1, 6):
        productos = Counter(prod(t) for t in product(range(1, 7), repeat=b))
        for m, n in productos.items():
            expo = Counter(factores(m)).values()
            k = b if fallo == "momento" else b*b
            exigir(n*n <= prod(comb(e+k-1, e) for e in expo), "momento")
            momentos += 1

    ensayos = 0
    caracteres = [(3, {1}), (4, {1}), (8, {1, 7}), (12, {1, 11}), (15, {1, 2, 4, 8})]
    for r, positivos in caracteres:
        tabla = [0 if gcd(i, r) > 1 else (1 if i in positivos else -1)
                 for i in range(r)]
        exigir(sum(tabla) == 0 and all(tabla[i*j % r] == tabla[i]*tabla[j]
                for i, j in product(range(r), repeat=2)), "carácter inicial")
        for d in divisores(r)[:-1]:
            exigir(any(tabla[i] == -1 and (i-1) % d == 0 for i in range(r)),
                   "primitividad")
        for a in (1, 2, 3, 4, 5, 6, 9, 10, 14):
            q = a*r
            coef = [(d, mu(d)*(1 if fallo == "inducción" else tabla[d % r]))
                    for d in divisores(q) if gcd(d, r) == 1 and mu(d)]
            parciales = [0]
            real = 0
            for t in range(1, 2*q+1):
                valor = tabla[t % r]
                parciales.append(parciales[-1]+valor)
                real += valor if gcd(t, q) == 1 else 0
                exigir(real == sum(c*parciales[t//d] for d, c in coef), "inducción")
                ensayos += 1
    return momentos, ensayos


@cache
def ramanujan(d, t):
    return sum(k*mu(d//k) for k in divisores(gcd(d, t)))


def criba(fallo=None):
    """Masa armónica y Cauchy en los índices de progresiones de primos."""
    H, V = 16, 3000
    primos = [p for p in range(V+1, 3*V+1) if len(factores(p)) == 1]
    casos = 0
    for q in (1, 4, 6, 9):
        ds = [d for d in range(1, H+1) if mu(d) and gcd(d, q) == 1]
        exigir(sum(Q(1, phi(d)) for d in ds) >=
               Q(phi(q), q)*sum(Q(1, i) for i in range(1, H+1)), "masa de criba")
        for r in range(q):
            if gcd(r, q) != 1:
                continue
            B = [p//q for p in primos if p % q == r]
            for d in ds:
                raiz = -r*pow(q, -1, d) + (fallo == "raíz")
                exigir(all(ramanujan(d, (u-raiz) % d) == mu(d) for u in B), "raíz")
                energia = sum(k*mu(d//k)*sum(m*m for m in Counter(u % k for u in B).values())
                              for k in divisores(d))
                exigir(energia*phi(d) >= len(B)**2, "Cauchy")
                casos += 1
    return casos


@cache
def ordenes(tope, primos):
    lista = Counter()
    for k in range(5):
        for tupla in product(primos, repeat=k):
            D = prod(tupla)
            if D <= tope:
                lista[D, k, len(set(tupla)) == k] += 1
    return lista


def progresiones(fallo=None):
    """Compara la criba directa con la expansión ordenada y su cofactor móvil."""
    M, primos = 1513, (7, 11, 13, 17, 19)
    exigir(7**5 > 3*M, "orden de truncación")
    lista = ordenes(3*M, primos)
    clases = cortos = repetidos = 0
    for h in (M, M+5, 2*M-1):
        for q in (1, 2, 4, 5, 6, 8, 9, 10, 12, 18, 20, 25, 30, 36):
            libres = Counter()
            cuadrados = Counter()
            for m in range(h+1, h+M+1):
                if gcd(m, prod(primos)) == 1:
                    libres[m % q] += 1
                if any(m % (p*p) == 0 for p in primos):
                    cuadrados[m % q] += 1
            for r in range(q):
                g = gcd(r, q)
                modulo = q//g
                total = exceso = 0
                for (D, k, distintos), multiplicidad in lista.items():
                    a = h//(g*D)
                    b = (h+M)//(g*D)
                    if fallo == "longitud":
                        b = a + M//(g*D)
                    t0 = (r//g)*pow(D, -1, modulo) % modulo
                    cuenta = (b-t0)//modulo - (a-t0)//modulo
                    if k >= 2 and a < 2:
                        breve = (min(2, b)-t0)//modulo - (a-t0)//modulo
                        cortos += breve*multiplicidad
                        if fallo == "cofactor":
                            cuenta -= breve
                    if 2*g*D > M:
                        exigir(b <= 6, "tamaño variable tras dividir")
                    peso = 24 if fallo == "orden" else 24//factorial(k)
                    if distintos or fallo == "diagonal":
                        total += (-1)**k*peso*multiplicidad*cuenta
                    else:
                        exceso += peso*multiplicidad*cuenta
                        repetidos += multiplicidad*cuenta
                exigir(total == 24*libres[r], fallo or "inclusión y exclusión")
                exigir(exceso <= 24*16*cuadrados[r], "coste de la diagonal")
                clases += 1
    exigir(cortos*repetidos > 0, "casos frontera")
    return clases, cortos, repetidos


def cajas(fallo=None):
    """Caracteres complejos módulo 16. Cada par (a,b) representa a+ib."""
    coord = {(-1)**s*pow(5, v, 16) % 16: (s, v) for s, v in product(range(2), range(4))}
    raices = [(1, 0), (0, 1), (-1, 0), (0, -1)]

    def suma(a, b, lista):
        x = y = 0
        for n in lista:
            if n % 2:
                s, v = coord[n % 16]
                c, d = raices[(2*s*a+v*b) % 4]
                x, y = x+c, y+d
        return x, y

    def multiplica(z, w):
        x, y = z
        c, d = w
        return x*c-y*d, x*d+y*c

    caracteres = list(product(range(2), range(4)))
    columnas = [list(range(20, 48))]
    columnas += [[p for p in range(a+1, b+1) if len(factores(p)) == 1]
                 for a, b in ((16, 29), (19, 41), (32, 59), (21, 43), (18, 31), (39, 67))]
    hist = Counter({1: 1})
    productos = {ch: (1, 0) for ch in caracteres}
    pruebas = 0
    for k, columna in enumerate(columnas):
        nuevo = Counter()
        for u, m in hist.items():
            for n in columna:
                nuevo[u*n % 16] += m
        hist = nuevo
        energia = 0
        for ch in caracteres:
            z = suma(*ch, columna)
            productos[ch] = multiplica(productos[ch], z)
            energia += z[0]**2 + z[1]**2
        if k:
            exigir(energia <= 2*max(columna)**2, "segundo momento")
        if k >= 2:
            for r in coord:
                real = imaginaria = 0
                for ch in caracteres[1:]:
                    x, y = suma(*ch, [r])
                    a, b = multiplica(productos[ch], (x, y if fallo == "conjugación" else -y))
                    real, imaginaria = real+a, imaginaria+b
                exigir(imaginaria == 0 and real == 8*hist[r]-sum(hist[t] for t in coord),
                       "conjugación")
                pruebas += 1
    return pruebas


def primeras_clases(fallo=None):
    """Bonferroni en el cociente, incluso cuando d comparte los primos de la criba."""
    M, P = 179, 30
    pruebas = 0
    for h in (M, 2*M-1):
        A = [x for x in range(1, M+1) if gcd(x+h, 11*13) == 1]
        for j in range(20):
            z = h+(7 if fallo == "excepcional" else 343)*11*13*j
            for d in (1, 2, 4, 6, 9, 10, 14, 15, 21, 25, 30, 49, 98, 147):
                original = sum((x+z) % d == 0 and gcd((x+z)//d, P) == 1 for x in A)
                parcial = [0]*4
                for e in divisores(P):
                    q = lcm(d, e) if fallo == "multiplicidad" else d*e
                    g = gcd(h-z, q)
                    exigir((q//g) % 7 != 0, "excepcional")
                    parcial[len(factores(e))] += mu(e)*sum((x+z) % q == 0 for x in A)
                exigir(sum(parcial) == original and sum(parcial[:2]) <= original
                       <= sum(parcial[:3]), "multiplicidad")
                pruebas += 1
    return pruebas


def espectro(fallo=None):
    """Energía de (11) por el período real y por las sumas de Ramanujan."""
    M, D, P = 105, 49, 30
    U = [1, 2, 7, 9, 14, 30, 31, 42, 49, 70, 89, 105]
    modulos = [d for d in range(1, D+1) if len(factores(d)) <= 4]
    # Se multiplica V por M*phi(P) para trabajar con enteros.
    cuentas = {}
    franjas = [0]*3
    for d in modulos:
        periodo = d*P
        fila = [0]*periodo
        for x in U:
            for i in range(P):
                if gcd(i, P) == 1:
                    fila[(d*i-x) % periodo] += d*P
        cuentas[d] = fila
        delta = [sum(mu(d//e)*cuentas[e][z % (e*P)] for e in divisores(d))
                 for z in range(periodo)]
        directa = Q(sum(v*v for v in delta), periodo*phi(P)**2)
        suma = Q(0)
        inversa = {z % periodo: Q(0) for z in (0, 1, P-1, periodo-1, M, M+1)}
        for t in divisores(P):
            q = d*t
            if (fallo == "solape" and gcd(d, t) > 1) or (fallo == "constante" and q == 1):
                continue
            coef = Q(1 if fallo == "signo" else mu(t), phi(t))
            for p in (2, 3, 5):
                if d % p == 0 and t % p and fallo != "factor":
                    coef *= Q(p, p-1)
            for z in inversa:
                inversa[z] += coef*sum(ramanujan(q, (x+z) % q) for x in U)
            masa = sum(ramanujan(q, (x-y) % q) for x in U for y in U)
            exigir(masa >= 0, "positividad")
            suma += coef**2*masa
            franjas[0 if q <= isqrt(M) else 1 if q <= M else 2] += 1
        exigir(directa == suma, fallo or "Parseval")
        exigir(all(delta[z] == phi(P)*w for z, w in inversa.items()), "signo")

        dH = prod(p for p in factores(d) if p in (7, 11))
        hist = Counter(h % dH for h in range(M, 2*M))
        cota = M if fallo == "marginal" else M+dH
        exigir(max(hist.values())*dH <= cota, "marginal")
        real = sum(dH*hist[z % dH]*v*v for z, v in enumerate(delta))
        exigir(real <= cota*sum(v*v for v in delta), "energía bajo la ley real")
    # El átomo h=M al observar simultáneamente los módulos 49 y 11.
    parejas = Counter((h % 49, h % 11) for h in range(M, 2*M))
    cociente = parejas[(M % 49, M % 11)]*49*11
    exigir((cociente <= M+D) if fallo == "conjunta" else (cociente > M+D), "conjunta")
    exigir(all(franjas), "tres rangos")
    return len(modulos), franjas


def digitos(fallo=None):
    """Todos los levantamientos libres para dos primos, con las demás clases impuestas."""
    M = 211
    altos = prod(p for p in range(17, M+1) if len(factores(p)) == 1)
    primorial = 6*5*7*11*13*altos
    condiciones = supervivientes = 0
    for h in (M, 2*M-1):
        for d in (1, 4, 6, 9, 10, 11, 15, 25, 35, 49, 55, 77, 121, 175):
            parte = 11**factores(d).count(11)
            base = 6*d
            fijo = base*11*13
            salto = fijo*altos
            inv = pow(base//parte, -1, 11*13)
            inv_alto = pow(fijo, -1, altos)
            for r in range(h % parte, base, parte):
                # z=r módulo 6d, z=h módulo 11*parte y 13, z=-1 en primos altos.
                z = r + base*((h-r)//parte*inv % (11*13))
                z += fijo*((-1-z)*inv_alto % altos)
                exigir(z % base == r and (z-h) % (parte*11*13) == 0
                       and (z+1) % altos == 0, "compatibilidad")
                fila = range(1+(-r-1) % d, M+1, d)
                modulo11 = 11 if fallo == "fijados" else 11*parte
                N = sum(1 for x in fila if gcd((x+r)//d, 6) == 1 and (x+h) % modulo11
                        and (x+h) % 13 and gcd(x-1, altos) == 1)
                finales = [sum(gcd((x+z+j*salto)//d, primorial) == 1 for x in fila)
                           for j in range(35)]
                factor = 30 if fallo == "libres" and d % 5 == 0 else 24
                exigir(sum(finales) == factor*N, fallo or "media condicionada")
                for p in (5, 7):
                    paso = 35//p
                    for i in range(paso):
                        grupo = finales[i::paso]
                        exigir((max(grupo)-min(grupo))*d*p <= 2*(M+d*p),
                               "diferencias acotadas")
                condiciones += 1
                supervivientes += N
    exigir(supervivientes > 0, "muestra no vacía")
    return condiciones, supervivientes


PRUEBAS = [(cifras, "escala curvatura general banda"), (conductores, "momento inducción"),
           (criba, "raíz"), (progresiones, "longitud cofactor orden diagonal"),
           (cajas, "conjugación"), (primeras_clases, "multiplicidad excepcional"),
           (espectro, "solape constante factor signo marginal conjunta"), (digitos, "fijados libres")]


def main(args):
    if args not in ([], ["--self-test"]):
        return 2
    if not args:
        print("CONTROL_OK", *(funcion() for funcion, _ in PRUEBAS))
        return 0
    detectadas = []
    for funcion, fallos in PRUEBAS:
        for fallo in fallos.split():
            try:
                funcion(fallo)
            except Fallo as error:
                if str(error) != fallo:
                    raise
                detectadas.append(fallo)
            else:
                raise RuntimeError("Perturbación sin detectar en " + fallo)
    print("VIOLATION:", ", ".join(detectadas))
    return 10


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
