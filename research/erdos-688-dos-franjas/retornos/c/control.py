"""Control exacto del argumento de C, independiente de paquetes externos."""

from fractions import Fraction as R
from itertools import product
from math import comb, factorial
from sys import argv


def exigir(ok, motivo):
    if not ok:
        print("VIOLATION:", motivo)
        raise SystemExit(10)


def log_uno_mas(x, grado):
    return sum((-1)**(j+1) * x**j / j for j in range(1, grado+1))


def energia():
    a0, a1 = (log_uno_mas(R(1, 368), j) for j in (4, 5))
    b0, b1 = (log_uno_mas(R(1, 370), j) for j in (4, 5))
    exigir(a0/b1 > R("1.0054") and a1/b0 < R("1.0055"), "masas")
    exigir(1-a1 > R(".9972"), "atenuación")
    total = R(0)
    for j in range(-5, 13):
        v = R(2)**(-j-1)
        u = R("1.0055") * v / 32
        inferior = sum((-u)**k / factorial(k) for k in range(8))**32
        total += R(".9972") * R("1.0054") * v * inferior
    exigir(total > R("1.4383"), "margen de energía lenta")
    return int(10**6 * total)


def binomiales():
    cuenta = 0
    for h in (1, 2, 4, 8):
        for rho, q in product((R(1, 3), R(1, 101)), (R(1, 2), R(7, 8))):
            ley = [comb(h, j) * rho**j * (1-rho)**(h-j) for j in range(h+1)]
            media = sum(wx * wy * q**(x+y) * (x-y)**2
                        for x, wx in enumerate(ley) for y, wy in enumerate(ley))
            cambio = 2*h*rho*q*(1-rho) * (1-rho+rho*q)**(2*h-2)
            exigir(media == cambio, "ley de las dos mitades")
            cuenta += 1
    return cuenta


def proyeccion(par, pendiente, primo):
    u, v = par
    return (v - pendiente*u) % primo


def ronda(mutante):
    p, d, pendientes = 5, 2, (0, 1)
    pares = list(product(range(d), range(p)))
    aceptadas = {x: 0 for x in pares}
    sobreviven = dict(aceptadas)
    for propuesta in product((False, True), repeat=len(pares)):
        elegidos = {x for x, bit in zip(pares, propuesta) if bit}
        buenas = set()
        for x in pares:
            conflicto = any(proyeccion(x, t, p) == proyeccion(y, t, p)
                            for y in elegidos if x != y
                            for t in ((0,) if mutante else pendientes))
            if not conflicto:
                if x in elegidos:
                    buenas.add(x)
                    aceptadas[x] += 1
                else:
                    sobreviven[x] += 1
        for t in pendientes:
            exigir(len({proyeccion(x, t, p) for x in buenas}) == len(buenas),
                   "ignorar la segunda pendiente permite dos fases")
    objetivo = 2 ** (len(pares) - 1 - len(pendientes)*(d-1))
    exigir(all(aceptadas[x] == sobreviven[x] == objetivo for x in pares),
           "aceptar y sobrevivir en una ronda")
    return 2**len(pares)


def ordenar():
    b, longitud = 211, 7
    primos = (5, 7)
    lineas = list(product(range(2), range(b)))
    filas = {r: [] for r in lineas}
    sitios = {}
    marcadas = set()
    for i, y in product(range(b), repeat=2):
        qs = set()
        for p in primos:
            tira = i//(p*longitud)
            if ((tira+1)*p*longitud <= b and (i+tira) % p < p//2
                    and (y-2*i-tira) % p == 0):
                qs.add(p)
        if qs:
            sitios[i, y] = qs
            marcadas.add(i)

    en_sitio = {}
    for i in range(b):
        for t, z in lineas:
            y = (t*i+z) % b
            pos = (i*b+(7*y+i) % b)*2 + (0 if i in marcadas else t)
            en_sitio.setdefault(pos, []).append((t, z))
            filas[t, z].append((pos, sitios.get((i, y), set())))
    cruces = [tuple(rs) for rs in en_sitio.values() if len(rs) == 2]
    exigir(len(cruces) == len(set(cruces)) == b*len(marcadas), "intersecciones")
    contrastes = rupturas = 0
    for (t, z), fila in filas.items():
        exigir(all(a[0] < c[0] for a, c in zip(fila, fila[1:])), "orden físico")
        for p in primos:
            indices = [i for i, (_, marcas) in enumerate(fila) if p in marcas]
            rupturas += int(len({i % p for i in indices}) > 1)
            for i in indices:
                u, v = i-2*p, i+2*p
                if u//(p*longitud) != v//(p*longitud):
                    continue
                if (t*u+z)//b != (t*v+z)//b:
                    continue
                observados = [j for j in range(u, v+1) if p in fila[j][1]]
                exigir(observados == list(range(u, v+1, p)),
                       "ventana de retornos y huecos")
                contrastes += 1
    exigir(contrastes > 100 and rupturas > 100, "faltan ejemplos")
    return contrastes, rupturas


if __name__ == "__main__":
    exigir(argv[1:] in ([], ["--self-test"]), "argumentos")
    print("CONTROL_OK", energia(), binomiales(), ronda("--self-test" in argv), *ordenar())
