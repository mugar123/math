#!/usr/bin/env python3
"""Contrastes independientes de B-334. Cálculo entero o racional."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, isqrt, prod


class Fallo(ValueError):
    pass


def exigir(condicion, causa):
    if not condicion:
        raise Fallo(causa)


def primo(n):
    return n >= 2 and all(n % t for t in range(2, isqrt(n) + 1))


def partes(conjunto):
    datos = tuple(conjunto)
    return [frozenset(c) for i in range(len(datos) + 1) for c in combinations(datos, i)]


def masa(conjunto):
    return sum((F(1, p) for p in conjunto), F(0))


def holguras(fallo):
    # Cada letra griega se sustituye por el exponente exacto de n.
    u, v, b = map(F, ('.36790', '.36795', '.368'))
    H, B, K, D = map(F, ('.999', '.3661', '.105', '.260'))
    t, V, g, M, k = map(F, ('.95', '.12', '.006', '.002', '.001'))
    beta = (b - 1) / 2
    exigir(u * sum(F(1, factorial(j)) for j in range(9)) > 1, 'Euler')
    exigir(3*u > 1 > H > 2*b and 0 < u < v < b, 'extremos')
    exigir((b-u)/u < F('.001') and 3*(beta+b) < b, 'masa')
    if fallo == 'frecuencias':
        M = b - F('.296')
    inferior, superior = -b-g-3*(M+b-v), 3*M-v+3*(b-v)
    cuesta = max(b-V, b+(superior+V)/2, -(inferior+V)/2)
    cota = max(4*M, 4*M + cuesta, 4*M - 2*(H-t) + 1-2*u)
    exigir(2*b-t < -V and superior+V < 0 and cota < F('.257') < 1-2*v,
           'frecuencias')
    if fallo == 'cola':
        B = b-M
    exigir(b-M-B < 0 and B < v and beta+M < 0, 'cola')
    exigir(2*b+2*beta+M-v < 0 and v+beta > 0 and K < u and K+B < D+v,
           'restos')
    costes = (2*b+2*M-g+2*beta, 2*b+3*B+2*K+3*beta+3*M-H,
              b+2*B+K+D+2*beta+2*M-2*v)
    exigir(max(costes) < F('.1035') < b-1+2*v, 'aristas')
    fila = 1-2*u
    vecino = beta+M+fila
    exigir(vecino+k+F('.02') < 0 and 1-2*v > F('.257')+2*k, 'recorte')
    conflictos = (3*(beta+M)+fila+1+2*k, 4*(beta+M)+2-2*u+4*k)
    exigir(max(conflictos) < b and H+2*beta < b, 'conflictos')
    datos = (inferior, superior, cuesta, cota, *costes, *conflictos)
    return tuple(int(100000*x) for x in datos)


def curvas(fallo):
    # Enteros en el tramo móvil, incluido el caso de un solo modo activo.
    q, l = 11, 13
    tramo = range(14, 31)
    modos = list(product(range(-2, 3), repeat=2))
    modos.remove((0, 0))
    escala = 2200
    exigir(2*30**2 < escala, 'unicidad')
    aciertos = libres = diferencias = 0
    for (a, b), (s, t) in product(modos, repeat=2):
        A = a*l+b*q
        exigir(A != 0, 'modo fijo')
        datos = [(m, j) for m in tramo for j in tramo
                 if escala*abs(A*m*j + (s*j+t*m)*q*l) <= q*l*m*j]
        if not s or not t:
            exigir(len({m if s else j for m, j in datos}) <= 1, 'modo nulo')
            if datos:
                exigir(len(datos) == len(tramo), 'modo nulo')
            libres += len(datos)
            continue
        alfa = F(A, q*l)
        f = {m: -t*m/(alfa*m+s) for m in tramo if alfa*m+s}
        exigir(len({m for m, j in datos}) == len(datos), 'unicidad')
        for m, j in datos:
            error = abs(alfa + F(s, m) + F(t, j))
            exigir(abs(f[m]-j) == m*j*error/abs(alfa*m+s) <= F(2*j*j, escala),
                   'distancia')
            aciertos += 1
        for m in range(14, 29):
            den = [alfa*i+s for i in range(m, m+3)]
            if min(den) <= 0 <= max(den):
                continue
            segunda = f[m+2] - 2*f[m+1] + f[m]
            numerador = 2*s*t*(1 if fallo == 'curvatura' else alfa)
            exigir(segunda*prod(den) == numerador, 'curvatura')
            diferencias += 1
    exigir(min(aciertos, libres, diferencias) > 0, 'sin casos')
    return aciertos, libres, diferencias


def dispersion(fallo):
    # Identidad polinómica evaluada en un cuerpo finito. No se comparan
    # magnitudes complejas aquí. H contiene periodos de dos etiquetas.
    P, raiz, H, M = 20021, 81, 157, 3
    qs = (5, 7, 11, 13)
    b = dict(zip(qs, (2, -3, 5, 1)))  # desplazamientos después de restar B/2
    d = prod(qs)
    exigir(primo(P) and pow(raiz, d, P) == 1 and
           all(pow(raiz, d//q, P) != 1 for q in qs), 'orden')
    valores = [pow(raiz, j, P) for j in range(d)]

    def caracter(i):
        return valores[i % d]

    def nucleo(q, T):
        z = (b[q]+T)*(d//q)
        return sum(caracter((i-j)*z) for i in range(M) for j in range(M))

    # Escala M^2 para cada factor, H^2 para la ley del traslado.
    pares = ((5, 7), (7, 11), (11, 13))
    pesos = {}
    for T in range(1-H, H):
        pesos[T] = [nucleo(q, T)*nucleo(l, T) - M*M for q, l in pares]
    medias = [sum((H-abs(T))*v[i] for T, v in pesos.items()) % P for i in range(3)]
    salida = []
    for i, j in product(range(3), repeat=2):
        exacto = sum((H-abs(T))*v[i]*v[j] for T, v in pesos.items()) % P
        expansion = 0
        for h in product(range(1-M, M), repeat=4):
            if h[:2] == (0, 0) or h[2:] == (0, 0):
                continue
            if fallo == 'modo' and 0 in h:
                continue
            indices = [(a*(d//q), b[q]) for a, q in zip(h, pares[i]+pares[j])]
            fase = sum(r*z for r, z in indices)
            paso = sum(r for r, z in indices)
            if paso % d:
                w = (caracter(paso*H)-1)*pow(caracter(paso)-1, -1, P) % P
                triangular = (w*w*caracter((1-H)*paso)) % P
            else:
                triangular = H*H
            expansion += prod(M-abs(a) for a in h)*caracter(fase)*triangular
        if fallo == 'independencia' and (i, j) == (0, 2):
            expansion = medias[i]*medias[j]*pow(H*H, -1, P)
        exigir(expansion % P == exacto, fallo or 'desarrollo')
        salida.append(exacto)
    exigir((salida[2]*H*H-medias[0]*medias[2]) % P != 0, 'dependencia')
    return salida[0], salida[1], salida[2]


def diagonal(fallo):
    # Un color p y una etiqueta q comunes a 24 sitios distintos.
    n, p, q = 2_000_000, 137, 317
    R = [t for t in range(p, q) if primo(t)][:25]
    Q = [t for t in range(q, 560) if primo(t)][:26]
    sitios = [(j*p*q, R[j], Q[j]) for j in range(1, 25)]
    clases = {p: 0, q: 0, Q[-1]: 0}
    for x, s, l in sitios:
        clases[s], clases[l] = x % s, x % l
    exigir(prod(R[:3]) > n > sitios[-1][0] and 2*masa(Q) >= masa(R), 'banda')
    coef = {}
    for x, s, l in sitios:
        r = [a for a in R if x % a == clases[a]]
        d = [a for a in Q if x % a == clases[a]]
        exigir(r == [p, s] and d == [q, l], 'incidencia')
        for t in r:
            coef[t] = coef.get(t, F()) + F(1, len(r)**2)
    exigir(all(b == F(1, 4) for s, b in coef.items()
               if s != p or fallo == 'diagonal'), 'diagonal')
    exigir(coef[p] == 6, 'presencia')
    return len(sitios), int(coef[p])


def ejemplo():
    R, Q = (11, 13, 17, 19, 23, 29), (31, 37, 41, 43, 47)
    clases = dict(zip(R+Q, (1, 1, 1, 342, 342, 144, 1, 1, 342, 144, 144)))
    filas = []
    exigir(prod(R[:3]) > 2400, 'terna')
    for x in range(1, 2401):
        r, d = [tuple(p for p in U if (x-clases[p]) % p == 0) for U in (R, Q)]
        if len(r) >= 2 and 2 <= len(d) <= 2*len(r)*masa(Q)/masa(R):
            filas.append((x, frozenset(d), frozenset(r)))
    exigir([x for x, e, r in filas] == [1, 144, 342], 'sitios')
    return R, Q, filas


def recorte(fallo):
    R, Q, filas = ejemplo()
    # Pesos de ensayo condicionados, con una coordenada realmente apartada.
    rho = dict(zip(Q, map(F, ('2', '2', '1/2', '1/2', '1'))))
    beta = F(1, 4)
    pesos = [prod(rho[q] for q in e) for x, e, r in filas]
    u = [{p: F(p in r, len(r)) for p in R} for x, e, r in filas]

    def suma(p, coef):
        return sum(a*v[p] for a, v in zip(coef, u))

    def forma(c, permitidos):
        return [sum(c[p]*v[p] for p in permitidos)**2 for v in u]

    todo = [1]*len(filas)
    cota = max(p*suma(p, todo) for p in R)
    fuera = {p for p in R if p*suma(p, pesos) > 2*cota}
    exigir(fuera == {17}, 'apartado')
    buenos = set(R)-fuera
    error = sum(abs(sum((a-1)*v[p]*v[s] for a, v in zip(pesos, u)))
                for p, s in product(R, repeat=2))
    coste = sum(suma(p, pesos) for p in fuera)
    exigir(coste <= 2*error, 'fila pesada')
    muestras = []
    for S in partes(Q):
        pr = prod(beta*rho[q] if q in S else 1-beta*rho[q] for q in Q)
        xi = [int(e <= S) for x, e, r in filas]
        perdida = sum(suma(p, xi) for p in fuera)
        norma = max(p*suma(p, xi) for p in buenos)
        muestras.append((pr, xi, perdida, norma))
    exigir(sum(a for a, *_ in muestras) == 1 and
           sum(a*z for a, _, z, _ in muestras) == beta**2*coste, 'restauración')
    subidas = 0
    for U in partes(R):
        c = {p: int(p in U)-masa(U)/masa(R) for p in R}
        completa, parcial = forma(c, R), forma(c, buenos)
        cuadrado = sum(c[p]**2/p for p in buenos)
        media = F(0)
        for pr, xi, perdida, norma in muestras:
            total = sum(a*t for a, t in zip(completa, xi))
            queda = sum(a*t for a, t in zip(parcial, xi))
            exigir(queda <= norma*cuadrado, 'norma')
            exigir(abs(total-queda) <= 2*perdida, 'coste')
            if fallo == 'monotonía':
                exigir(queda <= total, 'monotonía')
            subidas += int(queda > total)
            media += pr*queda
        exigir(media == beta**2*sum(a*t for a, t in zip(parcial, pesos)), 'media')
    exigir(subidas > 0, 'prueba sin subida')
    return len(muestras), subidas, str(coste), str(error)


def redondeo(fallo):
    R, Q, filas = ejemplo()
    k = 2
    urnas = [list(map(frozenset, combinations(r, k))) for x, e, r in filas]
    cuenta = visitas = simples = dobles = 0
    esperados = [F(), F()]
    for i, j in combinations(range(len(filas)), 2):
        _, e, r = filas[i]
        _, f, s = filas[j]
        grado = 1 if e & f else 2
        esperados[grado-1] += (F(comb(k, grado)**2, comb(len(r), grado)*comb(len(s), grado))
                               * comb(len(r & s), grado))
    for salida in product(*urnas):
        cuenta += 1
        perdidos = set()
        for i, j in combinations(range(len(filas)), 2):
            inter = len(salida[i] & salida[j])
            comparten = bool(filas[i][1] & filas[j][1])
            conflictos = inter if comparten else comb(inter, 2)
            if comparten:
                simples += conflictos
            else:
                dobles += conflictos
            if conflictos and (comparten or fallo != 'dos colores'):
                perdidos.update((i, j))
        vivos = set(range(len(filas)))-perdidos
        for i, j in combinations(vivos, 2):
            exigir(len(salida[i] & salida[j]) <= int(not (filas[i][1] & filas[j][1])),
                   'dos colores')
        for Y in partes(vivos):
            visitas += 1
            desvio = {p: sum(p in salida[i] for i in Y)-F(k*len(Y), p)/masa(R)
                       for p in R}
            exigir(sum(desvio.values()) == 0 and
                   sum(map(abs, desvio.values())) == 2*max(sum(desvio[p] for p in U)
                                                           for U in partes(R)), 'cuota')
    exigir([F(simples, cuenta), F(dobles, cuenta)] == esperados and min(esperados) > 0,
           'conflictos')
    return cuenta, visitas, simples, dobles


def filtros(fallo):
    Q = (31, 37, 41)
    K, D, B = 3, 2, 6
    exigir(K*B < D*min(Q), 'ventana de fases')
    cerca = dobles = validos = 0
    for x in product(range(1, B+1), repeat=3):
        if len(set(x)) < 3:
            continue
        b = dict(zip(Q, x))
        for q in Q:
            l, m = (a for a in Q if a != q)
            for h in range(-K, K+1):
                if not h:
                    continue
                c = h*(b[q]-b[l])*pow(l, -1, q) % q
                j = c if 2*c <= q else c-q
                exigir((h*(b[q]-b[l])-j*l) % q == 0 and
                       (h*(b[q]-b[l])-j*l) % l != 0, 'divisor')
                if abs(j) < D:
                    cerca += 1
                else:
                    N = c*l + (-1 if fallo == 'fase' else 1)*h*b[l]
                    exigir(0 <= N < q*l and (N-h*b[l]) % l == (N-h*b[q]) % q == 0, 'fase')
                    validos += 1
                for a in range(-K, K+1):
                    if not a:
                        continue
                    d = a*(b[q]-b[m])*pow(m, -1, q) % q
                    z = h*(b[q]-b[l])*m-a*(b[q]-b[m])*l
                    exigir(z % l and (c == d) == (z % q == 0), 'colisión')
                    dobles += int(c == d)
    exigir(min(cerca, dobles, validos) > 0, 'filtros')
    return cerca, dobles, validos


def covarianza(fallo):
    # Anexo. Se comparan todas las entradas, incluido el extremo k=r.
    pruebas = 0
    for r in range(2, 9):
        for k in range(1, r+1):
            urnas = list(combinations(range(r), k))
            t = F(r-k, k*(r-1))
            if fallo == 'reposición':
                t = F(1, k)
            for i, j in product(range(r), repeat=2):
                directo = F(sum(i in X and j in X for X in urnas), k*k*len(urnas))
                exigir(directo == (1-t)/(r*r) + t*int(i == j)/r, 'reposición')
                pruebas += 1
    return pruebas



def expansion(fallo):
    # Plano afín de orden tres, solo como ejemplo de la deducción
    # espectral con masas iguales. Cada fila es un punto.
    filas = [frozenset([(m, (y-m*x) % 3) for m in range(3)] + [(3, x)])
             for x, y in product(range(3), repeat=2)]
    colores = frozenset().union(*filas)
    k, N = len(filas[0]), len(filas)
    exigir(len(colores) == 12 and k == 4, 'plano')
    for i, j in product(range(N), repeat=2):
        exigir(len(filas[i] & filas[j]) == 1+3*(i == j), 'Gram')
    cotas = []
    for Y in partes(range(N)):
        ausentes = colores.difference(*(filas[i] for i in Y))
        factor = k*k if fallo == 'expansión' else k
        limite = (1+F(factor*len(Y), N))*F(len(ausentes), len(colores))
        exigir(limite <= 1, 'expansión')
        if Y:
            cotas.append(limite)
    return len(cotas), str(max(cotas))


def main():
    cli = ArgumentParser()
    cli.add_argument('--self-test', action='store_true')
    args = cli.parse_args()
    grupos = ((holguras, ('frecuencias', 'cola')), (curvas, ('curvatura',)),
              (dispersion, ('modo', 'independencia')), (diagonal, ('diagonal',)),
              (recorte, ('monotonía',)), (redondeo, ('dos colores',)),
              (filtros, ('fase',)), (covarianza, ('reposición',)),
              (expansion, ('expansión',)))
    if args.self_test:
        rechazadas = []
        for funcion, mutaciones in grupos:
            for cambio in mutaciones:
                try:
                    funcion(cambio)
                except Fallo as error:
                    if str(error) != cambio:
                        raise
                    rechazadas.append(cambio)
                else:
                    raise RuntimeError('mutación aceptada ' + cambio)
        print('VIOLATION:', ', '.join(rechazadas))
        return 10
    print('CONTROL_OK', *(funcion('') for funcion, _ in grupos))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
