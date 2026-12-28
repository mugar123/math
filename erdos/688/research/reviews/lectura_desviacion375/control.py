#!/usr/bin/env python3
"""Lectura B-375. Contrastes enteros/racionales independientes de los límites."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, lcm, prod


class Desacuerdo(Exception):
    pass


def exigir(condicion, motivo, *datos):
    if not condicion:
        raise Desacuerdo(motivo, *datos)


def cotas(cambio=False):
    u, v, a, b = [F(x, 1000) for x in (368, 369, 633, 634)]
    t = 1000
    exigir(sum(F(1, factorial(i)) for i in range(7)) * u > 1, "corte")
    exigir(3*u > 1 and u+a > 1 and 2*u > b, "unicidad")
    exigir(u*(F(1, 3)-F(6, 128))*t*t > 3*129, "determinante")
    exigir(24/u < 66 and 200*129*12 < t*t, "omisiones")
    exigir(2*(v+b-1) < 1-b and 2*v+b-1 == F(372, 1000), "suma_t")
    exigir(3*v-u < 1 and b-v < u, "varianza")
    exponente = F(32 if cambio else 16, 100)
    exigir(4*exponente >= b and b+2*u+2*exponente < 2, "cortes")
    exigir(b < 3*u and 2-b < 4*u and 4*(u+b-1) == F(8, 1000),
           "diagonales")
    exigir(b+(v+b-1)/3 < 2*(1-b) and (v+1-b)/2 > 1-a, "replicas")
    return "9"


def visitas(cambio=False):
    # Descomponer el cuadrado antes de acotar las covarianzas.
    n, bajos = 4553, (23, 29, 31, 37, 41, 43)
    modulos = (211, 221, 253, 289, 301, 331)
    cuentas = dobles = comunes = aisladas = 0
    for q in modulos:
        activos = [p for p in bajos if q % p or cambio]
        exigir(n < min(bajos)*q, "longitud")
        for origen in (0, 1, n, -3):
            columnas = {}
            total = [0]*q
            for p in bajos:
                r = (origen if origen >= 0 else origen+p//4) % p
                sitios = range(r or p, n+1, p)
                cuenta = Counter(x % q for x in sitios)
                if p not in activos:
                    comunes += 1
                    exigir(max(cuenta.values()) > 1, "compartido")
                    continue
                exigir(max(cuenta.values()) == 1, "visita_doble")
                hit = set(cuenta)
                columnas[p] = hit
                for z in range(q):
                    primero = z or q
                    i = ((r-primero)*pow(q, -1, p)) % p
                    exigir((primero + i*q <= n) == (z in hit), "extremo")
                    total[z] += cuenta[z]
                    cuentas += 1
            s = sum((F(1, p) for p in activos), F(0))
            izquierda = sum((F(q*t, n)-s)**2 for t in total) / q
            pares = 0
            for p in activos:
                for r in activos:
                    pares += len(columnas[p] & columnas[r])
                    dobles += 1
            derecha = F(q*pares, n*n) - 2*s*F(sum(total), n) + s*s
            exigir(derecha == izquierda, "segundo_momento")
            for f in range(1, q):
                hs = {p: (f*p + q//2) % q - q//2 for p in activos}
                exigir(all(h != 0 for h in hs.values()), "frecuencia_cero")
                cerca = [p for p in activos if 4*max(bajos)*abs(hs[p]) < q]
                exigir(len(cerca) <= 1, "dos_aisladas")
                aisladas += len(cerca)
    exigir(comunes > 0 and aisladas > 0, "muestra_filas")
    return cuentas, dobles, comunes, aisladas


def multiplicar(f, g):
    salida = Counter()
    for (i, j), a in f.items():
        for (u, v), b in g.items():
            salida[i+u, j+v] += a*b
    return {k: v for k, v in salida.items() if v}


def sustituir(f, tau):
    # X^i Y^j da X^i (T-tau X)^j.
    salida = Counter()
    for (i, j), a in f.items():
        for k in range(j+1):
            salida[i+k, j-k] += a*comb(j, k)*(-tau)**k
    return {k: v for k, v in salida.items() if v}


def evaluar(f, x, y):
    return sum(c*x**i*y**j for (i, j), c in f.items())


def contenido(f):
    # MCD en Q[T], sobre los coeficientes del polinomio en X.
    grupos = {}
    for (i, j), a in f.items():
        grupos.setdefault(i, {})[j] = F(a)
    g = {}
    for b in grupos.values():
        while b:
            r = g.copy()
            while r and max(r) >= max(b):
                k = max(r)-max(b)
                coef = r[max(r)] / b[max(b)]
                for j, valor in b.items():
                    r[k+j] = r.get(k+j, 0) - coef*valor
                    if not r[k+j]:
                        del r[k+j]
            g, b = b, r
    return {j: c/g[max(g)] for j, c in g.items()}


def direcciones(cambio=False):
    # La primera recta se repite. En tau=0 el factor residual cae módulo 11.
    f = {(0, 1): 1, (1, 0): 2, (0, 0): -5}
    g = {(0, 1): 1, (1, 0): -1, (0, 0): 1}
    z = {(0, 2): 1, (1, 0): -11, (0, 0): 11}
    total = multiplicar(multiplicar(f, f), multiplicar(g, z))
    exigir(max(i+j for i, j in total) == 5, "grado_total")
    reducciones = perdidas = pagos = dobles = 0
    por_direccion = {}
    for tau in range(-10, 11):
        convertido = sustituir(total, tau)
        retirado, resto = {(0, 0): 1}, z
        for i, (h, direccion) in enumerate(((f, 2), (f, 2), (g, -1))):
            if tau == direccion and not (cambio and i == 1):
                retirado = multiplicar(retirado, h)
            else:
                resto = multiplicar(resto, h)
        mcd = contenido(convertido)
        exigir(mcd == {j: c for (i, j), c in sustituir(retirado, tau).items()},
               "multiplicidad")
        h = sustituir(resto, tau)
        exigir(multiplicar(h, sustituir(retirado, tau)) == convertido,
               "recomposicion")
        exigir(contenido(h) == {0: 1}, "coprimalidad")
        por_direccion[tau] = resto
        for p in (7, 11, 13, 17):
            for a in range(p):
                coef = [sum(v*a**j for (r, j), v in h.items() if r == i) % p
                        for i in range(6)]
                if not any(coef):
                    perdidas += 1
                    continue
                raices = {x for x in range(p) if evaluar(h, x, a) % p == 0}
                exigir(len(raices) <= max(i for i, c in enumerate(coef) if c),
                       "raices")
                reducciones += 1
    for x in range(1, 32):
        for y in {5-2*x, x-1}:
            exigir(evaluar(total, x, y) == 0, "origen")
            malas = [t for t, f0 in por_direccion.items() if evaluar(f0, x, y)]
            exigir(len(malas) <= 1, "sitio_retirable")
            pagos += bool(malas)
            dobles += not malas
    exigir(min(perdidas, pagos, dobles) > 0, "casos_direcciones")
    return reducciones, perdidas, pagos, dobles


def cuarta(cambio=False):
    # Dos formas de contraer la cuarta potencia con repeticiones.
    ps, qs = (3, 5, 7, 11), (17, 19, 23, 29, 31)
    b = prod(ps)
    datos = [(p, h, F(p, (p+2*abs(h))**2))
             for p in ps for h in range(-4, 5) if h % p]
    comun = lcm(*(w.denominator for p, h, w in datos))
    datos = [(p, h, int(w*comun)) for p, h, w in datos]
    parejas = Counter()
    for (p, h, u), (r, k, v) in product(datos, repeat=2):
        parejas[h*(b//p) + k*(b//r)] += u*v
    diagonal = sum(v*parejas[-x] for x, v in parejas.items())
    exigir(diagonal > 0, "sin_diagonal")
    entero = 0 if cambio else len(qs)*diagonal
    no_nulos = 0
    for x, a in parejas.items():
        for y, c in parejas.items():
            if x+y:
                multiplos = sum((x+y) % q == 0 for q in qs)
                entero += a*c*multiplos
                no_nulos += multiplos
    por_residuos = 0
    for q in qs:
        pol = Counter({0: 1})
        for _ in range(4):
            siguiente = Counter()
            for p, h, v in datos:
                f = h * pow(p, -1, q)
                for k, valor in pol.items():
                    siguiente[(k+f) % q] += valor*v
            pol = siguiente
        por_residuos += pol[0]
    exigir(no_nulos > 0 and entero == por_residuos, "cuarta_diagonal")
    return len(datos), len(parejas), no_nulos


def bosque(cambio=False):
    # 0 es el suceso exterior. Sin él cada vértice elige a otro centro.
    vertices = range(1, 5)
    opciones = [[i for i in range(5) if i != j] for j in vertices]
    casos, maximo = 0, 0
    for flechas in product(*opciones):
        elegidas = {i: flechas[i-1] for i in vertices}
        integradas = 0
        while elegidas:
            hojas = set(elegidas)-set(elegidas.values())
            if hojas:
                for i in hojas:
                    del elegidas[i]
                integradas += len(hojas)
            else:
                # Quedan solamente ciclos. Se rompe el primero.
                del elegidas[min(elegidas)]
        exigir(integradas >= 2, "bosque_pequeno")
        libres = 0
        for centro in product(range(5), repeat=4):
            x = (0,) + centro
            libres += all(x[i] == x[flechas[i-1]] for i in vertices)
        limite = 1 if cambio else 5**(4-integradas)
        exigir(libres <= limite <= 25, "independencia")
        maximo = max(maximo, libres)
        casos += 1
    exigir(maximo == 25, "ciclo_doble")
    return casos, maximo


def interpolacion(cambio=False):
    cuentas = 0
    for m in (3, 5, 11, 16, 23):
        for log in (9, 17, 40):
            for marca in (1, -1):
                nodos = [F(j*j) + F(log**2, 300) + F(marca*(-1)**j, log**3)
                         for j in range(1, m+1)]
                if cambio:
                    nodos[1] = nodos[0]+F(1, log**30)
                pesos = [prod(b/(b-a) for b in nodos if b != a) for a in nodos]
                exigir(max(map(abs, pesos)) <= 4*2**log, "perturbacion")
                # Evalúo una base de potencias trasladadas, sin aproximar.
                for k in range(m):
                    a = sum(c*(2-x)**k for x, c in zip(nodos, pesos))
                    exigir(a == 2**k, "pesos")
                    cuentas += 1
    return cuentas


CASOS = ((cotas, "cortes"), (visitas, "visita_doble"),
         (direcciones, "multiplicidad"), (cuarta, "cuarta_diagonal"),
         (bosque, "independencia"), (interpolacion, "perturbacion"))


def principal():
    p = ArgumentParser(description=__doc__)
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    salida = []
    for prueba, motivo in CASOS:
        datos = prueba()
        if not args.self_test:
            salida.append(f"{prueba.__name__}={datos}")
            continue
        try:
            prueba(True)
        except Desacuerdo as error:
            exigir(error.args[0] == motivo, "motivo_erroneo", motivo, error)
            salida.append(motivo)
        else:
            raise Desacuerdo("mutacion_no_detectada", motivo)
    if args.self_test:
        print("VIOLATION:", *salida)
        return 10
    print("CONTROL_OK", *salida)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(principal())
    except Desacuerdo as error:
        print("ERROR:", *error.args)
        raise SystemExit(1) from error
