#!/usr/bin/env python3
"""B-370. Pruebas independientes de los pasos finitos, con aritmética exacta."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as R
from functools import cache
from itertools import product
from math import comb, factorial, gcd, isqrt, prod


class Violacion(ValueError):
    """Una prueba matemática ha dado un resultado incompatible."""


def exigir(condicion, causa):
    if not condicion:
        raise Violacion(causa)


@cache
def primos(n):
    return tuple(i for i in range(2, n + 1) if all(i % j for j in range(2, isqrt(i) + 1)))


@cache
def divisores(n):
    return tuple(i for i in range(1, n + 1) if n % i == 0)


@cache
def mu(n):
    return 1 if n == 1 else -sum(mu(d) for d in divisores(n)[:-1])


@cache
def phi(n):
    return sum(mu(n // d) * d for d in divisores(n))


def margen(error):
    # Dos polinomios inferiores sobre 0 <= t <= 2/3 para log(1+t)/(2+t).
    def log_sup(x):
        u = 1 - 1 / x
        return sum(u**j / j for j in range(1, 80)) + u**80 / (80 * (1 - u))

    gamma = sum(R(1, j) for j in range(1, 2049)) - R(1, 4098)
    gamma -= 11 * sum(R(1, j * 2**j) for j in range(1, 61))
    g = R(577216, 10**6)
    e0 = R(561459, 10**6)
    exigir(gamma < g and sum((-g)**i / factorial(i) for i in range(14)) > e0, "Euler")
    H, c, a = R(8, 3), R("0.15675"), R("0.582")
    v = H - 1
    rho = 1 - log_sup(H) + sum(
        (-1)**(j + h + 1) * (H - 2)**(j + h + 1) / (j * (j + h + 1) * 2**(h + 1))
        for j in range(1, 61) for h in range(30)
    )
    I = [(v**j * (1 - log_sup(v)) + (v**j - 1) / j) / j for j in range(1, 13)]
    D = e0 * sum(c**k * (H**(k + 1) * rho + sum(comb(k, j) * I[j] for j in range(k + 1)))
                 / (k + 1) for k in range(12 - (error == "perfil")))
    umbral = R("1.1612631")
    exigir(D > umbral, "perfil")
    e = sum(R(1, factorial(i)) for i in range(9))
    B = 1 - R(1, 99999)
    delta = 1 - R("1.16125") / (umbral * B)
    exigir(c * H == 1 - a and a * e / (1 + a) > 1 + R(1, 50000), "fila")
    exigir(delta > R(1, 10**6) and 1 - R("1.16125") / umbral > R(1, 10**5), "corte")
    exigir(14 * 21 * 3**7 < (10**16 - 1) * (1 - B)**2 and R(2, 3) + 2*c < 1, "escalas")
    return int(10**10 * D), str(delta)


def ofertas(error):
    # Pareja orientada (r,r+1). Se admite elegir a veces solo la referencia.
    P = (2, 3, 5, 7)
    A = tuple(x for x in range(1, 14) if (x + 4) % 11 and (x + 4) % 13)

    def supervivencia(S):
        return prod((R(p - 1, p) for p in S), start=R(1))

    def mejor(S):
        return max(sum(all(x % p != r for p, r in zip(S, plan)) for x in A)
                   for plan in product(*(range(p) for p in S)))

    techo = R(mejor(P), len(A)) / supervivencia(P)
    valor = R(1)
    for S in (P[::2], P[1::2]):
        n, m, q = len(A), mejor(S), supervivencia(S)
        valor *= (R(m, n) / q)**m * (R(n - m, n) / (1 - q))**(n - m)
    exigir(1 < valor <= techo**len(A), "bloques")
    cruces = 0
    ganancia = final = R(0)
    epsilon = R(1, 8)
    for vector in product(*(range(p) for p in P)):
        restos = dict(zip(P, vector))
        libres, S, masa, minimo = A, list(P), R(1), R(1)
        while S and libres:
            p = S.pop(len(libres) % len(S))
            i = restos[p]
            h = Counter(x % p for x in libres)
            j = (i + 1) % p
            r = j if h[j] < h[i] and len(S) != 3 else i
            den = 1 if error == "deriva" else R(p - 1, p)
            ganancia += masa * R(h[i] - h[r], len(libres)) / den
            libres = tuple(x for x in libres if x % p != r)
            masa = R(len(libres), len(A)) * supervivencia(S) / supervivencia(P)
            minimo = min(minimo, masa)
            exigir(masa <= techo, "completar")
        final += masa
        cruces += minimo <= 1 - epsilon
    exigir(ganancia > 0 and final == prod(P) + ganancia, "deriva")
    exigir(0 < R(cruces, prod(P)) <= (techo - 1) / (techo - 1 + epsilon), "parada")
    return prod(P), cruces, str(ganancia / prod(P))


def prefijos(error):
    # Cada primo está acertado, fallado, usado para eliminar o aún libre.
    M, P = 487, (3, 5, 7)
    altos = prod(primos(M)) // 210
    A = tuple(x for x in range(1, M + 1) if gcd(x + M, altos) == 1)
    prefijos_vivos = completaciones = parejas = 0
    for clases in ((1, 2, 0), (0, 0, 0), (2, 4, 6)):
        clase = dict(zip(P, clases))
        for estado in product(range(4), repeat=len(P)):
            T, F, C, U = [tuple(p for p, s in zip(P, estado) if s == i) for i in range(4)]
            d = prod(T)
            if d * max(P) > M:
                continue
            progresion = [x for x in range(1, M+1) if all(x % p == clase[p] for p in T)]
            J = [i for i, x in enumerate(progresion, 1)
                 if x in A and all(x % p != clase[p] for p in F+C)]
            if not J:
                continue
            H = len(progresion)
            for q in primos(H):
                if q > 2 and q not in T + U:
                    exigir(len({i % q for i in J}) < q, "clases inducidas")
            pendientes = U if error == "reponer" else U + T
            suma = 0
            for restos in product(*(range(p) for p in pendientes)):
                suma += sum(all(i % p != r for p, r in zip(pendientes, restos)) for i in J)
                completaciones += 1
            razon = R(d * len(J) * prod(C + F), len(A) * phi(prod(C + F)))
            exigir(razon == R(d * suma * prod(P), len(A) * phi(prod(P)) * prod(pendientes)),
                   "reponer")
            prefijos_vivos += 1
            parejas += len(T) > 1
    exigir(parejas > 0, "dos aciertos")
    return prefijos_vivos, parejas, completaciones


def consultas(error):
    # Evaluación exacta de un suceso con continuación real tras el corte.
    P = (3, 5, 7)
    negativos = cortes = 0

    def nodo(S, estado):
        p = S[estado % len(S)]
        k = p if len(S) == 3 else 1 + estado % 3
        return p, k, tuple(q for q in S if q != p)

    def resultado(x, S, estado):
        if not S:
            return int(estado % 7 in (0, 3, 4))
        p, k, resto = nodo(S, estado)
        i = (x - estado) % p
        return resultado(x, resto, 5 * estado + (i + 1 if i < k else 0))

    def expansion(x, S, estado, d):
        nonlocal negativos, cortes
        if d >= 7 or not S:
            cortes += bool(S)
            return R(resultado(x, S, estado)), R(1)
        p, k, resto = nodo(S, estado)
        valor = compensado = R(0)
        for i in range(k):
            if (x - estado) % p != i:
                a, b = expansion(x, resto, 5 * estado, d)
                valor += a
                compensado += b
                continue
            a, b = expansion(x, resto, 5 * estado + i + 1, d * p)
            u, v = expansion(x, resto, 5 * estado, d * p)
            negativos += k > 1
            valor += k * a + (1 if error == "signo" else -1) * (k - 1) * u
            compensado += (2 * k - 1) * (k * b + (k - 1) * v)
        factor = 1 + R((3 if error == "cuadrado" else 4) * k * (k - 1), p)
        return valor / k, compensado / (k * factor)

    segundo = R(0)
    for x in range(prod(P)):
        valor, peso = expansion(x, P, 0, 1)
        exigir(valor == resultado(x, P, 0), "signo")
        segundo += peso
    exigir(negativos and cortes and segundo == prod(P), "cuadrado")
    # El producto sobrepasa 1/2 y 2/3 en la misma consulta.
    M, d = 2**30, 23 * 31 * 43
    exigir(all(p in primos(64) and p > 8 for p in (23, 31, 43, 53)), "franja")
    exigir(d**2 < M and (53 * d)**3 > M**2 and (53 * d)**5 <= M**4, "sobrepaso")
    extremo = R(1, 5 if error == "sobrepaso" else 6)
    exigir(1 / (R(1, 2) - extremo) <= 3 and 16*6*extremo**2 > 1, "sobrepaso")
    return negativos, cortes, 53 * d


def maximal(error):
    # D=12, B=70. Dos cadenas, dos coordenadas externas, potencias compartidas.
    D, B = 12, 70
    cadena = tuple(a * b for a in (1, 2, 4) for b in (1, 3))
    variables = (1, 5, 7)
    proyecciones = disjuntas = grandes = 0
    for q in divisores(D * B**2):
        externo = q
        while gcd(externo, D) > 1:
            externo //= gcd(externo, D)
        partes = {externo // gcd(externo, v) for v in variables}
        j = sum(externo % p == 0 for p in (5, 7))
        exigir(len(partes) <= j + 1 and (not j or min(partes) >= 2**(j - 1)), "exteriores")
        for d in cadena:
            for h in divisores(B):
                activos = [p for p in variables[1:] if d*p*h % q == 0 and d*h % q != 0]
                exigir(len(activos) <= 1, "ortogonalidad")
                disjuntas += bool(activos)
            for v in variables:
                t = d * v
                k = q // gcd(q, t)
                for l in divisores(B):
                    n = t // gcd(t, l) if error == "potencia" else t
                    valor = sum(mu(l // h) for h in divisores(l) if n*h % q == 0)
                    exigir(valor == (k == l), "potencia")
                    proyecciones += 1
    # (45)-(47) en cada frecuencia, incluyendo q no libre de cuadrados.
    m = D * B

    def multiplicador(n, t):
        k = n // gcd(n, t)
        return R(mu(k), phi(k)) if B % k == 0 else R(0)

    for q in (11, 13, 121, 143):
        for n in divisores(m * q):
            for d in cadena:
                valor = sum(mu(q // v) * multiplicador(n, d*v) for v in divisores(q))
                residual = n if error == "residual" else n // gcd(n, m)
                exigir(valor == (residual == q) * multiplicador(n, d*q), "residual")
                grandes += 1
    exigir(disjuntas > 0, "coordenadas")
    return proyecciones, disjuntas, grandes


def hamming(error):
    # Se pondera cada patrón por su número exacto de restos CRT.
    P = tuple(p for p in primos(47) if p != 2)
    D = prod(P)

    def sindrome(v):
        s = 0
        for i in range(7):
            if v & (1 << i):
                s ^= i + 1
        return s

    def bloqueado(v):
        return not (sindrome(v) or sindrome(v >> 7))

    pesos = [prod((p + 1 - 2*((v >> i) & 1)) // 2 for i, p in enumerate(P))
             for v in range(1 << 14)]
    exigir(sum(pesos) == D, "período")
    clases = set()
    for v in range(1 << 14):
        i = (sindrome(v) or 1) - 1
        j = (sindrome(v >> 7) or 1) + 6
        if error == "síndrome":
            i = (i + 1) % 7
        clases.add(D // (P[i] * P[j]))
        grupo = [v ^ (a << i) ^ (b << j) for a, b in product((0, 1), repeat=2)]
        total = sum(pesos[r] for r in grupo)
        fuera = sum(pesos[r] for r in grupo if not bloqueado(r))
        exigir(4 * fuera * P[i] * P[j] <= 3 * total * (P[i] + 1) * (P[j] + 1), "síndrome")
    M = 2048
    U = [x for x in range(1, M + 1)
         if bloqueado(sum(((x % p) % 2) << i for i, p in enumerate(P)))]
    altos = [p for p in primos(M) if p > M // 2]
    exigir(len(clases) == 49 and 0 < len(U) < len(altos), "reserva")
    filas = {p: x % p for x, p in zip(U, altos)}
    cubiertos = {x for p, r in filas.items() for x in range(1, M+1) if x % p == r}
    exigir(set(U) <= cubiertos and len(cubiertos) <= 2*len(U), "borrado")
    return len(pesos), len(clases), len(U), len(cubiertos)


def digitos(error):
    # Condicionar en dB deja libre la cifra siguiente de 5. DB la congela.
    M, d, B = 1049, 10, 6
    D = 5 * d
    altos = prod(primos(M)) // 210
    A = [x for x in range(1, M + 1) if gcd(x + 1903, altos) == 1]
    distintas = centros = 0
    for z0 in range(d * B):
        T = [(x + z0) // d for x in A if (x + z0) % d == 0 and gcd((x + z0) // d, B) == 1]
        tabla = []
        for i in range(35):
            z = z0 + i * d * B
            U = sum((x + z) % d == 0 and gcd((x + z) // d, 210) == 1 for x in A)
            exigir(U == sum(gcd(t + B * i, 35) == 1 for t in T), "reordenar")
            tabla.append(U)
            centros += 1
        exigir(sum(tabla) == 24 * len(T), "media inicial")
        for r in range(D // d):
            sin_cinco = sum((t + B*r) % 5 != 0 for t in T)
            parcial = sum(tabla[r::5])
            exigir(parcial == 6 * sin_cinco, "última cifra")
            distintas += parcial * 5 != 24 * len(T)
            if error == "condicionar":
                exigir(parcial * 5 == 24 * len(T), "condicionar")
    exigir(distintas > 0, "prefijar")
    # M=2, A={1}. El salto de 1 a 2 comparte el primo del primer recorte.
    def g(h, z):
        return h * int((1 + z) % (2 * h) == h)

    exigir(g(1, 0) == 1 and g(2, 0) + g(2, 2) == 0, "salto")
    return centros, distintas


def valuacion(n, p):
    h = 0
    while n % p == 0:
        n //= p
        h += 1
    return h


def fases(error):
    # Evaluación por potencias en precisión doble, independiente de la serie.
    totales = pasos = 0
    for k in (2, 3, 5, 7, 11):
        componentes = ((2, 250), (3, 300), (5, 370), (11, 0))
        if k == 11:
            componentes = ((2, 1196), (3, 1), (11, 0))
        datos = [(p, j, (2*j + 2*k) // (2*k + 1) + 2) for p, j in componentes]
        W = prod(p**l for p, j, l in datos)
        orden = 1
        coef = R(0)
        valores = [R(0) for _ in range(k + 3)]
        for p, j, l in datos:
            if j <= l:
                continue
            n = p**j
            h = W * pow(13, -1, n)
            pot = [R((-1)**(i+1) * h**i, i) for i in range(1, k + 1)]
            enteros = [a.numerator * pow(a.denominator, -1, n) % n for a in pot]
            coef += R(enteros[-1], n)
            correccion = 0 if error == "fase" else valuacion(k, p)
            orden *= p**max(j - k*l + correccion, 0)
            for x in range(len(valores)):
                t = pow(1 + h*x, n, n*n) - 1
                exigir(t % n == 0, "precisión")
                log = t // n
                exigir(log == sum(a * x**i for i, a in enumerate(enteros, 1)) % n,
                       "polinomio")
                valores[x] += R(log, n)
                totales += 1
        exigir(coef.denominator == orden, "fase")
        exigir(factorial(k) < orden, "orden")
        for _ in range(k):
            valores = [b - a for a, b in zip(valores, valores[1:])]
            pasos += 1
        exigir(all(v % 1 == factorial(k) * coef % 1 != 0 for v in valores), "diferencias")
    return totales, pasos


def caracteres(n):
    # Para n divisor de 120, exponentes de i sobre cada grupo de unidades.
    factores = [m for m in (4, 8, 3, 5) if n % m == 0]
    for parametros in product(*(range(4 if m == 5 else 2) for m in factores)):
        tabla = {}
        for r in range(n):
            if gcd(r, n) > 1:
                continue
            fase = 0
            for m, j in zip(factores, parametros):
                if m == 5:
                    fase += j * (1, 2, 4, 3).index(r % 5)
                elif m == 8:
                    fase += 2*j * (r % 8 in (3, 5))
                else:
                    fase += 2*j * (r % m != 1)
            tabla[r] = fase % 4
        yield tabla


def multiplicativa(error):
    M, m = 4096, 120
    P = (7, 11, 13, 17, 19, 23, 29)
    criba = {1: 1}
    for p in P:
        criba.update({p*d: -a for d, a in criba.items() if p*d <= 2*M})
    original = Counter(y % m for y in range(M+1, 2*M+1) if gcd(y, prod(P)) == 1)
    perfiles = bloques = unidades = 0

    def energia(c, chi):
        a = [0] * 4
        for r, i in chi.items():
            a[i] += c[r]
        return (a[0]-a[2])**2 + (a[1]-a[3])**2

    for g in divisores(m):
        n = m // g
        caracteres_n = list(caracteres(n))
        U = list(caracteres_n[0])
        exigir(len(caracteres_n) == len(U) == phi(n), "unidades")
        unidades += len(U)
        reconstruido = Counter()
        for d, peso in criba.items():
            a = d if error == "mcd" else d*g
            for x in range(M//a + 1, 2*M//a + 1):
                if gcd(x, n) == 1:
                    reconstruido[d*x % n] += peso
        exigir(all(reconstruido[r] == original[g*r % m] for r in U), "mcd")
        for j in range(14):
            D = 1 << j
            A, B, C = Counter(), Counter(), Counter()
            for d, peso in criba.items():
                if D <= d < 2*D:
                    A[d % n] += peso
            for t in range(M//(g*D) + 1, 2*M//(g*D) + 1):
                if gcd(t, n) == 1:
                    B[t % n] += 1
            for x in A:
                for y in B:
                    C[x*y % n] += A[x] * B[y]
            exigir(abs(sum(B.values()) - R(M*phi(n), g*D*n)) <= len(divisores(n)), "principal")
            resto = sum(energia(A, chi) * energia(B, chi)
                        for chi in caracteres_n[0 if error == "Parseval" else 1:])
            exigir(resto == phi(n) * sum(v*v for v in C.values()) - sum(C.values())**2, "Parseval")
            perfiles += len(caracteres_n)
            bloques += 1
    return unidades, bloques, perfiles


def cadenas(error):
    # En cada paso se cambia el centro entero, conservando todas las demás cifras.
    M, z = 511, 365879
    P = prod(primos(M))
    planes = ((5, 2), (7, 1), (11, 3), (13, 2), (17, 1))

    def exponente(p, d):
        j = 1
        while d*p**(j+1) <= M:
            j += 1
        return j

    # Para observar todos los t hacen falta sus potencias, incluidas las ajenas a las cadenas.
    periodo = P * prod(p**exponente(p, 1) for p in primos(M))
    if error == "período":
        periodo = 6 * P * prod(p**exponente(p, 1) for p, _ in planes)

    def cuenta(t, z0, m=P):
        primero = 1 + (-z0-1) % t
        return t * sum(gcd((z0 + x) // t, m) == 1 for x in range(primero, M+1, t))

    def contraste(anterior, nuevo, p, i):
        # Si la valuación de t es mayor, hasta la progresión inicial puede cambiar.
        contrastes = diferencias = 0
        for t in range(1, M+1):
            if valuacion(t, p) != i:
                continue
            exigir((nuevo - anterior) % t == 0, "período")
            cambio = abs(cuenta(t, anterior) - cuenta(t, nuevo))
            tope = t * ((M + t*p - 1) // (t*p))
            exigir(cambio <= (0 if error == "promedios" else tope), "promedios")
            contrastes += 1
            diferencias += cambio > 0
        return contrastes, diferencias

    anterior = z
    z += periodo // 5**(exponente(5, 1) + 1)
    contrastes, diferencias = contraste(anterior, z, 5, 0)
    guardados = {t: cuenta(t, z) for t in (1, 2, 3, 6)}
    nodos = total = cierres = 0
    for p, d in planes:
        ultimo = exponente(p, d)
        for i in range(1, ultimo + 1):
            t = d * p**i
            actual = cuenta(t, z, P // p)
            paso = periodo // p**(exponente(p, 1) + 1 - i)
            hijos = [cuenta(t*p, z + paso*r, P // p) for r in range(p)]
            exigir(sum(hijos) == p*actual, "descendencia")
            for r, h in enumerate(hijos):
                b = cuenta(t, z + paso*r)
                exigir(p*b == p*actual - h, "descuento")
                total += 1
            elegir = min if i == ultimo and error != "terminal" else max
            hijo = elegir(hijos)
            anterior = z
            z += paso * hijos.index(hijo)
            ensayos, cambios = contraste(anterior, z, p, i)
            contrastes += ensayos
            diferencias += cambios
            if i == ultimo:
                exigir(hijo <= actual, "terminal")
                cierres += 1
            else:
                exigir(hijo >= actual, "ascenso")
            guardados[t] = cuenta(t, z)
            exigir(all(cuenta(a, z) == v for a, v in guardados.items()), "centro único")
            nodos += 1
    for p in (1, 5, 7, 11, 13, 17):
        for j in range(10):
            t = p * 2**j
            exigir(2 * cuenta(t, z, P//2) == 2 * cuenta(t, z) + cuenta(2*t, z, P//2), "paridad")
    exigir(diferencias > 0, "cambios reales")
    return nodos, total, cierres, len(guardados), contrastes, diferencias


PRUEBAS = (
    (margen, ("perfil",)),
    (ofertas, ("deriva",)),
    (prefijos, ("reponer",)),
    (consultas, ("signo", "cuadrado", "sobrepaso")),
    (maximal, ("potencia", "residual")),
    (hamming, ("síndrome",)),
    (digitos, ("condicionar",)),
    (fases, ("fase",)),
    (multiplicativa, ("mcd", "Parseval")),
    (cadenas, ("terminal", "período", "promedios")),
)


def principal():
    opciones = ArgumentParser(description=__doc__)
    opciones.add_argument("--self-test", action="store_true")
    if not opciones.parse_args().self_test:
        print("CONTROL_OK", *(prueba(None) for prueba, _ in PRUEBAS))
        return 0
    detectadas = []
    for prueba, motivos in PRUEBAS:
        for motivo in motivos:
            try:
                prueba(motivo)
            except Violacion as fallo:
                if str(fallo) != motivo:
                    raise
                detectadas.append(motivo)
            else:
                raise Violacion("Mutación no detectada " + motivo)
    print("VIOLATION:", ", ".join(detectadas))
    return 10


if __name__ == "__main__":
    raise SystemExit(principal())
