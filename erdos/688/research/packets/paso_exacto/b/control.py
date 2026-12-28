#!/usr/bin/env python3
"""B-382 B. Controles de los exponentes y del cociente de productos."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, prod
import sys


def exigir(condicion, causa):
    if not condicion:
        print("VIOLATION:", causa)
        raise SystemExit(10)


def tabla():
    # Potencias en unidades de 1/10000, salvo el último producto por dos.
    paso = 1335
    exigir(4930 - 4*paso == -410, "error de ocho factores")
    exigir(2*4900 - 7*paso == 455, "barrera de siete factores")
    datos = [(7, 925, 515, 3610, -90),
             (14, 515, 1030, 4680, -355),
             (22, 105, 210, 2140, -4230)]
    for l, (j, e0, e1, malos, final) in enumerate(datos, 1):
        exigir((4*l-1)*paso < 4900*l, "umbral del soporte")
        exigir(e0 == 4930*l - (4*l-1)*paso, "momento elemental")
        exigir(e1 == max(0, 2*4930*l - j*paso), "gran criba")
        exigir(malos == e1 + (j-4*l)*e0 + (j-4*l+1)*80, "Hölder")
        exigir(final == malos + 1200 - 4900 - paso*(l-1), "coste de testigos")
        exigir(final < -40 and 2*(-40) > 3*3690-10000-1200, "margen final")


H = 4
INDICES = range(1, H+1)
PRIMOS = (5, 13, 17)
U = 7*11
Y = 201


@lru_cache(None)
def productos(d, j):
    if j == 0:
        return Counter({1 % d: 1})
    c = Counter()
    for x, peso in productos(d, j-1).items():
        for k in INDICES:
            c[x*k % d] += peso
    return c


def subconjuntos(qs):
    for k in range(len(qs)):
        yield from combinations(qs, k)


@lru_cache(None)
def energia(qs, j):
    """Momento primitivo por colisiones y resta de conductores propios."""
    d = prod(qs)
    phi = prod(q-1 for q in qs)
    bruto = F(phi*sum(v*v for v in productos(d, j).values()), H**(2*j))
    return bruto - sum(energia(sub, j) for sub in subconjuntos(qs))


def dispersion():
    casos = 0
    for qs in [*subconjuntos(PRIMOS), PRIMOS]:
        if not qs:
            continue
        d = prod(qs)
        phi = prod(q-1 for q in qs)
        l = len(qs)
        j = (7, 14, 22)[l-1]
        k = 4*l
        e0, e, ej = (energia(qs, a) for a in (k-1, k, j))
        exigir(e0 >= e >= ej >= 0, "monotonía de momentos")
        exigir(e**(j-k+1) <= e0**(j-k) * ej, "interpolación")
        frecuencias = productos(d, k)
        visitas = {pow(U, k, d)*x % d: n for x, n in frecuencias.items()}
        desv = sum(abs(F(visitas.get(z, 0), H**k) - F(1, phi))
                   for z in range(d) if gcd(z, d) == 1)
        resto = sum(energia(sub, k) for sub in subconjuntos(qs) if sub)
        exigir(desv**2 <= resto + e, "variación total y conductores")
        casos += 1
    return casos


def cocientes(mutante):
    listas = {5: {Y % 5}, 13: {3, 5, 7}, 17: {11}}
    factores = [(indices, prod(indices)) for indices in product(INDICES, repeat=4)]
    sumas = Counter()
    uniformes = Counter()
    enteros = 0
    for ia, a in factores:
        for ib, b in factores:
            k, resto = divmod(a, b)
            exigir((resto == 0) == (U*a % b == 0), "integridad")
            if not resto and 1 <= k <= H:
                enteros += 1
            if ib[0] == 1 and ia[1:] == ib[1:]:
                exigir(not resto and k == ia[0], "cociente entero seleccionado")
                uniformes[k] += 1
            for q, opciones in listas.items():
                z = (Y + U*a*pow(b, -1, q)) % q
                if not resto:
                    exigir(z == (Y + U*k) % q, "reducción entera")
                sumas[q] += int(z in opciones)
    exigir(uniformes == Counter({k: H**3 for k in INDICES}), "uniformidad exacta")
    exigir(enteros >= H**4, "coste de condicionar")
    for q, opciones in listas.items():
        observado = F(sumas[q], H**8*len(opciones))
        # La falsación olvida que el ancla no es una unidad tras restarla.
        excluido = 0 if mutante else int(Y % q in opciones)
        media = F(len(opciones)-excluido, (q-1)*len(opciones))
        exigir(abs(observado-media) <= energia((q,), 4)/(q-1),
               "modo principal del cociente")
    return enteros


if __name__ == "__main__":
    tabla()
    ciclos = dispersion()
    total = cocientes("--self-test" in sys.argv)
    print("CONTROL_OK módulos", ciclos, "cocientes", H**8, "admitidos", total)
